#!/usr/bin/env python3
"""osszevet.py — a BDB olvasó által látott szövegének (angol és magyar szakaszok) összevetése egy alap-commit és a mai
munkafa között; a romlás-jelölteket tételesen írja ki (F241-KI23.9).

A k/b0/d1/d2/hiv/tah/oka.py egyszeri szkriptek logikája (disp, hivj, b78, runs/mss, refs/jo), paraméterezve.

    python3 naplok/BEOLVASZTAS/bdb_pr/megjelenites/osszevet.py --alap 80cb0dd9f --ki MAPPA

A Sefaria-archívum útja: PARDES_TANU_BDB. Kimenet a --ki mappában: heber.tsv, hivatkozas.tsv, jel.tsv (és az alap
javítótáblájának gyorsítótára: alap_bdb_forras_javitas.tsv).
"""
import argparse
import collections
import glob
import html
import importlib.util
import json
import os
import re
import subprocess
import sys
import unicodedata

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
GY = os.path.abspath(os.path.join(ITT, '..', '..', '..', '..'))
B = os.path.join(GY, 'naplok', 'BEOLVASZTAS', 'bdb_pr')


def hiba(uzenet):
    sys.exit('HIBA: ' + uzenet)


def nfd(s):
    return unicodedata.normalize('NFD', s)


def sorok_dict(szoveg):
    s = [x.rstrip('\r') for x in szoveg.split('\n') if x and not x.startswith('#')]
    if not s:
        return []
    f = s[0].split('\t')
    return [dict(zip(f, x.split('\t'))) for x in s[1:]]


def olvas(ut):
    with open(ut, encoding='utf-8-sig', newline='') as f:
        return f.read()


def git_show(ref, ut):
    r = subprocess.run(['git', '-C', GY, 'show', '%s:%s' % (ref, ut)], capture_output=True)
    if r.returncode:
        hiba('git show %s:%s: %s' % (ref, ut, r.stderr.decode('utf-8', 'replace').strip()))
    return r.stdout.decode('utf-8-sig')


def tabla(ref, nev):
    """Az `adat/<nev>.tsv` sorai: `ref` commitból, vagy (ref=None) a munkafából."""
    ut = 'adat/%s.tsv' % nev
    s = sorok_dict(git_show(ref, ut) if ref else olvas(os.path.join(GY, ut)))
    if not s:
        hiba('üres tábla: %s (%s)' % (ut, ref or 'munkafa'))
    return s


def en_tabla(ref):
    return {(r['strong'], r['sorszam']): r for r in tabla(ref, 'bdb_szakaszok')}


def huv_tabla(ref):
    return {(r['strong'], r['sorszam']): r['szoveg_hu'] for r in tabla(ref, 'bdb_szakasz_hu')}


def b78(ref):
    d = collections.defaultdict(list)
    for r in tabla(ref, 'szotar_hu_javitas'):
        if r['szotar'] == 'BDB':
            d[r['strong'], r['kulcs']].append((r['hibas_alak'], r['javitott_alak']))
    if not d:
        hiba('0 BDB sor a szotar_hu_javitas táblában (%s)' % (ref or 'munkafa'))
    return d


def nyers_angol(r):
    return ' '.join(y for y in (r['jel'], r['szoveg']) if y)


# ---------------------------------------------------------------- héber futamok (b0.py)
VEG = str.maketrans('ךםןףץ', 'כמנפצ')


def mss_poz(s):
    """Mássalhangzó + geres, szóköz/maqqéf ki; más jel -> | . Vissza: (alak, NFD-szöveg, pozíciók az NFD-szövegben)."""
    n = nfd(s)
    o, ix = [], []
    for i, c in enumerate(n):
        if 'א' <= c <= 'ת':
            x = c.translate(VEG)
        elif c == '׳':
            x = '׳'
        elif c in '\'’':
            x = '|'
        elif c in ' ־\u200e\u200f' or '\u0591' <= c <= '\u05c7':
            continue
        else:
            x = '|'
        if x == '|' and o and o[-1] == '|':
            continue
        o.append(x)
        ix.append(i)
    return ''.join(o), n, ix


def mss(s):
    return mss_poz(s)[0]


def runs(s):
    return [x for x in mss(s).split('|') if len(x.replace('׳', '')) >= 2]


def kornyezet(szoveg, futam, r=40):
    alak, n, ix = mss_poz(szoveg)
    for m in re.finditer(r'[^|]+', alak):
        if m.group() == futam:
            return n[max(0, ix[m.start()] - r):ix[m.end() - 1] + r]
    return ''


# ---------------------------------------------------------------- tanúk
CIMKE = re.compile(r'<[^>]*>')


def szovegek(o):
    if isinstance(o, str):
        yield o
    elif isinstance(o, dict):
        for v in o.values():
            yield from szovegek(v)
    elif isinstance(o, list):
        for v in o:
            yield from szovegek(v)


def sefaria():
    mappa = os.environ.get('PARDES_TANU_BDB')
    if not mappa or not os.path.isdir(mappa):
        hiba('hiányzik a Sefaria-archívum (PARDES_TANU_BDB=%r)' % mappa)
    fajlok = sorted(glob.glob(os.path.join(mappa, '*.json')))
    ki, elemek = [], 0
    for f in fajlok:
        with open(f, encoding='utf-8') as g:
            v = json.load(g)
        for e in v:
            if not str(e.get('parent_lexicon', '')).startswith('BDB'):
                continue
            elemek += 1
            for s in szovegek([e.get('headword', ''), e.get('content', {})]):
                m = mss(html.unescape(CIMKE.sub('', s)))
                if m:
                    ki.append(m)
    if not elemek or not ki:
        hiba('a Sefaria-archívumban 0 BDB-szócikk: %s (%d fájl)' % (mappa, len(fajlok)))
    print('Sefaria: %d fájl, %d BDB-szócikk' % (len(fajlok), elemek))
    return '|'.join(ki)


def tahot():
    """(vers -> [(Strong-mező, ragozott alak)])."""
    d = collections.defaultdict(list)
    sorok = olvas(os.path.join(GY, 'konkordancia', 'TAHOT_kivonat.tsv')).split('\n')
    f = sorok[0].rstrip('\r').split('\t')
    i, j, k = f.index('Igehely'), f.index('Strong-szám'), f.index('Ragozott alak')
    for l in sorok[1:]:
        x = l.rstrip('\r').split('\t')
        if len(x) > k:
            d[x[i]].append((x[j], x[k]))
    if not d:
        hiba('0 TAHOT-vers')
    return d


# ---------------------------------------------------------------- hivatkozások (hiv.py)
EN = ('Gen 1Móz Exod 2Móz Exo 2Móz Lev 3Móz Num 4Móz Deut 5Móz Deu 5Móz Josh Józs Judg Bír Ruth Ruth 1Sam 1Sám '
      '2Sam 2Sám 1Kin 1Kir 2Kin 2Kir 1Chr 1Krón 2Chr 2Krón 1Chron 1Krón 2Chron 2Krón Ezra Ezsd Neh Neh Esth Eszt '
      'Est Eszt Job Jób Psa Zsolt Prov Péld Eccl Préd Song Én Isa Ézs Jer Jer Lam JSir Ezek Ez Dan Dán Hos Hós '
      'Joel Jóel Amos Ámós Obad Abd Jonah Jón Mic Mik Nah Náh Hab Hab Zeph Sof Hag Hag Zech Zak Mal Mal').split()
E = dict(zip(EN[::2], EN[1::2]))
E.update({'Psalm': 'Zsolt', 'Psalms': 'Zsolt', 'Isaiah': 'Ézs', 'Ezekiel': 'Ez', 'Esther': 'Eszt',
          'Genesis': '1Móz', 'Exodus': '2Móz', 'Leviticus': '3Móz', 'Numbers': '4Móz', 'Deuteronomy': '5Móz',
          'Joshua': 'Józs', 'Judges': 'Bír', '1Samuel': '1Sám', '2Samuel': '2Sám', '1Kings': '1Kir',
          '2Kings': '2Kir', '1Ki': '1Kir', '2Ki': '2Kir', '1Chronicles': '1Krón', '2Chronicles': '2Krón',
          'Proverbs': 'Péld', 'Jeremiah': 'Jer', 'Hosea': 'Hós', 'Zechariah': 'Zak', 'Ecclesiastes': 'Préd',
          'Daniel': 'Dán', 'Micah': 'Mik', 'Nehemiah': 'Neh', 'Malachi': 'Mal'})
P = re.compile(r'(?:([1-5]?\s?[A-Za-zÁÉÍÓÖŐÚÜŰáéíóöőúüű]{1,14})\s+)?(\d+):(\d+)')


class Hivatkozas:
    def __init__(self, versek):
        self.V = {v: set(re.findall(r'H\d{4}', ' '.join(x[0] for x in ws))) for v, ws in versek.items()}
        self.K = {k.split(' ')[0] for k in self.V}
        r = [x.rstrip('\r').split('\t')
             for x in olvas(os.path.join(GY, 'konkordancia', 'Karoli_versmegfeleltetes.tsv')).split('\n')
             if x and not x.startswith('#')]
        f = r[0]
        a = f.index('igehely') if 'igehely' in f else 0
        b = f.index('igehely_mt')
        self.MT = collections.defaultdict(set)
        for x in r[1:]:
            self.MT[x[b] or x[a]].add(x[a])
        if not self.MT:
            hiba('üres versmegfeleltetés')

    def refs(self, t):
        k, o = None, []
        for m in P.finditer(t):
            g = m.group(1)
            if g:
                g = g.replace(' ', '')
                g = E.get(g, g)
                if g in self.K:
                    k = g
            o.append((k, m.group(2) + ':' + m.group(3)))
        return collections.Counter(o)

    def jo(self, st, q):
        h = '%s %s' % q if q[0] else ''
        return any(st in self.V.get(z, ()) for z in {h} | self.MT.get(h, set()))


def ref_str(q):
    return '%s %s' % (q[0] or '?', q[1])


# ---------------------------------------------------------------- megjelenítés (d1.py)
def megjelenites(alap, ki_mappa):
    """[(nyelv, strong, szakasz, régi megjelenítés, mai szöveg)]."""
    sp = importlib.util.spec_from_file_location('arch', os.path.join(GY, 'archivum', 'bdb_egyreteg', 'bdb_rovidites.py'))
    M = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(M)
    javitas_szoveg = git_show(alap, 'adat/bdb_forras_javitas.tsv')
    M.JAVITAS_UT = os.path.join(ki_mappa, 'alap_bdb_forras_javitas.tsv')
    with open(M.JAVITAS_UT, 'w', encoding='utf-8', newline='') as f:
        f.write(javitas_szoveg)
    M.betolt_javitasok()
    for nev, t in (('heber_sorrend', M.sorrend_javitasok()), ('atiras', M.atiras_javitasok()),
                   ('zarojel', M.zarojel_javitasok()), ('pe_mem/res_dalet', M.betu_javitasok())):
        if not t:
            hiba('0 betöltött javítósor: %s' % nev)

    def disp(t, st, magyar):
        t = M.betu_javit(M.atiras_javit(M.zarojel_javit(M.betu_javit(M._sorrend_csere(t, st), st), st), st,
                                        magyar=magyar), st)
        return M.heber_sorrend_javit(t, st)

    hiv = collections.defaultdict(list)
    for r in sorok_dict(javitas_szoveg):
        if r['hiba'] == 'hivatkozas' and r['allapot'] == 'javitva':
            hiv[r['strong']].append((r['sorszam'], int(r['elofordulas']), r['forras_alak'], r['javitott_alak']))
    if not hiv:
        hiba('0 betöltött javítósor: hivatkozas')

    en_g, en_h = en_tabla(alap), en_tabla(None)
    huv_g, huv_h = huv_tabla(alap), huv_tabla(None)
    b0_, b1_ = b78(alap), b78(None)
    st_ = collections.defaultdict(list)
    for k in en_g:
        st_[k[0]].append(k[1])

    def hivj(st):
        dar, hat, p = [], [], 0
        for sz in st_[st]:
            t = nyers_angol(en_g[st, sz])
            if not t:
                continue
            if dar:
                p += 1
            hat.append((p, p + len(t), sz))
            dar.append(t)
            p += len(t)
        v = ' '.join(dar)
        cs = collections.defaultdict(list)
        kih = 0
        for sz, h, a, b in hiv.get(st, []):
            poz = [m.start() for m in re.finditer(r'(?<!\S)' + re.escape(a) + r'(?!\S)', v)]
            if h < 1 or h > len(poz):
                kih += 1
                continue
            o = poz[h - 1]
            s = next(((x, s) for x, y, s in hat if x <= o < y), None)
            if not s or s[1] != sz:
                kih += 1
                continue
            cs[sz].append((o - s[0], a, b))
        ki = {}
        for (x, y, sz), t in zip(hat, dar):
            for o, a, b in sorted(cs.get(sz, []), reverse=True):
                t = t[:o] + b + t[o + len(a):]
            ki[sz] = t
        return ki, kih

    ki, kh, hianyzik = [], 0, 0
    for st in st_:
        e, q = hivj(st)
        kh += q
        for sz in st_[st]:
            if sz in e:
                r = en_h.get((st, sz))
                hianyzik += r is None
                ki.append(('en', st, sz, disp(e[sz], st, False), nyers_angol(r) if r else ''))
    nem = collections.Counter()

    def jv(t, l, n):
        for a, b in l:
            if t.count(a) == 1:
                t = t.replace(a, b)
            else:
                nem[n, t.count(a)] += 1
        return t

    for (st, sz), t in huv_g.items():
        o = jv(t, b0_.get((st, sz), []), 'régi')
        u = huv_h.get((st, sz))
        hianyzik += u is None
        ki.append(('hu', st, sz, disp(o, st, True), jv(u or '', b1_.get((st, sz), []), 'új')))
    print('hivatkozás-javítósor: %d, kihagyott: %d; b78 nem illett: %s; a mai táblából hiányzó cella: %d'
          % (sum(map(len, hiv.values())), kh, dict(nem), hianyzik))
    return ki


def tsv_ir(ut, fej, sorok):
    with open(ut, 'w', encoding='utf-8', newline='') as f:
        for s in [fej] + sorok:
            f.write('\t'.join(re.sub(r'[\t\r\n]+', ' ', str(x)) for x in s) + '\n')


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--alap', required=True, help='alap-commit (pl. 80cb0dd9f)')
    ap.add_argument('--ki', required=True, help='kimeneti mappa')
    a = ap.parse_args()
    ki_mappa = os.path.abspath(a.ki)
    os.makedirs(ki_mappa, exist_ok=True)

    SE = sefaria()
    versek = tahot()
    TB = '|'.join(''.join(mss(w[1]).replace('|', '') for w in ws) for ws in versek.values())
    if not TB.replace('|', ''):
        hiba('a TAHOT-versekben nincs héber szöveg')
    print('TAHOT: %d vers' % len(versek))
    H = Hivatkozas(versek)
    cellak = megjelenites(a.alap, ki_mappa)
    if not cellak:
        hiba('0 vizsgált cella')

    memo = {}

    def tanu(x):
        if x not in memo:
            memo[x] = '+'.join(n for n, t in (('Sefaria', SE), ('TAHOT', TB)) if x in t)
        return memo[x]

    bes = [x.rstrip('\r').split('\t') for x in olvas(os.path.join(B, 'javitotabla_besorolas.tsv')).split('\n')
           if x and not x.startswith('#')][1:]
    if not bes:
        hiba('üres javitotabla_besorolas.tsv')
    bes_st = collections.defaultdict(list)
    for x in bes:
        bes_st[x[0]].append(x)

    vizsgalt, elter = collections.Counter(), collections.Counter()
    heber, hivk, jel = [], [], []
    jav, rom = collections.Counter(), collections.Counter()
    for n, st, sz, x, y in cellak:
        vizsgalt[n] += 1
        azonos = nfd(x) == nfd(y)
        elter[n] += not azonos
        if not azonos:
            ca, cb = collections.Counter(runs(x)), collections.Counter(runs(y))
            kj = [f for f in (ca - cb).elements() if tanu(f)]
            uj = [f for f in (cb - ca).elements() if not tanu(f)]
            if kj and uj:
                heber.append((n, st, sz, ' ‖ '.join(kj), ' ‖ '.join(uj), ' ‖ '.join(tanu(f) for f in kj),
                              ' ‖ '.join('nincs' for _ in uj), ' ‖ '.join(kornyezet(x, f) for f in kj),
                              ' ‖ '.join(kornyezet(y, f) for f in uj)))
            if x.count('[…]') != y.count('[…]'):
                jel.append((n, st, sz, x.count('[…]'), y.count('[…]')))
        A, C = H.refs(x), H.refs(y)
        if A == C:
            continue
        ra = [q for q in (A - C).elements() if H.jo(st, q)]
        rb = [q for q in (C - A).elements() if H.jo(st, q)]
        if len(rb) > len(ra):
            jav[n, 'cella'] += 1
            jav[n, 'hely'] += len(rb) - len(ra)
        if ra:                                    # minden eltűnt jó hivatkozás, a cella javuló helyeitől függetlenül
            rom[n, 'cella'] += len(ra) > len(rb)
            rom[n, 'hely'] += max(0, len(ra) - len(rb))
            illo = []
            for r in bes_st.get(st, []):
                if r not in illo and any(q[1] in r[3] and (q[0] in r[3] or q[1] not in r[2]) for q in ra):
                    illo.append(r)
            hivk.append((n, st, sz, '; '.join(map(ref_str, ra)), '; '.join(map(ref_str, (C - A).elements())),
                         '%+d' % (len(rb) - len(ra)), ' ‖ '.join(r[5] for r in illo) or 'nincs sor', ' ‖ '.join(r[6] for r in illo)))

    tsv_ir(os.path.join(ki_mappa, 'heber.tsv'),
           ('nyelv', 'strong', 'szakasz', 'eltunt_alak', 'uj_alak', 'eltunt_tanu', 'uj_tanu', 'regi_kornyezet',
            'uj_kornyezet'), heber)
    tsv_ir(os.path.join(ki_mappa, 'hivatkozas.tsv'),
           ('nyelv', 'strong', 'szakasz', 'eltunt_jo_hivatkozasok', 'uj_hivatkozasok', 'netto', 'besorolas', 'indok'), hivk)
    tsv_ir(os.path.join(ki_mappa, 'jel.tsv'), ('nyelv', 'strong', 'szakasz', 'regi_db', 'uj_db'), jel)

    def bontas(sorok):
        return ', '.join('%s %d' % (n, sum(s[0] == n for s in sorok)) for n in ('en', 'hu'))

    print('vizsgált cella: %d (%s)' % (len(cellak), dict(vizsgalt)))
    print('eltérő cella: en %d, hu %d' % (elter['en'], elter['hu']))
    print('heber.tsv: %d sor (%s)' % (len(heber), bontas(heber)))
    print('hivatkozas.tsv: %d sor (%s); romló hely: en %d, hu %d; besorolás nélkül: %d'
          % (len(hivk), bontas(hivk), rom['en', 'hely'], rom['hu', 'hely'], sum(s[6] == 'nincs sor' for s in hivk)))
    print('jel.tsv: %d sor (%s); ebből több ma: %d' % (len(jel), bontas(jel), sum(s[4] > s[3] for s in jel)))
    print('javuló hivatkozás: en %d hely (%d cella), hu %d hely (%d cella)'
          % (jav['en', 'hely'], jav['en', 'cella'], jav['hu', 'hely'], jav['hu', 'cella']))


if __name__ == '__main__':
    main()
