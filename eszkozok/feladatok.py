#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
feladatok.py -- F20_BEFOGADAS_BRIEF.md (B1): a brief-fejlecekbol generalt
feladatkovetes.

A gyoker `*_BRIEF.md` fajljainak elso blokkja (`---` kozott, soronkent
`kulcs: ertek`) a feladat adata; a `FELADATOK.md` tablai ebbol generalodnak,
a fuggest gep szamolja (`olvas` / `ir` illesztes). A `beerkezo/` mappa minden
parancsbol kimarad. A `csv` modul nem hasznalhato (CLAUDE.md, F4-0).

Parancsok:
    general         a FELADATOK.md jelolt blokkjainak ujrairasa
    ellenoriz       fejlec-ervenyesseg, egyedi szam, fajlnev-szam egyezes,
                    `modell` == regi `Modell:` sor; --pr-alap REF: a
                    generalt blokkot a PR nem modosithatja (E18); a
                    FELADATTERKEP.html-t es a feladatterkep.json-t sem
                    (N-F53e: a merge-base..HEAD diffben nem szerepelhetnek)
                    a tervek jelolt `TERVELEM-MUTATO` tablainak minden sora feladatra, kodra,
                    dontesre vagy elavult/feltetelesen/lezarva jelolesre mutat (F82, E18);
                    a `naplok/` jelolt `JAVASLAT-MUTATO` tablainak minden sora allapotot visel,
                    es minden `naplok/FABLE_VALASZ_*.md`-ben es `naplok/**/OSSZEVETES*.md`-ben kotelezo
                    ilyen tabla (F255, DT-F241jt; lent)
    fuggesek        levezetett/kezi fuggesek, utkozesek, regi fejlecek; OLVAS_HIANY
                    sor (es 1-es kilepesi kod), ha motivumot iro feladat `olvas`-aban
                    hianyzik a tanulmany vagy a naplo (F32, K3.2); MUNKA_HIANY sor (es 1-es
                    kilepesi kod), ha motivumfajlt iro brief `munka` mezoje hianyzik (E18;
                    az elozmeny F09 csak FIGYELEM, de a `jeloltek` kihagyja; DT-F32c;
                    a `lexikon/` generalt kimenet, nem motivumfajl: DT28)
    csomag SZAM..   F32 (K3.1): a felsorolt feladatok csomagolhatok-e (`munka` mezo);
                    1-es kilepesi kod, ha valamelyik nem
    atvetel         a FELADATOK.md tablajabol allapot + kovetkezo lepes a
                    fejlecekbe (--szaraz: csak kiir)
    kovetkezo_szam  a legnagyobb hasznalt feladatszam + 1; --tavoli: a tavoli agak briefjeit es a
                    foglalasokat is figyelembe veszi; --foglal AGNEV: atomi foglalas az originen (F201)
    szint SZAM..    F188 T5: az ellenorzesi szint (`teljes` / `konnyitett`) es a javitokor-korlat,
                    a fejlec `munka` es `ir` mezojebol levezetve (uj mezo nincs); --extra FAJL:
                    a befogadando brief javasolt fejlece (mint a `fuggesek`-nel); --jelentes FAJL:
                    az ellenori jelentes(ek): az eszkalacio (`SZINT-ESZKALÁCIÓ:` sor) teljesre emel
    jovahagyando SZAM..  DT952: a befogadasi jegyzek jovahagyando tartalmi pontjai (`szerkeszto_szava`,
                    `merce_vakfolt`: a meres modja tartalmi kerdes, nem technikai; DT920 hatara); SZERKESZTOI_KERDES,
                    ha a vakfolt a szerkeszto mondatanak magjat erinti; --extra FAJL: a befogadando brief;
                    1-es kilepesi kod, ha egy mezo hianyzik/hibas, vagy kotelezo szerkesztoi kerdes all

Kilepesi kod: 0 = rendben, 1 = szabalysertes, 2 = hiba.

Javaslattabla (F255; a forma egyetlen leirasa itt all):
    Tanacsadoi valasz (`naplok/FABLE_VALASZ_*.md`), kulso velemenyek osszevetese
    (`naplok/**/OSSZEVETES*.md`), felmeres vagy jelentes javaslatai ne
    eshessenek ki a feladatcsatornabol. A javaslatok jelolt tablaba kerulnek:

        <!-- JAVASLAT-MUTATO -->
        | # | javaslat | állapot |
        | --- | --- | --- |
        | 1 | egy kulonallo javaslat egy mondatban | #241 |
        | 2 | ... | elvetve: <nem ures indok> |
        <!-- /JAVASLAT-MUTATO -->

    Az ellenorzott oszlop alapbol az `állapot` (mas: `<!-- JAVASLAT-MUTATO oszlop=nev -->`).
    Ervenyes allapot (egy cellaban tobb is allhat): letezo feladat (`#nn`; a `PR #nn` nem) vagy
    kod; tervsor (`<szal> <lepes>`, pl. `241 Z20a`: az `adat/terv_lepesek.tsv` letezo sora; a nem
    letezo sorra mutato hivatkozas HIBA; DT-F241jt); dontes (`DTnnn`, a `dontesek/uj/` `DT-F<nn>` helyorzoi is; a csupasz `Dnn` nem, mert ket
    nevterben el); nyitott tetel (`Nnnn`, a `nyitott/uj/` `N-F<nn>` helyorzoi is); otlettar-sor
    (`OTnnn`, `adat/otlettar.tsv`); elavult / feltételes / lezárva jeloles (a „nem lezárva”
    nem); vagy `elvetve: <indok>` (kettospont, kotojel vagy gondolatjel utan legalabb harom betu;
    az indok nelkuli „elvetve” mas hivatkozas mellett is HIBA). A „részben” csak a maradek
    helyevel (feladat, DT, N, OT) ervenyes. A „rád vár” / „szerkesztőre vár” nem onallo allapot:
    DT- vagy N-azonosito mellett all, igy a `/dontes` latja. Egy sor egy kulonallo javaslat, nem
    egy felsorolassor. A `naplok/` gyokerebeli Fable-valaszban es a `naplok/` barmely mappajaban
    allo `OSSZEVETES*.md`-ben (kulso modellek velemenyenek osszevetese; DT-F241jt) a tabla kotelezo
    (hianya HIBA);
    mas `naplok/` fajlban nem kotelezo, de ha van, ugyanigy merjuk.
"""

import argparse
import fnmatch
import glob
import os
import re
import subprocess
import sys
from datetime import date, datetime, timedelta

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# `felmeres` (F222, 2026-11-15): kutatás, ötletelés, felmérés; a kimenete döntés vagy brief-javaslat, kód nem; a `sav` kötelező
TIPUSOK = ('feladat', 'naplozas', 'felmeres', 'dontes', 'archiv')
FAZISOK = ('1', '2', 'folyamat')
ALLAPOTOK = ('nem_indult', 'brief_kell', 'fut', 'dontesre_var', 'megallt', 'lezarva')
MODELLEK = ('sonnet', 'opus', 'haiku', 'fable')
MUNKAK = ('adat', 'ertelmezo', 'folyamat')   # F32 (K2): a munka fajtaja
# Savok (a felhasznalo dontese, 2026-11-14): SYSTEMS = fejlesztoi infrastruktura (CI, Actionok, kapuk, tesztek,
# feladatrendszer, parancsok); CONTENT = tartalomkeszites (motivumok, lapok, lapgenerator, adat, nyilt adatcsomagok,
# kozlemenyek); SERVER = olvaso-szerver; USER = az olvaso-szerver felhasznalokezelese minden tervezett elemevel
# (regisztracio es belepes, szintek: nyilvanos / regisztralt / kutato, az elofizetes es a vasarlas hozzaferese az
# olvasoban, jogosultsagok, fiok es adatkezeles); BUSINESS = a #86 uzleti oldala (bevetelmodell, arak, elado forma,
# ado es jog, fizetesi szolgaltato, szamlazas) (a felhasznalo dontese, 2026-11-15, DT-F219d); DESIGN = az olvaso-szerver kinezete es arculata (CSS, arculat-konfig, vaszon/mockup, design-system; a felhasznalo dontese, 2026-11-18). Kethes esetben a fo termek.
SAVOK = ('SYSTEMS', 'CONTENT', 'SERVER', 'USER', 'BUSINESS', 'DESIGN')
# Atmenet: a nyitott PR-ban levo briefek sav-ja a sajat PR-jukban erkezik; ott a mezo addig nem kotelezo.
# A PR-ok merge-e utan ez a tuple urit (a sav onnantol minden feladat/naplozas briefnel kotelezo).
SAV_ATMENET_KIVETEL = (217, 218)
KULCSOK = ('feladat', 'cim', 'kod', 'tipus', 'fazis', 'modell', 'allapot', 'ad',
           'kovetkezo', 'olvas', 'ir', 'fugg', 'nem_fugg', 'helyi_gep', 'ag', 'pr',
           'forras', 'lezarva_osszegzes', 'munka', 'motivum_kesz', 'sav', 'lezar', 'alap', 'merce_vakfolt',
           'szerkeszto_szava', 'kovetelmeny')
# DT952 elso alkalmazasa (a #842 esete, 2026-11-23): a brief kiindulo allapota (commit, cimke vagy
# `PR #<n> merge-e után`). A #241 utani feladat/naplozas/felmeres briefnel kotelezo; a regieknel nem.
ALAP_KUSZOB = 241
ALAP_MINTA = re.compile(r'^(?:[0-9a-f]{7,40}|[A-Za-z][A-Za-z0-9._/-]*|PR #\d+ merge-e után)$')
# DT952 (a 218c esete, 2026-11-24): a mérce vakfoltja. A modell kétszer is könnyen mérhető helyettesítőt választott
# a cél helyett (bájtra azonos regresszió a „ne legyen visszaesés” helyett; kimeneti szövegcsere a forrás javítása
# helyett), és ezt a szerkesztő nem láthatta. Ezért a #243 utáni feladat/naplozas/felmeres brief egy olvasói
# mondatban kimondja, mit NEM fog meg a mércéje; a régi briefekre nem visszamenőleg.
MERCE_VAKFOLT_KUSZOB = 243
KOVETELMENY_KUSZOB = 295
# F296 saját nyomvonalát is ellenőrizzük; a korábbi briefekre nem visszamenőleg.
KOVETELMENY_MINTA = re.compile(r'^KOV-[A-Z0-9]+(?:-[A-Z0-9]+)*$')
KOVETELMENY_FEJLEC = ('id', 'idezet', 'cel', 'korlat', 'elfogadas', 'bizonyitek')
# belső szakszavak: a vakfolt-mondatban nem számítanak olvasói szónak (a mondatnak e nélkül is értelmesnek kell lennie)
MERCE_BELSO_SZAVAK = frozenset((
    'hash', 'diff', 'regresszió', 'regresszio', 'bájt', 'bájtra', 'bájtos', 'kapu', 'kapuk', 'kapuja', 'kapun',
    'teszt', 'tesztek', 'brief', 'commit', 'merge', 'push', 'lapgen', 'rendben', 'bukás', 'eltér', 'tsv', 'md',
    'sha', 'ci', 'pr', 'kód', 'kódban', 'mérce', 'mércéje'))
MERCE_OLVASOI_SZO = re.compile(r'^[a-záéíóöőúüű]{3,}$')
MERCE_TAGADAS = re.compile(r'(?<![^\W\d_])(?:nem|sem|nincs\w*|nélkül\w*|kimarad\w*|észrevétlen\w*|kívül)(?![^\W\d_])',
                           re.IGNORECASE)
MERCE_MIN_SZO = 4
# DT952, második kiegészítés: a szerkesztő célmondata átírásról átírásra csúszik (szerkesztő → brief → átadó → következő
# session), és a jelentés a helyettesítő mércéről szól. Ezért a #243 utáni brief a célmondatot szó szerint hordozza:
# `szerkeszto_szava: „<idézet>” (ÉÉÉÉ-HH-NN, <forrás: chat, IRANY …>)`, több idézet `/`-rel elválasztva. Az átadó jegyzet
# (`naplok/F<nn>_atado*.md`) és a jelentés (`naplok/F<nn>_jelentes.md`) első sora változatlanul idézi.
SZERKESZTO_SZAVA_MINTA = re.compile(r'^(„[^”]+”(?:\s*/\s*„[^”]+”)*)\s*\((\d{4}-\d{2}-\d{2}),\s*([^)]+)\)$')
SZERKESZTO_IDEZET_RX = re.compile(r'„([^”]+)”')
JELENTES_ELSO_SOR = '**A szerkesztő szava:**'
# a vakfolt elbírálása (harmadik kiegészítés, a célhűség-próba E1 és E5 esete): a szerkesztő mondatának tartalmi
# szavai (legalább 5 betű, nem kötőszó vagy töltelék); egyezés a szótő (az első 5 betű) szerint, vagy a mondat legalább
# 3 szavas szó szerinti darabja áll a vakfoltban
CEL_TOLTELEK = frozenset(('fontos', 'legyen', 'innen', 'szerintem', 'kellene', 'minden', 'ennek', 'nagyon', 'akkor',
                          'amikor', 'mert', 'hogy', 'most', 'csak', 'lesz', 'igaz', 'ahol', 'nincs', 'kell', 'már'))
CEL_SZOTO = 5
CEL_DARAB = 3
LISTA_KULCSOK = ('olvas', 'ir', 'fugg', 'nem_fugg', 'motivum_kesz', 'lezar', 'kovetelmeny')
# F219 (DT-F219a): a `lezar` azoknak az N-tetelnek a listaja, amelyeket a brief teljesit; a merge-kor a
# `feladatok.yml` gepi lepese (eszkozok/brief_lezaras.py) zarja le oket a NYITOTT_FELADATOK.md-ben.
LEZAR_AZON = re.compile(r'^N(?:\d+|-F\d+[a-z]*)$')
KOTELEZO = {
    'feladat': ('feladat', 'cim', 'tipus', 'fazis', 'modell', 'allapot', 'ad', 'kovetkezo'),
    'naplozas': ('feladat', 'cim', 'tipus', 'modell', 'allapot', 'ad', 'kovetkezo'),
    'felmeres': ('feladat', 'cim', 'tipus', 'modell', 'allapot', 'ad', 'kovetkezo'),
    'dontes': ('cim', 'tipus', 'modell', 'allapot'),
    'archiv': ('cim', 'tipus', 'modell', 'allapot'),
}

# 4. pont: kozos koordinacios fajlok -- sem fuggest, sem utkozest nem okoznak
KOZOS_FAJLOK = ('FELADATOK.md', 'DONTESEK.md', 'NYITOTT_FELADATOK.md',
                'adat/szotar_szerepek.tsv',
                # regiszterfajlok: minden menet csak a sajat sorat irja (rebase)
                'adat/SEMA.md', 'adat/datasetek.tsv', 'adat/licencek.tsv')

# F39 (DT-F39a-c, DT-F39g): a levezetes szabalyai
# kontextus-olvasas: nem ad sorrendet (konyvtar-prefix = `/`-re vegzodo olvas-bejegyzes + ez a lista)
KONTEXTUS_OLVAS = ('CLAUDE.md', 'BRIEF_SABLON.md', 'MUNKAMENET.md')
# menetenkent egyedi fajlt iro minták: az ir-ir utkozesbol kimaradnak
UTKOZES_KIVETEL = ('naplok/ELLENOR_*', 'naplok/*_zaras.md')
# helyettesito minta az `ir`-ben: nem ad kapcsolatot (az `ellenoriz` figyelmeztet)
HELYETTESITO_IR = ('naplok/', 'naplok/*')

MARKER_KEZDET = '<!-- GENERÁLT-KEZDET: feladatok.py --cel %s -->'
MARKER_VEGE = '<!-- GENERÁLT-VÉGE: feladatok.py --cel %s -->'
CELOK = ('fazis1', 'fazis2', 'folyamat', 'naplozas', 'kesz')

KESZ_NAPOK = 14

# F49 (FOLYTATAS): a `fut` allapot ket jelentese a `kovetkezo` elotagjan latszik.
# `fut` + FOLYTATAS_ELOTAG = felbemaradt, folytathato; `fut` mas = valoban dolgozik rajta
# valaki. A `.claude/commands/kovetkezo.md` 8. lepese erre a konstansra hivatkozik.
FOLYTATAS_ELOTAG = 'Folytatás:'

# F188 T5 (DT-F188b (c), kiterjesztve; ELLENOR_F188 1.): kockazat szerinti ellenorzesi szint (a szabaly: MUNKAMENET.md
# „Menet-ellenőrzés”). Uj fejlecmezo nincs. Alapbol `teljes` (2 javitokor). `konnyitett` (1 javitokor) csak akkor, ha a
# feladat nem ertelmezo munka, es az `ir` MINDEN eleme a lenti szuk, kifejezett listara esik (dokumentacio, teszt, CI,
# parancs, koordinacio), es egyik sem allit elo olvasoi kimenetet. Uj mappa (nyilt_*, forditas/, f172/ ...), ures `ir`,
# ismeretlen elem, glob es perjel nelkuli konyvtarnev mind `teljes`. Ez a lista egyetlen helye.
SZINT_KONNYITETT_KONYVTAR = ('.claude/', '.github/', 'dontesek/uj/', 'nyitott/uj/', 'beerkezo/',
                             'eszkozok/ellenorzes/')
SZINT_KONNYITETT_FAJL = ('CLAUDE.md', 'CSAPDAK.md', 'MUNKAMENET.md', 'BRIEF_SABLON.md', 'FELADATOK.md', 'DONTESEK.md',
                         'NYITOTT_FELADATOK.md', 'DONTES_KERDES_SABLON.md', 'Rendszerfejlesztesi_playbook.md',
                         'GitHub_feltoltesi_workflow.md', 'eszkozok/feladatok.py', 'eszkozok/teszt_futtat.py',
                         'eszkozok/szamkiosztas.py', 'eszkozok/dontes_nezet.py')
# fnmatch-minta, `/`-en at nem illeszt (a gyoker briefjei; tesztfajl barhol az eszkozok/ alatt)
# A `naplok/` nem egeszeben konnyitett (ELLENOR_F188_2 2.): csak a szoveges `*.md`; a `naplok/*.py`, `*.tsv`, `*.txt`
# es minden mas (pl. a `naplok/FORDITAS_P4_ellenoriz.py`, amelyet az olvaso-szerver lanca betolt) teljes.
SZINT_KONNYITETT_MINTA = ('*_BRIEF.md', 'naplok/*.md', 'naplok/*/*.md', 'eszkozok/teszt_*.py', 'eszkozok/*/teszt_*.py',
                          'eszkozok/*/test_*.py', 'eszkozok/*/*/teszt_*.py', 'eszkozok/*/*/test_*.py')
# Olvasoi kimenetet eloallito kod: mindig `teljes`, akkor is, ha egy fenti minta (pl. teszt-nev) illeszkedne ra.
SZINT_OLVASOI_KIMENET = ('eszkozok/olvaso_szerver/', 'eszkozok/olvaso_pilot/', 'eszkozok/lexikon_general.py',
                         'eszkozok/olvasoi_kapu.py', 'eszkozok/nyilt_mag_export.py')
SZINT_OLVASOI_MINTA = ('eszkozok/*general*.py',)
SZINT_KOROK = {'teljes': 2, 'konnyitett': 1}
VAR_RAD_ELOTAG = 'Te:'

ALLAPOT_JEL = {
    'nem_indult': '⬜',
    'brief_kell': '⬜ brief kell',
    'fut': '▶ fut',
    'dontesre_var': '⏸ döntésre vár',
    'megallt': '⛔ megállt',
}


# ---------------------------------------------------------------------------
# fejlec beolvasasa
# ---------------------------------------------------------------------------

def _ertek_lista(nyers):
    """`[a, "b*", c/]` -> ['a', 'b*', 'c/']; idezojel csak glob mintanal."""
    tartalom = nyers.strip()[1:-1]
    elemek = []
    akt = ''
    idezo = None
    for ch in tartalom:
        if idezo:
            if ch == idezo:
                idezo = None
            else:
                akt += ch
        elif ch in ('"', "'"):
            idezo = ch
        elif ch == ',':
            elemek.append(akt)
            akt = ''
        else:
            akt += ch
    elemek.append(akt)
    return [e.strip() for e in elemek if e.strip()]


def fejlec_elemez(szoveg):
    """(fejlec_dict, torzs_szoveg, hibak). Fejlec nelkul: ({}, szoveg, [hiba])."""
    sorok = szoveg.replace('\r\n', '\n').split('\n')
    if sorok and sorok[0].startswith('\ufeff'):
        sorok[0] = sorok[0][1:]
    if not sorok or sorok[0].strip() != '---':
        return {}, szoveg, ['nincs fejléc (az első sor nem `---`)']
    vege = None
    for i in range(1, len(sorok)):
        if sorok[i].strip() == '---':
            vege = i
            break
    if vege is None:
        return {}, szoveg, ['a fejléc nincs lezárva (`---`)']
    fej = {}
    hibak = []
    for n, sor in enumerate(sorok[1:vege], 2):
        if not sor.strip() or sor.lstrip().startswith('#'):
            continue
        m = re.match(r'^([a-z_]+):\s*(.*?)\s*$', sor)
        if not m:
            hibak.append('%d. sor: nem `kulcs: érték`' % n)
            continue
        kulcs, nyers = m.group(1), m.group(2)
        if kulcs not in KULCSOK:
            hibak.append('%d. sor: ismeretlen kulcs: %s' % (n, kulcs))
            continue
        if kulcs in fej:
            hibak.append('%d. sor: kettős kulcs: %s' % (n, kulcs))
            continue
        if kulcs in LISTA_KULCSOK:
            if not (nyers.startswith('[') and nyers.endswith(']')):
                hibak.append('%d. sor: %s értéke lista (`[a, b]`)' % (n, kulcs))
                continue
            elemek = _ertek_lista(nyers)
            if kulcs in ('fugg', 'nem_fugg'):
                try:
                    elemek = [int(e) for e in elemek]
                except ValueError:
                    hibak.append('%d. sor: %s csak egész számokat tartalmazhat' % (n, kulcs))
                    continue
            fej[kulcs] = elemek
        elif kulcs == 'feladat':
            if not re.match(r'^\d+$', nyers):
                hibak.append('%d. sor: a feladat egész szám' % n)
                continue
            fej[kulcs] = int(nyers)
        else:
            fej[kulcs] = nyers
    return fej, '\n'.join(sorok[vege + 1:]), hibak


class Brief(object):
    def __init__(self, fajl, fej, torzs, hibak):
        self.fajl = fajl          # gyokerhez viszonyitott nev
        self.fej = fej
        self.torzs = torzs
        self.hibak = hibak

    @property
    def szam(self):
        return self.fej.get('feladat')

    @property
    def allapot(self):
        return self.fej.get('allapot')

    @property
    def regi(self):
        """4.5: `ir` nelkuli brief nem kerulhet csomagba."""
        return 'ir' not in self.fej


def briefek_beolvas(gyoker=REPO):
    """A gyoker `*_BRIEF.md` fajljai; a `beerkezo/` kimarad (nem is gyoker)."""
    eredmeny = []
    for ut in sorted(glob.glob(os.path.join(gyoker, '*_BRIEF.md'))):
        with open(ut, encoding='utf-8', newline='') as f:
            szoveg = f.read()
        fej, torzs, hibak = fejlec_elemez(szoveg)
        eredmeny.append(Brief(os.path.basename(ut), fej, torzs, hibak))
    return eredmeny


# ---------------------------------------------------------------------------
# ellenorzes
# ---------------------------------------------------------------------------

MODELL_SOR = re.compile(r'Modell:\*{0,2}\s*([^\n]*)', re.IGNORECASE)
MODELL_SZO = re.compile(r'(sonnet|opus|haiku|fable|külső:[\w./-]+)', re.IGNORECASE)


KOZVETLEN_BLOKK = re.compile(
    r'<!-- KOZVETLEN_FUTTATAS -->.*?<!-- /KOZVETLEN_FUTTATAS -->', re.DOTALL)


def kozvetlen_blokk_nelkul(torzs):
    """A nyito prompt blokk adat, nem utasitas: az elemzesek atugrjak (D30)."""
    return KOZVETLEN_BLOKK.sub('', torzs)


def regi_modell(torzs):
    """A regi `Modell:` sor elso modellszava, vagy None."""
    for m in MODELL_SOR.finditer(kozvetlen_blokk_nelkul(torzs)):
        sz = MODELL_SZO.search(m.group(1))
        if sz:
            return sz.group(1).lower()
    return None


# ---------------------------------------------------------------------------
# F82 (TERV_FELADAT_OR): a tervek jelolt mutato-tablai -- minden sor feladatban,
# briefben vagy jelolten elavult/feltetelesen/lezarva (DT78 (19) (1), DT-F82a)
# ---------------------------------------------------------------------------

TERVEK = ('ATALAKITASI_TERV.md.md', 'MUNKATERV.md', 'ADATVAGYON_TERV.md')
MUTATO_KEZDET = re.compile(r'^<!--\s*TERVELEM-MUTATO(?:\s+oszlop=(.*?))?\s*-->$')
MUTATO_VEGE = re.compile(r'^<!--\s*/TERVELEM-MUTATO\s*-->$')
MUTATO_JELOLES = re.compile(r'elavult|feltételes|lezárva', re.IGNORECASE)
MUTATO_SZAM = re.compile(r'(?<![\w&])#(\d+)')
MUTATO_DT = re.compile(r'(?<![\w-])(DT-[A-Za-z0-9]+(?:-[A-Za-z0-9]+)*|DT\d+|D\d+)(?![\w-])')
DONTES_SOR = re.compile(r'^\|\s*(D[A-Za-z0-9-]*)\s*\|')


def _dontes_azonositok(gyoker):
    """A DONTESEK.md es a FELADATOK.md tablasoraibol a D-/DT-azonositok."""
    ids = set()
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import dontes_nezet as DN   # a dontesek/uj/*.md sorai is szamitanak (egyesitett nezet)
    for nev in ('DONTESEK.md', 'FELADATOK.md'):
        ut = os.path.join(gyoker, nev)
        if not os.path.exists(ut):
            continue
        if nev == 'DONTESEK.md':
            szoveg = DN.dontesek_szoveg(gyoker)
        else:
            with open(ut, encoding='utf-8', newline='') as f:
                szoveg = f.read()
        if True:
            for sor in szoveg.replace('\r\n', '\n').split('\n'):
                m = DONTES_SOR.match(sor)
                if m:
                    ids.add(m.group(1))
    return ids


def _mutato_cellak(sor):
    """Markdown tablasor cellai; a `\\|` nem hatar."""
    s = sor.strip().replace('\\|', '\x00')
    if s.startswith('|'):
        s = s[1:]
    if s.endswith('|'):
        s = s[:-1]
    return [c.replace('\x00', '|').strip() for c in s.split('|')]


def _mutato_fejnev(cella):
    return cella.replace('*', '').strip().lower()


def mutato_cella_jo(cella, szamok, kodok, dontesek):
    """A `feladat` cella megnevez-e letezo feladatot/kodot, jelolest vagy dontest; (jo, hiany)."""
    c = cella.replace('\\_', '_').replace('\\#', '#')
    if MUTATO_JELOLES.search(c):
        return True
    if any(int(n) in szamok for n in MUTATO_SZAM.findall(c)):
        return True
    for k in kodok:
        if re.search(r'(?<![A-Za-z0-9_])' + re.escape(k) + r'(?![A-Za-z0-9_])', c):
            return True
    return any(t in dontesek for t in MUTATO_DT.findall(c))


def _jelolt_tablak(sorok, kezdet, vege, alap_oszlop, elotag):
    """Egy fajl jelolt tablainak bejarasa (F82, F255 kozos). Elemei:
    ('hiba', sorszam, uzenet) vagy ('sor', sorszam, cellak, ellenorzott_szoveg).
    Kulon elem jelzi a megtalalt tablat: ('tabla', sorszam)."""
    i = 0
    while i < len(sorok):
        sor = sorok[i].strip()
        if vege.match(sor):
            yield ('hiba', i + 1, '%s: záró jelölő nyitó nélkül' % elotag)
            i += 1
            continue
        m = kezdet.match(sor)
        if not m:
            i += 1
            continue
        nyito = i + 1
        yield ('tabla', nyito)
        oszlopnevek = [x.strip().strip('"\'').lower()
                       for x in (m.group(1) or alap_oszlop).split(',') if x.strip()]
        j = i + 1
        while j < len(sorok) and not vege.match(sorok[j].strip()) \
                and not kezdet.match(sorok[j].strip()):
            j += 1
        if j >= len(sorok) or not vege.match(sorok[j].strip()):
            yield ('hiba', nyito, '%s: hiányzó záró jelölő (a tábla nem tűnhet el csendben)' % elotag)
            i = j
            continue
        tabla = [(n + 1, sorok[n]) for n in range(i + 1, j) if sorok[n].strip().startswith('|')]
        if len(tabla) < 3:
            yield ('hiba', nyito, '%s: a jelölőpár között nincs tábla (fejléc, elválasztó, sor)' % elotag)
            i = j + 1
            continue
        fej = [_mutato_fejnev(c) for c in _mutato_cellak(tabla[0][1])]
        idx = [fej.index(o) if o in fej else None for o in oszlopnevek]
        if None in idx:
            yield ('hiba', tabla[0][0], '%s: nincs ilyen oszlop: %s (fejléc: %s)'
                   % (elotag, ', '.join(o for o, x in zip(oszlopnevek, idx) if x is None),
                      ', '.join(fej)))
            i = j + 1
            continue
        for szam, sor_s in tabla[2:]:
            cellak = _mutato_cellak(sor_s)
            yield ('sor', szam, cellak, ' '.join(cellak[x] for x in idx if x < len(cellak)))
        i = j + 1


def _sorok(ut):
    with open(ut, encoding='utf-8', newline='') as f:
        return f.read().replace('\r\n', '\n').split('\n')


def terv_mutato_hibak(briefek, gyoker=REPO):
    """F82: a jelolt `TERVELEM-MUTATO` tablak sorai; hibak: (`fajl:sor`, uzenet)."""
    szamok = {b.szam for b in briefek if b.szam is not None}
    kodok = {str(b.fej['kod']) for b in briefek if b.fej.get('kod')}
    dontesek = None
    hibak = []
    for terv in TERVEK:
        ut = os.path.join(gyoker, terv)
        if not os.path.exists(ut):
            continue
        for elem in _jelolt_tablak(_sorok(ut), MUTATO_KEZDET, MUTATO_VEGE, 'feladat', 'terv-mutató'):
            if elem[0] == 'hiba':
                hibak.append(('%s:%d' % (terv, elem[1]), elem[2]))
            elif elem[0] == 'sor':
                _, szam, cellak, szoveg = elem
                if dontesek is None:
                    dontesek = _dontes_azonositok(gyoker)
                if not mutato_cella_jo(szoveg, szamok, kodok, dontesek):
                    hibak.append(('%s:%d' % (terv, szam),
                                  'terv-mutató: a(z) „%s” sor nem mutat létező feladatra (#nn, kod), '
                                  'döntésre, és nincs elavult/feltételes/lezárva jelölése: %s'
                                  % (cellak[0], szoveg[:80])))
    return hibak


# ---------------------------------------------------------------------------
# F255: a javaslattablak (tanacsadoi valasz, felmeres, jelentes) -- forma: a modul docstringje
# ---------------------------------------------------------------------------

JAVASLAT_KEZDET = re.compile(r'^<!--\s*JAVASLAT-MUTATO(?:\s+oszlop=(.*?))?\s*-->$')
JAVASLAT_VEGE = re.compile(r'^<!--\s*/JAVASLAT-MUTATO\s*-->$')
JAVASLAT_KOTELEZO = re.compile(r'^FABLE_VALASZ_.*\.md$')
# DT-F241jt: a kulso velemenyek osszevetese a naplok/ barmely mappajaban
JAVASLAT_KOTELEZO_BARHOL = re.compile(r'^OSSZEVETES.*\.md$')
# DT-F241jt: tervsor-hivatkozas (szal + lepes, pl. `241 Z20a`), az adat/terv_lepesek.tsv-ben ellenorizve
JAVASLAT_TERVSOR = re.compile(r'(?<![\w])#?(\d{2,4})\s+([A-Z]{1,3}\d+[a-z]?)(?![\w])')
JAVASLAT_N = re.compile(r'(?<![\w-])(N\d+|N-F\d+[a-z]?)(?![\w-])')
JAVASLAT_OT = re.compile(r'(?<![\w-])(OT\d+)(?![\w-])')
JAVASLAT_RAD_VAR = re.compile(r'rád\s+vár|szerkesztőre\s+vár', re.IGNORECASE)
JAVASLAT_ELVETVE = re.compile(r'\belvetve\b', re.IGNORECASE)
JAVASLAT_ELVETVE_INDOK = re.compile(r'\belvetve\b\**\s*[:—–-]\s*\**\s*(.*)', re.IGNORECASE)
JAVASLAT_FELADATSZAM = re.compile(r'(?<![\w&])(?<!PR )(?<!PR)#(\d+)')
JAVASLAT_RESZBEN = re.compile(r'részben', re.IGNORECASE)
JAVASLAT_TAGADAS = re.compile(r'\bnem\s+$', re.IGNORECASE)
NYITOTT_TETEL = re.compile(r'^\s*[-*]\s+(?:\*\*)?(N\d+|N-F\d+[a-z]?)(?![\w-])', re.MULTILINE)


def _nyitott_azonositok(gyoker):
    """A NYITOTT_FELADATOK.md (es a nyitott/uj/ helyorzoi) felsorolt N-tetelei."""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import dontes_nezet as DN
    if not os.path.exists(os.path.join(gyoker, 'NYITOTT_FELADATOK.md')):
        return set()
    return set(NYITOTT_TETEL.findall(DN.nyitott_szoveg(gyoker)))


def _tervsor_azonositok(gyoker):
    """DT-F241jt: az adat/terv_lepesek.tsv (szal, lepes) parjai."""
    ut = os.path.join(gyoker, 'adat', 'terv_lepesek.tsv')
    if not os.path.exists(ut):
        return set()
    parok = set()
    for s in _sorok(ut):
        if not s.strip() or s.startswith('#'):
            continue
        m = s.split('\t')
        if len(m) >= 2 and m[0].strip() != 'szal':
            parok.add((m[0].strip(), m[1].strip()))
    return parok


def _otlettar_azonositok(gyoker):
    ut = os.path.join(gyoker, 'adat', 'otlettar.tsv')
    if not os.path.exists(ut):
        return set()
    return {s.split('\t')[0].strip() for s in _sorok(ut)[1:] if s.strip()}


def javaslat_allapot_hiba(cella, ki):
    """F255: a javaslatsor allapotcellaja; None, ha ervenyes, kulonben az ok.
    `ki`: dict(szamok, kodok, dontesek, nyitott, otlet, tervsor)."""
    c = cella.replace('\\_', '_').replace('\\#', '#')
    # DT-F241jt: tervsor-hivatkozas; a nem letezo sorra mutato hivatkozas mindig hiba
    tervsorok = JAVASLAT_TERVSOR.findall(c)
    rossz = ['%s %s' % t for t in tervsorok if t not in ki.get('tervsor', set())]
    if rossz:
        return ('a tervsor-hivatkozás (%s) nem létező sorra mutat az `adat/terv_lepesek.tsv`-ben'
                % ', '.join(rossz))
    tervsor = bool(tervsorok)
    # a csupasz `Dnn` ket nevterben el (FELADATOK.md es a menetnaplok), ezert itt csak a DT szamit
    dontes = any(t in ki['dontesek'] for t in MUTATO_DT.findall(c) if t.startswith('DT'))
    nyitott = any(t in ki['nyitott'] for t in JAVASLAT_N.findall(c))
    # a `PR #nn` nem feladatszam
    szam = any(int(n) in ki['szamok'] for n in JAVASLAT_FELADATSZAM.findall(c))
    kod = any(re.search(r'(?<![A-Za-z0-9_])' + re.escape(k) + r'(?![A-Za-z0-9_])', c) for k in ki['kodok'])
    otlet = any(t in ki['otlet'] for t in JAVASLAT_OT.findall(c))
    hivatkozas = dontes or nyitott or szam or kod or otlet or tervsor
    if JAVASLAT_RAD_VAR.search(c):
        if dontes or nyitott:
            return None
        return ('a „rád vár” nem önálló állapot: létező döntés- (DT…, DT-F<nn>) vagy nyitott '
                'tétel (N…, N-F<nn>) azonosítóval áll, hogy a /dontes lássa')
    if JAVASLAT_ELVETVE.search(c):
        m = JAVASLAT_ELVETVE_INDOK.search(c)
        if not (m and len(re.findall(r'\w', m.group(1))) >= 3):
            return 'az „elvetve” csak nem üres indokkal érvényes (`elvetve: <indok>`)'
        return None
    if JAVASLAT_RESZBEN.search(c) and not hivatkozas:
        return 'a „részben” állapot mellé a maradék helye kell (feladat, DT, N vagy OT)'
    if hivatkozas:
        return None
    if any(not JAVASLAT_TAGADAS.search(c[:m.start()][-6:]) for m in MUTATO_JELOLES.finditer(c)):
        return None
    return ('nincs érvényes állapota (létező #nn/kód, tervsor `<szál> <lépés>`, DT, N, OT, elavult/feltételes/lezárva, '
            'vagy `elvetve: <indok>`)')


def javaslat_mutato_hibak(briefek, gyoker=REPO):
    """F255: a `naplok/` jelolt `JAVASLAT-MUTATO` tablai; a Fable-valaszban kotelezo tabla."""
    hibak = []
    mappa = os.path.join(gyoker, 'naplok')
    if not os.path.isdir(mappa):
        return hibak
    ki = None
    for gy, _, fajlok in sorted(os.walk(mappa)):
        for nev in sorted(fajlok):
            if not nev.endswith('.md'):
                continue
            ut = os.path.join(gy, nev)
            rel = os.path.relpath(ut, gyoker).replace(os.sep, '/')
            sorok = _sorok(ut)
            kotelezo = (gy == mappa and JAVASLAT_KOTELEZO.match(nev)) or JAVASLAT_KOTELEZO_BARHOL.match(nev)
            if not kotelezo and not any(JAVASLAT_KEZDET.match(s.strip()) or JAVASLAT_VEGE.match(s.strip())
                                        for s in sorok):
                continue
            volt_tabla = False
            for elem in _jelolt_tablak(sorok, JAVASLAT_KEZDET, JAVASLAT_VEGE, 'állapot',
                                       'javaslat-mutató'):
                if elem[0] == 'tabla':
                    volt_tabla = True
                elif elem[0] == 'hiba':
                    hibak.append(('%s:%d' % (rel, elem[1]), elem[2]))
                else:
                    _, szam, cellak, szoveg = elem
                    if ki is None:
                        ki = {'szamok': {b.szam for b in briefek if b.szam is not None},
                              'kodok': {str(b.fej['kod']) for b in briefek if b.fej.get('kod')},
                              'dontesek': _dontes_azonositok(gyoker),
                              'nyitott': _nyitott_azonositok(gyoker),
                              'otlet': _otlettar_azonositok(gyoker),
                              'tervsor': _tervsor_azonositok(gyoker)}
                    ok = javaslat_allapot_hiba(szoveg, ki)
                    if ok:
                        hibak.append(('%s:%d' % (rel, szam), 'javaslat-mutató: a(z) „%s” sor: %s: %s'
                                      % (cellak[0], ok, szoveg[:80])))
            if kotelezo and not volt_tabla:
                hibak.append((rel, 'javaslat-mutató: a tanácsadói válaszból vagy összevetésből hiányzik a jelölt '
                                   'javaslattábla (`<!-- JAVASLAT-MUTATO -->`; forma: feladatok.py docstring)'))
    return hibak


def merce_vakfolt_hiba(ertek):
    """None, ha a `merce_vakfolt` olvasói mondat; különben a hibaüzenet (DT952, a 218c esete).

    Olvasói mondat: a kódjelölésen (`…`), a számot, aláhúzást, kötőjelet tartalmazó, a csupa nagybetűs és a belső
    szakszavakon (MERCE_BELSO_SZAVAK) túl legalább MERCE_MIN_SZO köznyelvi szó marad, és a mondat kimondja, mit
    NEM fog meg a mérce (tagadás: nem, sem, nincs, nélkül, kimarad, észrevétlen, kívül)."""
    if not ertek or not ertek.strip(' "\''):
        return ('hiányzó kötelező mező: merce_vakfolt (egy olvasói mondat: mit nem fog meg a mérce, '
                'pl. „a bájtra azonos kimenet nem veszi észre a régi lap hibáit”)')
    szoveg = re.sub(r'`[^`]*`', ' ', ertek)
    olvasoi = [sz for sz in (t.strip('.,;:!?()„”"\'«»–—') for t in szoveg.split())
               if MERCE_OLVASOI_SZO.match(sz.lower()) and not sz.isupper()
               and sz.lower() not in MERCE_BELSO_SZAVAK]
    if len(olvasoi) < MERCE_MIN_SZO:
        return ('merce_vakfolt: olvasói mondat kell, nem belső szakszó (legalább %d, háromnál nem rövidebb köznyelvi szó a kódjelölésen, '
                'azonosítón és szakszón túl; kapott: %r)' % (MERCE_MIN_SZO, ertek))
    if not MERCE_TAGADAS.search(szoveg):
        return ('merce_vakfolt: a mondat mondja ki, mit NEM fog meg a mérce (nem / sem / nincs / nélkül / kimarad; '
                'kapott: %r)' % ertek)
    return None


def szerkeszto_szava_hiba(ertek):
    """None, ha a `szerkeszto_szava` szó szerinti idézet dátummal és forrással; különben a hibaüzenet (DT952)."""
    if not ertek or not ertek.strip(' "\''):
        return ('hiányzó kötelező mező: szerkeszto_szava (a szerkesztő célmondata szó szerint: '
                '„<idézet>” (ÉÉÉÉ-HH-NN, <forrás: chat, IRANY …>))')
    if not SZERKESZTO_SZAVA_MINTA.match(ertek.strip()):
        return ('szerkeszto_szava: „<idézet>” (ÉÉÉÉ-HH-NN, <forrás>) alak kell, több idézet `/`-rel '
                '(kapott: %r)' % ertek)
    return None


def szerkeszto_idezetek(ertek):
    """A `szerkeszto_szava` idézetei („…” nélkül), a fejléc sorrendjében."""
    return SZERKESZTO_IDEZET_RX.findall(ertek or '')


def kovetelmeny_nyomvonal_hibak(b, gyoker=REPO, jegyzek=None):
    """A követelményjegyzék, a brief mátrixa és a feladat átadási/eredményfájljai közti szerkezeti kapcsolatot méri.

    Tartalmi igazságot nem ítél meg; azt a független ellenőr és az integrátor végzi.
    """
    if b.szam is None or b.szam <= KOVETELMENY_KUSZOB or b.fej.get('tipus') not in ('feladat', 'naplozas', 'felmeres'):
        return []
    hibak = []
    azonositok = b.fej.get('kovetelmeny', [])
    if not azonositok:
        return ['hiányzó kötelező mező: kovetelmeny (legalább egy KOV-azonosító)']
    duplak = sorted({x for x in azonositok if azonositok.count(x) > 1})
    if duplak:
        hibak.append('kovetelmeny: ismétlődő azonosító(k): %s' % ', '.join(duplak))
    rossz = [x for x in azonositok if not KOVETELMENY_MINTA.match(x)]
    if rossz:
        hibak.append('kovetelmeny: hibás azonosító (KOV-… kell): %s' % ', '.join(rossz))

    tabla = jegyzek or os.path.join(gyoker, 'adat', 'kovetelmenyek.tsv')
    if not os.path.isfile(tabla):
        return hibak + ['hiányzó követelményjegyzék: adat/kovetelmenyek.tsv']
    with open(tabla, encoding='utf-8-sig', errors='replace') as f:
        sorok = [s.rstrip('\r\n').split('\t') for s in f]
    if not sorok or tuple(sorok[0]) != KOVETELMENY_FEJLEC:
        return hibak + ['adat/kovetelmenyek.tsv fejléc: %s' % '\t'.join(KOVETELMENY_FEJLEC)]
    rekordok = {}
    for n, sor in enumerate(sorok[1:], 2):
        if not any(sor):
            continue
        if len(sor) != len(KOVETELMENY_FEJLEC):
            hibak.append('adat/kovetelmenyek.tsv %d. sor: 6 oszlop kell' % n)
            continue
        az = sor[0]
        if az in rekordok:
            hibak.append('adat/kovetelmenyek.tsv %d. sor: ismétlődő azonosító: %s' % (n, az))
            continue
        rekordok[az] = sor
        if not KOVETELMENY_MINTA.match(az) or any(not x.strip() for x in sor):
            hibak.append('adat/kovetelmenyek.tsv %d. sor: hibás azonosító vagy üres mező' % n)

    idezetek = szerkeszto_idezetek(b.fej.get('szerkeszto_szava'))
    matrix = {}
    szakasz = False
    fejlec_ok = False
    for sor in b.torzs.splitlines():
        if sor.strip().lower() == '## követelmény-nyomvonal'.lower():
            szakasz = True
            continue
        if szakasz and sor.startswith('## '):
            szakasz = False
        if not szakasz or not sor.strip().startswith('|'):
            continue
        cellak = [c.strip() for c in sor.strip().strip('|').split('|')]
        if not fejlec_ok and cellak and cellak[0] == 'Azonosító':
            fejlec_ok = cellak == ['Azonosító', 'Értelmezett cél', 'Kötelező korlát',
                                   'Elfogadási feltétel', 'Bizonyíték']
            continue
        if cellak and cellak[0] in azonositok and len(cellak) == 5:
            if cellak[0] in matrix:
                hibak.append('kovetelmeny %s: a Követelmény-nyomvonal táblázatban ismétlődik' % cellak[0])
            matrix[cellak[0]] = cellak[1:]
    if not fejlec_ok:
        hibak.append('hiányzó vagy hibás Követelmény-nyomvonal táblázatfejléc')
    for az in azonositok:
        rekord = rekordok.get(az)
        if not rekord:
            hibak.append('kovetelmeny: nincs ilyen sor az adat/kovetelmenyek.tsv táblában: %s' % az)
            continue
        if rekord[1] not in idezetek:
            hibak.append('kovetelmeny %s: az idezet nem egyezik a szerkeszto_szava egyik szó szerinti idézetével' % az)
        if matrix.get(az) != rekord[2:]:
            hibak.append('kovetelmeny %s: a brief Követelmény-nyomvonal sora hiányzik vagy eltér a jegyzéktől' % az)

    for ut in sorted(glob.glob(os.path.join(gyoker, 'naplok', 'F%d_atado*.md' % b.szam))):
        with open(ut, encoding='utf-8', errors='replace') as f:
            szoveg = f.read()
        for az in azonositok:
            if az not in szoveg:
                hibak.append('az átadó jegyzet (%s) nem hivatkozik erre: %s' %
                             (os.path.relpath(ut, gyoker).replace(os.sep, '/'), az))
    jel = os.path.join(gyoker, 'naplok', 'F%d_jelentes.md' % b.szam)
    if os.path.isfile(jel):
        with open(jel, encoding='utf-8', errors='replace') as f:
            szoveg = f.read()
        for az in azonositok:
            if az not in szoveg:
                hibak.append('a jelentés (naplok/F%d_jelentes.md) nem hivatkozik erre: %s' % (b.szam, az))
    elif b.allapot == 'lezarva':
        hibak.append('lezárt feladathoz hiányzik a jelentés: naplok/F%d_jelentes.md' % b.szam)
    return hibak


def _szavak(szoveg):
    return re.findall(r'[^\W\d_]+', (szoveg or '').lower())


def vakfolt_erinti_a_celt(vakfolt, szava):
    """A szerkesztő mondatának azok a részei, amelyek a vakfoltban állnak (üres lista: nem érinti).

    Két jel (a célhűség-próba E1 és E5 esete): (1) a mondat tartalmi szavának töve (az első CEL_SZOTO betű; legalább
    CEL_SZOTO betűs, nem töltelékszó) a vakfolt egy szavának eleje; (2) a mondat legalább CEL_DARAB szavas, szó szerinti
    darabja a vakfoltban áll. A gép csak jelez: a tartalmi ítéletet az integrátor mondja ki."""
    vf = _szavak(vakfolt)
    talalt = []
    for idezet in szerkeszto_idezetek(szava):
        sz = _szavak(idezet)
        for i in range(len(sz) - CEL_DARAB + 1):
            darab = sz[i:i + CEL_DARAB]
            if any(vf[j:j + CEL_DARAB] == darab for j in range(len(vf) - CEL_DARAB + 1)):
                talalt.append('„%s”' % ' '.join(darab))
                break
        for szo in sz:
            if len(szo) < CEL_SZOTO or szo in CEL_TOLTELEK:
                continue
            to = szo[:CEL_SZOTO]
            if any(v.startswith(to) for v in vf) and szo not in talalt:
                talalt.append(szo)
    return talalt


def _elso_tartalmi_sor(ut):
    with open(ut, encoding='utf-8', errors='replace') as f:
        for sor in f:
            s = sor.strip()
            if s and not s.startswith('#') and not s.startswith('<!--') and s != '---':
                return s
    return ''


def szerkeszto_szava_naplohibak(b, gyoker=REPO):
    """Az átadó jegyzet és a jelentés a `szerkeszto_szava` idézetét változatlanul hordozza (DT952).

    `naplok/F<nn>_atado*.md`: minden idézet szó szerint benne áll. `naplok/F<nn>_jelentes.md`: az első tartalmi sor
    `**A szerkesztő szava:**`-val kezdődik, benne az idézetekkel; utána mondja meg, hogyan felel rájuk a mért eredmény."""
    idezetek = szerkeszto_idezetek(b.fej.get('szerkeszto_szava'))
    if not idezetek or b.szam is None:
        return []
    hibak = []
    for ut in sorted(glob.glob(os.path.join(gyoker, 'naplok', 'F%d_atado*.md' % b.szam))):
        with open(ut, encoding='utf-8', errors='replace') as f:
            szoveg = f.read()
        hiany = [i for i in idezetek if i not in szoveg]
        if hiany:
            hibak.append('az átadó jegyzet (%s) nem idézi szó szerint a szerkesztő szavát: „%s”'
                         % (os.path.relpath(ut, gyoker).replace(os.sep, '/'), '”, „'.join(hiany)))
    jel = os.path.join(gyoker, 'naplok', 'F%d_jelentes.md' % b.szam)
    if os.path.isfile(jel):
        elso = _elso_tartalmi_sor(jel)
        if not elso.startswith(JELENTES_ELSO_SOR) or any(i not in elso for i in idezetek):
            hibak.append('a jelentés (naplok/F%d_jelentes.md) első sora: `%s „<idézet>” — a mért eredmény: …` '
                         '(a szerkesztő mondatára felel, nem a helyettesítő mércére)' % (b.szam, JELENTES_ELSO_SOR))
    return hibak


# F251 (IRANY negyedik kivétel; a szerkesztő, 2026-12-01: „de ezeket a folyamatainba épitsük be”): a nehéz kör (`teljes` szint)
# PR-ján a független ellenőr előtt `/code-review high` fut; a jelentésben a független ellenőrzés szakasza előtt egy
# „Code-review” szakasz áll (a leletek sorsa: javítva / elvetve egy sor indokkal). A 251-es feladattól mért.
CODE_REVIEW_KUSZOB = 251
# A fej a „Code-review” szóval kezdődik (sorszám vagy „(1)” előtag megengedett); a szót csak említő menet-fej nem elég.
CODE_REVIEW_FEJ = re.compile(r'^#{2,4} +(?:[\w.()]+ +)?code[- ]review\b', re.MULTILINE | re.IGNORECASE)
FUGGETLEN_FEJ = re.compile(r'^#{2,4} .*Független ellenőrzés', re.MULTILINE)


def code_review_hibak(b, gyoker=REPO):
    """A levezetett `teljes` szintű, 251-es vagy újabb feladat jelentésében az első független ellenőrzés szakasza előtt
    áll-e „Code-review” szakasz (F251). Csak akkor mér, ha már van független ellenőrzés (a jelentésben vagy régi
    `naplok/ELLENOR_F<nn>*.md` fájlban); a félkész jelentés nem bukik. Nem méri: az eszkalált könnyített feladatot (a
    szabály a levezetett szintre szól), és többrészes feladatnál (egy jelentés, több PR) csak az első ellenőrzést."""
    if b.szam is None or b.szam < CODE_REVIEW_KUSZOB:
        return []
    jel = os.path.join(gyoker, 'naplok', 'F%d_jelentes.md' % b.szam)
    szoveg = ''
    if os.path.isfile(jel):
        with open(jel, encoding='utf-8', errors='replace') as f:
            szoveg = f.read()
    if ellenorzesi_szint(b)[0] != 'teljes':
        return []
    cr = CODE_REVIEW_FEJ.search(szoveg)
    fe = FUGGETLEN_FEJ.search(szoveg)
    if fe:
        if cr and cr.start() < fe.start():
            return []
    elif not glob.glob(os.path.join(gyoker, 'naplok', 'ELLENOR_F%d*.md' % b.szam)) or cr:
        return []
    return ['a jelentés (naplok/F%d_jelentes.md): a nehéz kör (`teljes` szint) független ellenőrzése előtt „Code-review” szakasz '
            'kell (`/code-review high` a PR-on, minden lelet javítva vagy egy sor indokkal elvetve; MUNKAMENET „Az ellenőrzés '
            'lépései” 6.)' % b.szam]


def ellenoriz(briefek, gyoker=REPO):
    """Hibak listaja: (fajl, uzenet)."""
    hibak = []
    szamok = {}
    for b in briefek:
        for h in b.hibak:
            hibak.append((b.fajl, h))
        fej = b.fej
        if not fej:
            continue
        tipus = fej.get('tipus')
        if tipus not in TIPUSOK:
            hibak.append((b.fajl, 'tipus érvénytelen: %r' % tipus))
            continue
        for k in KOTELEZO[tipus]:
            if k not in fej or fej[k] == '':
                hibak.append((b.fajl, 'hiányzó kötelező mező: %s' % k))
        if fej.get('allapot') not in ALLAPOTOK and 'allapot' in fej:
            hibak.append((b.fajl, 'allapot érvénytelen: %r' % fej['allapot']))
        if tipus == 'feladat' and 'fazis' in fej and fej['fazis'] not in FAZISOK:
            hibak.append((b.fajl, 'fazis érvénytelen: %r' % fej['fazis']))
        if tipus == 'archiv' and fej.get('allapot') not in (None, 'lezarva'):
            hibak.append((b.fajl, 'archív brief állapota csak `lezarva` lehet'))
        if tipus in ('dontes', 'archiv') and 'feladat' in fej:
            hibak.append((b.fajl, '%s típusú briefnek nincs száma' % tipus))
        modell = fej.get('modell')
        if modell is not None and modell not in MODELLEK and not modell.startswith('külső:'):
            hibak.append((b.fajl, 'modell érvénytelen: %r' % modell))
        rm = regi_modell(b.torzs)
        if rm is not None and modell is not None and rm != modell.lower():
            hibak.append((b.fajl, 'a `modell` (%s) nem egyezik a régi `Modell:` sorral (%s)'
                          % (modell, rm)))
        if fej.get('munka') not in (None,) + MUNKAK:
            hibak.append((b.fajl, 'munka: adat | ertelmezo | folyamat'))
        if 'sav' in fej and fej['sav'] not in SAVOK:
            hibak.append((b.fajl, 'sav: %s (kapott: %r)' % (' | '.join(SAVOK), fej['sav'])))
        elif ('sav' not in fej and tipus in ('feladat', 'naplozas', 'felmeres')
                and fej.get('feladat') not in SAV_ATMENET_KIVETEL):
            hibak.append((b.fajl, 'hiányzó kötelező mező: sav (%s)' % ' | '.join(SAVOK)))
        if tipus == 'felmeres':
            for ut in fej.get('ir', []):
                if ut.startswith(('eszkozok/', '.github/', '.claude/')) or ut.endswith('.py'):
                    hibak.append((b.fajl, 'felmeres típusú brief kódot nem ír (ir: %s); a kimenete döntés vagy brief-javaslat' % ut))
        if (tipus in ('feladat', 'naplozas', 'felmeres') and b.szam is not None
                and b.szam > ALAP_KUSZOB):
            if not fej.get('alap'):
                hibak.append((b.fajl, 'hiányzó kötelező mező: alap (a kiinduló commit, címke vagy `PR #<n> merge-e után`)'))
            elif not ALAP_MINTA.match(fej['alap']):
                hibak.append((b.fajl, 'alap: commit-hash, címke vagy `PR #<n> merge-e után` (kapott: %r)' % fej['alap']))
        if (tipus in ('feladat', 'naplozas', 'felmeres') and b.szam is not None
                and b.szam > MERCE_VAKFOLT_KUSZOB):
            vh = merce_vakfolt_hiba(fej.get('merce_vakfolt'))
            if vh:
                hibak.append((b.fajl, vh))
            sh = szerkeszto_szava_hiba(fej.get('szerkeszto_szava'))
            if sh:
                hibak.append((b.fajl, sh))
        if fej.get('szerkeszto_szava'):
            for uzenet in szerkeszto_szava_naplohibak(b, gyoker):
                hibak.append((b.fajl, uzenet))
        for uzenet in kovetelmeny_nyomvonal_hibak(b, gyoker):
            hibak.append((b.fajl, uzenet))
        for uzenet in code_review_hibak(b, gyoker):
            hibak.append((b.fajl, uzenet))
        for azon in fej.get('lezar', []):
            if not LEZAR_AZON.match(azon):
                hibak.append((b.fajl, 'lezar: N-tétel azonosítók (`N12` vagy `N-F219a`), kapott: %r' % azon))
        for uzenet in kontextus_hibak(b):
            hibak.append((b.fajl, uzenet))
        mh = munka_hiany_uzenet(b)
        if mh and mh[0] == 'hiba':
            hibak.append((b.fajl, mh[1]))
        if fej.get('helyi_gep') not in (None, 'igen', 'nem'):
            hibak.append((b.fajl, 'helyi_gep: igen | nem'))
        for mid in fej.get('motivum_kesz', []):  # DT-F123n: csak a brief által írt motívum lehet kész
            if 'motivumok/%s.md' % mid not in fej.get('ir', []):
                hibak.append((b.fajl, 'motivum_kesz: %s nincs az `ir`-ben (motivumok/%s.md)' % (mid, mid)))
        m = re.match(r'^F(\d{2,})_', b.fajl)
        if m:
            if b.szam is None:
                hibak.append((b.fajl, 'F<nn>_ nevű fájl, de nincs `feladat` mező'))
            elif int(m.group(1)) != b.szam:
                hibak.append((b.fajl, 'a fájlnév száma (%s) nem egyezik a `feladat` mezővel (%s)'
                              % (m.group(1), b.szam)))
        elif b.szam is not None:
            hibak.append((b.fajl, 'számozott brief neve F<nn>_…_BRIEF.md kell legyen'))
        if b.szam is not None:
            szamok.setdefault(b.szam, []).append(b.fajl)
        forras = fej.get('forras')
        if forras:
            fajl = forras.split('#')[0]
            if not os.path.exists(os.path.join(gyoker, fajl)):
                hibak.append((b.fajl, 'a `forras` fájl nem létezik: %s' % fajl))
    for szam, fajlok in sorted(szamok.items()):
        if len(fajlok) > 1:
            hibak.append((', '.join(fajlok), 'kettőzött feladatszám: %d' % szam))
    hibak += terv_mutato_hibak(briefek, gyoker)
    hibak += javaslat_mutato_hibak(briefek, gyoker)
    ismert = set(szamok)
    for b in briefek:
        for k in ('fugg', 'nem_fugg'):
            for n in b.fej.get(k, []):
                if n not in ismert:
                    hibak.append((b.fajl, '%s: nincs ilyen feladat: %d' % (k, n)))
    if not hibak:
        for k in fugg_korok(briefek, main_allapotok(gyoker)):
            hibak.append(('feladatok', 'függési kör (a döntés a felhasználóé): %s'
                          % ' ↔ '.join('#%d' % x for x in k)))
    return hibak


# ---------------------------------------------------------------------------
# F32 (KONTEXTUS): munka-fajta, csomagolhatosag, motivum-olvasas
# ---------------------------------------------------------------------------

# motivumfajlt iro `ir`-bejegyzes: ezek az elotagok (MUNKAMENET.md, Kontextus-orzes).
# A `lexikon/` nincs koztuk (DT28, 2026.10.05): generalt kimenet, kezzel nem irhato,
# ezert az ujrageneralasa nem motivumot iro munka (a #36 `munka: adat`-tal fut).
MOTIVUM_IR_ELOTAGOK = ('motivumok/', 'tematikus_lezart/', 'genezis/')
# a motivum-azonositot a fajlnev elejerol olvassuk (a genezis/ nem ID-s nevu).
# A `lexikon/[ID]*` itt marad: a K3.2 (olvas-ellenorzes) nem a motivumot iras, hanem az
# adatfugges miatt keri a tanulmanyt es a naplot -- a render azokbol olvas (RENDER_BRIEF G1/G4).
MOTIVUM_ID_ELOTAGOK = ('motivumok/', 'tematikus_lezart/', 'lexikon/')
MOTIVUM_ID = re.compile(r'^([A-Z]+-\d+)')
# K1/3: a motivum tanulmanya es kereszthivatkozas-naploja (mintafajlnevek az illesztesre)
TANULMANY_MINTA = 'tematikus_lezart/%s_tematikus.md'
NAPLO_MINTA = 'tematikus_lezart/naplok/%s_kereszthivatkozas_naplo.md'


def motivumot_ir(b):
    """F32: az `ir` motivumfajlt (motivumok/, tematikus_lezart/, genezis/) tartalmaz; a lexikon/ nem az (DT28)."""
    return any(_norm(u).startswith(MOTIVUM_IR_ELOTAGOK) for u in b.fej.get('ir', []))


def motivum_idk(b):
    """Az `ir`-ben nevesitett motivum-azonositok (pl. TEREMT-002); konyvtar/glob ID nelkul kimarad."""
    idk = set()
    for u in b.fej.get('ir', []):
        u = _norm(u)
        if u.startswith(MOTIVUM_ID_ELOTAGOK):
            m = MOTIVUM_ID.match(os.path.basename(u))
            if m:
                idk.add(m.group(1))
    return sorted(idk)


def kontextus_hibak(b):
    """K3.2 / E18: motivum-ID-t iro feladat `olvas`-ahol hianyzik a tanulmany vagy a naplo.
    Uzenetek listaja (a hianyzo fajl nevevel)."""
    hibak = []
    olvas = b.fej.get('olvas', [])
    for azon in motivum_idk(b):
        for cimke, minta in (('tematikus tanulmány', TANULMANY_MINTA),
                             ('kereszthivatkozás-napló', NAPLO_MINTA)):
            mintafajl = minta % azon
            if not any(utvonal_egyezik(u, mintafajl) for u in olvas):
                hibak.append('%s motívumot ír (`ir`), de az `olvas`-ból hiányzik a %s: %s*'
                             % (azon, cimke, mintafajl.split(azon)[0] + azon))
    return hibak


# F32 (1. eltérés, felhasználó 2026.10.04; az előzmény-kivétel DT-F32c, 🟢 1. opció): a `munka` nélküli, motívumfájlt író brief E18 fejléchiba.
# A 2026.10.04-i main-en három ilyen brief volt (F09, F35, F36); ezek nem törhetik el a CI-t, ezért
# FIGYELEM-szintűek (az F35 lezárt, azt nem jelezzük). Új brief nem kerülhet ebbe a körbe.
# A FIGYELEM nem enged futást: a `jeloltek` a mező kitöltéséig kihagyja őket (DT-F32c).
# A 36 kikerült (DT28): az `ir`-je csak `lexikon/`-t ír, ami nem motívumfájl; a briefje `munka: adat`.
# A 9 kikerült (2026.10.06): a briefje `munka: adat`, az S2.6 leválasztva.
MUNKA_ELOZMENY = (35,)


def munka_hianyzik(b):
    """F32: feladat-típusú brief motívumfájlt ír, de nincs `munka` mezője."""
    return (b.fej.get('tipus') == 'feladat' and b.fej.get('munka') is None
            and motivumot_ir(b))


def munka_hiany_uzenet(b):
    """(szint, uzenet) vagy None: `hiba` az új, `figyelem` az előzmény-briefre; lezárt briefre None."""
    if not munka_hianyzik(b) or b.allapot == 'lezarva':
        return None
    uzenet = ('E18: hiányzó `munka` mező motívumfájlt író briefben (`ir`): '
              'adat | ertelmezo | folyamat — kitöltésig nem csomagolható, és nem ajánlható futtathatónak')
    if b.szam in MUNKA_ELOZMENY:
        return ('figyelem', uzenet + ' (előzmény-brief: nem hiba, de a következő menet előtt töltendő)')
    return ('hiba', uzenet)


def csomag_hiba(b):
    """K3.1: None, ha a feladat csomagolhato; kulonben az ok."""
    munka = b.fej.get('munka')
    ir_motivum = motivumot_ir(b)
    if munka == 'ertelmezo':
        return '`munka: ertelmezo` — az értelmező munka egy kézben készül, nem kerül csomagba'
    if munka == 'folyamat' and ir_motivum:
        return '`munka: folyamat`, de motívumfájlt ír (`ir`) — `ertelmezo`-ként kezelendő'
    if munka is None and ir_motivum:
        return 'hiányzó `munka` mező motívumfájlt író briefben — töltsd ki, addig nem csomagolható'
    return None


# ---------------------------------------------------------------------------
# main-allapot (git)
# ---------------------------------------------------------------------------

def _git(gyoker, *args):
    p = subprocess.run(('git',) + args, cwd=gyoker, stdout=subprocess.PIPE,
                       stderr=subprocess.PIPE)
    if p.returncode != 0:
        return None
    return p.stdout.decode('utf-8', 'replace')


def main_ref(gyoker=REPO):
    for ref in ('origin/main', 'main'):
        if _git(gyoker, 'rev-parse', '--verify', '-q', ref) is not None:
            return ref
    return None


def main_allapotok(gyoker=REPO, ref=None):
    """{feladat: allapot} a `ref` (alapertelmezett: origin/main) fejleceibol."""
    ref = ref or main_ref(gyoker)
    if not ref:
        return {}
    lista = _git(gyoker, 'ls-tree', '--name-only', ref)
    if lista is None:
        return {}
    eredmeny = {}
    for nev in lista.split('\n'):
        if not nev.endswith('_BRIEF.md'):
            continue
        szoveg = _git(gyoker, 'show', '%s:%s' % (ref, nev))
        if szoveg is None:
            continue
        fej, _, _ = fejlec_elemez(szoveg)
        if 'feladat' in fej and 'allapot' in fej:
            eredmeny[fej['feladat']] = fej['allapot']
    return eredmeny


def statusz(b, main_all):
    """'kesz' (a main-en lezarva), 'pr' (lezarva, de a main-en meg nem), vagy az allapot.

    Ha a main-nek nincs fejlece a feladatrol (torteneti brief, az atallas
    menete), a lezarva allapot keszkent szamit."""
    if b.allapot != 'lezarva':
        return b.allapot
    if b.szam in main_all and main_all[b.szam] != 'lezarva':
        return 'pr'
    return 'kesz'


# ---------------------------------------------------------------------------
# fuggesek
# ---------------------------------------------------------------------------

def _norm(u):
    u = u.replace('\\', '/')
    return u[2:] if u.startswith('./') else u


def utvonal_egyezik(a, b):
    """4.1: azonos; az egyik konyvtar (`/`-re vegzodik) es a masik alatta van; glob illeszkedik."""
    a, b = _norm(a), _norm(b)
    if a == b:
        return True
    if a.endswith('/') and b.startswith(a):
        return True
    if b.endswith('/') and a.startswith(b):
        return True
    if any(c in a for c in '*?[') and fnmatch.fnmatchcase(b, a):
        return True
    if any(c in b for c in '*?[') and fnmatch.fnmatchcase(a, b):
        return True
    return False


def _kod_elotag(b):
    kod = b.fej.get('kod', '')
    return kod.split()[0].upper() if kod.split() else None


def _kozos(b, ut):
    """4.4: kozos koordinacios fajl vagy a feladat sajat fajlja."""
    ut = _norm(ut)
    if ut in KOZOS_FAJLOK or ut == b.fajl or fnmatch.fnmatch(ut, 'dontesek/uj/*') or fnmatch.fnmatch(ut, 'nyitott/uj/*'):
        return True
    if ut.startswith('naplok/'):
        nev = os.path.basename(ut).upper()
        elotagok = []
        if b.szam is not None:
            elotagok.append('F%02d_' % b.szam)
        kod = _kod_elotag(b)
        if kod:
            elotagok.append(kod + '_')
        if any(nev.startswith(e) for e in elotagok):
            return True
    return False


def _szurt(b, kulcs):
    return [u for u in b.fej.get(kulcs, []) if not _kozos(b, u)]


def kontextus_olvas(ut):
    """DT-F39g: tag kontextus-olvasas (konyvtar-prefix, CLAUDE.md, ...): nem ad sorrendet."""
    ut = _norm(ut)
    return ut.endswith('/') or ut in KONTEXTUS_OLVAS


def _olvas_szurt(b):
    return [u for u in _szurt(b, 'olvas') if not kontextus_olvas(u)]


def _helyettesito(ut):
    return _norm(ut) in HELYETTESITO_IR


def _ir_szurt(b, utkozeshez=False):
    """Az `ir` utvonalai a kapcsolatokhoz; a helyettesito minta kimarad; ir-ir
    utkozesnel a menetenkent egyedi naplok (UTKOZES_KIVETEL) is."""
    ki = []
    for u in _szurt(b, 'ir'):
        if _helyettesito(u):
            continue
        if utkozeshez and any(fnmatch.fnmatchcase(_norm(u), m) for m in UTKOZES_KIVETEL):
            continue
        ki.append(u)
    return ki


def _elso_egyezes(lista_a, lista_b):
    for x in lista_a:
        for y in lista_b:
            if utvonal_egyezik(x, y):
                return y if not any(c in y for c in '*?[') else x
    return None


def _nem_ad_kapcsolatot(a, b):
    """DT-F39d: a halasztott, brief nelkuli es 2. fazisu `b` nem ad levezetett
    kapcsolatot 1. fazisu `a`-nak."""
    if a.fej.get('fazis') != '1':
        return False
    return (b.allapot == 'brief_kell'
            or b.fej.get('kovetkezo', '').lower().startswith('halasztva')
            or b.fej.get('fazis') == '2')


def _szamol(briefek, main_all=None):
    main_all = main_all or {}
    szamozottak = [b for b in briefek if b.szam is not None]
    by_szam = {b.szam: b for b in szamozottak}
    fugg = {}
    explicit = set()
    for a in szamozottak:
        if statusz(a, main_all) == 'kesz':
            continue
        belso = {}
        nem = set(a.fej.get('nem_fugg', []))
        olv = _olvas_szurt(a)
        for b in szamozottak:
            if b is a or b.szam in nem:
                continue
            if statusz(b, main_all) == 'kesz' or _nem_ad_kapcsolatot(a, b):
                continue
            f = _elso_egyezes(olv, _ir_szurt(b))
            if f:
                belso[b.szam] = ('levezetett', f)
        for n in a.fej.get('fugg', []):
            if n in by_szam and n not in nem:
                explicit.add((a.szam, n))
                if n not in belso:
                    belso[n] = ('kezi', 'kezi')
        fugg[a.szam] = belso

    # kolcsonos levezetett fugges = kizaras (DT-F39g)
    kolcsonos = []
    for a in sorted(fugg):
        for b in sorted(fugg[a]):
            if (b > a and fugg[a][b][0] == 'levezetett' and a in fugg.get(b, {})
                    and fugg[b][a][0] == 'levezetett'
                    and (a, b) not in explicit and (b, a) not in explicit):
                kolcsonos.append((a, b, fugg[a][b][1]))
    teljes = {a: dict(fugg[a]) for a in fugg}   # a kolcsonos elekkel egyutt (korkereseshez)
    for a, b, f in kolcsonos:
        del fugg[a][b]
        del fugg[b][a]

    utkozesek = []
    aktiv = [b for b in szamozottak if statusz(b, main_all) != 'kesz']
    for i, a in enumerate(aktiv):
        for b in aktiv[i + 1:]:
            if _nem_ad_kapcsolatot(a, b) or _nem_ad_kapcsolatot(b, a):
                continue
            f = _elso_egyezes(_ir_szurt(a, True), _ir_szurt(b, True))
            if f:
                utkozesek.append((a.szam, b.szam, f))
    for a, b, f in kolcsonos:
        if not any(x == a and y == b for x, y, _ in utkozesek):
            utkozesek.append((a, b, f))
    utkozesek.sort()

    regiek = []
    for b in aktiv:
        hiany = []
        if 'ir' not in b.fej:
            hiany.append('ir')
        if 'olvas' not in b.fej:
            hiany.append('olvas')
        if hiany:
            regiek.append((b.szam, hiany))

    sorrend = []
    for a, b, f in utkozesek:
        if b in fugg.get(a, {}):
            sorrend.append((b, a, 'függésből'))
        elif a in fugg.get(b, {}):
            sorrend.append((a, b, 'függésből'))
        else:
            sorrend.append((min(a, b), max(a, b), 'számból (a kisebb sorszám előre)'))
    return fugg, utkozesek, regiek, sorrend, kolcsonos, teljes


def fuggesek(briefek, main_all=None):
    """(fuggesek, kizarasok, regiek, sorrend).

    fuggesek: {A: {B: (fajta, forras)}}, fajta = levezetett (iras-olvasas, `*`)
    vagy kezi. kizarasok (`utkozesek`): (A, B, fajl) -- kolcsonos kizaras (`×`),
    nem sorrend: nem futhat egyszerre, de barmelyik mehet elobb."""
    return _szamol(briefek, main_all)[:4]


def kolcsonos_fuggesek(briefek, main_all=None):
    return _szamol(briefek, main_all)[4]


def fugg_korok(briefek, main_all=None):
    """A hibas koroket adja: a kolcsonos (kizarassa alakitott) parok kivetelevel minden
    1-nel nagyobb kor, a kolcsonos elekkel egyutt szamolva (A↔B, A→C, C→B is kor)."""
    _, _, _, _, kolcsonos, teljes = _szamol(briefek, main_all)
    koles = set()
    for a, b, _ in kolcsonos:
        koles.add((a, b))
        koles.add((b, a))
    hibas = []
    for k in korok(teljes):
        # a tiszta kolcsonos elekbol allo komponens (par, lanc, csillag) nem kor
        if any((a, b) not in koles for a in k for b in teljes.get(a, {}) if b in k):
            hibas.append(k)
    return hibas


def korok(fugg):
    """A fuggesi graf (levezetett + kezi) 1-nel nagyobb erosen osszefuggo komponensei."""
    g = {a: set(fugg[a]) for a in fugg}
    idx, low, verem, vanon, eredmeny, szamlalo = {}, {}, [], set(), [], [0]

    def be(v):
        idx[v] = low[v] = szamlalo[0]
        szamlalo[0] += 1
        verem.append(v)
        vanon.add(v)
        for w in g.get(v, ()):
            if w not in g:
                continue
            if w not in idx:
                be(w)
                low[v] = min(low[v], low[w])
            elif w in vanon:
                low[v] = min(low[v], idx[w])
        if low[v] == idx[v]:
            komp = []
            while True:
                w = verem.pop()
                vanon.discard(w)
                komp.append(w)
                if w == v:
                    break
            if len(komp) > 1:
                eredmeny.append(sorted(komp))

    for v in sorted(g):
        if v not in idx:
            be(v)
    return sorted(eredmeny)


def figyelmeztetesek(briefek, main_all=None):
    """[(fajl, uzenet)]: nem hiba, de javitando (DT-F39c, DT-F39d)."""
    main_all = main_all or {}
    by_szam = {b.szam: b for b in briefek if b.szam is not None}
    ki = []
    for b in briefek:
        if b.szam is None or statusz(b, main_all) == 'kesz':
            continue
        mh = munka_hiany_uzenet(b)
        if mh and mh[0] == 'figyelem':
            ki.append((b.fajl, mh[1]))
        for u in b.fej.get('ir', []):
            if _helyettesito(u):
                ki.append((b.fajl, 'az `ir` helyettesítő mintát tartalmaz (%s): adj meg konkrét fájlt'
                           % u))
        if b.fej.get('fazis') == '1':
            for n in b.fej.get('fugg', []):
                c = by_szam.get(n)
                if c is not None and c.fej.get('fazis') == '2' and statusz(c, main_all) != 'kesz':
                    ki.append((b.fajl, 'az 1. fázisú feladat explicit függése 2. fázisúra (#%d): '
                               'a D1 szerint a render nem tarthatja vissza az adatréteget' % n))
    return ki


def _kov_szoveg(b):
    """A `kovetkezo` erteke a koruli idezojelek nelkul (a fejlec-elemzo nem veszi le)."""
    k = b.fej.get('kovetkezo', '').strip()
    if len(k) >= 2 and k[0] == k[-1] and k[0] in ('"', "'"):
        k = k[1:-1].strip()
    return k


def felbemaradt(b):
    """F49: `fut` allapot, `kovetkezo` = `Folytatás:` -- felbemaradt, folytathato feladat."""
    return b.allapot == 'fut' and _kov_szoveg(b).startswith(FOLYTATAS_ELOTAG)


def var_rad(b):
    """F49: `fut` / `megallt` allapot, `kovetkezo` = `Te:` -- a felhasznalora var."""
    return (b.allapot in ('fut', 'megallt')
            and _kov_szoveg(b).startswith(VAR_RAD_ELOTAG))


def jeloltek(briefek, main_all=None, fazis='1'):
    """{szam: None | ok}: a `fazis` feladatai (alapertelmezes: 1. fazis); None = jelolt,
    kulonben a kihagyas oka.

    Jelolt: nem_indult / dontesre_var, vagy felbemaradt (`fut` + `Folytatás:`, F49); a
    `kovetkezo` nem `Te:` es nem `halasztva`, nincs helyi gep, minden fuggese kesz, es
    nincs FUTO (▶, a felbemaradt nem szamit futonak) kizar-parja."""
    main_all = main_all or {}
    fugg, utk, _, _, _, _ = _szamol(briefek, main_all)
    by_szam = {b.szam: b for b in briefek if b.szam is not None}
    eredmeny = {}
    for b in sorted(by_szam.values(), key=lambda x: x.szam):
        if b.fej.get('tipus') != 'feladat' or b.fej.get('fazis') != fazis:
            continue
        if statusz(b, main_all) == 'kesz':
            continue
        kov = _kov_szoveg(b)
        ok = None
        if var_rad(b):
            ok = 'a következő lépés a felhasználóé (Te:)'
        elif b.allapot not in ('nem_indult', 'dontesre_var') and not felbemaradt(b):
            ok = 'állapot: %s' % b.allapot
        elif kov.startswith(VAR_RAD_ELOTAG):
            ok = 'a következő lépés a felhasználóé (Te:)'
        elif kov.lower().startswith('halasztva'):
            ok = 'halasztva'
        elif b.fej.get('helyi_gep') == 'igen':
            ok = 'helyi gép kell'
        elif munka_hianyzik(b):
            ok = 'hiányzó `munka` mező (E18, DT-F32c): kitöltésig nem futtatható'
        else:
            var = sorted(n for n in fugg.get(b.szam, {})
                         if n in by_szam and statusz(by_szam[n], main_all) != 'kesz')
            if var:
                ok = 'vár: ' + ', '.join('#%d' % n for n in var)
            else:
                futo = sorted((y if x == b.szam else x) for x, y, _ in utk
                              if b.szam in (x, y)
                              and by_szam[y if x == b.szam else x].allapot == 'fut'
                              and not felbemaradt(by_szam[y if x == b.szam else x])
                              and statusz(by_szam[y if x == b.szam else x], main_all) != 'kesz')
                if futo:
                    ok = 'kizár (futó): ' + ', '.join('#%d' % n for n in futo)
        eredmeny[b.szam] = ok
    return eredmeny


def alternativak(briefek, main_all=None):
    """A `fazis: folyamat` feladatok ugyanazzal a szaballyal, mint a `jeloltek`: a
    /kovetkezo ezeket csak alternativakent ajanlja (kovetkezo.md), de a kihagyas okat
    is gep adja, nem a futtato modell kezi atnezese. Csomagba nem kerulnek."""
    return jeloltek(briefek, main_all, fazis='folyamat')


def csomag(briefek, main_all=None, legfeljebb=5):
    """A jeloltekbol csomag: a felbemaradt (FOLYTATAS, D1) elore, utana a kisebb sorszam;
    kizar-par nem kerul egy csomagba, a csomag tagja nem fugg a csomag masik tagjatol;
    `ir` nelkuli (regi) csak egyedul."""
    main_all = main_all or {}
    fugg, utk, regiek, _, _, _ = _szamol(briefek, main_all)
    regi = set(n for n, _ in regiek)
    kizar = set()
    for a, b, _ in utk:
        kizar.add((a, b))
        kizar.add((b, a))
    tagok = []
    by_szam = {b.szam: b for b in briefek if b.szam is not None}
    sor = sorted(jeloltek(briefek, main_all).items(),
                 key=lambda x: (not felbemaradt(by_szam[x[0]]), x[0]))
    for n, ok in sor:
        if ok is not None:
            continue
        if any((n, t) in kizar or t in fugg.get(n, {}) or n in fugg.get(t, {}) for t in tagok):
            continue
        if n in regi and tagok:
            continue
        tagok.append(n)
        if len(tagok) >= legfeljebb or n in regi:
            break
    return tagok


def fuggesek_szoveg(briefek, main_all=None):
    fugg, utkozesek, regiek, sorrend, kolcsonos, _ = _szamol(briefek, main_all)
    sorok = ['# típus\tfeladat\tmásik\tforrás']
    for a in sorted(fugg):
        for b in sorted(fugg[a]):
            fajta, forras = fugg[a][b]
            sorok.append('FUGGES\t%d\t%d\t%s%s' % (a, b, forras,
                                                    '*' if fajta == 'levezetett' else ''))
    for a, b, f in utkozesek:
        sorok.append('KIZAR\t%d\t%d\t%s\t×' % (a, b, f))
    for a, b, f in kolcsonos:
        sorok.append('FIGYELEM\t%d\t%d\tkölcsönös függés: #%d ↔ #%d, fájl: %s' % (a, b, a, b, f))
    for a, b, ok in sorrend:
        sorok.append('SORREND\t%d\t%d\t%s' % (a, b, ok))
    for k in fugg_korok(briefek, main_all):
        sorok.append('KOR\t%s\t-\tfüggési kör' % ' '.join(str(x) for x in k))
    for a, hiany in regiek:
        sorok.append('REGI\t%d\t-\t%s hiányzik' % (a, ', '.join(hiany)))
    for b in briefek:
        for uzenet in kontextus_hibak(b):
            sorok.append('OLVAS_HIANY\t%s\t-\t%s' % (b.szam if b.szam is not None else b.fajl, uzenet))
        mh = munka_hiany_uzenet(b)
        if mh:
            sorok.append('%s	%s	-	%s' % ('MUNKA_HIANY' if mh[0] == 'hiba' else 'FIGYELEM',
                                              b.szam if b.szam is not None else b.fajl, mh[1]))
    return '\n'.join(sorok) + '\n'


# ---------------------------------------------------------------------------
# generalas
# ---------------------------------------------------------------------------

def _cella(s):
    return str(s).replace('|', '\\|').replace('\n', ' ').strip()


def _fugg_cella(b, fugg, by_szam, main_all):
    jelek = {}
    for n, (fajta, _) in fugg.get(b.szam, {}).items():
        jelek[n] = '#%d*' % n if fajta == 'levezetett' else '#%d' % n
    for n in b.fej.get('fugg', []):
        if n in by_szam and n not in b.fej.get('nem_fugg', []):
            if statusz(by_szam[n], main_all) == 'kesz':
                jelek[n] = '#%d (kész)' % n
    if not jelek:
        return '—'
    return ', '.join(jelek[n] for n in sorted(jelek))


def _hol(b):
    return '`%s`' % b.fej['forras'] if 'forras' in b.fej else '`%s`' % b.fajl


def _allapot_cella(b, main_all):
    st = statusz(b, main_all)
    if st == 'pr':
        return '🔀 PR-ben'
    return ALLAPOT_JEL[st]


def _tabla(briefek, fugg, by_szam, main_all, fejlec):
    """Savonkent csoportositott tablak (SAVOK sorrendje, majd a sav nelkuliek); egy tabla, ha csak egy sav van."""
    if not briefek:
        return '*(nincs nyitott feladat)*'
    csoportok = [(s, [b for b in briefek if b.fej.get('sav') == s]) for s in SAVOK]
    csoportok.append(('(sáv nélkül)', [b for b in briefek if b.fej.get('sav') not in SAVOK]))
    csoportok = [(s, bs) for s, bs in csoportok if bs]
    blokkok_ = []
    for sav, tagok in csoportok:
        sorok = []
        if len(csoportok) > 1:
            sorok += ['**%s**' % sav, '']
        sorok += ['| # | Feladat | Mit ad, ha kész | Állapot | Függ ettől | %s | Hol |' % fejlec,
                  '|---|---|---|---|---|---|---|']
        for b in sorted(tagok, key=lambda x: x.szam):
            cim = b.fej['cim'] + (' (%s)' % b.fej['kod'] if 'kod' in b.fej else '')
            sorok.append('| %d | %s | %s | %s | %s | %s | %s |' % (
                b.szam, _cella(cim), _cella(b.fej['ad']), _allapot_cella(b, main_all),
                _cella(_fugg_cella(b, fugg, by_szam, main_all)),
                _cella(b.fej['kovetkezo']), _hol(b)))
        blokkok_.append('\n'.join(sorok))
    return '\n\n'.join(blokkok_)


def _merge_info(gyoker, b):
    """(rovid_hash, datum) az `allapot: lezarva` fejlecsor bekerulesenek first-parent MERGE-commitjabol."""
    ki = _git(gyoker, 'log', '--first-parent', '--merges', '-G', '^allapot: lezarva$',
              '--format=%h %cs', '--', b.fajl)
    if not ki or not ki.strip():
        return None, None
    utolso = ki.strip().split('\n')[-1].split()
    return utolso[0], utolso[1]


def _osszegzes_datum(szoveg, ma):
    """A `lezarva_osszegzes` elso `HH.NN` alaku, zarojelben allo datuma (a korabban, kezzel
    vezetett tetelek merge-datuma); a `git log` az atallas merge-datumat adna. None, ha nincs."""
    m = re.search(r'\((?:[^()]*, )?(\d{2})\.(\d{2})\)', szoveg)
    if not m:
        return None
    try:
        d = date(ma.year, int(m.group(1)), int(m.group(2)))
    except ValueError:
        return None
    if d > ma:
        d = date(ma.year - 1, d.month, d.day)
    return d


def blokkok(briefek, gyoker=REPO, ma=None, main_all=None):
    """{cel: szoveg} a generalt blokkok tartalma."""
    ma = ma or date.today()
    if main_all is None:
        main_all = main_allapotok(gyoker)
    szamozottak = [b for b in briefek if b.szam is not None and b.fej]
    by_szam = {b.szam: b for b in szamozottak}
    fugg, _, _, _ = fuggesek(briefek, main_all)
    nyitott = [b for b in szamozottak
               if b.fej.get('tipus') == 'feladat' and statusz(b, main_all) != 'kesz']

    def fazis(f):
        return [b for b in nyitott if b.fej.get('fazis') == f]

    kimenet = {
        'fazis1': _tabla(fazis('1'), fugg, by_szam, main_all, 'Következő lépés'),
        'fazis2': _tabla(fazis('2'), fugg, by_szam, main_all, 'Megjegyzés'),
        'folyamat': _tabla(fazis('folyamat'), fugg, by_szam, main_all, 'Következő lépés'),
    }
    napl = [b for b in szamozottak if b.fej.get('tipus') == 'naplozas'
            and statusz(b, main_all) != 'kesz']
    kimenet['naplozas'] = '\n'.join(
        '- #%d %s — %s — %s (`%s`)' % (b.szam, b.fej['cim'], _allapot_cella(b, main_all),
                                      b.fej['kovetkezo'], b.fajl)
        for b in sorted(napl, key=lambda x: x.szam)) or '*(nincs nyitott naplózás)*'

    keszek = []
    for b in szamozottak:
        if b.fej.get('tipus') not in ('feladat', 'naplozas', 'felmeres'):
            continue
        if statusz(b, main_all) != 'kesz':
            continue
        h, d = _merge_info(gyoker, b)
        szoveg_datum = _osszegzes_datum(b.fej.get('lezarva_osszegzes', ''), ma)
        if szoveg_datum:
            datum = szoveg_datum
        elif d:
            datum = datetime.strptime(d, '%Y-%m-%d').date()
        else:
            datum = ma
        if ma - datum > timedelta(days=KESZ_NAPOK):
            continue
        szoveg = b.fej.get('lezarva_osszegzes', '').strip()
        if not szoveg:
            szoveg = b.fej['ad']
        if h and 'merge' not in szoveg:
            szoveg += ' (merge `%s`, %s)' % (h, d)
        jel = '#%d' % b.szam + (', %s' % b.fej['kod'] if 'kod' in b.fej else '')
        keszek.append((datum, b.szam, '- %s (%s): %s' % (b.fej['cim'], jel, szoveg)))
    keszek.sort(key=lambda x: (x[0], x[1]), reverse=True)
    kimenet['kesz'] = '\n'.join(k[2] for k in keszek) or '*(nincs a legutóbbi két hétben)*'
    return kimenet


def blokk_csere(szoveg, cel, tartalom):
    kezd = MARKER_KEZDET % cel
    vege = MARKER_VEGE % cel
    i = szoveg.find(kezd)
    j = szoveg.find(vege)
    if i < 0 or j < 0 or j < i:
        raise ValueError('hiányzó jelölő a FELADATOK.md-ben: %s' % cel)
    return szoveg[:i + len(kezd)] + '\n' + tartalom + '\n' + szoveg[j:]


def generalt_blokkok_kivon(szoveg):
    """{cel: tartalom} a meglevo jelolok kozul; ures, ha nincs jelolo."""
    eredmeny = {}
    for cel in CELOK:
        kezd = MARKER_KEZDET % cel
        vege = MARKER_VEGE % cel
        i = szoveg.find(kezd)
        j = szoveg.find(vege)
        if i >= 0 and j > i:
            eredmeny[cel] = szoveg[i + len(kezd):j]
    return eredmeny


def general(gyoker=REPO, ma=None, szaraz=False, main_all=None):
    """Ujrairja a FELADATOK.md generalt blokkjait. Visszaad: True, ha valtozott."""
    briefek = briefek_beolvas(gyoker)
    hibak = ellenoriz(briefek, gyoker)
    if hibak:
        raise ValueError('a fejlécek érvénytelenek, előbb `ellenoriz`: %s: %s' % hibak[0])
    ut = os.path.join(gyoker, 'FELADATOK.md')
    with open(ut, encoding='utf-8', newline='') as f:
        regi = f.read()
    uj = regi
    for cel, tartalom in blokkok(briefek, gyoker, ma, main_all).items():
        uj = blokk_csere(uj, cel, tartalom)
    if uj != regi and not szaraz:
        with open(ut, 'w', encoding='utf-8', newline='') as f:
            f.write(uj)
    return uj != regi


# ---------------------------------------------------------------------------
# atvetel
# ---------------------------------------------------------------------------

def _allapot_visszafejt(cella):
    c = cella.strip()
    if c.startswith('✅'):
        return 'lezarva'
    if c.startswith('▶'):
        return 'fut'
    if c.startswith('⏸'):
        return 'dontesre_var'
    if c.startswith('⛔'):
        return 'megallt'
    if c.startswith('⬜'):
        return 'brief_kell' if 'brief kell' in c else 'nem_indult'
    if c.startswith(('🔀', '\U0001F50E', '\U0001F50D')):  # a két nagyító a korábbi jel
        return 'lezarva'
    return None


def tabla_sorok(szoveg):
    """{szam: (allapot, kovetkezo)} a FELADATOK.md tablainak `| # | … |` soraibol."""
    eredmeny = {}
    fej_idx = None
    for sor in szoveg.split('\n'):
        if not sor.startswith('|'):
            fej_idx = None
            continue
        cellak = [c.strip() for c in re.split(r'(?<!\\)\|', sor.strip())[1:-1]]
        if cellak and cellak[0] == '#':
            try:
                fej_idx = (cellak.index('Állapot'),
                           next(i for i, c in enumerate(cellak)
                                if c in ('Következő lépés', 'Megjegyzés')))
            except (ValueError, StopIteration):
                fej_idx = None
            continue
        if fej_idx and cellak and re.match(r'^\d+$', cellak[0]) and len(cellak) > max(fej_idx):
            al = _allapot_visszafejt(cellak[fej_idx[0]])
            if al:
                eredmeny[int(cellak[0])] = (al, cellak[fej_idx[1]].replace('\\|', '|'))
    return eredmeny


def _fej_sor_csere(szoveg, kulcs, ertek):
    """A fejlec `kulcs:` sorat cseréli (vagy a fejlec vegere teszi)."""
    sorok = szoveg.split('\n')
    vege = None
    for i in range(1, len(sorok)):
        if sorok[i].strip() == '---':
            vege = i
            break
    for i in range(1, vege):
        if sorok[i].startswith(kulcs + ':'):
            sorok[i] = '%s: %s' % (kulcs, ertek)
            return '\n'.join(sorok)
    sorok.insert(vege, '%s: %s' % (kulcs, ertek))
    return '\n'.join(sorok)


def atvetel(gyoker=REPO, forras=None, szaraz=False):
    """A tabla allapotat es kovetkezo lepeset a fejlecekbe irja. Visszaad: a valtozasok listaja."""
    ut = forras or os.path.join(gyoker, 'FELADATOK.md')
    with open(ut, encoding='utf-8') as f:
        sorok = tabla_sorok(f.read())
    valtozasok = []
    for b in briefek_beolvas(gyoker):
        if b.szam not in sorok or not b.fej:
            continue
        al, kov = sorok[b.szam]
        with open(os.path.join(gyoker, b.fajl), encoding='utf-8', newline='') as f:
            szoveg = f.read()
        uj = szoveg
        crlf = '\r\n' in szoveg
        if crlf:
            uj = uj.replace('\r\n', '\n')
        if b.fej.get('allapot') != al:
            uj = _fej_sor_csere(uj, 'allapot', al)
            valtozasok.append((b.fajl, 'allapot', b.fej.get('allapot'), al))
        if kov and b.fej.get('kovetkezo') != kov:
            uj = _fej_sor_csere(uj, 'kovetkezo', kov)
            valtozasok.append((b.fajl, 'kovetkezo', b.fej.get('kovetkezo'), kov))
        if crlf:
            uj = uj.replace('\n', '\r\n')
        if uj != szoveg and not szaraz:
            with open(os.path.join(gyoker, b.fajl), 'w', encoding='utf-8', newline='') as f:
                f.write(uj)
    return valtozasok


# ---------------------------------------------------------------------------
# kovetkezo szam, PR-ellenorzes
# ---------------------------------------------------------------------------

def kovetkezo_szam(briefek):
    hasznalt = [b.szam for b in briefek if b.szam is not None]
    for b in briefek:
        m = re.match(r'^F(\d{2,})_', b.fajl)
        if m:
            hasznalt.append(int(m.group(1)))
    return (max(hasznalt) if hasznalt else 0) + 1


# F201 (DT-F201b): a parhuzamos agak ne kapjanak azonos F-szamot (#688 es #689 is F196 lett).
# Ket vedelem, mindketto a tavoli oldalt latja:
#   (1) a tavoli agak gyokerebeli `F<nn>_*` fajljai (a mar pusholt, de meg nem mergelt briefek);
#   (2) a foglalas: az `origin` `foglalas/F<nn>` agai. A foglalas atomi (a push csak akkor sikerul, ha
#       az ag meg nincs: --force-with-lease az ures vart ertekkel), igy ket egyidejű kero nem kaphatja
#       ugyanazt a szamot, meg ha az egyik meg nem pusholt semmit. A foglalo ag commitja a main csucsa
#       fole epul, uzenete: `F<nn> foglalas: <agnev>`. A szamkiosztas Action torli a foglalast, ha a
#       szamnak mar van briefje a main-en (eszkozok/foglalas_takarit.py).
FOGLALAS_ELOTAG = 'foglalas/F'
_TAVOLI_BRIEF = re.compile(r'^F(\d{2,})_')


def _git_tavoli(gyoker, *args, check=True):
    p = subprocess.run(['git'] + list(args), cwd=gyoker, capture_output=True)
    if check and p.returncode != 0:
        raise RuntimeError('git %s: %s' % (' '.join(args), p.stderr.decode('utf-8', 'replace').strip()))
    return p.returncode, p.stdout.decode('utf-8', 'replace'), p.stderr.decode('utf-8', 'replace')


def tavoli_szamok(gyoker, remote='origin', frissit=True):
    """A tavoli agakon es foglalasokban hasznalt feladatszamok halmaza. `frissit`: elotte `git fetch`
    (a foglalasok az origin/foglalas/* tavoli kovetoagakban latszanak)."""
    if frissit:
        _git_tavoli(gyoker, 'fetch', '--quiet', '--prune', remote)
    szamok = set()
    _, ki, _ = _git_tavoli(gyoker, 'for-each-ref', '--format=%(refname)', 'refs/remotes/%s/' % remote)
    for ref in ki.split('\n'):
        ref = ref.strip()
        if not ref:
            continue
        nev = ref[len('refs/remotes/%s/' % remote):]
        if nev.startswith(FOGLALAS_ELOTAG):
            m = re.match(r'^(\d+)$', nev[len(FOGLALAS_ELOTAG):])
            if m:
                szamok.add(int(m.group(1)))
            continue
        if nev == 'HEAD':
            continue
        rc, fajlok, _ = _git_tavoli(gyoker, 'ls-tree', '--name-only', ref, check=False)
        if rc != 0:
            continue
        for f in fajlok.split('\n'):
            m = _TAVOLI_BRIEF.match(f.strip())
            if m:
                szamok.add(int(m.group(1)))
    return szamok


_NAPLO_SZAM = re.compile(r'^F(\d{2,})_jelentes\.md$')


def naplo_szamok(gyoker):
    """F255: a brief nelkuli menetek (pl. F253, F254) szamat csak a `naplok/F<nn>_jelentes.md` orzi;
    ezek nelkul a foglalas mar hasznalt szamot adna ki."""
    d = os.path.join(gyoker, "naplok")
    if not os.path.isdir(d):
        return set()
    return {int(m.group(1)) for f in os.listdir(d) for m in [_NAPLO_SZAM.match(f)] if m}


def kovetkezo_szam_tavoli(briefek, gyoker, frissit=True):
    """A kovetkezo szabad szam a helyi briefek, a helyi jelentesek ES a tavoli agak/foglalasok
    figyelembevetelevel."""
    alap = max([kovetkezo_szam(briefek) - 1] + list(naplo_szamok(gyoker)))
    tavoli = tavoli_szamok(gyoker, frissit=frissit)
    return max([alap] + list(tavoli)) + 1


def foglal(briefek, gyoker, agnev, remote='origin', frissit=True, probak=8):
    """Kiosztja ES atomian lefoglalja a kovetkezo szabad szamot (push a `foglalas/F<nn>` agra).
    Ha a push elbukik (kozben mas foglalta), a kovetkezo szamot probalja. Visszaadja a szamot."""
    n = kovetkezo_szam_tavoli(briefek, gyoker, frissit=frissit)
    _, csucs, _ = _git_tavoli(gyoker, 'rev-parse', '%s/main' % remote)
    csucs = csucs.strip()
    _, fa, _ = _git_tavoli(gyoker, 'rev-parse', '%s^{tree}' % csucs)
    for _ in range(probak):
        uzenet = 'F%d foglalas: %s\n' % (n, agnev)
        _, commit, _ = _git_tavoli(gyoker, '-c', 'user.name=foglalas', '-c', 'user.email=foglalas@invalid',
                            'commit-tree', fa.strip(), '-p', csucs, '-m', uzenet)
        ref = 'refs/heads/%s%d' % (FOGLALAS_ELOTAG, n)
        rc, _, hiba = _git_tavoli(gyoker, 'push', '--quiet', '--force-with-lease=%s:' % ref, remote,
                           '%s:%s' % (commit.strip(), ref), check=False)
        if rc == 0:
            return n
        n += 1
        if frissit:
            n = max(n, kovetkezo_szam_tavoli(briefek, gyoker, frissit=True))
    raise RuntimeError('a foglalas %d probara sem sikerult' % probak)


def ellenorzesi_szint(b):
    """F188 T5: (szint, javitokor-korlat, ok) a brief fejlecebol."""
    munka = b.fej.get('munka', '')
    if munka == 'ertelmezo':
        return 'teljes', SZINT_KOROK['teljes'], 'munka: ertelmezo'
    if b.regi:
        return 'teljes', SZINT_KOROK['teljes'], 'nincs `ir` (régi fejléc)'
    ir = b.fej.get('ir', [])
    if not ir:
        return 'teljes', SZINT_KOROK['teljes'], 'üres `ir`'
    for u in ir:
        ok = szint_teljes_ok(_norm(u))
        if ok:
            return 'teljes', SZINT_KOROK['teljes'], ok
    return 'konnyitett', SZINT_KOROK['konnyitett'], 'az `ir` minden eleme dokumentáció, teszt, CI vagy parancs'


# F188 (ELLENOR_F188_2 3.): a fuggetlen ellenor eszkalacios jelolese -- onallo sor barhol a jelentesben (a regi
# ELLENOR_* fajlban es a jelentesfajl szakaszaban is), sor eleji illesztessel, a ⛔ elso sortol fuggetlenul.
ESZKALACIO_MINTA = re.compile(r'^SZINT-ESZKALÁCIÓ:\s*konnyitett\s*(?:→|->)\s*teljes\b', re.MULTILINE)


def eszkalacio(szoveg):
    """Van-e a jelentes szovegeben eszkalacios sor (`SZINT-ESZKALÁCIÓ: konnyitett → teljes …`)."""
    return bool(ESZKALACIO_MINTA.search((szoveg or '').replace('\r\n', '\n')))


def eszkalacio_fajl(ut):
    with open(ut, encoding='utf-8') as f:
        return eszkalacio(f.read())


# DT-F188e (a), ELLENOR_F188_3 2.: az olvasoi kod altal hivatkozott `naplok/`-fajlok (pl. a `nyilt_mag_export.py`
# `kh_meres()` bemenete, `naplok/KAROLI_KH_EPSEG_jelentes.md`) teljes szintuek, akkor is, ha `*.md`-k. A lista egyetlen
# helye a gepi gyujtes: a `SZINT_OLVASOI_*` fajlok szovegebol a `'naplok/<nev>'` es az `'naplok', '<nev>'` alaku
# literalok (a `%s` / `{…}` helyen `*`). Korlat: a futasidoben osszerakott, literal nelkuli utat nem latja.
_OLVASOI_NAPLO_LITERAL = re.compile(r'''['"]naplok/([^'"\s]+)['"]''')
_OLVASOI_NAPLO_JOIN = re.compile(r'''['"]naplok['"]\s*,\s*['"]([^'"\s]+)['"]''')
_OLVASOI_NAPLOK_CACHE = {}


def olvasoi_kod_fajlok(gyoker=REPO):
    """A `SZINT_OLVASOI_*` listara eso .py fajlok (repo-relativ)."""
    ki = set()
    for e in SZINT_OLVASOI_KIMENET:
        ut = os.path.join(gyoker, *e.rstrip('/').split('/'))
        if e.endswith('/'):
            for gy, _, nevek in os.walk(ut):
                for n in nevek:
                    if n.endswith('.py'):
                        ki.add(os.path.relpath(os.path.join(gy, n), gyoker).replace(os.sep, '/'))
        elif os.path.isfile(ut):
            ki.add(e)
    for m in SZINT_OLVASOI_MINTA:
        for ut in glob.glob(os.path.join(gyoker, *m.split('/'))):
            ki.add(os.path.relpath(ut, gyoker).replace(os.sep, '/'))
    return sorted(ki)


def olvasoi_naplok(gyoker=REPO):
    """Az olvasoi kod altal hivatkozott `naplok/` utak fnmatch-mintai (gepi gyujtes, gyorsitotarazva)."""
    if gyoker in _OLVASOI_NAPLOK_CACHE:
        return _OLVASOI_NAPLOK_CACHE[gyoker]
    mintak = set()
    for rel in olvasoi_kod_fajlok(gyoker):
        try:
            with open(os.path.join(gyoker, *rel.split('/')), encoding='utf-8') as f:
                szoveg = f.read()
        except (OSError, UnicodeDecodeError):
            continue
        for nev in _OLVASOI_NAPLO_LITERAL.findall(szoveg) + _OLVASOI_NAPLO_JOIN.findall(szoveg):
            nev = re.sub(r'%[sd]|\{[^}]*\}', '*', nev)
            if nev and not nev.endswith('/'):
                mintak.add('naplok/' + nev)
    _OLVASOI_NAPLOK_CACHE[gyoker] = tuple(sorted(mintak))
    return _OLVASOI_NAPLOK_CACHE[gyoker]


def szint_teljes_ok(ut):
    """F188 T5: miért teljes szintű egy `ir`-elem (szöveg), vagy None, ha a könnyített listára esik."""
    if ut.startswith(SZINT_OLVASOI_KIMENET) or ut in SZINT_OLVASOI_KIMENET or \
            any(fnmatch.fnmatchcase(ut, m) for m in SZINT_OLVASOI_MINTA):
        return 'olvasói kimenetet állít elő: %s' % ut
    if ut.startswith('naplok/') and any(fnmatch.fnmatchcase(ut, m) for m in olvasoi_naplok()):
        return 'olvasói kód bemenete: %s' % ut
    if any(c in ut for c in '*?['):
        return 'glob az `ir`-ben: %s' % ut
    if ut.endswith('/'):
        return None if ut.startswith(SZINT_KONNYITETT_KONYVTAR) else 'nem a könnyített listán: %s' % ut
    if ut in SZINT_KONNYITETT_FAJL or ut.startswith(SZINT_KONNYITETT_KONYVTAR):
        return None
    if any(fnmatch.fnmatchcase(ut, m) and ut.count('/') == m.count('/') for m in SZINT_KONNYITETT_MINTA):
        return None
    return 'nem a könnyített listán: %s' % ut


def extra_hozzaad(briefek, utak):
    """A befogadando brief(ek) javasolt fejlecet a szamitashoz hozzaadja (nem ir semmit).

    Szam nelkuli fejlec a kovetkezo szabad szamot kapja (a tobb extra egymas utan)."""
    briefek = list(briefek)
    for ut in utak:
        with open(ut, encoding='utf-8', newline='') as f:
            fej, torzs, hibak = fejlec_elemez(f.read())
        if not fej:
            raise ValueError('az --extra fájlnak fejléc kell: %s (%s)' % (ut, '; '.join(hibak)))
        if 'feladat' not in fej and fej.get('tipus', 'feladat') in ('feladat', 'naplozas', 'felmeres'):
            fej['feladat'] = kovetkezo_szam(briefek)
        if 'feladat' in fej:  # csonk kitoltese: ugyanazon a szamon felvaltja a meglevot
            briefek = [x for x in briefek if x.szam != fej['feladat']]
        briefek.append(Brief(os.path.basename(ut), fej, torzs, hibak))
    return briefek


def pr_blokk_ellenorzes(gyoker, alap_ref):
    """E18: a generalt blokkot a PR nem modosithatja. Hibak listaja.

    Ha az alapon meg nincsenek jelolok (a generalas bevezetese), nincs ellenorzes."""
    alap = _git(gyoker, 'show', '%s:FELADATOK.md' % alap_ref)
    if alap is None:
        return []
    alap_blokkok = generalt_blokkok_kivon(alap)
    if not alap_blokkok:
        return []
    with open(os.path.join(gyoker, 'FELADATOK.md'), encoding='utf-8', newline='') as f:
        fej = generalt_blokkok_kivon(f.read())
    hibak = []
    for cel in CELOK:
        if cel not in fej:
            hibak.append(('FELADATOK.md', 'a generált blokk jelölője hiányzik/törött: %s' % cel))
        elif fej[cel].replace('\r\n', '\n') != alap_blokkok.get(cel, '').replace('\r\n', '\n'):
            hibak.append(('FELADATOK.md', 'a PR módosítja a generált blokkot: %s '
                          '(csak a `main`-re futó Action írhatja)' % cel))
    return hibak


# N-F53e: a feladatterkep gepi kimenete; csak a `main`-re futo Action irja.
TERKEP_FAJLOK = ('FELADATTERKEP.html', 'feladatterkep.json')


def pr_terkep_ellenorzes(gyoker, alap_ref, fej_ref='HEAD'):
    """N-F53e (az E18 mintajara): a feladatterkep fajljait a PR nem modosithatja.

    Csak a PR sajat diffjet nezi: `merge-base(alap, fej)..fej`. Ha az ag a main-t
    behuzta, a bot korabbi commitja a kozos os elott van, ezert nem bukik. Ha az
    alap vagy a kozos os nem allapithato meg, nincs ellenorzes (mint az E18-nal)."""
    kozos = _git(gyoker, 'merge-base', alap_ref, fej_ref)
    if kozos is None or not kozos.strip():
        return []
    valt = _git(gyoker, 'diff', '--name-only', kozos.strip(), fej_ref, '--', *TERKEP_FAJLOK)
    if valt is None:
        return []
    return [(f, 'a PR módosítja a generált feladattérképet: %s '
                '(csak a `main`-re futó Action írhatja)' % f)
            for f in valt.splitlines() if f.strip()]


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def jovahagyando_pontok(b):
    """[(fajta, mezo, ertek, megjegyzes)]: a brief befogadási jegyzékének jóváhagyandó pontjai (DT952, a 218c esete).

    A mérés módja (mérce, regresszió, elfogadási feltétel) a cél része, ezért tartalmi kérdés: a `/befogad` az
    integrátorhoz küldi, az olvasói mondattal a szerkesztő elé viszi; a session nem döntheti el technikaiként (DT920
    határa). A pont a `merce_vakfolt` mező: a #243 utáni briefnél kötelező (`HIBA`, ha hiányzik vagy nem olvasói mondat),
    a régebbinél akkor áll, ha a fejlécben szerepel."""
    ertek = b.fej.get('merce_vakfolt')
    szava = b.fej.get('szerkeszto_szava')
    kotelezo = (b.fej.get('tipus') in ('feladat', 'naplozas', 'felmeres') and b.szam is not None
                and b.szam > MERCE_VAKFOLT_KUSZOB)
    if not kotelezo and not ertek and not szava:
        return []
    ki = []
    if kotelezo or szava:
        sh = szerkeszto_szava_hiba(szava)
        if sh:
            ki.append(('HIBA', 'szerkeszto_szava', szava or '', sh))
        else:
            ki.append(('TARTALMI', 'szerkeszto_szava', szava,
                       'a szerkesztő célmondata: a mérce ehhez mér, nem a helyettesítőjéhez'))
    hiba = merce_vakfolt_hiba(ertek) if (kotelezo or ertek) else None
    if hiba:
        ki.append(('HIBA', 'merce_vakfolt', ertek or '', hiba))
        return ki
    if not ertek:
        return ki
    ki.append(('TARTALMI', 'merce_vakfolt', ertek,
               'a mérés módja a cél része: az integrátorhoz, onnan olvasói mondattal a szerkesztőhöz (DT920 határa)'))
    erintett = vakfolt_erinti_a_celt(ertek, szava)
    if erintett:
        ki.append(('SZERKESZTOI_KERDES', 'merce_vakfolt', ', '.join(erintett),
                   'a vakfolt a szerkesztő mondatának magját érinti: a mérce nem „kész”; kötelező kérdés a '
                   'szerkesztőnek olvasói mondattal, az ítéletet az integrátor mondja ki (a /befogad nem hagyhatja ki)'))
    return ki


def alap_osszevet(b, gyoker=REPO):
    """(allapot, sorok): a brief `alap`-ja es a mai main osszevetese az `olvas` utjain.
    allapot: 'AZONOS' | 'ELTER' | 'VAR' (merge-re var) | 'NINCS' (nincs alap) | 'ISMERETLEN' (nem feloldhato)."""
    alap = b.fej.get('alap')
    if not alap:
        return 'NINCS', []
    if alap.startswith('PR #'):
        return 'VAR', ['az alap egy még nem merge-elt PR: %s' % alap]
    ref = main_ref(gyoker)
    if _git(gyoker, 'rev-parse', '--verify', '-q', alap + '^{commit}') is None or ref is None:
        return 'ISMERETLEN', ['nem feloldható: %s' % alap]
    utak = [u.rstrip('*') for u in b.fej.get('olvas', []) if u not in KONTEXTUS_OLVAS]
    ki = _git(gyoker, 'diff', '--name-only', alap, ref, '--', *utak) if utak else ''
    sorok = [s for s in (ki or '').splitlines() if s.strip()]
    return ('ELTER' if sorok else 'AZONOS'), sorok


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.split('\n\n')[0],
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--gyoker', default=REPO, help='a repó gyökere (teszteléshez)')
    p.add_argument('--ma', help='a mai nap (ÉÉÉÉ-HH-NN), a „Kész” lista kora miatt')
    alp = p.add_subparsers(dest='parancs', required=True)
    alp.add_parser('general', help='a FELADATOK.md jelölt blokkjainak újraírása')
    e = alp.add_parser('ellenoriz', help='fejlécek és blokkok ellenőrzése')
    e.add_argument('--pr-alap', help='az alap ref (pl. origin/main): a generált blokk és a feladattérkép nem változhat')
    f = alp.add_parser('fuggesek', help='függések, ütközések, régi fejlécek')
    f.add_argument('--extra', action='append', default=[], metavar='FAJL',
                   help='a befogadandó brief javasolt fejléce (a repón kívüli fájl); a számítás '
                        'úgy veszi figyelembe, mintha a repóban lenne; szám nélkül a következő szabad számot kapja')
    c = alp.add_parser('csomag', help='F32: a felsorolt feladatok csomagolhatók-e (munka mező)')
    c.add_argument('feladatok', nargs='+', type=int, metavar='SZAM')
    alp.add_parser('jeloltek', help='az 1. fázis jelöltjei, a folyamat-alternatívák és a kihagyás okai (nem indít semmit)')
    a = alp.add_parser('atvetel', help='a FELADATOK.md táblájából a fejlécekbe')
    a.add_argument('--szaraz', action='store_true', help='csak kiírja a változásokat')
    ks = alp.add_parser('kovetkezo_szam', help='a következő szabad feladatszám')
    ks.add_argument('--tavoli', action='store_true',
                    help='F201: a tavoli agak (origin) gyokerebeli F<nn>_* fajljait es a foglalasokat is figyelembe veszi (git fetch)')
    ks.add_argument('--foglal', metavar='AGNEV',
                    help='F201: a szamot atomian lefoglalja az originen (foglalas/F<nn> ag; push!), igy mas ag nem kaphatja meg')
    al = alp.add_parser('alap', help='a brief `alap`-ja és a mai main összevetése az `olvas` útjain (DT952)')
    al.add_argument('feladatok', nargs='+', type=int, metavar='SZAM')
    jv = alp.add_parser('jovahagyando', help='DT952: a befogadási jegyzék jóváhagyandó tartalmi pontjai (merce_vakfolt)')
    jv.add_argument('feladatok', nargs='*', type=int, metavar='SZAM')
    jv.add_argument('--extra', action='append', default=[], metavar='FAJL',
                    help='a befogadandó brief (a repón kívüli fájl, fejléccel)')
    kv = alp.add_parser('kovetelmeny', help='KOV-nyomvonal ellenőrzése meglévő vagy befogadásra váró briefen')
    kv.add_argument('feladatok', nargs='*', type=int, metavar='SZAM')
    kv.add_argument('--extra', action='append', default=[], metavar='FAJL',
                    help='a befogadásra váró teljes brief; szám nélküli fejlécnél a következő szabad számot kapja')
    kv.add_argument('--jegyzek', metavar='FAJL',
                    help='ideiglenes követelményjegyzék az egyeztetéshez; alapból adat/kovetelmenyek.tsv')
    sz = alp.add_parser('szint', help='F188 T5: az ellenőrzési szint és a javítókör-korlát (munka/ir mezőből)')
    sz.add_argument('feladatok', nargs='*', type=int, metavar='SZAM')
    sz.add_argument('--extra', action='append', default=[], metavar='FAJL',
                    help='a befogadandó brief javasolt fejléce (a repón kívüli fájl)')
    sz.add_argument('--jelentes', action='append', default=[], metavar='FAJL',
                    help='a feladat ellenőri jelentése(i) (régi ELLENOR_* vagy a jelentésfájl); ha bármelyikben '
                         '`SZINT-ESZKALÁCIÓ: konnyitett → teljes` sor áll, a tényleges kör-korlát a teljes szinté')
    arg = p.parse_args(argv)
    ma = datetime.strptime(arg.ma, '%Y-%m-%d').date() if arg.ma else None

    try:
        if arg.parancs == 'general':
            valtozott = general(arg.gyoker, ma)
            print('FELADATOK.md: %s' % ('frissítve' if valtozott else 'változatlan'))
            return 0
        briefek = briefek_beolvas(arg.gyoker)
        if arg.parancs == 'ellenoriz':
            hibak = ellenoriz(briefek, arg.gyoker)
            if arg.pr_alap:
                hibak += pr_blokk_ellenorzes(arg.gyoker, arg.pr_alap)
                hibak += pr_terkep_ellenorzes(arg.gyoker, arg.pr_alap)
            fig = figyelmeztetesek(briefek, main_allapotok(arg.gyoker))
            for fajl, uzenet in hibak:
                print('HIBA\t%s\t%s' % (fajl, uzenet))
            for fajl, uzenet in fig:
                print('FIGYELEM\t%s\t%s' % (fajl, uzenet))
            # F219 (B resz): JELENTES, nem HIBA -- a mergelt, de nem lezart brief es a nyitva maradt `lezar:` tetel
            import brief_lezaras
            for fajl, uzenet in brief_lezaras.kapu_jelentesek(arg.gyoker):
                print('JELENTÉS\t%s\t%s' % (fajl, uzenet))
            print('%d brief, %d hiba, %d figyelmeztetés' % (len(briefek), len(hibak), len(fig)))
            return 1 if hibak else 0
        if arg.parancs == 'kovetelmeny':
            if arg.extra:
                briefek = extra_hozzaad(briefek, arg.extra)
                celok = {b.szam for b in briefek[-len(arg.extra):]}
            else:
                celok = set(arg.feladatok)
            valasztott = [b for b in briefek if b.szam in celok]
            if not valasztott:
                print('HIBA\tnincs megadott vagy megtalált feladatbrief')
                return 2
            hibak = []
            for b in valasztott:
                for uzenet in kovetelmeny_nyomvonal_hibak(b, arg.gyoker, arg.jegyzek):
                    hibak.append((b.fajl, uzenet))
            for fajl, uzenet in hibak:
                print('HIBA\t%s\t%s' % (fajl, uzenet))
            if not hibak:
                print('RENDBEN\tKOV-nyomvonal: %s' % ', '.join('F%d' % b.szam for b in valasztott))
            return 1 if hibak else 0
        if arg.parancs == 'fuggesek':
            briefek = extra_hozzaad(briefek, arg.extra)
            sys.stdout.write(fuggesek_szoveg(briefek, main_allapotok(arg.gyoker)))
            return 1 if any(kontextus_hibak(b) or (munka_hiany_uzenet(b) or ('',))[0] == 'hiba'
                            for b in briefek) else 0
        if arg.parancs == 'csomag':
            by = {b.szam: b for b in briefek if b.szam is not None}
            rossz = 0
            for n in arg.feladatok:
                b = by.get(n)
                ok = 'nincs ilyen feladat' if b is None else csomag_hiba(b)
                if ok:
                    print('NEM_CSOMAGOLHATO\t#%d\t%s' % (n, ok))
                    rossz += 1
                else:
                    print('CSOMAGOLHATO\t#%d\tmunka: %s' % (n, by[n].fej.get('munka', 'adat (alapértelmezés)')))
            return 1 if rossz else 0
        if arg.parancs == 'jeloltek':
            ma_all = main_allapotok(arg.gyoker)
            by = {b.szam: b for b in briefek if b.szam is not None}
            for n, ok in jeloltek(briefek, ma_all).items():
                cim = by[n].fej.get('cim', '')
                kov = _kov_szoveg(by[n])
                if var_rad(by[n]):
                    print('VAR_RAD\t#%d\t%s — %s' % (n, cim, kov))
                elif ok is None and felbemaradt(by[n]):
                    print('FOLYTATAS\t#%d\t%s — %s' % (n, cim, kov))
                else:
                    print('%s\t#%d\t%s' % ('JELOLT' if ok is None else 'KIHAGYVA', n,
                                           cim if ok is None else ok))
            print('CSOMAG\t%s' % ' '.join('#%d' % n for n in csomag(briefek, ma_all)))
            for n, ok in alternativak(briefek, ma_all).items():
                cim = by[n].fej.get('cim', '')
                if ok is None:
                    print('ALTERNATIVA\t#%d\t%s' % (n, cim))
                else:
                    print('ALT_KIHAGYVA\t#%d\t%s' % (n, ok))
            return 0
        if arg.parancs == 'atvetel':
            for fajl, kulcs, regi, uj in atvetel(arg.gyoker, szaraz=arg.szaraz):
                print('%s\t%s\t%s -> %s' % (fajl, kulcs, regi, uj))
            return 0
        if arg.parancs == 'kovetkezo_szam':
            if arg.foglal:
                print(foglal(briefek, arg.gyoker, arg.foglal))
            elif arg.tavoli:
                print(kovetkezo_szam_tavoli(briefek, arg.gyoker))
            else:
                print(kovetkezo_szam(briefek))
            return 0
        if arg.parancs == 'alap':
            by = {b.szam: b for b in briefek if b.szam is not None}
            rossz = 0
            for n in arg.feladatok:
                b = by.get(n)
                if b is None:
                    print('NINCS\t#%d' % n)
                    rossz += 1
                    continue
                allapot, sorok = alap_osszevet(b, arg.gyoker)
                print('%s\t#%d\t%s' % (allapot, n, b.fej.get('alap', '')))
                for s in sorok:
                    print('\t' + s)
                rossz += allapot != 'AZONOS'
            return 1 if rossz else 0
        if arg.parancs == 'jovahagyando':
            regi = {id(b) for b in briefek}
            briefek = extra_hozzaad(briefek, arg.extra)
            by = {b.szam: b for b in briefek if b.szam is not None}
            kert = list(arg.feladatok) + [b.szam for b in briefek if id(b) not in regi and b.szam is not None]
            if not kert:
                print('HIBA: SZAM vagy --extra kell', file=sys.stderr)
                return 2
            rossz = 0
            for n in kert:
                b = by.get(n)
                if b is None:
                    print('NINCS\t#%d' % n)
                    rossz += 1
                    continue
                pontok = jovahagyando_pontok(b)
                if not pontok:
                    print('NINCS_PONT\t#%d\ta #%d előtti brief, merce_vakfolt nélkül' % (n, MERCE_VAKFOLT_KUSZOB + 1))
                for fajta, mezo, ertek, megj in pontok:
                    print('%s\t#%d\t%s\t%s\t%s' % (fajta, n, mezo, ertek, megj))
                    rossz += fajta in ('HIBA', 'SZERKESZTOI_KERDES')
            return 1 if rossz else 0
        if arg.parancs == 'szint':
            regi = {id(b) for b in briefek}
            briefek = extra_hozzaad(briefek, arg.extra)
            by = {b.szam: b for b in briefek if b.szam is not None}
            kert = list(arg.feladatok) + [b.szam for b in briefek if id(b) not in regi and b.szam is not None]
            if not kert:
                print('HIBA: SZAM vagy --extra kell', file=sys.stderr)
                return 2
            rossz = 0
            for n in kert:
                b = by.get(n)
                if b is None:
                    print('NINCS\t#%d' % n)
                    rossz += 1
                    continue
                szint, korok, ok = ellenorzesi_szint(b)
                eszk = [j for j in arg.jelentes if eszkalacio_fajl(j)]
                if eszk and szint != 'teljes':
                    szint, korok, ok = 'teljes', SZINT_KOROK['teljes'], 'ellenőri eszkaláció: %s (levezetve: %s)' % (
                        ', '.join(eszk), ok)
                print('SZINT\t#%d\t%s\t%d kör\t%s' % (n, szint, korok, ok))
            return 1 if rossz else 0
    except (OSError, ValueError) as ex:
        print('HIBA: %s' % ex, file=sys.stderr)
        return 2
    return 2


if __name__ == '__main__':
    sys.exit(main())
