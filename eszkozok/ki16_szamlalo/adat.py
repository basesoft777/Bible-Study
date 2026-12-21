#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
adat.py -- KI16.2: a 6 adat-eredetu ok lapszoveg-szamlaloja (F241 D53, KI16 terv 3. pont).

Az ok szamlaloja a KESZ LAP SZOVEGET nezi (`lexikon/<ID>_TUDOMANYOS.md`, soronkent), nem a tablat. A modul tiszta:
`talalatok(lap_id, szoveg)` nem hiv halot/DB-t es fajlt sem olvas; a hibalistakat modulszinten tolti be (egyszer, import-
kor, a repo gyokerehez viszonyitva, nem a CWD-hez). Kotelezo interfesz (a KI16.4 kapu importalja): `OK_IDK`, `talalatok`.

A hibat a lapon kerestem; a hiba alakjat a forras-helybol ertettem meg. Okonkent: a hiba alakja, a minta oka, a kizart
alpozitiv-osztaly.

K-INDOK (adat/jeloltek.tsv:660,661,693; adat/elutasitasi_okok.tsv:31,67)
  Hiba alakja: hibas kizarasi indok-szoveg a lapon. (1) A jeloltek.tsv:659 (1Kir 13:34) indoka, amelyben a vers tenyleg
  a „fold szineről” fordulatot tartalmazza, szo szerint at van masolva a :660 (1Kir 14:15-16) es :661 (2Kir 17:22-23)
  sorba, de azok a versek nem ezt a fordulatot mondjak (a 14:15 „erről a jó foldről”, a 2Kir 17:23 „foldjerol”) -> a lap
  738. es 740. sora. (2) A jeloltek.tsv:693 (1Moz 41:52) indoka szerint a קָרָא es a שֵׁם „nem egy szerkezetben” all, holott
  a 41:52 nevadas (a vers neve a קָרָא targya); a hamis indok az elutasitasi_okok.tsv:31 osszesito mintajan at kerul a lap
  409. soraba.
  Minta oka: az indok-mondat a (vers, szoveg) parhoz kotott: az 1Kir 13:34 sorban ugyanez a mondat IGAZ (737. sor), a
  tobbi csoporttag soraban az „egy versben, de nem egy szerkezetben” allitas lehet igaz. Ezert a minta a sor ELEJERE kotott
  `| <igehely> |` cella + a mondat egyutt.
  Kizart alpozitiv: az 1Kir 13:34 sor (igaz indok); a csoportcimke es az osszegzo tabla sora („A hivas es a nev nem egy
  szerkezetben | 21 | ...”, 147. es 392. sor): a cimke a tobbi 20 versre igaz marad, a 41:52 kikerulese utan is.
  (3) H6 (javitokor): a HAMART 795. sor (Jóel 1:10) „a fold gyaszol” sora a „...megnevezett bun es a lanc szava nelkul”
  cimkevel hamis (a TAHOT Jóel 1:10 tartalmazza az אֲדָמָה-t, H0127; elutasitasi_okok.tsv:67, jeloltek.tsv:927); a masik
  negy ilyen cimkejű vers (Jer 12:11, Jer 14:2, Hós 10:5, Ámós 1:2) igaz -> a minta a `| Jóel 1:10 |` cellahoz kotott.
  A H6 a vizsgalistan nincs (nem proba-sor).

THAYER-OCR (konkordancia/Thayer_teljes.tsv:2627 -> adat/forditasok.tsv:8053)
  Hiba alakja: a G2671 (κατάρα) Thayer-szocikk OCR-hibas angol szovege („near by God”; „opposed to εὐλογία to being cursed”,
  az eredetiben „near to a curse”, „opposed to εὐλογία; to be cursed”) hibas magyar forditast ad a lapon (1095. sor).
  Minta oka: az OCR-hiba a forditasba beolvadt, mondatreszletekke vaslt: a ket hibas magyar fordulat es a nyers OCR-token
  (`Verfiuchung`, fl -> fi) szo szerint rogzitve.
  Kizart alpozitiv: a hibas fordulatok csak a szocikk ezen mondataiban allnak, mashol nem ertelmesek.
  Biztossag: a `γῆ κατάρας ἐγγύς, Isten közelében` (H11) valodi hiba; a `szemben εὐλογία szóval: átkozottnak lenni`
  (H12) a szamlalo-ellenor szerint NEM ELDONTHETO (a nyomtatott Thayer-szoveg nincs a repoban; a nyers OCR szo szerinti,
  ertelmes forditasa) -- a vizsgalista resze, ezert marad.

L11-SORREND (adat/bdb_forras_javitas.tsv: `heber_sorrend` / `jelolt_marad` sorok)
  Hiba alakja: a BDB-forras tobbszavas heber futamainak szosorrendje fordit (a forrasban vizualis sorrend), a
  forras_javit.py csak azt a futamot javitja, amelynek a megforditott alakjat a TAHOT igazolja (`javitva`); a `jelolt_marad`
  sor forras_alakja valtozatlanul kerul a lapra (pl. `מִן־הָא ׳עָפָר` az `עָפָר מִן־הָא׳` helyett).
  A vizsgalista 7 sora a lapon szemmel talalt 7 hely; a TENYLEGES populacio nagyobb (ugyanazon sorokban tovabbi forditott
  futamok: pl. `רעה מַעֲשֵׂה`, `הים מי`), ezert a minta a tabla osszes alkalmas sorabol epul.
  Minta: a rogzitett kulcslista `naplok/KI16_meres/adat/l11_sorrend_kulcsok.tsv` (a `--epit-l11` allitja elo az
  adat/bdb_forras_javitas.tsv-bol): minden `heber_sorrend` / `jelolt_marad` sor forras_alakja, ahol a „heber Biblia nem
  dont” (egyik alak sem all / mindket alak all), >= 2 szoval (szo = >= 2 heber betu; az egybetus rovidites `׳א` nem szo),
  magan- es mellekhangzo-jelek nelkuli „csontvaz”-kulccsal (maqaf/rafe nelkul, a ד/ר osszevonva, mert a res_dalet javitas
  a lapon mar lefutott a tablasor forras_alakjan nem). A kulcs szohatarhoz kotott (elotte/utana nem heber betu); a
  kulcsok tartalmazasa (hosszabb futam resze) nem kulon talalat.
  Javitokor: (5) A gepi „hivatkozott TAHOT-versben a lap sorrendjeben allo” kizaras ALAPBOL KI (technikai dontes, a
  mero-gazda): a szamlalo-ellenor merese szerint a lazitott valtozat 13/325 erosen hibas kizarast adott (valodi forditott
  futamok: `המלך ׃חי ארני חי` 2Sam 15:21, `צר לא` Ezs 63:9 stb.), a szukitett (egesz TAHOT-morfema-hatarra igazitott szavak,
  rovidites csak elotagkent, forditott sorrend nelkul, res <= 12 betu; `illeszkedik`) is szivarog: mintan 5/56 (8,9%) erosen
  hibas, a 253 gepi kizartban legalabb 11 hibas (>= 4,3%). A kapu fo kockazata az alnegativ, ezert az `--epit-l11` alapbol
  semmit nem zar ki gepileg; a kod az opcionalis `--epit-l11 --kizar-elore` kapcsolo mogott maradt (kimenet:
  l11_kizart_elore.tsv; a repoban a gepi kizartak fajlja torolve). (5b) KIZARAS csak az EXPLICIT, kezzel igazolt lista
  (l11_kizart_kezi.tsv: kulcs, vers, miert): `בח ׳דבק` (2Kir 3:3), `׳וְשׁ אַרְצָה` (1Moz 38:9), `׳מש מטה` (Peld 15:24),
  `׳הש רים` (Jer 49:9) -- a sorrend a hivatkozott versben a lap sorrendje, csak a rovidites-jel (׳) csuszott el.
  (6) A kulcslista fejlecebe rogzitett forras-sha-t a `lista_friss()` veti ossze a forrassal; elavulasnal a CLI
  figyelmeztet es 3-as kilepesi kodot ad (a `talalatok` tiszta marad).
  Kizart alpozitiv: (1) az `irasjel vagy sziglum a futamban` sorok (felsorolasok, pl. `שְׁמָא שֵׁם,`: a sorrend
  jelentestelen); (2) az egy szavas / egybetus rovidites-sorok (`׳א`, `׳י`); (3) minden kulcs, amely egy `javitva` sor
  javitott alakja vagy egy `valodi_sorrend` sor forras_alakja (ott a „megforditott” alak a helyes sorrend); (4) a
  szohatar-szabaly (`ישמח לב` nem talalat a `שמח לב` kulcsra).

L12-BETUCSERE (konkordancia/BDB_teljes_unabridged.tsv:6660,6966,7501)
  Hiba alakja: betucserés heber alak a BDB-szovegben, a lapra valtozatlanul atkerul: `אושׁ` (אִישׁ helyett, י -> ו),
  `וְקָרָזת` (וְקָרָאת helyett, א -> ז), `אַוְּכִּיר` (אַזְכִּיר helyett, ז -> ו), `קְלרא` (arami קְרָא, extra ל); es egy negyedik,
  a vizsgalistan nem szereplő, a lap szovegkornyezeteben (a hivatkozott vers) megerositett tovabbi hat:
  `בְּאָוְבֵי` (ISTENTISZT 753; בְּאָזְנֵי helyett, ז -> ו es נ -> ב), `אֲוַמֵּר` (831; אֲזַמֵּר, 2Sam 22:50), `וֶה` (831; זֶה,
  2Moz 3:15), `הִןכִּיר` (831; הִזְכִּיר, ז -> ן), `עְבָאוֺת` (831; צְבָאוֺת, צ -> ע), `עָשָׂח` (HAMART 1709; עָשָׂה, ה -> ח).
  Minta oka: a lapon a hiba alakja csak az adat hibas ertekebol ismerheto, ezert a hibas ALAKOK rogzitett listaja (11
  alak; teljes szo). Eredete reszben kezi, reszben gepi: a negy vizsgalista-alak es a `בְּאָוְבֵי` (ז -> ו, נ -> ב), a
  `מפגי` (HAMART 1757, Hós 10:15: ג a נ helyett; TAHOT מִפְּנֵי) a TAHOT-tanus keresesbol (a lap Hebrew szavai, amelyek
  a TAHOT-ban nincsenek meg, de egy ו/ז/י/א/ג/נ csere utan megvannak) vagy az ellenor leletebol; az `אֲוַמֵּר` (ז -> ו),
  `וֶה` (ז -> ו), `הִןכִּיר` (ז -> ן), `עְבָאוֺת` (צ -> ע), `עָשָׂח` (ה -> ח) a hivatkozott vers kezi atolvasasabol (ezek
  maguk is ervenyes vagy tul rovid szavak, a gepi keresesbol kiesnek). A `בֵּרַח` (ISTENTISZT 831) NEM bizonyitott: nincs
  a listan. A teljes TAHOT-szures a BDB egesz szovegen 4396 jeloltet adna (zaj), ezert nem altalanosito szuro, hanem
  megerositett lista.
  Kizart alpozitiv: a TAHOT-ban nem tamasztott, de jo alakok (arami, kesei heber, tulajdonnev); a minta teljes szo
  (elotte/utana nem heber betu es nem pont), igy a javitott alak (`אִישׁ`) nem talalat.

BDB-VERSHIV (BDB_teljes_unabridged.tsv:7327 Deut 4:28 -> 4:25; :7501 Gen 32:9 -> 32:29)
  Hiba alakja: hibas vershivatkozas a BDB-szovegben; a lapon `5Moz 4:28 (+ a cselekedet igeje)` es `שִׁמְךָ 1Moz 32:8
  (heber szamozas: 32:9)`.
  Minta oka: az igehely onmagaban nem hiba (a 144. sor 5Moz 4:28-at joggal idezi), csak a BDB-szocikk szovegkozegeben;
  ezert a hivatkozas a kozeget is tartalmazza (`(+ a cselekedet igeje)`, ill. a megelozo `שִׁמְךָ`).
  Kizart alpozitiv: 5Moz 4:28 mas kozegben; 1Moz 32:8 / 32:9 mas kozegben (Jakab imaja).

USZ-ONOMA (adat/lapgen_sablonok.tsv:622,917; eszkozok/lapgen/szamitas/szotari_karoli.py:138)
  Hiba alakja: az ISTENTISZT-lap ujszovetsegi sorainak `strong` mezojebol hianyzik a formula ὄνομα-tagja, ezert harom
  gepi mondat hamis allitast ir a שֵׁם-rol: (1) `a szonak a motivumban nincs ujszovetsegi parja, ezert egyezes nem
  varhato` (s4.p6.szo.nincs_par, 884. sor); (2) a Karoli-szavak tablaja `**nev** (16)` (az UJSZ-i versek nelkul; 1041.
  sor); (3) `nincs a fordulat szavat erinto valtozat` (s9.usz.valt.nincs.szopar, 1442. sor).
  Javitokor (kapitanyi dontes, D53 harom sablonmondata): az 1444. sor `csak a fordulat szavait erinto elteresek
  szerepelnek` allando modszertani labjegyzet (lapgen_sablonok.tsv:887), NEM talalat; a `--proba-ki15` az I26 sort akkor
  tekinti MEGTALALTnak, ha az 1442 talalat (PROBA_KIVETEL; a vizsgalista-fajl valtozatlan). A (1) mondat sablonvaltozatai
  (`s4.p6.szo.nincs_par(.helyek)`, `.ures(.helyek)`) mind `nincs ujszovetsegi parja` + `,` / `.` veggel: a `.ures` valtozat
  (`... nincs ujszovetsegi parja. Ezek gorog forditasat ...`) a ", ezert egyezes nem varhato" nelkul ugyanazt a hamis
  allitast irja -> szinten talalat (a `שֵׁם (sém)` szora kotve).
  Minta: (1) csak a `שֵׁם (sém)` szora kotve (a HAMART-lap 8 hasonlo mondata IGAZ: ott nincs UJSZ-i par); (2) a `**név**`
  sor ott talalat, ahol ugyanabban a Karoli-szavak blokkban mas sor UJSZ-i igehelyet sorol, a `név` sor viszont nem; (3) a
  ket mondat szo szerint.
  Kizart alpozitiv: a HAMART-lap `nincs ujszovetsegi parja` mondatai; `nincs az itt vizsgalt szot erinto valtozat` (a
  szukitett mondat); `**név**` sor UJSZ-i igehellyel.

Hasznalat: python eszkozok/ki16_szamlalo/adat.py --elonezet <mappa> [--lap HAMART-001 ...] [--tsv <ki>]
           [--proba-ki15 <ki15_leletek.tsv>] | --epit-l11 (a kulcslista ujraepitese)
"""
import argparse
import hashlib
import os
import re
import sys
import unicodedata

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
L11_LISTA = os.path.join(REPO, 'naplok', 'KI16_meres', 'adat', 'l11_sorrend_kulcsok.tsv')
L11_KEZI = os.path.join(os.path.dirname(L11_LISTA), 'l11_kizart_kezi.tsv')
FORRAS_JAVITAS = os.path.join(REPO, 'adat', 'bdb_forras_javitas.tsv')
LAPOK = ('HAMART-001', 'ISTENTISZT-001', 'TEREMT-001', 'ANTROP-001')

OK_IDK = ('K-INDOK', 'THAYER-OCR', 'L11-SORREND', 'L12-BETUCSERE', 'BDB-VERSHIV', 'USZ-ONOMA')


def _nfc(s):
    return unicodedata.normalize('NFC', s)


_TAG = re.compile(r'<[^>]*>')
_HEB = re.compile('[\u05d0-\u05ea]')


def _betu(c):
    return '\u05d0' <= c <= '\u05ea'


# ---------------------------------------------------------------------------------------------------------------------
# Csontvaz (L11): magan- es kozjegyek, maqaf, rafe, LRM/RLM nelkul; ד -> ר osszevonva; szokozfutam = 1 szokoz.

def _csontvaz(szoveg):
    """(csontvaz, idx): idx[i] = a csontvaz i. karakterenek helye a `szoveg`-ben."""
    ki, idx = [], []
    for i, c in enumerate(szoveg):
        for d in unicodedata.normalize('NFD', c):
            if unicodedata.combining(d) or d in '\u05be\u05bf\u200e\u200f\u200b':
                continue
            if d.isspace():
                if ki and ki[-1] != ' ':
                    ki.append(' ')
                    idx.append(i)
                continue
            ki.append('\u05e8' if d == '\u05d3' else d)
            idx.append(i)
    return ''.join(ki), idx


def _szavak(kulcs):
    return [t for t in kulcs.split() if len(_HEB.findall(t)) >= 2]


def _l11_betolt():
    """A rogzitett kulcslista (modulszinten, egyszer): {az elso 3 karakter: [kulcs, ...]}."""
    if not os.path.isfile(L11_LISTA):
        return None     # a talalatok() hibaval all meg; a --epit-l11 elotte is futhat
    idx = {}
    with open(L11_LISTA, encoding='utf-8') as f:
        fej = None
        for sor in f:
            sor = sor.rstrip('\n')
            if not sor or sor.startswith('#'):
                continue
            if fej is None:
                fej = sor.split('\t')
                continue
            kulcs = sor.split('\t')[0]
            idx.setdefault(kulcs[:3], []).append(kulcs)
    for lista in idx.values():
        lista.sort(key=len, reverse=True)
    return idx


_L11_IDX = _l11_betolt()

# ---------------------------------------------------------------------------------------------------------------------
# Rogzitett mintak (a lap tag-mentes, NFC szovegere)

_KINDOK_MINTAK = (
    (('1Kir 14:15-16', '2Kir 17:22-23'), _nfc('a „föld színéről” fordulat itt a szövetségi rendben áll')),      # H5
    (('1Móz 41:52',), _nfc('egy versben áll, de nem egy szerkezetben')),                                       # I6
    (('Jóel 1:10',), _nfc('megnevezett bűn és a lánc szava nélkül')),                                          # H6
)

_THAYER = tuple(_nfc(x) for x in (
    'γῆ κατάρας ἐγγύς, Isten közelében',
    'szemben εὐλογία szóval: átkozottnak lenni',
    'Verfiuchung',
))

# L12: a megerositett hibas alakok (teljes szo)
_L12_ALAKOK = tuple(_nfc(x) for x in (
    'אושׁ',
    'קְלרא',
    'וְקָרָזת',
    'אַוְּכִּיר',
    'בְּאָוְבֵי',
    'אֲוַמֵּר',
    'וֶה',
    'הִןכִּיר',
    'עְבָאוֺת',
    'עָשָׂח',
    'מפגי',
))
_L12_RE = re.compile('(?<![\u0590-\u05ff])(?:' + '|'.join(re.escape(a) for a in _L12_ALAKOK) + ')(?![\u0590-\u05ff])')

_VERSHIV = (
    re.compile(re.escape('5Móz 4:28 (+ a cselekedet igéje)')),
    re.compile(re.escape(_nfc('שִׁמְךָ')) + '[\u200e\u200f\\s]*' + re.escape('1Móz 32:8 (héber számozás: 32:9)')),
)

_USZ_NEV = re.compile(re.escape(_nfc('שֵׁם (sém)')) + r' a motívum [^;]{1,60}?ószövetségi versében áll; '
                      r'a szónak a motívumban nincs újszövetségi párja[,.]')
_USZ_MONDATOK = ('nincs a fordulat szavát érintő változat',)
_USZ_NEV_SOR = re.compile(r'^- \*\*név\*\* \((\d+)\) — ')
_UJSZ_KONYV = re.compile(r'(?<![\w])(?:Mt|Mk|Luk|Ján|ApCsel|Róm|[12]Kor|Gal|Ef|Fil|Kol|[12]Thessz|[12]Tim|Tit|Filem|Zsid|Jak|'
                         r'[12]Pét|[123]Ján|Júd|Jel) \d+:\d+')
_SOR_CELLA = re.compile(r'^\| ([^|]+?) \|')


def _kivag(plain, a, b):
    s = plain[a:b].replace('\t', ' ').strip()
    return s if len(s) <= 160 else s[:157] + '...'


def _l11_talalatok(plain):
    if _L11_IDX is None:
        raise FileNotFoundError('hianyzik az L11 kulcslista: %s (python eszkozok/ki16_szamlalo/adat.py --epit-l11)'
                                % L11_LISTA)
    s, idx = _csontvaz(plain)
    tal = []
    for p in range(len(s)):
        jel = _L11_IDX.get(s[p:p + 3])
        if not jel:
            continue
        if _betu(s[p]) and p > 0 and _betu(s[p - 1]):
            continue
        for k in jel:
            if not s.startswith(k, p):
                continue
            e = p + len(k)
            if _betu(k[-1]) and e < len(s) and _betu(s[e]):
                continue
            tal.append((p, e))
    tal.sort(key=lambda x: (x[0], -(x[1] - x[0])))
    ki, vege = [], -1
    for p, e in tal:          # a hosszabb futam reszeként talalt rovidebb kulcs nem kulon talalat
        if e <= vege:
            continue
        ki.append((p, e))
        vege = max(vege, e)
    return [_kivag(plain, idx[p], idx[e - 1] + 1) for p, e in ki]


def talalatok(lap_id, szoveg):
    """(ok_id, sor_szam (1-tol), idezet) -- a lap teljes szovegere; tiszta fuggveny (fajl/halo/DB nelkul)."""
    sorok = [_TAG.sub('', x) for x in _nfc(szoveg).split('\n')]
    ki = []
    for n, plain in enumerate(sorok, 1):
        # K-INDOK
        m = _SOR_CELLA.match(plain)
        if m:
            ref = m.group(1).strip()
            for refek, mondat in _KINDOK_MINTAK:
                if ref in refek and mondat in plain:
                    a = plain.index(mondat)
                    ki.append(('K-INDOK', n, _kivag(plain, max(0, a - 40), a + len(mondat) + 40)))
                    break
        # THAYER-OCR
        for t in _THAYER:
            a = plain.find(t)
            while a >= 0:
                ki.append(('THAYER-OCR', n, _kivag(plain, a, a + len(t))))
                a = plain.find(t, a + 1)
        # L11-SORREND
        for idez in _l11_talalatok(plain):
            ki.append(('L11-SORREND', n, idez))
        # L12-BETUCSERE
        for m in _L12_RE.finditer(plain):
            ki.append(('L12-BETUCSERE', n, _kivag(plain, max(0, m.start() - 20), m.end() + 10)))
        # BDB-VERSHIV
        for rx in _VERSHIV:
            for m in rx.finditer(plain):
                ki.append(('BDB-VERSHIV', n, _kivag(plain, m.start(), m.end())))
        # USZ-ONOMA
        for m in _USZ_NEV.finditer(plain):
            ki.append(('USZ-ONOMA', n, _kivag(plain, m.start(), m.end())))
        for t in _USZ_MONDATOK:
            a = plain.find(t)
            if a >= 0:
                ki.append(('USZ-ONOMA', n, _kivag(plain, a, a + len(t))))
    # USZ-ONOMA 2: a `**nev** (n)` sor, ha a Karoli-szavak blokk mas soraiban van UJSZ-i igehely, a `nev` sorban nincs
    for n, plain in enumerate(sorok, 1):
        if not _USZ_NEV_SOR.match(plain):
            continue
        a = n - 1
        while a - 1 >= 0 and sorok[a - 1].startswith('- **'):
            a -= 1
        b = n - 1
        while b + 1 < len(sorok) and sorok[b + 1].startswith('- **'):
            b += 1
        masok = [sorok[i] for i in range(a, b + 1) if i != n - 1]
        if any(_UJSZ_KONYV.search(x) for x in masok) and not _UJSZ_KONYV.search(plain):
            ki.append(('USZ-ONOMA', n, _kivag(plain, 0, 80)))
    ki.sort(key=lambda x: (x[1], OK_IDK.index(x[0])))
    return ki


# ---------------------------------------------------------------------------------------------------------------------
# A rogzitett L11 kulcslista epitese (a tablabol; futtatas: --epit-l11)

def forras_sha(forras=FORRAS_JAVITAS):
    """A forras sha256-ja (az elso 12 hex), a sorvegek (CRLF -> LF) normalizalasa utan: a Windows- es a CI-checkout azonos."""
    with open(forras, 'rb') as f:
        adat_b = f.read().replace(b'\r\n', b'\n')
    return hashlib.sha256(adat_b).hexdigest()[:12]


_SHA_FEJ = re.compile(r'bdb_forras_javitas\.tsv@([0-9a-f]{12})')


def lista_friss(lista=L11_LISTA, forras=FORRAS_JAVITAS):
    """(friss, uzenet): a kulcslista fejlecebe rogzitett sha egyezik-e a forrassal. A `talalatok` ettol fuggetlen (tiszta);
    a CLI kiirja a figyelmeztetest, es nem 0-val lep ki, ha a lista elavult (ujraepites: --epit-l11)."""
    if not os.path.isfile(lista):
        return False, 'hianyzik az L11 kulcslista: %s' % lista
    with open(lista, encoding='utf-8') as f:
        m = _SHA_FEJ.search(f.readline())
    if not m:
        return False, 'az L11 kulcslista fejlecebol hianyzik a forras sha-ja'
    mostani = forras_sha(forras)
    if m.group(1) != mostani:
        return False, ('az L11 kulcslista elavult: a fejlecben %s, a(z) %s mostani sha-ja %s; futtasd: python '
                       'eszkozok/ki16_szamlalo/adat.py --epit-l11' % (m.group(1), os.path.basename(forras), mostani))
    return True, 'az L11 kulcslista friss (%s)' % mostani


def _norm_betuk(t):
    """Csak heber betuk (NFD-ben, a pontok nelkul); ד -> ר (mint a kulcs). A vegso alakot es a פ/מ-t SZANDEKOSAN nem vonja
    ossze: a szukitett illesztes ne illeszkedjen veletlenul (pl. a `המ` rovidites a `הם` morfemara)."""
    return ''.join(c for c in unicodedata.normalize('NFD', t) if _betu(c)).replace('\u05d3', '\u05e8')


def _tokenek(kulcs):
    """[(betuk, reszleges)]: a kulcs szavai; `reszleges` = rovidites (geres / zarojel van benne): csak a szo ELEJE kotott."""
    return [(_norm_betuk(t), any(c in t for c in "\u05f3'()")) for t in kulcs.split() if _HEB.search(t)]


def illeszkedik(tokenek, sorok, fordit=False, res=12):
    """Szuk, szoigazitott illesztes (L11 elore-kizaras): a TAHOT-vers morfematombjei (`sorok`, a vazuk) folyamaban a
    kulcs szavai SORRENDBEN (`fordit`: megforditva) allnak, a szavak EGESZ morfema-hatarra igazitva mindket vegukon; a
    rovidites (reszleges token) csak elotagkent, a morfema elejere igazitva; a szavak kozt legfeljebb `res` betu rés."""
    cat = ''.join(sorok)
    kezd, veg, p = set(), set(), 0
    for r in sorok:
        kezd.add(p)
        p += len(r)
        veg.add(p)
    seq = tokenek[::-1] if fordit else tokenek

    def jelolt(tok, lo):
        szo, resz = tok
        ki = []
        i = cat.find(szo, lo) if szo else -1
        while i >= 0:
            e = i + len(szo)
            if i in kezd and (resz or e in veg):
                ki.append((i, e))
            i = cat.find(szo, i + 1)
        return ki

    def megy(n, pos):
        if n == len(seq):
            return True
        for i, e in jelolt(seq[n], pos):
            if n and i - pos > res:
                continue
            if megy(n + 1, e):
                return True
        return False
    return len(seq) >= 2 and megy(0, 0)


def _versek_laza(HS, hv, strong, alak, rés=80):
    """A futam utan hivatkozott versek (Karoli-kulcsok) lazitott keresese: az `alak` minden szo szerinti elofordulasa a
    BDB-szocikk szovegeben, az utana (legfeljebb `rés` karakterre, kozben angol glossza is allhat) kovetkezo hivatkozas
    (adat/bdb_vers_jelentes.tsv). A HivatkozottVers.vers csak egyertelmu, glossza nelkuli esetet fogad el; ez csak a
    kizaro szuronek keres tobbet (a javitas nem hasznalja)."""
    st = HS._strong_pad(strong)
    flat = hv.flat.get(st)
    if not flat:
        return []
    ki = []
    for forma in {alak, unicodedata.normalize('NFC', alak), unicodedata.normalize('NFD', alak)}:
        i = flat.find(forma)
        while i >= 0:
            e = i + len(forma)
            for hp, kar, szurt in hv.hiv.get(st, []):
                if hp >= e:
                    if kar and szurt != '1' and hp - e <= rés and kar not in ki:
                        ki.append(kar)
                    break
            i = flat.find(forma, i + 1)
    return ki


def hivatkozott_vers_sorrend():
    """{csontvaz-kulcs: (vers, 'elore')}: azok a `heber_sorrend` futamok, amelyek a BDB-ben hivatkozott TAHOT-versben a
    LAP sorrendjeben allnak (a szavak a futam sorrendjeben, a rovidites elotag-egyezessel; a megforditott sorrendben
    nem). Az ilyen futam sorrendje helyes (csak a rovidites-jel (׳) csuszott el: mas hiba), nem L11. A hivatkozott verset a
    forras_javit.py hivatkozott-vers-proba gepezete adja (HS.HivatkozottVers.vers hivasainak elfogasa), kiegeszitve a
    lazitott `_versek_laza`-val (angol glossza a futam es a hivatkozas kozott); a kulcs csak akkor esik ki, ha MINDEN
    elofordulasanak minden vizsgalhato versen a lap sorrendje all, a megforditott nem. Futtatas ~2 perc."""
    sys.path.insert(0, os.path.join(REPO, 'eszkozok', 'bdb_jelolt'))
    import forras_javit as FJ
    import heber_sorrend as HS
    import collections
    rec = []
    eredeti = HS.HivatkozottVers.vers

    def fogo(self, strong, szoveg, poz, alak):
        v = eredeti(self, strong, szoveg, poz, alak)
        versek = _versek_laza(HS, self, strong, alak)
        if v and v not in versek:
            versek.append(v)
        if versek:
            rec.append((alak, versek))
        return v
    HS.HivatkozottVers.vers = fogo
    try:
        FJ.heber_sorrend_sorok(collections.Counter(), '2026-11-10')
    finally:
        HS.HivatkozottVers.vers = eredeti
    tahot = collections.defaultdict(list)
    with open(FJ.TAHOT_UT, encoding='utf-8') as f:
        next(f)
        for ln in f:
            m = ln.rstrip('\n').split('\t')
            if len(m) > 2:
                x = _norm_betuk(m[2])
                if x:
                    tahot[m[0]].append(x)
    itelet = {}
    for js, versek in rec:
        k = _csontvaz(_nfc(js))[0].strip()
        tok = _tokenek(k)
        if len(tok) < 2:
            continue
        for v in versek:
            if v not in tahot:
                continue
            elore = illeszkedik(tok, tahot[v])
            hatra = illeszkedik(tok, tahot[v], fordit=True)
            itelet.setdefault(k, []).append((v, elore and not hatra))
    return {k: (l[0][0], 'elore') for k, l in itelet.items() if l and all(x[1] for x in l)}


def kezi_kizart(ut=L11_KEZI):
    """A kezzel igazolt kizarasok kulcsai (l11_kizart_kezi.tsv: kulcs, vers, miert); a fajl kezi karbantartasu."""
    kulcsok = set()
    if os.path.isfile(ut):
        with open(ut, encoding='utf-8') as f:
            for sor in f:
                sor = sor.rstrip('\n')
                if not sor or sor.startswith('#') or sor.startswith('kulcs\t'):
                    continue
                p = sor.split('\t')
                if len(p) < 3 or not all(x.strip() for x in p[:3]):
                    raise ValueError('hibas sor a(z) %s fajlban: %r' % (os.path.basename(ut), sor))
                kulcsok.add(p[0])
    return kulcsok


def epit_l11(forras=FORRAS_JAVITAS, ki=L11_LISTA, elore=None, kezi=None, kizar_elore=False):
    """A kulcslista (`ki`) epitese. ALAPBOL csak a kezi, igazolt kizarasok (l11_kizart_kezi.tsv) szamitanak; a gepi
    „elore allo” kizaras (`kizar_elore`, CLI: --kizar-elore) opcionalis, a mert hibaarany miatt alapbol KI: `elore`:
    {kulcs: (vers, 'elore')}, alapbol a hivatkozott-vers proba (hivatkozott_vers_sorrend, ~2 perc); ekkor a kizartak a
    `ki` melletti l11_kizart_elore.tsv-ba kerulnek."""
    sorok = []
    with open(forras, encoding='utf-8') as f:
        for s in f:
            s = s.rstrip('\n').rstrip('\r')
            if s.startswith('#') or not s:
                continue
            sorok.append(s.split('\t'))
    fej = sorok[0]
    ix = {n: i for i, n in enumerate(fej)}
    kizart = set()
    for r in sorok[1:]:
        if len(r) < len(fej) or r[ix['hiba']] != 'heber_sorrend':
            continue
        if r[ix['allapot']] == 'javitva':
            kizart.add(_csontvaz(_nfc(r[ix['javitott_alak']]))[0].strip())
        elif r[ix['allapot']] == 'valodi_sorrend':
            kizart.add(_csontvaz(_nfc(r[ix['forras_alak']]))[0].strip())
    if not kizar_elore:
        elore = {}
    elif elore is None:
        elore = hivatkozott_vers_sorrend()
    if kezi is None:
        kezi = kezi_kizart()
    kulcsok, kiesett = {}, {}
    for r in sorok[1:]:
        if len(r) < len(fej) or r[ix['hiba']] != 'heber_sorrend' or r[ix['allapot']] != 'jelolt_marad':
            continue
        indok = r[ix['indok']]
        if indok.startswith('a héber Biblia nem dönt (egyik alak'):
            oszt = 'egyik_alak_sem'
        elif indok.startswith('a héber Biblia nem dönt (mindkét alak'):
            oszt = 'mindket_alak'
        else:
            continue    # irasjel / sziglum a futamban: kizart
        k = _csontvaz(_nfc(r[ix['forras_alak']]))[0].strip()
        if len(_szavak(k)) < 2 or k in kizart or re.search('[A-Za-z0-9\u1d00-\u1dbf]', k):
            continue
        if k in kezi:
            continue    # kezzel igazolt kizaras (l11_kizart_kezi.tsv)
        if k in elore:
            kiesett.setdefault(k, (r[ix['strong']], r[ix['sorszam']], oszt, elore[k][0]))
            continue
        kulcsok.setdefault(k, (r[ix['strong']], r[ix['sorszam']], oszt))
    sha = forras_sha(forras)
    os.makedirs(os.path.dirname(ki), exist_ok=True)
    with open(ki, 'w', encoding='utf-8', newline='\n') as f:
        f.write('# KI16.2: az L11-SORREND rogzitett kulcslistaja (a generalo: eszkozok/ki16_szamlalo/adat.py --epit-l11). '
                'Forras: adat/bdb_forras_javitas.tsv@%s (sha256 az elso 12 hex, sorveg-normalizalva), `heber_sorrend` / '
                '`jelolt_marad` sorok, a heber Biblia nem dont (egyik/mindket alak); >= 2 szo; kizarva: irasjel/sziglum-'
                'futamok, egybetus rovidites, a javitva sorok javitott es a valodi_sorrend sorok forras alakja, es a '
                'kulcsok, amelyek a hivatkozott TAHOT-versben a lap sorrendjeben allnak (l11_kizart_elore.tsv). Kulcs = '
                'csontvaz (magan- es kozjel, maqaf, rafe nelkul, D -> R osszevonva). Kezzel nem szerkesztendo.\n' % sha)
        f.write('kulcs\tstrong\tsorszam\toszt\n')
        for k in sorted(kulcsok):
            f.write('\t'.join((k,) + kulcsok[k]) + '\n')
    if kizar_elore:
        kiz = os.path.join(os.path.dirname(ki), 'l11_kizart_elore.tsv')
        with open(kiz, 'w', encoding='utf-8', newline='\n') as f:
            f.write('# KI16.2 (opcionalis, --kizar-elore): az L11-bol gepileg kizart kulcsok: a hivatkozott TAHOT-versben a '
                    'szavak a lap sorrendjeben allnak. NEM hasznalt alapbol (mert hibaarany: l. a modulfej). Forras sha: %s.\n'
                    % sha)
            f.write('kulcs\tstrong\tsorszam\toszt\tvers\n')
            for k in sorted(kiesett):
                f.write('\t'.join((k,) + kiesett[k]) + '\n')
    return len(kulcsok), len(kiesett), len(kezi)


# ---------------------------------------------------------------------------------------------------------------------
# CLI

def _lap_szoveg(mappa, lap):
    ut = os.path.join(mappa, 'lexikon', '%s_TUDOMANYOS.md' % lap)
    if not os.path.isfile(ut):
        return None
    with open(ut, encoding='utf-8') as f:
        return f.read()


def vizsgalista(ut):
    """A vizsgalista (ki15_leletek.tsv) sorai: [(ok_id, lap, lelet, [sor, ...], idezet)]."""
    ki = []
    with open(ut, encoding='utf-8') as f:
        fej = None
        for sor in f:
            sor = sor.rstrip('\n')
            if not sor or sor.startswith('#'):
                continue
            if fej is None:
                fej = sor.split('\t')
                continue
            p = sor.split('\t')
            ki.append((p[0], p[1], p[2], [int(x) for x in re.findall(r'\d+', p[3])], p[4] if len(p) > 4 else ''))
    return ki


# A vizsgalista olyan helye, amelyet a kapitany kivett a szamlalobol (a vizsgalista-fajl valtozatlan): (ok, lelet, sor) -> megjegyzes.
PROBA_KIVETEL = {
    ('USZ-ONOMA', 'I26', 1444): '1444: állandó lábjegyzet (:887), nem a D53 három mondata; a kapitány, 2026-12-21',
}


def proba(lista, tal_laponkent):
    """Soronkent MEGTALALT / ALNEGATIV a modul okaira; (eredmenysorok, minden_megtalalt). Egy eredmenysor:
    (ok, lap, lelet, sorok, allapot, megjegyzes); a PROBA_KIVETEL sorait nem kell megtalalni (megjegyzessel jelolve)."""
    ki, mind = [], True
    for ok, lap, lelet, sorok, idez in lista:
        if ok not in OK_IDK:
            continue
        tal = tal_laponkent.get(lap)
        if tal is None:
            ki.append((ok, lap, lelet, sorok, 'HIANYZO_LAP', ''))
            mind = False
            continue
        kell = [x for x in sorok if (ok, lelet, x) not in PROBA_KIVETEL]
        megj = '; '.join(PROBA_KIVETEL[(ok, lelet, x)] for x in sorok if (ok, lelet, x) in PROBA_KIVETEL)
        megvan = all(any(t[0] == ok and t[1] == x for t in tal) for x in kell)
        mind = mind and megvan
        ki.append((ok, lap, lelet, sorok, 'MEGTALÁLT' if megvan else 'ÁLNEGATÍV', megj))
    return ki, mind


def main(argv=None):
    ap = argparse.ArgumentParser(description='KI16.2: a 6 adat-ok lapszoveg-szamlaloja')
    ap.add_argument('--elonezet', help='a mappa, amelyben lexikon/<ID>_TUDOMANYOS.md van')
    ap.add_argument('--lap', nargs='*', help='csak ezek a lapok (alap: mind a 4)')
    ap.add_argument('--tsv', help='a talalatok TSV-je: lap, sor, ok_id, idezet')
    ap.add_argument('--proba-ki15', help='a vizsgalista (ki15_leletek.tsv): MEGTALALT / ALNEGATIV')
    ap.add_argument('--ok', help='csak ennek az oknak a sorai és összege (az utolsó kiírt egész az ok összege a vizsgált lapokon); ismeretlen azonosítóra hibával (2) áll meg; a --proba-ki15-tel együtt tiltott (2)')
    ap.add_argument('--epit-l11', action='store_true', help='az L11 kulcslista ujraepitese az adat/bdb_forras_javitas.tsv-bol')
    ap.add_argument('--kizar-elore', action='store_true',
                    help='az --epit-l11-hez: a gepi „elore allo” kizaras (alapbol KI; mert hibaarany a modulfejben)')
    a = ap.parse_args(argv)
    if a.ok is not None and a.proba_ki15:
        ap.error('az --ok és a --proba-ki15 együtt tiltott (a próba nem szűr az okra: a visszatérési kód minden okból számolódik)')
    if a.ok is not None and a.ok not in OK_IDK:
        print('HIBA: ismeretlen ok: %s (a modul okai: %s)' % (a.ok, ', '.join(OK_IDK)), file=sys.stderr)
        return 2
    if a.epit_l11:
        n, kiesett, kezi = epit_l11(kizar_elore=a.kizar_elore)
        print('L11 kulcsok: %d (gepi elore-kizaras: %d%s; kezi kizaras: %d) -> %s'
              % (n, kiesett, '' if a.kizar_elore else ' (alapbol ki)', kezi, os.path.relpath(L11_LISTA, REPO)))
        return 0
    if not a.elonezet:
        ap.error('--elonezet kell')
    lapok = a.lap or list(LAPOK)
    szamok, osszes, tal_lap = {}, {}, {}
    for lap in lapok:
        sz = _lap_szoveg(a.elonezet, lap)
        if sz is None:
            print('# hianyzik a lap: %s' % lap, file=sys.stderr)
            continue
        tal_lap[lap] = talalatok(lap, sz)
    for ok in ((a.ok,) if a.ok else OK_IDK):
        for lap, tal in tal_lap.items():
            print('%s\t%s\t%d' % (ok, lap, sum(1 for t in tal if t[0] == ok)))
    if a.ok:
        print('OSSZES\t%s\t%d' % (a.ok, sum(1 for tal in tal_lap.values() for t in tal if t[0] == a.ok)))
    else:
        for lap, tal in tal_lap.items():
            print('OSSZES\t%s\t%d' % (lap, len(tal)))
        print('OSSZES\t*\t%d' % sum(len(t) for t in tal_lap.values()))
    if a.tsv:
        with open(a.tsv, 'w', encoding='utf-8', newline='\n') as f:
            f.write('lap\tsor\tok_id\tidezet\n')
            for lap, tal in tal_lap.items():
                for ok, n, idez in tal:
                    f.write('\t'.join((lap, str(n), ok, idez.replace('\t', ' '))) + '\n')
    rc = 0
    if a.proba_ki15:
        ered, mind = proba(vizsgalista(a.proba_ki15), tal_lap)
        for ok, lap, lelet, sorok, all_, megj in ered:
            print('%s\t%s\t%s\t%s\t%s%s' % (ok, lap, lelet, ','.join(map(str, sorok)), all_,
                                              ('\t' + megj) if megj else ''))
        print('PROBA\t%d sor\t%s' % (len(ered), 'MIND MEGTALÁLT' if mind else 'VAN ÁLNEGATÍV'))
        rc = 0 if mind else 1
    friss, uzenet = lista_friss()
    if not friss:
        print('FIGYELMEZTETES: %s' % uzenet, file=sys.stderr)
        rc = rc or 3
    return rc


if __name__ == '__main__':
    sys.exit(main())
