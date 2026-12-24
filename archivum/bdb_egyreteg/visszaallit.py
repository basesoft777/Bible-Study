#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ARCHÍV (F241-KI23.9): VISSZAÁLLÍTÁSI JAVASLAT (próba). Adatot nem ír; `--ir` nincs.

A közös napló ellentmondó (ellentmondas.tsv) és Sefaria által pontosan nem igazolt res_dalet cseréi, a nyers és az
új alakkal, az idézett vers szavaival és a verspróbával. Javaslat: `marad`, ha az új alak áll az idézett versben és a
régi nem; `reszleges`, ha csak a ד/ר betűk visszaállítása mellett a maradék külön igazolt; különben `nyers`. A döntés
a szerkesztőé. Kimenet: naplok/BEOLVASZTAS/bdb_pr/visszaallitas_javaslat.tsv.
"""
import collections
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ITT)
import vers_proba as V  # noqa: E402
import sefaria_tanu_meres as S  # noqa: E402

GAZDA = {('H1430', '4'), ('H1909', '2'), ('H2094', '6'), ('H5749', '2'), ('H4997', '3'), ('H1605', '3'),
         ('H0935', '22'), ('H4828', '2'), ('H4532', '2')}
SZO = re.compile('[\u0591-\u05bd\u05bf\u05c1-\u05c7\u05d0-\u05ea\u05f3]+')
betuk = lambda w: ''.join(c for c in w if 'א' <= c <= 'ת')
dr = lambda t: t.replace('ר', 'ד').translate(str.maketrans('פףם', 'ממם'))


def dalet_res(regi, uj):
    return (regi.count('ד') - uj.count('ד')) != 0 and \
        regi.count('ד') - uj.count('ד') == uj.count('ר') - regi.count('ר')


def reszleges(regi, uj):
    """Az `uj`, benne csak a ד/ר betűk a régire állítva; None, ha a szavak nem párosíthatók."""
    regiek = [betuk(w) for w in SZO.findall(regi)]
    ki, poz, valt = [], 0, False
    for m in SZO.finditer(uj):
        w = betuk(m[0])
        if not w or w in regiek:
            continue
        par = next((o for o in regiek if len(o) == len(w) and dr(o) == dr(w)), None)
        if par is None:
            continue
        betu, i = list(m[0]), 0
        for j, c in enumerate(betu):
            if 'א' <= c <= 'ת':
                if c in 'דר' and par[i] in 'דר' and c != par[i]:
                    betu[j], valt = par[i], True
                i += 1
        ki += [uj[poz:m.start()], ''.join(betu)]
        poz = m.end()
    return ''.join(ki) + uj[poz:] if valt else None


def main():
    v = V.Versek()
    n = V.Naplo(v)
    ck = S.Cikkek(os.environ['PARDES_TANU_BDB'])
    with open(os.path.join(V.GY, V.MAPPA, 'ellentmondas.tsv'), encoding='utf-8') as f:
        ellent = {x.split('\t')[0] for x in f.read().split('\n')[2:] if x}
    ki, stat = [], collections.Counter()
    for _i, r in n.cserek():
        res = ('res_dalet' in r['ok'].split('+') or dalet_res(r['regi'], r['uj'])) \
            and 'SEFARIA_BDB::' not in r['tanuk']
        if r['azon'] not in ellent and not res:
            continue
        st, sz = n.kulcs(r)
        ny = 'angol' if r['tabla'] == V.EN_UT else 'magyar'
        p = n.proba(r)
        javaslat, resz = 'marad' if p['eredmeny'] == 'uj' else 'nyers', ''
        if javaslat == 'nyers' and dalet_res(r['regi'], r['uj']):
            t = reszleges(r['regi'], r['uj'])
            if t and t != r['regi']:
                c, q = n.cella(r), int(r['pozicio'])
                elozo, utana = c[max(q - 200, 0):q], c[q + len(r['uj']):q + len(r['uj']) + 12]
                if S.itel(ck, st, elozo, r['regi'], t, utana)[1] or \
                        v.proba(st, n.idezett(r), r['regi'], t, elozo, utana)['eredmeny'] == 'uj':
                    javaslat, resz = 'reszleges', t
        miert = '+'.join(x for x, b in (('ellentmondo', r['azon'] in ellent), ('res_dalet', res)) if b)
        stat[(miert, ny, p['eredmeny'], javaslat)] += 1
        ki.append([r['azon'], ny, st, sz, r['ok'], miert, 'igen' if (st, sz.replace('sz', '')) in GAZDA else '',
                   r['regi'], r['uj'], resz, p['eredmeny'], V.idez(p['uj']), V.idez(p['regi']),
                   ' | '.join('%s: %s' % (h, v.szoveg(h)) for h in p['versek'] if h in v.vers), javaslat])
    V.tsv_ir('visszaallitas_javaslat.tsv', 'JAVASLAT, NEM VÉGREHAJTOTT (F241-KI23.9): az adattáblák nem változtak; a '
             'döntés a szerkesztőé. scope=naplo.tsv ellentmondó + res_dalet | forras=archivum/bdb_egyreteg/'
             'visszaallit.py, TAHOT_kivonat.tsv | ts=2026-12-23',
             ['azon', 'nyelv', 'strong', 'szakasz', 'ok', 'miert', 'gazda_listaja', 'nyers_alak', 'uj_alak',
              'reszleges_alak', 'proba', 'uj_vers_szavai', 'regi_vers_szavai', 'idezett_versek', 'javaslat'], ki)
    ossz = collections.Counter()
    for (miert, ny, _e, j), x in stat.items():
        ossz[(miert, ny, j)] += x
    for k, x in sorted(ossz.items()):
        print(k, x)
    print('sorok', len(ki), 'gazda listaja', sum(1 for s in ki if s[6]))
    for s in ki:
        if s[2] in ('H7872', 'H3346', 'H1446', 'H1928', 'H0766') or (s[2] == 'H8034' and s[3] in ('6', 'sz6')) or s[6]:
            print(' ', s[1], s[2], s[3], s[7][:30], '->', s[8][:30], s[10], s[14])
    return 0


if __name__ == '__main__':
    sys.exit(main())
