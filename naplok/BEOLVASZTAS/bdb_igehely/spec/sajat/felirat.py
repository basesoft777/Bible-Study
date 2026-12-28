"""Az igehely-cserék Sefaria-tanúja: a link célja (data-ref) és a kiírt szám egyezik-e. Csak olvas."""
import os, re, sys, collections
sys.path.insert(0, os.path.expanduser('~/wt-f241-ki23-5-szal') + '/naplok/BEOLVASZTAS/bdb_igehely')
from kozos import *
import igehely as IG, bdb_sefaria_tanu as ST
sys.stdout.reconfigure(encoding='utf-8')
A = re.compile(r'<a\b[^>]*?data-ref="([^"]+)"[^>]*>(.*?)</a>', re.S)
def linkek(strong):
    ki = []
    for rid, hw, t, f in sefaria().get(snum(strong), []):
        for m in A.finditer(t):
            v = ST.ref_versek(m.group(1))
            if v: ki.append((pv(v[0]), sima(m.group(2)), f, re.sub(r'\s+', ' ', sima(t[max(0, m.start()-260):m.end()+120]))[-150:]))
    return ki
c = collections.Counter(); rossz = []
for d in itt('igehely_osszes.tsv'):
    if not d['csoport'].startswith('IG2') or not d['uj']: continue
    u = pv(d['uj_vers']); L = [x for x in linkek(d['strong']) if x[0] == u]
    if not L: c[d['csoport'], 'nincs ilyen link'] += 1; rossz.append((d, 'nincs link', '', '')); continue
    def ok(s):
        n = [int(x) for x in re.findall(r'\d+', s.split('(')[0])]
        m = re.search(r'(\d+):(\d+)', s)
        if m: return (int(m.group(1)), int(m.group(2))) == u[1:]
        return bool(n) and n[-1] == u[2] or bool(n) and u[2] in n[-2:]
    j = [ok(x[1]) for x in L]
    k = 'egyezik' if all(j) else 'vegyes' if any(j) else 'ELTÉR'
    c[d['csoport'], k] += 1
    if k != 'egyezik': rossz.append((d, k, ' / '.join(x[1] for x in L), L[j.index(False)][3]))
print(c)
for d, k, s, t in rossz: print(k, d['strong'], 'sz' + d['sorszam'], d['regi'], '→', d['uj'], '| felirat:', s, '|', t)
