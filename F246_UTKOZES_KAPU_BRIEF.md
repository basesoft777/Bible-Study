---
feladat: 246
cim: Ütközés-kapu: közös gyűjtőfájlok gépi összefésülése
kod: UTKOZES_KAPU
tipus: feladat
fazis: folyamat
munka: folyamat
modell: sonnet
sav: SYSTEMS
allapot: lezarva
alap: origin/main
merce_vakfolt: a rendezettség-kapu nem veszi észre, ha két ág ugyanahhoz a kulcshoz eltérő tartalmú sort ír, és a SEMA-töredék nem védi az ágon meglévő sorok közvetlen szerkesztését
szerkeszto_szava: „mi az oka ennek a sok ütközésnek , nem tudjuk rendezni?” / „Igen, induljon” (2026-12-01, chat)
ad: a gyorsítótárak és hozzáfűzős naplótáblák kulcs szerint rendezettek és gépileg összefésülhetők, a SEMA-bejegyzés ágonként töredékfájlba megy, így az ágak nem ütköznek ugyanazon a ponton
kovetkezo: "lezárva"
olvas: [eszkozok/dontes_nezet.py, eszkozok/push_elott.py, adat/SEMA.md, konkordancia/BDB_rokon_irasok.tsv]
ir: [eszkozok/utkozes_osszefesul.py, eszkozok/sema_nezet.py, sema/uj/, naplok/F246_jelentes.md, eszkozok/push_elott.py, eszkozok/ellenorzes/szabalyok.py, .github/workflows/, adat/SEMA.md]
fugg: []
nem_fugg: [294]
lezarva_osszegzes: "KU6-takarítás (2026-12-22): nem lesz rá szükség: Belső munkaszervezés."
---

# F246_UTKOZES_KAPU_BRIEF.md — Ütközés-kapu

*FELADATOK #246 · Modell: sonnet · v1 · 2026.12.01*

## 1. Cél
Sok kis PR ír ugyanazokat a közös gyűjtőfájlokat (gyorsítótárak, hozzáfűzős naplótáblák, `adat/SEMA.md`) ugyanazon a ponton; mért eset: a #820 zöld CI mellett CONFLICTING lett a `konkordancia/BDB_rokon_irasok.tsv` miatt (#820 és #947, 66 sor). A cél gépi kapu, nem szöveges szabály.

## 2. Hatókör
Benne: (1) felmérés a két hét ütközéseiről fájlonként; (2) kulcs szerint rendezett írás a gyorsítótárakra és hozzáfűzős táblákra, összefésülő eszköz (a két oldal sorainak uniójából építi újra; kulcsütközésnél megáll és jelez), rendezettség-ellenőrzés a `push_elott.py`-ban és a CI-ben; (3) SEMA-bejegyzés ágonként `sema/uj/<ág>.md` töredékfájlba, a main-en gépi beolvasztással (`dontesek/uj`, `nyitott/uj` mintájára).
Nincs benne: a #820 ütközésének feloldása (a 218c gazdáé; az eszköz első éles esete lehet, ha addigra kész).

## 3. Lépések
1. Felmérés (önálló): `git log`, „friss main beolvasztva” commitok, `git merge-tree` a nyitott PR-okon; fájlonként gyakoriság a jelentésbe.
2. Összefésülő eszköz önálló része.
3. ⛔ A `szamkiosztas.py`, `push_elott.py`, `szabalyok.py`, workflow, `teszt_futtat.py` fájlokat csak az F244 és az ismert-helyi-bukások kapuja merge-e után, friss main-re írni.
4. Egy független ellenőri kör és egy javítókör; második ellenőri kör csak ELTÉRÉS esetén (integrátor, 2026-12-01).

## 4. Elfogadási feltételek
A három rész a main-en; a jelentés első sora mért szám (hány ütközés, fájlonként); új CI-teszt a workflow-ban ÉS a `push_elott.py` lépéslistáján.

## 5. Döntésnapló
- 2026-12-01 (integrátor, a szerkesztő felhatalmazásával): a valódi sorrend F244 → F246 a közös fájlok miatt. A befogadáskor az `fugg: [244]` + `nem_fugg: [243]` függési kört adott (a kölcsönös levezetett függés kizárás, az explicit `fugg` éllé teszi), ezért a fejlécben `fugg: []`; a sorrendet a kizárás (KIZAR 244–246, `push_elott.py`) és a számsorrend adja, és a brief ⛔ lépése is előírja (a közös fájlokat csak az F244 merge-e után, friss main-re).
- 2026-12-01 (integrátor): a mérce vakfoltját elfogadja, nem megy a szerkesztő elé: kulcsütközésnél az eszköz megáll és jelez, vagyis nem enged át hibát, csak emberi döntést kér; a régi SEMA-sorok közvetlen szerkesztése ma is ütközik, ezen nem ront.
