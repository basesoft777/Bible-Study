# KI16.8 — írás nélküli előkészítés (D83): átadó

**Javítva, 2026-12-26 (D115, az egyetlen javítókör):** a HM117 és az IM027 az elfogadott alakkal áll a `javasolt_mondatok.tsv`-ben, a `pr1349.tsv` 1. és 4. sorában és a `keszit.py`-ban; a HAMART 99. sorának forrássora felveszi az Ez 28:16-ot (`pr1349.tsv` 9. sora). Az 1. és a 4. sor ugyanaz a hely, mint a HM117 és az IM027: egyszer írandó. Próba eldobható másolaton (99f624faf + a szótári listák): 18 mondat javítva, hamis 0, ítélet nélküli 0, újraolvasandó 37; a Károli-háló és az újragenerált szótári táblák után az ellenőr 43-at mért.

**Frissítés, 2026-12-26:** a 894f6db08 fejen újramérve; a 16 mondat és az N218 hat sora jóváhagyva (D106), a „szerkesztőre vár” jelölésük elavult. A mai állapot: `naplok/KI16_8_ELOKESZITES/KI16_8_frissites_2026-12-26.md`.

**Mért lelet:** a két cikk 360 mondatából 9 hamis (7 új, 2 a #1349-ben már jóváhagyott), 21 vitatott, 3 nem eldönthető, 309 igaz, 18 olvasat, nem ténybeli. A #1349 a saját típusából egyet kihagyott: a Módszertan 577 verse ma 575, ugyanaz a commit (745ea3908) csökkentette, mint az 573-at 571-re.

scope=motivumok/HAMART-001.md, motivumok/ISTENTISZT-001.md, adat/elofordulasok.tsv (kapcsolodas; 49 + 20 sor) | forras=a gyűjtőág 43711bf17 feje, `meres.py`, `keszit.py` | modell=claude-opus-5-6 | ts=2026-12-24

Mindkét motívumfájlt, a két archivált tematikus tanulmányt és a két kereszthivatkozás-naplót teljesen elolvastam. A motívumfájlok és az `adat/` nem változtak.

## Fájlok
| Fájl | Mi |
|---|---|
| `allitasok.tsv` | mondatonként hely, forrássor (tábla és kulcs), ítélet, indok, `fugg` |
| `javasolt_mondatok.tsv` | 18 régi és új mondat: 2 jóváhagyott, 16 a szerkesztőre vár (7 hamis, 7 vitatott, 2 mérési dátum) |
| `pr1349.tsv` | a #1349 javításai a mai gyűjtőágra igazítva |
| `n218.tsv` | 12 forrássor-szegmens javaslata, a lap „Forrás:” sorával előtte és utána |
| `meres.py`, `n218.py`, `keszit.py`, `zaras.py` | újramérés, a listák készítése, zárás |
| `iteletek.txt`, `egysegek.py`, `alap_hash.tsv`, `proza_forras_bemenet.tsv` | a szkriptek bemenete |

## A zárás menete, a legutolsó adatírás után
1. `python naplok/KI16_8_ELOKESZITES/meres.py`: a számok újramérése.
2. A jóváhagyott mondatok, a `pr1349.tsv` és az `n218.tsv` beírása. Az 575 mellé a Módszertan forrássorába: `a négy szó általános használatú versei: scope=HAMART-001, blokk-sorok H0127: 1Kir 7:46; H2403: 1Kir 8:36; H2555: 1Krón 12:17; H7843: 1Krón 20:1 | forras=adat/jeloltek.tsv | n=575 = 173 + 255 + 36 + 111 | ts=…`.
3. `python naplok/KI16_8_ELOKESZITES/zaras.py`: a megmaradt hamis, az ítélet nélküli és a megváltozott forrássorú mondatok listája. Az újraolvasott, igaz állítás azonosítója az `--elfogad` fájlba kerül. Az el nem fogadott javaslat mondatát az `iteletek.txt`-ben kell átítélni, majd `keszit.py`.
4. `python naplok/KI16_8_ELOKESZITES/zaras.py --ir`: az `adat/proza_forras.tsv` megírása; nyitott tétel mellett nem ír.

A `keszit.py`-t a beírás előtt nem kell újrafuttatni: az `alap_hash.tsv`-t is frissítené, és a változás nem látszana.

Próba (ideiglenes mappában és táblába): beírt javaslatokkal 860 sor, 76 mp, kilépőkód 0; megváltoztatott forrássorral, új mondattal és bent hagyott hamis mondattal nem ír.

## Amit a KI16.8 `irhato` mezője ma nem enged
- `adat/elofordulasok.tsv`: 7 javasolt mondat a `kapcsolodas` mezőben áll (4 hamis, 3 vitatott).
- `adat/olvasoi_nevtabla.tsv` (N218): két `kezi_forrasfajl` sor (`naplok/F123_teljesseg_HAMART-001.tsv` „a szócikk teljességmérése”; `…_blokkok.tsv` „a csoportos kizárások listája”) és egy `forras` sor (B45 „a kapcsolat-tábla”).
- `eszkozok/lapgen/tesztek/teszt_resek.py`: a HAMART-001 elvárt forrássorai az N218 és a #1349 után: Miért fontos 1, Értelmezés 2, Módszertan 4 sor; a két naplófájl nem jegyzékbeli, ezért a `jegyzekbeli` állítás is szűkül. A `KEZI_FORRAS_OLVASASI_MOD` kivezetése a generátoré; utána beolvasásmódos forrássor nem marad (`n218.py`).

## Függés
40 állítás forrássorát írja szótári lista (KI23.3–KI23.7, KI24.2), további 10-ét a KI16.7. Az előkészített listák (`fugg_hatas`) az idézett részt tartalmilag nem érintik; a KI24.2 listája még nincs kész. A két legérzékenyebb szám a szótári helyeké: a lapon 1 073 és 395, a mai adaton már 1075 és 394, és a KI23.5 után tovább változhat.

## Nyitott, a szerkesztőre vár
- A 16 mondat, és az N218 hat „Forrás:” sora (HAMART 81., 99., 147.; ISTENTISZT 75., 93., 97. sor).
- **A három keresés számai.** A Károli-keresés ma 404 verset ad a lap 412-je helyett: a javított szótövező az „erőszakoskodás”, „erőszakosság” alakot külön szónak veszi, így az 1Móz 6:11 is kiesik. Javaslat: a mondat megnevezi a mérés napját (HM103, IM078); a lap 1.2 táblája ugyanez a mérés. Az újramérés bővített szólistát és az új versek döntését kérné.
- **Szerkesztői döntéssel marad** (KI12, K23): a „Baál nevével álló 1Kir 18:25-26” (IM045, IM046); a listán vitatott, javaslat nincs.

## Korlátok
- A `proza_forras.tsv` csak a motívumfájl mondatait fogadja; a 129 `kapcsolodas` mondat ítélete csak itt áll.
- A 860 sor hash-e az E41-kaput kb. egy perccel lassítja (soronként teljes táblaolvasás).
- Az `adat/kapcsolatok.tsv` és az `adat/jeloltek.tsv` indoklásait nem ítéltem meg.
- A HM017–HM027 („A helyek rendje”, „Tartományok”) és az IM013–IM017 nem kerül a lapra; a HM025 hamis mondata ezért csak a forrásban áll.
