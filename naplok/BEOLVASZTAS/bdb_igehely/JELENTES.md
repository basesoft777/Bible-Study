**Mért: 10 057 csere (a fejlécsorral 10 058 sor), a próbabeírásban a `894f6db08` alapon 0 elutasított; az utómérés mindkét módja, a visszajátszás és a beolvasztó 140 tesztje zöld; az öt közös teszt közül négy zöld, a `teszt_bdb_zaras.py` 214 új sor–kapu bukást ad, mert a javított magyart a javítatlan nyers forráshoz méri.**

# F241 KI23.5 — a BDB igehely-, szórend- és betűcseréinek listája (claude-opus-5-6, 2026-12-25)
Alap: `e303e18a7` (a gyűjtőág rögzített feje). Adattáblát az ág nem ír; a lista `csere/ki23_5.tsv`, a nyitott helyek névsora `nyitott.tsv`.
A korábbi, írás nélküli előkészítés jelentése (2026-12-23) a git-előzményben áll (`2ae57d98d`).

Nyitott kérdés: nincs

## 1. A lista
- **10057 csere** (5047 angol, 5010 magyar): szórend 7868, igehely 2085, betű 57, kötés 47.
- **359 hely név szerint nyitva**, okkal; ebből 232 a felismerő vakfoltjából való, 6 a listából kimaradt jelölt (`csere/kimaradt.tsv`).
- A két tanú szabálya: a Sefaria BDB-szövege és az idézett vers; egy tanú csak a mért csoportokban és a szerkesztő által név szerint engedett helyeken (D86, D95, D96).

## 1b. A második független ellenőrzés után (2026-12-26)
A lista 10 062 → 10 057: pontosan 5 sor esett ki (4 csere és 1 kísérősor), más sor egyik mezője sem változott.
- **H2282/5** (Ezsd 4:5 → 2Krón 7:9, angol és magyar): kivéve, névvel nyitott; a Sefaria ezen a ponton „Ez 45”-öt ír, a javasolt hely hamis.
- **H0817/6** (4Móz 5:1 → 3Móz 19:22, angol és magyar, és a „6:12” kísérősora): kivéve, névvel nyitott; az új alak kettőzés, mert a 3Móz 19:21-22 közvetlenül előtte áll.
- **10 057 csere, a fejlécsorral 10 058 sor:** a kapitányi döntés „10 058” száma csak így egyezik; a 4 csere és az 1 kísérősor mind a listán állt (a régi 228., 229., 462., 5465., 5740. sor).
- A sorok `ts=2026-12-25` dátuma a mérésüké: a nap szándékosan rögzített, hogy a többi sor bájtra azonos maradjon; az újraépítés 2026-12-26-i.
- **H0587/3** marad: az új hely helyes, a tanúsítása hibás; a tanúmező javítása kiadás utáni tétel.
- **A négy lap nyitott sorai a `lap_nyitott.tsv` szerint:** a motívum szavain, a KI23.7 jellistái nélkül HAMART-001 30, ISTENTISZT-001 25, TEREMT-001 4, ANTROP-001 17; az 5. pont összesítője csak a szavak szerinti bontás.
- **`teszt_bdb_zaras.py`:** az új sor–kapu bukás a mérőé (a javított magyart a javítatlan angolhoz méri), nem a listáé, de nem is „örökölt”: név szerint a `pirosak/zaras_uj_bukasok.tsv`-ben állnak. A mérő javítása kiadás utáni tétel.
- **A 98 régi `teljes` magyar sor** mind `elavult` állapotú, megjelenítő nem olvassa (kapitányi döntés, 2026-12-26, 6. pont).
- Az `eredet`-lépés a közös beírásban nem fut.

## 1a. A két megnyitott pont és a döntések átvezetése (2026-12-25)
A lista 10 098 → 10 062: 36 sor kiesett, 8 új alakja változott, új sor nincs, a többi sor minden mezője azonos.

**Ellentmondó tanúvers: 18 hely, 36 sor kiesett, névvel nyitott:** H1540/22, H1925/2, H2403/5, H2673/6, H3032/3, H3527/3, H3617/5, H3644/7, H3664/4, H3741/2, H5071/7, H5647/5, H6119/3, H6440/47, H8178/2, H8334/12, H8549/7, H8668/3. Kiadás előtt a próbalap-olvasó név szerint nézi: H2403/5, H6440/47, H6440/48.

| hely | új alak | a vers szavai | ítélet |
|---|---|---|---|
| H6440/48 | לפני י׳ | 1Móz 17:1 „לְפָנַי” | marad: a versben más szó áll, nem mind a cella szavai |
| H1121/14 | מַטֵּה ב׳ י׳ | 4Móz 36:5 „מַטֵּה בְנֵי יוֹסֵף” | marad: a rövidítés a cellában kiírt szóra utal, a sorrend azonos |
| H3808/13 | לְלֹא שָׁאָ֑לוּ | Ézs 65:1 „לְלוֹא שָׁאָלוּ” | marad: írásmód, a sorrend azonos |
| H8034/4 | נִקְרָא שׁ׳ עַל | 2Sám 12:28 „וְנִקְרָא שְׁמִי עָלֶיהָ” | marad: rag, a sorrend azonos |
| H0331/3 | חַלּוֺנוֺת א׳ | Ez 40:16 „וְחַלֹּנוֹת אֲטֻמוֹת” | marad: írásmód, a sorrend azonos |
| H2734/5 | חרה אף | Jób 32:2 „חָרָה אַפּוֹ” | marad: rag, a sorrend azonos |
| H3808/8 | ויאמרו לוא הוא | Jer 5:12 „וַיֹּאמְרוּ לֹא הוּא” | marad: írásmód, a sorrend azonos |
| H4581/5 | אֱלוֺהַּ מָעֻזִּים | Dán 11:38 „וְלֶאֱלֹהַּ מָעֻזִּים” | marad: írásmód, a sorrend azonos |
| H7847/3 | תַּחַת אִישׁ | 4Móz 5:19 „תַּחַת אִישֵׁךְ” | marad: rag, a sorrend azonos |

- **D1, H5462 (Préd 12:14 → 12:4): marad.** A Sefaria kiírva „of doors Ec. 12:4”-et ad, és a héber 12:4-ben áll a „וְסֻגְּרוּ דְלָתַיִם”. A `KONYVFELOLDAS_NYITOTT` a tesztfoltban kiürül; döntéssor: `DT-F241kibdcd`.
- **D2, H5057/6 (1Krón 12:27 → 12:28): a listán marad** (a kapitány a kiejtést visszavonta: a tábla héber versszámot tárol, a megjelenítés vált Károlira). Mind a 17 számozásváltó helyet megmértük a KI23.7 átváltójával (`ig2k_atvaltas.tsv`): az új számból kiírt Károli-versben a szó mind a 17 helyen ott áll, a régi számból 16 helyen rossz vers íródna ki. A H0410/4-nél (Ézs 9:6) a Macula Károli-oszlopa téves, a TAHOT és a Károli szövege („erős Istennek”) igazolja. A lapgenerátor saját átváltóját nem futtattuk.
- **L1, `eredet`: a lépés most nem fut, kiadás utáni tétel a beolvasztó javításával együtt.** A lépés kész (`eredet_lepes.py`, öt teszt), de a változása nincs a naplóban, ezért utána a `visszajatszas` és az `utomeres` piros. Helyette a `teszt_bont.py` a naplóból fejti vissza az átírt szócikket, és csak akkor engedi át, ha az a nyers forrással betűre egyezik; négy ellenpélda. A feltétel mérése: a `bdb_vers_jelentes.py` kimenete a lépéssel (855 átállított szakasz) és nélküle azonos, 0 eltérő adatsor; csak a fejléc fájl-hash-e más.
- **L2, H7126/3 („וקרב רחק דֿ” → „דֿ רחק וקרב”): a sor marad.** A rafe-s alakot a Sefaria szó szerint hozza (`6579f7b19d7953adaf78c73b2944f654.json`); a három hely név szerint a `nyitott_rafe.tsv`-ben áll, a teszt szabálya nem változott.
- **`teszt_bdb_zaras.py`, a teljes hibahalmaz az alaphoz mérve** (`pirosak/zaras_uj_bukasok.tsv`; a 10 060-as és a 10 062-es listán azonos eredmény): az alapon 806, a beírt fán 1022 sor–kapu bukás, 216 új, 0 megszűnt; egyik se új címkehiba. Okuk: igehely 205, igehely és szórend 1, szórend 9, betűcsere 1. A kapu a javított magyart a javítatlan nyers forráshoz méri. A mai angol szakasszal mérve 212 eltűnik, 3 az alapon is bukik (H5046, H7230, H8104), 1 marad: H4853, ahol a magyar kiírja a könyvnevet („Jer 23:36”), mert előtte 2Kir áll, az angol csak a számot. Két hely, ahol a csere csak a magyarban áll: ez, és a H1768 kötőjele („כָּל־קֳבֵל”, két tanúval; az angol cella a régi alak, név szerint a `bdb_pr/nyitott_kotesek.tsv`-ben).

**A folt által kivett javítósorok** (a beírt állapoton mérve): 41 kivett vagy igazított sor, 37 javítása benne áll a táblában, 4 javított alakja nem áll ott, de egyik hatás sem vész el:
- H1330/2 (Jer 8:13 → Ámós 8:13), H1612/2 (Én 8:9 → 5Móz 8:9), H2389/5 (2Móz 31:11 → Jer 31:11): a javítósor célja volt téves; a lista két tanúval mást ír: Jer 18:13, Én 7:9, 2Móz 32:11.
- H8415/9: a sor nem veszett el, a hibás alakja igazodott az új szórendhez; a megjelenített szöveg betűre azonos.

A többi folt nem vesz ki javítósort; a `tilto_lekerult.patch` a tiltólistáról vesz le 38 sort, két tanúval.

## 2. Kihagyásjel (kapitányi döntés, 2026-12-25)
A szórendcserék 122 sorban elhagyták vagy a szóba ragasztva vitték volna tovább a szótár kihagyásjelét („֗֗֗”, a Sefariában „…”). Mindben megmarad, a mai jellel, a Sefaria szerinti helyen: 88 sor géppel, 34 egyenként, indokkal (`kihagyas_kezi.tsv`, 17 angol hely a magyar párjával). Hely nélkül egy sem maradt. Négy helyen (H1598 5., H3772 27., H6951 7., H7786 3. szakasz, 8 sor) a jel a régi alakban is a szóba tapadt: levéve, a Sefaria szerinti helyre téve. További két helyen (H0413 14., H1980 21. szakasz) a jel a szavakba ragadt: ott a jelet is a szavak közé tettük. A `teszt_ki235.py` a teljes listán és cellánként is ellenőrzi, hogy jel nem vész el.

## 3. A régi alak próbája
- A nem héber cserék régi alakját a `regi_proba_meres.py` méri: a szócikk szava a régi igehelyen nincs, az újon ott van. **2082 sor mért és hibás**, a mező a mérési tábla sorára mutat (`regi_proba_meres.tsv`).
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
- A motívum szavai, javítva (angol és magyar sor együtt): H0056 (1), H0127 (4), H0423 (8), H2403 (38), H2555 (4), H7451 (44), H7843 (9)
- A motívum szavai, nyitva: H2403 (2)
- A lapon említett további szavak, javítva (angol és magyar sor együtt): H0006 (4), H0776 (11), H1288 (14), H1818 (20), H2254 (2), H2256 (4), H2554 (6), H2717 (2), H2738 (2), H3905 (2), H4072 (2), H4288 (4), H4390 (8), H5034 (6), H5518 (2), H5544 (2), H5927 (24), H6231 (2), H6419 (2), H6440 (71), H7045 (4), H7093 (10), H7324 (4), H7621 (4), H7667 (4), H7701 (6), H7703 (4), H7845 (2), H8045 (8), H8068 (2), H8074 (10)
- A lapon említett további szavak, nyitva: H0329 (1), H1288 (2), H6440 (2)
  - nyitva: H2403 5. szakasz, „בח ׳דבק” → „דבק בח׳”: ellentmondó tanúvers: a megnevezett versben (2Kir 3:3) ugyanazok a szavak más sorrendben állnak
  - nyitva: H2403 5. szakasz, „Isa 1:18” → „Amos 1:18”: csak örökölt könyv vagy fejezet tér el: nem kiírt tanú
  - nyitva: H0329 2. szakasz, „Gen 5:10” → „Gen 50:10”: egy tanú: a Sefaria mást ír, a szó ott sincs
  - nyitva: H1288 12. szakasz, „י ׳ברך” → „ברך י׳”: ítélet szerint nem igazolt: olvasó: jó; biztos: nem; a másik is jó: igen; 1Móz 24:48 ige + tárgy rendje (ואברך את יהוה), de az „accusative” szó után a י׳ előre is kerülhetett. (vak/itelet_regi.tsv)
  - nyitva: H1288 12. szakasz, „י את ׳נפשׁי ברכי” → „ברכי נפשׁי את י׳”: a javasolt rend a versek felszíni szórendjének javítása után más lett, és az új rendet olvasó még nem ítélte meg
  - nyitva: H6440 47. szakasz, „אַבְרָהָם לִפְנֵי עֹמֵד” → „עֹמֵד לִפְנֵי אַבְרָהָם”: ellentmondó tanúvers: a megnevezett versben (1Móz 18:22) ugyanazok a szavak más sorrendben állnak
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
**A végleges lista próbabeírása (2026-12-26)** a gyűjtőág `894f6db08` fején (a szál `a8c2d7d01` commitja sima merge-dzsel, helyi klónon): 10 057 beadott sor, 0 elutasított; utómérés archívummal és nélküle, visszajátszás és összevetés zöld; a beolvasztó 140 tesztje, a `teszt_bont.py`, `teszt_bdb_egyreteg.py`, `teszt_folt_szamlalo.py`, `teszt_szotari_gerinc.py`, `teszt_ki235.py`, `teszt_igehely.py`, `teszt_eredet_lepes.py` zöld; a `teszt_bdb_zaras.py` piros: az alapon 19835, a beírt fán 20049 sor–kapu bukás, 214 új (név szerint: `pirosak/zaras_uj_bukasok.tsv`), 0 megszűnt. A teljes zárólista a végleges listán nem futott újra (KI23.27).

**A korábbi, 10 062-es lista próbabeírása** az `e303e18a7` alapon, a meglévő próbaklónon: 10 062 beadott sor, 0 elutasított; utómérés archívummal és nélküle, visszajátszás és összevetés zöld (igazolatlan 0, besorolás nélkül 0); a beolvasztó 140 tesztje mind átment.

**Tesztek a beírt fán**, a `tesztek_varthato.patch` újramért változatával:
- zöld: `teszt_bont.py` (73), `teszt_bdb_egyreteg.py` (27), `teszt_folt_szamlalo.py` (59), `teszt_szotari_gerinc.py` (103), a saját `teszt_ki235.py` (20 tétel), `teszt_igehely.py` (12), `teszt_eredet_lepes.py` (5);
- piros: `teszt_bdb_zaras.py`, 6 tétel; ugyanez a 6 az alapon is bukik, az új sor–kapu bukások okonként az 1a. pontban.
- A folt a beírás utáni állapot várt értékeit írja: beírás nélkül a `teszt_bont.py` 4 tétele bukik vele, ezért a beírással egy commitban megy be.

**A foltok a gyűjtőág `5e3e1f92e` fején** is illenek, sorban, mind az öt.

**Zárólista, a javított eszközzel** (gyűjtőág `5e3e1f92e`, az eszköz változtatás nélkül, saját klónokkal; mért commit `1f97e4046`; az első futás a `46d5fdce7`-en tételenként ugyanezt adta): összesítő BUKOTT, 84 átment, 25 bukott, 4 gyanú. A foltok a gyűjtőág mai fején mind illenek, 0 elutasított sor, az utómérés mindkét módja RENDBEN, a szál összevetője 0 romlott hely.

| bukott tétel | kié | ok |
|---|---|---|
| 17 tesztfájl: `teszt_adatmero`, `teszt_szakasz_bemenet`, `teszt_illesztes`, `teszt_olvaso_pilot`, `teszt_angol_javitott`, `teszt_bdb_vers_jelentes`, `teszt_olvaso_szerver`, `teszt_sebesseg`, `teszt_tervor`, `teszt_bdb_adatblokk`, `teszt_f212_cs3`, `teszt_futtat`, `teszt_general_ellenorzo`, `teszt_glossza_api_koteg`, `teszt_kesz_lap_hamart`, `teszt_lektor_kerdesek`, `thayer_jelolt/teszt_lanc` | örökölt | az eszköz szerint az alapon pontosan ugyanez bukik |
| `teszt_bdb_zaras.py` | örökölt, a listáé 216 új sorral | 1a. pont: a javított magyart a javítatlan nyers forráshoz méri |
| `teszt_elszamolas.py` | örökölt, a listáé 57 + 54 új sorral | az eszköz nem tudta bizonyítani (levágott lista); teljes listával mérve: 57 új mellékfájl nincs besorolva (40 a `bdb_igehely`, 17 a `bdb_jel` mappából), és 54 tárolt sor a törölt vagy igazított javítósorra mutat. Eltűnt hiba nincs. A beírás után a közös nyilvántartás frissítendő |
| `thayer/teszt_valtozaslista.py` | örökölt | a Thayer-lista a `szotar_hu_javitas.tsv` sorait sorszámmal azonosítja; az alapon is elavult (a 294. sornál áll meg), a mi foltunk 40 sort töröl, ezért a 883.-nál áll meg |
| hu_illeszt: csak a lista szakaszain változhat (33 307 jelzés) | az eszközé | minden szövegváltozás (3265 szakasz) betűre visszavezethető a lista cseréire; a többi csak a `ts=` napja, a szülőcella hash-e vagy az eltolás. Két ok: a `bdb_igehely` lépése `{ts}`-t ad `{hu_ts}` helyett, és a `teljes` cella cseréjét az eszköz nem köti a szakaszaihoz (80 szakasz) |
| beépített BDB-összevetés (50 szócikk) | az eszközé | soronként azonos a korábbi futással, amelynek mind az 50 tételét egyenként megítéltük (`zaro/osszevet_itelet.tsv`): 37 jó változás, 13-ban a kihagyásjel hiánya volt a hiba, az azóta javítva; az eszköz a héber számozásra váltást és a kihagyásjelet romlásnak látja |
| négy szám (216 sor) | örökölt és mérési korlát | a korábbi 217 sorból egy eltűnt (H8178), új nincs; okok: `pirosak/pirosak.tsv`, `pirosak_10098.tsv` |
| minőségőr | örökölt, illetve az eszközé | M2 3 és M4 7 tétel az alapon is áll. M5 8413 kulcs: 7876 új szópár, ebből 7866 korábban soronként „jó” ítéletű, 7 alaphiba (`pirosak/minoseg_kulonbseg.tsv`), 3 már az alapon is állt (az őr cellánként legfeljebb három párt ír ki: H3383/2, H4210/2, H8064/7) |
| gyors kapu, F244 | örökölt | a `naplok/F241_KI23_18_jelentes.md` két sora (`zaro/gyors_kapu.md`) |
| gyors kapu, E16, E56 | örökölt, illetve a hívásé | E16: üres PR-cím; E56: a lapszintű mérés a beírás után újramérendő |
| gyors kapu, E49 | a listáé volt, **javítva**, a `1f97e4046`-on már nincs meg | a H8415/9 igazított javítósora ok nélkül állt; a folt most a `szotari_jel` okhoz köti, és a törölt 40 javítósor árva kötését is kiveszi; a kapu függvényével újramérve 0 találat |

Az E9 (a kérdőívek 20 sora) már 0. **Gyanúlisták:** 99 összetapadás, 351 próbahely, 6 kettőzött könyvnév, 32 tanúidézet: soronként azonosak a korábban átnézettekkel, új nincs.

**Az A és a B listának:** a mi foltunk 40 sort töröl a `szotar_hu_javitas.tsv`-ből (a 848. sortól lefelé), ezért aki sorszámmal hivatkozik rá, annak a C lista előtt kell mérnie.

**Kiadás utáni tételek:** (1) az `eredet` pótlása a beolvasztó javításával (`eredet_kovetendo` csak akkor ír, ha az oszlop az alapban még nincs meg); a már `javitott:` jelű 2459 átírt szakasz sem kap új osztályt, és a `szorend`, `igehely`, `betucsere` név hiányzik a `SEMA.md` `eredet`-listájából. (2) H6471 8. szakasz (4. pont).

## 7. Nem ellenőrzött
- A két megnyitott pont kódját és a kieső sorokat csak a gazda nézte.
- Az új sorokat (a 17 egyenként kijelölt kihagyásjel-hely, a 13 kézi csere, a 6 új kézi ítélet) és a mérőszkript új szabályait csak a gazda nézte; független Opus-kör erre a változatra nem futott.
- Az összeillesztés az A és a B lista foltjaival nem próbált (más végzi). Lap nem készült.
- A vak minták korlátai változatlanok: 50-ből 0 hiba kb. 6%-os felső határ.
