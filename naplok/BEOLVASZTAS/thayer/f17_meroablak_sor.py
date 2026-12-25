#!/usr/bin/env python
"""F241-KI23.4, a 17. folt előállítója: a THAYER-TSV-SZOVEGVESZTES ok mért sora a mérőtáblába.

Futtatás: a szkript mellett `alap/` (a beírás előtti klón) és `irt/` (a beírt klón) könyvtár és `log/` áll; a szkriptet oda kell
másolni. Sorrend: f17_meroablak_sor.py; f17_visszavezet.py; f17_igazit.py; majd commit az `irt/`-ben és `git format-patch -1`."""
import os, sys, tempfile, contextlib
sys.stdout.reconfigure(encoding="utf-8")
K = os.path.dirname(os.path.abspath(__file__))
os.chdir(os.path.join(K, "irt"))
sys.path.insert(0, "eszkozok/adatmero")
import teszt_adatmero as T
A = T.A
OK = "THAYER-TSV-SZOVEGVESZTES"
with tempfile.TemporaryDirectory() as d:
    with A.Meres() as m:
        with contextlib.redirect_stdout(T.elnyelo()):
            m.mer(); m.ir(ts="2026-12-25", cel=d)
    uj = open(os.path.join(d, A.ADAT_MAPPA, "osszesito.tsv"), encoding="utf-8").read().split("\n")
ut = os.path.join(A.ADAT_MAPPA, "osszesito.tsv")
s = open(ut, encoding="utf-8", newline="").read().split("\n")
sor = [x for x in uj if x.split("\t")[0] == OK]
assert len(sor) == 1 and not any(x.split("\t")[0] == OK for x in s)
elozo = [x.split("\t")[0] for x in uj[:uj.index(sor[0])]]
meglevo = {x.split("\t")[0]: n for n, x in enumerate(s)}
hely = meglevo[next(e for e in reversed(elozo) if e in meglevo)] + 1
s.insert(hely, sor[0] + ("\r" if s[hely - 1].endswith("\r") else ""))
open(ut, "w", encoding="utf-8", newline="").write("\n".join(s))
print(hely + 1, sor[0])
