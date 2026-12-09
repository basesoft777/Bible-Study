"""F280, 2. sor (G2 + G3 (A)): a névelő és a 4.x hivatkozás (DT1120; a `naplok/F280_MINTAIV.md` 2.1–2.7 pontja). A
hivatkozó mondat a nyelvi részt nevezi meg (a 4. szakasz számozása nyelvrészenként 1-től marad), a kitöltött mondat a
jóváhagyott szöveg betűre. A csak görög szavú változatok a héber egynyelvű változat szimmetrikus cseréi (a mintaív
csak a hébert adja; jóváhagyásra az integrátornak).

Futtatás: python eszkozok/lapgen/tesztek/teszt_f280_g2.py
"""
import sys
import types
import unittest
from unittest import mock

import kozos  # noqa: F401  (az útvonalat állítja be)
from lapgen import bemenet, konfig
from lapgen.megjelenites.md import dontesi_ut as DU
from lapgen.megjelenites.md import szocikkek as SM
from lapgen.megjelenites.md.iro import MEGJEGYZES, Lapiro
from lapgen.szamitas.szocikkek import KOZOS, Nyelv, pont_horgony
from lapgen.szoveg import Kezi, MotivumId, Strong, kiiras, proza

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

_B = bemenet.Bemenet(kozos.GYOKER)
_NY = bemenet.nyelv(_B)
H, G = Nyelv.HEBER.value, Nyelv.GOROG.value


def P(x):
    return proza(Kezi(x, 'teszt'))


def szoveg(lathato):
    return kiiras(lathato).szoveg


def sorok(iro):
    return [''.join(s.szoveg[k:v] for k, v, f in s.tartomanyok if f != MEGJEGYZES) for s in iro.kesz()]


def keret(pontok):
    """Álkeret: a `(nyelv, pont) -> lapon álló szám` térkép; a szakaszsorszám mindenhol 9 (a Hatástörténet)."""
    return types.SimpleNamespace(ny=_NY, pontok=pontok, rend=types.SimpleNamespace(sorszam=lambda az: 9))


KERET_MIND = keret({(H, 1): 1, (H, 2): 2, (H, 6): 5, (H, 8): 7, (G, 1): 1, (G, 2): 2, (KOZOS, 9): 9})
KERET_HEBER = keret({(H, 1): 1, (H, 2): 2, (H, 6): 5, (H, 8): 7})
KERET_GOROG = keret({(G, 1): 1, (G, 2): 2, (G, 6): 5})


def szo(strong):
    return types.SimpleNamespace(strong=Strong(strong))


def modell(*strongok, nyelvek=(Nyelv.HEBER, Nyelv.GOROG)):
    return types.SimpleNamespace(szavak=tuple(szo(s) for s in strongok), attekintes=(),
                                 nyelvek=tuple(types.SimpleNamespace(nyelv=n) for n in nyelvek))


class Bevezeto(unittest.TestCase):
    """2.2 `s4.bevezeto`: a szótári jelentések pontja nyelvi részenként, a saját horgonyával."""

    def _mondat(self, m, k):
        with mock.patch.object(SM, 'szo_iras', lambda ny, sz: P(sz.strong.kod)):
            return szoveg(SM._bevezeto(_NY, m, 4, k))

    def test_ket_nyelv(self):
        t = self._mondat(modell('H7121', 'G1941'), KERET_MIND)
        self.assertTrue(t.endswith('A szavak szótári jelentéseit a héber rész [4.2. pontja](#szotari-heber-2) és a '
                                   'görög rész [4.2. pontja](#szotari-gorog-2) tárgyalja részletesen, elsősorban '
                                   'héberül a BDB, görögül a Thayer alapján.'), t)

    def test_heber_egynyelvu(self):
        t = self._mondat(modell('H7121'), KERET_HEBER)
        self.assertTrue(t.endswith('A szavak szótári jelentéseit a héber rész [4.2. pontja](#szotari-heber-2) '
                                   'tárgyalja részletesen, elsősorban a BDB alapján.'), t)

    def test_gorog_egynyelvu_szimmetrikus(self):
        t = self._mondat(modell('G1941'), KERET_GOROG)
        self.assertTrue(t.endswith('A szavak szótári jelentéseit a görög rész [4.2. pontja](#szotari-gorog-2) '
                                   'tárgyalja részletesen, elsősorban a Thayer alapján.'), t)


class Attekintes(unittest.TestCase):
    """2.3 `s4.att.bevezeto` és 2.4 `s4.att.labjegyzet`, `.hiany`."""

    def _sorok(self, m, k):
        iro = Lapiro()
        SM._attekintes(iro, _NY, 4, m, k)
        return sorok(iro)

    def test_bevezeto_ket_nyelv_szam_nelkul(self):
        s = ' '.join(self._sorok(modell('H7121', 'G1941'), KERET_MIND))
        self.assertIn('A részletek a görög és a héber rész pontjaiban olvashatók.', s)
        self.assertNotIn('4.1–', s)

    def test_bevezeto_heber(self):
        s = ' '.join(self._sorok(modell('H7121', nyelvek=(Nyelv.HEBER,)), KERET_HEBER))
        self.assertIn('A részletek a héber rész pontjaiban olvashatók.', s)

    def test_bevezeto_ket_nyelvresz_csak_heber_szo(self):
        # a valós modell mindkét nyelvrészt hordozza, szavak nélkül is (pl. TEREMT-002, csak héber)
        s = ' '.join(self._sorok(modell('H7121', nyelvek=(Nyelv.HEBER, Nyelv.GOROG)), KERET_HEBER))
        self.assertIn('A részletek a héber rész pontjaiban olvashatók.', s)
        self.assertNotIn('görög', s.split('A részletek')[1].split('.')[0])

    def test_bevezeto_gorog_szimmetrikus(self):
        s = ' '.join(self._sorok(modell('G1941', nyelvek=(Nyelv.GOROG,)), KERET_GOROG))
        self.assertIn('A részletek a görög rész pontjaiban olvashatók.', s)

    def test_labjegyzet_heber_resz(self):
        s = ' '.join(self._sorok(modell('H7121', 'G1941'), KERET_MIND))
        self.assertIn('A szavak társulását valamennyi ószövetségi előfordulásuk alapján a héber rész '
                      '[4.5. pontja](#szotari-heber-6) mutatja; a motívumhoz tartozó versek görög szavait a 9. '
                      'szakasz (', s)
        self.assertIn(') ismerteti. Ezért a két adat eltérhet.*', s)

    def test_labjegyzet_hiany_ag(self):
        m = modell('H7121', 'G1941')
        m.attekintes = (types.SimpleNamespace(tars=None, jelentes=types.SimpleNamespace(magyar=None), szo=m.szavak[0],
                                              helyek=3),)
        with mock.patch.object(SM, 'szo_iras', lambda ny, sz: P('x')):
            s = ' '.join(self._sorok(m, KERET_MIND))
        self.assertIn('alapján a héber rész [4.5. pontja](#szotari-heber-6) mutatja;', s)
        self.assertIn('A gondolatjel azt jelzi', s)

    def test_labjegyzet_gorog_szimmetrikus(self):
        s = ' '.join(self._sorok(modell('G1941', nyelvek=(Nyelv.GOROG,)), KERET_GOROG))
        self.assertIn('alapján a görög rész [4.5. pontja](#szotari-gorog-6) mutatja;', s)


class Szocikkek(unittest.TestCase):
    def test_2_5_osz_rokon(self):
        mondat = szoveg(_NY.s('s9.osz.rokon', sz=4, p=7, horgony=pont_horgony(H, konfig.PONT_NYELVI_HATTER)))
        self.assertEqual(mondat, 'A héber szavak rokon nyelvi hátteréről a BDB-szótár alapján a héber rész '
                                 '[4.7. pontja](#szotari-heber-8) szól.')

    def test_2_6_melleklet_mind_szamsemleges(self):
        k = types.SimpleNamespace(motivum=MotivumId('HAMART-001'))
        for n in (2, 51, 246):
            ok = types.SimpleNamespace(versszam=n, peldak=())
            with mock.patch.object(DU, '_melleklet_horgony', lambda ny, o: pont_horgony(H, 1)):
                (t,) = DU._csoport_torzs(_NY, ok, k)
            t = szoveg(t)
            self.assertIn('A csoport minden verse a <a href="HAMART-001_KIZARASOK.md#szotari-heber-1">kizárt helyek '
                          'mellékletében</a> áll.', t)
            self.assertNotIn(str(n), t)
        with self.assertRaises(Exception):
            _NY.s('d13.melleklet.mind', n=2, motivum=k.motivum, horgony=pont_horgony(H, 1))

    def test_2_7_to_szerint(self):
        to = types.SimpleNamespace(alak=P('עָצַב'), kiejtes=P('ácav'), strong=Strong('H6087'))
        elo = _NY.s('s4.p8.rokon.nem_azonositott')
        r = types.SimpleNamespace(szo=to, jelentes=None, sorok=(), hiany=SM.Hiany.NEM_AZONOSITOTT, to=to,
                                  to_sorok=(1,))
        iro = Lapiro()
        with mock.patch.object(SM, '_rokon_cellak', lambda ny, cim, sor: (P('a'), P('b'), P('c'), P('d'))):
            SM._rokon_tabla(iro, _NY, (r,))
        cella = next(s for s in sorok(iro) if 'Az עָצַב' in s)
        self.assertIn('Ez a szócikk nem közöl azonosítható BDB-adatot a szó rokon nyelvi alakjairól. Az עָצַב '
                      '(ácav) ige szócikke szerint:', cella)
        self.assertNotIn('.;', cella)
        self.assertNotIn('; a ', cella)
        self.assertEqual(szoveg(elo), 'Ez a szócikk nem közöl azonosítható BDB-adatot a szó rokon nyelvi '
                                      'alakjairól.')


class Kizart(unittest.TestCase):
    def test_2_1_teljesseg_nevelovel(self):
        self.assertEqual(szoveg(_NY.s('k3.miert.teljesseg')), 'A motívum szavainak teljes bibliai keresése')


if __name__ == '__main__':
    unittest.main()
