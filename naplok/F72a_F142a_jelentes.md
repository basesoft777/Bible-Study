# F72a_F142a — az N-F72a és az N-F142a javítása

**Mért lelet:** 460 alias-sor marad az `--alias` újrafuttatása után, a 164 arámi sor bájtra azonos (előtte 296 maradt, a 164 elveszett); a `Sir` 6. fejezetétől mind az 5 igehelyet fogadó alparancs hibával áll meg, proveniencia-sor nélkül (előtte 4 alparancs n=0 proveniencia-sort írt).

- **Modell:** Claude Opus 5.6 (`claude-opus-5-6`); kért: `claude-sonnet-5-6`. A session az eltérést jelezte, és megállt; a szerkesztő a „új Sonnet-session, vagy itt, Opus 5.6-tal” kérdésre ezt írta: „Mehet”. A session ezt az itteni munka engedélyének vette.
- **A szerkesztő szava, 2026-12-23:** „Két kis eszközhiba javítása a felhőben, ugyanúgy, mint a mai N183/N181”
- **Ág, alap:** `claude/beautiful-sagan-uz1xr6`, alap: origin/main `bf0a997`.
- **Proveniencia:** scope=konkordancia/BDB_strong_alias.tsv + BDB_strong_alias_elvetett.tsv + BDB_aram_potlas.tsv + BDB_teljes_unabridged.tsv (ideiglenes másolaton) és a lekerdez.py öt alparancsa | forras=eszkozok/teszt_bdb_strong_alias.py + eszkozok/teszt_lekerdez_sir.py + eseti mérőszkript | ts=2026-12-24

## Mi javult

- **N-F72a** (`9dcee78`): az `--alias` beolvassa a mai táblát, és a nem általa írt sorokat a saját 296 sora után, változatlanul, a mai sorrendben megtartja. A saját sort a proveniencia-mező `forras=eszkozok/bdb_strong_potlas.py --alias` jele azonosítja.
  - Kulcsütközésnél, idegen fejlécnél, CRLF-nél, hiányzó záró újsornál és hibás mezőszámnál írás nélkül megáll.
  - A két tábla előbb ideiglenes fájlba készül el, csak utána cserélődik le.
  - A mai időbélyeggel (`2026-10-05`) futtatva az eredmény bájtra azonos a mai alias-táblával.
  - A `BDB_teljes_unabridged_README.md` „FIGYELEM” bekezdése a mai viselkedést írja le.
- **N-F142a** (`bd0a6b6`, javítókör: `9dbe88d`): a `sir_ellenorzes` a lekérdezés előtt fut, minden `igehely` és `szakasz` argumentumra (`gerinc`, `scan --szakasz`, `lxx-hid`, `tsk`, `karoli`; más alparancs nem fogad igehelyet, ezt teszt őrzi).
  - 1–5. fejezet: az eredmény és a proveniencia változatlan, a stderr egy sort kap.
  - A 6. fejezettől, a 6. fejezetbe átnyúló tartománynál is: hiba, 1-es kilépési kód, proveniencia-sor és `--naplo`-bejegyzés nélkül.
  - **A briefen túl:** a STEPBible-alak (`Sir.24.5`, `Sir.2.8`) is hiba, mert ott a Siralmak `Lam`. A `tsk` erre eddig szintén n=0 proveniencia-sort írt.

## Az elvetett tábla 6 kieső sora

Az `--alias` után a `BDB_strong_alias_elvetett.tsv` 233 sorból 227 lesz (`scope=ideiglenes másolat | forras=eseti mérőszkript | ts=2026-12-24`) (kiesik: H1753, H3367, H3848, H6433, H7560, H8065). A hatás az olvasóira, ideiglenes másolaton mérve:

| olvasó | ma (233) | újrafuttatás után (227) |
|---|---|---|
| `bdb_aram_potlas.py`, arámi elvetett sor | 173 | 167 |
| `bdb_aram_potlas.py --duplikacio` | 170 elfogadott, mind a fő táblában | ugyanaz |
| `bdb_aram_potlas.py --m1` (a `BDB_aram_potlas.tsv`-t írja) | 173 sor | **167 sor, a 6 kiesik** (`scope=ideiglenes másolat | forras=eseti mérőszkript | ts=2026-12-24`) |
| `bdb_aram_beemeles.py`, a mai pótlás-táblával | 164 alias, 6 pótlás, 0 ütközés | ugyanaz |
| `bdb_aram_beemeles.py`, az `--m1` után | 164 alias, 6 pótlás | **164 alias, 0 pótlás: az `--m2` megáll** |

Az eltérés tehát csak akkor jelenik meg, ha az `--alias` után az `--m1` is lefut; ezt a README kimondja. A `teszt_bdb_aram_potlas.py` (173 sort vár) és a `teszt_bdb_aram_beemeles.py` (az elvetett táblát az origin/main-hez méri) az új elvetett táblával bukna. A két szkript nem változott.

## Teszteredmény

| teszt | a javítás előtt | utána |
|---|---|---|
| `teszt_bdb_strong_alias.py` (új, 8 teszt) | 7 teszt bukott | zöld |
| `teszt_lekerdez_sir.py` (11 régi + 8 új) | az első kör 7 új tesztjéből 5 bukott, a 11 régi zöld; a javítókör 2 tesztje (egy új, egy bővített) a `bd0a6b6` kódján bukott | 19 zöld |
| `teszt_lekerdez_naplo.py` (8) | zöld | zöld |
| `teszt_bdb_aram_beemeles.py` | zöld | zöld |

A `test_elvetett_kiesok`, a `test_mas_konyvet_nem_erint` és a `test_vers_szama_nem_fejezet` már a javítatlan kódon is zöld volt; őrtesztek.

## Ami a beolvasztást akadályozza: az E56 kapu

A `push_elott.py` és az `ellenoriz.py` közül az utóbbi 0 sértést ad, az előbbi az E56-on (lapszintű hibaszám, F1) **HIBA**: a `eszkozok/lekerdez.py` és a `BDB_teljes_unabridged_README.md` lapbemenetnek számít, ezért a kapu újramérést kér. A kijárat (`lap_hibaszam.py --generalj`, majd `--meres`) lapot generál repón kívüli mappába, és az `adat/lap_hibaszam.tsv`-t írja; a brief mindkettőt tiltja. A kérdés a szerkesztőnél van; a döntésig a kapu piros.

## Javítókör (az 1. ellenőrzés után)

| eltérés | eredmény |
|---|---|
| 1. az E56 piros, és a jelentés nem említi | a jelentésbe került (fent); a feloldás a szerkesztő döntése |
| 2. a `tsk` a `Sir 24,5`, `Sir 24.5`, `Sir 4:1–6:3` alakra n=0 sort ír | javítva (`9dbe88d`), a teszt mindhárom alakot fedi mind az öt alparancson |

Az ellenőr megjegyzése a megtartott, de közben a fő táblába került kulcsról nem eltérés: a brief csak az újonnan számolt kulccsal való ütközésre kér megállást, és ma nincs ilyen sor.

## Teljes helyi kapu

- `push_elott.py` a `3d59e31` fejen: két bukott lépés, az E2–E39 (E32, E56) és az F251 lapgen-tesztsor; a többi lépés zöld.
- Az E2–E39 az `abe5fd1` fejen újrafuttatva (`futtat.py`): egyetlen HIBA maradt, az E56.
- Az F251 nem teszthiba miatt bukott: a rendszer a futó folyamatot memóriahiány miatt leállította (13,9 GB a 16 GB-os konténerben). Fájlonként, egymás után futtatva az `abe5fd1` fejen mind a 62 tesztfájl zöld (1278 teszt, 5 kihagyva), új bukás nincs. A teljes sor egy folyamatban itt nem futott végig; **helyben pótlandó**.
- Az ág feltöltése a piros E56 mellett történt, a session push-emlékeztető hookja nyomán; PR nem nyílt.

## Talált, nem javított hibák (a szerkesztőre várnak)

A brief a hatókör bővítése előtt kérdést kér, ezért ezek változatlanok. Mind az origin/main-en is fennáll.

1. **A `teszt_bdb_strong_potlas.py` 6 tesztje bukik** (22 zöld): ötnek a várt értéke az F72 beemelése előtti, a hatodik a 2. pont hibája. Ez a hatodik, a `teszt_m2_ujrafuttatas_nem_ir`, ráadásul az éles `BDB_teljes_unabridged.tsv`-be ír. Ebben a menetben is átírta (három sort a fájl végére vitt); a fájl visszaállt a commitolt állapotra, a diffben nincs benne.
2. **A `bdb_strong_potlas.py --m2` nem idempotens:** a H0747, a H4123 és a H4725 sorát az F72 hat sora mögé viszi; a tartalmuk nem változik.
3. **A `bdb_aram_beemeles.py --m2 --jovahagyva` ma mindig megáll:** a saját sorai nélküli alias-táblát az origin/main teljes táblájához méri. A README korábbi tanácsa (az `--alias` után ezt kell futtatni) ezért nem is működött.
4. **A `teszt_bdb_aram_potlas.py` bukik:** a BDB9285-öt az alias-táblában tiltja, pedig az F72 beemelte.
5. **Ismeretlen könyvre a `tsk`, a `gerinc` és a `scan --szakasz`** (`Xyz 3:3`), a `tsk` a STEPBible-alakra is (`Gen.1.1`), n=0 proveniencia-sort ír hiba helyett. Ugyanaz a hibafajta, mint az N-F142a, de nem a `Sir`-é.

**A 2. ellenőrzés után:** az E32 HIBA (a `9dcee78` átírta a proveniencia-sort, benne egy régi, már kiosztott döntés-helyőrzővel) javítva (`2ade202`): a sor bájtra az eredeti. Formai tétel, új ellenőri kör nem kell hozzá; a kapu igazolja. Az E56 változatlanul a szerkesztőre vár.

A 2. ellenőri jelentés egy sorában az E26 kapu gépi javítása (`helyorzo_atiras.py --ir`) a régi döntés-helyőrzőt a kiosztott számra (DT42) írta át; más nem változott benne.

## Független ellenőrzés — 1. ellenőrzés

ELTÉRÉS: 2 tétel

**Brief:** nincs fájl (a szerkesztő szövege a hívásban: N-F72a és N-F142a) · **Tartomány:** `bf0a997..f1f72c5` · **Szint:** teljes · **CI:** nincs futás (az ág nincs pusholva); helyette a párhuzamos `push_elott.py` kimenete (`kapu.txt`, alap `bf0a9976`, fej `f1f72c53`). A `kapu.txt` az olvasáskor még nem zárult le: az E1–E56 (`futtat.py`, `ellenoriz.py`) eredménye megvan, a legutolsó olvasott sor az F282-kapu.

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 0. modell (ellenőr) | OK | `.claude/agents/fuggetlen-ellenor.md` | kért: `opus`; tényleges: Claude Opus 5.6 (`claude-opus-5-6`) |
| 0. modell (menet) | OK, jelölve | `naplok/F72a_F142a_jelentes.md:5` | A kért modell Sonnet 5.6 volt, a tényleges Opus 5.6. A jelentés és mindhárom commit trailere (`git log --format=%(trailers…)`) a ténylegest írja. A jelentés kimondja, hogy a „Mehet”-et a session értelmezte engedélynek. A diffben nincs `modell` mezős adatsor |
| code-review (`medium bf0a997..f1f72c5`) | 2 lelet | — | 1. lelet (vesszős `Sir`): saját futtatással igazolva, l. N-F142a (b). 2. lelet (elavult megtartott alias-sor): a kódból igazolva, a brief szerint nem eltérés, l. a megjegyzést |
| N-F72a: 460 sor, a 164 arámi bájtra azonos | OK | `eszkozok/bdb_strong_potlas.py:693-738` | `python eszkozok/teszt_bdb_strong_alias.py` → `Ran 8 tests … OK`. Saját számlálás az éles táblán (Grep, count): `bdb_aram_beemeles.py --m2` 164 sor, `bdb_strong_potlas.py --alias (…ts=2026-10-05` 296 sor, együtt 460 |
| N-F72a: sorrend, kétszer futtatva ugyanaz | OK | `eszkozok/teszt_bdb_strong_alias.py:83,87` | `test_azonos_idobelyeggel_a_tabla_bajtra_azonos`, `test_ketszer_futtatva_ugyanaz` zöld |
| N-F72a: ütközésnél megáll, a fájl érintetlen | OK | `eszkozok/bdb_strong_potlas.py:728-731` | az ellenőrzés az írás előtt áll; `test_utkozesnel_megall_iras_nelkul` zöld, mindkét fájlt bájtra veti össze |
| N-F72a: a két tábla csak együtt íródik | OK | `eszkozok/bdb_strong_potlas.py:710-721` | előbb két `.tmp`, utána két `os.replace`; `test_ha_a_masodik_tabla_nem_keszul_el_egyik_sem_irodik` zöld |
| N-F72a: a 6 kieső elvetett sor | OK | `konkordancia/BDB_strong_alias_elvetett.tsv:34,82,100,168,202,216` | Grep: mind a 6 Strong `aram` sor az elvetett táblában, és saját sora van a fő táblában (`BDB_teljes_unabridged.tsv:8095-8100`); `test_elvetett_kiesok`: 233 → 227 |
| N-F72a: hatás az olvasókra, a jelentésben | OK | `naplok/F72a_F142a_jelentes.md:22-34` | A kódból levezethető: a `bdb_aram_potlas.py:59-65,199` az elvetett `aram` soraiból épít (173−6=167); a `bdb_aram_beemeles.py:70-88` a pótlás-táblából számol, ezért csak az `--m1` után tér el; a `:209` 164/6-ot követel, különben megáll. A számokat futtatással nem mértem (táblát írna). A két szkript nem változott |
| N-F72a: README „FIGYELEM” | OK | `konkordancia/BDB_teljes_unabridged_README.md:190` | a szöveg a mai kódnak megfelel (296 saját, 164 megtartott, 233 → 227, `--m1` tilalma) |
| N-F72a: a teszt a javítás előtt bukik | OK, a diffből levezetve | — | A régi `alias()` a 296 számolt sort írta ki, beolvasás és ütközésvizsgálat nélkül (a `git diff` `-` sorai), tehát a 460-as, a megtartó és a megállási teszt nem teljesülhetett. A „8-ból 7 bukott” számot nem futtattam: a régi kód előállítása a megengedett parancsokon kívül esik |
| N-F142a: (a) 1–5. fejezet | OK | `eszkozok/lekerdez.py:182-203` | mind az 5 alparancs lefutott `Sir 2:8`-ra: egy figyelmeztető sor és a proveniencia (`lxx-hid` n=24, `tsk` n=15, `karoli` n=1) |
| N-F142a: `Sir 2:8` változatlan | OK | `adat/auditok.tsv:169-171` | a rögzített n=24 / 15 / 1 egyezik a mai futással; a `forras` mező mai alakja a diff előtti kódból jön, a diff nem érinti |
| N-F142a: (b) 6. fejezettől hiba, szabályos alak | OK | `eszkozok/lekerdez.py:195-199` | `Sir 24:5`, `Sir 24`, `Sir 1-24`, `Sir 5:1-24:5`, `Sir 24:5–7`, `Sir 24:5a`: `hiba: …`, rc=1, proveniencia-sor nélkül. A `gerinc`, `scan`, `lxx-hid`, `karoli` alparancson a `Sir 24`, `Sir 1-24`, `Sir 5:1-24:5`, `Sir 24:5–7` alakot futtattam, a `tsk`-n a `Sir 24:5`, `Sir 6`, `Sir 24:5–7`, `Sir 24:5a` alakot |
| N-F142a: (b) 6. fejezettől hiba, vesszős és pontos alak | **ELTÉRÉS** | `eszkozok/lekerdez.py:171-179` | `python eszkozok/lekerdez.py tsk "Sir 24,5"` → rc=0, `proveniencia: scope=range:Sir 24,5 … n=0`; ugyanez `Sir 24.5`-re és `Sir 4:1–6:3`-ra (nagykötőjel). Ok: a `_sir_sirak` csak `:` és `-` mentén vág, és a `24,5` nem `isdigit()`. A `--naplo` a `:1026-1032` szerint be is jegyezné (kódból, nem futtattam). A stderr ráadásul tévesen a Siralmakra figyelmeztet. A vesszős alak a `tsk` saját kimenete (`Sir 2,17`). A másik négy alparancs ezekre rc=1-gyel, proveniencia nélkül áll meg |
| N-F142a: `JSir`, a táblák `Sir` kulcsa | OK | `eszkozok/lekerdez.py:149-150` | `tsk "JSir 2:8"` n=15, figyelmeztetés nélkül; `.tsv` nincs a diffben. A `JSir 24:5` továbbra is n=0 sort ad, ezt a brief érintetlenül kéri |
| N-F142a: a régi tesztek zöldek, új teszt alparancsonként | OK | `eszkozok/teszt_lekerdez_sir.py:101-187` | `python eszkozok/teszt_lekerdez_sir.py` → `Ran 18 tests … OK`; `teszt_lekerdez_naplo.py` 8 OK; `teszt_strong_util.py` 24 OK; `teszt_szo_eredet.py` 20 OK |
| N-F142a: minden igehelyes alparancs lefedve | OK | `eszkozok/lekerdez.py:166` | a `--help` 9 alparancsa közül 5 fogad igehelyet; `test_minden_igehelyes_alparancs_a_listaban` őrzi |
| N-F142a: a `nave_bontas.py` marad | OK | — | `git diff --numstat bf0a997..f1f72c5 -- eszkozok/nave_bontas.py` üres |
| Zárás: a kapuk (`ellenoriz.py`, `push_elott.py`) | **ELTÉRÉS** | `adat/lap_hibaszam.tsv:0` | `kapu.txt`: `HIBA E2-E39 (futtat.py)`, `E56 (HIBA: 1)`, F1: a mért fej (`a5e02be`) óta lapbemenet változott (`eszkozok/lekerdez.py`, `konkordancia/BDB_teljes_unabridged_README.md`). A CI ugyanezt HIBA-ként adja (`eszkozok/ellenorzes/szabalyok.py:5387`). A kijárat lapot generál és az `adat/lap_hibaszam.tsv`-t írja; mindkettőt tiltja a brief, ezért kérdés kell a szerkesztőhöz. A jelentés a piros kaput nem említi. Az `ellenoriz.py` (E1) zöld |
| Zárás: a két további HIBA a kapuban | OK (a klón sekély) | — | `teszt_lepes_jelzes.py` („az F231 lépései a main-ben vannak”) és F282 („git show 908ba9b7:… nem olvasható”): a klón sekély (`.git/shallow` létezik, 421 commit), a diff ezeket a fájlokat nem érinti |
| Zárás: a két tétel LEZÁRVA, hash-sel | OK | `NYITOTT_FELADATOK.md:37,64` | `bd0a6b6` és `9dcee78`, mindkettő a tartományban (`git log`) |
| Zárás: jelentés, első tartalmi sora a mért lelet | OK | `naplok/F72a_F142a_jelentes.md:3` | számmal kezd; a „mind az 5 alparancs hibával áll meg” állítás a vesszős alakra nem igaz (l. fent) |
| Zárás: két külön commit, draft PR, a PR első sora | OK / NEM ELLENŐRIZHETŐ | — | két kódcommit és egy lezáró commit (a hash miatt szükséges); PR még nincs |
| A jelentés „Talált, nem javított hibák” 1–2. pontja | NEM ELLENŐRIZHETŐ | `naplok/F72a_F142a_jelentes.md:51-52` | a `teszt_bdb_strong_potlas.py` és az `--m2` futtatása tiltott (az éles táblába ír); a `git diff --stat` üres, a munkafa tiszta |
| Ugyanott a 3–5. pont | OK | `naplok/F72a_F142a_jelentes.md:53-55` | 3.: `bdb_aram_beemeles.py:232-236` a saját sorok nélküli táblát az origin/main teljes táblájához méri. 4.: `teszt_bdb_aram_potlas.py` → `AssertionError: BDB_strong_alias.tsv` (`:67`), a diff nélkül is, mert a tábla nem változott. 5.: `tsk "Sirák 24:5"` és `tsk "Lam.2.8"` n=0 sort ad |
| A1 | OK | `naplok/F72a_F142a_jelentes.md:8` | a mért számok mellett proveniencia-sor áll |
| A2 | OK | `NYITOTT_FELADATOK.md:37,64` | mindkét tétel kódja a tartományban van; az N-F142a lezárása a vesszős alak miatt a javításig hiányos |
| A3–A5 | nem érintett | — | a diffben nincs párhuzam, Remez/Sod réteg, nevesített tanító |
| A6 (E12–E15) | OK | — | a `kapu.txt` a `futtat.py` HIBA-szintű találatai közül csak az E56-ot sorolja |
| 1. kiszűrt vagy törölt sorok | OK | — | adatsor nem törlődött: `git diff --numstat … -- '*.tsv'` üres. A jövőbeli `--alias` hatása: alias 0 törölt, elvetett 6 törölt (mind `aram`) |
| 2. kulcstartomány | nem érintett | — | adattábla nem változott |
| 3. a „nulla-diff” hatóköre | OK | — | nulla: minden `.tsv`, `lexikon/`, `nyilt_mag/`, `nave_bontas.py`, `bdb_aram_potlas.py`, `bdb_aram_beemeles.py`. Nem nulla: 2 eszköz, 2 teszt, README, `NYITOTT_FELADATOK.md`, jelentés |
| 4. adattáblák Δ-ja (E17) | OK | — | `adat/*.tsv` és `konkordancia/*.tsv`: egyik sincs a diffben, Δ = 0; bontási napló nem kell |
| 5. a brief tiltásai (tábla, lap, merge) | OK | — | `.tsv` és generált lap nincs a diffben; merge nem történt |
| diéta: olvasó-szerver tesztek | nem futtatva | `eszkozok/teszt_futtat.py:57,62` | a diff az olvasó kódját és a lassú tesztek lefedett fájljait nem érinti |

**ELTÉRÉS-ek súlyossági sorrendben**

1. **E56 piros.** A PR ebben az állapotban a CI-n megbukik. A két kért fájl (`lekerdez.py`, a BDB README) lapbemenetnek számít, a feloldás viszont lapgenerálás és az `adat/lap_hibaszam.tsv` írása, amit a brief kizár. A szerkesztő döntése kell; a jelentésben is szerepelnie kell.
2. **A `tsk "Sir 24,5"`, `"Sir 24.5"` és `"Sir 4:1–6:3"` továbbra is n=0 proveniencia-sort ír**, rc=0-val, a Siralmakra szóló téves figyelmeztetéssel. A tesztben egyik alak sem szerepel.

**Megjegyzés, nem eltérés.** Az `--alias` a megtartott sort akkor is bent hagyja, ha a kulcsa közben saját sort kapott a fő táblában: az `alias_szetvalogat` (`bdb_strong_potlas.py:352`) az ilyen Strongot kihagyja, így nincs ütközés. A brief csak az újonnan számolt kulcsokkal való ütközést kérte. Ma nincs ilyen sor: a `teszt_bdb_aram_beemeles.py` (`:55`) zöld, és mind a 164 kulcsra ellenőrzi, hogy nincs a fő táblában.

## Független ellenőrzés — 2. ellenőrzés

ELTÉRÉS: 2 tétel

**Brief:** nincs fájl (a szerkesztő szövege az 1. ellenőrzés hívásában: N-F72a és N-F142a) · **Tartomány:** a különbség `f1f72c5..3d59e31e5`, a teljes `bf0a997..3d59e31e5` · **Szint:** teljes · **CI:** nincs futás; helyette a `push_elott.py` kimenete a `3d59e31e` fejen (`kapu2.txt`, már nem sekély klón). A `kapu2.txt` végén záró összegző sort nem láttam; az utolsó olvasott sor az F282-kapu, addig egyetlen HIBA-lépés van benne (`futtat.py`).

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 0. modell | OK | — | ellenőr: kért `opus`, tényleges Claude Opus 5.6 (`claude-opus-5-6`). A tartomány mind a hat commitjának trailere Opus 5.6 (`git log --format=%(trailers…) bf0a997..3d59e31e5`) |
| code-review (`medium f1f72c5..3d59e31e5`) | OK | — | üres leletlista |
| Az 1. ellenőrzés 2. eltérése (vesszős, pontos, nagykötőjeles `Sir`) | OK, megoldva | `eszkozok/lekerdez.py:171-183` | `python eszkozok/lekerdez.py <alparancs> …` a `Sir 24,5`, `Sir 24.5`, `Sir 4:1–6:3` alakra mind az öt alparancson: `hiba: …`, rc=1, proveniencia-sor nélkül. A `tsk`-n további alakok is hibát adnak: `Sir 4:1—6:3`, `Sir 4,1-6,3`, `Sir 24.5-7`, `Sir 1–24`, `Sir 024:5` |
| Nem hibázik-e túl sokat az új szűrő | OK | `eszkozok/lekerdez.py:175-182` | `tsk` a `Sir 2,8`, `Sir 2:8-10`, `Sir 2:8–10`, `Sir 2,8-10`, `Sir 2:8,10`, `Sir 1:20-2:8`, `Sir 5` alakra rc=0 és figyelmeztetés. `gerinc` és `scan` a `Sir 2:8-10`-re n=14, ill. n=2 |
| `Sir 2:8` és `JSir 2:8` változatlan | OK | `adat/auditok.tsv:169-171` | `lxx-hid` n=24, `tsk` n=15, `karoli` n=1, mint a rögzített sorokban; `tsk "JSir 2:8"` n=15, figyelmeztetés nélkül |
| Az új tesztek | OK | `eszkozok/teszt_lekerdez_sir.py:152-181` | `teszt_lekerdez_sir.py` → `Ran 19 tests … OK`; a hibát adó lista mind a három hiányzó alakot tartalmazza, alparancsonként. `teszt_lekerdez_naplo.py` 8, `teszt_bdb_strong_alias.py` 8, `teszt_strong_util.py` 24, `teszt_szo_eredet.py` 20: OK |
| A javítókör tesztje a `bd0a6b6` kódján bukik | OK, a diffből levezetve | `naplok/F72a_F142a_jelentes.md:41` | a régi `_sir_sirak` a `24,5`-re hamisat adott; ezt az 1. ellenőrzés futtatással mérte (rc=0, n=0). A „2 teszt” számot nem futtattam |
| Az 1. ellenőrzés 1. eltérése (E56) | **ELTÉRÉS**, nyitva | `adat/lap_hibaszam.tsv:0` | `kapu2.txt`: `E56 (HIBA: 1)`, F1, ugyanaz a két fájl (`eszkozok/lekerdez.py`, `konkordancia/BDB_teljes_unabridged_README.md`). A jelentés már kimondja (`naplok/F72a_F142a_jelentes.md:47-49`), a feloldás a szerkesztő döntése |
| E32 a teljes tartományon | **ELTÉRÉS**, új lelet | `eszkozok/bdb_strong_potlas.py:725` | `kapu2.txt`: `E32 (HIBA: 1, JELENTES: 11)`: a `DT42` kiosztott helyőrző (DT42) string-literálban áll. A szöveg régi, de a sort a `9dcee78` átírta (`git diff bf0a997..3d59e31e5`: `-`/`+` pár), ezért a kapu most erre a PR-ra jelzi; a CI-ben is HIBA (`eszkozok/ellenorzes/szabalyok.py:3207`). Az 1. ellenőrzés ezt nem találta meg: az akkori kapu csak az E56-ot jelezte, valószínűleg a sekély klón miatt, mert a kiosztó commit (`53aa8b801`, 2026-10-05) korábbi a klón akkori kezdeténél (2026-12-21). A jelentés nem említi |
| Az 1. ellenőrzés két környezeti HIBÁ-ja | OK, megszűnt | — | `kapu2.txt`: `RENDBEN teszt_lepes_jelzes.py`, `RENDBEN F282 …`; tehát valóban a sekély klón okozta |
| E1 (`ellenoriz.py`) | OK | — | `kapu2.txt`: `RENDBEN E1 (ellenoriz.py)` |
| `NYITOTT_FELADATOK.md` | OK | `NYITOTT_FELADATOK.md:37` | a különbség egyetlen sora a `9dbe88d` hash hozzáadása; a commit a tartományban van |
| A jelentés: a bemásolt 1. ellenőrzés szó szerinti | OK | `naplok/F72a_F142a_jelentes.md:70-120` | `git diff --no-index --numstat <ellenor_…_1.md> <jelentés>` → `71 0`: törölt vagy módosított sor nincs |
| A jelentés: az akadályok felsorolása | hiányos, az E32-tételhez tartozik | `naplok/F72a_F142a_jelentes.md:49` | csak az E56-ot nevezi meg HIBA-ként |
| A1–A2 | OK | `naplok/F72a_F142a_jelentes.md:8`, `NYITOTT_FELADATOK.md:37,64` | a két lezárt tétel kódja a tartományban van |
| A3–A5 | nem érintett | — | nincs párhuzam, Remez/Sod réteg, nevesített tanító |
| A6 (E12–E15) | OK | — | a `kapu2.txt` HIBA-ként csak az E32-t és az E56-ot sorolja |
| 1. kiszűrt vagy törölt sorok | OK | — | adatsor nem törlődött |
| 2. kulcstartomány | nem érintett | — | adattábla nem változott |
| 3. a „nulla-diff” hatóköre | OK | — | `git diff --numstat bf0a997..3d59e31e5 -- '*.tsv' lexikon nyilt_mag eszkozok/nave_bontas.py` üres |
| 4. adattáblák Δ-ja (E17) | OK | — | egyetlen `.tsv` sincs a diffben, Δ = 0 |
| 5. a brief tiltásai (tábla, lap, merge) | OK | — | nem sérült; a munkafa tiszta (`git diff --stat` üres) |

**ELTÉRÉS-ek súlyossági sorrendben**

1. **E56 (nyitva):** szerkesztői döntés nélkül a PR a CI-n megbukik.
2. **E32 (új, kis javítás):** `eszkozok/bdb_strong_potlas.py:725`. A kapu két kijáratot ad. Az `# e32-kihagy` jelölés a sorban a proveniencia szövegét érintetlenül hagyja. A `DT42`-re írás viszont a 296 saját sor provenienciáját megváltoztatná a következő `--alias` futáskor, és a `test_azonos_idobelyeggel_a_tabla_bajtra_azonos` tesztet elbuktatná. A jelentés akadály-szakaszába is be kell kerülnie, ha nem javul.

**Megjegyzés, nem eltérés.** A `tsk` a `sir 24:5`, a `Sir24:5` és a `Sir 2:8; 24:5` alakra ma is n=0 proveniencia-sort ír. Az első kettőt a szűrő nem ismeri fel `Sir`-nek; ez az ismeretlen könyvnév általános esete, amelyet a jelentés 5. nyitott pontja már leír. A harmadik több igehelyet ad egy olyan parancsnak, amely egyet vár.
