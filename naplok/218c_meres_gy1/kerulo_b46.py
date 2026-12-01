"""MÉRŐÉPÍTÉS, HELYI KERÜLŐ (D28) — nem commitolandó, nem a javítás része.
B46: az Ez 31:15 kapcsolat indoklásából a „Döntés: DT-F239a …” mondat kivétele (a #820 tétele)."""
import sys
sys.stdout.reconfigure(encoding='utf-8')
f = sys.argv[1]
regi = open(f, encoding='utf-8', newline='').read()
mondat = ' Döntés: DT-F239a (a felhasználó, 2026-11-23).'
assert regi.count(mondat) == 1, regi.count(mondat)
uj = regi.replace(mondat, '')
r, u = regi.split('\n'), uj.split('\n')
assert len(r) == len(u)
elter = [i for i, (a, b) in enumerate(zip(r, u)) if a != b]
assert len(elter) == 1 and r[elter[0]].split('\t')[1] == 'Ez 31:15', elter
open(f, 'w', encoding='utf-8', newline='').write(uj)
print('B46 kerülő: 1 sor', elter)
