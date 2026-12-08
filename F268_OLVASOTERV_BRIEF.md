---
cim: Az olvasó újratervezése: döntéstábla, olvasói utak a saját kínálatból, elrendezés mockupon, blokk-jegyzék, navigáció, építési sorrend (kód nélkül)
kod: OLVASOTERV
feladat: 268
allapot: dontesre_var
tipus: felmeres
modell: opus
sav: SERVER
alap: origin/main
merce_vakfolt: a terv olvasói utakat és elrendezést tervez; hogy megtalálja-e benne az olvasó, amit keres, azt csak egy friss alágens útpróbája méri a mockupon, valódi olvasó nem (próbaolvasó csak később, külső közléssel), és a becsült méretek (interlineáris réteg, fejezetkalauz) a terv végén is csak mérési pontok, nem mért értékek
szerkeszto_szava: „a biblia navigációt teljes mértékben újra kell irni” / „a teljes olvasó kis része a motivum olvasó” / „ha ez nem kell felülbirálni mentsük el ter menetként” / „Igen, kerüljön be” / „Igen, mehet” / „a fable tanácsadó véleményét elfogadva inditsuk az olvasó második fázist és cseréljünk integrátort” / „úgy vegyük figyelembe hogy le lesz forditva” / „igen újra vezessük át” / „és igen. ami az erősség igy mélyen van” / „Igen, később” / „ebben benne van az adatvagyon terv lekérdezései? mert abban az előzetes felmérésben amiből kiindultunk benne volt” / „Igen, előtte” / „az nem volt világos az olvasóban, hogy nem csak a motivumot olvassuk, hanem ez egy sajár keszthivatkozás rendszer?” / „dolgozza át a tervet, a motivum igehelyei kereszthivatkozás alkotnak” / „tisztázzuk a licenszet a kjv kell” / „Igen, mind a négyet” (2026-12-06, chat az integrátoron át; a navigációé 2026-11-30; a terv átírására és a második fázisra a „Igen, mehet” és a fable-mondat, DT1088; az utak átdolgozására a „le lesz forditva”, az „újra vezessük át” és az „erősség” mondat, DT1093; az angol változat tervére az „Igen, később”, N285; a 29 lekérdezés vetítésére az „adatvagyon” és az „Igen, előtte”, 3b; a saját kereszthivatkozás szerinti átdolgozásra a „dolgozza át” és az előtte álló mondat, 2026-12-07, DT1094; a KJV-re a „tisztázzuk” mondat; a 4. lépés jóváhagyására az utolsó, 2026-12-07, DT1096)
ad: egy tervdokumentum és egy döntési lista kód nélkül, amelyből a generátortól független részek (navigáció, fejezetlap, szókártya, keresés) külön indíthatók; a szerkesztőtől két döntés: az olvasói utak és az elrendezés
kovetkezo: "A javított menet (6. szakasz, naplok/F268_JAVITAS_2026-12-08.md): a mockup pótlása a hat útra, tartalmi feltétellel és kapuval, amikor szál szabadul; utána te: az A vagy B elrendezés és a fejezetkalauz"
olvas: [naplok/OLVASO_ARCHITEKTURA_VELEMENY_2026-11-30.md, naplok/OLVASO_OFFLINE_JOGOSULTSAG_TERV_2026-11-30.md, naplok/OLVASO_FELULET_STATIKUSAN_2026-12-01.md, naplok/OLVASO_STATIKUS_UJRAVIZSGALAT_2026-12-01.md, naplok/OLVASO_DESIGN_MUNKAFOLYAMAT_2026-11-30.md, naplok/OLVASO_BEKOTESI_leltar.md, DONTESEK.md, IRANY.md]
ir: [naplok/F268_OLVASO_TERV.md, naplok/F268_dontesi_lista.md, naplok/F268_jelentes.md]
fugg: []
---

# Az olvasó újratervezése (kód nélkül)

*Modell: opus tervez, a kattintható mockupot Sonnet-alágens építi · gép: a helyi gép · becslés: egy session, kb. 3–5 session-óra (nem mért) · a szerkesztő két döntése: az utak és az elrendezés · a menet a szerkesztő 2026-12-06-i jóváhagyott vázlata, az integrátor három pontosításával; a 3. szakasz sorrendje a Fable-tanácsadóé (`naplok/FABLE_VALASZ_OLVASOTERV_SORREND_2026-12-06.md`, DT1088)*

## 1. Cél

Az olvasó újraépítésének terve, mielőtt bármi épülne. A tervezés nem a nulláról indul: a döntések és a felmérések megvannak, csak szétszórva. Eredmény: egy tervdokumentum és egy döntési lista, kód nélkül; a generátortól független részek (navigáció, fejezetlap, szókártya, keresés) a terv után külön indíthatók.

## 2. Ami már megvan (kiindulás, nem újrakutatás)

- Az architektúra-vélemény és a döntések: statikus mag + vékony API (DT990), ingyenes Károli és alapszótár (DT983), „angol eredeti” jelölés (DT991), a négy pontosító szabály (DT1007), cím- és kivonat-keresés a nem fizetőnek (DT1003).
- Az offline- és jogosultsági terv a hat eldöntött ponttal (DT983–DT988; nyitott: az árak és a beszámítás).
- Három felmérés: a bibliaszoftverek felülete (`naplok/OLVASO_FELULET_STATIKUSAN_2026-12-01.md`), a lekérdezések (N259), a statikus mockup-felmérés 47 elemmel (#1036).
- Az alapnézet régi mérései és képernyőképei, a design-munkafolyamat jegyzete (`naplok/OLVASO_DESIGN_MUNKAFOLYAMAT_2026-11-30.md`, 5. szakasz: felmérési jegyzet).
- **A blokk-tervezőtábla:** nem fájl, hanem az artifact „Biblialex blokk-tervezőtábla” (`TLL6q6XUeSRyLis2Qu1r9o`, 2026-11-23; nézet × nyelv × mélység × jogosultság; az elrendezés a szerkesztőre vár). A 2. lépés ebből indul (a `kartyak.json` 122 kártyája: 59 blokk, 40 lexikon-szakasz, 18 be nem kötött tábla, 5 bibliaválasztó); ami benne kitöltve van, az a szerkesztő döntése (ma csak 12 kártya jogosultsága, `naplok/F268_dontesi_lista.md` 1.4).

## 3. Lépések

*A sorrend a Fable-tanácsadóé (DT1088): a terv a saját adatunk kártyáiból és az olvasó kérdéseiből indul, nem a más bibliaszoftverek mintáit követő mockup-elemekből; a mockup-elem formaötlet. A régi számozás megfelelése: 2 → 2–3, 3 → 5, 3b → 6, 4 → 7, 5 → 8, 6 → 9 (a DT1075 és a DT1076 „6. lépése” ma a 9.).*

**Szóhasználat (DT971, DT1091):** „szakasz-nézet” helyett **vers nézet** (egy vers az apparátusával) és **kibontott rész** (ugyanez a réteg egy egész részre, versenként bekapcsolva). A Bibliában fejezetek, ill. részek vannak; a „szakasz” szót a terv nem használja.

**A hasznosság mércéje (a 2–4. lépésé).** Egy blokk akkor kell, ha (a) egy jóváhagyott út megnevezett olvasói kérdésére válaszol; (b) magyarul ad választ, vagy „angol eredeti” jelölést kap (DT991; a `hu_pct` kártyánként megvan); (c) megmondható, hány koppintásra van a Károli-szövegtől, mert az alapnézet a Károli-szöveg (S29, DT292). Rangsor: előbb az, amit magyarul csak mi adunk, utána az, amit az olvasó máshol is megkap. Az út dönti el a blokk rétegét és alapállását (be/ki). Az alapnézet egyszerű, az apparátus rétegenként kapcsolható, az előfizetésen belül (DT1092).

1. **Döntéstábla.** Minden olvasóról szóló szerkesztői döntés egy táblában, a forrásával (DT-szám, dátum, szó szerinti idézet); jelölve, ahol két döntés ellentmond egymásnak vagy elavult. **Kész** (#1052; az öt ütközés döntése: #1053, DT1073–DT1077).
2. **Utak és kínálat együtt.** Hat olvasói út, mindegyik az olvasó kérdéseinek sora: (1) igét olvas, benne a „mi van ebben a fejezetben?” kérdés (fejezetkalauz, DT1090); (2) egy szóra kíváncsi; (3) egy motívumot követ végig (a motívumcikk megjelenítése nélkül: „a teljes olvasó kis része a motivum olvasó”; DT1074); (4) keres; (5) telefonon, offline olvas; (6) **egy verset szavanként tanulmányoz** (vers nézet; a kibontott rész ugyanez a réteg egész részre; DT1089). Minden kérdéshez a tervezőtábla 122 kártyájából a válaszoló kártya, a mélysége (rövid / tanulmányi / teljes), a rétege, az alapállása és a koppintásszáma. Amelyik kártya egy út kérdésére sem válaszol, a „nem kell” listára kerül, egy sor indokkal; szabály a 18 be nem kötött táblára és a 40 lexikon-szakaszra is. A 6. úton a jelentéspont, a Károli-pár és az LXX egy réteg három kapcsolója.
3. **Formapárosítás.** A 47 mockup-elem (`naplok/OLVASO_LEKERDEZESEK_STATIKUSAN_2026-12-01.md` „A felület-session mockupjai…” 2.) a kártyákra vetítve, eredetjelöléssel: saját adat / más szoftver mintája / navigáció. Marad, ami legalább egy bent maradt kártyát hordoz, vagy navigáció; az 1–2 útnál többet nem szolgáló, más szoftverből vett elem kérdésként megy a szerkesztőhöz.
4. ⛔ **A szerkesztő első döntése:** a hat út, a sorrendjük, a „nem kell” lista és a 3. lépés kérdései. A kérdés olvasói mondattal, egy ajánlással megy (az integrátoron át).
5. **Az elrendezés mockupon.** Kattintható mockup az alapnézetről, 2–3 változatban, telefonon és asztali gépen (Sonnet-alágens építi, a design system tokenjeivel, friss adatból: a régi mockupok a 2026-10-14-i adatbázisból készültek). Benne a **Jónás 1 két állapotban**: egy vers kinyitva (vers nézet) és az egész rész bekapcsolva (kibontott rész), mobilon és asztalon. Mérve: a közelítő szavak aránya Jónás 1-ben, a görgetési hossz mobilon, a részfájl mérete (kb. +1,7 session-óra, becslés). A réteg alapállásának javaslata (a ritka és pontos jelentéspontú szavak nyitva, a többi kapcsolóval) itt kerül a szerkesztő elé. A változatok után friss kontextusú bírálat (`design:design-critique`) és kontraszt-, billentyűzet-, érintésicél-ellenőrzés (`design:accessibility-review`), a leletekkel együtt. ⛔ **A szerkesztő második döntése:** a választott változat; a szerverkeretek a választott mockuphoz igazodnak, nem fordítva.
6. **Belső útpróba a választott mockupon** (a szerkesztő, 2026-12-06: „Igen, kerüljön be”). Egy friss, a tervet nem ismerő alágens a 2. lépés minden útját végigjárja a kattintható mockupon, telefonon és asztali gépen, és feljegyzi, hol akad el, hol keres feleslegesen, mi hiányzik; a 6. úton azt is, „mit ad ez, amit egy ingyenes BDB nem?”. A leletek a döntési listába kerülnek; ami az elrendezést érinti, a szerkesztő elé. Kb. +0,5 session-óra (becslés).
7. **A teljes blokk-jegyzék adatként.** Minden blokk egy sor: nézet × nyelv × mélység × jogosultság, az adat forrása, és hogy statikus, kliensoldali vagy szerveres. Kiindulás a 2. lépés táblája (a „kell” kártyák) és a felmérések; ebből renderel majd az olvasó.
8. **A bibliai navigáció külön fejezetben**, nulláról: a mai kódból semmi nem kerül át. A 2026-11-30-i jegyzet nyitott kérdése („Mi a legnagyobb baj a maival?”) itt kerül a szerkesztő elé, ha addig nem válaszolt.
9. **Építési sorrend és mérési pontok.** Az interlineáris réteg és — ha a mockupon bent marad — a fejezetkalauz méretét ott kell mérni, ahol eldől, hogy a fejezetlapba kerül vagy külön fájlba (DT1075); a weblap előgenerálásáról a VPS hideg mérése és az 5 000 lapos próba dönt (DT1076). A feliratok javaslata (`design:ux-copy`) és az átadási leírás (`design:design-handoff`) az építés briefjének alapja.

## 4. Hatókör

**Nincs benne:** kód, a mai olvasó javítása (IRANY: „olvasai serverre ne költsünk”), a motívumcikk megjelenítése, árak, próbaolvasói teszt (külső közlés), a generátorhoz kötött részek építése.

**Viszony a 2026-11-30-i design-munkafolyamathoz:** az a mockup nélküli, kódban tervezést írta elő, és nem született róla döntés. Ezt a menet váltja fel, a skilljeit (bírálat, akadálymentesség, feliratok, átadás) az 5. és a 9. lépésbe véve; a jegyzet „Döntésre” pontjai közül a navigációé a 8. lépésbe kerül.

## 6. Javítás (2026-12-08)

A 2. fázis tartalmi elfogadási feltétel nélkül futott (mérve és a két F268-session válaszával: `naplok/F268_JAVITAS_2026-12-08.md` 2.). A szerkesztő 2026-12-08-i döntései (DT-F268p–DT-F268v, `dontesek/uj/f268-olvasoterv-javitas.md`; szó szerint a napló 3. szakaszában) a menetet így módosítják:

- **5. lépés, újra:** a mockup mind a hat olvasói útra, egy felületen; a Design vásznon utanként képsor (asztal, telefon), mellette gépi ütközéstábla (képernyőhely × út); a vers nézetben a DT-F268p jelentéspont-szabálya; a kirakat két fejezete (Jónás 1 a BDB-vel, Máté 12 a Thayerrel), angolul is (DT-F268q), és ott minden elérhető (DT-F268s). Az adatpótlás listája: a napló 5. szakasza.
- **Új elfogadási feltétel (DT-F268u):** a 7. lépés blokk-jegyzéke (az 5. lépés előtt elkészítve a mockup adatához) a napló 4. szakasza szerint; sorrend: gépi kapu → mintaolvasás → böngészős nézés → bírálat és akadálymentesség → a szerkesztő. Mockup ellenőrizetlenül nem megy a szerkesztő elé.
- **6. lépés (útpróba):** a hat út mindegyikén, a leletei az ütközéstáblába.
- **9. lépés, kiegészítve (DT-F268r):** a kirakat a statikus olvasó mérése; a döntési szabály a mérés előtt a szerkesztő elé.
- Nyitva: az A vagy B elrendezés és a fejezetkalauz, a pótolt mockupon.

## 5. Elfogadási feltételek

- A döntéstábla minden sorának van forrása; az ellentmondó vagy elavult sor jelölve.
- Az utak és az elrendezés a szerkesztő szavával (szó szerint) a döntési listában.
- A 122 kártya mindegyike vagy egy út kérdésére válaszol (réteggel, alapállással, koppintásszámmal), vagy a „nem kell” listán áll, egy sor indokkal; a 47 mockup-elem mindegyikének van eredetjelölése és sorsa (marad / kérdés / nem kell).
- A blokk-jegyzék minden sora kitölti a négy dimenziót és a forrást; a tervezőtábla kitöltött döntései változatlanul átkerülnek.
- Minden méret, amelyre építési döntés épül, mérési pontként jelölve, nem becsült értékként.
- (2026-12-08, DT-F268u) Minden blokk, a szükségesnek besorolt lekérdezés és mockup-elem sora kitölti a „mit mutat”, „mi nem állhat benne” és „mi áll, ha nincs adat” oszlopot; a mockup a gépi kapun, a mintaolvasáson és a böngészős nézésen átment, mielőtt a szerkesztő elé kerül.
