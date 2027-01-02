#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
general.py -- F4 G1/G3/G4: a motivumlexikon generatorai.

Az `adat/` reteg (kanonikus igazsagforras, l. adat/SEMA.md) determinisztikus
kepe markdown-blokkokra forditva. Alapelv (F4_GENERATOR_BRIEF.md D1): a
generator elso korben SEMMIT nem ir felul -- alapertelmezesben a --kimenet
konyvtar ala termel (alapertelmezes: generalt_proba/), es a kimenet maga a
diff. Az elesites (a marker-blokkok tenyleges beirasa az eles fajlokba) kulon
tetel (G7), kulon commit, kimenetenkent emberi jovahagyas utan -- ezt a
szkript soha nem vegzi el magatol.

Marker-blokk, vegyes fajlban (D2):

    <!-- GENERÁLT-KEZDET: general.py --cel naplo#attekintes | forrás: ... | ts=... -->

    *Ez a blokk a táblában betöltött N motívum-ID-t fedi; ...*

    ...torzs...

    <!-- GENERÁLT-VÉGE: naplo#attekintes -->

A hatokor-sor szamai mindig a tablarol jonnek (sose beegetve), l.
hatokor_naplo_attekintes() es tarsai.

CLI:
    python eszkozok/general.py --cel {naplo,index,naplok,study,nyitott,mind}
                               [--id ID]
                               [--kimenet DIR]      # alapertelmezes: generalt_proba/
                               [--ir]               # csak ezzel ir eles fajlba
                               [--ellenoriz]         # nem ir; diffel, 1-gyel lep ki eltéresnel

F11 M2 (FELADATOK #11) ket celja a kezi forrasra (`motivumok/[ID].md`, sablon 9):
    python eszkozok/general.py --cel forras --id ID [--melyseg olvasoi|apparatus|belso]
                               [--forras-fajl UT] [--kimenet DIR]
        -- a forras nezetei szintszuressel (SEMA 3.10.1-3.10.4), a
           --kimenet/motivumok_nezet/ ala;
    python eszkozok/general.py --cel kinyeres --id ID [--forras-fajl UT]
                               [--jeloltek-fajl UT] [--kimenet DIR] [--ir]
        -- kinyeres (SEMA 3.10.5): JELÖLT -> jelolt-sor, ADAT-HIV / ADAT-ÉRTÉK
           ellenorzes, kinyeresi jelentes a --kimenet/kinyeres/ ala; a
           jeloltek-tablaba csak --ir mellett, hiba nelkuli futasban ir.
A 'mind' cel ezt a kettot nem futtatja.

--ir nelkul a szkript SOHA nem ir eles fajlba -- csak a --kimenet konyvtar
ala. Elesitheto cel harom van (ELESITHETO): naplo, index, nyitott. A naplok es
a study cel a briefek G7 tetele szerint ebben a fazisban NEM elesitheto --
csak probat termel, es --ellenoriz-zel PIROS, mert nincs mihez merni.

TSV-olvasas kizarolag split('\\t')-vel, iras '\\t'.join()-nal -- a `csv` modul
importja is tilos (CLAUDE.md, "TSV-olvasas" szakasz).

A forrasretegbol (`motivumok/[ID].md`) a beolvasztas KIZAROLAG a
BEOLVASZTHATO_SZAKASZOK allowlistjet olvashatja: a "Kulcsszavak részletesen"
szakaszt es a ⭐-prozat. A harom archiv szakasz (ARCHIV_SZAKASZOK) elavult,
tablarol levezetheto erteket hordoz, es nem olvashato -- l. K16 / D15.

Futtatas a repo gyokerebol:
    python eszkozok/general.py --cel naplo
    python eszkozok/general.py --cel index --ellenoriz
"""

import argparse
import datetime
import io
import os
import re
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ADAT = os.path.join(ROOT, 'adat')
MOTIVUMOK_TSV = os.path.join(ADAT, 'motivumok.tsv')
ELOFORDULASOK_TSV = os.path.join(ADAT, 'elofordulasok.tsv')
JELOLTEK_TSV = os.path.join(ADAT, 'jeloltek.tsv')
NAPLO_MD = os.path.join(ROOT, 'motivumlog', 'PaRDeS_motivumok.md')
INDEX_MD = os.path.join(ROOT, 'Lezart_tematikus_tanulmanyok_index.md')
NYITOTT_MD = os.path.join(ROOT, 'NYITOTT_FELADATOK.md')
NAPLOK_DIR = os.path.join(ROOT, 'tematikus_lezart', 'naplok')

# A meglévő 7 kereszthivatkozás-napló fájlneve -> motívum-ID (mérve, l.
# F4_GENERATOR_BRIEF.md G5). A HAMART-001-hez van napló, de nincs betöltve a
# motivumok.tsv-be; az ANTROP-001-hez nincs napló (a G5 ezt új fájlnévvel
# rendereli). A leképezés nem vezethető le fájlnév-mintából (a Melkizedek-fájl
# megtartja a "_tematikus" tagot, a többi eldobja), ezért tételes.
NAPLO_ID_TERKEP = {
    'Bun_kovetkezmenyeinek_gyuruzese_kereszthivatkozas_naplo.md': 'HAMART-001',
    'Hadesz_Seol_kereszthivatkozas_naplo.md': 'ALVIL-001',
    'Isten_fiai_Nefilim_Gibborim_kereszthivatkozas_naplo.md': 'MENNY-001',
    'Melkizedek_tematikus_kereszthivatkozas_naplo.md': 'KIRALY-001',
    'Rafaim_kereszthivatkozas_naplo.md': 'HODIT-001',
    'Segitsegul_hivni_az_Urat_kereszthivatkozas_naplo.md': 'ISTENTISZT-001',
    'Tehom_kereszthivatkozas_naplo.md': 'TEREMT-001',
}
ID_NAPLO_TERKEP = {azon: fajlnev for fajlnev, azon in NAPLO_ID_TERKEP.items()}

MOTIVUMOK_DIR = os.path.join(ROOT, 'motivumok')

# --- K16 / D15: mit szabad a forrasretegbol beolvasztani -------------------
#
# A het `motivumok/[ID].md` ot szakaszbol all, de kozuluk harom ARCHIV: a
# tartalmuk a D13 ota a generalt blokk birtoka (elofordulas-szam, statusz-
# cimke, index-sorszam), es a forrasretegben szandekosan ELAVULT ertekkel all
# -- pl. az ALVIL-001 "4 elofordulas"-a, miutan a tabla 6-ot mond. Ezek a
# szakaszok a fejlecukben *(archív ...)* jelolest hordoznak (K16), es a
# beolvasztas SOHA nem olvashatja oket: kulonben az elavult ertek visszaszivarog
# a generalt blokkba, es pont azt a reteget rontja el, amelyet a generator
# birtokol.
#
# A szures ALLOWLIST, nem tiltolista: nem a jelolest keressuk (az emberi
# olvasonak szol es elirhato), hanem tetelesen felsoroljuk, mi olvashato.
# Uj szakasz a forrasretegben alapertelmezesben NEM olvashato -- csak akkor,
# ha ide is felkerul, dontessel.
BEOLVASZTHATO_SZAKASZOK = (
    '## Kulcsszavak részletesen — naplóbejegyzés',
    '## ⭐ Emlékeztető küszöb — a napló mai bekezdése',
)

ARCHIV_SZAKASZOK = (
    '## Tematikus áttekintés — a napló mai tétele',
    '## Kulcsszó-index — a napló mai sora',
    '## Lezárt tanulmányok indexe — a mai kézi sor',
)


def forrasreteg_beolvaszthato_szakaszok(motivum_id):
    """A `motivumok/[ID].md` beolvaszthato szakaszai: {fejlec: torzs}.

    Csak a BEOLVASZTHATO_SZAKASZOK-ban felsorolt fejlecek kerulnek bele; minden
    mas szakasz -- nevezetesen a harom ARCHIV_SZAKASZOK-beli -- kimarad, akkor
    is, ha a fejlecrol hianyzik az *(archív ...)* jeloles. A fejlec-illesztes
    prefix-alapu, mert a jeloles a fejlec-sor vegen all.

    Hianyzo fajl eseten ures dict -- nem hiba: az ANTROP-001-nek pl. nincs
    minden szakasza.
    """
    ut = os.path.join(MOTIVUMOK_DIR, '%s.md' % motivum_id)
    if not os.path.exists(ut):
        return {}
    with io.open(ut, encoding='utf-8', newline='') as fh:
        sorok = fh.read().split('\n')

    eredmeny = {}
    aktualis = None
    for sor in sorok:
        if sor.startswith('## '):
            aktualis = None
            for fejlec in BEOLVASZTHATO_SZAKASZOK:
                if sor == fejlec or sor.startswith(fejlec + ' '):
                    aktualis = fejlec
                    eredmeny[fejlec] = []
                    break
            continue
        if aktualis is not None:
            eredmeny[aktualis].append(sor)

    return {k: '\n'.join(v).strip() for k, v in eredmeny.items()}


# A PARDES_DATUM kornyezeti valtozo (YYYY-MM-DD) felulirhatja a mai napot --
# kizarolag a nulla-diff A/B proba miatt (F05_SZOTAR_BRIEF.md D30,
# eszkozok/nulladiff.sh): a generalt fejlecek 'ts='/'Generálva:' mezoje
# maskulonben mindig a futtatas napja, ami ket kulon napon futtatott,
# egyebkent azonos generalast is elterotte tenne. Mas viselkedest nem erint.
TS = os.environ.get('PARDES_DATUM') or datetime.date.today().isoformat()

KONYV_NORMALIZALO_TSV = os.path.join(ROOT, 'konkordancia', 'Konyv_normalizalo_tabla.tsv')

# SZANDEKOSAN URES (K15/D14). Korabban ez a szotar javitotta a renderelo
# oldalan az elofordulasok.tsv negy hosszu konyvnev-varianset (`Jelenések`,
# `Lukács`, `Máté`, `Róma`). A javitas 2026-09-15-tol a TABLABAN tortent meg
# (13 sor, eszkozok/k15_konyvnev_normalizalas.py), mert a tabla kulcsa
# id + igehely: a renderelo-oldali alias csak a generatort javitotta volna
# meg, a gate.py-t, a lekerdez.py-t es minden jovobeli joint nem.
#
# JELENTO OR, amely NEM javit: ha ide barmi visszakerul, az azt jelenti, hogy
# a tabla ujra ket alakban tarol egy konyvet -- a helyes valasz a tabla
# javitasa, nem a szotar bovitese. A konyv_sorszam() ezert NEM hasznalja
# feloldasra; az ismeretlen token a hianyzo_konyvek jelentesbe kerul.
KONYV_ALIAS = {}


def konyv_sorrend_betolt():
    """{magyar_rövidítés: sorszám} -- a konkordancia/Konyv_normalizalo_tabla.tsv
    SORRENDJE maga a kanonikus sorrend (nincs önálló sorszám-oszlop, K13)."""
    _, sorok = tsv_beolvas(KONYV_NORMALIZALO_TSV)
    return {sor['Magyar rövidítés']: i for i, sor in enumerate(sorok)}


def konyv_sorszam(token, konyv_sorrend, hianyzo_konyvek):
    """A token kanonikus sorszáma. Ismeretlen könyvet a lista VÉGÉRE teszi,
    de felveszi a hianyzo_konyvek halmazba -- a hívó ezt jelentse, ne
    hallgassa el (F4_GENERATOR_BRIEF.md K13: "ne rendezd a lista végére
    némán").

    A KONYV_ALIAS itt szándékosan NEM oldja fel a tokent (K15/D14) -- a
    szótár üres, és ha nem az, az őr jelent, nem javít."""
    if KONYV_ALIAS:
        print('  K15-ŐR: a KONYV_ALIAS nem üres (%s) -- a könyvnév-normalizálás '
              'a táblában történik, nem a renderelőben (D14).'
              % ', '.join(sorted(KONYV_ALIAS)), file=sys.stderr)
    kulcs = token
    if kulcs in konyv_sorrend:
        return konyv_sorrend[kulcs]
    hianyzo_konyvek.add(token)
    return len(konyv_sorrend) + 1


def igehely_fejezet_vers(igehely):
    """(fejezet, vers) -- az igehely ELSŐ fejezet:vers párja; tartománynál
    (pl. '9:1-2', '7:1-28') a kezdőpont szerint rendezendő (K13)."""
    m = re.search(r'(\d+):(\d+)', igehely)
    return (int(m.group(1)), int(m.group(2))) if m else (0, 0)


def igehely_rendezo_kulcs(igehely, konyv_sorrend, hianyzo_konyvek):
    """Rendezőkulcs egy igehelyhez (vagy fő-előfordulás csoport-szöveghez):
    (könyv kanonikus sorszáma, fejezet, vers) -- K13."""
    token = konyv_token(igehely)
    fejezet, vers = igehely_fejezet_vers(igehely)
    return (konyv_sorszam(token, konyv_sorrend, hianyzo_konyvek), fejezet, vers)


# ---------------------------------------------------------------------------
# TSV I/O -- split('\t') / '\t'.join(), a csv modul nem hasznalhato ezeken a
# tablakon (CLAUDE.md, "TSV-olvasas" szakasz: a mezok szabad magyar szoveget
# tartalmaznak idezojelekkel, a csv ezt idezes-szintaxisnak veszi).
# ---------------------------------------------------------------------------

def tsv_beolvas(path):
    """(fejlec:list[str], sorok:list[dict]) -- '#' elotetsorok es ures sorok kihagyva."""
    with io.open(path, encoding='utf-8', newline='') as f:
        nyers = f.read()
    sorveg = '\r\n' if '\r\n' in nyers else '\n'
    nyers_sorok = nyers.split(sorveg)
    if nyers_sorok and nyers_sorok[-1] == '':
        nyers_sorok = nyers_sorok[:-1]
    fejlec_idx = next(i for i, s in enumerate(nyers_sorok) if s and not s.startswith('#'))
    fejlec = nyers_sorok[fejlec_idx].split('\t')
    sorok = []
    for s in nyers_sorok[fejlec_idx + 1:]:
        if not s.strip() or s.startswith('#'):
            continue
        mezok = s.split('\t')
        if len(mezok) != len(fejlec):
            raise ValueError('oszlopszám-eltérés a %s fájlban: %r' % (path, s))
        sorok.append(dict(zip(fejlec, mezok)))
    return fejlec, sorok


# F179 (N-F09f): az ujszovetsegi konyv-tokenek a normalizalo tablabol olvasva,
# NEM kezi listabol. A tabla sorrendje kanonikus (K13): a Mat (Mt) sortol a
# vegeig (Rev = Jel) az Ujszovetseg, 27 konyv. Korabban kezi lista volt, amelybol
# hianyzott a Gal, az Mk es mas konyvek (Jan, Ef, Fil, Kol, ...); a hianyzo
# konyvet a konyv_teszamentum() csendben OSZ-nek vette.
def ujszovetsegi_tokenek_betolt():
    """{magyar rövidítés} a normalizáló tábla Mat..Rev soraiból (27 könyv)."""
    _, sorok = tsv_beolvas(KONYV_NORMALIZALO_TSV)
    stepbible = [sor['STEPBible-rövidítés'] for sor in sorok]
    tol = stepbible.index('Mat')
    if stepbible[-1] != 'Rev' or len(sorok) - tol != 27:
        raise ValueError('Konyv_normalizalo_tabla.tsv: az Újszövetség nem a Mat..Rev záró 27 sor')
    return frozenset(sor['Magyar rövidítés'] for sor in sorok[tol:])


UJSZOVETSEGI_TOKENEK = ujszovetsegi_tokenek_betolt()


# DT-F127b (i), DT-F127d (1): a `jeloltek.tsv` `jelolt_tipus` mezője
# (`elofordulas` | `motivumkozi`, SEMA 2.4). Az előfordulás-jelöltet olvasó
# eszközök csak az `elofordulas` sorokat látják; a mező HIÁNYA (régi, 9 oszlopos
# munkalap vagy tesztadat) `elofordulas`-nak számít, az ÜRES érték nem (azt az
# ellenoriz.py 2/b. szabálya hibának jelzi).
# F212 (C6, N151, DT759): a `kapcsolat` a motívumon belüli igehely-pár jelöltje (`igehely` → `cel_igehely`, `cel_id`
# üres); a döntés után a `kapcsolatok.tsv` sora lesz belőle. Nem előfordulás és nem kizárt hely: az előfordulás-
# jelöltet olvasó eszköz nem látja, a nyílt mag kizárásai nem viszik.
# DT803 (F205): az igeszakasz-tanulmány igehelyenkénti blokkjaiból kinyert jelölt-fajták; a kulcsban a `targy` is
# részt vesz (Strong, vita címe, `hagyomany:tanu`, versszámozásnál üres). Nem előfordulás és nem kizárt hely.
TANULMANY_JELOLT_TIPUSOK = ('jelentespont', 'vita', 'visszhang', 'versszam')
JELOLT_TIPUSOK = ('elofordulas', 'motivumkozi', 'kapcsolat') + TANULMANY_JELOLT_TIPUSOK


def kapcsolat_jelolt_e(sor):
    return sor.get('jelolt_tipus') == 'kapcsolat'


def tanulmany_jelolt_e(sor):
    return sor.get('jelolt_tipus') in TANULMANY_JELOLT_TIPUSOK


def jelolt_elofordulas_e(sor):
    return sor.get('jelolt_tipus', 'elofordulas') == 'elofordulas'


def elofordulas_jeloltek(sorok):
    return [s for s in sorok if jelolt_elofordulas_e(s)]


def sorveg_elemez(path):
    """(domináns_sorvég, crlf_db, lf_db) -- a célfájl mai sorvég-arányának mérése (K7)."""
    with io.open(path, 'rb') as f:
        adat = f.read()
    crlf = adat.count(b'\r\n')
    lf_osszes = adat.count(b'\n')
    lf = lf_osszes - crlf
    domináns = '\r\n' if crlf > lf else '\n'
    return domináns, crlf, lf


def szoveg_beolvas(path):
    with io.open(path, encoding='utf-8') as f:
        return f.read()


def konyv_token(igehely):
    """A vezető könyvnév-token (pl. '1Móz', 'Zsolt', 'Lukács') a fejezet:vers előtt."""
    m = re.match(r'^(\d*[^\d\s]+)', igehely)
    return m.group(1) if m else igehely


def konyv_teszamentum(token):
    """'ÓSZ' vagy 'ÚSZ' a Konyv_normalizalo_tabla.tsv alapján (UJSZOVETSEGI_TOKENEK:
    Mt–Jel, teljes Újszövetség; F179). Ismeretlen token ÓSZ-nek számít, ezért az új
    könyvnév a táblába kerül, nem ide."""
    return 'ÚSZ' if token in UJSZOVETSEGI_TOKENEK else 'ÓSZ'


# ---------------------------------------------------------------------------
# Marker-blokkok
# ---------------------------------------------------------------------------

def blokk(cel_kulcs, forras_lista, hatokor_sor, torzs):
    fejl = '<!-- GENERÁLT-KEZDET: general.py --cel %s | forrás: %s | ts=%s -->' % (
        cel_kulcs, ', '.join(forras_lista), TS)
    veg = '<!-- GENERÁLT-VÉGE: %s -->' % cel_kulcs
    return '\n\n'.join([fejl, '*%s*' % hatokor_sor, torzs, veg])


def fejlec_stampel(cel, forras_lista):
    return '<!-- GENERÁLT: general.py --cel %s | forrás: %s | ts=%s -->' % (
        cel, ', '.join(forras_lista), TS)


# --- G7: marker-parok kezelese eles fajlban -------------------------------
#
# A blokk azonossaga a CEL-KULCS, nem a tartalom es nem a ts. A kezdo marker
# ts-e futasonkent valtozik, ezert az --ellenoriz a marker-parok KOZOTTI
# torzset veti ossze, nem a markereket.

MARKER_KEZDET = '<!-- GENERÁLT-KEZDET: general.py --cel %s |'
MARKER_VEGE = '<!-- GENERÁLT-VÉGE: %s -->'


def blokk_torzs(blokk_szoveg, cel_kulcs):
    """A marker-par kozotti torzs (a hatokor-sorral egyutt), markerek nelkul."""
    veg = MARKER_VEGE % cel_kulcs
    i = blokk_szoveg.index('-->') + len('-->')
    j = blokk_szoveg.index(veg)
    return blokk_szoveg[i:j]


def marker_par_keres(fajl_szoveg, cel_kulcs):
    """(kezdet_idx, torzs_kezdet, torzs_veg, veg_idx) vagy None."""
    kezd_minta = MARKER_KEZDET % cel_kulcs
    i = fajl_szoveg.find(kezd_minta)
    if i < 0:
        return None
    torzs_kezd = fajl_szoveg.index('-->', i) + len('-->')
    veg = MARKER_VEGE % cel_kulcs
    j = fajl_szoveg.find(veg, torzs_kezd)
    if j < 0:
        raise ValueError('nyitó marker záró pár nélkül: %s' % cel_kulcs)
    return i, torzs_kezd, j, j + len(veg)


def marker_blokkok_nelkul(fajl_szoveg):
    """A fajl szovege a GENERÁLT-KEZDET…GENERÁLT-VÉGE szakaszok NELKUL --
    a hatokor-szamlalok csak a kezi tartalmat lathatjak (l.
    naplo_bullet_szamlalo)."""
    return re.sub(r'<!-- GENERÁLT-KEZDET:.*?<!-- GENERÁLT-VÉGE: [^>]*-->',
                  '', fajl_szoveg, flags=re.S)


def blokk_beilleszt(fajl_szoveg, cel_kulcs, uj_blokk, horgony):
    """(uj_szoveg, mit_csinalt). Ha a marker-par megvan, a TORZSET csereli
    (a kezi tartalom a blokkon kivul erintetlen); ha nincs, a horgony-sor
    utan szurja be a teljes blokkot. Horgony nelkul/nem talalt horgonynal
    hibat dob -- nem tippel helyet."""
    talalat = marker_par_keres(fajl_szoveg, cel_kulcs)
    if talalat:
        _, tk, tv, _ = talalat
        regi = fajl_szoveg[tk:tv]
        uj = blokk_torzs(uj_blokk, cel_kulcs)
        if regi == uj:
            return fajl_szoveg, 'változatlan'
        return fajl_szoveg[:tk] + uj + fajl_szoveg[tv:], 'frissítve'
    if horgony is None:
        raise ValueError('nincs marker-pár és nincs horgony: %s' % cel_kulcs)
    if fajl_szoveg.count(horgony) != 1:
        raise ValueError('a horgony %d helyen illeszkedik (%s): %r'
                         % (fajl_szoveg.count(horgony), cel_kulcs, horgony))
    return fajl_szoveg.replace(horgony, horgony + '\n\n' + uj_blokk, 1), 'beszúrva'


# ---------------------------------------------------------------------------
# Adatszervezés
# ---------------------------------------------------------------------------

def elofordulasok_id_szerint(elofordulasok):
    csoport = {}
    for sor in elofordulasok:
        csoport.setdefault(sor['id'], []).append(sor)
    return csoport


def fo_elofordulas_csoportok(sorok):
    """Egy ID sorai közül a fo_elofordulas mező distinct értékei, a sorokban
    való első megjelenés sorrendjében (l. adat/SEMA.md 2.2.3 -- csoportkulcs,
    nem igen/nem)."""
    latott = []
    for sor in sorok:
        cs = sor.get('fo_elofordulas', '')
        if cs and cs not in latott:
            latott.append(cs)
    return latott


# ---------------------------------------------------------------------------
# G3 -- motívumnapló generált szakaszai
# ---------------------------------------------------------------------------

def naplo_bullet_szamlalo(naplo_szoveg):
    """(felszint, alpont) -- a '## Tematikus áttekintés' szakasz '- ' kezdetű
    top-szintű, illetve behúzott '  - ↳' alpont tételeinek száma.

    K12': a hatókör-sor számlálója és nevezője azonos granularitású legyen.
    A HODIT-001 betöltött ID ebben a szakaszban CSAK alpontként szerepelt
    ('  - ↳ Rafeusok/óriás-népek …'), tehát a puszta top-szintű szám nem
    volna azonos granularitású -- a generátor ezért a felszint + alpont
    számot használja (l. render_naplo_attekintes()).

    A GENERÁLT MARKER-BLOKKOK TARTALMA KIMARAD a számlálásból (G7). Enélkül
    a blokk a SAJÁT sorait is beleszámolná az élesítés után, tehát a
    hatókör-sor önmagától függne, és soha nem érne fixpontot."""
    szoveg = marker_blokkok_nelkul(naplo_szoveg)
    m = re.search(r'^## Tematikus áttekintés\n(.*?)\n## ', szoveg, re.S | re.M)
    if not m:
        return None
    szakasz = m.group(1)
    sorok = szakasz.split('\n')
    felszint = sum(1 for sor in sorok if re.match(r'^- ', sor))
    alpont = sum(1 for sor in sorok if re.match(r'^\s+- ', sor))
    return felszint, alpont


def render_naplo_attekintes(motivumok, elof_id_szerint, naplo_szoveg):
    n_betoltott = len(motivumok)
    bullet_szamok = naplo_bullet_szamlalo(naplo_szoveg)
    if bullet_szamok is None:
        hatokor = 'Ez a blokk a táblában betöltött %d motívum-ID-t fedi.' % n_betoltott
    else:
        felszint, alpont = bullet_szamok
        teljes = felszint + alpont
        hatokor = ('Ez a blokk a táblában betöltött %d motívum-ID-t fedi; a napló '
                    'Tematikus áttekintés szakasza a blokkon kívül további %d kézi '
                    'tételt sorol fel (%d felső szint + %d alpont -- K12\': azonos '
                    'granularitás, az alpontok is számítanak), amelyek kézi '
                    'karbantartásban maradnak.'
                    % (n_betoltott, teljes, felszint, alpont))

    tema_szerint = {}
    for m in motivumok:
        tema_szerint.setdefault(m.get('tema') or '(nincs téma megadva)', []).append(m)

    sorok = []
    for tema in sorted(tema_szerint):
        sorok.append('**%s**' % tema)
        for m in tema_szerint[tema]:
            sorai = elof_id_szerint.get(m['id'], [])
            n_fo = len(fo_elofordulas_csoportok(sorai))
            m_sor = len(sorai)
            sorok.append('- %s `[ID: %s]` — %s fő előfordulás / %s igehely-sor — %s (%s, %s)'
                          % (m['cim'], m['id'], n_fo, m_sor, m['statusz'],
                             m['statusz_verzio'], m['statusz_datum']))
        sorok.append('')

    return blokk('naplo#attekintes', ['adat/motivumok.tsv', 'adat/elofordulasok.tsv'],
                  hatokor, '\n'.join(sorok).strip())


def render_naplo_kuszob(motivumok, elof_id_szerint):
    n_betoltott = len(motivumok)
    hatokor = 'Ez a blokk a táblában betöltött %d motívum-ID fejsorát fedi.' % n_betoltott

    sorok = []
    for m in sorted(motivumok, key=lambda r: r['id']):
        sorai = elof_id_szerint.get(m['id'], [])
        n_fo = len(fo_elofordulas_csoportok(sorai))
        sorok.append('**%s** `[ID: %s]` — %s (%s, %s), %s fő előfordulás.'
                      % (m['cim'], m['id'], m['statusz'], m['statusz_verzio'],
                         m['statusz_datum'], n_fo))
        sorok.append('*(a bekezdés-próza a G2 után a `motivumok/%s.md`-ből fűződik ide)*'
                      % m['id'])
        sorok.append('')

    return blokk('naplo#kuszob', ['adat/motivumok.tsv', 'adat/elofordulasok.tsv'],
                  hatokor, '\n'.join(sorok).strip())


def render_naplo_kulcsszo_index(motivumok, elof_id_szerint, konyv_sorrend, hianyzo_konyvek):
    n_betoltott = len(motivumok)
    hatokor = ('Ez a blokk a táblában betöltött %d motívum-ID kulcsszó-sorát fedi; '
                'a ⭐ küszöb (3+ előfordulás) kizárólag a fő előfordulás oszlopot nézi. '
                'Az Igehelyek oszlop a fő előfordulásokat hozza, nem a teljes listát '
                '(K14) -- a teljes lista a könyv-indexben áll.' % n_betoltott)

    fejlec = '| Kulcsszó | Téma | ÓSZ/ÚSZ | Fő előfordulás | Igehelyek |'
    elvalaszto = '|---|---|---|---|---|'
    sorok = [fejlec, elvalaszto]
    for m in sorted(motivumok, key=lambda r: r['id']):
        sorai = elof_id_szerint.get(m['id'], [])
        csoportok = fo_elofordulas_csoportok(sorai)
        tokenek = {konyv_teszamentum(konyv_token(s['igehely'])) for s in sorai}
        if tokenek == {'ÓSZ'}:
            irany = 'ÓSZ'
        elif tokenek == {'ÚSZ'}:
            irany = 'ÚSZ'
        else:
            irany = 'ÓSZ+ÚSZ'
        csoportok_rendezve = sorted(
            csoportok, key=lambda cs: igehely_rendezo_kulcs(cs, konyv_sorrend, hianyzo_konyvek))
        igehelyek = ', '.join(csoportok_rendezve)
        sorok.append('| %s `[ID: %s]` | %s | %s | %d | %s |'
                      % (m['ui_cimke'], m['id'], m.get('tema') or '—', irany,
                         len(csoportok), igehelyek))

    return blokk('naplo#kulcsszo_index', ['adat/motivumok.tsv', 'adat/elofordulasok.tsv'],
                  hatokor, '\n'.join(sorok))


def render_naplo_konyv_index(elofordulasok, konyv_sorrend, hianyzo_konyvek):
    hatokor = ('Ez a blokk az elofordulasok.tsv mind a %d sorát könyv szerint bontja, '
                'a táblában betöltött motívum-ID-kre korlátozva; a könyvek és az '
                'igehelyek kanonikus sorrendben állnak (K13).' % len(elofordulasok))

    konyv_szerint = {}
    for sor in elofordulasok:
        token = konyv_token(sor['igehely'])
        konyv_szerint.setdefault(token, []).append(sor)

    def konyv_rendezo(token):
        return (konyv_sorszam(token, konyv_sorrend, hianyzo_konyvek), token)

    sorok = ['| Könyv | Igehely-sor | Tételek |', '|---|---|---|']
    for token in sorted(konyv_szerint, key=konyv_rendezo):
        tetelek = sorted(
            konyv_szerint[token],
            key=lambda s: igehely_rendezo_kulcs(s['igehely'], konyv_sorrend, hianyzo_konyvek))
        lista = ', '.join('%s [%s]' % (s['igehely'], s['id']) for s in tetelek)
        sorok.append('| %s | %d | %s |' % (token, len(tetelek), lista))

    return blokk('naplo#konyv_index', ['adat/elofordulasok.tsv'], hatokor, '\n'.join(sorok))


def general_naplo_blokkok(motivumok, elofordulasok, naplo_szoveg,
                           konyv_sorrend, hianyzo_konyvek):
    """[(cel_kulcs, blokk_szoveg)] -- a napló négy generált blokkja, az
    élesítéshez (G7) és a próba-kimenethez egyaránt ebből épül a fájl."""
    elof_id_szerint = elofordulasok_id_szerint(elofordulasok)
    return [
        ('naplo#attekintes',
         render_naplo_attekintes(motivumok, elof_id_szerint, naplo_szoveg)),
        ('naplo#kuszob',
         render_naplo_kuszob(motivumok, elof_id_szerint)),
        ('naplo#kulcsszo_index',
         render_naplo_kulcsszo_index(motivumok, elof_id_szerint, konyv_sorrend,
                                      hianyzo_konyvek)),
        ('naplo#konyv_index',
         render_naplo_konyv_index(elofordulasok, konyv_sorrend, hianyzo_konyvek)),
    ]


def general_naplo(motivumok, elofordulasok, naplo_szoveg, konyv_sorrend, hianyzo_konyvek):
    blokkok = [b for _, b in general_naplo_blokkok(
        motivumok, elofordulasok, naplo_szoveg, konyv_sorrend, hianyzo_konyvek)]
    fejl = fejlec_stampel('naplo', ['adat/motivumok.tsv', 'adat/elofordulasok.tsv'])
    return fejl + '\n\n' + '\n\n---\n\n'.join(blokkok) + '\n'


# ---------------------------------------------------------------------------
# G4 -- Lezárt tematikus tanulmányok index
# ---------------------------------------------------------------------------

def naplo_zart_id_lista(naplo_szoveg):
    """[ID: XXX-NNN] tokenek, amelyek ugyanabban a SORBAN '✅' ÉS 'LEZÁRVA'
    szót viselnek -- ugyanaz az elsődleges ellenőrzési módszer, amit a
    Lezart_tematikus_tanulmanyok_index.md karbantartási szabálya leír
    ('grep -n "✅.*LEZÁRVA"'), sor-szinten (nem bekezdés-szinten -- a
    Kulcsszó-index egyetlen, blank-line nélküli markdown-táblázat-bekezdés,
    ahol bekezdés-szintű keresés minden benne szereplő ID-t hamisan
    "zártnak" jelölne)."""
    talalt = set()
    for sor in marker_blokkok_nelkul(naplo_szoveg).split('\n'):
        if '✅' in sor and 'LEZÁRVA' in sor:
            for m in re.finditer(r'\[ID:\s*([A-ZÁÉÍÓÖŐÚÜŰ]+-\d+)\]', sor):
                talalt.add(m.group(1))
    return talalt


def render_index(motivumok, elofordulasok, naplo_szoveg, konyv_sorrend, hianyzo_konyvek):
    elof_id_szerint = elofordulasok_id_szerint(elofordulasok)
    lezart_szurt = [m for m in motivumok if m.get('statusz') != 'feldolgozás alatt']
    n_betoltott = len(lezart_szurt)

    zart_a_naploban = naplo_zart_id_lista(naplo_szoveg)
    tablaban_levo_id = {m['id'] for m in motivumok}
    hianyzo = sorted(zart_a_naploban - tablaban_levo_id)

    hatokor = ('Ez a blokk a táblában publikálható/véglegesített %d motívum-ID-t fedi; '
                'a Megjegyzés oszlop nem generálható (l. G2), a marker-blokkon kívül marad.'
                % n_betoltott)

    sorok = ['| # | Motívum | Fájlnév | Érintett igehelyek |', '|---|---|---|---|']
    for i, m in enumerate(sorted(lezart_szurt, key=lambda r: r['id']), start=1):
        sorai = elof_id_szerint.get(m['id'], [])
        csoportok = sorted(
            fo_elofordulas_csoportok(sorai),
            key=lambda cs: igehely_rendezo_kulcs(cs, konyv_sorrend, hianyzo_konyvek))
        erintett = ('%s (%d fő előfordulás / %d igehely-sor)'
                     % (' → '.join(csoportok) if csoportok else '—', len(csoportok), len(sorai)))
        sorok.append('| %d | %s `[ID: %s]` | %s | %s |'
                      % (i, m['cim'], m['id'], m.get('forras_study') or '—', erintett))

    torzs = '\n'.join(sorok)
    if hianyzo:
        torzs += ('\n\n⚠️ **HIÁNYZÓ TÉTEL** -- a napló a következő ID(k)et "✅ ... LEZÁRVA" '
                   'jelöléssel dokumentálja, de a `adat/motivumok.tsv` nem tartalmazza őket: '
                   '%s. (K8 -- ez nem generálási hiba, hanem az F3 betöltés hatókörének '
                   'hiánya; l. F4_GENERATOR_BRIEF.md §5.)' % ', '.join(hianyzo))

    blk = blokk('index', ['adat/motivumok.tsv', 'adat/elofordulasok.tsv'], hatokor, torzs)
    return blk, hianyzo


def general_index(motivumok, elofordulasok, naplo_szoveg, konyv_sorrend, hianyzo_konyvek):
    """(fajl_tartalom, [(cel_kulcs, blokk)], hianyzo) -- a próba-kimenethez a
    teljes fájl, az élesítéshez a blokk-lista."""
    blk, hianyzo = render_index(motivumok, elofordulasok, naplo_szoveg,
                                 konyv_sorrend, hianyzo_konyvek)
    fejl = fejlec_stampel('index', ['adat/motivumok.tsv', 'adat/elofordulasok.tsv'])
    return fejl + '\n\n' + blk + '\n', [('index', blk)], hianyzo


# ---------------------------------------------------------------------------
# G6 -- NYITOTT_FELADATOK.md: a nyitott jelöltek és a motívum-státuszok
# ---------------------------------------------------------------------------
#
# A fájl túlnyomó része kézzel írt, hosszú prózájú feladatlista, és az is
# marad: EGYETLEN blokk generálódik, marker közé (brief G7). A blokk azt a két
# listát fedi, amely ma is a táblából olvasható ki, de a fájlban nem szerepel
# -- a `jeloltek.tsv` `dontes=nyitva` sorait (ezek a 2. szabály szerinti,
# döntésre váró jelöltek) és a `motivumok.tsv` státusz-oszlopát.

def cella(ertek):
    """Markdown-tábla cella: a `|` elhatárolna egy oszlopot, a sortörés
    szétvágná a sort -- mindkettő escape-elendő. Üres mező `—`."""
    sz = (ertek or '').strip()
    if not sz:
        return '—'
    return sz.replace('|', '\\|').replace('\n', ' ')


def render_nyitott(motivumok, elofordulasok, jeloltek, konyv_sorrend, hianyzo_konyvek):
    nyitott = [j for j in jeloltek if j.get('dontes') == 'nyitva']
    n_be = sum(1 for j in jeloltek if j.get('dontes') == 'beépítve')
    n_el = sum(1 for j in jeloltek if j.get('dontes') == 'elutasítva')
    erintett_id = sorted({j['id'] for j in nyitott})

    hatokor = ('Ez a blokk a `jeloltek.tsv` %d nyitott (`dontes=nyitva`) sorát fedi '
                '%d motívum-ID-ről, és a `motivumok.tsv` %d státusz-sorát. A %d '
                'beépítve és %d elutasítva döntésű jelölt nem tartozik ide. A fájl '
                'minden más szakasza kézi, a marker-blokkon kívül marad.'
                % (len(nyitott), len(erintett_id), len(motivumok), n_be, n_el))

    sorok = ['### Nyitott jelöltek (`adat/jeloltek.tsv`, `dontes=nyitva`)', '']
    if nyitott:
        sorok.append('| # | Motívum-ID | Igehely | Forrás-keresés | Indoklás | Dátum |')
        sorok.append('|---|---|---|---|---|---|')
        rendezett = sorted(
            nyitott,
            key=lambda j: (j['id'],
                           igehely_rendezo_kulcs(j.get('igehely', ''),
                                                  konyv_sorrend, hianyzo_konyvek)))
        for i, j in enumerate(rendezett, start=1):
            sorok.append('| %d | `[ID: %s]` | %s | %s | %s | %s |'
                          % (i, j['id'], cella(j.get('igehely')),
                             cella(j.get('forras_kereses')), cella(j.get('indoklas')),
                             cella(j.get('datum'))))
    else:
        sorok.append('*Nincs nyitott jelölt a táblában.*')

    elof_id_szerint = elofordulasok_id_szerint(elofordulasok)
    sorok.append('')
    sorok.append('### Motívum-státuszok (`adat/motivumok.tsv`)')
    sorok.append('')
    sorok.append('| Motívum | Státusz | Verzió | Státusz dátuma | Fő előfordulás | '
                  'Nyitott jelölt | Forrás-study |')
    sorok.append('|---|---|---|---|---|---|---|')
    nyitott_darab = {}
    for j in nyitott:
        nyitott_darab[j['id']] = nyitott_darab.get(j['id'], 0) + 1
    for m in sorted(motivumok, key=lambda r: r['id']):
        sorai = elof_id_szerint.get(m['id'], [])
        n_fo = len(fo_elofordulas_csoportok(sorai))
        sorok.append('| %s `[ID: %s]` | %s | %s | %s | %d fő / %d sor | %d | %s |'
                      % (cella(m.get('cim')), m['id'], cella(m.get('statusz')),
                         cella(m.get('statusz_verzio')), cella(m.get('statusz_datum')),
                         n_fo, len(sorai), nyitott_darab.get(m['id'], 0),
                         cella(m.get('forras_study'))))

    return blokk('nyitott',
                  ['adat/jeloltek.tsv', 'adat/motivumok.tsv', 'adat/elofordulasok.tsv'],
                  hatokor, '\n'.join(sorok))


def general_nyitott(motivumok, elofordulasok, jeloltek, konyv_sorrend, hianyzo_konyvek):
    """(fajl_tartalom, [(cel_kulcs, blokk)]) -- a próba-kimenethez a teljes
    fájl, az élesítéshez a blokk-lista."""
    blk = render_nyitott(motivumok, elofordulasok, jeloltek,
                          konyv_sorrend, hianyzo_konyvek)
    fejl = fejlec_stampel('nyitott', ['adat/jeloltek.tsv', 'adat/motivumok.tsv'])
    return fejl + '\n\n' + blk + '\n', [('nyitott', blk)]


# ---------------------------------------------------------------------------
# G5 -- kereszthivatkozás-naplók + a hiánylista (K9)
# ---------------------------------------------------------------------------

def jeloltek_id_szerint(jeloltek):
    csoport = {}
    for sor in jeloltek:
        csoport.setdefault(sor['id'], []).append(sor)
    return csoport


def render_naplo_egy_id(m, jeloltek_id, elof_id, konyv_sorrend, hianyzo_konyvek):
    """A sablon szerkezete (4_PaRDeS_tematikus_sablon.md, 'Kötelező napló'):
    vizsgált kulcsszavak -> nyers találatok forrásonként -> tartalmi
    minősítés MINDEN jelöltre -> végső döntés és indoklás -> összegzés.
    A vizsgált kulcsszavak Strong-listája és a named-teacher gap-jelzés a
    jeloltek.tsv-ből nem vezethető le (l. brief G5) -- ez itt explicit
    jelölve, nem hallgatva el."""
    gerinc_elemek = sorted({s['gerinc_elem'] for s in elof_id if s.get('gerinc_elem')})

    forrasok = {}
    for j in jeloltek_id:
        forrasok.setdefault(j['forras_kereses'], []).append(j)

    sorok = []
    sorok.append('## Vizsgált kulcsszavak (részleges, a `gerinc_elem` mezőből -- Strong-lista nem vezethető le a `jeloltek.tsv`-ből)')
    sorok.append(', '.join('`%s`' % g for g in gerinc_elemek) if gerinc_elemek else '(nincs gerinc_elem rögzítve)')
    sorok.append('')
    sorok.append('## Nyers találatok forrásonként')
    for forras in sorted(forrasok):
        sorok.append('- **%s** — %d jelölt' % (forras, len(forrasok[forras])))
    sorok.append('')
    sorok.append('## Tartalmi minősítés minden jelöltre')
    sorok.append('| Igehely | Forrás | Döntés | Indoklás | Dátum |')
    sorok.append('|---|---|---|---|---|')
    jeloltek_rendezve = sorted(
        jeloltek_id, key=lambda r: igehely_rendezo_kulcs(r['igehely'], konyv_sorrend, hianyzo_konyvek))
    for j in jeloltek_rendezve:
        sorok.append('| %s | %s | %s | %s | %s |'
                      % (j['igehely'], j['forras_kereses'], j['dontes'], j['indoklas'], j['datum']))
    sorok.append('')

    n = len(jeloltek_id)
    n_be = sum(1 for j in jeloltek_id if j['dontes'] == 'beépítve')
    n_el = sum(1 for j in jeloltek_id if j['dontes'] == 'elutasítva')
    n_ny = sum(1 for j in jeloltek_id if j['dontes'] == 'nyitva')
    sorok.append('## Végső döntés és összegzés')
    sorok.append('%d jelölt vizsgálva a `jeloltek.tsv`-ben; %d beépítve, %d elutasítva, %d nyitva.'
                  % (n, n_be, n_el, n_ny))
    sorok.append('')
    sorok.append('*Named-teacher gap-jelzés és a vizsgált kulcsszavak teljes Strong-listája a '
                  'forrásrétegben (`motivumok/%s.md`, G2) él -- innen nem vezethető le '
                  '(F4_GENERATOR_BRIEF.md G5).*' % m['id'])

    fejsor = '# %s -- kereszthivatkozás-napló `[ID: %s]` (generált)' % (m['cim'], m['id'])
    hatokor = ('Ez a blokk a `jeloltek.tsv` %d sorát fedi a `[ID: %s]` motívumhoz; a vizsgált '
                'kulcsszavak Strong-listája és a named-teacher gap-jelzés nem generálható, '
                'a forrásrétegben él (G2).' % (n, m['id']))
    return blokk('naplok --id %s' % m['id'], ['adat/jeloltek.tsv', 'adat/elofordulasok.tsv'],
                  hatokor, fejsor + '\n\n' + '\n'.join(sorok))


def naplo_hianylista_sorok(jeloltek):
    """G5 kötelező melléktermék (K9): a tematikus_lezart/naplok/ alatti hét
    meglévő napló minősítő táblázatainak ❌-sorai, amelyek NINCSENEK a
    jeloltek.tsv-ben. A táblázat-cella szerkezete a hét fájlban nem
    egységes (3 vagy 4 oszlop) -- ezért a döntés-cellát tartalom szerint
    (a '❌'-lal kezdődő cella), nem pozíció szerint azonosítja."""
    jel_id_szerint = jeloltek_id_szerint(jeloltek)
    sorok = []
    for fajlnev in sorted(NAPLO_ID_TERKEP):
        azon = NAPLO_ID_TERKEP[fajlnev]
        path = os.path.join(NAPLOK_DIR, fajlnev)
        if not os.path.exists(path):
            continue
        szoveg = szoveg_beolvas(path)
        meglevo_elutasitott = {j['igehely'] for j in jel_id_szerint.get(azon, [])
                                if j['dontes'] == 'elutasítva'}
        for sor in szoveg.split('\n'):
            sor = sor.strip()
            if not sor.startswith('|') or '❌' not in sor:
                continue
            cellak = [c.strip() for c in sor.strip('|').split('|')]
            if len(cellak) < 3:
                continue
            dontes_cella = next((c for c in cellak if c.startswith('❌')), None)
            if dontes_cella is None:
                continue
            jelolt = cellak[0]
            indoklas = cellak[-1]
            if jelolt in meglevo_elutasitott:
                continue
            teljes_lc = ' '.join(cellak).lower()
            if 'gap' in teljes_lc:
                tipus = 'gap'
            elif 'elhatárol' in teljes_lc:
                tipus = 'elhatarolas'
            else:
                tipus = 'elutasitva'
            sorok.append({
                'id': azon,
                'jelolt': jelolt,
                'tipus': tipus,
                'forras_naplo': 'tematikus_lezart/naplok/' + fajlnev,
                'indoklas': indoklas,
            })
    return sorok


# K9': a HAMART-001-nek egyetlen sora sincs a jeloltek.tsv-ben -- a teljes ID
# hianyzik a tablabol (ismert F3-betoltesi hiany). Az o "hianyai" ezert nem
# 32 onallo lelet, hanem egyetlen ismert hiany kovetkezmenye; a hat betoltott
# ID tenyleges hianyaitol kulon blokkban allnak, hogy a szam ne fusson ossze.
K9_KULON_BLOKK_ID = 'HAMART-001'


def hianylista_blokkok(sorok, jeloltek):
    """(betoltott_sorok, kulon_sorok) -- a K9' ketteosztas. A besorolas nem
    beegetett ID-lista: az kerul a kulon blokkba, amelynek EGYETLEN sora sincs
    a jeloltek.tsv-ben (tehat a teljes ID hianyzik), es amely a
    K9_KULON_BLOKK_ID."""
    jel_id_szerint = jeloltek_id_szerint(jeloltek)
    kulon = [s for s in sorok
             if s['id'] == K9_KULON_BLOKK_ID and not jel_id_szerint.get(s['id'])]
    kulon_id = {s['id'] for s in kulon}
    betoltott = [s for s in sorok if s['id'] not in kulon_id]
    return betoltott, kulon


def hianylista_tsv_szoveg(betoltott, kulon):
    """A ket blokk egyetlen TSV-ben, lathato blokkhatarral. A '#' elotetsorokat
    a tsv_beolvas() kihagyja, tehat a fajl gepileg tovabbra is egy tabla."""
    fejlec = ['id', 'jelolt', 'tipus', 'forras_naplo', 'indoklas']

    def adatsorok(lista):
        return ['\t'.join(s[m].replace('\t', ' ') for m in fejlec) for s in lista]

    kulon_id = sorted({s['id'] for s in kulon})
    ki = []
    ki.append('# F4 napló-hiánylista (K9/K9\') -- KÉT BLOKK, l. F4_GENERATOR_BRIEF.md 3. pont')
    ki.append('# 1. blokk: a betöltött motívum-ID-k TÉNYLEGES hiányai (%d sor) -- '
              'ezek a naplókban ❌-szal minősített jelöltek, amelyek nincsenek a '
              'jeloltek.tsv-ben.' % len(betoltott))
    ki.append('# 2. blokk: %s (%d sor) -- EGYETLEN ismert F3-hiány következménye, '
              'nem %d önálló lelet: ennek az ID-nek egyetlen sora sincs a '
              'jeloltek.tsv-ben, mert maga az ID nincs betöltve.'
              % (', '.join(kulon_id) or '(üres)', len(kulon), len(kulon)))
    ki.append('#')
    ki.append('\t'.join(fejlec))
    ki.append('# --- 1. BLOKK: betöltött ID-k tényleges hiányai (%d sor) ---' % len(betoltott))
    ki.extend(adatsorok(betoltott))
    ki.append('# --- 2. BLOKK: %s -- ismert F3-betöltési hiány következménye (%d sor) ---'
              % (', '.join(kulon_id) or '(üres)', len(kulon)))
    ki.extend(adatsorok(kulon))
    return '\n'.join(ki) + '\n'


# ---------------------------------------------------------------------------
# G6 -- tematikus study 1. pont (hétoszlopos táblázat)
# ---------------------------------------------------------------------------

def studytabla_pardes_oszlop(sor):
    """A harmadik oszlop -- pardes_szint + felmerult_tanulmany összefűzése.
    Ahol a felmerult_tanulmany üres, csak a szint áll ott -- nem pótolható
    találgatással (F4_GENERATOR_BRIEF.md G6)."""
    szint = sor.get('pardes_szint') or ''
    felmerult = sor.get('felmerult_tanulmany') or ''
    if szint and felmerult:
        return '%s — %s' % (szint, felmerult)
    return szint or felmerult or '—'


def studytabla_jelentes_oszlop(sor):
    en = sor.get('jelentes_en') or ''
    hu = sor.get('jelentes_hu') or ''
    if en and hu:
        return '"%s" — magyarul: "%s"' % (en, hu)
    if en:
        return '"%s"' % en
    if hu:
        return 'magyarul: "%s"' % hu
    return '—'


def render_study_egy_id(m, sorai, konyv_sorrend, hianyzo_konyvek):
    sorai_rendezve = sorted(
        sorai, key=lambda s: igehely_rendezo_kulcs(s['igehely'], konyv_sorrend, hianyzo_konyvek))
    hatokor = ('Ez a blokk a `[ID: %s]` motívum %d igehely-sorát fedi az `elofordulasok.tsv`-ből, '
                'kanonikus sorrendben (K13); a hiányzó BDB-mezők helyén "—" áll.'
                % (m['id'], len(sorai_rendezve)))
    sorok = ['| Igehely | Kapcsolódás | PaRDeS-szint, ahol felmerült | Strong-szám(ok) | '
             'BDB-entry-id | Sense-szám | Jelentés-szöveg (EN + HU) |',
             '|---|---|---|---|---|---|---|']
    for s in sorai_rendezve:
        bdb_cella = s.get('lexikon_entry_id') or '—' if s.get('lexikon_szotar') == 'BDB' else '—'
        sorok.append('| %s | %s | %s | %s | %s | %s | %s |' % (
            s['igehely'], s['kapcsolodas'], studytabla_pardes_oszlop(s),
            s.get('strong') or '—', bdb_cella,
            s.get('jelentes_szam') or '—', studytabla_jelentes_oszlop(s)))
    return blokk('study --id %s' % m['id'], ['adat/elofordulasok.tsv'], hatokor, '\n'.join(sorok))


# ---------------------------------------------------------------------------
# Kimenet-írás
# ---------------------------------------------------------------------------

def kiirt_ut(ut):
    """Az út a futásnaplóba: a repón belül ROOT-relatív, máshol abszolút. A
    `--kimenet` (pl. az E28 ideiglenes könyvtára) más meghajtón is lehet,
    mint a repó (Windows: a munkakönyvtár D:-n, a TEMP C:-n), és ott az
    os.path.relpath ValueError-t dob."""
    try:
        return os.path.relpath(ut, ROOT)
    except ValueError:
        return os.path.abspath(ut)


def kimenet_ir(args, relativ_ut, tartalom, forras_ut_a_sorveghez):
    domináns, crlf, lf = sorveg_elemez(forras_ut_a_sorveghez)
    print('  sorvég a célfájlban (%s): CRLF=%d, LF=%d -> domináns=%r'
          % (os.path.relpath(forras_ut_a_sorveghez, ROOT), crlf, lf, domináns))

    cel_ut = os.path.join(args.kimenet, relativ_ut)
    if args.ellenoriz:
        print('  --ellenoriz: nincs írás (K az első futásnál pirosnak számít, l. §3.1).')
        return cel_ut

    os.makedirs(os.path.dirname(cel_ut), exist_ok=True)
    sorok = tartalom.split('\n')
    with io.open(cel_ut, 'w', encoding='utf-8', newline='') as f:
        f.write(domináns.join(sorok))
    print('  megírva: %s (%d bájt)' % (kiirt_ut(cel_ut), os.path.getsize(cel_ut)))
    return cel_ut


def hianylista_ir(args, sorok, jeloltek):
    """A K9 melléktermék írása -- LF-es (a .gitattributes szerint minden
    *.tsv LF-es), nem a célfájl-sorvég-megtartó kimenet_ir() útján, mert ez
    egy ÚJ artefaktum, nincs neki 'mai' célfájlja."""
    betoltott, kulon = hianylista_blokkok(sorok, jeloltek)
    tartalom = hianylista_tsv_szoveg(betoltott, kulon)
    cel_ut = os.path.join(args.kimenet, 'naplok', 'F4_naplo_hianylista.tsv')
    print('  hiánylista (K9\'): %d sor = 1. blokk %d (betöltött ID-k tényleges hiányai) '
          '+ 2. blokk %d (%s -- egyetlen ismert F3-hiány következménye)'
          % (len(sorok), len(betoltott), len(kulon), K9_KULON_BLOKK_ID))
    if args.ellenoriz:
        print('  --ellenoriz: nincs írás.')
        return cel_ut
    os.makedirs(os.path.dirname(cel_ut), exist_ok=True)
    with io.open(cel_ut, 'w', encoding='utf-8', newline='') as f:
        f.write(tartalom)
    print('  megírva: %s (%d bájt)' % (kiirt_ut(cel_ut), os.path.getsize(cel_ut)))
    return cel_ut


# ---------------------------------------------------------------------------
# G7 -- élesítés és ellenőrzés az ÉLES fájlokon
# ---------------------------------------------------------------------------
#
# Horgony: az a SOR az éles fájlban, amely UTÁN a blokk első beszúrása
# történik. Ha a marker-pár már ott van, a horgonyra nincs szükség -- akkor a
# törzs cserélődik, és a blokkon kívüli kézi tartalom érintetlen marad.

HORGONY = {
    'naplo#attekintes': '## Tematikus áttekintés',
    'naplo#kuszob': '## ⭐ Emlékeztető küszöb (3+ előfordulás)',
    'naplo#kulcsszo_index': '## Kulcsszó-index',
    'naplo#konyv_index': '## Könyv szerinti index',
    'index': '<!-- A GENERÁLT BLOKK HELYE: index -->',
    'nyitott': '<!-- A GENERÁLT BLOKK HELYE: nyitott -->',
}


def eles_fajl_beolvas(path):
    """(LF-re normalizált szöveg, domináns sorvég) -- a repó core.autocrlf=true,
    és a .gitattributes csak a *.tsv-t köti LF-hez, tehát a .md munkapéldány
    sorvége checkoutonként változhat. A visszaírás a fájl saját sorvégével
    történik (K7)."""
    with io.open(path, encoding='utf-8', newline='') as f:
        nyers = f.read()
    crlf = nyers.count('\r\n')
    lf = nyers.count('\n') - crlf
    return nyers.replace('\r\n', '\n'), ('\r\n' if crlf > lf else '\n'), crlf, lf


def eles_fajl_ir(path, szoveg_lf, sorveg):
    with io.open(path, 'w', encoding='utf-8', newline='') as f:
        f.write(sorveg.join(szoveg_lf.split('\n')))


def blokkok_ellenoriz(path, blokkok):
    """[(cel_kulcs, allapot)] -- allapot: 'zöld' | 'eltér' | 'hiányzik'."""
    szoveg, _, _, _ = eles_fajl_beolvas(path)
    eredmeny = []
    for cel_kulcs, blk in blokkok:
        talalat = marker_par_keres(szoveg, cel_kulcs)
        if not talalat:
            eredmeny.append((cel_kulcs, 'hiányzik'))
            continue
        _, tk, tv, _ = talalat
        eredmeny.append((cel_kulcs,
                          'zöld' if szoveg[tk:tv] == blokk_torzs(blk, cel_kulcs) else 'eltér'))
    return eredmeny


# ---------------------------------------------------------------------------
# F11 M2 -- a kezi forras (`motivumok/[ID].md`, sablon 9) olvasasa
# szintszuressel (SEMA 3.10.1--3.10.4, DT84 (1), (10))
# ---------------------------------------------------------------------------
#
# Harom szint, kumulativ melyseggel: olvasoi < apparatus < belso. A nezet a
# sajat szintjet es az alatta levoket mutatja. A szint soronkent szamolodik:
#
#   - a szakasz ALAPSZINTJE a sablon 9 4. pontjanak tablazatabol jon
#     (FORRAS_SZAKASZOK); a forrasban ehhez jelolo nem kell. A szakasz a `##`
#     cimsor; a `###` alcimsor a szakasz alapszintjet orokli, kiveve a
#     FORRAS_ALSZAKASZOK-ban felsorolt sort (1.P: a P1--P7 levezetes `belso`);
#   - ISMERETLEN `##` szakasz (a listan nem szereplo cimsor, pl. az orokolt
#     archiv szakaszok) szintje `belso` -- zart alapertek, nem nyitott
#     (SEMA 3.10.2, 3.10.4); a forras-jelentes figyelmeztetesben felsorolja;
#   - az elso `##` elotti resz (cim, FORRÁSRÉTEG-fejlec) a sablon F sora: `belso`;
#   - eltérés csak `<!-- SZINT-KEZDET: x -->` ... `<!-- SZINT-VÉGE: x -->`
#     parral, csak melyebb szint fele, `##`-en at nem; parositatlan vagy
#     ellentmondo jelolo HIBA (SEMA 3.10.2), nem csendes kihagyas;
#   - az `ADAT-NÉZET` jelolo szintje a sajat `SZINT:` mezoje (ha melyebb a
#     kornyezetenel), kulonben a kornyezete;
#   - a `【NAPLO: ...】` mindig `belso` (SEMA 3.10.3): karakterszinten vagodik
#     ki (tobb soros is lehet), es a csak belole allo sor eltunik.
#
# A cimsor-felismeres konvencioja (a `##` cimsor eleje: `Kivonat`, `0.`-`7.`,
# `Proveniencia-sorok`; a #64 proza-probajanak, `motivumok/TEREMT-002.md`,
# alakja) a DT-F11d (a) dontese (2026-10-18), a sablon 9 4. pontjaban rogzitve;
# ugyanott a P-lepes-figyelmeztetes: az 1. szakasz P-lepest (P1-P7) emlito,
# nem `belso` szintu `###` alcimere a generator figyelmeztet.
#
# A kiadhato nezet (olvasoi, apparatus) build-kihagyassal keszul (SEMA
# 3.10.4): a `belso` blokk szovege nem kerul a kimenetbe, es a csak-forrasbeli
# jelolok (`SZINT-*`, `INAKTÍV`, `JELÖLT`, `ADAT-HIV`, `ADAT-ÉRTÉK`,
# `FORRÁSRÉTEG`) sem; az `olvasoi` nezet ezen felul a `RÉS-*` jeloloket sem
# viszi (ci-terv E29). A `belso` (szerkesztoi) nezet maga a forras,
# valtozatlanul. A generator a forrasba SOHA nem ir (SEMA 3.10.6).

SZINTEK = ('olvasoi', 'apparatus', 'belso')
SZINT_RANG = {s: i for i, s in enumerate(SZINTEK)}

# (sablon-kulcs, a '## ' utani szoveg elejere illesztett regex, alapszint) --
# sablon 9, 4. pont. A tobb sorbol allo csoportok (1: 1.P/1.T/1.L; 2: 2/2.S/
# 2/b/2.M; 3: 3/3.V/3.U; 5: 5/5.T; 7: 7.K/7.A/7.M/7.N/7.Q) alapszintje a
# csoport kezi prozat hordozo soraie; a `belso` alsoraik vagy ADAT-NÉZET-ek
# (sajat SZINT: mezovel: 7.M, 7.Q), vagy a FORRAS_ALSZAKASZOK-ban allnak (1.P).
FORRAS_SZAKASZOK = (
    ('K', r'Kivonat(\s|$)', 'olvasoi'),
    ('0', r'0\.\s', 'belso'),
    ('1', r'1\.\s', 'apparatus'),
    ('2', r'2\.\s', 'apparatus'),
    ('3', r'3\.\s', 'olvasoi'),
    ('4', r'4\.\s', 'apparatus'),
    ('5', r'5\.\s', 'olvasoi'),
    ('6', r'6\.\s', 'belso'),
    ('7', r'7\.\s', 'apparatus'),
    ('P', r'Proveniencia-sorok(\s|$)', 'belso'),
)
# (csoport-kulcs, alszakasz-kulcs, a '### ' utani szovegre illesztett regex, alapszint)
FORRAS_ALSZAKASZOK = (
    ('1', '1.P', r'.*P1[–-]P7', 'belso'),
)

_SZINT_PAR = re.compile(r'^<!-- SZINT-(KEZDET|VÉGE): (\S+) -->$')
_SZINT_REGI = re.compile(r'^<!-- SZINT: (\S+) -->$')
_P_LEPES = re.compile(r'\bP[1-7]\b')
_ADAT_NEZET = re.compile(r'^<!-- ADAT-NÉZET:.*-->$')
_ADAT_NEZET_SZINT = re.compile(r'\|\s*SZINT:\s*(\S+?)\s*-->$')
_ADAT_ERTEK_INLINE = re.compile(r'<!-- ADAT-ÉRTÉK:.*?-->')
# A forrasban tilos generalt jelolok (SEMA 3.10.6): visszairas-gyanu.
GENERALT_JELOLOK_FORRASBAN = ('GENERÁLT-KEZDET', 'GENERÁLT-VÉGE', 'GENERÁLT:',
                              'ÜRES-BLOKK', 'ÜRES-NYELV')
# A kiadhato nezetbol mindig kimarado, sajat soros, csak-forrasbeli jelolok.
FORRAS_CSAK_JELOLO_SOR = (
    re.compile(r'^<!-- SZINT-(KEZDET|VÉGE):'),
    re.compile(r'^<!-- INAKTÍV:'),
    re.compile(r'^<!-- JELÖLT:'),
    re.compile(r'^<!-- ADAT-HIV:'),
    re.compile(r'^<!-- FORRÁSRÉTEG'),
)
# A sajat soros jelolok nyitoi: soron belul allva ForrasHiba (a sorszuro csak a
# sor eleji jelolot ejti ki; a soron beluli kijutna a kiadhato nezetbe).
SAJAT_SORU_JELOLOK = ('<!-- INAKTÍV:', '<!-- JELÖLT:', '<!-- ADAT-HIV:', '<!-- FORRÁSRÉTEG',
                      '<!-- RÉS-KEZDET:', '<!-- RÉS-VÉGE:', '<!-- ADAT-NÉZET:')
OLVASOI_CSAK_JELOLO_SOR = (
    re.compile(r'^<!-- RÉS-(KEZDET|VÉGE):'),
)


class ForrasHiba(ValueError):
    """A forras szerkezeti hibaja (parositatlan/ellentmondo SZINT-jelolo, a
    #64 ideiglenes alakja, generalt jelolo a forrasban): a generator megall."""


def forras_szakasz_felismer(cim_szoveg):
    """(sablon-kulcs, alapszint) a `## ` utani cimszovegre; ismeretlennel
    (None, 'belso') -- zart alapertek (SEMA 3.10.2)."""
    for kulcs, minta, szint in FORRAS_SZAKASZOK:
        if re.match(minta, cim_szoveg):
            return kulcs, szint
    return None, 'belso'


def forras_alszakasz_felismer(csoport, cim_szoveg):
    """(alszakasz-kulcs, alapszint) vagy (None, None), ha a `###` alcimsor a
    csoport alapszintjet orokli."""
    for csop, kulcs, minta, szint in FORRAS_ALSZAKASZOK:
        if csop == csoport and re.match(minta, cim_szoveg):
            return kulcs, szint
    return None, None


def _melyebb(a, b):
    return a if SZINT_RANG[a] >= SZINT_RANG[b] else b


def forras_elemez(szoveg):
    """A forras soronkenti elemzese.

    Visszaad: (sorok, figyelmeztetesek), ahol sorok = [{'sor': str, 'szam': int,
    'szint': str, 'szakasz': str|None, 'szakasz_cim': str|None}], a szoveg
    LF-re normalizalt sorai. Szerkezeti hibanal ForrasHiba-t dob, az osszes
    talalt hibaval (sorszammal) egyutt."""
    sorok = szoveg.replace('\r\n', '\n').split('\n')
    hibak, figyelmeztetesek = [], []
    eredmeny = []
    szakasz_kulcs, szakasz_cim, alap = 'F', None, 'belso'
    alszakasz_szint = None
    verem = []   # [(szint, nyito_sorszam)]
    for i, sor in enumerate(sorok, start=1):
        for jelolo in GENERALT_JELOLOK_FORRASBAN:
            if jelolo in sor:
                hibak.append('%d. sor: generált jelölő a forrásban (%s) -- visszaírás-gyanú '
                             '(SEMA 3.10.6)' % (i, jelolo))
        if sor.startswith('## '):
            for szint, nyito in verem:
                hibak.append('%d. sor: a %d. sor SZINT-KEZDET: %s jelölőpárja nem zárult a '
                             '`##` címsor előtt (SEMA 3.10.2)' % (i, nyito, szint))
            verem = []
            szakasz_cim = sor[3:].strip()
            szakasz_kulcs, alap = forras_szakasz_felismer(szakasz_cim)
            alszakasz_szint = None
            if szakasz_kulcs is None:
                figyelmeztetesek.append('%d. sor: ismeretlen szakasz, szintje belso (zárt '
                                        'alapérték, SEMA 3.10.2): %s' % (i, sor))
        elif sor.startswith('### '):
            _, alszakasz_szint = forras_alszakasz_felismer(szakasz_kulcs, sor[4:].strip())
        kornyezet = alszakasz_szint or alap
        if verem:
            kornyezet = _melyebb(verem[-1][0], kornyezet)

        m = _SZINT_PAR.match(sor)
        if m:
            fajta, ertek = m.groups()
            if ertek not in SZINT_RANG:
                hibak.append('%d. sor: ismeretlen szint: %r (olvasoi | apparatus | belso)'
                             % (i, ertek))
            elif fajta == 'KEZDET':
                if SZINT_RANG[ertek] < SZINT_RANG[kornyezet]:
                    hibak.append('%d. sor: SZINT-KEZDET: %s sekélyebb a környezeténél (%s); '
                                 'csak mélyebb szint felé lehet váltani (SEMA 3.10.2)'
                                 % (i, ertek, kornyezet))
                verem.append((ertek, i))
                kornyezet = _melyebb(ertek, kornyezet)
            else:
                if not verem:
                    hibak.append('%d. sor: SZINT-VÉGE: %s nyitó pár nélkül' % (i, ertek))
                elif verem[-1][0] != ertek:
                    hibak.append('%d. sor: SZINT-VÉGE: %s, de a %d. sor SZINT-KEZDET: %s '
                                 'jelölője a nyitott (ellentmondó pár)'
                                 % (i, ertek, verem[-1][1], verem[-1][0]))
                    verem.pop()
                else:
                    verem.pop()
        elif _SZINT_REGI.match(sor):
            hibak.append('%d. sor: a #64 ideiglenes egyjelölős `<!-- SZINT: x -->` alakja nem '
                         'használható; jelölőpár kell (SEMA 3.10.2, DT84 (1))' % i)
        elif 'SZINT-KEZDET' in sor or 'SZINT-VÉGE' in sor:
            hibak.append('%d. sor: SZINT-jelölő nem a saját sorában vagy hibás alakban '
                         '(gépi alak: ^<!-- SZINT-(KEZDET|VÉGE): (olvasoi|apparatus|belso) -->$)'
                         % i)
        for nyito in SAJAT_SORU_JELOLOK:
            if nyito in sor and not (sor.startswith(nyito) and sor.endswith('-->')):
                hibak.append('%d. sor: a %s jelölő nem a saját sorában áll; a kiadható nézetből '
                             'így nem hagyható ki (SEMA 3.10.4)' % (i, nyito.strip('<!- ')))

        szint = kornyezet
        if _ADAT_NEZET.match(sor):
            mn = _ADAT_NEZET_SZINT.search(sor)
            if mn:
                if mn.group(1) not in SZINT_RANG:
                    hibak.append('%d. sor: ADAT-NÉZET ismeretlen SZINT: mezővel: %r'
                                 % (i, mn.group(1)))
                else:
                    szint = _melyebb(mn.group(1), kornyezet)
        if (szakasz_kulcs == '1' and sor.startswith('### ') and _P_LEPES.search(sor)
                and szint != 'belso'):
            figyelmeztetesek.append(
                '%d. sor: P-lépést említő alcím az 1. szakaszban, %s szinten: a P-levezetés '
                'így a kiadható nézetbe kerül (nem a „P1–P7” alcím, és nem SZINT-KEZDET: belso '
                'pár áll előtte; sablon 9 4. pont, DT-F11d (a)): %s' % (i, szint, sor))
        eredmeny.append({'sor': sor, 'szam': i, 'szint': szint,
                         'szakasz': szakasz_kulcs, 'szakasz_cim': szakasz_cim})
    for szint, nyito in verem:
        hibak.append('a fájl végén nyitva maradt a %d. sor SZINT-KEZDET: %s jelölőpárja'
                     % (nyito, szint))
    if hibak:
        raise ForrasHiba('\n'.join(hibak))
    return eredmeny, figyelmeztetesek


def naplo_kivag(szoveg):
    """A `【NAPLO ...】` / `【NAPLÓ ...】` blokkok kivagasa karakterszinten (tobb
    soros is lehet; a beagyazott 【】 part szamolja). Visszaad: (szoveg, db)."""
    ki, i, db = [], 0, 0
    while True:
        j = min([k for k in (szoveg.find('【NAPLO', i), szoveg.find('【NAPLÓ', i)) if k >= 0]
                or [-1])
        if j < 0:
            ki.append(szoveg[i:])
            break
        ki.append(szoveg[i:j])
        melyseg, k = 0, j
        while k < len(szoveg):
            if szoveg[k] == '【':
                melyseg += 1
            elif szoveg[k] == '】':
                melyseg -= 1
                if melyseg == 0:
                    break
            k += 1
        if k >= len(szoveg):
            raise ForrasHiba('lezáratlan 【NAPLO blokk (a %d. karaktertől)' % j)
        db += 1
        i = k + 1
    return ''.join(ki), db


def forras_nezet(szoveg, melyseg):
    """A forras `melyseg` szintu nezete (SEMA 3.10.4): (szoveg, statisztika).

    A `belso` nezet a forras maga, valtozatlanul. Az `olvasoi` es az
    `apparatus` nezet build-kihagyassal: a melyebb szintu sor kimarad, a
    csak-forrasbeli jelolo-sor kimarad, a `【NAPLO】` kivagodik, az
    `ADAT-ÉRTÉK` jelolo kimarad (az erteke marad); az ures sorok sorozata
    egyetlen ures sorra rovidul."""
    if melyseg not in SZINT_RANG:
        raise ValueError('ismeretlen mélység: %r' % melyseg)
    sorok, figyelmeztetesek = forras_elemez(szoveg)
    stat = {'sor_be': len(sorok), 'kihagyott_szint': 0, 'kihagyott_jelolo': 0,
            'naplo': 0, 'figyelmeztetesek': figyelmeztetesek}
    if melyseg == 'belso':
        stat['sor_ki'] = len(sorok)
        return szoveg.replace('\r\n', '\n'), stat
    jelolo_mintak = FORRAS_CSAK_JELOLO_SOR + (
        OLVASOI_CSAK_JELOLO_SOR if melyseg == 'olvasoi' else ())
    megtartott = []
    for s in sorok:
        if SZINT_RANG[s['szint']] > SZINT_RANG[melyseg]:
            stat['kihagyott_szint'] += 1
            continue
        if any(m.match(s['sor']) for m in jelolo_mintak):
            stat['kihagyott_jelolo'] += 1
            continue
        megtartott.append(_ADAT_ERTEK_INLINE.sub('', s['sor']))
    szoveg_ki, stat['naplo'] = naplo_kivag('\n'.join(megtartott))
    vegso, ures_elotte = [], True
    for sor in szoveg_ki.split('\n'):
        if not sor.strip():
            if not ures_elotte:
                vegso.append('')
            ures_elotte = True
            continue
        vegso.append(sor)
        ures_elotte = False
    while vegso and vegso[-1] == '':
        vegso.pop()
    stat['sor_ki'] = len(vegso)
    return '\n'.join(vegso) + '\n', stat


def forras_ut(motivum_id, forras_fajl=None):
    return forras_fajl or os.path.join(MOTIVUMOK_DIR, '%s.md' % motivum_id)


def forras_nezetek_ir(args, motivum_id, melysegek):
    """A --cel forras: a nezetek a --kimenet/motivumok_nezet/ ala. Kilepesi kod."""
    ut = forras_ut(motivum_id, args.forras_fajl)
    if not os.path.exists(ut):
        print('  HIBA: a forrás nem létezik: %s' % ut, file=sys.stderr)
        return 1
    szoveg = io.open(ut, encoding='utf-8', newline='').read()
    rel_forras = 'motivumok/%s.md' % motivum_id
    for melyseg in melysegek:
        try:
            nezet, stat = forras_nezet(szoveg, melyseg)
        except ForrasHiba as e:
            print('  HIBA (%s): a forrás szerkezeti hibája, nézet nem készül:\n    %s'
                  % (rel_forras, str(e).replace('\n', '\n    ')), file=sys.stderr)
            return 1
        fejl = fejlec_stampel('forras --id %s --melyseg %s' % (motivum_id, melyseg),
                              [rel_forras])
        print('  %s nézet: %d sor be, %d ki; szint miatt kihagyva %d, jelölő-sor %d, '
              '【NAPLO】 %d' % (melyseg, stat['sor_be'], stat['sor_ki'],
                               stat['kihagyott_szint'], stat['kihagyott_jelolo'],
                               stat['naplo']))
        for f in stat['figyelmeztetesek']:
            print('    figyelmeztetés: %s' % f)
        kimenet_ir(args, os.path.join('motivumok_nezet', '%s_%s.md' % (motivum_id, melyseg)),
                   fejl + '\n\n' + nezet, ut)
    return 0


# ---------------------------------------------------------------------------
# F11 M2 -- kinyeres a kezi forrasbol: (b) -> (a), SEMA 3.10.5, DT84 (2), (3)
# ---------------------------------------------------------------------------
#
# A kinyeres CSAK jelolt-sort ir, a `jeloltek.tsv`-be, `manual`
# provenienciaval, `dontes=nyitva` ertekkel (a jelolo nem donthet); a
# jelolt-sorrol ember dont (SEMA 3/2). Mas tablaba a kinyeres nem ir, a
# forrasba sem (SEMA 3.10.6). A proveniencia-labjegyzetbol NINCS kinyeres:
# az audit-sort a lekerdezest futtato fo szal rogziti (DT84 (2), SEMA 2.9) --
# ezert ez a kod a labjegyzetet nem is olvassa.
#
# Jelolonkent:
#   - `<!-- JELÖLT: [igehely] | gerinc: [gerinc_elem] | [indoklas] -->`
#     (sajat sorban): egy jelolt-sor; kulcs id + igehely; ha a kulcs mar
#     letezik, NEM ir, a jelentes jelzi a meglevo dontest; az `indoklas`
#     a jelolo indoklasa, a `dontes_ref` `gerinc: [gerinc_elem]`, a `forras_kereses`
#     szakasz-mutatoja a `##` cimsor szovege (DT-F11d (d));
#   - `ADAT-HIV: [tabla] | mezo=ertek; ...` (DT-F11d (b)): ellenorzo, semmit
#     nem ir; a tabla SEMA-kulcsanak (SEMA_KULCSOK) minden mezoje kell, mas
#     nem; pontosan egy sornak kell egyeznie (karakterre);
#   - `[ertek]<!-- ADAT-ÉRTÉK: [tabla] | count(szuro) -->` vagy
#     `count_distinct(mezo; szuro)` (DT-F11d (c)): zart kifejezes-keszlet,
#     kodfuttatas nincs; a szuro az ADAT-HIV `mezo=ertek; ...` alakja (legalabb
#     egy feltetel, a mezonek a tablaban leteznie kell); a count_distinct az
#     ures erteket nem szamolja; az ertek egesz szam, karakterre egyezik.
#   Barmely elteres HIBA: a futas megall, tablat nem ir (SEMA 3.10.5).
#
# A kinyeresi jelentes generalt, (c) retegbeli kimenet (--kimenet/kinyeres/
# [ID]_kinyeresi_jelentes.md). Tablat csak --ir mellett ir, es csak akkor,
# ha a futasban nincs hiba; iras elott es utan a meglevo sorokat bajtra
# osszeveti (minta: eszkozok/igazolas_migracio.py), elteresnel visszaall.

_JELOLT_SOR = re.compile(r'^<!-- JELÖLT: (.*) -->$')
_ADAT_HIV_SOR = re.compile(r'^<!-- ADAT-HIV: (.*) -->$')
_ADAT_ERTEK = re.compile(r'<!-- ADAT-ÉRTÉK: (.*?) -->')
# Az ADAT-ÉRTÉK erteke: a jelolo elotti, nemnegativ egesz szam. Elotte nem
# allhat szamjegy, betu, `_`, `.`, `,` vagy `-` (kulonben pl. `2.5`, `-3`,
# `P3` vegerol a szamjegysor "rendben" lenne): sablon 9 6. pont.
_ERTEK_ELOTTE = re.compile(r'(?<![\w.,\-])(\d+)$')
_ERTEK_VEGE_SZAM = re.compile(r'\d+$')
# Zart keszlet; az argumentumban zarojel nem allhat (a `count(...)+count(...)`
# igy ismeretlen kifejezes, nem csonkolt szuro).
_KIFEJEZES = re.compile(r'^(count|count_distinct)\(([^()]*)\)$')

# A tablak SEMA-kulcsa: az adat/SEMA.md 2. szakaszanak "Kulcs:" soraibol
# levezetve (sema_kulcsok()), nem kezzel tartott listabol. A `### 2.x` cimsor
# elso backtickes `*.tsv` neve a tabla; a cimsor alatti elso `Kulcs:` sor a
# `mezo` + `mezo` lista. Kulcs nelkuli tabla (pl. auditok.tsv: "Kulcs
# **nincs**", SEMA 2.9) nem kap kulcsot: ADAT-HIV nem mutathat ra.
# KULCS_KIEGESZITES: a SEMA tablaja, amelynek kulcsa nem `Kulcs:` sorban,
# hanem a 3/1 szabalyban all (motivumok.id).
SEMA_MD = os.path.join(ADAT, 'SEMA.md')
KULCS_KIEGESZITES = {'motivumok.tsv': ('id',)}
_SEMA_TABLA_CIM = re.compile(r'^### 2\.\d+ `([a-z_]+\.tsv)`')
_SEMA_KULCS_SOR = re.compile(r'^Kulcs: ((?:`[a-z_]+` \+ )*`[a-z_]+`)')
_SEMA_KULCSOK_CACHE = {}


def sema_kulcsok(sema_ut=None):
    """{tabla.tsv: (kulcsmezok)} az adat/SEMA.md 2. szakaszabol (+ KULCS_KIEGESZITES)."""
    ut = sema_ut or SEMA_MD
    if ut in _SEMA_KULCSOK_CACHE:
        return _SEMA_KULCSOK_CACHE[ut]
    eredmeny = dict(KULCS_KIEGESZITES)
    tabla = None
    with io.open(ut, encoding='utf-8') as f:
        for sor in f.read().replace('\r\n', '\n').split('\n'):
            if sor.startswith('#'):
                m = _SEMA_TABLA_CIM.match(sor)
                tabla = m.group(1) if m else None
                continue
            m = _SEMA_KULCS_SOR.match(sor)
            if m and tabla and tabla not in eredmeny:
                eredmeny[tabla] = tuple(re.findall(r'`([a-z_]+)`', m.group(1)))
                tabla = None
    _SEMA_KULCSOK_CACHE[ut] = eredmeny
    return eredmeny


_IGEHELY = re.compile(r'^(\d?[^\d\s]+) (\d+):(\d+)(?:-(\d+)(?::(\d+))?)?$')


def datum_iso_bol(ts):
    """'2026-10-18' -> '2026.10.18' (SEMA 1.3 DATUM)."""
    m = re.match(r'^(\d{4})-(\d{2})-(\d{2})', ts)
    if not m:
        raise ValueError('a dátum nem ÉÉÉÉ-HH-NN alakú: %r' % ts)
    return '%s.%s.%s' % m.groups()


def igehely_ellenoriz(igehely, konyv_sorrend):
    """None, ha az igehely kanonikus alakú (SEMA 1.1) es a konyv a normalizalo
    tablaban van; kulonben a hiba szovege."""
    m = _IGEHELY.match(igehely)
    if not m:
        return 'az igehely nem kanonikus alakú (SEMA 1.1, pl. `1Móz 3:16`): %r' % igehely
    if m.group(1) not in konyv_sorrend:
        return 'a könyv nincs a normalizáló táblában (K13): %r' % m.group(1)
    return None


def _adat_tabla_nev(tabla):
    t = tabla.strip()
    if t.startswith('adat/'):
        t = t[len('adat/'):]
    if not t or '/' in t or '\\' in t or '..' in t or not t.endswith('.tsv'):
        return None
    return t


def mezo_ertek_parok(szoveg):
    """'mezo=ertek; mezo=ertek' -> [(mezo, ertek)]; hibas alaknal ValueError."""
    parok = []
    for tag in szoveg.split(';'):
        tag = tag.strip()
        if not tag:
            raise ValueError('üres tag a mező=érték listában')
        if '=' not in tag:
            raise ValueError('a %r tag nem mező=érték alakú' % tag)
        mezo, ertek = tag.split('=', 1)
        mezo, ertek = mezo.strip(), ertek.strip()
        if not re.match(r'^[a-z_]+$', mezo):
            raise ValueError('érvénytelen mezőnév: %r' % mezo)
        if any(m == mezo for m, _ in parok):
            raise ValueError('a %r mező kétszer szerepel' % mezo)
        parok.append((mezo, ertek))
    return parok


def _szur(fejlec, sorok, parok):
    ismeretlen = [m for m, _ in parok if m not in fejlec]
    if ismeretlen:
        raise ValueError('a táblában nincs ilyen mező: %s' % ', '.join(ismeretlen))
    return [r for r in sorok if all(r.get(m) == e for m, e in parok)]


def adat_hiv_ellenoriz(tabla_nev, kulcs_szoveg, betolt):
    """None, ha pontosan egy sor egyezik a teljes SEMA-kulccsal; kulonben a
    hiba szovege. `betolt(tabla_nev)` -> (fejlec, sorok)."""
    kulcs = sema_kulcsok().get(tabla_nev)
    if kulcs is None:
        return 'a táblának nincs SEMA-kulcsa (adat/SEMA.md 2. szakasz, Kulcs: sor): %r' % tabla_nev
    try:
        parok = mezo_ertek_parok(kulcs_szoveg)
    except ValueError as e:
        return 'rossz kulcs-alak: %s' % e
    fejlec, sorok = betolt(tabla_nev)
    elirt = [m for m, _ in parok if m not in fejlec]
    if elirt:
        return 'a táblában nincs ilyen mező (elírt mezőnév?): %s' % ', '.join(elirt)
    megadott = [m for m, _ in parok]
    hianyzik = [m for m in kulcs if m not in megadott]
    folos = [m for m in megadott if m not in kulcs]
    if hianyzik or folos:
        return ('nem a teljes SEMA-kulcs (%s): %s%s' % (
            ' + '.join(kulcs),
            ('hiányzik: %s' % ', '.join(hianyzik)) if hianyzik else '',
            ('%skulcson kívüli: %s' % ('; ' if hianyzik else '', ', '.join(folos))) if folos else ''))
    n = len(_szur(fejlec, sorok, parok))
    if n != 1:
        return '%d egyező sor (pontosan egy kell)' % n
    return None


def adat_ertek_szamol(tabla_nev, kifejezes, betolt):
    """(ertek, None) vagy (None, hiba). Zart keszlet: count(szuro),
    count_distinct(mezo; szuro); kodfuttatas nincs."""
    m = _KIFEJEZES.match(kifejezes.strip())
    if not m:
        return None, ('ismeretlen kifejezés (zárt készlet: count(szűrő), '
                      'count_distinct(mező; szűrő)): %r' % kifejezes)
    fuggveny, arg = m.groups()
    fejlec, sorok = betolt(tabla_nev)
    try:
        if fuggveny == 'count':
            parok = mezo_ertek_parok(arg)
            return len(_szur(fejlec, sorok, parok)), None
        if ';' not in arg:
            return None, 'a count_distinct alakja: count_distinct(mező; szűrő)'
        mezo, szuro = arg.split(';', 1)
        mezo = mezo.strip()
        if mezo not in fejlec:
            return None, 'rossz szűrő: a táblában nincs ilyen mező: %s' % mezo
        talalt = _szur(fejlec, sorok, mezo_ertek_parok(szuro))
        return len({r[mezo] for r in talalt if r.get(mezo, '').strip()}), None
    except ValueError as e:
        return None, 'rossz szűrő: %s' % e


def kinyeres_elemez(szoveg, motivum_id, meglevo_jeloltek, konyv_sorrend, datum,
                    adat_konyvtar=None):
    """A forras kinyero es ellenorzo jeloloinek feldolgozasa; nem ir semmit.

    Visszaad: dict -- uj_sorok (a jeloltek.tsv mezoneveivel), utkozesek,
    ismetlesek, ellenorzo (ADAT-HIV/ADAT-ÉRTÉK sorok allapottal), hibak,
    figyelmeztetesek."""
    eredmeny = {'uj_sorok': [], 'utkozesek': [], 'ismetlesek': [], 'ellenorzo': [],
                'hibak': [], 'figyelmeztetesek': []}
    try:
        sorok, figy = forras_elemez(szoveg)
    except ForrasHiba as e:
        eredmeny['hibak'].extend('a forrás szerkezeti hibája: %s' % h for h in str(e).split('\n'))
        return eredmeny
    eredmeny['figyelmeztetesek'].extend(figy)
    meglevo = {(j['id'], j['igehely']): j for j in meglevo_jeloltek}
    latott = {}
    adat_dir = adat_konyvtar or ADAT
    tabla_cache = {}

    def betolt(nev):
        if nev not in tabla_cache:
            tabla_cache[nev] = tsv_beolvas(os.path.join(adat_dir, nev))
        return tabla_cache[nev]
    for s in sorok:
        sor, i = s['sor'], s['szam']
        szakasz = s['szakasz_cim'] or 'F'
        m = _JELOLT_SOR.match(sor)
        if m:
            reszek = [r.strip() for r in m.group(1).split(' | ')]
            if len(reszek) < 3 or not reszek[1].startswith('gerinc:'):
                eredmeny['hibak'].append('%d. sor: hibás JELÖLT-jelölő (alak: <!-- JELÖLT: '
                                         '[igehely] | gerinc: [gerinc_elem] | [indoklás] -->): %s'
                                         % (i, sor))
                continue
            igehely = reszek[0]
            gerinc = reszek[1][len('gerinc:'):].strip()
            indoklas = ' | '.join(reszek[2:]).strip()
            hiba = igehely_ellenoriz(igehely, konyv_sorrend)
            if hiba:
                eredmeny['hibak'].append('%d. sor: %s' % (i, hiba))
                continue
            if not gerinc:
                eredmeny['hibak'].append('%d. sor: a JELÖLT gerinc-eleme üres (CLAUDE.md: '
                                         'minden sornak meg kell neveznie a gerinc-elemét)' % i)
                continue
            if not indoklas:
                eredmeny['hibak'].append('%d. sor: a JELÖLT indoklása üres (SEMA 2.4: '
                                         'az indoklas kötelező)' % i)
                continue
            if '\t' in indoklas or '\t' in gerinc or '\t' in szakasz:
                eredmeny['hibak'].append('%d. sor: tabulátor a jelölőben (TSV-mezőbe nem írható)' % i)
                continue
            kulcs = (motivum_id, igehely)
            if kulcs in latott:
                eredmeny['ismetlesek'].append({'sor': i, 'igehely': igehely, 'elso_sor': latott[kulcs]})
                continue
            latott[kulcs] = i
            if kulcs in meglevo:
                eredmeny['utkozesek'].append({'sor': i, 'igehely': igehely, 'gerinc': gerinc,
                                              'dontes': meglevo[kulcs].get('dontes', '')})
                continue
            eredmeny['uj_sorok'].append({
                'id': motivum_id,
                'igehely': igehely,
                'forras_kereses': 'scope=manual | forras=motivumok/%s.md#%s | ts=%s'
                                  % (motivum_id, szakasz, datum),
                'dontes': 'nyitva',
                # DT202 (d): a gerinc az elolepteteshez kell; F123.INDOKLAS
                # ota a gepi nyom mezojeben (`dontes_ref`, SEMA 2.4), az
                # `indoklas` olvasoi szoveg marad (ellenoriz.py 29. szabaly).
                'indoklas': indoklas,
                'dontes_ref': 'gerinc: %s' % gerinc,
                'karoli_szo': '',
                'azonositas_modja': '',
                'megbizhatosag': '',
                'datum': datum,
                'jelolt_tipus': 'elofordulas',  # DT-F127b; a cel_* mezők üresek
                '_sor': i,
                '_gerinc': gerinc,
            })
            continue
        if 'JELÖLT:' in sor:
            eredmeny['hibak'].append('%d. sor: JELÖLT-jelölő nem a saját sorában: %s' % (i, sor))
            continue
        ellenorzendo = []
        mh = _ADAT_HIV_SOR.match(sor)
        if mh:
            ellenorzendo.append(('ADAT-HIV', mh.group(1), None))
        elif 'ADAT-HIV:' in sor:
            eredmeny['hibak'].append('%d. sor: ADAT-HIV-jelölő nem a saját sorában: %s' % (i, sor))
        for me in _ADAT_ERTEK.finditer(sor):
            elotte = sor[:me.start()]
            mv = _ERTEK_ELOTTE.search(elotte)
            if mv:
                proza = mv.group(1)
            elif _ERTEK_VEGE_SZAM.search(elotte):
                proza = False   # szamjegyre vegzodik, de nem nemnegativ egesz (2.5, -3, P3)
            else:
                proza = None
            ellenorzendo.append(('ADAT-ÉRTÉK', me.group(1), proza))
        for fajta, torzs, proza_ertek in ellenorzendo:
            reszek = [r.strip() for r in torzs.split(' | ', 1)]
            tabla = reszek[0]
            masodik = reszek[1] if len(reszek) > 1 else ''
            nev = _adat_tabla_nev(tabla)
            hiba = None
            if nev is None or not os.path.exists(os.path.join(adat_dir, nev)):
                hiba = 'a tábla nem létezik az adat/ alatt: %r' % tabla
            elif not masodik:
                hiba = 'hiányzik a %s (alak: [tábla] | …)' % (
                    'kulcs' if fajta == 'ADAT-HIV' else 'kifejezés')
            elif fajta == 'ADAT-HIV':
                hiba = adat_hiv_ellenoriz(nev, masodik, betolt)
            else:
                ertek, hiba = adat_ertek_szamol(nev, masodik, betolt)
                if hiba is None:
                    if proza_ertek is False:
                        hiba = ('a jelölő előtti érték nem nemnegatív egész szám (előtte '
                                'számjegy, betű, `.`, `,` vagy `-` áll; sablon 9 6. pont); '
                                'számolt: %d' % ertek)
                    elif proza_ertek is None:
                        hiba = ('a jelölő előtt nincs egész szám (az érték közvetlenül a '
                                'jelölő előtt áll, szóköz nélkül); számolt: %d' % ertek)
                    elif proza_ertek != str(ertek):
                        hiba = 'eltérő érték: a prózában %s, a táblából számolt %d' % (
                            proza_ertek, ertek)
            allapot = 'rendben' if hiba is None else 'HIBA: %s' % hiba
            eredmeny['ellenorzo'].append({'sor': i, 'fajta': fajta, 'tabla': tabla,
                                          'masodik': masodik, 'allapot': allapot})
            if hiba is not None:
                eredmeny['hibak'].append('%d. sor: %s %s' % (i, fajta, hiba))
    return eredmeny


def jeloltek_hozzafuz(ut, uj_sorok):
    """Az uj jelolt-sorok hozzafuzese a jeloltek-tablahoz, split('\\t')/
    '\\t'.join(); iras elott es utan a meglevo bajtok osszevetese. Visszaad:
    (kod, uzenet)."""
    with io.open(ut, 'rb') as f:
        eredeti = f.read()
    if eredeti and not eredeti.endswith(b'\n'):
        return 1, 'a tábla utolsó sora nem sorvéggel zárul -- nem írok bele: %s' % ut
    sorveg = b'\r\n' if b'\r\n' in eredeti else b'\n'
    fejlec, regi_sorok = tsv_beolvas(ut)
    kotelezo = ('id', 'igehely', 'forras_kereses', 'dontes', 'indoklas', 'datum')
    hianyzik = [k for k in kotelezo if k not in fejlec]
    if hianyzik:
        return 1, 'a tábla fejlécéből hiányzik: %s' % ', '.join(hianyzik)
    uj_bajtok = b''.join(
        '\t'.join(s.get(o, '') for o in fejlec).encode('utf-8') + sorveg for s in uj_sorok)
    with io.open(ut, 'wb') as f:
        f.write(eredeti + uj_bajtok)
    with io.open(ut, 'rb') as f:
        utana = f.read()
    _, utana_sorok = tsv_beolvas(ut)
    if (not utana.startswith(eredeti) or len(utana_sorok) != len(regi_sorok) + len(uj_sorok)
            or utana_sorok[:len(regi_sorok)] != regi_sorok):
        with io.open(ut, 'wb') as f:
            f.write(eredeti)
        return 1, 'az írás utáni összevetés eltért -- a tábla visszaállítva: %s' % ut
    return 0, '%d jelölt-sor hozzáfűzve (a meglévő %d sor bájtra változatlan): %s' % (
        len(uj_sorok), len(regi_sorok), ut)


def _md_cella(ertek):
    return (ertek or '—').replace('|', '\\|').replace('\n', ' ')


def kinyeresi_jelentes(motivum_id, eredmeny, irt):
    """A kinyeresi jelentes markdown-szovege (generalt, (c) reteg)."""
    sor = []
    sor.append(fejlec_stampel('kinyeres --id %s' % motivum_id,
                              ['motivumok/%s.md' % motivum_id, 'adat/jeloltek.tsv']))
    sor.append('')
    sor.append('# Kinyerési jelentés — `%s`' % motivum_id)
    sor.append('')
    sor.append('*A forrás (`motivumok/%s.md`) kinyerő és ellenőrző jelölőinek feldolgozása '
               '(SEMA 3.10.5). A kinyerés csak jelölt-sort ír a `jeloltek.tsv`-be, '
               '`dontes=nyitva` értékkel; a sorról ember dönt (SEMA 3/2). A '
               'proveniencia-lábjegyzetből nincs kinyerés (DT84 (2)).*' % motivum_id)
    sor.append('')
    sor.append('| | db |')
    sor.append('|---|---|')
    sor.append('| új jelölt-sor | %d |' % len(eredmeny['uj_sorok']))
    sor.append('| ütközés (a kulcs már létezik, nem írva) | %d |' % len(eredmeny['utkozesek']))
    sor.append('| ismétlődő JELÖLT a forrásban | %d |' % len(eredmeny['ismetlesek']))
    sor.append('| ADAT-HIV / ADAT-ÉRTÉK jelölő | %d |' % len(eredmeny['ellenorzo']))
    sor.append('| hiba | %d |' % len(eredmeny['hibak']))
    sor.append('')
    if eredmeny['hibak']:
        allapot = 'a futás megállt (hiba), tábla nem íródott'
    elif irt:
        allapot = 'az új jelölt-sorok a táblába íródtak (`--ir`)'
    else:
        allapot = 'javaslat: a tábla nem íródott (`--ir` nélkül)'
    sor.append('**Állapot:** %s.' % allapot)
    sor.append('')
    sor.append('## Új jelölt-sorok')
    sor.append('')
    if eredmeny['uj_sorok']:
        sor.append('| forrás-sor | igehely | gerinc (a jelölőből) | forras_kereses | indoklas |')
        sor.append('|---|---|---|---|---|')
        for s in eredmeny['uj_sorok']:
            sor.append('| %d | %s | %s | `%s` | %s |' % (
                s['_sor'], s['igehely'], _md_cella(s['_gerinc']), s['forras_kereses'],
                _md_cella(s['indoklas'])))
        sor.append('')
        sor.append('*A gerinc-elem a `jeloltek.tsv` `dontes_ref` mezőjében áll, `gerinc: X` alakban '
                   '(SEMA 2.4; DT202 (d), F123.INDOKLAS); az `indoklas` olvasói szöveg.*')
    else:
        sor.append('*(nincs)*')
    sor.append('')
    sor.append('## Ütközések és ismétlések')
    sor.append('')
    if eredmeny['utkozesek'] or eredmeny['ismetlesek']:
        for u in eredmeny['utkozesek']:
            sor.append('- %d. sor: `%s` már a táblában (`dontes=%s`): a jelölt már minősítve van, '
                       'nem írva.' % (u['sor'], u['igehely'], u['dontes']))
        for u in eredmeny['ismetlesek']:
            sor.append('- %d. sor: `%s` ismétlődik (első: %d. sor), egyszer számítva.'
                       % (u['sor'], u['igehely'], u['elso_sor']))
    else:
        sor.append('*(nincs)*')
    sor.append('')
    sor.append('## ADAT-HIV és ADAT-ÉRTÉK')
    sor.append('')
    if eredmeny['ellenorzo']:
        sor.append('| forrás-sor | jelölő | tábla | kulcs / kifejezés | állapot |')
        sor.append('|---|---|---|---|---|')
        for e in eredmeny['ellenorzo']:
            sor.append('| %d | %s | %s | %s | %s |' % (
                e['sor'], e['fajta'], _md_cella(e['tabla']), _md_cella(e['masodik']),
                _md_cella(e['allapot'])))
    else:
        sor.append('*(nincs)*')
    sor.append('')
    sor.append('## Hibák')
    sor.append('')
    sor.extend(['- %s' % h for h in eredmeny['hibak']] or ['*(nincs)*'])
    sor.append('')
    sor.append('## Figyelmeztetések')
    sor.append('')
    sor.extend(['- %s' % f for f in eredmeny['figyelmeztetesek']] or ['*(nincs)*'])
    return '\n'.join(sor) + '\n'


def kinyeres_futtat(args, motivum_id, motivumok, konyv_sorrend):
    """A --cel kinyeres. Kilepesi kod: 0 rendben, 1 hiba (nincs tablairas)."""
    ut = forras_ut(motivum_id, args.forras_fajl)
    if motivum_id not in {m['id'] for m in motivumok}:
        print('  HIBA: a(z) %s nincs az adat/motivumok.tsv-ben (SEMA 3/1)' % motivum_id,
              file=sys.stderr)
        return 1
    if not os.path.exists(ut):
        print('  HIBA: a forrás nem létezik: %s' % ut, file=sys.stderr)
        return 1
    jeloltek_ut = args.jeloltek_fajl or JELOLTEK_TSV
    szoveg = io.open(ut, encoding='utf-8', newline='').read()
    jeloltek = elofordulas_jeloltek(tsv_beolvas(jeloltek_ut)[1])
    eredmeny = kinyeres_elemez(szoveg, motivum_id, jeloltek, konyv_sorrend, datum_iso_bol(TS))
    kod = 1 if eredmeny['hibak'] else 0
    irt = False
    if args.ir and not kod and eredmeny['uj_sorok'] and not args.ellenoriz:
        kod, uzenet = jeloltek_hozzafuz(jeloltek_ut, eredmeny['uj_sorok'])
        print('  %s' % uzenet, file=sys.stderr if kod else sys.stdout)
        irt = not kod
    elif args.ir and kod:
        print('  --ir: a futásban hiba van, a tábla NEM íródik.', file=sys.stderr)
    print('  kinyerés: %d új jelölt-sor, %d ütközés, %d ismétlés, %d ellenőrző jelölő, %d hiba'
          % (len(eredmeny['uj_sorok']), len(eredmeny['utkozesek']), len(eredmeny['ismetlesek']),
             len(eredmeny['ellenorzo']), len(eredmeny['hibak'])))
    for h in eredmeny['hibak']:
        print('    HIBA: %s' % h, file=sys.stderr)
    kimenet_ir(args, os.path.join('kinyeres', '%s_kinyeresi_jelentes.md' % motivum_id),
               kinyeresi_jelentes(motivum_id, eredmeny, irt), ut)
    return kod


def build_parser():
    p = argparse.ArgumentParser(
        prog='general.py',
        description='A motivumlexikon generatorai -- F4_GENERATOR_BRIEF.md.',
    )
    p.add_argument('--cel', required=True,
                    choices=['naplo', 'index', 'naplok', 'study', 'nyitott', 'lexikon', 'lexikon_regi', 'lexikon2',
                             'torzscikk', 'forras', 'kinyeres', 'mind'])
    p.add_argument('--mod', choices=['munka', 'kiadas'], default='munka',
                    help='F218a/F241, --cel lexikon (új generátor) és lexikon2: munka (alapértelmezés) vagy kiadas; '
                         'kiadas módban elavult fordítás vagy nem friss jóváhagyás BUKÁS')
    p.add_argument('--id', help='egyetlen motívum-ID-re szűkítés (opcionális)')
    p.add_argument('--kimenet', default=os.path.join(ROOT, 'generalt_proba'),
                    help='alapértelmezés: generalt_proba/')
    p.add_argument('--ir', action='store_true',
                    help='ÉLESÍTÉS (G7): a marker-blokkokat az ÉLES fájlba írja. '
                         'Nélküle a szkript soha nem ír éles fájlba, csak a '
                         '--kimenet könyvtár alá. Csak a naplo és az index cél '
                         'élesíthető; a study-fájlok nem (brief G7).')
    p.add_argument('--helyi-lexicon', action='store_true',
                    help='DT-F09h: a gitignore-olt konszolidált TBESH-tábla (.lexicon-bővítés) használata. '
                         'CSAK helyi, nem verziózott kimenetbe (a --kimenet kötelező, nem lehet a '
                         'generalt_proba/ vagy a lexikon/ alatt, és --ir sem használható).')
    p.add_argument('--melyseg', choices=list(SZINTEK) + ['mind'], default='mind',
                    help='F11 M2, --cel forras: a nézet mélysége (olvasoi | apparatus | belso); '
                         'alapértelmezés: mind a három')
    p.add_argument('--forras-fajl',
                    help='F11 M2, --cel forras / kinyeres: a motivumok/[ID].md helyett ezt a '
                         'fájlt olvassa (próbához, repón kívüli ideiglenes fájllal)')
    p.add_argument('--jeloltek-fajl',
                    help='F11 M2, --cel kinyeres: az adat/jeloltek.tsv helyett ebbe a táblába '
                         'ír --ir mellett (próbához, repón kívüli másolattal)')
    p.add_argument('--ellenoriz', action='store_true',
                    help='nem ír; a generált blokkot az ÉLES fájlban álló marker-blokk '
                         'törzsével veti össze, eltérésnél/hiánynál 1-gyel lép ki')
    return p


ELESITHETO = {'naplo', 'index', 'nyitott', 'lexikon', 'lexikon_regi', 'torzscikk'}

CEL_FAJL = {'naplo': NAPLO_MD, 'index': INDEX_MD, 'nyitott': NYITOTT_MD}

# F241.2 (218c) — átállás motívumonként. A `--cel lexikon` az új generátor; a commitolt lap azonban a régi generátor
# kimenete, amíg a motívum nem áll át, és a lap (kiadott lapnál új kiadás nélkül nem változhat, E28) addig a régi
# generátorral készül (visszaút, `--cel lexikon_regi`). A motívum a saját új generátoros kiadásának commitjában kerül
# erre a listára (ISTENTISZT-001: F241.7, HAMART-001: F241.10); lap nélküli (új) motívum mindig az új generátorral
# készül. A lista és a visszaút az archiválással (F241.13) szűnik. A HAMART-001 és az ISTENTISZT-001 a saját kiadásának
# ágán (F241-KI21, 2026-12-29) állt át.
ATALLT_MOTIVUMOK = ('HAMART-001', 'ISTENTISZT-001')


def lexikon_generator(azonosito, gyoker=ROOT):
    """A `--cel lexikon` generátora a motívumra: 'uj' (átállt, vagy nincs commitolt lapja) vagy 'regi' (visszaút)."""
    if azonosito in ATALLT_MOTIVUMOK:
        return 'uj'
    lap = os.path.join(gyoker, 'lexikon', '%s_TUDOMANYOS.md' % azonosito)
    return 'regi' if os.path.exists(lap) else 'uj'


MEG_NEM_KESZ = {}


def blokk_lista_eles(cel, motivumok, elofordulasok, konyv_sorrend, hianyzo_konyvek):
    """A cél élesíthető blokkjai, MINDIG az éles fájl aktuális szövegéből
    számolva (a naplo#attekintes hatóköre a napló saját kézi listáját méri)."""
    if cel == 'naplo':
        naplo_szoveg = szoveg_beolvas(NAPLO_MD)
        return general_naplo_blokkok(motivumok, elofordulasok, naplo_szoveg,
                                      konyv_sorrend, hianyzo_konyvek), None
    if cel == 'nyitott':
        jeloltek = elofordulas_jeloltek(tsv_beolvas(JELOLTEK_TSV)[1])
        _, blokkok = general_nyitott(motivumok, elofordulasok, jeloltek,
                                      konyv_sorrend, hianyzo_konyvek)
        return blokkok, None
    naplo_szoveg = szoveg_beolvas(NAPLO_MD)
    _, blokkok, hianyzo = general_index(motivumok, elofordulasok, naplo_szoveg,
                                         konyv_sorrend, hianyzo_konyvek)
    return blokkok, hianyzo


def elesites(cel, path, motivumok, elofordulasok, konyv_sorrend, hianyzo_konyvek,
             max_iteracio=6):
    """A marker-blokkok beírása/frissítése az ÉLES fájlba, FIXPONTIG.

    Miért iteráció: a naplo#attekintes hatókör-sora a napló saját, blokkon
    KÍVÜLI kézi listáját számolja, tehát az első beírás után a szám
    megváltozik. A marker_blokkok_nelkul() kiveszi a generált blokkokat a
    számlálásból, ezért a második kör után a szám már nem mozdul -- a ciklus
    ezt MÉRI (addig fut, amíg egyetlen blokk sem változik), nem feltételezi."""
    for kor in range(1, max_iteracio + 1):
        blokkok, _ = blokk_lista_eles(cel, motivumok, elofordulasok,
                                       konyv_sorrend, hianyzo_konyvek)
        szoveg, sorveg, crlf, lf = eles_fajl_beolvas(path)
        if kor == 1:
            print('  sorvég élesítés előtt (%s): CRLF=%d, LF=%d -> domináns=%r'
                  % (os.path.relpath(path, ROOT), crlf, lf, sorveg))
        valtozott = []
        for cel_kulcs, blk in blokkok:
            szoveg, mit = blokk_beilleszt(szoveg, cel_kulcs, blk, HORGONY.get(cel_kulcs))
            if mit != 'változatlan':
                valtozott.append((cel_kulcs, mit))
        if valtozott:
            eles_fajl_ir(path, szoveg, sorveg)
        print('  %d. kör: %s' % (kor, ', '.join('%s=%s' % t for t in valtozott)
                                  if valtozott else 'nincs változás (fixpont)'))
        if not valtozott:
            return kor
    raise SystemExit('MEGALLAS: az élesítés %d kör alatt sem ért fixpontot (%s).'
                     % (max_iteracio, cel))


def helyi_kimenet_engedett(kimenet, gyoker=None):
    """DT-F09h: a `--helyi-lexicon` kimenete csak a repón kívül lehet. Az útvonalat `realpath` + `normcase` után
    vetjük össze a repó gyökerével (Windows alatt a kis-/nagybetű és a szimbolikus út nem kerülheti meg)."""
    rp = os.path.normcase(os.path.realpath(kimenet))
    rr = os.path.normcase(os.path.realpath(gyoker or ROOT))
    return rp != rr and not rp.startswith(rr.rstrip(os.sep) + os.sep)


def main():
    args = build_parser().parse_args()
    if args.helyi_lexicon:
        if args.ir or not helyi_kimenet_engedett(args.kimenet):
            raise SystemExit('--helyi-lexicon: csak a repón KÍVÜLI --kimenet könyvtárba, --ir nélkül (a repó alatti utak, a gyökér is, tiltottak)')
        import lexikon_general as _lg
        _lg.TBESH_HELYI_LEXICON = True

    if args.ir and args.cel not in ELESITHETO and args.cel not in ('mind', 'kinyeres'):
        print('FIGYELEM: a(z) %r cél NEM élesíthető (brief G7) -- a kimenet a '
              '--kimenet könyvtár alá megy.' % args.cel, file=sys.stderr)

    celok = ['naplo', 'index', 'naplok', 'study', 'nyitott', 'lexikon_regi', 'torzscikk'] \
        if args.cel == 'mind' else [args.cel]
    vegso_kod = 0
    konyv_sorrend = konyv_sorrend_betolt()
    hianyzo_konyvek = set()

    for cel in celok:
        if cel in MEG_NEM_KESZ:
            print('%s: %s' % (cel, MEG_NEM_KESZ[cel]), file=sys.stderr)
            vegso_kod = max(vegso_kod, 2)
            continue

        if cel == 'lexikon' and ((args.id and lexikon_generator(args.id) == 'regi')
                                 or (not args.id and not ATALLT_MOTIVUMOK)):
            # F241.2: visszaút — a régi generátor lapja a motívum átállásáig a régi generátorral készül; `--id` nélkül
            # (az összes lap, `--ir`: sablon 6, MUNKAMENET C1) a régi generátor csak üres `ATALLT_MOTIVUMOK` mellett; ma van
            # átállt motívum, így `--id` nélkül az új generátor fut, amely 2-es kóddal `--id`-t kér
            print('--- cél: lexikon (%s: a régi generátor, az átállásig; --cel lexikon_regi) ---'
                  % (args.id or 'minden lap'))
            cel = 'lexikon_regi'
        elif cel in ('lexikon', 'lexikon2'):
            # F241.2: a `lexikon` cél az új lapgenerátor (eszkozok/lapgen/); a régi `lexikon_regi` néven fut a
            # visszaútig. A `lexikon2` (a 218a próbaneve) azonos vele. Csak repón kívüli --kimenet könyvtárba ír
            # (az alapértelmezett generalt_proba/ nem az; a lexikon/ végleges helye: F241.7).
            # Az `--ir` és az `--ellenoriz` itt nem hatna (N390): a hívás generálás előtt, kimondva áll meg.
            if args.ir or args.ellenoriz:
                if args.ir:
                    print('  HIBA: az új generátor az --ir kapcsolóval nem ír (semmi nem generálódott). A lapokat a '
                          'repóba: python eszkozok/generalt_nezetek.py --ir%s (a main-en az Action)'
                          % (' --id ' + args.id if args.id else ''), file=sys.stderr)
                if args.ellenoriz:
                    print('  HIBA: az új generátor az --ellenoriz kapcsolóval nem vet össze (semmi nem generálódott). '
                          'Összevetés: python eszkozok/generalt_nezetek.py --gyoker <repón kívüli mappa> --id %s '
                          '--jelentes <fájl> (laponként »változott« / »nem változott«; eltérésnél is 0 a kilépési kód; '
                          'csak commitolt, nem befagyasztott lapra)' % (args.id or '<ID>'), file=sys.stderr)
                vegso_kod = max(vegso_kod, 2)
                continue
            from lapgen import fo as lapgen_fo
            import gepsor   # a lapgenerálás (3–4 GB) a gép közös sorában (MUNKAMENET „Menet-ellenőrzés” 5. pont)
            print('--- cél: %s ---' % cel)
            with gepsor.Sor('general.py --cel %s --id %s (%s)' % (cel, args.id or 'mind', ROOT), fej_kotes=False):   # DT-F296: a lapot a munkafa tartalma adja, nem a HEAD
                vegso_kod = max(vegso_kod, lapgen_fo.futtat(ROOT, args.id, args.kimenet, args.mod))
            continue

        _, motivumok = tsv_beolvas(MOTIVUMOK_TSV)
        _, elofordulasok = tsv_beolvas(ELOFORDULASOK_TSV)
        if args.id:
            motivumok = [m for m in motivumok if m['id'] == args.id]
            elofordulasok = [s for s in elofordulasok if s['id'] == args.id]
        naplo_szoveg = szoveg_beolvas(NAPLO_MD)

        print('--- cél: %s ---' % cel)

        if cel == 'forras':
            if not args.id:
                print('  HIBA: a --cel forras --id-t kér.', file=sys.stderr)
                vegso_kod = max(vegso_kod, 2)
                continue
            melysegek = list(SZINTEK) if args.melyseg == 'mind' else [args.melyseg]
            vegso_kod = max(vegso_kod, forras_nezetek_ir(args, args.id, melysegek))
            if args.ellenoriz:
                print('  --ellenoriz: a(z) %r cél nem élesíthető, nincs mihez mérni -- PIROS.' % cel)
                vegso_kod = max(vegso_kod, 1)
            continue

        if cel == 'kinyeres':
            # F11 M2: --ir mellett a jelölt-sorokat a jeloltek-táblába fűzi
            # (SEMA 3.10.5); --ir nélkül csak a kinyerési jelentés készül.
            if not args.id:
                print('  HIBA: a --cel kinyeres --id-t kér.', file=sys.stderr)
                vegso_kod = max(vegso_kod, 2)
                continue
            vegso_kod = max(vegso_kod, kinyeres_futtat(args, args.id, motivumok, konyv_sorrend))
            continue

        if cel in ELESITHETO and cel not in ('lexikon', 'lexikon_regi', 'torzscikk') and (args.ir or args.ellenoriz):
            path = CEL_FAJL[cel]
            blokkok, hianyzo = blokk_lista_eles(cel, motivumok, elofordulasok,
                                                  konyv_sorrend, hianyzo_konyvek)
            if args.ir:
                korok = elesites(cel, path, motivumok, elofordulasok,
                                  konyv_sorrend, hianyzo_konyvek)
                print('  élesítve: %s (%d kör, fixpont)' % (os.path.relpath(path, ROOT), korok))
                blokkok, hianyzo = blokk_lista_eles(cel, motivumok, elofordulasok,
                                                     konyv_sorrend, hianyzo_konyvek)
            print('  --ellenoriz (%s):' % os.path.relpath(path, ROOT))
            for cel_kulcs, allapot in blokkok_ellenoriz(path, blokkok):
                jel = '✓ ZÖLD' if allapot == 'zöld' else '✗ PIROS'
                print('    %-24s %s (%s)' % (cel_kulcs, jel, allapot))
                if allapot != 'zöld':
                    vegso_kod = max(vegso_kod, 1)
            if cel == 'index' and hianyzo:
                print('  HIÁNYZÓ ZÁRT ID (K8): %s' % ', '.join(hianyzo), file=sys.stderr)
                vegso_kod = max(vegso_kod, 1)
            continue

        if cel == 'naplo':
            tartalom = general_naplo(motivumok, elofordulasok, naplo_szoveg,
                                       konyv_sorrend, hianyzo_konyvek)
            kimenet_ir(args, os.path.join('motivumlog', 'PaRDeS_motivumok.md'),
                       tartalom, NAPLO_MD)

        elif cel == 'index':
            tartalom, _, hianyzo = general_index(motivumok, elofordulasok, naplo_szoveg,
                                                   konyv_sorrend, hianyzo_konyvek)
            kimenet_ir(args, 'Lezart_tematikus_tanulmanyok_index.md', tartalom, INDEX_MD)
            if hianyzo:
                print('  HIÁNYZÓ ZÁRT ID (K8): %s' % ', '.join(hianyzo), file=sys.stderr)
                if args.ellenoriz:
                    vegso_kod = 1

        elif cel == 'nyitott':
            jeloltek = elofordulas_jeloltek(tsv_beolvas(JELOLTEK_TSV)[1])
            tartalom, _ = general_nyitott(motivumok, elofordulasok, jeloltek,
                                            konyv_sorrend, hianyzo_konyvek)
            kimenet_ir(args, 'NYITOTT_FELADATOK.md', tartalom, NYITOTT_MD)

        elif cel == 'naplok':
            jeloltek = elofordulas_jeloltek(tsv_beolvas(JELOLTEK_TSV)[1])
            if args.id:
                jeloltek = [j for j in jeloltek if j['id'] == args.id]
            jel_id_szerint = jeloltek_id_szerint(jeloltek)
            elof_id_szerint = elofordulasok_id_szerint(elofordulasok)
            for m in motivumok:
                jelt = jel_id_szerint.get(m['id'], [])
                if not jelt:
                    continue
                blk = render_naplo_egy_id(m, jelt, elof_id_szerint.get(m['id'], []),
                                            konyv_sorrend, hianyzo_konyvek)
                fejl = fejlec_stampel('naplok --id %s' % m['id'], ['adat/jeloltek.tsv'])
                tartalom = fejl + '\n\n' + blk + '\n'
                celfajlnev = ID_NAPLO_TERKEP.get(m['id'])
                if celfajlnev and not os.path.exists(os.path.join(NAPLOK_DIR, celfajlnev)) \
                        and os.path.exists(os.path.join(ROOT, 'archivum', m['id'], celfajlnev)):
                    # F11 M3 (DT-F11a): a migrált motívum régi naplója archívum
                    # (archivum/[ID]/); a generált napló nem a régi néven áll,
                    # hanem a térkép nélküli motívumok _GENERALT nevén.
                    celfajlnev = None
                if celfajlnev:
                    relativ = os.path.join('tematikus_lezart', 'naplok', celfajlnev)
                    forras_ut = os.path.join(NAPLOK_DIR, celfajlnev)
                else:
                    relativ = os.path.join('tematikus_lezart', 'naplok',
                                             '%s_kereszthivatkozas_naplo_GENERALT.md' % m['id'])
                    forras_ut = NAPLO_MD
                kimenet_ir(args, relativ, tartalom, forras_ut)

            # K9 -- a hiánylista MINDIG a teljes (nem --id-szűkített) jeloltek.tsv-hez
            # képest készül, hogy a --id ne rejtse el a más ID-khez tartozó hiányt.
            jeloltek_teljes = elofordulas_jeloltek(tsv_beolvas(JELOLTEK_TSV)[1])
            hianylista_sorok = naplo_hianylista_sorok(jeloltek_teljes)
            hianylista_ir(args, hianylista_sorok, jeloltek_teljes)

        elif cel == 'lexikon_regi':
            import lexikon_general
            vegso_kod = max(vegso_kod, lexikon_general.run(
                args, motivumok, elofordulasok, konyv_sorrend, hianyzo_konyvek))

        elif cel == 'torzscikk':
            import torzscikk_general
            vegso_kod = max(vegso_kod, torzscikk_general.run(
                args, motivumok, elofordulasok, konyv_sorrend, hianyzo_konyvek))

        elif cel == 'study':
            elof_id_szerint = elofordulasok_id_szerint(elofordulasok)
            for m in motivumok:
                sorai = elof_id_szerint.get(m['id'], [])
                if not sorai:
                    continue
                blk = render_study_egy_id(m, sorai, konyv_sorrend, hianyzo_konyvek)
                fejl = fejlec_stampel('study --id %s' % m['id'], ['adat/elofordulasok.tsv'])
                tartalom = fejl + '\n\n' + blk + '\n'
                elso_study = (m.get('forras_study') or '').split(';')[0].strip()
                forras_ut = os.path.join(ROOT, elso_study) if elso_study else ''
                if not elso_study or not os.path.exists(forras_ut):
                    forras_ut = NAPLO_MD
                alap = os.path.splitext(elso_study)[0] if elso_study else \
                    os.path.join('tematikus_lezart', m['id'])
                relativ = alap + '_1_pont_GENERALT.md'
                kimenet_ir(args, relativ, tartalom, forras_ut)

        if args.ellenoriz and cel not in ('lexikon_regi', 'torzscikk'):
            # A naplok/study célok NEM élesíthetők ebben a fázisban (brief G7),
            # tehát nincs marker-pár, amihez a blokkot mérni lehetne. A
            # lexikon cél (F6.5) a saját --ellenoriz-jelentését a
            # lexikon_general.run()-ban adja, a valódi lexikon/ mappához mérve.
            print('  --ellenoriz: a(z) %r cél nem élesíthető (G7), nincs mihez '
                  'mérni -- PIROS.' % cel)
            vegso_kod = max(vegso_kod, 1)

    if hianyzo_konyvek:
        print('  K13 -- a normalizáló táblában NEM található könyvnév(s): %s'
              % ', '.join(sorted(hianyzo_konyvek)), file=sys.stderr)
        vegso_kod = max(vegso_kod, 1)
    else:
        print('  K13/K15: minden könyvnév feloldva a normalizáló táblán, '
              'alias nélkül (a KONYV_ALIAS üres).')

    return vegso_kod


if __name__ == '__main__':
    sys.exit(main())
