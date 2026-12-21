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
  szerkezetben | 21 | ...”, 147. es 392. sor): a cimke a tobbi 20 versre igaz marad, a 41:52 kikerulese utan is. A reszletes
  F212-es ok (elutasitasi_okok.tsv:67, jeloltek 927/929 „a fold gyaszol ... nem nevez meg bunt”) a vizsgalistaban (H6) nincs,
  es az adatbol nem donthető el, melyik igehelyen hamis -> nincs szamolva (jelentes: nyitott).

THAYER-OCR (konkordancia/Thayer_teljes.tsv:2627 -> adat/forditasok.tsv:8053)
  Hiba alakja: a G2671 (κατάρα) Thayer-szocikk OCR-hibas angol szovege („near by God”; „opposed to εὐλογία to being cursed”,
  az eredetiben „near to a curse”, „opposed to εὐλογία; to be cursed”) hibas magyar forditast ad a lapon (1095. sor).
  Minta oka: az OCR-hiba a forditasba beolvadt, mondatreszletekke vaslt: a ket hibas magyar fordulat es a nyers OCR-token
  (`Verfiuchung`, fl -> fi) szo szerint rogzitve.
  Kizart alpozitiv: a hibas fordulatok csak a szocikk ezen mondataiban allnak, mashol nem ertelmesek.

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
  Minta oka: a lapon a hiba alakja csak az adat hibas ertekebol ismerheto, ezert a hibas ALAKOK rogzitett listaja (a
  TAHOT-tanu kereses eredmenye: a BDB-szoveg osszes heber szavara, ahol a szo a TAHOT-ban nincs meg, de egy ו/ז/י/א
  csere utan megvan, es a 4 lapon manualis atolvasassal valodinak talalt: a tobbi talalat -- נַפְשִׁי, חֲמָסִי, חַיָּתִי,
  שְׁמוֺתָם ... -- valid szo, kizarva). A teljes TAHOT-szures a BDB egesz szovegen 4396 jeloltet adna (zaj), ezert nem
  altalanosito szuro, hanem megerositett lista.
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
  sor); (3) `nincs a fordulat szavat erinto valtozat` (s9.usz.valt.nincs.szopar) es az ugyanabban a szakaszban allo
  `csak a fordulat szavait erinto elteresek szerepelnek` (1442., 1444. sor).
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

_KINDOK_HAMIS_SOROK = ('1Kir 14:15-16', '2Kir 17:22-23')
_KINDOK_FORDULAT = _nfc('a „föld színéről” fordulat itt a szövetségi rendben áll')
_KINDOK_I6_SOR = '1Móz 41:52'
_KINDOK_I6_MONDAT = _nfc('egy versben áll, de nem egy szerkezetben')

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
))
_L12_RE = re.compile('(?<![\u0590-\u05ff])(?:' + '|'.join(re.escape(a) for a in _L12_ALAKOK) + ')(?![\u0590-\u05ff])')

_VERSHIV = (
    re.compile(re.escape('5Móz 4:28 (+ a cselekedet igéje)')),
    re.compile(re.escape(_nfc('שִׁמְךָ')) + '[\u200e\u200f\\s]*' + re.escape('1Móz 32:8 (héber számozás: 32:9)')),
)

_USZ_NEV = re.compile(re.escape(_nfc('שֵׁם (sém)')) + r' a motívum [^;]{1,60}?ószövetségi versében áll; '
                      r'a szónak a motívumban nincs újszövetségi párja, ezért egyezés nem várható')
_USZ_MONDATOK = ('nincs a fordulat szavát érintő változat', 'csak a fordulat szavait érintő eltérések szerepelnek')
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
            if ref in _KINDOK_HAMIS_SOROK and _KINDOK_FORDULAT in plain:
                ki.append(('K-INDOK', n, _kivag(plain, plain.index(_KINDOK_FORDULAT), plain.index(_KINDOK_FORDULAT) + 80)))
            elif ref == _KINDOK_I6_SOR and _KINDOK_I6_MONDAT in plain:
                a = plain.index(_KINDOK_I6_MONDAT)
                ki.append(('K-INDOK', n, _kivag(plain, max(0, a - 60), a + len(_KINDOK_I6_MONDAT))))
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

def epit_l11(forras=FORRAS_JAVITAS, ki=L11_LISTA):
    sorok = []
    with open(forras, encoding='utf-8') as f:
        for s in f:
            s = s.rstrip('\n')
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
    kulcsok = {}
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
        kulcsok.setdefault(k, (r[ix['strong']], r[ix['sorszam']], oszt))
    sha = hashlib.sha256(open(forras, 'rb').read()).hexdigest()[:12]
    os.makedirs(os.path.dirname(ki), exist_ok=True)
    with open(ki, 'w', encoding='utf-8', newline='\n') as f:
        f.write('# KI16.2: az L11-SORREND rogzitett kulcslistaja (a generalo: eszkozok/ki16_szamlalo/adat.py --epit-l11). '
                'Forras: adat/bdb_forras_javitas.tsv@%s, `heber_sorrend` / `jelolt_marad` sorok, a heber Biblia nem dont '
                '(egyik/mindket alak); >= 2 szo; kizarva: irasjel/sziglum-futamok, egybetus rovidites, a javitva sorok '
                'javitott es a valodi_sorrend sorok forras alakja. Kulcs = csontvaz (magan- es kozjel, maqaf, rafe nelkul, '
                'D -> R osszevonva). Kezzel nem szerkesztendo.\n' % sha)
        f.write('kulcs\tstrong\tsorszam\toszt\n')
        for k in sorted(kulcsok):
            f.write('\t'.join((k,) + kulcsok[k]) + '\n')
    return len(kulcsok)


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


def proba(lista, tal_laponkent):
    """Soronkent MEGTALALT / ALNEGATIV a modul okaira; (eredmenysorok, minden_megtalalt)."""
    ki, mind = [], True
    for ok, lap, lelet, sorok, idez in lista:
        if ok not in OK_IDK:
            continue
        tal = tal_laponkent.get(lap)
        if tal is None:
            ki.append((ok, lap, lelet, sorok, 'HIANYZO_LAP'))
            mind = False
            continue
        megvan = all(any(t[0] == ok and t[1] == s for t in tal) for s in sorok)
        mind = mind and megvan
        ki.append((ok, lap, lelet, sorok, 'MEGTALÁLT' if megvan else 'ÁLNEGATÍV'))
    return ki, mind


def main(argv=None):
    ap = argparse.ArgumentParser(description='KI16.2: a 6 adat-ok lapszoveg-szamlaloja')
    ap.add_argument('--elonezet', help='a mappa, amelyben lexikon/<ID>_TUDOMANYOS.md van')
    ap.add_argument('--lap', nargs='*', help='csak ezek a lapok (alap: mind a 4)')
    ap.add_argument('--tsv', help='a talalatok TSV-je: lap, sor, ok_id, idezet')
    ap.add_argument('--proba-ki15', help='a vizsgalista (ki15_leletek.tsv): MEGTALALT / ALNEGATIV')
    ap.add_argument('--epit-l11', action='store_true', help='az L11 kulcslista ujraepitese az adat/bdb_forras_javitas.tsv-bol')
    a = ap.parse_args(argv)
    if a.epit_l11:
        print('L11 kulcsok: %d -> %s' % (epit_l11(), os.path.relpath(L11_LISTA, REPO)))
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
    for ok in OK_IDK:
        for lap, tal in tal_lap.items():
            print('%s\t%s\t%d' % (ok, lap, sum(1 for t in tal if t[0] == ok)))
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
        for ok, lap, lelet, sorok, all_ in ered:
            print('%s\t%s\t%s\t%s\t%s' % (ok, lap, lelet, ','.join(map(str, sorok)), all_))
        print('PROBA\t%d sor\t%s' % (len(ered), 'MIND MEGTALÁLT' if mind else 'VAN ÁLNEGATÍV'))
        rc = 0 if mind else 1
    return rc


if __name__ == '__main__':
    sys.exit(main())
