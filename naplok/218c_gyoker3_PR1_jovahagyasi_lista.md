# 218c 3. gyökér, PR1 — jóváhagyási lista (a lapon megjelenő új szöveg)

*Író: `claude-opus-5-5` (kért: Opus), a 218c generátor-gazda 4. utódja, ág `claude/218c-gyoker3`. 2026-11-30.*
*Kérés: soronként „igen” / „nem” / átírás. A sorok a forrás magyar szövegére pontos egyezéssel illesztett cserék (`adat/szotar_hu_javitas.tsv`); a generátor a cserét a szótári szöveg betöltésekor alkalmazza, a forrástáblák változatlanok.*

## A) TEREMT-001 — Thayer G0012 (a `forditasok.tsv` `sz2` sora; O63, O64, O65)
Elsődleges forrás: a Thayer angol szövege (`thayer_szakaszok.tsv`) és az LSJ (`konkordancia/LSJ_teljes.tsv`: „πλοῦτος A. Th. 948”).

| # | tétel | régi (a lapon) | javasolt | indok |
|---|---|---|---|---|
| A1 | O63 | `a klasszikus görögben melléknév, (ος, (a ὁ βύσσος = βυθός szóból), feneketlen` | `a klasszikus görögben melléknév (a ὁ βύσσος = βυθός szóból), feneketlen` | a „(ος,” a forrás digitalizálási maradéka (az angolban is), nyitva maradt zárójel |
| A2 | O64 | `Aeschylus, a Septuaginta (931) 950` | `Aiszkhülosz, Heten Thébai ellen (931) 950` | a „Sept.” itt az Aiszkhülosz-mű (Septem contra Thebas) rövidítése, nem a Septuaginta; az LSJ igazolja (A. Th. 948) |
| A3 | O65 | `Római Kelemen, 1 Cor. 20, 5 [ET] ἀβύσσων` | `Római Kelemen első levele 20,5: ἀβύσσων` | „[ET]” a forrás belső jele; az „1 Cor.” itt Kelemen levele, nem az 1Kor |
| A4 | O65 | `uo. 59, 3 [ET] ὁ ἐπιβλέπων` | `uo. 59,3: ὁ ἐπιβλέπων` | ugyanaz |
| A5 | O65 | `(Act. Thom.32ὁ τήν` | `(Tamás cselekedetei 32: ὁ τήν` | tapadás és feloldatlan műcím (Acta Thomae) |
| A6 | (új, ugyanaz a fajta) | `B. D. American edition under the word )` | `B. D. amerikai kiadás, a címszónál)` | angol maradék a lapon; „under the word” = „a címszónál” (terminológia, DT26 #18) |

## B) TEREMT-001 — O62: a tagolatlan Thayer-szócikk meghatározása
A javított szövegből a mai szabály „'a mélység' tengere”-t adna (rossz). Javaslat: a tagolatlan Thayer-szócikk a B16 címketáblából kap kézi meghatározást (kis kódváltozás: a `szotar_szakasz_cimke.tsv` `Thayer G0012 · fej` sora; a meglévő Thayer-címkék mintájára).

| # | régi (a lapon) | javasolt címke |
|---|---|---|
| B1 | `A szócikk egésze (nincs számozott jelentése) — a klasszikus görögben melléknév` | `A szócikk egésze (nincs számozott jelentése) — mélység: a tenger mélye és az alvilág, a halottak és a démonok lakóhelye` |

## C) TEREMT-001 — BDB H8415 (`bdb_szakasz_hu.tsv`; O78, O80, O81)
Elsődleges forrás: `konkordancia/BDB_teljes_unabridged.tsv` (az angol BDB ugyanígy torz: a hiba a digitalizálásé).

| # | tétel | sor | régi | javasolt | indok |
|---|---|---|---|---|---|
| C1 | O78 | 3 | `(Albr^ZAW xvi (1896), 62 Kö^ii. 2. 167 Ency. Bib.^DEEP)` | `(Albrecht, ZAW 16 (1896), 62; König, Lehrgebäude II/2, 167; Encyclopaedia Biblica, DEEP szócikk)` | feloldatlan BDB-rövidítések (Albr, Kö, Ency. Bib.) |
| C2 | O80 | 5 | `׳ת ׳אֶלתֿ קוֺרַא 42:8 (|| גַּלִּים מִשְׁבָּרִים,; de itt` | `ת׳ אֶל־ת׳ קוֺרֵא Zsolt 42:8 (|| גַּלִּים מִשְׁבָּרִים; de itt` | torz héber (a Zsolt 42:8 „tehóm el-tehóm koré”), hiányzó könyvnév (a lap Jób 42:8-nak olvasta, l. O23), „,;” |
| C3 | O81 | 8 | `— A Zsolt 42:8-hoz l.` | `— A Zsolt 42:8-hoz l. a 2. pontot.` | a BDB „On Psa 42:8 see 2.” mondatának „2.”-je a következő sorba csúszott |
| C4 | O81 | 9 | `2. 5. örvény (si vera lectio): הָאָרֶץ תְּהוֺמוֺת = Seol, Zsolt 71:20, de Ol We תַּחְתִיּוֺת.` | `5. örvény (ha az olvasat helyes): תְּהוֺמוֺת הָאָרֶץ = Seol, Zsolt 71:20, de Olshausen és Wellhausen olvasata: תַּחְתִיּוֺת.` | kettős számozás, latin megjegyzés, feloldatlan rövidítés (Ol, We); a héber szópár a Zsolt 71:20 rendjében |
| C5 | O81 | 10 | `[תַּחְמֻּכָה] l. הפך. תָּו l. תוה. alább,` | *(törlés: üres)* | más címszavak utalói (a BDB következő szócikkei) |
| C6 | O81 | 11 | `תּוֺא l. תְּאוֺ. [תּוֺאָם] l. תאם.` | *(törlés: üres)* | ugyanaz |
| C7 | (nem mért, ugyanaz a fajta, mint C1) | 7 | `(vö. továbbá Gunk^Schöpfung u. Chaos 21 kk. OCWhitehouse^Hast. DB COSMOGONY Zim^KAT3. 492 k., 509 k., 585)` | `(vö. továbbá Gunkel, Schöpfung und Chaos 21 kk.; O. C. Whitehouse, Hastings' Dictionary of the Bible, COSMOGONY szócikk; Zimmern, KAT³ 492 k., 509 k., 585)` | feloldatlan rövidítések |

**Kérdés (O78 második mintája):** a „status constructus” a jóváhagyott terminológia (DT26 #2, DT27, `adat/terminologia.tsv`; a BDB magyar szövegében 1505-ször). Javaslatom: nem cseréljük, az O78 ezen része elvetve (egy sor indok: jóváhagyott szakszó). Hasonlóan a „||”, „J”, „P” jelek (O80 leírása) a BDB jelölései; javaslatom: maradnak (a mérőminta nem méri őket).

## D) TEREMT-001 — O68: a 4.3/4.4 angol címei (új sorok a `forditasok.tsv`-ben, F182 mintájára, `allapot=opus`)
A kiadási módban a hiányzó fordítás már ma is megállítja a lapot; ide csak az adat kell.

| # | kulcs | angol | javasolt |
|---|---|---|---|
| D1 | tW `other/abyss` (G0012), cím | abyss, bottomless pit | mélység, feneketlen mélység |
| D2 | tW `other/pit` (H0875 az első Strong), cím | pit, pitfall, trench, cistern | verem, csapdagödör, árok, ciszterna *(a meglévő, jóváhagyott szócikkfordítás címe)* |
| D3 | SDGNT G0012 001003 | Regions Below the Surface of the Earth | A föld felszíne alatti régiók |
| D4 | SDBH H8415 001002005 | Waterbodies | Vizek |
| D5 | SDBH H8415 001003 | Regions Under the Earth | A föld alatti régiók |

## E) A kapu a másik két lapon (mérve a lap Strongjainak forrásszövegén)
A nyersjel-kapu (`[ET]`, „,;”, betű+szám+görög tapadás, a szócikk páratlan zárójele) a mai adaton itt is megállítaná a generálást; ezek a lapon látható hibák, ugyanígy javítósort kapnának:

| # | lap | hely | régi | javasolt | indok (az angol forrással összevetve) |
|---|---|---|---|---|---|
| E1 | ISTENTISZT-001 | Thayer G2564 sz7 | `o. 45 (Buttmann, 151 (132)).` | `o. 45 (Buttmann, 151 (132))).` | a fordítás egy záró zárójelet elhagyott |
| E2 | ISTENTISZT-001 | BDB H7121 sor 6 | `׳י-hoz (אֶלׅ (Isten)` | `׳י-hoz (אֶל) (Isten)` | „ׅ” a „)” digitalizálási hibája (az angolban is) |
| E3 | ISTENTISZT-001 | BDB H7121 sor 6 | `׳י-hoz (לׅ (Isten)` | `׳י-hoz (ל) (Isten)` | ugyanaz |
| E4 | ISTENTISZT-001 | BDB H7121 sor 40 | `felolvastatni vö. Qal 4)` | `felolvastatni (vö. Qal 4)` | a nyitó zárójel a forrásban elveszett |
| E5 | HAMART-001 | BDB H0127 sor 5 | `(vö. עָפָר אֵפֶר,; הָא` | `(vö. עָפָר אֵפֶר); הָא` | „,;” a záró zárójel helyén |
| E6 | HAMART-001 | BDB H2403 sor 5 | `olvasata חטאיכם), mint Ézs 1:18` | `olvasata חטאיכם, mint Ézs 1:18` | fölös záró zárójel (a BDB-ben a zárójel a „tárgyesetéről)” után zárul) |

A kapu a generálást megállítja, a hely és a javasolt javítósor kiírásával; negatív teszt is lesz.
