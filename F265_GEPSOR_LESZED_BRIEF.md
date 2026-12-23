---
feladat: 265
cim: Elavult futás ki a gépsorból átadáskor: gepsor.py leszed parancs
kod: GEPSOR_LESZED
tipus: feladat
fazis: folyamat
munka: folyamat
modell: sonnet
sav: SYSTEMS
allapot: lezarva
alap: 4e8cece0
merce_vakfolt: a parancs a saját munkakönyvtár jegyeit a jegy munkakönyvtár-mezője alapján találja meg, a futó leállítása a pid-egyezésre épül; azt nem méri, hogy a gazda valóban hívja-e átadás előtt
szerkeszto_szava: „Igen, most” (2026-12-05, chat az integrátoron át; a három gépi javítás indítására)
ad: a session átadás előtt egy paranccsal leveszi a saját elavuló (várakozó, kérésre futó) jegyeit a gépsorról, így a következő gazda nem vár rájuk
kovetkezo: "lezárva"
olvas: [eszkozok/gepsor.py, eszkozok/teszt_gepsor.py, MUNKAMENET.md, CSAPDAK.md]
ir: [eszkozok/gepsor.py, eszkozok/teszt_gepsor.py, naplok/F265_jelentes.md]
fugg: []
nem_fugg: [123, 205, 241, 243, 245, 251, 257, 258, 264, 294]
lezarva_osszegzes: "KU6-takarítás (2026-12-22): nem lesz rá szükség: Belső kényelem."
---

# F265_GEPSOR_LESZED_BRIEF.md — Elavult futás ki a gépsorból

*FELADATOK #265 · Modell: sonnet · v1 · 2026.12.05 · teljes szint (2 kör)*

## 1. Cél
Mért (2026-12-05): a VPS-en a Z16 8. gazdájának generálása kb. 24 percet (15:55–16:19) várt a 7. gazda két futása mögött, amelyek eredményét a következő gazda úgyis újrafuttatta. A session átadás előtt leveszi a saját elavuló jegyeit.

## 2. Hatókör
Benne: `python eszkozok/gepsor.py leszed [--futo]`: a hívó munkakönyvtárának várakozó jegyeit törli; `--futo`-val a futó saját folyamatot is leállítja (csak a jegy pid-jét, a pid és az indulási idő egyezésekor); más munkakönyvtár jegyéhez soha nem nyúl (CLAUDE.md Munkamód 7.), más gép/platform jegyét sem; kimenet: mit vett le. Szabályszöveg a `CSAPDAK.md`-ben, a `MUNKAMENET.md` „Lépéshatári átadás” szakaszában egy rövid hivatkozó tagmondat (a szakasz hosszát meglévő mondat rövidítése ellensúlyozza). Nincs benne: más session futásának leállítása, a sor szerkezetének változtatása.

## 3. Lépések
1. `leszed` + teszt (saját várakozó levétele, idegen jegy érintetlen, `--futo` pid-védelem). 2. Szabályszöveg; `push_elott.py --gyors`; PR; független ellenőr.

## 4. Elfogadási feltételek
- Idegen munkakönyvtár jegye a tesztben érintetlen; a meglévő `teszt_gepsor.py` zöld; a jelentés első sora mért lelet, számmal. PR zöld CI-vel.

## 5. Döntésnapló
- 2026-12-05 (szerkesztő, az integrátor közvetítésével): „Igen, most”.
