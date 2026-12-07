# A Fable-tanácsadó válasza: az olvasóterv sorrendje (saját adat × mockup × olvasói utak)

*Fable 5.2 (claude-fable-5-2), alügynökként, 2026-12-06; csak olvasott. A szerkesztő kérdése szó szerint: „igy értettem : van egy blokk jegyzék arról mit tehetünk egy szó lapra vagy vers lapra adatainkból. a mockup tervek már ezek fantázia mixei, de nem feltétlenül a mi hasznossági szempontjaink alapján, hanem más biblia szofver trendek alapján. a terv ezek összegyúrásáról szólna?”; „kérdezzünk meg erről a fable tanácsadót”. Bírálatra kapta az integrátor javaslatát: minden út előbb a saját blokkunkból induljon, a mockup-elemek csak formaötletek, a blokk-jegyzék vázlata az utakkal együtt, a mockup elé.*

**Legfontosabb javaslat:** az integrátor megfordítása irányában jó, de ne a teljes blokk-jegyzék kerüljön a mockup elé, hanem egy karcsú „kínálat × út” tábla a tervezőtábla 122 kártyájából, és ezzel együtt menjen a szerkesztő elé az utak jóváhagyása.

## 1. Igaz-e a két olvasat?
- **A szerkesztő olvasata félig igaz.** Mindkét anyag bemenet, de a brief nem gyúrja össze őket: a 2. lépés „a 47-ből” válogat, a 4. lépés „a tervezőtábla artifact és a felmérések” alapján dolgozik (`F268_OLVASOTERV_BRIEF.md` 3. szakasz). Egymásra vetítő lépés nincs.
- **A két lista más tengely.** A 47 interaktív elem, a 122 kártya „tartalmi blokk, nem interaktív elem” (`OLVASO_FELULET_STATIKUSAN` 3. szakasz címe). A 47-es táblában nincs kártya-azonosító oszlop, egyedül az FM32 nevez meg blokkot (`OLVASO_LEKERDEZESEK_STATIKUSAN` „2. Elemek (47)”).
- **„Trend-alapú mockupok”: részben igazolt.** A változatok egy-egy más szoftverbeli funkciónak felelnek meg (V1→F7, V2→F9, V3→F1, V5→F15, V8→F2; `OLVASO_FELULET_STATIKUSAN` 2. szakasz), de saját adatból épültek („Ez 37 a szerver teljes tartalmával”). Elemenkénti eredetjelölés nincs; a 880 üzenetes mockup-sessiont nem láttam.
- **Az integrátor kifogása igaz, egy pontosítással.** A saját adat nem vész el végleg, mert a 4. lépés a tervezőtáblából indul. Viszont a szerkesztő mindkét döntése (utak, elrendezés) előtte születik, tehát az elrendezés a saját kínálat ismerete nélkül dől el.
- **Mi maradna ki a mockupból** (a 47-es tábla és a `kartyak.json` összevetése, saját olvasat): a Károli–héber versmegfeleltetés (`vers.versszamozas`) egyik elemnél sincs megnevezve; a magyar BDB és Thayer (`szo.bdb_apparatus`, `szo.magyar_gorog`) nincs megnevezve, a szókártya (FM19) tartalmát a 47-es lista nem bontja; a 18 be nem kötött tábla (`t.*`) közül egyet sem nevez meg elem. Jól lefedett viszont a motívum (FM6, 15, 16, 20, 43–47) és a Károli–Strong párosítás (FM19, 30, 32).
- **A tervezőtábla kiinduló állapota.** A `kartyak.json` 122 kártya: 59 blokk, 40 lexikon-szakasz, 18 be nem kötött tábla, 5 bibliaválasztó (olvastam). A szerkesztő egy kártyát sem érintett, az adatbázis üres (`F268_dontesi_lista.md` 1.4), így a brief „ami kitöltve van, az a szerkesztő döntése” mondata ma csak 12 kártya jogosultságát jelenti (S28).

## 2. Ajánlott sorrend
1. Döntéstábla (kész).
2. **Utak és kínálat együtt.** Minden út az olvasó kérdéseinek sora (pl. „mit jelent ez a szó héberül?”, „hogyan fordítja a Károli máshol?”, „hol tér el a versszám?”). Minden kérdéshez a 122 kártyából az, amelyik megválaszolja, és a mélység.
3. **Formapárosítás.** A 47 elem a kártyákra vetítve, eredetjelöléssel (saját adat / más szoftver mintája / puszta navigáció).
4. ⛔ A szerkesztő az utakat és a „nem kell” oszlopot hagyja jóvá.
5. Mockup, útpróba, majd a teljes jegyzék (nyelv, jogosultság, statikus/kliens/szerver), navigáció, építési sorrend, változatlanul.

A teljes 4. lépést nem hoznám előre: a jogosultság és a kiszolgálás módja nem kell az elrendezéshez, és a brief elfogadási feltétele (mind a négy dimenzió minden soron) a mockup elé túl nehéz.

**A hasznosság mércéje.** Egy blokk akkor kell, ha (a) egy jóváhagyott út megnevezett olvasói kérdésére válaszol; (b) magyarul ad választ, vagy jelölt „angol eredeti” (a `hu_pct` mező kártyánként megvan); (c) megmondható, hány koppintásra van a Károli-szövegtől, mert az alapnézet „a károli szöveg olvasó és semmi más” (S29, DT292). Rangsor a kutatónak: előbb az, amit magyarul csak mi adunk, utána az, amit máshol is megkap. Amelyik kártya egy út kérdésére sem válaszol, a „nem kell” oszlopba kerül, egy sor indokkal. Az a mockup-elem marad, amely legalább egy bent maradt kártyát hordoz, vagy navigáció. Az 1–2 útnál többet nem szolgáló, más szoftverből vett elem kérdésként megy a szerkesztőhöz.

## 3. Mi hiányzik, ami később drágább
- **A 47 ↔ 122 megfeleltetés és az eredetjelölés.** Nélküle a 3b útpróba csak azt méri, megtalálható-e, ami a mockupon van, azt nem, hogy mi hiányzik róla.
- **Az „elsődleges olvasó a kutató” forrása gyenge.** S19 (DT129, 2026-10-13) szó szerinti idézet nélkül áll, és a mérce erre épül; az utak jóváhagyásakor egy mondattal megerősítendő.
- **A szakasz-nézet nincs a brief példaútjai között**, pedig az `IRANY.md` szerint az a kirakat. Ugyanígy a mélységváltó (X2, X3: tervben van, mockup nincs).
- **Szabály a 18 be nem kötött táblára és a 40 lexikon-szakaszra.** Különösen a motívumnál: a „kis rész” döntés szerint mely `lex.*` vagy `vers.motivum` kártya látszik az alap olvasóban.
- **A fejezetkalauz ütközése** az utak tábláján dől el; ehhez a kalauz kérdésének (FM31) valamelyik útban szerepelnie kell, különben csendben kiesik.
- **A mockupok adata régi** (2026-10-14-i `pardes.db`); az új mockupnál a lefedettségi számok frissen kellenek, ha a lapra kerülnek.

## 4. Ár és haszon
- **Ár:** a két táblára 1,5–2 session-óra, ×1,7-tel 2,5–3,5 (nem mért); a későbbi teljes jegyzék ettől rövidül, a nettó többlet kb. 1 session-óra (becslés). Emberi idő: egy jóváhagyás, kb. 5 út és a „nem kell” lista átnézése.
- **Haszon:** a szerkesztő az elrendezést úgy választja, hogy látja, mi kerül rá a saját adatból és mi marad ki indokkal; a mockup a saját kínálatot jeleníti meg, nem más szoftverek funkciólistáját.

**Amit nem láttam vagy nem mértem:** a mockup-session átirata; a 10 mockup-artifact tartalma; a tervezőtábla adatbázisa (az ürességét a döntési lista 1.4 állítja); a döntési listából a szerkezetet és a kulcssorokat olvastam; az `index.html` 545 sorából 200-at.

*proveniencia: scope=origin/main @ 341a1881: F268_OLVASOTERV_BRIEF.md (egész), naplok/F268_dontesi_lista.md (célzott), naplok/OLVASO_LEKERDEZESEK_STATIKUSAN_2026-12-01.md 27–188. sor, naplok/OLVASO_FELULET_STATIKUSAN_2026-12-01.md 1–16., 69–133., 157–167. sor, naplok/OLVASO_ARCHITEKTURA_VELEMENY_2026-11-30.md 29–54. sor, IRANY.md olvasó-sorai; artifact TLL6q6XUeSRyLis2Qu1r9o kartyak.json (122 kártya, verzió 1795461118-131d) | forras=git show + read_artifact/read_file, csak olvasás; a 47↔122 összevetés saját olvasat, nem gépi lekérdezés (manual) | ts=2026-12-06*

## Második kérdés: a kirakat egysége (vers nézet vagy kibontott rész)

*A szerkesztő 2026-12-06: „a szakasz nézet, nekem a vers nézet, erről egyeztessünk ha nem igy érted”; „de fejezetek vagy részek vannak a bibliában”; „nem tudom előre megitélni / amiben jobban látszik a plusszunk - kérdezzük az előbbi fable tanácsadót”.*

**Ajánlás:** a kirakat egysége a vers nézet legyen, a kibontott rész pedig ugyanennek a rétegnek az egész részre bekapcsolt állapota, először egyetlen ingyenes mintarészen (Jónás 1), nem külön lapfajtaként.

- **Miért a vers nézet:** belefér az alapnézet és a rétegek szabályába (S29, S30); a már tervezett vers-töredékből él, a kibontott rész külön részfájlt kívánna (a mockup Ez 37-nél 28 töredék, 3,6 MB gzip, „nem skálázódik”; `OLVASO_LEKERDEZESEK_STATIKUSAN` FM16, P8); a kibontott rész a PDF-kísérőkötet interaktív mása, a vers nézet azt adja, amit a PDF nem; minden versen ott van, ahol az olvasó olvas.
- **Miért kell a kibontott rész mintának:** a DT971 szava („látszik az előny / ha nem nagyon aprozódik szét”) egy egész részen teljesül; ugyanaz a generátor adja, mint a kötetet.
- **A gyenge lefedettség:** a versre érvényes jelentéspont ritka szavaknál 93–97%, minden szóra Jónás 50,8%, Ruth 49,9%, 1Móz 1–11 61,3%, Zsoltárok 63,0% (`BDB_KIADVANY_TOBBLET` 2.3); a kibontott részen ez egyszerre látszik, a vers nézetben kevésbé, de válogatás nélkül. Orvosság: a réteg alapállása a ritka és pontos jelentéspontú szavakat mutatja, a többi csukva, kapcsolóval nyitható (a szerkesztő döntése). A Károli-pár 78,2%-ának maradéka nagyrészt nem hiba; az LXX 78,6% valódi rés.
- **Kapcsolók:** jelentéspont, Károli-pár, LXX — három kapcsoló ugyanazon a rétegen; a vers nézet és a kibontott rész egy blokk-jegyzék-sorcsoport két megjelenése.
- **Szóhasználat:** „szakasz-nézet” helyett „vers nézet” és „kibontott rész”, a DT971-re hivatkozva.
- **A legolcsóbb döntő mérés:** Jónás 1 valós adatból a 3. lépés egyik mockup-képernyőjeként, két állapotban (egy vers kinyitva; az egész rész bekapcsolva), mobilon és asztalon; mért: a közelítő szavak aránya Jónás 1-ben, a görgetési hossz mobilon, a részfájl mérete, és a 3b útpróbában „mit ad ez, amit egy ingyenes BDB nem?”. Ár: a mockupba illesztve kb. +1 session-óra (×1,7: 1,7); önálló próbalapként 1,5–2 (×1,7: 2,5–3,5); becslés. Korlát: a „melyik győz meg jobban” kérdést a szerkesztő saját ránézése dönti el.

*proveniencia: scope=origin/main @ 7bf1cef8: naplok/BDB_KIADVANY_TOBBLET_2026-11-30.md (fő lelet, 2., 2.3, 5.2, 5.8, 6.1–6.3), DONTESEK.md DT292, DT294, DT971, DT1007, naplok/F268_dontesi_lista.md S15, S29, S30, naplok/OLVASO_LEKERDEZESEK_STATIKUSAN_2026-12-01.md FM16, P7, P8 | forras=git show, csak olvasás; a számok a naplók számai, a mérlegelés értelmezés (manual) | ts=2026-12-06*

## Javaslatok állapota (F255)

*A két válasz minden javaslata egy sorban, a terv→feladat őr szerint (2026-12-06, F268.2). A „OLVASOTERV” az F268 brief (`F268_OLVASOTERV_BRIEF.md`), a helyőrzős döntések a `dontesek/uj/f268-utak-kinalat-e121e8.md` fájlban.*

<!-- JAVASLAT-MUTATO -->
| # | javaslat | állapot |
| --- | --- | --- |
| 1 | A teljes blokk-jegyzék helyett egy karcsú „kínálat × út” tábla a 122 kártyából, a mockup elé, az utak jóváhagyásával együtt | DT-F268f; OLVASOTERV (2. lépés) |
| 2 | Sorrend: döntéstábla → utak és kínálat → formapárosítás → ⛔ utak és „nem kell” → mockup, útpróba, teljes jegyzék, navigáció, építési sorrend | DT-F268f |
| 3 | A jogosultság és a kiszolgálás módja (a teljes 4. lépés) nem jön előre, a mockup után marad | DT-F268f; OLVASOTERV (7. lépés) |
| 4 | A hasznosság mércéje: út kérdésére válaszol; magyarul vagy „angol eredeti” jelöléssel; koppintásszám a Károli-szövegtől; előbb az, amit magyarul csak mi adunk | OLVASOTERV (2. lépés) |
| 5 | Az egy út kérdésére sem válaszoló kártya a „nem kell” listára, egy sor indokkal | OLVASOTERV (2. lépés) |
| 6 | A 47 mockup-elem a kártyákra vetítve, eredetjelöléssel; marad, ami bent maradt kártyát hordoz vagy navigáció; az 1–2 útnál többet nem szolgáló, más szoftverből vett elem kérdésként a szerkesztőhöz | OLVASOTERV (3. lépés) |
| 7 | Az „elsődleges olvasó a kutató” (S19) forrása gyenge, az utak jóváhagyásakor megerősítendő | DT-F268j |
| 8 | A szakasz-nézet (ma: vers nézet) és a mélységváltó kerüljön az utak közé | DT-F268g; OLVASOTERV (2. lépés, mélység-oszlop) |
| 9 | Szabály a 18 be nem kötött táblára és a 40 lexikon-szakaszra (mi látszik a motívumból az alap olvasóban) | OLVASOTERV (2. lépés, „nem kell” lista) |
| 10 | A fejezetkalauz kérdése (FM31) egy útban szerepeljen, különben csendben kiesik | DT-F268h |
| 11 | A mockupok adata régi (2026-10-14); az új mockupnál a lefedettségi számok frissen | OLVASOTERV (5. lépés) |
| 12 | A kirakat egysége a vers nézet; a kibontott rész ugyanennek a rétegnek az egész részre bekapcsolt állapota, először Jónás 1-en, nem külön lapfajta | DT-F268i |
| 13 | Szóhasználat: „szakasz-nézet” helyett „vers nézet” és „kibontott rész” (DT971) | DT-F268i |
| 14 | A réteg alapállása a ritka és pontos jelentéspontú szavakat mutatja, a többi csukva, kapcsolóval (a szerkesztő döntése) | OLVASOTERV (5. lépés, a Jónás 1 mockupján a szerkesztő elé) |
| 15 | Három kapcsoló ugyanazon a rétegen: jelentéspont, Károli-pár, LXX | OLVASOTERV (2. lépés, 6. út) |
| 16 | A legolcsóbb döntő mérés: Jónás 1 valós adatból két állapotban, mobilon és asztalon; a közelítő szavak aránya, a görgetési hossz, a részfájl mérete; az útpróbában „mit ad ez, amit egy ingyenes BDB nem?” | DT-F268i; OLVASOTERV (5–6. lépés) |
<!-- /JAVASLAT-MUTATO -->
