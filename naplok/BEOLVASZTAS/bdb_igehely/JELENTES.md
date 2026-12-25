**Mért: 10 098 csere, a próbabeírásban 0 elutasított, a saját összevetőben 0 romlott és 0 besorolatlan hely; de a zárólista összesítője BUKOTT: öt közös tesztfájl várt értéke a beírással elavul, a négy szám 217 sora és a minőségőr piros.**

# F241 KI23.5 — a BDB igehely-, szórend- és betűcseréinek listája (claude-opus-5-6, 2026-12-25)
Alap: `e303e18a7` (a gyűjtőág rögzített feje). Adattáblát az ág nem ír; a lista `csere/ki23_5.tsv`, a nyitott helyek névsora `nyitott.tsv`.
A korábbi, írás nélküli előkészítés jelentése (2026-12-23) a git-előzményben áll (`2ae57d98d`).

Nyitott kérdés: nincs

## 1. A lista
- **10098 csere** (5068 angol, 5030 magyar): szórend 7904, igehely 2090, betű 57, kötés 47.
- **338 hely név szerint nyitva**, okkal; ebből 232 a felismerő vakfoltjából való, 6 a listából kimaradt jelölt (`csere/kimaradt.tsv`).
- A két tanú szabálya: a Sefaria BDB-szövege és az idézett vers; egy tanú csak a mért csoportokban és a szerkesztő által név szerint engedett helyeken (D86, D95, D96).

## 2. Kihagyásjel (kapitányi döntés, 2026-12-25)
A szórendcserék 114 sorban elhagyták volna a szótár kihagyásjelét („֗֗֗”, a Sefariában „…”). Mindben megmarad, a mai jellel, a Sefaria szerinti helyen: 80 sor géppel, 34 egyenként, indokkal (`kihagyas_kezi.tsv`, 17 angol hely a magyar párjával). Hely nélkül egy sem maradt. További két helyen (H0413 14., H1980 21. szakasz) a jel a szavakba ragadt: ott a jelet is a szavak közé tettük. A `teszt_ki235.py` a teljes listán és cellánként is ellenőrzi, hogy jel nem vész el.

## 3. A régi alak próbája
- A nem héber cserék régi alakját a `regi_proba_meres.py` méri: a szócikk szava a régi igehelyen nincs, az újon ott van. **2087 sor mért és hibás**, a mező a mérési tábla sorára mutat (`regi_proba_meres.tsv`).
- A korábbi 23 nem mérhető sorból 18 a mérés javítása után mérhető lett: az ismétlődő szövegű kísérő könyvnevet és a könyvet öröklő számot a végállapotban, a folytatás alakú magyar számot az angol párján mérjük, a két fejezetre bomló számot fejezetenként.
- 3 sor géppel nem mérhető, de olvasó egyenként ítélte (H0352 4. szakasz, H3701 15. szakasz): a mezőben az olvasó, a nap és az indok áll.
- A maradék 2 sor egy hely (angol és magyar): H8100/2 „Ammonitess 24:26”. A listából kikerült, név szerint nyitva.

- **Zárt lista (a kapitány döntése, 2026-12-25):** a `BDB_VERS_IGEHELY_HU` tanú 54 magyar sora (43 a D86, 11 a D96 alapján) csak a zárt, egyenként átnézett lista „igazolt” soraként és az ugyanazt cserélő angol párjával írható; a kapu mindkettőt soronként ellenőrzi, a mért arány nem hordozza (`test_y3g_zart_igehely_par`, `r_zart_igehely_par`: 54 ellenőrzött sor).

## 4. Betűhibák és a nyitott lista
- **A tíz korábbi betűhiba mind javítva, két tanúval** (Sefaria és vers): H7451 14. („אושׁ רע” → „אִישׁ רע”, 1Sám 30:22), H0113 3., H0413 14., H1288 8., H1980 21., H1984 23., H3068 21., H4672 5., H7965 6., H8138 7. szakasz.
- Ugyanígy javítva: H4557 3. (szórend, a magyarban betű is), H6299 8. (פ/מ), H7451 24. szakasz („ראה רעה”).
- A nyitott lista elavult sorai törölve (H0834 24., H5656 7. szakasz három sora: a lista már átírja), a H6586 5. és a H6471 8. szakasz sora a mai alakra igazítva, a H3781 2. szakasz valódi okkal áll. Gépi üzenet egyetlen sor okában sincs.
- **Javítható, de még nincs a listában:** H6471 8. szakasz („מ׳ חֲמִישִׁית” → „פ׳ חֲמִישִׁית”: a Sefaria és a Neh 6:5 is ezt mutatja; ugyanott az „אֶחָ֑ת” előtt is).

## 5. A négy lap szavai (D98)
Teljes névsor soronként: `lap_erintett.tsv` és `lap_nyitott.tsv`. Zárójelben a sorok száma.

### HAMART-001
- A motívum szavai, javítva (angol és magyar sor együtt): H0056 (1), H0127 (4), H0423 (8), H2403 (40), H2555 (4), H7451 (44), H7843 (9)
- A motívum szavai, nyitva: H2403 (1)
- A lapon említett további szavak, javítva (angol és magyar sor együtt): H0006 (4), H0776 (11), H1288 (14), H1818 (20), H2254 (2), H2256 (4), H2554 (6), H2717 (2), H2738 (2), H3905 (2), H4072 (2), H4288 (4), H4390 (8), H5034 (6), H5518 (2), H5544 (2), H5927 (24), H6231 (2), H6419 (2), H6440 (73), H7045 (4), H7093 (10), H7324 (4), H7621 (4), H7667 (4), H7701 (6), H7703 (4), H7845 (2), H8045 (8), H8068 (2), H8074 (10)
- A lapon említett további szavak, nyitva: H0329 (1), H1288 (2), H6440 (1)
  - nyitva: H2403 5. szakasz, „Isa 1:18” → „Amos 1:18”: csak örökölt könyv vagy fejezet tér el: nem kiírt tanú
  - nyitva: H0329 2. szakasz, „Gen 5:10” → „Gen 50:10”: egy tanú: a Sefaria mást ír, a szó ott sincs
  - nyitva: H1288 12. szakasz, „י ׳ברך” → „ברך י׳”: ítélet szerint nem igazolt: olvasó: jó; biztos: nem; a másik is jó: igen; 1Móz 24:48 ige + tárgy rendje (ואברך את יהוה), de az „accusative” szó után a י׳ előre is kerülhetett. (vak/itelet_regi.tsv)
  - nyitva: H1288 12. szakasz, „י את ׳נפשׁי ברכי” → „ברכי נפשׁי את י׳”: a javasolt rend a versek felszíni szórendjének javítása után más lett, és az új rendet olvasó még nem ítélte meg
  - nyitva: H6440 5. szakasz, „, 35” → „2Móz 34:35”: csak örökölt könyv vagy fejezet tér el: nem kiírt tanú

### ISTENTISZT-001
- A motívum szavai, javítva (angol és magyar sor együtt): H7121 (31), H8034 (30)
- A motívum szavai, nyitva: nincs
- A lapon említett további szavak, javítva (angol és magyar sor együtt): H0369 (14), H0413 (55), H0430 (34), H0559 (8), H0935 (17), H1696 (28), H1961 (35), H2142 (14), H2199 (2), H3068 (15), H3563 (2), H3605 (43), H3947 (10), H4196 (12), H4672 (24), H5344 (4), H6030 (4), H6213 (22), H7122 (10), H7311 (8), H7312 (2), H7760 (18), H7931 (8), H9003 (2)
- A lapon említett további szavak, nyitva: H0430 (4), H1961 (1), H3947 (1), H6213 (1), H9003 (5)
  - nyitva: H0430 6. szakasz, „Judg 1:6” → „Gen 6:6”: csak örökölt könyv vagy fejezet tér el: nem kiírt tanú
  - nyitva: H0430 13. szakasz, „1Sam 4:1” → „1Sam 20:4”: csak örökölt könyv vagy fejezet tér el: nem kiírt tanú
  - nyitva: H0430 13. szakasz, „2Sam 6:1” → „2Sam 20:6”: csak örökölt könyv vagy fejezet tér el: nem kiírt tanú
  - nyitva: H0430 13. szakasz, „7:29” → „20:7”: csak örökölt könyv vagy fejezet tér el: nem kiírt tanú
  - nyitva: H1961 11. szakasz, „Ezekiel 11:26” → „Ez 12:26”: a Sefaria kiírt szövege a mait írja, csak a linkje javított
  - nyitva: H3947 12. szakasz, „Genesis 16:21” → „1Móz 14:21”: a Sefaria kiírt szövege a mait írja, csak a linkje javított
  - nyitva: H6213 15. szakasz, „Job 32:23” → „Job 32:22”: a csere-listából kimaradt: tiltólistás cserét hozna vissza (a lista 417. sora: „32:23” → „32:22”)
  - nyitva: H9003 6. szakasz, „Deut 1:16” → „Deut 1:6”: a szócikk szava nem mérhető a versben
  - nyitva: H9003 12. szakasz, „16:7” → „16:5”: a szócikk szava nem mérhető a versben
  - nyitva: H9003 16. szakasz, „54:6” → „54:5”: a szócikk szava nem mérhető a versben
  - nyitva: H9003 41. szakasz, „Jer 18:6” → „Psa 109:25”: a szócikk szava nem mérhető a versben
  - nyitva: H9003 54. szakasz, „24:12” → „27:12”: a szócikk szava nem mérhető a versben

### TEREMT-001
- A motívum szavai, javítva (angol és magyar sor együtt): H8415 (12)
- A motívum szavai, nyitva: nincs
- A lapon említett további szavak, javítva (angol és magyar sor együtt): nincs
- A lapon említett további szavak, nyitva: nincs

### ANTROP-001
- A motívum szavai, javítva (angol és magyar sor együtt): H2416 (20), H5315 (62)
- A motívum szavai, nyitva: H2416 (1), H5315 (1)
- A lapon említett további szavak, javítva (angol és magyar sor együtt): H0376 (4), H3820 (46), H3824 (64), H5397 (4), H6921 (2), H7307 (12), H7602 (2)
- A lapon említett további szavak, nyitva: H0376 (1), H3820 (1), H7307 (1)
  - nyitva: H2416 30. szakasz, „, 20” → „Jób 33:20”: csak örökölt könyv vagy fejezet tér el: nem kiírt tanú
  - nyitva: H5315 16. szakasz, „נ ׳ענּה” → „ענּה נ׳”: ítélet szerint nem igazolt: vak olvasó: a régi sorrend is elfogadható volna: A versben תענו את נפשתיכם, az ige áll elöl. (vak/itelet_vak.tsv)
  - nyitva: H0376 2. szakasz, „Isa 8:1” → „Hosea 9:4”: egy tanú: a Sefaria mást ír, a szó ott sincs
  - nyitva: H3820 13. szakasz, „אחריּ לב נטה” → „אחריּ נטה לב”: ítélet szerint nem igazolt: olvasó: egyik sem; biztos: igen; a másik is jó: nem; A helyes sorrend נטה לב אחרי volna; Bír 9:3: ויט לבם אחרי אבימלך, az elöljáró nem állhat elöl. (vak/itelet_olvasas.tsv)
  - nyitva: H7307 43. szakasz, „׳י על רוּחַ וַתְּהִי” → „וַתְּהִי רוּחַ י׳ על”: ítélet szerint nem igazolt: olvasó: jó; biztos: nem; a másik is jó: nem; Az ige áll elöl, a רוח י׳ birtokos szerkezet; a versekben (Bír 3:10; 11:29) az על a רוח előtt van, ezért az 1 csak összefoglaló alakként jó. (vak/itelet_olva

## 6. Próbabeírás és ellenőrzés
**Próbabeírás** az `e303e18a7` alapon, a meglévő próbaklónon: 10 098 beadott sor, 0 elutasított; utómérés archívummal és nélküle, visszajátszás és összevetés zöld (igazolatlan 0, besorolás nélkül 0); a beolvasztó 140 tesztje mind átment.

**Zárólista** (az eszköz feje `14ef7309d`, a gyűjtőág `1009be17e`; mért commit `718006871`; új klón nélkül: a próba a `j5/proba9/klon`-ban, az alap a munkafa azonos tábláival futott): összesítő BUKOTT; 72 tétel átment, 32 bukott, 4 gyanú.
- **Átment:** tiszta fa, friss gyűjtőág, csere-lista (10 098 sor), 0 elutasított sor, utómérés archívummal és nélküle, `teszt_beolvaszto.py`, a négy lap névsora, nyitott kérdés, hamis tartomány, `forras_hash`, „hibas” próba biztos hiba nélkül (2087 mérési táblával igazolt).
- **A beírás miatt bukik öt közös tesztfájl:** `bdb_jelolt/teszt_bont.py`, `teszt_bdb_egyreteg.py`, `teszt_folt_szamlalo.py`, `teszt_szotari_gerinc.py`, `teszt_bdb_zaras.py` (az utolsó az alapon is bukik, más tételekkel). A megnézett bukások a régi szöveget várják (például 1Krón 12:27 a mai 12:28, 2Móz 2:6 a mai 2:16 helyén). A várt értékek átírása folt, amely nincs kész; minden bukást nem néztem végig.
- **Az alapon is pontosan így bukik** 19 tesztfájl, a listától függetlenül.
- **A saját két teszt** (`teszt_ki235.py`, `teszt_igehely.py`) a beírt fán bukott, mert a beírás előtti cellákat a mai táblából olvasta; azóta a lista alap-commitjából olvassa. A javítás után a beírt fán is zöld mindkettő (17 és 12 teszt).
- **Saját összevető:** romlott hely 0. A 44 „besorolatlan” az alapszkript köztes száma volt; a gépi besorolás után 0, a kimenet most ezt írja ki.
- **Beépített összevetés:** 50 szócikk jelzett, mind a korábban egyenként megítélt 56 közül: 37 jó változás, 13-ban a kihagyásjel hiánya volt a romlás, ez javítva; az eszköz a jelet a héber alak összevetésekor nem látja, ezért ma is jelez.
- **Négy szám:** angol 6075/6090, magyar 6076/6090, cikk 1053/1060; 217 piros kiírásból 18 olyan szócikké, amelyet a korábbi 198-as magyarázat (`pirosak/pirosak.tsv`) nem tartalmaz: H3051, H3701, H3789, H5051, H5401, H5782, H5930, H6045, H6883, H7122, H8539. Ezeket nem elemeztem.
- **Minőségőr:** M2 3, M4 7, M5 8444 jelzés. A korábbi mérés szerint ezek a lista előtt is hibásak voltak, a számot most nem vetettem össze az alappal.
- **Nyitott lista:** két jelzés, H4671/7 és H8382/5. A két hely a 2., illetve a 4. szakaszban áll, és ott névvel nyitva van; az eszköz rögzített száma téves.
- **Gyanúlisták:** 99 összetapadás (mind a lista előtt is így állt), 351 próbahely, 6 kettőzött könyvnév (a lista előtt is), 32 tanúidézet; a korábbi átnézés ezeket a fajtákat álriasztásnak ítélte, soronként most nem néztem újra.
- **Gyors kapu:** két bukott lépés (F244 helyőrző-átírás, E2–E39); az okukat nem kerestem meg.

## 7. Nem ellenőrzött
- Az új sorokat (a 17 egyenként kijelölt kihagyásjel-hely, a 13 kézi csere, a 6 új kézi ítélet) és a mérőszkript új szabályait csak a gazda nézte; független Opus-kör erre a változatra nem futott.
- Az összeillesztés az A és a B lista foltjaival nem próbált (más végzi). Lap nem készült.
- A vak minták korlátai változatlanok: 50-ből 0 hiba kb. 6%-os felső határ.
