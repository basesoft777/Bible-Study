# F241 KI23.9 — döntés-előkészítés: az átemelt BDB-javítások két tanú nélkül

**Mért lelet:** a vak mintában a rés–dálet és a B78 osztály hibás: ott a 118 cseréből 25-nél a régi alak volt a jobb; a többi hét osztály 438 cseréjéből 6-nál.
Állapot: a szerkesztő válaszáig adat nem változik, a napló nincs lezárva. Ítélő: három Opus-alágens a kulcs nélkül (`claude-opus-5-6`), a javításokat nem ők írták. Mag 20261223; kiértékelő: `archivum/bdb_egyreteg/vak_kiertekel.py`.

## 1. Vak minta: a Sefaria által nem igazolt és a szócikk nélküli cserék
| Osztály | Minta | az új a jobb | a régi volt jobb | egyforma vagy nem dönthető | az új hibátlan |
|---|---|---|---|---|---|
| szórend | 100 | 99 | 1 | 0 | 86 |
| kötőjel (maqqéf) | 100 | 100 | 0 | 0 | 71 |
| mém–pé | 100 | 99 | 1 | 0 | 61 |
| hivatkozás és „[…]” | 100 | 90 | 4 | 6 | 90 |
| csak mássalhangzós egyezés (külön kért osztály) | 50 | 50 | 0 | 0 | 34 |
| átírás | 14 | 14 | 0 | 0 | 12 |
| egyéb | 74 | 74 | 0 | 0 | 66 |
| **rés–dálet** | 27 | **13** | **11** | 3 | 5 |
| **B78 (magyar)** | 91 | **37** | **14** | 40 | 35 |

- „Az új a jobb, de nem hibátlan”: a cserén kívüli másik hiba maradt a helyen (rafe, elszakadt geres, másik betű); ez nem a csere hibája.
- A 31 rontott csere név szerint: `vak/rontott.tsv`.
- A B78 14 rontott cseréjéből 9 könyvnév (pl. H1046: „1Krón” → „Neh”, a Sefaria szerint 1Krón 11:27), 4 vers- vagy fejezetszám, 1 zárójel. A 40 egyformából 32-nél mindkét alak csak írásjelben tér el egy kiesett szír szó helyén.
- A hivatkozás-osztály 4 rontott cseréje mind hamis „[…]”: a nyomtatottban nincs kiesett szó (H2498, H7139, H5471, H5953). A 94 eldöntött sorból 59-nél csak a szövegkörnyezet döntött.
- Korlátok: a szövegkörnyezet a mai, javított szöveg; osztályonként egy ítélő; 0 hiba 100 sorból kb. 3%-os felső hibakorlátot jelent, 50-ből kb. 6%-ost.

## 2. A Sefaria a szórendnél
- 21 038 ellenőrizhető szópárból 88 ellentétes a TAHOT-tal (0,42%); 537-nél mindkét sorrend áll; 10 421 nem ellenőrizhető (`sefaria_szorend.tsv`).
- A cserék közül csak a régi sorrend áll a Sefariában 14 angol és 15 magyar helyen, mindkettő 24 és 30 helyen. A H0430 ilyen: a vers (Bír 20:27) az új alakot igazolja, a Sefaria a fordítottat írja.
- A Sefaria tehát a szórendnél erős, de nem hibátlan tanú; ahol a vers mást mond, a vers dönt.

## 3. Ellentmondó helyek
115 (angol 26, magyar 89); név szerint, az idézett vers szavaival: `ellentmondas.tsv`. Az első mérés 57-et adott; a különbség a könyvnévcserék, főleg a B78-é. A vers az újat igazolja 35-nél, a régit 3-nál, mindkettőt 3-nál, egyiket sem 57-nél, 17-nél nincs idézett vers.

## 4. Alaki, tanú nélkül is bevihető osztály (D59): a gép bájtra újraszámolja
| Osztály | angol | magyar | Szabály |
|---|---|---|---|
| kötőjel a rafe helyén, ha a csere más nem változtat | 1909 | 2207 | az F105 `maqqef_javit` (`archivum/bdb_egyreteg/bdb_rovidites.py`) |
| „Sh®°ôl” → „Sheʾôl”, ill. „Seól” | 34 | 23 | rögzített pár |

Mérő: `archivum/bdb_egyreteg/alaki_meres.py`. A többi kötőjeles csere (1942 angol, 2329 magyar) más hibát is javít, vagy a szabály nem adja ki. **Nem alaki:** a szórend, a betűcsere, az igehely, a könyvnév és a „[…]” beszúrása (2135 angol): az utóbbi azt állítja, hogy a nyomtatottban ott szó áll. A `geres_hely` már ma is alaki szabály.

## 5. Mit kell a beolvasztónak elfogadnia (külön PR, nem ennek a tasknak a munkája)
1. **Sémaváltozás:** ha a tábla új oszlopot kap (`adat/bdb_szakaszok.tsv`: `eredet`), a visszajátszás a közös oszlopokat vesse össze, az új oszlopot név szerint, naplózott engedéllyel hagyja ki; a tábla eleji `#` sorokat is. Ma az 1. sornál megáll.
2. **Metaadat-mezők:** `adat/bdb_szakaszok.tsv` `belso_fejek` (4 cella), `adat/forditasok.tsv` `megjegyzes` (7711 cella; a kiinduló érték lehet üres, ezt a napló ma tiltja). Szükséges: naplózható `származtatott` sor üres `regi`-vel, csak ezekre a mezőkre.
3. **`forras_hash`:** 246 sor kiinduló hash-e nem a szakasz SHA-1-e volt, a beolvasztás mégis frissítette; ezek `származtatott` sorát okkal kell elfogadnia.
4. **Utómérés:** új, zárt osztály az átemelt élő javításnak (`ATEMELT::<osztály>`), csak a `bdb_pr` láncra és csak a naplóban ma álló cserékre (fájl-hash), a szerkesztő döntésére hivatkozva; új csere nem kerülhet bele. A többi szabály marad.
5. **Két új alaki szabály** a 4. pont szerint, a saját nevükön; meglévő szabály nem változik.

A minőségőr M5 próbája ugyanígy: ma minden szórendcserét a Macula egész szavaival igazoltat, ez az átemelt 14 187 angol és 16 040 magyar szórendcserére nem teljesül.

## 6. A gazda javaslata a szerkesztőnek (az (A) szigorítva)
- **Marad:** szórend, kötőjel, mém–pé, átírás, egyéb, a valódi igehelycsere.
- **Nyers alak, név szerint nyitott:** a rés–dálet és a B78 minden cseréje, amelyet sem a Sefaria az adott helyen, sem az idézett vers nem igazol; az ellentmondó helyek, ahol a vers nem az új alakot igazolja; a vak minta 31 rontott cseréje.
- **„[…]”:** csak ott marad, ahol a Sefaria szócikke mutatja a kiesett szót; a többi jelölt.
