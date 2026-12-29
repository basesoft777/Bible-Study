# F241: a számkiosztó robot a próza-ujjlenyomatokat is frissíti (2026-12-29)

**Mért lelet:** 43/43 ujjlenyomat — a 2026-12-28-i számkiosztás újrajátszásakor a robot által írt `adat/proza_forras.tsv` bájtra azonos a kézi javításéval (`16e442f1a`).

*Gazda: claude-opus-5-6; kódolás: `kodolo-sonnet` (Sonnet 5.6). Lap nem generálódott, a VPS gépsora nem volt használva.*

**A szabály.** Az `eszkozok/szamkiosztas.py --ir` egy hash-t csak akkor ír át, ha a sor a csere előtt friss volt (az E41 saját számítása szerint), és a hash-elt forrássorok a csere után pontosan a régi sorok számcserélt alakjai. Minden más elavulás piros marad, és `FIGYELMEZTETES` sort kap. Az E41 szabálya nem változott: a `proza_allitas.py`-ban a `hash` viselkedésazonosan ketté lett bontva (`darabok` + `hash`).

**Mérés** (a `3e0fa9e8a` fej ideiglenes másolatán, a teljes, 861 soros táblával):

| Eset | Csere előtt | Frissített | Eltérés a kézi táblától |
|---|---|---|---|
| csak számcsere | 861 friss, 0 hiba | 43 | 0 sor |
| számcsere, és egy `adat/jeloltek.tsv`-sor (HAMART-001, 2Kir 17:22-23) szövege is megváltozott | 5 elavult | 38 | 5 sor: a megváltozott sorra épülők, a régi hash-sel, mind figyelmeztetve |

Proveniencia: scope=proza_forras.tsv teljes tábla a 3e0fa9e8a fejen | forras=`szamkiosztas.py --ir --gyoker <másolat>`, `diff` a 16e442f1a táblájával | ts=2026-12-29.

**Teszt:** `eszkozok/teszt_szamkiosztas_ujjlenyomat.py`, 10 eset, a CI „Szabaly-tesztek (2/2)” lépésében (K30). Mutációs próba: a „friss volt előtte” feltétel nélkül a b) eset bukik, a sorok összevetése nélkül a c) eset.

**Workflow:** a `feladatok.yml` nem változott. A `git add -u` a követett `adat/proza_forras.tsv`-t is felveszi, a robot jogosultsága ugyanaz.

**Korlát:** a frissítés csak a számcserére szól. Ha a futás egy későbbi lépése (generált nézet, brief-lezárás) írna át próza-forrást, az piros maradna; a 2026-12-28-i futásban ilyen nem volt.

## Független ellenőrzés — 1. ellenőrzés

*A gazda megjegyzése: a jelentés szó szerinti, egyetlen eltéréssel: az A2 sorban a nyitott tétel jele kötőjellel áll (N-F241-uvg), mert a repóban még nem definiált helyőrzőt az E26 kapu nem engedi. A 43/43-as újrajátszást a gazda futtatta (l. „Mérés”).*

TISZTA

Brief: SZAMKIOSZTO_UJJLENYOMAT_brief.md · tartomány: `e500e14ca7a24b79c265c8f2ffba679b740baf89..784f4da951628d99763fc2a142a849f5d31692c3` · szint: teljes · PR 1552

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 0. modell | OK | `.claude/agents/fuggetlen-ellenor.md:5` | tényleges: Opus 5.6 (claude-opus-5-6); kért: `opus`. A diff adattáblát, `modell` mezőt nem ír. |
| 0. a jelentés modelladata | NEM ELLENŐRIZHETŐ | `naplok/F241_SZAMKIOSZTO_UJJLENYOMAT_jelentes.md:5` | „kódolás: kodolo-sonnet (Sonnet 5.6)”: a diffből nem igazolható |
| CI | NEM ELLENŐRIZHETŐ (függőben) | – | `gh run view 52491135972 --json headSha,status,conclusion,jobs`: a headSha egyezik; `in_progress`. Kész és zöld: e1, e2_e37, tesztek_1, tesztek_2, gyokerok, titokkereses, ellenorzes; a `feladatkovetes` még fut. A sablon-osztalykapu és a lepes-jelzes zöld. |
| code-review | OK | – | `code-review medium 1552`: nincs lelet (`[]`) |
| Feladat 1 (ugyanabban a commitban frissít) | OK | `eszkozok/szamkiosztas.py:544-553` | a csere után, a commit-lépés előtt ír; csak az 5. mezőt (388–400. sor) |
| Feladat 2 (más elavulás piros marad) | OK | `eszkozok/szamkiosztas.py:352, 382-387` | két feltétel együtt: a csere előtti hash egyezik, és a csere utáni sorok azonosak a régi sorok `_csere_szoveg` szerinti alakjával |
| Feladat 3 (tesztek) | OK | `eszkozok/teszt_szamkiosztas_ujjlenyomat.py` | `python eszkozok/teszt_szamkiosztas_ujjlenyomat.py`: 10 teszt, OK (12,7 s). a) csak számcsere, b) és c) valódi változás, j) a 2026-12-28-i eset. A j) két sora valódi: `git diff 7c9a677ba 16e442f1a -- adat/proza_forras.tsv`: HAMART-001 2Móz 32:7 `8c0d5d44…→0aadb18c…`, ISTENTISZT-001 1Móz 1:5 `2c742fbf…→1cf3dfc1…`, mint a tesztben |
| Meglévő teszt | OK | `eszkozok/ellenorzes/tesztek/test_szamkiosztas.py` | 58 teszt, OK (229,7 s) |
| Feladat 4 (a commitba kerül) | OK | `.github/workflows/feladatok.yml:162` | `git add -u`; a tábla követett fájl (`git log -- adat/proza_forras.tsv` adja a commitjait) |
| Kérdés 1: lazul-e az E41 | OK (nem) | `eszkozok/proza_allitas.py:2203-2225` | a `hash` törzse szétbontva: a sorszűrés, a hibaágak, a rendezés és az összefűzés azonos; a `szamol`, a `frissesseg` és a `kapu` nem változott. Azonos bemenetre azonos hash vagy azonos hiba. |
| Kérdés 2: frissít-e valódi adatváltozás mögött | OK (nem találtam ilyen utat) | `eszkozok/szamkiosztas.py:334-401` | végigvett utak: előre elavult hash; csere közbeni más változás; a beolvasztás által átírt `DONTESEK.md` (a pillanatkép utána készül, az eltérés piros marad); a csere után bővülő kulcstalálat (a sorlista eltér, piros); kihagy-jelölésű sor; ismételt kulcs; árva állítás. Mind piros marad, vagy helyesen számol. |
| Kérdés 3: megakadhat-e a számkiosztás | OK, egy szűk esettel (l. a megjegyzést) | `.github/workflows/feladatok.yml:172`; `eszkozok/szamkiosztas.py:398` | (a) a `RuntimeError`-ág nem érhető el: az `ujak` sorai csak az 5. mezőben térnek el. (b) hibás vagy hiányzó tábla: figyelmeztetés, ill. kihagyás, nem kivétel. (c) import: a behúzott modulok a szabványos könyvtárat és a repó saját moduljait használják, és az `olvasoi_kapu.py` ugyanebben a workflow-ban eddig is futott (`generalt_nezetek.py:656`). (d) a `git pull --rebase` ütközési felülete nő. |
| Kérdés 4: jogosultság | OK (nem bővül) | `.github/workflows/feladatok.yml` | `git diff --numstat base head -- .github/workflows/feladatok.yml`: üres; a tábla a commitba kerül (l. Feladat 4) |
| Kérdés 5: fogják-e a tesztek a hibás megvalósítást | OK | `eszkozok/teszt_szamkiosztas_ujjlenyomat.py:136-174, 212-223` | kódolvasással: a „friss volt előtte” feltétel nélkül a b), a sorösszevetés nélkül a c), az újrarendezés nélkül a g) bukik; az ítéletet az E41 saját `frissesseg` függvénye adja. Mutációt magam nem futtattam (a szerep nem ír kódot). Fedetlen: a `dontesek/uj/` beolvasztásával együtt futó eset ebben a tesztfájlban. |
| Teszt a CI-ben | OK | `.github/workflows/ellenorzes.yml:475-478`; `eszkozok/push_elott.py:144` | a K30 a kilépési feltételben áll; a tesztek_2 job zöld |
| Mért lelet: 43/43 | NEM ELLENŐRIZHETŐ (részben igazolt) | `naplok/F241_SZAMKIOSZTO_UJJLENYOMAT_jelentes.md:3` | a kézi javítás 43 sora igazolt (`git diff --numstat 7c9a677ba 16e442f1a`: 43/43; HAMART-001 23, ISTENTISZT-001 20), a tábla 861 sora is; a teljes újrajátszást a megengedett parancsokkal nem futtathattam, a teszt 2 sort fed a 43-ból |
| A1 | OK | a jelentés 16. sora | a mérési állítás mellett proveniencia-sor áll |
| A2 | NEM ELLENŐRIZHETŐ | – | a brief N-F241-uvg tételét a munkafa `.md` fájljaiban és a számnaplóban nem találtam (Grep: 0 találat); az állapota a repóból nem látszik |
| A3–A6 | nem érintett | – | a diffben nincs tartalmi réteg |
| 1. Kiszűrt vagy törölt sorok | OK | – | 0 adatsor; a diff `.tsv`-t nem érint |
| 2. Kulcstartomány-lefedettség | OK | `adat/proza_forras.tsv` | az eszköz a teljes, 861 soros táblát nézi, a cserében érintett forrásfájlokra szűrve; Strong-tartomány nincs |
| 3. A „nulla-diff” hatóköre | OK | – | az E41-re: a hash-számítás azonos. A robot kimenetére nem: az `adat/proza_forras.tsv` hash-mezője ezután a gépi commitban változhat. |
| 4. Adattábla sorszáma | OK | – | `git diff --numstat base head -- adat konkordancia`: üres; Δ = 0 minden táblán, bontási napló nem kell |
| 5. Megállási pontok | OK | – | az E41 nem lazult, a jogosultság nem bővült, új tesztfájlba írt (a `test_szamkiosztas.py` nem változott); lapot a diff nem érint |

ELTÉRÉS nincs.

Megjegyzés (nem eltérés, a 3. kérdésre): ha a robot futása közben másik PR olvad be, amely az `adat/proza_forras.tsv` ugyanazon vagy szomszédos sorát írja, a `git pull --rebase` ütközhet, és az a futás push nélkül megáll. Eddig ez a tábla csak akkor volt a gépi commitban, ha maga is helyőrzőt tartalmazott. A kockázat eddig is fennállt a többi cserélt táblán (pl. `adat/jeloltek.tsv`); a másik PR pushára induló, sorban álló futás a main friss csúcsáról újra kioszt. Téves hash ebből nem lesz: a rebase utáni eltérést az E41 pirosnak jelzi. Futtatva nem próbáltam, a workflow olvasásából következik.
