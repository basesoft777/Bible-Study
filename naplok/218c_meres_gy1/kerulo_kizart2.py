"""MÉRŐÉPÍTÉS, HELYI KERÜLŐ (D28), a kerulo_kizart.py kiegészítése — nem commitolandó.
A szorzó-szó (a régi _szorzo fokozata) kötött típusú érték kell legyen: fokozatonként egy helyőrző sablonsor;
a mérésben csak a TEREMT-001-en szükséges fokozat („több mint kétszer annyi”) kap sort."""
import sys
sys.stdout.reconfigure(encoding='utf-8')
gy = sys.argv[1]
CRLF, LF = chr(13) + chr(10), chr(10)
kod = gy + '/eszkozok/lapgen/megjelenites/md/kizart.py'
t = open(kod, encoding='utf-8', newline='').read().replace(CRLF, LF)
regi = "szorzo=_szorzo(arany),"
uj = "szorzo=ny.s('k3.szorzo.' + _szorzo(arany).replace(' ', '_')),"
assert t.count(regi) == 1
open(kod, 'w', encoding='utf-8', newline='').write(t.replace(regi, uj).replace(LF, CRLF))
tab = gy + '/adat/lapgen_sablonok.tsv'
sorok = open(tab, encoding='utf-8', newline='').read().split(LF)
i = next(k for k, s in enumerate(sorok) if s.startswith('k3.kov.szorzo\t'))
m = sorok[i].split('\t')
sorok.insert(i + 1, '\t'.join(['k3.szorzo.több_mint_kétszer_annyi', 'több mint kétszer annyi', '-'] + m[3:5] + ['-']))
open(tab, 'w', encoding='utf-8', newline='').write(LF.join(sorok))
print('kizart kerülő 2: kész')
