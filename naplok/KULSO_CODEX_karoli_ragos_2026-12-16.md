KÜLSŐ VÉLEMÉNY (Codex, programozás) | modell=GPT-6-alapú Codex (eredeti menet, pontos változat nem volt elérhető), gpt-6.1-sol (utóellenőrzés) | forrás=fejlesztői környezetleírás és az utóellenőrzés kifejezett modellazonosítója | alagens=gpt-5.6-luna | alagens_forras=spawn_agent model paraméter | commit=2ce83781cb75d87420e1b38ba2afd8fa15aa4765 | ts=2026-12-16T20:35+01:00 | utoellenorzes_ts=2026-12-17T06:38+00:00

# Károli-szótövező · a ragos tövek maradéka

## 1. Alapállapot

A HEAD forrásait a repón kívüli másolaton használtam. Először a `KULSO_CODEX_karoli_szotari_alak_2026-12-16.diff`, majd a `KULSO_CODEX_karoli_tovalto_2026-12-16.diff` került a másolatra. A v1 változatokat kihagytam. A szótári táblát a generátorral újraépítettem, 66 824 sor keletkezett.

| Mérés | Alapállapot |
|---|---:|
| `KAROLI-SZOTARI-ALAK --teljes` | 2 565 |
| Motívumszavak számlálója | 0 |
| Szótövezőtesztek | 25/25 |
| Számlálótesztek | 47/47 |
| `meres.py --fuggetlen`, minden sor | 81/113 |

A kért `gpt-6-luna` pontos modellazonosítója a fő menetben nem volt ellenőrizhető. Az utóellenőrzés kifejezetten közölt modellje gpt-6.1-sol. A fejléc mindkét menet hozzáférhető modellinformációját és annak forrását rögzíti.

## 2. Családok

A [családlista](KULSO_CODEX_karoli_ragos_1_csaladok_2026-12-16.tsv) a 2 565 találatot tartalmazza. A besorolás a korábbi jelölésekből, a javasolt tövekből és a szóvégekből indult ki. A nyilvánvaló igei és képzett alakokat különválasztottam. A `bizonytalan` csoportok további szöveghely-ellenőrzést igényelnek. Az igei csoportban a `-nak/-nek` az igei személyragot is magában foglaló szóvégi minta.

| Család | Darab | Példák |
|---|---:|---|
| igei tő -nak/-nek | 578 | főznek → főz · botlanak → botlik · teljesednének → teljesedik |
| köznévi tő -nak/-nek | 322 | szakállnak → szakáll · hangszernek → hangszer · pomagránátnak → pomagránát |
| tulajdonnév -nak/-nek | 269 | Hadrielnek → Hadriel · Jérikónak → Jérikó · Disánnak → Disán |
| álpozitív | 219 | neveljenek → nevel · Visszahoztad → visszahoz · elnyelék → elnyel |
| köznévi tő -ban/-ben | 216 | dűlőfélben → dűlőfél · évkönyveiben → évkönyv · tornáczában → tornácz |
| tulajdonnév -ban/-ben | 163 | Beth-Markabótban → Beth-Markabót · Timnat-Héreszben → Timnat-Héresz · Gúr-Baálban → Gúr-Baál |
| képzett névszó -nak/-nek | 117 | cselszövőnek → cselszövő · vádolóimnak → vádoló · ruhamosóknak → ruhamosó |
| köznévi tő -val/-vel | 116 | bűbájaival → bűbáj · vádlóival → vádló · seprőjével → seprő |
| tulajdonnév -tól/-től | 90 | Barneától → Barnea · Soártól → Soár · Gersontól → Gerson |
| köznévi tő -hoz/-hez/-höz | 84 | czédrusfához → czédrusfa · árúsokhoz → árús · gerliczéhez → gerlicze |
| bizonytalan tő -nak/-nek | 74 | eleiknek → előd · félremennek → félremegy · megharagvának → megharagszik |
| köznévi tő -tól/-től | 71 | csészeedényektől → csészeedény · hal-kaputól → hal-kapu · padlózatától → padlózat |
| bizonytalan tő -ban/-ben | 59 | adományaikban → adomány · zsinagógáitokban → zsinagóga · palotáikban → palota |
| köznévi tő -ról/-ről | 55 | bilincseimről → bilincs · válláról → váll · szederindáról → szederinda |
| bizonytalan tő -tól/-től | 28 | atyafiaiktól → atyafi · tövestől → tő · nagyjaiktól → nagy |
| tulajdonnév -hoz/-hez/-höz | 17 | Betlehemhez → Betlehem · Hohámhoz → Hohám · Ákishoz → Ákis |
| bizonytalan tő -ról/-ről | 16 | csontjaikról → csont · trónjaikról → trón · székeikről → szék |
| egyéb | 11 | engesztelhetetlenek → engesztelhetetlen · utóljára → utóljára · hűtlenek → hűtlen |
| bizonytalan tő -hoz/-hez/-höz | 9 | birámhoz → biró · csontjaikhoz → csont · szarvasokéihoz → szarvas |
| bizonytalan tő más végződés | 9 | Istvánnal → István · Kelemennel → Kelemen · sörénynyel → sörény |
| ragtalan igei tő | 9 | elnyelettek → elnyeletik · megszomjúhozék → megszomjúhozik · szomjúhoztál → szomjúhozik |
| névmás -nak/-nek | 5 | Némelyiknek → némelyik · bármelyikőtöknek → bármelyik · mindkettőnknek → mindkettő |
| tulajdonnév -val/-vel | 5 | Arabával → Araba · Baanával → Baana · Rélájával → Rélája |
| számnév -nak/-nek | 4 | kilenczediknek → kilenczedik · nyolczadiknak → nyolczadik · négyőjöknek → négy |
| tulajdonnév -ról/-ről | 4 | Benjáminról → Benjámin · Névről → Név · Vahébről → Vahéb |
| bizonytalan tő -val/-vel | 3 | belsejével → belső · nagynénjével → nagynéne · lehével → lehelet |
| képzett névszó -ban/-ben | 3 | szerzeményemben → szerzemény · véleményben → vélemény · szövevényben → szövevény |
| tőváltó -ban/-ben | 3 | faluikban → falu · sátoraitokban → sátor · időnkben → idő |
| képzett névszó -hoz/-hez/-höz | 2 | faragványához → faragvány · sövényekhez → sövény |
| képzett névszó -tól/-től | 2 | kormánytól → kormány · látványtól → látvány |
| melléknév -nak/-nek | 1 | okosabbaknak → okos |
| tőváltó -hoz/-hez/-höz | 1 | sátoraikhoz → sátor |


A háromnál kisebb családok minden példája szerepel. A példák a javasolt alakot mutatják, az `álpozitív` sorokban a régi alak megmarad.

A `random.Random(20261216)` 50 soros mintájában 3 álpozitív szerepelt, így az arány 3/50 = 6%. Ezek a `neveljenek`, `Visszahoztad` és `elnyelék` alakok. A 20%-os határ alatt maradtam, ezért a számlálót változatlanul hagytam.

## 3. A javítás hatása

A [diff](KULSO_CODEX_karoli_ragos_2026-12-16.diff) a második diff utáni állapothoz adja a szótövező és a tesztek új módosításait. A szabály a korábbi elemzés után a `-nak/-nek` végű alakoknál vizsgálja a névszói, igei és névi lehetőségeket. Ütközésnél megtartja a korábbi elemzést. A szójegyzék a korábbi jelölések és a lexikon alapján készült, így az eredmény a feldolgozott szókincsre támaszkodik.

| Mérés | Előtte | Utána |
|---|---:|---:|
| `KAROLI-SZOTARI-ALAK --teljes` | 2 565 | 2 026 |
| Motívumszavak számlálója | 0 | 0 |
| Szótövezőtesztek | 25/25 | 43/43 |
| Számlálótesztek | 47/47 | 47/47 |
| `meres.py --fuggetlen`, minden sor | 81/113 | 81/113 |
| Ugyanez a K tábla nélkül | 61/93 | 61/93 |
| Ugyanez a fejlesztés közben látott alakok nélkül | 60/90 | 60/90 |

A három családhoz 6–6 új teszt tartozik, ellenpéldákkal együtt. A 66 824 sor mind a nyolc oszlopát összevetettem. 541 sor változott, közülük mind az 541 szótári alak egyezett a korábbi jelöléssel. A családbesorolás szerint 118 igei, 145 köznévi, 257 tulajdonnévi és 21 képzett névszói sor változott. A képzett névszókat a közös névszói szabály érintette.

Az 541 sor mindegyikében változott a `szotari_alak` és a `szotari_alak_mai`. Ezen felül 318 sorban a `modszer`, 284 sorban a `szabaly_forras` is változott. A két oszlop együttesen 279 sorban változott. Más oszlop változását nem találtam.

A számlálóból 539 korábbi találat kiesett, új találat nem keletkezett. A `Thaanaknak → Thaanak` és `nyalnak → nyal` javítás után is találat maradt, mert a rövid szótári alak maga is illeszkedik a számláló végződésmintájára.

A korábbi jelölésekhez képest eltérő célalakot nem találtam. A vak ellenőrzés két kifogását óvatosságból a lehetséges romlások közé számítva 2/541 = 0,37% adódik. Ez a megfigyelt kifogások aránya. A teljes állomány hibaarányának felső korlátját ez a minta nem határozza meg. Mindkét kifogást alább részletezem. A tesztek és a pontosságmérés alapján egyik javított családot sem kellett elhagyni.

A többi esetraghoz nem készítettem új szabályt. A `-ban/-ben`, `-val/-vel`, `-tól/-től`, `-hoz/-hez/-höz` és `-ról/-ről` külön vizsgálatot igényel. A bizonytalan töveknél a szövegkörnyezet segíthet a döntésben.

## 4. Független ellenőrzés

Az alágens csak a számozott alakpárokat kapta meg. Az 50 szándékolt javításból 24 tulajdonnév, 15 névszó és 11 ige szerepelt a mintában. A névszói mintában 4 képzett alak volt. A mintavétel magja 20261217. Az összevetéskor nem volt a korábbi célalaktól eltérő változás, ezért külön romlási mintába nem került sor. További 10 pár a 2. lépés álpozitívjai közül származott.

| Csoport | `helyes` | `hibas` | `nem_eldontheto` |
|---|---:|---:|---:|
| tulajdonnév -nak/-nek | 24 | 0 | 0 |
| igei tő -nak/-nek | 11 | 0 | 0 |
| köznévi tő -nak/-nek | 9 | 2 | 0 |
| képzett névszó -nak/-nek | 4 | 0 | 0 |
| álpozitív | 10 | 0 | 0 |


A [vak ellenőrzés TSV-je](KULSO_CODEX_karoli_ragos_4_ellenorzes_2026-12-16.tsv) megőrzi az alágens ítéletét. A `Fejedelemasszonyinak → fejedelemasszony` párt a Bír 5:29 szövege és a lexikon támogatja. A `pomagránátnak → pomagránát` párt az Én 4:3 és 6:4 szövege, valamint a lexikon támogatja. A két helyi ellenőrzés ezért `helyes` eredményt adott. A többi párhoz nem rendeltem külön helyi ítéletet.

## 5. Ami marad

A 2 026 találat közül 2 024 a korábbi sorok változatlan része, 2 a javítás után is illeszkedő alak. A korábbi családcímkék szerint 461 igei `-nak/-nek`, 177 köznévi `-nak/-nek`, 13 tulajdonnévi `-nak/-nek` és 96 képzett névszói `-nak/-nek` találat maradt. A számok között a két továbbra is jelölt javítás is szerepel.

A kisebb családok közül 216 köznévi és 163 tulajdonnévi `-ban/-ben`, továbbá 116 köznévi `-val/-vel` alak érdemel következő vizsgálatot. Az eredetileg 219 álpozitív címkéjű sor változatlan maradt. A 9 ragtalan igei tő külön igei elemzést igényel, a 11 egyéb sorhoz egyedi vizsgálat javasolt. A bizonytalan családokat szöveghelyek alapján érdemes tovább bontani.


Az utóellenőrzésben a névszói javítások módszerjelölését is javítottam. A képzett és köznévi alakok új elemzése szabályeredetű, a forrás értéke `modell_ellenorizetlen`. Ezt a `tárháznak` alak elemzésének tesztje is ellenőrzi. Az új táblában a szótári alakok, az 541 változott sor és az ellenőrzésnek átadott párok változatlanok.

A végleges diff ellenőrzése a HEAD négy érintett forrásfájljából újra előállított külső másolaton történt. A két korábbi diff a megadott sorrendben alkalmazható volt, majd az új diff `git apply --no-index --check --whitespace=error` ellenőrzése és alkalmazása is sikerült. Az így kapott forrásfájlok bájtra egyeztek a méréshez használt fájlokkal.

A mérések Python 3.14.7 alatt, Windows környezetben, simplemma nélkül futottak. A szótövezőtesztek és a számlálótesztek a javítás után ismét 43/43 és 47/47 eredményt adtak. Az alapállapotot is újramértem, a kért 25/25, 47/47, 2 565 és 81/113 értékek megismétlődtek.

A reprodukáláshoz a külső másolaton az alábbi parancsok használhatók. A generátort a két korábbi diff után és az új diff után is futtatni kell.

```powershell
python eszkozok/szoto/szotari_alak_epit.py
python eszkozok/szoto/teszt_hibrid_szotari_alak.py
python eszkozok/teszt_folt_szamlalo.py
python eszkozok/folt_szamlalo.py --gyoker . --ok KAROLI-SZOTARI-ALAK --teljes
python eszkozok/folt_szamlalo.py --gyoker . --ok KAROLI-SZOTARI-ALAK
python eszkozok/szoto/meres.py --fuggetlen --valtozatok CK --minta adat/szoto/szoto_minta_4_fuggetlen.tsv
```

A végleges hibrid.py SHA-256 lenyomata `85d189bcbd905d8ec6badac62db773225a5f8bc32030d6e6fe2f3678ce611aba`.

A végleges diff SHA-256 lenyomata `e952bf23422f59f809a61b9cd4922628286caa7c31ea190e311266ad760a38b5`.

A repóban a négy kért naplófájlt adtam át. A forráskód és a generált tábla módosítása a külső másolaton maradt. Commit, push és ágváltás nem történt.
