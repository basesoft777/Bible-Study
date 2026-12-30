ELTÉRÉS: 4 tétel

Brief: `KIADAS_UTAN_gazda_brief.md`, „1. PR” szakasz. Tartomány: `4b43117fc..4003b655a` (egy commit). Szint: teljes (`feladatok.py szint 241`: teljes, 2 kör).
Modell: kért `opus`, tényleges `claude-opus-5-6`; egyezik.

Az ág az ellenőrzés közben továbbment (7b843f5b9): egyetlen új naplófájl, a tartományon kívül, a kódot nem érinti.

## Eltérések, súlyossági sorrendben

1. **A glossza-lista az átállt lapokra hamis „0 hiányzót” adhat, korlát kiírása nélkül.** `eszkozok/glossza_lexikon_forditas.py:237`, `:334`.
   - A korlátot kimondó sor csak akkor íródik ki, ha van hiányzó tétel. Nulla hiánynál a kimenet csak ennyi: „hianyzo egyedi egyseg a lapon: 0”.
   - A lista csak a B14-et (`forditasok.tsv`) figyeli. A BDB magyar szövege (B18), a héber szavak rövid jelentése (B15) és a Nave-nevek hiánya nem látszik benne; ezt csak a docstring mondja, és ott is csak a BDB-t nevezi meg.
   - Az `elavult` állapotú sor kész fordításnak számít, bár az új generátor felülvizsgálat-jellel írja, és kiadás módban bukást ad rá. Lapgenerálás nélküli próbával igazolva: egyetlen, elavult Thayer-sorra a lista 0 hiányzót ír, megjegyzés nélkül.
   - A `MUNKAMENET.md:93` erre a listára építi a „fordítás a lap előtt” lépést.
   - Javaslat: a korlát-sor az új generátornál mindig íródjon ki, nevezze meg a kimaradó forrásokat, és az elavult sorok külön számmal jelenjenek meg.
2. **A `lap_javit_proba.py` a `--jelentes` kapcsolón át írhat a repóba.** `eszkozok/lap_javit_proba.py:277`–`:279`. Az útvonalat semmi nem ellenőrzi; egy követett fájl útját megadva azt felülírja. A kapcsoló a régi kódban is őrizetlen volt, de ez a PR könyvtárat is létrehoz hozzá, és a leírás szerint a szkript „a repóban semmit nem ír”. Ugyanitt a `--kimenet` őre csak a saját munkafát zárja ki: a közös `.git`-re és a fő munkafára is „engedett” választ ad (mérve). Javaslat: a `--jelentes` is menjen át a `helyi_kimenet_engedett` őrön, és az őr a git közös könyvtárát is zárja ki.
3. **A `nulladiff.sh` ettől a PR-tól egyetlen lexikonlapot sem generál, mégis „RENDBEN”-t ad.** `eszkozok/lexikon_general.py:10095` és `eszkozok/nulladiff.sh:143`. A 9 motívumból 7 befagyasztott, a másik kettőt az új védelem 0-s kóddal kihagyja. Eddig legalább a régi generátor két lapja összevetődött. Ha az alap ennél a PR-nál régebbi, fordítva: csak az alap oldalon íródik át a két lap, ez nagy hamis eltérés. A javítás a brief szerint a 2. PR-é, de addig a szkript eredménye nem használható. Javaslat: a 2. PR előtt senki ne hivatkozzon rá, vagy már itt álljon meg hibával, ha nulla lap készült.
4. **A tükör minden nem követett fájlt is lemásol.** `eszkozok/lap_javit_proba.py:100`. A követett fájlok összesen 1676 MB; a fő munkafán most egy 1188 MB-os, nem követett `pardes.db.uj` is áll, ezt a `.gitignore` nem fedi. Egy mondat cseréjének előnézete ott kb. 2,9 GB másolást jelent, és egy zárolt fájl miatt a próba 2-es kóddal megáll. A törlés hibáját a `rmtree(..., ignore_errors=True)` elnyeli, tehát ekkora maradék észrevétlen maradhat. Javaslat: a nem követett fájlok közül csak a generátor bemeneti könyvtárai, és üzenet, ha a tükör nem törlődött.

## Táblázat

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 0. Modell | OK | – | kért `opus`, tényleges `claude-opus-5-6`; a diff `modell` mezőt nem ír |
| Brief 1a: `lap_javit_proba.py` a belépési ponton | OK | `lap_javit_proba.py:83` | `GN.lexikon_general`, a commitolt lap dátumával; mód a kiadott lapnál `kiadas` (`generalt_nezetek.py:414`) |
| Brief 1b: `glossza_lexikon_forditas.py` | ELTÉRÉS (1.) | `:212`, `:228` | átállt motívumra nem a régi generátor fut (`general.lexikon_generator`); a `lexikon_regi` csak a régi ágon maradt. Nem a `generalt_nezetek.py` belépési pontját használja, hanem közvetlenül a `lapgen.fo.futtat`-ot; indokolt, mert a naplózás csak egy folyamaton belül működik |
| Brief 2: `lexikon_regi --ir`, `mind --ir` | OK | `lexikon_general.py:10087`–`:10098` | megnevezett motívumnál 2-es kód írás előtt; `mind` és `--id` nélkül kimondott kihagyás. A brief „megállás” szavától a `mind` eltér, de a lap nem íródik felül |
| Brief 2: a `lapgen/fo.py` üzenete | OK | `lapgen/fo.py:227` | a `generalt_nezetek.py --ir`-re mutat |
| Brief 3: `lexikon_ket_ut_meres.py` | OK | `:58`, `:80` | kiadott lap kiadás módban; az új generátornál egy mérés, eltérésnél 1-es kód |
| Brief 4: próba mindegyikhez, a régi kódon bukik | OK | `teszt_atallt_lap_eszkozok.py` | a 4b43117fc `eszkozok/` könyvtára ideiglenes helyen, az új teszttel: `Ran 9 tests, FAILED (failures=7, errors=2)`; az új kódon 9 OK. A két ERROR `KeyError: 'igehely'`: a régi kód a rendereléshez jutott, tehát az őr hiánya buktatja |
| Brief „Kész”: bájtazonos előnézet | NEM ELLENŐRIZHETŐ | – | lapgenerálás ezen a gépen tilos. A hívó szerint a VPS-en mérve: csere nélkül mindkét lap két fájlja azonos. Cserével kiadott lapnál munka módú pár készül, ott az alap nem a commitolt lap; ezt a szkript kiírja |
| Kérdés 1: más élő hívó | ELTÉRÉS (3.) | `nulladiff.sh:143` | `git grep lexikon_regi`: élő hívó csak a `nulladiff.sh` és a glossza-lista régi ága |
| Kérdés 2: tükör, `.git` mutató | OK | `lap_javit_proba.py:97`–`:111` | valódi másolat, nem link. A tükörben futó git-parancsok csak olvasnak: log, rev-parse, merge-base, ls-tree, show (`lapgen/bemenet/jovahagyas.py:50`–`:85`), indexet nem frissítenek |
| Kérdés 2: `munka_modra`, GK-27-ág | OK | `lap_javit_proba.py:114`, `:163`–`:178` | csak a tükör útját kapja; ha a `{mod}` sor nem pontosan egy, megáll |
| Kérdés 2: a cserék írása | OK | `lap_javit_proba.py:195`–`:221` | abszolút út, `:` és `..` elutasítva; a cserélt bájtok csak a tükörbe íródnak |
| Kérdés 2: a kimeneti utak | ELTÉRÉS (2.) | `lap_javit_proba.py:277` | `helyi_kimenet_engedett` a közös `.git`-re és a fő munkafára: True; a saját munkafára: False. `--kimenet <munkafa>/x`: 2-es kód |
| Kérdés 2: takarítás hibánál | OK | `lap_javit_proba.py:141`–`:150`, `:180` | `finally`, és a félkész tükör is törlődik; kódolvasással. Próba nincs rá: a hibakód-teszt a tükör felépítése előtt áll meg. A néma maradék: 4. tétel |
| Kérdés 3: megkerülhető-e a védelem | OK a `--cel` útjain | `lexikon_general.py:10087` | `--ir` és a saját repóra mutató `--kimenet` is fogva. Két régi, egyszeri szkript a `run`-t megkerülve ma is a `lexikon/` alá írhat: `lexikon_v2_migracio.py:293` (kapcsoló nélkül is) és `f127_res_eles.py --ir`. A brief nem kérte; nyitott tételnek való |
| Kérdés 3: az át nem állt motívumok | OK | `lexikon_general.py:10095` | az új feltétel csak az `ATALLT_MOTIVUMOK` elemeire igaz; az `--ellenoriz` és a repón kívüli kimenet változatlan |
| Kérdés 5: glossza-lista | ELTÉRÉS (1.) | – | a kimondott korlát igaz, de nem teljes, és nulla hiánynál nem látszik. A B14 minden olvasója a két csomagolt függvényen megy át (`git grep`: `gerinc.py:655`, `motivum.py:170`, `elofordulas.py:203`, `szocikkek.py:325`) |
| Kérdés 6: lap- és adatfájl | OK | – | `git diff --numstat -- adat lexikon konkordancia motivumlog nyilt_mag motivumok`: üres; hat fájl változott, mind `eszkozok/` alatt |
| code-review (medium) | OK (lefutott) | – | két lelet, mindkettőt magam igazoltam: a 3. és a 4. tétel |
| CI | NEM ELLENŐRIZHETŐ | – | az ágon nincs futás (`gh run list`), PR nincs |
| Helyi tesztek és kapu | OK | – | `teszt_generalt_nezetek`, `teszt_glossza_lexikon_forditas`, `teszt_gorog_rovid_jelentes`: 0 bukott; `kis_kapuk.py --alap 4b43117fc`: 0 HIBA. Az E1–E37-et és a lapgen-tesztsort nem futtattam |
| A1–A6 | OK | – | a diffben nincs tartalmi állítás |
| Lista 1. Törölt sorok | OK | – | adat- vagy szövegsor nem törlődött; kódban 56 törölt sor, mind a kiváltott hívás vagy leírása |
| Lista 2. Kulcstartomány | OK | – | tábla nem változott |
| Lista 3. Nulla-diff hatóköre | OK | – | a VPS-mérés a csere nélküli előnézetre szól; a cserés, a munka módú és a `ket_ut` útra nem |
| Lista 4. Sorszámok | OK | – | minden `.tsv` Δ = 0 |
| Lista 5. Tiltások | OK | – | `push_elott.py` és a workflow érintetlen; a 2. PR tételeihez nem nyúlt |

Megjegyzések, nem eltérések:
- A GK-27-ág az üzenetben álló „GK-27” jelre indul, és ezt a jelet a git-hibák üzenete is viseli (`jovahagyas.py:54`, `:59`, `:79`). Ilyenkor a szkript tévesen új szerzői átnézést kér; a valódi üzenetet mellé írja.
- A `.claude/commands/lap-javit.md` 3.a pontja nem említi, hogy kiadott lapnál cserével munka módú pár készül.
- Az `ellenoriz.py` régi generátorra épülő importjait tételesen nem vizsgáltam; a brief a 2. PR-hoz sorolja.
