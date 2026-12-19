# Bemenet-teljességi kivételjavaslat — 2026-12-17

Javaslat a szerkesztőnek; adatba nem került, jóváhagyott kivétel nincs.

| Lépés | Ténylegesen választott modell | Forrás |
|---|---|---|
| 1., 2., 4., összesítő | gpt-6.1-sol | A szülő orkesztrátor modellparaméteres spawn_agent hívása és erről küldött futtatási közlése. A modellazonosságot itt e futtatási metaadat alapján jelölöm. |
| 3. vak vélemény | gpt-5.6-luna | collaboration.spawn_agent model=gpt-5.6-luna, fork_turns=none; /root/fo_menet/vak_luna. |

A cikkek claude-opus-5-5 szerzőjelölése nem e vizsgálat modellje.

## Lefedettség és értelmezés

A megadott bizonyítéktáblában 52 sor van a fejlécet is számítva: 51 adatsor, 30 különböző motívum–bemenet pár és 10 bemenet. Egy párhoz egy javaslat tartozik. A lapon_most és a sürgősség a lexikon/ alatti mai lapra vonatkozik; a generalt_proba/ eltérő állapota nem a kiadott lap állapota. A sürgősség a feladat mechanikus feltételét követi: kiadott motívum mai lapján ures vagy nincs_adat_mondat. A szakasz_nincs külön nem kap sürgős jelölést.

Az ANTROP-001 nullarol_keszul; TEREMT-001 és TEREMT-002 befagyasztott. A hiányok újraíráskori szükségessége az indokokban áll. A lap_befagyasztas.tsv a többi érintettet is tartalmazza: ez végrehajtási korlát, nem automatikus bizonyíték az adott bemenet alkalmazhatatlanságára. A többi motívum tartalmi hiányait ezért érdemben soroltam be; e jelentés semmilyen lapfrissítést nem végez.

B67 a tematikus: előfordulássor és az üres strong együttes feltételére vonatkozik. B70 a Nave-témák döntése, minden motívumra átvihető; a feladat példáját nem tekintettem a SEMA 2.41-et felülíró szabálynak. B50 a közleményben rögzített szakirodalmi elvárást jelzi, nem a párhuzam tényleges meglétét. B76-nál a B04-ből megjelenő régi indok nem helyettesíti a hashhez kötött olvasói alakot.

## Számok

| Javaslat | Pár | Ebből sürgős |
|---|---:|---:|
| kivetel | 6 | 0 |
| valodi_hiany | 3 | 0 |
| nullarol_keszul | 8 | 2 |
| befagyasztott | 12 | 0 |
| donteskero | 1 | 1 |

Összesen: 30 pár; 3 sürgős. A vak második vélemény hat párból hatban egyezett; a tervezet hat sort tartalmaz.

## Motívumonként

### ALVIL-001

| Bemenet | Javaslat | Egy sor indok | Mai lap | Sürgős |
|---|---|---|---|---|
| B38 | valodi_hiany | A lexikai lánc és a rokon nyelvi háttér vizsgálatához kell; a meglévő LXX-tábla más bemenetből származik. | van_tartalom | nem |
| B39 | valodi_hiany | A Remez/Sod kapcsolatok ókori tanúrétege nincs dokumentálva; a hiány nem igazolja a tanúk nemlétét. Nem állítom, hogy biztosan létezik megfelelő ókori tanú: a pótlandó munka a Remez/Sod helyek forrásellenőrzése és eredményének dokumentálása; B39-adatsor csak igazolt találatból írható. | szakasz_nincs | nem |
| B40 | kivetel | A jelenlegi kézi forrás nem tartalmaz Vitatott pontok blokkot; a PaRDeS-próza önmagában nem B40-igény (SEMA 2.58). | van_tartalom | nem |
| B45 | donteskero | A helyek összetartozása nem jogosít fel konkrét igehelypár kapcsolatának és bizonyosságának önálló kijelölésére. | nincs_adat_mondat | igen |
| B67 | kivetel | A jelenlegi előfordulások között nincs tematikus: gerinc_elem és üres strong feltételt egyszerre teljesítő sor; nem a motívum általános tematikus címkéjéből következik. | van_tartalom | nem |
| B76 | kivetel | A 110 döntésnaplósor 111 látható hashének pontos lathato_reszek/egyversu/olvasoi_hibak és szokincs.talalatok auditja 0 hibát adott; a vizsgalt és kereszthiv út olvasói alak nélkül átmehet. | van_tartalom | nem |

### ANTROP-001

| Bemenet | Javaslat | Egy sor indok | Mai lap | Sürgős |
|---|---|---|---|---|
| B38 | nullarol_keszul | A lexikai lánc és a rokon nyelvi háttér vizsgálatához kell; a meglévő LXX-tábla más bemenetből származik. Újraíráskor szükséges: igen. | van_tartalom | nem |
| B39 | nullarol_keszul | A Remez/Sod kapcsolatok ókori tanúrétege nincs dokumentálva; a hiány nem igazolja a tanúk nemlétét. Újraíráskor szükséges: igen, a tanúkeresést el kell végezni; találat nem garantált. Nem állítom, hogy biztosan létezik megfelelő ókori tanú: a pótlandó munka a Remez/Sod helyek forrásellenőrzése és eredményének dokumentálása; B39-adatsor csak igazolt találatból írható. | szakasz_nincs | nem |
| B40 | nullarol_keszul | A forrás megírt vitatott kérdéseihez ellenőrzött szakirodalmi sor vagy hiánysor kell (SEMA 2.58). Újraíráskor szükséges: igen, ha a vitatott pont megmarad. | van_tartalom | nem |
| B45 | nullarol_keszul | A helyek összetartozása nem jogosít fel konkrét igehelypár kapcsolatának és bizonyosságának önálló kijelölésére. Újraíráskor szükséges: szerkesztői kapcsolatdöntéstől függ. | nincs_adat_mondat | igen |
| B46 | nullarol_keszul | A motívumközi kapcsolat tartalmi állítás; az üres tábla nem igazolja, hogy nem kell kapcsolat. Újraíráskor szükséges: szerkesztői kapcsolatdöntéstől függ. | nincs_adat_mondat | igen |
| B50 | nullarol_keszul | A közlemény érintett listáján nem szerepel, a kézi forrásban nincs közel-keleti háttérem­lítés; a közös hatókörszöveg ettől továbbra is kell. Újraíráskor szükséges: nem a jelenlegi tartalom mellett. | van_tartalom | nem |
| B67 | nullarol_keszul | A jelenlegi előfordulások között nincs tematikus: gerinc_elem és üres strong feltételt egyszerre teljesítő sor; nem a motívum általános tematikus címkéjéből következik. Újraíráskor szükséges: nem a jelenlegi előfordulások mellett. | van_tartalom | nem |
| B76 | nullarol_keszul | A jelenlegi 33 döntésnaplósor látható részei az olvasoi_indok és szokincs pontos kapuján 0 hibát adnak. Újraíráskor a jelenlegi indokokhoz B76 nem kell; változó indokoknál újraellenőrzendő. | van_tartalom | nem |

### HAMART-001

| Bemenet | Javaslat | Egy sor indok | Mai lap | Sürgős |
|---|---|---|---|---|
| B50 | kivetel | A közlemény érintett listáján nem szerepel, a kézi forrásban nincs közel-keleti háttérem­lítés; a közös hatókörszöveg ettől továbbra is kell. | van_tartalom | nem |

### ISTENTISZT-001

| Bemenet | Javaslat | Egy sor indok | Mai lap | Sürgős |
|---|---|---|---|---|
| B40 | valodi_hiany | A forrás megírt vitatott kérdéseihez ellenőrzött szakirodalmi sor vagy hiánysor kell (SEMA 2.58). | van_tartalom | nem |
| B50 | kivetel | A közlemény érintett listáján nem szerepel, a kézi forrásban nincs közel-keleti háttérem­lítés; a közös hatókörszöveg ettől továbbra is kell. | van_tartalom | nem |
| B67 | kivetel | A jelenlegi előfordulások között nincs tematikus: gerinc_elem és üres strong feltételt egyszerre teljesítő sor; nem a motívum általános tematikus címkéjéből következik. | van_tartalom | nem |

### TEREMT-001

| Bemenet | Javaslat | Egy sor indok | Mai lap | Sürgős |
|---|---|---|---|---|
| B45 | befagyasztott | A helyek összetartozása nem jogosít fel konkrét igehelypár kapcsolatának és bizonyosságának önálló kijelölésére. Újraíráskor szükséges: szerkesztői kapcsolatdöntéstől függ. | nincs_adat_mondat | nem |
| B48 | befagyasztott | Kiadási esemény nélkül kiadássor nem hozható létre; az átnézés és javítás külön eseményfüggő. Újraíráskor szükséges: csak a tényleges kiadási vagy szerzői eseménynél. | nincs_adat_mondat | nem |
| B67 | befagyasztott | A jelenlegi előfordulások között nincs tematikus: gerinc_elem és üres strong feltételt egyszerre teljesítő sor; nem a motívum általános tematikus címkéjéből következik. Újraíráskor szükséges: nem a jelenlegi előfordulások mellett. | van_tartalom | nem |

### TEREMT-002

| Bemenet | Javaslat | Egy sor indok | Mai lap | Sürgős |
|---|---|---|---|---|
| B38 | befagyasztott | A lexikai lánc és a rokon nyelvi háttér vizsgálatához kell; a meglévő LXX-tábla más bemenetből származik. Újraíráskor szükséges: igen. | van_tartalom | nem |
| B39 | befagyasztott | A Remez/Sod kapcsolatok ókori tanúrétege nincs dokumentálva; a hiány nem igazolja a tanúk nemlétét. Újraíráskor szükséges: igen, a tanúkeresést el kell végezni; találat nem garantált. Nem állítom, hogy biztosan létezik megfelelő ókori tanú: a pótlandó munka a Remez/Sod helyek forrásellenőrzése és eredményének dokumentálása; B39-adatsor csak igazolt találatból írható. | szakasz_nincs | nem |
| B40 | befagyasztott | A forrás megírt vitatott kérdéseihez ellenőrzött szakirodalmi sor vagy hiánysor kell (SEMA 2.58). Újraíráskor szükséges: igen, ha a vitatott pont megmarad. | van_tartalom | nem |
| B46 | befagyasztott | A motívumközi kapcsolat tartalmi állítás; az üres tábla nem igazolja, hogy nem kell kapcsolat. Újraíráskor szükséges: szerkesztői kapcsolatdöntéstől függ. | nincs_adat_mondat | nem |
| B48 | befagyasztott | Kiadási esemény nélkül kiadássor nem hozható létre; az átnézés és javítás külön eseményfüggő. Újraíráskor szükséges: csak a tényleges kiadási vagy szerzői eseménynél. | nincs_adat_mondat | nem |
| B50 | befagyasztott | A közlemény érintett listáján nem szerepel, a kézi forrásban nincs közel-keleti háttérem­lítés; a közös hatókörszöveg ettől továbbra is kell. Újraíráskor szükséges: nem a jelenlegi tartalom mellett. | van_tartalom | nem |
| B67 | befagyasztott | A jelenlegi előfordulások között nincs tematikus: gerinc_elem és üres strong feltételt egyszerre teljesítő sor; nem a motívum általános tematikus címkéjéből következik. Újraíráskor szükséges: nem a jelenlegi előfordulások mellett. | van_tartalom | nem |
| B70 | befagyasztott | A Nave-döntések nem csak tematikus motívumokra vonatkoznak; a három formulahelyhez illő téma kiválasztása vagy kizárása szerkesztői kérdés. Újraíráskor szükséges: a témajelöltek és a szerkesztő döntése szerint. | nincs_adat_mondat | nem |
| B76 | befagyasztott | A 66 döntésnaplósor auditja 58 hibás látható szövegrészt talált, például H8414/H0922 szó helyetti számozást. Újraíráskor a ténylegesen lapra kerülő hibás indokokhoz kézi olvasói alak kell. | van_tartalom | nem |

## Pótlási lista

A munkaidők durva emberi munkanagyságrendek, nem mért futásidők. A forrásolvasás és a második kéz ideje a találatok számától függ. A befagyasztás feloldását e jelentés nem kéri és nem végzi el.

| Prioritás | Motívum / bemenet | Pótlás és várható változás |
|---|---|---|
| nem sürgős | ALVIL-001 / B38 | megfelelo_kinyer.py: lxx/beolvas/ellenoriz, BDB-adatok kinyerése, második kéz; motívumonként fél–két munkanap; ellenőrzött megfelelők és rokon nyelvi sorok jelennek meg. |
| nem sürgős | ALVIL-001 / B39 | tanu_kinyer.py és chain_lineage.py; forrásolvasás és független ellenőrzés, fél–két munkanap; Igazolt találat esetén Ókori értelmezők tábla épül; találat nélkül dokumentált kutatási eredmény marad, B39-sor nem írható. |
| nem sürgős | ISTENTISZT-001 / B40 | szakirodalom_kinyer.py beolvas/ellenoriz; célzott bibliográfiai keresés, pontonként 1–3 óra; szakirodalmi sor vagy kimondott hiány jelenik meg. |

Az újraírási és befagyasztott sorok konkrét pótlási munkája a 2. TSV potlas mezőjében áll; ez nem számít újabb valodi_hiany osztálynak. A B76 csak a ténylegesen lapra kerülő, a szókincs- vagy F283-kaput sértő indoklásokhoz kell; az első munka a hash szerinti audit.

## A szerkesztő kérdései

1. Mely konkrét igehelypárok között közöljön igazolt kapcsolatot az ALVIL-001, ANTROP-001 és TEREMT-001 új lapja, és milyen bizonyossággal?
2. Az ANTROP-001 és TEREMT-002 mely másik motívummal, mely igehelyeken kapjon külön motívumközi kapcsolatot?
3. A TEREMT-002 három formulahelyéhez mely Nave-témák illenek, és melyeket kell a szűk határ miatt kizárni?


## Vak második vélemény és eltérések

A Luna az első körben öt, a kiegészítő körben egy motívum–bemenet párt és az 1. lépés adott bemenetleírását kapta; a fő menet indokait nem. Külön feladatmenetben a motívumadatokat olvashatta. Mind a hat pár végső ítélete nem_kell; tartalmi eltérés nincs, ezért egy sor sem változott donteskero-vá.

Az első Luna-válasz B50-nél önellentmondó címkét adott (kell, majd nem_kell), és a cikkíró modelljét tévesztette össze a futó modellel. Ennek feloldását kértem, az első vélemény indokai nélkül. A végső válasz mindkét B50-párra egyértelmű nem_kell ítéletet adott, és a futtatási modell kiválasztását jelölte forrásként. A 3. TSV ezt a végső választ rögzíti. Az ALVIL B40-indokának biztos része a megírt vitatott pont hiánya; az „inaktív” szó nem a teljes Értelmezés tartalmatlanságát jelenti.

## Kimenetek és ellenőrzés

Az 1. TSV 10 bemenetet, a 2. TSV 30 egyedi párt, a 3. TSV 6 vak ítéletet, a 4. TSV 6 egyező kivételtervezetet tartalmaz. A dontes_ref minden tervezetsorban DT-F<nn> helyőrző. A TSV-k tabulátorral, split módszerrel készültek; csv modult nem használtam. Csak az engedélyezett öt új kimenetet írtam. Adat-, kód- és lapfájl nem változott; commit és push nem történt.

## Befejezési audit és javítás

Az ALVIL-001/B76 korábbi donteskero besorolása nem volt kellően alátámasztva. A lapgen.bemenet.olvasoi_indok pontos lathato_reszek, egyversu, olvasoi_hibak és szokincs.talalatok függvényeivel, írás és bytecode-létrehozás nélkül újraellenőriztem mind a 110 döntésnaplósort: 111 különböző látható hash, 0 hiba. A vizsgalt út az indoklas_bontas utáni, a kereszthiv út az első proveniencia-elválasztó előtti szöveget használja; mindkettőt lefedi a vizsgált halmaz. Az öt többes számú megfogalmazás többverses összesítéshez tartozik, ezért egyversu=False mellett szabályos. B76 itt kivetel; a Luna külön vak felülvizsgálata is nem_kell eredményt adott.

A B76 bemenetleírását kiegészítettem a szó helyetti Strong-számmal és az egyversű indokban hibás többes számmal (F283). ANTROP-001 33 sorában ugyancsak 0 hibát találtam: státusza nullarol_keszul marad, de mai indokaihoz nem kell B76. TEREMT-002 66 sorában 58 hibás látható rész van; ezek nem feltétlenül mind kerülnek lapra, az újraíráskor a tényleges fogyasztást kell nézni.

Az ALVIL-001/B39 valodi_hiany besorolása kutatási és dokumentálási munkahiányt jelöl, nem igazolt ókori tanú elhallgatását. A SEMA 2.57 szerint csak ugyanazt a kapcsolatot igazoltan olvasó, ellenőrzött tanú kerülhet B39-be, Remez/Sod helyhez. A 0 sor nem bizonyít sem tanúlétezést, sem tanúnélküliséget; a keresést és ellenőrzést kell pótolni, adatsor csak igazolt találatból írható. A várható új tábla feltételes, nem garantált.
