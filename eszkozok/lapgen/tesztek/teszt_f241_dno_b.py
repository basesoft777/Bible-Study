"""F241 DT-F241dno, B csoport (1., 2., 4., 7., 8., 9., 10.): a lapgenerátor sablonhívásai, tételenként egy teszt.

Szakaszonként számol, egész lapot nem generál. Futtatás:
    python eszkozok/lapgen/tesztek/futtat.py f241_dno_b
"""
import dataclasses
import sys
import unittest
from types import SimpleNamespace

import kozos
from teszt_f241_dnm import HAM, IST, b, modell, nfc, szakasz, sor
from lapgen import bemenet
from lapgen.megjelenites.md import hatastortenet as HM
from lapgen.megjelenites.md import lxx as LM
from lapgen.megjelenites.md.iro import Lapiro
from lapgen.szamitas import lxx as LX
from lapgen.szamitas.hatastortenet import UszMit
from lapgen.szoveg import Kezi, kiiras, proza

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

TEREMT = 'TEREMT-001'


def ny():
    return bemenet.nyelv(b())


def szoveg(p):
    return nfc(kiiras(p).szoveg)


class Usz(unittest.TestCase):
    def test_1_a_bevezeto_nem_mond_gorog_forditast(self):
        for vege in ('', '.nulla', '.egy', '.egy.elter'):
            for ag in ('tematikus', 'szo_nelkul'):
                m = kozos.sablon_mondat('s9.usz.bevezeto.%s%s' % (ag, vege))
                self.assertNotIn('görög fordításban', m)
                self.assertIn('ószövetségi táblázat Septuaginta-oszlopában', m)
        t = '\n'.join(szakasz(HAM, 'hatastortenet'))
        self.assertIn('mely verseiben állnak az ószövetségi táblázat Septuaginta-oszlopában.', t)

    def test_2_az_oszlopfej_es_a_mit_mutat(self):
        t = '\n'.join(szakasz(HAM, 'hatastortenet'))
        self.assertIn('| Ugyanez a szó az ószövetségi táblázat Septuaginta-oszlopában (1Móz 3–9) |', t)
        self.assertNotIn('görög fordításában |', t)
        egyezok = [s for s in modell(HAM, 'hatastortenet').usz.sorok if s.mit is UszMit.EGYEZO]
        self.assertEqual([s.osz_db for s in egyezok], [4])
        self.assertIn('A Vulgata az újszövetségi helyeken és az ószövetségi táblázat 4 versében ugyanazt a latin '
                      'szócsaládot használja', t)
        self.assertNotIn('könyvének 4 versében', t)
        self.assertIn('ahol az ószövetségi táblázat Septuaginta-oszlopában ugyanez a görög szócsalád áll', t)


class Tanuk(unittest.TestCase):
    def test_4_kozepkori_kor_es_oszlopfej(self):
        t = '\n'.join(szakasz(HAM, 'hatastortenet'))
        self.assertNotIn('12. sz.', t)
        self.assertIn('· középkori |', t)
        self.assertIn('kor (az évszázad a felhasznált tanúindex évszámából) |', t)

    def test_9_kozepkori_bevezeto(self):
        for lap in (HAM, TEREMT):
            self.assertIn('Ezeket ókori és középkori keresztény, valamint rabbinikus értelmezések egészítik ki.',
                          '\n'.join(szakasz(lap, 'hatastortenet')), lap)
        ist = '\n'.join(szakasz(IST, 'hatastortenet'))
        self.assertIn('Ezeket az ókori keresztény értelmezések egészítik ki.', ist)
        tk = modell(HAM, 'hatastortenet').tanuk
        self.assertTrue(tk.glossa)
        m = szoveg(HM._bevezeto(ny(), dataclasses.replace(tk, glossa=False)))
        self.assertIn('Ezeket az ókori keresztény és rabbinikus értelmezések egészítik ki.', m)


class Septuaginta(unittest.TestCase):
    def _sz(self, **db):
        alap = dict(egyezo=0, szocsalad=0, eltero=0, nincs_par=0, minusz=0, fuggoben=0, szamozas=0, nincs_szo=0)
        alap.update(db)
        return LX.Szamlalo(**alap)

    def test_7_tobb_es_egy_heber_szo(self):
        m = modell(HAM, 'lxx')
        self.assertGreater(m.heber_db, 1)
        t = '\n'.join(szakasz(HAM, 'lxx'))
        self.assertIn(kozos.sablon_mondat('s5.hid.nincs_szo').replace('{n}', '3'), t)
        self.assertIn('(a) A versben a motívum egyik héber szava sem áll.', szakasz(HAM, 'lxx'))
        self.assertNotIn('A motívum héber szava 3 versben nem áll.', t)
        n = ny()
        sz = self._sz(nincs_szo=3, egyezo=1)
        for egy, uj in ((True, 'A motívum héber szava 3 versben nem áll.'),
                        (False, kozos.sablon_mondat('s5.osszesites.nincs_szo').replace('{n}', '3'))):
            self.assertIn(uj, [szoveg(x) for x in LM.osszesites(n, sz, egy)])
            hid = szoveg(LM.hid_bekezdes(n, LX.Osszevetes((), sz, (), (), (), fok=LX.hid_fok(sz),
                                                          heber_db=1 if egy else 2)))
            self.assertIn(uj if egy else kozos.sablon_mondat('s5.hid.nincs_szo').replace('{n}', '3'), hid)
        nsz = self._sz(nincs_szo=3)
        self.assertIn('3 helyen nem áll a motívum héber szava', szoveg(LM.nincs_gorog_mondat(n, nsz, True)))
        self.assertIn('3 helyen a motívum egyik héber szava sem áll', szoveg(LM.nincs_gorog_mondat(n, nsz)))
        self.assertEqual(szoveg(LM._itelet(n, LX.Itelet.NINCS_SZO, True)), 'A versben nem áll a motívum héber szava.')
        self.assertEqual(szoveg(LM._itelet(n, LX.Itelet.NINCS_SZO, False)),
                         'A versben a motívum egyik héber szava sem áll.')

    def test_8_a_nevpar_mondata_a_gorog_szavak_szama_szerint(self):
        ist = sor(IST, 'szocikkek', 'A שֵׁם (sém) a motívum')
        self.assertNotIn('újszövetségi igék között', ist)
        mondatok = [x for r in modell(IST, 'szocikkek').nyelvek if r.lxx is not None for x in r.lxx.mondatok]
        mondat = next(x for x in mondatok if x.nev_tars is not None)
        nagy = lambda ny_, szo: proza(Kezi('שֵׁם (sém)', 'teszt'))
        kerdes = lambda db: szoveg(LM._szo_mondat(ny(), dataclasses.replace(mondat, gorog_db=db), nagy))
        self.assertIn('a motívum újszövetségi szava nem ennek a párja.', kerdes(1))
        self.assertIn('a motívum újszövetségi szavai között nincs párja.', kerdes(2))
        self.assertNotIn('a motívum újszövetségi', kerdes(0))
        self.assertIn('a görög fordítás alapján', kerdes(0))
        self.assertIn(nfc(kerdes(mondat.gorog_db).split('; ', 1)[1]), ist)


class Osz(unittest.TestCase):
    def test_10_a_lab_a_szocsaladot_is_mondja(self):
        for kulcs in ('s9.osz.lab', 's9.osz.lab.resz'):
            self.assertIn('ugyanazt a görög szót vagy szócsaládot használja-e', kozos.sablon_mondat(kulcs))
        t = '\n'.join(szakasz(HAM, 'hatastortenet'))
        self.assertIn('ugyanazt a görög szót vagy szócsaládot használja-e', t)


class NincsSzoMondat(unittest.TestCase):
    def test_7_a_mondat_nem_kezdodik_szamjeggyel_es_egyertelmu(self):
        sorok = '\n'.join(szakasz(HAM, 'lxx'))
        self.assertIn('Van 3 vers, amelyben a motívum héber szavai közül egyik sem áll.', sorok)
        self.assertNotIn('egyik sem áll 3 versben', sorok)


if __name__ == '__main__':
    unittest.main()
