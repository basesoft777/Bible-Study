# Tervező (Opus, Plan): a Thayer nem zsoltáros versszámai (2026-12-23)

**Igen, javítsuk most, a zsoltárokkal együtt, de a gazda listája így még nem írható be.** (1)
A 143 helyből 140 jó, 2 rossz versre vinne, 1-nél nincs mit átváltani. Jeremiásnál mind az 58 jó. (2)
Ha kimarad, 135 link ma is másik versre viszi az olvasót, például a „Jer 38:15” (Ráhel siratása) Jeremiás és Sedékiás beszélgetésére. (3)
A 89 kétes helyen ne töröljük vakon a linket: olvasatom szerint kb. 46 ma is jó versre visz. Előbb el kell olvasni őket. (4)
A Thayer szövege nem változik. Csak az a kérdés, hogy a zsoltárokra adott „Igen, javítsuk” a többi könyvre is álljon-e. (5)

*Alap: `origin/claude/f241-ki23-4-thayer-elokeszites` (57fac889c), csak olvasva. A 143 sort a Thayer angol szövegével és a Károli 1908 régi és új versével vetettem össze (a versek eleje látszott). Egy olvasó, nem vak. A szándékról szóló ítéletek értelmezések.*

## 1. Megbízható-e a „biztos”?
- **Könyvenként:** Jer 58/58, Préd 18/18, Hós 12/12, 1Kir 12/12, Péld 9/9, Ézs 9/9, 2Móz 6/6, Jóel 2/2, 1Móz 2/2; 4Móz, Náh, 2Krón, Józs 1/1. **Jób 8/9, Dán 0/1.** Sof 1:18 → 1:18 üres átváltás, kimarad.
- **Hiba 1, G3772:189, Dán 4:23 → 4:20.** A Thayer azt a helyet idézi, ahol az „ég” Istent jelenti. Ez a mai Károli 4:23: „az Ég uralkodik”. A szám itt héber, a mai link jó, az átváltás rontaná el. A gép azért tévedett, mert ott a görögben nem οὐρανός, hanem οὐράνιος áll, és ezt nem ismerte rokonnak.
- **Hiba 2, G2428:1, Jób 40:22 → 40:17** (lótuszfák). A szó (ἱκετηρία, könyörgés) az adatunkban a LXX Jób 40:27-ben áll, ez Károli Jób 41:3: „sok könyörgéssel”. A Thayer régebbi Septuaginta-kiadás számát adja (értelmezés).
- **A 2. hiba oka rendszeres.** Az „egyetlen_karoli_jelolt” szabály bizonyíték nélkül mond „biztos”-t. 32 sor ilyen: 1 átváltás, 27 „változatlan” és 4 zsoltár (G1067:11, G2038:48, G2816:13, G4221:20).
- **A „változatlan” 27-ből mindhárom Jeremiás-hely rossz:** G0194:2 és G2372:20 (Jer 32:1) valójában Károli 25:15, G5578:19 (Jer 34:7) pedig 27:9.
- **Jeremiás, kettős számozás:** a Thayer néhol mindkét számot kiírja: „Jer 33:8 (Jer 26:8)”. A második külön sor, a lista jól hagyja békén.
- **Kettős átváltás:** a lista szócikkenként és hivatkozásonként kulcsol. Láncolódó sort (az új szám újra átváltandó) 0-t találtam, ütköző kulcsot a nem zsoltáros könyvekben szintén 0-t. A veszély akkor valós, ha valaki fejezetszabályt ír rá, vagy a már átírt szövegen futtatja újra. Mindkettő tilos legyen.
- **Ismétlés:** 23 helyen a Károli-szám már ott áll ugyanabban a szócikkben. Ha mellette áll, a cikk ne írja ki kétszer.
- **A gazda 40-es mintája 40/40 volt, mégis maradt 2 hiba.** Kis könyvnél ezért a teljes olvasás a mérce, nem a minta.

## 2. Az olvasói kár
- **Ha kimarad:** 135 téves link és 7 hiányzó marad. A hiba néma, mert a célvers létezik. A zsoltárok javítása után rosszabb is: az olvasó joggal hiszi, hogy a többi szám is átváltott.
- **Ha rosszul váltjuk át:** ugyanolyan néma, de már a mi állításunk, „Septuaginta-számozás” címkével. Ezért kell a két hibát előbb kivenni. A mellé írt eredeti szám mérsékli a kárt.
- **A küszöbös cikkekben** a gazda listája szerint nem zsoltáros eltérő hely nincs. A kár a szótári olvasóban áll, a két kiadandó cikket ez nem tartja vissza.

## 3. Viszony a D80-hoz
- **Nem ütközik.** A D80 a szótár szövegének átírását tiltja, a megjelenített átváltást éppen javítja. A `szoveg`, a `forditas_hu` és a `forras_hash` maradjon bájtra azonos; csak a `karoli_vers`, a link és a cikkben megjelenő alak változzon.
- **A D80 a héber számokról (BDB) szól.** A Thayerre a szerkesztő zsoltárdöntése az alap, ezért a többi könyvhöz külön igen kell.
- **Címke:** a `KAROLI_SZAM_JEL` ma mindig „héber számozás”-t ír, a Thayernél soronként kell megadni. 43 helyen a héber, a görög és az angol szám azonos, csak a Károli tér el; ott a „Septuaginta-számozás” igaz, de félrevezető. Javaslat: „(a Thayernél: 9:1)”.

## 4. KI23.4 vagy KI23.7?
- **A KI23.4-be való.** A KI23.7 írható köréből hiányzik az `adat/thayer_vers_jelentes.tsv`, az `eszkozok/thayer_jelolt/` és a `lexikon_general.py`. A zsoltárokhoz ugyanazt a kódot most úgyis megírják, a többi könyv csak több sor.
- **Közös legyen:** a versmegfeleltetés, a kiíró függvény (`karoli_szamozas`, címke paraméterrel) és az előtte/utána mérés. A KI23.7 erre építsen.
- **Ne legyen közös a számozás felismerése:** a BDB héber számot ad, a Thayer hol görögöt, hol hébert, hol angolt.

## 5. A 89 kétes hely
- **Olvasatom:** kb. 46-nál a mai link jó (pl. 5Móz 29:23 kénkő és só; Dán 4:24 igazság; 3Móz 6:23), kb. 31-nél rossz, kb. 12 nem dönthető el vagy hibás hivatkozás.
- **Könnyen dönthető rosszak:** Jer 32:16 (kétszer) → 25:30; Jer 32:20 → 25:34; Jer 30:16 → 49:27; Jer 27:7 → 50:7; Préd 12:5 → 12:7; Jób 39:2 → 39:5; 2Móz 38:7 → 37:6.
- **Teendő:** egyenkénti olvasás, háromféle ítélettel: marad, átváltás, nincs link. A „kétes helyen nincs link” szabály a maradékra áll. Ha erre nincs idő, a 89 maradjon érintetlen, külön tételként.

## Ajánlás: most, a KI23.4-ben, a zsoltárokkal egy menetben, külön commitban
**Feltételek:**
1. A szerkesztő igenje a nem zsoltáros könyvekre.
2. A Dán 4:23 marad 4:23, a Jób 40:22 → 41:3, a Sof 1:18 kikerül. A három „változatlan” Jeremiás-hely átváltást kap.
3. Az „egyetlen_karoli_jelolt” nem adhat „biztos”-t; mind a 32 sort el kell olvasni.
4. A 89 kétes és a 27 „változatlan” sort egy második, vak olvasó is megnézi.
5. Kapu: csak a listán lévő sorok változnak; a szöveg hash-e azonos; a második futás 0 változást ad; próbasértés a Dán 4:23-ra és a „Jer 33:8 (26:8)” párra.

**Mi fordítaná meg?** Ha a vak olvasó a 140 jónak talált sorban 3-nál több hibát lel, vagy ha a szövegmezőt is írni kellene: akkor csak Jeremiás és a Prédikátor most, a többi a kiadás után. Ha a zsoltárok kódja kicsúszik a KI23.4-ből, ez is vele megy.

**A szerkesztőnek:** „A zsoltárokon kívüli könyvekben is javítsuk most a Thayer versszámait, ugyanúgy, mint a zsoltárokban?” Javaslat: igen.

## A megnézett sorok
Mind a 143 átváltás, mind a 89 kétes és a 27 „változatlan” sor; az utóbbiakból csak a három Jeremiás-helyet ítéltem meg. Tételesen (Thayer → Károli):
- **Jer:** G0613 39:17→32:17; G0622 27:6→50:6; G1290 41:17→34:17; G1590 45:4→38:4; G2041 31:10→48:10; G2436 43:3→36:3; G2873 51:33→45:3; G3602 38:15→31:15; G4098 28:8→51:8; G4416 38:9→31:9; G5421 48:7→41:7; G5578 33:8→26:8
- **Préd:** G0026 9:1→9:3; G1278 10:9→10:6; G3802 9:12→9:14; G4893 10:20→10:17; G5587 10:11→10:8. **Péld:** G1939 12:12→12:11; G4698 12:10→12:9
- **Jób:** G0257 39:12→39:15; G1851 39:28→39:31; G3502 38:41→39:3; G2428 (rossz). **Dán:** G3772 (rossz). **Sof:** G2250 (üres)
- **Ézs:** G0724 3:14→3:15; G4639 9:1→9:2. **Hós:** G3410 2:12→2:11; G1474 13:16→14:1. **Jóel:** G1632 3:1→2:28. **Náh:** G3175 2:6→2:5
- **1Kir:** G1135 7:2→7:14; G4097 20:25→21:25. **1Móz:** G2480 32:26→32:25. **2Móz:** G2813 20:14→20:15; G5407 20:15→20:13. **4Móz:** G1537 30:15→30:14. **Józs:** G4750 19:48→19:47. **2Krón:** G4160 14:3→14:4

*A repó nem változott; egy üres segédfájl (`x`) tévedésből létrejött a repón kívüli scratchpad mappában.*

### Critical Files for Implementation
- C:\Users\bases\Desktop\Bible-Study\naplok\BEOLVASZTAS\thayer\osz_szamozas.py (csak az előkészítő ágon)
- C:\Users\bases\Desktop\Bible-Study\eszkozok\thayer_jelolt\vers_jelentes.py
- C:\Users\bases\Desktop\Bible-Study\eszkozok\lexikon_general.py
- C:\Users\bases\Desktop\Bible-Study\eszkozok\olvaso_szerver\blokkok.py
- C:\Users\bases\Desktop\Bible-Study\adat\thayer_vers_jelentes.tsv