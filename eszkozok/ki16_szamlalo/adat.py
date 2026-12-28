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
  (6) KI22.8, levalasztas a javitotablakrol: a kulcslista ROGZITETT PILLANATKEP, a meres bemenete. Sem a `talalatok`,
  sem a CLI nem olvassa a javitotablat, es nem veti ossze a listaval: adatvaltozas a mert szamot es a tesztet nem
  erinti. A fejlec forras-sha-ja csak proveniencia. A listat adatlanc NEM irja (mero-fajl: az E56 F6 nem engedi egy
  PR-ban a lapbemenettel); ujraepiteni mero-feladat (KI26.3): `--epit-l11`, atnevezett tablanal `--forras <ut>`.
  Kizart alpozitiv: (1) az `irasjel vagy sziglum a futamban` sorok (felsorolasok, pl. `שְׁמָא שֵׁם,`: a sorrend
  jelentestelen); (2) az egy szavas / egybetus rovidites-sorok (`׳א`, `׳י`); (3) minden kulcs, amely egy `javitva` sor
  javitott alakja vagy egy `valodi_sorrend` sor forras_alakja (ott a „megforditott” alak a helyes sorrend); (4) a
  szohatar-szabaly (`ישמח לב` nem talalat a `שמח לב` kulcsra).

L12-BETUCSERE (konkordancia/BDB_teljes_unabridged.tsv:6660,6966,7501)
  Hiba alakja: betucserés heber alak a BDB-szovegben, a lapra valtozatlanul atkerul: `אושׁ` (אִישׁ helyett, י -> ו),
  `וְקָרָזת` (וְקָרָאת helyett, א -> ז), `אַוְּכִּיר` (אַזְכִּיר helyett, ז -> ו), `קְלרא` (arami קְרָא, extra ל), `וִיפֵהַ` (Zsolt
  27:12, וִיפֵחַ helyett, ה -> ח), `בְּאֵשׁ` (Zsolt 118:12, כְּאֵשׁ helyett, ב -> כ), `מאת־שְׁמִי` (2Moz 20:24, אֶת־שְׁמִי helyett,
  betoldott מ) es tovabbi alakok (`מפגי`, `אֲוַמֵּר`, `וֶה` stb.).
  Minta (KI16.7-M: versszintu, nem alaklista): a lapon a heber futam MELLETT allo vershivatkozas TAHOT-versen kell ellenorizni
  (`_vers_talalatok`): egy szo (a futam szavai: a rovidites-jeles, a szogletes zarojeles es az egyetlen betus token nem szo)
  talalat, ha (1) a hivatkozott TAHOT-versben nincs meg (morfema-hatarra igazitva, 1-4 egymas utani morfema osszeolvasztva),
  (2) egyetlen betucserevel (`_L12_CSERE`: ה/ח, ב/כ, ו/ז, י/ו, א/ז, ג/נ, ז/ן, צ/ע, נ/ב) vagy egy betoldott מ elhagyasaval
  megvan a versben, ES (3) a futam egy MASIK szava (>= 2 betu) a versben pontosan megvan (horgony: igy a hivatkozas a futamra
  vonatkozik). A lapon kozismert, onmagaban letezo szo (`בְּאֵשׁ`) is talalat, ha a versben nincs meg es a csereje igen.
  Rogzitett alak csak ott marad, ahol versszintu ellenorzes nem lehetseges (`_L12_VERS_NELKUL`: arami / a lapon hivatkozas
  nelkuli fejlec-kivonatban allo alak); a lista nem bovul.
  Kizart alpozitiv: a TAHOT-ban nem tamasztott, de jo alakok (arami, kesei heber, tulajdonnev: nincs hivatkozas vagy nincs horgony);
  a javitott alak maga; az a szo, amely a versben megvan.
  Hatokor: `lap` (lapszoveget nez; a teljes forrason nem futtathato kozvetlenul: a lap sorai a forras kivonatai).

KI16.7-M, Opus 4-8. (2026-12-22): (4) a szoszintu `javitva` csere utani L11-kulcs orokli a forras-kulcs tanu-versét, es a
`valodi_sorrend` kulcs nem talalat ott sem, ahol a hivatkozott vers a lap sorrendjét igazolja; (5) a heber (MT) versszám a
`Karoli_versmegfeleltetes.tsv` `igehely_mt` oszlopan at a Karoli-vershez is vethető (Jób 41); (6) a tartomany (`65:11-15`) es a
lista (`65:11, 15`) minden verse szamit, a normalizaloban nem szereplő konyv (Sir, Bolcs, 1Makk) versszama nem orokli az elozo
konyvet; (7) a qere perpetuum (הִוא = היא) es a rogzitett lista kettos szamolasa; (8) L11: a futam utani hivatkozas-LANC
minden tagja vizsgalt (a tovabbiak csak a megforditott sorrend eseten talalat).

BDB-VERSHIV (BDB_teljes_unabridged.tsv:7327 Deut 4:28 -> 4:25; :7501 Gen 32:9 -> 32:29; Ezs 65:15, a lapon `vö. 65:11`)
  Hiba alakja: hibas vershivatkozas a BDB-szovegben; a lapon `5Móz 4:28 (+ a cselekedet igéje)`, `שִׁמְךָ 1Móz 32:8 (héber számozás:
  32:9)` es `vö. 65:11 (שֵׁם אַחֵר (sém achér))` (az Ezs 65:15 helyett).
  Minta (KI16.7-M: versszintu): a heber futam (a hivatkozas ELOTT, vagy a hivatkozas UTAN zarojelben) es a mellette allo
  hivatkozas osszevetese a TAHOT-verssel (`_vers_talalatok`): talalat, ha (1) a futam egyetlen szava sincs meg a hivatkozott versben
  (sem pontosan, sem azonos 3 betus elotaggal), (2) a futam MINDEN szava megvan EGY MASIK, a hivatkozottol >= 3 versre levo versben
  ugyanabban a fejezetben (a +1/+2 elteres a szamozasi rend: nem hiba), legfeljebb 3 ilyen vers van, es (3) a futam ritka
  (az egesz TAHOT-ban legfeljebb `_RITKA_VERS` versben all: a gyakori szo egy versszamnal nem bizonyit).
  Maradek rogzitett mondat: `5Móz 4:28 (+ a cselekedet igéje)` -- nincs mellette heber futam (a BDB „+ ige” megjegyzese), a TAHOT-tal
  nem vethető ossze; ugyanaz marad, mint volt.
  Nem talalat a helyesbitett hivatkozas (DT-F241dmm 5., DT-F241dmq B): kozvetlenul utana `[helyesen c:v…]` all, es a megadott
  versben a futam minden szava megvan (`1Móz 32:8 (héber számozás: 32:9) [helyesen 32:28; …]`).
  Kizart alpozitiv: 5Moz 4:28 mas kozegben; 1Moz 32:8 / 32:9 mas kozegben (Jakab imaja); olyan hivatkozas, amelynek versszama
  a TAHOT-ban nincs; szamozasi elteres (+1/+2).
  Hatokor: `lap` (a teljes forrason nem futtathato: a forras vershivatkozasai nem a lap futam+hivatkozas alakjaban allnak).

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
  Szabaly (KI22.17, adatbol; `formula_motivumok_szamol`): a lap motivuma formula-motivum, ha azonossag_tipusa formulaikus, van
  tobbtagu OSZ-strong-kombinacioja es van UJSZ-i sora (az UJSZ-i sorok strong-szamaitol fuggetlenul). A formula-sorok szama:
  a leggyakoribb tobbtagu kombinaciot hordozo OSZ-sorok. Formula-motivum lapjan lelet: (1) a `... a motívum N ószövetségi
  versében áll; a szónak a motívumban nincs újszövetségi párja` mondat barmely szora, ha N*2 > formula-sorok; (2) a
  `- **szó** (n) — …` sor, ha n*2 > formula-sorok, a Karoli-szavak blokk mas soraban van UJSZ-i igehely, ebben nincs; (3) a
  `nincs a fordulat szavát érintő változat` mondat (kuszob nelkul).
  Nem talalat a `- **név** (n)` sor, amig a lap `Áttekintés: a motívum szavai` tablajaban van gorog szo, de az ὄνομα nincs
  koztuk (DT-F241dmm 6., DT-F241dmq B): a blokk csak a vizsgalt szavak Karoli-megfeleloit szamolja, a szam igaz.
  Kizart alpozitiv: a nem formula-motivum lapja (pl. a HAMART-lap igaz mondatai); a ritkabb szo (N*2 <= formula-sorok);
  `nincs az itt vizsgalt szot erinto valtozat` (a szukitett mondat); `**szó**` sor UJSZ-i igehellyel.

Hasznalat: python eszkozok/ki16_szamlalo/adat.py --elonezet <mappa> [--lap HAMART-001 ...] [--tsv <ki>]
           [--proba-ki15 <ki15_leletek.tsv>] | --epit-l11 [--forras <tsv>] (a kulcslista ujraepitese)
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
    """A rogzitett kulcslista (modulszinten, egyszer): {az elso 3 karakter: [(kulcs, oszt, kivetel_versek), ...]}.
    `oszt`: egyik_alak_sem / mindket_alak (a vers nem dont) / valodi_sorrend (a kulcs egy vershez kotott kivetellel) /
    irasjel (irasjeles vagy sziglumos futam: csak a hivatkozott versben megforditva allo szavak talalat)."""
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
            p = sor.split('\t')
            oszt = p[3] if len(p) > 3 else ''
            kiv = frozenset(x for x in (p[4].split(';') if len(p) > 4 else []) if x)
            idx.setdefault(p[0][:3], []).append((p[0], oszt, kiv))
    for lista in idx.values():
        lista.sort(key=lambda x: len(x[0]), reverse=True)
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

# L12: versszinten NEM ellenorizheto alakok (KI16.7-M): arami (nincs TAHOT-vers) vagy a lapon hivatkozas nelkuli fejlec-kivonatban
# allo alak. A lista nem bovul; minden mas L12-hely a `_vers_talalatok` versszintu ellenorzesebol jon.
_L12_VERS_NELKUL = tuple(_nfc(x) for x in (
    'קְלרא',        # arami, a TAHOT-ban nincs (ISTENTISZT 709)
    'וְקָרָזת',       # fejlec-kivonat, a hivatkozas levagva (ISTENTISZT 714)
    'בְּאָוְבֵי',     # fejlec-kivonat (753)
    'הִןכִּיר',       # hivatkozas nelkuli felsorolas (831)
    'עְבָאוֺת',      # a futam egyetlen teljes szava: nincs horgony (831)
    'עָשָׂח',        # egy szavas futam: nincs horgony (HAMART 1709)
))
_L12_RE = re.compile('(?<![\u0590-\u05ff])(?:' + '|'.join(re.escape(a) for a in _L12_VERS_NELKUL) + ')(?![\u0590-\u05ff])')

# BDB-VERSHIV: a kotott mondat (nincs mellette heber futam: a TAHOT nem vethető ossze vele)
_VERSHIV = (
    re.compile(re.escape('5Móz 4:28 (+ a cselekedet igéje)')),
)

_USZ_NEV = re.compile(r'(?:[\u0590-\u05ff\u0370-\u03ff\u1f00-\u1fff]+ \([^()]*\) )?a motívum (?:[^;]{0,60}?[^\d\s;] )?'
                      r'(\d[\d \u00a0\u202f]*?) ószövetségi versében áll; '
                      r'a szónak a motívumban nincs újszövetségi párja[,.]')
_USZ_MONDATOK = ('nincs a fordulat szavát érintő változat',)
_USZ_NEV_SOR = re.compile(r'^- \*\*[^*]+\*\* \((\d[\d \u00a0\u202f]*)\) — ')
# {a Karoli-szo: a gorog parja}: a sora nem talalat, amig a gorog szo nincs a lap vizsgalt szavai kozott
_USZ_PAR = {'név': 'ὄνομα'}
_USZ_SZAVAK_CIM = '### Áttekintés: a motívum szavai'
_USZ_VIZSGALT = re.compile(r'^\| ([\u0370-\u03ff\u1f00-\u1fff]+)(?= \()')
MOTIVUMOK_UT = os.path.join(REPO, 'adat', 'motivumok.tsv')
ELOFORDULAS_UT = os.path.join(REPO, 'adat', 'elofordulasok.tsv')
_FORMULA = None
_UJSZ_KONYV = re.compile(r'(?<![\w])(?:Mt|Mk|Luk|Ján|ApCsel|Róm|[12]Kor|Gal|Ef|Fil|Kol|[12]Thessz|[12]Tim|Tit|Filem|Zsid|Jak|'
                         r'[12]Pét|[123]Ján|Júd|Jel) \d+:\d+')
_SOR_CELLA = re.compile(r'^\| ([^|]+?) \|')


def _kivag(plain, a, b):
    s = plain[a:b].replace('\t', ' ').strip()
    return s if len(s) <= 160 else s[:157] + '...'


_L11_KOZ = re.compile('^[\\s\u200e\u200f,;:.)\\]]*$')


_L11_LANC = re.compile('^(?:[\\s\u200e\u200f,;.]|\\([^()\u0590-\u05ff]*\\)|vö\\.|és|l\\.)*$')


def _kovetkezo_refek(plain, poz, tavol=False):
    """A `poz` utan allo vershivatkozas-LANC: csoportonkent a versek listaja ([] ha nincs). Az elso hivatkozas elott alapbol
    csak szokoz/LRM/irasjel lehet (kozvetlenul mellette all); `tavol`: barmilyen nem heber szoveg (pl. magyar forditas)
    lehet koztuk, de heber betu nem. A tovabbi hivatkozasok irasjellel / zarojeles megjegyzessel fuzodnek."""
    ki, vege = [], None
    for s, e, _v, versek in _refek(plain):
        if vege is None:
            if s < poz:
                continue
            koz = plain[poz:s]
            if not (not _HEB.search(koz) if tavol else _L11_KOZ.match(koz)):
                break
        elif not _L11_LANC.match(plain[vege:s]):
            break
        ki.append(versek)
        vege = e
    return ki


def _megforditva(szavak, v):
    """A `v` versben a `szavak` megforditva allnak, a lap sorrendjeben nem."""
    return _halmaz(v) is not None and _lanc(szavak[::-1], v) and not _lanc(szavak, v)


def _l11_hibas_hivatkozas(plain, poz, oszt, kulcs, kiv):
    """Vershez kotott / irasjeles kulcs: hiba-e a futam a mellette allo hivatkozas-lanc valamelyik verseben?"""
    lanc = _kovetkezo_refek(plain, poz)
    if kiv and not lanc:
        lanc = _kovetkezo_refek(plain, poz, tavol=True)
    if not lanc:
        return False        # hivatkozas nelkul nem eldontheto
    szavak = _kulcs_szavai(kulcs)
    if oszt == 'irasjel':
        return len(szavak) >= 2 and any(_megforditva(szavak, v) for g in lanc for v in _jeloltversek(g))
    elso = _jeloltversek(lanc[0])
    if not any(v in kiv or (len(szavak) >= 2 and _lanc(szavak, v)) for v in elso):
        return True         # az elso hivatkozott vers nem tanu es a lap sorrendjet sem igazolja
    return len(szavak) >= 2 and any(_megforditva(szavak, v) for g in lanc[1:] for v in _jeloltversek(g) if v not in kiv)


def _kulcs_szavai(kulcs):
    """A kulcs teljes szavai (a rovidites-jeles / 1 betus token nem szo), a lap sorrendjeben, a vers-csontvaz alakjaban."""
    return [w for w in (_heb(t) for t in kulcs.split() if '\u05f3' not in t and "'" not in t) if len(w) >= 2]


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
        for k, oszt, kiv in jel:
            if not s.startswith(k, p):
                continue
            e = p + len(k)
            if _betu(k[-1]) and e < len(s) and _betu(s[e]):
                continue
            if (kiv or oszt == 'irasjel') and not _l11_hibas_hivatkozas(plain, idx[e - 1] + 1, oszt, k, kiv):
                continue    # a tanu-versben igazolt sorrend (vershez kotott kizaras), vagy versszinten nem eldontheto
            tal.append((p, e))
    tal.sort(key=lambda x: (x[0], -(x[1] - x[0])))
    ki, vege = [], -1
    for p, e in tal:          # a hosszabb futam reszeként talalt rovidebb kulcs nem kulon talalat
        if e <= vege:
            continue
        ki.append((p, e))
        vege = max(vege, e)
    return [_kivag(plain, idx[p], idx[e - 1] + 1) for p, e in ki]


# ---------------------------------------------------------------------------------------------------------------------
# Versszintu TAHOT-ellenorzes (KI16.7-M): a lapon a heber futam MELLETT allo vershivatkozast a TAHOT-versen veti ossze.
# A TAHOT-ot egyszer, lustan tolti be (az elso hasznalatkor; `konkordancia/TAHOT_kivonat.tsv`, a repo gyokerehez viszonyitva).

TAHOT_UT = os.path.join(REPO, 'konkordancia', 'TAHOT_kivonat.tsv')
KONYV_TABLA = os.path.join(REPO, 'konkordancia', 'Konyv_normalizalo_tabla.tsv')
VERSMEGF = os.path.join(REPO, 'konkordancia', 'Karoli_versmegfeleltetes.tsv')     # MT-versszam -> Karoli-vers
_VEGSO = str.maketrans('\u05da\u05dd\u05df\u05e3\u05e5', '\u05db\u05de\u05e0\u05e4\u05e6')
_L12_CSERE = (('\u05d4', '\u05d7'), ('\u05d1', '\u05db'), ('\u05d5', '\u05d6'), ('\u05d9', '\u05d5'), ('\u05d0', '\u05d6'),
              ('\u05d2', '\u05e0'), ('\u05d6', '\u05df'), ('\u05e6', '\u05e2'), ('\u05e0', '\u05d1'))    # a betucsere-parok (szimmetrikus)
_RITKA_VERS = 250       # BDB-VERSHIV: a futam az egesz TAHOT-ban legfeljebb ennyi versben all
_ELTERES_SZAMOZAS = 2   # BDB-VERSHIV: a +-2 vers elteres a szamozasi rend (zsoltarcimek, Eng./Heb.), nem hiba
_ELOTAG = 3             # BDB-VERSHIV: a „kozeli” szo kozos elotagja (betu)

_SUB = {}
for _a, _b in _L12_CSERE:
    _SUB.setdefault(_a, set()).add(_b)
    _SUB.setdefault(_b, set()).add(_a)

_TAHOT_VERSEK = None
_QERE = {}          # {igehely: [(morfema-index, qere-alak), ...]} a qere perpetuum (הִוא = היא)
_MT_KAROLI = None
_QERE_HIVA = re.compile('^\u05d4\u05b4[\u0591-\u05af\u05bd]*\u05d5\u05d0$')
_HALMAZ = {}
_KONYV_RE = None


def _heb(t):
    """Heber szo csontvaza az osszevetesre: csak betuk (pontok nelkul), a vegalak a szokasos alakra, ד -> ר (mint a kulcs)."""
    return _norm_betuk(t).translate(_VEGSO)


def _tahot_versek():
    """{igehely: [morfema-csontvaz, ...]} a TAHOT-bol (lustan, egyszer)."""
    global _TAHOT_VERSEK
    if _TAHOT_VERSEK is None:
        if not os.path.isfile(TAHOT_UT):
            raise FileNotFoundError('hianyzik a TAHOT: %s' % TAHOT_UT)
        d = {}
        with open(TAHOT_UT, encoding='utf-8') as f:
            next(f)
            for sor in f:
                p = sor.rstrip('\n').split('\t')
                if len(p) > 2:
                    x = _heb(p[2])
                    if x:
                        d.setdefault(p[0], []).append(x)
                        if _QERE_HIVA.match(unicodedata.normalize('NFD', p[2])):
                            _QERE.setdefault(p[0], []).append((len(d[p[0]]) - 1, _heb('\u05d4\u05d9\u05d0')))
        _TAHOT_VERSEK = d
    return _TAHOT_VERSEK


def _halmaz(vers, n=4):
    """A vers szavai: 1..n egymas utani morfema osszeolvasztva (a morfema-hatarra igazitott szo); None, ha a vers nincs a TAHOT-ban."""
    if vers in _HALMAZ:
        return _HALMAZ[vers]
    mor = _tahot_versek().get(vers)
    ki = None
    if mor:
        ki = set()
        sorozatok = [mor]
        if vers in _QERE:
            q = list(mor)
            for i, alak in _QERE[vers]:
                q[i] = alak
            sorozatok.append(q)
        for m in sorozatok:
            for i in range(len(m)):
                a = ''
                for j in range(i, min(i + n, len(m))):
                    a += m[j]
                    ki.add(a)
    _HALMAZ[vers] = ki
    return ki


def _mt_karoli():
    """{MT-igehely: [Karoli-igehely, ...]} a versmegfeleltetes `igehely_mt` oszlopabol, ahol a ket szam eltér (lustan)."""
    global _MT_KAROLI
    if _MT_KAROLI is None:
        d, fej = {}, None
        with open(VERSMEGF, encoding='utf-8') as f:
            for sor in f:
                sor = sor.rstrip('\n')
                if not sor or sor.startswith('#'):
                    continue
                p = sor.split('\t')
                if fej is None:
                    fej = p
                    continue
                if len(p) < 3 or not p[2] or ' ' not in p[0]:
                    continue
                konyv, cv = p[0].rsplit(' ', 1)
                if p[2] != cv and ':' in p[2]:
                    d.setdefault('%s %s' % (konyv, p[2]), []).append(p[0])
        _MT_KAROLI = d
    return _MT_KAROLI


def _jeloltversek(versek):
    """A hivatkozas(ok) vizsgalando versei: maga a szam (Karoli), es a heber (MT) szamozas szerinti Karoli-vers is."""
    ki = []
    for v in versek:
        for x in [v] + _mt_karoli().get(v, []):
            if x not in ki:
                ki.append(x)
    return ki


def _lanc(szavak, vers, n=4):
    """Megvan-e a vers morfemai kozt a `szavak` SORRENDBEN, atfedes nelkul (mohon: a legkorabban vegzodo elofordulas)?"""
    mor = _tahot_versek().get(vers)
    if not mor:
        return False
    poz = 0
    for sz in szavak:
        talalt = None
        for i in range(poz, len(mor)):
            a = ''
            for j in range(i, min(i + n, len(mor))):
                a += mor[j]
                if a == sz and (talalt is None or j + 1 < talalt):
                    talalt = j + 1
                    break
                if len(a) >= len(sz):
                    break
            if talalt is not None:
                break
        if talalt is None:
            return False
        poz = talalt
    return True


def _konyv_re():
    global _KONYV_RE
    if _KONYV_RE is None:
        nevek = []
        with open(KONYV_TABLA, encoding='utf-8') as f:
            next(f)
            for sor in f:
                p = sor.rstrip('\n').split('\t')
                if len(p) > 1 and p[1].strip():
                    nevek.append(_nfc(p[1].strip()))
        nevek = sorted(set(nevek), key=len, reverse=True)
        _KONYV_RE = re.compile(r'(?<![\w:])(?:(?P<k>' + '|'.join(re.escape(x) for x in nevek) +
                               r')\s+)?(?P<c>\d{1,3}):(?P<v>\d{1,3})(?!\d)')
    return _KONYV_RE


_ISMERETLEN_KONYV = re.compile('(?<![\\w:])[1-5]?[A-ZÁÉÍÓÖŐÚÜŰ][a-záéíóöőúüű]+\\.?\\s*$')
_TOVABBI = re.compile('\\s*[-\u2013]\\s*(?P<a>\\d{1,3})(?![\\d:])|\\s*,\\s*(?P<b>\\d{1,3})(?![\\w:])')


def _refek(plain):
    """A sor vershivatkozasai: [(kezdet, veg, 'Konyv c:v', [minden vers])]; a konyv nelkuli `c:v` az elozo megnevezett konyvet
    orokli; a tartomany (`-15`) es a lista (`, 15`) minden verse a csoporthoz tartozik; a normalizaloban nem szereplő,
    nagybetus nev (Sir, Bolcs, 1Makk) utan allo szam nem orokol konyvet."""
    ki, kon = [], None
    for m in _konyv_re().finditer(plain):
        if m.group('k'):
            kon = m.group('k')
        elif _ISMERETLEN_KONYV.search(plain[max(0, m.start() - 20):m.start()]):
            kon = None
        if kon is None:
            continue
        c, v = m.group('c'), int(m.group('v'))
        versek, veg = [v], m.end()
        while True:
            t = _TOVABBI.match(plain, veg)
            if not t:
                break
            if t.group('a'):
                a = int(t.group('a'))
                uj = list(range(versek[-1] + 1, a + 1)) if versek[-1] < a <= versek[-1] + 60 else [a]
            else:
                uj = [int(t.group('b'))]
            versek += uj
            veg = t.end()
        nevek = ['%s %s:%d' % (kon, c, x) for x in versek]
        ki.append((m.start(), veg, nevek[0], nevek))
    return ki


_FUTAM_KAR = re.compile('[\u0591-\u05f4\\[\\]()\'\u05f3 \u200e\u200f]')
_FUTAM_UTAN = re.compile('^[ \u200e\u200f]*(?:,\\s*\\d+(?:-\\d+)?)*[ \u200e\u200f]*\\(\\s*((?:[\u0591-\u05f4]+[ \u200e\u200f]*)+)')


def _futam_elol(plain, poz):
    """A `poz` ELOTT kozvetlenul allo heber futam (kezdet, szoveg) vagy None; csak szokoz es LRM/RLM lehet koztuk."""
    v = poz
    while v > 0 and plain[v - 1] in ' \u200e\u200f':
        v -= 1
    k = v
    while k > 0 and _FUTAM_KAR.match(plain[k - 1]):
        k -= 1
    while k < v and not _HEB.match(plain[k]) and not ('\u0591' <= plain[k] <= '\u05f4'):
        k += 1
    if k >= v:
        return None
    return k, plain[k:v]


def _futam_utan(plain, poz):
    """A `poz` UTAN zarojelben allo heber futam (kezdet, szoveg) vagy None: `<hivatkozas> (<heber> (<atiras>))`."""
    m = _FUTAM_UTAN.match(plain[poz:poz + 400])
    if not m:
        return None
    return poz + m.start(1), m.group(1)


def _futam_tokenei(futam):
    """A futam szo-tokenei: a rovidites-jeles (׳, '), szogletes zarojeles es az 1 betus token nem szo."""
    ki = []
    for tok in re.split('[ \u200e\u200f\u05be]+', futam):
        if '\u05f3' in tok or "'" in tok or '[' in tok or ']' in tok:
            continue
        tok = tok.strip('()')
        if len(_heb(tok)) >= 2:
            ki.append(tok)
    return ki


def _futam_szavai(futam):
    """A futam szavai (csontvaz)."""
    return [_heb(t) for t in _futam_tokenei(futam)]


def _pontozott(t):
    """Heber szo betui es maganhangzo-jelei (NFD): az akcentus, a meteg es a dages elmarad (a vav dagesa marad: súrek),
    a holam haszer a vavon (U+05BA) holamkent all."""
    ki, betu = [], ''
    for c in unicodedata.normalize('NFD', t):
        if _betu(c):
            betu = c
        elif c == '\u05bc':
            if betu != '\u05d5':
                continue
        elif c == '\u05ba':
            c = '\u05b9'
        elif not ('\u05b0' <= c <= '\u05bb' or c in '\u05c1\u05c2\u05c7'):
            continue
        ki.append(c)
    return ''.join(ki)


_TAHOT_PONTOZOTT = None
_KAROLI_MT = None


def _pontozott_halmaz(vers, n=4):
    """Mint `_halmaz`, de a maganhangzo-jelekkel."""
    global _TAHOT_PONTOZOTT
    if _TAHOT_PONTOZOTT is None:
        d = {}
        with open(TAHOT_UT, encoding='utf-8') as f:
            next(f)
            for sor in f:
                p = sor.rstrip('\n').split('\t')
                if len(p) > 2 and _heb(p[2]):
                    d.setdefault(p[0], []).append(_pontozott(p[2]))
        _TAHOT_PONTOZOTT = d
    mor = _TAHOT_PONTOZOTT.get(vers, [])
    return {''.join(mor[i:j]) for i in range(len(mor)) for j in range(i + 1, min(i + n, len(mor)) + 1)}


def _karoli_mt(igehely):
    """A Karoli-igehely MT-szama (`c:v`) a versmegfeleltetesbol; ha a tabla nem ad mast, a Karoli-szam."""
    global _KAROLI_MT
    if _KAROLI_MT is None:
        d = {}
        with open(VERSMEGF, encoding='utf-8') as f:
            for sor in f:
                p = sor.rstrip('\n').split('\t')
                if not sor.startswith('#') and len(p) > 2 and p[2]:
                    d[p[0]] = p[2]
        _KAROLI_MT = d
    return _KAROLI_MT.get(igehely, igehely.rsplit(' ', 1)[1])


def _l12_valtozatok(w):
    """A szo egybetus cserevaltozatai (`_L12_CSERE`) es a betoldott מ elhagyasa."""
    ki = set()
    for i, c in enumerate(w):
        for d in _SUB.get(c, ()):
            ki.add(w[:i] + d + w[i + 1:])
        if c == '\u05de':
            ki.add(w[:i] + w[i + 1:])
    ki.discard(w)
    return ki


_RITKA = {}


def _ritka(szavak):
    """Igaz, ha a szavak EGY versben egyutt legfeljebb `_RITKA_VERS` versben allnak az egesz TAHOT-ban (lustan, futamonkent egyszer)."""
    kulcs = tuple(szavak)
    if kulcs not in _RITKA:
        db = 0
        for v in _tahot_versek():
            h = _halmaz_atmeneti(v)
            if h and all(w in h for w in szavak):
                db += 1
                if db > _RITKA_VERS:
                    break
        _RITKA[kulcs] = db <= _RITKA_VERS
    return _RITKA[kulcs]


def _halmaz_atmeneti(vers, n=4):
    """Mint `_halmaz`, de nem gyorsitotarazza (az egesz TAHOT-ot vegigjaro szamlalashoz)."""
    mor = _tahot_versek()[vers]
    ki, a = set(), ''
    for i in range(len(mor)):
        a = ''
        for j in range(i, min(i + n, len(mor))):
            a += mor[j]
            ki.add(a)
    return ki


def _szomszed_versek(vers):
    """Ugyanannak a fejezetnek a versei: [(versszam, igehely)]."""
    kon, cv = vers.rsplit(' ', 1)
    fej = cv.split(':')[0]
    elo = '%s %s:' % (kon, fej)
    ki = []
    for v in _tahot_versek():
        if v.startswith(elo):
            try:
                ki.append((int(v[len(elo):]), v))
            except ValueError:
                pass
    return ki


# a hivatkozas utani szerkesztoi helyesbites (D94): `[helyesen 32:28; a héber számozásban 32:29]`
_HELYESBITES = re.compile(r'[ \u200e\u200f]*(?:\(héber számozás: \d{1,3}:\d{1,3}\) )?\[helyesen (\d{1,3}:\d{1,3})'
                          r'(?:; a héber számozásban (\d{1,3}:\d{1,3}))?\]')


def _helyesbitve(plain, veg, vers, futam):
    """Igaz, ha a `veg`-ig tarto hivatkozast a lap ott helyben HELYESEN helyesbiti (DT-F241dmy 4.): a kiirt Karoli-versben a
    futam minden szava all (a pontozott szo a maganhangzoival is), es a kiirt heber szam a versmegfeleltetese."""
    m = _HELYESBITES.match(plain, veg)
    if not m:
        return False
    igehely = '%s %s' % (vers.rsplit(' ', 1)[0], m.group(1))
    if m.group(2) and m.group(2) != _karoli_mt(igehely):
        return False
    h = _halmaz(igehely)
    if h is None or not all(w in h for w in _futam_szavai(futam)):
        return False
    pontos = [p for p in map(_pontozott, _futam_tokenei(futam)) if any('\u05b0' <= c <= '\u05c7' for c in p if not _betu(c))]
    return not pontos or set(pontos) <= _pontozott_halmaz(igehely)


def _vers_talalatok(plain):
    """A sor L12-BETUCSERE es BDB-VERSHIV talalatai a heber futam melletti vershivatkozas TAHOT-ellenorzesevel:
    [(ok_id, kezdet, veg, szo)] (a `plain` karakterhelyei; `szo` az L12 hibas szava, a BDB-VERSHIV-nel '')."""
    ki = []
    for s, e, vers, versek in _refek(plain):
        for forma, fut in (('elol', _futam_elol(plain, s)), ('utan', _futam_utan(plain, e))):
            if not fut:
                continue
            k0, szoveg = fut
            ws = _futam_szavai(szoveg)
            if not ws:
                continue
            jeloltek = [(v, _halmaz(v)) for v in _jeloltversek(versek)]
            halmazok = [h for _v, h in jeloltek if h is not None]
            if not halmazok:
                continue
            S = set().union(*halmazok)
            kezd, veg = (k0, e) if forma == 'elol' else (s, k0 + len(szoveg))
            # L12: a szo hianyzik a versbol, egybetus cserevaltozata megvan, es a futam egy masik szava megvan (horgony)
            for w in ws:
                if w in S:
                    continue
                valt = _l12_valtozatok(w)
                if any(valt & h and any(x in h and len(x) >= 2 for x in ws if x != w) for h in halmazok):
                    ki.append(('L12-BETUCSERE', kezd, veg, w))
            # BDB-VERSHIV: a futam szavai a hivatkozott versben sehol, egy tavolabbi versben (>= 3) mind megvannak
            if sum(len(w) for w in ws) < 3:
                continue
            if any(w in S or any(x.startswith(w[:_ELOTAG]) for x in S) for w in ws):
                continue
            kon, cv = vers.rsplit(' ', 1)
            szamok = [int(x.rsplit(':', 1)[1]) for x in versek]
            sajat = {v for v, _h in jeloltek}
            kozel, tavol = False, []
            for n, v in _szomszed_versek(vers):
                if v in sajat:
                    continue
                h = _halmaz(v)
                if not h or not all(w in h for w in ws):
                    continue
                if min(abs(n - x) for x in szamok) <= _ELTERES_SZAMOZAS:
                    kozel = True
                else:
                    tavol.append(v)
            if kozel or not (0 < len(tavol) <= 3) or not _ritka(ws):
                continue
            if _helyesbitve(plain, e, vers, szoveg):
                continue
            ki.append(('BDB-VERSHIV', kezd, veg, ''))
    return ki


def _sorok_oszlopokkal(szoveg, nev, kell):
    s = [x.split('\t') for x in szoveg.lstrip('\ufeff').replace('\r\n', '\n').split('\n') if x and not x.startswith('#')]
    if len(s) < 2 or any(o not in s[0] for o in kell):
        raise ValueError('USZ-ONOMA: a %s tabla nem olvashato (ures, vagy hianyzik oszlop: %s)' % (nev, ', '.join(kell)))
    return [dict(zip(s[0], m)) for m in s[1:]]


def formula_motivumok_szamol(motivumok_szoveg, elofordulas_szoveg):
    """{motivum-id: a formulat hordozo OSZ-sorok szama} a formula-motivumokra; ValueError, ha a tabla hibas."""
    motivumok = _sorok_oszlopokkal(motivumok_szoveg, 'motivumok.tsv', ('id', 'azonossag_tipusa'))
    elof = _sorok_oszlopokkal(elofordulas_szoveg, 'elofordulasok.tsv', ('id', 'igehely', 'strong'))
    ki = {}
    for m in motivumok:
        if m.get('azonossag_tipusa', '').strip() != 'formulaikus':
            continue
        oszov, uszov = {}, False
        for r in elof:
            if r.get('id') != m['id']:
                continue
            if _UJSZ_KONYV.match(r.get('igehely', '').strip()):
                uszov = True
                continue
            tagok = tuple(sorted(x.strip() for x in r.get('strong', '').split('+') if x.strip()))
            if len(tagok) > 1:
                oszov[tagok] = oszov.get(tagok, 0) + 1
        if oszov and uszov:
            ki[m['id']] = max(oszov.values())
    return ki


def _formula_motivumok():
    """A levezetes a REPO tablaibol, lustan, egyszer; hianyzo tabla: ValueError (nem 0 talalat)."""
    global _FORMULA
    if _FORMULA is None:
        szovegek = []
        for ut in (MOTIVUMOK_UT, ELOFORDULAS_UT):
            try:
                with open(ut, encoding='utf-8') as f:
                    szovegek.append(f.read())
            except OSError as e:
                raise ValueError('USZ-ONOMA: nem olvashato: %s (%s)' % (ut, e))
        _FORMULA = formula_motivumok_szamol(*szovegek)
    return _FORMULA


def _db(s):
    return int(re.sub(r'[^0-9]', '', s))


def _vizsgalt_gorog_szavak(sorok):
    """A lap vizsgalt gorog szavai az `Áttekintés: a motívum szavai` tabla elso oszlopabol; ures, ha nem olvashato."""
    ki, bent = set(), False
    for x in sorok:
        if x.startswith('#'):
            bent = x.strip() == _USZ_SZAVAK_CIM
        elif bent:
            m = _USZ_VIZSGALT.match(x)
            if m:
                ki.add(m.group(1))
    return ki


def talalatok(lap_id, szoveg):
    """(ok_id, sor_szam (1-tol), idezet) -- a lap teljes szovegere. Fajlt csak olvas, lustan (TAHOT, motivum-tablak)."""
    sorok = [_TAG.sub('', x) for x in _nfc(szoveg).split('\n')]
    formula = _formula_motivumok().get(lap_id)      # None: nem formula-motivum, nincs USZ-ONOMA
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
        # L12-BETUCSERE (a versszinten nem ellenorizheto alakok) es BDB-VERSHIV (a kotott mondat)
        versszintu = _vers_talalatok(plain)
        for m in _L12_RE.finditer(plain):
            szo = _heb(m.group())
            if any(o == 'L12-BETUCSERE' and w == szo and a <= m.start() and m.end() <= b for o, a, b, w in versszintu):
                continue        # a versszintu ellenorzes mar szamolja
            ki.append(('L12-BETUCSERE', n, _kivag(plain, max(0, m.start() - 20), m.end() + 10)))
        for rx in _VERSHIV:
            for m in rx.finditer(plain):
                ki.append(('BDB-VERSHIV', n, _kivag(plain, m.start(), m.end())))
        # L12-BETUCSERE es BDB-VERSHIV versszinten: a heber futam melletti hivatkozas a TAHOT-versen
        for ok, a, b, _w in versszintu:
            ki.append((ok, n, _kivag(plain, a, b)))
        # USZ-ONOMA
        if formula is None:
            continue
        for m in _USZ_NEV.finditer(plain):
            if _db(m.group(1)) * 2 > formula:
                ki.append(('USZ-ONOMA', n, _kivag(plain, m.start(), m.end())))
        for t in _USZ_MONDATOK:
            a = plain.find(t)
            if a >= 0:
                ki.append(('USZ-ONOMA', n, _kivag(plain, a, a + len(t))))
    vizsgalt = _vizsgalt_gorog_szavak(sorok)
    # USZ-ONOMA 2: a `**nev** (n)` sor, ha a Karoli-szavak blokk mas soraiban van UJSZ-i igehely, a `nev` sorban nincs
    for n, plain in enumerate(sorok, 1):
        ms = _USZ_NEV_SOR.match(plain)
        if formula is None or not ms or _db(ms.group(1)) * 2 <= formula:
            continue
        par = _nfc(_USZ_PAR.get(plain.split('**')[1], ''))
        if par and vizsgalt and par not in vizsgalt:
            continue        # a szo gorog parja nem vizsgalt szo: a szam a vizsgalt szavakra igaz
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


_OSZT_SULY = {'egyik_alak_sem': 0, 'mindket_alak': 0, 'valodi_sorrend': 1, 'irasjel': 2}
_TANU_VERS = re.compile(r'\(TAHOT ([^)]+)\)')


def _javitasok(sorok, ix):
    """A szoszintu `javitva` cserek: {(strong, bdb_id, sorszam): [(forras_csontvaz, javitott_csontvaz), ...]} (pe_mem, res_dalet,
    atiras ...: minden nem-`heber_sorrend`, `javitva` sor, amelynek mindket alakja heber szo). A lapon a javitott alak all."""
    ki = {}
    for r in sorok[1:]:
        if len(r) < len(ix) or r[ix['hiba']] == 'heber_sorrend' or r[ix['allapot']] != 'javitva':
            continue
        fa, ja = _nfc(r[ix['forras_alak']]), _nfc(r[ix['javitott_alak']])
        if not (_HEB.search(fa) and _HEB.search(ja)) or re.search(r'\d', fa + ja):
            continue
        f, j = _csontvaz(fa)[0].strip(), _csontvaz(ja)[0].strip()
        if f and j and f != j and ' ' not in f and ' ' not in j:
            ki.setdefault((r[ix['strong']], r[ix['bdb_id']], r[ix['sorszam']]), []).append((f, j))
    return ki


def _kulcs_javitva(k, csere):
    """A kulcs szavaiban a szoszintu `javitva` cserek alkalmazasa (a lapon mar a javitott alak all)."""
    toks = k.split(' ')
    uj = [dict(csere).get(t, t) for t in toks]
    return ' '.join(uj)


def epit_l11(forras=FORRAS_JAVITAS, ki=L11_LISTA, elore=None, kezi=None, kizar_elore=False):
    """A kulcslista (`ki`) epitese. ALAPBOL csak a kezi, igazolt kizarasok (l11_kizart_kezi.tsv) szamitanak; a gepi
    „elore allo” kizaras (`kizar_elore`, CLI: --kizar-elore) opcionalis, a mert hibaarany miatt alapbol KI: `elore`:
    {kulcs: (vers, 'elore')}, alapbol a hivatkozott-vers proba (hivatkozott_vers_sorrend, ~2 perc); ekkor a kizartak a
    `ki` melletti l11_kizart_elore.tsv-ba kerulnek.
    KI16.7-M: (1) a kulcs a szoszintu `javitva` cserek (pe_mem, res_dalet, atiras) UTAN is bekerul (a lapon a javitott alak all;
    a csere elotti alak is marad); (2) a `valodi_sorrend` sor kulcsa nem kizart, hanem a tanu-verssel (`oszt` = valodi_sorrend,
    `kivetel_vers`): csak ott nem talalat; (3) az irasjeles / sziglumos futam kulcsa `irasjel` osztalyba kerul: csak a
    hivatkozott versben megforditva allo szavai talalat (a talalatkeresesnel)."""
    sorok = []
    with open(forras, encoding='utf-8') as f:
        for s in f:
            s = s.rstrip('\n').rstrip('\r')
            if s.startswith('#') or not s:
                continue
            sorok.append(s.split('\t'))
    fej = sorok[0]
    ix = {n: i for i, n in enumerate(fej)}
    kizart, tanu = set(), {}
    for r in sorok[1:]:
        if len(r) < len(fej) or r[ix['hiba']] != 'heber_sorrend':
            continue
        if r[ix['allapot']] == 'javitva':
            kizart.add(_csontvaz(_nfc(r[ix['javitott_alak']]))[0].strip())
        elif r[ix['allapot']] == 'valodi_sorrend':
            versek = tanu.setdefault(_csontvaz(_nfc(r[ix['forras_alak']]))[0].strip(), set())
            versek.update(_nfc(x.strip()) for x in _TANU_VERS.findall(r[ix['indok']]))
    if not kizar_elore:
        elore = {}
    elif elore is None:
        elore = hivatkozott_vers_sorrend()
    if kezi is None:
        kezi = kezi_kizart()
    javitasok = _javitasok(sorok, ix)
    kulcsok, kiesett = {}, {}

    def felvesz(k, strong, sorszam, oszt, forras_k=None):
        """`forras_k`: a csere elotti kulcs, amelynek a tanu-versei a javitott kulcsra is ervenyesek."""
        if len(_szavak(k)) < 2 or k in kizart or re.search('[A-Za-z0-9\u1d00-\u1dbf]', k):
            return
        if k in kezi:
            return    # kezzel igazolt kizaras (l11_kizart_kezi.tsv)
        if k in elore:
            kiesett.setdefault(k, (strong, sorszam, oszt, elore[k][0]))
            return
        # egy kulcs tobb sorban is allhat: a szigorubb (versellenorzes nelkuli) osztaly gyoz: egyik/mindket < valodi < irasjel
        versek = tanu.get(k, set()) | tanu.get(forras_k, set())
        elozo = kulcsok.get(k)
        if elozo is None or _OSZT_SULY[oszt] < _OSZT_SULY[elozo[2]]:
            kulcsok[k] = (strong, sorszam, oszt, ';'.join(sorted(versek)))
        elif oszt == elozo[2] == 'valodi_sorrend' and versek:
            osszes = versek | {x for x in elozo[3].split(';') if x}
            kulcsok[k] = elozo[:3] + (';'.join(sorted(osszes)),)

    for r in sorok[1:]:
        if len(r) < len(fej) or r[ix['hiba']] != 'heber_sorrend' or r[ix['allapot']] not in ('jelolt_marad', 'valodi_sorrend'):
            continue
        indok = r[ix['indok']]
        if r[ix['allapot']] == 'valodi_sorrend':
            oszt = 'valodi_sorrend'
        elif indok.startswith('a héber Biblia nem dönt (egyik alak'):
            oszt = 'egyik_alak_sem'
        elif indok.startswith('a héber Biblia nem dönt (mindkét alak'):
            oszt = 'mindket_alak'
        elif indok.startswith('írásjel vagy sziglum a futamban'):
            oszt = 'irasjel'
        else:
            continue
        k = _csontvaz(_nfc(r[ix['forras_alak']]))[0].strip()
        if oszt == 'irasjel' and len(_kulcs_szavai(k)) < 2:
            continue    # versszinten nem ellenorizheto: legalabb ket teljes szo kell
        strong, sorszam = r[ix['strong']], r[ix['sorszam']]
        felvesz(k, strong, sorszam, oszt)
        csere = javitasok.get((strong, r[ix['bdb_id']], sorszam))
        if csere:
            kj = _kulcs_javitva(k, csere)
            if kj != k:
                felvesz(kj, strong, sorszam, oszt, forras_k=k)
    sha = forras_sha(forras)
    forras_nev = os.path.abspath(forras)
    if forras_nev.startswith(REPO + os.sep):      # repon beluli forras: a repohoz viszonyitott ut; kivul: csak a fajlnev
        forras_nev = os.path.relpath(forras_nev, REPO).replace(os.sep, '/')
    else:
        forras_nev = os.path.basename(forras_nev)
    os.makedirs(os.path.dirname(ki), exist_ok=True)
    with open(ki, 'w', encoding='utf-8', newline='\n') as f:
        f.write('# KI16.2: az L11-SORREND rogzitett kulcslistaja (a generalo: eszkozok/ki16_szamlalo/adat.py --epit-l11). '
                'Forras: %s@%s (sha256 az elso 12 hex, sorveg-normalizalva), `heber_sorrend` / '
                '`jelolt_marad` es `valodi_sorrend` sorok (KI16.7-M: a szoszintu `javitva` cserek utan is; a valodi_sorrend '
                'tanu-versevel; az irasjeles futamok `irasjel` osztalyban); >= 2 szo; kizarva: egybetus rovidites, a '
                'javitva sorok javitott alakja, es a kulcsok, amelyek a hivatkozott TAHOT-versben a lap sorrendjeben allnak '
                '(l11_kizart_elore.tsv). Kulcs = csontvaz (magan- es kozjel, maqaf, rafe nelkul, D -> R osszevonva). '
                'Kezzel nem szerkesztendo.\n' % (forras_nev, sha))
        f.write('kulcs\tstrong\tsorszam\toszt\tkivetel_vers\n')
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
    ap.add_argument('--epit-l11', action='store_true',
                    help='az L11 kulcslista ujraepitese (mero-feladat, KI26.3; adatlanc nem futtatja)')
    ap.add_argument('--forras', help='az --epit-l11 forrastablaja (alap: adat/bdb_forras_javitas.tsv)')
    ap.add_argument('--kizar-elore', action='store_true',
                    help='az --epit-l11-hez: a gepi „elore allo” kizaras (alapbol KI; mert hibaarany a modulfejben)')
    a = ap.parse_args(argv)
    if a.ok is not None and a.proba_ki15:
        ap.error('az --ok és a --proba-ki15 együtt tiltott (a próba nem szűr az okra: a visszatérési kód minden okból számolódik)')
    if a.ok is not None and a.ok not in OK_IDK:
        print('HIBA: ismeretlen ok: %s (a modul okai: %s)' % (a.ok, ', '.join(OK_IDK)), file=sys.stderr)
        return 2
    if a.forras and not a.epit_l11:
        ap.error('a --forras csak az --epit-l11-gyel használható')
    if a.epit_l11:
        n, kiesett, kezi = epit_l11(a.forras or FORRAS_JAVITAS, L11_LISTA, kizar_elore=a.kizar_elore)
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
    return rc


if __name__ == '__main__':
    sys.exit(main())
