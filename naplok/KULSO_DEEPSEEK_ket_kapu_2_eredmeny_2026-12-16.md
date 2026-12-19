# KÜLSŐ VÉLEMÉNY (DeepSeek, programozás)

| mező | érték |
|---|---|
| modell | deepseek-v4-pro |
| alagens | deepseek-official/deepseek-flash (bizonyitek-tabla) |
| commit | 2ce83781cb75d87420e1b38ba2afd8fa15aa4765 |
| ts | 2026-12-16 |

**Mért lelet:** a TEREMT-001 B48-sora azért 0, mert a TEREMT-001 lapja **nincs kiadva** (a Kolofon:
„nincs kiadva — feldolgozás alatt"); a kapu és az adat is helyes, a feladat premisszája („kiadott lap") téves.
A bizonyíték-tábla 51 sorban mutatja, hogy a 30 hiányzó pár túlnyomó része a lapon „van_tartalom" (más bemenetből)
vagy „nincs_adat_mondat" / „szakasz_nincs"; 2 sor „ures". A mutációs mérés az üres szakasz kapun egy valódi hiányt
tárt fel: a **9. Hatástörténet** régi bevezetőjét a szűkített szabály nem ismerte fel (0/4); a szabály
„olvasói"-jelölő-felismeréssel javítva, így 4/4-et fog meg, az eredeti lapokon az álriasztás 0 marad.

## 1. A B48: a TEREMT-001 sora

**Válasz: sem (a), sem (b) — a premissza téves.** A kapu nem hibázik, és az adat sem hiányos: a TEREMT-001 lapja
**nincs kiadva**, ezért a B48 (kiadások, átnézések, lapjavítások) 0 sora helyes.

Bizonyíték:

1. `adat/kiadasok.tsv` — a TEREMT-001-nek 0 sora. Kiadott lapok: ISTENTISZT-001 (1 kiadás), ALVIL-001 (2),
   ANTROP-001 (2), HAMART-001 (2). TEREMT-001 és TEREMT-002 nincs köztük.
2. `lexikon/TEREMT-001_TUDOMANYOS.md` Kolofonja (generált, ts=2026-11-04): „| Kiadás | nincs kiadva — feldolgozás
   alatt |", „| Próza modellje | nincs kiadva — feldolgozás alatt |", „Még nincs kiadás, ezért nincs változás sem
   rögzítve", „kiadás előtti változat, még nem idézhető". (Összevetésül: a kiadott ISTENTISZT-001 Kolofonja
   „| Kiadás | 1 |" és „1. kiadás (2026.11.04)".)
3. `adat/lap_befagyasztas.tsv`: TEREMT-001 „új cikkként, nulláról készül újra (F123), később" — befagyasztott régi lap.
4. `naplok/KIADAS_TEREMT-001_lektor.md` (2026-11-23): „a repó `lexikon/TEREMT-001_TUDOMANYOS.md` lapja befagyasztott
   régi lap".

A kapu a B48 három fájlját helyesen kezeli: a `;`-vel elválasztott utat szétbontja, mindhárom fájl `id` oszlopát
nézi, és helyesen ad 0-t a TEREMT-001-re. Az első kapu új futtatása a mai adaton változatlan (30 hiányzó pár);
a B48 soraiban TEREMT-001 0, TEREMT-002 0. Az előző kör „jogos üresség" besorolása (kivétel-javaslat: „a motívum
lapja még nem jelent meg kiadásban") helyes. **Nincs javítás, nincs új teszt** (a lépés (a) és (b) ága sem áll fenn).

## 2. A bizonyíték-tábla összesítése

`naplok/KULSO_DEEPSEEK_ket_kapu_2_bizonyitek_2026-12-16.tsv` — 51 sor (30 pár; a TEREMT-002-nek nincs
`generalt_proba` lapja, ezért 30 lexikoni + 21 `generalt_proba` sor). Oszlopok: `motivum	bemenet	fajl	szakasz	lap
lapon_most	mas_motivumok_sora	megjegyzes`.

`lapon_most` szerint: **van_tartalom 29 · nincs_adat_mondat 11 · szakasz_nincs 9 · ures 2 · lap_nincs 0**.

Motívumonként (van_tartalom / nincs_adat_mondat / szakasz_nincs / ures):

| motívum | sorok | van_tartalom | nincs_adat_mondat | szakasz_nincs | ures |
|---|---|---|---|---|---|
| ALVIL-001 | 12 | 7 | 2 | 2 | 1 |
| ANTROP-001 | 16 | 8 | 3 | 4 | 1 |
| HAMART-001 | 2 | 1 | 0 | 1 | 0 |
| ISTENTISZT-001 | 6 | 5 | 0 | 1 | 0 |
| TEREMT-001 | 6 | 3 | 3 | 0 | 0 |
| TEREMT-002 | 9 | 5 | 3 | 1 | 0 |

A 2 „ures": ALVIL-001 B40 és ANTROP-001 B40 a `generalt_proba` lapon (a 6. Értelmezés ott csak „Kézzel írandó"
helyőrző). A „mas_motivumok_sora" oszlop mutatja, hogy a táblák általában használtak: B38 285, B39 28, B67 1,
B70 116, B45 86, B40 7, B48 159, B50 3, B76 99, B46 4 (pároszlopos) sor más motívumokra. Részletek, a határértelmezések
és a régi/új lapszerkezet-különbség a TSV `megjegyzes` mezőjében állnak.

## 3. A mutációs mérés (üres szakasz kapu)

Módszer: a 17 lap 998 címsorát (minden szint) egyenként kiürítettem — a szakasz testéből csak a bevezető
sablonmondat marad, a táblázat/lista/próza és az alszakasz-címsorok törlődnek —, és a második kaput futtattam
mindegyiken. A kapu döntése szakaszonként helyi (van_tartalom / van_hiany / van_sablon), ezért a kiürítés utáni
állapot a sor-típusokból pontosan számítható; a tényleges futtatást mintán (a 9. Hatástörténet és más szakaszok
változatain) ellenőriztem.

**Álriasztás az eredeti 17 lapon: 0 HIBA a javítás előtt és után is.**

A nehéz szakasztípus a **9. Hatástörténet** (a kiváltó eset szakasza). Előtte a szűkített szabály a mai sablontáblát
ismeri; a 17 lap közül egyedül a `lexikon/HAMART-001_TUDOMANYOS.md` (új szerkezetű) tartalmazza a 9. Hatástörténetet,
de annak régi bevezetője („A szakasz azt mutatja, hogyan olvasták a motívum láncát…") nem a mai `s9.bevezeto`
(„A legkorábbi fordítók és értelmezők szóválasztása…"), ezért a kapu 0/4-et fogott meg.

**Javítás** (`eszkozok/ures_szakasz.py`): a `<!-- olvasói -->` jelölő is bevezető-jel (a sablontábla verziójától
függetlenül); a jelölt mondat sablon-egyezés nélkül is bevezetőnek számít. Így a régi lap régi bevezetője is
felismerhető, anélkül hogy a kézi („*(kézi)*") prózát vagy a táblákat bevezetőnek vennénk.

Számok (kiürítés utáni állapot, szakasztípus nélkül összesítve):

| | bevezetővel bíró szakasz | ebből HIBA | ebből jelzett_hiany | 9. Hatástörténet |
|---|---|---|---|---|
| előtte | 157 | 138 | 25 | 0/4 |
| utána | 289 | 264 | 25 | **4/4** |

Felismerés a bevezetővel bíró szakaszokon (a szabály által elvileg elérhetőkön): 264/289 ≈ **91%** HIBA; a maradék 25
a „nincs adat" (kimondott hiány) osztály, nem „üres" — ezekkel együtt a besorolás 289/289 = 100% (HIBA vagy
jelzett_hiany). A cél-eset (9. Hatástörténet) 0/4 → 4/4.

A javítás az eredeti lapokon sem ad álriasztást (0 HIBA), és négy eddig el nem ért „üres blokk" szakaszt mostantól
helyesen „jelzett_hiany"-nak jelez: ANTROP-001 „1. Alapjelentés", „13. Károli-megfelelők", „14. Rejtett / hamis
párhuzam" és TEREMT-002 „12. Tematikus index".

## Tesztek

| teszt | darab | eredmény |
|---|---|---|
| `eszkozok/teszt_bemenet_teljesseg.py` | 7 | mind zöld (OK) |
| `eszkozok/teszt_ures_szakasz.py` | 8 | mind zöld (OK; ebből 2 új: a régi „olvasói" bevezető, és a régi bevezető + „üres blokk") |

(A helyi Windows DSH-sandboxban a `tempfile.mkdtemp` a `mode=0o700` miatt nem enged almappát létrehozni, ezért a
teszteket helyileg egy `mkdtemp`-kerülő futtatóval ellenőriztem — mind a 15 zöld. A leszállított tesztfájlok a
szabványos `tempfile.mkdtemp`-t használják, a CI-n (Linux) változatlanul futnak.)

## Ami nem ment, vagy döntést kér

1. A 9. Hatástörténet régi bevezetőjét a **szabály** szintjén oldottam meg (az „olvasói" jelölő), nem a régi sablonok
   adattáblába vételével; ez a mai generátor kimenetét is javítja, az álriasztást 0-n tartja. A régi sablonok
   adattáblába vétele továbbra is az orkesztrátor döntése (az előző kör 4. pontja).
2. A TEREMT-001 és TEREMT-002 B48-hiánya „jogos üresség" (a lap nincs kiadva); a kivétellista-javaslatot az előző kör
   adta, a `dontes_ref` számát az orkesztrátor adja.
3. A B46 (`motivum_kapcsolatok.tsv`) `id_a`/`id_b` pároszlopos; a kapu pároszlopként kezeli, de a bizonyíték-tábla
   `mas_motivumok_sora` oszlopában a 4 sort írtam (a 8 motívum-végpont összege helyett) — a megjegyzés ezt rögzíti.
4. Az előző kör diffje (`KULSO_DEEPSEEK_ket_kapu_2026-12-16.diff`) `adat/SEMA.md` hunkjának fejléce hibás
   (`@@ -3405,4 +3405,31 @@`, a tényleges tartalom 26 új sort ad), ezért a teljes diffre a `git apply`
   „corrupt patch"-et jelez. A `eszkozok/*.py` rész hibátlan és alkalmazható; a SEMA-hunk fejlécének javítása
   (`+3405,27`-re) az orkesztrátor dolga.
