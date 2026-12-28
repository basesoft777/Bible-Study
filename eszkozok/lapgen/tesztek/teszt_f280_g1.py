"""F280, 1. sor (G1 + G9): a szám szerint változó lapmondatok egy-, több- és nulla elemű változatai (DT-F280b; a
`naplok/F280_MINTAIV.md` 1.1–1.10 és 7.1 pontja). Minden új sor kiválasztását a megjelenítő kódján át mérjük, a
kitöltött mondat a jóváhagyott szöveg.

Futtatás: python eszkozok/lapgen/tesztek/teszt_f280_g1.py
"""
import dataclasses
import sys
import types
import unittest
from unittest import mock

import kozos  # noqa: F401  (az útvonalat állítja be)
from lapgen import bemenet, fo
from lapgen.megjelenites.md import dontesi_ut as DU
from lapgen.megjelenites.md import hatastortenet as HM
from lapgen.megjelenites.md import kapcsolatok as KM
from lapgen.megjelenites.md import kereszthiv as KH
from lapgen.megjelenites.md import lxx as LM
from lapgen.megjelenites.md import szocikkek as SM
from lapgen.megjelenites.md import szotari_karoli as SK
from lapgen.megjelenites.md.iro import MEGJEGYZES, Lapiro
from lapgen.szamitas import hatastortenet as HS
from lapgen.szamitas import kapcsolatok as KS
from lapgen.szamitas import szocikkek as SZ
from lapgen.szoveg import Igehely, Kezi, MotivumId, Strong, kiiras, proza

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

_B = bemenet.Bemenet(kozos.GYOKER)
_NY = bemenet.nyelv(_B)


class _Korny:
    def __init__(self, azonosito):
        self.b, self.motivum, self.mod = _B, MotivumId(azonosito), fo.Mod.MUNKA


def P(x):
    return proza(Kezi(x, 'teszt'))


def szoveg(lathato):
    return kiiras(lathato).szoveg


def sorok(iro):
    return [''.join(s.szoveg[k:v] for k, v, f in s.tartomanyok if f != MEGJEGYZES) for s in iro.kesz()]


def nyers_sor(iro):
    return [s.szoveg for s in iro.kesz()]


class Sablonok(unittest.TestCase):
    """Az új és a változó sorok kitöltött szövege (kiválasztás nélkül)."""

    def s(self, kulcs, **p):
        return szoveg(_NY.s(kulcs, **p))

    def test_1_1_nem_idezi(self):
        self.assertEqual(self.s('s4.p2.helyein.nem_idezi', versek=P('Gal 3:14')), ' A szótár nem idézi: Gal 3:14.')

    def test_1_3_s8_kov_egyetlen_sor(self):
        self.assertEqual(self.s('s8.kov'), 'Ez a szövegközelség (ugyanaz a fejezet vagy ugyanaz a vers) tartalmi '
                                           'kapcsolatot még nem igazol')
        for regi in ('s8.kov.szomszedos', 's8.kov.tartalmi'):
            with self.assertRaises(Exception):
                _NY.s(regi)

    def test_1_6_tobb_vers(self):
        self.assertEqual(self.s('s6.hatokor.tobb_vers', helyek=(Igehely('Jel 9:1-2'),)),
                         'Ez az összevetés a több versre terjedő helyek (Jel 9:1-2) versenként megadott '
                         'kereszthivatkozásait nem vizsgálja.')
        self.assertEqual(self.s('s6.hatokor.tobb_vers', helyek=(Igehely('Gal 3:13-14'), Igehely('Zsid 6:7-8'))),
                         'Ez az összevetés a több versre terjedő helyek (Gal 3:13-14, Zsid 6:7-8) versenként megadott '
                         'kereszthivatkozásait nem vizsgálja.')

    def test_1_8_d13_fej(self):
        self.assertEqual(self.s('d13.ok.fej.egyen', n=1), '1 vers, egyenként elbírálva')
        self.assertEqual(self.s('d13.ok.fej.egyen', n=30), '30 vers, egyenként elbírálva')
        self.assertEqual(self.s('d13.ok.fej.csoport', n=1), '1 vers, csoportosan kizárva')
        self.assertEqual(self.s('d13.ok.fej.csoport', n=246), '246 vers, csoportosan kizárva')

    def test_1_9_modszer_mind(self):
        mondat = self.s('s4.p14.modszer.mind', minimum=3, nevek=(P('az ἐπικαλέω: „hív”'), P('a קָרָא: „név”')))
        self.assertIn('(legalább 3 helyen álló szónál). Ilyen kulcsszava a motívum mindegyik szavának van: az ἐπικαλέω: '
                      '„hív” és a קָרָא: „név”.', mondat)
        self.assertNotIn('A többi szónál', mondat)

    def test_1_10_tars_mind(self):
        strong = Strong('H7121')
        mondat = self.s('s4.p6.tars.mind', szo=P('קָרָא (kárá)'), n=680, tarsak=(P('x'), P('y')), strong=strong)
        self.assertIn('a Septuaginta 680 versében szerepel, és mindegyikben található számításba vett görög szó. '
                      'A legerősebben társuló szavak: x; y.', mondat)
        ures = self.s('s4.p6.tars.ures.mind', szo=P('קָרָא (kárá)'), n=680, strong=strong)
        self.assertIn('a Septuaginta 680 versében szerepel, és mindegyikben található számításba vett görög szó. '
                      'Társuló görög szót ez a szócikk nem nevez meg.', ures)

    def test_7_1_tobbi(self):
        self.assertEqual(self.s('s4.p13.tobbi', k=11, minimum=3),
                         'A többi 11 szó egyenként kevesebb mint 3 olyan helyen áll, amelyet egyedül hordoz, így ezek magyar megfelelőiről nem '
                         'rajzolódik ki általános kép.')
        self.assertEqual(self.s('s4.p13.tobbi.egy', minimum=3),
                         'A maradék egy szó kevesebb mint 3 olyan helyen áll, amelyet egyedül hordoz, így magyar megfelelőiről nem rajzolódik ki '
                         'általános kép.')


class Kapcsolodo(unittest.TestCase):
    """1.2 és 1.3: az egy kapcsolatos mondat (HAMART-001: 1 kapcsolat) és a többes (ISTENTISZT-001: 3 kapcsolat)."""

    @classmethod
    def setUpClass(cls):
        cls.hamart = KS.szamit_kapcsolodo(_Korny('HAMART-001'))
        cls.isten = KS.szamit_kapcsolodo(_Korny('ISTENTISZT-001'))

    def test_egy_kapcsolat_nyitottal(self):
        m = self.hamart
        self.assertEqual(len(m.sorok), 1)
        t = szoveg(KM.olvasoi_kapcsolodo(_NY, dataclasses.replace(m, nyitott_ossz=1)))
        self.assertTrue(t.startswith('A motívumot egy kapcsolat köti egy másik motívumhoz ('), t)
        self.assertIn('(Névbe vetett segítségülhívás), típusa „szomszédos”; további 1 ', t)
        self.assertIn('”; további 1 kapcsolat megítélése nyitott. Ez a szövegközelség (ugyanaz a fejezet vagy ugyanaz '
                      'a vers) tartalmi kapcsolatot még nem igazol.', t)
        self.assertNotIn('mind „', t)
        self.assertNotIn(': 1 kapcsolat', t)

    def test_egy_kapcsolat_nyitott_nelkul(self):
        t = szoveg(KM.olvasoi_kapcsolodo(_NY, dataclasses.replace(self.hamart, nyitott_ossz=0)))
        self.assertTrue(t.startswith('A motívumot egy kapcsolat köti egy másik motívumhoz ('), t)
        self.assertIn('(Névbe vetett segítségülhívás), típusa „szomszédos”. Ez a szövegközelség ', t)
        self.assertNotIn('nyitott', t)
        self.assertTrue(t.endswith('tartalmi kapcsolatot még nem igazol.'), t)

    def test_tobb_kapcsolat_valtozatlan_mondat(self):
        t = szoveg(KM.olvasoi_kapcsolodo(_NY, self.isten))
        self.assertTrue(t.startswith('A motívumot %d kapcsolat köti %d másik motívumhoz (' % (
            len(self.isten.sorok), len(self.isten.motivumok))), t)
        self.assertIn(': 2 kapcsolat', t)
        self.assertIn('mind „', t)
        self.assertIn('Ez a szövegközelség (ugyanaz a fejezet vagy ugyanaz a vers) tartalmi kapcsolatot még nem igazol.', t)

    def test_a_kovetkezo_mondat_nem_fugg_a_szomszedos_jelzotol(self):
        a = szoveg(KM.olvasoi_kapcsolodo(_NY, dataclasses.replace(self.isten, csak_szomszedos=True)))
        b = szoveg(KM.olvasoi_kapcsolodo(_NY, dataclasses.replace(self.isten, csak_szomszedos=False)))
        self.assertEqual(a, b)


class Hid(unittest.TestCase):
    """1.5: „E szó” (egy név) és „E szavak” (több név); a valódi TEREMT-001 (egy szó) és HAMART-001 (két szó)."""

    @classmethod
    def setUpClass(cls):
        cls.m = {az: SZ.forrasok(_B, MotivumId(az)).lxx_osszevetes() for az in ('TEREMT-001', 'HAMART-001')}

    def test_egy_szo(self):
        t = szoveg(LM.hid_bekezdes(_NY, self.m['TEREMT-001']))
        self.assertIn('szavai egy szón keresztül kapcsolódnak össze: ', t)
        self.assertIn(' E szó 35 ószövetségi versében a görög fordítás 30 versben', t)
        self.assertNotIn('Ezek ', t)

    def test_tobb_szo(self):
        t = szoveg(LM.hid_bekezdes(_NY, self.m['HAMART-001']))
        self.assertIn('szavai két szón keresztül kapcsolódnak össze: ', t)
        self.assertIn(' E szavak 14 ószövetségi versében a görög fordítás 7 versben', t)
        self.assertNotIn('Ezek ', t)


class TarsListak(unittest.TestCase):
    """1.10: a 4.6 szavankénti sora, ha a számításba vett görög szó a szó minden versében van (p == n)."""

    def _hid(self, versek, parral, tarsak):
        szo = types.SimpleNamespace(strong=Strong('H7121'), alak='x')
        t = types.SimpleNamespace(szo=szo, versek=versek, parral=parral, tarsak=tarsak)
        modell = types.SimpleNamespace(osszevetes=None, mondatok=(1, 2), tarslistak=(t,), proveniencia=None)
        iro = Lapiro()
        with mock.patch.object(LM, 'rovid_mondat', lambda ny, m, keret: P('R')), \
                mock.patch.object(LM, '_szo_mondat', lambda ny, mondat, nagy: P('M')), \
                mock.patch.object(LM, '_tars_elem', lambda ny, e: P('e')):
            LM.hid(iro, _NY, None, modell, lambda ny, s: P('szó'), None, lambda i, szoveg_: i.sor(szoveg_))
        return [s for s in sorok(iro) if 'Septuaginta' in s]

    def test_mind(self):
        (s,) = self._hid(680, 680, (1,))
        self.assertIn('a Septuaginta 680 versében szerepel, és mindegyikben található számításba vett görög szó. '
                      'A legerősebben társuló szavak: e.', s)

    def test_mind_tars_nelkul(self):
        (s,) = self._hid(12, 12, ())
        self.assertIn('szerepel, és mindegyikben található számításba vett görög szó. Társuló görög szót ez a szócikk '
                      'nem nevez meg.', s)

    def test_nem_mind_a_mai_sor(self):
        (s,) = self._hid(680, 600, (1,))
        self.assertIn('a Septuaginta 680 versében szerepel; ezek közül 600 versben található számításba vett görög '
                      'szó. A legerősebben társuló szavak: e.', s)
        (u,) = self._hid(680, 600, ())
        self.assertIn('szerepel; ezek közül 600 versben található', u)


class KaroliPontok(unittest.TestCase):
    """1.9 (4.14 módszer-mondat) és 7.1 (4.13 „többi szó”)."""

    @staticmethod
    def _m14(szavak, kulcsok):
        k = [types.SimpleNamespace(szavak=(i,), kulcsszavak=('k%d' % i,)) for i in range(kulcsok)]
        return types.SimpleNamespace(szavak_szama=szavak, kulcsok=k, rejtett=(1,), hamis_szam=0, mogott=(),
                                     talalat=1, teves_szazalek=1, rejtett_szam=0, rokon_pelda=False)

    def _bevezeto(self, m):
        with mock.patch.object(SK, '_idezett', lambda ny, szo: P(szo)), \
                mock.patch.object(SK, '_kombo_nevelovel', lambda ny, szo_iras, szo_nevelovel, szavak: P('sz%d' % szavak[0])):
            return szoveg(SK._bevezeto(_NY, 4, m, None, None, 10))

    def test_nem_mindnek_van_kulcsszava(self):
        t = self._bevezeto(self._m14(15, 2))
        self.assertIn('Ilyen kulcsszava a motívum 15 szava közül 2 szónak van: ', t)
        self.assertIn('A többi szónál egyetlen szótári alak sem éri el ezt az arányt (a rokon alakok itt külön '
                      'számítanak), vagy a szó kevesebb mint 3 helyen áll, ezért azoknál a rejtett és a hamis párhuzam ezzel a módszerrel nem mérhető; a magyar szavaik a 4.10. pontban állnak.', t)
        self.assertNotIn('-nak', t)

    def test_egy_szonak_van_a_tobbi_kozul(self):
        t = self._bevezeto(self._m14(3, 1))
        self.assertIn('a motívum 3 szava közül 1 szónak van: ', t)

    def test_mindnek_van_kulcsszava(self):
        t = self._bevezeto(self._m14(2, 2))
        self.assertIn('Ilyen kulcsszava a motívum mindegyik szavának van: sz0:', t.replace('sz0: k0', 'sz0:'))
        self.assertNotIn('A többi szónál', t)
        self.assertNotIn('4.10-ban', t)

    def _p13(self, tobbi):
        m = types.SimpleNamespace(merheto=(), hely_szam=5, osszes_hely=5, csaladok=(), tobbi=tobbi, eredeti=None)
        iro = Lapiro()
        with mock.patch.object(SK, 'forrassor', lambda *a: None):
            SK.megfelelok(iro, _NY, m, None, None, None)
        return ' '.join(sorok(iro))

    def test_tobbi_szo_tobb(self):
        t = self._p13(11)
        self.assertIn('A többi 11 szó egyenként kevesebb mint 3 olyan helyen áll, amelyet egyedül hordoz, így ezek magyar megfelelőiről nem '
                      'rajzolódik ki általános kép.', t)

    def test_tobbi_szo_egy(self):
        t = self._p13(1)
        self.assertIn('A maradék egy szó kevesebb mint 3 olyan helyen áll, amelyet egyedül hordoz, így magyar megfelelőiről nem rajzolódik ki '
                      'általános kép.', t)
        self.assertNotIn('A többi', t)


class D23_Mondatok(unittest.TestCase):
    """F241-D23 (M1, M2, M3, M5; a szerkesztő, 2026-12-13): a hely- és versszámot, a Károli-szavas helyeket és a teljes
    Károlit megkülönböztető mondatok; egyezésnél a régi mondat."""

    @staticmethod
    def _m1(helyek, versek, **kw):
        from lapgen.szamitas import lxx as LX
        from lapgen.szamitas.szotari_tipusok import Szo
        sz = LX.Szamlalo(egyezo=versek, szocsalad=0, eltero=0, nincs_par=0, minusz=0, fuggoben=0, szamozas=0)
        mondat = LX.SzoMondat(Szo(Strong('H0127'), None, None), sz, kw.get('van_par', True), helyek)
        return szoveg(LM._szo_mondat(_NY, mondat, lambda ny, szo: P('אֲדָמָה (adámá)')))

    def test_m1_a_hely_es_a_versszam_eltér(self):
        t = self._m1(15, 17)
        self.assertTrue(t.startswith('אֲדָמָה (adámá) a motívum 15 helyén, 17 ószövetségi versében áll; '), t)

    def test_m1_egyezesnel_a_mai_mondat(self):
        for helyek in (17, None):
            t = self._m1(helyek, 17)
            self.assertTrue(t.startswith('אֲדָמָה (adámá) a motívum 17 ószövetségi versében áll; '), t)
            self.assertNotIn('helyén', t)

    def test_m1_nincs_par_ag_is(self):
        t = self._m1(3, 4, van_par=False)
        # F241-KI23.26 (a szerkesztő, 2026-12-27; a 2026-12-21-i ÚSZ-ONOMA mondat helyett): a szótári kapcsolatot nem tagadja
        self.assertIn('a motívum 3 helyén, 4 ószövetségi versében áll; a görög fordítás alapján az itt vizsgált újszövetségi '
                      'szavak között nem mutatható ki párja. ', t)
        self.assertNotIn('egyezés nem várható', t)

    def _p13_teljes(self, hely, osszes, merheto=False):
        m = types.SimpleNamespace(merheto=(), hely_szam=hely, osszes_hely=osszes, csaladok=(), tobbi=0,
                                  eredeti=None)
        iro = Lapiro()
        with mock.patch.object(SK, 'forrassor', lambda *a: None):
            SK.megfelelok(iro, _NY, m, None, None, None)
        return ' '.join(sorok(iro))

    def test_m2_kevesebb_a_karoli_szavas_hely(self):
        t = self._p13_teljes(48, 49)
        self.assertIn('A motívum 49 helye közül 48 helyen áll a motívum szavának Károli-megfelelője; ezeken a Károli 0 '
                      'különböző magyar szót használ (szócsaládonként).', t)
        self.assertNotIn('igehelyén a Károli', t)

    def test_m2_egyezesnel_a_mai_mondat(self):
        t = self._p13_teljes(49, 49)
        self.assertIn('A motívum 49 igehelyén a Károli 0 különböző magyar szót használ (szócsaládonként).', t)
        self.assertNotIn('helye közül', t)

    def test_m3_a_kovetkeztetes_a_motivum_helyeire_szol(self):
        tobb = szoveg(_NY.s('s4.p13.kov.allando.tobb', szavak=(P('a'), P('b'))))
        self.assertIn('ezért ezek a szavak a motívum helyein magyarul is követhetők; a teljes Károliban a magyar szóra '
                      'keresés más helyeket is hoz (l. a rejtett és a hamis párhuzamot)', tobb)
        egy = szoveg(_NY.s('s4.p13.kov.allando.egy', szavak=(P('a'),)))
        self.assertIn('ezért ez a szó a motívum helyein magyarul is követhető; a teljes Károliban', egy)

    def test_m5_a_vizsgalt_versek_a_motivum_helyei(self):
        import os
        with open(os.path.join(kozos.GYOKER, 'adat', 'lapgen_sablonok.tsv'), encoding='utf-8') as f:
            sablonok = {r.split('\t')[0]: r.split('\t')[1] for r in f.read().split('\n') if '\t' in r}
        for kulcs in ('s9.osz.bevezeto', 's9.osz.bevezeto.egyverses', 's9.osz.bevezeto.egy',
                      's9.osz.bevezeto.egy.egyverses'):
            mondat = sablonok[kulcs]
            self.assertIn('A vizsgált versek a motívum helyei {mag|a} {elso}–{utolso} szakaszban, amelyekben a kulcsszó a '
                          'héber szövegben áll; a szó többi genezisi előfordulása (a kizárt helyek) nem szerepel;', mondat)
            self.assertNotIn('azon versei', mondat)


class NyelviResz(unittest.TestCase):
    """1.4: a 4. szakasz nyelvi részének bevezetője: egy szó és több szó."""

    def _bevezeto(self, nyelv, szavak):
        resz = types.SimpleNamespace(nyelv=types.SimpleNamespace(value=nyelv), szavak=szavak, pontok=(),
                                     tematikus_szo=False, hianyzo=())
        iro = Lapiro()
        with mock.patch.object(SM, 'szo_iras', lambda ny, szo: P(szo)), \
                mock.patch.object(SM, '_nyelvi_szamok', lambda keret, ny_: (1, 7)):
            SM._nyelvresz(iro, _NY, 4, resz, None)
        return [s.replace('<!-- olvasói -->', '') for s in sorok(iro) if 'hordozó' in s]

    def test_egy_szo(self):
        self.assertEqual(self._bevezeto('gorog', ('ἐπικαλέω (epikaleó)',)),
                         ['A motívumot hordozó görög szó: ἐπικαλέω (epikaleó). Szótári adatai a görög rész 4.1–4.7. '
                          'pontjában állnak.'])
        self.assertEqual(self._bevezeto('heber', ('תְּהוֹם (tehóm)',)),
                         ['A motívumot hordozó héber szó: תְּהוֹם (tehóm). Szótári adatai a héber rész 4.1–4.7. '
                          'pontjában állnak.'])

    def test_tobb_szo(self):
        self.assertEqual(self._bevezeto('heber', ('קָרָא (kárá)', 'שֵׁם (sém)')),
                         ['A motívumot hordozó héber szavak: קָרָא (kárá) és שֵׁם (sém). Szavanként a szótári adatok a '
                          'héber rész 4.1–4.7. pontjában állnak.'])


class Fejlec(unittest.TestCase):
    """1.8: a döntési út okfejléce a három ágon (csak csoportos, csak egyenkénti, vegyes)."""

    def test_agak(self):
        cs, e = types.SimpleNamespace(versszam=246), types.SimpleNamespace(versszam=1)
        self.assertEqual(szoveg(DU._ok_fej(_NY, cs, None)), '246 vers, csoportosan kizárva')
        self.assertEqual(szoveg(DU._ok_fej(_NY, None, e)), '1 vers, egyenként elbírálva')
        self.assertEqual(szoveg(DU._ok_fej(_NY, cs, e)), '247 vers (ebből csoportosan 246, egyenként 1)')


class TobbVers(unittest.TestCase):
    """1.6: a kereszthivatkozás hatókör-mondata `n` nélkül, a helyek listájával."""

    def test_hatokor(self):
        m = types.SimpleNamespace(n=10, kuszob=3, helyek=(1,), osszes=5, nem_vizsgalhato=(Igehely('Jel 9:1-2'),),
                                  kihagyott=())
        t = szoveg(KH._hatokor(_NY, m))
        self.assertIn('Ez az összevetés a több versre terjedő helyek (Jel 9:1-2) versenként megadott '
                      'kereszthivatkozásait nem vizsgálja.', t)


class UszBevezeto(unittest.TestCase):
    """1.7: a 9. szakasz újszövetségi bevezetője: a „kivéve” keret és a nulla egyezés záró mondata."""

    @classmethod
    def setUpClass(cls):
        cls.u = HS.szamit(_Korny('HAMART-001')).usz

    def _bevezeto(self, u):
        iro = Lapiro()
        HM._usz(iro, _NY, u)
        return [s for s in sorok(iro) if 'görög szavak állnak' in s or 'görög szavait a latin' in s]

    def test_tematikus_nem_nulla(self):
        (t,) = self._bevezeto(dataclasses.replace(self.u, egyezo=1))
        self.assertIn('görög szavak állnak, kivéve, ahol a kapcsolat tematikus, e szavak nélkül: Jel 22:3. A táblázat '
                      'megmutatja', t)
        self.assertIn('és az 1Móz 3–9 mely verseiben állnak az ószövetségi táblázat Septuaginta-oszlopában. ', t)
        self.assertIn('A vizsgált görög szócsaládok száma 2; közülük 1 esetében a Vulgata mindkét szövetségben '
                      'ugyanazt a latin szócsaládot használja.', t)

    def test_tematikus_nulla(self):
        """F241 D19: a 8. okcsoport (F286 I:1423) után a nulla egyezés mondata „mindkét szövetségben mindenütt ugyanazt”."""
        (t,) = self._bevezeto(dataclasses.replace(self.u, egyezo=0))
        self.assertIn('A vizsgált görög szócsaládok száma 2; a Vulgata egyiknél sem használja mindkét szövetségben '
                      'mindenütt ugyanazt a latin szócsaládot.', t)
        self.assertNotIn('közülük 0', t)

    def test_szo_nelkul_nulla(self):
        u = dataclasses.replace(self.u, egyezo=0, szo_nelkul=(Igehely('Mt 5:3'), Igehely('Jel 22:3')))
        (t,) = self._bevezeto(u)
        self.assertIn('kivéve, ahol a kapcsolat a motívum jellegzetes szava nélküli, e szavak nélkül: Mt 5:3, Jel 22:3. ', t)
        self.assertIn('száma 2; a Vulgata egyiknél sem használja', t)

    def test_nem_tematikus_alap_nulla(self):
        """F241 D19: a 8. okcsoport (F286 I:1423) után a nulla egyezés mondata „mindkét szövetségben mindenütt ugyanazt”."""
        u = dataclasses.replace(self.u, egyezo=0, tematikus=(), szo_nelkul=())
        (t,) = self._bevezeto(u)
        self.assertIn('A vizsgált görög szócsaládok száma 2; a Vulgata egyiknél sem használja mindkét szövetségben '
                      'mindenütt ugyanazt a latin szócsaládot.', t)
        u = dataclasses.replace(self.u, egyezo=1, tematikus=(), szo_nelkul=())
        (t,) = self._bevezeto(u)
        self.assertIn('A vizsgált 2 görög szócsalád közül 1 esetében a Vulgata az Ó- és az Újszövetségben ugyanazt a '
                      'latin szócsaládot használja.', t)


class UszSzoparBevezeto(unittest.TestCase):
    """1.7: a szópáros (ISTENTISZT-001) újszövetségi bevezetője: a nulla egyezés a `.szopar.nulla` mondatát adja."""

    @classmethod
    def setUpClass(cls):
        cls.u = HS.szamit(_Korny('ISTENTISZT-001')).usz

    def _bevezeto(self, u):
        iro = Lapiro()
        HM._usz(iro, _NY, u)
        return [s for s in sorok(iro) if 'a fordulat görög szavai állnak' in s]

    def test_szopar_nulla(self):
        """F241 D19: a 8. okcsoport (F286 I:1423) után a nulla egyezés mondata „mindkét szövetségben mindenütt ugyanazt”;
        a nulla sor n >= 2-nél fut (n == 1: `.egy.elter`, DT-F241usz)."""
        self.assertTrue(self.u.szopar)
        u2 = dataclasses.replace(self.u, egyezo=0, sorok=self.u.sorok[:1] * 2)
        (t,) = self._bevezeto(u2)
        self.assertIn('A vizsgált görög szócsaládok száma 2; a Vulgata egyiknél sem használja mindkét szövetségben '
                      'mindenütt ugyanazt a latin szócsaládot.', t)
        self.assertNotIn('közülük 0', t)

    def test_szopar_nem_nulla(self):
        u2 = dataclasses.replace(self.u, egyezo=1, sorok=self.u.sorok[:1] * 2)
        (t,) = self._bevezeto(u2)
        self.assertIn('A vizsgált görög szócsaládok száma 2; közülük 1 esetében a Vulgata mindkét szövetségben '
                      'ugyanazt a latin szócsaládot használja.', t)

    def test_szopar_egy_szocsalad(self):
        """DT-F241usz: n == 1 a `.egy` / `.egy.elter` mondatot adja, „száma 1” és „közülük” nélkül."""
        self.assertEqual(len(self.u.sorok), 1)
        (t,) = self._bevezeto(dataclasses.replace(self.u, egyezo=1))
        self.assertIn('A vizsgált görög szócsaládnál a Vulgata mindkét szövetségben ugyanazt a latin szócsaládot '
                      'használja.', t)
        (t,) = self._bevezeto(dataclasses.replace(self.u, egyezo=0))
        self.assertIn('A vizsgált görög szócsaládnál a Vulgata nem használja mindkét szövetségben mindenütt '
                      'ugyanazt a latin szócsaládot.', t)
        self.assertNotIn('száma 1', t)
        self.assertNotIn('egyiknél sem', t)


if __name__ == '__main__':
    unittest.main()
