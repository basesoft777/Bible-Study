"""F270, D csoport (a 4.8 szóeredet): HF40 a BDB-gyök a B18 szócikkfejből, ha az OSHL nem ad gyököt; HF41 az „írás nélkül”
megjegyzés nem áll, ha a B24 gyorsítótárában van írott alak ugyanarra a (Strong, nyelv) párra.

Futtatás: python eszkozok/lapgen/tesztek/futtat.py f270_d
"""
import sys
import unittest

import kozos  # noqa: F401  (az útvonalat állítja be)
from lapgen import bemenet
from lapgen.bemenet import nyelvi_hatter as nh_be
from lapgen.bemenet import szo_eredet as be
from lapgen.bemenet.szo_eredet import Forras
from lapgen.szamitas import nyelvi_hatter as nh_sz
from lapgen.szoveg import MotivumId, Strong

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')


def _gyok_allitas(b, kod):
    """A gyök-hely állítása: az OSHL gyöke (a saját nevén, F241-KI16.6) vagy a BDB szócikkfejéé."""
    return [a for a in be.b79_szo_eredet(b, Strong(kod)).allitasok
            if a.forras in (Forras.BDB_GYOK, Forras.OSHL_GYOK)][0]


class HF40_BdbGyok(unittest.TestCase):
    """Ha az OSHL nem ad gyököt, a B18 szócikkfej gyök-része állít (vagy a BDB maga mondja: ismeretlen/kétséges)."""

    @classmethod
    def setUpClass(cls):
        cls.b = bemenet.Bemenet(kozos.GYOKER)

    def test_ismeretlen_gyok_allitas_nem_hallgatas(self):   # ISTENTISZT H8034 שֵׁם: a rossz eset
        a = _gyok_allitas(self.b, 'H8034')
        self.assertIsNone(a.hallgatas)
        self.assertEqual(a.tartalom.ertek, 'ismeretlen')
        self.assertEqual(a.tartalom.forras, 'B18')
        self.assertIs(a.forras, Forras.BDB_GYOK)
        self.assertEqual(a.kulcsok, frozenset())   # az „ismeretlen” nem kerül összevetésbe

    def test_ketseges_gyok_is_allitas(self):
        a = _gyok_allitas(self.b, 'H0846')
        self.assertEqual((a.tartalom.ertek, a.hallgatas), ('kétséges', None))

    def test_heber_gyok_a_fejbol_kulccsal(self):
        a = _gyok_allitas(self.b, 'H0600')   # אנף: az OSHL nem ad gyököt, a B18 fej adja
        self.assertIsNone(a.hallgatas)
        self.assertEqual(a.kulcsok, frozenset([be.norm_heber('אנף')]))
        self.assertEqual(a.tartalom.forras, 'B18')

    def test_megjelenitesi_alaku_shin_is_heber(self):   # H7625: a gyök „שׁבט” a שׁ egy kódponton (U+FB2A) kezdődik
        a = _gyok_allitas(self.b, 'H7625')
        self.assertIsNone(a.hallgatas)
        self.assertEqual(a.kulcsok, frozenset([be.norm_heber('שבט')]))

    def test_oshl_gyokos_szo_valtozatlan(self):   # a jó eset: H0127 אדמה, az OSHL gyöke áll
        a = _gyok_allitas(self.b, 'H0127')
        self.assertIsNone(a.hallgatas)
        self.assertEqual(a.tartalom.forras, 'B30')
        self.assertIs(a.forras, Forras.OSHL_GYOK)   # a saját nevén, nem a BDB-én (F241-KI16.6 OSHL-BDB)
        self.assertTrue(a.kulcsok)

    def test_rossz_kivagas_marad_hallgatas(self):   # H0795: a fej_alap_gyok kivágása „-ből”, nem gyök
        a = _gyok_allitas(self.b, 'H0795')
        self.assertIsNone(a.tartalom)
        self.assertIs(a.hallgatas, be.Hallgatas.NINCS)


class HF41_IrasNelkul(unittest.TestCase):
    """Az „A BDB az alakot írás nélkül adja” megjegyzés csak akkor áll, ha a B24-ben sincs írott alak."""

    @classmethod
    def setUpClass(cls):
        cls.b = bemenet.Bemenet(kozos.GYOKER)
        cls.sorok = {}
        for motivum in ('ISTENTISZT-001', 'HAMART-001'):
            for r in nh_be.b38_visszhang(cls.b, MotivumId(motivum)).rokon:
                cls.sorok[(r.strong.kod, r.nyelv_kulcs)] = r

    def _megj(self, kulcs):
        nyelv = nh_sz._nyelv_sorok((self.sorok[kulcs],))
        self.assertEqual(len(nyelv), 1)
        return nyelv[0].megjegyzesek

    @staticmethod
    def _masolat(r, **felul):
        """A valódi sor másolata, a megadott mezők átírásával (a szintetikus eset a valódi sorból indul)."""
        mezok = {nev: getattr(r, nev) for nev in nh_be.RokonSor.__slots__}
        mezok.update(felul)
        return nh_be.RokonSor(**mezok)

    def test_a_negy_ellentmondo_sor_nem_kap_iras_nelkult(self):
        """Az F274 óta a valódi B38 öt, korábban alak nélküli bdb sorának írott alakja van (H7121 arab, H2554 arab,
        H6087 etióp és arab): a valódi sorok nem kapnak „írás nélkül” megjegyzést. A szabály eredeti esete (alak nélküli
        B38-sor, de a B24-ben írott alak áll) a valódi sorból másolt, alak nélkülire állított sorral mérődik."""
        for kulcs in (('H7121', 'arab'), ('H2554', 'arab'), ('H6087', 'etióp'), ('H6087', 'arab')):
            r = self.sorok[kulcs]
            self.assertNotEqual(r.alakok, (), kulcs)   # F274: a B38 sora most írott alakot hordoz
            self.assertNotIn(nh_sz.Megjegyzes.IRAS_NELKUL, self._megj(kulcs), kulcs)
            alaktalan = self._masolat(r, alakok=(), b24_irott=True, romlott=False, bizonytalan=False)
            self.assertEqual(nh_sz._nyelv_sorok((alaktalan,))[0].megjegyzesek, (), kulcs)

    def test_valoban_iras_nelkuli_sor_megtartja_a_megjegyzest(self):
        # az F274 óta a valódi B38-ban nincs ilyen megjelenő sor (az öt volt az összes): a jó esetet a valódi sorból
        # másolt, alak nélkülire állított és B24-írás nélküli sor adja, a többi mező változatlan
        r = self.sorok[('H7121', 'arab')]
        masolat = self._masolat(r, alakok=(), b24_irott=False, romlott=False)
        self.assertEqual(nh_sz._nyelv_sorok((masolat,))[0].megjegyzesek, (nh_sz.Megjegyzes.IRAS_NELKUL,))

    def test_romlott_sor_marad_romlott(self):
        # az F274 óta a valódi B38-ban az arámi sor írott alakot kap (a „romlott” jelzés a megjegyzésben megmarad,
        # de a sor alakkal áll, ezért nincs ROMLOTT megjegyzés), és nincs más alak nélküli, romlott sor: a szabályt
        # a valódi arámi sorból másolt, alak nélkülire állított sor méri
        r = self.sorok[('H7121', 'arámi')]
        self.assertTrue(r.romlott)
        self.assertNotEqual(r.alakok, ())
        self.assertEqual(self._megj(('H7121', 'arámi')), ())
        masolat = self._masolat(r, alakok=(), b24_irott=False)
        self.assertEqual(nh_sz._nyelv_sorok((masolat,))[0].megjegyzesek, (nh_sz.Megjegyzes.ROMLOTT,))

    def test_irott_alakok(self):
        irott = nh_be.irott_alakok(self.b)
        self.assertEqual(irott[('H7121', 'arab')], {1, 2})
        self.assertEqual(irott[('H6087', 'arab')], {1, 2})   # BDB07514 és BDB07521 (עָצַב²)
        self.assertNotIn(('H0003', 'arab'), irott)

    def test_szocikk_szuro_a_b38_sorszamaval(self):
        strong = Strong('H6087')
        csak_masodik = {('H6087', 'arab'): {2}}
        self.assertFalse(nh_be._b24_ben_irott(csak_masodik, strong, 'arab', 'I. szócikk; kétséges'))   # más szócikk alakja
        self.assertTrue(nh_be._b24_ben_irott(csak_masodik, strong, 'arab', 'II. szócikk'))
        self.assertTrue(nh_be._b24_ben_irott(csak_masodik, strong, 'arab', ''))   # a B38 nem nevez szócikket
        self.assertFalse(nh_be._b24_ben_irott({}, strong, 'arab', ''))


if __name__ == '__main__':
    unittest.main()
