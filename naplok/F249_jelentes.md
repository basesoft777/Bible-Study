# F249 jelentés — Terv-bemenetek kapuja

**A szerkesztő szava:** „javitsunk ezen” (2026-12-01, chat; IRANY-PR #968) — a mért eredmény: a 218c 2. gyökerének 10 helyes Sol-terve (9238 bájt) a repóban áll (`naplok/218C_GYOKER2_SOL_TERV_2026-11-25.md`), és az `adat/terv_bemenetek.tsv` 1 sora (`241 P3`) védi; az E45 mindhárom bukásra (hiányzó `(szal, lepes)`, nem repón belüli vagy nem létező `bemenet`, eltűnt vagy üres bemenet-sor nem `kesz`/`elvetve` lépésnél) teszttel bukik, az E45 osztály 16 tesztje zöld.

## Mérce
A kapu azt védi, hogy a felvett bemenet nem tűnik el és létező repóbeli útvonal; azt nem, hogy a bemenet tartalma jó vagy teljes, és azt sem, hogy a lépéshez egyáltalán felvesznek bemenetet (ezt gép nem tudja eldönteni; az előkészítést megrendelő integrátor dolga). Az integrátor ezt a mondatot változatlanul elfogadta (2026-12-01).

## A menet
- Befogadás: szám 249 (foglalás: `foglalas/F249`), az integrátor „mehet”-je 2026-12-01.
- `adat/terv_bemenetek.tsv` (`szal`, `lepes`, `bemenet`, `leiras`), SEMA 2.82; a 3.11 E45-sora a `SZABALY_LEIRAS`-ból újraírva.
- E45 bővítés: `e45_bemenetek` (`szabalyok.py`), a base-logika a `terv_lepesek.tsv` E45-ével azonos módon: push-eseménynél nincs összevetés, `kesz`/`elvetve` lépésnél a bemenet eltűnhet. Technikai döntés: a „sor eltűnik” a (szal, lepes) szerinti nem üres bemenet-sorok számának csökkenése, így az útvonal áthelyezése nem bukik.
- A Sol-terv másolata a forrással bájtra azonos a munkafában (`cmp`); a commitolt blobban a repó LF-politikája (`.gitattributes`, F4/E11) miatt a forrás 14 sorának CRLF-je LF-re váltott (szöveg azonos); a forrás első sora a saját proveniencia-sora (`gyoker2_1`, `openai/gpt-6-sol`, `ts=2026-11-25T10:53:13`).
- A 3. gyökér terve (`gyoker3_batch_TcVD5kwL`) nem került fel: a P2 `kesz`.
- `MUNKAMENET.md` „Lépéshatári átadás”: egy hivatkozó mondat; új szabály a `CLAUDE.md`-be nem került, a mondat nem kivétel nélküli új szabály, hanem a meglévő E45-re és a táblára hivat.

## Független ellenőrzés — 1. ellenőrzés
ELTÉRÉS: 4 tétel

Brief: `F249_TERV_BEMENET_KAPU_BRIEF.md` · tartomány: `origin/main...HEAD` (`777457fe..da587e74`, 2 commit) · szint: `teljes` (`python eszkozok/feladatok.py szint 249` → `SZINT #249 teljes 2 kör nem a könnyített listán: adat/terv_bemenetek.tsv`)

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 0. modell | OK | `.claude/agents/fuggetlen-ellenor.md:5` | Kért: `model: fable`; a session tényleges modellje Fable 5.2 (`claude-fable-5-2`). |
| 0. `modell` mezők | NEM ELLENŐRIZHETŐ | `adat/terv_bemenetek.tsv` | Az új táblának nincs `modell` oszlopa. Az `5480ebc2` trailere `Claude Sonnet 5.5`, a brief `modell: sonnet`; hogy a menet valóban ezen futott, repóból nem igazolható. |
| G1: tábla és SEMA 2.82 | OK | `adat/terv_bemenetek.tsv:2-3`, `adat/SEMA.md:2909` | `git diff origin/main...HEAD -- adat/`: fejléc `szal lepes bemenet leiras`, 1 adatsor (`241 P3`). A 2.82 felsorolt HIBA-esetei (fejléc, hiányzó pár, üres `leiras`, nem repón belüli vagy nem létező `bemenet`, csökkenő sorszám) mind megvannak a kódban (`szabalyok.py:4181-4207`). |
| G1: SEMA 2.82 és a kapu egyezése | ELTÉRÉS | `adat/SEMA.md:2920`, `eszkozok/ellenorzes/szabalyok.py:4153-4156` | A 2.82 szerint a `bemenet` „`/` szeparátorral” áll, a kapu ezt nem kényszeríti: a `re.split(r'[\\/]+', b)` miatt a `naplok\x.md` relatív alak is átmegy. Átmegy a `.`, egy könyvtár (`naplok`) és a `.git/...` is, mert `os.path.exists` a feltétel, nem `isfile`. Kódolvasásból; nem futtattam. |
| G2 (a): `(szal, lepes)` nincs a lépés-táblában | OK | `szabalyok.py:4186-4187`, `test_szabalyok.py:3052` | A `lepes_allapot` a `terv_lepesek.tsv` minden sorából épül (4228). Teszt: `test_bemenet_lepes_nincs_a_lepes_tablaban`. |
| G2 (b): nem repón belüli, létező útvonal | OK (megjegyzéssel) | `szabalyok.py:4146-4158`, `test_szabalyok.py:3057` | Kódolvasás szerint bukik: POSIX abszolút és `//server` (`/` kezdet), UNC `\\server\…` (`\` kezdet), `~`, meghajtó (`^[A-Za-z]:`, Linuxon is), `AppData` (kis-nagybetűtől függetlenül), `..` mindkét szeparátorral, nem létező, üres. A teszt hat alakot fed: `C:/…/AppData/…`, `C:\…`, `/tmp/…`, `../…`, nem létező, üres. UNC-re, `~`-ra és `naplok\..\x` alakra nincs teszt. Az `'appdata' in b.lower()` részszó-egyezés, így a `naplok/appdata_meres.md` is bukna. |
| G2 (c): bemenet-sor eltűnik vagy üres | OK (megjegyzéssel) | `szabalyok.py:4193-4207`, `test_szabalyok.py:3064` | Törölt sor és üresre váltott `bemenet` bukik; `kesz` lépésnél és `push` eseménynél nem. Kódolvasás szerint a teljes tábla törlése is bukik (`ma = {}`), erre nincs teszt. A kapu darabszámot mér: ha a sort egy másik létező fájlra írják át, és a tervfájlt törlik, az nem bukik. Ez a brief 4. pontjának technikai döntéséből következik. |
| G2: az E45 minden futásban fut | OK | `eszkozok/ellenorzes/futtat.py:445`, `szabalyok.py:4274` | Feltétel nélküli hívás, fájlszintű szabály: akkor is fut, ha a diff csak a bemenet-fájlt törli. Helyben a nem követett fájl is „létezik”; ezt csak a CI friss checkoutja fogja meg. |
| G2: tesztek (három bukás és az ép eset) | OK | `test_szabalyok.py:3029-3087` | `python -m unittest eszkozok.ellenorzes.tesztek.test_szabalyok.E45Teszt` → `Ran 16 tests in 4.177s OK`. Benne a `test_a_valodi_repo_egyezik` is (base nélkül). |
| G2: 3.11 táblasor és `SZABALY_LEIRAS['E45']` | OK | `adat/SEMA.md:3276`, `szabalyok.py:4275-4278` | A két szöveg olvasva betűre egyezik. `python -m unittest eszkozok.ellenorzes.tesztek.test_szabalyok -k E37 -k kapulista` → `Ran 10 tests OK`. Az E37 valódi repón futó kapuját nem futtattam (lásd a 3. pontot). |
| G3: a Sol-terv másolata változatlanul | ELTÉRÉS | `naplok/218C_GYOKER2_SOL_TERV_2026-11-25.md` | A munkafa-fájl bájtra azonos a forrással: `git -c core.autocrlf=false diff --no-index --binary --stat -- <forrás> naplok/218C_…md` → üres, exit 0. A commitolt blob nem: a forrás 1–14. sora CRLF-re végződik (`git … diff --no-index --check -- /dev/null <forrás>` → 14 „trailing whitespace” sor), a blobban nincs CR (`git diff origin/main...HEAD --check -- naplok/218C_…md` → exit 0). Eltérés: 14 CR bájt, a szöveg azonos; a `naplok/*.md`-re nincs `.gitattributes`-szabály. |
| G3: `241 P3` sor | OK | `adat/terv_bemenetek.tsv:3`, `adat/terv_lepesek.tsv:5` | A `241 P3` a lépés-táblában áll, `nyitott`. |
| G4: MUNKAMENET-mondat | OK | `MUNKAMENET.md:259-260` | A mondat a „Lépéshatári átadás” (251. sor) szakaszban áll, a „Rövid sávok” (262) előtt; a táblára, a SEMA 2.82-re és az E45-re hivatkozik. |
| G4: mindig betöltött fájl (DT944/DT952) | NEM ELLENŐRIZHETŐ | `MUNKAMENET.md:259` | A mondat normatív („nem az átadóban”), a diff +2/−1 sor, régi szabály nem került ki. Hogy ez „új szabály” vagy a brief szerinti „hivatkozó mondat”, és a beszámoló jelzi-e, jelentésfájl híján nem dönthető el. |
| G5: „Nincs benne” | OK | — | `git diff --numstat origin/main...HEAD`: 7 fájl; a `terv_lepesek.tsv`, a `CLAUDE.md` és a lapgenerátor nincs köztük. |
| Elfogadás: jelentés (mért szám, „Mérce” a vakfolttal) | ELTÉRÉS | `naplok/F249_jelentes.md` (nincs) | A brief `ir` listájában áll, de a diffben és a munkafában nincs (Glob `naplok/F249*` → 0 találat). A brief 3. pontja a head-en nem teljesül. |
| D1 (integrátor: mehet, a vakfolt-mondat változatlan) | OK | brief 13. sor, `adat/SEMA.md:2925-2926` | A „Mit nem mér” a vakfolt mindkét felét hordozza. `dontesek/uj/<ágnév>.md` nincs a diffben; hogy ehhez a döntéshez kell-e, nem ítéltem meg. |
| D2 (session: darabszám-csökkenés) | OK | `szabalyok.py:4161-4168, 4201-4207` | A megvalósítás a döntés szerinti; teszt: áthelyezés nem bukik, törlés és üresre váltás igen. |
| A1 | NEM ELLENŐRIZHETŐ (részben) | `adat/SEMA.md:2912-2914` | A „10 hely” és a „2026-11-25” igazolt a másolatból (10 táblasor, `ts=2026-11-25T10:53:13`). „A 11-30 utáni gazda-átadókból kiesett; a Z13 elölről mérte fel” repóból nem igazolható. |
| A2 | OK | — | A `NYITOTT_FELADATOK.md` és átadó dokumentum nincs a diffben (numstat). |
| A3–A5 | OK (nem érintett) | — | A diffben nincs tanulmány, motívum, lexikon vagy forrásréteg (numstat). |
| A6 | NEM ELLENŐRIZHETŐ | — | E12–E15 kimenet nem áll rendelkezésre (lásd a 3. pontot). |
| 3. CI-jelentés | NEM ELLENŐRIZHETŐ | — | `gh run list --branch claude/terv-bemenet-kapu-9d4d23 --limit 5 --json …` → `[]`: a head-re nincs futás. A `futtat.py`-t és a `teszt_futtat.py --diff`-et nem futtattam: mindkettő a közös helyi zárat veszi, a megbízás pedig tiltotta a gép sorát. Az E1–E44 a head-re igazolatlan. |
| `feladatok.py ellenoriz` | OK | — | `python eszkozok/feladatok.py ellenoriz` → `262 brief, 0 hiba, 0 figyelmeztetés`, exit 0; hat JELENTÉS sor más briefekről (F101, F134, F153, F205, F235, F52). |
| Commit-szabály | ELTÉRÉS | `da587e74` | `git log -1 --format=%B da587e74` → csak „F249: a friss main beolvasztva”, `Co-Authored-By` sor nélkül. Az `5480ebc2`-n megvan. |
| L1. törölt sorok | OK | — | Numstat: 2 törölt sor, mindkettő átírás: 1 MUNKAMENET-sor újratördelve, 1 generált 3.11-es E45-sor cserélve. Adatsor nem törlődött. |
| L2. kulcslefedettség | OK | `adat/terv_lepesek.tsv:5` | Az új tábla egyetlen kulcsa (`241`, `P3`) megvan a lépés-táblában. |
| L3. a „nulla-diff” hatóköre | OK | — | Csak a munkafa-fájl és a külső forrás között áll, kikapcsolt sorvég-átalakítással. A commitolt blobra nem (lásd G3). |
| L4. adattábla-sorszám | OK | `adat/terv_bemenetek.tsv` | `git diff --numstat origin/main...HEAD -- adat konkordancia`: új tábla, +1 adatsor (a 3 sorból 1 megjegyzés, 1 fejléc). Más `.tsv` nem változott; a Δ a 10-es küszöb alatt van, bontási napló nem kell. |
| L5. ⛔ pontok | OK | — | A briefben nincs ⛔ pont. |
| Tanulmány-ellenőrzés | nem él | — | A diff nem hoz tanulmányfájlt. |

Az ELTÉRÉS-ek súlyossági sorrendben:

1. **Hiányzik a jelentés.** A `naplok/F249_jelentes.md` nincs a diffben, így a brief 3. elfogadási feltétele (első sor mért szám, „Mérce” a vakfolttal szó szerint) a head-en nem teljesül.
2. **A SEMA 2.82 és a kapu eltér.** A `/` szeparátort a kapu nem kényszeríti; a `.`, egy könyvtár és a `.git/...` is elfogadott `bemenet`.
3. **A Sol-terv blobja nem bájtazonos a forrással.** A git a 14 CRLF sorvéget LF-re váltotta; a szöveg azonos, a munkafa-fájl bájtra egyezik.
4. **A `da587e74` merge-commit `Co-Authored-By` sor nélkül áll.**

Az E1–E44 a head-re igazolatlan, amíg nincs CI-futás vagy helyi `futtat.py`.

A megengedett parancskörön túl két csőben `tail`-t, egyben `grep -c`-t használtam a kimenet szűkítésére; fájlt nem írtam.

### Válasz az 1. ellenőrzéshez
1. Jelentés: ez a fájl (a „Mérce” a vakfolttal szó szerint).
2. Javítva (`0eb18bae`): a kapu elutasítja a visszaperjelet, a `.`-t, a `.git`-et és a szegmens-pontos `appdata`-t (a részszó-egyezés megszűnt); új teszt: UNC, `~`, `naplok\terv.md`, `.`, `.git/config`. A könyvtár-bemenet szándékosan marad (a helylista lehet könyvtár).
3. Elvetve: a repó LF-politikája (`.gitattributes`, F4/E11) szándékos; a szöveg azonos, a munkafában a másolat bájtra egyezik a forrással.
4. Elvetve: a `da587e74` gépi main-beolvasztás; a tartalmi commitokon (`5480ebc2`, `0eb18bae`, a jelentés commitja) a `Co-Authored-By` sor megvan, a merge-commit újraírása a pusholás előtti történetet bolygatná haszon nélkül.

## Zárás
Készült: tábla (1 sor), E45-bővítés, 16 E45-teszt zöld (a szigorítás után is), SEMA 2.82, Sol-terv a repóban, MUNKAMENET-mondat. Nyitott: a CI-futás a PR-on (az E1–E44 helyben nem futott teljesen: a gép sorában a 218c gazda lapgen-futása miatt a `push_elott.py --reszleges` az F217-lépésnél várt); a PR és a merge-kérés az integrátornál.
