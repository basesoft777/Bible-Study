*Másolat a kapitányi jegyzetmappából, 2026-12-26 (F241). A gyűjtőágon élő döntéshelyőrzők kötőjel nélkül, „DT/F…” alakban állnak, hogy a számkiosztás ne írja át őket; más nem változott.*

# KI23.5 — kapitányi döntések (local_8cd256ee, 2026-12-23, 21:35)
Bemenet: claude/f241-ki23-5-elokeszites, 962c8445c (helyben), naplok/BEOLVASZTAS/bdb_igehely/JELENTES.md 6. A jelentést elolvastam; a szkripteket és a teljes diffet nem; ezt a beíró PR Opus-köre nézi.

1. **101 szomszédos és 20 számpáros igehely: írható**, két tanúval (D62), a vak minta 70/70. A ±1 vers kizárásáról szerkesztői döntést nem találtam a naplókban; a két tanú feltétele erősebb. A 4 nyitott nyitva marad.
2. **265 harmadik rendű szórend:** friss olvasó mindet megnézi, de csak a KI23.9 beírása utáni újrafuttatás listáján. Csak az egyenként igazolt sor írható.
3. **A 160 kiesettből az 54 két tanús:** írható, tételes olvasás után; a 73 csak Sefariás nyitva marad.
4. A 14 egytanús betűcsere: szerkesztői kérdés (lent). A 4 ütköző a szórendcsere után újramérendő.
5. **98 szócikk régi `teljes` magyar sora maradhat, ha igazolt, hogy megjelenítő nem olvassa;** a gazda ezt a beírás előtt a kódban ellenőrzi, és a jelentésébe írja. Ha olvassa valami, kérdés.
6. **A KI24.2 közös versszámait a KI23.5 írja;** a KI24.2 újrafuttatása kiejti őket.
7. **H0411 könyvnévtörlése** felkerülhet az engedélylistára, a CIS-szám Sefaria-tanújával; tanú nélkül nyitva.
8. A vak olvasó által a régi renddel is elfogadott 11 + 9 hely nyitva marad; a csoport többi sorára új kör nem kell (50/50).
9. **A 7 már javított, ellentmondó szórend** (H1144, H3563, H4634, H5923, H6285, H6607, H6666): a KI23.9 beírása után újramérendő. Ha a Sefaria és a vers akkor is egyformán a mai ellen szól, két tanúval írható; egyenként olvasandó.
10. **H4069 (Ez 18:19) és H7453 (Jer 3:20):** az eredeti javaslat téves; az új cél csak saját tanúval írható, addig nyitva. H4480 28:18 a mai alakjában jó, lezárva.

## A szerkesztő elé (még NINCS feltéve, egyenként; előttük a Zsid 6:8 és az 1Móz 32:9)
- A 14 betű (JELENTES.md 7/1).
- A 13 igehely (7/2): H0739, H0852, H0988, H1870, H2167, H4686, H5311, H5568, H6408, H6607, H8163, H8540, H8658. Az „1/16” sorral egyezik: 16 = 13 igazolt + 3 nem igazolt (H4069, H4480, H7453).

## Sorrend
KI23.9 merge → az ág újraalapozása és újrafuttatása → a 265 + 54 + 7 olvasása → proveniencia, regi_proba, Sefaria-idézet (D92: rövid) → beolvasztó `belso_fejek` (a KI23.7 döntések 3. pontja) → beírás a KI23.3 és KI23.4 után.

## Szerkesztői döntések (2026-12-24, local_d39e7f7b)
- **A 14 egytanús betűcsere írható** (a kérdésre: „Beírhatjuk ezt a 14 betűjavítást?”; a szerkesztő: „Igen, beírhatjátok”). Csak erre a 14 helyre szól; a 4 szórenddel ütköző az újramérés után külön nézendő. Ha más tanú ellentmond, a sor nyitva marad.
- **A 13 egytanús igehely írható** (a kérdésre: „Beírhatjuk ezt a 13 igehely-javítást?”; a szerkesztő: „Igen, beírhatjátok”). Csak a fenti 13 szócikk egy-egy helyére szól (igehely_osszes.tsv, IG44U; a H1870-nél a 43:20 → 40:20); más tanú ellentmondásánál nyitva marad.

## Új tételek a KI23.7 olvasásából (2026-12-24, kapitányi döntés, local_dfa0ca71)
Részletek: a KI23.7 ágán OLVASAS_70_JELENTES.md (90974549d). A szótár saját hivatkozása téves; csak két egyező tanúval írható (D62), különben név szerint nyitva:
- H0269/35 → Én 5:1, 2; H1431/58 → Én 5:13; H3045/107 → Hós 13:4; H6440/26 → 2Móz 34:29-30; H6440/27 → 2Móz 34:35; H8127/53 → Én 5:14: a jelentés szerint a Sefaria és a vers egyezik; a gazda a beírás előtt soronként ellenőrzi.
- H4671/7 → Hós 13:3; H8382/5 → Én 4:2: a Sefaria nem igazolja (a H8382-nél ugyanazt a téves számot írja): név szerint NYITVA.
- Mellékes leletek, tanúval ellenőrizendők: H0423 Péld 29:23 → 29:24; H6440 3Móz 13:14 → 13:41; H1290 Bír 16:10 → 16:19.
- **H6307 sz3 hamis „[…]” jele** (2026-12-24, kapitányi döntés): a KI23.9-ben átmenetileg maradt, mert a beolvasztó a visszavonáskor nem viszi tovább a magyar sor forráshash-ét. A KI23.5 kódlépése: ennek javítása bukó próbával, a rögzített napló visszajátszása mellett; utána a jel visszavonandó. A kiadás előtt kötelező.

## A befagyasztott lista két feloldása (2026-12-25, kapitányi döntés, local_28fae41c)
Bemenet: `naplok/BEOLVASZTAS/bdb_igehely/pirosak/minoseg_kulonbseg.tsv` (f5c8ba0d3). Szó szerint:
1. H6951 sz7: JAVÍTANDÓ, a kihagyásjel a jó helyére; a mi hibánk. Utána gépi keresés a teljes listán ugyanerre a mintára (kihagyásjel héber betűhöz vagy ׳ elé tapadva), a többi találat is így javul, név szerint a jelentésbe.
2. H8668 sz3, H3032 sz3 és a kb. 45 hasonló hely: KIKERÜL a listáról, névvel nyitott. A D62 3. pontja szerint bármely más tanú ellentmondása kizár, ezért a H5265-tel egyformán járunk el. Feltétel gépileg, nem kézzel: a sor kiesik, ha a cserében megnevezett versben ugyanazok a szavak állnak, más sorrendben. Ha a szavak a versben nem mind állnak ott, az nem ellentmondás, a sor marad. A kiesők száma és névsora a jelentésbe; ha 80-nál több, vagy a négy lap szavát érinti, állj meg és írd meg.
Az új darabszám az új kötött szám, a próbabeírás ismétlendő. A `zarolista.py` 1352. sorát a kapitány javíttatja (H4671/2, H8382/4).

## A mérés utáni döntések (2026-12-25, kapitányi döntés)
Az 1–2. a local_28fae41c döntése, a 3–7. a local_7b063427 (az új kapitány) döntése. Bemenet: `ellentmondas.tsv`, `kihagyas_tapadt.tsv`, az ATADO.md L1, L2, D1, D2 pontja; a sorokat a kapitány maga nem mérte újra.
1. H2403/5 és H6440/47 KIKERÜL a listáról, névvel nyitott. H6440/48 MARAD (a vers „לְפָנַי” szava más szó, tehát a szavak nem mind állnak ott). Kiadás előtt mindhármat a próbalap-olvasó név szerint nézi.
2. A mentő kör 8 helye (köztük H8034/4, ISTENTISZT-001) soronként besorolandó: a puszta írásmód- vagy ragkülönbség, illetve a cellában kiírt szóra utaló rövidítés nem ellentmondás, HA a szavak sorrendje a versben azonos; ha a sorrend eltér, a sor kiesik, írásmódtól függetlenül. A 8 ítélet a két szórenddel együtt táblázatban a jelentésbe.
3. Tapadt kihagyásjel, 4 hely (H1598/5, H3772/27, H6951/7, H7786/3): JAVÍTANDÓ, a jel a Sefaria szerinti helyére. Ahol a Sefaria nem ad helyet, a sor kiesik és névvel nyitott.
4. L1 (`eredet` mező, 856 szakasz): a `beolvaszto/` mappához NEM nyúlsz (U2: mindhárom listát újra kellene futtatni). Külön, a beírás után futó lépés a saját mappádban, amely csak a ténylegesen átírt szakaszok `eredet` értékét állítja, próbamásolaton, saját teszttel; mielőtt ír, a többi sort az eredetivel összeveti. A lépés kerüljön a beírási sorrend leírásába. A beolvasztó javítása kiadás utáni tétel, névvel a jelentésbe.
5. L2 (H7126/3): ha a rafe-s alakot tanú nem igazolja, a sor kiesik, névvel nyitott. A tesztet nem lazítjuk.
6. D1 (H5462, Préd 12:14 → 12:4): a DT1166/DT1202 bizonyíték hiánya miatt hagyta nyitva. Írható, ha a Sefaria szövege KIÍRVA 12:4-et ad ÉS a héber versben a szó ott áll; ekkor ez a két pont a DT1202 (2) pontját váltja, a `KONYVFELOLDAS_NYITOTT` ugyanabban a foltban igazodik, és `DT-F` helyőrzős döntéssor készül. Különben a sor kiesik, a DT1202 áll.
7. D2 (H5057, 1Krón 12:27 / 12:28): előbb állapítsd meg, hogy a cella melyik versszámozást írja (héber vagy magyar), és hogy a KI23.9 miért írt 12:27-et. Ha csak számozáskülönbség, a KI23.9 értéke áll, és a sor kiesik. Ha a KI23.9 tévedett: KÉRDÉS, nem csere.
Az új darabszám az új kötött szám. Ha a fentieken túl más sor is változna: megállás, KÉRDÉS.

## Válasz a 282a878bb-re feltett kérdésre (2026-12-25, kapitányi döntés, local_7b063427)
1. **L1 (`eredet`): a javaslat elfogadva, egy feltétellel.** A lépés most nem fut; a beolvasztó javításával együtt kiadás utáni tétel, név szerint a JELENTES.md-ben. A `teszt_bont.py` a naplóból döntheti el, melyik szócikk nyers, de csak akkor, ha a naplósor új értéke a cella mai tartalmával egyezik; naplósor nélküli eltérés továbbra is bukik (bukó ellenpélda kell). FELTÉTEL: az `eszkozok/olvaso_szerver/bdb_vers_jelentes.py` 475. sora olvassa az `eredet` mezőt (`JAVITOTT_OSZTALY`). Mérd meg a próbaklónon, hogy a lépéssel és nélküle ugyanazt a kimenetet adja-e. Ha azonos: mehet. Ha nem: KÉRDÉS, a különbség soraival.
2. **L2 (H7126/3): a javaslat elfogadva.** A sor marad; a hely név szerint a `nyitott_rafe.tsv`-be kerül, a Sefaria-tanú fájljával. A teszt szabálya nem változik.
3. **D2 (H5057/6) VISSZAVONVA: a korábbi döntésem hibás volt.** A táblák héber versszámot tárolnak, a megjelenítés vált Károlira (KI23.7, `atvaltas_cikk.tsv`: „Mik 5:1 (héber számozás: 4:14)”). A KI23.9 „12:27” értéke Károli-szám, az átváltás után 12:26 lenne. A 2 sor (12:27 → 12:28) visszakerül, a többi 16 IG2K-hely marad. Ellenőrzés a KI23.7 átváltójával: mind a 17 helyen a kiírt Károli-szám a szót tartalmazó vers legyen; ami nem, KÉRDÉS. Az új kötött szám 10 062.
4. **`teszt_bdb_zaras.py`:** az alapon bukó 6 tétel nem fedheti el az újakat. A korábbi átadó szerint a lista 217 új sor–kapu bukást hoz: ezeket az alaphoz mérve, teljes hibahalmazzal vesd össze, okonként csoportosítva.
5. **Zárólista:** az eszköz öt hibája javítva (PR 1526, ág `claude/f241-zarolista-javitas`, e7c433e81), a független ellenőrzése fut. A teljes zárólistát a kapitány jele után, a javított eszközzel futtasd; addig a 1–4. pont megy. A `teszt_gerinc.patch` (KI23.7) nem illik a `tesztek_varthato.patch` után: a KI23.7 előtt rendezendő.
