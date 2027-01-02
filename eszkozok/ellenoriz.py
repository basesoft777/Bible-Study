#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ellenoriz.py -- F8.5: az `adat/SEMA.md` 3. szakaszának (Integritási
szabályok) gepi kikenyszeritese, plusz a Minosegi kapu gepi resze
(Q1, Q7) egy megadott study-fajlra (F8_BRIEF.md G4).

Hatokor (G4):
  - SEMA §3 1-6. es 8. szabalya KIKENYSZERITVE (a jelentes kilepesi kodot ad).
  - a 7. szabaly a `gate.py` collision_report/pair_overlap_report/
    subset_report fuggvenyeit hivja meg -- JELENTES, a kilepesi kodot
    nem befolyasolja.
  - `--study FILE` (ismetelheto): Q1 (szerkezeti teljesseg) es Q7
    (dataset-lefedettseg arra a motivumra, amelynek forras_study-ja a
    fajlt tartalmazza) gepi; Q2-Q6 mindig KEZI, soha nem "megfelelt".

N12: a 8. szabaly motivumszintu -- a nyomot az `adat/auditok.tsv` (l.
SEMA.md 2.9) es az `elofordulasok.tsv` proveniencia-mezoi egyutt adjak,
a `forras` kulcs `+` menten bontott fajlnevei, PONTOS egyezessel (a regi
reszsztring-illesztes hibaja megszunt). Ket jelentessorra bomlik: "8.
Dataset-lefedettseg (gepi)" es "8/c. Kezi dataset-lefedettseg" -- l.
LEKERDEZO_NELKULI es RETROAKTIV_IDK lent.

CLI:
    python eszkozok/ellenoriz.py [--adat DIR] [--study FILE ...] [--md FILE]

Kilepesi kod: 0 = rendben, 1 = szabalysertes, 2 = hiba.
"""

import argparse
import collections
import glob
import hashlib
import os
import re
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import general as G
import gate as GATE
import szerep_karoli as SZK

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ALAPERTELMEZETT_ADAT = os.path.join(ROOT, 'adat')

PROVENIENCIA_KOTELEZO_KULCSOK = {'scope', 'forras', 'ts'}
PROVENIENCIA_MEGENGEDETT_TOVABBI_KULCSOK = {'strong', 'n', 'csatorna'}
PROVENIENCIA_TILTOTT_KULCSOK = {'talalat', 'strong_vart'}

# N12/G4: azok a `mindig` tematikus datasetek, amelyekhez nincs `lekerdez.py`
# parancs -- a lefedettsegük mindig KEZI ("nincs lekérdező"), minden ID-nel.
# Ha egyszer lesz `lekerdez.py bdb`, a fajlnev kikerul a halmazbol.
LEKERDEZO_NELKULI = {'BDB_teljes_unabridged.tsv'}

# N12/G3: a `6e3fd43`-ban F3-betoltessel retroaktivan bekerult 7 motivum
# ID-jenek ZART listaja, N14/G1-gyel a HAMART-001-gyel 8-ra bovitve (a
# study 2026.09.11-i megirasakor a lekerdez.py meg nem letezett -- F2:
# 2026.09.14 --, tehat a HAMART-001 ugyanabba az osztalyba tartozik, mint
# a masik het retroaktiv ID). A retroaktiv motivumok hianyzo datasetjei
# KEZI jelentest kapnak ("retroaktiv, F3"), nem SÉRTÉST -- de a lista NEM
# bovul automatikusan ("nincs auditok-sora -> retroaktiv" eppen az uj,
# elfelejtett rogzitesu motivumot rejtene el, l. N12_BRIEF.md G3).
RETROAKTIV_IDK = {
    'ALVIL-001', 'ANTROP-001', 'HAMART-001', 'HODIT-001', 'ISTENTISZT-001',
    'KIRALY-001', 'MENNY-001', 'TEREMT-001',
}


class Sor(object):
    """Egy jelentes-sor: verdict = RENDBEN | SÉRTÉS | KÉZI | JELENTÉS."""

    def __init__(self, cim, verdict, n=None, peldak=None, megjegyzes=None):
        self.cim = cim
        self.verdict = verdict
        self.n = n
        self.peldak = peldak or []
        self.megjegyzes = megjegyzes

    def sor_szoveg(self):
        fej = '**%s**: %s' % (self.cim, self.verdict)
        if self.n is not None:
            fej += ' (%d)' % self.n
        if self.megjegyzes:
            fej += ' -- %s' % self.megjegyzes
        sorok = [fej]
        for p in self.peldak[:10]:
            sorok.append('  - %s' % p)
        if self.n is not None and self.n > 10:
            sorok.append('  - ... és további %d' % (self.n - 10))
        return '\n'.join(sorok)


def proveniencia_parse(ertek):
    """{kulcs: ertek} -- a ' | ' tagolt 'kulcs=ertek' parok. Ures/rossz
    alaknal ures dict (a hivo dontse a hibat)."""
    if not ertek or not ertek.strip():
        return {}
    ki = {}
    for resz in ertek.split('|'):
        resz = resz.strip()
        if '=' not in resz:
            return {}
        k, v = resz.split('=', 1)
        ki[k.strip()] = v.strip()
    return ki


def proveniencia_ervenyes(ertek):
    """True, ha a proveniencia-sor megfelel G9-nek (kotelezo scope/forras/ts,
    megengedett tovabbi strong/n/csatorna, tiltott talalat/strong_vart)."""
    kulcsok = proveniencia_parse(ertek)
    if not kulcsok or not PROVENIENCIA_KOTELEZO_KULCSOK.issubset(kulcsok):
        return False
    if set(kulcsok) & PROVENIENCIA_TILTOTT_KULCSOK:
        return False
    if not set(kulcsok).issubset(
            PROVENIENCIA_KOTELEZO_KULCSOK | PROVENIENCIA_MEGENGEDETT_TOVABBI_KULCSOK):
        return False
    return True


def forras_fajlok(proveniencia):
    """set -- a proveniencia `forras` kulcsa `+` menten bontva, strip-pel.
    Ervenytelen sornal (proveniencia_parse ures dict-et ad) ures halmaz."""
    kulcsok = proveniencia_parse(proveniencia)
    forras = kulcsok.get('forras', '')
    if not forras:
        return set()
    return {r.strip() for r in forras.split('+') if r.strip()}


# ---------------------------------------------------------------------------
# SEMA §3 tabla-szabalyok
# ---------------------------------------------------------------------------

def szabaly1_hivatkozasi_epseg(motivum_id_halmaz, elofordulasok, kapcsolatok, jeloltek, auditok):
    hibas = []
    for sor in elofordulasok:
        if sor['id'] not in motivum_id_halmaz:
            hibas.append('elofordulasok: %s / %s' % (sor['id'], sor['igehely']))
    for sor in kapcsolatok:
        if sor['id'] not in motivum_id_halmaz:
            hibas.append('kapcsolatok: %s / %s -> %s' % (
                sor['id'], sor['forras_igehely'], sor['cel_igehely']))
    for sor in jeloltek:
        if sor['id'] not in motivum_id_halmaz:
            hibas.append('jeloltek: %s / %s' % (sor['id'], sor['igehely']))
        # DT-F127b: a motívumközi jelölt célmotívuma is létező ID
        # F212 (C6): a kapcsolat-jelöltnek nincs célmotívuma (a pár a motívumon belül áll)
        # DT803: a tanulmány-jelöltnek sincs célmotívuma
        if not G.jelolt_elofordulas_e(sor) and not G.kapcsolat_jelolt_e(sor) and not G.tanulmany_jelolt_e(sor) \
                and (sor.get('cel_id') or '') not in motivum_id_halmaz:
            hibas.append('jeloltek (cel_id): %s / %s -> %s' % (sor['id'], sor['igehely'], sor.get('cel_id', '')))
    for sor in auditok:
        if sor['id'] not in motivum_id_halmaz:
            hibas.append('auditok: %s / %s' % (sor['id'], sor.get('lepes', '')))
    if hibas:
        return Sor('1. Hivatkozási épség', 'SÉRTÉS', len(hibas), hibas)
    return Sor('1. Hivatkozási épség', 'RENDBEN')


def szabaly2_nincs_kozvetlen_ut(elofordulasok, jeloltek):
    # DT-F127b: csak az előfordulás-jelölt igazolhat előfordulást -- egy
    # azonos (id, igehely) motívumközi sor nem fedheti el a hiányát.
    beepitett = {(j['id'], j['igehely']) for j in G.elofordulas_jeloltek(jeloltek)
                 if j.get('dontes') == 'beépítve'}
    hibas = []
    for sor in elofordulasok:
        kulcs = (sor['id'], sor['igehely'])
        if kulcs not in beepitett:
            hibas.append('%s / %s' % kulcs)
    if hibas:
        return Sor('2. Nincs közvetlen út', 'SÉRTÉS', len(hibas), hibas)
    return Sor('2. Nincs közvetlen út', 'RENDBEN')


# ---------------------------------------------------------------------------
# 2/b. DT-F127b (#127): motívumközi jelölt és kapcsolat (SEMA 2.4, 2.33)
# ---------------------------------------------------------------------------

MOTIVUM_KAPCSOLAT_FEJLEC = ['id_a', 'igehely_a', 'alpont_a', 'id_b', 'igehely_b', 'alpont_b',
                            'tipus', 'funkcio', 'bizonyossag', 'pardes_szint', 'indoklas',
                            'dontes_ref', 'proveniencia']
MOTIVUM_KAPCSOLAT_TIPUSOK = ('szomszédos', 'közös_igehely')  # DT-F127b: a `tematikus` most nem
BIZONYOSSAG_ERTEKEK = ('magas', 'közepes', 'alacsony')
# DT803 (F205): a tanulmány-jelöltek `targy` alakja és a saját olvasat táblája (SEMA 2.4)
JELENTESPONT_OLVASAT_FEJLEC = ['strong', 'igehely', 'szotar', 'szotar_pont', 'olvasat', 'elter', 'indoklas',
                               'proveniencia', 'modell', 'datum']
JELENTESPONT_ELTER_ERTEKEK = ('igen', 'nem', 'nem mérhető')
TARGY_STRONG_RE = re.compile(r'^[HG]\d{4}[a-z]?$')
DONTES_ERTEKEK = ('beépítve', 'elutasítva', 'nyitva')


def _igehely_lista(ertek):
    return [x.strip() for x in (ertek or '').split(';') if x.strip()]


def dontes_ref_szoveg(j):
    """A `motivum_kapcsolatok.tsv` `dontes_ref` mezőjének alakja egy jelölt-sorra."""
    return 'jeloltek.tsv;%s;%s;motivumkozi;%s' % (j['id'], j['igehely'], j.get('cel_id', ''))


def targy_hiba(tipus, targy):
    """DT803: a tanulmány-jelölt `targy` mezőjének hibája típusonként, vagy None."""
    from visszhang.tanu_kinyer import HAGYOMANYOK
    if targy != targy.strip():
        return 'a targy elején vagy végén szóköz áll: %r' % targy
    if tipus == 'jelentespont':
        if not TARGY_STRONG_RE.match(targy):
            return 'jelentéspontnál a targy Strong-szám: %r' % targy
    elif tipus == 'vita':
        if not targy.strip():
            return 'vitánál a targy a pont rövid címe, nem lehet üres'
    elif tipus == 'visszhang':
        hagy, jel, tanu = targy.partition(':')
        if not jel or hagy not in HAGYOMANYOK or not tanu.strip() or tanu != tanu.strip():
            return 'visszhangnál a targy `hagyomany:tanu` (%s), tanúval: %r' % (' | '.join(HAGYOMANYOK), targy)
    elif tipus == 'versszam' and targy:
        return 'versszámozásnál a targy üres: %r' % targy
    return None


def jelentespont_olvasat_hibak(adat_dir, beepitett_jp):
    """DT803: az `adat/jelentespont_olvasat.tsv` hibái. `beepitett_jp`: {(Strong, igehely)} a `beépítve`
    `jelentespont` jelöltekből (2. szabály: nincs olvasat jelölt-döntés nélkül)."""
    ut = os.path.join(adat_dir, 'jelentespont_olvasat.tsv')
    if not os.path.exists(ut):
        return ['nincs adat/jelentespont_olvasat.tsv']
    fejlec, sorok = G.tsv_beolvas(ut)
    if fejlec != JELENTESPONT_OLVASAT_FEJLEC:
        return ['jelentespont_olvasat.tsv: a fejléc eltér a sémától']
    hibas = []
    kulcsok = set()
    konyv_sorrend = G.konyv_sorrend_betolt()
    for r in sorok:
        k = (r['strong'], r['igehely'])
        hely = 'jelentespont_olvasat: %s %s' % k
        if k in kulcsok:
            hibas.append('%s -- ismétlődő kulcs' % hely)
        kulcsok.add(k)
        ih = G.igehely_ellenoriz(r['igehely'], konyv_sorrend)
        if ih:
            hibas.append('%s -- %s' % (hely, ih))
        if r['elter'] not in JELENTESPONT_ELTER_ERTEKEK:
            hibas.append('%s -- érvénytelen elter: %r' % (hely, r['elter']))
        if r['elter'] == 'igen' and not r['indoklas'].strip():
            hibas.append('%s -- `elter=igen` indoklás nélkül' % hely)
        for mezo in ('olvasat', 'modell', 'datum'):
            if not r[mezo].strip():
                hibas.append('%s -- üres %s' % (hely, mezo))
        if not proveniencia_ervenyes(r['proveniencia']) or \
                proveniencia_parse(r['proveniencia']).get('scope') != 'manual':
            hibas.append('%s -- a proveniencia `scope=manual | forras=… | ts=…` alakú: %r' % (hely, r['proveniencia']))
        if k not in beepitett_jp:
            hibas.append('%s -- nincs mögötte beépített jelentéspont-jelölt' % hely)
    return hibas


def szabaly2b_motivumkozi(motivum_id_halmaz, jeloltek, jeloltek_fejlec, adat_dir):
    """SÉRTÉS, ha (1) a `jelolt_tipus` hiányzik a fejlécből vagy értéke nem
    a `general.JELOLT_TIPUSOK` egyike, vagy a `targy` oszlop hiányzik; (2) előfordulás-jelöltnek van `cel_*` mezője;
    (3) motívumközi jelöltnek nincs létező, a sajátjától eltérő `cel_id`-je
    vagy `cel_igehely`-e, vagy alponthoz kötve `beépítve` (DT-F127b (C): az
    alpontnak még nincs adatbeli azonosítója, addig `nyitva`); (4) a kulcs
    ismétlődik (id + igehely + jelolt_tipus + cel_id; kapcsolat-jelöltnél
    cel_id helyett cel_igehely, tanulmány-jelöltnél targy); (5) a
    `motivum_kapcsolatok.tsv` sora nem a séma szerinti, vagy nincs mögötte
    `beépítve` motívumközi jelölt, amelynek igehely-párja egyezik (2. szabály:
    nincs kapcsolat jelölt-döntés nélkül); (6) DT803: a tanulmány-jelölt
    (jelentespont, vita, visszhang, versszam) kulcsa id + igehely + tipus +
    targy, `cel_*` mezője üres, `dontes`-e a zárt értékek egyike, `targy`-a a
    típus szerinti alakú (szélen és a `hagyomany:tanu` két fele körül szóköz
    nélkül), `igehely`-e érvényes Károli-alak, `indoklas`, `forras_kereses` és
    `datum` mezője nem üres; a többi típus `targy`-a üres; (7) a
    `jelentespont_olvasat.tsv` sora nem a séma szerinti (az igehelye sem érvényes
    Károli-alak), vagy nincs mögötte
    `beépítve` `jelentespont` jelölt ugyanazzal a Strong + igehely párral."""
    cim = '2/b. Motívumközi jelölt és kapcsolat (DT277)'
    hibas = []
    for mezo in ('jelolt_tipus', 'cel_id', 'cel_igehely', 'cel_alpont', 'targy'):
        if mezo not in jeloltek_fejlec:
            hibas.append('jeloltek.tsv: hiányzó oszlop: %s' % mezo)
    if hibas:
        return Sor(cim, 'SÉRTÉS', len(hibas), hibas)
    kulcsok = {}
    beepitett_mk = {}
    beepitett_kapcs, kapcs_motivumok = set(), set()
    beepitett_jp = set()
    n_tanulmany = 0
    konyv_sorrend = G.konyv_sorrend_betolt()
    for j in jeloltek:
        tipus = j.get('jelolt_tipus', '')
        hely = '%s / %s' % (j['id'], j['igehely'])
        if tipus not in G.JELOLT_TIPUSOK:
            hibas.append('jeloltek: %s -- ismeretlen jelolt_tipus: %r' % (hely, tipus))
            continue
        # F212 (C6): a kapcsolat-jelölt kulcsa a cél-igehellyel bővül (egy forrás-helyről több cél);
        # DT803: a tanulmány-jelölté a `targy`-gyal
        targy = j.get('targy', '')
        if G.tanulmany_jelolt_e(j):
            k = (j['id'], j['igehely'], tipus, targy)
        else:
            k = (j['id'], j['igehely'], tipus,
                 j.get('cel_igehely', '') if tipus == 'kapcsolat' else j.get('cel_id', ''))
        kulcsok[k] = kulcsok.get(k, 0) + 1
        if G.tanulmany_jelolt_e(j):
            n_tanulmany += 1
            if j.get('cel_id') or j.get('cel_igehely') or j.get('cel_alpont'):
                hibas.append('jeloltek: %s -- tanulmány-jelöltnek nem lehet cel_* mezője' % hely)
            if j.get('dontes') not in DONTES_ERTEKEK:
                hibas.append('jeloltek: %s -- érvénytelen dontes' % hely)
            ih = G.igehely_ellenoriz(j['igehely'], konyv_sorrend)
            if ih:
                hibas.append('jeloltek: %s -- %s' % (hely, ih))
            for mezo in ('indoklas', 'forras_kereses', 'datum'):
                if not (j.get(mezo) or '').strip():
                    hibas.append('jeloltek: %s -- üres %s' % (hely, mezo))
            th = targy_hiba(tipus, targy)
            if th:
                hibas.append('jeloltek: %s -- %s' % (hely, th))
            if tipus == 'jelentespont' and j.get('dontes') == 'beépítve':
                beepitett_jp.add((targy, j['igehely']))
            continue
        if targy:
            hibas.append('jeloltek: %s -- a %s jelöltnek nincs targy-a: %r' % (hely, tipus, targy))
        if tipus == 'kapcsolat':
            if j.get('cel_id') or j.get('cel_alpont'):
                hibas.append('jeloltek: %s -- kapcsolat-jelöltnek nincs cel_id-je és cel_alpont-ja (a pár a '
                             'motívumon belül áll)' % hely)
            if len(_igehely_lista(j.get('cel_igehely'))) != 1:
                hibas.append('jeloltek: %s -- kapcsolat-jelöltnek pontosan egy cel_igehely-e van' % hely)
            if j.get('dontes') not in DONTES_ERTEKEK:
                hibas.append('jeloltek: %s -- érvénytelen dontes' % hely)
            if j.get('dontes') == 'beépítve':
                beepitett_kapcs.add((j['id'], j['igehely'], j.get('cel_igehely', '')))
            kapcs_motivumok.add(j['id'])
            continue
        if tipus == 'elofordulas':
            if j.get('cel_id') or j.get('cel_igehely') or j.get('cel_alpont'):
                hibas.append('jeloltek: %s -- előfordulás-jelöltnek nem lehet cel_* mezője' % hely)
            continue
        cel = j.get('cel_id', '')
        if cel not in motivum_id_halmaz or cel == j['id']:
            hibas.append('jeloltek: %s -- érvénytelen cel_id: %r' % (hely, cel))
        if not _igehely_lista(j.get('cel_igehely')):
            hibas.append('jeloltek: %s -- motívumközi jelöltnek nincs cel_igehely-e' % hely)
        if j.get('dontes') not in DONTES_ERTEKEK:
            hibas.append('jeloltek: %s -- érvénytelen dontes' % hely)
        if j.get('cel_alpont') and j.get('dontes') == 'beépítve':
            hibas.append('jeloltek: %s -- alponthoz kötött jelölt nem lehet beépítve, amíg az alpontnak '
                         'nincs adatbeli azonosítója (DT277 (C))' % hely)
        if j.get('dontes') == 'beépítve':
            beepitett_mk[dontes_ref_szoveg(j)] = j
    for k, n in kulcsok.items():
        if n > 1:
            hibas.append('jeloltek: ismétlődő kulcs (%d×): %s' % (n, ' · '.join(k)))
    # F212 (C6, 2. szabály): ahol a motívumnak kapcsolat-jelöltjei vannak, a `kapcsolatok.tsv` minden sora mögött
    # beépített kapcsolat-jelölt áll (nincs kapcsolat jelölt-döntés nélkül)
    kp = os.path.join(adat_dir, 'kapcsolatok.tsv')
    if kapcs_motivumok and os.path.exists(kp):
        for r in G.tsv_beolvas(kp)[1]:
            if r.get('id') in kapcs_motivumok and \
                    (r['id'], r.get('forras_igehely', ''), r.get('cel_igehely', '')) not in beepitett_kapcs:
                hibas.append('kapcsolatok: %s %s → %s -- nincs mögötte beépített kapcsolat-jelölt'
                             % (r['id'], r.get('forras_igehely', ''), r.get('cel_igehely', '')))

    hibas.extend(jelentespont_olvasat_hibak(adat_dir, beepitett_jp))
    mk_path = os.path.join(adat_dir, 'motivum_kapcsolatok.tsv')
    if not os.path.exists(mk_path):
        hibas.append('nincs adat/motivum_kapcsolatok.tsv')
        return Sor(cim, 'SÉRTÉS', len(hibas), hibas)
    fejlec, mk_sorok = G.tsv_beolvas(mk_path)
    if fejlec != MOTIVUM_KAPCSOLAT_FEJLEC:
        hibas.append('motivum_kapcsolatok.tsv: a fejléc eltér a sémától')
        return Sor(cim, 'SÉRTÉS', len(hibas), hibas)
    mk_kulcsok = set()
    for r in mk_sorok:
        hely = '%s %s ↔ %s %s' % (r['id_a'], r['igehely_a'], r['id_b'], r['igehely_b'])
        k = (r['id_a'], r['igehely_a'], r['id_b'], r['igehely_b'])
        if k in mk_kulcsok:
            hibas.append('motivum_kapcsolatok: ismétlődő kulcs: %s' % hely)
        mk_kulcsok.add(k)
        if r['id_a'] not in motivum_id_halmaz or r['id_b'] not in motivum_id_halmaz:
            hibas.append('motivum_kapcsolatok: %s -- ismeretlen motívum-ID' % hely)
        if not r['id_a'] < r['id_b']:
            hibas.append('motivum_kapcsolatok: %s -- a pár nem rendezett (id_a < id_b)' % hely)
        if r['alpont_a'] or r['alpont_b']:
            hibas.append('motivum_kapcsolatok: %s -- alpont-azonosító még nem létezik (DT277 (C))' % hely)
        if r['tipus'] not in MOTIVUM_KAPCSOLAT_TIPUSOK:
            hibas.append('motivum_kapcsolatok: %s -- ismeretlen tipus: %r' % (hely, r['tipus']))
        if r['bizonyossag'] not in BIZONYOSSAG_ERTEKEK:
            hibas.append('motivum_kapcsolatok: %s -- érvénytelen bizonyossag' % hely)
        if not r['proveniencia']:
            hibas.append('motivum_kapcsolatok: %s -- üres proveniencia' % hely)
        j = beepitett_mk.get(r['dontes_ref'])
        if j is None:
            hibas.append('motivum_kapcsolatok: %s -- a dontes_ref nem beépített motívumközi jelöltre mutat: %r'
                         % (hely, r['dontes_ref']))
            continue
        sajat = (j['id'], j['igehely'])
        celok = {(j['cel_id'], c) for c in _igehely_lista(j['cel_igehely'])}
        a, b = (r['id_a'], r['igehely_a']), (r['id_b'], r['igehely_b'])
        if not ((a == sajat and b in celok) or (b == sajat and a in celok)):
            hibas.append('motivum_kapcsolatok: %s -- az igehely-pár nem egyezik a jelölttel (%s)'
                         % (hely, r['dontes_ref']))
    if hibas:
        return Sor(cim, 'SÉRTÉS', len(hibas), hibas)
    n_mk = sum(1 for j in jeloltek if j.get('jelolt_tipus') == 'motivumkozi')
    return Sor(cim, 'RENDBEN', megjegyzes='%d motívumközi jelölt, %d kapcsolat-sor, %d tanulmány-jelölt'
                                          % (n_mk, len(mk_sorok), n_tanulmany))


def szabaly3_proveniencia(elofordulasok, auditok):
    """G9: a scope/forras/ts kotelezo; a lekerdez.py tovabbi kulcsai (strong,
    n, csatorna) megengedettek; az igazolas-jellegu kulcsok (talalat, strong_vart)
    tiltottak (F8_BRIEF.md G9). Az `auditok.proveniencia` ugyanezen szabaly
    ala esik (SEMA.md §3/3, N12) -- a proveniencia_ervenyes hivasa import,
    nem masolat (F8 D21)."""
    hibas = []
    for sor in elofordulasok:
        if not proveniencia_ervenyes(sor.get('proveniencia', '')):
            hibas.append('%s / %s (%r)' % (sor['id'], sor['igehely'], sor.get('proveniencia', '')))
    for sor in auditok:
        if not proveniencia_ervenyes(sor.get('proveniencia', '')):
            hibas.append('auditok: %s / %s (%r)' % (
                sor['id'], sor.get('lepes', ''), sor.get('proveniencia', '')))
    if hibas:
        return Sor('3. Proveniencia-kényszer', 'SÉRTÉS', len(hibas), hibas)
    return Sor('3. Proveniencia-kényszer', 'RENDBEN')


def szabaly4_gerinc_elem(elofordulasok):
    hibas = []
    for sor in elofordulasok:
        if not (sor.get('gerinc_elem') or '').strip():
            hibas.append('%s / %s' % (sor['id'], sor['igehely']))
    if hibas:
        return Sor('4. Horgony-kényszer', 'SÉRTÉS', len(hibas), hibas)
    return Sor('4. Horgony-kényszer', 'RENDBEN')


def szabaly5_karoli_triplet(elofordulasok):
    hibas = []
    for sor in elofordulasok:
        if (sor.get('karoli_szo') or '').strip():
            if not (sor.get('azonositas_modja') or '').strip() or \
               not (sor.get('megbizhatosag') or '').strip():
                hibas.append('%s / %s' % (sor['id'], sor['igehely']))
    if hibas:
        return Sor('5. Károli-triplet', 'SÉRTÉS', len(hibas), hibas)
    return Sor('5. Károli-triplet', 'RENDBEN')


def szabaly6_gate_kenyszer(motivumok):
    hibas = []
    for m in motivumok:
        if m.get('statusz') in ('publikálható', 'véglegesített'):
            for mezo in ('azonossag_tipusa', 'negativ_kriterium', 'folerendelt_fogalom'):
                if not (m.get(mezo) or '').strip():
                    hibas.append('%s (%s üres)' % (m['id'], mezo))
    if hibas:
        return Sor('6. Gate-kényszer (4.6)', 'SÉRTÉS', len(hibas), hibas)
    return Sor('6. Gate-kényszer (4.6)', 'RENDBEN')


def szabaly7_gate_jelentes(motivumok, elofordulasok):
    igehelyek = {}
    for sor in elofordulasok:
        igehelyek.setdefault(sor['id'], set()).add(sor['igehely'])
    shared = GATE.collision_report(igehelyek)
    pair_overlap = GATE.pair_overlap_report(igehelyek)
    subset = GATE.subset_report(igehelyek)
    megjegyzes = ('%d osztozó igehely, %d átfedő motívumpár, %d részhalmaz-gyanús pár '
                  '(l. `python eszkozok/gate.py` a részletekért)'
                  % (len(shared), len(pair_overlap), len(subset)))
    return Sor('7. Ütközés-/részhalmaz-jelentés (gate.py)', 'JELENTÉS', megjegyzes=megjegyzes)


def _mindig_datasetek(datasetek):
    """[(nev, fajlnev)] -- a study_tipus=tematikus, kotelezoseg=mindig,
    allapot!=hianyzik sorok, a `fajl` mezo alapneve szerint."""
    ki = []
    for sor in datasetek:
        if sor.get('study_tipus') != 'tematikus':
            continue
        if sor.get('kotelezoseg') != 'mindig':
            continue
        if sor.get('allapot') == 'hianyzik':
            continue
        ki.append((sor['dataset'], os.path.basename(sor['fajl'])))
    return ki


def _felteteles_datasetek(datasetek):
    """[(nev, fajlnev)] -- a study_tipus=tematikus, kotelezoseg=felteteles
    sorok, a `fajl` mezo alapneve szerint (F8.5a)."""
    ki = []
    for sor in datasetek:
        if sor.get('study_tipus') != 'tematikus':
            continue
        if sor.get('kotelezoseg') != 'felteteles':
            continue
        ki.append((sor['dataset'], os.path.basename(sor['fajl'])))
    return ki


def szabaly8b_feltetel_datasetek(datasetek, cim='8/b. Feltételes datasetek'):
    """KEZI sor a felteteles tematikus datasetekrol (F8.5a) -- a feltetel
    teljesulese iteletet igenyel, nem geppel donthet."""
    felteteles = _felteteles_datasetek(datasetek)
    peldak = ['%s (%s)' % (nev, fajl) for nev, fajl in felteteles]
    return Sor(cim, 'KÉZI', len(peldak), peldak,
               megjegyzes='a feltétel teljesülése ítélet, l. F8_BRIEF.md F8.5a')


def _id_szerint_provok(elofordulasok, auditok):
    """{motivum_id: [proveniencia, ...]} -- az elofordulasok es az auditok
    provenienciai egyutt (N12: a nyom motivumszintu, ket tablabol jon)."""
    ki = {}
    for sor in elofordulasok:
        ki.setdefault(sor['id'], []).append(sor.get('proveniencia', ''))
    for sor in auditok:
        ki.setdefault(sor['id'], []).append(sor.get('proveniencia', ''))
    return ki


def _fedett_datasetek(provok):
    """set -- a provok listajanak forras_fajlok()-uniója."""
    fedett = set()
    for p in provok:
        fedett |= forras_fajlok(p)
    return fedett


def szabaly8_dataset_lefedettseg_gepi(motivumok, elofordulasok, auditok, datasetek, csak_id=None):
    """(Sor, erintett_id_lista). N12: PONTOS fajlnev-egyezes (a regi
    reszsztring-illesztes megszunt); a LEKERDEZO_NELKULI datasetek es a
    RETROAKTIV_IDK meg fedetlen datasetjei nem szamitanak gepi parnak --
    ezeket a 8/c (szabaly8c_kezi_lefedettseg) jelenti. 0 gepi par eseten a
    sor KEZI, sose RENDBEN (F8 D13/D16 elve: ures halmazon a "rendben" hamis
    zold). csak_id: ha adott, csak erre az egy ID-re (Q7 hasznalja);
    egyebkent minden, elofordulasok/auditok-ban jelen levo ID-re."""
    mindig = _mindig_datasetek(datasetek)
    id_szerint_proveniencia = _id_szerint_provok(elofordulasok, auditok)

    id_lista = [csak_id] if csak_id else sorted(id_szerint_proveniencia)
    hibas = []
    gepi_par_szam = 0
    for motivum_id in id_lista:
        fedett = _fedett_datasetek(id_szerint_proveniencia.get(motivum_id, []))
        for dataset_nev, dataset_fajl in mindig:
            if dataset_fajl in LEKERDEZO_NELKULI:
                continue
            talalt = dataset_fajl in fedett
            if not talalt and motivum_id in RETROAKTIV_IDK:
                continue
            gepi_par_szam += 1
            if not talalt:
                hibas.append('%s -- hiányzik: %s (%s)' % (motivum_id, dataset_nev, dataset_fajl))
    if gepi_par_szam == 0:
        return Sor('8. Dataset-lefedettség (gépi)', 'KÉZI', megjegyzes='nincs gépileg ellenőrizhető motívum'), id_lista
    if hibas:
        return Sor('8. Dataset-lefedettség (gépi)', 'SÉRTÉS', len(hibas), hibas), id_lista
    return Sor('8. Dataset-lefedettség (gépi)', 'RENDBEN'), id_lista


def _tematikus_forras_study(forras_study_ertek):
    """Az elso `tematikus_lezart/`-tagu resz a `;`-vel tagolt forras_study
    mezobol, vagy None."""
    for resz in (forras_study_ertek or '').split(';'):
        resz = resz.strip()
        if resz.startswith('tematikus_lezart/'):
            return resz
    return None


def _naplo_mutato(motivum_id, motivum_sor):
    """A 8/c ember-ellenorzesi mutato-szovege egy ID-hez (N12.2). A naplo
    utja: '<study-mappa>/naplok/<torzs>_kereszthivatkozas_naplo.md', ahol
    <torzs> a study-fajl neve '.md' nelkul, vagy ugyanez a '_tematikus'
    vegzodes nelkul -- az elso letezo. Ha egyik sem, de letezik a generalt
    proba, arra mutat kifejezett megszoritassal; ha az sem, "napló nincs"."""
    forras_study = _tematikus_forras_study((motivum_sor or {}).get('forras_study'))
    if not forras_study:
        return 'ember ellenőrizze: (nincs tematikus_lezart forrás_study) | napló nincs'

    study_mappa = forras_study.split('/', 1)[0]
    fajlnev = forras_study.rsplit('/', 1)[-1]
    torzs1 = fajlnev[:-3] if fajlnev.endswith('.md') else fajlnev
    torzsek = [torzs1]
    if torzs1.endswith('_tematikus'):
        torzsek.append(torzs1[:-len('_tematikus')])

    for torzs in torzsek:
        jelolt = '%s/naplok/%s_kereszthivatkozas_naplo.md' % (study_mappa, torzs)
        if os.path.exists(os.path.join(ROOT, jelolt)):
            return 'ember ellenőrizze: `%s` + `%s`' % (forras_study, jelolt)

    generalt = 'generalt_proba/%s/naplok/%s_kereszthivatkozas_naplo_GENERALT.md' % (
        study_mappa, motivum_id)
    if os.path.exists(os.path.join(ROOT, generalt)):
        return ('napló nincs (csak generált próba: `%s`, nem a study eredeti keresése)'
                % generalt)
    return 'napló nincs'


def szabaly8c_kezi_lefedettseg(motivumok, elofordulasok, auditok, datasetek, csak_id=None,
                                cim='8/c. Kézi dataset-lefedettség'):
    """N12: soronkent egy ID -- a fedetlen datasetek listaja, BDB-nel
    '(nincs lekérdező)', retroaktivnal '(retroaktív, F3)', plusz a
    naplo-mutato. Az a dataset, amely SEM LEKERDEZO_NELKULI, SEM nem
    retroaktiv-fedetlen, itt nem jelenik meg -- azt a gepi szabaly mar
    SÉRTÉSkent jelentette."""
    mindig = _mindig_datasetek(datasetek)
    id_szerint_proveniencia = _id_szerint_provok(elofordulasok, auditok)
    motivum_szerint = {m['id']: m for m in motivumok}

    id_lista = [csak_id] if csak_id else sorted(id_szerint_proveniencia)
    sorok = []
    for motivum_id in id_lista:
        fedett = _fedett_datasetek(id_szerint_proveniencia.get(motivum_id, []))
        hianyok = []
        for dataset_nev, dataset_fajl in mindig:
            if dataset_fajl in fedett:
                continue
            if dataset_fajl in LEKERDEZO_NELKULI:
                hianyok.append('%s (nincs lekérdező)' % dataset_nev)
            elif motivum_id in RETROAKTIV_IDK:
                hianyok.append('%s (retroaktív, F3)' % dataset_nev)
        if not hianyok:
            continue
        mutato = _naplo_mutato(motivum_id, motivum_szerint.get(motivum_id))
        sorok.append('%s -- fedetlen: %s | %s' % (motivum_id, ', '.join(hianyok), mutato))
    return Sor(cim, 'KÉZI', len(sorok), sorok)


# ---------------------------------------------------------------------------
# 9-10. LEXV2_2 tablak (V2.2/V2.3 dontesnaplo v2/v3)
# ---------------------------------------------------------------------------


def szabaly9_teljes_jelentes_szam(elofordulasok, lexikon_hivatkozasok):
    """SEMA.md 2.2.2 'teljes'/'reszlet' ertek 2-3. korlata -- azonos mindket
    ertekre (D0, ISTENTISZT_2B_ADATOSITAS.md): (2) az elofordulasok.tsv
    jelentes_szam mezoje sosem 'teljes' vagy 'részlet'; (3) egy
    szotar+strong+entry_id harmashoz legfeljebb egy 'teljes' ES legfeljebb
    egy 'részlet' soru lexikon_hivatkozasok sor tartozhat."""
    hibas = []
    for sor in elofordulasok:
        ertek = (sor.get('jelentes_szam') or '').strip()
        if ertek in ('teljes', 'részlet'):
            hibas.append("elofordulasok: %s / %s jelentes_szam='%s'" % (sor['id'], sor['igehely'], ertek))

    for cimke in ('teljes', 'részlet'):
        szamlalo = {}
        for sor in lexikon_hivatkozasok:
            if (sor.get('jelentes_szam') or '').strip() != cimke:
                continue
            kulcs = (sor.get('szotar'), sor.get('strong'), sor.get('entry_id'))
            szamlalo[kulcs] = szamlalo.get(kulcs, 0) + 1
        for kulcs, n in szamlalo.items():
            if n > 1:
                hibas.append("lexikon_hivatkozasok: %s duplikalt '%s' sor (%d db)" % (kulcs, cimke, n))

    if hibas:
        return Sor("9. 'teljes'/'részlet' jelentes_szam korlatok (SEMA 2.2.2)", 'SÉRTÉS', len(hibas), hibas)
    return Sor("9. 'teljes'/'részlet' jelentes_szam korlatok (SEMA 2.2.2)", 'RENDBEN')


def szabaly10_v22_tablak(adat_dir):
    """LEXV2_2_BRIEF.md V2.2: eredetileg forditas_ubs.tsv es lxx_dontesek.tsv
    minimum-ellenorzese. A forditas_ubs.tsv a SZOTAR S1.1-ben megszunt
    (adat/SEMA.md 2.10, D31) -- a 20 sora az adat/forditasok.tsv-be
    koltozott (`szotar=UBS_DNTG`), a hash-/kulcs-egyediseg ellenorzeset a
    13. szabaly veszi at (S1.5). Ha a fajl hianyzik, ez a resz RETIRED
    (nem SÉRTÉS); ha valamiert megis letezik (visszaallitva), a regi
    ellenorzes tovabbra is lefut. lxx_dontesek.tsv: fejlec egyezik,
    soronkent igehely + gorog_strong kitoltve (ha van sor)."""
    hibas = []
    megjegyzesek = []

    ubs_path = os.path.join(adat_dir, 'forditas_ubs.tsv')
    if not os.path.exists(ubs_path):
        megjegyzesek.append('forditas_ubs.tsv rész RETIRED (a tábla megszűnt, SZOTAR S1.1, '
                             'l. adat/SEMA.md 2.10) -- a kulcs-/hash-ellenőrzés a 13. szabályban fut')
    else:
        ubs_fejlec, ubs_sorok = G.tsv_beolvas(ubs_path)
        vart_ubs_fejlec = ['strong', 'entry_kod', 'lexid', 'definicio_hu', 'glosszak_hu',
                            'megjegyzes', 'proveniencia']
        if ubs_fejlec != vart_ubs_fejlec:
            hibas.append('forditas_ubs.tsv fejlec eltero: %r' % (ubs_fejlec,))
        if len(ubs_sorok) != 20:
            hibas.append('forditas_ubs.tsv sorszam=%d, vart=20' % len(ubs_sorok))
        kulcsok = set()
        for sor in ubs_sorok:
            kulcs = (sor.get('strong'), sor.get('entry_kod'))
            if kulcs in kulcsok:
                hibas.append('forditas_ubs.tsv duplikalt kulcs: %s' % (kulcs,))
            kulcsok.add(kulcs)
            if not (sor.get('definicio_hu') or '').strip():
                hibas.append('forditas_ubs.tsv %s: ures definicio_hu' % (kulcs,))

        konkordancia_dir = os.path.join(os.path.dirname(adat_dir), 'konkordancia')
        ubs_dntg_path = os.path.join(konkordancia_dir, 'UBS_DNTG_jelentesek.tsv')
        ismert_lexidk = set()
        try:
            _, ubs_dntg_sorok = G.tsv_beolvas(ubs_dntg_path)
            ismert_lexidk = {sor.get('lexid') for sor in ubs_dntg_sorok}
        except Exception as exc:
            hibas.append('UBS_DNTG_jelentesek.tsv nem olvashato: %s' % exc)
        for sor in ubs_sorok:
            lexid = (sor.get('lexid') or '').strip()
            if lexid and ismert_lexidk and lexid not in ismert_lexidk:
                hibas.append('forditas_ubs.tsv %s/%s: lexid=%s nincs a UBS_DNTG_jelentesek.tsv-ben'
                              % (sor.get('strong'), sor.get('entry_kod'), lexid))

    lxx_fejlec, lxx_sorok = G.tsv_beolvas(os.path.join(adat_dir, 'lxx_dontesek.tsv'))
    # F08 (F08_LXX_DONTESEK_BRIEF.md): +`bizonyossag` oszlop, +`nincs_heber_kulcsszo`
    # tipus; `nyitott` sornal a tipus es a gorog_lemma ures (a jelolt csak a
    # megjegyzesben all), l. adat/SEMA.md 2.11.
    vart_lxx_fejlec = ['id', 'igehely', 'lxx_igehely', 'heber_strong', 'gorog_lemma',
                        'gorog_strong', 'lxx_pozicio', 'tipus', 'megjegyzes', 'bizonyossag',
                        'proveniencia']
    if lxx_fejlec != vart_lxx_fejlec:
        hibas.append('lxx_dontesek.tsv fejlec eltero: %r' % (lxx_fejlec,))
    LXX_DONTES_TIPUSOK = {'eltero_forditas', 'lxx_minusz', 'nincs_heber_kulcsszo'}
    LXX_BIZONYOSSAGOK = {'', 'biztos', 'valoszinu', 'nyitott', 'nem_alkalmazhato'}
    for sor in lxx_sorok:
        if not (sor.get('igehely') or '').strip():
            hibas.append('lxx_dontesek.tsv %s: igehely ures' % sor.get('id'))
        bizonyossag = (sor.get('bizonyossag') or '').strip()
        if bizonyossag not in LXX_BIZONYOSSAGOK:
            hibas.append('lxx_dontesek.tsv %s: bizonyossag=%r nem eleme a {biztos, valoszinu, nyitott, '
                          'nem_alkalmazhato} halmaznak' % (sor.get('id'), bizonyossag))
        tipus = (sor.get('tipus') or '').strip()
        # F8.5: a `nincs_heber_kulcsszo` tipus es a `nem_alkalmazhato` bizonyossag csak egyutt allhat
        if (tipus == 'nincs_heber_kulcsszo') != (bizonyossag == 'nem_alkalmazhato'):
            hibas.append('lxx_dontesek.tsv %s: tipus=nincs_heber_kulcsszo csak bizonyossag=nem_alkalmazhato '
                          'mellett allhat (es forditva)' % sor.get('id'))
        if bizonyossag == 'nyitott':
            if tipus or (sor.get('gorog_lemma') or '').strip():
                hibas.append('lxx_dontesek.tsv %s: bizonyossag=nyitott, de tipus/gorog_lemma kitoltve'
                              % sor.get('id'))
        elif tipus not in LXX_DONTES_TIPUSOK:
            hibas.append('lxx_dontesek.tsv %s: tipus=%r nem eleme a {eltero_forditas, lxx_minusz, '
                          'nincs_heber_kulcsszo} halmaznak' % (sor.get('id'), tipus))
        elif tipus == 'eltero_forditas' and not (sor.get('gorog_lemma') or '').strip():
            hibas.append('lxx_dontesek.tsv %s: tipus=eltero_forditas, de gorog_lemma ures' % sor.get('id'))
        # F8.10 (DT23): ellentmondo forrasok = valoszinu + a forras= mezoben Macula_heber ES LXX_OS
        # (adat/SEMA.md 2.11) -> a proveniencian feloldas= kotelezo, a megjegyzes kimondja az ellentmondast
        prov_mezok = [m.strip() for m in (sor.get('proveniencia') or '').split('|')]
        forras_mezo = next((m for m in prov_mezok if m.startswith('forras=')), '')
        feloldas_mezo = next((m for m in prov_mezok if m.startswith('feloldas=')), '')
        if bizonyossag == 'valoszinu' and 'Macula_heber' in forras_mezo and 'LXX_OS' in forras_mezo:
            if not feloldas_mezo[len('feloldas='):].strip():
                hibas.append('lxx_dontesek.tsv %s: valoszinu + ellentmondo forrasok (Macula_heber es LXX_OS), '
                              'de a proveniencian nincs feloldas=' % sor.get('id'))
            if 'ellentmond' not in (sor.get('megjegyzes') or ''):
                hibas.append('lxx_dontesek.tsv %s: valoszinu + ellentmondo forrasok, de a megjegyzes nem '
                              'jelzi az ellentmondast' % sor.get('id'))

    cim = '10. LEXV2_2 tablak (forditas_ubs -- RETIRED S1.1, lxx_dontesek)'
    megjegyzes = '; '.join(megjegyzesek) or None
    if hibas:
        return Sor(cim, 'SÉRTÉS', len(hibas), hibas, megjegyzes=megjegyzes)
    return Sor(cim, 'RENDBEN', megjegyzes=megjegyzes)


# ---------------------------------------------------------------------------
# 11-12. RENDER_BRIEF.md R1.6: rés-forrás egyezés + lap-számláló
# ---------------------------------------------------------------------------

# DT-F11i (hibajavítás, nem lazítás): a generált adatrés proveniencia-sora
# a generálás napját hordozza (`ts=`, general.TS). Az elvárt szöveget ezért
# a lapon álló ts-sel kell előállítani -- a mai nappal a generálás utáni
# naptól minden helyes rés SÉRTÉS lenne. A ts-en kívüli minden eltérés
# (a rés tartalma, a forrás-lista, a scope) továbbra is SÉRTÉS. Ha a résben
# nincs proveniencia-ts, a viselkedés a régi (general.TS).
# F178 utóhatás (javítás): az új szerkezetű lapon (F178.4, olvasói átírás) a nyers proveniencia-sor
# a látható olvasói sor végén, `<!-- eredeti: … -->` megjegyzésben áll, ezért a minta nincs sorhoz kötve.
_RES_PROV_TS_RE = re.compile(
    r'\*Proveniencia: `scope=id:(\S+) \| forras=[^`]* \| ts=(\d{4}-\d{2}-\d{2})`\*')


def res_lap_ts(tenyleges, motivum_id):
    """A rés-törzs utolsó, a motívumra szóló proveniencia-sorának ts-e, vagy None."""
    ts = None
    for m in _RES_PROV_TS_RE.finditer(tenyleges or ''):
        if m.group(1) == motivum_id:
            ts = m.group(2)
    return ts


def res_elvart_es_tenyleges(LG, lex_szoveg, motivum_id, res, r):
    """(elvárt, tényleges) rés-törzs -- az elvárt a lapon álló ts-sel
    generálva (DT-F11i), ha a résben van ilyen; különben general.TS-sel."""
    tenyleges = LG.res_torzs_lapbol(lex_szoveg, {'id': motivum_id}, res)
    ts = res_lap_ts(tenyleges, motivum_id)
    eredeti_ts = LG.G.TS
    if ts is not None:
        LG.G.TS = ts
    try:
        elvart = LG.res_torzs({'id': motivum_id}, res, r)
    finally:
        LG.G.TS = eredeti_ts
    return elvart, tenyleges


def res_egyezik(elvart, tenyleges):
    """A rés egyezik-e: a lap olvasói szövegét a generátor a kész lapon egységesíti (olvasoi_utofeldolg, 2026-11-02);
    az egységesítés előtt generált (még nem újragenerált) lap a nyers elvárttal egyezik."""
    import olvasoi_utofeldolg as OU
    import lexikon_general as LG
    # F123.GENKOR: a jelölt Strong-szám felirata (szám · rövid jelentés, DT-F181b) és a címsor szerzőségi jelölés
    # nélkül (DT-F181c) a generátoréval azonos
    if tenyleges in (elvart, OU.alkalmaz(elvart), OU.alkalmaz(LG.cimjeloles_ki(elvart), strong_cim=LG.strong_cim)):
        return True
    # F178.4: az új szerkezetű lapon a rés is olvasói átíráson megy át, és a lapszintű kiejtés-pótlás (az első
    # előfordulás kiejtése) a rés héber/görög szavát is érintheti: a kiejtés-zárójel nélkül összevetve
    # F182 (3. menet): az új szerkezetű lap olvasói utómunkája (a jelölt-lábjegyzet, a szónézet-link) is
    uj = OU.alkalmaz(LG.cimjeloles_ki(LG.kesz_lap_utana(LG.olvasoi_atiras(elvart), None, None)), strong_cim=LG.strong_cim)
    if tenyleges == uj or _kiejtes_nelkul(tenyleges) == _kiejtes_nelkul(uj):
        return True
    # lap-javit HAMART-001 (a felhasználó átnézése, 2., 12.): az új szerkezetű lap jegyzetei és forrássorai olvasói
    # alakban állnak (`tablajegyzet.alkalmaz`, a lap kész szövegén)
    import tablajegyzet as TJ
    if any(_kiejtes_nelkul(tenyleges) == _kiejtes_nelkul(TJ.alkalmaz(x)) for x in (uj, LG.nevelo_le(uj))):
        return True
    # a v8-átnézés (1.): a táblajegyzet a tábla alá kerül, a szakasz számával (6.1, …); a rés szövegében a szakaszcím
    # nem áll, ezért a rés a lehetséges szakaszszámok alatt is összevetve
    t = _kiejtes_nelkul(tenyleges)
    for n in range(1, 13):
        fej = '## %d. x\n' % n
        for x in (uj, LG.nevelo_le(uj)):
            y = TJ.alkalmaz(fej + x)
            if y.startswith(fej) and _kiejtes_nelkul(y[len(fej):]) == t:
                return True
    return False


_KIEJTES_ZAROJEL_RX = re.compile(r'([֐-׿Ͱ-Ͽἀ-῿]+(?:\]\([^)]*\))?'
                                 r'(?:<sup[^>]*>[^<]*</sup>)?)\s\([^()\n]{1,40}\)')


def _kiejtes_nelkul(szoveg):
    return _KIEJTES_ZAROJEL_RX.sub(r'\1', szoveg or '')


# DT-F241dmz: az új generátor lapján (LG.UJ_SZERKEZET_RX) az `adat` forrású minősítés és alátámasztás rés tartalma a
# táblával egyezzen, két irányban; a `tanulmany` rés forrássora a mögötte álló `eredeti` megjegyzéssel vethető össze.
TARTALMI_RESEK = ('minosites', 'alatamasztas')
_EREDETI_FORRAS_RX = re.compile(r'(?m)^\*Forrás: [^\n]*?\*<!-- eredeti: (\*Proveniencia:[^\n]*?) -->$')
_BETUJEGYZET_DEF_RX = re.compile(r'(?m)^\(([a-z]{1,3})\) (.*)$')
# a héber / görög szó utáni zárójel kiejtés, nem jegyzetbetű
_BETUJEGYZET_REF_RX = re.compile(r'(?<![֐-׿Ͱ-Ͽἀ-῿] )\(([a-z]{1,3})\)')
_NELKUL_RX = re.compile(r'(?m)^\*Rögzített indoklás nélküli kapcsolat-sor \(\d+\): (.*)\.\*$')


def res_eredeti_forras(elvart, tenyleges):
    """(elvárt, tényleges, visszaállított forrássorok száma): a lap `*Forrás: …*<!-- eredeti: X -->` sora X-ként áll;
    az elvárt forrássorban a `--` úgy áll, ahogy a megjegyzés hordozza (`lexikon_general.olvasoi_atiras`)."""
    elvart = re.sub(r'(?m)^\*Proveniencia:.*$', lambda m: m.group(0).replace('--', '—'), elvart or '')
    tenyleges, n = _EREDETI_FORRAS_RX.subn(lambda m: m.group(1), tenyleges or '')
    return elvart, tenyleges, n


def _lap_tabla(torzs, fejlec):
    """A `| <fejlec> |` kezdetű tábla cellasorai, a betűjeles jegyzetek kibontva."""
    jegyzetek = dict(_BETUJEGYZET_DEF_RX.findall(torzs))
    ki, benne = [], False
    for s in torzs.split('\n'):
        if s.startswith('| %s |' % fejlec):
            benne = True
        elif not s.startswith('|'):
            benne = False
        elif benne and not set(s) <= set('|-: '):
            cellak = re.split(r'(?<!\\)\|', s.strip())[1:-1]
            ki.append([_BETUJEGYZET_REF_RX.sub(lambda m: jegyzetek.get(m.group(1), m.group(0)), c.strip())
                       for c in cellak])
    return ki


def _indok_alak(x):
    """Az indoklás összevetési alakja: kiejtés-zárójel nélkül; a lap a közös mondatot jegyzetbe emeli, ezért a `;`
    mondathatár lehet (és a mondat nagybetűvel kezdődik)."""
    x = re.sub(r'\s+', ' ', _kiejtes_nelkul(x).replace(';', '.')).strip()
    return re.sub(r'(^|\. )(\w)', lambda m: m.group(1) + m.group(2).upper(), x)


def res_tabla_sorai(LG, adat_dir, motivum_id, res):
    """A rés elvárt tartalma a táblából. minosites: [(igehely, döntés)] a `jeloltek.tsv` kereszthivatkozásból
    vizsgált soraiból (az új generátor predikátuma és F241-KI23.26 kihagyása); alatamasztas: [(pár, {alakok})] a
    `kapcsolatok.tsv`-ből."""
    if res == 'alatamasztas':
        _, sorok = G.tsv_beolvas(os.path.join(adat_dir, 'kapcsolatok.tsv'))
        ki = []
        for r in sorok:
            if r['id'] != motivum_id:
                continue
            fo = (r.get('indoklas') or '').partition(' | ')[0].strip()
            alakok = {fo}
            if fo:
                cella = LG.SZKZ.indok_cella(fo)
                alakok |= {cella, LG.olvasoi_sor(cella)}
            ki.append((LG._kapcsolat_par(r), {_indok_alak(x) for x in alakok}))
        return ki
    from lapgen import bemenet
    from lapgen.bemenet import kereszthiv as KB
    b = bemenet.Bemenet(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    _, sorok = G.tsv_beolvas(os.path.join(adat_dir, 'jeloltek.tsv'))
    ki = []
    for r in sorok:
        if r['id'] != motivum_id or r['jelolt_tipus'] != 'elofordulas':
            continue
        forras = r['forras_kereses']
        fo = KB._NAPLO_RX.split(forras.split(KB._MEZO_ELVALASZTO)[0].strip())[0].strip()
        if KB.kereszthivbol_vizsgalt(fo, forras) and not KB.jelolt_kimarad(b, forras, r['igehely']):
            ki.append((r['igehely'], r['dontes']))
    return ki


def res_tartalom_elteresek(torzs, res, vart):
    """([eltérés-leírás], az összevetett táblasorok száma): a lap rése és a `res_tabla_sorai` két irányban."""
    if res == 'minosites':
        def dontes(cella):
            for d, jel in (('nyitva', '**nyitott döntés**'), ('beépítve', '**beépítve**')):
                if cella.startswith(jel):
                    return d
            return 'elutasítva'

        kell = collections.Counter((h.replace('–', '-'), d) for h, d in vart)
        van = collections.Counter((c[0].replace('–', '-'), dontes(c[-1])) for c in _lap_tabla(torzs, 'Igehely'))
        hibak = ['hiányzik a lapról: %s (%s)' % k for k in sorted((kell - van).elements())]
        hibak += ['a táblában nincs: %s (%s)' % k for k in sorted((van - kell).elements())]
        return hibak, len(vart)
    van = [(par, _indok_alak(c[1])) for c in _lap_tabla(torzs, 'Kapcsolat') for par in c[0].split('; ')]
    for m in _NELKUL_RX.finditer(torzs):
        van += [(par, '') for par in m.group(1).split('; ')]
    maradek = list(vart)
    hibak = []
    for par, indok in van:
        for i, (p, alakok) in enumerate(maradek):
            if p == par and indok in alakok:
                del maradek[i]
                break
        else:
            hibak.append('a táblában nincs ilyen sor (pár és indoklás): %s' % par)
    hibak += ['hiányzik vagy megváltozott a lapon: %s' % p for p, _a in maradek]
    return hibak, len(vart)


def szabaly11_res_forras_egyezes(adat_dir):
    """G4: SÉRTÉS, ha egy `tanulmany`/`adat` forrású rés a lexikonoldalon
    eltér a `res_forras.tsv` + a tanulmány/napló szerint elvárttól -- azaz
    a lexikonoldal ténylegesen a táblából + a tanulmányból állítható-e össze
    (a `lap` forrású sorokra nincs mit összevetni, ezek nem tartoznak ide,
    l. a 12. szabály)."""
    res_path = os.path.join(adat_dir, 'res_forras.tsv')
    cim = '11. Rés-forrás egyezés (tanulmány/adat ≡ tábla + tanulmány)'
    if not os.path.exists(res_path):
        return Sor(cim, 'KÉZI', megjegyzes='nincs adat/res_forras.tsv')

    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import lexikon_general as LG

    _, res_sorok = G.tsv_beolvas(res_path)
    erintett = [r for r in res_sorok if r['forras'] != 'lap']
    if not erintett:
        return Sor(cim, 'KÉZI', megjegyzes='nincs tanulmány/adat forrású rés-sor')

    hibas = []
    # DT-F127a (#127): a réslista teljessége -- minden motívumnak, amelynek
    # van res_forras-sora, mind a kilenc résre (LG.RES_SORREND) kell sor;
    # ismeretlen `res` érték is hiba (SEMA 2.12, zárt értékkészlet).
    motivum_resek = {}
    for r in res_sorok:
        motivum_resek.setdefault(r['id'], set()).add(r['res'])
    for motivum_id, resek in motivum_resek.items():
        for res in LG.RES_SORREND:
            if res in LG.KIVEZETETT_RES_FEJLEC and res not in resek:
                continue   # DT-F178b, DT-F182m: a tanítói és az alkalmazás rés lépcsős kivezetése (motívumonként)
            if res not in resek:
                hibas.append('%s / %s -- hiányzó res_forras.tsv sor' % (motivum_id, res))
        for res in sorted(resek - set(LG.RES_SORREND)):
            hibas.append('%s / %s -- ismeretlen rés' % (motivum_id, res))
    lex_szoveg_cache = {}
    osszevetve = []
    for r in erintett:
        motivum_id, res = r['id'], r['res']
        if motivum_id in LG.BEFAGYASZTOTT:
            continue   # F212 (a befagyasztási döntés): a befagyasztott lap nem generálódik újra
        if motivum_id not in lex_szoveg_cache:
            lex_path = os.path.join(ROOT, 'lexikon', '%s_TUDOMANYOS.md' % motivum_id)
            if not os.path.exists(lex_path):
                lex_szoveg_cache[motivum_id] = None
            else:
                with open(lex_path, encoding='utf-8') as f:
                    lex_szoveg_cache[motivum_id] = f.read()
        lex_szoveg = lex_szoveg_cache[motivum_id]
        if lex_szoveg is None:
            hibas.append('%s / %s -- nincs lexikonoldal' % (motivum_id, res))
            continue
        if res == 'tanitoi' and LG.UJ_SZERKEZET_RX.search(lex_szoveg):
            continue  # F178.4: a nevesített tanítói rész az új szerkezetű lapon nem áll (a rés sorsa: DT-F178b)
        uj = bool(LG.UJ_SZERKEZET_RX.search(lex_szoveg))
        try:
            if uj and r['forras'] == 'adat' and res in TARTALMI_RESEK:
                torzs = LG.res_torzs_lapbol(lex_szoveg, {'id': motivum_id}, res)
                elteresek, n = res_tartalom_elteresek(torzs, res, res_tabla_sorai(LG, adat_dir, motivum_id, res))
                osszevetve.append('%s %s: %d táblasor' % (motivum_id, res, n))
                if not n:
                    elteresek.append('0 összevetett sor')
                hibas.extend('%s / %s -- %s' % (motivum_id, res, x) for x in elteresek)
                continue
            elvart, tenyleges = res_elvart_es_tenyleges(LG, lex_szoveg, motivum_id, res, r)
            if uj and r['forras'] == 'tanulmany':
                elvart, tenyleges, n = res_eredeti_forras(elvart, tenyleges)
                osszevetve.append('%s %s: %d forrássor' % (motivum_id, res, n))
        except Exception as exc:
            hibas.append('%s / %s -- hiba: %s' % (motivum_id, res, exc))
            continue
        if not res_egyezik(elvart, tenyleges):
            if not elvart and LG.res_ures_e(res, tenyleges):
                # DT597: az adat nélküli opcionális rés még a lapon áll -- a 31. szabály esete (a migrált
                # lapon SÉRTÉS, a régi sablonún JELENTÉS), itt nem kétszer
                continue
            hibas.append('%s / %s -- eltér a tábla + tanulmány szerint elvárttól' % (motivum_id, res))
    megjegyzes = ('új generátor lapja -- ' + '; '.join(osszevetve)) if osszevetve else None
    if hibas:
        return Sor(cim, 'SÉRTÉS', len(hibas), hibas, megjegyzes=megjegyzes)
    return Sor(cim, 'RENDBEN', megjegyzes=megjegyzes)


def szabaly12_lap_szamlalo(adat_dir):
    """JELENTÉS: hány rés-sor `forras=lap` -- a RENDER_BRIEF.md 2. menetének
    végére 0-ra csökken (G12)."""
    res_path = os.path.join(adat_dir, 'res_forras.tsv')
    cim = '12. `lap` forrású rés-sorok száma'
    if not os.path.exists(res_path):
        return Sor(cim, 'JELENTÉS', megjegyzes='nincs adat/res_forras.tsv')
    _, res_sorok = G.tsv_beolvas(res_path)
    lap_sorok = ['%s / %s' % (r['id'], r['res']) for r in res_sorok if r['forras'] == 'lap']
    return Sor(cim, 'JELENTÉS', n=len(lap_sorok), peldak=lap_sorok,
               megjegyzes='a RENDER_BRIEF.md 2. menetének végére 0-ra csökken (G12)')


# ---------------------------------------------------------------------------
# 13-14. F05_SZOTAR_BRIEF.md S1.5: gyorsitotar + kiejtes/terminologia
# ---------------------------------------------------------------------------

def _forditasok_forras_szoveg_idx(adat_dir):
    """{(szotar, strong, entry_id, jelentes_szam): forras_szoveg_en} --
    lexikon_hivatkozasok.tsv-bol (nem-UBS sorok) es UBS_DNTG_jelentesek.tsv-bol
    (UBS_DNTG sorok, mezonkent kulon kulcs: 'UBS_DNTG:definicio_hu' /
    'UBS_DNTG:glosszak_hu' a mezo-fuggo forras miatt, l. SEMA.md 2.14)."""
    _, lex_hiv_sorok = G.tsv_beolvas(os.path.join(adat_dir, 'lexikon_hivatkozasok.tsv'))
    idx = {}
    for r in lex_hiv_sorok:
        kulcs = (r['szotar'], r['strong'], r['entry_id'], r['jelentes_szam'], 'forditas_hu')
        idx[kulcs] = r.get('szoveg_en', '')

    konkordancia_dir = os.path.join(os.path.dirname(adat_dir), 'konkordancia')
    ubs_path = os.path.join(konkordancia_dir, _UBS_DNTG_FAJL)
    if os.path.exists(ubs_path):
        _, ubs_sorok = G.tsv_beolvas(ubs_path)
        for r in ubs_sorok:
            alap = ('UBS_DNTG', r['strong'], r['lexid'], r['entry_kod'])
            idx[alap + ('definicio_hu',)] = r.get('definicio_rovid', '')
            idx[alap + ('glosszak_hu',)] = r.get('glosszak', '')

    # F121 (DT-F121b): UBS_DBH -- entry_id = lexid, jelentes_szam = '—'; egy feloldo (glossza_lexikon_forditas)
    if os.path.exists(os.path.join(konkordancia_dir, _UBS_DBH_FAJL)):
        import glossza_lexikon_forditas as GLF
        for (strong, lexid, mezo), szoveg in GLF.dbh_forras_idx(konkordancia_dir).items():
            idx[('UBS_DBH', strong, lexid, GLF.EM_DASH, mezo)] = szoveg
    return idx


# F28_EMELES_BRIEF.md, DT24 (b): a Thayer/BDB `teljes` szintu sor forrasszovege
# a konkordancia teljes szocikke is lehet, ha nincs hozza lexikon_hivatkozasok-sor
# (az emeles a lexikon minden Strong-szamara forditja a teljes szocikket).
_TELJES_SZOCIKK_FAJL = {
    'Thayer': 'Thayer_teljes.tsv',
    'BDB': 'BDB_teljes_unabridged.tsv',
}

_UBS_DNTG_FAJL = 'UBS_DNTG_jelentesek.tsv'
_UBS_DBH_FAJL = 'UBS_DBH_jelentesek.tsv'


def szabaly13_konkordancia_forrasok():
    """A 13. szabaly altal olvasott konkordancia-fajlok neve (egy szabaly, egy hely:
    a tesztek ideiglenes masolata ebbol epit, N-F181-teszt). A UBS-jelentesek, a
    Thayer/BDB teljes szocikk es a `tovabbi_forras` feloldo (GLF.TOVABBI_FAJL) fajljai."""
    import glossza_lexikon_forditas as GLF
    return sorted(set(_TELJES_SZOCIKK_FAJL.values()) | {_UBS_DNTG_FAJL, _UBS_DBH_FAJL}
                  | set(GLF.TOVABBI_FAJL.values()))


def _strong_padded(s):
    import re as _re
    m = _re.match(r'^([GH])0*(\d{1,4})([a-z]?)$', s or '')
    return '%s%04d%s' % (m.group(1), int(m.group(2)), m.group(3)) if m else None


def _teljes_szocikk(adat_dir, sor, cache):
    """A konkordancia teljes szocikke (Teljes_szocikk mezo) a sor Strong-szamara,
    ha a sor `jelentes_szam=teljes`, `mezo=forditas_hu`, es a szotar Thayer
    vagy BDB; kulonben None. Az `entry_id`-nek a konkordancia Strong_eredeti
    mezojevel kell egyeznie."""
    szotar = sor.get('szotar')
    if (sor.get('jelentes_szam') != 'teljes' or sor.get('mezo') != 'forditas_hu'
            or szotar not in _TELJES_SZOCIKK_FAJL):
        return None
    if szotar not in cache:
        ut = os.path.join(os.path.dirname(adat_dir), 'konkordancia', _TELJES_SZOCIKK_FAJL[szotar])
        idx = {}
        if os.path.exists(ut):
            _, kk = G.tsv_beolvas(ut)
            for r in kk:
                idx[r['Strong_padded']] = (r.get('Strong_eredeti'), r.get('Teljes_szocikk', ''))
        cache[szotar] = idx
    talalat = cache[szotar].get(_strong_padded(sor.get('strong')))
    if talalat is None or talalat[0] != sor.get('entry_id'):
        return None
    return talalat[1]


# F128 (DT-F128a (a), DT-F128b (1), DT-F128g (a)): a BDB szakaszonkenti `sz<sorszam>`
# soranak forrasszovege az adat/bdb_szakaszok.tsv szakasza (a gondozott tabla szovege) -- a fordito bemenete
# (eszkozok/bdb_jelolt/szakasz_bemenet.py), az adat_dir tablaibol.
_SZAKASZ_JSZ = re.compile(r'^sz(\d+)$')
_TAGSOR_JSZ = re.compile(r'^sz\d+~\d+$')  # F186, DT-F186f: az összevont szakasz megőrzött tagsora (SEMA 2.14)


def _szakasz_bemenet():
    import importlib.util
    ut = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'bdb_jelolt', 'szakasz_bemenet.py')
    spec = importlib.util.spec_from_file_location('szakasz_bemenet_e13', ut)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


# F145 (DT-F142d): a Thayer `sz<sorszam>` soranak forrasszovege az adat/thayer_szakaszok.tsv szakasza az
# adat/thayer_forras_javitas.tsv `javitva` sorainak beszurasaval (a `beolvasztva` sor szovege mar a szakaszban all) -- a fordito bemenete (eszkozok/thayer_jelolt/thayer_bemenet.py,
# a `forditas.py rogzit` altal hasznalt szoveg, ugyanazzal a hash-szamitassal), az adat_dir tablaibol.
def _thayer_bemenet():
    import importlib.util
    ut = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'thayer_jelolt', 'thayer_bemenet.py')
    spec = importlib.util.spec_from_file_location('thayer_bemenet_e13', ut)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def _szakaszok_strongra(adat_dir, strong, cache, szotar='BDB'):
    """{sorszam: szakaszszoveg} a Strongra, vagy None (nincs a szakasztablaban / nincs tabla / a Thayer-javitas nem illeszkedik;
    az utobbi okat a `cache['hiba']` gyujti)."""
    if szotar == 'Thayer':
        tabla = os.path.join(adat_dir, 'thayer_szakaszok.tsv')
        jav = os.path.join(adat_dir, 'thayer_forras_javitas.tsv')
        if not os.path.exists(tabla):
            return None
        if 'tb' not in cache:
            cache['tb'] = _thayer_bemenet()
            cache['tb']._CACHE.clear()      # a tablak gyorsitotara folyamaton belul ne ragadjon be (tesztek, ujrafuttatas)
        if (szotar, strong) not in cache:
            try:
                szak = cache['tb'].szakaszok(strong, tabla, jav)
            except ValueError as e:
                cache.setdefault('hiba', []).append('Thayer %s: %s' % (strong, e))
                szak = None
            cache[(szotar, strong)] = None if szak is None else {x['sorszam']: x['szoveg'] for x in szak}
        return cache[(szotar, strong)]
    tabla = os.path.join(adat_dir, 'bdb_szakaszok.tsv')
    if not os.path.exists(tabla):
        return None
    if 'sb' not in cache:
        cache['sb'] = _szakasz_bemenet()
    if ('sz', strong) not in cache:
        szak = cache['sb'].szakaszok(strong, tabla)
        cache[('sz', strong)] = None if szak is None else {x['sorszam']: x['szoveg'] for x in szak}
    return cache[('sz', strong)]


def _szakasz_szoveg(adat_dir, sor, cache):
    """Az `sz<n>` BDB- vagy Thayer-sor forrasszovege, kulonben None. Az `entry_id`-nek a Strong eredeti alakjaval kell egyeznie."""
    m = _SZAKASZ_JSZ.match(sor.get('jelentes_szam') or '')
    szotar = sor.get('szotar')
    if not m or szotar not in ('BDB', 'Thayer') or sor.get('mezo') != 'forditas_hu':
        return None
    sp = _strong_padded(sor.get('strong'))
    if sp is None or sor.get('entry_id') != re.sub(r'^([GH])0*', r'\1', sp):
        return None
    if (szotar == 'BDB') != sp.startswith('H'):
        return None
    szak = _szakaszok_strongra(adat_dir, sp, cache, szotar)
    return None if szak is None else szak.get(int(m.group(1)))


# SEMA 2.14: a forditasok.tsv `allapot` zart ertekkeszlete (F38.265: + `sonnet`)
FORDITAS_ALLAPOTOK = ('kezi', 'opus', 'sonnet', 'pilot', 'elavult')


def lap_strongok(adat_dir):
    """F186 (N-F186c): a lexikonlapok szólistájának Strongjai (Strong_padded), a `lexikon/*_TUDOMANYOS.md` lapok motívumaira:
    a gerinc (`lexikon_general.motivum_strong_tokenek`) és a perem (`lexikon_general.rokon_szavak_strongok`), a motívum
    `elofordulasok.tsv`-soraiból. A szabály szövege: adat/SEMA.md 2.14 („A 13. szabály súlyossága”)."""
    import lexikon_general as LG
    lex_dir = os.path.join(os.path.dirname(os.path.abspath(adat_dir)), 'lexikon')
    elof = os.path.join(adat_dir, 'elofordulasok.tsv')
    if not (os.path.isdir(lex_dir) and os.path.exists(elof)):
        return set()
    lapok = [f[:-len('_TUDOMANYOS.md')] for f in os.listdir(lex_dir) if f.endswith('_TUDOMANYOS.md')]
    _, sorok = G.tsv_beolvas(elof)
    id_szerint = G.elofordulasok_id_szerint(sorok)
    ki = set()
    for m in lapok:
        sorai = id_szerint.get(m, [])
        tok = LG.motivum_strong_tokenek(sorai)
        for t in list(tok) + list(LG.rokon_szavak_strongok(sorai, tok)):
            ki.add(_strong_padded(t))
    return ki


def forditas_hash_csoport_jelzesek(sorok):
    """F278.B-2 (F241-K18 (1)): JELZÉS, ha a forditasok.tsv `glosszak_hu` soraiban azonos forras_hash es azonos fordítás
    (egy hash-csoport egy fordítást kap) több Strongot fed, és a Strongok ugyanazon jelentés-egységének `definicio_hu`-ja
    eltér (a szófaj vagy a jelentés más). Egy szabály, egy hely: itt él (a 13. szabály jelentésébe fut be); az `elavult` sor
    kimarad; a definíciót a glossza-sor kulcsának (szotar, strong, entry_id, jelentes_szam) `definicio_hu` sora adja
    (kezi és gépi sor együtt; Strongonként a saját definíciók, a csoport egészében >1 eltérő szöveg számít).
    Visszatérés: a jelzések szövegei (üres lista: nincs)."""
    defin = {}
    for sor in sorok:
        if sor.get('mezo') == 'definicio_hu' and sor.get('allapot') != 'elavult':
            k = (sor.get('szotar'), sor.get('strong'), sor.get('entry_id'), sor.get('jelentes_szam'))
            defin.setdefault(k, set()).add(sor.get('forditas_hu') or '')
    csoportok = {}
    for sor in sorok:
        if sor.get('mezo') != 'glosszak_hu' or sor.get('allapot') == 'elavult' or not sor.get('forras_hash'):
            continue
        k = (sor.get('szotar'), sor.get('strong'), sor.get('entry_id'), sor.get('jelentes_szam'))
        if k not in defin:
            continue
        cs = csoportok.setdefault((sor.get('forras_hash'), sor.get('forditas_hu') or ''), {})
        cs.setdefault(sor.get('strong'), set()).update(defin[k])
    jelzesek = []
    for (h, ford), strongok in sorted(csoportok.items(), key=lambda p: sorted(p[1])):
        if len(strongok) < 2:
            continue
        defek = set()
        for d in strongok.values():
            defek |= d
        if len(defek) > 1:
            jelzesek.append('azonos forras_hash (%s…) és fordítás („%s”) %d Strongnál, eltérő definicio_hu: %s' % (
                h[:8], ford, len(strongok),
                '; '.join('%s: %s' % (st, ' / '.join(sorted(strongok[st]))) for st in sorted(strongok))))
    return jelzesek


def szabaly13_forditasi_gyorsitotar(adat_dir):
    """F05_SZOTAR_BRIEF.md S1.5, 13. szabaly: a forditasok.tsv kulcsa egyedi, a tarolt forras_hash a forrasszoveg
    ujraszamolt SHA-1-e, az `sz<n>` sorok a Strong szakaszait fedik. A szabaly szovege es sulyossaga (F186, N-F186c: az
    `elavult` sor hash-elterese es a lapon nem szereplo Strong forditatlan Thayer-szakasza JELENTÉS): adat/SEMA.md 2.14.
    A tablat ez a szabaly nem irja at."""
    cim = '13. Fordítási gyorsítótár (kulcs egyediség, forras_hash, lefedés; elavult / lapon kívüli: jelentés)'
    path = os.path.join(adat_dir, 'forditasok.tsv')
    if not os.path.exists(path):
        return Sor(cim, 'KÉZI', megjegyzes='nincs adat/forditasok.tsv')
    _, sorok = G.tsv_beolvas(path)

    hibas = []
    kulcs_szamlalo = {}
    for sor in sorok:
        kulcs = (sor.get('szotar'), sor.get('strong'), sor.get('entry_id'),
                 sor.get('jelentes_szam'), sor.get('mezo'))
        kulcs_szamlalo[kulcs] = kulcs_szamlalo.get(kulcs, 0) + 1
    for kulcs, n in kulcs_szamlalo.items():
        if n > 1:
            hibas.append('duplikált kulcs: %s (%d sor)' % (kulcs, n))
    for sor in sorok:
        if sor.get('allapot') not in FORDITAS_ALLAPOTOK:
            hibas.append('%s %s: ismeretlen allapot „%s” (zárt készlet: %s)' % (
                sor.get('szotar'), sor.get('strong'), sor.get('allapot'),
                ', '.join(FORDITAS_ALLAPOTOK)))

    forras_idx = _forditasok_forras_szoveg_idx(adat_dir)
    teljes_cache = {}
    szakasz_cache = {}
    tovabbi_cache = {}
    elavult_var = 0
    tagsor_db = 0
    # F128: egy Strong nem `elavult` `sz<n>` sorai egyutt a Strong osszes szakaszat fedik (SEMA 2.14)
    sz_strongok = {}
    for sor in sorok:
        m = _SZAKASZ_JSZ.match(sor.get('jelentes_szam') or '')
        if m and sor.get('szotar') in ('BDB', 'Thayer') and sor.get('allapot') != 'elavult':
            sz_strongok.setdefault((sor.get('szotar'), _strong_padded(sor.get('strong'))), set()).add(int(m.group(1)))
    # F186 (N-F186c, SEMA 2.14): a fordítatlan Thayer-szakasz JELENTÉS, ha a Strong egyetlen lexikonlap szólistáján sincs
    lapon = None
    jelentes_lefedes = []
    for (szotar, sp), meglevo in sorted(sz_strongok.items(), key=lambda p: (p[0][0], str(p[0][1]))):
        szak = _szakaszok_strongra(adat_dir, sp, szakasz_cache, szotar) if sp else None
        if szak is not None and meglevo != set(szak):
            hiany, folos = sorted(set(szak) - meglevo), sorted(meglevo - set(szak))
            uzenet = '%s %s: a szakaszsorok nem fedik le a szakaszokat (hiányzik: %s; fölös: %s)' % (
                szotar, sp, hiany[:10], folos[:10])
            if szotar == 'Thayer' and not folos:
                if lapon is None:
                    lapon = lap_strongok(adat_dir)
                if sp not in lapon:
                    jelentes_lefedes.append(uzenet)
                    continue
                uzenet += ' — a Strong lexikonlapon szerepel'
            hibas.append(uzenet)
    hibas.extend(szakasz_cache.get('hiba', []))
    for sor in sorok:
        kulcs = (sor.get('szotar'), sor.get('strong'), sor.get('entry_id'),
                 sor.get('jelentes_szam'), sor.get('mezo'))
        forras_szoveg = forras_idx.get(kulcs)
        if forras_szoveg is None:
            forras_szoveg = _teljes_szocikk(adat_dir, sor, teljes_cache)
        if forras_szoveg is None:
            forras_szoveg = _szakasz_szoveg(adat_dir, sor, szakasz_cache)
        if forras_szoveg is None:
            # F121 (DT-F121k): TBESH/TBESG/tW/MCGED/LSJ/BDB-nyelvi háttér -- egy feloldó (SEMA 2.14)
            import glossza_lexikon_forditas as GLF
            forras_szoveg = GLF.tovabbi_forras(sor, os.path.join(os.path.dirname(adat_dir), 'konkordancia'), tovabbi_cache)
        if (forras_szoveg is None and sor.get('allapot') == 'elavult' and sor.get('szotar') in ('BDB', 'Thayer')
                and _TAGSOR_JSZ.match(sor.get('jelentes_szam') or '')):
            # F186 (DT-F186f, SEMA 2.14): az összevont szakasz megőrzött régi tagsora (`sz<új>~<régi>`) — archív, JELENTÉS
            tagsor_db += 1
            continue
        if forras_szoveg is None:
            hibas.append('%s: nincs hozzá forrásszöveg (lexikon_hivatkozasok.tsv / '
                          'UBS_DNTG_jelentesek.tsv / teljes szócikk)' % (kulcs,))
            continue
        ujra_hash = hashlib.sha1(forras_szoveg.encode('utf-8')).hexdigest()
        if ujra_hash != (sor.get('forras_hash') or ''):
            if sor.get('allapot') == 'elavult':
                # F186 (N-F186c): a már elavult sor újrafordításra vár — JELENTÉS, nem SÉRTÉS (SEMA 2.14)
                elavult_var += 1
                continue
            hibas.append('%s: forras_hash eltér (tárolt=%s, újraszámolt=%s) -- '
                          'allapot=elavult javasolt' % (
                              kulcs, sor.get('forras_hash'), ujra_hash))
    jelentes = []
    hash_jelzesek = forditas_hash_csoport_jelzesek(sorok)
    if hash_jelzesek:
        jelentes.append('%d hash-csoport azonos fordítással, de eltérő definicio_hu-val (F278.B-2): %s' % (
            len(hash_jelzesek), ' | '.join(hash_jelzesek)))
    if elavult_var:
        jelentes.append('%d elavult sor (eltérő forras_hash) újrafordításra vár' % elavult_var)
    if tagsor_db:
        jelentes.append('%d összevonási tagsor (elavult, archív, sz<új>~<régi>)' % tagsor_db)
    if jelentes_lefedes:
        jelentes.append('%d Thayer-Strong fordítatlan szakasszal, egyik sem lexikonlapon' % len(jelentes_lefedes))
    if hibas:
        return Sor(cim, 'SÉRTÉS', len(hibas), hibas, megjegyzes='; '.join(jelentes) or None)
    if jelentes:
        return Sor(cim, 'JELENTÉS', elavult_var + len(jelentes_lefedes) + len(hash_jelzesek),
                   jelentes_lefedes + hash_jelzesek,
                   megjegyzes='; '.join(jelentes))
    return Sor(cim, 'RENDBEN')


def szabaly14_kiejtes_terminologia(adat_dir):
    """F05_SZOTAR_BRIEF.md S1.5, 14. szabaly: csak JELENTÉS, nem gátol.
    (a) hány forditasok.tsv sor terminologia_verzio-ja marad el a
    terminologia.tsv jelenlegi legmagasabb verziójától (üres is elmaradás,
    a migrált soroknál ez a várt állapot, SEMA.md 2.14); (b) a
    kiejtes_kivetelek.tsv héber sorainak száma a D28 26-os hatóköréhez
    képest -- a hiány az S1.7/S2.1 jóváhagyás előtt VÁRT állapot, nem hiba."""
    cim = '14. Kiejtés és terminológia (JELENTÉS)'
    megjegyzesek = []

    terminologia_path = os.path.join(adat_dir, 'terminologia.tsv')
    forditasok_path = os.path.join(adat_dir, 'forditasok.tsv')
    if os.path.exists(terminologia_path) and os.path.exists(forditasok_path):
        _, term_sorok = G.tsv_beolvas(terminologia_path)
        verziok = {r.get('verzio') for r in term_sorok if r.get('verzio')}
        jelenlegi_verzio = sorted(verziok)[-1] if verziok else None
        _, ford_sorok = G.tsv_beolvas(forditasok_path)
        elmarado = sum(1 for r in ford_sorok if (r.get('terminologia_verzio') or '') != (jelenlegi_verzio or ''))
        megjegyzesek.append('terminológia-verzió elmaradás: %d/%d sor (jelenlegi verzió: %s)'
                             % (elmarado, len(ford_sorok), jelenlegi_verzio or '—'))
    else:
        megjegyzesek.append('terminológia-ellenőrzés kihagyva (hiányzó tábla)')

    kiejtes_kiv_path = os.path.join(adat_dir, 'kiejtes_kivetelek.tsv')
    if os.path.exists(kiejtes_kiv_path):
        _, kiv_sorok = G.tsv_beolvas(kiejtes_kiv_path)
        heber_darab = sum(1 for r in kiv_sorok if r.get('nyelv') == 'heber')
        megjegyzesek.append('héber kiejtés-kivétel sorok: %d (a D28 26-os hatóköre az '
                             'S1.7/ÁLLJ jóváhagyása után kerül be, S2.1)' % heber_darab)
    else:
        megjegyzesek.append('kiejtés-ellenőrzés kihagyva (hiányzó tábla)')

    return Sor(cim, 'JELENTÉS', megjegyzes='; '.join(megjegyzesek))


KAPCSOLATOK_FEJLEC = ['forras_igehely', 'cel_igehely', 'id', 'tipus', 'funkcio',
                      'bizonyossag', 'pardes_szint', 'indoklas']


def szabaly15_kapcsolatok_fejlec(adat_dir):
    """#11 S2 (DT183, SEMA.md 2.3): a kapcsolatok.tsv fejlece pontosan a
    SEMA 2.3 mezolistaja, az `indoklas` az utolso oszlop. Az `indoklas`
    szabad szoveg, nem kotelezo (ures ertek megengedett); a soronkenti
    oszlopszamot a G.tsv_beolvas mar kikenyszeriti."""
    cim = '15. kapcsolatok.tsv fejléc (SEMA 2.3)'
    fejlec, _ = G.tsv_beolvas(os.path.join(adat_dir, 'kapcsolatok.tsv'))
    if fejlec != KAPCSOLATOK_FEJLEC:
        return Sor(cim, 'SÉRTÉS', 1, ['fejléc eltérő: %r (várt: %r)' % (fejlec, KAPCSOLATOK_FEJLEC)])
    return Sor(cim, 'RENDBEN')


ELOFORDULASOK_FEJLEC = ['id', 'igehely', 'kapcsolodas', 'pardes_szint', 'funkcio',
                        'gerinc_elem', 'strong', 'lexikon_szotar', 'lexikon_entry_id',
                        'jelentes_szam', 'jelentes_en', 'jelentes_hu', 'karoli_szo',
                        'azonositas_modja', 'megbizhatosag', 'proveniencia', 'igazolas',
                        'fo_elofordulas', 'felmerult_tanulmany', 'forras_tanulmany']


def szabaly16_elofordulasok_fejlec(adat_dir):
    """#11 S2 (DT250, SEMA.md 2.2): az elofordulasok.tsv fejlece pontosan a
    SEMA 2.2 mezolistaja, a `forras_tanulmany` az utolso oszlop. A mezo nem
    kotelezo (ures ertek megengedett); a nem ures ertek letezeset a CI E31
    szabalya nezi (eszkozok/ellenorzes/szabalyok.py); a soronkenti
    oszlopszamot a G.tsv_beolvas mar kikenyszeriti."""
    cim = '16. elofordulasok.tsv fejléc (SEMA 2.2)'
    fejlec, _ = G.tsv_beolvas(os.path.join(adat_dir, 'elofordulasok.tsv'))
    if fejlec != ELOFORDULASOK_FEJLEC:
        return Sor(cim, 'SÉRTÉS', 1, ['fejléc eltérő: %r (várt: %r)' % (fejlec, ELOFORDULASOK_FEJLEC)])
    return Sor(cim, 'RENDBEN')


# ---------------------------------------------------------------------------
# 17. F131 (DT372–d, SEMA 2.40): szotar_szakasz_cimke.tsv
# ---------------------------------------------------------------------------

SZAKASZ_CIMKE_TILTOTT = re.compile(r'(?i)(motívum|invokál|invokáci|(?<![\wáéíóöőúüű])nem(?![\wáéíóöőúüű]))')


def utvonal_vag(utvonal):
    """A zaro `/-` levagasa (a 2.29 `-/3` es a 2.30 `-/3/-` alakja igy osszevetheto; F131)."""
    while utvonal.endswith('/-'):
        utvonal = utvonal[:-2]
    return utvonal


def _tsv_ha_van(adat_dir, nev):
    ut = os.path.join(adat_dir, nev)
    if not os.path.exists(ut):
        return None
    return G.tsv_beolvas(ut)[1]


def szakasz_cimke_hibak(adat_dir):
    """A 17. szabaly hibalistaja (ures lista = rendben); None, ha nincs tabla."""
    sorok = _tsv_ha_van(adat_dir, 'szotar_szakasz_cimke.tsv')
    if sorok is None:
        return None
    hibak = []
    bdb = {}
    for r in _tsv_ha_van(adat_dir, 'bdb_szakaszok.tsv') or []:
        # F123.BDBGER: a BDB-szakasz kulcsa szócikk + útvonal (a Strongnak több szócikke lehet)
        bdb.setdefault(r['strong'], set()).add((r.get('bdb_id', ''), utvonal_vag(r['utvonal'])))
    thayer = {}
    for r in _tsv_ha_van(adat_dir, 'thayer_szakaszok.tsv') or []:
        thayer.setdefault(r['strong'], []).append(r['utvonal'])
    lexhiv = {(r['szotar'], r['strong'], r['jelentes_szam'])
              for r in (_tsv_ha_van(adat_dir, 'lexikon_hivatkozasok.tsv') or [])}
    tiltott = [r for r in (_tsv_ha_van(adat_dir, 'tiltott_fordulatok.tsv') or []) if r.get('minta')]

    kulcsok = {}
    ljsz = {}
    for r in sorok:
        k = (r['szotar'], r['strong'], r.get('bdb_id', ''), r['szakasz'])
        kulcsok[k] = kulcsok.get(k, 0) + 1
        if not (r.get('proveniencia') or '').strip():
            hibak.append('%s: üres proveniencia' % (k,))
        if r['szotar'] == 'BDB':
            if not r.get('bdb_id'):
                hibak.append('%s: üres bdb_id (a BDB-sor kulcsa szócikk + szakasz)' % (k,))
            elif (r['bdb_id'], utvonal_vag(r['szakasz'])) not in bdb.get(r['strong'], set()):
                hibak.append('%s: a szakasz nincs a bdb_szakaszok.tsv-ben (ebben a szócikkben)' % (k,))
        elif r.get('bdb_id'):
            hibak.append('%s: a bdb_id csak BDB-sorban állhat' % (k,))
        elif r['szotar'] == 'Thayer':
            if r['szakasz'] not in thayer.get(r['strong'], []):
                hibak.append('%s: a szakasz nincs a thayer_szakaszok.tsv-ben' % (k,))
        elif r['szotar'] == 'TBESG':
            if ('TBESG', r['strong'], r['szakasz']) not in lexhiv:
                hibak.append('%s: a szakasz nem lexikon_hivatkozasok.tsv-kulcs' % (k,))
        else:
            hibak.append('%s: ismeretlen szotar' % (k,))
        if r['lexikon_jelentes_szam']:
            lk = (r['szotar'], r['strong'], r['lexikon_jelentes_szam'])
            if lk not in lexhiv:
                hibak.append('%s: a lexikon_jelentes_szam (%s) nem lexikon_hivatkozasok.tsv-kulcs'
                             % (k, r['lexikon_jelentes_szam']))
            ljsz.setdefault(lk, []).append((r.get('bdb_id', ''), r['szakasz']))
        if r['cimke_hu'] and SZAKASZ_CIMKE_TILTOTT.search(r['cimke_hu']):
            hibak.append('%s: a címke tiltott minősítést tartalmaz: %r' % (k, r['cimke_hu']))
        for t in tiltott:
            if r['cimke_hu'] and re.search(t['minta'], r['cimke_hu'], re.I):
                hibak.append('%s: a címke tiltott fordulatot tartalmaz (tiltott_fordulatok.tsv: %s)'
                             % (k, t['magyar_alak']))
    for k, n in kulcsok.items():
        if n > 1:
            hibak.append('duplikált kulcs: %s (%d sor)' % (k, n))
    for lk, szak in ljsz.items():
        if len(szak) > 1:
            hibak.append('a(z) %s kutatói kulcs több szakaszra mutat: %s' % (lk, szak))

    return hibak


def szabaly17_szakasz_cimke(adat_dir):
    """F131 (DT372–d, SEMA 2.40): a szotar_szakasz_cimke.tsv minden sora letezo
    szakaszra mutat, a kutatoi kulcs letezo lexikon_hivatkozasok-kulcs, a cimke nem
    minosit, es nem tartalmaz tiltott fordulatot (tiltott_fordulatok.tsv). (F131.3.6: a
    Thayer atmeneti kezi hatarai kivezetve, a magyar Thayer a #142 sz<n> soraibol.)"""
    cim = '17. szotar_szakasz_cimke.tsv (SEMA 2.40)'
    hibak = szakasz_cimke_hibak(adat_dir)
    if hibak is None:
        return Sor(cim, 'KÉZI', megjegyzes='nincs adat/szotar_szakasz_cimke.tsv')
    if hibak:
        return Sor(cim, 'SÉRTÉS', len(hibak), hibak)
    return Sor(cim, 'RENDBEN')


# ---------------------------------------------------------------------------
# 18-21. F148 (UJ_MOTIVUM_VEDOKORLAT): az uj motivumok vedokorlatjai
# ---------------------------------------------------------------------------
# A kivetellista (a meg nem migralt motivumok, DT437) ugyanaz a fuggveny, amelyet a generator hiv
# (`szerep_karoli.kapcsolo_kivetelek`, `adat/funkcio_kapcsolok.tsv`): kivetellistas motivumon a 19-21. szabaly
# csak JELENTES, a 18. nem fut. A RETROAKTIV_IDK (8. szabaly) mas fogalom.

TAGOLATLAN = 'tagolatlan'  # DT438 (1): a `jelentes_szam` explicit erteke tagolatlan szocikknel (SEMA 2.2.2)
KOTELEZO_MEZOK_19 = ('karoli_szo', 'lexikon_szotar', 'lexikon_entry_id', 'jelentes_szam')

# 20. szabaly (N62): a `jelentes_hu` a szorol szol, nem a hely funkciojarol. A minta a funkcio-ertelmezes
# cimkeje; az igei „invokalni” a BDB *invoke* glosszaja (a szo jelentese), ezert csak a fonevi alak tiltott
# (F148 0.4: az `invokál` minta 26 hamis talalatot adott).
JELENTES_HU_TILTOTT = (
    ('zárójeles tagadó minősítés', re.compile(r'\(\s*NEM\b')),
    ('tagadó szerkezet', re.compile(r'(?i)tagadó szerkezet')),
    ('vádjaként', re.compile(r'(?i)vádjaként')),
    ('motívum', re.compile(r'(?i)motívum')),
    ('funkció', re.compile(r'(?i)funkció')),
    ('invokáció (értelmező címke)', re.compile(r'(?i)invokáci')),
)

# 21. szabaly: a generalt lap tisztasaga
LAP_HELYORZO_RE = re.compile(r'(?<![\w-])(?:DT|N|D)-F\d+[a-z]*\b')
LAP_HELYORZO_SZOVEGEK = ('Kézzel írandó',)
LAP_AZ_RE = re.compile(r'(?<!\w)a\(z\)')
LAP_DT_RE = re.compile(r'(?<![\w-])DT(\d+)\b')
LAP_N_RE = re.compile(r'(?<![\w-])N(\d+)\b')
LAP_UTOTAG = ('_TUDOMANYOS.md', '_TORZSCIKK.md')


def gerinc_kivetelek(adat_dir):
    """A kivetellista az adat-konyvtar `funkcio_kapcsolok.tsv`-jebol, a generatorral azonos fuggvennyel (DT437)."""
    return SZK.kapcsolo_kivetelek('SZOTARI_GERINC', os.path.join(adat_dir, 'funkcio_kapcsolok.tsv'))


def main_agon(kenyszer=None):
    """DT440: a main-allapot-e a futas. CI-ben a push a main-re; helyben a kivett ag neve. `kenyszer`
    ('main' / 'ag') felulirja (teszt, `--ag-allapot`)."""
    if kenyszer:
        return kenyszer == 'main'
    if os.environ.get('GITHUB_ACTIONS'):
        return (os.environ.get('GITHUB_EVENT_NAME') == 'push'
                and os.environ.get('GITHUB_REF') == 'refs/heads/main')
    try:
        import subprocess
        ag = subprocess.run(['git', 'rev-parse', '--abbrev-ref', 'HEAD'], cwd=ROOT, capture_output=True,
                            text=True, encoding='utf-8').stdout.strip()
    except OSError:
        return False
    return ag == 'main'


def _bdb_tagolatlan_strongok(adat_dir):
    """A BDB tagolatlan szocikkei (DT438): a Strongnak a `bdb_szakaszok.tsv`-ben csak `cim`/`fej` sora van."""
    utak = {}
    for r in _tsv_ha_van(adat_dir, 'bdb_szakaszok.tsv') or []:
        utak.setdefault(r['strong'], set()).add(r['utvonal'])
    return {s for s, u in utak.items() if u <= {'cim', 'fej'}}


def _verdikt(sertes, jelentes):
    return 'SÉRTÉS' if sertes else ('JELENTÉS' if jelentes else 'RENDBEN')


def _jelentes_osszeg(jelentes):
    """{id: n} → '… : n' felsorolas (a #123 haladasa)."""
    return '; '.join('%s: %d' % (i, n) for i, n in sorted(jelentes.items()))


def szabaly18_gerinc_cimke(adat_dir, elofordulasok, kivetel=None):
    """F148 (b) 18.: a gerincen allo motivum minden elofordulas-soran a `lexikon_szotar` + `lexikon_entry_id` +
    `jelentes_szam` altal kijelolt szakasznak van sora a `szotar_szakasz_cimke.tsv`-ben. A lekepezes a generator
    `kutatoi_szakasz`-a. Kivetellistas motivumon nem fut; a `tagolatlan` erteket a 19. szabaly ellenorzi."""
    cim = '18. Gerinc-Strong szakaszcímkéje (F148, SEMA 2.40)'
    import lexikon_general as LG
    kivetel = gerinc_kivetelek(adat_dir) if kivetel is None else kivetel
    sorok = _tsv_ha_van(adat_dir, 'szotar_szakasz_cimke.tsv')
    if sorok is None:
        return Sor(cim, 'KÉZI', megjegyzes='nincs adat/szotar_szakasz_cimke.tsv')
    adat = {'cimke': {LG.cimke_kulcs(r): r for r in sorok}}
    hibak = []
    for r in elofordulasok:
        if not r.get('id') or r['id'] in kivetel:
            continue
        kulcs, _minosito = LG.kutatoi_kulcs(r.get('jelentes_szam', ''))
        if kulcs == TAGOLATLAN:
            continue
        hely = '%s %s (%s %s „%s”)' % (r['id'], r['igehely'], r.get('lexikon_szotar', ''),
                                       r.get('lexikon_entry_id', ''), r.get('jelentes_szam', ''))
        if not (kulcs and r.get('lexikon_szotar') and r.get('lexikon_entry_id')):
            hibak.append('%s: nincs mire leképezni (üres mező)' % hely)
            continue
        try:
            ut = LG.kutatoi_szakasz(adat, r['lexikon_szotar'], r['lexikon_entry_id'], kulcs)
        except LG.GerincHiba as exc:
            hibak.append('%s: %s' % (hely, exc))
            continue
        if ut is None:
            hibak.append('%s: a szakasznak nincs sora a szotar_szakasz_cimke.tsv-ben' % hely)
    return Sor(cim, _verdikt(hibak, None), len(hibak) or None, hibak,
               megjegyzes='kivétellista (nem fut): %s' % ', '.join(sorted(kivetel)) if kivetel else None)


def szabaly19_kotelezo_mezok(adat_dir, elofordulasok, kivetel=None):
    """F148 (b) 19.: nem kivetellistas motivum elofordulas-soran a `karoli_szo`, a `lexikon_szotar`, a
    `lexikon_entry_id` es a `jelentes_szam` nem ures. DT438: tagolatlan BDB-szocikk nem lehet
    `lexikon_entry_id`, kiveve, ha a sor egyetlen Strongja az; akkor a `jelentes_szam` explicit `tagolatlan`.
    Kivetellistas motivumon JELENTES (darabszam), igy a #123 haladasa is latszik."""
    cim = '19. Kötelező szótári mezők (F148, SEMA 2.2.2)'
    kivetel = gerinc_kivetelek(adat_dir) if kivetel is None else kivetel
    tagolatlan = _bdb_tagolatlan_strongok(adat_dir)
    hibak, jelentes = [], {}
    for r in elofordulasok:
        if not r.get('id'):
            continue
        sor_hibak = ['üres `%s`' % m for m in KOTELEZO_MEZOK_19 if not (r.get(m) or '').strip()]
        jsz = (r.get('jelentes_szam') or '').strip()
        entry_tagolatlan = r.get('lexikon_szotar') == 'BDB' and r.get('lexikon_entry_id') in tagolatlan
        egy_strong = '+' not in (r.get('strong') or '')
        if jsz == TAGOLATLAN and not entry_tagolatlan:
            sor_hibak.append('`tagolatlan`, de a szócikk tagolt (vagy nem BDB)')
        elif entry_tagolatlan and not egy_strong:
            sor_hibak.append('tagolatlan szócikk (%s) összetett soron entry: a tagolt token legyen az entry'
                             % r['lexikon_entry_id'])
        elif entry_tagolatlan and jsz and jsz != TAGOLATLAN:
            sor_hibak.append('tagolatlan szócikknél a `jelentes_szam` `tagolatlan` (nem „%s”)' % jsz)
        if not sor_hibak:
            continue
        if r['id'] in kivetel:
            jelentes[r['id']] = jelentes.get(r['id'], 0) + 1
        else:
            hibak.append('%s %s: %s' % (r['id'], r['igehely'], '; '.join(sor_hibak)))
    megj = 'kivétellista, hiányos sor: %s' % _jelentes_osszeg(jelentes) if jelentes else None
    return Sor(cim, _verdikt(hibak, jelentes), (len(hibak) or sum(jelentes.values())) or None, hibak,
               megjegyzes=megj)


def szabaly20_jelentes_hu(adat_dir, elofordulasok, kivetel=None):
    """F148 (b) 20. (N62): a `jelentes_hu` a szorol szol -- funkcio-ertelmezes cimkeje nem allhat benne
    (JELENTES_HU_TILTOTT, plusz a `tiltott_fordulatok.tsv` mintai). Gerincen SERTES, kivetellistan JELENTES."""
    cim = '20. `jelentes_hu`: a szóról szól (F148, N62)'
    kivetel = gerinc_kivetelek(adat_dir) if kivetel is None else kivetel
    mintak = list(JELENTES_HU_TILTOTT) + [
        ('tiltott fordulat: %s' % t.get('magyar_alak', t['minta']), re.compile(t['minta'], re.I))
        for t in (_tsv_ha_van(adat_dir, 'tiltott_fordulatok.tsv') or []) if t.get('minta')]
    hibak, jelentes = [], {}
    for r in elofordulasok:
        ertek = r.get('jelentes_hu') or ''
        talalt = [nev for nev, m in mintak if ertek and m.search(ertek)]
        if not talalt:
            continue
        if r.get('id') in kivetel:
            jelentes[r['id']] = jelentes.get(r['id'], 0) + 1
        else:
            hibak.append('%s %s: %s („%s”)' % (r.get('id'), r.get('igehely'), ', '.join(talalt), ertek))
    megj = 'kivétellista: %s' % _jelentes_osszeg(jelentes) if jelentes else None
    return Sor(cim, _verdikt(hibak, jelentes), (len(hibak) or sum(jelentes.values())) or None, hibak,
               megjegyzes=megj)


def _letezo_tetelek(gyoker):
    """(DT-szamok, N-szamok): a `DONTESEK.md` `| DT<n> |` sorai, a `NYITOTT_FELADATOK.md` `**N<n>` (nyitott) es
    `* N<n> —` (lezart) tetelei."""
    def olvas(nev):
        ut = os.path.join(gyoker, nev)
        if not os.path.exists(ut):
            return None
        with open(ut, encoding='utf-8') as f:
            return f.read()
    d, n = olvas('DONTESEK.md'), olvas('NYITOTT_FELADATOK.md')
    if n is not None:      # F0.72: az archivalt lezart tetelek is leteznek
        n += '\n' + (olvas('archivum/NYITOTT_FELADATOK_lezart.md') or '')
    return (None if d is None else set(re.findall(r'^\| DT(\d+) \|', d, re.M)),
            None if n is None else (set(re.findall(r'\*\*N(\d+)\b', n))
                                    | set(re.findall(r'^\s*\*\s+N(\d+)\s+—', n, re.M))))


def lap_hibak(szoveg, letezo_dt, letezo_n, dontes_allapot=None):
    """A 21. szabaly egy lapra: {(i)/(ii)/(iv): [lelet]}. A (iii) (jeloletlen forditatlan egyseg) nem gepi:
    a merese renderelest kivan (N-F148a, `naplok/F148_meres.py --forditas`). F182 (F27): a (iv) az ervenytelen
    (felulirt, visszavont, okafogyott; a `DONTESEK.md` jelolese, `dontes_allapot`) dontesre hivatkozast is jelzi."""
    ki = {'i': [], 'ii': [], 'iv': []}
    for h in sorted(set(LAP_HELYORZO_RE.findall(szoveg))):
        ki['i'].append('helyőrző: %s' % h)
    for t in LAP_HELYORZO_SZOVEGEK:
        if t in szoveg:
            ki['i'].append('helyőrző-szöveg: „%s”' % t)
    n_az = len(LAP_AZ_RE.findall(szoveg))
    if n_az:
        ki['ii'].append('„a(z)” × %d' % n_az)
    if letezo_dt is not None:
        for d in sorted({x for x in LAP_DT_RE.findall(szoveg) if x not in letezo_dt}, key=int):
            ki['iv'].append('nem létező döntés: DT%s' % d)
    if letezo_n is not None:
        for d in sorted({x for x in LAP_N_RE.findall(szoveg) if x not in letezo_n}, key=int):
            ki['iv'].append('nem létező nyitott tétel: N%s' % d)
    if dontes_allapot:
        for d in sorted({x for x in LAP_DT_RE.findall(szoveg)}, key=int):
            a = dontes_allapot.get('DT' + d)
            if a and not a['ervenyes']:
                ki['iv'].append('érvénytelen döntés a lapon: DT%s (%s%s)' % (
                    d, a['ok'], (', helyette: %s' % a['utod']) if a['utod'] else ''))
    return ki


def szabaly21_lap_tisztasag(adat_dir, kivetel=None, main=None):
    """F148 (b) 21.: a generalt lexikonlap (`*_TUDOMANYOS.md`, `*_TORZSCIKK.md`) tisztasaga: (i) nincs helyorzo,
    (ii) nincs „a(z)”, (iv) minden DT/N hivatkozas letezo tetelre mutat. Sulyossag (DT440): az (i) az agon
    JELENTES, a main-en SERTES; a (ii) es a (iv) gerinces lapon mindig SERTES; kivetellistas motivum lapjan minden
    JELENTES. A (iii) nem gepi (N-F148a)."""
    cim = '21. Generált lap tisztasága (F148)'
    kivetel = gerinc_kivetelek(adat_dir) if kivetel is None else kivetel
    gyoker = os.path.dirname(os.path.abspath(adat_dir))
    lex_dir = os.path.join(gyoker, 'lexikon')
    if not os.path.isdir(lex_dir):
        return Sor(cim, 'KÉZI', megjegyzes='nincs lexikon/ könyvtár')
    main = main_agon() if main is None else main
    letezo_dt, letezo_n = _letezo_tetelek(gyoker)
    import dontes_allapot as DA
    dontes_allapot = DA.betolt(gyoker)
    hibak, jelentes = [], []
    for nev in sorted(os.listdir(lex_dir)):
        utotag = next((u for u in LAP_UTOTAG if nev.endswith(u)), None)
        if not utotag:
            continue
        mid = nev[:-len(utotag)]
        with open(os.path.join(lex_dir, nev), encoding='utf-8') as f:
            szoveg = f.read()
        for pont, leletek in sorted(lap_hibak(szoveg, letezo_dt, letezo_n, dontes_allapot).items()):
            for lelet in leletek:
                sor = '%s (%s): %s' % (nev, pont, lelet)
                if mid in kivetel or (pont == 'i' and not main):
                    jelentes.append(sor)
                else:
                    hibak.append(sor)
    megj = ['%s-állapot' % ('main' if main else 'ág'), '(iii) nem gépi: N-F148a']
    if letezo_dt is None or letezo_n is None:
        megj.append('a (iv) részben nem fut (nincs DONTESEK.md / NYITOTT_FELADATOK.md)')
    return Sor(cim, _verdikt(hibak, jelentes), (len(hibak) or len(jelentes)) or None, hibak or jelentes,
               megjegyzes='; '.join(megj))



KIEJTES_TANULMANY_MAPPAK = ('tematikus_lezart', 'genezis', 'ujszovetseg', 'melyelemzesek')


def _kiejtes_fajlok(gyoker):
    """A 22. szabaly hatokore: a lexikon/*_TUDOMANYOS.md es a tanulmanyok (CLAUDE.md forras-retege: a
    tematikus_lezart/, genezis/, ujszovetseg/, melyelemzesek/ kozvetlen .md fajljai; a naplok/ almappa es a
    Konnyu_ellenorzes*osszesito* osszesitok nem; `# GENERALT:` fejleces fajl sem, mert az a lexikon-agon van)."""
    ki = []
    lex_dir = os.path.join(gyoker, 'lexikon')
    if os.path.isdir(lex_dir):
        ki += [os.path.join(lex_dir, n) for n in sorted(os.listdir(lex_dir)) if n.endswith('_TUDOMANYOS.md')]
    for mappa in KIEJTES_TANULMANY_MAPPAK:
        d = os.path.join(gyoker, mappa)
        if not os.path.isdir(d):
            continue
        for n in sorted(os.listdir(d)):
            ut = os.path.join(d, n)
            if n.endswith('.md') and os.path.isfile(ut) and not ('osszesito' in n and n.startswith('Konnyu_ellenorzes')):
                ki.append(ut)
    return ki


def szabaly22_kiejtes_hiany(adat_dir):
    """F125 (JELENTES, nem gatol; DT-F125b): hany heber/gorog szo kap a szakaszban (ket `##`/`###` cim kozott)
    egyszer sem kiejtest (`kiejtes_szoveg.elemez_szakaszonkent`) a `lexikon/*_TUDOMANYOS.md`-n es a tanulmanyokon
    (`tematikus_lezart/`, `genezis/`, `ujszovetseg/`, `melyelemzesek/`). Ha a szakasz barmelyik elofordulasa kap
    kiejtest, nem jelez. A kiejtes-szabaly: sablonok/PaRDeS_gyorsreferencia.md."""
    cim = '22. Kiejtés nélküli héber/görög szó (F125)'
    gyoker = os.path.dirname(os.path.abspath(adat_dir))
    fajlok = _kiejtes_fajlok(gyoker)
    if not fajlok:
        return Sor(cim, 'KÉZI', megjegyzes='nincs lexikon/ és tanulmány-könyvtár')
    import kiejtes_szoveg as KSZ
    peldak, ossz = [], 0
    for ut in fajlok:
        with open(ut, encoding='utf-8') as f:
            szoveg = f.read()
        if szoveg.lstrip().startswith('# GENERÁLT:') and not ut.endswith('_TUDOMANYOS.md'):
            continue
        hianyok = KSZ.elemez_szakaszonkent(szoveg)
        ossz += len(hianyok)
        if hianyok:
            peldak.append('%s: %d (pl. %s, sor %d)' % (os.path.relpath(ut, gyoker).replace(os.sep, '/'),
                                                       len(hianyok), hianyok[0][3], hianyok[0][0]))
    return Sor(cim, 'JELENTÉS' if ossz else 'RENDBEN', ossz or None, peldak,
               megjegyzes='nem gátol; kézi részben a forrásban kell javítani')


def szabaly23_proza_lefedettseg(adat_dir):
    """F125 (JELENTES, nem gatol, DT-F125a): motivumonkent az adatlelet, amelyet a kezi proza
    (`motivumok/[ID].md`) nem nevez meg (eloforduls, kapcsolat, motivumkozi kapcsolat, nyitott jelolt);
    a gyujto mondat („N egyedi igehely”) kulon kategoria. Reszletek: `eszkozok/proza_lefedettseg.py`."""
    cim = '23. Próza-lefedettség (F125)'
    gyoker = os.path.dirname(os.path.abspath(adat_dir))
    mot_dir = os.path.join(gyoker, 'motivumok')
    if not os.path.isdir(mot_dir):
        return Sor(cim, 'KÉZI', megjegyzes='nincs motivumok/ könyvtár')
    import proza_lefedettseg as PL
    peldak, ossz = [], 0
    for nev in sorted(os.listdir(mot_dir)):
        if not nev.endswith('.md'):
            continue
        mid = nev[:-3]
        try:
            os_ = PL.osszesit(mid, gyoker)
        except (OSError, KeyError):
            continue
        hiany = sum(v[3] for v in os_.values())
        ossz += hiany
        if hiany:
            peldak.append('%s: %s' % (mid, ', '.join('%s %d' % (k, v[3]) for k, v in os_.items() if v[3])))
    return Sor(cim, 'JELENTÉS' if ossz else 'RENDBEN', ossz or None, peldak,
               megjegyzes='nem gátol; lista: python eszkozok/proza_lefedettseg.py <ID>')


# 24. szabaly (TEREMT-002, 2026-11-02, a felhasznalo hibajelzese: a lap Kivonataban nyers `[^koll]` jelek): a generalt
# lap minden labjegyzet-hivatkozasanak van definicioja. A generator (`lexikon_general.res_labjegyzetek_alkalmaz`) a
# kezi resek nevesitett lablegyzeteit a forras „Proveniencia-sorok” szakaszabol hozza at.
LJ_HIV_RE = re.compile(r'\[\^([^\]\s]+)\](?!:)')
LJ_DEF_RE = re.compile(r'^\[\^([^\]\s]+)\]:', re.M)


def lap_labjegyzet_hianyok(szoveg):
    """A lap definicio nelkuli labjegyzet-hivatkozasai, elso elofordulasuk sorrendjeben."""
    defs = set(LJ_DEF_RE.findall(szoveg))
    return list(dict.fromkeys(k for k in LJ_HIV_RE.findall(szoveg) if k not in defs))


def szabaly24_labjegyzet_definicio(adat_dir):
    """A generalt lexikonlapon (`*_TUDOMANYOS.md`, `*_TORZSCIKK.md`) definicio nelkuli labjegyzet-hivatkozas
    SERTES: a lapon nyers `[^kulcs]` jelkent latszik."""
    cim = '24. Lábjegyzet-definíció a generált lapon'
    lex_dir = os.path.join(os.path.dirname(os.path.abspath(adat_dir)), 'lexikon')
    if not os.path.isdir(lex_dir):
        return Sor(cim, 'KÉZI', megjegyzes='nincs lexikon/ könyvtár')
    hibak = []
    for nev in sorted(os.listdir(lex_dir)):
        if not any(nev.endswith(u) for u in LAP_UTOTAG):
            continue
        with open(os.path.join(lex_dir, nev), encoding='utf-8') as f:
            hiany = lap_labjegyzet_hianyok(f.read())
        if hiany:
            hibak.append('%s: %d definíció nélküli hivatkozás (%s)' % (nev, len(hiany), ', '.join(hiany[:12])))
    return Sor(cim, 'SÉRTÉS' if hibak else 'RENDBEN', len(hibak) or None, hibak)


def szabaly25_proza_1a(adat_dir):
    """DT-F1Aa (b) (JELENTES, nem gatol; a Feed 6. kapuja piros ra): motivumonkent az 1/a igehelyei,
    amelyek alatt nincs kerek proza vagy „Funkció:” sor, az arany lap (ISTENTISZT-001) mercejevel.
    A merest a `lexikon/[ID]_TUDOMANYOS.md` lapon vegzi (`eszkozok/proza_1a.py`), mert az olvaso
    a lapot latja: a hianyzo adat es a generator kihagyasa is megjelenik."""
    cim = '25. Az 1/a igehelyenkénti prózája (arany lap)'
    gyoker = os.path.dirname(os.path.abspath(adat_dir))
    import proza_1a as P
    idk = P.lap_idk(gyoker)
    if not idk:
        return Sor(cim, 'KÉZI', megjegyzes='nincs lexikon/ könyvtár')
    peldak, ossz = [], 0
    for mid in idk:
        d = P.osszesit(P.lap_meres(mid, gyoker) or [])
        hiany = d['igehely'] - d['arany']
        ossz += hiany
        if hiany:
            peldak.append('%s: %d/%d igehely nem arany szintű (próza töredék %d, hiányzik %d; Funkció töredék %d, '
                          'hiányzik %d)' % (mid, hiany, d['igehely'], d['töredék'], d['hiányzik'],
                                            d['funkcio_töredék'], d['funkcio_hiányzik']))
    return Sor(cim, 'JELENTÉS' if ossz else 'RENDBEN', len(peldak) or None, peldak,
               megjegyzes='%d igehely; nem gátol; lista: python eszkozok/proza_1a.py <ID> --reszletes' % ossz)

# ---------------------------------------------------------------------------
# Q1 / Q7 -- --study
# ---------------------------------------------------------------------------

import re

FOCIM_RE = re.compile(r'^## (\d+)\.', re.M)


def q1_szerkezeti_teljesseg(study_szoveg):
    """RENDBEN / (SÉRTÉS, hianyzo_vagy_ures lista) -- a '## 1.'-'## 6.'
    szamozott focimek megvannak-e, es egyik torzse sem ures. A cim szoveget
    nem vizsgalja."""
    talalatok = {}
    pozicio = [(m.start(), int(m.group(1))) for m in FOCIM_RE.finditer(study_szoveg)]
    hatarok = pozicio + [(len(study_szoveg), None)]
    for i, (start, szam) in enumerate(pozicio):
        vege = hatarok[i + 1][0]
        # a torzs a cimsor sorvegetol a kovetkezo '## ' cimig
        sor_vege = study_szoveg.index('\n', start) if '\n' in study_szoveg[start:] else vege
        torzs = study_szoveg[sor_vege:vege].strip()
        talalatok[szam] = torzs

    hianyzo = [n for n in range(1, 7) if n not in talalatok]
    ures = [n for n in range(1, 7) if n in talalatok and not talalatok[n]]
    if hianyzo or ures:
        problemak = []
        if hianyzo:
            problemak.append('hiányzó főcím(ek): %s' % ', '.join('## %d.' % n for n in hianyzo))
        if ures:
            problemak.append('üres törzsű főcím(ek): %s' % ', '.join('## %d.' % n for n in ures))
        return False, problemak
    return True, []


def forras_study_illeszkedik(forras_study_ertek, study_fajl_relativ):
    reszek = [r.strip() for r in (forras_study_ertek or '').split(';') if r.strip()]
    return study_fajl_relativ in reszek


def study_ellenorzes(study_path, motivumok, elofordulasok, auditok, datasetek):
    """[Sor] -- Q1, Q2-Q6 (KÉZI), Q7 + 8/b + 8/c egy study-fajlra."""
    rel = os.path.relpath(study_path, ROOT).replace(os.sep, '/')
    with open(study_path, encoding='utf-8') as f:
        szoveg = f.read()

    rendben, problemak = q1_szerkezeti_teljesseg(szoveg)
    if rendben:
        sorok = [Sor('Q1 (%s)' % rel, 'RENDBEN')]
    else:
        sorok = [Sor('Q1 (%s)' % rel, 'SÉRTÉS', len(problemak), problemak)]

    for q in ('Q2', 'Q3', 'Q4', 'Q5', 'Q6'):
        sorok.append(Sor('%s (%s)' % (q, rel), 'KÉZI',
                          megjegyzes='ítéletet igényel, l. F8_BRIEF.md G4'))

    erintett_id = [m['id'] for m in motivumok if forras_study_illeszkedik(m.get('forras_study'), rel)]
    if not erintett_id:
        sorok.append(Sor('Q7 (%s)' % rel, 'SÉRTÉS', 1,
                          ['egyetlen motivumok.tsv sor forras_study-ja sem tartalmazza ezt a fájlt']))
    else:
        felteteles = _felteteles_datasetek(datasetek)
        for motivum_id in erintett_id:
            q7_sor, _ = szabaly8_dataset_lefedettseg_gepi(motivumok, elofordulasok, auditok,
                                                           datasetek, csak_id=motivum_id)
            q7_sor.cim = 'Q7 (%s, %s)' % (rel, motivum_id)
            if q7_sor.verdict == 'RENDBEN' and felteteles:
                q7_sor.verdict = 'RENDBEN (mindig)'
            sorok.append(q7_sor)
            sorok.append(szabaly8b_feltetel_datasetek(
                datasetek, cim='8/b (%s, %s). Feltételes datasetek' % (rel, motivum_id)))
            sorok.append(szabaly8c_kezi_lefedettseg(
                motivumok, elofordulasok, auditok, datasetek, csak_id=motivum_id,
                cim='8/c (%s, %s). Kézi dataset-lefedettség' % (rel, motivum_id)))
    return sorok


# ---------------------------------------------------------------------------
# Fő futás
# ---------------------------------------------------------------------------

def osszesito(sorok):
    """A 'RENDBEN (mindig)' is a RENDBEN kosarba szamit (F8.5a)."""
    darab = {'RENDBEN': 0, 'SÉRTÉS': 0, 'KÉZI': 0, 'JELENTÉS': 0}
    for s in sorok:
        alap = s.verdict.split(' ', 1)[0]
        darab[alap] = darab.get(alap, 0) + 1
    return darab


def szabaly26_bdb_szakasz_hu(adat_dir):
    """F123.BDBILL, DT-F123z (SERTES, gatol): a generalt `bdb_szakasz_hu.tsv` (SEMA 2.32) torzse egyezzen azzal, amit a
    `hu_illeszt.py` a mai `bdb_szakaszok.tsv` + `forditasok.tsv`-bol ad: minden BDB-forditasu
    Strongnak legyen sora, a szakaszos forditas a sajat `sz<n>` sorabol (DT-F123y), elavult hash es fols sor nelkul. A
    fejlec (a bemenetek hash-e) es a `proveniencia` `ts=` resze nem szamit. Javitas: `python eszkozok/bdb_jelolt/hu_illeszt.py
    --ts <nap>` (determinisztikus, koltsegmentes). Az ok: a tabla 2026-10-18 utan 7 416 Strongnal hianyzott, 98-nal elavult
    volt, es ez a lapon csendben angol szoveget / idegen szakaszt adott (naplok/F123_BDBILL_meres.md)."""
    cim = '26. A BDB-szakaszfordítás táblája naprakész (bdb_szakasz_hu.tsv)'
    if not all(os.path.exists(os.path.join(adat_dir, f)) for f in ('bdb_szakaszok.tsv', 'forditasok.tsv')):
        return Sor(cim, 'KÉZI', megjegyzes='hiányzik a szakasztábla vagy a fordítások')
    import importlib.util
    ut = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'bdb_jelolt', 'hu_illeszt.py')
    spec = importlib.util.spec_from_file_location('hu_illeszt_e26', ut)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    hibak = m.kapu_elteresek(adat_dir)
    if hibak:
        return Sor(cim, 'SÉRTÉS', len(hibak), hibak, megjegyzes='javítás: python eszkozok/bdb_jelolt/hu_illeszt.py --ts <nap>')
    return Sor(cim, 'RENDBEN')


GERINC_BDB_CIM_RE = re.compile(r'^##### (H\d{4})\b.*· BDB\s*$')
# F182: a kétrétegű kártya apparátusában a szócikkfej olvasható alakban áll („**BDB 2699. szócikk**”, N-F187b); mindkét alak
GERINC_SZOCIKK_FEJ_RE = re.compile(r'^\*\*BDB ?(\d+)(?:\. szócikk)?(?: · [^*]*)?\*\*')


def bdb_szocikk_sorrend(adat_dir):
    """{strong: [bdb_id, ...]} a `bdb_szakaszok.tsv` (2.30) sorrendjében, es a sorok {strong: [sor, ...]}."""
    sorok = {}
    for r in _tsv_ha_van(adat_dir, 'bdb_szakaszok.tsv') or []:
        sorok.setdefault(r['strong'], []).append(r)
    ids = {}
    for s, rs in sorok.items():
        rs.sort(key=lambda r: int(r['sorszam']))
        for r in rs:
            if r.get('bdb_id', '') not in ids.setdefault(s, []):
                ids[s].append(r.get('bdb_id', ''))
    return ids, sorok


def gerinc_szocikk_hibak(adat_dir):
    """A 27. szabaly: (hibak, jelentes). Hiba: a lap BDB-gerince (`##### H… · BDB`) egy tobb szocikku Strongnal nem
    szocikkenkent all (a szocikkek fejcime — `**BDB<n> · …**` — nem pontosan a 2.30 szocikkei, a BDB sorrendjeben): ilyenkor
    a regi generator kulonbozo szocikkek azonos utvonalu szakaszait egy szakaszba vonta. Jelentes: a 2.32 jelolo nelkuli,
    magyar szoveg nelkuli sora, amelynek szovege egy masik szocikk soraban all (a lapon jelolve, a forras a
    `hu_illeszt.py`)."""
    gyoker = os.path.dirname(os.path.abspath(adat_dir))
    lex_dir = os.path.join(gyoker, 'lexikon')
    ids, szak = bdb_szocikk_sorrend(adat_dir)
    hu = {(r['strong'], r['sorszam']): r for r in (_tsv_ha_van(adat_dir, 'bdb_szakasz_hu.tsv') or [])}
    hibak, jelentes = [], []
    if not os.path.isdir(lex_dir):
        return None, None
    for nev in sorted(os.listdir(lex_dir)):
        if not nev.endswith('_TUDOMANYOS.md'):
            continue
        with open(os.path.join(lex_dir, nev), encoding='utf-8') as f:
            sorok = f.read().split('\n')
        i = 0
        while i < len(sorok):
            m = GERINC_BDB_CIM_RE.match(sorok[i])
            if not m:
                i += 1
                continue
            strong = m.group(1)
            j = i + 1
            while j < len(sorok) and not sorok[j].startswith('#'):
                j += 1
            fejek = ['BDB' + f.group(1) for f in (GERINC_SZOCIKK_FEJ_RE.match(x) for x in sorok[i + 1:j]) if f]
            vart = ids.get(strong, [])
            if len(vart) > 1 and fejek != vart:
                hibak.append('%s %s: a BDB-gerinc nem szócikkenként áll (a lapon: %s; a bdb_szakaszok.tsv szócikkei: %s), '
                             'így különböző szócikkek azonos útvonalú szakaszai egy szakaszba kerülnek'
                             % (nev, strong, ', '.join(fejek) or 'nincs szócikkfej', ', '.join(vart)))
            if len(vart) > 1:
                utolso = None
                for r in szak.get(strong, []):
                    h = hu.get((strong, r['sorszam'])) or {}
                    if h.get('szoveg_hu'):
                        utolso = r
                    elif (h.get('kategoria') == 'jelolo_nelkul' and utolso is not None and r['utvonal'] != 'cim'
                          and utolso.get('bdb_id') != r.get('bdb_id')):
                        jelentes.append('%s %s: a %s %s sor magyar szövege a %s %s sorában áll (bdb_szakasz_hu.tsv, '
                                        'jelölő nélküli sor szócikkhatáron át)'
                                        % (nev, strong, r.get('bdb_id'), r['utvonal'], utolso.get('bdb_id'), utolso['utvonal']))
            i = j
    return hibak, jelentes


def szabaly27_gerinc_szocikkenkent(adat_dir):
    """F123.BDBGER (DT-F123ga): a lap BDB-gerince szocikkenkent all — egy szakasz nem vonja ossze tobb BDB-szocikk
    (`bdb_id`) szoveget (SERTES, gatol). A 2.32 szocikkhataron at elnyelt sora JELENTES (a lapon jelolve; javitasa a
    `hu_illeszt.py`-e, N-F123ga)."""
    cim = '27. A BDB-gerinc szócikkenként (F123.BDBGER)'
    hibak, jelentes = gerinc_szocikk_hibak(adat_dir)
    if hibak is None:
        return Sor(cim, 'KÉZI', megjegyzes='nincs lexikon/ könyvtár')
    return Sor(cim, _verdikt(hibak, jelentes), (len(hibak) or len(jelentes)) or None, hibak or jelentes,
               megjegyzes='javítás: a lap újragenerálása (python eszkozok/generalt_nezetek.py --ir; átnézés: --gyoker <mappa> --id <ID> --jelentes <fájl>)' if hibak else None)


# 28. szabaly (F123.EGYEB, a felhasznalo, 2026-11-04: „ne legyen olyan indok, hogy egyéb”, „sehol”): az 1/b. blokkban
# nincs „egyéb” elutasitasi ok es „Egyéb” jelolesi csoport. Ket meres: (a) az adat — minden lapos motivum elutasitott /
# nyitva jeloltje besorolhato (`szerep_kizart.hianyok`, ugyanaz, amit a generator hiv, es amelyen a generalas megall);
# (b) a lap — a generalt 1/b. blokkban nem all regi alaku „egyéb” (kezi atiras vagy elavult lap).
KIZART_BLOKK_RE = re.compile(r'<!-- GENERÁLT-KEZDET: [^>]*#kizart \|.*?<!-- GENERÁLT-VÉGE: [^>]*#kizart -->', re.S)
KIZART_EGYEB_RE = (
    ('elutasítási ok', re.compile(r'\*\*elutasítva\*\* — egyéb\b|\*\*Az elutasítás okai:\*\*.*?\begyéb \d+')),
    ('jelölési csoport', re.compile(r'^\*\*Egyéb\*\* \(\d+\)|\*\*A jelölés forrása:\*\*.*?\bEgyéb \d+|egyéb jelölés',
                                    re.M)),
)


def kizart_egyeb_lapon(szoveg):
    """[(fajta, talalat)] a lap generalt 1/b. blokkjaban allo „egyéb” kategoriak."""
    ki = []
    for blokk in KIZART_BLOKK_RE.findall(szoveg):
        for fajta, rx in KIZART_EGYEB_RE:
            ki.extend((fajta, m.group(0)[:60]) for m in rx.finditer(blokk))
    return ki


def szabaly28_kizart_egyeb(adat_dir):
    """F123.EGYEB (SERTES, gatol): az olvasoi lap 1/b. blokkjaban nem allhat „egyéb” elutasitasi ok vagy „Egyéb”
    jelolesi csoport. Javitas: uj minta az `adat/elutasitasi_okok.tsv`-ben, ill. uj szabaly a
    `szerep_kizart.jeloles_oka`-ban, majd a lap ujrageneralasa — a lapon kezzel nem."""
    cim = '28. Nincs „egyéb” az 1/b. blokkban (F123.EGYEB)'
    import szerep_kizart as SZKZ
    gyoker = os.path.dirname(os.path.abspath(adat_dir))
    lex_dir = os.path.join(gyoker, 'lexikon')
    if not os.path.isdir(lex_dir):
        return Sor(cim, 'KÉZI', megjegyzes='nincs lexikon/ könyvtár')
    lapok = sorted(n for n in os.listdir(lex_dir) if n.endswith('_TUDOMANYOS.md'))
    _, jeloltek = G.tsv_beolvas(os.path.join(adat_dir, 'jeloltek.tsv'))
    jeloltek = [r for r in G.elofordulas_jeloltek(jeloltek) if r.get('dontes') in ('elutasítva', 'nyitva')]
    okok_ut = os.path.join(adat_dir, 'elutasitasi_okok.tsv')
    hibak = []
    for nev in lapok:
        mid = nev[:-len('_TUDOMANYOS.md')]
        hiany = SZKZ.hianyok([r for r in jeloltek if r['id'] == mid], mid, SZKZ.okok(mid, okok_ut))
        if hiany:
            hibak.append('%s: %d be nem sorolható jelölt (%s)' % (
                mid, len(hiany), ', '.join('%s: %s' % x for x in hiany[:8])))
        with open(os.path.join(lex_dir, nev), encoding='utf-8') as f:
            lapon = kizart_egyeb_lapon(f.read())
        if lapon:
            hibak.append('%s: a lap 1/b. blokkjában %d „egyéb” (%s)' % (
                nev, len(lapon), ', '.join('%s: %s' % x for x in lapon[:4])))
    return Sor(cim, 'SÉRTÉS' if hibak else 'RENDBEN', len(hibak) or None, hibak,
               megjegyzes=('javítás: minta az adat/elutasitasi_okok.tsv-ben vagy szabály a szerep_kizart.jeloles_oka-ban, '
                           'majd újragenerálás' if hibak else None))
def indoklas_belso_hibak(adat_dir):
    """[(id, igehely, jelolt_tipus, a belső jel)] a `jeloltek.tsv` azon soraira, amelyek `indoklas` mezője belső jelet
    hordoz (az `olvasoi_kapu.BELSO` mintái: döntés-azonosító, F-/N-tétel, fájlnév, `manual`, „gerinc”, munkafolyamat-
    szereplő). A belső nyom helye a `dontes_ref` (SEMA 2.4, F123.INDOKLAS)."""
    import olvasoi_kapu as K
    ut = os.path.join(adat_dir, 'jeloltek.tsv')
    if not os.path.exists(ut):
        return None
    _fej, sorok = G.tsv_beolvas(ut)
    ki = []
    for r in sorok:
        jelek = [nev + ': ' + m.group(0) for rx, nev in K.BELSO for m in [rx.search(r.get('indoklas') or '')] if m]
        if jelek:
            ki.append((r.get('id', ''), r.get('igehely', ''), r.get('jelolt_tipus', ''), '; '.join(jelek)))
    return ki


def szabaly29_indoklas_belso(adat_dir):
    """F123.INDOKLAS: a `jeloltek.tsv` `indoklas` mezője olvasói szöveg, belső jel nélkül (SÉRTÉS, gátol).
    A lapon az indoklás olvasói szövegként jelenik meg; a döntés-azonosító, a fájlnév és a proveniencia a `dontes_ref`
    mezőbe való (a nyílt adat kutatója ott, kódkönyvön át éri el)."""
    cim = '29. A jelölt indoklása belső jel nélkül (F123.INDOKLAS)'
    hibak = indoklas_belso_hibak(adat_dir)
    if hibak is None:
        return Sor(cim, 'KÉZI', megjegyzes='nincs adat/jeloltek.tsv')
    peldak = ['%s / %s (%s): %s' % h for h in hibak]
    return Sor(cim, _verdikt(peldak, []), len(peldak) or None, peldak,
               megjegyzes=('javítás: a belső jel a `dontes_ref`-be, az indoklás a döntés tartalmát mondja ki '
                           '(minta: eszkozok/indoklas_szetvalaszt.py)') if peldak else None)


# 31. szabaly (DT597, 2026-11-04): adat nelkuli szerkezeti blokk nem allhat olvasoi lapon. A 2/b. „Kiegeszito
# szotari adatok” res 9 lapbol 8-on csak hianymondatot hordozott (a SECE a 2. szakaszban all, MCGED-sor nincs): ez
# nem kutatasi hiany, hanem adat nelkuli szerkezeti blokk. A generator (`lexikon_general.OPCIONALIS_RESEK`) ilyenkor a
# rest kihagyja; a szabaly azt orzi, hogy ilyen blokk ne maradjon a lapon. Gatol a migralt lapon (E28-lista: a lapot
# a mai generator tartja karban); a regi sablonu, nem migralt lapon JELENTES, mert azt a DT507 (a) szerint nem
# generaljuk ujra a regi forrasretegbol -- a #123 migracioja utan a generator a blokkot magatol elhagyja.


def szabaly31_ures_szerkezeti_blokk(adat_dir):
    """SERTES, ha egy generalt lexikonlapon (`*_TUDOMANYOS.md`) opcionalis res (`lexikon_general.OPCIONALIS_RESEK`)
    adat nelkul all: a torzse a GENERALT-RES jelolon es a proveniencia-soron kivul csak a hianymondata. A kutatasi
    ures eredmeny NEM ilyen, es a szabaly nem erinti: a szerepmatrix „üres blokk: javaslat” cellaja, a Minosites
    „nincs” mondatai, az ures `domen`-eredmeny es a tobbi lekerdezes kimondott ures kimenete a lapon marad (CLAUDE.md
    3. szabaly: az ures eredmeny elfogadhato es explicit jelolendo). A nem migralt (regi sablonu) lapon a talalat
    JELENTES (DT507 (a): ezek a lapok a #123 migraciojaig nem generalodnak ujra)."""
    cim = '31. Adat nélküli szerkezeti blokk az olvasói lapon'
    lex_dir = os.path.join(os.path.dirname(os.path.abspath(adat_dir)), 'lexikon')
    if not os.path.isdir(lex_dir):
        return Sor(cim, 'KÉZI', megjegyzes='nincs lexikon/ könyvtár')
    import lexikon_general as LG
    import torzscikk_general as TG
    migralt = TG.migralt_idk(os.path.dirname(os.path.abspath(adat_dir)))
    hibak, jelentes = [], []
    for nev in sorted(os.listdir(lex_dir)):
        if not nev.endswith('_TUDOMANYOS.md'):
            continue
        with open(os.path.join(lex_dir, nev), encoding='utf-8') as f:
            szoveg = f.read().replace('\r\n', '\n')
        motivum_id = nev[:-len('_TUDOMANYOS.md')]
        cel = hibak if motivum_id in migralt else jelentes
        try:
            uresek = LG.lap_ures_szerkezeti_resek(szoveg, {'id': motivum_id})
        except (KeyError, ValueError) as exc:
            cel.append('%s: a rés-határ nem olvasható (%s)' % (nev, exc))
            continue
        for res in uresek:
            cel.append('%s: a(z) %s rés csak hiánymondatot hordoz%s'
                       % (nev, res, '' if cel is hibak else ' (nem migrált lap, DT507: a #123 migrációja javítja)'))
    megj = ('a kutatási üres eredmény (pl. „üres blokk: javaslat” a szerepmátrixban) nem ilyen blokk, '
            'a lapon marad')
    if hibak:
        megj = 'javítás: a lap újragenerálása (python eszkozok/generalt_nezetek.py --ir; átnézés: --gyoker <mappa> --id <ID> --jelentes <fájl>); ' + megj
    return Sor(cim, _verdikt(hibak, jelentes), (len(hibak) or len(jelentes)) or None, hibak or jelentes,
               megjegyzes=megj)


# ---------------------------------------------------------------------------
# 30. F123.LAPJAVIT (DT-F123f, SEMA 2.49): lap_javitasok.tsv
# ---------------------------------------------------------------------------

LAP_JAVITASOK_FEJLEC = ['id', 'hely', 'tipus', 'gond', 'regi', 'uj', 'javasolta', 'jovahagyta', 'datum',
                        'proveniencia']
LAP_JAVITAS_TIPUS = {'próza', 'adat', 'forrás', 'generátor'}
LAP_JAVITAS_GOND = {'homályos', 'pontatlan', 'szakszó', 'ellentmond az adatnak'}
LAP_JAVITAS_MODELLNEV = re.compile(r'(?i)(claude|opus|sonnet|haiku|fable|modell)')
DATUM_PONTOS = re.compile(r'^\d{4}\.\d{2}\.\d{2}$')


def lap_javitas_hibak(fejlec, sorok, motivum_id_halmaz):
    """A `lap_javitasok.tsv` hibalistája (SEMA 2.49): a fejléc pontosan a séma; minden mező kitöltött; a `tipus` és a
    `gond` a zárt készletből („egyéb” nincs); létező motívum; `ÉÉÉÉ.HH.NN` dátum; a `jovahagyta` nem modellnév
    (a parancs nem hagyhat jóvá a felhasználó nevében); érvényes proveniencia."""
    if fejlec != LAP_JAVITASOK_FEJLEC:
        return ['fejléc eltérő: %r (várt: %r)' % (fejlec, LAP_JAVITASOK_FEJLEC)]
    hibak = []
    for i, r in enumerate(sorok, 1):
        jel = '%d. sor (%s, %s)' % (i, r.get('id', ''), r.get('hely', ''))
        ures = [k for k in LAP_JAVITASOK_FEJLEC if not (r.get(k) or '').strip()]
        if ures:
            hibak.append('%s: üres mező: %s' % (jel, ', '.join(ures)))
        if r['id'].strip() and r['id'].strip() not in motivum_id_halmaz:
            hibak.append('%s: ismeretlen motívum-id' % jel)
        if r['tipus'].strip() and r['tipus'].strip() not in LAP_JAVITAS_TIPUS:
            hibak.append('%s: tipus=%r nem a zárt készletből (%s)' % (jel, r['tipus'], ' | '.join(sorted(LAP_JAVITAS_TIPUS))))
        if r['gond'].strip() and r['gond'].strip() not in LAP_JAVITAS_GOND:
            hibak.append('%s: gond=%r nem a zárt készletből (%s; „egyéb” nincs)'
                         % (jel, r['gond'], ' | '.join(sorted(LAP_JAVITAS_GOND))))
        if r['datum'].strip() and not DATUM_PONTOS.match(r['datum'].strip()):
            hibak.append('%s: datum=%r nem ÉÉÉÉ.HH.NN' % (jel, r['datum']))
        if LAP_JAVITAS_MODELLNEV.search(r['jovahagyta']):
            hibak.append('%s: jovahagyta=%r modellnév — jóváhagyni csak ember tud' % (jel, r['jovahagyta']))
        if r['proveniencia'].strip() and not proveniencia_ervenyes(r['proveniencia']):
            hibak.append('%s: érvénytelen proveniencia: %r' % (jel, r['proveniencia']))
    return hibak


def szabaly30_lap_javitasok(adat_dir, motivum_id_halmaz):
    """F123.LAPJAVIT (DT-F123f, SEMA 2.49): a `/lap-javit` naplója (SÉRTÉS, gátol). Hiányzó tábla: RENDBEN
    (a tábla opcionális; sor nélkül a kolofon sem ír semmit)."""
    cim = '30. lap_javitasok.tsv (SEMA 2.49)'
    ut = os.path.join(adat_dir, 'lap_javitasok.tsv')
    if not os.path.exists(ut):
        return Sor(cim, 'RENDBEN', megjegyzes='nincs tábla')
    fejlec, sorok = G.tsv_beolvas(ut)
    hibak = lap_javitas_hibak(fejlec, sorok, motivum_id_halmaz)
    if hibak:
        return Sor(cim, 'SÉRTÉS', len(hibak), hibak)
    return Sor(cim, 'RENDBEN', len(sorok) or None)


# ---------------------------------------------------------------------------
# 32. F123.KIADVEG (DT-F123kvb, SEMA 2.46): olvasói kapu a kiadott lapokon
# ---------------------------------------------------------------------------

def kiadott_idk(adat_dir):
    """A kiadott motívumok: akiknek van soruk a `kiadasok.tsv`-ben (SEMA 2.46). Hiányzó tábla: üres halmaz."""
    ut = os.path.join(adat_dir, 'kiadasok.tsv')
    if not os.path.exists(ut):
        return set()
    _, sorok = G.tsv_beolvas(ut)
    return {(r.get('id') or '').strip() for r in sorok if (r.get('id') or '').strip()}


def szabaly32_olvasoi_kapu_kiadott(adat_dir, lex_dir=None):
    """SÉRTÉS, ha egy kiadott lapon (a motívumnak van sora a `kiadasok.tsv`-ben) az `olvasoi_kapu.py` BUKÁS-t ad,
    vagy a kiadott motívumnak nincs lapja. A ki nem adott lapok BUKÁS-a JELENTÉS (a #123 migrációja javítja). A
    FIGYELMEZTETÉS nem számít. Ok: a CI zöldje eddig nem mondott semmit az olvasói kapuról, a kiadott lap
    BUKÁS-sal is átment."""
    cim = '32. Olvasói kapu a kiadott lapokon (SEMA 2.46)'
    lex_dir = lex_dir or os.path.join(os.path.dirname(os.path.abspath(adat_dir)), 'lexikon')
    if not os.path.isdir(lex_dir):
        return Sor(cim, 'KÉZI', megjegyzes='nincs lexikon/ könyvtár')
    import olvasoi_kapu as OK
    kiadott = kiadott_idk(adat_dir)
    hibak, jelentes = [], []
    lapok = sorted(n[:-len('_TUDOMANYOS.md')] for n in os.listdir(lex_dir) if n.endswith('_TUDOMANYOS.md'))
    for mid in sorted(kiadott - set(lapok)):
        hibak.append('%s: kiadott (kiadasok.tsv), de nincs lexikon/%s_TUDOMANYOS.md' % (mid, mid))
    for mid in lapok:
        tal, _ = OK.lap_fajl_meres(os.path.join(lex_dir, mid + '_TUDOMANYOS.md'))
        kapunkent, buk, _ = OK.osszesit(tal)
        if not buk:
            continue
        reszlet = ', '.join('%s %d' % (k, v[OK.BUKAS]) for k, v in sorted(kapunkent.items()) if v[OK.BUKAS])
        if mid in kiadott:
            hibak.append('%s (kiadott): %d BUKÁS (%s)' % (mid, buk, reszlet))
        else:
            jelentes.append('%s (nincs kiadva): %d BUKÁS (%s)' % (mid, buk, reszlet))
    megj = 'kiadott lap: %d; részletek: python eszkozok/olvasoi_kapu.py <ID> --reszletes' % len(kiadott)
    return Sor(cim, _verdikt(hibak, jelentes), (len(hibak) or len(jelentes)) or None, hibak or jelentes,
               megjegyzes=megj)


# 33. szabaly (F123.TUD1B, 2026-11-04): az 1/b. blokk osszesito mondata verseket szamol, nem tablasort ("36 helyet
# vizsgaltunk meg" 326 vers helyett). Az osszesito (csoportos) jeloltsor versszama ezert adat: a `forras_kereses`
# „blokk-kizárás (…): N vers” resze (`szerep_kizart.csoport_versszam`), a prozabol nem olvassuk ki. A szabaly minden
# osszesito sorra megkoveteli a geppel olvashato versszamot, es az indoklas „Összesítő sor N versre” szamaval valo
# egyezest (a proza itt csak ellenorzott, nem forras).


def szabaly33_osszesito_versszam(adat_dir):
    """SÉRTÉS, ha a `jeloltek.tsv` egy összesítő sorának (`szerep_kizart.osszesito_sor_e`) nincs gépi versszáma a
    `forras_kereses`-ben, vagy az eltér az indoklásban kimondott számtól."""
    cim = '33. Az összesítő jelöltsor versszáma géppel olvasható (F123.TUD1B)'
    ut = os.path.join(adat_dir, 'jeloltek.tsv')
    if not os.path.exists(ut):
        return Sor(cim, 'KÉZI', megjegyzes='nincs adat/jeloltek.tsv')
    import szerep_kizart as SZKZ
    _, sorok = G.tsv_beolvas(ut)
    osszesito = [r for r in sorok if SZKZ.osszesito_sor_e(r)]
    peldak = ['%s / %s: %s' % h for h in SZKZ.versszam_hibak(sorok)]
    return Sor(cim, _verdikt(peldak, []), len(peldak) or None, peldak,
               megjegyzes=('javítás: a `forras_kereses`-be „blokk-kizárás (…): N vers”, a napló szerinti számmal'
                           if peldak else 'összesítő sor: %d' % len(osszesito)))


# 35. szabaly (F168, 2026-11-04): a modszertani kozlemenyek (kozlemeny/, F163) a lapra kotve. Minden lap Kolofonjaban
# ott all az MI-nyilatkozatra mutato hivatkozas es a „Hogyan idézd” bekezdes (a nyilt adatkeszletre mutato mondattal;
# a CITATION.cff a nyilt mag dokumentaciojaba tartozik, nem a lapra: F167.4), a kozos
# Jelmagyarazatban a recepcios keretre mutato hivatkozas; a hivatkozott fajl letezik; GitHub-URL a projektre nem all
# a lapon (a GitHub nem kanonikus forras). A szoveget a generator (lexikon_general.py, KOZLEMENY) adja, kezzel nem irjuk.
KOZLEMENY_KOLOFON = (('](../kozlemeny/MI_NYILATKOZAT.md)', 'MI-nyilatkozat hivatkozása'),
                     ('**Hogyan idézd.**', '„Hogyan idézd” bekezdés'),
                     # a közös eleje: „… is elérhetők: DOI …” (a DOI ismeretében) vagy „… is megjelennek; … DOI-ja az
                     # első Zenodo-közléskor kerül ide” (az új szerkezetű lapon, amíg nincs DOI; 2026-11-11)
                     ('A lap adatai (előfordulások, kizárt helyek) nyílt adatkészletként is',
                      'a nyílt adatkészletre mutató mondat'))
KOZLEMENY_JELMAGYARAZAT = (('](../kozlemeny/PARDES_RECEPCIOS_KERET.md)', 'recepciós keret hivatkozása'),)
PROJEKT_GITHUB_RX = re.compile(r'github\.com/basesoft777/', re.I)
KOZLEMENY_LINK_RX = re.compile(r'\]\((\.\./(?:kozlemeny/[^)\s]+|CITATION\.cff))\)')


def _lap_szakasz(lap, cim):
    """A `## <cim>` szakasz szövege a következő `## ` címig (vagy a lap végéig); nincs ilyen szakasz: ''."""
    m = re.search(r'^## %s[^\n]*\n' % re.escape(cim), lap, re.M)
    if not m:
        return ''
    k = re.search(r'^## ', lap[m.end():], re.M)
    return lap[m.end():m.end() + k.start()] if k else lap[m.end():]


def kozlemeny_hibak(lap, lex_dir):
    """Egy lap 35. szabály szerinti hibái (üzenetek listája)."""
    hibak = []
    kolofon, jelm = _lap_szakasz(lap, 'Kolofon'), _lap_szakasz(lap, 'Jelmagyarázat')
    for minta, nev in KOZLEMENY_KOLOFON:
        if minta not in kolofon:
            hibak.append('a Kolofonban nincs: %s' % nev)
    for minta, nev in KOZLEMENY_JELMAGYARAZAT:
        if minta not in jelm:
            hibak.append('a Jelmagyarázatban nincs: %s' % nev)
    for cel in sorted(set(KOZLEMENY_LINK_RX.findall(lap))):
        if not os.path.isfile(os.path.normpath(os.path.join(lex_dir, cel))):
            hibak.append('a hivatkozott fájl nem létezik: %s' % cel)
    m = PROJEKT_GITHUB_RX.search(lap)
    if m:
        hibak.append('GitHub-URL a lapon: %s' % lap[m.start():m.start() + 60].split()[0])
    return hibak


# 36. szabaly (F123.HAMART3, 2026-11-05): egy vers ugyanannal a motivumnal nem lehet egyszerre elofordulas es egy
# csoportos kizaras (osszesito jeloltsor) tagja. A tagok a jeloltsor `forras_kereses`-e altal megnevezett
# `naplok/F123_teljesseg_<ID>_blokkok.tsv` sorai (halo=, blokk= / osztaly=), mint a nyilt mag exportjaban.
CSOPORT_BLOKK_RX = re.compile(r'(?:halo=(\w+), )?\b(blokk|osztaly)=([^),\s]+)')


def csoport_elofordulas_utkozes(adat_dir, naplo_dir=None):
    """[(id, igehely, csoport)]: az elutasitott osszesito sor tagjai kozul azok, amelyek a motivum elofordulas-versei."""
    import szerep_kizart as SZKZ
    naplo_dir = naplo_dir or os.path.join(os.path.dirname(os.path.abspath(adat_dir)), 'naplok')
    _, elo = G.tsv_beolvas(os.path.join(adat_dir, 'elofordulasok.tsv'))
    e_vers = {}
    for r in elo:
        for v in SZKZ.versek(r.get('igehely')):
            e_vers.setdefault(r['id'], set()).add(v)
    _, jel = G.tsv_beolvas(os.path.join(adat_dir, 'jeloltek.tsv'))
    blokkok = {}
    ki = []
    for r in jel:
        if r.get('dontes') != 'elutasítva' or not SZKZ.csoport_versszam(r.get('forras_kereses')):
            continue
        m = CSOPORT_BLOKK_RX.search(r.get('forras_kereses') or '')
        if not m:
            continue
        mid = r['id']
        if mid not in blokkok:
            ut = os.path.join(naplo_dir, 'F123_teljesseg_%s_blokkok.tsv' % mid)
            blokkok[mid] = G.tsv_beolvas(ut)[1] if os.path.exists(ut) else []
        halo, oszlop, kulcs = m.groups()
        for b in blokkok[mid]:
            if b.get(oszlop) == kulcs and (not halo or b.get('halo', halo) == halo) and b.get('igehely') in e_vers.get(mid, set()):
                ki.append((mid, b['igehely'], '%s/%s' % (halo or '-', kulcs)))
    return ki


def szabaly36_csoport_elofordulas(adat_dir, naplo_dir=None):
    cim = '36. Egy vers nem előfordulás és csoportos kizárás egyszerre (F123.HAMART3)'
    if not os.path.exists(os.path.join(adat_dir, 'jeloltek.tsv')):
        return Sor(cim, 'KÉZI', megjegyzes='nincs adat/jeloltek.tsv')
    peldak = ['%s %s (csoport: %s)' % x for x in csoport_elofordulas_utkozes(adat_dir, naplo_dir)]
    return Sor(cim, _verdikt(peldak, []), len(peldak) or None, peldak,
               megjegyzes=('javítás: a vers kikerül a csoport taglistájából, a csoport versszáma csökken'
                           if peldak else None))


def beepitett_csoportos_okban(adat_dir):
    """[(id, igehely, ok)]: a beépített jelölt-sor indoklása a motívum saját csoportos kizárási okának mintájára illik
    (F123.HAMART3 javítókör, a független határ-ellenőrzés K1/K6 tanulsága). Csoportos ok: amelyet a motívum legalább
    egy összesítő (csoportos) elutasított sora visel; a minták az `elutasitasi_okok.tsv` sorai ezzel a címkével (a
    motívum saját és a `*` sorai), az `^összesítő sor` horgonyú minták nélkül (ezek beépített sorra nem illhetnek)."""
    import szerep_kizart as SZKZ
    jel = G.elofordulas_jeloltek(G.tsv_beolvas(os.path.join(adat_dir, 'jeloltek.tsv'))[1])   # F212 (C6)
    ok_ut = os.path.join(adat_dir, 'elutasitasi_okok.tsv')
    _, okok = G.tsv_beolvas(ok_ut) if os.path.exists(ok_ut) else ([], [])
    ki = []
    for mid in sorted({r['id'] for r in jel}):
        minta = SZKZ.okok(mid, ok_ut)
        csop = set()
        for r in jel:
            if r['id'] == mid and r.get('dontes') == 'elutasítva' and SZKZ.csoport_versszam(r.get('forras_kereses')):
                csop.add(SZKZ.olvasoi_ok(SZKZ.elutasitas_oka((r.get('indoklas') or '').partition(' | ')[0], minta)))
        if not csop:
            continue
        rx = [(re.compile(o['minta'], re.IGNORECASE), SZKZ.olvasoi_ok(o['cimke'])) for o in okok
              if o.get('id') in ('*', mid) and SZKZ.olvasoi_ok(o.get('cimke')) in csop
              and not (o.get('minta') or '').startswith('^összesítő')]
        for r in jel:
            if r['id'] != mid or r.get('dontes') != 'beépítve':
                continue
            for m, c in rx:
                if m.search(r.get('indoklas') or ''):
                    ki.append((mid, r['igehely'], c))
                    break
    return ki


def szabaly37_beepitett_csoportos_ok(adat_dir):
    cim = '37. Beépített sor nem esik a lap saját csoportos kizárási okába (F123.HAMART3)'
    if not os.path.exists(os.path.join(adat_dir, 'jeloltek.tsv')):
        return Sor(cim, 'KÉZI', megjegyzes='nincs adat/jeloltek.tsv')
    peldak = ['%s %s (csoportos ok: %s)' % x for x in beepitett_csoportos_okban(adat_dir)]
    return Sor(cim, _verdikt(peldak, []), len(peldak) or None, peldak,
               megjegyzes=('javítás: a sor elutasítva (a csoportos okkal), vagy az indoklás megnevezi, miben más'
                           if peldak else None))


# 38. szabály: strukturális vagy fogalmi hordozón a beépítés indoka nem lehet puszta szóegyezés
SZOEGYEZES_RX = re.compile(r'csak (?:e|ez a|a) szó (?:miatt|alapján)|puszta szóegyezés|ugyanaz(?:t|zal)? a (?:szó|szót|szóval'
                           r'|ige|igét|igével|főnév)|ugyanabból a \S*\s?szócsaládból|ugyanaz az ige', re.IGNORECASE)
# Az „idéz” nem szerkezeti jegy: az idézet önmagában szóegyezés (a független ellenőr, 2026-11-08; N-F123hc döntése után).
# Ismert korlát: a jegyek szóelőfordulások; a „lánc” vagy az „együtt” puszta említése is átenged. A mérő a szöveges
# hiányt fogja (szóegyezés szerkezeti szó nélkül), nem azt, hogy a megnevezett szerkezet valóban fennáll-e.
SZERKEZET_RX = re.compile(r'szerkezet|lánc|megfordít|visszautal|kollokáci|szókapcsolat|szópár|együtt|tükör|folytat',
                          re.IGNORECASE)
CSAK_SZO_RX = re.compile(r'csak (?:e|ez a|a) szó (?:miatt|alapján)|puszta szóegyezés')


def csak_szo_indoklas(adat_dir):
    """[(id, igehely)]: strukturális vagy fogalmi hordozójú motívum beépített, nem tematikus sora, amelynek indoklása
    csak a szó egyezésére hivatkozik (szóegyezés-fordulat, szerkezeti jegy megnevezése nélkül; vagy kifejezetten
    „csak e szó miatt”)."""
    _, mot = G.tsv_beolvas(os.path.join(adat_dir, 'motivumok.tsv'))
    tipus = {r['id']: (r.get('azonossag_tipusa') or '').strip() for r in mot}
    _, elo = G.tsv_beolvas(os.path.join(adat_dir, 'elofordulasok.tsv'))
    tematikus = {(r['id'], r['igehely']) for r in elo if (r.get('gerinc_elem') or '').startswith('tematikus')}
    _, jel = G.tsv_beolvas(os.path.join(adat_dir, 'jeloltek.tsv'))
    ki = []
    for r in G.elofordulas_jeloltek(jel):   # F212 (C6): a kapcsolat-jelölt indoklása a pár mérését mondja, nem a helyét
        if r.get('dontes') != 'beépítve' or tipus.get(r['id']) not in ('strukturális', 'fogalmi'):
            continue
        if (r['id'], r['igehely']) in tematikus:
            continue
        ind = r.get('indoklas') or ''
        if CSAK_SZO_RX.search(ind) or (SZOEGYEZES_RX.search(ind) and not SZERKEZET_RX.search(ind)):
            ki.append((r['id'], r['igehely']))
    return ki


def szabaly38_csak_szo(adat_dir):
    cim = '38. Strukturális vagy fogalmi motívumnál a beépítés nem „csak e szó miatt” (F123.HAMART3)'
    if not os.path.exists(os.path.join(adat_dir, 'jeloltek.tsv')):
        return Sor(cim, 'KÉZI', megjegyzes='nincs adat/jeloltek.tsv')
    peldak = ['%s %s' % x for x in csak_szo_indoklas(adat_dir)]
    return Sor(cim, _verdikt(peldak, []), len(peldak) or None, peldak,
               megjegyzes=('javítás: az indoklás megnevezi a szerkezeti jegyet (lánc, visszautalás, szókapcsolat), '
                           'vagy a sor elutasítva' if peldak else None))


# 39. szabály (F178.1, határ-frissesség): a határ-ellenőrzés modelles része a motívum beépített sorainak egy adott
# állapotára készül. A HAMART-001 határ-ellenőrzése 52 soron futott, a lezárás 60 soron, és 11 határhiba csúszott át.
# A mérés módja: a modelles rész gépi sorállapot-jele (`<!-- SORÁLLAPOT: n=<sorok> ujj=<sha256[:12]> -->`), amelyet a
# modelles rész írója a futás elején a `python eszkozok/ellenoriz.py --hatar-ujjlenyomat <ID>` kimenetéből másol be.
# Az ujjlenyomat a motívum `elofordulasok.tsv`-sorainak rendezett, sorvég-független SHA-256-ja: minden sor-változás
# (új, törölt vagy módosított sor) megváltoztatja, a sorrend és a CRLF nem. A git-időbélyeg helyett ez azért, mert a
# munkaágon, rebase és cherry-pick után a commit ideje nem a tartalom ideje, és a sorállapot a fájlból ellenőrizhető.
# Régi (jel nélküli) modelles résznél a bevezető „N beépített sor” száma a tartalék mérce (csak a darabszám).
SORALLAPOT_RX = re.compile(r'<!--\s*SORÁLLAPOT:\s*n=(\d+)\s+ujj=([0-9a-f]{12})\s*-->')
MODELLES_SORSZAM_RX = re.compile(r'(\d+)\s+beépített sor')


# F182 (F26 (c)): a határdöntés-jel (a modelles rész végén, mert az újrafuttatáskor csak az marad meg; a döntés commitja írja; a szabály: a 9-es sablon „hét szabály”
# 2. pontja). Az ujjlenyomata (`ujjd`) csak a határ tagságát méri: a sorok kulcsát (motívum-azonosító + igehely), nem a
# próza- és státuszmezőket (F0.30). A határdöntés a tagságról szól (melyik igehely tartozik a motívumhoz); egy
# szövegjavítás (szóhasználat, TAHOT-státusz, döntés-helyőrző → végleges DT-szám) nem határ-változás, új vagy kivett
# igehely az. A teljes sorszöveget a `SORÁLLAPOT`-jel (`ujj`) méri tovább: az a modelles rész olvasott állapota.
HATARDONTES_RX = re.compile(r'<!--\s*HATÁRDÖNTÉS:\s*n=(\d+)\s+ujjd=([0-9a-f]{12})\s*\\?\|\s*(.*?)\s*-->')


def hatar_ujjlenyomat(adat_dir, mid, tagsag=False):
    """(sorok száma, ujjlenyomat) a motívum `elofordulasok.tsv`-soraiból (rendezve, sorvég nélkül); `tagsag`: csak a
    sorok kulcsa (azonosító + igehely) számít, a határdöntés-jelhez (F0.30)."""
    with open(os.path.join(adat_dir, 'elofordulasok.tsv'), encoding='utf-8') as f:
        sorok = [s.rstrip('\r\n') for s in f]
    sajat = sorted(s for s in sorok if s.split('\t', 1)[0] == mid)
    if tagsag:
        sajat = sorted('\t'.join(s.split('\t')[:2]) for s in sajat)
    return len(sajat), hashlib.sha256('\n'.join(sajat).encode('utf-8')).hexdigest()[:12]


def hatar_frissesseg(adat_dir, mid, naplo_dir=None):
    """(állapot, szöveg): `friss` | `elavult` | `nincs_jel` | `nincs_naplo` | `nincs_modelles`."""
    naplo_dir = naplo_dir or os.path.join(os.path.dirname(os.path.abspath(adat_dir)), 'naplok')
    ut = os.path.join(naplo_dir, 'HATAR_%s.md' % mid)
    if not os.path.exists(ut):
        return 'nincs_naplo', 'nincs naplok/HATAR_%s.md' % mid
    with open(ut, encoding='utf-8') as f:
        t = f.read()
    m = re.search(r'<!-- MODELLES-KEZDET -->(.*?)<!-- MODELLES-V[EÉ]GE -->', t, re.S)
    modelles = (m.group(1) if m else '').strip()
    if not modelles or modelles.startswith('*(üres') or len(modelles) < 40:
        return 'nincs_modelles', 'a HATAR_%s.md modelles része üres' % mid
    n, ujj = hatar_ujjlenyomat(adat_dir, mid)
    jel = SORALLAPOT_RX.search(modelles)
    if jel and (int(jel.group(1)), jel.group(2)) == (n, ujj):
        return 'friss', 'a modelles rész a mai %d soron készült (ujj=%s)' % (n, ujj)
    hd = HATARDONTES_RX.search(t)
    if hd:
        nd, ujjd = hatar_ujjlenyomat(adat_dir, mid, tagsag=True)
        import dontes_allapot as DA
        allapot = DA.betolt(os.path.dirname(os.path.abspath(adat_dir)))
        dtk = [x.strip() for x in re.split(r'[,;]', hd.group(3)) if x.strip()]
        rossz = [x for x in dtk if x not in allapot or not allapot[x]['ervenyes']]
        if (int(hd.group(1)), hd.group(2)) == (nd, ujjd) and dtk and not rossz:
            return 'friss', ('a határ a modelles rész kérdéseinek döntésével lezárt (%s); a mai %d sor a döntés állapota '
                             '(ujjd=%s)' % (', '.join(dtk), nd, ujjd))
    if jel:
        return 'elavult', ('a modelles rész n=%s ujj=%s állapotra készült, a mai: n=%d ujj=%s'
                           % (jel.group(1), jel.group(2), n, ujj))
    regi = MODELLES_SORSZAM_RX.search(modelles)
    if regi and int(regi.group(1)) != n:
        return 'elavult', 'a modelles rész %s beépített sorra készült, a mai %d sor' % (regi.group(1), n)
    return 'nincs_jel', ('a modelles részben nincs SORÁLLAPOT-jel (a mai: n=%d ujj=%s); a frissesség nem '
                         'igazolható' % (n, ujj))


def szabaly39_hatar_frissesseg(adat_dir, naplo_dir=None):
    """JELENTÉS minden motívumra, amelynek határ-ellenőrzési modelles része elavult vagy nem igazolhatóan friss. A
    kiadás kapuja (HIBA) a Feed 5. kritériuma (`muhely_allapot.kriterium_5`): ott a nem friss modelles rész piros, a
    lap nem adható ki. A CI-ben jelentés, mert a már kiadott lap elavult határa a lap 2. kiadásának tétele (F178.3:
    a meglévő lap bukása a jelentésbe kerül, nem kivétel és nem kézi folt), és a javítás (a modelles rész
    újrafuttatása) a felhasználó jóváhagyásához kötött (C-h)."""
    cim = '39. Határ-frissesség: a modelles rész a mai beépített sorokon készült (F178.1)'
    if not os.path.exists(os.path.join(adat_dir, 'elofordulasok.tsv')):
        return Sor(cim, 'KÉZI', megjegyzes='nincs adat/elofordulasok.tsv')
    naplo_dir = naplo_dir or os.path.join(os.path.dirname(os.path.abspath(adat_dir)), 'naplok')
    kiadott = kiadott_idk(adat_dir)
    hibak, jelentes = [], []
    idk = sorted(n[len('HATAR_'):-len('.md')] for n in os.listdir(naplo_dir)
                 if n.startswith('HATAR_') and n.endswith('.md')) if os.path.isdir(naplo_dir) else []
    for mid in sorted(set(idk) | kiadott):
        allapot, szoveg = hatar_frissesseg(adat_dir, mid, naplo_dir)
        if allapot == 'friss':
            continue
        jelentes.append(
            '%s%s: %s' % (mid, ' (kiadott)' if mid in kiadott else '', szoveg))
    return Sor(cim, _verdikt(hibak, jelentes), (len(hibak) or len(jelentes)) or None, hibak or jelentes,
               megjegyzes=('javítás: a modelles rész újrafuttatása a mai adaton (MUNKAMENET C-h), a jel: '
                           'python eszkozok/ellenoriz.py --hatar-ujjlenyomat <ID>' if hibak or jelentes else None))


# 40. szabály (F178.3, a HAMART-001 mint arany; a felhasználó: „fontos hogy most már visszaesés ne legyen innen”):
# regressziós kapuk minden lapon — kerek 2.1/1/a + „Funkció:” sor (a 25. szabály mérője), olvasói kapu kivétel nélkül
# 0 BUKÁS (Károli-idézet, belső jel), a Döntési út számai összeadódnak, döntés nélküli vers 0, a Nave-blokk nem üres.
# Az új szerkezetű lapon SÉRTÉS; a régi szerkezetű lapon JELENTÉS (a lap 2. kiadásának tétele: F178.3, „nem kivétel
# és nem kézi folt”), mert a Döntési út és a kivétel nélküli mérés ott még nem áll.
# A Döntési út összege (DT-F241dmo 3., K5): az 1.3 pont táblája, a lapgen sablonjának sorneveivel (`d13.*.nev`); a régi
# „Összeadás:” mondat az új lapon nem áll.
DONTESI_UT_OSSZES = 'Megvizsgált versek összesen'
DONTESI_UT_TAGOK = ('Csoportosan kizárva', 'Egyenként elbírálva és elutasítva', 'A motívumhoz tartozik')
DONTESI_UT_NYITVA = 'Döntésre vár'
DONTESI_UT_SOR_RX = re.compile(r'(?m)^\| \*\*(.+?)\*\* \| \*\*([\d\u202f\u00a0 ]+)\*\* \|')


def _szam(s):
    return int(re.sub(r'\D', '', s) or 0)


def dontesi_ut_hibak(lap):
    """[hiba]: a Döntési út 1.3 táblájában a tagok összege a megvizsgált versek száma, és nincs döntésre váró vers."""
    m = re.search(r'(?ms)^### 1\.3\. .*?(?=^#{1,3} |\Z)', lap)
    sorok = DONTESI_UT_SOR_RX.findall(m.group(0)) if m else []
    if not sorok:
        return ['a Döntési út 1.3 táblája hiányzik']
    hibak, szamok = [], {}
    for nev, szam in sorok:
        if nev not in DONTESI_UT_TAGOK + (DONTESI_UT_OSSZES, DONTESI_UT_NYITVA):
            hibak.append('a Döntési út táblájában ismeretlen sor áll: %s' % nev)
        elif nev in szamok:
            hibak.append('a Döntési út táblájában kétszer áll: %s' % nev)
        szamok[nev] = _szam(szam)
    hianyzik = [n for n in (DONTESI_UT_OSSZES,) + DONTESI_UT_TAGOK if n not in szamok]
    if hianyzik:
        return hibak + ['a Döntési út táblájából hiányzik: %s' % ', '.join(hianyzik)]
    tagok = [szamok[n] for n in DONTESI_UT_TAGOK + (DONTESI_UT_NYITVA,) if n in szamok]
    if sum(tagok) != szamok[DONTESI_UT_OSSZES]:
        hibak.append('a Döntési út számai nem adódnak össze: %s ≠ %d' % (' + '.join(map(str, tagok)), szamok[DONTESI_UT_OSSZES]))
    if szamok.get(DONTESI_UT_NYITVA):
        hibak.append('döntés nélkül maradt vers: %d' % szamok[DONTESI_UT_NYITVA])
    return hibak


def lap_regresszio(mid, lap, mentes=None):
    """[hiba] egy lapra (a 40. szabály mércéje). `mentes`: a lap névelő-térképe (`olvasoi_kapu.lap_nevelo_mentes`)."""
    import olvasoi_kapu as OK
    import proza_1a as P1
    import lexikon_general as LG
    hibak = []
    uj = bool(LG.UJ_SZERKEZET_RX.search(lap))
    tal, _ = OK.lap_meres(lap, mentes=mentes)
    _, buk, _ = OK.osszesit(tal)
    if buk:
        hibak.append('olvasói kapu%s: %d BUKÁS' % (' (kivétel nélkül)' if uj else '', buk))
    d = P1.osszesit(P1.meres(lap))
    if not d['igehely']:
        hibak.append('az igehelyek prózája nem található')
    elif d['arany'] < d['igehely']:
        hibak.append('az igehelyek prózája: %d hely nem kerek vagy „Funkció:” nélküli' % (d['igehely'] - d['arany']))
    if uj:
        hibak += dontesi_ut_hibak(lap)
    else:
        hibak.append('nincs Döntési út (régi szerkezet)')
    nave = re.search(r'(?ms)^#### (?:4\.[GHK]?)?\d+\. Tematikus index.*?(?=^#### |^### |^## )', lap)
    if not nave or not re.search(r'(?m)^(?:- \*\*|\| (?!---|Téma))', nave.group(0)):
        hibak.append('a Nave-blokk (tematikus index) üres')
    return uj, hibak


def szabaly40_hamart_regresszio(adat_dir, lex_dir=None):
    cim = '40. A HAMART-001 regressziós kapui minden lapon (F178.3)'
    lex_dir = lex_dir or os.path.join(os.path.dirname(os.path.abspath(adat_dir)), 'lexikon')
    if not os.path.isdir(lex_dir):
        return Sor(cim, 'KÉZI', megjegyzes='nincs lexikon/ könyvtár')
    sertes, jelentes = [], []
    for nev in sorted(n for n in os.listdir(lex_dir) if n.endswith('_TUDOMANYOS.md')):
        mid = nev[:-len('_TUDOMANYOS.md')]
        import olvasoi_kapu as OK
        ut = os.path.join(lex_dir, nev)
        with open(ut, encoding='utf-8') as f:
            uj, hibak = lap_regresszio(mid, f.read().replace('\r\n', '\n'), OK.lap_nevelo_mentes(ut))
        if hibak:
            (sertes if uj else jelentes).append('%s%s: %s' % (mid, '' if uj else ' (2. kiadás)', '; '.join(hibak)))
    return Sor(cim, _verdikt(sertes, jelentes), (len(sertes) or len(jelentes)) or None, sertes or jelentes,
               megjegyzes='javítás: a forrás vagy a generátor, utána újragenerálás; kézi folt nincs')


# 42. szabály (F182, F31 (b)): a lapon szereplő Strong érvényes fordítása (a `forditasok.tsv` nem `elavult` sora: a Thayer
# szakaszsora `sz<n>`, a TBESG-glossza; a BDB-szakasz magyar szövege a 2.32-ből) a lapon is áll. A mérés: a fordítás első négy
# egymást követő magyar szava (számjegy, héber és görög írás nélkül) a lap normalizált szövegében. Az új szerkezetű lapon
# SÉRTÉS, a régin JELENTÉS (a lap a saját teljes folyamatában kapja meg).
_FORD_SZO = re.compile(r'[A-Za-zÁÉÍÓÖŐÚÜŰáéíóöőúüű]{2,}')


def _ford_norm(t):
    """A sz\u00f6veg csak bet\u0171s szavai kisbet\u0171vel, egy sz\u00f3k\u00f6zzel (a c\u00edmk\u00e9k, \u00edr\u00e1sjelek, sz\u00e1mok, h\u00e9ber \u00e9s g\u00f6r\u00f6g \u00edr\u00e1s n\u00e9lk\u00fcl)."""
    t = re.sub(r'<[^>]+>', ' ', t or '')
    return ' '.join(w.lower() for w in _FORD_SZO.findall(t))


def _ford_proba(t):
    """A szöveg elejének legfeljebb három betűs szava, a tagolási jel után, az első tagmondat-határig („:”, „;”) vagy az első
    nem betűs szóig (szám, héber, görög): ennyit a lap a csukott vázlatsorban is mutat. None, ha nincs."""
    futam = []
    for w in re.split(r'\s+', (t or '').strip()):
        if not futam and re.fullmatch(r'\(?(?:\d+|[a-zA-Z]|[IVX]+)[.)]?', w):
            continue                                    # a tagolási jel („1”, „a.”, „II.”)
        szavak = _FORD_SZO.findall(w)
        if not szavak or re.search(r'[\d\u0590-\u05ff\u0370-\u03ff\u1f00-\u1fff]', w):
            break
        futam.extend(x.lower() for x in szavak)
        if len(futam) >= 3 or w.endswith((':', ';')):
            break
    return ' '.join(futam[:3]) or None


def _thayer_cimke_a_lapon(adat_dir, strong, forditas, norm):
    """F194: a fordítás elején álló szakaszszám („1.”) Thayer-címkéje (`szotar_szakasz_cimke.tsv`, szakasz `-/1/-`) a
    lapon áll-e."""
    m = re.match(r'\s*(\d+)\.', forditas or '')
    ut = os.path.join(adat_dir, 'szotar_szakasz_cimke.tsv')
    if not m or not os.path.exists(ut):
        return False
    _, cimkek = G.tsv_beolvas(ut)
    for c in cimkek:
        if c.get('szotar') == 'Thayer' and c.get('strong') == strong and c.get('szakasz') == '-/%s/-' % m.group(1):
            cimke = _ford_norm(c.get('cimke_hu') or '').strip()
            return bool(cimke) and (' %s ' % cimke) in norm
    return False


def lap_forditas_hianyok(adat_dir, mid, lap):
    """[(strong, forrás, egység)] — a motívum Strongjainak érvényes fordítása, amely a lapon nem áll."""
    _, elo = G.tsv_beolvas(os.path.join(adat_dir, 'elofordulasok.tsv'))
    strongok = sorted({t for r in elo if r.get('id') == mid for t in (r.get('strong') or '').split('+') if t})
    if not strongok:
        return []
    norm = ' %s ' % _ford_norm(lap)
    ki = []
    _, ford = G.tsv_beolvas(os.path.join(adat_dir, 'forditasok.tsv'))
    halmaz = set(strongok) | {'G%d' % int(x[1:]) for x in strongok if x[:1] == 'G' and x[1:].isdigit()}
    for r in ford:
        st = r.get('strong') or ''
        if st not in halmaz or r.get('allapot') == 'elavult' or not (r.get('forditas_hu') or '').strip():
            continue
        sz = r.get('szotar')
        if sz == 'Thayer' and re.fullmatch(r'sz\d+', r.get('jelentes_szam') or '') and r.get('mezo') == 'forditas_hu':
            egyseg = r['jelentes_szam']
        elif sz == 'TBESG' and r.get('mezo') == 'glosszak_hu':
            egyseg = 'glossza'
        else:
            continue
        p = _ford_proba(r['forditas_hu'])
        if p and (' %s ' % p) not in norm:
            # F194: a Thayer-szakasz csukott vázlatsorában a jóváhagyott magyar címke áll (szotar_szakasz_cimke.tsv,
            # pl. G1941 1. szakasz: „elnevezni”, DT379); ha az a lapon van, a szakasz fordítása képviselve van
            if sz == 'Thayer' and _thayer_cimke_a_lapon(adat_dir, st, r['forditas_hu'], norm):
                continue
            ki.append((st, sz, egyseg))
    hu_ut = os.path.join(adat_dir, 'bdb_szakasz_hu.tsv')
    if os.path.exists(hu_ut):
        _, bdb = G.tsv_beolvas(hu_ut)
        for r in bdb:
            if (r.get('strong') in halmaz and (r.get('szoveg_hu') or '').strip() and r.get('kategoria') != 'elakad'
                    and r.get('utvonal') != 'cim'):
                p = _ford_proba(r['szoveg_hu'])
                if p and (' %s ' % p) not in norm:
                    ki.append((r['strong'], 'BDB', 'sorszám %s' % r['sorszam']))
    return ki


def szabaly42_forditas_a_lapon(adat_dir, lex_dir=None):
    cim = '42. A lapon szereplő Strong érvényes fordítása a lapon is áll (F182, F31)'
    lex_dir = lex_dir or os.path.join(os.path.dirname(os.path.abspath(adat_dir)), 'lexikon')
    if not os.path.isdir(lex_dir):
        return Sor(cim, 'KÉZI', megjegyzes='nincs lexikon/ könyvtár')
    import lexikon_general as LG
    sertes, jelentes = [], []
    for nev in sorted(n for n in os.listdir(lex_dir) if n.endswith('_TUDOMANYOS.md')):
        mid = nev[:-len('_TUDOMANYOS.md')]
        with open(os.path.join(lex_dir, nev), encoding='utf-8') as f:
            lap = f.read()
        hiany = lap_forditas_hianyok(adat_dir, mid, lap)
        if hiany:
            uj = bool(LG.UJ_SZERKEZET_RX.search(lap))
            sor = '%s%s: %d érvényes fordítás nem áll a lapon (pl. %s)' % (
                mid, '' if uj else ' (2. kiadás)', len(hiany), ', '.join('%s %s %s' % h for h in hiany[:4]))
            (sertes if uj else jelentes).append(sor)
    return Sor(cim, _verdikt(sertes, jelentes), (len(sertes) or len(jelentes)) or None, sertes or jelentes,
               megjegyzes='javítás: a bekötés a generátorban, utána újragenerálás')


# 43. szabály (F182, F32 (b)): a szótári szöveg (a lap 4. szakasza) hivatkozása — a könyv és a fejezet öröklésével, a
# megjelenítő Károli-számozása után — a Károliban nem létező versre mutat. JELENTÉS (a szótár saját hibája vagy eltérő
# számozása, amelyet a megjelenítő nem ismer; a forrás nem változik).
def szotari_hivatkozas_hibak(lap, karoli_versek):
    import lexikon_general as LG
    # F182 (A24): a 4.13–4.14 Károli-listája nem szótári szöveg (a hamis párhuzam igehelyei a Károliból jönnek)
    # a Károli-lista eleje cím szerint (F241-KI16-SZ1: a régi „4.13.”, a „4.10.” és az új „4.K2.” számozáson is)
    m = re.search(r'(?ms)^## 4\. Szótári háttér.*?(?=^#### 4\.[GHK]?\d+\. Károli-megfelelők|^## 5\.)', lap)
    if not m:
        return []
    t = re.sub(r'<!--.*?-->', '', m.group(0), flags=re.S)
    t = re.sub(r'\s\(héber számozás: [^)]*\)', '', t)
    ki = []
    for _m, konyv, fej, vers in LG.szotari_hivatkozasok(t):
        ig = '%s %s:%s' % (konyv, fej, vers)
        if konyv in karoli_versek['konyvek'] and ig not in karoli_versek['versek']:
            ki.append(ig)
    return ki


def szabaly43_szotari_hivatkozas(adat_dir, lex_dir=None):
    cim = '43. A szótári szöveg hivatkozása létező Károli-versre mutat (F182, F32)'
    gyoker = os.path.dirname(os.path.abspath(adat_dir))
    lex_dir = lex_dir or os.path.join(gyoker, 'lexikon')
    kar = os.path.join(gyoker, 'konkordancia', 'Karoli_1908.tsv')
    if not os.path.isdir(lex_dir) or not os.path.exists(kar):
        return Sor(cim, 'KÉZI', megjegyzes='nincs lexikon/ vagy Karoli_1908.tsv')
    import lexikon_general as LG
    versek = set()
    with open(kar, encoding='utf-8') as f:
        for sor in f:
            c = sor.split('\t', 1)[0]
            if re.match(r'^\S+ \d+:\d+$', c):
                versek.add(c)
    kv = {'versek': versek, 'konyvek': {v.rsplit(' ', 1)[0] for v in versek}}
    jelentes = []
    for nev in sorted(n for n in os.listdir(lex_dir) if n.endswith('_TUDOMANYOS.md')):
        with open(os.path.join(lex_dir, nev), encoding='utf-8') as f:
            lap = f.read()
        if not LG.UJ_SZERKEZET_RX.search(lap):
            continue
        hibak = szotari_hivatkozas_hibak(lap, kv)
        if hibak:
            jelentes.append('%s: %d hivatkozás nem létező Károli-versre (pl. %s)' % (
                nev[:-len('_TUDOMANYOS.md')], len(hibak), ', '.join(hibak[:6])))
    return Sor(cim, _verdikt([], jelentes), len(jelentes) or None, jelentes,
               megjegyzes='a szótár hivatkozása; a megjelenítő Károli-számozása: lexikon_general.karoli_szamozas')


# 44–46. szabály (F240 LXXBDB): a görög LXX-megfelelők címkéi. A mérés közös: eszkozok/lxx_strong_javitas.py (`meres`).
# A nyers Macula `gorog_strong` és az `adat/kulso/lxx_bridge.tsv` csak a segéden át olvasható; az alábbi fájlok régi mérő-
# vagy importeszközök, olvasói tartalmat nem állítanak elő (F240 L1, indokkal).
LXX_NYERS_KIVETEL = {
    'eszkozok/f17/macula_futtat.py': 'a Macula import maga (a nyers oszlop írója)',
    'eszkozok/f17/macula_import.py': 'a Macula import segédje',
    'eszkozok/f08/f08_bemenet.py': 'F08 mérőeszköz (naplók), olvasói tartalmat nem ír',
    'eszkozok/f08/f08_dontesek.py': 'F08 mérőeszköz (naplók), olvasói tartalmat nem ír',
    'eszkozok/macula_chi_xi_felmeres.py': 'F115 felmérés (napló)',
    'eszkozok/lxx_bridge_egyezes.py': 'F43 felmérés (naplok/LXX_BRIDGE_egyezes.tsv), a döntéstáblát nem írja',
    'eszkozok/olvaso_pilot/db_meres.py': 'a #60 pilot mérése',
    'eszkozok/olvaso_pilot/felmeres.py': 'a #60 pilot felmérése',
    'eszkozok/olvaso_pilot/meres.py': 'a #60 pilot mérése',
    'eszkozok/grammatikai_strongok_general.py': 'csak megjegyzésben nevezi meg',
    'eszkozok/lexikon_general.py': 'csak forrásnévként (Kolofon), a gorog_strong itt az lxx_dontesek oszlopa',
    'eszkozok/ellenoriz.py': 'ez a kapu',
}
# N-F240a (DT-F240a): az LXX_OS homográf-hibáinak plafonja (lemma–Strong pár, token); csak csökkenhet, az N-F240a PR-ja nullázza.
LXX_OS_HOMOGRAF_PLAFON = (35, 3370)


def _lxx_meres(adat_dir):
    gyoker = os.path.dirname(os.path.abspath(adat_dir))
    if not os.path.exists(os.path.join(gyoker, 'konkordancia', 'Strong_szotar.tsv')):
        return None
    import lxx_strong_javitas as LXJ
    return LXJ.meres(gyoker)


def lxx_nyers_olvasok(gyoker):
    """A nyers Macula `gorog_strong`-ot vagy az `lxx_bridge.tsv`-t olvasó eszközök a segéden és a kivételeken kívül."""
    ki = []
    for ut in sorted(glob.glob(os.path.join(gyoker, 'eszkozok', '**', '*.py'), recursive=True)):
        rel = os.path.relpath(ut, gyoker).replace(os.sep, '/')
        nev = os.path.basename(rel)
        if rel in LXX_NYERS_KIVETEL or nev == 'lxx_strong_javitas.py' or nev.startswith('teszt_') or nev.startswith('test_') \
                or '/tesztek/' in rel:
            continue
        with open(ut, encoding='utf-8', errors='replace') as f:
            t = f.read()
        if 'import lxx_strong_javitas' in t and ('.javit(' in t or '.bridge_sorok(' in t):
            continue          # a segéden át olvas (sqlite_epit, bdb_adatblokk, olvaso_pilot/adat.py)
        # a nyers híd útvonal-literálként (önálló sztring, nem proveniencia-szöveg része), vagy a Macula görög Strong-oszlopa
        # névvel vagy oszlopindexszel (a független ellenőr esete: `sorok('adat/kulso/lxx_bridge.tsv')`, `r[14]`)
        hid = re.search(r"""['"](?:[^'"\s]*/)?lxx_bridge\.tsv['"]""", t)
        macula = 'Macula_heber' in t and ('gorog_strong' in t or re.search(r'\br\[14\]', t))
        if hid or macula:
            ki.append(rel)
    return ki


def szabaly44_lxx_macula_strong(adat_dir):
    cim = '44. A Macula LXX-párok görög Strongja: minden eltérés ítélve, a nyers forrás csak a segéden át (F240 L1)'
    m = _lxx_meres(adat_dir)
    if m is None:
        return Sor(cim, 'KÉZI', megjegyzes='nincs konkordancia/')
    sertes = []
    for s, t, lem, n, _o, pel in m['jeloltek']:
        it = m['iteletek'].get((s, t, lem), ('', ''))[0]
        if not it:
            sertes.append('ítélet nélküli eltérés: %s → LXX_OS %s (%s), %d token, pl. „%s” — naplok/LXXBDB_lxx_jeloltek.tsv' % (s, t or '–', lem, n, pel))
        elif it == 'macula_hiba':
            sertes.append('javítatlan Macula-hiba: %s → %s (%s), %d token — adat/lxx_strong_javitas.tsv' % (s, t or '–', lem, n))
    for (s, a), n in sorted(m['marado'].items()):
        sertes.append('javítatlan token: %s „%s” (%d) — a Strong a javítótáblában hibásként áll; új javítósor vagy MARADO_HELYES' % (s, a, n))
    for rel in lxx_nyers_olvasok(os.path.dirname(os.path.abspath(adat_dir))):
        sertes.append('%s: a nyers Macula gorog_strong / lxx_bridge.tsv közvetlen olvasása (helyette eszkozok/lxx_strong_javitas.py)' % rel)
    return Sor(cim, _verdikt(sertes, []), len(sertes) or None, sertes,
               megjegyzes='%d jelölt pár; javítósor: %d' % (len(m['jeloltek']), len(m['jt'])))


def szabaly45_lxx_nyelvtani(adat_dir):
    cim = '45. Nyelvtani szó nem LXX-megfelelő: az alakszám a nyelvtani listán (F240 L2)'
    m = _lxx_meres(adat_dir)
    if m is None:
        return Sor(cim, 'KÉZI', megjegyzes='nincs konkordancia/')
    nyt = {r['strong'] for r in G.tsv_beolvas(os.path.join(adat_dir, 'grammatikai_strongok.tsv'))[1]}
    ossz, nyt_db = collections.Counter(), collections.Counter()
    for (s, t, _lem), n in m['illesztes'].items():
        ossz[s] += n
        if t in nyt:
            nyt_db[s] += n
    kivetel = {s for (s, _t, _l), (it, _o) in m['iteletek'].items() if it in ('lxx_os_hiba', 'illesztesi_zaj')}
    sertes = []
    for s, n in sorted(nyt_db.items()):
        if s in nyt or s in kivetel or ossz[s] < 3 or n < 0.9 * ossz[s]:
            continue
        sertes.append('%s: %d/%d tokenje nyelvtani lista-elemmel esik egybe, de nincs a listán (grammatikai_strongok_general.py GOROG_ALAK)' % (s, n, ossz[s]))
    return Sor(cim, _verdikt(sertes, []), len(sertes) or None, sertes)


def szabaly46_lxx_os_homograf(adat_dir):
    cim = '46. Az LXX_OS homográf- és tulajdonnév-címkéi a plafon alatt; a Macula kisbetűs szava nem tulajdonnév (F240 L6; az LXX_OS homográf-tétele)'
    m = _lxx_meres(adat_dir)
    if m is None:
        return Sor(cim, 'KÉZI', megjegyzes='nincs konkordancia/')
    par, tok = len(m['homograf']), sum(m['homograf'].values())
    sertes, jelentes = [], []
    if par > LXX_OS_HOMOGRAF_PLAFON[0] or tok > LXX_OS_HOMOGRAF_PLAFON[1]:
        sertes.append('LXX_OS homográf: %d pár / %d token a %d / %d plafon fölött' % ((par, tok) + LXX_OS_HOMOGRAF_PLAFON))
    elif (par, tok) != LXX_OS_HOMOGRAF_PLAFON:
        jelentes.append('LXX_OS homográf: %d pár / %d token — a plafon (%d / %d) csökkenthető' % ((par, tok) + LXX_OS_HOMOGRAF_PLAFON))
    sz = m['sz']
    db = collections.Counter()
    for (s, t, lem), n in m['illesztes'].items():
        szt = (sz.get(s, '') or '').split(',')[0].strip()
        if szt[:1].isupper() and lem[:1].islower() and s != t:
            it = m['iteletek'].get((s, t, lem), ('', ''))[0]
            if it not in ('lxx_os_hiba', 'illesztesi_zaj', 'konvencio'):
                db[(s, szt, lem)] += n
    for (s, szt, lem), n in sorted(db.items()):
        sertes.append('Macula: a kisbetűs „%s” a %s %s tulajdonnévi Strongot viseli (%d token)' % (lem, s, szt, n))
    return Sor(cim, _verdikt(sertes, jelentes), len(sertes) or None, sertes + jelentes,
               megjegyzes='LXX_OS: %d pár / %d token (plafon %d / %d; az LXX_OS homográf-tétele)' % ((par, tok) + LXX_OS_HOMOGRAF_PLAFON))


# 47. szabály (F240 L3): a BDB-szövegben a hivatkozás előtt nem áll kettőzött könyvszó („angels Psalm Psa 97:7”,
# „angyalok Zsolt Zsolt 97:7”); kivétel a személynév és a tartalmi szó (bdb_konyvketto_javit.MARAD, Ezsdrás).
def kettozes_maradek(gyoker):
    """(angol hibák, magyar hibák): a még kettőzött helyek a gondozott BDB-szövegben és a BDB-fordításokban."""
    import bdb_konyvketto_javit as KK
    en, hu, marad = [], [], collections.defaultdict(set)
    for strong, n, t in KK.gondozott_sorok(gyoker):
        for _poz, regi, _uj, konyv, cv, d, _ok in KK.en_jeloltek(strong, t, n):
            if d == 'javit':
                en.append('%s sz%s: „%s”' % (strong, n, regi))
            else:
                marad[strong].add((KK.HU[konyv], cv))
    hu_konyv = sorted(set(KK.HU.values()), key=len, reverse=True)
    rx = re.compile(r'(?<![\w])(\S+) (%s) (\d+:\d+)' % '|'.join(map(re.escape, hu_konyv)))
    fej, sorok = G.tsv_beolvas(os.path.join(gyoker, 'adat', 'forditasok.tsv'))
    for r in sorok:
        if r.get('szotar') != 'BDB':
            continue
        for m in rx.finditer(r.get('forditas_hu') or ''):
            w, a, cv = m.groups()
            if (w == a or (a == 'Zsolt' and w in ('Zsoltár', 'Zsoltárok'))) and (a, cv) not in marad.get(r['strong'], set()):
                hu.append('%s %s: „%s”' % (r['strong'], r['jelentes_szam'], m.group(0)))
    return en, hu


def szabaly47_bdb_konyvketto(adat_dir):
    cim = '47. Nincs kettőzött könyvszó a BDB-hivatkozás előtt, angolul és magyarul (F240 L3)'
    gyoker = os.path.dirname(os.path.abspath(adat_dir))
    if not os.path.exists(os.path.join(adat_dir, 'bdb_szakaszok.tsv')):
        return Sor(cim, 'KÉZI', megjegyzes='nincs bdb_szakaszok.tsv')
    en, hu = kettozes_maradek(gyoker)
    sertes = ['angol (gondozott): %s' % x for x in en] + ['fordítás: %s' % x for x in hu]
    return Sor(cim, _verdikt(sertes, []), len(sertes) or None, sertes,
               megjegyzes='javítás: a gondozott adat/bdb_szakaszok.tsv (közös beolvasztó); napló: naplok/LXXBDB_konyvketto_csere.tsv')


# 48. szabály (F240 L5): a BDB vers → jelentés táblában a beragadt kurzor nyoma — legalább 5 egymást követő, nem illesztett
# (`ketes:jp_illesztes`) sor ugyanazon a számozott jelentésponton — a plafon alatt (csak csökkenhet). A javítás előtt 45 futam
# / 1 188 sor (pl. a tehóm „-/5”, H8415), utána 2 futam / 10 sor (H2320 -/2/b, H6677 -/-/l: hosszú felsorolás, a szomszédos
# sorok ugyanott biztosan illesztve; naplok/LXXBDB_meres.md).
# F240.L7 (javítókör): a fejezet:vers-fallback után 0 futam (előtte 2 / 10).
VJ_BERAGADT_PLAFON = (0, 0)
# A választott táblapozíció a várttól messze (> 600 karakter) esik: `ketes:jp_tavol` (a javítókör óta; a hamisan „biztos” illesztés
# jele). A brief L5.3(b)-je („a sor nem kaphat utána kezdődő szakaszt”) ezt a generátoron belül méri: a táblapozíció és az angol
# pozíció eltérését. Plafon: csak csökkenhet.
# F240.L7: 19 → 20 — a H4161 javított hivatkozása (Num 33:2, korábban hamisan „biztos” a 2Krón 33:2-n) a táblában messze
# esik a várttól, ezért őszintén kétes; ez javulás, nem visszaesés (naplok/LXXBDB_meres.md L7).
VJ_TAVOL_PLAFON = 20


def vj_beragadt_futamok(adat_dir, min_hossz=5):
    """[(Strong, útvonal, hossz)] a beragadt kurzor futamai a számozott jelentéspontokon."""
    ki, elozo, n = [], None, 0
    fej, sorok = G.tsv_beolvas(os.path.join(adat_dir, 'bdb_vers_jelentes.tsv'))
    for r in sorok + [None]:
        k = None
        if r is not None and (r.get('bizonyossag') or '').startswith('ketes:jp_illesztes') and r.get('utvonal') not in ('fej', 'tagolatlan'):
            k = (r['strong'], r['utvonal'])
        if k is not None and k == elozo:
            n += 1
            continue
        if elozo is not None and n >= min_hossz:
            ki.append((elozo[0], elozo[1], n))
        elozo, n = k, (1 if k else 0)
    return ki


def szabaly48_vj_beragadt(adat_dir):
    cim = '48. A BDB vers → jelentés táblában nincs beragadt kurzor (F240 L5, a tehóm „örvény · 5” esete)'
    if not os.path.exists(os.path.join(adat_dir, 'bdb_vers_jelentes.tsv')):
        return Sor(cim, 'KÉZI', megjegyzes='nincs bdb_vers_jelentes.tsv')
    f = vj_beragadt_futamok(adat_dir)
    db, sor = len(f), sum(x[2] for x in f)
    peldak = ['%s %s: %d egymást követő nem illesztett sor' % x for x in f]
    _fej, vjs = G.tsv_beolvas(os.path.join(adat_dir, 'bdb_vers_jelentes.tsv'))
    tavol = [r for r in vjs if (r.get('bizonyossag') or '').startswith('ketes:jp_tavol')]
    if len(tavol) > VJ_TAVOL_PLAFON:
        return Sor(cim, 'SÉRTÉS', len(tavol), ['%s %s: %s' % (r['strong'], r['karoli_vers'], r['utvonal']) for r in tavol],
                   megjegyzes='%d messze illesztett sor a %d plafon fölött' % (len(tavol), VJ_TAVOL_PLAFON))
    if db > VJ_BERAGADT_PLAFON[0] or sor > VJ_BERAGADT_PLAFON[1]:
        return Sor(cim, 'SÉRTÉS', db, peldak, megjegyzes='%d futam / %d sor a %d / %d plafon fölött' % ((db, sor) + VJ_BERAGADT_PLAFON))
    return Sor(cim, 'JELENTÉS' if (db, sor) != VJ_BERAGADT_PLAFON else 'RENDBEN', None, [] if (db, sor) == VJ_BERAGADT_PLAFON else peldak,
               megjegyzes='%d futam / %d sor (plafon %d / %d); messze illesztett sor: %d (plafon %d)' % (
                   (db, sor) + VJ_BERAGADT_PLAFON + (len(tavol), VJ_TAVOL_PLAFON)))


# 49. szabály (F240.L7): a BDB-szövegben a „könyvszó + MÁS könyv hivatkozása” minta („Joel 1Sam 4:13”) a teljes táblán
# vagy javítva van, vagy a kivétellistán áll indokkal (név, közszó, nem eldönthető; bdb_konyvfeloldas_javit.KIVETEL). D11–D13.
def szabaly49_bdb_konyvfeloldas(adat_dir):
    cim = '49. A BDB-hivatkozás előtt nem áll más könyv szava, angolul és magyarul (F240.L7)'
    gyoker = os.path.dirname(os.path.abspath(adat_dir))
    if not os.path.exists(os.path.join(adat_dir, 'bdb_szakaszok.tsv')):
        return Sor(cim, 'KÉZI', megjegyzes='nincs bdb_szakaszok.tsv')
    import bdb_konyvfeloldas_javit as KF
    en, hu = KF.maradek(gyoker)
    sertes = ['angol (gondozott): %s %s „%s”' % x for x in en] + ['fordítás: %s %s „%s”' % x for x in hu]
    return Sor(cim, _verdikt(sertes, []), len(sertes) or None, sertes,
               megjegyzes='javítás: a gondozott adat/bdb_szakaszok.tsv (közös beolvasztó); kivétel: bdb_konyvfeloldas_javit.KIVETEL')


# 50. szabály (F240.L8): a DictBDB.json-ból kiesett arab/etióp/szír szó helyén a BDB-szövegben jelölő („[…]”) áll, és a
# nyelvnév után nem marad árva írásjel („Arabic , , ;”), angolul és magyarul (naplok/F240_dontesek.md L8-D1).
def szabaly50_bdb_rokon_kieses(adat_dir):
    cim = '50. A BDB kiesett rokon nyelvi szavának helye jelölt, árva írásjel nincs, angolul és magyarul (F240.L8)'
    gyoker = os.path.dirname(os.path.abspath(adat_dir))
    if not os.path.exists(os.path.join(adat_dir, 'bdb_szakaszok.tsv')):
        return Sor(cim, 'KÉZI', megjegyzes='nincs bdb_szakaszok.tsv')
    import bdb_rokon_kieses as RK
    en, hu = RK.maradek(gyoker)
    sertes = ['angol (gondozott): %s %s „%s”' % x for x in en] + ['fordítás: %s %s „%s”' % x for x in hu]
    return Sor(cim, _verdikt(sertes, []), len(sertes) or None, sertes,
               megjegyzes='javítás: a gondozott adat/bdb_szakaszok.tsv (közös beolvasztó); napló: naplok/LXXBDB_rokon_kieses_csere.tsv')


# 51. szabály (DT1028, F241r; a 28. szabály mintájára): az új lapgenerátor besorolója (`lapgen.bemenet.vizsgalt`)
# minden elutasított és nyitott előfordulás-jelöltet besorol, és a forráscsoportja a régi besorolóéval
# (`szerep_kizart.jeloles_oka`) egyezik — a régi generátor archiválásáig a kettő egy szabályt követ (az integrátor,
# 2026-12-03). Az ismert eltérés pontos (id, igehely) lista: ha eleme már nem bukik, a lista elavult (SÉRTÉS).
# DT1028 (5): a TEREMT-002 `scan H8414` sorai proveniencia (`scope=`) nélkül álltak; az F241-D20 csapat-ág
# (f1c671c69) a tényleges lekerdez.py-futás proveniencia-sorát pótolta, a 16 sor már nem bukik, ezért kikerült a listából.
# DT-F241rc: a KIRALY-001 két `nevesített tanító` sora: az új besorolóban a tanítói ág nincs (a nevesített tanítói
# rész 2026-11-08 óta nincs a lapon, DT643), a régi `jeloles_oka` ága a régi generátor archiválásáig marad.
BESOROLAS_ISMERT_ELTERES = frozenset([('KIRALY-001', '1Móz 14:22'), ('KIRALY-001', '1Móz 14:23')])
BESOROLAS_ELTERES_OKA = {'KIRALY-001': 'a nevesített tanítói ág nincs az új besorolóban (a szerkesztő, 2026-12-03)'}


def besorolas_elteresek(b, sorok, ismert=BESOROLAS_ISMERT_ELTERES):
    """(hibák, ismert eltérések) a jelöltsorokon (`dict`-ek: id, igehely, forras_kereses, dontes, jelolt_tipus): az új
    besoroló BemenetHibája, a két besoroló csoport-eltérése, és az elavult ismert-eltérés-elem."""
    import szerep_kizart as SZKZ
    from lapgen.bemenet import vizsgalt as V
    from lapgen.bemenet.jegyzek import BemenetHiba
    from lapgen.bemenet.konyvek import b63_konyvek
    from lapgen.ertekek import VizsgaltCsoport
    konyvek = b63_konyvek(b)
    csoportok = list(VizsgaltCsoport)
    hibak, ismert_bukott = [], set()
    for r in G.elofordulas_jeloltek(sorok):
        if r.get('dontes') not in ('elutasítva', 'nyitva'):
            continue
        kulcs = (r['id'], r['igehely'].strip())
        forras = r.get('forras_kereses', '')
        fo = V._NAPLO_RX.split(forras.split(V._MEZO_ELVALASZTO)[0].strip())[0].strip()
        try:
            uj = csoportok.index(V._jeloles(b, fo, forras, konyvek, kulcs[1])[0])
        except BemenetHiba as hiba:
            if kulcs in ismert:
                ismert_bukott.add(kulcs)
            else:
                hibak.append('%s %s: az új besoroló megáll: %s' % (kulcs[0], kulcs[1], str(hiba)[:140]))
            continue
        try:
            regi = SZKZ.CSOPORTOK.index(SZKZ.jeloles_oka(forras)[0])
        except SZKZ.BeNemSorolhato:
            regi = None
        if regi != uj:
            hibak.append('%s %s: a két besoroló eltér (régi: %s, új: %s): %s' % (
                kulcs[0], kulcs[1], SZKZ.CSOPORTOK[regi] if regi is not None else 'be nem sorolható',
                SZKZ.CSOPORTOK[uj], forras[:80]))
    hibak.extend('%s %s: az ismert eltérés-lista elavult (a sor már nem bukik, vagy nincs ilyen sor): '
                 'ki a `BESOROLAS_ISMERT_ELTERES`-ből' % k for k in sorted(set(ismert) - ismert_bukott))
    return hibak, sorted(ismert_bukott)


def szabaly51_besorolo(adat_dir):
    cim = '51. Az új besoroló minden vizsgált jelöltsoron, a régivel egyezően (DT1028, F241r)'
    gyoker = os.path.dirname(os.path.abspath(adat_dir))
    if not os.path.exists(os.path.join(adat_dir, 'lapgen_sablonok.tsv')):
        return Sor(cim, 'KÉZI', megjegyzes='nincs adat/lapgen_sablonok.tsv (nem a teljes repó)')
    from lapgen import bemenet as lapgen_bemenet
    _, sorok = G.tsv_beolvas(os.path.join(adat_dir, 'jeloltek.tsv'))
    hibak, ismert = besorolas_elteresek(lapgen_bemenet.Bemenet(gyoker), sorok)
    jelentes = ['ismert eltérés (%s): %s %s' % ((BESOROLAS_ELTERES_OKA.get(k[0], 'BESOROLAS_ISMERT_ELTERES'),) + k)
                for k in ismert]
    return Sor(cim, _verdikt(hibak, jelentes), (len(hibak) or len(jelentes)) or None, hibak or jelentes,
               megjegyzes=('javítás: ág a `lapgen.bemenet.vizsgalt._jeloles`-ben és a `szerep_kizart.jeloles_oka`-ban '
                           '(egy szabály, két helyen, a régi generátor archiválásáig)' if hibak else None))


# 52–53. szabály (F241-KI23.21): a hamis BDB-szakaszhatár jele (K1) és az indokolt üres magyar cella (K2). A szabály és a
# név szerinti listák helye: `bdb_folytatas.py`; a K1 a beolvasztó utómérésének is része.
def szabaly52_bdb_folytatas(adat_dir):
    cim = '52. Jelöletlen hamis BDB-szakaszhatár (K1, F241-KI23.21)'
    sorok = _tsv_ha_van(adat_dir, 'bdb_szakaszok.tsv')
    if sorok is None:
        return Sor(cim, 'KÉZI', megjegyzes='nincs bdb_szakaszok.tsv')
    import bdb_folytatas as FOLY
    lista = FOLY.lista_olvas(os.path.dirname(os.path.abspath(adat_dir)))
    hibak = FOLY.tabla_hibak(sorok, lista)
    varhato = sum(x['allapot'] == FOLY.VARHATO for x in lista)
    jelentes = ['%s %s: %s' % (x['strong'], x['sorszam'], x['ok']) for x in lista]
    return Sor(cim, _verdikt(hibak, jelentes), (len(hibak) or len(jelentes)) or None, hibak or jelentes,
               megjegyzes='név szerint: %d várt (a jel beírásáig), %d nyitott; %s' % (varhato, len(lista) - varhato, FOLY.LISTA_UT))


def szabaly53_ures_magyar(adat_dir):
    cim = '53. Üres magyar BDB-cella csak névvel és okkal (K2, F241-KI23.21)'
    sorok, hu = _tsv_ha_van(adat_dir, 'bdb_szakaszok.tsv'), _tsv_ha_van(adat_dir, 'bdb_szakasz_hu.tsv')
    if sorok is None or hu is None:
        return Sor(cim, 'KÉZI', megjegyzes='nincs szakasztábla vagy magyar illesztés')
    import bdb_folytatas as FOLY
    lista = FOLY.lista_olvas(os.path.dirname(os.path.abspath(adat_dir)), FOLY.URES_LISTA_UT)
    hibak = FOLY.ures_hu_hibak(sorok, hu, lista)
    varhato = sum(x['allapot'] == FOLY.VARHATO for x in lista)
    jelentes = ['%s %s: %s' % (x['strong'], x['sorszam'], x['ok']) for x in lista]
    return Sor(cim, _verdikt(hibak, jelentes), (len(hibak) or len(jelentes)) or None, hibak or jelentes,
               megjegyzes='név szerint: %d várt (a jel és az újragenerálás megszünteti), %d indokolt; %s'
               % (varhato, len(lista) - varhato, FOLY.URES_LISTA_UT))


# 41. szabály (F178.6): a munkafolyamat szereplője (felhasználó, orkesztrátor) nem áll a közleményben; a kapu jelez
# (JELENTÉS), a szöveg a közlemény javítókörében javul (a lapon: olvasói kapu, a nyílt magban: SZERKESZTO).
def szabaly41_kozlemeny_szerkeszto(adat_dir):
    cim = '41. „Felhasználó” / „orkesztrátor” a közleményben (F178.6)'
    kd = os.path.join(os.path.dirname(os.path.abspath(adat_dir)), 'kozlemeny')
    if not os.path.isdir(kd):
        return Sor(cim, 'KÉZI', megjegyzes='nincs kozlemeny/ könyvtár')
    rx = re.compile(r"\b(?:[Ff]elhasználó\w*|[Oo]rkesztrátor\w*|[Oo]rchestrator\w*|user's decision)")
    peldak = []
    for nev in sorted(os.listdir(kd)):
        if nev.endswith('.md'):
            with open(os.path.join(kd, nev), encoding='utf-8') as f:
                n = len(rx.findall(f.read()))
            if n:
                peldak.append('%s: %d' % (nev, n))
    return Sor(cim, _verdikt([], peldak), len(peldak) or None, peldak,
               megjegyzes='a közlemény javítókörében: „szerkesztői döntés” / „editorial decision”' if peldak else None)


def szabaly35_kozlemeny_hivatkozas(adat_dir, lex_dir=None):
    """SÉRTÉS, ha egy lexikonlapról (`lexikon/<ID>_TUDOMANYOS.md`) hiányzik a közlemények kötelező hivatkozása
    (Kolofon: MI-nyilatkozat, „Hogyan idézd”, a nyílt adatkészletre mutató mondat; Jelmagyarázat: recepciós keret), egy hivatkozott fájl nem
    létezik, vagy a lapon GitHub-URL áll a projektre."""
    cim = '35. Közlemény-hivatkozások a lapon (F168)'
    lex_dir = lex_dir or os.path.join(os.path.dirname(os.path.abspath(adat_dir)), 'lexikon')
    if not os.path.isdir(lex_dir):
        return Sor(cim, 'KÉZI', megjegyzes='nincs lexikon/ könyvtár')
    lapok = sorted(n for n in os.listdir(lex_dir) if n.endswith('_TUDOMANYOS.md'))
    peldak = []
    for nev in lapok:
        with open(os.path.join(lex_dir, nev), encoding='utf-8') as f:
            lap = f.read().replace('\r\n', '\n')
        peldak += ['%s: %s' % (nev[:-len('_TUDOMANYOS.md')], h) for h in kozlemeny_hibak(lap, lex_dir)]
    return Sor(cim, _verdikt(peldak, []), len(peldak) or None, peldak,
               megjegyzes=('javítás: generátor + újragenerálás (python eszkozok/generalt_nezetek.py --ir; átnézés: --gyoker <mappa> --id <ID> --jelentes <fájl>)'
                           if peldak else 'lap: %d' % len(lapok)))


def main():
    parser = argparse.ArgumentParser(description='F8.5 -- SEMA §3 + Q-kapu gépi része')
    parser.add_argument('--adat', default=ALAPERTELMEZETT_ADAT,
                         help='az adat/ könyvtár (alapértelmezés: a repó adat/-ja)')
    parser.add_argument('--study', action='append', default=[],
                         help='study-fájl Q1/Q7 ellenőrzéséhez (ismételhető)')
    parser.add_argument('--md', default=None, help='a jelentés Markdown fájlba is')
    parser.add_argument('--hatar-ujjlenyomat', metavar='ID', default=None,
                        help='a motívum SORÁLLAPOT-jele a határ-ellenőrzés modelles részéhez (F178.1), majd kilép')
    parser.add_argument('--ag-allapot', choices=['main', 'ag'], default=None,
                        help='a 21. szabály súlyossága (DT440); alapból CI-ben a push a main-re, helyben a kivett ág')
    args = parser.parse_args()

    if args.hatar_ujjlenyomat:
        n, ujj = hatar_ujjlenyomat(args.adat, args.hatar_ujjlenyomat)
        print('<!-- SORÁLLAPOT: n=%d ujj=%s -->' % (n, ujj))
        # F182 (F26 (c)): a határdöntés-jel sablonja (a döntés commitja írja, a modelles részen kívül, a döntések azonosítóival)
        nd, ujjd = hatar_ujjlenyomat(args.adat, args.hatar_ujjlenyomat, tagsag=True)
        print('<!-- HATÁRDÖNTÉS: n=%d ujjd=%s | <a határkérdések döntései, vesszővel> -->' % (nd, ujjd))
        sys.exit(0)

    try:
        _, motivumok = G.tsv_beolvas(os.path.join(args.adat, 'motivumok.tsv'))
        _, elofordulasok = G.tsv_beolvas(os.path.join(args.adat, 'elofordulasok.tsv'))
        jeloltek_fejlec, jeloltek = G.tsv_beolvas(os.path.join(args.adat, 'jeloltek.tsv'))
        _, kapcsolatok = G.tsv_beolvas(os.path.join(args.adat, 'kapcsolatok.tsv'))
        _, datasetek = G.tsv_beolvas(os.path.join(args.adat, 'datasetek.tsv'))
        _, auditok = G.tsv_beolvas(os.path.join(args.adat, 'auditok.tsv'))
        _, lexikon_hivatkozasok = G.tsv_beolvas(os.path.join(args.adat, 'lexikon_hivatkozasok.tsv'))
    except Exception as exc:
        print('HIBA: %s' % exc, file=sys.stderr)
        sys.exit(2)

    motivum_id_halmaz = {m['id'] for m in motivumok}

    tabla_sorok = []
    try:
        tabla_sorok.append(szabaly1_hivatkozasi_epseg(motivum_id_halmaz, elofordulasok,
                                                        kapcsolatok, jeloltek, auditok))
        tabla_sorok.append(szabaly2_nincs_kozvetlen_ut(elofordulasok, jeloltek))
        tabla_sorok.append(szabaly2b_motivumkozi(motivum_id_halmaz, jeloltek, jeloltek_fejlec, args.adat))
        tabla_sorok.append(szabaly3_proveniencia(elofordulasok, auditok))
        tabla_sorok.append(szabaly4_gerinc_elem(elofordulasok))
        tabla_sorok.append(szabaly5_karoli_triplet(elofordulasok))
        tabla_sorok.append(szabaly6_gate_kenyszer(motivumok))
        tabla_sorok.append(szabaly7_gate_jelentes(motivumok, elofordulasok))
        sor8, _ = szabaly8_dataset_lefedettseg_gepi(motivumok, elofordulasok, auditok, datasetek)
        felteteles = _felteteles_datasetek(datasetek)
        if sor8.verdict == 'RENDBEN' and felteteles:
            sor8.verdict = 'RENDBEN (mindig)'
        tabla_sorok.append(sor8)
        tabla_sorok.append(szabaly8b_feltetel_datasetek(datasetek))
        tabla_sorok.append(szabaly8c_kezi_lefedettseg(motivumok, elofordulasok, auditok, datasetek))
        tabla_sorok.append(szabaly9_teljes_jelentes_szam(elofordulasok, lexikon_hivatkozasok))
        tabla_sorok.append(szabaly10_v22_tablak(args.adat))
        tabla_sorok.append(szabaly11_res_forras_egyezes(args.adat))
        tabla_sorok.append(szabaly12_lap_szamlalo(args.adat))
        tabla_sorok.append(szabaly13_forditasi_gyorsitotar(args.adat))
        tabla_sorok.append(szabaly14_kiejtes_terminologia(args.adat))
        tabla_sorok.append(szabaly15_kapcsolatok_fejlec(args.adat))
        tabla_sorok.append(szabaly16_elofordulasok_fejlec(args.adat))
        tabla_sorok.append(szabaly17_szakasz_cimke(args.adat))
        kivetel = gerinc_kivetelek(args.adat)
        tabla_sorok.append(szabaly18_gerinc_cimke(args.adat, elofordulasok, kivetel))
        tabla_sorok.append(szabaly19_kotelezo_mezok(args.adat, elofordulasok, kivetel))
        tabla_sorok.append(szabaly20_jelentes_hu(args.adat, elofordulasok, kivetel))
        tabla_sorok.append(szabaly21_lap_tisztasag(args.adat, kivetel,
                                                   main=main_agon(args.ag_allapot)))
        tabla_sorok.append(szabaly22_kiejtes_hiany(args.adat))
        tabla_sorok.append(szabaly23_proza_lefedettseg(args.adat))
        tabla_sorok.append(szabaly24_labjegyzet_definicio(args.adat))
        tabla_sorok.append(szabaly25_proza_1a(args.adat))
        tabla_sorok.append(szabaly26_bdb_szakasz_hu(args.adat))
        tabla_sorok.append(szabaly27_gerinc_szocikkenkent(args.adat))
        tabla_sorok.append(szabaly28_kizart_egyeb(args.adat))
        tabla_sorok.append(szabaly29_indoklas_belso(args.adat))
        tabla_sorok.append(szabaly30_lap_javitasok(args.adat, motivum_id_halmaz))
        tabla_sorok.append(szabaly31_ures_szerkezeti_blokk(args.adat))
        tabla_sorok.append(szabaly32_olvasoi_kapu_kiadott(args.adat))
        tabla_sorok.append(szabaly33_osszesito_versszam(args.adat))
        tabla_sorok.append(szabaly35_kozlemeny_hivatkozas(args.adat))
        tabla_sorok.append(szabaly36_csoport_elofordulas(args.adat))
        tabla_sorok.append(szabaly37_beepitett_csoportos_ok(args.adat))
        tabla_sorok.append(szabaly38_csak_szo(args.adat))
        tabla_sorok.append(szabaly39_hatar_frissesseg(args.adat))
        tabla_sorok.append(szabaly40_hamart_regresszio(args.adat))
        tabla_sorok.append(szabaly41_kozlemeny_szerkeszto(args.adat))
        tabla_sorok.append(szabaly42_forditas_a_lapon(args.adat))
        tabla_sorok.append(szabaly43_szotari_hivatkozas(args.adat))
        tabla_sorok.append(szabaly44_lxx_macula_strong(args.adat))
        tabla_sorok.append(szabaly45_lxx_nyelvtani(args.adat))
        tabla_sorok.append(szabaly46_lxx_os_homograf(args.adat))
        tabla_sorok.append(szabaly47_bdb_konyvketto(args.adat))
        tabla_sorok.append(szabaly48_vj_beragadt(args.adat))
        tabla_sorok.append(szabaly49_bdb_konyvfeloldas(args.adat))
        tabla_sorok.append(szabaly50_bdb_rokon_kieses(args.adat))
        tabla_sorok.append(szabaly51_besorolo(args.adat))
        tabla_sorok.append(szabaly52_bdb_folytatas(args.adat))
        tabla_sorok.append(szabaly53_ures_magyar(args.adat))
    except Exception as exc:
        print('HIBA: %s' % exc, file=sys.stderr)
        sys.exit(2)

    study_sorok = []
    try:
        for study_path in args.study:
            study_sorok.extend(study_ellenorzes(study_path, motivumok, elofordulasok,
                                                 auditok, datasetek))
    except Exception as exc:
        print('HIBA: %s' % exc, file=sys.stderr)
        sys.exit(2)

    minden_sor = tabla_sorok + study_sorok
    osszes = osszesito(minden_sor)

    kimenet = ['# ellenoriz.py -- SEMA §3 + Q-kapu gépi része (F8.5)', '',
               '## Tábla-szabályok (`adat/SEMA.md` §3)', '']
    for s in tabla_sorok:
        kimenet.append(s.sor_szoveg())
        kimenet.append('')
    if study_sorok:
        kimenet.append('## `--study` ellenőrzés')
        kimenet.append('')
        for s in study_sorok:
            kimenet.append(s.sor_szoveg())
            kimenet.append('')
    kimenet.append('## Összesítő')
    kimenet.append('')
    kimenet.append('RENDBEN: %d | SÉRTÉS: %d | KÉZI: %d | JELENTÉS: %d'
                    % (osszes['RENDBEN'], osszes['SÉRTÉS'], osszes['KÉZI'], osszes['JELENTÉS']))

    szoveg = '\n'.join(kimenet) + '\n'
    print(szoveg)

    if args.md:
        with open(args.md, 'w', encoding='utf-8', newline='\n') as f:
            f.write(szoveg)
        print('  megírva: %s' % args.md, file=sys.stderr)

    sys.exit(1 if osszes['SÉRTÉS'] > 0 else 0)


if __name__ == '__main__':
    main()
