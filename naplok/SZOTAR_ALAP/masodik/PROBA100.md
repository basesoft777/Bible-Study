# F241-KU28.9: a 2. BDB-javításadag láncának próbája 100 soron

**Mért lelet: 100 sorból a modell 90-et fogadott el, a 10 csaliból egyet sem; a 90 angol és 73 magyar listasorból a kapu 0-t utasított el. A teljes ítélet becsült ára 38 USD, ez a terv 36 USD-s megállási pontja fölött van.**

*proveniencia: scope=itelet/alap.tsv 11 096 jelzése, 100 sor és 10 csali (mag=20261234) | forras=masodik/alap.py, kerdes.py, cserelista.py, proba100.py; claude-opus-5-6 (élő és Batch); beolvaszt.py próbamód másolaton | ts=2026-12-30*

## Az új alap: 11 096 jelzésből 9035 marad, 8552 cserében
| fajta | szorend | egyeb | kotojel | betucsere | rovidites_jel | kodtoredek |
|---|---|---|---|---|---|---|
| csere | 2725 | 2447 | 1592 | 914 | 609 | 265 |

- Út szerint: sima 6570, TAHOT-hely 786, kézi ítélet 734 (más utakkal együtt 1039), összevont 462.
- Végleg kint 1912: élő javítást írna át 1045 (korábbi láncét 883, az 1. adagét 153, rövidítés-sor tanúja 9), zárójel 416, `kieses` 278, rögzített alak 64, átírásjel 51, a Sefaria a mait támogatja 38, szakaszhatár 11, fordított szórend 9.
- Már beírva 37. Nyitott 89: az idézet helye nem található 79, a szócikknek nincs TAHOT-verse 10. Tartalék (ellentmondó átfedés) 23.
- Magyar pár, ha minden angol sor átmenne: 6333. Nincs pár: a régi alak nem áll a magyarban 2201, csak írásjel vagy szóköz változik 521, eltérő hely vagy darabszám 54, magyar szónak látszik 22, a visszajátszás mást mérne 13.

## Útanként (egy sor több úton is számít)
| út | kapott | a modell elfogadta | listasor | a kapu elutasította |
|---|---|---|---|---|
| sima | 66 | 60 | 60 | 0 |
| kézi ítélet | 18 | 15 | 15 | 0 |
| összevont | 12 | 9 | 9 | 0 |
| TAHOT-hely | 12 | 12 | 12 | 0 |
| magyar héber/szám/könyvnév | 61 | 57 | 57 | 0 |
| magyar latin betűs | 13 | 9 | 9 | 0 |
| magyar sorszám-átvitel | 12 | 11 | 11 | 0 |

A teljes CLI-próbamód ugyanezen a listán: 163 csere, 0 elutasított, a visszajátszással, a tiltólistával és a rövidítés-őrrel együtt rendben (3 perc 6 mp; semmi nem íródott).

## Amit a próba fogott meg, és javítva van
- A `kozelito` helyű jelzések (2246) helye egy-két jellel elcsúszott, a javítás után bent maradt egy régi jel (118 dupla pont, 49 dupla geres). Az új helykeresés után 0 dupla pont, 4 szándékos kettős geres maradt.
- Egy címsor cseréje (H3092) más cellák élő rövidítés-sorának tanúját vette volna el; ez az egész listát megállítja. Az előszűrő most a Strong minden angol és magyar sorát nézi (7 csere esett ki).
- A betűcsere és a szórend átfedésénél a betűjavítás többnyire már benne áll a szórendiben: így 411 helyett 23 ellentmondó maradt.

## Ideiglenes, csak a másolatban él
A `D:/Claude/Bible-Study/ku28-olvasas/masodik/munkafa` jegyzékében 12 `OPUS_ITELET_*` sor áll, **koholt 60/60 mérési számokkal**: a próba a kapu alaki útját méri, a módszer pontosságát nem. A munkafa jegyzéke változatlan.

## Nyitva
- **Ár:** a mai kérdéssel 38 USD; 3 verssel és 600 jeles szakaszrésszel (ma 6 és 1500) 34 USD, a bemenet token-számlálásával mérve. A mérés (3. lépés) előtt kell dönteni, mert a mérésnek a végleges kérdéssel kell mennie.
- A próba ára 0,87 USD; 3 kérés Batch-csel ment, a többi élő hívással.
- A 90 elfogadott sort független ellenőr nem nézte. A magyar oldalon 2201 helyen a két nyelv eltérő marad.
- Az alap az 1. adag most futó visszavonásaival elavul: a beolvadás után újra kell építeni (kb. 3 perc).
- A teljes listán a tiltólista első ütközése az egészet megállítja: előtte `beiras/tilto_elo.py` kell. A teljes `teszt_beolvaszto.py` nem futott végig (46 teszt futott le, mind zöld; egy futás közben megszakadt, külön újrafuttatva zöld).
- A 470 üres magyar cella helye: `cserelista.py`, `nincs_magyar_cella`; a szövegek betöltése után a pár magától elkészül.

## Frissítés: a végleges alap és a feladott mérés (a fenti alap-számok elavultak)
*proveniencia: scope=itelet/alap.tsv 11 096 jelzése, az 1. adag javítóköre utáni szövegen | forras=masodik/alap.py (tilto_elo.py-jal), meres.py; claude-opus-5-6 token-számláló | ts=2026-12-30*

- **Végleges alap: 8481 csere (8951 jelzés).** szorend 2689, egyeb 2444, kotojel 1571, betucsere 912, rovidites_jel 600, kodtoredek 265. Ha mind átmenne: 8478 angol és 6231 magyar listasor, a tiltólistával 0 ütközés.
- Kimarad 2145 jelzés: élő javítást írna át 1045, zárójel 416, `kieses` 278, a hely nem található 79, rögzített alak 64, átírásjel 51, kettőzés 48, a Sefaria a mait támogatja 38, már beírva 37, ellentmondó átfedés 23, magyar megjegyzés a javaslatban 19, tiltólista 18, szakaszhatár 11, fordított szórend 9, nincs TAHOT-vers 9. További 22 jelzésnek csak a magyar párja ütközik a tiltólistával (`hu_kint`).
- Új szűrő: az olvasó néhol magyar megjegyzést írt a javaslatba („a ׳ jel a י után”); ez mindig hibás beírás volna.
- A végleges kérdés: 3 vers (köztük a régi és az új alak verse), 600 jel a szakaszból a hely két oldalán, a Sefaria-részlet legfeljebb 600 jel (a mérési mintában a leghosszabb 211), az indok legfeljebb tizenkét szó, 36 000 karakter kérésenként. Az utolsó kettő nélkül a mérés 2,07 USD volna.
- A teljes ítélet várható ára 31,93 USD (293 kérés).
- **Mérés feladva:** 480 sor és 40 csali, mag=20261235, 18 kérés, várt ára 1,96 USD, `msgbatch_01CqrMeKfdiSgVRRRk7Rw8NR`. A két korábbi mintával nincs átfedés.
- Folytatás: `python eszkozok/szotar_alap/masodik/meres.py . D:/Claude/Bible-Study/ku28-olvasas/masodik/meres allapot`, majd `ert`; a két ellenőri tábla (`meres_ellenor_1.tsv`, `_2.tsv`) után `osszesit`. Mindhárom álválaszokon végigfutott.
