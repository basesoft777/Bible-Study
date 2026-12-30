# KU16 folytatás — állapot
Alap: 6bfa41789 (az első menet elfogadott alapja). A mérce eredeti alapja dbdeb8925.
Első teljes mérce: NYITOTT: 68, FÜGGŐ: 783; M3/M4c piros, M4b 16/16, M8 98/113.
scope=66824 alak | forras=python D:/Claude/Bible-Study/ku16-merce/merce.py | ts=2026-12-29T19:49Z

| Mérce család | Induló függő | Mai függő | Célzott körök az első zárásig | Állapot |
|---|---:|---:|---:|---|
| -t | 475 | 0 | 8 | besorolva; függő 0 |
| -nak/-nek | 44 | 0 | 5 | besorolva; függő 0 |
| -k | 55 | 0 | 4 | besorolva; függő 0 |
| -ra/-re | 53 | 0 | 5 | besorolva; függő 0 |
| -ból/-ből | 28 | 0 | 4 | besorolva; függő 0 |
| -tok/-tek/-tök | 28 | 0 | 3 | besorolva; függő 0 |
| -tól/-től | 9 | 0 | 4 | besorolva; függő 0 |
| -ban/-ben | 7 | 0 | 4 | besorolva; függő 0 |
| -nál/-nél | 14 | 0 | 4 | besorolva; függő 0 |
| -ról/-ről | 4 | 0 | 3 | besorolva; függő 0 |
| -hoz/-hez/-höz | 3 | 0 | 3 | besorolva; függő 0 |
| -vá/-vé | 5 | 0 | 3 | besorolva; függő 0 |
| egyéb | 58 | 0 | 5 | besorolva; függő 0 |

Az első zárást követő 16–18. körben a teljes számlálót és minden családot ismét mértem (célzottan -t, illetve -nál/-nél és a tőhomonimák); a mai értékek a záró besorolás után érvényesek.

A munkaalak-bontás (783 függő, TEMP/ku16b_work.py): többes+tárgyrag 297, birtokos többes+tárgyrag 113, más esetrag 123, felszólító 52, egyes tárgyrag és t-vég 65, -nak/-nek ige 15, -nak/-nek egyéb 28, -ták/-ték 52, -kká/-kké 37, névutó/névmás/egyéb 1.

## Körnapló

- 2026-12-29T19:58Z | Számláló tőjelölt-próba; M1/M2/M5 és célteszt zöld. | találat=1745 | függő=944 | -kká/-kké=36; -nak/-nek (egyéb)=27; -nak/-nek ige=15; -ták/-ték=134; birtokos többes + tárgyrag=150; egyes tárgyrag és t-vég=113; felszólító=52; más esetrag=123; névutó, névmás, egyéb=1; többes + tárgyrag=293

- 2026-12-29T20:00Z | 1. többes + tárgyrag, első kör | találat=1608 | függő=807 | -kká/-kké=36; -nak/-nek (egyéb)=27; -nak/-nek ige=15; -ták/-ték=134; birtokos többes + tárgyrag=150; egyes tárgyrag és t-vég=113; felszólító=52; más esetrag=123; névutó, névmás, egyéb=1; többes + tárgyrag=156

- 2026-12-29T20:02Z | 1. többes + tárgyrag, második kör, további tőváltók és tanúkeresés | találat=1597 | függő=796 | -kká/-kké=36; -nak/-nek (egyéb)=27; -nak/-nek ige=15; -ták/-ték=134; birtokos többes + tárgyrag=150; egyes tárgyrag és t-vég=113; felszólító=52; más esetrag=123; névutó, névmás, egyéb=1; többes + tárgyrag=145
- Birtokos többes: új negatív próba tévesen hord lemmát várt (a korábbi hordd nem névszói alak); a próba most a névszói szabályt ellenőrzi, régi teszt változatlan.

- 2026-12-29T20:05Z | 2. birtokos többes + tárgyrag, első kör; in/ín tanújavítás | találat=1462 | függő=661 | -kká/-kké=36; -nak/-nek (egyéb)=27; -nak/-nek ige=15; -ták/-ték=134; birtokos többes + tárgyrag=43; egyes tárgyrag és t-vég=98; felszólító=52; más esetrag=123; névutó, névmás, egyéb=1; többes + tárgyrag=132
- 3. más esetrag: az első tesztkör a korábban elkülönített karommal homonimát jelezte. A meglévő hasonulási ellenpélda-védelem a folytatásra is kiterjed; régi tesztet nem módosítottam.

- 2026-12-29T20:09Z | 3. más esetrag, szűkített kör | találat=1368 | függő=575 | -kká/-kké=34; -nak/-nek (egyéb)=23; -nak/-nek ige=15; -ták/-ték=134; birtokos többes + tárgyrag=44; egyes tárgyrag és t-vég=98; felszólító=52; más esetrag=42; névutó, névmás, egyéb=1; többes + tárgyrag=132

- 2026-12-29T20:16Z | 4. Felszólító igék I.; ES ellenőrzés korrekciói | találat=1322 | függő=528 | -kká/-kké=34; -nak/-nek (egyéb)=23; -nak/-nek ige=15; -ták/-ték=134; birtokos többes + tárgyrag=44; egyes tárgyrag és t-vég=98; felszólító=5; más esetrag=42; névutó, névmás, egyéb=1; többes + tárgyrag=132

- 2026-12-29T20:18Z | 5. Egyes tárgyrag, befejezett igenév I. | találat=1268 | függő=475 | -kká/-kké=33; -nak/-nek (egyéb)=23; -nak/-nek ige=15; -ták/-ték=134; birtokos többes + tárgyrag=44; egyes tárgyrag és t-vég=52; felszólító=5; más esetrag=42; névutó, névmás, egyéb=1; többes + tárgyrag=126

- 2026-12-29T20:19Z | 6. -nak/-nek igei család I.; 720 sor újrakeresése | találat=1222 | függő=454 | -kká/-kké=33; -nak/-nek (egyéb)=15; -nak/-nek ige=2; -ták/-ték=134; birtokos többes + tárgyrag=44; egyes tárgyrag és t-vég=52; felszólító=5; más esetrag=42; névutó, névmás, egyéb=1; többes + tárgyrag=126

- 7. -ták/-ték első próba: a vették alak kettős vet/vesz jelöltje miatt az új teszt piros; a szabályt a szabályos t-végű tövek kötőhangzós múltjával szűkítettem. Előző mérés változatlan (függő=454).

- 2026-12-29T20:22Z | 7. -ták/-ték II.; igei homonimák korrekciója | találat=1093 | függő=324 | -kká/-kké=33; -nak/-nek (egyéb)=15; -nak/-nek ige=2; -ták/-ték=10; birtokos többes + tárgyrag=44; egyes tárgyrag és t-vég=51; felszólító=1; más esetrag=41; névutó, névmás, egyéb=1; többes + tárgyrag=126

- 2026-12-29T20:24Z | 8. -kká/-kké I.; múlt tőváltók II. | találat=1067 | függő=299 | -kká/-kké=10; -nak/-nek (egyéb)=15; -nak/-nek ige=2; -ták/-ték=8; birtokos többes + tárgyrag=44; egyes tárgyrag és t-vég=51; felszólító=1; más esetrag=41; névutó, névmás, egyéb=1; többes + tárgyrag=126

- 2026-12-29T20:25Z | 9. K1–K3 névutó, névmás, középfok I. | találat=1013 | függő=278 | -kká/-kké=10; -nak/-nek (egyéb)=8; -nak/-nek ige=2; -ták/-ték=8; birtokos többes + tárgyrag=44; egyes tárgyrag és t-vég=50; felszólító=1; más esetrag=34; névutó, névmás, egyéb=1; többes + tárgyrag=120

- 10. névszói új találatok első teszt: az esznek/eszik ige és az ész névszó tőváltó magja ütközött. A bizonyított korábbi igei paradigma elsőbbsége megmarad; függő az utolsó mért állapotban 278.

- 2026-12-29T20:29Z | 10. Visszatérés, névszói új találatok II. (igei elsőbbség) | találat=1381 | függő=648 | -kká/-kké=15; -nak/-nek (egyéb)=8; -nak/-nek ige=2; -ták/-ték=10; birtokos többes + tárgyrag=92; egyes tárgyrag és t-vég=127; felszólító=1; más esetrag=198; névutó, névmás, egyéb=1; többes + tárgyrag=194

- 11. első teszt: az új nyolczvanöt próba a to() helyesírási köztes alakját kérte a szótári oszlop helyett; az új tesztet a generált szótári alakra állítottam. A számláló meglévő szolgáivá tesztjének jelét megtartandó a szóvégi a/á, e/é váltakozást is figyelembe veszem. Korábbi teljes számlálóteszt: 71 teszt, 1 valódi hiba, 3 környezeti hiba (symlink/jogosultság); a régi tesztek változatlanok.

- 2026-12-29T20:35Z | 11. Alapige, orca/arc II., számláló szűkítése | találat=1038 | függő=307 | -kká/-kké=11; -nak/-nek (egyéb)=8; -nak/-nek ige=2; -ták/-ték=10; birtokos többes + tárgyrag=57; egyes tárgyrag és t-vég=48; felszólító=1; más esetrag=51; névutó, névmás, egyéb=1; többes + tárgyrag=118

- 2026-12-30T08:11Z | 12. Újrakeresés, többes birtokos és igei tőváltozat, K2 és alapige pontosítása | találat=914 | függő=186 | -kká/-kké=10; -nak/-nek (egyéb)=3; -nak/-nek ige=2; -ták/-ték=2; birtokos többes + tárgyrag=8; egyes tárgyrag és t-vég=25; felszólító=1; más esetrag=19; névutó, névmás, egyéb=1; többes + tárgyrag=115

- 2026-12-30T08:16Z | 13. Tulajdonnévi homonima, névmási és utolsó birtokos/esetragos családok | találat=902 | függő=174 | -kká/-kké=10; -nak/-nek (egyéb)=3; -nak/-nek ige=2; -ták/-ték=2; birtokos többes + tárgyrag=6; egyes tárgyrag és t-vég=20; felszólító=1; más esetrag=14; névutó, névmás, egyéb=1; többes + tárgyrag=115

- 2026-12-30T08:19Z | 14. Régies megy-ige tőváltása, magánhangzó-váltás és név-homonima záróköre | találat=901 | függő=174 | -kká/-kké=10; -nak/-nek (egyéb)=3; -nak/-nek ige=2; -ták/-ték=2; birtokos többes + tárgyrag=6; egyes tárgyrag és t-vég=20; felszólító=1; más esetrag=14; névutó, névmás, egyéb=1; többes + tárgyrag=115

- 2026-12-30T08:25Z | 15. Formai tanús összetett többes tövek és alapige-homonima ellenőrzése | találat=895 | függő=170 | -kká/-kké=10; -nak/-nek (egyéb)=3; -nak/-nek ige=2; -ták/-ték=2; birtokos többes + tárgyrag=5; egyes tárgyrag és t-vég=19; felszólító=1; más esetrag=14; névutó, névmás, egyéb=1; többes + tárgyrag=113

- 2026-12-30T08:26Z | Záró besorolás, 896 nevesített tétel | találat=895 | függő=0 | eredeti lezáratlan=0.

## Első zárás előtti családállapot

| Család | Induló | Besorolás előtt | Mai függő | Állapot |
|---|---:|---:|---:|---|
| többes + tárgyrag | 297 | 113 | 0 | végigjárva, maradék besorolva |
| egyes tárgyrag és t-vég | 65 | 19 | 0 | végigjárva, maradék besorolva |
| más esetrag | 123 | 14 | 0 | végigjárva, maradék besorolva |
| felszólító | 52 | 1 | 0 | végigjárva, maradék besorolva |
| -nak/-nek (egyéb) | 28 | 3 | 0 | végigjárva, maradék besorolva |
| birtokos többes + tárgyrag | 113 | 5 | 0 | végigjárva, maradék besorolva |
| -ták/-ték | 52 | 2 | 0 | végigjárva, maradék besorolva |
| -nak/-nek ige | 15 | 2 | 0 | végigjárva, maradék besorolva |
| -kká/-kké | 37 | 10 | 0 | végigjárva, maradék besorolva |
| névutó, névmás, egyéb | 1 | 1 | 0 | végigjárva, maradék besorolva |

- 2026-12-30T08:26Z | Első teljes záró mérce: NYITOTT=0, FÜGGŐ=0; M4b 16+5, M8 100/113, M7 zöld; M6 (Menninek, pereczeket) és M9 (magáé) piros; kilépés=1. A M9-hez a birtokjel szabályos generálása, a M6 ellentmondásához RÉSZLEGES K12.

- 2026-12-30T08:32Z | 16. M9 birtokjel szabályos képzése, üst–üstök és vesz–veszt homonima | találat=898 | függő=3 | egyes tárgyrag és t-vég=2; más esetrag=1

- 2026-12-30T08:35Z | 17. A helyes -szt-végű ige számlálói ellenpróbája és hibás rövid tő jelzése | találat=897 | függő=2 | egyes tárgyrag és t-vég=1; más esetrag=1

- 2026-12-30T08:37Z | 18. Az igazolt rendhagyó vesz–veszt tőosztály egységes alkalmazása | találat=896 | függő=1 | más esetrag=1

- 2026-12-30T08:38Z | Záró besorolás, 898 nevesített tétel | találat=896 | függő=0 | eredeti lezáratlan=0.

## Nyelvi családok utolsó állapota

| Család | Induló | Besorolás előtt | Mai függő | Állapot |
|---|---:|---:|---:|---|
| többes + tárgyrag | 297 | 113 | 0 | végigjárva, maradék besorolva |
| egyes tárgyrag és t-vég | 65 | 19 | 0 | végigjárva, maradék besorolva |
| más esetrag | 123 | 15 | 0 | végigjárva, maradék besorolva |
| felszólító | 52 | 1 | 0 | végigjárva, maradék besorolva |
| -nak/-nek (egyéb) | 28 | 3 | 0 | végigjárva, maradék besorolva |
| birtokos többes + tárgyrag | 113 | 5 | 0 | végigjárva, maradék besorolva |
| -ták/-ték | 52 | 2 | 0 | végigjárva, maradék besorolva |
| -nak/-nek ige | 15 | 2 | 0 | végigjárva, maradék besorolva |
| -kká/-kké | 37 | 10 | 0 | végigjárva, maradék besorolva |
| névutó, névmás, egyéb | 1 | 1 | 0 | végigjárva, maradék besorolva |

## Végső ellenőrzés

- 2026-12-30T08:39Z | Teljes záró mérce: NYITOTT=0; FÜGGŐ=0; 339 javult, 665 nevesített eredeti; 898 nyitott (14 SZABALY_KELL); 896 saját találat mind megnevezve. M1–M5, M7–M10 zöld; M6 piros (Menninek, pereczeket; RÉSZLEGES K12). Kilépés=1. Minden család végigjárva; függő lista törölve; összesítő friss. A gazda M6 lexémaazonossági döntése és a független nyelvi audit hátravan.
