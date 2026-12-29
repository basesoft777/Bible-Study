ELTÉRÉS: 10 tétel

Brief: `KIADAS_gazda7_brief.md` (két MÓDOSÍTÁS-sal). Tartomány: `e187a36508a02849e16527cf67496e38f1410643..fc63ff56e350cba72a7d2b63487499b196738c8a`. Szint: teljes (a bemenet nem adott szintet). PR: #1554, a feje fc63ff56e.
Modell: kért `opus`, tényleges `claude-opus-5-6`; egyezik.

**A munkafa ellenőrzés közben elmozdult.** 19:21-kor három új, még nem pusholt commit került rá: 3a592fa1b (UTF-8 wrapper), ea8ef0d3f (a CI hash-őre az F217 elé), 40e9df9d6 (DT-F241dor, DT-F241dos). Ezek a tartományon kívül vannak. A diffjüket elolvastam, CI még nem futott rajtuk. A 2. és a 3. tételt ezek javítják, az 1.-t nem.

## A kiadást (a merge-et) megállító tételek

1. **A lapgen-tesztsor új bukást ad.** `eszkozok/lapgen/tesztek/teszt_futas.py:69` (a mai fejen :74), `Befagyasztas.test_gk30_befagyasztott_repon_kivuli_kimenetbe_fut`. A teszt a két mintalap (HAMART-001, ISTENTISZT-001) között keres befagyasztottat, a 6c86cf89e viszont mindkettőt feloldotta. A bukás nincs az `adat/lapgen_ismert_bukasok.tsv`-ben, ezért az F251 ÚJ BUKÁS-nak veszi, és a DT-F241doq szerint az F251 a merge feltétele. A párja (`test_gk30_az_eles_repoban_a_befagyasztott_minta_kimarad`) zöld, de már semmit nem mér: a ciklusa egyszer sem ér el állításig. A két megnevezett osztály (`Celnev`, `G01Mod`) futtatása ezt nem mutatja. Javaslat: a két próba még befagyasztott motívumot vagy fixtúrát használjon, és a második is bukjon, ha nincs mintája.
2. **A CI piros a PR fején: F243 K2.** A `teszt_futas.py`-ból hiányzik az UTF-8 wrapper. A 3a592fa1b javítja; push és új CI kell.
3. **A CI piros a PR fején: F218 hash-őr.** Helyben, a commitolt lapon 211 sor egyezik, 0 eltér; a CI-ben az őr az F217 újragenerálása után fut. Az ea8ef0d3f a lépést az F217 elé teszi (a diffje tiszta áthelyezés); push és új CI kell.

## Kiadás után is javítható tételek

4. **A `/lap-javit` előnézete a két átállt lapra a régi generátor lapját mutatja.** `eszkozok/lap_javit_proba.py:63` és `eszkozok/glossza_lexikon_forditas.py:224` kódba írt `lexikon_regi`. Élő hívók: `.claude/commands/lap-javit.md:49`, `MUNKAMENET.md:93` és `:108`. A szerkesztő így nem a megjelenő lap előnézetét hagyná jóvá. A két lap első lapjavítása előtt javítandó. Nyitott tétel nincs róla.
5. **A `nulladiff.sh` a két élő lapot már nem méri.** `eszkozok/nulladiff.sh:143` mindkét oldalon a régi generátort futtatja; az új generátor változására is RENDBEN-t adhat. A feloldás előtti alapnál fordítva: az alap oldalon a két lap befagyasztva kimarad, a fej oldalon újraíródik, ez hamis eltérés.
6. **A régi generátor felülírhatja a két új lapot a munkafában.** `general.py --cel lexikon_regi --ir` és `--cel mind --ir` csak a befagyasztott lapot hagyja ki (`lexikon_general.py:10074`, `:10092`), az átálltat nem; a `lapgen/fo.py:227` hibaüzenete éppen ide küldi a hívót. A main Actiont nem érinti.
7. **Az `--ir` és az `--ellenoriz` az átállt lapokra hatástalan.** A `general.py:1969` ága egyiket sem olvassa; az `--ellenoriz` repón kívüli `--kimenet`-tel összevetés nélkül 0-val tér vissza. Az N-F241uvn csak az `ellenoriz.py` három tanácsát rögzíti; kimaradt belőle: `MUNKAMENET.md:94`, `sablonok/6_PaRDeS_lexikon_oldal_sablon.md:23` és `:69`, `sablonok/10_PaRDeS_U3_proza_prompt_sablon.md:80`.
8. **A `lexikon_ket_ut_meres.py` a két lapra hamis eltérést ad.** Az 52. sor `--mod kiadas` nélkül hívja az új generátort, és a kiadás módú commitolt laphoz méri. CI vagy más szkript nem hívja.
9. **A `teszt_f212_cs3.py` bukik** (`test_a_repo_hetet_fagyaszt`: az ISTENTISZT-001-et befagyasztottnak várja). Az alapon is bukott (ott a HAMART-001 volt a többlet), és sem a CI, sem a `push_elott.py` nem futtatja. Nem ez a kiadás okozta, de az elvárt lista most igazítható.
10. **A változásjegyzék egy javított hibafajtát nem nevez meg.** A visszatett szakasz azt kéri, hogy a jegyzék „ezeket tételesen nevezze meg”. A „csoport szava (…)” ismétlés 56 sorból 0-ra csökkent, a 3. kiadás sora ezt nem említi. A sorban álló állítások igazak. A pótlása lapbemenet: új generálást és új nézést kérne, ezért a következő kiadásba való.

## Táblázat

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 0. Modell | OK | `.claude/agents/fuggetlen-ellenor.md:5` | kért `opus`, tényleges `claude-opus-5-6`. A `szamlalo_meresek.tsv` új sorai `claude-sonnet-5-6`-ot írnak; ezt a naplóból nem tudom igazolni |
| 1. A diff hatóköre | OK | – | `git diff --numstat`: 41 fájl; `git diff --stat -- lexikon nyilt_mag motivumlog generalt_proba`: üres. Idegen változás nincs; az öt brief csak az archivált tanítói fájl útját cseréli |
| 1. Archiválás | OK | `archivum/ISTENTISZT-001/ISTENTISZT-001_tanitoi_kereses.md:1` | átnevezés ARCHÍV fejléccel, az `olvas`/`ir` mezők ugyanabban a commitban (eb10a6ea5). Régi út még az F11, F127, F130 brief törzsében és három lezárt döntéssorban áll, történeti szövegként |
| 2. `kiadasok.tsv` | OK | utolsó két sor | HAMART-001 3, ISTENTISZT-001 2, 2026.12.29, két modell; más sor nem változott |
| 2. `lap_atnezesek.tsv` | OK | utolsó két sor | idézet: „Mindkét lap kiadható, a nyilatkozat mehet.”; szó szerint egyezik a brief alap-sorával. `git merge-base --is-ancestor eb10a6ea5 fc63ff56e`: igaz. Csak merge-committal marad igaz a mainen (a PR leírása kimondja) |
| 2. `lap_befagyasztas.tsv` | OK | – | csak a két sor törlődött, hét maradt |
| 2. `motivumok.tsv` | OK | – | csak a verzió (v3→v4, v4→v5) és a dátum; a 6 `proza_forras.tsv`-lenyomat ezt követi, a próza-kapu zöld |
| 2. Változásjegyzék, HAMART-001 | ELTÉRÉS (10.) | `adat/kiadasok.tsv` | `grep -c` a kiadott és a nézett lapon: szótári szám 55 → 0, belső munkaszó 10 → 0, „csoport szava (” 56 → 0; 49 hely, 56 vers a lapon (19. sor), 49 sor az `elofordulasok.tsv`-ben |
| 2. Változásjegyzék, ISTENTISZT-001 | OK | `adat/kiadasok.tsv` | 20 sor az adatban; ApCsel 9:14 és 9:21 elutasítva a leírt okkal; alkalmazási és tanítói szakasz a nézett lapon nincs, döntési út és hatástörténet van |
| 2. Ezékieli, sofóniási helyek; szótári javítások | NEM ELLENŐRIZHETŐ | `adat/kiadasok.tsv` | tételenként nem vetettem össze |
| 3. `ATALLT_MOTIVUMOK`, `Celnev`, `G01Mod` | OK | `eszkozok/general.py:1866` | `teszt_futas.py Celnev G01Mod`: 9 teszt, OK. Mindkét út a valódi listával mérve: HAMART-001 és ISTENTISZT-001 az újra, TEREMT-001 a régire megy (`--ir`, `--ellenoriz` is); az üres listás ág is megmaradt. A védelem nem gyengült |
| 3. `Befagyasztas` osztály | ELTÉRÉS (1.) | `teszt_futas.py:69` | `teszt_futas.py Befagyasztas.test_gk30_…`: FAIL, „a mintalapok között nincs befagyasztott”; lap nem generálódott |
| 3. `generalt_nezetek.py`, `.github/workflows`, `muhely_allapot.py` | OK | `generalt_nezetek.py:407`, `muhely_allapot.py:286` | egy belépési pont, a motívum generátorával és módjával |
| 3. `ellenoriz.py` tanácsai | ELTÉRÉS (7.) | `:1999`, `:2124`, `:3112` | az N-F241uvn rögzíti, de a dokumentumokat nem |
| 3. `nulladiff.sh`, `lexikon_ket_ut_meres.py`, `lap_javit_proba.py`, `glossza_lexikon_forditas.py`, `lexikon_regi --ir` | ELTÉRÉS (4., 5., 6., 8.) | l. fent | kódolvasás és `git grep`; nem futtattam, mert lapot generálnának |
| code-review (medium) | OK (lefutott) | – | 6 lelet; az 1. tételt futtatással, a többit kódolvasással igazoltam. Az első hívás ágnévvel nem talált célt, a második a két SHA-val futott |
| 4. A visszatett szakasz | OK | `naplok/KIADAS_HAMART-001_lista.md:38` | a szakasz sha256-ja mindkét commiton 76f3609670b0…, 2095 bájt |
| 4. A megőrző logika | OK | `eszkozok/proza_lefedettseg.py:31`, `:250` | `teszt_proza_lefedettseg.py`: 30 teszt, OK. A megőrzés két próbája a régi kódon bukna, a harmadik a régi viselkedést őrzi. Korlátok: `## ` címsor nélküli kézi szöveg ma is elvész; ha kézi szakasz két mérés közé kerül, az utána álló régi mérés is megmarad. A mai hat listafájlban egyik eset sem áll fenn |
| 5. E56 | OK | `adat/lap_hibaszam.tsv` | `lap_hibaszam.py --kapu --alap e187a3650…`: ZÖLD (a 40e9df9d6 fejen is). Mind az 56 sor feje ea0f589c0; azóta fc63ff56e-ig csak három mérésfájl változott. ISTENTISZT-001: 2 (BDB-VERSHIV, USZ-ONOMA), a DT-F241doh két ismert jelzése |
| 5. K54 és `szamlalo_meresek.tsv` | OK | `naplok/K54_meres/*__2026-12-29.tsv` | 2 találat, mindkettő álpozitív (0.00), 7 ismert hely; MOTIVUM-HIV 0 találat, 2 ismert hely; a tábla ugyanezt írja |
| 5. `hibaokok.tsv` | OK | VERSSZAM-ELIRAS-IDEZET | `utana` 1 → 2, a leírás és a proveniencia igazítva, az állapot `nyitott`: egyezik a DT-F241doo-val. A számlálót nem tudtam újrafuttatni (nincs helyi lapkönyvtár); a 2 találat a K54-fájlból való |
| 6. MI-nyilatkozat | OK | `kozlemeny/MI_NYILATKOZAT.md:7`, `:23`, `:43` | a magyar és az angol ugyanazt mondja, egyezik a DT-F241dnt-vel és a DT-F241doe-val, és szó szerint a `FEL_OLDAL.md`-vel. Hat motívum és a két azonos modellű kör a lektornaplók fejsorából igazolt |
| 7. Commitok | OK | – | 9 commit, magyar, azonosítóval, `Co-Authored-By: Claude Opus 5.6` |
| 7. Helyőrzők | OK | `dontesek/uj/f241-kiadas.md`, `nyitott/uj/f241-kiadas.md` | `git grep` az origin/main (dbdeb8925) döntés- és nyitott fájljaiban: nincs ütközés. A mainről hiányzó hat fájl egyike sincs a diffben |
| 7. `kis_kapuk.py` | ELTÉRÉS (2.) | `teszt_futas.py` | `eszkozok/ellenorzes/kis_kapuk.py --alap e187a3650…`: 1 HIBA (K2) az fc63ff56e-n; a 3a592fa1b után 0 HIBA |
| 7. `proza_allitas.py --kapu` | OK | – | kód 0, ELTÉR-sor nincs, frissességi hiba 0; egy új formájú motívumon a frissesség nincs mérve |
| 7. CI | ELTÉRÉS (2., 3.) | futás 52582021165 | `gh run view`: headSha fc63ff56e, failure. Bukott: `e2_e37` (F218 hash-őr), `feladatkovetes` (F243). Zöld: `e1`, `gyokerok`, `titokkereses`, `tesztek_1`, `tesztek_2` |
| 7. Hash-őr, kiadás mód | OK | – | `hash_or_kapu.py --mod kiadas`: 211 sor egyezik, 0 eltér |
| 8. A szerkesztő szava | OK | – | mindenhol olyan állítás mellett áll, amelyre szólt: két lap, a nyilatkozat két új magyar helye és három angol rész (a fél oldal ezt kérte), a doq kérdése egyezik a brieffel. A DT-F241doe és a doo helyesen az integrátoré |
| 8. DT-F241dor (tartományon kívül) | NEM ELLENŐRIZHETŐ | 40e9df9d6 | a kapitány jegyzete a kérdést körülírva hozza; hogy az idézőjeles kérdés szó szerinti-e, nem látom |
| A1, A3–A6 | OK | – | új tartalmi állítás csak a változásjegyzékben és a nyilatkozatban van, l. ott |
| A2 | OK | `nyitott/uj/f241-kiadas.md` | mintavétel: az N-F241uvn három helye ma is áll. A többi tételt nem mértem újra |
| Brief: a lapok bájtegyezése, a CI-út lapja | NEM ELLENŐRIZHETŐ | – | lapot generálni ezen a gépen tilos; a VPS mérése és a CI artefaktja dönti el |
| Lista 1. Törölt sorok | OK | – | befagyasztás 2; engedélyfájl 157 adatsor (GK-07 97, M-CSERE 15, M-RÁRAKÓDÁS 12, N223 10, HN-03 6, DT823 4, GK-17 4, HN-10 2, 8.1 (j) 2, D15, D23, DT932, GK-27, HN-15 1-1), az újraalapozás szabálya szerint (`ujraalapoz.py:16`) |
| Lista 2. Kulcstartomány | OK | – | Strong-kulcsú tábla nem változott |
| Lista 3. Nulla-diff hatóköre | OK | – | a hash-őr a HAMART-001 mércéjének 211 bemenetét méri a commitolt (2. kiadású) lappal; az új lap tartalmáról és az ISTENTISZT-001-ről nem mond semmit |
| Lista 4. Sorszámok | OK | – | `kiadasok` 7→9, `lap_atnezesek` 8→10, `lap_befagyasztas` 9→7; változatlan: `hibaokok` 55, `lap_hibaszam` 56, `lapgen_sablonok` 1241, `motivumok` 9, `proza_forras` 861, `szamlalo_meresek` 55. Egyik sem éri el a 10-et |
| Lista 5. ⛔ pontok | OK | – | merge és main-írás nem történt; a hibalista nem törlésként szerepel; az átállás külön commit, utána új mérés |

ELTÉRÉS-ek súlyossági sorrendben: 1., 2., 3. (a merge előtt), 4., 5., 6., 7., 8., 9., 10. (utána).
