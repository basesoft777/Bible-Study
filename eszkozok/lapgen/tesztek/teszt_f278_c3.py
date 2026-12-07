"""F278, C3 csoport (a 9. szakasz): HF44/45 (a tanútábla bevezetője a táblában ténylegesen szereplő hagyományokat
nevezi meg), HF46 (a tanúsorok és a tanúk száma, ha egy tanú több sorban áll), HF48 modellrésze (a görög szócsalád
versei, az ellenőrzött latin versek és a -ban/-ben rag segédje), K19 (a Targum- és Vulgata-cella nevezője az
ellenőrzött versek száma; az ellenőrizetlenek külön).

A HF48 mondata (`s9.usz.mit.reszben.szopar.hiany`, ragos számmal) és a K19 „két versben más szó” címkéje az F278.D-1
óta a lapra kerül (a betű szerinti teszt: `teszt_f278_d`); a Targum-cella várt értéke ezért a számos címkét mutatja (F278).

Futtatás: python eszkozok/lapgen/tesztek/futtat.py f278_c3
"""
import dataclasses
import sys
import unittest

import kozos
from lapgen import bemenet, fo
from lapgen.megjelenites.md import hatastortenet as MD
from lapgen.megjelenites.md.iro import Lapiro
from lapgen.szamitas import hatastortenet as HS
from lapgen.szamitas.hatastortenet import CellaFajta, Elteres, Hiany, OkoriCella
from lapgen.szamitas.vizsgalat import KapuHiba
from lapgen.szoveg import MotivumId, kiiras

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

_MODELL = {}


class _Korny:
    def __init__(self, azonosito):
        self.b, self.motivum, self.mod = bemenet.Bemenet(kozos.GYOKER), MotivumId(azonosito), fo.Mod.MUNKA


def modell(azonosito):
    if azonosito not in _MODELL:
        _MODELL[azonosito] = HS.szamit(_Korny(azonosito))
    return _MODELL[azonosito]


def ny():
    return bemenet.nyelv(bemenet.Bemenet(kozos.GYOKER))


def szoveg(lathato):
    return kiiras(lathato).szoveg


def sorok(fuggveny, arg):
    iro = Lapiro()
    fuggveny(iro, ny(), arg)
    return [''.join(s.szoveg[k:v] for k, v, f in s.tartomanyok) for s in iro.kesz()]


def tanu_bevezeto(tanuk):
    (b,) = [s for s in sorok(MD._tanuk, tanuk) if 'tanúi megmagyarázzák' in s or s.startswith('A vizsgált helyekhez')]
    return b


def cellak(azonosito):
    m = modell(azonosito)
    return [c for s in m.osz.sorok for c in s.cellak]


def cella_szoveg(c, rovid=False):   # az ISTENTISZT szópáros lap: teljes igehely; a HAMART-é rövid (rovid=True)
    return szoveg(MD._cella(ny(), c, rovid))


class C1_Rag(unittest.TestCase):
    """HF48: a szám -ban/-ben ragja a számnév utolsó tagja szerint."""

    def test_a_brief_mintai(self):
        for n, rag in ((1, 'ben'), (2, 'ben'), (3, 'ban'), (4, 'ben'), (5, 'ben'), (6, 'ban'), (7, 'ben'), (8, 'ban'),
                       (9, 'ben'), (10, 'ben'), (20, 'ban'), (30, 'ban'), (40, 'ben'), (50, 'ben'), (60, 'ban'),
                       (70, 'ben'), (80, 'ban'), (90, 'ben'), (100, 'ban'), (1000, 'ben'), (0, 'ban')):
            self.assertEqual(HS.szam_rag(n), rag, n)

    def test_osszetett_szamok(self):
        # a nem nulla utolsó helyiérték dönt: 12 tizenkét-ben, 13 tizenhárom-ban, 21 huszonegy-ben, 103 száztíz…
        for n, rag in ((12, 'ben'), (13, 'ban'), (21, 'ben'), (23, 'ban'), (110, 'ben'), (120, 'ban'), (103, 'ban'),
                       (200, 'ban'), (1100, 'ban'), (2000, 'ben'), (1001, 'ben')):
            self.assertEqual(HS.szam_rag(n), rag, n)

    def test_0_tol_1000_ig_egy_masik_modon_szamolva(self):
        egy = {1: 'ben', 2: 'ben', 3: 'ban', 4: 'ben', 5: 'ben', 6: 'ban', 7: 'ben', 8: 'ban', 9: 'ben'}
        tiz = {1: 'ben', 2: 'ban', 3: 'ban', 4: 'ben', 5: 'ben', 6: 'ban', 7: 'ben', 8: 'ban', 9: 'ben'}
        for n in range(1, 1001):
            s = str(n)
            levagva = s.rstrip('0')
            nullak = len(s) - len(levagva)
            d = int(levagva[-1])
            varhato = egy[d] if nullak == 0 else tiz[d] if nullak == 1 else 'ban' if nullak == 2 else 'ben'
            self.assertEqual(HS.szam_rag(n), varhato, n)

    def test_ertelmezesi_tartomanyon_kivul(self):
        for rossz in (-1, 10000, 1.5, '3', True):
            with self.assertRaises(ValueError):
                HS.szam_rag(rossz)


class C2_UszModell(unittest.TestCase):
    """HF48: a görög szócsalád versei, az ellenőrzött latin versek, a hiány (k) a három lapon."""

    def _sorok(self, az):
        return [(s.gorog_db, s.osz_db, s.osz_n, s.hianyzo_latin) for s in modell(az).usz.sorok]

    def test_istentiszt_15_13_12_k2(self):
        self.assertEqual(self._sorok('ISTENTISZT-001'), [(15, 13, 12, 2)])

    def test_hamart_es_teremt_k0(self):
        self.assertEqual(self._sorok('HAMART-001'), [(5, 5, 2, 0), (4, 4, 4, 0)])
        self.assertEqual(self._sorok('TEREMT-001'), [(3, 3, 3, 0)])

    def test_k_sosem_negativ(self):
        for az in ('ISTENTISZT-001', 'TEREMT-001', 'HAMART-001'):
            for s in modell(az).usz.sorok:
                self.assertGreaterEqual(s.hianyzo_latin, 0, az)

    def test_ket_soros_egyverses_vulgata_nem_ad_negativ_hianyt(self):
        """Két láncszavas versnél az `osz_db` versenként számol (halmaz), így a hiány nem lehet negatív; a három lap
        értékei változatlanok. Szintetikus: a modell sora két Vulgata-sor ugyanarra a versre -> a számolás 1 vers."""
        import inspect
        forras = inspect.getsource(HS)
        self.assertIn('osz_versek = frozenset(', forras)
        self.assertIn('osz_db=len(osz_versek)', forras)
        s = modell('ISTENTISZT-001').usz.sorok[0]
        szintetikus = dataclasses.replace(s, gorog_db=1, osz_db=len(frozenset([s.versek[0], s.versek[0]])))
        self.assertEqual(szintetikus.hianyzo_latin, 0)
        self.assertEqual(self._sorok('ISTENTISZT-001'), [(15, 13, 12, 2)])
        self.assertEqual(self._sorok('HAMART-001'), [(5, 5, 2, 0), (4, 4, 4, 0)])
        self.assertEqual(self._sorok('TEREMT-001'), [(3, 3, 3, 0)])


class C3_TanuBevezeto(unittest.TestCase):
    """HF44/45: a hagyományok a táblában szereplők, a konfig sorrendjében."""

    def test_valodi_istentiszt(self):
        self.assertIn('Az itt szereplő hagyományok: görög és latin. Helyenként', tanu_bevezeto(modell('ISTENTISZT-001').tanuk))

    def test_valodi_teremt(self):
        self.assertIn('Az itt szereplő hagyományok: görög, latin és rabbinikus. Helyenként',
                      tanu_bevezeto(modell('TEREMT-001').tanuk))

    def test_valodi_hamart(self):
        self.assertIn('Az itt szereplő hagyományok: görög, latin, szír és rabbinikus. Helyenként',
                      tanu_bevezeto(modell('HAMART-001').tanuk))

    def test_egy_hagyomany(self):
        t = modell('ISTENTISZT-001').tanuk
        latin = dataclasses.replace(t, sorok=tuple(s for s in t.sorok if s.hagyomany.ertek == 'latin'))
        self.assertTrue(latin.sorok)
        b = tanu_bevezeto(latin)
        self.assertIn('Az itt szereplő hagyomány: latin. Helyenként', b)
        self.assertNotIn('hagyományok:', b)

    def test_nulla_tanu_csak_a_nincs_mondat(self):
        ures = dataclasses.replace(modell('ISTENTISZT-001').tanuk, sorok=())
        self.assertEqual(tanu_bevezeto(ures), 'A vizsgált helyekhez ez a szócikk nem közöl értelmező tanút.<!-- olvasói -->')
        self.assertEqual(tanu_bevezeto(modell('ANTROP-001').tanuk),
                         'A vizsgált helyekhez ez a szócikk nem közöl értelmező tanút.<!-- olvasói -->')

    def test_a_konfig_sorrendje_nem_a_sorok_sorrendje(self):
        t = modell('HAMART-001').tanuk
        forditva = dataclasses.replace(t, sorok=tuple(reversed(t.sorok)))
        self.assertIn('görög, latin, szír és rabbinikus', tanu_bevezeto(forditva))


class C4_TanuSzam(unittest.TestCase):
    """HF46: ha egy tanú több sorban áll, a mondat a sorok és a tanúk számát külön mondja."""

    def test_hamart_10_sor_9_tanu(self):
        self.assertIn('A táblázat a motívum 6 helyéhez 10 tanút sorol fel, 9 értelmezőtől.',
                      tanu_bevezeto(modell('HAMART-001').tanuk))

    def test_teremt_11_sor_9_tanu(self):
        self.assertIn('A táblázat a motívum 11 helyéhez 11 tanút sorol fel, 9 értelmezőtől.',
                      tanu_bevezeto(modell('TEREMT-001').tanuk))

    def test_istentiszt_egyezes_a_mai_mondat(self):
        t = modell('ISTENTISZT-001').tanuk
        self.assertEqual(len(t.sorok), len({s.tanu for s in t.sorok}))
        self.assertIn('A motívum 2 helyén 2 értelmező tanú szerepel.', tanu_bevezeto(t))


class C5_Cella(unittest.TestCase):
    """K19: a nevező az ellenőrzött versek száma, az ellenőrizetlenek külön."""

    def test_istentiszt_targum(self):
        c = cellak('ISTENTISZT-001')[0]
        s = cella_szoveg(c)
        self.assertTrue(s.startswith('צְלָא (celá) · 5/7; két versben más szó: 2Móz 33:19: קְרָא (kerá); 2Móz 34:5: קְרָא (kerá); '), s)
        self.assertIn(' vershez itt nincs ellenőrzött adat: 1Kir 18:24, 1Kir 18:25, 1Kir 18:26, 2Kir 5:11, '
                      'Jóel 2:32, Sof 3:9; Zsolt 116:4, Zsolt 116:13, Zsolt 116:17: nincs Targum-forrás (', s)
        self.assertNotIn('1Kir 18:24: itt nincs', s)
        self.assertEqual((c.n, c.nn, c.ellenorzott_nn), (5, 13, 7))

    @unittest.skipUnless(ny().nevtabla.van('szamszo', '6'), 'a névtáblában nincs `szamszo 6` (hat) sor')
    def test_istentiszt_targum_hat_vershez(self):
        self.assertIn('; hat vershez itt nincs ellenőrzött adat: 1Kir 18:24,', cella_szoveg(cellak('ISTENTISZT-001')[0]))

    def test_istentiszt_vulgata_betura(self):
        self.assertEqual(
            cella_szoveg(cellak('ISTENTISZT-001')[1]),
            '*invoco* · 12/13; egy versben más szó: 2Móz 33:19: *voco*; három vershez itt nincs ellenőrzött adat: '
            'Zsolt 116:4, Zsolt 116:13, Zsolt 116:17')

    def test_hamart_es_teremt_valtozatlan(self):
        egy = [cella_szoveg(c, True) for c in cellak("HAMART-001")]
        self.assertIn('*labor* · 2/3; egy versben más szó: 3:16: *ærumna*', egy)
        self.assertIn('*corrumpo* · 2/6; más szó: 6:13: *disperdo*; 6:17: *interficio*; 9:11: *dissipo*; '
                      '9:15: *deleo*', egy)
        self.assertIn('אַרְעָא (ar\'á) · 11/12; egy versben más szó: 3:23: אַדְמְתָא (admetá)', egy)
        self.assertNotIn('nincs ellenőrzött adat', ''.join(egy))
        self.assertEqual([cella_szoveg(c, True) for c in cellak("TEREMT-001")][0], 'תְּהוֹמָא (tehómá) · 3/3')

    def test_a_nevezo_a_valos_cellakon_kovetkezetes(self):
        for az in ('ISTENTISZT-001', 'TEREMT-001', 'HAMART-001'):
            for c in cellak(az):
                if c.fajta is CellaFajta.RESZ:
                    self.assertEqual(c.n + len(c.ellenorzott_elteres), c.ellenorzott_nn, az)
                    self.assertTrue(1 <= c.n <= c.ellenorzott_nn, az)

    def _szintetikus(self, elteres, n=5, nn=9, mind_mas=True):
        return OkoriCella(CellaFajta.RESZ, cellak('HAMART-001')[0].szavak, n, nn, None, tuple(elteres), mind_mas, ())

    def test_egy_ellenorizetlen_vers(self):
        e = cellak('ISTENTISZT-001')[1].versek
        hely = e[1].hely
        c = self._szintetikus([e[0], Elteres(hely, None, Hiany.NINCS_ELLENORZOTT)], n=12, nn=14)
        self.assertTrue(cella_szoveg(c).endswith('egy vershez itt nincs ellenőrzött adat: Zsolt 116:4'))
        self.assertIn('· 12/13; egy versben más szó:', cella_szoveg(c))

    def test_minden_mas_vers_ellenorizetlen_teljes_hiany(self):
        e = cellak('ISTENTISZT-001')[1].versek
        c = self._szintetikus([Elteres(x.hely, None, Hiany.NINCS_ELLENORZOTT) for x in e[1:]], n=12, nn=15)
        s = cella_szoveg(c)
        self.assertIn('· 12/12; három vershez itt nincs ellenőrzött adat: Zsolt 116:4, Zsolt 116:13, Zsolt 116:17', s)
        self.assertNotIn('versben', s)

    def test_nincs_szo_vers_ellenorzott_marad_a_nevezoben(self):
        e = cellak('ISTENTISZT-001')[1].versek
        c = self._szintetikus([Elteres(e[0].hely, None, Hiany.NINCS_SZO), Elteres(e[1].hely, None, Hiany.NINCS_ELLENORZOTT)],
                              n=12, nn=14, mind_mas=False)
        s = cella_szoveg(c)
        self.assertEqual((c.ellenorzott_nn, len(c.ellenorizetlen)), (13, 1))
        self.assertIn('· 12/13; egy versben: 2Móz 33:19: nincs megfelelő szó; egy vershez itt nincs ellenőrzött adat', s)

    def test_csak_ellenorizetlen_vers(self):
        c = OkoriCella(CellaFajta.NINCS_ADAT, (), 0, 3, Hiany.NINCS_ELLENORZOTT, (), False, ())
        self.assertTrue(cella_szoveg(c).endswith(' vershez itt nincs ellenőrzött adat'))
        self.assertNotIn(':', cella_szoveg(c).split(' vershez')[0])
        egy = OkoriCella(CellaFajta.NINCS_ADAT, (), 0, 1, Hiany.NINCS_ELLENORZOTT, (), False, ())
        self.assertEqual(cella_szoveg(egy), 'itt nincs ellenőrzött adat')   # egy versre nincs jóváhagyott `.csak.egy` minta

    def test_kapu_az_ellentmondo_modellen(self):
        e = cellak('ISTENTISZT-001')[1].versek
        rossz = self._szintetikus([e[0]], n=3, nn=9)
        with self.assertRaises(KapuHiba):
            cella_szoveg(rossz)


if __name__ == '__main__':
    unittest.main()
