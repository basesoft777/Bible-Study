"""F241-KI25.1 — a két jóváhagyott lapmondat (a szerkesztő, 2026-12-24: „Elfogadom a javitasokat”).

N137: a csukott hivatkozásos sor felirata, ha a kinyitott részben a számnál kevesebb hely látszik.
N149: a 4.14 módszer-mondat „A többi szónál” tagmondata; a példa csak ott áll, ahol a két alak szerepel.
"""
import sys
import types
import unittest
from unittest import mock

import kozos  # noqa: F401
from lapgen import bemenet
from lapgen.bemenet import kartya_lap as KL
from lapgen.megjelenites.md import kartya as md_kartya
from lapgen.megjelenites.md import szotari_karoli as SK_md
from lapgen.megjelenites.md.iro import Lapiro
from lapgen.szamitas import kartya as kartya_sz
from lapgen.szamitas import szocikkek as SZ
from lapgen.szamitas import szotari_karoli as SK
from lapgen.szoveg import Kezi, MotivumId, Strong, kiiras, proza

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

_B = bemenet.Bemenet(kozos.GYOKER)
_NY = bemenet.nyelv(_B)


class N137_CsukottFelirat(unittest.TestCase):
    """A valódi `_futam_elem` → lapmodell → megjelenítő lánc, egy szakaszos futammal."""

    def _summary(self, latszo, hely_db):
        strong = Strong('H2555')
        vazlat = KL.Jelolt(latszo, 'B18', 'szoveg_hu', strong)
        jelol = types.SimpleNamespace(g=types.SimpleNamespace(jel=lambda *a, **k: _B.forrasszoveg(
            'B18', 'szoveg_hu', '1.a', strong)))
        elem = KL._futam_elem(jelol, strong, [('1.a', ('x', '1.a'), vazlat, 'ember ellen', hely_db,
                                               None, vazlat)])
        oc = elem.adat
        iro = Lapiro()
        md_kartya._futam(iro, _NY, kartya_sz.Futam(
            tuple(kartya_sz._l(j) for j in oc.jelek), (), oc.hely_db,
            tuple(kartya_sz.Vazlat(kartya_sz._l(j), kartya_sz.darabok(_B, t), None) for j, t in oc.vazlatok),
            oc.reszleges), None)
        summary = next(s.szoveg for s in iro.kesz() if 'summary' in s.szoveg)
        arnyek = elem.bek.szoveg().split('\n')[1]
        return summary, arnyek      # a lapra írt sor és az árnyék-keret (a régi lánc mintái ezen futnak)

    def test_kevesebb_hely_latszik(self):
        for szoveg in self._summary('1.a ember ellen 1Móz 31:36', 5):
            self.assertIn('(a teljes szakaszban 5 hivatkozás)', szoveg)

    def test_nem_latszik_hely(self):
        for szoveg in self._summary('elront, tönkretesz', 53):
            self.assertIn('(a teljes szakaszban 53 hivatkozás)', szoveg)

    def test_minden_hely_latszik(self):
        for szoveg in self._summary('1Móz 31:36, 37', 2):
            self.assertIn('(2 hivatkozás)', szoveg)


class N149_ModszerMondat(unittest.TestCase):

    # a jóváhagyott mondat betűre; a két változat csak a zárójel példájában tér el
    ELEJE = (
        'A rejtett és a hamis párhuzam a Károli állandó magyar kulcsszavával mérhető: azzal a magyar szóval, '
        'amely a szó motívumhelyeinek legalább felében ugyanabban a szótári alakban áll (legalább 3 helyen '
        'álló szónál). Ilyen kulcsszava a motívum 4 szava közül 1 szónak van: sz: k0. A többi szónál egyetlen '
        'szótári alak sem éri el ezt az arányt '
    )
    VEGE = (
        ' itt külön számítanak), vagy a szó kevesebb mint 3 helyen áll, ezért azoknál a rejtett és a hamis '
        'párhuzam ezzel a módszerrel nem mérhető; a magyar szavaik a 4.10. pontban állnak.'
    )

    def _bevezeto(self, rokon_pelda):
        k = [types.SimpleNamespace(szavak=(0,), kulcsszavak=('k0',))]
        m = types.SimpleNamespace(szavak_szama=4, kulcsok=k, rejtett=(1,), hamis_szam=0, mogott=(), talalat=1,
                                  teves_szazalek=1, rejtett_szam=0, rokon_pelda=rokon_pelda)
        with mock.patch.object(SK_md, '_idezett', lambda ny, szo: proza(Kezi(szo, 'teszt'))), \
                mock.patch.object(SK_md, '_kombo_nevelovel', lambda *a: proza(Kezi('sz', 'teszt'))):
            return kiiras(SK_md._bevezeto(_NY, 4, m, None, None, 10)).szoveg

    def test_a_peldaval(self):
        self.assertTrue(self._bevezeto(True).startswith(
            self.ELEJE + '(a rokon alakok, például az »erőszak« és az »erőszakosság«,' + self.VEGE + ' **Hamis'))

    def test_pelda_nelkul(self):
        t = self._bevezeto(False)
        self.assertTrue(t.startswith(self.ELEJE + '(a rokon alakok' + self.VEGE + ' **Hamis'))
        self.assertNotIn('erőszak', t)

    def test_a_pelda_csak_hamart_001_en(self):
        jel = {}
        for mot in ('HAMART-001', 'ALVIL-001'):
            f = SZ._Forrasok(_B, MotivumId(mot))
            jel[mot] = SK._parhuzam(SK._Szamolo(f), f.sorok).rokon_pelda
        self.assertEqual(jel, {'HAMART-001': True, 'ALVIL-001': False})


if __name__ == '__main__':
    unittest.main()
