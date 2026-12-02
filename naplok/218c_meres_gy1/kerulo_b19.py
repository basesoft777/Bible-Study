"""MÉRŐÉPÍTÉS, HELYI KERÜLŐ (D28) — nem commitolandó, nem a javítás része.
B19: Zsolt 135:6, H8415 — a BDB-példák két útvonalra mutatnak (sorszam 21 „-/1”, 35 „-/2”); a generátor itt megáll
(kézi kérdés). A mérésben a megállás helyett a BDB-példa nem kerül a tokenre (a kutatói hozzárendelés dönt, ha van).
Csak ezt az egy helyet engedi át; minden más többútvonalas hely továbbra is megáll. A valódi döntés a #820 tétele."""
import sys
sys.stdout.reconfigure(encoding='utf-8')
CRLF, LF = chr(13) + chr(10), chr(10)
kod = sys.argv[1] + '/eszkozok/lapgen/szamitas/szotari_gerinc.py'
nyers = open(kod, encoding='utf-8', newline='').read()
crlf = CRLF in nyers
t = nyers.replace(CRLF, LF)
regi = """        if len(ala) != 1:
            raise G.GerincHiba('B19: %s %s: a BDB-példák több útvonalra mutatnak (%s): kézi kérdés'
                               % (st, vers.kod, pelda_k))
        mas = """
uj = """        if len(ala) != 1 and (st, vers.kod) == ('H8415', 'Zsolt 135:6'):  # HELYI KERÜLŐ (D28), nem commitolandó
            peldak, pelda_k = [], []
        elif len(ala) != 1:
            raise G.GerincHiba('B19: %s %s: a BDB-példák több útvonalra mutatnak (%s): kézi kérdés'
                               % (st, vers.kod, pelda_k))
    if len(pelda_k) > 1:
        mas = """
assert t.count(regi) == 1
t = t.replace(regi, uj)
open(kod, 'w', encoding='utf-8', newline='').write(t.replace(LF, CRLF) if crlf else t)
print('B19 kerülő: kód (csak H8415 Zsolt 135:6)')
