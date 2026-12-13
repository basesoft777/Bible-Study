#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""teszt_szamlalo_pontossag.py -- a szamlalo_pontossag.py (F241-K54, E51) egységtesztje fixture-ön (ideiglenes git-repó,
a valódi `adat/hibaokok.tsv` nélkül). Futtatás: python eszkozok/teszt_szamlalo_pontossag.py"""
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import szamlalo_pontossag as SP  # noqa: E402

REGI_FEJ = ('ok_id', 'leiras', 'lanc_pont', 'szamlalo', 'elotte', 'utana', 'allapot', 'proveniencia')
UJ_FEJ = ('ok_id', 'leiras', 'lanc_pont', 'szamlalo', 'elotte', 'utana', 'allapot', 'pontossag', 'teljesseg', 'meres',
          'proveniencia')
PROV = 'scope=teszt | forras=manual | ts=2026-12-13'


def meres_tsv(*iteletek, csoport='OK-A'):
    sorok = ['\t'.join(SP.MERES_OSZLOPOK)]
    for i, it in enumerate(iteletek, 1):
        sorok.append('\t'.join(('L-001', str(i), csoport, it, 'generátor' if it == SP.VALODI else '-', 'bizonyíték')))
    return '\n'.join(sorok) + '\n'


def ok_sor(ok_id='OK-A', utana='3', allapot='nyitott', pontossag='-', teljesseg='-', meres='-', szamlalo='python x.py'):
    return (ok_id, 'leírás', 'generator', szamlalo, '5', utana, allapot, pontossag, teljesseg, meres, PROV)


def tabla(fej, *sorok):
    return '\n'.join(['# teszt', '\t'.join(fej)] + ['\t'.join(s) for s in sorok]) + '\n'


class Szamolas(unittest.TestCase):
    def test_pontossag_es_teljesseg(self):
        s = SP.szamol(SP.meres_sorai(meres_tsv(SP.VALODI, SP.VALODI, SP.VALODI, SP.ALPOZITIV, SP.NEM_ELDONTHETO,
                                               SP.MEGTALALT, SP.ALNEGATIV)))
        self.assertEqual(s['n'], 5)
        self.assertAlmostEqual(s['pontossag'], 0.75)
        self.assertAlmostEqual(s['teljesseg'], 0.5)
        self.assertEqual(SP.formaz(s['pontossag']), '0.75')

    def test_nevezo_nulla(self):
        s = SP.szamol(SP.meres_sorai(meres_tsv(SP.NEM_ELDONTHETO)))
        self.assertIsNone(s['pontossag'])
        self.assertEqual(SP.formaz(s['teljesseg']), '-')

    def test_csoport_szures(self):
        szoveg = meres_tsv(SP.VALODI) + '\t'.join(('L', '9', 'OK-B', SP.ALPOZITIV, '-', 'b')) + '\n'
        self.assertEqual(SP.szamol(SP.meres_sorai(szoveg), 'OK-B')['pontossag'], 0.0)

    def test_rossz_fejlec_es_itelet(self):
        with self.assertRaises(SP.MeresHiba):
            SP.meres_sorai('lap\tsor\n')
        with self.assertRaises(SP.MeresHiba):
            SP.meres_sorai(meres_tsv('VALODI'))   # ékezet nélkül: ismeretlen ítélet
        with self.assertRaises(SP.MeresHiba):
            SP.meres_sorai(meres_tsv(SP.VALODI).replace('\tbizonyíték', ''))

    def test_meres_mezo(self):
        self.assertEqual(SP.meres_mezo('naplok/x.tsv n=12'), ('naplok/x.tsv', 12))
        self.assertEqual(SP.meres_mezo('naplok/x.tsv'), ('naplok/x.tsv', None))
        for rossz in ('-', 'x.tsv', 'naplok/x.txt', 'naplok/x.tsv n=a'):
            with self.assertRaises(ValueError):
                SP.meres_mezo(rossz)


class SorEllenorzes(unittest.TestCase):
    def _sor(self, **kw):
        return dict(zip(UJ_FEJ, ok_sor(**kw)))

    def _hibak(self, talalatok):
        return [u for sz, u in talalatok if sz == SP.HIBA]

    def test_egyezo_meres(self):
        m = SP.meres_sorai(meres_tsv(*[SP.VALODI] * 10))
        self.assertEqual(SP.sor_ellenorzes(self._sor(utana='10', pontossag='1.00'), m), [])

    def test_elter_a_sorszam(self):
        m = SP.meres_sorai(meres_tsv(*[SP.VALODI] * 10))
        h = self._hibak(SP.sor_ellenorzes(self._sor(utana='11', pontossag='1.00'), m))
        self.assertEqual(len(h), 1)
        self.assertIn('találatszáma 11', h[0])

    def test_mintanal_az_n_szamit(self):
        m = SP.meres_sorai(meres_tsv(*[SP.VALODI] * 10))
        self.assertEqual(self._hibak(SP.sor_ellenorzes(self._sor(utana='300', pontossag='1.00'), m, n=10)), [])

    def test_alcsoportos_pontossag_es_ok_id_teljesseg(self):
        szoveg = meres_tsv(*[SP.VALODI] * 10, csoport='alcsoport-1') + '\t'.join(
            ('L', '99', 'OK-A', SP.ALNEGATIV, 'generátor', 'b')) + '\n'
        self.assertEqual(self._hibak(SP.sor_ellenorzes(self._sor(utana='10', pontossag='1.00', teljesseg='0.00'),
                                                       SP.meres_sorai(szoveg))), [])

    def test_nem_igazolt_ismert_hely(self):
        szoveg = meres_tsv(*([SP.VALODI] * 10 + [SP.MEGTALALT, SP.NEM_IGAZOLT]))
        s = SP.szamol(SP.meres_sorai(szoveg))
        self.assertEqual((s['n'], s['teljesseg']), (10, 1.0))
        self.assertEqual(self._hibak(SP.sor_ellenorzes(self._sor(utana='10', pontossag='1.00', teljesseg='1.00'),
                                                       SP.meres_sorai(szoveg))), [])

    def test_rossz_pontossag(self):
        m = SP.meres_sorai(meres_tsv(*([SP.VALODI] * 9 + [SP.ALPOZITIV])))
        h = self._hibak(SP.sor_ellenorzes(self._sor(utana='10', pontossag='0.95'), m))
        self.assertTrue(any('`pontossag` mező 0.95' in u and '0.90' in u for u in h), h)

    def test_rossz_teljesseg(self):
        m = SP.meres_sorai(meres_tsv(*([SP.VALODI] * 10 + [SP.MEGTALALT, SP.ALNEGATIV])))
        h = self._hibak(SP.sor_ellenorzes(self._sor(utana='10', pontossag='1.00', teljesseg='1.00'), m))
        self.assertTrue(any('`teljesseg`' in u for u in h), h)

    def test_kesz_teljesseg_nelkul(self):
        m = SP.meres_sorai(meres_tsv())
        h = self._hibak(SP.sor_ellenorzes(self._sor(utana='0', allapot='kesz'), m))
        self.assertTrue(any('`kesz`' in u for u in h), h)
        m2 = SP.meres_sorai(meres_tsv(SP.MEGTALALT, SP.MEGTALALT))
        self.assertEqual(self._hibak(SP.sor_ellenorzes(self._sor(utana='0', allapot='kesz', teljesseg='1.00'), m2)), [])

    def test_kis_minta_csak_jelzes(self):
        m = SP.meres_sorai(meres_tsv(SP.VALODI, SP.VALODI, SP.VALODI))
        t = SP.sor_ellenorzes(self._sor(utana='3', pontossag='1.00'), m)
        self.assertEqual(t, [(SP.FIGYELMEZTETES, 'OK-A: kis minta (n=3 < 10)')])
        self.assertEqual(SP.FIGYELMEZTETES, 'FIGYELMEZTETES')   # a kapukeret szintneve (ellenorzes/kozos.py)

    def test_tobb_okot_fedo_meres(self):
        szoveg = meres_tsv(*[SP.VALODI] * 10) + '\t'.join(('L', '99', 'OK-B', SP.ALPOZITIV, '-', 'b')) + '\n'
        self.assertEqual(self._hibak(SP.sor_ellenorzes(self._sor(utana='10', pontossag='1.00'),
                                                       SP.meres_sorai(szoveg))), [])

    def test_kuszob_nincs_elesitve(self):
        m = SP.meres_sorai(meres_tsv(*([SP.VALODI] * 5 + [SP.ALPOZITIV] * 5)))
        t = SP.sor_ellenorzes(self._sor(utana='10', pontossag='0.50'), m)
        self.assertEqual(self._hibak(t), [])
        self.assertTrue(any('nincs élesítve' in u for sz, u in t if sz == SP.FIGYELMEZTETES))
        t2 = SP.sor_ellenorzes(self._sor(utana='10', pontossag='0.50'), m, kuszob_eles=True)
        self.assertEqual(len(self._hibak(t2)), 1)
        self.assertEqual(self._hibak(SP.sor_ellenorzes(self._sor(utana='10', pontossag='0.50'), m, kuszob=0.5,
                                                      kuszob_eles=True)), [])


class Kapu(unittest.TestCase):
    """A base..head kapu ideiglenes git-repón."""

    def setUp(self):
        self.root = tempfile.mkdtemp(prefix='szp_teszt_')
        self._git('init', '-q')
        self._git('config', 'user.email', 'teszt@example.invalid')
        self._git('config', 'user.name', 'teszt')
        self._git('config', 'core.autocrlf', 'false')

    def tearDown(self):
        shutil.rmtree(self.root, ignore_errors=True)

    def _git(self, *args):
        subprocess.run(['git', '-C', self.root] + list(args), check=True, capture_output=True)

    def _commit(self, fajlok):
        for rel, tartalom in fajlok.items():
            ut = os.path.join(self.root, *rel.split('/'))
            os.makedirs(os.path.dirname(ut), exist_ok=True)
            with open(ut, 'w', encoding='utf-8', newline='\n') as f:
                f.write(tartalom)
        self._git('add', '-A')
        self._git('commit', '-q', '-m', 'x')
        return subprocess.run(['git', '-C', self.root, 'rev-parse', 'HEAD'], capture_output=True,
                              check=True).stdout.decode().strip()

    def _alap(self, *sorok, fej=UJ_FEJ):
        return self._commit({SP.HIBAOKOK: tabla(fej, *sorok)})

    def _hibak(self, alap, fej):
        return [t for t in SP.ellenoriz(alap, fej, self.root) if t[0] == SP.HIBA]

    def test_regi_sema_nem_fut(self):
        a = self._commit({SP.HIBAOKOK: tabla(REGI_FEJ, ok_sor()[:7] + (PROV,))})
        b = self._commit({SP.HIBAOKOK: tabla(REGI_FEJ, ok_sor()[:7] + (PROV,), ok_sor('OK-B')[:7] + (PROV,))})
        self.assertEqual(SP.ellenoriz(a, b, self.root), [])

    def test_regi_sor_nem_hat(self):
        a = self._alap(ok_sor())
        b = self._commit({SP.HIBAOKOK: tabla(UJ_FEJ, ok_sor()), 'naplok/mas.txt': 'x\n'})
        self.assertEqual(SP.ellenoriz(a, b, self.root), [])

    def test_uj_sor_egyezo_meressel(self):
        a = self._alap()
        b = self._commit({SP.HIBAOKOK: tabla(UJ_FEJ, ok_sor(utana='10', pontossag='0.90',
                                                             meres='naplok/m.tsv')),
                          'naplok/m.tsv': meres_tsv(*([SP.VALODI] * 9 + [SP.ALPOZITIV]))})
        self.assertEqual(self._hibak(a, b), [])

    def test_hianyzo_merofajl(self):
        a = self._alap()
        b = self._commit({SP.HIBAOKOK: tabla(UJ_FEJ, ok_sor(meres='naplok/nincs.tsv'))})
        h = self._hibak(a, b)
        self.assertEqual(len(h), 1)
        self.assertIn('nem szerepel a diffben', h[0][3])
        self.assertEqual(h[0][2], 3)   # a megjegyzés és a fejléc után

    def test_merofajl_nincs_a_diffben(self):
        a = self._commit({SP.HIBAOKOK: tabla(UJ_FEJ), 'naplok/m.tsv': meres_tsv(SP.VALODI)})
        b = self._commit({SP.HIBAOKOK: tabla(UJ_FEJ, ok_sor(utana='1', pontossag='1.00', meres='naplok/m.tsv'))})
        self.assertIn('nem szerepel a diffben', self._hibak(a, b)[0][3])

    def test_torolt_merofajl(self):
        a = self._commit({SP.HIBAOKOK: tabla(UJ_FEJ), 'naplok/m.tsv': meres_tsv(SP.VALODI)})
        self._git('rm', '-q', 'naplok/m.tsv')
        b = self._commit({SP.HIBAOKOK: tabla(UJ_FEJ, ok_sor(utana='1', pontossag='1.00', meres='naplok/m.tsv'))})
        self.assertIn('hiányzik a mérő TSV', self._hibak(a, b)[0][3])

    def test_ekezetes_merofajl(self):
        a = self._alap()
        b = self._commit({SP.HIBAOKOK: tabla(UJ_FEJ, ok_sor(utana='10', pontossag='1.00',
                                                             meres='naplok/mérés_á.tsv')),
                          'naplok/mérés_á.tsv': meres_tsv(*[SP.VALODI] * 10)})
        self.assertEqual(self._hibak(a, b), [])

    def test_rossz_meres_mezo(self):
        a = self._alap()
        b = self._commit({SP.HIBAOKOK: tabla(UJ_FEJ, ok_sor(meres='-'))})
        self.assertIn('`meres` mező alakja', self._hibak(a, b)[0][3])

    def test_szamlalo_valtozasa_hatalyba_von(self):
        a = self._alap(ok_sor())
        b = self._commit({SP.HIBAOKOK: tabla(UJ_FEJ, ok_sor(szamlalo='python y.py'))})
        self.assertEqual(len(self._hibak(a, b)), 1)

    def test_keszre_valtas(self):
        a = self._alap(ok_sor(utana='0'))
        b = self._commit({SP.HIBAOKOK: tabla(UJ_FEJ, ok_sor(utana='0', allapot='kesz', meres='naplok/k.tsv')),
                          'naplok/k.tsv': meres_tsv()})
        h = self._hibak(a, b)
        self.assertTrue(any('`kesz`' in t[3] for t in h), h)

    def test_kiadott_merofajl_rossz_fejlec(self):
        a = self._alap()
        b = self._commit({SP.HIBAOKOK: tabla(UJ_FEJ, ok_sor(meres='naplok/m.tsv')), 'naplok/m.tsv': 'a\tb\n'})
        self.assertIn('fejléc', self._hibak(a, b)[0][3])


class SzabalyBekotes(unittest.TestCase):
    """Az E51 a szabalyok.py-ban kapcsolatlan: függvény van, a kapulistában (SZINT) még nincs (a bekötés a merge után)."""

    def test_e51_kapcsolatlan(self):
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ellenorzes'))
        import szabalyok
        self.assertTrue(callable(szabalyok.e51_szamlalo_pontossag))
        self.assertNotIn('E51', szabalyok.SZINT)
        self.assertNotIn('E51', szabalyok.SZABALYOK_FUGGVENYEI)
        self.assertEqual(szabalyok.e51_szamlalo_pontossag('', ''), [])


if __name__ == '__main__':
    unittest.main(verbosity=1)
