Mérce: a hat küszöbös lap megjelenített BDB-kártyáin a páratlan zárójel · Állapot: félbehagyva, kiadás utánra halasztva (WIP) · Következő: a kiadás után, az 1. tétel (lezárási távolság) döntésével · Akadály: nincs; a kör szándékosan áll

# F241 — BDB-ZAROJEL-MEGJELENITES: állapot (2026-12-14)

**Mért lelet:** a mai generátor friss kimenetén a hat küszöbös lap megjelenített BDB-kártyáin 0 látható páratlan zárójel áll már a javítás előtt is; a javított ág kimenete a négy generálható lapon betűre azonos a main-ével. A szabálynak a küszöbös lapokon ma nincs hatása, ezért a kör a kiadás utánra halasztva (az orkesztrátor döntése a szerkesztő elve szerint: „mivel nem érinti a küszöbös lapokat a kiadás utánra halasztjuk. De legyen minden felmérve besorolva”).

Alap: a szerkesztő 2026-12-14: „Igen, javítsuk” (a kérdés: „Javítsuk a BDB forrásbeli páratlan zárójeleit egyetlen megjelenítési szabállyal?”). Ág: `claude/f241-bdb-zarojel-megjelenites` (PR nincs). Gazda: Opus 5.5; kódoló: Sonnet 5.5; független ellenőr: Opus 5.5.

## 1. A hat lapos mérés

Proveniencia: scope=HAMART-001, ISTENTISZT-001, TEREMT-001, ANTROP-001, ALVIL-001, TEREMT-002 (`adat/lap_kuszob.tsv` szerinti küszöbös lapok, az orkesztrátor listája) | forras=VPS gyors próba a gépsoron (`lapgen_gyors_proba.py --id …`), előtte: main `c3181f51e` → `~/.pardes/bdbzar_elotte`, utána: az ág `81f53a690` → `~/.pardes/bdbzar_utana`; számláló: `python eszkozok/d23_szamlalok.py --ok BDB-ZAROJEL-MEGJELENITES` (az ág kódja) | ts=2026-12-14

| Lap | Előtte | Utána | Megjegyzés |
|---|---|---|---|
| HAMART-001 | 0 | 0 | a commitolt (régebbi generálású) lapon 2 (1425 H0127, 1574 H2403); a mai generátor már nem mutatja |
| ISTENTISZT-001 | 0 | 0 | a H7121 kártyája (a 519-es kivétellistán): 0 — a szócikk hibás része nem kerül a lapra |
| TEREMT-001 | 0 | 0 | |
| ANTROP-001 | 0 | 0 | a H5315 kártyája: 0 |
| ALVIL-001 | — | — | a main-en sem generálható (B47: a kézi forrássor `forras=` értéke nem ismert mód: `LXX_OS/*.tsv`); a commitolt lapon 0 |
| TEREMT-002 | — | — | a main-en sem generálható (B47: a Kivonatban kézi forrássor vagy belső jelölő áll); a commitolt lapon 0 |

A négy generálható lap látható szövege előtte és utána betűre azonos. Az ALVIL-001 és a TEREMT-002 generálási bukása várt állapot: a parkoló motívumok régi adata nem javul (`IRANY.md`).

## 2. A független ellenőr 8 eltérése (`c3181f51e..81f53a690`)

1. **Súlyos — OCR-záró:** „A héber betű után nyitva maradt „(” 116 helyen áll (102 Strong). Ebből 104-nél 20 karakteren belül ott a „ׅ” (U+05C5), vagyis a forrás záró jele csak torzult. A szabály ehelyett a szegmens végén zár: a távolság mediánja 173 karakter, a legnagyobb 1093.” (példa: H1004 fej). A meglévő OCR-védelmet (`lapgen/bemenet/kartya.py:142`, `olvaso_szerver/bdb_szelet.py:957`) kikerülte.
2. **Súlyos — utalásjel:** „18 forrássorban a „(K^§ 53, 2 a)” típusú „a)” valójában a záró jel (H0002, H0003, H0006, H0143, H0228…), és a szabály egy fölös „)”-t tesz a szegmens végére.” (a régi `zarojel_hibak` itt a nyers párosításra esett vissza, az új nem).
3. Közepes: az olvasón a fej egészét egyenlítette ki, csak utána bontotta részekre (a „)” más részbe került).
4. Közepes: szakaszhatáron szétvágott pár (az ellenőr szerint 51 Strong): az egyik szegmens végére fölös „)”, a másikból elmarad.
5. Közepes: a kiadási zárójel-kapu (`szotar_javitas.nyersjel_hibak`) a kiegyenlítés után vak lett (BDB-n 654 → 0 Strong).
6. Fontos: a `d23_szamlalok.py` többi számlálója a teljes azonosítót (`TEREMT-002`) `TEREMT-002-001`-gyé képezte (csendes nullák).
7. Alacsony: a lapon a „^” szóközre cserélődik („K § 57 b)”), a számláló ezt hibának vette.
8. Alacsony: a lezárás a záró „—” után került („; —)”).
Továbbá: az angol eredeti fa is változott; a `zarojel_javit` kétszer futott, és a `bdb_rovidites` második példányban töltődött be az olvasón.

## 3. A javítókör állása (WIP commit az ágon)

- Kész, tesztelve: 2 (közös `zarojel_hibak` a `bdb_rovidites.py`-ban, nyers visszaeséssel), 3 (az olvasón részenként), 6 (egységes lapazonosító, a `mind` a -002 lapot is méri), 7, 8, 9 (csak a magyar szöveg), 10 (egyszeri `zarojel_javit`, egy modulpéldány; DB nélkül nem futtatva).
- Kész, de döntést kér: 5 — a kapu a kiegyenlítés előtti szöveget kapja (`szocikkek` `nyers` kulcs); a `lapgen/bemenet/gerinc.py` 1 soros változása ütközik a #1224-gyel (rebase kell). Mérve: a kapu találata main 654, ág 654 Strong, eltérő kimenet 0.
- Félkész: 1 — a 116 OCR-nyitó (102 Strong) érintetlen marad; a kiegyenlítés után a teljes adaton **559 lezárás marad 457 Strongon**, a „(”-től a szegmens végéig mért távolság medián 157, max 4116 karakter, 152 darab 300 felett. Nyitott kérdés: elfogadható-e ilyen messzi lezárás, vagy távolsági küszöb / más szabály kell (a szerkesztőé, ha a kör folytatódik).
- 4 — mérve: **37 Strong**, amelyen a szakaszhatár vágja szét a párt (szócikkszinten kiegyensúlyozott, szegmensen páratlan): H0256 H0414 H0905 H1121 H1272 H1566 H1874 H1888 H2095 H2199 H2685 H3068 H3092 H3254 H3319 H3384 H3985 H4294 H4374 H4449 H4916 H4984 H5125 H5248 H5264 H5564 H5674 H5750 H6083 H6524 H6566 H7043 H7094 H7426 H7804 H8120 H8529. Az ellenőr 51-et jelzett; a különbség nincs vizsgálva.
- Tesztek: `teszt_bdb_rovidites.py` 54, `teszt_d23_szamlalok.py` 18, `teszt_bdb_tagolas.py` új tesztje, `lapgen/tesztek/teszt_szotar_javitas*.py` zöld. **Piros:** `lapgen_terkep.py --ellenoriz` (a `gerinc.py` változása miatt; `--ir` nem futott). Az olvasó (`blokkok.py`) tesztjei DB-t kérnek, nem futottak. Újraellenőrzés nem volt.

## 4. Talált hiba (előzmény, nem ennek az ágnak a hibája)

`eszkozok/teszt_bdb_tagolas.py` `test_repo_szintu_regresszioor` a main-en is bukik („946 > 440”), és nincs az `adat/ismert_helyi_bukasok.tsv`-ben. Az integrátorra vár (az orkesztrátornak jelezve, 2026-12-14).

## 5. Folytatáskor

Rebase a main-re (a #1224 után), a TERKEP `--ir`, az 1. tétel döntése, a VPS teljes kapu (az olvasó-tesztekkel), újraellenőrzés a különbségre, utána a hat lapos mérés újra (elvárt: 0 → 0, látható változás nélkül) és az olvasó szókártyáinak mérése (itt van a hatás).
