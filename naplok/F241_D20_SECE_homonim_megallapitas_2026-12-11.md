# F241-D20 — SECE-homonimok: adat vagy megjelenítési hiba?

**Dátum:** 2026-12-11  
**Hatókör:** a SECE Strong-szintű G–H kapcsolatai, a B15 héber `entry_id`-k és a generátor rövid glosszájának kiválasztása. BDB-adatot és kiadott lapot nem módosítottam.

## Megállapítás

Adathiba lehetséges. Az azonos Strong-pár nem mindig azonosítja a megfelelő B15 alsort; a G1311–H2254 esetben a generátor alapértelmezett alsorválasztási hibája igazolt. A Mik 2:10 token szintű lelet ugyanakkor külön adat-/importfeloldási gyanút is felvet, amelyet még nem zártunk le.

**Válasz az adathiba kérdésére:** igen, lehet hibás a SECE- vagy a hozzá kapcsolt Macula/B15-forrásadat. A Strong-pár önmagában nem elég: lehet valódi homonima, kontextusfüggő jelentés, tokenillesztési eltérés, hibás betűs feloldás vagy forráshiba. A Mik 2:10 leletben a Macula sora `strong_x=2254a` értéket ad, miközben ugyanaz a token „it.will.ruin” glosszát kap; a BDB H2254/BDB2506 Pi'el szakasza pedig a romboló jelentést és Mik 2:10-et együtt sorolja. Ez erős adatfeloldási jelölt, nem még lezárt adatjavítás.

- **G1311–H2254:** a SECE G1311 `διαφθείρω` („elpusztítani”) szót H2254-hez kapcsolja. A B15-ben H2254A „zálogba venni”, H2254B „elpusztítani”, H2254C „vajúdni”. A Macula H2254+G1311 párt Mik 2:10-ben (és a már naplózott Préd 5:5 helyen) a romboló jelentéssel támasztja alá. A generátor alapértelmezett `jelentes()` útja a H2254 alapértelmezett glosszáját adja; a létező G1311–H2254 felülírás a H2254B-t választja. Ez az egyedi megjelenítési javítás igazolt, nem általánosítható minden párra.
- **G2326–H7105:** a SECE „aratás” jelentésű θερισμός-t a H7105-tel kapcsolja össze; a B15-nek H7105A „aratás” és H7105B „lomb/ágazat” bejegyzése van. A Maculában 25 pár szerepel, köztük Jób 14:9 és 18:16 `branch[es]` glosszával, `strong_x=7105a` jelzéssel. Ez kontextus- vagy tokenillesztési különbséget mutat, de nem bizonyít sem hibás SECE-forrást, sem azt, hogy minden G2326–H7105 találat ugyanazt a B15 alsort igényli. Új párszintű felülírás nem igazolt.

## A számlálás határa

A teljes Macula-adat 14 990 különböző, nem üres G–H Strong-párt tartalmaz. Ezek közül 5 204 olyan, ahol a H Strong a `glosszak_heber_hu.tsv` táblában több `entry_id`-val áll. Ez csak laza szűrőlista: a több bejegyzés kapcsolati és kifejezésrekordokat, nem csak homonim jelentéseket is tartalmaz. Nem aktuális generátorjelölt-szám, nem téves párok száma és nem hibaokszám.

Az utólagos, aktuális B28-scope szerinti leltár 17 536 G–H párból 5 365 olyan párt talált, ahol a H Strong több B15 `entry_id`-hoz tartozik; 2 266 jelöltnél van pontos Macula-tokenpár-tanú. Ezek szűrési számok, nem hibaokszámok. A tételes lista: `naplok/F241_D20_SECE_homonim_jeloltek_2026-12-11.tsv`. A teljes hibaokszám továbbra is **ismeretlen**, nem nulla: a konkrét Macula-tokenek és igehelyek forrásalapú ellenőrzése, majd a B15-alsor és a generált glossza összevetése még szükséges.

## Első konkrét mintalelet: Mik 2:10 / G1311–H2254

A `konkordancia/Macula_heber_Mikeas.tsv` Mik 2:10!9 sora ezt tartalmazza: héber `תְּחַבֵּ֖ל`, lemma `חָבַל`, `strong=H2254`, nyers `strong_x=2254a`, illesztés `javaslat:betu_alap`, morfológia `Vpi3fs`, glossza `it.will.ruin`; ugyanott a LXX-hez tartozó pár G1311 `διεφθάρητε`. A helyi `adat/bdb_szakaszok.tsv` H2254/BDB2506/Pi'el sora Mic 2:10-et a „ruin, destroy” példák közé sorolja; a magyar glosszatáblában H2254A „zálogba venni”, H2254B „elpusztítani”. Ez közvetlenül felveti, hogy a `2254a` betűjel A alsorra fordítása hibás, vagy a Macula `strongnumberx` jelölése nem azonos a B15 alsor betűivel.

**Minősítés:** erős, források között ellenőrizhető adatfeloldási jelölt; még nem lezárt adathiba. Az importkód a tartalmi szófajú betűs Strongot jelenleg az alapszámra bontja (`strong_illesztes=javaslat:betu_alap`), vagyis a betűjel nem jut el a generátor indexébe. Előbb az upstream attribútum jelentését és más hasonló példákat kell igazolni. Sem a Macula TSV-t, sem az importot, sem a generátort nem módosítottam.

### Upstream-ellenőrzés és a betűjel értelmezése

A repóban rögzített Macula-commit (`47db250bd55d0d8577f2a94fba114ef16c35b23c`) eredeti lowfat XML-jében, a Mik 2:10 token `o330020100091` során valóban `strongnumberx="2254a"` áll. A szó szerinti forrásérték tehát nem az importáló által elírt `2254a`.

A teljes, már importált Macula héber táblában a H2254-csoport ellenőrző megoszlása: `strong_x=2254` 12 token, mind zálogba vételi glosszával; `2254a` 12 token, köztük rombolás/megrontás és egy „he will be pledged” eset; `2254b` 3 token, vajúdás jelentéssel. A `2254a` ezért **nem** jelenti közvetlenül a B15 H2254A-t: a betűs Macula-család és a B15 A/B/C alsorai nem egy-az-egyben kódolják egymást. A repó importja megőrzi a nyers `strong_x` mezőt, de a kanonikus `strong` értéket H2254-re bontja; ez az adatmodell dokumentált óvatossága, nem önmagában bizonyított adatvesztési hiba.

**Felülvizsgált minősítés:** Mik 2:10 Macula-tokenje szemantikailag összhangban van a romboló jelentéssel, és a raw XML azonos a TSV-vel. Ez önmagában nem adathiba. A generátori gyökér az, hogy a B28 megfelelőtáblája csak a G–H Strong-párt használja, majd homonim héber Strongnál alapértelmezett B15-glosszát választ; a pár nem hordoz token- vagy versszintű alsorazonosítót. A megoldás egy külön, forrásolt G–H→B15 alsor-kapcsolati adat, amelyet az általános generátorút tölt be — nem kódbeli, egyedi párkivételek. A következő mintában ezért nem a `strong_x` betűjét tekintjük B15-alsorazonosítónak: külön vizsgáljuk a szóalakot, morfológiát, glosszát, igehelyet, görög párt, BDB példát, B15 `entry_id`-t és az aktuális B28-kimenetet.

## Kapcsolat a motívum nyelvi/típus szerinti scope-jával

A lap scope-ja valóban függ a motívum saját szólistájától és nyelvi ágától: `szocikkek.py::_nyelvresz` nyelvenként leszűri a saját Strongokat, majd `szotari_sece.szamit` megkapja a héber/görög irányt. Így a motívum határozza meg, mely Strongok B28-táblája jelenik meg és melyik nyelvi oldalon.

A B15-homonima feloldása viszont a `szotari_sece.py::_Szamolo.tabla` útban az adott Strongból és az általa feloldott SECE-megfelelőkből készül; a függvény nem vizsgál PaRDeS- vagy más tematikus motívumtípust. Ezért a motívum típusa befolyásolhatja a **hatás/számlálás scope-ját**, de nem magyarázza önmagában, miért választódik ki egy adott párhoz a B15 alapértelmezett glosszája. A konkrét HAMART-példa azért jelenik meg ott, mert a HAMART saját szó- és nyelvi ágában érintett a G1311–H2254 kapcsolat. *Forrás: `eszkozok/lapgen/szamitas/szocikkek.py::_nyelvresz`; `eszkozok/lapgen/szamitas/szotari_sece.py::_Szamolo.tabla`; `adat/elofordulasok.tsv`.*

## Második minta: G2326–H7105

A teljes Macula H7105-tokenkörben 49 sima `strong_x=7105` token „harvest” glosszájú; 5 `strong_x=7105a` token „branch[es]” glosszájú. A `G2326`-tal pontosan párosuló 25 token közül 23 sima `7105`/harvest, kettő pedig Jób 14:9 és 18:16 `7105a`/branch. A BDB H7105 I a harvest, H7105 II a bough/branch jelentést hozza, a B15 megfelelő magyar sorai H7105A „aratás” és H7105B „lombozat”.

Ez megerősíti, hogy a **Strong-pár szintje nem elég** a minden előfordulásra érvényes alsorválasztáshoz. A `7105a` betűjel sem tekinthető automatikusan H7105A/B15 entry-idnek; a branch tokenekhez tartozik, miközben az A/B jelentéspont betűje más rendszert jelölhet. A G2326–H7105 kapcsolatra globális B15-felülírás nem igazolt: eltérő Macula-tokenek és LXX-párok egy pár alatt vannak. Ezt jelöltként kell tartani, és csak konkrét generált motívumkimenet, vers/token és forrásjelentés együttese alapján lehet célzott generátorhibát igazolni. A jelen vizsgálat nem mutatta, hogy a 3/4 mérőlap bármelyikén ez ténylegesen megjelenik; a lelet az adattáblás jelöltkör része.

## Motívum-scope metszet a négy mérőlapon

A teljes 5 365 több-entry jelölt és a `adat/elofordulasok.tsv`-ből képzett saját Strong-listák metszete: HAMART 36, ISTENTISZT 54, TEREMT 0, ANTROP 27 különböző G–H jelöltpár (összesen 117 pár/lap kitettség). Ezekből pontos Macula-tokenpárral tanúsított a HAMART 19, ISTENTISZT 24, TEREMT 0 és ANTROP 14 pár (összesen 57); a többihez a pontos Macula-tanú nincs, vagy az adott Strong-pár nincs az adott motívum saját szólistájában. A tételes metszet a `naplok/F241_D20_SECE_motivs_scope_2026-12-11.tsv` fájlban van.

Ez **scope-leltár, nem 117 vagy 57 hiba**: több-entry lehet több jelentéspont egy címszó alatt, és a Macula-tokenpár sem azonos a B28 szócikklistájával. Például ANTROP G5590–H5315-hez 644 pontos Macula-tokenpár tartozik, de a H5315 Macula-glosszái 74 különböző alakot fednek; a B15 nyolc `entry_id`-ja (`H5315G`–`H5315N`) sok külön aljelentést rendez. A motívum saját H/G szólistája a lapon a releváns sort határozza meg; ebből még nem következik téves glossza. A konkrét G1311–H2254 az HAMART görög saját-szó táblájában van; a G2326–H7105 nincs benne a négy vizsgált motívum saját Strong-listájának metszetében, így jelenleg teljes-adatkészletbeli jelölt, nem e négy lap ismert hibája.

## Folytatási terv

1. A Mik 2:10 / G1311–H2254 eset forrásvizsgálata lezárult: a raw XML és az import egyezik, a Macula betűs Strongja nem B15-alsorazonosító. A generátori gyökér a G–H pár utáni default B15-választás.
2. Ezután a pontos Macula-tokenpár-tanúval rendelkező 2 266 jelöltből rétegzett minta: ugyanazon G–H párok több, eltérő Macula `strong_x`/glosszájú előfordulásai, majd más, gyakori és ritka homonimák. Az eltérő vagy hiányzó tanú „nyitott” marad.
3. Minden ellenőrzött jelöltnél a tényleges B28-kimeneti glosszát kell összevetni a forrással igazolt B15 alsorral.
4. Csak az igazolt adat-/import-/generátorgyökérhez készüljön célzott javítás és regressziós teszt. Az 5 204-es tág halmazra nem kötünk automatikus felülírást.

*Proveniencia: scope=SECE_G_teljes.tsv × Macula_heber_*.tsv × glosszak_heber_hu.tsv; a konkrét kimeneti út `lapgen/szamitas/szotari_sece.py::_Szamolo.tabla` | forras=SECE G/H teljes szöveg; Macula tokenpárok; B15 entry_id és magyar glossza | ts=2026-12-11.*

## Új forrásellenőrzött generátorhiba: G5351–H2254

HAMART-001 aktuális modelljében a G5351 `φθείρω` SECE-táblája H2254-höz korábban a B15 alapértelmezett H2254A „zálogba venni” glosszát adta. A B28 G5351 saját definíciója „to destroy” és héber megfeleltetései között חָבַל (H2254) szerepel; a B15 H2254B glosszája „to destroy”. Ez a konkrét B28-párhoz tartozó aljelentés-választási hiba, nem bizonyított forrásadat-hiba. Nincs pontos Macula G5351–H2254 tokenpár, ezért az indoklás a két szótári forrás közvetlen jelentésegyezése, nem tokenstatisztika.

A gyökérjavítás adatútja a B81 (`adat/sece_homonim_alsor.tsv`): a forrásindoklással ellátott G–H→B15 alsor-kapcsolatokat a B28 olvasásával együtt tölti be. A `_Szamolo.tabla` általánosan erre a kapcsolati táblára kérdez rá; nincs többé párlista a számítási kódban. A hiányzó párok a korábbi default útvonalon maradnak, ezért a teljes D20 leltár továbbra is nyitott: a táblázat újabb sora csak forrásvizsgálattal vehető fel. HAMART-001 modell-tesztben G1311–H2254 és G5351–H2254 „elpusztítani”, kontrollként G5351–H1238 „kiüríteni”; B81 bekerül az olvasási naplóba. Ez a közös generátor-feloldási utat javítja, nem módosítja a B28/B15 forrásadatot vagy a kiadott lapot.

## Következő, nagyobb hatású gyökérok: homográf Strongok feloldása

Az ANTROP-001 előnézetében a G4151 πνεῦμα SECE-sorának רוּחַ alakja a lemma-Strong indexből H7306, H7307 és H7308 jelölteket kapott. A B28 H7307 tétele visszafelé felsorolja a G4151 πνεῦμα-t; H7306 más görög megfelelőket is ad, H7308 pedig arámi tétel. A 2026-12-11-i első felülvizsgálat tévesen csak az arámi címke alapján tartotta elvethetőnek H7308-at. A 2026-12-12-i forrásellenőrzés ezt megcáfolta: Dán 5:12 és 6:4 Macula-tokenjei H7308–G4151 párost adnak, a BDB és a B15 pedig „szellem” jelentést támaszt alá. H7308 ezért forrással igazolt megfelelés; a `[Arc]` címke önmagában nem szűrési feltétel.

Az alakindex összes Strong-jelöltje megmarad; a források nélkül nem szűrünk automatikusan arámi jelöltet. A `[Arc]`-kizárást a generátorútból eltávolítottam, és a regressziós teszt H7306, H7307, H7308 együttes megtartását várja. Az érintett öt SECE/LSJ teszt 5/5 zöld; az azonos H2254-et használó, de crosswalkban nem szereplő G1195 kontroll további, külön futtatott 1/1 zöld. Összesen hat célzott ellenőrzés zöld, két tesztfutásban. Ez nem teljes homonim-hibaszám; új négy-lapos előnézet nem készült, ezért smoke-csökkenést nem állítok.

Az előző B28-lexikai feloldás 27 688 alakcsoportban 31 414 lemma→Strong jelöltet talált. A régi, most visszavont `[Arc]`-szűrés ezek közül 1 253-at törölt volna; ez nem érvényes jelenlegi mérce és nem hibaszám. További 826 jelöltnek van ellenirányú B28-listája, amely nem nevezi meg a görög párt; az ellenirányú lista hiánya vagy eltérése önmagában nem bizonyít téves lexikai kapcsolatot. A 533 alakcsoportban megfigyelt 154 kölcsönös pár nélküli jelölt sem önálló hibaszám.

**Szerepmátrix szerinti hatókör:** a `adat/szotar_szerepek.tsv` a SECE-t a 7. szerephez sorolja: „Megfelelők a másik nyelven”. Ez a 4. Szótári háttér kiegészítő nyelvközi megfeleltetése, nem a motívum fő bizonyító/igehely-táblája. A javítás ezért alacsonyabb prioritású a motívum gerincét és a fő következtetést érintő, igazolt hibáknál. Az ANTROP 4.5-ös példája nem bizonyít motívumhibát.

A négy előnézet generálása sikeres volt: TEREMT 2, HAMART 4, ISTENTISZT 4 nem zajos smoke-jelzés; ANTROP külön próbalapján 5. Ezek nem homonim-hibaszámok; a smoke-kapu státusza nem változott. *Proveniencia: scope=TEREMT-001/HAMART-001/ISTENTISZT-001/ANTROP-001 külső preview és teljes B28 lexikai index | forras=eszkozok/lapgen_gyors_proba.py; `adat/sece_homonim_alsor.tsv`; B28 SECE G/H | ts=2026-12-11.*
