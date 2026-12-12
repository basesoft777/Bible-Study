**Mért lelet:** a versre érvényes jelentéspont a **ritka szavaknál mindkét oldalon kb. 95%-os** (héber < 50: 94,4%, görög < 50: 94,9%; a pontos sorok vak mintán 94,0% / 98,0%), **minden szóra viszont csak 49,8% (ÓSZ) és 47,5% (ÚSZ)**; a hiány két különböző okból jön: a **görögben a funkciószavak** (névelő, καί, αὐτός: a közelítő szavak 46,2%-a; nélkülük 47,5% → 71,8%), a **héberben a gyakori tartalmas szavak** (YHWH, אמר, היה …: a funkciószavak nélkül is csak 57,2%). Ajánlás: héberül a funkciószó-kategória és a 8 327 szócikk nélküli szó pótlása (0 USD), utána Jónás 1-en egy 1–2 USD-s modellpróba, a teljes futás kb. 90–100 USD; görögül ugyanez, a teljes futás kb. 20–30 USD.

# A pluszunk a vers nézetben — héber és görög felmérés, javítási terv (2026-12-06)

*Proveniencia: scope=plusz-felmérés, héber (BDB) és görög (Thayer) oldal | forras=`adat/bdb_vers_jelentes.tsv`, `adat/bdb_szakaszok.tsv`, `adat/bdb_forras_javitas.tsv`, `adat/thayer_vers_jelentes.tsv`, `adat/thayer_szakaszok.tsv`, `adat/thayer_forras_javitas.tsv`, `adat/szotar_hu_javitas.tsv`, `adat/forditasok.tsv`, `adat/karoli_strong/szavak_*.tsv`, `adat/karoli_strong/parok_*.tsv`, `konkordancia/TAHOT_kivonat.tsv`, `konkordancia/TAGNT_kivonat.tsv`, `konkordancia/Macula_heber_*.tsv`, `konkordancia/BDB_strong_alias.tsv`, `konkordancia/Karoli_KH_javitott.tsv`, `konkordancia/TAGNT_valtozatok.tsv`, `konkordancia/SBLGNT_apparatus.tsv`; a mérőszkriptek: `naplok/plusz_felmeres_2026-12-06/*.py` (csak olvasnak, `split('\t')`) | ts=2026-12-06, main @ d7c9e8b6 | modell=claude-opus-5-5. Fizetős API nem futott, adat és kód nem változott. A nyers tábla a kontextusba nem került. Olvasói változat (artifact, Claude Doc): https://claude.ai/artifact/2FUyEe2EPHBdjUN1VWnnqe*

Kérés (a szerkesztő, 2026-12-06, az integrátoron át): „mentsük el egy artifactba - tervezzük le hogyan tudnánk ezt javitani / mérjük fel ugyanigy a görög oldalt , azt is a naplóba és artifactba - melé hogyan tudnánk javitani”. Előzmény: `naplok/BDB_KIADVANY_TOBBLET_2026-11-30.md` (#900; a 6.1 öt pontja, a 2.3 verssorrendes mérés, a 3.2–3.4 „minden előfordulás” költsége), `naplok/THAYER_KIADVANY_ALLAPOT.md`, `naplok/KAROLI_PONTOSSAG_jelentes.md` (F172), `naplok/F185_jelentes.md`, `naplok/F186_jelentes.md`. Csak a hiányt mértem: a görög oldal mindenszavas és ritka szavas lefedését, a két oldal hiányának szerkezetét, a Károli-pár és az LXX görög megfelelőjét.

**Mérési szabály** [definíció, a #900 2.3 szabálya]: vers-szó = a TAHOT, ill. a TAGNT egy tokenje (héberül a H9xxx nyelvtani előtagok nélkül; a `+`-szal kapcsolt görög krázis mindkét fele); egy szó **pontos**, ha a szótár (BDB, Thayer) ezt a verset (Károli-versszámmal) egy jelentéspont alatt idézi; **triviális**, ha a szócikknek legfeljebb egy jelentéspontja van; különben **közelítő** (az olvasó ma a szócikk első pontját vagy a teljes szócikket adja). A nevező a saját szócikkel bíró szavak (a szócikk nélkülieket külön számolom: 3.4, 5.4). „Ritka” = a teljes ÓSZ-ben, ill. ÚSZ-ben 50-nél (100-nál) ritkábban előforduló Strong. **Ez lefedés, nem pontosság:** a pontos sorok pontossága a vak minta (94,0% / 98,0%), a triviálisé szerkezetből adódik.

---

## 1. A két oldal pluszja egy táblában

| # | Plusz | Héber (BDB, ÓSZ) | Görög (Thayer, ÚSZ) |
|---|---|---|---|
| 1 | **Versre érvényes jelentéspont** | 124 511 hivatkozás jelentésponthoz kötve (109 524 `biztos`); vak minta 188/200 = **94,0%** (Wilson 89,8–96,5; seed-103, F185) | 43 664 ÚSZ-hivatkozás jelentésponthoz kötve (+15 296 a szócikk fejében; +5 719 ÓSZ/LXX-hivatkozás); vak minta 196/200 = **98,0%** (Wilson 95,0–99,2; seed-204, F186 10.3) |
| 1a | — ritka szavaknál (< 50) | **94,4%** a teljes ÓSZ-ben (49 167 / 52 100); Jónás 96,2%, Ruth 95,5%, Zsoltárok 96,7% | **94,9%** a teljes ÚSZ-ben (26 074 / 27 470); Jakab 96,9%, Galata 96,7%, Márk 93,0%, János 92,9% |
| 1b | — minden szóra | **49,8%** a teljes ÓSZ-ben (143 057 / 287 485); Jónás 50,5%, Ruth 49,5%, 1Móz 1–11 61,2%, Zsoltárok 62,7% | **47,5%** a teljes ÚSZ-ben (66 302 / 139 532); Jakab 52,1%, Galata 54,0%, Márk 43,6%, János 42,2% |
| 2 | **Magyar teljes szócikk** | 8 099 Strong lefordítva | 5 426 Strong lefordítva |
| 3 | **Károli-pár** | a tartalmas héber szavak **95,9%-a** mellett ott a Károli szava (287 265 / 299 592); a párosított Károli-szavak 78,2%-a tartalmas héber szóra mutat (291 404 / 372 458, a #900 száma); pontosság (F172): ÓSZ 94,50% | a görög szavak **84,0%-a** (119 296 / 142 096), **a névelő nélkül 95,3%-a** (115 624 / 121 342) Károli-párral; pontosság (F172): ÚSZ 97,07% |
| 3a | **Versszám-átkulcsolás** | 9 082 BDB-hivatkozás MT-versszáma más, mint a Károlié, átkulcsolva (6 081 + 2 783 + 218) | gyakorlatilag nem kell: a 64 679 Thayer-sorból 18-nál tér el, 44-nél üres a Károli-kulcs |
| 4 | **Javított szöveg** | 25 109 javított hely a BDB-forrásban (`bdb_forras_javitas.tsv`, `javitva`; a #900-ban 2026-11-30-án 21 477 volt) + 433 magyar javítósor | 15 helyreállított szövegvesztés a Thayer-forrásban, 662 magyar javítósor (`szotar_hu_javitas.tsv`), Filemon és Júdás 382 helyreállított hivatkozása (F0.81 A1) |
| 5 | **A „másik” nyelv szava** | **LXX**: 373 897 / 475 911 héber szóhoz (78,6%) szóillesztett görög megfelelő; a tartalmas szavaknál 81,9%, főnév/ige/melléknévnél 85,5% | **Héber háttér**: az ÚSZ-szavak 91,4%-ának görög Strongja a Septuagintában legalább kétszer fordít egy héber szót (130 125 / 142 355; a 5 420 Strongból 2 142) — szó szintű, nem vers szintű |
| 6 | **Nyílt adat** | a Károli–Strong párosítás 598 715 sora CC BY 4.0 (DT623), mindkét oldalra | ugyanaz |
| 7 | **Motívumlexikon** | 9 motívum, 251 előfordulás, 9 tudományos lap | ugyanaz (a motívumok mindkét nyelvre mutatnak) |

**Ami csak a görög oldalon van:** szövegváltozat-adat (`TAGNT_valtozatok.tsv` 11 777 sor, `SBLGNT_apparatus.tsv` 6 934 sor): a Károli a Textus Receptust fordítja, így a vers nézet megmutathatná, hol áll a Károli szava olyan olvasaton, amely a kritikai szövegben nincs [értelmezés; hány Károli-szóra esik, nem mértem]. **Ami a görög oldalon nincs, de lehetne:** az ÓSZ-idézetek szó szintű illesztése (melyik ÚSZ-szó melyik LXX- és héber szónak felel meg az idézetben) — ilyen adat a repóban nincs; a Károli-kereszthivatkozásokban 1 699 megerősített ÚSZ→ÓSZ hivatkozás áll 1 149 ÚSZ-versből, de ez vers szintű utalás, nem idézet-illesztés.

**Javítás a korábbi állapotfájlhoz:** a `THAYER_KIADVANY_ALLAPOT.md` 2. pontja a Thayer vak mintájára 194/200-at ír (seed-203); az F186 10.1 szerint ez „korlátozott vakság”, a mérvadó szám a seed-204: **196/200 = 98,0%**. A BDB-oldal 6.1 számai a mai adaton ±0,3 százalékponton belül visszajönnek (Jónás 50,5% a 50,8% helyett, Zsoltárok 62,7% a 63,0% helyett: a tábla azóta javult); a „javított hely” 21 477-ről 25 109-re nőtt.

---

## 2. A hiány szerkezete — miért más a két oldal

### 2.1 A közelítő szavak a leggyakoribb néhány száz Strongon állnak

| | Héber (ÓSZ) | Görög (ÚSZ) |
|---|---|---|
| Közelítő vers-szó összesen | 144 428 | 73 230 |
| ebből a 10 leggyakoribb Strong | 36,4% | 62,5% |
| ebből a 100 leggyakoribb Strong | 80,2% | 93,3% |
| A leggyakoribbak | H0853 *ʾēt* (tárgyjelölő) 10 707 · H3068 YHWH 6 142 (19 pont) · H0413 *ʾel* 5 148 · **H0559 *ʾāmar* 5 029 (6 pont)** · H3605 *kōl* 4 999 · H0834 *ʾăšer* 4 969 · H3808 *lōʾ* 4 769 · H1121 *bēn* 4 212 · H3588 *kî* 3 780 · **H1961 *hāyâ* 2 805 (35 pont)** · H6213 *ʿāśâ* 2 124 (42 pont) · H0935 *bôʾ* 2 068 (38 pont) | **G3588 névelő 19 284 (42 pont)** · **G2532 καί 9 003 (30 pont)** · G0846 αὐτός 5 532 · G1161 δέ 2 805 · G1722 ἐν 2 318 · G1510 εἰμί 1 653 (101 pont) · G3756 οὐ 1 508 · G1519 εἰς 1 307 · G2316 θεός 1 171 · G2424 Ἰησοῦς 984 · G3004 λέγω 833 |

### 2.2 Funkciószavak külön: a görög hiány fele eltűnik, a héber nem

[definíció] Funkciószó: tárgyjelölő, elöljáró, kötő- és viszonyszó, névelő, személyes névmás — **héberül 16 Strong** (H0853, H0413, H5921, H0834, H3588, H3808, H3605, H4480, H5973, H0854, H0518, H3651, H1571, H0408, H2009, H6440), **görögül 28** (G3588, G2532, G0846, G1161, G1722, G3756, G1519, G3739, G3778, G3754, G1063, G1537, G1909, G3361, G4314, G2443, G0575, G1223, G3326, G3767, G0235, G5259, G4012, G5613, G2596, G1473, G4771, G1438). A lista javaslat; a végleges a szerkesztő vagy az integrátor döntése. Ezeknél a szótár „jelentéspontja” nyelvtani használat (pl. a névelő 42 pontja), az olvasónak a nyelvtani szerep és egy rövid glossza többet mond, mint egy közelítő pont.

| | Minden szó | Funkciószók külön (a többi szó pontos + triviális) | Funkciószó-token |
|---|---|---|---|
| Teljes ÓSZ | 49,8% | **57,2%** (137 783 / 240 979) | 46 506 |
| Teljes ÚSZ | 47,5% | **71,8%** (54 269 / 75 533) | 63 999 |
| Jónás 1 (a héber kirakat-minta) | 44,2% (103 / 233) | **51,3%** (96 / 187) | 46 |
| Jakab 1 (görög minta-jelölt) | 50,5% (204 / 404) | **75,9%** (186 / 245) | 159 |
| Márk 1 (görög minta-jelölt) | 46,6% (340 / 729) | **73,4%** (282 / 384) | 345 |

**Következtetés** [értelmezés]: a görög oldalon a „minden szó” gyengesége nagyrészt nézet-kérdés (funkciószavak), a héber oldalon valódi adathiány: a gyakori tartalmas szavak (YHWH, *ʾāmar*, *bēn*, *hāyâ*, *ʿāśâ*, *bôʾ*) versére a BDB nem mondja meg a pontot, és ezt csak versenkénti besorolás pótolja.

### 2.3 Mennyi a valódi besorolási feladat (funkciószók nélkül)

| | Héber | Görög |
|---|---|---|
| Közelítő (Strong, vers) pár | **91 439** (1 409 Strong) | **19 711** (678 Strong) |
| a 100 / 300 leggyakoribb Strong | 68 777 / 85 239 pár (75,2% / 93,2%) | 16 421 / 19 070 (83,3% / 96,7%) |
| Ingyenes aranyminta ugyanezeknél a Strongoknál (a szótár saját versidézetei) | 82 895 pár | 30 739 pár |
| Strong, amelynél 10-nél kevesebb aranypár van (gyenge kalibráció) | 248 | 144 |

A #900 3.2 felső becslése 154 385 pár volt (az előtagokkal és a tárgyjelölővel); a funkciószavak külön kezelésével a héber feladat 91 439 párra szűkül.

### 2.4 Szócikk nélküli szavak (talált hiba, a 3. terv H3 pontja)

A héber vers-szavak közül **12 107 (504 Strong)** olyan Strongra esik, amelynek a `bdb_szakaszok.tsv`-ben nincs saját sora; az alias-tábla (`BDB_strong_alias.tsv`) ebből 3 780-at testvér-szócikkre old fel, **8 327-nek (2,8%) nincs elérhető BDB-szócikke**. A legnagyobbak: **H5921 *ʿal* („-on, felett”, 5 774)** — az F57 alias-lépése elvetette (`BDB_strong_alias_elvetett.tsv`: „a testvér-sor nem ebből a BDB-szócikkből származik”), H2088 *zeh* (1 180, elvetett), H6944 *qōdeš* (469, elvetett), H4725 *māqôm* (401, `nincs_H_kulcs`). A vers nézetben ezeknél ma nincs BDB-szócikk. A görög oldalon ugyanez **114 Strong, 2 823 token** (G3165 με 2 035, a Thayer az ἐγώ alatt tárgyalja; a THAYER_KIADVANY_ALLAPOT 4. (e) 3. szerint ismert).

### 2.5 Károli-pár és LXX: a lefedés közel a plafonhoz

- **Károli-pár:** az eredeti szöveg felől a tartalmas szavak 95,9%-a (héber) és 95,3%-a (görög, névelő nélkül) párosított; a magyar oldal 78,2%-os száma (héber) azért nem nő, mert a Károli 84 218 szava (görögben 25 696) **betoldás**, a fordító saját szava héber megfelelő nélkül — ez nem hiány. A pontosság mért (F172): ÓSZ 94,50%, ÚSZ 97,07%, a külső összevetés fő-szavain 98,72%.
- **LXX:** a 21,4%-os hiány könyvenként erősen szór: Eszter 59,9%, Dániel 66,4%, Jób 72,9%, Józsué 74,6%, Ézsaiás 75,6% — éppen ott, ahol a Septuaginta szövege rövidebb vagy más (a Jób LXX-szövege rövidebb, a Dánielnek két görög szövege van) [értelmezés]; a Prédikátorban 93,0%. A hiány nagy része **valódi**: a görög szövegben nincs megfelelő. Adattal alig javítható; a nézetben kell megkülönböztetni a „nincs a Septuagintában” és a „nincs adat” esetet.

---

## 3. Javítási terv — héber oldal

Mérce: ár session-órában (a becslés ×1,7-tel), API-költség (Sonnet 5.5, Batch, ×1,7), haszon százalékpontban, kockázat. A munka az olvasó újraépítésének sorába tartozik (DT972: generátor → alap olvasó → szakasz-nézet → fizetős réteg); az `IRANY.md` szerint most a generátor fut, ez a terv nem indít munkát.

| # | Javítás | Ár | Haszon | Kockázat |
|---|---|---|---|---|
| H1 | **Funkciószó-kategória** a vers nézetben: a 16 funkciószó nyelvtani szerepet és rövid glosszát kap, nem „közelítő” pontot | 1 óra → **1,7 óra**; 0 USD (a nézet szabálya és egy kis lista) | minden szó: 49,8% → **57,2%** (+7,4 pp); Jónás 1: 44,2% → 51,3% | definíciós: ki dönti el, mi funkciószó (a lista javaslat); a *kōl* és a *lōʾ* határeset |
| H2 | **Versenkénti besorolás modellel** a 91 439 közelítő tartalmas párra, Strongonként csoportosítva (a #900 3.2 módszere): a pontlista gyorsítótárazva, kérésenként ≤ 40 vers a Károli-kulcson, a szótár saját 82 895 versidézete rejtett aranymintaként; ahol egy Strong 85% alatt marad, a sor `kétes`, és közelítő marad; végül 200 soros vak emberi minta | lánc: 3 session, kb. 10 óra → **17 óra**; **kb. 90–100 USD** (a #900 150 USD-s becslése a 91 439 / 154 385 arányban, +kalibráció) | tartalmas szavak: 57,2% → **kb. 93–95%** kap versre szóló pontot [becslés; a ≥ 85%-os kapu alatti 248 gyenge kalibrációjú Strong kimarad]; a besorolt rész pontossága 85–90% [a #900 3.3 20-as mintájából, a próba méri] | pénz (a szerkesztő döntése); a nem idézett helyek nehezebbek, mint az idézettek (a minta optimista); a modell-besorolás más minőség, mint a BDB saját idézése: a nézetben jelölni kell („a BDB idézi” / „gépi besorolás”) |
| H3 | **Szócikk nélküli szavak pótlása**: H5921 *ʿal*, H2088 *zeh*, H6944 *qōdeš*, H4725 *māqôm* és a 8 327 tokenes maradék kézi alias-sorral vagy a BDB.lexicon szövegéből (az F57 / DT37–43 nyomán) | 2 óra → **3,4 óra**; 0 USD | +2,8 pp a szócikkel bíró szavakban; a leggyakoribb elöljáró (*ʿal*) a vers nézetben először kap szócikket | az F57 elvetései okkal történtek (téves testvér-szócikk); szócikkenkénti kézi igazolás kell |
| — | Károli-pár, LXX | nem javaslok munkát | a lefedés a plafon közelében (2.5) | — |

**A leggyakoribb, mindig közelítő szavak külön** (a H2-n belül, mert itt a legnagyobb a nyereség és a kockázat is):

| Strong | Közelítő token | Pont | Javaslat |
|---|---|---|---|
| H3068 YHWH | 6 142 | 19 | a BDB pontjai itt jórészt fordulatok (pl. „YHWH Cebáót”, „YHWH angyala”): **előbb szabály** a szomszédos szóra (0 USD), a maradék a modellé |
| H0559 *ʾāmar* | 5 029 | 6 | modell; kevés pont, sok aranypár — jó kalibráció |
| H1121 *bēn* | 4 212 | 23 | modell; a pontok nagy része szerkezet („X fia”, „Izrael fiai”), részben szabállyal |
| H1961 *hāyâ* | 2 805 | 35 | modell; a narratív *wayhî* („és lőn”) szabállyal leválasztható |
| H6213 *ʿāśâ*, H0935 *bôʾ* | 2 124 / 2 068 | 42 / 38 | modell; sok pont, a 85%-os kapu itt dönt |

**Ajánlás (egy):** előbb a **H1 + H3** (0 USD, együtt kb. 5 óra ×1,7-tel), mert pénz nélkül +10 pp-t adnak, és a kirakat-mintán (Jónás 1) a félrevezető közelítő pontok egy részét eltüntetik. Utána egy **1–2 USD-s próba a H2-re** Jónás 1 közelítő szavain (91 pár) és a 20 leggyakoribb tartalmas Strong aranymintáján; a teljes futás (kb. 90–100 USD) csak akkor, ha a próba az aranymintán ≥ 90%. A pénz a szerkesztő döntése.

---

## 4. Javítási terv — görög oldal

| # | Javítás | Ár | Haszon | Kockázat |
|---|---|---|---|---|
| G1 | **Funkciószó-kategória** (28 Strong: névelő, καί, αὐτός, δέ, ἐν …) | a H1-gyel közös, +0,5 óra → **0,9 óra**; 0 USD | minden szó: 47,5% → **71,8%** (+24,3 pp); Jakab 1: 50,5% → 75,9%, Márk 1: 46,6% → 73,4% | definíciós (a lista); a névelő a Thayerben 42 pontos, a funkció-nézet ezt elrejti — a teljes szócikk egy kattintásra marad |
| G2 | **Versenkénti besorolás modellel** a 19 711 közelítő tartalmas párra, a H2 láncán, a Thayer 30 739 saját ÚSZ-idézetével mint aranymintával | a H2 lánc után +3 óra → **5 óra**; **kb. 20–30 USD** [becslés: a párok száma ötöde a hébernek, de a Thayer-szakaszok hosszabbak, pl. G1510 101 pont] | tartalmas szavak: 71,8% → **kb. 95%** [becslés]; a pontos sorok mércéje a 98,0%-os vak minta | pénz; a 144 gyenge kalibrációjú Strong kimarad; a nagy szakaszok (G4151 πνεῦμα 12 085 karakter) drágítják a kérést |
| G3 | **Szócikk nélküli Strongok** (114 Strong, 2 823 token; G3165 με → ἐγώ) a fő címszóra kötve | 1 óra → **1,7 óra**; 0 USD | +2,0 pp szócikkel bíró szó | kicsi: a Thayer maga mondja meg a fő címszót |
| G4 | **Szövegváltozat a vers nézetben**: hol áll a Károli szava a kritikai szövegben hiányzó olvasaton (TAGNT-változatok) | nem mértem; becslés 1 session, kb. 3 óra → **5 óra**; 0 USD | olyan többlet, amely magyarul sehol nincs [értelmezés]; a lefedést nem növeli | a TAGNT-kiadásjelek értelmezése; a Károli-szöveg pontos alapja (TR-kiadás) nem egyetlen kiadás |
| — | ÓSZ-idézetek szó szintű illesztése | nem mértem, új adat | „máshol sincs” jelölt | egy sor ötlet, nem munka (CLAUDE.md, munkamód 6.) |
| — | Károli-pár, héber háttér | nem javaslok munkát | 95,3%, ill. 91,4% (2.5, 1. tábla) | a héber háttér szó szintű, nem vers szintű: a nézetben így kell nevezni |

**Ajánlás (egy):** a **G1 + G3** a héber H1 + H3-mal együtt (0 USD), mert a görög oldalon ez maga a javítás nagyobb fele (+24 pp); a **G2** a H2 próbájával egy körben (Jakab 1 közelítő tartalmas szavai: 59 pár, a próba összesen 1–2 USD), a teljes görög futás kb. 20–30 USD. A G4 a szakasz-nézet második körébe, ha a szerkesztő kéri.

---

## 5. Mit nem mértem, és hol bizonytalan

1. A modell-besorolás tényleges pontossága a nem idézett helyeken (H2, G2): csak a próba méri; a 85–90% a #900 3.3 20 soros, saját kontextusú mintájából jön.
2. A költség becslés (×1,7), API nem futott; a görögnél a szakaszhossz miatt bizonytalanabb.
3. A funkciószó-lista javaslat; a számok ezzel a listával érvényesek.
4. A 2.4 szócikk nélküli szavainak oka szócikkenként nincs vizsgálva (alias-elvetés, hiányzó kulcs); a H5921 elvetése okkal történt (F57).
5. Hány Károli-szó esik a kritikai szövegben hiányzó olvasatra (G4): nem mértem.
6. A mérés a Károli-kulcson fut; ahol a TAHOT/TAGNT versszáma és a szótár hivatkozása eltér, a pár közelítőnek számít (a Károli- vagy MT-kulccsal a héber arány változatlan: 47,8% a szócikk nélküliekkel együtt számolva).

## 6. Kérdés a szerkesztőnek (az integrátoron át)

Elfogadod-e, hogy a vers nézet javítása így induljon, amikor az olvasó újraépítése odaér: előbb a két ingyenes lépés (a funkciószavak külön jelölése és a szócikk nélküli szavak pótlása, a két oldalon együtt kb. 8 óra session-idő), utána egy 1–2 dolláros próba Jónás 1-en és Jakab 1-en, és csak jó próba után a teljes gépi besorolás (héber kb. 90–100, görög kb. 20–30 dollár, a te pénzügyi döntésed)?

---

## 7. A BDB-többlet felmérés (#900) szerkezetében — kiegészítés (2026-12-06)

*A szerkesztő az artifact első két változata után (szó szerint): „ez nagyrészt a terv . kevés az előny: a görög oldalt is ennek a mintájára kellet volna : vagyis most ebben a doksiban tedd egységessé”; majd: „BDB_KIADVANY_TOBBLET_2026-11-30.md - ez lett volna az egységesités iránya -”; „Itt folytasd”. Az artifact (https://claude.ai/artifact/2FUyEe2EPHBdjUN1VWnnqe, rev 4) most a #900 fejezeteit követi mindkét oldalra: versenytárs-térkép, többlet T1–T9, könyvenkénti kötetek, a vers–jelentéspont tábla, kirakat (egy mondat + öt pont, példa, nézet), javítás, rangsor. Proveniencia: scope=görög oldal a #900 szerkezetében | forras=`naplok/plusz_felmeres_2026-12-06/gorog_szelet_meres.py` (`adat/thayer_szakaszok.tsv`, `adat/thayer_vers_jelentes.tsv`, `adat/forditasok.tsv` Thayer, `konkordancia/TAGNT_kivonat.tsv`) + három webes keresés, 2026-12-06 | ts=2026-12-06 | modell=claude-opus-5-5.*

**Görög verssorrendes kötet** (a #900 2.3 szabálya; magyar, szöveg nélkül; A5 = karakter / 1 800):

| Könyv | < 50: pontos + triviális | A5 | < 100 | A5 | minden szó | A5 |
|---|---|---|---|---|---|---|
| 2János | 96,0% | 9 | 90,4% | 23 | 44,9% | 79 |
| Filemon | 100,0% | 24 | 96,6% | 34 | 47,7% | 92 |
| Júdás | 99,3% | 48 | 97,6% | 65 | 55,2% | 145 |
| Jakab | 96,9% | 126 | 96,4% | 171 | 52,1% | 346 |
| Galata | 96,7% | 134 | 94,5% | 189 | 54,0% | 454 |
| Márk | 93,0% | 380 | 87,0% | 516 | 43,6% | 979 |
| János | 92,9% | 284 | 86,2% | 411 | 42,2% | 913 |
| mind a 27 könyv | — | 5 028 | — | 6 826 | — | — |

**Görög vers–jelentéspont tábla:** 64 679 sor; a fejben álló 17 936 sorból csak **1 307** esik többpontos szócikkre (a többi 16 629 legfeljebb egypontos: triviális), 3 768 / 5 426 szócikknek legfeljebb egy pontja van. (Strong, vers) pár Thayer-szócikkes szóra 110 340, ebből a Thayer idézi 39 149 (35,5%; héberül 41,9%), többpontos és nem idézett 51 062 (705 Strong). A Thayer teljes szövege angolul 4 428 298, magyarul 4 542 077 karakter (kb. 2 520 A5).

**Görög versenytársak** (webes keresés, 2026-12-06, kivonat alapján): Burer–Miller, *A New Reader's Lexicon of the Greek New Testament* (Kregel, 2008, 512 oldal, 39,99 USD; az 50-nél ritkább szavak, BDAG-glossza; kregel.com/academic/a-new-readers-lexicon-of-the-greek-new-testament/); UBS Reader's Edition (lapalji glossza a ≤ 30-szor előforduló szavakra; cokesbury.com); Tyndale House olvasói kiadás (< 25); a Thayer ingyen a Blue Letter Bible-ön és a StudyLighton. Versre szabott Thayer-kiadványt nem találtunk [három keresés, nem teljes körű].

**Hová jutunk — egy mércén (2026-12-06, a szerkesztő kérésére az artifact 7. pontja elé).** Mérce: a szócikkel bíró szavak hány százaléka kap vershez illő jelentést (pontos + triviális), vagy — a nyelvtani szavaknál — nyelvtani szerepet. Proveniencia: scope=ÓSZ/ÚSZ minden szó, a 2.2 pont nyelvtani szólistájával | forras=`naplok/plusz_felmeres_2026-12-06/plusz_meres2.py` „Teljes korpusz, funkciószók külön” sorai | ts=2026-12-06 | modell=claude-opus-5-5.

| Állapot | Héber | Görög |
|---|---|---|
| Ma | 49,8% (143 057 / 287 485) | 47,5% (66 302 / 139 532) |
| Csak szabállyal (H1 / G1) | **64,1%** ((137 783 + 46 506) / 287 485; tartalmas: 57,2%) | **84,8%** ((54 269 + 63 999) / 139 532; tartalmas: 71,8%) |
| Gépi besorolással (H2 / G2) | kb. 94–96% [becslés: a tartalmas 93–95% a 240 979 tartalmas szón + 46 506 nyelvtani szó] | kb. 97% [becslés: 95% a 75 533 tartalmas szón + 63 999 nyelvtani szó] |

A szócikk nélküli szavak (H3 / G3) nincsenek a nevezőben.

**Szónézet-példa (2026-12-06, a dokumentum 6.4 pontjához).** Proveniencia: scope=H1486 *gōrāl*, G0536 ἀπαρχή | forras=`naplok/plusz_felmeres_2026-12-06/szonezet_pelda.py` (`adat/karoli_strong/parok_*.tsv`, `adat/bdb_szakaszok.tsv`, `adat/thayer_szakaszok.tsv`, `adat/bdb_vers_jelentes.tsv`, `adat/thayer_vers_jelentes.tsv`, `konkordancia/Macula_heber_*.tsv`), kimenet: `szonezet_pelda.out` | ts=2026-12-06 | modell=claude-opus-5-5.

- *gōrāl*: 81 Károli-pár, 67 vers, 18 könyv; a „sors” alakjai 74-szer, „része” / „részed” / „örökségünk” 4-szer. A BDB által idézett három ilyen vers (4Móz 36:3, Józs 15:1, Ézs 57:6) mind a 3. pont (kiosztott rész, főként föld); a Józs 16:1 „része” nincs idézve. BDB 13 pont; LXX: κλῆρος (a leggyakoribb öt alak 57-szer).
- ἀπαρχή: 9 pár, 8 vers; a „zsenge” alakjai, az 1Kor 15:23-ban az „első” párosítva; Thayer 3 pont (a 6, b 1, c 1 vers).
- Párosítási zaj: a Józs 15:1-ben a „sors által való része” több szava (által, való) is a héber szóhoz kötve.
