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

F241-KI23.9: a nyers TSV archívum lett. A kapu (`maradek`) a gondozott `adat/bdb_szakaszok.tsv` szövegét méri; az F240.L8
írási lánca (`--ir`) kivezetve: megáll, a javítás helyét megnevezve.

Futtatás a repó gyökeréből:
    python eszkozok/bdb_rokon_kieses.py              # mérés a gondozott szövegen és a fordításon
    python eszkozok/bdb_rokon_kieses.py --strong H8034
I/O: split('\\t') / '\\t'.join (csv modul nélkül); írás előtt sor-összevetés.
"""
import argparse
import collections
import difflib
import os
import re
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bdb_konyvketto_javit as KK  # noqa: E402

GYOKER = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FORRAS = os.path.join(GYOKER, 'konkordancia', 'BDB_teljes_unabridged.tsv')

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


def _hu_arva_helyek(hu):
    """A magyar nyelvnév-találatok, amelyek után árva írásjel áll."""
    return [m for m in hu_nevek(hu) + hu_nevek(hu, csak_arva=True) if ARVA_HU.match(hu[m.end():])]


def hu_arva(hu):
    """A magyar árva írásjelek (a kapuhoz): [(nyelvnév, részlet)]."""
    return [(m.group(0), hu[max(0, m.start() - 20):m.end() + 15]) for m in _hu_arva_helyek(hu)]


KIVETEL_UT = os.path.join('naplok', 'BEOLVASZTAS', 'bdb_pr', 'jel_kivetelek.tsv')
_NYELV_KOD = {'angol': 'angol', 'en': 'angol', 'magyar': 'magyar', 'hu': 'magyar'}


def kivetelek(gyoker=GYOKER):
    """[(strong, szakasz, nyelv, alak)] a név szerinti kivételek listájából (F241-KI23.9; az adatszál írja). Hiányzó fájl:
    nincs mentesség. Az `alak` a cella szövegének az a részlete, amelyben a jelzett nyelvnév áll; egy sor egy helyet ment."""
    ut = os.path.join(gyoker, KIVETEL_UT)
    if not os.path.exists(ut):
        return []
    with open(ut, encoding='utf-8', newline='') as f:
        s = [x.rstrip('\r') for x in f.read().split('\n') if x and not x.startswith('#')]
    if not s:
        return []
    fej = s[0].split('\t')
    ki = []
    for x in s[1:]:
        d = dict(zip(fej, x.split('\t')))
        ki.append((d['strong'], re.sub(r'^sz(?=\d)', '', d['szakasz']), _NYELV_KOD.get(d['nyelv'], d['nyelv']), d['alak']))
    return ki


def _mentesit(helyek, kiv):
    """A `kiv` sorai helyenként mentenek. `helyek`: [(strong, szakasz, nyelv, cellaszöveg, pozíció, tétel)]. -> (a mentesség
    nélkül maradt helyek, az egyetlen helyre sem illeszkedő kivételsorok)."""
    hasznalt, elavult = set(), []
    for strong, szakasz, nyelv, alak in kiv:
        for i, (st, sz, ny, szoveg, poz, _t) in enumerate(helyek):
            if i in hasznalt or (st, sz, ny) != (strong, szakasz, nyelv) or not alak:
                continue
            if any(m.start() <= poz < m.start() + len(alak) for m in re.finditer('(?=%s)' % re.escape(alak), szoveg)):
                hasznalt.add(i)
                break
        else:
            elavult.append((strong, szakasz, nyelv, alak))
    return [h for i, h in enumerate(helyek) if i not in hasznalt], elavult


def maradek(gyoker=GYOKER):
    """A kapu (ellenoriz.py 50. szabály) a teljes táblán: (angol, magyar) sértés-listák.
    Angol (a gondozott szöveg): a szakasz, amelynek jelölése nem fixpont (jelöletlen kiesés vagy árva írásjel a nyelvnév után).
    Magyar: a nem elavult BDB-sor, amelyben a nyelvnév után árva írásjel áll. A `kivetelek` helyei helyenként mentesek; a
    helyre nem illeszkedő (elavult) kivételsor maga is sértés."""
    helyek = []
    for strong, n, t in KK.gondozott_sorok(gyoker):
        for h in en_helyek(t):
            if h[3] in ('arva', 'glossza', 'hamis_jelolt'):
                helyek.append((strong, n, 'angol', t, h[0], (strong, h[3], 'sz%s: %s' % (n, t[max(0, h[0] - 25):h[1] + 20]))))
        for m in EN_TAPADT_JELOLT.finditer(t):
            helyek.append((strong, n, 'angol', t, m.start(),
                           (strong, 'hamis_jelolt', 'sz%s: %s' % (n, t[max(0, m.start() - 25):m.end() + 20]))))
    with open(os.path.join(gyoker, 'adat', 'forditasok.tsv'), encoding='utf-8', newline='') as f:
        sorok = f.read().split('\n')
    fej = next(s for s in sorok if s.startswith('szotar\t')).rstrip('\r').split('\t')
    ix = {n: i for i, n in enumerate(fej)}
    for s in sorok:
        if s.startswith('BDB\t'):
            p = s.rstrip('\r').split('\t')
            if p[ix['allapot']] != 'elavult':
                st, jsz, hu = p[ix['strong']], p[ix['jelentes_szam']], p[ix['forditas_hu']]
                for m in _hu_arva_helyek(hu):
                    helyek.append((st, re.sub(r'^sz(?=\d)', '', jsz), 'magyar', hu, m.start(),
                                   (st, jsz, hu[max(0, m.start() - 20):m.end() + 15])))
    marad, elavult = _mentesit(helyek, kivetelek(gyoker))
    en = [h[5] for h in marad if h[2] == 'angol']
    hu = [h[5] for h in marad if h[2] == 'magyar']
    for strong, szakasz, nyelv, alak in elavult:
        (hu if nyelv == 'magyar' else en).append((strong, 'elavult_kivetel', 'sz%s: a kivételsor nem illeszkedik: %s' % (szakasz, alak)))
    return en, hu


def tsv_sorok():
    with open(FORRAS, encoding='utf-8', newline='') as f:
        return f.read().split('\n')


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--strong', help='egy Strong helyei és a jelölt szöveg')
    ap.add_argument('--ir', action='store_true', help='kivezetve: megáll, a javítás helyét megnevezve')
    ap.add_argument('--sefaria', action='store_true', help='kivezetve az --ir ággal együtt')
    a = ap.parse_args()
    if a.ir:
        KK.ir_tiltas('bdb_rokon_kieses.py')
    if a.strong:
        s = strong_pad(a.strong)
        for st, n, t in KK.gondozott_sorok():
            if st == s:
                for x in en_helyek(t):
                    print('sz%s' % n, x[2:], t[max(0, x[0] - 30):x[1] + 40])
        return
    en, hu = maradek()
    print('jelöletlen vagy árva hely a gondozott szövegen: angol %d, magyar %d' % (len(en), len(hu)))
    for x in en[:40]:
        print('  EN', x)
    for x in hu[:40]:
        print('  HU', x)


if __name__ == '__main__':
    main()
