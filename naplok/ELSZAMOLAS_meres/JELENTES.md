# KI22.11 — elszámolás: ítélet → adat → cikk → olvasó

**Mért lelet:** 5897 bevitelre való ítéletsorból (bevitt + hiányzó) bevitt 939 (teljesen mért 15, adatban bent, de a megjelenítés nem mért 924), hiányzó 4958 (részben, azaz javítórétegben bent 1783; nincs bevíve 2038; nem mérhető 1137). Egyedi (kulcs szerinti) hely: 5427 bevitelre, ebből bevitt 937, részben 1502, nincs bevíve 1981, nem mérhető 1007.

`scope=a tablak.tsv minden elszámolt táblája | forras=eszkozok/elszamolas/elszamolas.py (tablak.tsv, profilok.tsv), mérő: eszkozok/azonossag (alap c666ad894, mért: 33e512160) | ts=2026-12-23T00:41`

Összes ítéletsor: 34497, 175 elszámolt táblában; okkal kimaradt 28600 (nem hiba, nem igazolt, felülírt stb.: nem hiányzó sor); maradék 0.

`bevitt (teljesen mért)` = minden értelmezhető réteg J, az angol nyers adat is. `bevitt (adatban, megjelenítés nem mért)` = az adatban mérten ott a javítás, de a cikkre / olvasóra nincs mérő vagy H. A nyers adattáblát a javítások többsége nem írja át: ami csak javítórétegben (B78, forrásjavítás-tábla, lapgen) van bent, az `részben`.

A mért adat: a `33e512160` commit (origin/main, az ágba olvasztva; a saját ág csak `eszkozok/elszamolas/` és `naplok/ELSZAMOLAS_meres/` fájlokat ad hozzá). Az eszköz adatot nem ír, ítéletet nem bírál felül. A négy réteg a KI22.2 mérőé; a cikk a lapgen függvényeivel, lap nélkül mérve.

## 1. Nem gépi ítéletfájlok (nincs benne a fenti számokban)

Soronkénti ítéletet hordoznak, de nem parszolhatók vagy nincs ítéletoszlopuk. Becsült sorszám: 723.

| fájl | becsült sor | ok |
|---|---|---|
| naplok/BDB_SZAKASZ_HU_JAVITAS_naplo.md | 15 | illesztőhiba-ítélet szabad szövegben (F144, lezárt javítás naplója) |
| naplok/KOZVETETT_TANU_meres/l12_sorok.tsv | 467 | tanúolvasatok ítéletoszlop nélkül; a JELENTES szerinti 38 írható betűcsere soronként nincs megjelölve |
| naplok/KULSO_CLAUDEAPI_allitas_harmadik_2026-12-16.md | 13 | harmadik próza-ítélet (13 lefutott tétel: 6 igazolt, 5 hamis, 2 vitatott), folyó szövegben |
| naplok/KULSO_CODEX_ALLITAS_HAMART-001_elomeres_2026-12-16.md | 139 | állításonkénti próza-ítélet felsorolásban (139 tétel: 9 hamis, 20 vitatott, 8 nem eldönthető); nincs tsv párja |
| naplok/KULSO_CODEX_ALLITAS_ISTENTISZT-001_elomeres_2026-12-16.md | 77 | állításonkénti próza-ítélet felsorolásban (77 tétel: 4 hamis, 4 vitatott, 13 nem eldönthető); nincs tsv párja |
| naplok/VERSMEGF_MT_JAVITAS_naplo.md | 12 | versmegfeleltetés-ítélet szabad szövegben (F146, lezárt javítás naplója) |

## 2. Jegyzék

Jelölt fájl: 719 — elszámolt 175, kizárt 501, összefoglaló (`szulo`) 37, nem gépi 6. Minden jelölt fájl pontosan egy besorolást kap (`eszkozok/elszamolas/tablak.tsv`, okkal).

## 3. Láncok

`scope=az elszámolt táblák láncai | forras=eszkozok/elszamolas/elszamolas.py (tablak.tsv, profilok.tsv), mérő: eszkozok/azonossag (alap c666ad894, mért: 33e512160) | ts=2026-12-23T00:41`

| lánc | ítélet | bevitelre | bevitt (teljesen mért) | bevitt (adatban, megj. nem mért) | hiányzó | ebből nincs bevíve | részben | nem mérhető | kimaradt | kimaradt, de bent | maradék |
|---|---|---|---|---|---|---|---|---|---|---|---|
| bdb_igehely | 12664 | 1587 | 1 | 0 | 1586 | 456 | 1086 | 44 | 11077 | 140 | 0 |
| bdb_szorend | 11945 | 1748 | 0 | 0 | 1748 | 1422 | 293 | 33 | 10197 | 30 | 0 |
| pontcim | 1813 | 289 | 0 | 0 | 289 | 0 | 0 | 289 | 1524 | 0 | 0 |
| sece_betu | 1279 | 206 | 0 | 0 | 206 | 92 | 114 | 0 | 1073 | 2 | 0 |
| glossza | 1223 | 350 | 0 | 335 | 15 | 2 | 0 | 13 | 873 | 0 | 0 |
| szamlalo | 974 | 524 | 0 | 0 | 524 | 0 | 0 | 524 | 450 | 0 | 0 |
| glossza_minta | 496 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 496 | 0 | 0 |
| f34 | 465 | 159 | 0 | 0 | 159 | 0 | 159 | 0 | 306 | 8 | 0 |
| homonim | 371 | 76 | 0 | 68 | 8 | 8 | 0 | 0 | 295 | 7 | 0 |
| karoli_vers | 346 | 243 | 0 | 242 | 1 | 1 | 0 | 0 | 103 | 0 | 0 |
| karoli_lemma | 282 | 281 | 0 | 279 | 2 | 2 | 0 | 0 | 1 | 0 | 0 |
| dok | 282 | 35 | 14 | 0 | 21 | 10 | 0 | 11 | 247 | 0 | 0 |
| thayer_dontes | 241 | 10 | 0 | 0 | 10 | 0 | 10 | 0 | 231 | 68 | 0 |
| karoli_strong | 221 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 221 | 0 | 0 |
| gloss_k47 | 210 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 210 | 0 | 0 |
| olvaso_talalat | 207 | 27 | 0 | 0 | 27 | 0 | 0 | 27 | 180 | 0 | 0 |
| atolvasas | 200 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 200 | 0 | 0 |
| f070_nyers | 148 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 148 | 0 | 0 |
| karoli_xref | 142 | 27 | 0 | 0 | 27 | 19 | 0 | 8 | 115 | 0 | 0 |
| allitas_teremt | 128 | 25 | 0 | 0 | 25 | 0 | 0 | 25 | 103 | 0 | 0 |
| lxx_strong | 126 | 23 | 0 | 0 | 23 | 23 | 0 | 0 | 103 | 0 | 0 |
| thayer_ocr | 125 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 125 | 0 | 0 |
| lsj | 82 | 82 | 0 | 0 | 82 | 0 | 82 | 0 | 0 | 0 | 0 |
| f070_minta | 80 | 28 | 0 | 0 | 28 | 0 | 0 | 28 | 52 | 0 | 0 |
| szotari_jel | 80 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 80 | 0 | 0 |
| lap_lelet | 80 | 69 | 0 | 0 | 69 | 0 | 0 | 69 | 11 | 0 | 0 |
| allitas_antrop | 66 | 19 | 0 | 0 | 19 | 0 | 0 | 19 | 47 | 0 | 0 |
| lxxbdb_konyv | 64 | 33 | 0 | 0 | 33 | 0 | 30 | 3 | 31 | 0 | 0 |
| f293 | 44 | 37 | 0 | 0 | 37 | 0 | 0 | 37 | 7 | 0 | 0 |
| f197 | 40 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 40 | 0 | 0 |
| kivetel | 36 | 3 | 0 | 0 | 3 | 0 | 0 | 3 | 33 | 0 | 0 |
| probahely | 17 | 12 | 0 | 0 | 12 | 3 | 9 | 0 | 5 | 0 | 0 |
| zsoltar | 15 | 4 | 0 | 0 | 4 | 0 | 0 | 4 | 11 | 0 | 0 |
| glossza_bukott | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 0 | 0 |
| **összesen** | 34497 | 5897 | 15 | 924 | 4958 | 2038 | 1783 | 1137 | 28600 | 255 | 0 |

Egyedi hibahelyek (a bevitt és hiányzó sorok kulcsonként, a legrosszabb osztállyal; ugyanaz a hely több táblában egyszer):

| lánc | egyedi | bevitt (teljes) | bevitt (adatban) | részben | nincs bevíve | nem mérhető |
|---|---|---|---|---|---|---|
| bdb_szorend | 1644 | 0 | 0 | 199 | 1412 | 33 |
| bdb_igehely | 1411 | 1 | 0 | 910 | 456 | 44 |
| szamlalo | 396 | 0 | 0 | 0 | 0 | 396 |
| glossza | 350 | 0 | 335 | 0 | 2 | 13 |
| pontcim | 289 | 0 | 0 | 0 | 0 | 289 |
| karoli_lemma | 281 | 0 | 279 | 0 | 2 | 0 |
| karoli_vers | 243 | 0 | 242 | 0 | 1 | 0 |
| f34 | 159 | 0 | 0 | 159 | 0 | 0 |
| sece_betu | 156 | 0 | 0 | 104 | 52 | 0 |
| lsj | 82 | 0 | 0 | 82 | 0 | 0 |
| homonim | 75 | 0 | 67 | 0 | 8 | 0 |
| lap_lelet | 69 | 0 | 0 | 0 | 0 | 69 |
| f293 | 37 | 0 | 0 | 0 | 0 | 37 |
| lxxbdb_konyv | 32 | 0 | 0 | 29 | 0 | 3 |
| dok | 30 | 13 | 0 | 0 | 8 | 9 |
| f070_minta | 28 | 0 | 0 | 0 | 0 | 28 |
| karoli_xref | 27 | 0 | 0 | 0 | 19 | 8 |
| olvaso_talalat | 27 | 0 | 0 | 0 | 0 | 27 |
| allitas_teremt | 25 | 0 | 0 | 0 | 0 | 25 |
| allitas_antrop | 19 | 0 | 0 | 0 | 0 | 19 |
| lxx_strong | 18 | 0 | 0 | 0 | 18 | 0 |
| probahely | 12 | 0 | 0 | 9 | 3 | 0 |
| thayer_dontes | 10 | 0 | 0 | 10 | 0 | 0 |
| zsoltar | 4 | 0 | 0 | 0 | 0 | 4 |
| kivetel | 3 | 0 | 0 | 0 | 0 | 3 |

## 4. Kimaradt okonként

| okkód | sor |
|---|---|
| nem_hiba | 9448 |
| eldontetlen | 6695 |
| nem_igazolt | 7420 |
| elvetett_javaslat | 17 |
| felulirta | 4416 |
| ellentmondas | 529 |
| befagyasztott | 19 |
| mar_kezelt | 48 |
| nem_adatjavitas | 8 |

## 5. Rétegek (a bevitt és hiányzó sorokon)

| réteg | J | R | H | - (nem jeleníti meg) |
|---|---|---|---|---|
| angol | 8 | 3535 | 1281 | 1073 |
| magyar | 516 | 2709 | 1954 | 718 |
| cikk | 1223 | 1972 | 2585 | 117 |
| olvaso | 684 | 2047 | 3055 | 111 |

## 6. BDB (a KI23.5 bemenete)

`scope=bdb_igehely és bdb_szorend lánc, bevitt + hianyzo | forras=eszkozok/elszamolas/elszamolas.py (tablak.tsv, profilok.tsv), mérő: eszkozok/azonossag (alap c666ad894, mért: 33e512160) | ts=2026-12-23T00:41`

BDB-láncok: 3335 bevitelre való sor; részben (javítórétegben bent, a nyers adat rossz) 1379, nincs bevíve 1878, nem mérhető 77, bevitt 1. Egyedi helyen: részben 1109, nincs bevíve 1868, nem mérhető 77, bevitt 1.

Ebből a KI22.9 kéttanús lista (`TANU_meres/`) beírhatónak ítélt (D56) sora 680: részben 406, nincs bevíve 248, nem mérhető 26, bevitt 0. (A lista nem beírható sorai közül 225 van javítórétegben bent.) A soronkénti lista: `sorok.tsv`, `osztaly=hianyzo`, `ok=nincs_bevive`.

## 7. Táblánként

Teljes oszlopkészlet (alfajok, okkódok, rétegenkénti J/R/H/-): `osszesito.tsv`.

| tábla | ítélet | bevitelre | bevitt (teljesen mért) | bevitt (adatban, megj. nem mért) | hiányzó | ebből nincs bevíve | részben | nem mérhető | kimaradt | kimaradt, de bent | maradék |
|---|---|---|---|---|---|---|---|---|---|---|---|
| adat/pontcim_itelet.tsv | 883 | 289 | 0 | 0 | 289 | 0 | 0 | 289 | 594 | 0 | 0 |
| adat/sece_betucsere_itelet.tsv | 224 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 224 | 0 | 0 |
| adat/sece_homonim_itelet.tsv | 63 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 63 | 0 | 0 |
| adat/thayer_ocr_itelet.tsv | 125 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 125 | 0 | 0 |
| naplok/ALLITAS_ANTROP-001_itelet.md | 63 | 17 | 0 | 0 | 17 | 0 | 0 | 17 | 46 | 0 | 0 |
| naplok/ALLITAS_ANTROP-001_itelet_javitas.md | 3 | 2 | 0 | 0 | 2 | 0 | 0 | 2 | 1 | 0 | 0 |
| naplok/ALLITAS_TEREMT-001_itelet.md | 128 | 25 | 0 | 0 | 25 | 0 | 0 | 25 | 103 | 0 | 0 |
| naplok/BDB_HEBER_JELOLT_itelet.tsv | 54 | 1 | 0 | 0 | 1 | 1 | 0 | 0 | 53 | 1 | 0 |
| naplok/F070_MINTAOLVASAS_2026-11-30.md | 80 | 28 | 0 | 0 | 28 | 0 | 0 | 28 | 52 | 0 | 0 |
| naplok/F070_nyersjel_maradek.tsv | 148 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 148 | 0 | 0 |
| naplok/F117_itelet.tsv | 346 | 243 | 0 | 242 | 1 | 1 | 0 | 0 | 103 | 0 | 0 |
| naplok/F121_ALVIL_forditas_bukottak.tsv | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 0 | 0 |
| naplok/F121_GLOSSZA_FORDITAS_bukottak.tsv | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| naplok/F181_szuroproba.md | 142 | 27 | 0 | 0 | 27 | 19 | 0 | 8 | 115 | 0 | 0 |
| naplok/F197_proba_kulcs.tsv | 40 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 40 | 0 | 0 |
| naplok/F241_BDB_kihagyott_2026-12-19.tsv | 138 | 100 | 0 | 0 | 100 | 10 | 62 | 28 | 38 | 0 | 0 |
| naplok/F241_D20_sece_homonim_parok_itelet_2026-12-12.tsv | 79 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 78 | 1 | 0 |
| naplok/F241_D20_team_jegyzetek/K47_elveszo_glosszak.tsv | 30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 30 | 0 | 0 |
| naplok/F241_D20_team_jegyzetek/K47_gondolatjel_glossza_minta.tsv | 140 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 140 | 0 | 0 |
| naplok/F241_D20_team_jegyzetek/b81_fuggetlen_itelet.tsv | 53 | 30 | 0 | 30 | 0 | 0 | 0 | 0 | 23 | 0 | 0 |
| naplok/F241_D20_team_jegyzetek/glosszajavitas/itelet_minta.tsv | 171 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 171 | 0 | 0 |
| naplok/F241_D20_team_jegyzetek/glosszajavitas/itelet_minta2.tsv | 169 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 169 | 0 | 0 |
| naplok/F241_D20_team_jegyzetek/glosszajavitas/itelet_minta3.tsv | 156 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 156 | 0 | 0 |
| naplok/F241_D20_team_jegyzetek/pontcim/itelet_uj_vegleges.tsv | 364 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 364 | 0 | 0 |
| naplok/F241_D20_team_jegyzetek/pontcim/itelet_vegleges.tsv | 478 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 478 | 0 | 0 |
| naplok/F241_D20_team_jegyzetek/pontcim/kereszt_001_080.tsv | 8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8 | 0 | 0 |
| naplok/F241_D20_team_jegyzetek/pontcim/kereszt_081_160.tsv | 8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8 | 0 | 0 |
| naplok/F241_D20_team_jegyzetek/pontcim/kereszt_161_240.tsv | 8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8 | 0 | 0 |
| naplok/F241_D20_team_jegyzetek/pontcim/kereszt_241_320.tsv | 8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8 | 0 | 0 |
| naplok/F241_D20_team_jegyzetek/pontcim/kereszt_321_400.tsv | 8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8 | 0 | 0 |
| naplok/F241_D20_team_jegyzetek/pontcim/kereszt_401_478.tsv | 8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8 | 0 | 0 |
| naplok/F241_D20_team_jegyzetek/pontcim/uj_kereszt_001_073.tsv | 8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8 | 0 | 0 |
| naplok/F241_D20_team_jegyzetek/pontcim/uj_kereszt_074_146.tsv | 8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8 | 0 | 0 |
| naplok/F241_D20_team_jegyzetek/pontcim/uj_kereszt_147_219.tsv | 8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8 | 0 | 0 |
| naplok/F241_D20_team_jegyzetek/pontcim/uj_kereszt_220_292.tsv | 8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8 | 0 | 0 |
| naplok/F241_D20_team_jegyzetek/pontcim/uj_kereszt_293_364.tsv | 8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8 | 0 | 0 |
| naplok/F241_D20_team_jegyzetek/sece_besorolas/dontesek.tsv | 143 | 56 | 0 | 0 | 56 | 0 | 56 | 0 | 87 | 0 | 0 |
| naplok/F241_D20_team_jegyzetek/sece_betucsere/minta.tsv | 60 | 9 | 0 | 0 | 9 | 0 | 9 | 0 | 51 | 0 | 0 |
| naplok/F241_D20_team_jegyzetek/szotari_jel/minta_itelettel.tsv | 80 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 80 | 0 | 0 |
| naplok/F241_D20_team_jegyzetek/tm7_veletlen_minta.tsv | 40 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 40 | 0 | 0 |
| naplok/F241_EGYADAT_probahelyek.tsv | 17 | 12 | 0 | 0 | 12 | 3 | 9 | 0 | 5 | 0 | 0 |
| naplok/F241_KI15_besorolas_2026-12-21.md | 67 | 63 | 0 | 0 | 63 | 0 | 0 | 63 | 4 | 0 | 0 |
| naplok/F241_KI15_minimax_osszevetes_2026-12-21.md | 13 | 6 | 0 | 0 | 6 | 0 | 0 | 6 | 7 | 0 | 0 |
| naplok/F241_SZAMLALO_SZUKITES_SECE_171_itelet.tsv | 171 | 10 | 0 | 0 | 10 | 10 | 0 | 0 | 161 | 0 | 0 |
| naplok/F241_sece_homonim_parok_itelet_2026-12-13.tsv | 82 | 34 | 0 | 34 | 0 | 0 | 0 | 0 | 48 | 0 | 0 |
| naplok/F241_sece_homonim_szukites_2026-12-13.tsv | 33 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 33 | 0 | 0 |
| naplok/F286_olvasoi_talalatok.tsv | 207 | 27 | 0 | 0 | 27 | 0 | 0 | 27 | 180 | 0 | 0 |
| naplok/F293_S1_fuggetlen_itelet_2026-12-12.tsv | 44 | 37 | 0 | 0 | 37 | 0 | 0 | 37 | 7 | 0 | 0 |
| naplok/F34_M2_csere.tsv | 312 | 159 | 0 | 0 | 159 | 0 | 159 | 0 | 153 | 4 | 0 |
| naplok/F34_M2_maradek.tsv | 153 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 153 | 4 | 0 |
| naplok/GLOSSZA_FORDITAS_ige_kozos_DTF140c.tsv | 846 | 320 | 0 | 311 | 9 | 2 | 0 | 7 | 526 | 0 | 0 |
| naplok/GLOSSZA_FORDITAS_minta2_ige_DTF140c.tsv | 150 | 7 | 0 | 7 | 0 | 0 | 0 | 0 | 143 | 0 | 0 |
| naplok/GLOSSZA_FORDITAS_minta_DTF140c.tsv | 200 | 11 | 0 | 10 | 1 | 0 | 0 | 1 | 189 | 0 | 0 |
| naplok/GLOSSZA_FORDITAS_testver_DTF140d.tsv | 27 | 12 | 0 | 7 | 5 | 0 | 0 | 5 | 15 | 0 | 0 |
| naplok/JELOLT_ITELET/sece_itelet.tsv | 115 | 80 | 0 | 0 | 80 | 80 | 0 | 0 | 35 | 0 | 0 |
| naplok/K54_meres/BDB-GLOSSZA-ELSO-ALANY__2026-12-20.tsv | 31 | 12 | 0 | 0 | 12 | 0 | 0 | 12 | 19 | 0 | 0 |
| naplok/K54_meres/BDB-HIVATKOZAS-STRONG-NINCS__2026-12-20.tsv | 23 | 6 | 0 | 0 | 6 | 0 | 0 | 6 | 17 | 0 | 0 |
| naplok/K54_meres/BDB-KONYVFELOLDAS.tsv | 8 | 7 | 0 | 0 | 7 | 0 | 0 | 7 | 1 | 0 | 0 |
| naplok/K54_meres/BDB-KONYVFELOLDAS__2026-12-14.tsv | 9 | 2 | 0 | 0 | 2 | 0 | 0 | 2 | 7 | 0 | 0 |
| naplok/K54_meres/BDB-MAQQEF-ALEF__2026-12-20.tsv | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20 | 0 | 0 |
| naplok/K54_meres/BDB-ROVIDITES-MAGYARAZAT.tsv | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 |
| naplok/K54_meres/BDB-ROVIDITES-NYERS.tsv | 2 | 1 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 0 | 0 |
| naplok/K54_meres/BDB-ROVIDITES-NYERS__friss.tsv | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| naplok/K54_meres/BDB-VERSHIV__2026-12-21.tsv | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 0 | 0 |
| naplok/K54_meres/BDB-VERSHIV__2026-12-22.tsv | 5 | 5 | 0 | 0 | 5 | 0 | 0 | 5 | 0 | 0 | 0 |
| naplok/K54_meres/BDB-VERSHIV__2026-12-22_ki226.tsv | 6 | 6 | 0 | 0 | 6 | 0 | 0 | 6 | 0 | 0 | 0 |
| naplok/K54_meres/BDB-ZAROJEL.tsv | 24 | 24 | 0 | 0 | 24 | 0 | 0 | 24 | 0 | 0 | 0 |
| naplok/K54_meres/BDB-ZAROJEL__2026-12-14.tsv | 24 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 24 | 0 | 0 |
| naplok/K54_meres/EREDET-SZURO__2026-12-21.tsv | 2 | 2 | 0 | 0 | 2 | 0 | 0 | 2 | 0 | 0 | 0 |
| naplok/K54_meres/EREDET-SZURO__2026-12-21_ki166.tsv | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| naplok/K54_meres/F-TART__2026-12-21.tsv | 9 | 9 | 0 | 0 | 9 | 0 | 0 | 9 | 0 | 0 | 0 |
| naplok/K54_meres/F-TART__2026-12-21_ki166.tsv | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 0 | 0 |
| naplok/K54_meres/FUNKCIO-BEZART-MELYSEG.tsv | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 0 | 0 |
| naplok/K54_meres/GK27-HIANY-ELFEDES__2026-12-14.tsv | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| naplok/K54_meres/HEBER-SORREND-MAGYAR-ATRENDEZ__2026-12-19.tsv | 28 | 16 | 0 | 0 | 16 | 0 | 0 | 16 | 12 | 0 | 0 |
| naplok/K54_meres/HEBER-SORREND-MAGYAR-ATRENDEZ__2026-12-20.tsv | 8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8 | 0 | 0 |
| naplok/K54_meres/HELYSZAM-ESETSZAM-EGYEZES.tsv | 12 | 1 | 0 | 0 | 1 | 0 | 0 | 1 | 11 | 0 | 0 |
| naplok/K54_meres/HELYSZAM-ESETSZAM-EGYEZES__2026-12-14.tsv | 16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 16 | 0 | 0 |
| naplok/K54_meres/HU-ILLESZT-SZEMELYJEL__2026-12-18.tsv | 21 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21 | 0 | 0 |
| naplok/K54_meres/ILLESZTES-ELVESZETT__2026-12-22_ki226.tsv | 30 | 29 | 0 | 0 | 29 | 0 | 0 | 29 | 1 | 0 | 0 |
| naplok/K54_meres/K-INDOK__2026-12-21.tsv | 8 | 8 | 0 | 0 | 8 | 0 | 0 | 8 | 0 | 0 | 0 |
| naplok/K54_meres/K-INDOK__2026-12-22_ki226.tsv | 8 | 8 | 0 | 0 | 8 | 0 | 0 | 8 | 0 | 0 | 0 |
| naplok/K54_meres/KAROLI-SZOTARI-ALAK.tsv | 5 | 1 | 0 | 0 | 1 | 0 | 0 | 1 | 4 | 0 | 0 |
| naplok/K54_meres/KAROLI-SZOTARI-ALAK__2026-12-14.tsv | 29 | 24 | 0 | 0 | 24 | 0 | 0 | 24 | 5 | 0 | 0 |
| naplok/K54_meres/KATEGORIA-NEM-LEXEMA-ELLENTMOND.tsv | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 0 | 0 |
| naplok/K54_meres/KI-ATLAG__2026-12-21.tsv | 6 | 6 | 0 | 0 | 6 | 0 | 0 | 6 | 0 | 0 | 0 |
| naplok/K54_meres/KI-ATLAG__2026-12-21_ki166.tsv | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| naplok/K54_meres/L11-SORREND__2026-12-21.tsv | 40 | 1 | 0 | 0 | 1 | 0 | 0 | 1 | 39 | 0 | 0 |
| naplok/K54_meres/L11-SORREND__2026-12-22.tsv | 45 | 42 | 0 | 0 | 42 | 0 | 0 | 42 | 3 | 0 | 0 |
| naplok/K54_meres/L11-SORREND__2026-12-22_ki226.tsv | 65 | 65 | 0 | 0 | 65 | 0 | 0 | 65 | 0 | 0 | 0 |
| naplok/K54_meres/L11-SORREND__2026-12-22_ki226_szukites_elott.tsv | 65 | 30 | 0 | 0 | 30 | 0 | 0 | 30 | 35 | 0 | 0 |
| naplok/K54_meres/L12-BETUCSERE__2026-12-21.tsv | 22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 22 | 0 | 0 |
| naplok/K54_meres/L12-BETUCSERE__2026-12-22.tsv | 25 | 25 | 0 | 0 | 25 | 0 | 0 | 25 | 0 | 0 | 0 |
| naplok/K54_meres/L12-BETUCSERE__2026-12-22_ki226.tsv | 30 | 29 | 0 | 0 | 29 | 0 | 0 | 29 | 1 | 0 | 0 |
| naplok/K54_meres/LAPON-BELUL-ELLENTMOND.tsv | 6 | 2 | 0 | 0 | 2 | 0 | 0 | 2 | 4 | 0 | 0 |
| naplok/K54_meres/LXX-TOCSALAD__2026-12-21.tsv | 4 | 4 | 0 | 0 | 4 | 0 | 0 | 4 | 0 | 0 | 0 |
| naplok/K54_meres/LXX-TOCSALAD__2026-12-21_ki166.tsv | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 |
| naplok/K54_meres/LXX-TOKEN__2026-12-21.tsv | 2 | 2 | 0 | 0 | 2 | 0 | 0 | 2 | 0 | 0 | 0 |
| naplok/K54_meres/LXX-TOKEN__2026-12-21_ki166.tsv | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| naplok/K54_meres/MOTIVUM-HIV-AZONOSITO__2026-12-14.tsv | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 0 | 0 |
| naplok/K54_meres/NEV-DOMAIN__2026-12-21.tsv | 8 | 8 | 0 | 0 | 8 | 0 | 0 | 8 | 0 | 0 | 0 |
| naplok/K54_meres/NEV-DOMAIN__2026-12-21_ki166.tsv | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 0 | 0 |
| naplok/K54_meres/OSHL-BDB__2026-12-21.tsv | 2 | 2 | 0 | 0 | 2 | 0 | 0 | 2 | 0 | 0 | 0 |
| naplok/K54_meres/OSHL-BDB__2026-12-21_ki166.tsv | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| naplok/K54_meres/PROZA-TENY__2026-12-21.tsv | 4 | 2 | 0 | 0 | 2 | 0 | 0 | 2 | 2 | 0 | 0 |
| naplok/K54_meres/PROZA-TENY__2026-12-22_ki226.tsv | 4 | 2 | 0 | 0 | 2 | 0 | 0 | 2 | 2 | 0 | 0 |
| naplok/K54_meres/S9-USZ-EGYELEMU__2026-12-14.tsv | 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 7 | 0 | 0 |
| naplok/K54_meres/SECE-HEBER-BETUCSERE.tsv | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 0 | 0 |
| naplok/K54_meres/SECE-HEBER-BETUCSERE__2026-12-14.tsv | 22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 22 | 0 | 0 |
| naplok/K54_meres/SECE-HEBER-BETUCSERE__2026-12-20.tsv | 23 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 23 | 0 | 0 |
| naplok/K54_meres/SECE-HEBER-BETUCSERE__javitokor_2026-12-21.tsv | 39 | 1 | 0 | 0 | 1 | 1 | 0 | 0 | 38 | 0 | 0 |
| naplok/K54_meres/SECE-HEBER-BETUCSERE__szukites_2026-12-20.tsv | 38 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 38 | 0 | 0 |
| naplok/K54_meres/SECE-HOMONIM-ALSOR.tsv | 5 | 4 | 0 | 0 | 4 | 4 | 0 | 0 | 1 | 0 | 0 |
| naplok/K54_meres/SECE-HOMONIM-ALSOR__friss.tsv | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 4 | 0 |
| naplok/K54_meres/SECE-HOMONIM-G1311-H2254.tsv | 1 | 1 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| naplok/K54_meres/SECE-HOMONIM-G1311-H2254__friss.tsv | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| naplok/K54_meres/SZAKASZLISTA-HIANY.tsv | 11 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 11 | 0 | 0 |
| naplok/K54_meres/THAYER-FORRAS-OCR.tsv | 20 | 1 | 0 | 0 | 1 | 0 | 0 | 1 | 19 | 0 | 0 |
| naplok/K54_meres/THAYER-FORRAS-OCR__2026-12-14.tsv | 11 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 11 | 0 | 0 |
| naplok/K54_meres/THAYER-IDEZOJEL-ANGOL.tsv | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| naplok/K54_meres/THAYER-NEVALAK-ANGOL.tsv | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| naplok/K54_meres/THAYER-OCR__2026-12-21.tsv | 4 | 2 | 0 | 0 | 2 | 0 | 0 | 2 | 2 | 0 | 0 |
| naplok/K54_meres/THAYER-OCR__2026-12-22_ki226.tsv | 4 | 2 | 0 | 0 | 2 | 0 | 0 | 2 | 2 | 0 | 0 |
| naplok/K54_meres/THAYER-SZORA.tsv | 4 | 2 | 0 | 0 | 2 | 0 | 0 | 2 | 2 | 0 | 0 |
| naplok/K54_meres/THAYER-SZORA__friss.tsv | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 |
| naplok/K54_meres/THAYER-ZAROJEL-SZETES.tsv | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| naplok/K54_meres/UNIVERZALIS-ALLITAS-SABLON.tsv | 8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8 | 0 | 0 |
| naplok/K54_meres/USZ-ONOMA__2026-12-21.tsv | 6 | 6 | 0 | 0 | 6 | 0 | 0 | 6 | 0 | 0 | 0 |
| naplok/K54_meres/VERSSZAM-ELIRAS-IDEZET.tsv | 7 | 1 | 0 | 0 | 1 | 0 | 0 | 1 | 6 | 0 | 0 |
| naplok/K54_meres/VERSSZAM-ELIRAS-IDEZET__2026-12-14.tsv | 9 | 1 | 0 | 0 | 1 | 0 | 0 | 1 | 8 | 0 | 0 |
| naplok/K54_meres/gondolatjel_nem_jelentes.tsv | 5 | 4 | 0 | 0 | 4 | 0 | 0 | 4 | 1 | 0 | 0 |
| naplok/K54_meres/gondolatjel_nem_jelentes__2026-12-14.tsv | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 0 | 0 |
| naplok/K54_meres/pontcim.tsv | 20 | 10 | 0 | 0 | 10 | 0 | 0 | 10 | 10 | 0 | 0 |
| naplok/K54_meres/pontcim__2026-12-14.tsv | 20 | 5 | 0 | 0 | 5 | 0 | 0 | 5 | 15 | 0 | 0 |
| naplok/K54_meres/sece_homonim.tsv | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20 | 1 | 0 |
| naplok/K54_meres/sece_homonim__2026-12-14.tsv | 10 | 4 | 0 | 1 | 3 | 3 | 0 | 0 | 6 | 1 | 0 |
| naplok/K54_meres/szotari_jel.tsv | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| naplok/KAROLI_ELLENORZES_elteresek.tsv | 221 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 221 | 0 | 0 |
| naplok/KOZVETETT_TANU_meres/hiv_sorok.tsv | 7183 | 407 | 0 | 0 | 407 | 400 | 6 | 1 | 6776 | 0 | 0 |
| naplok/KOZVETETT_TANU_meres/l11_dontes.tsv | 8798 | 1310 | 0 | 0 | 1310 | 1174 | 129 | 7 | 7488 | 29 | 0 |
| naplok/KULSO_CLAUDEAPI_BDB_masodik_kez_1_2026-12-16.tsv | 519 | 4 | 0 | 0 | 4 | 3 | 0 | 1 | 515 | 0 | 0 |
| naplok/KULSO_CLAUDEAPI_BDB_masodik_kez_2_2026-12-16.tsv | 91 | 1 | 0 | 0 | 1 | 1 | 0 | 0 | 90 | 0 | 0 |
| naplok/KULSO_CLAUDEAPI_BDB_masodik_kez_vegso_2026-12-16.tsv | 519 | 105 | 0 | 0 | 105 | 5 | 97 | 3 | 414 | 4 | 0 |
| naplok/KULSO_CODEX_ANTROP-001_atolvasas_2026-12-14.md | 200 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 200 | 0 | 0 |
| naplok/KULSO_CODEX_SECE_elso_kez_betucsere_itelet_2026-12-15.tsv | 226 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 226 | 0 | 0 |
| naplok/KULSO_CODEX_SECE_elso_kez_homonim_itelet_2026-12-16.tsv | 18 | 2 | 0 | 2 | 0 | 0 | 0 | 0 | 16 | 0 | 0 |
| naplok/KULSO_CODEX_SECE_itelet_2026-12-16.tsv | 176 | 48 | 0 | 0 | 48 | 1 | 47 | 0 | 128 | 2 | 0 |
| naplok/KULSO_CODEX_karoli_4_ellenorzes_2026-12-16.tsv | 41 | 41 | 0 | 41 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| naplok/KULSO_CODEX_karoli_4kor_4_ellenorzes_2026-12-17.tsv | 60 | 60 | 0 | 60 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| naplok/KULSO_CODEX_karoli_5kor_4_ellenorzes_2026-12-17.tsv | 68 | 68 | 0 | 68 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| naplok/KULSO_CODEX_karoli_bevitel_2026-12-18_E51_meres.tsv | 100 | 80 | 0 | 0 | 80 | 0 | 0 | 80 | 20 | 0 | 0 |
| naplok/KULSO_CODEX_karoli_ragos_4_ellenorzes_2026-12-16.tsv | 60 | 59 | 0 | 57 | 2 | 2 | 0 | 0 | 1 | 0 | 0 |
| naplok/KULSO_CODEX_karoli_tovalto_4_ellenorzes_2026-12-16.tsv | 53 | 53 | 0 | 53 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| naplok/KULSO_CODEX_kivetel_2_besorolas_2026-12-17.tsv | 30 | 3 | 0 | 0 | 3 | 0 | 0 | 3 | 27 | 0 | 0 |
| naplok/KULSO_CODEX_kivetel_3_masodik_2026-12-17.tsv | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 0 | 0 |
| naplok/KULSO_CODEX_konzisztencia_2_itelet_2026-12-18.tsv | 247 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 247 | 0 | 0 |
| naplok/KULSO_CODEX_konzisztencia_4_javaslat_2026-12-18.tsv | 35 | 35 | 14 | 0 | 21 | 10 | 0 | 11 | 0 | 0 | 0 |
| naplok/KULSO_DEEPSEEK_BDB_maradek_1_kalibracio_2026-12-16.tsv | 60 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 60 | 0 | 0 |
| naplok/KULSO_DEEPSEEK_BDB_maradek_2_itelet_2026-12-16.tsv | 719 | 240 | 1 | 0 | 239 | 0 | 239 | 0 | 479 | 0 | 0 |
| naplok/KULSO_DEEPSEEK_BDB_maradek_3_javitosor_jeloltek_2026-12-16.tsv | 106 | 106 | 0 | 0 | 106 | 36 | 59 | 11 | 0 | 0 | 0 |
| naplok/KULSO_DEEPSEEK_BDB_rosszhely_jeloltek_2026-12-16.tsv | 356 | 4 | 0 | 0 | 4 | 0 | 4 | 0 | 352 | 0 | 0 |
| naplok/KULSO_DEEPSEEK_BDB_versszam_jeloltek_2026-12-15.tsv | 2318 | 103 | 0 | 0 | 103 | 0 | 103 | 0 | 2215 | 0 | 0 |
| naplok/KULSO_DEEPSEEK_heber_sorrend_2_osztaly_2026-12-16.tsv | 49 | 49 | 0 | 0 | 49 | 0 | 49 | 0 | 0 | 0 | 0 |
| naplok/KULSO_SECE_betucsere_masodik_kez_2026-12-16.tsv | 38 | 2 | 0 | 0 | 2 | 0 | 2 | 0 | 36 | 0 | 0 |
| naplok/LSJ_B_DONTESEK_2026-11-24.tsv | 82 | 82 | 0 | 0 | 82 | 0 | 82 | 0 | 0 | 0 | 0 |
| naplok/LXXBDB_konyvketto_csere.tsv | 64 | 33 | 0 | 0 | 33 | 0 | 30 | 3 | 31 | 0 | 0 |
| naplok/LXXBDB_lxx_jeloltek.tsv | 126 | 23 | 0 | 0 | 23 | 23 | 0 | 0 | 103 | 0 | 0 |
| naplok/TANU_meres/igehely.tsv | 655 | 517 | 0 | 0 | 517 | 1 | 516 | 0 | 138 | 136 | 0 |
| naplok/TANU_meres/szorend.tsv | 2591 | 376 | 0 | 0 | 376 | 247 | 103 | 26 | 2215 | 0 | 0 |
| naplok/TANU_meres/szorend_202.tsv | 453 | 12 | 0 | 0 | 12 | 0 | 12 | 0 | 441 | 0 | 0 |
| naplok/THAYER_DONTESEK/elveszett_elem.tsv | 151 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 151 | 0 | 0 |
| naplok/THAYER_DONTESEK/glossza.tsv | 24 | 9 | 0 | 0 | 9 | 0 | 9 | 0 | 15 | 14 | 0 |
| naplok/THAYER_DONTESEK/kotott_sorrend.tsv | 66 | 1 | 0 | 0 | 1 | 0 | 1 | 0 | 65 | 54 | 0 |
| naplok/ZSOLTAR_UJRAELLENORZES_helyek.tsv | 15 | 4 | 0 | 0 | 4 | 0 | 0 | 4 | 11 | 0 | 0 |
| naplok/ki167_mero_ellenor/ki167_mero_meres.tsv | 31 | 29 | 0 | 0 | 29 | 0 | 0 | 29 | 2 | 0 | 0 |

## Próba: látja-e a számláló a független forrásból bent lévő javításokat?

`scope=proba.tsv: a javító commitok diffjéből vett 36 sor (mag 11), közte 2 kontroll | forras=eszkozok/elszamolas/elszamolas.py (tablak.tsv, profilok.tsv), mérő: eszkozok/azonossag (alap c666ad894, mért: 33e512160) | ts=2026-12-23T00:41`

**36 sorból a javítás előtt 18, utána 36 látszik a vártnak megfelelően.** Az adatállapot a próbánál rögzített (`035ef16e7`). „Látszik”: a kulcs legjobb osztálya a várt vagy jobb; a kontrolloknál pontosan a várt (nincs bent).

A felismerési hibák okai: (1) az adatban bent lévő, de nem mérhető megjelenítésű javítás „hiányzó” volt; (2) a javítótáblás javítás „nincs bevíve” lett, ha a cikk rétege nem volt mérhető; (3) a `mar_kezelt` sorok mérés nélkül maradtak ki; (4) a kettőzött könyvnevű `ma` (`Dan Dan 3:28`) „nem teljes hivatkozás” volt.

| lánc | Strong | ma | helyes | előtte | utána | bizonyíték |
|---|---|---|---|---|---|---|
| sece_betu | G2933 | שָׂרָה | שָׂדֶה | hianyzo/reszben | hianyzo/reszben | d1960bfb5 adat/sece_javitas.tsv:88 |
| sece_betu | G3727 | שֶׁוַע | שָׁבַע | hianyzo/reszben | hianyzo/reszben | d1960bfb5 adat/sece_javitas.tsv:95 |
| sece_betu | G5622 | יָאַל | יָעַל | hianyzo/reszben | hianyzo/reszben | d1960bfb5 adat/sece_javitas.tsv:109 |
| sece_betu | G2983 | שָׁוָה | שָׁבָה | hianyzo/reszben | hianyzo/reszben | d1960bfb5 adat/sece_javitas.tsv:89 |
| homonim | G5532 | H2818 | H2818A | hianyzo/nem_merheto | bevitt/adatban_megjelenites_nem_mert | 3bf19478a adat/sece_homonim_alsor.tsv:63 |
| homonim | G0173 | H5518 | H5518B | hianyzo/nem_merheto | bevitt/adatban_megjelenites_nem_mert | 3bf19478a adat/sece_homonim_alsor.tsv:70 |
| homonim | G2884 | H2563 | H2563C | hianyzo/nem_merheto | bevitt/adatban_megjelenites_nem_mert | 3bf19478a adat/sece_homonim_alsor.tsv:64 |
| homonim | G0758 | H0352 | H0352C | hianyzo/nem_merheto | bevitt/adatban_megjelenites_nem_mert | 3bf19478a adat/sece_homonim_alsor.tsv:67 |
| karoli_lemma |  | vasfazekakban | vasfazék | hianyzo/nem_merheto | bevitt/adatban_megjelenites_nem_mert | 6237b632c adat/szoto/karoli_szotari_alak.tsv:59291 |
| karoli_lemma |  | vérhasban | vérhas | hianyzo/nem_merheto | bevitt/adatban_megjelenites_nem_mert | 6237b632c adat/szoto/karoli_szotari_alak.tsv:61419 |
| karoli_lemma |  | útálnának | útál | hianyzo/nem_merheto | bevitt/adatban_megjelenites_nem_mert | 6237b632c adat/szoto/karoli_szotari_alak.tsv:66267 |
| karoli_lemma |  | gyapjának | gyapjú | hianyzo/nem_merheto | bevitt/adatban_megjelenites_nem_mert | 6237b632c adat/szoto/karoli_szotari_alak.tsv:26250 |
| glossza | H6113 | H6113 | visszatartani, megállítani; bezárni | hianyzo/nem_merheto | bevitt/adatban_megjelenites_nem_mert | 32178be9b adat/glosszak_heber_hu.tsv:8319 |
| glossza | H7185 | H7185 | nehéz, kemény lenni; megkeményíteni | hianyzo/nem_merheto | bevitt/adatban_megjelenites_nem_mert | 32178be9b adat/glosszak_heber_hu.tsv:9691 |
| glossza | H6315 | H6315 | lehelni, fújni; hazugságot szólni | hianyzo/nem_merheto | bevitt/adatban_megjelenites_nem_mert | 32178be9b adat/glosszak_heber_hu.tsv:8579 |
| bdb_igehely | H3789 | Eszt 9:13 | Eszt 9:23 | hianyzo/reszben | hianyzo/reszben | 066751a40 adat/szotar_hu_javitas.tsv:1651 |
| bdb_igehely | H7676 | 2Móz 31:41 | 2Móz 31:14 | hianyzo/reszben | hianyzo/reszben | 066751a40 adat/szotar_hu_javitas.tsv:1787 |
| bdb_igehely | H5203 | Bír 15:19 | Bír 15:9 | hianyzo/reszben | hianyzo/reszben | 066751a40 adat/szotar_hu_javitas.tsv:1691 |
| bdb_igehely | H7626 | 1Krón 11:3 | 1Krón 11:23 | hianyzo/reszben | hianyzo/reszben | 066751a40 adat/szotar_hu_javitas.tsv:1785 |
| bdb_igehely | H8104 | 2Móz 10:23 | 2Móz 10:28 | hianyzo/reszben | hianyzo/reszben | 066751a40 adat/szotar_hu_javitas.tsv:1806 |
| bdb_igehely | H7068 | 2Kir 10:26 | 2Kir 10:16 | hianyzo/reszben | hianyzo/reszben | 066751a40 adat/szotar_hu_javitas.tsv:1763 |
| bdb_igehely | H3844 | Jer 22:26 | Jer 22:20 | hianyzo/reszben | hianyzo/reszben | 066751a40 adat/szotar_hu_javitas.tsv:1655 |
| bdb_igehely | H4421 | 2Sám 10:3 | 2Sám 10:13 | hianyzo/reszben | hianyzo/reszben | 066751a40 adat/szotar_hu_javitas.tsv:1672 |
| bdb_igehely | H7564 | Péld 13:3 | Péld 13:6 | hianyzo/reszben | hianyzo/reszben | 066751a40 adat/szotar_hu_javitas.tsv:1782 |
| bdb_igehely | H5352 | Józs 4:21 | Jóel 4:21 | kimaradt/mar_kezelt | hianyzo/reszben | b63d613fe adat/szotar_hu_javitas.tsv:1607 |
| bdb_igehely | H7043 | 2Móz 21:27 | 2Móz 21:17 | kimaradt/mar_kezelt | hianyzo/reszben | b63d613fe adat/szotar_hu_javitas.tsv:1611 |
| bdb_igehely | H1389 | Józs 4:18 | Jóel 4:18 | kimaradt/mar_kezelt | hianyzo/reszben | b63d613fe adat/szotar_hu_javitas.tsv:1599 |
| bdb_igehely | H0215 | Jób 42:24 | Jób 41:24 | kimaradt/mar_kezelt | hianyzo/reszben | b63d613fe adat/szotar_hu_javitas.tsv:1597 |
| lsj | G3081 |  |  | hianyzo/reszben | hianyzo/reszben | e97097305 adat/lsj_forras_javitas.tsv:987 |
| lsj | G3305 |  |  | hianyzo/reszben | hianyzo/reszben | e97097305 adat/lsj_forras_javitas.tsv:990 |
| lsj | G5320 |  |  | hianyzo/reszben | hianyzo/reszben | e97097305 adat/lsj_forras_javitas.tsv:1010 |
| lxxbdb_konyv | H6985 | Ez Ezek 16:47 | Ezek 16:47 | hianyzo/nem_merheto | hianyzo/reszben | 2e6ca4965 adat/bdb_forras_javitas.tsv:7130 |
| lxxbdb_konyv | H8128 | Dan Dan 3:28 | Dan 3:28 | hianyzo/nem_merheto | hianyzo/reszben | 2e6ca4965 adat/bdb_forras_javitas.tsv:7186 |
| lxxbdb_konyv | H8581 | Job Job 19:19 | Job 19:19 | hianyzo/nem_merheto | hianyzo/reszben | 2e6ca4965 adat/bdb_forras_javitas.tsv:7206 |
| bdb_igehely (kontroll) | H5462 | Préd 12:14 | Préd 12:4 | hianyzo/nincs_bevive | hianyzo/nincs_bevive | e488ccf08 adat/szotar_hu_javitas.tsv (a b63d613fe sora törölve) |
| probahely (kontroll) | G0890 | Fil 1:11 | Filem 1:11 | hianyzo/nincs_bevive | hianyzo/nincs_bevive | naplok/F241_EGYADAT_probahelyek.tsv 6. sor: mind a négy réteg R, azóta nem javították |

## Gyűjtőág (külön; a fő szám a main-é)

A versszámozás-lánc (KI23.13) csak a gyűjtőágon van. A BDB-láncok mérendő sorai ott is mérve: gyűjtőág: origin/claude/f241-egyadat-gyujto f6040d797; mért sor: 10142; eltérő osztályú: 0; eltérő osztályú vagy rétegű: 38. A lánc saját ítélettáblája (`naplok/BEOLVASZTAS/versszam/itelet.tsv`) nincs a mainen, nincs elszámolva.

| osztály a mainen | osztály a gyűjtőágon | rétegek a mainen (angol, magyar, cikk, olvasó) | rétegek a gyűjtőágon | sor |
|---|---|---|---|---|
| hianyzo/reszben | hianyzo/reszben | RRHR | RRJR | 32 |
| hianyzo/reszben | hianyzo/reszben | RJHJ | RJJJ | 6 |

## 8. Korlátok

- „nem mérhető” jelentése: vagy a tábla nem ad (strong, ma, helyes) hármast (lap/sor szintű számláló-, próza-, pontcím-ítélet), vagy a rétegre nincs mérő (Károli-lemma, glossza-fordítás, B81-alsor, LXX-címke, kereszthivatkozás: az adat ellenőrzött, a megjelenítés nem). Nem számít jónak.
- A számláló-ítéletek (K54) egymást követő mérések; a (csoport, lap, sor) kulcs a lap sorszámának változásakor nem párosít, ezért ugyanaz a hiba több sorban is szerepelhet. Az egyedi összesítés ennyiben felülbecsül.
- A mérő a darabszámot a szócikkben nézi, nem az idézet helyét (KI22.2 korlát). Ha a `ma` az alapállapot (c666ad894) nyers rétegében sem állt, minden réteg H.
- A kiadott lapot, a vers-nézetet és a keresést a mérő nem méri.
- 3254 sorban az olvasó sem a `ma`, sem a `helyes` alakot nem mutatja felismerhetően (többnyire héber szórend, az olvasó futás közbeni átrendezése miatt): a réteg H.
- 188 sorban a `ma` az alapállapot nyers adatában nem áll (a nyers héberben a maqaf rafe-jellel kódolt, ill. a tábla `ma` alakja nem az adaté), ezért mind a négy réteg H; korábbi (12-11-i) alapállapot sem segít. A javítótáblák ellenőrzése ezeknél is fut.
- A `javítótáblában bent` jel adat-tény (a sor a javítótáblában áll), nem a megjelenítés mérése.
- Az ítéletérték-megfeleltetés a `profilok.tsv`-ben áll; a `valószínű` és az egy kézzel látott tétel (`nem_igazolt`) mért, és csak akkor `bevitt`, ha minden réteg J.

## 9. Kérdések a kapitánynak

1. **Hatókör — új motívumadat átnézése** (F178/F194/F239_U1b, 13 tábla, 237 sor) és **motívum-jelöltdöntés** (12 tábla, 1434 sor) kizárva: nem hibajavítás-ítélet. Kell-e ezekre is „ítélet → adat” elszámolás?
2. **F172 illesztés-minta** (12 f172-tábla, összesen 6833 sor; a `helyes=N` sorok valódi illesztési hibák lehetnek) kizárva, mintamérésként. Javítandó-e, vagy marad mérés?
3. **`valószínű` BDB-sorok** (maradek_2: 248 sor a mérés szerint nincs teljesen bent) `nem_igazolt`, mert a D56 kéttanús szabálya; a terv KU17.1-re sorolja. Jó ez így?
4. **Ellentmondások**: 81 korábban `hiba` BDB-sort egy későbbi ítélet cáfol vagy vitat (kimaradt: `ellentmondas`); ezen felül a kéttanús tábla 46 `gyanus_magyar` sora maga is `ellentmondas` (a terv szerint a magyar javítást „vissza” kell állítani). Az `ellentmondas` sorok közül 145 javítása már bent van (javítótáblában vagy adatban). Ezek a KI23.5 hatókörében vannak-e?
5. **Nincs mérő**: pontcím (289 sor) és a számláló-ítéletek (524 sor) elszámolatlan „nem mérhető”. Kell-e pontcím-mérő a KI22.2-be, vagy a KI26.1 kapu kivételt kap a lap/sor-szintű ítéletekre? A kapu különben ezeken bukik.
6. **A kihagyott BDB-sorok** (`nem_all_a_magyarban` stb.) hibának számítanak (az alkalmazás akadálya nem cáfolja a javaslatot); a „régi vers MT-ben helyes” és társai `nem_hiba`. Helyes-e ez az olvasat?
7. **Jelöletlen névcsere**: a két helyi `KULSO_DEEPSEEK_SECE_*_itelet` tsv tartalma azonos a mainen álló `KULSO_CODEX_SECE_elso_kez_*_itelet` fájlokkal; a mainen lévő md-fejléc szerint a fájlokat 2026-12-19-én nevezték át, mert a Codex írta őket. Törölhetők-e a helyi régi nevűek?
8. **`l12_sorok.tsv`** ítéletoszlop nélkül: a JELENTES 38 írható betűcseréjét valakinek soronként meg kell jelölnie, mielőtt elszámolható.
9. **Mit jelentsen a KI26.1-ben a „be nem vitt”?** A javítások a nyers angol adattáblát nem írják át, ezért a javítórétegben bent lévő tétel `részben` (1783 sor). A `részben` elfogadott állapot-e, vagy a nyers réteg javítása a cél?
10. **Adatban bent, megjelenítés nem mért**: 924 sor. Kell-e mérő ezekre, vagy a KI26.1 elfogadja az alfajt?
11. **A `TANU_meres/igehely.tsv` `regi` oszlopa 4 sorban más könyvet ír, mint az `angol_alak`** (H1157, H1197, H1504, H3426; pl. Lam helyett Jób). Itt az elszámolás az angol alakot használja; a KI23.5 ne a `regi` oszlopot keresse.
12. **A mérő nem látja a maqafos héber `ma` alakot** a nyers BDB-ben (165 szórend-sor H): a KI22.2 mérőjének javítása kell-e?

## 10. Helyi, követetlen fájlok (`--helyi`; a tartalmuk nincs a repóban)

Nincsenek benne a fenti számokban; a teszt és a CI nem függ tőlük.

| fájl | ítéletsor | fajta | azonos tartalmú a mainen |
|---|---|---|---|
| HEBER-SORREND-MAGYAR-ATRENDEZ__2026-12-18.tsv | 69 | ítélettábla |  |
| HEBER-SORREND-MAGYAR-ATRENDEZ__szamlalojavitas_2026-12-18.tsv | 57 | ítélettábla |  |
| KAROLI-SZOTARI-ALAK__2026-12-18.tsv | 45 | ítélettábla |  |
| KAROLI-SZOTARI-ALAK__szamlalojavitas_2026-12-18.tsv | 47 | ítélettábla |  |
| KULSO_DEEPSEEK_SECE_betucsere_2026-12-15.md | 0 | összefoglaló vagy kérdés |  |
| KULSO_DEEPSEEK_SECE_betucsere_itelet_2026-12-15.tsv | 226 | ítélettábla | naplok/KULSO_CODEX_SECE_elso_kez_betucsere_itelet_2026-12-15.tsv |
| KULSO_DEEPSEEK_SECE_betucsere_kerdes_2026-12-15.md | 0 | összefoglaló vagy kérdés |  |
| KULSO_DEEPSEEK_SECE_homonim_2026-12-16.md | 0 | összefoglaló vagy kérdés |  |
| KULSO_DEEPSEEK_SECE_homonim_itelet_2026-12-16.tsv | 18 | ítélettábla | naplok/KULSO_CODEX_SECE_elso_kez_homonim_itelet_2026-12-16.tsv |
| LAPON-BELUL-ELLENTMOND__2026-12-18.tsv | 7 | ítélettábla |  |
| VERSSZAM-ELIRAS-IDEZET__2026-12-18.tsv | 8 | ítélettábla |  |
