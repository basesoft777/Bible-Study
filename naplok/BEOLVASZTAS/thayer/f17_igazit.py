#!/usr/bin/env python
"""F241-KI23.4, a 17. folt előállítója: a visszavezetett sorok várt javítórétege a tárolt elszámolásban.

Futtatás: a szkript mellett `alap/` (a beírás előtti klón) és `irt/` (a beírt klón) könyvtár és `log/` áll; a szkriptet oda kell
másolni. Sorrend: f17_meroablak_sor.py; f17_visszavezet.py; f17_igazit.py; majd commit az `irt/`-ben és `git format-patch -1`."""
import os, sys, collections
sys.stdout.reconfigure(encoding="utf-8")
K = os.path.dirname(os.path.abspath(__file__))
os.chdir(os.path.join(K, "irt"))
sys.path.insert(0, "eszkozok/elszamolas")
import teszt_elszamolas as T
E = T.E
kell = {(x[1], x[2]) for x in (l.split("\t") for l in open(os.path.join(K, "log/vissza.tsv"), encoding="utf-8").read().split("\n") if l) if x[0] == "VISSZA"}
jegy, prof = T.valodi_jegyzek()
sorok = E.beolvasas(E.REPO, jegy, prof, E.Kornyezet(E.REPO))
uj = {(s.tabla, E.cella(s.sorkulcs())): s for s in sorok}
ut = os.path.join(E.KI_MAPPA, "sorok.tsv")
s = open(ut, encoding="utf-8", newline="").read().split("\n")
i = next(n for n, x in enumerate(s) if x and not x.startswith("#"))
fej = s[i].split("\t")
ix = {n: fej.index(n) for n in fej}
valt = collections.Counter()
db = 0
for n in range(i + 1, len(s)):
    if not s[n]:
        continue
    c = s[n].split("\t")
    k = (c[ix["tabla"]], c[ix["sorkulcs"]])
    if k not in kell:
        continue
    assert c[ix["javitoreteg"]] == "szotar_hu_javitas", k
    x = uj[k]
    regi = (c[ix["osztaly"]], c[ix["ok"]])
    c[ix["javitoreteg"]] = ""
    o = E.osztalyoz(x.fajta, x.meres, [c[ix[r]] for r in E.RETEGEK], c[ix["adat"]], "")
    c[ix["osztaly"]], c[ix["ok"]] = o
    valt[(regi, o, x.fajta, c[ix["adat"]], "".join(c[ix[r]] for r in E.RETEGEK))] += 1
    s[n] = "\t".join(c)
    db += 1
assert db == len(kell), (db, len(kell))
open(ut, "w", encoding="utf-8", newline="").write("\n".join(s))
print(db, dict(valt))
# osszesito.tsv: csak azok a cellak, amelyeket a fenti sorvaltozas mozdit (a teszt osszesito_hibak-logikaja: a tarolt sorokbol)
import subprocess, io
def ossz_sorok(szoveg):
    h = [x for x in szoveg.split("\n") if x and not x.startswith("#")]
    f = h[0].split("\t")
    t = [dict(zip(f, x.split("\t"))) for x in h[1:]]
    lanc = {(x.tabla, E.cella(x.sorkulcs())): x.lanc for x in sorok}
    tt = [E.Sor(tabla=r["tabla"], lanc=lanc.get((r["tabla"], r["sorkulcs"]), ""), osztaly=r["osztaly"], alfaj=r["ok"],
                retegek=[r[n] for n in E.RETEGEK], jav=r["javitoreteg"], adat=r["adat"]) for r in t]
    ism = {j["fajl"] for j in jegy if j["besorolas"] == "elszamolt"}
    return {r[0]: r for r in E.osszesito_sorok([x for x in tt if x.tabla in ism], jegy)}
regi = subprocess.run(["git", "show", "HEAD:" + ut.replace(os.sep, "/")], capture_output=True, check=True).stdout.decode("utf-8").replace("\r\n", "\n")
a, b = ossz_sorok(regi), ossz_sorok("\n".join(s))
ou = os.path.join(E.KI_MAPPA, "osszesito.tsv")
o = open(ou, encoding="utf-8", newline="").read().split("\n")
mozdult = []
for n, x in enumerate(o):
    c = x.split("\t")
    if c[0] in a and a[c[0]] != b[c[0]]:
        for k, (p, q) in enumerate(zip(a[c[0]], b[c[0]])):
            if p != q:
                assert c[k] == p, (c[0], k, c[k], p)
                c[k] = q
                mozdult.append((c[0], a["tabla"][k] if "tabla" in a else k, p, q))
        o[n] = "\t".join(c)
open(ou, "w", encoding="utf-8", newline="").write("\n".join(o))
print(mozdult)
