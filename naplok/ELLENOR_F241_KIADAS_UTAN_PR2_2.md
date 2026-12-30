ELTÉRÉS: 4 tétel

Brief: `KIADAS_UTAN_gazda_brief.md`, „2. PR” szakasz; 2. ellenőrzés, csak a különbségre. Tartomány: `7ee5efda4..35705145d`, ág `claude/f241-kiadas-utan-tobbi`. Szint: teljes (`feladatok.py szint 241`: teljes, 2 kör). PR és CI-futás a fejre nincs.
Modell: kért `opus`, tényleges `claude-opus-5-6`; egyezik.

Az 1. ellenőrzés mindkét eltérése rendezve. Az ütközésfeloldásban nem veszett el semmi. A `nulladiff.sh` két új végzetes ága működik, de az egyiknek nincs próbája.

## Eltérések, súlyossági sorrendben

1. **Az elbukott `diff` és az elbukott `git stash create` ágának nincs próbája.** `eszkozok/nulladiff.sh:131`, `:355`–`:360`; `eszkozok/teszt_general_atallt.py`.
   - Rontáspróba saját mappában: a két ágat külön-külön kivettem, a `Nulladiff` osztály mindkétszer zöld maradt (11 teszt, OK). A két javítás tehát észrevétlenül visszaeshet.
   - Maga a javítás jó, valódi helyzettel mérve (a „régi” a `7ee5efda4` változata):
     - Hiányzó `lexikon/` az ALAP oldalon: a régi 0-s kóddal RENDBEN-t írt, a mai 2-es kóddal megáll.
     - `index.lock` a repóban, közben módosított generátor a munkafán: a régi 0-s kóddal RENDBEN-t írt, a mai 2-es kóddal megáll. Zár nélkül ugyanez a módosítás 1-es kódot ad, tehát a régi RENDBEN hamis volt.
   - Javaslat: ez a két helyzet próbaként; egyik sem kér álparancsot.
2. **Maradt út, amelyen mérés nélkül RENDBEN jön: a mindkét oldalon befagyasztott lap.** `eszkozok/nulladiff.sh:269`, `:365`.
   - Az ilyen lapot egyik generátor sem írja újra, a szkript a két commitolt fájlt veti össze. Ma a 9 lapból 7 ilyen (`adat/lap_befagyasztas.tsv`).
   - Mérve: mindkét oldalon befagyasztott lap, megváltozott új generátor: 0-s kód, RENDBEN, KIHAGYVA sor nélkül.
   - Az 1. PR 2. ellenőrzése megjegyzésként már leírta. Azóta sem az üzenet, sem a fejléc, sem az N-F241uvw nem mondja ki.
   - Javaslat: a RENDBEN sor nevezze meg a nem mért befagyasztott lapokat, vagy az N-F241uvw bővüljön ezzel.
3. **Elavult UBS-fordításnál a hiánylista el sem készül, pedig a leírása szerint külön jelzi.** `eszkozok/glossza_lexikon_forditas.py` `lista_keszit_uj`; `eszkozok/lapgen/szamitas/elofordulas.py:206` (az 1. PR kódja, a code-review lelete, kódolvasással igazolva).
   - Az `elofordulas.py:206` elavult UBS-glosszánál munka módban is `BemenetHiba`-t dob, a `fo.py:246` ebből 1-es kódot ad, a lista pedig `SystemExit`-tel leáll, fájl nélkül.
   - Az új próba (`teszt_atallt_lap_eszkozok.py:261`) éppen `UBS_DBH` elavult sort használ, de hamis generátorral, ezért ezt nem látja.
   - Ma nincs hatása: az `adat/forditasok.tsv` elavult sorai 58 Thayer és 98 BDB, UBS nulla. A leállás hangos, nem néma.
   - Az N-F241uvq mondata („A hiánylista már külön jelzi őket”) ezért UBS-sorra nem igaz.
4. **Az N-F241uvw rossz forrásra hivatkozik.** A tétel szerint az ALAP oldali tűrés „a F05 D30 szándékos tűrése”. A D30 sora (`F05_SZOTAR_BRIEF.md:353`) ilyet nem mond: ott a TEREMT-002-n elszálló generátort megjavították, tűrésről nincs szó, és a briefben a „tűr” szóra sincs találat. A tűrés csak a szkript fejlécében áll (a `98faa0944` óta). A tétel többi állítása igaz. Javaslat: „a szkript fejlécében leírt szándékos tűrés”, a forrásból a D30 kivéve.

## Táblázat

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 0. Modell | OK | – | `claude-opus-5-6`; mind a 10 commit `Co-Authored-By` sora Claude Opus 5.6 |
| 1. kérdés: ütközés, régi `nulladiff.sh` | OK | `nulladiff.sh:81`, `:248` | a fájl a mai fejen azonos az `eed6fe44a`-belivel (`git rev-parse <commit>:<fájl>`) |
| 1. kérdés: N-F241uvp | OK | `teszt_futtat.py:70`, `push_elott.py:1643` | a `teszt_visszhang_kapu` neve a `push_elott.py`-ban és a `teszt_futtat.py`-ban áll, a workflow-kban nem; a másik négy tesztfájl neve sehol (`git grep`) |
| 2. kérdés: az 1. PR fájljai | OK | – | a `4b43117fc..eed6fe44a` mind a 17 fájlja az `ab1740d66`-ban bájtra az `eed6fe44a` változata |
| 2. kérdés: a 2. PR fájljai | OK | – | a `4b43117fc..7ee5efda4` 28 fájljából 26 bájtra a `7ee5efda4` változata; a maradék kettő a két ütköző fájl |
| 2. kérdés: `nulladiff.sh`, `teszt_general_atallt.py` | OK | – | az 1. PR változata maradt. A 2. PR ezekhez csak a `12b445e68`-cal nyúlt, és az ottani két fájl azonos az 1. PR `86eff2dce` commitjáéval, tehát saját tartalma nem volt |
| 2. kérdés: `ellenoriz.py`, `general.py` | OK | – | a két szülőben és az összeolvasztásban is azonosak |
| 2. kérdés: rejtett kézi módosítás | OK | – | a gépi összeolvasztás (`git merge-tree`) és az `ab1740d66` fája csak a két ütköző fájlban tér el; `git show --remerge-diff`: csak az ütközésjelek és a régi oldal kerültek ki |
| 2. kérdés: összeolvasztás a mai mainnel | OK | – | `git merge-tree --write-tree origin/main 35705145d`: ütközés nélkül |
| 3. kérdés: hibás, üres, csonka lapállapot | OK | `teszt_general_atallt.py:214`–`:229` | három próba. A `7ee5efda4` szkriptjén mindhárom bukik (5 bukás az alesetekkel), a mai kódon zöld |
| 3. kérdés: `pipefail` külön | OK, megjegyzéssel | `nulladiff.sh:81` | a `pipefail` nélkül is zöld minden próba, mert az `allapot_teljes` önmagában is megfogja; az `allapot_teljes` nélkül 3 aleset bukik |
| 3. kérdés: `diff` és `stash create` ága | ELTÉRÉS (1.) | `nulladiff.sh:131`, `:357` | l. fent |
| 3. kérdés: maradt-e hamis RENDBEN | ELTÉRÉS (2.) | `nulladiff.sh:269` | l. fent; a ma nem élő utak a megjegyzések közt |
| 4. kérdés: N-F241uvw | ELTÉRÉS (4.) | `nyitott/uj/f241-kiadas-utan-tobbi.md` | a „nincs hívója” igaz: `git grep nulladiff.sh` a `.github`, `.claude`, `eszkozok` alatt csak magát, egy megjegyzést (`general.py:167`) és a saját tesztjét adja |
| 4. kérdés: N-F241uvq | ELTÉRÉS (3. része) | `glossza_api_koteg.py:144` | az első állítás igaz: csak a `hianyzik` állapotot veszi fel |
| 4. kérdés: a többi tétel és a döntések | OK | – | ebben a tartományban nem változtak, az 1. ellenőrzés nézte őket. Az uvs nagy részét ott sem mérték, a tétel maga is ezt írja. A helyőrzők az origin/mainen nem szerepelnek |
| Az ellenőri jelentés mentése | OK | `naplok/ELLENOR_F241_KIADAS_UTAN_PR2_1.md` | `git hash-object --no-filters`: a forrás és a mentett fájl is `c473c848…` |
| code-review (medium) | lefutott | – | egy lelet, igazolva: a 3. eltérés |
| CI, E1–E37 | NEM ELLENŐRIZHETŐ | – | `gh run list --commit 35705145d…`: üres. A `futtat.py`-t nem futtattam, mert az E28 lapot generálhat, és az itt tilos |
| A1, A2 | OK | – | a nyitott tételek `manual` jelölésűek; amit megnéztem, ma is nyitott |
| A3–A6 | nem érintett | – | tanulmány, motívumforrás, lapszöveg nem változott |

## Tesztek (saját futás)

| teszt | eredmény |
|---|---|
| `teszt_general_atallt.py`, mai fej | 13 teszt, OK |
| `Nulladiff` osztály a `7ee5efda4` szkriptjével | 11 teszt, 5 bukás (3 próba) |
| `Nulladiff` a `diff`-ág nélkül / a `stash`-ág nélkül / a `pipefail` nélkül | 11–11 teszt, OK (a rontást nem jelzi) |
| `Nulladiff` az `allapot_teljes` nélkül | 11 teszt, 3 bukás (1 próba) |
| `teszt_atallt_lap_eszkozok.py` | 19 teszt, OK |
| `teszt_glossza_lexikon_forditas.py` | 22 teszt, OK |

A rontott másolatok és a saját próbaszkriptek: `C:/Users/bases/.pardes/claude-tmp/claude/s/291379313552/scratchpad/pr2_2`. A munkafa a futások után tiszta.

## Kötelező ellenőrzőlista

1. Törölt sorok: adatsor nem törlődött ebben a tartományban.
2. Kulcstartomány: Strong-kulcsos tábla nem változott.
3. Nulla-diff: a commitolt lapok és az adat változatlan (a `git diff --name-only` az `adat`, `lexikon`, `konkordancia`, `motivum*`, `nyilt_mag` alatt üres). Azt nem mértem, hogy a generátor ma bájtra ezeket a lapokat adja.
4. Sorszám: ebben a tartományban minden `.tsv` Δ = 0; a `4b43117fc`-hez képest `adat/ismert_helyi_bukasok.tsv` −1. Bontási napló nem kell.
5. Tiltások: a `push_elott.py` érintetlen; fájltörlés nincs; lap- és adattartalom nem változott.

## Megjegyzések (nem eltérés)

- Három további helyzet a hamis minirepóban szintén RENDBEN-t adott, de a mai adaton egyik sem áll fenn: a régi generátor 0-s kóddal semmit nem ír; az átállt motívumnak nincs commitolt lapja; az új generátor egyik oldalon sem írja meg a lap társfájlját (például `_KIZARASOK.md`), ilyenkor a szkript mindkét oldalról szó nélkül törli.
- A `teszt_general_atallt.py` Windowson nem takarít el maga után: minden futás egy `nd_teszt_*` mappát hagy, benne a `.git`-tel. Most 46 ilyen áll a `C:/Users/bases/.pardes/tmp` alatt, egy részük az én futásaimból.
