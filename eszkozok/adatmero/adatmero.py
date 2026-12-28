#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""adatmero.py -- F241 KI22.1: közös adatmérő: minden szótári forrást egyszer olvas, minden számlálószabályt alkalmaz.

A szabályt nem írja újra: a `folt_szamlalo.py`, `hibaok_szamlalo.py`, `d23_szamlalok.py`, `ki16_szamlalo/` függvényeit
hívja, gyorsítótárazott olvasóval (`tar.py`). A lapot olvasó okok lap nélkül `LAP_KELL` (sem 0, sem siker).

    python eszkozok/adatmero/adatmero.py                        teljes mérés, összesítő a kimenetre
    python eszkozok/adatmero/adatmero.py --ir                   a naplok/ADATMERO_meres, THAYER_BELSO_meres táblák írása
    python eszkozok/adatmero/adatmero.py --ok L11-SORREND,...   egy-egy ok (kilépés: 0 nincs hiba, 1 hiba, 3 LAP_KELL/ismeretlen)
    ... --gyoker <mappa> (az adat gyökere) · --elonezet <mappa> (vagy ADATMERO_ELONEZET: a lapot olvasó okokhoz)
    python eszkozok/adatmero/adatmero.py --itelet <mappa> | --tetelek <mappa>   ítélet- és tételtábla-ellenőrzés

Egyetlen ismert, `MERT` ok `--ok`-kal kérve: a kimenet utolsó sora `ÉRTÉK: <n>` (ezt veszi mért értéknek a
`szamlalo_pontossag.py` és a `folt_kapu.py --futtat`).
"""
import argparse
import collections
import datetime
import functools
import gc
import glob
import hashlib
import importlib
import os
import re
import sys
import time
import unicodedata

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
ESZKOZOK = os.path.dirname(ITT)
REPO = os.path.dirname(ESZKOZOK)
for _p in (ESZKOZOK, ITT, os.path.join(ESZKOZOK, 'tanu')):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import itelet  # noqa: E402
import tar as tarmod  # noqa: E402
import thayer_belso as tb  # noqa: E402

FEJLEC = ['ok_id', 'jel', 'szotar', 'strong', 'szakasz', 'kulcs', 'alak', 'hely', 'allapot', 'biro', 'tanu',
          'proveniencia']
OSSZ_FEJLEC = ['ok_id', 'forras', 'meres', 'hiba', 'jelolt', 'nyitott', 'nem_hiba', 'kivetel', 'elavult_kivetel',
               'besorolt', 'reszletezve', 'megjegyzes', 'bemenet_hash', 'proveniencia']
THAYER_OSSZ_FEJLEC = ['jel', 'sorok', 'egyedi_strong', 'egyedi_szakasz', 'jelolt', 'nem_hiba', 'nyitott', 'besorolt',
                      'megjegyzes', 'proveniencia']
PROV = 'eszkozok/adatmero/adatmero.py (fejléc)'
ADAT_MAPPA = os.path.join('naplok', 'ADATMERO_meres')
THAYER_MAPPA = os.path.join('naplok', 'THAYER_BELSO_meres')

# --- a bemenetek (a referencia.tsv ujjlenyomatához) -------------------------------------------------------------
_BDB_HU = ['adat/bdb_szakasz_hu.tsv', 'adat/szotar_hu_javitas.tsv', 'adat/hibaok_kivetel.tsv']
_TH_HU = ['adat/forditasok.tsv', 'adat/szotar_hu_javitas.tsv', 'adat/hibaok_kivetel.tsv']
_MAC_H = ['konkordancia/Macula_heber_*.tsv']
_KONYV = ['konkordancia/Konyv_normalizalo_tabla.tsv', 'konkordancia/TAHOT_kivonat.tsv', 'konkordancia/BDB_strong_alias.tsv'] + _MAC_H
_VJ = ['adat/thayer_vers_jelentes.tsv', 'konkordancia/TAGNT_kivonat.tsv']
_THSZ = ['adat/thayer_szakaszok.tsv']
_GOROG = ['konkordancia/' + f for f in tb.GOROG_FORRASOK] + ['konkordancia/LXX_OS/*.tsv']

# KI22.16: a `tanu/bdb_szabaly.py` táblái és az élő `el`-próba bemenetei
L12_TABLA = 'naplok/TANU_meres/bdb_szabaly_l12.tsv'
VERSHIV_TABLA = 'naplok/TANU_meres/bdb_szabaly_vershiv.tsv'
NEM_HIBA_TABLA = 'naplok/TANU_meres/bdb_szabaly_nem_hiba.tsv'
# a táblák `# forras:` sorából ezek hash-ének kell a mai fájléval egyeznie (a bdb_szakaszok, bdb_szakasz_hu és
# bdb_vers_jelentes a javítással jogosan változik)
SZABALY_OR = ('konkordancia/BDB_teljes_unabridged.tsv', 'konkordancia/TAHOT_kivonat.tsv',
              'konkordancia/Karoli_versmegfeleltetes.tsv', 'konkordancia/BDB_strong_alias.tsv')
_SZABALY = [NEM_HIBA_TABLA, L12_TABLA, VERSHIV_TABLA, 'adat/bdb_szakaszok.tsv', 'adat/bdb_szakasz_hu.tsv', 'adat/bdb_vers_jelentes.tsv']

# A BDB nem javított, nyitott helyei (SEMA 2.31); a KI23.9 előtt az azóta megszűnt javítótábla `jelolt_marad` sorai voltak.
BDB_JELOLT = 'adat/bdb_forras_jelolt.tsv'

BEMENETEK = {
    'BDB-KONYVFELOLDAS': _BDB_HU + _KONYV + ['naplok/BDB_KONYVFELOLDAS_csere.tsv'],
    'THAYER-FORRAS-OCR': _TH_HU + _THSZ + _MAC_H + ['adat/thayer_ocr_itelet.tsv'],
    'THAYER-NEVALAK-ANGOL': _TH_HU, 'THAYER-ZAROJEL-SZETES': _TH_HU, 'THAYER-SZORA': _TH_HU,
    'THAYER-IDEZOJEL-ANGOL': _TH_HU,
    'THAYER-TSV-SZOVEGVESZTES': ['konkordancia/lexikonok_nyers/Thayer.lexicon'] + _THSZ,
    'THAYER-MODULCIMKE-SZOVEG': ['konkordancia/lexikonok_nyers/Thayer.lexicon'] + _THSZ,
    'BDB-ROVIDITES-NYERS': _BDB_HU, 'BDB-ZAROJEL': _BDB_HU,
    'SECE-HEBER-BETUCSERE': ['konkordancia/SECE_G_teljes.tsv', 'adat/sece_javitas.tsv', 'adat/sece_betucsere_itelet.tsv',
                             'adat/lxx_strong_javitas.tsv', 'konkordancia/Macula_gorog.tsv'] + _MAC_H,
    'KAROLI-SZOTARI-ALAK': ['adat/elofordulasok.tsv', 'adat/szoto/karoli_szotari_alak.tsv', 'adat/szoto/gyakori_alakok.tsv',
                            'adat/szoto/karoli_lexikon.tsv'],
    'BDB-HIVATKOZAS-STRONG-NINCS': _BDB_HU + _KONYV + ['konkordancia/Karoli_versmegfeleltetes.tsv'],
    'pontcim': ['adat/bdb_szakasz_hu.tsv', 'adat/szotar_szakasz_cimke.tsv', 'adat/pontcim_itelet.tsv'],
    'sece_homonim': ['adat/glosszak_heber_hu.tsv', 'konkordancia/SECE_G_teljes.tsv', 'konkordancia/TBESH.txt',
                     'adat/sece_homonim_alsor.tsv', 'adat/sece_homonim_itelet.tsv', 'adat/lxx_strong_javitas.tsv'] + _MAC_H,
    'L11-SORREND': [BDB_JELOLT],
    'ILLESZTES-ELVESZETT': ['adat/bdb_szakaszok.tsv', 'konkordancia/BDB_teljes_unabridged.tsv',
                            'adat/bdb_vers_jelentes.tsv'],
    'L12-BETUCSERE': [BDB_JELOLT, 'konkordancia/BDB_teljes_unabridged.tsv'] + _SZABALY,
    'BDB-VERSHIV': _BDB_HU + _KONYV + ['konkordancia/Karoli_versmegfeleltetes.tsv',
                                      'konkordancia/BDB_teljes_unabridged.tsv'] + _SZABALY,
    'K-INDOK': ['adat/jeloltek.tsv', 'adat/elutasitasi_okok.tsv'],
    'PROZA-TENY': ['motivumok/*.md'],
    'SECE-HOMONIM-G1311-H2254': ['adat/sece_homonim_alsor.tsv', 'adat/glosszak_heber_hu.tsv'],
    'SECE-HOMONIM-ALSOR': ['adat/sece_homonim_alsor.tsv', 'adat/glosszak_heber_hu.tsv'],
    'szotari_jel': ['adat/forditasok.tsv', 'adat/szotar_hu_javitas.tsv', 'eszkozok/olvaso_szerver/konfig/bdb_jelek.tsv'],
    'gondolatjel_nem_jelentes': ['adat/bdb_szakasz_hu.tsv', 'adat/szotar_szakasz_cimke.tsv'],
    'GK27-HIANY-ELFEDES': ['adat/kiadasok.tsv', 'adat/lapgen_bemenetek.tsv'],
    'HU-ILLESZT-SZEMELYJEL': ['adat/bdb_szakasz_hu.tsv', 'adat/bdb_szakaszok.tsv'],
    'HEBER-SORREND-MAGYAR-ATRENDEZ': ['adat/bdb_szakasz_hu.tsv', 'adat/bdb_szakaszok.tsv',
                                      'adat/szotar_hu_javitas.tsv'],
    'S9-USZ-EGYELEMU': ['adat/lapgen_sablonok.tsv', 'eszkozok/lapgen/megjelenites/md/hatastortenet.py'],
    'BDB-GLOSSZA-ELSO-ALANY': ['adat/bdb_szakasz_hu.tsv', 'adat/bdb_szakaszok.tsv', 'adat/szotar_szakasz_cimke.tsv'] + [
        'adat/%s.tsv' % x for x in ('bdb_vers_jelentes', 'lapgen_bemenetek', 'olvasoi_nevtabla',
                                    'szotar_hu_javitas', 'thayer_vers_jelentes')] + [
        'konkordancia/%s.tsv' % x for x in ('BDB_teljes_unabridged', 'Karoli_1908', 'Karoli_KH_MEK_konyvaliasok',
                                            'Karoli_versmegfeleltetes', 'Konyv_normalizalo_tabla',
                                            'OSHL_lexikalis_index', 'Strong_szotar', 'TAHOT_kivonat')],
    'BDB-MAQQEF-ALEF': ['adat/bdb_szakaszok.tsv'],
    'THAYER-OCR:usz_hiv_szo_nincs': _VJ,
    'THAYER-OCR:nem_usz_hiv': _VJ + ['konkordancia/LXX_OS/*.tsv', 'konkordancia/Konyv_normalizalo_tabla.tsv'],
    'THAYER-OCR:gorog_ismeretlen': _THSZ + _GOROG,
    'THAYER-OCR:kieso_elem': _THSZ,
    'THAYER-OCR:zarojel_paratlan': _THSZ + ['adat/forditasok.tsv', 'adat/szotar_hu_javitas.tsv'],
    'THAYER-OCR:filemon_filippi': _VJ,
    'THAYER-OCR:ismert_alak': _TH_HU,
    'THAYER-OCR:heber_alak': _TH_HU + _THSZ + _MAC_H + ['adat/thayer_ocr_itelet.tsv'],
}

# --- az okok ------------------------------------------------------------------------------------------------------
FOLT_OKOK = ('BDB-KONYVFELOLDAS', 'THAYER-FORRAS-OCR', 'THAYER-NEVALAK-ANGOL', 'THAYER-ZAROJEL-SZETES', 'THAYER-SZORA',
             'THAYER-IDEZOJEL-ANGOL', 'THAYER-TSV-SZOVEGVESZTES', 'THAYER-MODULCIMKE-SZOVEG', 'BDB-ROVIDITES-NYERS', 'BDB-ZAROJEL', 'SECE-HEBER-BETUCSERE',
             'KAROLI-SZOTARI-ALAK', 'BDB-HIVATKOZAS-STRONG-NINCS')
for _ok in FOLT_OKOK:      # a kivétellista minden folt-ok bemenete
    BEMENETEK[_ok] = BEMENETEK[_ok] + [x for x in ('adat/hibaok_kivetel.tsv',) if x not in BEMENETEK[_ok]]
# hibaokok-azonosító -> hibaok_szamlalo.REGISZTER kulcs
HIBAOK = collections.OrderedDict([
    ('pontcim', 'pontcim'), ('sece_homonim', 'sece_homonim'),
    ('SECE-HOMONIM-G1311-H2254', 'sece_homonim_g1311_h2254'), ('SECE-HOMONIM-ALSOR', 'sece_homonim_alsor'),
    ('szotari_jel', 'szotari_jel'), ('gondolatjel_nem_jelentes', 'gondolatjel_nem_jelentes'),
    ('GK27-HIANY-ELFEDES', 'gk27_hiany_elfedes'), ('HU-ILLESZT-SZEMELYJEL', 'hu_illeszt_szemelyjel'),
    ('HEBER-SORREND-MAGYAR-ATRENDEZ', 'heber_sorrend_magyar_atrendez'), ('S9-USZ-EGYELEMU', 's9_usz_egyelemu'),
    ('BDB-GLOSSZA-ELSO-ALANY', 'BDB-GLOSSZA-ELSO-ALANY'), ('BDB-MAQQEF-ALEF', 'BDB-MAQQEF-ALEF'),
    # a regiszterben van, a hibaokok.tsv-ben nincs
    ('pontcim_marker', 'pontcim_marker'), ('pontcim_lap_jelolt', 'pontcim_lap_jelolt'),
])
# Két oldalon mérhető okok: a táblaoldal lap nélkül is szám, a lapoldalhoz előnézet kell.
KETOLDALU = ('sece_homonim_alsor', 's9_usz_egyelemu', 'sece_homonim_g1311_h2254', 'szotari_jel')
D23_OKOK = ('SZAKASZLISTA-HIANY', 'HELYSZAM-ESETSZAM-EGYEZES', 'FUNKCIO-BEZART-MELYSEG', 'LAPON-BELUL-ELLENTMOND',
            'KATEGORIA-NEM-LEXEMA-ELLENTMOND', 'UNIVERZALIS-ALLITAS-SABLON', 'BDB-ROVIDITES-MAGYARAZAT',
            'VERSSZAM-ELIRAS-IDEZET', 'MOTIVUM-HIV-AZONOSITO')
# Az L12 megerősített hibás alakjai (KI16.2: tizenegy, a ki16_szamlalo/adat.py 23692f109-es állapota). Itt rögzítve: a
# lapmérő azóta versszinten, a lap szövegén keresi őket, a teljes adaton a szó szerinti alak a mérce.
L12_ISMERT = (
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
    # a KI16.7-M körben megerősített alakok (ki16_szamlalo/adat.py docstring), a nyers BDB írásmódjával
    'וִיפֵהַ',        # H2555, Zsolt 27:12, וִיפֵחַ helyett
    'מאתשְֿׁמִי',     # H8034, 2Móz 20:24, betoldott מ
)
L12_ISMERT_RX = re.compile('(?<![\u0590-\u05ff])(?:' + '|'.join(
    re.escape(unicodedata.normalize('NFC', a)) for a in L12_ISMERT) + ')(?![\u0590-\u05ff])')

# A Thayer ismert, megerősített hibái (KI15 H11, H12; a KI16.2 `_THAYER` listája).
THAYER_ISMERT = ('γῆ κατάρας ἐγγύς, Isten közelében', 'szemben εὐλογία szóval: átkozottnak lenni', 'Verfiuchung')

KI16_ADAT = ('THAYER-OCR', 'L11-SORREND', 'L12-BETUCSERE', 'BDB-VERSHIV')
KI16_LAP = ('KI-ATLAG', 'EREDET-SZURO', 'F-TART', 'OSHL-BDB', 'LXX-TOCSALAD', 'LXX-TOKEN', 'NEV-DOMAIN', 'K-INDOK',
            'USZ-ONOMA', 'PROZA-TENY')
ILLESZTES_OKOK = ('ILLESZTES-ELVESZETT',)
MINDEN_OK = FOLT_OKOK + tuple(HIBAOK) + D23_OKOK + KI16_ADAT + KI16_LAP + ILLESZTES_OKOK
# Az `ÉRTÉK:` sorba itt az adott jelű jelölt is számít. Az L11 a fordított szórendről szól: a `geres_helyzet` jelű sor
# jelölt marad, de nem szórendhiba.
ERTEK_JELOLT_JEL = {'L11-SORREND': 'heber_sorrend'}
# Ezeknél a `szabaly_` jelű (gépi szabály szerint számító, még élő) jelölt is beleszámít az `ÉRTÉK:` sorba.
SZABALY_OKOK = ('L12-BETUCSERE', 'BDB-VERSHIV')
# Az L12 ismert alakjai közül a mért álpozitív (KI22.6): valódi BDB-gyökalak.
L12_NEM_HIBA = {('H0374', unicodedata.normalize('NFC', 'אושׁ')):
                'KI22.6: álpozitív, valódi BDB-gyökalak („אושׁ (Stem assumed in Thes for אִישׁ)”), nem betűcsere'}
# A VERSHIV három ismert helye (strong → nyers cellabeli pozíció): a szabály találata egybeesik a `hiba` sorral.
VERSHIV_ISMERT_HELY = {'H7843': 4549, 'H8034': 527, 'H7121': 8086}
# A heber_sorrend.py javaslata a `forras_javit.py` indokának a végén áll.
L11_JAVASLAT = 'a szabály javaslata: '
# A BDB szigluma-jelei (ᵐ5, ᵑ0…, ⅏): a helye azt jelöli, melyik szóra vonatkozik a jegyzet, ezért vakon nem írható.
L11_SZIGLUMOK = 'ᵐᵑ⅏'

BIRO = {
    'BDB-KONYVFELOLDAS': 'Macula+TAHOT', 'THAYER-FORRAS-OCR': 'Macula_heber', 'SECE-HEBER-BETUCSERE': 'Macula_heber+gorog',
    'BDB-HIVATKOZAS-STRONG-NINCS': 'TAHOT+Macula', 'sece_homonim': 'Macula_heber+TBESH',
    'KAROLI-SZOTARI-ALAK': 'Karoli-lexikon',
}


def tabla_or(gyoker, hash12, tabla, fejsorok=()):
    """A `bdb_szabaly` tábla elavulás-őre (fail-closed): None, ha használható, különben az ok. Kell: `# forras:`,
    `# sorok: <n>` és a `fejsorok` előtagjai, oszlopfejléc, legalább egy adatsor, a darabszám egyezése és a
    `SZABALY_OR` fájlok hash-ének egyezése."""
    ut = os.path.join(gyoker, *tabla.split('/'))
    if not os.path.isfile(ut):
        return 'hiányzó tábla: ' + tabla
    with open(ut, encoding='utf-8') as f:
        sorok = [x.rstrip('\r\n') for x in f]
    megj = [x for x in sorok if x.startswith('#')]
    for elo in ('forras:', 'sorok:') + tuple(fejsorok):
        if not any(x.startswith('# ' + elo) for x in megj):
            return 'hiányzó fejlécsor (# %s): %s' % (elo, tabla)
    adat = [x for x in sorok if x.strip() and not x.startswith('#')]
    if len(adat) < 2:
        return 'üres tábla: ' + tabla
    m = next(re.match(r'^# sorok: (\d+)$', x) for x in megj if x.startswith('# sorok:'))
    if not m or int(m.group(1)) != len(adat) - 1:
        return 'a sorszám eltér (fejléc: %s, tábla: %d): %s' % (m.group(1) if m else '?', len(adat) - 1, tabla)
    forras = next(x for x in megj if x.startswith('# forras:'))
    hashek = dict(r.strip().rsplit('@', 1) for r in forras[len('# forras:'):].split(' + ') if '@' in r)
    for rel in SZABALY_OR:
        fajl = os.path.join(gyoker, *rel.split('/'))
        if not os.path.isfile(fajl) or hashek.get(rel) != hash12(fajl):
            return 'a tábla óta változott vagy hiányzik a bemenet: %s (%s)' % (rel, tabla)
    return None


def szabaly_sorok(ok, hely, tabla, cellak, el, egybeesik, szamito, nem_hiba=None):
    """A `bdb_szabaly` tábla [(fájlsor, dict)] soraiból → (adatmérő-sorok, elavult cella_hash darabszám,
    {(jel, 'el' | 'nem_el' | 'egybeesik' | 'nem_hiba'): darab}, árva `nem_hiba` kulcsok). `nem_hiba` =
    {(strong, poz, NFC alak): indok}: a számító sor `nem_hiba` állapotú. A számító jel csak élő (`el(d)`) és `hiba` sorral egybe nem eső
    (`egybeesik(d)`) sorként kerül be (`szabaly_<jel>`); a nem számító jel `nyitott_<jel>`. Mind `jelolt`."""
    BS = importlib.import_module('bdb_szabaly')
    sorok, elavult, szaml = [], 0, collections.Counter()
    nem_hiba, talalt = nem_hiba or {}, set()
    for i, d in tabla:
        cella = cellak.get(d['strong'])
        if cella is None or BS.cella_hash(cella) != d['cella_hash']:
            elavult += 1
            continue
        el_e = el(d)
        szaml[(d['jel'], 'el' if el_e else 'nem_el')] += 1
        kulcs = (d['strong'], d['poz'], unicodedata.normalize('NFC', d.get('mai_alak', d.get('nyers', ''))))
        indok = nem_hiba.get(kulcs) if d['jel'] in szamito else None
        if indok:
            talalt.add(kulcs)
            szaml[(d['jel'], 'nem_hiba')] += 1
        else:
            if d['jel'] in szamito and not el_e:
                continue
            if egybeesik(d):
                szaml[(d['jel'], 'egybeesik')] += 1
                continue
        if 'mai_alak' in d:
            alak = d['mai_alak']
            tanu = '%s → %s (%s), %s' % (alak, d['javasolt_vaz'], d['csere'], d['vers'])
        else:
            alak = d['nyers']
            tanu = '%s → %s, sefaria=%s' % (d['regi'], d['uj'], d['sefaria'])
        if not el_e:
            tanu += '; el=nem'
        sorok.append(_sor(ok, ('szabaly_' if d['jel'] in szamito else 'nyitott_') + d['jel'], 'BDB', d['strong'], '',
                          '%s @%s %s' % (d['strong'], d['poz'], alak), alak, '%s:%d' % (hely, i),
                          'nem_hiba' if indok else 'jelolt', indok or tanu, 'TAHOT+SEFARIA_BDB'))
    return sorok, elavult, szaml, sorted(set(nem_hiba) - talalt)


def _szabaly_megj(szaml, szamito, nem_szamito):
    def egy(jel):
        t = '%s %d/%d' % (jel, szaml[(jel, 'el')], szaml[(jel, 'nem_el')])
        return t + (' (kézi nem_hiba %d)' % szaml[(jel, 'nem_hiba')] if szaml[(jel, 'nem_hiba')] else '') + (' (hiba-sorral egybeesik %d)' % szaml[(jel, 'egybeesik')] if szaml[(jel, 'egybeesik')] else '')

    return 'szabály (él/nem él), számító: %s; nem számító: %s' % (
        ', '.join(map(egy, szamito)), ', '.join(map(egy, nem_szamito)))


class LapKell(Exception):
    """A méréshez kész lap kell."""


def _heber_szavak(s):
    """A szóközzel, makkeffel vagy geressel határolt tokenek héber betűsora (a héber betű nélküli token kimarad).
    A geres a rövidítés vége, tehát az egybeírt „szó׳x” két szó."""
    tokenek = re.split('[\\s\u05be\u05f3]+', unicodedata.normalize('NFD', s))
    return [b for b in (''.join(c for c in t if '\u05d0' <= c <= '\u05ea') for t in tokenek) if b]


def _heber_jelsor(s):
    """A héber betűk és a rajtuk álló pontozás/hangsúly egymás után fűzve (geres, írásjel, sziglum, szóköz
    nélkül): a csak pontozásban eltérő szópár cseréje is látszik."""
    return ''.join(c for c in unicodedata.normalize('NFD', s)
                   if '\u05d0' <= c <= '\u05ea' or ('\u0591' <= c <= '\u05c7' and unicodedata.combining(c)))


def l11_jel(forras_alak, indok, javitott_alak=''):
    """`geres_helyzet`: kevesebb mint két héber szó, vagy a javaslat héber betűsora a forrásévval azonos (csak a geres
    vagy a szóköz mozdul); minden más `heber_sorrend`. Ha az `indok`-ban nincs javaslat, az a `javitott_alak` mező; ha az
    más héber szót ad, a sor egy szóval is `heber_sorrend` (két külön álló szó cseréje soronként egy szó)."""
    szavak = _heber_szavak(forras_alak)
    _e, van, javaslat = indok.partition(L11_JAVASLAT)
    if not van:
        javaslat = javitott_alak
    azonos = bool(javaslat) and _heber_jelsor(javaslat) == _heber_jelsor(forras_alak)
    szocsere = not van and bool(_heber_szavak(javaslat)) and not azonos
    if azonos or (len(szavak) < 2 and not szocsere):
        return 'sziglum_helyzet' if any(c in L11_SZIGLUMOK for c in forras_alak) else 'geres_helyzet'
    return 'heber_sorrend'


def _cellak(x):
    return str(x).replace('\t', '\\t').replace('\n', ' ').replace('\r', ' ')


def _sor(ok, jel, szotar, strong, szakasz, kulcs, alak, hely, allapot, tanu='', biro=None):
    return {'ok_id': ok, 'jel': jel, 'szotar': szotar, 'strong': strong, 'szakasz': szakasz, 'kulcs': kulcs,
            'alak': alak, 'hely': hely, 'allapot': allapot, 'biro': BIRO.get(ok, '') if biro is None else biro,
            'tanu': tanu}


def _ossz(ok, forras, sorok, meres='MERT', reszletezve='igen', megjegyzes='', elavult=0, **felul):
    c = collections.Counter(s['allapot'] for s in sorok)
    r = {'ok_id': ok, 'forras': forras, 'meres': meres, 'hiba': c['hiba'], 'jelolt': c['jelolt'],
         'nyitott': c['nyitott'], 'nem_hiba': c['nem_hiba'], 'kivetel': c['kivetel'], 'elavult_kivetel': elavult,
         'besorolt': c['besorolt'], 'reszletezve': reszletezve, 'megjegyzes': megjegyzes}
    if meres != 'MERT':
        for k in ('hiba', 'jelolt', 'nyitott', 'nem_hiba', 'kivetel', 'elavult_kivetel', 'besorolt'):
            r[k] = ''
    r.update(felul)
    return r


class Meres:
    """Egy mérési futás: a tar alatt, a modulokkal."""

    def __init__(self, gyoker=None, elonezet=None):
        self.gy = os.path.abspath(gyoker or REPO)
        self.elonezet = os.path.abspath(elonezet) if elonezet else None
        self.tar = tarmod.Tar((self.gy, REPO))
        self.szamlalo = tarmod.Olvasasszamlalo((self.gy, REPO))
        self.ido = {}
        self.eredmeny = {}      # ok -> (sorok, összesítő)
        self.thayer_extra = {}
        self.merhetetlen = ''
        self.hashek = {}

    def __enter__(self):
        # sok százezer élő lista mellett a ciklikus szemétgyűjtő a futás jó részét elviszi; a mérés alatt áll
        self._gc = gc.isenabled()
        gc.disable()
        self._cwd = os.getcwd()
        self.szamlalo.__enter__()
        self.tar.__enter__()
        os.chdir(self.gy)
        self._betolt()
        return self

    def __exit__(self, *a):
        os.chdir(self._cwd)
        self.tar.__exit__(*a)
        self.szamlalo.__exit__(*a)
        if self._gc:
            gc.enable()
        return False

    # --- modulok, memoizálás ------------------------------------------------------------------------------------
    def _betolt(self):
        self.F = importlib.import_module('folt_szamlalo')
        self.H = importlib.import_module('hibaok_szamlalo')
        self.LXJ = importlib.import_module('lxx_strong_javitas')
        self.D = importlib.import_module('d23_szamlalok')
        self.KA = importlib.import_module('ki16_szamlalo.adat')
        self.KG = importlib.import_module('ki16_szamlalo.generator')
        self.KP = importlib.import_module('ki16_szamlalo.proza')
        self.SK = importlib.import_module('szerep_kizart')
        t, F, H = self.tar, self.F, self.H
        ut = lambda u: tarmod.norm_ut(u)
        # a tiszta, soronkénti segédek gyorsítótárazva (a szabály ugyanaz, csak egyszer fut alakonként)
        for modul, nevek in ((F, ('nfc', 'massalhangzo')), (H, ('heber_lemma',))):
            for nev in nevek:
                t.csere(modul, nev, functools.lru_cache(maxsize=None)(getattr(modul, nev)))
        t.memoizal(F, 'tsv', ut)
        for nev in ('b78', 'bdb_hu', 'thayer_angol', '_macula_heber', 'thayer_ocr_nyers_talalatok',
                    'thayer_ocr_jeloltek', 'konyvfeloldas_jeloltek', 'sece_betucsere_jeloltek',
                    'bdb_hivatkozas_strong_nincs'):
            t.memoizal(F, nev, ut)
        t.memoizal(F, 'thayer_hu', ut)
        t.memoizal(H, 'tsv_sorok', ut)
        for nev in ('pontcim_jeloltek', 'pontcim_jelolheto', 'sece_homonim_jeloltek'):
            t.memoizal(H, nev, lambda: None)
        t.memoizal(self.D, 'tsv', ut)
        eredeti = self.LXJ.macula_tokenek
        memo = {}

        def macula_tokenek(kd, jav):
            k = ut(kd)
            if k not in memo:
                memo[k] = list(eredeti(kd, jav))
                t.rogzit(('lxx_strong_javitas', 'macula_tokenek', k), memo[k])
            return iter(memo[k])

        t.csere(self.LXJ, 'macula_tokenek', macula_tokenek)
        for nev, uj in (('GYOKER', self.gy), ('ADAT', os.path.join(self.gy, 'adat')),
                        ('KONK', os.path.join(self.gy, 'konkordancia')),
                        ('BDB_JELEK_UT', os.path.join(self.gy, 'eszkozok', 'olvaso_szerver', 'konfig', 'bdb_jelek.tsv')),
                        ('LAP_KIMENET', self.elonezet)):
            t.csere(H, nev, uj)

    # --- mérők ----------------------------------------------------------------------------------------------------
    def _folt(self, ok):
        F, gy = self.F, self.gy
        nyers = F.ok_karoli_szotari_alak(gy, teljes=True) if ok == 'KAROLI-SZOTARI-ALAK' else F.OKOK[ok](gy)
        fo, kivett, elavult = F.kivetel_szetvalaszt(nyers, F.kivetelek(gy, ok))
        nyitott = F.NYITOTT[ok](gy) if ok in F.NYITOTT else []
        nem_hiba = []
        if ok == 'THAYER-FORRAS-OCR':
            nem_hiba = [t for t, s in F.thayer_ocr_jeloltek(gy) if s == 'NEM_HIBA']
        elif ok == 'SECE-HEBER-BETUCSERE':
            nem_hiba = [t for t, s in F.sece_betucsere_jeloltek(gy) if s == 'NEM_HIBA']
        fo_allapot = 'jelolt' if ok == 'BDB-HIVATKOZAS-STRONG-NINCS' else 'hiba'
        sorok = []
        for lista, allapot, tanu in ((fo, fo_allapot, ''), (kivett, 'kivetel', 'adat/hibaok_kivetel.tsv'),
                                     (nyitott, 'nyitott', 'számláló nyitott listája'),
                                     (nem_hiba, 'nem_hiba', 'ítélettábla')):
            for t in lista:
                jel, szotar, strong, szakasz, alak, hely = self._bont(ok, t)
                sorok.append(_sor(ok, jel, szotar, strong, szakasz, t, alak, hely, allapot, tanu))
        megj = ''
        if ok == 'BDB-HIVATKOZAS-STRONG-NINCS':
            megj = 'figyelmeztető mérés (nem bizonyít hibát), jelöltként vezetve'
        if ok == 'SECE-HEBER-BETUCSERE':
            kiz = collections.Counter(s for _t, s in F.sece_betucsere_jeloltek(gy) if s in ('S1', 'VALTOZAT', 'BETUPAR'))
            megj = 'a számláló kizárásai (nem sorok): %s' % ', '.join('%s=%d' % x for x in sorted(kiz.items()))
        return sorok, _ossz(ok, 'folt_szamlalo.py', sorok, megjegyzes=megj, elavult=len(elavult))

    @staticmethod
    def _bont(ok, t):
        """(jel, szótár, strong, szakasz, alak, hely) a régi találatszövegből."""
        if ok == 'KAROLI-SZOTARI-ALAK':
            return '', 'Karoli', '', '', t.split(' → ')[0], 'adat/szoto/karoli_szotari_alak.tsv'
        if ok == 'BDB-ZAROJEL':
            return '', 'BDB', t, '', '', 'adat/bdb_szakasz_hu.tsv'
        if ok in ('BDB-KONYVFELOLDAS', 'BDB-HIVATKOZAS-STRONG-NINCS'):
            st, _, rest = t.partition(' ')
            return '', 'BDB', st, '', rest, rest
        if ok == 'SECE-HEBER-BETUCSERE':
            st, _, rest = t.partition(': ')
            return '', 'SECE', st, '', rest, 'konkordancia/SECE_G_teljes.tsv'
        szotar = 'BDB' if ok.startswith('BDB') else 'Thayer'
        m = re.match(r'^([GH]\d{4}) (?:sz)?(\d+): (?:(ismeretlen|futam|fordított|maqaf-vég) )?(.*)$', t)
        if not m:
            return '', szotar, '', '', t, ''
        hely = 'adat/bdb_szakasz_hu.tsv' if szotar == 'BDB' else 'adat/forditasok.tsv'
        jel = m.group(3) or ('nemet_fi' if ok == 'THAYER-FORRAS-OCR' else '')
        return jel, szotar, m.group(1), 'sz' + m.group(2), m.group(4), hely

    def _hibaok(self, ok):
        H = self.H
        kulcs = HIBAOK[ok]
        if kulcs == 'pontcim_lap_jelolt' and not self.elonezet:
            raise LapKell('a lapelőnézet apparátuscímeit méri')
        if kulcs == 'pontcim':
            return self._pontcim()
        if kulcs == 'sece_homonim':
            return self._sece_homonim()
        try:
            tabla_db, lap_db, peldak = H.REGISZTER[kulcs]()
        except FileNotFoundError as e:
            if self.elonezet:
                raise LapKell(str(e))
            raise
        if tabla_db is None:
            tabla_db = lap_db
        megj = []
        if H.CSOPORT_SOROK.get(kulcs):
            megj += H.CSOPORT_SOROK[kulcs]
        ketoldalu = kulcs in KETOLDALU
        if ketoldalu:
            megj.append('lapoldal %s; táblaoldal: %s' % (
                'mérve: %s' % lap_db if lap_db is not None else 'nincs mérve (LAP_KELL)', tabla_db))
        if ok.startswith('pontcim_'):
            megj.append('nincs a hibaokok.tsv-ben (regiszterbeli ok)')
        o = _ossz(ok, 'hibaok_szamlalo.py:' + kulcs, [], reszletezve='nem', megjegyzes='; '.join(megj), hiba=tabla_db,
                  jelolt='', nyitott='', nem_hiba='', kivetel='', elavult_kivetel='')
        if H.NYITOTT.get(kulcs):
            o['nyitott'] = len(H.NYITOTT[kulcs])
        if ketoldalu and lap_db is None:
            o['meres'] = 'TABLA_MERT'      # a szám csak a táblaoldal; a --ok 0 csak lapelőnézettel adható
        elif ketoldalu:
            o['hiba'] = (tabla_db or 0) + lap_db
        return [], o

    def _pontcim(self):
        H = self.H
        mert, _lap, peldak = H.szamol_pontcim()
        m = re.search(r'jeloltek=(\d+); hiba=(\d+) \(ebből fordított (\d+)\); nyitott=(\d+); megoldott=(\d+); '
                      r'besorolatlan=(\d+); elavult_itelet=(\d+)', peldak[0])
        if not m:
            raise RuntimeError('a pontcim fejsora nem olvasható: %r' % peldak[0])
        jeloltek, hiba, ford, nyitott, megoldott, besorolatlan, elavult = (int(x) for x in m.groups())
        itelet_t = H.itelet_tabla('pontcim_itelet.tsv', 'pontcim_itelet_ertelmez')
        sorok = []
        for strong, sorszam, bdb_id, ut, _jel in H.pontcim_jeloltek():
            v = itelet_t.get((strong, sorszam))
            sorok.append(_sor('pontcim', '', 'BDB', strong, 'sz' + sorszam, '%s|%s %s' % (strong, sorszam, ut), bdb_id,
                              'adat/bdb_szakasz_hu.tsv', 'jelolt', 'itelet: ' + v[3] if v else 'nincs ítéletsor'))
        megj = ('hibaszám az ítélettáblából (a sorok mind jelöltek): hiba=%d (ebből fordított %d), nyitott=%d, '
                'megoldott=%d, besorolatlan=%d, elavult_itelet=%d; a régi számláló kiírt száma %d '
                '(besorolatlan vagy elavult sor esetén a jelöltszám)') % (hiba, ford, nyitott, megoldott, besorolatlan,
                                                                        elavult, mert)
        return sorok, _ossz('pontcim', 'hibaok_szamlalo.py:pontcim', sorok, megjegyzes=megj, hiba=hiba, nyitott=nyitott,
                            jelolt=jeloltek)

    def _sece_homonim(self):
        H = self.H
        hiba_db, _lap, _peldak = H.szamol_sece_homonim()
        feloldott = {(g, h) for g, h, _e in H.b81_sorok()}
        itelet_t = H.itelet_tabla('sece_homonim_itelet.tsv', 'sece_homonim_itelet_ertelmez')
        sorok = []
        for g, h, e, fo, n, n_alsor, n_fo in H.sece_homonim_jeloltek():
            nev = '%s|%s→%s (fő %s; token %d, alsor %d, fő %d)' % (g, h, e, fo, n, n_alsor, n_fo)
            v = (itelet_t.get((g, h, e)) or ('',))[0]
            if (g, h) in feloldott:
                allapot, tanu = 'nem_hiba', 'B81-ben feloldott (adat/sece_homonim_alsor.tsv)'
            elif v == 'nem_hiba':
                allapot, tanu = 'nem_hiba', 'adat/sece_homonim_itelet.tsv'
            elif v == 'nem_eldontheto':
                allapot, tanu = 'nyitott', 'adat/sece_homonim_itelet.tsv'
            else:
                allapot, tanu = 'hiba', ''
            sorok.append(_sor('sece_homonim', '', 'SECE', g, '', nev, e, h, allapot, tanu))
        o = _ossz('sece_homonim', 'hibaok_szamlalo.py:sece_homonim', sorok,
                  megjegyzes='szűkített (lexema/nev, nem sorok): %d' % len(H.SECE_HOMONIM_SZUKITETT))
        if o['hiba'] != hiba_db or o['nyitott'] != len(H.NYITOTT.get('sece_homonim', [])):
            raise RuntimeError('a sece_homonim sorai nem egyeznek a számlálóval: %d/%d hiba' % (o['hiba'], hiba_db))
        return sorok, o

    def _lap_szoveg(self, lap):
        for ut in (os.path.join(self.elonezet, 'lexikon', lap + '_TUDOMANYOS.md'),):
            if os.path.isfile(ut):
                with open(ut, encoding='utf-8') as f:
                    return f.read()
        raise LapKell('hiányzó lap az előnézetben: %s' % lap)

    def _d23(self, ok):
        if not self.elonezet:
            raise LapKell('kész lapot olvas (d23_szamlalok); --elonezet kell')
        D = self.D
        lapok = list(D.LAPOK)
        ctx = D.betolt(self.gy, self.elonezet, lapok)
        hianyzik = [l for l in lapok if l not in ctx['lapok']]
        if hianyzik:
            raise LapKell('hiányzó lap az előnézetben: %s' % ', '.join(hianyzik))
        r = dict(D.SZAMLALOK)[ok](ctx)
        sorok = []
        for hol, lista in (('tabla', r['tabla'] or []), ('lap', r['lap'])):
            for x in lista:
                kulcs = ' | '.join(str(v) for v in x) if isinstance(x, (list, tuple)) else str(x)
                sorok.append(_sor(ok, hol, hol, '', '', kulcs, '', str(x[0]) if isinstance(x, (list, tuple)) else '',
                                  'hiba'))
        return sorok, _ossz(ok, 'd23_szamlalok.py', sorok, megjegyzes='lapok: %s' % ','.join(lapok))

    def _ki16_lap(self, ok):
        if ok == 'PROZA-TENY' and not self.elonezet:
            return self._proza_forras()
        if ok == 'K-INDOK' and not self.elonezet:
            return self._kindok_adat()
        if not self.elonezet:
            raise LapKell('kész lapot olvas (ki16_szamlalo); --elonezet kell')
        modul = self.KG if ok in self.KG.OK_IDK else (self.KP if ok in self.KP.OK_IDK else self.KA)
        sorok = []
        for lap in self.KG.LAPOK:
            szoveg = self._lap_szoveg(lap)
            for o, n, idezet in modul.talalatok(lap, szoveg):
                if o == ok:
                    sorok.append(_sor(ok, '', 'lap', '', '', idezet, idezet, '%s:%d' % (lap, n), 'hiba'))
        return sorok, _ossz(ok, 'ki16_szamlalo (lap)', sorok, megjegyzes='lapok: %s' % ','.join(self.KG.LAPOK))

    def _proza_forras(self):
        sorok = []
        fajlok = sorted(glob.glob(os.path.join(self.gy, 'motivumok', '*.md')))
        if not fajlok:
            raise FileNotFoundError('nincs motivumok/*.md a mért fában: %s' % self.gy)
        for ut in fajlok:
            lap = os.path.splitext(os.path.basename(ut))[0]
            with open(ut, encoding='utf-8') as f:
                szoveg = f.read()
            for _o, n, idezet in self.KP.talalatok(lap, szoveg):
                sorok.append(_sor('PROZA-TENY', '', 'proza', '', '', idezet, idezet, 'motivumok/%s.md:%d' % (lap, n),
                                  'hiba'))
        return sorok, _ossz('PROZA-TENY', 'ki16_szamlalo/proza.py (forrás)', sorok,
                            megjegyzes='a kész lap helyett a %d motivumok/*.md forráson mérve' % len(fajlok))

    def _kindok_adat(self):
        KA, SK = self.KA, self.SK
        with open(os.path.join(self.gy, 'adat', 'jeloltek.tsv'), encoding='utf-8') as f:
            s = [(i, x.rstrip('\r\n').split('\t')) for i, x in enumerate(f, 1) if x.strip() and not x.startswith('#')]
        fej = s[0][1]
        minta_cache, sorok = {}, []
        okok_ut = os.path.join(self.gy, 'adat', 'elutasitasi_okok.tsv')
        for i, r in s[1:]:
            d = dict(zip(fej, r))
            for refek, mondat in KA._KINDOK_MINTAK:
                if d.get('igehely') not in refek or d.get('dontes') != 'elutasítva':
                    continue
                if d['id'] not in minta_cache:
                    minta_cache[d['id']] = SK.okok(d['id'], okok_ut)
                indok = unicodedata.normalize('NFC', d.get('indoklas', ''))
                cimke = unicodedata.normalize('NFC', SK.elutasitas_oka(d.get('indoklas', ''), minta_cache[d['id']]))
                if mondat in indok or mondat in cimke:
                    sorok.append(_sor('K-INDOK', '', 'adat', '', '', '%s|%s' % (d['id'], d['igehely']), mondat,
                                      'adat/jeloltek.tsv:%d' % i, 'hiba', 'címke: ' + cimke, ''))
        return sorok, _ossz('K-INDOK', 'ki16_szamlalo/adat.py (jeloltek.tsv)', sorok,
                            megjegyzes='a szabály a jeloltek.tsv elutasított sorain (indoklás vagy elutasítási címke)')

    # --- a négy teljes hatókörű adatmérés --------------------------------------------------------------------
    def _szamozott(self, *reszek):
        with open(os.path.join(self.gy, *reszek), encoding='utf-8') as f:
            s = [(i, x.rstrip('\r\n').split('\t')) for i, x in enumerate(f, 1) if x.strip() and not x.startswith('#')]
        fej = s[0][1]
        return [(i, dict(zip(fej, r))) for i, r in s[1:]]

    def _bdb_jelolt(self):
        """A `BDB_JELOLT` számozott sorai. A hiányzó, üres, csak fejléces vagy más oszlopú tábla hiba, nem nulla találat."""
        ut = os.path.join(self.gy, *BDB_JELOLT.split('/'))
        if not os.path.isfile(ut):
            raise FileNotFoundError('hiányzó bemenet: %s (%s); a hiány nem nulla találat' % (BDB_JELOLT, self.gy))
        with open(ut, encoding='utf-8') as f:
            fej = next((x.rstrip('\r\n').split('\t') for x in f if x.strip() and not x.startswith('#')), [])
        hianyzik = [x for x in ('strong', 'sorszam', 'hiba', 'forras_alak', 'javitott_alak', 'allapot', 'indok')
                    if x not in fej]
        if hianyzik:
            raise ValueError('üres vagy más szerkezetű bemenet: %s, hiányzó oszlop: %s' % (BDB_JELOLT, ', '.join(hianyzik)))
        sorok = self._szamozott(*BDB_JELOLT.split('/'))
        if not sorok:
            raise ValueError('csak fejléces bemenet, adatsor nélkül: %s' % BDB_JELOLT)
        return sorok

    def _osszetett_megj(self, hibak):
        """Az összetett okú (`a+b`) nyitott sorok, amelyek egyik tagja a `hibak` közt van: nem számítanak, de látszanak."""
        c = collections.Counter(d['hiba'] for _i, d in self._bdb_jelolt() if d['allapot'] == 'jelolt_marad'
                                and '+' in d['hiba'] and set(d['hiba'].split('+')) & set(hibak))
        return '; összetett okú nyitott sor (nem számít, nem részletezve): %s' % (
            ', '.join('%s %d' % x for x in sorted(c.items())) or '0')

    def _forras_javitas(self, ok, hibak, jel=lambda d: d['hiba']):
        sorok, latott = [], collections.Counter()
        for i, d in self._bdb_jelolt():
            if d['allapot'] != 'jelolt_marad' or d['hiba'] not in hibak:
                continue
            kulcs = '%s %s: %s' % (d['strong'], d['sorszam'], d['forras_alak'])
            latott[kulcs] += 1
            if latott[kulcs] > 1:      # ugyanaz az alak a szakaszban többször: a kulcs egyedi maradjon (ítélettáblához)
                kulcs += ' #%d' % latott[kulcs]
            sorok.append(_sor(ok, jel(d), 'BDB', d['strong'], 'sz' + d['sorszam'], kulcs, d['forras_alak'],
                              '%s:%d' % (BDB_JELOLT, i), 'jelolt', d.get('indok', '')[:80], 'TAHOT'))
        return sorok

    def _l11(self):
        sorok = self._forras_javitas('L11-SORREND', ('heber_sorrend',),
                                     lambda d: l11_jel(d['forras_alak'], d['indok'], d['javitott_alak']))
        c = collections.Counter(s['jel'] for s in sorok)
        return sorok, _ossz('L11-SORREND', BDB_JELOLT, sorok,
                            megjegyzes='heber_sorrend · jelolt_marad, teljes hatókör; jel: heber_sorrend %d (ez az ÉRTÉK), '
                                       'geres_helyzet %d (egy héber szó, vagy csak a geres/szóköz mozdul), sziglum_helyzet %d (ugyanez, de a '
                                       'sorban sziglum áll; a helye vakon nem írható); az utóbbi kettő nem szórendhiba, '
                                       'de nyitott jelölt' % (c['heber_sorrend'], c['geres_helyzet'], c['sziglum_helyzet'])
                            + self._osszetett_megj(('heber_sorrend',)))

    def _l12(self):
        sorok = self._forras_javitas('L12-BETUCSERE', ('pe_mem', 'res_dalet', 'atiras'))
        jeloltek = len(sorok)
        c = collections.Counter(s['jel'] for s in sorok)
        rx = L12_ISMERT_RX
        cellak, helyek, ismert = {}, collections.defaultdict(list), collections.Counter()
        for i, d in self._szamozott('konkordancia', 'BDB_teljes_unabridged.tsv'):
            st = d['Strong_padded']
            cellak[st] = d.get('Teljes_szocikk', '')
            szoveg = unicodedata.normalize('NFC', cellak[st])
            for m in rx.finditer(szoveg):
                indok = L12_NEM_HIBA.get((st, m.group(0)))
                allapot = 'nem_hiba' if indok else 'hiba'
                ismert[allapot] += 1
                if not indok:
                    helyek[st].append((m.start(), m.end()))
                sorok.append(_sor('L12-BETUCSERE', 'ismert_alak', 'BDB', st, '',
                                  '%s @%d %s' % (st, m.start(), m.group(0)), m.group(0),
                                  'konkordancia/BDB_teljes_unabridged.tsv:%d' % i, allapot,
                                  indok or szoveg[max(0, m.start() - 30):m.end() + 20],
                                  'L12_ISMERT (megerősített alak)'))
        BS = importlib.import_module('bdb_szabaly')
        szovegek = self._szakasz_szovegek()

        def egybeesik(d):
            if d['strong'] not in helyek:
                return False
            kezd = len(unicodedata.normalize('NFC', cellak[d['strong']][:int(d['poz'])]))
            veg = kezd + len(unicodedata.normalize('NFC', d['mai_alak']))
            return any(a < veg and b > kezd for a, b in helyek[d['strong']])

        forras = BDB_JELOLT + ' + BDB teljes szöveg + tanu/bdb_szabaly.py'
        miert = self._szabaly_or('L12-BETUCSERE', L12_TABLA)
        if miert:
            return self._elavult('L12-BETUCSERE', forras, L12_TABLA, miert)
        uj, elavult, szaml, arva = szabaly_sorok(
            'L12-BETUCSERE', L12_TABLA, self._szamozott(*L12_TABLA.split('/')), cellak,
            lambda d: BS.l12_el(d['strong'], d['mai_alak'], szovegek), egybeesik, BS.L12_SZAMITO,
            self._nem_hiba('L12-BETUCSERE'))
        if elavult:
            return self._elavult('L12-BETUCSERE', forras, L12_TABLA,
                                 '%d táblasor cella_hash-e nem egyezik a mai cellával' % elavult)
        if arva:
            return self._elavult('L12-BETUCSERE', forras, L12_TABLA, 'árva nem_hiba sor (%s): %s' % (
                NEM_HIBA_TABLA, ', '.join('%s @%s %s' % k for k in arva)))
        sorok += uj
        return sorok, _ossz('L12-BETUCSERE', forras, sorok,
                            megjegyzes='jelölt (nem számít): %s = %d; ismert alak a BDB teljes szövegén: %d hiba, '
                                       '%d nem_hiba; %s; kézi nem_hiba (nem számít): %d' % (
                                ', '.join('%s %d' % (k, c[k]) for k in ('pe_mem', 'res_dalet', 'atiras')), jeloltek,
                                ismert['hiba'], ismert['nem_hiba'],
                                _szabaly_megj(szaml, BS.L12_SZAMITO, BS.L12_JELOLT),
                                sum(s['allapot'] == 'nem_hiba' for s in uj))
                            + self._osszetett_megj(('pe_mem', 'res_dalet', 'atiras')))

    def _nem_hiba(self, ok):
        return {(d['strong'], d['poz'], unicodedata.normalize('NFC', d['alak'])): d['indok']
                for _i, d in self._szamozott(*NEM_HIBA_TABLA.split('/')) if d['ok_id'] == ok}

    def _szabaly_or(self, ok, tabla, fejsorok=()):
        """A tábla-őr oka, vagy None; a kézi `nem_hiba` tábla hiánya is elavulás."""
        if not os.path.isfile(os.path.join(self.gy, *NEM_HIBA_TABLA.split('/'))):
            return 'hiányzó tábla: ' + NEM_HIBA_TABLA
        return tabla_or(self.gy, self.tar.hash12, tabla, fejsorok)

    def _elavult(self, ok, forras, tabla, miert):
        return [], _ossz(ok, forras, [], meres='ELAVULT', reszletezve='nem',
                         megjegyzes='%s; a táblát újra kell generálni: python eszkozok/tanu/bdb_szabaly.py --ir (%s)' % (
                             miert, tabla))

    def _szakasz_szovegek(self):
        """{strong: [a szakaszok angol és magyar szövegei]} az `el`-próbához."""
        ki = collections.defaultdict(list)
        for fajl, mezo in (('bdb_szakaszok.tsv', 'szoveg'), ('bdb_szakasz_hu.tsv', 'szoveg_hu')):
            for _i, d in self._szamozott('adat', fajl):
                ki[d['strong']].append(d.get(mezo, ''))
        return ki

    def _vershiv(self):
        # az ismert alakok adatoldali alakja: a lap a héber számozást átírja („1Móz 32:8 (héber számozás: 32:9)”), az
        # adatban még a héber szám áll
        mintak = (self.KA._VERSHIV[0],
                  re.compile(re.escape(unicodedata.normalize('NFC', 'שִׁמְךָ')) + '[\u200e\u200f\\s]*1Móz 32:9'),
                  # H7121 sz32: helyesen Ézs 65:15 (KI16.7-M; a lapon „vö. 65:11 (שֵׁם אַחֵר …”)
                  re.compile(r'vö\. 65:11 \(' + re.escape(unicodedata.normalize('NFC', 'אַחֵר שֵׁם'))))
        sorok = []
        for i, d in self._szamozott('adat', 'bdb_szakasz_hu.tsv'):
            szoveg = unicodedata.normalize('NFC', d.get('szoveg_hu', ''))
            for rx in mintak:
                for m in rx.finditer(szoveg):
                    sorok.append(_sor('BDB-VERSHIV', 'ismert_alak', 'BDB', d['strong'], 'sz' + d['sorszam'],
                                      '%s %s: %s' % (d['strong'], d['sorszam'], m.group(0)), m.group(0),
                                      'adat/bdb_szakasz_hu.tsv:%d' % i, 'hiba',
                                      szoveg[max(0, m.start() - 30):m.end() + 20], 'ki16_szamlalo/adat.py ismert alakok'))
        n = len(self.F.bdb_hivatkozas_strong_nincs(self.gy))
        BS = importlib.import_module('bdb_szabaly')
        cellak = {d['Strong_padded']: d.get('Teljes_szocikk', '')
                  for _i, d in self._szamozott('konkordancia', 'BDB_teljes_unabridged.tsv')}
        hivatkozasok = collections.defaultdict(list)
        for _i, d in self._szamozott('adat', 'bdb_vers_jelentes.tsv'):
            if d['poz'].isdigit():
                hivatkozasok[d['strong']].append((int(d['poz']), d['mt_vers']))
        hibas = {s['strong'] for s in sorok}
        forras = 'ki16_szamlalo/adat.py alakjai + tanu/bdb_szabaly.py'
        miert = self._szabaly_or('BDB-VERSHIV', VERSHIV_TABLA, ('lefedetlen:', 'nem_ide_tartozik:'))
        if miert:
            return self._elavult('BDB-VERSHIV', forras, VERSHIV_TABLA, miert)
        uj, elavult, szaml, arva = szabaly_sorok(
            'BDB-VERSHIV', VERSHIV_TABLA, self._szamozott(*VERSHIV_TABLA.split('/')), cellak,
            lambda d: BS.vershiv_el(d['strong'], d['poz'], d['regi'], hivatkozasok),
            lambda d: d['strong'] in hibas and VERSHIV_ISMERT_HELY.get(d['strong']) == int(d['poz']),
            BS.VERSHIV_SZAMITO, self._nem_hiba('BDB-VERSHIV'))
        if elavult:
            return self._elavult('BDB-VERSHIV', forras, VERSHIV_TABLA,
                                 '%d táblasor cella_hash-e nem egyezik a mai cellával' % elavult)
        if arva:
            return self._elavult('BDB-VERSHIV', forras, VERSHIV_TABLA, 'árva nem_hiba sor (%s): %s' % (
                NEM_HIBA_TABLA, ', '.join('%s @%s %s' % k for k in arva)))
        sorok += uj
        with open(os.path.join(self.gy, *VERSHIV_TABLA.split('/')), encoding='utf-8') as f:
            nem_ide = '; '.join(x[2:].strip() for x in f if x.startswith(('# lefedetlen:', '# nem_ide_tartozik:')))
        return sorok, _ossz('BDB-VERSHIV', forras, sorok,
                            megjegyzes='hiba: ismert alakok; %s; kézi nem_hiba (nem számít): %d; %s; a BDB-HIVATKOZAS-STRONG-NINCS sorai (%d) a '
                                       'jeloltek.tsv-ben, itt nem ismételve' % (
                                           _szabaly_megj(szaml, BS.VERSHIV_SZAMITO, BS.VERSHIV_JELOLT),
                                           sum(s['allapot'] == 'nem_hiba' for s in uj), nem_ide, n))

    def _thayer_ismert(self):
        """Az ismert, megerősített Thayer-hibák (G2671; `ki16_szamlalo/adat.py` `_THAYER`) a javított magyar szövegen."""
        sorok = []
        for (strong, sz), hu in self.F.thayer_hu(self.gy).items():
            szoveg = unicodedata.normalize('NFC', hu)
            for alak in THAYER_ISMERT:
                for m in re.finditer(re.escape(unicodedata.normalize('NFC', alak)), szoveg):
                    sorok.append(_sor('THAYER-OCR', 'ismert_alak', 'Thayer', strong, sz,
                                      '%s %s ismert @%d %s' % (strong, sz, m.start(), alak), alak,
                                      'adat/forditasok.tsv', 'hiba', szoveg[max(0, m.start() - 30):m.end() + 20],
                                      'THAYER_ISMERT (megerősített alak)'))
        return sorok

    def _thayer(self):
        sorok, extra = tb.meres(self.tar, self.gy, self.F)
        self.thayer_extra = extra
        self.merhetetlen = tb.merhetetlen(sorok, self.tar, self.gy)
        sorok += self._thayer_ismert()
        o = _ossz('THAYER-OCR', 'adatmero/thayer_belso.py', sorok,
                  megjegyzes='a hat belső jel (jelölt) és az ismert, megerősített alakok (hiba); sorok: '
                             'naplok/THAYER_BELSO_meres/jeloltek.tsv; géppel nem mérhető: THAYER-HELYTELEN-SZO-JELOLETLEN')
        return sorok, o

    def _illesztes(self):
        """A leltar `nem_azonositott` függvénye a lapgen bemenetén (b19-szűréssel). A fájlokat a `tar` alól olvasva adja
        át, a mért gyökérből."""
        L = importlib.import_module('illesztes.leltar')

        def sorai(rel):
            with open(os.path.join(self.gy, *rel.split('/')), encoding='utf-8', newline='') as f:
                return L.tsv(szoveg=f.read())

        bdb_sz_ut, bdb_en_ut, vj_ut = BEMENETEK['ILLESZTES-ELVESZETT']
        bdb_en = {r['Strong_padded']: r['Teljes_szocikk'] for r in sorai(bdb_en_ut)}
        talalatok = L.nem_azonositott(L.csoportosit(sorai(bdb_sz_ut)), bdb_en, sorai(vj_ut))
        sorok = [_sor('ILLESZTES-ELVESZETT', '', 'BDB', st, '', '%s %s: %s' % (st, sorszam, hiv), hiv, vj_ut, 'hiba')
                 for st, sorszam, hiv in talalatok]
        return sorok, _ossz('ILLESZTES-ELVESZETT', 'illesztes/leltar.py:nem_azonositott', sorok,
                            megjegyzes='nem azonosított szócikkű példahivatkozás a lapgen bemenetén (b19-szűréssel)')

    # --- futtatás ----------------------------------------------------------------------------------------------
    def _mer_egyet(self, ok):
        try:
            if ok in FOLT_OKOK:
                return self._folt(ok)
            if ok in HIBAOK:
                return self._hibaok(ok)
            if ok in D23_OKOK:
                return self._d23(ok)
            if ok == 'L11-SORREND':
                return self._l11()
            if ok == 'L12-BETUCSERE':
                return self._l12()
            if ok == 'BDB-VERSHIV':
                return self._vershiv()
            if ok == 'THAYER-OCR':
                return self._thayer()
            if ok in ILLESZTES_OKOK:
                return self._illesztes()
            return self._ki16_lap(ok)
        except LapKell as e:
            return [], _ossz(ok, 'lapot olvasó ok', [], meres='LAP_KELL', reszletezve='nem', megjegyzes=str(e))

    def mer(self, okok=None):
        for ok in (okok or MINDEN_OK):
            t = time.perf_counter()
            self.eredmeny[ok] = self._mer_egyet(ok)
            self.ido[ok] = time.perf_counter() - t
        return self.eredmeny

    def ok_hash(self, ok):
        """Az ok összes bemenetének ujjlenyomata (az összesítő `bemenet_hash` oszlopa); nem deklarált bemenetnél üres."""
        kulcsok = [k for k in BEMENETEK if k == ok or k.startswith(ok + ':')]
        return '+'.join(self.bemenet_hash(k) for k in kulcsok) if len(kulcsok) == 1 else hashlib.sha256(
            ''.join(self.bemenet_hash(k) for k in kulcsok).encode('ascii')).hexdigest()[:12] if kulcsok else ''

    # --- ujjlenyomatok, sorok, táblák -------------------------------------------------------------------------
    def bemenet_hash(self, kulcs):
        """A `kulcs` (ok vagy `ok:jel`) bemeneteinek rövid ujjlenyomata. A hiányzó bemenet hiba, nem csendes „nincs”."""
        h = hashlib.sha256()
        for minta in BEMENETEK[kulcs]:
            utak = sorted(glob.glob(os.path.join(self.gy, *minta.split('/'))))
            if not utak:
                raise FileNotFoundError('%s: hiányzó bemenet: %s (%s)' % (kulcs, minta, self.gy))
            for ut in utak:
                rel = os.path.relpath(ut, self.gy).replace('\\', '/')
                if ut not in self.hashek:
                    self.hashek[ut] = self.tar.hash12(ut)
                h.update(('%s@%s\n' % (rel, self.hashek[ut])).encode('utf-8'))
        return h.hexdigest()[:12]

    def hianyzo_bemenetek(self):
        """A deklarált, de a mért fában nem található bemenetek `ok: minta` alakban."""
        return ['%s: %s' % (k, m) for k, mintak in BEMENETEK.items() for m in mintak
                if not glob.glob(os.path.join(self.gy, *m.split('/')))]

    def ellenoriz_bemenetek(self):
        hianyzik = self.hianyzo_bemenetek()
        if hianyzik:
            raise FileNotFoundError('hiányzó bemenet (%s): %s' % (self.gy, '; '.join(hianyzik)))

    def forras_fejlec(self, kulcsok):
        utak = []
        for k in kulcsok:
            for minta in BEMENETEK.get(k, ()):
                if minta not in utak:
                    utak.append(minta)
        reszek = []
        for minta in utak:
            fajlok = sorted(glob.glob(os.path.join(self.gy, *minta.split('/'))))
            if '*' in minta:
                h = hashlib.sha256()
                for ut in fajlok:
                    if ut not in self.hashek:
                        self.hashek[ut] = self.tar.hash12(ut)
                    h.update(self.hashek[ut].encode('ascii'))
                reszek.append('%s(%d)@%s' % (minta, len(fajlok), h.hexdigest()[:12]))
            elif fajlok:
                if fajlok[0] not in self.hashek:
                    self.hashek[fajlok[0]] = self.tar.hash12(fajlok[0])
                reszek.append('%s@%s' % (minta, self.hashek[fajlok[0]]))
        return '# forras: ' + ' + '.join(reszek)

    def sorok_adatmero(self, okok=None):
        return [s for ok in (okok or MINDEN_OK) if ok in self.eredmeny and ok != 'THAYER-OCR'
                for s in self.eredmeny[ok][0]]

    def sorok_thayer(self):
        return list(self.eredmeny.get('THAYER-OCR', ([], None))[0])

    def thayer_osszesito(self):
        sorok = self.sorok_thayer()
        cs = collections.OrderedDict()
        for s in sorok:
            jel = s['jel']
            fo = jel.split('/')[0]
            cs.setdefault(fo, []).append(s)
            if jel != fo:
                cs.setdefault(jel, []).append(s)
        ex = self.thayer_extra
        megj = {
            'usz_hiv_szo_nincs': 'a %d hivatkozásból %d igazolt' % (ex.get('hivatkozas_osszes', 0),
                                                                 ex.get('hivatkozas_igazolt', 0)),
            'nem_usz_hiv': 'alosztályok: a jel/alosztály sorokban',
            'gorog_ismeretlen': 'a %d görög szóból (3+ betű); ismert alak a bíró-forrásokban: %d' % (
                ex.get('gorog_szo_osszes', 0), ex.get('ismert_gorog_alak', 0)),
            'kieso_elem': 'a %d szakaszban; az első öt minta (see_zaro, nyito_irasjel, szam_ures nem része)' % ex.get(
                'szakasz_osszes', 0),
            'zarojel_paratlan': 'egy sor egy nyersjel-találat; a „szó” az egyedi_strong; a %d szócikkből; %s' % (
                ex.get('zarojel_szocikk_osszes', 0), ex.get('zarojel_besorolas', {})),
            'filemon_filippi': '%d szakasz; ebből a magyar szövegben nincs „Filem”: %d szakasz, %d hivatkozás' % (
                ex.get('filemon_szakasz', 0), ex.get('filemon_magyarban_nincs_szakasz', 0),
                ex.get('filemon_magyarban_nincs_hivatkozas', 0)),
            'heber_alak': 'ítélettábla: %d sor (nem_hiba + nem_eldontheto); egy ítélet több találatot is lezárhat' % ex.get(
                'itelettabla_sor', 0),
        }
        ki = []
        for jel, l in cs.items():
            c = collections.Counter(s['allapot'] for s in l)
            ki.append({'jel': jel, 'sorok': len(l), 'egyedi_strong': len({s['strong'] for s in l}),
                       'egyedi_szakasz': len({(s['strong'], s['szakasz']) for s in l}), 'jelolt': c['jelolt'],
                       'nem_hiba': c['nem_hiba'], 'nyitott': c['nyitott'], 'besorolt': c['besorolt'],
                       'megjegyzes': megj.get(jel, '')})
        for nev in tb.SZABALYOK_BESOROL + tb.JELOLO_SZABALYOK:
            l = [s for s in sorok if s['tanu'].endswith('szabaly: ' + nev)]
            c = collections.Counter(s['allapot'] for s in l)
            ki.append({'jel': 'szabaly/' + nev, 'sorok': len(l), 'egyedi_strong': len({s['strong'] for s in l}),
                       'egyedi_szakasz': len({(s['strong'], s['szakasz']) for s in l}), 'jelolt': c['jelolt'],
                       'nem_hiba': c['nem_hiba'], 'nyitott': c['nyitott'], 'besorolt': c['besorolt'],
                       'megjegyzes': 'a sorok a jelek soraiban is szerepelnek (nem adandó hozzá)'})
        return ki

    def ir(self, ts=None, cel=None):
        """A táblák írása a `cel` (alap: a mért gyökér) alá. Előbb minden bemenet ellenőrzött és minden kimenet a
        memóriában kész; hiba esetén egyetlen tábla sem módosul."""
        self.ellenoriz_bemenetek()
        ts = ts or datetime.date.today().isoformat()
        a, t = os.path.join(cel or self.gy, ADAT_MAPPA), os.path.join(cel or self.gy, THAYER_MAPPA)
        kimenet = {}
        fej = '# GENERÁLT: eszkozok/adatmero/adatmero.py --ir — kézzel nem szerkesztendő (F241 KI22.1; l. eszkozok/adatmero/README.md).'
        adat_okok = [ok for ok in MINDEN_OK if ok != 'THAYER-OCR']
        thayer_bem = [k for k in BEMENETEK if k.startswith('THAYER-OCR:')]
        prov_fej = '# proveniencia: scope=%s | forras=' + PROV + ' | ts=' + ts

        def tabla(ut, scope, forras, fejlec, sorok, scope_mezo):
            reszek = [fej + '\n' + forras + '\n' + prov_fej % scope + '\n' + '\t'.join(fejlec) + '\n']
            for s in sorok:
                s = dict(s)
                s['proveniencia'] = 'scope=%s | forras=%s | ts=%s' % (scope_mezo(s), PROV, ts)
                reszek.append('\t'.join(_cellak(s[k]) for k in fejlec) + '\n')
            kimenet[ut] = ''.join(reszek)

        forras_a = self.forras_fejlec(adat_okok)
        forras_t = self.forras_fejlec(thayer_bem)
        tabla(os.path.join(a, 'jeloltek.tsv'), 'minden ok a Thayer belső jelei nélkül', forras_a, FEJLEC,
              self.sorok_adatmero(), lambda s: s['strong'] or s['ok_id'])
        tabla(os.path.join(a, 'osszesito.tsv'), 'minden ok', forras_a, OSSZ_FEJLEC,
              [dict(self.eredmeny[ok][1], bemenet_hash=self.ok_hash(ok)) for ok in MINDEN_OK if ok in self.eredmeny],
              lambda s: s['ok_id'])
        tabla(os.path.join(t, 'jeloltek.tsv'), 'a teljes Thayer-szakaszanyag', forras_t, FEJLEC,
              self.sorok_thayer(), lambda s: s['strong'] or s['ok_id'])
        tabla(os.path.join(t, 'osszesito.tsv'), 'a teljes Thayer-szakaszanyag', forras_t, THAYER_OSSZ_FEJLEC,
              self.thayer_osszesito(), lambda s: 'THAYER-OCR:' + s['jel'])
        kimenet[os.path.join(t, 'MERHETETLEN.md')] = self.merhetetlen
        # ideiglenes fájlok, majd csere: a félbeszakadt írás nem hagy csonka táblát
        os.makedirs(a, exist_ok=True)
        os.makedirs(t, exist_ok=True)
        ideiglenes = {ut: ut + '.tmp' for ut in kimenet}
        try:
            for ut, szoveg in kimenet.items():
                with open(ideiglenes[ut], 'w', encoding='utf-8', newline='\n') as f:
                    f.write(szoveg)
            for ut, tmp in ideiglenes.items():
                os.replace(tmp, ut)
        finally:
            for tmp in ideiglenes.values():
                if os.path.exists(tmp):
                    os.remove(tmp)

    def ertek(self, ok, jel, egyseg='sor'):
        """A `referencia.tsv` mért értéke. THAYER-OCR: jel = a jel neve (sor | strong | szakasz | kulcs);
        más ok: jel = állapot (hiba | jelolt | nyitott | nem_hiba), egység: sor."""
        sorok, o = self.eredmeny[ok]
        if ok == 'THAYER-OCR':
            if jel.startswith('hivatkozas_'):
                return self.thayer_extra[jel]
            l = [s for s in sorok if s['jel'] == jel or s['jel'].split('/')[0] == jel]
            if egyseg == 'strong':
                return len({s['strong'] for s in l})
            if egyseg == 'szakasz':
                return len({(s['strong'], s['szakasz']) for s in l})
            if egyseg == 'kulcs':
                return len({(s['strong'], s['szakasz'], s['alak']) for s in l})
            if egyseg == 'kulcs_nyitott':
                return len({(s['strong'], s['szakasz'], s['alak']) for s in l if s['allapot'] == 'nyitott'})
            return len(l)
        if o['meres'] == 'LAP_KELL':
            return o['meres']
        return o[jel]


def _nyomtat(m, okok):
    for ok in okok:
        sorok, o = m.eredmeny[ok]
        if o['meres'] in ('LAP_KELL', 'ELAVULT'):
            print('%s: %s (%s)' % (ok, o['meres'], o['megjegyzes']))
            continue
        print('%s: %shiba=%s jelolt=%s nyitott=%s nem_hiba=%s kivetel=%s  [%s] %.1f s' % (
            ok, '' if o['meres'] == 'MERT' else o['meres'] + ' ', o['hiba'], o['jelolt'], o['nyitott'], o['nem_hiba'], o['kivetel'], o['forras'], m.ido[ok]))
        if o['besorolt']:
            print('    besorolt=%s (szabály szerint, a sor megmaradt)' % o['besorolt'])
        if o['megjegyzes']:
            print('    ' + o['megjegyzes'])


def _ertek(ok, sorok, o):
    """Az `ÉRTÉK:` sor száma az ok eredményéből; None, ha nincs teljes mérés."""
    if o['meres'] != 'MERT' or o['hiba'] is None:
        return None
    jel = ERTEK_JELOLT_JEL.get(ok)
    return o['hiba'] + sum(1 for s in sorok if s['allapot'] == 'jelolt' and (
        s['jel'] == jel or (ok in SZABALY_OKOK and s['jel'].startswith('szabaly_'))))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--ok', help='vesszővel elválasztott ok-azonosítók')
    ap.add_argument('--ir', action='store_true', help='a táblák írása a naplok/ADATMERO_meres, THAYER_BELSO_meres alá')
    ap.add_argument('--gyoker', default=REPO)
    ap.add_argument('--elonezet', default=os.environ.get('ADATMERO_ELONEZET') or None)
    ap.add_argument('--itelet', help='ítélettábla-mappa ellenőrzése')
    ap.add_argument('--tetelek', help='tételtábla-mappa ellenőrzése')
    a = ap.parse_args(argv)
    for nev in ('ok', 'itelet', 'tetelek'):
        v = getattr(a, nev)
        if v is not None and not v.replace(',', '').strip():
            ap.error('a --%s értéke üres: nincs mit mérni' % nev)
    if a.itelet is not None or a.tetelek is not None:
        if a.ok is not None or a.ir:
            ap.error('a --itelet / --tetelek mellett a --ok és az --ir nem futna le')
        kod = 0
        if a.itelet is not None:
            kod |= itelet.ellenoriz_itelet(a.itelet, a.gyoker)
        if a.tetelek is not None:
            kod |= itelet.ellenoriz_tetelek(a.tetelek, a.gyoker)
        return kod
    if os.path.realpath(a.gyoker) != os.path.realpath(REPO):
        # több régi számláló a saját repójából is olvas: másik fán kevert, jelzés nélküli mérés lenne
        ap.error('másik fát a saját eszkozok/adatmero/adatmero.py-jával mérj; a --gyoker csak --itelet / --tetelek mellett él')
    okok = None
    kert = []
    ismeretlen = []
    if a.ok is not None:
        if a.ir:
            ap.error('az --ir a teljes mérés táblái írja, --ok mellett tiltott')
        kert = [x.strip() for x in a.ok.split(',') if x.strip()]
        ismeretlen = [x for x in kert if x not in MINDEN_OK]
        okok = [x for x in kert if x in MINDEN_OK]
    t0 = time.perf_counter()
    with Meres(a.gyoker, a.elonezet) as m:
        try:
            if a.ir:
                m.ellenoriz_bemenetek()
            if okok is None or okok:
                m.mer(okok)
            mertek = okok if okok is not None else list(MINDEN_OK)
            if a.ir:
                m.ir()
        except (OSError, ValueError) as e:
            if not a.ir:
                raise
            print('HIBA: a táblák írása megállt, egyetlen tábla sem módosult: %s' % e, file=sys.stderr)
            return 2
        sert = m.tar.ellenoriz_sertetlenseg()
        tobbszor = m.szamlalo.tobbszor()
        _nyomtat(m, mertek)
        hibak = sum(int(m.eredmeny[ok][1]['hiba'] or 0) for ok in mertek)
        lap_kell = [ok for ok in mertek if m.eredmeny[ok][1]['meres'] != 'MERT']
        elavult = [ok for ok in mertek if m.eredmeny[ok][1]['meres'] == 'ELAVULT']
    for x in ismeretlen:
        print('%s: ISMERETLEN ok (nincs a regiszterben)' % x)
    print('olvasott fájl: %d, többször olvasott: %d; átírt gyorsítótár-bejegyzés: %d; idő: %.1f s' % (
        len(m.szamlalo.db), len(tobbszor), len(sert), time.perf_counter() - t0))
    if tobbszor or sert:
        print('HIBA: %s %s' % (sorted(tobbszor)[:5], sert[:5]), file=sys.stderr)
        return 4
    if len(kert) == 1 and okok:
        ertek = _ertek(okok[0], *m.eredmeny[okok[0]])
        if ertek is not None:
            print('ÉRTÉK: %d' % ertek)      # mindig az utolsó kimeneti sor
    if a.ok is not None:
        return 3 if (ismeretlen or lap_kell) else (1 if hibak else 0)
    return 3 if elavult else 0


if __name__ == '__main__':
    sys.exit(main())
