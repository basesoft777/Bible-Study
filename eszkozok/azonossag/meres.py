#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""A mérő külön folyamatként: `meres.py --gyoker DIR`, a feladatok JSON-ban a stdin-en, az eredmény JSON-ban a
kimeneten. A megjelenítő függvényeket MINDIG a `--gyoker` fájából importálja.

Feladat: {"helyek": [{"szotar", "strong", "hivek": [[könyv, fej, vers], ...]}]} vagy {"azonossag": true}.
"""
import argparse
import html
import importlib.util
import inspect
import json
import os
import re
import sqlite3
import sys
import unicodedata
from html.parser import HTMLParser

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

_SAJAT = os.path.dirname(os.path.abspath(__file__))
_IRANYJEL = re.compile('[‎‏‪-‮⁦-⁩]')

_BLOKK = {'p', 'div', 'li', 'details', 'summary', 'h1', 'h2', 'h3', 'h4', 'ol', 'ul', 'table', 'tr', 'td', 'th', 'br',
          'nav', 'dl', 'dt', 'dd'}
_URES_TAG = {'br', 'hr', 'img', 'wbr', 'input', 'meta'}
_TELJES_OSZTALY = 'szk-teljes'
_EN_OSZTALY = {'szk-en', 'szk-en-szoveg', 'angol-eredeti', 'angol-sor', 'angol-kis'}
HIBAKUSZOB = 1          # %: ennél több renderelési kivétel fölött a mérés nem ad számot
HIBA_KOD = 3


def hibakapu(renderek):
    """(hibaszöveg vagy None, {fajta: [hibás, próbált, példák]} a hibás fajtákra). `renderek`: {fajta: {kulcs: hiba vagy
    None}}. Fajtánként külön arány, hogy a jó rétegek ne hígítsák a hibásat."""
    hibas, sulyos = {}, []
    for fajta, d in sorted(renderek.items()):
        h = ['%s: %s' % (k, v) for k, v in d.items() if v is not None]
        if h:
            hibas[fajta] = [len(h), len(d), h[:3]]
            if len(h) * 100 > len(d) * HIBAKUSZOB:
                sulyos.append('%s %d/%d, pl. %s' % (fajta, len(h), len(d), h[:3]))
    if sulyos:
        return ('a renderelés több mint %d%%-a hibára futott, a számok nem érvényesek: %s'
                % (HIBAKUSZOB, '; '.join(sulyos))), hibas
    return None, hibas


# „Versszámozás: … 2Krón 2:6 = Károli 2Krón 2:7”: a vers-jelentés táblából készült megjegyzés, nem a szócikk szövege; a
# benne álló szám nem bizonyítja, hogy a hely a szövegben ott áll
_JEGYZET_OSZTALY = 'szk-szamozas'


class _Szet(HTMLParser):
    """HTML -> (magyar kártya, angol eredeti, a magyar teljes szöveg második kiírása)."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.verem, self.hu, self.en, self.teljes, self.jegyzet = [], [], [], [], []

    def _tores(self):
        for x in (self.hu, self.en, self.teljes):
            x.append('\n')

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        osztaly = set((a.get('class') or '').split())
        hova = None
        if a.get('lang') == 'en' or _EN_OSZTALY & osztaly:
            hova = 'en'
        elif _TELJES_OSZTALY in osztaly:
            hova = 'teljes'
        if _JEGYZET_OSZTALY in osztaly:
            hova = 'jegyzet'
        if tag in _BLOKK:
            self._tores()
        if tag not in _URES_TAG:
            self.verem.append((tag, hova))

    def handle_endtag(self, tag):
        for i in range(len(self.verem) - 1, -1, -1):
            if self.verem[i][0] == tag:
                del self.verem[i:]
                break
        if tag in _BLOKK:
            self._tores()

    def handle_data(self, data):
        hovak = [h for _t, h in self.verem if h]
        getattr(self, 'jegyzet' if 'jegyzet' in hovak else 'en' if 'en' in hovak else 'teljes' if 'teljes' in hovak else 'hu').append(data)


def szetvalaszt(h):
    p = _Szet()
    p.feed(str(h))
    p.close()
    return {'hu': ''.join(p.hu), 'en': ''.join(p.en), 'teljes': ''.join(p.teljes)}


def tsv(ut):
    """(fejléc, sorok) a `#` elősorok nélkül."""
    fej, ki = None, []
    with open(ut, encoding='utf-8-sig', newline='') as f:
        szoveg = f.read()
    for x in szoveg.split('\n'):
        x = x.rstrip('\r')
        if not x or x.startswith('#'):
            continue
        m = x.split('\t')
        if fej is None:
            fej = m
            continue
        m += [''] * (len(fej) - len(m))
        ki.append(m)
    return fej, ki


# a táblák egy része a Siralmakat „Sir”-nek rövidíti; a BDB szövegében a „Sir” a Sirák könyve
_MT_KONYV = {'Sir': 'JSir'}


# a KI23.13 írja: Károli-versek, amelyeknél az üres `igehely_mt` igazoltan azonos számot jelent (egy oszlop)
URES_IGAZOLT = 'naplok/BEOLVASZTAS/versszam/ures_igazolt.tsv'


def szoveg_dont(szavak, versek, kuszob=0.8, elony=0.3):
    """A héber vers Strong-számai (`szavak`) melyik Károli-versben állnak (`versek`: szám -> Strong-halmaz): a legjobb
    vers száma, ha a szavak legalább `kuszob` része ott áll, és a második legjobbat `elony`-nyel megelőzi; különben
    None."""
    if len(szavak) < 3 or not versek:
        return None
    rend = sorted(((len(szavak & w) / len(szavak), x) for x, w in versek.items()), reverse=True)
    if rend[0][0] < kuszob or (len(rend) > 1 and rend[0][0] - rend[1][0] < elony):
        return None
    return rend[0][1]


class Fa:
    """A `--gyoker` fa: nyers táblák, lapgen-függvények, olvasó-adatbázis; lustán."""

    def __init__(self, gyoker):
        self.gy = gyoker
        spec = importlib.util.spec_from_file_location('elemzo_sajat', os.path.join(_SAJAT, 'elemzo.py'))
        sys.modules['elemzo_sajat'] = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(sys.modules['elemzo_sajat'])
        sys.path[:] = [p for p in sys.path if os.path.abspath(p or '.') != _SAJAT]
        sys.path[:0] = [os.path.join(gyoker, 'eszkozok'), os.path.join(gyoker, 'eszkozok', 'olvaso_szerver')]
        os.chdir(gyoker)
        self._tablak, self._lap, self._con, self._cs = {}, None, None, {}

    def jo(self, fajta, kulcs):
        self.__dict__.setdefault('renderek', {}).setdefault(fajta, {}).setdefault(kulcs, None)

    def kivetel(self, fajta, kulcs, e, elotag=''):
        """A renderelési kivétel feljegyzése; a visszaadott réteg `kivetel` jelet visel (nem azonos a „nincs adat”-tal)."""
        uzenet = '%s%s: %s' % (elotag, type(e).__name__, str(e)[:300])
        self.__dict__.setdefault('renderek', {}).setdefault(fajta, {})[kulcs] = uzenet
        return {'h': uzenet, 'kivetel': True}

    def tabla(self, rel):
        if rel not in self._tablak:
            fej, sorok = tsv(os.path.join(self.gy, rel))
            self._tablak[rel] = [dict(zip(fej, s)) for s in sorok]
        return self._tablak[rel]

    def csoport(self, rel, oszlop):
        k = (rel, oszlop)
        if k not in self._cs:
            d = {}
            for r in self.tabla(rel):
                d.setdefault(r[oszlop], []).append(r)
            self._cs[k] = d
        return self._cs[k]

    # --- alias ---
    def alias(self, strong):
        """A BDB-alias Strongjai mindkét irányban."""
        ki = [strong]
        for r in self.tabla('konkordancia/BDB_strong_alias.tsv'):
            if r['masodlagos_strong'] == strong:
                ki.append(r['tabla_strong'])
            elif r['tabla_strong'] == strong:
                ki.append(r['masodlagos_strong'])
        return ki

    def bdb_strong(self, strong):
        """A BDB-szakasztábla kulcsa (alias esetén a tábla-Strong)."""
        d = self.csoport('adat/bdb_szakaszok.tsv', 'strong')
        if strong in d:
            return strong
        for r in self.tabla('konkordancia/BDB_strong_alias.tsv'):
            if r['masodlagos_strong'] == strong and r['tabla_strong'] in d:
                return r['tabla_strong']
        return strong

    # --- nyers rétegek ---
    def angol(self, szotar, strong):
        if szotar == 'BDB':
            sorok = self.csoport('adat/bdb_szakaszok.tsv', 'strong').get(self.bdb_strong(strong))
        elif szotar == 'Thayer':
            sorok = self.csoport('adat/thayer_szakaszok.tsv', 'strong').get(strong)
        else:
            rel = ('konkordancia/LSJ_teljes.tsv' if szotar == 'LSJ'
                   else 'konkordancia/SECE_%s_teljes.tsv' % strong[0])
            sorok = self.csoport(rel, 'Strong_padded').get(strong)
            return {'t': '\n'.join(r['Teljes_szocikk'] for r in sorok)} if sorok else {'h': 'nincs angol szócikk'}
        if not sorok:
            return {'h': 'nincs angol szakasz'}
        return {'t': '\n'.join(r['szoveg'] for r in sorted(sorok, key=lambda r: int(r['sorszam'])))}

    def magyar(self, szotar, strong):
        if szotar == 'BDB':
            sorok = self.csoport('adat/bdb_szakasz_hu.tsv', 'strong').get(self.bdb_strong(strong))
            if not sorok:
                return {'h': 'nincs magyar szakasz'}
            return {'t': '\n'.join(r['szoveg_hu'] for r in sorted(sorok, key=lambda r: int(r['sorszam'])))}
        if szotar == 'Thayer':
            d = self.csoport('adat/forditasok.tsv', 'strong')
            sorok = []
            for st in dict.fromkeys((strong, strong[0] + str(int(strong[1:])))):
                sorok += [r for r in d.get(st, []) if r['szotar'] == 'Thayer' and r['mezo'] == 'forditas_hu'
                          and re.fullmatch(r'sz\d+', r['jelentes_szam']) and r['allapot'] != 'elavult']
            if not sorok:
                return {'h': 'nincs magyar fordítás'}
            return {'t': '\n'.join(r['forditas_hu'] for r in sorted(sorok, key=lambda r: int(r['jelentes_szam'][2:])))}
        return {'x': 'a %s-nak nincs magyar rétege' % szotar}

    # --- cikk (lapgen) ---
    def lap(self):
        if self._lap is None:
            from lapgen import bemenet
            from lapgen.bemenet import gerinc as G, kartya as K, kartya_lap as KL, szotari as SZ, ubs as U
            from lapgen.szoveg import Strong

            class Kk:
                pass
            b = bemenet.Bemenet(self.gy)
            k = Kk()
            k.b, k.g = b, G.gerinc(b)
            k.forditasok = U.b14_forditasok(b)
            self._lap = dict(k=k, b=b, g=k.g, K=K, KL=KL, SZ=SZ, Strong=Strong,
                             karoli=bemenet.b07_karoli(b).halmaz())
        return self._lap

    def terkep(self, strong):
        """A lapgen `karoli_terkep`-e, a teljes példahely-tábla helyett a Strong soraival (ugyanaz a függvény)."""
        g = self.lap()['g']
        if 'vj_strong' not in self._cs:
            d = {}
            for sorok in g._bdb_vj.values():
                for r in sorok:
                    d.setdefault(r['strong'], []).append(r)
            self._cs['vj_strong'] = d
        eredeti = g._bdb_vj
        g._bdb_vj = {0: self._cs['vj_strong'].get(strong, [])}
        try:
            return g.karoli_terkep(strong)
        finally:
            g._bdb_vj = eredeti

    def lap_bdb(self, strong, szoveg, terkep=None):
        """A lap-lánc egy magyar BDB-szakaszra."""
        L = self.lap()
        s, K = L['Strong'](strong), L['K']
        bek = K.Bekezdes([L['KL']._jelolt(L['k'], s, szoveg)])
        if hasattr(K, 'forrasjavitas'):      # a KI23.9 után a javítás az adatban van, a lap-láncnak nincs ilyen lépése
            K.forrasjavitas(bek, strong, L['g'].javitasok)
        K.izolal(bek)
        K.karoli_szamozas(bek, self.terkep(strong) if terkep is None else terkep, L['karoli'], L['b'], s)
        K.takaritas(bek)
        K.belso_jelek_torlese(bek)
        return bek.szoveg()

    def cikk(self, szotar, strong):
        if szotar == 'LSJ':
            return {'x': 'az LSJ nincs a cikkben'}
        try:
            self.jo('cikk', '%s|%s' % (szotar, strong))
            L = self.lap()
            if szotar == 'SECE':
                lista = L['SZ'].b28_sece(L['b'])._megfelelok.get(strong)
                return {'lista': [str(x) for x in lista]} if lista else {'h': 'a SECE-ben nincs megfelelő-lista'}
            K, KL = L['K'], L['KL']
            if szotar == 'BDB':
                st = self.bdb_strong(strong)
                fa = L['g'].kartya_fa(st)[0]
            else:
                st, fa = strong, L['g'].thayer_fa(strong, L['k'].forditasok)[0]
            s, ki = L['Strong'](st), []
            for sz in fa:
                for x in ([sz['fej']] if sz['fej'] else []) + list(sz['szakaszok']):
                    if not x[2]:
                        continue
                    if szotar == 'BDB':
                        ki.append(self.lap_bdb(st, x[2]))
                    else:
                        bek = K.Bekezdes([KL._jelolt(L['k'], s, x[2], 'Thayer')])
                        K.takaritas(bek)
                        K.belso_jelek_torlese(bek)
                        ki.append(bek.szoveg())
            return {'t': '\n'.join(ki)} if ki else {'h': 'a cikkben nincs magyar szöveg'}
        except Exception as e:  # a hiba H, soha nem néma J
            return self.kivetel('cikk', '%s|%s' % (szotar, strong), e, 'lapgen: ')

    # --- olvasó ---
    def con(self):
        if self._con is not None:
            return self._con
        import lsj_forras_javit as LJ
        con = sqlite3.connect(':memory:')

        def tab(nev, rel):
            fej, sorok = tsv(os.path.join(self.gy, rel))
            oszl = [o.lower() for o in fej]
            if 'strong_padded' in oszl and 'strong' not in oszl:
                oszl[oszl.index('strong_padded')] = 'strong'
            if nev == 'lsj':
                sorok = LJ.alkalmaz(sorok, fej.index('Strong_padded'), fej.index('Teljes_szocikk'),
                                    LJ.betolt(os.path.join(self.gy, LJ.TABLA)))[0]
            con.execute('create table %s (%s)' % (nev, ','.join('"%s" TEXT' % o for o in oszl)))
            con.executemany('insert into %s values (%s)' % (nev, ','.join('?' * len(fej))),
                            [s[:len(fej)] for s in sorok])
            if 'strong' in oszl:
                con.execute('create index ix_%s on %s(strong)' % (nev, nev))

        for n in ('bdb_szakaszok', 'bdb_szakasz_hu', 'bdb_vers_jelentes', 'forditasok', 'thayer_szakaszok',
                  'thayer_vers_jelentes', 'szotar_szakasz_cimke', 'thayer_forras_javitas', 'grammatikai_strongok'):
            tab(n, 'adat/%s.tsv' % n)
        for n, r in (('bdb', 'BDB_teljes_unabridged'), ('thayer', 'Thayer_teljes'), ('sece_g', 'SECE_G_teljes'),
                     ('sece_h', 'SECE_H_teljes'), ('lsj', 'LSJ_teljes'), ('bdb_alias', 'BDB_strong_alias')):
            tab(n, 'konkordancia/%s.tsv' % r)
        self._con = con
        return con

    def kontext(self, strong):
        import oldalak

        class Kozos:
            slug, nyelvtani, licenc = {}, set(), {}
        return oldalak.Kontekst(self.con(), Kozos(), strong=strong)

    def olvaso(self, szotar, strong):
        try:
            self.jo('olvaso', '%s|%s' % (szotar, strong))
            import blokkok
            kk = self.kontext(strong)
            if szotar == 'BDB':
                d = blokkok._f_bdb_apparatus(kk)
                r = blokkok._r_bdb_apparatus
            elif szotar == 'Thayer':
                d = blokkok._f_magyar_gorog(kk)
                r = blokkok._r_magyar_gorog
            elif szotar == 'SECE':
                d = (blokkok._f_sece_g if strong[0] == 'G' else blokkok._f_sece_h)(kk)
                r = blokkok._r_szoveg
            else:
                d = blokkok._f_lsj(kk)
                r = blokkok._r_lsj
            if not d:
                return {'h': 'az olvasó erre a szóra nem ad blokkot'}
            return szetvalaszt(r(d, kk))
        except Exception as e:
            return self.kivetel('olvaso', '%s|%s' % (szotar, strong), e, 'olvasó: ')

    def retegek(self, szotar, strong):
        def biztos(fajta, f):
            try:
                self.jo(fajta, '%s|%s' % (szotar, strong))
                return f(szotar, strong)
            except Exception as e:
                return self.kivetel(fajta, '%s|%s' % (szotar, strong), e)
        return {'angol': biztos('angol', self.angol), 'magyar': biztos('magyar', self.magyar),
                'cikk': self.cikk(szotar, strong), 'olvaso': self.olvaso(szotar, strong)}

    # --- héber -> Károli ---
    def mt_karoli(self):
        """{(könyv, "f:v" héber): {"f:v" a Károliban}} a versmegfeleltetés kitöltött `igehely_mt` mezőiből. A tábla
        hiányos: ahol üres, a pár nem ismert. A Macula `karoli` oszlopa nem forrás, mert részben ebből a táblából
        készült (`eszkozok/f17/macula_kk.py`)."""
        if 'mt' not in self._cs:
            mt, konyvek = {}, set()
            for r in self.tabla('konkordancia/Karoli_versmegfeleltetes.tsv'):
                konyv, kar = r['igehely_karoli'].rsplit(' ', 1)
                if r.get('igehely_mt'):
                    mt.setdefault((_MT_KONYV.get(konyv, konyv), r['igehely_mt']), set()).add(kar)
            for vers in self.tahot():
                konyv = vers.rsplit(' ', 1)[0]
                konyvek.add(_MT_KONYV.get(konyv, konyv))
            self._cs['mt'], self._cs['mt_konyvek'] = mt, konyvek
        return self._cs['mt']

    def ures_igazolt(self):
        """A `URES_IGAZOLT` versei {(könyv, "f:v")}; hiányzó fájlnál üres halmaz. Az első sor lehet fejléc; más, nem
        versalakú sor hiba, nem kihagyás."""
        if 'ures' not in self._cs:
            ki, ut = set(), os.path.join(self.gy, URES_IGAZOLT)
            if os.path.isfile(ut):
                with open(ut, encoding='utf-8-sig', newline='') as f:
                    sorok = [x.rstrip('\r') for x in f.read().split('\n')]
                sorok = [x for x in sorok if x and not x.startswith('#')]
                for n, x in enumerate(sorok):
                    m = re.fullmatch(r'(\S+) (\d+:\d+)', x)
                    if m:
                        ki.add((_MT_KONYV.get(m.group(1), m.group(1)), m.group(2)))
                    elif n:
                        raise ValueError('%s: nem versalakú sor: %r' % (URES_IGAZOLT, x))
            self._cs['ures'] = ki
        return self._cs['ures']

    def karoli_szamai(self, konyv, fv):
        """A héber szám Károli-számai: (1) a tábla kitöltött cellája, ha a vers szövege nem mond mást; (2) az igazoltan
        azonos szám (`URES_IGAZOLT`); (3) üres cellánál a szöveg döntése (`szoveg_dont`). Üres halmaz: nem ismert."""
        t = self.mt_karoli().get((konyv, fv))
        if not t and (konyv, fv) in self.ures_igazolt():
            return {fv}
        x = self.szoveg_szama(konyv, fv)
        if t:
            return t if x is None or x in t else set()
        return {x} if x else set()

    def heber_versek(self):
        """{(könyv, "f:v" héber): a vers Strong-számai} a Macula `ref` és `strong` oszlopából (a `karoli` nélkül)."""
        if 'heber' not in self._cs:
            kod = {r['STEPBible-rövidítés'].upper(): r['Magyar rövidítés']
                   for r in self.tabla('konkordancia/Konyv_normalizalo_tabla.tsv')}
            d = {}
            for nev in sorted(os.listdir(os.path.join(self.gy, 'konkordancia'))):
                if nev.startswith('Macula_heber_') and nev.endswith('.tsv'):
                    fej, sorok = tsv(os.path.join(self.gy, 'konkordancia', nev))
                    i_r, i_s = fej.index('ref'), fej.index('strong')
                    for x in sorok:
                        if re.match(r'H\d{4}', x[i_s]):
                            k, fv = x[i_r].split('!')[0].split(' ')
                            d.setdefault((kod[k], fv), set()).add(x[i_s][:5])
            self._cs['heber'] = d
        return self._cs['heber']

    def szoveg_szama(self, konyv, fv):
        """Az a Károli-szám, amelyen a TAHOT-ban a héber vers szavai állnak, vagy None, ha a szöveg nem dönt."""
        k = (konyv, fv)
        memo = self._cs.setdefault('szoveg_szama', {})
        if k not in memo:
            if 'konyv_versek' not in self._cs:
                d = {}
                for vers, szavak in self.tahot().items():
                    kk, x = vers.rsplit(' ', 1)
                    d.setdefault(_MT_KONYV.get(kk, kk), {}).setdefault(int(x.split(':')[0]), {})[x] = {
                        w[:5] for w in szavak}
                self._cs['konyv_versek'] = d
            fejezetek = self._cs['konyv_versek'].get(konyv, {})
            fej = int(fv.split(':')[0])
            memo[k] = szoveg_dont(self.heber_versek().get(k, set()),
                                  {x: sz for f in (fej - 1, fej, fej + 1) for x, sz in fejezetek.get(f, {}).items()})
        return memo[k]

    def tahot(self):
        """{Károli-vers: a héber szavak Strong-számai} a TAHOT-ból."""
        if 'tahot' not in self._cs:
            d = {}
            for r in self.tabla('konkordancia/TAHOT_kivonat.tsv'):
                m = re.match(r'H\d+', r['Strong-szám'])
                d.setdefault(r['Igehely'], set()).add(m.group(0) if m else r['Strong-szám'])
            self._cs['tahot'] = d
        return self._cs['tahot']

    def kiadas_fo_helyei(self, strong):
        """A cikkben a „van d. H.” számok mellett álló fő hivatkozások [(könyv, héber fej, vers)]."""
        elemzo = sys.modules.get('elemzo_sajat') or sys.modules['elemzo']
        return sorted({h.kiadas[:3] for h in elemzo.hivatkozasok(self.cikk('BDB', strong).get('t', '')) if h.kiadas})

    def karoli(self, helyek):
        """{"SZOTAR|STRONG|könyv f:v": ["f:v", ...]} a BDB ószövetségi helyeire (`karoli_szamai`); üres lista: a pár nem
        ismert. Az Újszövetségnél nincs bejegyzés."""
        ki = {}
        for h in helyek:
            if h['szotar'] != 'BDB':
                continue
            self.mt_karoli()
            for k, f, v in list(h['hivek']) + self.kiadas_fo_helyei(h['strong']):
                if k in self._cs['mt_konyvek']:
                    ki['BDB|%s|%s %d:%d' % (h['strong'], k, f, v)] = sorted(self.karoli_szamai(k, '%d:%d' % (f, v)))
        return ki

    # --- számozás-számláló ---
    def szamozas(self):
        """A cikk BDB-szövegében jelölés nélkül álló héber számok, ahol a tábla más Károli-számot ad. Soronként:
        [strong, könyv, f, v, Károli-számok, Károli-számként is értelmes, a nyers magyarban áll]."""
        import elemzo_sajat as elemzo
        mt = self.mt_karoli()
        kepek = {}
        for konyv, hiv in set(mt) | set(self.heber_versek()):
            for c in self.karoli_szamai(konyv, hiv):
                if c != hiv:
                    kepek.setdefault(konyv, set()).add(c)
        sorok, hibak, ketes, ismeretlen, kiadas = [], [], 0, [], 0
        strongok = sorted(self.csoport('adat/bdb_szakasz_hu.tsv', 'strong'))
        for st in strongok:
            c = self.cikk('BDB', st)
            if 't' not in c:
                hibak.append([st, c.get('h') or c.get('x')])
                continue
            nyers = self.magyar('BDB', st).get('t', '')
            nyers_h = {(h.konyv, h.fej, h.vers) for h in elemzo.hivatkozasok(nyers)}
            for h in elemzo.hivatkozasok(c['t']):
                if h.kiadas is not None:           # másik kiadás száma, nem jelöletlen héber szám
                    kiadas += 1
                    continue
                if h.eredeti:
                    continue
                hiv = '%d:%d' % (h.fej, h.vers)
                if h.konyv is None:
                    cel = self.karoli_szamai(h.jelolt, hiv) if h.jelolt else None
                    ketes += bool(cel and hiv not in cel)
                    continue
                cel = self.karoli_szamai(h.konyv, hiv)
                if not cel and h.konyv in self._cs['mt_konyvek']:
                    ismeretlen.append([st, h.konyv, h.fej, h.vers])
                if cel and hiv not in cel:
                    sorok.append([st, h.konyv, h.fej, h.vers, sorted(cel), hiv in kepek.get(h.konyv, ()),
                                  (h.konyv, h.fej, h.vers) in nyers_h])
        return {'strongok': len(strongok), 'sorok': sorok, 'hibak': hibak, 'ketes': ketes, 'ismeretlen': ismeretlen, 'kiadas': kiadas}

    # --- tanú ---
    def tanuk(self, helyek):
        """{"SZOTAR|STRONG|könyv f:v": 'igen' / 'nem' / 'nincs ilyen vers'}: TAHOT (H) / TAGNT (G), Károli-számozás;
        a BDB maszoréta száma a versmegfeleltetéssel is."""
        jelolt = {}
        vissza = {v: k for k, v in _MT_KONYV.items()}
        for h in helyek:
            for k, f, v in h['hivek']:
                versek = {'%s %d:%d' % (k, f, v)}
                if h['szotar'] == 'BDB':
                    versek |= {'%s %s' % (k, x) for x in self.karoli_szamai(k, '%d:%d' % (f, v))}
                versek = {vissza.get(x.rsplit(' ', 1)[0], x.rsplit(' ', 1)[0]) + ' ' + x.rsplit(' ', 1)[1] for x in versek}
                jelolt['%s|%s|%s %d:%d' % (h['szotar'], h['strong'], k, f, v)] = (h['strong'], versek)
        ki = {}
        for betu, rel in (('H', 'konkordancia/TAHOT_kivonat.tsv'), ('G', 'konkordancia/TAGNT_kivonat.tsv')):
            kell = {k: v for k, v in jelolt.items() if v[0][0] == betu}
            if not kell:
                continue
            versek = set().union(*(v[1] for v in kell.values()))
            szavak = {}
            fej, sorok = tsv(os.path.join(self.gy, rel))
            i, s = fej.index('Igehely'), fej.index('Strong-szám')
            for sor in sorok:
                if sor[i] in versek:
                    m = re.match(r'[HG]\d+', sor[s])
                    szavak.setdefault(sor[i], set()).add(m.group(0) if m else sor[s])
            for k, (strong, vs) in kell.items():
                megvan = [v for v in vs if v in szavak]
                strongok = set(self.alias(strong))
                ki[k] = ('nincs ilyen vers' if not megvan
                         else 'igen' if any(strongok & szavak[v] for v in megvan) else 'nem')
        return ki

    # --- azonosságpróba ---
    def azonossag(self):
        import blokkok
        import bdb_tagolas
        import lekerdezesek as q
        L = self.lap()
        # a „^” a felső index jelölése (az olvasó <sup>-ként mutatja): jelölés, nem szöveg
        sima = lambda t: _IRANYJEL.sub('', unicodedata.normalize('NFC', t)).replace('^', '')
        thayer, vizsgalt = [], {'Thayer': 0, 'BDB': 0}
        con = self.con()
        for st in sorted(self.csoport('adat/thayer_szakaszok.tsv', 'strong')):
            self.jo('azonossag Thayer-szócikk', st)
            olv = {}
            for _s, jsz, fh, _m in q.magyar_gorog(con, st):
                if re.fullmatch(r'sz\d+', jsz or ''):
                    olv[jsz] = fh
            # a címsort egyik réteg sem mutatja
            for r in self.csoport('adat/thayer_szakaszok.tsv', 'strong')[st]:
                if r['utvonal'] == 'cim':
                    olv.pop('sz' + r['sorszam'], None)
            try:
                fa = L['g'].thayer_fa(st, L['k'].forditasok)[0][0]
                lap = {x[4]: x[2] for x in ([fa['fej']] if fa['fej'] else []) + fa['szakaszok']}
            except Exception as e:
                self.kivetel('azonossag Thayer-szócikk', st, e)
                thayer.append([st, '*', 'hiba: %s' % e, ''])
                continue
            for k in sorted(set(lap) | set(olv), key=lambda k: int(k[2:])):
                vizsgalt['Thayer'] += 1
                if (lap.get(k) or '') != (olv.get(k) or ''):
                    thayer.append([st, k, lap.get(k) or '', olv.get(k) or ''])
        bdb = []
        hu = self.csoport('adat/bdb_szakasz_hu.tsv', 'strong')
        sz = self.csoport('adat/bdb_szakaszok.tsv', 'strong')

        def lapos(fa):
            return {x[0]: x[2] for s in fa for x in ([s['fej']] if s['fej'] else []) + s['szakaszok'] if x[2]}
        for st in sorted(hu):
            self.jo('azonossag BDB-szócikk', st)
            try:
                terkep = self.terkep(st)
                kk = self.kontext(st)
                lapfa = lapos(L['g'].kartya_fa(st)[0])
                nyers = {r['sorszam']: r for r in hu[st]}
                olvfa = lapos(bdb_tagolas.szocikkek(sz.get(st, []), nyers, lambda u: u)[0])
                for k in sorted(set(lapfa) | set(olvfa)):
                    a = b = ''
                    vizsgalt['BDB'] += 1
                    self.jo('azonossag BDB-szakasz', (st, k))
                    try:
                        if k in lapfa:
                            a = sima(re.sub(r'<[^>]+>', '', self.lap_bdb(st, lapfa[k], terkep)))
                        if k in olvfa:
                            t = olvfa[k]
                            if hasattr(blokkok, '_heber_sorrend'):  # a KI23.9 óta a sorrend az adatban javított
                                t = blokkok._heber_sorrend(t, st)
                            h = blokkok._rovidites(kk, str(html.escape(t)),
                                                   **({'magyar': True} if 'magyar' in inspect.signature(
                                                       blokkok._rovidites).parameters else {}))
                            b = sima(html.unescape(re.sub(r'<[^>]+>', '', str(h))))
                    except Exception as e:
                        self.kivetel('azonossag BDB-szakasz', (st, k), e)
                        a, b = 'hiba: %s: %s' % (type(e).__name__, str(e)[:200]), None
                    if a != b:
                        bdb.append([st, '/'.join(k), a, b or ''])
            except Exception as e:
                self.kivetel('azonossag BDB-szócikk', st, e)
                bdb.append([st, '*', 'hiba: %s: %s' % (type(e).__name__, str(e)[:200]), ''])
        self.vizsgalt = vizsgalt
        return {'Thayer': thayer, 'BDB': bdb}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--gyoker', required=True)
    a = p.parse_args()
    feladat = json.loads(sys.stdin.buffer.read().decode('utf-8'))
    fa = Fa(os.path.abspath(a.gyoker))
    kimenet = sys.stdout
    sys.stdout = sys.stderr          # a megjelenítő kód esetleges kiírása ne rontsa a JSON-t
    ki = {}
    if feladat.get('azonossag'):
        ki['azonossag'] = fa.azonossag()
        ki['vizsgalt'] = fa.vizsgalt
        ures = [k for k, n in fa.vizsgalt.items() if not n]
    elif feladat.get('szamozas'):
        ki['szamozas'] = fa.szamozas()
        ures = [] if ki['szamozas']['strongok'] else ['BDB-szócikk']
    elif not feladat.get('helyek'):
        ures = ['hely']
    else:
        ures = []
        ki['retegek'] = {'%s|%s' % (h['szotar'], h['strong']): fa.retegek(h['szotar'], h['strong'])
                         for h in feladat['helyek']}
        ki['tanu'] = fa.tanuk(feladat['helyek'])
        ki['karoli'] = fa.karoli(feladat['helyek'])
    if ures:
        sys.stderr.write('HIBA: 0 vizsgált elem (%s), a mérés nem ad számot\n' % ', '.join(ures))
        sys.exit(HIBA_KOD)
    hiba, ki['renderhiba'] = hibakapu(fa.__dict__.get('renderek', {}))
    if hiba:
        sys.stderr.write('HIBA: %s\n' % hiba)
        sys.exit(HIBA_KOD)
    kimenet.write(json.dumps(ki, ensure_ascii=False))


if __name__ == '__main__':
    main()
