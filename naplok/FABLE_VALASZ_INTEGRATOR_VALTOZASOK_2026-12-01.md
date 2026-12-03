# A Fable-tanácsadó válasza: a 2026-12-01 délutáni integrátori változások

*Fable 5.2 (claude-fable-5-2), alügynökként, 2026-12-01; csak olvasott (9 olvasó lekérdezés, írás, commit és API-hívás nélkül). A kérdés: `naplok/FABLE_KERDES_INTEGRATOR_VALTOZASOK_2026-12-01.md`. A szerkesztő kérése: „küld ezeket a változásokat a fable tanácsadónak, hogy véleményezze”. Ez tanácsadói vélemény, nem döntés. Jelölés: **[E]** = magam ellenőriztem, **[K]** = a kivonatból vagy a felmérésből vettem át.*

**A legfontosabb javaslat:** a validátor megkeresése előtt ne csak a 413 pár 1.1-beli megléte legyen igazolva, hanem a teljes 568 tételes minta viszonya az 1.1 keretéhez, és az eltérés kezelési szabálya a megnézés előtt legyen leírva. Ha a 4 516 törölt pár véletlenszerűen oszlana el, a 413-ból kb. 3 esne ki (413 × 4 516 / 598 715, saját becslés), tehát a „mind megvan” valószínűleg nem teljesül. A törlés a „pár nélküli magyar szó” (80) és a „kimaradt pár” (55) réteg keretét is megváltoztathatja. A kézirat „igazítása” ma nem újragenerálás: az exportáló az 1.0-ra van drótozva.

## 1. JOHD-verzió és az A3 (1–2. pont)

- **A sorrend jó:** a pénzbe kerülő, nem ismételhető lépés (validátor) elé kerül a két igazolás. Az A3 döntése (csak az 1.2-be) is megáll.
- **Hiány: az exportáló nem tud 1.1-et.** Az `eszkozok/karoli_strong_export.py:64–66,70` fixen az `adat/karoli_strong/`-ot és az `f172/keret.tsv`-t olvassa, a 363–367. sor pedig leáll, ha a keret párszáma nem a csomagé **[E]**. Az 1.1-hez bemenet-váltás és 1.1-es keret is kell.
- **Hiány: a 95,06% nem vihető át.** Az 1.0 keretén mért szám **[K]**; a #172 mintájából kieső névelő- és ʾet-párok miatt újra kell számolni, konfidenciasávval. Hogy hány mintatétel esik ki, nem ellenőriztem.
- **Hiány: a két pár nélküli réteg.** Nem ellenőriztem, hogy a törölt párok szavai az 1.1-ben `betoldas`/`forditatlan` állapotot kapnak-e. Ha igen, a két réteg kerete nő, és a letétben fagyasztott minta (hash: `LEKOTES.md:27`, #762 **[E]**) nem fedi.
- **Hiány: az adat három helyen él.** Az 1.1 csak a #762 ágon van (132 fájl; a mainen és a #763 ágon 0 **[E]**), a kézirat a #763-on, az exportáló a mainen. A felmérés szerint az átállás „a validáció után” történik ([az 1.1-átállás nyitott tétele a #762 ágon] **[K]**), a mai döntés szerint a számok a megkeresés előtt igazítandók. A kettőt egy mondatban össze kell hangolni: melyik ágon készül az 1.1-es kézirat.
- **Hiány: a kézirat két „1.1”-e.** A kiegészítő anyag hordozója és a törléses adat egy definícióra hozandó, a 4 516-os törlés konvencióként megnevezve **[K]**. A kézirat sorait nem olvastam; a keresésem nem adott találatot.
- **Zenodo-1.1:** külső közlés, a szerkesztőé. A verzió-DOI a feltöltésig helyőrző marad a kéziratban.
- **Kockázat: az „érintetlen main” szöveges szabály.** A 365. sor őre csak az exportálót állítja meg, a beolvasztást nem. Javaslat: CI-kapu, amely a beküldésig bukik, ha a diff az `adat/karoli_strong/` vagy az `f172/keret.tsv` alá ír (hogy van-e már ilyen, nem néztem).
- **A harmadik Batch-próba:** a felmérés szerint a Ján 2:8 és a Ján 4:30 oka kulcs-normalizálási hiba (N-F22f), API nélkül pótolható **[K]**. Harmadik fizetős kör előtt az ok javítandó.

## 2. A kulcs neve (3. pont)

- **A CI-t nem érinti:** a `.github/workflows/` egyik fájlja sem hivatkozik a névre **[E]**. A titokkereső értéket keres, a név nem kockázat.
- **A tartalék név kockázata:** ha mindkét változó él eltérő értékkel, nem látszik, melyik kulcs és melyik keret fogy. Javaslat: az új név az egyetlen; ha csak a régi van beállítva, a kód hibával álljon meg, és írja ki a teendőt (a nevet, értéket soha).
- **Két definíció:** `api_koteg.py:55` és `karoli_modern/token_minta.py:49` **[E]**. A PR után egy helyen álljon, a másik importálja. A négy docstring az új nevet kapja.
- **Időzítés:** az egyetlen sürgős fogyasztó (A3) épp elhalasztva; a PR nem sürgős.

## 3. Push előtti hook (4. pont)

- **Mai állapot:** hook nincs. A `core.hooksPath` üres, `.githooks` nincs, a közös `.git/hooks`-ban csak minták vannak **[E]**.
- **Worktree:** a `.git` itt mutatófájl (`gitdir: …/Bible-Study/.git/worktrees/…`) **[E]**, a hookok a közös `.git/hooks`-ból jönnek. Egy telepítés minden worktree-re érvényes, de nem verziózott. A `core.hooksPath` egy követett mappára verziózott, viszont a mappát nem tartalmazó régi ágon némán nincs hook.
- **Gyenge pont: a #951 oka nem kapuhiány volt.** A kapu nem adott eredményt, és a push mégis elment **[K]**. Ezt a hook nem zárja ki, a `--no-verify` ugyanaz a döntés. Kell a szabály is: az eredmény nélküli futás nem zöld.
- **Gyenge pont: a sor.** Az E2–E39 az E28 miatt a gép sorában fut (`push_elott.py:45–47`) **[E]**. A hook ugyanúgy várna, a 600 s-os eszközkorlát megszakítja a pusht, és ez a megkerülésre nevel. A hook csak a jegyzést nézze (ezredmásodperc), jegyzés híján sor nélküli ellenőrzést futtasson.
- **Gyenge pont: az E26 helyben szűkebb.** A többi nyitott PR helyőrzőivel való ütközést csak a CI nézi (`E26_PR_SZAM`; `futtat.py:422–436`), a `push_elott.py` ezt a változót nem adja át **[E]**. Hogy a mai négy piros melyik E26-altípus volt, nem ellenőriztem.
- **Jobb út, sorrendben:**
  1. A négy piros besorolása altípus szerint (helyben fogható-e).
  2. Sor nélküli gyors előszűrő (E26, E27, E30; lapgenerálás nélkül), amely `gh`-val a nyitott PR-okat is lekéri.
  3. A hook csak ezt és a jegyzést hívja.
- **Erősebb alternatíva:** `git push`-ra kötött PreToolUse-hook a követett `.claude/settings.json`-ban. Verziózott, és a `--no-verify` nem kerüli meg. Konfigurációváltozás, ezért a szerkesztő szava kell.
- **Sorrend:** az F244, az ismert bukások listája és a hook mind a `push_elott.py`-t írja; csak sorban mehetnek.

## 4. A mai merge-ek (5. pont)

- **#949 / N258:** elfogadható, mert nem visszaesés (a hamis hely a PR előtt is ott állt), és tételként él a javítás útjával (`NYITOTT_FELADATOK.md:1079`) **[E]**. Nem elfogadható gazda és sorrend nélkül: a Munkamód 5. szerint hamis olvasói tartalom nem vethető el, és „majd egyszer” nincs.
- **Az N258 hibája szélesebb:** a tétel szerint az angol kártyán „2Chr 31:4” marad, a magyaron „2 2Krón 31:14.” áll. A két nyelv így ellentmond egymásnak, és a magyar alak is hibás (kettőzött „2”). Élő lekéréssel nem néztem.
- **#950, `fugg: []`:** a sorrendet a KIZAR és a brief ⛔ lépése tartja **[K]**. Ha a KIZAR csak a párhuzamos futást tiltja, a sorrendet nem, akkor az csak szöveges; a `/kovetkezo` viselkedését nem ellenőriztem.
- **Merge-sorrend:** nulla fájlátfedésnél **[K]** a kis PR-ok előre vétele helyes. A #820 így további main-behozást kap, de ez a kisebb költség.

## 5. Amit nem kérdeztetek

- **Helyőrző a mindig betöltött fájlban:** az `origin/main` `IRANY.md`-jében ma is a döntés helyőrzője áll, a `dontesek/uj/integrator-1201-du-812a31.md` kiosztatlan, a `DONTESEK.md`-ben a döntésre nincs találat **[E]**. A kérdésfájl a `DONTESEK.md`-t nevezi meg forrásnak; a számkiosztás lefutása ellenőrizendő.
- **Napi négy E26-piros:** ez a szabály súrlódását jelzi, nem a sessionök figyelmetlenségét. Ha az F244 az okot megszünteti, a hook haszna kisebb; előbb az F244 hatását érdemes megmérni.

| Javaslat | Ki dönt | Költség |
|---|---|---|
| Mintaszabály előre: mi lesz az 1.1-ből kieső tétellel, és a két pár nélküli réteg keretével | szerkesztő (integrátori javaslattal) | 1 session, 1–2 óra |
| Az exportáló 1.1-es bemenete, 1.1-es keret, a pontosság újraszámolása | szerkesztő szavára session | 1–2 session, 3–5 óra (a keretmunka nem mért) |
| A kézirat „1.1” definíciójának egységesítése és a Zenodo-1.1 tartalma | szerkesztő | 1 session, 1 óra + a feltöltés |
| CI-kapu: az `adat/karoli_strong/` és az `f172/keret.tsv` zárva a beküldésig | integrátor | fél session, 1 óra |
| Kulcsnév: egy név, egy definíció, a régi névnél megállás | session (technikai) | a futó PR-ban, +15 perc |
| A négy E26-piros besorolása, utána sor nélküli előszűrő, a hook csak ezt hívja | integrátor; a `.claude/settings.json` útja a szerkesztőé | 1 session, 2–3 óra, az F244 után |
| „Eredmény nélküli kapu nem zöld” szabály | integrátor (mindig betöltött fájlba csak cserével) | 15 perc |
| Az N258 gazdája és helye a sorrendben | integrátor; új IRÁNY-sor a szerkesztőé | 1 session, 1–2 óra |

*Olvasott: a kérdésfájl; `JOHD_VERZIO_A3_FELMERES.md`; `eszkozok/push_elott.py` (1–60. sor és keresés); `eszkozok/gepsor.py` (1–40.); `eszkozok/karoli_strong_export.py` (350–372. és keresés); `eszkozok/karoli_strong/api_koteg.py` (45–70.); `eszkozok/ellenorzes/futtat.py` (418–440.); `eszkozok/ellenorzes/szabalyok.py` (keresés); `IRANY.md:34`; `NYITOTT_FELADATOK.md:1079`; a #762 ág `LEKOTES.md`-je; `git config`, `git ls-tree`.*

*Integrátori megjegyzés (2026-12-01): az 5. pont első lelete a Fable olvasásakor igaz volt; a számkiosztás azóta lefutott (6064e9d7: a döntés végleges száma DT997), a main `IRANY.md`-je DT997-et mutat.*

*Integrátori megjegyzés 2 (2026-12-01): a „Legfontosabb javaslat” és az 1. pont 3–4. hiánya már rendezett a #762 ágon (DT-döntés a konvenció-egységesítésről, a végleges módszer): a minta 413 valódi párjából 18-at töröl az 1.1 (alap 3/300, túlminta 4/68, nehéz 11/45, csali 0/20), ezek előre rögzített szabállyal kiesnek a fő számból; a két pár nélküli réteg (80, 55) tételeit a törlés nem érinti; a kiértékelő az 1.1 rétegsúlyait és a pár nélküli réteg felső becslését az 1.1 keretén számolja (`eszkozok/karoli_strong_validacio_kiertekel.py`, #762). A kézirat 1.1-es számai a terv szerint a validáció után készülnek; a DT997 ezt helyesbítve rögzíti.*

## Javaslattábla (F255)

*Az F255 illesztette be, a fenti szöveg változatlan; az állapot forrása a repó (origin/main 65f4080f), a bizonyíték nélküli és a bizonytalan sor `N-F255a`: döntésre vár; lista: `naplok/F255_fable_javaslatok_bizonyitek_nelkul.md`.*

<!-- JAVASLAT-MUTATO -->
| # | javaslat | állapot | bizonyíték |
| --- | --- | --- | --- |
| I1 | A validátor megkeresése előtt rögzíteni a minta viszonyát az 1.1 keretéhez és a kieső tételek sorsát. | DT997 | DT997: „az előre rögzített szabály szerint” |
| I2 | Ellenőrizni, hogy a törlés megnöveli-e a két pár nélküli réteg keretét. | DT997 | DT997: „a törlés nem érinti” |
| I3 | Az exportáló 1.1-es bemenetet és keretet kapjon. | DT997 (a validáció utánra) | DT997 |
| I4 | A 95,06%-os pontosság újraszámolása az 1.1-re, konfidenciasávval. | DT997 (a validáció utánra); N219 | DT997; N219 |
| I5 | Egy mondatban rögzíteni, melyik ágon készül az 1.1-es kézirat. | N-F255a (I5) | bizonytalan: a DT997 az időpontot rögzíti, az ágat nem |
| I6 | A kézirat két „1.1”-ét egy definícióra hozni. | N-F255a (I6) | bizonytalan: a konvenció-döntés helyőrzője csak a johd-validacio ágon áll |
| I7 | A Zenodo-1.1 DOI a feltöltésig helyőrző a kéziratban. | N-F255a (I7) | nincs bizonyíték |
| I8 | CI-kapu zárja a Károli–Strong 1.0 adatútvonalait a beküldésig. | N-F255a (I8) | nincs bizonyíték |
| I9 | Harmadik fizetős Batch-kör előtt a kulcs-normalizálási hiba javítása. | DT997 (az A3 versei csak az 1.2-be) | `NYITOTT_FELADATOK.md` N-F22f |
| I10 | Az API-kulcsnak egyetlen neve legyen; a régi névnél a kód hibával álljon meg. | lezárva: 4f1f7d7e (PR #954) | a commit üzenete |
| I11 | A kulcsnév egy helyen definiálva, a többi importálja. | lezárva: 4f1f7d7e (PR #954) | `tokenek.py` `KULCS_VALTOZO` |
| I12 | Push-kapu sorrendben: az E26-pirosak besorolása, sor nélküli előszűrő, a hook csak ezt hívja. | DT1004 (a próbalapig szünetel) | DT1004: „a push előtti hook … szünetel” |
| I13 | Erősebb alternatíva: PreToolUse-hook a `git push`-ra. | N-F255a (I13) | bizonytalan: csak a DT1004 általános szüneteltetése vonatkozhat rá |
| I14 | Az eredmény nélküli kapufutás nem számít zöldnek. | N-F255a (I14) | nincs bizonyíték |
| I15 | Az N258 kapjon gazdát és helyet a sorrendben. | N-F255a (I15) | bizonytalan: az N258 él, gazda és sorrend nélkül |
| I16 | Ellenőrizni, lefutott-e a számkiosztás. | lezárva: 6064e9d7 (DT997) | a commit a helyőrzőt DT997-re számozta |
| I17 | A push-hook előtt mérni az F244 hatását az E26-pirosakra. | N-F255a (I17) | nincs bizonyíték |
<!-- /JAVASLAT-MUTATO -->
