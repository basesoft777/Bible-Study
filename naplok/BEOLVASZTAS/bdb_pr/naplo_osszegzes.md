# A BDB-ág közös naplójának összegzése (F241-KI23.9)

scope=adat/bdb_szakaszok.tsv (szoveg, jel), adat/forditasok.tsv (BDB forditas_hu), alap bf3ead404 -> mai | forras=archivum/bdb_egyreteg/naplo_kozos.py | ts=2026-12-23

Cserék: **51312**; származtatott `forras_hash` sor: 12762. Az első két táblázat a TAHOT-tanút számolja; a Sefaria-tanú az utolsó szakaszban.

| nyelv | cella | csere | két tanú | egy tanú (TAHOT) | tanú nélkül | régi sorhoz nem köthető |
|---|---|---|---|---|---|---|
| angol | 11713 | 25673 | 0 | 169 | 25504 | 33 |
| magyar | 7691 | 25639 | 0 | 174 | 25465 | 44 |

## Osztályonként

Egy csere több osztályba is tartozhat (angol 269, magyar 269 ilyen), ezért az oszlopok összege a cserék számánál nagyobb. Az `azonositatlan:` osztály a szövegrészek szerkezetéből képzett, nem a régi napló ítélete.

| osztály | nyelv | két tanú | egy tanú | tanú nélkül |
|---|---|---|---|---|
| B78 | magyar | 0 | 0 | 1029 |
| atiras | angol | 0 | 0 | 40 |
| azonositatlan:egyeb | angol | 0 | 0 | 24 |
| azonositatlan:egyeb | magyar | 0 | 0 | 30 |
| azonositatlan:hivatkozas_vagy_irasjel | angol | 0 | 0 | 8 |
| azonositatlan:hivatkozas_vagy_irasjel | magyar | 0 | 0 | 6 |
| azonositatlan:maqqef | magyar | 0 | 0 | 2 |
| azonositatlan:szorend | angol | 0 | 0 | 1 |
| azonositatlan:szorend | magyar | 0 | 0 | 6 |
| betu | angol | 0 | 0 | 4 |
| betu | magyar | 0 | 0 | 9 |
| heber_sorrend | angol | 0 | 132 | 14055 |
| heber_sorrend | magyar | 0 | 137 | 15903 |
| hivatkozas | angol | 0 | 0 | 3854 |
| hivatkozas | magyar | 0 | 0 | 2 |
| hivatkozas_kezi | angol | 0 | 0 | 14 |
| hivatkozas_kezi | magyar | 0 | 0 | 25 |
| igehely | angol | 0 | 0 | 5 |
| igehely | magyar | 0 | 0 | 4 |
| kezi | angol | 0 | 0 | 5 |
| kezi | magyar | 0 | 0 | 5 |
| maqqef | angol | 0 | 34 | 3817 |
| maqqef | magyar | 0 | 34 | 4500 |
| pe_mem | angol | 0 | 0 | 3726 |
| pe_mem | magyar | 0 | 0 | 3963 |
| res_dalet | angol | 0 | 0 | 113 |
| res_dalet | magyar | 0 | 0 | 125 |
| rokon_szo | angol | 0 | 0 | 1 |
| sef_rend | angol | 0 | 0 | 66 |
| sef_rend | magyar | 0 | 0 | 76 |
| sef_szokoz | angol | 0 | 0 | 4 |
| sef_szokoz | magyar | 0 | 0 | 5 |
| vers_szokoz | angol | 0 | 3 | 37 |
| vers_szokoz | magyar | 0 | 3 | 45 |
| zarojel | angol | 0 | 0 | 2 |
| zarojel | magyar | 0 | 0 | 2 |

## Korlátok

- A napló utólagos: a cserék a tanúkapun nem mentek át, az `utomeres` ezért a tanú nélküli és az egytanús sorokon bukik.
- Formális tanú csak TAHOT-vers lehet (a régi napló megnevezte, az idézet ott megvan); a Sefaria-tanú fájlneve a régi naplókban nem szerepel, ezért `SEFARIA_BDB` tétel nincs. Az idézetkereső a szóközöket nem nézi.
- A csere és a régi naplósor párosítása szövegegyezés (az új alak a csere környezetében); egy cserébe több régi javítás is eshet, és a tanú ilyenkor csak a csere egy részét fedi.
- A `beolvaszt.py visszajatszas` teljes táblát vet össze; a naplón kívüli oszlopok és fejlécek (`eredet`, `belso_fejek`, `megjegyzes`, megjegyzéssorok) miatt megáll. A naplózott mezők és a `forras_hash` cellánkénti egyezését a generáló szkript ellenőrzi.

## Sefaria BDB mint második tanú

scope=a napló cserei, a szócikk saját BDB-cikke | forras=archivum/bdb_egyreteg/sefaria_tanu_meres.py, Sefaria-archívum (BDB / BDB Aramaic Dictionary) | ts=2026-12-23

A 4. csoport név szerint: `ellentmondas.tsv`. A 4., 5. csoport pontos, ennek híján mássalhangzós egyezés; a `tanuk` mezőbe csak pontos, egyoldalú egyezés került (angol 13936, magyar 14656 tétel), ezért az 1–2. oszlop tartalmazza a csak mássalhangzós igazolást is.

| osztály | nyelv | 1 két tanú | 2 csak Sefaria | 3 csak TAHOT | 4 ELLENTMOND | 5 mindkettő áll | 6 egyik sem | 7 nincs cikk | csere |
|---|---|---|---|---|---|---|---|---|---|
| ÖSSZES CSERE | angol | 88 | 19019 | 103 | 26 | 33 | 4154 | 2250 | 25673 |
| ÖSSZES CSERE | magyar | 94 | 20430 | 104 | 89 | 76 | 3063 | 1783 | 25639 |
| B78 | magyar | 0 | 576 | 0 | 64 | 34 | 313 | 42 | 1029 |
| atiras | angol | 0 | 26 | 0 | 0 | 0 | 14 | 0 | 40 |
| azonositatlan | angol | 0 | 14 | 0 | 2 | 1 | 15 | 1 | 33 |
| azonositatlan | magyar | 0 | 8 | 0 | 0 | 0 | 35 | 1 | 44 |
| betu | angol | 0 | 4 | 0 | 0 | 0 | 0 | 0 | 4 |
| betu | magyar | 0 | 9 | 0 | 0 | 0 | 0 | 0 | 9 |
| heber_sorrend | angol | 73 | 11777 | 59 | 14 | 24 | 1157 | 1083 | 14187 |
| heber_sorrend | magyar | 78 | 13265 | 59 | 15 | 30 | 1468 | 1125 | 16040 |
| hivatkozas | angol | 0 | 335 | 0 | 1 | 0 | 26 | 0 | 362 |
| hivatkozas (nem igehely: pótjel, idegen írás) | angol | 0 | 1039 | 0 | 0 | 0 | 1898 | 555 | 3492 |
| hivatkozas (nem igehely: pótjel, idegen írás) | magyar | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 2 |
| hivatkozas_kezi | angol | 0 | 11 | 0 | 1 | 1 | 1 | 0 | 14 |
| hivatkozas_kezi | magyar | 0 | 19 | 0 | 1 | 2 | 3 | 0 | 25 |
| igehely | angol | 0 | 5 | 0 | 0 | 0 | 0 | 0 | 5 |
| igehely | magyar | 0 | 0 | 0 | 0 | 0 | 4 | 0 | 4 |
| kezi | angol | 0 | 3 | 0 | 0 | 0 | 2 | 0 | 5 |
| kezi | magyar | 0 | 3 | 0 | 0 | 0 | 2 | 0 | 5 |
| maqqef | angol | 3 | 3051 | 31 | 0 | 3 | 560 | 203 | 3851 |
| maqqef | magyar | 3 | 3582 | 31 | 0 | 5 | 702 | 211 | 4534 |
| pe_mem | angol | 0 | 2823 | 0 | 3 | 4 | 498 | 398 | 3726 |
| pe_mem | magyar | 0 | 3023 | 0 | 4 | 5 | 547 | 384 | 3963 |
| res_dalet | angol | 12 | 60 | 10 | 5 | 0 | 19 | 7 | 113 |
| res_dalet | magyar | 13 | 68 | 11 | 5 | 0 | 21 | 7 | 125 |
| rokon_szo | angol | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 |
| sef_rend | angol | 0 | 55 | 0 | 0 | 0 | 11 | 0 | 66 |
| sef_rend | magyar | 0 | 64 | 0 | 0 | 0 | 12 | 0 | 76 |
| sef_szokoz | angol | 0 | 3 | 0 | 0 | 0 | 1 | 0 | 4 |
| sef_szokoz | magyar | 0 | 4 | 0 | 0 | 0 | 1 | 0 | 5 |
| vers_szokoz | angol | 0 | 0 | 3 | 0 | 0 | 13 | 24 | 40 |
| vers_szokoz | magyar | 0 | 0 | 3 | 0 | 0 | 21 | 24 | 48 |
| zarojel | angol | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 2 |
| zarojel | magyar | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 2 |

Ebből tanútétel is áll mindkét oldalon (TAHOT és SEFARIA_BDB): 157 csere.

A több osztályú csere minden osztályában számít. Korlát: a keresés a cikk egészében néz, nem a csere helyén; egyszavas alaknál az egyezés gyenge bizonyíték, a hiány nem cáfolat.

## Verspróba és a Sefaria szórendje

**A napló nincs lezárva:** a visszaállításról a szerkesztő dönt, az adattáblák nem változtak; a javaslat: `visszaallitas_javaslat.tsv`. Vak minták: `vak/`.

scope=naplo.tsv, a helyi Sefaria-archívum | forras=archivum/bdb_egyreteg/vers_proba.py, TAHOT_kivonat.tsv | ts=2026-12-23

| pe_mem, Sefaria által nem igazolt | új igazolt | régi áll | mindkettő áll | dönthetetlen |
|---|---|---|---|---|
| angol | 608 | 6 | 15 | 843 |
| magyar | 648 | 6 | 19 | 877 |

| heber_sorrend cserék | Sefaria-cikkel | a régi sorrend is áll | csak a régi áll |
|---|---|---|---|
| angol | 13104 | 24 | 14 |
| magyar | 14915 | 30 | 15 |

A Sefaria szórendje a TAHOT ellen (teljes anyag: a BDB-cikkek héber szópárjai a saját definíció-szövegükben idézett versekkel): egyező 20950, ellentétes 88, azaz **0.42%** ellentétes; mindkét sorrend áll 537, nem ellenőrizhető 10421. Név szerint: `sefaria_szorend.tsv`. Korlát: a BDB maga is idéz átrendezve vagy kihagyással, és a ritka, verssel nem fedett helyekről a szám nem mond semmit.
