# KÜLSŐ VÉLEMÉNY (Codex, programozás) | modell=GPT-6.2 (futási környezet modellazonosítása; pontos Sol-változat nem látható) | alap=dbdeb89258303615506de3caa238c919d583ae24 | folytatás=6bfa41789 | ts=2026-12-30T08:38Z

Az eredeti 1004 helyből 339 javult szótári alakot kapott (első menet: 219), 665 maradt név szerint, okkal és tanúval a nyitott listán (első menet: 717), és 0 nem lezárt eredeti hely maradt (első menet: 68).
A számláló saját adaton 896 találatot jelez, ezek mindegyike nevesített; FÜGGŐ: 0 (induláskor 783). A nyitott lista összesen 898 sor, ebből 665 változatlan eredeti hely, a többi további találat. A javítás nem azonos a szótő független nyelvi elfogadásával.

## 1. Induló és záró számok

| Mutató | Első menet vége | Folytatás vége |
|---|---:|---:|
| 1004 eredeti: lemma változott | 219 | 339 |
| 1004 eredeti: megnevezett | 717 | 665 |
| 1004 eredeti: egyik sem | 68 | 0 |
| Saját számláló: név nélküli függő | 783 | 0 |
| Nyitott lista, teljes | 801 | 898 |
| Teljes változásnapló, eredeti alaphoz | 1384 | 4394 |
| Folytatásban megváltozott táblaadat-sor | – | 3059 |
| Ebből eltérő lemma | – | 1802 |

A kiinduló teljes mérce M3/M4c piros, M4b 16+5 zöld, M8 98/113; a folytatásban a változás-kaput minden sikeresen generált körben futtattam. A 4. minta nem volt tanú vagy szabályforrás.
scope=66824 táblaalak, 1004 eredeti hely | forras=alap/talalat.tsv, generált tábla, nyitott- és változásnapló, kezdeti teljes mérce | ts=2026-12-30T08:38Z

## 2. Családonkénti munkalista

| Morfológiai család | Induló függő | Utolsó besorolás előtti függő | Mai függő | Teljes nyitott lista |
|---|---:|---:|---:|---:|
| többes + tárgyrag | 297 | 113 | 0 | 169 |
| egyes tárgyrag és t-vég | 65 | 19 | 0 | 22 |
| más esetrag | 123 | 15 | 0 | 225 |
| felszólító | 52 | 1 | 0 | 31 |
| -nak/-nek (egyéb) | 28 | 3 | 0 | 288 |
| birtokos többes + tárgyrag | 113 | 5 | 0 | 7 |
| -ták/-ték | 52 | 2 | 0 | 2 |
| -nak/-nek ige | 15 | 2 | 0 | 138 |
| -kká/-kké | 37 | 10 | 0 | 15 |
| névutó, névmás, egyéb | 1 | 1 | 0 | 1 |

### Eredeti 1004 hely a korábbi családbontásban

| Család | Előtte | Javult | Tő nem igazolható | Több tő | Nyelvi döntés | Álpozitív | Szabály kell | Lezáratlan |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| igei tő -nak/-nek | 348 | 78 | 270 | 0 | 0 | 0 | 0 | 0 |
| köznévi tő -nak/-nek | 99 | 15 | 84 | 0 | 0 | 0 | 0 | 0 |
| képzett névszó -nak/-nek | 94 | 43 | 51 | 0 | 0 | 0 | 0 | 0 |
| bizonytalan tő -nak/-nek | 71 | 41 | 29 | 0 | 1 | 0 | 0 | 0 |
| tulajdonnév -tól/-től | 64 | 6 | 58 | 0 | 0 | 0 | 0 | 0 |
| bizonytalan tő -ban/-ben | 55 | 38 | 13 | 0 | 0 | 3 | 1 | 0 |
| köznévi tő -ban/-ben | 38 | 33 | 5 | 0 | 0 | 0 | 0 | 0 |
| bizonytalan tő -tól/-től | 25 | 16 | 2 | 0 | 7 | 0 | 0 | 0 |
| köznévi tő -hoz/-hez/-höz | 25 | 3 | 22 | 0 | 0 | 0 | 0 | 0 |
| köznévi tő -tól/-től | 24 | 2 | 21 | 0 | 0 | 0 | 1 | 0 |
| köznévi tő -ról/-ről | 18 | 3 | 15 | 0 | 0 | 0 | 0 | 0 |
| álpozitív | 18 | 0 | 0 | 0 | 0 | 15 | 3 | 0 |
| tulajdonnév -ban/-ben | 16 | 9 | 7 | 0 | 0 | 0 | 0 | 0 |
| tulajdonnév -hoz/-hez/-höz | 16 | 0 | 16 | 0 | 0 | 0 | 0 | 0 |
| bizonytalan tő -ról/-ről | 12 | 11 | 0 | 0 | 0 | 0 | 1 | 0 |
| köznévi tő -val/-vel | 12 | 8 | 4 | 0 | 0 | 0 | 0 | 0 |
| egyéb | 11 | 5 | 6 | 0 | 0 | 0 | 0 | 0 |
| tulajdonnév -nak/-nek | 11 | 2 | 8 | 0 | 0 | 1 | 0 | 0 |
| bizonytalan tő más végződés | 8 | 3 | 5 | 0 | 0 | 0 | 0 | 0 |
| bizonytalan tő -hoz/-hez/-höz | 7 | 5 | 1 | 0 | 1 | 0 | 0 | 0 |
| névmás -nak/-nek | 5 | 3 | 2 | 0 | 0 | 0 | 0 | 0 |
| tulajdonnév -val/-vel | 5 | 0 | 5 | 0 | 0 | 0 | 0 | 0 |
| számnév -nak/-nek | 4 | 4 | 0 | 0 | 0 | 0 | 0 | 0 |
| tulajdonnév -ról/-ről | 4 | 3 | 1 | 0 | 0 | 0 | 0 | 0 |
| bizonytalan tő -val/-vel | 3 | 1 | 2 | 0 | 0 | 0 | 0 | 0 |
| képzett névszó -ban/-ben | 3 | 2 | 1 | 0 | 0 | 0 | 0 | 0 |
| tőváltó -ban/-ben | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 |
| képzett névszó -hoz/-hez/-höz | 2 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| képzett névszó -tól/-től | 2 | 0 | 2 | 0 | 0 | 0 | 0 | 0 |
| melléknév -nak/-nek | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |

scope=1004 hely, eredeti családok | forras=alap/talalat.tsv; KULSO_CODEX_karoli_5kor_maradek_2026-12-17.tsv; új generált tábla; nyitott.tsv | ts=2026-12-30T08:38Z

### Bővített számláló új alapadati találatai

| Család | Új gyanú | Javult és eltűnt | Nevesített nyitott | Már nem jelez, változatlan |
|---|---:|---:|---:|---:|
| többes + tárgyrag | 477 | 308 | 169 | 0 |
| -ták/-ték | 382 | 380 | 2 | 0 |
| más esetrag | 354 | 338 | 16 | 0 |
| birtokos többes + tárgyrag | 325 | 318 | 7 | 0 |
| egyes tárgyrag és t-vég | 324 | 302 | 22 | 0 |
| felszólító | 92 | 91 | 1 | 0 |
| -kká/-kké | 50 | 35 | 15 | 0 |
| névutó, névmás, egyéb | 11 | 11 | 0 | 0 |

scope=3018 alapadati találat, ebből 2015 új jelzés | forras=merce.py alapadat futtatása az új számlálóval, TEMP/ku16b_basehits.txt, nyitott.tsv, generált tábla | ts=2026-12-30T08:38Z
Álpozitív-ellenpróbák: ebből, kinél, hordd, Ahira, ötvenen; továbbá számnevek, -hoz/-vel végű ige, a név és köznév elválasztása.

A körnapló a KULSO_KU16_allapot.md fájlban tartalmazza a tőjelölt-javítást, a pozitív/negatív próbákat, a mért csökkenést és az eredménytelen próbákat. A fennmaradó családok formai tanúit és az egymással ütköző paradigmákat ellenőriztem, majd a nyelvileg nem biztonságosan javítható tételeket besoroltam; nem szóalak-kivételekkel zártam.

## 3. Nyitott sorok, okok és szabálykérdések

| Ok | Összes | Eredeti 1004-ből változatlan |
|---|---:|---:|
| ALPOZITIV | 28 | 19 |
| NYELVI_DONTES | 9 | 9 |
| SZABALY_KELL | 14 | 6 |
| TO_NEM_IGAZOLHATO | 847 | 631 |

SZABALY_KELL kérdésenként: K11=8, K8=3, K9=3.

RÉSZLEGES K8: A többszörös birtokos-/többesjel, archaikus tőváltás, az ütköző köznévi paradigmák és a névmási alakok milyen további szófaji vagy mondatbeli feltétellel választhatók el? Az egyértelműen igazolt jelölt mellett az alakpár vagy a másik olvasat miatt nem kényszerítek általános szabályt.

RÉSZLEGES K9: Hogyan különítsük el a ritka igei mód-, idő-, személyragozást és a szenvedő/képzett igetövet ott, ahol a biztonságos paradigma vagy a kontextus alapján nincs automatikus egyértelmű döntés?

RÉSZLEGES K10: A tulajdonnévi, népnévi vagy képzett névi alakok régi írásváltozatai és köznévi homonimái milyen további kontextusból különíthetők el?

RÉSZLEGES K11: Az archaikus, megszilárdult határozószók, ismétlések és az összetett névmási alakok esetében hol legyen a további lemmaválasztás határa?

RÉSZLEGES K12: A mérce M6 TO_NEM_IGAZOLHATO vizsgálata kisbetűre és helyesírásra normalizálja a jelöltet, ezért a Menni tulajdonnévhez a menni főnévi igenév, a perecz köznévhez a Perecz tulajdonnév önálló alaknak látszik. A folytatás kifejezetten tiltja e két hamis tanút. A két sort a valós okkal dokumentáltam, nem cseréltem át más, valótlan okra; az érintett mércefeltétel feloldása a gazda döntése.

K4 és K5 a felhasználói döntés szerint NYELVI_DONTES (elei és komitatív -stól/-stől); a hónapostól nem komitatív. A korábbi nyitott nyelvi döntések közül a K1–K3, K6–K7 szerinti igazolható alakokat újraosztályoztam.

### A 720 korábbi TO_NEM_IGAZOLHATO sor újrakeresése

JAVULT=37, TO_NEM_IGAZOLHATO=683. A tanúkeresésben külön névszói/igei formaképzés, tőváltás, o/ó i/í u/ú variáció, szenvedő mód és független tanúk. A név és a köznévi vagy igei homonima nem tanúja egymásnak.

## 4. Változások és egyéb oszlopok

A napló tanútípusa: KET_RAGOS_ALAK=775, ONALLO_ALAK=2375, VERS=1244. A 66 824 soros táblát kizárólag a szotari_alak_epit.py állította elő.
Az alapige oszlop a folytatásban 1389 sorban változott, ebből 1388 korábban üres, újonnan kitöltött; 1 más módosulás. A négy kért igekötős példa ellenőrző tesztje megvan. A homonim alapszó és a régi csonkolt igealak miatt bizonytalan új alapigét nem töltöttem ki feltevéssel; a régi tábla nem minden egyéb lemmáját módosítottam. Az orca lemma körében 45 folytatási módosulás van, az egységes mai címszó arc. A szótövező a felhasználói K1–K7 válaszokat külön paradigmákkal alkalmazza.

## 5. Ellenőrzés és korlátok – amit nem tudtam eldönteni

- Parancsok: `python eszkozok/szoto/szotari_alak_epit.py`; `python eszkozok/folt_szamlalo.py --ok KAROLI-SZOTARI-ALAK --teljes`; `python eszkozok/szoto/teszt_hibrid_szotari_alak.py`; `python eszkozok/teszt_folt_szamlalo.py`; `python D:/Claude/Bible-Study/ku16-merce/merce.py --csak valtozas`; a teljes mérce ugyanez kapcsoló nélkül.
- A számláló tőjelöltjeinek regressziós próbái; az eredeti számláló bővítése, nem a tesztek gyengítése. A cél a 16 ismert álnegatív és az 5 régebbi találat megőrzése.
- A szótövező 132 tesztje zöld. A számláló két symlink-próbájához nincs Windows-jogosultság (WinError 1314); a mérce meglévő környezeti kezelését nem módosítottam. A részleges teszt-lexikon hiányára a meglévő kezelést követő kódjavítás történt, a két célzott próba zöld.
- A nyelvi formai bizonyíték és az automatikus kapu nem független nyelvi audit; a gazda új mintás ellenőrzése külön feladat. A korábbi 60/60 eredmény csak az első menet ellenőrzött mintájára vonatkozik.

A teljes záró mérce eredménye lent következik; az elfogadást csak a futás tényleges kimenete igazolhatja. Push, PR, merge és commit nem történt.

scope=66824 generált sor; összes nyitott és változásnapló | forras=folt_szamlalo.py, KULSO_KU16_allapot.md, KULSO_KU16_nyitott.tsv, KULSO_KU16_valtozasok.tsv | ts=2026-12-30T08:38Z

## 6. Teljes záró mérce

Parancs a munkafa gyökeréből: `python D:/Claude/Bible-Study/ku16-merce/merce.py`.

**Kilépési kód: 1. NYITOTT: 0; FÜGGŐ: 0. A teljes elfogadás nem teljesült.** Minden kapu zöld, kivéve M6: a két tiltott, más lexémájú homonim tanú. RÉSZLEGES K12: a feladat és a módosíthatatlan mérce között itt ellentmondás van; a gazda döntése szükséges. A folytatás által megkövetelt tényleges nyelvi bizonyítékot nem helyettesítettem a hamis tanúval. Nem változtattam a mércén. A független 4. minta 100/113, egyetlen mérőszám sem romlott; a 16 ismert álnegatív és az 5 régebbi találat mind jelezve az alapadaton. Minden munkalistacsalád 0 függőre zárult. A besorolás a nyitott tételeket nem teszi javított lemmává; az új független nyelvi minta a gazda feladata.

A futás teljes kimenete:

```text
mérce: munkafa=D:\Claude\Bible-Study\ku16-szotovezo-maradek | alap=dbdeb8925 | alapsorok=1004
ZÖLD M1 fájlhatár: 10 módosult/új fájl az alaphoz képest, mind engedett
ZÖLD M2 generált-tábla: a tábla (66824 sor) egyezik a friss generálással; alak-oszlop = alap
ZÖLD M5 változás-kapu: 4394 változott sor, mind naplózva és igazolva
ZÖLD M3 alaplista: 1004 alapsor: 339 javult, 665 megnevezett nyitott
ZÖLD M4a számláló-nem-gyengült: alap-adaton 3018 találat; az alapsorok közül ALPOZITIV miatt kimarad 1
ZÖLD M4b álnegatívok: mind a 16 álnegatív és 5 megtalált jelezve az alap-adaton
ZÖLD M10 számláló-szabály-nem-lista: 166 új szövegszó a számlálóban, egyik sem ismert hely vagy saját találat
ZÖLD M4c saját-adat: 896 találat, mind megnevezve
ZÖLD M4d motívumszavak: alapmód (motívumszavak): 0
PIROS M6 nyitott-lista: 2 hiba (898 nyitott sor (ALPOZITIV=28, NYELVI_DONTES=9, SZABALY_KELL=14, TO_NEM_IGAZOLHATO=847)) — Menninek: TO_NEM_IGAZOLHATO, de a tőjelölt (Menni) önálló alak a lexikonban — javítsd, vagy más ok || pereczeket: TO_NEM_IGAZOLHATO, de a tőjelölt (perecz) önálló alak a lexikonban — javítsd, vagy más ok
ZÖLD M9 nincs-szóra-írt-kivétel: 1202 új szövegszó a hibrid.py-ban, egyik sem változott ragozott alak; nincs új KIVETEL-kulcs
ZÖLD M8 pontosság: arany (4. minta) 100/113 (alap 84); 100 mérőszám egyike sem romlott
ZÖLD M7 tesztek: alapteszt/hibrid: 109 teszt; alapteszt/szamlalo: 67 teszt; munkafa/gerinc: 104 teszt; munkafa/hibrid: 132 teszt; munkafa/szamlalo: 72 teszt (2 symlink-teszt WinError 1314 környezeti bukása elnézve)
NYITOTT LISTA okonként: ALPOZITIV=28, NYELVI_DONTES=9, SZABALY_KELL=14, TO_NEM_IGAZOLHATO=847
AZ 1004-BŐL: javult 339 (33.8%), megnevezett 665 (66.2%), egyik sem 0
SZABALY_KELL: 14 sor, kérdésenként: K8=3, K9=3, K11=8
NYITOTT: 0
FÜGGŐ: 0
ÖSSZEGZÉS: PIROS: M6 | 126 s | teljes listák: C:\Users\bases\AppData\Local\Packages\openai.codex_2p2nqsd0c76g0\AC\#!sandbox.{0922796b-b46d-4ff1-86a6-78f08d6797f7}\Temp\ku16_merce_t5wlgi9w | ts=2026-12-30T08:39Z
```

scope=66824 generált sor; 1004 alapsor; teljes M1–M10 mérce | forras=python D:/Claude/Bible-Study/ku16-merce/merce.py | ts=2026-12-30T08:39Z
