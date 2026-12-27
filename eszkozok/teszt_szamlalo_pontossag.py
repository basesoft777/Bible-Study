#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""teszt_szamlalo_pontossag.py -- a szamlalo_pontossag.py (F241-K54, E51) egységtesztje fixture-ön (ideiglenes git-repó,
a valódi `adat/` táblák nélkül). Futtatás: python eszkozok/teszt_szamlalo_pontossag.py"""
import io
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import szamlalo_pontossag as SP  # noqa: E402
import ideiglenes_hely as IH  # noqa: E402

OK_FEJ = ('ok_id', 'leiras', 'lanc_pont', 'szamlalo', 'elotte', 'utana', 'allapot', 'proveniencia')
MERESEK_FEJ = SP.MERESEK_OSZLOPOK
MOD_FEJ = SP.KAPU_MODOK_OSZLOPOK
PROV = 'scope=teszt | forras=manual | ts=2026-12-14'
V, A, N = SP.VALODI, SP.ALPOZITIV, SP.NEM_ELDONTHETO
M, AN = SP.MEGTALALT, SP.ALNEGATIV


def meres_tsv(*iteletek, csoport='OK-A'):
    sorok = ['\t'.join(SP.MERES_OSZLOPOK)]
    for i, it in enumerate(iteletek, 1):
        sorok.append('\t'.join(('L-001', str(i), csoport, it, 'generátor' if it == V else '-', 'bizonyíték')))
    return '\n'.join(sorok) + '\n'


def ok_sor(ok_id='OK-A', utana='3', allapot='nyitott', szamlalo='python x.py'):
    return (ok_id, 'leírás', 'generator', szamlalo, '5', utana, allapot, PROV)


def elf(x):
    return 'elfogadott pontosság %s (DT1212: a szerkesztő 2026-12-14: „ne legyen belőle végtelen történet”)' % x


def etelj(x, lejarat='N320', dt='DT-F241kielf'):
    return 'elfogadott teljesség %s (%s: a 16 álnegatív a kiadás utáni bővítésig nyitott; lejárat: %s)' % (x, dt, lejarat)


TERV = ('szal\tlepes\tleiras\tallapot\n241\tKU6\tlista\tnyitott\n241\tKU5\tx\tkesz\n241\tKU4\ty\telvetve\n')


def elf_lj(x, lejarat='241/KU6'):
    return 'elfogadott pontosság %s (DT-F241kielf: a szűkítés a KI16 családlistáján; lejárat: %s)' % (x, lejarat)


NYITOTT_N320 = '# Nyitott\n\n- **N319** — másik tétel\n- **N320** — a szótövező bővítése\n\n## Lezárva\n'


def mrow(ok_id='OK-A', meres='naplok/m.tsv', pontossag='-', teljesseg='-', prov=PROV, nyitott='0', elfogadva='-',
         elfogadva_teljesseg='-'):
    return (ok_id, meres, pontossag, teljesseg, nyitott, elfogadva, elfogadva_teljesseg, prov)


def tabla(fej, *sorok):
    return '\n'.join(['# teszt', '\t'.join(fej)] + ['\t'.join(s) for s in sorok]) + '\n'


def mod_tabla(mod):
    return tabla(MOD_FEJ, (SP.KAPCSOLO, mod, 'amíg', '„szó”', '2026-12-14'))


class Szamolas(unittest.TestCase):
    def test_pontossag_es_teljesseg(self):
        s = SP.szamol(SP.meres_sorai(meres_tsv(V, V, V, A, N, M, AN)))
        self.assertEqual((s['n'], s['k']), (5, 2))
        self.assertAlmostEqual(s['pontossag'], 0.75)
        self.assertAlmostEqual(s['teljesseg'], 0.5)
        self.assertEqual(SP.formaz(s['pontossag']), '0.75')

    def test_nevezo_nulla(self):
        s = SP.szamol(SP.meres_sorai(meres_tsv(N)))
        self.assertIsNone(s['pontossag'])
        self.assertEqual(SP.formaz(s['teljesseg']), '-')

    def test_csoport_szures(self):
        szoveg = meres_tsv(V) + '\t'.join(('L', '9', 'OK-B', A, '-', 'b')) + '\n'
        self.assertEqual(SP.szamol(SP.meres_sorai(szoveg), 'OK-B')['pontossag'], 0.0)

    def test_rossz_fejlec_es_itelet(self):
        with self.assertRaises(SP.MeresHiba):
            SP.meres_sorai('lap\tsor\n')
        with self.assertRaises(SP.MeresHiba):
            SP.meres_sorai(meres_tsv('VALODI'))   # ékezet nélkül: ismeretlen ítélet
        with self.assertRaises(SP.MeresHiba):
            SP.meres_sorai(meres_tsv(V).replace('\tbizonyíték', ''))

    def test_meres_mezo(self):
        self.assertEqual(SP.meres_mezo('naplok/x.tsv n=12'), ('naplok/x.tsv', 12))
        self.assertEqual(SP.meres_mezo('naplok/x.tsv'), ('naplok/x.tsv', None))
        for rossz in ('-', 'x.tsv', 'naplok/x.txt', 'naplok/x.tsv n=a'):
            with self.assertRaises(ValueError):
                SP.meres_mezo(rossz)

    def test_lefokoz(self):
        t = [(SP.HIBA, 'f', 1, 'u'), (SP.JELZES, 'f', 2, 'j'), (SP.FIGYELMEZTETES, 'f', 3, 'w')]
        self.assertEqual(SP.lefokoz(t, SP.MOD_BUKIK), t)
        f = SP.lefokoz(t, SP.MOD_FIGYELMEZTET)
        self.assertEqual(f[0], (SP.FIGYELMEZTETES, 'f', 1, '[figyelmeztető mód: HIBA lenne] u'))
        self.assertEqual(f[1:], t[1:])


class FixtureAlap(unittest.TestCase):
    """Ideiglenes git-repó, amelybe a tesztek táblákat írnak."""

    def setUp(self):
        self.root = tempfile.mkdtemp(prefix='szp_teszt_')
        self._git('init', '-q')
        self._git('config', 'user.email', 'teszt@example.invalid')
        self._git('config', 'user.name', 'teszt')
        self._git('config', 'core.autocrlf', 'false')

    def tearDown(self):
        IH.torol_fa(self.root)

    def _git(self, *args):
        subprocess.run(['git', '-C', self.root] + list(args), check=True, capture_output=True)

    def _ir(self, fajlok):
        for rel, tartalom in fajlok.items():
            ut = os.path.join(self.root, *rel.split('/'))
            os.makedirs(os.path.dirname(ut), exist_ok=True)
            with open(ut, 'w', encoding='utf-8', newline='\n') as f:
                f.write(tartalom)

    def _commit(self, fajlok):
        self._ir(fajlok)
        self._git('add', '-A')
        self._git('commit', '-q', '-m', 'x')
        return subprocess.run(['git', '-C', self.root, 'rev-parse', 'HEAD'], capture_output=True,
                              check=True).stdout.decode().strip()

    def _fajlok(self, okok, meresek, mero=None, mod=None):
        f = {SP.HIBAOKOK: tabla(OK_FEJ, *okok), SP.MERESEK: tabla(MERESEK_FEJ, *meresek)}
        f['naplok/m.tsv'] = mero if mero is not None else meres_tsv(V, V, V)
        if mod:
            f[SP.KAPU_MODOK] = mod_tabla(mod)
        return f

    def _allapot(self, okok, meresek, mero=None, **kw):
        self._ir(self._fajlok(okok, meresek, mero))
        return SP.allapot_ellenorzes(self.root, None, **kw)

    @staticmethod
    def _szint(talalatok, szint):
        return [u for sz, _f, _n, u in talalatok if sz == szint]


class Allapot(FixtureAlap):
    """(A): a fej-állapot minden okára."""

    def test_egyezo_meres_rendben(self):
        t = self._allapot([ok_sor(utana='10')], [mrow(pontossag='1.00')], meres_tsv(*[V] * 10))
        self.assertEqual(t, [])

    def test_eltero_sorszam_n_nelkul(self):
        t = self._allapot([ok_sor(utana='11')], [mrow(pontossag='1.00')], meres_tsv(*[V] * 10))
        h = self._szint(t, SP.HIBA)
        self.assertEqual(len(h), 1)
        self.assertIn('a mérés 10 találatot ítél, a számláló ma 11', h[0])

    def test_n_nagyobb_mint_utana_elavult(self):
        t = self._allapot([ok_sor(utana='5')], [mrow(meres='naplok/m.tsv n=10', pontossag='1.00')], meres_tsv(*[V] * 10))
        self.assertTrue(any('a minta (n=10) nagyobb a mai találatszámnál (utana=5)' in u for u in self._szint(t, SP.HIBA)))

    def test_mintanal_az_n_szamit(self):
        t = self._allapot([ok_sor(utana='300')], [mrow(meres='naplok/m.tsv n=10', pontossag='1.00')], meres_tsv(*[V] * 10))
        self.assertEqual(self._szint(t, SP.HIBA), [])

    def test_n_nem_egyezik_a_sorokkal(self):
        t = self._allapot([ok_sor(utana='300')], [mrow(meres='naplok/m.tsv n=12', pontossag='1.00')], meres_tsv(*[V] * 10))
        self.assertTrue(any('`n=` értéke 12' in u for u in self._szint(t, SP.HIBA)))

    def test_rossz_pontossag_mezo(self):
        t = self._allapot([ok_sor(utana='10')], [mrow(pontossag='0.95')], meres_tsv(*([V] * 9 + [A])))
        self.assertTrue(any('`pontossag` mező 0.95' in u and '0.90' in u for u in self._szint(t, SP.HIBA)))

    def test_rossz_meres_mezo(self):
        t = self._allapot([ok_sor()], [mrow(meres='-')])
        self.assertTrue(any('`meres` mező alakja' in u for u in self._szint(t, SP.HIBA)))

    def test_hianyzo_mero_tsv(self):
        t = self._allapot([ok_sor()], [mrow(meres='naplok/nincs.tsv')])
        self.assertTrue(any('hiányzik a mérő TSV' in u for u in self._szint(t, SP.HIBA)))

    def test_rossz_mero_fejlec(self):
        t = self._allapot([ok_sor()], [mrow()], 'a\tb\n')
        self.assertTrue(any('fejléc' in u for u in self._szint(t, SP.HIBA)))

    def test_nincs_meres_sor(self):
        t = self._allapot([ok_sor(), ok_sor('OK-B', utana='3')], [mrow(pontossag='1.00')])
        h = self._szint(t, SP.HIBA)
        self.assertEqual(len(h), 1)
        self.assertIn('OK-B: nincs számláló-mérés', h[0])

    def test_hianyzo_meresek_tabla(self):
        self._ir(self._fajlok([ok_sor()], []))
        os.remove(os.path.join(self.root, 'adat', 'szamlalo_meresek.tsv'))
        h = self._szint(SP.allapot_ellenorzes(self.root), SP.HIBA)
        self.assertTrue(any('hiányzik' in u for u in h))
        self.assertTrue(any('OK-A: nincs számláló-mérés' in u for u in h))

    def test_arva_meres_sor(self):
        t = self._allapot([ok_sor()], [mrow(pontossag='1.00'), mrow('OK-X')])
        self.assertTrue(any('OK-X: árva mérés' in u for u in self._szint(t, SP.HIBA)))

    def test_ismetlodo_ok_id(self):
        t = self._allapot([ok_sor()], [mrow(pontossag='1.00'), mrow(pontossag='1.00')])
        self.assertTrue(any('kétszer áll' in u for u in self._szint(t, SP.HIBA)))

    def test_proveniencia_rossz(self):
        for rossz in ('', 'ellenőrizve', 'scope=x'):
            t = self._allapot([ok_sor()], [mrow(pontossag='1.00', prov=rossz)])
            self.assertTrue(any('proveniencia' in u for u in self._szint(t, SP.HIBA)), rossz)
        t = self._allapot([ok_sor()], [mrow(pontossag='1.00', prov='manual')])
        self.assertEqual(self._szint(t, SP.HIBA), [])

    def test_meresek_rossz_fejlec(self):
        self._ir(self._fajlok([ok_sor()], []))
        self._ir({SP.MERESEK: tabla(('ok_id', 'meres'), ('OK-A', 'x'))})
        h = self._szint(SP.allapot_ellenorzes(self.root), SP.HIBA)
        self.assertEqual(len(h), 1)
        self.assertIn('a fejléc eltér', h[0])

    def test_utana_nem_egesz(self):
        t = self._allapot([ok_sor(utana='sok')], [mrow()])
        self.assertTrue(any('nem egész' in u for u in self._szint(t, SP.HIBA)))

    def test_nyitott_nulla(self):
        t = self._allapot([ok_sor(utana='0')], [mrow(meres='naplok/m.tsv')], meres_tsv())
        self.assertTrue(any('nyitott ok 0-s számlálóval' in u and 'K54 kapu-döntés 2' in u
                            for u in self._szint(t, SP.HIBA)))

    def test_nyitott_nulla_szuk_hatokorrel_jelzes(self):
        # KI16-K: a listás vagy lapra szűkített számláló 0-ja nem igazol kész állapotot, a nyitott ok ott helyes
        fej = OK_FEJ + ('szamlalo_hatokor',)
        for hatokor, hiba in (('lap', False), ('lista', False), ('teljes', True), ('', True)):
            with self.subTest(hatokor=hatokor):
                fajlok = self._fajlok([ok_sor(utana='0')], [mrow(meres='naplok/m.tsv n=0', pontossag='-')], meres_tsv())
                fajlok['adat/hibaokok.tsv'] = '\n'.join('\t'.join(s) for s in (fej, ok_sor(utana='0') + (hatokor,))) + '\n'
                self._ir(fajlok)
                t = SP.allapot_ellenorzes(self.root)
                self.assertEqual(any('nyitott ok 0-s' in u for u in self._szint(t, SP.HIBA)), hiba)
                self.assertEqual(any('nem igazolja a kész állapotot' in u for u in self._szint(t, SP.JELZES)), not hiba)

    def test_nyitott_nulla_nyitott_nullaval_hiba(self):
        t = self._allapot([ok_sor(utana='0')], [mrow(nyitott='0')], meres_tsv())
        self.assertTrue(any('nyitott ok 0-s számlálóval' in u for u in self._szint(t, SP.HIBA)))

    def test_nyitott_pozitiv_jelzes_nem_hiba(self):
        t = self._allapot([ok_sor(utana='0')], [mrow(nyitott='3', pontossag='1.00')], meres_tsv(V, V, V))
        self.assertEqual(self._szint(t, SP.HIBA), [])
        self.assertTrue(any('hiba 0, 3 név szerint nyitott (következetes, D22)' in u for u in self._szint(t, SP.JELZES)))

    def test_talalatszam_utana_plusz_nyitott(self):
        # utana=1 + nyitott=2 = 3 pontossági sor; n= nélkül és n=3-mal is egyezik, n=4 elavult
        for meres in ('naplok/m.tsv', 'naplok/m.tsv n=3'):
            t = self._allapot([ok_sor(utana='1')], [mrow(meres=meres, nyitott='2', pontossag='1.00')], meres_tsv(V, V, V))
            self.assertEqual(self._szint(t, SP.HIBA), [], meres)
        t = self._allapot([ok_sor(utana='1')], [mrow(nyitott='2', pontossag='1.00')], meres_tsv(V, V))
        self.assertTrue(any('a mérés 2 találatot ítél, a számláló ma 3' in u for u in self._szint(t, SP.HIBA)))
        t = self._allapot([ok_sor(utana='1')], [mrow(meres='naplok/m.tsv n=4', nyitott='2', pontossag='1.00')],
                          meres_tsv(V, V, V, V))
        self.assertTrue(any('nagyobb a mai találatszámnál (utana=1, nyitott=2)' in u for u in self._szint(t, SP.HIBA)))

    def test_kesz_nyitottal_figyelmeztetes(self):
        t = self._allapot([ok_sor(utana='0', allapot='kesz')], [mrow(nyitott='2', pontossag='1.00', teljesseg='1.00')],
                          meres_tsv(V, V, M))
        self.assertEqual(self._szint(t, SP.HIBA), [])
        self.assertTrue(any('kész ok név szerint nyitott tétellel' in u for u in self._szint(t, SP.FIGYELMEZTETES)))

    def test_rossz_nyitott_ertek_hiba(self):
        for rossz in ('', '-1', 'sok', '1.5'):
            t = self._allapot([ok_sor(utana='3')], [mrow(nyitott=rossz, pontossag='1.00')], meres_tsv(V, V, V))
            self.assertTrue(any('`nyitott` nem nemnegatív egész' in u for u in self._szint(t, SP.HIBA)), rossz)

    def test_nyitott_kotojel_elfogadott_talalatszam_utana(self):
        # `-`: a mért érték már tartalmazza a nyitottat: a találatszám = utana (3), nincs "nem nemnegatív" hiba
        t = self._allapot([ok_sor(utana='3')], [mrow(nyitott='-', pontossag='1.00')], meres_tsv(V, V, V))
        self.assertEqual(self._szint(t, SP.HIBA), [])
        t = self._allapot([ok_sor(utana='3')], [mrow(nyitott='-', pontossag='1.00')], meres_tsv(V, V))
        self.assertTrue(any('a mérés 2 találatot ítél, a számláló ma 3' in u for u in self._szint(t, SP.HIBA)))

    def test_nyitott_kotojel_nulla_utana_nyitott_ok_hiba(self):
        t = self._allapot([ok_sor(utana='0')], [mrow(nyitott='-')], meres_tsv())
        self.assertTrue(any('nyitott ok 0-s számlálóval' in u for u in self._szint(t, SP.HIBA)))

    def test_regi_ot_oszlopos_fejlec_hiba(self):
        self._ir(self._fajlok([ok_sor()], []))
        regi = ('ok_id', 'meres', 'pontossag', 'teljesseg', 'proveniencia')
        self._ir({SP.MERESEK: tabla(regi, ('OK-A', 'naplok/m.tsv', '-', '-', PROV))})
        h = self._szint(SP.allapot_ellenorzes(self.root), SP.HIBA)
        self.assertEqual(len(h), 1)
        self.assertIn('a fejléc eltér', h[0])

    def test_elfogadott_kuszob_alatti_pontossag_jelzes_nem_hiba(self):
        t = self._allapot([ok_sor(utana='10')], [mrow(pontossag='0.50', elfogadva=elf('0.50'))], meres_tsv(*([V] * 5 + [A] * 5)))
        self.assertEqual(self._szint(t, SP.HIBA), [])
        j = self._szint(t, SP.JELZES)
        self.assertEqual(len(j), 1)
        self.assertIn('elfogadott pontosság 0.50 (n=10): DT1212: a szerkesztő 2026-12-14', j[0])

    def test_elfogadas_nelkul_kuszob_alatt_hiba_valtozatlan(self):
        t = self._allapot([ok_sor(utana='10')], [mrow(pontossag='0.50')], meres_tsv(*([V] * 5 + [A] * 5)))
        self.assertTrue(any('a küszöb (0.80) alatt (n=10)' in u for u in self._szint(t, SP.HIBA)))

    def test_elfogadas_nem_oldja_a_nyitott_nullat(self):
        t = self._allapot([ok_sor(utana='0')], [mrow(elfogadva=elf('0.50'))], meres_tsv())
        self.assertTrue(any('nyitott ok 0-s számlálóval' in u for u in self._szint(t, SP.HIBA)))

    def test_elfogadas_nem_oldja_a_kesz_alnegativot(self):
        t = self._allapot([ok_sor(utana='0', allapot='kesz')], [mrow(teljesseg='0.50', elfogadva=elf('1.00'))], meres_tsv(M, AN))
        self.assertTrue(any('ÁLNEGATÍV 1/2' in u for u in self._szint(t, SP.HIBA)))

    def test_elfogadas_nem_oldja_az_elavult_merest(self):
        t = self._allapot([ok_sor(utana='11')], [mrow(pontossag='0.50', elfogadva=elf('0.50'))], meres_tsv(*([V] * 5 + [A] * 5)))
        self.assertTrue(any('a mérés 10 találatot ítél, a számláló ma 11' in u for u in self._szint(t, SP.HIBA)))

    def test_elfogadas_nem_oldja_a_teljesseget(self):
        mero = meres_tsv(*([V] * 3 + [M] * 5 + [AN] * 5))
        t = self._allapot([ok_sor(utana='3')], [mrow(pontossag='1.00', teljesseg='0.50', elfogadva=elf('1.00'))], mero)
        self.assertTrue(any('a teljesség 0.50 a küszöb' in u for u in self._szint(t, SP.HIBA)))

    def _elf_hibak(self, elfogadva, pontossag='0.50'):
        t = self._allapot([ok_sor(utana='10')], [mrow(pontossag=pontossag, elfogadva=elfogadva)],
                          meres_tsv(*([V] * 5 + [A] * 5)))
        return self._szint(t, SP.HIBA)

    def test_elfogadva_rossz_kezdet_hiba(self):
        h = self._elf_hibak('a szerkesztő elfogadta (DT1212)')
        self.assertTrue(any('az `elfogadva` alakja' in u for u in h))

    def test_elfogadva_dt_nelkul_hiba(self):
        h = self._elf_hibak('elfogadott pontosság 0.50 (a szerkesztő szava)')
        self.assertTrue(any('nem hivatkozik döntésre' in u for u in h))

    def test_elfogadva_eltero_ertek_hiba(self):
        h = self._elf_hibak('elfogadott pontosság 0.28 (DT1212)', pontossag='0.50')
        self.assertTrue(any('az elfogadott pontosság 0.28, a mérésből újraszámolva 0.50' in u for u in h))

    def test_elfogadva_dt_f_helyorzo_jo(self):
        self.assertEqual(self._elf_hibak('elfogadott pontosság 0.50 (DT-F241kmod: indok)'), [])

    def test_ures_elfogadva_hiba(self):
        t = self._allapot([ok_sor(utana='10')], [mrow(pontossag='1.00', elfogadva='')], meres_tsv(*[V] * 10))
        self.assertTrue(any('az `elfogadva` mező üres' in u for u in self._szint(t, SP.HIBA)))

    def test_regi_hat_oszlopos_fejlec_hiba(self):
        self._ir(self._fajlok([ok_sor()], []))
        regi = ('ok_id', 'meres', 'pontossag', 'teljesseg', 'nyitott', 'proveniencia')
        self._ir({SP.MERESEK: tabla(regi, ('OK-A', 'naplok/m.tsv', '-', '-', '0', PROV))})
        h = self._szint(SP.allapot_ellenorzes(self.root), SP.HIBA)
        self.assertEqual(len(h), 1)
        self.assertIn('a fejléc eltér', h[0])

    def test_kuszob_feletti_elfogadas_felesleges_figyelmeztetes(self):
        t = self._allapot([ok_sor(utana='10')], [mrow(pontossag='1.00', elfogadva=elf('1.00'))], meres_tsv(*[V] * 10))
        self.assertEqual(self._szint(t, SP.HIBA), [])
        self.assertTrue(any('az elfogadás felesleges' in u for u in self._szint(t, SP.FIGYELMEZTETES)))

    # --- elfogadott teljesség (F241 KI13, D41) ---
    TELJ_MERO = ([V] * 3 + [M] * 3 + [AN] * 7)      # teljesség 3/10 = 0.30, k=10

    def _telj(self, elfogadva_teljesseg, nyitott_szoveg=NYITOTT_N320, mero=None, allapot='nyitott', utana='3'):
        if nyitott_szoveg is not None:
            self._ir({SP.NYITOTT_FELADATOK: nyitott_szoveg})
        return self._allapot([ok_sor(utana=utana, allapot=allapot)],
                             [mrow(pontossag='1.00', teljesseg='0.30', elfogadva_teljesseg=elfogadva_teljesseg)],
                             meres_tsv(*(mero or self.TELJ_MERO)))

    def test_elfogadott_teljesseg_jo_alak_jelzes(self):
        t = self._telj(etelj('0.30'))
        self.assertEqual(self._szint(t, SP.HIBA), [])
        j = [u for u in self._szint(t, SP.JELZES) if 'elfogadott teljesség' in u]
        self.assertEqual(len(j), 1)
        self.assertIn('elfogadott teljesség 0.30 (k=10): DT-F241kielf: a 16 álnegatív', j[0])

    def test_elfogadott_teljesseg_nelkul_hiba_valtozatlan(self):
        t = self._telj('-')
        self.assertTrue(any('a teljesség 0.30 a küszöb' in u for u in self._szint(t, SP.HIBA)))

    def test_elfogadott_teljesseg_rossz_alak_hiba(self):
        t = self._telj('elfogadva (DT1212; lejárat: N320)')
        h = self._szint(t, SP.HIBA)
        self.assertTrue(any('az `elfogadva_teljesseg` alakja' in u for u in h))
        self.assertFalse(any('a teljesség 0.30 a küszöb' in u for u in h))

    def test_elfogadott_teljesseg_dt_nelkul_hiba(self):
        t = self._telj('elfogadott teljesség 0.30 (a kiadás után; lejárat: N320)')
        self.assertTrue(any('nem hivatkozik döntésre' in u for u in self._szint(t, SP.HIBA)))

    def test_elfogadott_teljesseg_lejarat_nelkul_hiba(self):
        t = self._telj('elfogadott teljesség 0.30 (DT1224: a kiadás után)')
        self.assertTrue(any('nem nevez lejáratot' in u for u in self._szint(t, SP.HIBA)))
        self.assertFalse(any('elfogadott teljesség' in u for u in self._szint(t, SP.JELZES)))

    def test_elfogadott_teljesseg_lejart_n_tetel_hiba(self):
        for szoveg in ('# Nyitott\n\n- ~~**N320** — x~~\n',
                       '# Nyitott\n\n- **N320** — x **LEZÁRVA (2026-12-30)**\n',
                       '# Nyitott\n\n- **N319** — más\n\n## Lezárva\n- **N320** — x\n',
                       '# Nyitott\n\n- **N3200** — más tétel\n',
                       None):
            t = self._telj(etelj('0.30'), nyitott_szoveg=szoveg)
            self.assertTrue(any('lejárt' in u for u in self._szint(t, SP.HIBA)), szoveg)
            self.assertFalse(any('elfogadott teljesség' in u for u in self._szint(t, SP.JELZES)), szoveg)

    def test_elfogadott_teljesseg_hianyzo_nyitott_fajl_hiba(self):
        t = self._telj(etelj('0.30'), nyitott_szoveg=None)
        self.assertTrue(any('lejárt' in u for u in self._szint(t, SP.HIBA)))

    def test_elfogadott_teljesseg_eltero_ertek_hiba(self):
        t = self._telj(etelj('0.24'))
        self.assertTrue(any('az elfogadott teljesség 0.24, a mérésből újraszámolva 0.30' in u
                            for u in self._szint(t, SP.HIBA)))

    def test_elfogadott_teljesseg_dt_f_helyorzo_es_szam_is_jo(self):
        for dt in ('DT-F241kielf', 'DT1224'):
            self.assertEqual(self._szint(self._telj(etelj('0.30', dt=dt)), SP.HIBA), [], dt)

    def test_elfogadott_teljesseg_kuszob_folott_felesleges(self):
        mero = [V] * 3 + [M] * 9 + [AN] * 1       # 9/10 = 0.90
        self._ir({SP.NYITOTT_FELADATOK: NYITOTT_N320})
        t = self._allapot([ok_sor(utana='3')], [mrow(pontossag='1.00', teljesseg='0.90',
                                                      elfogadva_teljesseg=etelj('0.90'))], meres_tsv(*mero))
        self.assertEqual(self._szint(t, SP.HIBA), [])
        self.assertTrue(any('az elfogadás felesleges' in u for u in self._szint(t, SP.FIGYELMEZTETES)))

    def test_elfogadott_teljesseg_nem_oldja_a_kesz_alnegativot_es_a_pontossagot(self):
        t = self._telj(etelj('0.30'), allapot='kesz', utana='0')
        self.assertTrue(any('ÁLNEGATÍV 7/10' in u for u in self._szint(t, SP.HIBA)))
        self.assertTrue(any('az elfogadás felesleges' in u for u in self._szint(t, SP.FIGYELMEZTETES)))
        self._ir({SP.NYITOTT_FELADATOK: NYITOTT_N320})
        t = self._allapot([ok_sor(utana='10')], [mrow(pontossag='0.50', elfogadva_teljesseg=etelj('0.30'))],
                          meres_tsv(*([V] * 5 + [A] * 5)))
        self.assertTrue(any('a pontosság 0.50 a küszöb' in u for u in self._szint(t, SP.HIBA)))

    def test_ures_elfogadva_teljesseg_hiba(self):
        t = self._telj('')
        self.assertTrue(any('az `elfogadva_teljesseg` mező üres' in u for u in self._szint(t, SP.HIBA)))

    # --- lejárat: mindkét alak, mindkét mező ---
    def _lj(self, mezo_szoveg, terv=TERV, mezo='telj'):
        self._ir({SP.NYITOTT_FELADATOK: NYITOTT_N320})
        if terv is not None:
            self._ir({SP.TERV_LEPESEK: terv})
        if mezo == 'telj':
            return self._allapot([ok_sor(utana='3')], [mrow(pontossag='1.00', teljesseg='0.30',
                                                            elfogadva_teljesseg=mezo_szoveg)],
                                 meres_tsv(*self.TELJ_MERO))
        return self._allapot([ok_sor(utana='10')], [mrow(pontossag='0.50', elfogadva=mezo_szoveg)],
                             meres_tsv(*([V] * 5 + [A] * 5)))

    def test_lejarat_szal_lepes_nyitott_telj_es_pont_jo(self):
        t = self._lj(etelj('0.30', lejarat='241/KU6'))
        self.assertEqual(self._szint(t, SP.HIBA), [])
        self.assertTrue(any('elfogadott teljesség 0.30' in u for u in self._szint(t, SP.JELZES)))
        t = self._lj(elf_lj('0.50'), mezo='pont')
        self.assertEqual(self._szint(t, SP.HIBA), [])
        self.assertEqual(self._szint(t, SP.FIGYELMEZTETES), [])
        self.assertTrue(any('elfogadott pontosság 0.50' in u for u in self._szint(t, SP.JELZES)))

    def test_lejarat_szal_lepes_lejart_telj_es_pont_hiba(self):
        for lj in ('241/KU5', '241/KU4', '241/NINCS', '999/KU6'):       # kesz, elvetve, hiányzó lépés, hiányzó szál
            t = self._lj(etelj('0.30', lejarat=lj))
            self.assertTrue(any('teljesség lejárt' in u for u in self._szint(t, SP.HIBA)), lj)
            t = self._lj(elf_lj('0.50', lejarat=lj), mezo='pont')
            self.assertTrue(any('pontosság lejárt' in u for u in self._szint(t, SP.HIBA)), lj)
            self.assertFalse(any('elfogadott pontosság 0.50' in u for u in self._szint(t, SP.JELZES)), lj)

    def test_lejarat_hianyzo_terv_tabla_lejart(self):
        t = self._lj(etelj('0.30', lejarat='241/KU6'), terv=None)
        self.assertTrue(any('teljesség lejárt' in u for u in self._szint(t, SP.HIBA)))

    def test_lejarat_kotojeles_lepes_nem_csonkol(self):
        # F241-KU6-KIS-ap: a `241/KU6-b` lejárat a teljes kötőjeles lépésre mutat, nem a `241/KU6`-ra
        self.assertEqual(SP._LEJARAT_RX.search('x; lejárat: 241/KU6-b)').group(1), '241/KU6-b')
        # a KU6 nyitott, a KU6-b nincs a tervben → lejárt (a csonkolt KU6-ra nézve ma nem az)
        t = self._lj(elf_lj('0.50', lejarat='241/KU6-b'), mezo='pont')
        self.assertTrue(any('pontosság lejárt' in u and '241/KU6-b' in u for u in self._szint(t, SP.HIBA)))
        # a KU6-b nyitott, a KU6 kész → nem járt le
        terv = 'szal\tlepes\tleiras\tallapot\n241\tKU6\tlista\tkesz\n241\tKU6-b\tmaradek\tnyitott\n'
        t = self._lj(elf_lj('0.50', lejarat='241/KU6-b'), terv=terv, mezo='pont')
        self.assertEqual(self._szint(t, SP.HIBA), [])

    def test_pontossag_lejarat_n_alak(self):
        t = self._lj(elf_lj('0.50', lejarat='N320'), mezo='pont')
        self.assertEqual(self._szint(t, SP.HIBA), [])
        t = self._lj(elf_lj('0.50', lejarat='N319'), mezo='pont')       # N319 is nyitott a fixture-ben
        self.assertEqual(self._szint(t, SP.HIBA), [])
        t = self._lj(elf_lj('0.50', lejarat='N999'), mezo='pont')
        self.assertTrue(any('pontosság lejárt' in u for u in self._szint(t, SP.HIBA)))

    def test_pontossag_lejarat_nelkul_allapotban_figyelmeztetes_nem_hiba(self):
        t = self._lj(elf('0.50'), mezo='pont')
        self.assertEqual(self._szint(t, SP.HIBA), [])
        self.assertTrue(any('elfogadott pontosság lejárat nélküli; a lejáratot a KU6 listáján kell pótolni' in u
                            for u in self._szint(t, SP.FIGYELMEZTETES)))
        self.assertTrue(any('elfogadott pontosság 0.50' in u for u in self._szint(t, SP.JELZES)))

    def test_n_tetel_nyitott(self):
        self.assertTrue(SP.n_tetel_nyitott(NYITOTT_N320, 'N320'))
        self.assertFalse(SP.n_tetel_nyitott(NYITOTT_N320, 'N32'))
        self.assertFalse(SP.n_tetel_nyitott(None, 'N320'))

    def test_kesz_utana_pozitiv(self):
        t = self._allapot([ok_sor(utana='3', allapot='kesz')], [mrow(pontossag='1.00')])
        self.assertTrue(any('kész ok nem 0-s számlálóval' in u for u in self._szint(t, SP.HIBA)))

    def test_kesz_alnegativ(self):
        t = self._allapot([ok_sor(utana='0', allapot='kesz')], [mrow(teljesseg='0.50')], meres_tsv(M, AN))
        self.assertTrue(any('ÁLNEGATÍV 1/2' in u and 'a „kész” hamis' in u for u in self._szint(t, SP.HIBA)))

    def test_kesz_0_0_jelzes_nem_hiba(self):
        t = self._allapot([ok_sor(utana='0', allapot='kesz')], [mrow()], meres_tsv())
        self.assertEqual(self._szint(t, SP.HIBA), [])
        self.assertTrue(any('a teljesség nem értelmezett (0/0' in u for u in self._szint(t, SP.JELZES)))

    def test_kesz_teljes_megtalalt_rendben(self):
        t = self._allapot([ok_sor(utana='0', allapot='kesz')], [mrow(teljesseg='1.00')], meres_tsv(M, M))
        self.assertEqual(t, [])

    def test_pontossag_kuszob_alatt_nagy_mintan_hiba(self):
        t = self._allapot([ok_sor(utana='10')], [mrow(pontossag='0.50')], meres_tsv(*([V] * 5 + [A] * 5)))
        self.assertTrue(any('a küszöb (0.80) alatt (n=10)' in u for u in self._szint(t, SP.HIBA)))

    def test_pontossag_kuszob_alatt_kis_mintan_csak_figyelmeztetes(self):
        t = self._allapot([ok_sor(utana='5')], [mrow(pontossag='0.60')], meres_tsv(*([V] * 3 + [A] * 2)))
        self.assertEqual(self._szint(t, SP.HIBA), [])
        self.assertTrue(any('kis minta (n=5 < 10): a küszöb nem alkalmazható' in u
                            for u in self._szint(t, SP.FIGYELMEZTETES)))

    def test_kis_minta_jelzes_kuszob_felett(self):
        t = self._allapot([ok_sor(utana='3')], [mrow(pontossag='1.00')], meres_tsv(V, V, V))
        self.assertEqual([(sz, u) for sz, _f, _n, u in t], [(SP.JELZES, 'OK-A: kis minta (n=3 < 10)')])

    def test_teljesseg_kuszob_alatt_nem_kesz_oknal(self):
        mero = meres_tsv(*([V] * 3 + [M] * 5 + [AN] * 5))
        t = self._allapot([ok_sor(utana='3')], [mrow(pontossag='1.00', teljesseg='0.50')], mero)
        self.assertTrue(any('a teljesség 0.50 a küszöb (0.80) alatt (k=10)' in u for u in self._szint(t, SP.HIBA)))
        kis = meres_tsv(*([V] * 3 + [M] * 1 + [AN] * 1))
        t2 = self._allapot([ok_sor(utana='3')], [mrow(pontossag='1.00', teljesseg='0.50')], kis)
        self.assertEqual(self._szint(t2, SP.HIBA), [])
        self.assertTrue(any('kis minta (k=2 < 10)' in u for u in self._szint(t2, SP.FIGYELMEZTETES)))

    def test_tobb_okot_fedo_meres(self):
        mero = meres_tsv(*[V] * 10) + '\t'.join(('L', '99', 'OK-B', A, '-', 'b')) + '\n'
        t = self._allapot([ok_sor(utana='10')], [mrow(pontossag='1.00')], mero)
        self.assertEqual(self._szint(t, SP.HIBA), [])

    def test_alcsoportos_pontossag_es_ok_id_teljesseg(self):
        mero = meres_tsv(*[V] * 10, csoport='alcsoport-1') + '\t'.join(('L', '99', 'OK-A', AN, 'generátor', 'b')) + '\n'
        t = self._allapot([ok_sor(utana='10')], [mrow(pontossag='1.00', teljesseg='0.00')], mero)
        self.assertEqual(self._szint(t, SP.HIBA), [])


class Befagyasztott(FixtureAlap):
    """A `[BEFAGYASZTOTT]` előtagú mérő sor kizárt: egyik hányadosba és az n-be sem számít."""

    BF = SP.BEFAGYASZTOTT_ELOTAG

    @staticmethod
    def _mero(*sorok):
        """sorok: (lap, itelet, bizonyitek) hármasok, csoport OK-A."""
        ki = ['\t'.join(SP.MERES_OSZLOPOK)]
        for i, (lap, it, biz) in enumerate(sorok, 1):
            ki.append('\t'.join((lap, str(i), 'OK-A', it, '-', biz)))
        return '\n'.join(ki) + '\n'

    def _fajlok_bf(self, okok, meresek, mero, bf_idk=('KIRALY-001',)):
        f = self._fajlok(okok, meresek, mero)
        f[SP.BEFAGYASZTAS] = tabla(('id', 'ok', 'dontes', 'datum'), *[(i, 'ok', 'd', '2026-11-12') for i in bf_idk])
        return f

    def _hibak(self, f):
        self._ir(f)
        return self._szint(SP.allapot_ellenorzes(self.root), SP.HIBA)

    def test_befagyasztott_alnegativ_kesz_oknal_nincs_hiba(self):
        mero = self._mero(('lexikon/KIRALY-001_TUDOMANYOS.md', AN, self.BF + ' régi kiadás'))
        f = self._fajlok_bf([ok_sor(utana='0', allapot='kesz')], [mrow()], mero)
        self.assertEqual(self._hibak(f), [])
        t = SP.allapot_ellenorzes(self.root)
        self.assertTrue(any('a teljesség nem értelmezett (0/0' in u for sz, _f, _n, u in t if sz == SP.JELZES))

    def test_befagyasztott_valodi_nem_szamit_az_n_be(self):
        mero = self._mero(('KIRALY-001.md', V, self.BF + ' x'), ('L-002', V, 'b'), ('L-003', V, 'b'))
        s = SP.szamol(SP.meres_sorai(mero))
        self.assertEqual((s['n'], s['kizart'], s[V]), (2, 1, 2))
        f = self._fajlok_bf([ok_sor(utana='2')], [mrow(pontossag='1.00')], mero)
        self.assertEqual(self._hibak(f), [])
        f = self._fajlok_bf([ok_sor(utana='3')], [mrow(pontossag='1.00')], mero)
        self.assertTrue(any('2 találatot ítél, a számláló ma 3' in u for u in self._hibak(f)))

    def test_nem_befagyasztott_id_hiba(self):
        mero = self._mero(('MAS-001.md', V, self.BF + ' x'), ('L-002', V, 'b'))
        f = self._fajlok_bf([ok_sor(utana='1')], [mrow(pontossag='1.00')], mero)
        self.assertTrue(any('a [BEFAGYASZTOTT] jelölt sor lapja (MAS-001) nincs a lap_befagyasztas.tsv-ben' in u
                            for u in self._hibak(f)))

    def test_azonosito_nelkuli_lap_hiba(self):
        mero = self._mero(('lexikon/valami.md', V, self.BF + ' x'), ('L-002', V, 'b'))
        f = self._fajlok_bf([ok_sor(utana='1')], [mrow(pontossag='1.00')], mero)
        self.assertTrue(any('a [BEFAGYASZTOTT] jelölt sor lapja' in u for u in self._hibak(f)))

    def test_okhoz_sorok_csupa_befagyasztott_sajat_csoport_nem_esik_vissza(self):
        # két ok egy TSV-ben: OK-B csak befagyasztott sorral, OK-A normális sorokkal
        sorok = [
            ('L-001', '1', 'OK-A', V, '-', 'b'),
            ('KIRALY-001.md', '2', 'OK-B', V, '-', self.BF + ' régi'),
        ]
        mero = '\n'.join(['\t'.join(SP.MERES_OSZLOPOK)] + ['\t'.join(x) for x in sorok]) + '\n'
        ms = SP.meres_sorai(mero)
        b = SP.okhoz_sorok('OK-B', ms)
        self.assertEqual([r['csoport'] for r in b], ['OK-B'])
        s = SP.szamol(b)
        self.assertEqual((s['n'], s['kizart']), (0, 1))
        self.assertEqual([r['csoport'] for r in SP.okhoz_sorok('OK-A', ms)], ['OK-A'])

    def test_hianyzo_befagyasztas_tabla_hiba(self):
        mero = self._mero(('KIRALY-001.md', V, self.BF + ' x'), ('L-002', V, 'b'))
        f = self._fajlok([ok_sor(utana='1')], [mrow(pontossag='1.00')], mero)
        self.assertTrue(any('KIRALY-001' in u and 'nincs a lap_befagyasztas.tsv-ben' in u for u in self._hibak(f)))

    def test_sor_es_meres_a_kizaras_utan(self):
        self._ir({'naplok/bf.tsv': self._mero(('L-001', V, 'b'), ('L-002', V, 'b'), ('L-003', A, 'b'),
                                              ('KIRALY-001.md', A, self.BF + ' x'),
                                              ('KIRALY-001.md', A, self.BF + ' y'))})
        ut = os.path.join(self.root, 'naplok', 'bf.tsv')
        puffer = io.StringIO()
        with redirect_stdout(puffer):
            kod = SP.main(['--meres', ut, '--sor', 'OK-A'])
        self.assertEqual((kod, puffer.getvalue()), (0, '0.67\t-\n'))
        puffer = io.StringIO()
        with redirect_stdout(puffer):
            SP.main(['--meres', ut])
        self.assertIn('n=3 ', puffer.getvalue())
        self.assertIn('kizárt (befagyasztott) 2', puffer.getvalue())


class Mod(FixtureAlap):
    """A kapu módja és a lefokozás; a CLI kilépési kódja."""

    def _hibas(self, mod):
        # nyitott ok 0-s számlálóval: biztosan HIBA
        f = self._fajlok([ok_sor(utana='0')], [mrow(meres='naplok/m.tsv')], meres_tsv(), mod)
        self._ir(f)

    def test_hianyzo_tabla_es_sor_bukik(self):
        self.assertEqual(SP.kapu_mod(self.root), SP.MOD_BUKIK)
        self._ir({SP.KAPU_MODOK: tabla(MOD_FEJ, ('hash_or', 'figyelmeztet', 'x', '„y”', '2026-01-01'))})
        self.assertEqual(SP.kapu_mod(self.root), SP.MOD_BUKIK)

    def test_mod_olvasasa(self):
        self._ir({SP.KAPU_MODOK: mod_tabla('figyelmeztet')})
        self.assertEqual(SP.kapu_mod(self.root), SP.MOD_FIGYELMEZTET)
        self._ir({SP.KAPU_MODOK: mod_tabla('bukik')})
        self.assertEqual(SP.kapu_mod(self.root), SP.MOD_BUKIK)

    def test_ismeretlen_mod_es_ismetlodo_kapcsolo(self):
        self._ir({SP.KAPU_MODOK: mod_tabla('talan')})
        with self.assertRaises(SP.MeresHiba):
            SP.kapu_mod(self.root)
        sor = (SP.KAPCSOLO, 'bukik', 'x', '„y”', '2026-01-01')
        self._ir({SP.KAPU_MODOK: tabla(MOD_FEJ, sor, sor)})
        with self.assertRaises(SP.MeresHiba):
            SP.kapu_mod(self.root)

    def test_mod_ref_szerint(self):
        a = self._commit({SP.KAPU_MODOK: mod_tabla('figyelmeztet')})
        self._commit({SP.KAPU_MODOK: mod_tabla('bukik')})
        self.assertEqual(SP.kapu_mod(self.root, a), SP.MOD_FIGYELMEZTET)
        self.assertEqual(SP.kapu_mod(self.root), SP.MOD_BUKIK)

    def test_figyelmezteto_mod_lefokoz(self):
        self._hibas('figyelmeztet')
        mod, t = SP.ellenoriz_reszletes(root=self.root)
        self.assertEqual(mod, SP.MOD_FIGYELMEZTET)
        self.assertFalse([x for x in t if x[0] == SP.HIBA])
        self.assertTrue(any(x[0] == SP.FIGYELMEZTETES and x[-1].startswith(SP.LEFOKOZ_ELOTAG) for x in t), t)
        self.assertEqual(self._cli(['--allapot'])[0], 0)

    def test_bukik_mod_hiba_es_kilepes_1(self):
        self._hibas('bukik')
        self.assertTrue(any(x[0] == SP.HIBA for x in SP.ellenoriz(root=self.root)))
        self.assertEqual(self._cli(['--allapot'])[0], 1)

    def test_hianyzo_mod_sor_bukik(self):
        self._hibas(None)
        self.assertEqual(SP.kapu_mod(self.root), SP.MOD_BUKIK)
        self.assertEqual(self._cli(['--allapot'])[0], 1)

    def test_osszesito_sor(self):
        self._hibas('figyelmeztet')
        kod, szoveg = self._cli(['--allapot'])
        self.assertIn('E51 (figyelmeztet): 1 okon HIBA lenne, 0 okon figyelmeztetés, 0 okon jelzés; 0 ok rendben, '
                      'összesen 1', szoveg)

    def test_cli_olvasasi_hiba_2(self):
        self._ir({SP.KAPU_MODOK: mod_tabla('talan'), SP.HIBAOKOK: tabla(OK_FEJ)})
        self.assertEqual(self._cli(['--allapot'])[0], 2)

    def _cli(self, argv):
        regi = SP.ROOT
        SP.ROOT = self.root
        try:
            puffer = io.StringIO()
            with redirect_stdout(puffer):
                kod = SP.main(argv)
            return kod, puffer.getvalue()
        finally:
            SP.ROOT = regi


class Futtat(FixtureAlap):
    """`--futtat`: ál-számláló (a fixture gyökerében egy kis python-szkript)."""

    SZKRIPT = ("import sys\n"
               "print('valami sor 7')\n"
               "print('OK-A nyitott: %s')\n"
               "print(%s)\n")

    def _beallit(self, mert, nyitott, tarolt_utana, tarolt_nyitott):
        szkript = self.SZKRIPT % (nyitott, mert) if nyitott else "print(%s)\n" % mert
        f = self._fajlok([ok_sor(utana=str(tarolt_utana), szamlalo='python szamlalo_x.py')],
                         [mrow(nyitott=str(tarolt_nyitott))])
        f['szamlalo_x.py'] = szkript
        self._ir(f)

    def _cli(self, argv):
        regi = SP.ROOT
        SP.ROOT = self.root
        try:
            puffer = io.StringIO()
            with redirect_stdout(puffer):
                kod = SP.main(argv)
            return kod, puffer.getvalue()
        finally:
            SP.ROOT = regi

    def test_kimenet_ertelmezes(self):
        self.assertEqual(SP.szamlalo_kimenet_ertelmez('x 5\r\nOK-A nyitott: 2\r\n0\r\n'), (0, 2))
        self.assertEqual(SP.szamlalo_kimenet_ertelmez('sor\n0\nOK: 3\n'), (0, 0))
        self.assertEqual(SP.szamlalo_kimenet_ertelmez('OK: 3\n'), (3, 0))
        self.assertEqual(SP.szamlalo_kimenet_ertelmez('semmi\n'), (None, 0))

    def test_egyezes(self):
        self._beallit(0, 2, 0, 2)
        kod, szoveg = self._cli(['--futtat', '--ok', 'OK-A'])
        self.assertEqual(kod, 0, szoveg)
        self.assertIn('rendben OK-A: utana=0, nyitott=2', szoveg)
        self.assertIn('1 ok, 0 eltérés', szoveg)

    def test_eltérés_utana(self):
        self._beallit(4, 0, 3, 0)
        kod, szoveg = self._cli(['--futtat'])
        self.assertEqual(kod, 1)
        self.assertIn('HIBA OK-A: tárolt utana=3 nyitott=0, mért utana=4 nyitott=0', szoveg)
        self.assertIn('1 eltérés', szoveg)

    def test_eltérés_nyitott(self):
        self._beallit(0, 2, 0, 5)
        kod, szoveg = self._cli(['--futtat', '--ok', 'OK-A'])
        self.assertEqual(kod, 1)
        self.assertIn('tárolt utana=0 nyitott=5, mért utana=0 nyitott=2', szoveg)

    def test_kotojel_nyitott_nem_jelez_nyitott_eltérést(self):
        self._beallit(3, 2, 3, '-')
        kod, szoveg = self._cli(['--futtat', '--ok', 'OK-A'])
        self.assertEqual(kod, 0, szoveg)
        self.assertIn('rendben OK-A: utana=3 (a nyitott a mért értékben)', szoveg)
        self._beallit(4, 0, 3, '-')
        kod, szoveg = self._cli(['--futtat', '--ok', 'OK-A'])
        self.assertEqual(kod, 1)

    def test_ismeretlen_ok_2(self):
        self._beallit(0, 0, 0, 0)
        self.assertEqual(self._cli(['--futtat', '--ok', 'NINCS'])[0], 2)

    def test_nem_ad_szamot_hiba(self):
        self._beallit(0, 0, 0, 0)
        self._ir({'szamlalo_x.py': "print('semmi')\n"})
        kod, szoveg = self._cli(['--futtat'])
        self.assertEqual(kod, 1)
        self.assertIn('a számláló nem adott számot', szoveg)


class Sor(FixtureAlap):
    def test_sor_mezok(self):
        self._ir({'naplok/pontcim.tsv': meres_tsv(*[V] * 2 + [A], csoport='pontcim')})
        regi = SP.ROOT
        puffer = io.StringIO()
        with redirect_stdout(puffer):
            kod = SP.main(['--meres', os.path.join(self.root, 'naplok', 'pontcim.tsv'), '--sor', 'pontcim'])
        self.assertEqual((kod, puffer.getvalue()), (0, '0.67\t-\n'))
        self.assertEqual(SP.ROOT, regi)


class Diff(FixtureAlap):
    """(B): a hatályos ok mérő TSV-je szerepel a base..head diffben."""

    def _alap(self):
        return self._commit(self._fajlok([ok_sor(utana='3', szamlalo='python x.py')], [mrow(pontossag='1.00')]))

    def test_regi_valtozatlan_ok_nem_kap_b_hibat(self):
        a = self._alap()
        b = self._commit({'naplok/mas.txt': 'x\n'})
        self.assertEqual(SP.ellenoriz(a, b, self.root), [x for x in SP.ellenoriz(None, None, self.root)])
        self.assertEqual(SP.diff_ellenorzes(a, b, self.root), [])

    def test_hatalyos_ok_meresenek_nincs_a_diffben(self):
        a = self._alap()
        b = self._commit({SP.HIBAOKOK: tabla(OK_FEJ, ok_sor(utana='3', szamlalo='python y.py'))})
        h = [x for x in SP.diff_ellenorzes(a, b, self.root)]
        self.assertEqual(len(h), 1)
        self.assertIn('a hatályos ok mérése nem friss: a mérő TSV (naplok/m.tsv) nem szerepel a diffben', h[0][-1])
        self.assertTrue(any(t[0] == SP.HIBA and 'nem friss' in t[3] for t in SP.ellenoriz(a, b, self.root)))

    def test_hatalyos_ok_friss_merese_rendben(self):
        a = self._alap()
        b = self._commit({SP.HIBAOKOK: tabla(OK_FEJ, ok_sor(utana='3', szamlalo='python y.py')),
                          'naplok/m.tsv': meres_tsv(V, V, V) + '\t'.join(('L', '9', 'OK-B', A, '-', 'b')) + '\n'})
        self.assertEqual(SP.diff_ellenorzes(a, b, self.root), [])

    def test_uj_ok_meres_nelkul_nem_duplazott(self):
        a = self._alap()
        b = self._commit({SP.HIBAOKOK: tabla(OK_FEJ, ok_sor(utana='3'), ok_sor('OK-B', utana='3'))})
        self.assertEqual(SP.diff_ellenorzes(a, b, self.root), [])   # az (A) jelzi a 4. szabállyal
        self.assertTrue(any('OK-B: nincs számláló-mérés' in t[3] for t in SP.ellenoriz(a, b, self.root)))

    def test_valtozott_elfogadas_mero_tsv_nelkul_hiba(self):
        a = self._alap()
        b = self._commit({SP.MERESEK: tabla(MERESEK_FEJ, mrow(pontossag='1.00', elfogadva=elf_lj('1.00')))})
        h = SP.diff_ellenorzes(a, b, self.root)
        self.assertEqual(len(h), 1)
        self.assertIn('a hatályos ok mérése nem friss', h[0][-1])

    def test_pontossag_lejarat_nelkul_diffben_hiba_uj_es_valtozott(self):
        a = self._alap()
        for elf_sz in (elf('1.00'),):
            b = self._commit({SP.MERESEK: tabla(MERESEK_FEJ, mrow(pontossag='1.00', elfogadva=elf_sz)),
                              'naplok/m.tsv': meres_tsv(V, V, V) + '\t'.join(('L', '9', 'OK-B', A, '-', 'b')) + '\n'})
            h = SP.diff_ellenorzes(a, b, self.root)
            self.assertTrue(any('nem nevez lejáratot' in x[-1] for x in h), h)
            # változatlan, lejárat nélküli régi sor már nem kap (B) hibát
            c = self._commit({'naplok/mas.txt': 'x\n'})
            self.assertEqual([x for x in SP.diff_ellenorzes(b, c, self.root) if 'nem nevez' in x[-1]], [])
            # megváltozott (szöveg módosul), még mindig lejárat nélkül: hiba
            d = self._commit({SP.MERESEK: tabla(MERESEK_FEJ, mrow(pontossag='1.00', elfogadva=elf_sz + ' ujabb'))})
            self.assertTrue(any('nem nevez lejáratot' in x[-1] for x in SP.diff_ellenorzes(c, d, self.root)))
            # lejárattal rendben
            e = self._commit({SP.MERESEK: tabla(MERESEK_FEJ, mrow(pontossag='1.00', elfogadva=elf_lj('1.00')))})
            self.assertFalse(any('nem nevez' in x[-1] for x in SP.diff_ellenorzes(d, e, self.root)))

    def _regi_alap(self, elfogadva='-'):
        """Base a bevezetés előtti, 7 oszlopos `szamlalo_meresek.tsv`-sémával."""
        regi_fej = SP.REGI_MERESEK_OSZLOPOK
        f = self._fajlok([ok_sor(utana='3')], [])
        f[SP.MERESEK] = tabla(regi_fej, ('OK-A', 'naplok/m.tsv', '1.00', '-', '0', elfogadva, PROV))
        return self._commit(f)

    def test_regi_semaju_base_nem_tesz_hatalyossa_es_nincs_lejarat_hiba(self):
        regi_elf = elf('0.50')      # a régi, lejárat nélküli elfogadás (pl. a pontcim sor)
        a = self._regi_alap(regi_elf)
        b = self._commit({SP.MERESEK: tabla(MERESEK_FEJ, mrow(pontossag='1.00', elfogadva=regi_elf))})
        self.assertEqual(SP.diff_ellenorzes(a, b, self.root), [])

    def test_regi_semaju_base_az_elso_elfogadott_teljesseg_nem_valtozas(self):
        a = self._regi_alap()
        b = self._commit({SP.MERESEK: tabla(MERESEK_FEJ, mrow(pontossag='1.00', elfogadva_teljesseg=etelj('0.30')))})
        self.assertEqual(SP.diff_ellenorzes(a, b, self.root), [])

    def test_regi_semaju_base_valtozott_elfogadas_tovabbra_is_hatalyos(self):
        a = self._regi_alap()
        b = self._commit({SP.MERESEK: tabla(MERESEK_FEJ, mrow(pontossag='1.00', elfogadva=elf_lj('1.00')))})
        h = SP.diff_ellenorzes(a, b, self.root)
        self.assertTrue(any('a hatályos ok mérése nem friss' in x[-1] for x in h))

    def test_uj_semaju_base_valtozott_elfogadott_teljesseg_friss_merest_kiván(self):
        a = self._commit(self._fajlok([ok_sor(utana='3')], [mrow(pontossag='1.00')]))
        b = self._commit({SP.MERESEK: tabla(MERESEK_FEJ, mrow(pontossag='1.00', elfogadva_teljesseg=etelj('0.30')))})
        h = SP.diff_ellenorzes(a, b, self.root)
        self.assertEqual(len(h), 1)
        self.assertIn('a hatályos ok mérése nem friss', h[0][-1])

    def test_valtozott_elfogadas_mero_tsvvel_rendben(self):
        a = self._alap()
        b = self._commit({SP.MERESEK: tabla(MERESEK_FEJ, mrow(pontossag='1.00', elfogadva=elf_lj('1.00'))),
                          'naplok/m.tsv': meres_tsv(V, V, V) + '\t'.join(('L', '9', 'OK-B', A, '-', 'b')) + '\n'})
        self.assertEqual(SP.diff_ellenorzes(a, b, self.root), [])

    def test_keszre_valtas_hatalyos(self):
        a = self._commit(self._fajlok([ok_sor(utana='0')], [mrow()], meres_tsv()))
        b = self._commit({SP.HIBAOKOK: tabla(OK_FEJ, ok_sor(utana='0', allapot='kesz'))})
        self.assertTrue(any('nem friss' in t[-1] for t in SP.diff_ellenorzes(a, b, self.root)))

    def test_valtozott_elfogadott_teljesseg_mero_tsv_nelkul_hiba(self):
        a = self._alap()
        b = self._commit({SP.MERESEK: tabla(MERESEK_FEJ, mrow(pontossag='1.00', elfogadva_teljesseg=etelj('0.30')))})
        h = SP.diff_ellenorzes(a, b, self.root)
        self.assertEqual(len(h), 1)
        self.assertIn('a hatályos ok mérése nem friss', h[0][-1])

    def test_valtozott_elfogadott_teljesseg_mero_tsvvel_rendben(self):
        a = self._alap()
        b = self._commit({SP.MERESEK: tabla(MERESEK_FEJ, mrow(pontossag='1.00', elfogadva_teljesseg=etelj('0.30'))),
                          'naplok/m.tsv': meres_tsv(V, V, V) + '\t'.join(('L', '9', 'OK-B', A, '-', 'b')) + '\n'})
        self.assertEqual(SP.diff_ellenorzes(a, b, self.root), [])

    def test_elfogadott_teljesseg_dontesszam_csere_nem_valtozas(self):
        ok = {'a': {'szamlalo': 's', 'allapot': 'nyitott'}}
        def m(t):
            return {'a': (1, {'elfogadva': '-', 'elfogadva_teljesseg': t})}
        self.assertEqual(SP.hatalyos_sorok(ok, ok, m(etelj('0.30', dt='DT-F241kielf')), m(etelj('0.30', dt='DT1224'))), [])
        self.assertEqual(SP.hatalyos_sorok(ok, ok, m(etelj('0.30')), m(etelj('0.30', lejarat='N321'))), ['a'])

    def test_ref_az_allapotra(self):
        a = self._alap()
        self._commit({SP.HIBAOKOK: tabla(OK_FEJ, ok_sor(utana='0'))})   # a HEAD-ben nyitott+0
        self.assertEqual([x for x in SP.allapot_ellenorzes(self.root, a) if x[0] == SP.HIBA], [])
        self.assertTrue([x for x in SP.allapot_ellenorzes(self.root, 'HEAD') if x[0] == SP.HIBA])


class SzabalyBekotes(FixtureAlap):
    """Az E51 a szabalyok.py-ban: a kapulistában áll, push-eseménynél üres."""

    def _szabalyok(self):
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ellenorzes'))
        import szabalyok
        return szabalyok

    def test_e51_bekotve(self):
        sz = self._szabalyok()
        self.assertEqual(sz.SZINT['E51'], 'HIBA')
        self.assertIn('E51', sz.FAJLSZINTU_SZABALYOK)
        self.assertIn('E51', sz.SZABALY_LEIRAS)
        self.assertNotIn('E51', sz.SZABALYOK_FUGGVENYEI)   # a futtat.py hívja, mint az E49-et

    def test_push_esemenynel_ures(self):
        sz = self._szabalyok()
        self._ir(self._fajlok([ok_sor(utana='0')], [mrow()], meres_tsv()))
        self.assertEqual(sz.e51_szamlalo_pontossag('', '', 'push', root=self.root), [])

    def test_nem_push_esemenynel_az_allapot_mukodik(self):
        sz = self._szabalyok()
        self._ir(self._fajlok([ok_sor(utana='0')], [mrow()], meres_tsv(), 'bukik'))
        t = sz.e51_szamlalo_pontossag(None, None, 'pull_request', root=self.root)
        self.assertEqual([x.szint for x in t], ['HIBA'])
        self._ir({SP.KAPU_MODOK: mod_tabla('figyelmeztet')})
        t = sz.e51_szamlalo_pontossag(None, None, 'pull_request', root=self.root)
        self.assertEqual([x.szint for x in t], ['FIGYELMEZTETES'])

    def test_jelzes_nem_talalat(self):
        sz = self._szabalyok()
        self._ir(self._fajlok([ok_sor(utana='0', allapot='kesz')], [mrow()], meres_tsv(), 'bukik'))
        self.assertEqual(sz.e51_szamlalo_pontossag(None, None, 'pull_request', root=self.root), [])

    def test_ismeretlen_ref_csak_allapot(self):
        sz = self._szabalyok()
        self._ir(self._fajlok([ok_sor(utana='3')], [mrow(pontossag='1.00')], meres_tsv(V, V, V), 'bukik'))
        self._git('add', '-A')
        self._git('commit', '-q', '-m', 'x')
        self.assertEqual(sz.e51_szamlalo_pontossag('nincs-ilyen-ref', 'HEAD', 'pull_request', root=self.root), [])


class DontesHivatkozas(unittest.TestCase):
    def test_dontes_regex(self):
        for j in ('DT1212', 'DT-F241kelf', 'DT-F12'):
            self.assertTrue(SP._DONTES_RX.search('(%s: x)' % j), j)
        for r in ('ADT3', 'DTX9', 'DT', 'DT-Fkelf'):
            self.assertFalse(SP._DONTES_RX.search(r), r)

    def test_dontesszam_csere_nem_valtozas(self):
        ok = {'a': {'szamlalo': 's', 'allapot': 'nyitott'}}
        def m(t):
            return {'a': (1, {'elfogadva': t})}
        e1 = 'elfogadott pontosság 0.28 (DT-F241kelf: x)'
        e2 = 'elfogadott pontosság 0.28 (DT1212: x)'
        e3 = 'elfogadott pontosság 0.28 (DT1212: más szöveg)'
        self.assertEqual(SP.hatalyos_sorok(ok, ok, m(e1), m(e2)), [])
        self.assertEqual(SP.hatalyos_sorok(ok, ok, m(e1), m(e3)), ['a'])


if __name__ == '__main__':
    unittest.main(verbosity=1)
