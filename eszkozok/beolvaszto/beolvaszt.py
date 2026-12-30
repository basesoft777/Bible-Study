#!/usr/bin/env python
"""Közös adat-beolvasztó (F241-KI23.1): tanúkapus cserék, csak bővülő napló, visszajátszás, visszavonás, utómérés.

Parancsok (mindegyiknél `--gyoker` a repó gyökere):
  beolvaszt CSERE.tsv --lanc NEV [--naplo UT] [--alap REF] [--elutasitott UT] [--ir]
  visszavon NAPLO AZON --indok "..." [--ir]
  visszajatszas NAPLO [NAPLO ...]
  utomeres NAPLO [NAPLO ...] [--archivum-nelkul]
                            `--archivum-nelkul`: csak a CI-nek (`adatvedelem_tesztek.py`); ha a gépen nincs Sefaria-archívum, az
                            idézet-visszakeresés helyett a fájlnévnek az archívum hash-listáján kell állnia, és a futás név
                            szerint kiírja, mi maradt ki. Meglévő archívumnál hatástalan; adatot író parancsnak nincs ilyenje
  hash FAJL.tsv [--ref REF] [--ki UT]
  eredet NAPLO [--ir]       a javított, de `nyers` jelű szakaszok `eredet` mezőjének pótlása a napló élő cseréiből
  lenyomat NAPLO [--csere CSERE.tsv --alap REF]
                            az átemelt napló, a tiltó- és az engedélylista jegyzéksora (`atemelt_naplok.tsv`); semmit nem ír

A napló alapértelmezett helye: `<gyoker>/naplok/BEOLVASZTAS/<lánc>/naplo.tsv`.
Alapértelmezés a próba (semmit nem ír). Tanú nélküli tartalmi csere nem kerülhet adatba: a tanúkapu megkerülésére nincs
kapcsoló; a mért módszer is tanú, ha eléri a sora küszöbét (`mert_tanuk.tsv`; D62, a szerkesztő, 2026-12-22; `MERT_FAJTA_KUSZOB`); tanú nélkül csak az `alaki_szabalyok.py` géppel újraszámolt cseréje megy be (`ALAKI::<szabály>`); a próbamódú eredmény (`ProbaEredmeny`) nem írható ki (`iras` Hiba). Az `iras` a kiírás előtt az új
csere-sorok tanúkapuját és a teljes napló visszajátszását újra lefuttatja. A rögzített `bdb_pr` napló átemelt sorait az
`atemelt.py` zárt szabályai mérik (`ATEMELT::<osztály>`; a szerkesztő, 2026-12-23); új csere így nem jöhet be. A tiltólistás csere élő sora bukás. Törlés csak az engedélylistán név szerint állva megy át; a
használatlan listasor is bukás. TSV: split / join, csv modul nélkül.
A munkafa = a napló alap commitja + a napló + a többi szabványos helyű napló alap utáni sorai; idegen lánc által írt
cellát ez a lánc nem ír, és az utómérés a figyelembe vett idegen láncokat is ellenőrzi. Elavulás-őr: a `cella_hash` oszlop (vagy a `proveniencia` `cella_sha1=` értéke) a cella
szövegének SHA-1-e a lánc kiinduló állapotában; az elavult sor az elutasítottak közé kerül.
Kilépési kód: 0 rendben, 1 elutasított sor (`--elutasitott` mellett is) vagy bukott ellenőrzés, 2 szerkezeti hiba
(semmi nem íródott).
"""
import argparse
import ast
import collections
import datetime
import glob
import difflib
import hashlib
import html
import itertools
import json
import os
import re
import stat
import subprocess
import sys
import tempfile
import unicodedata

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
if ITT not in sys.path:
    sys.path.insert(0, ITT)
import alaki_szabalyok as ALAKI  # noqa: E402
import atemelt as ATEMELT  # noqa: E402
import atemelt_thayer as THAYER  # noqa: E402
if os.path.dirname(ITT) not in sys.path:
    sys.path.append(os.path.dirname(ITT))
import bdb_folytatas as FOLYTATAS  # noqa: E402
import szamkiosztas as SZAMKIOSZTAS  # noqa: E402

GYOKER = os.path.dirname(os.path.dirname(ITT))
JEGYZEK_UT = 'eszkozok/beolvaszto/tanuk.tsv'
MERT_UT = 'eszkozok/beolvaszto/mert_tanuk.tsv'      # a mért módszerek (D62); hiányzó fájl: nincs mért tanú
NAPLO_MAPPA = 'naplok/BEOLVASZTAS'
FORDITASOK = 'adat/forditasok.tsv'
SZAKASZ_TABLAK = {'adat/thayer_szakaszok.tsv': 'Thayer', 'adat/bdb_szakaszok.tsv': 'BDB'}
HASH_MEZOK = ('szoveg', 'jel')
EREDET = 'eredet'

CSERE_OSZLOPOK = ('tabla', 'kulcs', 'mezo', 'elofordulas', 'regi', 'uj', 'ok', 'tanuk', 'indok', 'proveniencia')
CSERE_ZARO = ('regi_proba', 'cella_hash', 'okkod')     # elhagyható záró oszlopok, ebben a sorrendben
REGI_LISTAK_UT = 'eszkozok/beolvaszto/regi_listak.tsv'     # zárt lista: csak ezek soraihoz nem kell `regi_proba`
# A `regi_listak.tsv` csak ezeket sorolhatja fel; a zárt lista a tábla átírásával nem bővíthető.
ZART_REGI_LISTAK = frozenset((
    ('naplok/THAYER_DONTESEK/elveszett_elem.tsv', '1b090685c12935abd5994fafa7fbff77c09e1c68'),
    ('naplok/THAYER_DONTESEK/glossza.tsv', 'b617ae16c2d64f3d119dca30eaab4da904b41275'),
    ('naplok/THAYER_DONTESEK/kotott_sorrend.tsv', 'bac4131adeadb53b9e72284123087b5a2fa32182')))
REGI_AZONOSSAG = ('tabla', 'kulcs', 'mezo', 'elofordulas', 'regi', 'uj', 'tanuk')
PROBA_EREDMENYEK = ('hibas', 'valos_hely', 'nem_eldontheto')
HEBER_TANUK = ('TAHOT', 'MACULA_HEBER')             # a régi alak próbája ezek versszövegében keres
KEZI_ELSO_NAP, KEZI_INDOK_SZO = datetime.date(2026, 1, 1), 3        # a kézi ítélet legkorábbi napja, indokának szószáma
NAPLO_OSZLOPOK = ('azon', 'lanc', 'fajta', 'tabla', 'kulcs', 'mezo', 'pozicio', 'regi', 'uj', 'ok', 'tanuk',
                  'indok', 'proveniencia', 'vonatkozik')
JEGYZEK_OSZLOPOK = ('nev', 'fajta', 'csalad', 'tipus', 'ut', 'kulcs_oszlop', 'idezet_oszlopok', 'kozos_csalad',
                    'megjegyzes')
MERT_OSZLOPOK = ('nev', 'csalad', 'magaban', 'magaban_eleg', 'tabla', 'mezo', 'hibafajta', 'jel', 'kuszob', 'ut',
                 'kulcs_oszlop', 'idezet_oszlopok', 'szkript', 'meres_naplo', 'helyes', 'osszes', 'fajta_helyes',
                 'fajta_osszes', 'vak_helyes', 'vak_osszes', 'megjegyzes')
MERT_SZAMPAROK = (('helyes', 'osszes'), ('fajta_helyes', 'fajta_osszes'), ('vak_helyes', 'vak_osszes'))
MERT_KUSZOB, MERT_VAK_MIN = 98, 50                  # százalék; a vak minta legkisebb mérete
# Típusonkénti korlát az angol BDB javításaira (DT-F241dpp), csak a `bdb_szakaszok.tsv` `szoveg` és az azonos mérésű `_HU`
# pár új soraira. A jegyzéksor `kuszob` mezője a 98 vagy a fajtájához itt álló érték lehet; lazítani csak itt, a kódban lehet.
MERT_FAJTA_KUSZOB = {'rovidites_jel': 90, 'kotojel': 90, 'kodtoredek': 90,
                     'szorend': 95, 'betucsere': 95, 'kieses': 95, 'egyeb': 95, 'igehely': 98}
MERT_RONTAS_MAX = 1             # 98 alatti küszöbnél: ennyi ma jó szöveget elrontó csere lehet a vak mintában
MERT_MAGABAN_TABLA = 'adat/bdb_'                    # magában elég mért tanú a BDB-n (a szerkesztő, 2026-12-22) ...
# ... és az LSJ 292 pótolt szócikkén a `PERSEUS_XML` (PerseusDL/lexica@1c34cdf756c63cf37db61bd366d733431dbd7aa0; a szerkesztő,
# 2026-12-23: „Igen, így”). Kivétel: a családja azonos az LSJ-tábláéval, mégis számít, de csak itt, csak ez a tanú és csak a
# 292 kulcson. A 292 kulcs: az `LSJ_LISTA_UT` `perseus_csere` és `perseus_szulo` sorai (a KI23.3 `lsj_csere.tsv`-jével azonos
# halmaz); darabszáma és a (strong, tipus, modszer) hármasok lenyomata kötött (a felmentés a `modszer` szerint dől el),
# eltérő lista megállítja a futást.
LSJ_TABLA, LSJ_MEZO, LSJ_CSALAD = 'konkordancia/LSJ_teljes.tsv', 'Teljes_szocikk', 'perseus'
LSJ_TANU = 'PERSEUS_XML'
# A két nem „jó” ítéletű pótolt szócikk: az LSJ-cellájuk semmilyen úton (mért tanú, két tanú, alaki szabály) nem írható.
LSJ_NEM_JO = ('G1390', 'G1650')
# A KI23.3 vak ítéletei (a szerkesztő, 2026-12-23: „Igen, elég”): ha egy módszer (a lista `modszer` oszlopa) MINDEN sorát vak
# ítélő megítélte, a 292 kulcson az 50 alatti vak minta és a 98% alatti arány sem akadály, de csak a „jó” ítéletű sor megy be.
# Hiányos ítéletnél a mért tanú rendes feltételei élnek; a 292 kulcson a hiányzó ítéletfájl hiba. A lenyomat a nem `ep_` csoportok (strong, ítélet)
# párjaié; eltérő tartalom megállítja a futást.
LSJ_VAK_UT = 'naplok/BEOLVASZTAS/tobbi/lsj_vak_itelet.tsv'
LSJ_VAK_SHA1 = '6524d60ea4bdc74c364392b822f089a60096cf69'
LSJ_LISTA_UT = 'adat/lsj_forras_javitas.tsv'
LSJ_LISTA_DB, LSJ_LISTA_SHA1 = 292, '663d288694bf67f7f1f8f30c561ed2cfd7a82ebd'
# Az 50 alatti vak mintát a szerkesztő két helyen egyenkénti átnézéssel váltotta ki (F241-D86: 44 igehely, F241-D96: 13
# igehely; F241-D95: 14 betűcsere). Zárt lista: a darabszáma és a sorok lenyomata kötött, eltérő lista megállítja a futást.
# Csak a minta MÉRETÉT váltja ki (a 98% és a többi feltétel marad), csak a felsorolt mért tanúknál, csak az `igazolt`
# ítéletű, betűre azonos (tábla, kulcs, mező, régi, új) sorra.
EGYENKENT_UT = 'naplok/BEOLVASZTAS/bdb_igehely/egyenkent_atnezett.tsv'
EGYENKENT_OSZLOPOK = ('tabla', 'kulcs', 'mezo', 'regi', 'uj', 'itelet', 'dontes')
EGYENKENT_DB, EGYENKENT_SHA1 = 136, '672efd816653cde7804d87350ae860d12b54f9bc'
EGYENKENT_TANUK = tuple(n + u for n in ('BDB_VERS_IGEHELY', 'BDB_VERS_BETU', 'SEFARIA_BDB_BETU') for u in ('', '_HU'))
# Zárt listás tanú: nem a mérése hordozza, hanem az egyenkénti átnézés (F241-D86, F241-D96; a kapitány döntése, 2026-12-25).
# Csak az `igazolt` listasorra tanú, akkor is, ha a mérése elérné a küszöböt; az angol párt a `par_vizsgal` követeli meg.
ZART_TANUK = ('BDB_VERS_IGEHELY_HU',)
NAPLO_CIM = '# BEOLVASZTÁSI NAPLÓ'
# Saját, visszavonható sornapló (nem a tanúkapun ment át): a fejlécben `fajta=sajat_sornaplo | orzo=<teszt útvonala>`. Az
# utómérés nem a tanúkapuval méri, hanem az őrző tesztet követeli: létezik, be van kötve a `VEDELEM_UT` `TESZTEK` listájába,
# és zöld. Ez csak a `SAJAT_SORNAPLOK` zárt listájának (lánc, tábla, őrző teszt, a napló útja) soraira áll: a fejléc magában nem mentesít. Fajta nélküli vagy ismeretlen fajtájú napló a tanúkapus (szigorú) szabállyal mérődik.
SAJAT_SORNAPLO = 'sajat_sornaplo'
SAJAT_SORNAPLOK = (
    ('versszam', 'konkordancia/Karoli_versmegfeleltetes.tsv', 'eszkozok/teszt_versmegf_javitas.py',
     'naplok/BEOLVASZTAS/versszam/naplo.tsv'),
    ('lsj_uritett', 'konkordancia/LSJ_teljes.tsv', 'eszkozok/teszt_sornaplok.py',
     'naplok/BEOLVASZTAS/lsj_uritett/naplo.tsv'),
    ('karoli_kh', 'konkordancia/Karoli_kereszthivatkozasok.tsv', 'eszkozok/teszt_sornaplok.py',
     'naplok/BEOLVASZTAS/karoli_kh/naplo.tsv'),
    ('lxx_hid', 'adat/kulso/lxx_bridge.tsv', 'eszkozok/teszt_sornaplok.py', 'naplok/BEOLVASZTAS/lxx_hid/naplo.tsv'),
    ('sdbh_nev', 'adat/forditasok.tsv', 'eszkozok/teszt_sdbh_nev.py', 'naplok/BEOLVASZTAS/sdbh_nev/naplo.tsv'),
)
# DT-F241dnw: négy SDBH-doménnév (DT-F241dnm) saját sornaplója. Zárt: csak ez a lánc írhat SDBH-kulcsot, csak ezt a négyet és
# csak ezt az öt mezőt, és mást nem írhat; a húsz cella értékét az őrző teszt rögzíti. Minden más lánc SDBH-kulcsra megáll.
SDBH_NEV_LANC = 'sdbh_nev'
SDBH_NEV_KULCS = 'szotar=SDBH|strong=%s|entry_id=%s|jelentes_szam=domen|mezo=glosszak_hu'
SDBH_NEV_KULCSOK = frozenset(SDBH_NEV_KULCS % x for x in (
    ('H0779', '002001001024'), ('H2555', '002001001024'), ('H7843', '002001001024'), ('H6093', '002001001055')))
SDBH_NEV_MEZOK = ('forditas_hu', 'allapot', 'modell', 'datum', 'megjegyzes')
VEDELEM_UT = 'eszkozok/adatvedelem_tesztek.py'
ELUT_CIM = '# ELUTASÍTOTT CSERÉK'
# a `rovidites_jel` alaki szabály mért vak mintái (szabály, tábla, csoport; F241-KI23.18): csak bővülő fájl
ALAKI_MINTAK_UT = 'eszkozok/beolvaszto/alaki_mintak.tsv'
ALAKI_MINTA_OSZLOPOK = ('szabaly', 'tabla', 'csoport', 'helyes', 'osszes', 'meres_naplo')
# a G0 helyzetű rövidítőjel soronkénti vak ítéletei (F241-KI23.18)
ALAKI_ITELET_UT = 'eszkozok/beolvaszto/alaki_iteletek.tsv'
ALAKI_ITELET_OSZLOPOK = ('tabla', 'kulcs', 'mezo', 'elofordulas', 'regi', 'uj', 'itelet', 'naplo')
ALAKI_NYELV = {'adat/bdb_szakaszok.tsv': 'angol', 'adat/forditasok.tsv': 'magyar'}
STRONG_SZOTAR = 'konkordancia/Strong_szotar.tsv'
# visszavonáskor a soha nem írt, a visszavonás előtt összhangban álló fordítássor hash-e követi a szakaszt (származtatott `ok`)
HASH_VISSZA = 'forras_hash_visszavonas'
TANU_FAJTAK = ('szerkesztett', 'gepi', 'szkennelt')
ITELETEK = ('igazol', 'cafol', 'nem_dont')
OKKODOK = ('tanu_nelkul', 'egytanus', 'nincs_szerkesztett', 'ellentmondo', 'tanu_ismeretlen', 'idezet_nincs_meg',
           'alak_hibas', 'alaki_ismeretlen', 'alaki_hatokor', 'alaki_nem_szabaly', 'elavult',
           'regi_proba_hianyzik', 'regi_proba_alak', 'regi_proba_nem_hibas', 'regi_alak_valos',
           'regi_proba_nem_eldontheto',
           'mert_hatokor', 'mert_nincs_meres', 'mert_vak', 'mert_arany_alacsony', 'mert_arany', 'mert_jel',
           'atemelt_nincs_rogzitve', 'atemelt_uj_csere', 'atemelt_hatokor', 'atemelt_osztaly', 'atemelt_igazolas',
           'atemelt_szel', 'kieses_jel', 'nev_engedely')
# DT-F241kibdca: a kiesett arab, szír vagy etióp szó helyére „[…]” egyetlen tanúval (Sefaria) csak a zárt lista sorain mehet be.
# A listát a `naplok/BEOLVASZTAS/bdb_jel/kieses_csere.py` írja (a lenyomatát kiírja); eltérő tartalom megállítja a futást.
KIESES_LISTA_UT = 'naplok/BEOLVASZTAS/bdb_jel/csere/kieses_egytanu.tsv'
KIESES_LISTA_SHA1 = 'bf32e1ede21d96cad98275491c211d2295cf6ca4'
KIESES_OSZLOPOK = ('tabla', 'kulcs', 'elofordulas', 'cella_hash', 'sefaria_fajl')
KIESES_MEZOK = (('adat/bdb_szakaszok.tsv', 'szoveg'), ('adat/forditasok.tsv', 'forditas_hu'))
_KIESES_HELY_RX = re.compile(r'elofordulas=(\d+/\d+) \| cella_sha1=([0-9a-f]{40})')
_KIESES_IRAS_RX = re.compile('[\u0600-\u06ff\u0700-\u074f\u0750-\u077f\u1200-\u137f]')
_KIESES_SZO_RX = re.compile('(?:[^\\W_]|[\u0300-\u036f\u0591-\u05c7\u064b-\u065f\u0670\u0711\u0730-\u074a])+')
# DT-F241dkz: név szerinti engedély. Egy lista = egy Csere-TSV (`CSERE_OSZLOPOK` + `CSERE_ZARO` eleje), amely egyben a beírandó
# cserefájl; csak a rögzített lenyomatú lista sorára áll, és csak betűre azonos sorra (`ENGEDELY_AZONOSSAG`). A sornak egyetlen
# tanúja van; a kapu az idézetet visszakeresi, és a csere tartalmát hozzáméri (`engedely_itelet`, `engedely_hely_baj`).
# Új lista: új sor ide, a kapitány vagy a szerkesztő döntésszámával a lista `indok` mezőiben. Eltérő tartalom megállítja a futást.
ENGEDELY_LISTAK = (
    ('eszkozok/beolvaszto/nev_engedely/ketlap.tsv', 'b51ae166d28548c3d79ec17dde69f68cc8dc4b47'),
    ('eszkozok/beolvaszto/nev_engedely/hu_hamis_jel.tsv', '50653bd42944a167b33acb83cb73467a01b41fb9'),
    ('eszkozok/beolvaszto/nev_engedely/thayer_potlas.tsv', 'dd8206c623b0a49fdc8af97cfe4de1bd8c613c1d'),
)
ENGEDELY_AZONOSSAG = ('tabla', 'kulcs', 'mezo', 'regi', 'uj', 'ok', 'tanuk', 'indok', 'proveniencia')
ENGEDELY_MEZOK = (('adat/bdb_szakaszok.tsv', 'szoveg'), ('adat/forditasok.tsv', 'forditas_hu'),
                  (THAYER.SZAKASZOK, 'szoveg'), ('adat/forditasok.tsv', 'modell'))
# DT-F241dmi: a Thayer-szakaszból kiesett szöveg pótlása. A szakasztábla szövege magából a nyers `Thayer.lexicon`-ból való, más tanúja nem
# lehet; ezért ez a tanú csak itt, a Thayer-szakaszon és a fordításán számít, és csak pótol: a régi szövegből semmi nem tűnhet el, az
# angol új alak betűre a lexikoné, a magyar az élő angol párjához kötött, a `modell` csak a kiegészítő modell nevével bővül.
LEXIKON_TANU = 'THAYER_LEXIKON'
_POTLAS_MODELL_RX = re.compile(r'; claude-[a-z0-9-]+ \(kiegészítés\)')
_POTLAS_JEL_RX = re.compile('[\u0370-\u03ff\u1f00-\u1fff\u0590-\u05ff]+|[0-9]+')
# A DictBDB.json maga a szakasztábla nyers forrása, és az arab, szír, etióp szavakat jel nélkül elhagyja: magában nem bizonyítja,
# hogy nem esett ki szó. Ezért csak jel törléséhez, csak Sefaria-szócikk híján, és csak ezen a kapcsolón át számít.
DICT_BDB, DICT_BDB_UT = 'DICT_BDB', 'konkordancia/lexikonok_nyers/DictBDB.json'
ENGEDELY_NYELV = {'Arabic': 'arab', 'Syriac': 'szír', 'Ethiopic': 'etióp'}
_ENGEDELY_PAR_RX = re.compile(r'angol_par=„([^”]+)”')
_ENGEDELY_DONTES_RX = re.compile(r'\bDT(?:-F)?\d+[a-z]*\b')
_PROV_RX = re.compile(r'^(?:manual\b|scope=)')
_LANC_RX = re.compile(r'[A-Za-z0-9][A-Za-z0-9_.-]*')
_ELOF_RX = re.compile(r'(\d+)/(\d+)')
_SHA_RX = re.compile(r'[0-9a-f]{40}')
_PROV_HASH_RX = re.compile(r'cella_sha1=([^\s|]*)')
_CIMKE_RX = re.compile(r'<[^>]*>')
_MERT_NEV_RX = re.compile(r'[A-Z0-9][A-Z0-9_]*')
_DONTES_RX = re.compile(r'D\d+[^|]* \| \d{4}-\d\d-\d\d \| „[^”]+”')     # döntés | dátum | „a szerkesztő szava”
_MAPPA_HELY_RX = re.compile(r'[0-9A-Za-z_-][0-9A-Za-z_.-]*\.json')


class Hiba(Exception):
    """Szerkezeti hiba: semmi nem íródik."""


# ---------------------------------------------------------------------------
# Táblák
# ---------------------------------------------------------------------------
_TABLA_CSALADOK = (('adat', 'bdb_', 'bdb'), ('adat', 'thayer_', 'thayer'), ('konkordancia', 'SECE_', 'sece'),
                   ('konkordancia', 'LSJ_', 'perseus'), ('konkordancia', 'Karoli_', 'karoli'),
                   ('konkordancia', 'TAHOT', 'stepbible'), ('konkordancia', 'TAGNT', 'stepbible'),
                   ('konkordancia', 'LXX_', 'lxx'), ('konkordancia', 'Macula_', 'macula'),
                   ('konkordancia', 'Thayer_', 'thayer'))


def kulcs_bont(kulcs):
    """'oszlop=érték|oszlop=érték' -> {oszlop: érték}."""
    ki = {}
    for resz in (kulcs or '').split('|'):
        oszlop, jel, ertek = resz.partition('=')
        if not jel or not oszlop or oszlop in ki:
            raise Hiba('hibás kulcs: %r' % kulcs)
        ki[oszlop] = ertek
    return ki


def tabla_csalad(tabla, kulcs, lanc=None):
    """A javított tábla forráscsaládja; ismeretlen tábla (és a gyökéren kívülre mutató út) Hiba. A `lanc` csak naplósornál
    ismert: SDBH-kulcsot kizárólag az `SDBH_NEV_LANC` vihet, és csak a zárt négyet."""
    if lanc == SDBH_NEV_LANC:
        if tabla != FORDITASOK or kulcs not in SDBH_NEV_KULCSOK:
            raise Hiba('a(z) %s lánc zárt: csak a %d felsorolt SDBH-kulcsot írhatja: %s %r' % (
                lanc, len(SDBH_NEV_KULCSOK), tabla, kulcs))
        return 'ubs'
    if '\\' in tabla or '..' in tabla or not tabla.endswith('.tsv'):
        raise Hiba('ismeretlen tábla: %s' % tabla)
    if tabla == FORDITASOK:
        d = kulcs_bont(kulcs) if isinstance(kulcs, str) else kulcs
        # TBESG: a görög rövid jelentés cellái (F241-KI23.26); a STEPBible családja, ezért a TAHOT és a TAGNT nem független tanúja
        csalad = {'BDB': 'bdb', 'Thayer': 'thayer', 'TBESG': 'stepbible'}.get(d.get('szotar'))
        if not csalad:
            raise Hiba('a %s kulcsában `szotar=BDB`, `szotar=Thayer` vagy `szotar=TBESG` kell: %r' % (tabla, kulcs))
        return csalad
    if tabla == 'adat/kulso/lxx_bridge.tsv':
        return 'lxx'
    mappa, _, nev = tabla.rpartition('/')
    for m, elotag, csalad in _TABLA_CSALADOK:
        if mappa == m and nev.startswith(elotag):
            return csalad
    raise Hiba('ismeretlen tábla: %s' % tabla)


class Tabla:
    """Egy TSV bájtra megtartható alakban: a sorok ('\\n'-nel vágva, a '\\r' a soron marad), fejléc, kulcsindex."""

    def __init__(self, nev, bajtok):
        self.nev = nev
        try:
            self.sorok = bajtok.decode('utf-8').split('\n')
        except UnicodeDecodeError as e:
            raise Hiba('%s: nem UTF-8: %s' % (nev, e))
        for i, s in enumerate(self.sorok):
            t = s.rstrip('\r').lstrip('\ufeff')
            if t and not t.startswith('#'):
                self.fej_i, self.fej = i, t.split('\t')
                break
        else:
            raise Hiba('%s: nincs fejléc' % nev)
        self.oszlop = {o: i for i, o in enumerate(self.fej)}
        self._index = {}

    def adat_sorok(self):
        return (i for i in range(self.fej_i + 1, len(self.sorok)) if self.sorok[i].rstrip('\r'))

    def _cellak(self, i):
        return self.sorok[i].rstrip('\r').split('\t')

    def cella(self, i, mezo):
        m = self._cellak(i)
        j = self.oszlop.get(mezo)
        if j is None or j >= len(m):
            raise Hiba('%s: nincs `%s` oszlop vagy a sor rövid' % (self.nev, mezo))
        return m[j]

    def ir(self, i, mezo, ertek):
        if '\t' in ertek or '\n' in ertek or '\r' in ertek:
            raise Hiba('%s: tab vagy sortörés az új cellában' % self.nev)
        self.cella(i, mezo)
        m = self._cellak(i)
        m[self.oszlop[mezo]] = ertek
        self.sorok[i] = '\t'.join(m) + ('\r' if self.sorok[i].endswith('\r') else '')
        for oszlopok in [k for k in self._index if mezo in k]:
            del self._index[oszlopok]

    def keres_mind(self, kulcs):
        oszlopok = tuple(sorted(kulcs))
        for o in oszlopok:
            if o not in self.oszlop:
                raise Hiba('%s: nincs `%s` oszlop' % (self.nev, o))
        index = self._index.get(oszlopok)
        if index is None:
            index = collections.defaultdict(list)
            hely = [self.oszlop[o] for o in oszlopok]
            for i in self.adat_sorok():
                m = self._cellak(i)
                index[tuple(m[j] if j < len(m) else None for j in hely)].append(i)
            self._index[oszlopok] = index
        return index.get(tuple(kulcs[o] for o in oszlopok), [])

    def keres(self, kulcs_szoveg):
        talalat = self.keres_mind(kulcs_bont(kulcs_szoveg))
        if len(talalat) != 1:
            raise Hiba('%s: a kulcs %d sorra illik (pontosan egy kell): %s' % (self.nev, len(talalat), kulcs_szoveg))
        return talalat[0]

    def bajtok(self):
        return '\n'.join(self.sorok).encode('utf-8')


def fajl_bajtok(ut):
    try:
        with open(ut, 'rb') as f:
            return f.read()
    except FileNotFoundError:
        return None


def _git(gyoker, *args):
    r = subprocess.run(['git', '-C', gyoker, '-c', 'core.quotepath=off'] + list(args), capture_output=True)
    if r.returncode != 0:
        raise Hiba('git %s: %s' % (' '.join(args), r.stderr.decode('utf-8', errors='replace').strip()))
    return r.stdout


def commit_sha(gyoker, ref):
    return _git(gyoker, 'rev-parse', '--verify', '%s^{commit}' % ref).decode('ascii').strip()


def alap_ellenoriz(gyoker, sha):
    """A napló alapja a HEAD őse legyen: idegen ág commitjába rejtett módosítás nem lehet kiindulás."""
    r = subprocess.run(['git', '-C', gyoker, 'merge-base', '--is-ancestor', sha, 'HEAD'], capture_output=True)
    if r.returncode != 0:
        raise Hiba('az alap (%s) nem őse a HEAD-nek' % sha)


def osszevetendo(nevek):
    """Az összevetendő táblák: szakasztábla mellett a fordítástábla is, akkor is, ha a napló nem írta."""
    nevek = set(nevek)
    if nevek & set(SZAKASZ_TABLAK):
        nevek.add(FORDITASOK)
    return nevek


_GIT_CACHE = {}


def git_olvaso(gyoker, sha):
    def olvas(rel):
        kulcs = (os.path.abspath(gyoker), sha, rel)
        if kulcs not in _GIT_CACHE:
            _GIT_CACHE[kulcs] = _git(gyoker, 'show', '%s:./%s' % (sha, rel))
        return _GIT_CACHE[kulcs]
    return olvas


class Tablak:
    """Lusta tábla-betöltés; az alapértelmezett olvasó a `gyoker` munkafája."""

    def __init__(self, gyoker, olvaso=None):
        self.gyoker = gyoker
        self._olvaso = olvaso
        self._tablak = {}

    def ut(self, rel):
        return os.path.join(self.gyoker, *rel.split('/'))

    def tabla(self, rel):
        t = self._tablak.get(rel)
        if t is None:
            if self._olvaso:
                bajtok = self._olvaso(rel)
            else:
                bajtok = fajl_bajtok(self.ut(rel))
                if bajtok is None:
                    raise Hiba('nincs ilyen tábla: %s' % rel)
            t = self._tablak[rel] = Tabla(rel, bajtok)
        return t


def _lf(bajtok):
    return bajtok.replace(b'\r\n', b'\n')


def elso_elteres(vart, kapott):
    """Az első eltérő sor leírása (a sor száma és az első mezői); None, ha CRLF->LF után azonosak."""
    a, b = _lf(vart), _lf(kapott)
    if a == b:
        return None
    a, b = a.split(b'\n'), b.split(b'\n')
    for i in range(max(len(a), len(b))):
        x = a[i] if i < len(a) else None
        y = b[i] if i < len(b) else None
        if x != y:
            sor = (x if x is not None else y).decode('utf-8', errors='replace').split('\t')
            return '%d. sor, kulcs: %s' % (i + 1, ' | '.join(m[:40] for m in sor[:4]))
    return 'a sorok száma eltér'


def jeloszlop_nezet(vart, kapott, nevek):
    """A `kapott` a naplón kívüli jeloszlop (`ATEMELT.JELOSZLOP`) nélkül, ha a `vart`-ban még nincs; ha van, a cellái a `vart`
    értékét kapják (a jel változását napló nem hordozza). Hiba, ha az oszlop nem az utolsó, vagy az értéke nem megengedett."""
    erintett = {rel for rel in set(nevek) & set(ATEMELT.JELOSZLOP) if ATEMELT.JELOSZLOP[rel][0] in kapott.tabla(rel).oszlop}
    if not erintett:
        return kapott

    def olvas(rel):
        k = kapott.tabla(rel)
        if rel not in erintett:
            return k.bajtok()
        nev, ertekek = ATEMELT.JELOSZLOP[rel]
        if k.fej[-1] != nev or k.fej.count(nev) != 1:
            raise Hiba('%s: a `%s` csak a tábla utolsó oszlopa lehet' % (rel, nev))
        v, sorok = vart.tabla(rel), list(k.sorok)
        megvan = nev in v.oszlop
        for i in [k.fej_i] + list(k.adat_sorok()):
            m = k._cellak(i)
            if len(m) != len(k.fej):
                raise Hiba('%s: a(z) %d. sorban %d mező áll (%d kell)' % (rel, i + 1, len(m), len(k.fej)))
            if i != k.fej_i and m[-1] not in ertekek:
                raise Hiba('%s: a(z) %d. sor `%s` értéke nem megengedett: %r (lehet: üres, %s)'
                           % (rel, i + 1, nev, m[-1], ', '.join(x for x in ertekek if x)))
            if not megvan:
                m = m[:-1]
            elif v.fej_i < i < len(v.sorok) and v.sorok[i].rstrip('\r'):
                m[-1] = v.cella(i, nev)
            sorok[i] = '\t'.join(m) + ('\r' if sorok[i].endswith('\r') else '')
        return '\n'.join(sorok).encode('utf-8')
    return Tablak(kapott.gyoker, olvas)


def folytatas_hibak(gyoker, nevek):
    """A K1 kapu (`eszkozok/bdb_folytatas.py`) hibái a munkafa szakasztábláján: az utómérés kötelező része."""
    ki = []
    for rel in sorted(set(nevek) & set(ATEMELT.JELOSZLOP)):
        t = Tablak(gyoker).tabla(rel)
        sorok = [dict(zip(t.fej, t._cellak(i))) for i in t.adat_sorok()]
        ki += ['K1 %s: %s' % (rel, x) for x in FOLYTATAS.tabla_hibak(sorok, FOLYTATAS.lista_olvas(gyoker))]
    return ki


def sema_nezet(vart, kapott, nevek):
    """A `kapott` táblái a `vart` sémájában: csak a rögzített átemelt napló fejlécében kért, név szerint engedett új oszlop
    marad ki, és csak az engedett tábla eleji `#` sorok (azonos darabszámmal) nem számítanak. Engedély nélkül a `kapott`.
    A naplón kívüli jeloszlop engedélytől függetlenül, előbb marad ki (`jeloszlop_nezet`)."""
    kapott = jeloszlop_nezet(vart, kapott, nevek)
    r = rogzitett(kapott.gyoker) if set(nevek) & set(ATEMELT.UJ_OSZLOPOK) else None
    if r is None or r.hiba or not (r.uj_oszlopok or r.fejsorok):
        return kapott

    def olvas(rel):
        k = kapott.tabla(rel)
        if rel not in nevek:
            return k.bajtok()
        v, sorok = vart.tabla(rel), list(k.sorok)
        ki = [k.oszlop[o] for o in r.uj_oszlopok.get(rel, ()) if o in k.oszlop and o not in v.oszlop]
        for i in [k.fej_i] + list(k.adat_sorok()) if ki else ():
            m = k._cellak(i)
            if len(m) != len(k.fej):
                raise Hiba('%s: a(z) %d. sorban %d mező áll (%d kell)' % (rel, i + 1, len(m), len(k.fej)))
            sorok[i] = '\t'.join(x for j, x in enumerate(m) if j not in ki) + ('\r' if sorok[i].endswith('\r') else '')
        if rel in r.fejsorok and k.fej_i == v.fej_i:
            sorok[:k.fej_i] = v.sorok[:v.fej_i]
        return '\n'.join(sorok).encode('utf-8')
    return Tablak(kapott.gyoker, olvas)


def egyezik_vagy_hiba(vart, kapott, tablak_nevei):
    kapott = sema_nezet(vart, kapott, tablak_nevei)
    for nev in sorted(tablak_nevei):
        e = elso_elteres(vart.tabla(nev).bajtok(), kapott.tabla(nev).bajtok())
        if e:
            raise Hiba('%s: a munkafa nem egyezik az alap commit + napló szerinti alakkal (%s)' % (nev, e))


# ---------------------------------------------------------------------------
# Tanújegyzék és tanúkapu
# ---------------------------------------------------------------------------
def _norm(s):
    return ''.join(unicodedata.normalize('NFC', s).split())


def _szovegertekek(obj, mezok, jo=False):
    """A `mezok` nevű JSON-mezők szövegértékei (bármely mélységben); más mező (metaadat) nem."""
    if isinstance(obj, str):
        if jo:
            yield obj
    elif isinstance(obj, dict):
        for k, v in obj.items():
            yield from _szovegertekek(v, mezok, k in mezok and not isinstance(v, dict))
    elif isinstance(obj, list):
        for v in obj:
            yield from _szovegertekek(v, mezok, jo)


def mappa_szuro(leiras):
    """'@mező=érték/érték,mező,mező' -> (szűrőmező, értékek, idézhető mezők); hibás alaknál None. Egy archívumfájl több
    szótár szócikkeit hordozza: csak a szűrőnek megfelelő szócikk a tanúé."""
    szuro, _, mezok = leiras.partition(',')
    nev, jel, ertekek = szuro.partition('=')
    if not nev.startswith('@') or len(nev) < 2 or not jel or not ertekek or not mezok or '' in mezok.split(','):
        return None
    return nev[1:], set(ertekek.split('/')), set(mezok.split(','))


def _repobeli_ut(ut):
    return bool(ut) and not os.path.isabs(ut) and not re.search(r'[\\:*?\[\]]|\.\.', ut)


def mert_kuszob(t):
    """A jegyzéksor küszöbe egész százalékban; a „-” sor vak mintájára a 98 áll."""
    return MERT_KUSZOB if t['kuszob'] == '-' else int(t['kuszob'])


def mert_tanuk(gyoker, foglalt):
    """{név: jegyzéksor} a mért módszerekre (`mert_tanuk.tsv`), a `tanuk.tsv` soraival azonos kulcsokkal kiegészítve.
    Hibás sor (rossz alak, foglalt név, szerkesztői döntés nélküli „magában elég”): Hiba."""
    bajtok = fajl_bajtok(os.path.join(gyoker, *MERT_UT.split('/')))
    ki = {}
    if bajtok is None:
        return ki
    for r in tsv_sorok(bajtok, MERT_OSZLOPOK, os.path.basename(MERT_UT)):
        def hiba(ok):
            raise Hiba('%s %d. sor (%s): %s' % (os.path.basename(MERT_UT), r['_sor'], r['nev'], ok))
        ures = [o for o in MERT_OSZLOPOK if not r[o].strip()]
        if ures:
            hiba('üres mező: %s (a hiányzó érték jele „-”)' % ', '.join(ures))
        if not _MERT_NEV_RX.fullmatch(r['nev']) or r['nev'] in foglalt or r['nev'] in ki:
            hiba('hibás vagy foglalt név')
        if '-' in (r['csalad'], r['tabla'], r['mezo'], r['hibafajta']) or ',' in r['hibafajta']:
            hiba('a család, a tábla, a mező és az egyetlen hibafajta kötelező')
        if r['magaban'] not in ('igen', 'nem') or \
                (r['magaban'] == 'igen') != bool(_DONTES_RX.fullmatch(r['magaban_eleg'])) or \
                r['magaban'] == 'nem' and r['magaban_eleg'] != '-':
            hiba('„magában elég” csak szerkesztői döntésre hivatkozva lehet: <döntés> | <dátum> | „<szó szerint>”')
        if r['nev'] == LSJ_TANU and r['csalad'] != LSJ_CSALAD:
            hiba('a %s családja `%s`' % (LSJ_TANU, LSJ_CSALAD))
        lsj = (r['nev'], r['tabla'], r['mezo'], r['kuszob']) == (LSJ_TANU, LSJ_TABLA, LSJ_MEZO, str(MERT_KUSZOB))
        hu = (r['tabla'], r['mezo']) == (FORDITASOK, 'forditas_hu') and r['nev'].endswith('_HU')
        if r['magaban'] == 'igen' and not r['tabla'].startswith(MERT_MAGABAN_TABLA) and not lsj and not hu:
            hiba('magában elég mért tanú csak a BDB tábláján lehet, és az LSJ-n a %s %d%%-os küszöbbel'
                 % (LSJ_TANU, MERT_KUSZOB))
        engedett = {MERT_KUSZOB}
        if (r['tabla'], r['mezo']) == ('adat/bdb_szakaszok.tsv', 'szoveg') or hu:
            engedett.add(MERT_FAJTA_KUSZOB.get(r['hibafajta'], MERT_KUSZOB))
        engedett = [str(k) for k in sorted(engedett)]
        if r['kuszob'] not in engedett and not (r['kuszob'] == '-' and r['magaban'] == 'igen'):
            hiba('a küszöb %s; „-” csak magában elég sornál lehet' % ' vagy '.join(engedett))
        for a, b in MERT_SZAMPAROK:
            if (r[a], r[b]) != ('-', '-') and not (re.fullmatch('[0-9]+', r[a]) and re.fullmatch('[1-9][0-9]*', r[b])
                                                   and int(r[a]) <= int(r[b])):
                hiba('hibás számpár: %s/%s' % (a, b))
        if any(r[o] != '-' and not _repobeli_ut(r[o]) for o in ('ut', 'szkript', 'meres_naplo')):
            hiba('az út a repó gyökeréhez képest adandó meg')
        if r['ut'] != '-' and '-' in (r['kulcs_oszlop'], r['idezet_oszlopok']):
            hiba('az eredménytáblához kulcsoszlop és idézhető oszlop kell')
        r.update(fajta='gepi', tipus='-' if r['ut'] == '-' else 'tsv', kozos_csalad='-', mert=True)
        ki[r['nev']] = r
    for nev, r in ki.items():       # magában elég vagy 98 alatti magyar sor csak a BDB-szakasztábla azonos mérésű sorának párja
        if r['tabla'] == FORDITASOK and not nev.endswith('_HU'):
            raise Hiba('%s (%s): a magyar cella mért tanúja csak `_HU` nevű magyar pár lehet' % (os.path.basename(MERT_UT), nev))
        if r['tabla'] != FORDITASOK or r['magaban'] != 'igen' and mert_kuszob(r) >= MERT_KUSZOB:
            continue
        alap = ki.get(nev[:-len('_HU')])
        eltero = [o for o in MERT_OSZLOPOK if o not in ('nev', 'tabla', 'mezo', 'megjegyzes') + (('magaban_eleg',) if nev in ZART_TANUK else ())
                  and alap and alap[o] != r[o]]
        if not alap or (alap['tabla'], alap['mezo']) != ('adat/bdb_szakaszok.tsv', 'szoveg') or eltero:
            raise Hiba('%s (%s): a magyar mért sor a BDB-szakasztábla azonos nevű (`_HU` nélküli), azonos mérésű sorának párja '
                       'lehet; eltér: %s' % (os.path.basename(MERT_UT), nev, ', '.join(eltero) or 'nincs alapsor'))
    return ki


def mert_arany(t):
    """A hibafajtán mért arány a tanútételben álló alakban: százalék, egy tizedesre LEFELÉ kerekítve."""
    return '%d.%d' % divmod(int(t['fajta_helyes']) * 1000 // int(t['fajta_osszes']), 10)


# Magyar mért tanú (`…_HU`) csak elfogadott, élő angol párral (a gazda 2. döntése, 2026-12-24): a pár összevetése
# a héber szavakon, a számokon és a könyvneveken.
_HU_TANU_RX = re.compile(r'(?:^| ;; )[A-Z0-9_]+_HU(?:@|::)')
_PAR_KONYV_KULCS = (
    '1Móz 2Móz 3Móz 4Móz 5Móz Józs Bír Ruth 1Sám 2Sám 1Kir 2Kir 1Krón 2Krón Ezsd Neh Eszt Jób Zsolt Péld Préd Én Ézs Jer Sir '
    'Ez Dán Hós Jóel Ám Abd Jón Mik Náh Hab Sof Hag Zak Mal').split()
PAR_KONYV = {k: k for k in _PAR_KONYV_KULCS}
for _en in (       # a `_PAR_KONYV_KULCS` sorrendjében: hosszú angol alakok és a BDB rövidítései
        'Gen Exod Lev Num Deut Josh Judg Ruth 1Sam 2Sam 1Kin 2Kin 1Chr 2Chr Ezra Neh Esth Job Psa Prov Eccl Song Isa Jer Lam Ezek '
        'Dan Hosea Joel Amos Obad Jonah Mic Nahum Hab Zeph Hag Zech Mal',
        'Gn Ex Lv Nu Dt Jos Ju Ru 1S 2S 1K 2K 1Ch 2Ch Ezr Ne Est Jb ψ Pr Ec Ct Is Je La Ez Dn Ho Jo Am Ob Jon Mi Na Hb Zp Hg Zc '
        'Mal'):
    for _a, _k in zip(_en.split(), _PAR_KONYV_KULCS):
        PAR_KONYV.setdefault(_a, _k)
# számozott könyvnév szóközzel is („2 Ch”); előtte nem állhat latin betű (héber betű állhat: „׳מִדְבַּר2Chr”)
_PAR_JEL_RX = re.compile(r'(?<![A-Za-z\u00c0-\u024f])(%s)(?![^\W\d_])|([\u0591-\u05f4\ufb1d-\ufb4f]+)|(\d+(?::\d+)?)' % '|'.join(
    sorted((re.sub(r'^([1-5])', r'\1 ?', k) for k in PAR_KONYV), key=len, reverse=True)))
PAR_RX = re.compile(r'par=(strong=[HG]\d+[a-z]?\|sorszam=\d+)#(\d+/\d+)#([0-9a-f]{12})')


def par_jelek(s):
    """A szöveg összevethető jelei: könyvnév (Károli-alakban), héber szó (NFD), szám vagy fejezet:vers."""
    return [PAR_KONYV[m.group(1).replace(' ', '')] if m.group(1) else unicodedata.normalize('NFD', m.group(0))
            for m in _PAR_JEL_RX.finditer(s)]


def par_darab(jelek, horgony):
    n = len(horgony)
    return sum(jelek[i:i + n] == horgony for i in range(len(jelek) - n + 1)) if n else 0


def par_valtozas(szoveg, p, regi, uj):
    """(eltűnő jelek, megjelenő jelek, a hely horgonya, ennyi horgony áll előtte): a csere a `szoveg` `p` helyén."""
    a, b = par_jelek(szoveg), par_jelek(szoveg[:p] + uj + szoveg[p + len(regi):])
    i = 0
    while i < min(len(a), len(b)) and a[i] == b[i]:
        i += 1
    j = 0
    while j < min(len(a), len(b)) - i and a[-1 - j] == b[-1 - j]:
        j += 1
    el, meg = a[i:len(a) - j], b[i:len(b) - j]
    horgony = el or a[i:i + 2]
    return el, meg, horgony, par_darab(a[:i + len(horgony) - 1], horgony) if horgony else 0


_PAR_SZEL_RX = re.compile(r'[\s()\[\]{}<>,;:.!?"„”“/|-]')         # ezeknél ér véget a betűre összevetett szó


def _par_betu_db(szoveg, szo, veg=None):
    """A `szo` előfordulásai önálló szóként a `szoveg`-ben (`veg`: csak az ennél előbb kezdődők)."""
    return sum((veg is None or q < veg) and (not szoveg[q - 1:q] or q == 0 or bool(_PAR_SZEL_RX.match(szoveg[q - 1])))
               and (not szoveg[q + len(szo):] or bool(_PAR_SZEL_RX.match(szoveg[q + len(szo)])))
               for q in elofordulasok(szoveg, szo))


def par_betu(szoveg, p, regi, uj):
    """(régi szó, új szó, ennyi áll belőle a hely előtt, ennyi a szövegben), ha a csere latin vagy görög betűs szót ír át, különben
    None. A változó rész szóhatárig kiterjesztve; az írásjel és a kötőjeles rag nem része. A két nyelv megfelelő cseréjénél a
    négy érték azonos: ez a `mert_par` mércéje ott, ahol se héber szó, se szám, se könyvnév nem változik (a szerkesztő,
    2026-12-30: „Mehet mindhárom”)."""
    i = len(os.path.commonprefix([regi, uj]))
    j = len(os.path.commonprefix([regi[i:][::-1], uj[i:][::-1]]))
    a, b, x = p + i, p + len(regi) - j, uj[i:len(uj) - j]
    s, e = a, b
    while s > 0 and not _PAR_SZEL_RX.match(szoveg[s - 1]):
        s -= 1
    while e < len(szoveg) and not _PAR_SZEL_RX.match(szoveg[e]):
        e += 1
    szo = szoveg[s:e]
    if not _PAR_SZEL_RX.sub('', szoveg[a:b] + x) and not s < a <= b < e:
        return None                             # a szó szélén álló írásjel; a szó belsejében (szétszakadt szó) számít
    if len(re.findall(r'[^\W\d_]', re.sub('[\u0590-\u05ff\ufb1d-\ufb4f]', '', szo))) < 2:
        return None
    return szo, szoveg[s:a] + x + szoveg[b:e], _par_betu_db(szoveg, szo, s), _par_betu_db(szoveg, szo)


def _par_irasjel_db(szoveg, resz, veg=None):
    """A `resz` előfordulásai szóköztől szóközig a `szoveg`-ben (`veg`: csak az ennél előbb kezdődők)."""
    return sum((veg is None or q < veg) and (q == 0 or szoveg[q - 1].isspace()) and
               (q + len(resz) == len(szoveg) or szoveg[q + len(resz)].isspace()) for q in elofordulasok(szoveg, resz))


def par_irasjel(szoveg, p, regi, uj):
    """(régi rész, új rész, ennyi áll belőle a hely előtt, ennyi a szövegben), ha a csere csak írásjelet vagy szóközt érint,
    különben None. A változó rész szóköztől szóközig tart: a benne álló betűk és számok is azonosak a két nyelven, így a
    lefordított szó melletti írásjel nem pár. Betű, szám, héber jel (a maqqéf is) nem változhat (a szerkesztő, 2026-12-30,
    a 336 írásjelhibára: „igen”)."""
    def mag(s):
        return [c for c in s if c.isalnum() or unicodedata.combining(c) or '\u0590' <= c <= '\u05ff' or '\ufb1d' <= c <= '\ufb4f']
    if regi == uj or mag(regi) != mag(uj):
        return None
    i = len(os.path.commonprefix([regi, uj]))
    j = len(os.path.commonprefix([regi[i:][::-1], uj[i:][::-1]]))
    a, b, x = p + i, p + len(regi) - j, uj[i:len(uj) - j]
    s, e = a, b
    if not (szoveg[a:b] + x).strip() and s and e < len(szoveg):        # szóköz tűnik el vagy jön be: a két szomszéd szó együtt
        s, e = s - szoveg[s - 1].isspace(), e + szoveg[e].isspace()
    while s > 0 and not szoveg[s - 1].isspace():
        s -= 1
    while e < len(szoveg) and not szoveg[e].isspace():
        e += 1
    resz = szoveg[s:e]
    if not mag(resz) or resz != resz.strip():
        return None
    return resz, szoveg[s:a] + x + szoveg[b:e], _par_irasjel_db(szoveg, resz, s), _par_irasjel_db(szoveg, resz)


def par_szakasz_illik(jelentes, sorszam, utvonal):
    """A magyar sor `jelentes_szam` értéke az angol szakaszra illik-e: `teljes` bármelyik, `szN` a sorszám, más címke
    („2.c”) a szakasz útvonalának vége."""
    if jelentes == 'teljes':
        return True
    if re.fullmatch('sz[0-9]+', jelentes):
        return jelentes[2:] == sorszam
    return utvonal.split('/')[1:] == jelentes.split('.')


def par_hash(regi, uj):
    return hashlib.sha1((regi + '\t' + uj).encode('utf-8')).hexdigest()[:12]


# A görög igekötők: közös tő csak az igekötőn TÚL számít (különben minden κατα-/προσ- szó rokonnak látszana).
_IGEKOTOK = 'προσ προ ανα αντι απο δια εισ εκ εξ εν επι κατα μετα παρα περι συν συγ συμ υπερ υπο'.split()
_TO_HOSSZ = 4
# A rövid (négy betűnél rövidebb tövű) -ος/-ον lemmánál a közös kezdet a ragot is tartalmazná: itt a tő azonos, a rag más
_RAGOS_VEG = ('οσ', 'ον')
_RAGOK = 'οσ ου ω ον ε οι ων οισ ουσ α'.split()


def _rokon_gorog(szo, lemmak):
    """Igaz, ha a (normalizált) görög szó valamelyik lemmával azonos, az igekötőn túl legalább `_TO_HOSSZ` betűs közös
    kezdetük van, vagy rövid -ος/-ον lemma ragozott alakja (λογω ~ λογος) (F241-KI23.11)."""
    for lem in lemmak:
        if szo == lem:
            return True
        to = lem[:-2]
        if lem[-2:] in _RAGOS_VEG and 2 <= len(to) < _TO_HOSSZ and szo.startswith(to) and szo[len(to):] in _RAGOK:
            return True
        ik = next((i for i in _IGEKOTOK if lem.startswith(i)), '')
        n = len(ik) + _TO_HOSSZ
        if ik:                          # rövid lemma (καταρα): ne érje be magával az igekötővel
            n = min(n, max(len(ik) + 2, len(lem) - 1))
        if len(lem) >= n and szo.startswith(lem[:n]):
            return True
    return False


# a repón kívüli tanúarchívum: a tanú neve, a követett hash-listája, és a lista útelőtagja
ARCHIVUM_TANU = 'SEFARIA_BDB'
ARCHIVUM_LISTA_UT = 'naplok/TANU_ARCHIVUM/hash_helyi.tsv'
ARCHIVUM_ELOTAG = 'bdb/api/'


class Jegyzek:
    def __init__(self, tanuk, gyoker):
        self.tanuk, self.gyoker = tanuk, gyoker
        self._index = {}
        self._lxx_jav = None
        self._regi = self._parok = self._lsj = self._lsj_vak = self._egyenkent = None
        self.archivum_lista = None      # csak az `utomeres --archivum-nelkul` tölti ki: az archívum hash-listájának fájlnevei
        self.kihagyott = set()          # az ilyenkor vissza nem keresett (hely, idézet) párok

    def kieses_lista(self):
        """A „[…]” egytanús zárt listája (`KIESES_LISTA_UT`) sorok halmazaként; hiányzó fájl: üres."""
        if not hasattr(self, '_kieses'):
            bajtok = fajl_bajtok(os.path.join(self.gyoker, *KIESES_LISTA_UT.split('/')))
            if bajtok is None:
                self._kieses = frozenset()
            elif hashlib.sha1(_lf(bajtok)).hexdigest() != KIESES_LISTA_SHA1:
                raise Hiba('%s: a zárt lista tartalma eltér a rögzítettől' % KIESES_LISTA_UT)
            else:
                self._kieses = frozenset(tuple(r[o] for o in KIESES_OSZLOPOK)
                                         for r in tsv_sorok(bajtok, KIESES_OSZLOPOK, KIESES_LISTA_UT))
        return self._kieses

    def engedely_sorok(self):
        """A rögzített engedélylisták (`ENGEDELY_LISTAK`) sorai az azonosító mezőikkel; hiányzó fájl: nincs engedély."""
        if not hasattr(self, '_engedely'):
            self._engedely = set()
            for ut, vart in ENGEDELY_LISTAK:
                bajtok = fajl_bajtok(os.path.join(self.gyoker, *ut.split('/')))
                if bajtok is None:
                    continue
                mert = engedely_lenyomat(bajtok)
                if mert != vart:
                    raise Hiba('%s: az engedélylista tartalma eltér a rögzítettől (mért: %s)' % (ut, mert))
                self._engedely |= {_engedely_kulcs(r) for r in tsv_sorok(bajtok, CSERE_OSZLOPOK, ut, CSERE_ZARO)}
        return self._engedely

    def dict_bdb(self, strong):
        """A `DictBDB.json` egy szócikkének szövege címkék, HTML-kódok és irányjelek nélkül; hiányzó szócikk: ''."""
        if not hasattr(self, '_dict_bdb'):
            bajtok = fajl_bajtok(os.path.join(self.gyoker, *DICT_BDB_UT.split('/')))
            self._dict_bdb = {x['top']: x['def'] for x in json.loads(bajtok.decode('utf-8'))} if bajtok else {}
        return re.sub('[\u200e\u200f]', '', html.unescape(_CIMKE_RX.sub('', self._dict_bdb.get(strong, ''))))

    def sefaria_szocikk(self, strong):
        """Igaz, ha az archívumban van BDB-szócikk ehhez a Stronghoz (`strong_numbers`); archívum nélkül Hiba."""
        if not hasattr(self, '_sefaria_strongok'):
            fajlok = glob.glob(os.path.join(glob.escape(self.mappa_ut(ARCHIVUM_TANU)), '*.json'))
            if not fajlok:
                raise Hiba('nincs Sefaria-archívum: nem mérhető, hogy a szónak nincs-e ott szócikke')
            mezo, ertekek, _m = mappa_szuro(self.tanuk[ARCHIVUM_TANU]['idezet_oszlopok'])
            self._sefaria_strongok = set()
            for f in fajlok:
                adat = json.loads(fajl_bajtok(f).decode('utf-8'))
                for x in adat if isinstance(adat, list) else [adat]:
                    if isinstance(x, dict) and x.get(mezo) in ertekek:
                        self._sefaria_strongok |= {int(n) for s in x.get('strong_numbers') or () for n in re.findall(r'\d+', str(s))}
        return int(re.sub(r'\D', '', strong)) in self._sefaria_strongok

    def archivum_nelkul(self):
        """Az utómérés CI-módja: hiányzó Sefaria-archívumnál az idézetet nem keresi vissza, csak a fájlnevet méri a követett
        hash-listához. Ha az archívum megvan (akár egyetlen fájllal), semmi nem változik."""
        t = self.tanuk.get(ARCHIVUM_TANU)
        if t is None or t['tipus'] != 'mappa' or glob.glob(os.path.join(glob.escape(self.mappa_ut(ARCHIVUM_TANU)), '*.json')):
            return
        bajtok = fajl_bajtok(os.path.join(self.gyoker, *ARCHIVUM_LISTA_UT.split('/')))
        if bajtok is None:
            raise Hiba('nincs tanúarchívum, és a hash-listája sincs meg: %s' % ARCHIVUM_LISTA_UT)
        self.archivum_lista = {r['ut'][len(ARCHIVUM_ELOTAG):] for r in tsv_sorok(bajtok, ('ut', 'meret', 'sha256'), ARCHIVUM_LISTA_UT)
                               if r['ut'].startswith(ARCHIVUM_ELOTAG)}

    @classmethod
    def betolt(cls, gyoker):
        ut = os.path.join(gyoker, *JEGYZEK_UT.split('/'))
        bajtok = fajl_bajtok(ut)
        if bajtok is None:
            raise Hiba('nincs tanújegyzék: %s' % ut)
        sorok = [x.rstrip('\r') for x in bajtok.decode('utf-8').split('\n')]
        sorok = [x for x in sorok if x and not x.startswith('#')]
        if not sorok or tuple(sorok[0].split('\t')) != JEGYZEK_OSZLOPOK:
            raise Hiba('a tanújegyzék fejléce eltér')
        tanuk = {}
        for s in sorok[1:]:
            m = s.split('\t')
            if len(m) != len(JEGYZEK_OSZLOPOK):
                raise Hiba('a tanújegyzék sora hibás: %r' % s)
            r = dict(zip(JEGYZEK_OSZLOPOK, m))
            if r['nev'] in tanuk or r['fajta'] not in TANU_FAJTAK or r['tipus'] not in ('tsv', 'mappa', '-') \
                    or (r['tipus'] == 'tsv' and r['idezet_oszlopok'] in ('', '-')) \
                    or (r['tipus'] == 'mappa' and mappa_szuro(r['idezet_oszlopok']) is None):
                raise Hiba('a tanújegyzék sora hibás: %r' % s)
            tanuk[r['nev']] = r
        tanuk.update(mert_tanuk(gyoker, tanuk))
        ki = cls(tanuk, gyoker)
        for nev, r in tanuk.items():
            # a kulcsoszlop (a `hely` önmagát igazolná) és a proveniencia sosem lehet tanúság
            if r['tipus'] == 'tsv' and {o for o, _j in ki.oszlopok(nev)} & {r['kulcs_oszlop'], 'proveniencia'}:
                raise Hiba('a tanújegyzék nem idézhető oszlopot ad meg: %s' % nev)
            kozos = r['kozos_csalad']
            if kozos != '-' and (r['tipus'] != 'tsv' or not kozos.partition(':')[0] or
                                 not set(kozos.partition(':')[2].split(',')) <= {o for o, _j in ki.oszlopok(nev)}):
                raise Hiba('a tanújegyzék `kozos_csalad` mezője hibás: %s' % nev)
        return ki

    def tetel_tanuja(self, nev):
        """(jegyzéksor, a tételben álló arány): `NÉV`, mért tanúnál `NÉV@98.7`; ismeretlen névnél (None, '')."""
        alap, _, arany = nev.partition('@')
        t = self.tanuk.get(alap)
        if t is None or '@' in nev and not t.get('mert'):
            return None, ''
        return t, arany

    def kozos_csalad(self, nev, hely, idezet):
        """A tétel függetlenségi családja: a közös szöveg oszlopában álló idézetnél a közös család, különben a jegyzékbeli
        (D62 6.: a TAHOT és a Macula ugyanazt a héber szöveget tagolja)."""
        t = self.tanuk[nev]
        csalad, _, oszlopok = t['kozos_csalad'].partition(':')
        if oszlopok and self.idezet_megvan(nev, hely, idezet, set(oszlopok.split(','))):
            return csalad
        return t['csalad']

    def lsj_kivetel(self, t, sor):
        """Igaz, ha a `t` a magában elég `PERSEUS_XML` mért tanú, és a sor az LSJ 292 pótolt szócikkének egyikét javítja:
        csak itt számít a tábla saját családjából való tanú."""
        if not (t.get('mert') and t['nev'] == LSJ_TANU and t['magaban'] == 'igen'
                and t['tabla'] == sor['tabla'] == LSJ_TABLA):
            return False
        if self._lsj is None:
            bajtok = fajl_bajtok(os.path.join(self.gyoker, *LSJ_LISTA_UT.split('/')))
            sorok = [x.rstrip('\r').split('\t') for x in (bajtok or b'').decode('utf-8-sig').split('\n')]
            sorok = [x for x in sorok if x != [''] and not x[0].startswith('#')]
            if not sorok or sorok[0][:2] != ['strong', 'tipus']:
                raise Hiba('az LSJ szócikklistája nem olvasható: %s' % LSJ_LISTA_UT)
            m = sorok[0].index('modszer') if 'modszer' in sorok[0] else None
            harmasok = sorted((x[0], x[1], x[m] if m is not None and len(x) > m else '') for x in sorok[1:]
                              if len(x) > 1 and x[1] in ('perseus_csere', 'perseus_szulo'))
            kulcsok = {s: mod for s, _tipus, mod in harmasok}
            lenyomat = hashlib.sha1('\n'.join('\t'.join(h) for h in harmasok).encode('utf-8')).hexdigest()
            if (len(kulcsok), lenyomat) != (LSJ_LISTA_DB, LSJ_LISTA_SHA1):
                raise Hiba('az LSJ szócikklistája eltér a jóváhagyott %d kulcstól: %s (%d kulcs)'
                           % (LSJ_LISTA_DB, LSJ_LISTA_UT, len(kulcsok)))
            self._lsj = kulcsok
        return kulcs_bont(sor['kulcs']).get('Strong_padded') in self._lsj

    def lsj_vak(self, strong):
        """A 292 egyik kulcsának vak ítélete: 'jo' (a módszere teljesen megítélt, a sora „jó”), 'nem_jo' (a sora nem jó),
        None (nincs ítélet vagy a módszer ítélete hiányos: a rendes feltételek élnek)."""
        if self._lsj_vak is None:
            bajtok = fajl_bajtok(os.path.join(self.gyoker, *LSJ_VAK_UT.split('/')))
            if bajtok is None:
                raise Hiba('az LSJ vak ítéletei hiányoznak: %s' % LSJ_VAK_UT)
            sorok = [x.rstrip('\r').split('\t') for x in bajtok.decode('utf-8-sig').split('\n')]
            sorok = [x for x in sorok if x != [''] and not x[0].startswith('#')]
            itelet = {d['strong']: d['perseus_itelet'] for d in (dict(zip(sorok[0], x)) for x in sorok[1:])
                      if not d.get('csoport', '').startswith('ep_')} if sorok else {}
            lenyomat = hashlib.sha1('\n'.join(sorted('%s\t%s' % p for p in itelet.items())).encode('utf-8')).hexdigest()
            if lenyomat != LSJ_VAK_SHA1:
                raise Hiba('az LSJ vak ítéletei eltérnek a jóváhagyottól: %s' % LSJ_VAK_UT)
            self._lsj_vak = itelet
        if strong not in self._lsj_vak:
            return None
        modszer = self._lsj[strong]
        if self._lsj_vak[strong] not in (('sajat', 'szulo') if modszer == 'dontes_szulo' else ('sajat',)):
            return 'nem_jo'
        return 'jo' if all(s in self._lsj_vak for s, x in self._lsj.items() if x == modszer) else None

    def egyenkent(self, t, sor):
        """Igaz, ha a sor az egyenként átnézett zárt listán áll `igazolt` ítélettel, és a tanú ott kiválthatja a mintát."""
        if t['nev'] not in EGYENKENT_TANUK:
            return False
        if self._egyenkent is None:
            bajtok = fajl_bajtok(os.path.join(self.gyoker, *EGYENKENT_UT.split('/')))
            if bajtok is None:
                return False
            sorok = tsv_sorok(bajtok, EGYENKENT_OSZLOPOK, os.path.basename(EGYENKENT_UT))
            kanon = sorted('\t'.join(r[o] for o in EGYENKENT_OSZLOPOK[:6]) for r in sorok)
            if (len(kanon), hashlib.sha1('\n'.join(kanon).encode('utf-8')).hexdigest()) != (EGYENKENT_DB, EGYENKENT_SHA1):
                raise Hiba('az egyenként átnézett sorok listája eltér a jóváhagyottól: %s' % EGYENKENT_UT)
            self._egyenkent = {tuple(r[o] for o in EGYENKENT_OSZLOPOK[:5]) for r in sorok if r['itelet'] == 'igazolt'}
        return tuple(sor.get(o) for o in EGYENKENT_OSZLOPOK[:5]) in self._egyenkent

    def mert_baj(self, t, hely, arany, sor):
        """A mért tanú elutasításának oka ehhez a sorhoz, vagy None. Egész számokkal, kerekítés nélkül számol."""
        nev = t['nev']
        if (sor['tabla'], sor['mezo'], sor.get('ok')) != (t['tabla'], t['mezo'], t['hibafajta']):
            return 'mert_hatokor: %s csak itt tanú: %s %s, `ok` = %s' % (nev, t['tabla'], t['mezo'], t['hibafajta'])
        if t['tabla'] == FORDITASOK and kulcs_bont(sor['kulcs']).get('szotar') != 'BDB':
            return 'mert_hatokor: %s csak a BDB magyar celláján tanú' % nev
        if nev in ZART_TANUK and not self.egyenkent(t, sor):
            return 'mert_zart: %s csak az egyenként átnézett zárt lista „igazolt” során tanú (F241-D86, F241-D96)' % nev
        if t['magaban'] == 'igen' and set(hely.split('|')) != set(sor['kulcs'].split('|')):
            return 'mert_hatokor: %s magában elég, ezért a `hely` csak a javított sor kulcsa lehet: %s' % (nev, hely)
        hianyzik = [o for o in ('ut', 'szkript', 'meres_naplo')
                    if t[o] == '-' or not os.path.isfile(os.path.join(self.gyoker, *t[o].split('/')))]
        hianyzik += ['/'.join(p) for p in MERT_SZAMPAROK if t[p[0]] == '-']
        if hianyzik:
            return 'mert_nincs_meres: %s: hiányzik: %s' % (nev, ', '.join(hianyzik))
        naplo = fajl_bajtok(os.path.join(self.gyoker, *t['meres_naplo'].split('/'))).decode('utf-8', errors='replace')
        for a, b in MERT_SZAMPAROK:
            if not re.search(r'(?<![\d/.,])%s/%s(?![\d/])' % (t[a], t[b]), naplo):
                return 'mert_nincs_meres: %s: a mérési naplóban nem áll: %s/%s' % (nev, t[a], t[b])

        kuszob = mert_kuszob(t)

        def alacsony(p):
            return int(t[p[0]]) * 100 < kuszob * int(t[p[1]])
        teljes, fajta, vak = MERT_SZAMPAROK
        itelet = None
        if self.lsj_kivetel(t, sor):
            strong = kulcs_bont(sor['kulcs']).get('Strong_padded')
            itelet = self.lsj_vak(strong)
        if itelet == 'nem_jo':
            return 'mert_vak: %s: a %s saját vak ítélete nem „jó”' % (nev, strong)
        kicsi = int(t['vak_osszes']) < MERT_VAK_MIN and not self.egyenkent(t, sor)
        if itelet != 'jo' and (kicsi or alacsony(vak)):
            return 'mert_vak: %s: a vak minta %s/%s (legalább %d hely és %d%% kell)' % (
                nev, t['vak_helyes'], t['vak_osszes'], MERT_VAK_MIN, kuszob)
        if kuszob < MERT_KUSZOB:        # a rontások száma a napló rögzített sorában; a `_HU` pár az angol sorét használja
            alap = nev[:-len('_HU')] if t['tabla'] == FORDITASOK else nev
            fej, minta = 'rontas:\t%s\t' % alap, '%s/%s\t' % (t['vak_helyes'], t['vak_osszes'])
            sorai = [x.rstrip('\r')[len(fej):] for x in naplo.split('\n') if x.startswith(fej)]
            if len(sorai) != 1 or not re.fullmatch(re.escape(minta) + '[0-9]+', sorai[0]):
                return 'mert_nincs_meres: %s: a mérési naplóban pontosan egy rontássor kell: %s%s<darab>' % (
                    nev, fej.replace('\t', '<tab>'), minta.replace('\t', '<tab>'))
            if int(sorai[0][len(minta):]) > MERT_RONTAS_MAX:
                return 'mert_vak: %s: a vak mintában %s rontás (legfeljebb %d lehet)' % (
                    nev, sorai[0][len(minta):], MERT_RONTAS_MAX)
        if itelet != 'jo' and t['kuszob'] != '-':
            for p in (teljes, fajta):
                if alacsony(p):
                    return 'mert_arany_alacsony: %s: %s = %s/%s, %d%% alatt' % (
                        nev, '/'.join(p), t[p[0]], t[p[1]], kuszob)
        if arany != mert_arany(t):
            return 'mert_arany: %s: a tételben %s áll, a mért arány %s' % (nev, arany or 'semmi', mert_arany(t))
        if t['jel'] != '-' and t['jel'] not in sor['indok']:
            return 'mert_jel: %s: az `indok`-ból hiányzik: %s' % (nev, t['jel'])
        return None

    def ut(self, nev):
        ut = self.tanuk[nev]['ut']
        if nev == 'SEFARIA_BDB':
            ut = os.environ.get('PARDES_TANU_BDB') or ut
        return ut

    def mappa_ut(self, nev):
        ut = self.ut(nev)
        return ut if os.path.isabs(ut) else os.path.join(self.gyoker, *ut.split('/'))

    def fajlok(self, nev):
        """A `tsv` tanú meglévő fájljai (rendezve)."""
        minta = os.path.join(glob.escape(self.gyoker), *self.ut(nev).split('/'))
        return sorted(glob.glob(minta))

    def sajat_tabla(self, nev, tabla):
        """Igaz, ha a tanú fájlja maga a javított tábla (önmagát nem igazolhatja)."""
        if self.tanuk[nev]['tipus'] != 'tsv':
            return False
        cel = os.path.normcase(os.path.abspath(os.path.join(self.gyoker, *tabla.split('/'))))
        return any(os.path.normcase(os.path.abspath(u)) == cel for u in self.fajlok(nev))

    def oszlopok(self, nev):
        """A tanú idézhető oszlopai [(név, jelölő)]: '+' szóoszlop (a hely sorai összefűzve is), '=' csak teljes
        cella, '' egy cellán belül."""
        ki = []
        for o in self.tanuk[nev]['idezet_oszlopok'].split(','):
            if o.startswith('='):
                ki.append((o[1:], '='))
            elif o.endswith('+'):
                ki.append((o[:-1], '+'))
            else:
                ki.append((o, ''))
        return ki

    def _tsv_index(self, nev):
        if nev not in self._index:
            kulcs_oszlop = self.tanuk[nev]['kulcs_oszlop']
            index, fejek = collections.defaultdict(list), {}
            for ut in self.fajlok(nev):
                with open(ut, encoding='utf-8-sig', newline='') as f:
                    sorok = f.read().split('\n')
                i = 0
                while i < len(sorok) and (not sorok[i].rstrip('\r') or sorok[i].startswith('#')):
                    i += 1
                fej = sorok[i].rstrip('\r').split('\t') if i < len(sorok) else []
                for o in [kulcs_oszlop] + [o for o, _j in self.oszlopok(nev)]:
                    if o not in fej:
                        raise Hiba('%s tanú: nincs `%s` oszlop: %s' % (nev, o, ut))
                k = fej.index(kulcs_oszlop)
                fejek[ut] = fej
                for s in sorok[i + 1:]:
                    m = s.split('\t', k + 1)        # a sor csak a lekérdezett `hely`-nél bomlik teljesen
                    if k >= len(m):
                        continue
                    kulcsok = m[k].rstrip('\r')
                    # a Macula `karoli` oszlopa `;`-vel tagolt lista: minden tagja kulcs
                    for kulcs in set(kulcsok.split(';')) if kulcs_oszlop == 'karoli' else (kulcsok,):
                        index[kulcs].append((ut, s))
            self._index[nev] = (index, fejek)
        return self._index[nev]

    def _macula_gorog_strong(self, bontott):
        """A Macula görög Strongjai a javítósegéden át (F240 L1). Az ismert hibás címke nem tanúság; a javított sem, mert a
        javítósorok az LXX_OS-re támaszkodnak, tehát az LXX-tanútól nem függetlenek."""
        if self._lxx_jav is None:
            ut = os.path.join(GYOKER, 'eszkozok')
            if ut not in sys.path:
                sys.path.insert(0, ut)
            import lxx_strong_javitas as LXJ
            try:
                self._lxx_jav = LXJ, LXJ.javitasok(self.gyoker)
            except FileNotFoundError as e:
                raise Hiba('a Macula görög Strongjának javítótáblája nem olvasható: %s' % e)
        LXJ, jt = self._lxx_jav
        ki = []
        for fej, m in bontott:
            d = dict(zip(fej, m))
            strong, javitva = LXJ.javit(d.get('gorog_lxx', ''), d.get('gorog_strong', ''), jt)
            if not javitva:
                ki.append(strong)
        return ki

    def regi_sorok(self):
        """A `regi_listak.tsv` változatlan listáinak `dontes=csere` sorai (`REGI_AZONOSSAG` szerint)."""
        if self._regi is None:
            self._regi = set()
            bajtok = fajl_bajtok(os.path.join(self.gyoker, *REGI_LISTAK_UT.split('/')))
            for r in tsv_sorok(bajtok, ('fajl', 'sha1', 'megjegyzes'), REGI_LISTAK_UT) if bajtok is not None else ():
                if (r['fajl'], r['sha1']) not in ZART_REGI_LISTAK:
                    raise Hiba('%s %d. sor: a felsorolás zárt, új lista nem vehető fel: %s'
                               % (os.path.basename(REGI_LISTAK_UT), r['_sor'], r['fajl']))
                lista = fajl_bajtok(os.path.join(self.gyoker, *r['fajl'].split('/')))
                if lista is None or hashlib.sha1(_lf(lista)).hexdigest() != r['sha1']:
                    continue
                t = Tabla(r['fajl'], _lf(lista))
                self._regi |= {tuple(t.cella(i, o) for o in REGI_AZONOSSAG) for i in t.adat_sorok()
                               if t.cella(i, 'dontes') == 'csere'}
        return self._regi

    def gorog_parok(self, strong):
        """[(hely, leírás, héber alakok, biztos-e)]: a görög szó összes Macula-párja; nem biztos, ha a görög alak több
        Strong-számé lehet. A Strong nélküli Macula-sor görög szavát az
        LXX_OS azonosítja (ugyanazon vers azonos alakja, ennek híján az alak bármely Strongja). Ha az LXX_OS a versben a
        szót Strong-szám nélkül hozza (pl. Ruth 1:20 πικράν ~ „Πικρά”), vagy az alak az LXX_OS-ben sehol nincs meg, a görög
        szó rokon alakja (közös tő a Strong lemmáival) nem biztos párként szintén pár. A héber alak: szótő, morféma és az egész szó."""
        if self._parok is None:
            ut = os.path.join(GYOKER, 'eszkozok')
            if ut not in sys.path:
                sys.path.insert(0, ut)
            import lxx_strong_javitas as LXJ
            konk = os.path.join(self.gyoker, 'konkordancia')
            try:
                jt = LXJ.javitasok(self.gyoker)
            except FileNotFoundError as e:
                raise Hiba('a Macula görög Strongjának javítótáblája nem olvasható: %s' % e)
            vers = LXJ.lxx_os_index(konk)[0]
            if not vers:
                raise Hiba('a régi alak keresése: nincs LXX_OS-tábla')
            alak_strong, lemmak = collections.defaultdict(set), collections.defaultdict(set)
            for alakok in vers.values():
                for alak, c in alakok.items():
                    alak_strong[alak] |= {s for s, _l in c if s}
                    for s, lem in c:
                        if s:
                            lemmak[s].add(LXJ.alak_norm(lem))
            if os.path.isfile(os.path.join(konk, 'Strong_szotar.tsv')):
                for s, szt in LXJ.strong_szotar(konk).items():
                    lemmak[s].update(LXJ.alak_norm(x) for x in szt.split(','))
            egesz, parok = collections.defaultdict(str), collections.defaultdict(list)
            strongtalan = []
            for r, g, _jav in LXJ.macula_tokenek(konk, jt):
                egesz[r['karoli'], r['ref']] += r['szo']
                strongok = {g} if g else set()
                if not r['gorog_strong'] and r['gorog_lxx']:
                    alak = LXJ.alak_norm(r['gorog_lxx'])
                    bejegyzes = vers.get(r['karoli'], {}).get(alak, ())
                    strongok = {s for s, _l in bejegyzes if s} or alak_strong[alak]
                    if not bejegyzes and not strongok:          # az alak az LXX_OS-ben sehol nincs meg
                        strongtalan.append((alak, alak, strongok,
                                            (r['karoli'], r['ref'], r['gorog_lxx'], r['lemma'], r['szo'])))
                    for s, lem in bejegyzes:
                        if not s:
                            strongtalan.append((alak, LXJ.alak_norm(lem), strongok,
                                                (r['karoli'], r['ref'], r['gorog_lxx'], r['lemma'], r['szo'])))
                for s in strongok:
                    parok[s].append((r['karoli'], r['ref'], r['gorog_lxx'], r['lemma'], r['szo'], len(strongok) == 1))
            if not egesz:
                raise Hiba('a régi alak keresése: nincs Macula-tábla')
            self._parok = parok, egesz, lemmak, strongtalan
        parok, egesz, lemmak, strongtalan = self._parok
        sajat_lemmak = {x for x in lemmak.get(strong, ()) if x}
        rokon = [p + (False,) for alak, lem, strongok, p in strongtalan
                 if strong not in strongok and (_rokon_gorog(alak, sajat_lemmak) or _rokon_gorog(lem, sajat_lemmak))]
        return [(k, '%s, %s ~ %s' % (ref, lemma, gorog), (lemma, szo, egesz[k, ref]), biztos)
                for k, ref, gorog, lemma, szo, biztos in itertools.chain(parok.get(strong, ()), rokon)]

    def vers_strongok(self, nev, hely):
        """A `tsv` tanú `strong` oszlopának számai a `hely` versében."""
        if nev not in self.tanuk:
            return set()
        index, fejek = self._tsv_index(nev)
        return {x for ut, s in index.get(hely, ()) for x in s.rstrip('\r').split('\t')[fejek[ut].index('strong')].split('+')}

    def igehely_letezik(self, hely):
        """Igaz, ha a hely bármelyik verskulcsú tanútáblában áll."""
        return any(self._tsv_index(nev)[0].get(hely) for nev in HEBER_TANUK + ('KAROLI', 'TAGNT') if nev in self.tanuk)

    def idezet_megvan(self, nev, hely, idezet, csak=None):
        """Az idézet gépi megkeresése a tanú fájljában a `hely` alatt; bármi hiányzik: False (hibára zár). `csak`: a
        `tsv` tanúnak csak ezekben az oszlopaiban."""
        keresett = _norm(idezet)
        if len(keresett) < 2:
            return False
        t = self.tanuk[nev]
        if t['tipus'] == 'tsv':
            index, fejek = self._tsv_index(nev)
            sorok = index.get(hely)
            if not sorok:
                return False
            bontott = [(fejek[ut], s.rstrip('\r').split('\t')) for ut, s in sorok]
            for oszlop, jelolo in self.oszlopok(nev):
                if csak is not None and oszlop not in csak:
                    continue
                cellak = [m[fej.index(oszlop)] for fej, m in bontott if fej.index(oszlop) < len(m)]
                if oszlop == 'gorog_strong' and t['csalad'] == 'macula':
                    cellak = self._macula_gorog_strong(bontott)
                if jelolo == '=':
                    # az összetett Strong-cella (`G2532+G1473`) minden tagja teljes cella
                    talalt = any(keresett in [_norm(c)] + [_norm(x) for x in c.split('+')] for c in cellak)
                elif jelolo == '+':
                    talalt = keresett in _norm(''.join(cellak))
                else:
                    talalt = any(keresett in _norm(c) for c in cellak)
                if talalt:
                    return True
            return False
        if t['tipus'] == 'mappa':
            # a `hely` puszta fájlnév (nincs meghajtó, perjel, `..`), és a feloldott út a tanúmappán belül marad
            if not _MAPPA_HELY_RX.fullmatch(hely) or '..' in hely:
                return False
            if nev == ARCHIVUM_TANU and self.archivum_lista is not None:
                if hely not in self.archivum_lista:
                    return False
                self.kihagyott.add((hely, keresett))
                return True
            mappa = os.path.realpath(self.mappa_ut(nev))
            fajl = os.path.realpath(os.path.join(mappa, hely))
            try:
                belul = os.path.commonpath([os.path.normcase(mappa), os.path.normcase(fajl)]) == os.path.normcase(mappa)
            except ValueError:
                belul = False
            if not belul or not os.path.isfile(fajl):
                return False
            try:
                adat = json.loads(fajl_bajtok(fajl).decode('utf-8'))
            except ValueError:
                return False
            mezo, ertekek, mezok = mappa_szuro(t['idezet_oszlopok'])
            cikkek = [x for x in (adat if isinstance(adat, list) else [adat])
                      if isinstance(x, dict) and x.get(mezo) in ertekek]
            return any(keresett in _norm(_CIMKE_RX.sub('', s)) for s in _szovegertekek(cikkek, mezok))
        return False


def tanu_bont(mezo):
    """A tanúmező tételei [(nev, hely, itelet, idezet)]; hibás alaknál None."""
    ki = []
    for tetel in mezo.split(' ;; '):
        r = tetel.split('::', 3)
        if len(r) != 4 or not r[0] or not r[1] or r[2] not in ITELETEK or ';;' in tetel:
            return None
        ki.append(tuple(r))
    return ki


def kieses_tetel(sor, jegyzek):
    """A sor egyetlen `SEFARIA_BDB` tétele, ha a zárt listán áll (tábla, kulcs, előfordulás, cella-hash, Sefaria-fájl);
    különben None. Az előfordulást és a hash-t a `proveniencia` hordozza (a naplóban is megmarad)."""
    tetelek = tanu_bont(sor.get('tanuk') or '')
    hely = _KIESES_HELY_RX.search(sor.get('proveniencia') or '')
    if not tetelek or len(tetelek) != 1 or not hely or (sor['tabla'], sor['mezo']) not in KIESES_MEZOK:
        return None
    nev, fajl, itelet, _idezet = tetelek[0]
    if nev != ARCHIVUM_TANU or itelet != 'igazol' or \
            (sor['tabla'], sor['kulcs'], hely[1], hely[2], fajl) not in jegyzek.kieses_lista():
        return None
    if (sor.get('elofordulas') or hely[1]) != hely[1] or (sor.get('cella_hash') or hely[2]) != hely[2]:
        return None
    return tetelek[0]


def csak_jelet_szur(regi, uj):
    """Igaz, ha az `uj` a `regi` + „[…]” jel(ek), legfeljebb a jel melletti új szóközzel: semmi nem tűnik el vagy cserélődik,
    és szó nem vágódik ketté."""
    a, b = (re.findall(r'\[…\]|.', s, re.S) for s in (regi, uj))
    if uj.count('[…]') <= regi.count('[…]') or \
            re.findall(r'\w+', regi.replace('[…]', ' ')) != re.findall(r'\w+', uj.replace('[…]', ' ')):
        return False
    elert = {0}                         # a `regi` hány egysége fogyott el az `uj` eddigi egységei alatt
    for j, x in enumerate(b):
        uj_lehet = x == '[…]' or x.isspace() and '[…]' in b[max(j - 1, 0):j] + b[j + 1:j + 2]
        elert = {i for i in elert if uj_lehet} | {i + 1 for i in elert if i < len(a) and a[i] == x}
    return len(a) in elert


def _idegen_szavak(szoveg):
    """Az arab, szír és etióp szavak mellékjel nélkül."""
    s = ''.join(c for c in unicodedata.normalize('NFKD', szoveg) if unicodedata.category(c)[0] not in 'MC')
    return [w for w in re.findall(r'[^\W\d_]+', s) if _KIESES_IRAS_RX.match(w)]


def kieses_hely_baj(sor, idezet, szoveg, p):
    """A listás sor helyfüggő próbája: az idézet legalább annyi, a cellából azon a helyen hiányzó szót mutat, ahány jel
    bekerül. A hely a `regi` két szomszédos (nem arab, szír, etióp) szava közti rész. `szoveg`: a cella a csere előtt,
    `p`: a `regi` helye benne."""
    q = p + len(sor['regi'])
    szavak = [m for m in _KIESES_SZO_RX.finditer(szoveg) if not _idegen_szavak(m[0])]
    a = max((m.end() for m in szavak if m.end() <= p), default=0)
    b = min((m.start() for m in szavak if m.start() >= q), default=len(szoveg))
    van = set(_idegen_szavak(szoveg[a:b]))
    hiany = [w for w in _idegen_szavak(idezet) if w not in van]
    kell = sor['uj'].count('[…]') - sor['regi'].count('[…]')
    if len(hiany) < kell:
        return 'kieses_jel: az idézet %d hiányzó arab/szír/etióp szót mutat, a csere %d jelet ír be' % (len(hiany), kell)
    return None


def _engedely_kulcs(sor):
    """A sor azonosító mezői; az `indok` és a `proveniencia` döntésszáma egységesen `DT`, minden más betűre áll."""
    return tuple(_ENGEDELY_DONTES_RX.sub('DT', sor[o]) if o in ('indok', 'proveniencia') and sor.get(o) is not None
                 else sor.get(o) for o in ENGEDELY_AZONOSSAG)


def engedely_lenyomat(bajtok):
    """Az engedélylista lenyomata a `#` sorok és a döntésszám nélkül: a számkiosztás a main-en a helyőrzőt (`DT-F…`) a
    végleges számra írja át a listában, a lánc naplójában nem; ettől a lista ugyanaz marad."""
    sorok = [x for x in _lf(bajtok).decode('utf-8').split('\n') if x and not x.startswith('#')]
    return hashlib.sha1(_ENGEDELY_DONTES_RX.sub('DT', '\n'.join(sorok)).encode('utf-8')).hexdigest()


def engedely_tetel(sor, jegyzek):
    """A sor egyetlen tanútétele, ha a sor azonosan áll egy rögzített engedélylistán (DT-F241dkz); különben None. Az `indok`
    és a `proveniencia` döntésszáma nem számít: a számkiosztás a listát átírja, a lánc naplóját nem. A naplósorra is áll: az
    előfordulást és a cella-hash-t a `proveniencia` hordozza."""
    if (sor['tabla'], sor['mezo']) not in ENGEDELY_MEZOK or \
            _engedely_kulcs(sor) not in jegyzek.engedely_sorok():
        return None
    hely, tetelek = _KIESES_HELY_RX.search(sor['proveniencia']), tanu_bont(sor['tanuk'])
    if not hely or not tetelek or len(tetelek) != 1:
        return None
    if (sor.get('elofordulas') or hely[1]) != hely[1] or (sor.get('cella_hash') or hely[2]) != hely[2]:
        return None
    return tetelek[0]


def _egysegek(szoveg):
    """A héber szavak (pontozással, NFC) sorban; az arab, szír, etióp szó és a „[…]” egyaránt egy-egy `[…]`."""
    ki = []
    for m in re.finditer(r'\[…\]|' + _KIESES_SZO_RX.pattern, unicodedata.normalize('NFD', szoveg)):
        if m[0] == '[…]' or _KIESES_IRAS_RX.match(m[0]):
            ki.append('[…]')
        elif re.search('[\u05d0-\u05ea]', m[0]):
            ki.append(unicodedata.normalize('NFC', m[0]))
    return ki


def jeltorles(regi, uj):
    """Igaz, ha a csere csak „[…]” jelet (és a melletti szóközt) vesz ki."""
    return csak_jelet_szur(uj, regi)


def csak_potol(regi, uj):
    """Igaz, ha az `uj` a `regi` minden jelét sorban megtartja (szóköz nélkül mérve), és több nála."""
    a, b = _norm(regi), _norm(uj)
    jelek = iter(b)
    return len(b) > len(a) and all(c in jelek for c in a)


def potlas_itelet(sor, tetel, jegyzek):
    """(elfogadva, ok) a Thayer-pótlás listás sorára (DT-F241dmi): az idézet a szócikk nyers szövege (`THAYER.lexikon_szoveg`)."""
    _nev, hely, itelet, idezet = tetel
    k = kulcs_bont(sor['kulcs'])
    if itelet != 'igazol' or hely != k.get('strong') or tabla_csalad(sor['tabla'], sor['kulcs']) != 'thayer':
        return False, 'nev_engedely: a %s csak a saját Thayer-szócikkében igazoló tanú' % LEXIKON_TANU
    if not _ENGEDELY_DONTES_RX.search(sor['indok']):
        return False, 'nev_engedely: az `indok`-ban nincs döntésszám'
    if len(_norm(idezet)) < 2 or _norm(idezet) not in _norm(THAYER.lexikon_szoveg(jegyzek.gyoker, hely)):
        return False, 'idezet_nincs_meg: %s %s' % (LEXIKON_TANU, hely)
    if not csak_potol(sor['regi'], sor['uj']):
        return False, 'nev_engedely: a pótlás a régi szövegből elvesz vagy átír'
    if sor['mezo'] == 'modell':
        if not (sor['uj'].startswith(sor['regi']) and _POTLAS_MODELL_RX.fullmatch(sor['uj'][len(sor['regi']):])):
            return False, 'nev_engedely: a `modell` csak a kiegészítő modell nevével bővülhet'
    elif sor['tabla'] == THAYER.SZAKASZOK:
        if _norm(sor['uj']) != _norm(idezet):
            return False, 'nev_engedely: az új angol alak nem a nyers lexikoné'
    else:
        uj_jelek = collections.Counter(_POTLAS_JEL_RX.findall(sor['uj'])) - collections.Counter(_POTLAS_JEL_RX.findall(sor['regi']))
        if set(uj_jelek) - set(_POTLAS_JEL_RX.findall(idezet)):
            return False, 'nev_engedely: a magyar pótlás száma, görög vagy héber szava nincs az idézetben'
    return True, 'rendben'


def potlas_hely_baj(sor, allapot):
    """A magyar pótlás angol párja (`angol_par=„…”`) a mai angol szakaszban pontosan egyszer áll-e; angol sornál None."""
    if sor['tabla'] != FORDITASOK:
        return None
    k = kulcs_bont(sor['kulcs'])
    par, sz = _ENGEDELY_PAR_RX.findall(sor['indok']), re.fullmatch('sz([0-9]+)', k.get('jelentes_szam', ''))
    if len(par) != 1 or not sz:
        return 'nev_engedely: a magyar pótláshoz `sz<n>` cella és egyetlen `angol_par=„…”` kell'
    t = allapot.tablak.tabla(THAYER.SZAKASZOK)
    angol = [t.cella(i, 'szoveg') for i in t.keres_mind(dict(strong=k['strong'], sorszam=sz[1]))]
    if sum(x.count(par[0]) for x in angol) != 1:
        return 'nev_engedely: az angol pár nem áll egyszer a mai angol szakaszban: %s' % par[0]
    return None


def engedely_itelet(sor, tetel, jegyzek):
    """(elfogadva, ok) a listás sorra: az idézet megvan a tanúban, és a benne álló héber szavak meg idegen írású szavak sora
    pontosan az `uj` alaké. Jel törlésénél az idézet a nyelvnevet is mutatja, tehát ép, folytonos mondat."""
    nev, hely, itelet, idezet = tetel
    if nev == LEXIKON_TANU:
        return potlas_itelet(sor, tetel, jegyzek)
    if sor['tabla'] == THAYER.SZAKASZOK or sor['mezo'] == 'modell':
        return False, 'nev_engedely: a Thayer-szakasz és a `modell` tanúja csak a %s lehet' % LEXIKON_TANU
    if itelet != 'igazol' or nev not in (ARCHIVUM_TANU, DICT_BDB):
        return False, 'nev_engedely: a tanú csak igazoló %s vagy %s lehet' % (ARCHIVUM_TANU, DICT_BDB)
    if not _ENGEDELY_DONTES_RX.search(sor['indok']):
        return False, 'nev_engedely: az `indok`-ban nincs döntésszám'
    torol = jeltorles(sor['regi'], sor['uj'])
    if nev == DICT_BDB:
        strong = kulcs_bont(sor['kulcs']).get('strong')
        if not torol or hely != strong:
            return False, 'nev_engedely: a %s csak a saját szócikkében, jel törléséhez tanú' % DICT_BDB
        if len(_norm(idezet)) < 2 or _norm(idezet) not in _norm(jegyzek.dict_bdb(strong)):
            return False, 'idezet_nincs_meg: %s %s' % (nev, hely)
    elif not jegyzek.idezet_megvan(nev, hely, idezet):
        return False, 'idezet_nincs_meg: %s %s' % (nev, hely)
    if _egysegek(sor['uj']) != _egysegek(idezet):
        return False, 'nev_engedely: az új alak szósora (%s) nem az idézeté (%s)' % (
            ' '.join(_egysegek(sor['uj'])) or '-', ' '.join(_egysegek(idezet)) or '-')
    if torol:
        nyelv = [n for n in ENGEDELY_NYELV if re.search(r'\b%s\b' % n, idezet)]
        if len(nyelv) != 1 or not re.search(r'\b%s\b[^\w]*\w' % nyelv[0], idezet):
            return False, 'nev_engedely: az idézet nem mutatja a nyelvnevet és a folytatását'
        if not re.search(r'\b(?:%s|%s)' % (ENGEDELY_NYELV[nyelv[0]], nyelv[0]), sor['regi']):
            return False, 'nev_engedely: a jel nem a(z) %s nyelvnév mellett áll' % nyelv[0]
    elif not _egysegek(sor['uj']):
        return False, 'nev_engedely: a csere nem jelet töröl, és héber szót vagy jelet sem ír'
    return True, 'rendben'


def engedely_hely_baj(sor, tetel, allapot, jegyzek):
    """A beíráskori, az állapottól függő próba, vagy None. DictBDB-tanúnál a szónak nincs Sefaria-szócikke. A magyar jel
    törlésénél az angol pár (`angol_par=„…”` az `indok`-ban) a mai angol szakaszban pontosan egyszer, jel nélkül áll, és
    ugyanazt a nyelvnevet mutatja, mint az idézet."""
    if tetel[0] == LEXIKON_TANU:
        return potlas_hely_baj(sor, allapot)
    k = kulcs_bont(sor['kulcs'])
    if tetel[0] == DICT_BDB and jegyzek.sefaria_szocikk(k['strong']):
        return 'nev_engedely: a(z) %s szónak van Sefaria-szócikke, a %s ott nem elég' % (k['strong'], DICT_BDB)
    if sor['tabla'] != FORDITASOK or not jeltorles(sor['regi'], sor['uj']):
        return None
    par, sz = _ENGEDELY_PAR_RX.findall(sor['indok']), re.fullmatch('teljes|sz([0-9]+)', k.get('jelentes_szam', ''))
    if len(par) != 1 or not sz:
        return 'nev_engedely: a magyar jel törléséhez `sz<n>` vagy `teljes` cella és egyetlen `angol_par=„…”` kell'
    t = allapot.tablak.tabla(ATEMELT.SZAKASZOK)
    hely = dict(strong=k['strong'], **({'sorszam': sz[1]} if sz[1] else {}))         # `teljes`: a szó minden szakasza együtt
    angol = [t.cella(i, 'szoveg') for i in t.keres_mind(hely)]
    nyelv = [n for n in ENGEDELY_NYELV if n in tetel[3]]
    if sum(x.count(par[0]) for x in angol) != 1 or '[…]' in par[0] or nyelv != [n for n in ENGEDELY_NYELV if n in par[0]]:
        return 'nev_engedely: az angol pár nem áll jel nélkül, egyszer a mai angol szakaszban: %s' % par[0]
    return None


def tanu_itelet(sor, jegyzek, gyoker):
    """(elfogadva, ok-szöveg). Az ok-szöveg első szava az okkód (`OKKODOK`), elfogadásnál 'rendben'."""
    if (sor['tabla'], sor['mezo']) == (LSJ_TABLA, LSJ_MEZO):
        tiltott = sorted(set(kulcs_bont(sor['kulcs']).values()) & set(LSJ_NEM_JO))
        if tiltott:
            return False, 'mert_vak: a %s saját vak ítélete nem „jó”: semmilyen úton nem írható be' % ', '.join(tiltott)
    mezo = sor.get('tanuk') or ''
    if not mezo.strip():
        return False, 'tanu_nelkul'
    szabaly = ALAKI.szabaly_neve(mezo)
    if szabaly is not None:
        # tanú nélküli alaki csere: a zárt listán áll-e; magát a cserét a `lep` számolja újra a cella szövegéből
        if szabaly not in ALAKI.SZABALYOK:
            return False, 'alaki_ismeretlen: %s' % mezo[:80]
        if not ALAKI.hatokorben(szabaly, sor):
            return False, 'alaki_hatokor: %s %s' % (sor['tabla'], sor['mezo'])
        return True, 'rendben'
    if mezo.startswith(ATEMELT.JEL):
        return atemelt_itelet(sor, jegyzek, gyoker)
    tetelek = tanu_bont(mezo)
    if tetelek is None:
        return False, 'alak_hibas: %s' % mezo[:80]
    nevre = engedely_tetel(sor, jegyzek)
    if nevre:                           # név szerinti engedély: egy tanú elég, de a cserét a gép az idézethez méri
        return engedely_itelet(sor, nevre, jegyzek)
    for nev, _h, _i, _q in tetelek:
        if jegyzek.tetel_tanuja(nev)[0] is None:
            return False, 'tanu_ismeretlen: %s' % nev
    for nev, hely, itelet, _q in tetelek:
        if itelet == 'cafol':
            return False, 'ellentmondo: %s %s cáfol' % (nev, hely)
    listas = kieses_tetel(sor, jegyzek)
    if listas:                          # egy tanú elég, de a csere tartalmát és az idézetet a gép méri
        if not csak_jelet_szur(sor['regi'], sor['uj']):
            return False, 'kieses_jel: a csere nem csak „[…]” jelet ír be'
        if not _idegen_szavak(listas[3]):
            return False, 'kieses_jel: az idézet nem mutat arab, szír vagy etióp szót'
        if not jegyzek.idezet_megvan(listas[0], listas[1], listas[3]):
            return False, 'idezet_nincs_meg: %s %s' % (listas[0], listas[1])
        return True, 'rendben'
    sajat = tabla_csalad(sor['tabla'], sor['kulcs'])
    szamit, magaban = [], False
    for nev, hely, itelet, idezet in tetelek:
        t, arany = jegyzek.tetel_tanuja(nev)
        if itelet == 'igazol' and t['fajta'] != 'szkennelt' and \
                (t['csalad'] != sajat or jegyzek.lsj_kivetel(t, sor)) and \
                not jegyzek.sajat_tabla(t['nev'], sor['tabla']):
            if t.get('mert'):
                baj = jegyzek.mert_baj(t, hely, arany, sor)
                if baj:
                    return False, baj
                magaban = magaban or t['magaban'] == 'igen'
            szamit.append((t['nev'], hely, idezet, t))
    csaladok = {t['csalad'] for _n, _h, _q, t in szamit}
    if not csaladok:
        return False, 'tanu_nelkul: nincs számító igazolás'
    if not magaban:                     # magában elég mért tanú (a szerkesztő kimondott szavára) kiváltja a két tanút
        if len(csaladok) < 2:
            return False, 'egytanus: %s' % ', '.join(sorted(csaladok))
        # két tétel akkor független, ha a jegyzékbeli és a közös szöveg szerinti családjuk is más
        parok = {(t['csalad'], jegyzek.kozos_csalad(n, h, q)) for n, h, q, t in szamit}
        if not any(a[0] != b[0] and a[1] != b[1] for a in parok for b in parok):
            return False, 'egytanus: közös szöveg: %s' % ', '.join(sorted({k for _c, k in parok}))
        if not any(t['fajta'] == 'szerkesztett' for _n, _h, _q, t in szamit):
            return False, 'nincs_szerkesztett: %s' % ', '.join(sorted(csaladok))
    for nev, hely, idezet, _t in szamit:
        if not jegyzek.idezet_megvan(nev, hely, idezet):
            return False, 'idezet_nincs_meg: %s %s' % (nev, hely)
    return True, 'rendben'


_HEBER_JEL_RX = re.compile('[\u0590-\u05bd\u05bf\u05c1-\u05c7\u05d0-\u05ea\u034f\ufb1d-\ufb4f]')   # szó belsejében
_HEBER_SZO_RX = re.compile('[\u05d0-\u05ea][\u0590-\u05bd\u05bf\u05c1-\u05c7\u05d0-\u05ea\u034f]*')


def _heber_szavak(s):
    """A héber szavak összevethető alakban: ékezet (te'amim, meteg) nélkül, a vav holamja egységesen; pontozással."""
    s = unicodedata.normalize('NFD', s)
    s = re.sub('[\u0591-\u05af\u05bd\u05c4\u05c5\u034f]', '', s).replace('\u05ba', '\u05b9').replace('\u05b9\u05d5', '\u05d5\u05b9')
    return _HEBER_SZO_RX.findall(s)


def _massalhangzok(s):
    return re.sub('[^\u05d0-\u05ea]', '', s)


def _szohatarig(szoveg, a, b):
    """A [a, b) rész a szélein álló héber szavak határáig kiterjesztve."""
    while a > 0 and _HEBER_JEL_RX.match(szoveg[a - 1]):
        a -= 1
    while b < len(szoveg) and _HEBER_JEL_RX.match(szoveg[b]):
        b += 1
    return a, b


def _csupa_heber(s):
    return not re.search(r'[^\W_]', re.sub('[\u0590-\u05ff\ufb1d-\ufb4f]', '', s))


def _nem_biztosan_maradt(regi, uj):
    """A régi szavak közül azok, amelyek nem minden leghosszabb közös részsorozatban állnak benne: ami csak egy másik
    helyre írva marad meg (`A, B` -> `X, B A`), az is eltűntnek számít."""
    def hosszak(a, b):                      # [i][j]: az a[:i] és a b[:j] leghosszabb közös részsorozata
        t = [[0] * (len(b) + 1)]
        for x in a:
            sor = [0]
            for j, y in enumerate(b):
                sor.append(t[-1][j] + 1 if x == y else max(sor[j], t[-1][j + 1]))
            t.append(sor)
        return t
    n, m = len(regi), len(uj)
    elol, hatul = hosszak(regi, uj), hosszak(regi[::-1], uj[::-1])
    return [x for i, x in enumerate(regi)
            if max(elol[i][j] + hatul[n - 1 - i][m - j] for j in range(m + 1)) == elol[n][m]]


def valtozo_heber(szoveg, poz, regi, uj):
    """(a cserével eltűnő héber szavak, egyben keresendő szósor vagy ''): a régi és az új cella összevetéséből, szóhatárig
    kiterjesztve, tehát a `regi` szűkítése (részszó) és bővítése (változatlan szomszéd, latin környezet) nem számít.
    A szósor: puszta átrendezésnél az átrendezett szavak, különben a csupa héber, több szavas (vagy szót nem változtató)
    régi rész."""
    uj_szoveg = szoveg[:poz] + uj + szoveg[poz + len(regi):]
    a1, b1 = _szohatarig(szoveg, poz, poz + len(regi))
    a2, b2 = _szohatarig(uj_szoveg, poz, poz + len(uj))
    a, utana = min(a1, a2), min(len(szoveg) - b1, len(uj_szoveg) - b2)
    regi_resz = szoveg[a:len(szoveg) - utana]
    r, u = _heber_szavak(regi_resz), _heber_szavak(uj_szoveg[a:len(uj_szoveg) - utana])
    if r != u and sorted(r) == sorted(u):
        while r[0] == u[0]:
            r, u = r[1:], u[1:]
        while r[-1] == u[-1]:
            r, u = r[:-1], u[:-1]
        return [], ' '.join(r)
    eltunt = _nem_biztosan_maradt(r, u)
    sor = ' '.join(r) if _csupa_heber(regi_resz) and (len(r) > 1 or not eltunt) else ''
    return list(dict.fromkeys(eltunt)), sor


def regi_alak_helyen(regi, hely, jegyzek):
    """A régi alak keresése a hely héber szövegében (TAHOT és Macula, a Strong nélküli sorok is).
    -> None: nem kereshető (a `regi` nem csupa héber, vagy a hely nincs a két táblában), különben (találat-e, leírás).
    Egy szó: szótő vagy szövegalak pontozással (pontozatlan szónál mássalhangzóval); több szó: a vers mássalhangzó-
    sorában egymás után."""
    szavak = _heber_szavak(regi)
    if not szavak or re.search(r'[^\W\d_]', re.sub('[\u0590-\u05ff\ufb1d-\ufb4f]', '', regi)) or re.search(r'\d', regi):
        return None
    van = False
    for nev, oszlopok in (('TAHOT', ('Ragozott alak', 'Szótő')), ('MACULA_HEBER', ('szo', 'lemma'))):
        if nev not in jegyzek.tanuk:
            continue
        index, fejek = jegyzek._tsv_index(nev)
        sorok = [(fejek[ut], s.rstrip('\r').split('\t')) for ut, s in index.get(hely, ())]
        van = van or bool(sorok)
        cellak = [[m[fej.index(o)] for fej, m in sorok if fej.index(o) < len(m)] for o in oszlopok]
        if len(szavak) > 1:
            if ''.join(map(_massalhangzok, szavak)) in _massalhangzok(''.join(cellak[0])):
                return True, '%s %s' % (nev, hely)
            continue
        if sorok and 'ref' in sorok[0][0]:              # a Macula morfémánként tagol: az egész szó is (`JER 29:2!7`)
            egesz = collections.defaultdict(str)
            for fej, m in sorok:
                egesz[m[fej.index('ref')]] += m[fej.index('szo')]
            cellak.append(list(egesz.values()))
        pontozatlan = szavak[0] == _massalhangzok(szavak[0])
        for c in itertools.chain(*cellak):
            for x in _heber_szavak(c):
                if szavak[0] == (_massalhangzok(x) if pontozatlan else x):
                    return True, '%s %s: %s' % (nev, hely, c)
    return (False, '') if van else None


def regi_alak_parja(r, jegyzek, szo=None):
    """A régi szó a javított görög szócikk (a kulcs `G…` értéke) Macula-párjai között: (biztos-e, a pár leírása), vagy
    None. Biztos a pár, ha a görög szó Strongja egyértelmű. `szo` nélkül az egy héber szóból álló `regi`."""
    szavak = _heber_szavak(r['regi'] if szo is None else szo)
    gorog = next((v for v in kulcs_bont(r['kulcs']).values() if re.fullmatch(r'G\d+', v)), None)
    if len(szavak) != 1 or not gorog:
        return None
    pontozatlan, ketes = szavak[0] == _massalhangzok(szavak[0]), None
    for _hely, leiras, alakok, biztos in jegyzek.gorog_parok('G%04d' % int(gorog[1:])):
        if any(szavak[0] == (_massalhangzok(x) if pontozatlan else x)
               for x in itertools.chain(*map(_heber_szavak, alakok))):
            if biztos:
                return True, leiras
            ketes = ketes or (False, leiras)
    return ketes


def atemelt_itelet(sor, jegyzek, gyoker):
    """Az `ATEMELT::<osztály>[ ;; saját tanúk]` sor ítélete (`atemelt.py`): csak a rögzített napló saját, változatlan sora."""
    if sor.get('lanc') == ATEMELT.THAYER_PROFIL.lanc:
        return thayer_itelet(sor, jegyzek, gyoker)
    osztaly, _, sajat = sor['tanuk'][len(ATEMELT.JEL):].partition(' ;; ')
    if osztaly not in ATEMELT.MEGTARTOTT + ATEMELT.IGAZOLANDO + (ATEMELT.KIESESJEL,):
        return False, 'atemelt_osztaly: ismeretlen osztály: %s' % osztaly[:40]
    if not hasattr(jegyzek, 'atemelt'):                 # futásonként egyszer: a napló hash-e soronként drága
        jegyzek.atemelt = rogzitett(gyoker)
    r = jegyzek.atemelt
    if r is None or r.hiba:
        return False, 'atemelt_nincs_rogzitve: %s' % (r.hiba if r else 'nincs jegyzék: %s' % ATEMELT.JEGYZEK_UT)
    if r.sorok.get(sor.get('azon')) != {o: sor.get(o) for o in NAPLO_OSZLOPOK}:
        return False, 'atemelt_uj_csere: a sor nem a rögzített %s napló sora' % ATEMELT.LANC
    if not ATEMELT.mezo_illik(ATEMELT.CSERE_MEZOK, sor):
        return False, 'atemelt_hatokor: %s %s' % (sor['tabla'], sor['mezo'])
    ok_osztaly = ATEMELT.ok_osztaly(sor['ok'])
    if osztaly == ATEMELT.KIESESJEL:
        if ok_osztaly != 'hivatkozas' or not ATEMELT.csak_jelet_ir(sor['regi'], sor['uj']):
            return False, 'atemelt_osztaly: a `%s` sor csak „[…]” jelet írhat be, `hivatkozas` okkal' % osztaly
    elif ok_osztaly is None or osztaly not in (ok_osztaly, 'massalhangzos') and \
            {osztaly, ok_osztaly} != {'igehely', 'hivatkozas'}:
        return False, 'atemelt_osztaly: a sor `ok` mezője (%s) nem `%s` osztályú' % (sor['ok'], osztaly)
    tetelek = tanu_bont(sajat) if sajat else []
    if tetelek is None:
        return False, 'alak_hibas: %s' % sajat[:80]
    szamit = []
    for nev, hely, itelet, idezet in tetelek:
        t = jegyzek.tetel_tanuja(nev)[0]
        if t is None:
            return False, 'tanu_ismeretlen: %s' % nev
        if itelet == 'cafol':
            return False, 'ellentmondo: %s %s cáfol' % (nev, hely)
        if itelet == 'igazol' and t['fajta'] != 'szkennelt' and not t.get('mert') and \
                t['csalad'] != tabla_csalad(sor['tabla'], sor['kulcs']) and not jegyzek.sajat_tabla(t['nev'], sor['tabla']):
            if not jegyzek.idezet_megvan(nev, hely, idezet):
                return False, 'idezet_nincs_meg: %s %s' % (nev, hely)
            szamit.append((nev, hely, idezet))
    if osztaly == 'massalhangzos':
        uj = ' '.join(ATEMELT.mssh(sor['uj']))
        if not uj or not any(n == 'SEFARIA_BDB' and ' %s ' % uj in ' %s ' % ' '.join(ATEMELT.mssh(q)) for n, _h, q in szamit):
            return False, 'atemelt_igazolas: a `massalhangzos` osztályhoz a SEFARIA_BDB idézete kell az új alakkal'
    if osztaly == ATEMELT.KIESESJEL:
        return True, 'rendben'
    regi, engedett, megjegyzes = r.torles(sor, jegyzek)     # ami a listás törlésen túl marad, a rendes szabály méri
    if engedett and regi == sor['uj']:
        return True, 'rendben'
    idegen = ATEMELT.idegen_valtozas(regi, sor['uj'], sor['tabla'])
    if ok_osztaly in ATEMELT.MEGTARTOTT and not idegen:
        return True, 'rendben'
    hiany = ATEMELT.igazolas_hianya(regi, sor['uj'], [(h, q) for _n, h, q in szamit], r.mai_cella(sor))
    if hiany:
        return False, 'atemelt_igazolas: %s: %s%s' % (', '.join(idegen) or ok_osztaly, hiany,
                                                      ' (engedélylista: %s)' % megjegyzes if megjegyzes else '')
    return True, 'rendben'


def thayer_rogzitett(jegyzek, gyoker):
    """A `thayer` lánc rögzített naplója, futásonként egyszer olvasva."""
    if not hasattr(jegyzek, 'atemelt_thayer'):
        jegyzek.atemelt_thayer = rogzitett(gyoker, ATEMELT.THAYER_PROFIL)
    return jegyzek.atemelt_thayer


def thayer_itelet(sor, jegyzek, gyoker):
    """A `thayer` lánc `ATEMELT::<osztály>[ ;; saját tanúk]` sorának ítélete (`atemelt_thayer.py`). A naplósor csak a rögzített
    napló saját, változatlan sora lehet. A csere-fájl sora (nincs `azon`-ja) csak az első felvételkor megy tovább, amikor a
    lenyomat már rögzített, de a napló még nincs meg; az egész előállított naplót az `ellenoriz_eredmeny` méri a lenyomathoz."""
    profil = ATEMELT.THAYER_PROFIL
    osztaly, _, sajat = sor['tanuk'][len(ATEMELT.JEL):].partition(' ;; ')
    r = thayer_rogzitett(jegyzek, gyoker)
    if r is None or r.hiba and not (r.felvetel and 'azon' not in sor):
        return False, 'atemelt_nincs_rogzitve: %s' % (r.hiba if r else 'nincs `%s` sor: %s' % (profil.lanc, ATEMELT.JEGYZEK_UT))
    if not r.felvetel and r.sorok.get(sor.get('azon')) != {o: sor.get(o) for o in NAPLO_OSZLOPOK}:
        return False, 'atemelt_uj_csere: a sor nem a rögzített %s napló sora' % profil.lanc
    if not ATEMELT.mezo_illik(profil.csere_mezok, sor):
        return False, 'atemelt_hatokor: %s %s' % (sor['tabla'], sor['mezo'])
    tetelek = tanu_bont(sajat) if sajat else []
    if tetelek is None or sor['tanuk'].endswith(' ;; '):
        return False, 'alak_hibas: %s' % sajat[:80]
    for nev, hely, itelet, idezet in tetelek:
        t = jegyzek.tetel_tanuja(nev)[0]
        if t is None:
            return False, 'tanu_ismeretlen: %s' % nev
        if itelet == 'cafol':
            return False, 'ellentmondo: %s %s cáfol' % (nev, hely)
        if t.get('mert') or t['fajta'] == 'szkennelt' or not jegyzek.idezet_megvan(nev, hely, idezet):
            return False, 'idezet_nincs_meg: %s %s' % (nev, hely)
    baj = THAYER.tartalom_baj(osztaly, sor['tabla'], kulcs_bont(sor['kulcs']), sor['ok'], sor['regi'], sor['uj'],
                              [(n, h, q) for n, h, _i, q in tetelek], r.mai_cella(sor),
                              lambda hely: jegyzek.vers_strongok('MACULA_GOROG', hely),
                              lambda strong: THAYER.nyers_szocikk(gyoker, strong))
    return (False, 'atemelt_osztaly: %s' % baj) if baj else (True, 'rendben')


def atemelt_szel(lanc, tanuk, szoveg, p, regi, uj):
    """Az átemelt csere hibája a cella szövegében, vagy None: összeolvadó vagy kettéváló szél (`atemelt.szel_baj`), a `thayer`
    láncnál az osztály helyi szabálya is (`atemelt_thayer.hely_baj`)."""
    if lanc == ATEMELT.THAYER_PROFIL.lanc:
        osztaly = tanuk[len(ATEMELT.JEL):].partition(' ;; ')[0]
        baj = THAYER.hely_baj(osztaly, szoveg, p, regi, uj)
        if baj or THAYER.folytatas_jele(osztaly, szoveg, p):
            return baj
    return ATEMELT.szel_baj(szoveg[max(0, p - 80):p], regi, uj, szoveg[p + len(regi):p + len(regi) + 80])


def proba_kell(r, jegyzek):
    """Tartalmi cserénél kötelező a régi alak próbája; csak a `regi_listak.tsv` zárt listáinak soraihoz nem kell. Az alaki
    sort a kapu maga számolja újra a cella szövegéből (`alaki_nem_szabaly`), ezért ahhoz sem."""
    if 'regi_proba' in r:
        return True
    return ALAKI.szabaly_neve(r['tanuk']) is None and tuple(r[o] for o in REGI_AZONOSSAG) not in jegyzek.regi_sorok()


def kezi_itelet_baj(kezi):
    """A `kezi: <ki> | <ÉÉÉÉ-HH-NN> | <miért>` ítélet hibája, vagy None: betűt tartalmazó név, valós (nem jövőbeli)
    naptári dátum, legalább három különböző szavas indok."""
    m = re.fullmatch(r'kezi:([^|]*)\|([^|]*)\|([^|]*)', kezi)
    if not m:
        return 'a kézi ítélet alakja: kezi: <ki> | <ÉÉÉÉ-HH-NN> | <miért>'
    ki, mikor, miert = (x.strip() for x in m.groups())
    if not re.search(r'[^\W\d_]', ki):
        return 'a kézi ítéletből hiányzik a név'
    try:
        nap = datetime.datetime.strptime(mikor, '%Y-%m-%d').date() if re.fullmatch(r'\d{4}-\d\d-\d\d', mikor) else None
    except ValueError:
        nap = None
    if nap is None or not KEZI_ELSO_NAP <= nap <= datetime.date.today() + datetime.timedelta(days=1):
        return 'a kézi ítélet dátuma nem valós nap: %s' % mikor
    if len({x.lower() for x in re.findall(r'[^\W\d_]{2,}', miert)}) < KEZI_INDOK_SZO:
        return 'a kézi ítélet indoka legalább %d szó' % KEZI_INDOK_SZO
    return None


def proba_bont(r, jegyzek):
    """(az elutasítás oka vagy None, (helyek, a keresés mezője, kézi ítélet) vagy None): a `regi_proba` mező a cella
    szövege nélkül is eldönthető része. Alakja: `<eredmény>::<hely; hely>::<gepi | nem_keresheto: ok>`, kézi ítéletnél a
    végén `::kezi: <ki> | <dátum> | <miért>`. (None, None): próba nem kell."""
    if not proba_kell(r, jegyzek):
        return None, None
    mezo = (r.get('regi_proba') or '').strip()
    if ALAKI.szabaly_neve(r['tanuk']) is not None and mezo in ('', '-'):
        return None, None                               # vegyes lista alaki sora: a gép számolja újra
    if not mezo:
        return 'regi_proba_hianyzik: a régi alak próbája kötelező (eredmény::helyek::keresés)', None
    reszek = [x.strip() for x in mezo.split('::')]
    kezi = reszek.pop() if len(reszek) == 4 else ''
    if len(reszek) != 3 or reszek[0] not in PROBA_EREDMENYEK or kezi and reszek[0] != 'nem_eldontheto' or \
            not (reszek[2] == 'gepi' or re.fullmatch(r'nem_keresheto: *\S.*', reszek[2])):
        return 'regi_proba_alak: %s' % mezo[:80], None
    baj = kezi_itelet_baj(kezi) if kezi else None
    if baj:
        return 'regi_proba_alak: %s' % baj, None
    helyek = [x.strip() for x in reszek[1].split(';')]
    if not all(helyek) or '-' in helyek:
        return 'regi_proba_alak: a megnézett helyek kellenek', None
    if reszek[0] != 'hibas' and not kezi:
        return 'regi_proba_nem_hibas: %s: a sor nem írható be' % reszek[0], None
    return None, (helyek, reszek[2], kezi)


def regi_proba_baj(r, jegyzek, szoveg=None, poz=0):
    """A régi alak próbájának elutasító oka, vagy None. `szoveg`, `poz`: a cella a csere előtt és a `regi` helye benne
    (enélkül maga a `regi` a cella). A gép a ténylegesen eltűnő héber szavakat keresi (`valtozo_heber`): a görög szócikk
    egyértelmű Macula-párja valódi, nem írható át; ha a szó csak a megnézett vagy a sor saját tanúhelyének versében áll,
    vagy a Macula-pár görög szava többértelmű, a sor nem eldönthető: beírni megnevezett kézi ítélettel lehet."""
    baj, adat = proba_bont(r, jegyzek)
    if adat is None:
        return baj
    helyek, kereses, kezi = adat
    szavak, szosor = valtozo_heber(r['regi'] if szoveg is None else szoveg, poz, r['regi'], r['uj'])
    parok = [p for p in (regi_alak_parja(r, jegyzek, x) for x in szavak) if p]
    for biztos, leiras in sorted(parok, key=lambda p: not p[0]):
        if biztos:
            return 'regi_alak_valos: a régi alak a görög szó valódi megfelelője (%s)' % leiras
        if not kezi:
            return ('regi_proba_nem_eldontheto: a régi alak egy nem biztosan azonosított (többértelmű vagy Strong nélküli rokon) görög szó párja (%s); beírni csak '
                    '`nem_eldontheto` eredménnyel és megnevezett kézi ítélettel lehet' % leiras)
    keresendo = szavak + ([szosor] if szosor else [])
    if not keresendo:                                   # héber szó nem változik
        return None if kereses != 'gepi' else \
            'regi_proba_alak: géppel nem kereshető (a mezőben kimondandó): nem héber szó változik'
    sajat = [h for nev, h, _i, _q in tanu_bont(r['tanuk']) or () if nev in HEBER_TANUK]
    kimarad = []
    for h in dict.fromkeys(helyek + sajat):
        talalatok = [regi_alak_helyen(x, h, jegyzek) for x in keresendo]
        talalt = next((t for t in talalatok if t and t[0]), None)
        if talalt and not kezi:
            return ('regi_proba_nem_eldontheto: a régi alak ott áll a megnézett versben (%s); beírni csak '
                    '`nem_eldontheto` eredménnyel és megnevezett kézi ítélettel lehet' % talalt[1])
        if None in talalatok and h in helyek:
            kimarad.append(h)
    if kereses != 'gepi':
        if not kezi:
            return ('regi_proba_alak: a régi alak héber, géppel kereshető: a keresés mezője `gepi`; a `nem_keresheto` csak '
                    'megnevezett kézi ítélettel fogadható el')
        kimarad = [h for h in kimarad if not jegyzek.igehely_letezik(h)]
    if kimarad:
        return 'regi_proba_alak: nem létező vagy géppel nem kereshető igehely: %s' % '; '.join(kimarad)
    return None


def okkod(ok):
    return ok.split(':', 1)[0]


# ---------------------------------------------------------------------------
# Cellatörténet és állapot
# ---------------------------------------------------------------------------
def cimszo_halmaz(tablak, strong):
    """A Strong címszavai: a Strong-szótár lemmái és a szócikk fő címsorai (`utvonal` = fej, `jelolo` = fej); a
    `bekezdes` és az `alcimszo` jelölőjű fej-sor nem tanú."""
    szotar = tablak.tabla(STRONG_SZOTAR)
    lemmak = [szotar.cella(i, 'Szótő') for i in szotar.keres_mind({'Strong-szám': strong})]
    t = tablak.tabla(ATEMELT.SZAKASZOK)
    fejek = [t.cella(i, 'szoveg') for i in t.keres_mind({'strong': strong}) if t.cella(i, 'utvonal') == 'fej'
             and ('jelolo' not in t.oszlop or t.cella(i, 'jelolo') == 'fej')] if 'utvonal' in t.oszlop else []
    return ALAKI.cimszavak(lemmak, fejek)


class Cella:
    """Egy cella szövegének eredet-darabjai: (sorazonosító, eltolás, hossz); a 0 hosszú darab egy törlés helye."""

    def __init__(self, hossz):
        self.darabok = [('', 0, hossz)]

    def _vag(self, p):
        poz = 0
        for i, (u, o, n) in enumerate(self.darabok):
            if poz < p < poz + n:
                self.darabok[i:i + 1] = [(u, o, p - poz), (u, o + p - poz, n - (p - poz))]
                return
            poz += n

    def csere(self, q, m, uj_hossz, azon):
        """A [q, q+m) rész lecserélése; visszaadja a kivett darabokat."""
        self._vag(q)
        self._vag(q + m)
        i, poz = 0, 0
        while i < len(self.darabok) and poz + self.darabok[i][2] <= q:
            poz += self.darabok[i][2]
            i += 1
        j = i
        while j < len(self.darabok) and poz < q + m:
            poz += self.darabok[j][2]
            j += 1
        kivett = self.darabok[i:j]
        self.darabok[i:j] = [(azon, 0, uj_hossz)]
        return kivett

    def hely(self, azon, hossz):
        """(pozíció, első index, utolsó index+1) a sor még ép, összefüggő szövegére; különben None."""
        idx = [i for i, d in enumerate(self.darabok) if d[0] == azon]
        if not idx or sum(self.darabok[i][2] for i in idx) != hossz or idx[-1] - idx[0] + 1 != len(idx):
            return None
        return sum(d[2] for d in self.darabok[:idx[0]]), idx[0], idx[-1] + 1


class Allapot:
    """Táblák és a naplósorok története: ugyanez a léptető szolgál a beolvasztásnál, visszajátszásnál, visszavonásnál."""

    def __init__(self, tablak):
        self.tablak = tablak
        self.cellak = {}            # (tábla, sorindex, mező) -> Cella
        self.eredeti = {}           # (tábla, sorindex, mező) -> az első érintés előtti érték
        self.lanc_elotti = {}       # ugyanaz a lánc elejétől: a visszajátszás utáni `eredeti = {}` nem üríti
        self.sorok = {}             # azon -> (sor, cellakulcs, kivett darabok)
        self.cella_sorok = collections.defaultdict(list)     # cellakulcs -> a cella azonosítói a `sorok` sorrendjében
        self.visszavont = set()
        self.tortenet = {}          # (lánc, szakasztábla, sorindex) -> a szakasz kiindulása és naplósorai
        self.hash_kimaradt = []     # [(szakasztábla, szakasz sorindex, forditasok sorindex)]
        self.idegen = {}            # cellakulcs -> [Hatas]: a többi lánc alap utáni, nem nulla hatása
        self.idegen_rovidites = []  # [(naplósor, napló)]: a többi lánc élő `rovidites_jel` sora (csak beolvasztásnál)
        self.alap_tablak = None     # a napló alap commitjának táblái (elavulás-őr)
        self.munka = None           # a munkafa táblái
        self.gyoker = None
        self.naplo_rel = None       # a saját napló útja a repóban, ha szabványos helyen áll
        self.regi_azonok = set()    # a saját napló meglévő sorai (a most készülők nélkül)
        self.head = None            # a HEAD commitja: ami az idegen naplóból ott nem áll, nincs commitolva
        self.tovabbi = {}           # {naplóút: lánc}: a figyelembe vett további láncok
        self.szarm_index = {}       # származtatott sor azonosítója -> a táblája sorindexe
        self.szel_bajok = {}        # átemelt csere azonosítója -> a széle számot vagy szót olvaszt össze vagy vág ketté
        self._mintak = None
        self._iteletek = None
        self._itelet_naplok = {}    # naplóút -> a követett napló tabbal keretezett sorai; None: nem követett vagy hiányzik
        self.fej_elozo = {}         # csere azonosítója -> (`belso_fejek` előtte, utána): a visszavonás ide áll vissza
        self.en_parok, self.hu_parok, self.par_kotes = collections.OrderedDict(), collections.OrderedDict(), {}
        self._par_szakaszok, self._par_jelek = None, {}

    def _alaki_mintak(self):
        """{(szabály, tábla): {csoport}} a vak mintákból. Bármely hibás vagy bukó mintasor Hiba: a futás megáll."""
        if self._mintak is None:
            ki = collections.defaultdict(set)
            bajtok = fajl_bajtok(os.path.join(self.tablak.gyoker, *ALAKI_MINTAK_UT.split('/')))
            for r in tsv_sorok(bajtok, ALAKI_MINTA_OSZLOPOK, ALAKI_MINTAK_UT) if bajtok is not None else ():
                baj = self._minta_baj(r)
                if baj:
                    raise Hiba('%s %d. sor (%s %s %s): %s' % (ALAKI_MINTAK_UT, r['_sor'], r['szabaly'], r['tabla'],
                                                             r['csoport'], baj))
                ki[r['szabaly'], r['tabla']].add(r['csoport'])
            self._mintak = ki
        return self._mintak

    def _minta_baj(self, r):
        nyelv = ALAKI_NYELV.get(r['tabla'])
        if r['szabaly'] != 'rovidites_jel' or nyelv is None or r['csoport'] not in ALAKI.MINTA_CSOPORTOK:
            return 'ismeretlen szabály, tábla vagy csoport'
        if not (r['helyes'].isdigit() and r['osszes'].isdigit()) or int(r['helyes']) > int(r['osszes']):
            return 'hibás számok: %s/%s' % (r['helyes'], r['osszes'])
        if int(r['osszes']) < MERT_VAK_MIN or int(r['helyes']) * 100 < MERT_KUSZOB * int(r['osszes']):
            return 'bukó minta: %s/%s (legalább %d hely és %d%% kell)' % (r['helyes'], r['osszes'], MERT_VAK_MIN,
                                                                          MERT_KUSZOB)
        naplo = fajl_bajtok(os.path.join(self.tablak.gyoker, *r['meres_naplo'].split('/'))) \
            if _repobeli_ut(r['meres_naplo']) else None
        if naplo is None:
            return 'a mérési napló nem olvasható: %s' % r['meres_naplo']
        minta = '\t'.join(('minta:', r['szabaly'], nyelv, r['csoport'], '%s/%s' % (r['helyes'], r['osszes'])))
        if minta in (x.rstrip('\r') for x in naplo.decode('utf-8', errors='replace').split('\n')):
            return None
        return 'a mérési naplóban nincs ilyen mintasor (tabbal elválasztva, pontos egyezéssel): %s' % minta.replace(
            '\t', '<tab>')

    def _alaki_iteletek(self):
        """{(tábla, kulcs, mező, előfordulás, régi, új): [sor]} a soronkénti vak ítéletek."""
        if self._iteletek is None:
            ki = collections.defaultdict(list)
            bajtok = fajl_bajtok(os.path.join(self.tablak.gyoker, *ALAKI_ITELET_UT.split('/')))
            for r in tsv_sorok(bajtok, ALAKI_ITELET_OSZLOPOK, ALAKI_ITELET_UT) if bajtok is not None else ():
                ki[tuple(r[o] for o in ALAKI_ITELET_OSZLOPOK[:6])].append(r)
            self._iteletek = ki
        return self._iteletek

    def _itelt(self, sor, szoveg, p, v, uj):
        """A G0 hely a sajátjával írható: pontosan egy egyező ítéletsor, `igazolt`, és a megnevezett napló tartalmazza."""
        regi = szoveg[p:v]
        pozik = elofordulasok(szoveg, regi)
        if p not in pozik:
            return False
        kulcs = (sor['tabla'], sor['kulcs'], sor['mezo'], '%d/%d' % (pozik.index(p) + 1, len(pozik)), regi, uj)
        talalat = self._alaki_iteletek().get(kulcs, [])
        if len(talalat) != 1 or talalat[0]['itelet'] != 'igazolt':
            return False
        ut = talalat[0]['naplo']          # nem lehet kaputábla: csak a naplok/ alatti, követett fájl
        if not (_repobeli_ut(ut) and ut.startswith('naplok/')):
            return False
        sorok = self._itelet_naplo(ut)
        if sorok is None:
            return False
        return '\t%s\t' % '\t'.join(talalat[0][o] for o in ALAKI_ITELET_OSZLOPOK[:7]) in sorok

    def _itelet_naplo(self, ut):
        """A követett ítéletnapló sorai tabbal keretezve, soronként külön (a keresett rész sorvégen nem nyúlhat át); None,
        ha nem követett vagy hiányzik. Állapotonként és útanként egy `git ls-files` és egy olvasás."""
        if ut not in self._itelet_naplok:
            sorok = None
            if _git(self.tablak.gyoker, 'ls-files', '--', ut).decode('utf-8', errors='replace').strip() == ut:
                naplo = fajl_bajtok(os.path.join(self.tablak.gyoker, *ut.split('/')))
                if naplo is not None:
                    sorok = '\n'.join('\t%s\t' % x.rstrip('\r')
                                      for x in naplo.decode('utf-8', errors='replace').split('\n'))
            self._itelet_naplok[ut] = sorok
        return self._itelet_naplok[ut]

    def alaki_kornyezet(self, szabaly, sor, ck):
        """A környezetfüggő alaki szabály bemenete (címszavak a mai táblaállapotból, a lánc előtti szöveg, az engedett
        csoportok és a soronkénti ítélet), vagy None."""
        if szabaly not in ALAKI.KORNYEZETFUGGO:
            return None
        strong = kulcs_bont(sor['kulcs']).get('strong', '')
        engedett = self._alaki_mintak().get((szabaly, sor['tabla']), set())
        if not strong.startswith('H') or not (engedett or self._alaki_iteletek()) or self._geres_mozdult(ck):
            return None
        return {'cimszo': cimszo_halmaz(self.tablak, strong), 'engedett': engedett,
                'alap': self.lanc_elotti.get(ck, self.cellaertek(ck)),
                'itelt': lambda t, p, v, uj: self._itelt(sor, t, p, v, uj)}

    def _geres_mozdult(self, ck):
        """Igaz, ha a lánc egy élő tartalmi cseréje ebben a cellában gerest törölt vagy tett be (cserénként nézve): a
        geres sorszáma ekkor nem köti össze a mai helyet a lánc előttivel."""
        return any(a not in self.visszavont and ALAKI.szabaly_neve(self.sorok[a][0]['tanuk']) is None
                   and ALAKI.geres_mozdult(self.sorok[a][0]['regi'], self.sorok[a][0]['uj'])
                   for a in self.cella_sorok.get(ck, ()))

    def korabbi_rovidites(self, sor, ck):
        """Hiba, ha a cella e mezőjében másik lánc élő `rovidites_jel` sora áll: az ő jele utáni szövegen a tiltott
        helyek nem ismerhetők fel."""
        for s, n in self.idegen_rovidites:
            if (s['tabla'], s['mezo']) == (sor['tabla'], sor['mezo']) and (
                    kulcs_bont(s['kulcs']) == kulcs_bont(sor['kulcs'])
                    or _sorindexek(self.gyoker, n)[s['azon']] == ck[1]):
                raise Hiba('a cellában a(z) %s lánc élő rovidites_jel sora áll (%s); új lánc ide nem írhat '
                           'rövidítőjelet' % (n.lanc, s['azon']))

    def _forditas_sorok(self, tabla, i):
        t = self.tablak.tabla(tabla)
        return self.tablak.tabla(FORDITASOK).keres_mind(
            {'szotar': SZAKASZ_TABLAK[tabla], 'strong': t.cella(i, 'strong'),
             'jelentes_szam': 'sz' + t.cella(i, 'sorszam')})

    def egyseg(self, ck):
        """A cella és a vele együtt írható cellák: a fordítássorral bíró szakasz `jel` és `szoveg` mezője közös
        `forras_hash`-t ad."""
        tabla, i, mezo = ck
        if tabla in SZAKASZ_TABLAK and mezo in HASH_MEZOK and self._forditas_sorok(tabla, i):
            return [(tabla, i, m) for m in HASH_MEZOK]
        return [ck]

    def utkozes(self, sor):
        """Hiba, ha a sor cellájának egységét idegen lánc nem nulla hatással írta."""
        if not self.idegen:
            return
        ck = (sor['tabla'], self.tablak.tabla(sor['tabla']).keres(sor['kulcs']), sor['mezo'])
        egyseg = self.egyseg(ck)
        hatasok = [h for c in egyseg for h in self.idegen.get(c, ())]
        if not hatasok:
            return
        fej = '%s %s %s' % (sor['tabla'], sor['kulcs'], sor['mezo'])
        irt = sorted({c[2] for c in egyseg if c in self.idegen})
        mas_mezo = ''               # az idegen lánc a szakasz másik mezőjét írta: azt nevezzük meg
        if sor['mezo'] not in irt:
            mas_mezo = ('a `%s` mezőt írta; a `jel` és a `szoveg` a közös `forras_hash` miatt egy egység'
                        % '`, `'.join(irt))
        jegyzet = ' (az idegen lánc %s)' % mas_mezo if mas_mezo else ''
        fuggo = self._nem_commitolt(hatasok)
        if fuggo:
            raise Hiba('%s%s: %s' % (fej, jegyzet, _nem_commitolt_szoveg(fuggo, self.regi_azonok)))
        parhuzamos = self._parhuzamos(egyseg, hatasok)
        if parhuzamos:
            raise Hiba('%s%s: párhuzamos ágakon írt cella (%s): egyik lánc sem vonhatja vissza; a javítás új '
                       'láncnévvel adandó be' % (fej, jegyzet, ', '.join(parhuzamos)))
        elo = sorted({a for h in hatasok for a in h.elo})
        vissza = sorted({a for h in hatasok for a in h.vissza})
        szoveg = '%s: későbbi lánc %s' % (fej, mas_mezo or 'írta ugyanezt a cellát')
        if elo:
            szoveg += '; előbb vond vissza: %s' % ', '.join(elo)
        if vissza:
            szoveg += ('; a(z) %s sor egy korábbi cserét vont vissza, ezt a cellát ez a lánc nem írhatja: új láncnévvel '
                       'adandó be' % ', '.join(vissza))
        raise Hiba(szoveg)

    def _nem_commitolt(self, hatasok):
        """Azok a hatások, amelyeknek van a HEAD-ben még nem álló sora."""
        def bent(h):
            rel = os.path.relpath(h.ut, self.gyoker).replace(os.sep, '/')
            return {s['azon'] for s in _alapbeli_sorok(self.gyoker, self.head, rel)}
        return [h for h in hatasok if any(s['azon'] not in bent(h) for s in h.sorok)]

    def kulcs_atirva(self, r):
        """Hiba, ha az új csere kulcsa olyan sorra illik (a lánc állapotában vagy a mai táblában), amelynek egyik
        kulcsoszlopát idegen lánc átírta: a két állapotban ugyanaz a kulcs más-más sort jelenthet."""
        if not self.idegen:
            return
        k, tabla = kulcs_bont(r['kulcs']), r['tabla']
        sorok = set(self.tablak.tabla(tabla).keres_mind(k)) | set(self.munka.tabla(tabla).keres_mind(k))
        hatasok = [h for i in sorted(sorok) for o in k for h in self.idegen.get((tabla, i, o), ())]
        if not hatasok:
            return
        szoveg = '%s: a kulcs oszlopát idegen lánc átírta (%s), ezért a kulcs nem egyértelmű; ' % (
            r['kulcs'], ', '.join(sorted({a for h in hatasok for a in h.elo + h.vissza})))
        fuggo = self._nem_commitolt(hatasok)
        if fuggo:
            raise Hiba(szoveg + _nem_commitolt_szoveg(fuggo, self.regi_azonok))
        raise Hiba(szoveg + 'új láncnévvel, a mai kulccsal adandó be')

    def _parhuzamos(self, egyseg, hatasok):
        """A saját és az idegen sorok, ha a két lánc párhuzamosan írta a cellát: a saját lánc egy élő sora az idegen
        lánc alapjában még nincs benne, vagyis egyik sem a másik után írt. Üres, ha nem így van."""
        if not self.naplo_rel:
            return []
        sajat = [a for a in self.regi_azonok
                 if a in self.sorok and self.sorok[a][1] in egyseg and a not in self.visszavont]
        azonok = set()
        for h in hatasok:
            ismert = {s['azon'] for s in _alapbeli_sorok(self.gyoker, h.alap, self.naplo_rel)}
            uj = [a for a in sajat if a not in ismert]
            if uj:
                azonok.update(uj, h.elo or h.vissza)
        return sorted(azonok)

    def elavult(self, r, h, kezdet):
        """Az elavulás-őr: None, ha a `h` a lánc kiinduló állapotára szól (a cella az alap commitban vagy a fájl
        feldolgozása előtt), különben az elutasítás oka. Az idegen lánc utáni mai szövegre szóló hash Hiba."""
        t = self.tablak.tabla(r['tabla'])
        if not t.keres_mind(kulcs_bont(r['kulcs'])) and r['mezo'] in t.oszlop:
            return 'elavult: a kulcs egy sorra sem illik (a sor eltűnt): %s' % r['kulcs']
        ck = self.cellakulcs(r)
        tabla, i, mezo = ck
        idegen = self.idegen.get(ck)
        if idegen:
            azonok = ', '.join(sorted({a for x in idegen for a in x.elo + x.vissza}))
            if h == cella_hash(self.munka.tabla(tabla).cella(i, mezo)):
                fuggo = self._nem_commitolt(idegen)
                if fuggo:
                    raise Hiba(_nem_commitolt_szoveg(fuggo, self.regi_azonok))
                raise Hiba('a `cella_hash` az idegen lánc (%s) utáni mai szövegre szól: ez a lánc nem írhatja; új '
                           'láncnévvel adandó be' % azonok)
            return 'elavult: a cellát idegen lánc az alap után átírta: %s' % azonok
        ervenyes = {cella_hash(kezdet.setdefault(ck, self.cellaertek(ck)))}
        if self.alap_tablak:
            ervenyes.add(cella_hash(self.alap_tablak.tabla(tabla).cella(i, mezo)))
        if h in ervenyes:
            return None
        return 'elavult: a cella nem az a szöveg, amelyre a sor készült: %s %s %s' % (tabla, r['kulcs'], mezo)

    def cellakulcs(self, sor):
        tabla = sor['tabla']
        tabla_csalad(tabla, sor['kulcs'], sor.get('lanc'))
        if sor.get('lanc') == SDBH_NEV_LANC and sor['mezo'] not in SDBH_NEV_MEZOK:
            raise Hiba('a(z) %s lánc ezt a mezőt nem írhatja: %s' % (SDBH_NEV_LANC, sor['mezo']))
        if sor['mezo'] in kulcs_bont(sor['kulcs']):
            raise Hiba('%s: kulcsoszlop nem cserélhető: %s' % (tabla, sor['mezo']))
        if tabla == FORDITASOK and sor['mezo'] == 'forras_hash':
            raise Hiba('a `forras_hash` csak származtatott sorral változhat')
        t = self.tablak.tabla(tabla)
        return tabla, t.keres(sor['kulcs']), sor['mezo']

    def cellaertek(self, kulcs):
        tabla, i, mezo = kulcs
        return self.tablak.tabla(tabla).cella(i, mezo)

    def _ir(self, kulcs, ertek):
        tabla, i, mezo = kulcs
        self.eredeti.setdefault(kulcs, self.cellaertek(kulcs))
        self.lanc_elotti.setdefault(kulcs, self.eredeti[kulcs])
        self.tablak.tabla(tabla).ir(i, mezo, ertek)

    def _szakasz_hash(self, tabla, i):
        t = self.tablak.tabla(tabla)
        x = ' '.join(x for x in (t.cella(i, 'jel'), t.cella(i, 'szoveg')) if x)
        return hashlib.sha1(x.encode('utf-8')).hexdigest()

    def visszavonas_helye(self, azon):
        """(pozíció, a, b) a `csere` sor mai helye; ha későbbi élő sor átfedi, Hiba a visszavonandók nevével."""
        if azon not in self.sorok:
            raise Hiba('nincs ilyen csere-sor a naplóban: %s' % azon)
        sor, ck, _kivett = self.sorok[azon]
        if azon in self.visszavont:
            raise Hiba('%s: már vissza van vonva' % azon)
        if ALAKI.szabaly_neve(sor['tanuk']) is None:
            # az alaki sor az akkori cellaszövegből számolódott: a tartalmi alapja nem húzható ki alóla
            sorrend = list(self.sorok)
            rajta = [a for a in sorrend[sorrend.index(azon) + 1:] if self.sorok[a][1] == ck and a not in self.visszavont
                     and ALAKI.szabaly_neve(self.sorok[a][0]['tanuk']) is not None]
            if rajta:
                raise Hiba('%s: későbbi alaki sor épül a cellára; előbb vond vissza: %s' % (azon, ', '.join(rajta)))
        cella = self.cellak[ck]
        h = cella.hely(azon, len(sor['uj']))
        if h is None:
            akadalyok = {a for a, (_s, k, kiv) in self.sorok.items()
                         if a != azon and k == ck and a not in self.visszavont and any(d[0] == azon for d in kiv)}
            idx = [i for i, d in enumerate(cella.darabok) if d[0] == azon]
            if idx:
                akadalyok |= {d[0] for d in cella.darabok[idx[0]:idx[-1] + 1] if d[0] not in ('', azon)}
            raise Hiba('%s: későbbi sor átfedi; előbb vond vissza: %s'
                       % (azon, ', '.join(sorted(akadalyok)) or '(ismeretlen)'))
        return h

    def lep(self, sor):
        """Egy `csere` vagy `visszavonas` naplósor alkalmazása; visszaadja a belőle következő származtatott
        cellacseréket [{tabla, kulcs, mezo, pozicio, regi, uj, vonatkozik}] (már alkalmazva)."""
        ck = self.cellakulcs(sor)
        tabla, i, mezo = ck
        hash_elott = self._szakasz_hash(tabla, i) if tabla in SZAKASZ_TABLAK and mezo in HASH_MEZOK else None
        szoveg = self.cellaertek(ck)
        p, regi, uj = int(sor['pozicio']), sor['regi'], sor['uj']
        if regi == uj:
            raise Hiba('%s: a régi és az új azonos' % sor['azon'])
        if p > len(szoveg) or szoveg[p:p + len(regi)] != regi:
            raise Hiba('%s: a %d. karakternél nem a `regi` áll (%s %s %s)'
                       % (sor['azon'], p, tabla, sor['kulcs'], mezo))
        szabaly = ALAKI.szabaly_neve(sor['tanuk']) if sor['fajta'] == 'csere' else None
        if szabaly is not None and (szabaly not in ALAKI.SZABALYOK or not ALAKI.hatokorben(szabaly, sor)
                                    or not ALAKI.szabaly_szerint(szabaly, szoveg, p, regi, uj, tabla,
                                                                 self.alaki_kornyezet(szabaly, sor, ck))):
            raise Hiba('%s: a csere nem az `%s` alaki szabály eredménye' % (sor['azon'], szabaly))
        tortenet = None
        if hash_elott is not None:
            tortenet = self._szakasz_tortenet(sor['lanc'], tabla, i)
        cella = self.cellak.get(ck)
        if cella is None:
            cella = self.cellak[ck] = Cella(len(szoveg))
        if sor['fajta'] == 'csere':
            self._par_feljegyez(sor, ck, szoveg, p)
            if not regi:
                raise Hiba('%s: üres `regi`' % sor['azon'])
            if sor['azon'] in self.sorok:
                raise Hiba('ismételt sorazonosító: %s' % sor['azon'])
            kivett = cella.csere(p, len(regi), len(uj), sor['azon'])
            self.sorok[sor['azon']] = (sor, ck, kivett)
            self.cella_sorok[ck].append(sor['azon'])
            if sor['tanuk'].startswith(ATEMELT.JEL):
                baj = atemelt_szel(sor['lanc'], sor['tanuk'], szoveg, p, regi, uj)
                if baj:
                    self.szel_bajok[sor['azon']] = baj
        elif sor['fajta'] == 'visszavonas':
            x = self.sorok.get(sor['vonatkozik'])
            if x is None or x[1] != ck or x[0]['lanc'] != sor['lanc']:
                raise Hiba('%s: a visszavonás nem ugyanarra a cellára és láncra mutat' % sor['azon'])
            q, a, b = self.visszavonas_helye(sor['vonatkozik'])
            if (q, x[0]['uj'], x[0]['regi']) != (p, regi, uj):
                raise Hiba('%s: a visszavonás nem a %s fordítottja' % (sor['azon'], sor['vonatkozik']))
            cella.darabok[a:b] = x[2]
            self.visszavont.add(sor['vonatkozik'])
        else:
            raise Hiba('%s: ismeretlen fajta: %s' % (sor['azon'], sor['fajta']))
        self._ir(ck, szoveg[:p] + uj + szoveg[p + len(regi):])
        if tortenet is None:
            return []
        tortenet['sorok'].append(sor)
        return self._hash_kovet(sor, tortenet, i, hash_elott)

    def _szakasz_tortenet(self, lanc, tabla, i):
        """A szakasz története ebben a láncban; az első érintéskor rögzíti a kiinduló cellákat és fordítás-hasheket."""
        kulcs = (lanc, tabla, i)
        if kulcs not in self.tortenet:
            t = self.tablak.tabla(tabla)
            f = self.tablak.tabla(FORDITASOK)
            sorok = self._forditas_sorok(tabla, i)
            self.tortenet[kulcs] = {'alap': {m: t.cella(i, m) for m in HASH_MEZOK},
                                    'hash': {j: f.cella(j, 'forras_hash') for j in sorok}, 'sorok': []}
        return self.tortenet[kulcs]

    def elo_lancolat(self, lanc, tabla, i):
        """[(hash előtte, hash utána)] a lánc ÉLŐ cseréire, a visszavontak nélkül számolt szakaszszövegen: az adott
        sorig minden lejátszva, a még vissza nem vont halott sorok fordított rendben visszavonva."""
        t = self.tortenet[(lanc, tabla, i)]
        cellak = {m: Cella(len(t['alap'][m])) for m in HASH_MEZOK}
        szovegek = {m: {'': t['alap'][m]} for m in HASH_MEZOK}
        kivett, halott, lancolat = {}, [], []

        def kep_hash():
            darabok = {m: list(cellak[m].darabok) for m in HASH_MEZOK}
            for azon in reversed(halott):
                m, regiek, hossz = kivett[azon]
                masolat = Cella(0)
                masolat.darabok = darabok[m]
                h = masolat.hely(azon, hossz)
                if h is None:
                    raise Hiba('%s: a visszavont sor az élő szövegből nem emelhető ki' % azon)
                darabok[m][h[1]:h[2]] = regiek
            x = {m: ''.join(szovegek[m][u][o:o + n] for u, o, n in darabok[m]) for m in HASH_MEZOK}
            return hashlib.sha1(' '.join(v for v in (x['jel'], x['szoveg']) if v).encode('utf-8')).hexdigest()

        for s in t['sorok']:
            if s['fajta'] == 'csere':
                azon, m = s['azon'], s['mezo']
                el = azon not in self.visszavont
                elotte = kep_hash() if el else None
                szovegek[m][azon] = s['uj']
                kivett[azon] = (m, cellak[m].csere(int(s['pozicio']), len(s['regi']), len(s['uj']), azon), len(s['uj']))
                if el:
                    lancolat.append((elotte, kep_hash()))
                else:
                    halott.append(azon)
            else:
                m, regiek, hossz = kivett[s['vonatkozik']]
                _q, a, b = cellak[m].hely(s['vonatkozik'], hossz)
                cellak[m].darabok[a:b] = regiek
                halott.remove(s['vonatkozik'])
        return lancolat

    def _hash_kovet(self, sor, tortenet, i, hash_elott):
        tabla = sor['tabla']
        hash_utan = self._szakasz_hash(tabla, i)
        f = self.tablak.tabla(FORDITASOK)
        celok = []                                  # (fordítássor, a cél-hash)
        if sor['fajta'] == 'csere':
            if hash_utan == hash_elott:
                return []
            for j in tortenet['hash']:
                if f.cella(j, 'forras_hash') == hash_elott:
                    celok.append((j, hash_utan))
                else:
                    self.hash_kimaradt.append((tabla, i, j))
        else:
            # visszavonás: a hash az, ami a kiindulásból csak az élő cseréket sorban alkalmazva állna elő
            lancolat = self.elo_lancolat(sor['lanc'], tabla, i)
            for j, cel in tortenet['hash'].items():
                for elotte, utana in lancolat:
                    if cel == elotte:
                        cel = utana
                if j in tortenet.get('potolt', ()):         # a kiinduló hash nem a szakaszé volt: nincs mire visszaállni
                    cel = hash_utan
                if j in tortenet.get('potolt_par', ()):     # Thayer: a pótolt hash addig igaz, amíg az akkori cserék mind élnek
                    (regi_hash, cel), elok = tortenet['potolt_par'][j]
                    if elok & self.visszavont:
                        cel = regi_hash
                    for elotte, utana in lancolat:
                        if cel == elotte:
                            cel = utana
                if cel != hash_utan:
                    self.hash_kimaradt.append((tabla, i, j))
                celok.append((j, cel))
        ki = []
        for j, cel in celok:
            regi = f.cella(j, 'forras_hash')
            if regi == cel:
                continue
            kulcs_szoveg = '|'.join('%s=%s' % (o, f.cella(j, o))
                                    for o in ('szotar', 'strong', 'entry_id', 'jelentes_szam', 'mezo'))
            if f.keres(kulcs_szoveg) != j:
                raise Hiba('%s: a származtatott sor kulcsa nem egyértelmű: %s' % (FORDITASOK, kulcs_szoveg))
            self._ir((FORDITASOK, j, 'forras_hash'), cel)
            ki.append({'tabla': FORDITASOK, 'kulcs': kulcs_szoveg, 'mezo': 'forras_hash', 'pozicio': '0',
                       'regi': regi, 'uj': cel, 'vonatkozik': sor['azon'], '_index': j})
        return ki

    def hash_osszhangban(self, sor):
        """A sor szakaszának azon fordítássorai, amelyek `forras_hash`-e MOST a szakaszé (a `lep` előtt hívandó)."""
        tabla, i, mezo = self.cellakulcs(sor)
        if tabla not in SZAKASZ_TABLAK or mezo not in HASH_MEZOK:
            return []
        f = self.tablak.tabla(FORDITASOK)
        h = self._szakasz_hash(tabla, i)
        return [j for j in self._forditas_sorok(tabla, i) if f.cella(j, 'forras_hash') == h]

    def hash_vissza(self, sor, rendben, naplosorok):
        """A `visszavonas` `lep` utáni követő cellacserék (még nem alkalmazva): a `rendben` (a visszavonás előtt összhangban
        álló) fordítássorok közül azok, amelyek hash-e most nem a szakaszé, és amelyek hash-ét a lánc (`naplosorok`) egyetlen
        származtatott sora sem írta soha: az ilyen fordítás a lánc alapjában már a javított szöveghez kötődött."""
        if not rendben:
            return []
        tabla, i, _mezo = self.cellakulcs(sor)
        f = self.tablak.tabla(FORDITASOK)
        uj = self._szakasz_hash(tabla, i)
        irt = {r['kulcs'] for r in naplosorok
               if r['fajta'] == 'szarmaztatott' and (r['tabla'], r['mezo']) == (FORDITASOK, 'forras_hash')}
        ki = []
        for j in rendben:
            regi = f.cella(j, 'forras_hash')
            kulcs_szoveg = '|'.join('%s=%s' % (o, f.cella(j, o))
                                    for o in ('szotar', 'strong', 'entry_id', 'jelentes_szam', 'mezo'))
            if regi != uj and kulcs_szoveg not in irt:
                if f.keres(kulcs_szoveg) != j:
                    raise Hiba('%s: a származtatott sor kulcsa nem egyértelmű: %s' % (FORDITASOK, kulcs_szoveg))
                ki.append({'tabla': FORDITASOK, 'kulcs': kulcs_szoveg, 'mezo': 'forras_hash', 'pozicio': '0', 'regi': regi,
                           'uj': uj, 'vonatkozik': sor['azon'], '_index': j, '_ok': HASH_VISSZA})
        return ki

    def hash_vissza_ir(self, sor, d):
        """A követő cellacsere beírása; a sor a további visszavonásoknál a szakasz hash-ét követi (`potolt`)."""
        self._ir((FORDITASOK, d['_index'], 'forras_hash'), d['uj'])
        tabla, i, _mezo = self.cellakulcs(sor)
        self.tortenet[(sor['lanc'], tabla, i)].setdefault('potolt', set()).add(d['_index'])

    # --- magyar mért tanú csak angol párral (a gazda 2. döntése, 2026-12-24) ---------------------------------------
    def _par_feljegyez(self, sor, ck, szoveg, p):
        """A `lep` elején: a BDB angol szakasztábláját író csere (lehetséges pár) és a `_HU` tanús magyar csere feljegyzése."""
        tabla, i, mezo = ck
        if (tabla, mezo) == (ATEMELT.SZAKASZOK, 'szoveg'):
            t = self.tablak.tabla(tabla)
            strong, sorszam = t.cella(i, 'strong'), t.cella(i, 'sorszam')
            k = elofordulasok(szoveg, sor['regi'])
            self.en_parok[sor['azon']] = {
                'lanc': sor['lanc'], 'kulcs': 'strong=%s|sorszam=%s' % (strong, sorszam), 'strong': strong,
                'sorszam': sorszam, 'i': i, 'kn': '%d/%d' % (k.index(p) + 1, len(k)) if p in k else '',
                'hash': par_hash(sor['regi'], sor['uj']), 'cserek': (szoveg, p, sor['regi'], sor['uj']), 'sor': sor,
                'betu': self._par_betu_angol(strong, int(sorszam), szoveg, p, sor)}
        elif (tabla, mezo) == (FORDITASOK, 'forditas_hu') and _HU_TANU_RX.search(sor['tanuk']):
            self.hu_parok[sor['azon']] = (sor, ck, self._par_magyar(szoveg, p, sor))
            self.par_kotes[sor['azon']] = self._par_keres(sor, ck, self.hu_parok[sor['azon']][2])[0]

    @staticmethod
    def _par_magyar(szoveg, p, sor):
        """A magyar csere változása: a `par_valtozas` négyese és a `par_betu`, ennek híján a `par_irasjel` értéke."""
        x = szoveg, p, sor['regi'], sor['uj']
        return par_valtozas(*x) + (par_betu(*x) or par_irasjel(*x),)

    def _par_betu_angol(self, strong, sorszam, szoveg, p, sor):
        """Az angol csere `par_betu` (ennek híján `par_irasjel`) értéke és a szó darabszáma a Strong előző és összes többi szakaszában, a beírás
        pillanatában (a visszajátszás ugyanezt az állapotot adja); None, ha a csere se betűs szót, se írásjelet nem ír át."""
        b, darab = par_betu(szoveg, p, sor['regi'], sor['uj']), _par_betu_db
        if b is None:
            b, darab = par_irasjel(szoveg, p, sor['regi'], sor['uj']), _par_irasjel_db
        if b is None or any(par_valtozas(szoveg, p, sor['regi'], sor['uj'])[:2]):
            return None
        tobbi = [(s, darab(self.cellaertek((ATEMELT.SZAKASZOK, i, 'szoveg')), b[0]))
                 for s, i in self._par_strong_szakaszai(strong) if s != sorszam]
        return b, sum(n for s, n in tobbi if s < sorszam), sum(n for _s, n in tobbi)

    def _par_strong_szakaszai(self, strong):
        """[(sorszám, táblasor)] a Strong angol szakaszaira."""
        if self._par_szakaszok is None:
            t = self.tablak.tabla(ATEMELT.SZAKASZOK)
            self._par_szakaszok = collections.defaultdict(list)
            for i in t.adat_sorok():
                self._par_szakaszok[t.cella(i, 'strong')].append((int(t.cella(i, 'sorszam')), i))
        return self._par_szakaszok[strong]

    def _par_keres(self, sor, ck, valtozas):
        """(az angol pár azonosítója vagy None, az elutasítás oka vagy None). A pár az `indok` `par=` jele szerinti, ennek a
        láncnak élő angol cseréje; a jelet a kapu nem hiszi el: a Strongot, a szakaszt, a változást és a helyet maga méri."""
        k = kulcs_bont(sor['kulcs'])
        jelek = PAR_RX.findall(sor['indok'])
        if k.get('szotar') != 'BDB' or len(jelek) != 1:
            return None, 'a magyar mért tanúhoz a BDB celláján pontosan egy `par=<angol kulcs>#<k/n>#<hash>` jel kell az `indok`-ban'
        kulcs, kn, h = jelek[0]
        el, meg, horgony, n, betu = valtozas
        if not (el or meg or betu):
            return None, 'a magyar csere nem változtat héber szót, számot vagy könyvnevet'
        ok = 'nincs ilyen elfogadott, élő angol csere a láncban: %s %s' % (kulcs, kn)
        foglalt = {self.par_kotes.get(a) for a, x in self.hu_parok.items()
                   if a != sor.get('azon') and a not in self.visszavont and x[1] == ck}
        for azon, e in self.en_parok.items():
            if (e['lanc'], e['kulcs'], e['kn'], e['hash']) != (sor['lanc'], kulcs, kn, h) or azon in self.visszavont:
                continue
            t = self.tablak.tabla(ATEMELT.SZAKASZOK)
            utvonal = t.cella(e['i'], 'utvonal') if 'utvonal' in t.oszlop else ''
            if e['strong'] != k.get('strong'):
                ok = 'eltérő Strong: %s' % e['strong']
                continue
            if not par_szakasz_illik(k.get('jelentes_szam', ''), e['sorszam'], utvonal):
                ok = 'eltérő szakasz: a magyar %s, az angol sz%s' % (k.get('jelentes_szam'), e['sorszam'])
                continue
            if not (el or meg):             # latin vagy görög betűs szó, írásjel: betűre azonos csere, azonos darabszám és hely
                if not e['betu']:
                    ok = 'az angol pár nem ugyanazt a betűs szót írja át'
                    continue
                (szo, uj_szo, elotte, db), elozo, tobbi = e['betu']
                if k.get('jelentes_szam') == 'teljes':
                    elotte, db = elotte + elozo, db + tobbi
                if (szo, uj_szo, elotte, db) != betu:
                    ok = 'a betűs szó cseréje eltér: a magyar %s -> %s (%d. a %d-ből), az angol %s -> %s (%d. a %d-ből)' % (
                        betu[0], betu[1], betu[2] + 1, betu[3], szo, uj_szo, elotte + 1, db)
                    continue
                if azon in foglalt:
                    ok = 'az angol pár ebben a magyar cellában már egy másik soré: %s' % azon
                    continue
                return azon, None
            if 'valtozas' not in e:
                e['valtozas'] = par_valtozas(*e['cserek'])
            v = e['valtozas']
            if (v[0], v[1]) != (el, meg):
                ok = 'eltérő héber/hivatkozás-változás: a magyar %s -> %s, az angol %s -> %s' % (el, meg, v[0], v[1])
                continue
            n2 = v[3]
            if k.get('jelentes_szam') == 'teljes':
                n2 += self._par_elotte(e['strong'], int(e['sorszam']), v[2])
            if n2 != n:
                ok = 'eltérő hely: a magyar cellában a %d., az angol szerint a %d. előfordulás' % (n + 1, n2 + 1)
                continue
            if azon in foglalt:
                ok = 'az angol pár ebben a magyar cellában már egy másik soré: %s' % azon
                continue
            return azon, None
        return None, ok

    def _par_elotte(self, strong, sorszam, horgony):
        """A Strong `sorszam` előtti angol szakaszaiban (kiinduló szöveg) álló horgonyok száma: a `teljes` magyar cellához."""
        ki = 0
        for s, i in self._par_strong_szakaszai(strong):
            if s < sorszam:
                if i not in self._par_jelek:
                    ck = (ATEMELT.SZAKASZOK, i, 'szoveg')
                    self._par_jelek[i] = par_jelek(self.eredeti[ck] if ck in self.eredeti else self.cellaertek(ck))
                ki += par_darab(self._par_jelek[i], horgony)
        return ki

    def par_vizsgal(self, sor, szoveg, p):
        """A beadás előtt: a `_HU` tanús magyar csere elutasításának oka, vagy None."""
        if (sor['tabla'], sor['mezo']) != (FORDITASOK, 'forditas_hu') or not _HU_TANU_RX.search(sor['tanuk']):
            return None
        baj = self._par_keres(sor, self.cellakulcs(sor), self._par_magyar(szoveg, p, sor))[1]
        return baj and 'mert_par: %s' % baj

    def par_bajok(self, angol_ok=None):
        """{magyar sorazonosító: ok} a lánc ÉLŐ `_HU` tanús soraira, a mai (végső) állapot szerint: visszavont vagy elbukó angol
        pár a magyar sort is jelzi. `angol_ok(naplósor)`: a tanúkapu az angol páron (utómérés)."""
        ki = {}
        for azon, (sor, ck, valtozas) in self.hu_parok.items():
            if azon in self.visszavont:
                continue
            en, ok = self.par_kotes.get(azon), None
            if en is None or en in self.visszavont:
                uj, ok = self._par_keres(sor, ck, valtozas)
                if uj is None and en is not None:
                    ok = 'az angol pár (%s) vissza van vonva' % en
                en = self.par_kotes[azon] = uj
            if en is not None and angol_ok is not None and not angol_ok(self.en_parok[en]['sor']):
                ok = 'az angol pár (%s) nem megy át a tanúkapun' % en
            if ok:
                ki[azon] = 'mert_par: %s' % ok
        return ki

    def fej_lep(self, sor):
        """A `lep` után: bármely lánc `szoveg`-írását követő `belso_fejek` származtatott cellacseréje (még nem alkalmazva),
        vagy None, ha a pozíciók nem mozdulnak, vagy géppel nem követhetők (a kiírást ekkor a `fej_bajok` állítja meg)."""
        if (sor['tabla'], sor['mezo']) != (ATEMELT.SZAKASZOK, 'szoveg'):
            return None
        t = self.tablak.tabla(sor['tabla'])
        if ATEMELT.FEJ_KOVETES not in t.oszlop:
            return None
        i = t.keres(sor['kulcs'])
        regi = t.cella(i, ATEMELT.FEJ_KOVETES)
        elozo = self.fej_elozo.get(sor['vonatkozik']) if sor['fajta'] == 'visszavonas' else None
        if elozo and elozo[1] == regi and not ATEMELT.fej_baj(elozo[0], t.cella(i, 'szoveg')):
            uj = elozo[0]                   # azóta semmi nem mozdította: pontosan a csere előtti pozíciók
        else:
            try:
                uj = ATEMELT.fej_kovetes(regi, t.cella(i, 'szoveg'), int(sor['pozicio']), sor['regi'], sor['uj'])
            except ATEMELT.FejKetertelmu as e:
                raise Hiba('%s: belso_fejek: %s: %s' % (sor['azon'], sor['kulcs'], e))
        if uj is None or uj == regi:
            return None
        return {'tabla': sor['tabla'], 'kulcs': sor['kulcs'], 'mezo': ATEMELT.FEJ_KOVETES, 'pozicio': '0', 'regi': regi,
                'uj': uj, 'vonatkozik': sor['azon'], '_index': i}

    def fej_ir(self, d):
        self.fej_elozo[d['vonatkozik']] = (d['regi'], d['uj'])
        self._ir((d['tabla'], d['_index'], d['mezo']), d['uj'])

    def fej_bajok(self, tablak):
        """A lánc által írt szakaszok, amelyeknek a `belso_fejek` mezője a `tablak` VÉGSŐ szövegében nem a saját jelére mutat."""
        ki = []
        irt = sorted({ck[1] for ck in self.eredeti if ck[0] == ATEMELT.SZAKASZOK and ck[2] in ('szoveg', ATEMELT.FEJ_KOVETES)})
        t = tablak.tabla(ATEMELT.SZAKASZOK) if irt else None
        for i in irt if irt and ATEMELT.FEJ_KOVETES in t.oszlop else ():
            baj = ATEMELT.fej_baj(t.cella(i, ATEMELT.FEJ_KOVETES), t.cella(i, 'szoveg'))
            if baj:
                ki.append('belso_fejek: strong=%s|sorszam=%s: a végső szövegben nem a jelére mutat: %s'
                          % (t.cella(i, 'strong'), t.cella(i, 'sorszam'), baj))
        return ki

    def potlo_lep(self, s):
        """A rögzített átemelt napló `metaadat` vagy `forras_hash_potlas` sora: kiváltó csere nélküli, teljes cellás írás."""
        t = self.tablak.tabla(s['tabla'])
        i = t.keres(s['kulcs'])
        cella, baj = t.cella(i, s['mezo']), None
        if s['vonatkozik'] or not s['indok'].strip() or not _PROV_RX.match(s['proveniencia']):
            baj = 'a pótló sornak `indok` és `proveniencia` kell, `vonatkozik` nem lehet'
        elif s['lanc'] == ATEMELT.THAYER_PROFIL.lanc:
            baj = self._thayer_potlas(s, i, cella)
        elif s['ok'] == ATEMELT.METAADAT:
            szakasz = s['tabla'] in SZAKASZ_TABLAK
            baj = ATEMELT.metaadat_baj(s, cella, t.cella(i, 'szoveg') if szakasz else '')
        else:
            k = kulcs_bont(s['kulcs'])
            sz = re.fullmatch('sz([0-9]+)', k.get('jelentes_szam', ''))
            if (s['tabla'], s['mezo'], k.get('szotar')) != (FORDITASOK, 'forras_hash', 'BDB') or not sz:
                baj = 'a `%s` sor csak a BDB-szakasz `forras_hash`-ére szólhat' % ATEMELT.HASH_POTLAS
            else:
                j = self.tablak.tabla(ATEMELT.SZAKASZOK).keres('strong=%s|sorszam=%s' % (k.get('strong'), sz[1]))
                tortenet = self.tortenet.get((s['lanc'], ATEMELT.SZAKASZOK, j))
                if tortenet is None or i not in tortenet['hash']:
                    baj = 'a szakaszt ez a lánc előtte nem írta'
                elif s['pozicio'] != '0' or s['regi'] != cella or s['uj'] != self._szakasz_hash(ATEMELT.SZAKASZOK, j) \
                        or s['uj'] == cella:
                    baj = 'a `regi` a cella mai értéke, az `uj` a szakasz mai SHA-1-e'
                else:
                    tortenet.setdefault('potolt', set()).add(i)
        if baj:
            raise Hiba('%s: %s' % (s['azon'], baj))
        self._ir((s['tabla'], i, s['mezo']), s['uj'])
        self.szarm_index[s['azon']] = i

    def _thayer_potlas(self, s, i, cella):
        """A `thayer` lánc pótló sorának hibája, vagy None: csak a `THAYER.FORRAS_HASH_POTLAS` 14 fordításának `forras_hash`-e."""
        k = kulcs_bont(s['kulcs'])
        sz = re.fullmatch('sz([0-9]+)', k.get('jelentes_szam', ''))
        if (s['ok'], s['tabla'], s['mezo'], k.get('szotar')) != (ATEMELT.HASH_POTLAS, FORDITASOK, 'forras_hash', 'Thayer') or not sz:
            return 'a thayer lánc pótló sora csak Thayer-fordítás `forras_hash`-ére szólhat'
        tabla, strong = THAYER.SZAKASZOK, k.get('strong')
        if (strong, sz[1]) not in THAYER.FORRAS_HASH_POTLAS:
            return 'nem a zárt lista 14 fordításának egyike: %s sz%s' % (strong, sz[1])
        j = self.tablak.tabla(tabla).keres('strong=%s|sorszam=%s' % (strong, sz[1]))
        tortenet = self.tortenet.get((s['lanc'], tabla, j))
        if tortenet is None or i not in tortenet['hash']:
            return 'a szakaszt ez a lánc előtte nem írta'
        if s['pozicio'] != '0' or s['regi'] != cella:
            return 'a `regi` nem a cella mai értéke'
        elok = [x for x in tortenet['sorok'] if x['fajta'] == 'csere' and x['azon'] not in self.visszavont]
        tapadt = THAYER.tapadt_szoveg(tortenet['alap']['szoveg'], [(x['regi'], x['uj']) for x in elok if x['ok'] == 'beszuras'],
                                      THAYER.TAPADT_ALAK.get((strong, sz[1]), ()))
        if tapadt is not None:
            tapadt = hashlib.sha1(' '.join(x for x in (tortenet['alap']['jel'], tapadt) if x).encode('utf-8')).hexdigest()
        szokoz = sum(ck == (FORDITASOK, i, 'forditas_hu') and x['ok'] == 'beszuras_szokoz' and azon not in self.visszavont
                     for azon, (x, ck, _kivett) in self.sorok.items())
        baj = THAYER.potlas_baj(strong, sz[1], s['regi'], s['uj'], self._szakasz_hash(tabla, j), tapadt, szokoz)
        if not baj:
            tortenet.setdefault('potolt_par', {})[i] = ((s['regi'], s['uj']), frozenset(x['azon'] for x in elok))
        return baj

    def elavult_hashek(self):
        """A nem követett fordítássorok, amelyek hash-e a VÉGÁLLAPOTBAN sem a szakaszé (a javítóréteg beolvasztása után a
        régi, javított szövegre készült hash már egyezik: az nem hiba)."""
        f = self.tablak.tabla(FORDITASOK)
        return sorted({x for x in self.hash_kimaradt if f.cella(x[2], 'forras_hash') != self._szakasz_hash(x[0], x[1])})

    def sajat_eredmenyen(self, ck, p, sor):
        """Az az élő naplósor, amely ugyanez a csere, és amelynek a beírt szövegére esne a [p, p+len(regi)) rész; None,
        ha nincs. Kétszer beadott csere-fájlnál (`regi` az `uj` része) ez kettőzné a szöveget."""
        cella = self.cellak.get(ck)
        poz, veg = 0, p + len(sor['regi'])
        for azon, _o, n in (cella.darabok if cella else ()):
            if azon and poz <= p and veg <= poz + n:
                x = self.sorok[azon][0]
                if (x['regi'], x['uj']) == (sor['regi'], sor['uj']):
                    return azon
            poz += n
        return None

    def valtozott_cellak(self):
        return [k for k, v in self.eredeti.items() if self.cellaertek(k) != v]


# ---------------------------------------------------------------------------
# Csere-bemenet, napló, visszajátszás
# ---------------------------------------------------------------------------
def tsv_sorok(bajtok, oszlopok, nev, zaro=()):
    """A `#` elősorok és az üres sorok nélküli adatsorok [dict]; pontos fejléc és mezőszám, különben Hiba. A `zaro`
    oszlopok a fejléc végén, a megadott sorrendben, egyenként elhagyhatók."""
    try:
        sorok = [x.rstrip('\r') for x in bajtok.decode('utf-8-sig').split('\n')]
    except UnicodeDecodeError as e:
        raise Hiba('%s: nem UTF-8: %s' % (nev, e))
    i = 0
    while i < len(sorok) and (not sorok[i] or sorok[i].startswith('#')):
        i += 1
    fej = tuple(sorok[i].split('\t')) if i < len(sorok) else ()
    tobbi = fej[len(oszlopok):]
    if fej[:len(oszlopok)] == oszlopok and tobbi == tuple(z for z in zaro if z in tobbi):
        oszlopok = fej
    if fej != oszlopok:
        raise Hiba('%s: a fejléc nem: %s' % (nev, ', '.join(oszlopok)))
    ki = []
    for n, s in enumerate(sorok[i + 1:], i + 2):
        if not s:
            continue
        m = s.split('\t')
        if len(m) != len(oszlopok):
            raise Hiba('%s %d. sor: %d mező (%d kell)' % (nev, n, len(m), len(oszlopok)))
        r = dict(zip(oszlopok, m))
        r['_sor'] = n
        ki.append(r)
    return ki


def cella_hash(szoveg):
    """A cella teljes szövegének SHA-1-e (UTF-8, normalizálás nélkül)."""
    return hashlib.sha1(szoveg.encode('utf-8')).hexdigest()


def sor_hash(r):
    """Egy sor elavulás-őr hash-e ('' = nincs): a `cella_hash` oszlop, ennek híján a `proveniencia` `cella_sha1=`
    értéke. Hibás alak vagy egymásnak ellentmondó értékek: Hiba."""
    oszlop = r.get('cella_hash') or ''
    ertekek = set(_PROV_HASH_RX.findall(r.get('proveniencia') or '')) | ({oszlop} if oszlop else set())
    for x in sorted(ertekek):
        if not _SHA_RX.fullmatch(x):
            raise Hiba('a cella-hash 40 kisbetűs hexa legyen: %r' % x)
    if len(ertekek) > 1:
        raise Hiba('a sor `cella_hash` / `cella_sha1=` értékei eltérnek: %s' % ', '.join(sorted(ertekek)))
    return ertekek.pop() if ertekek else ''


def csere_ellenoriz(r, nev):
    """Egy csere-sor alaki ellenőrzése (a tanúkapun kívül)."""
    hely = '%s %s. sor' % (nev, r.get('_sor', '?'))
    for o in ('regi', 'uj'):
        if '\r' in r[o] or '\n' in r[o] or '\t' in r[o]:
            raise Hiba('%s: tab vagy sortörés a `%s` mezőben' % (hely, o))
    if '\r' in r['tanuk'] or '\r' in r['indok']:
        raise Hiba('%s: sortörés a `tanuk` vagy `indok` mezőben' % hely)
    if not r['regi']:
        raise Hiba('%s: üres `regi` (beszúrás csak környezettel)' % hely)
    if r['regi'] == r['uj']:
        raise Hiba('%s: a `regi` és az `uj` azonos' % hely)
    m = _ELOF_RX.fullmatch(r['elofordulas'])
    if not m or not 1 <= int(m.group(1)) <= int(m.group(2)):
        raise Hiba('%s: hibás `elofordulas` (k/n): %r' % (hely, r['elofordulas']))
    if not r['indok'].strip():
        raise Hiba('%s: üres `indok`' % hely)
    if not _PROV_RX.match(r['proveniencia']):
        raise Hiba('%s: a `proveniencia` `manual` vagy `scope=…` legyen' % hely)
    tabla_csalad(r['tabla'], r['kulcs'])
    if r['mezo'] == ATEMELT.JELOSZLOP.get(r['tabla'], (None,))[0]:
        raise Hiba('%s: a `%s` naplón kívüli jeloszlop, cserével nem írható' % (hely, r['mezo']))
    kulcs_bont(r['kulcs'])
    try:
        sor_hash(r)
    except Hiba as e:
        raise Hiba('%s: %s' % (hely, e))


def elofordulasok(szoveg, resz):
    """A `resz` átfedő előfordulásainak kezdőpozíciói."""
    ki, p = [], szoveg.find(resz)
    while p >= 0:
        ki.append(p)
        p = szoveg.find(resz, p + 1)
    return ki


def _commit_ideje(gyoker, sha):
    mp = int(_git(gyoker, 'show', '-s', '--format=%ct', sha))
    return datetime.datetime.fromtimestamp(mp, datetime.timezone.utc).strftime('%Y-%m-%dT%H:%MZ')


def _most():
    return datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%MZ')


def _szarmaztatott_sor(azon, lanc, d, ts=None):
    s = dict(d)
    s.update(azon=azon, lanc=lanc, fajta='szarmaztatott', ok='szarmaztatott', tanuk='',
             indok='a szakasz forras_hash-ének újraszámolása',
             proveniencia='scope=%s | forras=eszkozok/beolvaszto/beolvaszt.py (SHA-1) | ts=%s'
             % (d['kulcs'].replace(' | ', ' '), ts or _most()))
    if d.get('_ok') == HASH_VISSZA:
        s.update(ok=HASH_VISSZA, indok='a visszavont szakaszt a fordítás forras_hash-e követi')
    if d['mezo'] == ATEMELT.FEJ_KOVETES:
        s.update(ok=ATEMELT.FEJ_KOVETES, indok='a szakasz belső fejeinek pozíciója a szöveggel elmozdult',
                 proveniencia=s['proveniencia'].replace('(SHA-1)', '(fej_kovetes)'))
    return s


def azonosito(lanc, n):
    return '%s-%05d' % (lanc, n)


def kulcs_erintkezes(tablak, cserek, nev='csere'):
    """Hiba, ha egy csere kulcsa olyan oszlopot használ, amelyet ugyanezen cserék egyike ír, és a kulcs az átírás előtti
    vagy utáni állapotban az átírt sorra illik: ugyanaz a kulcs a két állapotban két külön sort jelenthet, és azonos
    cellaszövegnél a `cella_hash` sem véd. A sorok sorrendje és a tanúkapu ítélete nem számít. `tablak`: a cserék előtti
    állapot (nem változik)."""
    kulcsok = [kulcs_bont(r['kulcs']) for r in cserek]
    irt = {(r['tabla'], r['mezo']) for r in cserek}
    fuggok = [(r, k) for r, k in zip(cserek, kulcsok) if any((r['tabla'], o) in irt for o in k)]
    if not fuggok:
        return
    fuggo_oszlopok = {(r['tabla'], o) for r, k in fuggok for o in k}
    ertekek, irok = {}, {}      # (tábla, sorindex) -> {átírt kulcsoszlop: a cella értékei}, ill. {oszlop: az író csere}
    for r, k in zip(cserek, kulcsok):
        if (r['tabla'], r['mezo']) not in fuggo_oszlopok:
            continue
        t = tablak.tabla(r['tabla'])
        if any(o not in t.oszlop for o in list(k) + [r['mezo']]):
            continue                                            # a hiányzó oszlopot a feldolgozás jelzi
        for i in t.keres_mind(k):
            halmaz = ertekek.setdefault((r['tabla'], i), {}).setdefault(r['mezo'], {t.cella(i, r['mezo'])})
            # a régi és az új alak is; a visszafelé cserélt a már beírt, újra beadott átírásé
            for x in sorted(halmaz):
                for a, b in ((r['regi'], r['uj']), (r['uj'], r['regi'])):
                    halmaz |= {x[:p] + b + x[p + len(a):] for p in (elofordulasok(x, a) if a else ())}
            irok.setdefault((r['tabla'], i), {}).setdefault(r['mezo'], r)
    index = {}                  # (tábla, kulcsoszlopok) -> {kulcsértékek: az író csere}
    for r, k in fuggok:
        oszlopok = tuple(sorted(k))
        ind = index.get((r['tabla'], oszlopok))
        if ind is None:
            ind = index[r['tabla'], oszlopok] = {}
            t = tablak.tabla(r['tabla'])
            for (tabla, i), atirt in ertekek.items():
                kozos = [o for o in oszlopok if o in atirt]
                if tabla == r['tabla'] and kozos and all(o in t.oszlop for o in oszlopok):
                    for x in itertools.product(*(sorted(atirt[o]) if o in atirt else [t.cella(i, o)] for o in oszlopok)):
                        ind.setdefault(x, (irok[tabla, i][kozos[0]], kozos[0]))
        talalt = ind.get(tuple(k[o] for o in oszlopok))
        if talalt:
            iro, oszlop = talalt
            if r['mezo'] in k:
                raise Hiba('%s %s. sor: a sor a saját kulcsának `%s` oszlopát írja át, ezért a kulcs az átírás után nem erre '
                           'a sorra illik; a sort olyan oszlopokkal kell megadni, amelyeket a csere nem ír: %s'
                           % (r.get('_fajl', nev), r.get('_sor', '?'), r['mezo'], r['kulcs']))
            raise Hiba('%s %s. sor: a kulcs `%s` oszlopát ugyanitt a(z) %s %s. sor írja át, ezért a kulcs nem egyértelmű; '
                       'a kulcsoszlopot átíró cserék külön fájlban (és külön `--terv` mappában) adandók be, a többi '
                       'csere utánuk, a mai kulccsal: %s'
                       % (r.get('_fajl', nev), r.get('_sor', '?'), oszlop, iro.get('_fajl', nev), iro.get('_sor', '?'),
                          r['kulcs']))


def cserek_alkalmazasa(allapot, cserek, lanc, kezdo, jegyzek=None, kapu=True, nev='csere', elavulas=True,
                      beirt_alaki=None, ts=None):
    """A cserék sorban. -> (új naplósorok, [(csere-sor, ok-szöveg)] elutasítottak). `kapu=False` csak a próbamódé;
    `elavulas=False` a `--terv` módé, amely a hash-t a mappa előtti állapothoz méri. `beirt_alaki`: {sorszám: azon} a már
    beírt cserével azonos, a régi szövegre szóló alaki sorok; ezek nem illő darabszámmal elavultak, nem hibásak. `ts`: a
    származtatott sorok időbélyege (alapból a futásé)."""
    if kapu and jegyzek is None:
        raise Hiba('a tanúkapuhoz jegyzék kell')
    uj_sorok, elutasitott, kezdet = [], [], {}       # kezdet: cellakulcs -> a cella e fájl előtt
    for r in cserek:
        csere_ellenoriz(r, nev)
    kulcs_erintkezes(allapot.tablak, cserek, nev)
    for r in cserek:
        hely = '%s %s. sor' % (nev, r.get('_sor', '?'))
        h = sor_hash(r) if elavulas else ''
        try:
            allapot.kulcs_atirva(r)
            ok = allapot.elavult(r, h, kezdet) if h else None
        except Hiba as e:
            raise Hiba('%s: %s' % (hely, e))
        if h:
            if ok:
                elutasitott.append((r, ok))
                continue
        if kapu:
            jo, ok = tanu_itelet(dict(r, lanc=lanc), jegyzek, allapot.tablak.gyoker)
            if not jo:
                elutasitott.append((r, ok))
                continue
            # átemelt sor idáig csak a `thayer` lánc első felvételekor jut: a régi alakot a vak ítélet és a lenyomat fedi
            atemelt = r['tanuk'].startswith(ATEMELT.JEL)
            # a listás kiesésjelnél semmi nem tűnik el (a kapu méri), ezért a régi alak próbájának nincs tárgya
            listas = kieses_tetel(r, jegyzek)
            nevre = engedely_tetel(r, jegyzek)      # a régi alakról a döntés szól
            baj = None if atemelt or listas or nevre else proba_bont(r, jegyzek)[0]
            if baj:
                elutasitott.append((r, baj))
                continue
        try:
            ck = allapot.cellakulcs(r)
            allapot.utkozes(r)          # a `regi` vizsgálata előtt: idegen lánc cellája ne `regi`-hibát adjon
            szoveg = allapot.cellaertek(ck)
            kezdet.setdefault(ck, szoveg)
            k, n = map(int, _ELOF_RX.fullmatch(r['elofordulas']).groups())
            pozik = elofordulasok(szoveg, r['regi'])
            if len(pozik) != n:
                if beirt_alaki and r.get('_sor') in beirt_alaki:
                    elutasitott.append((r, 'elavult: ez a csere már be van írva (%s), és a `regi` %d-szer áll a '
                                           'cellában, nem %d-szer' % (beirt_alaki[r['_sor']], len(pozik), n)))
                    continue
                raise Hiba('a `regi` %d-szer áll a cellában, nem %d-szer%s' % (
                    len(pozik), n, ' (lehet, hogy egy korábbi elutasított sorra épül)' if elutasitott else ''))
            mar = allapot.sajat_eredmenyen(ck, pozik[k - 1], r)
            if mar:
                raise Hiba('ez a csere már be van írva (%s); kétszer beadva kettőzné a szöveget' % mar)
            szabaly = ALAKI.szabaly_neve(r.get('tanuk') or '')
            if szabaly == 'rovidites_jel':
                allapot.korabbi_rovidites(r, ck)
            if kapu and szabaly is not None and not ALAKI.szabaly_szerint(szabaly, szoveg, pozik[k - 1], r['regi'], r['uj'],
                                                                          r['tabla'], allapot.alaki_kornyezet(szabaly, r, ck)):
                elutasitott.append((r, 'alaki_nem_szabaly: a csere nem a(z) %s szabály eredménye; tartalmi cseréhez két tanú '
                                       'kell' % szabaly))
                continue
            listas = kieses_tetel(r, jegyzek) if kapu else None
            baj = listas and kieses_hely_baj(r, listas[3], szoveg, pozik[k - 1])
            nevre = engedely_tetel(r, jegyzek) if kapu else None
            baj = baj or nevre and engedely_hely_baj(r, nevre, allapot, jegyzek)
            if baj:
                elutasitott.append((r, baj))
                continue
            if kapu and atemelt:
                baj = atemelt_szel(lanc, r['tanuk'], szoveg, pozik[k - 1], r['regi'], r['uj'])
                baj = baj and 'atemelt_szel: %s' % baj
            else:
                baj = regi_proba_baj(r, jegyzek, szoveg, pozik[k - 1]) if kapu and not listas and not nevre else None
            if baj:
                elutasitott.append((r, baj))
                continue
            baj = allapot.par_vizsgal(dict(r, lanc=lanc), szoveg, pozik[k - 1]) if kapu else None
            if baj:
                elutasitott.append((r, baj))
                continue
            sor = {o: r.get(o, '') for o in ('tabla', 'kulcs', 'mezo', 'regi', 'uj', 'ok', 'tanuk', 'indok',
                                             'proveniencia')}
            if (r.get('regi_proba') or '').strip() not in ('', '-'):    # a napló oszlopai nem változnak
                sor['indok'] += ' | régi alak próbája: %s' % r['regi_proba'].strip()
            sor.update(azon=azonosito(lanc, kezdo + len(uj_sorok)), lanc=lanc, fajta='csere',
                       pozicio=str(pozik[k - 1]), vonatkozik='')
            szarm = _lep_fejjel(allapot, sor)
            for d in szarm:
                allapot.utkozes(d)
        except Hiba as e:
            raise Hiba('%s: %s' % (hely, e))
        uj_sorok.append(sor)
        for d in szarm:
            uj_sorok.append(_szarmaztatott_sor(azonosito(lanc, kezdo + len(uj_sorok)), lanc, d, ts))
    return uj_sorok, elutasitott


def hash_potlasok(allapot, kezdo, ts):
    """A `thayer` lánc első felvételének végén a zárt lista pótló sorai (`THAYER.FORRAS_HASH_POTLAS`), alkalmazva. Ez a beadási útjuk:
    a csere-fájlban nem állhatnak, a gép állítja elő őket, és a napló lenyomata rájuk is szól. Amelyik szakaszt a lánc beszúrása nem
    írta, ahhoz sor nem készül; ha írta, de a feltétel nem áll, az Hiba."""
    lanc, tabla, ki = ATEMELT.THAYER_PROFIL.lanc, THAYER.SZAKASZOK, []
    for (strong, sorszam), (regi, uj) in sorted(THAYER.FORRAS_HASH_POTLAS.items()):
        irt = [t for (x, y, j), t in allapot.tortenet.items() if (x, y) == (lanc, tabla)
               and (allapot.tablak.tabla(tabla).cella(j, 'strong'), allapot.tablak.tabla(tabla).cella(j, 'sorszam')) == (strong, sorszam)]
        if not irt or not any(x['ok'] == 'beszuras' for x in irt[0]['sorok']):
            continue
        f = allapot.tablak.tabla(FORDITASOK)
        for i in irt[0]['hash']:
            kulcs = '|'.join('%s=%s' % (o, f.cella(i, o)) for o in ('szotar', 'strong', 'entry_id', 'jelentes_szam', 'mezo'))
            s = dict(azon=azonosito(lanc, kezdo + len(ki)), lanc=lanc, fajta='szarmaztatott', tabla=FORDITASOK, kulcs=kulcs,
                     mezo='forras_hash', pozicio='0', regi=regi, uj=uj, ok=ATEMELT.HASH_POTLAS, tanuk='', vonatkozik='',
                     indok='a fordítás a beszúrás szóköz nélküli alakjából készült, tartalma az új szövegre igaz (zárt lista, 14 fordítás)',
                     proveniencia='scope=%s | forras=eszkozok/beolvaszto/atemelt_thayer.py FORRAS_HASH_POTLAS (SHA-1) | ts=%s'
                     % (kulcs.replace('|', ' '), ts or _most()))
            allapot.potlo_lep(s)
            ki.append(s)
    return ki


def _lep_fejjel(allapot, sor):
    """Az új sor és minden származtatottja alkalmazva: a hash-sorok és utánuk a `belso_fejek` pozíciókövetése."""
    ki = allapot.lep(sor)
    fej = allapot.fej_lep(sor)
    if fej:
        allapot.fej_ir(fej)
        ki.append(fej)
    return ki


def visszavonas_sorok(allapot, x, n, indok, naplosorok=None):
    """A `x` csere-sor visszavonása (`visszavonas` sor és a származtatottai), az állapoton alkalmazva. `naplosorok`: a
    lánc eddigi sorai; ha megvan, a fordítás-hash követi a visszavont szakaszt (`hash_vissza`)."""
    lanc = x['lanc']
    if x['azon'] not in allapot.visszavont:
        allapot.utkozes(x)
    pozicio = allapot.visszavonas_helye(x['azon'])[0]
    sor = {o: x[o] for o in ('tabla', 'kulcs', 'mezo', 'ok')}
    sor.update(azon=azonosito(lanc, n), lanc=lanc, fajta='visszavonas', pozicio=str(pozicio), regi=x['uj'],
               uj=x['regi'], tanuk='', indok=indok, proveniencia='manual', vonatkozik=x['azon'])
    ki = [sor]
    rendben = allapot.hash_osszhangban(sor) if naplosorok is not None else []
    for d in _lep_fejjel(allapot, sor):
        allapot.utkozes(d)
        ki.append(_szarmaztatott_sor(azonosito(lanc, n + len(ki)), lanc, d))
    for d in allapot.hash_vissza(sor, rendben, list(naplosorok or ()) + ki):
        allapot.utkozes(d)
        allapot.hash_vissza_ir(sor, d)
        ki.append(_szarmaztatott_sor(azonosito(lanc, n + len(ki)), lanc, d))
    return ki


class Naplo:
    def __init__(self, lanc, alap, sorok, bajtok):
        self.lanc, self.alap, self.sorok, self.bajtok = lanc, alap, sorok, bajtok

    @classmethod
    def uj(cls, lanc, alap):
        fej = '%s | lanc=%s | alap=%s | fogyasztó nem olvassa\n%s\n' % (NAPLO_CIM, lanc, alap,
                                                                        '\t'.join(NAPLO_OSZLOPOK))
        return cls(lanc, alap, [], fej.encode('utf-8'))

    @classmethod
    def ertelmez(cls, bajtok, nev):
        elso = bajtok.split(b'\n', 1)[0].decode('utf-8', errors='replace').rstrip('\r')
        mezok = dict(x.split('=', 1) for x in elso.split(' | ')[1:] if '=' in x)
        lanc, alap = mezok.get('lanc', ''), mezok.get('alap', '')
        if not elso.startswith(NAPLO_CIM) or not _LANC_RX.fullmatch(lanc) or not _SHA_RX.fullmatch(alap):
            raise Hiba('%s: nem beolvasztási napló (hibás első sor)' % nev)
        sorok = tsv_sorok(bajtok, NAPLO_OSZLOPOK, nev)
        for n, s in enumerate(sorok, 1):
            del s['_sor']
            if s['azon'] != azonosito(lanc, n) or s['lanc'] != lanc or \
                    s['fajta'] not in ('csere', 'visszavonas', 'szarmaztatott') or not s['pozicio'].isdigit():
                raise Hiba('%s: a %d. naplósor hibás (%s)' % (nev, n, s['azon']))
        return cls(lanc, alap, sorok, bajtok)

    @classmethod
    def olvas(cls, ut):
        bajtok = fajl_bajtok(ut)
        if bajtok is None:
            raise Hiba('nincs ilyen napló: %s' % ut)
        return cls.ertelmez(bajtok, os.path.basename(ut))

    def bovitve(self, uj_sorok):
        eol = '\r\n' if b'\r\n' in self.bajtok else '\n'
        b = self.bajtok
        if not b.endswith(b'\n'):
            b += eol.encode('ascii')
        b += ''.join('\t'.join(s[o] for o in NAPLO_OSZLOPOK) + eol for s in uj_sorok).encode('utf-8')
        return Naplo(self.lanc, self.alap, self.sorok + [{o: s[o] for o in NAPLO_OSZLOPOK} for s in uj_sorok], b)

    def tablak(self):
        return {s['tabla'] for s in self.sorok}

    def fejmezok(self):
        elso = self.bajtok.split(b'\n', 1)[0].decode('utf-8', errors='replace').rstrip('\r')
        return dict(x.split('=', 1) for x in elso.split(' | ')[1:] if '=' in x)


class Rogzitett:
    """Egy lánc sora az `atemelt_naplok.tsv`-ben és a napló rögzített eleje. `hiba`: miért nem érvényes (None: érvényes);
    érvénytelennél minden engedély üres. `felvetel`: a lenyomat rögzített, de a napló még nincs meg (csak a `thayer` láncnál)."""

    def __init__(self, gyoker, hiba, sorok=(), fej=None, alap=None, engedely=((), None), felvetel=False):
        self.felvetel = felvetel
        self.hiba, self.sorok = hiba, {s['azon']: s for s in sorok}
        fej = fej or {}
        self.gyoker, self.alap = gyoker, alap
        self.engedelyek, self.engedely_hiba = engedely
        self._ellenorzott, self._allapotok, self._cellasorok = None, {}, None
        self._versek, self._strongok = None, None
        self._nyers_tablak = None       # az alap commit táblái, csak olvasásra
        self.uj_oszlopok, self.fejsorok = {}, tuple(x for x in fej.get('fejsor', '').split(',') if x)
        for x in fej.get('uj_oszlop', '').split(','):
            if x:
                tabla, _, oszlop = x.partition(':')
                if oszlop not in ATEMELT.UJ_OSZLOPOK.get(tabla, ()):
                    raise Hiba('az átemelt napló nem engedett új oszlopot kér: %s' % x)
                self.uj_oszlopok.setdefault(tabla, []).append(oszlop)
        if set(self.fejsorok) - set(ATEMELT.FEJSOROK):
            raise Hiba('az átemelt napló nem engedett fejsort kér: %s' % ', '.join(self.fejsorok))
        self._mai = Tablak(gyoker)

    def mai_cella(self, sor):
        try:
            t = self._mai.tabla(sor['tabla'])
            return t.cella(t.keres(sor['kulcs']), sor['mezo'])
        except Hiba:
            return ''

    def engedely_allapot(self, jegyzek):
        """{cella: [(listasor, a `regi` nyers helye | None, hiba | None)]}: a listasorok saját igazolása, futásonként egyszer."""
        if self._ellenorzott is None:
            self._ellenorzott = collections.defaultdict(list)
            for e in self.engedelyek:
                self._ellenorzott[_cellanev(e)].append((e,) + self._engedely_hely(e, jegyzek))
        return self._ellenorzott

    def _engedely_hely(self, e, jegyzek):
        try:
            nyers = self._nyers(e)
        except Hiba as x:
            return None, 'a nyers cella nem olvasható (%s)' % x
        if cella_hash(nyers) != e['cella_hash']:
            return None, 'a `cella_hash` nem a nyers celláé'
        pozik, n = elofordulasok(nyers, e['regi']), int(e['elofordulas'])
        if n > len(pozik):
            return None, 'a `regi` %d-szer áll a nyers cellában, a %d. előfordulás nincs meg' % (len(pozik), n)
        if ATEMELT.bdb_idezetben(nyers, pozik[n - 1], e['regi'], e['uj']):
            return None, '[BDB: …] idézeten belül engedély nem adható'
        baj = ATEMELT.engedely_baj(e, kulcs_bont(e['kulcs']).get('strong'), tanu_bont(e['bizonyitek']), jegyzek.idezet_megvan,
                                   self.karoli_szamok, lambda k, m, s: s in self.vers_strongjai(jegyzek, k, m))
        return pozik[n - 1], baj

    def karoli_szamok(self, konyv, szam):
        """A könyv `szam` MT-számú versének Károli-számai a meglévő megfeleltetésből (`ATEMELT.VERSTABLA` `igehely_mt`; üres
        mezőnél a Károli-szám maga az MT-szám); hiányzó tábla vagy vers: üres."""
        if self._versek is None:
            self._versek = collections.defaultdict(set)
            b = fajl_bajtok(os.path.join(self.gyoker, *ATEMELT.VERSTABLA.split('/'))) or b''
            sorok = [x.rstrip('\r').split('\t') for x in b.decode('utf-8-sig').split('\n') if x.strip() and x[0] != '#']
            for m in sorok[1:]:
                d = dict(zip(sorok[0], m))
                hely = ATEMELT.vers_bont(d.get('igehely_karoli', ''))
                if hely:
                    self._versek[hely[0], d.get('igehely_mt') or hely[1]].add(hely[1])
        return self._versek.get((konyv, szam), set())

    def vers_strongjai(self, jegyzek, konyv, szam):
        """A Károli-számú vers Strong-számai a `TAHOT` tanú fájljából."""
        if self._strongok is None:
            index, fejek = jegyzek._tsv_index('TAHOT')
            self._strongok = collections.defaultdict(set)
            for hely, sorok in index.items():
                h = ATEMELT.vers_bont(hely)
                for ut, s in sorok if h else ():
                    self._strongok[h].add(s.rstrip('\r').split('\t')[fejek[ut].index('Strong-szám')])
        return self._strongok.get((konyv, szam), set())

    def _nyers(self, sor):
        if self._nyers_tablak is None:
            self._nyers_tablak = Tablak(self.gyoker, git_olvaso(self.gyoker, self.alap))
        t = self._nyers_tablak.tabla(sor['tabla'])
        return t.cella(t.keres(sor['kulcs']), sor['mezo'])

    def _sor_elotti_allapot(self, sor):
        """(a cella szövege, karakterenként a nyers sorszám) a rögzített napló `sor` sora előtt; None, ha nem játszható le."""
        cella = _cellanev(sor)
        if cella not in self._allapotok:
            ki, kivett = {}, {}
            szoveg = self._nyers(sor)
            honnan = list(range(len(szoveg)))
            if self._cellasorok is None:
                self._cellasorok = collections.defaultdict(list)
                for x in self.sorok.values():
                    self._cellasorok[_cellanev(x)].append(x)
            for x in self._cellasorok.get(cella, ()):
                p, regi, uj = int(x['pozicio']), x['regi'], x['uj']
                if szoveg[p:p + len(regi)] != regi:
                    break
                ki[x['azon']] = szoveg, honnan
                if x['fajta'] == 'visszavonas' and x['vonatkozik'] in kivett:
                    uj_honnan = kivett[x['vonatkozik']]
                else:
                    uj_honnan = [None] * len(uj)
                    for a, b, n in difflib.SequenceMatcher(None, regi, uj, autojunk=False).get_matching_blocks():
                        uj_honnan[b:b + n] = honnan[p + a:p + a + n]
                kivett[x['azon']] = honnan[p:p + len(regi)]
                szoveg, honnan = szoveg[:p] + uj + szoveg[p + len(regi):], honnan[:p] + uj_honnan + honnan[p + len(regi):]
            self._allapotok[cella] = ki
        return self._allapotok[cella].get(sor['azon'])

    def torles(self, sor, jegyzek):
        """(a sor `regi`-je az engedélyezett törlések után, [felhasznált listasorok], megjegyzés a bukáshoz)."""
        cella = _cellanev(sor)
        sajat = self.engedely_allapot(jegyzek).get(cella)
        if not sajat:
            return sor['regi'], [], self.engedely_hiba or ''
        hibak = '; '.join('a lista %d. sora: %s' % (e['_sor'], baj) for e, _a, baj in sajat if baj)
        try:
            allapot = self._sor_elotti_allapot(sor)
        except Hiba as x:
            return sor['regi'], [], str(x)
        if allapot is None:
            return sor['regi'], [], 'a cella a sor előtt nem játszható le'
        regi, hasznalt = ATEMELT.torles_alkalmazasa(allapot[0], allapot[1], int(sor['pozicio']), len(sor['regi']), sor['uj'],
                                                    [(e, a) for e, a, baj in sajat if not baj])
        return regi, hasznalt, hibak or ('' if hasznalt else 'a cella listasora nem ezen az előforduláson, vagy nem ezt a '
                                                              'változást engedi')


def engedely_lista(gyoker, j):
    """(az engedélylista sorai, hiba) a jegyzéksor lenyomata szerint. Hibánál a sorok listája üres: egy engedély sem él."""
    b = fajl_bajtok(os.path.join(gyoker, *ATEMELT.ENGEDELY.split('/')))
    if '-' in (j['engedely'], j['engedely_bajt'], j['engedely_sha1']):
        return [], None if b is None else 'a lenyomata nincs kitöltve a jegyzékben'
    if b is None:
        return [], 'nincs meg: %s' % ATEMELT.ENGEDELY
    b = _lf(b)
    if (str(len(b)), hashlib.sha1(b).hexdigest()) != (j['engedely_bajt'], j['engedely_sha1']):
        return [], 'nem a rögzített lista (lenyomat-eltérés): %s' % ATEMELT.ENGEDELY
    try:
        return _engedely_sorok(b), None
    except Hiba as e:
        return [], str(e)


def _engedely_sorok(b):
    """A lista sorai; hibás alak, ismeretlen fajta vagy duplikált sor: Hiba (az egész lista)."""
    if not b.startswith(b'# ') or b'\r' in b or not b.endswith(b'\n'):
        raise Hiba('%s: az első sor `# ` fejléc, a sorvég LF' % ATEMELT.ENGEDELY)
    sorok = tsv_sorok(b, ATEMELT.ENGEDELY_OSZLOPOK, ATEMELT.ENGEDELY)
    latott = set()
    for e in sorok:
        hely = '%s %d. sor' % (ATEMELT.ENGEDELY, e['_sor'])
        if e['fajta'] not in ATEMELT.FAJTAK:
            raise Hiba('%s: ismeretlen fajta: %s' % (hely, e['fajta']))
        kezi = e['hely_ellenorzes']
        if e['fajta'] in ATEMELT.HELYET_IGAZOLO:
            if not kezi.startswith(ATEMELT.KEZI_ELEJE) or not kezi[len(ATEMELT.KEZI_ELEJE):].strip():
                raise Hiba('%s: hibás alak: a `hely_ellenorzes` oszlop `%s` sornál „%s<szöveg>”' % (hely, e['fajta'], ATEMELT.KEZI_ELEJE))
        elif kezi != '-':
            raise Hiba('%s: hibás alak: a `hely_ellenorzes` oszlop `%s` sornál pontosan „-”' % (hely, e['fajta']))
        if not _SHA_RX.fullmatch(e['cella_hash']) or not re.fullmatch('[1-9][0-9]*', e['elofordulas']) \
                or not ATEMELT.mezo_illik(ATEMELT.CSERE_MEZOK, e) or not e['bizonyitek'] \
                or not e['regi'] or e['regi'] == e['uj'] \
                or e['fajta'] != 'konyvcsere' and ATEMELT.puszta_torles(e['regi'], e['uj']) is None:
            raise Hiba('%s: hibás alak (tábla/mező, cella_hash, elofordulas, bizonyitek, vagy az `uj` nem puszta törlés)' % hely)
        azonossag = _cellanev(e) + (e['regi'], e['elofordulas'])
        if azonossag in latott:
            raise Hiba('%s: duplikált sor' % hely)
        latott.add(azonossag)
    return sorok


def engedely_hibak(gyoker, jegyzek):
    """Az engedélylista hibái: a lista maga, és minden sora, amely a rögzített napló egyetlen sorához sem tartozik."""
    if not os.path.isfile(os.path.join(gyoker, *ATEMELT.NAPLO.split('/'))):
        return []
    if not hasattr(jegyzek, 'atemelt'):
        jegyzek.atemelt = rogzitett(gyoker)
    r = jegyzek.atemelt
    if r is None:
        return []
    if r.engedely_hiba:
        return ['engedélylista: %s' % r.engedely_hiba]
    if r.hiba or not r.engedelyek:
        return []
    hasznalt = set()
    for s in r.sorok.values():
        if s['fajta'] == 'csere' and s['tanuk'].startswith(ATEMELT.JEL) and \
                s['tanuk'][len(ATEMELT.JEL):].partition(' ;; ')[0] in ATEMELT.MEGTARTOTT + ATEMELT.IGAZOLANDO:
            hasznalt |= {e['_sor'] for e in r.torles(s, jegyzek)[1]}
    return ['engedélylista: használatlan sor (a lista %d. sora): %s %s %s „%s” → „%s” (%s)%s' % (
        e['_sor'], e['tabla'], e['kulcs'], e['mezo'], e['regi'], e['uj'], e['fajta'], ': %s' % baj if baj else '')
        for e, _a, baj in sorted((x for c in r.engedely_allapot(jegyzek).values() for x in c), key=lambda x: x[0]['_sor'])
        if e['_sor'] not in hasznalt]


def _jegyzeksor(gyoker, profil=ATEMELT.BDB_PROFIL):
    """A profil sora az `atemelt_naplok.tsv`-ben; None, ha nincs jegyzék vagy (a `thayer` láncnál) nincs sora; más tartalomnál
    Hiba. Láncanként egy sor, a `PROFILOK` sorrendjében, a `bdb_pr` láncé kötelező."""
    jegyzek = fajl_bajtok(os.path.join(gyoker, *ATEMELT.JEGYZEK_UT.split('/')))
    if jegyzek is None:
        return None
    nev = os.path.basename(ATEMELT.JEGYZEK_UT)
    sorok = tsv_sorok(jegyzek, ATEMELT.JEGYZEK_OSZLOPOK, nev)
    if not 1 <= len(sorok) <= len(ATEMELT.PROFILOK) or any(
            [s[o] for o in ('lanc', 'naplo', 'dontes', 'tilto')] != [p.lanc, p.naplo, p.dontes, p.tilto]
            or s['engedely'] not in ({p.engedely, '-'} if p.engedely else {'-'})
            or not p.engedely and (s['engedely_bajt'], s['engedely_sha1']) != ('-', '-')
            for s, p in zip(sorok, ATEMELT.PROFILOK)):
        raise Hiba('%s: láncanként pontosan egy sor lehet, ebben a sorrendben: %s; mindegyik a lánc naplójával, tiltó- és '
                   'engedélylistájával, a szerkesztő döntésével' % (nev, '; '.join(
                       '%s (%s)' % (p.lanc, p.dontes) for p in ATEMELT.PROFILOK)))
    return next((s for s in sorok if s['lanc'] == profil.lanc), None)


def tiltolista(gyoker, profil=ATEMELT.BDB_PROFIL, felvetel=False, rogzitve=True):
    """(a lánc tiltólistájának sorai, hiba). Ha a gyökérben nincs meg a lánc naplója, üres és hibátlan; ha van, vagy épp most
    készül (`felvetel`), a listának a jegyzékben rögzített lenyomattal (LF sorvéggel, a teljes fájlra) és legalább egy sorral
    ott kell állnia. `rogzitve=False` (a `lenyomat --csere`): a lenyomat még nem számít."""
    if not felvetel and not os.path.isfile(os.path.join(gyoker, *profil.naplo.split('/'))):
        return [], None
    j, nev = _jegyzeksor(gyoker, profil) if rogzitve else None, os.path.basename(ATEMELT.JEGYZEK_UT)
    if j is None and rogzitve:
        return [], 'nincs jegyzék%s: %s' % ('' if profil is ATEMELT.BDB_PROFIL else 'sor (%s)' % profil.lanc, ATEMELT.JEGYZEK_UT)
    b = fajl_bajtok(os.path.join(gyoker, *profil.tilto.split('/')))
    if b is None:
        return [], 'nincs meg: %s' % profil.tilto
    b = _lf(b)
    try:
        sorok = tsv_sorok(b, ATEMELT.TILTO_OSZLOPOK, profil.tilto)
        for s in sorok:
            s['_barmely'] = profil is not ATEMELT.BDB_PROFIL and s['uj'] == ATEMELT.BARMELY
    except Hiba as e:
        return [], str(e)
    hiba = None
    if not sorok:
        hiba = 'üres: %s' % profil.tilto
    elif any(not s['regi'] or s['regi'] == s['uj'] for s in sorok) and not rogzitve:
        hiba = 'üres vagy változatlan csere a listán: %s' % profil.tilto
    elif not rogzitve:
        pass
    elif not _SHA_RX.fullmatch(j['tilto_sha1']) or not re.fullmatch('[1-9][0-9]*', j['tilto_bajt']):
        hiba = '%s: a tiltólista lenyomata nincs kitöltve' % nev
    elif (str(len(b)), hashlib.sha1(b).hexdigest()) != (j['tilto_bajt'], j['tilto_sha1']):
        hiba = 'nem a rögzített lista (lenyomat-eltérés): %s' % profil.tilto
    elif any(not s['regi'] or s['regi'] == s['uj'] for s in sorok):
        hiba = 'üres vagy változatlan csere a listán: %s' % profil.tilto
    return sorok, hiba


def tilto_talalatok(gyoker, tilto, vegso, profil=ATEMELT.BDB_PROFIL, alap=None):
    """[(tiltólista-sor, a nyers szöveg helyei, [azon])]: a listán álló, élő cserék. A lánc naplójának alapján álló (nyers;
    `alap`: a most készülő naplóé) és a `vegso` táblák szövegének nettó változását nézi (`atemelt.tilto_el`), bármelyik lánc írta; az azonosítók a cella élő
    naplósorai, elsőként amelyek a tiltott alakot érintik."""
    if not tilto:
        return []
    nyers = Tablak(gyoker, git_olvaso(gyoker, alap or Naplo.olvas(os.path.join(gyoker, *profil.naplo.split('/'))).alap))
    ki, elo = [], None
    for t in tilto:
        a, b = nyers.tabla(t['tabla']), vegso.tabla(t['tabla'])
        szoveg = a.cella(a.keres(t['kulcs']), t['mezo'])
        helyek = ATEMELT.tilto_el(t, szoveg, b.cella(b.keres(t['kulcs']), t['mezo']))
        if helyek is None:
            raise Hiba('a lista %d. sorának `regi` alakja nem áll a nyers szövegben (%s %s): ezt a sort a kapu nem tudná mérni'
                       % (t['_sor'], t['kulcs'], t['mezo']))
        if helyek:
            elo = _elo_cserek(gyoker) if elo is None else elo
            sorok = elo.get(_cellanev(t), [])
            erint = [s['azon'] for s in sorok if t['regi'] in s['regi'] or t['uj'] in s['uj'] or s['regi'] in t['regi']]
            ki.append((t, helyek, erint or [s['azon'] for s in sorok]))
    return ki


def _cellanev(s):
    return s['tabla'], frozenset(s['kulcs'].split('|')), s['mezo']


def _elo_cserek(gyoker):
    """{cella: [élő csere-sor]} a gyökér minden szabványos naplójából."""
    ki = collections.defaultdict(list)
    for ut in szabvanyos_naplok(gyoker):
        sorok = Naplo.olvas(ut).sorok
        halott = {s['vonatkozik'] for s in sorok if s['fajta'] == 'visszavonas'}
        for s in sorok:
            if s['fajta'] == 'csere' and s['azon'] not in halott:
                ki[_cellanev(s)].append(s)
    return ki


def tilto_naplosorok(tilto, naplosorok):
    """[(tiltólista-sor, [azon])] a sorok saját tartalma szerint: ha a visszajátszás elbukott, a tábla nem tanúja a naplónak."""
    ki, elo = [], collections.defaultdict(list)
    halott = {s['vonatkozik'] for s in naplosorok if s['fajta'] == 'visszavonas'}
    for s in naplosorok:
        if s['fajta'] == 'csere' and s['azon'] not in halott:
            elo[_cellanev(s)].append(s)
    for t in tilto:
        azonok = [s['azon'] for s in elo.get(_cellanev(t), ()) if ATEMELT.azonos_csere(t, s['regi'], s['uj'])]
        if azonok:
            ki.append((t, azonok))
    return ki


def _tilto_szoveg(t, azonok):
    return 'tiltólistás csere él: %s: %s %s %s: „%s” → „%s” (%s; %s; a lista %d. sora)' % (
        ', '.join(azonok), t['tabla'], t['kulcs'], t['mezo'], t['regi'], t['uj'], t['ok'], t['forras'], t['_sor'])


def tilto_hibak(gyoker, tablak, naplosorok=()):
    """A tiltólista-kapu hibái a mért láncok tábláira (`tablak`), a mai tartalmukon, bármelyik lánc írta; `naplosorok`: a vissza
    nem játszható naplók sorai, a saját tartalmuk szerint. A lista épsége mindig kell."""
    ki = []
    for profil in ATEMELT.PROFILOK:
        sorok, hiba = tiltolista(gyoker, profil)
        sorok = [t for t in sorok if t['tabla'] in tablak]
        ki += ['tiltólista: %s' % hiba] if hiba else []
        try:
            talalat = [(t, azonok) for t, _helyek, azonok in tilto_talalatok(gyoker, sorok, Tablak(gyoker), profil)]
        except Hiba as e:
            ki.append('tiltólista: %s' % e)
            talalat = []
        van = {t['_sor'] for t, _a in talalat}
        talalat += [x for x in tilto_naplosorok(sorok, naplosorok) if x[0]['_sor'] not in van]
        ki += [_tilto_szoveg(t, azonok) for t, azonok in talalat]
    return ki


def rogzitett(gyoker, profil=ATEMELT.BDB_PROFIL, uj_bajtok=None):
    """A lánc rögzített átemelt naplója (`Rogzitett`); None, ha nincs jegyzéksora. A hash a napló első `bajt` bájtjának
    SHA-1-e, LF sorvéggel. `uj_bajtok`: a még ki nem írt napló, ha a fájl nincs meg."""
    j, nev = _jegyzeksor(gyoker, profil), os.path.basename(ATEMELT.JEGYZEK_UT)
    if j is None:
        return None
    db, sha, engedely = j['bajt'], j['sha1'], engedely_lista(gyoker, j) if profil.engedely else ((), None)
    if not _SHA_RX.fullmatch(sha) or not re.fullmatch('[1-9][0-9]*', db):
        return Rogzitett(gyoker, '%s: a napló hash-e nincs kitöltve' % nev, engedely=engedely)
    bajtok = fajl_bajtok(os.path.join(gyoker, *profil.naplo.split('/')))
    felvetel = bajtok is None and uj_bajtok is None and profil is not ATEMELT.BDB_PROFIL
    eleje = _lf((uj_bajtok if bajtok is None else bajtok) or b'')[:int(db)]
    if len(eleje) != int(db) or not eleje.endswith(b'\n') or hashlib.sha1(eleje).hexdigest() != sha:
        return Rogzitett(gyoker, '%s: a napló eleje nem a rögzített (hash-eltérés): %s' % (nev, profil.naplo),
                         engedely=engedely, felvetel=felvetel)
    n = Naplo.ertelmez(eleje, profil.naplo)
    if n.lanc != profil.lanc:
        raise Hiba('%s: a napló lánca %s' % (nev, n.lanc))
    _fejkeres_ellenoriz(n, profil)
    return Rogzitett(gyoker, None, n.sorok, n.fejmezok(), n.alap, engedely)


def _fejkeres_ellenoriz(n, profil):
    if profil is not ATEMELT.BDB_PROFIL and {'uj_oszlop', 'fejsor', 'fajta'} & set(n.fejmezok()):
        raise Hiba('a %s napló fejléce engedélyt nem kérhet' % profil.lanc)


def lenyomat(gyoker, naplo_ut, uj_naplo=None):
    """(bajt, sha1, tilto_bajt, tilto_sha1, engedely_bajt, engedely_sha1): az `atemelt_naplok.tsv` kitöltendő mezői a napló, a
    tiltólista és az engedélylista mai teljes tartalmára; engedélylista nélkül az utolsó kettő „-”. `uj_naplo`: a még ki nem
    írt napló (`naplo_tervezet`)."""
    profil = next((p for p in ATEMELT.PROFILOK if _azonos_ut(naplo_ut, os.path.join(gyoker, *p.naplo.split('/')))), None)
    if profil is None:
        raise Hiba('csak ezek rögzíthetők: %s' % ', '.join(p.naplo for p in ATEMELT.PROFILOK))
    n = uj_naplo or Naplo.olvas(naplo_ut)
    b = _lf(n.bajtok)
    if n.lanc != profil.lanc or not b.endswith(b'\n'):
        raise Hiba('a napló lánca nem %s, vagy az utolsó sora nincs lezárva' % profil.lanc)
    _fejkeres_ellenoriz(n, profil)
    Rogzitett(gyoker, None, (), n.fejmezok())               # a fejléc engedélykéréseinek ellenőrzése
    t = _lf(fajl_bajtok(os.path.join(gyoker, *profil.tilto.split('/'))) or b'')
    if not t or not tsv_sorok(t, ATEMELT.TILTO_OSZLOPOK, profil.tilto):
        raise Hiba('hiányzó vagy üres tiltólista: %s' % profil.tilto)
    if not profil.engedely:
        return len(b), hashlib.sha1(b).hexdigest(), len(t), hashlib.sha1(t).hexdigest(), '-', '-'
    e = fajl_bajtok(os.path.join(gyoker, *ATEMELT.ENGEDELY.split('/')))
    if e is not None:
        e = _lf(e)
        _engedely_sorok(e)
    return (len(b), hashlib.sha1(b).hexdigest(), len(t), hashlib.sha1(t).hexdigest()) \
        + (('-', '-') if e is None else (len(e), hashlib.sha1(e).hexdigest()))


def visszajatssz(allapot, sorok, felvett=None):
    """A naplósorok lejátszása; a származtatott sorok újraszámolva, pontos egyezéssel. Eltérésnél Hiba. A pótló sorokat
    (`metaadat`, `forras_hash_potlas`) a motor csak ellenőrzi: a rögzített átemelt napló saját sorai lehetnek. `felvett`: a
    `thayer` lánc első, még ki nem írt naplójának rögzített lenyomata."""
    i, rogz_lanc = 0, {}
    while i < len(sorok):
        s = sorok[i]
        if s['fajta'] == 'szarmaztatott' and s['ok'] in ATEMELT.POTLO_OKOK:
            profil = ATEMELT.profil(s['lanc'])
            if profil.lanc not in rogz_lanc:
                rogz_lanc[profil.lanc] = felvett or rogzitett(allapot.tablak.gyoker, profil)
            rogz = rogz_lanc[profil.lanc]
            if rogz is None or rogz.hiba or rogz.sorok.get(s['azon']) != s:
                raise Hiba('%s: `%s` sor csak a rögzített átemelt naplóban állhat%s'
                           % (s['azon'], s['ok'], ' (%s)' % rogz.hiba if rogz and rogz.hiba else ''))
            allapot.potlo_lep(s)
            i += 1
            continue
        if s['fajta'] == 'szarmaztatott':
            raise Hiba('%s: származtatott sor kiváltó nélkül (vagy fölös)' % s['azon'])
        rendben = allapot.hash_osszhangban(s) if s['fajta'] == 'visszavonas' else []
        vart = allapot.lep(s)
        for j, d in enumerate(vart, 1):
            x = sorok[i + j] if i + j < len(sorok) else None
            if x is None or x['fajta'] != 'szarmaztatott' or any(
                    x[o] != d[o] for o in ('tabla', 'kulcs', 'mezo', 'pozicio', 'regi', 'uj', 'vonatkozik')):
                raise Hiba('%s: a várt származtatott sor hiányzik vagy eltér (%s)' % (s['azon'], d['kulcs']))
            allapot.szarm_index[x['azon']] = d['_index']
        i += 1 + len(vart)
        x = sorok[i] if i < len(sorok) else None
        # a visszavonás a csere előtti pozíciót állítja vissza: ha a csere mozdította, a visszaállító sor kötelező
        if s['fajta'] == 'visszavonas' and s['vonatkozik'] in allapot.fej_elozo and not (
                x and x['fajta'] == 'szarmaztatott' and x['ok'] == ATEMELT.FEJ_KOVETES) and allapot.fej_lep(s):
            raise Hiba('%s: a visszavonás nem állította vissza a `belso_fejek` pozícióit' % s['azon'])
        if x and x['fajta'] == 'szarmaztatott' and x['ok'] == ATEMELT.FEJ_KOVETES:      # elhagyható, de csak a számolt lehet
            d = allapot.fej_lep(s)
            if d is None or any(x[o] != d[o] for o in ('tabla', 'kulcs', 'mezo', 'pozicio', 'regi', 'uj', 'vonatkozik')):
                raise Hiba('%s: a `%s` sor nem a gép számolta pozíciókövetés' % (x['azon'], ATEMELT.FEJ_KOVETES))
            allapot.fej_ir(d)
            allapot.szarm_index[x['azon']] = d['_index']
            i += 1
        # elhagyható (a rögzített visszavonásoknál nincs), de csak a gép számolta lehet
        while s['fajta'] == 'visszavonas' and i < len(sorok) and sorok[i]['fajta'] == 'szarmaztatott' \
                and sorok[i]['ok'] == HASH_VISSZA:
            x = sorok[i]
            d = next((d for d in allapot.hash_vissza(s, rendben, sorok[:i]) if all(
                x[o] == d[o] for o in ('tabla', 'kulcs', 'mezo', 'pozicio', 'regi', 'uj', 'vonatkozik'))), None)
            if d is None:
                raise Hiba('%s: a `%s` sor nem a gép számolta hash-követés' % (x['azon'], HASH_VISSZA))
            allapot.hash_vissza_ir(s, d)
            allapot.szarm_index[x['azon']] = d['_index']
            i += 1
    return allapot


# ---------------------------------------------------------------------------
# Idegen láncok
# ---------------------------------------------------------------------------
# Egy idegen lánc nem nulla hatása egy cellán: a sorai naplósorrendben, az élő cseréi és a korábbi (alap előtti)
# cserét visszavonó sorai; a lánc neve, alapja és naplójának útja.
Hatas = collections.namedtuple('Hatas', 'sorok elo vissza lanc alap ut')


def _sajat_visszajatszas(gyoker, naplo):
    """Egy lánc saját állapota: az alap commitja + a saját sorai."""
    return visszajatssz(Allapot(Tablak(gyoker, git_olvaso(gyoker, naplo.alap))), naplo.sorok)


_SORINDEX_CACHE = {}


def _sorindexek(gyoker, naplo):
    """{azon: táblasor-index} egy lánc minden sorára, a saját visszajátszásából: a kulcs abban az állapotban érvényes,
    amelyben a sor íródott; a mai táblában (kulcsoszlop átírása után) másik sorra is illhet."""
    kulcs = (os.path.abspath(gyoker), naplo.alap, hashlib.sha1(naplo.bajtok).hexdigest())
    if kulcs not in _SORINDEX_CACHE:
        try:
            a = _sajat_visszajatszas(gyoker, naplo)
        except Hiba as e:
            raise Hiba('idegen lánc: %s: visszajátszás: %s' % (naplo.lanc, e))
        ki = dict(a.szarm_index)
        for s in naplo.sorok:
            if s['fajta'] != 'szarmaztatott':
                ki[s['azon']] = a.sorok[s['azon'] if s['fajta'] == 'csere' else s['vonatkozik']][1][1]
        _SORINDEX_CACHE[kulcs] = ki
    return _SORINDEX_CACHE[kulcs]


def _nem_commitolt_szoveg(hatasok, meglevo):
    """`meglevo`: a saját láncnak már van sora, tehát az alapja a commit után sem tartalmazza az idegen sorokat."""
    szoveg = ('a(z) %s lánc sorai nincsenek commitolva: előbb commitold'
              % ', '.join(sorted({h.lanc for h in hatasok})))
    if meglevo:
        szoveg += ('; utána a csere új láncnévvel adható be, visszavonáshoz pedig előbb az idegen sor vonandó vissza (%s)'
                   % ', '.join(sorted({a for h in hatasok for a in h.elo + h.vissza})))
    return szoveg


def _tovabbi_lancok(idegen, sajat_utak=()):
    """{naplóút: lánc}: a nem nulla hatású idegen láncok, a megadott naplók nélkül."""
    return {h.ut: h.lanc for hatasok in idegen.values() for h in hatasok
            if not any(_azonos_ut(h.ut, x) for x in sajat_utak)}


def _lanc_kornyezet(allapot, gyoker, naplo_ut, meglevo_sorok):
    """Az ütközés-üzenetekhez: a saját napló helye és meglévő sorai, és hogy az idegen maradék commitolva van-e."""
    allapot.gyoker = gyoker
    szabvanyos = next((x for x in szabvanyos_naplok(gyoker) if _azonos_ut(x, naplo_ut)), None)
    if szabvanyos:
        allapot.naplo_rel = os.path.relpath(szabvanyos, gyoker).replace(os.sep, '/')
    allapot.regi_azonok = {s['azon'] for s in meglevo_sorok}
    allapot.head = commit_sha(gyoker, 'HEAD') if allapot.idegen else None


def szabvanyos_naplok(gyoker):
    return sorted(glob.glob(os.path.join(glob.escape(gyoker), *NAPLO_MAPPA.split('/'), '*', 'naplo.tsv')))


def _alapbeli_sorok(gyoker, sha, rel):
    """A napló sorai a `sha` commitban; ott még nem létező naplónál üres (a git hibája Hiba marad)."""
    kulcs = (os.path.abspath(gyoker), sha, rel, 'naplósorok')
    if kulcs not in _GIT_CACHE:
        van = _git(gyoker, 'ls-tree', '--name-only', sha, '--', rel).strip()
        _GIT_CACHE[kulcs] = Naplo.ertelmez(git_olvaso(gyoker, sha)(rel), rel).sorok if van else []
    return _GIT_CACHE[kulcs]


def idegen_hatasok(gyoker, naplo_ut, alap, nevek):
    """{(tábla, sorindex, mező): [Hatas]}: a többi szabványos helyű napló `alap` utáni, nem nulla hatású sorai a `nevek`
    táblák cellái szerint. A sorindexet mindig az idegen lánc saját visszajátszása adja (`_sorindexek`)."""
    ki = {}
    for ut in szabvanyos_naplok(gyoker):
        if _azonos_ut(ut, naplo_ut):
            continue
        n = Naplo.olvas(ut)
        elotag = _alapbeli_sorok(gyoker, alap, os.path.relpath(ut, gyoker).replace(os.sep, '/'))
        if n.sorok[:len(elotag)] != elotag:
            raise Hiba('a(z) %s lánc naplója: az alap commitban álló sorai nem előtagja a mainak' % n.lanc)
        maradek = n.sorok[len(elotag):]
        azon_sor = {s['azon']: s for s in maradek}
        visszavont = {s['vonatkozik'] for s in maradek if s['fajta'] == 'visszavonas'}
        regiek = {s['azon'] for s in elotag}
        cellak, indexek = {}, None
        for s in maradek:
            if s['tabla'] not in nevek:
                continue
            if indexek is None:             # lustán: a `nevek`-et nem érintő naplót nem játssza vissza
                indexek = _sorindexek(gyoker, n)
            cellak.setdefault((s['tabla'], indexek[s['azon']], s['mezo']), []).append(s)
        for ck, sorok in cellak.items():
            szarmaztatott = sorok[0]['fajta'] == 'szarmaztatott'
            kivaltok = [azon_sor[s['vonatkozik']] for s in sorok if s['vonatkozik'] in azon_sor] \
                if szarmaztatott else sorok
            elo = [s['azon'] for s in kivaltok if s['fajta'] == 'csere' and s['azon'] not in visszavont]
            vissza = [s['azon'] for s in kivaltok if s['fajta'] == 'visszavonas' and s['vonatkozik'] in regiek]
            nulla = sorok[0]['regi'] == sorok[-1]['uj'] if szarmaztatott else not (elo or vissza)
            if not nulla:
                ki.setdefault(ck, []).append(Hatas(sorok, elo, vissza, n.lanc, n.alap, ut))
    return ki


def szamfeloldas(gyoker):
    """{helyőrző: végleges szám} a számkiosztás naplójából; hiányzó fájlnál üres. Csak a teljes alakú pár számít: a
    helyőrző a számkiosztó mintájára teljesen illik, a végleges érték ugyanaz a fajta és szám. Nem oldható fel (kimarad)
    a két különböző végleges számmal álló és az a helyőrző, amelynek akár egy sora hibás alakú."""
    b = fajl_bajtok(os.path.join(gyoker, *SZAMKIOSZTAS.NAPLO_FAJL.split('/')))
    szamok, hibas = collections.defaultdict(set), set()
    for sor in (b or b'').decode('utf-8').split('\n')[1:]:
        m = sor.rstrip('\r').split('\t')
        helyorzo, vegleges = m[0], m[1] if len(m) > 1 else ''
        fajta = next((f for f, minta in SZAMKIOSZTAS.HELYORZO.items() if minta.fullmatch(helyorzo)), None)
        if fajta and re.fullmatch(fajta + '[0-9]+', vegleges):
            szamok[helyorzo].add(vegleges)
        else:
            hibas.add(helyorzo.strip())     # a szóközzel elcsúszott kulcs is a helyőrző hibás sora
    return {h: min(v) for h, v in szamok.items() if len(v) == 1 and h not in hibas}


def feloldott(szoveg, terkep):
    """A `szoveg`, benne a `terkep` teljes (határos) helyőrzői a végleges számra cserélve (DT-F241dog)."""
    for minta in SZAMKIOSZTAS.HELYORZO.values():
        szoveg = minta.sub(lambda m: terkep.get(m.group(0), m.group(0)), szoveg)
    return szoveg


def _osszefesulheto(kezdet, sorozatok, cel, terkep=None):
    """Van-e a láncok sorainak láncon belül sorrendtartó összefésülése, amely a `kezdet`-ből, minden lépésben illeszkedve,
    pontosan a `cel`-t adja. Lépésenkénti állapothalmaz (egy lánc esetén lineáris). Az összefésülés a nyers szövegeken fut;
    a `terkep` csak a végállapotot oldja fel (a pozíciók a feloldott szövegen elcsúsznának)."""
    allapotok = {((0,) * len(sorozatok), kezdet)}
    for _ in range(sum(map(len, sorozatok))):
        kovetkezo = set()
        for poz, szoveg in allapotok:
            for k, sorok in enumerate(sorozatok):
                if poz[k] == len(sorok):
                    continue
                s = sorok[poz[k]]
                p, regi = int(s['pozicio']), s['regi']
                if p <= len(szoveg) and szoveg[p:p + len(regi)] == regi:
                    kovetkezo.add((poz[:k] + (poz[k] + 1,) + poz[k + 1:], szoveg[:p] + s['uj'] + szoveg[p + len(regi):]))
        allapotok = kovetkezo
    vegek = {szoveg for _poz, szoveg in allapotok}
    return cel in vegek or bool(terkep) and any(feloldott(v, terkep) == cel for v in vegek)


def varhato_tablak(tiszta, kapott, idegen, nevek):
    """A `tiszta` (alap + saját napló) táblák, amelyekben minden idegen cella a `kapott` értéket viseli, ha az az idegen
    láncok soraiból előáll; különben Hiba. A `tiszta` táblák nem változnak."""
    if not idegen:
        return tiszta
    ki = Tablak(tiszta.gyoker, lambda rel: tiszta.tabla(rel).bajtok())
    terkep = szamfeloldas(tiszta.gyoker)
    for (tabla, i, mezo), hatasok in idegen.items():
        if tabla not in nevek or i >= min(len(kapott.tabla(tabla).sorok), len(tiszta.tabla(tabla).sorok)):
            continue                                                    # a tábla-összevetés úgyis megáll
        cel = kapott.tabla(tabla).cella(i, mezo)
        if not _osszefesulheto(tiszta.tabla(tabla).cella(i, mezo), [h.sorok for h in hatasok], cel, terkep):
            raise Hiba('%s: %s %s: a munkafa cellája nem áll elő az idegen láncok soraiból (%s); lehetséges ok: kézi '
                       'átírás, vagy párhuzamos ágakon írt azonos cella (ilyenkor a javítás új láncnévvel adandó be)'
                       % (tabla, hatasok[0].sorok[0]['kulcs'], mezo,
                          ', '.join(s['azon'] for h in hatasok for s in h.sorok)))
        ki.tabla(tabla).ir(i, mezo, cel)
    return ki


# ---------------------------------------------------------------------------
# Eredmény és írás
# ---------------------------------------------------------------------------
class ProbaEredmeny:
    """Próbamódú (tanúkapu nélküli) eredmény: nem írható ki."""

    def __init__(self, allapot, sorok):
        self.allapot, self.sorok = allapot, sorok


class Eredmeny:
    """Tanúkapun átment, kiírható eredmény: `fajlok` = {abszolút út: (régi bájtok vagy None, új bájtok)}."""

    def __init__(self, gyoker, naplo_ut, regi_naplo, uj_naplo, uj_sorok, fajlok, tabla_utak, elutasitott,
                 hash_kimaradt, valtozott):
        self.gyoker, self.naplo_ut, self.regi_naplo, self.uj_naplo = gyoker, naplo_ut, regi_naplo, uj_naplo
        self.uj_sorok, self.fajlok, self.tabla_utak = uj_sorok, fajlok, tabla_utak
        self.elutasitott, self.hash_kimaradt, self.valtozott = elutasitott, hash_kimaradt, valtozott
        self.hash_nelkul = 0        # a cella-hash nélkül jött csere-sorok száma
        self.tovabbi = {}           # {naplóút: lánc}: a figyelembe vett további láncok


def alkalmaz(tablak, cserek, lanc='proba', proba=False, jegyzek=None):
    """A cserék alkalmazása a memóriában. `proba=True`: tanúkapu nélkül, `ProbaEredmeny` (nem írható ki)."""
    allapot = Allapot(tablak)
    sorok, elut = cserek_alkalmazasa(allapot, cserek, lanc, 1, jegyzek, kapu=not proba)
    if proba:
        return ProbaEredmeny(allapot, sorok)
    return allapot, sorok, elut


def ellenoriz_eredmeny(e, rogzitve=True):
    """A kiírás előtti ellenőrzés: az új csere-sorok tanúkapuja és a teljes napló visszajátszása az alapból. `rogzitve=False`
    (`naplo_tervezet`): a készülő átemelt napló lenyomata még nem számít; a kiírás (`iras`) mindig a rögzítettet követeli."""
    if type(e) is not Eredmeny:
        raise Hiba('próbamódú vagy idegen eredmény nem írható ki')
    naplo_abs = os.path.abspath(e.naplo_ut)
    for ut in e.fajlok:
        if ut != naplo_abs and ut not in e.tabla_utak and not e.fajlok[ut][1].startswith(ELUT_CIM.encode('utf-8')):
            raise Hiba('váratlan célfájl: %s' % ut)
    if e.uj_naplo is None:
        if e.uj_sorok or e.tabla_utak or naplo_abs in e.fajlok:
            raise Hiba('napló nélkül tábla nem írható')
        return
    jegyzek = Jegyzek.betolt(e.gyoker)
    thayer = ATEMELT.THAYER_PROFIL
    felvetel = e.uj_naplo.lanc == thayer.lanc
    if felvetel and fajl_bajtok(naplo_abs) is None:
        if not _azonos_ut(naplo_abs, os.path.join(e.gyoker, *thayer.naplo.split('/'))):
            raise Hiba('a %s lánc naplójának helye: %s' % (thayer.lanc, thayer.naplo))
        n = e.uj_naplo
        r = rogzitett(e.gyoker, thayer, n.bajtok) if rogzitve else Rogzitett(e.gyoker, None, n.sorok, None, n.alap)
        if r and r.hiba:
            raise Hiba('atemelt_nincs_rogzitve: %s' % r.hiba)
        if r and len(r.sorok) != len(n.sorok):
            raise Hiba('atemelt_nincs_rogzitve: a rögzített lenyomat nem a teljes előállított naplóé')
        jegyzek.atemelt_thayer = r
    for s in e.uj_sorok:
        if s['fajta'] == 'csere':
            jo, ok = tanu_itelet(s, jegyzek, e.gyoker)
            if not jo:
                raise Hiba('%s: a tanúkapun nem megy át (%s)' % (s['azon'], ok))
        elif s['fajta'] not in ('visszavonas', 'szarmaztatott'):
            raise Hiba('ismeretlen fajta: %s' % s['fajta'])
    uj = Naplo.ertelmez(e.uj_naplo.bajtok, 'új napló')
    elozo = e.regi_naplo
    if not uj.bajtok.startswith(elozo.bajtok) or uj.alap != elozo.alap \
            or uj.sorok[:len(elozo.sorok)] != elozo.sorok \
            or uj.sorok[len(elozo.sorok):] != [{o: s[o] for o in NAPLO_OSZLOPOK} for s in e.uj_sorok] \
            or e.fajlok.get(naplo_abs, (None, None))[1] != uj.bajtok:
        raise Hiba('a napló csak bővülhet')
    alap_ellenoriz(e.gyoker, uj.alap)
    a = visszajatssz(Allapot(Tablak(e.gyoker, git_olvaso(e.gyoker, uj.alap))), uj.sorok, getattr(jegyzek, 'atemelt_thayer', None))
    ujak = {s['azon'] for s in e.uj_sorok if s['fajta'] == 'csere'}
    tiltok = []
    for profil in ATEMELT.PROFILOK if ujak else ():                     # visszavonásnál nem: az épp a hiba javítása
        sajat = felvetel and profil is thayer
        tilto, hiba = tiltolista(e.gyoker, profil, sajat, rogzitve or not sajat)
        if hiba:
            raise Hiba('tiltólista: %s' % hiba)
        if tilto:
            tiltok.append((profil, tilto, uj.alap if sajat else None))
    t = Tablak(e.gyoker)
    for ut, rel in e.tabla_utak.items():
        if rel not in uj.tablak() or ut != os.path.abspath(t.ut(rel)):
            raise Hiba('a naplóban nem szereplő tábla nem írható: %s' % rel)
    nevek = osszevetendo(uj.tablak())

    def kapott(rel):
        ut = os.path.abspath(t.ut(rel))
        return (e.fajlok[ut][1] if ut in e.fajlok else fajl_bajtok(ut)) or b''

    for profil, tilto, alap in tiltok:
        elotte = {(x['_sor'], h) for x, helyek, _a in tilto_talalatok(e.gyoker, tilto, t, profil, alap) for h in helyek}
        for x, helyek, azonok in tilto_talalatok(e.gyoker, tilto, Tablak(e.gyoker, kapott), profil, alap):
            if any((x['_sor'], h) not in elotte for h in helyek):
                cellae = [s['azon'] for s in e.uj_sorok if s['azon'] in ujak and _cellanev(s) == _cellanev(x)]
                raise Hiba(_tilto_szoveg(x, azonok + (cellae or sorted(ujak))))
    for azon, ok in a.par_bajok().items():
        if azon in ujak:
            raise Hiba('%s: a tanúkapun nem megy át (%s)' % (azon, ok))
    a.idegen = idegen_hatasok(e.gyoker, e.naplo_ut, uj.alap, nevek)     # a naplók frissen olvasva
    _lanc_kornyezet(a, e.gyoker, e.naplo_ut, elozo.sorok)
    for s in e.uj_sorok:
        a.utkozes(s)
    bajok = a.fej_bajok(Tablak(e.gyoker, kapott))
    if bajok:
        raise Hiba('; '.join(bajok))
    vart = varhato_tablak(a.tablak, Tablak(e.gyoker, kapott), a.idegen, nevek)
    nezet = sema_nezet(vart, Tablak(e.gyoker, kapott), nevek)
    for rel in sorted(nevek):
        elteres = elso_elteres(vart.tabla(rel).bajtok(), nezet.tabla(rel).bajtok())
        if elteres:
            raise Hiba('%s: a visszajátszás nem egyezik az előállított táblával (%s)' % (rel, elteres))


def _atomikus_iras(fajlok):
    """Minden fájl ideiglenes példánya elkészül, utána `os.replace`; hibánál a már cseréltek visszaállnak."""
    for ut, (regi, _uj) in fajlok.items():
        if fajl_bajtok(ut) != regi:
            raise Hiba('a fájl közben megváltozott: %s' % ut)
    ideiglenes, uj_mappak = {}, []
    siker = False
    try:
        for ut, (regi, uj) in fajlok.items():
            mappa = os.path.dirname(ut) or '.'
            hianyzo = []
            while not os.path.isdir(mappa):
                hianyzo.append(mappa)
                mappa = os.path.dirname(mappa)
            for m in reversed(hianyzo):
                os.mkdir(m)
                uj_mappak.append(m)
            fd, tmp = tempfile.mkstemp(dir=os.path.dirname(ut) or '.', prefix='.beolvaszt-', suffix='.tmp')
            ideiglenes[ut] = tmp
            with os.fdopen(fd, 'wb') as f:
                f.write(uj)
            os.chmod(tmp, stat.S_IMODE(os.stat(ut).st_mode) if regi is not None else 0o644)
        kesz = []
        try:
            for ut, tmp in ideiglenes.items():
                os.replace(tmp, ut)
                kesz.append(ut)
        except BaseException:
            for ut in kesz:
                regi = fajlok[ut][0]
                if regi is None:
                    os.remove(ut)
                else:
                    with open(ut, 'wb') as f:
                        f.write(regi)
            raise
        siker = True
    finally:
        for tmp in ideiglenes.values():
            if os.path.exists(tmp):
                os.remove(tmp)
        if not siker:
            for m in reversed(uj_mappak):
                try:
                    os.rmdir(m)
                except OSError:
                    pass


def iras(eredmeny):
    ellenoriz_eredmeny(eredmeny)
    _atomikus_iras(eredmeny.fajlok)


def _azonos_ut(a, b):
    return os.path.normcase(os.path.abspath(a)) == os.path.normcase(os.path.abspath(b))


def _elutasitott_bajtok(elutasitott):
    oszlopok = CSERE_OSZLOPOK + tuple(o for o in CSERE_ZARO[:-1] if o in elutasitott[0][0])
    ki = ['%s | az `okkod` a tanúkapu vagy az elavulás-őr oka; javítás után újra beadható' % ELUT_CIM,
          '\t'.join(oszlopok + ('okkod',))]
    for r, ok in elutasitott:
        ki.append('\t'.join([r[o] for o in oszlopok] + [' '.join(ok.split())]))
    return ('\n'.join(ki) + '\n').encode('utf-8')


def eredet_kovet(t, i, okok):
    """A gondozott szakasztábla `eredet` mezője (adat/SEMA.md): a beírt csere `ok` osztályai az `ok` `+` tagjai, ábécérendben.
    A nem `nyers` / `javitott:…` alakú értékhez nem nyúl. Visszaadja, változott-e."""
    regi = t.cella(i, EREDET)
    if regi != 'nyers' and not regi.startswith('javitott:'):
        return False
    volt = set() if regi == 'nyers' else set(regi.split(':', 1)[1].split(','))
    uj = 'javitott:' + ','.join(sorted(volt | {x for ok in okok for x in ok.split('+') if x}))
    if uj != regi:
        t.ir(i, EREDET, uj)
    return uj != regi


def eredet_kovetendo(tabla, rel):
    """Az `eredet` a napló alapjában még nem létező, a sémaengedéllyel (`sema_nezet`) összevetetlen oszlop: csak ott írható a
    naplón kívül, ahol az alap táblájában nincs."""
    return EREDET in ATEMELT.UJ_OSZLOPOK.get(rel, ()) and EREDET not in tabla.oszlop


def eredet_potlas(gyoker, naplo_ut):
    """(a pótolt sorok [(kulcs, új érték)], {út: (régi bájtok, új bájtok)}): a szakaszok, amelyek szövegét a napló élő cseréje
    az alaphoz képest megváltoztatta, az `eredet` mezőjük mégis `nyers`."""
    naplo = Naplo.olvas(naplo_ut)
    allapot, munka = _alapbol(gyoker, naplo, naplo_ut, set())
    ki, fajlok = [], {}
    for rel in sorted(set(ATEMELT.UJ_OSZLOPOK) & naplo.tablak()):
        t = munka.tabla(rel)
        if not eredet_kovetendo(allapot.tablak.tabla(rel), rel) or EREDET not in t.oszlop:
            continue
        okok = collections.defaultdict(list)
        for s in _elo_sorok(naplo.sorok):
            if s['tabla'] == rel:
                okok[s['kulcs']].append(s['ok'])
        for kulcs, lista in okok.items():
            i = t.keres(kulcs)
            if t.cella(i, EREDET) == 'nyers' and any(t.cella(i, m) != allapot.alap_tablak.tabla(rel).cella(i, m)
                                                     for m in HASH_MEZOK) and eredet_kovet(t, i, lista):
                ki.append((kulcs, t.cella(i, EREDET)))
        ut = os.path.abspath(munka.ut(rel))
        regi = fajl_bajtok(ut)
        if t.bajtok() != regi:
            fajlok[ut] = (regi, t.bajtok())
    return ki, fajlok


def _elo_sorok(sorok):
    vissza = {s['vonatkozik'] for s in sorok if s['fajta'] == 'visszavonas'}
    return [s for s in sorok if s['fajta'] == 'csere' and s['azon'] not in vissza]


def _eredmeny_epit(gyoker, naplo_ut, regi_naplo, allapot, uj_sorok, elutasitott, elutasitott_ut, munka):
    """A memóriában előállított állapotból a kiírandó fájlok (a munkafa bájtjain csak a változott cellák)."""
    erintett = collections.defaultdict(list)
    for tabla, i, mezo in allapot.valtozott_cellak():
        erintett[tabla].append((i, mezo))
    fajlok, tabla_utak = {}, {}
    for rel, cellak in erintett.items():
        t = munka.tabla(rel)
        for i, mezo in cellak:
            t.ir(i, mezo, allapot.tablak.tabla(rel).cella(i, mezo))
        if eredet_kovetendo(allapot.tablak.tabla(rel), rel) and EREDET in t.oszlop:
            for s in uj_sorok:
                if s['fajta'] == 'csere' and s['tabla'] == rel:
                    eredet_kovet(t, t.keres(s['kulcs']), [s['ok']])
        ut = os.path.abspath(munka.ut(rel))
        regi = fajl_bajtok(ut)
        if t.bajtok() != regi:
            fajlok[ut] = (regi, t.bajtok())
            tabla_utak[ut] = rel
    uj_naplo = None
    if uj_sorok:
        uj_naplo = regi_naplo.bovitve(uj_sorok)
        fajlok[os.path.abspath(naplo_ut)] = (fajl_bajtok(naplo_ut), uj_naplo.bajtok)
    if elutasitott_ut and elutasitott:
        ut = os.path.abspath(elutasitott_ut)
        regi = fajl_bajtok(ut)
        if any(_azonos_ut(ut, x) for x in fajlok) or _azonos_ut(ut, naplo_ut) or \
                (regi is not None and not regi.decode('utf-8', errors='replace').startswith(ELUT_CIM)):
            raise Hiba('az --elutasitott célja nem írható felül: %s' % elutasitott_ut)
        fajlok[ut] = (regi, _elutasitott_bajtok(elutasitott))
    return Eredmeny(gyoker, naplo_ut, regi_naplo, uj_naplo, uj_sorok, fajlok, tabla_utak, elutasitott,
                    allapot.elavult_hashek() if allapot.hash_kimaradt else [], len(allapot.valtozott_cellak()))


def _alapbol(gyoker, naplo, naplo_ut, tablak_nevei):
    """(a napló visszajátszott állapota, a munkafa táblái); ellenőrzi, hogy a munkafa = alap + napló + a többi lánc alap
    utáni sorai."""
    alap_ellenoriz(gyoker, naplo.alap)
    allapot = visszajatssz(Allapot(Tablak(gyoker, git_olvaso(gyoker, naplo.alap))), naplo.sorok)
    munka = Tablak(gyoker)
    nevek = osszevetendo(tablak_nevei | naplo.tablak())
    allapot.idegen = idegen_hatasok(gyoker, naplo_ut, naplo.alap, nevek)
    allapot.alap_tablak = Tablak(gyoker, git_olvaso(gyoker, naplo.alap))
    allapot.munka = munka
    _lanc_kornyezet(allapot, gyoker, naplo_ut, naplo.sorok)
    egyezik_vagy_hiba(varhato_tablak(allapot.tablak, munka, allapot.idegen, nevek), munka, nevek)
    allapot.eredeti = {}
    allapot.hash_kimaradt = []
    return allapot, munka


def naplo_alapertelmezett(gyoker, lanc):
    return os.path.join(gyoker, *NAPLO_MAPPA.split('/'), lanc, 'naplo.tsv')


def _csere_azonossag(s):
    return s['tabla'], tuple(sorted(kulcs_bont(s['kulcs']).items())), s['mezo'], s['regi'], s['uj']


def mar_beirt(gyoker, naplo, naplo_ut):
    """{csere-azonosság: [(azon, napló, a napló útja)]} minden élő cserére, ebben a naplóban és a többi lánc szabványos helyű
    naplójában."""
    ki = {}
    for n, ut in [(naplo, naplo_ut)] + [(Naplo.olvas(u), u) for u in szabvanyos_naplok(gyoker)
                                        if not _azonos_ut(u, naplo_ut)]:
        halott = {s['vonatkozik'] for s in n.sorok if s['fajta'] == 'visszavonas'}
        for s in n.sorok:
            if s['fajta'] == 'csere' and s['azon'] not in halott:
                ki.setdefault(_csere_azonossag(s), []).append((s['azon'], n, ut))
    return ki


def _csak_naplozott(gyoker, naplo, naplo_ut, rel, latott):
    """Hiba, ha a munkafa táblája nem pontosan a napló alapja + a naplózott sorok: naplón kívüli módosítás (beszúrt vagy
    törölt sor) után a visszajátszás sorindexe nem a mai sorra mutat. `latott`: az egy futáson belüli eredmények."""
    kulcs = naplo.lanc, rel
    if kulcs not in latott:
        try:
            munka, nevek = Tablak(gyoker), {rel}
            idegen = idegen_hatasok(gyoker, naplo_ut, naplo.alap, nevek)
            egyezik_vagy_hiba(varhato_tablak(_sajat_visszajatszas(gyoker, naplo).tablak, munka, idegen, nevek), munka, nevek)
            latott[kulcs] = None
        except Hiba as e:
            latott[kulcs] = e
    if latott[kulcs]:
        raise latott[kulcs]


def _azonos_sorban(gyoker, jeloltek, tabla, kulcs, latott):
    """A `mar_beirt` jelöltjei közül annak azonosítója, amelyik a kulcs mai sorát írta; None, ha mind másik sort (a
    kulcsoszlop átírása után ugyanaz a kulcs másik sorra is illhet). Ha a sor nem állapítható meg (a kulcs nem egy sorra
    illik, a napló nem játszható vissza, vagy a táblát naplón kívül is módosították), a kulcs szövegének egyezése
    számít."""
    sorok = tabla.keres_mind(kulcs_bont(kulcs)) if all(o in tabla.oszlop for o in kulcs_bont(kulcs)) else ()
    for azon, n, ut in reversed(jeloltek):
        try:
            if len(sorok) != 1 or _sorindexek(gyoker, n)[azon] == sorok[0]:
                return azon
            _csak_naplozott(gyoker, n, ut, tabla.nev, latott)
        except Hiba:
            return azon
    return None


def _mai_cella(tablak, r):
    """A sor cellája a `tablak` szerint; None, ha a kulcs már egy sorra sem illik (a sor eltűnt). Több sorra illő kulcs
    és hiányzó oszlop: Hiba."""
    t = tablak.tabla(r['tabla'])
    if r['mezo'] in t.oszlop and not t.keres_mind(kulcs_bont(r['kulcs'])):
        return None
    return t.cella(t.keres(r['kulcs']), r['mezo'])


def naplo_tervezet(gyoker, csere_ut, naplo_ut, alap):
    """A `thayer` lánc első naplója a csere-fájlból, kiírás nélkül, a lenyomat rögzítése előtt: (a lenyomat mezői, `Eredmeny`).
    Az osztályok, a tiltólista és a visszajátszás kapuja ugyanaz, mint a beíráskor."""
    thayer = ATEMELT.THAYER_PROFIL
    if not _azonos_ut(naplo_ut, os.path.join(gyoker, *thayer.naplo.split('/'))) or fajl_bajtok(naplo_ut) is not None:
        raise Hiba('a --csere csak a még meg nem lévő %s tervezett lenyomatához adható' % thayer.naplo)
    if not alap:
        raise Hiba('a --csere mellé --alap kell: a napló fejléce hordozza, a beíráskor ugyanezt kell megadni')
    e = beolvaszt_keszit(gyoker, csere_ut, thayer.lanc, naplo_ut, alap, rogzitve=False)
    if e.uj_naplo is None:
        raise Hiba('egy sor sem ment át')
    return lenyomat(gyoker, naplo_ut, e.uj_naplo), e


def beolvaszt_keszit(gyoker, csere_ut, lanc, naplo_ut=None, alap=None, elutasitott_ut=None, rogzitve=True):
    if not _LANC_RX.fullmatch(lanc):
        raise Hiba('hibás láncnév: %r' % lanc)
    naplo_ut = naplo_ut or naplo_alapertelmezett(gyoker, lanc)
    bajtok = fajl_bajtok(csere_ut)
    if bajtok is None:
        raise Hiba('nincs ilyen csere-fájl: %s' % csere_ut)
    cserek = tsv_sorok(bajtok, CSERE_OSZLOPOK, os.path.basename(csere_ut), zaro=CSERE_ZARO)
    if not cserek:
        raise Hiba('üres csere-fájl')
    for r in cserek:
        csere_ellenoriz(r, os.path.basename(csere_ut))
    if _azonos_ut(csere_ut, naplo_ut):
        raise Hiba('a napló nem lehet a csere-fájl')
    jegyzek = Jegyzek.betolt(gyoker)
    if fajl_bajtok(naplo_ut) is not None:
        naplo = Naplo.olvas(naplo_ut)
        if naplo.lanc != lanc:
            raise Hiba('a napló lánca %s, nem %s' % (naplo.lanc, lanc))
        if alap and commit_sha(gyoker, alap) != naplo.alap:
            raise Hiba('az --alap eltér a meglévő napló alapjától (%s)' % naplo.alap)
    else:
        naplo = Naplo.uj(lanc, commit_sha(gyoker, alap or 'HEAD'))
    # a `thayer` első naplója előre rögzített lenyomatú: az időbélyege ezért az alap commité, nem a futásé
    ts = _commit_ideje(gyoker, naplo.alap) if lanc == ATEMELT.THAYER_PROFIL.lanc and not naplo.sorok else None
    if not rogzitve:
        jegyzek.atemelt_thayer = Rogzitett(gyoker, 'tervezet', felvetel=True)
    beirt = mar_beirt(gyoker, naplo, naplo_ut)
    kiesett, mai, beirt_alaki, latott = [], Tablak(gyoker), {}, {}
    utmutatas = ('Ha a szöveg egy másik előfordulásáról van szó, a `regi` és az `uj` hosszabb környezettel adandó '
                 'meg')
    for r in cserek:
        jeloltek = beirt.get(_csere_azonossag(r))
        azon = _azonos_sorban(gyoker, jeloltek, mai.tabla(r['tabla']), r['kulcs'], latott) if jeloltek else None
        if azon is None:
            continue
        hely = '%s %s. sor' % (os.path.basename(csere_ut), r['_sor'])
        alaki = ALAKI.szabaly_neve(r['tanuk']) is not None
        h = sor_hash(r)
        if h:
            try:
                szoveg = _mai_cella(mai, r)
            except Hiba as e:
                raise Hiba('%s: %s' % (hely, e))
            if szoveg is None:
                kiesett.append((r, 'elavult: a kulcs egy sorra sem illik (a sor eltűnt): %s' % r['kulcs']))
                continue
            if h != cella_hash(szoveg):             # a sor a csere beírása előtt készült
                if alaki:
                    beirt_alaki[r['_sor']] = azon   # elavult csak akkor, ha a `regi` darabszáma sem illik
                else:
                    kiesett.append((r, 'elavult: ez a csere már be van írva (%s). %s' % (azon, utmutatas)))
                continue
        # alaki csere ismételhető: a szabály a már átírt helyre nem ad szerkesztést, kettőzni nem tud
        if not alaki:
            raise Hiba('%s: ez a csere már be van írva (%s). %s' % (hely, azon, utmutatas))
    allapot, munka = _alapbol(gyoker, naplo, naplo_ut, {r['tabla'] for r in cserek})
    allapot.idegen_rovidites = _rovidites_sorok(gyoker, naplo_ut)
    kulcs_erintkezes(allapot.tablak, cserek, os.path.basename(csere_ut))    # a már beírt, kieső sorokkal együtt
    kiesett_sorok = {r['_sor'] for r, _ok in kiesett}
    uj_sorok, elutasitott = cserek_alkalmazasa(allapot, [r for r in cserek if r['_sor'] not in kiesett_sorok], lanc,
                                              len(naplo.sorok) + 1, jegyzek, kapu=True, nev=os.path.basename(csere_ut),
                                              beirt_alaki=beirt_alaki, ts=ts)
    if lanc == ATEMELT.THAYER_PROFIL.lanc and not naplo.sorok:
        uj_sorok += hash_potlasok(allapot, len(uj_sorok) + 1, ts)
    elutasitott = sorted(kiesett + elutasitott, key=lambda x: x[0]['_sor'])
    e = _eredmeny_epit(gyoker, naplo_ut, naplo, allapot, uj_sorok, elutasitott, elutasitott_ut, munka)
    e.hash_nelkul = sum(not sor_hash(r) for r in cserek)
    e.tovabbi = _tovabbi_lancok(allapot.idegen)
    ellenoriz_eredmeny(e, rogzitve)
    _fuggo_rovidites(gyoker, naplo_ut, allapot, e, os.path.basename(csere_ut))
    return e


def visszavon_keszit(gyoker, naplo_ut, azon, indok):
    if not indok.strip() or '\t' in indok or '\n' in indok or '\r' in indok:
        raise Hiba('az --indok nem lehet üres, és nem lehet benne tab vagy sortörés')
    naplo = Naplo.olvas(naplo_ut)
    x = next((s for s in naplo.sorok if s['azon'] == azon), None)
    if x is None:
        raise Hiba('nincs ilyen sor a naplóban: %s' % azon)
    if x['fajta'] != 'csere':
        raise Hiba('%s: csak `csere` sor vonható vissza (ez: %s)' % (azon, x['fajta']))
    allapot, munka = _alapbol(gyoker, naplo, naplo_ut, {x['tabla']})
    uj_sorok = visszavonas_sorok(allapot, x, len(naplo.sorok) + 1, indok, naplo.sorok)
    e = _eredmeny_epit(gyoker, naplo_ut, naplo, allapot, uj_sorok, [], None, munka)
    e.tovabbi = _tovabbi_lancok(allapot.idegen)
    ellenoriz_eredmeny(e)
    _fuggo_rovidites(gyoker, naplo_ut, allapot, e, azon)
    return e


def _rovidites_sorok(gyoker, naplo_ut):
    """[(sor, napló)]: a `naplo_ut`-on kívüli szabványos naplók élő `rovidites_jel` cseréi."""
    ki = []
    for u in szabvanyos_naplok(gyoker):
        if _azonos_ut(u, naplo_ut):
            continue
        n = Naplo.olvas(u)
        if n.fejmezok().get('fajta') != SAJAT_SORNAPLO:
            ki += [(s, n) for s in _elo_sorok(n.sorok) if ALAKI.szabaly_neve(s['tanuk']) == 'rovidites_jel']
    return ki


def _fuggo_rovidites(gyoker, naplo_ut, allapot, e, ok):
    """A visszavonás és a tartalmi csere utáni őr: minden élő `rovidites_jel` sor teljes tanúja (`_rov_tanu`, a versengő
    címszóval) újraszámolva a kiírás utáni szövegen és címszavakon. Ha valamelyiké eltűnne, Hiba a sorok nevével."""
    t = Tablak(gyoker)

    def kapott(rel):
        ut = os.path.abspath(t.ut(rel))
        return (e.fajlok[ut][1] if ut in e.fajlok else fajl_bajtok(ut)) or b''
    nyelvi = ((ATEMELT.SZAKASZOK, 'szoveg'), (FORDITASOK, 'forditas_hu'))
    strongok = {kulcs_bont(s['kulcs']).get('strong', '') for s in e.uj_sorok if (s['tabla'], s['mezo']) in nyelvi}
    strongok = {x for x in strongok if x.startswith('H')}
    if not strongok:
        return
    utana, cimek = Tablak(gyoker, kapott), {}

    def cimszo(tablak, strong):
        if (tablak, strong) not in cimek:
            cimek[tablak, strong] = cimszo_halmaz(tablak, strong)
        return cimek[tablak, strong]
    fuggo = []
    for azon, (s, ck, _kivett) in allapot.sorok.items():          # a saját lánc sorai (a most készülők is)
        strong = kulcs_bont(s['kulcs']).get('strong', '')
        if strong not in strongok or azon in allapot.visszavont or ALAKI.szabaly_neve(s['tanuk']) != 'rovidites_jel':
            continue
        h = allapot.cellak[ck].hely(azon, len(s['uj']))
        if ALAKI.tanu_eltunt(allapot.cellaertek(ck), h and h[0], s['uj'], cimszo(utana, strong)):
            fuggo.append(azon)
    for s, _n in _rovidites_sorok(gyoker, naplo_ut):
        strong = kulcs_bont(s['kulcs']).get('strong', '')
        if strong not in strongok:
            continue
        regi, uj = _mai_cella(t, s), _mai_cella(utana, s)
        if regi is not None and uj is not None and ALAKI.tanu_elveszett(regi, cimszo(t, strong), uj,
                                                                        cimszo(utana, strong), s['uj']):
            fuggo.append(s['azon'])
    if fuggo:
        raise Hiba('%s: a változtatás után az élő rovidites_jel sornak nem maradna tanúja; előbb vond vissza: %s'
                   % (ok, ', '.join(fuggo)))


class _Unio:
    """Több naplónkénti állapot közös nézete: a változott cellák uniója."""

    def __init__(self, allapotok):
        self.allapotok = allapotok

    def valtozott_cellak(self):
        return list(dict.fromkeys(k for a in self.allapotok for k in a.valtozott_cellak()))


def visszajatszas(gyoker, naplo_utak):
    """-> (napló-objektumok, állapot, az összevetett táblák), eltérésnél Hiba. Ha minden napló szabványos helyen áll,
    naplónként külön: alap + a napló + a többi szabványos napló alap utáni sorai = munkafa. Különben az első napló alap
    commitja + a naplók sorban (időrendben adva) = munkafa."""
    naplok = [Naplo.olvas(u) for u in naplo_utak]
    if len({n.lanc for n in naplok}) != len(naplok):
        raise Hiba('ugyanaz a lánc kétszer szerepel')
    for n in naplok:
        alap_ellenoriz(gyoker, n.alap)
    szabvanyos = szabvanyos_naplok(gyoker)
    if all(any(_azonos_ut(u, x) for x in szabvanyos) for u in naplo_utak):
        allapotok, mind, tovabbi = [], set(), {}
        for u, n in zip(naplo_utak, naplok):
            a = _sajat_visszajatszas(gyoker, n)
            sajat, munka = osszevetendo(n.tablak()), Tablak(gyoker)
            idegen = idegen_hatasok(gyoker, u, n.alap, sajat)
            egyezik_vagy_hiba(varhato_tablak(a.tablak, munka, idegen, sajat), munka, sajat)
            allapotok.append(a)
            mind |= sajat
            tovabbi.update(_tovabbi_lancok(idegen, naplo_utak))
        allapot = allapotok[0] if len(allapotok) == 1 else _Unio(allapotok)
        allapot.tovabbi = tovabbi
        return naplok, allapot, sorted(mind)
    allapot = Allapot(Tablak(gyoker, git_olvaso(gyoker, naplok[0].alap)))
    for n in naplok:
        visszajatssz(allapot, n.sorok)
    nevek = sorted(osszevetendo(set().union(*(n.tablak() for n in naplok))))
    egyezik_vagy_hiba(allapot.tablak, Tablak(gyoker), nevek)
    return naplok, allapot, nevek


def _tanu(s, jegyzek, gyoker):
    """(elfogadva, ok-szöveg) egy naplósorra; a tanúkapu hibája is elutasítás."""
    try:
        return tanu_itelet(s, jegyzek, gyoker)
    except Hiba as e:
        return False, 'alak_hibas: %s' % e


def bekotott_tesztek(gyoker):
    """A `VEDELEM_UT` `TESZTEK` listájának elemei (a fájl futtatása nélkül); hiányzó vagy olvashatatlan fájl: üres."""
    bajtok = fajl_bajtok(os.path.join(gyoker, *VEDELEM_UT.split('/')))
    try:
        fa = ast.parse((bajtok or b'').decode('utf-8'))
        for csp in fa.body:
            if isinstance(csp, ast.Assign) and [getattr(c, 'id', None) for c in csp.targets] == ['TESZTEK']:
                return tuple(ast.literal_eval(csp.value))
    except (SyntaxError, ValueError):
        pass
    return ()


def sornaplo_hiba(gyoker, n, ut):
    """A saját sornapló hibája, vagy None: a zárt listán áll (lánc, minden érintett tábla, őrző teszt, a napló útja), és az őrző teszt
    létezik, be van kötve és zöld."""
    orzo = n.fejmezok().get('orzo', '')
    hely = os.path.relpath(os.path.realpath(ut), os.path.realpath(gyoker)).replace(os.sep, '/')
    tablak = {t for lanc, t, o, u in SAJAT_SORNAPLOK if (lanc, o, u) == (n.lanc, orzo, hely)}
    if not tablak or not n.tablak() <= tablak:
        return 'a saját sornapló nincs a zárt listán (lánc, tábla, őrző teszt, a napló útja): %s; %s; %s; %s' % (
            n.lanc, ', '.join(sorted(n.tablak())) or '-', orzo or '(a fejlécben nincs `orzo`)', hely)
    if not _repobeli_ut(orzo) or not os.path.isfile(os.path.join(gyoker, *orzo.split('/'))):
        return 'az őrző teszt nem létezik: %s' % (orzo or '(a fejlécben nincs `orzo`)')
    if orzo not in bekotott_tesztek(gyoker):
        return 'az őrző teszt nincs bekötve a %s TESZTEK listájába: %s' % (VEDELEM_UT, orzo)
    r = subprocess.run([sys.executable, orzo], cwd=gyoker, capture_output=True,
                       env=dict(os.environ, PYTHONIOENCODING='utf-8'))
    if r.returncode != 0:
        return 'az őrző teszt bukik (kód %d): %s\n%s' % (
            r.returncode, orzo, (r.stdout + r.stderr).decode('utf-8', errors='replace')[-2000:])
    return None


def _szel_hibak(allapot):
    return ['%s: tanúkapu: atemelt_szel: %s' % (azon, baj) for azon, baj in allapot.szel_bajok.items()
            if azon not in allapot.visszavont]


def _idegen_hibak(gyoker, ut, jegyzek):
    """Egy figyelembe vett idegen lánc ellenőrzése: saját visszajátszás az alapjáról (a kiváltó nélküli származtatott
    sort is elkapja) és tanúkapu az élő cseréin. A számai nem számítanak a mért láncokéiba."""
    n = Naplo.olvas(ut)
    ki = []
    if n.fejmezok().get('fajta') == SAJAT_SORNAPLO:
        hiba = sornaplo_hiba(gyoker, n, ut)
        return ['%s: %s' % (n.lanc, hiba)] if hiba else []
    try:
        alap_ellenoriz(gyoker, n.alap)
        allapot = _sajat_visszajatszas(gyoker, n)
        ki += _szel_hibak(allapot) + allapot.fej_bajok(Tablak(gyoker))
        ki += ['%s: tanúkapu: %s' % y for y in allapot.par_bajok(lambda s: _tanu(s, jegyzek, gyoker)[0]).items()]
    except Hiba as e:
        ki.append('%s: visszajátszás: %s' % (n.lanc, e))
        for profil in ATEMELT.PROFILOK:
            ki += [_tilto_szoveg(*x) for x in tilto_naplosorok(tiltolista(gyoker, profil)[0], n.sorok)]
    halott = {s['vonatkozik'] for s in n.sorok if s['fajta'] == 'visszavonas'}
    for s in n.sorok:
        if s['fajta'] == 'csere' and s['azon'] not in halott:
            jo, ok = _tanu(s, jegyzek, gyoker)
            if not jo:
                ki.append('%s: tanúkapu: %s' % (s['azon'], ok))
    return ki


def utomeres(gyoker, naplo_utak, archivum_nelkul=False):
    """-> (számok, hibák, az összevetett táblák, {naplóút: lánc} a figyelembe vett további láncokra). A tanúkapu csak az
    élő (vissza nem vont) cseréken fut; a további láncok hibái `idegen lánc:` előtaggal állnak a hibák között."""
    hibak, szamok, nevek = [], collections.Counter(), []
    tanus_utak = []
    for u in naplo_utak:
        try:
            n = Naplo.olvas(u)
        except Hiba:
            tanus_utak.append(u)                    # a hibás napló a szigorú ágon jelentkezik
            continue
        if n.fejmezok().get('fajta') != SAJAT_SORNAPLO:
            tanus_utak.append(u)
            continue
        szamok['sajat_sornaplo'] += 1
        hiba = sornaplo_hiba(gyoker, n, u)
        if hiba:
            hibak.append('%s: %s' % (n.lanc, hiba))
    if not tanus_utak:
        return szamok, hibak, nevek, {}
    naplo_utak = tanus_utak
    try:
        naplok, allapot, nevek = visszajatszas(gyoker, naplo_utak)
    except Hiba as e:
        hibak.append('visszajátszás: %s' % e)
        allapot = None
        try:
            naplok = [Naplo.olvas(u) for u in naplo_utak]
        except Hiba as e2:
            return szamok, hibak + [str(e2)], nevek, {}
    jegyzek = Jegyzek.betolt(gyoker)
    if archivum_nelkul:
        jegyzek.archivum_nelkul()
    tiltott = tilto_hibak(gyoker, set(nevek).union(*(n.tablak() for n in naplok)),
                          [s for n in naplok for s in n.sorok] if allapot is None else ())
    szamok['tiltott'] = len(tiltott)
    engedely = engedely_hibak(gyoker, jegyzek)
    szamok['engedely'] = len(engedely)
    folytatas = folytatas_hibak(gyoker, set(nevek).union(*(n.tablak() for n in naplok)))
    szamok['folytatas'] = len(folytatas)
    # elöl: a kimenet a tiltó- és az engedélylista meg a K1 kapu minden hibáját kiírja
    hibak = tiltott + engedely + folytatas + hibak
    for x in getattr(allapot, 'allapotok', [allapot] if allapot else []):
        szel = _szel_hibak(x)
        szamok['tanu_bukott'] += len(szel)
        par = ['%s: tanúkapu: %s' % y for y in x.par_bajok(lambda s: _tanu(s, jegyzek, gyoker)[0]).items()]
        szamok['tanu_bukott'] += len(par)
        hibak += szel + par + x.fej_bajok(Tablak(gyoker))
    for n in naplok:
        visszavontak = {s['vonatkozik'] for s in n.sorok if s['fajta'] == 'visszavonas'}
        for s in n.sorok:
            szamok[s['fajta']] += 1
            szamok['potlo'] += int(s['fajta'] == 'szarmaztatott' and s['ok'] in ATEMELT.POTLO_OKOK)
            if s['fajta'] != 'csere':
                continue
            szamok['alaki'] += int(ALAKI.szabaly_neve(s['tanuk']) is not None)
            if s['tanuk'].startswith(ATEMELT.JEL):
                szamok['atemelt'] += 1
                szamok['atemelt_lanc', ATEMELT.profil(s['lanc']).lanc] += 1
            if s['azon'] in visszavontak:
                szamok['visszavont_csere'] += 1
                continue
            jo, ok = _tanu(s, jegyzek, gyoker)
            if not jo:
                szamok['tanu_bukott'] += 1
                if okkod(ok) == 'ellentmondo':
                    szamok['ellentmondas'] += 1
                hibak.append('%s: tanúkapu: %s' % (s['azon'], ok))
    tovabbi = {}
    if allapot is not None:
        szamok['valtozott_cella'] = len(allapot.valtozott_cellak())
        tovabbi = allapot.tovabbi
        for ut in sorted(tovabbi):
            hibak += ['idegen lánc: %s' % x for x in _idegen_hibak(gyoker, ut, jegyzek)]
    szamok['kihagyott_idezet'] = len(jegyzek.kihagyott)
    szamok['kihagyott_fajl'] = len({h for h, _q in jegyzek.kihagyott})
    return szamok, hibak, nevek, tovabbi


def atemelt_irasok(naplo_utak):
    """{'írásjel' | 'pontozás': [azon]}: a magukban elfogadott osztályok élő cseréi, amelyek ilyet is változtatnak. Nem hiba, de
    kiírandó. A `thayer` láncnál nincs ilyen: ott az osztály szabálya az írásjelre és a pontozásra is kiterjed."""
    ki = collections.defaultdict(list)
    magaban = ATEMELT.MEGTARTOTT + (ATEMELT.KIESESJEL,)
    for ut in naplo_utak:
        sorok = Naplo.olvas(ut).sorok
        halott = {s['vonatkozik'] for s in sorok if s['fajta'] == 'visszavonas'}
        for s in sorok:
            if s['lanc'] != ATEMELT.THAYER_PROFIL.lanc and s['fajta'] == 'csere' and s['tanuk'].startswith(ATEMELT.JEL) and s['azon'] not in halott and \
                    s['tanuk'][len(ATEMELT.JEL):].partition(' ;; ')[0] in magaban:
                for nev in ATEMELT.iras_valtozas(s['regi'], s['uj']):
                    ki[nev].append(s['azon'])
    return ki


def hash_kitolt(gyoker, ut, ref=None, ki_ut=None):
    """`cella_hash` oszlop egy `tabla, kulcs, mezo` oszlopos TSV-hez (a záró `okkod` elé, különben a végére), a munkafa
    vagy a `ref` cellájából; a `proveniencia` `cella_sha1=` értéke elsőbbséget élvez. Meglévő oszlopot nem ír felül, csak
    ellenőriz. A `ki_ut` létező fájl nem lehet.
    -> (sorok száma, a mai cellától eltérő sorok leírása, az üres hash-ű sorok leírása, volt-e oszlop)."""
    bajtok = fajl_bajtok(ut)
    if bajtok is None:
        raise Hiba('nincs ilyen fájl: %s' % ut)
    nev = os.path.basename(ut)
    try:
        sorok = bajtok.decode('utf-8').split('\n')
    except UnicodeDecodeError as e:
        raise Hiba('%s: nem UTF-8: %s' % (nev, e))
    for fej_i, s in enumerate(sorok):
        t = s.rstrip('\r').lstrip('\ufeff')
        if t and not t.startswith('#'):
            break
    else:
        raise Hiba('%s: nincs fejléc' % nev)
    fej = sorok[fej_i].rstrip('\r').lstrip('\ufeff').split('\t')
    for o in ('tabla', 'kulcs', 'mezo'):
        if o not in fej:
            raise Hiba('%s: nincs `%s` oszlop' % (nev, o))
    van = 'cella_hash' in fej
    hova = len(fej) - 1 if fej[-1] == 'okkod' else len(fej)

    def beszur(sor, ertek):
        m = sor.rstrip('\r').split('\t')
        m.insert(hova, ertek)
        return '\t'.join(m) + ('\r' if sor.endswith('\r') else '')

    tablak = Tablak(gyoker, git_olvaso(gyoker, commit_sha(gyoker, ref))) if ref else Tablak(gyoker)
    ki, elteroek, hianyzo, db = list(sorok), [], [], 0
    if not van:
        ki[fej_i] = beszur(sorok[fej_i], 'cella_hash')
    for i in range(fej_i + 1, len(sorok)):
        s = sorok[i].rstrip('\r')
        if not s or (s.startswith('#') and '\t' not in s):
            continue
        hely = '%s %d. sor' % (nev, i + 1)
        m = s.split('\t')
        if len(m) != len(fej):
            raise Hiba('%s: %d mező (%d kell)' % (hely, len(m), len(fej)))
        r = dict(zip(fej, m))
        try:
            tabla_csalad(r['tabla'], r['kulcs'])
            tabla = tablak.tabla(r['tabla'])
            talalat = tabla.keres_mind(kulcs_bont(r['kulcs']))
            adott = sor_hash(r)
            if len(talalat) > 1 or not talalat and not (van or adott):
                raise Hiba('%s: a kulcs %d sorra illik (pontosan egy kell): %s' % (r['tabla'], len(talalat), r['kulcs']))
            mai = cella_hash(tabla.cella(talalat[0], r['mezo'])) if talalat else None
        except Hiba as e:
            raise Hiba('%s: %s' % (hely, e))
        db += 1
        if not van:
            ki[i] = beszur(sorok[i], adott or mai)
        leiras = '%s: %s %s %s' % (hely, r['tabla'], r['kulcs'], r['mezo'])
        if van and not adott:
            hianyzo.append(leiras)
        elif adott and adott != mai:
            elteroek.append(leiras)
    if ki_ut and not van:
        cel = os.path.abspath(ki_ut)
        if os.path.exists(cel):
            raise Hiba('a --ki létező fájlt nem ír felül: %s' % ki_ut)
        _atomikus_iras({cel: (None, '\n'.join(ki).encode('utf-8'))})
    return db, elteroek, hianyzo, van


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------
def _kiir_tovabbi(tovabbi):
    if tovabbi:
        print('figyelembe vett további láncok: %s' % ', '.join(sorted(set(tovabbi.values()))))


def _kiir_eredmeny(e, ir):
    fajtak = collections.Counter(s['fajta'] for s in e.uj_sorok)
    okok = collections.Counter(okkod(ok) for _r, ok in e.elutasitott)
    print('csere: %d, visszavonás: %d, származtatott: %d, változott cella: %d, elutasított: %d'
          % (fajtak['csere'], fajtak['visszavonas'], fajtak['szarmaztatott'], e.valtozott, len(e.elutasitott)))
    _kiir_tovabbi(e.tovabbi)
    if e.hash_nelkul:
        print('cella_hash nélkül jött: %d sor (ezeknél az elavulás nem ellenőrizhető)' % e.hash_nelkul)
    if okok:
        print('elutasítás okai: %s' % ', '.join('%s=%d' % x for x in sorted(okok.items())))
        for r, ok in e.elutasitott[:20]:
            print('  %s. sor: %s' % (r['_sor'], ok))
    if e.hash_kimaradt:
        print('FIGYELEM: %d fordítássor `forras_hash`-e nem a mai szakaszé: vagy elavult a fordítás, vagy a '
              'javítóréteg sorai még nem mind olvadtak be.' % len(e.hash_kimaradt))
    if not ir:
        print('próba: semmi nem íródott')


def _parser():
    ap = argparse.ArgumentParser(description='Közös adat-beolvasztó.')
    al = ap.add_subparsers(dest='parancs', required=True)
    for nev in ('beolvaszt', 'visszavon', 'visszajatszas', 'utomeres', 'hash', 'lenyomat', 'eredet'):
        p = al.add_parser(nev, allow_abbrev=False)
        p.add_argument('--gyoker', default=GYOKER)
        if nev == 'beolvaszt':
            p.add_argument('csere')
            p.add_argument('--lanc', required=True)
            p.add_argument('--naplo')
            p.add_argument('--alap')
            p.add_argument('--elutasitott')
            p.add_argument('--ir', action='store_true')
        elif nev == 'hash':
            p.add_argument('fajl')
            p.add_argument('--ref')
            p.add_argument('--ki')
        elif nev == 'lenyomat':
            p.add_argument('naplo')
            p.add_argument('--csere')
            p.add_argument('--alap')
        elif nev == 'eredet':
            p.add_argument('naplo')
            p.add_argument('--ir', action='store_true')
        elif nev == 'visszavon':
            p.add_argument('naplo')
            p.add_argument('azon')
            p.add_argument('--indok', required=True)
            p.add_argument('--ir', action='store_true')
        else:
            p.add_argument('naplo', nargs='+')
            if nev == 'utomeres':
                p.add_argument('--archivum-nelkul', action='store_true')
    return ap


def main(argv=None):
    a = _parser().parse_args(argv)
    gyoker = os.path.abspath(a.gyoker)
    try:
        if a.parancs == 'beolvaszt':
            e = beolvaszt_keszit(gyoker, a.csere, a.lanc, a.naplo, a.alap, a.elutasitott)
            _kiir_eredmeny(e, a.ir)
            if e.elutasitott and not a.elutasitott:
                if a.ir:
                    print('MEGÁLL: elutasított sor van; semmi nem íródott (--elutasitott FÁJL a többi beírásához)')
                return 1
            if a.ir:
                iras(e)
                print('írva: %d fájl' % len(e.fajlok))
                if e.elutasitott:
                    print('az elutasított sorok nem mentek be (%s); a többi beíródott' % a.elutasitott)
            return 1 if e.elutasitott else 0
        if a.parancs == 'visszavon':
            e = visszavon_keszit(gyoker, a.naplo, a.azon, a.indok)
            _kiir_eredmeny(e, a.ir)
            if a.ir:
                iras(e)
                print('írva: %d fájl' % len(e.fajlok))
            return 0
        if a.parancs == 'eredet':
            potolt, fajlok = eredet_potlas(gyoker, a.naplo)
            for kulcs, uj in potolt:
                print('%s: nyers -> %s' % (kulcs, uj))
            if a.ir:
                _atomikus_iras(fajlok)
            print('pótolt eredet: %d%s' % (len(potolt), '' if a.ir else ' (próba: semmi nem íródott)'))
            return 0
        if a.parancs == 'hash':
            db, elteroek, hianyzo, van = hash_kitolt(gyoker, a.fajl, a.ref, a.ki)
            for x in elteroek:
                print('elavult: %s' % x)
            for x in hianyzo:
                print('hiányzó hash: %s' % x)
            print('sor: %d, a cellától eltérő (elavult): %d' % (db, len(elteroek))
                  + (', hiányzó hash: %d' % len(hianyzo) if hianyzo else ''))
            if van:
                print('a `cella_hash` oszlop már megvan: nem íródik felül, semmi nem íródott')
            else:
                print('írva: %s' % a.ki if a.ki else 'próba: --ki nélkül semmi nem íródott')
            return 1 if elteroek or hianyzo else 0
        if a.parancs == 'lenyomat':
            if a.alap and not a.csere:
                raise Hiba('az --alap csak a --csere mellett adható')
            mezok, e = naplo_tervezet(gyoker, a.csere, a.naplo, a.alap) if a.csere else (lenyomat(gyoker, a.naplo), None)
            if e:
                _kiir_eredmeny(e, False)
                print('tervezett napló, alap=%s; a beíráskor ugyanez a csere-fájl és --alap kell' % e.uj_naplo.alap)
            print('bajt=%d sha1=%s tilto_bajt=%d tilto_sha1=%s engedely_bajt=%s engedely_sha1=%s' % mezok)
            return 1 if e and e.elutasitott else 0
        if a.parancs == 'visszajatszas':
            naplok, allapot, nevek = visszajatszas(gyoker, a.naplo)
            print('összevetett táblák: %s' % ', '.join(nevek))
            _kiir_tovabbi(allapot.tovabbi)
            par = [y for x in getattr(allapot, 'allapotok', [allapot]) for y in x.par_bajok().items()]
            for y in par:
                print('HIBA %s: %s' % y)
            if par:
                print('HIBA: %d magyar sornak nincs élő angol párja' % len(par))
                return 1
            print('EGYEZIK: %d napló, %d sor, %d változott cella'
                  % (len(naplok), sum(len(n.sorok) for n in naplok), len(allapot.valtozott_cellak())))
            return 0
        szamok, hibak, nevek, tovabbi = utomeres(gyoker, a.naplo, a.archivum_nelkul)
        sornaplo = szamok['sajat_sornaplo']
        if sornaplo:
            print('saját sornapló (nem tanúkapus; az őrző teszttel mérve): %d' % sornaplo)
        if nevek or sornaplo < len(a.naplo):
            print('összevetett táblák: %s' % (', '.join(nevek) or '- (a visszajátszás nem futott le)'))
        _kiir_tovabbi(tovabbi)
        print('csere: %d, ebből visszavont: %d, alaki (tanú nélkül, szabályból): %d, visszavonás: %d, származtatott: %d, változott cella: %d, '
              'tanúkapun bukott: %d, tanú elleni ellentmondás: %d'
              % (szamok['csere'], szamok['visszavont_csere'], szamok['alaki'], szamok['visszavonas'], szamok['szarmaztatott'],
                 szamok['valtozott_cella'], szamok['tanu_bukott'], szamok['ellentmondas']))
        if szamok['atemelt'] or szamok['potlo']:
            print('ebből átemelt (a rögzített %s napló sora): %d, pótló származtatott sor: %d'
                  % (', '.join(p.lanc for p in ATEMELT.PROFILOK if szamok['atemelt_lanc', p.lanc]) or ATEMELT.LANC,
                     szamok['atemelt'], szamok['potlo']))
            for nev, azonok in sorted(atemelt_irasok(a.naplo).items()):
                print('átemelt sor, amely %s-változást is hordoz (nem hiba, nézendő): %d: %s' % (nev, len(azonok), ', '.join(azonok)))
        r = rogzitett(gyoker)
        if r and (r.uj_oszlopok or r.fejsorok) and set(nevek) & set(ATEMELT.UJ_OSZLOPOK):
            print('nem összevetett (a rögzített napló engedélye): új oszlop: %s; fejsor: %s' % (
                ', '.join('%s:%s' % (t, o) for t, oo in sorted(r.uj_oszlopok.items()) for o in oo) or '-',
                ', '.join(r.fejsorok) or '-'))
        if szamok['tiltott']:
            print('tiltólista-kapu: %d hiba' % szamok['tiltott'])
        if szamok['folytatas']:
            print('K1 kapu (`folytatas`): %d hiba' % szamok['folytatas'])
        for h in hibak[:szamok['tiltott'] + szamok['engedely'] + szamok['folytatas'] + 50]:
            print('HIBA', h)
        kihagyva = szamok['kihagyott_idezet']
        if kihagyva:
            print('FIGYELEM, KIMARADT: %s idézet-visszakeresés: nincs tanúarchívum ezen a gépen; %d egyedi idézet (%d fájl) szövege '
                  'NINCS ellenőrizve, csak a fájlnév a hash-listán (%s). A teljes utómérés archívummal fut.'
                  % (ARCHIVUM_TANU, kihagyva, szamok['kihagyott_fajl'], ARCHIVUM_LISTA_UT))
        print(('RENDBEN%s' % (' (a kimaradt rész nélkül)' if kihagyva else '')) if not hibak else 'HIBA: %d' % len(hibak))
        return 1 if hibak else 0
    except Hiba as e:
        print('HIBA: %s' % e, file=sys.stderr)
        print('semmi nem íródott', file=sys.stderr)
        return 1 if a.parancs == 'visszajatszas' else 2


if __name__ == '__main__':
    sys.exit(main())
