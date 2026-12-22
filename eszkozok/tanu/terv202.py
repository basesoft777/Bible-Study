"""A terv 202 soros szórend-halmazának reprodukálása és összevetése a kéttanús listával (241 KI22.9).

A terv (naplok/F241_EGYADAT_TERV_2026-12-22.md) mérésének módja: a futam betűváza (írásjelhatár nélkül) a
Sefaria teljes szócikkében csak fordított rendben áll, és a TAHOT a Strong-szám verseiben a fordítottat igazolja.
Kimenet: naplok/TANU_meres/szorend_202.tsv (Sefaria-szöveg nélkül, csak kulcs, saját alak és ok).

Futtatás: python eszkozok/tanu/terv202.py [--alap <commit>]
"""
import collections
import glob
import html
import json
import os
import re
import sys
import unicodedata

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [ITT, os.path.join(ITT, '..', 'olvaso_szerver'), os.path.join(ITT, '..')]

import bdb_sefaria_tanu  # noqa: E402
import tanu  # noqa: E402

KI = 'naplok/TANU_meres/szorend_202.tsv'
ALAP = 'cd1ebe1f3cc4efb070d1daac1771d1025a323bfc'
KULCS = ('strong', 'sorszam', 'bdb_id', 'szo_sorszam', 'elofordulas')
OSZLOPOK = ['halmaz', 'ok'] + list(KULCS) + ['mai_alak', 'proveniencia']

# a saját eszköz osztályai, a jelentés szavaival
MI_OK = {'mai_jo': 'a Sefaria a mai rendet (is) írja a szóhatáros próbában',
         'nincs_benne': 'a futam egyik rendben sem áll a Sefaria-futamokban (prefixum, rövidítés vagy írásjelhatár)',
         'irasjel': 'a futamon belül írásjel áll',
         'nem_merheto': 'a futam nem mérhető (egy szó vagy csak rövidítés)',
         'kihagyas': 'kihagyásjeles sor',
         'kettos': 'a Sefaria mindkét rendet írja',
         'nincs_szocikk': 'nincs Sefaria-szócikk a Strong-számhoz',
         'tobb_mas_rend': 'a Sefaria több más rendet ír',
         'biblia_cafol': 'a Macula a mai rendet igazolja',
         'biblia_nem_dont': 'a Macula szóhatáros próbája nem dönt',
         'akadaly_nem_idezett': 'az igazoló verset a szócikk nem idézi',
         'akadaly_kotojel': 'a javasolt alakban a maqqéf nem tartható meg',
         'akadaly_rovidites_jel': 'a rövidítésjel rossz oldalra kerülne'}
# a terv módszere miért nem vette be
TERV_OK = {'hossz': 'a terv módszere kihagyta (egy betűváz-szó vagy azonos fordítva)',
           'sef_mindketto': 'a terv módszere a teljes szócikkben mindkét rendet megtalálta',
           'sef_mai': 'a terv módszere a teljes szócikkben csak a mai rendet találta',
           'sef_egyik_sem': 'a terv módszere a teljes szócikkben egyik rendet sem találta',
           'mai': 'a terv módszerében a TAHOT a mai rendet igazolta',
           'nem': 'a terv módszerében a TAHOT nem döntött'}


def vaz_szavak(s):
    s = unicodedata.normalize('NFKD', s)
    s = ''.join(q for q in s if not unicodedata.combining(q)).replace('\u05be', ' ')
    return re.findall('[\u05d0-\u05ea]+', s)


def kulcs(s):
    return tuple(s[k] for k in KULCS) + (s.get('forras_alak', s.get('mai_alak')),)


def terv_itelet(alap, cache):
    """A terv mérése soronként: kulcs → 'tanu' (a 202) vagy a kimaradás oka."""
    szocikk = {}
    for p in glob.glob(os.path.join(cache, '*.json')):
        with open(p, encoding='utf-8') as f:
            j = json.load(f)
        if isinstance(j, list):
            for e in j:
                if e.get('parent_lexicon') == 'BDB Dictionary':
                    szocikk.setdefault(e['rid'], e)
    strongok = collections.defaultdict(list)
    for r, e in szocikk.items():
        for n in e.get('strong_numbers') or []:
            m = re.match(r'\d+', str(n))
            if m:
                strongok['H%04d' % int(m.group(0))].append(r)
    versek = collections.defaultdict(list)
    for sor in open('konkordancia/TAHOT_kivonat.tsv', encoding='utf-8'):
        r = sor.rstrip('\r\n').split('\t')
        if len(r) > 2 and not r[0].startswith('#'):
            versek[r[0]] += vaz_szavak(r[2])
    vers_szoveg = {k: ' ' + ' '.join(v) + ' ' for k, v in versek.items()}
    hivatkozott = collections.defaultdict(set)
    for r in tanu.tsv_szoveg(tanu.szoveg_git(alap, 'adat/bdb_vers_jelentes.tsv')):
        hivatkozott[r['strong']].add(r['mt_vers'])
    cikk_szoveg = {r: ' ' + ' '.join(vaz_szavak(html.unescape(re.sub('<[^>]+>', ' ', json.dumps(
        e.get('content'), ensure_ascii=False))))) + ' ' for r, e in szocikk.items()}
    jeloltek = [s for s in tanu.tsv_szoveg(tanu.szoveg_git(alap, tanu.JELOLT))
                if s['hiba'] == 'heber_sorrend' and s['allapot'] == 'jelolt_marad']
    ki = {}
    for s in jeloltek:
        sz = vaz_szavak(s['forras_alak'])
        if len(sz) < 2 or sz == sz[::-1]:
            ki[kulcs(s)] = 'hossz'
            continue
        a, b = ' ' + ' '.join(sz) + ' ', ' ' + ' '.join(sz[::-1]) + ' '
        cikkek = strongok.get(s['strong'], [])
        sa = any(a in cikk_szoveg[x] for x in cikkek)
        sb = any(b in cikk_szoveg[x] for x in cikkek)
        if not (sb and not sa):
            ki[kulcs(s)] = 'sef_mindketto' if sa and sb else 'sef_mai' if sa else 'sef_egyik_sem'
            continue
        t = [vers_szoveg.get(v, '') for v in hivatkozott[s['strong']]]
        ta, tb = any(a in x for x in t), any(b in x for x in t)
        ki[kulcs(s)] = 'tanu' if tb and not ta else 'mai' if ta and not tb else 'nem'
    return ki, jeloltek


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    alap = argv[argv.index('--alap') + 1] if '--alap' in argv else ALAP
    terv, jeloltek = terv_itelet(alap, tanu.CACHE)
    sor = {kulcs(s): s for s in jeloltek}
    sef = tanu.sefaria_betolt(tanu.CACHE)
    sorrend, biblia = tanu.Sorrend(), tanu.Biblia()
    lista, _ = tanu.szorend(alap, sef=sef, sorrend=sorrend, jeloltek=jeloltek, bib=biblia)
    beirhato = [s for s in lista if s['beirhato'] == 'igen']
    mi = {kulcs(s) for s in beirhato}
    if len(mi) != len(beirhato):
        raise SystemExit('a kulcs nem egyedi a beírható sorokon: %d sor, %d kulcs' % (len(beirhato), len(mi)))
    t202 = {k for k, v in terv.items() if v == 'tanu'}

    def mi_ok(k):
        _, szaml = tanu.szorend(alap, sef=sef, sorrend=sorrend, jeloltek=[sor[k]], bib=biblia)
        for nev in ('akadaly_nem_idezett', 'akadaly_kotojel', 'akadaly_rovidites_jel', 'biblia_cafol', 'biblia_nem_dont'):
            if szaml[nev]:
                return MI_OK[nev]
        (nev,) = [n for n in szaml if szaml[n]]
        return MI_OK[nev]

    sorok = []
    for k in sor:
        if k in mi and k in t202:
            halmaz, ok = 'kozos', '-'
        elif k in t202:
            halmaz, ok = 'kiesett', mi_ok(k)
        elif k in mi:
            halmaz, ok = 'uj', TERV_OK[terv[k]]
        else:
            continue
        s = sor[k]
        sorok.append(dict({x: s[x] for x in KULCS}, halmaz=halmaz, ok=ok, mai_alak=s['forras_alak'],
                          proveniencia='scope=%s | forras=eszkozok/tanu/terv202.py (alap=%s) | ts=%s'
                          % (s['strong'], alap[:9], tanu.TS)))
    sorok.sort(key=lambda r: (r['halmaz'], r['ok'], r['strong'], int(r['sorszam']), int(r['szo_sorszam'] or 0)))
    szam = collections.Counter(r['halmaz'] for r in sorok)
    terv_mas = collections.Counter(terv.values())
    fej = ['# F241 KI22.9 — a terv 202 soros szórend-halmaza és a kéttanús lista összevetése.',
           '# terv módszere: igazol=%d, a mai rendet=%d, nem dönt=%d; kéttanús beírható=%d; közös=%d, kiesett=%d, új=%d'
           % (len(t202), terv_mas['mai'], terv_mas['nem'], len(mi), szam['kozos'], szam['kiesett'], szam['uj']),
           '\t'.join(OSZLOPOK)]
    for r in sorok:
        if any('\t' in r[o] or '\n' in r[o] for o in OSZLOPOK):
            raise SystemExit('tabulátor vagy sortörés a mezőben: %s' % r['strong'])
    with open(KI, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(fej + ['\t'.join(r[o] for o in OSZLOPOK) for r in sorok]) + '\n')
    print(fej[1][2:])
    for (halmaz, ok), n in sorted(collections.Counter((r['halmaz'], r['ok']) for r in sorok).items()):
        print('%s\t%d\t%s' % (halmaz, n, ok))
    return 0


if __name__ == '__main__':
    sys.exit(main())
