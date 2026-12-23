# Válaszjavaslat a KI22.11 tizenöt kérdésére (`JELENTES.md` 9. pont)

**Mért lelet:** a 15 kérdésből 4 technikai, 9 tartalmi (a kapitányé), 2 fenntartott (a szerkesztőé). A technikaiak közül kettő (12., 13.) munka nélkül lezárható. **A javaslat nem döntés:** a tartalmi és a fenntartott pontban semmi nem változott.

`scope=az elszámolás minden sora a gyűjtőágon (140f5d1f2) | forras=eszkozok/elszamolas/elszamolas.py --jegyzek (a jegyzék ideiglenes másolata, a be nem sorolt új jelölt fájlok kizárva) --ki (a repón kívül) | ts=2026-12-23`

A mai állapot a gyűjtőág újramérése; zárójelben a `JELENTES.md` main-beli száma, ahol eltér. Összesen: 37 349 ítéletsor (37 378), bevitt 1051 (935), hiányzó 7846 (8027), maradék 0. A tárolt `sorok.tsv` és `osszesito.tsv` nem frissült.

| # | Kérdés röviden | Ki dönt |
|---|---|---|
| 1 | új motívumadat átnézése, motívum-jelöltdöntés | tartalmi |
| 2 | F172 illesztés-minta | tartalmi |
| 3 | `valószínű` BDB-sorok | tartalmi |
| 4 | ellentmondások | tartalmi |
| 5 | pontcím és számláló-ítéletek mérő nélkül | tartalmi |
| 6 | a kihagyott BDB-sorok olvasata | tartalmi |
| 7 | a régi nevű helyi fájlok törlése | **fenntartott** |
| 8 | a D62 olvasata | **fenntartott** |
| 9 | mit jelent a „be nem vitt” | tartalmi |
| 10 | adatban bent, megjelenítés nem mért | tartalmi |
| 11 | a `regi` oszlop négy hibás könyve | technikai |
| 12 | a maqafos héber alak | technikai |
| 13 | a teszt CI-bekötése | technikai |
| 14 | nem létező versek | tartalmi |
| 15 | javaslat-oszlopos táblák | technikai |

## Fenntartott: a szerkesztőé

### 7. Törölhetők-e a helyi, régi nevű SECE-fájlok?
- **Ma:** a fő munkafában öt követetlen `KULSO_DEEPSEEK_SECE_*` fájl áll. A két ítélettábla sha1-összege azonos a repóban álló `KULSO_CODEX_SECE_elso_kez_*_itelet` párjáéval; a három `.md` csak az átnevezési megjegyzésben és a fájlnevekben tér el.
- **Javaslat:** törölhető mind az öt.
- **Indok:** minden tartalmuk a repóban van, a helyes néven; a régi név hibás szerzőt állít. Végleges törlés, ezért a szerkesztőé.

### 8. Jól olvassa-e az elszámolás a D62-t?
- **Ma:** 2691 sor a D62 szerint írható, ebből 2662 nincs bent: 2589 szórend, 44 igehely, 29 betűcsere.
- **Javaslat:** (a) igen, a sor a vak mintáig is bevitelre való. (b) A 44 igehely ne íródjon be mintára: mind a 44 egyenként nézendő, és csak az igazolt sor írható. (c) A 20 + 9 betűcsere levezetése jó, de javasolt alak nélkül nem írható: előbb a KI23.5 előkészítése adja meg az alakot.
- **Indok:** a D62 1. pontja legalább 98%-ot kér, 4. pontja legalább 50 soros mintát. A 44 sornál a mért tévedés 1 a 31-ből (3,2%, kis próba), és 44 sorból 50-es minta nem vehető. A teljes átnézés mindkét feltételt kiváltja, de ez a D62 feltételének módosítása, ezért a szerkesztőé.

## Tartalmi: a kapitányé

### 1. Kell-e elszámolás az új motívumadat átnézésére és a jelöltdöntésekre?
- **Ma:** 13 tábla 237 sora és 12 tábla 1434 sora kizárva; változatlan.
- **Javaslat:** nem kell.
- **Indok:** nem hibajavítások. A jelöltdöntés útját az `adat/jeloltek.tsv` és az `ellenoriz.py` 2. szabálya („nincs közvetlen út”) már méri; a második elszámolás ugyanazt mérné.

### 2. Javítandó-e az F172 illesztés-minta?
- **Ma:** 12 tábla, 6833 sor. A fő ítélettáblában (`f172/itelet_par.tsv`) 1600 párból 72 hibás (4,5%).
- **Javaslat:** maradjon mérés; a 72 sor a #173 (a Károli-párosítás javítása) bemenete legyen, ne a KI23-é.
- **Indok:** véletlen minta: a 72 sor javítása a többi azonos fajtájú hibát nem érinti. A #173 szabályt javít, és ugyanezzel a mintával mér.

### 3. Jó-e, hogy a `valószínű` BDB-sor nem igazolt?
- **Ma:** 525 ilyen sor; 239 részben bent, 248 nincs teljesen bent, 38 más okból kimaradt.
- **Javaslat:** igen, maradjon a KU17.1-nél. Amelyikre a KI23.5 két tanút vagy a D62 szerinti tanút talál, az ott íródik.
- **Indok:** a D56 két tanút kér; a „valószínű” egy külső olvasó véleménye.

### 4. A KI23.5 dolga-e az ellentmondó sorok rendezése?
- **Ma:** 530 ellentmondó sor; 143 javítása már bent van (139 a magyar javítótáblában, 4 a BDB-forrásjavításban). Közte mind a 46 `gyanus_magyar` sor.
- **Javaslat:** a már bent lévő 143 a KI23.5-é: soronként igazolás vagy visszaállítás. A többi 387 név szerint nyitott marad, és a KU17.1-é.
- **Indok:** a bent lévő, vitatott javítás a cikkben ma megjelenhet; a be nem írt ellentmondás nem ront adatot. A KI23.5 leírása ma 49 gyanús javítást nevez meg, a táblában 46 van: a kettő különbségét az előkészítésnek tisztáznia kell.

### 5. Kell-e pontcím-mérő, vagy kivétel a KI26.1-ben?
- **Ma:** 1461 sor (1451) nem mérhető; ebből 289 pontcím, 524 számláló-ítélet és 648 egyéb (a legtöbb, 230, a BDB-szabály mintája).
- **Javaslat:** a pontcímnek legyen mérője, a KU18.1 előtt. A számláló-ítélet kapjon név szerinti, fájlonkénti kivételt a KI26.1-ben, indokkal; általános kivétel ne legyen. A 648 egyéb sor táblánként ugyanígy besorolandó.
- **Indok:** a pontcím-ítélet adatsorra mutat, tehát mérhető. A számláló-ítélet lapsorra mutat, amely minden generálásnál elcsúszik; ezt a számláló újrafuttatása méri.

### 6. Helyes-e a kihagyott BDB-sorok olvasata?
- **Ma:** a kihagyott-táblában 100 sor hibának számít: 88 `nem_all_a_magyarban` (62 részben bent, 26 nem mérhető), 9 `nem_fej_vers_alak`, 3 `tobbszor_all_a_szakaszban`. A 26 `regi_vers_MT_ben_helyes` sor nem hiba.
- **Javaslat:** igen, helyes.
- **Indok:** mindhárom ok az alkalmazás akadálya, nem a javítás cáfolata. Az egy adatba írásnál az angol szöveg közvetlenül javul, így a „nem áll a magyarban” akadály megszűnik.

### 9. Mit jelentsen a KI26.1-ben a „be nem vitt”?
- **Ma:** 1671 `részben` sor (1787; a különbség a gyűjtőágon bekerült SECE-javítás). Javítótáblában 1008 áll, a többi 663 csak a rétegek egy részében jó.
- **Javaslat:** a `részben` nem kész állapot: a cél a nyers adat javítása. Kivétel csak név szerint nyitva hagyott sor lehet.
- **Indok:** a D56 célja: „Ne ezernyi javitóréteget kelljen karban tartani”, és a KI26.1 mércéje a „javítótábla 0”.

### 10. Kell-e mérő az „adatban bent, megjelenítés nem mért” sorokra?
- **Ma:** 921 sor: 351 glossza-fordítás, 260 Károli-szóalak, 242 versmegfeleltetés, 68 homonim.
- **Javaslat:** a KI26.1 fogadja el az alfajt, de a KI26.3-ban táblánként 5 véletlen sor nézendő a kész lapon vagy az olvasóban.
- **Indok:** az adatban a javítás mérten bent van; csak az nincs mérve, hogy a cikk és az olvasó ezt mutatja-e. Négy láncra külön teljes mérő aránytalan, a minta a kötés hibáját megmutatja.

### 14. Javítandó-e a nem létező versre mutató hivatkozás, és hol?
- **Ma:** 136 kulcs. Mind a 136 áll a BDB angol szakaszszövegében, 133 a magyarban is. A két tanúlistában (`TANU_meres/igehely.tsv`, `KOZVETETT_TANU_meres/hiv_sorok.tsv`) egyik sincs, tehát javasolt helyes alakjuk nincs igazolva.
- **Javaslat:** igen, adathiba. A KI23.5 előkészítése vegye fel őket név szerint, és keressen tanút; amire nincs, a KU17.1-é. Találgatott vers nem írható be.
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
