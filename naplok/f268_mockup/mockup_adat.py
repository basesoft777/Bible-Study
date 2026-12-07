"""F268.5: a jonas_adat.json tömörítése a mockupnak (mockup_adat.json): csak a mockupon látszó mezők.

Használat: python naplok/f268_mockup/mockup_adat.py (előtte a jonas_kivonat.py írja a jonas_adat.json-t ide; az nem verziózott)
"""
import json
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

D = os.path.dirname(os.path.abspath(__file__))
FORRAS = {'pontos': 'a BDB ezt a verset idézi', 'trivialis': 'egy jelentése van', 'kozelito': 'közelítő: a szócikk első pontja',
          'funkcio': 'nyelvtani szó', 'nincs_szocikk': 'nincs szócikk'}


def rov(t, n):
    t = (t or '').strip()
    return t if len(t) <= n else t[:n].rsplit(' ', 1)[0] + ' …'


def vers(v):
    o = {'h': v['igehely'], 't': v['szoveg']}
    if v.get('versszam', {}).get('elter'):
        o['vsz'] = {'heber': v['versszam']['mt'], 'angol': v['versszam']['kjv']}
    s = v['sajat']
    if s['motivum'] or s['kapcsolat']:
        o['sajat'] = [m['id'] for m in s['motivum']]
    o['kh'] = v['kh_db']
    o['tsk'] = v['tsk_db']
    if 'eredeti' not in v:
        return o
    hu = v['karoli_szavak']
    par = {}
    for w in hu:
        if w['par']:
            for p in str(w['par']).split(','):
                if p.strip().isdigit():
                    par.setdefault(int(p), []).append(w['szo'])
    o['hu'] = [[w['szo'], w['par'] or ''] for w in hu]
    er = []
    for t in v['eredeti']:
        jp = t.get('jelentespont', {})
        er.append({'n': t['n'], 'a': t['alak'], 'x': t['kiejtes'], 's': t['strong'] or '', 'g': t.get('glossza_hu') or t['angol'],
                   'k': ' '.join(par.get(t['n'], [])), 'o': jp.get('osztaly', 'elotag'),
                   'j': rov(jp.get('szoveg', ''), 160), 'r': 1 if t.get('ritka') else 0, 'f': t.get('gyakorisag', 0),
                   'm': t.get('szofaj') or ''})
    o['er'] = er
    o['lxx'] = ' '.join(x['szo'] for x in v['lxx'])
    o['tskl'] = [x['cel'] for x in v['tsk'][:5]]
    o['khl'] = [x['tol'] + ('–' + x['ig'].split(':')[-1] if x['ig'] and x['ig'] != x['tol'] else '') for x in v['kh']]
    o['nevek'] = v['nevek']
    return o


a = json.load(open(os.path.join(D, 'jonas_adat.json'), encoding='utf-8'))
ki = {'proveniencia': a['proveniencia'] + ' | tömörítve: mockup_adat.py', 'jelmagyarazat': FORRAS,
      'jon1': [vers(v) for v in a['jon1']], 'jon2': [vers(v) for v in a['jon2']],
      'motivumok': {k: {'cim': m['cim'], 'cimke': m['ui_cimke'], 'kivonat': m['kivonat_elso_mondat'],
                        'helyek': [{'h': h['igehely'], 'f': h['funkcio'], 'sz': h['szint'], 't': h['szoveg']} for h in m['helyek']],
                        'kapcsolatok': m['kapcsolatok']} for k, m in a['motivumok'].items()},
      'kalauz': a['kalauz'], 'meres': a['meres']}
s = json.dumps(ki, ensure_ascii=False, separators=(',', ':'))
open(os.path.join(D, 'mockup_adat.json'), 'w', encoding='utf-8', newline='\n').write(s)
print(len(s.encode('utf-8')), 'bájt')
