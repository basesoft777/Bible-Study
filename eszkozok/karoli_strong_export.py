#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
karoli_strong_export.py -- a Károli 1908 – Strong szóillesztés nyílt mag (CC BY 4.0) generált exportja (F175,
FELADATOK #175).

A #22 gépi Károli–héber/görög párosítása (`adat/karoli_strong/parok_*.tsv`, `szavak_*.tsv`) a #172-ben mért
állapotban, változatlanul (1. változat): könyvenként egy pár- és egy szótábla OSIS-kulccsal, a Károli 1908
versszövege, és a #172 mérési eredménye (`meres.tsv`). A héber és görög szóalak (a TAHOT/TAGNT szövege) nem kerül
a csomagba: az eredeti szót a vers, a sorszáma és a Strong-száma azonosítja (az F174 mintája, a 2026-11-08-i
szerkesztői döntés: harmadik fél adata nem megy be). A külső összevetés forrásának adata sem: csak az összesített
egyezés.

Kimenet: `nyilt_karoli_strong/` — a mappa tartalma 1:1-ben a nyilvános adatrepó gyökere; a szerkezet (gyökér,
`data/`, `docs/hu|en/`, `paper/`) a `karoli_csomag.py`-ban áll. Determinisztikus, újrafuttatva bájtazonos. Nincs
`export-ignore`: a mappa mindent kiad, ami benne áll. A `paper/` kézi forrás: a generátor nem írja és nem törli (ha
ott áll, az ellenőrző összegbe kerül). A rövid közlemény hu/en tervezete (belső anyag) a csomagon kívül, a
`kozlemeny/note/karoli_strong/` alatt generálódik, gépi jelöléssel.

A nyilvános szövegek prózája itt áll; minden szám az adatból vagy a #172 mérőtábláiból számolódik (`szamok()`),
kézzel nem kerül a szövegbe. Ha egy szám nem olvasható ki, a szkript megáll.

TSV-olvasás `split('\\t')`, írás `'\\t'.join()` (nem `csv`).

Használat:
    python eszkozok/karoli_strong_export.py [--kimenet nyilt_karoli_strong]
"""
import argparse
import glob
import hashlib
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import nyilt_mag_export as NM  # noqa: E402  (OSIS-kulcs, közös azonosítók)
import karoli_strong_szovegek as SZ  # noqa: E402  (a nyilvános szövegek prózája)
import karoli_csomag as CS  # noqa: E402  (a csomag szerkezete)
import karoli_egyutt as EG  # noqa: E402  (a „két adatkészlet együtt” szakasz)
from nevelo import (NEVELO_SZAM_RX, MAGANHANGZO, szam_nevelo, szo_nevelo,  # noqa: E402,F401  (közös névelő-szabály)
                    nevelo_javit, nevelo_hibak)

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

GYOKER = NM.GYOKER
KIMENET = 'nyilt_karoli_strong'
# a concept DOI (2026-11-15): a verzió-DOI nem áll a fájlokban; a verziót a szám jelöli (1.0)
DOI = '10.5281/zenodo.24141883'
DOI_MODERN = '10.5281/zenodo.24141949'
DOI_MERT = '10.5281/zenodo.24141884'                     # a mért 1.0 verzió DOI-ja (a kézirat hivatkozásában; a lektor 7. köre)
DOI_MAG = '10.5281/zenodo.24141611'                      # a motívum-adatmag concept DOI-ja (a nyilt_mag/ nem változik)
KANONIKUS_HELY = 'https://doi.org/' + DOI
# a kézirat (JOHD data paper) Dataset Description-mezői: a Zenodo-rekord adatai (lekérve 2026-11-16) és az első
# párosító futás napja (a f22/valaszok első commitja, 2026-10-01); a záró dátum az adatállapot (szamok())
OBJEKTUM = 'karoli-1908-strongs-1.0.zip'
VERZIO = '1.0'
VERZIO_MODERN = '1.0'
KOZZETETEL = '2026-11-15'
LETREHOZAS_KEZDET = '2026-10-01'
SZAM_SZO = {'en': ('zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine'),
            'hu': ('nulla', 'egy', 'kettő', 'három', 'négy', 'öt', 'hat', 'hét', 'nyolc', 'kilenc')}
CIM_HU = 'Károli 1908 – Strong szóillesztés'
CIM_EN = 'Károli 1908 – Strong word alignment'
# A Károli-csomagok (ez és a `karoli_modern_export.py`) a lexikon ma commitolt nevét tartják (a kapitány döntése, 2026-12-21,
# DT-F241kgd): a DOI-val lefoglalt adatkészletek metaadata külső közlés, az átnevezésük külön tétel (a szerkesztőé); a lap és
# a nyílt mag neve (`NM.LEXIKON_CIM_HU/EN`, F241-KI16.6 NEV-DOMAIN) ide nem hat.
LEXIKON_CIM_HU_KAROLI = 'Logosz-lexikon'
LEXIKON_CIM_EN_KAROLI = 'Logosz Lexikon'
# a motívum-adatmag címe a saját CITATION.cff-je szerint (F208; N-F175c)
CIM_MAG_HU = LEXIKON_CIM_HU_KAROLI + ' — nyílt adatmag: bibliai motívumok'
CIM_MAG_EN = LEXIKON_CIM_EN_KAROLI + ' — open data core: biblical motifs'
NOTE_UTAK = CS.note_utak('karoli_strong')
ENGEDETT = CS.engedett_regex(r'(?:parok|szavak)/\d{2}_[1-3]?[A-Z][A-Za-z]+\.tsv|versek\.tsv|meres\.tsv|kodkonyv\.tsv')

PAROK = 'adat/karoli_strong/parok_*.tsv'
SZAVAK = 'adat/karoli_strong/szavak_*.tsv'
NEM_TR = 'adat/karoli_strong/nem_tr_parositott.tsv'
KAROLI = 'konkordancia/Karoli_1908.tsv'
F172_MERES = 'f172/meres_eredmeny.tsv'
F172_KULSO = 'f172/kulso/kulso_eredmeny.tsv'
F172_KERET = 'f172/keret.tsv'
F172_OSSZEVETES = 'f172/kulso/osszevetes.tsv'
F172_KULSO_BIRALO = 'f172/kulso_biralo/egyezes.tsv'    # a három vak gépi bíráló összevetése (#765)     # a zárt kiadással való összevetés párjai, osztállyal
F172_OSSZEVONT = 'f172/reteg_osszevont.tsv'      # a két Mózes-réteg egy rétegben (karoli_strong/reteg_osszevonas.py)

# a belső `bizonyossag` mező (két modell egyezése) nem minősítés, nem kerül a nyilvános táblákba (2026-11-14); a
# minősítés a mért pontosság (meres.tsv)
PAR_FEJ = ['osis', 'token', 'alak_1908', 'eredeti_token', 'strong', 'kapcsolat', 'allapot', 'nem_tr']
SZO_FEJ = ['osis', 'oldal', 'token', 'alak_1908', 'allapot', 'partner_token', 'strong']
VERS_FEJ = ['osis', 'szoveg_1908']
MERES_FEJ = ['szakasz', 'cimke', 'n', 'x', 'p', 'also95', 'felso95', 'modszer']
FEJLEC_HU = ('# GENERÁLT: a %s – %s nyílt magjának exportja (CC BY 4.0), a projekt adataiból generálva — kézzel '
             'nem szerkesztendő; a „#” kezdetű sor megjegyzés.' % (LEXIKON_CIM_HU_KAROLI, CIM_HU))
FEJLEC_EN = ('# GENERATED: export of the %s – %s open core (CC BY 4.0), generated from the project data — do not '
             'edit by hand; a line starting with "#" is a comment.' % (LEXIKON_CIM_EN_KAROLI, CIM_EN))
STEP_ATTRIB = 'Data created by www.STEPBible.org based on work at Tyndale House Cambridge (CC BY 4.0)'
MORFEMA_RX = re.compile(r'^H90(0[1-9]|[1-4]\d)$')       # H9001–H9049: a TAHOT előtag-/rag-morfémái

SZO_ALLAPOT = {'parositva': 'parositva', 'betoldas': 'betoldas', 'forditatlan': 'forditatlan', 'fuggoben': 'fuggoben'}
BIZONYOSSAG = {'magas', 'alacsony', 'kezi'}       # a forrás ismert értékei (ellenőrzés; a kimenetben nem áll)

# a #172 mérőtáblájának címkéi -> a csomag kódjai (a kódkönyv írja le őket); ismeretlen címke -> megáll. A két
# Mózes-réteg (OSZ_mozes_magas, OSZ_mozes) a nyilvános közlésben egy réteg: Mózes öt könyve, ugyanabból a mérésből
# összevonva (F172_OSSZEVONT).
MOZES_RETEGEK = ('OSZ_mozes_magas', 'OSZ_mozes')
MOZES_OSSZEVONT = 'OSZ_mozes_osszevont'
RETEG = {MOZES_OSSZEVONT: 'OSZ_mozes', 'OSZ_tortenet': 'OSZ_tortenet', 'OSZ_koltoi': 'OSZ_koltoi',
         'OSZ_profeta': 'OSZ_profeta', 'USZ_evangelium': 'USZ_evangelium', 'USZ_level': 'USZ_level',
         'USZ_jelenesek': 'USZ_jelenesek'}
# a rétegek könyvcsoportként (a szövegek neve; a sorrend a RETEG-é)
RETEG_NEV_HU = {'OSZ_mozes': 'Mózes öt könyve', 'OSZ_tortenet': 'történeti könyvek', 'OSZ_koltoi': 'költői könyvek',
                'OSZ_profeta': 'próféták', 'USZ_evangelium': 'evangéliumok és Apostolok cselekedetei',
                'USZ_level': 'levelek', 'USZ_jelenesek': 'Jelenések'}
RETEG_NEV_EN = {'OSZ_mozes': 'the five books of Moses', 'OSZ_tortenet': 'historical books',
                'OSZ_koltoi': 'poetic books', 'OSZ_profeta': 'prophets', 'USZ_evangelium': 'Gospels and Acts',
                'USZ_level': 'Epistles', 'USZ_jelenesek': 'Revelation'}
HIBATIPUS = {'fölös pár': 'folos_par', 'azonos lexéma, más előfordulás': 'azonos_lexema_mas_elofordulas',
             'szomszédos token': 'szomszedos_token', 'rossz szó a versben': 'rossz_szo_a_versben'}
SULYOZOTT = {'OSZ (súlyozott)': 'OSZ', 'USZ (súlyozott)': 'USZ', 'OSSZES (súlyozott)': 'OSSZES'}
BONTAS = {'OSZ · tartalmi szó': 'OSZ_tartalmi_szo', 'OSSZES · tartalmi szó': 'OSSZES_tartalmi_szo',
          'OSZ · morféma (H9001–H9049)': 'OSZ_morfema', 'OSSZES · morféma (H9001–H9049)': 'OSSZES_morfema'}
KALIBRACIO = {'vak Opus-ellenőr = régi arany': 'ellenor_kezi_minta',
              'gépi pár (#22) = régi arany': 'gepi_kezi_minta',
              'vak Opus-ellenőr = régi arany (a hibás hármasok nélkül)': 'ellenor_kezi_minta_javitott',
              'gépi pár (#22) = régi arany (a hibás hármasok nélkül)': 'gepi_kezi_minta_javitott',
              'kimaradt arany-hármas (nincs vers / a kifejezés nincs a versben)': 'kezi_minta_nem_merheto'}
LEIRO = {'cél Károli-szó, amelyhez az ellenőr a gépinél több eredeti tokent jelölt': 'hianyzo_par'}
MODSZER_KOD = {'reteg': 'wilson95', 'sulyozott': 'retegzett_normal95', 'bontas': 'retegzett_leiro',
               'hibatipus': 'darab', 'leiro': 'darab', 'kalibracio': 'wilson95'}


# ----------------------------------------------------------------------------- olvasás

def tsv(rel):
    return NM.tsv(rel)


def fejsorok(rel):
    with open(os.path.join(GYOKER, rel), encoding='utf-8') as f:
        return [s.rstrip('\n') for s in f if s.startswith('#')]


def relglob(minta):
    return sorted(os.path.relpath(p, GYOKER).replace('\\', '/') for p in glob.glob(os.path.join(GYOKER, minta)))


def kapcsolat(strong):
    reszek = strong.split('+')
    return 'morfema' if all(MORFEMA_RX.match(r) for r in reszek) else 'szo'


_OSIS = {}


def osis(ig):
    if ig not in _OSIS:
        _OSIS[ig] = NM.osis(ig)
    return _OSIS[ig]


def beolvas():
    _, versek = tsv(KAROLI)
    parok, szavak = [], []
    for rel in relglob(PAROK):
        parok += tsv(rel)[1]
    for rel in relglob(SZAVAK):
        szavak += tsv(rel)[1]
    _, nt = tsv(NEM_TR)
    return versek, parok, szavak, nt


# ----------------------------------------------------------------------------- átalakítás

def atalakit(versek, parok, szavak, nt):
    """Könyvenként a pár- és a szósorok. A sorrend a Károli-versek sorrendje, azon belül a sorszám. Megáll, ha
    egy sor verse nincs a Károli-szövegben, vagy egy pár magyar szava eltér a szótábla alakjától (nem találgat)."""
    vsor = {}
    konyvsor = []
    for i, v in enumerate(versek):
        ig = v['Igehely']
        if ig in vsor:
            raise SystemExit('átalakítás: kétszer álló Károli-vers: %s' % ig)
        vsor[ig] = i
        kk = osis(ig).split('.')[0]
        if kk not in konyvsor:
            konyvsor.append(kk)
    nem_tr = {(s['vers'], s['er_sorszam']) for s in nt}
    hu_alak = {}
    szo_ki = {}
    for s in szavak:
        if s['vers'] not in vsor:
            raise SystemExit('átalakítás: a szótábla verse nincs a Károli-szövegben: %s' % s['vers'])
        if s['allapot'] not in SZO_ALLAPOT or s['bizonyossag'] not in BIZONYOSSAG:
            raise SystemExit('átalakítás: ismeretlen állapot vagy bizonyosság: %s %s %s' % (
                s['vers'], s['allapot'], s['bizonyossag']))
        if s['oldal'] == 'hu':
            hu_alak[(s['vers'], s['sorszam'])] = s['szo']
        elif s['oldal'] != 'er':
            raise SystemExit('átalakítás: ismeretlen oldal: %r' % s['oldal'])
        o = osis(s['vers'])
        kulcs = (vsor[s['vers']], 0 if s['oldal'] == 'hu' else 1, int(s['sorszam']))
        sor = [o, s['oldal'], s['sorszam'], s['szo'] if s['oldal'] == 'hu' else '', SZO_ALLAPOT[s['allapot']],
               s['partner_sorszam'], s['strong']]
        szo_ki.setdefault(o.split('.')[0], []).append((kulcs, sor))
    par_ki = {}
    for p in parok:
        if p['vers'] not in vsor:
            raise SystemExit('átalakítás: a pártábla verse nincs a Károli-szövegben: %s' % p['vers'])
        if hu_alak.get((p['vers'], p['hu_sorszam'])) != p['hu_szo']:
            raise SystemExit('átalakítás: a pár magyar szava eltér a szótábláétól: %s %s' % (p['vers'], p['hu_sorszam']))
        if p['bizonyossag'] not in BIZONYOSSAG:
            raise SystemExit('átalakítás: ismeretlen bizonyosság: %s %s' % (p['vers'], p['bizonyossag']))
        o = osis(p['vers'])
        kulcs = (vsor[p['vers']], int(p['hu_sorszam']), int(p['er_sorszam']), p['strong'])
        sor = [o, p['hu_sorszam'], p['hu_szo'], p['er_sorszam'], p['strong'], kapcsolat(p['strong']),
               'javaslat', 'igen' if (p['vers'], p['er_sorszam']) in nem_tr else '']
        par_ki.setdefault(o.split('.')[0], []).append((kulcs, sor))
    konyvek = []
    for kk in konyvsor:
        konyvek.append((kk, [s for _, s in sorted(par_ki.get(kk, []))], [s for _, s in sorted(szo_ki.get(kk, []))]))
    vsorok = [[osis(v['Igehely']), v['Károli-szöveg (teljes vers)']] for v in versek]
    return konyvek, vsorok


def meres_forras():
    """A #172 mérőtáblájának sorai, a két Mózes-réteg sorai helyén az összevont réteg soraival (az első Mózes-sor
    helyén, szakaszonként). Megáll, ha az összevont tábla nem a két réteg összes szakaszát pótolja."""
    _, ss = tsv(F172_MERES)
    _, oo = tsv(F172_OSSZEVONT)
    ki, kesz = [], set()
    for s in ss:
        reteg = s['cimke'].split('·')[0].strip() if s['szakasz'] in ('reteg', 'hibatipus') else None
        if reteg in MOZES_RETEGEK:
            if s['szakasz'] not in kesz:
                pot = [o for o in oo if o['szakasz'] == s['szakasz']]
                if not pot:
                    raise SystemExit('mérés: az összevont táblában nincs %s-sor' % s['szakasz'])
                ki += pot
                kesz.add(s['szakasz'])
            continue
        ki.append(s)
    if kesz != {o['szakasz'] for o in oo}:
        raise SystemExit('mérés: az összevont tábla szakaszai nem a Mózes-rétegekéi')
    return ki


def meres_sorok():
    """A #172 mérőtáblájának sorai a csomag kódjaival (a két Mózes-réteg összevonva), és a külső összevetés
    összesítése (csak arányok)."""
    ki = []
    for s in meres_forras():
        sz, c = s['szakasz'], s['cimke']
        if sz == 'reteg':
            kod = RETEG[c]
        elif sz == 'sulyozott':
            kod = SULYOZOTT[c]
        elif sz == 'bontas':
            kod = BONTAS[c]
        elif sz == 'hibatipus':
            reszek = [r.strip() for r in c.split('·')]
            alap = RETEG.get(reszek[0], reszek[0])
            if alap not in set(RETEG.values()) | {'OSSZES'}:
                raise SystemExit('mérés: ismeretlen hibatípus-réteg: %r' % c)
            if len(reszek) == 3:
                alap += {'tartalmi': '_tartalmi_szo', 'morféma': '_morfema'}[reszek[1]]
            kod = alap + ':' + HIBATIPUS[reszek[-1]]
        elif sz == 'kalibracio':
            kod = KALIBRACIO[c]
        elif sz == 'leiro':
            kod = LEIRO[c]
        else:
            raise SystemExit('mérés: ismeretlen szakasz: %r' % sz)
        modszer = MODSZER_KOD[sz] if s['p'] or sz in ('hibatipus', 'leiro') else 'darab'
        if sz == 'reteg' and c == MOZES_OSSZEVONT:
            modszer = MODSZER_KOD['sulyozott']       # két részminta pársúlyos becslése
        ki.append([sz, kod, s['n'], s['x'], s['p'], s['also95'], s['felso95'], modszer])
    for c in ('OSSZES', 'OSZ', 'USZ'):
        o = _f172(F172_KULSO, 'csoport', c)
        n = int(o['n_fo'])
        x = int(o['egyezik']) + int(o['konvencio'])
        if abs(x / n - float(o['forras_szerint'])) > 5e-5:
            raise SystemExit('mérés: a külső összevetés aránya nem jön ki a darabszámokból (%s)' % c)
        ki.append(['kulso', c + '_fo_szo', str(n), str(x), o['forras_szerint'], o['fs_also95'], o['fs_felso95'],
                   'wilson95'])
        x3 = n - int(o['elter_mi_hibank'])
        ki.append(['kulso', c + '_fo_szo_haromutas', str(n), str(x3), o['haromutas'], o['h3_also95'],
                   o['h3_felso95'], 'wilson95'])
    return ki


# ----------------------------------------------------------------------------- számok (generált)

def _f172(rel, oszlop, ertek):
    _, ss = tsv(rel)
    for s in ss:
        if s.get(oszlop) == ertek:
            return s
    raise SystemExit('szám: hiányzó sor %s=%s (%s)' % (oszlop, ertek, rel))


def _meres(msorok, szakasz, cimke):
    for s in msorok:
        if s[0] == szakasz and s[1] == cimke:
            return s
    raise SystemExit('szám: hiányzó mérési sor %s/%s' % (szakasz, cimke))


def _ts_datumok(rels):
    d = []
    for rel in rels:
        for s in fejsorok(rel):
            d += re.findall(r'\bts=(\d{4}-\d{2}-\d{2})', s)
    return d


def szamok(konyvek, vsorok, msorok):
    N = {}
    N['konyv'] = len(konyvek)
    N['vers'] = len(vsorok)
    psor = [s for _, ps, _ in konyvek for s in ps]
    ssor = [s for _, _, ss in konyvek for s in ss]
    N['par'] = len(psor)
    N['morfema'] = sum(1 for s in psor if s[5] == 'morfema')
    N['heber_par'] = sum(1 for s in psor if s[4].startswith('H'))
    N['gorog_par'] = sum(1 for s in psor if s[4].startswith('G'))
    N['nem_tr'] = sum(1 for s in psor if s[7] == 'igen')
    N['nem_tr_token'] = len({(s[0], s[3]) for s in psor if s[7] == 'igen'})
    hu = [s for s in ssor if s[1] == 'hu']
    er = [s for s in ssor if s[1] == 'er']
    N['hu_token'] = len(hu)
    N['er_token'] = len(er)
    for nev, lista in (('hu', hu), ('er', er)):
        for a in ('parositva', 'betoldas', 'forditatlan', 'fuggoben'):
            N['%s_%s' % (nev, a)] = sum(1 for s in lista if s[4] == a)
    N['fuggoben_vers'] = len({s[0] for s in hu if s[4] == 'fuggoben'})
    N['heber_morfema_arany'] = N['morfema'] / N['heber_par']
    # a #172 mérése
    for kod, kulcs in (('OSSZES', 'osszes'), ('OSZ', 'osz'), ('USZ', 'usz')):
        s = _meres(msorok, 'sulyozott', kod)
        N['p_' + kulcs], N['p_%s_a' % kulcs], N['p_%s_f' % kulcs] = s[4], s[5], s[6]
        N['n_' + kulcs] = int(s[2])
    for kod, kulcs in (('OSSZES_tartalmi_szo', 'tartalmi'), ('OSSZES_morfema', 'morf')):
        s = _meres(msorok, 'bontas', kod)
        N['p_' + kulcs], N['p_%s_a' % kulcs], N['p_%s_f' % kulcs] = s[4], s[5], s[6]
        N['n_' + kulcs] = int(s[2])
    for kod in RETEG.values():
        s = _meres(msorok, 'reteg', kod)
        N['r_' + kod], N['r_%s_a' % kod], N['r_%s_f' % kod] = s[4], s[5], s[6]
        N['rn_' + kod], N['rx_' + kod] = int(s[2]), int(s[3])
    N['reteg_db'] = len(RETEG)
    N['reteg_n'] = int(_meres(msorok, 'reteg', 'OSZ_profeta')[2])
    # a legkisebb és a legnagyobb rétegbecslés (a szövegek tartománya; könyvcsoport-névvel)
    rp = sorted((float(_meres(msorok, 'reteg', kod)[4]), kod) for kod in RETEG.values())
    (_, N['rmin_kod']), (_, N['rmax_kod']) = rp[0], rp[-1]
    N['r_min'], N['r_max'] = N['r_' + N['rmin_kod']], N['r_' + N['rmax_kod']]
    N['minta'] = N['n_osszes']
    N['elteres'] = N['minta'] - int(_meres(msorok, 'sulyozott', 'OSSZES')[3])
    for t in HIBATIPUS.values():
        N['h_' + t] = int(_meres(msorok, 'hibatipus', 'OSSZES:' + t)[3])
        N['ht_' + t] = int(_meres(msorok, 'hibatipus', 'OSSZES_tartalmi_szo:' + t)[3])
        N['hm_' + t] = int(_meres(msorok, 'hibatipus', 'OSSZES_morfema:' + t)[3])
    if sum(N['h_' + t] for t in HIBATIPUS.values()) != N['elteres']:
        raise SystemExit('szám: a hibatípusok összege nem az eltérések száma')
    N['hianyzo_par'] = int(_meres(msorok, 'leiro', 'hianyzo_par')[3])
    for kod, kulcs in (('ellenor_kezi_minta', 'kal_ell'), ('gepi_kezi_minta', 'kal_gep')):
        s = _meres(msorok, 'kalibracio', kod)
        N[kulcs], N[kulcs + '_a'], N[kulcs + '_f'], N[kulcs + '_n'] = s[4], s[5], s[6], int(s[2])
    for c, kulcs in (('OSSZES', 'k'), ('OSZ', 'ko'), ('USZ', 'ku')):
        s = _meres(msorok, 'kulso', c + '_fo_szo')
        N[kulcs + '_n'], N[kulcs + '_fs'], N[kulcs + '_fs_a'], N[kulcs + '_fs_f'] = int(s[2]), s[4], s[5], s[6]
        N[kulcs + '_elter'] = int(s[2]) - int(s[3])
        s = _meres(msorok, 'kulso', c + '_fo_szo_haromutas')
        N[kulcs + '_h3'], N[kulcs + '_h3_a'], N[kulcs + '_h3_f'] = s[4], s[5], s[6]
        N[kulcs + '_mi'] = int(s[2]) - int(s[3])
    N['kulso_fejezet'] = len([s for s in tsv(F172_KULSO)[1] if re.match(r'^\S+ \d+$', s.get('csoport', ''))])
    # a zárt kiadással való összevetés kizárásai (a fejezetek tartalmi párjai, osztályonként; n_fo = egyezik +
    # konvencio + elter, a többi osztály nem összevethető)
    osztaly = [s.get('osztaly', '') for s in tsv(F172_OSSZEVETES)[1]]
    N['k_osszes'] = len(osztaly)
    N['k_nincs'] = osztaly.count('forrasban_nincs')
    N['k_masod'] = osztaly.count('masodlagos')
    N['k_forma'] = osztaly.count('szovegforma')
    if N['k_osszes'] - N['k_nincs'] - N['k_masod'] - N['k_forma'] != N['k_n']:
        raise SystemExit('szám: a zárt összevetés osztályai nem adják ki a fő-szó párok számát')
    # az 1–2Mózes gyengébb párjai (a fejlesztés közben futó második modell eltérő párt adott; a közölt pár a Sonneté):
    # a forrástábla `forras` = S sorai; a #172 mintájának ezekre eső ítéletei (vak Opus-ellenőr); a becsült hibás párok
    # a hibaarány Wilson-95%-ának szélei × a párszám, százasra kerekítve (ismert hibák, a felhasználó döntése 2026-11-17)
    kulcs = {}
    for k in ('1Moz', '2Moz'):
        for r in tsv('adat/karoli_strong/parok_%s.tsv' % k)[1]:
            if r.get('forras') == 'S':
                kulcs[(r['vers'], r['hu_sorszam'], r['er_sorszam'])] = 1
    N['nehez_par'] = len(kulcs)
    N['nehez_vers'] = len({k[0] for k in kulcs})
    itel = [r for r in tsv('f172/itelet_par.tsv')[1] if (r['vers'], r['hu_sorszam'], r['er_sorszam']) in kulcs]
    N['nehez_minta'] = len(itel)
    N['nehez_helyes'] = sum(1 for r in itel if r['helyes'] == '1')
    n, x = N['nehez_minta'], N['nehez_minta'] - N['nehez_helyes']
    z = 1.959963984540054
    kozep = (x / n + z * z / (2 * n)) / (1 + z * z / n)
    fel = z * ((x / n * (1 - x / n) / n + z * z / (4 * n * n)) ** 0.5) / (1 + z * z / n)
    N['nehez_hibas_a'] = int(round(N['nehez_par'] * (kozep - fel), -2))
    N['nehez_hibas_f'] = int(round(N['nehez_par'] * (kozep + fel), -2))
    # a három vak gépi bíráló (Opus, Gemini, GPT) összevetése: f172/kulso_biralo/egyezes.tsv (#765)
    kb = {(r['szakasz'], r['cimke']): r for r in tsv(F172_KULSO_BIRALO)[1]}

    def _kb(szakasz, cimke):
        if (szakasz, cimke) not in kb:
            raise SystemExit('szám: hiányzó külső bírálói sor %s/%s' % (szakasz, cimke))
        return kb[(szakasz, cimke)]
    N['kb_gemini'] = _kb('pontossag', 'Gemini · OSSZES (súlyozott)')['p']
    N['kb_gpt'] = _kb('pontossag', 'GPT · OSSZES (súlyozott)')['p']
    N['kb_tobbseg'] = _kb('pontossag', 'többségi ítélet (2/3) · OSSZES')['p']
    N['kb_egyhangu'] = _kb('pontossag', 'mindhárom helyesnek ítélte (egyhangú gépi ítélet) · OSSZES')['p']
    N['kb_harom'] = _kb('egyezes_itelet', 'háromutas')['p']
    N['kb_legalabb1'] = int(_kb('hibas_osztaly', 'legalább egy bíráló mondta hibásnak')['x'])
    N['kb_mind3'] = int(_kb('hibas_osztaly', '3 bíráló mondta hibásnak')['x'])
    N['kb_opus'] = int(_kb('hibas_osztaly', 'Opus hibajelölései')['x'])
    N['kb_csak_kulso'] = N['kb_legalabb1'] - N['kb_opus']
    if N['kb_opus'] != N['elteres']:
        raise SystemExit('szám: az Opus hibajelölései (%d) nem a mért eltérések (%d)' % (N['kb_opus'], N['elteres']))
    # a keret: a mért párkészlet egyezik a csomagéval
    N['keret'] = int(_f172(F172_KERET, 'reteg', 'OSSZES')['parsor'])
    if N['keret'] != N['par']:
        raise SystemExit('szám: a #172 keretének párszáma (%d) nem a csomagé (%d): a mért állapot változott'
                         % (N['keret'], N['par']))
    # adatállapot: a forrástáblák fejlécének ts-dátuma és utolsó commitja közül a későbbi
    datumok = _ts_datumok(relglob(PAROK) + relglob(SZAVAK) + [NEM_TR])
    try:
        g = subprocess.run(['git', 'log', '-1', '--format=%cs', '--', 'adat/karoli_strong'],
                           cwd=GYOKER, capture_output=True, text=True, encoding='utf-8')
        if re.match(r'^\d{4}-\d{2}-\d{2}$', g.stdout.strip()):
            datumok.append(g.stdout.strip())
    except OSError:
        pass
    N['adatallapot'] = max(datumok)
    return N


# ----------------------------------------------------------------------------- formázás
# (a névelő-szabály a közös `nevelo.py`-ban áll, N-F175b; a nevek innen is elérhetők)


def ezres(n, nyelv='hu'):
    s = '{:,}'.format(int(n))
    return s.replace(',', ' ' if nyelv == 'hu' else ',')


def szazalek(p, nyelv='hu', jegy=2):
    s = ('%.' + str(jegy) + 'f') % (float(p) * 100)
    return s.replace('.', ',') if nyelv == 'hu' else s


def fmt(N, nyelv):
    """A szövegek behelyettesítő szótára: ezres tagolás, százalék."""
    F = {}
    for k, v in N.items():
        if isinstance(v, int):
            F[k] = ezres(v, nyelv)
            if 0 <= v <= 9:                      # JOHD: a nulla–kilenc betűvel (a kézirat `_szo` kulcsai)
                F[k + '_szo'] = SZAM_SZO[nyelv][v]
        elif isinstance(v, str) and re.match(r'^0\.\d+$|^1\.0+$', v):
            F[k] = szazalek(v, nyelv)
    F['heber_morfema_arany'] = szazalek(N['heber_morfema_arany'], nyelv, 1)
    F['morfema_arany'] = szazalek(N['morfema'] / N['par'], nyelv, 1)
    F['doi'] = DOI
    F['doi_modern'] = DOI_MODERN
    F['doi_mert'] = DOI_MERT
    F['doi_mag'] = DOI_MAG
    F['egyutt'] = EG.szakasz('strong', nyelv)
    F['lex_hu'] = LEXIKON_CIM_HU_KAROLI
    F['lex_en'] = LEXIKON_CIM_EN_KAROLI
    F['szerzo'] = NM.SZERZO
    F['orcid'] = NM.ORCID
    F['adatallapot'] = N['adatallapot']
    F['cim'] = CIM_HU
    F['cim_en'] = CIM_EN
    F['step'] = STEP_ATTRIB
    F['cim_modern_hu'] = 'Modernizált Károli – Strong'
    F['cim_modern_en'] = 'Modernised Károli – Strong'
    F['cim_mag_hu'] = CIM_MAG_HU
    F['cim_mag_en'] = CIM_MAG_EN
    F['objektum'] = OBJEKTUM
    F['verzio'] = VERZIO
    F['verzio_modern'] = VERZIO_MODERN
    F['kozzetetel'] = KOZZETETEL
    F['kezdet'] = LETREHOZAS_KEZDET
    nev = RETEG_NEV_HU if nyelv == 'hu' else RETEG_NEV_EN
    F['r_min_nev'], F['r_max_nev'] = nev[N['rmin_kod']], nev[N['rmax_kod']]
    return F


# ----------------------------------------------------------------------------- összeállítás

def tsv_szoveg(fej, sorok):
    ki = [FEJLEC_HU, FEJLEC_EN, '\t'.join(fej)]
    ki += ['\t'.join(s) for s in sorok]
    return '\n'.join(ki) + '\n'


def kodkonyv_md(nyelv):
    return CS.kodkonyv_md(nyelv, CIM_HU if nyelv == 'hu' else CIM_EN, SZ.KODKONYV_FAJLOK, SZ.KODKONYV_SOROK)


def export(kimenet=KIMENET):
    versek, parok, szavak, nt = beolvas()
    konyvek, vsorok = atalakit(versek, parok, szavak, nt)
    msorok = meres_sorok()
    N = szamok(konyvek, vsorok, msorok)
    hu, en = fmt(N, 'hu'), fmt(N, 'en')
    fajlok = {}
    for i, (kk, ps, ss) in enumerate(konyvek, 1):
        fajlok['data/parok/%02d_%s.tsv' % (i, kk)] = tsv_szoveg(PAR_FEJ, ps)
        fajlok['data/szavak/%02d_%s.tsv' % (i, kk)] = tsv_szoveg(SZO_FEJ, ss)
    fajlok['data/versek.tsv'] = tsv_szoveg(VERS_FEJ, vsorok)
    fajlok['data/meres.tsv'] = tsv_szoveg(MERES_FEJ, msorok)
    fajlok['data/kodkonyv.tsv'] = tsv_szoveg(['fajl', 'oszlop', 'ertek', 'leiras_hu', 'leiras_en'],
                                             [list(s) for s in SZ.KODKONYV_SOROK])
    fajlok[CS.KODKONYV_HU] = kodkonyv_md('hu')
    fajlok[CS.KODKONYV_EN] = kodkonyv_md('en')
    for nev, sablon, d in SZ.SZOVEGEK:
        fajlok[nev] = nevelo_javit(sablon.format(**hu)) if d == 'hu' else sablon.format(**en)
    fajlok['.gitattributes'] = SZ.GITATTRIBUTES
    # a kézi forrás (paper/) a lemezről jön, és a kiadás része
    abs_ki = kimenet if os.path.isabs(kimenet) else os.path.join(GYOKER, kimenet)
    fajlok.update(CS.kezi_forras(abs_ki))
    # ellenőrző összeg: minden kiadott fájl, a közlemény-tervezet nélkül
    sor = ['%s  %s' % (hashlib.sha256(fajlok[rel].encode('utf-8')).hexdigest(), rel) for rel in sorted(fajlok)]
    fajlok['ELLENORZO_OSSZEG.sha256'] = '\n'.join(sor) + '\n'
    hash_ = hashlib.sha256(fajlok['ELLENORZO_OSSZEG.sha256'].encode('utf-8')).hexdigest()
    datum = N['adatallapot']
    fajlok['KIADAS.txt'] = ('kiadas_azonosito: %s-%s\nadatallapot_datuma: %s\ntartalmi_hash_sha256: %s\n'
                            'kozzeteteli_hely: %s\n' % (datum, hash_[:16], datum, hash_, KANONIKUS_HELY))
    fajlok['RELEASE.txt'] = ('release_id: %s-%s\ndata_state_date: %s\ncontent_hash_sha256: %s\n'
                             'publication_place: %s\n' % (datum, hash_[:16], datum, hash_, KANONIKUS_HELY))
    return fajlok, N


def kezirat(N):
    """A második data paper kézirata (hu/en): a repó gyökeréhez viszonyított út -> (törzs, teljes szöveg). A törzs
    a nyilvános szöveg (a kapu ezt ellenőrzi), a teljes szöveg a GENERÁLT-jelöléssel kezdődik."""
    hu, en = fmt(N, 'hu'), fmt(N, 'en')
    # a szószám az angol beküldési szövegből (a jegyzetbe kerül; a jel előtti részt nem befolyásolja)
    sablon_en = [s for _, s, d in SZ.KEZIRAT if d == 'en'][0]
    ures = dict(en, szo_fo='', szo_nyil='', szo_hiv='', szo_kiv='', szo_mind='')
    sz = szoszam(sablon_en.format(**ures))
    for F, nyelv in ((hu, 'hu'), (en, 'en')):
        for k in ('fo', 'nyil', 'hiv', 'kiv', 'mind'):
            F['szo_' + k] = ezres(sz[k], nyelv)
    ki = {}
    for rel, sablon, d in SZ.KEZIRAT:
        torzs = nevelo_javit(sablon.format(**hu)) if d == 'hu' else sablon.format(**en)
        ki[rel] = (torzs, SZ.KEZIRAT_FEJ + torzs)
    return ki


VEGE_JEL = '<!-- END OF SUBMISSION TEXT'
NYILATKOZAT = ('Data Accessibility Statement', 'Acknowledgements', 'Funding Statement', 'Competing Interests',
               'AI Declaration')


def szoszam(szoveg):
    """A JOHD-terjedelem szószáma az angol kéziratból (a VEGE_JEL előtti rész): 'fo' az 1–4. szakasz a címsorok és a
    táblázat nélkül (a sablon számítása: cím, szerzői sor, kivonat, táblázat, hivatkozások nélkül); 'nyil' ehhez a
    számozatlan nyilatkozatok; 'hiv' ehhez a hivatkozások is (a beküldési oldal szerint a korlát a hivatkozásokat is
    tartalmazza); 'kiv' ehhez a kivonat is; 'mind' a „## Abstract” címtől a VEGE_JEL-ig minden szó, a címsorokkal,
    a kulcsszavakkal, a szerzői szerepekkel és a táblázat celláival együtt (a JOHD: „All word limits include
    referencing and citation”; a legszigorúbb olvasat)."""
    torzs = szoveg.split(VEGE_JEL)[0]
    mind = 0
    for sor in torzs[torzs.index('## Abstract'):].split('\n'):
        if re.match(r'^\|[-| ]+\|$', sor):
            continue
        mind += len([t for t in sor.replace('|', ' ').split() if re.search(r'\w', t)])
    db = {'fo': 0, 'nyilatkozat': 0, 'hivatkozas': 0, 'kivonat': 0}
    resz = None
    for sor in torzs.split('\n'):
        if sor.startswith('## '):
            cim = sor[3:].strip()
            resz = ('fo' if re.match(r'^[1-4]\. ', cim) else 'nyilatkozat' if cim in NYILATKOZAT
                    else 'hivatkozas' if cim == 'References' else 'kivonat' if cim == 'Abstract' else None)
            continue
        if resz is None or sor.startswith('#') or sor.startswith('|'):
            continue
        if resz == 'kivonat' and sor.startswith('**'):      # a kulcsszavak és a szerzői szerepek nem a kivonat
            resz = None
            continue
        db[resz] += len([t for t in sor.split() if re.search(r'\w', t)])
    return {'fo': db['fo'], 'nyil': db['fo'] + db['nyilatkozat'],
            'hiv': db['fo'] + db['nyilatkozat'] + db['hivatkozas'],
            'kiv': db['fo'] + db['nyilatkozat'] + db['hivatkozas'] + db['kivonat'], 'mind': mind}


def note(N):
    """A csomag rövid közleménye (hu/en), a csomagon kívül: a repó gyökeréhez viszonyított út -> (törzs, teljes szöveg).
    A törzs a nyilvános szöveg (a kapu ezt ellenőrzi), a teljes szöveg a GENERÁLT-jelöléssel kezdődik."""
    hu, en = fmt(N, 'hu'), fmt(N, 'en')
    ki = {}
    for (nev, sablon, d), rel in zip(SZ.KOZLEMENY, NOTE_UTAK):
        torzs = nevelo_javit(sablon.format(**hu)) if d == 'hu' else sablon.format(**en)
        ki[rel] = (torzs, SZ.NOTE_FEJ + torzs)
    return ki


def kezirat_kiir(N):
    for rel, (_, szoveg) in list(kezirat(N).items()) + list(note(N).items()):
        ut = os.path.join(GYOKER, rel)
        os.makedirs(os.path.dirname(ut), exist_ok=True)
        with open(ut, 'w', encoding='utf-8', newline='\n') as f:
            f.write(szoveg)


def kiir(fajlok, kimenet):
    abs_ki = os.path.join(GYOKER, kimenet) if not os.path.isabs(kimenet) else kimenet
    return CS.kiir(fajlok, abs_ki)           # a kézi forrású paper/-hez nem nyúl


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[1])
    ap.add_argument('--kimenet', default=KIMENET)
    a = ap.parse_args()
    fajlok, N = export(a.kimenet)
    ut = kiir(fajlok, a.kimenet)
    if a.kimenet == KIMENET:
        kezirat_kiir(N)          # a kézirat csak a kanonikus futáskor (a --kimenet próba a repón kívül marad)
    print('Károli 1908 – Strong szóillesztés exportálva: %s (%d fájl)' % (ut, len(fajlok)))
    for k in ('konyv', 'vers', 'par', 'hu_token', 'er_token', 'hu_parositva', 'hu_betoldas', 'hu_fuggoben',
              'er_parositva', 'er_forditatlan', 'er_fuggoben', 'morfema', 'nem_tr', 'keret'):
        print('  %-16s %9d' % (k, N[k]))
    return 0


if __name__ == '__main__':
    sys.exit(main())
