# KÜLSŐ VÉLEMÉNY (Codex, programozás) | modell=GPT-6.2 (futási környezet modellazonosítása; a pontos Sol-változat nem látható) | alap=dbdeb89258303615506de3caa238c919d583ae24 | ts=2026-12-29T19:25Z

Az eredeti 1004 helyből 219 szótári alak változott szabállyal, 785 maradt nyitva: 717 név szerint, tanúval és jelölt okkal dokumentált, 68 még nem lezárt, név szerint és korpusztanúval a függő munkalistában.
**RÉSZLEGES — nem elfogadott csomag.** A függő lista nem a mérce szerinti nyitott lista, mert az ottani tételek egy részéhez megvan a formai tőbizonyíték; ezeket nem minősítem indokolatlanul nyelvi döntésnek vagy álpozitívnak. A változás-kapu nem szemantikai bizonyítás: a nyelvi kézi ellenőrzés nem készült el teljes körűen.

## 1. Kiindulás
- Teljes mérce: NYITOTT: 1004, M3/M4b/M4c piros, többi zöld, 99 s. Parancs: `python D:/Claude/Bible-Study/ku16-merce/merce.py`.
`scope=66824 táblaalak, 1004 alaptalálat | forras=merce.py, alap/talalat.tsv | ts=2026-12-29T18:49Z`

- Számláló: 1004, alapmódban 0. Parancs: `python eszkozok/folt_szamlalo.py --ok KAROLI-SZOTARI-ALAK --teljes`, illetve ugyanaz --teljes nélkül.
`scope=Károli tábla és motívumszavak | forras=folt_szamlalo.py, KIINDULO_MERESEK.md | ts=2026-12-29T18:49Z`

- A három régi beosztás: 199 formai bizonyítékos, 633 korábban nem igazolt, 172 egyik segédlistán sem. A régi jelöltekre újra kerestem különféle névszói eset- és jelkapcsolatokat, tőnyúlást, hasonulást, igei ragozást és normalizált írásváltozatokat. A keresés formai találat, nem minden esetben azonos lexéma.
`scope=1004, három régi lista | forras=D:/Claude/kulso_mentes_2026-12-19/naplok_koztes/KULSO_CODEX_karoli_5kor_*_2026-12-17.tsv; TEMP/ku16_evidence.py | ts=2026-12-29T19:25Z`

## 2. Az eredeti 1004 családonként
| Család | Előtte | Javult | Tő nem igazolható | Több tő | Nyelvi döntés | Álpozitív | Függő, nem lezárt |
|---|---:|---:|---:|---:|---:|---:|---:|
| igei tő -nak/-nek | 348 | 42 | 289 | 0 | 1 | 0 | 16 |
| köznévi tő -nak/-nek | 99 | 10 | 85 | 0 | 1 | 0 | 3 |
| képzett névszó -nak/-nek | 94 | 38 | 54 | 0 | 0 | 0 | 2 |
| bizonytalan tő -nak/-nek | 71 | 19 | 31 | 0 | 5 | 0 | 16 |
| tulajdonnév -tól/-től | 64 | 1 | 59 | 0 | 0 | 0 | 4 |
| bizonytalan tő -ban/-ben | 55 | 21 | 4 | 0 | 25 | 0 | 5 |
| köznévi tő -ban/-ben | 38 | 33 | 5 | 0 | 0 | 0 | 0 |
| bizonytalan tő -tól/-től | 25 | 9 | 2 | 0 | 10 | 0 | 4 |
| köznévi tő -hoz/-hez/-höz | 25 | 1 | 23 | 0 | 0 | 0 | 1 |
| köznévi tő -tól/-től | 24 | 1 | 21 | 0 | 1 | 0 | 1 |
| álpozitív | 18 | 0 | 0 | 0 | 3 | 13 | 2 |
| köznévi tő -ról/-ről | 18 | 2 | 15 | 0 | 0 | 0 | 1 |
| tulajdonnév -ban/-ben | 16 | 8 | 7 | 0 | 0 | 0 | 1 |
| tulajdonnév -hoz/-hez/-höz | 16 | 0 | 16 | 0 | 0 | 0 | 0 |
| bizonytalan tő -ról/-ről | 12 | 8 | 0 | 0 | 1 | 0 | 3 |
| köznévi tő -val/-vel | 12 | 7 | 5 | 0 | 0 | 0 | 0 |
| tulajdonnév -nak/-nek | 11 | 2 | 7 | 0 | 0 | 0 | 2 |
| egyéb | 11 | 0 | 6 | 0 | 2 | 0 | 3 |
| bizonytalan tő más végződés | 8 | 3 | 5 | 0 | 0 | 0 | 0 |
| bizonytalan tő -hoz/-hez/-höz | 7 | 2 | 1 | 0 | 2 | 0 | 2 |
| tulajdonnév -val/-vel | 5 | 0 | 5 | 0 | 0 | 0 | 0 |
| névmás -nak/-nek | 5 | 1 | 2 | 0 | 2 | 0 | 0 |
| tulajdonnév -ról/-ről | 4 | 3 | 1 | 0 | 0 | 0 | 0 |
| számnév -nak/-nek | 4 | 3 | 0 | 0 | 1 | 0 | 0 |
| bizonytalan tő -val/-vel | 3 | 0 | 1 | 0 | 2 | 0 | 0 |
| tőváltó -ban/-ben | 3 | 2 | 0 | 0 | 0 | 0 | 1 |
| képzett névszó -ban/-ben | 3 | 2 | 1 | 0 | 0 | 0 | 0 |
| képzett névszó -hoz/-hez/-höz | 2 | 1 | 1 | 0 | 0 | 0 | 0 |
| képzett névszó -tól/-től | 2 | 0 | 2 | 0 | 0 | 0 | 0 |
| melléknév -nak/-nek | 1 | 0 | 0 | 0 | 0 | 0 | 1 |
| **Összesen** | **1004** | **219** | **648** | **0** | **56** | **13** | **68** |

Parancs: `python eszkozok/szoto/szotari_alak_epit.py`; a számláló teljes módja; a két napló és az eredeti lista TAB-alapú összevetése (TEMP/ku16_open.py, TEMP/ku16_report.py).
`scope=1004 eredeti alak | forras=alap TSV, jelenlegi generált TSV, KULSO_KU16_nyitott.tsv, KULSO_KU16_fuggo.tsv | ts=2026-12-29T19:25Z`

## 3. Szabályok és változásnapló
- Névszói esetrag + birtokos/többes jel, megnyúlás és hasonulás; külön köznévi és tulajdonnévi tőjegyzékek, a korábbi tőjegyzékek további esetragjai. Több igazolt jelölt esetén nincs választás, ige–névszó ütközésnél sem.
- Igei -nak/-nek, régies múlt, tőhangzó-váltakozás, felszólító mód és -hat/-het; külön tárgyas múlt tőosztály. A -hat/-het lemma képzője megmarad.
- Mai helyesírási lemma-megfelelések a régi/mai oszloppárhoz, nem ragozott szóalakra írt kivételek. A régi címszó az első oszlopban marad.
- Új lemma esetén önálló lexikonalak vagy két külön ragozott forma ellenőrzése; a naplóban vers is. Az ütközéseket és korábbi negatív teszteket megtartottam. A lexikai/tőjegyzékbeli formai tanúk jelentésazonosságának teljes körű kézi ellenőrzése elmaradt.
- A változásnapló 1384 táblaadat-sor, tanútípusok: KET_RAGOS_ALAK=487, ONALLO_ALAK=884, VERS=13.
`scope=66824 generált adat, összes változás | forras=git show HEAD:adat/szoto/karoli_szotari_alak.tsv, generátor, KULSO_KU16_valtozasok.tsv, TEMP/ku16_changes.py | ts=2026-12-29T19:25Z`

## 4. Számláló és új találatok
A számláló teljes módja esetragokat, többes/birtokos jelet, önálló paradigmákat, személyragozott névutót és az igék néhány végződéscsaládját vizsgálja. Az eredeti RAG_RX nem változott, a segédek az alap hibrid mellett is futnak. A felsorolt álpozitív-ellenpróbák: ebből, kinél, hordd, Ahira, ötvenen; az új teszt ezeket ellenőrzi. Az új találatok gyanúk; különösen a névszó/ige homonimák és a csonkított tőjelöltek miatt még szűkítendő.
| Új család az alapadat mellett | Új gyanú | Lemma változott és már nem jelzett | Megnevezett nyitott | Függő | Egyéb |
|---|---:|---:|---:|---:|---:|
| at | 387 | 122 | 29 | 236 | 0 |
| ragozott ige | 374 | 271 | 0 | 103 | 0 |
| et | 298 | 96 | 35 | 167 | 0 |
| t | 190 | 133 | 0 | 57 | 0 |
| ra | 96 | 61 | 0 | 35 | 0 |
| re | 59 | 41 | 0 | 18 | 0 |
| ból | 51 | 34 | 0 | 17 | 0 |
| kká | 35 | 5 | 4 | 26 | 0 |
| ből | 31 | 20 | 0 | 11 | 0 |
| ot | 28 | 23 | 0 | 5 | 0 |
| nál | 17 | 8 | 2 | 7 | 0 |
| kké | 15 | 2 | 2 | 11 | 0 |
| birtokos jel + tárgyrag | 13 | 3 | 0 | 10 | 0 |
| személyragos névutó | 12 | 0 | 12 | 0 | 0 |
| nél | 11 | 4 | 0 | 7 | 0 |
| vá | 10 | 6 | 0 | 4 | 0 |
| vé | 4 | 3 | 0 | 1 | 0 |
| öt | 3 | 3 | 0 | 0 | 0 |
| **Összesen** | **1634** | **835** | **84** | **715** | **0** |

Az „egyéb” megkülönbözteti az eltűnt, de nem lemma-változásként igazolt találatokat. A saját tábla aktuális jelzéseinek és az eredeti új gyanúk halmazának eltérése nem tekinthető önmagában javításnak.
A munkalista a jelenlegi saját tábla találataival együtt 1584 sort tartalmaz; ebből 801 minősített nyitott, 783 függő. Új, alap-on még nem jelzett saját táblás tételek: 0.
`scope=alaptábla 66824 alak és saját tábla; új családok | forras=python eszkozok/folt_szamlalo.py --ok KAROLI-SZOTARI-ALAK --teljes; TEMP/ku16_scan.py és ku16_open.py; mérce M4a/M4b/M4c | ts=2026-12-29T19:25Z`

### A 16 ismert vakfolt
| Alak | Régi | Jelenlegi | Állapot |
|---|---|---|---|
| körülöttök | körülöttük | körülöttük | NYELVI_DONTES |
| szombatimat | szombati | szombat | javult |
| szolgáivá | szolgái | szolga | javult |
| lánczot | lánczot | láncz | javult |
| Girzeusokat | Girzeusokat | Girzeusokat | TO_NEM_IGAZOLHATO |
| unokákat | unokákat | unoka | javult |
| utczára | utczára | utcza | javult |
| czédrusfából | czédrusfából | czédrusfa | javult |
| kárbunkulusoknál | kárbunkulusoknál | kárbunkulusoknál | TO_NEM_IGAZOLHATO |
| ötvenedesekké | ötvenedesekké | ötvenedes | javult |
| veszszejévé | veszszejévé | veszsző | javult |
| terítsék | terítsék | terít | javult |
| elfeledték | elfeledték | elfeled | javult |
| kényszeríték | kényszeríték | kényszerít | javult |
| Üldözzem-é | üldözze | üldöz | javult |
| űzzenek | űzze | űz | javult |
`scope=16 ismert álnegatív | forras=alap tábla, TEMP/ku16_scan.py, KULSO_KU16_nyitott.tsv, generált tábla | ts=2026-12-29T19:25Z`

## 5. Pontosság, tesztek és mérce
Parancsok: `python eszkozok/szoto/meres.py`; `python eszkozok/szoto/meres.py --fuggetlen --valtozatok CK`; `python eszkozok/szoto/teszt_hibrid_szotari_alak.py`; `python eszkozok/teszt_folt_szamlalo.py`; `python eszkozok/teszt_szotari_gerinc.py`; a mérce ezeket futtatja.
- Kiindulás: független arany 84/113; 109 hibrid, 67 számláló (két ismert környezeti ERROR), 104 gerinc teszt; 100 pontossági cella.
`scope=4 mérési minta, CK és tesztek | forras=KIINDULO_MERESEK.md és induló teljes mérce | ts=2026-12-29T18:49Z`

- Köztes teljes mérce: NYITOTT 853; 460 változott sor, M4a alap 2638, M4b 16/16, M8 96/113 és nem romló 100 cella; M3/M4c piros, a többi kapu zöld.
`scope=második javító menet | forras=merce.py teljes, TEMP mércekimenet | ts=2026-12-29T19:04Z`

- További bővítéskor régi negatív tesztek hibát fogtak (nappal, öveddel, kalapáccsal); a túl tág hasonulást szűkítettem, továbbá tőütközéseket kerestem. Egy új tesztnél a korábbi helyesírási alakot tévesen vártam; a régi elvárás változatlan. A következő változás-kapu 1114 naplózott sorral zöld volt. A további 1384 soros bővítésnél az M2 vegyes LF/CRLF miatti fejléc-hash eltérést jelzett, az M5 zöld; a kód sorvégét egységesítettem, és újrageneráltam a táblát.
`scope=javító körök köztes ellenőrzése | forras=teszt_hibrid_szotari_alak.py, mérce --csak valtozas | ts=2026-12-29T19:18Z`

### Utolsó teljes mérce
```text
mérce: munkafa=D:\Claude\Bible-Study\ku16-szotovezo-maradek | alap=dbdeb8925 | alapsorok=1004
ZÖLD M1 fájlhatár: 8 módosult/új fájl az alaphoz képest, mind engedett
ZÖLD M2 generált-tábla: a tábla (66824 sor) egyezik a friss generálással; alak-oszlop = alap
ZÖLD M5 változás-kapu: 1384 változott sor, mind naplózva és igazolva
PIROS M3 alaplista: 68 hiba (1004 alapsor: 219 javult, 717 megnevezett nyitott) — Béth-Seántól → Béth-Seántól (nem változott, és nincs a naplok/KULSO_KU16_nyitott.tsv-ben) || Czirénebeliekének → Czirénebeliekének (nem változott, és nincs a naplok/KULSO_KU16_nyitott.tsv-ben) || Doktoroknak → doktoroknak (nem változott, és nincs a naplok/KULSO_KU16_nyitott.tsv-ben) || Gúnyolódnak → gúnyolódnak (nem változott, és nincs a naplok/KULSO_KU16_nyitott.tsv-ben) || Jakhczeéltől → jakhczeéltől (nem változott, és nincs a naplok/KULSO_KU16_nyitott.tsv-ben) || Jupitertől → Jupitertől (nem változott, és nincs a naplok/KULSO_KU16_nyitott.tsv-ben) || Khébertől → khébertől (nem változott, és nincs a naplok/KULSO_KU16_nyitott.tsv-ben) || Kinek-kinek → kinek-kinek (nem változott, és nincs a naplok/KULSO_KU16_nyitott.tsv-ben) || Menninek → Menninek (nem változott, és nincs a naplok/KULSO_KU16_nyitott.tsv-ben) || Mosódjanak → mosódjanak (nem változott, és nincs a naplok/KULSO_KU16_nyitott.tsv-ben) || Negyednaptól → negyednaptól (nem változott, és nincs a naplok/KULSO_KU16_nyitott.tsv-ben) || Rúbennek → Rúben (nem változott, és nincs a naplok/KULSO_KU16_nyitott.tsv-ben) || Szerelmesben → Szerelmesben (nem változott, és nincs a naplok/KULSO_KU16_nyitott.tsv-ben) || Thaanaknak → Thaanak (nem változott, és nincs a naplok/KULSO_KU16_nyitott.tsv-ben) || Ugyanennek → ugyanennek (nem változott, és nincs a naplok/KULSO_KU16_nyitott.tsv-ben) || ajtófélhez → ajtófélhez (nem változott, és nincs a naplok/KULSO_KU16_nyitott.tsv-ben) || alhatnak → alhatnak (nem változott, és nincs a naplok/KULSO_KU16_nyitott.tsv-ben) || amahhoz → amahhoz (nem változott, és nincs a naplok/KULSO_KU16_nyitott.tsv-ben) || amannak → amannak (nem változott, és nincs a naplok/KULSO_KU16_nyitott.tsv-ben) || amattól → amattól (nem változott, és nincs a naplok/KULSO_KU16_nyitott.tsv-ben) … (teljes: C:\Users\bases\AppData\Local\Packages\openai.codex_2p2nqsd0c76g0\AC\#!sandbox.{5ce0efc8-24f0-4593-aa08-50d11cf9c64a}\Temp\ku16_merce_29zohmyn\M3.txt)
ZÖLD M4a számláló-nem-gyengült: alap-adaton 2638 találat; az alapsorok közül ALPOZITIV miatt kimarad 0
ZÖLD M4b álnegatívok: mind a 16 álnegatív és 5 megtalált jelezve az alap-adaton
ZÖLD M10 számláló-szabály-nem-lista: 93 új szövegszó a számlálóban, egyik sem ismert hely vagy saját találat
PIROS M4c saját-adat: 783 hiba — Anák-fiakat → Anák-fiakat (… → anák-fi): a számláló a munkafa adatán jelzi, de nincs a nyitott.tsv-ben || Avveusokat → Avveusokat (… → avveus): a számláló a munkafa adatán jelzi, de nincs a nyitott.tsv-ben || Bosszút → bosszút (… → bosszú): a számláló a munkafa adatán jelzi, de nincs a nyitott.tsv-ben || Béth-Réhóbbelieket → Béth-Réhóbbelieket (… → béth-réhóbbeli): a számláló a munkafa adatán jelzi, de nincs a nyitott.tsv-ben || Béth-Seántól → Béth-Seántól: a számláló a munkafa adatán jelzi, de nincs a nyitott.tsv-ben || Bízzatok → bízzatok (… → bíz): a számláló a munkafa adatán jelzi, de nincs a nyitott.tsv-ben || Czirénebeliekének → Czirénebeliekének: a számláló a munkafa adatán jelzi, de nincs a nyitott.tsv-ben || Derekaitokat → derekaitokat (… → derekait): a számláló a munkafa adatán jelzi, de nincs a nyitott.tsv-ben || Doktoroknak → doktoroknak: a számláló a munkafa adatán jelzi, de nincs a nyitott.tsv-ben || Elhozták → elhoz: a számláló a munkafa adatán jelzi, de nincs a nyitott.tsv-ben || Elszáradt → elszáradt (… → elszárad): a számláló a munkafa adatán jelzi, de nincs a nyitott.tsv-ben || Emlékezzetek → emlékezzetek (… → emlékez): a számláló a munkafa adatán jelzi, de nincs a nyitott.tsv-ben || Gessureusokat → Gessureusokat (… → gessureus): a számláló a munkafa adatán jelzi, de nincs a nyitott.tsv-ben || Gúnyolódnak → gúnyolódnak: a számláló a munkafa adatán jelzi, de nincs a nyitott.tsv-ben || Hittheusokat → Hittheusokat (… → hittheus): a számláló a munkafa adatán jelzi, de nincs a nyitott.tsv-ben || Hozták → hoz: a számláló a munkafa adatán jelzi, de nincs a nyitott.tsv-ben || Hálákat → hálákat (… → hála): a számláló a munkafa adatán jelzi, de nincs a nyitott.tsv-ben || Hálókat → hálók (… → háló): a számláló a munkafa adatán jelzi, de nincs a nyitott.tsv-ben || Hívságot → hívságot (… → hívság): a számláló a munkafa adatán jelzi, de nincs a nyitott.tsv-ben || Igyekezzetek → igyekezzetek (… → igyekez): a számláló a munkafa adatán jelzi, de nincs a nyitott.tsv-ben … (teljes: C:\Users\bases\AppData\Local\Packages\openai.codex_2p2nqsd0c76g0\AC\#!sandbox.{5ce0efc8-24f0-4593-aa08-50d11cf9c64a}\Temp\ku16_merce_29zohmyn\M4c.txt)
ZÖLD M4d motívumszavak: alapmód (motívumszavak): 0
ZÖLD M6 nyitott-lista: 801 nyitott sor (ALPOZITIV=13, NYELVI_DONTES=68, TO_NEM_IGAZOLHATO=720)
ZÖLD M9 nincs-szóra-írt-kivétel: 404 új szövegszó a hibrid.py-ban, egyik sem változott ragozott alak; nincs új KIVETEL-kulcs
ZÖLD M8 pontosság: arany (4. minta) 98/113 (alap 84); 100 mérőszám egyike sem romlott
ZÖLD M7 tesztek: alapteszt/hibrid: 109 teszt; alapteszt/szamlalo: 67 teszt; munkafa/gerinc: 104 teszt; munkafa/hibrid: 115 teszt; munkafa/szamlalo: 69 teszt (2 symlink-teszt WinError 1314 környezeti bukása elnézve)
NYITOTT LISTA okonként: ALPOZITIV=13, NYELVI_DONTES=68, TO_NEM_IGAZOLHATO=720
AZ 1004-BŐL: javult 219 (21.8%), megnevezett 717 (71.4%), egyik sem 68
NYITOTT: 68
ÖSSZEGZÉS: PIROS: M3, M4c | 125 s | teljes listák: C:\Users\bases\AppData\Local\Packages\openai.codex_2p2nqsd0c76g0\AC\#!sandbox.{5ce0efc8-24f0-4593-aa08-50d11cf9c64a}\Temp\ku16_merce_29zohmyn | ts=2026-12-29T19:22Z
```
`scope=utolsó teljes mérce, tábla és tesztek | forras=python D:/Claude/Bible-Study/ku16-merce/merce.py | ts=2026-12-29T19:25Z`

**Megállás:** az öt javítómenet határán (125, 460, a túl tág 1118 soros próbából szűkített 1106, 1114, majd 1384 változott sor). Az utolsó teljes mérce kilépési kódja 1. Az M3 száma 1004 → 853 → 68; a saját adat 1584 jelzéséből 801 szerepel a minősített nyitott listán, 783 a függő listán. Az M4b 16/16, a független CK arany 98/113 (alap 84/113), a 100 pontossági cella nem romlott. A tesztlétszám 109 → 115, 67 → 69 és 104 → 104; a két WinError 1314 symlink-teszt környezeti hiba, nem új bukás.

`scope=öt javítómenet, teljes saját tábla, 16 ismert hely, 4. aranyminta, három tesztcsomag | forras=generátor, merce.py utolsó teljes futás, változásnapló, nyitott és függő lista | ts=2026-12-29T19:22Z`

## 6. Amit nem tudtam eldönteni
RÉSZLEGES: DT130 (3) kifejezetten a ragos személyes névmásra szól; a személyragos névutó (körülöttök, előttem stb.) lemma a névutó vagy a személyt jelölő névmás?
RÉSZLEGES: az önállósult határozószók, a középfokú -abban/-ebben, illetve a komitatív -stól/-stől címszóhatára; az esetragos és a lexikalizálódott olvasat elkülönítése.
RÉSZLEGES: tőváltó/birtokos alakok (elei-, belsej-, seprej-) és összetett névmások (mindnyáj-, magáéi-, övéi-, személyjelezett számnév). Azonos írásmódú, eltérő jelentésű alakra a formai tőtanú nem elég.
RÉSZLEGES: az új végződésdetektor még sok névszó/ige ütközést és többesjel-tőhatárt jelez. Nem készült el minden formai jelölt versbeli jelentésének kézi ellenőrzése, és nem minden egyértelműen javítható alakhoz született biztonságos szabály; ezért a KULSO_KU16_fuggo.tsv nem a mérce által elfogadott nyitott lista.
A ritka, önálló lexikonalak és két külön ragozott tanú nélküli tövek jelölése a keresett paradigmákból származik; nem állítja, hogy más nyelvtörténeti forrásból nem volna igazolható. A kézi 60+60+60-as mintát nem minősítettem véglegesen; a gazdának ezt ellenőriznie kell. A szabályok és a számláló túl tág családjainak további szűkítése szükséges.
A feladatfájlban kért pontos gpt-6.1-sol modell helyett a futási környezet GPT-6.2-t azonosít; pontos variáns nem látható. Alágens nem futott. Nem történt push, PR, merge, ágváltás, commit; a mérce és a tiltott adatfájlok nem módosultak.
