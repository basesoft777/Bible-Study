"""F278, A csoport (a szövegváltozás nélküli három javítás): HF42 (az 5. szakasz párral bíró verseinek száma a görögből
hiányzó verssel együtt), HF47 (a 9. szakasz LXX-oszlopa az LXX-sor összes lemmájának tövét nézi), HF16 (b) (a
tartomány-sor UBS-cellája egyértelmű, ha egy UBS-jelentése van).

Futtatás: python eszkozok/lapgen/tesztek/futtat.py f278_a
"""
import dataclasses
import sys
import unittest

import kozos  # noqa: F401  (az útvonalat állítja be)
from lapgen import bemenet, konfig
from lapgen.bemenet import hatastortenet as ht_be
from lapgen.bemenet import szavak as szavak_be
from lapgen.megjelenites.md import lxx as MD
from lapgen.szamitas import hatastortenet as HS
from lapgen.szamitas import lxx as LX
from lapgen.szamitas import szocikkek as SZ
from lapgen.szoveg import Igehely, MotivumId, Strong, kiiras

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')


class _Korny:
    def __init__(self, b, azonosito):
        self.b, self.motivum = b, MotivumId(azonosito)


class A1_ParralBiroVersek(unittest.TestCase):
    """HF42: a „Ezek N ószövetségi versében” szám a párral bíró szó összes verse (egyező + szócsalád + eltérő + a
    görögből hiányzó, ha abban a versben a párral bíró szó áll)."""

    @classmethod
    def setUpClass(cls):
        cls.b = bemenet.Bemenet(kozos.GYOKER)
        cls.ny = bemenet.nyelv(cls.b)
        cls.modell = {az: SZ.forrasok(cls.b, MotivumId(az)).lxx_osszevetes()
                      for az in ('ISTENTISZT-001', 'HAMART-001', 'TEREMT-001')}

    def _szoveg(self, m):
        return kiiras(MD.hid_bekezdes(self.ny, m)).szoveg

    def test_ismert_rossz_kezi_eset_16(self):
        m = self.modell['ISTENTISZT-001']
        sz = dataclasses.replace(m.szamlalo, egyezo=13, szocsalad=2, eltero=0, minusz=1)
        self.assertIn('E szó 16 ószövetségi versében', self._szoveg(dataclasses.replace(m, szamlalo=sz, par_minusz=1)))
        # a par_minusz nélkül (a régi viselkedés) 15
        self.assertIn('E szó 15 ószövetségi versében', self._szoveg(dataclasses.replace(m, szamlalo=sz, par_minusz=0)))

    def test_valodi_istentiszt_16(self):
        m = self.modell['ISTENTISZT-001']
        self.assertEqual(m.par_minusz, 1)
        sz = m.szamlalo
        self.assertEqual(sz.egyezo + sz.szocsalad + sz.eltero + sz.minusz, 16)
        self.assertIn('E szó 16 ószövetségi versében', self._szoveg(m))

    def test_ismert_jo_hamart_es_teremt_valtozatlan(self):
        # F241 D19 (K37): az 5Móz 28:18 kikerült, így a HAMART-001 14 → 13 vers.
        # DT-F280b (F280.19, 1.5): egy szónál „E szó”, több szónál „E szavak” az „Ezek” helyett
        for az, n, e in (('HAMART-001', 13, 'E szavak'), ('TEREMT-001', 35, 'E szó')):
            m = self.modell[az]
            self.assertEqual(m.par_minusz, 0, az)
            self.assertIn('%s %d ószövetségi versében' % (e, n), self._szoveg(m), az)

    def test_a_hid_foka_a_regi_szamon(self):
        m = self.modell['ISTENTISZT-001']
        self.assertEqual(m.fok, LX.hid_fok(m.szamlalo))


class A2_TobbLemmasLxxSor(unittest.TestCase):
    """HF47: a B38 1Kir 18:24 LXX-sora `βοάω · ἐπικαλέω`: az első lemma nem a család, a második igen; a vers bekerül
    a 9. szakasz LXX-oszlopába, a βοάω nem kerül a lemmák közé."""

    @classmethod
    def setUpClass(cls):
        cls.b = bemenet.Bemenet(kozos.GYOKER)
        cls.motivum = MotivumId('ISTENTISZT-001')

    def test_a_sor_csaladja_a_masodik_lemmat_is_tartalmazza(self):
        cs_tovek = szavak_be.gorog_alak_tovek('ἐπικαλέω')
        sorok = [r for r in ht_be.okori_sorok(self.b, self.motivum)
                 if r.igehely == Igehely('1Kir 18:24') and r.forras == konfig.FORRAS_LXX and r.van_lemma]
        self.assertTrue(sorok)
        r = sorok[0]
        lemmak = [x.ertek for x in r.lemmak]
        self.assertEqual(len(lemmak), 2)
        self.assertFalse(szavak_be.gorog_alak_tovek(lemmak[0]) & cs_tovek)   # az első lemma (βοάω) nem a család
        self.assertTrue(szavak_be.gorog_alak_tovek(lemmak[1]) & cs_tovek)    # a második (ἐπικαλέω) igen
        self.assertTrue(r.csalad & cs_tovek)

    def test_valodi_istentiszt_oszlopa_15_vers(self):
        h = HS.szamit(_Korny(self.b, 'ISTENTISZT-001'))
        kodok = [v.kod for s in h.usz.sorok for v in s.elo_versek]
        self.assertEqual(len(kodok), 15)
        self.assertIn('1Kir 18:24', kodok)
        lemmak = [kiiras(x).szoveg for s in h.usz.sorok for x in s.elo_lemmak]
        self.assertNotIn('βοάω', lemmak)

    def test_a_masik_ket_motivum_valtozatlan(self):
        for az, db in (('HAMART-001', (5, 4)), ('TEREMT-001', (3,))):
            h = HS.szamit(_Korny(self.b, az))
            self.assertEqual(tuple(len(s.elo_versek) for s in h.usz.sorok), db, az)


class A3_TartomanySorEgyertelmu(unittest.TestCase):
    """HF16 (b): a tartomány-sor UBS-cellája egyértelmű, ha egy UBS-jelentése van."""

    @classmethod
    def setUpClass(cls):
        cls.b = bemenet.Bemenet(kozos.GYOKER)
        cls.cellak = {az: SZ.forrasok(cls.b, MotivumId(az)).ubs_cellak() for az in ('HAMART-001', 'TEREMT-001')}

    def _nem_egyertelmu(self, az, hely, strong):
        talalat = [g.nem_egyertelmu for sor, cella in self.cellak[az] if sor.igehely.kod == hely
                   for t in cella.tokenek if t.strong.kod == strong for g in t.glosszak]
        self.assertTrue(talalat, (hely, strong))
        return talalat

    def test_a_harom_tartomany_sor_egyertelmu(self):
        for az, hely, strong in (('HAMART-001', 'Zsid 6:7-8', 'G2671'), ('HAMART-001', 'Gal 3:13-14', 'G1944'),
                                 ('TEREMT-001', 'Jel 9:1-2', 'G0012')):
            self.assertEqual(self._nem_egyertelmu(az, hely, strong), [False], (hely, strong))

    def test_dntg_fuggveny_kozvetlenul(self):
        from lapgen.szamitas import elofordulas as EF
        f = EF._UbsForrasok(self.b)
        hely = Igehely('Zsid 6:7-8')
        usz_versek = EF.ubs.usz_versek(hely, f.konyvek)
        self.assertGreater(len(usz_versek), 1)
        cella = EF._ubs_dntg(hely, (Strong('G2671'),), usz_versek, f)
        self.assertEqual([g.nem_egyertelmu for t in cella.tokenek for g in t.glosszak], [False])

    def test_tobbjelentesu_sor_valtozatlanul_nem_egyertelmu(self):
        # HAMART-001, G1311: egy helyen több UBS-jelentés (a javítás előtt és után is)
        cellak = [(sor, t) for sor, cella in self.cellak['HAMART-001'] for t in cella.tokenek
                  if t.strong.kod == 'G1311' and len(t.glosszak) > 1]
        if not cellak:
            cellak = [(sor, t) for sor, cella in self.cellak['HAMART-001'] for t in cella.tokenek
                      if t.strong.kod == 'G1311' and any(g.nem_egyertelmu for g in t.glosszak)]
        self.assertTrue(cellak)
        self.assertTrue(any(g.nem_egyertelmu for _s, t in cellak for g in t.glosszak))


if __name__ == '__main__':
    unittest.main()
