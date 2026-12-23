#!/usr/bin/env python
"""ARCHÍV, egyszeri migráció (F241-BDB1, 2026-12-22): a rövidítés utáni rafés szó maqqéfje („כּ׳בַּֿד” → „כּ׳־בַּד”).

A `beolvaszt_2.py` tanúja a bal tagot is kérte, a rövidítésnél az üres; itt a legalább kétbetűs, létező jobb tag a tanú. `[--ir]`"""
import hashlib
import re
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
sys.path.insert(0, __file__.replace('\\', '/').rsplit('/', 1)[0])
import beolvaszt_2 as B2  # noqa: E402

RX = re.compile('(?<=[א-ת\u05b0-\u05bd\u05c1\u05c2]׳)([א-ת][\u05b0-\u05bd\u05c1\u05c2]*)\u05bf([א-ת\ufb1d-\ufb4f\u0591-\u05c7]*)')


def main():
    szo = B2.tahot()[0]
    minta = []

    def csere(m):
        if len(B2.vaz(m.group(0))) < 2 or B2.vaz(m.group(0)) not in szo:
            return m.group(0)
        minta.append(m.group(0))
        return '־' + m.group(1) + m.group(2)
    en, hu = B2.olvas(B2.EN_UT), B2.olvas(B2.HU_UT)
    e = {c: i for i, c in enumerate(en[2].split('\t'))}
    h = {c: i for i, c in enumerate(hu[1].split('\t'))}
    sha = lambda m, t: hashlib.sha1(' '.join(x for x in (m[e['jel']], t) if x).encode('utf-8')).hexdigest()
    cs, n_en, n_hu = {}, 0, 0
    for n, s in enumerate(en[3:], 3):
        m = s.split('\t')
        if not s:
            continue
        t = RX.sub(csere, m[e['szoveg']])
        if t != m[e['szoveg']]:
            cs[sha(m, m[e['szoveg']])] = sha(m, t)
            m[e['szoveg']] = t
            o = set() if m[e['eredet']] == 'nyers' else set(m[e['eredet']].split(':', 1)[1].split(','))
            m[e['eredet']] = 'javitott:' + ','.join(sorted(o | {'maqqef'}))
            en[n] = '\t'.join(m)
            n_en += 1
    print('angol sor', n_en, minta)
    for n, s in enumerate(hu[2:], 2):
        m = s.split('\t')
        if s and m[h['szotar']] == 'BDB':
            t, u = RX.sub(csere, m[h['forditas_hu']]), cs.get(m[h['forras_hash']], m[h['forras_hash']])
            if (t, u) != (m[h['forditas_hu']], m[h['forras_hash']]):
                m[h['forditas_hu']], m[h['forras_hash']] = t, u
                hu[n] = '\t'.join(m)
                n_hu += 1
    print('magyar sor', n_hu)
    if '--ir' in sys.argv:
        for ut, t in ((B2.EN_UT, en), (B2.HU_UT, hu)):
            with open(ut, 'w', encoding='utf-8', newline='\n') as f:
                f.write('\n'.join(t))


if __name__ == '__main__':
    main()
