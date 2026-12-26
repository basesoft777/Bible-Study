#!/usr/bin/env python
"""F241-KI23.4, a 17. folt előállítója: a javitoreteg-eltérések visszavezetése a csereterv soraira.

Futtatás: a szkript mellett `alap/` (a beírás előtti klón) és `irt/` (a beírt klón) könyvtár és `log/` áll; a szkriptet oda kell
másolni. Sorrend: f17_meroablak_sor.py; f17_visszavezet.py; f17_igazit.py; majd commit az `irt/`-ben és `git format-patch -1`."""
import os, re, sys, collections
sys.stdout.reconfigure(encoding="utf-8")
K = os.path.dirname(os.path.abspath(__file__))
ALAP, IRT = os.path.join(K, "alap"), os.path.join(K, "irt")
os.chdir(IRT)
sys.path.insert(0, "eszkozok/elszamolas")
import teszt_elszamolas as T
E = T.E
jegy, prof = T.valodi_jegyzek()
sorok = E.beolvasas(E.REPO, jegy, prof, E.Kornyezet(E.REPO))
uj = {(s.tabla, E.cella(s.sorkulcs())): s for s in sorok}
tarolt = E.tsv_dict(os.path.join(E.REPO, E.KI_MAPPA, "sorok.tsv"))

def olvas(ut):
    s = open(ut, encoding="utf-8").read().split("\n")
    s = [x.rstrip("\r") for x in s]
    i = 0
    while s[i].startswith("#"): i += 1
    fej = s[i].split("\t")
    return [(n + 1, dict(zip(fej, x.split("\t")))) for n, x in enumerate(s) if n > i and x and not x.startswith("#")]

jav = olvas(os.path.join(ALAP, "adat/szotar_hu_javitas.tsv"))
terv = [r for _n, r in olvas("naplok/BEOLVASZTAS/thayer/irhato_csereterv.tsv")]
valt = [r for _n, r in olvas("naplok/BEOLVASZTAS/thayer/valtozaslista.tsv")]
def cellak(gy):
    return {(r["szotar"], r["strong"], r["entry_id"], r["jelentes_szam"], r["mezo"]): r["szoveg" if "szoveg" in r else "forditas_hu"] for _n, r in olvas(os.path.join(gy, "adat/forditasok.tsv"))}
def kulcs(k):
    d = dict(x.split("=", 1) for x in k.split("|"))
    return (d["szotar"], d["strong"], d["entry_id"], d["jelentes_szam"], d["mezo"])
regi_c, uj_c = cellak(ALAP), cellak(IRT)
import subprocess
# a `b78:<n>` sorszam a javitotabla sora a B78_REF commitban (naplok/THAYER_DONTESEK/keszit.py)
s0 = subprocess.run(["git", "show", "4f6b7d45d:adat/szotar_hu_javitas.tsv"], capture_output=True, check=True).stdout.decode("utf-8").split("\n")
B78 = {(c[1], c[2], c[3], c[4]): n + 1 for n, c in enumerate(x.rstrip("\r").split("\t") for x in s0) if c[0] == "Thayer"}
tervsor = collections.defaultdict(list)
for sorszam, c in olvas("naplok/BEOLVASZTAS/thayer/irhato_csereterv.tsv"):
    for n in re.findall(r"b78:(\d+)", c["indok"]):
        tervsor[int(n)].append((sorszam, c))
ki, db = [], collections.Counter()
for r in tarolt:
    s = uj.get((r["tabla"], r["sorkulcs"]))
    if s is None or s.szotar != "Thayer" or r["javitoreteg"] != "szotar_hu_javitas" or s.jav:
        continue
    jelolt = [j for _n, j in jav if j["szotar"] == "Thayer" and E.strong_alak(j["strong"]) == s.strong
              and E.javitas_egyezik(s.ma, s.helyes, j["hibas_alak"], j["javitott_alak"])]
    talalat, ok = None, "nincs regi javitosor"
    for j in jelolt:
        h, u = j["hibas_alak"], j["javitott_alak"]
        n = B78.get((j["strong"], j["kulcs"], h, u))
        if n is None:
            ok = "a javitosor nincs a B78_REF tablaban"; continue
        sorai = [(x, c) for x, c in tervsor.get(n, []) if c["tabla"] == "adat/forditasok.tsv"
                 and kulcs(c["kulcs"])[1] == s.strong and kulcs(c["kulcs"])[3] == j["kulcs"] and kulcs(c["kulcs"])[4] == "forditas_hu"]
        if not sorai:
            ok = "b78:%d: nincs csereterv-sora (valtozaslista: %s)" % (n, ",".join(v["allapot"] for v in valt if re.match(r"b78:%d(?!\d)" % n, v["eredet"])) or "nincs sor"); continue
        k = kulcs(sorai[0][1]["kulcs"])
        regi, mai = regi_c[k], uj_c[k]
        # a B78 sorai a cellan a tabla sorrendjeben, egymasra epulve jartak: a soron kovetkezoig mindet alkalmazzuk
        for m, key in sorted((m, key) for key, m in B78.items() if key[0] == s.strong and key[1] == j["kulcs"] and m < n):
            if regi.count(key[2]) == 1:
                regi = regi.replace(key[2], key[3], 1)
        x = h
        for _x, c in sorai:
            if c["regi"] in x:
                x = x.replace(c["regi"], c["uj"], 1)
        bont = []
        if x != u: bont.append("a csereterv-sorok a hibas_alakra alkalmazva nem adjak a javitott_alakot")
        if h not in regi: bont.append("a hibas_alak nincs a beiras elotti cellaban")
        if u not in mai:
            # ugyanannak a cellanak a kesobbi alaki idezojel-cseréje a szakaszon belul
            idez = [(x2, c2) for x2, c2 in olvas("naplok/BEOLVASZTAS/thayer/irhato_csereterv.tsv")
                    if c2["kulcs"] == sorai[0][1]["kulcs"] and c2["ok"] == "alaki:idezojel"]
            nrm = lambda t: t.replace("\u201e", "'").replace("\u201d", "'")
            if idez and nrm(u) in nrm(mai):
                sorai = sorai + idez
            else:
                bont.append("a javitott_alak nincs a beirt cellaban")
        if h not in u and h in mai: bont.append("a hibas_alak a beirt cellaban is all")
        if bont:
            ok = "b78:%d: %s" % (n, "; ".join(bont)); continue
        talalat = (n, [x for x, _c in sorai]); break
    db["visszavezetve" if talalat else "nem"] += 1
    ki.append(("VISSZA" if talalat else "NEM", r["tabla"], r["sorkulcs"], s.strong, s.ma, s.helyes,
               "b78:%d" % talalat[0] if talalat else ok, ",".join(map(str, talalat[1])) if talalat else ""))
with open(os.path.join(K, "log/vissza.tsv"), "w", encoding="utf-8", newline="\n") as f:
    f.write("".join("\t".join(x) + "\n" for x in ki))
print(dict(db))
for x in ki:
    if x[0] == "NEM":
        print("\t".join(x[1:7])[:400])
