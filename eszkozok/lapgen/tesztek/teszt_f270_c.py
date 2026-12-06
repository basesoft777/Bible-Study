"""F270.C (HF26, HF28, K8): a 4.13–4.14 Károli-szótár hibafajtái kis egységeken és a valódi adaton (lapgenerálás nélkül).

C-1 (HF26) a 4.13 magyar szavai: a motívum szavához nem tartozó Károli-szó kiesik a szólistából;
C-2 (HF28) a rejtett párhuzam sora csak a hiányzó kulcsszavak eredeti szavát nevezi meg;
C-3 (K8) a 4.14 következtető mondata a teljes Károliban kereső olvasó mért találata.

Futtatás: python eszkozok/lapgen/tesztek/futtat.py f270_c
"""
import importlib
import sys
import unittest
from types import SimpleNamespace

import kozos  # noqa: F401  (az útvonalat állítja be)
from lapgen import bemenet
from lapgen.bemenet import karoli_kereso as kereso_be
from lapgen.bemenet import karoli_szo as karoli_be
from lapgen.megjelenites.md import szotari_karoli as MD
from lapgen.szamitas import szocikkek as SZ
from lapgen.szamitas import szotari_karoli as SK
from lapgen.szoveg import Igehely, MotivumId, kiiras

NYELV = importlib.import_module('lapgen.bemenet.nyelv')   # a csomag `nyelv` függvénye eltakarja a modult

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


def _szoveg(lathato):
    return kiiras(lathato).szoveg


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
        """Valódi adat: a HAMART 25 szócsaládja 23-ra szűkül, a „színe” és az „elátkoz” kiesik."""
        elotte, utana = _csaladok('HAMART-001', False), _csaladok('HAMART-001', True)
        self.assertEqual((len(elotte), len(utana)), (25, 23))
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


class C3_Kereses(unittest.TestCase):
    """K8: a 4.14 következtető mondata a teljes Károlin mért keresés."""

    @staticmethod
    def _kicsi():
        versek = {'1Móz 1:1': 'És hívá az Úr nevét.', '1Móz 1:2': 'Hívának őt.', '1Móz 1:3': 'A név és a hívni.',
                  '1Móz 1:4': 'Más szó.'}
        sorok = [_sor('1Móz 1:1', ['H0001'], 'hívá'), _sor('1Móz 1:3', ['H0001'], 'név')]
        sz = _szamolo(sorok, versek=versek)
        # az olvasó keresőtáblája: a „hív” a „hívá” és a „Hívának” alakokból, a „név” a „nevét”-ből
        kereso = {'hív': {'hívá', 'Hívának'}, 'név': {'nevét'}}
        sz._kereso = kereso_be.KeresoIndex(kereso, list(versek.items()), set())
        return sz, sorok

    def test_kulcsszavankent_talalat_motivum_hiany(self):
        sz, sorok = self._kicsi()
        kombo = frozenset({'H0001'})
        ker = sz.kereses(sorok, {kombo: ['hív']})
        (hiv,) = ker.kulcsszavak
        self.assertEqual((hiv.talalat, hiv.motivum, hiv.hiany), (2, 1, 1))   # 1:1 és 1:2; ebből a motívumé 1:1; 1:3 hiány
        self.assertEqual(ker.egyutt, ())
        self.assertTrue(ker.zaro)   # a hiány > 0

    def test_a_szo_maga_is_talalat_es_a_kulcsszo_egyszer_all(self):
        sz, sorok = self._kicsi()
        a, b = frozenset({'H0001'}), frozenset({'H0002'})
        ker = sz.kereses(sorok, {a: ['hív', 'név'], b: ['hív']})
        self.assertEqual([_szoveg(k.kulcsszo) for k in ker.kulcsszavak], ['hív', 'név'])   # a „hív” egyszer (HF125)
        nev = ker.kulcsszavak[1]
        self.assertEqual((nev.talalat, nev.motivum, nev.hiany), (2, 2, 0))   # az „nevét” a szótári alakon, a „név” maga

    def test_index_kotojeles_alak_es_pontos_alak(self):
        """Az olvasó szabálya: a kötőjeles B55-írásmódot a 2 egymás melletti szó kötőjellel összefűzve találja; a
        szó maga (`szo_kis` szerint: kis-nagybetű és írásjel nélkül) a keresőtábla nélkül is találat."""
        index = kereso_be.KeresoIndex({'nekünk': {'Mi-nékünk'}}, [('1Móz 1:1', 'Mi nékünk jó, Úr.'), ('1Móz 1:2', 'Más.')],
                                      {'Mi-nékünk'})
        self.assertEqual(index.versek('nekünk'), {0})
        self.assertEqual(index.versek('ÚR'), {0})
        self.assertEqual(index.versek('nincs'), set())
        self.assertEqual((index.sorszam('1Móz 1:2'), index.sorszam('1Móz 9:9')), (1, None))

    def test_egyutt(self):
        sz, sorok = self._kicsi()
        kombo = frozenset({'H0001'})
        ker = sz.kereses(sorok, {kombo: ['hív', 'név']})
        (egyutt,) = ker.egyutt
        # a „hív” az 1:1-ben és 1:2-ben, a „név” az 1:1-ben (nevét) és az 1:3-ban (név: maga a szó): együtt az 1:1
        self.assertEqual((egyutt.talalat, egyutt.motivum), (1, 1))

    def test_valodi_istentiszt_hiv_legalabb_az_olvaso_szama(self):
        """Valódi adat: az olvasó-szerver „hív”-ra 257, „név”-re 879, „segítségül”-re 67 verset ad; a mi mérésünk
        nagyobb vagy egyenlő (az olvasó a 9 párosítatlan újszövetségi könyvben nem keres)."""
        sz, sorok = _valodi('ISTENTISZT-001')
        kulcs = {k: v for k, v in sz.kulcsszavak(sorok).items() if v}
        ker = sz.kereses(sorok, kulcs)
        szamok = {_szoveg(k.kulcsszo): k for k in ker.kulcsszavak}
        self.assertEqual(list(szamok), ['hív', 'segítségül', 'név'])
        self.assertGreaterEqual(szamok['hív'].talalat, 257)
        self.assertGreaterEqual(szamok['név'].talalat, 879)
        self.assertGreaterEqual(szamok['segítségül'].talalat, 67)
        for k in ker.kulcsszavak:
            self.assertLessEqual(k.motivum, k.talalat)
        self.assertTrue(ker.zaro)

    def test_valodi_hamart_egy_vagy_ketto(self):
        sz, sorok = _valodi('HAMART-001')
        kulcs = {k: v for k, v in sz.kulcsszavak(sorok).items() if v}
        ker = sz.kereses(sorok, kulcs)
        szamok = {_szoveg(k.kulcsszo): k for k in ker.kulcsszavak}
        self.assertGreaterEqual(szamok['föld'].talalat, 2474)
        self.assertGreaterEqual(szamok['átkoz'].talalat, 79)
        self.assertEqual(ker.egyutt, ())   # egy-egy kulcsszavas kombinációk


class _Ny:
    """Kézi nyelv: a megjelenítő által kért sablonkulcsot és paramétereit adja vissza."""
    def s(self, kulcs, **parameterek):
        return (kulcs, parameterek)


def _kulcsok(mondatok):
    return [m[0] for m in mondatok]


class C3_Mondatagak(unittest.TestCase):
    def test_egy_kulcsszo_hiany_nelkul_megbizhato(self):
        ker = SK.Kereses((SK.KulcsKereses('x', 10, 8, 0),), (), False)
        self.assertEqual(_kulcsok(MD._kereses_mondatok(_Ny(), ker)), ['s4.p14.kov.egy', 's4.p14.kov.megbizhato'])

    def test_egy_kulcsszo_hiannyal_zaro(self):
        ker = SK.Kereses((SK.KulcsKereses('x', 10, 8, 2),), (), True)
        mondatok = MD._kereses_mondatok(_Ny(), ker)
        self.assertEqual(_kulcsok(mondatok), ['s4.p14.kov.egy.hiany', 's4.p14.kov.zaro'])
        self.assertEqual(mondatok[0][1]['hiany'], 2)

    def test_tobb_kulcsszo_elemek_es_egyutt(self):
        ker = SK.Kereses((SK.KulcsKereses('x', 100, 20, 0), SK.KulcsKereses('y', 30, 20, 3)),
                         (SK.EgyuttKereses(('x', 'y'), 25, 17),), True)
        mondatok = MD._kereses_mondatok(_Ny(), ker)
        self.assertEqual(_kulcsok(mondatok), ['s4.p14.kov.tobb', 's4.p14.kov.zaro'])
        elemek = mondatok[0][1]['elemek']
        self.assertEqual(_kulcsok(elemek), ['s4.p14.kov.elem', 's4.p14.kov.elem.hiany', 's4.p14.kov.egyutt'])
        self.assertEqual(elemek[2][1]['talalat'], 25)

    def test_zaro_feltetel(self):
        """A záró mondat: valamelyik kulcsszónál talalat − motivum > motivum, vagy hiany > 0 (a mérő adja)."""
        sz, sorok = C3_Kereses._kicsi()
        kombo = frozenset({'H0001'})
        # a „név” az 1:1-ben és az 1:3-ban áll, mindkettő a motívum helye, hiány nincs: nem záró
        ker = sz.kereses(sorok, {kombo: ['név']})
        self.assertEqual((ker.kulcsszavak[0].talalat, ker.kulcsszavak[0].motivum, ker.kulcsszavak[0].hiany),
                         (2, 2, 0))
        self.assertFalse(ker.zaro)
        # a „hív” 2 találatából 1 a motívumé: talalat − motivum (1) nem nagyobb a motivumnál (1), de hiány van: záró
        self.assertTrue(sz.kereses(sorok, {kombo: ['hív']}).zaro)

    def test_valodi_mondat_istentiszt(self):
        """A kész mondat a valódi ISTENTISZT-modellből, a sablontáblával renderelve."""
        b = bemenet.Bemenet(kozos.GYOKER)
        ny = NYELV.nyelv(b)
        p = SK.szamit(SZ.forrasok(b, MotivumId('ISTENTISZT-001')), MotivumId('ISTENTISZT-001')).parhuzam
        szoveg = _szoveg(ny.s('s4.mondatok', mondatok=tuple(MD._kereses_mondatok(ny, p.kereses))))
        self.assertIn('a „hív” 257 versben áll, ebből 14 a motívum helye', szoveg)
        self.assertIn('és a motívum 6 olyan helyén nem áll, ahol az eredeti szó igen', szoveg)
        self.assertIn('a „név” 879 versben áll, ebből 20 a motívum helye;', szoveg)
        self.assertTrue(szoveg.endswith('nem a magyar fordítás alapján.'))


if __name__ == '__main__':
    unittest.main()
