---
feladat: 250
cim: A lapgenerátor gépi modultérképe kapuval: a gazda ne a kód újraolvasásával induljon
kod: LAPGEN_MODULTERKEP
tipus: feladat
fazis: folyamat
munka: folyamat
modell: opus
sav: SYSTEMS
allapot: lezarva
pr: 974
lezarva_osszegzes: "a lapgenerátor gépi modultérképe (eszkozok/lapgen_terkep.py, TERKEP.md) és az E46 kapu; PR #974, 2026-12-01"
alap: origin/main
ag: claude/lapgen-modulterkep-91fdd2
merce_vakfolt: a kapu azt védi, hogy a commitolt térkép a kód és a sablontábla mai állapotából gépileg előáll; azt nem, hogy a gazdának elég-e az eligazodáshoz (a tokenszám mért, de nem kapu), és a változóból összerakott sablonkulcsot sem látja, csak a konstanst és az előtagot
szerkeszto_szava: „Igen, most” (2026-12-01, chat; az integrátor üzenete, local_d1d3a081; IRANY.md 218c sor, harmadik kivétel a DT1004 alól)
ad: a gazda induláskor egy rövid, gépi térképet olvas a lapgenerátorról (`eszkozok/lapgen/TERKEP.md`, `python eszkozok/lapgen_terkep.py`); az elavult térkép az E46 kapun bukik, a hibaüzenet a javító parancsot adja
kovetkezo: —
olvas: [eszkozok/lapgen/bekotes.py, eszkozok/lapgen/szakaszok.py, adat/lapgen_sablonok.tsv]
ir: [eszkozok/lapgen_terkep.py, eszkozok/lapgen/TERKEP.md, eszkozok/ellenorzes/szabalyok.py, eszkozok/ellenorzes/tesztek/test_szabalyok.py, adat/SEMA.md, MUNKAMENET.md, naplok/F250_jelentes.md]
fugg: []
---

# F250_LAPGEN_MODULTERKEP_BRIEF.md — A lapgenerátor gépi modultérképe

*FELADATOK #250 · Modell: opus · v1 · 2026.12.01*

## 1. Cél
A 218c generátor-gazdái 2026-12-01-én kb. óránként váltották egymást; induláskor mindegyik újra feltérképezte a kódot (a 10. gazdánál a 127 ezer tokenből kb. 64 ezer a betájolás, mérve). A térkép ezt egy rövid, gépileg előállított fájlra rövidíti (cél: 10–15 ezer token), és kapu védi, hogy átadáskor ne avuljon el.

## 2. Hatókör
Benne: (1) `eszkozok/lapgen_terkep.py` (AST + `adat/lapgen_sablonok.tsv`) → `eszkozok/lapgen/TERKEP.md`, `# GENERÁLT:` fejléccel: modulonként réteg, docstring első mondata, nyilvános nevek, belső importok, sablonkulcsok, a kiolvasható lapszakasz; fordított mutató (kulcscsoport → modul:függvény, lapszakasz → modulok); (2) E46 kapu a `szabalyok.py`-ban teszttel, a SEMA 3.11 kapulistája újragenerálva; (3) próba a `origin/claude/218c-z13-egy-hely-2` kódján, repón kívüli ideiglenes worktree-ben, tokenméréssel (abba az ágba nem ír); (4) egy mondat a `MUNKAMENET.md` „Generátor-tények” szakaszában.
Nincs benne: a lapgenerátor kódja; a Z13-ág; kézi próza a térképben.

## 3. Elfogadási feltételek
PR a main-re zöld CI-vel; független ellenőri jelentés (`naplok/F250_jelentes.md`), első sora a térkép mérete tokenben a main-en és a Z13-ágon; merge-kérés az integrátornak a fej SHA-jával.

## 4. Döntésnapló
- 2026-12-01 (integrátor, a felhasználó felhatalmazásával): a befogadás és a munka „mehet”-je; alap: a szerkesztő „Igen, most” szava.
- 2026-12-01 (integrátor, a felhasználó felhatalmazásával): a vakfolt-mondat változatlanul jóváhagyva; a dinamikus kulcsok előtagja a térképen elég; a méret maradjon kb. 14,3 ezer token alatt.
- 2026-12-01 (session, technikai): a térkép sorszámot nem ír, hogy a függvénytörzs szerkesztése ne avassa el (csak név, import, docstring, kulcs vagy sablontábla változása); a tokenszám becslés (karakter/3), a pontos tokenizáló a gépen nem érhető el.
