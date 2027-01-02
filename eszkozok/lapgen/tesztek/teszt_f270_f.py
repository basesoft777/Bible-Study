"""F270.F (F241-K10, HF29): a szó helyei a forrásszöveg (TAHOT) szerint, egy szabállyal (`_Forrasok.szo_versei`).

A kártya „A motívum helyein” listája és a 4.6 szavankénti számlálója ugyanazt a versösszeget használja; a 4.9 és az
áttekintő tábla a motívum sorait számolja (sort, nem verset), ezért a HAMART lapon a héber szavaknál kevesebbet mutat.

Futtatás: python eszkozok/lapgen/tesztek/futtat.py f270_f
"""
import sys
import unittest
from types import SimpleNamespace
from unittest import mock

import kozos  # noqa: F401  (az útvonalat állítja be)
from lapgen import bemenet, fo
from lapgen.megjelenites.md import szocikkek as MD
from lapgen.megjelenites.md.iro import Lapiro
from lapgen.szamitas import lxx as LX
from lapgen.szamitas import szocikkek as SZ
from lapgen.szoveg import Igehely, MotivumId, Strong

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')


def _forrasok(sorok, token_szam):
    f = object.__new__(SZ._Forrasok)
    f.b = bemenet.Bemenet(kozos.GYOKER)
    f.sorok = sorok
    f.kiejtes = SimpleNamespace(token_szam=lambda vers, strong: token_szam(vers.kod, strong.kod))
    return f


def _sor(hely, *strongok):
    return SimpleNamespace(igehely=Igehely(hely), strongok=tuple(Strong(s) for s in strongok))


def _kodok(f, strong):
    return [v.kod for v in f.szo_versei(Strong(strong))]


def _versenkent_sorai(b, nyelv, v):
    """A 4.9 pont kiírt sorai; a 2. szakasz száma és címe a valódi sablonból."""
    ny, iro = bemenet.nyelv(b), Lapiro()
    keret = SimpleNamespace(ny=ny, rend=SimpleNamespace(sorszam=lambda _a: 2, cim_kulcs=lambda _a: 'cim.elofordulasok'))
    MD._versenkent(iro, ny, None, SimpleNamespace(nyelv=nyelv, versenkent=v), keret)
    return [s.szoveg for s in iro.kesz() if s.szoveg]


class A_Szabaly(unittest.TestCase):
    def test_masik_kulcsszo_sora_is_szamit_ha_a_szo_all_a_versben(self):
        f = _forrasok([_sor('1Móz 3:17', 'H0127'), _sor('1Móz 4:11', 'H0779')],
                      lambda v, s: 1 if (v, s) in (('1Móz 3:17', 'H0779'), ('1Móz 4:11', 'H0779')) else 0)
        self.assertEqual(_kodok(f, 'H0779'), ['1Móz 3:17', '1Móz 4:11'])

    def test_masik_kulcsszo_sora_nem_szamit_ha_a_szo_nem_all_benne(self):
        f = _forrasok([_sor('1Móz 3:17', 'H0127'), _sor('1Móz 4:11', 'H0779')],
                      lambda v, s: 1 if (v, s) == ('1Móz 4:11', 'H0779') else 0)
        self.assertEqual(_kodok(f, 'H0779'), ['1Móz 4:11'])

    def test_ismetles_nelkul_a_sorok_rendjeben(self):
        f = _forrasok([_sor('1Móz 4:11', 'H0779'), _sor('1Móz 4:11', 'H0127'), _sor('1Móz 3:17', 'H0127')], lambda v, s: 1)
        self.assertEqual(_kodok(f, 'H0779'), ['1Móz 4:11', '1Móz 3:17'])

    def test_gorog_szo_a_sajat_sora_minden_verse_es_a_masik_sor_ahol_all(self):
        """F241-KI23.26: a görög szó a másik szó sorában is számít, ha a versben áll; a saját sora minden verse marad."""
        f = _forrasok([_sor('Mt 24:37-38', 'G3957'), _sor('Mt 5:1', 'G0001'), _sor('Mt 5:2', 'G0001')],
                      lambda v, s: 1 if v == 'Mt 5:2' else 0)
        self.assertEqual(_kodok(f, 'G3957'), ['Mt 24:37', 'Mt 24:38', 'Mt 5:2'])


class B_ValodiAdat(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.b = bemenet.Bemenet(kozos.GYOKER)

    def test_arar_a_3_17_et_es_az_5_29_et_is_tartalmazza(self):
        f = SZ.forrasok(self.b, MotivumId('HAMART-001'))
        kodok = _kodok(f, 'H0779')
        self.assertIn('1Móz 3:17', kodok)
        self.assertIn('1Móz 5:29', kodok)
        self.assertNotIn('1Móz 4:10', kodok)
        self.assertEqual(len(kodok), 6)

    def test_a_katara_a_gal_3_13_ban_is_all(self):
        """F241-KI23.26: a κατάρα a TAGNT szerint a Gal 3:13-ban is áll (az ἐπικατάρατος sora): két hely; a többi görög szó marad."""
        f = SZ.forrasok(self.b, MotivumId('HAMART-001'))
        self.assertEqual({st.kod: f.szo_helyei(st) for st in SZ.motivum_szavai(f.sorok) if not st.heber},
                         {'G1311': 1, 'G1944': 1, 'G2671': 2, 'G5351': 1, 'G5356': 1})
        self.assertIn('Gal 3:13', _kodok(f, 'G2671'))
        v = SZ._versenkenti(f, SZ.Nyelv.GOROG, tuple(s for s in SZ.motivum_szavai(f.sorok) if not s.heber))
        s = next(s for s in v.szavak if s.szo.strong.kod == 'G2671')
        self.assertEqual((s.helyek, s.egy + s.tobb), (2, 2))     # mindkét helyhez van jelentés (UBS_DNTG): egy sem „nem rendel”

    def test_a_mas_kulcsszo_soraban_allo_heber_szo_jelentese(self):
        """F241-KI23.26: az אָרַר az 1Móz 3:17-ben és 5:29-ben más kulcsszó sorában áll; az UBS mindkettőhöz ad jelentést, ezért egyik
        héber szónál sem áll „a szótár nem rendel jelentést”. A 2. tábla cellája (a sor kulcsszaváé) változatlan."""
        f = SZ.forrasok(self.b, MotivumId('HAMART-001'))
        heber = tuple(s for s in SZ.motivum_szavai(f.sorok) if s.heber)
        v = SZ._versenkenti(f, SZ.Nyelv.HEBER, heber)
        self.assertEqual({s.szo.strong.kod: s.helyek - s.egy - s.tobb for s in v.szavak}, {s.kod: 0 for s in heber})
        arar = next(s for s in v.szavak if s.szo.strong.kod == 'H0779')
        self.assertEqual((arar.helyek, arar.egy, arar.tobb), (6, 6, 0))
        for sor, cella in f.ubs_cellak():
            if sor.igehely.kod in ('1Móz 3:17', '1Móz 5:29'):
                self.assertNotIn('H0779', [t.strong.kod for t in cella.tokenek])

    def test_a_bevezeto_mondata_a_mas_sorban_allo_szavakrol(self):
        """F241-KI23.26: a bevezető kimondja, hány szó–hely pár jelentése nem olvasható a 2. táblázatban, nyelvrészenként; 0-nál a
        mondat elmarad (ISTENTISZT-001)."""
        for motivum, vart in (('HAMART-001', {SZ.Nyelv.GOROG: 1, SZ.Nyelv.HEBER: 16}),
                              ('ISTENTISZT-001', {SZ.Nyelv.GOROG: 0, SZ.Nyelv.HEBER: 0})):
            f = SZ.forrasok(self.b, MotivumId(motivum))
            szavak = SZ.motivum_szavai(f.sorok)
            for nyelv, n in vart.items():
                v = SZ._versenkenti(f, nyelv, tuple(s for s in szavak if s.heber == (nyelv is SZ.Nyelv.HEBER)))
                self.assertEqual(v.mashol, n, (motivum, nyelv))
                with self.subTest(motivum=motivum, nyelv=nyelv):
                    sorok = _versenkent_sorai(self.b, nyelv, v)
                    mutato = next(s for s in sorok if s.startswith('A versenkénti jelentést a '))
                    vege = (' A többi szó jelentése (%d eset) ott nem olvasható, csak az alábbi számokban szerepel.' % n) if n else ''
                    self.assertEqual(mutato.endswith(vege or 'szótára szerinti jelentés” oszlopa mutatja'), bool(vege))
                    self.assertEqual(sum('ott nem olvasható' in s for s in sorok), int(bool(n)))

    def test_ahol_az_ubs_nem_ad_jelentest_a_mondat_marad(self):
        """A valódi hiány („nem rendel jelentést”) számít tovább: üres UBS-válasznál a hely nem kerül az egy jelentésűek közé."""
        f = SZ.forrasok(self.b, MotivumId('HAMART-001'))
        with mock.patch.object(SZ.elofordulas_sz, 'ubs_szo_tokenek', lambda b, sor, strong: ()):
            v = SZ._versenkenti(f, SZ.Nyelv.HEBER, (Strong('H0779'),))
        self.assertEqual((v.szavak[0].helyek, v.szavak[0].egy, v.szavak[0].tobb), (6, 4, 0))

    def test_teremt_szo_valtozatlan(self):
        f = SZ.forrasok(self.b, MotivumId('TEREMT-001'))
        self.assertEqual(len(f.szo_versei(Strong('H8415'))), 35)   # F241-K10 előtt is 35

    def test_a_ketszeri_ismetles_nincs(self):
        f = SZ.forrasok(self.b, MotivumId('HAMART-001'))
        for strong in ('H0127', 'H0779', 'H7451'):
            kodok = _kodok(f, strong)
            self.assertEqual(len(kodok), len(set(kodok)), strong)


class C_Fogyasztok(unittest.TestCase):
    """A HAMART lapon a négy fogyasztó: a kártya és a 4.6 a `szo_versei`-ből számol (egyeznek); a 4.9 és az
    áttekintő tábla a motívum sorait (egy sor = egy hely, tartománnyal is)."""

    @classmethod
    def setUpClass(cls):
        cls.b = bemenet.Bemenet(kozos.GYOKER)
        cls.m = SZ.szamit(fo.Kornyezet(cls.b, MotivumId('HAMART-001'), fo.Mod.MUNKA))
        cls.f = SZ.forrasok(cls.b, MotivumId('HAMART-001'))

    def test_kartya_es_4_6_egyezik_a_szo_versevel(self):
        szavankent, _versek = LX._szavankent(self.f)
        n46 = {s.strong.kod: s.szamlalo.osszes() for s in szavankent}
        kartyak = {k.strong.kod: k for ny in self.m.nyelvek for k in ny.kartyak}
        for strong, n in n46.items():
            k = kartyak[strong]
            vers = {h.kod for c in k.helyein for h in c.versek}
            vers.update(h.kod for lista in (k.nem_idezett, k.tartomanyban, k.pont_nelkul) for h in lista)
            self.assertEqual(len(vers), n, strong)
            self.assertEqual(n, len(self.f.szo_versei(Strong(strong))), strong)

    def test_4_9_es_attekintes_a_sorokat_szamolja_egymassal_egyezik(self):
        """F241 D19: a sor a K10-szabállyal számít (`_Forrasok.szo_soron`: a `strongok`-ban, vagy héber szónál a sor
        versében a TAHOT szerint álló szó is; F286 H:964–972); a 4.9 és az áttekintő tábla továbbra is sort számol, és
        egyezik."""
        n49 = {s.szo.strong.kod: s.helyek for ny in self.m.nyelvek for s in ny.versenkent.szavak}
        for sor in self.m.attekintes:
            kod = sor.szo.strong.kod
            self.assertEqual(sor.helyek, n49[kod], kod)
            self.assertEqual(sor.helyek, sum(1 for s in self.f.sorok if self.f.szo_soron(s, sor.szo.strong)), kod)


if __name__ == '__main__':
    unittest.main()
