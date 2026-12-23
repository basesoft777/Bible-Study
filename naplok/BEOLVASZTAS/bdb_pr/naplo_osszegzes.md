# A BDB-ág közös naplójának összegzése (F241-KI23.9)

## A végleges állapot (2026-12-23)

scope=naplo.tsv, nyitott_cserek.tsv, jel_kivetelek.tsv | forras=archivum/bdb_egyreteg/veglegesit.py | ts=2026-12-23

| osztály | nyelv | megmaradt | nyersre | harmadik alakkal javított | jel visszaírva | jel kivétel |
|---|---|---|---|---|---|---|
| B78 | magyar | 458 | 475 | 47 | 0 | 0 |
| atiras | angol | 40 | 0 | 0 | 0 | 0 |
| egyeb | angol | 84 | 56 | 0 | 0 | 0 |
| egyeb | magyar | 111 | 47 | 0 | 0 | 0 |
| hivatkozas | angol | 1985 | 40 | 6 | 0 | 0 |
| hivatkozas | magyar | 193 | 3 | 1 | 0 | 0 |
| igehely | angol | 5 | 0 | 0 | 0 | 0 |
| igehely | magyar | 0 | 4 | 0 | 0 | 0 |
| kiesesjel | angol | 1332 | 0 | 0 | 1104 | 47 |
| kiesesjel | magyar | 133 | 0 | 0 | 0 | 0 |
| kotojel | angol | 3724 | 2 | 0 | 0 | 0 |
| kotojel | magyar | 4374 | 7 | 0 | 0 | 0 |
| mem_pe | angol | 3705 | 3 | 0 | 0 | 0 |
| mem_pe | magyar | 3954 | 5 | 0 | 0 | 0 |
| res_dalet | angol | 80 | 19 | 14 | 0 | 0 |
| res_dalet | magyar | 89 | 21 | 15 | 0 | 0 |
| szorend | angol | 14094 | 14 | 0 | 0 | 0 |
| szorend | magyar | 15942 | 18 | 0 | 0 | 0 |
| **összes** | angol | **25049** | **134** | **20** | **1104** | **47** |
| **összes** | magyar | **25254** | **580** | **63** | **0** | **0** |

Nem igazolt „[…]” jel (nincs Sefaria-szócikk, a D79 alapján marad; a táblázat nem számolja, nyitva, KI23.5): 9 naplósor, 9 hely (H3341 sz9, H4493 sz3, H4690 sz3, H4726 sz11, H5106 sz2, H7450 sz2, H7557 sz4, H7874 sz5, H7951 sz2).

A magyar „jel kivétel” oszlop a magyarból kivett jelet hordozó naplósorokat számolja. Visszaírt angol jel magyar pár nélkül: 52 (`jel_magyar_nelkul.tsv`). Tiltólista: `elutasitott_cserek.tsv` (859 sor).

Az alábbi szakaszok a korábbi állapotok mérései.

## A szerkesztő döntése utáni állapot (2026-12-23)

scope=naplo.tsv és nyitott_cserek.tsv | forras=archivum/bdb_egyreteg/dontes_vegrehajt.py | ts=2026-12-23

Okok: a = sem a Sefaria az adott helyen, sem a vers; b = „[…]” idegen írás nélkül; c = ellentmondó, a vers nem az újat igazolja; d = a vak mintában rontott. Egy cserének több oka lehet. A magyar „fordítási, tanúval nem mérhető” B78-sor: 36.

Az `igehely` osztály a `hivatkozas` címkéjű, „[…]”-számot nem változtató cserék: könyv- és versszám-csere, valamint a kiesett idegen írású szó beírása. A részlegesen visszaállított csere mindkét oszlopban számít. A B78-nál a visszaállítottak többsége írásjel-javítás egy kiesett (főleg szír) szó helyén: nincs horgony, amihez a tanú köthető volna.

| osztály | nyelv | megmaradt | visszaállított | a | b | c | d | kapcsolt |
|---|---|---|---|---|---|---|---|---|
| atiras | angol | 40 | 0 | 0 | 0 | 0 | 0 | 0 |
| b78 | magyar | 519 | 510 | 506 | 0 | 48 | 14 | 0 |
| egyeb | angol | 33 | 2 | 0 | 0 | 2 | 0 | 0 |
| egyeb | magyar | 36 | 0 | 0 | 0 | 0 | 0 | 0 |
| hivatkozas | angol | 1193 | 1179 | 12 | 1171 | 0 | 4 | 0 |
| igehely | angol | 1468 | 36 | 36 | 0 | 0 | 0 | 0 |
| igehely | magyar | 18 | 13 | 13 | 0 | 0 | 0 | 0 |
| kotojel | angol | 2959 | 0 | 0 | 0 | 0 | 0 | 0 |
| kotojel | magyar | 3468 | 0 | 0 | 0 | 0 | 0 | 0 |
| massalhangzos | angol | 4582 | 0 | 0 | 0 | 0 | 0 | 0 |
| massalhangzos | magyar | 5214 | 0 | 0 | 0 | 0 | 0 | 0 |
| pe_mem | angol | 3691 | 3 | 0 | 0 | 2 | 1 | 0 |
| pe_mem | magyar | 3955 | 4 | 0 | 0 | 2 | 2 | 0 |
| res_dalet | angol | 88 | 37 | 37 | 0 | 4 | 10 | 0 |
| res_dalet | magyar | 98 | 40 | 40 | 0 | 4 | 9 | 0 |
| szorend | angol | 10366 | 7 | 0 | 0 | 7 | 0 | 0 |
| szorend | magyar | 11765 | 7 | 0 | 0 | 6 | 1 | 0 |
| **összes** | angol | **24420** | **1264** | **85** | **1171** | **15** | **15** | **0** |
| **összes** | magyar | **25073** | **574** | **559** | **0** | **60** | **26** | **0** |

Az alábbi szakaszok a korábbi mérések; a tanús tábla a megmaradt cserékre szól.

## Sefaria BDB mint második tanú

scope=a napló cserei, a szócikk saját BDB-cikke | forras=archivum/bdb_egyreteg/sefaria_tanu_meres.py, Sefaria-archívum (BDB / BDB Aramaic Dictionary) | ts=2026-12-23

A 4. csoport név szerint: `ellentmondas.tsv`. A 4., 5. csoport pontos, ennek híján mássalhangzós egyezés; a `tanuk` mezőbe csak pontos, egyoldalú egyezés került (angol 13921, magyar 14561 tétel), ezért az 1–2. oszlop tartalmazza a csak mássalhangzós igazolást is.

| osztály | nyelv | 1 két tanú | 2 csak Sefaria | 3 csak TAHOT | 4 ELLENTMOND | 5 mindkettő áll | 6 egyik sem | 7 nincs cikk | csere |
|---|---|---|---|---|---|---|---|---|---|
| ÖSSZES CSERE | angol | 88 | 18998 | 103 | 11 | 33 | 3476 | 1711 | 24420 |
| ÖSSZES CSERE | magyar | 94 | 20297 | 104 | 29 | 63 | 2748 | 1738 | 25073 |
| B78 | magyar | 0 | 458 | 0 | 16 | 22 | 19 | 4 | 519 |
| atiras | angol | 0 | 26 | 0 | 0 | 0 | 14 | 0 | 40 |
| azonositatlan | angol | 0 | 14 | 0 | 0 | 1 | 15 | 1 | 31 |
| azonositatlan | magyar | 0 | 8 | 0 | 0 | 0 | 35 | 1 | 44 |
| betu | angol | 0 | 4 | 0 | 0 | 0 | 0 | 0 | 4 |
| betu | magyar | 0 | 9 | 0 | 0 | 0 | 0 | 0 | 9 |
| heber_sorrend | angol | 73 | 11774 | 59 | 7 | 24 | 1156 | 1082 | 14175 |
| heber_sorrend | magyar | 78 | 13264 | 59 | 9 | 30 | 1466 | 1125 | 16031 |
| hivatkozas | angol | 0 | 332 | 0 | 1 | 0 | 14 | 0 | 347 |
| hivatkozas (nem igehely: pótjel, idegen írás) | angol | 0 | 1029 | 0 | 0 | 0 | 1245 | 23 | 2297 |
| hivatkozas_kezi | angol | 0 | 10 | 0 | 1 | 1 | 0 | 0 | 12 |
| hivatkozas_kezi | magyar | 0 | 12 | 0 | 1 | 1 | 0 | 0 | 14 |
| igehely | angol | 0 | 5 | 0 | 0 | 0 | 0 | 0 | 5 |
| igehely | magyar | 0 | 0 | 0 | 0 | 0 | 4 | 0 | 4 |
| kezi | angol | 0 | 3 | 0 | 0 | 0 | 2 | 0 | 5 |
| kezi | magyar | 0 | 3 | 0 | 0 | 0 | 2 | 0 | 5 |
| maqqef | angol | 3 | 3049 | 31 | 0 | 3 | 557 | 202 | 3845 |
| maqqef | magyar | 3 | 3582 | 31 | 0 | 5 | 702 | 211 | 4534 |
| pe_mem | angol | 0 | 2818 | 0 | 1 | 4 | 492 | 396 | 3711 |
| pe_mem | magyar | 0 | 3022 | 0 | 2 | 5 | 544 | 384 | 3957 |
| res_dalet | angol | 12 | 53 | 10 | 1 | 0 | 8 | 0 | 84 |
| res_dalet | magyar | 13 | 60 | 11 | 1 | 0 | 8 | 0 | 93 |
| rokon_szo | angol | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 |
| sef_rend | angol | 0 | 55 | 0 | 0 | 0 | 11 | 0 | 66 |
| sef_rend | magyar | 0 | 63 | 0 | 0 | 0 | 12 | 0 | 75 |
| sef_szokoz | angol | 0 | 3 | 0 | 0 | 0 | 1 | 0 | 4 |
| sef_szokoz | magyar | 0 | 4 | 0 | 0 | 0 | 1 | 0 | 5 |
| vers_szokoz | angol | 0 | 0 | 3 | 0 | 0 | 13 | 24 | 40 |
| vers_szokoz | magyar | 0 | 0 | 3 | 0 | 0 | 21 | 24 | 48 |
| zarojel | angol | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 2 |
| zarojel | magyar | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 |

Ebből tanútétel is áll mindkét oldalon (TAHOT és SEFARIA_BDB): 157 csere.

A több osztályú csere minden osztályában számít. Korlát: a keresés a cikk egészében néz, nem a csere helyén; egyszavas alaknál az egyezés gyenge bizonyíték, a hiány nem cáfolat.

## Verspróba és a Sefaria szórendje

A szerkesztő döntése (2026-12-23) végre van hajtva (`nyitott_cserek.tsv`); a `visszaallitas_javaslat.tsv` a döntés előtti javaslat. Vak minták: `vak/`.

scope=naplo.tsv, a helyi Sefaria-archívum | forras=archivum/bdb_egyreteg/vers_proba.py, TAHOT_kivonat.tsv | ts=2026-12-23

| pe_mem, Sefaria által nem igazolt | új igazolt | régi áll | mindkettő áll | dönthetetlen |
|---|---|---|---|---|
| angol | 608 | 5 | 15 | 832 |
| magyar | 648 | 5 | 19 | 873 |

| heber_sorrend cserék | Sefaria-cikkel | a régi sorrend is áll | csak a régi áll |
|---|---|---|---|
| angol | 13093 | 24 | 7 |
| magyar | 14906 | 30 | 9 |

A Sefaria szórendje a TAHOT ellen (teljes anyag: a BDB-cikkek héber szópárjai a saját definíció-szövegükben idézett versekkel): egyező 20950, ellentétes 88, azaz **0.42%** ellentétes; mindkét sorrend áll 537, nem ellenőrizhető 10421. Név szerint: `sefaria_szorend.tsv`. Korlát: a BDB maga is idéz átrendezve vagy kihagyással, és a ritka, verssel nem fedett helyekről a szám nem mond semmit.
