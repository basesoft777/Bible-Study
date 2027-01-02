"""A vak ítéletek összevetése a kulccsal (F241-KI23.9): osztályonként hányszor jobb az új alak, hányszor rontott a csere."""
import glob
import os
import sys
from collections import Counter

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')
GY = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
VAK = os.path.join(GY, 'naplok', 'BEOLVASZTAS', 'bdb_pr', 'vak')


def tabla(ut):
    with open(ut, encoding='utf-8') as f:
        sorok = [x.rstrip('\n').split('\t') for x in f if x.strip() and not x.startswith('#')]
    return [dict(zip(sorok[0], r)) for r in sorok[1:]]


def main():
    ossz, rossz = {}, []
    for ut in sorted(glob.glob(os.path.join(VAK, '*_kulcs.tsv'))):
        o = os.path.basename(ut)[:-len('_kulcs.tsv')]
        itelet = {r['vak_azon']: r for r in tabla(os.path.join(VAK, o + '_itelet.tsv'))}
        lap = {r['vak_azon']: r for r in tabla(os.path.join(VAK, o + '_vak.tsv'))}
        kulcs = tabla(ut)
        if set(itelet) != {k['vak_azon'] for k in kulcs}:
            raise SystemExit('HIBA: hiányos ítélet: %s' % o)
        for k in kulcs:
            i, uj, regi = itelet[k['vak_azon']], k['uj_betuje'], k['regi_betuje']
            c = ossz.setdefault((o, k['csoport']), Counter())
            c['sor'] += 1
            e = {'egyforma': 'egyforma', 'nem_dontheto': 'nem_dontheto', uj: 'uj_jobb', regi: 'REGI_JOBB'}[i['jobb']]
            c[e] += 1
            c['uj_hibatlan'] += i[uj] == 'jo'
            c['regi_hibas'] += i[regi] == 'hibas'
            if e == 'REGI_JOBB':
                p = lap[k['vak_azon']]
                rossz.append((k['vak_azon'], k['naplo_azon'], p['strong'], p['szakasz'], p[regi], p[uj], i['bizonyitek']))
    fej = ('sor', 'uj_jobb', 'REGI_JOBB', 'egyforma', 'nem_dontheto', 'uj_hibatlan', 'regi_hibas')
    print('| osztály | csoport | ' + ' | '.join(fej) + ' |\n|' + '---|' * (len(fej) + 2))
    for (o, cs), c in ossz.items():
        print('| %s | %s | %s |' % (o, cs, ' | '.join(str(c[x]) for x in fej)))
    with open(os.path.join(VAK, 'rontott.tsv'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('\t'.join(('vak_azon', 'naplo_azon', 'strong', 'szakasz', 'regi', 'uj', 'bizonyitek')) + '\n')
        for r in rossz:
            f.write('\t'.join(r) + '\n')
    print('a régi alak volt jobb: %d (vak/rontott.tsv)' % len(rossz))


if __name__ == '__main__':
    main()
