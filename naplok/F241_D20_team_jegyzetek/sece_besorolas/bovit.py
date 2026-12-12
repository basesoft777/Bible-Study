"""A jellemzőtábla bővítése a Macula-Strongok angol glosszájával (adat/glosszak_heber_hu.tsv)."""
import sys, re
sys.stdout.reconfigure(encoding='utf-8')
gl = {}
for l in open(sys.argv[1], encoding='utf-8'):
    f = l.rstrip('\n').split('\t')
    if len(f) > 4 and f[0].startswith('H') and f[0] != 'strong':
        gl.setdefault(f[0], [])
        if f[4] and f[4] not in gl[f[0]]: gl[f[0]].append(f[4])
def g(stc):
    out = []
    for part in stc.split('; '):
        s = part.split('×')[0]
        m = re.match(r'H(\d+)', s)
        if m:
            k = 'H%04d' % int(m.group(1))
            out.append(k + '=' + '/'.join(gl.get(k, ['?']))[:60])
    return ' | '.join(out)
r = [l.rstrip('\n').split('\t') for l in open(sys.argv[2], encoding='utf-8')]
r[0] += ['masik_strong_gl', 'sece_strong_gl']
for x in r[1:]:
    x += [g(x[10]), g(x[14])]
open(sys.argv[2], 'w', encoding='utf-8').write('\n'.join('\t'.join(x) for x in r) + '\n')
