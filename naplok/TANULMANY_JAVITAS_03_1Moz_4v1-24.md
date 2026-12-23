Modell: `claude-opus-5-6` (gazda, felhő; a kért modell Opus 5.6, egyezik)

# F75 TM2.1, 3. menet: `genezis/1Moz_4v1-24_bovitett.md` — menetnapló (2026-12-23)

*Ág: `claude/f75-tm2-1`. Brief: `naplok/F75_MENET_BRIEF.md`; terv: `naplok/F75_TERV_2026-12-23.md` 9.2; felülíró: `naplok/F75_IRANYITAS.md`. A tanulmánynak nincs kereszthivatkozás-naplója a `genezis/naplok/` alatt.*

## A leletek

| # | Lelet | Forrás | Állapot |
|---|---|---|---|
| 1 | 2. szakasz, 4:2: Ábel neve H1892; a versben a H1893 áll | audit, 1. pont (ELTÉRÉS) | javítva: H1893, a jelentés „személynév”; a „pára, lehelet” szójáték (H1892) értelmezésként marad |
| 2 | 3. szakasz, ⚠️ „Nód”: a jelképes olvasat Westermann nevén nem igazolt, a másik oldal csak „mások” | audit, 5. pont (RÉSZBEN); forráslap 3.; irányítás, TM2.1 | javítva: a jelképes olvasat kikerült, a földrajzi megnevezett képviselőket kapott |
| 3 | 3. szakasz, Sod: angol „later” | audit, „További megfigyelések” | javítva: „később” |
| 4 | 6. szakasz: az „Alkalmazás és tanítványság” rész és a nevesített tanítók | irányítás, 1–2. pont | javítva: az egész rész törölve |
| 5 | 3. szakasz, ⚠️ „Lámek dala”: a „próza szerves része” olvasatnak nincs képviselője | saját keresés; irányítás, 3. pont | javítva: a második olvasat törölve |

**Mérleg: 5 lelet, 5 javítva, 0 meghagyva.** Döntés: DT-F75i (`dontesek/uj/f75-tm2-1.md`).

## Mi változott, és miért

- **1. Ábel neve.** A H1892 („pára, lehelet”) a fejezetben nem fordul elő, a versben a H1893 személynév áll. A Strong-szótár a H1893-at a H1892-vel azonos szónak mondja („the same as H1892”), ezért a cella az azonos alakú szóra mutat, a Préd 1:2-vel együtt. A javítás proveniencia-sora a tanulmány 2. szakaszában, a tábla alatt áll.
- **2. Nód.** Westermann jelképes olvasata nem igazolt, más jelképes képviselő sincs (forráslap 3b), ezért az állítás kimaradt. A megmaradt oldal képviselői a forráslap 3. pontjából: Josephus Flavius (3a), Keil–Delitzsch és a *Cambridge Bible* (3b, a „meghatározhatatlan vidék” közlése). Jamieson–Fausset–Brown nem került be: csak azt közli, hogy sokan Arabia Petraeával azonosítják. A kommentárokat ez a menet nem nyitotta meg újra. A pont már nem két szemben álló olvasat, hanem a hely azonosíthatóságának kérdése; a tanulmány más állítása nem épült a jelképes olvasatra (a 2. szakasz „bujdosás (földje)” jelentése a szóé, változatlan).
- **5. Lámek dala.** Az audit ezt a pontot nem jelezte. Az irányítás 3. szabálya szerint képviselő nélkül az állítás kimarad (ugyanígy: DT1248, 2.). A forráslapon ehhez nincs név. Westermann és Cassuto olvasata marad, a „vitatott” szó vele együtt kikerült. **A kapitány figyelmébe.**
- A Sod érve és a P/R/D rétegek nem változtak; a kivétel egyetlen érvet sem döntött meg.

## Törölt helyek (irányítás, 6. pont)

- 6. szakasz, „Alkalmazás és tanítványság”: a három számozott válasz.
- 6. szakasz, „Nevesített tanítók szemszögéből”: Derek Prince, Smith Wigglesworth és Kenneth Hagin ismertetése, forrássora és a közös összegzés.
- 3. szakasz, ⚠️: Nód jelképes olvasata; Lámek dalának „próza szerves része” olvasata.

## Lekérdezések

- `lekerdez.py scan H1892 --szakasz "1Móz 4"`: `scope=range:1Móz 4 | forras=TAHOT_kivonat.tsv | strong=H1892 | n=0 | ts=2026-12-23T17:08Z`
- `lekerdez.py scan H1893 --szakasz "1Móz 4:2"`: 1 igehely, 2 szó-előfordulás. `scope=range:1Móz 4:2 | forras=TAHOT_kivonat.tsv | strong=H1893 | n=1 | ts=2026-12-23T17:08Z`
- `lekerdez.py scan H1892 --szakasz "Préd 1:2"`: 1 igehely, 5 szó-előfordulás. `scope=range:Préd 1:2 | forras=TAHOT_kivonat.tsv | strong=H1892 | n=1 | ts=2026-12-23T17:10Z`
- `lekerdez.py eredet H1893`: `scope=Strong+OSHL+TAHOT-teljes | forras=Strong_szotar.tsv+OSHL_lexikalis_index.tsv+TAHOT_kivonat.tsv | strong=H1893 | n=1 | ts=2026-12-23T17:10Z`
- `lekerdez.py scan H8669` (a „háromszor” állítás ellenőrzése): 3 igehely, 3 szó-előfordulás: 1Móz 3:16, 1Móz 4:7, Én 7:10. `scope=TAHOT-teljes | forras=TAHOT_kivonat.tsv | strong=H8669 | n=3 | ts=2026-12-23T17:08Z`
- A Nód-pont és a Lámek-pont átfogalmazása: `manual`, a forráslap alapján.
- Adattáblában a H1892 és a H1893 nem áll (`adat/elofordulasok.tsv`, `adat/jeloltek.tsv`, `adat/kulcsszavak.tsv`; `manual`, `grep`).

## Javítókör (a 3. kapitány besorolása, a #1486 kommentje, 2026-12-23)

| # | Tétel | Állapot |
|---|---|---|
| 1 | 4. szakasz, Remez: a *tesuká* harmadik helye | javítva: Én 7:11 helyett Én 7:10, a proveniencia-sor a bekezdés alatt; a fájlban máshol nem állt |
| 2 | 3. szakasz, Lámek dala | javítva: kikerült a vitás pontok listájából, a lista alatt megjegyzésként áll, Westermann és Cassuto nevével; új állítás nincs benne |
| 3 | 6. szakasz, poligámia | javítva: a „minden kommentár szerint” kikerült; az állítás marad, mert a mondat a szövegre hivatkozik (a bűn eszkalálódása, a bosszúdal), `manual` |
| 4 | 4. szakasz vége, a motívumnapló-kivonatra mutató sor | javítva: törölve, mert a kivonat nem létezik |

**4 tétel, 4 javítva.** Lekérdezés: `lekerdez.py scan H8669`: 1Móz 3:16, 1Móz 4:7, Én 7:10; `scope=TAHOT-teljes | forras=TAHOT_kivonat.tsv | strong=H8669 | n=3 | ts=2026-12-23T17:33Z`

## Észrevett, nem javított

- 4. szakasz, Remez: a „két ritka szó” a *másal* igére nem igazolt.
- 3. szakasz, „A Kain jele mibenléte”: a jel „valószínűbb értelmezése” mellett nincs megnevezett képviselő; a tanulmány saját mérlegelése, nem vitás oldal, ezért maradt.
- 7. szakasz: a „hiábavalóvá lenni” származtatás a H1892-é (← H1891), nem a személynévé; a mondat a kulcsszó-tábla szójátékára utal, és így igaz maradt.
- Önellenőrzés: a „spirituális” szóról azt írja, hogy nincs a szövegben; a Sodban áll („spirituális elvet”).

## Ellenőrzés

- A verziósorokon kívül a tanítói lista nevei, az „Alkalmazás és tanítványság” és a „képviselő nem azonosítva”: 0 találat (`manual`, `grep`).
- `tanulmany_ellenorzes.py`: Strong a versben OK 13, eltérés 0. `scope=1 tanulmány | forras=TAHOT_kivonat.tsv+TAGNT_kivonat.tsv+TBESH.txt+TBESG.txt+Karoli_1908.tsv+motivumlog/PaRDeS_motivumok.md | ts=2026-12-23T17:11Z`
