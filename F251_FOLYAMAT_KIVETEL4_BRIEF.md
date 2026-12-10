---
feladat: 251
cim: A negyedik kivétel: lapgen-tesztsor kapu, Explore és /code-review a folyamatban, jegyzetfájlok és leltár a repóban
kod: FOLYAMAT_KIVETEL4
tipus: feladat
fazis: folyamat
munka: folyamat
modell: opus
sav: SYSTEMS
allapot: fut
alap: origin/main
merce_vakfolt: a tesztsor-kapu csak a futás bukásneveit veti össze az ismert listával, azt nem, hogy egy listás teszt más okból bukik-e (a minta szűkíti); a code-review kapu a jelentés szakaszának meglétét méri, nem a lelet-kezelés minőségét; a leltár név szerint egyeztet, tartalom szerint nem
szerkeszto_szava: „menjen” / „mehet!” / „de ezeket a folyamatainba épitsük be” (2026-12-01, chat; IRANY.md negyedik kivétel)
ad: a lapgen-tesztsorban új bukás megállítja a push-t (alapvonal: adat-lista); a gazda a kódot Explore alágenssel olvassa, a nehéz kör PR-ján a független ellenőr előtt `/code-review high` fut, a jelentésben gépileg mért szakasszal; a jegyzetmappákban maradt tartalmi fájlok a `naplok/`-ban; a leltár-szkript a cseréknél jelzi, ha valami kint maradt
kovetkezo: három kis PR (1: tesztsor-kapu; 2: Explore + code-review a folyamatban; 3: jegyzetfájlok + leltár-szkript), mindegyiken /code-review high és független ellenőr, merge-kérés az integrátornak
olvas: [IRANY.md, MUNKAMENET.md, eszkozok/ismert_helyi_kapu.py, eszkozok/push_elott.py, eszkozok/lapgen/tesztek/futtat.py, .claude/commands/kovetkezo.md, BRIEF_SABLON.md]
ir: [eszkozok/lapgen_teszt_kapu.py, eszkozok/teszt_lapgen_teszt_kapu.py, adat/lapgen_ismert_bukasok.tsv, adat/terv_lepesek.tsv, adat/SEMA.md, eszkozok/push_elott.py, .github/workflows/ellenorzes.yml, MUNKAMENET.md, CSAPDAK.md, .claude/commands/kovetkezo.md, BRIEF_SABLON.md, eszkozok/feladatok.py, eszkozok/teszt_feladatok.py, eszkozok/jegyzet_leltar.py, eszkozok/teszt_jegyzet_leltar.py, adat/jegyzet_leltar_kivetelek.tsv, naplok/, naplok/F251_jelentes.md]
fugg: []
nem_fugg: [292, 294]
---

# F251_FOLYAMAT_KIVETEL4_BRIEF.md — A negyedik kivétel négy része

*FELADATOK #251 · Modell: opus · v1 · 2026.12.01*

## 1. Cél
Az `IRANY.md` negyedik kivétele (DT1004 alól): ma háromszor jött öröklött lapgen-tesztbukás, és a gazda-csere betájolása cserénként kb. 64 ezer token. A négy rész ezt gépi kapuval és folyamatlépéssel zárja: (1) a lapgen-tesztsorban nincs új bukás (D48 2.); (2) a kódolvasás `Explore` alágenssel, a nehéz kör PR-ján `/code-review high` a független ellenőr előtt; (3) a session-jegyzetmappákban maradt tartalmi fájlok a repóba; (4) leltár-szkript a cserék lépései közé.

## 2. Hatókör
Benne:
1. **Tesztsor-kapu:** `eszkozok/lapgen_teszt_kapu.py` a gép sorában futtatja a lapgen-tesztsort, a bukásokat az `adat/lapgen_ismert_bukasok.tsv` alapvonalával veti össze (az `ismert_helyi_kapu.py` mintájára: a lista csak a `main`-en mért bukással bővülhet), új bukásnál 1-gyel lép ki; a `push_elott.py` teljes kapuja lapgen-érintő diffnél futtatja (csak helyi, mint az olvasó-tesztek); a `terv_lepesek.tsv` Z10 sorának állapota a 2. kapura.
2. **Explore + `/code-review`:** `MUNKAMENET.md` „Az ellenőrzés lépései” és „Generátor-tények”, `.claude/commands/kovetkezo.md`; gépi kapu: a nehéz kör (`teljes` szint) jelentésében kötelező „Code-review” szakasz (`feladatok.py ellenoriz`, a 251-es feladattól). DT944/DT952: a mindig betöltött fájlba új sor csak régi rövidítésével; benne az F250 két új sorának ellentételezése.
3. **Jegyzetfájlok:** a leltár szerinti tartalmi fájlok másolata a `naplok/`-ba (218c mérések, Z13-felmérés, gy1-mérés, a 3. gyökér PR1/PR3 jóváhagyási listái, `JOHD_VERZIO_A3_FELMERES`, a két olvasó-lekérdezés jegyzet a meglévővel összevetve, F243 tanulság-tervezet, ágtakarítás); a futó gazda és az integrátor jegyzetei maradnak; törlés nincs; titokkeresés.
4. **Leltár-szkript:** `eszkozok/jegyzet_leltar.py` (UTF-8 wrapper, TSV-szabály) és a helye a „Lépéshatári átadás” lépései közt.

Nincs benne: az `eszkozok/lapgen/` bármely fájlja (a tesztek sem; a generátor gazdája a 218c, a Z13 PR épp ezeket a bukásokat rendezi); a jegyzetmappák törlése.

## 3. Elfogadási feltételek
Mindhárom PR a main-en zöld CI-vel, független ellenőri jelentéssel és code-review szakasszal (`naplok/F251_jelentes.md`); a jelentés első sora a szerkesztő szava és a mért lelet (hány fájl került be, hány maradt kint, az alapvonal bukásszáma).

## 4. Döntésnapló
- 2026-12-01 (integrátor, a felhasználó felhatalmazásával): a négy rész indítása; alap: a szerkesztő „menjen”, „mehet!”, „menjen / de ezeket a folyamatainba épitsük be” szava (IRANY.md negyedik kivétel).
- 2026-12-01 (integrátor, a felhasználó felhatalmazásával): a befogadás „mehet”; a szerkesztő szava a perjel miatt kettévágva, a vakfolt szó szerint elfogadva. Az (1) most, a mai main 20-as alapvonalával, a Z13 előtt; feltételek: (a) a lista sora a mért fejet és a bukás mintáját hordozza; (b) a lista csökkenése és a teszt eltűnése nem bukás, csak jelzés; (c) a lapgen-futás a gép sorában; (d) a PR-leírásban: a Z13 PR a beolvadása után a saját javította teszteket kiveszi a listából.
