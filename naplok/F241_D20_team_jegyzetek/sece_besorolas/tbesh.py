"""Soronként: a Macula-alak Strong-számainak TBESH-lemmája egyezik-e a SECE-alakkal (mássalhangzókra)."""
import os, re, sys
sys.stdout.reconfigure(encoding='utf-8')
gy = sys.argv[1]
sys.path.insert(0, os.path.join(gy, 'eszkozok'))
import folt_szamlalo as fs
tb = {}
for l in open(os.path.join(gy, 'konkordancia/TBESH.txt'), encoding='utf-8'):
    f = l.rstrip('\n').split('\t')
    if len(f) > 6 and re.match(r'^H\d{4}', f[0]):
        tb.setdefault(f[0][:5], []).append((fs.massalhangzo(f[3]), f[6]))
r = [l.rstrip('\n').split('\t') for l in open(sys.argv[2], encoding='utf-8')]
r[0] += ['tbesh_masik_egyezik']
for x in r[1:]:
    hit = []
    for part in x[10].split('; '):
        m = re.match(r'H(\d+)', part)
        if m:
            k = 'H%04d' % int(m.group(1))
            for lem, gl in tb.get(k, []):
                if lem == x[6]: hit.append('%s=%s(%s)' % (k, lem, gl))
    x.append('; '.join(hit))
    if hit: print(x[0], x[1], x[6], x[7], hit)
open(sys.argv[2], 'w', encoding='utf-8').write('\n'.join('\t'.join(x) for x in r) + '\n')
