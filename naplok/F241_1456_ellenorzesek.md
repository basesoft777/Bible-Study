# F241 — a #1456 független ellenőrzései (2026-12-23)

## Független ellenőrzés — 1. ellenőrzés

ELTÉRÉS: 9 tétel

Tárgy: PR #1456 (F241-KI23.9, KI23.9 a F241 briefjében) | tartomány: `7a1c4363ee86f4a66ffc40a909b4c0e58560a675..78ddbfae264fe60f343a104ea741264fba5cc699` | szint: teljes | ts=2026-12-23

**Hibás adat ma nem jutott be a talált réseken:** a PR nem ír adatot, a jegyzék `bajt`/`sha1` mezője `-`, és a célág (49b52832d) mai naplójában egyetlen, a kapun átmenő sor sem használja ki az 1., 3. és 5. rést (mérés lent). A rések a rögzítés (a hash kitöltése) pillanatában számítanak: utána új `ATEMELT` sor nem jöhet be, tehát addig ez az egyetlen szűrő.

**Módszer.** Ideiglenes `git clone -s` másolatok a scratchpadben: PR-fej; bázis; célág + PR összefésülve, kitöltött jegyzékkel. A munkafa és a git-állapota változatlan (`git status --short` üres, HEAD 78ddbfae2). Lapgen nem futott.

## Eltérések, súlyosság szerint

| # | lelet | bejuthat-e hibás adat | fájl:sor | reprodukálás | súly |
|---|---|---|---|---|---|
| 1 | **`kiesesjel`: a szám és a szó összeolvadhat.** `csak_jelet_ir` a teljes szövegből törli a szóközt és a vesszőt, nem csak a jel mellől; az osztályra az `idegen_valtozas` eredménye nem számít. | **igen** | `eszkozok/beolvaszto/atemelt.py` `csak_jelet_ir`; `beolvaszt.py` `atemelt_itelet` (`osztaly == KIESESJEL or …`) | `csak_jelet_ir('Gen 1:1, 12','Gen 1:112 […]')`, `('1:2,3','1:23 […]')`, `('ab cd','abcd […]')` mind True. Teljes próbarepóban `5:6 Gen Arabic` → `5:6GenArabic […]`: `utomeres` kód 0. A célág naplójában számváltozás: 0 sor. | magas |
| 2 | **A tiltólista megkerülhető.** (a) Ha a lista sora környezettel áll, és a szomszéd szót egy másik élő sor is átírta, a tiltott csere nem látszik. (b) Láncolt csere (A→X, majd X→B) nem látszik. A README épp a környezetes sort írja elő, ha a csere máshol jogos. | **igen** | `beolvaszt.py:1929` `tilto_talalatok`; `atemelt.py` `azonos_csere` | (a) `מנים`→`פנים` és `end`→`end […]`, a listán `מנים end`→`מנים end […]`: kód 0; változatlan szomszéddal (kontroll) kód 1. (b) `מנים`→`יום`→`פנים`: kód 0. A célágon külön kereséssel nem találtam elszalasztott tiltott cserét (4 gyanús hely, mind más eredetű csere). | magas |
| 3 | **A megtartott osztály többet változtathat, mint amit a README ígér** („magában, ha a csere mást nem változtat”). Nem veszi észre: pontozás és sín/szín pont, írásjel és zárójel, versrész-betű (`5:6a`→`5:6b`), kötőjel (`5:6-8`→`5:6, 8`), alef elhagyása és mém→pé bármely osztálynál, torz átírás helyén tetszőleges szó (`Sh®°ôl`→`Gehenna`), `egyeb` taggal bármely héber szó. | **igen** | `atemelt.py` `idegen_valtozas` | Mind a felsorolt pár `[]`-t ad. A célágon: írásjelet változtat 97 sor, mém→pé nem `mem_pe` osztályban 414 (a megnézett minták jó javítások), versrész-betű 0. | közepes–magas |
| 4 | **Az igazolt csere mellett elem veszhet el.** `igazolas_hianya` a törlést csak akkor tiltja, ha ugyanabból a fajtából nincs új elem. | **igen** | `atemelt.py` `igazolas_hianya` (`not elem and …`) | `igazolas_hianya('5:6; 7:9','7:8',[('a.json','Ex 7:8')])` → None: az 5:6 nyomtalanul eltűnik. | közepes |
| 5 | **Visszavonás után a `belso_fejek` rossz helyre mutat, zöld kapuval.** A pozíciót csak a `metaadat` sor lejátszásakor nézi; utána új `metaadat` sor nem írható, tehát javítani sem lehet. | **igen** (szerkezeti mező; 4 cella érintett a KI23.9-ben) | `beolvaszt.py` `potlo_lep`, `atemelt.py` `metaadat_baj` | `gamma`→`gammaxx` + `metaadat`, majd `visszavon --ir`: a mező `16\|qal`, a `qal` valódi helye 14, `utomeres` kód 0. | közepes |
| 6 | **A D79 kivételeit a kapu maga nem ismeri, csak a tiltólistán át** (részletesen: 6. kérdés). Áthelyezett jelnél és a magyar oldalon semmi nem jelez. | **igen** | `atemelt.py` `csak_jelet_ir`; `elutasitott_cserek.tsv` | Tiltott `Arabic`→`Arabic […]` mellett a `,`→`[…],` (eredmény: `Arabic[…],`) és az `Arabic`→`[…] Arabic` kód 0. | közepes |
| 7 | **A tiltólista gyengíti a minőségőrt.** `naplo_olvas` minden `tabla`+`kulcs` oszlopos `.tsv`-t naplónak vesz a `naplok/BEOLVASZTAS/` alatt; a listán álló cella naplózatlan átírása így M2 szerint „naplózott”. | nem (az `utomeres` visszajátszása bájtra összevet), de egy védelmi réteg kiesik | `eszkozok/minoseg/minoseg.py` `naplo_olvas`; `atemelt.TILTO` helye | naplózatlan `beta`→`ROSSZ`: lista nélkül `M2: HIBA (1)`, listával `M2: OK` | közepes |
| 8 | **A `minta` parancs nem kapja meg az átemelt kivételt**, az `ellenoriz` igen, ezért a „nem dönthető” halmazuk eltérhet, és az M4 a frissen sorsolt mintát elutasíthatja. | nem (a menet akad el) | `minoseg.py` `minta_parancs`: `szorend_ellenoriz(valtozasok, macula_versparok(gy))` | kódolvasás, és az M5-próba: ugyanaz a sor kivétel nélkül HIBA, kivétellel „nem dönthető”; végponttól végpontig nem futtattam | közepes |
| 9 | **A README állítása az `ellentmondas.tsv`-ről pontatlan**: „a benne álló sorokat a vers igazolja, ezért jogosan élnek”. 40-ből 8 már nem él, hanem tiltólistán áll; az `azon` oszlop régi számozású. | nem | `eszkozok/beolvaszto/README.md` „Tiltólista-kapu” | 7. kérdés | alacsony |

## Válasz a kérdésekre

**1. Kijátszható-e a kapu?** Bukik (a PR tesztjei és saját próba szerint): ismeretlen vagy hamis osztálycímke, más lánc naplója, átírt napló vagy lenyomat, hiányzó, üres vagy átírt tiltólista, más azonosító, bővebb környezet, legfeljebb négy szomszédos sorra bontás, és vissza nem játszható naplóban álló tiltott csere (ott csak a sor saját tartalma számít). Átmegy: 1–6. lelet. Megjegyzés: a jegyzék újrarögzítését (`lenyomat` + a sor átírása) gép nem tiltja; ezt csak a PR-ellenőrzés fogja meg.

**2. `kiesesjel`.** Szót, könyvnevet, héber betűt vagy más írásjelet törölni, cserélni nem enged. Szóközt és vesszőt viszont bárhonnan elhagyhat, és ez tartalmat ronthat: 1. lelet. A célágon a vessző 84 élő sorban marad el; a megnézettek a kiesett szó üres helyén álló vesszők. Javaslat: a `szamok` és a `szavak` egyezése is feltétel legyen (a `szamok` feltétellel a mai osztályteszt zöld marad), és csak a jel melletti vessző vagy szóköz tűnhessen el.

**3. Más lánc, #1450.** Engedést nem találtam. A `sece` (114 csere), a `sece_itelet` (40) és a `versszam` lánc `utomeres` kimenete a bázis- és a PR-kóddal bájtra azonos (a `versszam` mindkettővel 926 hibát ad, `tanu_ismeretlen: KJV_STRONGS`: nem e PR okozza). A `maqqef_rafe` a régi `maqqef_javit`-tal az élő adat 66 621 cellájából mindben egyezik (5019 változik), 300 000 véletlen szövegen is 0 az eltérés. A `seol_atiras` a táblához kötött, félbevágott szerkesztést egyik sem fogad el.

**4. M5.** Csak a rögzített napló érvényes sorának helyén álló szópárra enged. Ha a Macula a régi rendet igazolja, az újat nem, a sor „nem dönthető” lesz, és kötelezően a vak mintába kerül: nem vész el, de már nem HIBA. Ami gyengít: 7. és 8. lelet.

**5. Tesztek.** 91 beolvasztó-teszt: 90 zöld a másolatban; a `test_q2_regi_lista_valtozatlan` ott a kihagyott `naplok/THAYER_DONTESEK/` miatt bukott, a valódi munkafán zöld. `teszt_minoseg.py`: MIND OK (75 mp); `teszt_adatvedelem_tesztek.py`: OK. Mutációs próba: 16 kapu- és szabályrontásból 15-öt fogtak (kontroll a mutálatlan kóddal: 8/8 zöld). A túlélő: a `maqqef_rafe` egymásba érő szakaszainak összevonása; az élő adaton nem okoz eltérést (0), csak véletlen szövegen (356/300 000). A minta (288 `geres_hely`, 500 `maqqef_rafe`) a `geres_hely` két ismert H4984-kivételét tartalmazza, és a szabály ágainak rontását fogja; a teljes tábla darabszámát (9251 hely) már nem méri. A `geres_hely` `vart` oszlopa a mai szabály kimenete, független tanúja csak a `javaslat` oszlop.
**CI:** az `ellenorzes` futás (51334770264) a fejen **kihagyva**, mert a PR draft; zöld CI-bizonyíték ma nincs. A tesztek a `feladatkovetes` feladatban futnak (`ellenorzes.yml:636–639`), amint a PR kész.

**6. A D79 két kivétele.** A kapu önmagában átengedi a hamis jelet (próba: `Arabic`→`Arabic […]` tiltólista nélkül kód 0). A védelem csak a tiltólista:
- A 4 ismert hamis jel (H2498 sz8, H5471 sz2, H5953 sz7, H7139 sz2) rajta van, egyik sem él.
- Mind az 52 angol kivétel a listán van. A magyar oldal 51 kivételéből egy sincs rajta: ott semmi nem jelezne.
- A „folyamatos szöveg” 59 gépi találatából 16 jel ma is él, tiltólista nélkül (H1826, H1992, H3426, H3541, H3557, H3594, H3832, H4984, H5130, H5234, H5373, H5414, H5749, H7136, H7363, H8130). Ez indokoltnak látszik: a Sefaria pár szóval arrébb mutatja a kiesett idegen szót, tehát volt kiesés. Kettőnél a jel helye kérdéses, szerkesztői nézést kér: **H3594** („Arabic and Pers. كيوان”: a szó a „Persian” után esett ki, a jel az „Arabic” után áll) és **H1992** (a szó a „(one form)” után).
- Jelzés tehát: angolul a pontos alakra van; áthelyezett jelre és magyarra nincs.

**7. A 40 ellentmondás.** Mind a 40-et megnéztem a TAHOT-tal és a mai szövegkörnyezettel (29 magyar, 11 angol). **Olyan élő csere, amelynek tiltottnak kellene lennie, nincs köztük.**
- 32 él. Ebből 16 szórend (H0068, H0996, H1004, H6202, H6256, H6823, H7686): az idézett vers az új sorrendet adja. 3 hivatkozás (H2518 Neh 8:4; H8034 1Móz 26:25, két nyelven): a szó az új versben áll, a régiben nem. 10 könyvnévcsere (H2174, H2365, H2572, H5511, H5871, H7084, H7597, H8121, H8275, H8559): ugyanígy. 3 mém–pé (H4480, `מֶּן`→`פֶּן`): a környezet „|| 31:24 פֶּן”, és 1Móz 31:24-ben פֶּן áll, a מִן nem; a csere jó, a Sefaria hibás.
- 8 már tiltólistán áll, nem él: H1909 (két sor, vak mintában rontott), H5046, H7230, H8045, H7819, H5826, H7243.
- A táblázat tehát mérés, de az `azon` oszlopa régi számozású, és a 8 sor miatt frissítendő.

## Próbafésülés a célággal (D83 2.)

`utomeres` a valódi naplón, kitöltött jegyzékkel: **kód 1, 384 hiba** (377 tanúkapu, 7 tiltólista). Ez nem a PR hibája, hanem teendő a KI23.9 ágán, mielőtt a kapu zöld lehet:
- 170 `kiesesjel` sor mást is változtat (idegen szót ír be, pé/mém vagy szórend is van benne, vagy a magyarban jelet vesz ki);
- 118 `B78`, 33 `hivatkozas` (például `Psalm Gen`→`Psa`), 22 `egyeb`, 18 `szorend`, 13 `kotojel`, 3 `mem_pe` sorhoz hiányzik a saját igazolás;
- 7 tiltólista-találat: H2063 sz20, H3384 sz8, H6137 sz2, H9004 sz5, H9000 sz18, H4480 teljes, H2450 teljes. Legalább az első négynél valószínű, hogy a lista környezet nélküli sora a cella egy másik, jogos helyére illik; ezekhez környezet kell a listán, és épp ott él a 2. lelet.

## Ellenőrzési táblázat

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 0. modell | OK | `.claude/agents/fuggetlen-ellenor.md:5` | kért: opus; tényleges: claude-opus-5-6. A 8 commit lábléce Claude Opus 5.6; a diff `modell` mezőt nem ír |
| D76 | ELTÉRÉS | `atemelt.py` | az osztályok a döntés szerintiek; a tartalmi szűrés hiányos: 3., 4. lelet |
| D79 | ELTÉRÉS | `atemelt.py`, `beolvaszt.py` | 1., 6. lelet |
| D56 / D62 (két tanú, mért tanú) | OK | `beolvaszt.py` `tanu_itelet` | nem `ATEMELT` sorra változatlan; a három másik lánc kimenete azonos |
| D59 (alaki szabály) | OK | `alaki_szabalyok.py` | ekvivalencia: 0 eltérés 66 621 cellán |
| D83 2. | OK, megjegyzéssel | – | a próbafésülés lefutott, és ma piros (384) |
| KI23.9, `dontes_elokeszites.md` 5. szakasz, 1–5. pont | OK | `beolvaszt.py`, `atemelt.py` | séma-, metaadat-, hash-engedély, zárt osztály, két alaki szabály megvan; a hash még nincs rögzítve |
| code-review (medium) | lefutott | – | 9 lelet; 8-at saját futtatással, a `minta`-leletet kódolvasással igazoltam |
| A1 | OK | README | a számok mellett `scope` áll |
| A2 | OK | – | a diff nyitott tételt nem érint |
| A3–A5 | nem érintett | – | nincs motívum-, próza- vagy tanító-tartalom a diffben |
| A6 | NEM ELLENŐRIZHETŐ | – | nincs befejezett E-futás a fejre |
| CI | NEM ELLENŐRIZHETŐ | `ellenorzes.yml:545` | `gh run list`: `ellenorzes` = skipped (draft). A `futtat.py`-t nem futtattam, mert a hívó a CI-t magához vette |
| L1. kiszűrt/törölt sorok | OK | – | adatsor nem törlődött; tesztből egy élő-adatos teszt lett rögzített mintás |
| L2. kulcstartomány | nem érintett | – | nincs adatváltozás |
| L3. „nulla-diff” hatóköre | OK | `beolvaszt.py` `sema_nezet` | az összevetés kihagyja az `eredet` oszlop tartalmát és a `#` fejsorokat; ezt az `utomeres` kiírja, a README leírja |
| L4. adattáblák Δ | OK | – | `git diff --numstat … -- adat konkordancia lexikon`: 0 fájl, minden tábla Δ = 0 |
| L5. ⛔ pontok | OK | – | 11 fájl, mind `eszkozok/` alatt; adat, jegyzékhash és lap nem íródott |

Sorrend javításra: 1., 2., 3., 4., 6., 5., majd 7–9. A D83 2. pontja szerint a második kör feltétele, hogy hibás adat juthasson be teszt nélkül: az 1–6. lelet ilyen.

## Független ellenőrzés — 2. ellenőrzés

ELTÉRÉS: 5 tétel

Tárgy: PR #1456 (F241-KI23.9), 2. kör | tartomány: `78ddbfae2..b512d53b1c3011f4a1e7ba70742063826ae2561d`, a behozott main nélkül (vizsgálva: 6ff83a73e, dae8495e5, b512d53b1) | szint: teljes | ts=2026-12-23
Modell: kért opus, tényleges claude-opus-5-6.

**Hibás adat ma nem jutott be az új réseken:** a célág (49b52832d) mai naplójában az 1. és a 2. tételt egyetlen élő, átmenő sor sem használja ki (mérés lent). A rögzítés (a jegyzék hash-e) még nyitott, ezért az 1., 2. és 4. tétel előtte javítandó.

**CI:** az `ellenorzes` futás (51351287595) a fejen **zöld**, minden feladata sikeres; benne az adatvédelmi lépés: 94 beolvasztó-teszt, 0 hiba; `teszt_minoseg.py` MIND OK. A munkafa érintetlen. Helyben a `teszt_minoseg.py` is zöld; a beolvasztó teljes helyi futását nem vártam meg, ott a CI a bizonyíték.

## Eltérések

| # | lelet | bejuthat-e hibás adat | fájl | reprodukálás (teljes próbarepó, `utomeres`) | súly |
|---|---|---|---|---|---|
| 1 | **A törlés idézete rossz helyet is igazolhat** (3. kérdés). `_torles_az_idezetben` (a) az új alak **bármelyik** cellabeli előfordulásának szomszédait elfogadja, nem a csere helyéét; (b) szóköz nélkül, szóhatár nélkül hasonlít. | **igen** | `eszkozok/beolvaszto/atemelt.py` `_torles_az_idezetben`; hívója: `beolvaszt.py` `atemelt_itelet` (a sor `pozicio` mezőjét nem adja át) | (a) `Arabic 7:8 vege tobb Hos 5:6; 7:9 Amos` → `… Hos 7:8 Amos`, idézet `Arabic 7:8 vege`: kód 0, az **5:6 eltűnt**. Könyvnévvel: `Gen Ex 7:9 vege, Lev Ex 7:8 vege` → a **Gen eltűnt**, kód 0. (b) `Gen 1 5:6; 7:9 vege` → `Gen 1 7:8 vege`, idézet `Gen 17:8 vege`: kód 0; `… 12:1` a `12:15`-re illik: kód 0. | magas |
| 2 | **A tartomány-kötőjel a csere szélén nem látszik.** A `versreszek` csak a csere saját szövegét nézi, a `szel_baj` pedig a versrészt nem. | **igen** | `atemelt.py` `szel_baj` | `Ex 5:6-8`: a `-` → `, ` csere kód 0 (`5:6, 8`); visszafelé `5:6, 8` → `5:6-8` is kód 0 | közepes |
| 3 | **Más lánc `belso_fejek`-es szakaszban elakad.** A pozíciókövetés csak a `bdb_pr` láncé. Más lánc írása átmegy, a pozíció elcsúszik, az `utomeres` piros, és a láncnak nincs megengedett sora a javításra. | nem (a kapu piros), de a beírás maga nem áll meg | `beolvaszt.py` `fej_lep` (a lánc feltétele) | `l1` lánc `ALAKI::maqqef_rafe` cseréje a fej előtt: írás kód 0, `belso_fejek` 24, a `qal` helye 23, `utomeres` kód 1. 47 cellában nem üres a mező; a KI23.5 és a KI23.7 ír majd BDB-szakaszt. | közepes |
| 4 | **A D79 magyar oldala továbbra is védtelen.** A tiltólista 413 fordítássorából egyben sincs „[…]”, a magyar kivétel pedig 51. | **igen** | `elutasitott_cserek.tsv` (KI23.9 ága, nem e PR fájlja) | az 1. kör mérése; a célág feje azóta nem változott | közepes |
| 5 | **Tiltott csere egymás melletti eltolódásnál kimarad.** Ha `A B` → `B C`, a tiltott `A`→`B` nem látszik. | elvben igen; végponttól végpontig nem próbáltam | `atemelt.py` `_elvegzi`, `_ablak` | `tilto_el(Gen→Ex, 'x Gen Ex y', 'x Ex Lev y')` → `[]` | alacsony |

**Javaslat az 1-hez:** a sor `pozicio`-jából számolt egyetlen helyet nézze, és szó- és számhatárral, egységenként hasonlítson (az `_egysegek` erre kész). A 2-höz: a `szel_baj` listájába a `versreszek` is.

## 1. A kilenc korábbi lelet

| lelet | állapot | bizonyíték |
|---|---|---|
| 1. `kiesesjel` összeolvadás | **lezárva** | mind a 7 összeolvasztó próba False; `5:6GenArabic […]`: kód 1. Csak a jel melletti vessző vagy szóköz tűnhet el (`5:6, 8` → `5:6 […] 8`) |
| 2. tiltólista megkerülése | **lezárva**, maradék: 5. tétel | átírt szomszéd: kód 1; láncolt csere: kód 1; 10 szélső esetből 8 a várt. A 9.: a szomszéd szó túloldalára tett jel is találat, ez a README szerint szándékos |
| 3. megtartott osztály | **lezárva**, maradék: 2. tétel | versrész-betű, tartomány, alef, `Gehenna`, tetszőleges héber szó: mind igazolást kér. Írásjel és pontozás továbbra sem bukik, de az `utomeres` név szerint kiírja (207, ill. 54 sor); mém→pé bármely osztálynál megengedett, a README kimondja |
| 4. eltűnő elem | **nyitott** az új úton: 1. tétel | az eredeti próba (`5:6; 7:9` → `7:8`, `Ex 7:8`) már bukik |
| 5. `belso_fejek` visszavonáskor | **lezárva** a `bdb_pr` láncra; más láncra: 3. tétel | `test_za13` zöld a CI-ben; a végső szövegen is mér |
| 6. D79 | **részben** | áthelyezett jel (`Arabic[…],`, `[…] Arabic`): kód 1; magyar oldal: 4. tétel |
| 7. M2 és a tiltólista | **lezárva** | naplózatlan átírás listával is `M2: HIBA (1)` |
| 8. `minta` és `ellenoriz` | **lezárva** | `minta_parancs` megkapja a kivételt; AT6 zöld |
| 9. README, `ellentmondas.tsv` | **lezárva** | 32 él, 8 tiltólistás; egyezik a saját számommal |

## 2. A tiltólista-kapu hatóköre (b512d53b1)

**Nem marad ki tábla vagy lánc, amíg a `bdb_pr` napló a fában van.** A tiltólista két táblára szól (108 sor `adat/bdb_szakaszok.tsv`, 413 sor `adat/forditasok.tsv`), és a `bdb_pr` napló mindkettőt fedi. A CI minden naplóra külön futtat `utomeres`-t, így a `bdb_pr` mérése a mai végső táblán bármelyik lánc tiltott cseréjét elkapja. Más lánc saját mérése a tábláira ugyanígy szól, és új cserénél a beírás is megáll (`test_za11`: a tiltott csere második felét író `l1` kód 2). Ami a szűkítéssel elveszett: csak az, hogy egy BDB-t nem író lánc külön futtatott mérése is jelezze a BDB hibáját.

## 3. A törlés-igazolás

Téves eltűnés lehetséges: 1. tétel. A célágon ma 52 sor jut el ehhez az ellenőrzéshez, és **egy sem megy át rajta**, tehát most nem ront. Viszont a bukó hivatkozás-sorokat (például `Psalm Gen` → `Psa`) épp így fogják igazolni, ezért a rés a következő lépésben válna élessé.

## 4. Új rés vagy hamis bukás más láncban

- `sece`, `sece_itelet`, `versszam`: az `utomeres` kimenete bájtra azonos a bázis kódjáéval (a `versszam` mindkettőnél piros, `tanu_ismeretlen: KJV_STRONGS`).
- Ma egyetlen `belso_fejek` sem mutat rossz helyre (47-ből 0), ezért a végső mérés örökölt hibán nem buktat. Új elakadás: 3. tétel.
- Próbafésülés a célággal: kód 1, 421 hiba (414 tanúkapu, 7 tiltólista; az 1. körben 377 és 7). A többlet a szigorításból jön, és a KI23.9 ágának teendője. A tartomány-kötőjel rését kihasználó élő sor: 0.

Sorrend: 1., 2. a rögzítés előtt e PR-ben; 4. a KI23.9 ágán, szintén a rögzítés előtt; 3. a KI23.5 és a KI23.7 előtt; 5. mérlegelhető.
