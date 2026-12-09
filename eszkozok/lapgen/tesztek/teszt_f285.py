"""F285 (B csomag): az adatállítás-kapu (F285.0, DT-F285b) és a csomag okcsoportjainak célzott tesztjei.

Az adatállítás-kapu a K29-kapu (`szamitas/kereszthiv._forras_kapu`) általánosítása: amit a lap egy új vagy változó
mondata egy adatról állít (szám, forrás, hivatkozott hely, címke → adatkészlet), azt a hivatkozott tábla igazolja,
különben a generálás bukik. A közös forma `szamitas/vizsgalat.adatallitas`; a hívók a csomag okcsoportjai.
"""
import sys
import unittest
from types import SimpleNamespace

import kozos  # noqa: F401  (a lapgen útvonala)
from lapgen import konfig
from lapgen.bemenet.jegyzek import BemenetHiba
from lapgen.bemenet import kartya as KARTYA
from lapgen.bemenet import kartya_lap as KL
from lapgen.ertekek import PontKetesseg
from lapgen.szamitas import kolofon as KOL
from lapgen.szamitas import szocikkek as SZC
from lapgen.szamitas import szotari_gerinc as SG
from lapgen.szamitas.vizsgalat import KapuHiba, adatallitas

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')


class Adatallitas(unittest.TestCase):
    def test_igazolt_allitas_atmegy(self):
        self.assertTrue(adatallitas(True, 'X', 'a táblában', 'a(z) %s', 'állítás'))

    def test_igazolatlan_allitas_bukik_a_tabla_nevevel(self):
        with self.assertRaises(KapuHiba) as h:
            adatallitas(False, '4.2', 'a BDB-szövegben', 'a pont: %s, a vers: %s', '1.a', '1Móz 1:2')
        self.assertIn('4.2', str(h.exception))
        self.assertIn('a pont: 1.a, a vers: 1Móz 1:2', str(h.exception))
        self.assertIn('a BDB-szövegben', str(h.exception))


def _resz(szoveg):
    return SimpleNamespace(ertek=szoveg)


class G7Cimke(unittest.TestCase):
    """G7 (mintaív 5.1, F241-K28 (1), DT-F285a): a licencadói címke a konfigból; hiány és ellentmondás megáll."""

    def test_minden_cimke_ertek_ismert_es_van_sablonsora(self):
        ertekek = {c.value for c in KOL.MegjelolesCimke}
        self.assertEqual(set(konfig.KOLOFON_MEGJELOLES_CIMKE.values()), ertekek)
        with open(kozos.GYOKER + '/adat/lapgen_sablonok.tsv', encoding='utf-8') as f:
            sablon = {s.split('\t')[0] for s in f}
        for e in ertekek:
            self.assertIn('kolofon.megjeloles.cimke.' + e, sablon)

    def test_minden_nem_sajat_mondatu_forras_minden_mondata_cimket_kap(self):
        with open(kozos.GYOKER + '/adat/licencek.tsv', encoding='utf-8') as f:
            sorok = [s.rstrip('\n').split('\t') for s in f if not s.startswith('#')]
        fej = sorok[0]
        mezo = {s[0]: s[fej.index('kotelezo_megjeloles')] for s in sorok[1:] if len(s) > 1}
        from lapgen.bemenet import alap as alap_be
        for kulcs, sablon in konfig.KOLOFON_MEGJELOLES:
            if sablon is not None:
                continue
            mondatok = [r for r in alap_be._MEGJELOLES_HATAR_RX.split(mezo[kulcs]) if r.strip()]
            for i in range(len(mondatok)):
                self.assertIn((kulcs, i), konfig.KOLOFON_MEGJELOLES_CIMKE, (kulcs, i, mondatok[i][:40]))

    def test_hianyzo_cimke_megall(self):
        with self.assertRaises(BemenetHiba):
            KOL._cimke_kapu('Nincs_ilyen_forras', 0, _resz('Valami.'), {})

    def test_egyezo_hordozok_atmennek(self):
        cimkek = {}
        a = KOL._cimke_kapu('TAHOT', 0, _resz('Data created by X'), cimkek)
        b = KOL._cimke_kapu('TBESH', 0, _resz('Data created by X'), cimkek)
        self.assertIs(a, KOL.MegjelolesCimke.STEPBIBLE)
        self.assertIs(b, a)

    def test_ellentmondo_hordozok_bukasa(self):
        """Ugyanazt a mondatot két forrás két licencadóval hordozná: a címke → adatkészlet állítás nem igaz."""
        cimkek = {}
        KOL._cimke_kapu('TAHOT', 0, _resz('Ugyanaz.'), cimkek)
        with self.assertRaises(KapuHiba):
            KOL._cimke_kapu('Macula_heber', 0, _resz('Ugyanaz.'), cimkek)


def _sor(utvonal, bizonyossag='biztos', bdb_id='B1'):
    return {'bdb_id': bdb_id, 'utvonal': utvonal, 'bizonyossag': bizonyossag}


class G11Ketesseg(unittest.TestCase):
    """G11 (mintaív 8.): ahol a BDB a verset csak az adott pont alatt idézi, a tanú eltérése nem teszi kétessé."""

    def test_egy_idezo_pont_a_tanu_ketesseget_elhagyja(self):
        r = _sor('-/3', 'ketes:jp_tanu_elter')
        self.assertIsNone(KARTYA.ketes_pont(r, [_sor('fej'), r]))
        self.assertEqual(KARTYA.bizonytalan_kodok(r, [r]), [])

    def test_ket_idezo_pont_a_tanu_ketesseget_megtartja(self):
        r = _sor('-/2', 'ketes:jp_tanu_elter')
        self.assertIs(KARTYA.ketes_pont(r, [_sor('-/1'), r]), PontKetesseg.TANU)

    def test_a_gepi_illesztes_ketessege_marad(self):
        r = _sor('-/5', 'ketes:jp_tavol')
        self.assertIs(KARTYA.ketes_pont(r, [r]), PontKetesseg.ILLESZTES)

    def test_sorok_nelkul_a_regi_szabaly(self):
        self.assertIs(KARTYA.ketes_pont(_sor('-/3', 'ketes:jp_tanu_sefaria')), PontKetesseg.TANU)

    def test_a_ket_helyen_allitas_kapuja(self):
        """Az `e2.jm.ketes.tanu` mondata két idéző pontot állít; háromnál a változat nincs a mintaívben: bukás."""
        ok = SimpleNamespace(ketes=PontKetesseg.TANU, idezo_pontok=2, karoli_vers='Zsolt 135:6')
        self.assertIs(SG._ketesseg([(None, ok)]), PontKetesseg.TANU)
        harom = SimpleNamespace(ketes=PontKetesseg.TANU, idezo_pontok=3, karoli_vers='Zsolt 135:6')
        with self.assertRaises(KapuHiba):
            SG._ketesseg([(None, harom)])


class G6Szulopont(unittest.TestCase):
    """G6 (mintaív 10., HF77, HF79): a hiányzó szülőpont külön meghatározás nélküli sorként áll a gyermek előtt."""

    def setUp(self):
        self.g = SimpleNamespace(jel=lambda szotar, strong, kk, prozai=False: kk[1])
        self.strong = SimpleNamespace(kod='H0000')

    def test_hianyzo_szulo_beszurva(self):
        utak = set()
        ki = KL._hianyzo_szulok(self.g, 'BDB', self.strong, ('B1', 'Qal/1/a'), utak, 0)
        self.assertEqual([(s.jel, s.behuzas, s.tartalom, s.felkover) for s in ki], [('Qal/1', 1, 'kulon', False)])
        self.assertEqual(KL._hianyzo_szulok(self.g, 'BDB', self.strong, ('B1', 'Qal/1/b'), utak, 0), [])

    def test_meglevo_szulo_nem_ismetlodik(self):
        utak = set()
        self.assertEqual(KL._hianyzo_szulok(self.g, 'BDB', self.strong, ('B1', '-/2/-'), utak, 1), [])
        self.assertEqual(KL._hianyzo_szulok(self.g, 'BDB', self.strong, ('B1', '-/2/a'), utak, 1), [])

    def test_szam_szulo_a_tagolatlan_toerzsnel(self):
        ki = KL._hianyzo_szulok(self.g, 'BDB', self.strong, ('B1', '-/2/a'), set(), 1)
        self.assertEqual([(s.jel, s.behuzas, s.jel_szam) for s in ki], [('-/2', 1, True)])


class Egyedi(unittest.TestCase):
    def test_9_5_a_teljes_arany_mind(self):
        self.assertIs(SZC.fok(1.0), SZC.Fok.MIND)
        self.assertIs(SZC.fok(0.95), SZC.Fok.SZINTE)


if __name__ == '__main__':
    unittest.main()
