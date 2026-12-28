#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
szabalyok.py -- CI.0: az E2-E20 es E25 ellenorzesek (F02_CI_ELLENORZES_BRIEF.md
"Ellenorzolista" tablazata; az E20 es az E8/E9/E12/E13 tanulmanyfajlra
szolo bovitese: F37_TANULMANY_ELLENORZES_BRIEF.md T3, naplok/T0_felmeres.md 3.
pont -- a tervezett E21-E24 atfedes miatt nem uj szabaly, hanem az E13, E8,
E9, E12 hatokorenek bovitese, DT-F37-8). Egy szabaly = egy fuggveny, mind
`(fajllista) -> [Talalat, ...]` alaku (E16 kivetel: PR-metaadatot is kap;
E5 kivetel: git diff-et is kap -- l. az egyes fuggvenyek docstringjet).

A HIBA/FIGYELMEZTETES szint a fuggvenyben van rogzitve a brief tablazata
szerint (D4: a heurisztikus E12-E15 FIGYELMEZTETES-sel indul) -- a futtat.py
ezt olvassa ki, nem duplikalja.

Egyik fuggveny sem ir fajlt; a `kozos.py` fajl- es tsv-olvaso segedei
felett dolgoznak.
"""

import os
import json
import glob
import datetime
import re
import subprocess
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kozos import (
    ROOT, ADAT, Talalat, md_olvasas, dict_sorok, dict_sorok_sorszammal,
    szakaszokra_bont, repo_ut, tanulmany_fajl_e, TANULMANY_SABLON,
)

# D8: ezeknek a szabalyoknak a talalata motivum-/fajl-szintu (nem egy
# konkret uj/modositott sorhoz kotheto), ezert a diff-alapu HIBA/JELENTES
# leminositest a futtat.py nem alkalmazza rajuk -- mindig a sajat
# (SZINT-ben rogzitett) szintjukon jelentkeznek. E6/E7 a brief expliciten
# ezt mondja ki; E4/E5/E16 szerkezetileg ugyanide tartozik (E5 maga is
# diff-alapu, E16 fajl-letezes, E4 motivum-szintu audit-allapot).
# E20 (F37): a hianyzo kotelezo szakasz a tanulmany egeszere vonatkozik, nem
# egy sorra -- a modositott tanulmanyfajlon mindig piros (F37 T3 "Futasi mod").
FAJLSZINTU_SZABALYOK = {'E4', 'E5', 'E6', 'E7', 'E16', 'E19', 'E20', 'E25', 'E26', 'E27',
                        'E28', 'E29', 'E31'}

# Adattablan futo szabalyok: --teljes modban a futtat.py a ['__TELJES__']
# jelzot adja nekik (az md-fajlok listaja helyett), kulonben nem futnanak.
HATOKOR_SZABALYOK = {'E3', 'E19', 'E25', 'E28', 'E29', 'E31'}

SZINT = {
    'E2': 'HIBA', 'E3': 'HIBA', 'E4': 'HIBA', 'E5': 'HIBA', 'E6': 'HIBA',
    'E7': 'HIBA', 'E8': 'HIBA', 'E9': 'HIBA', 'E10': 'HIBA', 'E11': 'HIBA',
    'E12': 'FIGYELMEZTETES', 'E13': 'FIGYELMEZTETES', 'E14': 'FIGYELMEZTETES',
    'E15': 'FIGYELMEZTETES', 'E16': 'HIBA', 'E19': 'HIBA', 'E20': 'HIBA',
    'E25': 'FIGYELMEZTETES', 'E26': 'HIBA', 'E27': 'HIBA', 'E28': 'HIBA', 'E29': 'HIBA',
    'E31': 'HIBA',
}
# F37 (E21 -> E13): tanulmanyfajlon az E13 HIBA (a fuggveny talalatonkent
# allitja be; a futtat.py a talalat sajat szintjet veszi alapul).
E13_TANULMANY_SZINT = 'HIBA'


# --------------------------------------------------------------------------
# E2 -- "ellenorizve" jeloles csak proveniencia-sorral egy szakaszban
# --------------------------------------------------------------------------

# D10: a sima "ellenőrizve" szó nem szamit -- csak a harom eros jeloles.
JELOLES_MINTA = re.compile(
    r'STEPBible-ellenőrizve|🔍|🔬\s*valódi kutatás'
)
PROVENIENCIA_MINTA = re.compile(
    r'scope\s*=.*\|.*forras\s*=.*\|.*ts\s*='
)
# D10: checklist-sor ([x]/[ ]) sose szamit jelolesnek.
CHECKLIST_SOR_MINTA = re.compile(r'^\s*[-*]\s*\[[ xX]\]')


def e2_ellenorizve_proveniencia(fajlok):
    talalatok = []
    for relut in fajlok:
        if not relut.endswith('.md'):
            continue
        # az archivum/ alatti fájl a régi fájl ARCHÍV fejlécű példánya: nem szerkesztjük (mint az E9-ben)
        if relut.replace('\\', '/').startswith('archivum/'):
            continue
        try:
            sorok = md_olvasas(repo_ut(relut))
        except (IOError, OSError):
            continue
        szakaszok = szakaszokra_bont(sorok)
        for _cim_idx, _cim, eleje, vege in szakaszok:
            szakasz_szoveg = '\n'.join(sorok[eleje:vege])
            van_proveniencia = bool(PROVENIENCIA_MINTA.search(szakasz_szoveg))
            naplo_blokkban = False
            for i in range(eleje, vege):
                sor = sorok[i]
                # D10: a 【NAPLO: ...】 blokk tartalma nem szamit.
                if '【NAPLO' in sor or '【NAPLÓ' in sor:
                    naplo_blokkban = True
                if naplo_blokkban:
                    if '】' in sor:
                        naplo_blokkban = False
                    continue
                if CHECKLIST_SOR_MINTA.match(sor):
                    continue
                if not JELOLES_MINTA.search(sor):
                    continue
                sor_maga_proveniens = PROVENIENCIA_MINTA.search(sor)
                if sor_maga_proveniens or van_proveniencia:
                    continue
                talalatok.append(Talalat(
                    'E2', SZINT['E2'], relut, i + 1, sor.strip()[:200]
                ))
    return talalatok


# --------------------------------------------------------------------------
# E3 -- proveniencia-mezo nem ures; lekerdezes nelkul 'manual', nem 'ellenorizve'
# --------------------------------------------------------------------------

def e3_proveniencia_mezo_ures_vagy_ellenorizve(fajlok):
    talalatok = []
    elofordulasok_ut = os.path.join(ADAT, 'elofordulasok.tsv')
    if 'adat/elofordulasok.tsv' not in fajlok and elofordulasok_ut not in [
        repo_ut(f) for f in fajlok
    ]:
        # E3 csak akkor fut az elofordulasok.tsv-n, ha az a valtozott
        # fajlok kozott van (a --teljes mod mindig fut).
        pass
    if not os.path.exists(elofordulasok_ut):
        return talalatok
    if 'adat/elofordulasok.tsv' not in fajlok and fajlok != ['__TELJES__']:
        return talalatok
    # D8: valodi fajl-sorszam kell (nem az adatsor-index), hogy a
    # diff-alapu HIBA/JELENTES leminosites a tenyleges tsv-sorral
    # osszevethető legyen.
    for sorszam, d in dict_sorok_sorszammal(elofordulasok_ut):
        prov = d.get('proveniencia', '')
        if not prov.strip():
            talalatok.append(Talalat(
                'E3', SZINT['E3'], 'adat/elofordulasok.tsv', sorszam,
                '%s | %s -- proveniencia ures' % (d.get('id', ''), d.get('igehely', ''))
            ))
        elif 'ellenőrizve' in prov or 'ellenorizve' in prov:
            talalatok.append(Talalat(
                'E3', SZINT['E3'], 'adat/elofordulasok.tsv', sorszam,
                '%s | %s -- proveniencia="%s"' % (d.get('id', ''), d.get('igehely', ''), prov[:80])
            ))
    return talalatok


# --------------------------------------------------------------------------
# E4 -- friss teljes kereses (auditok.tsv) -> naplo fajl + minden jelolt dontese
# --------------------------------------------------------------------------

TELJES_SCAN_LEPESEK = {'B3'}  # "3. teljes OSZ/UJSZ scan" -- CLAUDE.md het lepes


def e4_teljes_scan_naplo_es_dontes(fajlok):
    """`fajlok`: `['__TELJES__']` -- minden motivum-ID (teljes-repo/JELENTES
    mod); egyebkent a valtozott fajlok listaja -- D8 szerint E4 motivum-
    szintu (FAJLSZINTU_SZABALYOK), de a diff-hatokor (D3) miatt PR-modban
    csak azokra a motivum-ID-kra fut, amelyeknek az auditok.tsv/jeloltek.tsv
    sora vagy a naplofajluk maga a valtozott fajlok kozott van -- kulonben
    minden regi, PR-en kivuli hianyt HIBA-nak jelentene minden PR-en."""
    talalatok = []
    auditok_ut = os.path.join(ADAT, 'auditok.tsv')
    jeloltek_ut = os.path.join(ADAT, 'jeloltek.tsv')
    if not (os.path.exists(auditok_ut) and os.path.exists(jeloltek_ut)):
        return talalatok
    teljes_mod = fajlok == ['__TELJES__']
    valtozott_halmaz = set(fajlok)
    erintett_auditok_jeloltek = teljes_mod or (
        'adat/auditok.tsv' in valtozott_halmaz or 'adat/jeloltek.tsv' in valtozott_halmaz
    )
    auditok = dict_sorok(auditok_ut)
    jeloltek = dict_sorok(jeloltek_ut)

    id_lepesek = {}
    for d in auditok:
        id_lepesek.setdefault(d.get('id', ''), set()).add(d.get('lepes', ''))

    id_jeloltek = {}
    for d in jeloltek:
        # DT-F127b: a teljes scan jelöltjei előfordulás-jelöltek; a motívumközi
        # jelölt döntését az ellenoriz.py 2/b. szabálya őrzi.
        if d.get('jelolt_tipus', 'elofordulas') != 'elofordulas':
            continue
        id_jeloltek.setdefault(d.get('id', ''), []).append(d)

    naplo_szovegek = {}
    for gyoker, konyvtarak, fnevek in os.walk(ROOT):
        # az archivált motívum régi naplója (archivum/<ID>/, F123 új cikk) a teljes scan naplója marad
        relgy = os.path.relpath(gyoker, ROOT).replace(os.sep, '/')
        if os.path.basename(gyoker) != 'naplok' and not relgy.startswith('archivum/'):
            continue
        for fnev in fnevek:
            if fnev.endswith('kereszthivatkozas_naplo.md'):
                ut = os.path.join(gyoker, fnev)
                relut = os.path.relpath(ut, ROOT).replace(os.sep, '/')
                try:
                    naplo_szovegek[relut] = '\n'.join(md_olvasas(ut))
                except (IOError, OSError):
                    pass

    for motivum_id, lepesek in sorted(id_lepesek.items()):
        if not (lepesek & TELJES_SCAN_LEPESEK):
            continue
        talalt_naplo = None
        for relut, szoveg in naplo_szovegek.items():
            if motivum_id in szoveg:
                talalt_naplo = relut
                break
        naplo_erintett = teljes_mod or (talalt_naplo is not None and talalt_naplo in valtozott_halmaz)
        if not (erintett_auditok_jeloltek or naplo_erintett):
            continue
        if talalt_naplo is None:
            talalatok.append(Talalat(
                'E4', SZINT['E4'], 'adat/auditok.tsv', 0,
                '%s: teljes scan (B3) fut, de nincs *_kereszthivatkozas_naplo.md, '
                'amely megemliti az ID-t' % motivum_id
            ))
            continue
        for jd in id_jeloltek.get(motivum_id, []):
            if not jd.get('dontes', '').strip():
                talalatok.append(Talalat(
                    'E4', SZINT['E4'], talalt_naplo, 0,
                    '%s: jelolt igehely "%s" dontes nelkul a jeloltek.tsv-ben' %
                    (motivum_id, jd.get('igehely', ''))
                ))
    return talalatok


# --------------------------------------------------------------------------
# E5 -- tartalomveszres-or (git diff alapu)
# --------------------------------------------------------------------------

CIMSOR_MINTA = re.compile(r'^#{2,3}\s')

# Sor elejen (opcionalis whitespace utan) allo jeloles -- nem eleg, ha a
# szoveg barhol csak *emliti* a jelolest (l. naplok/ELLENOR_CI_E5.md,
# "Sulyos" talalat: sajat commit-uzenet leiro mondata veletlenul kikapcsolta
# az E5-ot, mert a regi ellenorzes sima reszszoveg-keresest hasznalt).
SZANDEKOS_JELOLES_MINTA = re.compile(
    r'^\s*(TÖRLÉS-SZÁNDÉKOS|TORLES-SZANDEKOS):', re.MULTILINE
)


# DT-F<nn><betu> / N-F<nn><betu> helyorzo (a betu elhagyhato)
HELYORZO_MINTA = re.compile(r'\b(DT|N)-F\d+[a-z]*\b')


def _cimsor_szoveg_kulcs(cimsor):
    """A cimsor osszehasonlitasi kulcsa: a szint (##/###) es a szoveg, a
    szamok (pl. `16.0`, `#16`) nelkul. Igy a pontcimek atszamozasa, es a
    dontes-/nyitott-tetel helyorzojenek veglegesre cserelese nem szamit
    torlesnek, csak a szoveg valtozasa."""
    m = re.match(r'^(#{2,3})\s+(.*)$', cimsor.strip())
    if not m:
        return None
    # a helyorzo (DT-F131q, N-F131a) a veglegesre (DT406, N62) cserelodik a
    # szamkiosztas Actionnel: ez nem szovegvaltozas, ezert mindketto ugyanazt a
    # kulcsot adja (a veglegesbol a szam-eltavolitas utan 'DT'/'N' marad)
    szoveg = HELYORZO_MINTA.sub(lambda h: h.group(1), m.group(2))
    szoveg = re.sub(r'#?\d+(?:\.\d+)*', '', szoveg)
    return (m.group(1), ' '.join(szoveg.split()))


def _tenylegesen_torolt_cimsorok(torolt, hozzaadott):
    """A torolt cimsorok, amelyeknek nincs (szam nelkuli) megfeleloje a
    ugyanabban a fajlban hozzaadott cimsorok kozott; a megfeleltetes
    darabszamra pontos (egy hozzaadott cimsor egy torlest fedez)."""
    szabad = {}
    for c in hozzaadott:
        k = _cimsor_szoveg_kulcs(c)
        szabad[k] = szabad.get(k, 0) + 1
    maradt = []
    for c in torolt:
        k = _cimsor_szoveg_kulcs(c)
        if szabad.get(k, 0) > 0:
            szabad[k] -= 1
        else:
            maradt.append(c)
    return maradt


def _study_fajlok_halmaza_ref(ref):
    """A study-fajlok halmaza egy adott git ref allapotabol (`git show
    ref:adat/motivumok.tsv`), NEM a munkakonyvtarbol -- ha a
    study_fajlok_halmaza()-t hasznalnank, az mindig a jelenleg kicheckoutolt
    (tipikusan a head_ref) allapotot olvasna, es egy olyan PR, amely egy
    study-fajlt es a hozza tartozo forras_study-bejegyzest egyszerre torli,
    nem szamitana study-fajlnak -- pedig eppen ez a tartalomvesztes, amit az
    E5 hivatott elkapni. `ref` hianyaban vagy hiba eseten ures halmaz."""
    if not ref:
        return set()
    try:
        nyers = subprocess.check_output(
            ['git', 'show', '%s:adat/motivumok.tsv' % ref],
            cwd=ROOT, stderr=subprocess.DEVNULL
        ).decode('utf-8', errors='replace')
    except (subprocess.CalledProcessError, OSError):
        return set()
    sorok = [s.rstrip('\r') for s in nyers.split('\n') if s.strip() and not s.startswith('#')]
    if not sorok:
        return set()
    fejlec = sorok[0].split('\t')
    try:
        idx = fejlec.index('forras_study')
    except ValueError:
        return set()
    halmaz = set()
    for sor in sorok[1:]:
        mezok = sor.split('\t')
        if idx >= len(mezok):
            continue
        for f in mezok[idx].split(';'):
            f = f.strip()
            if f:
                halmaz.add(f)
    return halmaz


def _study_vagy_sablon_fajl(fajl, study_halmaz):
    """F02_CI_ELLENORZES_BRIEF.md E5: a >30-sor-torles ag csak study- es
    sablonfajlokra vonatkozik. A study-fajlok kanonikus halmaza az
    `adat/motivumok.tsv` `forras_study` oszlopa; a sablonfajlok a
    `sablonok/` konyvtar alatt vannak."""
    if fajl is None:
        return False
    if fajl in study_halmaz:
        return True
    return fajl.startswith('sablonok/')


def _szamkiosztas_beolvasztott_torles(fajl, head_ref):
    """True, ha `fajl` a `dontesek/uj/` vagy `nyitott/uj/` alatti kis fájl, amely a head-ben
    már nincs meg: a számkiosztás a tartalmát a fő fájlba olvasztotta, és szándékosan törölte
    (nem adatvesztés). A fájl a head-ben meglévő módosítása továbbra is a szokásos szabály alá esik."""
    if not fajl or not any(fajl.startswith(k + '/') for k in E27_GYUJTO_KONYVTARAK):
        return False
    try:
        subprocess.check_output(['git', 'cat-file', '-e', '%s:%s' % (head_ref, fajl)],
                                cwd=ROOT, stderr=subprocess.DEVNULL)
        return False
    except subprocess.CalledProcessError:
        return True
    except OSError:
        return False


def e5_tartalomvesztes_or(base_ref, head_ref, commit_uzenet=''):
    """Git diff `base_ref..head_ref` -- ha torol ##/### cimsort (barmely
    fajlban), vagy egy study-/sablonfajlbol 30-nal tobb sort, a
    commit-uzenetben kell 'TORLES-SZANDEKOS:' jelolesnek lennie. Mas
    fajlokbol (pl. `eszkozok/*.py`) torolt >30 sor nem szamit -- a brief
    E5-sora expliciten study-/sablonfajlra korlatozza ezt az agat.
    `base_ref`/`head_ref` hianyaban (pl. --teljes mod) [] -- ez a szabaly
    csak diff-mod ban ertelmezheto."""
    talalatok = []
    if not base_ref or not head_ref:
        return talalatok
    study_halmaz = _study_fajlok_halmaza_ref(base_ref) | _study_fajlok_halmaza_ref(head_ref)
    try:
        kimenet = subprocess.check_output(
            ['git', 'diff', '--unified=0', '%s..%s' % (base_ref, head_ref)],
            cwd=ROOT, stderr=subprocess.DEVNULL
        ).decode('utf-8', errors='replace')
    except (subprocess.CalledProcessError, OSError):
        return talalatok

    van_szandekos = bool(SZANDEKOS_JELOLES_MINTA.search(commit_uzenet))
    aktualis_fajl = None
    torolt_szam = 0
    torolt_cimsor = []
    hozzaadott_cimsor = []

    def lezar():
        if aktualis_fajl is None:
            return
        if van_szandekos:
            return
        if _szamkiosztas_beolvasztott_torles(aktualis_fajl, head_ref):
            return
        torolt = _tenylegesen_torolt_cimsorok(torolt_cimsor, hozzaadott_cimsor)
        if torolt:
            for c in torolt:
                talalatok.append(Talalat(
                    'E5', SZINT['E5'], aktualis_fajl, 0,
                    'torolt cimsor "TÖRLÉS-SZÁNDÉKOS:" jeloles nelkul: %s' % c
                ))
        elif torolt_szam > 30 and _study_vagy_sablon_fajl(aktualis_fajl, study_halmaz):
            talalatok.append(Talalat(
                'E5', SZINT['E5'], aktualis_fajl, 0,
                '%d torolt sor "TÖRLÉS-SZÁNDÉKOS:" jeloles nelkul' % torolt_szam
            ))

    for sor in kimenet.splitlines():
        if sor.startswith('+++ ') or sor.startswith('--- '):
            continue
        if sor.startswith('diff --git'):
            lezar()
            m = re.search(r' b/(\S+)$', sor)
            aktualis_fajl = m.group(1) if m else None
            if aktualis_fajl and aktualis_fajl.startswith('beerkezo/'):
                aktualis_fajl = None  # F20 B6: a beerkezo/ kimarad
            torolt_szam = 0
            torolt_cimsor = []
            hozzaadott_cimsor = []
            continue
        if sor.startswith('+') and not sor.startswith('++'):
            if CIMSOR_MINTA.match(sor[1:]):
                hozzaadott_cimsor.append(sor[1:].strip())
            continue
        if sor.startswith('-') and not sor.startswith('--'):
            torolt_szam += 1
            if CIMSOR_MINTA.match(sor[1:]):
                torolt_cimsor.append(sor[1:].strip())
    lezar()
    return talalatok


# --------------------------------------------------------------------------
# E6 -- tematikus study: "0. Forras-osszegyujtes" szakasz + elo sablon oszlopszam
# --------------------------------------------------------------------------

def _tablazat_oszlopszamok(sorok):
    """A '|---|---|...' elvalaszto sorok oszlopszamai (lista)."""
    ki = []
    for sor in sorok:
        s = sor.strip()
        if re.match(r'^\|(\s*:?-+:?\s*\|)+$', s):
            oszlopok = [o for o in s.strip('|').split('|')]
            ki.append(len(oszlopok))
    return ki


def _elo_sablon_talalati_tabla_oszlopszam():
    ut = repo_ut('sablonok', '4_PaRDeS_tematikus_sablon.md')
    if not os.path.exists(ut):
        return None
    sorok = md_olvasas(ut)
    szakaszok = szakaszokra_bont(sorok)
    for _idx, cim, eleje, vege in szakaszok:
        if cim and cim.strip().lstrip('#').strip().startswith('1. Előfordulások összegyűjtése'):
            oszlopszamok = _tablazat_oszlopszamok(sorok[eleje:vege])
            if oszlopszamok:
                return max(oszlopszamok)
    return None


def e6_tematikus_forras_es_tabla(fajlok):
    talalatok = []
    elvart = _elo_sablon_talalati_tabla_oszlopszam()
    for relut in fajlok:
        if not relut.endswith('_tematikus.md'):
            continue
        if not relut.startswith('tematikus_lezart/') or '/naplok/' in relut:
            continue
        ut = repo_ut(relut)
        try:
            sorok = md_olvasas(ut)
        except (IOError, OSError):
            continue
        egesz = '\n'.join(sorok)
        if '0. Forrás-összegyűjtés' not in egesz:
            talalatok.append(Talalat(
                'E6', SZINT['E6'], relut, 0,
                'hianyzik a "0. Forrás-összegyűjtés" szakasz'
            ))
        if elvart is not None:
            szakaszok = szakaszokra_bont(sorok)
            for _idx, cim, eleje, vege in szakaszok:
                if cim and cim.strip().lstrip('#').strip().startswith('1. Előfordulások összegyűjtése'):
                    oszlopszamok = _tablazat_oszlopszamok(sorok[eleje:vege])
                    if oszlopszamok and max(oszlopszamok) != elvart:
                        talalatok.append(Talalat(
                            'E6', SZINT['E6'], relut, eleje + 1,
                            'talalati tabla oszlopszama %d, az elo sablone %d' %
                            (max(oszlopszamok), elvart)
                        ))
    return talalatok


# --------------------------------------------------------------------------
# E7 -- 'bekerult' donteshez tartozo igehely a study tablajaban, ne csak prozaban
# --------------------------------------------------------------------------

def e7_bekerult_de_nincs_tablaban(fajlok):
    talalatok = []
    jeloltek_ut = os.path.join(ADAT, 'jeloltek.tsv')
    if not os.path.exists(jeloltek_ut):
        return talalatok
    jeloltek = dict_sorok(jeloltek_ut)
    bekerultek = [d for d in jeloltek if d.get('dontes', '').strip().lower() == 'bekerult']
    if not bekerultek:
        return talalatok

    study_fajlok = [f for f in fajlok if f.endswith('_tematikus.md') and f.startswith('tematikus_lezart/') and '/naplok/' not in f]
    for relut in study_fajlok:
        ut = repo_ut(relut)
        try:
            sorok = md_olvasas(ut)
        except (IOError, OSError):
            continue
        egesz = '\n'.join(sorok)
        tabla_sorok = '\n'.join(s for s in sorok if s.strip().startswith('|'))
        for d in bekerultek:
            igehely = d.get('igehely', '').strip()
            if not igehely or igehely not in egesz:
                continue
            if igehely in tabla_sorok:
                continue
            talalatok.append(Talalat(
                'E7', SZINT['E7'], relut, 0,
                '%s (%s) bekerult dontessel szerepel a szovegben, de nincs a tablazatban' %
                (igehely, d.get('id', ''))
            ))
    return talalatok


# --------------------------------------------------------------------------
# E8 -- igehely-format
# --------------------------------------------------------------------------

TILTOTT_IGEHELY_MINTAK = [
    re.compile(r'\b\d\s+Móz\b'),
    re.compile(r'\b\d\.\s*Móz\b'),
    re.compile(r'\bApCsel\.\s'),
    re.compile(r'\b\d\.\s*(Sám|Kir|Krón|Kor|Thessz|Tim|Pét|Jn)\b'),
]
HELYES_IGEHELY_MINTA = re.compile(r'\b\d(Móz|Sám|Kir|Krón|Kor|Thessz|Tim|Pét|Jn)\b')

# F37 (E22 -> E8): a tanulmanyfajlban a versformatum egyseges (`1Móz 17:1`).
# A ket tovabbi tiltott alak csak itt tiltott: mas fajlban (CLAUDE.md, briefek,
# adat-leirasok) a STEPBible-alak (`Gen.1.1`) adatformatumkent legitim.
TANULMANY_TILTOTT_IGEHELY_MINTAK = [
    # hosszu konyvnev fejezet:vers elott: "1Mózes 12:1", "1 Mózes 3:1"
    re.compile(r'\b[1-5]\.?\s?Mózes\s+\d+[:,.]\d'),
    # STEPBible-alak a prozaban: "Gen.12.7", "1Ki.7.13"
    re.compile(r'\b[1-3]?[A-Z][a-z]{1,4}\.\d+\.\d+\b'),
]


def e8_igehely_format(fajlok):
    """D16: a backtickes inline kod (`...`) es a kodblokk (```...```) ki van
    zarva -- egy szabalyleiro sor, amely peldakent idezi a tiltott formatumot
    (pl. "`1 Móz`"), nem tenyleges study-szoveg.

    F37 (E22): tanulmanyfajlon (kozos.tanulmany_fajl_e) a
    TANULMANY_TILTOTT_IGEHELY_MINTAK is tiltott."""
    talalatok = []
    for relut in fajlok:
        if not relut.endswith('.md'):
            continue
        try:
            sorok = md_olvasas(repo_ut(relut))
        except (IOError, OSError):
            continue
        mintak = TILTOTT_IGEHELY_MINTAK
        if tanulmany_fajl_e(relut):
            mintak = TILTOTT_IGEHELY_MINTAK + TANULMANY_TILTOTT_IGEHELY_MINTAK
        kodblokkban = False
        for i, sor in enumerate(sorok):
            if sor.strip().startswith('```'):
                kodblokkban = not kodblokkban
                continue
            if kodblokkban:
                continue
            tisztitott = re.sub(r'`[^`]*`', '', sor)
            for minta in mintak:
                m = minta.search(tisztitott)
                if m:
                    talalatok.append(Talalat(
                        'E8', SZINT['E8'], relut, i + 1,
                        'tiltott igehely-format: "%s" -- %s' % (m.group(0), sor.strip()[:150])
                    ))
    return talalatok


# --------------------------------------------------------------------------
# E9 -- angol "sense" szo a study-/lexikonszovegben
# --------------------------------------------------------------------------

SENSE_MINTA = re.compile(r'\bsense\b', re.IGNORECASE)

# F11 M3 (DT-F11a, DT-F11f (2)): az archivum/ alatti fajl a regi fajl
# ARCHÍV fejlecu, bajtra valtozatlan peldanya -- nem forras, nem
# szerkesztendo, tehat a szovegere szolo E9 nem fut ra.
ARCHIV_KONYVTAR = 'archivum/'
# F169.1: a kozlemeny/en/ szandekosan angol nyelvu; az E9 a magyar szovegre szol, erre nem fut.
ANGOL_KONYVTAR = 'kozlemeny/en/'


def e9_angol_sense(fajlok):
    """F37 (E23): tanulmanyfajlon a D11 blockquote-kizaras nem ervenyes -- ott
    a blockquote a 🔗 kereszthivatkozas-blokk (Karoli-idezet + magyar
    magyarazo sor), nem angol forrasszoveg. Az idezojeles szoveg ott is kizart.
    Az archivum/ alatti fajl kimarad (ARCHIV_KONYVTAR)."""
    talalatok = []
    for relut in fajlok:
        if not relut.endswith('.md'):
            continue
        if relut.replace('\\', '/').startswith((ARCHIV_KONYVTAR, ANGOL_KONYVTAR)):
            continue
        try:
            sorok = md_olvasas(repo_ut(relut))
        except (IOError, OSError):
            continue
        tanulmany = tanulmany_fajl_e(relut)
        kodblokkban = False
        for i, sor in enumerate(sorok):
            if sor.strip().startswith('```'):
                kodblokkban = not kodblokkban
                continue
            if kodblokkban:
                continue
            # D11: blockquote (idezett angol forrasszoveg) kizarva.
            if sor.lstrip().startswith('>') and not tanulmany:
                continue
            tisztitott = re.sub(r'`[^`]*`', '', sor)
            tisztitott = re.sub(r'"[^"]*"', '', tisztitott)
            tisztitott = re.sub(r'“[^”]*”', '', tisztitott)
            tisztitott = re.sub(r'„[^”]*”', '', tisztitott)
            if SENSE_MINTA.search(tisztitott):
                talalatok.append(Talalat(
                    'E9', SZINT['E9'], relut, i + 1, sor.strip()[:150]
                ))
    return talalatok


# --------------------------------------------------------------------------
# E10 -- spirit -> lelek / spiritual -> lelki tiltott forditas
# --------------------------------------------------------------------------

SPIRIT_LELEK_MINTA = re.compile(
    r'\bspirit(ual)?\b[^.\n]{0,25}\b(lélek\w*|lelki\w*)\b'
    r'|\b(lélek\w*|lelki\w*)\b[^.\n]{0,25}\bspirit(ual)?\b',
    re.IGNORECASE
)


def _e10_hatokorben_e(relut):
    """D17: E10 hatokore a szotari forditas tenyleges helye -- adat/ (pl.
    `forditas_ubs.tsv`, `lexikon_hivatkozasok.tsv`, a jovobeli SZOTAR S1
    `terminologia.tsv`/`forditasok.tsv`) es lexikon/ (a render). A gyoker
    brief-/tervfajlok (pl. `F05_SZOTAR_BRIEF.md`, `F02_CI_ELLENORZES_BRIEF.md`), ahol
    a szabaly sajat magat dokumentalja peldakent, nem tartoznak ide."""
    return relut.startswith('adat/') or relut.startswith('lexikon/')


# F170: a nyílt mag gépi angol fordításának tárában (magyar -> angol) a sor a magyar forrásszöveget is hordozza, és
# az angol mezőben a Károli-idézet magyarul marad, mögötte szó szerinti angol fordítással („lelki test” ["spiritual
# body"]) -- ez nem a tiltott szótári spirit -> lélek fordítás. Ezért itt az E10 csak az `angol` mezőt nézi, a magyar
# idézetek („…”, "…") nélkül: ha az angol szövegben magyar lélek/lelki szó maradt idézeten kívül a spirit mellett, az
# továbbra is találat.
E10_FORDITAS_TAR = 'adat/nyilt_angol.tsv'
E10_FORDITAS_OSZLOP = 5     # tabla, oszlop, sorkulcs, forras_hash, forras_hu, angol, …


def e10_spirit_lelek(fajlok):
    talalatok = []
    for relut in fajlok:
        if not _e10_hatokorben_e(relut):
            continue
        try:
            sorok = md_olvasas(repo_ut(relut))
        except (IOError, OSError):
            continue
        for i, sor in enumerate(sorok):
            # D17a: csak az inline kod kizart -- az idezojel- es a
            # blockquote-kizarast a D17a visszavonta, mert a lexikon a
            # magyar glosszat idezojelben adja ("lélek"), a Thayer-forditas
            # (#7) pedig blockquote-ban renderel, tehat pont a celpontot
            # rejtettek volna el.
            tisztitott = re.sub(r'`[^`]*`', '', sor)
            if relut == E10_FORDITAS_TAR:
                mezok = sor.split('\t')
                tisztitott = mezok[E10_FORDITAS_OSZLOP] if len(mezok) > E10_FORDITAS_OSZLOP else ''
                tisztitott = re.sub(r'„[^”]*”|"[^"]*"', '', tisztitott)
            if SPIRIT_LELEK_MINTA.search(tisztitott):
                talalatok.append(Talalat(
                    'E10', SZINT['E10'], relut, i + 1, sor.strip()[:150]
                ))
    return talalatok


# --------------------------------------------------------------------------
# E11 -- Cremer/NIDNTTE/NIDOTTE tiltas (TWOT-szam kivetel)
# --------------------------------------------------------------------------

CREMER_MINTA = re.compile(r'\bCremer\b', re.IGNORECASE)
NIDNTTE_MINTA = re.compile(r'\bNIDNTTE\b')
NIDOTTE_MINTA = re.compile(r'\bNIDOTTE\b')


def _e11_hatokorben_e(relut):
    """D12: E11 hatokore -- lexikon/, adat/szotar_szerepek.tsv,
    eszkozok/*general*.py. A CI.0 61 talalatanak nagy resze a
    CREMER_OCR_BRIEF.md sajat targyalasa volt, nem tenyleges
    szerepmatrix-/render-sertes."""
    if relut.startswith('lexikon/'):
        return True
    if relut == 'adat/szotar_szerepek.tsv':
        return True
    if relut.startswith('eszkozok/') and 'general' in os.path.basename(relut) and relut.endswith('.py'):
        return True
    return False


def e11_cremer_nidntte_nidotte(fajlok):
    talalatok = []
    for relut in fajlok:
        if not _e11_hatokorben_e(relut):
            continue
        try:
            sorok = md_olvasas(repo_ut(relut))
        except (IOError, OSError):
            continue
        for i, sor in enumerate(sorok):
            # D12: forrasidezeten (blockquote) belul nem szamit.
            if sor.lstrip().startswith('>'):
                continue
            for minta, nev in ((CREMER_MINTA, 'Cremer'), (NIDNTTE_MINTA, 'NIDNTTE'), (NIDOTTE_MINTA, 'NIDOTTE')):
                if minta.search(sor):
                    talalatok.append(Talalat(
                        'E11', SZINT['E11'], relut, i + 1,
                        '%s emlitve: %s' % (nev, sor.strip()[:150])
                    ))
    return talalatok


# --------------------------------------------------------------------------
# E12 -- proveniencia prozaban (FIGYELMEZTETES)
# --------------------------------------------------------------------------

PROZAI_PROVENIENCIA_MINTA = re.compile(
    r'\b202\d\.\d{2}\.|\.tsv\b|\.md\b|audit során|visszaírva|felismerve|l\.\s*\d+\.?\s*pont'
)

# D13: E12/E13 hatokore a study-/naplo-/lexikon-reteg, nem a teljes repo --
# a CI.0 4087/3837 talalata jorreszt hatokoron kivuli brief-/tervdokumentumokbol jott.
E12_E13_HATOKOR = (
    'tematikus_lezart/', 'genezis/', 'ujszovetseg/', 'melyelemzesek/',
    'motivumlog/', 'lexikon/',
)


def _e12_e13_hatokorben_e(relut):
    # F37 (ELLENOR_TANULMANY_ELLENORZES 1.): a tanulmanyfajl a hatokor-
    # konyvtarakon kivul is a study-reteg resze, kulonben egy uj konyvtarba
    # irt tanulmanyon az E13 HIBA es az E12 csendben nem futna.
    return (any(relut.startswith(p) for p in E12_E13_HATOKOR)
            or tanulmany_fajl_e(relut))


# F37 (E24 -> E12): tanulmanyfajlon a naplojellegu szoveg tovabbi ket tipusa
# (naplok/T0_felmeres.md 3. pont): a sablonon kivuli napló-szakasz cimsora
# es a folyamatleiro mondat. A felismeres bizonytalan, ezert FIGYELMEZTETES
# marad (F37 T3: "ha bizonytalan, ez a szabaly csak figyelmeztessen").
TANULMANY_NAPLO_CIMSOR_MINTA = re.compile(
    r'^#{2,4}\s.*(önellenőrzés|napló[- ]frissítés|Kiegészítés\s*\(|Következő lépés|Javasolt következő)',
    re.IGNORECASE
)
TANULMANY_NAPLO_PROZA_MINTA = re.compile(
    r'retroaktív|visszamenőleges|Code-prompt|\bcommit\b', re.IGNORECASE
)


def e12_proveniencia_prozaban(fajlok):
    """F37 (E24): tanulmanyfajlon a naplojellegu cimsor es folyamat-mondat is
    talalat, ha nem `【NAPLO: …】` blokkban all."""
    talalatok = []
    for relut in fajlok:
        if not relut.endswith('.md'):
            continue
        if not _e12_e13_hatokorben_e(relut):
            continue
        try:
            sorok = md_olvasas(repo_ut(relut))
        except (IOError, OSError):
            continue
        tanulmany = tanulmany_fajl_e(relut)
        naplo_blokkban = False
        for i, sor in enumerate(sorok):
            if '【NAPLO' in sor or '【NAPLÓ' in sor:
                naplo_blokkban = True
            if naplo_blokkban:
                if '】' in sor:
                    naplo_blokkban = False
                continue
            if tanulmany and (TANULMANY_NAPLO_CIMSOR_MINTA.search(sor)
                              or TANULMANY_NAPLO_PROZA_MINTA.search(sor)):
                talalatok.append(Talalat(
                    'E12', SZINT['E12'], relut, i + 1,
                    'naplojellegu szoveg 【NAPLO】 blokkon kivul: ' + sor.strip()[:140]
                ))
                continue
            if PROZAI_PROVENIENCIA_MINTA.search(sor):
                talalatok.append(Talalat(
                    'E12', SZINT['E12'], relut, i + 1, sor.strip()[:150]
                ))
    return talalatok


# --------------------------------------------------------------------------
# E13 -- heber/gorog szo kiejtes nelkul (FIGYELMEZTETES)
# --------------------------------------------------------------------------

HEBER_GOROG_FUTAM = re.compile(
    r'[֐-׿]{2,}|[Ͱ-Ͽ]{2,}'
)
# D13: elfogadott kiejtes-jelolesek --
#   (a) "– atiras" kotojel utan
#   (b) "(atiras)" zarojelben, akar veszo utan is (pl. "(H8414, tohu)")
#   (c) STEP-pontozott atiras barhol a 40 karakteres ablakban (pl. "te.hom")
KIEJTES_ELFOGADVA = re.compile(
    r'–\s*\*?[A-Za-zÁÉÍÓÖŐÚÜŰáéíóöőúüű]'
    r'|\([^()]*[A-Za-zÁÉÍÓÖŐÚÜŰáéíóöőúüű]{2,}[^()]*\)'
    r'|\b[a-zá-űA-ZÁ-Ű]+(?:\.[a-zá-űA-ZÁ-Ű]+)+\b'
)


# F37 (E21 -> E13): a sor MINDEN heber/gorog futamat (kifejezest) nezi, nem
# csak az elsot. Egy kifejezes: egymas utani heber/gorog szavak (szokoz,
# maqaf, perjel, vesszo kozott), a politonikus gorog (U+1F00-1FFF) is.
_HG = r'[֐-׿]|[Ͱ-Ͽ]|[ἀ-῿]'
HEBER_GOROG_KIFEJEZES = re.compile(
    r'(?:%s){2,}(?:[\s/־,]+(?:%s)+)*' % (_HG, _HG)
)
_LATIN = r'[A-Za-zÁÉÍÓÖŐÚÜŰáéíóöőúüűāēīōūšḥṭṣʼʾʿ\']'
# A kifejezes UTAN allo, tovabbi elfogadott kiejtes-alakok (a D13 harom alakja mellett):
#   (d) dolt atiras kozvetlenul utana, opcionalis elvalasztoval: ", *mispachot*",
#       "| *lech-lechá* |" (a tablazat kovetkezo cellaja), "/ *pneuma*"
#   (e) perjel vagy tablazat-cella utan latin betus atiras: "/ toledot", "| re.Shit"
KIEJTES_UTANA_TANULMANY = re.compile(
    r'^\s*[|,/:;(–-]?\s*\*{1,2}_?%s' % _LATIN
    + r'|^\s*[/|]\s*\(?%s' % _LATIN
)
# A kifejezes ELOTT allo atiras: "*gadal* (גדל)", "*lech-lechá* / לֶךְ",
# "karat/כרת" (perjellel kozvetlenul elotte)
KIEJTES_ELOTTE = re.compile(
    r'\*[^*\n]{1,40}\*\s*[(/,–-]?\s*$' + r'|%s{2,}\s*/\s*$' % _LATIN
)
_HG_BETU = re.compile(_HG)
_LATIN_BETU = re.compile(r'[A-Za-zÁÉÍÓÖŐÚÜŰáéíóöőúüű]')


def _eredeti_nyelvu_versor(sor):
    """A Tanulmany sablon 2. pontja a teljes verset eredeti nyelven kéri: az
    ilyen sor (tobbsegeben heber/gorog betu, legalabb harom heber/gorog szo)
    folyo szoveg, nem szotari szo -- a kiejtes-szabaly nem vonatkozik ra."""
    hg = len(_HG_BETU.findall(sor))
    lat = len(_LATIN_BETU.findall(sor))
    szavak = len(re.findall(r'(?:%s)+' % _HG, sor))
    return szavak >= 3 and hg >= 0.6 * (hg + lat)


def _kifejezes_kiejtessel(sor, m):
    utana = sor[m.end():m.end() + 60]
    if KIEJTES_ELFOGADVA.search(utana[:40]) or KIEJTES_UTANA_TANULMANY.search(utana):
        return True
    elotte = sor[max(0, m.start() - 50):m.start()]
    # a kifejezes egy zarojelben all, a zarojelen belul atirassal: "(מִשְׁפְּחֹת, *mispachot*)"
    nyito = elotte.rfind('(')
    if nyito != -1 and ')' not in elotte[nyito:]:
        zaro = sor.find(')', m.end())
        if zaro != -1 and re.search(_LATIN + r'{2,}', sor[m.end():zaro]):
            return True
    return bool(KIEJTES_ELOTTE.search(elotte))


def e13_kiejtes_hianya(fajlok):
    """F37 (E21): tanulmanyfajlon (kozos.tanulmany_fajl_e) HIBA, mashol
    FIGYELMEZTETES marad. Soronkent egy talalat (az elso kiejtes nelkuli
    kifejezes), hogy a jelentes ne sokszorozodjon."""
    talalatok = []
    for relut in fajlok:
        if not relut.endswith('.md'):
            continue
        if not _e12_e13_hatokorben_e(relut):
            continue
        try:
            sorok = md_olvasas(repo_ut(relut))
        except (IOError, OSError):
            continue
        szint = E13_TANULMANY_SZINT if tanulmany_fajl_e(relut) else SZINT['E13']
        for i, sor in enumerate(sorok):
            if _eredeti_nyelvu_versor(sor):
                continue
            elfogadott = set()
            for m in HEBER_GOROG_KIFEJEZES.finditer(sor):
                kif = m.group(0).strip()
                # ugyanaz a kifejezes a sorban mar kiejtessel allt
                if kif in elfogadott:
                    continue
                if _kifejezes_kiejtessel(sor, m):
                    elfogadott.add(kif)
                    continue
                talalatok.append(Talalat(
                    'E13', szint, relut, i + 1,
                    'kiejtes nelkul: %s -- %s' % (m.group(0).strip()[:40], sor.strip()[:120])
                ))
                break
    return talalatok


# --------------------------------------------------------------------------
# E14 -- tematikus sablon 1. pont "Jelentes-szoveg" oszlopa angol (FIGYELMEZTETES)
# --------------------------------------------------------------------------

ANGOL_STOPSZAVAK = set(
    'the a an of to in on for and or is are be with as by at from that this '
    'it not no be left over into out up down'.split()
)


def _angol_arany(szoveg):
    szavak = re.findall(r"[A-Za-z']+", szoveg)
    if not szavak:
        return 0.0
    angol = sum(1 for sz in szavak if sz.lower() in ANGOL_STOPSZAVAK)
    return angol / float(len(szavak))


def e14_jelentes_szoveg_angol(fajlok):
    talalatok = []
    for relut in fajlok:
        if not (relut.endswith('_tematikus.md') and relut.startswith('tematikus_lezart/') and '/naplok/' not in relut):
            continue
        try:
            sorok = md_olvasas(repo_ut(relut))
        except (IOError, OSError):
            continue
        szakaszok = szakaszokra_bont(sorok)
        for _idx, cim, eleje, vege in szakaszok:
            if not (cim and cim.strip().lstrip('#').strip().startswith('1. Előfordulások összegyűjtése')):
                continue
            fejlec_sor = None
            for i in range(eleje, vege):
                if sorok[i].strip().startswith('|') and 'Jelentés-szöveg' in sorok[i]:
                    fejlec_sor = sorok[i]
                    oszlopok = [o.strip() for o in fejlec_sor.strip('|').split('|')]
                    try:
                        idx = oszlopok.index(next(o for o in oszlopok if 'Jelentés-szöveg' in o))
                    except StopIteration:
                        idx = None
                    if idx is None:
                        continue
                    for j in range(i + 2, vege):
                        sor = sorok[j]
                        if not sor.strip().startswith('|'):
                            break
                        cellak = [c.strip() for c in sor.strip('|').split('|')]
                        if idx < len(cellak):
                            cella = cellak[idx]
                            if _angol_arany(cella) > 0.4:
                                talalatok.append(Talalat(
                                    'E14', SZINT['E14'], relut, j + 1, cella[:150]
                                ))
    return talalatok


# --------------------------------------------------------------------------
# E15 -- SzPA-idezet hossza >25 szo (FIGYELMEZTETES)
# --------------------------------------------------------------------------

SZPA_IDEZET_MINTA = re.compile(r'SzPA[^:]{0,20}[:„"«]\s*(.+)')


def e15_szpa_idezet_hossz(fajlok):
    talalatok = []
    for relut in fajlok:
        if not relut.endswith('.md'):
            continue
        try:
            sorok = md_olvasas(repo_ut(relut))
        except (IOError, OSError):
            continue
        for i, sor in enumerate(sorok):
            m = SZPA_IDEZET_MINTA.search(sor)
            if not m:
                continue
            idezet = m.group(1)
            idezojelben = re.search(r'[„"“]([^”"“]{0,600})[”"”]', idezet)
            szoveg = idezojelben.group(1) if idezojelben else idezet
            szoszam = len(szoveg.split())
            if szoszam > 25:
                talalatok.append(Talalat(
                    'E15', SZINT['E15'], relut, i + 1,
                    '%d szo -- %s' % (szoszam, szoveg[:150])
                ))
    return talalatok


# --------------------------------------------------------------------------
# E16 -- ellenorzo-onmodositas
# --------------------------------------------------------------------------

ONMODOSITAS_MINTAK = (
    'eszkozok/ellenorzes/',
    'eszkozok/ellenoriz.py',
    '.github/',
    '.claude/agents/fuggetlen-ellenor.md',
)


def e16_ellenorzo_onmodositas(fajlok, pr_cim=''):
    talalatok = []
    erintett = [f for f in fajlok if any(f.startswith(m) or f == m.rstrip('/') for m in ONMODOSITAS_MINTAK)]
    if not erintett:
        return talalatok
    if pr_cim.strip().startswith('[ELLENŐRZŐ]'):
        return talalatok
    talalatok.append(Talalat(
        'E16', SZINT['E16'], erintett[0], 0,
        'a PR erinti az ellenorzot (%s), de a cim nem "[ELLENŐRZŐ]" elotagu: %r' %
        (', '.join(erintett), pr_cim)
    ))
    return talalatok


# --------------------------------------------------------------------------
# E19 -- szotari hivatkozas forditas nelkul (F28_EMELES_BRIEF.md E6, D44)
# --------------------------------------------------------------------------
# Az E17 nevet a DT3 (sorszam-valtozas kuszob), az E18-at a feladatkovetes
# foglalja; ez a kovetkezo szabad szam.
#
# HIBA, ha az adat/lexikon_hivatkozasok.tsv egy Thayer- vagy BDB-sorahoz az
# adat/forditasok.tsv-ben nincs `opus`, `sonnet` vagy `kezi` allapotu `forditas_hu`
# sor, sem ugyanarra a `jelentes_szam`-ra, sem `teljes` szintre. A kulcs:
# szotar + strong + entry_id (a strong a Strong_padded alakra normalizalva).
# F145 (DT-F142d): a `teljes` hivatkozast fedettnek veszi a Strong osszes szotari szakaszat (Thayer:
# thayer_szakaszok.tsv, BDB: bdb_szakaszok.tsv, mint az ellenoriz.py 13. szabalyaban) lefedo, nem `elavult`
# (`opus` / `sonnet` / `kezi`) `sz<n>` sorok halmaza is; a reszleges lefedettseg nem fed.
# Csak akkor fut, ha a ket tabla valamelyike a valtozott fajlok kozott van;
# fajlszintu (D8): egy forditas-sor torlese is HIBA, akkor is, ha a
# hivatkozas sora nem valtozott.

E19_SZOTARAK = ('Thayer', 'BDB')
E19_ALLAPOTOK = ('opus', 'sonnet', 'kezi')
E19_FAJLOK = ('adat/lexikon_hivatkozasok.tsv', 'adat/forditasok.tsv')


def _e19_strong(s):
    m = re.match(r'^([GH])0*(\d{1,4})([a-z]?)$', (s or '').strip())
    return '%s%04d%s' % (m.group(1), int(m.group(2)), m.group(3)) if m else (s or '').strip()


_E19_SZ = re.compile(r'^sz(\d+)$')


def _e19_modul(nev, relut):
    """Az eszkozok/ alatti bemeneti modul sajat neven betoltve (frissen: a tablak gyorsitotara a futasra szol)."""
    import importlib.util
    ut = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), *relut.split('/'))
    spec = importlib.util.spec_from_file_location(nev, ut)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def _e19_szakaszkeszlet(szotar, strong, cache):
    """A Strong szotari szakaszainak sorszamai az ADAT tablaibol (set), vagy None (nincs tabla / a Strong nincs benne / a
    javitas nem illeszkedik). Ugyanaz a forras, mint az ellenoriz.py 13. szabalyaban: a BDB `szakasz_bemenet.szakaszok`-a es
    a Thayer `thayer_bemenet.szakaszok`-a (F145, DT-F142d)."""
    szak = _e19_szakaszlista(szotar, strong, cache)
    return None if szak is None else {x['sorszam'] for x in szak}


def _e19_utvonal_alatt(utvonal, csucs):
    """Az `utvonal` a `csucs` szakasz maga vagy annak alszakasza-e (a csucs zaro `/-` tagjai nelkul: `-/2/-` -> `-/2`)."""
    while csucs.endswith('/-'):
        csucs = csucs[:-2]
    return utvonal == csucs or utvonal.startswith(csucs + '/')


def _e19_lekepezett_szakaszok(szotar, strong, jelentes_szam, cache):
    """F123 (ELLENOR_F123_ALVIL-001 E7): a szamozott kutatoi jelentesszam szakaszai -- a `szotar_szakasz_cimke.tsv`
    (SEMA 2.40) `lexikon_jelentes_szam` -> `szakasz` lekepezese szerinti szakasz es alszakaszai sorszamai (set), vagy None
    (nincs tabla / nincs lekepezes / a kulcs tobb szakaszra mutat, mint a lexikon_general.py `kutatoi_szakasz`-aban)."""
    if 'cimke' not in cache:
        ut = os.path.join(ADAT, 'szotar_szakasz_cimke.tsv')
        cache['cimke'] = dict_sorok(ut) if os.path.exists(ut) else []
    csucsok = [(r.get('bdb_id') or '', r.get('szakasz')) for r in cache['cimke']
               if r.get('szotar') == szotar and _e19_strong(r.get('strong')) == strong
               and (r.get('lexikon_jelentes_szam') or '').strip() == (jelentes_szam or '').strip()]
    if len(csucsok) != 1 or not csucsok[0][1]:
        return None
    szak = _e19_szakaszlista(szotar, strong, cache)
    if szak is None:
        return None
    # F123.BDBGER: a BDB-szakasz kulcsa szócikk + útvonal; a szócikk sorai a `bdb_szakaszok.tsv` szerint
    bdb_id, csucs = csucsok[0]
    sajat = _e19_bdb_szocikk_sorszamok(strong, bdb_id, cache) if szotar == 'BDB' else None
    keszlet = {x['sorszam'] for x in szak if _e19_utvonal_alatt(x['utvonal'], csucs)
               and (sajat is None or x['sorszam'] in sajat)}
    return keszlet or None


def _e19_bdb_szocikk_sorszamok(strong, bdb_id, cache):
    """A Strong `bdb_id` szócikkének sorszámai (int) a `bdb_szakaszok.tsv`-ből (F123.BDBGER)."""
    if 'bdb_szocikk' not in cache:
        ut = os.path.join(ADAT, 'bdb_szakaszok.tsv')
        idx = {}
        for r in (dict_sorok(ut) if os.path.exists(ut) else []):
            idx.setdefault((r.get('strong'), r.get('bdb_id')), set()).add(int(r['sorszam']))
        cache['bdb_szocikk'] = idx
    return cache['bdb_szocikk'].get((strong, bdb_id), set())


def _e19_szakaszlista(szotar, strong, cache):
    """A Strong szotari szakaszai ({'sorszam', 'utvonal', ...} lista) az ADAT tablaibol, vagy None."""
    kulcs = (szotar, strong)
    if kulcs in cache:
        return cache[kulcs]
    keszlet = None
    try:
        if szotar == 'Thayer':
            tabla = os.path.join(ADAT, 'thayer_szakaszok.tsv')
            if os.path.exists(tabla):
                if 'Thayer' not in cache:
                    cache['Thayer'] = _e19_modul('thayer_bemenet_e19', 'thayer_jelolt/thayer_bemenet.py')
                szak = cache['Thayer'].szakaszok(strong, tabla, os.path.join(ADAT, 'thayer_forras_javitas.tsv'))
                keszlet = szak
        elif szotar == 'BDB':
            tabla, jav = os.path.join(ADAT, 'bdb_szakaszok.tsv'), os.path.join(ADAT, 'bdb_forras_javitas.tsv')
            if os.path.exists(tabla) and os.path.exists(jav):
                if 'BDB' not in cache:
                    cache['BDB'] = _e19_modul('szakasz_bemenet_e19', 'bdb_jelolt/szakasz_bemenet.py')
                keszlet = cache['BDB'].szakaszok(strong, tabla, jav)
    except ValueError:
        keszlet = None
    cache[kulcs] = keszlet
    return keszlet


def e19_szotari_forditas_hiany(fajlok):
    talalatok = []
    if fajlok != ['__TELJES__'] and not any(f in E19_FAJLOK for f in fajlok):
        return talalatok
    lex_ut = os.path.join(ADAT, 'lexikon_hivatkozasok.tsv')
    ford_ut = os.path.join(ADAT, 'forditasok.tsv')
    if not os.path.exists(lex_ut):
        return talalatok
    van = set()
    szakaszsorok = {}    # (szotar, strong, entry_id) -> a fedett `sz<n>` sorszamok (F145, 2b)
    if os.path.exists(ford_ut):
        for d in dict_sorok(ford_ut):
            if d.get('allapot') in E19_ALLAPOTOK and d.get('mezo') == 'forditas_hu':
                alap = (d.get('szotar'), _e19_strong(d.get('strong')), _e19_strong(d.get('entry_id')))  # H127 ≡ H0127 (F123.HAMART3)
                van.add(alap + (d.get('jelentes_szam'),))
                m = _E19_SZ.match(d.get('jelentes_szam') or '')
                if m:
                    szakaszsorok.setdefault(alap, set()).add(int(m.group(1)))
    cache = {}
    for sorszam, d in dict_sorok_sorszammal(lex_ut):
        szotar = d.get('szotar')
        if szotar not in E19_SZOTARAK:
            continue
        alap = (szotar, _e19_strong(d.get('strong')), _e19_strong(d.get('entry_id')))
        if alap + (d.get('jelentes_szam'),) in van or alap + ('teljes',) in van:
            continue
        # F145 (2b): a `teljes` hivatkozast a Strong osszes szotari szakaszat lefedo, nem `elavult` `sz<n>` sorok is fedik
        # (reszleges lefedettseg nem fed)
        if d.get('jelentes_szam') == 'teljes' and szakaszsorok.get(alap):
            kell = _e19_szakaszkeszlet(szotar, alap[1], cache)
            if kell and kell <= szakaszsorok[alap]:
                continue
        # F123 (ELLENOR_F123_ALVIL-001 E7): a szamozott hivatkozast a `szotar_szakasz_cimke.tsv` lekepezese szerinti
        # szakasz es alszakaszai nem `elavult` `sz<n>` sorai fedik (mint a lexikon_general.py `kutatoi_szakasz`-a)
        if d.get('jelentes_szam') != 'teljes' and szakaszsorok.get(alap):
            kell = _e19_lekepezett_szakaszok(szotar, alap[1], d.get('jelentes_szam'), cache)
            if kell and kell <= szakaszsorok[alap]:
                continue
        talalatok.append(Talalat(
            'E19', SZINT['E19'], 'adat/lexikon_hivatkozasok.tsv', sorszam,
            '%s %s %s/%s -- nincs opus, sonnet vagy kezi forditas (sem erre a jelentesre, sem teljes szintre, sem a szakaszok teljes lefedettsege)'
            % (szotar, d.get('strong'), d.get('entry_id'), d.get('jelentes_szam'))
        ))
    return talalatok

# --------------------------------------------------------------------------
# E20 -- tanulmany: minden kotelezo szakasz megvan (F37 T3, DT-F37-6)
# --------------------------------------------------------------------------
# A szakaszlistat a Tanulmany sablon (kozos.TANULMANY_SABLON) szamozott `##`
# cimsoraibol olvassa, nem kodba egetve: kotelezo minden szamozott szakasz,
# amelynek cimsoraban nincs "(feltételes pont)". A tanulmany cimsora a szam
# (pl. `1/b.`) es a cim magja szerint illeszkedik: a mag a cim a `*(…)*`
# megjegyzes es a ` — ` utani alcim nelkul, kis-nagybetu nelkul.
# HIBA, ha (a) a kotelezo szakasz szama hianyzik, (b) a szam megvan, de a cim
# magja mas, (c) a szakasz torzse ures. Fajlszintu (FAJLSZINTU_SZABALYOK).
# F75 TL1.1: az "uj tanulmanyban kotelezo" jelu szakaszt (4/b.) csak a diffben
# uj tanulmanytol keri (e20_uj_tanulmanyok); a regiben csak a hianya nem hiba,
# a meglevo ilyen szakasz cimet es torzset ugyanugy iteli, mint a tobbiet.

_E20_CIMSOR = re.compile(r'^##\s+(\d+(?:/[a-z])?)\.\s+(.*?)\s*$')


def _e20_mag(cim):
    cim = re.sub(r'\*\([^)]*\)\*', '', cim)
    cim = re.sub(r'\([^)]*\)', '', cim)
    cim = cim.split(' — ')[0]
    return ' '.join(cim.replace('*', '').split()).lower()


def tanulmany_sablon_szakaszai(sablon_relut=None):
    """[(szam, cim_mag, kotelezo, teljes_cim, csak_uj)] a Tanulmany sablonbol;
    None, ha a sablon nem olvashato."""
    ut = repo_ut(*(sablon_relut or TANULMANY_SABLON).split('/'))
    try:
        sorok = md_olvasas(ut)
    except (IOError, OSError):
        return None
    ki = []
    for sor in sorok:
        m = _E20_CIMSOR.match(sor)
        if not m:
            continue
        ki.append((m.group(1), _e20_mag(m.group(2)),
                   'feltételes pont' not in m.group(2), m.group(2).strip(),
                   'új tanulmányban kötelező' in m.group(2)))
    return ki


def e20_uj_tanulmanyok(base_ref, head_ref):
    """F75 TL1.1: a diffben uj tanulmanyfajlok halmaza (repo-relativ, `/`-es
    ut); None, ha a git hibazik. Atnevezett regi tanulmany nem uj, mas
    fajlbol (pl. naplo) tanulmannya atnevezett viszont igen. Az atnevezes
    kuszobe 90%: a torolt regi + hasonlo uj tanulmany ujnak szamit, a
    tevedes iranya a hangos HIBA."""
    try:
        try:
            bazis = subprocess.check_output(
                ['git', 'merge-base', base_ref, head_ref],
                cwd=ROOT, stderr=subprocess.DEVNULL).decode('utf-8').strip() or base_ref
        except subprocess.CalledProcessError:
            bazis = base_ref
        # -z: az ekezetes utat a git kulonben idezojelezi
        mezok = subprocess.check_output(
            ['git', 'diff', '--name-status', '-M90%', '-z', bazis, head_ref, '--', '*.md'],
            cwd=ROOT, stderr=subprocess.DEVNULL).decode('utf-8', errors='replace').split('\0')
    except (subprocess.CalledProcessError, OSError):
        return None
    ujak = set()
    i = 0
    while i < len(mezok) and mezok[i]:
        allapot = mezok[i][0]
        if allapot in 'RC':
            regi, uj = mezok[i + 1], mezok[i + 2]
            i += 3
        else:
            regi, uj = None, mezok[i + 1]
            i += 2
        if not tanulmany_fajl_e(uj):
            continue
        if allapot in 'AC' or (allapot == 'R' and not tanulmany_fajl_e(regi)):
            ujak.add(uj)
    return ujak


def e20_kotelezo_szakaszok(fajlok, uj_fajlok=()):
    """Az `uj tanulmanyban kotelezo` szakasz meglétét csak az `uj_fajlok`-ban
    allo tanulmanytol keri, a tobbi kotelezot mindegyiktol; a meglevo ilyen
    szakaszt mindenkinel ugyanugy iteli."""
    talalatok = []
    tanulmanyok = [f for f in fajlok if tanulmany_fajl_e(f)]
    if not tanulmanyok:
        return talalatok
    sablon = tanulmany_sablon_szakaszai()
    if not sablon:
        for relut in tanulmanyok:
            talalatok.append(Talalat('E20', SZINT['E20'], relut, 0,
                                     'a Tanulmany sablon (%s) nem olvashato, vagy nincs '
                                     'szamozott ## szakasza' % TANULMANY_SABLON))
        return talalatok
    kotelezok = [s for s in sablon if s[2]]
    for relut in tanulmanyok:
        try:
            sorok = md_olvasas(repo_ut(relut))
        except (IOError, OSError):
            continue
        cimek = {}
        for i, sor in enumerate(sorok):
            m = _E20_CIMSOR.match(sor)
            if m and m.group(1) not in cimek:
                vege = len(sorok)
                for j in range(i + 1, len(sorok)):
                    if sorok[j].startswith('## ') or sorok[j].startswith('# '):
                        vege = j
                        break
                torzs = '\n'.join(sorok[i + 1:vege]).replace('---', '').strip()
                cimek[m.group(1)] = (i + 1, _e20_mag(m.group(2)), torzs)
        uj = relut.replace('\\', '/') in uj_fajlok
        for szam, mag, _k, teljes, csak_uj in kotelezok:
            if csak_uj and not uj and szam not in cimek:
                continue
            if szam not in cimek:
                talalatok.append(Talalat('E20', SZINT['E20'], relut, 0,
                                         'hianyzik a kotelezo szakasz: ## %s. %s' % (szam, teljes)))
                continue
            sorszam, t_mag, torzs = cimek[szam]
            if not (t_mag.startswith(mag) or mag.startswith(t_mag)) or not t_mag:
                talalatok.append(Talalat('E20', SZINT['E20'], relut, sorszam,
                                         'a ## %s. szakasz cime ("%s") nem a sablon szerinti ("%s")'
                                         % (szam, t_mag, mag)))
            elif not torzs:
                talalatok.append(Talalat('E20', SZINT['E20'], relut, sorszam,
                                         'a ## %s. %s szakasz torzse ures' % (szam, teljes)))
    return talalatok


# --------------------------------------------------------------------------
# E25 -- dontes atvezetese (F51_KONZISZTENCIA_BRIEF.md K3, adat/SEMA.md 2.21)
# --------------------------------------------------------------------------
# Az adat/dontes_hatas.tsv minden sorara:
#   (a) a `tilos_minta` talalat az `erintett_fajl`-ban -> FIGYELMEZTETES, ha
#       nincs a fajlban `atmeneti_jeloles`, kulonben JELENTES;
#   (b) a `tovabbvivo_feladat` allapota nem_indult / brief_kell, es a `datum`
#       ota tobb mint 14 nap telt el -> FIGYELMEZTETES;
#   (c) hianyzo/hibas hivatkozas (dontes_forras fajl vagy azonosito,
#       erintett_fajl, regex) -> HIBA (DT-F51-4).
# Kivetel: a `tipus: archiv` fejlecu erintett fajlt az (a) ag kihagyja
# (archivumot nem szerkesztunk, a torteneti allapot nem hiba).
# Adattablan fut (HATOKOR_SZABALYOK): minden futasnal, a bemeneti listatol fuggetlenul.

E25_TABLA = 'adat/dontes_hatas.tsv'
E25_HATARNAP = 14
E25_NYITOTT_ALLAPOTOK = ('nem_indult', 'brief_kell')
MA = None  # tesztekben felulirhato datum (datetime.date); egyebkent a mai nap


def _e25_fejlec(sorok):
    """A fajl elejen allo `---` kozotti fejlec {mezo: ertek} dictje (egyszeru kulcs: ertek)."""
    if not sorok or sorok[0].strip() != '---':
        return {}
    fej = {}
    for sor in sorok[1:]:
        if sor.strip() == '---':
            break
        if ':' in sor:
            k, _, v = sor.partition(':')
            fej[k.strip()] = v.strip().strip('"')
    return fej


def _e25_feladat_allapotok():
    """{feladat_szam(str): allapot} az F*_BRIEF.md es egyeb *_BRIEF.md fejlecekbol."""
    allapotok = {}
    try:
        nevek = sorted(os.listdir(SZ_ROOT()))
    except OSError:
        return allapotok
    for nev in nevek:
        if not nev.endswith('_BRIEF.md'):
            continue
        try:
            fej = _e25_fejlec(md_olvasas(os.path.join(SZ_ROOT(), nev)))
        except (OSError, UnicodeDecodeError):
            continue
        if fej.get('feladat') and fej.get('allapot'):
            allapotok[fej['feladat']] = fej['allapot']
    return allapotok


def SZ_ROOT():
    return ROOT


def e25_dontes_atvezetes(fajlok):
    talalatok = []
    tabla = os.path.join(ROOT, *E25_TABLA.split('/'))
    if not os.path.exists(tabla):
        return talalatok
    ma = MA or datetime.date.today()
    allapotok = None
    for sorszam, d in dict_sorok_sorszammal(tabla):
        def hiba(reszlet):
            talalatok.append(Talalat('E25', 'HIBA', E25_TABLA, sorszam, reszlet))

        forras = d.get('dontes_forras', '')
        fajl_resz, _, azonosito = forras.partition('#')
        erintett = d.get('erintett_fajl', '')
        ok = True
        # (c) hivatkozasok
        if not fajl_resz or not azonosito:
            hiba('dontes_forras nem `fajl#azonosito` alaku: %r' % forras)
            ok = False
        else:
            forras_ut = os.path.join(ROOT, *fajl_resz.split('/'))
            if not os.path.exists(forras_ut):
                hiba('a dontes_forras fajlja nem letezik: %s' % fajl_resz)
                ok = False
            else:
                szoveg = chr(10).join(md_olvasas(forras_ut))
                if not re.search(r'\b%s\b' % re.escape(azonosito), szoveg):
                    hiba('a(z) %s azonosito nem szerepel a(z) %s fajlban' % (azonosito, fajl_resz))
                    ok = False
        erintett_ut = os.path.join(ROOT, *erintett.split('/')) if erintett else ''
        if not erintett or not os.path.exists(erintett_ut):
            hiba('az erintett_fajl nem letezik: %r' % erintett)
            ok = False
        try:
            tilos = re.compile(d.get('tilos_minta', ''))
            if not d.get('tilos_minta'):
                raise re.error('ures minta')
        except re.error as e:
            hiba('hibas tilos_minta (%s): %r' % (e, d.get('tilos_minta')))
            ok = False
        atm = None
        if d.get('atmeneti_jeloles'):
            try:
                atm = re.compile(d['atmeneti_jeloles'])
            except re.error as e:
                hiba('hibas atmeneti_jeloles (%s): %r' % (e, d.get('atmeneti_jeloles')))
                ok = False
        try:
            datum = datetime.date.fromisoformat(d.get('datum', ''))
        except ValueError:
            hiba('a datum nem EEEE-HH-NN: %r' % d.get('datum'))
            ok = False
            datum = None
        if not ok:
            continue
        # (a) regi allapot az erintett fajlban
        sorok = md_olvasas(erintett_ut)
        if _e25_fejlec(sorok).get('tipus') != 'archiv':
            talalat_sorok = [i for i, s in enumerate(sorok, 1) if tilos.search(s)]
            if talalat_sorok:
                van_atm = atm is not None and any(atm.search(s) for s in sorok)
                szint = 'JELENTES' if van_atm else 'FIGYELMEZTETES'
                talalatok.append(Talalat(
                    'E25', szint, erintett, talalat_sorok[0],
                    '%s: a dontes elotti allapot (%s) %d helyen%s'
                    % (forras, d['tilos_minta'], len(talalat_sorok),
                       ' -- atmeneti jelolessel' if van_atm else '')
                ))
        # (b) regota allo tovabbvivo feladat
        tv = d.get('tovabbvivo_feladat', '').strip()
        if tv:
            if allapotok is None:
                allapotok = _e25_feladat_allapotok()
            allapot = allapotok.get(tv)
            if allapot in E25_NYITOTT_ALLAPOTOK and (ma - datum).days > E25_HATARNAP:
                talalatok.append(Talalat(
                    'E25', 'FIGYELMEZTETES', E25_TABLA, sorszam,
                    '%s: a #%s tovabbvivo feladat allapota %s, a dontes (%s) ota %d nap telt el'
                    % (forras, tv, allapot, d['datum'], (ma - datum).days)
                ))
    return talalatok


# --------------------------------------------------------------------------
# E26 -- veglegesszam az agon (F30_SZAMOZAS_BRIEF.md SZ.3)
# --------------------------------------------------------------------------
# Az E17 nevet a DT3, az E18-at a feladatkovetes, az E19-et a szotari
# forditas, az E20-E24-et mas feladatok foglaljak, az E25 a dontes-
# atvezetes. Ez a kovetkezo szabad szam. (F37: az E20 a tanulmany kotelezo
# szakaszai; a tervezett E21-E24 az E13/E8/E9/E12 bovitesekent valosult meg,
# DT-F37-8 -- a szamuk szabad maradt, de ujrahasznositasuk elott l.
# naplok/T0_felmeres.md 3. pont.)
#
# PR-en (nem push-esemenynel: a main-en a `szamkiosztas` Action ad szamot)
# a diff nem hozhat letre uj veglegesszamot:
#   (a) a DONTESEK.md `| DT<n> |` soraban, a NYITOTT_FELADATOK.md
#       `- **N<n>` felsorolasaban, a FELADATOK.md Dontesnaplo `| D<n> |`
#       soraban nem jelenhet meg a base-ben nem letezo vegleges azonosito;
#   (b) hozzaadott sor nem hivatkozhat a base-beli legnagyobbnal nagyobb
#       DT<n>-re (minden .md/.tsv) vagy N<n>-re (.md, 1-3 jegyu);
#   (c) a helyorzok (DT-F<nn>, N-F<nn>, D-F<nn>) definicioja a fejben egyedi;
#   (d) F0.71 (helyorzo-utkozes): a PR altal UJONNAN definialt helyorzo nem all
#       maskent definialva a main hegyen (meg ki nem osztott `dontesek/uj/`,
#       `nyitott/uj/` fajlban) es egyetlen MASIK NYITOTT PR-ban sem; es a PR
#       hozzaadott sora nem hivatkozhat olyan helyorzora, amelynek definicioja
#       csak egy masik PR-ban vagy a main ki nem osztott fajlaiban all (a
#       szamkiosztas a helyorzot az egesz repoban cseli, ezert az ilyen
#       hivatkozas a masik definicio szamat kapna -- 2026-11-30, DT-F0a/DT978).
# Nem uj az (a) es (b) szerint, ami a main BEFESULESEVEL kerult az agra (gyujtoagra meno PR: a base nem a main; a #1532
# esete, DT1263/N329/N330): a viszonyitas a base es a fejbe mar befesult main-allapot (merge-base) egyutt. A main hegyen
# allo, de be nem fesult szam tovabbra is HIBA: azt az agon kezzel irtak.
# Kivetel: a commit-uzenetben `SZÁMKIOSZTÁS-SZÁNDÉKOS:` kezdetu sor
# (pl. egy regi, hibas szam atszamozasa) -- mint az E5 torles-jelolese.
# Fajlszintu (D8): HIBA, ha a PR ilyet hoz.

E26_UZENET = 'Az ágon helyőrző kell (DT-F<nn>), a végleges számot a merge adja.'
E26_SZANDEKOS = re.compile(r'^\s*(SZÁMKIOSZTÁS-SZÁNDÉKOS|SZAMKIOSZTAS-SZANDEKOS):', re.MULTILINE)
_E26_FAJL = {'DT': 'DONTESEK.md', 'N': 'NYITOTT_FELADATOK.md', 'D': 'FELADATOK.md'}
_E26_VEGLEGES_DEF = {
    'DT': re.compile(r'^\|\s*(DT\d+)\s*\|'),
    'N': re.compile(r'^\s*(?:[-*]|\d+\.)\s*\**\s*(N\d{1,3})(?![A-Za-z0-9])'),
    'D': re.compile(r'^\|\s*(D\d+)\s*\|'),
}
_E26_HELYORZO_DEF = {
    'DT': re.compile(r'^\|\s*(DT-F\d+[a-z]*)\s*\|'),
    'N': re.compile(r'^\s*(?:[-*]|\d+\.)\s*\**\s*(N-F\d+[a-z]*)(?![A-Za-z0-9])'),
    'D': re.compile(r'^\|\s*(D-F\d+[a-z]*)\s*\|'),
}
_E26_DT_HIVATKOZAS = re.compile(r'(?<![A-Za-z0-9-])DT(\d+)(?![A-Za-z0-9])')
_E26_N_HIVATKOZAS = re.compile(r'(?<![A-Za-z0-9-])N(\d{1,3})(?![A-Za-z0-9])')
# Ervenytelen helyorzo-alak: betu utan szam (DT-F241z15) -- a szamkiosztas mintaja (`-F(\d+)([a-z]*)`) nem illeszkedik,
# ezert a sor szamozatlanul maradt a main-en (2026-12-04). A brief belso naplojanak `DT-F51-2` alakja nem ilyen.
_E26_ERVENYTELEN_HELYORZO = re.compile(r'(?<![A-Za-z0-9-])(?:DT|N|D)-F\d+[a-z]+\d[A-Za-z0-9]*(?![A-Za-z0-9-])')
_E26_HUNK_FEJLEC = re.compile(r'^@@ -\d+(?:,\d+)? \+(\d+)(?:,\d+)? @@')
_E26_KIZART_FAJL = {
    'adat/szamkiosztas_naplo.tsv',   # F244: a helyorzo -> vegleges parok tablaja (nem hivatkozas, nem definicio)
    'F30_SZAMOZAS_BRIEF.md',
    'eszkozok/szamkiosztas.py',
    'eszkozok/ellenorzes/szabalyok.py',
    'eszkozok/ellenorzes/tesztek/test_szabalyok.py',
    'eszkozok/ellenorzes/tesztek/test_szamkiosztas.py',
}


def _e26_git_fajl(ref, relut):
    try:
        return subprocess.check_output(
            ['git', 'show', '%s:%s' % (ref, relut)],
            cwd=ROOT, stderr=subprocess.DEVNULL).decode('utf-8', errors='replace')
    except (subprocess.CalledProcessError, OSError):
        return ''


def _e26_uj_szoveg(ref, mappa):
    """A ref-beli PR-onkenti fajlok (dontesek/uj/, nyitott/uj/) osszefuzott szovege: az E26 a fo fajl es
    ezek egyesitett nezetet vizsgalja (a helyorzo-definiciok itt allnak)."""
    try:
        nevek = subprocess.check_output(
            ['git', 'ls-tree', '-r', '--name-only', ref, '--', mappa],
            cwd=ROOT, stderr=subprocess.DEVNULL).decode('utf-8', errors='replace').split('\n')
    except (subprocess.CalledProcessError, OSError):
        return ''
    return '\n'.join(_e26_git_fajl(ref, n.strip()) for n in sorted(nevek) if n.strip().endswith('.md'))


_E26_UJ_MAPPA = {'DT': 'dontesek/uj', 'N': 'nyitott/uj'}


def _e26_definiciok(szoveg, minta):
    ki = []
    for sor in szoveg.splitlines():
        m = minta.match(sor)
        if m:
            ki.append(m.group(1))
    return ki


def _e26_befesult_main(fo_ref, head_ref):
    """A main fejbe mar befesult allapota(i): `git merge-base --all <main> <fej>`. Ures, ha nincs main-ref vagy a git-hivas
    elbukik (ilyenkor csak a base a viszonyitas: a szigorubb irany)."""
    if not fo_ref:
        return []
    try:
        return subprocess.check_output(['git', 'merge-base', '--all', fo_ref, head_ref], cwd=ROOT,
                                       stderr=subprocess.DEVNULL).decode('ascii').split()
    except (subprocess.CalledProcessError, OSError):
        return []


def _e26_rossz_helyu_helyorzo_fajlok(base_ref, head_ref):
    """F201 (DT-F201d): a helyorzos dontes-/nyitott-fajl csak a `dontesek/uj/` es a `nyitott/uj/` mappaban
    all (vagy a fo fajlokban); mashol (pl. `dontes/uj/`, a `dontesek/` vagy a `nyitott/` gyokere) a
    szamkiosztas nem olvassa be, es a dontes merge utan nemaan elveszne. HIBA."""
    ki = []
    try:
        nevek = subprocess.check_output(
            ['git', 'diff', '--name-only', '--diff-filter=AM', '-z', '%s..%s' % (base_ref, head_ref), '--', '*.md'],
            cwd=ROOT, stderr=subprocess.DEVNULL).decode('utf-8', errors='replace').split('\0')
    except (subprocess.CalledProcessError, OSError):
        return ki
    engedett_fo = set(_E26_FAJL.values())
    for ut in (n for n in nevek if n):
        if ut in engedett_fo or ut in _E26_KIZART_FAJL or ut.startswith(
                ('dontesek/uj/', 'nyitott/uj/', 'konkordancia/', 'generalt_proba/', 'beerkezo/')):
            continue
        szoveg = _e26_git_fajl(head_ref, ut)
        elso = next((s for s in szoveg.splitlines() if s.strip()), '')
        mappa_hiba = re.match(r'^(?:dontes|dontesek|nyitott)/[^/]+\.md$', ut) or ut.startswith('dontes/')
        alak_hiba = any(m.match(elso) for m in (_E26_HELYORZO_DEF['DT'], _E26_HELYORZO_DEF['N']))
        if mappa_hiba or alak_hiba:
            ki.append(Talalat('E26', SZINT['E26'], ut, 1,
                              'Helyőrzős döntés- vagy nyitott-tétel fájl rossz helyen: a szamkiosztas csak a '
                              '`dontesek/uj/` és a `nyitott/uj/` mappát olvassa be, ezért a tétel merge után '
                              'elveszne. Helye: `dontesek/uj/<ágnév>.md` / `nyitott/uj/<ágnév>.md`.'))
    return ki


_E26_HELYORZO_BARMELY = re.compile(r'(?<![A-Za-z0-9-])(?:DT|N|D)-F\d+[a-z]*(?![A-Za-z0-9-])')
_E26_KIHAGY = 'szamkiosztas-kihagy'
E26_MAS_PR_UZENET = ('A helyőrző egy másik nyitott PR-ban (vagy a main még ki nem osztott fájljában) is definiált, '
                     'vagy arra hivatkozol: a számkiosztás az egész repóban cseréli, ezért a hivatkozás a másik '
                     'döntés számát kapná (ha a másik PR közben merge-elt és a bot kiosztotta, frissítsd az ágat és futtasd újra a CI-t). Adj a sajátodnak új helyőrzőt (pl. a következő szabad betűt), és csak '
                     'a saját fájlodban definiált helyőrzőre hivatkozz.')


def e26_kiosztott_szamok(ref, helyorzo):
    """F244: a mar kiosztott helyorzo vegleges szamai a ref `adat/szamkiosztas_naplo.tsv` tablajabol (egyedi lista)."""
    ki = []
    for sor in _e26_git_fajl(ref, 'adat/szamkiosztas_naplo.tsv').splitlines()[1:]:
        r = sor.split('	')
        if len(r) == 4 and r[0] == helyorzo and r[1] not in ki:
            ki.append(r[1])
    return ki


def e26_kiosztott_uzenet(ref, helyorzo):
    """F244: ures, ha a helyorzot nem osztotta ki a szamkiosztas; kulonben a vegleges szam(ok) es a javito parancs."""
    szamok = e26_kiosztott_szamok(ref, helyorzo)
    if not szamok:
        return ''
    if len(szamok) == 1:
        return (' A számkiosztás ezt a helyőrzőt már kiosztotta: %s (adat/szamkiosztas_naplo.tsv). Javítás: '
                '`python eszkozok/helyorzo_atiras.py --ir`, majd commit (a hivatkozás a végleges számra íródik át).' % szamok[0])
    return (' A számkiosztás ezt a helyőrzőt többször kiosztotta (%s; adat/szamkiosztas_naplo.tsv): melyikre hivatkozol, az '
            'átíró nem dönti el; írd át kézzel a megfelelő végleges számra.' % ', '.join(szamok))


def e26_helyorzo_definiciok(ref):
    """{helyorzo} a ref fo fajljaiban es PR-onkenti fajljaiban (DT, N, D egyutt)."""
    ki = set()
    for kulcs, relut in _E26_FAJL.items():
        szoveg = _e26_git_fajl(ref, relut)
        if kulcs in _E26_UJ_MAPPA:
            szoveg += '\n' + _e26_uj_szoveg(ref, _E26_UJ_MAPPA[kulcs])
        ki.update(_e26_definiciok(szoveg, _E26_HELYORZO_DEF[kulcs]))
    return ki


# A helyorzo-keresesek kozos forrasa: refenkent (feloldott commit) egyetlen `git grep` (2026-12-22).
_E26_HELYORZO_ALAK = re.compile(r'(?:DT|N|D)-F\d+[a-z]*')
_E26_SZO = re.compile(r'[A-Za-z0-9-]+')                     # a helyorzo-hatar: ennek teljes (maximalis) futama
_E26_GREP_REKORD = re.compile(r'([^\0]*)\0(\d+)\0([^\n]*)\n?')  # `git grep -z`: ref:fajl NUL sor NUL szoveg
_E26_HASZNALAT_GYORSTAR = {}                                 # (ROOT, commit) -> {helyorzo: [(fajl, sorszam)]}


def _e26_grep_sorok(ref, kapcsolok):
    """A ref .md/.tsv fajljain futo `git grep -z` talalatai: [(fajl, sorszam, szoveg)]; ures lista, ha nincs
    talalat; None, ha a kereses elbukott (ezt a hivo nem tarolja). A `-z` NUL-lal valasztja el a fajlnevet, igy
    a nevben allo `:<szam>:` nem csuszik a szovegbe."""
    try:
        ki = subprocess.check_output(
            ['git', 'grep', '-z', '-n', '-I'] + kapcsolok + [ref, '--', '*.md', '*.tsv'],
            cwd=ROOT, stderr=subprocess.DEVNULL).decode('utf-8', errors='replace')
    except subprocess.CalledProcessError as hiba:
        return [] if hiba.returncode == 1 else None
    except OSError:
        return None
    return [(m.group(1)[len(ref) + 1:], int(m.group(2)), m.group(3)) for m in _E26_GREP_REKORD.finditer(ki)]


def _e26_grep_talalatok(rekord):
    """Egy `git grep` talalat -> [(fajl, sorszam)] a kizart fajlok, mappak es a kihagy-jeloles nelkul."""
    fajl, szam, szoveg = rekord
    szoveg = (szoveg.splitlines() or [''])[0]        # a kihagy-jeloles a sor elso (pl. U+2028 elotti) szakaszaban szamit
    if (fajl in _E26_KIZART_FAJL or _E26_KIHAGY in szoveg
            or fajl.startswith(('konkordancia/', 'generalt_proba/', 'beerkezo/'))):
        return []
    return [(fajl, szam)]


def _e26_hasznalat_index(commit):
    """{helyorzo: [(fajl, sorszam)]} a commit minden helyorzos sorabol, egy keresessel; None, ha elbukott."""
    kulcs = (ROOT, commit)
    if kulcs not in _E26_HASZNALAT_GYORSTAR:
        sorok = _e26_grep_sorok(commit, ['-F', '-e', 'DT-F', '-e', 'N-F', '-e', 'D-F'])
        if sorok is None:
            return None
        index = {}
        for rekord in sorok:
            nevek = {n for n in _E26_SZO.findall(rekord[2]) if _E26_HELYORZO_ALAK.fullmatch(n)}
            if nevek:
                talalat = _e26_grep_talalatok(rekord)
                for nev in nevek:
                    index.setdefault(nev, []).extend(talalat)
        _E26_HASZNALAT_GYORSTAR[kulcs] = index
    return _E26_HASZNALAT_GYORSTAR[kulcs]


def e26_helyorzo_hasznalat(ref, helyorzo):
    """A ref fa .md/.tsv fajljaiban hol all a helyorzo (barmilyen alakban; a KIZART fajlok, a kihagy-jeloles
    sorok es a generalt/nyers mappak nelkul): [(fajl, sorszam)]. Ez az, amit a szamkiosztas atirna."""
    try:
        commit = subprocess.check_output(
            ['git', 'rev-parse', '--verify', '-q', '%s^{commit}' % ref],
            cwd=ROOT, stderr=subprocess.DEVNULL).decode('ascii').strip()
    except (subprocess.CalledProcessError, OSError):
        return []
    if not _E26_HELYORZO_ALAK.fullmatch(helyorzo):       # mas alaku keresoszo: sajat kereses, tarolas nelkul
        minta = r'(^|[^A-Za-z0-9-])%s($|[^A-Za-z0-9-])' % re.escape(helyorzo)
        return [t for r in _e26_grep_sorok(commit, ['-E', '-e', minta]) or [] for t in _e26_grep_talalatok(r)]
    index = _e26_hasznalat_index(commit)
    return list(index.get(helyorzo, ())) if index else []


def e26_helyorzo_fajlok(ref):
    """{(fajl, helyorzo)} a ref PR-onkenti fajljaiban (dontesek/uj, nyitott/uj)."""
    ki = set()
    for kulcs, mappa in _E26_UJ_MAPPA.items():
        try:
            nevek = subprocess.check_output(['git', 'ls-tree', '-r', '--name-only', ref, '--', mappa],
                                            cwd=ROOT, stderr=subprocess.DEVNULL).decode('utf-8', errors='replace').split('\n')
        except (subprocess.CalledProcessError, OSError):
            continue
        for n in (x.strip() for x in nevek):
            if n.endswith('.md'):
                for h in _e26_definiciok(_e26_git_fajl(ref, n), _E26_HELYORZO_DEF[kulcs]):
                    ki.add((n, h))
    return ki


def e26_main_hivatkozas_erre_a_pr_re_mutat(fo_ref, head_ref, helyorzo):
    """D49 (A): a main-beli `helyorzo`-hivatkozas jogos, ha a vizsgalt PR-ra mutat. Gepi jel, mind kell:
    (1) a PR a helyorzot SAJAT `dontesek/uj/`, `nyitott/uj/` fajljaban definialja, a main-en nincs definicioja;
    (2) a main-beli hivatkozasok mind a PR agazasi pontja UTAN kerultek a main-re (ami az agazaskor
        is allt, azt a PR nem hivatkozhatta meg jogosan).
    Nem kell (es nem is vizsgaljuk), hogy a definicio vagy a hivatkozas commitja a korabbi: a valodi #820 / DT-F239a
    esetben a main-beli brief a definialo commit ELOTT hivatkozott (a gazda a tervet latta), ezert az
    idorend a jogos esetet is bukatna. Marad, ami a #904 -> #913 eset kozeli valtozata: egy arva hivatkozas, amelyet
    egy KESOBBI, azonos nevu definicio kot ki -- ezt a CI a tobbi nyitott PR helyorzoival vet ossze (`mas_prok`), es
    a ket PR kozos neve tovabbra is HIBA.
    A main-beli definicio, a masik nyitott PR helyorzoja, a definicio nelkuli hivatkozas es a vegleges szam kulon
    agon marad HIBA."""
    if not any(h == helyorzo for (_f, h) in e26_helyorzo_fajlok(head_ref)):
        return False
    if helyorzo in e26_helyorzo_definiciok(fo_ref):
        return False
    # az agazasi pont a PR sajat definicios commitjabol szamolodik (nem a fejbol): ha a PR kozben a main-t
    # beolvasztotta, a fej merge-base-e a main hegyere ugrana, a definicios commit viszont az agon marad
    try:
        def_commitok = subprocess.check_output(
            ['git', 'log', '--no-merges', '--reverse', '--format=%H', '-S' + helyorzo,
             '%s..%s' % (fo_ref, head_ref), '--', 'dontesek/uj', 'nyitott/uj'],
            cwd=ROOT, stderr=subprocess.DEVNULL).decode('utf-8').split()
        if not def_commitok:
            return False
        agazas = subprocess.check_output(['git', 'merge-base', fo_ref, def_commitok[0]], cwd=ROOT,
                                         stderr=subprocess.DEVNULL).decode('utf-8').strip()
    except (subprocess.CalledProcessError, OSError):
        return False
    return bool(agazas) and not e26_helyorzo_hasznalat(agazas, helyorzo)


def e26_helyorzo_utkozes(base_ref, head_ref, fo_ref=None, mas_prok=None):
    """F0.71: ket PR (vagy egy PR es a main ki nem osztott fajlja) nem hasznalhatja ugyanazt a helyorzot.
    `fo_ref`: a main hegye (a base-nel ujabb lehet); `mas_prok`: {pr_szam: [helyorzo, ...]} a NYITOTT tobbi PR
    uj fajljaibol (a hivo gyujti; ures/None: csak a main-t nezi). HIBA."""
    talalatok = []
    if not base_ref or not head_ref:
        return talalatok
    mas = {}                      # helyorzo -> honnan
    if fo_ref:
        base_def = e26_helyorzo_definiciok(base_ref)
        for h in e26_helyorzo_definiciok(fo_ref) - base_def:
            mas[h] = 'a main ki nem osztott fájljában'
    for pr, lista in sorted((mas_prok or {}).items(), key=lambda x: str(x[0])):
        for h in lista:
            mas.setdefault(h, 'a #%s nyitott PR-ban' % pr)
    sajat = e26_helyorzo_definiciok(head_ref)
    uj_sajat = sajat - e26_helyorzo_definiciok(base_ref)
    # a valodi 2026-11-30-i sorrend: eloszor egy arva HIVATKOZAS kerult a main-re, utana egy masik PR definialta a nevet;
    # ezert az uj definicio neve nem szerepelhet a main-en sehol (a szamkiosztas azt is atirna)
    for h in sorted(uj_sajat):
        hely = e26_helyorzo_hasznalat(fo_ref or base_ref, h)
        if hely and fo_ref and e26_main_hivatkozas_erre_a_pr_re_mutat(fo_ref, head_ref, h):
            continue
        if hely:
            talalatok.append(Talalat('E26', SZINT['E26'], hely[0][0], hely[0][1],
                                     'a(z) %s helyőrzőt a PR új definícióval veszi fel, de a main-en már áll (%d helyen, pl. itt), '
                                     'és a számkiosztás azt is átírná. %s' % (h, len(hely), E26_MAS_PR_UZENET)))
    for h in sorted(uj_sajat & set(mas)):
        talalatok.append(Talalat('E26', SZINT['E26'], '%s' % ('dontesek/uj/ vagy nyitott/uj/'), 0,
                                 'a(z) %s helyőrző %s is definiált. %s' % (h, mas[h], E26_MAS_PR_UZENET)))
    try:
        kimenet = subprocess.check_output(
            ['git', 'diff', '--unified=0', '%s..%s' % (base_ref, head_ref), '--', '*.md', '*.tsv'],
            cwd=ROOT, stderr=subprocess.DEVNULL).decode('utf-8', errors='replace')
    except (subprocess.CalledProcessError, OSError):
        return talalatok
    fajl, sorszam, jelentett = None, 0, set()
    for sor in kimenet.splitlines():
        if sor.startswith('diff --git'):
            m = re.search(r' b/(\S+)$', sor)
            fajl = m.group(1) if m else None
            if fajl and (fajl in _E26_KIZART_FAJL
                         or fajl.startswith(('konkordancia/', 'generalt_proba/', 'beerkezo/'))):
                fajl = None
            continue
        m = _E26_HUNK_FEJLEC.match(sor)
        if m:
            sorszam = int(m.group(1))
            continue
        if fajl is None or not sor.startswith('+') or sor.startswith('+++'):
            continue
        if _E26_KIHAGY not in sor:
            for m in _E26_HELYORZO_BARMELY.finditer(sor[1:]):
                h = m.group(0)
                if h not in sajat and h not in mas and (fajl, h) not in jelentett                         and not e26_helyorzo_hasznalat(fo_ref or base_ref, h):
                    jelentett.add((fajl, h))
                    talalatok.append(Talalat('E26', SZINT['E26'], fajl, sorszam,
                                             'hivatkozás a(z) %s helyőrzőre, amelynek nincs definíciója (sem ebben a PR-ban, '
                                             'sem a main-en): a számkiosztás egy későbbi, azonos nevű definícióhoz kötné. %s%s'
                                             % (h, E26_MAS_PR_UZENET, e26_kiosztott_uzenet(fo_ref or base_ref, h))))
                elif h in mas and h not in sajat and (fajl, h) not in jelentett:
                    jelentett.add((fajl, h))
                    talalatok.append(Talalat('E26', SZINT['E26'], fajl, sorszam,
                                             'hivatkozás a(z) %s helyőrzőre, amelyet csak %s definiál. %s'
                                             % (h, mas[h], E26_MAS_PR_UZENET)))
        sorszam += 1
    return talalatok


def e26_nyitott_prok_helyorzoi(sajat_pr, fo_ref='origin/main', sajat_ref=None):
    """CI-ben (GH_TOKEN, `gh`, teljes klon): a TOBBI nyitott PR uj dontes-/nyitott-fajljainak helyorzoi.
    Visszaad: ({pr_szam: [helyorzo]}, hiba_szoveg_vagy_None). A token a CI sajat tokenje (nem kerul a repoba)."""
    import json
    try:
        lista = json.loads(subprocess.check_output(
            ['gh', 'pr', 'list', '--state', 'open', '--limit', '200', '--json', 'number'],
            cwd=ROOT, stderr=subprocess.STDOUT).decode('utf-8'))
    except (subprocess.CalledProcessError, OSError, ValueError) as e:
        return {}, 'a nyitott PR-ok listája nem kérhető le (%s)' % str(e)[:200]
    ki = {}
    for p in lista:
        n = p.get('number')
        if str(n) == str(sajat_pr):
            continue
        ref = 'refs/e26/pr%s' % n
        try:
            subprocess.check_output(['git', 'fetch', '-q', 'origin', '+refs/pull/%s/head:%s' % (n, ref)],
                                    cwd=ROOT, stderr=subprocess.STDOUT)
        except (subprocess.CalledProcessError, OSError) as e:
            return {}, 'a #%s PR feje nem tölthető le (%s)' % (n, str(e)[:200])
        defek = e26_helyorzo_definiciok(ref)
        try:    # csak a PR SAJAT definicioi: ami mar a main-en (a PR agazasakor) is allt, nem az o dolga
            alap = subprocess.check_output(['git', 'merge-base', fo_ref or 'origin/main', ref], cwd=ROOT,
                                           stderr=subprocess.DEVNULL).decode('utf-8').strip()
        except (subprocess.CalledProcessError, OSError):
            alap = None
        if alap:
            defek -= e26_helyorzo_definiciok(alap)
        if sajat_ref:   # egymasra epulo PR-ok: ami a sajat fejben is ugyanabban a fajlban all, az nem idegen
            sajat_parok = e26_helyorzo_fajlok(sajat_ref)
            reszek = {h for (f, h) in e26_helyorzo_fajlok(ref) if (f, h) not in sajat_parok}
            defek &= reszek
        if defek:
            ki[n] = sorted(defek)
    return ki, None


def e26_vegleges_szam_agon(base_ref, head_ref, commit_uzenet='', esemeny='', fo_ref=None, mas_prok=None):
    talalatok = []
    if not base_ref or not head_ref or esemeny == 'push':
        return talalatok
    talalatok.extend(e26_helyorzo_utkozes(base_ref, head_ref, fo_ref, mas_prok))   # a szandekos jeloles ezt nem oldja
    if E26_SZANDEKOS.search(commit_uzenet or ''):
        return talalatok

    def hiba(fajl, sor, reszlet):
        talalatok.append(Talalat('E26', SZINT['E26'], fajl, sor, '%s %s' % (reszlet, E26_UZENET)))

    def szoveg_ref(ref, kulcs):
        sz = _e26_git_fajl(ref, _E26_FAJL[kulcs])
        if kulcs in _E26_UJ_MAPPA:      # a PR-onkenti fajlok is a fo fajl reszei
            sz += '\n' + _e26_uj_szoveg(ref, _E26_UJ_MAPPA[kulcs])
        return sz

    legnagyobb = {}
    befesult = _e26_befesult_main(fo_ref, head_ref)
    for kulcs, relut in _E26_FAJL.items():
        base_sz = szoveg_ref(base_ref, kulcs)
        head_sz = szoveg_ref(head_ref, kulcs)
        base_def = set(_e26_definiciok(base_sz, _E26_VEGLEGES_DEF[kulcs]))
        head_def = _e26_definiciok(head_sz, _E26_VEGLEGES_DEF[kulcs])
        for ref in befesult:
            main_sz = szoveg_ref(ref, kulcs)
            main_def = _e26_definiciok(main_sz, _E26_VEGLEGES_DEF[kulcs])
            # a mainrol jott, ha a fejben nem all tobbszor, mint a befesult mainben (a melle kezzel irt masodik sor HIBA)
            base_def |= {az for az in main_def if head_def.count(az) <= main_def.count(az)}
            base_sz += '\n' + main_sz
        if kulcs == 'N':        # F0.72: az archivalt lezart tetelek szamai a legnagyobb szam szamitasakor is szamitanak
            for ref in [base_ref] + befesult:
                base_sz += '\n' + _e26_git_fajl(ref, 'archivum/NYITOTT_FELADATOK_lezart.md')
        for az in head_def:
            if az not in base_def:
                hiba(relut, 0, 'új végleges azonosító: %s.' % az)
                base_def.add(az)
        helyorzok = _e26_definiciok(head_sz, _E26_HELYORZO_DEF[kulcs])
        for az in sorted({h for h in helyorzok if helyorzok.count(h) > 1}):
            hiba(relut, 0, 'a helyőrző kétszer definiált: %s.' % az)
        if kulcs == 'DT':
            szamok = [int(x) for x in re.findall(r'\bDT(\d+)\b', base_sz)]
        elif kulcs == 'N':
            szamok = [int(x) for x in re.findall(r'\bN(\d{1,3})\b', base_sz)]
        else:
            szamok = []
        legnagyobb[kulcs] = max(szamok) if szamok else 0

    talalatok.extend(_e26_rossz_helyu_helyorzo_fajlok(base_ref, head_ref))
    try:
        kimenet = subprocess.check_output(
            ['git', 'diff', '--unified=0', '%s..%s' % (base_ref, head_ref), '--', '*.md', '*.tsv'],
            cwd=ROOT, stderr=subprocess.DEVNULL).decode('utf-8', errors='replace')
    except (subprocess.CalledProcessError, OSError):
        return talalatok
    fajl = None
    sorszam = 0
    jelentett = set()
    for sor in kimenet.splitlines():
        if sor.startswith('diff --git'):
            m = re.search(r' b/(\S+)$', sor)
            fajl = m.group(1) if m else None
            if fajl and (fajl in _E26_KIZART_FAJL
                         or fajl.startswith(('konkordancia/', 'generalt_proba/', 'beerkezo/'))):
                fajl = None
            continue
        m = _E26_HUNK_FEJLEC.match(sor)
        if m:
            sorszam = int(m.group(1))
            continue
        if fajl is None or not sor.startswith('+') or sor.startswith('+++'):
            continue
        szoveg = sor[1:]
        for m in _E26_ERVENYTELEN_HELYORZO.finditer(szoveg):
            if ('H', m.group(0)) not in jelentett:
                jelentett.add(('H', m.group(0)))
                hiba(fajl, sorszam, 'érvénytelen helyőrző-alak: %s (betű után nem állhat szám; a számkiosztás nem ismeri fel).' % m.group(0))
        for m in _E26_DT_HIVATKOZAS.finditer(szoveg):
            if int(m.group(1)) > legnagyobb['DT'] and ('DT', m.group(0)) not in jelentett:
                jelentett.add(('DT', m.group(0)))
                hiba(fajl, sorszam, 'a %s szám a main-en még nem létezik.' % m.group(0))
        if fajl.endswith('.md'):
            for m in _E26_N_HIVATKOZAS.finditer(szoveg):
                if int(m.group(1)) > legnagyobb['N'] and ('N', m.group(0)) not in jelentett:
                    jelentett.add(('N', m.group(0)))
                    hiba(fajl, sorszam, 'a %s szám a main-en még nem létezik.' % m.group(0))
        sorszam += 1
    return talalatok


SZABALYOK_FUGGVENYEI = {
    'E2': e2_ellenorizve_proveniencia,
    'E3': e3_proveniencia_mezo_ures_vagy_ellenorizve,
    'E4': e4_teljes_scan_naplo_es_dontes,
    'E6': e6_tematikus_forras_es_tabla,
    'E7': e7_bekerult_de_nincs_tablaban,
    'E8': e8_igehely_format,
    'E9': e9_angol_sense,
    'E10': e10_spirit_lelek,
    'E11': e11_cremer_nidntte_nidotte,
    'E12': e12_proveniencia_prozaban,
    'E13': e13_kiejtes_hianya,
    'E14': e14_jelentes_szoveg_angol,
    'E15': e15_szpa_idezet_hossz,
    'E19': e19_szotari_forditas_hiany,
    'E20': e20_kotelezo_szakaszok,
    'E25': e25_dontes_atvezetes,
}


# ---------------------------------------------------------------------------
# E27 -- hivatkozas-ellenorzes (F40_HIVATKOZAS_ELLENORZES_BRIEF.md)
# ---------------------------------------------------------------------------
# A brief munkaneve E25 volt (H5), de az E25 (dontes-atvezetes) es az E26
# (veglegesszam az agon) mar foglalt, az E17/E18/E19-et is mas szabaly viszi;
# a kovetkezo szabad szam az E27 (eltérés a briefhez képest, jelezve).
#
# A: a FELADATOK.md / NYITOTT_FELADATOK.md backtickes utvonalai leteznek-e;
# B: a `claude/...` agnevek leteznek-e a tavoli repoban (egy ls-remote);
# C: a 7-40 jegyu hexa commit-azonositok leteznek-e;
# D: a *_BRIEF.md fejlec `olvas` mezojenek utvonalai leteznek-e (csak az
#    utvonalak; a fejlec ervenyessege az E18-e, DT-F40b);
# E: a PR altal torolt/atnevezett fajl megmaradt-e hivatkozaskent.
# Hatokor (DT-F40a): a FELADATOK.md generalt blokkjanak nyitott soran a
# hianyzo fajl/commit mindig HIBA, az ag csak FIGYELMEZTETES; az `olvas`
# hianyzo fajlja HIBA, kiveve ha lezart a brief, vagy barmely nem lezart
# feladat `ir`-je fedi (DT-F40c: FIGYELMEZTETES); a Kesz szakasz fajlhianya FIGYELMEZTETES; minden egyeb a
# diff altal hozzaadott/modositott sorokra vonatkozik (D8: a regi, a PR altal
# nem erintett talalat csak JELENTES); az E-ellenorzes a PR sajat hibaja,
# ezert mindig HIBA. A szabaly FAJLSZINTU (a futtat.py nem
# leminositi), mert a diff-hatokort maga kezeli.

E27_KOVETO_FAJLOK = ('FELADATOK.md', 'NYITOTT_FELADATOK.md')
# a "Kesz"/"Lezarva" szakaszok: ott az ag/fajl hianya normalis (H2)
E27_KESZ_CIMSOROK = ('kész', 'lezárva', 'korábbi, szám nélküli lezárt')
E27_UTVONAL_VEG = ('.md', '.tsv', '.py', '.json', '.yml')
E27_UTVONAL_KARAKTER = re.compile(r'^[A-Za-z0-9_./-]+$')
E27_BACKTICK = re.compile(r'`([^`\n]+)`')
E27_AG = re.compile(r'(?<![A-Za-z0-9_./-])claude/[A-Za-z0-9._/-]*[A-Za-z0-9_]')
E27_HEXA = re.compile(r'(?<![A-Za-z0-9_./-])[0-9a-f]{7,40}(?![A-Za-z0-9_])')
E27_CSAK_CHATBEN = 'csak chatben'
# DT-F09h: szűk kivétel -- a gitignore-olt `konkordancia/_nyers/` alatti hivatkozás csak akkor engedett, ha
# ugyanabban a sorban ott a jelölő (a hivatkozott fájl opcionális, a kód hiányában is működik). Általános
# `_nyers/` kivétel nincs: a jelöletlen hivatkozás továbbra is HIBA.
E27_OPCIONALIS_NYERS_ELOTAG = 'konkordancia/_nyers/'
E27_OPCIONALIS_JELOLO = '(opcionális, DT-F09h)'
E27_KIZART_KONYVTAR = ('.git', 'beerkezo', 'node_modules', 'konkordancia', '__pycache__')


def _e27_sorok(szoveg):
    """CRLF-tűrő sorbontás (a git is csak a sorvégeknél bont)."""
    sorok = re.split(r'\r\n|\n|\r', szoveg)
    if sorok and sorok[-1] == '':
        sorok.pop()
    return sorok


def _e27_olvas(relut):
    try:
        with open(os.path.join(ROOT, *relut.split('/')), 'rb') as f:
            return f.read().decode('utf-8', errors='replace')
    except OSError:
        return None


def _e27_tavoli_agak():
    """A tavoli `origin` againak halmaza, vagy None, ha nem eleheto
    (token/halozat hiany): ilyenkor a B-ellenorzes nem dont, csak jelez."""
    try:
        kimenet = subprocess.check_output(
            ['git', 'ls-remote', '--heads', 'origin'],
            cwd=ROOT, stderr=subprocess.DEVNULL, timeout=60).decode('utf-8', errors='replace')
    except (subprocess.CalledProcessError, OSError, subprocess.TimeoutExpired):
        return None
    agak = set()
    for sor in kimenet.splitlines():
        resz = sor.split('\t')
        if len(resz) == 2 and resz[1].startswith('refs/heads/'):
            agak.add(resz[1][len('refs/heads/'):])
    return agak


def _e27_commit_van(az):
    try:
        subprocess.check_output(
            ['git', 'cat-file', '-e', '%s^{commit}' % az],
            cwd=ROOT, stderr=subprocess.DEVNULL)
        return True
    except (subprocess.CalledProcessError, OSError):
        return False


def _e27_diff_statusz(base_ref, head_ref):
    """{regi_ut: 'D' | 'R'} a torolt es atnevezett fajlokra."""
    try:
        kimenet = subprocess.check_output(
            ['git', 'diff', '--name-status', '-M', '%s..%s' % (base_ref, head_ref)],
            cwd=ROOT, stderr=subprocess.DEVNULL).decode('utf-8', errors='replace')
    except (subprocess.CalledProcessError, OSError):
        return {}
    ki = {}
    for sor in kimenet.splitlines():
        resz = sor.split('\t')
        if len(resz) >= 2 and resz[0][:1] in ('D', 'R'):
            ki[resz[1]] = resz[0][:1]
    return ki


def _e27_hozzaadott_sorok(base_ref, head_ref, relut):
    from kozos import git_diff_hozzaadott_sorok
    return git_diff_hozzaadott_sorok(base_ref, head_ref, relut)


def _e27_utvonal_jelolt(szoveg):
    """A backtickes szovegbol a fajlutvonal (horgony nelkul), vagy None."""
    s = szoveg.strip().split('#')[0]
    if not s or s.startswith('/') or not E27_UTVONAL_KARAKTER.match(s):
        return None
    if '/' not in s and not s.endswith(E27_UTVONAL_VEG):
        return None
    if s.startswith('claude/'):
        return None  # agnev: a B-ellenorzes dolga
    if '/' in s and not s.endswith('/') and not s.endswith(E27_UTVONAL_VEG):
        # kiterjesztes nelkuli `a/b` (pl. szervezet/repo, tort): csak akkor
        # fajlutvonal, ha az elso szakasza letezo repo-beli bejegyzes
        if not os.path.exists(os.path.join(ROOT, s.split('/')[0])):
            return None
    if s.startswith(('./', '../', 'http')) or '//' in s:
        return None
    return s


_E27_ALAPNEVEK = {}


def _e27_alapnevek():
    """A repo fajljainak alapnev-halmaza (git ls-files, tartalekkent os.walk):
    a konyvtar nelkuli `ellenoriz.py` alakú rovid hivatkozas akkor jo, ha
    van ilyen nevu fajl a repoban (a kovetkezo/feladatok szovegei igy irnak)."""
    kulcs = ROOT
    if kulcs in _E27_ALAPNEVEK:
        return _E27_ALAPNEVEK[kulcs]
    nevek = set()
    try:
        kimenet = subprocess.check_output(
            ['git', 'ls-files'], cwd=ROOT, stderr=subprocess.DEVNULL).decode('utf-8', errors='replace')
        for sor in kimenet.splitlines():
            nevek.add(sor.rsplit('/', 1)[-1])
    except (subprocess.CalledProcessError, OSError):
        pass
    if not nevek:
        for _gy, mappak, fajlok in os.walk(ROOT):
            mappak[:] = [m for m in mappak if not m.startswith('.')]
            nevek.update(fajlok)
    _E27_ALAPNEVEK[kulcs] = nevek
    return nevek


def _e27_opcionalis_nyers(relut, sor):
    """True, ha a hivatkozás a gitignore-olt `_nyers/` alá mutat, és a sor jelöli az opcionalitást (DT-F09h)."""
    return relut.startswith(E27_OPCIONALIS_NYERS_ELOTAG) and E27_OPCIONALIS_JELOLO in sor


# A számkiosztás az utolsó kis fájlt is törli, a git üres könyvtárat nem tart: a két
# gyűjtőkönyvtár ezért akkor is létezőnek számít, ha épp nincs benne fájl.
E27_GYUJTO_KONYVTARAK = ('dontesek/uj', 'nyitott/uj')


def _e27_van_ut(relut):
    if relut.rstrip('/') in E27_GYUJTO_KONYVTARAK:
        return True
    teljes =os.path.join(ROOT, *relut.rstrip('/').split('/'))
    if relut.endswith('/'):
        return os.path.isdir(teljes)
    if os.path.exists(teljes):
        return True
    if '/' not in relut:
        return relut in _e27_alapnevek()
    return False


def _e27_szakasz_kesz(cimsor):
    c = cimsor.lstrip('#').strip().lower()
    return any(c.startswith(k) for k in E27_KESZ_CIMSOROK)


def _e27_fejlec_mezo(szoveg, kulcs):
    """A brief YAML-fejlecenek `kulcs` mezoje: lista (a skalar egyelemu lista),
    vagy [] ha nincs fejlec / nincs mezo / a mezo hibas. DT-F40b: a fejlec
    ervenyessegenek ellenorzese (lezaras, lista-ertek) az E18-e, ez a
    fuggveny nem jelez, csak olvas."""
    sorok = _e27_sorok(szoveg)
    if not sorok or sorok[0].strip() != '---':
        return []
    veg = None
    for i in range(1, len(sorok)):
        if sorok[i].strip() == '---':
            veg = i
            break
    if veg is None:
        return []
    minta = re.compile(r'^%s:\s*(.*)$' % re.escape(kulcs))
    for i in range(1, veg):
        m = minta.match(sorok[i])
        if not m:
            continue
        ertek = m.group(1).strip()
        if ertek.startswith('['):
            if not ertek.endswith(']'):
                return []
            elemek = [e.strip().strip("'\"") for e in ertek[1:-1].split(',')]
            return [e for e in elemek if e]
        if ertek == '':
            elemek = []
            j = i + 1
            while j < veg and re.match(r'^\s+-\s+', sorok[j]):
                elemek.append(re.sub(r'^\s+-\s+', '', sorok[j]).strip().strip("'\""))
                j += 1
            return elemek
        return [ertek.strip("'\"")]
    return []


def _e27_mezo_sorszam(szoveg, kulcs):
    """A `kulcs:` mezo 1-alapu sorszama a fejlecben (0, ha nincs)."""
    sorok = _e27_sorok(szoveg)
    for i, sor in enumerate(sorok[1:], start=2):
        if sor.strip() == '---':
            break
        if sor.startswith(kulcs + ':'):
            return i
    return 0


def _e27_briefek():
    ki = []
    for gyoker, mappak, fajlok in os.walk(ROOT):
        mappak[:] = [m for m in mappak if m not in E27_KIZART_KONYVTAR and not m.startswith('.')]
        for f in fajlok:
            if f.endswith('_BRIEF.md'):
                ki.append(os.path.relpath(os.path.join(gyoker, f), ROOT).replace(os.sep, '/'))
    return sorted(ki)


def _e27_brief_terkep():
    """{feladatszam: {'brief': relut, 'ir': [...], 'fugg': [...]}} a briefek
    fejleceibol (a generalt blokk sorainak forras-brief nevezesehez es a
    nem lezart feladatok `ir` mezo szerinti lefedettsegehez (DT-F40c))."""
    terkep = {}
    for relut in _e27_briefek():
        szoveg = _e27_olvas(relut)
        if szoveg is None:
            continue
        szam = _e27_fejlec_mezo(szoveg, 'feladat')
        if not szam or not szam[0].isdigit():
            continue
        terkep[int(szam[0])] = {
            'brief': relut,
            'ir': _e27_fejlec_mezo(szoveg, 'ir'),
            'allapot': (_e27_fejlec_mezo(szoveg, 'allapot') or [''])[0],
            'fugg': [int(x) for x in _e27_fejlec_mezo(szoveg, 'fugg') if x.strip().isdigit()],
        }
    return terkep


def _e27_ir_fedi(ir_lista, ut):
    """Az `ir` mezo valamelyik eleme fedi-e az utat: azonos, konyvtar-elotag
    (`naplok/`), vagy joker-minta (`naplok/F40_*`)."""
    import fnmatch
    for e in ir_lista:
        e = e.split('#')[0].strip()
        if not e:
            continue
        if e == ut or (e.endswith('/') and ut.startswith(e)) or fnmatch.fnmatch(ut, e):
            return True
    return False


def _e27_elo_iro(terkep, ut):
    """Az elso nem lezart feladat briefje, amelynek `ir` mezoje fedi az utat, vagy None.

    DT-F40c (b): barmely nem lezart feladat `ir`-je fedhet (nem csak a `fugg`-beliek);
    az `olvas`-ag es (F156.2) a generalt blokk nyitott sorai kozosen hasznaljak."""
    for a in terkep.values():
        if a['allapot'] != 'lezarva' and _e27_ir_fedi(a['ir'], ut):
            return a['brief']
    return None


E27_GENERALT_KEZDET = re.compile(r'<!--\s*GENERÁLT-KEZDET:.*?--cel\s+(\w+)')
E27_GENERALT_VEGE = re.compile(r'<!--\s*GENERÁLT-VÉGE:')
E27_SORSZAM = re.compile(r'^\|\s*(\d+)\s*\|')


def e27_hivatkozas(base_ref=None, head_ref=None, esemeny=''):
    talalatok = []
    hozzaadott_cache = {}

    def jelez(alap, relut, sor, reszlet, kozvetlen=False):
        sz = alap
        if not kozvetlen and not (base_ref and head_ref):
            # diff nelkul (kezi futas, --teljes) nem allapithato meg, mi a PR
            # sajat hibaja: csak JELENTES (mint a D8 elotti teljes mod)
            sz = 'JELENTES'
        elif not kozvetlen and sor:
            if relut not in hozzaadott_cache:
                hozzaadott_cache[relut] = _e27_hozzaadott_sorok(base_ref, head_ref, relut)
            h = hozzaadott_cache[relut]
            if h is not None and sor not in h:
                sz = 'JELENTES'
        talalatok.append(Talalat('E27', sz, relut, sor, reszlet))

    torolt = _e27_diff_statusz(base_ref, head_ref) if (base_ref and head_ref) else {}
    agak = None
    agak_lekerve = False
    terkep = None

    # a PR-onkenti nyitott-tetel-fajlok (nyitott/uj/*.md) is koveto fajlok
    uj_nyitott = tuple(_szamkiosztas_modul().DN.uj_fajlok(ROOT, 'nyitott/uj'))
    for relut in E27_KOVETO_FAJLOK + uj_nyitott:
        szoveg = _e27_olvas(relut)
        if szoveg is None:
            continue
        kesz = False
        generalt_nyitott = False   # DT-F40a (a): a FELADATOK.md generalt blokkjanak nyitott sorai
        for sorszam, sor in enumerate(_e27_sorok(szoveg), start=1):
            if sor.startswith('#'):
                kesz = _e27_szakasz_kesz(sor)
            mk = E27_GENERALT_KEZDET.search(sor)
            if mk:
                generalt_nyitott = (relut == 'FELADATOK.md' and mk.group(1) != 'kesz')
            elif E27_GENERALT_VEGE.search(sor):
                generalt_nyitott = False
            nyitott_sor = generalt_nyitott and not kesz
            forras = ''
            if nyitott_sor:
                ms = E27_SORSZAM.match(sor)
                if terkep is None:
                    terkep = _e27_brief_terkep()
                if ms and int(ms.group(1)) in terkep:
                    forras = (' A sor a generált blokkban áll; a javítás a forrás-briefben történik: `%s`.'
                              % terkep[int(ms.group(1))]['brief'])
                else:
                    forras = (' A sor a generált blokkban áll; a javítás a forrás-briefben történik '
                              '(a sor száma nem azonosít briefet).')
            csak_chatben = E27_CSAK_CHATBEN in sor
            latott = set()
            for m in E27_BACKTICK.finditer(sor):
                ut = _e27_utvonal_jelolt(m.group(1))
                if ut is None or ut in latott:
                    continue
                latott.add(ut)
                if ut in torolt:
                    st = 'törölve' if torolt[ut] == 'D' else 'átnevezve'
                    jelez('HIBA', relut, sorszam,
                          'a hivatkozott `%s` a PR-ban %s; frissítsd a mutatót ugyanabban a commitban.' % (ut, st),
                          kozvetlen=True)
                elif not csak_chatben and not _e27_opcionalis_nyers(ut, sor) and not _e27_van_ut(ut):
                    uzenet = 'a hivatkozott fájl/könyvtár nem létezik: `%s`.' % ut
                    elo = _e27_elo_iro(terkep, ut) if nyitott_sor else None
                    if elo:              # F156.2: mint az `olvas`-ag (DT-F40c (b)), egy nem lezart feladat irja
                        jelez('FIGYELMEZTETES', relut, sorszam,
                              'a hivatkozott fájl/könyvtár még nem létezik: `%s` (egy nem lezárt feladat '
                              'állítja elő: `%s`).' % (ut, elo), kozvetlen=True)
                    elif nyitott_sor:    # DT-F40a (a): mindig HIBA, diff-hatokor nelkul
                        jelez('HIBA', relut, sorszam, uzenet + forras, kozvetlen=True)
                    elif kesz:           # DT-F40a (c) / H2: figyelmeztetes
                        jelez('FIGYELMEZTETES', relut, sorszam,
                              uzenet + ' (lezárt szakasz)', kozvetlen=(relut == 'FELADATOK.md'))
                    else:                # DT-F40a (d): diff-hatokoru
                        jelez('HIBA', relut, sorszam, uzenet)
            for m in E27_AG.finditer(sor):
                if not agak_lekerve:
                    agak = _e27_tavoli_agak()
                    agak_lekerve = True
                    if agak is None:
                        jelez('FIGYELMEZTETES', relut, 0,
                              'a távoli ágak nem kérdezhetők le (git ls-remote), a B-ellenőrzés kimarad.',
                              kozvetlen=True)
                if agak is None:
                    break
                ag = m.group(0)
                if ag not in agak:
                    uzenet = 'a hivatkozott ág nem létezik a távoli repóban: `%s`' % ag
                    if nyitott_sor:      # DT-F40a (a): a tervezett (meg nem letezo) ag ervenyes
                        jelez('FIGYELMEZTETES', relut, sorszam,
                              uzenet + ' (nyitott sor: a tervezett ág érvényes).' + forras, kozvetlen=True)
                    elif kesz:
                        jelez('FIGYELMEZTETES', relut, sorszam,
                              uzenet + ' (lezárt szakasz: merge után törölt ág normális).')
                    else:
                        jelez('HIBA', relut, sorszam, uzenet + '.')
            for m in E27_HEXA.finditer(sor):
                az = m.group(0)
                if not (re.search(r'\d', az) and re.search(r'[a-f]', az)):
                    continue
                if not _e27_commit_van(az):
                    uzenet = 'a hivatkozott commit nem létezik: `%s`.' % az
                    if nyitott_sor:      # DT-F40a (a): mindig HIBA
                        jelez('HIBA', relut, sorszam, uzenet + forras, kozvetlen=True)
                    else:
                        jelez('FIGYELMEZTETES', relut, sorszam, uzenet)

    # D: csak az `olvas` mezo utvonalai (DT-F40b: a fejlec-ervenyesseg az E18-e)
    if terkep is None:
        terkep = _e27_brief_terkep()
    brief_szam = {adat['brief']: szam for szam, adat in terkep.items()}
    for relut in _e27_briefek():
        szoveg = _e27_olvas(relut)
        if szoveg is None:
            continue
        sor = _e27_mezo_sorszam(szoveg, 'olvas')
        szam = brief_szam.get(relut)
        lezart = ((_e27_fejlec_mezo(szoveg, 'allapot') or [''])[0] == 'lezarva')
        for elem in _e27_fejlec_mezo(szoveg, 'olvas'):
            ut = elem.split('#')[0].strip()
            if not ut or any(c in ut for c in '*<>{} ') or ut.startswith(('http', '/')):
                continue
            if ut in torolt:
                st = 'törölve' if torolt[ut] == 'D' else 'átnevezve'
                jelez('HIBA', relut, sor,
                      'az `olvas` mezőben hivatkozott `%s` a PR-ban %s; frissítsd a mutatót ugyanabban a commitban.' % (ut, st),
                      kozvetlen=True)
            elif not _e27_van_ut(ut):
                if lezart:   # DT-F40c (a): lezart brief bemenete szandekosan eltunhet
                    jelez('FIGYELMEZTETES', relut, sor,
                          'az `olvas` mezőben hivatkozott fájl nem létezik: `%s` (lezárt feladat: a bemenet szándékosan eltűnhetett).' % ut,
                          kozvetlen=True)
                    continue
                elo = _e27_elo_iro(terkep, ut)
                if elo:
                    jelez('FIGYELMEZTETES', relut, sor,
                          'az `olvas` mezőben hivatkozott fájl még nem létezik: `%s` (egy nem lezárt feladat állítja elő: `%s`).'
                          % (ut, elo), kozvetlen=True)
                else:   # DT-F40a (b) / DT-F40c (b): HIBA
                    jelez('HIBA', relut, sor,
                          'az `olvas` mezőben hivatkozott fájl nem létezik: `%s`, és egyetlen nem lezárt feladat `ir` mezője sem fedi.' % ut,
                          kozvetlen=True)
    return talalatok


# ---------------------------------------------------------------------------
# A generált lapok listája (E28, E29) -- F116, F217
# ---------------------------------------------------------------------------
# F217: a lista a generált nézetek jegyzékéből származik (`adat/generalt_nezetek.tsv`, G01: az ID-halmaz a
# `generalt_nezetek.aktiv_lapok()`); a korábbi külön engedélyezőlista kivezetve, a jegyzék kapuja tiltja.
# A lapot a `generalt_nezetek.lexikon_general()` generálja: az egyetlen belépési pont a lapgenerátorhoz.

E28_LISTA = 'adat/generalt_nezetek.tsv'
E28_MELYSEGEK = ('apparatus', 'olvasoi')
# F217: a PR-ban és a main nem gépi commitjában a generált nézet a main-en frissül (az Action írja), ezért a
# commitolt és az újragenerált nézet eltérése JELENTES; a gépi commit futásában (a végállapot) HIBA. A kiadott
# lap őrzése (E28 (4)) mindig HIBA.
GENERALT_SZIGOR_VALTOZO = 'PARDES_GENERALT_SZIGOR'


def generalt_szint():
    return 'HIBA' if os.environ.get(GENERALT_SZIGOR_VALTOZO, '').strip() == '1' else 'JELENTES'


def _generalt_nezetek_modul():
    """A generalt_nezetek modul (a kód mellől, nem a -- tesztben átállított -- ROOT-ból)."""
    eszkozok = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if eszkozok not in sys.path:
        sys.path.insert(0, eszkozok)
    import generalt_nezetek
    return generalt_nezetek


def _migralt_lista():
    """[(fajl_sorszam, {id, fajl, cel, melyseg}), ...] -- a jegyzék G01-sorának lapjai (a nem befagyasztott,
    forrással és commitolt lappal bíró motívumok); jegyzék nélkül üres."""
    G = _generalt_nezetek_modul()
    if not os.path.exists(os.path.join(ROOT, *G.JEGYZEK.split('/'))):
        return []
    sorszam = next((n for n, d in G.jegyzek(ROOT) if d.get('id') == G.LAP_SOR), 0)
    minta = G.sor(G.LAP_SOR, ROOT)['utvonal']
    return [(sorszam, {'id': azon, 'fajl': minta.replace('<ID>', azon), 'cel': 'lexikon', 'melyseg': 'apparatus'})
            for azon in G.aktiv_lapok(ROOT)]


def _e29_lista():
    """Az E29 hatóköre (F217): a forrásból generált lapok a befagyasztottakkal együtt (`generalt_nezetek.migralt_lapok`,
    a korábbi lista öt lapja); a befagyasztott lap kimenete is kiadható kimenet."""
    G = _generalt_nezetek_modul()
    if not os.path.exists(os.path.join(ROOT, *G.JEGYZEK.split('/'))):
        return []
    sorszam = next((n for n, d in G.jegyzek(ROOT) if d.get('id') == G.LAP_SOR), 0)
    minta = G.sor(G.LAP_SOR, ROOT)['utvonal']
    return [(sorszam, {'id': azon, 'fajl': minta.replace('<ID>', azon), 'cel': 'lexikon', 'melyseg': 'apparatus'})
            for azon in G.migralt_lapok(ROOT)]


def _befagyasztott_idk():
    """F212 (a befagyasztási döntés): a befagyasztott lapok (`adat/lap_befagyasztas.tsv`, az `eszkozok/lap_befagyasztas.py`
    olvasójával; a tesztben átállított ROOT alól)."""
    eszkozok = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if eszkozok not in sys.path:
        sys.path.insert(0, eszkozok)
    import lap_befagyasztas
    return lap_befagyasztas.befagyasztott_idk(os.path.join(ROOT, 'adat', 'lap_befagyasztas.tsv'))


E28_CSAK_VALTOZO = 'PARDES_E28_CSAK'


def e28_csak_szures():
    """F188 T4: a migrált nézetek szűkítése helyi futásban (a független ellenőr diétája): a `PARDES_E28_CSAK`
    környezeti változó vesszős ID-listája, vagy None (nincs szűkítés). A GitHub-futásban (`GITHUB_ACTIONS`) a
    változót figyelmen kívül hagyja: a CI-ben mindig a teljes E28 fut."""
    if os.environ.get('GITHUB_ACTIONS'):
        return None
    nyers = os.environ.get(E28_CSAK_VALTOZO, '').strip()
    if not nyers:
        return None
    return {x.strip() for x in nyers.split(',') if x.strip()}


def _lf(szoveg):
    return szoveg.replace('\r\n', '\n')


# --------------------------------------------------------------------------
# E28 -- a generált nézet bájtra egyezik az adat- és forrásrétegből újragenerálttal
# --------------------------------------------------------------------------

# A meglévő három marker-blokkos cél (general.py ELESITHETO: naplo, index, nyitott).
E28_MARKER_CELOK = (
    ('naplo', 'motivumlog/PaRDeS_motivumok.md'),
    ('index', 'Lezart_tematikus_tanulmanyok_index.md'),
    ('nyitott', 'NYITOTT_FELADATOK.md'),
)
# A szabály akkor fut PR-en, ha a változott fájlok között van ezek valamelyike
# (fnmatch; a `*` a `/`-t is fedi), vagy a hatókör valamely generált fájlja.
E28_INDITO_MINTAK = (
    'adat/*.tsv', 'motivumok/*.md', 'eszkozok/*general*.py',
    'sablonok/9_*.md', E28_LISTA,
)
# A futtat.py jelentése ezeket az egy-soros megjegyzéseket írja az E28 alá
# (pl. "E28: 0 migrált nézet"); minden futás elején újra épül.
E28_JEGYZETEK = []

_E28_TS = re.compile(r'GENERÁLT[^\n]*?\bts=(\d{4}-\d{2}-\d{2})')


def _e28_indul(fajlok):
    if '__TELJES__' in fajlok:
        return True
    import fnmatch
    hatokor = {f for _, f in E28_MARKER_CELOK}
    hatokor.update(d['fajl'].strip() for _, d in _migralt_lista())
    for f in fajlok:
        f = f.replace('\\', '/')
        if f in hatokor or any(fnmatch.fnmatch(f, m) for m in E28_INDITO_MINTAK):
            return True
    return False


def _e28_commitolt(relut):
    """A fájl commitolt (HEAD-beli) blobja, a `git show` nyers bájtjaiból UTF-8-cal
    dekódolva, sorvég-konverzió NÉLKÜL: az összevetés bájtra megy, a sorvégnek is
    egyeznie kell (CI-terv 1. szakasz 3. pont). Ha a git nem érhető el vagy a fájl
    nincs a HEAD-ben (helyi, nem commitolt futás), a munkafa-fájl a tartalék: ott a
    sorvég LF-re normalizált (a core.autocrlf miatt), ezért az nem blob-összevetés,
    és a jelentés megjegyzése jelzi; None, ha a fájl az sincs."""
    try:
        nyers = subprocess.run(['git', 'show', 'HEAD:' + relut], cwd=ROOT,
                               capture_output=True, check=True).stdout
        return nyers.decode('utf-8')
    except (subprocess.CalledProcessError, OSError):
        try:
            with open(os.path.join(ROOT, *relut.split('/')), 'rb') as f:
                nyers = f.read()
        except OSError:
            return None
    jegyzet = ('E28: tartalék, nem blob-összevetés (a HEAD-ben nincs meg a fájl vagy a git nem '
               'érhető el): munkafa-fájl, LF-re normalizálva: %s' % relut)
    if jegyzet not in E28_JEGYZETEK:
        E28_JEGYZETEK.append(jegyzet)
    return _lf(nyers.decode('utf-8'))


def _general_modul():
    """A general.py modul (a kód mellől, nem a -- tesztben átállított -- ROOT-ból)."""
    eszkozok = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if eszkozok not in sys.path:
        sys.path.insert(0, eszkozok)
    import general
    return general


def _e28_general_futtat(cel, azonosito, datum, kimenet):
    """A lap generálása a repón kívüli `kimenet` könyvtárba, az egyetlen belépési ponton át
    (`generalt_nezetek.lexikon_general`, F217); (kilépési kód, kimenet-részlet). A `cel` ma mindig `lexikon`."""
    return _generalt_nezetek_modul().lexikon_general(azonosito, kimenet, datum, ROOT)


def _e28_generalt_blokkok(cel):
    """[(cel_kulcs, blokk_szoveg)] a general.py saját függvényeivel (a
    `--ellenoriz` útja: blokk_lista_eles); a marker-pár keresése és a törzs
    levágása is a general.py-é (marker_par_keres, blokk_torzs)."""
    G = _general_modul()
    _, motivumok = G.tsv_beolvas(G.MOTIVUMOK_TSV)
    _, elofordulasok = G.tsv_beolvas(G.ELOFORDULASOK_TSV)
    blokkok, _hianyzo = G.blokk_lista_eles(
        cel, motivumok, elofordulasok, G.konyv_sorrend_betolt(), set())
    return blokkok


def _e28_marker_torzs(szoveg, cel_kulcs):
    """(torzs, torzs_kezdo_sor_szama) vagy None, ha a marker-pár nincs meg."""
    G = _general_modul()
    talalat = G.marker_par_keres(szoveg, cel_kulcs)
    if not talalat:
        return None
    _, tk, tv, _ = talalat
    return szoveg[tk:tv], szoveg[:tk].count('\n') + 1


def _e28_elso_elteres(a_szoveg, b_szoveg):
    """(index, a_sor, b_sor) az első eltérő sorra (0-alapú index), None ha egyezik."""
    a, b = a_szoveg.split('\n'), b_szoveg.split('\n')
    for i in range(max(len(a), len(b))):
        sa = a[i] if i < len(a) else None
        sb = b[i] if i < len(b) else None
        if sa != sb:
            return i, sa, sb
    return None


def _e28_sor_szoveg(sor):
    return '(nincs sor)' if sor is None else repr(sor[:160])


def e28_generalt_nezet_egyezes(fajlok):
    """E28: a generált nézet bájtra egyezik azzal, amit a generátor a commit
    adat- és forrásrétegéből előállít (CI-terv 1. szakasz). Két ág: (1) a három
    marker-blokkos cél törzs-összevetése (general.py függvényein át);
    (2) a migrált nézetek (engedélyezőlista) újragenerálása a repón kívüli
    ideiglenes könyvtárba, PARDES_DATUM = a commitolt fájl első GENERÁLT
    jelölőjének ts= dátuma, majd bájt-összevetés a commitolt blob nyers bájtjaival (a sorvég is
    számít; csak a git nélküli munkafa-tartalék normalizál, és azt jelzi).
    Elfogadott eltérés nincs; fájlszintű HIBA."""
    import shutil
    import tempfile
    del E28_JEGYZETEK[:]
    talalatok = []
    if not _e28_indul(fajlok):
        E28_JEGYZETEK.append('E28: nem futott (nincs érintett fájl a változások között)')
        return talalatok

    szint = generalt_szint()
    if szint != 'HIBA':
        E28_JEGYZETEK.append('E28: a commitolt és az újragenerált nézet eltérése JELENTES (a main-en az Action '
                             'generálja, F217); a generálás hibája, a helyben-út eltérése és a kiadott lap őrzése HIBA')

    def hiba(relut, sor, reszlet, mindig=False):
        talalatok.append(Talalat('E28', SZINT['E28'] if mindig else szint, relut, sor, reszlet))

    def mindig_hiba(relut, sor, reszlet):
        hiba(relut, sor, reszlet, mindig=True)

    # (1) marker-blokkok
    for cel, relut in E28_MARKER_CELOK:
        szoveg = _e28_commitolt(relut)
        if szoveg is None:
            hiba(relut, 0, 'a marker-blokkos cél fájlja nem található')
            continue
        try:
            blokkok = _e28_generalt_blokkok(cel)
        except Exception as e:   # a generátor hibája a CI-ban nem lehet csendes
            mindig_hiba(relut, 0, 'a general.py --cel %s nem futott le: %s: %s'
                        % (cel, type(e).__name__, e))
            continue
        javit = 'python eszkozok/general.py --cel %s --ir' % cel
        for cel_kulcs, blk in blokkok:
            try:
                talalat = _e28_marker_torzs(szoveg, cel_kulcs)
            except ValueError as e:   # nyitó marker záró pár nélkül (general.marker_par_keres)
                hiba(relut, 0, '%s: %s. Javítás: %s (a hiányzó záró markert a kézi szakaszon kívül '
                     'pótolni kell, majd újragenerálni)' % (cel_kulcs, e, javit))
                continue
            if talalat is None:
                hiba(relut, 0, '%s: a marker-pár hiányzik. Javítás: %s' % (cel_kulcs, javit))
                continue
            torzs, kezdo = talalat
            G = _general_modul()
            generalt = G.blokk_torzs(blk, cel_kulcs)
            el = _e28_elso_elteres(torzs, generalt)
            if el:
                i, sa, sb = el
                hiba(relut, kezdo + i,
                     '%s: a commitolt blokk eltér az újragenerálttól (törzs %d. sora). '
                     'commitolt: %s | generált: %s. Javítás: %s'
                     % (cel_kulcs, i + 1, _e28_sor_szoveg(sa), _e28_sor_szoveg(sb), javit))

    # (2) migrált nézetek
    lista = _migralt_lista()
    # F212 (a befagyasztási döntés): a befagyasztott lap nem generálódik újra, ezért az E28 nem veti össze
    fagy = _befagyasztott_idk()
    if fagy:
        kihagyott = [d['id'].strip() for _, d in lista if d.get('id', '').strip() in fagy]
        lista = [(n, d) for n, d in lista if d.get('id', '').strip() not in fagy]
        if kihagyott:
            E28_JEGYZETEK.append('E28: befagyasztva, nem vetve össze (adat/lap_befagyasztas.tsv): %s'
                                 % ', '.join(kihagyott))
    csak = e28_csak_szures()
    if csak is not None:
        # F188 T4: a független ellenőr helyi futása az érintett lapokra szűkíthet; a CI ezt nem állítja be
        kihagyott = [d['id'].strip() for _, d in lista if d.get('id', '').strip() not in csak]
        lista = [(n, d) for n, d in lista if d.get('id', '').strip() in csak]
        E28_JEGYZETEK.append('E28: szűkítve (%s=%s); kihagyva: %s' % (
            E28_CSAK_VALTOZO, ','.join(sorted(csak)), ', '.join(kihagyott) or '-'))
    if not lista:
        E28_JEGYZETEK.append('E28: 0 migrált nézet')
    else:
        E28_JEGYZETEK.append('E28: %d migrált nézet' % len(lista))
    for sorszam, d in lista:
        relut = d['fajl'].strip()
        cel, azonosito = d.get('cel', '').strip(), d.get('id', '').strip()
        commitolt = _e28_commitolt(relut)
        if commitolt is None:
            hiba(relut, 0, 'a lista %d. sora: a migrált nézet fájlja nem található' % sorszam)
            continue
        m = _E28_TS.search(commitolt)
        if not m:
            hiba(relut, 0, 'nincs GENERÁLT jelölő ts= dátummal: a PARDES_DATUM nem állapítható meg '
                 '(a nézetet a generátor állítja elő, kézi fájl nem kerülhet a listára)')
            continue
        datum = m.group(1)
        javit = 'a main-en az Action generálja; helyben: python eszkozok/generalt_nezetek.py --ir --id %s' % azonosito
        tmp = tempfile.mkdtemp(prefix='e28_')
        try:
            kod, hibakimenet = _e28_general_futtat(cel, azonosito, datum, tmp)
            ut = os.path.join(tmp, *relut.split('/'))
            if kod != 0 or not os.path.exists(ut):
                mindig_hiba(relut, 0, 'a generátor nem állította elő a nézetet (kilépési kód %s): %s'
                            % (kod, hibakimenet.strip()[-200:]))
                continue
            with open(ut, 'rb') as f:
                generalt = f.read().decode('utf-8')
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
        el = _e28_elso_elteres(commitolt, generalt)
        if el:
            i, sa, sb = el
            hiba(relut, i + 1,
                 'a commitolt nézet eltér az újragenerálttól (PARDES_DATUM=%s). '
                 'commitolt: %s | generált: %s. Javítás: %s'
                 % (datum, _e28_sor_szoveg(sa), _e28_sor_szoveg(sb), javit))
            # (4) F217, 3.4: a kiadott lap tartalma új kiadás (vagy lapjavítás-sor, vagy csak DT-szám) nélkül nem változhat
            ok = _generalt_nezetek_modul().orzes_sertes(azonosito, relut, commitolt, generalt, ROOT)
            if ok:
                mindig_hiba(relut, i + 1, ok)
        _e28_helyben_ag(relut, cel, azonosito, datum, commitolt, generalt, mindig_hiba)
    return talalatok


def _e28_helyben_ag(relut, cel, azonosito, datum, commitolt, generalt, hiba):
    """B4: a helyben frissítő út (`--ir`: a meglévő lapot olvassa be és frissíti)
    bájtra ugyanazt adja, mint a nulláról generálás. A bemenet a commitolt lap
    CRLF-es példánya -- a core.autocrlf=true munkapéldánya ilyen --, a generátor
    ugyanazzal a PARDES_DATUM-mal fut, a kimenet a repón kívül marad. Az eltérés
    generátorhiba: a lapot kézzel igazítani tilos (TEREMT-002, 1A.11, SABLON.6)."""
    import shutil
    import tempfile
    tmp = tempfile.mkdtemp(prefix='e28h_')
    try:
        ut = os.path.join(tmp, *relut.split('/'))
        os.makedirs(os.path.dirname(ut), exist_ok=True)
        with open(ut, 'wb') as f:
            f.write(_lf(commitolt).replace('\n', '\r\n').encode('utf-8'))
        kod, hibakimenet = _e28_general_futtat(cel, azonosito, datum, tmp)
        if kod != 0:
            hiba(relut, 0, 'a helyben frissítő út nem futott le (kilépési kód %s): %s'
                 % (kod, hibakimenet.strip()[-200:]))
            return
        with open(ut, 'rb') as f:
            helyben = f.read().decode('utf-8')
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    el = _e28_elso_elteres(generalt, helyben)
    if el:
        i, sa, sb = el
        hiba(relut, i + 1,
             'a helyben frissítő út (--ir, CRLF-es munkapéldányon) eltér a nulláról generálttól '
             '(PARDES_DATUM=%s). nulláról: %s | helyben: %s. Javítás: a generátorban '
             '(eszkozok/lexikon_general.py run), nem a lapon'
             % (datum, _e28_sor_szoveg(sa), _e28_sor_szoveg(sb)))


SZABALYOK_FUGGVENYEI['E28'] = e28_generalt_nezet_egyezes


# --------------------------------------------------------------------------
# E29 -- a kiadható kimenetben nulla `belso` jelölés és nulla `【NAPLO`
# --------------------------------------------------------------------------
# Csak a kimenetet ellenőrzi (N-F23b, D5): nem szűr, és nem hívja a generátort.
# A minta-lista forrása a SEMA 3.10.4 jelölő-listája (build-kihagyás: `belso`,
# `SZINT-*`, `INAKTÍV`, `JELÖLT`, `ADAT-HIV`, `ADAT-ÉRTÉK`, `FORRÁSRÉTEG`) és a
# 3.10.3 (`【NAPLO】` mindig belső); ha a SEMA bővül, ez a konstans is bővül.
E29_MINTAK = (
    '【NAPLO', '【NAPLÓ',                  # mindig belso (SEMA 3.10.3)
    'SZINT-KEZDET', 'SZINT-VÉGE',        # a belso jelölői is, bármely értékkel
    'SZINT: belso',                       # a #64 ideiglenes egyjelölős alakja (ADAT-NÉZET)
    'INAKTÍV:', 'JELÖLT:', 'ADAT-HIV:', 'ADAT-ÉRTÉK:', 'FORRÁSRÉTEG',
)
# Az `olvasoi` nézet ezen felül a jelölőket és a proveniencia-sorokat sem viszi.
E29_OLVASOI_TOVABBI = (
    'GENERÁLT-KEZDET', 'GENERÁLT-VÉGE', 'RÉS-KEZDET', 'RÉS-VÉGE', 'proveniencia:',
)


def e29_kiadhato_kimenet_tisztasaga(fajlok):
    """E29: a lista minden `fajl`-ján szöveges keresés (kódkerítésen belül is) a
    mélység szerinti mintákra; bármely találat HIBA (fájlszintű, D6). A `fajlok`
    paramétert nem használja: minden PR-en és --teljes módban fut."""
    talalatok = []
    for sorszam, d in _e29_lista():
        relut = d['fajl'].strip()
        melyseg = d.get('melyseg', '').strip()
        if melyseg not in E28_MELYSEGEK:
            talalatok.append(Talalat('E29', SZINT['E29'], E28_LISTA, sorszam,
                                     'ismeretlen melyseg: %r (apparatus | olvasoi)' % melyseg))
            continue
        mintak = E29_MINTAK + (E29_OLVASOI_TOVABBI if melyseg == 'olvasoi' else ())
        try:
            with open(os.path.join(ROOT, *relut.split('/')), 'r', encoding='utf-8') as f:
                sorok = _lf(f.read()).split('\n')
        except (IOError, OSError):
            talalatok.append(Talalat('E29', SZINT['E29'], relut, 0,
                                     'a lista %d. sorában megnevezett fájl nem olvasható' % sorszam))
            continue
        for i, sor in enumerate(sorok, start=1):
            for minta in mintak:
                if minta in sor:
                    talalatok.append(Talalat('E29', SZINT['E29'], relut, i, 'minta: %s' % minta))
    return talalatok


SZABALYOK_FUGGVENYEI['E29'] = e29_kiadhato_kimenet_tisztasaga


# --------------------------------------------------------------------------
# E30 -- ékezet nélkül írt magyar szó a PR commit-üzeneteiben (F112, DT-F112a)
# --------------------------------------------------------------------------
# Szókészlet: a base-ág kézi commitjaiban legalább E30_MIN_GYAKORISAG-szor
# előforduló ékezetes szó ékezetlen alakja. A kizárási lista az
# e30_ascii_alakok.tsv (alak, ok, forras). A pontosság az M0 mérésben van:
# naplok/COMMIT_EKEZET_meres.md.
E30_MIN_GYAKORISAG = 3
E30_ALAKOK_TSV = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'e30_ascii_alakok.tsv')
_E30_ACCENT = str.maketrans('áéíóöőúüűÁÉÍÓÖŐÚÜŰ', 'aeiooouuuAEIOOOUUU')
_E30_KOD = re.compile(r'`[^`\n]*`')
_E30_FAJLUT = re.compile(r'\S*[/\\]\S*|\S+\.(?:md|py|tsv|yml|yaml|txt|json|sh|db)\b')
_E30_AZONOSITO = re.compile(r'\b[A-Za-zÁ-ű]*[A-Z0-9][A-Za-z0-9_\-]*\d[A-Za-z0-9_\-]*\b|\b(?:DT|N|E|F|G|D|A|B|M|S)-?[A-Za-z]*\d+[a-z]?\b')
_E30_SZO = re.compile(r'(?<![\w/\\.\-])([a-z]{3,})(?![\w/\\\-=]|\.\w)')
_E30_ACC_SZO = re.compile(r'[a-záéíóöőúüű]*[áéíóöőúüű][a-záéíóöőúüű]*')
E30_GEPI_ELEJE = ('szamkiosztas:',)
E30_GEPI_RESZ = ('FELADATOK.md frissítés (gép)', 'GERINC_TERKEP frissítés (gép)', 'ELOSZURES frissítés (gép)')


def e30_gepi_e(uzenet):
    elso = (uzenet or '').lstrip().split('\n', 1)[0]
    return elso.startswith(E30_GEPI_ELEJE) or any(r in elso for r in E30_GEPI_RESZ)


def e30_tisztit(uzenet):
    """A magyar szövegrészt hagyja meg: kód, fájlút, azonosító, Co-Authored-By nélkül."""
    sorok = [s for s in (uzenet or '').split('\n') if not s.lower().startswith('co-authored-by:')]
    szoveg = '\n'.join(sorok)
    for minta in (_E30_KOD, _E30_FAJLUT, _E30_AZONOSITO):
        szoveg = minta.sub(' ', szoveg)
    return szoveg


def e30_kizaras(utvonal=E30_ALAKOK_TSV):
    ki = {}
    if not os.path.exists(utvonal):
        return ki
    with open(utvonal, encoding='utf-8') as f:
        sorok = f.read().split('\n')
    for s in sorok[1:]:
        if not s.strip() or s.startswith('#'):
            continue
        mezok = s.split('\t')
        ki[mezok[0]] = mezok[1] if len(mezok) > 1 else ''
    return ki


def e30_szokeszlet(uzenetek, min_gyak=E30_MIN_GYAKORISAG):
    """{ékezetlen alak: ékezetes alak} az ékezetes szavak gyakorisága alapján."""
    from collections import Counter
    szamlalo = Counter()
    for u in uzenetek:
        if e30_gepi_e(u):
            continue
        szamlalo.update(w for w in _E30_ACC_SZO.findall(e30_tisztit(u).lower()) if len(w) >= 3)
    szotar = {}
    for szo, db in szamlalo.most_common():
        if db < min_gyak:
            continue
        szotar.setdefault(szo.translate(_E30_ACCENT), szo)
    return szotar


def e30_jeloltek(uzenet, szotar, kizaras):
    """[(ékezetlen alak, javasolt ékezetes alak)] egy üzenetben, ismétlés nélkül."""
    if e30_gepi_e(uzenet):
        return []
    ki, latott = [], set()
    for m in _E30_SZO.finditer(e30_tisztit(uzenet)):
        szo = m.group(1)
        if szo in latott or szo in kizaras or szo not in szotar or szotar[szo] == szo:
            continue
        latott.add(szo)
        ki.append((szo, szotar[szo]))
    return ki


def e30_commitok(alap, fej):
    """[(rövid hash, üzenet)] az alap..fej kézi, nem-merge commitjaira."""
    kimenet = subprocess.run(
        ['git', 'log', '--no-merges', '--format=%h%x1f%B%x1e', '%s..%s' % (alap, fej) if alap else fej],
        cwd=ROOT, capture_output=True, encoding='utf-8', errors='replace').stdout
    ki = []
    for blokk in kimenet.split('\x1e'):
        if '\x1f' in blokk:
            h, u = blokk.strip('\n').split('\x1f', 1)
            ki.append((h, u))
    return ki


def e30_meres(alap='', fej='origin/main', mag=112, minta=50):
    """M0 mérés (naplok/COMMIT_EKEZET_meres.md). Futtatás a repó gyökeréből:
    python -c "import sys; sys.path.insert(0,'eszkozok/ellenorzes'); import szabalyok as S; S.e30_meres()"
    Kiírja: üzenetszám, jelölt üzenetek, 30 leggyakoribb jelölt alak, és a
    rögzített seedű véletlen minta (hash, alak -> javaslat, környezet)."""
    import random
    from collections import Counter
    commitok = e30_commitok(alap, fej)
    kezi = [(h, u) for h, u in commitok if not e30_gepi_e(u)]
    szotar = e30_szokeszlet([u for _, u in kezi])
    kiz = e30_kizaras()
    talalatok, uzenetek, db = [], 0, Counter()
    for h, u in kezi:
        j = e30_jeloltek(u, szotar, kiz)
        if j:
            uzenetek += 1
        for a, b in j:
            talalatok.append((h, a, b, u))
            db[a] += 1
    print('commit (merge nelkul): %d, gepi kihagyva: %d, kezi: %d' % (len(commitok), len(commitok) - len(kezi), len(kezi)))
    print('szokeszlet: %d, kizaras: %d' % (len(szotar), len(kiz)))
    print('jelolt uzenet: %d, jelolt talalat: %d' % (uzenetek, len(talalatok)))
    print('30 leggyakoribb: ' + ', '.join('%s=%d' % x for x in db.most_common(30)))
    random.Random(mag).shuffle(talalatok)
    for i, (h, a, b, u) in enumerate(talalatok[:minta], 1):
        sor = next((s for s in u.split('\n') if re.search(r'(?<![\w])%s(?![\w])' % a, s)), '')
        print('%2d\t%s\t%s -> %s\t%s' % (i, h, a, b, sor.strip()[:150]))


def e30_ascii_commit(base_ref, head_ref, commit_uzenet='', esemeny=''):
    """E30 (DT-F112a: FIGYELMEZTETES): ekezet nelkul irt magyar szo a PR base..head
    kezi commitjaiban. Push-esemenynel (main) nem fut (G4). Ha nincs base/head
    (kezi futtatas --commit-uzenet-fajl-lal), az atadott szoveget nezi, '-' hash-sel."""
    if esemeny == 'push':
        return []
    if base_ref and head_ref:
        commitok = e30_commitok(base_ref, head_ref)
    elif commit_uzenet:
        commitok = [('-', commit_uzenet)]
    else:
        return []
    commitok = [(h, u) for h, u in commitok if not e30_gepi_e(u)]
    if not commitok:
        return []
    szotar = e30_szokeszlet([u for _, u in e30_commitok('', base_ref or 'HEAD')])
    kiz = e30_kizaras()
    talalatok = []
    for h, u in commitok:
        for a, b in e30_jeloltek(u, szotar, kiz):
            talalatok.append(Talalat('E30', SZINT['E30'], h, 'uzenet',
                                     '`%s` -> `%s` (ekezet nelkul irt magyar szo a commit-uzenetben)' % (a, b)))
    return talalatok


SZINT['E30'] = 'FIGYELMEZTETES'
FAJLSZINTU_SZABALYOK.add('E30')


# ---------------------------------------------------------------------------
# E31 -- a `forras_tanulmany` letezo, reponbeli fajlra mutat (#11 S2, DT250)
# ---------------------------------------------------------------------------
# SEMA 2.2: az adat/elofordulasok.tsv `forras_tanulmany` mezoje repo-relativ
# fajlut (a generalt visszamutato link forrasa, DT66 (a) 5.). Ures ertek
# megengedett (nincs rogzitett forrastanulmany, nem negativ lelet), nem jelez.
# A nem ures ertek HIBA, ha: szokoz a ket vegen; `\` elvalaszto; abszolut ut
# vagy meghajto-elotag; ures, `.` vagy `..` utelem (igy a `./` elotag, a `//`
# es a repobol kilepo ut is); vagy az ut nem letezo fajl. A letezes
# kis-nagybetu-pontos (utelemenkent os.listdir), hogy a Windows-os futas
# ugyanazt mondja, mint a CI Linuxa.
# Az E30 szamot a #112 (F112_COMMIT_EKEZET_BRIEF.md, PR #427) foglalja, ezert
# ez a kovetkezo szabad szam.
# Fajlszintu (D8 nelkul) es mindig fut, a `fajlok` parametertol fuggetlenul:
# egy tanulmanyfajl atnevezese vagy torlese akkor is pirosra forditja, ha a
# tabla nem valtozott (CLAUDE.md: a hivatkozas ugyanabban a commitban frissul).

E31_TABLA = 'adat/elofordulasok.tsv'
E31_MEZO = 'forras_tanulmany'


def _e31_ut_hiba(ertek):
    """None, ha az `ertek` letezo, reponbeli fajl pontos repo-relativ utja;
    kulonben a hiba rovid oka."""
    if ertek != ertek.strip():
        return 'szóköz az érték végén'
    if '\\' in ertek:
        return '`\\` elválasztó (a repó-relatív út `/`-rel tagolt)'
    if ertek.startswith('/') or re.match(r'^[A-Za-z]:', ertek):
        return 'abszolút út'
    reszek = ertek.split('/')
    if any(r in ('', '.', '..') for r in reszek):
        return 'üres, `.` vagy `..` útelem (a repó-relatív út előtag és visszalépés nélküli)'
    hely = ROOT
    for r in reszek:
        try:
            tartalom = os.listdir(hely)
        except (IOError, OSError):
            return 'nem létező fájl'
        if r not in tartalom:
            return 'nem létező fájl'
        hely = os.path.join(hely, r)
    if not os.path.isfile(hely):
        return 'nem fájl (könyvtár)'
    return None


def e31_forras_tanulmany_letezik(fajlok):
    """E31: az adat/elofordulasok.tsv minden nem ures `forras_tanulmany`
    erteke letezo, reponbeli fajlra mutat; az ures ertek nem jelez. HIBA,
    fajlszintu; a `fajlok` parametert nem hasznalja."""
    talalatok = []
    ut = os.path.join(ROOT, *E31_TABLA.split('/'))
    if not os.path.exists(ut):
        return talalatok
    for sorszam, d in dict_sorok_sorszammal(ut):
        ertek = d.get(E31_MEZO, '')
        if ertek == '':
            continue
        ok = _e31_ut_hiba(ertek)
        if ok:
            talalatok.append(Talalat(
                'E31', SZINT['E31'], E31_TABLA, sorszam,
                '%s | %s -- forras_tanulmany=%r: %s' % (d.get('id', ''), d.get('igehely', ''), ertek, ok)))
    return talalatok


SZABALYOK_FUGGVENYEI['E31'] = e31_forras_tanulmany_letezik


# ---------------------------------------------------------------------------
# E32 -- kiosztott helyorzo egy kimeneti string-literalban (#141, DT370)
# ---------------------------------------------------------------------------
# A `szamkiosztas` Action a helyorzoket (DT-F.., N-F.., D-F..) csak az .md/.tsv
# fajlokban szamozza at; az eszkozok/**/*.py string-literaljait nem. Ami egy
# generator kimenetebe (fejlec, proveniencia-sor, uzenet) kerul literalkent,
# az a kiosztas utan is a regi helyorzot irja vissza a kiosztott szam helyere
# (dokumentalt eset: a lexikon `kapcsolodo` blokkja, DT-F127b -> DT277).
# A szabaly AST-alapon jelez: csak a string-literalt nezi (a megjegyzes nincs az
# AST-ben, a docstring es az onallo szoveg-kifejezes kimarad), es csak olyan
# helyorzot, amelyhez a `szamkiosztas:` commitok mar veglegesszamot rendeltek
# (a git logbol; az a helyorzo, amelynek a definicios sora ma is megvan, nem
# kiosztott). Kodot nem modosit, csak jelez.
# Szint: HIBA, de a futtat.py D8-cal JELENTES-re minositi a diff altal nem
# erintett sorokat, --teljes modban pedig minden talalat JELENTES. Hatokor:
# adat nelkuli, fajlokon futo szabaly (HATOKOR_SZABALYOK: --teljes modban a
# '__TELJES__' jelzot kapja; egyebkent a valtozott .py fajlokat nezi).
# Kizaras: (1) a szabalyt es a kiosztast magukat (szamkiosztas.py, szabalyok.py)
# es a tesztfajlokat (eszkozok/ellenorzes/tesztek/, teszt_*.py, test_*.py),
# mert a tesztfixture szandekosan hordoz mintahelyorzot; (2) minden sort, amely
# az `e32-kihagy` (vagy a szamkiosztas `szamkiosztas-kihagy`) jelolest
# tartalmazza -- szandekosan torteneti literal jelolese.
# PR-modban (nem --teljes) a meg ki NEM osztott, de a merge-kor kiosztasra varo
# helyorzot is jelzi (F123.LAPJAVIT.5): az ag dontesek/uj/ es nyitott/uj/ fajljait
# a szamkiosztas sajat beolvasztasaval es tervevel szimulalja (lemezre nem ir).
# Ok: a main-en a kiosztas utan a literal mar a regi helyorzot hordozza, es a
# hiba csak a main-en bukna (dokumentalt eset: a #621 31. szabalyanak cime).

E32_KIZART_FAJLOK = {
    'eszkozok/szamkiosztas.py',
    'eszkozok/ellenorzes/szabalyok.py',
}
E32_KIZART_ELOTAG = ('eszkozok/ellenorzes/tesztek/',)
E32_KIHAGY_JELOLESEK = ('e32-kihagy', 'szamkiosztas-kihagy')
_E32_KIOSZTAS_MINTA = re.compile(r'((?:DT|N|D)-F\d+[a-z]*)\s*→\s*((?:DT|N|D)\d+)')


def _szamkiosztas_modul():
    """Az eszkozok/szamkiosztas.py modul, a kod melletti fajlutrol (importlib),
    a sys.path-tol fuggetlenul."""
    import importlib.util
    ut = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                      'szamkiosztas.py')
    spec = importlib.util.spec_from_file_location('szamkiosztas', ut)
    modul = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modul)
    return modul


def _e32_kiosztasok():
    """{helyorzo: veglegesszam} a `szamkiosztas:` commitok uzeneteibol (HEAD
    tortenete), kiveve azokat a helyorzokat, amelyeknek a definicios sora
    ma is megvan (ezek nem kiosztottak). Git nelkul ures dict."""
    try:
        kimenet = subprocess.check_output(
            ['git', 'log', '--format=%B', '--grep=^szamkiosztas:', 'HEAD'],
            cwd=ROOT, stderr=subprocess.DEVNULL).decode('utf-8', errors='replace')
    except (subprocess.CalledProcessError, OSError):
        return {}
    kiosztott = {}
    for h, v in _E32_KIOSZTAS_MINTA.findall(kimenet):
        kiosztott.setdefault(h, v)
    # A szamkiosztas.py-t explicit fajlutrol toltjuk (az eszkozok/ nincs a
    # sys.path-on, ha az E28 nem hivta elobb a _general_modul()-t). Hiba nem
    # nyelodik le: ha a modul nem toltheto be, a szures kimaradasa hamis HIBAt
    # adna, ezert a kivetel felszallhat.
    SK = _szamkiosztas_modul()
    for kulcs in ('DT', 'N', 'D'):
        for h in SK._definiciok(ROOT, kulcs)[0]:
            kiosztott.pop(h, None)
    return kiosztott


def _e32_kiosztasra_varo():
    """{helyorzo: varhato_szam}: amit a szamkiosztas a merge utan kiosztana
    (az ag dontesek/uj/ es nyitott/uj/ fajljainak beolvasztasa utan, a
    `szamkiosztas.terv` szerint; az oroklott helyorzo nem). Lemezre nem ir: a
    modul minden hivasra frissen toltodik, a beolvasztas a sajat _FELULIR-jebe
    megy."""
    SK = _szamkiosztas_modul()
    SK.beolvaszt(ROOT, ir=False)
    return SK.terv(ROOT)[0]


def _e32_py_fajlok(fajlok):
    if fajlok and fajlok[0] == '__TELJES__':
        lista = []
        for mappa, almappak, nevek in os.walk(os.path.join(ROOT, 'eszkozok')):
            almappak[:] = [a for a in almappak if a != '__pycache__']
            for nev in nevek:
                if nev.endswith('.py'):
                    lista.append(os.path.relpath(os.path.join(mappa, nev), ROOT).replace(os.sep, '/'))
        return sorted(lista)
    return sorted(f.replace('\\', '/') for f in fajlok
                  if f.replace('\\', '/').startswith('eszkozok/') and f.endswith('.py'))


def _e32_kizart(relut):
    nev = relut.rsplit('/', 1)[-1]
    return (relut in E32_KIZART_FAJLOK or relut.startswith(E32_KIZART_ELOTAG)
            or nev.startswith(('teszt_', 'test_')))


def _e32_dokumentacios_csomopontok(fa):
    """A docstringek es az onallo szoveg-kifejezesek Constant csomopontjainak
    id()-ja (ezeket a szabaly nem nezi)."""
    import ast
    kizart = set()
    for csp in ast.walk(fa):
        if (isinstance(csp, ast.Expr) and isinstance(csp.value, ast.Constant)
                and isinstance(csp.value.value, str)):
            kizart.add(id(csp.value))
    return kizart


def _e32_string_tokenek(szoveg):
    """[(sor, oszlop, nyers_szoveg)] a fajl string-tokenjeibol (STRING es, ha a
    Python tokenizalja, FSTRING_MIDDLE). Tokenizalasi hibanal a lista ures
    (a hivo ilyenkor az AST-sorra esik vissza)."""
    import io
    import tokenize
    tipusok = {tokenize.STRING}
    if hasattr(tokenize, 'FSTRING_MIDDLE'):
        tipusok.add(tokenize.FSTRING_MIDDLE)
    lista = []
    try:
        for tok in tokenize.generate_tokens(io.StringIO(szoveg).readline):
            if tok.type in tipusok:
                lista.append((tok.start[0], tok.start[1], tok.string))
    except (tokenize.TokenError, IndentationError, SyntaxError):
        return []
    return lista


def _e32_bajt_karakter(sorok, sor, bajt_off):
    """Az `ast` UTF-8 BAJT-offszetet a `tokenize` KARAKTER-offszetere valtja
    a sor szovegen (nem-ASCII karakter a sorban elcsuszatna az osszevetest)."""
    if not sorok or not (0 < sor <= len(sorok)):
        return bajt_off
    return len(sorok[sor - 1].encode('utf-8')[:bajt_off].decode('utf-8', 'ignore'))


def _e32_literal_talalatok(csp, tokenek, minta, sorok=None):
    """[(tenyleges_sor, helyorzo, hely)] egy string-Constantban. Implicit
    osszefuzesnel ('a' 'b' tobb soron) a Constant egyetlen csomopont, amelynek
    lineno-ja az elso sor; ezert a csomopont lineno..end_lineno tartomanyaba eso
    string-tokeneket kulon nezi, es a tokenen beluli sor adja a talalat sorat.
    Token nelkul (tokenizalasi hiba) az AST-sorra esik vissza."""
    kezd = (csp.lineno, _e32_bajt_karakter(sorok, csp.lineno, csp.col_offset))
    veg_sor = getattr(csp, 'end_lineno', None) or csp.lineno
    veg_off = getattr(csp, 'end_col_offset', None)
    veg = (veg_sor, _e32_bajt_karakter(sorok, veg_sor, veg_off) if veg_off is not None else 10 ** 9)
    belul = [t for t in tokenek if kezd <= (t[0], t[1]) < veg]
    if not belul:
        return [(csp.lineno + csp.value.count('\n', 0, m.start()), m.group(0),
                 (id(csp), m.start())) for m in minta.finditer(csp.value)]
    eredmeny = []
    for sor0, _oszlop, nyers in belul:
        for m in minta.finditer(nyers):
            eredmeny.append((sor0 + nyers.count('\n', 0, m.start()), m.group(0),
                             (sor0, _oszlop, m.start())))
    return eredmeny


def e32_kiosztott_helyorzo_literalban(fajlok):
    """E32: `eszkozok/**/*.py` string-literaljaban (nem megjegyzesben, nem
    docstringben) olyan helyorzo all, amelyhez a szamkiosztas mar veglegesszamot
    rendelt. A Talalat sora a helyorzo tenyleges sora (tobbsoros literalnal is)."""
    import ast
    talalatok = []
    py_fajlok = [f for f in _e32_py_fajlok(fajlok) if not _e32_kizart(f)]
    if not py_fajlok:
        return talalatok
    kiosztott = _e32_kiosztasok()
    varo = {} if fajlok and fajlok[0] == '__TELJES__' else _e32_kiosztasra_varo()
    if not kiosztott and not varo:
        return talalatok
    minta = re.compile(r'(?<![A-Za-z0-9-])(?:DT|N|D)-F\d+[a-z]*(?![A-Za-z0-9-])')
    for relut in py_fajlok:
        ut = os.path.join(ROOT, *relut.split('/'))
        try:
            with open(ut, 'rb') as f:
                szoveg = f.read().decode('utf-8')
            fa = ast.parse(szoveg, filename=relut)
        except (IOError, OSError, SyntaxError, UnicodeDecodeError, ValueError):
            continue
        sorok = szoveg.splitlines()
        doku = _e32_dokumentacios_csomopontok(fa)
        tokenek = _e32_string_tokenek(szoveg)
        latott = set()
        for csp in ast.walk(fa):
            if not (isinstance(csp, ast.Constant) and isinstance(csp.value, str)):
                continue
            if id(csp) in doku:
                continue
            for sor, helyorzo, hely in _e32_literal_talalatok(csp, tokenek, minta, sorok):
                if hely in latott:
                    continue
                latott.add(hely)
                uj = kiosztott.get(helyorzo)
                vart = None if uj else varo.get(helyorzo)
                if not uj and not vart:
                    continue
                sor_szoveg = sorok[sor - 1] if 0 < sor <= len(sorok) else ''
                if any(j in sor_szoveg for j in E32_KIHAGY_JELOLESEK):
                    continue
                if uj:
                    reszlet = ('`%s` kiosztott helyőrző (a szamkiosztas: %s) áll a string-literálban; '
                               'írd a kiosztott számra, vagy tedd számfüggetlenné a szöveget '
                               '(szándékos történeti literálnál: `e32-kihagy` jelölés a sorban)'
                               % (helyorzo, uj))
                else:
                    reszlet = ('`%s` helyőrző áll a string-literálban, és a merge-kor számot kap '
                               '(várhatóan %s); a szamkiosztas .py-fájlban nem cserél, ezért a '
                               'literál a régi alakot írná ki — tedd számfüggetlenné a szöveget '
                               '(a megjegyzésben maradhat)' % (helyorzo, vart))
                talalatok.append(Talalat('E32', SZINT['E32'], relut, sor, reszlet))
    return talalatok


SZINT['E32'] = 'HIBA'
HATOKOR_SZABALYOK.add('E32')
SZABALYOK_FUGGVENYEI['E32'] = e32_kiosztott_helyorzo_literalban


# ---------------------------------------------------------------------------
# E33 -- az uj/modositott tanulmanyfajl bekerul-e a tanulmany-regiszterbe (#149, DT-F149a)
# ---------------------------------------------------------------------------
# A `pardes.db` minden epitesekor a `sqlite_epit.py` ujragenerálja a regisztert a
# `genezis/`, `ujszovetseg/`, `melyelemzesek/` fajljaibol (`eszkozok/tanulmany_regiszter.py`).
# Ha az uj tanulmany fajlneve vagy elso cimsora nem ertelmezheto, vagy a kettő tartomanya
# eltér, a tanulmany NEM kerul a regiszterbe -- ez a szabaly a PR-ban mondja meg, melyik es miert
# (JELENTES-szint: nem sertes, nem buktat). A `tematikus_lezart/` fajlok nem tartomanyosak:
# a motivumon at erhetok el; itt csak a nevkonvenciot (`*_tematikus.md`) nezzuk.

E33_MAPPAK = ('genezis', 'ujszovetseg', 'melyelemzesek')
E33_MINTA = {'genezis': '_bovitett.md', 'ujszovetseg': '_bovitett.md', 'melyelemzesek': '_melyelemzes.md'}
E33_NEM_TANULMANY = ('Konnyu_ellenorzes',)


def e33_tanulmany_regiszterbe_kerul(fajlok):
    """E33: a genezis/, ujszovetseg/, melyelemzesek/ uj vagy modositott .md fajlja, amely a tanulmany-regiszterbe
    nem kerulne (nev- vagy cimsor-hiba, tartomany-eltérés), es a tematikus_lezart/ fajl nevkonvenciojanak serulese.
    FIGYELMEZTETES (JELENTES): a PR-ban latszik, nem buktat."""
    import sys as _sys
    talalatok = []
    teljes = bool(fajlok) and fajlok[0] == '__TELJES__'
    lista = sorted(f.replace(os.sep, '/') for f in fajlok) if not teljes else []
    if teljes:
        for m in E33_MAPPAK + ('tematikus_lezart',):
            d = os.path.join(ROOT, m)
            if os.path.isdir(d):
                lista += [m + '/' + n for n in sorted(os.listdir(d)) if n.endswith('.md')]
    erdekes = [f for f in lista if f.endswith('.md') and f.split('/')[0] in E33_MAPPAK + ('tematikus_lezart',)
               and f.count('/') == 1]
    if not erdekes:
        return talalatok
    if not os.path.exists(os.path.join(ROOT, 'konkordancia', 'Karoli_1908.tsv')):
        return talalatok            # Károli-szöveg nélkül a tartomány nem ellenőrizhető (pl. ideiglenes teszt-gyökér)
    _sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    import tanulmany_regiszter as TR
    kihagyott = None
    for f in erdekes:
        mappa, nev = f.split('/')
        if mappa == 'tematikus_lezart':
            if not nev.startswith(E33_NEM_TANULMANY) and not nev.endswith('_tematikus.md'):
                talalatok.append(Talalat('E33', SZINT['E33'], f, 0,
                                         'a tematikus tanulmány neve nem `*_tematikus.md` (a motívumon át érhető el, a regiszterbe nem kerül; l. sablonok/4_PaRDeS_tematikus_sablon.md)'))
            continue
        if nev.startswith(E33_NEM_TANULMANY):
            continue
        if not nev.endswith(E33_MINTA[mappa]):
            talalatok.append(Talalat('E33', SZINT['E33'], f, 0,
                                     'nem kerül a tanulmány-regiszterbe: a fájlnév nem `*%s` végű (l. sablonok/2_PaRDeS_bovitett_sablon.md, Fájlnév-konvenció)' % E33_MINTA[mappa]))
            continue
        if kihagyott is None:
            kihagyott = dict(TR.kinyer(ROOT, TR.karoli_kulcsok(ROOT)).kihagyott)
        if f in kihagyott:
            talalatok.append(Talalat('E33', SZINT['E33'], f, 0,
                                     'nem kerül a tanulmány-regiszterbe: %s (l. sablonok/2_PaRDeS_bovitett_sablon.md, Fájlnév-konvenció és első címsor)' % kihagyott[f]))
    return talalatok


SZINT['E33'] = 'FIGYELMEZTETES'
FAJLSZINTU_SZABALYOK.add('E33')
SZABALYOK_FUGGVENYEI['E33'] = e33_tanulmany_regiszterbe_kerul


# ---------------------------------------------------------------------------
# E34 -- Karoli-idezet az adatban (#166, DT-F166a)
# ---------------------------------------------------------------------------
# Az `adat/elofordulasok.tsv` `kapcsolodas` mezoje az 1/a-prozaban szo szerint megjeleno
# szoveg forrasa (lexikon_general.py, 1/a-blokk). Az olvasoi kapu IDEZET-ellenorzese ezt
# csak a kesz lapon fogja meg; az E34 az adatban: a mezo minden idezojeles (`„…”` vagy `"…"`),
# legalabb harom szavas reszlete a sor igehelyenek Karoli-szovegevel egyezik (az
# egyeztetes az olvasoi kapue: ekezet-, irasjel- es kisbetu-fuggetlen, szavankent
# 0,75-os hasonlosagi turessel, `...` / `…` / `[...]` szerinti darabolassal), vagy a mezo
# tartalmaz „saját fordítás” (illetve „szó szerint:” / „ford.:”) jelolest. A zarojel utani
# glossza (`(„...”)`) nem versidezet. Az `igehely` tartomany minden versenek szoveget
# egybevetve nezi.
# Szint: HIBA a kiadott motivumokon (`adat/kiadasok.tsv` `id`-i), FIGYELMEZTETES (a
# diff-minosites nelkul, JELENTES a futtatoban --teljes modban) a tobbin: a regi, ki nem
# adott lapok helyei az uj cikk menetenek bemenete, nem teszik pirossa a main-t.
# Fajlszintu es adattablan fut (mint az E31).

E34_TABLA = 'adat/elofordulasok.tsv'
E34_KIADASOK = 'adat/kiadasok.tsv'
E34_KAROLI = 'konkordancia/Karoli_1908.tsv'
E34_JELOLES = re.compile(r'saját fordítás|sajat forditas|szó szerint:|ford\.\s*:', re.I)
E34_MIN_SZO = 3
_E34_KAROLI_CACHE = {}


def _e34_kapu():
    """Az olvasoi kapu (idezet-regex, normalizalo, egyeztetes), a kod melletti utrol."""
    _sys = sys
    eszkozok = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if eszkozok not in _sys.path:
        _sys.path.insert(0, eszkozok)
    import olvasoi_kapu as OK
    return OK


def _e34_lekerdez():
    eszkozok = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if eszkozok not in sys.path:
        sys.path.insert(0, eszkozok)
    import lekerdez as L
    return L


def _e34_karoli(L):
    """{konyv: [(fejezet, vers, szoveg), ...]} a Karoli_1908.tsv-bol (split('\t'), nem csv)."""
    ut = os.path.join(ROOT, *E34_KAROLI.split('/'))
    kulcs = (ut, os.path.getmtime(ut))
    if kulcs in _E34_KAROLI_CACHE:
        return _E34_KAROLI_CACHE[kulcs]
    konyvek = {}
    with open(ut, 'r', encoding='utf-8') as f:
        next(f, None)
        for sor in f:
            mezok = sor.rstrip('\n').split('\t')
            if len(mezok) < 2:
                continue
            try:
                konyv, fej, vers = L.parse_igehely(mezok[0])
            except ValueError:
                continue
            konyvek.setdefault(konyv, []).append((fej, vers, mezok[1]))
    _E34_KAROLI_CACHE.clear()
    _E34_KAROLI_CACHE[kulcs] = konyvek
    return konyvek


def _e34_vers_szoveg(L, karoli, igehely):
    """Az igehely (vers vagy tartomany) Karoli-versei egybefuzve; ures, ha nem oldhato fel."""
    try:
        rng = L.parse_range(igehely)
    except ValueError:
        return ''
    konyv = rng[1]
    return ' '.join(sz for fej, vers, sz in karoli.get(konyv, []) if L.in_range(rng, konyv, fej, vers))


def _e34_kiadott():
    ut = os.path.join(ROOT, *E34_KIADASOK.split('/'))
    if not os.path.exists(ut):
        return set()
    return {d.get('id', '') for _, d in dict_sorok_sorszammal(ut)}


def e34_karoli_idezet(fajlok=None):
    """E34: a `kapcsolodas` idezojeles reszlete nem a Karoli-vers szovege, es nincs
    „saját fordítás” jeloles. HIBA a kiadott motivumon, egyebkent FIGYELMEZTETES."""
    talalatok = []
    ut = os.path.join(ROOT, *E34_TABLA.split('/'))
    if not os.path.exists(ut) or not os.path.exists(os.path.join(ROOT, *E34_KAROLI.split('/'))):
        return talalatok
    OK = _e34_kapu()
    L = _e34_lekerdez()
    karoli = _e34_karoli(L)
    kiadott = _e34_kiadott()
    for sorszam, d in dict_sorok_sorszammal(ut):
        szoveg = d.get('kapcsolodas', '')
        if '"' not in szoveg and '„' not in szoveg:
            continue
        if E34_JELOLES.search(szoveg):
            continue
        vers = OK.normal_szoveg(_e34_vers_szoveg(L, karoli, d.get('igehely', '')))
        if not vers:
            continue
        szint = 'HIBA' if d.get('id', '') in kiadott else 'FIGYELMEZTETES'
        for m in OK.IDEZET_RX.finditer(szoveg):
            if m.group(1):  # zarojeles glossza egy heber szo utan: nem versidezet
                continue
            idez = m.group(2) or m.group(3)
            if len(OK.normal_szoveg(idez).split()) < E34_MIN_SZO:
                continue
            if OK.karoli_egyezik(idez, vers):
                continue
            talalatok.append(Talalat(
                'E34', szint, E34_TABLA, sorszam,
                '%s | %s -- „%s” nem a Károli-vers szövege, és nincs „saját fordítás” jelölés'
                % (d.get('id', ''), d.get('igehely', ''), idez)))
    return talalatok


SZINT['E34'] = 'FIGYELMEZTETES'
FAJLSZINTU_SZABALYOK.add('E34')
HATOKOR_SZABALYOK.add('E34')
SZABALYOK_FUGGVENYEI['E34'] = e34_karoli_idezet


# ---------------------------------------------------------------------------
# E35 -- a commitolt `nyilt_mag/` naprakesz (F169.3)
# ---------------------------------------------------------------------------
# Uj motivum, kiadas vagy adatvaltozas utan a nyilt mag exportja ujra kell generalodjon, es az ujragenerald
# export a PR resze. Ha a PR modositja az `adat/*.tsv` tablait (koztuk a `kiadasok.tsv`-t) vagy az exportgeneratort,
# a commitolt `nyilt_mag/` bajtazonos kell legyen azzal, amit a generator most eloallitana. HIBA, fajlszintu.
# A kiadott lexikonlap is kivalto (F167.3): a `motivumok.tsv` `feldolgozasi_allapot` mezoje az olvasoi kapu
# eredmenyebol szamol.
# Ha a PR ezeket nem erinti, nem fut (egy mar elavult main nem a PR hibaja). A Zenodo uj valtozata nem a PR resze:
# az a felhasznalo lepese.
E35_KIVALTO = re.compile(r'^(?:adat/[^/]+\.tsv|eszkozok/nyilt_mag_export\.py|lexikon/[^/]+_TUDOMANYOS\.md)$')
E35_CSOMAG = 'nyilt_mag'
# F223 (a): a nyilvanos szovegek sablonja onmagaban csak a szovegfajlokat (es az ellenorzo osszeget) erinti: ilyenkor az
# osszevetes fajlonkenti, csak a szoveg-fajlokra (az adatfajlokat a commitolt csomagbol olvassa a `--csak-szovegek` mod).
E35_SZOVEG_KIVALTO = re.compile(r'^eszkozok/nyilt_mag_szovegek\.py$')


def e35_kivalto_fajlok(valtozott):
    return [f.replace('\\', '/') for f in valtozott if E35_KIVALTO.match(f.replace('\\', '/'))]


def e35_szoveg_kivalto_fajlok(valtozott):
    return [f.replace('\\', '/') for f in valtozott if E35_SZOVEG_KIVALTO.match(f.replace('\\', '/'))]


def e35_nyilt_mag_naprakesz(valtozott, teljes=False, root=None, export_fn=None, szoveg_export_fn=None):
    """E35: ha a PR adat-tablat vagy az exportgeneratort modositja, a commitolt `nyilt_mag/` egyezik az
    ujragenerált exporttal (a lemezen levo fajlok halmaza es tartalma). `export_fn(kimenet) -> {rel: szoveg}`
    csak a tesztben cserelheto. F223 (a): ha csak a szovegsablon (`nyilt_mag_szovegek.py`) valtozott, az osszevetes fajlonkenti:
    csak a szoveg-fajlok es az ellenorzo osszeg-fajlok (`szoveg_export_fn(kimenet) -> {rel: szoveg}`, alapbol a
    `--csak-szovegek` mod), az adatfajlokat nem generalja ujra."""
    if teljes:
        return []
    kivalto = e35_kivalto_fajlok(valtozott)
    szoveg_kivalto = e35_szoveg_kivalto_fajlok(valtozott)
    if not kivalto and not szoveg_kivalto:
        return []
    root = root or ROOT
    ut = os.path.join(root, E35_CSOMAG)
    if not os.path.isdir(ut):
        return []
    csak_szoveg = not kivalto
    if csak_szoveg:
        if szoveg_export_fn is None:
            sys.path.insert(0, os.path.join(root, 'eszkozok'))
            import nyilt_mag_export as _E
            szoveg_export_fn = lambda k: _E.export_csak_szovegek(k)[0]
        uj = szoveg_export_fn(E35_CSOMAG)
        kivalto = szoveg_kivalto
    else:
        if export_fn is None:
            sys.path.insert(0, os.path.join(root, 'eszkozok'))
            import nyilt_mag_export as _E
            export_fn = lambda k: _E.export(k)[0]
        uj = export_fn(E35_CSOMAG)
    lemez = {}
    for gyoker, _, nevek in os.walk(ut):
        for n in nevek:
            rel = os.path.relpath(os.path.join(gyoker, n), ut).replace('\\', '/')
            if csak_szoveg and rel not in uj:
                continue   # fajlonkenti osszevetes: csak az ujraepitett szoveg-fajlok
            with open(os.path.join(gyoker, n), encoding='utf-8', newline='') as f:
                lemez[rel] = f.read()
    ok = 'a PR modositja: %s' % ', '.join(sorted(kivalto)[:3])
    talalatok = []
    for rel in sorted(set(uj) | set(lemez)):
        if rel not in lemez:
            leir = 'az ujragenerált exportban van, a commitolt nyilt_mag/-ban nincs'
        elif rel not in uj:
            leir = 'a commitolt nyilt_mag/-ban van, az ujragenerált exportban nincs'
        elif uj[rel] != lemez[rel]:
            leir = 'a commitolt fajl nem egyezik az ujragenerálttal'
        else:
            continue
        parancs = 'python eszkozok/nyilt_mag_export.py' + (' --csak-szovegek' if csak_szoveg else '')
        talalatok.append(Talalat('E35', generalt_szint(), E35_CSOMAG + '/' + rel, 0,
                                 '%s (%s); a main-en az Action generalja (F217), helyben: %s' % (leir, ok, parancs)))
    return talalatok


SZINT['E35'] = 'HIBA'
FAJLSZINTU_SZABALYOK.add('E35')


# ---------------------------------------------------------------------------
# A CI-szabalyok rovid leirasa (F184 D3): ez az egyetlen leirasuk; ebbol generalodik az `adat/SEMA.md` 3.11
# „Gépi kapuk — szabálylista” blokkja. Az E37 ellenorzi, hogy a kulcsok egyeznek a `SZINT` kulcsaival, es hogy a
# workflow lepesneveiben szereplo E-azonositok mind szerepelnek (a `KULSO_SZABALYOK`-kal egyutt).
# ---------------------------------------------------------------------------
SZABALY_LEIRAS = {
    'E2': '„ellenőrizve” jelölés csak proveniencia-sorral egy szakaszban',
    'E3': 'a proveniencia-mező nem üres; lekérdezés nélkül `manual`, nem „ellenőrizve”',
    'E4': 'friss teljes keresés (`auditok.tsv`): naplófájl és minden jelölt döntése',
    'E5': 'tartalomvesztés-őr (git diff): törölt címsor vagy 30-nál több törölt sor csak `TORLES-SZANDEKOS:` jelöléssel',
    'E6': 'tematikus study: „0. Forrás-összegyűjtés” szakasz és az élő sablon oszlopszáma',
    'E7': 'a `bekerült` döntés igehelye a study táblázatában áll, nem csak a prózában',
    'E8': 'igehely-formátum',
    'E9': 'angol „sense” szó a study- és lexikonszövegben',
    'E10': 'a „spirit” / „spiritual” tiltott magyarítása (helyesen: szellem, szellemi)',
    'E11': 'Cremer/NIDNTTE/NIDOTTE tiltás (TWOT-szám kivétel)',
    'E12': 'proveniencia a prózában',
    'E13': 'héber/görög szó kiejtés nélkül',
    'E14': 'a tematikus sablon 1. pontjának „Jelentés-szöveg” oszlopa angol',
    'E15': 'SzPA-idézet 25 szónál hosszabb',
    'E16': 'a PR az ellenőrzést magát módosítja (ellenőrző-önmódosítás)',
    'E19': 'szótári hivatkozás fordítás nélkül',
    'E20': 'tanulmány: minden kötelező szakasz megvan',
    'E25': 'döntés átvezetése (`adat/dontes_hatas.tsv`)',
    'E26': 'végleges DT/N szám az ágon',
    'E27': 'a PR által törölt vagy átnevezett fájl hivatkozásként megmaradt-e',
    'E28': 'a generált nézet egyezik az adat- és forrásrétegből újragenerálttal (F217: a PR-ban és a main nem gépi '
           'commitjában az eltérés JELENTES, a gépi commit futásában HIBA; a generálás hibája, a helyben-út eltérése és a '
           'kiadott lap új kiadás nélküli változása mindig HIBA)',
    'E29': 'a kiadható kimenetben nulla `belso` jelölés és nulla `【NAPLO`',
    'E30': 'ékezet nélkül írt magyar szó a PR commit-üzeneteiben',
    'E31': 'a `forras_tanulmany` létező, repóbeli fájlra mutat',
    'E32': 'kiosztott helyőrző egy kimeneti string-literálban',
    'E33': 'az új vagy módosított tanulmányfájl bekerül a tanulmány-regiszterbe',
    'E34': 'a `kapcsolodas` idézőjeles részlete a Károli-vers szövege, vagy „saját fordítás” jelölésű',
    'E35': 'a commitolt `nyilt_mag/` naprakész (F217: a PR-ban JELENTES, a gépi commit futásában HIBA)',
    'E36': 'hivatkozás-kapu: a folyamat-dokumentumok szakasz- és szabályhivatkozása létező célra mutat, '
           'a SEMA szakaszszámai egyediek',
    'E37': 'az `adat/SEMA.md` 3.11 kapulista-blokkja egyezik a kódból generálttal',
}
# Talalatonkent emelt szint (F184 javitokor, ELLENOR_F184 5., DT-F184c): ahol a fuggveny a `SZINT`-beli alapszintnel
# magasabbat ad egyes talalatokra, a kapulista Szint-oszlopa az alapszint mellett ezt is kimondja. A kulcs a `SZINT`
# kulcsa (az E37 ellenorzi).
SZINT_EMELES = {
    'E13': 'HIBA a tanulmányfájlon (`_bovitett.md` / `_tanulmany.md` utótag, a `naplok/`, `sablonok/`, `lexikon/`, '
           '`motivumlog/`, `motivumok/`, `tematikus_lezart/`, `melyelemzesek/` alatt nem; `E13_TANULMANY_SZINT`)',
    'E25': 'HIBA a hibás `adat/dontes_hatas.tsv`-soron (nem létező `dontes_forras`-fájl vagy -azonosító, '
           '`erintett_fajl`, hibás regex vagy dátum: E25 (c))',
    'E34': 'HIBA a kiadott motívumon (az `adat/kiadasok.tsv`-ben sora van)',
}
# A `szabalyok.py`-n kivul futo CI-azonositok (a workflow lepesei).
KULSO_SZABALYOK = (
    ('E1', 'HIBA', 'az `eszkozok/ellenoriz.py` futása (a SEMA 3. szakaszának szabályai és a lapkapuk; a CI-ben mindig fut)',
     '`eszkozok/ellenoriz.py`'),
    ('E18', 'HIBA', 'a brief-fejlécek érvényessége; a `FELADATOK.md` generált blokkját a PR nem módosítja',
     '`eszkozok/feladatok.py ellenoriz`'),
    # F212 (a kapuemelési döntés, a felhasználó: „Igen, a CS3 után”, „mehet”): a gyökérok-kapuk gátlóak, a befagyasztott lap kimarad
    ('E38', 'HIBA', 'állítás–adat kapu: a lap számai és „nincs” mondatai a saját adatukhoz mérve, minden nem befagyasztott '
     'lapon (`--minden --szigoru`)', '`eszkozok/ellenorzes/allitas_adat.py`'),
    ('E39', 'HIBA', 'követelménylista-kapu: a kész lap gépi követelményei; a gátló szintű hiány HIBA, a figyelmeztetés '
     'jelentés (`--szigoru`, a kapuemelési döntés)', '`eszkozok/ellenorzes/kovetelmeny_kapu.py`'),
    # F200.7 (N-F200d, DT-F200e; a felhasznalo: „ez menjen most”): a proza-allitas ELTÉR-sora HIBA az uj formaju kezi forrasokon
    ('E41', 'HIBA', 'próza-állítás kapu: a kézi forrás versre hivatkozó állításainak gépi ítélete (ELTÉR-sor) HIBA az új '
     'formájú forrásokon; a régi formájú forrás kimarad, és ezt a kimenet kimondja (`--kapu`)',
     '`eszkozok/proza_allitas.py`'),
)


# ---------------------------------------------------------------------------
# E36 -- hivatkozas-kapu (F184 D5): a folyamat-dokumentumok szabaly- es szakaszhivatkozasa letezo celra mutat
# ---------------------------------------------------------------------------
# Nem a masolatok egyezeset nezi (azokat a F184 D2 hivatkozasra csereli), hanem hogy a hivatkozott cel letezik-e:
#   (a) `SEMA[.md] n.nn[.n]` -> van ilyen szamu cimsor az `adat/SEMA.md`-ben;
#   (b) az `adat/SEMA.md` szakaszszamai egyediek (a #166 esete: ket „2.50”);
#   (c) `MUNKAMENET[.md] <lepes>` (pl. C-vh, C5, B10) -> van ilyen lepes a MUNKAMENET tablaiban;
#   (d) `ellenoriz.py N.` -> van ilyen sorszamu szabaly az `eszkozok/ellenoriz.py`-ban;
#   (e) `olvasói kapu <AZON>` / `olvasoi_kapu.py <AZON>` -> van ilyen azonosito a `KAPUK` tablaban.
# Sorhoz kotott talalat (D8): a PR altal hozzaadott soron HIBA, mashol JELENTES.
E36_DOKUMENTUMOK = ('CLAUDE.md', 'MUNKAMENET.md', 'BRIEF_SABLON.md', 'adat/SEMA.md', 'Rendszerfejlesztesi_playbook.md')
E36_GLOBOK = ('sablonok', '.claude/commands')
E36_SEMA = 'adat/SEMA.md'
E36_MUNKAMENET = 'MUNKAMENET.md'
E36_ELLENORIZ = 'eszkozok/ellenoriz.py'
E36_SEMA_CIM = re.compile(r'^#{2,5}\s+(\d+(?:\.\d+)+)\s')
E36_SEMA_REF = re.compile(r'SEMA(?:\.md)?`?\s*(?:§\s*)?(\d+\.\d+(?:\.\d+)?)')
E36_LEPES = r'(?:[ABC]-[a-z]{1,2}|[ABC]\d{1,2})'
E36_MM_LEPES = re.compile(r'^\|\s*(?:~~)?(' + E36_LEPES + r')\b')
E36_MM_REF = re.compile(r'MUNKAMENET(?:\.md)?`?\s*\(?(' + E36_LEPES + r')(?![\w-])')
E36_ELL_REF = re.compile(r'ellenoriz\.py`?\s*\(?(\d{1,2})\.(?!\d)')
E36_SEMA_TETEL = re.compile(r'^(\d{1,2})\.\s+\*\*')
E36_OK_REF = re.compile(r'(?:olvasói kapu|olvasoi_kapu\.py`?)\s+([A-Z][A-Z0-9_]{2,})\b')


def _e36_olvas(relut, root=None):
    ut = os.path.join(root or ROOT, *relut.split('/'))
    if not os.path.exists(ut):
        return None
    with open(ut, encoding='utf-8') as f:
        return f.read().replace('\r\n', '\n')


def _e36_dokumentumok(root=None):
    root = root or ROOT
    ki = [d for d in E36_DOKUMENTUMOK if os.path.exists(os.path.join(root, *d.split('/')))]
    for mappa in E36_GLOBOK:
        ut = os.path.join(root, *mappa.split('/'))
        if os.path.isdir(ut):
            ki += sorted(mappa + '/' + n for n in os.listdir(ut) if n.endswith('.md'))
    return ki


def _e36_sema_cimek(root=None):
    """{szam: [sorszam, ...]} az `adat/SEMA.md` szamozott cimsoraibol; a 3. szakasz szamozott tetelei
    (`1. **Hivatkozási épség.**` ...) „3.n” kulccsal, ha nincs ilyen szamu cimsor (`SEMA 3.8` = a 8. tetel)."""
    cimek = {}
    tetelek = {}
    szoveg = _e36_olvas(E36_SEMA, root) or ''
    harmas = False
    for i, sor in enumerate(szoveg.split('\n'), start=1):
        m = E36_SEMA_CIM.match(sor)
        if m:
            cimek.setdefault(m.group(1), []).append(i)
        if sor.startswith('## '):
            harmas = sor.startswith('## 3.')
        elif harmas:
            t = E36_SEMA_TETEL.match(sor)
            if t:
                tetelek.setdefault('3.' + t.group(1), i)
    for k, i in tetelek.items():
        cimek.setdefault(k, [i])
    return cimek


def _e36_lepesek(root=None):
    szoveg = _e36_olvas(E36_MUNKAMENET, root) or ''
    return {m.group(1) for m in (E36_MM_LEPES.match(s) for s in szoveg.split('\n')) if m}


def ellenoriz_szabalyok(root=None):
    """{sorszam (int): cim} az `eszkozok/ellenoriz.py` `Sor('<N>. …')` / `cim = '<N>. …'` literaljaibol."""
    szoveg = _e36_olvas(E36_ELLENORIZ, root) or ''
    ki = {}
    for m in re.finditer(r'''(?:Sor\(|cim\s*=\s*)(['"])((\d{1,2})((?:/[a-c])?)\.\s.*?)\1''', szoveg):
        kulcs = (int(m.group(3)), m.group(4))
        ki.setdefault(kulcs, m.group(2))
    return ki


def _olvasoi_kapu_modul():
    eszkozok = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if eszkozok not in sys.path:
        sys.path.insert(0, eszkozok)
    import olvasoi_kapu as OK
    return OK


def e36_hivatkozas_cel(fajlok=None, root=None):
    """E36: a folyamat-dokumentumok `SEMA n.nn`, `MUNKAMENET <lepes>`, `ellenoriz.py N.` es `olvasói kapu <AZON>`
    hivatkozasa letezo celra mutat, es a SEMA szakaszszamai egyediek. Hatokor: a `fajlok` kozti folyamat-
    dokumentumok (a PR sajat hibaja); `None` vagy `['__TELJES__']`: mindegyik."""
    root = root or ROOT
    talalatok = []
    if _e36_olvas(E36_SEMA, root) is None:
        return talalatok  # SEMA nelkul (pl. tesztkornyezet) a hivatkozasi celok nem allapithatok meg
    dokumentumok = _e36_dokumentumok(root)
    if fajlok is not None and '__TELJES__' not in fajlok:
        valtozott = {f.replace('\\', '/') for f in fajlok}
        dokumentumok = [d for d in dokumentumok if d in valtozott]
    if not dokumentumok:
        return talalatok
    cimek = _e36_sema_cimek(root)
    for szam, sorok in sorted(cimek.items()):
        if E36_SEMA not in dokumentumok:
            break
        for sor in sorok[1:]:
            talalatok.append(Talalat('E36', SZINT['E36'], E36_SEMA, sor,
                                     'a SEMA %s szakaszszáma nem egyedi (első: %d. sor); a hivatkozás kétértelmű' % (szam, sorok[0])))
    lepesek = _e36_lepesek(root)
    ell = {k[0] for k in ellenoriz_szabalyok(root)}
    try:
        kapuk = {k[0] for k in _olvasoi_kapu_modul().KAPUK}
    except Exception:  # a kapu modulja nem toltheto: ezt az ellenorzest kihagyjuk
        kapuk = None
    for relut in dokumentumok:
        szoveg = _e36_olvas(relut, root)
        if szoveg is None:
            continue
        for i, sor in enumerate(szoveg.split('\n'), start=1):
            for m in E36_SEMA_REF.finditer(sor):
                if m.group(1) not in cimek:
                    talalatok.append(Talalat('E36', SZINT['E36'], relut, i,
                                             'nem létező SEMA-szakaszra mutat: „%s”' % m.group(0)))
            if lepesek:
                for m in E36_MM_REF.finditer(sor):
                    if m.group(1) not in lepesek:
                        talalatok.append(Talalat('E36', SZINT['E36'], relut, i,
                                                 'nem létező MUNKAMENET-lépésre mutat: „%s”' % m.group(0)))
            if ell:
                for m in E36_ELL_REF.finditer(sor):
                    if int(m.group(1)) not in ell:
                        talalatok.append(Talalat('E36', SZINT['E36'], relut, i,
                                                 'nem létező `ellenoriz.py`-szabályra mutat: „%s”' % m.group(0)))
            if kapuk:
                for m in E36_OK_REF.finditer(sor):
                    if m.group(1) not in kapuk:
                        talalatok.append(Talalat('E36', SZINT['E36'], relut, i,
                                                 'nem létező olvasóikapu-azonosítóra mutat: „%s”' % m.group(0)))
    return talalatok


SZINT['E36'] = 'HIBA'
SZABALYOK_FUGGVENYEI['E36'] = e36_hivatkozas_cel


# ---------------------------------------------------------------------------
# E37 -- a kapuk generalt szabalylistaja (F184 D3): `adat/SEMA.md` 3.11, a kodbol
# ---------------------------------------------------------------------------
# A blokk forrasai: az `olvasoi_kapu.py` `KAPUK` es `VISSZHANG_ALSZABALYOK` tablaja, az `ellenoriz.py` szabalycimei
# (`Sor('<N>. …')` / `cim = '<N>. …'`), e modul `SZINT` + `SZINT_EMELES` + `SZABALY_LEIRAS` tablaja es a `KULSO_SZABALYOK`.
# Ujrageneralas: `python eszkozok/ellenorzes/szabalyok.py --kapulista --ir`. HIBA, fajlszintu: a blokk elter a
# generalttol, hianyzik, vagy a forrastablak nem egyeznek a koddal.
E37_SEMA = 'adat/SEMA.md'
E37_KEZDET = '<!-- GENERÁLT-KEZDET: szabalyok.py --kapulista -->'
E37_VEGE = '<!-- GENERÁLT-VÉGE: szabalyok.py --kapulista -->'
E37_WORKFLOW = '.github/workflows/ellenorzes.yml'
E37_KIVALTO = frozenset((E37_SEMA, E37_WORKFLOW, 'eszkozok/olvasoi_kapu.py', 'eszkozok/ellenoriz.py',
                         'eszkozok/ellenorzes/szabalyok.py'))
E37_OK_TALALAT = re.compile(r"talalat\('([A-Z][A-Z0-9_]+)'")
E37_OK_V = re.compile(r"'(V[1-9]) ")


def _e_szam(k):
    return int(k[1:])


def kapulista_ellentmondasok(root=None):
    """A forrastablak es a kod kozti elteresek listaja (ures, ha egyeznek)."""
    root = root or ROOT
    hibak = []
    OK = _olvasoi_kapu_modul()
    forras = _e36_olvas('eszkozok/olvasoi_kapu.py', root) or ''
    kod_kapuk = set(E37_OK_TALALAT.findall(forras))
    tabla = [k[0] for k in OK.KAPUK]
    if len(set(tabla)) != len(tabla):
        hibak.append('olvasoi_kapu.KAPUK: ismétlődő azonosító')
    for k in sorted(kod_kapuk - set(tabla)):
        hibak.append('olvasoi_kapu.py: a kód kibocsátja a %s találatot, a KAPUK táblában nincs' % k)
    for k in sorted(set(tabla) - kod_kapuk):
        hibak.append('olvasoi_kapu.KAPUK: a %s a táblában áll, a kód nem bocsátja ki' % k)
    kod_v = set(E37_OK_V.findall(forras))
    tabla_v = {v[0] for v in OK.VISSZHANG_ALSZABALYOK}
    for v in sorted(kod_v ^ tabla_v):
        hibak.append('olvasoi_kapu.VISSZHANG_ALSZABALYOK: a %s %s' % (
            v, 'csak a kód üzeneteiben áll' if v in kod_v else 'csak a táblában áll'))
    for k in sorted(set(SZINT) ^ set(SZABALY_LEIRAS), key=_e_szam):
        hibak.append('szabalyok.py: a %s %s' % (k, 'SZINT-ben van, a SZABALY_LEIRAS-ban nincs' if k in SZINT
                                                  else 'SZABALY_LEIRAS-ban van, a SZINT-ben nincs'))
    for k in sorted(set(SZINT_EMELES) - set(SZINT), key=_e_szam):
        hibak.append('szabalyok.py: a %s SZINT_EMELES-ben van, a SZINT-ben nincs' % k)
    wf = _e36_olvas(E37_WORKFLOW, root) or ''
    ismert = set(SZINT) | {k[0] for k in KULSO_SZABALYOK}
    for sor in wf.split('\n'):
        if sor.strip().startswith('- name:'):
            for k in re.findall(r'\bE(\d{1,2})\b', sor):
                if 'E' + k not in ismert:
                    hibak.append('%s: a lépésnév %s azonosítója a listában nincs' % (E37_WORKFLOW, 'E' + k))
    return sorted(set(hibak))


def _cella(s):
    return s.replace('|', '\\|').replace('\n', ' ')


def kapulista_blokk(root=None):
    """A 3.11 blokk teljes szovege a jelolok kozott (a jeloloket is beleertve), LF sorvegekkel."""
    root = root or ROOT
    OK = _olvasoi_kapu_modul()
    ki = [E37_KEZDET,
          '*Generált blokk, kézzel ne szerkeszd: `python eszkozok/ellenorzes/szabalyok.py --kapulista --ir`; '
          'őre a CI E37. Forrás: az `eszkozok/olvasoi_kapu.py` `KAPUK` és `VISSZHANG_ALSZABALYOK` táblája, az '
          '`eszkozok/ellenoriz.py` szabálycímei, az `eszkozok/ellenorzes/szabalyok.py` `SZINT`, `SZINT_EMELES`, '
          '`SZABALY_LEIRAS` és `KULSO_SZABALYOK` táblája. A szabály szövege a kanonikus helyén áll (CLAUDE.md, „Ezt olvasd”); ez a lista '
          'az azonosítókat és egy rövid leírást ad.*',
          '',
          '**Olvasói kapu** (`eszkozok/olvasoi_kapu.py`; a Feed 9. kapuja)',
          '',
          '| Azonosító | Súlyosság | Mit mér |',
          '|---|---|---|']
    for azon, suly, leiras in OK.KAPUK:
        ki.append('| `%s` | %s | %s |' % (azon, suly, _cella(leiras)))
    ki += ['', '**A VISSZHANG alszabályai** (a szabályok: `sablonok/6_PaRDeS_lexikon_oldal_sablon.md`, '
               '„A 4.11 visszhang-blokk szabályai”)', '', '| Azonosító | Mit mér |', '|---|---|']
    for azon, leiras in OK.VISSZHANG_ALSZABALYOK:
        ki.append('| `%s` | %s |' % (azon, _cella(leiras)))
    ki += ['', '**Az `eszkozok/ellenoriz.py` szabályai** (a CI-ben: E1)', '', '| Sorszám | Cím |', '|---|---|']
    for (n, betu), cim in sorted(ellenoriz_szabalyok(root).items()):
        ki.append('| %d%s | %s |' % (n, betu, _cella(cim.split('. ', 1)[1] if '. ' in cim else cim)))
    ki += ['', '**CI-szabályok** (`.github/workflows/ellenorzes.yml`)', '',
           '| Azonosító | Szint | Mit mér | Forrás |', '|---|---|---|---|']
    sorok = [(k[0], k[1], k[2], k[3]) for k in KULSO_SZABALYOK]
    sorok += [(k, SZINT[k] + ('; ' + SZINT_EMELES[k] if k in SZINT_EMELES else ''), SZABALY_LEIRAS.get(k, ''),
               '`eszkozok/ellenorzes/szabalyok.py`') for k in SZINT]
    for azon, szint, leiras, forras in sorted(sorok, key=lambda r: _e_szam(r[0])):
        ki.append('| %s | %s | %s | %s |' % (azon, szint, _cella(leiras), forras))
    ki.append(E37_VEGE)
    return '\n'.join(ki)


def _e37_tartalom(szoveg):
    """(kezd_index, vege_index) a jelolok kozott (a jeloloket is beleertve), vagy None."""
    a = szoveg.find(E37_KEZDET)
    if a < 0:
        return None
    b = szoveg.find(E37_VEGE, a)
    if b < 0:
        return None
    return a, b + len(E37_VEGE)


def e37_kapulista_naprakesz(fajlok=None, root=None):
    """E37: az `adat/SEMA.md` 3.11 generalt kapulistaja egyezik a kodbol generalttal, es a forrastablak a koddal.
    HIBA, fajlszintu. Akkor fut, ha a PR a blokk valamely forrasat vagy a SEMA-t modositja (`E37_KIVALTO`);
    `None` vagy `['__TELJES__']`: mindig."""
    root = root or ROOT
    talalatok = []
    if fajlok is not None and '__TELJES__' not in fajlok:
        if not any(f.replace('\\', '/') in E37_KIVALTO for f in fajlok):
            return talalatok
    if _e36_olvas(E37_SEMA, root) is None or _e36_olvas('eszkozok/olvasoi_kapu.py', root) is None:
        return talalatok  # a forras nincs a gyokerben (pl. tesztkornyezet): nincs mit osszevetni
    for h in kapulista_ellentmondasok(root):
        talalatok.append(Talalat('E37', SZINT['E37'], E37_SEMA, 0, h))
    szoveg = _e36_olvas(E37_SEMA, root)
    if szoveg is None:
        return talalatok
    hely = _e37_tartalom(szoveg)
    if hely is None:
        talalatok.append(Talalat('E37', SZINT['E37'], E37_SEMA, 0,
                                 'a 3.11 kapulista-blokk jelölői hiányoznak (%s … %s)' % (E37_KEZDET, E37_VEGE)))
        return talalatok
    if szoveg[hely[0]:hely[1]] != kapulista_blokk(root):
        sor = szoveg[:hely[0]].count('\n') + 1
        talalatok.append(Talalat('E37', SZINT['E37'], E37_SEMA, sor,
                                 'a 3.11 kapulista-blokk elavult; futtasd: python eszkozok/ellenorzes/szabalyok.py '
                                 '--kapulista --ir, és commitold'))
    return talalatok


def kapulista_ir(root=None):
    """A 3.11 blokk ujrairasa az `adat/SEMA.md`-ben (a sorveg megmarad). Visszaad: True, ha valtozott."""
    root = root or ROOT
    ut = os.path.join(root, *E37_SEMA.split('/'))
    with open(ut, encoding='utf-8', newline='') as f:
        nyers = f.read()
    crlf = '\r\n' in nyers
    szoveg = nyers.replace('\r\n', '\n')
    hely = _e37_tartalom(szoveg)
    if hely is None:
        raise SystemExit('a 3.11 jelölői hiányoznak az %s-ben: %s … %s' % (E37_SEMA, E37_KEZDET, E37_VEGE))
    uj = szoveg[:hely[0]] + kapulista_blokk(root) + szoveg[hely[1]:]
    if uj == szoveg:
        return False
    if crlf:
        uj = uj.replace('\n', '\r\n')
    with open(ut, 'w', encoding='utf-8', newline='') as f:
        f.write(uj)
    return True


SZINT['E37'] = 'HIBA'
FAJLSZINTU_SZABALYOK.add('E37')
SZABALYOK_FUGGVENYEI['E37'] = e37_kapulista_naprakesz


# ---------------------------------------------------------------------------
# F188 T2 -- szamot csak egy helyen: tabla-szam ismetlese nyitott tetelben, README-ben, jelentesben (JELENTES)
# ---------------------------------------------------------------------------
# A nyitott-tetel, a README es a jelentes nem ismetli meg egy tabla szamait: hivatkozik ra, vagy a szam generalt
# blokkbol jon. Ez a fuggveny a heurisztikus felismeres: olyan sor, amely egy `.tsv` tablat nevez meg, es darabszamot
# mond (`312 sor`, `14 976 tétel`), proveniencia-sor (`scope=`) nelkul, generalt blokkon, kodblokkon es backtickes
# kodon kivul. Szint: csak JELENTES (nem gatol). Meg NINCS a SZABALYOK_FUGGVENYEI-ben: a CI-szaballya (E38) emeles a
# `SZINT`/`SZABALY_LEIRAS` es az `adat/SEMA.md` 3.11 generalt kapulista egyideju modositasat kivanja, a SEMA-t pedig a
# #104 merge-e elott nem irjuk (N-F188a). Addig az `elojavit.py` jelzi a commit elott.
SZAMISMETLES_AZON = 'SZAMISMETLES'
SZAMISMETLES_FAJLOK = (re.compile(r'^NYITOTT_FELADATOK\.md$'), re.compile(r'^nyitott/uj/[^/]+\.md$'),
                       re.compile(r'^(?:.+/)?README\.md$'), re.compile(r'^naplok/[^/]+_jelentes\.md$'))
_SZAMISMETLES_TABLA = re.compile(r'[\w./-]+\.tsv\b')
_SZAMISMETLES_DARAB = re.compile(
    r'(?<![\w.,:/-])(\d{1,3}(?:[   ]\d{3})+|\d+)\s+'
    r'(sor|tétel|előfordulás|bejegyzés|kulcs|hely|vers)[a-záéíóöőúüű]{0,4}(?![\w-])', re.IGNORECASE)
_SZAMISMETLES_GEN_KEZD = re.compile(r'<!--\s*GENERÁLT-KEZDET')
_SZAMISMETLES_GEN_VEGE = re.compile(r'<!--\s*GENERÁLT-VÉGE')


def szamismetles_hatokor(relut):
    relut = relut.replace('\\', '/')
    return any(m.match(relut) for m in SZAMISMETLES_FAJLOK)


def szamismetles_sorok(sorok):
    """[(sorszam, tabla, szam-kifejezes)] a sorlistabol (a fajl tartalma)."""
    ki = []
    kodblokk = generalt = False
    for i, sor in enumerate(sorok, start=1):
        if sor.strip().startswith('```'):
            kodblokk = not kodblokk
            continue
        if _SZAMISMETLES_GEN_KEZD.search(sor):
            generalt = True
            continue
        if _SZAMISMETLES_GEN_VEGE.search(sor):
            generalt = False
            continue
        if kodblokk or generalt or PROVENIENCIA_MINTA.search(sor):
            continue
        tabla = _SZAMISMETLES_TABLA.search(sor)
        if not tabla:
            continue
        tisztitott = re.sub(r'`[^`]*`', ' ', sor)
        m = _SZAMISMETLES_DARAB.search(tisztitott)
        if m:
            ki.append((i, tabla.group(0), m.group(0)))
    return ki


def szamismetles(fajlok):
    """F188 T2: a hatokorbe eso fajlok tabla-szam ismetlesei, JELENTES szinten (l. fent)."""
    talalatok = []
    for relut in fajlok:
        relut = relut.replace('\\', '/')
        if not szamismetles_hatokor(relut):
            continue
        try:
            sorok = md_olvasas(repo_ut(relut))
        except (IOError, OSError):
            continue
        for n, tabla, kif in szamismetles_sorok(sorok):
            talalatok.append(Talalat(
                SZAMISMETLES_AZON, 'JELENTES', relut, n,
                'a `%s` számát („%s”) ismétli: hivatkozz a táblára vagy a generált blokkra, vagy írd mellé a '
                'lekérdezés proveniencia-sorát (`scope=… | forras=… | ts=…`)' % (tabla, kif)))
    return talalatok


# --------------------------------------------------------------------------
# E40 -- a nyers Karoli-KH tabla egyetlen hozzaferesi pontja (F212, a Károli-KH döntés)
# --------------------------------------------------------------------------
# Ismetlodo hiba (a felhasznalo: „Ismét ezt hozza / már több alkalomma / vizsgáljuk ki mi ennek az oka”): az F177 a
# javitott tablat uj fajlkent es szurokent hozta be, a nyers `konkordancia/Karoli_kereszthivatkozasok.tsv` viszont a
# „termeszetes” bemenet maradt, es a lapgenerator azt olvasta. A gyokerok-kapu: a nyers tablat csak a KH-modulok
# nyithatjak meg; minden mas fogyaszto a `karoli_kh_szuro` hozzaferesi pontjat (`megerositett_sorok`, `szures`) hivja.
# Megnyitasnak szamit a fajlnev egy sorban a megnyito/utvonal-epito hivassal; a proveniencia-szoveg (`forras=…`,
# forrasnev-lista) nem.
E40_ENGEDELYEZETT = (
    'eszkozok/karoli_kh_szuro.py', 'eszkozok/karoli_kh_epseg.py', 'eszkozok/karoli_kh_mek.py',
    'eszkozok/karoli_kh_gyanus_general.py', 'eszkozok/karoli_kh_osis_konverzio.py',
    'eszkozok/sqlite_epit.py',      # a `karoli_kh_szuro.egyedi` + `mek_sorok` szuressel tolt (752. sor korul)
    'eszkozok/lekerdez.py',         # a `load_karoli_kh` utan a `karoli_kh_szuro.elfogad` szur (F177, F181)
)
# Regi, nem elo eszkozok (kivetel, indokkal): a pilot- es mockup-meresek, a lezart feladatok egyszeri szkriptjei
E40_KIVETEL = {
    'eszkozok/olvaso_pilot/': 'az olvasoi pilot meroeszkozei (F60), lezart, nem fut a lapgeneralasban',
    'eszkozok/olvaso_mockup/': 'a design-mockup egyszeri kinyeroje, nem fut a lapgeneralasban',
    'eszkozok/f110_': 'az F110 lezart szuro-pilotjanak egyszeri szkriptjei',
    'eszkozok/t1_teremt002_': 'a TEREMT-002 lezart betoltesenek egyszeri munkalapja',
}
E40_NYITAS_RX = re.compile(r'Karoli_kereszthivatkozasok\.tsv')
E40_HIVAS_RX = re.compile(r'\bopen\(|read_tsv\(|tsv_beolvas\(|os\.path\.join\(|\bPath\(|\bsorok\(|/\s*["\']Karoli_k|'
                          r'\+\s*["\'][^"\']*/Karoli_k|\bR\(')


def e40_karoli_kh_hozzaferes(fajlok=None, root=None):
    """E40: HIBA, ha a nyers `Karoli_kereszthivatkozasok.tsv`-t a KH-modulokon (`E40_ENGEDELYEZETT`) es a megnevezett
    regi eszkozokon (`E40_KIVETEL`) kivul egy eszkoz megnyitja. Fajlszintu, mindig fut. A tesztfajlok kimaradnak."""
    root = root or ROOT
    talalatok = []
    for dirpath, _dirs, files in os.walk(os.path.join(root, 'eszkozok')):
        for fn in files:
            if not fn.endswith('.py') or fn.startswith('teszt_') or fn.startswith('test_'):
                continue
            rel = os.path.relpath(os.path.join(dirpath, fn), root).replace(os.sep, '/')
            if '/tesztek/' in rel or rel in E40_ENGEDELYEZETT or any(rel.startswith(k) for k in E40_KIVETEL):
                continue
            try:
                with open(os.path.join(dirpath, fn), encoding='utf-8') as f:
                    sorok = f.read().split('\n')
            except (OSError, UnicodeDecodeError):
                continue
            for n, s in enumerate(sorok, 1):
                if s.lstrip().startswith('#') or not E40_NYITAS_RX.search(s) or '_gyanus' in s:
                    continue
                if E40_HIVAS_RX.search(s):
                    talalatok.append(Talalat('E40', SZINT['E40'], rel, n,
                                             'a nyers Károli-KH táblát a hozzáférési ponton kívül nyitja meg; használd a '
                                             '`karoli_kh_szuro.megerositett_sorok`-at (a Károli-KH döntés)'))
    return talalatok


SZINT['E40'] = 'HIBA'
FAJLSZINTU_SZABALYOK.add('E40')
SZABALYOK_FUGGVENYEI['E40'] = e40_karoli_kh_hozzaferes
SZABALY_LEIRAS['E40'] = ('a nyers `Karoli_kereszthivatkozasok.tsv`-t csak a KH-modulok nyitják meg; minden más fogyasztó a '
                         '`karoli_kh_szuro` hozzáférési pontját hívja (a Károli-KH döntés)')


# ---------------------------------------------------------------------------
# E42 -- a generált nézetek jegyzéke (F217, adat/SEMA.md 2.70)
# ---------------------------------------------------------------------------
# A jegyzék (`adat/generalt_nezetek.tsv`) kapuja: oszlopok, értékkészletek, az id-formátum, a hivatkozási épség (a G- és a
# bemeneti jegyzék B-azonosítói), az `utana` körmentessége, a `gazda=action` sor futtatható parancsa, és a kivezetett E28-lista
# üressége. A kapu egyetlen helye a `generalt_nezetek.jegyzek_ellenoriz()`; minden futásban fut, HIBA, fájlszintű.

def e42_generalt_jegyzek(fajlok=None):
    G = _generalt_nezetek_modul()
    if not os.path.exists(os.path.join(ROOT, 'eszkozok', 'generalt_nezetek.py')):
        return []   # nem ennek a repónak a szerkezete (pl. a szabály-tesztek ideiglenes gyökere); végrehajtóval jegyzék nélkül HIBA
    return [Talalat('E42', SZINT['E42'], G.JEGYZEK, 0, h) for h in G.jegyzek_ellenoriz(ROOT)]


SZINT['E42'] = 'HIBA'
FAJLSZINTU_SZABALYOK.add('E42')
SZABALYOK_FUGGVENYEI['E42'] = e42_generalt_jegyzek
SZABALY_LEIRAS['E42'] = ('a generált nézetek jegyzéke (`adat/generalt_nezetek.tsv`): oszlopok és értékek, a G- és B-hivatkozások '
                         'épsége, az `utana` körmentessége, futtatható parancs; a kivezetett E28-listában nincs adatsor')



# ---------------------------------------------------------------------------
# E43 -- az U3 előfeltétele: a 9. Hatástörténet adata a próza előtt (MUNKAMENET C-w, C-vh; DT940, DT942)
# ---------------------------------------------------------------------------
# Ismétlődő hiba (TEREMT-001, #239): a próza a visszhang (adat/visszhang_megfelelok.tsv, adat/visszhang_tanuk.tsv) előtt készült
# el; a szövegszabály (C-w „Az U3 előfeltétele”, 4. pont) nem védett, ezért gépi kapu. HIBA, ha a diff egy motívum kézi
# forrásában (`motivumok/<ID>.md`) prózai rést (`<!-- RÉS-KEZDET: … -->` … `<!-- RÉS-VÉGE: … -->`, jelölőkkel együtt) ír vagy
# módosít, és a fej-állapot két visszhang-táblája közül bármelyikben a motívumnak nincs ellenőrzött (nem üres `ellenorzes`) sora (DT integrátor, 2026-11-23: mindkettő az 1. kiadás feltétele).
# Kivétel: a base-ben már kiadott motívum (`adat/kiadasok.tsv`), ahol a javítás (/lap-javit) a visszhangot a #10 lezárás
# lépéseként pótolja. A (b) szerkesztői-döntés-jel nincs építve: a `jeloltek.tsv` `nyitva` sora nem megbízható jel (a régi,
# kiadatlan motívumokon is áll, és a kiadottakon is), a kérdésfájl nyitott pontja nem gépi.
E43_MOTIVUM_UT = re.compile(r'^motivumok/([A-Z][A-Z0-9]*-\d+)\.md$')
E43_RES_KEZDET = re.compile(r'<!--\s*RÉS-KEZDET:\s*([A-Za-z0-9_]+)\s*-->')
E43_RES_VEGE = re.compile(r'<!--\s*RÉS-VÉGE:\s*([A-Za-z0-9_]+)\s*-->')
E43_VISSZHANG_TABLAK = ('adat/visszhang_megfelelok.tsv', 'adat/visszhang_tanuk.tsv')
E43_KIADASOK = 'adat/kiadasok.tsv'
E43_UZENET = ('a próza (RÉS-blokk) a 9. Hatástörténet adata előtt készül: a `%s` motívumnak nincs ellenőrzött sora ebben: %s '
              '(mindkét tábla kell, C-vh); a visszhang 1–2 előbb, '
              'a próza (U3) csak utána (MUNKAMENET C-w, DT940/DT942)')


def _e43_git(root, *args):
    try:
        return subprocess.check_output(['git'] + list(args), cwd=root, stderr=subprocess.DEVNULL).decode('utf-8', errors='replace')
    except (subprocess.CalledProcessError, OSError):
        return None


def _e43_tabla_sorok(szoveg):
    """(fejléc, adatsorok) a `#`-sorok nélkül; split('\\t'), nem csv."""
    sorok = [x for x in (szoveg or '').split('\n') if x.strip() and not x.startswith('#')]
    if not sorok:
        return [], []
    return sorok[0].rstrip('\r').split('\t'), [x.rstrip('\r').split('\t') for x in sorok[1:]]


def _e43_hianyzo_tablak(root, head_ref, az):
    """Azok a visszhang-táblák, amelyekben a motívumnak nincs ellenőrzött (nem üres `ellenorzes`) sora."""
    hiany = []
    for relut in E43_VISSZHANG_TABLAK:
        fejlec, sorok = _e43_tabla_sorok(_e43_git(root, 'show', '%s:%s' % (head_ref, relut)))
        ok = False
        if 'motivum' in fejlec and 'ellenorzes' in fejlec:
            mi, ei = fejlec.index('motivum'), fejlec.index('ellenorzes')
            ok = any(len(r) > ei and r[mi] == az and r[ei].strip() for r in sorok)
        if not ok:
            hiany.append(relut)
    return hiany


def _e43_kiadott(root, base_ref, az):
    fejlec, sorok = _e43_tabla_sorok(_e43_git(root, 'show', '%s:%s' % (base_ref, E43_KIADASOK)))
    return 'id' in fejlec and any(r and r[fejlec.index('id')] == az for r in sorok)


def _e43_erintett_sorok(root, base_ref, head_ref, relut):
    """A diff által hozzáadott vagy módosított sorok (a fej sorszámai); a csak törlő hunk a törlés előtti sort jelöli."""
    ki = _e43_git(root, 'diff', '--unified=0', '%s..%s' % (base_ref, head_ref), '--', relut)
    sorok = set()
    for sor in (ki or '').splitlines():
        m = re.match(r'^@@ -\d+(?:,\d+)? \+(\d+)(?:,(\d+))? @@', sor)
        if m:
            kezdo, hossz = int(m.group(1)), int(m.group(2)) if m.group(2) is not None else 1
            sorok.update(range(kezdo, kezdo + hossz) if hossz else (kezdo, kezdo + 1))
    return sorok


def _e43_res_hataron(sorok_szoveg):
    """[(kezdő sor, záró sor, rés)] 1-alapú, a jelölőkkel együtt; a záratlan rés a fájl végéig tart."""
    ki, nyitott = [], None
    for n, s in enumerate(sorok_szoveg, 1):
        m = E43_RES_KEZDET.search(s)
        if m and nyitott is None:
            nyitott = (n, m.group(1))
        elif E43_RES_VEGE.search(s) and nyitott is not None:
            ki.append((nyitott[0], n, nyitott[1]))
            nyitott = None
    if nyitott is not None:
        ki.append((nyitott[0], len(sorok_szoveg), nyitott[1]))
    return ki


def e43_u3_elofeltetel(base_ref, head_ref, esemeny='', root=None):
    """E43: HIBA, ha a diff a nem kiadott motívum kézi forrásának prózai rését érinti, és nincs ellenőrzött visszhang-sora."""
    root = root or ROOT
    if not base_ref or not head_ref or esemeny == 'push':
        return []
    nevek = _e43_git(root, 'diff', '--name-only', '%s..%s' % (base_ref, head_ref), '--', 'motivumok/') or ''
    talalatok = []
    for relut in sorted(x.strip() for x in nevek.splitlines() if x.strip()):
        m = E43_MOTIVUM_UT.match(relut)
        if not m:
            continue
        az = m.group(1)
        if _e43_kiadott(root, base_ref, az):
            continue
        hiany = _e43_hianyzo_tablak(root, head_ref, az)
        if not hiany:
            continue
        fej = _e43_git(root, 'show', '%s:%s' % (head_ref, relut))
        if fej is None:
            continue    # a fájl törlése: nincs hova írni prózát
        erintett = _e43_erintett_sorok(root, base_ref, head_ref, relut)
        for kezdo, vege, res in _e43_res_hataron(fej.split('\n')):
            tal = sorted(n for n in erintett if kezdo <= n <= vege)
            if tal:
                talalatok.append(Talalat('E43', SZINT['E43'], relut, tal[0],
                                         '`%s` rés: %s' % (res, E43_UZENET % (az, ', '.join(hiany)))))
    return talalatok


SZINT['E43'] = 'HIBA'
FAJLSZINTU_SZABALYOK.add('E43')
SZABALY_LEIRAS['E43'] = ('az U3 előfeltétele: a nem kiadott motívum kézi forrásának prózai rését (`RÉS-KEZDET`…`RÉS-VÉGE`) a diff csak akkor '
                         'érinti, ha a motívumnak mindkét visszhang-táblában van ellenőrzött sora (C-vh; a kiadott motívum kivétel, DT940)')


# ---------------------------------------------------------------------------
# E44 -- a kapuk módjának kapcsolótáblája és az IRANY.md jelölője egyezik (F0.76; a szerkesztő, 2026-11-30: „kapu kell
# erre nem átadó jegyzet”)
# ---------------------------------------------------------------------------
# Ismétlődő hiba: a szerkesztő szava („mérci kikapcsolhatok”, 2026-11-24) hat napig csak IRANY-mondat volt, gépi kapcsoló
# nélkül. A kapu módja az `adat/kapu_modok.tsv`-ben áll (`figyelmeztet` / `bukik`); az `IRANY.md` mondata, amely a kapu
# módját kimondja, `kapcsoló: <név> (<mód>)` jelölőt kap. HIBA: a jelölt kapcsoló nincs a táblában, vagy más a módja;
# a táblasornak nincs jelölője az `IRANY.md`-ben; érvénytelen mód, üres `meddig` / `szerkeszto_szava` / `datum`, kétszer álló kapcsoló.
E44_TABLA = 'adat/kapu_modok.tsv'
E44_OSZLOPOK = ('kapcsolo', 'mod', 'meddig', 'szerkeszto_szava', 'datum')
E44_MODOK = ('figyelmeztet', 'bukik')
E44_JELOLO = re.compile(r'kapcsoló:\s*([A-Za-z0-9_]+)\s*\(\s*([A-Za-z]+)\s*\)')


def e44_kapu_modok(fajlok=None, root=None):
    root = root or ROOT
    tabla_ut = os.path.join(root, *E44_TABLA.split('/'))
    irany_ut = os.path.join(root, 'IRANY.md')
    if not os.path.isfile(tabla_ut) and not os.path.isfile(irany_ut):
        return []   # nem ennek a repónak a szerkezete (pl. a szabály-tesztek ideiglenes gyökere)
    ki = []

    def hiba(fajl, uzenet):
        ki.append(Talalat('E44', SZINT['E44'], fajl, 0, uzenet))

    tabla = {}
    if not os.path.isfile(tabla_ut):
        hiba(E44_TABLA, 'hiányzik a kapuk módjának kapcsolótáblája')
    else:
        with open(tabla_ut, encoding='utf-8', newline='') as f:
            sorok = [x for x in f.read().replace('\r\n', '\n').split('\n') if x and not x.startswith('#')]
        if not sorok or tuple(sorok[0].split('\t')) != E44_OSZLOPOK:
            hiba(E44_TABLA, 'a fejléc eltér a várttól: %s' % ', '.join(E44_OSZLOPOK))
        else:
            for sor in sorok[1:]:
                m = sor.split('\t')
                m += [''] * (len(E44_OSZLOPOK) - len(m))
                d = dict(zip(E44_OSZLOPOK, m))
                if d['kapcsolo'] in tabla:
                    hiba(E44_TABLA, 'a kapcsoló kétszer áll: %s' % d['kapcsolo'])
                if d['mod'] not in E44_MODOK:
                    hiba(E44_TABLA, '%s: érvénytelen mód (%r; figyelmeztet vagy bukik)' % (d['kapcsolo'], d['mod']))
                if d['datum'].strip() and not re.match(r'^\d{4}-\d{2}-\d{2}$', d['datum'].strip()):
                    hiba(E44_TABLA, '%s: a `datum` nem ÉÉÉÉ-HH-NN: %r' % (d['kapcsolo'], d['datum']))
                for oszlop in ('meddig', 'szerkeszto_szava', 'datum'):
                    if not d[oszlop].strip():
                        hiba(E44_TABLA, '%s: az `%s` mező üres' % (d['kapcsolo'], oszlop))
                tabla[d['kapcsolo']] = d['mod']
    jelolok = {}
    if os.path.isfile(irany_ut):
        with open(irany_ut, encoding='utf-8', newline='') as f:
            for kapcsolo, mod in E44_JELOLO.findall(f.read()):
                jelolok.setdefault(kapcsolo, []).append(mod)
    for kapcsolo, modok in sorted(jelolok.items()):
        if kapcsolo not in tabla:
            hiba('IRANY.md', 'a `kapcsoló: %s` jelölő kapcsolója nincs a(z) %s táblában' % (kapcsolo, E44_TABLA))
            continue
        for mod in modok:
            if mod != tabla[kapcsolo]:
                hiba('IRANY.md', 'a `kapcsoló: %s (%s)` jelölő módja eltér a táblától (%s)' % (kapcsolo, mod, tabla[kapcsolo]))
    for kapcsolo in sorted(set(tabla) - set(jelolok)):
        hiba(E44_TABLA, 'a `%s` kapcsolónak nincs `kapcsoló: %s (<mód>)` jelölője az IRANY.md-ben' % (kapcsolo, kapcsolo))
    return ki


SZINT['E44'] = 'HIBA'
FAJLSZINTU_SZABALYOK.add('E44')
SZABALYOK_FUGGVENYEI['E44'] = e44_kapu_modok
SZABALY_LEIRAS['E44'] = ('a kapuk módjának kapcsolótáblája (`adat/kapu_modok.tsv`) és az `IRANY.md` `kapcsoló: <név> (<mód>)` jelölője '
                         'egyezik: a jelölt kapcsolónak a táblában kell állnia ugyanazzal a móddal, és minden táblasornak legyen jelölője')


# ---------------------------------------------------------------------------
# E45 -- a futó szálak terv- és záró-lista-lépései adatként állnak, és nem tűnhetnek el némán (a szerkesztő, 2026-12-01:
# „csináljunk kaput”)
# ---------------------------------------------------------------------------
# Ismétlődő hiba: a 218c ütemterv 2. lépése („2. gyökér — egy mennyiség, egy hely”, 34 tétel) döntés nélkül kiesett a
# gazda-átadókból és a záró listából, mert a lépéslista a repón kívüli jegyzetfájlban élt, átadóról átadóra másolva.
# A lépések az `adat/terv_lepesek.tsv`-ben állnak (`szal` = a szál briefjének száma). HIBA: eltérő fejléc; érvénytelen
# állapot; kétszer álló (szal, lepes); üres leírás; `kesz`/`elvetve` hivatkozás nélkül; `elvetve` DT-szám vagy a szerkesztő
# idézőjeles mondata nélkül; a `szal`-nak nincs briefje; a mainhez képest törölt lépés; lezárt (`allapot: lezarva`) brief
# szálának `nyitott` lépése. F241-KI0 (a szerkesztő, 2026-12-19, D40): a tábla feladatgráf is: `fugg` (előfeltétel-lépések),
# `kesz_merce`, `szerep`; a `terv_futtat.py` ebből számolja a szabad lépést. HIBA még: nem létező, önmagára mutató vagy körös
# `fugg`; `kesz` sor nem `kesz` előfeltétellel; `nyitott` sor `elvetve` előfeltétellel; az alaphoz képest új sor üres
# `kesz_merce` / `szerep` mezővel; a `szerep` nem a `eszkozok/modell_szerepek.json` kulcsszava és nem `szerkesztő`.
E45_TABLA = 'adat/terv_lepesek.tsv'
E45_OSZLOPOK = ('szal', 'lepes', 'leiras', 'allapot', 'hivatkozas', 'sorrend', 'fugg', 'kesz_merce', 'szerep')
E45_OSZLOPOK_REGI = E45_OSZLOPOK[:6]   # a régi (F247) fejléc: az alap (base_ref) táblája még ilyen lehet
E45_ALLAPOTOK = ('nyitott', 'kesz', 'elvetve')
E45_SORRENDEK = ('', 'utana', 'kiadas_utan')   # `utana`: régi (a próbalap után; a D38 óta üres jelentésű); `kiadas_utan`: a kiadás utáni lista
E45B_TABLA = 'adat/terv_bemenetek.tsv'   # F249: a lépés előkészített bemenete (terv, helylista, mérési lista)
E45B_OSZLOPOK = ('szal', 'lepes', 'bemenet', 'leiras')
E45I_TABLA = 'adat/terv_inditas.tsv'   # a task indítási adatai (SEMA 2.108); a kész-feltétel a terv_taskok `termek` / `ellenorzo`
E45I_OSZLOPOK = ('szal', 'task', 'bemenet', 'lepesek', 'hely_gb', 'keret_szazalek', 'megallas')
E45I_KERET_MAX = 50
# változat a bemenetben: commit-hash, `fej:<ág>` (az indításkori fej, az indító írja ki) vagy PR-szám
E45I_VALTOZAT = re.compile(r'(?<![0-9A-Za-z])(?=[0-9]*[a-f])(?=[a-f]*[0-9])[0-9a-f]{7,40}(?![0-9A-Za-z])'   # hash: betű és számjegy is
                           r'|(?<![\w-])fej:[^\W_]|(?<![\w&])#[1-9]\d*')
E45I_LEPESJEL = re.compile(r'(?:\A|(?<=[.;!?)]\s))([0-9]{1,2})\.(?=\s+[^\s\d])')
E45I_DATUM_ELO = re.compile(r'(?<!\d)\d{4}\.\s+\d{1,2}\.\s+$')   # a dátum napja (`2025. 12. 25.`) nem lépésjel
E45I_SZO = re.compile(r'[^\W\d_]{2,}')
E45_DONTES = re.compile(r'\bDT\d+\b|\bDT-F\d+[a-z]?\b|[„"][^”"]{8,}[”"]')


E45T_TABLA = 'adat/terv_taskok.tsv'   # KU11: a tervlépések task-táblája (egy sor egy task egy tervlépésen belül)
E45T_OSZLOPOK = ('szal', 'task', 'leiras', 'termek', 'allapot', 'hivatkozas', 'gazda', 'modell_effort', 'indok',
                 'ellenorzo', 'irhato', 'fugg', 'kontextus_becsles', 'gep_eroforras', 'vegrehajtas',
                 'tartalom')
E45T_MODELL_EFFORT = re.compile(r'^(opus|sonnet|haiku)/(low|medium|high|xhigh|max)$')   # `<modell>/<effort>`; `-` csak `kulso:` gazdánál
E45T_TASK = re.compile(r'^[A-Z]{1,3}\d+[a-z]?\.\d{1,2}$')   # `<lépés>.<n>`, pl. `KI10.1`
E45T_KULSO = re.compile(r'^kulso:\S+$')   # `kulso:<név>` gazda
E45T_BECSLES = re.compile(r'^([1-9][0-9]*)k(?::([^\s:]+))?$')   # KU12.5: `Nk` (becslés) vagy `Nk:TASK` (mért hivatkozás)
E45T_BECSLES_MAX = 300   # ezer token: a `kontextus_becsles` plafonja
E45T_EROFORRASOK = ('-', 'vps-lapgen', 'c-lemez')   # `gep_eroforras`: a task kizárólagos gép-erőforrása
E45T_MERES = 'naplok/KU12_meres/task_kontextus.tsv'   # a mérési napló (SEMA 2.107): a `Nk:TASK` alapja


def _e45t_tartalom_hibak(ertek):
    """KU14.1 (a kiadási kapitány specifikációja, `naplok/F241_EGYADAT_TERV_2026-12-22.md` 8. pont): a `tartalom` mező hibái.
    `-`, vagy vesszővel, szóköz nélkül elválasztott repón belüli utak az `irhato` szabályai szerint. HIBA: üres mező, `-` más
    elemmel, üres elem, szóköz az elem szélén, `*`/`?`, abszolút út, `\\`, `..`, ismétlődő elem. A nem létező út nem hiba."""
    if ertek == '':
        return ['a mező üres (`-` vagy útvonallista)']
    if ertek == '-':
        return []
    hibak, latott = [], set()
    for u in ertek.split(','):
        if u == '-':
            hibak.append('a `-` más elemmel együtt áll')
        elif not u.strip():
            hibak.append('üres elem (dupla vagy záró vessző)')
        elif u != u.strip():
            hibak.append('szóköz az elem szélén (%r)' % u)
        elif any(c in u for c in '*?') or u.startswith('/') or re.match(r'^[A-Za-z]:', u) or '..' in u or '\\' in u:
            hibak.append('hibás út (%s): repón belüli, `/`-szeparált, glob, abszolút út és `..` nélkül' % u)
        elif u in latott:
            hibak.append('az elem kétszer áll (%s)' % u)
        latott.add(u)
    return hibak

def _e45_sorok(szoveg, oszlopok=None):
    """[(sorszám, {oszlop: érték})] az adatsorokból; split('\\t'), nem csv. Hibás fejléc: None."""
    oszlopok = oszlopok or E45_OSZLOPOK
    sorok = [(n, x) for n, x in enumerate((szoveg or '').replace('\r\n', '\n').split('\n'), 1) if x and not x.startswith('#')]
    if not sorok or tuple(sorok[0][1].split('\t')) != oszlopok:
        return None
    ki = []
    for n, x in sorok[1:]:
        m = x.split('\t')
        m += [''] * (len(oszlopok) - len(m))
        ki.append((n, dict(zip(oszlopok, m))))
    return ki


def _e45_szerepek(root):
    """A megengedett `szerep`-értékek: a `modell_szerepek.json` kulcsszavai + `szerkesztő`; None, ha a JSON nincs vagy hibás."""
    ut = os.path.join(root, 'eszkozok', 'modell_szerepek.json')
    if not os.path.isfile(ut):
        return None
    try:
        with open(ut, encoding='utf-8') as f:
            adat = json.load(f)
        ki = {'szerkesztő'}
        for sor in adat.get('szerepek', []):
            ki.update(sor.get('kulcsszavak', []))
        return ki
    except (OSError, ValueError, AttributeError):
        return None


def _e45_fugg_lista(ertek):
    return [x.strip() for x in (ertek or '').split(',') if x.strip()]


def _e45_korok(gr):
    """gr: {csúcs: [szomszédok]}. A körben álló csúcsok halmaza (DFS, bármely hosszú kör)."""
    allapot, korben = {}, set()

    def be(u, ut):
        allapot[u] = 1
        ut.append(u)
        for v in gr.get(u, ()):
            if v not in gr:
                continue
            if allapot.get(v) == 1:
                korben.update(ut[ut.index(v):])
            elif v not in allapot:
                be(v, ut)
        ut.pop()
        allapot[u] = 2

    for u in sorted(gr):
        if u not in allapot:
            be(u, [])
    return korben


def _e45_brief_allapot(root, szal):
    """A szál briefjének `allapot` fejlécmezője; None, ha nincs brief."""
    fajlok = sorted(glob.glob(os.path.join(root, 'F%s_*_BRIEF.md' % szal)))
    if not fajlok:
        return None
    with open(fajlok[0], encoding='utf-8', newline='') as f:
        szoveg = f.read().replace('\r\n', '\n')
    fej = szoveg.split('\n---', 2)[0] if szoveg.startswith('---') else ''
    m = re.search(r'^allapot:\s*(\S+)', fej, re.M)
    return m.group(1) if m else ''


def _e45b_bemenet_hiba(root, bemenet):
    """None, ha a bemenet repón belüli, létező útvonal; különben a hiba szövege."""
    b = bemenet.strip()
    if not b:
        return 'a `bemenet` üres'
    if b.startswith(('/', '\\', '~')) or re.match(r'^[A-Za-z]:', b) or os.path.isabs(b) or re.search(r'(^|[\\/])appdata([\\/]|$)', b.lower()):
        return 'a `bemenet` (%s) abszolút vagy repón kívüli útvonal; a fájlt a repóba kell tenni' % b
    if '\\' in b:
        return 'a `bemenet` (%s) visszaperjelet tartalmaz; a szeparátor `/`' % b
    reszek = [x for x in b.split('/') if x]
    if '..' in reszek:
        return 'a `bemenet` (%s) kilép a repóból (`..`)' % b
    if not reszek or reszek[0] in ('.', '.git'):
        return 'a `bemenet` (%s) nem a repó tartalmára mutat (`.`, `.git`)' % b
    if not os.path.exists(os.path.join(root, *reszek)):
        return 'a `bemenet` (%s) nem létezik a repóban' % b
    return None


def _e45b_darab(sorok):
    """{(szal, lepes): a nem üres bemenet-sorok száma}"""
    d = {}
    for _, x in sorok or []:
        if x['bemenet'].strip():
            k = (x['szal'].strip(), x['lepes'].strip())
            d[k] = d.get(k, 0) + 1
    return d


def e45_bemenetek(root, lepes_allapot, base_ref, esemeny, ki):
    """F249: az `adat/terv_bemenetek.tsv` kapuja. `lepes_allapot`: {(szal, lepes): allapot} a terv_lepesek.tsv-ből."""
    def hiba(sor, uzenet):
        ki.append(Talalat('E45', SZINT['E45'], E45B_TABLA, sor, uzenet))

    ut = os.path.join(root, *E45B_TABLA.split('/'))
    sorok = None
    if os.path.isfile(ut):
        with open(ut, encoding='utf-8', newline='') as f:
            sorok = _e45_sorok(f.read(), E45B_OSZLOPOK)
        if sorok is None:
            hiba(0, 'a fejléc eltér a várttól: %s' % ', '.join(E45B_OSZLOPOK))
            return
        for n, d in sorok:
            kulcs = (d['szal'].strip(), d['lepes'].strip())
            if kulcs not in lepes_allapot:
                hiba(n, '%s/%s: a (szal, lepes) nincs az adat/terv_lepesek.tsv-ben' % kulcs)
            if not d['leiras'].strip():
                hiba(n, '%s/%s: a `leiras` üres' % kulcs)
            r = _e45b_bemenet_hiba(root, d['bemenet'])
            if r:
                hiba(n, '%s/%s: %s' % (kulcs + (r,)))
    if base_ref and esemeny != 'push':
        regi = _e43_git(root, 'show', '%s:%s' % (base_ref, E45B_TABLA))
        if regi is None:
            return   # az alapon még nincs tábla
        regi_sorok = _e45_sorok(regi, E45B_OSZLOPOK)
        if regi_sorok is None:
            hiba(0, 'az alap (%s) bemenet-táblájának fejléce eltér a várttól: az eltűnt bemenetek ellenőrzése nem futhatott' % base_ref)
            return
        ma = _e45b_darab(sorok)
        for kulcs, db in sorted(_e45b_darab(regi_sorok).items()):
            if lepes_allapot.get(kulcs, 'nyitott') in ('kesz', 'elvetve'):
                continue
            if ma.get(kulcs, 0) < db:
                hiba(0, '%s/%s: a lépés bemenete a mainhez képest eltűnt vagy üres (%d helyett %d sor); a lépés nem `kesz`/`elvetve`, '
                        'a bemenet nem törölhető' % (kulcs + (db, ma.get(kulcs, 0))))


def _e45t_kozos_utak(utak1, utak2):
    """Két task írható útjai közül a közösek: azonos út, vagy az egyik a másiknak mappa-előtagja."""
    ki = []
    for a in utak1:
        for b in utak2:
            if a == b:
                kozos = a
            elif a.endswith('/') and b.startswith(a):
                kozos = a
            elif b.endswith('/') and a.startswith(b):
                kozos = b
            else:
                continue
            if kozos not in ki:
                ki.append(kozos)
    return ki


def _e45t_mert_novekmeny(root):
    """{(szal, azonosito): mért növekmény ezer tokenben, felfelé kerekítve} a mérési TSV `session` soraiból
    (a legnagyobb `csucs - betajolas`); None, ha a TSV hiányzik. split('\\t'), nem csv; a `#` sorok és a fejléc kimaradnak."""
    ut = os.path.join(root, *E45T_MERES.split('/'))
    if not os.path.isfile(ut):
        return None
    with open(ut, encoding='utf-8', newline='') as f:
        sorok = [x for x in f.read().replace('\r\n', '\n').split('\n') if x and not x.startswith('#')]
    fej = sorok[0].split('\t') if sorok else []
    try:
        helyek = [fej.index(o) for o in ('szal', 'azonosito', 'tipus', 'csucs', 'betajolas')]
    except ValueError:
        return {}   # hibás fejléc: egyetlen hivatkozás sem mért
    ki = {}
    for x in sorok[1:]:
        m = x.split('\t')
        if len(m) <= max(helyek):
            continue
        szal, azon, tipus, csucs, betajolas = (m[i].strip() for i in helyek)
        if tipus != 'session' or not csucs.isdigit() or not betajolas.isdigit():
            continue
        novekmeny = -(-(int(csucs) - int(betajolas)) // 1000)
        ki[(szal, azon)] = max(novekmeny, ki.get((szal, azon), novekmeny))
    return ki


def e45_taskok(root, terv_sorok, lepes_allapot, ki):
    """KU11 (E45T): az `adat/terv_taskok.tsv` task-tábla kapuja. `terv_sorok`: a terv_lepesek.tsv sorai
    ([(sorszám, {oszlop: érték})]), `lepes_allapot`: {(szal, lepes): allapot}. A hiányzó tábla nem hiba.

    Szabályok: eltérő fejléc; hibás `task`-alak; a tervtáblában nem álló lépés; kétszer álló (szal, task); érvénytelen
    állapot; `kesz`/`elvetve` hivatkozás nélkül; `elvetve` döntés nélkül; üres `leiras`/`termek`; érvénytelen `gazda`;
    hibás `modell_effort`; üres `indok`; hibás `ellenorzo`; hibás `irhato`; önmagára mutató, nem létező vagy körös `fugg`; `kesz` task nem `kesz`
    előfeltétellel; két `nyitott` task átfedő írható útja, ha a függésgráfban egyik sem éri el a másikat.
    KU12.5: hibás alakú vagy 300k fölötti `kontextus_becsles`; `-` nem `kesz` / `elvetve` és nem `kulso:` soron; `Nk:TASK`
    mérés nélkül (nincs `session` sor, vagy nincs mérési TSV) vagy a mért növekménynél kisebb N; ismeretlen
    `gep_eroforras`. A párhuzam-halmazt a kapu nem nézi (a futtató dolga).
    KU14.1 (D54): hibás `vegrehajtas` (a `workflow_jovahagyas_or.vegrehajtas_bont` szerint: ismeretlen mód, hiányzó vagy
    plafon fölötti korlát, `javaslat:` idézettel, jóváhagyott `workflow*` idézet és dátum nélkül).
    """
    def hiba(sor, uzenet):
        ki.append(Talalat('E45', SZINT['E45'], E45T_TABLA, sor, uzenet))

    vegrehajtas_bont = _e19_modul('workflow_jovahagyas_or', 'workflow_jovahagyas_or.py').vegrehajtas_bont

    ut = os.path.join(root, *E45T_TABLA.split('/'))
    if not os.path.isfile(ut):
        return   # a task-tábla hiánya nem hiba (mint a terv_bemenetek.tsv-nél)
    with open(ut, encoding='utf-8', newline='') as f:
        sorok = _e45_sorok(f.read(), E45T_OSZLOPOK)
    if sorok is None:
        hiba(0, 'a fejléc eltér a várttól: %s' % ', '.join(E45T_OSZLOPOK))
        return
    kulcsok, ervenyes, lepes_taskok = {}, [], {}
    for n, d in sorok:
        szal, task = d['szal'].strip(), d['task'].strip()
        cim = '%s/%s' % (szal, task)
        if not E45T_TASK.match(task):
            hiba(n, '%s: hibás `task`-alak (%r; a task `<lépés>.<n>`, pl. `KI10.1`)' % (cim, task))
            continue
        lepes = task.rsplit('.', 1)[0]
        if (szal, lepes) not in lepes_allapot:
            hiba(n, '%s: a lépés (%s) nincs az adat/terv_lepesek.tsv-ben' % (cim, lepes))
            continue
        kulcs = (szal, task)
        if kulcs in kulcsok:
            hiba(n, '%s: a (szal, task) kétszer áll' % cim)
            continue
        kulcsok[kulcs] = d
        ervenyes.append((n, kulcs, lepes, d))
        lepes_taskok.setdefault((szal, lepes), []).append(kulcs)
    szerepek = _e45_szerepek(root)
    mert = _e45t_mert_novekmeny(root)
    for n, kulcs, lepes, d in ervenyes:
        cim = '%s/%s' % kulcs
        allapot = d['allapot'].strip()
        if allapot not in E45_ALLAPOTOK:
            hiba(n, '%s: érvénytelen állapot (%r; %s)' % (cim, allapot, ', '.join(E45_ALLAPOTOK)))
        elif allapot in ('kesz', 'elvetve') and not d['hivatkozas'].strip():
            hiba(n, '%s: `%s` hivatkozás nélkül (PR, commit, napló vagy döntés)' % (cim, allapot))
        elif allapot == 'elvetve' and not E45_DONTES.search(d['hivatkozas']):
            hiba(n, '%s: az `elvetve` DT-számot vagy a szerkesztő idézőjeles mondatát kéri a `hivatkozas`-ban' % cim)
        if not d['leiras'].strip():
            hiba(n, '%s: a `leiras` üres' % cim)
        if not d['termek'].strip():
            hiba(n, '%s: a `termek` üres' % cim)
        gazda = d['gazda'].strip()
        if not gazda or (szerepek is not None and gazda not in szerepek and not E45T_KULSO.match(gazda)):
            hiba(n, '%s: érvénytelen `gazda` (%r; a `eszkozok/modell_szerepek.json` kulcsszava vagy `kulso:<név>`)'
                    % (cim, gazda))
        me = d['modell_effort'].strip()
        if not (E45T_MODELL_EFFORT.match(me) or (me == '-' and E45T_KULSO.match(gazda))):
            hiba(n, '%s: hibás `modell_effort` (%r; `<opus|sonnet|haiku>/<low|medium|high|xhigh|max>`, `kulso:` gazdánál `-` is)'
                    % (cim, me))
        if not d['indok'].strip():
            hiba(n, '%s: az `indok` üres (egy olvasói mondat: miért ez a modell és effort)' % cim)
        becsles = d['kontextus_becsles'].strip()
        if becsles == '-':
            if allapot not in ('kesz', 'elvetve') and not E45T_KULSO.match(gazda):
                hiba(n, '%s: a `kontextus_becsles` `-` csak `kesz` / `elvetve` soron vagy `kulso:` gazdánál állhat' % cim)
        else:
            b = E45T_BECSLES.match(becsles)
            if not b:
                hiba(n, '%s: hibás `kontextus_becsles` (%r; `Nk`, `Nk:TASK` vagy `-`)' % (cim, becsles))
            elif int(b.group(1)) > E45T_BECSLES_MAX:
                hiba(n, '%s: a `kontextus_becsles` (%s) %dk fölött van' % (cim, becsles, E45T_BECSLES_MAX))
            elif b.group(2):
                alap = (kulcs[0], b.group(2))
                if mert is None:
                    hiba(n, '%s: a `kontextus_becsles` (%s) mérésre hivatkozik, de a %s hiányzik' % (cim, becsles, E45T_MERES))
                elif alap not in mert:
                    hiba(n, '%s: a `kontextus_becsles` (%s) nem mért alapra hivatkozik (a %s-ben nincs `session` sora a %s szálon)'
                            % (cim, becsles, E45T_MERES, kulcs[0]))
                elif int(b.group(1)) < mert[alap]:
                    hiba(n, '%s: a `kontextus_becsles` (%s) a mértnél kisebb (a %s mért növekménye %dk)'
                            % (cim, becsles, b.group(2), mert[alap]))
        eroforras = d['gep_eroforras'].strip()
        if eroforras not in E45T_EROFORRASOK:
            hiba(n, '%s: hibás `gep_eroforras` (%r; %s)' % (cim, eroforras, ', '.join(E45T_EROFORRASOK)))
        vegre = vegrehajtas_bont(d['vegrehajtas'])
        if vegre['hibak']:
            hiba(n, '%s: hibás `vegrehajtas`: %s' % (cim, '; '.join(vegre['hibak'])))
        tartalom_hibak = _e45t_tartalom_hibak(d['tartalom'])
        if tartalom_hibak:
            hiba(n, '%s: hibás `tartalom`: %s' % (cim, '; '.join(tartalom_hibak)))
        import shlex   # a kapu ugyanúgy bontja az ellenőrzőt, mint a futtató (`terv_futtat.py`)
        ell_szoveg = d['ellenorzo'].strip()
        try:
            ell = shlex.split(ell_szoveg)
        except ValueError:   # pl. lezáratlan idézőjel
            ell = []
        if '\\' in ell_szoveg or not ell or ell[0] != 'python' or len(ell) < 2:
            hiba(n, '%s: hibás `ellenőrző` (%r; `python <parancs> [kapcsoló]` kell)' % (cim, d['ellenorzo'].strip()))
        utak = _e45_fugg_lista(d['irhato'])
        if not utak:
            hiba(n, '%s: az `írható` üres' % cim)
        for u in utak:
            if u.startswith('/') or re.match(r'^[A-Za-z]:', u) or '..' in u or '\\' in u:
                hiba(n, '%s: hibás `írható` útvonal (%s): repón belüli, `/`-szeparált, abszolút és `..` nélkül' % (cim, u))
    # a függésgráf: a taskok `fugg`-je + a lépésszint öröklése (S lépés `fugg`-je F: S minden taskja F minden taskjától függ)
    terv_fugg = {}
    for _, d in terv_sorok or []:
        terv_fugg[(d['szal'].strip(), d['lepes'].strip())] = _e45_fugg_lista(d['fugg'])
    gr = {}
    for n, kulcs, lepes, d in ervenyes:
        szal, cim = kulcs[0], '%s/%s' % kulcs
        elofeltetelek = []
        for f in _e45_fugg_lista(d['fugg']):
            if f == kulcs[1]:
                hiba(n, '%s: a `fugg` önmagára mutat' % cim)
            elif (szal, f) not in kulcsok:
                hiba(n, '%s: a `fugg` (%s) nem létező taskra mutat a(z) %s szálban' % (cim, f, szal))
            else:
                elofeltetelek.append((szal, f))
                f_allapot = kulcsok[(szal, f)]['allapot'].strip()
                if d['allapot'].strip() == 'kesz' and f_allapot != 'kesz':
                    hiba(n, '%s: `kesz` task nem `kesz` előfeltételre (%s: %s) mutat' % (cim, f, f_allapot))
        # a lépésszint öröklése tranzitív: S `fugg`-je F és F `fugg`-je G esetén S minden taskja G minden taskjától is függ,
        # akkor is, ha F-nek nincs taskja; a bejárás a bejárt lépéseket jegyzi, körös lépésgráfon is megáll
        latott_lepesek, verem = set(), list(terv_fugg.get((szal, lepes), ()))
        while verem:
            f = verem.pop()
            if f in latott_lepesek:
                continue
            latott_lepesek.add(f)
            verem += terv_fugg.get((szal, f), ())
        for f in sorted(latott_lepesek):
            for k2 in lepes_taskok.get((szal, f), ()):
                if k2 != kulcs and k2 not in elofeltetelek:
                    elofeltetelek.append(k2)
        gr[kulcs] = elofeltetelek
    korben = _e45_korok(gr)   # a körös gráf nem akaszthat: a DFS a bejárt csúcsokat jegyzi
    if korben:
        elso = min(n for n, kulcs, lepes, d in ervenyes if kulcs in korben)
        hiba(elso, 'kör a `fugg`-ben: %s' % ', '.join('%s/%s' % k for k in sorted(korben)))

    def eleri(a, b):
        latott, verem = set(), [a]
        while verem:
            u = verem.pop()
            if u in latott:
                continue
            latott.add(u)
            for v in gr.get(u, ()):
                if v == b:
                    return True
                if v not in latott:
                    verem.append(v)
        return False

    nyitott = [(n, kulcs, d) for n, kulcs, lepes, d in ervenyes if d['allapot'].strip() == 'nyitott']
    for i in range(len(nyitott)):
        for j in range(i + 1, len(nyitott)):
            n1, k1, d1 = nyitott[i]
            n2, k2, d2 = nyitott[j]
            kozos = _e45t_kozos_utak(_e45_fugg_lista(d1['irhato']), _e45_fugg_lista(d2['irhato']))
            if not kozos or eleri(k1, k2) or eleri(k2, k1):
                continue
            hiba(min(n1, n2), 'átfedés: %s és %s írható útjai közösek (%s), és a függésgráfban egyik sem éri el a másikat'
                            % ('%s/%s' % k1, '%s/%s' % k2, ', '.join(kozos)))

def e45i_lepesek(szoveg):
    """A `lepesek` mező lépései soronként (`1. …`, `2. …`); None, ha nem legalább két, 1-től hézag nélkül számozott, nem üres
    lépés. Lépésjel az `N. ` (1-2 jegyű) a mező elején vagy `.`, `;`, `!`, `?`, `)` utáni szóköz mögött; a mondaton belüli
    sorszám (pl. „a 10. folt”) nem lépésjel."""
    s = (szoveg or '').strip()
    jelek = [m for m in E45I_LEPESJEL.finditer(s) if not E45I_DATUM_ELO.search(s[:m.start()])]
    if len(jelek) < 2 or jelek[0].start() != 0 or [int(m.group(1)) for m in jelek] != list(range(1, len(jelek) + 1)):
        return None
    ki = []
    for i, m in enumerate(jelek):
        vege = jelek[i + 1].start() if i + 1 < len(jelek) else len(s)
        if not s[m.end():vege].strip(' ;,'):
            return None
        ki.append(s[m.start():vege].strip())
    return ki


def e45i_sor_hibak(d):
    """[(mező, üzenet)] egy indítási sor mezőire; üres lista: hibátlan."""
    ki = []
    for mezo in E45I_OSZLOPOK:
        v = d[mezo].strip()
        if v in ('', '-'):
            ki.append((mezo, 'a `%s` üres vagy `-`' % mezo))
        elif mezo == 'lepesek' and e45i_lepesek(v) is None:
            ki.append((mezo, 'a `lepesek` nem „1. … 2. …” számozású (legalább két, hézag nélkül egymást követő lépés)'))
        elif mezo == 'lepesek' and any(len(E45I_SZO.findall(x)) < 2 for x in e45i_lepesek(v)):
            ki.append((mezo, 'a `lepesek` egyik lépése két (legalább kétbetűs) szónál rövidebb'))
        elif mezo == 'megallas' and len(E45I_SZO.findall(v)) < 2:
            ki.append((mezo, 'a `megallas` (%r) két (legalább kétbetűs) szónál rövidebb' % v))
        elif mezo == 'hely_gb' and not re.match(r'^[0-9]+$', v):
            ki.append((mezo, 'a `hely_gb` (%r) nem nemnegatív egész' % v))
        elif mezo == 'keret_szazalek' and not (re.match(r'^[0-9]+$', v) and 1 <= int(v) <= E45I_KERET_MAX):
            ki.append((mezo, 'a `keret_szazalek` (%r) nem 1 és %d közti egész' % (v, E45I_KERET_MAX)))
        elif mezo == 'bemenet' and not E45I_VALTOZAT.search(v):
            ki.append((mezo, 'a `bemenet`-ben nincs változat (commit-hash, `fej:<ág>` vagy `#PR`)'))
    return ki


def e45i_olvas(root):
    """Az indítási tábla vizsgálata; a kapu és a `terv_futtat.py` közös helye. None, ha nincs tábla; False, ha hibás a
    fejléce; különben {(szal, task): {'sor': n, 'adat': {...}, 'hibak': [(sorszám, mező, üzenet)]}}. Hibás a kettős
    kulcs és a terv_taskok-ban nem álló (szal, task) is (a hibás fejlécű task-táblánál ezt az E45T jelzi)."""
    ut = os.path.join(root, *E45I_TABLA.split('/'))
    if not os.path.isfile(ut):
        return None
    with open(ut, encoding='utf-8-sig', newline='') as f:
        szoveg = f.read()
    sorok = _e45_sorok(szoveg, E45I_OSZLOPOK)
    if sorok is None:
        return False
    nyers = szoveg.replace('\r\n', '\n').split('\n')
    taskok = set()
    task_ut = os.path.join(root, *E45T_TABLA.split('/'))
    if os.path.isfile(task_ut):
        with open(task_ut, encoding='utf-8', newline='') as f:
            task_sorok = _e45_sorok(f.read(), E45T_OSZLOPOK)
        taskok = None if task_sorok is None else {(d['szal'].strip(), d['task'].strip()) for _, d in task_sorok}
    ki = {}
    for n, d in sorok:
        d = {k: v.strip() for k, v in d.items()}
        kulcs = (d['szal'], d['task'])
        if kulcs in ki:
            ki[kulcs]['hibak'].append((n, 'kulcs', 'a (szal, task) kétszer áll'))
            continue
        hibak = [(n, mezo, u) for mezo, u in e45i_sor_hibak(d)]
        oszlopok = len(nyers[n - 1].split('\t'))
        if oszlopok != len(E45I_OSZLOPOK):
            hibak.append((n, 'oszlopszám', 'a sor %d oszlopos (%d kell)' % (oszlopok, len(E45I_OSZLOPOK))))
        if taskok is not None and kulcs not in taskok:
            hibak.append((n, 'kulcs', 'a (szal, task) nincs az %s-ben' % E45T_TABLA))
        ki[kulcs] = {'sor': n, 'adat': d, 'hibak': hibak}
    return ki


def _e45i_eltunt_sorok(root, vizsgalat, base_ref, ki):
    """Az alaphoz (`base_ref`) képest eltűnt indítási sor (vagy az egész tábla), miközben a task a mostani task-táblában
    `nyitott`: HIBA. `vizsgalat`: a mostani tábla vizsgálata (None: nincs tábla)."""
    def hiba(uzenet):
        ki.append(Talalat('E45', SZINT['E45'], E45I_TABLA, 0, uzenet))

    regi = _e43_git(root, 'show', '%s:%s' % (base_ref, E45I_TABLA))
    if regi is None:
        return   # az alapon még nincs tábla
    regi_sorok = _e45_sorok(regi.lstrip('\ufeff'), E45I_OSZLOPOK)
    if regi_sorok is None:
        hiba('az alap (%s) indítási táblájának fejléce eltér a várttól: az eltűnt sorok ellenőrzése nem futhatott' % base_ref)
        return
    task_ut = os.path.join(root, *E45T_TABLA.split('/'))
    if not os.path.isfile(task_ut):
        return
    with open(task_ut, encoding='utf-8', newline='') as f:
        task_sorok = _e45_sorok(f.read(), E45T_OSZLOPOK)
    nyitott = {(d['szal'].strip(), d['task'].strip()) for _, d in task_sorok or [] if d['allapot'].strip() == 'nyitott'}
    for kulcs in sorted({(d['szal'].strip(), d['task'].strip()) for _, d in regi_sorok}):
        if kulcs in nyitott and kulcs not in (vizsgalat or {}):
            hiba('%s/%s: a task indítási sora a mainhez képest eltűnt, pedig a task `nyitott`' % kulcs)


def e45_inditas(root, ki, base_ref=None, esemeny=''):
    """Az `adat/terv_inditas.tsv` kapuja (E45 része). A tábla hiánya nem hiba, a nyitott task sorának eltűnése az igen."""
    vizsgalat = e45i_olvas(root)
    if base_ref and esemeny != 'push' and vizsgalat is not False:
        _e45i_eltunt_sorok(root, vizsgalat, base_ref, ki)
    if vizsgalat is None:
        return
    if vizsgalat is False:
        ki.append(Talalat('E45', SZINT['E45'], E45I_TABLA, 0, 'a fejléc eltér a várttól: %s' % ', '.join(E45I_OSZLOPOK)))
        return
    for kulcs, v in vizsgalat.items():
        for n, _, uzenet in v['hibak']:
            ki.append(Talalat('E45', SZINT['E45'], E45I_TABLA, n, '%s/%s: %s' % (kulcs + (uzenet,))))


def e45_terv_lepesek(fajlok=None, root=None, base_ref=None, esemeny=''):
    root = root or ROOT
    tabla_ut = os.path.join(root, *E45_TABLA.split('/'))
    if not os.path.isfile(tabla_ut):
        if os.path.isfile(os.path.join(root, 'IRANY.md')):
            return [Talalat('E45', SZINT['E45'], E45_TABLA, 0, 'hiányzik a terv-lépések táblája')]
        return []   # nem ennek a repónak a szerkezete (pl. a szabály-tesztek ideiglenes gyökere)
    ki = []

    def hiba(sor, uzenet):
        ki.append(Talalat('E45', SZINT['E45'], E45_TABLA, sor, uzenet))

    with open(tabla_ut, encoding='utf-8', newline='') as f:
        sorok = _e45_sorok(f.read())
    if sorok is None:
        hiba(0, 'a fejléc eltér a várttól: %s' % ', '.join(E45_OSZLOPOK))
        return ki
    latott, szalak = set(), {}
    lepes_allapot = {(d['szal'].strip(), d['lepes'].strip()): d['allapot'] for _, d in sorok}
    for n, d in sorok:
        kulcs = (d['szal'].strip(), d['lepes'].strip())
        cim = '%s/%s' % kulcs
        if not kulcs[0] or not kulcs[1]:
            hiba(n, 'üres `szal` vagy `lepes`')
            continue
        if kulcs in latott:
            hiba(n, '%s: a (szal, lepes) kétszer áll' % cim)
        latott.add(kulcs)
        if d['allapot'] not in E45_ALLAPOTOK:
            hiba(n, '%s: érvénytelen állapot (%r; %s)' % (cim, d['allapot'], ', '.join(E45_ALLAPOTOK)))
        if not d['leiras'].strip():
            hiba(n, '%s: a `leiras` üres' % cim)
        if d['sorrend'].strip() not in E45_SORRENDEK:
            hiba(n, '%s: érvénytelen `sorrend` (%r; üres, utana vagy kiadas_utan)' % (cim, d['sorrend']))
        if d['allapot'] in ('kesz', 'elvetve') and not d['hivatkozas'].strip():
            hiba(n, '%s: `%s` hivatkozás nélkül (PR, commit, napló vagy döntés)' % (cim, d['allapot']))
        if d['allapot'] == 'elvetve' and not E45_DONTES.search(d['hivatkozas']):
            hiba(n, '%s: az `elvetve` DT-számot vagy a szerkesztő idézőjeles mondatát kéri a `hivatkozas`-ban' % cim)
        szalak.setdefault(kulcs[0], []).append((n, kulcs[1], d['allapot']))
    megengedett_szerep = _e45_szerepek(root)
    for n, d in sorok:
        kulcs = (d['szal'].strip(), d['lepes'].strip())
        if not kulcs[0] or not kulcs[1]:
            continue
        cim = '%s/%s' % kulcs
        szerep = d['szerep'].strip()
        if szerep and megengedett_szerep is not None and szerep not in megengedett_szerep:
            hiba(n, '%s: érvénytelen `szerep` (%r; a `eszkozok/modell_szerepek.json` kulcsszava vagy `szerkesztő`)' % (cim, szerep))
        for f in _e45_fugg_lista(d['fugg']):
            if f == kulcs[1]:
                hiba(n, '%s: a `fugg` önmagára mutat' % cim)
            elif (kulcs[0], f) not in lepes_allapot:
                hiba(n, '%s: a `fugg` (%s) nem létező lépésre mutat a(z) %s szálban' % (cim, f, kulcs[0]))
            elif d['allapot'] == 'kesz' and lepes_allapot[(kulcs[0], f)] != 'kesz':
                hiba(n, '%s: `kesz` lépés nem `kesz` előfeltételre (%s: %s) mutat' % (cim, f, lepes_allapot[(kulcs[0], f)]))
            elif d['allapot'] == 'nyitott' and lepes_allapot[(kulcs[0], f)] == 'elvetve':
                hiba(n, '%s: `nyitott` lépés `elvetve` előfeltételre (%s) mutat; újra kell kötni' % (cim, f))
    gr = {}
    for _, d in sorok:
        kulcs = (d['szal'].strip(), d['lepes'].strip())
        if kulcs[0] and kulcs[1]:
            gr[kulcs] = [(kulcs[0], f) for f in _e45_fugg_lista(d['fugg']) if f != kulcs[1]]
    korben = _e45_korok(gr)
    if korben:
        elso = min(n for n, d in sorok if (d['szal'].strip(), d['lepes'].strip()) in korben)
        hiba(elso, 'kör a `fugg`-ben: %s' % ', '.join('%s/%s' % k for k in sorted(korben)))
    for szal, lepesek in sorted(szalak.items()):
        brief = _e45_brief_allapot(root, szal)
        if brief is None:
            hiba(lepesek[0][0], 'a `%s` szálnak nincs briefje (F%s_*_BRIEF.md): a `szal` a brief száma' % (szal, szal))
        elif brief == 'lezarva':
            for n, lepes, allapot in lepesek:
                if allapot == 'nyitott':
                    hiba(n, 'a(z) F%s szál le van zárva (`allapot: lezarva`), de a `%s` lépés még nyitott' % (szal, lepes))
    if base_ref and esemeny != 'push':
        if _e43_git(root, 'rev-parse', '--verify', '-q', '%s^{commit}' % base_ref) is None:
            hiba(0, 'a(z) %s alap nem oldható fel: a törölt lépések ellenőrzése nem futhatott' % base_ref)
            return ki
        regi = _e43_git(root, 'show', '%s:%s' % (base_ref, E45_TABLA))
        regi_sorok = None
        if regi is not None:
            regi_sorok = _e45_sorok(regi)
            if regi_sorok is None:
                regi_sorok = _e45_sorok(regi, E45_OSZLOPOK_REGI)   # a régi, 6 oszlopos fejléc is elfogadott
        if regi is not None and regi_sorok is None:
            hiba(0, 'az alap (%s) táblájának fejléce eltér a várttól: a törölt lépések ellenőrzése nem futhatott' % base_ref)
        regi_kulcsok = set()
        for _, d in regi_sorok or []:
            kulcs = (d['szal'].strip(), d['lepes'].strip())
            regi_kulcsok.add(kulcs)
            if kulcs not in latott:
                hiba(0, '%s/%s: a lépés a mainhez képest törölve; nem törölhető, `elvetve`-re kell állítani döntés-hivatkozással' % kulcs)
        if regi_sorok is not None:
            for n, d in sorok:
                kulcs = (d['szal'].strip(), d['lepes'].strip())
                if kulcs in regi_kulcsok or not kulcs[0] or not kulcs[1]:
                    continue
                for mezo in ('kesz_merce', 'szerep'):
                    if not d[mezo].strip():
                        hiba(n, '%s/%s: az új lépés `%s` mezője üres (kötelező az alaphoz képest új sorban)' % (kulcs + (mezo,)))
    e45_bemenetek(root, lepes_allapot, base_ref, esemeny, ki)
    e45_taskok(root, sorok, lepes_allapot, ki)
    e45_inditas(root, ki, base_ref, esemeny)
    return ki


SZINT['E45'] = 'HIBA'
FAJLSZINTU_SZABALYOK.add('E45')
SZABALY_LEIRAS['E45'] = ('a futó szálak terv- és záró-lista-lépései (`adat/terv_lepesek.tsv`) nem tűnhetnek el: a mainhez képest törölt lépés, '
                         'hivatkozás nélküli `kesz`/`elvetve`, DT-hivatkozás nélküli `elvetve` és lezárt (`allapot: lezarva`) brief szálának '
                         '`nyitott` lépése HIBA; feladatgráf (D40): a `fugg` nem létező, önmagára mutató vagy körös, `kesz` sor nem `kesz`, '
                         '`nyitott` sor `elvetve` előfeltétellel; az alaphoz képest új sor üres `kesz_merce`/`szerep` mezővel; érvénytelen `szerep`: HIBA; '
                         'az `adat/terv_bemenetek.tsv` (F249): a (szal, lepes) nincs a lépés-táblában, a bemenet nem repón '
                         'belüli létező útvonal, vagy a nem `kesz`/`elvetve` lépés bemenet-sora a mainhez képest eltűnt vagy üres: HIBA; '
                         'az `adat/terv_taskok.tsv` (KU11): hibás fejléc, task-alak vagy lépés, kettős kulcs, hibás `modell_effort`, üres `indok`, üres vagy nem `python` ellenőrző, '
                         'hibás alakú, 300k fölötti, a mért növekménynél kisebb vagy nem mért alapra hivatkozó `kontextus_becsles`, `-` nyitott, nem `kulso:` soron, ismeretlen `gep_eroforras`, '
                         'hibás írható út, önmagára, nem létezőre mutató vagy körös `fugg`, és két `nyitott` task átfedő írható útja '
                         'függésgráfbeli sorrend nélkül: HIBA; az `adat/terv_inditas.tsv` indítási tábla: hibás fejléc, kettős vagy nem létező (szal, task), '
                         'üres vagy `-` mező, nem „1. … 2. …” számozású `lepesek`, hibás `hely_gb` vagy `keret_szazalek`, változat nélküli `bemenet`, két szónál rövidebb lépés vagy `megallas`, nem hétoszlopos sor, és az alaphoz képest eltűnt indítási sor `nyitott` task mellett: HIBA')



# ---------------------------------------------------------------------------
# E46 -- a lapgenerátor modultérképe naprakész (F250)
# ---------------------------------------------------------------------------
# A generátor-gazda induláskor a gépi modultérképet olvassa (`eszkozok/lapgen/TERKEP.md`), nem a kódot; a térkép
# akkor ér valamit, ha nem avul el átadáskor. A kapu minden futásban újragenerálja (`eszkozok/lapgen_terkep.py`, csak
# AST és a sablontábla, gyors) és összeveti a commitolt fájllal; eltérésnél HIBA a javító paranccsal. Nem méri, hogy
# a térkép elég-e az eligazodáshoz (a tartalma gépi, ítélet nincs benne).

def _lapgen_terkep_modul():
    """A lapgen_terkep modul (a kód mellől, nem a -- tesztben átállított -- ROOT-ból)."""
    eszkozok = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if eszkozok not in sys.path:
        sys.path.insert(0, eszkozok)
    import lapgen_terkep
    return lapgen_terkep


def e46_lapgen_terkep(fajlok=None, root=None):
    root = root or ROOT
    T = _lapgen_terkep_modul()
    # a csomag és a sablontábla közül egyik sincs: nem ennek a repónak a szerkezete (pl. a szabály-tesztek ideiglenes
    # gyökere), az ellenoriz() None-t ad; ha csak az egyik hiányzik (átnevezés), HIBA, nem néma zöld
    try:
        hiba = T.ellenoriz(root)
    except (SyntaxError, OSError, ValueError) as e:
        hiba = 'a térkép nem generálható (%s: %s); javítsd, majd futtasd: %s' % (type(e).__name__, e, T.PARANCS)
    return [Talalat('E46', SZINT['E46'], T.KIMENET, 0, hiba)] if hiba else []


SZINT['E46'] = 'HIBA'
FAJLSZINTU_SZABALYOK.add('E46')
SZABALYOK_FUGGVENYEI['E46'] = e46_lapgen_terkep
SZABALY_LEIRAS['E46'] = ('a lapgenerátor gépi modultérképe (`eszkozok/lapgen/TERKEP.md`, F250) egyezik a '
                         '`python eszkozok/lapgen_terkep.py` kimenetével: a hiányzó vagy elavult térkép HIBA, az üzenet '
                         'a javító parancsot adja (`--ir`)')


# ---------------------------------------------------------------------------
# E47 -- a küszöb alatti lexikonmotívumokkal nem foglalkozunk: a küszöb-tábla naprakész (DT-F241rs)
# ---------------------------------------------------------------------------
# A szerkesztő, 2026-12-04: „hangsúlyozom , amely lexikon cikkek nem érték el a határt azokkal nem kell foglalkozni”.
# A szabály eddig csak a chatben élt, és cserénként elveszett. A gépi tény: `adat/lap_kuszob.tsv` (minden lexikonlapos
# motívumra: a fő előfordulás és az elérte-e a ⭐ 3+ küszöböt), amit az `eszkozok/kuszob.py --ir` ír. A kapu minden
# futásban újraszámolja és összeveti; eltérés (új lap, megváltozott fő előfordulás, kézi szerkesztés) HIBA, így a
# frissítés nem átadón múlik. Nem méri, hogy a munka-felmérések tényleg kihagyják-e a „nem” sorokat (ez a felmérés
# dolga, a táblát olvasva), és a küszöb alatti motívum lexikonstátuszát sem érinti (a szerkesztőé, DT938).

def _kuszob_modul():
    """A kuszob modul (a kód mellől, nem a -- tesztben átállított -- ROOT-ból)."""
    eszkozok = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if eszkozok not in sys.path:
        sys.path.insert(0, eszkozok)
    import kuszob
    return kuszob


def e47_lap_kuszob(fajlok=None, root=None):
    root = root or ROOT
    # nem ennek a repónak a szerkezete (pl. a szabály-tesztek ideiglenes gyökere): nincs mit mérni
    if not os.path.isfile(os.path.join(root, 'adat', 'motivumok.tsv')) or             not os.path.isfile(os.path.join(root, 'adat', 'elofordulasok.tsv')):
        return []
    K = _kuszob_modul()
    try:
        elt = K.lap_kuszob_elteresek(root)
    except Exception as e:
        elt = ['a tábla nem számolható (%s: %s)' % (type(e).__name__, e)]
    return [Talalat('E47', SZINT['E47'], K.LAP_KUSZOB_TABLA.replace(os.sep, '/'), 0,
                    '%s. A szabály: %s. Javítás: python eszkozok/kuszob.py --ir' % (e, K.KUSZOB_SZABALY))
            for e in elt]


SZINT['E47'] = 'HIBA'
FAJLSZINTU_SZABALYOK.add('E47')
SZABALYOK_FUGGVENYEI['E47'] = e47_lap_kuszob
SZABALY_LEIRAS['E47'] = ('a küszöb-tábla (`adat/lap_kuszob.tsv`) egyezik az `eszkozok/kuszob.py` mai adatból számolt '
                         'értékével: minden lexikonlapos motívumnak van sora (fő előfordulás, elérte-e a ⭐ 3+ küszöböt, '
                         'proveniencia); az eltérés HIBA, az üzenet kimondja: küszöb alatti motívumért nem készül munka')


# ---------------------------------------------------------------------------
# E48 -- az átadó önálló: nem utalhat korábbi átadóra munkautasításként (F264)
# ---------------------------------------------------------------------------
# Mért (2026-12-05): a Z16 7. átadója a 6. és az 5. átadóra utalt vissza („Irányadó: …, a 6. átadó, az 5. átadó »Munkamód«
# szakasza”), így minden új gazda egyre hosszabb láncot olvasott be (9 gazda, 8 átadó egy nap alatt). A kapu a diffben
# érintett `naplok/*atado*` fájlt (kis- és nagybetűvel) méri: nem hivatkozhat másik átadó fájlra („…_ATADO_6.md”) és nem
# nevezhet meg másik átadót sorszámmal („a 6. átadó”) vagy általánosan („az előző/korábbi átadó”). A jelentés, a döntésfájl és
# a brief hivatkozása szabad; a szükséges munkamódot az átadó maga tartalmazza. Történeti utalás: a sor végén
# `<!-- atado-tortenet -->` jelölő. Nem méri, hogy az átadó tartalmilag teljes-e (a szabály: CSAPDAK.md „Az átadó önálló”).

E48_ATADO_FAJL = re.compile(r'(?:^|/)naplok/[^/]*atado[^/]*\.md$', re.IGNORECASE)
E48_FAJLNEV_HIVATKOZAS = re.compile(r'[\w.\-]*atado[\w.\-]*\.md|\b(?:[A-Za-z]\w*_)?atado_\w+', re.IGNORECASE)
E48_SORSZAMOS = re.compile(r'(?<!ez a )(?<!jelen )\b\d+\.\s*(?:gazda\s+)?átadó\w*', re.IGNORECASE)
E48_ALTALANOS = re.compile(r'\b(?:az\s+)?(?:előző|korábbi|előbbi|legutóbbi|megelőző)\s+átadó\w*', re.IGNORECASE)
E48_LISTAJEL = re.compile(r'^\s*(?:[-*]\s+|\d+\.\s+)')
E48_TORTENET_JELOLO = '<!-- atado-tortenet -->'
# Hatókör (az integrátor, 2026-12-05, DT920): csak az az átadó számít, amelynek első commitja a kapu bevezetése (2026-12-06 00:00, helyi
# idő) utáni; a régi átadókat (és a ma futó ágak átadóit) a kapu visszamenőleg nem buktatja. A még nem commitolt fájl új.
E48_KUSZOB = datetime.datetime(2026, 12, 6, 0, 0, 0)


def _e48_elso_commit(root, rel):
    """A fájl első (hozzáadó) commitjának ideje (datetime, helyi idő), vagy None, ha nincs commit (új fájl) vagy a git nem olvasható."""
    try:
        p = subprocess.run(['git', 'log', '--diff-filter=A', '--format=%ct', '--', rel], cwd=root, capture_output=True,
                           text=True, timeout=60)
    except (OSError, subprocess.SubprocessError):
        return None
    if p.returncode != 0:
        return None
    ido = [int(x) for x in p.stdout.split() if x.isdigit()]
    return datetime.datetime.fromtimestamp(min(ido)) if ido else None


def e48_atado_onallo(fajlok=None, root=None):
    root = root or ROOT
    if not fajlok or '__TELJES__' in fajlok:
        return []   # csak a diffben érintett átadóra fut; a régi átadókat a teljes futás nem bünteti
    ki = []
    for relut in fajlok:
        rel = relut.replace('\\', '/')
        if not E48_ATADO_FAJL.search(rel):
            continue
        sajat = rel.rsplit('/', 1)[-1].lower()
        elso = _e48_elso_commit(root, rel)
        if elso is not None and elso < E48_KUSZOB:
            continue   # a kapu bevezetése előtti átadó
        try:
            with open(os.path.join(root, *rel.split('/')), encoding='utf-8') as f:
                sorok = f.read().splitlines()
        except (IOError, OSError):
            continue
        for i, sor in enumerate(sorok, 1):
            if (i == 1 and sor.lstrip().startswith('#')) or E48_TORTENET_JELOLO in sor:
                continue   # csak az első sor (a cím) mentes; a további fejezetcímek is utalhatnak
            sor = E48_LISTAJEL.sub('', sor)   # a számozott lista jele („4. Átadó előtt: …”) nem sorszámos utalás
            talalt = [m.group(0) for m in E48_FAJLNEV_HIVATKOZAS.finditer(sor)
                      if m.group(0).lower() != sajat and '_brief' not in m.group(0).lower()
                      and not sajat.startswith(m.group(0).lower().rstrip('.md'))]
            talalt += [m.group(0) for m in E48_SORSZAMOS.finditer(sor)]
            talalt += [m.group(0) for m in E48_ALTALANOS.finditer(sor)]
            if talalt:
                ki.append(Talalat('E48', SZINT['E48'], rel, i,
                                  'az átadó korábbi átadóra utal (%s): az átadó önálló, a szükséges munkamódot maga '
                                  'tartalmazza (jelentésre és döntésfájlra hivatkozni szabad; történeti utalás: sor végén `%s`)'
                                  % (', '.join(talalt[:3]), E48_TORTENET_JELOLO)))
    return ki


SZINT['E48'] = 'HIBA'
FAJLSZINTU_SZABALYOK.add('E48')
SZABALYOK_FUGGVENYEI['E48'] = e48_atado_onallo
SZABALY_LEIRAS['E48'] = ('a diffben érintett átadó (`naplok/*atado*`, kis- és nagybetűvel) nem utalhat korábbi átadóra '
                         'munkautasításként (másik átadó fájlneve, „a 6. átadó”, „az előző átadó”): az átadó önálló; '
                         'a jelentésre és a döntésfájlra hivatkozni szabad (F264)')


# ---------------------------------------------------------------------------
# E49 -- folt-kapu: javítósor csak okhoz kötve, számlálóval igazolva (F294)
# ---------------------------------------------------------------------------
# A szerkesztő, 2026-12-10: „de én sosem ezt kértem , hanem hogy a generátor javuljon”. A szabály egy helye: `CSAPDAK.md`
# „Az ok javul, nem a lap”. A logika az `eszkozok/folt_kapu.py`-ban (a CLI-je a számlálót is futtatja: `--futtat`);
# itt csak a base..head hívás. HIBA, ha a diff a leltározott javítótáblába vagy kódbeli javítószótárba új kulcsot hoz,
# és az nincs okhoz kötve (`adat/javitosor_ok.tsv`), vagy az oka (`adat/hibaokok.tsv`) számláló, `utana` vagy
# proveniencia nélkül áll, vagy `egyedi`, de a számláló több előfordulást mért, mint ahány sor hozzá kötött.
# Hatály: a kapu merge-e utáni új sorok (a base-ben álló kulcs nem új); a számlálót a kapu nem futtatja.
# KI16-K (a szerkesztő, 2026-12-22: „Védjük ki!”): a számláló hatóköre, a befagyasztott leltár, a kivételtáblák, a meglévő
# sor módosítása és a jelentés első sora is (`folt_kapu.vizsgalat`); a JELZÉS-eket csak a CLI írja ki.

def _folt_kapu_modul():
    eszkozok = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if eszkozok not in sys.path:
        sys.path.insert(0, eszkozok)
    import folt_kapu
    return folt_kapu


def e49_folt_kapu(base_ref, head_ref, esemeny='', root=None):
    """E49: a diff új javítósorai okhoz kötve, az ok számlálóval (F294)."""
    root = root or ROOT
    if not base_ref or not head_ref or esemeny == 'push':
        return []
    FK = _folt_kapu_modul()
    try:
        hibak = FK.ellenoriz(base_ref, head_ref, root)
    except FK.GitHiba as e:
        return [Talalat('E49', SZINT['E49'], 'eszkozok/folt_kapu.py', 0, 'a kapu nem mérhet: %s' % e)]
    return [Talalat('E49', SZINT['E49'], f, n, u) for f, n, u in hibak]


# ---------------------------------------------------------------------------
# E50 -- a szerkesztő szó szerinti idézetét rövidítés nem érintheti (F295)
# ---------------------------------------------------------------------------
# A szerkesztő, 2026-12-10: „ilyen ne történhet meg hogy a saját szavaimat karcsúsitod”. Mért kár: a 11-03-i kérése
# az F243 karcsúsításakor félig kiesett, mert az ellenőrzés a szabály nevét nézte, nem a tartalmát. A kapu a védett
# szabályfájlok (CLAUDE.md, IRANY.md, MUNKAMENET.md, CSAPDAK.md, DONTESEK.md, naplok/F*_IRANYITAS.md, briefek) diffjében
# a szerkesztőhöz kötött „…” idézetet keresi (`eszkozok/szerkesztoi_idezet.py`): ha kiesik vagy megváltozik, HIBA, kivéve ha
# szó szerint, teljes egészében megmarad másik fájlban ÉS a régi hely hivatkozik rá. Nem méri a jelöletlenül átvett vagy
# átfogalmazott kérést, a több sorra tört idézetet és az eredeti idézés hűségét. Szabály: `CSAPDAK.md` „A szerkesztő mondata
# nem rövidíthető”.

def _szerkesztoi_idezet_modul():
    """A szerkesztoi_idezet modul (a kód mellől, nem a -- tesztben átállított -- ROOT-ból)."""
    eszkozok = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if eszkozok not in sys.path:
        sys.path.insert(0, eszkozok)
    import szerkesztoi_idezet
    return szerkesztoi_idezet


def e50_szerkesztoi_idezet(base_ref, head_ref, root=None):
    """E50: a base..head diffben védett fájlból elveszett szerkesztői idézet. Base/head nélkül (--teljes) nincs mit mérni."""
    if not base_ref or not head_ref:
        return []
    M = _szerkesztoi_idezet_modul()
    try:
        hibak = M.repo_hibak(base_ref, head_ref, gyoker=root or ROOT)
    except RuntimeError:
        return []   # a ref nem oldható fel (pl. a futtató önteszt ál-refjei): nincs diff, nincs mit mérni (mint az E5)
    return [Talalat('E50', SZINT['E50'], fajl, 0,
                    'a szerkesztő idézete kiesett vagy megváltozott (%s): „%s”; a mondat a szabályhelyére költözik, '
                    'változatlanul, a régi hely hivatkozik rá (CSAPDAK.md „A szerkesztő mondata nem rövidíthető”)'
                    % (ok, q[:100])) for fajl, q, ok in hibak]


SZINT['E49'] = 'HIBA'
FAJLSZINTU_SZABALYOK.add('E49')
SZABALY_LEIRAS['E49'] = ('folt-kapu: a leltározott javítótábla vagy kódbeli javítószótár új sora (új kulcsa) csak okhoz kötve '
                         '(`adat/javitosor_ok.tsv`) mehet be, az ok (`adat/hibaokok.tsv`) kitöltött számlálóval, `utana` értékkel '
                         'és provenienciával; `egyedi` oknál a számláló `elotte` értéke legfeljebb a kötött sorok száma. Hatály: '
                         'a kapu merge-e utáni új sorok; a számlálót csak a `python eszkozok/folt_kapu.py --futtat` futtatja (F294). '
                         'KI16-K: a `kesz`/`egyedi` ok számlálója `teljes` hatókörű; a meglévő sor javító mezőjének módosítása is '
                         'kötésköteles; a `kesz` ok maradéka 0; a leltár befagyasztva: új `*_javitas*` / `*_kezi*` tábla, új kódbeli '
                         'javítószótár és a `forras_javit.py` KEZI-listáinak új sora HIBA; a két kivételtábla új sora csak igazolt '
                         '`forras-egyedi`, `teljes` hatókörű okhoz (a régi besorolatlan sor JELZÉS); a hibajavító diff jelentésének első '
                         'sora „Hibajavítás (ok): N; folt (kézi sor/kivétel): M”, a „0 találat” csak `teljes` hatókörrel')
SZINT['E50'] = 'HIBA'
FAJLSZINTU_SZABALYOK.add('E50')
SZABALY_LEIRAS['E50'] = ('szerkesztői-idézet-őr: a védett szabályfájlokból (`CLAUDE.md`, `IRANY.md`, `MUNKAMENET.md`, `CSAPDAK.md`, '
                         '`DONTESEK.md`, `naplok/F*_IRANYITAS.md`, a briefek) a szerkesztőhöz kötött „…” idézet nem esik ki és '
                         'nem változik; csak akkor szabad, ha szó szerint, teljes egészében megmarad másik fájlban, és a régi hely '
                         'hivatkozik rá (F295)')


# ---------------------------------------------------------------------------
# E51 -- számláló-pontossági kapu: az ok mért pontossággal és teljességgel (F241-K54)
# ---------------------------------------------------------------------------
# Egy 0-s számláló nem bizonyítja, hogy jól számol (F241 D26). A logika az `eszkozok/szamlalo_pontossag.py`-ban; itt csak
# a base..head hívás, az E49 mintájára, és a `futtat.py` hívja (nincs a `SZABALYOK_FUGGVENYEI`-ben). A fej-állapot minden
# okát méri (A), a diffből a hatályos okok mérésének frissségét (B); `--teljes` módban diff nélkül csak (A). A küszöb
# (0,8, n>=10) szerkesztői döntés; a mód az `adat/kapu_modok.tsv` `szamlalo_pontossag` sora (SEMA 2.101).

def _szamlalo_pontossag_modul():
    eszkozok = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if eszkozok not in sys.path:
        sys.path.insert(0, eszkozok)
    import szamlalo_pontossag
    return szamlalo_pontossag


def e51_szamlalo_pontossag(base_ref, head_ref, esemeny='', root=None):
    """E51: a számláló-pontossági kapu. Push-eseménynél nem értelmezett; base/head nélkül (--teljes) csak az állapot-kapu."""
    if esemeny == 'push':
        return []
    root = root or ROOT
    SP = _szamlalo_pontossag_modul()
    try:
        try:
            talalatok = SP.ellenoriz(base_ref, head_ref, root)
        except RuntimeError:
            # a ref nem oldható fel (pl. a futtató önteszt ál-refjei): nincs diff, csak az állapot a munkafán
            talalatok = SP.ellenoriz(None, None, root)
    except SP.MeresHiba as hiba:
        return [Talalat('E51', SZINT['E51'], SP.KAPU_MODOK, 0, 'a kapu módja nem olvasható: %s' % hiba)]
    return [Talalat('E51', szint, f, n, u) for szint, f, n, u in talalatok if szint in (SP.HIBA, SP.FIGYELMEZTETES)]


SZINT['E51'] = 'HIBA'
FAJLSZINTU_SZABALYOK.add('E51')
SZABALY_LEIRAS['E51'] = ('számláló-pontossági kapu: a fej-állapot minden okára (`adat/hibaokok.tsv`) van mérés '
                         '(`adat/szamlalo_meresek.tsv`), a mérés találatszáma és tárolt hányadosai egyeznek, a pontosság és a '
                         'teljesség a küszöb (0,8, n>=10) alatt HIBA (az `elfogadva` mezőben a mért értékhez kötött, döntésre hivatkozó elfogadott pontosság: JELZÉS; rossz alak, hiányzó DT vagy eltérő érték HIBA, a változott elfogadás friss mérést kíván); a nyitott ok `teljes` hatókörű 0-s számlálóval és 0 név szerint nyitott tétellel (a találatszám utana+nyitott; `lap` / `lista` hatókörnél JELZÉS), a kész ok >0 vagy ismert '
                         'helyét ma is mutató számlálóval HIBA, a kész ok 0/0 teljessége nem értelmezett (jelzés); a mérő TSV `[BEFAGYASZTOTT]` előtagú sora nem számít (lapjának a `adat/lap_befagyasztas.tsv`-ben kell állnia); a `nyitott` egész vagy `-` (a mért érték már tartalmazza a név szerint nyitottat: találatszám = utana); a diffben a '
                         'hatályos ok mérő TSV-je friss. Mód: `adat/kapu_modok.tsv` `szamlalo_pontossag` (F241-K54)')


# ---------------------------------------------------------------------------
# E52 -- a B19 regresszió engedélytáblájának séma- és FK-kapuja (F241-K57)
# ---------------------------------------------------------------------------
# A lapszintű regresszió (`eszkozok/lapgen/regresszio.py`, B19) engedélyfájlja (`naplok/F218_elteres_engedely.tsv`) az
# újraalapozás után okhoz kötött: a soronkénti hash-kötés (`sor`) megszűnt, minden sor `ok_id`-ja az `adat/hibaokok.tsv`-ben
# áll (SEMA 2.99). A kapu a fej-állapotot méri (nem a diffet): a fejléc vagy a régi (az újraalapozásig álló) séma, vagy
# pontosan az új; az új sémában a mezőszám, az `id` egyedisége, a `kotes` (`minta` | `ok`), az `ok_id` FK, az `elvart_db`
# (nemnegatív egész), a nem üres `dontes_ref` és a proveniencia alakja. A régi séma addig érvényes, amíg az újraalapozás
# (`eszkozok/lapgen/ujraalapoz.py`) le nem fut; a futás a fejlécet váltja, onnan a kapu az újat követeli. A kapu a
# regresszió betöltőjének (`regresszio.engedelyek_betolt`) ugyanazt a szabályát méri statikusan, futtatás nélkül.

E52_ENGEDELY = 'naplok/F218_elteres_engedely.tsv'
E52_REGI_FEJLEC = ('id', 'fajl', 'szakasz', 'mechanizmus', 'kotes', 'regi', 'uj', 'elvart_db', 'ok')
E52_UJ_FEJLEC = ('id', 'fajl', 'szakasz', 'ok_id', 'kotes', 'regi', 'uj', 'elvart_db', 'dontes_ref', 'proveniencia')
E52_UJ_KOTESEK = ('minta', 'ok')
E52_NEZETEK = ('TUDOMANYOS', 'KIZARASOK')
E52_PROVENIENCIA_RX = re.compile(r'^(manual|scope=.+ \| forras=.+ \| ts=.+)$')


def e52_engedely_sema(root=None):
    """E52: az engedélytábla új sémája (fejléc, mezők, `kotes`, `ok_id` FK) rendben van; a régi séma addig elfogadott."""
    root = root or ROOT
    ut = os.path.join(root, *E52_ENGEDELY.split('/'))
    if not os.path.isfile(ut):
        return []
    with open(ut, 'rb') as f:
        sorok = [(n, s) for n, s in enumerate(f.read().decode('utf-8').replace('\r\n', '\n').split('\n'), 1)
                 if s and not s.startswith('#')]
    if not sorok:
        return [Talalat('E52', SZINT['E52'], E52_ENGEDELY, 1, 'az engedélytáblában nincs fejlécsor')]
    fejlec = tuple(sorok[0][1].split('\t'))
    if fejlec == E52_REGI_FEJLEC:
        return []   # az újraalapozás (F241-K57) előtti állapot: a soronkénti hash-kötésű engedélyek ismert, elavuló séma
    if fejlec != E52_UJ_FEJLEC:
        return [Talalat('E52', SZINT['E52'], E52_ENGEDELY, sorok[0][0],
                        'a fejléc sem a régi, sem az új séma (várt: %s), kapott: %s'
                        % ('\t'.join(E52_UJ_FEJLEC), '\t'.join(fejlec)))]
    FK = _folt_kapu_modul()
    hibaok_ut = os.path.join(root, *FK.HIBAOKOK.split('/'))
    okok = None
    if os.path.isfile(hibaok_ut):
        with open(hibaok_ut, 'rb') as f:
            hs = [s for s in f.read().decode('utf-8').replace('\r\n', '\n').split('\n') if s and not s.startswith('#')]
        if hs:
            okok = {s.split('\t')[0] for s in hs[1:]}
    talalatok, latott = [], set()

    def hiba(n, uzenet):
        talalatok.append(Talalat('E52', SZINT['E52'], E52_ENGEDELY, n, uzenet))

    for n, sor in sorok[1:]:
        mezok = sor.split('\t')
        if len(mezok) != len(E52_UJ_FEJLEC):
            hiba(n, 'mezőszám %d, várt %d' % (len(mezok), len(E52_UJ_FEJLEC)))
            continue
        m = dict(zip(E52_UJ_FEJLEC, mezok))
        if not m['id'] or m['id'] in latott:
            hiba(n, 'az `id` üres vagy ismétlődik: %r' % m['id'])
        latott.add(m['id'])
        if m['kotes'] not in E52_UJ_KOTESEK:
            hiba(n, 'a `kotes` csak %s lehet (a `sor` kötés megszűnt), nem %r (%s)'
                 % (' vagy '.join(E52_UJ_KOTESEK), m['kotes'], m['id']))
        if okok is None:
            hiba(n, 'hiányzik vagy üres a %s: az `ok_id` FK nem ellenőrizhető (%s)' % (FK.HIBAOKOK, m['id']))
        elif m['ok_id'] not in okok:
            hiba(n, 'ismeretlen `ok_id` %r (%s): nincs a %s-ben' % (m['ok_id'], m['id'], FK.HIBAOKOK))
        if not re.fullmatch(r'[0-9]+', m['elvart_db']):
            hiba(n, 'az `elvart_db` nemnegatív egész kell legyen, nem %r (%s)' % (m['elvart_db'], m['id']))
        if m['fajl'] not in E52_NEZETEK:
            hiba(n, 'a `fajl` csak %s lehet, nem %r (%s)' % (' vagy '.join(E52_NEZETEK), m['fajl'], m['id']))
        for oldal in (('regi', 'uj') if m['kotes'] == 'ok' else ('regi',)):
            if m['kotes'] == 'ok' and m[oldal] in ('*', '-'):
                continue
            try:
                re.compile(m[oldal])
            except re.error as e:
                hiba(n, 'a `%s` nem érvényes reguláris kifejezés (%s): %s' % (oldal, m['id'], e))
        if not m['dontes_ref'].strip():
            hiba(n, 'a `dontes_ref` üres (%s): az engedély döntéshez kötött' % m['id'])
        if not E52_PROVENIENCIA_RX.match(m['proveniencia']):
            hiba(n, 'a `proveniencia` nem `manual` és nem `scope=… | forras=… | ts=…` (%s)' % m['id'])
    return talalatok


SZINT['E52'] = 'HIBA'
FAJLSZINTU_SZABALYOK.add('E52')
SZABALY_LEIRAS['E52'] = ('a B19 regresszió engedélytáblája (`naplok/F218_elteres_engedely.tsv`) az újraalapozás után okhoz kötött: '
                         'a fejléc a régi vagy pontosan az új séma (`id fajl szakasz ok_id kotes regi uj elvart_db dontes_ref '
                         'proveniencia`); az újban a `kotes` `minta` vagy `ok` (a `sor` megszűnt), az `ok_id` az `adat/hibaokok.tsv`-ben '
                         'áll, az `elvart_db` nemnegatív egész, a `dontes_ref` nem üres, a proveniencia alakja érvényes (SEMA 2.99; F241-K57)')


# ---------------------------------------------------------------------------
# E53 -- szabálymaradék-kapu: a bejelentett régi alak nem maradhat a szabályfájlokban (D44)
# ---------------------------------------------------------------------------
# A szerkesztő, 2026-12-20 (F241 D44): a dokumentum-PR független ellenőre helyett gépi kapu. Az új vagy változott döntésfájl
# (`dontesek/uj/*.md`) `Régi alak: „…”` sora bejelenti a felülírt szabály régi szövegét; ennek a PR utáni `CLAUDE.md`,
# `MUNKAMENET.md`, `IRANY.md`, `.claude/commands/*.md` állapotban sehol sem szabad állnia (kivétel csak az az előfordulás,
# amely egy „…” idézeten belül áll: történeti idézet; a sor többi szövege nem menti fel). Bejelentés nélkül, de a szabályfájlokból törölt sorral FIGYELMEZTETÉS. A #1288 esete:
# egy „600 ezer”-es régi alak bent maradt az egyik fájlban. Base..head kell, `--teljes` módban nincs mit mérni.

E53_DONTES_MAPPA = 'dontesek/uj'
E53_SZABALYFAJLOK = ('CLAUDE.md', 'MUNKAMENET.md', 'IRANY.md')
E53_SZABALY_MAPPA = '.claude/commands'
E53_REGI_ALAK_RX = re.compile(r'Régi alak:[ \t]*„([^”]+)”')
E53_IDEZET_RX = re.compile(r'„[^”]*”')


def _e53_idezetlen_elofordulas(sor, regi):
    """Igaz, ha a `regi` a sorban legalább egyszer „…” idézeten kívül áll (az idézeten belüli előfordulás történeti idézet)."""
    idezetek = [m.span() for m in E53_IDEZET_RX.finditer(sor)]
    poz = sor.find(regi)
    while poz != -1:
        if not any(a <= poz and poz + len(regi) <= b for a, b in idezetek):
            return True
        poz = sor.find(regi, poz + 1)
    return False


def _e53_git(root, *args):
    try:
        return subprocess.check_output(['git'] + list(args), cwd=root, stderr=subprocess.DEVNULL).decode('utf-8', errors='replace')
    except (subprocess.CalledProcessError, OSError):
        return None


def _e53_szabalyfajlok(root, ref):
    """A ref-beli szabályfájlok útjai (`CLAUDE.md`, `MUNKAMENET.md`, `IRANY.md`, `.claude/commands/*.md`)."""
    ki = list(E53_SZABALYFAJLOK)
    nevek = _e53_git(root, 'ls-tree', '-r', '--name-only', ref, '--', E53_SZABALY_MAPPA)
    for n in (nevek or '').split('\n'):
        n = n.strip()
        if n.endswith('.md'):
            ki.append(n)
    return ki


def e53_szabalymaradek(base_ref, head_ref, root=None):
    """E53: a döntésfájlban bejelentett `Régi alak` nem marad a szabályfájlokban; a bejelentés nélküli sortörlés FIGYELMEZTETÉS (D44)."""
    if not base_ref or not head_ref:
        return []
    root = root or ROOT
    nevek = _e53_git(root, 'diff', '--name-only', '--diff-filter=AMR', base_ref, head_ref, '--', E53_DONTES_MAPPA)
    if nevek is None:
        return []   # a ref nem oldható fel: nincs diff, nincs mit mérni (mint az E50)
    bejelentett = []   # (döntésfájl, régi alak)
    for n in sorted(x.strip() for x in nevek.split('\n') if x.strip().endswith('.md')):
        szoveg = _e53_git(root, 'show', '%s:%s' % (head_ref, n)) or ''
        for sor in szoveg.split('\n'):
            for m in E53_REGI_ALAK_RX.finditer(sor):
                if m.group(1).strip():
                    bejelentett.append((n, m.group(1).strip()))
    talalatok = []
    if bejelentett:
        for fajl in _e53_szabalyfajlok(root, head_ref):
            szoveg = _e53_git(root, 'show', '%s:%s' % (head_ref, fajl))
            if szoveg is None:
                continue
            for szam, sor in enumerate(szoveg.split('\n'), 1):
                for dontes, regi in bejelentett:
                    if _e53_idezetlen_elofordulas(sor, regi):
                        talalatok.append(Talalat('E53', 'HIBA', fajl, szam,
                                                 'a bejelentett régi alak („%s”, %s) a PR után is áll, idézeten kívül; írd át az új szabályra, '
                                                 'vagy tedd „…” idézőjelbe történeti idézetként' % (regi[:80], dontes)))
        return talalatok
    diff = _e53_git(root, 'diff', '-U0', base_ref, head_ref, '--', *E53_SZABALYFAJLOK, E53_SZABALY_MAPPA) or ''
    fajl = ''
    for sor in diff.split('\n'):
        if sor.startswith('--- '):
            fajl = sor[6:] if sor.startswith('--- a/') else fajl
        elif sor.startswith('-') and sor[1:].strip():
            talalatok.append(Talalat('E53', 'FIGYELMEZTETES', fajl, 0,
                                     'a szabályfájlból sor törlődött („%s”), de nincs `Régi alak: „…”` bejelentés a `%s/*.md` '
                                     'döntésfájlban: szabályt módosít? jelentsd be a régi alakot' % (sor[1:].strip()[:60], E53_DONTES_MAPPA)))
            break   # egy figyelmeztetés elég
    return talalatok


SZINT['E53'] = 'HIBA'
FAJLSZINTU_SZABALYOK.add('E53')
SZABALY_LEIRAS['E53'] = ('szabálymaradék-kapu (D44): az új vagy változott döntésfájl (`dontesek/uj/*.md`) `Régi alak: „…”` sorában bejelentett '
                         'régi szöveg a PR utáni `CLAUDE.md`, `MUNKAMENET.md`, `IRANY.md`, `.claude/commands/*.md` állapotban sehol nem áll '
                         '(kivétel csak a „…” idézeten belüli előfordulás: történeti idézet); bejelentés nélkül, de szabályfájlból törölt sorral '
                         'FIGYELMEZTETÉS')


# ---------------------------------------------------------------------------
# E54 -- vitatott-forrás lenyomat-kapu: a második kéz az utolsó összefoglalót látta (D44)
# ---------------------------------------------------------------------------
# Az `adat/vitatott_forrasok.tsv` új vagy `osszefoglalo`/`ellenorzes` mezőjében változott, nem üres `ellenorzes`-ű sorának
# az `ellenorzes` mezőjében `[összefoglaló-lenyomat: <8 hex>]` kell, az `osszefoglalo` UTF-8 SHA-256-jának első 8 jegye
# (`eszkozok/vitatott_lenyomat.py <motivum> <pont>`). A #1290 esete: a jelölés a régi összefoglalóhoz készült, az összefoglaló
# utána változott. A változatlan régi sorok mentesek. Séma: SEMA 2.58.

E54_TABLA = 'adat/vitatott_forrasok.tsv'


def _vitatott_lenyomat_modul():
    eszkozok = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if eszkozok not in sys.path:
        sys.path.insert(0, eszkozok)
    import vitatott_lenyomat
    return vitatott_lenyomat


def _e54_sorok(szoveg):
    """{(motivum, pont): (sorszám, mezők-szótár)} a tábla szövegéből (a fejléc a nem-`#` első sor)."""
    ki, fej = {}, None
    for szam, sor in enumerate((szoveg or '').replace('\r\n', '\n').split('\n'), 1):
        if not sor or sor.startswith('#'):
            continue
        mezok = sor.split('\t')
        if fej is None:
            fej = mezok
            continue
        m = dict(zip(fej, mezok))
        ki[(m.get('motivum', ''), m.get('pont', ''))] = (szam, m)
    return ki


def e54_vitatott_lenyomat(base_ref, head_ref, root=None):
    """E54: az új vagy változott, ellenőrzött vitatott-forrás sor `ellenorzes` mezője a mai összefoglaló lenyomatát hordozza (D44)."""
    if not base_ref or not head_ref:
        return []
    root = root or ROOT
    fej_szoveg = _e53_git(root, 'show', '%s:%s' % (head_ref, E54_TABLA))
    if fej_szoveg is None:
        return []
    alap = _e54_sorok(_e53_git(root, 'show', '%s:%s' % (base_ref, E54_TABLA)))
    L = _vitatott_lenyomat_modul()
    talalatok = []
    for kulcs, (szam, m) in _e54_sorok(fej_szoveg).items():
        ellenorzes = m.get('ellenorzes', '')
        if not ellenorzes.strip():
            continue
        regi = alap.get(kulcs)
        if regi is not None and regi[1].get('osszefoglalo') == m.get('osszefoglalo') and regi[1].get('ellenorzes') == ellenorzes:
            continue   # változatlan régi sor: mentes
        var = L.lenyomat(m.get('osszefoglalo', ''))
        jel = L.JELOLES_RX.findall(ellenorzes)
        if not jel:
            uzenet = 'hiányzik az `ellenorzes` mezőből a `[összefoglaló-lenyomat: %s]` jelölés' % var
        elif var not in jel:
            uzenet = 'az `ellenorzes` lenyomata (%s) nem egyezik a mai összefoglalóéval (%s): az összefoglaló a második kéz után változott' % (jel[-1], var)
        else:
            continue
        talalatok.append(Talalat('E54', SZINT['E54'], E54_TABLA, szam,
                                 '%s / %s: %s (`python eszkozok/vitatott_lenyomat.py %s \'%s\'`)' % (kulcs[0], kulcs[1], uzenet, kulcs[0], kulcs[1])))
    return talalatok


SZINT['E54'] = 'HIBA'
FAJLSZINTU_SZABALYOK.add('E54')
SZABALY_LEIRAS['E54'] = ('vitatott-forrás lenyomat-kapu (D44): az `adat/vitatott_forrasok.tsv` az `origin/main`-hez képest új, vagy `osszefoglalo`/`ellenorzes` '
                         'mezőjében változott sorának, ha az `ellenorzes` nem üres, az `ellenorzes` mezője `[összefoglaló-lenyomat: <8 hex>]` jelölést '
                         'hordoz, amely az `osszefoglalo` UTF-8 SHA-256-jának első 8 jegye (`eszkozok/vitatott_lenyomat.py`); a változatlan régi sor mentes (SEMA 2.58)')


# ---------------------------------------------------------------------------
# E55 -- a MiniMax munkája nem vehető vissza: a MiniMax-feladat PR-ban a kód- és adatcommit MiniMax-jelölést hordoz (F241-NEGY-KAPU)
# ---------------------------------------------------------------------------
# A PR MiniMax-feladat, ha a címkéi közt `minimax` áll, vagy a leírás első nem üres sora `MiniMax-feladat`-tal kezdődik. Ilyen PR-ban a
# kódot vagy adatsort érintő commit (`adat/**/*.tsv`, `konkordancia/**/*.tsv`, `eszkozok/**/*.py`, a tesztfájlokon kívül) üzenete
# `Co-Authored-By: MiniMax-M4` sort hordoz. A Claude-commit csak a mérce fájljain (tesztek, `naplok/**/*.tsv` mérő TSV, bármi más,
# ami nem kód és nem adat) lehet. A merge-commit nem számít. A PR-jelölést a futtat.py a `gh pr view`-ból adja (nincs jelölés: nincs mérés).

E55_TRAILER_RX = re.compile(r'^\s*Co-Authored-By:\s*MiniMax-M4\b', re.IGNORECASE | re.MULTILINE)
E55_LEIRAS_ELO = 'minimax-feladat'
E55_CIMKE = 'minimax'
E55_TESZT_RX = re.compile(r'(^|/)(teszt|test)_[^/]*$|(^|/)tesztek/')


def e55_minimax_pr(pr_jel):
    """Igaz, ha a PR MiniMax-feladat: `minimax` címke vagy a leírás első nem üres sora `MiniMax-feladat`-tal kezdődik. `pr_jel`: {'labels': [...], 'body': str}."""
    if not isinstance(pr_jel, dict):
        return False
    if any(str(c).strip().lower() == E55_CIMKE for c in pr_jel.get('labels') or []):
        return True
    for sor in str(pr_jel.get('body') or '').replace('\r\n', '\n').split('\n'):
        if sor.strip():
            return sor.strip().lstrip('#*_ `>').lower().startswith(E55_LEIRAS_ELO)
    return False


def e55_kod_vagy_adat(fajl):
    """Igaz, ha az út adatsor (`adat/`, `konkordancia/` alatti .tsv) vagy nem-teszt `eszkozok/**/*.py`."""
    f = fajl.replace('\\', '/')
    if E55_TESZT_RX.search(f):
        return False
    if f.endswith('.tsv') and f.startswith(('adat/', 'konkordancia/')):
        return True
    return f.endswith('.py') and f.startswith('eszkozok/')


def e55_minimax_commit(base_ref, head_ref, pr_jel, root=None):
    """E55: MiniMax-feladat PR-ban a kódot/adatot érintő commit üzenete hordozza a `Co-Authored-By: MiniMax-M4` sort."""
    if not base_ref or not head_ref or not e55_minimax_pr(pr_jel):
        return []
    root = root or ROOT
    lista = _e53_git(root, 'log', '--no-merges', '--reverse', '--format=%H', '%s..%s' % (base_ref, head_ref))
    talalatok = []
    for h in (lista or '').split():
        fajlok = [f for f in (_e53_git(root, 'diff-tree', '--no-commit-id', '--name-only', '-r', '--root', h) or '').split('\n') if f.strip()]
        erintett = [f for f in fajlok if e55_kod_vagy_adat(f)]
        if not erintett:
            continue
        uzenet = _e53_git(root, 'show', '-s', '--format=%B', h) or ''
        if E55_TRAILER_RX.search(uzenet):
            continue
        talalatok.append(Talalat('E55', SZINT['E55'], erintett[0], 0,
                                 'a %s commit kód- vagy adatfájlt érint (%s%s), de az üzenetében nincs `Co-Authored-By: MiniMax-M4` sor; '
                                 'a MiniMax-feladat PR-ban a kódot és az adatot a MiniMax írja és jelöli (a munkája nem vehető vissza), '
                                 'a Claude-commit csak a mérce fájljain (tesztek, `naplok/**/*.tsv` mérő TSV) lehet'
                                 % (h[:9], ', '.join(erintett[:3]), ', …' if len(erintett) > 3 else '')))
    return talalatok


SZINT['E55'] = 'HIBA'
FAJLSZINTU_SZABALYOK.add('E55')
SZABALY_LEIRAS['E55'] = ('MiniMax-jelölés kapu (F241-NEGY-KAPU): a MiniMax-feladatnak jelölt PR-ban (`minimax` címke vagy a leírás első sora `MiniMax-feladat`) '
                         'a kódot (`eszkozok/**/*.py`, tesztfájlokon kívül) vagy adatsort (`adat/**/*.tsv`, `konkordancia/**/*.tsv`) érintő commit üzenete '
                         '`Co-Authored-By: MiniMax-M4` sort hordoz; a Claude-commit csak a mérce fájljain (tesztek, `naplok/**/*.tsv`) lehet')


# ---------------------------------------------------------------------------
# E56 -- a lapszintű hibaszám kapuja: a KI16 tizennégy oka a kész lapon, gépi méréssel (F241-KI16.4, D53)
# ---------------------------------------------------------------------------
# A terv: `naplok/F241_KI16_TERV_2026-12-21.md` 5. pont. A logika az `eszkozok/lap_hibaszam.py`-ban (`ellenoriz`); itt
# csak a hívás (a `futtat.py` hívja, mint az E49–E55-öt, a CI-ben és a `push_elott`-ban), a változott fájlokkal és a
# `futtat.py` diffjének alapjával és fejével (tartalék: `origin/main`, `HEAD`); push-eseménynél nem mér. Nem mér, ha a diff sem lapbemenetet, sem mérőt (`eszkozok/ki16_szamlalo/`),
# sem a kapu fájljait nem érinti; különben a hét bukási feltétel (F1–F7) HIBA. A CI nem generál lapot: a lapon
# újraszámolást és a sha256-egyezést a CLI (`--kapu --elonezet-gyoker`, `--ki18-kapu --egyezes`) végzi. Séma: SEMA 2.105–2.106.

def _lap_hibaszam_modul():
    eszkozok = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if eszkozok not in sys.path:
        sys.path.insert(0, eszkozok)
    import lap_hibaszam
    return lap_hibaszam


def e56_lap_hibaszam(fajlok=None, diff_alap=None, diff_fej=None, esemeny='', root=None):
    """E56: a lapszintű hibaszám kapuja a változott fájlokra (F241-KI16.4). Push-eseménynél nem értelmezett (a PR-en fut,
    mint az E49/E51/E55): a main gépi commitja (pl. a számkiosztás `DONTESEK.md`-je) nem mérhető újra."""
    root = root or ROOT
    if esemeny == 'push':
        return []
    if not os.path.isfile(os.path.join(root, 'eszkozok', 'lap_hibaszam.py')):
        if os.path.isdir(os.path.join(root, 'eszkozok', 'lapgen')) and os.path.isfile(os.path.join(root, 'adat', 'lapgen_bemenetek.tsv')):
            return [Talalat('E56', SZINT['E56'], 'eszkozok/lap_hibaszam.py', 0,
                            'a lapszintű hibaszám kapu fájlja hiányzik a repóból: az E56 nem mérhet (a „nem tudom” nem zöld)')]
        return []   # nem ennek a repónak a szerkezete (pl. a szabály-tesztek ideiglenes gyökere)
    LH = _lap_hibaszam_modul()
    valtozott = None if fajlok is None else [LH.utvonal(f) for f in fajlok]   # None: a kapu maga számolja a diffet
    # Az alap és a fej a `futtat.py` diffjéé (`--diff-alap`, `--diff-fej`); ha nem oldható fel: `origin/main` és `HEAD`.
    # Megadott, de fel nem oldható alap vagy fej: BUKÁS (a „nem tudom” nem zöld; a régi helyi `origin/main` tartalék elnyelte a
    # növekedést, külső bírálat #1354). Tartalék csak akkor, ha a hívó nem adott alapot/fejet (a CLI, a helyi használat).
    for _nev, _ref in (('alap', diff_alap), ('fej', diff_fej)):
        if _ref and not LH.rev(root, _ref):
            return [Talalat('E56', SZINT['E56'], 'adat/lap_hibaszam.tsv', 0,
                            '[F3 a mérés alapja nem oldható fel] a `futtat.py` diff-%s (%s) nem feloldható: a növekedés nem mérhető' % (_nev, _ref))]
    alap = diff_alap if diff_alap else LH.alap_ref(root)
    fej = diff_fej if diff_fej else 'HEAD'
    buk, _ = LH.ellenoriz(root, alap=alap, fej=fej, valtozott=valtozott, kotelezo=False)
    return [Talalat('E56', SZINT['E56'], fajl, sor,
                    '[%s %s] %s' % (felt, LH.FELTETELEK.get(felt, ''), uzenet)) for felt, fajl, sor, uzenet in buk]


SZINT['E56'] = 'HIBA'
FAJLSZINTU_SZABALYOK.add('E56')
SZABALY_LEIRAS['E56'] = ('lapszintű hibaszám kapu (F241-KI16.4, D53): ha a diff lapbemenetet (tág: `eszkozok/lapgen/`, a lapkód és '
                         'importjai, `motivumok/`, `konkordancia/`, az `adat/lapgen_bemenetek.tsv` aktív útjai, a lapkód említette '
                         '`adat/` fájl), mérőt (`eszkozok/ki16_szamlalo/`, `naplok/KI16_meres/` adatfájljai) vagy a kapu fájljait '
                         '(a két tábla, `adat/hibaokok.tsv`, `lapmeres/`) érinti, HIBA: F1 a mért fej óta lapbemenet vagy mérő '
                         'változott, vagy nincs mérés, pedig lap változhatott (a KI16.5 előtt: „a KI16.5 alapmérés hiányzik”; '
                         'kijárat: `--meres` a saját fejre); F2 a szám nem a gép írta találatlistáé; F3 bármely (ok, lap) száma '
                         'nőtt a `futtat.py` diff-alapjához képest (ha a mérő az alap óta változott, az alap lapjain az új mérővel '
                         'újramért számhoz: `lapmeres/alap_*.tsv` és gép írta `_lista.tsv`-je, `lap_hibaszam.py --alap-ujramer`; '
                         'hiányzó vagy hibás újramérés: HIBA); F4 kész ok a két kiadandó lapon (HAMART-001, ISTENTISZT-001) '
                         'találattal, kivétel nélkül; F5 a kivétel DT-száma nincs a döntések közt, vagy sem DT-száma, sem érvényes '
                         'szerkesztői idézete nincs, vagy nem igazolt `forras-egyedi`; F6 mérő és lapbemenet egy PR-ban; F7 hibás séma (`adat/lap_hibaszam.tsv`, '
                         '`adat/lap_hibaszam_kivetelek.tsv`, SEMA 2.105–2.106); F9 a kivétel nincs a lapon jelölve; csak a `--ki18-kapu`: F8 '
                         'nem `teljes` hatókörű a számláló')


if __name__ == '__main__':
    import argparse
    _ap = argparse.ArgumentParser(description='A kapuk szabálylistája (adat/SEMA.md 3.11), F184 D3.')
    _ap.add_argument('--kapulista', action='store_true', help='a generált blokk kiírása')
    _ap.add_argument('--ir', action='store_true', help='a blokk újraírása az adat/SEMA.md-ben')
    _args = _ap.parse_args()
    if not _args.kapulista:
        _ap.error('csak a --kapulista mód van')
    _hibak = kapulista_ellentmondasok()
    for _h in _hibak:
        print('ELTÉRÉS: ' + _h, file=sys.stderr)
    if _args.ir:
        print('adat/SEMA.md 3.11: ' + ('újraírva' if kapulista_ir() else 'naprakész'))
    else:
        print(kapulista_blokk())
    sys.exit(1 if _hibak else 0)
