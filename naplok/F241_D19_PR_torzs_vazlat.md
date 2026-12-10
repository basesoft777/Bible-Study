**A szerkesztő szava:** „reggelre legyen javitva a generátor és az oldalak” — a menet a DT1053 szerint „mondatfajtánként, nem észrevett hibánként” (D19). Ez a PR a gazda 7 (d5a6c3bc után: K36 HF76, HF95) és a gazda 8 okonkénti javítása a három próbalapon.

**Mért eredmény:** a 162 számolt F286-helyből (dontes=el, a 9 nem hamis S1 nélkül) a gyors próbán **@@ELO@@** él (`python3 eszkozok/f286_meres.py <lapok>`, az idézet a lap látható szövegében); az idézetmérő 13 javított helyet élőnek lát, mert az idézett szó a helyes mondatban is áll (H:939, H:964, 965, 967, 968, 969, 970, 972, H:2773, H:2776, H:2938, I:1050, T:853 héber része). A 185-ös számból a régi mérce (F267-lista) 23 helye külön: `lapgen_helyszam.py`. A gyors próba BUKÁS-száma T/H/I 3/6/7, változatlan a gazda 7 végéhez képest (nem ebből az ágból jön).

@@KAPU@@

## Okcsoportok (eltűnt F286-helyek; régi → új; igazoló tábla)

### (K36) HF76, HF95 (gazda 7: 4d26810a, b08ac49f) és HF56 (7da8347c)
- HF76 H:1788, HF95 H:2190/H:2199/H:2207: a gazda 7 átadója szerint.
- **HF56 (H:1147):** a G5356 φθορά Thayer-bekezdése két pontra vágva (`bont.SZAMFEJ_KIVETEL`, a „cf. Schott ad loc.” utáni „2. in the N. T.” fej). Régi: az 1. pont alatt a 2. pont szövege is („… vö. Schott a helynél. 2. az Újszövetségben erkölcsi értelemben romlottság …”). Új: külön „2. — az Újszövetségben erkölcsi értelemben romlottság, azaz erkölcsi hanyatlás” pont; a 2Pét 1:4, 2:12, 2:19 a 2. pontba (`adat/thayer_vers_jelentes.tsv`). Igazolás: `konkordancia/Thayer_teljes.tsv` G5356 („2. in the N. T. in an ethical sense”).

### (1) BDB-hivatkozás — az F46 könyvfeloldási javaslatai (3aaaee4e) — 6 hely: H:1335, H:1480, H:1804 ×4
Ok: az F46 (`naplok/BDB_KONYVFELOLDAS_csere.tsv`) csak a „csere” sorokat javította; a „kezi” és döntés nélküli sorok hibás hivatkozása a fordításba ment. `eszkozok/bdb_jelolt/f46_hu_javit.py` → `adat/szotar_hu_javitas.tsv` (B78): 319 gépi sor (egyetlen javasolt hely; a TAHOT szerint a Strong ott áll ±1 vers, a forrás helyén nem) + 3 kézi sor.
- H0056: „kapuk 1Sám 3:26; föld 1Sám 24:4” → „kapuk Ézs 3:26; föld Ézs 24:4” (TAHOT: H0056 Ézs 3:27 Károli / 24:4)
- H0779: „1Sám 26:29” → „1Sám 26:19” (TAHOT: H0779 csak az 1Sám 26:19-ben)
- H7843: „Péld 57:1; Péld 58:1; Péld 59:1” → „Zsolt 57:1; Zsolt 58:1; Zsolt 59:1” (F46 napló 4771/4782/4793, Macula)
- H7843: „Ézs 36:10 (a versben kétszer) = 18:25” → „… = 2Kir 18:25” (TAHOT: H7843 2Kir 18:25)
- a többi 315 sor ugyanígy (a táblában `tetel = F241-D19-BDBHIV`, az `indok` a napló pozíciójával).

### (2) Generátor-mondatok (2d027171) — 27 hely
- **K10, a szó helyeinek száma a TAHOT szerint** (`szamitas/szocikkek.szo_soron/szo_helyei`, áttekintő tábla és 4.9): HAMART „Helyek a motívumban”: ával 2→3, adámá 10→15, árar 4→6, chattát 1→2, chámász 12→13, iccávón 2→3, ra 1→5, sáchat 7→8 (TAHOT_kivonat.tsv × elofordulasok.tsv). H:964–972 (7), H:2140.
- `s4.bevezeto` (H:954): „A motívumot 10 héber szó és 5 görög szó hordozza: …” → „A motívum helyeihez 10 héber szó és 5 görög szó tartozik: …” (a ra, álá, ával csak tematikus helyek Strong-értéke; a 3. szakasz szerint nem lexéma). **Új mondat, jóváhagyásra.**
- `e2.jelentes/e2.ubs.tokenenkent.szo` (I:184–199, 16): „H7121: segítségül hívni · Qal 2.c; H8034: —” → „לִקְרֹ֖א (likró): segítségül hívni · Qal 2.c; בְּשֵׁ֥ם (besém): —” (a Kulcsszó oszlop alakja).
- `s4.p14.kov(.rejtettel)` (I:1050): „Aki a Károliban a „hív” vagy a „segítségül” vagy a „név” szóra keres, a 49 találat …” → „Aki a Károliban egy-egy szó kulcsszavaira együtt keres („hív” és „segítségül”, ill. „név”, „hív” és „segítségül”), a 49 találat 63%-a …, és a motívum 2 helyét nem találja meg” (a találat az együtt kereső olvasóé: `szotari_karoli.egyutt_talalat`). **Új mondat, jóváhagyásra.**

### (3) Hamis próza és adat (76c9e691) — 9 hely: H:675, H:939, H:662, H:3077, I:1071, I:1450, I:1454
- H:675: „(182 eset, 1654 vers)” → „(176 eset, 1654 vers)” (a tábla látható sorai; `md/kizart`).
- H:939: „A hely a szomszédos vers, a Róm 8:21 folytatása” → „… a Róm 8:21 előzménye” (Károli Róm 8:20–21); az ok címkéje „egy bent lévő hely folytatása” → „egy bent lévő hely szomszédos verse” (4 sor; `elutasitasi_okok.tsv` 123, névtábla, kódkönyv).
- H:662: „A test enyészete vagy romlandósága, nem a föld romlása” → „A test enyészete vagy más romlás (moly rágása, az elme megromlása), nem a föld romlása” (jeloltek.tsv Luk 12:33 indoklása).
- H:3077: „Ezékielnél … három tárggyal áll: …” → „… négy tárggyal áll: …, és Tírus királyának belseje, amely kereskedése bősége miatt telt meg erőszakkal (Ez 28:16).” (elofordulasok.tsv Ez 28:16; Károli Ez 28:16)
- I:1071: „A szótár tagolása így ugyanazt a határt rajzolja meg, amelyet a motívum …” → „… hasonló határt rajzol meg …, de nem ugyanott: az Úr nevét hívó 1Kir 18:24-et is a hamis istenekhez sorolja, a motívum pedig a Baál nevével álló 1Kir 18:25-26-ot ellenpontként, kimondott kivételként benne tartja.” (bdb_vers_jelentes.tsv H8034; elofordulasok.tsv)
- I:1450: „A motívumhoz az a hely tartozik, ahol a név után az Úr neve áll.” → „…; kimondott kivételként, ellenpontként a Baál nevével álló 1Kir 18:25-26 is benne maradt.”
- I:1454: „a többi erős kapcsolat a Genezis helyeit és az 1Móz 4:26-ot köti a későbbi helyekhez” → „a többi erős kapcsolat a Genezis helyeit köti egymáshoz, az 1Móz 4:26-ot a későbbi helyekhez (Sof 3:9, Jóel 2:32, 2Móz 33:19), a 2Móz 33:19-et pedig a 34:5-höz” (kapcsolatok.tsv, magas).

### (4) Thayer- és SECE-forráshibák (8e42e115) — 10 hely: H:1069, H:1094 ×2, H:1119, H:1144, H:1148, H:1216, I:549, I:563, T:679
- `{b}` félversjel: „1Kor 3:17{b}” → „1Kor 3:17b” (`bemenet/kartya._TAKARITAS`).
- G2671: „Verfiuchung,Verwünschung” → „Verfluchung, Verwünschung”; „főként כְּלָלָה megfelelője” → „főként a קְלָלָה megfelelője” (Macula: κατάρα 23× H7045).
- G5356: „Aeschylus” → „Aiszkhülosz”; G1944: „(Bölcs 3:12 ( Bölcs 3:13 ); Bölcs 14:8>;” → „(Bölcs 3:12–13; 14:8;”; G1941: „a קָרָא szóra;” → „a קָרָא fordítására használja;”, „יְהוָה בְּשֵׁם קָרָא” → „קָרָא בְּשֵׁם יְהוָה”; G0012: „Innen: 'a mélység' tengere:” → „Innen a tengerről mint „mélységről”:”.
- SECE G2671: „עָלָה | álá | H5927 | felmenni: emelkedni” → „אָלָה | álá | H0423 | …” (Macula: κατάρα → H5927 0×, H0423 2×).

### (5) Cellakezdés, egyes szám, belső szavak (694eca8e) — kb. 22 hely
- „(e) szó szerint visszatér …” → „(e) Szó szerint visszatér …” (`munkaszo._utana_nagybetu`; H:2930–2955); a 7. szakasz Funkció-cellája nagybetűvel (H:2763, H:2779–2791); „„megtelt erőszakkal” szópár …” → „A „megtelt erőszakkal” szópár …” (H:2773, H:2776).
- „(Az értelmezett helyek: Gal 3:13.)” → „(Az értelmezett hely: Gal 3:13.)” (`s9.tanu.mit.targyalt.egy`; H:3049, H:3054, H:3056). **Új sablonsor.**
- „Áthorgonyozva a Róm 10:14-ről.” → a proveniencia-toldásba (I:1366, I:1367).
- `kiadasok.tsv`: „Az arany lap első kiadása” → „A lap első, mintalapként készült kiadása”; „a CS3 generátor-kör javításaival” → „a generátor egy javítókörének javításaival”; „az LXX-híd …” → „a Septuaginta-összevetés …”; „az olvasói kapu 0 BUKÁS-sal … zárult” → „az olvasói szöveg gépi ellenőrzése hibát … nem talált” (H:3179, H:3180, I:1543).

### (6) Latin műcím a `visszhang_tanuk.tsv` egészén (4b653971)
„On Noah and the Ark 22.80” → „De Noe 22.80” (CPL 126); „Commentary on Galatians” → „Commentarii in epistulam Pauli apostoli ad Galatas” (CPL 591); „Homily on Romans 14” → „In epistula ad Romanos commentarius, 14. homília” (CPG 4427); „Commentary on the Epistle to the Romans (Book 8)” → „Commentarii in epistulam ad Romanos (8. könyv)” (CPG 1457). URL a proveniencia-toldásban. Efrém „Commentary on Genesis 5.2.2” marad (Clavis-szám nem igazolt).

### (8) BDB szövegtanú-jelek, ketív/keré; sablonmondatok (1fef010d) — kb. 12 hely
- „(ᵑ6 ᵐ5 Jerome De Ri)” → „(Pesitta Septuaginta Jerome De Ri)”; ᵐ5/ᵑ6/ᵑ7/ᵑ9/ᵑ0 → Septuaginta/Pesitta/Targum/Vulgata/maszoréta szöveg; „Kt, Qr” → „ketív, keré” (H:1480, H:1573, H:1804, I:831); „Jastr s.see” → „Jastr a címszónál”.
- I:808: „A szótár idézi, de a jelentéspont nem azonosítható: 1Móz 4:26, 1Kir 18:24.” → „A szótár idézi a verset, de a motívum szavának jelentéspontja ebből nem azonosítható biztosan: …” **Új mondat, jóváhagyásra.**
- I:1423: „a Vulgata egyiknél sem használja mindkét szövetségben ugyanazt a latin szócsaládot” → „… mindkét szövetségben mindenütt ugyanazt …” (a tábla: invoc- ÚSZ 4/4, ÓSZ 12/13). **Új mondat, jóváhagyásra.**
- I:1427: „… a 13 ellenőrzött latin versből 12-ben (…)” → „… 12-ben szintén ezt használja (…)”.
- T:171: „38 biztosabban” → „38 biztosan”; H:2732: „többsége közepes bizonyosságú” → „többsége kevésbé biztos”; H:1944: „a SECE szólista” → „a Strong-féle bővített szólista”.

### (9) Próza S2–S4 (f562a198)
H:21 „Kizárt hely például” → „Kizárt helyek például”; H:466 „senki sincs kivétel” → „senki sem kivétel”; H:912 „nem a 1Móz 6:11-13” → „nem az 1Móz 6:11-13” (7 sor); I:420 „az Ő nevét” → „az ő nevét”; T:1127 „a LXX szerinti” → „a Septuaginta szerinti”; H:3050 „Lámekh” → „Lámek”.

@@OREDET@@

## Maradék (okonként, nem javítva)
- **H:457 (S1, igazolt hamis):** a negatív kritérium kizárja a szövetségi átkot, az adat felveszi az 5Móz 28:18-at — a szerkesztőé (DT938), az integrátor reggel elé viszi; a hely él.
- **B18 héber irányhiba (DT445 felülírása, a szerkesztőé):** I:724, I:746, I:831 („י-ról ׳מַלְאַךָ”, „שְׁמִיעַל”), I:840, T:781, T:785, H:1748.
- **H:1200 (S1):** a SECE-sor a H2254 fő (A) glosszáját adja („zálogba venni”); a διαφθείρω-hoz a H2254B („elpusztítani”) illik. Javaslat: homonim alsorú Strongnál a Macula-pár szerinti alsor.
- **B17 pontcím jelentés nélkül** (H:1398, H:1489, H:1550, I:677).
- **B18 egyéb** (H:1400 „lent 4, fent”, H:1552 Káin/Kain, H:1776 csonka zárójel, I:709, I:735, I:817 „[…]” — a kiesett rokon nyelvi szó szándékos jele).
- **Sablon S2–S4:** H:182 (málé bevezetés nélkül), H:264, H:272, H:1700, H:2152, H:2609, H:3017, H:3170, H:3238, I:198, I:1409, T:841, T:861, T:1078, T:1305.
- **Próza/indoklás S2–S4:** H:429, H:464, H:579, H:695, H:906, H:937, H:2295, H:2674, H:2692, H:2667, H:3051, H:3113, H:3121, I:407, I:1364 ×2, T:580, T:583, T:599, T:904, T:1058, T:1172, T:1236.
- **T:584:** elvetve — nem hamis: a Zsolt 69:3-ban a מְצוֹלָה és a מַעֲמַקִּים is áll (TAHOT), a két sor más-más szavát írja le.
- **Efrém** latin címe (Clavis nem igazolt); a „Homiliae in Genesim 1.1” → 1.2 elsődleges forrás nélkül nem változott.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
