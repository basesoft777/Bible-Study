#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""bdb_rokon_kieses.py — F240.L8: a BDB-ből kiesett arab, etióp és szír szavak mérése és jelölése.

A BDB az arab, etióp és szír rokon szavakat saját írásukkal közli. A digitális forrásban (`DictBDB.json`, Eliran Wong /
Tim Morton) ezek a szavak NINCSENEK meg: a három Unicode-blokkban egyetlen karakter sincs, a nyelvnév és a mögötte álló
írásjel vagy glossza viszont megmaradt („Arabic , , ,”, „Arabic be inhabited”). A konverzió (`konkordancia/_convert_bdb.py`)
nem hibás; a hiány a forrásé, és onnan öröklődik a `BDB_teljes_unabridged.tsv`-be és a magyar fordításba.

Döntés (naplok/F240_dontesek.md L8-D1, integrátori döntés, 2026-11-30): ebben a lépésben explicit jelölő (`[…]`) áll a
kiesett szó helyén az angol forrásban és a magyar fordításban, gépi kapuval (ellenoriz.py 50. szabály); a visszaállítás a
Sefariából külön tétel (L8-D2, pilot).

Az angol szabály (`en_jelol`), nyelvnevenként (Arabic / Ethiopic / Syriac, utána nem héber betű):
  - `arva`: a nyelvnév után szóköz és írásjel vagy üres zárójel („Arabic , , , ;”, „Ethiopic : when”, „Arabic () date”):
    a kiesett szavak közötti vesszők és az üres zárójel helyére egy jelölő kerül; a záró írásjel (; : . )) marad, a
    szöveggel folytatódó listában egy vessző („Arabic […], Sabean”);
  - `glossza`: a nyelvnév után szöveg (a kiesett szó glosszája, „Arabic be inhabited”): a jelölő a nyelvnév után;
  - nincs jelölő: héber betűs szó követi; szóköz nélküli írásjel (nyelvfelsorolás: „Arabic, Aramaic”); a `NEM_SZO`
    kivételek (a nyelvnév jelzőként vagy hivatkozásként áll: „Ethiopic usage”, „in Arabic with the subjunctive”).
A szabály idempotens (a jelölt szöveg újrafuttatva változatlan): a kapu ezt méri a teljes táblán.

A magyar oldal (`hu_jelol`): a sor angol párjának (a szakasz-nézet javított szövege, `sz<n>`; ill. a TSV, `teljes`) nyelvnév-
sorozata és a magyar nyelvnevek (arab / etióp / szír, toldalékkal) sorrendtartó illesztése (difflib); az illesztett és az
angolban jelölt helyen a magyar is jelölőt kap; az árva írásjel után a magyar mindig jelölőt kap (az árva írásjel maga a
kiesés bizonyítéka). Az `elavult` sorok nem változnak (nem jelennek meg). A `forras_hash` csak a friss sorokon frissül
(a régi hash a régi angol szövegé volt), fizetős újrafordítás nincs.

A lánc (`--ir`), mint az F240.L7-ben (`bdb_konyvfeloldas_javit.py`):
  1. `konkordancia/BDB_teljes_unabridged.tsv` (az angol jelölő) + csere-napló `naplok/LXXBDB_rokon_kieses_csere.tsv`;
  2. a vers → jelentés tábla és a javítótábla (`adat/bdb_forras_javitas.tsv`, `hivatkozas` sorok: a TSV ↔ JSON eltérés)
     nyugalmi pontig felváltva;
  3. `adat/forditasok.tsv` (a magyar jelölő, `forras_hash`); 4. `bdb_jelolt/hu_illeszt.py` → `adat/bdb_szakasz_hu.tsv`.

Futtatás a repó gyökeréből:
    python eszkozok/bdb_rokon_kieses.py              # a mérés (forrás, TSV, fordítás) és a száraz jelölés
    python eszkozok/bdb_rokon_kieses.py --strong H8034
    python eszkozok/bdb_rokon_kieses.py --ir         # a lánc írása
I/O: split('\\t') / '\\t'.join (csv modul nélkül); írás előtt sor-összevetés.
"""
import argparse
import collections
import difflib
import json
import os
import re
import subprocess
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

GYOKER = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NYERS = os.path.join(GYOKER, 'konkordancia', 'lexikonok_nyers', 'DictBDB.json')
FORRAS = os.path.join(GYOKER, 'konkordancia', 'BDB_teljes_unabridged.tsv')
FORD = os.path.join(GYOKER, 'adat', 'forditasok.tsv')
NAPLO = os.path.join(GYOKER, 'naplok', 'LXXBDB_rokon_kieses_csere.tsv')
HU_ILLESZT_TS = '2026-11-11'   # a bdb_szakasz_hu.tsv rögzített ts-e (a fejléc szerint)

JELOLO = '[…]'
IRASOK = {
    'arab': [(0x0600, 0x06FF), (0x0750, 0x077F), (0x08A0, 0x08FF), (0xFB50, 0xFDFF), (0xFE70, 0xFEFF)],
    'etióp': [(0x1200, 0x139F), (0x2D80, 0x2DDF), (0xAB00, 0xAB2F)],
    'szír': [(0x0700, 0x074F), (0x0860, 0x086F)],
}
NYELV_EN = {'Arabic': 'arab', 'Ethiopic': 'etióp', 'Syriac': 'szír'}
# A többi nyelv, amelynek írása (szír írású arámi, szamaritánus, mandeus, újszír; a perzsa arab írással) a forrásból szintén
# kiesett, de amelyet a BDB héber betűvel vagy átírással is közöl: itt csak az árva írásjel biztos jel, a glossza nem
# („Aramaic id.”, „Persian, Persia” nem kiesés). A sémi rokon nyelveken túl a perzsa is ide tartozik (ugyanaz a hiba).
CSAK_ARVA_EN = {'Aramaic': 'arámi', 'Samaritan': 'szamaritánus', 'Mandean': 'mandeus', 'Mandaean': 'mandeus',
                'NSyriac': 'újszír', 'Persian': 'perzsa'}
NYERS_RX = re.compile(r'\b(Arabic|Ethiopic|Syriac)\b(?!\s*<heb>)')
# a sziglumba tapadt név („DHM^Epigr.Denkm.Arabic 232”, „Jacob^Arabic Dichter”) irodalmi cím, nem nyelvnév
EN_NEV = re.compile(r'(?<![\w^.-])(Arabic|Ethiopic|Syriac|%s)(?![\w-])' % '|'.join(CSAK_ARVA_EN))
EN_TAPADT_JELOLT = re.compile(r'(?<=[a-z^.-])(Arabic|Ethiopic|Syriac) \[…\]')   # kisbetű: az „NSyriac” önálló név
HEBER = re.compile(r'\s*[֐-׿؀-ۿ܀-ݏݐ-ݿࡠ-࡯ࢠ-ࣿሀ-᎟'
                   r'ⶀ-⷟꬀-꬯ﭐ-﷿ﹰ-﻿]')   # héber vagy rokon írás betűje (a Sefaria-csere után is „van szó”)
TOKEN_RX = re.compile(r'\s+([^\s,;:.()\[\]]+)')
ARVA_EN = re.compile(r'\s+[,;:.)]|\s*\(\s*\)')
# a nyelvnév nem kiesett szót vezet be (jelzőként, hivatkozásként, irodalmi címben áll): utána / előtte
NEM_SZO_UTANA = re.compile(r'\s*(?:usage|tribes?\b|have distinct|with the subjunctive|literally|in derivatives|in compounds|'
                           r'verb flee|dialect|the ordinary|&\s|and (?:Arabic|Ethiopic|Syriac)\b|\d+(?![\d.])|Versions|'
                           r'Lexicons?\b|Dichter|Heid\b|Nos?\b|Actes\b|version\b)')
NEM_SZO_ELOTTE = re.compile(r'(?:\bin|\bthe|\bvulgar|\bnorth\.|\bClass\.|\bGeogr\.|\bReste)\s+$')
ZARO = ';:.)'

# a sziglumba tapadt („Doughty^Arab. Des.”) és a pontos rövidítés („Arab.”) nem nyelvnév
HU_NEV = re.compile(r'(?<![\w^.-])(arab|etióp|szír)([a-záéíóöőúüű]*)(?![\w-])', re.I)
# az „újarab” és az „észak-arab” összetett melléknév, nem sziglumba tapadt név: a jelölője marad (F0.81 B6)
HU_TAPADT_JELOLT = re.compile(r'(?<=[\w^.-])(?<!új)(?<!észak-)(Arab|arab) \[…\]')
HU_CSAK_ARVA = re.compile(r'(?<![\w^.-])(arám|szíriai|szamaritánus|samaritánus|mandeus|mandeai|újszír|perzsa)'
                          r'([a-záéíóöőúüű]*)(?![\w-])', re.I)
ARVA_HU = ARVA_EN
NEM_HU_TOLDALEK = ('ia', 'iai', 'iá', 'ián', 'iába', 'iából', 'ic', 'ah')   # Arábia, Szíria, arabah (héber átírás): nem nyelvnév


def iras(ch):
    o = ord(ch)
    for nev, tart in IRASOK.items():
        if any(a <= o <= b for a, b in tart):
            return nev
    return None


def strong_pad(s):
    m = re.match(r'([HG])(\d+)([a-z]?)$', s)
    return '%s%04d%s' % (m.group(1), int(m.group(2)), m.group(3)) if m else s


def _arva_csere(utana):
    """Az árva írásjel-futam helyére jelölő. (felhasznált hossz, beszúrandó szöveg)."""
    m = re.match(r'[\s,]*(?:\(\s*\)[\s,]*)?', utana)
    futam = m.group(0)
    kov = utana[len(futam):len(futam) + 1]
    if ',' in futam and kov and kov not in ZARO and kov != '—':
        return len(futam), ' %s, ' % JELOLO
    if not kov or kov in ZARO:
        return len(futam), ' ' + JELOLO
    return len(futam), ' %s ' % JELOLO


def en_helyek(t):
    """[(start, end, nyelv, mód)] a nyelvnevek: mód ∈ arva / glossza / jelolt / heber / lista / nem_szo."""
    ki = []
    for m in EN_NEV.finditer(t):
        utana = t[m.end():]
        if m.group(1) in CSAK_ARVA_EN:
            mod = ('jelolt' if utana.startswith(' ' + JELOLO) else
                   'arva' if ARVA_EN.match(utana) else 'egyeb')
            ki.append((m.start(), m.end(), CSAK_ARVA_EN[m.group(1)], mod))
            continue
        if utana.startswith(' ' + JELOLO):
            # a korábbi futás glossza-jelölője, amely a mai szabály szerint hamis (a jelölő után szöveg, és az kivétel)
            utana2 = utana[len(JELOLO) + 1:]
            hamis = utana2[:1] == ' ' and (HEBER.match(utana2) or NEM_SZO_UTANA.match(utana2)
                                           or NEM_SZO_ELOTTE.search(t[:m.start()]))
            mod = 'hamis_jelolt' if hamis else 'jelolt'
        elif HEBER.match(utana):
            mod = 'heber'
        elif utana[:1] and utana[0] in ',;:.)':
            mod = 'lista'
        elif ARVA_EN.match(utana):
            mod = 'arva'
        elif NEM_SZO_UTANA.match(utana) or NEM_SZO_ELOTTE.search(t[:m.start()]) or not utana.strip():
            mod = 'nem_szo'
        else:
            mod = 'glossza'
        ki.append((m.start(), m.end(), NYELV_EN[m.group(1)], mod))
    return ki


def en_jelol(t):
    """(új szöveg, Counter a módokról). Idempotens."""
    stat = collections.Counter()
    t, n_tapadt = EN_TAPADT_JELOLT.subn(r'\1', t)      # a sziglumba tapadt névről a korábbi jelölő le
    stat['hamis_jelolt'] += n_tapadt
    darabok, p = [], 0
    for s, e, _ny, mod in en_helyek(t):
        stat[mod] += 1
        if mod == 'hamis_jelolt':
            darabok += [t[p:e]]
            p = e + len(JELOLO) + 1
        elif mod == 'arva':
            n, be = _arva_csere(t[e:])
            darabok += [t[p:e], be.rstrip(' ') if t[e + n:e + n + 1] in ('',) else be]
            p = e + n
        elif mod == 'glossza':
            darabok += [t[p:e], ' ' + JELOLO]
            p = e
    darabok.append(t[p:])
    uj = ''.join(darabok)
    uj = re.sub(re.escape(JELOLO) + r' +([;:.)])', JELOLO + r'\1', uj)
    return uj, stat


def hu_nevek(t, csak_arva=False):
    if csak_arva:
        return list(HU_CSAK_ARVA.finditer(t))
    return [m for m in HU_NEV.finditer(t) if not m.group(2).lower().startswith(NEM_HU_TOLDALEK)
            and not (m.group(0) == 'Arab' and t[m.end():m.end() + 1] == '.')]


def hu_jelol(hu, en_seq, en_tokenek=None, torol=True):
    """A magyar sor jelölése. `en_seq`: [(nyelv, jelölt-e)] az angol pár nyelvnevei sorrendben.
    (új szöveg, {'illesztett': n, 'arva': n, 'nem_illesztett_jelolt_en': n})."""
    stat = collections.Counter()
    # a korábbi futás hamis jelölői: a sziglumba tapadt név („Doughty^Arab […]. Des.”) és a rövidítés („Arab […].”)
    hu, n1 = HU_TAPADT_JELOLT.subn(r'\1', hu)
    hu, n2 = re.subn(r'(?<![\w^.-])Arab \[…\]\.', 'Arab.', hu)
    stat['hamis_jelolt'] += n1 + n2
    nevek = hu_nevek(hu)
    a = [x for x, _ in en_seq]
    b = [m.group(1).lower() for m in nevek]
    jelolendo = set()
    tokenek_b = {}
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    illesztett_en = set()
    for blk in sm.get_matching_blocks():
        for k in range(blk.size):
            illesztett_en.add(blk.a + k)
            if en_seq[blk.a + k][1]:
                jelolendo.add(blk.b + k)
            elif en_tokenek and en_tokenek[blk.a + k]:
                tokenek_b[blk.b + k] = en_tokenek[blk.a + k]
    stat['en_jelolt_illesztetlen'] = sum(1 for i, (_, j) in enumerate(en_seq) if j and i not in illesztett_en)
    darabok, p = [], 0
    for i, m in enumerate(nevek):
        utana = hu[m.end():]
        if utana.startswith(' ' + JELOLO) and i in tokenek_b:
            darabok += [hu[p:m.end()], ' ' + tokenek_b[i]]       # az angol pár helyén a Sefaria-szó áll: ugyanaz a magyarban
            p = m.end() + 1 + len(JELOLO)
            stat['sefaria_csere'] += 1
        elif utana.startswith(' ' + JELOLO):
            # a jelölő után szöveg, és az angol pár ezen a helyen nem jelölt: a korábbi futás hamis jelölője
            if torol and utana[len(JELOLO) + 1:len(JELOLO) + 2] == ' ' and i not in jelolendo:
                darabok += [hu[p:m.end()]]
                p = m.end() + len(JELOLO) + 1
                stat['hamis_jelolt'] += 1
            else:
                stat['mar_jelolt'] += 1
            continue
        arva = ARVA_HU.match(utana)
        if arva:
            n, be = _arva_csere(utana)
            darabok += [hu[p:m.end()], be]
            p = m.end() + n
            stat['arva'] += 1
        elif i in jelolendo:
            darabok += [hu[p:m.end()], ' ' + JELOLO]
            p = m.end()
            stat['illesztett'] += 1
    darabok.append(hu[p:])
    uj = ''.join(darabok)
    # a csak árva írásjellel jelölt nyelvek (arámi, szamaritánus, mandeus, újszír, perzsa)
    darabok, p = [], 0
    for m in hu_nevek(uj, csak_arva=True):
        utana = uj[m.end():]
        if ARVA_HU.match(utana):
            n, be = _arva_csere(utana)
            darabok += [uj[p:m.end()], be]
            p = m.end() + n
            stat['arva'] += 1
    darabok.append(uj[p:])
    uj = ''.join(darabok)
    uj = re.sub(re.escape(JELOLO) + r' +([;:.)])', JELOLO + r'\1', uj)
    uj = re.sub(re.escape(JELOLO) + r' +$', JELOLO, uj)
    return uj, stat


def en_seq(t):
    """A három fő nyelv (az illesztés alapja) nyelvnevei: [(nyelv, jelölt-e)]."""
    return [(ny, mod == 'jelolt') for _s, _e, ny, mod in en_helyek(t) if ny in ('arab', 'etióp', 'szír')]


def en_tok(t):
    """Az `en_seq` mellé: a három fő nyelvnév utáni rokon írású szó (a Sefaria-csere eredménye) vagy None."""
    ki = []
    for _s, e, ny, _mod in en_helyek(t):
        if ny not in ('arab', 'etióp', 'szír'):
            continue
        m = TOKEN_RX.match(t[e:])
        tok = m.group(1) if m else None
        ki.append(tok if tok and any(iras(c) == ny for c in tok) else None)
    return ki


def hu_arva(hu):
    """A magyar árva írásjelek (a kapuhoz): [(nyelvnév, részlet)]."""
    ki = []
    for m in hu_nevek(hu) + hu_nevek(hu, csak_arva=True):
        if ARVA_HU.match(hu[m.end():]):
            ki.append((m.group(0), hu[max(0, m.start() - 20):m.end() + 15]))
    return ki


def maradek(gyoker=GYOKER):
    """A kapu (ellenoriz.py 50. szabály) a teljes táblán: (angol, magyar) sértés-listák.
    Angol: a szócikk, amelynek jelölése nem fixpont (jelöletlen kiesés vagy árva írásjel a nyelvnév után).
    Magyar: a nem elavult BDB-sor, amelyben a nyelvnév után árva írásjel áll."""
    en, hu = [], []
    with open(os.path.join(gyoker, 'konkordancia', 'BDB_teljes_unabridged.tsv'), encoding='utf-8', newline='') as f:
        for s in f.read().split('\n')[1:]:
            p = s.rstrip('\r').split('\t')
            if len(p) < 3:
                continue
            for h in en_helyek(p[-1]):
                if h[3] in ('arva', 'glossza', 'hamis_jelolt'):
                    en.append((p[0], h[3], p[-1][max(0, h[0] - 25):h[1] + 20]))
            for m in EN_TAPADT_JELOLT.finditer(p[-1]):
                en.append((p[0], 'hamis_jelolt', p[-1][max(0, m.start() - 25):m.end() + 20]))
    with open(os.path.join(gyoker, 'adat', 'forditasok.tsv'), encoding='utf-8', newline='') as f:
        sorok = f.read().split('\n')
    fej = next(s for s in sorok if s.startswith('szotar\t')).rstrip('\r').split('\t')
    ix = {n: i for i, n in enumerate(fej)}
    for s in sorok:
        if s.startswith('BDB\t'):
            p = s.rstrip('\r').split('\t')
            if p[ix['allapot']] != 'elavult':
                hu += [(p[ix['strong']], p[ix['jelentes_szam']], x) for _n, x in hu_arva(p[ix['forditas_hu']])]
    return en, hu


# ----------------------------------------------------------------------------------------------------------------- mérés
def meres_nyers():
    adat = json.load(open(NYERS, encoding='utf-8'))
    irasjegy, elof, szocikk = collections.Counter(), collections.Counter(), collections.defaultdict(set)
    for e in adat:
        for ch in e.get('def', ''):
            n = iras(ch)
            if n:
                irasjegy[n] += 1
        for m in NYERS_RX.finditer(e.get('def', '')):
            elof[NYELV_EN[m.group(1)]] += 1
            szocikk[NYELV_EN[m.group(1)]].add(strong_pad(e['top']))
    return irasjegy, elof, szocikk


def tsv_sorok():
    with open(FORRAS, encoding='utf-8', newline='') as f:
        return f.read().split('\n')


def ford_sorok():
    with open(FORD, encoding='utf-8', newline='') as f:
        return f.read().split('\n')


def meres():
    ij, ne, ns = meres_nyers()
    mod, en_st, irasjegy = collections.Counter(), set(), collections.Counter()
    for s in tsv_sorok()[1:]:
        if not s:
            continue
        p = s.split('\t')
        for ch in p[2]:
            n = iras(ch)
            if n:
                irasjegy[n] += 1
        for _s, _e, ny, m in en_helyek(p[2]):
            mod[m] += 1
            if m in ('arva', 'glossza', 'jelolt'):
                en_st.add(p[0])
    fs = ford_sorok()
    fej = next(s for s in fs if s.startswith('szotar\t')).split('\t')
    ix = {n: i for i, n in enumerate(fej)}
    hs, hss, arva, arvas = 0, set(), 0, set()
    for s in fs:
        if not s.startswith('BDB\t'):
            continue
        p = s.split('\t')
        if p[ix['allapot']] == 'elavult':
            continue
        if hu_nevek(p[ix['forditas_hu']]):
            hs += 1
            hss.add(p[ix['strong']])
        if hu_arva(p[ix['forditas_hu']]):
            arva += 1
            arvas.add(p[ix['strong']])
    osszes = lambda c: sum(c.values())
    print('1. nyers forrás (DictBDB.json): arab/etióp/szír írásjegy %d %s; nyelvnév, utána nem héber szó: %s = %d, szócikk %d'
          % (osszes(ij), dict(ij), dict(ne), osszes(ne), len(set().union(*ns.values()) if ns else set())))
    print('2. TSV (BDB_teljes_unabridged.tsv): írásjegy %d; nyelvnév-helyek módonként %s; kiesés (árva + glossza + jelölt) '
          '%d hely, %d Strong' % (osszes(irasjegy), dict(mod), mod['arva'] + mod['glossza'] + mod['jelolt'], len(en_st)))
    print('3. magyar fordítás (forditasok.tsv, BDB, nem elavult): nyelvnevet tartalmazó sor %d (Strong %d); árva írásjeles '
          'sor %d (Strong %d)' % (hs, len(hss), arva, len(arvas)))
    return mod, en_st, arva, arvas


# ----------------------------------------------------------------------------------------------------------------- írás
def naplo_ir(f_sorok):
    """A csere-napló a TSV mai jelölőiből (állapot, nem történet: újrafuttatva ugyanaz). `mod`: `arva`, ha a jelölőt írásjel
    követi (a kiesett szavak közötti vesszők és az üres zárójel helyén áll), különben `glossza`."""
    with open(NAPLO, 'w', encoding='utf-8', newline='\n') as f:
        f.write('# GENERÁLT: eszkozok/bdb_rokon_kieses.py --ir (F240.L8) — a BDB-ből kiesett rokon nyelvi szavak helyének '
                'jelölői („[…]”) a konkordancia/BDB_teljes_unabridged.tsv-ben; a forrásban (DictBDB.json) a szó nincs meg. '
                'Döntés: naplok/F240_dontesek.md L8-D1.\n')
        f.write('\t'.join(['strong', 'sorszam', 'nyelv', 'mod', 'kornyezet']) + '\n')
        for s in f_sorok:
            p = s.split('\t')
            if len(p) < 3 or p[0] == 'Strong_padded':
                continue
            k = 0
            for hs, he, ny, mod in en_helyek(p[2]):
                if mod != 'jelolt':
                    continue
                k += 1
                utana = p[2][he + len(JELOLO) + 1:he + len(JELOLO) + 2]
                f.write('\t'.join([p[0], str(k), ny, 'glossza' if utana in ('', ' ') else 'arva',
                                   p[2][max(0, hs - 30):he + 35].replace('\t', ' ')]) + '\n')


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--strong', help='egy Strong helyei és a jelölt szöveg')
    ap.add_argument('--ir', action='store_true')
    ap.add_argument('--sefaria', action='store_true',
                    help='a szigorúan illeszkedő jelölők helyére a Sefaria-szó (eszkozok/bdb_sefaria_csere.py)')
    a = ap.parse_args()
    if a.strong:
        s = strong_pad(a.strong)
        for sor in tsv_sorok():
            p = sor.split('\t')
            if p[0] == s:
                for x in en_helyek(p[2]):
                    print(x[2:], p[2][max(0, x[0] - 30):x[1] + 40])
                print('ÚJ:', en_jelol(p[2])[0][:3000])
        return
    meres()
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import bdb_konyvketto_javit as KK
    import bdb_sefaria_csere as SC
    sefaria_sor = SC.sefaria_sorok() if a.sefaria else {}
    f_sorok = tsv_sorok()
    en_uj, napl, stat = {}, [], collections.Counter()
    for i, s in enumerate(f_sorok):
        if not s or s.startswith('Strong_padded'):
            continue
        p = s.split('\t')
        uj, st = en_jelol(p[2])
        if a.sefaria:
            uj, _cs, st2 = SC.csere(p[0], uj, sefaria_sor.get(p[0], []))
            stat['sefaria_csere'] += st2['cserelve']
        stat.update(st)
        if uj != p[2]:
            en_uj[i] = (p, uj)
            helyek = [h for h in en_helyek(p[2]) if h[3] in ('arva', 'glossza')]
            for k, (hs, he, ny, mod) in enumerate(helyek, 1):
                napl.append([p[0], str(k), ny, mod, p[2][max(0, hs - 30):he + 30]])
    print('angol: %d hely jelölve (árva %d, glossza %d) %d szócikkben; nincs jelölő: héber %d, lista %d, nem_szo %d, '
          'már jelölt %d' % (stat['arva'] + stat['glossza'], stat['arva'], stat['glossza'], len(en_uj), stat['heber'],
                             stat['lista'], stat['nem_szo'], stat['jelolt']))
    if not a.ir:
        for i in list(en_uj)[:5]:
            p, uj = en_uj[i]
            print(' ', p[0], uj[:300])
        return
    erintett = {p[0] for p, _ in en_uj.values()}
    regi_sz = KK.szakasz_hashek(erintett)
    regi_en = {f_sorok[i].split('\t')[0]: KK.sha1(f_sorok[i].split('\t')[-1]) for i in en_uj}
    for i, (p, t) in en_uj.items():
        f_sorok[i] = '\t'.join(p[:-1] + [t])
    with open(FORRAS, 'w', encoding='utf-8', newline='') as f:
        f.write('\n'.join(f_sorok))
    naplo_ir(f_sorok)
    import bdb_konyvfeloldas_javit as L7
    for _kor in range(4):
        for parancs in (['olvaso_szerver/bdb_vers_jelentes.py', '--ts', L7.VJ_TS], ['bdb_jelolt/forras_javit.py'] + KK.FJ_ARGS):
            r = subprocess.run([sys.executable, os.path.join(GYOKER, 'eszkozok', parancs[0])] + parancs[1:],
                               cwd=GYOKER, capture_output=True, text=True, encoding='utf-8')
            if r.returncode:
                sys.exit('%s hiba:\n%s' % (parancs[0], r.stderr[-2000:]))
        e = subprocess.run([sys.executable, os.path.join(GYOKER, 'eszkozok', 'olvaso_szerver/bdb_vers_jelentes.py'), '--ts',
                            L7.VJ_TS, '--ellenoriz'], cwd=GYOKER, capture_output=True, text=True, encoding='utf-8')
        if e.returncode == 0:
            break
    else:
        sys.exit('a vers -> jelentés tábla és a javítótábla nem jutott nyugalmi pontra')
    # a magyar oldal: az angol pár a javított szakasz-nézetből (sz<n>) vagy a TSV-ből (teljes)
    sys.path.insert(0, os.path.join(GYOKER, 'eszkozok', 'bdb_jelolt'))
    import importlib
    import szakasz_bemenet as sb
    importlib.reload(sb)
    sb._CACHE.clear() if hasattr(sb, '_CACHE') else None
    tsv_uj = {s.split('\t')[0]: s.split('\t')[2] for s in f_sorok[1:] if s}
    szak = {}
    fsor = ford_sorok()
    fej = next(s for s in fsor if s.startswith('szotar\t')).split('\t')
    ix = {n: i for i, n in enumerate(fej)}
    hu_stat, hu_db = collections.Counter(), 0
    for i, s in enumerate(fsor):
        if not s.startswith('BDB\t'):
            continue
        p = s.split('\t')
        st, jsz = p[ix['strong']], p[ix['jelentes_szam']]
        if p[ix['allapot']] == 'elavult':
            continue
        if jsz.startswith('sz'):
            if st not in szak:
                szak[st] = {'sz%d' % x['sorszam']: x['szoveg'] for x in (sb.szakaszok(st) or [])}
            en = szak[st].get(jsz, '')
        else:
            en = tsv_uj.get(st, '')
        uj, hst = hu_jelol(p[ix['forditas_hu']], en_seq(en), en_tok(en), torol=not a.sefaria)
        if a.sefaria:     # az árva írásjel előbb jelölőt kap, a második menet a Sefaria-szót is beírja
            uj, hst2 = hu_jelol(uj, en_seq(en), en_tok(en), torol=False)
            hst = hst + hst2
        hu_stat.update(hst)
        if uj != p[ix['forditas_hu']]:
            p[ix['forditas_hu']] = uj
            hu_db += 1
            fsor[i] = '\t'.join(p)
    uj_sz = KK.szakasz_hashek(erintett)
    uj_en = {p[0]: KK.sha1(t) for p, t in en_uj.values()}
    hash_db = 0
    for i, s in enumerate(fsor):
        if not s.startswith('BDB\t'):
            continue
        p = s.split('\t')
        st, jsz, h = p[ix['strong']], p[ix['jelentes_szam']], p[ix['forras_hash']]
        if p[ix['allapot']] == 'elavult':
            continue          # az elavult sor nem változik (a hash-e sem)
        if jsz == 'teljes' and st in regi_en and h == regi_en[st]:
            p[ix['forras_hash']] = uj_en[st]
            hash_db += 1
        elif (st, jsz) in regi_sz and h == regi_sz[(st, jsz)] and uj_sz.get((st, jsz)) not in (None, h):
            p[ix['forras_hash']] = uj_sz[(st, jsz)]
            hash_db += 1
        fsor[i] = '\t'.join(p)
    eredeti = ford_sorok()
    if len(eredeti) != len(fsor) or any(x != y and x.split('\t')[:5] != y.split('\t')[:5] for x, y in zip(eredeti, fsor)):
        sys.exit('kulcs- vagy sorszám-eltérés a fordítási táblában; nem írom')
    with open(FORD, 'w', encoding='utf-8', newline='') as f:
        f.write('\n'.join(fsor))
    r = subprocess.run([sys.executable, os.path.join(GYOKER, 'eszkozok', 'bdb_jelolt', 'hu_illeszt.py'), '--ts', HU_ILLESZT_TS],
                       cwd=GYOKER, capture_output=True, text=True, encoding='utf-8')
    if r.returncode:
        sys.exit('hu_illeszt hiba:\n%s' % r.stderr[-2000:])
    print('magyar: %d sor (illesztett jelölő %d, árva írásjel %d, angolban jelölt, de a magyarban nem illeszthető %d); '
          '%d forras_hash' % (hu_db, hu_stat['illesztett'], hu_stat['arva'], hu_stat['en_jelolt_illesztetlen'], hash_db))
    meres()


if __name__ == '__main__':
    main()
