# F241-KU28.8: modell-ítéletes próba a be nem írt jelzéseken (köztes: a válaszok még jönnek)

**Mért lelet: az alapsokaság 11 096 jelzés, ebből 5 007 (45%) a beíró program ismert kapujába ütközne, 6 089 ütközés nélküli; modell-eredmény még nincs.**

*proveniencia: scope=leletek.tsv 18192 jelzése az első adag (angol 5036 sor, ebből 610 elutasítva) nélkül | forras=eszkozok/szotar_alap/itelet/itelet.py alap, epit; TAHOT, Sefaria-BDB helyi archívum | ts=2026-12-30*

## Alapsokaság (`alap.tsv`)
| fajta | nincs tanú helyben | nincs szócikk | csak jel/köz | beíró elutasította | szigorúan kizárt | kétértelmű tanú | össz | ebből kapuütközés |
|---|---|---|---|---|---|---|---|---|
| egyeb | 1401 | 537 | 864 | 177 | 216 | 9 | 3204 | 1060 |
| betucsere | 1029 | 252 | 7 | 15 | 251 | 1 | 1555 | 950 |
| szorend | 1451 | 713 | 14 | 280 | 856 | 0 | 3314 | 2044 |
| rovidites_jel | 374 | 128 | 0 | 78 | 95 | 0 | 675 | 265 |
| kotojel | 305 | 214 | 938 | 54 | 265 | 0 | 1776 | 595 |
| kodtoredek | 107 | 38 | 58 | 0 | 88 | 3 | 294 | 17 |
| kieses | 122 | 44 | 81 | 6 | 16 | 9 | 278 | 76 |
| összes | 4789 | 1926 | 1962 | 610 | 1787 | 22 | 11096 | 5007 |

## Előszűrés (egy sor több okba is eshet)
- Élő korábbi javítás beírt szövegét vagy rövidítés-tanúját érintené: 2113 (becslés: a naplósor helyét a legközelebbi előfordulás adja).
- A régi alak próbája: régi alak a versben 1606, nincs megnézhető igehely 896.
- Két javítás átfedése 1427; fölös vagy elvesző zárójel 512; rögzített alak vagy teszt: teszt_minta 45, tiltólista 16, kapu50 3, kapu49 1, nyitott minta 1.
- Modellítélet a „régi alak a versben áll” sorokra: a kapu alakilag elfogadja: `nem_eldontheto::<helyek>::gepi::kezi: <ki> | <ÉÉÉÉ-HH-NN> | <legalább 3 szó>`. A kapu nem vizsgálja, ki a „ki”; modellnév már áll naplóban. Hogy modellítélet kézinek számít-e, az szerkesztői kérdés.
- A tanúkapun a modellítélet magában NEM tanú: a Sefaria-idézet nélküli sorokhoz új mért tanú sor kell (`mert_tanuk.tsv`, fajtánként, idézetes eredménytáblával). Kapu nem módosult.

## Próba: felépítés
- 420 jelzés (fajtánként 60, az okok arányában, mag=20261233) és 40 csali (20 elrontott javítás, 20 jó szöveg elrontva); 13 kérés modellenként.
- Eltérés a kiírástól: nem a szakasz összes idézett verse ment, hanem a hely közelében idézett legfeljebb 6, kantillációs jelek nélkül. Az összes verssel a bemenet 1 342 155 token (Opus 2,68 + Sonnet 1,34 USD), a 3 USD-s plafon fölött; így 457 843 token (0,92 + 0,46 USD). A döntés a válaszok előtt született.
- A várt teljes próbaköltség kb. 2,3 USD (az első Opus-kérés mért kimenete alapján: 127 token/tétel).
- A teljes futás becslése ugyanezzel a felépítéssel (Batch): Opus kb. 36 USD (11 096) vagy 20 USD (6 089); Sonnet kb. 18, ill. 10 USD.

## Folytatás
Munkamappa: `D:/Claude/Bible-Study/ku28-olvasas/itelet/` (kérések, batch-azonosítók: `batchek.tsv`). A munkafa gyökeréből:
1. `python eszkozok/szotar_alap/itelet/itelet.py . x D:/Claude/Bible-Study/ku28-olvasas/itelet allapot` (kilépés 0 = mind a 4 batch kész; 9 = még fut).
2. `python eszkozok/szotar_alap/itelet/itelet.py . D:/pardes_tanu/bdb/api D:/Claude/Bible-Study/ku28-olvasas/itelet ert` (ír: `itelet.tsv`, `ellenorzendo.md`, `ellenorzendo_kulcs.tsv`; kiírja az arányokat, csalikat, hozamot, költséget). Álválaszokon kipróbálva.
3. Ez a jelentés kiegészítendő (legfeljebb 50 sor), majd commit. A fajták átmenését a független ellenőr dönti el, nem a kiértékelés.
