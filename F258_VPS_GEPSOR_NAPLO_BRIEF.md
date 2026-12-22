---
feladat: 258
cim: A VPS gépsor-naplójának lehozása és a két gépre kiterjedő akadály-szemle
kod: VPS_GEPSOR_NAPLO
tipus: feladat
fazis: folyamat
munka: folyamat
modell: sonnet
sav: SYSTEMS
allapot: lezarva
alap: 4e8cece0
merce_vakfolt: a lehozott napló zónaeltérése az ablak szélét csúsztathatja, és a két gép egyidejű terhelését nem méri
szerkeszto_szava: „Kell megoldás hogy javaslat , feladat ne essen ki” / „Igen, most” (2026-12-05, chat az integrátoron át; az első mondat 2026-12-03-i)
ad: az integrátor napi akadály-szemléje (F253) a helyi gép mellett a VPS gépsor-naplóját is látja, így a két gép várakozásai egy jelentésben, külön sorban állnak; az átadókat kis- és nagybetűs névvel is számolja
kovetkezo: "lezárva"
olvas: [eszkozok/akadaly_szemle.py, eszkozok/gepsor.py, naplok/F253_jelentes.md, MUNKAMENET.md]
ir: [eszkozok/akadaly_szemle.py, eszkozok/teszt_akadaly_szemle.py, naplok/F258_jelentes.md]
fugg: []
nem_fugg: [257, 265]
lezarva_osszegzes: "KU6-takarítás (2026-12-22): nem lesz rá szükség: Belső felügyelet."
---

# F258_VPS_GEPSOR_NAPLO_BRIEF — A két gép akadály-szemléje

*FELADATOK #258 · Modell: sonnet · v2 (a csonk kitöltése) · 2026.12.05 · teljes szint (2 kör)*

## 1. Cél
Mért (2026-12-05): az `akadaly_szemle.py` nem látta a VPS gépsorát, és a `naplok/F241_Z16_ATADO_*.md` 8 fájlját sem (a `*atado*` minta kisbetűs, ezért „1 az ablakban”-t írt). Az integrátor szemléje a mai helyzetet lássa.

## 2. Hatókör
Benne:
- a) a VPS gépsor-naplója (`ssh biblialex-vps`, `~/.pardes/gepsor_naplo.tsv`) a helyi mellett, a két gép külön sorban; ha a VPS nem érhető el, a jelentés kiírja az okot („nem mért”), nem bukik; proveniencia-sor a lehozásról.
- b) az átadók számolása kis- és nagybetűs névvel; a nem a main-en, hanem nyitott ágon lévő átadók is, ha olcsón megy (`git ls-remote`/`git ls-tree` ágankénti olvasás; ha nem olcsó, „nem mért”).
Nincs benne: a gépsor vagy a napló formátuma, a VPS-en futó bármi más.

## 3. Lépések
1. a) és b) teszttel (a VPS-hívás kiváltható, hiba esetén a jelentés ép). 2. `push_elott.py --gyors`; PR; független ellenőr; a szemle valódi futása a két gépre a jelentésben.

## 4. Elfogadási feltételek
- A `teszt_akadaly_szemle.py` zöld; a Z16-átadók (nagybetűs) látszanak; VPS-hiba esetén a jelentés ép; a jelentés első sora mért lelet, számmal. PR zöld CI-vel.

## 5. Döntésnapló
- 2026-12-05 (szerkesztő, az integrátor közvetítésével): „Igen, most”; a csonk helyett végrehajtható brief.
