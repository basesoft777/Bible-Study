**Mérce:** F286 idézetmérő: 162 → 77 élő hely (T/H/I 15/45/17). A mérő 13 javított helyet élőnek lát, 2 élő helyet eltűntnek, így valójában 66 él. Régi helyszám-mérce: T/H/I 16/45/12 → 15/26/6. **Állapot:** a D19 okcsoportjai, a K37 (az 5Móz 28:18 kikerült, DT-F241x) és a tesztek bent. Kiadott lapot nem változtat: a HAMART-001 a javító kiadásig (F292/D18) be van fagyasztva. **Következő:** zöld CI után az integrátor merge-e (DT1127); utána a D20 a `claude/f241-d20-okszamlalo` ágon. **Akadály:** az F232 egyetlen bukása környezeti (a main-en is bukik); a `nyilt_mag/` a merge után a main Actionben újragenerálódik (l. lent). Az E49 zöld: a 334 új javítósor 10 okhoz kötve, számlálóval.

**A szerkesztő szava:** „reggelre legyen javitva a generátor és az oldalak” (D19). 2026-12-10 reggel: „felesleges nézni ennyi hibával és generálni is”. Ezért a PR a kiadott lapot nem változtatja.

**A szerkesztő szava:** „reggelre legyen javitva a generátor és az oldalak” — a menet a DT1053 szerint „mondatfajtánként, nem észrevett hibánként” (D19). Ez a PR a gazda 7 (d5a6c3bc után: K36 HF76, HF95) és a gazda 8 okonkénti javítása a három próbalapon.

**Mért eredmény:** a 162 számolt F286-helyből (dontes=el, a 9 nem hamis S1 nélkül) a gyors próbán **77** (valójában 66; a H:457 a K37-tel eltűnt) él (`python3 eszkozok/f286_meres.py <lapok>`, az idézet a lap látható szövegében); az idézetmérő 13 javított helyet élőnek lát, mert az idézett szó a helyes mondatban is áll (H:939, H:964, 965, 967, 968, 969, 970, 972, H:2773, H:2776, H:2938, I:1050, T:853 héber része). A 185-ös számból a régi mérce (F267-lista) 23 helye külön: `lapgen_helyszam.py`. A gyors próba BUKÁS-száma T/H/I 3/6/7, változatlan a gazda 7 végéhez képest (nem ebből az ágból jön).

## Kapu

A teljes push előtti kapu (`push_elott.py --teljes`, venv Python, `PARDES_DB=~/pardes/pardes.db`) a 33631ede-n futott, a javítás után a részleges kapu a 70f6150e-n (minden lépés zöld az F232 környezeti bukásán kívül) és az F251 a aa0b86bf-n.
- **Javítva a kapu után (70f6150e, aa0b86bf):**
  - F244/E26: a gazda 8 átadójában a döntés-helyőrző átírása a végleges DT1143-ra;
  - F251: a K37 számaihoz (49 → 48 hely, 56 → 55 vers, 242 → 243 elutasított vers, 56 → 55 kapcsolat, az árar 6 → 5 helye) igazított lapgen-tesztek: kettő az ismert listán állt (most zöld), 13 a régi HAMART-számokat rögzítette (a részleges kapu találta meg; igazítva: a aa0b86bf-n az F251 lapgen-tesztsor zöld, nincs új bukás).
- **Második teljes kapu (013d6d74, a main behúzása és az E49 után), majd részleges kapu (93f97bbc):** minden lépés zöld, egyetlen kivétel az F232 környezeti bukása. Zöld: F244, E2–E39 (E26), E1 (a 44. szabály: a számláló a Macula görög párját a segéden át olvassa), E38, E39, E49 (`folt_kapu.py` és `--futtat`), F251 lapgen-tesztsor (nincs új bukás), F282, bekötés.
- **A main behúzása (ab3fcf97):** az `adat/bdb_szakasz_hu.tsv` a merge-ölt kóddal újragenerálva (`hu_illeszt.py --ts 2026-11-11`: a HF76 és a main DT995-je együtt). Az `adat/bdb_vers_jelentes.tsv` B19 fejléc-hashe a main `bdb_forras_javitas.tsv`-jéhez igazítva; a main-en is elavult volt, sor nem változott.
- **E1, E38, E39, E28/F217: zöld.** A kiadott HAMART-001 lapot a befagyasztás (`adat/lap_befagyasztas.tsv`, F212) kiveszi a generálásból és az összevetésből. A friss HAMART-lappal eldobható munkafában is mértem: E1 0 SÉRTÉS, E38 145/145, E39 zöld.
- **Olvasó bekötés-összevetés:** 0 HIBA.
- **F232 olvasó-tesztek:** a venv Pythonnal futnak. Egyetlen bukás: `teszt_tetelmerce` #22 (`/szo/G0264`). A main-en (0744310a) ugyanígy bukik ugyanezzel a `pardes.db`-vel (2026-12-03), tehát környezeti, nem az ág hibája.
- **F282 helyszám:** RENDBEN (T 16 → 15, H 45 → 26, I 12 → 6).
- **Az ágon javított valódi visszaesés (7e20e064):** a GK-31 futásidő-kapu (egy lap ≤ 60 s) bukott: a HAMART 114 s alatt generálódott, a main-en a két lap együtt 94 s alatt. A K10 soronként újraépítette a Károli-táblát; most egyszer épül, a kimenet nem változik.
- **Az 5. okcsoport elírása (b52dcda6):** „A„megtelt erőszakkal”” → „A „megtelt erőszakkal”” (`adat/kapcsolatok.tsv`).

## Okcsoportok (eltűnt F286-helyek; régi → új; igazoló tábla)

### (K36) HF76, HF95 (gazda 7: 4d26810a, b08ac49f) és HF56 (7da8347c)
*Eltűnt F286-hely: 1 — #69 H:2207*
- HF76 H:1788, HF95 H:2190/H:2199/H:2207: a gazda 7 átadója szerint.
- **HF56 (H:1147):** a G5356 φθορά Thayer-bekezdése két pontra vágva (`bont.SZAMFEJ_KIVETEL`, a „cf. Schott ad loc.” utáni „2. in the N. T.” fej). Régi: az 1. pont alatt a 2. pont szövege is („… vö. Schott a helynél. 2. az Újszövetségben erkölcsi értelemben romlottság …”). Új: külön „2. — az Újszövetségben erkölcsi értelemben romlottság, azaz erkölcsi hanyatlás” pont; a 2Pét 1:4, 2:12, 2:19 a 2. pontba (`adat/thayer_vers_jelentes.tsv`). Igazolás: `konkordancia/Thayer_teljes.tsv` G5356 („2. in the N. T. in an ethical sense”).

### (1) BDB-hivatkozás — az F46 könyvfeloldási javaslatai (3aaaee4e) — 6 hely: H:1335, H:1480, H:1804 ×4
*Eltűnt F286-hely: 7 — #38 H:1335, #43 H:1480, #44 H:1480, #58 H:1804, #59 H:1804, #60 H:1804, #61 H:1804*
Ok: az F46 (`naplok/BDB_KONYVFELOLDAS_csere.tsv`) csak a „csere” sorokat javította; a „kezi” és döntés nélküli sorok hibás hivatkozása a fordításba ment. `eszkozok/bdb_jelolt/f46_hu_javit.py` → `adat/szotar_hu_javitas.tsv` (B78): 319 gépi sor (egyetlen javasolt hely; a TAHOT szerint a Strong ott áll ±1 vers, a forrás helyén nem) + 3 kézi sor.
- H0056: „kapuk 1Sám 3:26; föld 1Sám 24:4” → „kapuk Ézs 3:26; föld Ézs 24:4” (TAHOT: H0056 Ézs 3:27 Károli / 24:4)
- H0779: „1Sám 26:29” → „1Sám 26:19” (TAHOT: H0779 csak az 1Sám 26:19-ben)
- H7843: „Péld 57:1; Péld 58:1; Péld 59:1” → „Zsolt 57:1; Zsolt 58:1; Zsolt 59:1” (F46 napló 4771/4782/4793, Macula)
- H7843: „Ézs 36:10 (a versben kétszer) = 18:25” → „… = 2Kir 18:25” (TAHOT: H7843 2Kir 18:25)
- a többi 315 sor ugyanígy (a táblában `tetel = F241-D19-BDBHIV`, az `indok` a napló pozíciójával).

### (2) Generátor-mondatok (2d027171) — 27 hely
*Eltűnt F286-hely: 18 — #20 H:954, #67 H:2140, #115 I:184, #116 I:185, #117 I:186, #118 I:187, #119 I:188, #120 I:189, #121 I:190, #122 I:191, #123 I:192, #124 I:193, #125 I:194, #126 I:195, #127 I:196, #128 I:197, #129 I:198, #130 I:199; a mérő még élőnek látja: #21 H:964, #22 H:965, #23 H:967, #24 H:968, #25 H:969, #26 H:970, #27 H:972, #131 I:198, #173 I:1050*
- **K10, a szó helyeinek száma a TAHOT szerint** (`szamitas/szocikkek.szo_soron/szo_helyei`, áttekintő tábla és 4.9): HAMART „Helyek a motívumban”: ával 2→3, adámá 10→15, árar 4→6, chattát 1→2, chámász 12→13, iccávón 2→3, ra 1→5, sáchat 7→8 (TAHOT_kivonat.tsv × elofordulasok.tsv). H:964–972 (7), H:2140.
- `s4.bevezeto` (H:954): „A motívumot 10 héber szó és 5 görög szó hordozza: …” → „A motívum helyeihez 10 héber szó és 5 görög szó tartozik: …” (a ra, álá, ával csak tematikus helyek Strong-értéke; a 3. szakasz szerint nem lexéma). **Új mondat, jóváhagyásra.**
- `e2.jelentes/e2.ubs.tokenenkent.szo` (I:184–199, 16): „H7121: segítségül hívni · Qal 2.c; H8034: —” → „לִקְרֹ֖א (likró): segítségül hívni · Qal 2.c; בְּשֵׁ֥ם (besém): —” (a Kulcsszó oszlop alakja).
- `s4.p14.kov(.rejtettel)` (I:1050): „Aki a Károliban a „hív” vagy a „segítségül” vagy a „név” szóra keres, a 49 találat …” → „Aki a Károliban egy-egy szó kulcsszavaira együtt keres („hív” és „segítségül”, ill. „név”, „hív” és „segítségül”), a 49 találat 63%-a …, és a motívum 2 helyét nem találja meg” (a találat az együtt kereső olvasóé: `szotari_karoli.egyutt_talalat`). **Új mondat, jóváhagyásra.**

### (3) Hamis próza és adat (76c9e691) — 9 hely: H:675, H:939, H:662, H:3077, I:1071, I:1450, I:1454
*Eltűnt F286-hely: 6 — #13 H:675, #14 H:662, #104 H:3077, #174 I:1071, #175 I:1450, #176 I:1454; a mérő még élőnek látja: #19 H:939*
- H:675: „(182 eset, 1654 vers)” → „(176 eset, 1654 vers)” (a tábla látható sorai; `md/kizart`).
- H:939: „A hely a szomszédos vers, a Róm 8:21 folytatása” → „… a Róm 8:21 előzménye” (Károli Róm 8:20–21); az ok címkéje „egy bent lévő hely folytatása” → „egy bent lévő hely szomszédos verse” (4 sor; `elutasitasi_okok.tsv` 123, névtábla, kódkönyv).
- H:662: „A test enyészete vagy romlandósága, nem a föld romlása” → „A test enyészete vagy más romlás (moly rágása, az elme megromlása), nem a föld romlása” (jeloltek.tsv Luk 12:33 indoklása).
- H:3077: „Ezékielnél … három tárggyal áll: …” → „… négy tárggyal áll: …, és Tírus királyának belseje, amely kereskedése bősége miatt telt meg erőszakkal (Ez 28:16).” (elofordulasok.tsv Ez 28:16; Károli Ez 28:16)
- I:1071: „A szótár tagolása így ugyanazt a határt rajzolja meg, amelyet a motívum …” → „… hasonló határt rajzol meg …, de nem ugyanott: az Úr nevét hívó 1Kir 18:24-et is a hamis istenekhez sorolja, a motívum pedig a Baál nevével álló 1Kir 18:25-26-ot ellenpontként, kimondott kivételként benne tartja.” (bdb_vers_jelentes.tsv H8034; elofordulasok.tsv)
- I:1450: „A motívumhoz az a hely tartozik, ahol a név után az Úr neve áll.” → „…; kimondott kivételként, ellenpontként a Baál nevével álló 1Kir 18:25-26 is benne maradt.”
- I:1454: „a többi erős kapcsolat a Genezis helyeit és az 1Móz 4:26-ot köti a későbbi helyekhez” → „a többi erős kapcsolat a Genezis helyeit köti egymáshoz, az 1Móz 4:26-ot a későbbi helyekhez (Sof 3:9, Jóel 2:32, 2Móz 33:19), a 2Móz 33:19-et pedig a 34:5-höz” (kapcsolatok.tsv, magas).

### (4) Thayer- és SECE-forráshibák (8e42e115) — 10 hely: H:1069, H:1094 ×2, H:1119, H:1144, H:1148, H:1216, I:549, I:563, T:679
*Eltűnt F286-hely: 10 — #30 H:1069, #31 H:1094, #32 H:1094, #33 H:1119, #34 H:1148, #35 H:1144, #37 H:1216, #136 I:549, #138 I:563, #192 T:679*
- `{b}` félversjel: „1Kor 3:17{b}” → „1Kor 3:17b” (`bemenet/kartya._TAKARITAS`).
- G2671: „Verfiuchung,Verwünschung” → „Verfluchung, Verwünschung”; „főként כְּלָלָה megfelelője” → „főként a קְלָלָה megfelelője” (Macula: κατάρα 23× H7045).
- G5356: „Aeschylus” → „Aiszkhülosz”; G1944: „(Bölcs 3:12 ( Bölcs 3:13 ); Bölcs 14:8>;” → „(Bölcs 3:12–13; 14:8;”; G1941: „a קָרָא szóra;” → „a קָרָא fordítására használja;”, „יְהוָה בְּשֵׁם קָרָא” → „קָרָא בְּשֵׁם יְהוָה”; G0012: „Innen: 'a mélység' tengere:” → „Innen a tengerről mint „mélységről”:”.
- SECE G2671: „עָלָה | álá | H5927 | felmenni: emelkedni” → „אָלָה | álá | H0423 | …” (Macula: κατάρα → H5927 0×, H0423 2×).

### (5) Cellakezdés, egyes szám, belső szavak (694eca8e) — kb. 22 hely
*Eltűnt F286-hely: 23 — #79 H:2763, #82 H:2779, #83 H:2780, #84 H:2781, #85 H:2782, #86 H:2791, #87 H:2930, #88 H:2935, #89 H:2937, #91 H:2952, #92 H:2953, #93 H:2955, #96 H:3049, #101 H:3054, #103 H:3056, #109 H:3179, #110 H:3179, #111 H:3179, #112 H:3180, #113 H:3180, #180 I:1366, #181 I:1367, #185 I:1543; a mérő még élőnek látja: #80 H:2773, #81 H:2776, #90 H:2938*
- „(e) szó szerint visszatér …” → „(e) Szó szerint visszatér …” (`munkaszo._utana_nagybetu`; H:2930–2955); a 7. szakasz Funkció-cellája nagybetűvel (H:2763, H:2779–2791); „„megtelt erőszakkal” szópár …” → „A „megtelt erőszakkal” szópár …” (H:2773, H:2776).
- „(Az értelmezett helyek: Gal 3:13.)” → „(Az értelmezett hely: Gal 3:13.)” (`s9.tanu.mit.targyalt.egy`; H:3049, H:3054, H:3056). **Új sablonsor.**
- „Áthorgonyozva a Róm 10:14-ről.” → a proveniencia-toldásba (I:1366, I:1367).
- `kiadasok.tsv`: „Az arany lap első kiadása” → „A lap első, mintalapként készült kiadása”; „a CS3 generátor-kör javításaival” → „a generátor egy javítókörének javításaival”; „az LXX-híd …” → „a Septuaginta-összevetés …”; „az olvasói kapu 0 BUKÁS-sal … zárult” → „az olvasói szöveg gépi ellenőrzése hibát … nem talált” (H:3179, H:3180, I:1543).

### (6) Latin műcím a `visszhang_tanuk.tsv` egészén (4b653971)
*Eltűnt F286-hely: 2 — #95 H:3048, #201 T:1126*
„On Noah and the Ark 22.80” → „De Noe 22.80” (CPL 126); „Commentary on Galatians” → „Commentarii in epistulam Pauli apostoli ad Galatas” (CPL 591); „Homily on Romans 14” → „In epistula ad Romanos commentarius, 14. homília” (CPG 4427); „Commentary on the Epistle to the Romans (Book 8)” → „Commentarii in epistulam ad Romanos (8. könyv)” (CPG 1457). URL a proveniencia-toldásban. Efrém „Commentary on Genesis 5.2.2” marad (Clavis-szám nem igazolt).

### (8) BDB szövegtanú-jelek, ketív/keré; sablonmondatok (1fef010d) — kb. 12 hely
*Eltűnt F286-hely: 9 — #51 H:1573, #64 H:1944, #78 H:2732, #153 I:808, #164 I:831, #165 I:831, #183 I:1423, #184 I:1427, #187 T:171; a mérő még élőnek látja: #157 I:831, #163 I:831*
- „(ᵑ6 ᵐ5 Jerome De Ri)” → „(Pesitta Septuaginta Jerome De Ri)”; ᵐ5/ᵑ6/ᵑ7/ᵑ9/ᵑ0 → Septuaginta/Pesitta/Targum/Vulgata/maszoréta szöveg; „Kt, Qr” → „ketív, keré” (H:1480, H:1573, H:1804, I:831); „Jastr s.see” → „Jastr a címszónál”.
- I:808: „A szótár idézi, de a jelentéspont nem azonosítható: 1Móz 4:26, 1Kir 18:24.” → „A szótár idézi a verset, de a motívum szavának jelentéspontja ebből nem azonosítható biztosan: …” **Új mondat, jóváhagyásra.**
- I:1423: „a Vulgata egyiknél sem használja mindkét szövetségben ugyanazt a latin szócsaládot” → „… mindkét szövetségben mindenütt ugyanazt …” (a tábla: invoc- ÚSZ 4/4, ÓSZ 12/13). **Új mondat, jóváhagyásra.**
- I:1427: „… a 13 ellenőrzött latin versből 12-ben (…)” → „… 12-ben szintén ezt használja (…)”.
- T:171: „38 biztosabban” → „38 biztosan”; H:2732: „többsége közepes bizonyosságú” → „többsége kevésbé biztos”; H:1944: „a SECE szólista” → „a Strong-féle bővített szólista”.

### (9) Próza S2–S4 (f562a198)
*Eltűnt F286-hely: 6 — #1 H:21, #10 H:466, #17 H:912, #97 H:3050, #134 I:420, #202 T:1127*
H:21 „Kizárt hely például” → „Kizárt helyek például”; H:466 „senki sincs kivétel” → „senki sem kivétel”; H:912 „nem a 1Móz 6:11-13” → „nem az 1Móz 6:11-13” (7 sor); I:420 „az Ő nevét” → „az ő nevét”; T:1127 „a LXX szerinti” → „a Septuaginta szerinti”; H:3050 „Lámekh” → „Lámek”.

## E49: a javítósorok okai (F294 folt-kapu)

A D19 334 új javítósor-kulcsa (mind a D19 saját sora, a main-en egy sem állt) 10 okhoz kötve: `adat/hibaokok.tsv` és `adat/javitosor_ok.tsv`. A számláló: `python eszkozok/folt_szamlalo.py --ok <ok>`, a teljes adaton. Az előtte-érték a main fáján (bcd6aa0e), az utána-érték a fejen mérve. A `folt_kapu.py` és a `folt_kapu.py --futtat` is RENDBEN. Egyedi ok nincs.

| Ok | Lánc | Kötött sor | Előtte → utána | Állapot |
|---|---|---|---|---|
| BDB-KONYVFELOLDAS: az F46 javaslata a magyar szövegben | konverzió | 322 | 640 → 317 | nyitott |
| THAYER-FORRAS-OCR: OCR- és írásirány-hiba a digitális Thayerben | nyers | 3 | 323 → 321 | nyitott |
| THAYER-NEVALAK-ANGOL: angol szerzőnév (Aeschylus) | konverzió | 1 | 678 → 677 | nyitott |
| THAYER-ZAROJEL-SZETES: „( Bölcs 3:13 )”, „>;” | konverzió | 1 | 179 → 177 | nyitott |
| THAYER-SZORA: „for” → „szóra” | konverzió | 1 | 19 → 18 | nyitott |
| THAYER-IDEZOJEL-ANGOL: 'x' a „x” helyett | konverzió | 1 | 780 → 779 | nyitott |
| BDB-ROVIDITES-NYERS: „s.see” | konverzió | 1 | 1 → 0 | kész |
| BDB-ZAROJEL: páratlan zárójel (a régi F0.81-sor új kulcsa) | konverzió | 1 | 598 → 598 | nyitott |
| SECE-HEBER-BETUCSERE: egy betűben eltérő héber megfelelő | nyers | 1 | 797 → 796 | nyitott |
| KAROLI-SZOTARI-ALAK: ragot viselő tő | konverzió | 2 | 7 → 6 | nyitott |

A számláló korlátai a leírásban állnak: a THAYER-FORRAS-OCR a lemmaalakú fordított kifejezést (G1941) nem mindig látja; a KAROLI-SZOTARI-ALAK a hibás, de ragtalan igetőt („elveszessek” → „elvész”) nem látja. A nyitott okok javítása a D20 dolga (okonkénti számláló a 0-ig).

## Kiadott lapok

**Ez a PR kiadott lapot nem változtat.** A HAMART-001 a javító kiadásig (F292/D18) be van fagyasztva (`adat/lap_befagyasztas.tsv`, 33631ede; a szerkesztő: „felesleges nézni ennyi hibával és generálni is”). Az ISTENTISZT-001 már be volt fagyasztva (DT835).

A javító kiadáskor változó sorok a K37 előtti állapoton: `naplok/F241_D19_kiadott_lap_valtozasai.md`. Ez a HAMART-001 TUDOMANYOS 54 sora és KIZARASOK 3 sora okcsoportonként, régi → új; ebből 20 csak a generálás dátuma. A K37 ehhez hozzáadja az 5Móz 28:18 sorát és a rá épülő hét forrásmondatot (b970617a, a778bd92).

**`nyilt_mag/`:** a G07 a merge után, a main Actionben az új adatból újragenerálja (a kapu közben 9–12 fájlt jelzett: `kizarasok.tsv`, `visszhang_tanuk.tsv`, `kodkonyv.tsv`, `KIADAS.txt` stb.). Ha a nyílt magnak a javító kiadásig a main mai állapotán kell maradnia, azt a merge előtt kell eldönteni: ez a PR a G07-et nem tartja vissza.

## K37: az 5Móz 28:18 kikerül (DT-F241x; F286 H:457)

A szerkesztő: „kikerül”. Az adatváltozás:
- az `adat/jeloltek.tsv` 5Móz 28:18 sora elutasítva (ok: szövetségi rend; `scope=manual`), a 1Móz 3:17 → 5Móz 28:18 kapcsolat-jelölt elutasítva;
- az `adat/elofordulasok.tsv` és az `adat/kapcsolatok.tsv` sora kikerült (49 → 48 hely, 56 → 55 vers).

A `motivumok/HAMART-001.md` rá épülő mondatai, régi → új:
- Kivonat: „A motívum 49 helyen, 56 versben áll: 23 a Genezisben, 20 az Ószövetség többi könyvében … a törvény átkai közül azt az egyet, amely a föld termésére szól (5Móz 28:18); a próféták mondatait …” → „A motívum 48 helyen, 55 versben áll: 23 a Genezisben, 19 az Ószövetség többi könyvében … a próféták mondatait …”
- Kivonat: „Kizárt helyek például a törvény átok-kimondásai (5Móz 27:15-26), és …” → „… (5Móz 27:15-26), a szövetség átkai a föld termésére szóló átokkal együtt (5Móz 28:16-19), és …”
- 1. szakasz: „A 49 hely …” → „A 48 hely …”; „a föld termésére szóló törvényi átok, a zsoltárok romlás-mondata” → „a zsoltárok romlás-mondata”; a Tartományok bekezdéséből kimarad a „szövetség átkai közül (5Móz 28:16-19) csak az a vers áll a listán …” példa.
- H0779: „A törvény átok-formulái közül ezért csak az áll a listán, amely a föld termésére szól (5Móz 28:18).” → „A törvény átok-formulái ezért nem állnak a listán: a szövetség rendjében, a szövetség megszegésének büntetéseként hangzanak el, akkor is, ha az átok a föld termésére szól (5Móz 28:18).”
- Remez: kimarad „az átok és a föld a törvény átkai között (5Móz 28:18)”.
- Sod: „…, Lámek a föld átkaként nevezi meg (1Móz 5:29), és a törvény a föld termésére is kimondja (5Móz 28:18).” → „…, és Lámek a föld átkaként nevezi meg (1Móz 5:29).”
- Módszertan, a második ellenőrzés: kiegészül: „…; a szövetség átkai közül a föld termésére szóló 5Móz 28:18 később szintén kikerült, mert a szövetség rendjében kimondott átok a motívum határán kívül esik.”

Igazoló adat: `adat/motivumok.tsv` HAMART-001 `negativ_kriterium` („… és az sem, amely az átkot vagy a föld elvesztését a szövetség rendjében, a szövetség megszegésének büntetéseként mondja ki”); `adat/elofordulasok.tsv` (48 sor, 55 vers).

## Maradék (okonként, nem javítva)
- **H:457:** a K37-tel megoldva (DT-F241x): az 5Móz 28:18 kikerült; a hely eltűnt.
- **Látszólag eltűnt, de él:** #107 H:3172 (csak a dátum lépett 12.08 → 12.09; a szerkesztői átnézés dátuma továbbra is a kiadásé után van), #137 I:555 (a héber minta ma is szétesett: „פ עַל פ… שֵׁם נִקְרָא (sém nikrá)… mintájára, „valaki…”).
- **B18 héber irányhiba (DT445 felülírása, a szerkesztőé):** I:724, I:746, I:831 („י-ról ׳מַלְאַךָ”, „שְׁמִיעַל”), I:840, T:781, T:785, H:1748.
- **H:1200 (S1):** a SECE-sor a H2254 fő (A) glosszáját adja („zálogba venni”); a διαφθείρω-hoz a H2254B („elpusztítani”) illik. Javaslat: homonim alsorú Strongnál a Macula-pár szerinti alsor.
- **B17 pontcím jelentés nélkül** (H:1398, H:1489, H:1550, I:677).
- **B18 egyéb** (H:1400 „lent 4, fent”, H:1552 Káin/Kain, H:1776 csonka zárójel, I:709, I:735, I:817 „[…]” — a kiesett rokon nyelvi szó szándékos jele).
- **Sablon S2–S4:** H:182 (málé bevezetés nélkül), H:264, H:272, H:1700, H:2152, H:2609, H:3017, H:3170, H:3238, I:198, I:1409, T:841, T:861, T:1078, T:1305.
- **Próza/indoklás S2–S4:** H:429, H:464, H:579, H:695, H:906, H:937, H:2295, H:2674, H:2692, H:2667, H:3051, H:3113, H:3121, I:407, I:1364 ×2, T:580, T:583, T:599, T:904, T:1058, T:1172, T:1236.
- **T:584:** elvetve — nem hamis: a Zsolt 69:3-ban a מְצוֹלָה és a מַעֲמַקִּים is áll (TAHOT), a két sor más-más szavát írja le.
- **Efrém** latin címe (Clavis nem igazolt); a „Homiliae in Genesim 1.1” → 1.2 elsődleges forrás nélkül nem változott.

## Jóváhagyásra jelölt új mondatok (az integrátoré)

| Hol | Kulcs / forrás | Új mondat | Adatforrás |
|---|---|---|---|
| H:954 | `s4.bevezeto` | „A motívum helyeihez 10 héber szó és 5 görög szó tartozik: …” | `adat/elofordulasok.tsv` (strong mező); a ra, az álá és az ával csak tematikus helyek Strong-értéke |
| I:1050 | `s4.p14.kov(.rejtettel)` | „Aki a Károliban egy-egy szó kulcsszavaira együtt keres („hív” és „segítségül”, ill. „név”, „hív” és „segítségül”), a 49 találat 63%-a nem a motívumhoz tartozik, és a motívum 2 helyét nem találja meg; …” | `szotari_karoli.egyutt_talalat` × `Karoli_1908.tsv` |
| I:808 | `s4.p2.helyein.pont_nelkul` | „A szótár idézi a verset, de a motívum szavának jelentéspontja ebből nem azonosítható biztosan: 1Móz 4:26, 1Kir 18:24.” | `adat/bdb_vers_jelentes.tsv` H7121 |
| I:1423, T, H | `s9.usz.*.nulla` | „… a Vulgata egyiknél sem használja mindkét szövetségben mindenütt ugyanazt a latin szócsaládot.” | a 9. szakasz táblája: *invoc-* ÚSZ 4/4, ÓSZ 12/13 |
| I:1427 | `s9.usz` (HF48) | „… a 13 ellenőrzött latin versből 12-ben szintén ezt használja (2 vershez itt nincs ellenőrzött latin adat) …” | ugyanaz |
| H:3049, H:3054, H:3056 | `s9.tanu.mit.targyalt.egy` | „(Az értelmezett hely: Gal 3:13.)” | `adat/visszhang_tanuk.tsv` |
| HAMART-001 forrás | K37 | a fenti K37-szakasz hét mondata | `adat/motivumok.tsv` `negativ_kriterium`; `adat/elofordulasok.tsv` |

🤖 Generated with [Claude Code](https://claude.com/claude-code)
