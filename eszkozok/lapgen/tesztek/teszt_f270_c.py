"""F270.C (HF26, HF28, K8): a 4.13–4.14 Károli-szótár hibafajtái kis egységeken és a valódi adaton (lapgenerálás nélkül).

C-1 (HF26) a 4.13 magyar szavai: a motívum szavához nem tartozó Károli-szó kiesik a szólistából;
C-2 (HF28) a rejtett párhuzam sora csak a hiányzó kulcsszavak eredeti szavát nevezi meg;
C-3 (F241-K9 1.) a 4.14 következtető mondatának számai az együtt kereső olvasó találatai a teljes Károlin.

Futtatás: python eszkozok/lapgen/tesztek/futtat.py f270_c
"""
import dataclasses
import sys
import unittest
from types import SimpleNamespace

import kozos  # noqa: F401  (az útvonalat állítja be)
from lapgen import bemenet
from lapgen.bemenet import karoli_szo as karoli_be
from lapgen.szamitas import szocikkek as SZ
from lapgen.szamitas import szotari_karoli as SK
from lapgen.bemenet.karoli_kereso import KeresoIndex
from lapgen.megjelenites.md import szotari_karoli as MK
from lapgen.megjelenites.md.szocikkek import szo_iras, szo_nevelovel
from lapgen.szoveg import Igehely, MotivumId, kiiras

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')


def _sor(hely, strongok, karoli_szo):
    return SimpleNamespace(igehely=Igehely(hely), strongok=tuple(SimpleNamespace(kod=k) for k in strongok),
                           karoli_szo=SimpleNamespace(ertek=karoli_szo) if karoli_szo is not None else None)


def _szamolo(sorok, parok=None, versek=None):
    """Egy `_Szamolo` kézi sorokkal, kézi B54-párokkal és kézi Károli-versekkel; a B55 a valódi."""
    b = bemenet.Bemenet(kozos.GYOKER)
    sz = object.__new__(SK._Szamolo)
    sz.b = b
    sz.f = SimpleNamespace(sorok=sorok, b=b)
    sz.alakok = karoli_be.b55_szotari_alakok(b)
    sz.karoli = SimpleNamespace(versek=lambda h: (h,), sorrend=lambda h: 0, mind=lambda: list((versek or {}).items()))
    sz._parok = sz._nyelvtani = sz._kotott = sz._kereso = None
    sz.parok = lambda kod: (parok or {}).get(kod, ())
    sz.nyelvtani = lambda strong: strong.startswith('H9')
    sz.adat_kod = lambda kod: kod
    return sz


_VALODI = {}


def _valodi(azonosito):
    """(`_Szamolo`, sorok) a valódi adaton, motívumonként egyszer."""
    if azonosito not in _VALODI:
        f = SZ.forrasok(bemenet.Bemenet(kozos.GYOKER), MotivumId(azonosito))
        _VALODI[azonosito] = (SK._Szamolo(f), f.sorok)
    return _VALODI[azonosito]


def _csaladok(azonosito, szuro):
    sz, sorok = _valodi(azonosito)
    return [lemma for lemma, _a, _h in sz.szocsalad(sz.megfelelok(sorok, szuro=szuro))]


class C1_MotivumSzavai(unittest.TestCase):
    """HF26: a 4.13 szólistája a motívum szavához tartozó Károli-szavakból áll."""

    def test_a_nem_a_motivum_szava_kiesik(self):
        """Rossz eset: az „úr” a B54 szerint a JHVH-hoz (H3068) kötött, nem a kombinációhoz (H0001): kiesik. Jó
        eset: a „hív” a kombinációhoz kötött: marad."""
        sorok = [_sor('1Móz 1:1', ['H0001'], 'hív úr')]
        sz = _szamolo(sorok, {'1Móz 1:1': [('hív', 'H0001'), ('úr', 'H3068')]})
        self.assertEqual(sz.motivum_szavai(sorok[0]), ['hív'])

    def test_nyelvtani_vagy_par_nelkuli_szo_csak_masik_sor_kotesevel_marad(self):
        sorok = [_sor('1Móz 1:1', ['H0001'], 'hív ott lát'), _sor('1Móz 1:2', ['H0001'], 'hív ott lát')]
        # az „ott” az első sorban csak nyelvtani párt kap, a „lát” párt sem; a másodikban az „ott” a kombinációhoz
        # kötött, a „lát” sehol
        parok = {'1Móz 1:1': [('hív', 'H0001'), ('ott', 'H9003')],
                 '1Móz 1:2': [('hív', 'H0001'), ('ott', 'H0001')]}
        sz = _szamolo(sorok, parok)
        self.assertEqual(sz.motivum_szavai(sorok[0]), ['hív', 'ott'])
        self.assertEqual(sz.motivum_szavai(sorok[1]), ['hív', 'ott'])
        # ha a másik sor sem köti, az „ott” kiesik (a „lát” változatlanul: nincs párja, és sehol nem kötött)
        parok['1Móz 1:2'] = [('hív', 'H0001'), ('ott', 'H9003')]
        sz = _szamolo(sorok, parok)
        self.assertEqual(sz.motivum_szavai(sorok[0]), ['hív'])

    def test_istentiszt_negy_csalad(self):
        """Valódi adat: az ISTENTISZT 13 szócsaládja 4-re szűkül; az „úr” és az „ott” nincs köztük."""
        self.assertEqual(len(_csaladok('ISTENTISZT-001', False)), 13)
        csaladok = _csaladok('ISTENTISZT-001', True)
        self.assertEqual(set(csaladok), {'hív', 'név', 'segítségül', 'kiált'})
        self.assertNotIn('úr', csaladok)
        self.assertNotIn('ott', csaladok)

    def test_hamart_ketto_kiesik(self):
        """Valódi adat: a HAMART 24 szócsaládja 22-re szűkül, a „színe” és az „elátkoz” kiesik.
        F241 D19 (K36, HF95): az „elveszessek” szótári alakja „elveszt”, így az „elvesztésére” családjába olvad (előtte
        25 → 23; l. teszt_szotari_karoli)."""
        elotte, utana = _csaladok('HAMART-001', False), _csaladok('HAMART-001', True)
        self.assertEqual((len(elotte), len(utana)), (24, 22))
        self.assertEqual(set(elotte) - set(utana), {'színe', 'elátkoz'})

    def test_a_414_kulcsszavai_nem_valtoznak(self):
        """A 4.14 kulcsszavai a szűretlen szólistából jönnek: a mért értékük a javítás előtti."""
        sz, sorok = _valodi('ISTENTISZT-001')
        self.assertEqual({tuple(sorted(k)): v for k, v in sz.kulcsszavak(sorok).items() if v},
                         {('G1941',): ['hív', 'segítségül'], ('H7121', 'H8034'): ['név', 'hív', 'segítségül']})
        sz, sorok = _valodi('HAMART-001')
        self.assertEqual({tuple(sorted(k)): v for k, v in sz.kulcsszavak(sorok).items() if v},
                         {('H0127',): ['föld'], ('H0779',): ['átkoz']})


class C2_RejtettSor(unittest.TestCase):
    """HF28: a rejtett párhuzam sorának „eredeti szava” csak a hiányzó kulcsszavak tagja."""

    def test_valodi_2moz_33_19(self):
        sz, sorok = _valodi('ISTENTISZT-001')
        kulcs = {k: v for k, v in sz.kulcsszavak(sorok).items() if v}
        tagok = {(k, lemma): tag for k, v in sz.kulcsszavak_tagokkal(sorok).items() for lemma, tag in v}
        self.assertEqual(tagok[(frozenset({'H7121', 'H8034'}), 'név')], frozenset({'H8034'}))
        self.assertEqual(tagok[(frozenset({'H7121', 'H8034'}), 'hív')], frozenset({'H7121'}))
        rejtett = {s.igehely.kod: eredeti for s, _hiany, eredeti in sz.rejtett(sorok, kulcs, tagok)}
        self.assertEqual(rejtett['2Móz 33:19'], frozenset({'H7121'}))
        self.assertEqual(rejtett['2Móz 34:5'], frozenset({'H7121'}))

    def test_egyszavas_kombinacio_valtozatlan(self):
        sz, sorok = _valodi('HAMART-001')
        kulcs = {k: v for k, v in sz.kulcsszavak(sorok).items() if v}
        tagok = {(k, lemma): tag for k, v in sz.kulcsszavak_tagokkal(sorok).items() for lemma, tag in v}
        rejtett = sz.rejtett(sorok, kulcs, tagok)
        self.assertTrue(rejtett)
        for s, _hiany, eredeti in rejtett:
            self.assertEqual(eredeti, frozenset(x.kod for x in s.strongok), s.igehely.kod)

    def test_szintetikus_tag_es_visszaeses(self):
        kombo = frozenset({'H0001', 'H0002'})
        sor = _sor('1Móz 1:1', ['H0001', 'H0002'], 'valami név')
        sz = _szamolo([sor])
        sz.hianyzo = lambda szoveg, kulcsszavak: [x for x in kulcsszavak if x not in szoveg]
        kulcs = {kombo: ['hív', 'név']}
        # csak a „hív” hiányzik: a tagja
        tagok = {(kombo, 'hív'): frozenset({'H0001'}), (kombo, 'név'): frozenset({'H0002'})}
        self.assertEqual(sz.rejtett([sor], kulcs, tagok)[0][2], frozenset({'H0001'}))
        # a hiányzó kulcsszó helye nem derül ki: a teljes kombináció (nem találunk ki tagot)
        tagok[(kombo, 'hív')] = frozenset()
        self.assertEqual(sz.rejtett([sor], kulcs, tagok)[0][2], kombo)


class C3_EgyuttKereses(unittest.TestCase):
    """F241-K9 1.: a 4.14 `talalat`, `szazalek` és `rejtett` az együtt kereső olvasó találata."""

    @staticmethod
    def _index():
        versek = [('A 1:1', 'hívni segítségül név'), ('A 1:2', 'hívni nevet'), ('A 1:3', 'segítségül név')]
        kereso = {'hív': {'hívni'}, 'segítségül': {'segítségül'}, 'név': {'név'}}
        return KeresoIndex(kereso, versek, set())

    def test_szintetikus_metszet_es_unio(self):
        """A kombináció versei a kulcsszavak találatainak metszete, a találat a kombinációk uniója."""
        talalat = self._index().versek
        self.assertEqual(SK.egyutt_versek({frozenset({'H1'}): ['hív', 'név']}, talalat), {0})
        self.assertEqual(SK.egyutt_versek({frozenset({'H1'}): ['hív', 'segítségül'],
                                           frozenset({'H1', 'H2'}): ['név', 'hív', 'segítségül']}, talalat), {0})
        self.assertEqual(SK.egyutt_versek({frozenset({'H1'}): ['hív'], frozenset({'H2'}): ['név']}, talalat), {0, 1, 2})
        self.assertEqual(SK.egyutt_versek({}, talalat), set())

    def test_istentiszt_valodi(self):
        """Valódi adat: a találat a motívumversekből (18) és a nem a motívumhoz tartozókból áll; a két rejtett hely
        (2Móz 33:19 és 34:5, „kiált”) kimarad. A teljes szám a B55 „hív” alakjaitól függ (az alak-javítás után: 45; a
        hívj, hívnám, hívlak, hívás lemmái a B55-ben még rosszak: l. a jelentést)."""
        sz, sorok = _valodi('ISTENTISZT-001')
        m = SK._parhuzam(sz, sorok)
        kulcs = {k: v for k, v in sz.kulcsszavak(sorok).items() if v}
        talalat, sajat = sz.egyutt_talalat(kulcs), sz.versszamok(sorok)
        self.assertEqual(len(talalat & sajat), 18)
        self.assertEqual(m.talalat, len(talalat))
        self.assertEqual(m.teves_szazalek, round(100 * len(talalat - sajat) / len(talalat)))
        self.assertEqual(m.rejtett_szam, 2)
        self.assertGreaterEqual(m.talalat, 45)
        # a „hív” négy B55-alakja (1Móz 4:26, 1Kir 18:26, Zsolt 116:4, ApCsel 22:16) találat
        kereso = sz.kereso()
        for vers in ('1Móz 4:26', '1Kir 18:26', 'Zsolt 116:4', 'ApCsel 22:16'):
            self.assertIn(kereso.sorszam(vers), kereso.versek('hív'), vers)

    def test_a_mondat_kulcsszavai_ismetles_nelkul(self):
        """HF125: egy kombináción belül minden kulcsszó egyszer áll.
        F241 D19 (F286 I:1050): a találat az együtt kereső olvasóé, ezért a mondat kombinációnként sorolja a kulcsszavakat
        (a „hív” és a „segítségül” két kombinációban áll, így a mondatban kétszer); a kombinációk sorrendje a
        kulcsszavak táblájáé."""
        sz, sorok = _valodi('ISTENTISZT-001')
        szoveg = kiiras(MK.kovetkezo(bemenet.nyelv(bemenet.Bemenet(kozos.GYOKER)), SK._parhuzam(sz, sorok))).szoveg
        self.assertIn('együtt keres („hív” és „segítségül”, ill. „név”, „hív” és „segítségül”)', szoveg)
        self.assertEqual(szoveg.count('„név”'), 1, szoveg)


class C4_HamisOsszegzo(unittest.TestCase):
    """F241 D23 M7 (DT-F241zy): a 4.14 bevezetője 5 vers fölött összegző mondatot ad (a vers száma és legfeljebb 5
    példa kánoni sorrendben); 5 versig a mai tételes megjelenítés marad."""

    @staticmethod
    def _bevezeto(hamis_szam):
        sz, sorok = _valodi('ISTENTISZT-001')
        m = dataclasses.replace(SK._parhuzam(sz, sorok), hamis_szam=hamis_szam)
        ny = bemenet.nyelv(bemenet.Bemenet(kozos.GYOKER))
        return kiiras(MK._bevezeto(ny, 4, m, szo_iras, szo_nevelovel, 14)).szoveg, m

    def test_ot_versig_nincs_osszegzo(self):
        szoveg, _m = self._bevezeto(5)
        self.assertNotIn('vers van, amelyben a magyar kulcsszó', szoveg)

    def test_ot_vers_fole_osszegzo_ot_peldaval(self):
        szoveg, m = self._bevezeto(6)
        self.assertIn('A Károliban 6 vers van, amelyben a magyar kulcsszó áll, de az eredetiben a motívum szókapcsolata '
                      'nem; például ', szoveg)
        resz = szoveg.split('például ', 1)[1].split('. **Hamis párhuzam** (', 1)[0]
        elso = [v for k in m.hamis for v in k.versek][:5]
        self.assertGreaterEqual(resz.count(", "), 3, resz)
        self.assertEqual(resz.count(' és '), 1, resz)
        for v in elso:
            self.assertIn(v.vers.kod, resz)
        # a mai „leggyakrabban” mondat változatlanul utána áll
        self.assertIn('mögött leggyakrabban', szoveg.split(resz, 1)[1])

    def test_az_ures_mogott_nev_nem_ad_mondatot(self):
        """A „név” kulcsszó mögött-listája üres: a modell nem sorolja fel, a mondat nem hibás és nem üres."""
        szoveg, m = self._bevezeto(18)
        self.assertNotIn('a „név” mögött', szoveg)
        self.assertIn('a „hív” mögött leggyakrabban', szoveg)
        self.assertNotIn('; .', szoveg)


if __name__ == '__main__':
    unittest.main()
