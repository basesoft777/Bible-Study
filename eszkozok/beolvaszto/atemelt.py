#!/usr/bin/env python
"""Az átemelt BDB-javítások zárt osztálya és engedélyei (F241-KI23.9).

A szerkesztő, 2026-12-23: „igen”, erre a javaslatra: „a már élő BDB-javítások maradjanak, ha a csoportjuk mintája legalább
98%-ban jó”. A mérés: naplok/BEOLVASZTAS/bdb_pr/dontes_elokeszites.md.

Minden itteni engedély EGY rögzített naplóra szól: a `bdb_pr` lánc szabványos helyű naplójára, annak az elejére, amelynek
hosszát és SHA-1-ét az `atemelt_naplok.tsv` hordozza (LF sorvéggel számolva). Hiányzó vagy eltérő hash-nél, más láncnál, más
táblánál és a rögzített részben nem álló sornál minden engedély elvész. A tanúkapun `ATEMELT::<osztály>` áll, utána
elhagyhatóan a sor saját tanúi (` ;; NÉV::hely::igazol::idézet`).

A `MEGTARTOTT` osztály sora önmagában elég, ha a csere csak azt változtatja, amit az osztálya mond (`idegen_valtozas`). Az
`IGAZOLANDO` osztályé, és ami mást is változtat (számot, könyvnevet, idegen szót, „[…]”-t, rés–dáletet), csak a sor saját
igazolásával: az új elemek mindegyike álljon a sor tanúinál (`igazolas_hianya`).

Tiltólista: az elvetett cserék névsora (`TILTO`); a lenyomata ugyanabban a jegyzéksorban áll. A listán álló csere élő sorként
bármelyik láncban bukás; az egyezést a hely és a tartalom adja (`azonos_csere`), nem a sor azonosítója.
"""
import collections
import re
import sys
import unicodedata

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

JEL = 'ATEMELT::'
JEGYZEK_UT = 'eszkozok/beolvaszto/atemelt_naplok.tsv'
JEGYZEK_OSZLOPOK = ('lanc', 'naplo', 'bajt', 'sha1', 'dontes', 'tilto', 'tilto_bajt', 'tilto_sha1')
DONTES = 'F241 D76, módosítja: D79 | 2026-12-23 | „igen”; „mehet”'       # tétel | dátum | a szerkesztő szavai, sorrendben
LANC, NAPLO = 'bdb_pr', 'naplok/BEOLVASZTAS/bdb_pr/naplo.tsv'
TILTO = 'naplok/BEOLVASZTAS/bdb_pr/elutasitott_cserek.tsv'
TILTO_OSZLOPOK = ('tabla', 'kulcs', 'mezo', 'regi', 'uj', 'ok', 'forras')
SZAKASZOK, FORDITASOK = 'adat/bdb_szakaszok.tsv', 'adat/forditasok.tsv'
CSERE_MEZOK = {(SZAKASZOK, 'szoveg'): None, (SZAKASZOK, 'jel'): None, (FORDITASOK, 'forditas_hu'): 'szotar=BDB'}

# A napló fejlécében kért engedély csak az itt név szerint álló oszlopra és fejsorra szólhat.
UJ_OSZLOPOK = {SZAKASZOK: ('eredet',)}
FEJSOROK = (SZAKASZOK,)
# A `szarmaztatott` sor pótló okai: kiváltó csere nélküli sorok, amelyeket a motor nem számol, csak ellenőriz.
METAADAT, HASH_POTLAS = 'metaadat', 'forras_hash_potlas'
POTLO_OKOK = (METAADAT, HASH_POTLAS)
META_MEZOK = {(SZAKASZOK, 'belso_fejek'): None, (FORDITASOK, 'megjegyzes'): 'szotar=BDB'}

MEGTARTOTT = ('szorend', 'kotojel', 'mem_pe', 'atiras', 'egyeb', 'massalhangzos')
IGAZOLANDO = ('igehely', 'hivatkozas', 'B78', 'res_dalet')
KIESESJEL = 'kiesesjel'                                 # a visszaírt „[…]” jel (D79); a kivételei a tiltólistán állnak
# az `ok` tagja -> osztály; ami itt nem áll, `egyeb` (a vak minta felosztása: archivum/bdb_egyreteg/vak_minta.py)
_OK_OSZTALY = {'heber_sorrend': 'szorend', 'maqqef': 'kotojel', 'pe_mem': 'mem_pe', 'atiras': 'atiras', 'B78': 'B78',
               'res_dalet': 'res_dalet', 'igehely': 'igehely', 'hivatkozas': 'hivatkozas', 'hivatkozas_kezi': 'hivatkozas'}
_EGYEB_OK = frozenset(('sef_rend', 'sef_szokoz', 'vers_szokoz', 'betu', 'kezi', 'zarojel', 'rokon_szo',
                       'azonositatlan:egyeb', 'azonositatlan:maqqef', 'azonositatlan:szorend',
                       'azonositatlan:hivatkozas_vagy_irasjel'))
_RANG = ('res_dalet', 'B78', 'igehely', 'hivatkozas', 'atiras', 'mem_pe', 'kotojel', 'szorend', 'egyeb')

_HEBER_JEL = re.compile('[\u0591-\u05f4\ufb1d-\ufb4f]+')      # a „לב2Chr” összetapadt alakban se zavarjon
_HEBER_SZO = re.compile('[\u05d0-\u05ea]+')
_SZAM = re.compile(r'\d+(?::\d+)?')
_VEG = str.maketrans('\u05da\u05dd\u05df\u05e3\u05e5', '\u05db\u05de\u05e0\u05e4\u05e6')
_PE, _MEM, _ALEF, _RES, _DALET = '\u05e4', '\u05de', '\u05d0', '\u05e8', '\u05d3'
_TORZ_ATIRAS = re.compile('[\u00ae\u00b0\u00b9\u2020\u00b5\u03bc]')       # ® ° ¹ † µ: a digitalizálás torz átírásjelei
_POTJEL = '\u2026'
_NEM_ATIRT = re.compile('[\u0370-\u03ff\u1f00-\u1fff\u0600-\u06ff\u0700-\u074f\u0750-\u077f\u1200-\u137f\u0800-\u083f]')

# könyvnév (a sorszám nélkül) -> közös azonosító: a BDB angol, a Sefaria-BDB és a Károli rövidítései
_KONYV_SOROK = '''
1moz gen genesis gn|2moz exod exodus ex|3moz lev leviticus lv|4moz num numbers nu|5moz deut deuteronomy dt
jozs josh joshua jos|bir judg judges ju jud|ruth ru|sam samuel sa s|kir ki kin kings k kgs|kron chr chronicles ch
ezsd ezra ezr|neh nehemiah ne|eszt esth esther est|job jb|zsolt psa psalm psalms ps \u03c8|peld prov proverbs pr
pred eccl ecclesiastes ec|en song ct cant|ezs isa isaiah is|jer jeremiah je|jsir lam lamentations la|ez ezek ezekiel
dan daniel dn da|hos hosea ho|joel jo|am amos|abd obad obadiah ob|jon jonah|mik mic micah mi|nah nahum na|hab habakkuk hb
zof zeph zephaniah zp|hag haggai hg|zak zech zechariah zc|mal malachi
'''
_MOZES = {'1': '1moz', '2': '2moz', '3': '3moz', '4': '4moz', '5': '5moz'}


def ekezet_nelkul(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s) if not unicodedata.combining(c)).casefold()


_KONYV = {ekezet_nelkul(n): sor.split()[0] for resz in _KONYV_SOROK.strip().split('\n') for sor in resz.split('|')
          for n in sor.split()}
_KONYV_RX = re.compile(r'(?<![\w:])(?:([1-5]) ?)?([^\W\d_]+)')


def mssh(s):
    """A héber szavak mássalhangzós alakban, a végbetűk az alapbetűre hozva; a maqqéf és a szóköz szóhatár."""
    s = ''.join(c for c in unicodedata.normalize('NFD', s) if not '\u0591' <= c <= '\u05bd' and c not in
                '\u05bf\u05c1\u05c2\u05c4\u05c5\u05c7\u05f3')
    return [x.translate(_VEG) for x in _HEBER_SZO.findall(s)]


def szamok(s):
    """A számok sorrendben; a könyvnév sorszáma (1Kir, 2 K) a könyvé, nem itt áll."""
    return _SZAM.findall(_KONYV_RX.sub(lambda m: ' ' if m[1] and _konyv(m[1], m[2]) else m[0], _HEBER_JEL.sub(' ', s)))


def _konyv(sorszam, nev):
    k = _KONYV.get(ekezet_nelkul(nev)) if nev[0].isupper() or nev == '\u03c8' else None        # „is”, „am”: nem könyvnév
    if nev.casefold() in ('mz', 'm\u00f3z') and sorszam:
        return _MOZES[sorszam]
    if k in ('sam', 'kir', 'kron'):
        return sorszam + k if sorszam in ('1', '2') else None
    return k if k and not sorszam else None


def szavak(s):
    """A nem héber szavak sorrendben; az ismert könyvnév `könyv:<azonosító>` alakban."""
    ki = []
    for m in _KONYV_RX.finditer(_HEBER_JEL.sub(' ', unicodedata.normalize('NFC', s))):
        k = _konyv(m[1], m[2])
        if k:
            ki.append('könyv:' + k)
        else:
            ki.append(m[2])
    return ki


def ok_osztaly(ok):
    """A napló `ok` mezőjének osztálya: több tagnál a legszigorúbb; ismeretlen tagnál None."""
    ki = set()
    for x in ok.split('+'):
        o = _OK_OSZTALY.get(x) or ('egyeb' if x in _EGYEB_OK else None)
        if o is None:
            return None
        ki.add(o)
    return next(o for o in _RANG if o in ki)


def _ok_osztalyok(ok):
    return {_OK_OSZTALY.get(x, 'egyeb') for x in ok.split('+')}


def res_dalet_csere(regi, uj):
    """Igaz, ha a csere rést dáletre vagy dáletet résre ír (szó szinten, átrendezés mellett is)."""
    a, b = mssh(regi), mssh(uj)
    ca, cb = collections.Counter(''.join(a)), collections.Counter(''.join(b))
    if (cb[_RES] - ca[_RES]) * (cb[_DALET] - ca[_DALET]) < 0:
        return True
    ki, be = collections.Counter(a) - collections.Counter(b), collections.Counter(b) - collections.Counter(a)
    hajt = {x.replace(_DALET, _RES) for x in ki}
    return any(x.replace(_DALET, _RES) in hajt and (_RES in x or _DALET in x) for x in be)


def idegen_valtozas(regi, uj, ok):
    """Amit a csere a megtartott osztályán túl változtat: [leírás]; üres, ha semmit."""
    ki = []
    if res_dalet_csere(regi, uj):
        ki.append('rés–dálet')
    if regi.count(_POTJEL) != uj.count(_POTJEL):
        ki.append('„[…]”')
    if szamok(regi) != szamok(uj):
        ki.append('szám')
    a, b = szavak(regi), szavak(uj)
    if a != b:
        torz = [x for x in re.findall(r'\S+', regi) if _TORZ_ATIRAS.search(x)]
        # torz átírás javítása: ugyanannyi szó, minden változó szó helyén torz jel állt, könyvnév nem változik
        jo = torz and len(regi.split()) == len(uj.split()) and \
            [x for x in a if x.startswith('könyv:')] == [x for x in b if x.startswith('könyv:')] and \
            all(_TORZ_ATIRAS.search(x) for x, y in zip(regi.split(), uj.split()) if szavak(x) != szavak(y))
        if not jo:
            ki.append('szó vagy könyvnév')
    ca, cb = collections.Counter(''.join(mssh(regi))), collections.Counter(''.join(mssh(uj)))
    el, be = ca - cb, cb - ca
    n = min(el[_MEM], be[_PE])          # mem -> pe és a maqqéf helyén álló álef: maga is megtartott osztály
    el, be = el - collections.Counter({_MEM: n, _ALEF: el[_ALEF]}), be - collections.Counter({_PE: n})
    if (el or be) and 'egyeb' not in _ok_osztalyok(ok):
        ki.append('héber betű')
    return ki


def csak_jelet_ir(regi, uj):
    """Igaz, ha a csere csak „[…]” jelet ír be; a kiesett szó helyén maradt vesszőt és szóközt elhagyhatja, mást nem érint."""
    a, b = (re.sub(r'[\s,]', '', x.replace('[…]', '')) for x in (regi, uj))
    return uj.count('[…]') > regi.count('[…]') and a == b and regi.count(',') >= uj.count(',')


def igazolas_hianya(regi, uj, tetelek, cella=''):
    """Mi hiányzik a sor saját igazolásából; None, ha semmi. `tetelek`: [(hely, idézet)] a megtalált, számító tanúk; `cella`:
    a cella mai szövege. Minden új elemnek (szám, könyvnév, szó, héber szó mássalhangzósan) a tanú idézetében vagy helyében
    kell állnia; új elem nélkül a teljes új alaknak az idézetben. Elemet csak törlő cserét idézet nem igazol."""
    if not tetelek:
        return 'a sornak nincs saját tanúja'
    idezet = ' \n '.join(q for _h, q in tetelek)
    minden = ' \n '.join([idezet] + [h for h, _q in tetelek if not h.endswith('.json')])
    if uj.count(_POTJEL) > regi.count(_POTJEL):
        van = [x for x in szavak(idezet) if x not in szavak(uj)]
        if not any(_NEM_ATIRT.search(x) for x in van):
            return 'az idézet nem mutatja a „[…]” helyén kiesett szót'
        if not {x for x in szavak(idezet) if not _NEM_ATIRT.search(x)} & set(szavak(cella)):
            return 'az idézetben nem áll a hely szövegkörnyezete'
    uj_elem = False
    for nev, f, hol in (('szám', szamok, minden), ('szó', szavak, minden), ('héber szó', mssh, idezet)):
        elem = collections.Counter(f(uj)) - collections.Counter(f(regi))
        van = set(f(hol))
        rossz = sorted(x for x in elem if x not in van)
        if rossz:
            return 'a sor tanúinál nem áll az új %s: %s' % (nev, ', '.join(rossz))
        uj_elem = uj_elem or bool(elem)
        if nev != 'héber szó' and not elem and f(regi) != f(uj):
            return 'elemet törlő vagy átrendező csere (%s): idézet nem igazolja' % nev
    if uj_elem or uj.count(_POTJEL) > regi.count(_POTJEL):
        return None
    tomor = [''.join(unicodedata.normalize('NFC', x).split()) for x in [uj] + [q for _h, q in tetelek]]
    if len(tomor[0]) < 2 or not any(tomor[0] in q for q in tomor[1:]):
        return 'új elem nélküli cserénél a teljes új alaknak az idézetben kell állnia'
    return None


def _tomor(s):
    return re.sub(r'\s+', ' ', unicodedata.normalize('NFC', s))


def azonos_csere(tilto, elotte, utana, bovebb=True):
    """Igaz, ha az `elotte` -> `utana` szövegváltozás a tiltott csere: a `regi` egy előfordulásának `uj`-ra írása pontosan
    ezt adja (akármekkora környezettel írták a sort), vagy (`bovebb`) a változás ezt is elvégzi, mással együtt."""
    a, b, r, u = (_tomor(x) for x in (elotte, utana, tilto['regi'], tilto['uj']))
    p = a.find(r)
    while p >= 0:
        if _tomor(a[:p] + u + a[p + len(r):]) == b:
            return True
        p = a.find(r, p + 1)
    return bool(bovebb and u and u not in r and b.count(u) > a.count(u) and a.count(r) - b.count(r) >= 1 - u.count(r))


def mezo_illik(engedett, sor):
    """Igaz, ha a sor (tábla, mező) párja és kulcsa az engedélytáblában áll."""
    hely = (sor['tabla'], sor['mezo'])
    return hely in engedett and (engedett[hely] is None or engedett[hely] in sor['kulcs'].split('|'))


def metaadat_baj(sor, cella, szoveg):
    """A `metaadat` sor hibája vagy None. A `megjegyzes` csak bővülhet; a `belso_fejek` csak a pozícióit írhatja át, és
    mindegyiknek a szakasz mai szövegében (`szoveg`) a saját jelére kell mutatnia."""
    if not mezo_illik(META_MEZOK, sor):
        return 'metaadat sor nem írhatja ezt a mezőt: %s %s' % (sor['tabla'], sor['mezo'])
    if sor['pozicio'] != '0' or sor['regi'] != cella or sor['uj'] == cella:
        return 'a metaadat sor `regi` mezője a teljes mai cella, a `pozicio` 0'
    if sor['mezo'] == 'megjegyzes':
        if not sor['uj'].startswith(cella + '; ' if cella else '') or not sor['uj'].strip():
            return 'a `megjegyzes` csak bővíthető („<régi>; <új>”)'
        return None

    def bont(s):
        return [x.split('|') for x in s.split(';')]
    a, b = bont(cella), bont(sor['uj'])
    if [x[1:] for x in a] != [x[1:] for x in b] or any(len(x) < 2 or not x[0].isdigit() or not x[1] for x in b):
        return 'a `belso_fejek` csak a pozícióit írhatja át'
    if any(not szoveg.startswith(x[1], int(x[0])) for x in b):
        return 'a `belso_fejek` új pozíciója nem a jelére mutat'
    return None
