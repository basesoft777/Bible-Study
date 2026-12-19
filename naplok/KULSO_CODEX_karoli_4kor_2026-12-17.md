KÜLSŐ VÉLEMÉNY (Codex, programozás) | 1–3. lépés és a négy szakmai menet/felülvizsgálat: gpt-6.1-sol; forrás=a szakmai főmenet spawn_agent model paramétere + functions.list_agent_models elérhetőségi lista | 4. lépés vakbírálója: gpt-5.6-luna; forrás=spawn_agent model="gpt-5.6-luna", fork_turns="none" | a kifogások versszöveges felülvizsgálata: gpt-6.1-sol, ugyanazon szakmai főmenet | commit=2ce83781cb75d87420e1b38ba2afd8fa15aa4765 | ts=2026-12-17

# Károli-szótövező, 4. kör — végleges kódjavaslat és mérés

**A végső jelölt teljesítette a kapukat:** szótövezőtesztek **76/76**, számlálótesztek **53/53**, teljes számláló **2 026 → 1 381**, motívumszavak **0 → 0**, független pontosságmérés **81/113 → 82/113**. A 478 változott sorból nincs feloldatlan lehetséges romlás. A Luna-vakvizsgálat 57 helyes és 3 hibas ítéletéből a három kifogást a versszöveg alapján helyesre bíráltam felül; az eredeti ítéletek megmaradtak. A repó forrásait nem cseréltem le: a diffet az orkesztrátor viheti be független ellenőrzéssel.

## 1. Alapállapot

A HEAD forrásait repón kívüli másolaton használtam. A három megadott előzménydiffet sorrendben alkalmaztam, a korábbi v1 előzményváltozatok nélkül. A generátor 66 824 sort adott. A generátor és a tesztek összes adatfüggőségének pótlása utáni alapmérés:

| Mérés | Alapállapot | Végleges jelölt |
|---|---:|---:|
| `KAROLI-SZOTARI-ALAK --teljes` | 2 026 | 1 381 |
| Motívumszavak számlálója | 0 | 0 |
| Szótövezőtesztek | 43/43 | 76/76 |
| Számlálótesztek | 47/47 | 53/53 |
| `meres.py --fuggetlen`, minden sor | 81/113 | 82/113 |
| Ugyanez a K tábla nélkül | 61/93 | 62/93 |
| Ugyanez a fejlesztés közben látott alakok nélkül | 60/90 | 61/90 |

Az alapkapu teljesült. Az alap hibrid.py SHA256-ja egyezett az előző összesítőével: `85d189bcbd905d8ec6badac62db773225a5f8bc32030d6e6fe2f3678ce611aba`. Környezet: Python 3.14.7, Windows, simplemma nélkül; `PYTHONDONTWRITEBYTECODE=1`. Az új pontossági találat az `atyafiaival → atyafi` pár.

## 2. A számláló szűkítése

A szabály csak a szóvégi ragmintás ágat szűkíti; az -alom/-elem és a további tőváltó hibavizsgálat elsőbbségét megtartja. Kizárást korpuszbeli igei paradigma, több névszói toldalékos alak, már meglévő szótári kivétel/határozószó, illetve összetételi és mutató névmási határozószói szerkezet adhat. A névszói paradigma legalább három különböző tőbővülést és az inputhoz illeszkedő toldaléksort kíván meg; így például a `hozományban/hoz` nem kizárható. Ez heurisztikus igazolás, nem önálló szótár. Bemeneti alakokra írt soronkénti kivétellista nincs.

A korábbi **219 álpozitív sorból 201 kikerül**, 18 marad. A felismerési ágak: 152 igei paradigma, 31 névszói paradigma, 5 meglévő szótári alak és 13 határozószói szerkezet. A név szerinti lista a `KULSO_CODEX_karoli_4kor_2_kizart_2026-12-17.tsv`. A csak számlálószűkítést tartalmazó állapotban a teljes érték **2 026 → 1 815**. A végleges táblán szűkítés nélkül 1 592, szűkítéssel 1 381 találat adódik: a szabály összesen 211 találatot zár ki, ebből 201 a korábban címkézett álpozitív. A tíz további kizárásról nincs külön független nyelvi ítélet; ez a heurisztika további ellenőrizendő korlátja.

A HEAD és az első, második, harmadik diff utáni négy táblát újraépítettem. A javítási események száma 246 + 411 + 541 = **1 198**. Az új szűkítést minden javítás előtti alakpárra kipróbáltam: **0/1 198 elnyelt javítás**. A szóvégi ragmintára illeszkedő részhalmaz rendre 227, 41 és 541; ebből is 0 kizárás. A nem ragmintás korábbi hibákat a szűkítés nem érinti. A 201-es és az 1 198-as ellenpróbát a szűkítés pontosítása után megismételtem, az eredmények változatlanok.

Hat új számlálóteszt védi az igei/névszói paradigmát, a határozószói szerkezetet, a megmaradt igei ragot, a valódi névszói/névi ragot és az alak–tő kapcsolatot. A teljes készlet **53/53**.

## 3. A szótövező javítása

A -ban/-ben köznévi és tulajdonnévi, valamint a -val/-vel köznévi családok közös toldalékszabályt kaptak. A ritka tövek szójegyzéke 284 köznévi és 163 tulajdonnévi szótári tövet vesz át a korábbi családlista célalakjaiból; a bemeneti ragos alakot a szabály bontja, nem alakpáronkénti kivétel. Több lehetséges tőnél megmarad a korábbi elemzés. A korábbi valódi tövezés, K-tábla és kivétel védett; a puszta helyesírási normalizálás viszont már nem zárja ki a még ragos alak további vizsgálatát.

### Régi és mai hasonulás

A közös `_hasonult_nevszo_mag` kezeli a `nyny/lyly/tyty/gygy/szsz/zszs/cscs + al/el` régi teljes és az `nny/lly/tty/ggy/ssz/zzs/ccs + al/el` mai rövidített kettőzést. A tő egyszeres többjegyű betűre végződő jelöltjét csak megfelelő tőigazolással fogadja el. A formafelismerés és a lexikoni döntés külön lépés; a `golyvával` nem ilyen hasonulás. Az új teljeskettőzés-kezelés és az alternatív tőigazolás a kért -val/-vel családra korlátozódik.

A `KULSO_CODEX_karoli_4kor_hasonulas_korpusz_2026-12-17.tsv` az eredeti harmadik kör utáni tábla összes megfelelő szóvégét és a hiányokat tartalmazza. A darabszám szóalakot/írásmódot jelent, nem előfordulási gyakoriságot; a formai találat lehet lexikalizált vagy tőbeli kettőzéses is.

| Betű | Régi kettőzés és alakok száma | Mai kettőzés és alakok száma | Régi korpuszpélda |
|---|---|---|---|
| ny | nyny: 19 | nny: 7 | edénynyel |
| ly | lyly: 9 | lly: 4 | királylyal |
| ty | tyty: 0 | tty: 0 | nincs |
| gy | gygy: 5 | ggy: 0 | hegygyel |
| sz | szsz: 10 | ssz: 3 | fűrészszel |
| zs | zszs: 2 | zzs: 0 | paizszsal |
| cs | cscs: 6 | ccs: 0 | kalapácscsal |

Mind a hat jelenlévő régi betűpárra van korpuszalakos próba, és szabályosan képzett mai párja is tesztelt; ezek a mai tesztváltozatok nem mind korpuszadatok. A ty esetében a `kortytyal/korttyal` csak szintetikus morfológiai teszt, nem korpuszidézet. A `kőedénynyel/kőedénnyel` szintetikus regressziós pár most sikeres. A `gally`, `könny`, `hattyú`, `süllyed`, valamint a korábban változatlan `gallyal` próbája védi a valódi tőbeli kettőzést.

### Tőigazolás két másik ragozott alakból

Önálló kisbetűs tő vagy tőváltó-bejegyzés híján a többjegyű -val/-vel alak tőjelöltjét legalább **két másik, különböző, ismert névszói toldalékos szóalak** is igazolhatja. Az input maga és annak puszta helyesírási változata nem bizonyíték. Ugyanazon alak nagyobb gyakorisága nem két alak; az -i képzős melléknév sem számít ragozott alaknak. A végső tesztek ezt külön ellenőrzik. A pozitív lexikonos egységpróba neve kifejezetten `test_ket_mas_alak_igazol_szintetikus_lexikonban`; ott az adat szándékosan szintetikus.

A valódi korpuszban az **erkölcscsel → erkölcs** pár használja az alternatív igazolást: az önálló `erkölcs` nincs a KIS szótárban, de a kért tábla `alak` oszlopában **erkölcsnek és erkölcsöt** szerepel. Ez két másik ragozott alak; az `erkölcsi` képzett alak nem került a bizonyítékba. A teljes bizonyítéktábla: `KULSO_CODEX_karoli_4kor_masalak_bizonyitek_2026-12-17.tsv`.

A szabály az állandó `karoli_lexikon.tsv` szóalak-inventáriumából dolgozik. Ezt nem hallgatólagosan helyettesítettem a kért táblával: tételesen ellenőriztem, hogy a lexikon teljes alakhalmaza és a `karoli_szotari_alak.tsv` `alak` oszlopa pontosan azonos, **66 824/66 824**. A KIS ebből a kisbetűsen attesztált köznévi részhalmaz; minden tényleges bizonyító másalakot a kért tábla alakoszlopával is visszaellenőriztem. A generátor is ugyanezt a változatlan lexikont használja a bemeneti szóalakok felsorolására. A szabály nem olvassa vissza az új tábla lemmáit, ezért nincs újragenerálási körfüggés.

### Sorösszevetés és romlási kapu

A harmadik korábbi diff utáni alap **66 824 sorának mind a nyolc oszlopát** összevetettem a végső táblával. **478 sor változott**: mindegyikben a szotari_alak és a szotari_alak_mai, 318-ban a modszer és 307-ben a szabaly_forras; más oszlop nem változott.

| Változási család | Darab |
|---|---:|
| Köznévi/névszói -ban/-ben | 184 |
| Tulajdonnévi -ban/-ben | 147 |
| Köznévi/névszói -val/-vel | 147 |
| Összesen | 478 |

A névszói csoport néhány névmási/számnévi használatot is tartalmaz, például amelylyel és egygyel. A 478-ból 434 egyezik az előző családlista célalakjával, 17 korábbi és 27 új mellékjavítást pedig teljes versszöveggel ellenőriztem. A 17 sorhoz 27, a 27 új sorhoz 78 alak–vers hozzárendelés tartozik, döntéssel és indokkal. A korábbi önkényes „listán kívüli = romlás” besorolást nem használom: a minősítés szöveghely alapján történt. Az új szabály ideiglenes, nem kívánt `Abbá → ab` mellékhatása a szabály hatókörének szűkítésével megszűnt; a végső táblában `Abbá → abbá` maradt.

A végső sorlista: `KULSO_CODEX_karoli_4kor_3_vegso_valtozasok_2026-12-17.tsv`. A **feloldatlan lehetséges romlás 0/478 = 0%**. A vakvizsgálat három eredeti kifogását pusztán konzervatívan beszámítva is **3/478 = 0,63%**, 1% alatt adódna; mindhármat külön felülvizsgáltam. Ez konkrét változásminősítés, nem statisztikai felső hibakorlát.

Egyetlen családot sem hagytam ki teljesen. A szótövezőben 33 új teszt van: az első három családhoz 6–6, 1 forrásjelölés, 9 régi/mai hasonulási és ellenpéldás próba, valamint 5 másalak-igazolási próba. A korábbi 70 zöld teszt megmaradt; a korábban bukó cs-példa elvárása a felhasználó új utasítása szerint nyitott tételes, változatlan alak lett. A teljes eredmény **76/76**, a számlálóé **53/53**.

## Nem igazolható tövek

A formai jelölt igazolhatatlansága változatlan, nyitott tételt jelent, nem regressziót. A lista 11 korpuszbeli írásmódot és 1 szintetikus mai tesztalakot tartalmaz. A táblázat tőjelöltje nem mindenütt a valódi lemma: például a rosz/szély jelölt éppen a tőbeli kettőzés vagy lexikalizálódás miatt nem igazolt. Nem vágunk bizonyíték nélkül.

| Input | Formai tőjelölt | Más alakok száma | Versazonosító / hiány |
|---|---|---:|---|
| Roszszal | rosz | 0 | Zsolt 109:5 |
| gúzszsal | gúzs | 1 | Bír 16:7 |
| kalapácscsal | kalapács | 1 | Ézs 41:7 |
| mészszel | mész | 0 | 5Móz 27:2; 5Móz 27:4 |
| onikszszal | oniksz | 0 | Jób 28:16 |
| rosszal | rosz | 0 | 1Sám 24:18; 1Thessz 5:15 |
| roszszal | rosz | 0 | Józs 24:20; 1Sám 25:21; Zsolt 35:12; Zsolt 38:21; Jer 18:20 |
| szigonynyal | szigony | 0 | Jób 41:2; Jób 41:7 |
| széllyel | szély | 0 | 1Móz 44:28; Zsolt 58:8; Zsolt 77:18 |
| sörénynyel | sörény | 0 | Jób 39:22 |
| sülylyel | süly | 0 | 5Móz 28:27 |
| kalapáccsal | kalapács | 1 | nincs korpuszelőfordulás; szintetikus mai tesztalak |

A `kalapácscsal` mellett a teljes kért táblában csak **kalapácsnak** igazolható másik ragozott alakként: **1 < 2**. A mai `kalapáccsal` tesztalaknak nincs korpuszverse; ezt a listában külön jeleztem. A tételes másalakok, teljes versek és az elutasítás indoka a `KULSO_CODEX_karoli_4kor_nem_igazolhato_tovek_2026-12-17.tsv` fájlban áll.

## 4. Független vakellenőrzés

A kért **gpt-5.6-luna**, `fork_turns=none` alágens csak sorszámot, alakot és új szótári alakot kapott, valamint a három ítéleti kategóriát. Nem kapott családbesorolást, verset, előző ítéletet vagy mérési eredményt; eszközhasználatot nem kértem tőle. Az üzenetben a párok szerepeltek, fájlhoz vagy más munkatörténethez nem irányítottam.

A `random.Random(2026121704)` mintája: 50 arányosan kiválasztott javítás (19 névszói -ban/-ben, 15 tulajdonnévi -ban/-ben, 16 névszói -val/-vel), 0 külön romlási sor és 10 kizárt álpozitív. A sorokat összekevertem; a csoportkulcs külön maradt. Mind a 60 pár szerepel a `KULSO_CODEX_karoli_4kor_4_ellenorzes_2026-12-17.tsv` fájlban.

| Csoport | Luna: helyes | Luna: hibas | Luna: nem_eldontheto |
|---|---:|---:|---:|
| Névszói -ban/-ben | 19 | 0 | 0 |
| Tulajdonnévi -ban/-ben | 15 | 0 | 0 |
| Névszói -val/-vel | 13 | 3 | 0 |
| Kizárt álpozitív | 10 | 0 | 0 |
| Összesen | 57 | 3 | 0 |

A három eredeti kifogás és felülvizsgálat:

| Pár | Eredeti Luna-indok | Versszöveges felülvizsgálat |
|---|---|---|
| gyászszal → gyász | „A helyes alak: gyásszal” | Jel 18:7, „kínnal és gyászszal”: a gyász névszó ragos alakja, helyes lemma gyász. |
| gyolcscsal → gyolcs | „A helyes alak: gyolccsal” | Ez 16:10, „övezélek fehér gyolcscsal”: a gyolcs főnév ragos alakja, helyes lemma gyolcs. |
| grádicscsal → grádics | „A helyes alak: grádiccsal” | 2Kir 20:9–11, „tíz grádicscsal”: a grádics főnév ragos alakja, helyes lemma grádics. |

A bíráló mindháromnál a bemenet mai ragos írásmódját nevezte meg. A feladat szótári alakot kér; a normalizált ragos alak más eredmény lenne. A helyi ítélet ezért mindháromnál **helyes**. Az eredeti `hibas` és teljes indoka, a helyi ítélet, a teljes versidézet és az indoklás külön oszlopban megmaradt. A helyi felülvizsgálat után 60/60 helyes a mintában; ez nem a vakbíráló eredeti eredménye.

Az utolsó forráspontosítás csak azt zárta ki, hogy az -i képzős alak bizonyítson ragozást. Utána újrageneráltam a táblát és végigfuttattam a rekonstrukciót: a vakminta forrástáblájával mind a **66 824×8 adatcella**, valamint mind a **60 mintapár** változatlan. A megjegyzések/proveniencia nélkül, a fejlécet és adatokat tartalmazó normalizált tábla SHA256-ja mindhárom példányban: `89b94fbb572d609b71ece1e84dbc009b71173a36c7b414c014a7e89b34a3f21b`.

## 5. Maradék és következő lépés

A teljes számláló **1 381** maradékát a `KULSO_CODEX_karoli_4kor_maradek_2026-12-17.tsv` soronként tartalmazza. A korábbi 219 álpozitív közül 18 maradt jelölt. A korábbi három célcsaládból a számláló szerint köznévi -ban/-ben 38, tulajdonnévi -ban/-ben 16 és köznévi -val/-vel 12 sor maradt; a következő javítás ezek és a fenti nyitott tövek célzott vizsgálata lehet. Különösen a helyesírásilag normalizálódó -ban/-ben alakok és a ritka, váltakozó névszói tövek további elemzést igényelnek. A többi esetrag javítása ebben a körben nem feladat.

## Átadás, reprodukció és rövid munkatörténet

A `KULSO_CODEX_karoli_4kor_2026-12-17.diff` a harmadik korábbi diff utáni különbség; a két forrást és a két tesztfájlt tartalmazza. Nincs rajta elutasított jelölt címke. A kód és a generált tábla továbbra is csak a külső munkamásolatban változott. A diff SHA256-ja: `e7e06ac8369bfe5d487f4e13bd830d99ed18d7eb2353a7d0d738cbe0e012218c`. A végső hibrid.py SHA256-ja: `9f2ea00f7c99de46f3195539b30906808a38a7ad2cc77a5d2da177db97d726d8`.

A HEAD négy érintett forrásából teljes külső példányt rekonstruáltam, alkalmaztam sorrendben mind a négy diffet, mindegyikre `git apply --no-index --check --whitespace=error` sikeres volt. A négy végső forrás bájtra egyezik a mérési példánnyal. A generátor, a 76/76 és 53/53 teszt, az 1 381-es teljes számláló, a 0 motívum és a 82/113-as pontosságmérés a rekonstruált példányon is megismétlődött. A 66 824 sor mind a nyolc adatoszlopa egyezik; csak a generálási proveniencia/születési idő kommentje térhet el. A mérési naplók `KULSO_CODEX_karoli_4kor_rekonstrukcio_*` néven megmaradtak.

Reprodukció a HEAD és a három előzménydiff után, az új diff alkalmazásával, teljes adatfüggőségű külső másolaton:

```powershell
$env:PYTHONDONTWRITEBYTECODE='1'
python eszkozok/szoto/szotari_alak_epit.py
python eszkozok/szoto/teszt_hibrid_szotari_alak.py
python eszkozok/teszt_folt_szamlalo.py
python eszkozok/folt_szamlalo.py --gyoker . --ok KAROLI-SZOTARI-ALAK --teljes
python eszkozok/folt_szamlalo.py --gyoker . --ok KAROLI-SZOTARI-ALAK
python eszkozok/szoto/meres.py --fuggetlen --valtozatok CK --minta adat/szoto/szoto_minta_4_fuggetlen.tsv
```

A felhasználó kérésére az induló 61/62-es átadás _v1, a 70/71-es átadás _v2 néven változatlanul megmaradt; a hash-egyezést többször ellenőriztem. A korábbi minden tesztbukásos stopot a felhasználó a negyedik menetben feloldotta: az új próbák hibáját javíthattam, a korábbi zöld tesztek, a pontosság és az 1%-os romlási kapu védelmével. Így a kalapács nem igazolható töve nyitott tételként maradt, nem okozott újabb megállást.

Az első menet elején egy meghiúsult sandbox TEMP/Push-Location parancs miatt a három diff és a generátor átmenetileg öt, kezdetben tiszta követett fájlt érintett. Ez megsértette a tiltást; az érintett táblát és négy forrást célzottan a HEAD tartalmára és eredeti munkapéldány-formára helyreállítottam, indexmódosítás nélkül. A részleteket a _v1 és _v2 összesítő megőrzi. Azóta minden forrásjavítás kizárólag tartós, repón kívüli példányon, explicit workdir-rel történt. Új repóbeli fájlok csak a naplok alatt készültek. Commit, push, ágváltás és worktree-létrehozás nem történt.

A végső git diff/státusz csak az eleve módosított két naplót mutatja; hashük változatlan: HAMART `5cc79739ebcf7f4125bbd0995b16aa8231de2547e898dc715ea75f1d70c4eae5`, ISTENTISZT `1dbb5b6fc016357b71d1e28bf7a803555ea557ab97b1c037189a8d99957afcda`.

Elszámolt idő:

- Első menet: 06:43:40–06:56:24 UTC, 12 perc 44 másodperc.
- Második menet: 06:57:59–07:05:42 UTC, 7 perc 43 másodperc.
- Harmadik menet: 07:08:33–07:14:33 UTC, 6 perc 0 másodperc.
- Negyedik menet: 07:19:05–07:35:15 UTC, 16 perc 10 másodperc.
- Összes aktív főmenet-idő: 42 perc 37 másodperc. A Luna-vakbírálat a negyedik menet várakozási idejében futott; külön számlázási/aktívidő-adat nem áll rendelkezésre.
