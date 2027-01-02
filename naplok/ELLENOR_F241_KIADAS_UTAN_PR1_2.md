ELTÉRÉS: 2 tétel

Brief: `KIADAS_UTAN_gazda_brief.md`, „1. PR” szakasz; 2. ellenőrzés, csak a különbségre. Tartomány: `4003b655a..0104568ee`. Szint: teljes (`feladatok.py szint 241`: teljes, 2 kör).
Modell: kért `opus`, tényleges `claude-opus-5-6`; egyezik.

## Eltérések, súlyossági sorrendben

1. **A `nulladiff.sh` továbbra is adhat hamis RENDBEN-t: ha egy oldal lapállapotának kiolvasása elszáll, a szkript ezt nem veszi észre.** `eszkozok/nulladiff.sh:150`, `:230`–`:231`, `:236`–`:238`.
   - A `lap_allapot` vége `python … | tr -d '\r'`, és a szkriptben csak `set -u` van, `pipefail` nincs. A függvény kilépési kódja ezért a `tr`-é, vagyis 0. A két „VEGZETES — lapallapota nem olvashato” ág a Python hibájára soha nem fut le.
   - Az üres állapotnál minden ID a `[ -z "$GEN_A" ] && continue` / `[ -z "$GEN_F" ] && continue` sorra jut. Az átállt lap így sem mérve, sem KIHAGYVA sorral megnevezve nincs. A régi generátor sem írja, tehát a két commitolt lapfájl vetődik össze egymással, és azonosságuknál 0-s kód és RENDBEN jön.
   - Valós eset a FEJ oldalon: szintaktikai hiba a `generalt_nezetek.py`-ban. A kiolvasó csak `ImportError`-t fog el, a `general.py` pedig nem függ tőle, ezért a FEJ generálása sem jelez hibát. Az ALAP oldalon elég, ha a `general` importja bukik, mert azt a szkript csak figyelmeztetésként kezeli.
   - Bizonyíték: kódolvasás, és a `pipefail|PIPESTATUS` keresés 0 találata. Futtatva nem próbáltam ki, mert segédfájlt nem írhatok. Az új próbák között nincs ilyen eset.
   - Javaslat: `set -o pipefail`, vagy a `\r` levágása a Python kódjának ellenőrzése után; az üres állapot legyen végzetes hiba; és egy próba a hibás `generalt_nezetek.py`-ra.
2. **Az elavult Thayer-sor a hiánylistán olyan kulccsal áll, amely nincs a fordítástáblában.** `eszkozok/glossza_lexikon_forditas.py`, `lista_keszit_uj`, `jegyez`: `talalt[n] = (regi[0] if regi else kulcs, rang)`.
   - A `lapgen/bemenet/gerinc.py:655` előbb a `G0264 / G0264`, aztán a `G0264 / G264` kulcsot keresi. A lista az első, sikertelen kulcsot tartja meg akkor is, ha a sort a második találta meg. Eddig ez nem számított, mert a meglévő sor nem került a listára; az elavult sorokkal ez a javítás hozta be.
   - Mérve: az `adat/forditasok.tsv`-ben 6 elavult Thayer-sor tér el így (a Strong nullával kezdődik, az `entry_id` nem). Hogy ebből hány érinti a két átállt lapot, nem mértem.
   - Következmény: aki a lista szerint javít, nem találja a sort, vagy második sort ír mellé, és a régi elavult sor bent marad.
   - Javaslat: ha a rang nő, a hozzá tartozó kulcs maradjon meg. Az új próba kulcsa nullás alakú keresést nem ismétel, ezért ezt nem fogja.

## Táblázat

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 0. Modell | OK | – | kért `opus`, tényleges `claude-opus-5-6`; a diff `modell` mezőt nem ír |
| 1. kérdés: 1. eltérés (glossza-lista) | OK, új hibával (2. eltérés) | `glossza_lexikon_forditas.py` `lista`, `KORLAT_UJ` | a korlát-sor az új generátornál nulla hiánynál is kiíródik, és a B14 mellett a B18, B15, B71 kimaradását megnevezi; a számok a `lapgen_bemenetek.tsv`-vel egyeznek. Az elavult sor külön számolva, `elavult` állapottal a listán |
| 1. kérdés: 2. eltérés (kimeneti utak) | OK | `lap_javit_proba.py` `repo_gyokerek`, `kimenet_engedett`, `main` | a `--kimenet` és a `--jelentes` is őrzött: a repó, a közös git-könyvtár és minden munkafa kizárva, minden írás előtt. Nem ellenőrizhető útnál 2-es kód |
| 1. kérdés: 4. eltérés (tükör) | OK | `lap_javit_proba.py` `bemeneti_utak`, `tukor_epit`, `tukor_torol` | nem követett fájlból csak a kézi forrás, a cserélt fájl és a jegyzék útjai; a sikertelen törlés útja kiíródik |
| 1. kérdés: kimaradt-e olvasott fájl | OK | `lapgen/bemenet/jegyzek.py:180`, `:217` | a lapkészítés adatfájlt csak a jegyzéken át nyit (`open(`, `glob`, `listdir` keresése a `lapgen/` alatt); a jegyzék minden sora bekerül, `;`, `<ID>` és `*` feloldva. A követett fájlok változatlanul mind másolódnak. Nem követett új `.py` modul kimaradna: az importhibával, 2-es kóddal látszik, nem némán. A `.gitignore`-ban álló fájl az 1. körben is kimaradt |
| 1. kérdés: a GK-27 szűkebb felismerése | OK | `lap_javit_proba.py` `uj_nezes_kell`; `lapgen/szamitas/kolofon.py:347` | a „GK-27” és az „új nézés kell” a valódi üzenetben egy sorban áll; a git-hibák nem indítanak munka módot |
| 2. kérdés: `nulladiff.sh` | ELTÉRÉS (1.) | `nulladiff.sh:150`, `:230` | a megnevezett kihagyások (más generátor, más befagyasztottság, nincs belépési pont, ALAP-bukás) jól működnek: 3-as kód, RENDBEN nélkül; a FEJ bukása 2-es kód. A kiolvasás hibája viszont néma |
| 2. kérdés: `general.py` megállása | OK | `general.py` `main`, `lexikon`/`lexikon2` ág | csak `--ir` vagy `--ellenoriz` mellett áll meg, 2-es kóddal |
| 2. kérdés: hívók | OK | `adat/generalt_nezetek.tsv:3`; `.github/workflows/feladatok.yml:78`, `:91`; `ellenorzes.yml:78`, `:216`, `:282` | a G01 parancsa `--cel lexikon --id {id} --kimenet {gyoker} --mod {mod}`, `--ir` nélkül. Az Action és a CI a `generalt_nezetek.py`-t hívja. A G04–G06 `--ir` a `naplo`, `index`, `nyitott` célé, ezeket az ág nem érinti; a `mind` a `lexikon_regi`-t futtatja |
| 2. kérdés: a módosult dokumentumok | OK | `MUNKAMENET.md:94`, `sablonok/6_…`, `sablonok/10_…`, `ellenoriz.py`, `lap-javit.md` | a megadott parancsok kapcsolói léteznek, és a `--ir` hívás a működő eszközre mutat |
| 3. kérdés: a próbák a javítás előtti kódon | NEM ELLENŐRIZHETŐ futtatással; kódolvasással 19-ből 17 bukik | `teszt_atallt_lap_eszkozok.py`, `teszt_general_atallt.py` | a régi kódot kicsomagolni írás lenne. A `git show 4003b655a:…` alapján az új próbák közül kettő a régi kódon is átmenne: `test_generatorhiba_a_tukor_utan_torli_a_tukrot` (a régi `finally` is törölt) és `Nulladiff.test_azonos` (pozitív kontroll). Egyik sem hibát fog, hanem meglévő jó viselkedést rögzít |
| Az új próbák a mai kódon | OK | – | `teszt_atallt_lap_eszkozok.py`: 18 OK; `teszt_general_atallt.py`: 10 OK; `teszt_generalt_nezetek.py`: 0 bukott; `teszt_glossza_lexikon_forditas.py`: 22 OK |
| 4. kérdés: lap- és adatfájl | OK | – | `git diff --numstat 4003b655a..0104568ee`: 13 fájl, köztük `adat/`, `lexikon/`, `konkordancia/`, `motivumlog/`, `nyilt_mag/`, `motivumok/` alatti nincs |
| code-review (medium) | OK (lefutott) | – | négy lelet. Kettőt magam igazoltam: az 1. és a 2. eltérés. A harmadik a lenti első megjegyzés, a negyedik (`glossza_api_koteg.py`) a hívó szerint ismert |
| CI | NEM ELLENŐRIZHETŐ | – | az ágon nincs PR és nincs futás (`gh pr list`, `gh run list`) |
| E1–E37 | NEM ELLENŐRIZHETŐ | – | befejezett CI-futás nincs, a `futtat.py`-t ebben a körben nem futtattam |
| Valódi lapgenerálás | NEM ELLENŐRIZHETŐ | – | itt tilos; a VPS-próba külön fut |
| A1–A6 | OK | – | a diffben nincs tartalmi állítás |
| Lista 1. Törölt sorok | OK | – | adatsor nem törlődött; a kódban és a leírásban 48 törölt sor, mind kiváltva |
| Lista 2. Kulcstartomány | OK | – | tábla nem változott |
| Lista 3. Nulla-diff hatóköre | OK | – | a RENDBEN a nem befagyasztott lapokra jelent mérést; a befagyasztott lapoknak csak a commitolt fájlja vetődik össze, és ezt az üzenet nem mondja ki |
| Lista 4. Sorszámok | OK | – | minden `.tsv` Δ = 0 |
| Lista 5. Tiltások | OK | – | `push_elott.py` és a workflow-k érintetlenek |

Megjegyzések, nem eltérések:
- A `nulladiff.sh` kiadott lapnál kiadás módban generál. Ha a FEJ a motívum adatát vagy kézi prózáját módosítja, a jóváhagyás-kapu bukik, és a szkript 2-es kóddal áll meg, a többi lapot sem méri. Ez nem hamis RENDBEN, de a fejlécben leírt fő használat (adatváltozás próbája commit előtt) a két kiadott lap motívumán így nem ad eredményt. A fejléc korlátai közt nem szerepel.
- Ha egy elavult sornak nincs forrásszövege, a lista `nincs_forras` állapotát az `elavult` felülírja; a képernyőn mindkettő látszik.
