# Állítás-ítélet — KÜLSŐ VÉLEMÉNY (DeepSeek, magyar nyelvi próba)

modell=deepseek-v4-pro · alagens=deepseek-official/deepseek-flash · ts=2026-12-16T19:50+01:00

Az ítéletek a hét kérdésre (Ki? · Mit? · Sorrend? · Hány? · Kvantor? · Csoport? · Másik hely?) adott válaszokból következnek. Bizonyíték- és lekérdezés-típusok: versszöveg (Károli + Strong), adatsor (szótári besorolás / funkció-mező a lapon), lekérdezés (`eszkozok/lekerdez.py`).

---

### 1. HAMART-001 K83 — igazolt

Állítás: „Az asszonynak szóló ítéletben áll először a fájdalom szava (iccávón); a szó csak háromszor fordul elő, mindháromszor ebben a láncban (1Móz 3:16, 3:17, 5:29).”

Ki? igen (az Úr Isten szól az asszonyhoz, 1Móz 3:16) · Mit? igen (iccávón = H6093 a versben) · Sorrend? igen · Hány? igen (lekérdezés: pontosan 3 vers) · Kvantor? igen („először” + „csak háromszor” + „mindháromszor” — a scan alátámasztja) · Csoport? — · Másik hely? igen (a lap funkció-mezője: „a szó mindhárom előfordulása a láncban áll”)

Bizonyíték: lekérdezés — `scan H6093` → n=3, 1Móz 3:16, 1Móz 3:17, 1Móz 5:29 (`scope=TAHOT-teljes | forras=TAHOT_kivonat.tsv | strong=H6093 | n=3 | ts=2026-12-16T18:45Z`); versszöveg — 1Móz 3:16 (iccávón H6093).

Indok: a fájdalom szava (iccávón H6093) a TAHOT-teljes körben pontosan háromszor áll, és mindhárom hely a láncban van (3:16, 3:17, 5:29), a 3:16 a legkorábbi. A mondat pontos.

---

### 2. HAMART-001 K63 — nem eldönthető

Állítás: „A szókeresés a lánc héber és görög szavainak minden előfordulását kereste a teljes Ó- és Újszövetségben, és három nem lánc-szóét is; 1 392 versben talált ilyen szót.”

Ki? — · Mit? — · Sorrend? — · Hány? nem eldönthető (az „1 392 vers” a folyamat összesített száma) · Kvantor? nem eldönthető („minden előfordulását” — kizárólagos/egyetemes állítás igehely nélkül) · Csoport? — · Másik hely? —

Bizonyíték: adatsor — igehely nélküli módszertani mondat; a lap Gépi jelzése: „szám; a viszonyítási alap a mondatból nem állapítható meg (a motívum adata: 49 hely, 56 vers)”.

Indok: az „1 392 vers” és a „minden előfordulását” a kutatási folyamat száma/állítása, amelyet a lap adatából és a lekérdezőből nem tudok igazolni vagy cáfolni. A motívum saját mutatója (49 hely, 56 vers) ettől eltérő — a végső lista —, így a két szám nem ugyanazt méri.

---

### 3. ISTENTISZT-001 K55 — igazolt

Állítás: „A próféta ígérete szerint „mindaz, a ki az Úrnak nevét hívja segítségül, megmenekül”; a héber számozás szerint Jóel 3:5; a vers görög fordítását idézi az Újszövetség (ApCsel 2:21, Róm 10:13).”

Ki? igen (Jóel próféta szava) · Mit? igen (kárá H7121 + sém H8034 + יהוה H3068; málat H4422 „megmenekül”) · Sorrend? igen · Hány? igen (két ÚSZ-idézet) · Kvantor? igen („mindaz” = kól H3605) · Csoport? — · Másik hely? igen (a lap 91. és 107. sora ugyanezt mondja; Róm 10:13 Károli-KH: Jóel 2:32)

Bizonyíték: lekérdezés — `karoli ApCsel 2:21` és `karoli Róm 10:13` (mindkettő a Jóel-mondatot idézi); versszöveg — Jóel 2:32.

Indok: az ApCsel 2:21 („mindaz, a ki az Úrnak nevét segítségül hívja, megtartatik”) és a Róm 10:13 szó szerint a Jóel 2:32 mondata; a Károli-KH is Jóel 2:32-re mutat. A „héber számozás Jóel 3:5” a Jóel 2:28–3:21 MT-eltolásából adódik (a lap ezt rögzíti).

---

### 4. HAMART-001 K45 — igazolt

Állítás: „A későbbi könyvekben a lánc szavai szó szerint visszatérnek: az átok és a föld (5Móz 28:18), a tövis és bogáncs (1Móz 3:18) Izrael oltárain (Hós 10:8), a föld színéről való eltörlés Sofóniásnál (Sof 1:2-3).”

Ki? igen · Mit? igen (árar H0779 + adámá H0127 az 5Móz 28:18-ban; kóc H6975 + dardar H1863 az 1Móz 3:18-ban és a Hós 10:8-ban; páne H6440 + adámá H0127 a Sof 1:2-3-ban) · Sorrend? igen · Hány? igen (4 vers, mind felsorolva) · Kvantor? — · Csoport? — · Másik hely? igen (a lap K5-öse ugyanezt mondja)

Bizonyíték: versszöveg — 5Móz 28:18, 1Móz 3:18, Hós 10:8, Sof 1:2-3 (Strong-adat a lapon).

Indok: mind a négy versben a megnevezett lánc-szavak állnak; a „szó szerint visszatérnek” a tövis/bogáncs (kóc/dardar) és az átok/föld szavakra pontos.

---

### 5. HAMART-001 K137 — igazolt

Állítás: „Ábrám elhívásában a lánc megfordul: „a ki téged átkoz, megátkozom azt: és megáldatnak te benned a föld minden nemzetségei.” Az átok szava az áldás keretében áll, a föld nemzetségei áldást kapnak.”

Ki? igen (Isten szól Ábrámhoz) · Mit? igen (árar H0779 „megátkozom”; adámá H0127 „föld”; bárach H1288 „megáldatnak”) · Sorrend? igen (az idézet a vers szövege) · Hány? — · Kvantor? igen („minden nemzetségei” = kól H3605 + mispáchá H4940) · Csoport? — · Másik hely? igen (a lap funkció-mezője: 🔄 megfordítás)

Bizonyíték: versszöveg — 1Móz 12:3 (Károli + Strong).

Indok: a mondat híven idézi az 1Móz 12:3-at; az értelmezés (a lánc megfordul: átok az áldás keretében, a föld nemzetségei áldást kapnak) a versből következik, és a lap funkció-mezője ugyanezt mondja.

---

### 6. HAMART-001 K106 — igazolt

Állítás: „A zsoltáros Istent a szövetségre emlékezteti, „mert telve vannak e földnek rejtekhelyei zsaroló tanyákkal.” A héberben itt is az erőszak és a megtelés igéje áll.”

Ki? igen (a zsoltáros szól Istenhez) · Mit? igen (málé H4390 „megtelés” + chámász H2555 „erőszak”; berít H1285 „szövetség”) · Sorrend? igen · Hány? — · Kvantor? — · Csoport? — · Másik hely? igen (a lap funkció-mezője: 🙏 panasz)

Bizonyíték: versszöveg — Zsolt 74:20 (Károli + Strong).

Indok: a Zsolt 74:20-ban a megtelés (málé) és az erőszak (chámász) együtt áll, a szövetség (berít) mellett; a mondat pontosan ezt mondja.

---

### 7. ISTENTISZT-001 K49 — igazolt

Állítás: „A Zsolt 116:17 görög szövegében (görög számozás: Zsolt 115:8) csak a vers első fele, a hálaáldozat mondata áll; a segítségül hívás mondata hiányzik, a 116:13-nak megfelelő görög versben viszont megvan.”

Ki? — (szövegkritikai állítás) · Mit? igen (LXX 115:8 = θύσω θυσίαν αἰνέσεως, nincs ἐπικαλέω; LXX 115:4 = ἐπικαλέσομαι G1941 + ὄνομα G3686) · Sorrend? igen · Hány? — · Kvantor? — · Csoport? — · Másik hely? igen (a lap 63., 87., 91. sora az LXX-ről, nem mond ellent)

Bizonyíték: lekérdezés — `lxx-hid Zsolt 116:17` (LXX Ps 115:8, 4 görög szó, nincs G1941) és `lxx-hid Zsolt 116:13` (LXX Ps 115:4, 8 görög szó, van G1941+G3686).

Indok: a LXX_OS szerint a Zsolt 116:17 görög megfelelője (LXX 115:8) csak a hálaáldozat-mondatot hordozza, a segítségül hívás igéje (ἐπικαλέω) hiányzik; a 116:13-nak megfelelő LXX 115:4-ben viszont ott az ἐπικαλέσομαι + ὄνομα. A mondat pontos.

---

### 8. HAMART-001 K64 — nem eldönthető

Állítás: „A második a Károli-fordítás szavait kereste (átok, átkoz, átkozott, romlás, megront, erőszak, tövis és rokonaik) a teljes magyar szövegben: 412 versben.”

Ki? — · Mit? — · Sorrend? — · Hány? nem eldönthető (a „412 vers” a folyamat száma) · Kvantor? — · Csoport? — · Másik hely? —

Bizonyíték: adatsor — igehely nélküli módszertani mondat; a lap Gépi jelzése: „szám; a viszonyítási alap a mondatból nem állapítható meg”.

Indok: a „412 vers” a Károli-szavas keresés nyers találatszáma, amelyet a lap adatából és a lekérdezőből nem tudok igazolni vagy cáfolni.

---

### 9. HAMART-001 K24 — igazolt

Állítás: „A romlás igéjénél (sáchat) a szótár két jelentést különít el: a termés vagy a föld tönkretételét (Mal 3:11) és az erkölcsi megrontást (az ember útja, 1Móz 6:12; Zsolt 14:1, 53:2).”

Ki? — (szótári állítás) · Mit? igen (sáchat H7843 a Mal 3:11-ben a föld termésére, a 6:12-ben és a zsoltárokban az erkölcsi megrontásra) · Sorrend? — · Hány? igen (két jelentés, a példák megvannak) · Kvantor? — · Csoport? — · Másik hely? — (a lap szótári besorolásai nem mondanak ellent)

Bizonyíték: versszöveg — Mal 3:11, 1Móz 6:12, Zsolt 14:1, 53:2 (sáchat H7843 mindegyikben).

Indok: a romlás igéje (sáchat) a Mal 3:11-ben a föld termésére, a 6:12-ben és a zsoltárokban az erkölcsi megrontásra szól; a két jelentés-megkülönböztetés a versekből alátámasztható (a „szótár” hozzárendelés a BDB, a lap saját adata).

---

### 10. ISTENTISZT-001 K31 — igazolt

Állítás: „Az Újszövetség egyik helyén a név után Jézus Krisztus neve áll (1Kor 1:2); hogy a Róm 10:13 „Ura” is őt jelenti-e, az a vitatott pontok kérdése.”

Ki? igen (Pál) · Mit? igen (1Kor 1:2: κύριος G2962 + Ἰησοῦς G2424 + Χριστός G5547) · Sorrend? igen · Hány? — · Kvantor? — · Csoport? — · Másik hely? igen (a lap 107. sora pontosan ezt a vitát tárgyalja)

Bizonyíték: versszöveg — 1Kor 1:2 (Strong); a lap 107. sora.

Indok: az 1Kor 1:2-ben a név után Jézus Krisztus neve áll; a Róm 10:13 „Ura” kérdését a mondat maga is nyitva hagyja (vitatott pont), így a mondat pontosan, saját bizonytalanságát kimondva fogalmaz.

---

### 11. HAMART-001 K7 — hamis

Állítás: „Ahol az erőszak szava a hallás igéjével áll egy versben, a hallás igéje háromféleképpen állhat mellette: maga az erőszak hallatszik (Jer 6:7), az erőszakról szóló hír hallatszik (Jer 51:46), vagy a miatta kiáltó szó nem talál meghallgatásra (Hab 1:2).”

Ki? — · Mit? igen (chámász H2555 + sáma H8085 a három versben) · Sorrend? igen · Hány? nem (a kollokáció nem 3, hanem 4 vers) · Kvantor? nem („háromféleképpen” kimerítő felsorolásként hat; a negyedik eset kimarad) · Csoport? — · Másik hely? — (a lap K33-asa az Ézs 60:18-at a motívum helyei közt sorolja)

Bizonyíték: lekérdezés — `kollokacio H2555 H8085` → n=4: Hab 1:2, Jer 6:7, Jer 51:46, Ézs 60:18 (`scope=TAHOT-teljes+TAGNT-teljes | forras=TAGNT_kivonat.tsv+TAHOT_kivonat.tsv | strong=H2555+H8085 | n=4 | ts=2026-12-16T18:45Z`); `karoli Ézs 60:18`.

Indok: a három idézett vers besorolása helyes, de a felsorolás hiányos: az Ézs 60:18-ban is egy versben áll az erőszak (chámász) és a hallás igéje (sáma), méghozzá negyedik, tagadott módon („Nem hallatik többé erőszaktétel földeden”). Így a „háromféleképpen” nem fedi a teljes kört.

---

### 12. ISTENTISZT-001 K46 — nem eldönthető

Állítás: „Így lett a 22 helyből 20.”

Ki? — · Mit? — · Sorrend? — · Hány? nem eldönthető (a köztes „22” és a kivont „2” hely nem felsorolt) · Kvantor? — · Csoport? — · Másik hely? — (a lap Gépi jelzése szerint a darabszám a felsorolással egyeztetendő)

Bizonyíték: adatsor — a lap Gépi jelzése: „szám + részhalmaz („22 helyből 20”)”; a motívum adata: 20 hely, 20 vers.

Indok: a végső „20 hely” egyezik a motívum saját adatával (20 hely, 20 vers), de a köztes „22” és a kivont két hely neve nincs megadva, így a szám a mondatból nem rekonstruálható teljesen.

---

### 13. ISTENTISZT-001 K23 — igazolt

Állítás: „A motívumhoz az a hely tartozik, ahol a név után az Úr neve áll; kimondott kivételként, ellenpontként a Baál nevével álló 1Kir 18:25-26 is benne maradt.”

Ki? — (szabály-mondat) · Mit? igen · Sorrend? — · Hány? — · Kvantor? — · Csoport? — · Másik hely? igen (a lap 87. sora ugyanezt a határ-szabályt mondja)

Bizonyíték: adatsor — a lap 87. sora (a motívum határának leírása).

Indok: a mondat a motívum saját határ-szabályát mondja (a név után az Úr neve; a Baál-kivétel benne marad), amit a lap több helyen is megerősít; a szabály és a kivétel egyaránt rögzített.

---

### 14. ISTENTISZT-001 K15 — igazolt

Állítás: „A szótár tagolása hasonló határt rajzol, mint a motívum, de nem ugyanott: az 1Kir 18:24-et is a hamis istenekhez sorolja, a motívum pedig a Baál nevével álló 1Kir 18:25-26-ot ellenpontként benne tartja.”

Ki? — (szótár vs motívum összevetés) · Mit? igen (1Kir 18:24: kárá H7121 + sém H8034 + elóhím H0430; 1Kir 18:25-26: kárá + sém + baal H1168) · Sorrend? — · Hány? — · Kvantor? — · Csoport? — · Másik hely? igen (a lap szótári besorolása: BDB H7121, 2.c — az 1Kir 18:25 kimarad e kódból)

Bizonyíték: versszöveg + adatsor — 1Kir 18:24, 18:25-26; a BDB H7121, 2.c szótári besorolás sora.

Indok: a mondat pontosan adja vissza a szótár (BDB) és a motívum határeltérését: az 1Kir 18:24-ben a „ti istenteknek neve” áll, a 18:25-26-ban a Baál neve (a motívum kivételként tartja benne). A szótári besorolás (a motívum helyei közül az 1Kir 18:25 kimarad a BDB 2.c kódból) ezt alátámasztja.

---

### 15. ISTENTISZT-001 K77 — igazolt

Állítás: „Az Úr azt ígéri Mózesnek, hogy dicsősége elvonul előtte, és „kiáltom előtted az Úr nevét”. A héber szerkezet ugyanaz, mint a segítségül hívás formulájában; a magyar fordítás itt kiáltásként adja vissza.”

Ki? igen (az Úr szól Mózeshez) · Mit? igen (kárá H7121 + sém H8034 + יהוה H3068) · Sorrend? igen (kárá → sém → יהוה) · Hány? — · Kvantor? — · Csoport? — · Másik hely? igen (a lap funkció-mezője: 📣 kiáltás)

Bizonyíték: versszöveg — 2Móz 33:19 (Károli + Strong).

Indok: a 2Móz 33:19-ben a hívás igéje (kárá), a név (sém) és utána az Úr neve (יהוה) áll — a formula szerkezete; a Károli „kiáltom” alakja pedig a kiáltás-olvasatot adja. A mondat pontos.

---

### 16. HAMART-001 K108 — igazolt

Állítás: „Sofóniás az özönvíz ítéletének szavaival kezdődik: „mindent elvesztek e föld színéről”, „Elvesztek embert és barmot; elvesztem az ég madarait”. A próféta az 1Móz 6:7 felsorolását és a föld színéről való eltörlés fordulatát mondja ki, és a 3. vers végén megismétli: „az embert is kiirtom a föld színéről”.”

Ki? igen (Sofóniás próféta) · Mit? igen (Sof 1:2-3: szúf H5486 „elveszt”, páne H6440 „szín”, adámá H0127 „föld”; 1Móz 6:7: máchá H4229 „eltöröl”) · Sorrend? igen · Hány? igen (a felsorolás egyezik az 1Móz 6:7-tel, a Sof kiegészíti a tenger halait) · Kvantor? igen („mindent” = kól H3605) · Csoport? — · Másik hely? igen (a lap funkció-mezője: 🌍 egyetemes ítélet)

Bizonyíték: versszöveg — Sof 1:2-3 és 1Móz 6:7 (`karoli 1Móz 6:7`).

Indok: az 1Móz 6:7 felsorolása (ember, barom, csúszó-mászó, ég madarai) és a Sof 1:2-3 felsorolása (ember, barom, ég madarai, tenger halai) egybevág; a „föld színéről való eltörlés” fordulat (páne + adámá) mindkettőben áll. A mondat pontos.

---

### 17. HAMART-001 K50 — igazolt

Állítás: „A Galata-levél az 5Móz 21:23 átok-mondatát idézi, és az áldás-mondatban az 1Móz 12:3 ígéretét veszi fel (Gal 3:13-14).”

Ki? igen (Pál) · Mit? igen (5Móz 21:23: kelálá H7045 „átok”, tálá H8518 „fán függ”; Gal 3:13: ἐπικατάρατος G1944 „átkozott”, κρεμάω G2910 „fán függ”; 1Móz 12:3: bárach H1288 + adámá H0127) · Sorrend? igen · Hány? — · Kvantor? igen („Átkozott minden, a ki fán függ” = πᾶς G3956) · Csoport? — · Másik hely? igen (a lap K117, K81 is a Gal 3:13-14-ről szól)

Bizonyíték: versszöveg — 5Móz 21:23, 1Móz 12:3, Gal 3:13-14.

Indok: a Gal 3:13 idézi az 5Móz 21:23-at („Átkozott minden, a ki fán függ” = ἐπικατάρατος πᾶς ὁ κρεμάμενος ἐπὶ ξύλου), a Gal 3:14 pedig az Ábrahám-áldást (1Móz 12:3). A mondat pontos.

---

### 18. HAMART-001 K65 — nem eldönthető

Állítás: „A harmadik a szótárak által a lánc szavainál idézett helyeket vetette össze a listával: 1 073 verset.”

Ki? — · Mit? — · Sorrend? — · Hány? nem eldönthető (a „1 073 vers” a folyamat száma) · Kvantor? — · Csoport? — · Másik hely? —

Bizonyíték: adatsor — igehely nélküli módszertani mondat; a lap Gépi jelzése: „szám; a viszonyítási alap a mondatból nem állapítható meg”.

Indok: az „1 073 vers” a szótári idézet-összevetés nyers találatszáma, amelyet a lap adatából és a lekérdezőből nem tudok igazolni vagy cáfolni.

---

### 19. HAMART-001 K68 — nem eldönthető

Állítás: „Hat hely a lánc szavai nélkül, tematikusan áll a listán, ezeket a lexikai keresés értelemszerűen nem látja.”

Ki? — · Mit? — · Sorrend? — · Hány? nem eldönthető (a „hat hely” nincs felsorolva) · Kvantor? — · Csoport? — · Másik hely? —

Bizonyíték: adatsor — igehely nélküli módszertani mondat; a lap Gépi jelzése: „szám; a viszonyítási alap a mondatból nem állapítható meg”.

Indok: a „hat hely” tematikus (lánc-szó nélküli) hely számát a mondat nem sorolja fel, így a lap adatából közvetlenül nem igazolható.

---

### 20. ISTENTISZT-001 K56 — igazolt

Állítás: „Az Úr felhőben leszáll, „és ott álla ő vele, és nevén kiáltá az Urat”. Ez a 2Móz 33:19-ben ígért jelenet; a magyar fordítás itt is kiáltásként adja vissza, és a vers nem mondja meg, ki áll ott és ki a kiáltó.”

Ki? igen (a vers a kiáltó alanyát nem nevezi meg — a mondat ezt helyesen mondja) · Mit? igen (kárá H7121 + sém H8034 + יהוה H3068) · Sorrend? igen · Hány? — · Kvantor? — · Csoport? — · Másik hely? igen (a lap funkció-mezője: 📣 kiáltás)

Bizonyíték: versszöveg — 2Móz 34:5 (Károli + Strong).

Indok: a 2Móz 34:5-ben „Az Úr pedig leszálla... és nevén kiáltá az Urat” — a kárá+sém+יהוה szerkezet a 33:19-hez hasonló; a vers valóban nem nevezi meg a kiáltó alanyát. A mondat pontos, a bizonytalanságot maga jelzi.

---

### 21. ISTENTISZT-001 K11 — igazolt

Állítás: „A motívum a két jelentést nem a szótár szerint választja szét, hanem a szerkezet szerint: a 2Móz 33:19-ben és a 34:5-ben is a hívás igéje, a név és utána az Úr neve áll.”

Ki? — · Mit? igen (2Móz 33:19 és 34:5: kárá H7121 + sém H8034 + יהוה H3068) · Sorrend? igen (kárá → sém → יהוה mindkettőben) · Hány? igen (2 vers, mindkettő felsorolva) · Kvantor? — · Csoport? — · Másik hely? igen (a lap több helyen ugyanezt a szerkezet-elvet mondja)

Bizonyíték: versszöveg — 2Móz 33:19, 2Móz 34:5 (Strong).

Indok: mindkét versben a hívás igéje (kárá), a név (sém) és utána az Úr neve (יהוה) áll; a szerkezet-alapú szétválasztás elve a lap saját módszertani állítása, a versek alátámasztják.

---

### 22. ISTENTISZT-001 K63 — igazolt

Állítás: „A Kármel-hegyen a hívás igéje és a név szerkezete mindkét oldalon ugyanaz, a különbség a név után álló szó: az Úr neve vagy a Baálé, és a Baál nevének hívására „nem jött szó, sem felelet” (1Kir 18:26).”

Ki? igen (a Baál prófétái) · Mit? igen (kárá H7121 + sém H8034 + baal H1168; áná H6030 „felel”) · Sorrend? igen · Hány? — · Kvantor? — · Csoport? — · Másik hely? igen (a lap funkció-mezője: ⚖️ ellenpont)

Bizonyíték: versszöveg — 1Kir 18:26 (Károli + Strong).

Indok: az 1Kir 18:26-ban a Baál prófétái a Baál nevét hívják (kárá + sém + baal), és „nem jött szó, sem felelet”. A mondat pontos.

---

### 23. HAMART-001 K80 — igazolt

Állítás: „A „vég” formulája. Az 1Móz 6:13 „Minden testnek vége elérkezett” mondata Ezékielnél és Ámósnál is visszatér (Ez 7:2, 7:6, Ámós 8:2), ugyanazzal a „vég” szóval (kéc); ez a szó nem tartozik a lánc hat szava közé.”

Ki? — · Mit? igen (kéc H7093 az 1Móz 6:13, Ez 7:2, Ez 7:6, Ámós 8:2 mindegyikében) · Sorrend? igen · Hány? igen (3 visszatérő hely felsorolva, a scan megerősíti) · Kvantor? — · Csoport? — · Másik hely? — (a lánc szavai a motívum adata; a kéc nincs köztük)

Bizonyíték: lekérdezés — `scan H7093` → n=62, benne 1Móz 6:13, Ez 7:2, Ez 7:6, Ámós 8:2 (`scope=TAHOT-teljes | forras=TAHOT_kivonat.tsv | strong=H7093 | n=62 | ts=2026-12-16T18:46Z`); versszöveg.

Indok: a „vég” szava (kéc H7093) az 1Móz 6:13-ban és a megnevezett Ezékiel/Ámós helyeken is áll (a scan megerősíti); a kéc nem tartozik a lánc szavai közé. A mondat pontos.

---

### 24. ISTENTISZT-001 K75 — igazolt

Állítás: „Pál a korinthusi gyülekezetet köszönti, „mindazokkal egybe, a kik a mi Urunk Jézus Krisztus nevét segítségül hívják bármely helyen”. A név után itt Jézus Krisztus neve áll.”

Ki? igen (Pál) · Mit? igen (ἐπικαλέω G1941 + ὄνομα G3686 + κύριος G2962 + Ἰησοῦς G2424 + Χριστός G5547) · Sorrend? igen · Hány? — · Kvantor? igen („mindazok” = πᾶς G3956) · Csoport? — · Másik hely? igen (a lap funkció-mezője: ⛪ Jézus Krisztus neve)

Bizonyíték: versszöveg — 1Kor 1:2 (Strong).

Indok: az 1Kor 1:2-ben a segítségül hívás (ἐπικαλέω) a „mi Urunk Jézus Krisztus” nevére szól (κύριος + Ἰησοῦς + Χριστός); a mondat pontos.

---

### 25. ISTENTISZT-001 K44 — nem eldönthető

Állítás: „Így a 33 helyből 22 maradt.”

Ki? — · Mit? — · Sorrend? — · Hány? nem eldönthető (a kiinduló „33” és a maradó „22” a folyamat száma) · Kvantor? — · Csoport? — · Másik hely? — (a lap Gépi jelzése szerint a darabszám a felsorolással egyeztetendő)

Bizonyíték: adatsor — a lap Gépi jelzése: „szám + részhalmaz („33 helyből 22”)”, a bekezdés felsorolt igehelyei (11): Zak 13:9, Róm 10:12, Róm 10:14, 2Tim 2:22, 1Pét 1:17, Zsolt 99:6, 2Móz 33:19, 2Móz 34:5, 1Kir 18:25-26, ApCsel 9:14, ApCsel 9:21.

Indok: a kivonás (33−22=11) összhangban van a felsorolt 11 igehellyel, de a kiinduló „33 hely” számát a mondatból és a lapból nem tudom teljesen rekonstruálni; a végső „20” (a K46 után) egyezik a motívum adatával.

---

### 26. ISTENTISZT-001 K59 — igazolt

Állítás: „A vizsgálat a kérdést nem dönti el; mindkét hely a formula szerkezete miatt tartozik a motívumhoz.”

Ki? — · Mit? — (a pont igehelyei: 2Móz 34:5, 33:19, 34:6) · Sorrend? — · Hány? — · Kvantor? — · Csoport? — · Másik hely? igen (a lap más helyei a 33:19/34:5-öt a formula szerkezetéhez sorolják, a vitatott kérdést nyitva hagyják)

Bizonyíték: adatsor — a lap Gépi jelzése felsorolja a lap 10 más mondatát a 2Móz 33:19/34:5/34:6-ról (mind a formula szerkezetét erősíti).

Indok: a mondat maga is „nem dönti el”-ként jelzi a nyitott kérdést, és a formula-szerkezeti hovatartozást állítja, amit a lap többi helye megerősít. A mondat az óvatosságot pontosan jelzi.

---

### 27. HAMART-001 K136 — igazolt

Állítás: „A szivárvány-szövetség jeleként Isten megemlékezik, és „nem lesz többé a víz özönné minden testnek elvesztésére.” A tagadott elvesztés itt minden testre szól, ugyanarra a körre, amely a 6:12 szerint megrontotta az útját.”

Ki? igen (Isten) · Mit? igen (sáchat H7843 „elvesztés” tagadva; kól H3605 + bászár H1320 „minden test”) · Sorrend? igen · Hány? — · Kvantor? igen („minden test” = kól + bászár) · Csoport? — · Másik hely? igen (a lap funkció-mezője: 🤝 szövetség)

Bizonyíték: versszöveg — 1Móz 9:15 (Károli + Strong).

Indok: az 1Móz 9:15-ben az elvesztés igéje (sáchat) tagadva áll, „minden testre” (kól bászár); az 1Móz 6:12-ben is „minden test” (kól bászár) a megrontó kör. A mondat pontos.

---

### 28. ISTENTISZT-001 K22 — igazolt

Állítás: „Az ige önmagában hívást, kiáltást vagy elnevezést jelent; a segítségül hívás jelentését az ige és a név együttese adja meg, ezért a Károli a Baál nevének hívását is „segítségül hív”-nak fordítja (1Kir 18:25-26), és a BDB is ugyanabba a jelentésbe sorolja.”

Ki? — (szótári állítás) · Mit? igen (1Kir 18:25-26: kárá H7121 + sém H8034 + baal H1168) · Sorrend? — · Hány? — · Kvantor? — · Csoport? — · Másik hely? igen (a lap szótári besorolása: BDB H7121, 2.c)

Bizonyíték: versszöveg + adatsor — 1Kir 18:25-26; a BDB H7121, 2.c szótári besorolás.

Indok: az 1Kir 18:25-26-ban a Károli valóban „segítségül hív”-nak fordítja a Baál nevének hívását; a BDB H7121, 2.c besorolás a lap szerint ugyanabba a jelentésbe teszi. A mondat pontos.

---

### 29. HAMART-001 K97 — igazolt

Állítás: „Isten Noénak mondja: „a föld erőszakoskodással telt meg általok: és ímé elvesztem őket a földdel egybe.” Az ítélet igéje ugyanaz, mint a romlásé az előző versben: amit az ember a földdel tett, azt teszi Isten az emberrel.”

Ki? igen (Isten szól Noénak) · Mit? igen (sáchat H7843 „elveszt/ront”; az 1Móz 6:12-ben is sáchat) · Sorrend? igen · Hány? — · Kvantor? — · Csoport? — · Másik hely? igen (a lap funkció-mezője: ⚖️ tükörítélet)

Bizonyíték: versszöveg — 1Móz 6:13 és 6:12 (sáchat H7843 mindkettőben).

Indok: az 1Móz 6:13 „elvesztem őket” (sáchat) és a 6:12 „megrontotta” (sáchat) ugyanaz az ige; a tükörítélet-értelmezés a versből következik, és a lap funkció-mezője is így mondja.

---

### 30. HAMART-001 K111 — igazolt

Állítás: „Jeruzsálemről mondja a próféta: „erőszakosság és önkény hallatszik benne”. A lánccal az erőszak szava (chámász) köti össze; a „hallatszik” ige a Genezis láncában nem áll, a szókapcsolat a próféták saját fordulata.”

Ki? igen (Jeremiás) · Mit? igen (chámász H2555 + sáma H8085) · Sorrend? igen · Hány? — · Kvantor? igen („a hallatszik ige a Genezis láncában nem áll” — negatív állítás, a kollokáció alátámasztja) · Csoport? — · Másik hely? — (a kollokáció 4 verse egyike sem Genezis)

Bizonyíték: versszöveg — Jer 6:7 (Strong); lekérdezés — `kollokacio H2555 H8085` (n=4: Jer 6:7, Jer 51:46, Hab 1:2, Ézs 60:18; egyik sem Genezis).

Indok: a Jer 6:7-ben az erőszak (chámász) és a hallás (sáma) együtt áll; a kollokáció négy verset ad, egyik sem Genezis — tehát a „hallatszik” ige a Genezis láncában nem áll, a szókapcsolat a prófétáké. A mondat pontos.
