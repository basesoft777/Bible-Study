"""bdb_vers_jelentes.py — F99 M2: a BDB igehely-hivatkozásai feloldva és jelentésponthoz kötve → adat/bdb_vers_jelentes.tsv.

Minden angol BDB-szócikk (konkordancia/BDB_teljes_unabridged.tsv) minden hivatkozására egy sor: a könyv feloldása (kiírt / örökölt /
vers-folytatás), az MT-vers, a Károli-vers (MT → Károli átkulcsolás), a jelentéspont (szakasz + törzs/jelentés/alpont, a szeletelő
csomópontjai szerint), okkóddal. A szabályok a DT-F99a döntése szerint (felhasználó, 2026-10-15):
  (1) a nem bibliai mű és a `^`-hoz tapadt kommentár-hely okkóddal kiszűrve (`szurt=1`, Károli-vers nélkül); a közeli sigla és a többértelmű
      könyvalak a táblában marad, `bizonytalan` jelöléssel (okkód); a nemi tanú („noun masculine^Gen 1:27”) bibliai hivatkozás;
  (2) MT → Károli: a Macula `karoli` oszlopa (konkordancia/Macula_heber_*.tsv), az F85-ben elvetett régiókban (naplok/F85_macula_elvetve.tsv)
      az azonos kulcs; a Károli-versmegfeleltetés (D80) a mérvadó: ahol mást mond, az ő verse áll (`*_verstabla`, `verstabla_szerint`);
  (3) a Károliban vagy az MT-ben nem létező vers a táblában marad, üres Károli-verssel és okkóddal, kitöltés nélkül;
  (4) egyfejezetes könyv fejezetszám nélkül („Obad 8”) az 1. fejezetre oldódik.

Használat (a repó gyökeréből):
  python eszkozok/olvaso_szerver/bdb_vers_jelentes.py --ts 2026-10-15        # írja az adat/bdb_vers_jelentes.tsv-t
  python eszkozok/olvaso_szerver/bdb_vers_jelentes.py --ts 2026-10-15 --ellenoriz   # újragenerál a memóriába, bájtra összeveti
  python eszkozok/olvaso_szerver/bdb_vers_jelentes.py --minta 99                     # az M2 ⛔ vak munkalapja és kulcsa (naplok/)
  python eszkozok/olvaso_szerver/bdb_vers_jelentes.py --minta 100                    # újramérés: naplok/BDB_SZELETELO_M2_minta_seed100_{vak,kulcs}.tsv
Azonos bemenettel és --ts-sel bájtra azonos. I/O: split('\\t') / '\\t'.join (csv modul nélkül).
"""
import argparse
import bisect
import collections
import difflib
import hashlib
import os
import re
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

D = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(D))
sys.path.insert(0, D)
sys.path.insert(0, os.path.join(REPO, 'eszkozok'))

import bdb_folytatas as FOLY  # noqa: E402
import bdb_szelet as B  # noqa: E402
import bdb_sefaria_tanu as ST  # noqa: E402

BDB_EN = os.path.join(REPO, 'konkordancia', 'BDB_teljes_unabridged.tsv')
STRONG_SZOTAR = os.path.join(REPO, 'konkordancia', 'Strong_szotar.tsv')
OSHL_INDEX = os.path.join(REPO, 'konkordancia', 'OSHL_lexikalis_index.tsv')
VERSMEGF = os.path.join(REPO, 'konkordancia', 'Karoli_versmegfeleltetes.tsv')
KAROLI = os.path.join(REPO, 'konkordancia', 'Karoli_1908.tsv')
F85_ELVETVE = os.path.join(REPO, 'naplok', 'F85_macula_elvetve.tsv')
KI = os.path.join(REPO, 'adat', 'bdb_vers_jelentes.tsv')
TAHOT = os.path.join(REPO, 'konkordancia', 'TAHOT_kivonat.tsv')
F85_ESETLISTA = os.path.join(REPO, 'naplok', 'F85_esetlista.tsv')
# DT-F99h (b) (felhasználó, 2026-10-15): a Károli-kulcs javítása csak a rendszeres eltolású fejezetekben, fejezetszintű eltolás-táblával,
# amelynek forrása az F85 dokumentált javítása. Az F85 esetlistája (naplok/F85_esetlista.tsv) minden eltolt TAHOT-versnél megadja a vers
# WLC (MT) megfelelőjét és a Károli-versét: ez az MT → Károli megfeleltetés (`eltolas` és `osszevonas_2_1` sor, WLC-illeszkedés J ≥ 0,5,
# egyértelmű). A régi TAHOT-kulcs (F85_kulcsvaltas.tsv `regi_kulcs`) nem MT-szám (a Dán 4-ben és a Hós 2-ben el is tér tőle), ezért nem az
# a forrás. A TAHOT-számok csak megerősítenek (mérés: naplok/BDB_SZELETELO_M0.md 9.13). Soronkénti ±3 verses keresés nincs.
# Az Ézs 3: az F85 a Macula `karoli` oszlopát itt elvetette (naplok/F85_macula_elvetve.tsv, 26 vers), de MT → Károli megfeleltetést nem
# rögzített; a Károli-szöveg szerint a Károli Ézs 3:1 az MT Ézs 2:22 (a Károli Ézs 2-ben 21, az Ézs 3-ban 27 vers), így MT 2:22 → K 3:1,
# MT 3:n → K 3:(n+1). A TAHOT a sorok 190/211-ében megerősíti. DT-F99n (felhasználó, 2026-10-16): az Ézs 3 eltolásának forrása a
# Károli-szöveg (Karoli_1908.tsv) és a TAHOT, nem az F85 esetlista; a sorok saját `vers_feloldas` értéket kapnak: `atkulcsolt_karoli_szoveg`.
EZS3 = {'Ézs 2:22': 'Ézs 3:1'}
EZS3.update({'Ézs 3:%d' % v: 'Ézs 3:%d' % (v + 1) for v in range(1, 27)})

# DT-F99i: a `szakasz` a címszó homonima-száma (vagy h:<váz>), a `resz` a szócikk római számos fő tagolása (üres, ha nincs)
# F103 (DT-F103a (A), orkesztrátori döntés, 2026-11-09): a használati csoport két új oszlopban (`csoport`: „+<n>”, a jelentésponton belüli
# sorszám; `csoport_jel`: a bevezető kulcsa vagy a zárójeles jelölő), az `utvonal` és a többi oszlop változatlan
FEJ = ['strong', 'bdb_id', 'sorszam', 'poz', 'nyers', 'konyv_feloldas', 'mt_vers', 'karoli_vers', 'vers_feloldas', 'szakasz', 'resz',
       'utvonal', 'okkod', 'szurt', 'csoport', 'csoport_jel', 'proveniencia', 'bizonyossag',
       # F241-KI23.9: a szócikk stabil kulcsa: annak a 2.30-sornak a `sorszam`-a, amelyben a hivatkozás áll (üres: nincs illesztés)
       'szakasz_sorszam']
SZURENDO = {'nem_bibliai'}
# DT-F99k (felhasználó, 2026-10-15): a sigla melletti (tapadt, közeli vagy listás) hivatkozás akkor szűrődik, ha a TAHOT szerint a vers
# NEM tartalmazza a szócikk Strong-számát; ha tartalmazza, bibliai hivatkozás marad, okkód `sigla_igazolt`. A TAHOT `Igehely` kulcsa a
# Károli-vers (F85.6); Károli-vers híján az azonos számú vers.
SIGLA_OK = {'sigla_tapadt', 'sigla_kozel', 'sigla_lista'}
# F102, DT-F102e (B) (orkesztrátori döntés a felhasználó felhatalmazásával, 2026-11-09): a tapadt és a listás sigla (a közvetlenül a
# hely előtt álló szerző^mű) a kommentár helyét idézi, nem a szó példáját: mindig szűrt, a TAHOT-tól függetlenül; a közeli siglánál marad
# a TAHOT (DT-F99k)
SIGLA_MINDIG_SZURT = {'sigla_tapadt', 'sigla_lista'}
# F99 M2 (felhasználó, 2026-10-15, seed-100 M006, M064, M079): a BDB forrásszövegének hibás igehelye. A tábla a forrás szövegét rögzíti
# (könyv, vers, jelentéspont változatlan), az okkód `forras_hiba`; nem szűrt. Kulcs: (Strong, poz); érték: a forrással igazolt ok (kézi,
# a felhasználó döntése; a vak ellenőr megjegyzése a TAHOT-tal egyezik).
# F240.L8 (2026-11-30): a TSV-be írt „[…]” jelölő (a kiesett arab/etióp/szír szó helye) a pozíciókat eltolta; a H1802, H3051,
# H7804 és a lenti H7585 kulcsa az új `poz`. A general() megáll, ha egy kézi kulcs nem talál sort (a csúszás nem lehet néma).
FORRAS_HIBA = {
    ('H5591', 422): 'Joel 1:4, 12 — a סַעַר a Jón 1:4, 12-ben áll (könyvnév-hiba a forrásban)',
    ('H7913', 185): 'Psa 9:8 — a שְׁכֵחֵי אֱלֹהִים a Zsolt 9:18-ban áll (számhiba a forrásban)',
    ('H3051', 2298): 'Ezra 7:4, 6 — a יְהִיב Pe`il-alak a Dán 7:4, 6-ban áll (könyvnév-hiba a forrásban)',
    # seed-101 (felhasználó, 2026-10-15): M049, M121
    ('H1802', 521): 'Exod 2:6 — a דָּלָה a 2Móz 2:16, 19-ben áll (számhiba a forrásban; TAHOT)',
    ('H7804', 535): 'Dan 3:13 — a שֵׁיזִב suffixumos alakja a Dán 3:15-ben áll (számhiba a forrásban; TAHOT)',
}
# DT381 (a) (felhasználó, 2026-10-28): ahol a forrás létező, de hibás verset idéz, a gondozott szakasztábla (`adat/bdb_szakaszok.tsv`)
# már a javított verset hordozza (`eredet` tartalmazza: `hivatkozas_kezi`); a TSV-szöveg (`BDB_teljes_unabridged`) a hibásat. A sor
# `nyers` mezője a forrás alakja marad, a könyv/fejezet/vers a táblából, okkód `forras_javitas` (`tabla_hivatkozas_javit`).
# A FORRAS_HIBA (fent) a hibát csak rögzíti, ez javít.
JAVITOTT_OSZTALY = 'hivatkozas_kezi'
# F241-KI23.7 (D80, a szerkesztő, 2026-12-23): az MT → Károli számot a versmegfeleltetés dönti el (`verstabla_szerint`), a Macula
# `karoli` oszlopa csak ott, ahol a tábla hallgat. Név szerinti kivételek: a BDB itt a lovak és öszvérek versét idézi (Neh 7:68, az
# Ezsd 2:66 párja), amely a maszoréta szövegben nincs meg, ezért a szám már a Károlié (naplok/BEOLVASZTAS/versszam/jeloletlen_31.tsv,
# `nem_javitando`). Kulcs: (Strong, mt_vers); érték: a táblában álló példahelyek száma (H6505 kétszer).
KAROLI_SZAMU_HELY = {('H0705', 'Neh 7:68'): 1, ('H5483', 'Neh 7:68'): 1, ('H6505', 'Neh 7:68'): 2, ('H7651', 'Neh 7:68'): 1,
                 # a BDB itt az angol számot írja: „compare Eccl 5:1 (followed by אֶל)” = az Isten házához menni, MT 4:17, Károli 5:1
                 # (TAHOT: H1980 a Károli 5:1-ben áll, az 5:2-ben nem; vak olvasó, naplok/BEOLVASZTAS/bdb_jel/vak/)
                 ('H1980', 'Préd 5:1'): 1,
                 # F241-KI23.26: a BDB itt is a Károlival egyező számot írja (a Sefaria is 12:17); a חָמָס a TAHOT-ban, a „gonoszság” a
                 # Károliban a 12:17-ben áll (naplok/KI16_7_ELOKESZITES/FOPROBA_BEIRAS.md, „Nyitva” 2.)
                 ('H2555', '1Krón 12:17'): 1}
# Név szerint nyitott szám (a 70 sor olvasása, naplok/BEOLVASZTAS/bdb_jel/OLVASAS_70_JELENTES.md): a szótár száma hibás vagy
# tartalmilag nem eldönthető, ezért a sor nem kap átváltást, amíg a forrás nincs javítva. H0269: a javítás a szakaszszövegben
# megvan, de ez a sor a javítatlan szócikkszövegből jön. Kulcs és érték, mint fent.
NYITOTT_SZAM = {('H0269', 'Én 5:12'): 1, ('H3823', 'Én 5:6'): 1, ('H4671', 'Hós 13:8'): 1, ('H8382', 'Én 5:2'): 1}


# ---------------------------------------------------------------------------------------------------------------------
# F185, DT-F185a (A) (orkesztrátori döntés, 2026-11-10, a felhasználó delegálásával): a jelentéspont (szakasz, rész, útvonal)
# FORRÁSA a szakasztábla (`adat/bdb_szakaszok.tsv`, 2.30; a sorbelső fejekkel, DT-F185b), nem a szeletelő. A szeletelő itt csak
# a hivatkozásokat nyeri ki és oldja fel (könyv, vers: `bdb_szelet.hivatkozasok`), a használati csoportot adja (F103, csak ahol a
# csoport csomópontja a tábla jelentéspontjával egyezik), és tanú a bizonyossághoz (P2). Egy szabály, egy hely: a lapgenerátor,
# az olvasó és a kártya ezt a 2.29-et olvassa.
# A leképezés: a 2.29 hivatkozása (a TSV-szöveg `poz`-a) a Strong táblaszövegében (`jel` + `szoveg` soronként), a hivatkozások
# sorrendjében, kurzorral keresve; a vers-folytatás („, 22”) csak az előző talált hivatkozás után 40 karakteren belül. Ha nincs
# találat, a pont az előző talált helyé, és a sor `ketes` (`jp_illesztes`).
# P2, bizonyosság (`bizonyossag`): `ketes`, ha (a) a hivatkozás nem illeszthető a táblaszövegre (`jp_illesztes`); (b) a
# szeletelő (független tanú) fő mutatója más pontot ad (`jp_tanu_elter`: a két útvonal a szakasszal és a résszel együtt, a
# nagybetűs és a zárójeles szint nélkül nem azonos, és egyik sem előtagja a másiknak); (c) a hely egy szakasz első 3 karakterén
# belül vagy egy sorbelső fej előtt 3 karakteren belül áll (`jp_hatar`). Különben `biztos`.
SZAKASZOK = os.path.join(REPO, 'adat', 'bdb_szakaszok.tsv')
# F197 (DT-F197a): harmadik tanú, a Sefaria BDB-feldolgozása (adat/bdb_jp_sefaria.tsv, SEMA 2.29.1; az összevetés szabálya:
# bdb_sefaria_tanu.osszevet). Bekapcsolva: ahol a Sefaria-pont a tábla pontjától eltér, a sor `ketes` (`jp_tanu_sefaria`, ha más
# ok nem áll előtte); egyezésnél és ha a Sefaria a verset nem linkeli, a bizonyosság változatlan (a `biztos` marad); a `jp_kezi` sort
# nem érinti. BEKAPCSOLVA (DT892, a felhasználó döntése, 2026-11-17: „legyen így”, a DT776 szerinti mintán kívüli szúrópróba
# után: a tábla 28/40, a Sefaria 15/40 sort téved; naplok/F197_jelentes.md 7.). A kikapcsolt futás (méréshez, összevetéshez):
# `SEFARIA_TANU = False`; a `--sefaria-tanu` kapcsoló kikapcsolt állapotban egy futásra bekapcsol.
SEFARIA_TANU = True
SEFARIA_TABLA = os.path.join(REPO, 'adat', 'bdb_jp_sefaria.tsv')
# F185 (DT-F185g, orkesztrátori döntés, 2026-11-10): tételes jelentéspont-felülírás ott, ahol a forrással igazoltan a tábla téved
# (a hibaosztály: N-F185d). Kulcs: (Strong, poz); érték: (szakasz, rész, útvonal, indok idézettel). A sor okkódja `jp_kezi`, a
# bizonyossága `biztos` (a pont kézzel, a forrás idézetével igazolt). Csak itt; a TSV-t kézzel nem szerkesztjük.
JELENTESPONT_KEZI = {
    ('H7585', 2807): ('', '', '-/2/b', 'DictBDB H7585: „… Ezek 31:15-16, 17; 32:21, 27 b. righteous shall not be aban-doned, ׳לשׁ '
                                       'Psa 16:10 (|| שַׁחַת q. v. …)” — a „b.” a sor közepén, félkövér nélkül, „27” után áll (a '
                                       'sorbelső fej szabálya írásjelet vár), a hely a 2.b-ben'),
}
# A forrással kézzel igazolt jelentéspont (F241-KI23.7): adat, nem kód (adat/bdb_jp_kezi.tsv, SEMA 2.29.2).
JP_KEZI_TABLA = os.path.join(REPO, 'adat', 'bdb_jp_kezi.tsv')
HB_SZO = re.compile(r'[\u0590-\u05ff\ufb1d-\ufb4f][\u0590-\u05ff\ufb1d-\ufb4f\u05be]*')


def tabla_betolt():
    """{strong: [sor]} a 2.30-ból (a fejléc két `#` sora után)."""
    ki = collections.defaultdict(list)
    for d in tsv_sorok(SZAKASZOK):
        ki[d['strong']].append(d)
    return ki


def _ut3(ut):
    """A 2.30 útvonala a 2.29 alakjában: a nagybetűs csoport és a zárójeles szint nélkül, három szint; `cim`/`fej` → `fej`."""
    if ut in ('cim', 'fej', ''):
        return 'fej'
    r = ut.split('/')
    r[0] = r[0].split('.')[0]
    r = r[:3]
    while len(r) < 3:
        r.append('-')
    if r[2] == '-':
        # a 2.29 alakja (a szeletelő csomópont-útvonala): a hiányzó alpont nem szegmens („-/3”, „Qal/-”), a hiányzó jelentés igen
        r = r[:2]
    return '/'.join(r)


# N212 (DT892 mérése, naplok/F197_jelentes.md 7.): a 2.30 táblaszövegének három ismétlődő szerkezeti hibaosztálya, amelyet a
# 2.29 a táblából olvas, ezért itt, a pont meghatározásakor javít (a 2.30 és a vele kulcsolt fordítás-tábla nem változik).
#  (1) törzsfej, amelyet a 2.30 nem ismer fel: rövidítés („Hithpa. Perfect”, „Po. Perfect”), köztes szó („Haph`el put an end to:
#      Imperfect”), írásmód („Pô`lel”), vessző („Tiph`el, Perfect”); ilyenkor a hely az előző törzs pontjára esett.
#  (2) „kiss = </p><p><b>Qal</b>: with …”: az „=” utáni félkövér törzsnév hivatkozás a másik törzsre, nem új törzs.
#  (3) a szócikk fejének összefoglaló sora („1 brier, bramble. 2 hook, ring, fetter; — absolute Hosea 9:6 8t; —”): a számozott
#      mini-glosszák a fejhez tartoznak, a testben a számozás újraindul; az alaklista hivatkozásai nem a 2. pont alatt állnak.
_ATIR = str.maketrans({'ô': 'o', 'ō': 'o', 'Ô': 'O', 'ĕ': 'e', 'ē': 'e', '´': '`', '’': '`', "'": '`'})
_TORZS_ROV = {'Pi': "Pi'el", 'Pu': "Pu'al", 'Hiph': "Hiph'il", 'Hoph': "Hoph'al", 'Niph': "Niph'al", 'Po': "Po'lel", 'Pol': "Po'lel",
              'Pil': "Pilpel", 'Hithpo': "Hithpo'el", 'Hithp': "Hithpa'el", 'Hithpa': "Hithpa'el", 'Pe': "Pe'al", 'Pa': "Pa'el", 'Aph': "Aph'el",
              'Haph': "Haph'el", 'Shaph': "Shaph'el", 'Ithpe': "Ithpe'el", 'Ithpa': "Ithpa'al", 'Tiph': "Tiph'el"}
_ARAMI = {"Pe'al", "Pa'el", "Aph'el", "Haph'el", "Shaph'el", "Ithpe'el", "Ithpa'al", "Ithpa'el", "Ithpo'el", "Hithpe'el", "Hithpa'al",
          "Pe'il", "Ishtaph'al"}
_IGEALAK = r'(?:Perfect|Imperfect|Imperative|Infinitive|Participle|Passive|Active|[\u0590-\u05ff])'
_TORZS_FEJ_MINTA = re.compile(
    r'(?<![\w`])(?P<nev>' + B.TORZS + r'|Po`lel|Po`lal|Hithpa`lel|(?P<rov>' +
    '|'.join(sorted(_TORZS_ROV, key=len, reverse=True)) + r')\.)'
    r'(?:,?\s+(?=' + _IGEALAK + r')|\s+[a-z][a-z ]{0,40}:\s+(?=' + _IGEALAK + r'))')
_NEM_MONDATHATAR = {'i.e', 'e.g', 'c', 'a', 'b', 'cf', 'so', 'also', 'vs', 'q'}


def _fej_elott(t, o):
    """A törzsfej mondat-, bekezdés- vagy tagmondat-határon áll („; ”, „— ”, „) ”, mondatvégi pont) — nem „i.e. Niph`al”, „(c. Niph`al”."""
    pre = t[:o]
    if not pre.strip():
        return True
    if re.search(r'[;—)]\s$', pre):
        return True
    m = re.search(r'(\S+)\.\s$', pre)
    if not m:
        return False
    if m.group(1).endswith(')'):
        return True                  # „(compare … Qal 1 c). Haph`el …”: a zárójeles mondat vége
    return m.group(1).lower() not in _NEM_MONDATHATAR and (len(m.group(1)) > 2 or m.group(1).isdigit())


def _torzs_nev(nev, aram):
    """A felismert törzsnév (teljes vagy rövidített) a 2.30 útvonal-alakjára („Pi'el”); ismeretlen → None."""
    n = nev.rstrip('.')
    if nev.endswith('.'):
        if n == 'Hithpa':
            return "Hithpa'al" if aram else "Hithpa'el"
        return _TORZS_ROV.get(n)
    return B.TORZS_KANON.get(n, n).replace('`', "'")


def torzs_fejek(szoveg, aram=False):
    """[(eltolás, törzs)] — a szövegben álló, a 2.30 által fel nem ismert törzsfej-jelöltek (N212 (1))."""
    t = szoveg.translate(_ATIR)
    ki = []
    for m in _TORZS_FEJ_MINTA.finditer(t):
        n = _torzs_nev(m.group('nev'), aram)
        if n and _fej_elott(t, m.start('nev')):
            ki.append((m.start('nev'), n))
    return ki


def _folytatas(sor, elozo, logikai):
    """A bekezdés az előző szakasz folytatása-e („… (compare Hithpa. … </p><p>Qal Imperfect above) 2Kin”): a közös szabály
    (`eszkozok/bdb_folytatas.py`; F241-KI23.21) a `folytatas` jel és a szövegbeli bizonyíték szerint. `elozo`: az előző sor, `logikai`:
    az előző logikai szakasz szövege. Amíg a táblában nincs `folytatas` oszlop, a régi, helyi zárójel-szabály él."""
    if FOLY.OSZLOP in sor:
        return FOLY.folytatas_e(sor) or bool(FOLY.bizonyitek(logikai, sor))
    szoveg = sor['szoveg']
    return elozo.count('(') > elozo.count(')') or (')' in szoveg and ('(' not in szoveg or szoveg.index(')') < szoveg.index('(')))


_HIVATKOZAS = re.compile(r'\d+:\d+|(?:Gen|Exod|Lev|Num|Deut|Josh|Judg|Ruth|[12]Sam|[12]Kin|[12]Chr|Ezra|Neh|Est|Job|Psa|Prov|Eccl|Song|Isa|Jer|Lam|Ezek|Dan|Hosea|Joel|Amos|Obad|Jonah|Mic|Nah|Hab|Zeph|Hag|Zech|Mal)\s+\d')


# a szó előre összetett שׁ/שׂ-sel is kezdődhet (F241-KI23.7: a „׳שׁ” → „שׁ׳” csere után a H8206 1. jelentése a fejbe esett volna)
_EGYES_JEL = re.compile(r'(?<=[\s,;א-ת])(1)\.?\s+(?=[a-z֐-׿\ufb1d-\ufb4f])')


def osszegzo_sorok(sorok):
    """N212 (3): azok a sorindexek, amelyek a szócikk fejének számozott összefoglalójához tartoznak: egy törzsön/részen belül
    a számozott pontok sora (csak egész szám, betű nélkül), amely után ugyanott a számozás 1-ről újraindul."""
    ki = set()
    sor = []                      # az aktuális sorozat: (index, szám) azonos (szakasz, rész, 1. szegmens) kulccsal

    def glossza(i, utolso):
        # az összefoglaló sora csak rövid glossza: igehely-hivatkozás nincs benne (az utolsó sor az első „—”-ig; a „—” utáni
        # alaklista hivatkozásai a fejhez tartoznak)
        t = sorok[i]['szoveg']
        if utolso:
            t = t.split('—', 1)[0]
        return not _HIVATKOZAS.search(t)
    kulcs = None
    for i, x in enumerate(sorok):
        if x['jelolo'] in ('fej', 'cim', 'section', 'remarks', 'alcimszo'):
            sor, kulcs = [], None
            continue
        if x['jelolo'] != 'point':
            continue
        r = (x['utvonal'].split('/') + ['-', '-', '-'])[:3]
        k = (x['szakasz'], x['resz'], r[0])
        if r[1] == '-' or not r[1].isdigit():
            sor, kulcs = [], k          # törzs- vagy más fej: új sorozat
            continue
        n = int(r[1])
        if kulcs != k:
            sor, kulcs = [], k
        if n == 1 and len(sor) >= 2 and all(x_ == y_ + 1 for (_, x_), (_, y_) in zip(sor[1:], sor[:-1])) and sor[0][1] == 1:
            # a számozás újraindul („1 … 2 …; — forms; — 1 …”): az eddigi puszta számozott sorok az összefoglaló
            if all(glossza(j, j == sor[-1][0]) for j, _ in sor):
                ki.update(j for j, _ in sor)
            sor = []
        if r[2] != '-':
            continue                    # betűs alpont: nem része a puszta számsorozatnak
        sor.append((i, n))
    return ki


TABLA_JAVITASOK = {'osszegzo', 'egyenlo', 'torzsfej', 'egyes'}      # mérési kapcsoló (N212); alapból mind


VART_TAV = 200   # F240 L5: ennél messzebb a várt pozíciótól a kurzor utáni találat gyanús (karakter)
TAVOL_HATAR = 600  # F240 L5 (javítókör): ennél messzebb a választott hely a várttól: kétes illesztés (`jp_tavol`)


class TablaPont:
    """Egy Strong táblaszövege és a hivatkozások leképezése rá."""

    def __init__(self, sorok, en_hossz=None):
        self.en_hossz = en_hossz               # F240 L5: az angol szócikk hossza (a várt táblapozícióhoz)
        if any(FOLY.folytatas_e(x) for x in sorok):
            sorok = FOLY.utvonal_oroklo(sorok)     # a `folytatas` jelű sor a logikai szakasza útvonalán (F241-KI23.21)
        self.darabok, self.fejek = [], []      # (kezdet, a 2.30 sorának `sorszam`-a) ; (abszolút eltolás, útvonal, szakasz, rész)
        p, alcim, fo = 0, '', ''
        szoveg = []
        self.javitott = collections.Counter()   # a javítások alkalmazásainak száma (a teszt rögzíti)
        osszegzo = osszegzo_sorok(sorok) if 'osszegzo' in TABLA_JAVITASOK else set()
        aram = any(x['utvonal'].split('/')[0].split('.')[0] in _ARAMI for x in sorok)
        logikai = ''                           # az előző logikai szakasz szövege
        eff, ovr, elozo = 'fej', None, ''     # az előző sor tényleges útvonala; (régi törzs, új törzs); az előző sor szövege
        egyes = None                           # (4) a fej sorában álló, külön sorra nem bontott 1. jelentés: (abszolút eltolás, szakasz, rész)
        for i, x in enumerate(sorok):
            if x['alszocikk'] == '0' and x['szakasz']:
                fo = x['szakasz']
            if x['jelolo'] == 'alcimszo':
                # jelöletlen alcímszó: héber címszóval nyíló sor (h:<váz>); a héber címszó nélküli `sub1` bekezdés (H5704
                # „preposition as far as …”) a fő címszó szakaszát viszi tovább
                m = re.match(r'\[?(' + HB_SZO.pattern + ')', x['szoveg'])
                alcim = 'h:' + B._kons(m.group(1)) if m else fo
            elif x['alszocikk'] == '0':
                alcim = ''
            szak = x['szakasz'] or alcim
            t = ' '.join(y for y in (x['jel'], x['szoveg']) if y) + ' '
            kezd = p
            eltol = len(x['jel']) + 1 if x['jel'] else 0
            ut = x['utvonal']
            seg0 = ut.split('/')[0]
            torzs_sor = x['jelolo'] == 'point' and seg0.split('.')[0] not in ('', '-', 'cim', 'fej') and not seg0[:1].isdigit() \
                and (ut.split('/') + ['-'])[1] == '-'
            if x['jelolo'] in ('fej', 'cim', 'section', 'alcimszo'):
                ovr = None
            elif torzs_sor and ovr and seg0.split('.')[0] != ovr[0]:
                ovr = None
            if 'egyenlo' in TABLA_JAVITASOK and torzs_sor and elozo.rstrip().endswith('=') and eff not in ('fej', ''):
                # (2) „= Qal:”: nem új törzs, hanem hivatkozás; a hely az előző sor pontján marad
                ovr = (seg0.split('.')[0], eff.split('/')[0].split('.')[0])
                ut = eff
                self.javitott['egyenlo'] += 1
            elif ovr and seg0.split('.')[0] == ovr[0]:
                ut = '/'.join([seg0.replace(ovr[0], ovr[1], 1)] + ut.split('/')[1:])
            if i in osszegzo:
                # (3) a fej összefoglaló sora: a számozott mini-glossza és az alaklista a fejhez (vagy a törzs fejéhez) tartozik
                r0 = ut.split('/')[0]
                ut = 'fej' if r0 in ('-', '') else r0 + '/-/-'
                self.javitott['osszegzo'] += 1
            if 'torzsfej' in TABLA_JAVITASOK and x['jelolo'] == 'bekezdes' and not _folytatas(x, elozo, logikai):
                # (1) a bekezdés elején álló, fel nem ismert törzsfej
                for o, n in torzs_fejek(x['szoveg'], aram)[:1]:
                    if o == 0 and n != eff.split('/')[0].split('.')[0]:
                        ovr = (eff.split('/')[0].split('.')[0] or '-', n)
                        ut = n + '/-/-'
                        self.javitott['torzsfej'] += 1
            if 'egyes' in TABLA_JAVITASOK:
                if x['jelolo'] in ('fej', 'alcimszo'):
                    m1 = _EGYES_JEL.search(x['szoveg'])
                    egyes = (kezd + eltol + m1.start(1), szak, x['resz']) if m1 else None
                elif x['jelolo'] == 'point' and egyes:
                    r2 = (ut.split('/') + ['-', '-'])[:2]
                    if r2 == ['-', '2'] and egyes[1:] == (szak, x['resz']):
                        # (4) a fej sora az 1. jelentéssel nyit („1. proper name … 2. adjective”), a 2.30 az 1-et nem bontotta ki
                        self.fejek.append((egyes[0], '-/1/-', szak, x['resz']))
                        self.javitott['egyes'] += 1
                    egyes = None
                elif x['jelolo'] != 'bekezdes':
                    egyes = None
            self.fejek.append((kezd, ut, szak, x['resz']))
            for f in (x.get('belso_fejek') or '').split(';'):
                if f:
                    o, _j, u = f.split('|', 2)
                    if ovr and u.split('/')[0].split('.')[0] == ovr[0]:
                        u = '/'.join([u.split('/')[0].replace(ovr[0], ovr[1], 1)] + u.split('/')[1:])
                    self.fejek.append((kezd + eltol + int(o), u, szak, x['resz']))
            if 'torzsfej' in TABLA_JAVITASOK and x['jelolo'] in ('point', 'bekezdes'):
                aktualis = eff.split('/')[0].split('.')[0]
                for o, n in torzs_fejek(x['szoveg'], aram):
                    if o > 0 and n != aktualis:
                        self.fejek.append((kezd + eltol + o, n + '/-/-', szak, x['resz']))
                        ovr = (aktualis or '-', n)
                        aktualis = n
                        ut = n + '/-/-'
                        self.javitott['torzsfej'] += 1
            self.darabok.append((kezd, x.get('sorszam', '')))
            eff = ut
            logikai = FOLY.osszefuz((logikai if FOLY.folytatas_e(x) else '', t))
            elozo = x['szoveg']
            szoveg.append(t)
            p += len(t)
        self.t = ''.join(szoveg)
        self.fejek.sort(key=lambda f: f[0])
        self.tagolt = any(_ut3(u) != 'fej' for _k, u, _s, _r in self.fejek)
        self.kurzor, self.utolso = 0, None

    def keres(self, h):
        """-> (abszolút pozíció, illeszkedett-e)."""
        nyers = (h.get('nyers_tabla') or h['nyers']).strip().lstrip(', ').strip()
        if not nyers:
            return self.utolso, False
        if h['konyv_mod'] == 'folytatas' and self.utolso is not None and ':' not in nyers:
            m = re.compile(r'(?<![\d:])%s(?![\d:])' % re.escape(nyers)).search(self.t, self.utolso, self.utolso + 40 + len(nyers))
            if m:
                self.utolso = m.start()
                self.kurzor = m.end()
                return m.start(), True
        # F240 L5 (a tehóm „örvény · 5” esete): a tábla szövege (a nyers JSON) a hivatkozás könyvét néha másként írja
        # („Isa 71:20” a „Psa 71:20” helyett); a csak előre kereső kurzor ilyenkor a szöveg egy későbbi, azonos
        # hivatkozására ugrott (H8415: az 5. jelentés „Psa 71:20”-ára), és onnan minden további hivatkozás a beragadt
        # pozíciót örökölte. Javítás: több előfordulás közül a várt pozícióhoz (az angol pozíció arányos képe) legközelebbi,
        # ha a kurzor utáni első messze esik; nem talált hivatkozás a várt pozíciót kapja, nem a legutóbbi ugrást.
        vart = int(h['poz'] * len(self.t) / self.en_hossz) if self.en_hossz and h.get('poz') is not None else None
        k = self.t.find(nyers, self.kurzor)
        if vart is not None:
            jeloltek, i = [], self.t.find(nyers)
            while i >= 0:
                jeloltek.append(i)
                i = self.t.find(nyers, i + 1)
            if jeloltek:
                legjobb = min(jeloltek, key=lambda x: abs(x - vart))
                if k < 0 or (abs(k - vart) > VART_TAV and abs(legjobb - vart) < abs(k - vart)):
                    k = legjobb
        if k < 0 and vart is not None:
            # F240.L7 (javítókör): a tábla nyers szövege a hivatkozás könyvét néha másként írja, mint a javított forrás
            # („Isa 4:3” a „Josh 4:3” helyett); ilyenkor a fejezet:vers a várt pozíció közelében is azonosít.
            cv = re.search(r'\d+:\d+$', nyers)
            if cv:
                jelolt = [m.start() for m in re.finditer(r'(?<![\d:])%s(?![\d])' % re.escape(cv.group(0)), self.t)]
                # a kurzor utáni előfordulás előnyben (ugyanaz a vers a szócikkben többször is állhat: fej és jelentés)
                elore = [x for x in jelolt if x >= self.kurzor and abs(x - vart) <= VART_TAV]
                if elore or jelolt:
                    legjobb = min(elore or jelolt, key=lambda x: abs(x - vart))
                    if abs(legjobb - vart) <= VART_TAV:
                        k = legjobb
                        nyers = cv.group(0)
        if k < 0:
            return (vart if vart is not None else self.utolso), False
        # a választott hely messze esik a várttól: az illesztés gyanús (a sor `ketes:jp_tavol`), a 48. kapu méri
        self.tavol = vart is not None and abs(k - vart) > TAVOL_HATAR
        self.kurzor = k + len(nyers)
        self.utolso = k
        return k, True

    def sor_sorszam(self, poz):
        """A 2.30 annak a sorának a `sorszam`-a, amelyben a táblaszöveg `poz` pozíciója áll; '' pozíció vagy sor nélkül."""
        if poz is None:
            return ''
        i = bisect.bisect_right([d[0] for d in self.darabok], poz) - 1
        return self.darabok[i][1] if i >= 0 else ''

    def pont(self, poz):
        """-> (szakasz, rész, útvonal, határ-közeli-e) a pozíción."""
        if poz is None:
            return '', '', 'fej', True
        f = None
        hatar = False
        for i, x in enumerate(self.fejek):
            if x[0] <= poz:
                f = x
            else:
                hatar = x[0] - poz <= 3
                break
        if f is None:
            return '', '', 'fej', True
        ut = _ut3(f[1])
        if ut == 'fej' and not self.tagolt:
            ut = 'tagolatlan'
        return f[2], f[3], ut, hatar or poz - f[0] <= 3


def _fo3(szak, resz, ut):
    sz = szak if re.match(r'^(?:I{1,3}|IV|V|VI)$', szak or '') else ''
    r = [x.replace('`', "'") for x in (ut or '').split('/') if x not in ('', '-')]
    while r and r[-1] in ('fej', 'tagolatlan'):
        r.pop()
    if len(r) == 1 and not re.match(r'^\d|^[a-z]$', r[0]):
        r = []
    return sz, resz or '', r


def tanu_elter(tabla, szelet):
    """P2 (b): a két fő mutató nem azonos, és egyik sem előtagja a másiknak."""
    a, b = _fo3(*tabla), _fo3(*szelet)
    if a[:2] != b[:2]:
        return True
    x, y = a[2], b[2]
    n = min(len(x), len(y))
    return x[:n] != y[:n]


def _hivatkozas_opkodok(hiv, tabla):
    """A két hivatkozássor illesztése: előbb a könyv is számít, és csak a közte maradó szakaszok illeszkednek a fejezet:vers
    kulccsal. (F241-KU28.7: „Ho 1:1 Jo 1:1 Mi 1:1 Zp 1:1”, ahol a TSV-szövegből a Mikeás hiányzik: a könyv nélküli kulcs a
    Hóseást a Jóelhez, a Jóelt a Mikeáshoz párosította.)"""
    def opk(a, b):
        return difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes()
    ki = []
    for tag, i1, i2, j1, j2 in opk([(h['konyv'], h['c'], h['v']) for h in hiv], [(h['konyv'], h['c'], h['v']) for h in tabla]):
        if tag != 'replace':
            ki.append((tag, i1, i2, j1, j2))
            continue
        ki += [(g, i1 + a1, i1 + a2, j1 + b1, j1 + b2) for g, a1, a2, b1, b2 in
               opk([(h['c'], h['v']) for h in hiv[i1:i2]], [(h['c'], h['v']) for h in tabla[j1:j2]])]
    return ki


def _egyenetlen_par(hiv, tabla, i1, i2, j1, j2):
    """{TSV-index: tábla-index} egy eltérő hosszúságú `replace` szakaszban (F241-KU28.9: a 2. adag után a Dán „2:46” és a
    „Psalm 40:109” elvesztette a javított párját, mert a javított szövegben eggyel több hivatkozás áll mellettük). A közvetlenül
    előtte álló tábla-hivatkozás ismétlése kimarad („2:41. 2:41”); pár csak az lehet, amelyik a könyv, fejezet, vers közül
    legalább kettőben egyezik; ha a maradék hossza nem egyenlő, csak az egyetlen legjobb jelölt, sorrendben."""
    k = lambda h: (h['konyv'], h['c'], h['v'])
    pont = lambda i, j: sum(a == b for a, b in zip(k(hiv[i]), k(tabla[j])))
    jelolt = [j for j in range(j1, j2) if not (j and k(tabla[j]) == k(tabla[j - 1]))]
    if len(jelolt) == i2 - i1:
        return {i: j for i, j in zip(range(i1, i2), jelolt) if pont(i, j) >= 2}
    par = {}
    for i in range(i1, i2):
        szabad = [j for j in jelolt if not par or j > max(par.values())]
        legjobb = max((pont(i, j) for j in szabad), default=0)
        nyertes = [j for j in szabad if pont(i, j) == legjobb]
        if legjobb >= 2 and len(nyertes) == 1:
            par[i] = nyertes[0]
    return par


def tabla_hivatkozas_javit(hiv, sorok):
    """Az angol TSV-szöveg hivatkozásai (`hiv`) a gondozott szakasztábla (`sorok`) versére: a tábla szövegének hivatkozásai a
    TSV-ével sorrendben illesztve (`_hivatkozas_opkodok`); ahol a párosított hivatkozás verse (könyv,
    fejezet, vers) eltér, a tábla verse áll (az `eredet`-től függetlenül; a `nyers` a forrás alakja marad). A párosított
    tábla-hivatkozás eltérő nyers alakja `nyers_tabla` mezőben megy tovább: a `TablaPont.keres` azt keresi a táblában. Az `eredet`
    csak jelöl: a `forras_javitas` okkód a `hivatkozas_kezi` osztályú sor annak a hivatkozásának jár, amelynek a fejezete, verse
    vagy kiírt könyve ténylegesen eltér, valamint a róla öröklő könyv nélküli helyeknek; az örökölt könyv eltérése javított
    előzmény nélkül nem jelöl."""
    darabok, hatarok, p = [], [], 0
    for x in sorted(sorok, key=lambda x: int(x['sorszam'])):
        t = B.lapit(' '.join(y for y in (x.get('jel') or '', x.get('szoveg') or '') if y))
        if not t:
            continue
        p += 1 if darabok else 0
        hatarok.append((p, p + len(t), JAVITOTT_OSZTALY in (x.get('eredet') or '')))
        darabok.append(t)
        p += len(t)
    tabla = B.hivatkozasok(' '.join(darabok))
    kezdetek = [h[0] for h in hatarok]
    kezi = lambda h: hatarok[max(0, bisect.bisect_right(kezdetek, h['poz']) - 1)][2]
    op = _hivatkozas_opkodok(hiv, tabla)
    par = {i: j for tag, i1, i2, j1, j2 in op if tag in ('equal', 'replace') and i2 - i1 == j2 - j1
           for i, j in zip(range(i1, i2), range(j1, j2))}
    for tag, i1, i2, j1, j2 in op:
        if tag == 'replace' and i2 - i1 != j2 - j1:
            par.update(_egyenetlen_par(hiv, tabla, i1, i2, j1, j2))
    hiv = list(hiv)
    javitott_lanc = False          # a legutóbbi kiírt könyvű hivatkozás javított-e (a róla öröklő hely verse vele együtt javul)
    for i, r in enumerate(hiv):
        kiirt = r.get('konyv_mod') == 'kiirt'
        if kiirt:
            javitott_lanc = False
        if i not in par:
            continue
        t = tabla[par[i]]
        if t['nyers'] != r['nyers']:
            r = hiv[i] = dict(r, nyers_tabla=t['nyers'])
        if not t['konyv'] or (t['konyv'], t['c'], t['v']) == (r['konyv'], r['c'], r['v']):
            continue
        # sajtóhiba-jelölés: a saját fejezet:vers vagy kiírt könyv hibás, vagy a könyv egy javított hivatkozásról öröklődik
        mas_konyv = t['konyv'] != r['konyv']
        javitott = (kezi(t) and ((t['c'], t['v']) != (r['c'], r['v'])
                                 or (mas_konyv and kiirt and t.get('konyv_mod') == 'kiirt'))) \
            or (mas_konyv and not kiirt and javitott_lanc)
        if javitott and kiirt:
            javitott_lanc = True
        hiv[i] = dict(r, c=t['c'], v=t['v'], konyv=t['konyv'], **({'forras_javitas': True} if javitott else {}))
    return hiv


def fajl_hash(ut):
    """A fájl tartalmának sha256-ja LF-re normalizált szövegből (ELLENOR_F99 3.: a repó core.autocrlf=true-val megy, a `*.py` munkafa-
    példánya platformonként CRLF vagy LF; a hash így checkouttól függetlenül azonos)."""
    with open(ut, 'rb') as f:
        adat = f.read()
    return hashlib.sha256(adat.replace(b'\r\n', b'\n')).hexdigest()[:12]


def fajlok_hash(utak):
    """Több fájl együttes hash-e (a fájlnevek sorrendjében, LF-re normalizálva)."""
    h = hashlib.sha256()
    for ut in sorted(utak):
        h.update(os.path.basename(ut).encode('utf-8') + b'\0' + fajl_hash(ut).encode('ascii') + b'\n')
    return h.hexdigest()[:12]


# ELLENOR_F99 4.: a kód-hash a tábla előállításában részt vevő minden kódot fed
KOD_FAJLOK = [os.path.join(D, 'bdb_szelet.py'), os.path.abspath(__file__), os.path.join(REPO, 'eszkozok', 'bdb_konyv_javit.py'),
              os.path.join(REPO, 'eszkozok', 'normalizal.py'), os.path.join(D, 'bdb_sefaria_tanu.py'),
              os.path.join(REPO, 'eszkozok', 'bdb_folytatas.py')]


def macula_fajlok():
    k = os.path.join(REPO, 'konkordancia')
    return [os.path.join(k, f) for f in sorted(os.listdir(k)) if f.startswith('Macula_heber_') and f.endswith('.tsv')]


def tsv_sorok(ut):
    fej, ki = None, []
    with open(ut, encoding='utf-8', newline='') as f:
        for sor in f:
            if sor.startswith('#'):
                continue
            m = sor.rstrip('\n').split('\t')
            if fej is None:
                fej = m
                continue
            ki.append(dict(zip(fej, m)))
    return ki


def betolt():
    en = {d['Strong_padded']: d['Teljes_szocikk'] for d in tsv_sorok(BDB_EN)}
    lem = {}
    with open(STRONG_SZOTAR, encoding='utf-8', newline='') as f:
        for i, sor in enumerate(f):
            if i == 0 or sor.startswith('#'):
                continue
            m = sor.rstrip('\n').split('\t')
            if len(m) > 1:
                lem.setdefault(m[0], m[1])
    bdb_id = collections.defaultdict(list)
    for d in tsv_sorok(OSHL_INDEX):
        if d['strong'] != '—' and d['bdb_id'] != '—' and d['bdb_id'] not in bdb_id[d['strong']]:
            bdb_id[d['strong']].append(d['bdb_id'])
    vm_karoli, vm_mt = set(), VersTabla()
    for d in tsv_sorok(KAROLI):
        vm_karoli.add(d['Igehely'])
    for d in tsv_sorok(VERSMEGF):
        if d['igehely_mt']:
            k = d['igehely_karoli'].rsplit(' ', 1)[0]
            vm_mt['%s %s' % (k, d['igehely_mt'])] = d['igehely_karoli']
        elif 'NYITOTT' not in d['megjegyzes']:
            vm_mt.azonos.add(d['igehely_karoli'])
    elvetett = set()
    for d in tsv_sorok(F85_ELVETVE):
        elvetett.add((d['konyv'], int(d['fejezet'])))
    f85 = collections.defaultdict(set)
    for d in tsv_sorok(F85_ESETLISTA):
        m = re.search(r'WLC=(\S+ \d+:\d+) J=([\d.]+)', d.get('igazolas', ''))
        if m and d['tipus'] in ('eltolas', 'osszevonas_2_1') and float(m.group(2)) >= 0.5:
            f85[m.group(1)].add(d['karoli_vers'])
    f85 = {k: next(iter(v)) for k, v in f85.items() if len(v) == 1}
    tahot = collections.defaultdict(set)
    for d in tsv_sorok(TAHOT):
        m = re.match(r'^H0*(\d+)', d.get('Strong-szám', ''))
        if m:
            tahot[d['Igehely']].add(int(m.group(1)))
    return en, lem, bdb_id, vm_karoli, vm_mt, elvetett, tahot, f85


# A Károli-szöveg (Karoli_1908.tsv) és a versmegfeleltetés a Siralmakat „Sir”-nek írja, a könyvalak-tábla (LEK) „JSir”-nek: a Károli-vers
# a Karoli_1908 kulcsa (link a szerverre), az MT-vers a LEK alakja.
KAROLI_KONYV = {'JSir': 'Sir'}


class VersTabla(dict):
    """{MT-vers: Károli-vers} a versmegfeleltetés kitöltött soraiból; `azonos`: az üres `igehely_mt`-jű, vagyis azonos számú versek
    (a nyitott sor — Neh 7:68 — nélkül)."""

    def __init__(self):
        super().__init__()
        self.azonos = set()


def verstabla_szerint(vm_mt, vm_karoli, mt, kar, vmod, kieg):
    """(karoli_vers, vers_feloldas, okkod_kieg) a versmegfeleltetés szerint, ha az mást mond, mint a `kar`; egyezésnél és ahol a tábla
    hallgat (pl. a két MT-verset fedő Károli-vers második fele), a bemenet változatlan."""
    if vmod == 'nem_letezo_vers':
        return kar, vmod, kieg
    konyv, cv = mt.rsplit(' ', 1)
    kulcs = '%s %s' % (KAROLI_KONYV.get(konyv, konyv), cv)
    cel = vm_mt.get(kulcs) or (kulcs if kulcs in vm_mt.azonos else '')
    if not cel or cel == kar or cel not in vm_karoli:
        return kar, vmod, kieg
    kieg = ','.join(x for x in kieg.split(',') if x and x not in ('nincs_karoli', 'karoli_vers_nem_letezik', 'tobb_karoli_vers',
                                                                  'karoli_tahot'))
    return cel, 'azonos_verstabla' if cel == kulcs else 'atkulcsolt_verstabla', kieg


def mt_karoli(K, versek, mt2k, vm_karoli, vm_mt, elvetett, konyv, c, v):
    """-> (mt_vers, karoli_vers, vers_feloldas, okkod_kieg)"""
    mt = '%s %d:%d' % (konyv, c, v)
    kk = KAROLI_KONYV.get(konyv, konyv)
    if v not in versek.get(konyv, {}).get(c, ()):
        return mt, '', 'nem_letezo_vers', 'nem_letezo_vers'
    if (konyv, c) in elvetett:
        kar = {(kk, c, v)}
        mod = 'azonos_f85'
    else:
        kar = set(mt2k.get((konyv, c, v), set()))
        mod = None
    if not kar:
        return mt, '', 'nincs_karoli', 'nincs_karoli'
    jel = sorted(kar, key=lambda x: (x[1], x[2]))
    karoli = '%s %d:%d' % jel[0]
    kieg = 'tobb_karoli_vers' if len(jel) > 1 else ''
    if mod is None:
        mod = 'azonos' if karoli == '%s %d:%d' % (kk, c, v) else 'atkulcsolt'
    mtk = '%s %d:%d' % (kk, c, v)
    if mtk in vm_mt and vm_mt[mtk] != karoli:
        mod = 'atkulcsolt_bizonytalan'
    if karoli not in vm_karoli:
        return mt, '', 'nincs_karoli', 'karoli_vers_nem_letezik'
    return mt, karoli, mod, kieg


def tahot_igazol(K, versek, mt2k, vm_karoli, vm_mt, elvetett, f85, tahot, strong, konyv, c, v):
    """A TAHOT a hely Károli-versében (annak híján az azonos számú versben) hordozza-e a Strong-számot (a DT-F99k mintája)."""
    _mt, _kar, _vm, _k = mt_karoli(K, versek, mt2k, vm_karoli, vm_mt, elvetett, konyv, c, v)
    _kar = f85.get(_mt) or EZS3.get(_mt) or _kar or '%s %d:%d' % (KAROLI_KONYV.get(konyv, konyv), c, v)
    return int(re.match(r'^H0*(\d+)', strong).group(1)) in tahot.get(_kar, ())


def orokles_tahot(h, strong, igazol, versek, osz):
    """F202.3 (C5; N141, N101): a nem létező fejezetre öröklődő, könyvnév nélküli hely (`orokles_hibas`) feloldása, csak TAHOT-
    igazolással. Jelöltek sorrendben: (1) ha a hely egyfejezetes könyvről öröklődik („Obadiah 6, … 49:18; 49:9”, H6215; „Obadiah
    13 … 46:12; 46:14”, H0343: a forrás az Abdiás-verset az előző Jeremiás-fejezet számával írja), az egyfejezetes könyv 1:v verse;
    (2) a szócikkben korábban kiírt többi bibliai könyv, a legutóbbi elöl, ahol a c:v vers létezik. Az első, amelynek versében a
    TAHOT a Strong-számot hordozza: (könyv, c, v); különben None (a sor `orokles_hibas` marad)."""
    jel = []
    e = h.get('egyfej_konyv')
    if e in osz and h['v'] in versek.get(e, {}).get(1, ()):
        jel.append((e, 1, h['v']))
    for k in h.get('korabbi_konyvek', ()):
        if k in osz and h['v'] in versek.get(k, {}).get(h['c'], ()):
            jel.append((k, h['c'], h['v']))
    return next((j for j in jel if igazol(*j)), None)


def general(ts, strongok=None, sefaria_tanu=None):
    """A tábla sorai (és a kód-hash); `strongok`: csak ezek a szócikkek (tesztekhez); `sefaria_tanu`: None = a SEFARIA_TANU
    kapcsoló, True/False = erre a futásra (F197)."""
    tanu = ST.tanu_betolt(SEFARIA_TABLA) if (SEFARIA_TANU if sefaria_tanu is None else sefaria_tanu) else None
    K = B._konyvtabla()
    en, lem, bdb_id, vm_karoli, vm_mt, elvetett, tahot, f85 = betolt()
    versek, _, mt2k = K.macula_betolt()
    osz = set(K.OSZ)
    modhash = '+'.join(fajl_hash(u) for u in KOD_FAJLOK)
    tabla = tabla_betolt()
    sorok = []
    hasznalt_kulcs = set()
    jp_kezi = dict(JELENTESPONT_KEZI)
    for d in tsv_sorok(JP_KEZI_TABLA):
        jp_kezi[(d['strong'], int(d['poz']))] = (d['szakasz'], d['resz'], d['utvonal'], d['indok'])
    lovak, nyitott_szam = collections.Counter(), collections.Counter()
    for strong in sorted(strongok if strongok is not None else en):
        szoveg = en[strong]
        r = B.szeletel(szoveg, lem.get(strong, ''))
        savok = B.csomopont_savok(szoveg, r)
        # a szakaszok sávja: a csomópontokon kívüli hivatkozás a saját szakaszának „fej”-e, vagy „tagolatlan”, ha a szakaszban nincs
        # törzs, számozott jelentés vagy alpont (F99 M2 újramérés előtt: a szakasz a kulcs része)
        szsav = B.szakasz_savok(szoveg, r)
        # F103: a használati csoportok sávjai (a csoportbontás a csomópontokra `csop` listát tesz; a fenti sávokat nem érinti)
        csav = B.csoport_savok(szoveg, B.csoport_bont(r, 'en'))
        # DT-F99g (felhasználó, 2026-10-15): a kód-hash csak a fájl fejlécében áll; a sor a forrásra és a generátorra hivatkozik
        prov = 'scope=%s | forras=bdb_vers_jelentes.py (fejléc) | ts=%s' % (strong, ts)
        tp = TablaPont(tabla.get(strong, []), len(szoveg))
        for n, h in enumerate(tabla_hivatkozas_javit(B.hivatkozasok(szoveg), tabla.get(strong, [])), 1):
            # a szeletelő pontja: csak tanú (P2), a döntés a tábláé (DT-F185a)
            t_cimke, t_ut = B.jelentespont(h['poz'], savok, szsav)
            t_szak, t_resz = B.szakasz_bont(t_cimke)
            if t_ut == '-/-':
                tag = next((t for a, b, c, t in szsav if a <= h['poz'] < b), True)
                t_ut = 'fej' if tag else 'tagolatlan'
            tp.tavol = False
            tpoz, illeszt = tp.keres(h)
            szak, resz, ut, hatar = tp.pont(tpoz)
            szakasz_sorszam = tp.sor_sorszam(tpoz) if illeszt else ''
            if not tabla.get(strong):
                # a Strong nincs a 2.30-ban: nincs tábla-pont (explicit hiány), a sor `ketes`
                szak, resz, ut, illeszt = '', '', 'fej', False
            ketes = []
            if not illeszt:
                ketes.append('jp_illesztes')
            elif tanu_elter((szak, resz, ut), (t_szak, t_resz, t_ut)):
                ketes.append('jp_tanu_elter')
            elif hatar:
                ketes.append('jp_hatar')
            elif getattr(tp, 'tavol', False):
                ketes.append('jp_tavol')
            kezi = jp_kezi.get((strong, h['poz']))
            hasznalt_kulcs.add((strong, h['poz']))
            if kezi:
                szak, resz, ut = kezi[:3]
                ketes = []
            cimke = szak + (B.RESZ_SEP + resz if resz else '')
            ok = h['okkod']
            mt = kar = ''
            vmod = ''
            kmod = h['konyv_mod']
            if ok == 'nem_bibliai' and h.get('alt_konyv') in osz and h['c'] in versek.get(h['alt_konyv'], {}):
                # F102 (c) (ELLENOR_F99 12.: H2623 „116:15”, „149:1, 5, 9”; H4912 „1:1”): a nem bibliai jelölőről öröklődő könyv
                # helyett a jelölő előtti utolsó bibliai könyv, ha a TAHOT a versben hordozza a Strong-számot (a DT-F99k mintájára);
                # különben a sor nem bibliai (szűrt) marad
                alt = h['alt_konyv']
                _mt, _kar, _vm, _k = mt_karoli(K, versek, mt2k, vm_karoli, vm_mt, elvetett, alt, h['c'], h['v'])
                _kar = f85.get(_mt) or EZS3.get(_mt) or _kar or '%s %d:%d' % (KAROLI_KONYV.get(alt, alt), h['c'], h['v'])
                if int(re.match(r'^H0*(\d+)', strong).group(1)) in tahot.get(_kar, ()):
                    h = dict(h, konyv=alt, okkod='')
                    ok = 'orokles_nem_bibliai_utan'
            if (h['konyv'] and kmod in ('orokolt', 'folytatas') and h['konyv'] in osz and ok not in SZURENDO
                    and h['c'] not in versek.get(h['konyv'], {})):
                # F99 M2 (felhasználó, 2026-10-15, seed-100 M013 „Malachi 3:20 … 143:1”): nem létező fejezetre a könyv nem öröklődik;
                # a sor bizonytalan (`orokles_hibas`), könyv és vers nélkül
                h = dict(h, konyv=None)
                ok = 'orokles_hibas'
                kmod = 'feloldhatatlan'
            elif ok == 'orokles_egyfejezetes' and h['konyv'] in osz:
                # F102 (b): az egyfejezetes könyvet átugró öröklés (seed-101 M092) csak a TAHOT igazolásával áll (a DT-F99k mintájára):
                # a Károli-vers (annak híján az azonos számú vers) hordozza a Strong-számot. Különben a sor marad `orokles_hibas`:
                # az Abdiás utáni könyv nélküli hely a TSV-ben gyakran fejezetszámmal elrontott Abdiás-vers („Obadiah 6, … 49:18”, H6215)
                _mt, _kar, _vm, _k = mt_karoli(K, versek, mt2k, vm_karoli, vm_mt, elvetett, h['konyv'], h['c'], h['v'])
                _kar = f85.get(_mt) or EZS3.get(_mt) or _kar or '%s %d:%d' % (KAROLI_KONYV.get(h['konyv'], h['konyv']), h['c'], h['v'])
                if int(re.match(r'^H0*(\d+)', strong).group(1)) not in tahot.get(_kar, ()):
                    h = dict(h, konyv=None)
                    ok = 'orokles_hibas'
                    kmod = 'feloldhatatlan'
            if ok == 'orokles_hibas':
                fel = orokles_tahot(h, strong, lambda kv, c, v: tahot_igazol(K, versek, mt2k, vm_karoli, vm_mt, elvetett, f85,
                                                                             tahot, strong, kv, c, v), versek, osz)
                if fel:
                    h = dict(h, konyv=fel[0], c=fel[1], v=fel[2])
                    ok, kmod = 'orokles_tahot', 'orokolt'
            if (strong, h['poz']) in FORRAS_HIBA:
                ok = ok + ',forras_hiba' if ok else 'forras_hiba'
            if h.get('forras_javitas'):
                ok = ok + ',forras_javitas' if ok else 'forras_javitas'
            if kezi:
                ok = ok + ',jp_kezi' if ok else 'jp_kezi'
            szurt = h['okkod'] in SZURENDO
            if h['konyv'] and not szurt:
                if h['konyv'] in osz:
                    mt, kar, vmod, kieg = mt_karoli(K, versek, mt2k, vm_karoli, vm_mt, elvetett, h['konyv'], h['c'], h['v'])
                    n_st = int(re.match(r'^H0*(\d+)', strong).group(1))
                    if mt in f85 or mt in EZS3:
                        # DT-F99h (b): az F85 eltolás-táblája (esetlista: WLC → Károli); DT-F99n: az Ézs 3 a Károli-szöveg és a TAHOT szerint
                        if mt in f85:
                            kar, vmod = f85[mt], 'atkulcsolt_f85'
                        else:
                            kar, vmod = EZS3[mt], 'atkulcsolt_karoli_szoveg'
                        kieg = ','.join(x for x in kieg.split(',') if x not in ('nincs_karoli', 'karoli_vers_nem_letezik', 'tobb_karoli_vers'))
                    elif 'nincs_karoli' in kieg.split(',') or 'karoli_vers_nem_letezik' in kieg.split(','):
                        # DT-F99h kiegészítés: az azonos számú Károli-vers, ha a TAHOT ott hordozza a szót
                        azon = '%s %d:%d' % (KAROLI_KONYV.get(h['konyv'], h['konyv']), h['c'], h['v'])
                        if azon in vm_karoli and n_st in tahot.get(azon, ()):
                            kar, vmod = azon, 'azonos_tahot'
                            kieg = ','.join(['karoli_tahot'] + [x for x in kieg.split(',') if x and x not in ('nincs_karoli', 'karoli_vers_nem_letezik')])
                    if (strong, mt) in KAROLI_SZAMU_HELY:
                        lovak[(strong, mt)] += 1
                        azon = '%s %d:%d' % (KAROLI_KONYV.get(h['konyv'], h['konyv']), h['c'], h['v'])
                        if kar != azon:         # a Macula `karoli` oszlopa itt is átváltana (H2555: 12:16): a BDB száma a Károlié
                            if azon not in vm_karoli or n_st not in tahot.get(azon, ()):
                                raise SystemExit('HIBA: KAROLI_SZAMU_HELY: %s %s: a TAHOT a Károli-versben nem hordozza a szót' % (strong, mt))
                            kar, vmod, kieg = azon, 'azonos_tahot', 'karoli_tahot'
                    elif (strong, mt) in NYITOTT_SZAM:
                        nyitott_szam[(strong, mt)] += 1
                    else:
                        kar, vmod, kieg = verstabla_szerint(vm_mt, vm_karoli, mt, kar, vmod, kieg)
                    if kieg:
                        ok = ok + ',' + kieg if ok else kieg
                else:
                    mt, vmod = '%s %d:%d' % (h['konyv'], h['c'], h['v']), 'usz'
                    ok = ok + ',usz' if ok else 'usz'
            if h['okkod'] in SIGLA_OK and ok.split(',')[0] in SIGLA_OK:
                # DT-F99k: a TAHOT dönt (a Károli-versen, annak híján az azonos számú versen)
                kulcs = kar or ('%s %d:%d' % (KAROLI_KONYV.get(h['konyv'], h['konyv']), h['c'], h['v']) if h['konyv'] else '')
                n_st = int(re.match(r'^H0*(\d+)', strong).group(1))
                if h['okkod'] not in SIGLA_MINDIG_SZURT and kulcs and n_st in tahot.get(kulcs, ()):
                    ok = ','.join(['sigla_igazolt'] + ok.split(',')[1:])
                else:
                    szurt = True
                    mt = kar = vmod = ''
                    ok = h['okkod']
            # F103: a hivatkozás csoportja — a jelentéspontjának (szakasz + útvonal) a hivatkozást tartalmazó csoportsávja
            cs = next((x for x in csav if x[0] <= h['poz'] < x[1] and x[2] == cimke and x[3].rsplit('/', 1)[0] == ut), None)
            if tanu is not None and not kezi and not szurt and mt:
                # egyezésnél a bizonyosság marad (a `ketes` nem emelkedik: a homonima-hibát a tanú nem látja, F197 3.)
                if ST.itelet(tanu, strong, n, mt, szak, resz, ut) == 'elter' and not ketes:
                    ketes = ['jp_tanu_sefaria']
            sorok.append([strong, ','.join(bdb_id.get(strong, [])), str(n), str(h['poz']), h['nyers'], kmod, mt, kar, vmod,
                          szak, resz, ut, ok, '1' if szurt else '0', cs[3].rsplit('/', 1)[1] if cs else '', cs[5] if cs else '', prov,
                          ('ketes:' + ketes[0]) if ketes else 'biztos', szakasz_sorszam])
    hianyzo = sorted((set(FORRAS_HIBA) | set(jp_kezi)) - hasznalt_kulcs)
    if strongok is None and hianyzo:
        raise SystemExit('HIBA: kézi (Strong, poz) kulcs sor nélkül (a TSV-szöveg pozíciója elcsúszott?): %s' % hianyzo)
    if strongok is None and dict(lovak) != KAROLI_SZAMU_HELY:
        raise SystemExit('HIBA: a KAROLI_SZAMU_HELY példahelyei nem a várt számban állnak a táblában: %s' % dict(lovak))
    if strongok is None and dict(nyitott_szam) != NYITOTT_SZAM:
        raise SystemExit('HIBA: a NYITOTT_SZAM sorai nem a várt számban állnak a táblában: %s' % dict(nyitott_szam))
    return sorok, modhash


def kiir(sorok, modhash, ts, sefaria_tanu=False):
    fej = ['# GENERÁLT: eszkozok/olvaso_szerver/bdb_vers_jelentes.py --ts %s — kézzel nem szerkesztendő (F99 M2; séma: adat/SEMA.md 2.29).' % ts,
           '# forras: konkordancia/BDB_teljes_unabridged.tsv@%s + Macula_heber_*.tsv (%d fájl)@%s (MT-versek, MT→Károli) + '
           'Karoli_versmegfeleltetes.tsv@%s + Karoli_1908.tsv@%s (Károli-versek; az Ézs 3 eltolásának forrása is, DT179) + naplok/F85_macula_elvetve.tsv@%s + naplok/F85_esetlista.tsv@%s '
           '(DT173) + OSHL_lexikalis_index.tsv@%s (bdb_id) + Strong_szotar.tsv@%s (lemma) + TAHOT_kivonat.tsv@%s (DT173, DT176; az Ézs 3 eltolásának megerősítése, DT179) + '
           'adat/bdb_szakaszok.tsv@%s (a jelentéspont forrása: a szakasztábla, F185; a hivatkozas_kezi eredetű sorok verse, DT381 (a)); '
           'kód: bdb_szelet.py+bdb_vers_jelentes.py+bdb_konyv_javit.py+normalizal.py+bdb_sefaria_tanu.py+bdb_folytatas.py@%s (LF-re normalizált tartalom; DT172: a kód-hash csak itt áll, a sorok proveniencia-mezője erre a fejlécre hivatkozik); szabály: DT166, DT173, DT174, DT175, DT176, DT179, DT167 + F103 (csoport) + F185 (a szakasztábla és a sorbelső fejek; bizonyosság: P2)'
           % (fajl_hash(BDB_EN), len(macula_fajlok()), fajlok_hash(macula_fajlok()), fajl_hash(VERSMEGF), fajl_hash(KAROLI), fajl_hash(F85_ELVETVE),
              fajl_hash(F85_ESETLISTA), fajl_hash(OSHL_INDEX), fajl_hash(STRONG_SZOTAR), fajl_hash(TAHOT), fajl_hash(SZAKASZOK), modhash)
           + ((' + F197 harmadik tanú BEKAPCSOLVA: adat/bdb_jp_sefaria.tsv@%s (Sefaria BDB; eltérés → ketes, egyezésnél változatlan, F197)'
               % fajl_hash(SEFARIA_TABLA)) if sefaria_tanu else ''),
           '\t'.join(FEJ)]
    for s in sorok:
        for x in s:
            if '\t' in x or '\n' in x:
                raise SystemExit('HIBA: tab vagy sortörés a mezőben: %r' % s)
    return '\n'.join(fej + ['\t'.join(s) for s in sorok]) + '\n'


def minta(seed, n, kieg, vak_ut, kulcs_ut):
    """Az M2 ⛔ minta-ellenőrzésének két fájlja (a felhasználó döntése, 2026-10-15; naplok/BDB_SZELETELO_M0.md 9.4):
    (a) VAK munkalap a független ellenőrnek: a hivatkozás azonosítója, a Strong, a nyers hivatkozás és a környezete a szócikk szövegéből,
        üres kitöltendő oszlopokkal — semmi a szeletelő feloldásából (könyv, vers, jelentéspont, szűrés, réteg);
    (b) KULCS: ugyanazok az azonosítók a szeletelő kimenetével és a réteggel (az ellenőrnek nem adjuk).
    A minta: `n` egyszerű véletlen sor a teljes táblából (random.Random(seed)), és rétegenként `kieg` sor a kiszűrt (szurt=1) és a bizonytalan
    (sigla_kozel, tobbertelmu) hivatkozásokból; a sorrend a seeddel megkeverve (a réteg a vak lapon nem látszik). Csak olvas."""
    import random
    fej, sorok = None, []
    with open(KI, encoding='utf-8', newline='') as f:
        for s in f:
            if s.startswith('#'):
                continue
            m = s.rstrip('\n').split('\t')
            if fej is None:
                fej = m
                continue
            sorok.append(dict(zip(fej, m)))
    rnd = random.Random(seed)
    valasztott = [('veletlen', s) for s in rnd.sample(sorok, n)]
    marad = [s for s in sorok if not any(s is x for _, x in valasztott)]
    for nev, felt in (('szurt', lambda s: s['szurt'] == '1'),
                      ('bizonytalan', lambda s: any(o in s['okkod'].split(',') for o in ('sigla_kozel', 'tobbertelmu', 'orokles_hibas', 'sigla_igazolt')))):
        pool = [s for s in marad if felt(s)]  # noqa
        valasztott += [(nev, s) for s in rnd.sample(pool, min(kieg, len(pool)))]
    rnd.shuffle(valasztott)
    en = {d['Strong_padded']: d['Teljes_szocikk'] for d in tsv_sorok(BDB_EN)}
    vak = ['# M2 ⛔ VAK munkalap (F99): seed=%d; %d sor. Forrás: a BDB angol szócikke (konkordancia/BDB_teljes_unabridged.tsv, a Strong sora).' % (seed, len(valasztott)),
           '# Kitöltendő soronként, a szócikk TELJES szövegéből (a környezet csak tájékoztat; a könyv a szócikkben korábban állhat): '
           'konyv_mt = a hivatkozott hely könyve és MT fejezet:verse (pl. „1Móz 32:1”; egyfejezetes könyvnél 1. fejezet), ha bibliai hely; '
           'karoli_vers = a Károli-szám, ha eltér (különben „=”); jelentespont = a BDB tagolása szerinti hely (római szakasz, törzs, jelentés, alpont, '
           'pl. „II Qal/2/a”, „-/1/b”), vagy „fej” (címsor, nyelvi háttér, alaktan), vagy „tagolatlan” (a szócikknek nincs törzse, számozott jelentése, alpontja); '
           'szures = „bibliai” vagy „alhivatkozas: <ok>” (pl. kommentár-hely, nem bibliai mű) vagy „bizonytalan: <ok>”.',
           '# A RÓMAI SZAKASZ a jelentéspont része (a felhasználó döntése, 2026-10-15): (1) ha a forrás a címszó előtt római számot ír („H3499. yether '
           'I. יֶ֫תֶר noun …”, „II. [יָאַל] verb …”), azt a FŐ címszónál is írd („I fej”, „II Hiph`il”); (2) a szócikk római számos fő tagolását '
           '(„I. of man: 1 … II. of God: 1 …”, „I. preposition … II. conjunction …”) a KÜLÖN `resz` oszlopba írd (csak a római számot, pl. „II”), '
           'NEM a jelentéspontba (DT174: két római szint, két mező; pl. „ad III. עַד … I. preposition … 3 …” → jelentespont „III -/3”, resz „I”); '
           'igénél a tagolás a törzsön belüli, a rákövetkező törzs (pl. Niph`al) már nem tartozik a tagoláshoz (resz üres); (3) római számot csak a forrásban kiírtat írj, következtetettet ne; '
           '(3a) a szócikk belsejében HÉBER CÍMSZÓVAL álló római fej („II. פְּנֵי with prepositions”) címszó-szakasz, nem rész: a jelentéspont elejére írd (DT229 (a) (2)); (4) a '
           'jelöletlen második címszó (római szám nélkül) szakaszát római szám nélkül, a saját törzs/jelentés útvonalával írd. Az összevetés csak a „`” és az '
           '„\'” különbségét, és a „fej” = „tagolatlan” = „<törzs>” (= „<törzs>/-”) egyenértékűséget normálja; a zárójeles szint („(2)”, „(c)”) külön mutató.',
           '# A poz a hivatkozás kezdete a szöveg „lapított” alakjában (sortörés helyett szóköz; „1.a” → „1. a.”), csak a megtaláláshoz.',
           '\t'.join(['azon', 'strong', 'poz', 'nyers', 'kornyezet', 'konyv_mt', 'karoli_vers', 'jelentespont', 'resz', 'szures', 'megjegyzes'])]
    kulcs = ['# M2 ⛔ KULCS (F99): seed=%d; a szeletelő kimenete (adat/bdb_vers_jelentes.tsv) a vak munkalap azonosítóival. Az ellenőrnek NEM adandó.' % seed,
             '\t'.join(['azon', 'reteg', 'strong', 'sorszam', 'poz', 'nyers', 'konyv_feloldas', 'mt_vers', 'karoli_vers', 'vers_feloldas',
                        'szakasz', 'resz', 'utvonal', 'okkod', 'szurt'])]
    for k, (reteg, s) in enumerate(valasztott, 1):
        azon = 'M%03d' % k
        flat = B.lapit(en[s['strong']])
        p = int(s['poz'])
        hossz = len(s['nyers']) if flat[p:p + len(s['nyers'])] == s['nyers'] else len(s['nyers'].lstrip(', '))
        korny = flat[max(0, p - 100):p] + '⟦' + flat[p:p + hossz] + '⟧' + flat[p + hossz:p + hossz + 100]
        vak.append('\t'.join([azon, s['strong'], s['poz'], s['nyers'], korny.replace('\t', ' '), '', '', '', '', '', '']))
        kulcs.append('\t'.join([azon, reteg, s['strong'], s['sorszam'], s['poz'], s['nyers'], s['konyv_feloldas'], s['mt_vers'], s['karoli_vers'],
                                s['vers_feloldas'], s['szakasz'], s['resz'], s['utvonal'], s['okkod'], s['szurt']]))
    for ut, ki in ((vak_ut, vak), (kulcs_ut, kulcs)):
        with open(ut, 'w', encoding='utf-8', newline='\n') as f:
            f.write('\n'.join(ki) + '\n')
    print('vak munkalap: %s; kulcs: %s (%d sor; réteg: %s)' % (vak_ut, kulcs_ut, len(valasztott),
                                                               dict(collections.Counter(r for r, _ in valasztott))))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--minta', type=int, metavar='SEED', help='az M2 ⛔ vak munkalapja és kulcsa (nem írja a táblát)')
    ap.add_argument('--minta-n', type=int, default=200)
    ap.add_argument('--minta-kieg', type=int, default=25)
    # a 99-es seed a régi neveken; minden más seed saját fájlpárt kap (…_minta_seed<N>_vak.tsv / _kulcs.tsv), a korábbi minta nem íródik felül
    ap.add_argument('--minta-vak', default=None)
    ap.add_argument('--minta-kulcs', default=None)
    ap.add_argument('--ts', help='a proveniencia ts mezője (a futás napja); azonos ts-sel bájtra azonos a kimenet')
    ap.add_argument('--ellenoriz', action='store_true', help='nem ír: újragenerál és összeveti a meglévő táblával')
    ap.add_argument('--sefaria-tanu', action='store_true', help='F197: a harmadik tanú erre a futásra bekapcsolva (alapból a SEFARIA_TANU kapcsoló)')
    a = ap.parse_args()
    if a.minta is not None:
        alap = 'BDB_SZELETELO_M2_minta' if a.minta == 99 else 'BDB_SZELETELO_M2_minta_seed%d' % a.minta
        minta(a.minta, a.minta_n, a.minta_kieg, a.minta_vak or os.path.join(REPO, 'naplok', alap + '_vak.tsv'),
              a.minta_kulcs or os.path.join(REPO, 'naplok', alap + '_kulcs.tsv'))
        return
    if not a.ts:
        ap.error('--ts kell')
    tanu_be = SEFARIA_TANU or a.sefaria_tanu
    sorok, modhash = general(a.ts, sefaria_tanu=tanu_be)
    szoveg = kiir(sorok, modhash, a.ts, tanu_be)
    if a.ellenoriz:
        regi = open(KI, encoding='utf-8', newline='').read() if os.path.exists(KI) else ''
        print('bájtra azonos' if regi == szoveg else 'ELTÉR')
        sys.exit(0 if regi == szoveg else 1)
    with open(KI, 'w', encoding='utf-8', newline='\n') as f:
        f.write(szoveg)
    c = collections.Counter()
    i = {k: n for n, k in enumerate(FEJ)}
    for s in sorok:
        c['sor'] += 1
        c['szurt=' + s[i['szurt']]] += 1
        c['konyv:' + s[i['konyv_feloldas']]] += 1
        c['vers:' + (s[i['vers_feloldas']] or '—')] += 1
        c['karoli_vers_van' if s[i['karoli_vers']] else 'karoli_vers_nincs'] += 1
        c['jelentespont:' + (s[i['utvonal']] if s[i['utvonal']] in ('fej', 'tagolatlan') else 'csomopont')] += 1
        if s[i['resz']]:
            c['resz:van'] += 1
        for o in s[i['okkod']].split(','):
            if o:
                c['okkod:' + o] += 1
    for k in sorted(c):
        print('%s\t%d' % (k, c[k]))


if __name__ == '__main__':
    main()
