#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Az ítélet egy helyre: (szótár, strong, ma, helyes) a négy rétegen. Ítéletek: R rossz, J jó, H hiányzik vagy nem
mérhető (mindig bukás), - nem értelmezhető. Tiszta függvények: a rétegszövegeket a mérő adja."""
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import elemzo  # noqa: E402

RETEGEK = ('angol', 'magyar', 'cikk', 'olvaso')
ELEM_SZOTAR = ('SECE',)


class Hely:
    def __init__(self, szotar, strong, ma, helyes):
        self.szotar, self.strong, self.ma, self.helyes = szotar, strong.upper(), ma, helyes
        self.jo = elemzo.normalizal(ma) == elemzo.normalizal(helyes)
        self.ma_hiv = elemzo.cel_hivatkozas(ma)
        self.helyes_hiv = None
        if self.ma_hiv:
            self.helyes_hiv = elemzo.cel_hivatkozas(helyes)
            if not self.helyes_hiv:
                raise ValueError('a `ma` hivatkozás, a `helyes` nem értelmezhető hivatkozásként: %r' % helyes)
        self.helyes_alak = helyes if self.ma_hiv else elemzo.alap_alak(helyes)

    def hiv_kulcsok(self):
        ki = []
        for lista in (self.ma_hiv, self.helyes_hiv):
            ki += lista or []
        return ki


def _darab(hely, szoveg):
    """(ma darab, helyes darab, kétes `ma`, hiba) egy rétegrészen. `szoveg`: str, vagy listás réteg (list)."""
    if isinstance(szoveg, list):
        elemek = [elemzo.normalizal(x) for x in szoveg]
    elif hely.szotar in ELEM_SZOTAR and not hely.ma_hiv:
        elemek = elemzo.sece_elemek(szoveg, hely.strong)
        if elemek is None:
            return 0, 0, 0, 'a szócikkben nincs megfelelő-lista'
    else:
        elemek = None
    if elemek is not None:
        ma, he = elemzo.normalizal(hely.ma), elemzo.normalizal(hely.helyes_alak)
        n_ma = sum(1 for x in elemek if x == ma)
        if not n_ma and any(elemzo.szo_helyek(x, hely.ma) for x in elemek):
            n_ma = 1            # nem pontos listaelem, de ott áll: kétes helyett rossz
        n_he = n_ma if hely.jo else sum(1 for x in elemek if x == he)
        return n_ma, n_he, 0, None
    if hely.ma_hiv:
        hivek = elemzo.hivatkozasok(szoveg)
        n_ma, ketes = elemzo.szamol(hivek, hely.ma_hiv)
        n_he = n_ma if hely.jo else elemzo.szamol(hivek, hely.helyes_hiv, kizart=hely.ma_hiv)[0]
        return n_ma, n_he, ketes, None
    he_helyek = elemzo.szo_helyek(szoveg, hely.helyes_alak)
    ma_helyek = elemzo.szo_helyek(szoveg, hely.ma)
    # egymásba ágyazott alakoknál a rövidebb, a hosszabban belüli találat nem számít
    def benne(x, masik):
        return any(c <= x[0] and x[1] <= d and d - c > x[1] - x[0] for c, d in masik)
    ma_tiszta = [x for x in ma_helyek if not benne(x, he_helyek)]
    he_tiszta = ma_tiszta if hely.jo else [x for x in he_helyek if not benne(x, ma_helyek)]
    return len(ma_tiszta), len(he_tiszta), 0, None


def elvart_darab(hely, nyers):
    """A rögzített állapot nyers rétegében a `ma` és a `helyes` együtt; ha a `ma` nem állt, elég egy `helyes`."""
    if nyers is None:
        return 1
    n_ma, n_he, _k, hiba = _darab(hely, nyers)
    if hiba or not n_ma:
        return 1
    return n_ma if hely.jo else n_ma + n_he


def itel(hely, fo, elvart, mas=None, tanu=None):
    """(ítélet, ok). `fo`: a fő szöveg (amelyben a `helyes` számít); `mas`: további látható szöveg, amelyben a `ma`
    még rossznak számít. `tanu`: a jó helynél a `ma` tanúja ('igen' / 'nem' / 'nincs ilyen vers'); csak az okba kerül."""
    n_ma, n_he, ketes, hiba = _darab(hely, fo)
    n_mas = 0
    if mas:
        m_ma, _h, m_ketes, _e = _darab(hely, mas)
        n_mas, ketes = m_ma, ketes + m_ketes
    if hely.jo:
        if hiba:
            return 'H', hiba
        if not n_ma:
            return 'H', 'a hely nem áll a szövegben'
        if n_ma < elvart:
            return 'H', 'csak %d áll, elvárt %d' % (n_ma, elvart)
        # a szótár olyan verset is idézhet, amelyben a szó maga nem áll: a tanú jelzés, nem ítélet
        return 'J', '%d áll%s' % (n_ma, '' if tanu in (None, 'igen') else '; FIGYELEM, a tanú nem igazolja: ' + tanu)
    if n_ma or n_mas:
        return 'R', '`ma` áll: %d' % (n_ma + n_mas)
    if hiba:
        return 'H', hiba
    if ketes:
        return 'H', 'kétes: ismeretlen könyvű hely a `ma` számaival (%d)' % ketes
    if n_he >= elvart:
        return 'J', '`helyes` %d, elvárt %d' % (n_he, elvart)
    return 'H', 'sem a `ma`, sem elég `helyes` (%d, elvárt %d)' % (n_he, elvart)


def _fo_mas(reteg, nyers_magyar, szotar):
    """A rétegadatból (fő szöveg, másik szöveg)."""
    if 'lista' in reteg:
        return reteg['lista'], None
    if 'hu' in reteg:
        if szotar in ('BDB', 'Thayer'):
            if nyers_magyar is not None:
                return reteg['hu'], reteg['en']
            return reteg['en'], reteg['hu']
        return reteg['hu'] + '\n' + reteg['en'], None
    return reteg['t'], None


def ertekel(hely, alap, mert, tanu):
    """{réteg: (ítélet, ok)}. `alap`: a rögzített állapot rétegei (az elvárt darabszámhoz), `mert`: a mért rétegek,
    `tanu`: {(könyv, fej, vers): 'igen'/'nem'/'nincs ilyen vers'}."""
    nyers_hu = alap['magyar'].get('t')
    nyers_en = alap['angol'].get('t')
    tanu_ma = tanu_eredmeny(hely.ma_hiv, tanu)
    ki = {}
    for nev in RETEGEK:
        r = mert[nev]
        if 'x' in r:
            ki[nev] = ('-', r['x'])
            continue
        if 'h' in r:
            ki[nev] = ('H', r['h'])
            continue
        nyers = nyers_en if nev == 'angol' or nyers_hu is None else nyers_hu
        fo, mas = _fo_mas(r, nyers_hu, hely.szotar)
        ki[nev] = itel(hely, fo, elvart_darab(hely, nyers), mas, tanu_ma if hely.jo else None)
    return ki


def tanu_eredmeny(celok, tanu):
    """A célok (a `helyes` több száma) közül a legkedvezőbb tanúérték; None, ha nem hivatkozás."""
    if not celok:
        return None
    ertekek = [tanu.get(c, 'nincs ilyen vers') for c in celok]
    for e in ('igen', 'nem'):
        if e in ertekek:
            return e
    return 'nincs ilyen vers'


def kornyezet(hely, szoveg, szel=45, max_db=4):
    """A `ma` és a `helyes` talált szövegkörnyezetei a kiíráshoz."""
    if isinstance(szoveg, list):
        return ['lista: ' + ', '.join(szoveg)]
    s = elemzo.normalizal(szoveg)
    helyek = []
    if hely.ma_hiv:
        for h in elemzo.hivatkozasok(szoveg):
            for jel, celok in (('ma', hely.ma_hiv), ('helyes', hely.helyes_hiv)):
                if elemzo.szamol([h], celok)[0]:
                    helyek.append((jel, h.kezd, h.veg))
                    break
    else:
        for jel, alak in (('ma', hely.ma), ('helyes', hely.helyes_alak)):
            helyek += [(jel, i, j) for i, j in elemzo.szo_helyek(szoveg, alak)]
    return ['%s: …%s…' % (jel, s[max(0, i - szel):j + 20]) for jel, i, j in helyek[:max_db]]
