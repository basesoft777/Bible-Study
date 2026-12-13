"""A SECE-HEBER-BETUCSERE 338 jelöltjének jellemzőtáblája (csak olvas): Macula-tanúk mindkét alakra, a SECE G-jelentés."""
import collections, os, re, sys, datetime
sys.stdout.reconfigure(encoding='utf-8')
gy = sys.argv[1]
sys.path.insert(0, os.path.join(gy, 'eszkozok'))
import folt_szamlalo as fs
import lxx_strong_javitas as LXJ
jel = [j for j, ok in fs.sece_betucsere_jeloltek(gy) if ok is None]
kd = os.path.join(gy, 'konkordancia')
par_gl = collections.defaultdict(collections.Counter)   # (g, l) -> gloss
par_ref = collections.defaultdict(list)
par_st = collections.defaultdict(collections.Counter)
l_gl = collections.defaultdict(collections.Counter)
l_st = collections.defaultdict(collections.Counter)
l_g = collections.defaultdict(collections.Counter)
l_n = collections.Counter()
for r, g, _ in LXJ.macula_tokenek(kd, LXJ.javitasok(gy)):
    l = fs.massalhangzo(r['lemma'])
    gl = r.get('gloss', '')
    l_n[l] += 1; l_gl[l][gl] += 1; l_st[l][r.get('strong', '')] += 1
    if g:
        l_g[l][g] += 1
        par_gl[(g, l)][gl] += 1; par_st[(g, l)][r.get('strong', '')] += 1
        if len(par_ref[(g, l)]) < 3: par_ref[(g, l)].append(r['ref'])
sece = {}
for s in fs.tsv(os.path.join(kd, 'SECE_G_teljes.tsv')):
    if len(s) >= 3 and re.match(r'^G\d{4}$', s[0]):
        fej = s[2].split(' [Grk]')[0]
        m = re.search(r"Strong's:(.*?)(?:KJV:(.*?))?(?:See:|$)", s[2])
        sece[s[0]] = (fej, (m.group(1).strip()[:110] if m else ''), ((m.group(2) or '').strip()[:90] if m else ''))
def top(c, n=4):
    return '; '.join('%s×%d' % (k, v) for k, v in c.most_common(n))
ki = ['\t'.join(['sor', 'g', 'g_fej', 'g_def', 'g_kjv', 'sece_nyers', 'sece_l', 'masik', 'betupar', 'masik_n', 'masik_strong', 'masik_gloss', 'masik_ref',
                 'sece_l_n', 'sece_l_strong', 'sece_l_gloss', 'sece_l_gorog'])]
for i, j in enumerate(jel, 1):
    m = re.match(r'^(G\d{4}): (.*) ~ (.*)$', j)
    g, nyers, masik = m.groups()
    l = fs.massalhangzo(nyers)
    bp = ''.join('%s>%s' % (a, b) for a, b in zip(l, masik) if a != b)
    f = sece.get(g, ('', '', ''))
    ki.append('\t'.join(map(str, [i, g, f[0], f[1], f[2], nyers, l, masik, bp, sum(par_gl[(g, masik)].values()), top(par_st[(g, masik)], 2),
                                  top(par_gl[(g, masik)]), ', '.join(par_ref[(g, masik)]), l_n[l], top(l_st[l], 2), top(l_gl[l], 5), top(l_g[l], 4)])))
open(sys.argv[2], 'w', encoding='utf-8').write('\n'.join(ki) + '\n')
print(len(jel), datetime.datetime.now().astimezone().isoformat(timespec='seconds'))
