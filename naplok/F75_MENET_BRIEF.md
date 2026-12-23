# F75: közös brief a felhős és a helyi menetekhez

*Kelt: 2026-12-23. Írta: a tanulmány-szál kapitánya (`claude-opus-5-6`). Alap: a szerkesztő, 2026-12-23: „Igen, induljon a 22 task így, egy új kapitány irányitása alatt”. A terv: `naplok/F75_TERV_2026-12-23.md`; a 0. szakasza az irányadó. Egy session egy taskot visz; a task nevét az indító prompt adja.*

## A. Minden taskra

1. **Modell-ellenőrzés, az első lépés.** Írd ki a tényleges modellnevedet. TM-task: csak Opus. TG2.1 és TK1.1: Opus vagy Sonnet. Más modellnél nem dolgozol, nem commitolsz, egy mondatban jelzed, és megállsz.
2. **Amit olvasol:** `CLAUDE.md`; a tervből a 0., a 2., a 3. és az 5. szakasz, meg a 9.2 táblából a saját task sora; a 9.2-ben megnevezett bemenet. Az `irhato` oszlop a teljes írási jogod: mást nem írsz, a briefeket, az `IRANY.md`-t és az `adat/terv_*.tsv`-t sem.
3. **Ág:** `claude/f75-<task kisbetűvel, pont helyett kötőjellel>` (pl. `claude/f75-tm1-1`), friss `origin/main`-ről. Ha a környezet saját ágnevet ad, azon dolgozol, és a nevét a jelentésbe írod. A `dontesek/uj/` fájl neve a saját ágad neve a `claude/` nélkül, akkor is, ha a terv más nevet ír.
4. **Helyőrző:** csak a terv 5. pontjában a taskodhoz rendelt betű (E26).
5. **Kapu.** A `futtat.py` előtt az ág behozza a main-t (terv, 3. pont). A PR előtt egyszer a teljes `python eszkozok/push_elott.py`. A push külön hívás, és csak zöld kapu után megy. Sekély klónban az E27 és a `teszt_lepes_jelzes.py` hamisan bukik: a kaput külön, szűretlen klónban futtasd, 2026-11-20-ig visszamenő előzménnyel (`naplok/USZ_VERSSZAM/jelentes.md` 6. pont).
6. **Commit és PR.** Magyar üzenet UTF-8 fájlból, a végén a tényleges modelled `Co-Authored-By` sora. A PR leírásának első sora: `Mérce: … · Állapot: … · Következő: … · Akadály: …`. Ha a PR-t nem tudod megnyitni, a pusholt ág is elég; a kapitány megnyitja. **Merge soha nem a tiéd**, és ellenőrt sem indítasz: a független ellenőrzés a kapitányé.
7. **Megállás, kérdéssel:** hatókörbővítés; tartalmi döntés, amelyet sem az audit, sem a terv nem ad meg; adattáblában is álló hibás érték; bármi, ami az `adat/jeloltek.tsv`, az `eszkozok/general.py` vagy az `eszkozok/ellenoriz.py` írását kívánná. A kérdést olvasói mondattal, ajánlással írd le a záró üzenetedben; ami a kérdéstől független, azt előbb befejezed.
8. **Záró üzenet**, legfeljebb 8 sor: ág és PR; tényleges modell; leletenként javítva vagy meghagyva; a kapu eredménye; ami nem sikerült vagy nincs igazolva.

## B. A tanulmánymenetek (TM)

1. **Egy kéz.** A teljes tanulmányt elolvasod, és ha van, a `genezis/naplok/` hozzá tartozó naplóját is. Prózát író alágens nem futhat, olvasó igen.
2. **A leletek:** `F75_TANULMANY_JAVITAS_BRIEF.md` 2. szakasz (a menet sora és a 10 szabály) és `naplok/TANULMANY_AUDIT_ugynok.md` (a tanulmányod ELTÉRÉS- és RÉSZBEN-sorai). A leletet a szövegében keresed, nem a sorszámán, és a teljes fájlban: a párja máshol is állhat (terv, 2. pont, 4. lelet).
3. **Az első commit a menetnapló**, első sorában a tényleges modellnévvel, alatta a leletek listája.
4. **Adat csak lekérdezésből**, a saját proveniencia-sorával, a tanulmányban és a naplóban is. Ha nem futott lekérdezés: `manual`.
5. **Név csak forrással.** A név nélküli vitás oldal képviselőjét a `naplok/TANULMANY_JAVITAS_FORRASLAP.md` adja. Ha ott nincs szövegmagyarázó, tudós, rabbinikus vagy egyházatyai hang, az állítás kimarad. Emlékezetből nevet nem írsz.
6. **Sod:** levezetés a P/R/D megfelelő pontjára, vagy feltételes alak („Ha …”); ha egyik sem megy, az állítás kikerül. Új Sod-tartalom nincs.
7. **A nevesített tanítók és az egész „Alkalmazás és tanítványság” rész kikerül** (a szerkesztő, 2026-12-23). A szabály, a szerkesztő döntései és a menetenkénti kiegészítő leletek a `naplok/F75_IRANYITAS.md`-ben állnak: elolvasása kötelező, és ahol eltér, felülírja a briefet, a T0-t és a forráslapot.
8. **Csak a leletek és a 7. pont javul.** Más hibát a naplóba írsz, javítás nélkül. A megérintett soron az E8, az E12 és az E13 is rendben van, és a Strong-szám négyjegyű.
9. **Verziósor** a fejlécben: `*v<n> — <dátum> (F75, <menet>. menet: …)*`, a javított leletekkel.
10. **Kész:** minden lelet javítva, vagy a naplóban indokoltan meghagyva; a `futtat.py` a tanulmányon 0 HIBA; a teljes kapu zöld.
