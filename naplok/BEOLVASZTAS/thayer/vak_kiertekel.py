#!/usr/bin/env python
"""A vak minta kiértékelése (241 KI23.4): vak/valasz_<n>.tsv × vak/kulcs.tsv × valtozaslista.tsv, és a 66 jelző-javaslat.

  python naplok/BEOLVASZTAS/thayer/vak_kiertekel.py [--ellenoriz]

Kimenet: vak/eredmeny.tsv (csoportonként), vak/rontott.tsv (ahol nem az új alak a jobb), vak/jelzo66_eredmeny.tsv.
"""
import collections
import os
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
VAK = os.path.join(ITT, 'vak')


def olvas(ut):
    with open(ut, encoding='utf-8', newline='') as f:
        s = [x.rstrip('\r').split('\t') for x in f.read().split('\n') if x.strip() and not x.startswith('# ')]
    return [dict(zip(s[0], r + [''] * (len(s[0]) - len(r)))) for r in s[1:]]


def tabla(scope, fej, sorok):
    return ('# GENERÁLT: naplok/BEOLVASZTAS/thayer/vak_kiertekel.py — kézzel nem szerkesztendő\n'
            '# scope=%s | forras=vak/valasz_*.tsv, vak/kulcs.tsv | ts=2026-12-23\n' % scope
            + '\n'.join('\t'.join(str(x) for x in r) for r in [fej] + sorok) + '\n')


def szazalek(a, b):
    return '%d,%d%%' % divmod(a * 1000 // b, 10) if b else '-'


def main():
    kulcs = {r['sorszam']: r for r in olvas(os.path.join(VAK, 'kulcs.tsv'))}
    valaszok = {}
    for n in (1, 2, 3):
        for r in olvas(os.path.join(VAK, 'valasz_%d.tsv' % n)):
            if r['sorszam'] in valaszok or r['sorszam'] not in kulcs:
                raise SystemExit('HIBA: ismétlődő vagy ismeretlen sorszám: %s' % r['sorszam'])
            valaszok[r['sorszam']] = r
    hiany = sorted(set(kulcs) - set(valaszok), key=int)
    if hiany:
        raise SystemExit('HIBA: válasz nélküli sor: %d (%s…)' % (len(hiany), hiany[0]))
    cs, rontott = collections.defaultdict(collections.Counter), []
    for s, k in sorted(kulcs.items(), key=lambda x: int(x[0])):
        v = valaszok[s]
        regi = k[[o for o in k if 'regi' in o][0]].strip()
        if regi not in ('A', 'B') or v['jobb'] not in ('A', 'B', 'egyforma', 'nem_eldontheto'):
            raise SystemExit('HIBA: ismeretlen érték: %s %r %r' % (s, regi, v['jobb']))
        itelet = {'A': 'B', 'B': 'A'}[regi] == v['jobb'] and 'uj' or (v['jobb'] == regi and 'regi') or v['jobb']
        c = cs[k['nyelv'] + ':' + k['osztaly'] if 'nyelv' in k else k['osztaly']]
        c['minta'] += 1
        c[itelet] += 1
        if itelet == 'uj':
            c['regi_hibas'] += v['masik_hibas'] == 'igen'
            c['hibatlan'] += v['jobb_hibatlan'] == 'igen'
        if itelet != 'uj':
            rontott.append([s, k['azon'], k['osztaly'], itelet, v['alap'], v['indok']])
    ki = {'eredmeny.tsv': tabla('vak minta csoportonként', ['csoport', 'minta', 'uj_jobb', 'arany', 'regi_jobb', 'egyforma',
                                                            'nem_eldontheto', 'uj_jobb_es_regi_hibas', 'uj_hibatlan'],
                                [[o, c['minta'], c['uj'], szazalek(c['uj'], c['minta']), c['regi'], c['egyforma'],
                                  c['nem_eldontheto'], c['regi_hibas'], c['hibatlan']] for o, c in sorted(cs.items())]),
          'rontott.tsv': tabla('ahol nem az új alak a jobb', ['sorszam', 'azon', 'osztaly', 'itelet', 'alap', 'indok'], rontott)}
    j = {r['sorszam']: r for r in olvas(os.path.join(VAK, 'jelzo66_valasz.tsv'))}
    jk = olvas(os.path.join(VAK, 'jelzo66_kulcs.tsv'))
    if {r['sorszam'] for r in jk} != set(j):
        raise SystemExit('HIBA: a 66 sor nem teljes: %d válasz' % len(j))
    mezok = list(jk[0])
    ki['jelzo66_eredmeny.tsv'] = tabla('66 jelző-javaslat', mezok + ['itelet', 'mas_jelolt', 'indok'],
                                       [[r[m] for m in mezok] + [j[r['sorszam']]['itelet'], j[r['sorszam']]['mas_jelolt'],
                                                                 j[r['sorszam']]['indok']] for r in jk])
    rossz = 0
    for nev, t in ki.items():
        ut = os.path.join(VAK, nev)
        if '--ellenoriz' in sys.argv:
            jo = os.path.exists(ut) and open(ut, encoding='utf-8', newline='').read().replace('\r\n', '\n') == t
            rossz += not jo
            print('%s: %s' % (nev, 'azonos' if jo else 'ELTÉR'))
        else:
            with open(ut, 'w', encoding='utf-8', newline='\n') as f:
                f.write(t)
    print(ki['eredmeny.tsv'])
    print(collections.Counter(r['itelet'] for r in j.values()))
    return 1 if rossz else 0


if __name__ == '__main__':
    sys.exit(main())
