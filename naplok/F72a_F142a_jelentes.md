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

## Talált, nem javított hibák (a szerkesztőre várnak)

A brief a hatókör bővítése előtt kérdést kér, ezért ezek változatlanok. Mind az origin/main-en is fennáll.

1. **A `teszt_bdb_strong_potlas.py` 6 tesztje bukik** (22 zöld): ötnek a várt értéke az F72 beemelése előtti, a hatodik a 2. pont hibája. Ez a hatodik, a `teszt_m2_ujrafuttatas_nem_ir`, ráadásul az éles `BDB_teljes_unabridged.tsv`-be ír. Ebben a menetben is átírta (három sort a fájl végére vitt); a fájl visszaállt a commitolt állapotra, a diffben nincs benne.
2. **A `bdb_strong_potlas.py --m2` nem idempotens:** a H0747, a H4123 és a H4725 sorát az F72 hat sora mögé viszi; a tartalmuk nem változik.
3. **A `bdb_aram_beemeles.py --m2 --jovahagyva` ma mindig megáll:** a saját sorai nélküli alias-táblát az origin/main teljes táblájához méri. A README korábbi tanácsa (az `--alias` után ezt kell futtatni) ezért nem is működött.
4. **A `teszt_bdb_aram_potlas.py` bukik:** a BDB9285-öt az alias-táblában tiltja, pedig az F72 beemelte.
5. **Ismeretlen könyvre a `tsk`, a `gerinc` és a `scan --szakasz`** (`Xyz 3:3`), a `tsk` a STEPBible-alakra is (`Gen.1.1`), n=0 proveniencia-sort ír hiba helyett. Ugyanaz a hibafajta, mint az N-F142a, de nem a `Sir`-é.
