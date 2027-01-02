#!/usr/bin/env python
"""Az átemelt BDB-javítások zárt osztálya és engedélyei (F241-KI23.9).

A szerkesztő, 2026-12-23: „igen”, erre a javaslatra: „a már élő BDB-javítások maradjanak, ha a csoportjuk mintája legalább
98%-ban jó”. A mérés: naplok/BEOLVASZTAS/bdb_pr/dontes_elokeszites.md.

Láncprofilok (`PROFILOK`; F241-KI23.4): a `thayer` láncnak saját naplója, jegyzéksora, tiltólistája és szabálytára van
(`atemelt_thayer.py`); az alábbi szabályok a `bdb_pr` láncéi.

Minden itteni engedély EGY rögzített naplóra szól: a `bdb_pr` lánc szabványos helyű naplójára, annak az elejére, amelynek
hosszát és SHA-1-ét az `atemelt_naplok.tsv` hordozza (LF sorvéggel számolva). Hiányzó vagy eltérő hash-nél, más láncnál, más
táblánál és a rögzített részben nem álló sornál minden engedély elvész. A tanúkapun `ATEMELT::<osztály>` áll, utána
elhagyhatóan a sor saját tanúi (` ;; NÉV::hely::igazol::idézet`).

A `MEGTARTOTT` osztály sora önmagában elég, ha a csere csak a megtartott osztályok változásait hordozza (`idegen_valtozas`).
Az `IGAZOLANDO` osztályé, és ami mást is változtat, csak a sor saját igazolásával: az új elemek mindegyike álljon a sor
tanúinál, és minden eltűnő elem helyén új álljon (`igazolas_hianya`).

Tiltólista: az elvetett cserék névsora (`TILTO`); a lenyomata ugyanabban a jegyzéksorban áll. A kapu a cella nyers (a napló
alapján álló) és végső szövegének nettó változását méri a nyers szöveg helyein (`tilto_el`): nem számít, hány sor, milyen
sorrendben vagy melyik lánc végezte el.

Engedélylista (`ENGEDELY`; a kapitány döntése, 2026-12-23): néhány törlés név szerint engedélyezett, általános kivétel nincs.
A lista csak a rögzített átemelt lánchoz tartozik, a lenyomata a jegyzéksorban áll; hiányzó vagy eltérő lenyomatnál egy sora sem
él. Egy törlő ATEMELT sorból a kapu a listasor törlését kiveszi (`torles_alkalmazasa`), és ami marad, azt a rendes szabályok
szerint méri. A listasor a nyers cellára szól (`cella_hash`, `elofordulas`), `uj`-a a `regi`-ből puszta törlés, és magát is
igazolja, fajtánként mérve (`engedely_baj`): `jel_folyamatos` (csak „[…]” jel és szóköz; a `SEFARIA_BDB` megtalált, jel és
nem latin, nem héber írás nélküli idézete), `jel_hamis` (ugyanez, csak a `HAMIS_STRONGOK`), `kettozott_konyv` (ugyanaz a könyv
kétszer a hivatkozás előtt), `ket_konyv` (két könyv közül egy; a megmaradó könyv+szám párt `SEFARIA_BDB` idézet együtt mutatja,
vagy a `TAHOT` hely maga a vers), `konyvcsere` (az egyetlen fajta, ahol az `uj` nem puszta törlés: a hivatkozás előtti egy
vagy két könyvnév, illetve `TORZ_SZAVAK` helyére egyetlen könyvnév; mindkét tanú kell: a `SEFARIA_BDB` idézet együtt mutatja a
könyvet és a számot, a `TAHOT` hely a célvers, a `VERSTABLA` `igehely_mt` megfeleltetése szerint; a zárt `EGYTANUS` listán a
`TAHOT` egyedül is elég; a Sefaria-idézetben a könyvnév öröklődhet egy csak számokból és elválasztójelekből álló láncon, ha a
célversben áll a szócikk Strong-száma). A `hely_ellenorzes` oszlop a kapu által nem mért hely kézi ellenőrzése: a `HELYET_IGAZOLO`
sorában „igazolt: …”, a többiben „-”; a kapu csak az alakját méri. `[BDB: …]` idézeten belülre nem adható. Ismeretlen fajta, hibás alak, duplikált sor: az egész
lista hiba; a rögzített napló egyetlen sorához sem tartozó listasor hiba.
"""
import collections
import difflib
import functools
import re
import sys
import unicodedata

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

JEL = 'ATEMELT::'
JEGYZEK_UT = 'eszkozok/beolvaszto/atemelt_naplok.tsv'
JEGYZEK_OSZLOPOK = ('lanc', 'naplo', 'bajt', 'sha1', 'dontes', 'tilto', 'tilto_bajt', 'tilto_sha1', 'engedely',
                    'engedely_bajt', 'engedely_sha1')
DONTES = 'F241 D76, módosítja: D79 | 2026-12-23 | „igen”; „mehet”'       # tétel | dátum | a szerkesztő szavai, sorrendben
LANC, NAPLO = 'bdb_pr', 'naplok/BEOLVASZTAS/bdb_pr/naplo.tsv'
TILTO = 'naplok/BEOLVASZTAS/bdb_pr/elutasitott_cserek.tsv'
TILTO_OSZLOPOK = ('tabla', 'kulcs', 'mezo', 'regi', 'uj', 'ok', 'forras')
SZAKASZOK, FORDITASOK = 'adat/bdb_szakaszok.tsv', 'adat/forditasok.tsv'
ENGEDELY = 'naplok/BEOLVASZTAS/bdb_pr/engedelyezett_torlesek.tsv'
ENGEDELY_OSZLOPOK = ('tabla', 'kulcs', 'mezo', 'cella_hash', 'elofordulas', 'regi', 'uj', 'fajta', 'bizonyitek', 'naplo_azon',
                    'hely_ellenorzes')
# a kapu által nem mért hely kézi ellenőrzése: ezeknél a fajtáknál kötelező „igazolt: …”, a többinél „-”
HELYET_IGAZOLO = ('jel_folyamatos', 'ket_konyv', 'konyvcsere')
KEZI_ELEJE = 'igazolt: '
FAJTAK = ('jel_folyamatos', 'jel_hamis', 'kettozott_konyv', 'ket_konyv', 'konyvcsere')
# `konyvcsere`: a hivatkozás előtt álló torz szavak zárt listája; a tapadt alaknál az elöl álló szó megmarad
TORZ_SZAVAK = {'Paslm': ('', 'zsolt'), 'Songs': ('', 'en'), 'Chron': ('', 'kron'),
               'exceptHos': ('except ', 'hos'), 'pluralEzra': ('plural ', 'ezsd')}
VERSTABLA = 'konkordancia/Karoli_versmegfeleltetes.tsv'
HAMIS_STRONGOK = ('H2498', 'H5471', 'H5953', 'H7139')
HAMIS_BIZONYITEK = 'D79: ismert hamis jel (dontes_elokeszites.md)'
ISMETLES = 'ismétlés'
# Egytanús `konyvcsere`-helyek, ZÁRT lista (tábla, kulcs, cella_hash, regi, uj). Alap: a D62 pótlása (a szerkesztő: „elég”;
# a kapitány döntése, 2026-12-23): eldöntetlen BDB-helyen az idézett vers egyedül elég, ha egyetlen alakot igazol, és más tanú
# nem mond ellent. Itt a `TAHOT` tétel magában is elég; a kapu méri, hogy a célversben áll a szócikk Strong-száma, a nyersben
# álló másik könyv ugyanezen versében nem.
EGYTANUS = frozenset((
    (SZAKASZOK, 'strong=H3781|sorszam=2', 'd8bd1178622c8c0b049ff2b0e3f67621c1cb4445', 'Paslm Jer 74:6', 'Psa 74:6'),
    (SZAKASZOK, 'strong=H4709|sorszam=2', '51d79569cc29a38290dc2f0bf1a71433430c3436', '(exceptHos Josh 5:1', '(except Hos 5:1'),
    (SZAKASZOK, 'strong=H6981|sorszam=3', 'f48e8b2cde3fc6cea93f9bc6fdb79cf8eb8d59fd', 'Chron Judg 9:19', '1Chr 9:19'),
    (FORDITASOK, 'szotar=BDB|strong=H3781|entry_id=H3781|jelentes_szam=sz2|mezo=forditas_hu',
     'e469068407676475a6b27be298d8b40e23913e0d', 'Paslm Zsolt 74:6', 'Zsolt 74:6'),
))
CSERE_MEZOK = {(SZAKASZOK, 'szoveg'): None, (SZAKASZOK, 'jel'): None, (FORDITASOK, 'forditas_hu'): 'szotar=BDB'}

BARMELY = '*'        # a `thayer` tiltólistájának `uj` mezője: a `regi` bármely átírása tiltott
# Láncprofil: minden engedély a saját láncának rögzített naplójára szól. A fenti állandók a `bdb_pr` láncéi; a `thayer` láncnak
# nincs engedélylistája és új oszlopa, pótló sora csak 14 `forras_hash`-hez van; a tartalmi szabályai: `atemelt_thayer.py`.
Profil = collections.namedtuple('Profil', 'lanc naplo dontes tilto engedely csere_mezok')
BDB_PROFIL = Profil(LANC, NAPLO, DONTES, TILTO, ENGEDELY, CSERE_MEZOK)
THAYER_PROFIL = Profil(
    'thayer', 'naplok/BEOLVASZTAS/thayer/naplo.tsv',
    'F241 KI23.4 (naplok/BEOLVASZTAS/thayer/JELENTES.md 6.) | 2026-12-23 | „Igen, maradjanak”; „maradjanak”; „Igen, jó így”; „Igen, írjátok át”',
    'naplok/BEOLVASZTAS/thayer/elutasitott_cserek.tsv', None,
    {('adat/thayer_szakaszok.tsv', 'szoveg'): None, (FORDITASOK, 'forditas_hu'): 'szotar=Thayer'})
PROFILOK = (BDB_PROFIL, THAYER_PROFIL)                  # a jegyzék sorainak kötött sorrendje; az első kötelező


def profil(lanc):
    """A lánc profilja; más láncé a `bdb_pr`-é, amelynek a naplójában a sora nem állhat, tehát bukik."""
    return next((p for p in PROFILOK if p.lanc == lanc), BDB_PROFIL)


# A napló fejlécében kért engedély csak az itt név szerint álló oszlopra és fejsorra szólhat.
UJ_OSZLOPOK = {SZAKASZOK: ('eredet',)}
FEJSOROK = (SZAKASZOK,)
# Naplón kívüli jeloszlop (F241-KI23.21, kapitányi döntés, 2026-12-24): tábla -> (oszlop, a megengedett értékek). Az összevetés
# név szerint és csak ezt hagyja ki, csak a tábla utolsó oszlopaként; a tartalmát a K1 kapu méri (`bdb_folytatas.tabla_hibak`).
JELOSZLOP = {SZAKASZOK: ('folytatas', ('', 'zarojel', 'utalas'))}
# A `szarmaztatott` sor pótló okai: kiváltó csere nélküli sorok, amelyeket a motor nem számol, csak ellenőriz.
METAADAT, HASH_POTLAS = 'metaadat', 'forras_hash_potlas'
POTLO_OKOK = (METAADAT, HASH_POTLAS)
FEJ_KOVETES = 'belso_fejek'             # egy visszavonás vagy új csere utáni, gépi pozíciókövetés (`fej_kovetes`)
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
_HEBER_PONT = re.compile('[\u0591-\u05bd\u05bf\u05c1\u05c2\u05c4\u05c5\u05c7]+')
_PONTOZOTT = re.compile('([\u05d0-\u05ea])(%s)' % _HEBER_PONT.pattern)
_HEBER_SZO = re.compile('[\u05d0-\u05ea]+')
_SZAM = re.compile(r'\d+(?::\d+)?')
_VERSRESZ = re.compile(r'\d+(?::\d+)?[^\W\d_]*(?:\s*[-\u2010-\u2015\u2212]\s*\d+(?::\d+)?[^\W\d_]*)*')
_KOTOJELEK = {c: '-' for c in list(range(0x2010, 0x2016)) + [0x2212]}
_VEG = str.maketrans('\u05da\u05dd\u05df\u05e3\u05e5', '\u05db\u05de\u05e0\u05e4\u05e6')
_PE, _MEM, _ALEF, _RES, _DALET = '\u05e4', '\u05de', '\u05d0', '\u05e8', '\u05d3'
_TORZ_ATIRAS = re.compile('[\u00ae\u00b0\u00b9\u2020\u00b5\u03bc]')       # ® ° ¹ † µ: a digitalizálás torz átírásjelei
_POTJEL = '\u2026'
# torz átírás -> (angol, magyar) alak; zárt tábla (a magyar: archivum/bdb_egyreteg/bdb_rovidites.py ATIRAS_MAGYAR)
ATIRASOK = {'Sh\u00ae\u00b0\u00f4l': ('She\u02be\u00f4l', 'Se\u00f3l'), 'She\u00ae\u00b0\u00f4l': ('She\u02be\u00f4l', 'Se\u00f3l'),
            'sh\u00ae\u00b0\u00f4l': ('she\u02be\u00f4l', 'se\u00f3l'), 'Le\u00b5i': ('Le\u1e25i', 'Lehi'),
            '\u2020or\u00b0\u00b9n': ('Qor\u02be\u00e2n', 'Kor\u00e1n'), '\u2020or\u00b0a\u00b9n': ('Qor\u02be\u00e2n', 'Kor\u00e1n')}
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
    return [x for x, _elotte in _heber_szavak(s)]


def _heber_szavak(s):
    """[(szó mássalhangzósan, maqqéffal áll-e az előzőhöz kötve)]; a ׳ itt elmarad, a hívó előbb szóközre írhatja."""
    s = ''.join(c for c in unicodedata.normalize('NFD', s) if not '\u0591' <= c <= '\u05bd' and c not in
                '\u05bf\u05c1\u05c2\u05c4\u05c5\u05c7\u05f3')
    ki, veg = [], -1
    for m in _HEBER_SZO.finditer(s):
        ki.append((m[0].translate(_VEG), s[veg:m.start()] == '\u05be'))
        veg = m.end()
    return ki


def _sorszam_nelkul(s):
    return _KONYV_RX.sub(lambda m: ' ' if m[1] and _konyv(m[1], m[2]) else m[0], _HEBER_JEL.sub(' ', s))


def szamok(s):
    """A számok sorrendben; a könyvnév sorszáma (1Kir, 2 K) a könyvé, nem itt áll."""
    return _SZAM.findall(_sorszam_nelkul(s))


def versreszek(s):
    """A számhoz tapadó betű (5:6a) és a két szám közti kötőjel (5:6-8), a számokkal együtt, sorrendben."""
    return [re.sub(r'\s', '', m[0]).translate(_KOTOJELEK) for m in _VERSRESZ.finditer(_sorszam_nelkul(s))
            if not _SZAM.fullmatch(m[0])]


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


def res_dalet_csere(regi, uj):
    """Igaz, ha a csere rést dáletre vagy dáletet résre ír (szó szinten, átrendezés mellett is)."""
    a, b = mssh(regi), mssh(uj)
    ca, cb = collections.Counter(''.join(a)), collections.Counter(''.join(b))
    if (cb[_RES] - ca[_RES]) * (cb[_DALET] - ca[_DALET]) < 0:
        return True
    ki, be = collections.Counter(a) - collections.Counter(b), collections.Counter(b) - collections.Counter(a)
    hajt = {x.replace(_DALET, _RES) for x in ki}
    return any(x.replace(_DALET, _RES) in hajt and (_RES in x or _DALET in x) for x in be)


def _illik(regi, uj):
    """Igaz, ha a két szó betűre azonos, vagy csak mém helyén áll pé."""
    return len(regi) == len(uj) and all(c == d or (c, d) == (_MEM, _PE) for c, d in zip(regi, uj))


def _bontas(szo, szavak_, szabad, alef):
    """Az a szomszédos, még szabad (tól, ig) szakasz, amelynek a szavai egybeírva a `szo`-t adják; None, ha nincs. `alef`: a
    maqqéf helyén a `szo`-ban álef is állhat."""
    for i in range(len(szavak_)):
        alakok = {''}
        for j in range(i, len(szavak_)):
            if not szabad[j]:
                break
            x, kotve = szavak_[j]
            alakok = {a + k + x for a in alakok for k in (('', _ALEF) if alef and kotve and j > i else ('',))}
            if j > i and any(_illik(szo, a) for a in alakok):
                return i, j + 1
            if min(map(len, alakok)) > len(szo):
                break
    return None


def heber_kulonbseg(regi, uj):
    """(eltűnő, új) héber szavak mássalhangzósan; nem számít a sorrend, a mém helyén álló pé és a szóhatár (szóköz, maqqéf, a
    maqqéf helyére írt álef)."""
    a, b = (_heber_szavak(x.replace('\u05f3', ' ')) for x in (regi, uj))        # a rövidítés jele szóhatár
    sza, szb = [True] * len(a), [True] * len(b)

    def bont(egyben, ki, reszek, szabad, alef):
        mas = {x for x, _k in reszek}
        for i, (x, _k) in enumerate(egyben):
            if ki[i] and x not in mas:
                t = _bontas(x, reszek, szabad, alef)
                if t:
                    ki[i] = False
                    szabad[t[0]:t[1]] = [False] * (t[1] - t[0])

    def paroz(jo):
        for i, (x, _k) in enumerate(a):
            j = next((j for j, (y, _l) in enumerate(b) if szb[j] and jo(x, y)), None) if sza[i] else None
            if j is not None:
                sza[i] = szb[j] = False
    bont(a, sza, b, szb, True)
    paroz(lambda x, y: x == y)
    paroz(_illik)
    egybe = [i for i, x in enumerate(szb) if x]             # külön írt szavak egybeírása
    for i in egybe:
        t = next(((k, m) for k in range(len(a)) for m in range(k + 2, len(a) + 1)
                  if all(sza[k:m]) and _illik(''.join(x for x, _k in a[k:m]), b[i][0])), None)
        if t:
            szb[i] = False
            sza[t[0]:t[1]] = [False] * (t[1] - t[0])
    return [x for (x, _k), van in zip(a, sza) if van], [x for (x, _k), van in zip(b, szb) if van]


def _atirva(s, tabla):
    """A torz átírások a zárt tábla szerinti alakkal, a tábla nyelvén."""
    for torz in sorted(ATIRASOK, key=len, reverse=True):
        s = s.replace(torz, ATIRASOK[torz][tabla == FORDITASOK])
    return s


def idegen_valtozas(regi, uj, tabla):
    """Amit a csere a megtartott osztályok változásain túl tesz: [leírás]; üres, ha semmit. Megtartott, együtt is: a héber
    szavak sorrendje, a szóhatár (maqqéf, szóköz), a mém helyére írt pé, a zárt tábla szerinti átírás."""
    ki = []
    if res_dalet_csere(regi, uj):
        ki.append('rés–dálet')
    if regi.count(_POTJEL) != uj.count(_POTJEL):
        ki.append('„[…]”')
    if szamok(regi) != szamok(uj):
        ki.append('szám')
    if versreszek(regi) != versreszek(uj):
        ki.append('versrész-betű vagy tartomány')
    if szavak(regi) != szavak(uj) and szavak(_atirva(regi, tabla)) != szavak(uj):
        ki.append('szó vagy könyvnév')
    if any(heber_kulonbseg(regi, uj)):
        ki.append('héber szó')
    return ki


def iras_valtozas(regi, uj):
    """Amit a tartalmi kapu nem bírál, csak kiír: 'írásjel' és 'pontozás'. A maqqéf és a rafe a `kotojel` osztályé, a „[…]” a
    `kiesesjel`-é, a torz átírásjel az `atiras`-é."""
    def irasjelek(s):
        s = _TORZ_ATIRAS.sub('', _HEBER_PONT.sub('', re.sub(r'\[…\]', '', s)))
        return collections.Counter(c for c in s if not c.isalnum() and not c.isspace() and c != '\u05be')

    def pontok(s):
        ki = collections.Counter()
        for m in _PONTOZOTT.finditer(unicodedata.normalize('NFD', s)):
            jelek = ''.join(sorted(m[2].replace('\u05bf', '')))
            if jelek:
                ki[m[1].translate(_VEG).replace(_MEM, _PE), jelek] += 1
        return ki
    return [nev for nev, f in (('írásjel', irasjelek), ('pontozás', pontok)) if f(regi) != f(uj)]


def _versvaz(s):
    return [_SZAM.sub('#', x) for x in versreszek(s)]


def szel_baj(bal, regi, uj, jobb):
    """A csere a szomszédos szöveggel (`bal`, `jobb`) számot vagy szót olvaszt össze vagy vág ketté, vagy a szomszéd számhoz
    tapadó versrész-betűt, tartomány-kötőjelet változtat: a leírása, különben None. A csere saját szövegében ez nem látszik."""
    a, b, c, d = (collections.Counter(_versvaz(x)) for x in (regi, uj, bal + regi + jobb, bal + uj + jobb))
    if (a - b, b - a) != (c - d, d - c):
        return 'versrész-betű vagy tartomány változik a csere szélén; a teljes számmal együtt, saját igazolással írandó: „%s” → „%s”' \
            % (bal[-15:] + regi + jobb[:15], bal[-15:] + uj + jobb[:15])
    bal, jobb = re.split(r'\s', bal)[-1], re.split(r'\s', jobb)[0]
    for nev, f in (('szám', szamok), ('szó', szavak), ('héber szó', mssh)):
        a, b, c, d = (collections.Counter(f(x)) for x in (regi, uj, bal + regi + jobb, bal + uj + jobb))
        if (a - b, b - a) != (c - d, d - c):
            return '%s a csere szélén összeolvad vagy kettéválik: „%s” → „%s”' % (nev, bal + regi + jobb, bal + uj + jobb)
    return None


_JEL_KOZ = re.compile(r'[\s,]*(?:\[…\][\s,]*)+')


def csak_jelet_ir(regi, uj):
    """Igaz, ha a csere csak „[…]” jelet ír be: a számok, a szavak és minden más írásjel változatlan; csak a beírt jel melletti
    szóköz és vessző (a kiesett szó helye) tűnhet el."""
    if uj.count('[…]') <= regi.count('[…]') or any(f(regi) != f(uj) for f in (szamok, versreszek, szavak, mssh)):
        return False
    koz = _JEL_KOZ.findall(uj)
    minta = r'([\s,]*(?:\[…\][\s,]*)*)'.join(re.escape(x) for x in _JEL_KOZ.split(uj))
    m = re.fullmatch(minta, regi)
    return bool(m) and all(r == u or r.count('[…]') < u.count('[…]') and r.count(',') >= u.count(',')
                           for r, u in zip(m.groups(), koz))


def _egybe(s):
    return ''.join(unicodedata.normalize('NFC', s).split())


def igazolas_hianya(regi, uj, tetelek, cella=''):
    """Mi hiányzik a sor saját igazolásából; None, ha semmi. `tetelek`: [(hely, idézet)] a megtalált, számító tanúk; `cella`:
    a cella mai szövege. Minden új elemnek (szám, könyvnév, szó, héber szó mássalhangzósan) a tanú idézetében vagy helyében
    kell állnia; új elem nélkül a teljes új alaknak az idézetben. Ha egy fajtából több elem tűnik el, mint ahány új, vagy a
    sorrendjük is változik, a cserét idézet nem igazolja."""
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
    uj_elem, torolt = False, []
    for nev, f, hol in (('szám', szamok, minden), ('versrész-betű vagy tartomány', versreszek, minden),
                        ('könyvnév', lambda s: [x for x in szavak(s) if x.startswith('könyv:')], minden),
                        ('szó', lambda s: [x for x in szavak(s) if not x.startswith('könyv:')], minden)):
        a, b = f(regi), f(uj)
        el, be = collections.Counter(a) - collections.Counter(b), collections.Counter(b) - collections.Counter(a)
        rossz = sorted(set(be) - set(f(hol)))
        if rossz:
            return 'a sor tanúinál nem áll az új %s: %s' % (nev, ', '.join(rossz))
        uj_elem = uj_elem or bool(be)
        if sum(el.values()) > sum(be.values()) or len(a) == len(b) and any(x != y and not (x in el and y in be)
                                                                           for x, y in zip(a, b)):
            torolt.append(nev)
    be = collections.Counter(mssh(uj)) - collections.Counter(mssh(regi))
    rossz = sorted(set(be) - set(mssh(idezet)))
    if rossz:
        return 'a sor tanúinál nem áll az új héber szó: %s' % ', '.join(rossz)
    el, uj_heber = heber_kulonbseg(regi, uj)
    if len(el) > len(uj_heber):
        torolt.append('héber szó')
    if torolt:
        return 'elemet törlő vagy átrendező csere (%s): idézet nem igazolja' % ', '.join(torolt)
    if uj_elem or be or uj.count(_POTJEL) > regi.count(_POTJEL):
        return None
    if len(_egybe(uj)) < 2 or not any(_egybe(uj) in _egybe(q) for _h, q in tetelek):
        return 'új elem nélküli cserénél a teljes új alaknak az idézetben kell állnia'
    return None


def _tomor(s):
    return re.sub(r'\s+', ' ', unicodedata.normalize('NFC', s))


def _helyben_modosult(a, b, r):
    """Az `uj` = „*” tiltás mérése: `r` azon `a`-beli előfordulásai, amelyek nem maradtak meg a helyükön, változatlan
    szélekkel. `b`-ben `r` betűre azonosan kell, hogy álljon, ugyanannyiszor, mindkét oldalán vagy a szomszéd szóval és a
    köztük levő számokkal változatlanul, vagy úgy, hogy a két szomszéd szó (számaival) csak egymás közt cserélt helyet; szó
    híján a szöveg széléig. Az írásjel, a zárójel és a „[…]” változhat, új betű vagy szám (így könyvrövidítés, zárójeles
    átírás sem) nem kerülhet oda."""
    egyseg = re.compile(r'(?:[^\W\d_][%s]*)+|\d+' % _JELEK)

    def szel(egysegek, hatra, szavak):
        """Az `r` felőli `szavak` szónyi szél (`hatra`: az `r` előtti oldal) és az, hogy a szöveg széléig ér-e."""
        szo = 0
        for n in range(1, len(egysegek) + 1):
            szo += not egysegek[-n if hatra else n - 1].isdigit()
            if szo == szavak:
                return (egysegek[-n:] if hatra else egysegek[:n]), False
        return egysegek, True

    def oldal_illik(x, minta, hatra):
        for szavak, alak in ((1, list), (2, sorted)):
            sz, teljes = szel(minta, hatra, szavak)
            resz = x[len(x) - len(sz):] if hatra else x[:len(sz)]
            if (not teljes or len(x) == len(sz)) and alak(resz) == alak(sz):
                return True
        return False

    def helyek(s):
        p = s.find(r)
        while p >= 0:
            yield p, egyseg.findall(s[:p]), egyseg.findall(s[p + len(r):])
            p = s.find(r, p + 1)

    a_helyek, b_helyek = list(helyek(a)), list(helyek(b))
    ki = []
    for p, elotte, utana in a_helyek:
        def darab(x):
            return sum(oldal_illik(e, elotte, True) and oldal_illik(u, utana, False) for _q, e, u in x)
        if darab(b_helyek) < darab(a_helyek):
            ki.append(p)
    return ki


def azonos_csere(tilto, elotte, utana):
    """Igaz, ha az `elotte` -> `utana` szövegváltozás a tiltott csere: a `regi` egy előfordulásának `uj`-ra írása pontosan
    ezt adja (akármekkora környezettel írták a sort), vagy a változás ezt is elvégzi, mással együtt. Csak a vissza nem
    játszható napló soraihoz; különben `tilto_el` mér."""
    a, b, r, u = (_tomor(x) for x in (elotte, utana, tilto['regi'], tilto['uj']))
    if tilto.get('_barmely'):
        return bool(_helyben_modosult(a, b, r))
    p = a.find(r)
    while p >= 0:
        if _tomor(a[:p] + u + a[p + len(r):]) == b:
            return True
        p = a.find(r, p + 1)
    return bool(u and u not in r and b.count(u) > a.count(u) and a.count(r) - b.count(r) >= 1 - u.count(r))


_JELEK = '\u0300-\u036f\u0591-\u05bd\u05bf\u05c1\u05c2\u05c4\u05c5\u05c7\u0610-\u061a\u064b-\u065f\u0670\u0730-\u074a'
_EGYSEG = re.compile(r'\[\s*…\s*\]|…|\d+|(?:[^\W\d_][%s]*)+|\s+|.' % _JELEK, re.S)


def _egysegek(s, szokoz=False):
    """A szöveg egységei: szó, szám, írásjel, „[…]”; a szóköz csak kérésre."""
    ki = []
    for x in _EGYSEG.findall(_tomor(s)):
        if x.strip():
            ki.append('[…]' if _POTJEL in x else x)
        elif szokoz:
            ki.append(' ')
    return ki


def _db(resz, egesz):
    return sum(egesz[i:i + len(resz)] == resz for i in range(len(egesz) - len(resz) + 1)) if resz else 0


def _eltero(a, b):
    """[(a0, a1, b0, b1)]: a két egységlista eltérő szakaszai."""
    e = 0
    while e < min(len(a), len(b)) and a[e] == b[e]:
        e += 1
    v = 0
    while v < min(len(a), len(b)) - e and a[-1 - v] == b[-1 - v]:
        v += 1
    ops = difflib.SequenceMatcher(None, a[e:len(a) - v], b[e:len(b) - v], autojunk=False).get_opcodes()
    return [(i + e, j + e, k + e, m + e) for op, i, j, k, m in ops if op != 'equal']


def _ablak(eltero, i, j):
    """A nyers [i, j) egységek és a velük érintkező eltérések közös ablaka: (nyers tól, ig, végső tól, ig)."""
    erint = [x for x in eltero if x[0] <= j and x[1] >= i]
    tol, ig = min([i] + [x[0] for x in erint]), max([j] + [x[1] for x in erint])
    eltolas = sum((x[3] - x[2]) - (x[1] - x[0]) for x in eltero if x[1] < tol or x[1] == tol and x not in erint)
    belso = sum((x[3] - x[2]) - (x[1] - x[0]) for x in erint)
    return tol, ig, tol + eltolas, ig + eltolas + belso


@functools.lru_cache(maxsize=8)
def _netto(nyers, vegso, szokoz):
    a, b = _egysegek(nyers, szokoz), _egysegek(vegso, szokoz)
    return a, b, list(_eltero_szoveg(nyers, vegso, szokoz))


@functools.lru_cache(maxsize=None)
def _eltero_szoveg(nyers, masik, szokoz):
    """`_eltero` a két szöveg egységein; tiszta függvény, a tiltólista-kapu négy hívása ugyanazt számolja."""
    return tuple(_eltero(_egysegek(nyers, szokoz), _egysegek(masik, szokoz)))


def tilto_el(tilto, nyers, vegso):
    """A tiltott csere élő helyei: [a nyers szöveg egységének sorszáma]. A lista `regi` alakjának minden nyersbeli
    előfordulásán azt nézi, hogy a nyers és a végső szöveg nettó eltérése ott elvégzi-e a tiltott változást; „[…]” beírásánál
    akkor is, ha a jel a szomszéd szó vagy írásjel másik oldalára került. None, ha a `regi` nem áll a nyers szövegben."""
    if tilto.get('_barmely'):                           # `uj` = „*”: a `regi` helyén és szélein semmi nem változhat
        a, b, r = map(_tomor, (nyers, vegso, tilto['regi']))
        return None if r not in a else _helyben_modosult(a, b, r)
    a, r, u = (_tomor(x) for x in (nyers, tilto['regi'], tilto['uj']))
    szokoz = _egysegek(r) == _egysegek(u)
    ea, eb, eltero = _netto(nyers, vegso, szokoz)
    ki, p, van = [], a.find(r), False
    while p >= 0:
        van = True
        masik = a[:p] + u + a[p + len(r):]
        et = _egysegek(masik, szokoz)
        tiltott = list(_eltero_szoveg(nyers, masik, szokoz))
        if tiltott and _elvegzi(ea, eb, et, tiltott, eltero):
            ki.append(tiltott[0][0])
        p = a.find(r, p + 1)
    return ki if van else None


def _massalhangzos(egysegek):
    """Az egységek pontozás, maqqéf és rövidítésjel nélkül: a tiltott betűcsere más pontozással is ugyanaz a csere."""
    return [''.join(mssh(x)) or x for x in egysegek if x not in ('\u05be', '\u05f3')]


def _eltolva(ea, eb, ki, be, i, eltero):
    """Igaz, ha a `ki` helyén az eltolódott szöveg miatt áll `be` (`A B` -> `B C`): a szomszédos eltérések közös ablaka
    kiegyenlített, a `ki` fogy benne, és a helyén, a két szélétől mérve, `be` áll."""
    for x in range(len(eltero)):
        for y in range(x + 1, len(eltero)):
            tol, ig, btol, big = eltero[x][0], eltero[y][1], eltero[x][2], eltero[y][3]
            if ig - tol > 12 or tol > i:
                break
            if i + len(ki) <= ig and (ig - tol) - len(ki) == (big - btol) - len(be):
                h = btol + i - tol
                if eb[h:h + len(be)] == be and _db(ki, eb[btol:big]) < _db(ki, ea[tol:ig]):
                    return True
    return False


def _elvegzi(ea, eb, et, tiltott, eltero):
    def el(i, j, k, m):
        tol, ig, btol, big = _ablak(eltero, i, j)
        ki, be, a, b = ea[i:j], et[k:m], ea[tol:ig], eb[btol:big]
        if _massalhangzos(ki) != _massalhangzos(be):
            ki, be, a, b = map(_massalhangzos, (ki, be, a, b))
        return _db(be, b) > _db(be, a) if be else _db(ki, b) < _db(ki, a)
    # a beírt jel: a tiltott hely és a két szomszéd egység túloldala is
    jelek = [(i, j) for i, j, k, m in tiltott if et[k:m].count('[…]') > ea[i:j].count('[…]')]
    if any(x[0] <= j + 1 and x[1] >= i - 1 and eb[x[2]:x[3]].count('[…]') > ea[x[0]:x[1]].count('[…]')
           for i, j in jelek for x in eltero):
        return True
    egyben = tiltott[0][0], tiltott[-1][1], tiltott[0][2], tiltott[-1][3]
    if el(*egyben) or all(el(*x) for x in tiltott):
        return True
    i, j, k, m = egyben
    return j > i and m > k and _eltolva(ea, eb, ea[i:j], et[k:m], i, eltero)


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
    if fej_baj(sor['uj'], szoveg):
        return 'a `belso_fejek` új pozíciója nem a jelére mutat'
    return None


def fej_baj(fejek, szoveg):
    """A `belso_fejek` első olyan tagja, amely a szövegben nem a saját jelére mutat; None, ha nincs ilyen."""
    for x in fejek.split(';') if fejek else ():
        poz, _, jel = x.partition('|')
        jel = jel.split('|')[0]
        if not poz.isdigit() or not jel or not szoveg.startswith(jel, int(poz)):
            return x
    return None


class FejKetertelmu(ValueError):
    """A csere egy belső fej jelét érinti, és a jel többször áll: az új hely géppel nem dönthető el."""


def _valtozatlan_hely(q, hossz, p, regi, uj):
    """A `q` helyen álló `hossz` hosszú jel helye a csere után, ha a csere a jelet biztosan nem érinti; különben None. A
    közös elejét és végét mindkét irányból illesztve (ismétlődő szövegnél a kettő eltérhet, akkor a jel érintett)."""
    r = q - p
    if r + hossz <= 0:
        return q
    if r >= len(regi):
        return q + len(uj) - len(regi)
    korlat = min(len(regi), len(uj))

    def hossz_kozos(a, b):
        return next((i for i, (x, y) in enumerate(zip(a, b)) if x != y), min(len(a), len(b)))
    elso, hatso = hossz_kozos(regi, uj), hossz_kozos(regi[::-1], uj[::-1])
    helyek = set()
    for pre, suf in ((elso, min(hatso, korlat - elso)), (min(elso, korlat - hatso), hatso)):
        if r + hossz <= pre:
            helyek.add(q)
        elif r >= len(regi) - suf:
            helyek.add(q + len(uj) - len(regi))
        else:
            helyek.add(None)
    return helyek.pop() if len(helyek) == 1 else None


def fej_kovetes(fejek, szoveg, p, regi, uj):
    """A `belso_fejek` új értéke a `szoveg` (a csere utáni állapot) szerint, ha a `p` helyen `regi` helyére `uj` került: a
    cserén kívül (vagy a csere változatlan részén) álló fej pozíciója eltolva; a cserével érintett jel az egyetlen
    előfordulására. Ha az érintett jel a csere előtt vagy után többször áll: `FejKetertelmu`. None, ha a csere előtti érték
    sem volt jó, vagy a jel eltűnt."""
    elotte = szoveg[:p] + regi + szoveg[p + len(uj):]
    if not fejek or fej_baj(fejek, elotte):
        return None
    ki = []
    for x in fejek.split(';'):
        poz, _, tobbi = x.partition('|')
        jel = tobbi.split('|')[0]
        q = _valtozatlan_hely(int(poz), len(jel), p, regi, uj)
        if q is None or not szoveg.startswith(jel, q):
            minta = '(?=%s)' % re.escape(jel)
            helyek = [m.start() for m in re.finditer(minta, szoveg)]
            if not helyek:
                return None
            if len(helyek) > 1 or len(re.findall(minta, elotte)) > 1:
                raise FejKetertelmu('%s: a csere a `%s` fej jelét érinti, és a jel többször áll (hely: %s)' % (x, jel, poz))
            q = helyek[0]
        ki.append('%d|%s' % (q, tobbi))
    return ';'.join(ki)


def puszta_torles(regi, uj):
    """A `regi` azon karaktereinek sorszámai, amelyek törlése az `uj`-at adja (balról illesztve); None, ha az `uj` nem így áll
    elő, vagy azonos a `regi`-vel."""
    torolt, j = [], 0
    for i, c in enumerate(regi):
        if j < len(uj) and uj[j] == c:
            j += 1
        else:
            torolt.append(i)
    return torolt if torolt and j == len(uj) else None


def bdb_idezetben(szoveg, a, regi, uj):
    """Igaz, ha a `regi` (a `szoveg` `a` helyén) törlése, bármelyik egyenértékű illesztéssel, egy `[BDB: …]` idézetbe ér."""
    elol = next((i for i, (x, y) in enumerate(zip(regi, uj)) if x != y), len(uj))
    hatul = next((i for i, (x, y) in enumerate(zip(regi[::-1], uj[::-1])) if x != y), len(uj))
    if puszta_torles(regi, uj) is None:                 # csere: a közös eleje és vége közti szakasz
        tol, ig = a + elol, a + len(regi) - min(hatul, len(regi) - elol, len(uj) - elol)
    else:
        tol, ig = a + min(elol, len(uj) - hatul), a + max(len(regi) - hatul, elol + len(regi) - len(uj))
    for m in re.finditer(r'\[BDB:', szoveg):
        melyseg, veg = 0, len(szoveg)
        for i in range(m.start(), len(szoveg)):         # a „[…]” jel is szögletes zárójel: a párt mélység szerint
            melyseg += {'[': 1, ']': -1}.get(szoveg[i], 0)
            if not melyseg:
                veg = i + 1
                break
        if tol < veg and ig > m.start():
            return True
    return False


_JEL_HELY = re.compile(r'(\s*\[…\]\s*)')


def _csak_jel(regi, uj):
    """Igaz, ha a két alak csak elhagyott „[…]” jelben és a mellette álló szóközben tér el, és szó, szám nem olvad össze."""
    if uj.count('[…]') >= regi.count('[…]') or regi.count(_POTJEL) - uj.count(_POTJEL) != regi.count('[…]') - uj.count('[…]'):
        return False
    minta = ''.join('(?:%s|\\s*)' % re.escape(x) if i % 2 else re.escape(x) for i, x in enumerate(_JEL_HELY.split(regi)))
    return bool(re.fullmatch(minta, uj)) and \
        _egysegek(regi.replace('[…]', ' ')) == _egysegek(uj.replace('[…]', ' '))


def _konyv_nevvel(sorszam, nev):
    return 'zsolt' if not sorszam and nev[0].isupper() and ekezet_nelkul(nev) == 'zsoltar' else _konyv(sorszam, nev)


def _konyvhelyek(s):
    """[(tól, ig, azonosító)]: a könyvnevek helye, a záró rövidítéspont nélkül."""
    ki = []
    for m in _KONYV_RX.finditer(s):
        k, tol = _konyv_nevvel(m[1] or '', m[2]), m.start()
        if not k and m[1]:
            k, tol = _konyv_nevvel('', m[2]), m.start(2)        # az előtte álló szám nem a könyv sorszáma
        if k:
            ki.append((tol, m.end(), k))
    return ki


def _konyvtorlesek(regi, uj):
    """[(kieső azonosító, maradó azonosító, a hivatkozás száma)]: a hivatkozás előtt álló két szomszédos könyvnév egyikének
    elhagyása, amely (a szóközöktől eltekintve) pontosan az `uj`-at adja."""
    helyek, ki = _konyvhelyek(regi), []
    for x, y in zip(helyek, helyek[1:]):
        szam = re.match(r'\.?\s*(\d+(?::\d+)?)', regi[y[1]:])
        if not szam or not re.fullmatch(r'\.?\s+', regi[x[1]:y[0]]):
            continue
        for ki_, marad in ((x, y), (y, x)):
            veg = ki_[1] + (regi[ki_[1]:ki_[1] + 1] == '.')
            for v in {ki_[1], veg}:
                if ' '.join((regi[:ki_[0]] + ' ' + regi[v:]).split()) == ' '.join(uj.split()):
                    ki.append((ki_[2], marad[2], szam[1]))
    return ki


def _idegen_iras(s):
    return any(unicodedata.category(c)[0] == 'L' and unicodedata.category(c) != 'Lm'
               and not unicodedata.name(c, '').startswith(('LATIN', 'HEBREW')) for c in s)


def _par_az_idezetben(idezet, konyv, szam):
    return any(k == konyv and re.match(r'\.?\s+%s(?!\d|:\d)' % re.escape(szam), idezet[ig:])
               for _tol, ig, k in _konyvhelyek(idezet))


def vers_bont(hely):
    """(könyvazonosító, szám) a „Jóel 3:1” alakú helyből; None, ha nem ilyen."""
    h = _konyvhelyek(hely)
    return (h[0][2], hely[h[0][1]:].strip()) if len(h) == 1 and h[0][0] == 0 else None


def _hely_a_vers(hely, konyv, szam):
    return vers_bont(hely) == (konyv, szam)


def _konyvtetelek(s):
    """[(tól, ig, megmaradó előtag, azonosító)]: a könyvnevek és a zárt listás torz szavak helye."""
    ki = [(tol, ig, '', k) for tol, ig, k in _konyvhelyek(s)]
    for m in re.finditer(r'(?<![\w:])(?:[1-5] ?(?=Chron))?(%s)(?!\w)' % '|'.join(TORZ_SZAVAK), s):     # „1Chron”: a sorszámmal
        if not any(tol < m.end() and m.start() < ig for tol, ig, _e, _k in ki):
            ki.append((m.start(), m.end()) + TORZ_SZAVAK[m[1]])
    return sorted(ki)


def _konyvcserek(regi, uj):
    """[(a jó könyv, a hivatkozás száma)]: az `uj` a `regi`-ből úgy áll elő, hogy a szám előtti egy vagy két könyvnév (torz szó)
    helyére egyetlen könyvnév kerül, minden más karakter azonos, és előtte nem marad másik könyv."""
    tetelek, ki = _konyvtetelek(regi), []
    for i, elso in enumerate(tetelek):
        for x in ([elso], tetelek[i:i + 2]):
            if len(x) == 2 and (x[1][2] or not re.fullmatch(r'\.?\s+', regi[elso[1]:x[1][0]])):
                continue
            veg = x[-1][1]
            for v in {veg, veg + (regi[veg:veg + 1] == '.')}:
                p, s, eleje = regi[:elso[0]], regi[v:], elso[2]
                szam = re.match(r'\.?\s*(\d+(?::\d+)?)', s)
                if not szam or uj == regi or len(uj) < len(p) + len(s) or not uj.startswith(p) or not uj.endswith(s):
                    continue
                y = uj[len(p):len(uj) - len(s)]
                if not y.startswith(eleje):
                    continue
                nev = y[len(eleje):]
                y_t = _konyvtetelek(nev)
                if len(y_t) != 1 or y_t[0][0] != 0 or nev[y_t[0][1]:] not in ('', '.') or y_t[0][2] or y_t[0][3] == 'kron':
                    continue
                if nev.rstrip('.') in TORZ_SZAVAK and not any(regi[t[0]:t[1]] == nev.rstrip('.') == 'Songs' for t in x):
                    continue                                    # torz szó nem írható be; a `Songs` csak megmaradhat
                if any(re.fullmatch(r'\.?\s*', p[t[1]:]) for t in _konyvtetelek(p)):
                    continue                                    # két könyv maradna a szám előtt
                ki.append((y_t[0][3], szam[1]))
    return ki


# öröklött könyvnév: a könyv és a szám között KIZÁRÓLAG számok (×n jelöléssel) és elválasztójelek
_LANC = r'\.?\s+(?:\d+(?::\d+)?(?:\s*\u00d7\s*\d+)?[\s,;=\-\u2010-\u2015]+)+'


def _orokolt(idezet, konyv, szam):
    return any(k == konyv and re.match(_LANC + r'%s(?!\d|:\d)' % re.escape(szam), idezet[ig:])
               for _tol, ig, k in _konyvhelyek(idezet))


def engedely_baj(e, strong, tetelek, megvan, karoli, all_a_versben):
    """A listasor saját igazolásának hibája vagy None. `tetelek`: a `bizonyitek` tanútételei (vagy None), `megvan(név, hely,
    idézet)`: a tanú-visszakeresés; `karoli(könyv, szám)`: a BDB (MT-) szám Károli- (TAHOT-) számai; `all_a_versben(könyv,
    Károli-szám, Strong)`: a TAHOT szerint a vers hordozza-e a Strong-számot."""
    fajta, regi, uj = e['fajta'], e['regi'], e['uj']
    if fajta in ('jel_folyamatos', 'jel_hamis'):
        if not _csak_jel(regi, uj):
            return 'a `regi` és az `uj` nem csak „[…]” jelben és szóközben tér el'
        if fajta == 'jel_hamis':
            if strong not in HAMIS_STRONGOK:
                return '`jel_hamis` csak erre adható: %s' % ', '.join(HAMIS_STRONGOK)
            return None if e['bizonyitek'] == HAMIS_BIZONYITEK else 'a `bizonyitek` nem „%s”' % HAMIS_BIZONYITEK
        if not tetelek or len(tetelek) != 1 or tetelek[0][0] != 'SEFARIA_BDB' or tetelek[0][2] != 'igazol':
            return 'a `bizonyitek` egy `SEFARIA_BDB::<hely>::igazol::<idézet>` tétel'
        _nev, hely, _itelet, idezet = tetelek[0]
        if _POTJEL in idezet:
            return 'az idézet maga is „[…]” jelet hordoz'
        if _idegen_iras(idezet):
            return 'az idézetben nem latin és nem héber írás áll'
        return None if megvan('SEFARIA_BDB', hely, idezet) else 'az idézet nincs meg: SEFARIA_BDB %s' % hely
    if fajta == 'konyvcsere':
        esetek = _konyvcserek(regi, uj)
        if not esetek:
            return 'nem egyetlen könyvnévre cseréli a hivatkozás előtti könyvnevet (torz szót), minden más változatlanul'
        nevek = {t[0] for t in tetelek or ()}
        egytanus = nevek == {'TAHOT'} and (e['tabla'], e['kulcs'], e['cella_hash'], regi, uj) in EGYTANUS
        if nevek != {'SEFARIA_BDB', 'TAHOT'} and not egytanus:
            return 'a `konyvcsere` tanúja mindkettő: `SEFARIA_BDB` és `TAHOT` tétel (egyedül a `TAHOT` csak a zárt listán)'
        for nev, hely, itelet, idezet in tetelek:
            if itelet != 'igazol':
                return 'a `konyvcsere` tanúja `igazol` ítéletű'
            if not megvan(nev, hely, idezet):
                return 'az idézet nincs meg: %s %s' % (nev, hely)
        # (könyv, szám, közvetlenül áll-e a Sefaria-idézetben)
        jok = []
        for k, szam in esetek:
            kozvetlen = any(n == 'SEFARIA_BDB' and _par_az_idezetben(q, k, szam) for n, _h, _i, q in tetelek)
            if egytanus or kozvetlen or any(n == 'SEFARIA_BDB' and _orokolt(q, k, szam) for n, _h, _i, q in tetelek):
                jok.append((k, szam, kozvetlen))
        if not jok:
            return 'a `SEFARIA_BDB` idézete nem a beírt könyvet és számot mutatja együtt'
        celok = [(k, szam, m, kozvetlen) for k, szam, kozvetlen in jok for m in karoli(k, szam)
                 for n, h, _i, _q in tetelek if n == 'TAHOT' and _hely_a_vers(h, k, m)]
        if not celok:
            return 'a `TAHOT` hely nem a célvers (%s)' % ', '.join(
                '%s %s -> %s' % (k, szam, '/'.join(sorted(karoli(k, szam))) or 'nincs megfeleltetés') for k, szam, _z in jok)
        celok = [(k, szam) for k, szam, m, kozvetlen in celok if kozvetlen or all_a_versben(k, m, strong)]
        if not celok:
            return '%s a szócikk Strong-száma (%s) nem áll a célversben' % (
                'az egytanús helyen' if egytanus else 'öröklött könyvnévnél', strong)
        if egytanus:
            for k, szam in celok:
                for masik in sorted({t[3] for t in _konyvtetelek(regi)} - {k, 'kron'}):
                    if any(all_a_versben(masik, m, strong) for m in karoli(masik, szam) | {szam}):
                        return 'a nyersben álló másik könyv versében (%s %s) is áll a %s: a vers nem egyetlen alakot igazol' % (
                            masik, szam, strong)
        return None
    esetek = _konyvtorlesek(regi, uj)
    if not esetek:
        return 'nem pontosan egy könyvnév esik ki a hivatkozás elől, változatlan szám mellett'
    if fajta == 'kettozott_konyv':
        if not any(ki_ == marad for ki_, marad, _szam in esetek):
            return 'a két könyvnév nem ugyanaz a könyv'
        return None if e['bizonyitek'] == ISMETLES else 'a `bizonyitek` nem „%s”' % ISMETLES
    parok = [(marad, szam) for ki_, marad, szam in esetek if ki_ != marad]
    if not parok:
        return 'a két könyvnév ugyanaz a könyv (ez `kettozott_konyv`)'
    if not tetelek:
        return 'a `bizonyitek` nem tanútétel'
    igazolt = False
    for nev, hely, itelet, idezet in tetelek:
        if nev not in ('SEFARIA_BDB', 'TAHOT') or itelet != 'igazol':
            return 'a `ket_konyv` tanúja `igazol` ítéletű SEFARIA_BDB vagy TAHOT tétel'
        if not megvan(nev, hely, idezet):
            return 'az idézet nincs meg: %s %s' % (nev, hely)
        igazolt = igazolt or any(_par_az_idezetben(idezet, *p) if nev == 'SEFARIA_BDB' else _hely_a_vers(hely, *p)
                                 for p in parok)
    return None if igazolt else 'a tanú nem a megmaradó könyvet és számot igazolja: %s' % ', '.join('%s %s' % p for p in parok)


def torles_alkalmazasa(szoveg, honnan, p, hossz, uj, jeloltek):
    """A sor (`szoveg[p:p+hossz]` -> `uj`) engedélyezett törlései. `honnan`: a `szoveg` karaktereinek nyers sorszáma (None: a
    lánc írta); `jeloltek`: [(listasor, a `regi` nyers helye)], a cella érvényes listasorai. -> (a sor `regi`-je a törlések
    elvégzése után, [a felhasznált listasorok]).

    Listasor akkor tartozik a sorhoz, ha a `regi` a cellában érintetlenül áll a nyers helyén, a törlés a sor tartományába esik,
    és a sor egyéb változása az ablakot (a szélét sem) nem érinti."""
    nyers = {x: i for i, x in enumerate(honnan) if x is not None}
    farok, valaszt = szoveg[p + hossz:], []
    for e, a in jeloltek:
        s, m = nyers.get(a), len(e['regi'])
        if s is None or szoveg[s:s + m] != e['regi'] or honnan[s + m - 1] != a + m - 1:
            continue
        egyedul = szoveg[:s] + e['uj'] + szoveg[s + m:]
        if len(egyedul) >= p + len(farok) and egyedul[:p] == szoveg[:p] and egyedul.endswith(farok):
            t, be = puszta_torles(e['regi'], e['uj']), {}
            if t is None:                                   # könyvcsere: a közös eleje és vége közti szakasz cserélődik
                r, u = e['regi'], e['uj']
                elol = next((i for i, (x, y) in enumerate(zip(r, u)) if x != y), min(len(r), len(u)))
                hatul = next((i for i, (x, y) in enumerate(zip(r[::-1], u[::-1])) if x != y), min(len(r), len(u)))
                hatul = min(hatul, len(r) - elol, len(u) - elol)
                t, be = range(elol, len(r) - hatul), {s + elol: u[elol:len(u) - hatul]}
            valaszt.append((e, s, {s + i for i in t}, be))
    while valaszt:
        torolt, beirt, marad = set(), {}, []
        for x in valaszt:
            if not (torolt | set(beirt)) & (x[2] | set(x[3])):
                torolt |= x[2]
                beirt.update(x[3])
                marad.append(x)
        ki = ''.join(beirt.get(i, '') + ('' if i in torolt else c) for i, c in enumerate(szoveg)) + beirt.get(len(szoveg), '')
        if len(ki) < p + len(farok) or ki[:p] != szoveg[:p] or not ki.endswith(farok):
            valaszt = marad[:-1]
            continue
        regi = ki[p:len(ki) - len(farok)]
        ops = [(p + i, p + j) for op, i, j, _k, _l in difflib.SequenceMatcher(None, regi, uj, autojunk=False).get_opcodes()
               if op != 'equal']

        def erinti(x):
            tol, ig = (h - sum(t < h for t in torolt) + sum(len(u) for t, u in beirt.items() if t < h)
                       for h in (x[1], x[1] + len(x[0]['regi'])))
            return any(tol <= i <= ig if i == j else i < ig and j > tol for i, j in ops)
        jo = [x for x in marad if not erinti(x)]
        if len(jo) == len(valaszt):
            return regi, [x[0] for x in jo]
        valaszt = jo
    return szoveg[p:p + hossz], []
