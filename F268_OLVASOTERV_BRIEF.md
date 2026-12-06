---
cim: Az olvasó újratervezése: döntéstábla, olvasói utak, elrendezés mockupon, blokk-jegyzék, navigáció, építési sorrend (kód nélkül)
kod: OLVASOTERV
feladat: 268
allapot: nem_indult
tipus: felmeres
modell: opus
sav: SERVER
alap: a szerkesztő indító szava (a DT1004 „csak a generátor fut” feloldása az olvasó tervére); addig nem indul
merce_vakfolt: a terv olvasói utakat és elrendezést tervez; hogy megtalálja-e benne az olvasó, amit keres, azt csak egy friss alágens útpróbája méri a mockupon, valódi olvasó nem (próbaolvasó csak később, külső közléssel), és a becsült méretek (interlineáris réteg, fejezetkalauz) a terv végén is csak mérési pontok, nem mért értékek
szerkeszto_szava: „a biblia navigációt teljes mértékben újra kell irni” / „a teljes olvasó kis része a motivum olvasó” / „ha ez nem kell felülbirálni mentsük el ter menetként” / „Igen, kerüljön be” (2026-12-06, chat az integrátoron át; a navigációé 2026-11-30)
ad: egy tervdokumentum és egy döntési lista kód nélkül, amelyből a generátortól független részek (navigáció, fejezetlap, szókártya, keresés) külön indíthatók; a szerkesztőtől két döntés: az olvasói utak és az elrendezés
kovetkezo: "Te: az olvasói utak jóváhagyása (2. lépés), majd az elrendezés választása a mockupokon (3. lépés)"
olvas: [naplok/OLVASO_ARCHITEKTURA_VELEMENY_2026-11-30.md, naplok/OLVASO_OFFLINE_JOGOSULTSAG_TERV_2026-11-30.md, naplok/OLVASO_FELULET_STATIKUSAN_2026-12-01.md, naplok/OLVASO_STATIKUS_UJRAVIZSGALAT_2026-12-01.md, naplok/OLVASO_DESIGN_MUNKAFOLYAMAT_2026-11-30.md, naplok/OLVASO_BEKOTESI_leltar.md, DONTESEK.md, IRANY.md]
ir: [naplok/F268_OLVASO_TERV.md, naplok/F268_dontesi_lista.md, naplok/F268_jelentes.md]
fugg: []
---

# Az olvasó újratervezése (kód nélkül)

*Modell: opus tervez, a kattintható mockupot Sonnet-alágens építi · gép: a helyi gép · becslés: egy session, kb. 3–5 session-óra (nem mért) · a szerkesztő két döntése: az utak és az elrendezés · a menet a szerkesztő 2026-12-06-i jóváhagyott vázlata, az integrátor három pontosításával*

## 1. Cél

Az olvasó újraépítésének terve, mielőtt bármi épülne. A tervezés nem a nulláról indul: a döntések és a felmérések megvannak, csak szétszórva. Eredmény: egy tervdokumentum és egy döntési lista, kód nélkül; a generátortól független részek (navigáció, fejezetlap, szókártya, keresés) a terv után külön indíthatók.

## 2. Ami már megvan (kiindulás, nem újrakutatás)

- Az architektúra-vélemény és a döntések: statikus mag + vékony API (DT990), ingyenes Károli és alapszótár (DT983), „angol eredeti” jelölés (DT991), a négy pontosító szabály (DT1007), cím- és kivonat-keresés a nem fizetőnek (DT1003).
- Az offline- és jogosultsági terv a hat eldöntött ponttal (DT983–DT988; nyitott: az árak és a beszámítás).
- Három felmérés: a bibliaszoftverek felülete (`naplok/OLVASO_FELULET_STATIKUSAN_2026-12-01.md`), a lekérdezések (N259), a statikus mockup-felmérés 47 elemmel (#1036).
- Az alapnézet régi mérései és képernyőképei, a design-munkafolyamat jegyzete (`naplok/OLVASO_DESIGN_MUNKAFOLYAMAT_2026-11-30.md`, 5. szakasz: felmérési jegyzet).
- **A blokk-tervezőtábla:** nem fájl, hanem az artifact „Biblialex blokk-tervezőtábla” (`TLL6q6XUeSRyLis2Qu1r9o`, 2026-11-23; nézet × nyelv × mélység × jogosultság; az elrendezés a szerkesztőre vár). A 4. lépés ebből indul; ami benne kitöltve van, az a szerkesztő döntése.

## 3. Lépések

1. **Döntéstábla.** Minden olvasóról szóló szerkesztői döntés egy táblában, a forrásával (DT-szám, dátum, szó szerinti idézet); jelölve, ahol két döntés ellentmond egymásnak vagy elavult. Kb. fél-egy session-óra.
2. **Négy-öt olvasói út, mielőtt bármit rajzolnánk.** Például: igét olvas; egy szóra kíváncsi; egy motívumot követ végig (a motívumcikk megjelenítése nélkül: „a teljes olvasó kis része a motivum olvasó”); keres; telefonon, offline olvas. Minden úthoz: melyik mockup-elem kell hozzá (a 47-ből) és melyik nem. ⛔ **A szerkesztő első döntése:** ezek-e az utak, és mi a sorrendjük.
3. **Az elrendezés.** Kattintható mockup az alapnézetről, 2–3 változatban, telefonon és asztali gépen (Sonnet-alágens építi, a design system tokenjeivel). A változatok után friss kontextusú bírálat (`design:design-critique`) és kontraszt-, billentyűzet-, érintésicél-ellenőrzés (`design:accessibility-review`), a leletekkel együtt kerül a szerkesztő elé. ⛔ **A szerkesztő második döntése:** a választott változat; a szerverkeretek a választott mockuphoz igazodnak, nem fordítva.
3b. **Belső útpróba a választott mockupon** (a szerkesztő, 2026-12-06: „Igen, kerüljön be”). Egy friss, a tervet nem ismerő alágens a 2. lépés minden útját végigjárja a kattintható mockupon, telefonon és asztali gépen, és feljegyzi, hol akad el, hol keres feleslegesen, mi hiányzik. A leletek a döntési listába kerülnek; ami az elrendezést érinti, a szerkesztő elé. Kb. +0,5 session-óra (becslés).
4. **A blokk-jegyzék adatként.** Minden blokk egy sor: nézet × nyelv × mélység × jogosultság, az adat forrása, és hogy statikus, kliensoldali vagy szerveres. Kiindulás a tervezőtábla artifact és a felmérések; ebből renderel majd az olvasó.
5. **A bibliai navigáció külön fejezetben**, nulláról: a mai kódból semmi nem kerül át. A 2026-11-30-i jegyzet nyitott kérdése („Mi a legnagyobb baj a maival?”) itt kerül a szerkesztő elé, ha addig nem válaszolt.
6. **Építési sorrend és mérési pontok.** Az interlineáris réteg és a fejezetkalauz méretét ott kell mérni, ahol eldől, hogy a fejezetlapba kerül vagy külön fájlba. A feliratok javaslata (`design:ux-copy`) és az átadási leírás (`design:design-handoff`) az építés briefjének alapja.

## 4. Hatókör

**Nincs benne:** kód, a mai olvasó javítása (IRANY: „olvasai serverre ne költsünk”), a motívumcikk megjelenítése, árak, próbaolvasói teszt (külső közlés), a generátorhoz kötött részek építése.

**Viszony a 2026-11-30-i design-munkafolyamathoz:** az a mockup nélküli, kódban tervezést írta elő, és nem született róla döntés. Ezt a menet váltja fel, a skilljeit (bírálat, akadálymentesség, feliratok, átadás) a 3. és 6. lépésbe véve; a jegyzet „Döntésre” pontjai közül a navigációé az 5. lépésbe kerül.

## 5. Elfogadási feltételek

- A döntéstábla minden sorának van forrása; az ellentmondó vagy elavult sor jelölve.
- Az utak és az elrendezés a szerkesztő szavával (szó szerint) a döntési listában.
- A blokk-jegyzék minden sora kitölti a négy dimenziót és a forrást; a tervezőtábla kitöltött döntései változatlanul átkerülnek.
- Minden méret, amelyre építési döntés épül, mérési pontként jelölve, nem becsült értékként.
