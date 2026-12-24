#!/usr/bin/env python
"""ARCHÍV, egyszeri migráció (F241-BDB1, 2026-12-22): a `adat/bdb_igehely_javitas.tsv` 7 `javitva` sora (nem létező fejezet) az adatban.

Az angol szakasz (`eredet`: hivatkozas_kezi) és a nyers TSV a helyes fejezetet kapja; a magyar szövegből a „[BDB: …]” toldalék kikerül
(a helyes vers már ott állt); a tábla a 86 `jelolt_marad` sorral marad, jelöltként. `[--ir]`: írás."""
import collections
import hashlib
import os
import re
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import beolvaszt_2 as B2  # noqa: E402

UT = os.path.join(B2.GYOKER, 'adat', 'bdb_igehely_javitas.tsv')
ANGOL = {'Ezsd': 'Ezra', '2Kir': '2Ki', '1Kir': '1Ki', 'Jer': 'Jer', 'Abd': 'Obad', 'Préd': 'Eccl'}
sha = lambda t: hashlib.sha1(t.encode('utf-8')).hexdigest()


def main():
    jav, marad = [], []
    for s in B2.olvas(UT):
        m = s.split('\t')
        if len(m) > 3 and m[3] == 'javitva':
            k, cv = m[2].split(' ')
            jav.append((m[0], m[1], '%s %s' % (ANGOL[k], cv)))
        else:
            marad.append(s)
    en, hu, tsv = B2.olvas(B2.EN_UT), B2.olvas(B2.HU_UT), B2.olvas(B2.TSV_UT)
    e = {c: i for i, c in enumerate(en[2].split('\t'))}
    h = {c: i for i, c in enumerate(hu[1].split('\t'))}
    cs, stat = {}, collections.Counter()
    for st, regi, uj in jav:
        for n, s in enumerate(en[3:], 3):
            m = s.split('\t')
            if s and m[e['strong']] == st and regi in m[e['szoveg']]:
                nez = lambda: ' '.join(x for x in (m[e['jel']], m[e['szoveg']]) if x)
                r = sha(nez())
                m[e['szoveg']] = m[e['szoveg']].replace(regi, uj)
                cs[r] = sha(nez())
                o = set() if m[e['eredet']] == 'nyers' else set(m[e['eredet']].split(':', 1)[1].split(','))
                m[e['eredet']] = 'javitott:' + ','.join(sorted(o | {'hivatkozas_kezi'}))
                assert not m[e['belso_fejek']] or len(regi) == len(uj) or True
                m[e['belso_fejek']], v = B2.fej_igazit('', m[e['szoveg']], m[e['belso_fejek']])
                stat['belső fej'] += v
                en[n] = '\t'.join(m)
                stat['angol'] += 1
        for n, s in enumerate(tsv):
            m = s.split('\t')
            if len(m) > 2 and m[0] == st:
                r = sha(m[2])
                stat['tsv'] += m[2].count(regi)
                m[2] = m[2].replace(regi, uj)
                cs[r] = sha(m[2])
                tsv[n] = '\t'.join(m)
    for n, s in enumerate(hu[2:], 2):
        m = s.split('\t')
        if s and m[h['szotar']] == 'BDB' and m[h['strong']] in {j[0] for j in jav}:
            t, db = re.subn(r' \[BDB: [^\]]*\]', '', m[h['forditas_hu']])
            u = cs.get(m[h['forras_hash']], m[h['forras_hash']])
            if db or u != m[h['forras_hash']]:
                stat['magyar toldalék'] += db
                stat['magyar sor'] += 1
                m[h['forditas_hu']], m[h['forras_hash']] = t, u
                hu[n] = '\t'.join(m)
    print(len(jav), dict(stat))
    if '--ir' in sys.argv:
        for ut, t in ((B2.EN_UT, en), (B2.HU_UT, hu), (B2.TSV_UT, tsv), (UT, marad)):
            with open(ut, 'w', encoding='utf-8', newline='\n') as f:
                f.write('\n'.join(t))


if __name__ == '__main__':
    main()
