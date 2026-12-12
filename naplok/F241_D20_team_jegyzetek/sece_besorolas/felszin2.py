"""Soronként: hány Macula-token felszíne (előtag-leválasztással is: ו, ה, ב, כ, ל, מ, ש) a SECE-alak, és lemmája a Macula-alak."""
import collections, os, sys
sys.stdout.reconfigure(encoding='utf-8')
gy = sys.argv[1]
sys.path.insert(0, os.path.join(gy, 'eszkozok'))
import folt_szamlalo as fs
import lxx_strong_javitas as LXJ
r = [l.rstrip('\n').split('\t') for l in open(sys.argv[2], encoding='utf-8')]
par = {(x[6], x[7]) for x in r[1:]}
pont = collections.Counter(); elotag = collections.Counter(); pelda = {}
for t, g, _ in LXJ.macula_tokenek(os.path.join(gy, 'konkordancia'), LXJ.javitasok(gy)):
    s = fs.massalhangzo(t['szo']).replace('־', '')
    l = fs.massalhangzo(t['lemma'])
    if (s, l) in par:
        pont[(s, l)] += 1; pelda.setdefault((s, l), t['ref'] + ' ' + t.get('strong', '') + ' ' + t.get('gloss', ''))
    elif len(s) > 1 and s[0] in 'והבכלמש' and (s[1:], l) in par:
        elotag[(s[1:], l)] += 1; pelda.setdefault((s[1:], l), t['ref'] + ' ' + t.get('strong', '') + ' ' + t.get('gloss', ''))
r[0] += ['felszin_pontos', 'felszin_elotaggal', 'felszin_pelda']
for x in r[1:]:
    k = (x[6], x[7]); x += [str(pont[k]), str(elotag[k]), pelda.get(k, '')]
open(sys.argv[2], 'w', encoding='utf-8').write('\n'.join('\t'.join(x) for x in r) + '\n')
for x in r[1:]:
    if x[21] != '0' or x[22] != '0': print(x[0], x[1], x[6], x[7], x[21], x[22], x[23])
