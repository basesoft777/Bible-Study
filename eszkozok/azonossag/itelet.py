#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Az ítélet egy helyre: (szótár, strong, ma, helyes) a négy rétegen. Ítéletek: R rossz, J jó, H hiányzik vagy nem
mérhető (mindig bukás), - nem értelmezhető. Tiszta függvények: a rétegszövegeket a mérő adja."""
import copy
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
    """(ma darab, helyes darab, kétes `ma`, hiba) egy rétegrészen. `szoveg`: str, lista (listás réteg), vagy tuple
    (ugyanannak a tartalomnak több kiírása, pl. kártya és teljes szöveg: a darabszám a legnagyobb, nem az összeg)."""
    if isinstance(szoveg, tuple):
        e = [_darab(hely, x) for x in szoveg if x.strip()] or [_darab(hely, '')]
        jok = [x for x in e if not x[3]]
        if not jok:
            return e[0]
        return max(x[0] for x in jok), max(x[1] for x in jok), max(x[2] for x in jok), None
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
        ketes = 0 if n_ma or hely.jo else sum(1 for x in elemek if x != he and _reszben(x, ma, he))
        return n_ma, n_he, ketes, None
    if hely.ma_hiv:
        hivek = elemzo.hivatkozasok(szoveg)
        n_ma, ketes = elemzo.szamol(hivek, hely.ma_hiv)
        n_he = n_ma if hely.jo else elemzo.szamol(hivek, hely.helyes_hiv, kizart=hely.ma_hiv, helyes=True)[0]
        return n_ma, n_he, ketes, None
    he_helyek = elemzo.szo_helyek(szoveg, hely.helyes_alak)
    ma_helyek = elemzo.szo_helyek(szoveg, hely.ma)

    # egymásba ágyazott alakoknál a rövidebb, a hosszabban belüli találat nem számít
    def benne(x, masik):
        return any(c <= x[0] and x[1] <= d and d - c > x[1] - x[0] for c, d in masik)
    ma_tiszta = [x for x in ma_helyek if not benne(x, he_helyek)]
    he_tiszta = ma_tiszta if hely.jo else [x for x in he_helyek if not benne(x, ma_helyek)]
    ketes = 0
    if not ma_tiszta and not hely.jo:
        ketes = int(_reszben(elemzo.normalizal(szoveg), elemzo.normalizal(hely.ma),
                             elemzo.normalizal(hely.helyes_alak)))
    return len(ma_tiszta), len(he_tiszta), ketes, None


def _reszben(szoveg, ma, helyes):
    """Áll-e a (legalább 4 karakteres) `ma` szó részeként vagy más kis/nagybetűvel, a `helyes` találatain kívül."""
    ma = ma.rstrip('….').casefold()
    if len(ma) < 4:
        return False
    s, he = szoveg.casefold(), helyes.casefold()
    s = s.replace(he, ' ') if ma in he else s
    return ma in s


def elvart_darab(hely, nyers, masik=None):
    """A rögzített állapot nyers rétegében a `ma` és a `helyes` együtt; ha a `ma` ott nem állt, a másik nyelv nyers
    rétege (`masik`) adja meg, hány helynek kell látszania; ha ott sem állt, elég egy `helyes`."""
    for szoveg in (nyers, masik):
        if szoveg is None:
            continue
        n_ma, n_he, _k, hiba = _darab(hely, szoveg)
        if n_ma and not hiba:
            return n_ma if hely.jo else n_ma + n_he
    return 1


def ma_nem_allt(hely, alap):
    """Igaz, ha a rossz hely `ma` alakja az alapállapot egyik nyers rétegében sem áll (kétesként sem)."""
    if hely.jo:
        return False
    ertekek = [_darab(hely, alap[n]['t']) for n in ('angol', 'magyar') if 't' in alap[n]]
    return bool(ertekek) and not any(e[0] or e[2] for e in ertekek)


KAROLI_HIBA = {'R': 'a cikk száma a Károliban más vers (jelölés nélküli héber szám, vagy rossz Károli-szám)',
               'H': 'a héber szám Károli-párja nem ismert: a tábla cellája üres vagy vitatott, és a vers szövege nem dönt'}


def szam_hiba(hiv, celok, hivek, karoli=None):
    """A cikk Károli-számozású. `hiv`: (könyv, fej, vers) héber számmal; `celok`: a Károli-számai {(fej, vers)}
    (`meres.Fa.karoli_szamai`); üres: a pár nem ismert; None: nincs eltérő számozás (Újszövetség). `karoli`: ugyanez a
    szócikk többi helyére, a másik kiadás számaihoz.
    'R', ha a cikk más számot ír (a héber számot jelölés nélkül, vagy jelöléssel rossz Károli-számot); 'H', ha a pár nem
    ismert, és a hely a cikkben áll; None: rendben. A szócikk szava önmagában nem igazol számot: eltolt számozású
    fejezetben mindkét versben állhat."""
    helyek = [h for h in hivek if h.konyv == hiv[0] and
              (tuple(hiv[1:]) in h.eredeti if h.eredeti else (h.fej, h.vers) == tuple(hiv[1:]))]
    masik = [kiadas_hiba(h, karoli) for h in helyek if h.kiadas is not None]
    hibak = set(masik)
    fo = [h for h in helyek if h.kiadas is None]
    if celok is not None and fo:
        if not celok:
            hibak.add('H')
        elif {(h.fej, h.vers) for h in fo} - set(celok):
            # ha a mellette idézett másik kiadás száma a jó Károli-szám, a hely vegyes, nem rossz
            parja = {(h.fej, h.vers) for h in hivek if h.kiadas and h.kiadas[:3] == tuple(hiv)}
            hibak.add('H' if parja & set(celok) else 'R')
    return 'R' if 'R' in hibak else 'H' if 'H' in hibak else None


def kiadas_hiba(h, karoli):
    """A „van d. H.” utáni szám nem héber számozású: Károli-számként mérendő, a mellette álló fő hivatkozás Károli-párja
    szerint. None, ha a két idézett szám egyike a Károli-szám; 'R', ha egyik sem; 'H', ha nem dönthető el."""
    celok = (karoli or {}).get(h.kiadas[:3]) if h.kiadas else None
    if not celok:
        return 'H'
    return None if {(h.fej, h.vers), h.kiadas[3:]} & set(celok) else 'R'


def karoli_hiba(hely, szoveg, karoli):
    """`szam_hiba` a `helyes` helyre; a `helyes` „(Károli f:v)” része felülírja a forrást. `karoli`: {(könyv, fej, vers)
    héber: {(fej, vers) a Károliban}}."""
    if hely.szotar != 'BDB' or not hely.helyes_hiv:
        return None
    hiv = tuple(hely.helyes_hiv[0])
    celok = {(f, v) for _k, f, v in hely.helyes_hiv[1:]} or (karoli or {}).get(hiv)
    return szam_hiba(hiv, celok, elemzo.hivatkozasok(szoveg), karoli)


def karoli_alakkal(hely, karoli):
    """A hely másolata, amelynek a `helyes`-e a Károli-számaival is egyezik (a jó helyé is, ott a `ma` ugyanaz)."""
    if hely.szotar != 'BDB' or not hely.helyes_hiv:
        return hely
    konyv = hely.helyes_hiv[0][0]
    uj = copy.copy(hely)
    uj.helyes_hiv = hely.helyes_hiv + [(konyv,) + c for c in sorted((karoli or {}).get(tuple(hely.helyes_hiv[0])) or ())
                                       if (konyv,) + c not in map(tuple, hely.helyes_hiv)]
    if hely.jo:
        uj.ma_hiv = uj.helyes_hiv
    return uj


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
        return 'H', 'kétes: a `ma` bizonytalan alakban vagy helyen állhat (%d)' % ketes
    if n_he >= elvart:
        return 'J', '`helyes` %d, elvárt %d' % (n_he, elvart)
    return 'H', 'sem a `ma`, sem elég `helyes` (%d, elvárt %d)' % (n_he, elvart)


def _fo_mas(reteg, nyers_magyar, szotar):
    """A rétegadatból (fő szöveg, másik szöveg)."""
    if 'lista' in reteg:
        return reteg['lista'], None
    if 'hu' in reteg:
        hu = (reteg['hu'], reteg.get('teljes', ''))
        if szotar in ('BDB', 'Thayer'):
            if nyers_magyar is not None:
                return hu, reteg['en']
            return reteg['en'], hu
        return '\n'.join(hu + (reteg['en'],)), None
    return reteg['t'], None


def ertekel(hely, alap, mert, tanu, karoli=None):
    """{réteg: (ítélet, ok)}. `alap`: a rögzített állapot rétegei (az elvárt darabszámhoz), `mert`: a mért rétegek,
    `tanu`: {(könyv, fej, vers): 'igen'/'nem'/'nincs ilyen vers'}, `karoli`: lásd `szam_hiba`."""
    nyers_hu = alap['magyar'].get('t')
    nyers_en = alap['angol'].get('t')
    tanu_ma = tanu_eredmeny(hely.ma_hiv, tanu)
    elirt = ma_nem_allt(hely, alap)
    ki = {}
    for nev in RETEGEK:
        r = mert[nev]
        if 'x' in r:
            ki[nev] = ('-', r['x'])
            continue
        if elirt:
            ki[nev] = ('H', 'a `ma` az alapállapotban sem állt: elírás?')
            continue
        if 'h' in r:
            ki[nev] = ('H', r['h'])
            continue
        nyers, masik = (nyers_en, nyers_hu) if nev == 'angol' or nyers_hu is None else (nyers_hu, nyers_en)
        fo, mas = _fo_mas(r, nyers_hu, hely.szotar)
        # a megfelelő-listát a lapgenerátor ismétlés nélkül írja ki: a kétszer álló elem egyszer várt
        elvart = 1 if 'lista' in r else elvart_darab(hely, nyers, masik)
        # a cikkben a `helyes` Károli-száma is jó alak (a héber számot jelölés nélkül a `karoli_hiba` fogja meg)
        celhely = karoli_alakkal(hely, karoli) if nev == 'cikk' else hely
        ki[nev] = itel(celhely, fo, elvart, mas, tanu_ma if hely.jo else None)
        if nev == 'cikk' and 't' in r and ki[nev][0] != 'R':
            jel = karoli_hiba(hely, r['t'], karoli)
            if jel:
                ki[nev] = (jel, KAROLI_HIBA[jel])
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
