# Döntés a KI22.11 tizenöt kérdésére (`JELENTES.md` 9. pont)

A tartalmi pontokat a kapitány döntötte el (local_e099560d-534f-404c-b573-43abb746dd62, 2026-12-23), az ellenőri jelentés (`naplok/F241_1494_ellenorzes.md`) után. A 7. a szerkesztőnek fenntartott és eldöntetlen; a 8. (b) részét a szerkesztő eldöntötte (F241-D86).

**Mért lelet:** a 15 kérdésből 4 technikai (eldöntve), 9 tartalmi (a kapitány eldöntötte), 2 fenntartott (a szerkesztőé: a 7. nyitott, a 8. (b) eldöntött). Adattábla egyik pontban sem változott.

`scope=az elszámolás minden sora a gyűjtőágon (ee70a28d4 behozva), a kihagyott-lista régi-hely szabályával | forras=eszkozok/elszamolas/elszamolas.py --jegyzek (a jegyzék ideiglenes másolata, a be nem sorolt új jelölt fájlok kizárva) --ki (a repón kívül) | ts=2026-12-23`

A mai állapot a gyűjtőág újramérése; zárójelben a `JELENTES.md` main-beli száma, ahol eltér. Összesen: 37 349 ítéletsor (37 378), bevitt 1051 (935), hiányzó 7843 (8027), kimaradt 28 455, maradék 0. A tárolt `sorok.tsv` és `osszesito.tsv` nem frissült.

| # | Kérdés röviden | Állapot |
|---|---|---|
| 1 | új motívumadat átnézése, motívum-jelöltdöntés | eldöntve (kapitány) |
| 2 | F172 illesztés-minta | eldöntve (kapitány) |
| 3 | `valószínű` BDB-sorok | eldöntve (kapitány) |
| 4 | ellentmondások | eldöntve (D56 terv) |
| 5 | pontcím és számláló-ítéletek mérő nélkül | eldöntve (kapitány) |
| 6 | a kihagyott BDB-sorok olvasata | eldöntve (kapitány) |
| 7 | a régi nevű helyi fájlok törlése | **fenntartott, nyitott** |
| 8 | a D62 olvasata | **fenntartott**; (b) eldöntve: D86 |
| 9 | mit jelent a „be nem vitt” | eldöntve (kapitány) |
| 10 | adatban bent, megjelenítés nem mért | eldöntve (kapitány) |
| 11 | a `regi` oszlop négy hibás könyve | technikai |
| 12 | a maqafos héber alak | technikai |
| 13 | a teszt CI-bekötése | technikai |
| 14 | nem létező versek | eldöntve (kapitány) |
| 15 | javaslat-oszlopos táblák | technikai |

## Fenntartott: a szerkesztőé

### 7. Törölhetők-e a helyi, régi nevű SECE-fájlok?
- **Ma:** a fő munkafában öt követetlen `KULSO_DEEPSEEK_SECE_*` fájl áll. A két ítélettábla sha1-összege azonos a repóban álló `KULSO_CODEX_SECE_elso_kez_*_itelet` párjáéval; a három `.md` csak az átnevezési megjegyzésben és a fájlnevekben tér el.
- **Javaslat:** törölhető mind az öt.
- **Indok:** minden tartalmuk a repóban van, a helyes néven; a régi név hibás szerzőt állít. Végleges törlés, ezért a szerkesztőé.

### 8. Jól olvassa-e az elszámolás a D62-t?
- **Ma:** 2691 sor a D62 szerint írható, ebből 2662 nincs bent: 2589 szórend, 44 igehely, 29 betűcsere.
- **(a), javaslat:** igen, a sor a vak mintáig is bevitelre való.
- **(b), eldöntve (a szerkesztő, F241-D86):** a 44 BDB-igehelyet egyenként kell átnézni; a D62 mintafeltételét csak ennél a 44-nél ez váltja; csak az igazolt sor írható be, a többi név szerint nyitva marad.
- **(c), javaslat:** a 20 + 9 betűcsere levezetése jó, de javasolt alak nélkül nem írható: előbb a KI23.5 előkészítése adja meg az alakot.
- **Indok:** a D62 1. pontja legalább 98%-ot kér, 4. pontja legalább 50 soros mintát. A 44 sornál a mért tévedés 1 a 31-ből (3,2%, kis próba), és 44 sorból 50-es minta nem vehető.

## Tartalmi: a kapitány döntése

### 1. Kell-e elszámolás az új motívumadat átnézésére és a jelöltdöntésekre?
- **Ma:** 13 tábla 237 sora és 12 tábla 1434 sora kizárva; változatlan.
- **Döntés:** elfogadva: nem kell elszámolás.
- **Indok:** nem hibajavítások. A jelöltdöntés útját az `adat/jeloltek.tsv` és az `ellenoriz.py` 2. szabálya („nincs közvetlen út”) méri. A 2. szabály csak az előfordulás → jelölt irányt nézi; a másik irányt az ellenőr megmérte, 251-ből 0 hiány.

### 2. Javítandó-e az F172 illesztés-minta?
- **Ma:** 12 tábla, 6833 sor. A fő ítélettáblában (`f172/itelet_par.tsv`) 1600 párból 72 hibás (4,5%).
- **Döntés:** elfogadva: mérés marad, a 72 sor a #173 (a Károli-párosítás javítása) bemenete, nem a KI23-é.
- **Indok:** véletlen minta: a 72 sor javítása a többi azonos fajtájú hibát nem érinti. A #173 új mérést végez a #172 módszerével. A 4,5% rétegzett minta (8 × 200 pár) aránya, nem a teljes állományé.

### 3. Jó-e, hogy a `valószínű` BDB-sor nem igazolt?
- **Ma:** 525 ilyen sor; 239 részben bent, 248 nincs teljesen bent, 38 más okból kimaradt.
- **Döntés:** elfogadva a be nem írt sorokra: maradnak a KU17.1-nél; amelyikre a KI23.5 két tanút vagy a D62 szerinti tanút talál, az ott íródik. A már részben bent lévő 239 sorra a D76 áll: a csoportjuk mintája dönti el, maradhatnak-e; a KI23.5 előkészítése név szerint listázza őket csoporttal.
- **Indok:** a D56 két tanút kér; a „valószínű” egy külső olvasó véleménye.

### 4. A KI23.5 dolga-e az ellentmondó sorok rendezése?
- **Ma:** 537 ellentmondó sor (a 6. pont szabálya előtt 530; a plusz 7 a három `tobbszor_all…` hely korábbi olvasata, amely most ellentmondásban áll a „nem hiba” sorral); 143 javítása már bent van (139 a magyar javítótáblában, 4 a BDB-forrásjavításban). Közte mind a 46 `gyanus_magyar` sor.
- **Döntés:** az elfogadott terv áll (`naplok/F241_EGYADAT_TERV_2026-12-22.md` 124. sor, D56): a gyanús magyar javításnál a nyers hely áll vissza, név szerint; a két tanú ellentmondásánál a mai adat marad, név szerint nyitva. A listát a KI23.5 készíti; a 49 (terv) és a 46 (tábla) eltérését ott kell tisztázni. A 394 be nem írt sorból 387 nyitott, KU17.1; a 7 a 6. pontban lezárt három helyé, nem írható be.
- **Indok:** a döntés már megvan az elfogadott tervben; a terv ára: ezeken a helyeken olyan hivatkozás maradhat, amelyet a Biblia nem igazol.

### 5. Kell-e pontcím-mérő, vagy kivétel a KI26.1-ben?
- **Ma:** 1461 sor (1451) nem mérhető; ebből 289 pontcím, 524 számláló-ítélet és 648 egyéb (a legtöbb, 230, a BDB-szabály mintája).
- **Döntés:** elfogadva: a pontcímnek legyen mérője, a KU18.1 előtt. A számláló-ítélet kapjon név szerinti, fájlonkénti kivételt a KI26.1-ben, indokkal; általános kivétel ne legyen. A 648 egyéb sor táblánként ugyanígy besorolandó.
- **Indok:** a pontcím-ítélet adatsorra mutat, tehát mérhető. A számláló-ítélet lapsorra mutat, amely minden generálásnál elcsúszik; ezt a számláló újrafuttatása méri.

### 6. Helyes-e a kihagyott BDB-sorok olvasata?
- **Ma:** a kihagyott-táblában 97 sor számít hibának: 88 `nem_all_a_magyarban` (62 részben bent, 26 nem mérhető) és 9 `nem_fej_vers_alak`. Nem hiba a 26 `regi_vers_MT_ben_helyes` sor és a 3 `tobbszor_all_a_szakaszban` sor (H3207 Jóel 4:3, H4261 Jóel 4:5, H8563 Hós 12:15).
- **Döntés:** a 88 és a 9 sorra elfogadva, hogy hiba. A három `tobbszor_all…` sor nem hiba, nem írható be: a régi vers a héber számozásban létezik, és a Strong-szó ott áll (`regi_hely_jo`, Macula). Az „akadály megszűnik” érv csak a 88 sorra áll (az egy adatba írásnál az angol szöveg közvetlenül javul); a 9 sor név szerint nyitott a KI23.5-ben.
- **Indok:** a 88 és a 9 sor oka az alkalmazás akadálya, nem a javítás cáfolata; a 3 sornál viszont a mai hivatkozás jó, a beírás elrontaná.
- `scope=a kihagyott-lista 138 sora | forras=konkordancia/Macula_heber_*.tsv (MT) a régi igehelyen és a Strong-számon | ts=2026-12-23`: a feltételt a `hiba` sorok közül pontosan a 3 `tobbszor_all…` teljesíti, további sor nem.

### 9. Mit jelentsen a KI26.1-ben a „be nem vitt”?
- **Ma:** 1671 `részben` sor (1787; a különbség a gyűjtőágon bekerült SECE-javítás). Javítótáblában 1008 áll, a többi 663 csak a rétegek egy részében jó.
- **Döntés:** elfogadva: a `részben` nem kész állapot: a cél a nyers adat javítása. Kivétel csak név szerint nyitva hagyott sor lehet.
- **Indok:** a D56 célja: „Ne ezernyi javitóréteget kelljen karban tartani”, és a KI26.1 mércéje a „javítótábla 0”.

### 10. Kell-e mérő az „adatban bent, megjelenítés nem mért” sorokra?
- **Ma:** 921 sor 16 táblában: 351 glossza-fordítás, 260 Károli-szóalak, 242 versmegfeleltetés, 68 homonim; három táblában 5-nél kevesebb sor van.
- **Döntés:** elfogadva, szűkebb állítással: a KI26.1 fogadja el az alfajt, a KI26.3-ban táblánként 5 véletlen sor nézendő a kész lapon vagy az olvasóban. A táblánkénti 5 sor csak az egész táblát érintő kötéshibát mutatja ki, hibaarányt nem mér; az 5-nél kevesebb soros táblánál minden sor nézendő.
- **Indok:** az adatban a javítás mérten bent van; csak az nincs mérve, hogy a cikk és az olvasó ezt mutatja-e. Négy láncra külön teljes mérő aránytalan.

### 14. Javítandó-e a nem létező versre mutató hivatkozás, és hol?
- **Ma:** 136 kulcs. Mind a 136 áll a BDB angol szakaszszövegében, 133 a magyarban is (nem áll: H5126 Józs 7:27, H7058 2Sám 12:40, H7138 Jer 19:43). Módszer: a szócikk bármely szakaszában az elszámoló `szakaszban` hivatkozás-felismerése (`adat/bdb_szakaszok.tsv`, `adat/bdb_szakasz_hu.tsv`); az ellenőr más, lazább fejezet:vers kereséssel 135-öt mért a magyarban. A két tanúlistában (`TANU_meres/igehely.tsv`, `KOZVETETT_TANU_meres/hiv_sorok.tsv`) egyik kulcs sincs, tehát javasolt helyes alakjuk nincs igazolva.
- **Döntés:** elfogadva: adathiba. A KI23.5 előkészítése vegye fel őket név szerint, és keressen tanút; amire nincs, a KU17.1-é. Találgatott vers nem írható be.
- **Indok:** ezeknél a hiba biztos (a vers nem létezik), csak a helyes alak hiányzik; a szócikk szövegében ma hibás hivatkozás áll.

## Technikai: eldöntve

### 11. A `regi` oszlop négy hibás könyve
- **Ma:** 4 sor (H1157, H1197, H1504, H3426): az `angol_alak` Lam, a `regi` Jób, Ézs vagy Eszt. Mind `vegyes` osztályú és nem beírható.
- **Válasz:** a KI23.5 az `angol_alak` oszloppal keressen. A táblát nem javítjuk: mérési napló, és egyik sor sem íródik be belőle.

### 12. Kell-e a mérőt a maqafos héber alakra javítani?
- **Ma:** a 165 szórend-sor egyike sem található a gyűjtőág BDB-szövegében, a `claude/f241-ki23-9-bdb` ág szövegében viszont 164 szó szerint ott áll.
- **Válasz:** nem kell. Az ok az adat (a kötőjel hibás jele), és a KI23.9 javítja; a merge után az elszámolást kell újrafuttatni. A kimaradó egy sort az újrafuttatás nevezi meg.

### 13. Ki köti be a tesztet a CI-be?
- **Ma:** nincs bekötve; az `eszkozok/adatvedelem_tesztek.py` fejléce ki is mondja, hogy szándékosan.
- **Válasz:** senki. A D83 1. pontja lezárta: a teszt a KI23.5 előtt és a KI26.3-ban fut, és ott buktat.

### 15. Bővüljön-e a jelölt-szabály a javaslat-oszlopos táblákra?
- **Ma:** 42 naplótábla, 3758 sor, amely a mai szabálynak nem jelölt (a négy javítótáblát a javítóréteg-mérés olvassa, nem ide tartozik). Ebből 1747 sor négy szójegyzék-tervezet.
- **Válasz:** a szabály nem bővül. A 42 tábla egyszeri kézi besorolást kap a KI26.3 előtti jegyzékfrissítésben, az F070 (298 sor), az F34 M0 (323 sor) és az öt LEKTOR-tábla (70 sor) elöl.
- **Indok:** a javaslat nem ítélet: a bővítés minden új tervezetnél jegyzékjavítást kérne, amit a D83 éppen megszüntetett.
