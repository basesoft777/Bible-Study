#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""A `--negy-szam` mód: a KI23.1 beolvasztási naplójának értelmezése, visszajátszása és a helyek ítélete.

A megfeleltetés (a napló formája, tábla -> szótár és nyelv) itt van egy helyen.
"""
import collections
import os
import re
import subprocess
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import elemzo  # noqa: E402

NAPLO_MAPPA = 'naplok/BEOLVASZTAS'
NAPLO_CIM = '# BEOLVASZTÁSI NAPLÓ'
NAPLO_OSZLOPOK = ('azon', 'lanc', 'fajta', 'tabla', 'kulcs', 'mezo', 'pozicio', 'regi', 'uj', 'ok', 'tanuk', 'indok',
                  'proveniencia', 'vonatkozik')
FAJTAK = ('csere', 'visszavonas', 'szarmaztatott')
FORDITASOK = 'adat/forditasok.tsv'
# (tábla, mező) -> (szótár vagy None = a kulcs `szotar` mezője, nyelv, a Strong kulcsoszlopa)
TABLAK = {
    ('adat/bdb_szakaszok.tsv', 'szoveg'): ('BDB', 'angol', 'strong'),
    ('adat/bdb_szakaszok.tsv', 'jel'): ('BDB', 'angol', 'strong'),
    ('adat/bdb_szakasz_hu.tsv', 'szoveg_hu'): ('BDB', 'magyar', 'strong'),
    ('adat/thayer_szakaszok.tsv', 'szoveg'): ('Thayer', 'angol', 'strong'),
    ('adat/thayer_szakaszok.tsv', 'jel'): ('Thayer', 'angol', 'strong'),
    (FORDITASOK, 'forditas_hu'): (None, 'magyar', 'strong'),
    ('konkordancia/SECE_G_teljes.tsv', 'Teljes_szocikk'): ('SECE', 'angol', 'Strong_padded'),
    ('konkordancia/SECE_H_teljes.tsv', 'Teljes_szocikk'): ('SECE', 'angol', 'Strong_padded'),
    ('konkordancia/LSJ_teljes.tsv', 'Teljes_szocikk'): ('LSJ', 'angol', 'Strong_padded'),
}


class NaploHiba(Exception):
    pass


def kulcs_bont(kulcs):
    ki = {}
    for resz in (kulcs or '').split('|'):
        oszlop, jel, ertek = resz.partition('=')
        if not jel or not oszlop or oszlop in ki:
            raise NaploHiba('hibás kulcs: %r' % kulcs)
        ki[oszlop] = ertek
    return ki


def naplo_olvas(ut, lanc):
    """(alap, sorok) egy naplófájlból; minden alaki hiba NaploHiba."""
    with open(ut, encoding='utf-8-sig', newline='') as f:
        sorok = [x.rstrip('\r') for x in f.read().split('\n')]
    if not sorok or not sorok[0].startswith(NAPLO_CIM):
        raise NaploHiba('%s: nem beolvasztási napló' % ut)
    mezok = dict(x.split('=', 1) for x in sorok[0].split(' | ')[1:] if '=' in x)
    if not re.fullmatch(r'[0-9a-f]{40}', mezok.get('alap', '')):
        raise NaploHiba('%s: az első sorban nincs teljes `alap` commit' % ut)
    adat = [x for x in sorok[1:] if x and not x.startswith('#')]
    if not adat or tuple(adat[0].split('\t')) != NAPLO_OSZLOPOK:
        raise NaploHiba('%s: hibás fejléc' % ut)
    ki = []
    for n, x in enumerate(adat[1:], 1):
        m = x.split('\t')
        if len(m) != len(NAPLO_OSZLOPOK):
            raise NaploHiba('%s: a %d. sor mezőszáma hibás' % (ut, n))
        r = dict(zip(NAPLO_OSZLOPOK, m))
        if r['fajta'] not in FAJTAK:
            raise NaploHiba('%s: %s: ismeretlen fajta: %r' % (ut, r['azon'], r['fajta']))
        if r['lanc'] != lanc or mezok.get('lanc') != lanc:
            raise NaploHiba('%s: %s: a lánc nem %r' % (ut, r['azon'], lanc))
        if not r['pozicio'].isdigit():
            raise NaploHiba('%s: %s: hibás pozíció' % (ut, r['azon']))
        kulcs_bont(r['kulcs'])
        ki.append(r)
    return mezok['alap'], ki


class Tabla:
    def __init__(self, szoveg, nev):
        self.fej, self.sorok = None, []
        for x in szoveg.lstrip('\ufeff').split('\n'):
            x = x.rstrip('\r')
            if not x or x.startswith('#'):
                continue
            if self.fej is None:
                self.fej = x.split('\t')
            else:
                self.sorok.append(x.split('\t'))
        if self.fej is None:
            raise NaploHiba('%s: nincs fejléc' % nev)
        self.nev, self._ix = nev, {}

    def keres(self, kulcs):
        oszlopok = tuple(sorted(kulcs))
        if any(o not in self.fej for o in oszlopok):
            raise NaploHiba('%s: ismeretlen kulcsoszlop: %s' % (self.nev, ', '.join(oszlopok)))
        if oszlopok not in self._ix:
            d = collections.defaultdict(list)
            hely = [self.fej.index(o) for o in oszlopok]
            for i, s in enumerate(self.sorok):
                d[tuple(s[j] if j < len(s) else None for j in hely)].append(i)
            self._ix[oszlopok] = d
        t = self._ix[oszlopok].get(tuple(kulcs[o] for o in oszlopok), [])
        if len(t) != 1:
            raise NaploHiba('%s: a kulcs %d sorra illik: %r' % (self.nev, len(t), kulcs))
        return t[0]

    def cella(self, i, mezo):
        if mezo not in self.fej or self.fej.index(mezo) >= len(self.sorok[i]):
            raise NaploHiba('%s: nincs `%s` mező' % (self.nev, mezo))
        return self.sorok[i][self.fej.index(mezo)]


def git_olvaso(gyoker, sha):
    cache = {}

    def olvas(rel):
        if rel not in cache:
            r = subprocess.run(['git', '-C', gyoker, 'show', '%s:%s' % (sha, rel)], capture_output=True)
            if r.returncode:
                raise NaploHiba('git show %s:%s: %s' % (sha[:9], rel, r.stderr.decode('utf-8', 'replace').strip()))
            cache[rel] = r.stdout.decode('utf-8-sig')
        return cache[rel]
    return olvas


class Cella:
    """Egy cella visszajátszása: a mai szöveg és a módosított szakaszok (kezd, veg, eredeti szöveg, csere-azonosítók)."""

    def __init__(self, szoveg):
        self.alap = self.szoveg = szoveg
        self.csoportok = []

    def lep(self, p, regi, uj, azon):
        if self.szoveg[p:p + len(regi)] != regi:
            raise NaploHiba('%s: a %d. karakternél nem a `regi` áll' % (azon, p))
        veg = p + len(regi)
        erintett = [g for g in self.csoportok if g[0] <= veg and p <= g[1]]
        kezd = min([p] + [g[0] for g in erintett])
        vege = max([veg] + [g[1] for g in erintett])
        eredeti, i = [], kezd
        for g in sorted(erintett):
            eredeti.append(self.szoveg[i:g[0]])
            eredeti.append(g[2])
            i = g[1]
        eredeti.append(self.szoveg[i:vege])
        azonok = [a for g in erintett for a in g[3]] + ([azon] if azon else [])
        d = len(uj) - len(regi)
        tobbi = [[g[0] + d, g[1] + d, g[2], g[3]] if g[0] > vege else g for g in self.csoportok if g not in erintett]
        self.csoportok = tobbi + [[kezd, vege + d, ''.join(eredeti), azonok]]
        self.szoveg = self.szoveg[:p] + uj + self.szoveg[veg:]

    def alakok(self, g, kor=2):
        """(előtte-alak, utána-alak): a módosított szakasz egész szavakra, két oldalt `kor` szóval bővítve, amíg az
        utána-alak a mai, az előtte-alak az alap-cellában egyértelmű. A keret szövege a végállapoté."""
        s, a, b = self.szoveg, g[0], g[1]
        while True:
            i, j = a, b
            while i > 0 and not s[i - 1].isspace():
                i -= 1
            while j < len(s) and not s[j].isspace():
                j += 1
            for _ in range(kor):
                while i > 0 and s[i - 1].isspace():
                    i -= 1
                while i > 0 and not s[i - 1].isspace():
                    i -= 1
                while j < len(s) and s[j].isspace():
                    j += 1
                while j < len(s) and not s[j].isspace():
                    j += 1
            utana = s[i:j]
            elotte = s[i:a] + g[2] + s[b:j]
            if (i == 0 and j == len(s)) or (s.count(utana) == 1 and self.alap.count(elotte) <= 1):
                return elotte, utana
            kor += 1


def megjelenitett(szoveg):
    """Összevetéshez: NFC, irányjelek, jelölés nélkül, egyszeres szóközökkel."""
    s = re.sub(r'<[^>]+>', '', szoveg)
    return elemzo.normalizal(re.sub(r'[*`_^]', '', s))


def _benne(keret, szoveg):
    """Az alak egész szavakként áll-e (mindkét oldalon megjelenített alakban)."""
    k, s = megjelenitett(keret), megjelenitett(szoveg)
    return bool(k) and re.search(r'(?<![^\s])%s(?![^\s])' % re.escape(k), s) is not None


def keret_itelet(elotte, utana, szoveg):
    """J: az utána-alak áll, az előtte-alak nem; R: az előtte-alak áll; H: egyik sem."""
    if megjelenitett(elotte) == megjelenitett(utana):
        return 'H', 'a csere a megjelenített alakban nem látszik'
    e, u = _benne(elotte, szoveg), _benne(utana, szoveg)
    if e:
        return 'R', 'az előtte-alak áll: %r' % elotte
    if u:
        return 'J', ''
    return 'H', 'egyik alak sem található: %r / %r' % (elotte, utana)


def hiv_valtozas(cella_alap, cella_veg, g):
    """A csoport által eltávolított és hozzáadott hivatkozások (halmaz)."""
    a, b, eredeti = g[0], g[1], g[2]
    elotte = cella_veg[:a] + eredeti + cella_veg[b:]

    def helyek(s):
        return collections.Counter((h.konyv, h.fej, h.vers) for h in elemzo.hivatkozasok(s) if h.konyv)
    x, y = helyek(elotte), helyek(cella_veg)
    return set((x - y)), set((y - x))


def hiv_itelet(levett, uj, varhato, szoveg):
    """A hivatkozást változtató csere a megjelenített szövegben, a végállapot nyers rétegéből várt darabszámokkal."""
    hivek = elemzo.hivatkozasok(szoveg)
    vart = elemzo.hivatkozasok(varhato)
    for c in levett:
        n, ketes = elemzo.szamol(hivek, [c])
        if n > elemzo.szamol(vart, [c])[0]:
            return 'R', 'a régi hivatkozás %s %d:%d még áll' % c
        if ketes:
            return 'H', 'kétes: ismeretlen könyvű %d:%d' % c[1:]
    for c in uj:
        if elemzo.szamol(hivek, [c])[0] < elemzo.szamol(vart, [c])[0]:
            return 'H', 'az új hivatkozás %s %d:%d nem áll' % c
    return 'J', ''


class Hely:
    def __init__(self, azon, szotar, strong, nyelv, tabla, mezo, kulcs, cella, csoport):
        self.azon, self.szotar, self.strong, self.nyelv = azon, szotar, strong, nyelv
        self.tabla, self.mezo, self.kulcs, self.cella, self.csoport = tabla, mezo, kulcs, cella, csoport


def helyek(sorok, olvaso):
    """A napló élő csere-sorai helyekként (a visszavont kimarad, a származtatott nem hely) a visszajátszás után, és a
    cellák: ({(tábla, sorindex, mező): Cella}, [Hely], tábláк)."""
    visszavont = {r['vonatkozik'] for r in sorok if r['fajta'] == 'visszavonas'}
    azonok = {r['azon'] for r in sorok if r['fajta'] == 'csere'}
    if visszavont - azonok:
        raise NaploHiba('visszavonás ismeretlen sorra: %s' % ', '.join(sorted(visszavont - azonok)))
    tablak, cellak, info = {}, {}, {}
    for r in sorok:
        if r['fajta'] == 'szarmaztatott':
            continue
        kulcs = kulcs_bont(r['kulcs'])
        if (r['tabla'], r['mezo']) not in TABLAK:
            raise NaploHiba('%s: nincs mérő ehhez: tábla %r, mező %r' % (r['azon'], r['tabla'], r['mezo']))
        szotar, nyelv, st_oszlop = TABLAK[(r['tabla'], r['mezo'])]
        szotar = szotar or kulcs.get('szotar')
        if r['tabla'] == FORDITASOK and szotar != 'Thayer':
            raise NaploHiba('%s: nincs mérő a %r fordítás-sorhoz (a BDB magyar rétege a bdb_szakasz_hu.tsv)'
                            % (r['azon'], szotar))
        strong = kulcs.get(st_oszlop) or ''
        if re.fullmatch(r'[HG]\d{1,3}', strong):
            strong = strong[0] + strong[1:].zfill(4)
        if not re.fullmatch(r'[HG]\d{4}[a-z]?', strong):
            raise NaploHiba('%s: a kulcsban nincs `%s` Strong' % (r['azon'], st_oszlop))
        if r['tabla'] not in tablak:
            tablak[r['tabla']] = Tabla(olvaso(r['tabla']), r['tabla'])
        t = tablak[r['tabla']]
        i = t.keres(kulcs)
        ck = (r['tabla'], i, r['mezo'])
        if ck not in cellak:
            cellak[ck] = Cella(t.cella(i, r['mezo']))
        cellak[ck].lep(int(r['pozicio']), r['regi'], r['uj'], r['azon'] if r['fajta'] == 'csere' else None)
        if r['fajta'] == 'csere' and r['azon'] not in visszavont:
            info[r['azon']] = (ck, szotar, strong, nyelv, kulcs)
    ki = []
    for azon, (ck, szotar, strong, nyelv, kulcs) in info.items():
        g = next(g for g in cellak[ck].csoportok if azon in g[3])
        ki.append(Hely(azon, szotar, strong, nyelv, ck[0], ck[2], kulcs, ck, g))
    return cellak, ki, tablak


def vart_szoveg(cellak, tablak, hely):
    """A szótár-nyelv réteg végállapot szerint várt szövege a Strongra (az alap táblája a visszajátszott cellákkal)."""
    t = tablak[hely.tabla]
    st_oszlop = TABLAK[(hely.tabla, hely.mezo)][2]
    i_st = t.fej.index(st_oszlop)
    szurt = []
    for i, s in enumerate(t.sorok):
        if len(s) <= i_st or s[i_st] not in (hely.strong, hely.kulcs.get(st_oszlop)):
            continue
        if hely.tabla == FORDITASOK and (t.cella(i, 'szotar') != hely.szotar or t.cella(i, 'mezo') != 'forditas_hu'
                                         or t.cella(i, 'allapot') == 'elavult'):
            continue
        c = cellak.get((hely.tabla, i, hely.mezo))
        szurt.append(c.szoveg if c else t.cella(i, hely.mezo))
    return '\n'.join(szurt)


def mai_cella(gyoker, tablak, hely):
    if hely.tabla not in tablak:
        with open(os.path.join(gyoker, hely.tabla), encoding='utf-8-sig', newline='') as f:
            tablak[hely.tabla] = Tabla(f.read(), hely.tabla)
    t = tablak[hely.tabla]
    return t.cella(t.keres(hely.kulcs), hely.mezo)


def naplo_fajlok(gyoker, lanc):
    ut = os.path.join(gyoker, NAPLO_MAPPA, lanc, 'naplo.tsv')
    return [ut] if os.path.isfile(ut) else []


def negy_szam(gyoker, lanc, mero, olvaso_gyar=None, fajlok=None):
    """(rendben-e, kimeneti sorok). `mero`: feladat -> {'retegek': ...} a mai fán; `olvaso_gyar`: sha -> (rel -> szöveg)."""
    olvaso_gyar = olvaso_gyar or (lambda sha: git_olvaso(gyoker, sha))
    fajlok = naplo_fajlok(gyoker, lanc) if fajlok is None else fajlok
    ki = []
    if not fajlok:
        return False, ['hiányzó napló: %s/%s/naplo.tsv' % (NAPLO_MAPPA, lanc)]
    try:
        alap, sorok = None, []
        for f in fajlok:
            a, s = naplo_olvas(f, lanc)
            alap = alap or a
            sorok += s
        if not sorok:
            return False, ['üres napló']
        cellak, hl, alap_tablak = helyek(sorok, olvaso_gyar(alap))
        if not hl:
            return False, ['nincs élő csere a naplóban (N = 0)']
        kell = sorted({(h.szotar, h.strong) for h in hl})
        mert = mero({'helyek': [{'szotar': s, 'strong': st, 'hivek': []} for s, st in kell]})['retegek']
        mai_tablak = {}
        szamok = {n: [0, 0] for n in ('angol', 'magyar', 'cikk', 'olvaso')}
        hibak = []

        def jegyez(nev, hely, itelet, ok):
            szamok[nev][1] += 1
            if itelet == 'J':
                szamok[nev][0] += 1
            else:
                hibak.append('%s %s %s %s: %s %s' % (nev, hely.azon, hely.szotar, hely.strong, itelet, ok))

        for h in hl:
            c = cellak[h.cella]
            elotte, utana = c.alakok(h.csoport)
            try:
                jegyez(h.nyelv, h, *keret_itelet(elotte, utana, mai_cella(gyoker, mai_tablak, h)))
            except NaploHiba as e:
                jegyez(h.nyelv, h, 'H', str(e))
            retegek = mert['%s|%s' % (h.szotar, h.strong)]
            levett, uj = hiv_valtozas(c.alap, c.szoveg, h.csoport)
            varhato = vart_szoveg(cellak, alap_tablak, h)
            # cikk
            r = retegek['cikk']
            if 'x' in r or (h.nyelv == 'angol' and h.szotar != 'SECE'):
                pass
            elif 'h' in r:
                jegyez('cikk', h, 'H', r['h'])
            elif h.szotar == 'SECE':
                e_l = elemzo.sece_elemek(c.alap, h.strong)
                u_l = elemzo.sece_elemek(c.szoveg, h.strong)
                if e_l is None or u_l is None:
                    jegyez('cikk', h, 'H', 'nincs megfelelő-lista')
                elif e_l != u_l:
                    lista = [elemzo.normalizal(x) for x in r['lista']]
                    rossz = [x for x in e_l if x not in u_l and x in lista]
                    hiany = [x for x in u_l if x not in e_l and x not in lista]
                    jegyez('cikk', h, 'R' if rossz else 'H' if hiany else 'J', 'lista: %s %s' % (rossz, hiany))
            elif levett or uj:
                jegyez('cikk', h, *hiv_itelet(levett, uj, varhato, r['t']))
            else:
                jegyez('cikk', h, *keret_itelet(elotte, utana, r['t']))
            # olvasó
            r = retegek['olvaso']
            if 'h' in r:
                jegyez('olvaso', h, 'H', r['h'])
            elif levett or uj:
                szoveg = r['en' if h.nyelv == 'angol' else 'hu']
                if h.szotar in ('SECE', 'LSJ'):
                    szoveg = r['hu'] + '\n' + r['en']
                jegyez('olvaso', h, *hiv_itelet(levett, uj, varhato, szoveg))
            else:
                jegyez('olvaso', h, *keret_itelet(elotte, utana, r['hu'] + '\n' + r['en']))
        rendben = not hibak
        for nev, cim in (('angol', 'angol'), ('magyar', 'magyar'), ('cikk', 'cikk (lap nélkül mérve)'),
                         ('olvaso', 'olvasó')):
            jo, n = szamok[nev]
            ki.append('%s %d/%d' % (cim, jo, n) if n else '%s - (a naplóban nincs ide tartozó hely)' % cim)
        return rendben, ki + hibak
    except NaploHiba as e:
        return False, ['naplóhiba: %s' % e]
