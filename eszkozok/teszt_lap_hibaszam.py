#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
teszt_lap_hibaszam.py -- F241-KI16.4: a lapszintű hibaszám kapujának (E56, `eszkozok/lap_hibaszam.py`) tesztjei.

T1–T7: a terv 5. pontjának hét bukási feltétele, mindegyik egy bukó esettel és a zöld párjával; T8: a teljes zöld út
(kivételes tábla, egyező sha, nincs növekedés, KI18-kapu); T9: a TEREMT-001/ANTROP-001 „nem nő” és a kivétel-szabály
(a kivétel nem nulla; a kész állapot csak kivétel nélkül); T10–T11 (KI22.17): a mért lapok az `adat/motivumok.tsv`-ből,
a nem generálható lapok okkal, és a `--generalj` (hamis `general.py`-vel). Mind szintetikus fixtúrán: ideiglenes git-repó, csonk
számláló-modulok, kézzel írt lapok; lapgen nincs. A negatív eset a fontosabb: a hibás kapu mindent átenged.

Futtatás: python eszkozok/teszt_lap_hibaszam.py
"""
import io
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
import unittest.mock

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lap_hibaszam as LH  # noqa: E402

TS = '2026-12-21T00:00:00Z'
NEGY = ('HAMART-001', 'ISTENTISZT-001', 'TEREMT-001', 'ANTROP-001')
UJ_OT = ('KIRALY-001', 'ALVIL-001', 'MENNY-001', 'HODIT-001', 'TEREMT-002')


ELOF = 'id\tigehely\tstrong\nHAMART-001\t1Móz 1:1\tH1\n'


def motivumok_tsv(ids):
    return '# próba\nid\tazonossag_tipusa\n' + ''.join('%s\tlexikai\n' % i for i in ids)

# Csonk számláló: a lap minden `HIBA <OK>` sora egy találat; a modul csak a saját okait adja.
CSONK = '''# -*- coding: utf-8 -*-
OK_IDK = %r


def talalatok(lap_id, szoveg):
    ki = []
    for n, s in enumerate(szoveg.split('\\n'), 1):
        s = s.strip()
        if s.startswith('HIBA ') and s[5:] in OK_IDK:
            ki.append((s[5:], n, s))
    return ki
'''

DONTESEK_PROBA = ('| # | Feladat |\n|---|---|\n| DT1240 | KI-ATLAG HAMART-001 próba |\n'
                  '| DT1241 | NEV-DOMAIN ISTENTISZT-001 |\n')
HIBAOK_FEJ = 'ok_id\tleiras\tlanc_pont\tszamlalo\telotte\tutana\tallapot\tproveniencia'


class Repo:
    """Ideiglenes git-repó a kapu fixtúrájához; a `main` ág az alap (az origin/main helyett)."""

    def __init__(self, kapu_az_alapon=True):
        self.dir = tempfile.mkdtemp(prefix='lap_hibaszam_')
        self.git('init', '-q', '-b', 'main')
        self.mero = os.path.join(self.dir, 'eszkozok', 'ki16_szamlalo')
        self.lapok = tempfile.mkdtemp(prefix='lap_hibaszam_lap_')
        self.ir('eszkozok/lapgen/gen.py', "BE = 'adat/be.tsv'\nKAPU = 'adat/hibaokok.tsv'\n")
        self.ir('adat/be.tsv', 'id\tertek\n1\ta\n')
        self.ir('adat/terv_taskok.tsv', 'szal\ttask\n')
        self.ir(LH.MOTIVUMOK, motivumok_tsv(NEGY))
        self.ir('motivumok/HAMART-001.md', '# HAMART-001\n')
        self.ir('docs.md', 'x\n')
        self.ir('.gitignore', '__pycache__/\n')
        self.ir('DONTESEK.md', DONTESEK_PROBA)
        self.ir(LH.DONTES_UJ_MAPPA + '/proba.md', '| DT-F241kikapu | KI-ATLAG HAMART-001; F-TART TEREMT-001 |\n')
        self.ir(LH.TABLA, '# lap_hibaszam\n' + '\t'.join(LH.TABLA_OSZLOPOK) + '\n')
        self.ir(LH.KIVETELEK, '# kivételek\n' + '\t'.join(LH.KIVETEL_OSZLOPOK) + '\n')
        self.ir(LH.HIBAOKOK, HIBAOK_FEJ + '\n')
        if kapu_az_alapon:
            self.ir('eszkozok/lap_hibaszam.py', '# a kapu az alapon\n')
        for nev in LH.MERO_MODULOK:
            self.ir('eszkozok/ki16_szamlalo/%s.py' % nev, CSONK % (LH.OKOK_RETEG[nev],))
        self.commit('alap')
        self.git('checkout', '-q', '-b', 'pr')

    def git(self, *args):
        return subprocess.check_output(['git', '-c', 'user.name=t', '-c', 'user.email=t@t', '-c', 'core.autocrlf=false']
                                       + list(args), cwd=self.dir, stderr=subprocess.DEVNULL).decode('utf-8')

    def ir(self, ut, szoveg):
        p = os.path.join(self.dir, *ut.split('/'))
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, 'w', encoding='utf-8', newline='\n') as f:
            f.write(szoveg)

    def olvas(self, ut):
        with open(os.path.join(self.dir, *ut.split('/')), encoding='utf-8') as f:
            return f.read()

    def commit(self, uzenet):
        self.git('add', '-A')
        self.git('commit', '-q', '--allow-empty', '-m', uzenet)
        return self.git('rev-parse', 'HEAD').strip()

    def lap(self, lap_id, hibak=(), extra=''):
        """A lap írása a lapmappába: a `hibak` okonként egy-egy `HIBA <OK>` sor."""
        p = os.path.join(self.lapok, 'lexikon', '%s_TUDOMANYOS.md' % lap_id)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, 'w', encoding='utf-8', newline='\n') as f:
            f.write('# %s\n\nSzöveg.%s\n' % (lap_id, extra) + ''.join('HIBA %s\nJELÖLT %s\n' % (o, o) for o in hibak))

    def lapok_ir(self, hibak=None, kimaradt=None):
        """A motívumlista lapjai a lapmappába; a `kimaradt` ({lap: ok}) lapok helyett `NEM_GENERALHATO.tsv` sor."""
        hibak, kimaradt = hibak or {}, kimaradt or {}
        shutil.rmtree(os.path.join(self.lapok, 'lexikon'), ignore_errors=True)
        for l in LH.lapok(self.dir):
            if l not in kimaradt:
                self.lap(l, hibak.get(l, ()))
        self.nem_generalhato(kimaradt)

    def nem_generalhato(self, kimaradt):
        with open(os.path.join(self.lapok, LH.NEM_GENERALHATO), 'w', encoding='utf-8', newline='\n') as f:
            f.write('lap\tok\n' + ''.join('%s\t%s\n' % x for x in kimaradt.items()))

    def fej_ir(self, hash_=None):
        """A lapok mappájába a `FEJ` fájl: a generálás commitja (alap: a repó mai HEAD-je)."""
        with open(os.path.join(self.lapok, 'FEJ'), 'w', encoding='utf-8', newline='\n') as f:
            f.write((hash_ or self.git('rev-parse', 'HEAD').strip()) + '\n')

    def mer(self, hibak=None, uzenet='mérés', kimaradt=None):
        self.lapok_ir(hibak, kimaradt)
        self.fej_ir()
        LH.meres(self.dir, self.lapok, 'HEAD', mero_konyvtar=self.mero, ts=TS)
        return self.commit(uzenet)

    def kapu(self, **kw):
        kw.setdefault('alap', 'main')
        kw.setdefault('mero_konyvtar', self.mero)
        return LH.ellenoriz(self.dir, **kw)

    def alapra_olvaszt(self):
        """A pr ág a main-re (mint egy merge), új pr ág nyílik."""
        self.git('checkout', '-q', 'main')
        self.git('merge', '-q', '--no-ff', '-m', 'merge', 'pr')
        self.git('branch', '-q', '-D', 'pr')
        self.git('checkout', '-q', '-b', 'pr')

    def torol(self):
        shutil.rmtree(self.dir, ignore_errors=True)
        shutil.rmtree(self.lapok, ignore_errors=True)


def feltetelek(buk):
    return sorted({b[0] for b in buk})


ALAP_HIBAK = {'HAMART-001': ('KI-ATLAG', 'KI-ATLAG', 'PROZA-TENY'), 'ISTENTISZT-001': ('NEV-DOMAIN',),
              'TEREMT-001': ('F-TART', 'F-TART'), 'ANTROP-001': ('K-INDOK',)}


class Alap(unittest.TestCase):
    def setUp(self):
        self.r = Repo()

    def tearDown(self):
        self.r.torol()

    def alapmeres(self):
        """Mérés a pr ágon, beolvasztva a main-re: a további PR-ok alapja."""
        self.r.mer(ALAP_HIBAK)
        self.r.alapra_olvaszt()


class T1Elavult(Alap):
    def test_bukik_lapbemenet_a_meres_utan(self):
        self.r.mer(ALAP_HIBAK)
        self.r.ir('adat/be.tsv', 'id\tertek\n1\tb\n')
        self.r.commit('lapbemenet a mérés után')
        buk, _ = self.r.kapu()
        self.assertIn('F1', feltetelek(buk))

    def test_bukik_merő_a_meres_utan(self):
        self.alapmeres()
        self.r.ir('eszkozok/ki16_szamlalo/adat.py', CSONK % (LH.OKOK_RETEG['adat'],) + '# szűkítés\n')
        self.r.commit('mérő a mérés után')
        buk, _ = self.r.kapu()
        self.assertIn('F1', feltetelek(buk))

    def test_bukik_nincs_meres_lapbemenet_valtozott(self):
        # „nem tudom” sosem zöld: a lapbemenet változott, mérés nincs -- a CI-módban is BUKÁS
        self.r.ir('motivumok/HAMART-001.md', '# HAMART-001\nÚj mondat.\n')
        self.r.commit('próza, mérés nélkül')
        buk, _ = self.r.kapu(kotelezo=False, valtozott=['motivumok/HAMART-001.md'])
        self.assertIn('F1', feltetelek(buk))

    def test_bukik_cli_ures_tabla(self):
        self.r.ir('docs.md', 'y\n')
        self.r.commit('csak doku')
        buk, _ = self.r.kapu(kotelezo=True)
        self.assertIn('F1', feltetelek(buk))

    def test_bukik_merés_eltunt(self):
        self.alapmeres()
        self.r.ir(LH.TABLA, '\t'.join(LH.TABLA_OSZLOPOK) + '\n')
        self.r.commit('a mérés törölve')
        buk, _ = self.r.kapu(kotelezo=False, valtozott=[LH.TABLA])
        self.assertIn('F1', feltetelek(buk))

    def test_bukik_feloldhatatlan_alap(self):
        buk, _ = self.r.kapu(alap='nincs-ilyen-ref')
        self.assertIn('F1', feltetelek(buk))

    def test_zold_lapbemenet_a_meres_elott(self):
        self.r.ir('adat/be.tsv', 'id\tertek\n1\tb\n')
        self.r.commit('lapbemenet')
        self.r.mer(ALAP_HIBAK)
        buk, _ = self.r.kapu()
        self.assertEqual(buk, [])

    def test_zold_nem_lapbemenet_a_meres_utan(self):
        self.r.mer(ALAP_HIBAK)
        self.r.ir('adat/terv_taskok.tsv', 'szal\ttask\n241\tKI16.4\n')   # kapu-/tervtábla, nem lapbemenet
        self.r.ir('adat/hibaokok.tsv', HIBAOK_FEJ + '\n')
        self.r.commit('tervtábla')
        buk, _ = self.r.kapu()
        self.assertEqual(buk, [])


SAB = 'adat/lapgen_sablonok.tsv'
NAPLO = 'adat/szamkiosztas_naplo.tsv'
SAB_FEJ = '\t'.join(('kulcs', 'mondat', 'parameterek', 'szakasz', 'eredet', 'dontes')) + '\n'
NAPLO_FEJ = '\t'.join(('helyorzo', 'vegleges', 'datum', 'forras')) + '\n'


def sab_tsv(dontes='DT-F241dnr, N-F241uvb', mondat='Mondat egy.', masik='x'):
    return '# sablonok\n' + SAB_FEJ + '\t'.join(('a.b', mondat, '-', '1', 'uj', 'a szerkesztő szava (%s)' % dontes)) + '\n' \
        + '\t'.join(('c.d', masik, '-', '1', 'regi', '-')) + '\n'


def naplo_tsv(*parok):
    return NAPLO_FEJ + ''.join('%s\t%s\t2026-12-29\tproba\n' % p for p in parok)


class T1Szamkiosztas(Alap):
    """F1-felmentés: a számkiosztó Action helyőrző-cseréje a lapra nem kerülő oszlopban nem kér újramérést."""
    PAROK = (('DT-F241dnr', 'DT1427'), ('N-F241uvb', 'N383'))

    def setUp(self):
        super().setUp()
        r = self.r
        r.ir('eszkozok/lapgen/gen.py', r.olvas('eszkozok/lapgen/gen.py') + "SAB = '%s'\nMASIK = 'adat/masik.tsv'\n" % SAB)
        r.ir(SAB, sab_tsv())
        r.ir('adat/masik.tsv', 'id\tdontes\n1\tDT-F241dnr\n')
        r.ir(NAPLO, naplo_tsv(('DT-F30a', 'DT30')))
        r.commit('sablonok')
        r.mer()

    def kiosztas(self, parok=None, ag_parok=None, **valtozas):
        """A main (origin/main) naplója és az ág változása; `ag_parok`: csak az ág naplójában álló párok."""
        r = self.r
        fej = r.git('rev-parse', 'HEAD').strip()
        r.git('checkout', '-q', '-B', 'fo', fej)
        r.ir(NAPLO, naplo_tsv(('DT-F30a', 'DT30'), *(self.PAROK if parok is None else parok)))
        r.commit('szamkiosztas a main-en')
        r.git('update-ref', 'refs/remotes/origin/main', 'HEAD')
        r.git('checkout', '-q', 'pr')
        if ag_parok is not None:
            r.ir(NAPLO, naplo_tsv(('DT-F30a', 'DT30'), *ag_parok))
        for ut, sz in valtozas.items():
            r.ir({'sab': SAB, 'masik': 'adat/masik.tsv'}[ut], sz)
        r.commit('csere')

    def elavult(self):
        return [u for f, _fa, _s, u in self.r.kapu()[0] if f == 'F1']

    def test_zold_tiszta_szamkiosztas(self):
        self.kiosztas(sab=sab_tsv('DT1427, N383'))
        with unittest.mock.patch('sys.stdout', new_callable=io.StringIO) as ki:
            self.assertEqual([], self.elavult())
        self.assertIn(SAB, ki.getvalue())

    def test_bukik_egy_betu_elteres(self):
        self.kiosztas(sab=sab_tsv('DT1427, N383', masik='y'))
        self.assertTrue(self.elavult())

    def test_bukik_sorveg_elteres(self):
        self.kiosztas(sab=sab_tsv('DT1427, N383') + '\n')
        self.assertTrue(self.elavult())

    def test_bukik_csere_lapra_kerulo_mezoben(self):
        self.r.ir(SAB, sab_tsv(mondat='Lásd DT-F241dnr.'))
        self.r.commit('helyőrző a mondatban')
        self.r.mer()
        self.kiosztas(sab=sab_tsv('DT1427, N383', mondat='Lásd DT1427.'))
        self.assertTrue(self.elavult())

    def test_bukik_naploban_nem_szereplo_par(self):
        self.kiosztas(sab=sab_tsv('DT1427, N999'))
        self.assertTrue(self.elavult())

    def test_bukik_par_csak_az_ag_naplojaban(self):
        self.kiosztas(parok=(), ag_parok=self.PAROK, sab=sab_tsv('DT1427, N383'))
        self.assertTrue(self.elavult())

    def test_bukik_nincs_origin_main(self):
        self.kiosztas(sab=sab_tsv('DT1427, N383'))
        self.r.git('update-ref', '-d', 'refs/remotes/origin/main')
        self.assertTrue(self.elavult())

    def test_bukik_elotag_azonosito(self):
        self.kiosztas(parok=(('DT-F241dn', 'DT14'), ('N-F241uvb', 'N383')), sab=sab_tsv('DT14r, N383'))
        self.assertTrue(self.elavult())

    def test_bukik_masik_lapbemenet_csereje(self):
        self.kiosztas(sab=sab_tsv('DT1427, N383'), masik='id\tdontes\n1\tDT1427\n')
        u = self.elavult()
        self.assertTrue(u)
        self.assertIn('adat/masik.tsv', u[0])


class T2Kezi(Alap):
    def test_bukik_kezzel_irt_szam(self):
        self.r.mer(ALAP_HIBAK)
        t = self.r.olvas(LH.TABLA).replace('KI-ATLAG\tHAMART-001\t2\t', 'KI-ATLAG\tHAMART-001\t1\t')
        self.r.ir(LH.TABLA, t)
        self.r.commit('kézi szám')
        buk, _ = self.r.kapu()
        self.assertIn('F2', feltetelek(buk))

    def test_bukik_kezi_proveniencia(self):
        self.r.mer(ALAP_HIBAK)
        sorok = self.r.olvas(LH.TABLA).split('\n')
        sorok = [s if not s.startswith('KI-ATLAG\tHAMART-001') else '\t'.join(s.split('\t')[:5] + ['manual']) for s in sorok]
        self.r.ir(LH.TABLA, '\n'.join(sorok))
        self.r.commit('manual')
        buk, _ = self.r.kapu()
        self.assertIn('F2', feltetelek(buk))

    def test_bukik_hianyzo_talalatlista(self):
        fej_elotte = self.r.git('rev-parse', 'HEAD').strip()[:7]
        fej = self.r.mer(ALAP_HIBAK)
        lista = [f for f in os.listdir(os.path.join(self.r.dir, *LH.LISTA_MAPPA.split('/')))]
        self.assertEqual(sorted(lista), [fej_elotte + '.tsv', fej_elotte + '_kimaradt.tsv'])
        os.remove(os.path.join(self.r.dir, *LH.lista_ut(fej_elotte).split('/')))
        self.r.commit('lista törölve %s' % fej[:7])
        buk, _ = self.r.kapu()
        self.assertIn('F2', feltetelek(buk))

    def test_bukik_lapon_ujraszamolva_mas(self):
        self.r.mer(ALAP_HIBAK)
        self.r.lap('HAMART-001', ('KI-ATLAG',))   # a lap ma más, mint a mért
        buk, _ = self.r.kapu(elonezet=self.r.lapok)
        self.assertIn('F2', feltetelek(buk))

    def test_bukik_hianyzo_szamlalo_modul(self):
        self.r.mer(ALAP_HIBAK)
        ures = tempfile.mkdtemp(prefix='lap_hibaszam_mero_')
        try:
            buk, _ = self.r.kapu(elonezet=self.r.lapok, mero_konyvtar=ures)
        finally:
            shutil.rmtree(ures, ignore_errors=True)
        self.assertIn('F2', feltetelek(buk))

    def test_zold_gep_irta(self):
        self.r.mer(ALAP_HIBAK)
        buk, _ = self.r.kapu(elonezet=self.r.lapok)
        self.assertEqual(buk, [])


class T3No(Alap):
    def test_bukik_novekedes(self):
        self.alapmeres()
        hibak = dict(ALAP_HIBAK, **{'ISTENTISZT-001': ('NEV-DOMAIN', 'NEV-DOMAIN')})
        self.r.ir('adat/be.tsv', 'id\tertek\n1\tc\n')
        self.r.commit('lapbemenet')
        self.r.mer(hibak)
        buk, _ = self.r.kapu()
        self.assertEqual(feltetelek(buk), ['F3'])

    def test_zold_csokkenes(self):
        self.alapmeres()
        hibak = dict(ALAP_HIBAK, **{'HAMART-001': ('KI-ATLAG', 'PROZA-TENY')})
        self.r.ir('adat/be.tsv', 'id\tertek\n1\tc\n')
        self.r.commit('lapbemenet')
        self.r.mer(hibak)
        buk, _ = self.r.kapu()
        self.assertEqual(buk, [])


class T3MeroValt(Alap):
    """F3 mérőváltozásnál (KI16.7-M): a fejet az alap új mérővel újramért számához mérjük; három eset."""

    def _alap_rejtett(self):
        """Alap: a HAMART-001 lapon egy `REJTETT` sor, amelyet a régi mérő nem lát; mérés, main-re olvasztás."""
        self.ok = LH.OKOK_RETEG['generator'][0]
        r = self.r
        r.lapok_ir(ALAP_HIBAK)
        r.lap('HAMART-001', ALAP_HIBAK['HAMART-001'], extra='\nREJTETT %s' % self.ok)
        r.fej_ir()
        LH.meres(r.dir, r.lapok, 'HEAD', mero_konyvtar=r.mero, ts=TS)
        r.commit('alapmérés')
        r.alapra_olvaszt()

    def _javitott_mero(self):
        """A mérő javul: a `REJTETT <ok>` sort is találatnak számolja (HAMART: +1)."""
        r = self.r
        r.ir('eszkozok/ki16_szamlalo/generator.py', (CSONK % (LH.OKOK_RETEG['generator'],)).replace(
            "        if s.startswith('HIBA ')", "        if s.startswith('REJTETT ') and s[8:] in OK_IDK:\n            ki.append((s[8:], n, s))\n"
            "        if s.startswith('HIBA ')"))
        r.commit('javított mérő')

    def _mer_fejen(self, extra_hiba=False):
        r = self.r
        r.lapok_ir(ALAP_HIBAK)
        r.lap('HAMART-001', ALAP_HIBAK['HAMART-001'], extra='\nREJTETT %s' % self.ok)
        if extra_hiba:   # a lap tényleg romlott: egy új HIBA-sor
            r.lap('ISTENTISZT-001', ALAP_HIBAK['ISTENTISZT-001'] + ('NEV-DOMAIN',))
        r.fej_ir()
        LH.meres(r.dir, r.lapok, 'HEAD', mero_konyvtar=r.mero, ts=TS)

    def _ujramer(self):
        # az alap lapjai a lapok mappájában: a fej lapjai előtt kell futnia
        return LH.alap_ujramer(self.r.dir, self.r.lapok, alap='main', fej='HEAD', mero_konyvtar=self.r.mero)

    def test_valtozatlan_mero_a_regi_osszehasonlitas(self):
        self._alap_rejtett()
        self.assertEqual(LH.mero_hash(self.r.dir, 'main'), LH.mero_hash(self.r.dir, 'HEAD'))
        hibak = dict(ALAP_HIBAK, **{'ISTENTISZT-001': ('NEV-DOMAIN', 'NEV-DOMAIN')})
        self.r.ir('adat/be.tsv', 'id\tertek\n1\tc\n')
        self.r.commit('lapbemenet')
        self.r.mer(hibak)
        buk, _ = self.r.kapu()
        self.assertEqual(feltetelek(buk), ['F3'])
        self.assertNotIn('→ alap (új mérő)', buk[0][3])

    def test_zold_a_meres_javulasa_nem_romlas(self):
        self._alap_rejtett()
        self._javitott_mero()
        self.assertNotEqual(LH.mero_hash(self.r.dir, 'main'), LH.mero_hash(self.r.dir, 'HEAD'))
        self.r.lapok_ir(ALAP_HIBAK)
        self.r.lap('HAMART-001', ALAP_HIBAK['HAMART-001'], extra='\nREJTETT %s' % self.ok)
        ut = self._ujramer()
        self._mer_fejen()
        self.r.commit('mérés és alap-újramérés')
        sorok = [x.split('\t') for x in self.r.olvas(ut).split('\n')[2:] if x]
        self.assertIn([self.ok, 'HAMART-001', '2', '3'], sorok)   # régi mérő 2 (a KI-ATLAG-ból), új mérő 3, ha az ok KI-ATLAG
        buk, _ = self.r.kapu()
        self.assertEqual(buk, [])

    def test_bukik_a_valodi_romlas_a_javitott_mero_mellett_is(self):
        self._alap_rejtett()
        self._javitott_mero()
        self.r.lapok_ir(ALAP_HIBAK)
        self.r.lap('HAMART-001', ALAP_HIBAK['HAMART-001'], extra='\nREJTETT %s' % self.ok)
        self._ujramer()
        self._mer_fejen(extra_hiba=True)
        self.r.commit('mérés')
        buk, _ = self.r.kapu()
        self.assertEqual(feltetelek(buk), ['F3'])
        self.assertIn('alap (régi mérő)', buk[0][3])
        self.assertIn('alap (új mérő)', buk[0][3])

    def test_bukik_sikertelen_ujrameres_nincs_fajl(self):
        self._alap_rejtett()
        self._javitott_mero()
        self._mer_fejen()
        self.r.commit('mérés újramérés nélkül')
        buk, _ = self.r.kapu()
        self.assertEqual(feltetelek(buk), ['F3'])
        self.assertIn('nincs alap-újramérés', buk[0][3])

    def test_bukik_kezzel_emelt_uj_mero_szam(self):
        """Opus 1.: az `alap_*.tsv` új-mérős számát a gép írta találatlistával vetjük össze."""
        self._alap_rejtett()
        self._javitott_mero()
        self.r.lapok_ir(ALAP_HIBAK)
        self.r.lap('HAMART-001', ALAP_HIBAK['HAMART-001'], extra='\nREJTETT %s' % self.ok)
        ut = self._ujramer()
        self._mer_fejen(extra_hiba=True)   # valódi romlás: ISTENTISZT +1
        szoveg = self.r.olvas(ut).split('\n')
        for i, sor in enumerate(szoveg):
            m = sor.split('\t')
            if m[:2] == ['NEV-DOMAIN', 'ISTENTISZT-001']:
                szoveg[i] = '\t'.join(m[:3] + [str(int(m[3]) + 1)])   # kézzel emelt szám a romlás eltakarására
        self.r.ir(ut, '\n'.join(szoveg))
        self.r.commit('hamisított újramérés')
        buk, _ = self.r.kapu()
        self.assertEqual(feltetelek(buk), ['F3'])
        self.assertIn('találatlistában', buk[0][3])

    def test_bukik_hianyzo_talalatlista(self):
        self._alap_rejtett()
        self._javitott_mero()
        self.r.lapok_ir(ALAP_HIBAK)
        self.r.lap('HAMART-001', ALAP_HIBAK['HAMART-001'], extra='\nREJTETT %s' % self.ok)
        self._ujramer()
        os.remove(os.path.join(self.r.dir, *LH.alap_ujra_lista_ut(
            LH.tabla_ertelmez(self.r.olvas(LH.TABLA))[0][(LH.OKOK[0], NEGY[0])][1]['fej'], LH.mero_hash(self.r.dir, 'HEAD')).split('/')))
        self._mer_fejen()
        self.r.commit('lista nélkül')
        buk, _ = self.r.kapu()
        self.assertEqual(feltetelek(buk), ['F3'])

    def test_a_mero_hash_fedi_a_mero_bemeneteit(self):
        """Opus 2.: a TAHOT-kivonat és a könyvnév-tábla változása mérőváltozás."""
        self.r.ir('konkordancia/TAHOT_kivonat.tsv', 'a\n')
        self.r.commit('tahot')
        h0 = LH.mero_hash(self.r.dir, 'HEAD')
        self.r.ir('konkordancia/TAHOT_kivonat.tsv', 'b\n')
        self.r.commit('tahot javítva')
        self.assertNotEqual(h0, LH.mero_hash(self.r.dir, 'HEAD'))
        self.r.ir('konkordancia/Konyv_normalizalo_tabla.tsv', 'x\n')
        h1 = LH.mero_hash(self.r.dir, 'HEAD')
        self.r.commit('könyvtábla')
        self.assertNotEqual(h1, LH.mero_hash(self.r.dir, 'HEAD'))

    def test_az_ujramer_megall_ha_a_fej_nem_a_head(self):
        """Opus 3.: `--fej X` esetén a hash X-é, a számot a munkafa adná: megáll."""
        self._alap_rejtett()
        self._javitott_mero()
        self.r.lapok_ir(ALAP_HIBAK)
        self.r.lap('HAMART-001', ALAP_HIBAK['HAMART-001'], extra='\nREJTETT %s' % self.ok)
        with self.assertRaises(ValueError):
            LH.alap_ujramer(self.r.dir, self.r.lapok, alap='main', fej='main', mero_konyvtar=self.r.mero)

    def test_az_ujramer_megall_ha_nem_az_alap_lapjait_kapja(self):
        self._alap_rejtett()
        self._javitott_mero()
        self.r.lapok_ir(ALAP_HIBAK)   # a REJTETT sor nélkül: más sha256
        with self.assertRaises(ValueError):
            self._ujramer()

    def test_az_ujramer_megall_ha_a_mero_azonos(self):
        self._alap_rejtett()
        self.r.lapok_ir(ALAP_HIBAK)
        self.r.lap('HAMART-001', ALAP_HIBAK['HAMART-001'], extra='\nREJTETT %s' % self.ok)
        with self.assertRaises(ValueError):
            self._ujramer()


class T4KeszOk(Alap):
    def test_bukik_zart_ok_maradt(self):
        self.r.mer(ALAP_HIBAK)
        buk, _ = self.r.kapu(zart=['KI-ATLAG'])
        self.assertEqual(feltetelek(buk), ['F4'])

    def test_bukik_hibaokok_kesz(self):
        self.r.ir(LH.HIBAOKOK, HIBAOK_FEJ + '\nNEV-DOMAIN\tx\tgenerator\tpython x\t2\t0\tkesz\tmanual\n')
        self.r.commit('kész ok')
        self.r.mer(ALAP_HIBAK)
        buk, _ = self.r.kapu()
        self.assertEqual(feltetelek(buk), ['F4'])

    def test_zold_zart_ok_nulla(self):
        hibak = dict(ALAP_HIBAK, **{'HAMART-001': ('PROZA-TENY',)})
        self.r.mer(hibak)
        buk, allapot = self.r.kapu(zart=['KI-ATLAG'])
        self.assertEqual(buk, [])
        self.assertEqual(allapot[('KI-ATLAG', 'HAMART-001')], 'KÉSZ')

    def test_zold_kesz_ok_csak_nem_kiadando_lapon(self):
        self.r.mer(ALAP_HIBAK)   # F-TART csak a TEREMT-001-en: a 4. feltétel a két kiadandó lapra szól (D112)
        buk, _ = self.r.kapu(zart=['F-TART'])
        self.assertEqual(buk, [])

    def test_zold_kesz_ok_a_merce_lapjain_kivul(self):
        self.r.ir(LH.MOTIVUMOK, motivumok_tsv(NEGY + UJ_OT[:1]))
        self.r.commit('ötödik motívum')
        self.r.mer(dict(ALAP_HIBAK, **{'KIRALY-001': ('LXX-TOKEN',)}))
        self.assertEqual(self.r.kapu(zart=['LXX-TOKEN'])[0], [])


def kivetel_sor(ok, lap, db, dontes='DT-F241kikapu', idezet='-', indok='a hely nem hiba ezen a lapon',
                osztaly='forras-egyedi', besorolta='fuggetlen-ellenor', jeloles=None):
    # a csonk lapon minden találat mellett ott áll a jelölés („JELÖLT <OK>”)
    return '\t'.join((ok, lap, str(db), dontes, idezet, indok, osztaly, besorolta, 'JELÖLT ' + ok if jeloles is None else jeloles, 'manual'))


def hibaok_teljes(kiveve=()):
    """A 14 ok sora teljes hatókörrel (a `kiveve` okoké `lap`)."""
    return ('ok_id\tleiras\tlanc_pont\tszamlalo\tszamlalo_hatokor\telotte\tutana\tallapot\tproveniencia\n'
            + ''.join('%s\tx\tgenerator\tpython x\t%s\t1\t1\tnyitott\tmanual\n' % (o, 'lap' if o in kiveve else 'teljes')
                      for o in LH.OKOK))


class T5Kivetel(Alap):
    def kivetel(self, sor):
        self.r.ir(LH.KIVETELEK, '\t'.join(LH.KIVETEL_OSZLOPOK) + '\n' + sor + '\n')
        self.r.commit('kivétel')

    def test_bukik_indok_nelkul(self):
        self.r.mer(ALAP_HIBAK)
        self.kivetel(kivetel_sor('KI-ATLAG', 'HAMART-001', 2, dontes='-', idezet='-'))
        buk, _ = self.r.kapu(zart=['KI-ATLAG'])
        self.assertIn('F5', feltetelek(buk))
        self.assertIn('F4', feltetelek(buk))   # az indokolatlan kivétel nem takar

    def test_bukik_ures_idezet(self):
        self.r.mer(ALAP_HIBAK)
        self.kivetel(kivetel_sor('KI-ATLAG', 'HAMART-001', 2, dontes='', idezet='„ ”'))
        buk, _ = self.r.kapu(zart=['KI-ATLAG'])
        self.assertIn('F5', feltetelek(buk))

    def test_zold_dt_szammal(self):
        self.r.mer(ALAP_HIBAK)
        self.kivetel(kivetel_sor('KI-ATLAG', 'HAMART-001', 2, dontes='DT1240'))
        buk, allapot = self.r.kapu(zart=['KI-ATLAG'])
        self.assertEqual(buk, [])
        self.assertEqual(allapot[('KI-ATLAG', 'HAMART-001')], 'KIVÉTEL')

    def test_zold_szerkesztoi_idezettel(self):
        self.r.mer(ALAP_HIBAK)
        self.kivetel(kivetel_sor('KI-ATLAG', 'HAMART-001', 2, dontes='-', idezet='„ez a hely maradhat így a lapon”'))
        buk, _ = self.r.kapu(zart=['KI-ATLAG'])
        self.assertEqual(buk, [])


    def test_bukik_nem_igazolt_osztaly(self):
        self.r.mer(ALAP_HIBAK)
        for kw in ({'osztaly': 'rendszer'}, {'osztaly': '-'}, {'besorolta': '-'}, {'besorolta': ''}):
            with self.subTest(**kw):
                self.kivetel(kivetel_sor('KI-ATLAG', 'HAMART-001', 2, dontes='DT1240', **kw))
                self.assertEqual(feltetelek(self.r.kapu(zart=['KI-ATLAG'])[0]), ['F4', 'F5'])

    def test_bukik_ures_jeloles(self):
        self.r.mer(ALAP_HIBAK)
        self.kivetel(kivetel_sor('KI-ATLAG', 'HAMART-001', 2, dontes='DT1240', jeloles=''))
        self.assertEqual(feltetelek(self.r.kapu(zart=['KI-ATLAG'])[0]), ['F4', 'F7'])

    def test_bukik_a_lapon_jeloletlen(self):
        self.r.mer(ALAP_HIBAK)
        self.kivetel(kivetel_sor('KI-ATLAG', 'HAMART-001', 2, dontes='DT1240', jeloles='[a forrás hibája]'))
        self.assertEqual(feltetelek(self.r.kapu(zart=['KI-ATLAG'], elonezet=self.r.lapok)[0]), ['F9'])


    def test_bukik_kozos_jeloles_es_a_hiba_mint_jeloles(self):
        self.r.mer(ALAP_HIBAK)      # HAMART-001: KI-ATLAG 2, PROZA-TENY 1; a KI-ATLAG jelölése 2 helyen áll
        self.kivetel(kivetel_sor('KI-ATLAG', 'HAMART-001', 2, dontes='-', idezet='„ez a hely maradhat így a lapon”') + '\n'
                     + kivetel_sor('PROZA-TENY', 'HAMART-001', 1, dontes='-', idezet='„ez a hely maradhat így a lapon”', jeloles='JELÖLT KI-ATLAG'))
        self.assertEqual(feltetelek(self.r.kapu(elonezet=self.r.lapok)[0]), ['F9'])
        self.kivetel(kivetel_sor('KI-ATLAG', 'HAMART-001', 2, dontes='DT1240', jeloles='HIBA KI-ATLAG'))
        self.assertEqual(feltetelek(self.r.kapu(elonezet=self.r.lapok)[0]), ['F9'])


class T6MeroEsJavitas(Alap):
    def test_bukik_egy_diffben(self):
        self.r.ir('eszkozok/ki16_szamlalo/generator.py', CSONK % (LH.OKOK_RETEG['generator'],) + '# új minta\n')
        self.r.ir('eszkozok/lapgen/gen.py', "BE = 'adat/be.tsv'\nKAPU = 'adat/hibaokok.tsv'\n# javítás\n")
        self.r.commit('mérő + javítás')
        self.r.mer(ALAP_HIBAK)
        buk, _ = self.r.kapu()
        self.assertEqual(feltetelek(buk), ['F6'])

    def test_bukik_ci_modban_is(self):
        buk, _ = self.r.kapu(kotelezo=False, valtozott=['eszkozok/ki16_szamlalo/adat.py', 'adat/be.tsv'])
        self.assertIn('F6', feltetelek(buk))

    def test_zold_csak_mero(self):
        self.r.ir('eszkozok/ki16_szamlalo/generator.py', CSONK % (LH.OKOK_RETEG['generator'],) + '# új minta\n')
        self.r.commit('mérő')
        self.r.mer(ALAP_HIBAK)
        buk, _ = self.r.kapu()
        self.assertEqual(buk, [])

    def test_zold_merő_teszt_es_javitas(self):
        # a mérő tesztfájlja nem a mérő
        buk, _ = self.r.kapu(kotelezo=False, valtozott=['eszkozok/ki16_szamlalo/teszt_adat.py', 'docs.md'])
        self.assertEqual(buk, [])


class T7Sema(Alap):
    def test_bukik_fejlec(self):
        self.r.mer(ALAP_HIBAK)
        self.r.ir(LH.TABLA, self.r.olvas(LH.TABLA).replace('\tlap_sha256\t', '\tsha\t'))
        self.r.commit('rossz fejléc')
        self.assertIn('F7', feltetelek(self.r.kapu()[0]))

    def test_bukik_hianyzo_par(self):
        self.r.mer(ALAP_HIBAK)
        self.r.ir(LH.TABLA, '\n'.join(s for s in self.r.olvas(LH.TABLA).split('\n') if not s.startswith('LXX-TOKEN\tANTROP-001')))
        self.r.commit('hiányzó pár')
        self.assertIn('F7', feltetelek(self.r.kapu()[0]))

    def test_bukik_ismeretlen_ok(self):
        self.r.mer(ALAP_HIBAK)
        t = self.r.olvas(LH.TABLA).replace('PROZA-TENY\tANTROP-001', 'PROZA-X\tANTROP-001')
        self.r.ir(LH.TABLA, t)
        self.r.commit('ismeretlen ok')
        self.assertIn('F7', feltetelek(self.r.kapu()[0]))

    def test_bukik_rossz_lap_sha(self):
        """A tábla `lap_sha256` mezőjét rontjuk (nem az ok-azonosítót): a lapon újraszámolva F2."""
        self.r.mer(ALAP_HIBAK)
        t = self.r.olvas(LH.TABLA)
        sha = [l.split('\t')[4] for l in t.split('\n') if l.startswith('KI-ATLAG\tHAMART-001\t')][0]
        self.assertEqual(len(sha), 64)
        self.r.ir(LH.TABLA, t.replace(sha, '0' * 64))
        self.r.commit('rossz sha')
        self.assertIn('F2', feltetelek(self.r.kapu(elonezet=self.r.lapok)[0]))

    def test_meres_fej_nelkul_es_rossz_fejjel_megall(self):
        """A régi lap nem rendelhető új fejhez: a `FEJ` fájl hiánya vagy más commitja a `--meres`-t megállítja."""
        self.r.lapok_ir(ALAP_HIBAK)
        with self.assertRaises(ValueError):
            LH.meres(self.r.dir, self.r.lapok, 'HEAD', mero_konyvtar=self.r.mero, ts=TS)
        self.r.fej_ir('a' * 40)
        with self.assertRaises(ValueError) as c:
            LH.meres(self.r.dir, self.r.lapok, 'HEAD', mero_konyvtar=self.r.mero, ts=TS)
        self.assertIn('FEJ', str(c.exception))
        self.r.fej_ir()
        LH.meres(self.r.dir, self.r.lapok, 'HEAD', mero_konyvtar=self.r.mero, ts=TS)   # a jó fej átmegy

    def test_kapu_rossz_fej_f2(self):
        self.r.mer(ALAP_HIBAK)
        self.r.fej_ir('b' * 40)
        self.assertIn('F2', feltetelek(self.r.kapu(elonezet=self.r.lapok)[0]))

    def test_bukik_kivetel_sema(self):
        self.r.mer(ALAP_HIBAK)
        self.r.ir(LH.KIVETELEK, 'ok_id\tlap\n')
        self.r.commit('rossz kivétel-fejléc')
        self.assertIn('F7', feltetelek(self.r.kapu()[0]))

    def test_bukik_hianyzo_kiveteltabla(self):
        self.r.mer(ALAP_HIBAK)
        os.remove(os.path.join(self.r.dir, *LH.KIVETELEK.split('/')))
        self.r.commit('kivételtábla törölve')
        self.assertIn('F7', feltetelek(self.r.kapu()[0]))

    def test_zold_jo_sema(self):
        self.r.mer(ALAP_HIBAK)
        self.assertEqual(self.r.kapu()[0], [])


class T8ZoldUt(Alap):
    def test_teljes_zold_ut(self):
        # alapmérés a main-en; a javító PR csökkent, kivétellel zár, a KI18 sha-egyezéssel nyit
        self.alapmeres()
        self.r.ir('adat/be.tsv', 'id\tertek\n1\tjavitva\n')
        self.r.ir(LH.HIBAOKOK, hibaok_teljes())
        self.r.commit('javítás')
        hibak = {'HAMART-001': ('KI-ATLAG',), 'ISTENTISZT-001': (), 'TEREMT-001': ('F-TART',), 'ANTROP-001': ('K-INDOK',)}   # D112
        self.r.mer(hibak)
        self.r.ir(LH.KIVETELEK, '\t'.join(LH.KIVETEL_OSZLOPOK) + '\n'
                  + kivetel_sor('KI-ATLAG', 'HAMART-001', 1, dontes='DT-F241kikapu', idezet='„ez a hely a lapon marad”') + '\n')
        self.r.commit('kivétel')
        buk, allapot = self.r.kapu(elonezet=self.r.lapok, zart=list(LH.OKOK_RETEG['generator']))
        self.assertEqual(buk, [])
        buk, allapot = self.r.kapu(ki18=True, egyezes=self.r.lapok)
        self.assertEqual(buk, [])
        self.assertEqual(allapot[('KI-ATLAG', 'HAMART-001')], 'KIVÉTEL')
        self.assertEqual(allapot[('NEV-DOMAIN', 'ISTENTISZT-001')], 'KÉSZ')
        # a KI18-lap eltér a mérttől: megállás
        self.r.lap('ISTENTISZT-001', (), extra=' Más.')
        buk, _ = self.r.kapu(ki18=True, egyezes=self.r.lapok)
        self.assertEqual(feltetelek(buk), ['EGYEZES'])

    def test_ki18_szuk_hatokor_es_lap_nelkuli_kivetel(self):
        self.r.ir(LH.HIBAOKOK, hibaok_teljes(kiveve=('LXX-TOKEN',)))
        self.r.ir(LH.KIVETELEK, '\t'.join(LH.KIVETEL_OSZLOPOK) + '\n' + kivetel_sor('KI-ATLAG', 'HAMART-001', 1, dontes='DT1240') + '\n')
        self.r.commit('okok és kivétel')
        self.r.mer({'HAMART-001': ('KI-ATLAG',)})
        buk, _ = self.r.kapu(ki18=True, egyezes=self.r.lapok)
        self.assertEqual([(x[0], 'LXX-TOKEN' in x[3]) for x in buk], [('F8', True)])
        self.assertEqual(feltetelek(self.r.kapu(ki18=True)[0]), ['F8', 'F9'])    # lap nélkül a jelölés nem igazolható
        self.assertEqual(self.r.kapu()[0], [])                                   # a hatókör csak a KI18 feltétele

    def test_ki18_bukik_nyitott_okkal(self):
        self.r.ir(LH.HIBAOKOK, hibaok_teljes())
        self.r.commit('teljes hatókör')
        self.r.mer(ALAP_HIBAK)
        buk, _ = self.r.kapu(ki18=True)
        self.assertEqual(feltetelek(buk), ['F4'])

    def test_ci_nem_erintett_diff_nem_mer(self):
        buk, allapot = self.r.kapu(kotelezo=False, valtozott=['docs.md', 'adat/terv_taskok.tsv'])
        self.assertEqual((buk, allapot), ([], {}))

    def test_ci_ures_tabla_kapufajl_valtozott_alapon_sincs_meres(self):
        # a KI16.4 PR-ja: a kapu fájljai változnak, lapbemenet nem, az alapon nincs mérés -- nincs mit nem tudni
        buk, _ = self.r.kapu(kotelezo=False, valtozott=[LH.TABLA, LH.KIVETELEK, 'eszkozok/lap_hibaszam.py'])
        self.assertEqual(buk, [])

    def test_cli(self):
        self.r.mer(ALAP_HIBAK)
        p = subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lap_hibaszam.py'),
                            '--kapu', '--alap', 'nincs-ilyen'], cwd=self.r.dir, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        self.assertEqual(p.returncode, 2)


class T12NullaMerce(Alap):
    """F241-KI26.1, D112: a nulla-mérce a két kiadandó lap; a TEREMT-001 és az ANTROP-001 mért, de nem mércelap."""

    def test_lapkorok(self):
        self.assertEqual(LH.LAPOK_KIADANDO, ('HAMART-001', 'ISTENTISZT-001'))
        self.assertEqual(LH.LAPOK_MERCE, LH.LAPOK_KIADANDO)

    def test_ki18_csak_a_ket_kiadando_lap_kesz_okan_bukik(self):
        self.r.ir(LH.HIBAOKOK, hibaok_teljes())
        self.r.commit('teljes hatókör')
        self.r.mer({l: ('L11-SORREND',) for l in NEGY})
        buk, _ = self.r.kapu(ki18=True)
        self.assertEqual(sorted((x[0], l) for x in buk for l in NEGY if l in x[3]), [('F4', 'HAMART-001'), ('F4', 'ISTENTISZT-001')])

    def test_ki18_zold_nulla_merce(self):
        self.r.ir(LH.HIBAOKOK, hibaok_teljes())
        self.r.commit('teljes hatókör')
        self.r.mer({})
        self.assertEqual(self.r.kapu(ki18=True)[0], [])

    def test_ki18_bukik_a_nem_mert_merce_lapon(self):
        self.r.ir(LH.HIBAOKOK, hibaok_teljes())
        self.r.commit('teljes hatókör')
        with self.assertRaises(ValueError):                                  # a két kiadandó lapot már a mérés sem hagyja ki
            self.r.mer({}, kimaradt={'ISTENTISZT-001': 'most nem generálható'})
        self.r.mer({}, kimaradt={'ANTROP-001': 'most nem generálható'})
        self.assertEqual(self.r.kapu(ki18=True)[0], [])                      # nem mércelap: a hiánya nem F4
        regi = LH.LAPOK_MERCE
        self.addCleanup(setattr, LH, 'LAPOK_MERCE', regi)
        LH.LAPOK_MERCE = regi + ('ANTROP-001',)                              # a feltétel maga él: mérce lapja mérés nélkül F4
        self.assertEqual([(x[0], 'ANTROP-001' in x[3]) for x in self.r.kapu(ki18=True)[0]], [('F4', True)])

    def test_kivetel_a_teremt_lapra_nem_allhat(self):
        self.r.mer(ALAP_HIBAK)
        self.r.ir(LH.KIVETELEK, '\t'.join(LH.KIVETEL_OSZLOPOK) + '\n' + kivetel_sor('F-TART', 'TEREMT-001', 2) + '\n')
        self.r.commit('kivétel a TEREMT-re')
        self.assertEqual(feltetelek(self.r.kapu(zart=['F-TART'], elonezet=self.r.lapok)[0]), ['F7'])

    def test_f7_uzenete_mercelapot_mond_nem_kiadandot(self):
        _kiv, hibak = LH.kivetel_ertelmez('\t'.join(LH.KIVETEL_OSZLOPOK) + '\n' + kivetel_sor('F-TART', 'MENNY-001', 1) + '\n')
        uzenet = ' '.join(h[2] for h in hibak if h[0] == 'F7')
        self.assertIn('a nulla-mérce lapjaira (HAMART-001, ISTENTISZT-001)', uzenet)
        self.assertNotIn('kiadandó', uzenet)


class T9NemNoEsKivetel(Alap):
    def test_teremt_antrop_nem_no(self):
        self.alapmeres()
        for lap, ok in (('TEREMT-001', 'F-TART'), ('ANTROP-001', 'K-INDOK')):
            hibak = dict(ALAP_HIBAK, **{lap: ALAP_HIBAK[lap] + (ok,)})
            self.r.ir('adat/be.tsv', 'id\tertek\n1\t%s\n' % lap)
            self.r.commit('lapbemenet ' + lap)
            self.r.mer(hibak)
            buk, _ = self.r.kapu()
            self.assertEqual(feltetelek(buk), ['F3'], lap)
            self.r.git('reset', '-q', '--hard', 'main')

    def test_kivetel_nem_engedi_a_novekedest(self):
        self.alapmeres()
        hibak = dict(ALAP_HIBAK, **{'TEREMT-001': ('F-TART', 'F-TART', 'F-TART')})
        self.r.ir('adat/be.tsv', 'id\tertek\n1\tx\n')
        self.r.commit('lapbemenet')
        self.r.mer(hibak)
        self.r.ir(LH.KIVETELEK, '\t'.join(LH.KIVETEL_OSZLOPOK) + '\n' + kivetel_sor('F-TART', 'TEREMT-001', 3) + '\n')
        self.r.commit('kivétel a TEREMT-re')
        buk, _ = self.r.kapu()
        self.assertEqual(feltetelek(buk), ['F3', 'F7'])

    def test_kivetel_nem_nulla(self):
        self.r.mer(ALAP_HIBAK)
        self.r.ir(LH.KIVETELEK, '\t'.join(LH.KIVETEL_OSZLOPOK) + '\n' + kivetel_sor('KI-ATLAG', 'HAMART-001', 0) + '\n')
        self.r.commit('0-s kivétel')
        buk, _ = self.r.kapu(zart=['KI-ATLAG'])
        self.assertIn('F7', feltetelek(buk))
        self.assertIn('F4', feltetelek(buk))

    def test_kivetel_kevesebbet_takar(self):
        self.r.mer(ALAP_HIBAK)   # KI-ATLAG a HAMART-001-en: 2
        self.r.ir(LH.KIVETELEK, '\t'.join(LH.KIVETEL_OSZLOPOK) + '\n' + kivetel_sor('KI-ATLAG', 'HAMART-001', 1) + '\n')
        self.r.commit('szűk kivétel')
        buk, allapot = self.r.kapu(zart=['KI-ATLAG'])
        self.assertEqual(feltetelek(buk), ['F4'])
        self.assertEqual(allapot[('KI-ATLAG', 'HAMART-001')], 'NYITOTT')

    def test_kesz_csak_kivetel_nelkul(self):
        hibak = dict(ALAP_HIBAK, **{'HAMART-001': ('PROZA-TENY',)})
        self.r.mer(hibak)
        self.r.ir(LH.KIVETELEK, '\t'.join(LH.KIVETEL_OSZLOPOK) + '\n' + kivetel_sor('KI-ATLAG', 'HAMART-001', 1) + '\n')
        self.r.commit('felesleges kivétel')
        buk, allapot = self.r.kapu(zart=['KI-ATLAG'])
        self.assertEqual(feltetelek(buk), ['F4'])
        self.assertEqual(allapot[('KI-ATLAG', 'HAMART-001')], 'KÉSZ')


class M1M5Lapbemenet(Alap):
    """A független ellenőr mutációi (#1354): a tág lapbemenet minden ága; mindegyik a bukó eset."""

    def test_m1_importalt_segedmodul(self):
        self.r.ir('eszkozok/kiejtes.py', 'X = 1\n')
        self.r.ir('eszkozok/heber_kiejtes.py', 'from kiejtes import X\n')
        self.r.ir('eszkozok/lapgen/gen.py', "import heber_kiejtes\nBE = 'adat/be.tsv'\n")
        self.r.commit('segédmodul')
        self.r.mer(ALAP_HIBAK)
        self.r.ir('eszkozok/kiejtes.py', 'X = 2\n')   # áttételes import: lapgen -> heber_kiejtes -> kiejtes
        self.r.commit('segédmodul változik')
        self.assertIn('F1', feltetelek(self.r.kapu()[0]))
        buk, _ = self.r.kapu(kotelezo=False, valtozott=['eszkozok/kiejtes.py'])
        self.assertIn('F1', feltetelek(buk))

    def test_m1_sqlite_epit_importja(self):
        self.r.ir('eszkozok/bdb_tagolas.py', 'X = 1\n')
        self.r.ir('eszkozok/sqlite_epit.py', 'from bdb_tagolas import X\n')
        self.r.commit('sqlite_epit')
        self.r.mer(ALAP_HIBAK)
        self.r.ir('eszkozok/bdb_tagolas.py', 'X = 2\n')
        self.r.commit('bdb_tagolas változik')
        self.assertIn('F1', feltetelek(self.r.kapu()[0]))

    def test_m2_jegyzek_aktiv_sora(self):
        self.r.ir(LH.JEGYZEK, '# jegyzék\nid\tutvonal\tallapot\nB82\tadat/sece_javitas.tsv\taktiv\n'
                              'B07\tnaplok/F123_teljesseg_<ID>.tsv ; eszkozok/olvaso_szerver/konfig/bdb_jelek.tsv\taktiv\n'
                              'B99\tadat/regi.tsv\tnem_vizsgalt\n')
        for ut in ('adat/sece_javitas.tsv', 'naplok/F123_teljesseg_HAMART-001.tsv', 'eszkozok/olvaso_szerver/konfig/bdb_jelek.tsv',
                   'adat/regi.tsv'):
            self.r.ir(ut, 'a\n')
        self.r.commit('jegyzék')
        self.r.mer(ALAP_HIBAK)
        for ut in ('adat/sece_javitas.tsv', 'naplok/F123_teljesseg_HAMART-001.tsv', 'eszkozok/olvaso_szerver/konfig/bdb_jelek.tsv'):
            buk, _ = self.r.kapu(kotelezo=False, valtozott=[ut, 'eszkozok/ki16_szamlalo/adat.py'])
            self.assertIn('F6', feltetelek(buk), ut)
        buk, _ = self.r.kapu(kotelezo=False, valtozott=['adat/regi.tsv', 'eszkozok/ki16_szamlalo/adat.py'])
        self.assertNotIn('F6', feltetelek(buk))   # a nem aktív jegyzéksor nem lapbemenet
        self.r.ir('adat/sece_javitas.tsv', 'b\n')
        self.r.commit('sece_javitas változik')
        self.assertIn('F1', feltetelek(self.r.kapu()[0]))

    def test_m3_adat_alkonyvtar(self):
        self.r.ir('adat/szoto/karoli_szotari_alak.tsv', 'a\n')
        self.r.ir('eszkozok/lapgen/gen.py', "S = os.path.join('adat', 'szoto', 'karoli_szotari_alak.tsv')\n")
        self.r.commit('szoto')
        self.r.mer(ALAP_HIBAK)
        self.r.ir('adat/szoto/karoli_szotari_alak.tsv', 'b\n')
        self.r.commit('szoto változik')
        self.assertIn('F1', feltetelek(self.r.kapu()[0]))

    def test_m4_konkordancia_nem_tsv(self):
        self.r.ir('konkordancia/TBESH.txt', 'a\n')
        self.r.commit('tbesh')
        self.r.mer(ALAP_HIBAK)
        self.r.ir('konkordancia/TBESH.txt', 'b\n')
        self.r.commit('tbesh változik')
        self.assertIn('F1', feltetelek(self.r.kapu()[0]))

    def test_m5_f6_segedmodullal_es_mero_adatfajllal(self):
        self.r.ir('eszkozok/kiejtes.py', 'X = 1\n')
        self.r.ir('eszkozok/lapgen/gen.py', "import kiejtes\n")
        self.r.commit('import')
        buk, _ = self.r.kapu(kotelezo=False, valtozott=['eszkozok/ki16_szamlalo/adat.py', 'eszkozok/kiejtes.py'])
        self.assertIn('F6', feltetelek(buk))
        buk, _ = self.r.kapu(kotelezo=False, valtozott=['naplok/KI16_meres/adat/l11_sorrend_kulcsok.tsv', 'motivumok/HAMART-001.md'])
        self.assertIn('F6', feltetelek(buk))   # a mérő adatfájlja is mérő
        buk, _ = self.r.kapu(kotelezo=False, valtozott=['naplok/KI16_meres/ki15_leletek.tsv', 'docs.md'])
        self.assertEqual(buk, [])              # a vizsgalista nem mérő

    def test_bajtkod_nem_mero_es_nem_keletkezik(self):
        self.r.mer(ALAP_HIBAK)
        self.assertFalse(os.path.isdir(os.path.join(self.r.mero, '__pycache__')))
        self.assertFalse(LH.mero_e('eszkozok/ki16_szamlalo/__pycache__/adat.cpython-314.pyc'))
        self.assertFalse(LH.lapbemenet_e('eszkozok/lapgen/__pycache__/gen.cpython-314.pyc', LH.adat_lapbemenet(self.r.dir)))
        self.assertNotIn('__pycache__', self.r.git('ls-files'))


class KijaratEsKeszJeloles(Alap):
    def test_uzenet_ki16_5_es_kijarat(self):
        self.r.ir('adat/be.tsv', 'id\tertek\n1\tz\n')
        self.r.commit('lapbemenet, alapmérés nélkül')
        buk, _ = self.r.kapu(kotelezo=False, valtozott=['adat/be.tsv'])
        self.assertEqual(feltetelek(buk), ['F1'])
        self.assertIn('a KI16.5 alapmérés hiányzik', buk[0][3])
        self.assertIn('python eszkozok/lap_hibaszam.py --meres --elonezet-gyoker', buk[0][3])

    def test_kijarat_ujrameres_zold(self):
        # a tág definíció kijárata: a lapbemenetet érintő PR a saját fejére újramérve zöld
        self.alapmeres()
        self.r.ir('motivumok/XYZ-001.md', '# XYZ\n')
        self.r.commit('idegen motívum')
        buk, _ = self.r.kapu()
        self.assertEqual(feltetelek(buk), ['F1'])
        self.assertIn('Kijárat: python eszkozok/lap_hibaszam.py --generalj', buk[0][3])
        self.assertIn('python eszkozok/lap_hibaszam.py --meres', buk[0][3])
        self.r.mer(ALAP_HIBAK)
        self.assertEqual(self.r.kapu()[0], [])

    def test_m9_csak_hibaokok_indit(self):
        self.r.mer(ALAP_HIBAK)
        self.r.alapra_olvaszt()
        self.r.ir(LH.HIBAOKOK, HIBAOK_FEJ + '\nKI-ATLAG\tx\tgenerator\tpython x\t2\t0\tkesz\tmanual\n')
        self.r.commit('kész-jelölés')
        buk, _ = self.r.kapu(kotelezo=False, valtozott=[LH.HIBAOKOK])
        self.assertEqual(feltetelek(buk), ['F4'])

    def test_kesz_jeloles_meres_nelkul(self):
        # a KI16.5 előtt: a hibaokok kész-jelölése mérés nélkül nem igazolható
        self.r.ir(LH.HIBAOKOK, HIBAOK_FEJ + '\nNEV-DOMAIN\tx\tgenerator\tpython x\t2\t0\tkesz\tmanual\n')
        self.r.commit('kész-jelölés mérés nélkül')
        buk, _ = self.r.kapu(kotelezo=False, valtozott=[LH.HIBAOKOK])
        self.assertEqual(feltetelek(buk), ['F1'])

    def test_ki16_5_sorbeiras_utan_f4_el(self):
        # a KI16.5 a 14 ok sorát nyitottként írja be: zöld; a későbbi kesz-jelölés a kiadandó lapon maradt találattal F4
        sorok = ''.join('%s\tx\tgenerator\tpython x\t1\t1\tnyitott\tmanual\n' % o for o in LH.OKOK)
        self.r.ir(LH.HIBAOKOK, HIBAOK_FEJ + '\n' + sorok)
        self.r.commit('KI16.5: a 14 ok sora')
        self.r.mer(ALAP_HIBAK)
        self.assertEqual(self.r.kapu()[0], [])
        self.r.alapra_olvaszt()
        self.r.ir(LH.HIBAOKOK, HIBAOK_FEJ + '\n' + sorok.replace('PROZA-TENY\tx\tgenerator\tpython x\t1\t1\tnyitott',
                                                                 'PROZA-TENY\tx\tgenerator\tpython x\t1\t1\tkesz'))
        self.r.commit('PROZA-TENY kész')
        buk, _ = self.r.kapu(kotelezo=False, valtozott=[LH.HIBAOKOK])
        self.assertEqual(feltetelek(buk), ['F4'])


class Bootstrap(unittest.TestCase):
    """A kaput behozó PR: az alapon nincs `eszkozok/lap_hibaszam.py`, a „nincs mérés” a CI-ben nem bukik; alappal bukik."""

    def test_a_alap_nelkuli_kapu_zold(self):
        r = Repo(kapu_az_alapon=False)
        try:
            r.ir('eszkozok/lap_hibaszam.py', '# a kapu ezzel a PR-ral jön\n')
            r.ir(LH.DONTES_UJ_MAPPA + '/b.md', '| DT-F1b | b |\n')
            r.ir('motivumok/HAMART-001.md', '# HAMART-001\nÚj.\n')
            r.commit('a kapu PR-ja')
            buk, _ = r.kapu(kotelezo=False, valtozott=['eszkozok/lap_hibaszam.py', 'motivumok/HAMART-001.md'])
            self.assertEqual(buk, [])
            self.assertIn('F1', feltetelek(r.kapu(kotelezo=True)[0]))   # a CLI szigorú marad
        finally:
            r.torol()

    def test_a2_a_kapu_main_re_kerulese_utan_nem_ervenyes(self):
        r = Repo(kapu_az_alapon=False)
        try:
            r.ir('eszkozok/lap_hibaszam.py', '# a kapu ezzel a PR-ral jön\n')
            r.commit('a kapu PR-ja')
            r.alapra_olvaszt()
            r.ir('motivumok/HAMART-001.md', '# HAMART-001\nÚj.\n')
            r.commit('a következő PR, mérés nélkül')
            buk, _ = r.kapu(kotelezo=False, valtozott=['motivumok/HAMART-001.md'])
            self.assertEqual(feltetelek(buk), ['F1'])
        finally:
            r.torol()

    def test_b_alappal_meres_nelkul_bukik(self):
        r = Repo(kapu_az_alapon=True)
        try:
            r.ir('motivumok/HAMART-001.md', '# HAMART-001\nÚj.\n')
            r.commit('lapbemenet mérés nélkül')
            buk, _ = r.kapu(kotelezo=False, valtozott=['motivumok/HAMART-001.md'])
            self.assertEqual(feltetelek(buk), ['F1'])
            self.assertIn('a KI16.5 alapmérés hiányzik', buk[0][3])
        finally:
            r.torol()


class B51NemLapbemenet(Alap):
    """A B51 (`DONTESEK.md`, `dontesek/uj/*.md`) a bemenet-hash őr kivétele (`eszkozok/lapgen/regresszio.py`
    `HASH_OR_KIVETEL`), az E56-nak sem lapbemenet."""

    def setUp(self):
        super().setUp()
        self.r.ir('eszkozok/lapgen/regresszio.py', "HASH_OR_KIVETEL = frozenset({'B51'})\n")
        self.r.ir(LH.JEGYZEK, 'id\tutvonal\tallapot\nB51\tDONTESEK.md ; dontesek/uj/*.md\taktiv\n'
                              'B03\tadat/elofordulasok.tsv\taktiv\n')
        self.r.ir('adat/elofordulasok.tsv', ELOF)
        self.r.commit('jegyzék és őr')
        self.r.mer(ALAP_HIBAK)
        self.r.alapra_olvaszt()

    def test_csak_dontesfajlt_iro_pr_nem_bukik(self):
        self.r.ir(LH.DONTES_UJ_MAPPA + '/uj.md', '| DT-F9a | új döntés |\n')
        self.r.ir('DONTESEK.md', DONTESEK_PROBA + '| DT1242 | új |\n')
        self.r.commit('döntés')
        buk, _ = self.r.kapu(kotelezo=False, valtozott=[LH.DONTES_UJ_MAPPA + '/uj.md', 'DONTESEK.md'])
        self.assertEqual(buk, [])
        self.assertEqual(self.r.kapu()[0], [])

    def test_a_tobbi_jegyzeksor_lapbemenet_marad(self):
        self.r.ir('adat/elofordulasok.tsv', ELOF + 'HAMART-001\t1Móz 2:1\tH2\n')
        self.r.commit('B03 változik')
        self.assertEqual(feltetelek(self.r.kapu()[0]), ['F1'])

    def test_a_kivetel_a_konstansbol_jon(self):
        self.r.ir('eszkozok/lapgen/regresszio.py', "HASH_OR_KIVETEL = frozenset()\n")
        self.r.commit('őr kivétel nélkül')
        self.assertTrue(LH.lapbemenet_e('DONTESEK.md', LH.adat_lapbemenet(self.r.dir)))


class CodexBiralat(Alap):
    """A Codex-bírálat (#1354) álnegatívjai és álpozitívjai: mindegyik a javítás előtt hibásan viselkedett."""

    def test_f1_torolt_adatfajl(self):
        self.r.mer(ALAP_HIBAK)
        os.remove(os.path.join(self.r.dir, 'adat', 'be.tsv'))
        self.r.commit('a lapkód említette tábla törölve')
        self.assertIn('F1', feltetelek(self.r.kapu()[0]))

    def test_f1_torolt_importalt_modul(self):
        self.r.ir('eszkozok/kiejtes.py', 'X = 1\n')
        self.r.ir('eszkozok/lapgen/gen.py', "import kiejtes\nBE = 'adat/be.tsv'\n")
        self.r.commit('import')
        self.r.mer(ALAP_HIBAK)
        os.remove(os.path.join(self.r.dir, 'eszkozok', 'kiejtes.py'))
        self.r.commit('modul törölve')
        self.assertIn('F1', feltetelek(self.r.kapu()[0]))

    def test_f1_csomag_szerinti_import(self):
        self.r.ir('eszkozok/kiejtes.py', 'X = 1\n')
        self.r.ir('eszkozok/lapgen/gen.py', "from eszkozok.kiejtes import X\n")
        self.r.commit('csomag-import')
        self.r.mer(ALAP_HIBAK)
        self.r.ir('eszkozok/kiejtes.py', 'X = 2\n')
        self.r.commit('modul változik')
        self.assertIn('F1', feltetelek(self.r.kapu()[0]))

    def test_f1_test_nevu_adat(self):
        self.r.ir('konkordancia/test_forras.tsv', 'a\n')
        self.r.commit('forrás')
        self.r.mer(ALAP_HIBAK)
        self.r.ir('konkordancia/test_forras.tsv', 'b\n')
        self.r.commit('forrás változik')
        self.assertIn('F1', feltetelek(self.r.kapu()[0]))

    def test_f1_mas_kiterjesztesu_adat(self):
        self.r.ir('adat/szotar.json', '{"a": 1}\n')
        self.r.ir('eszkozok/lapgen/gen.py', "S = 'szotar.json'\n")
        self.r.commit('json')
        self.r.mer(ALAP_HIBAK)
        self.r.ir('adat/szotar.json', '{"a": 2}\n')
        self.r.commit('json változik')
        self.assertIn('F1', feltetelek(self.r.kapu()[0]))

    def test_f3_hianyos_alaptabla(self):
        self.alapmeres()
        self.r.git('checkout', '-q', 'main')
        self.r.ir(LH.TABLA, '\n'.join(x for x in self.r.olvas(LH.TABLA).split('\n') if not x.startswith('F-TART\tTEREMT-001')))
        self.r.commit('az alapból hiányzik egy pár')
        self.r.git('checkout', '-q', '-B', 'pr', 'main')
        self.r.ir('adat/be.tsv', 'id\tertek\n1\tq\n')
        self.r.commit('lapbemenet')
        self.r.mer(dict(ALAP_HIBAK, **{'TEREMT-001': ('F-TART',) * 5}))
        self.assertIn('F3', feltetelek(self.r.kapu()[0]))

    def test_f4_kesz_visszavonasa(self):
        self.r.ir(LH.HIBAOKOK, HIBAOK_FEJ + '\nKI-ATLAG\tx\tgenerator\tpython x\t2\t0\tkesz\tmanual\n')
        self.r.ir(LH.KIVETELEK, '\t'.join(LH.KIVETEL_OSZLOPOK) + '\n' + kivetel_sor('KI-ATLAG', 'HAMART-001', 2, dontes='DT1240') + '\n')
        self.r.commit('kész kivétellel')
        self.r.mer(ALAP_HIBAK)
        self.r.alapra_olvaszt()
        self.r.ir(LH.HIBAOKOK, HIBAOK_FEJ + '\nKI-ATLAG\tx\tgenerator\tpython x\t2\t0\tnyitott\tmanual\n')
        self.r.ir(LH.KIVETELEK, '\t'.join(LH.KIVETEL_OSZLOPOK) + '\n')
        self.r.commit('visszavonás')
        self.assertIn('F4', feltetelek(self.r.kapu(kotelezo=False, valtozott=[LH.HIBAOKOK, LH.KIVETELEK])[0]))

    def test_f5_dontes_utolag_torolve(self):
        self.r.ir(LH.KIVETELEK, '\t'.join(LH.KIVETEL_OSZLOPOK) + '\n' + kivetel_sor('KI-ATLAG', 'HAMART-001', 2, dontes='DT1240') + '\n')
        self.r.commit('kivétel')
        self.r.mer(ALAP_HIBAK)
        self.r.alapra_olvaszt()
        self.r.ir('DONTESEK.md', DONTESEK_PROBA.replace('| DT1240 | KI-ATLAG HAMART-001 próba |\n', ''))
        self.r.commit('a döntés törölve')
        self.assertIn('F5', feltetelek(self.r.kapu(kotelezo=False, valtozott=['DONTESEK.md'])[0]))

    def kivetel(self, **kw):
        self.r.mer(ALAP_HIBAK)
        self.r.ir(LH.KIVETELEK, '\t'.join(LH.KIVETEL_OSZLOPOK) + '\n' + kivetel_sor('KI-ATLAG', 'HAMART-001', 2, **kw) + '\n')
        self.r.commit('kivétel')
        return feltetelek(self.r.kapu(zart=['KI-ATLAG'])[0])

    def test_f5_ertelmetlen_idezet(self):
        self.assertIn('F5', self.kivetel(dontes='-', idezet='„!!!!! !!!!! !!!!!”'))

    def test_f5_targyidegen_dontes(self):
        self.assertIn('F5', self.kivetel(dontes='DT1241'))

    def test_f7_szabalytalan_dontesmezo(self):
        self.assertIn('F7', self.kivetel(dontes='ez nem döntés DT1240 xyz'))
        self.r.ir(LH.KIVETELEK, '\t'.join(LH.KIVETEL_OSZLOPOK) + '\n'
                  + kivetel_sor('KI-ATLAG', 'HAMART-001', 2, dontes='akármi', idezet='„ez a hely maradhat így a lapon”') + '\n')
        self.r.commit('kivétel 2')
        self.assertIn('F7', feltetelek(self.r.kapu(zart=['KI-ATLAG'])[0]))

    def test_f7_valodi_sha_hiba(self):
        self.r.mer(ALAP_HIBAK)
        sorok = self.r.olvas(LH.TABLA).split('\n')
        sorok = ['\t'.join(x.split('\t')[:4] + ['a' * 64] + x.split('\t')[5:]) if x.startswith('KI-ATLAG\tHAMART-001') else x
                 for x in sorok]
        self.r.ir(LH.TABLA, '\n'.join(sorok))
        self.r.commit('egy sor sha-ja más')
        self.assertIn('F7', feltetelek(self.r.kapu()[0]))

    def test_platform_crlf_idezett_ut_bom(self):
        p = os.path.join(self.r.lapok, 'x.md')
        os.makedirs(self.r.lapok, exist_ok=True)
        with open(p, 'wb') as f:
            f.write(b'a\nb\n')
        lf = LH.sha256_fajl(p)
        with open(p, 'wb') as f:
            f.write(b'a\r\nb\r\n')
        self.assertEqual(LH.sha256_fajl(p), lf)
        ut = '"motivumok/\\303\\201brah\\303\\241m.md"'
        self.assertEqual(LH.utvonal(ut), 'motivumok/Ábrahám.md')
        self.assertTrue(LH.lapbemenet_e(ut, LH.adat_lapbemenet(self.r.dir)))
        _, hibak = LH.tabla_ertelmez('\ufeff' + '\t'.join(LH.TABLA_OSZLOPOK) + '\n')
        self.assertEqual(hibak, [])


class OpusKor1(Alap):
    """A független ellenőr Opus-körének (KI16.4, 1. ellenőrzés) E1–E6 tételei; E1 az első."""

    def test_e1_sema_md_nem_lapbemenet(self):
        self.r.ir('eszkozok/lapgen/gen.py', "# az adat/SEMA.md és az adat/karoli_modern/x_hivasok.jsonl leírása\nBE = 'adat/be.tsv'\n")
        self.r.ir('adat/SEMA.md', '# séma\n')
        self.r.ir('adat/karoli_modern/x_hivasok.jsonl', '{}\n')
        self.r.commit('megjegyzés említi a dokumentumot')
        self.r.mer(ALAP_HIBAK)
        self.r.ir('adat/SEMA.md', '# séma, módosítva\n')
        self.r.ir('adat/karoli_modern/x_hivasok.jsonl', '{"a": 1}\n')
        self.r.commit('csak a dokumentum változik')
        self.assertNotIn('F1', feltetelek(self.r.kapu()[0]))

    def test_e1_megjegyzesben_emlitett_adat_sem_lapbemenet(self):
        self.r.ir('eszkozok/lapgen/gen.py', "BE = 'adat/be.tsv'  # lásd még: adat/komment.tsv\n# adat/masik.tsv\n")
        self.r.ir('adat/komment.tsv', 'a\n')
        self.r.ir('adat/masik.tsv', 'a\n')
        self.r.commit('megjegyzések')
        self.r.mer(ALAP_HIBAK)
        self.r.ir('adat/komment.tsv', 'b\n')
        self.r.ir('adat/masik.tsv', 'b\n')
        self.r.commit('megjegyzésben említett táblák változnak')
        self.assertNotIn('F1', feltetelek(self.r.kapu()[0]))

    def test_e1_kodban_emlitett_json_lapbemenet_marad(self):
        self.r.ir('adat/szotar.json', '{}\n')
        self.r.ir('eszkozok/lapgen/gen.py', "S = 'szotar.json'\n")
        self.r.commit('json a kódban')
        self.r.mer(ALAP_HIBAK)
        self.r.ir('adat/szotar.json', '{"a": 1}\n')
        self.r.commit('json változik')
        self.assertIn('F1', feltetelek(self.r.kapu()[0]))

    def test_e2_atnevezett_lapbemenet(self):
        self.r.mer(ALAP_HIBAK)
        self.r.git('mv', 'adat/be.tsv', 'adat/regi_be.tsv')
        self.r.commit('a lapkód említette tábla átnevezve')
        self.assertIn('F1', feltetelek(self.r.kapu()[0]))

    def test_e3_fej_a_mert_fej_atja_dokumentumvaltozassal(self):
        self.r.lapok_ir(ALAP_HIBAK)
        self.r.fej_ir()
        self.r.ir('docs.md', 'y\n')
        self.r.commit('csak dokumentum a generálás után')
        LH.meres(self.r.dir, self.r.lapok, 'HEAD', mero_konyvtar=self.r.mero, ts=TS)   # nem dob
        self.r.commit('mérés')
        buk, _ = self.r.kapu(elonezet=self.r.lapok)
        self.assertEqual([b for b in buk if 'FEJ' in b[3]], [])

    def test_e3_fej_ose_de_lapbemenet_valtozott(self):
        self.r.lapok_ir(ALAP_HIBAK)
        self.r.fej_ir()
        self.r.ir('adat/be.tsv', 'id\tertek\n1\tmas\n')
        self.r.commit('lapbemenet a generálás után')
        with self.assertRaises(ValueError) as c:
            LH.meres(self.r.dir, self.r.lapok, 'HEAD', mero_konyvtar=self.r.mero, ts=TS)
        self.assertIn('FEJ', str(c.exception))

    def test_e3_fej_nem_ose(self):
        self.r.lapok_ir(ALAP_HIBAK)
        self.r.git('checkout', '-q', 'main')
        self.r.ir('docs.md', 'mellékág\n')
        mas = self.r.commit('másik ág')
        self.r.git('checkout', '-q', 'pr')
        self.r.fej_ir(mas)
        with self.assertRaises(ValueError):
            LH.meres(self.r.dir, self.r.lapok, 'HEAD', mero_konyvtar=self.r.mero, ts=TS)

    def test_e3_bom_os_fej(self):
        self.r.lapok_ir(ALAP_HIBAK)
        with open(os.path.join(self.r.lapok, 'FEJ'), 'w', encoding='utf-8-sig', newline='\n') as f:
            f.write(self.r.git('rev-parse', 'HEAD').strip() + '\n')
        LH.meres(self.r.dir, self.r.lapok, 'HEAD', mero_konyvtar=self.r.mero, ts=TS)   # nem dob

    def test_e4_dt_sor_reszszoveg_nem_egyezes(self):
        fej = '\t'.join(LH.KIVETEL_OSZLOPOK) + '\n'
        dt = {'DT7': '| DT7 | KI-ATLAG2 HAMART-0010 |'}
        _, hibak = LH.kivetel_ertelmez(fej + kivetel_sor('KI-ATLAG', 'HAMART-001', 2, dontes='DT7') + '\n', dt)
        self.assertIn('F5', [h[0] for h in hibak])
        dt = {'DT7': '| DT7 | KI-ATLAG HAMART-001 |'}
        _, hibak = LH.kivetel_ertelmez(fej + kivetel_sor('KI-ATLAG', 'HAMART-001', 2, dontes='DT7') + '\n', dt)
        self.assertEqual([h for h in hibak if h[0] == 'F5'], [])

    def test_e5_ismetelt_szavas_idezet(self):
        self.assertFalse(LH.idezet_ervenyes('„xx xx xx xx xx xx xx xx”'))
        self.assertFalse(LH.idezet_ervenyes('„Ez ez EZ ez ez ez ez ez”'))
        self.assertTrue(LH.idezet_ervenyes('„ez a hely maradhat így a lapon”'))

    def test_e6_nem_lanc_modul_nem_modulnev(self):
        self.r.ir('eszkozok/kiejtes.py', 'X = 1\n')
        self.r.ir('eszkozok/lapgen/gen.py', "import os\nimport json\nimport kiejtes\nBE = 'adat/be.tsv'\n")
        self.r.commit('importok')
        lb = LH.adat_lapbemenet(self.r.dir)
        self.assertNotIn('os', lb.modulok)
        self.assertNotIn('json', lb.modulok)
        self.assertIn('kiejtes', lb.modulok)


class CodexBootstrapEsBekotes(unittest.TestCase):
    def test_bootstrap_nem_terjed_regi_agra(self):
        r = Repo(kapu_az_alapon=False)
        try:
            r.git('branch', 'regi', 'main')
            r.ir('eszkozok/lap_hibaszam.py', '# a kapu\n')
            r.commit('a kapu PR-ja')
            r.alapra_olvaszt()
            r.git('update-ref', 'refs/remotes/origin/main', 'main')
            r.git('checkout', '-q', 'regi')
            r.ir('eszkozok/lap_hibaszam.py', '# a kapu\n')
            r.ir('motivumok/HAMART-001.md', '# HAMART-001\nRégi ág.\n')
            r.commit('régi ág átveszi a kaput')
            buk, _ = r.kapu(kotelezo=False, valtozott=['eszkozok/lap_hibaszam.py', 'motivumok/HAMART-001.md'])
            self.assertIn('F1', feltetelek(buk))
        finally:
            r.torol()

    def test_bekotes_hianyzo_kapufajl_es_none_lista(self):
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ellenorzes'))
        import szabalyok as SZ
        tmp = tempfile.mkdtemp(prefix='lap_hibaszam_sz_')
        try:
            os.makedirs(os.path.join(tmp, 'eszkozok', 'lapgen'))
            os.makedirs(os.path.join(tmp, 'adat'))
            with open(os.path.join(tmp, 'adat', 'lapgen_bemenetek.tsv'), 'w', encoding='utf-8') as f:
                f.write('id\tutvonal\n')
            t = SZ.e56_lap_hibaszam(['motivumok/HAMART-001.md'], root=tmp)
            self.assertTrue(t and t[0].szint == 'HIBA', t)
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
        r = Repo()
        try:
            r.ir('motivumok/HAMART-001.md', '# HAMART-001\nÚj.\n')
            r.commit('lapbemenet mérés nélkül')
            t = SZ.e56_lap_hibaszam(None, 'main', 'HEAD', 'pull_request', root=r.dir)
            self.assertTrue(any('[F1 ' in x.reszlet for x in t), [x.reszlet for x in t])
        finally:
            r.torol()


class F5DontesEsIdezet(Alap):
    def kivetel(self, **kw):
        self.r.mer(ALAP_HIBAK)
        self.r.ir(LH.KIVETELEK, '\t'.join(LH.KIVETEL_OSZLOPOK) + '\n' + kivetel_sor('KI-ATLAG', 'HAMART-001', 2, **kw) + '\n')
        self.r.commit('kivétel')
        return self.r.kapu(zart=['KI-ATLAG'])[0]

    def test_m6_nem_letezo_dt(self):
        self.assertIn('F5', feltetelek(self.kivetel(dontes='DT999999')))

    def test_m6_nem_letezo_dt_ervenyes_idezettel_is(self):
        self.assertIn('F5', feltetelek(self.kivetel(dontes='DT999999', idezet='„ez a hely maradhat így a lapon”')))

    def test_m6b_rovid_idezet(self):
        self.assertIn('F5', feltetelek(self.kivetel(dontes='-', idezet='„x”')))

    def test_letezo_helyorzo(self):
        self.assertEqual(self.kivetel(dontes='DT-F241kikapu'), [])


class Sorszam(unittest.TestCase):
    def test_nulla_sorszam_mindket_helyen_hiba(self):
        modulok = {n: (LH.OKOK_RETEG[n], (lambda lap, sz: [])) for n in LH.MERO_MODULOK}
        modulok['proza'] = (('PROZA-TENY',), lambda lap, sz: [('PROZA-TENY', 0, 'x')])
        with self.assertRaises(ValueError):
            LH.lapot_mer(modulok, 'HAMART-001', 'x')
        _, _, hibak = LH.lista_ertelmez('\t'.join(LH.LISTA_OSZLOPOK) + '\nHAMART-001\t0\tPROZA-TENY\tx\n', 'l.tsv')
        self.assertTrue(hibak)


class SzabalyBekotes(unittest.TestCase):
    """Az E56 a `szabalyok.py`-ban, a `futtat.py` hívja: idegen gyökéren és push-eseménynél nem mér; a repó gyökerén az
    érintetlen diff üres; az alap a `futtat.py` diffjének alapja, ha feloldható."""

    def test_e56_alap_a_futtat_diffje(self):
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ellenorzes'))
        import szabalyok as SZ
        r = Repo()
        try:
            r.ir('eszkozok/lap_hibaszam.py', '# jelölő\n')
            r.commit('jelölő')
            r.mer(ALAP_HIBAK)
            r.alapra_olvaszt()
            alap = r.git('rev-parse', 'main').strip()
            r.git('update-ref', 'refs/remotes/origin/main', 'main~1')   # elavult helyi origin/main: üres tábla
            hibak = dict(ALAP_HIBAK, **{'TEREMT-001': ('F-TART',) * 3})
            r.ir('adat/be.tsv', 'id\tertek\n1\tn\n')
            r.commit('lapbemenet')
            r.mer(hibak)
            valt = ['adat/be.tsv', LH.TABLA]
            t = SZ.e56_lap_hibaszam(valt, alap, r.git('rev-parse', 'HEAD').strip(), 'pull_request', root=r.dir)
            self.assertTrue(any('[F3 ' in x.reszlet for x in t), [x.reszlet for x in t])
            # megadott, de fel nem oldható alap: BUKÁS (nincs csendes tartalék az elavult helyi origin/main-re)
            f = SZ.e56_lap_hibaszam(valt, 'nincs-ilyen-ref', r.git('rev-parse', 'HEAD').strip(), 'pull_request', root=r.dir)
            self.assertTrue(f and all(x.szint == 'HIBA' and '[F3 ' in x.reszlet for x in f), [x.reszlet for x in f])
            self.assertEqual(SZ.e56_lap_hibaszam(valt, alap, 'HEAD', 'push', root=r.dir), [])
        finally:
            r.torol()

    def test_e56_hiba_a_futtat_kilepesi_kodjaban(self):
        """A `futtat.py` jelentése: az E56 HIBA-szintű találata `hiba_van` (a `main` ebből ad 1-es kilépést; a CI ezen bukik)."""
        ell = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ellenorzes')
        sys.path.insert(0, ell)
        import futtat as FU
        import szabalyok as SZ
        eredeti = SZ.e56_lap_hibaszam
        SZ.e56_lap_hibaszam = lambda *a, **k: [SZ.Talalat('E56', SZ.SZINT['E56'], LH.TABLA, 0, '[F1 próba] szándékos')]
        try:
            eredmeny = FU.fut(['docs.md'], False, None, None, '', '', 'pull_request')
        finally:
            SZ.e56_lap_hibaszam = eredeti
        self.assertEqual([t.szint for t in eredmeny['E56']], ['HIBA'])
        szoveg, hiba_van = FU.jelentes_szoveg(eredmeny, False)
        self.assertTrue(hiba_van)
        self.assertIn('E56 (HIBA: 1)', szoveg)
        with open(os.path.join(ell, 'futtat.py'), encoding='utf-8') as f:
            self.assertIn('return 1 if hiba_van else 0', f.read())

    def test_e56_bekotve(self):
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ellenorzes'))
        import szabalyok as SZ
        self.assertNotIn('E56', SZ.SZABALYOK_FUGGVENYEI)   # a futtat.py hívja, a diff alapjával és az eseménnyel
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ellenorzes', 'futtat.py'), encoding='utf-8') as f:
            self.assertIn("SZ.e56_lap_hibaszam(valtozott_fajlok, diff_alap, diff_fej, esemeny)", f.read())
        self.assertIn('E56', SZ.FAJLSZINTU_SZABALYOK)
        self.assertEqual(SZ.SZINT['E56'], 'HIBA')
        tmp = tempfile.mkdtemp(prefix='lap_hibaszam_sz_')
        try:
            self.assertEqual(SZ.e56_lap_hibaszam(['adat/be.tsv'], root=tmp), [])
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
        r = Repo()
        try:
            r.ir('eszkozok/lap_hibaszam.py', '# jelölő\n')
            r.ir('motivumok/HAMART-001.md', '# HAMART-001\nÚj.\n')
            r.commit('próza mérés nélkül')
            r.git("update-ref", "refs/remotes/origin/main", "main")
            t = SZ.e56_lap_hibaszam(['motivumok/HAMART-001.md'], root=r.dir)
            self.assertTrue(t and all(x.szabaly == 'E56' for x in t), t)
            self.assertEqual(SZ.e56_lap_hibaszam(['docs.md'], root=r.dir), [])
        finally:
            r.torol()


class T10LapokAdatbol(Alap):
    """KI22.17: a mért lapok az adatból; a nem generálható lap okkal marad ki; a lazítás bukik."""

    def kilenc(self):
        self.r.ir(LH.MOTIVUMOK, motivumok_tsv(NEGY + UJ_OT))
        self.r.commit('öt új motívum')

    def kimaradt_ut(self):
        sorok = LH.tabla_ertelmez(self.r.olvas(LH.TABLA))[0]
        return LH.kimaradt_ut(next(iter(sorok.values()))[1]['fej'])

    def test_lapok_az_adatbol(self):
        self.assertEqual(LH.lapok(self.r.dir), list(NEGY))
        self.kilenc()
        self.assertEqual(LH.lapok(self.r.dir, 'HEAD'), list(NEGY + UJ_OT))
        self.assertEqual(LH.lapok(self.r.dir, 'main'), list(NEGY))
        for rossz in ('id\tcim\n', 'x\ty\n1\t2\n', motivumok_tsv(('A-1', 'A-1'))):
            self.r.ir(LH.MOTIVUMOK, rossz)
            with self.assertRaises(ValueError):
                LH.lapok(self.r.dir)

    def test_uj_motivum_bekerul_es_nelkule_bukik(self):
        self.r.mer(ALAP_HIBAK)
        self.assertEqual(self.r.kapu()[0], [])
        self.r.ir(LH.MOTIVUMOK, motivumok_tsv(NEGY + ('MENNY-001',)))
        self.r.commit('új motívum mérés nélkül')
        buk = self.r.kapu()[0]
        self.assertIn('F7', feltetelek(buk))
        self.assertTrue(any('MENNY-001' in x[3] for x in buk))
        self.r.mer(dict(ALAP_HIBAK, **{'MENNY-001': ('F-TART',)}))
        buk, allapot = self.r.kapu(elonezet=self.r.lapok)
        self.assertEqual(buk, [])
        self.assertEqual(allapot[('F-TART', 'MENNY-001')], 'NYITOTT')

    def test_ures_vagy_hianyzo_motivumlista_bukas(self):
        self.r.mer(ALAP_HIBAK)
        os.remove(os.path.join(self.r.dir, *LH.MOTIVUMOK.split('/')))
        self.r.commit('motívumtábla törölve')
        self.assertIn('F7', feltetelek(self.r.kapu()[0]))

    def test_negy_lapos_alap_kilenc_lapos_fej(self):
        self.alapmeres()
        self.kilenc()
        self.r.mer(dict(ALAP_HIBAK, **{'KIRALY-001': ('F-TART',)}))
        buk, allapot = self.r.kapu(elonezet=self.r.lapok)
        self.assertEqual(buk, [])
        self.assertEqual(len(allapot), 14 * 9)

    def test_negy_lapos_alap_kilenc_lapos_fej_merovaltozassal(self):
        self.alapmeres()
        self.r.ir('eszkozok/ki16_szamlalo/generator.py', CSONK % (LH.OKOK_RETEG['generator'],) + '# új\n')
        self.kilenc()
        self.r.lapok_ir(ALAP_HIBAK)
        for l in UJ_OT:     # az alap lapjai: csak a négy
            os.remove(LH.lap_ut(self.r.lapok, l))
        ut = LH.alap_ujramer(self.r.dir, self.r.lapok, alap='main', fej='HEAD', mero_konyvtar=self.r.mero)
        self.assertEqual(len([x for x in self.r.olvas(ut).split('\n')[2:] if x]), 56)
        self.r.mer(ALAP_HIBAK)
        self.assertEqual(self.r.kapu()[0], [])

    def test_kimaradt_okkal_elfogadva(self):
        self.kilenc()
        self.r.mer(ALAP_HIBAK, kimaradt={'HODIT-001': 'BUKÁS: nincs forrás', 'ALVIL-001': 'kilépési kód 1'})
        kimaradt = self.r.olvas(self.kimaradt_ut())
        self.assertIn('HODIT-001\tBUKÁS: nincs forrás', kimaradt)
        buk, allapot = self.r.kapu(elonezet=self.r.lapok)
        self.assertEqual(buk, [])
        self.assertEqual(len(allapot), 14 * 7)

    def test_ures_kimaradt_fajl_is_megiródik_es_hianya_bukas(self):
        self.r.mer(ALAP_HIBAK)
        ut = self.kimaradt_ut()
        self.assertEqual(self.r.olvas(ut).split('\n')[1:], ['lap\tok', ''])
        os.remove(os.path.join(self.r.dir, *ut.split('/')))
        self.r.commit('kimaradt törölve')
        self.assertEqual(feltetelek(self.r.kapu()[0]), ['F7'])

    def test_hibas_kimaradt_fajl_bukas(self):
        self.kilenc()
        self.r.mer(ALAP_HIBAK, kimaradt={'HODIT-001': 'ok'})
        ut = self.kimaradt_ut()
        jo = self.r.olvas(ut)
        for nev, rossz in (('üres ok', jo.replace('HODIT-001\tok', 'HODIT-001\t ')),
                           ('ismeretlen', jo + 'XYZ-001\tok\n'),
                           ('a táblában is áll', jo + 'ALVIL-001\tok\n'),
                           ('kiadandó', jo + 'HAMART-001\tok\n'),
                           ('hiányzik a sor', jo.replace('HODIT-001\tok\n', '')),
                           ('rossz fej', jo.replace('# fej=', '# fej=x', 1))):
            with self.subTest(nev):
                self.r.ir(ut, rossz)
                self.r.commit(nev)
                self.assertTrue(self.r.kapu()[0])
        self.r.ir(ut, jo)
        self.r.commit('jó')
        self.assertEqual(self.r.kapu()[0], [])

    def test_kimaradtnak_jelolt_lap_megvan_a_mappaban(self):
        self.kilenc()
        self.r.mer(ALAP_HIBAK, kimaradt={'HODIT-001': 'ok'})
        self.r.lap('HODIT-001')
        self.assertEqual(feltetelek(self.r.kapu(elonezet=self.r.lapok)[0]), ['F2'])

    def test_alapon_mert_lap_nem_tunhet_el(self):
        self.alapmeres()
        self.r.ir('adat/be.tsv', 'id\tertek\n1\tk\n')
        self.r.commit('lapbemenet')
        self.r.mer(ALAP_HIBAK, kimaradt={'ANTROP-001': 'most nem generálható'})
        buk = self.r.kapu()[0]
        self.assertEqual(feltetelek(buk), ['F3'])
        self.assertIn('ANTROP-001', buk[0][3])

    def test_torolt_motivum_mert_lapja_sem_tunhet_el(self):
        self.alapmeres()
        self.r.ir(LH.MOTIVUMOK, motivumok_tsv(NEGY[:3]))
        self.r.commit('motívum törölve')
        self.r.mer(ALAP_HIBAK)
        buk = self.r.kapu()[0]
        self.assertEqual(feltetelek(buk), ['F3'])
        self.assertIn('ANTROP-001', buk[0][3])

    def test_kimaradt_lista_es_mappa_egyezzen(self):
        self.kilenc()
        self.r.mer(ALAP_HIBAK, kimaradt={'HODIT-001': 'ok'})
        self.assertEqual(self.r.kapu(elonezet=self.r.lapok)[0], [])
        for nev, kimaradt in (('más lap', {'ALVIL-001': 'ok'}), ('több lap', {'HODIT-001': 'ok', 'ALVIL-001': 'ok'}), ('üres', {})):
            with self.subTest(nev):
                self.r.nem_generalhato(kimaradt)
                self.assertIn('F2', feltetelek(self.r.kapu(elonezet=self.r.lapok)[0]))
        os.remove(os.path.join(self.r.lapok, LH.NEM_GENERALHATO))
        self.assertEqual(feltetelek(self.r.kapu(elonezet=self.r.lapok)[0]), ['F2'])

    def test_meres_megall(self):
        self.kilenc()
        for nev, kimaradt, lapot_torol, lapot_ir in (
                ('nincs lap, nincs ok', {}, 'HODIT-001', None),
                ('megvan és fel is van sorolva', {'HODIT-001': 'ok'}, None, 'HODIT-001'),
                ('ismeretlen id', {'XYZ-001': 'ok'}, None, None),
                ('üres ok', {'HODIT-001': ' '}, None, None),
                ('kiadandó', {'ISTENTISZT-001': 'ok'}, None, None)):
            with self.subTest(nev):
                self.r.lapok_ir(ALAP_HIBAK, kimaradt)
                if lapot_torol:
                    os.remove(LH.lap_ut(self.r.lapok, lapot_torol))
                if lapot_ir:
                    self.r.lap(lapot_ir)
                self.r.fej_ir()
                with self.assertRaises(ValueError):
                    LH.meres(self.r.dir, self.r.lapok, 'HEAD', mero_konyvtar=self.r.mero, ts=TS)
                self.assertEqual(self.r.git('status', '--porcelain').strip(), '')   # hibánál nem ír


# Hamis lapgen: a HODIT-001 BUKÁS-t ad (félig írt lappal), a MENNY-001 nem ír lapot, a többi megírja.
HAMIS_GENERAL = '''# -*- coding: utf-8 -*-
import os
import sys
a = dict(zip(sys.argv[1::2], sys.argv[2::2]))
assert a['--cel'] == 'lexikon2'
lap, d = a['--id'], os.path.join(a['--kimenet'], 'lexikon')
sys.stdout.reconfigure(encoding='utf-8')
os.makedirs(d, exist_ok=True)
mod = ''
if os.path.isfile('mod.txt'):
    with open('mod.txt', encoding='utf-8') as f:
        mod = f.read().strip()
if lap == 'MENNY-001':
    print('  %s: nincs kész szakasz, fájl nem készült' % lap)
    sys.exit(0)
if lap == 'HODIT-001' and mod == 'traceback':
    raise MemoryError()
if lap == 'HODIT-001' and mod == 'jel':
    os.kill(os.getpid(), 9)
if lap == 'HODIT-001' and mod in ('ketto', 'nema0', 'nema1', 'mas_id'):
    if mod == 'mas_id':
        print('  BUKÁS (MENNY-001): x')
    sys.exit({'ketto': 2, 'nema0': 0, 'nema1': 1, 'mas_id': 1}[mod])
with open(os.path.join(d, lap + '_TUDOMANYOS.md'), 'w', encoding='utf-8') as f:
    f.write('# ' + lap)
if lap == 'HODIT-001':
    print('  BUKÁS (HODIT-001):' + chr(9) + 'a forrás hiányzik ' + 'x' * 600)
    sys.exit(1)
'''


class T11Generalj(Alap):
    def setUp(self):
        super().setUp()
        self.r.ir('eszkozok/general.py', HAMIS_GENERAL)
        self.r.ir(LH.MOTIVUMOK, motivumok_tsv(NEGY + ('MENNY-001', 'HODIT-001')))
        self.r.commit('hamis lapgen')
        self.mappa = tempfile.mkdtemp(prefix='lap_hibaszam_gen_')

    def tearDown(self):
        shutil.rmtree(self.mappa, ignore_errors=True)
        super().tearDown()

    def general(self, mappa=None):
        return LH.generalj(self.r.dir, mappa or self.mappa, ki=io.StringIO())

    def test_generalas_es_meres(self):
        kimaradt = self.general()
        self.assertEqual(sorted(kimaradt), ['HODIT-001', 'MENNY-001'])
        self.assertEqual(kimaradt['MENNY-001'], 'MENNY-001: nincs kész szakasz, fájl nem készült')
        self.assertIn('BUKÁS (HODIT-001): a forrás hiányzik', kimaradt['HODIT-001'])
        self.assertLessEqual(len(kimaradt['HODIT-001']), LH.OK_SZOVEG_MAX)
        self.assertNotIn('\t', kimaradt['HODIT-001'])
        self.assertIsNone(LH.lap_ut(self.mappa, 'HODIT-001'))     # a félig írt lap törölve
        for l in NEGY:
            self.assertIsNotNone(LH.lap_ut(self.mappa, l))
        with open(os.path.join(self.mappa, 'FEJ'), encoding='utf-8') as f:
            self.assertEqual(f.read().strip(), self.r.git('rev-parse', 'HEAD').strip())
        LH.meres(self.r.dir, self.mappa, 'HEAD', mero_konyvtar=self.r.mero, ts=TS)
        self.r.commit('mérés')
        self.assertEqual(self.r.kapu(elonezet=self.mappa)[0], [])

    def test_varatlan_hiba_megall_es_nem_ir(self):
        for mod in ('traceback', 'jel', 'ketto', 'nema0', 'nema1', 'mas_id'):
            with self.subTest(mod):
                self.r.ir('mod.txt', mod)
                mappa = tempfile.mkdtemp(prefix='lap_hibaszam_gen_')
                try:
                    with self.assertRaises(ValueError):
                        self.general(mappa)
                    self.assertFalse(os.path.exists(os.path.join(mappa, 'FEJ')))
                    self.assertFalse(os.path.exists(os.path.join(mappa, LH.NEM_GENERALHATO)))
                finally:
                    shutil.rmtree(mappa, ignore_errors=True)

    def test_nem_ures_mappa_megall(self):
        self.general()
        with self.assertRaises(ValueError):
            self.general()

    def test_repon_beluli_mappa_megall(self):
        with self.assertRaises(ValueError):
            self.general(os.path.join(self.r.dir, 'ki'))

    def test_commitolatlan_lapbemenet_megall(self):
        self.r.ir('adat/be.tsv', 'id\tertek\n1\tpiszkos\n')
        with self.assertRaises(ValueError):
            self.general()


if __name__ == '__main__':
    unittest.main(verbosity=1)
