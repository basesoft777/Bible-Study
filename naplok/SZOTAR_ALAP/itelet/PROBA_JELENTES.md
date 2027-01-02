# F241-KU28.8: modell-ítéletes próba a be nem írt jelzéseken 

**Mért lelet: a 420 megítélt jelzésből az Opus 343-at fogad el, mind a 40 csalit kiszűri; a vak ellenőr szerint a `kieses` fajta megbukik, a másik hat átmegy. Az ellenőr 126 tételében az Opus egy rontást engedett át (T410), a mintán kívül még egy biztosat (T393) és egy valószínűt (T352).**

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

## Eredmény (vak ellenőrzés, Opus 5.6, 126 tétel)
*proveniencia: manual | forras=a független ellenőr jelentése (2026-12-30) és itelet.tsv | ts=2026-12-30*

| fajta | Opus elfogadott / 60 | becsült pontosság | korlát | átmegy |
|---|---|---|---|---|
| rovidites_jel | 43 | 93,5% | 90% | igen |
| kotojel | 55 | 100% | 90% | igen |
| kodtoredek | 48 | 100% | 90% | igen |
| szorend | 44 | 100% | 95% | igen |
| betucsere | 55 | 100% | 95% | igen |
| egyeb | 54 | 98,1% | 95% | igen |
| kieses | 44 | 93,3% | 95% | nem |

- Mind a négy talált rontás oka azonos: a javítás olyan szót ad hozzá, amely a szomszéd szakaszban már áll. A végleges kérdésbe a két szomszéd szakasz is bekerül, és három gépi szűrő készül: szakaszhatár, átírásjelek rögzített táblája, bent maradó fordított szórend.
- A Sonnet második szavazata nem véd: a T410-et, a T393-at és a T352-t is elfogadta. A teljes futás ezért csak Opus, `kieses` nélkül.
- Ez a minta a beíró kapuhoz nem elég (fajtánként 15–18 megnézett hely, a kapu legalább 50-et kér); új mérés jön a végleges módszerrel.
- Korlát: az ellenőr ugyanaz a modell, mint az ítélő; nyomtatott BDB-t nem látott senki.
