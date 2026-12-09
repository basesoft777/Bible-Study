#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
lapgen_helyszam.py -- F282 (a #241 Z20 lépése; DT-F241y 1. lépés): a lapon látható, még élő hibahelyek gépi száma.

A kör valódi mércéje nem a gyors próba hibafajta-találata (az őr), hanem a Z19 friss olvasás helylistájának
(`naplok/F267_olvasoi_talalatok.tsv`, 294 hely) azon helyei, amelyek a mai lapon még látszanak. A szkript a helyeket a
három lap `TUDOMANYOS` nézetén dönti el: ÉL / JAVÍTVA / ELTŰNT, OK NEM IGAZOLT. A `kulso` alapú hely (nem a lapon látszik)
nem számít, a kimenetben külön sorban áll.

A döntés (helyenként)
    ÉL            az `idezet` normalizálva a lap látható szövegében áll (alapszabály). A normalizálás: HTML-megjegyzés és
                  -jelölés kiesik, a markdown-jelölés (`*`, `` ` ``, `|`, hivatkozás-cél) kiesik, az entitások feloldódnak,
                  a szóközök összevonódnak. Tartalék: a nyers (csak szóköz-összevont) idézet a nyers lapban (a helylista a
                  hibás jelölést magát is idézheti, pl. `>22:16</mark>>;`).
    JAVÍTVA       az idézet eltűnt, és ez igazolható (forrásosztályonként; egyik út elég):
                  sablon         a kulcs mai sablonmondata eltér a Z19-kori (908ba9b7) sablonmondattól, vagy a kulcs a lap
                                 mai nyomában már nem áll;
                  indoklas_mezo, proza
                                 a mező a nyomban már nem áll, vagy a mező Z19-kori szövege (a Z19 nyom azonos sor+kulcs
                                 sora) a mai lapon már nem áll (a mező forrása megváltozott);
                  adat           az `idezet:B<nn>` bemenet sha256-ja az olvasási naplóban eltér a Z19-koritól, vagy a kulcs a
                                 nyomban már nem áll.
    ELTŰNT, OK NEM IGAZOLT  egyik út sem igazol; külön számot kap (nem_igazolt).
Fajtánkénti felülírás: `FELTETELEK` (HF-azonosító -> függvény); jelenleg nincs olyan fajta, amelynél az alapszabály
biztosan rosszat mondana (l. a táblát és az F282 jelentést).

Forrásosztály (a helylista `kulcs` mezőjéből; az `osztaly`/`jelleg` csak a fajta azonosítására szolgál)
    adat           `idezet:B<nn>` (idézett adatszöveg: BDB, Károli stb.)
    indoklas_mezo  `proza:indoklas*`, `proza:olvasoi_indoklas` (a döntésnapló indoklás-szövege a lapon, B76)
    proza          egyéb `proza:<mező>`
    sablon         a kulcs a mai vagy a Z19-kori sablontáblában áll
    ismeretlen     minden más (`-` kulcs, nem sablontáblás kulcs)

Használat
    python eszkozok/lapgen_helyszam.py [--lapok DIR] [--ir] [--kapu] [--pr-torzs FILE]
    --lapok DIR       a gyors próba kimeneti könyvtára: DIR/lexikon/<ID>_TUDOMANYOS.md és <ID>_nyom.tsv (alap: ~/.pardes/gyors_proba)
    --z19-lapok DIR   a Z19-kori lap könyvtára (alap: ~/.pardes/f267_gyors): a prózamező és az adat előző állapota
    --z19-ref REF     a Z19-kori sablontábla git-hivatkozása (alap: 908ba9b7)
    --sablon-tabla F, --z19-sablon-tabla F, --helylista F, --tabla F
                      a bemenetek és a kimenet útja (alap: a repó fájljai; főleg a teszthez)
    --hianyzo-kihagy  ha a --lapok alatt nincs mind a három lap és nyom: kilépés 0 „KIHAGYVA” üzenettel (a push_elott.py gyors
                      próbája); nélküle hívási hiba (2): a teljes kapu a friss lapot kéri (előbb a gyors próba)
    --ir              az `adat/lapgen_helyszam.tsv` megírása (a meglévő `ok` cellák megmaradnak)
    --kapu            a mai szám a commitolt táblához mérve: laponként az `elo` nem nőhet. Növekedés HIBA (1), kivéve, ha a
                      munkafabeli tábla az érintett lap `osszes` sorának `ok` oszlopában `jóváhagyta: DT<n>`-t mond.
                      Fogyás átmegy, és kiírja, hogy `--ir` kell. A viszonyítási tábla a `--alap-ref` (alap: origin/main)
                      és a HEAD merge-base-ének `adat/lapgen_helyszam.tsv`-je (hiányában a munkafabeli).
    --alap-ref REF    a `--kapu` viszonyítási ága
    --alap-tabla FILE a `--kapu` viszonyítási táblája közvetlenül (teszthez)
    --pr-torzs FILE   a PR-törzs első sorából a `Mérce:` mezőt veti össze a laponkénti `elo` számmal.
                      Formátum, az első sor pontosan: `Mérce: hibahely T/H/I 12/34/5` (T=TEREMT-001, H=HAMART-001,
                      I=ISTENTISZT-001 `elo` száma, ebben a sorrendben). Eltérés vagy hiány: HIBA (1).
    --hely-tsv FILE   a helyenkénti döntés (konyvtar, lap, sor, kulcs, fajtak, sulyossag, osztaly, allapot, ok); `--hozzaad`:
                      a fájl végére (a fejléc csak egyszer)
    --cimke NAME      a `--hely-tsv` `konyvtar` oszlopa (alap: a --lapok könyvtár neve)

Kilépési kód: 0 rendben; 1 a kapu vagy a `--pr-torzs` bukott; 2 hívási vagy bemeneti hiba.
Kimenet (`--ir`: `adat/lapgen_helyszam.tsv`; különben stdout): első sora `# scope=… | forras=… | ts=…`, utána
`lap, forrasosztaly, sulyossag, elo, javitva, nem_igazolt, kulso, ok`; laponként az (osztály × S) sorok, az osztályonkénti
`osszes` sorok és a lap `osszes/osszes` sora; a végén az `OSSZES` pseudo-lap; a `kulso` helyek külön `kulso` sorokban.
"""
import argparse
import datetime
import hashlib
import html
import os
import re
import subprocess
import sys
import unicodedata

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

LAPOK = ('TEREMT-001', 'HAMART-001', 'ISTENTISZT-001')
LAP_BETU = {'TEREMT-001': 'T', 'HAMART-001': 'H', 'ISTENTISZT-001': 'I'}
OSZTALYOK = ('sablon', 'indoklas_mezo', 'proza', 'adat', 'ismeretlen')
SULYOK = ('S1', 'S2', 'S3', 'S4')
ALLAPOTOK = ('elo', 'javitva', 'nem_igazolt')
HELYLISTA = os.path.join(ROOT, 'naplok', 'F267_olvasoi_talalatok.tsv')
FAJTAK = os.path.join(ROOT, 'naplok', 'F267_hibafajtak.tsv')
SABLONTABLA = os.path.join(ROOT, 'adat', 'lapgen_sablonok.tsv')
TABLA = os.path.join(ROOT, 'adat', 'lapgen_helyszam.tsv')
TABLA_REL = 'adat/lapgen_helyszam.tsv'
ALAP_LAPOK = os.path.join('~', '.pardes', 'gyors_proba')
HELYSZAM_KIMENETEK = os.path.join('~', '.pardes', 'helyszam')
Z19_LAPOK = os.path.join('~', '.pardes', 'f267_gyors')
Z19_REF = '908ba9b7'
OSZLOPOK = ('lap', 'forrasosztaly', 'sulyossag', 'elo', 'javitva', 'nem_igazolt', 'kulso', 'ok')
HELY_OSZLOPOK = ('konyvtar', 'lap', 'sor', 'kulcs', 'fajtak', 'sulyossag', 'osztaly', 'allapot', 'ok')
JOVAHAGYAS_RX = re.compile(r'j[óo]v[áa]hagyta:\s*DT\d+')
MERCE_RX = re.compile(r'^Mérce:\s*hibahely\s+T/H/I\s+(\d+)/(\d+)/(\d+)\s*$')

# Fajtánkénti felülírás: {'HF..': függvény(hely, kontextus) -> 'elo' | 'javitva' | 'nem_igazolt' | None}, egy sor indokkal.
# A függvény az alapszabály helyett dönt, ha nem None-t ad. Üres: nincs fajta, amelynél az alapszabály gépileg igazolhatóan rosszat
# mondana (az F282 jelentés a gépileg el nem dönthető fajtákat külön listázza). Új sor csak az indokával együtt kerülhet ide.
FELTETELEK = {}


# ---------------------------------------------------------------------------------------------------------------------
# normalizálás
# ---------------------------------------------------------------------------------------------------------------------
def ws(szoveg):
    return re.sub(r'\s+', ' ', szoveg).strip()


def latszo(szoveg):
    """A lap látható szövege: HTML-megjegyzés és -jelölés, markdown-jelölés ki, entitások fel, szóközök össze, NFC."""
    s = re.sub(r'<!--.*?-->', '', szoveg, flags=re.S)
    s = re.sub(r'<br\s*/?>', ' ', s, flags=re.I)
    s = re.sub(r'<[^>]*>', '', s)
    s = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', s)
    s = re.sub(r'(?m)^\s*(?:#{1,6}\s+|>\s?)', '', s)
    s = re.sub(r'[*`|]', '', s)
    s = html.unescape(s)
    return unicodedata.normalize('NFC', ws(s))


def nyers(szoveg):
    return unicodedata.normalize('NFC', ws(html.unescape(szoveg)))


# ---------------------------------------------------------------------------------------------------------------------
# beolvasás
# ---------------------------------------------------------------------------------------------------------------------
class BemenetHiba(Exception):
    pass


def olvas(ut):
    try:
        with open(ut, encoding='utf-8', newline='') as f:
            return f.read()
    except OSError as hiba:
        raise BemenetHiba('nem olvasható: %s (%s)' % (ut, hiba))


def tsv_be(szoveg):
    """[{oszlop: ertek}] a `#` sorokat kihagyva; az első nem megjegyzés sor a fejléc. Csak split('\\t')."""
    sorok = [s for s in szoveg.split('\n') if s.strip() and not s.startswith('#')]
    if not sorok:
        return []
    fej = sorok[0].split('\t')
    ki = []
    for s in sorok[1:]:
        cellak = s.split('\t')
        cellak += [''] * (len(fej) - len(cellak))
        ki.append(dict(zip(fej, cellak)))
    return ki


def helylista_be(ut=HELYLISTA):
    return tsv_be(olvas(ut))


def fajta_terkep(ut=FAJTAK):
    """{(kulcs, osztaly, jelleg): HF-azonosító} a fajták táblájából (forras = kulcs)."""
    ki = {}
    for s in tsv_be(olvas(ut)):
        ki[(s['forras'], s['osztaly'], s['jelleg'])] = s['hibafajta']
    return ki


def sablon_szovegek(szoveg):
    """{kulcs: mondat} a sablontábla szövegéből."""
    return {s['kulcs']: s['mondat'] for s in tsv_be(szoveg) if s.get('kulcs')}


def z19_sablon(ref=Z19_REF):
    r = subprocess.run(['git', 'show', '%s:adat/lapgen_sablonok.tsv' % ref], cwd=ROOT, capture_output=True)
    if r.returncode != 0:
        raise BemenetHiba('a Z19-kori sablontábla nem olvasható (git show %s:adat/lapgen_sablonok.tsv)' % ref)
    return sablon_szovegek(r.stdout.decode('utf-8'))


def nyom_be(ut):
    """[(sor, kulcs, szoveg)] a nyomfájl TUDOMANYOS `hely` sorai; None, ha nincs nyomfájl."""
    if not os.path.exists(ut):
        return None
    sorok = olvas(ut).split('\n')
    fej = sorok[0].split('\t')
    ix = {k: i for i, k in enumerate(fej)}
    ki = []
    for s in sorok[1:]:
        c = s.split('\t')
        if len(c) < len(fej) or c[ix['tipus']] != 'hely' or c[ix['nezet']] != 'TUDOMANYOS':
            continue
        ki.append((c[ix['sor']], c[ix['kulcs']], c[ix['szoveg']]))
    return ki


def naplo_be(ut):
    """{b_id: sha256} az olvasási naplóból; üres, ha nincs."""
    if not os.path.exists(ut):
        return {}
    return {s['b_id']: s['sha256'] for s in tsv_be(olvas(ut)) if s.get('b_id')}


class Lap:
    """Egy lap egy könyvtárból: látható és nyers szöveg, nyom (kulcs-halmaz, (sor,kulcs)->szövegek), olvasási napló."""

    def __init__(self, konyvtar, azonosito):
        lex = os.path.join(os.path.expanduser(konyvtar), 'lexikon')
        md = olvas(os.path.join(lex, '%s_TUDOMANYOS.md' % azonosito))
        self.latszo = latszo(md)
        self.nyers = nyers(md)
        nyom = nyom_be(os.path.join(lex, '%s_nyom.tsv' % azonosito))
        self.van_nyom = nyom is not None
        self.kulcsok = {k for _s, k, _t in nyom} if nyom else set()
        self.mezok = {}
        for s, k, t in nyom or ():
            self.mezok.setdefault((s, k), []).append(t)
        self.naplo = naplo_be(os.path.join(lex, '%s_olvasasi_naplo.tsv' % azonosito))


# ---------------------------------------------------------------------------------------------------------------------
# osztályozás és döntés
# ---------------------------------------------------------------------------------------------------------------------
def forrasosztaly(kulcs, sablon_mai, sablon_z19):
    """A forrásosztály a `kulcs`-ból (a szabály táblája: a modul docstringje)."""
    if kulcs.startswith('idezet:'):
        return 'adat'
    if kulcs.startswith('proza:indoklas') or kulcs == 'proza:olvasoi_indoklas':
        return 'indoklas_mezo'
    if kulcs.startswith('proza:'):
        return 'proza'
    if kulcs in sablon_mai or kulcs in sablon_z19:
        return 'sablon'
    return 'ismeretlen'


def javitva_ok(h, osztaly, mai, z19, sablon_mai, sablon_z19):
    """Az eltűnt idézet javítottságának igazolása: (igaz/hamis, indok). Egy út elég."""
    kulcs = h['kulcs']
    if kulcs in ('', '-'):
        return False, ''   # a helylistában nincs kulcs: a kulcsra épülő igazolás nem alkalmazható
    if mai.van_nyom and kulcs not in mai.kulcsok:
        return True, 'a kulcs a mai nyomban már nem áll'
    if osztaly == 'sablon':
        if kulcs in sablon_mai and kulcs in sablon_z19 and sablon_mai[kulcs] != sablon_z19[kulcs]:
            return True, 'a sablonmondat megváltozott a Z19 óta'
        if kulcs not in sablon_mai:
            return True, 'a kulcs a mai sablontáblában nincs'
    elif osztaly in ('proza', 'indoklas_mezo'):
        if z19 is not None:
            regi = [latszo(t) for t in z19.mezok.get((h['sor'], kulcs), ()) if t.strip()]
            if regi and not any(r and r in mai.latszo for r in regi):
                return True, 'a mező Z19-kori szövege a mai lapon nincs (a forrás megváltozott)'
    elif osztaly == 'adat':
        b = kulcs.split(':', 1)[1]
        if z19 is not None and b in z19.naplo and b in mai.naplo and z19.naplo[b] != mai.naplo[b]:
            return True, 'a %s bemenet sha256-ja megváltozott a Z19 óta' % b
    return False, ''


def dont(h, osztaly, hf, mai, z19, sablon_mai, sablon_z19):
    """(állapot, ok) egy helyre: 'elo' / 'javitva' / 'nem_igazolt'."""
    if hf in FELTETELEK:
        v = FELTETELEK[hf](h, mai)
        if v is not None:
            return v, 'FELTETELEK[%s]' % hf
    q = latszo(h['idezet'])
    if (q and q in mai.latszo) or (h['idezet'].strip() and nyers(h['idezet']) in mai.nyers):
        return 'elo', ''
    ok, indok = javitva_ok(h, osztaly, mai, z19, sablon_mai, sablon_z19)
    if ok:
        return 'javitva', indok
    return 'nem_igazolt', 'eltűnt, igazolás nélkül'


def merd(lapok_dir, helyek=None, fajtak=None, z19_dir=Z19_LAPOK, z19_ref=Z19_REF, sablon_mai=None, sablon_z19=None,
         azonositok=LAPOK):
    """[{lap, sor, kulcs, fajtak, sulyossag, osztaly, allapot, ok, hf}] minden helyre (a `kulso` helyek `allapot=kulso`).
    A lapok hiánya BemenetHiba."""
    helyek = helylista_be() if helyek is None else helyek
    fajtak = fajta_terkep() if fajtak is None else fajtak
    sablon_mai = sablon_szovegek(olvas(SABLONTABLA)) if sablon_mai is None else sablon_mai
    sablon_z19 = z19_sablon(z19_ref) if sablon_z19 is None else sablon_z19
    mai, z19 = {}, {}
    for i in azonositok:
        mai[i] = Lap(lapok_dir, i)
        try:
            z19[i] = Lap(z19_dir, i) if z19_dir else None
        except BemenetHiba:
            z19[i] = None
    ki = []
    for h in helyek:
        if h['lap'] not in mai:
            continue
        osztaly = forrasosztaly(h['kulcs'], sablon_mai, sablon_z19)
        hf = fajtak.get((h['kulcs'], h['osztaly'], h['jelleg']), '')
        if h['alap'] == 'kulso':
            allapot, ok = 'kulso', 'nem a lapon látszik'
        else:
            allapot, ok = dont(h, osztaly, hf, mai[h['lap']], z19[h['lap']], sablon_mai, sablon_z19)
        tobbszor = mai[h['lap']].latszo.count(latszo(h['idezet'])) if latszo(h['idezet']) else 0
        if allapot == 'elo' and tobbszor > 1:
            ok = 'többértelmű: az idézet %d× áll a lapon' % tobbszor
        ki.append({'lap': h['lap'], 'sor': h['sor'], 'kulcs': h['kulcs'], 'fajtak': h['fajtak'],
                   'sulyossag': h['sulyossag'], 'osztaly': osztaly, 'allapot': allapot, 'ok': ok, 'hf': hf,
                   'tobbszor': tobbszor})
    return ki


# ---------------------------------------------------------------------------------------------------------------------
# összesítés, kimenet
# ---------------------------------------------------------------------------------------------------------------------
def osszesit(dontesek, lapok=LAPOK):
    """{(lap, osztaly, sulyossag): [elo, javitva, nem_igazolt]} és {(lap, sulyossag): kulso-darab}; az `osszes` kulcsokkal."""
    szam = {}
    kulso = {}

    def hozzaad(kulcs, i):
        szam.setdefault(kulcs, [0, 0, 0])[i] += 1

    for d in dontesek:
        if d['allapot'] == 'kulso':
            for l in (d['lap'], 'OSSZES'):
                for s in (d['sulyossag'], 'osszes'):
                    kulso[(l, s)] = kulso.get((l, s), 0) + 1
            continue
        i = ALLAPOTOK.index(d['allapot'])
        for l in (d['lap'], 'OSSZES'):
            for o in (d['osztaly'], 'osszes'):
                for s in (d['sulyossag'], 'osszes'):
                    hozzaad((l, o, s), i)
    return szam, kulso


def sorok_keszit(dontesek, regi_ok=None, lapok=LAPOK):
    """A táblasorok (listák) a fejléc nélkül. `regi_ok`: {(lap, osztaly, sulyossag): ok} a megőrzendő cellákhoz."""
    regi_ok = regi_ok or {}
    szam, kulso = osszesit(dontesek)
    sorok = []
    for l in tuple(lapok) + ('OSSZES',):
        for o in OSZTALYOK + ('osszes',):
            for s in SULYOK + ('osszes',):
                v = szam.get((l, o, s))
                if not v and not (o == 'osszes' and s == 'osszes'):
                    continue
                v = v or [0, 0, 0]
                sorok.append([l, o, s, v[0], v[1], v[2], '-', regi_ok.get((l, o, s), '')])
        for s in SULYOK + ('osszes',):
            if kulso.get((l, s)):
                sorok.append([l, 'kulso', s, '-', '-', '-', kulso[(l, s)], regi_ok.get((l, 'kulso', s), '')])
    return [[str(c) for c in sor] for sor in sorok]


def tabla_szoveg(dontesek, lapok_dir, regi_ok=None, ts=None):
    ts = ts or datetime.datetime.now().astimezone().isoformat(timespec='seconds')
    fej = ('# scope=%s (TUDOMANYOS nézet), lapok: %s | forras=naplok/F267_olvasoi_talalatok.tsv (%d hely, ebből %d kulso) × '
           '<lapok>/lexikon/<ID>_TUDOMANYOS.md + _nyom.tsv, döntés: eszkozok/lapgen_helyszam.py (él / javítva / eltűnt, ok nem igazolt) | ts=%s'
           % (','.join(LAPOK), lapok_dir, len(dontesek), sum(1 for d in dontesek if d['allapot'] == 'kulso'), ts))
    sorok = ['\t'.join(OSZLOPOK)] + ['\t'.join(s) for s in sorok_keszit(dontesek, regi_ok)]
    return fej + '\n' + '\n'.join(sorok) + '\n'


def tabla_be(szoveg):
    """({lap: elo} az `osszes/osszes` sorokból, {(lap, osztaly, sulyossag): ok})."""
    elo, ok = {}, {}
    for s in tsv_be(szoveg):
        ok[(s['lap'], s['forrasosztaly'], s['sulyossag'])] = s.get('ok', '')
        if s['forrasosztaly'] == 'osszes' and s['sulyossag'] == 'osszes' and s['elo'].isdigit():
            elo[s['lap']] = int(s['elo'])
    return elo, ok


def elo_laponkent(dontesek):
    szam, _k = osszesit(dontesek)
    return {l: szam.get((l, 'osszes', 'osszes'), [0, 0, 0])[0] for l in LAPOK}


def elo_sulyonkent(dontesek):
    szam, _k = osszesit(dontesek)
    return {l: [szam.get((l, 'osszes', s), [0, 0, 0])[0] for s in SULYOK] for l in LAPOK}


# ---------------------------------------------------------------------------------------------------------------------
# kapu, PR-törzs
# ---------------------------------------------------------------------------------------------------------------------
def alap_tabla_szoveg(alap_ref, tabla_ut):
    """(szöveg, forrás-leírás) a viszonyítási táblához: a merge-base verzió, hiányában a munkafabeli fájl."""
    r = subprocess.run(['git', 'merge-base', alap_ref, 'HEAD'], cwd=ROOT, capture_output=True, encoding='utf-8')
    if r.returncode == 0:
        b = r.stdout.strip()
        g = subprocess.run(['git', 'show', '%s:%s' % (b, TABLA_REL)], cwd=ROOT, capture_output=True)
        if g.returncode == 0:
            return g.stdout.decode('utf-8'), 'a(z) %s merge-base (%s) táblája' % (alap_ref, b[:8])
    return olvas(tabla_ut), 'a munkafabeli tábla (az alapon még nincs tábla)'


def kapu_dont(mai_elo, alap_elo, munka_ok, leiras=''):
    """(kilépési kód, üzenetek): laponként az `elo` nem nőhet; növekedés csak a munkafabeli tábla `jóváhagyta: DT…` jegyével."""
    uzenetek, kod, fogyott = [], 0, False
    for l in LAPOK:
        if l not in alap_elo:
            uzenetek.append('HIBA  %s: a viszonyítási táblában nincs `osszes` sor (%s)' % (l, leiras))
            kod = 1
            continue
        m, a = mai_elo.get(l, 0), alap_elo[l]
        if m > a:
            if JOVAHAGYAS_RX.search(munka_ok.get((l, 'osszes', 'osszes'), '')):
                uzenetek.append('RENDBEN  %s: %d -> %d (nőtt, de a táblában „%s”)' % (
                    l, a, m, munka_ok[(l, 'osszes', 'osszes')]))
            else:
                uzenetek.append('HIBA  %s: az élő hibahelyek száma nőtt: %d -> %d, jóváhagyás nélkül (a tábla `ok` oszlopában '
                                '`jóváhagyta: DT…` kell)' % (l, a, m))
                kod = 1
        elif m < a:
            fogyott = True
            uzenetek.append('RENDBEN  %s: %d -> %d (fogyott)' % (l, a, m))
        else:
            uzenetek.append('RENDBEN  %s: %d (változatlan)' % (l, m))
    if fogyott and kod == 0:
        uzenetek.append('A szám fogyott: `python eszkozok/lapgen_helyszam.py --lapok <DIR> --ir` kell a tábla frissítéséhez.')
    return kod, uzenetek


def pr_torzs_ellenor(szoveg, mai_elo):
    """(kilépési kód, üzenet): a PR-törzs első sorának `Mérce: hibahely T/H/I a/b/c` mezője a szkript `elo` számaival."""
    elso = szoveg.lstrip('﻿').split('\n', 1)[0].strip()
    m = MERCE_RX.match(elso)
    if not m:
        return 1, 'HIBA  a PR-törzs első sora nem `Mérce: hibahely T/H/I <t>/<h>/<i>` alakú: %r' % elso[:80]
    kapott = tuple(int(x) for x in m.groups())
    vart = tuple(mai_elo[l] for l in LAPOK)
    if kapott != vart:
        return 1, 'HIBA  a PR-törzs mércéje (%s) eltér a szkript számától (%s)' % (
            '/'.join(map(str, kapott)), '/'.join(map(str, vart)))
    return 0, 'RENDBEN  a PR-törzs mércéje egyezik: T/H/I %s' % '/'.join(map(str, vart))


# ---------------------------------------------------------------------------------------------------------------------
def munkafa_kimenet(gyoker=ROOT):
    """A `--general` kimeneti könyvtára: munkafánként saját (a munkafa neve és az útja hash-e), hogy a közös, akár napokkal régebbi
    `~/.pardes/gyors_proba`-t ne mérje a kapu, és két munkafa ne írja egymás lapját (E1)."""
    gyoker = os.path.abspath(gyoker)
    return os.path.join(HELYSZAM_KIMENETEK, '%s_%s' % (os.path.basename(gyoker) or 'gyoker',
                                                       hashlib.sha1(gyoker.encode('utf-8')).hexdigest()[:8]))


def lapot_general(lapok_dir):
    """A három lap generálása a gyors próbával a `lapok_dir`-be (a régi lapok előbb törlődnek: a bukott generálás ne maradjon észrevétlen).
    A gyors próba kilépési kódja nem számít (a hibafajta-találat nem a helyszám hibája); az számít, hogy a lapok és nyomok megvannak.
    Visszaad: None, ha kész, különben a hibaüzenet."""
    lex = os.path.join(os.path.expanduser(lapok_dir), 'lexikon')
    for i in LAPOK:
        for v in ('TUDOMANYOS.md', 'nyom.tsv'):
            try:
                os.remove(os.path.join(lex, '%s_%s' % (i, v)))
            except OSError:
                pass
    r = subprocess.run([sys.executable, os.path.join(ROOT, 'eszkozok', 'lapgen_gyors_proba.py'), '--kimenet', os.path.expanduser(lapok_dir),
                        '--peldak', '0'], cwd=ROOT, capture_output=True, encoding='utf-8', errors='replace')
    hianyzik = [i for i in LAPOK for v in ('TUDOMANYOS.md', 'nyom.tsv')
                if not os.path.exists(os.path.join(lex, '%s_%s' % (i, v)))]
    if hianyzik:
        return 'a lapok generálása nem sikerült (a gyors próba kilépési kódja %d): %s' % (
            r.returncode, (r.stderr or r.stdout).strip()[-300:])
    return None


def lap_kor(lapok_dir):
    """A három TUDOMANYOS lap közül a legrégebbi életkora (a kapu a gyors próba kimenetét méri: az elavult lap hamis számot ad)."""
    import time
    kor = [time.time() - os.path.getmtime(os.path.join(lapok_dir, 'lexikon', '%s_TUDOMANYOS.md' % i)) for i in LAPOK]
    return '%.1f óra' % (max(kor) / 3600.0)


def hely_tsv_ir(ut, dontesek, cimke, hozzaad):
    uj = not (hozzaad and os.path.exists(ut) and os.path.getsize(ut) > 0)
    with open(ut, 'a' if hozzaad else 'w', encoding='utf-8', newline='\n') as f:
        if uj:
            f.write('\t'.join(HELY_OSZLOPOK) + '\n')
        for d in dontesek:
            f.write('\t'.join([cimke, d['lap'], d['sor'], d['kulcs'], d['fajtak'], d['sulyossag'], d['osztaly'], d['allapot'],
                               d['ok']]) + '\n')


def main(argv=None):
    ap = argparse.ArgumentParser(description='A lapon látható, még élő hibahelyek gépi száma (F282).')
    ap.add_argument('--lapok', default=None, help='a lapok könyvtára (alap: ~/.pardes/gyors_proba; `--general`-nál a munkafa saját könyvtára)')
    ap.add_argument('--general', action='store_true', help='a három lapot maga generálja a gyors próbával a `--lapok` (alap: a munkafa saját) könyvtárba')
    ap.add_argument('--z19-lapok', default=Z19_LAPOK)
    ap.add_argument('--z19-ref', default=Z19_REF)
    ap.add_argument('--sablon-tabla', default=SABLONTABLA, help='a mai sablontábla (teszthez)')
    ap.add_argument('--z19-sablon-tabla', help='a Z19-kori sablontábla fájlja a git-hivatkozás helyett (teszthez)')
    ap.add_argument('--helylista', default=HELYLISTA)
    ap.add_argument('--tabla', default=TABLA)
    ap.add_argument('--hianyzo-kihagy', action='store_true')
    ap.add_argument('--ir', action='store_true')
    ap.add_argument('--kapu', action='store_true')
    ap.add_argument('--alap-ref', default='origin/main')
    ap.add_argument('--alap-tabla')
    ap.add_argument('--pr-torzs', metavar='FILE')
    ap.add_argument('--hely-tsv', metavar='FILE')
    ap.add_argument('--hozzaad', action='store_true')
    ap.add_argument('--cimke')
    a = ap.parse_args(argv)
    a.lapok = a.lapok or (munkafa_kimenet() if a.general else ALAP_LAPOK)
    lapok_dir = os.path.expanduser(a.lapok)
    if a.general:
        hiba_ = lapot_general(lapok_dir)
        if hiba_:
            print('HIBA: %s' % hiba_, file=sys.stderr)
            return 2
    hianyzik = [os.path.join(lapok_dir, 'lexikon', '%s_%s' % (i, v)) for i in LAPOK for v in ('TUDOMANYOS.md', 'nyom.tsv')
                if not os.path.exists(os.path.join(lapok_dir, 'lexikon', '%s_%s' % (i, v)))]
    if hianyzik:
        uzenet = ('nincs friss lap a(z) %s alatt (hiányzik: %d fájl, pl. %s); előbb a gyors próba: '
                  'python eszkozok/lapgen_gyors_proba.py' % (lapok_dir, len(hianyzik), os.path.basename(hianyzik[0])))
        if a.hianyzo_kihagy:
            print('KIHAGYVA helyszám: %s' % uzenet)
            return 0
        print('HIBA: %s' % uzenet, file=sys.stderr)
        return 2
    try:
        helyek = helylista_be(a.helylista)
        z19_sablon_ = sablon_szovegek(olvas(a.z19_sablon_tabla)) if a.z19_sablon_tabla else None
        dontesek = merd(lapok_dir, helyek=helyek, z19_dir=os.path.expanduser(a.z19_lapok), z19_ref=a.z19_ref,
                        sablon_mai=sablon_szovegek(olvas(a.sablon_tabla)), sablon_z19=z19_sablon_)
    except BemenetHiba as hiba:
        print('HIBA: %s' % hiba, file=sys.stderr)
        return 2
    elo = elo_laponkent(dontesek)
    regi_ok = {}
    if os.path.exists(a.tabla):
        regi_ok = tabla_be(olvas(a.tabla))[1]
    szoveg = tabla_szoveg(dontesek, a.lapok, regi_ok)
    if a.ir:
        with open(a.tabla, 'w', encoding='utf-8', newline='\n') as f:
            f.write(szoveg)
        print('megírva: %s' % a.tabla)
    else:
        sys.stdout.write(szoveg)
    ki = sys.stdout if a.ir else sys.stderr   # stdout-on csak a tábla áll, hogy átirányítva TSV maradjon
    if a.hely_tsv:
        hely_tsv_ir(a.hely_tsv, dontesek, a.cimke or os.path.basename(os.path.normpath(lapok_dir)), a.hozzaad)
    print('élő hibahely T/H/I %s' % '/'.join(str(elo[l]) for l in LAPOK), file=ki)
    kod = 0
    if a.kapu:
        try:
            if a.alap_tabla:
                alap_szoveg, leiras = olvas(a.alap_tabla), 'a megadott alap-tábla'
            else:
                alap_szoveg, leiras = alap_tabla_szoveg(a.alap_ref, a.tabla)
            munka_ok = tabla_be(olvas(a.tabla))[1] if os.path.exists(a.tabla) else {}
        except BemenetHiba as hiba:
            print('HIBA: %s' % hiba, file=sys.stderr)
            return 2
        print('kapu: viszonyítás: %s; a lapok kora: %s' % (leiras, lap_kor(lapok_dir)), file=ki)
        k, uzenetek = kapu_dont(elo, tabla_be(alap_szoveg)[0], munka_ok, leiras)
        for u in uzenetek:
            print(u, file=ki)
        kod = max(kod, k)
    if a.pr_torzs:
        try:
            torzs = olvas(a.pr_torzs)
        except BemenetHiba as hiba:
            print('HIBA: %s' % hiba, file=sys.stderr)
            return 2
        k, uzenet = pr_torzs_ellenor(torzs, elo)
        print(uzenet, file=ki)
        kod = max(kod, k)
    return kod


if __name__ == '__main__':
    sys.exit(main())
