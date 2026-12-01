# F250 jelentés — A lapgenerátor gépi modultérképe

**A szerkesztő szava:** „Igen, most” (2026-12-01, chat; az integrátor üzenete) — a mért eredmény: a térkép (`eszkozok/lapgen/TERKEP.md`) a main-en 43 889 bájt, kb. 14,3 ezer token; a Z13-ágon (`origin/claude/218c-z13-egy-hely-2`, 4dca6a04) 44 002 bájt, kb. 14,3 ezer token. A tokenszám becslés (karakter/3), mert pontos tokenizáló a gépen nincs. A 10. gazda betájolása kb. 64 ezer token volt. A Z13-szám az első változaton mért: a javítókör után a main-en 101 bájttal kisebb lett.

## Mérce
A kapu azt védi, hogy a commitolt térkép a kód és a sablontábla mai állapotából gépileg előáll; azt nem, hogy a gazdának elég-e az eligazodáshoz (a tokenszám mért, de nem kapu), és a változóból összerakott sablonkulcsot sem látja, csak a konstanst és az előtagot. Az integrátor ezt a mondatot változatlanul jóváhagyta (2026-12-01): a dinamikus kulcsok előtagja a térképen elég; a méret maradjon kb. 14,3 ezer token alatt.

## A menet
- Modell-ellenőrzés: kért Opus, a session `claude-opus-5-5`; egyezik.
- Befogadás: szám 250 (`kovetkezo_szam --foglal`), brief `F250_LAPGEN_MODULTERKEP_BRIEF.md`, a „mehet” az integrátor üzenetéből. `feladatok.py ellenoriz`: 0 hiba; szint: `teljes`, 2 kör. A `fuggesek` 241 → 250 függést vezet le (`eszkozok/lapgen/*` ↔ `TERKEP.md`). Ez a térkép-újragenerálás kötelezettsége a Z13 PR-ján, nem sorrendi akadály: az integrátor most indította (az IRANY 218c-sorának harmadik kivétele).
- `eszkozok/lapgen_terkep.py`: AST (docstring, nyilvános def/class, `lapgen.*` importok, string-konstansok) + `adat/lapgen_sablonok.tsv` (`kulcs`, `szakasz`). A lapszakasz-tábla a `szakaszok.py` `SzakaszLeiro(...)` hívásaiból és a `bekotes.py` `rend.bekot(...)` hívásaiból épül. A fordított mutató a kulcscsoportot (két tag) modul:függvény-re képezi le. Az azonos helyű csoportok egy sorba kerülnek, az előtaggal elért kulcsok külön állnak.
- Technikai döntések: a térkép sorszámot nem ír (a függvénytörzs szerkesztése nem avítja el; teszt). A docstringből kimarad a `DT-F…`/`N-F…` helyőrzős zárójel (E26: a számkiosztó a térképet nem frissítené a kóddal együtt). A pont nélküli string csak a `.s(...)`/`.kulcs(...)` első argumentumaként számít kulcsnak.
- E46 (`szabalyok.py`, `SZABALYOK_FUGGVENYEI`, minden futásban): újragenerál és összevet (CRLF-tűrő). Hiányzó vagy elavult térkép, illetve hiányzó csomag vagy sablontábla esetén HIBA, ezzel az üzenettel: `futtasd: python eszkozok/lapgen_terkep.py --ir, és commitold`. `E46Teszt`: 12 teszt. A SEMA 3.11 kapulista újragenerálva.
- Z13-próba: `git worktree add --detach` a scratchpadba (repón kívül), `--gyoker`-rel futtatva, utána a worktree eltávolítva. Abba az ágba nem írtam, nem pusholtam. A diff a Z13 valós változásait mutatja (pl. `d13.ok` új csoport, `s4.p11` és `s7.ures` konstans hivatkozás nélkül).
- Helyi ellenőrzés: `futtat.py` a PR-címmel 0 HIBA; `test_szabalyok.py` 336/336 zöld (az első commit után); `kis_kapuk.py` 0 HIBA.
- Szabálytól eltérés (kár nem lett): a második commit üzenete heredocon át, `-F -`-vel ment, nem UTF-8 fájlból; a log ékezetei épek.

## Független ellenőrzés — 1. ellenőrzés
ELTÉRÉS: 4 tétel

Brief: `F250_LAPGEN_MODULTERKEP_BRIEF.md` · tartomány: `origin/main...e44ecd7d` (7 fájl) · szint: `teljes` (2 kör). Ellenőr: `fuggetlen-ellenor`, Fable 5.2.

| pont | eredmény | fájl:sor | parancs / indok (rövidítve) |
|---|---|---|---|
| Hatókör (1): generátor és tartalmi elemek | OK | `eszkozok/lapgen_terkep.py` | réteg, docstring, nyilvános nevek, importok, kulcscsoportok, `→sz`, két fordított mutató, `# GENERÁLT:` fejléc megvan |
| Hatókör (1): lapszakasz-tábla | ELTÉRÉS | `TERKEP.md:19,25,26` | `miert_fontos`, `ertelmezes`, `modszertan` „nincs kész”, holott a `bekotes.py:46,53,54` beköti; az importált azonosító (`md/resek.py:12`) feloldása korán visszatér |
| Hatókör (1): `szam` kulcs | ELTÉRÉS | `TERKEP.md:381` | 8 helyből 5 nem sablonkulcs (regex-csoport, `__slots__`, paramétertípus); minden egyező string kulcsnak számított |
| Hatókör (1): pont nélküli előtag | ELTÉRÉS | `TERKEP.md:382,387` | `szamnev.*` „nincs konstans hivatkozás”, holott `md/lxx.py:19` `ny.kulcs('szamnev', …)`; a `cim`-nél `md/kolofon.py:40` kimarad |
| Szúrópróba: nevek, importok, további kulcssorok | OK | 9 modul, 5 kulcssor | `git grep`-pel egyeztetve |
| Hatókör (2): E46, teszt, SEMA 3.11 | OK | `szabalyok.py`, `SEMA.md:3277` | `E46Teszt` 9 teszt OK kétszer; az elavulás-teszt a javító parancsot várja |
| E46 vakfolt | megjegyzés | `lapgen_terkep.py`, `szabalyok.py` | ha a `fo.py` vagy a sablontábla hiányzik (átnevezés), a kapu némán zöld |
| Determinizmus, CRLF | OK (részben) | — | rendezett bejárás, CRLF-normalizálás; a CI Linuxon zöld |
| Hatókör (3): Z13-próba | NEM ELLENŐRIZHETŐ | — | a próbát nem ismételhette meg; a tokenszám becslés |
| Hatókör (4): MUNKAMENET-mondat | OK | `MUNKAMENET.md:339` | +2/−0 |
| MUNKAMENET: új szabály csere nélkül (DT944/DT952) | ELTÉRÉS (alacsony) | `MUNKAMENET.md:339` | a diff csak hozzáad; a mondatot a brief rendeli, a döntés az integrátoré |
| „Nincs benne”: a generátor kódja | OK | — | `eszkozok/lapgen/**/*.py`: 0 sor változás |
| Mellékhatás: F218 hash-őr | megjegyzés | `eszkozok/lapgen/hash_or_kapu.py:56` | a `TERKEP.md` az `eszkozok/lapgen/` alatt áll, a hash-őr érintettnek veszi (munka módban figyelmeztetés) |
| Elfogadás: CI | OK | — | a `e44ecd7d` futása `success`, 8 job zöld |
| K1, K2, E26, A1–A6, listák 1–5 | OK | — | csv nincs, wrapper a helyén, helyőrző 0; adattábla Δ = 0 |

Az ELTÉRÉS-ek súlyossági sorrendben: (1) hamis „nincs kész” három bekötött lapszakaszra; (2) a `szam` kulcs 8 helyéből 5 hamis; (3) a `szamnev.*` és a `cim` pont nélküli előtagja kimarad; (4) `MUNKAMENET.md` +2 sor csere nélkül.

### Válasz az 1. ellenőrzéshez (javítókör 1/2)
1. Javítva: az importált azonosító (`from X import NEV`) az aliasok szerint feloldódik. A tábla mind a 19 sora kötött, a három rés-szakasz is. Teszt: `test_bekotes_importalt_azonositoval`.
2. Javítva: a pont nélküli string csak a `.s(...)`/`.kulcs(...)` első argumentumaként számít kulcsnak. A `szam` helye: `md/kereszthiv`, `md/kizart`, `md/lxx`. Teszt: `test_pont_nelkuli_kulcs_csak_kulcshivasban`.
3. Javítva (ugyanazzal): `szamnev.*` → `md/lxx:szamnev`; a `cim.*` előtagban `md/kolofon:_szerzoseg` is áll. Az elért kulcsok száma 1010 → 1020.
4. Az integrátorra vár: a `MUNKAMENET.md` „Generátor-tények” mondatát a brief rendeli (az integrátor feladatleírása, 4. pont). Régi szabályt nem vettem ki és nem rövidítettem, mert ilyet csere nélkül nem írhatok át.
- A vakfolt-megjegyzésre: javítva. Ha a csomag és a tábla közül csak az egyik van meg, HIBA (`test_atnevezett_sablontabla_nem_nema`); néma zöld csak akkor marad, ha egyik sincs (idegen gyökér).
- A hash-őr mellékhatására: nem javítom, mert a `hash_or_kapu.py` a generátor kódja (a brief tiltja), és a térkép helyét a feladat írja elő. Munka módban figyelmeztetés. Ha zavar, a kizárás a generátor-gazda dolga; jelzem az integrátornak.

## Zárás
Elkészült: szkript, térkép (43 889 bájt, ~14,3 ezer token), E46 kapu 12 teszttel, SEMA 3.11, MUNKAMENET-mondat, Z13-próba. Nyitott: CI a javított fejen, merge-kérés az integrátornak. A beolvadás után a Z13 PR-jának a térképet újra kell generálnia; az E46 ezt kikényszeríti.
