"""Az „5. LXX-fordítói döntések” szakasz és a 4.6 (LXX-híd) modellje (S4): a versenkénti ítélet a valós adaton.

A HAMART-001 mai lapjának 5. szakasza 48 vers; az ítéletek és az összesítés a régi `lxx_osszevetes` +
`_lxx_ujraminosit` eredményével egyeznek (egyező 7, szócsalád 6, eltérő 1, nincs újszövetségi pár 20, a megfelelő
nincs megállapítva 13, versszámozás miatt nem párosítva 1). A DT-F241dnm (#11) óta az 1Móz 4:10 a versben álló adámá
társítását kapja (nincs újszövetségi pár: 21), és három vers külön eset, mert a motívum héber szava nem áll benne (9 + 3).
"""
import re
import sys
import unittest
from unittest import mock

import kozos
from lapgen import bemenet
from lapgen.bemenet import lxx as lxx_be
from lapgen.szamitas import lxx as LX
from lapgen.szamitas import szocikkek as SZ
from lapgen.szoveg import MotivumId, Strong, kiiras

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

_MODELL = {}


def modell(azonosito):
    if azonosito not in _MODELL:
        b = bemenet.Bemenet(kozos.GYOKER)
        _MODELL[azonosito] = LX.osszevetes(SZ._Forrasok(b, MotivumId(azonosito)))
    return _MODELL[azonosito]


def _sor(m, vers):
    return next(s for s in m.sorok if s.vers.kod == vers)


class Osszevetes(unittest.TestCase):
    def test_az_osszesites_a_regi_lappal_egyezik(self):
        m = modell('HAMART-001')
        self.assertEqual(len(m.sorok), 48)
        self.assertEqual(m.szamlalo, LX.Szamlalo(egyezo=7, szocsalad=6, eltero=1, nincs_par=21, minusz=0,
                                                 fuggoben=9, szamozas=1, nincs_szo=3))
        self.assertEqual([s.kod for s in m.par_szavak], ['H0779', 'H7843'])

    def test_szavankent_a_szo_sajat_versein(self):
        """F270: a 4.6 szavankénti számlálója a szó saját versein áll (a tartomány szó nélküli verse nem számít), a
        szavankénti száma a szó versszáma, és legfeljebb az összesítés."""
        m = modell('HAMART-001')
        szo_versek = dict(m.szo_versek)
        for sz in m.szavankent:
            self.assertEqual(sz.szamlalo.osszes(), len(szo_versek[sz.strong]), sz.strong.kod)
            self.assertLessEqual(sz.szamlalo.osszes(), m.szamlalo.osszes())

    def test_jellemzo_sorok(self):
        m = modell('HAMART-001')
        # a 4.11 társítása: szócsalád (καταράομαι ↔ ἐπικατάρατος), „(társítás)” jellel
        s = _sor(m, '1Móz 5:29')
        self.assertEqual((s.itelet, s.gorog.fajta), (LX.Itelet.SZOCSALAD, LX.GorogFajta.TARSITAS))
        # hídszó: a sáchat a versben (a chámász sora helyett), a fordítói döntés helyett a társítás
        s = _sor(m, '1Móz 6:13')
        self.assertTrue(lxx_be.ekezet_nelkul(kiiras(s.heber.alak).szoveg).startswith('משחית'))
        # a versszámozás eltérése: nincs LXX-igehely
        s = _sor(m, 'Jer 51:46')
        self.assertEqual((s.itelet, s.lxx), (LX.Itelet.SZAMOZAS, None))
        # az eltérő LXX-számozás jelölt
        self.assertEqual(_sor(m, 'Zsolt 14:1').lxx, LX.LxxHely(13, 1, True))
        # a kiejtés-pótlás a szakaszban először álló alakon
        self.assertIsNotNone(_sor(m, '1Móz 3:14').gorog.alak_kiejtes)
        self.assertIsNone(_sor(m, '1Móz 3:17').gorog.alak_kiejtes)

    def test_lxx_minusz_az_istentisztelet_lapon(self):
        m = modell('ISTENTISZT-001')
        s = _sor(m, 'Zsolt 116:17')
        self.assertEqual((s.itelet, s.gorog.fajta), (LX.Itelet.MINUSZ, LX.GorogFajta.MINUSZ))
        self.assertEqual(s.lxx, LX.LxxHely(115, 8, True))

    def test_a_formula_tokenje_all_nem_a_vers_utolso_alakja(self):
        """F241-KI16.6 LXX-TOKEN (I23): a Jóel 2:32 két קָרָא-alakjából a formuláé (יִקְרָא בְּשֵׁם), nem a vers végi
        קֹרֵא; a két formulás versben (1Móz 4:26, 1Kir 18:24) a választás a régi marad (a motívumszó, egyenlő
        távolságnál az utolsó: לִקְרֹא, אֶקְרָא)."""
        m = modell('ISTENTISZT-001')

        def alak(vers):
            return lxx_be.ekezet_nelkul(re.sub('[\u0591-\u05c7]', '', kiiras(_sor(m, vers).heber.alak).szoveg))
        self.assertEqual(alak('Jóel 2:32'), 'יקרא')
        self.assertEqual(alak('1Móz 4:26'), 'לקרא')
        self.assertEqual(alak('1Kir 18:24'), 'אקרא')

    def test_ekezet_nelkuli_kulcs(self):
        self.assertEqual(lxx_be.ekezet_nelkul('Ἐπικατάρατος'), 'επικαταρατος')
        self.assertEqual(lxx_be.lxx_vers('Psalms (LXX) 13:1'), (13, 1))
        self.assertIsNone(lxx_be.lxx_vers('Psalms'))


class Egyforras(unittest.TestCase):
    """A19 (K72): ugyanarra a (vers, héber szó) párra az 5. szakasz és a fordítástábla nem adhat eltérő görög
    megfelelőt. Rontásos próba a modell-kapun: minden társított sor görög szövege egyenként idegen szóra cserélve."""

    def test_minden_tarsitott_sor_rontasara_jelez(self):
        kapu = LX._kapu_egyforras
        for azonosito, paros_db in (('HAMART-001', 21), ('ISTENTISZT-001', 15)):
            with mock.patch.object(LX, '_kapu_egyforras', wraps=kapu) as figyelt:
                b = bemenet.Bemenet(kozos.GYOKER)
                LX.osszevetes(SZ._Forrasok(b, MotivumId(azonosito)))
            szamito, m, nyers, motivum = figyelt.call_args.args
            paros = [i for i, s in enumerate(m.sorok) if s.heber is not None and any(
                v == s.vers.kod and szamito.heber_szo(s.vers, Strong(st)) == s.heber for v, st in szamito.tarsitas)]
            self.assertEqual(len(paros), paros_db, azonosito)
            kapu(szamito, m, nyers, motivum)   # rontás nélkül tiszta
            for i in paros:
                rossz = list(nyers)
                rossz[i] = ('ἄκανθα',)
                with self.subTest(azonosito=azonosito, vers=m.sorok[i].vers.kod), self.assertRaises(LX.KapuHiba):
                    kapu(szamito, m, rossz, motivum)


class ALapon(unittest.TestCase):
    """Az 5. szakasz és a 4.6 a kész lapon (a HAMART-001 sorait a regresszió méri bájtra; itt az ISTENTISZT-001)."""

    def test_az_istentisztelet_lap_otodik_szakasza(self):
        from lapgen import fo, konfig
        sorok = [s.szoveg for s in kozos.lap_keszit('ISTENTISZT-001').nezetek[
            konfig.NEZET_TUDOMANYOS]]
        # s5.lxx.elter, s5.gorog.minusz, s5.itelet.minusz, s5.osszesites (a mai sablontábla)
        # a Septuaginta-igehely oszlopfeje mondja a számozást (Új 4, F241.Z16); a nullás tagok elmaradnak (O89)
        self.assertIn('| Zsolt 116:17 | Zsolt 115:8 | אֶקְרָֽא (ekrá) | nincs megfelelő szó a görög '
                      'fordításban | nincs megfelelő szó a görög fordításban |', sorok)
        # N196 (b), szerkesztői döntés (2026-11-23): az 1Kir 18:24 a több lemmás társítás részenkénti szűrésével egyező
        self.assertIn('*Összesen: 13 egyező, 2 azonos szócsaládba tartozó és 1 görög megfelelő nélküli eset.*', sorok)
        # egy hely (Z13 O71): héber LXX-híd mellett a görög 4.6 elmarad; a pont száma a lapon folytonos (O70)
        self.assertEqual(sum(1 for s in sorok if re.match(r'#### 4\.[GH]\d+\. LXX-híd$', s)), 1)


class Gk04(unittest.TestCase):
    """GK-04, az `lxx_egyezes` része (a teszt_vaz.py-ból): a kapu a modellen fut, mindkét mintalapon. A `hely_egyseg`
    része a teszt_vaz.py-ban maradt (N-tétel); a melléklet-kapu és a teljesség-mérés frissességi kapuja kész
    (`teszt_dontes.py`)."""

    def test_a_ket_mintalap_atmegy_a_kapukon(self):
        """A kapuk a lap készítésekor futnak; mindkét mintalap elkészül (a szópáros ISTENTISZT-001 is)."""
        from lapgen import fo, konfig
        for azonosito in kozos.MINTALAPOK:
            self.assertIn(konfig.NEZET_TUDOMANYOS, kozos.lap_keszit(azonosito).nezetek)

    def test_lxx_egyezes_kapu(self):
        from lapgen.szamitas.szotari_tipusok import Szo
        from lapgen.szoveg import Strong
        sz = LX.Szamlalo(egyezo=4, szocsalad=2, eltero=1, nincs_par=3, minusz=0, fuggoben=0, szamozas=0)   # 10 vers
        s1, s2 = Strong('H0001'), Strong('H0002')
        def m(strong, n):
            return LX.SzoMondat(Szo(strong, None, None), LX.Szamlalo(egyezo=0, szocsalad=0, eltero=0, nincs_par=n,
                                                                     minusz=0, fuggoben=0, szamozas=0), False)
        motivum = MotivumId('X-001')
        LX.egyezes_kapu((m(s1, 6), m(s2, 4)), sz, {s1: 6, s2: 4}, motivum)    # a szó saját versszáma
        LX.egyezes_kapu((m(s1, 10), m(s2, 10)), sz, {s1: 10, s2: 10}, motivum)   # szópár: mindkét szó a 10 versben
        with self.assertRaises(LX.KapuHiba):
            LX.egyezes_kapu((m(s1, 6), m(s2, 5)), sz, {s1: 6, s2: 4}, motivum)   # nem a szó versszáma
        with self.assertRaises(LX.KapuHiba):
            LX.egyezes_kapu((m(s1, 11),), sz, {s1: 11}, motivum)                 # több, mint az összesítés


def _sz(egyezo=0, szocsalad=0, eltero=0, nincs_par=0, fuggoben=0):
    return LX.Szamlalo(egyezo=egyezo, szocsalad=szocsalad, eltero=eltero, nincs_par=nincs_par, minusz=0,
                       fuggoben=fuggoben, szamozas=0)


class Kuszobok(unittest.TestCase):
    """A 6. ellenőrzés E5 tétele: a híd fokozata és a szavankénti következtetés a modellben, a küszöbök a konfigban."""

    def test_hid_fok_a_konfig_kuszobeivel(self):
        from lapgen import konfig
        self.assertIsNone(LX.hid_fok(_sz(nincs_par=5)))
        n = 100
        eros = round(konfig.LXX_HID_EROS * n)
        reszleges = round(konfig.LXX_HID_RESZLEGES * n)
        self.assertIs(LX.hid_fok(_sz(egyezo=eros, eltero=n - eros)), LX.HidFok.EROS)
        self.assertIs(LX.hid_fok(_sz(egyezo=eros - 1, eltero=n - eros + 1)), LX.HidFok.RESZLEGES)
        self.assertIs(LX.hid_fok(_sz(szocsalad=reszleges, eltero=n - reszleges)), LX.HidFok.RESZLEGES)
        self.assertIs(LX.hid_fok(_sz(szocsalad=reszleges - 1, eltero=n - reszleges + 1)), LX.HidFok.GYENGE)

    def test_a_fokozatok_kulonboznek(self):
        """A célzott újraellenőrzés U1 tétele: az enum tagjai nem egyenlők egymással (nincs dataclass-dekorátor)."""
        self.assertNotEqual(LX.HidFok.EROS, LX.HidFok.GYENGE)
        self.assertEqual(len({LX.HidFok.EROS, LX.HidFok.RESZLEGES, LX.HidFok.GYENGE}), 3)

    def test_a_hamart_lap_foka(self):
        self.assertIs(modell('HAMART-001').fok, LX.HidFok.EROS)   # 13/14 a párral bíró versekben


class Szavankent(unittest.TestCase):
    """A 4.6 szavankénti mondatai (Z13 O71; code-review, gazda 14): egy szónál elmaradnak, több szónál állnak, akkor is,
    ha legfeljebb egy szónak van újszövetségi párja (a pár nélküli szavak bontása nem eshet ki)."""

    def test_a_szavak_szama_dont_nem_a_parok(self):
        from lapgen.megjelenites.md import lxx as MD
        def m(van_par):
            return LX.SzoMondat(None, _sz(egyezo=1), van_par)
        self.assertFalse(MD.szavankent_all(()))
        self.assertFalse(MD.szavankent_all((m(True),)))
        self.assertTrue(MD.szavankent_all((m(True), m(False), m(False))))   # egy pár, két pár nélküli szó
        self.assertTrue(MD.szavankent_all((m(False), m(False))))
        self.assertTrue(MD.szavankent_all((m(True), m(True))))


class NincsGorog(unittest.TestCase):
    """DT1028 (3A): a görög szó nélküli motívum (TEREMT-002, HODIT-001) összevetése nem áll meg; minden eltérő vers a
    `nincs_par`-ba kerül, az 5. szakasz olvasói bekezdése a jóváhagyott `s5.hid.nincs_gorog` mondat (a régi
    `olvasoi_kovetkeztetes.lxx` görög szó nélküli ága, a következtetés nélkül)."""

    @classmethod
    def setUpClass(cls):
        cls.ny = bemenet.nyelv(bemenet.Bemenet(kozos.GYOKER))

    def _m(self, **db):
        sz = LX.Szamlalo(**dict(dict(egyezo=0, szocsalad=0, eltero=0, nincs_par=0, minusz=0, fuggoben=0, szamozas=0),
                                **db))
        return LX.Osszevetes((), sz, (), (), (), fok=LX.hid_fok(sz), nincs_gorog=True)

    def _s(self, **db):
        from lapgen.megjelenites.md import lxx as MD
        return kiiras(MD.hid_bekezdes(self.ny, self._m(**db))).szoveg

    def test_a_mondat_a_regi_reszekkel(self):
        self.assertEqual(self._s(nincs_par=5, minusz=2, fuggoben=1, szamozas=1),
                         'A motívumnak nincs görög szava, ezért az újszövetségi szóval való egyezés nem mérhető; a '
                         'Septuaginta a motívum 9 ószövetségi helyéből 5 helyen saját görög szóval adja vissza, 2 helyen '
                         'a görögből hiányzik, 2 helyen az azonosítás függőben.')

    def test_egyik_sem(self):
        self.assertEqual(self._s(), 'A motívumnak nincs görög szava, ezért az újszövetségi szóval való egyezés nem '
                                    'mérhető; a Septuaginta a motívum 0 ószövetségi helyéből egyiket sem adja vissza.')

    def test_egyezo_vers_gorog_szo_nelkul_nem_lehet(self):
        with self.assertRaises(ValueError):
            self._s(egyezo=1)


class HidTobbi(unittest.TestCase):
    """F241r (4): a függőben, a számozás miatt nem párosított és a görögből hiányzó vers mondata önálló, ponttal záródó
    mondat; a bekezdés szóközzel fűzi (a régi `s5.hid.tobbi` listába fűzte őket: „… nem állapítja meg. és 1 verset …
    nem párosít..”, HAMART-001)."""

    @classmethod
    def setUpClass(cls):
        cls.ny = bemenet.nyelv(bemenet.Bemenet(kozos.GYOKER))

    def _s(self, **db):
        from lapgen.megjelenites.md import lxx as MD
        sz = LX.Szamlalo(**dict(dict(egyezo=0, szocsalad=0, eltero=0, nincs_par=0, minusz=0, fuggoben=0, szamozas=0),
                                **db))
        return kiiras(MD.hid_bekezdes(self.ny, LX.Osszevetes((), sz, (), (), ()))).szoveg

    def test_a_hamart_szamaival(self):
        self.assertEqual(self._s(nincs_par=20, fuggoben=13, szamozas=1),
                         'A motívum ószövetségi helyei 34 versre terjednek. A motívum héber szavaihoz az újszövetségi '
                         'helyein nem társul azonos szó (20 vers). Ez a szócikk 13 vers görög megfelelőjét nem állapítja '
                         'meg. A versszámozás eltérése miatt 1 verset ez a szócikk nem párosít.')

    def test_mindharom(self):
        szoveg = self._s(fuggoben=2, szamozas=1, minusz=3)
        self.assertTrue(szoveg.endswith('Ez a szócikk 2 vers görög megfelelőjét nem állapítja meg. A versszámozás '
                                        'eltérése miatt 1 verset ez a szócikk nem párosít. A szónak 3 versben '
                                        'nincs görög megfelelője.'), szoveg)
        self.assertNotIn('..', szoveg)
        self.assertNotIn('. és', szoveg)


class TablaMagyarazat(unittest.TestCase):
    """F284, 4.3: versenként egy sor az alap; ha egy vers több sorban áll, a mondat ezt is kimondja."""

    @classmethod
    def setUpClass(cls):
        cls.ny = bemenet.nyelv(bemenet.Bemenet(kozos.GYOKER))

    def _s(self, *versek):
        from lapgen.megjelenites.md import lxx as MD
        return kiiras(MD.magyarazat(self.ny, [type('S', (), {'vers': v})() for v in versek])).szoveg

    def test_versenkent_egy_sor(self):
        alap = ('*A görög szavak a Septuaginta szövegéből származnak. Ha nem a motívum görög szava szerepel a versben, '
                'a fordítás szóválasztása látható.*')
        self.assertEqual(self._s('Gen 1:1', 'Gen 1:2'), alap)
        self.assertEqual(self._s(), alap)

    def test_egy_vers_tobb_sorban(self):
        self.assertEqual(self._s('Gen 1:1', 'Gen 1:1'),
                         '*A görög szavak a Septuaginta szövegéből származnak. Ha nem a motívum görög szava szerepel a '
                         'versben, a fordítás szóválasztása látható. Ha egy versben a motívum több szava áll, mindegyik '
                         'külön sorban szerepel.*')

    def test_a_lapon_versenkent_egy_sor_all(self):
        """A három próbalap táblájában ismétlődő vers nincs (a mérés a javítás alapja)."""
        for azonosito in ('TEREMT-001', 'HAMART-001', 'ISTENTISZT-001'):
            m = modell(azonosito)
            self.assertEqual(len({s.vers for s in m.sorok}), len(m.sorok), azonosito)


class NemaAgak(unittest.TestCase):
    """A 6. ellenőrzés E7 tétele: a régi lánctól eltérő néma ágak kimondott hibával állnak meg."""

    def test_hibas_alaku_dontesmezo(self):
        from lapgen.bemenet.jegyzek import BemenetHiba
        r = {'igehely': '1Móz 1:1'}
        lxx_be._alak_kapu(r, '', lxx_be._GOROG_STRONG_RX, 'gorog_strong')         # üres: a forrás nem adja
        lxx_be._alak_kapu(r, 'G1941', lxx_be._GOROG_STRONG_RX, 'gorog_strong')
        with self.assertRaises(BemenetHiba):
            lxx_be._alak_kapu(r, '1941', lxx_be._GOROG_STRONG_RX, 'gorog_strong')

    def test_ismeretlen_fajl_igehely_lxx_nelkul(self):
        from lapgen.bemenet.jegyzek import BemenetHiba
        fejlec = ('igehely_karoli', 'szoalak')
        self.assertEqual(lxx_be._vers_index([('LXX_OS/karoli_fejezet_dontes.tsv', fejlec, [])]), {})
        with self.assertRaises(BemenetHiba):
            lxx_be._vers_index([('LXX_OS/uj_tabla.tsv', fejlec, [])])


if __name__ == '__main__':
    unittest.main(verbosity=1)
