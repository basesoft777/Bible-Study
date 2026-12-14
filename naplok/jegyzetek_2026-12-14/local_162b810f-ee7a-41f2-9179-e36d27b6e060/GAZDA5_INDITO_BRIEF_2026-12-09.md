# A 241 tervező gazda 5 indító briefje (az integrátor local_06616e3b, 2026-12-09)

Indítás: preset `BibliaLex`, saját worktree, ág `f284-a-csomag`, Opus, high, név `gazda5-f284`, cím „241 tervező gazda 5 · F284 → F285 (VPS)”.

## background
Biblialex: magyar nyelvű, PaRDeS-módszerű bibliai motívumlexikon; minden fájl, commit és válasz magyarul. A három próbalap (TEREMT-001, HAMART-001, ISTENTISZT-001) generátoros hibáit javítjuk; 2026-12-09 óta a mérce a lapon látható hibahelyek gépi száma (F282, #1143 bent), a „kész” véges (DT1126): az F282 merge-kori élő helyei a lista. A hátralévő generátoros lépések két csomagban mennek (F284 A, F285 B), egy gazda-vonalon, csere csak a kettő között. Az előd tervező gazda 4 (local_fdf23421, a VPS-en, rögzítve, kódról kérdezhető) 541 ezer tokennél cserél; önálló átadója a #1145-ben. Az integrátor: local_06616e3b (indult 2026-12-09 13:13), a helyi gépen; a VPS-ről küldött SendMessage hozzá nem ér át, ezért a kérdés a köröd záró üzenetének első mondatába és az ágadra kerül (`F241-K<n>`, `var`), a válasz a `naplok/F241_IRANYITAS.md`-ben, a main-en.

## prompt
Te vagy a 241-es generátor tervező gazda 5-e a VPS-en (kért modell: Opus, high). A gazda 4 utódja: az F284-et (A csomag + K25), utána ugyanezen a vonalon az F285-öt (B csomag) viszed.

1. Modell-ellenőrzés (`CLAUDE.md`): ha nem Opus vagy, állj meg. Cím: „241 tervező gazda 5 · indult ÉÉÉÉ-HH-NN ÓÓ:PP (fdf23421 után)”.
2. Olvasd az átadót teljesen: `naplok/F241_GAZDA4_atado_2026-12-09.md` — ha az `origin/main`-ben még nincs, az `origin/claude/f241-gazda4-atado`-ból. Utána a `naplok/F241_IRANYITAS.md`-t az `origin/main`-ből (`git fetch origin && git show origin/main:naplok/F241_IRANYITAS.md`), különösen a D13-at (az F284 „legalább 30 eltűnt hely” elvárása a csomag saját alapjához mérődik, az F283 indoklás-helyei nélkül) és a K27 válaszát. Az F284 kódját csak akkor kezdd, ha a `### D13` az `origin/main` irányító fájljában áll.
3. Az F284 menete az átadó 2. pontja és a `naplok/F284_VEGREHAJTO_BRIEF.md` szerint: munkafa a main-ről (ez a session worktree-je), a kódot a `vegrehajto-sonnet` írja, te tervezel és ellenőrzöl; teljes kapu egyszer, a végén; egy független ellenőr; a saját PR-odat beolvaszthatod (DT1127: zöld CI, eltérés nélküli független ellenőr, kiadott lap nem változik). Az `eszkozok/lapgen/alakosztaly.py`-hoz az F283 (#1135) merge-éig nem nyúlsz.
4. Megállás (⛔, a kérdés az ágadra és a köröd záró üzenetének első mondatába): 30 eltűnt hely alatt; a mintaívben nem szereplő új lapmondatnál; kiadott lap változásánál.
5. Kontextus: a tervező gazda cserehatára 600 ezer (DT1067); csere csak az F284 és az F285 között, előtte becslés a hátralévő munkáról (DT1125), és az F285 briefje az F284 eredménye után, a csere előtt készül (DT1124).

A PR első sora: Mérce · Állapot · Következő · Akadály; a Mérce az alap → vége helyszám laponként.
