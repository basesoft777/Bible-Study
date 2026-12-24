"""atvaltas.py — a héber versszámok átváltásának (D80) teljes próbája egy paranccsal, másolaton; a munkafa tábláit nem írja.

  python atvaltas.py --masolat <üres mappa a repón kívül> [--allapot HEAD]
Lépések: két másolat az `--allapot` commitról; a kódfolt (a mérő javítása a KI23.9 óta az alapban van) (folt/atvaltas.patch) és a tábla
újragenerálása az egyikre (a mai tábla `--ts` értékével); cikk-kép mindkettőről; tételes összevetés és mérce; próbasértések. Kb. 8 perc."""
import argparse
import os
import re
import sys

import kozos

p = argparse.ArgumentParser(description=__doc__)
p.add_argument('--masolat', required=True)
p.add_argument('--allapot', default='HEAD')
p.add_argument('--repo', default=kozos.REPO, help='a repó, amelynek az `--allapot` commitját másolja')
a = p.parse_args()
kozos.REPO = os.path.abspath(a.repo)
E, U = (os.path.join(os.path.abspath(a.masolat), x) for x in ('elotte', 'utana'))
for gy in (E, U):
    kozos.masolat(gy, a.allapot)
kozos.folt(U, 'atvaltas.patch')
with open(os.path.join(E, 'adat', 'bdb_vers_jelentes.tsv'), encoding='utf-8') as f:
    ts = re.search(r'--ts (\S+)', f.readline()).group(1)
py = sys.executable
gen = [py, os.path.join('eszkozok', 'olvaso_szerver', 'bdb_vers_jelentes.py'), '--ts', ts]
kozos.fut(gen + ['--ellenoriz'], E)          # a kiinduló tábla a kódból bájtra előáll-e
kozos.fut(gen, U)
kep = {}
for nev, gy in (('elotte', E), ('utana', U)):
    kep[nev] = os.path.join(os.path.abspath(a.masolat), 'kep_%s.json' % nev)
    print(nev + ':', kozos.fut([py, os.path.join(kozos.ITT, 'cikk_kep.py'), '--gyoker', gy, '--ki', kep[nev]], gy).decode('utf-8').strip())
kozos_arg = ['--elotte', E, '--utana', U, '--kep-elotte', kep['elotte'], '--kep-utana', kep['utana']]
for szkript in ('osszevet.py', 'probasertes.py'):
    print(kozos.fut([py, os.path.join(kozos.ITT, szkript)] + kozos_arg, kozos.ITT).decode('utf-8').strip())
