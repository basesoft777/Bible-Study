# -*- coding: utf-8 -*-
"""F241 KI22.18: a Károli-szó háló ÖSSZESÍTŐ sorai (adat/jeloltek.tsv) gépi ellenőrzése és mondatmintája.

Funkció (DT548, DT564, DT683): pozitív cél: kimaradt-e hely a motívumból; negatív cél: határrajz (ugyanaz a magyar szó,
más lexéma). A szkript NEM ítél a sorokról és nem írja a jeloltek.tsv-t. Kimenet: KAROLI_HALO.md,
karoli_sorlista.jsonl és besorolas_eltetesek.jsonl.

Lexémát csak akkor javasol („biztos”), ha a vers Károli-szavának MINDEN előfordulásához a Károli–Strong párosítás
(adat/karoli_strong/parok_*.tsv, modell-kimenet) pontosan egy tartalmi Strong-számot ad, és (a) ugyanaz a magyar szó
(szótári alak) legalább két MÁSIK versben is ugyanahhoz a lexémához van párosítva, vagy (b) a lexéma magyar szótári
jelentésében (adat/glosszak_heber_hu.tsv; görög: adat/forditasok.tsv TBESG glosszak_hu) szerepel a szó. Minden más:
„olvasandó” (lexéma nélküli mondat). A vers TAHOT/TAGNT-szavai nem bizonyíték: a pár eleve azokból választ.

TSV: split('\t'); csv modul nincs."""
import collections
import datetime
import glob
import json
import os
import re
import sys
import unicodedata

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
GY = os.path.dirname(os.path.dirname(ITT))
sys.path.insert(0, os.path.join(GY, 'eszkozok'))
import teljesseg_meres as TM  # noqa: E402
import kiejtes_szoveg as KSZ  # noqa: E402

KIMENET = os.path.join(ITT, 'KAROLI_HALO.md')
JSONL = os.path.join(ITT, 'besorolas_eltetesek.jsonl')
SORLISTA = os.path.join(ITT, 'karoli_sorlista.jsonl')
MOTIVUMOK = ('HAMART-001', 'TEREMT-001', 'ALVIL-001')
MERES = {'HAMART-001': 'naplok/F123_teljesseg_HAMART-001.tsv',
         'TEREMT-001': 'naplok/F239_U1_TEREMT-001_teljesseg.tsv',
         'ALVIL-001': 'naplok/F123_teljesseg_ALVIL-001.tsv'}
BLOKKFAJL = {'HAMART-001': 'naplok/F123_teljesseg_HAMART-001_blokkok.tsv',
             'TEREMT-001': 'naplok/F239_U1_TEREMT-001_teljesseg_blokkok.tsv',
             'ALVIL-001': 'naplok/F123_teljesseg_ALVIL-001_blokkok.tsv'}

# HAMART csoport → a Károli-szóalak mintája (a mérés szóalakjainak csoportba sorolásához)
HAMART_CSOPORT = {
    'átok': r'^(átok|átkoz|elátkoz|megátkoz)',
    'romlás': r'^(roml|megront|elront|romol|megromol)',
    'erőszak': r'^erőszak',
    'tövis': r'^tövis',
}
# az ALVIL-sorok mondatában megnevezett lexémacsoportok (naplok/F123_ALVIL2_u2b.py BLOKK)
ALVIL_ALLITAS = {
    'tehom': {'H8415', 'G0012'},
    'verem': {'H0953', 'H7845'},
    'temetkezes': {'H6913', 'H6900', 'H6912', 'G3419', 'G3418', 'G5028'},
    'siras': {'H1058', 'H1065', 'H5594', 'H4553', 'H1832', 'H3213', 'H0056', 'G2799', 'G2805', 'G3996'},
    'egyeb': set(),
}
# HAMART: szópár-tagok és görög átok-/romlás-család, amelyek a teljesség-mérés Strong-listájában NINCSENEK
# (csak jelzés, nem hiba)
HAMART_JELZETT = {'H1863', 'G0173', 'G5146', 'G0331', 'G0332', 'G0685', 'G2652', 'G2653', 'G2672', 'G0861',
                  'G0862', 'G2704'}

# a funkción kívüli (túllépő) részek: (típuskód, minta)
TULLEPO = (
    ('F', r'de a gépi glossza-illesztés nem talált a Károli-szó jelentéskörébe eső héber/görög szót'),
    ('V', r'ezért (?:egyik sem|nem) tartoz[^.;]*'),
    ('V', r'A kritérium szava nélkül a versek nem tartoznak a motívumba'),
    ('V', r'A láncra való visszautalás nélkül a vers nem tartozik a motívumba'),
    ('S', r'A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll'),
    ('M', r'Ugyanez a vers a teljes keresés egy másik csoportjában is szerepel'),
    ('M', r'a teljes lista a lap készítőinek módszertani naplójában'),
    ('R', r'A „kút” a φρέαρ \(phrear\)'),
    ('R', r'A „verem” a [^.]*(?=\. )'),
    ('R', r'az „áradat” a שִׁבֹּלֶת \(sibbólet\) megfelelője'),
    ('R', r'A Jób 41:31-ben a görög fordítás erre a szóra.*?sem ἄβυσσος-t hoz'),
    ('R', r'A Mt 7:16-ban a bogáncs szava is áll.*?\(l\. a következő sort\)'),
    ('R', r'a Septuaginta többlete: a görög fordítás itt ἄβυσσος-t hoz'),
    ('O', r'a farizeusok mondják a sokaságról, hogy „átkozott”'),
    ('O', r'ez emberi átkozódás, a genezisi láncra való visszautalás nélkül'),
    ('O', r'egymagában a tövis szava nem a motívum szava'),
    ('O', r'de a vers nem utal vissza a láncra: a tárgya a fa felismerése a gyümölcséről, nem a föld átka'),
    ('O', r'a kozmikus mélység'),
)
TIPUSNEV = {'F': 'folyamatállítás', 'V': 'verdikt-/záró tagmondat', 'S': 'motívumhatár-általánosítás',
            'M': 'meta-megjegyzés (napló, másik csoport)', 'R': 'mellékmegjegyzés más szóról vagy versről',
            'O': 'ok-, illetve magyarázó állítás'}

ELLENORZES = """## Ellenőrzés

Opus-ellenőr köre (az ellenőr adata, nem a generátor mérése): 30 verses vak minta, a „biztos” javaslatok közül 24/25 \
helyes; 4 eltérést talált, mind javítva a generátorban (tesztekkel): (1) a Károli-szó minden előfordulása számít (Mt \
23:29, Jer 8:21, Ez 32:23); (2) Mt 2:18 bizonytalan; (3) Mk 7:26 „síro-fenicziai” nem a „sír” szó; (4) Luk 6:25 \
bizonytalan. **A vak minta a régi szabállyal készült** (angol glossza-szűrővel, a javítások előtti változaton); a mostani \
(a)/(b) szabályon nem ismételték, a 24/25 erre nem vonatkozik."""

# „Besorolási módszer cikkenként” (leírás; a hivatkozott sorszámok a 2026-12-23-i fájlokra)
MODSZER = """## Besorolási módszer cikkenként

Leírás a repó fájljai alapján; semmit nem javít. „Nem állapítható meg”: a repóban nem találtam tanút.

### ALVIL-001
- Károli-háló blokkok: **szkript, Strong-halmazos elsőbbség** (nem glossza, nem párosítás): a vers az első olyan blokkba kerül (tehóm → verem → temetkezés → sírás → egyéb), amelynek valamelyik Strongja a versben áll, függetlenül attól, hogy a Károli-szó azt fordítja-e: `naplok/F123_ALVIL2_u2b.py` 38. sor (`BLOKK`) és 73. sor. Döntés: DT564 (`naplok/F123_ALVIL2_naplo.md` 28. sor körül: „a besorolás a vers Strongjai szerint, gépi”).
- Volt egy külön glossza-mintás osztályozás is (`naplok/F123_ALVIL2_karoli_osztaly.py`, kimenet `..._karoli_osztaly.tsv`), a 20 osztálytalan vers „kézzel olvasva” (`naplok/F123_teljesseg_ALVIL-001.md` 39. sor). A jelöltsorok blokkjai nem ebből, hanem az `u2b` szkriptből vannak.
- A blokkverseket ember vagy modell versenként átolvasta-e: nem állapítható meg.

### ANTROP-001
- **Szkript, a versben álló Strongok szerinti elsőbbségi osztály** (nem glossza, nem párosítás): `naplok/F123_ANTROP2_osztaly.py` 30. sor (`OSZTALYOK`), 45. sor (`osztaly`). A blokklista `halok` oszlopa mutatja a hálót; a Károli-háló versei a héber/görög Strong szerint kerülnek osztályba (ha egyik sem áll: `mas_heber`/`mas_gorog`).
- Kézi/modell versenkénti olvasás: a `naplok/F123_ANTROP2_naplo.md` csak a 12 egyenkénti jelölt elbírálását és a 11 blokk-sort rögzíti; a blokkversek átolvasására tanú nincs → nem állapítható meg.

### HAMART-001
- Károli-háló blokkok: **szkript, angol glossza-minta**: a Károli-szóalak a `reszlet` elejéről kap osztályt (átok / romlás / erőszak / tövis), majd a vers MINDEN olyan Strongja blokkot kap, amelynek glosszája az osztály mintájára illik (egy vers több blokkban is lehet; a szó és a Strong közti kapcsolatot nem vizsgálja): `naplok/F123_HAMART2_u1_blokkok.py` 30. sor (`KAROLI_OSZTALY`), 89–108. sor. Karoli–Strong párosítást nem használ.
- A „a … szót fordítja” mondat ugyanebből a szkript-sablonból ered; a záró mondatot a `naplok/F123_HAMART3_u2_adat.py` 126. és 182. sora cserélte. Döntés: DT683 (D), a Károli- és szótár-blokkok együtt elutasítva (`naplok/F123_HAMART3_naplo.md` 24. sor).
- Kézi olvasás: a `F123_HAMART3_naplo.md` 15. sora a **Strong**-blokkok gépi mintájának 42 versére mondja; a Károli-blokkok verseinek átolvasására nincs tanú → nem állapítható meg.

### ISTENTISZT-001 (külön)
- Osztályozás: **szkript, tokensorrendi Strong-minta** (`naplok/F123_ISTTELJ_meres.py` 42. sor `kifejezes`, 57. sor `osztaly`), elsőbbségi sorrend: H7121 után 8 tokenen belül H8034 → `besem_JHVH_nelkul` (ha H9003 előzi meg) vagy `elnevezes_nev`; G1941 → `epikaleo_onoma_nelkul`; H7121 + H8034 → `kulon_kontextus`; H7121 → `qara_nev_nelkul`; egyik sem → `mas_lexema`. **Nem glossza-minta, nem párosítás.**
- A Károli-háló: `segítségül`; `hív` ∧ `név`; `kiált` ∧ `név` (29–30. sor, 94–97. sor). A `mas_lexema` mondata („a Károli hív, kiált vagy segítségül szava … más héber vagy görög szót fordít”) annyiból következik a szkriptből, hogy a versben nincs H7121 és G1941; azt, hogy a Károli-szó melyik szót fordítja, a szkript nem vizsgálta, és lexémát nem nevez meg.
- A jelöltsorok szövege: `naplok/F123_TUD1B_isttelj_sorok.py` (`OSZTALY` tábla, DT681), osztályonként egy sablonmondat.
- A 2. kiadásnál újramérés szigorúbb ÚSZ-feltétellel (`naplok/F194_teljesseg_meres.py` 30. sor), de az összesítő sorok továbbra is az F123-as blokkfájlra hivatkoznak (uo. 7–8. és 11–14. sor).
- `lxx_szenvedo_hely` (14 vers): **kézzel megadott verslista**, „értelmező ítélet” (`naplok/F194_lxx_jeloltek.py` 7. és 36. sor), a LXX-híd scan verseiből; a végző modell ebben a fájlban nincs megnevezve.
- Az öt gépi osztály verseit ember vagy modell versenként átolvasta-e: nem állapítható meg.

### TEREMT-001
- **Szkript, angol glossza-minta** (mint a HAMART): `naplok/F239_U1_02_osztaly.py` 14–15. sor (`GLOSSZA`, `CSOPORT`), 41. sor; glossza-találat nélkül `osztálytalan:<csoport>`. Párosítást nem használ.
- Utána **modell-átnézés**: „A gépi lexéma-hozzárendelést versenként átnéztem; öt egyverses blokknál a ténylegesen fordított szó áll az indoklásban” (`naplok/F239_naplo.md` 8. sor; U2, `claude-opus-5-5`, uo. 5. sor). Végrehajtó: `naplok/F239_U2_jelolt_dontes.py`.

### TEREMT-002
- Károli-szó háló, teljesség-mérés, blokk- vagy összesítő sor **nincs** (nincs `teljesseg_TEREMT-002` fájl, a `jeloltek.tsv`-ben nincs „Összesítő” kezdetű TEREMT-002-sor).
- A jelöltek forrása H8414-scan, TSK, Károli-kereszthivatkozás (`jeloltek.tsv` `forras_kereses`); soronkénti minősítés a `naplok/T2_TEREMT002_minosites.tsv` (1. sor: „T2.1 minősítés, a 2026.09.25-i döntés szerint”; brief: `TEREMT002_KUTATAS_BRIEF.md` 111. sor: jelöltenkénti javaslat, döntésre). A minősítést végző modell soronként: nem állapítható meg (a brief a fő szálra Opust ír elő, 18. sor).
"""


# A Károli-szó tövének MINDEN előfordulása a versben (nem csak a mérésben felsorolt szóalak); igekötővel is.
_IK = r'(?:meg|el|ki|be|fel|le|össze|szét|vissza|által)?'
TO = {
    'átok': _IK + r'(?:átok|átkoz|átkot$|átka(?:$|i|it|t|d|m)|átkaid|átkul)',
    'romlás': _IK + r'(?:roml|romol)|(?:meg|el)ront',
    'erőszak': _IK + r'erőszak',
    'tövis': r'tövis',
    'teremt': r'mély|örvény|fenék',
    'sír': _IK + r'sír',
    'mélység': r'mélység',
    'koporsó': r'koporsó',
}
ALVIL_TOVEK = {'tehom': ('mélység',), 'verem': ('sír', 'mélység'), 'temetkezes': ('sír', 'koporsó'),
               'siras': ('sír',), 'egyeb': ('sír', 'mélység', 'koporsó')}
KOTOJELES = re.compile(r'[^\W\d_]+(?:-[^\W\d_]+)*')
# az ellenőr (Opus) által vitathatónak ítélt hozzárendelés: nem „biztos”
VITATOTT = {('ALVIL-001', 'Luk 6:25'): 'vitatható: „sírni és jajgatni” — πενθήσετε καὶ κλαύσετε, a „sírni” szóhoz '
                                       'rendelt görög szó nem dönthető el (Opus-ellenőr)'}


def to_minta(mid, blokk):
    if mid == 'HAMART-001':
        t = (blokk.split('|')[0],)
    elif mid == 'TEREMT-001':
        t = ('teremt',)
    else:
        t = ALVIL_TOVEK[blokk]
    return re.compile(r'^(?:%s)' % '|'.join(TO[x] for x in t))


def elofordulasok(szoveg, minta, alakok=()):
    """[(szóalak, összetett_e)]: a tő (vagy a felsorolt szóalak) minden előfordulása. Kötőjeles szónál az első tag
    számít; a „síro-” (síro-fenicziai) nem a „sír” szó."""
    felsorolt = {a.lower() for a in alakok}
    ki = []
    for t in KOTOJELES.findall(szoveg):
        elso = t.split('-')[0]
        if t.lower().startswith('síro-'):
            continue
        if minta.search(elso.lower()) or elso.lower() in felsorolt:
            ki.append((elso, '-' in t))
    return ki


def olvas_sorok(ut):
    with open(os.path.join(GY, ut), encoding='utf-8') as f:
        return [s for s in f.read().split('\n') if s and not s.startswith('#')]


def tabla(ut):
    s = olvas_sorok(ut)
    fej = s[0].split('\t')
    return [dict(zip(fej, x.split('\t'))) for x in s[1:]]


def jeloltek_beolvas():
    """Fizikai sorszámmal (1-től) ellátott jelöltsorok."""
    with open(os.path.join(GY, 'adat', 'jeloltek.tsv'), encoding='utf-8') as f:
        L = f.read().split('\n')
    fej, ki = None, []
    for i, s in enumerate(L, 1):
        if not s or s.startswith('#'):
            continue
        c = s.split('\t')
        if fej is None:
            fej = c
            continue
        r = dict(zip(fej, c))
        r['_sor'] = i
        ki.append(r)
    return ki


def osszesito_e(r):
    return r['indoklas'].startswith('Összesítő') and r['dontes'] == 'elutasítva'


def korbe_tartozik(r):
    if not osszesito_e(r):
        return False
    fk = r['forras_kereses']
    if r['id'] in ('HAMART-001', 'TEREMT-001'):
        return 'halo=karoli' in fk
    if r['id'] == 'ALVIL-001':
        return 'Károli-szó háló, blokk-kizárás' in fk
    return False


def versszam(fk):
    m = re.search(r'(\d+) vers', fk.split(' | ')[0])
    return int(m.group(1)) if m else None


def blokk_kulcs(fk):
    m = re.search(r'blokk=([^,)]+)', fk)
    return m.group(1) if m else None


def norm_hely(h):
    return re.sub(r'^JSir ', 'Sir ', h.strip())


def blokk_versei(vers_lista, fk, kulon_versek):
    """(megtartott, kivett): verset csak akkor veszünk ki, ha a forrás-mező mondja (DT1169)."""
    if 'külön sorban áll' not in fk:
        return list(vers_lista), []
    return ([v for v in vers_lista if v not in kulon_versek], [v for v in vers_lista if v in kulon_versek])


def tisztit(szo):
    return ''.join(c for c in szo if c.isalpha()).lower()


def lexema_vers(alakok, parok, tokenek, grammatikai, tamogatas):
    """(biztos_e, Strong-halmaz, ok, bizonyítékok). alakok: a Károli-szó minden előfordulása a versben; parok:
    [(hu_sorszam, hu_szo, strong, ...)]; tokenek: a vers Strong-számai; tamogatas(szóalak, strong) → az (a) vagy (b)
    feltétel bizonyítéka (dict) vagy None."""
    kell = collections.Counter(tisztit(a) for a in alakok)
    alak = {tisztit(a): a for a in alakok}
    elof = collections.OrderedDict()
    for p in parok:
        n, hu, s = p[:3]
        if tisztit(hu) in kell:
            elof.setdefault((n, tisztit(hu)), set()).add(s)
    van = collections.Counter(h for _, h in elof)
    if not elof or any(van[h] < n for h, n in kell.items()):
        return False, set(), 'a szónak nem minden előfordulásához van Károli–Strong párosítás', []
    ki, bizonyitekok = set(), []
    for (_, hu), ss in elof.items():
        tartalmas = {s for s in ss if s not in grammatikai}
        if len(tartalmas) != 1:
            return False, ki | tartalmas, 'a pár nem pontosan egy tartalmi szót ad (%s)' % (
                '+'.join(sorted(tartalmas)) or 'csak grammatikai szó'), []
        st = next(iter(tartalmas))
        if st not in tokenek:
            return False, ki | tartalmas, 'a párosított %s nem áll a vers szavai közt' % st, []
        b = tamogatas(alak[hu], st)
        if b is None:
            return False, ki | tartalmas, ('%s: sem (a) két másik vers, sem (b) magyar szótári jelentés nem '
                                           'támasztja alá' % st), []
        ki.add(st)
        bizonyitekok.append(b)
    return True, ki, '', bizonyitekok


def tulleposek(mondat_):
    """[(kód, a szó szerinti részlet)] a mondatban, a szövegbeli sorrendben."""
    ki = []
    for kod, minta in TULLEPO:
        for m in re.finditer(minta, mondat_):
            ki.append((m.start(), kod, m.group(0)))
    return [(k, t) for _, k, t in sorted(ki)]


def elotag(indoklas):
    m = re.match(r'Összesítő sor \d+ versre \([^)]*\): ', indoklas)
    return m.group(0) if m else None


def nevelo(szo):
    return 'az' if szo[:1].lower() in 'aáeéiíoóöőuúüű' else 'a'


def mondat(elo, n, szavak, lexemak=None, zaro=False):
    """A mondatminta: lexemak = ['az ἀπώλεια (apóleia)', …] (biztos) vagy None (lexéma nélkül)."""
    elo = re.sub(r'sor \d+ versre', 'sor %d versre' % n, elo)
    hol = 'itt' if n == 1 else 'ezekben a versekben'
    sz = ', illetve '.join('„%s”' % x for x in szavak)
    if lexemak:
        t = 'a Károli %s szava %s %s fordítása, nem a motívum szaváé' % (sz, hol, ' és '.join(lexemak))
    else:
        t = 'a Károliban %s %s szó áll, de a motívum saját szava %s nem áll' % (
            nevelo(szavak[0]), sz, 'a versben' if n == 1 else 'a versekben')
    if zaro:
        t += ', ezért %s tartozik a motívumhoz' % ('a vers nem' if n == 1 else 'egyik sem')
    return elo + t + '.'


def alap(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s)
                   if unicodedata.category(c) != 'Mn' and c != '־')


def szamlista(s):
    s = list(s)
    return ', '.join(s) if s else '—'


class Adat:
    def __init__(self):
        self.jel = jeloltek_beolvas()
        self.karoli = {r['Igehely']: r['Károli-szöveg (teljes vers)'] for r in tabla('konkordancia/Karoli_1908.tsv')}
        self.szoto = TM.szotari_tabla(os.path.join(GY, 'adat', 'szoto', 'karoli_szotari_alak.tsv'))
        self.tok = collections.defaultdict(dict)
        self.tokalak = collections.defaultdict(list)
        self.lemma = {}
        self.szavak = collections.defaultdict(list)
        for ut in ('konkordancia/TAHOT_kivonat.tsv', 'konkordancia/TAGNT_kivonat.tsv'):
            for r in tabla(ut):
                v, s = r['Igehely'], r['Strong-szám']
                gl = r.get('Rövid jelentés', '') + ' ' + r.get('Angol tükörfordítás', '')
                self.tok[v][s] = self.tok[v].get(s, '') + ' ' + gl
                self.tokalak[v].append({'strong': s, 'alak': r.get('Ragozott alak', ''), 'szoto': r.get('Szótő', ''),
                                        'glossza': r.get('Rövid jelentés', ''),
                                        'angol': r.get('Angol tükörfordítás', ''),
                                        'forras': os.path.basename(ut)})
                self.lemma.setdefault(s, r.get('Szótő', ''))
                self.szavak[v].append((alap(r.get('Szótő', '')), s))
        self.parok = collections.defaultdict(list)
        for ut in sorted(glob.glob(os.path.join(GY, 'adat', 'karoli_strong', 'parok_*.tsv'))):
            for r in tabla(os.path.relpath(ut, GY)):
                self.parok[r['vers']].append((r['hu_sorszam'], r['hu_szo'], r['strong'], r['bizonyossag'],
                                              r.get('er_szo', ''), os.path.basename(ut)))
        self.gramm = {r['strong'] for r in tabla('adat/grammatikai_strongok.tsv')}
        self.glossza = collections.defaultdict(list)
        for r in tabla('adat/glosszak_heber_hu.tsv'):
            if r['fo'] == 'igen':
                self.glossza[r['strong']].append((r['glossza_hu'], 'glosszak_heber_hu.tsv'))
        for r in tabla('adat/forditasok.tsv'):
            if r['szotar'] == 'TBESG' and r['mezo'] == 'glosszak_hu' and r['jelentes_szam'] == 'rovid':
                self.glossza[r['strong']].append((r['forditas_hu'], 'forditasok.tsv TBESG glosszak_hu'))
        # (magyar szótári alak, Strong) → versek, ahol a pár ezt a szót egyetlen tartalmi szóként erre a Strongra adja
        egy = collections.defaultdict(set)
        for v, pl in self.parok.items():
            for p in pl:
                if p[2] not in self.gramm:
                    egy[(v, p[0], p[1])].add(p[2])
        self.parindex = collections.defaultdict(set)
        for (v, _, hu), ss in egy.items():
            if len(ss) == 1:
                self.parindex[(self.to(hu), next(iter(ss)))].add(v)
        self.meres, self.strong_halmaz, self.lemmak = {}, {}, {}
        for mid, ut in MERES.items():
            sorok = tabla(ut)
            self.meres[mid] = sorok
            prov = next(r['proveniencia'] for r in sorok if r['halo'] == 'strong')
            self.strong_halmaz[mid] = set(re.search(r'strong=([^ ]+)', prov).group(1).split('+'))
            pk = next(r['proveniencia'] for r in sorok if r['halo'] == 'karoli')
            self.lemmak[mid] = set(re.search(r'szotari_alak=([^|]+?) \|', pk).group(1).split('+'))
        self.meres_karoli = {mid: {r['igehely']: [x.strip() for x in re.split(r'[;,]', r['reszlet'].split(' [')[0])]
                                   for r in s if r['halo'] == 'karoli'} for mid, s in self.meres.items()}
        self.blokkok = {}
        for mid, ut in BLOKKFAJL.items():
            d = collections.defaultdict(collections.OrderedDict)
            for r in tabla(ut):
                if mid == 'ALVIL-001':
                    d[r['blokk']][r['igehely']] = [x.strip() for x in re.split(r'[;,]', r['karoli_szoalak'])]
                elif r['halo'] == 'karoli':
                    d[r['blokk']][r['igehely']] = None
            self.blokkok[mid] = d

    def to(self, szo):
        """A magyar szó szótári alakja (kisbetűvel); ha a tábla nem ismeri, maga a szó."""
        t = ''.join(c for c in szo if c.isalpha())
        return (TM.szotari_alak(t, self.szoto) or t).lower()

    def tamogatas(self, vers, szo, strong):
        """Az (a) vagy (b) feltétel bizonyítéka, vagy None."""
        to = self.to(szo)
        mas = sorted(self.parindex.get((to, strong), set()) - {vers})
        if len(mas) >= 2:
            return {'szo': szo, 'szotari_alak': to, 'strong': strong, 'feltetel': 'a', 'versszam': len(mas),
                    'peldaversek': mas[:3]}
        for gl, forras in self.glossza.get(strong, []):
            if any(w.lower() == to or self.to(w) == to for w in TM.SZO.findall(gl)):
                return {'szo': szo, 'szotari_alak': to, 'strong': strong, 'feltetel': 'b', 'glossza': gl,
                        'forras': forras}
        return None

    def lemma_szoveg(self, s):
        l = self.lemma.get(s, '')
        if not l:
            return s
        k = KSZ.kiejtes(l)
        return '%s %s (%s)' % (nevelo(''.join(c for c in k if c.isalpha())), l, k)


def csoport_minta(mid, blokk):
    """A blokk szóalak-mintája (ALVIL-nál a blokkfájl adja a szóalakot: None)."""
    if mid == 'HAMART-001':
        return re.compile(HAMART_CSOPORT[blokk.split('|')[0]])
    if mid == 'TEREMT-001':
        return re.compile({'mély': r'^mély(?!ség)', 'mélység': r'^mélység', 'örvény': r'^örvény',
                           'fenékig': r'^fenékig'}.get(blokk.split(':')[-1], r'^(mély|örvény|fenék)'))
    return None


def allitott_lexema(ad, mid, r, blokk, versek):
    """A mai mondatban megnevezett lexémák Strong-halmaza (üres: nem nevez meg)."""
    s = r['indoklas']
    if mid == 'ALVIL-001':
        return ALVIL_ALLITAS[blokk]
    if mid == 'HAMART-001':
        ki = set(re.findall(r'\b([HG]\d{4})\b', s))
        if ki:
            return ki
    resz = s.split('A motívumba csak')[0]
    resz = re.sub(r'a tehóm és az ἄβυσσος|A „(?:kút|verem)” a [^.]*|az „áradat” a \S+|görög fordítás[^.;]*', '', resz)
    keresett = [alap(w) for w in re.findall(r'[\u0591-\u05C7\u05D0-\u05EA]{2,}|[\u0370-\u03FF\u1F00-\u1FFF]{2,}', resz)]
    ki = set()
    for w in keresett:
        for v in versek:
            ki |= {st for lem, st in ad.szavak.get(v, []) if lem == w}
    return ki


def sor_vizsgalat(ad, r, kulon_versek):
    mid, fk = r['id'], r['forras_kereses']
    blokk = blokk_kulcs(fk)
    teljes = list(ad.blokkok[mid][blokk])
    versek, kivett = blokk_versei(teljes, fk, kulon_versek[mid])
    alak_rx = csoport_minta(mid, blokk)
    lemmak = ad.lemmak[mid]
    kis = {x.lower() for x in lemmak}
    e = {'r': r, 'mid': mid, 'blokk': blokk, 'versek': versek, 'kivett': kivett, 'n': versszam(fk),
         'hiba1': [], 'drift': [], 'hiba2': [], 'jelzett': [], 'biztos': collections.OrderedDict(), 'bizonytalan': [],
         'kszavak': collections.OrderedDict(), 'alakok': {}, 'vers_lex': {}, 'sajatszo': [], 'nemszo': [], 'biz': {}}
    m = re.match(r'Összesítő sor (\d+) versre', r['indoklas'])
    e['n_indok'] = int(m.group(1)) if m else None
    for v in versek:
        if mid == 'ALVIL-001':
            felsorolt = ad.blokkok[mid][blokk][v]
        else:
            felsorolt = [a for a in ad.meres_karoli[mid].get(v, [])
                         if alak_rx.search(a.lower()) or alak_rx.search(TM.szotari_alak(a, ad.szoto).lower())]
        elof = elofordulasok(ad.karoli.get(v, ''), to_minta(mid, blokk), felsorolt)
        alakok = [a for a, _ in elof]
        e['alakok'][v] = alakok
        nincs = [a for a in felsorolt if a not in alakok]
        if not felsorolt or nincs:
            e['hiba1'].append((v, szamlista(nincs or ['(nincs a csoportba tartozó szóalak a mérésben)'])))
        e['drift'] += [(v, a) for a in felsorolt
                       if a in alakok and not TM.karoli_egyezik(a, lemmak, kis, ad.szoto)]
        for a in alakok:
            sa = TM.szotari_alak(a, ad.szoto)
            x = sa if sa in lemmak else next((x for x in sorted(lemmak, key=len, reverse=True)
                                              if a.lower().startswith(x.lower())), None)
            if x or a in felsorolt:
                e['kszavak'][x or a.lower()] = 1
        for s in sorted(set(ad.tok.get(v, {})) & ad.strong_halmaz[mid]):
            e['hiba2'].append((v, s, szamlista(alakok)))
        if mid == 'HAMART-001':
            for s in sorted(set(ad.tok.get(v, {})) & HAMART_JELZETT):
                e['jelzett'].append((v, s))
        if not alakok:
            e['nemszo'].append(v)
            e['vers_lex'][v] = (False, set(), 'a Károliban itt nem a csoport szava áll')
            continue
        biztos, lex, ok, bizl = lexema_vers(alakok, ad.parok.get(v, []), ad.tok.get(v, {}), ad.gramm,
                                            lambda szo, st: ad.tamogatas(v, szo, st))
        if biztos and any(o for _, o in elof):
            biztos, ok = False, 'összetett (kötőjeles) Károli-szó: egy szó párja nem fedi az összetételt'
        if biztos and (mid, v) in VITATOTT:
            biztos, ok = False, VITATOTT[(mid, v)]
        e['vers_lex'][v] = (biztos, lex, ok)
        e['biz'][v] = bizl if biztos else []
        if set(ad.tok.get(v, {})) & ad.strong_halmaz[mid]:
            e['sajatszo'].append(v)
        if biztos:
            e['biztos'].setdefault(tuple(sorted(lex)), []).append(v)
        else:
            e['bizonytalan'].append((v, ok))
    e['allitott'] = allitott_lexema(ad, mid, r, blokk, versek)
    e['elter'] = [(k, vs) for k, vs in e['biztos'].items() if e['allitott'] and not set(k) <= e['allitott']]
    e['allitott_nincs'] = [v for v in versek if e['allitott'] and not set(ad.tok.get(v, {})) & e['allitott']]
    if e['bizonytalan']:
        e['fajta'] = 'bizonytalan'
    elif len(e['biztos']) == 1:
        e['fajta'] = 'biztos'
    else:
        e['fajta'] = 'biztos, szétosztandó'
    return e


def bizonyitek(ad, e, v):
    """A javaslat alapja ((a)/(b)); a párosítás és a vers szavai csak tájékoztatásul (nem független bizonyíték)."""
    keresett = {tisztit(a) for a in e['alakok'][v]}
    parok = [{'hu_szo': hu, 'hu_sorszam': n, 'strong': s, 'bizonyossag': b, 'er_szo': er, 'fajl': f}
             for n, hu, s, b, er, f in ad.parok.get(v, []) if tisztit(hu) in keresett]
    strongok = ({p['strong'] for p in parok} | e['vers_lex'][v][1] | e['allitott']) - ad.gramm
    return {'karoli_szoalak': e['alakok'][v], 'teljesult': e['biz'].get(v, []), 'tajekoztato_parositas': parok,
            'tajekoztato_eredeti': [t for t in ad.tokalak.get(v, []) if t['strong'] in strongok]}


def eltetes_rekordok(ad, eredmenyek):
    """A hibás (eltér), a megnevezés nélküli, de azonosítható és a bizonytalan besorolások, versenként."""
    ki = []
    for e in eredmenyek:
        for v in e['versek']:
            biztos, lex, ok = e['vers_lex'][v]
            if v in e['nemszo']:
                fajta, javasolt = 'nem_a_karoli_szo', 'olvasandó'
            elif v in e['sajatszo']:
                fajta, javasolt = 'motivumszo_a_versben', 'olvasandó'
            elif not biztos:
                fajta, javasolt = 'bizonytalan', 'olvasandó'
            elif not e['allitott']:
                fajta, javasolt = 'nincs_megnevezve', sorted(lex)
            elif not lex <= e['allitott']:
                fajta, javasolt = 'elter', sorted(lex)
            else:
                continue
            ki.append({'sor': e['r']['_sor'], 'motivum': e['mid'], 'blokk': e['blokk'], 'vers': v, 'fajta': fajta,
                       'mostani': sorted(e['allitott']), 'javasolt': javasolt, 'ok': ok,
                       'bizonyitek': bizonyitek(ad, e, v)})
    return ki


def pozitiv(ad, mid):
    """A Károli-háló versei közül beépített, a motívum Strong-száma nélkül álló helyek: [(vers, [tanú])]."""
    karoli = set(ad.meres_karoli[mid])
    helyek = collections.OrderedDict()
    for r in ad.jel:
        if r['id'] == mid and r['dontes'] == 'beépítve' and not osszesito_e(r):
            helyek.setdefault(norm_hely(r['igehely']), []).append(
                'jeloltek.tsv %d. sor (forrás: %s; dontes_ref: %s)' % (
                    r['_sor'], r['forras_kereses'].split(' | ')[0], r.get('dontes_ref') or '—'))
    for r in tabla('adat/elofordulasok.tsv'):
        if r['id'] == mid:
            helyek.setdefault(norm_hely(r['igehely']), []).append(
                'elofordulasok.tsv (igazolás: %s; %s)' % (r.get('igazolas') or '—', r.get('proveniencia') or '—'))
    return [(v, t) for v, t in helyek.items()
            if v in karoli and not set(ad.tok.get(v, {})) & ad.strong_halmaz[mid]]


def kizartak(ad):
    sorok = []
    antrop = tabla('naplok/F123_teljesseg_ANTROP-001_blokkok.tsv')
    ist = tabla('naplok/F123_teljesseg_ISTENTISZT-001_blokkok.tsv')
    a = [r for r in ad.jel if r['id'] == 'ANTROP-001' and osszesito_e(r)]
    sorok.append('- **ANTROP-001: %d sor** (%s): vegyes háló (strong/szótár/LXX is). Blokkonként a CSAK Károli-hálóból '
                 'jött versek (a blokklista `halok` oszlopa):' % (len(a), ', '.join(str(r['_sor']) for r in a)))
    for r in a:
        m = re.search(r'osztaly=([^)]+)\)', r['forras_kereses'])
        o = m.group(1) if m else blokk_kulcs(r['forras_kereses'])
        v = [x for x in antrop if x['osztaly'] == o]
        sorok.append('  - %d. sor, `%s`: %d vers, ebből csak Károli-háló: %d' % (
            r['_sor'], o, len(v), sum(x['halok'] == 'karoli' for x in v)))
    b = [r for r in ad.jel if r['id'] == 'ISTENTISZT-001' and osszesito_e(r)]
    sorok.append('- **ISTENTISZT-001: %d sor** (%s): vegyes háló. Blokkonként (a blokklista `halo` oszlopa):'
                 % (len(b), ', '.join(str(r['_sor']) for r in b)))
    for r in b:
        k = blokk_kulcs(r['forras_kereses'])
        h = collections.defaultdict(set)
        for x in ist:
            if x['blokk'] == k:
                h[x['igehely']].add(x['halo'])
        sorok.append('  - %d. sor, `%s`: %d vers, ebből csak Károli-háló: %d' % (
            r['_sor'], k, len(h), sum(s == {'karoli'} for s in h.values())))
    x = [r for r in ad.jel if r['id'] == 'TEREMT-001' and (osszesito_e(r) and not korbe_tartozik(r)
                                                           or r['_sor'] in (961, 962))]
    sorok.append('- **TEREMT-001: %d sor**, nem Károli-háló (szótár-háló; 961–962 Septuaginta-többlet, egyversű, nem '
                 '„Összesítő” kezdetű): %s.' % (len(x), ', '.join(str(r['_sor']) for r in x)))
    x = [r for r in ad.jel if r['id'] == 'HAMART-001' and osszesito_e(r) and not korbe_tartozik(r)]
    h = collections.Counter(re.search(r'halo=([a-z0-9]+)', r['forras_kereses']).group(1)
                            if 'halo=' in r['forras_kereses'] else 'egyéb' for r in x)
    sorok.append('- **HAMART-001: %d egyéb összesítő sor** (%s): %s.' % (
        len(x), ', '.join('%s %d' % t for t in sorted(h.items())), ', '.join(str(r['_sor']) for r in x)))
    e = [r for r in ad.jel if r['id'] == 'ALVIL-001' and re.search(r'Károli-szó[^,]*háló', r['forras_kereses'])
         and not osszesito_e(r)]
    sorok.append('- **ALVIL-001: %d egyenkénti (nem összesítő) Károli-hálós sor**: %s.'
                 % (len(e), ', '.join(str(r['_sor']) for r in e) or '—'))
    return sorok


def lex_nev(ad, kulcs):
    return [ad.lemma_szoveg(s) for s in kulcs]


def szo_szukit(ad, e, versek):
    """Az adott versekben ténylegesen álló Károli-szavak szótári alakjai."""
    ki = collections.OrderedDict()
    for v in versek:
        for t in e['alakok'][v]:
            sa = TM.szotari_alak(t, ad.szoto)
            for x in e['kszavak']:
                if sa == x or t.lower().startswith(x.lower()):
                    ki[x] = 1
    return list(ki)


def bizonyitek_sor(e, versek):
    """A javaslat (a)/(b) alapjának rövid összegzése a csoport verseire."""
    a = [(v, b) for v in versek for b in e['biz'][v] if b['feltetel'] == 'a']
    g = [(v, b) for v in versek for b in e['biz'][v] if b['feltetel'] == 'b']
    ki = []
    if a:
        v, b = a[0]
        ki.append('(a) %d előfordulás; pl. %s: „%s” → %s még %d versben (%s)' % (
            len(a), v, b['szotari_alak'], b['strong'], b['versszam'], ', '.join(b['peldaversek'])))
    if g:
        v, b = g[0]
        ki.append('(b) %d előfordulás; pl. %s: %s glosszája „%s” (%s)' % (len(g), v, b['strong'], b['glossza'],
                                                                         b['forras']))
    return '; '.join(ki)


def ellentmondasok(er, mid):
    """[(sor, vers, mai, javasolt)]: ahol a javasolt lexéma ellentmond a sor mai mondatának."""
    return [(e['r']['_sor'], v, e['allitott'], k) for e in er if e['mid'] == mid for k, vs in e['elter'] for v in vs
            if v not in e['sajatszo']]


def general():
    ad = Adat()
    kor = [r for r in ad.jel if korbe_tartozik(r)]
    kulon = {mid: {norm_hely(r['igehely']) for r in ad.jel if r['id'] == mid and not osszesito_e(r)}
             for mid in MOTIVUMOK}
    er = [sor_vizsgalat(ad, r, kulon) for r in kor]
    celsor = {}
    for e in er:
        if len(e['allitott']) == 1:
            celsor.setdefault((e['mid'], next(iter(e['allitott'])), e['blokk'].split('|')[0]), e['r']['_sor'])
    poz = {mid: pozitiv(ad, mid) for mid in MOTIVUMOK}
    rekordok = eltetes_rekordok(ad, er)

    db = collections.Counter(e['fajta'] for e in er)
    osszv = sum(len(e['versek']) for e in er)
    h1 = sum(len(e['hiba1']) for e in er)
    h2 = len({(e['r']['_sor'], v) for e in er for v, _, _ in e['hiba2']})
    bv = sum(len(v) for e in er for v in e['biztos'].values())
    nsz = sum(len(e['nemszo']) for e in er)
    bv2 = sum(1 for e in er for vs in e['biztos'].values() for v in vs if v not in e['sajatszo'])
    biz2 = sum(1 for e in er for v, _ in e['bizonytalan'] if v not in e['sajatszo'])
    msz = sum(len(e['sajatszo']) for e in er)
    elter = [e for e in er if e['elter']]
    elterv = sum(len(vs) for e in elter for _, vs in e['elter'])
    elterv2 = sum(1 for e in elter for _, vs in e['elter'] for v in vs if v not in e['sajatszo'])
    nincs_lex = [e for e in er if not e['allitott']]
    elth = [e for e in er if len(e['versek']) != e['n'] or e['n'] != e['n_indok']]
    reszek = [t for e in er for t in tulleposek(e['r']['indoklas'])]
    tipus = collections.Counter(k for k, _ in reszek)

    ts = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%MZ')
    scope = ('scope=adat/jeloltek.tsv Károli-szó háló összesítő sorai (HAMART-001, TEREMT-001, ALVIL-001) × '
             'teljesség-mérés és blokklisták | forras=adat/jeloltek.tsv, adat/elofordulasok.tsv, adat/karoli_strong/'
             'parok_*.tsv (modell-kimenet), konkordancia/Karoli_1908.tsv, TAHOT_kivonat.tsv, TAGNT_kivonat.tsv, '
             'adat/szoto/karoli_szotari_alak.tsv | ts=%s' % ts)
    lelet = (
        '**Mért lelet:** %d összesítő sor, %d vers(-előfordulás). (1) a Károli-szó nem igazolható: %d vers. (2) a '
        'motívum saját Strong-száma mégis a versben áll: %d vers. Lexéma: %d sor biztos egy lexémával, %d sor biztos, '
        'de több lexémára szétosztandó, %d sor bizonytalan (legalább egy vers); versszinten %d biztos, %d '
        'bizonytalan, %d nem a Károli-szó. %d sor biztos lexémája tér el a mai mondattól (%d vers); ezek a '
        'vers-számok (biztos, bizonytalan, eltérő) a %d „motívumszó a versben” verset is tartalmazzák, a soronkénti '
        'listában ezek külön állnak (nélkülük: %d biztos, %d bizonytalan, %d eltérő). %d sor ma nem nevez meg lexémát. '
        'Versszám-eltérés: %d sor. Pozitív cél: a három Károli-hálóból %d beépített hely áll a motívum Strong-száma '
        'nélkül (az eredetet l. lent).' % (
            len(er), osszv, h1, h2, db['biztos'], db['biztos, szétosztandó'], db['bizonytalan'], bv, osszv - bv - nsz, nsz,
            len(elter), elterv, msz, bv2, biz2, elterv2, len(nincs_lex), len(elth), sum(len(v) for v in poz.values())))
    ki = ['# GENERÁLT: naplok/INDOK_ITELET/karoli_halo.py — kézzel nem szerkesztendő', scope, '', lelet, '',
          'Módszer: lexémát csak akkor javaslunk, ha a Károli–Strong pár a szó minden előfordulásához pontosan egy '
          'tartalmi szót ad, és (a) ugyanaz a magyar szó (szótári alak) legalább két másik versben is ugyanahhoz a '
          'lexémához párosított, vagy (b) a lexéma magyar szótári jelentésében szerepel a szó; minden más „olvasandó” '
          '(„bizonytalan”). Kötőjeles összetétel és a kézi vitatott lista (Luk 6:25) mindig olvasandó. A vers szavai '
          'nem bizonyíték, mert a pár azokból választ.', '',
          'Korlátok: a „biztos” gépi egyezés, nem kutatói ítélet; az (a) feltétel ugyanannak a modell-párosításnak a '
          'következetességét méri, nem független tanú (rendszeres párosítási hibát megerősít); a (b) szótári '
          'egyezés szóalak-szintű, rokon értelmű jelentést nem lát. A párosítás bizonyossága többnyire „alacsony”. Az átírás gépi (`kiejtes_szoveg.kiejtes`). A mondatok javaslatok, a '
          'szöveget a szerkesztő hagyja jóvá; a `jeloltek.tsv` nem változott. Szétosztásnál a `forras_kereses` '
          'versszámát is módosítani kell (ellenoriz.py 33. szabály), a blokkfájlt / blokk-kulcsot is bontani kell '
          '(`eszkozok/nyilt_mag_export.py` `csoport_tagjai`: a tagok a blokkból jönnek, a darabszámnak egyeznie kell), '
          'és az új soroknak saját igehely kell. TAHOT/TAGNT-ban nincs A/B betűs Strong-cella. '
          'Géppel olvasható lista: `besorolas_eltetesek.jsonl` (%d rekord: %s).' % (
              len(rekordok), ', '.join('%s %d' % t for t in sorted(
                  collections.Counter(x['fajta'] for x in rekordok).items()))), '']

    ki += ['## Ellentmondó helyek: a javaslat és a sor mai mondata',
           'A Tervező 17 HAMART- és 8 TEREMT-001-helyéről szóló lista a repóban nem található (keresve: `naplok/`, '
           '`adat/terv_*`, origin/main és a `claude/` ágak, `git log --all`), ezért nem vetettem össze vele. Az alábbi '
           'a generátor saját listája (a „motívumszó a versben” versek nélkül).']
    for mid in MOTIVUMOK:
        x = ellentmondasok(er, mid)
        ki += ['', '**%s: %d hely** (%d sorban)' % (mid, len(x), len({t[0] for t in x}))]
        ki += ['- %d. sor, %s: a mai mondat %s, a javaslat %s' % (
            n, v, '+'.join(sorted(m)), '+'.join(k)) for n, v, m, k in x]
    ki += ['', '## Motívumonkénti összesítés']
    for mid in MOTIVUMOK:
        m = [e for e in er if e['mid'] == mid]
        c = collections.Counter(e['fajta'] for e in m)
        ki += ['', '### %s' % mid,
               '- sorok: %d (%d–%d); versek: %d; biztos/szétosztandó/bizonytalan sor: %d/%d/%d' % (
                   len(m), min(e['r']['_sor'] for e in m), max(e['r']['_sor'] for e in m),
                   sum(len(e['versek']) for e in m), c['biztos'], c['biztos, szétosztandó'], c['bizonytalan']),
               '- Strong-halmaz (a `halo=strong` proveniencia): %s' % '+'.join(sorted(ad.strong_halmaz[mid]))]
        x = [(e['r']['_sor'], v, a) for e in m for v, a in e['hiba1']]
        ki.append('- (1) Károli-szó a versben: %s' % ('mind teljesül' if not x else 'nem teljesül %d' % len(x)))
        ki += ['  - %d. sor, %s: %s' % t for t in x]
        x = [(e['r']['_sor'], v, a) for e in m for v, a in e['drift']]
        if x:
            ki.append('- megjegyzés: a szó a versben áll, de a mai `karoli_szotari_alak.tsv` nem a háló szótári '
                      'alakjaira vezeti (%d): %s' % (len(x), '; '.join('%d. sor %s „%s”' % t for t in x)))
        x = [(e['r']['_sor'], v, s, a) for e in m for v, s, a in e['hiba2']]
        ki.append('- (2) a motívum Strong-száma nem áll a versben: %s' % (
            'mind teljesül' if not x else 'nem teljesül %d (vers, Strong)' % len(x)))
        ki += ['  - %d. sor, %s: %s (szóalak: %s)' % t for t in x]
        if mid == 'HAMART-001':
            x = [(e['r']['_sor'], v, s) for e in m for v, s in e['jelzett']]
            ki.append('- jelzés (nem hiba): szópár-tag / görög átok-, romlás-család a versben, a Strong-listán kívül: '
                      '%d' % len(x))
            ki += ['  - %d. sor, %s: %s' % t for t in x]
        x = [e for e in m if len(e['versek']) != e['n'] or e['n'] != e['n_indok']]
        ki.append('- versszám (blokklista / forras_kereses / indoklás): %s' % (
            'mind egyezik' if not x else 'eltér %d sorban' % len(x)))
        ki += ['  - %d. sor: %d / %s / %s; versek: %s' % (e['r']['_sor'], len(e['versek']), e['n'], e['n_indok'],
                                                          szamlista(e['versek'])) for e in x]
        ki += ['  - %d. sor, külön jelöltsor miatt kivett versek: %s' % (e['r']['_sor'], szamlista(e['kivett']))
               for e in m if e['kivett']]
        ki.append('- **pozitív cél** (Károli-háló verse, beépítve, a motívum Strong-száma nélkül): %d' % len(poz[mid]))
        for v, tanu in poz[mid]:
            szoveg = ' · '.join(tanu)
            if mid == 'HAMART-001' and v == 'Jel 22:3':
                eredet = 'a Károli-hálóból: DT683 (D), „a Jel 22:3 beépítve, tematikus, nem lexikai jelöléssel”'
            elif 'halo=karoli' in szoveg or 'Károli-szó háló' in szoveg:
                eredet = 'a Károli-hálóból (a sor forrása mondja)'
            else:
                eredet = 'a háló is eléri, de hogy onnan került be, a sor forrásából nem derül ki'
            ki.append('  - %s: %s. Tanú: %s' % (v, eredet, szoveg))
        pv = {p for p, _ in poz[mid]}
        ki.append('- az összesítő sorok versei közül beépített: %s' % szamlista(
            '%d. sor %s' % (e['r']['_sor'], v) for e in m for v in e['versek'] if v in pv))
        lex = collections.Counter()
        for e in m:
            for k, vs in e['biztos'].items():
                lex[k] += len([v for v in vs if v not in e['sajatszo']])
        lex = +lex
        ki.append('- **negatív cél** (melyik lexéma miatt marad kint; biztos versek lexémánként): %s' % (
            '; '.join('%s %s: %d' % ('+'.join(k), ' és '.join(lex_nev(ad, k)), n) for k, n in lex.most_common()) or '—'))
        ki.append('- bizonytalan (lexéma nélkül): %d vers' % sum(len([t for t in e['bizonytalan'] if t[0] not in e['sajatszo']]) for e in m))

    ki += ['', '## Funkción túllépő részek: típusok']
    ki += ['- **%s** — %s: %d előfordulás' % (k, TIPUSNEV[k], n) for k, n in sorted(tipus.items())]
    elo1 = 'Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): '
    elo2 = 'Összesítő sor 2 versre (az első itt áll): '
    ap = [ad.lemma_szoveg('G0684')]
    ki += ['', 'A lexéma megnevezése (és a Károli általi fordítása) a funkció része, nem túllépés; a pontosságát a '
           'soronkénti lista méri.', '', '## Mondatminta',
           '- biztos, egyversű: `%s`' % mondat(elo1, 1, ['romlás'], ap),
           '- biztos, többverses: `%s`' % mondat(elo1, 2, ['romlás'], ap),
           '- bizonytalan, egyversű: `%s`' % mondat(elo1, 1, ['romlás']),
           '- bizonytalan, többverses: `%s`' % mondat(elo2, 2, ['sír']),
           '- Az előtag soronként a mai marad („(a sor igehelye a blokk egy verse áll)” HAMART/TEREMT, „(az első itt '
           'áll)” ALVIL): a `lexikon_general.py` mindkét alakot olvassa, a 33. szabály az „Összesítő sor N versre” '
           'kezdetet.',
           '- Két változat a záró tagmondatra: **A (javasolt)**: elhagyva (a fenti alakok). **B**: megtartva: „…, ezért '
           'a vers nem tartozik a motívumhoz.” / „…, ezért egyik sem tartozik a motívumhoz.”', '',
           '## Soronkénti lista']

    sorlista = []
    for e in er:
        r = e['r']
        elo = elotag(r['indoklas'])
        szavak = list(e['kszavak']) or ['?']
        pv = {p for p, _ in poz[e['mid']]}
        ki += ['', '### %d. sor — %s, %s, `%s` — %d vers — %s' % (
            r['_sor'], e['mid'], r['igehely'], e['blokk'], len(e['versek']), e['fajta']),
            '- Károli-szó: %s' % szamlista(szavak),
            '- Mai mondat: %s' % r['indoklas'],
            '- Túllépő rész: %s' % ('; '.join('[%s] „%s”' % t for t in tulleposek(r['indoklas'])) or '—'),
            '- Mai lexéma-állítás: %s' % (szamlista(sorted(e['allitott'])) if e['allitott'] else 'nincs'),
            '- Pozitív: a blokk verseiből beépítve: %s' % szamlista(v for v in e['versek'] if v in pv)]
        neg = {'javaslatok': [], 'bizonytalan': [v for v, _ in e['bizonytalan'] if v not in e['sajatszo']],
               'motivumszo': list(e['sajatszo']), 'nem_a_karoli_szo': list(e['nemszo'])}
        for k, vs0 in e['biztos'].items():
            vs = [v for v in vs0 if v not in e['sajatszo']]
            if vs:
                neg['javaslatok'].append({'lexema': list(k), 'versek': vs,
                                          'bizonyitek': {v: e['biz'][v] for v in vs}})
        sorlista.append({'sor': r['_sor'], 'motivum': e['mid'], 'blokk': e['blokk'], 'versek': e['versek'],
                         'pozitiv': {'beepitett': [v for v in e['versek'] if v in pv]}, 'negativ': neg})
        ki.append('- Negatív: kint marad %s; bizonytalan %d vers; motívumszó a versben %d vers%s' % (
            ', '.join('%s (%d vers)' % ('+'.join(x['lexema']), len(x['versek'])) for x in neg['javaslatok'])
            or 'biztos lexéma nélkül', len(neg['bizonytalan']), len(neg['motivumszo']),
            '; nem a Károli-szó: %s' % ', '.join(e['nemszo']) if e['nemszo'] else ''))
        if e['allitott_nincs']:
            ki.append('- A megnevezett lexéma nem áll a versben: %s' % szamlista(e['allitott_nincs']))
        if e['nemszo']:
            ki.append('- **figyelem:** %s: a Károliban itt nem a csoport szava áll (az (1) ellenőrzés nem teljesül); az '
                      'alábbi mondatminták erre a versre nem állnak, a javaslatok versszáma nem számolja, a sor mai '
                      'versszáma (%d) viszont igen.' % (', '.join(e['nemszo']), len(e['versek'])))
        if e['sajatszo']:
            ki.append('- **a motívum Strong-száma áll a versben, ezért itt nincs mondatjavaslat** (a „nem a motívum '
                      'szaváé” / „saját szava nem áll” fordulat nem igaz volna; olvasandó): %s' % '; '.join(
                          '%s (%s%s)' % (v, '+'.join(sorted(set(ad.tok[v]) & ad.strong_halmaz[e['mid']])),
                                         '; a Károli-szó a párosítás szerint: ' + '+'.join(sorted(e['vers_lex'][v][1]))
                                         if e['vers_lex'][v][0] else '') for v in e['sajatszo']))
        for k, vs0 in e['biztos'].items():
            vs = [v for v in vs0 if v not in e['sajatszo']]
            if not vs:
                continue
            hova = ''
            if e['allitott'] and not set(k) <= e['allitott']:
                c = celsor.get((e['mid'], k[0], e['blokk'].split('|')[0])) if len(k) == 1 else None
                hova = ' — ELTÉR a mai mondattól; ' + ('a %d. sorba kerülne' % c if c and c != r['_sor']
                                                       else 'külön lexéma-sor kellene')
                hova += ' (a blokkfájlt / blokk-kulcsot is bontani kell, az új sornak saját igehely kell)'
            ki.append('- biztos `%s`, %d vers%s: %s' % ('+'.join(k), len(vs), hova, szamlista(vs)))
            ki.append('  - javaslat: %s' % mondat(elo, len(vs), szo_szukit(ad, e, vs) or szavak, lex_nev(ad, k)))
            ki.append('  - bizonyíték: %s' % bizonyitek_sor(e, vs))
            if e['mid'] == 'HAMART-001' and set(k) & HAMART_JELZETT:
                ki.append('  - figyelem: %s szópár-tag, illetve görög átok-/romlás-család, nincs a Strong-listában; a '
                          '„nem a motívum szaváé” fordulat itt a szerkesztő döntése.'
                          % '+'.join(sorted(set(k) & HAMART_JELZETT)))
        biz = [t for t in e['bizonytalan'] if t[0] not in e['sajatszo']]
        if biz:
            vs = [v for v, _ in biz]
            ki.append('- bizonytalan, %d vers: %s' % (len(vs), '; '.join('%s (%s)' % t for t in biz)))
            ki.append('  - javaslat: %s%s' % (
                mondat(elo, len(vs), szo_szukit(ad, e, vs) or szavak),
                ' (figyelem: %s nem tartozik ebbe: ott nem a Károli-szó áll)' % ', '.join(e['nemszo'])
                if e['nemszo'] else ''))

    ki += ['', '## Nem tartozik ide'] + kizartak(ad) + ['', ELLENORZES, '', MODSZER]
    with open(KIMENET, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(ki))
    with open(SORLISTA, 'w', encoding='utf-8', newline='\n') as f:
        for x in sorlista:
            f.write(json.dumps(x, ensure_ascii=False) + '\n')
    with open(JSONL, 'w', encoding='utf-8', newline='\n') as f:
        for x in rekordok:
            f.write(json.dumps(x, ensure_ascii=False) + '\n')
    print(lelet)
    for e in er:
        for v, a in e['hiba1']:
            print('(1)', e['r']['_sor'], v, a)
        for v, s, a in e['hiba2']:
            print('(2)', e['r']['_sor'], v, s, a)
        if len(e['versek']) != e['n'] or e['n'] != e['n_indok']:
            print('N', e['r']['_sor'], len(e['versek']), e['n'], e['n_indok'])
    print('fajta', dict(db), 'túllépő', dict(tipus), 'jsonl', len(rekordok),
          dict(collections.Counter(x['fajta'] for x in rekordok)))
    print('pozitív', {k: [v for v, _ in p] for k, p in poz.items()})


if __name__ == '__main__':
    general()
