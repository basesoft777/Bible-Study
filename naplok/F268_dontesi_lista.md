# F268 — döntési lista: az olvasó újratervezése

*Az F268 brief (`F268_OLVASOTERV_BRIEF.md`) döntési listája. Az 1. szakasz a meglévő szerkesztői döntések táblája (3. szakasz 1. lépés); a 2. lépéstől (olvasói utak) a szerkesztő új döntései a 2. szakasztól kerülnek ide.*

*Modell: `claude-opus-5-5` (kért: Opus). Proveniencia: scope=`DONTESEK.md` (célzott kereséssel: az olvasóról szóló, a „Feladat” vagy a „Kérdés” oszlopban olvasót, szókártyát, navigációt, alapnézetet, offline-t, előfizetést, statikus lapot említő sorok, majd soronként a teljes szöveg), `IRANY.md`, a brief `olvas` listájának naplói (`naplok/OLVASO_ARCHITEKTURA_VELEMENY_2026-11-30.md`, `naplok/OLVASO_OFFLINE_JOGOSULTSAG_TERV_2026-11-30.md`, `naplok/OLVASO_FELULET_STATIKUSAN_2026-12-01.md`, `naplok/OLVASO_STATIKUS_UJRAVIZSGALAT_2026-12-01.md`, `naplok/OLVASO_DESIGN_MUNKAFOLYAMAT_2026-11-30.md`, `naplok/OLVASO_BEKOTESI_leltar.md`), a `NYITOTT_FELADATOK.md` N259 sora, az `IRANY.md` 2026-11-23-i commitja (`d3484dfc`), a blokk-tervezőtábla artifact (`TLL6q6XUeSRyLis2Qu1r9o`: a `kartyak.json` 122 kártyája és az adatbázis `kartyak`, `elrendezes/fo`, `meta/globalis` dokumentumai) | forras=a repó a `claude/f268-dontestabla-15111f` ágon (alap: `fc5d8459`), artifact-verzió `1795461118-131d` | ts=2026-12-06.*

## 1. A meglévő döntések táblája

### Hogyan olvasd

- **Egy sor = egy döntés** (vagy egy döntés egy önálló pontja). A „Döntés” egy olvasói mondat; a „Forrás” a DT-szám vagy a fájl, a dátum, és a szerkesztő szava szó szerint, idézőjelben.
- **Ki döntött:** ahol a forrás „szerkesztői döntés (az integrátor / az orkesztrátor, a felhasználó felhatalmazásával)”, ott ezt írom ki; a többi a szerkesztő saját szava.
- **Idézet nélkül:** ahol a döntésnek van írott, keltezett forrása, de a szerkesztő szava szó szerint nincs a repóban, a sor marad, és a Forrás cellában „(szó szerinti idézet nincs)” áll. Ahol írott forrás sincs, az nem sor, hanem a 1.3 „Hiányzó forrás” tétele.
- **Állapot:** `érvényes` / `elavult: <mi váltotta>` / `ellentmond: <melyikkel>`. Az elavult és az ellentmondó jelölés **jelölés, nem döntés**: a forrás szövegéből jön, és a szerkesztő erősíti meg vagy veti el. Részleges elavulásnál a sor `érvényes`, a cella megnevezi az elavult részt.
- **Hatókör:** az olvasó tartalma, felülete, architektúrája, fizetős és offline rétege, és az újratervezés menete. Kimarad a régi olvasó-szerver tisztán technikai beállítása (tesztkörnyezet, indítás, CI), az egyszeri szövegjavítás és a lexikonlap (nem olvasói) kapuja; ezek listája az 1.5-ben, okkal.

### 1.1 A tábla

| # | Témakör | Döntés (olvasói mondattal) | Forrás | Állapot |
|---|---|---|---|---|
| S01 | Sorrend | Az olvasót újraépítjük, de előbb a lapgenerátor készül el; a régi olvasón nincs több javítókör. | `IRANY.md`, 2026-11-23 (commit `d3484dfc`): „elsődleges feladat a generátor befejezése”; a régi olvasó javításáról: „mint a generátor foltozása” | érvényes |
| S02 | Sorrend | A régi olvasó-szerverre csak nagyon indokolt esetben költünk. | `IRANY.md` „Most NEM”, 2026-11-24: „olvasai serverre ne költsünk csak ha nagyon indokolt” | érvényes |
| S03 | Sorrend | A kiadási minimumban a régi olvasón csak az javul, ami a három lapon látszik, vagy ami halasztással drágul. | `IRANY.md` 1. szál, 2026-11-24: „elfogadom” | érvényes |
| S04 | Sorrend | Az olvasó offline elérése az előfizetés és a megvett modulok kezelésével a generátorral párhuzamosan mehet, és ez a legfontosabb rész. | `IRANY.md` „Párhuzamosan”, 2026-11-30: „ami párhuzamosan mehet induljon”; „Ez a legfontosabb. Ráadásul kezelnie kell az előfizetést, vagy a megvásárolt modulokat.” | érvényes |
| S05 | Hatókör | Az olvasó egy teljes bibliaolvasó; a motívumolvasó csak kis része, ezért a tervezés nem a motívumcikk megjelenítéséből indul. | F268 brief `szerkeszto_szava`, 2026-12-06 (az integrátoron át): „a teljes olvasó kis része a motivum olvasó” | érvényes |
| S06 | Hatókör | A motívumok megjelenítése az olvasóban az „alap” olvasó része. | `IRANY.md` „Utána”, 2026-11-11 és 2026-11-23 (commit `d3484dfc`: „Utána (2026-11-11): a motívumok megjelenítése az olvasóban, ez az „alap” olvasó”) (szó szerinti idézet nincs) | ellentmond: S05 és az F268 hatóköre („Nincs benne: … a motívumcikk megjelenítése”) — olvasata kérdéses: a megjelenítés későbbi lépés, vagy kikerült |
| S07 | Tervezés menete | Az olvasó tervezése kód nélkül, a döntéstáblától az olvasói utakon, a mockupon és a blokk-jegyzéken át az építési sorrendig megy; a terv a szerkesztő két döntésére vár (utak, elrendezés). | F268 brief, 2026-12-06: „ha ez nem kell felülbirálni mentsük el ter menetként” | érvényes |
| S08 | Tervezés menete | A választott mockupon egy friss, a tervet nem ismerő alágens végigjárja az olvasói utakat telefonon és asztali gépen. | F268 brief 3b, 2026-12-06: „Igen, kerüljön be” | érvényes |
| S09 | Tervezés menete | A tervezés kevés körrel, egy hosszú menetben, rögtön kódban, az ágas előnézeten menjen. | `naplok/OLVASO_DESIGN_MUNKAFOLYAMAT_2026-11-30.md` 2., 2026-11-30: „nem akarok sok kört futni ebben , inkább legyen hosszab a tervezés egy gyors ágas nézeten” | elavult: S07 (a brief 4. „Viszony” pontja: „Ezt a menet váltja fel”; a jegyzet láncáról „nem született döntés”) |
| S10 | Tervezés menete | A design-skillek (akadálymentesség, vizuális rendszer, tervbírálat, fejlesztői specifikáció, feliratok) az újraírásnál jönnek elő, a régi olvasón nem. | `IRANY.md` „Utána”, 2026-11-30: „várjon az újraírásig” | érvényes |
| S11 | Navigáció | A bibliai navigáció nulláról készül; a mai navigációból semmi nem kerül át. | `IRANY.md` „Utána”, 2026-11-30: „a biblia navigációt teljes mértékben újra kell irni”; a design-jegyzet: „az újraírás nem ezekből indul” | érvényes |
| S12 | Design | A régi szerverre készült betű- és színválasztó ág (`claude/betu-szin-valaszto-a1599e`) fent van a távoli tárolóban; az újraíráskor nem merge-eljük, hanem a hasznos részét átültetjük. | `naplok/OLVASO_DESIGN_MUNKAFOLYAMAT_2026-11-30.md` 2. és 4.2, 2026-11-30: „Igen, töltsd fel” (a mentésre; az átültetés a jegyzet javaslata, róla nincs szó) | érvényes (a mentés kész) |
| S13 | Architektúra | Az olvasó kerete: statikus mag és vékony API (nem SPA), a blokk-jegyzék adatként, letisztult alapnézet fokozatos elmélyüléssel, a fizetős tartalmat a szerver adja, stabil linkek vers-, szó- és blokkszinten; most nem: natív app, SPA, saját számlázás, közösségi funkció. | DT990, 2026-11-30: „igen” (`naplok/OLVASO_ARCHITEKTURA_VELEMENY_2026-11-30.md`) | érvényes (pontosítja: S14, S15) |
| S14 | Architektúra | Minden blokk és komponens három forrás egyikéből jön: statikus (a generátor írja ki), kliens (a böngészőben dől el: mélység, betű, szín, téma, ugrás) vagy API (keresés, belépés, jogosultság, fizetős blokk); az ingyenes út API nélkül is működik. | `naplok/OLVASO_DESIGN_MUNKAFOLYAMAT_2026-11-30.md` 2., 2026-11-30: „Igen, írd be” | érvényes |
| S15 | Architektúra | A lapterv négy szabálya: a nyilvános lap csak a címtől és az építéskulcstól függ, sütitől nem; a fejezetlap szóadatot és lexikon-számlálót nem ágyaz be; a szó- és a verspanel a böngészőben nyílik, paraméteres lapcím nincs; a fizetős blokk csak az API-ból jön. Hogy a lap előre vagy az első kérésre készül, mérés dönti el. | DT1007, 2026-12-01: „Igen, rögzítsd” | érvényes |
| S16 | Tárhely | Az olvasó a VPS-en fut, elé Cloudflare-gyorsítótár; a statikus előgenerálás megmarad. | DT974, 2026-11-30: „de a vps sokkal nagyobb szabadságot ad, és nem is óriási költség”; „Igen, maradjon” | ellentmond: S15 (DT1007) az előgenerálás mondatában: a DT1007 nyitva hagyja, hogy a lapok előre vagy az első kérésre készülnek (`naplok/OLVASO_STATIKUS_UJRAVIZSGALAT_2026-12-01.md` 5.: a DT974 mondata „az offline csomagra igaz, a weblapokra nem szükségszerű”); a VPS + Cloudflare rész érvényes |
| S17 | Tárhely | Az adatbázis mérete nem köti a tervezést, saját hosting is lehet. | DT127, 2026-10-12: „saját hosting is megoldható” | érvényes |
| S18 | Architektúra (régi #76) | A lapok szerveroldalon, a `pardes.db`-ből készülnek; az adatbázis nem kerül ki a böngészőbe. | DT129 (2), 2026-10-13 (szó szerinti idézet nincs) | elavult: DT990 (a DT129 sorában jelölve, 2026-12-01: „Igen, jelöld”) |
| S19 | Olvasó és közönség (régi #76) | Az elsődleges olvasó a kutató; a kezdőlap a bibliaszöveg; navigáció könyv-, fejezet- és versválasztóval; az első kiadásban magyar szótövezés. | DT129 (4) és (5), 2026-10-13 (szó szerinti idézet nincs) | érvényes; a navigáció része elavult: S11; a (4) „három nézet” része elavult: S30 (DT294) |
| S20 | Olvasó és közönség | A tanulmányozó nem külön webes eszköz, hanem maga az olvasó; Károli-alapú alapolvasó nélkül nincs mire ráülnie. | DT972, 2026-11-30: „én a tanulmányozó alatt is az olvasót értem”; „akkor ez ismét plusz munka lenne, nem is tudom mire ülne rá ha nincs azt alap olvasó károli szöveggel” | érvényes |
| S21 | Fizetős réteg | A fizetés előtti kirakat, ahol az olvasó a mi BDB-nk előnyét látja, nem a szó-lap. | DT971, 2026-11-30: „látszik az előny / ha nem nagyon aprozódik szét - de szerintem ez nem a szó-lap”; „igen, ilyesmire gondoltam, de jöhet más terv , de biztós nem a szó nézet a kirakat” | érvényes |
| S22 | Nyelv | Az angol változat a közös adatból generált nézet, cikkenként fordítva; minden tartalom a biblialex.org alatt, nyelvválasztással. | DT899, 2026-11-22: „biblialex / és nem bibleex”; „rögzítsd ezt az elrendezést” | érvényes |
| S23 | Nyelv | Az olvasó feliratai fordítótáblába kerülnek; a teljes felületi kétnyelvűségről és a cikkfordításról akkor dönt a szerkesztő, ha az angol közönség mellett dönt. | DT897, 2026-11-22: „igen, vedd fel a fordítótábla-szabályt” | érvényes |
| S24 | Nyelv | Két tábla van: a fordítótábla a felület feliratait, az olvasói névtábla a belső kulcsok olvasói nevét tartja; egy kulcs csak az egyikben állhat. | DT906, 2026-11-22: szerkesztői döntés (az orkesztrátor, a felhasználó felhatalmazásával) (szó szerinti idézet nincs) | érvényes |
| S25 | Nyelv | Ahol egy szónak vagy szócikknek nincs magyar fordítása, az angol szöveg áll „angol eredeti” jelöléssel. | DT991, 2026-11-30: „angol eredeti jelölés, rendben” | érvényes |
| S26 | Blokk-jegyzék | A blokk-jegyzék adat, négy tengellyel: nézet × nyelv (HU/EN) × mélység három fokozatban × jogosultság, és a jogosultság a mélység felső határa; az olvasó a jegyzékből renderel, a kapuk mindhárom tengelyen mérnek. | `IRANY.md`, 2026-11-23 (commit `d3484dfc`) (szó szerinti idézet nincs) | érvényes |
| S27 | Blokk-jegyzék | A blokkok összerakása még képlékeny; a blokk–szint hozzárendelést rugalmasan kell kezelni. | DT270, 2026-10-20: „az hogy milyen blokk hogy fog összerakódni még képlékeny, tehát ennek a függőségét rugalmasan kellene kezelni” | érvényes |
| S28 | Jogosultság | A Strong–Károli-párosítás ingyenes (a szóra kötött Károli-alakok, a frázis-keresés és a 4.13 Károli-megfelelők is); a BDB és a Thayer az ingyenes olvasónak rövidebb jelentéssel jelenik meg, teljesen az előfizetőnek és a modul vevőjének. | a tervezőtábla `kartyak.json` `jog.forras` mezője 12 kártyán, 2026-11-23 („a szerkesztő, 2026-11-23: a Strong–Károli-modul ingyenes”; „… a BDB az ingyenesben is megjelenik, rövidebb jelentéssel”; ugyanígy a Thayer); a BDB-mondatot idézőjelben hozza `naplok/OLVASO_OFFLINE_JOGOSULTSAG_TERV_2026-11-30.md` 0. (a Strong–Károli mondat szó szerinti idézete nincs) | ellentmond: S31 (DT623: „fizetős a megjelenítés és a kényelem”) |
| S29 | Alapnézet | Az alapnézet a Károli-szöveg és semmi más; mobilon a szöveg a fő képernyő, minden más felugró. | DT292, 2026-10-22: „Alapértelmezési nézet / a károli szöveg olvasó és semmi más. mindent mást erre kell tervezni. ami mobilon csak pop up lehet” · „mobilon a szöveg a fő képernyő, minden mást felugró” · „felugróban kell megoldani” | érvényes; a „tartós sáv nélkül” része elavult: S38 (DT466) |
| S30 | Alapnézet | Nézetváltó nincs: nézetek helyett rétegek (az interlineáris egy réteg a Károli-szövegen). | DT294, 2026-10-22: „A DT-F134c-re a döntésem: (a) nézetek helyett rétegek, a nézetváltó kikerül.” | érvényes |
| S31 | Fizetős réteg | A teljes Károli–héber/görög párosítás nyílt adat (CC BY 4.0); fizetős a megjelenítés és a kényelem (az olvasó felugrói, a kereső, az offline csomag); külön eladott „Strong-os Károli modul” nincs; a megvett cikk és kötet önálló, nem függ futó modultól. | DT623, 2026-11-05: „tehát lehet nyílt az adat / de lehet fizetős a kényelem az olvasó felületen, vagyis a megjelenítés”; „Igen, rögzítsd” | ellentmond: S28 (Strong–Károli ingyenes), S13 (DT990, `OLVASO_ARCHITEKTURA_VELEMENY` 3.1: a vélemény maga jelzi, hogy a korábbi irány „részben ütközik”) és S36 (DT983: ingyenes offline letöltés és offline keresés); a nyílt adat és az önálló vétel része nem ütközik |
| S32 | Fizetős réteg | Fizetős modell: ingyenes a Károli-olvasó, az alap keresés, kötetenként egy mintaszócikk; mellette fizetős egyszeri modulok (Strong-párosított Károli, magyar BDB, magyar Thayer, motívumlexikon-kötetek), előfizetés és intézményi licenc; BY-SA forrás nem zárható. | DT357, 2026-10-27 (szó szerinti idézet nincs) | érvényes a fizetős modell elvére; a „Strong-párosított Károli” modul elavult: S31 (DT623), az előfizetés formája elavult: S34 (DT963) |
| S33 | Fizetős réteg | A motívumlexikon a kiinduló könyv szerinti kötetekben vehető meg; a megvett kötet nem változik, a hibajavítás ingyenes; kötetközi hivatkozásnál a cím, a meghatározás és a negatív kritérium ingyen látszik. | DT358, 2026-10-27 (szó szerinti idézet nincs) | érvényes |
| S34 | Előfizetés | Egyetlen, mindent tartalmazó előfizetés van, 30 napos időszakkal, automatikus megújulással. | DT963, 2026-11-30: „30 napos mindenelőfizetés / auto megújul” | érvényes |
| S35 | Előfizetés | A modulok (pl. BDB, Thayer) és a motívumcikkek az előfizetés mellett egyenként is megvehetők; a cikk kötetként is. | DT964, 2026-11-30: „a modulok külön-külön is megvehetők - pél. BDB/Thayer - és a motívum cikkek is” | érvényes |
| S36 | Offline | Net nélkül három fokozat: automatikusan az utoljára olvasott fejezetek és a megnyitott kártyák; ingyen letölthető a Károli a Strong-párosítással, az alapszótár és az offline keresés (kb. 6,3 MB); az előfizetői, ill. a megvett modul vagy cikk csomagja (kb. 25 MB). | DT983, 2026-11-30: „1-6 rendben” (`naplok/OLVASO_OFFLINE_JOGOSULTSAG_TERV_2026-11-30.md` D1) | érvényes |
| S37 | Offline | Az előfizetés lejárta után 7 napig nyílik még offline a fizetős tartalom. | DT984, 2026-11-30: „1-6 rendben” (terv D3) | érvényes |
| S38 | Offline | A letöltött fizetős tartalom titkosítás nélkül, három réteggel védett: a szerver csak érvényes jegyre adja ki, fiókhoz kötött vízjel, licencfeltétel; BY-SA réteg technikai korlát mögé nem kerül. | DT985, 2026-11-30: „1-6 rendben” (terv D4) | érvényes |
| S39 | Offline | Fiókonként legfeljebb 3 eszközön lehet offline fizetős csomag; a negyediknél az olvasó maga választ le egyet. | DT986, 2026-11-30: „1-6 rendben” (terv D5) | érvényes |
| S40 | Offline | Lemondáskor a jog a kifizetett időszak végéig él; lejáratkor a fizetős csomag zárolódik, 30 napig a gépen marad, utána törlődik; az ingyenes réteg és a megvett modul, cikk, kötet sosem zárolódik. | DT987, 2026-11-30: „1-6 rendben” (terv D6) | érvényes |
| S41 | Offline | Az első változatban nincs szinkron: az olvasási hely és a könyvjelző a készüléken marad; a másodikban a belépett olvasónak szinkronizál; jegyzet csak igazolt igény után. | DT988, 2026-11-30: „1-6 rendben” (terv D8) | érvényes |
| S42 | Keresés | A nem fizető olvasó a motívumcikkek címében és kivonatában keres; a teljes szöveg indexe a fizetős csomag része. | DT1003, 2026-12-01: „Cím és kivonat” | érvényes |
| S43 | Keresés | Az `ADATVAGYON_TERV` olvasói lekérdezései közül az a négy, amelyre a statikus terv nem adott megoldást, követelményként kerül az újraírásba. | N259, 2026-12-01: „Igen, vedd fel” (előtte: „a lekerédezések a tervben működnek statikus lappal. mert ezt sehol nem láttam”) | érvényes |
| S44 | Felület, később | Két fordítás egymás mellett, együtt görgetve: bekerül a blokk-jegyzékbe, de nem az első kiadásba, előtte költségbecslés. | DT999, 2026-12-01: szerkesztői döntés (az integrátor, a felhasználó felhatalmazásával): „Igen, később” | érvényes |
| S45 | Felület, később | Szabad nyelvtani szűrés és szerkezeti keresés később, kutatói rétegként, szerveren, a fizetős csomagban. | DT1000, 2026-12-01: szerkesztői döntés (az integrátor, a felhasználó felhatalmazásával): „Később, fizetősen” | érvényes |
| S46 | Felület, később | Olvasási terv később lesz; hang és kvíz nem lesz. | DT1001, 2026-12-01: szerkesztői döntés (az integrátor, a felhasználó felhatalmazásával): „Olvasási terv igen” | érvényes |
| S47 | Licenc | A KJV Strong-címkéi minden nyilvános kiadásból kimaradnak (GPL); a Mounce-szótár (MCGED) csak nem kereskedelmi kiadásban áll, forrásmegjelöléssel. | DT124, 2026-10-12 (a felhasználó a chatben; szó szerinti idézet nincs) | érvényes (a tervezőtábla `licenc` mezője ugyanezt hordozza 3 kártyán) |
| S48 | Szöveg | Modernizált Károli-réteg a Bible Discovery szintjén (helyesírás és igealak, szókincs és szórend nélkül); az 1908-as szöveget nem írja felül, kapcsolóval váltható. | DT128, 2026-10-13 (szó szerinti idézet nincs: „a modernizálás szintje az, amit a Bible Discovery HUN modulja mutat” a döntés összefoglalója) | érvényes |
| S49 | Szöveg | Az olvasópult folyó szöveg kis versszámokkal; az interlineáris és a munkaasztal versenként. | DT148, 2026-10-14 (szó szerinti idézet nincs) | érvényes a folyó szövegre; a munkaasztal része elavult: S51 (DT459), a nézetek: S30 (DT294) |
| S50 | Részletek | A felugró tartalma attól függ, hogy versre vagy szóra koppint; kis képernyőn felugró, nagyon oldalsó, állandó párhuzamos blokk (határ: 900 px). | DT293, 2026-10-22: „a felugró tartalma viszont változik / attól függően hogy az vers vagy szó” · „ha kisebb a képernyő akkor az felugró, ha nagyobb akkor az oldalsó állandó párhuzamos blokk” · „Igen ez jó.”, „jó telefonon” | érvényes; a „fejezet-kalauz mint üres állapot” („igen”) része elavult: S52 (DT464) |
| S51 | Alapnézet | Munkaasztal nézet nem lesz, és verslista-réteg sem. | DT459, 2026-10-22: „Munkaasztal nézet nem is lessz. Igy a verslista elem sem” | érvényes |
| S52 | Üres állapot | Kijelölés nélkül nincs fejezet-kalauz; a kalauz gombja is kimarad. | DT464, 2026-10-22: „a” | ellentmond: az F268 brief 6. lépése („Az interlineáris réteg és a fejezetkalauz méretét ott kell mérni …”) |
| S53 | Téma | Az alapértelmezett téma a világos, a sötét választható; „Rendszer” lehetőség is marad, a választás a böngésző helyi tárában. | DT295, 2026-10-22: „a sötét téma választható marad, az alapértelmezett a világos.”; DT461, 2026-10-22: „ez a döntés” | érvényes |
| S54 | Felület | A Strong-számmal párosított szavak aláhúzása kapcsolható; Rendszer/Világos/Sötét témaváltó. | DT152, 2026-10-14 (szó szerinti idézet nincs) | érvényes (a kapcsoló helye: S57) |
| S55 | Arculat | Az olvasó stílusa a mockup világos színsémája és betűkészlete. | DT296, 2026-10-22: „az új stilus a szerveren a mocup világis szinsémája és betükészlete” | érvényes; a 60ch-s sorhossz és a középre igazított rács elavult: S57 (DT467) |
| S56 | Arculat | Egy arculat van: a lexikonlap és a lektor-felület is az olvasó betűit és színeit kapja; a design system gépi és kézi részét a leltár javaslata szerint frissítjük. | DT764, 2026-11-11: „a”; DT763, 2026-11-11: „ezeket csináljuk” | érvényes |
| S57 | Felület | A szöveg kitölti a helyet (nincs alap-sorhosszkorlát, a sorszélesség választható); a „Strong számok” kapcsoló a fő navigációs sorban áll, keskeny kijelzőn „Strong” felirattal. | DT467, 2026-10-23: „Még mindig túl sok a kitöltetlen hely a Károli blokk és a vers blokk között. Ha csak a Károli blokk jelenik meg ott is sok a Margó, a kitöltetlen hely”; „A Strong ki be kapcsolása is a fő navigációban legyen”; „Legyen Strong számok”; „Ne kapcsolt szavak”; „A” | érvényes; a „fő navigáció” helymegjelölés a navigáció-újraírással (S11) új navigációra vonatkozik |
| S58 | Navigáció | A navigáció telefonon is felül marad, ragadós sávban, a beállításokkal és a könyvválasztóval. | DT466, 2026-10-23: „Telefonon is felül” | érvényes (a mai sáv kódja nem kerül át, S11; a követelményt az S11 nem vonja vissza — megerősítendő) |
| S59 | Keresés | A kereső javaslatlistája a böngészőben, a könyvnevekre és az igehely-mintára, új szerveres végpont nélkül. | DT463, 2026-10-22: „ez a döntés” | érvényes |
| S60 | Felület | „Másolás forrással” gomb nem lesz. | DT465, 2026-10-22: „nem kell” | érvényes |
| S61 | Részletek | A széles táblák a részletek lapján saját, vízszintesen görgethető dobozban állnak; görgetés a görgetésben nincs, a lap teljes képernyőre nyitható. | DT468, DT469, 2026-11-01: „javaslatod szerint” | érvényes |
| S62 | Rétegek, címek | A rétegállapot sütiben (`pardes_reteg`, csak kapcsoláskor) és a `?reteg=il` paraméterben él; a régi nézet-linkek átirányítanak. | DT458, 2026-10-22: „ez a döntés” | ellentmond: S15 (DT1007: sütitől független nyilvános lap, paraméteres lapcím nincs) |
| S63 | Statikus kiadás | A régi statikus export az új elrendezéssel, rétegek nélkül, ugyanabból a sablonból ír. | DT460, 2026-10-22: „ez a döntés” | elavult: S13, S15 (DT990, DT1007: a statikus mag váltja a régi exportot) |
| S64 | Keresés | A magyar szókeresés alapja: szóalak ∪ szótári alak, a Strong-ággal bővített móddal kapcsolóval; a frázis-keresés a szótokenekből. | DT146 (2), (3), 2026-10-14 (szó szerinti idézet nincs) | érvényes |
| S65 | Szókártya | A szókártyán a BDB jelentéspontja „A BDB besorolása” címkével áll, kétes besorolásnál jelölés nélkül. | DT914 (1), 2026-11-22: „mindkettőt elfogadom, a többi feljegyzés marad” | érvényes |
| S66 | Szókártya | A szókártya „Ebben a versben” dobozában nem áll a mért pontosság. | DT733, 2026-11-10: „semmi helye ott” | érvényes |
| S67 | Szókártya | A szó-lap fejében magyar alapjelentés áll (a magyar BDB-ből, híján az angol Strong-glosszából); az angol glossza a szótár-blokkban marad. | DT149, 2026-10-14 (szó szerinti idézet nincs) | elavult: DT813 (a sorrend: magyar glossza → magyar BDB-fejsor → angol; a DT813 forrása: 1.3) |
| S68 | Szótár | A magyar BDB-szócikk gépi bontással, „hibás határ előfordulhat” jelzéssel és „Lefordítva · modell, dátum” sorral jelenik meg. | DT150, 2026-10-14 (szó szerinti idézet nincs) | érvényes |
| S69 | Adat a lapon | Ami a main-en látszott, az újra látszik: olvasói alak (belső kód helyett olvasói név) megengedett, az adat elvétele nem (pl. versszámozás-osztály, doménkód, UBS-azonosító). | DT948, DT949, 2026-11-23: szerkesztői döntés (az integrátor, a felhasználó felhatalmazásával), a szerkesztő szabálya: „ami a main-en látszott, az újra látszik”, „egyre kevesebb adat áll a lapon” | érvényes |
| S70 | Adat a lapon | Ahol egy forrásban nincs szócikk, az olvasó ezt őszintén jelzi, nem tölt helyőrzővel (pl. LSJ). | DT959, 2026-11-24: szerkesztői döntés (az integrátor, a felhasználó felhatalmazásával) (szó szerinti idézet nincs) | érvényes |

### 1.2 Számok

*Gépi számolás a tábla „Állapot” és „Forrás” oszlopán.*

- **Sorok:** 70.
- **Ellentmondó sor (`ellentmond:`):** 6 — S06, S16, S28, S31, S52, S62. Öt ütközés: S05–S06 (a motívum-megjelenítés helye), S15–S16 (előgenerálás), S28–S31 (ingyenes-e a Károli–Strong megjelenítése; az S31 az S13-mal és az S36-tal is ütközik), S52 és a brief 6. lépése (fejezetkalauz), S62–S15 (süti és paraméteres cím).
- **Elavult sor (`elavult:`):** 4 egészében — S09, S18, S63, S67; további 6 `érvényes` sorban egy rész elavult — S19, S29, S32, S49, S50, S55. Két érvényes sor (S57, S58) a navigáció-újraírás miatt megerősítendő.
- **Idézet nélküli sor** (írott, keltezett forrás van, a szerkesztő szava szó szerint nincs): 16 — S06, S18, S19, S24, S26, S28 (a Strong–Károli rész), S32, S33, S47, S48, S49, S54, S64, S67, S68, S70.
- **Hiányzó forrás (1.3):** 6 tétel.

### 1.3 Hiányzó forrás

Ezek döntésként szerepelnek a repóban, de a szerkesztő szava nem található hozzájuk; ezért nem sorok.

1. **„Saját app most nem; UniqueBible-fork nem (GPL-3.0).”** (`IRANY.md` „Rád vár”, 2026-12-01.) A DT1007 szerkesztői szava („Igen, rögzítsd”) a négy laptervi szabályra szól; az appról és a forkról a felülvizsgálat ajánlása szól, szerkesztői szó nincs.
2. **A sorrend: „generátor → alap olvasó → szakasz-nézet → fizetős réteg”.** (`IRANY.md` BDB-sor; `naplok/OLVASO_DESIGN_MUNKAFOLYAMAT_2026-11-30.md` 1. E sor: „(DT972)”.) A DT972 idézett szavai a tanulmányozóról szólnak, a sorrendet nem mondják ki.
3. **„A kirakat a szakasz-nézet.”** (`IRANY.md` BDB-sor.) A DT971 szava csak azt mondja, hogy nem a szó-lap; a szakasz-nézet a javaslat volt („jöhet más terv”).
4. **Az elfogadott betűk és színek** (10 színséma, 3 betűkészlet; design-vászon `K3BdHcDEDReDYAVSmYUrx6`, 2026-11-21; `naplok/OLVASO_DESIGN_MUNKAFOLYAMAT_2026-11-30.md` 1. B sor). Az „elfogadott” szóhoz szerkesztői szó vagy DT nincs a repóban.
5. **DT813 (B): az alapjelentés sorrendje** (magyar glossza → magyar BDB-fejsor → angol; 2026-11-12). A sor „Döntés” cellája csak „(B)”: nem nevezi meg, ki döntött, és idézet sincs. (Az S67 elavultságát ez a sor adja.)
6. **A próbaidő: 14 nap, kártya nélkül** (`naplok/OLVASO_OFFLINE_JOGOSULTSAG_TERV_2026-11-30.md` D3, „a 10-28-i jegyzet”). A 10-28-i döntés forrása nem található a repóban.

### 1.4 Ami nem döntés (nyitott vagy javaslat), és ezért nem sor

- **A blokk-tervezőtábla kitöltése:** az artifact adatbázisa üres (`kartyak`: 0 dokumentum; `elrendezes/fo` és `meta/globalis`: nincs). A szerkesztő egyetlen kártyát sem érintett, az elrendezés és a mélységi fokozatok (javaslat: rövid / tanulmányi / teljes) megerősítése nem történt meg; a tábla 7 általános kérdése nyitott. A kiinduló értékek közül csak a 12 kártya jogosultsága hivatkozik a szerkesztőre (S28), és 3 kártya licence a DT124-re (S47).
- **DT811** (a bibliaválasztó: a választás a címben) és **DT814** (a szókártya nézetkapcsolója): 🟡, végrehajtói javaslat, „a böngészős átnézés dönt”. A DT811 egy része a szerkesztőé („a választóba csak szószintű Strong-kapcsolatú szöveg kerül … a Targum és a Vulgata nem”, 2026-11-12), de szó szerinti idézet nélkül, egy nyitott sorban.
- **DT-F86a–g** (freemium-határ, rétegcsomag, forrás-szintek, eseménycsatorna, PWA, lejárat): az F86 brief `dontesre_var`, a DONTESEK-be nem kerültek; az offline terv részben átvette őket (D4, D6).
- **DT365** (az eladói forma): 🟡 javaslat.
- **Az offline terv nyitott pontjai:** az árak, és hogy a megvett cikk ára beszámít-e a kötetbe.
- **A DT1007 nyitott pontjai:** a lap előre vagy az első kérésre készül; a szókártya offline adatként; az iOS-offline próba; a UniqueBible-modulexport.
- **A design-munkafolyamat 4. pontjai:** 1. (a lánc), 3. (a navigáció kiindulópontja: „Mi a legnagyobb baj a maival?”), 4. (a design system neve), 5. (a tervezőtábla kitöltésének ideje): választ nem találtam.
- **Az architektúra-vélemény 5. pontjának „fizetőfal elve”:** külön DT nincs róla; a gyakorlatban a DT983 (ingyenes offline Károli és alapszótár) döntötte el (S36).

### 1.5 Kívül hagyott, olvasót érintő DT-k (a hatókörön kívül)

| DT | ok |
|---|---|
| DT160, DT161, DT903 | a régi szerver tesztkörnyezete, indítása és push előtti tesztje |
| DT146 (1), (4)–(6) | a régi szerver keretrendszere, sütije és mérési módszere (a (2), (3): S64) |
| DT147, DT220, DT221, DT223, DT224, DT297–DT300 | a régi #76 lekérdezés-egyezése, mérése és lezárása |
| DT-M1 | a régi feladatsorrend (#25a/#25b) |
| DT151 | adathiány-jelzés a régi szerveren, amíg a tábla a DB-be kerül |
| DT214 | a KJV-megjelenítés feladat-szétválasztása (a párhuzamos szöveg: S44) |
| DT462 | a régi brief `ir` mezője |
| DT550 | egyszeri hamis felirat kivétele a régi olvasóból |
| DT907 | a lapgen kártyamodelljének belső felülete |
| DT919, DT935 | folyamatszabály (gyors sáv, javítás a brief határán túl) |
| DT375, DT690–DT693, DT750, DT751 | a lexikonlap (nem az olvasó) generált szövege és kapuja |

## 2. A szerkesztő döntései az F268 menetében

### 2.1 Az 1.1 öt ütközése (2026-12-06)

*Az 1.1 hat ellentmondó sorának (öt ütközés) eldöntése. A kérdést az 1. lépés session-je az integrátoron át vitte a szerkesztő elé; a válasz az integrátor üzeneteiben jött (2026-12-06): négy pontot a szerkesztő, egyet (S62) az integrátor döntött a felhatalmazásával. A döntéssorok helyőrzővel: `dontesek/uj/f268-dontesek-2.md` (DT1073–e).*

| Ütközés | Kérdés (ahogy a szerkesztő kapta) | Döntés | Forrás | Hatás az 1.1 soraira |
|---|---|---|---|---|
| S28–S31 | „Ingyenes legyen-e az olvasóban a Károli szövegének Strong-számos párosítása (a szóra koppintva a héber/görög szó és a rövid szótári jelentés)?” | Ingyenes; fizetős marad a teljes BDB és Thayer, a kereső többlete, a cikkek és a kötetek. | a szerkesztő, 2026-12-06: „Ingyenes (Javasolt)” (DT1073) | S28 érvényes; S31 megjelenítési része felülírva (a DT623 sorában jelölve), a nyílt adat és az önálló vétel része érvényes |
| S05–S06 | „Az „alap” olvasó része legyen-e a motívumok megjelenítése (pl. egy versnél jelezni, mely motívumhoz tartozik)?” | Benne marad kis részként (jelzés, átlépés); a tervezés nem ebből indul, a teljes cikk megjelenítése későbbi lépés. | a szerkesztő, 2026-12-06: „Benne marad (Javasolt)” (DT1074) | S05 és S06 érvényes, ebben az olvasatban |
| S52 | „Legyen-e fejezetkalauz (rövid áttekintés a fejezetről) az új olvasóban?” | Újra kérdés: ha egy olvasói útnak kell, a mockupon dől el; addig a 6. lépés nem méri a méretét. | a szerkesztő, 2026-12-06: „Az utak döntsék el (Javasolt)” (DT1075) | S52 a régi olvasóé; az új olvasóban a 2–3. lépés dönt |
| S16 | „Az előgenerálás csak az offline csomagnál kötelező, a weblapnál a mérés dönt. Jóváhagyod?” | Az előgenerálás csak az offline csomagnál kötelező (a DT974 mondata erre szól); a weblapnál a VPS hideg mérése és az 5 000 lapos próba dönt, a blokk-jegyzék után, a terv 6. lépésében. | a szerkesztő, 2026-12-06: „Igen, jóváhagyom” (DT1076) | S16 a VPS + Cloudflare részben érvényes, az előgenerálás-mondata nem kötelező |
| S62 | — (nem ment a szerkesztő elé) | A DT1007 „sütifüggetlen lap” szabálya dönt; a rétegállapot, ha megmarad, a böngésző helyi tárában él, a lap címe és tartalma attól független. | szerkesztői döntés (az integrátor, a felhasználó felhatalmazásával), 2026-12-06 (DT1007: „Igen, rögzítsd”) (DT1077) | S62 a régi olvasóé; az új olvasóban az S15 érvényes |

### 2.2 A terv sorrendje, a hatodik út és a kirakat (2026-12-06)

*A szerkesztő a Fable-tanácsadó két válaszát (`naplok/FABLE_VALASZ_OLVASOTERV_SORREND_2026-12-06.md`) kérte és fogadta el; a kérdéseket és a válaszokat az integrátor vitte, szó szerint. A döntéssorok helyőrzővel: `dontesek/uj/f268-utak-kinalat-e121e8.md` (DT-F268f–j). A brief 3. szakasza ezek szerint íródott át (F268.2).*

| Tárgy | Döntés | Forrás | Hatás a tervre |
|---|---|---|---|
| A terv sorrendje | Döntéstábla → utak és kínálat (a 122 kártyából) → formapárosítás eredetjelöléssel → ⛔ utak és „nem kell” → mockup a Jónás 1 két állapotával, útpróba, teljes jegyzék, navigáció, építési sorrend. | a szerkesztő, 2026-12-06: „Igen, mehet” (a kérdés: „Mehet így a terv átírása, a próbával együtt?”); utána: „a fable tanácsadó véleményét elfogadva inditsuk az olvasó második fázist és cseréljünk integrátort” (DT-F268f) | a brief 3. szakasza 9 lépésre bomlik; a mockup-elem formaötlet, nem kiindulás |
| A hatodik út | „Egy verset szavanként tanulmányoz (vers nézet; a kibontott rész ugyanez a réteg egész részre).” | a szerkesztő, 2026-12-06: „igen” (DT-F268g) | a kirakat saját utat kap |
| A kalauz kérdése | Az „igét olvas” út kérdése: „mi van ebben a fejezetben?” | a szerkesztő, 2026-12-06: „igen” (DT-F268h) | a fejezetkalauz nem esik ki csendben; a sorsa a mockupon dől el (DT1075) |
| A kirakat egysége | A vers nézet; a kibontott rész ugyanennek a rétegnek az egész részre bekapcsolt állapota, először Jónás 1-en; a mockup a Jónás 1 két állapotával dönt; szóhasználat: „vers nézet”, „kibontott rész” (DT971). | a szerkesztő, 2026-12-06: „a szakasz nézet, nekem a vers nézet, erről egyeztessünk ha nem igy érted”, „de fejezetek vagy részek vannak a bibliában”, „nem tudom előre megitélni / amiben jobban látszik a plusszunk - kérdezzük az előbbi fable tanácsadót”; a válasz után: „a fable tanácsadó véleményét elfogadva …” (DT-F268i) | az 1.3 3. tétele („A kirakat a szakasz-nézet”, forrás nélkül) ezzel forrást kap, módosított tartalommal |
| Az elsődleges olvasó | Nem kell előre eldönteni: az alapnézet egyszerű (a Károli-szöveg), az apparátus rétegenként kapcsolható, az előfizetésen belül. | a szerkesztő, 2026-12-06: „ezt nem tudom eldönteni, és nehéz előre eldönteni, egy felmérés alapján a zsúfolt bonyolult kezdőkép elriaszt, de kitaláltuk a apparátus kapcsolókat. amit az elfizetésen belül az olvasó kiválaszthat” (DT-F268j) | az S19 („az elsődleges olvasó a kutató”) a mérce alapja helyett a rétegek döntenek: az alapállás minden blokknál az úton dől el |

### 2.3 A 4. lépés: az utak és a „nem kell” lista (nyitott)

*A 4. lépés ⛔ kérdése (a hat út, a sorrendjük, a „nem kell” lista, a két kártya és a 14 kérdés-elem) nyitott. Előtte egy részdöntés született a tervezőtábla bővítéséről.*

| Tárgy | Döntés | Forrás | Hatás a tervre |
|---|---|---|---|
| A 12 új kártya (a tábla bővítése, `naplok/PLUSZ_ADATBLOKK_FELMERES_2026-12-06.md` 6. és 10.) | 11 kártya bekerül a tervezőtáblába; a `vers.verslancok` engedély nélkül nem. A hat hatástörténeti kártya (Targum, Vulgata, Glossa, egyházatyák, rabbinikus helyek, versláncok) a lexikonlap rétege, nem olvasói út; a 6. útra a `vers.valtozat`, `vers.jelentespont`, `vers.nyelvtani`, `vers.gorog_morf`, a 2. útra a `szo.rokon_nyelvek`, `szo.kiejtes`. Ez nem a hat út jóváhagyása. | a szerkesztő, 2026-12-06, az integrátoron át, szó szerint: „Igen, így”, erre a kérdésre: „Bekerüljön a 11 új kártya a tervezőtáblába, és utána egyben hagyod jóvá az olvasótervet?” | `naplok/F268_OLVASO_TERV.md` 2.: 134 kártya; 62 kell, 70 nem kell, 2 kérdés; a „nem kell” lista hat sora a felmérés szerint felülvizsgálva (a `vers.lxx_tobblet` „nincs adata” indoka hamis volt: 106 jelölt sor van, a kártya a 6.5-re került) |
