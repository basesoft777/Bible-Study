"""F241-KI23.26, a nyolcadik beírás (`naplok/BEOLVASZTAS/ismert/`): a szerkesztő elfogadott mondatai és számai, a kész lap generálása
nélkül, a számítás és a sablontábla szintjén.

Futtatás: python eszkozok/lapgen/tesztek/futtat.py f241_ki23_26_ismert
"""
import sys
import unittest
from types import SimpleNamespace

import kozos
from lapgen import bemenet, fo
from lapgen.bemenet import gerinc as gerinc_be
from lapgen.megjelenites.md import szocikkek
from lapgen.szamitas import dontesi_ut, lxx, szotari_nave
from lapgen.szamitas import szocikkek as SZ
from lapgen.szoveg import MotivumId, kiiras

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

HAMART, ISTENTISZT = MotivumId('HAMART-001'), MotivumId('ISTENTISZT-001')


def _sz(lathato):
    return kiiras(lathato).szoveg


class Ismert(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.b = bemenet.Bemenet(kozos.GYOKER)
        cls.ny = bemenet.nyelv(cls.b)

    def _korny(self, motivum):
        return fo.Kornyezet(self.b, motivum, fo.Mod.MUNKA)

    def _okok(self, motivum):
        """{az ok címkéje: versszám} a Döntési út modelljéből (ugyanaz, amelyből a melléklet ír); a kapu futtatva."""
        v = dontesi_ut.kapu(dontesi_ut.szamit(self._korny(motivum))).vizsgalat
        return v, {_sz(o.ok): (o.versszam, [h.kod for h in o.versek]) for o in v.egyen_okok}

    def test_7_8_a_ket_kizart_vers_csoportja(self):
        """Hós 10:5: saját ok; Jel 12:16: a tematikus párhuzamok közt; az összegek egyeznek."""
        v, okok = self._okok(HAMART)
        self.assertEqual(okok['bálvány miatti gyász, nem a föld gyásza'], (1, ['Hós 10:5']))
        self.assertIn('Jel 12:16', okok['csak tematikus párhuzam, lexikai kapcsolat nélkül'][1])
        self.assertNotIn('Jel 12:16', okok['egy másik motívum tárgya'][1])
        self.assertEqual(okok['az öröklött bűnösség kérdése, amelyet ez a vizsgálat nem dönt el'], (2, ['Ef 2:1', 'Ef 2:3']))
        self.assertEqual(sum(n for n, _v in okok.values()), v.egyen)
        self.assertEqual(v.csoport + v.egyen + v.bent + v.nyitva, v.osszes)

    def test_13_a_nevadas_ket_verse_es_a_negy_elozmeny(self):
        v, okok = self._okok(ISTENTISZT)
        # DT-F241dlr: a hat verset csak elvetett Károli-utalás hozta egyenként; a két névadó verset a szókeresés is hozza
        self.assertNotIn('névadás', okok)
        self.assertNotIn('a névadás előzménye', okok)
        csoport = [{h.kod for h in o.versek} for o in v.csoport_okok]
        self.assertEqual(sum({'1Móz 25:25', '1Móz 25:26'} <= c for c in csoport), 1)
        self.assertFalse(set().union(*csoport) & {'1Móz 25:%d' % n for n in (21, 22, 23, 24)})
        self.assertEqual(sum(n for n, _v in okok.values()), v.egyen)
        self.assertEqual(v.csoport + v.egyen + v.bent + v.nyitva, v.osszes)

    def test_3_a_husz_sor_gorog_szava_nem_vizsgalt_szo(self):
        """A „nem az itt vizsgált újszövetségi szavak egyike” minden sorára igaz: a megfelelő egyik vizsgált szó és családja sem."""
        f = SZ.forrasok(self.b, HAMART)
        m = lxx.osszevetes(f)
        sorok = [s for s in m.sorok if s.itelet is lxx.Itelet.NINCS_PAR]
        self.assertEqual((len(sorok), m.szamlalo.nincs_par), (21, 21))   # az 1Móz 4:10 adámája is (DT-F241dnm, #11)
        vizsgalt = {_sz(f.szo(st).alak) for st in SZ.motivum_szavai(f.sorok) if not st.heber}
        self.assertEqual(len(vizsgalt), 5)
        for s in sorok:
            self.assertIsNotNone(s.gorog.lemma, s.vers.kod)
            self.assertNotIn(_sz(s.gorog.lemma), vizsgalt, s.vers.kod)

    def test_11_a_ketszer_allo_romlas_ige_mindket_jelentese(self):
        k = next(k for r in SZ.szamit(self._korny(HAMART)).nyelvek for k in r.kartyak if k.strong.kod == 'H7843')
        jelek = [c for c in k.helyein if '1Móz 6:12' in {v.kod for v in c.versek}]
        self.assertEqual(len(jelek), 1)
        self.assertEqual(len(jelek[0].nevek), 2)

    def test_12_az_altetel_kimarad_a_tema_marad(self):
        m = szotari_nave.szamit(SZ.forrasok(self.b, HAMART), HAMART)
        t = next(t for t in m.temak if _sz(t.nev.angol) == 'ANTEDILUVIANS')
        self.assertEqual([_sz(a.nev.angol) for a in t.altetelek], ['Destruction of', 'Wickedness of'])
        self.assertEqual(len(t.motivumversek), 4)

    def test_15_a_kapcsolodo_szocikkek_csak_cim_elott(self):
        self.assertIn('— kapcsolódó szócikkek: {reszek', self.ny.s.sor('s4.p3.sor.cikkek').mondat)
        self.assertNotIn('kapcsolódó szócikkek', self.ny.s.sor('s4.p3.sor').mondat)

    def test_22_egyetlen_szocikknel_egyes_szam(self):
        """0 szócikkcím: `s4.p3.sor`; 1: `s4.p3.sor.cikkek.egy` (a cím és a TWOT-szám egy mezőben); 2: `s4.p3.sor.cikkek`."""
        ny, sorok = self.ny, []
        alap = next(s for r in SZ.szamit(self._korny(HAMART)).nyelvek for s in r.teologiai if s.cimek and s.twot)
        cim = alap.cimek[0]

        class Iro:
            def sor(self, szoveg, *a):
                sorok.append(_sz(szoveg))

            def ures(self):
                pass

        for cimek in ((), (cim,), (cim, cim)):
            sorok.clear()
            resz = SimpleNamespace(nyelv=szocikkek.Nyelv.HEBER, tw_licenc=ny.s('jel.nincs'),
                                   teologiai=(SimpleNamespace(szo=alap.szo, cimek=cimek, twot=alap.twot),))
            szocikkek._teologiai(Iro(), ny, '4.3', resz, None)
            mondat = sorok[-1]
            self.assertEqual(('kapcsolódó szócikk: ' in mondat, 'kapcsolódó szócikkek: ' in mondat),
                             (len(cimek) == 1, len(cimek) == 2), mondat)
            if len(cimek) == 1:
                cimszoveg, twot = _sz(szocikkek._tw_cim(ny, cim)), _sz(ny.s('s4.p3.twot', szamok=alap.twot))
                self.assertIn('kapcsolódó szócikk: %s · %s · [szó-lap](/szo/' % (cimszoveg, twot), mondat)

    def test_19_a_szakasz_ket_cimkeje(self):
        g = gerinc_be.gerinc(self.b)
        self.assertEqual(g.cimke('BDB', 'H0423', ('BDB472', '-/3/-')).ertek, 'átok (Istentől vagy emberektől)')
        self.assertEqual(g.cimke('BDB', 'H6975', ('BDB7382', '-/1/-')).ertek, 'tövisbokor')


if __name__ == '__main__':
    unittest.main()
