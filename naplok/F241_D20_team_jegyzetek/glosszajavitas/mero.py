"""A glosszajavítás mérőeszköze (F241-D20, DT-F241tm10): pillanatkép a teljes BDB-szakasztáblán és a csoportok soraira."""
import os, sys, json
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
sys.path.insert(0, os.path.join(R, 'eszkozok'))
from lapgen.bemenet import kartya_lap
J = os.path.join(R, 'naplok', 'F241_D20_team_jegyzetek', 'pontcim')
def tsv(p):
    return [l.rstrip('\n').split('\t') for l in open(p, encoding='utf-8') if l.strip() and not l.startswith('#')]
def csoportok():
    d = {}
    for f in ('itelet_vegleges.tsv', 'itelet_uj_vegleges.tsv'):
        for p in tsv(os.path.join(J, f)):
            if p[0].startswith('#') or p[0] == 'sor' or len(p) < 9:
                continue
            if p[6] == 'hiba':
                d[(p[1], p[2])] = p[8]
    return d
def teljes():
    s = tsv(os.path.join(R, 'adat', 'bdb_szakasz_hu.tsv'))
    i = {k: n for n, k in enumerate(s[0])}
    cim = {(x[1], x[3]) for x in tsv(os.path.join(R, 'adat', 'szotar_szakasz_cimke.tsv'))[1:] if len(x) > 3 and x[0] == 'BDB'}
    ki = {}
    for x in s[1:]:
        if len(x) <= i['szoveg_hu'] or x[i['kategoria']] not in ('illeszkedik', 'szakasz') or not x[i['szoveg_hu']].strip():
            continue
        ut = x[i['utvonal']]
        if ut.startswith(('cim', 'fej')) or (x[i['strong']], ut) in cim:
            continue
        ki[(x[i['strong']], x[i['sorszam']])] = (x[i['jel']], x[i['szoveg_hu']], kartya_lap._szakasz_glossza(x[i['jel']], None, x[i['szoveg_hu']], False))
    return ki
if __name__ == '__main__':
    out = sys.argv[1]
    t = teljes()
    json.dump({'|'.join(k): v for k, v in t.items()}, open(out, 'w', encoding='utf-8'), ensure_ascii=False)
    print(len(t), sum(1 for v in t.values() if v[2]))
