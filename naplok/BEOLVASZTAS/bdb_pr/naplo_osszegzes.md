# A BDB-ág közös naplójának összegzése (F241-KI23.9)

scope=adat/bdb_szakaszok.tsv (szoveg, jel), adat/forditasok.tsv (BDB forditas_hu), alap bf3ead404 -> mai | forras=archivum/bdb_egyreteg/naplo_kozos.py | ts=2026-12-23

Cserék: **51312**; származtatott `forras_hash` sor: 12762. Két független tanúval: **0** (angol 0, magyar 0).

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
