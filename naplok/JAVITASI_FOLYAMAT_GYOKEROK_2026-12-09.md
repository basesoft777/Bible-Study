# A generátor javítási folyamatának gyökérokai (2026-12-09)

*A szerkesztő kérdésére: „az egész javitási folyamat alkalmatlansága érdekel”; „mert kb annyi idő alatt javitottunk /és még le sem ment - ameddig az új rossz generátort irtuk - tehát hetekig”. Friss kontextusú, csak olvasó elemző (`claude-opus-5-5`, alügynök), az `origin/main` a74d8fea-n. Az integrátor (local_162b810f) szúrópróbával ellenőrizte: az S2–S4 bontás (214 hely, ebből 88 generátoros, 122 prózai; `naplok/S2S4_FELMERES_2026-12-07.md` 12–18. sor), az F218 `ad` mezője (`F218_GENERATOR_UJ_A_BRIEF.md` 11. sor) és a sablontábla döntés nélküli sorai (577 egyezik; a `var` 138, a többi 421 — az elemző 136-ot és 406-ot számolt, az eltérés a besorolásból jön).*

**Fő lelet:** a 218c javítása (11-23 → 12-09: 16 nap, legalább 34 gazda-session, 101 PR) már tovább tart, mint a generátor megírása (F218: 11-13 → 11-23, 10 nap, 20 session). A javítás közben +14 701 sor került a generátorba (sablontáblával együtt) a megírt kb. 24 800 sor mellé. A 12-07-i 214 élő enyhe hibahelyből 122 (57%) nem a generátor kódjából jött, hanem prózából és adatmezőből (102 az `indoklas_kh`-ból). A legmélyebb ok: a „kész” sosem volt véges. A megíráskor a régi lap visszaadását jelentette, a javításkor azt, hogy „minden látható hiba” javul. Közben a módszerek a generátor kódját javították, a hibák tömege viszont máshonnan jött.

## 1. Idővonal és számok

| időszak | szakasz | fő PR-ok | mért hozam a lapon |
|---|---|---|---|
| 11-13 → 11-23 | F218, a megírás: 20 session, 156 commit, 17 független ellenőrzés | #728–#818 (11 PR) | a mérce a régi lap visszaadása: HAMART-001, 149 engedélyezett diff-sor (`naplok/F218_jelentes.md:2081–2087`) |
| 11-23 → 11-29 | a 218c indul; kiadási minimum (11-24); a TEREMT-próba bukik | #839, #841, #855–#881 | 143 tételből 112 generátorhiba; a 143 számítási táblája nincs meg (`naplok/FABLE_KERDES_GENERATOR_KAPUK_2026-11-30.md:15`); 11-26 és 11-29 között 0 commit |
| 11-30 → 12-02 | gyökérjavítás, 1–14. gazda | #899, #919, #922, #923, #966, #983 | 1. gyökér: 15/45 megszűnt (33%), a tételenkénti pótlás után 43/83; Z12: a 112-ből legfeljebb 50 megszűnt, 29 nem mért |
| 12-03 → 12-04 | az ANTROP-próbalap a bemenet-rétegen bukik (DT1028), 15–21. gazda | #1001, #1005 | a P4 elvetve; a P6 ma is nyitott |
| 12-04 → 12-06 | Z15 újramérés; Z16 javítókör (9 gazda, kb. 14 óra; DT1064) | #1020, #1029 | Z15: 62 megszűnt, 50 él (40 megmaradt + 10 átfogalmazva) |
| 12-06 → 12-08 | DT1053; Z17–Z19; a Z20 súlyos (S1) körei | #1035, #1047, #1058, #1076, #1104 | Z19 új alap: 309 hely, 134 fajta (S1: 86). Az S1-ből 56 eltűnt; az S2–S4 223 → 214 |
| 12-08 → 12-09 | az enyhe kör (F280: G1+G9, G2) | #1112, #1115, #1123, #1136 | gyors próba T/H/I 31/103/40 → 28/102/33; a gazda helyszáma a G2 után 22/129/21 |
| 12-09 | DT1123; F282–F286 briefek | #1131, #1132 | — |

- **PR:** a szakaszban 323 merge-elt PR a main-re; 101 címében F241, 218c, F280 vagy F267; 37 érintette a generátort, a sablontáblát, a névtáblát vagy az indoklás-táblát. Mellettük 34 folyamat-PR (F243–F265) és 14 Z20-kör- és kapu-PR.
- **Cserék:** legalább 34 gazda-session (218c gazda 1–21, Z16 gazda 1–9, tervező gazda 1–4), legalább 33 átadó; 11-30 és 12-09 között 56 integrátor-átadó (az egész projekté). Az integrátorok részesedése a keretből 35,6% (11-28-i hét) és 36,2% (12-05-i hét).
- **Kód:** lapgen-commitok 63 (11-13 → 11-22), majd 221 (11-24 → 12-09); a lapgenre és a sablontáblára +14 701 / −1 565 sor (`git diff a99a2fdd..origin/main`); a nem-teszt kód 18 400 → 23 993 sor.
- **Session-óra:** a megírásnál nincs mérve (20 session); a javítás 11-23 és 12-05 között nincs mérve, kivéve a Z16 kb. 14 óráját; a Z17 óta kb. 21 munkaóra (11,2 + 3,3 + kb. 6,2).
- **Futások:** a vonalra összesítve nincs mérve; a helyi gépsor 12-01 → 12-09 között 48 „teljes” futást mutat, 11,9 óra (az egész projekt); a VPS 12-05 → 12-07 között 1099 percet futott és 427 percet várt.

| | megírás (F218) | javítás (218c) |
|---|---|---|
| naptári idő | 10 nap | 16 nap, és nincs kész |
| session | 20 | ≥34 csak gazda |
| lapgen-commit | 74 | 221 |

Az előzmény: a régi `lexikon_general.py` 10 153 sor volt; az újraírást a szerkesztő 2026-11-13-án hozta előre („vegyük korábbra a generátor írást”).

## 2. Ígéret és eredmény

| döntés | ígéret | mérve hozott |
|---|---|---|
| 11-24 kiadási minimum; 11-28 ütemterv, gyökerenként | próbalap kb. 12-05 (×1,7-tel 12-08) | a próbalap 12-03-án bukott, ma sincs kész; 12-05-ig a 112-ből 50 él |
| DT1004 (12-01, csak a generátor fut) | a párhuzamos munka megáll | 11 kivétel lett a szabály alól; 12-08 óta második szál is fut |
| DT1020/DT1023 (gépsor) | 7–8 + 3–4 + 2 session-óra megtakarítás | nem mérték; a gépsor-várakozás 12-05 → 12-07 498,9 perc, ebből legalább 360,9 a gazdáé |
| DT1028 (12-03) | a próba az első előről írt motívum | az ANTROP bemenete 12-09-én még bukik (F241-K25: 1730 ≠ 1729) |
| DT1053 (12-05, mondatfajtánként) | 15–30 session-óra, 4–5 újragenerálás | S1: 56/86 eltűnt kb. 14,5 munkaóra alatt (kb. 4 hely/óra); S2–S4: 9 hely, mellékhatásként |
| DT1063–DT1065 (12-06) | közös mag (3–5 óra); megállási pont 20 óránál | az irányító fájl kész; a Z21, Z22, Z24, Z24a nyitott; a 20 órás pont előre rögzített mércéjű kiértékelése nincs meg |
| DT1083 (12-07, enyhe kör, közös ok szerint) | 6–8 munkaóra (+3–4 az osztálykapura); kb. 88 generátoros hely | a G1+G9 3,8 óra, a G2 kb. 4,5 óra (két teljes kapuval); a gazda helyszáma szerint 17 és 11 hely |
| DT1085 (12-07, kevesebb folyamat) | integrátor ≤30%, munka ≥47%, mérés 12-09-én | a mérés nincs a main-en |
| DT1123 (12-09) | 8,5–14,5 óra, 146–159 hely | fut |

## 3. Gyökérokok rétegenként

**(a) A cél és a „kész”.** Megíráskor a „kész” a régi lap visszaadása volt (`F218_GENERATOR_UJ_A_BRIEF.md:11`); a TEREMT-001 nem volt regressziós cél, ezért az első lapon, amelyhez a generátor nem igazodott, 112 hiba jött ki [mért]. A becslés 3–5 munkamenet volt, a tény 20 session [mért]. Javításkor a „kész”: „minden látható hiba javul” (`IRANY.md` 1.) — nyílt végű: a Z16-ban a 33 új mondatból 12 hibás volt; az F270 hét új helyet talált, amelyet a Z19 nem jelölt; az F282 brief maga mondja ki, hogy a mérce az új hibát nem látja [mért].

**(b) A mérce négyszer cserélődött, és egyik sem zárult le.** A 112-es alap nem reprodukálható; a Z12 „56 megszűnt” száma legfeljebb 50-re javult; a Z15-nél 15 „megszűnt” tétel még élt; a szerkesztő elé a gyors próba összege ment, amelynek fele zaj (F267: 176 kapu-találatból 95) [mért].

**(c) A generátor felépítése.**
- Örökölt szöveg: az F218 végén a 1022 sablonsorból 967 döntés nélkül, régi függvényből átvéve állt; ma a 1136 sorból 577 döntés nélküli [mért]; hogy ebből hány jelenik meg a három lapon, nincs mérve.
- Adatmező a lapon: az F218 8. ellenőrzése 11-16-án jelezte, hogy az `indoklas_kh` kézi szövegként a lapra kerül (`F218_jelentes.md:1240`), a DT884 elfogadta; ez 12-07-én 102 hely a 214-ből, és 12-09-ig hatókörön kívül volt [mért].
- Két generátor: a kiadott HAMART-lapot ma is a régi adja; a régi a lapjavításon hibás lábjegyzetet tett ki (F241-K20), és a lapja a döntés számozásától függött (F241-K23 (2), #1115) [mért].
- A javítás valójában részleges újraírás: a +14,7 ezer sor a megírt 24,8 ezer sor 59%-a [mért].
- Felépítés vagy egyedi hiba (12-07): generátoros 88, próza és adat 122, adat (`idezet`) 2, ismeretlen 2. A 62 nem prózai fajta 24 gyökérre megy vissza (11 okcsoport, 12 egyedi, 1 adat); a táblacsere csak 23 helyet vinne el biztosan [mért]. **Következtetés:** a maradék nagyobbik része nem a felépítésből jön; részleges újraírás a 122 próza- és adathelyhez nem nyúlna; a generátoros rész közös okokra bomlik és javítható. A felépítés viszont új hibákat termel (Z16: 12/33 új mondat hibás; 577 + 138 jóváhagyatlan sablonsor) [következtetett].

**(d) A javítás egysége hétszer váltott 16 nap alatt:** tétel → mechanizmus (#881) → gyökér (11-28) → tétel → észrevett hiba (Z16) → mondatfajta (DT1053) → közös ok (DT1083) → csomag (DT1123) [mért].

**(e) A körítés:** az F274 kis javítása befogadást, ellenőrt és 60 perces kaput kért; az F278 3,3 órájából 1,2 óra gépsorra várás; az okcsoportonkénti PR + kapu + ellenőr aránytalan (12-09 OSSZEVETES 4.) [mért].

**(f) Szereplők és koordináció:** legalább 34 gazda és 56 integrátor-átadó; a 2. gyökér egy átadónál kiesett; a cserék betanulása a keret kb. 7–8%-a; a VPS-ről küldött üzenet nem ér át a helyi integrátorhoz, és a VPS workflow-fájlt nem pusholhat [mért].

**(g) Döntési út:** 11 kivétel a DT1004 alól; 26 kérdés (F241-K1–K26) 4 nap alatt; 12-07 óta minden új lapmondat kód előtt a szerkesztő elé megy (D7) [mért]; a szerkesztő várakozása órában nincs mérve.

**(h) Miért hozott minden diagnózis csak részeredményt.**
1. Mindegyik a szerkesztő aktuális tünetére felelt, a tünet rétegében („lassú”, „folyamat vs. munka”, „keveset javult”); forrásosztály szerinti bontás csak 12-06/07 óta van, és a legnagyobb tömb 12-09-ig kívül maradt.
2. Rárakódó váltások: mindegyik új réteget tett a régire, és a régit nem vonta vissza (11 kivétel; nyitva maradt Z-sorok).
3. Az ígéretet senki nem mérte vissza (a Z21 kiértékelése, a DT1085 mérése, az F280 helyhozama hiányzott); a következő diagnózis mindig a kudarc után indult, nem előre rögzített ponton.
4. A tanácsadók pontatlan tényekből dolgoztak (a „12 perces” gyors próba mérve 107 mp; a „122 prózahely” valójában 102 adatmező).
5. A valódi gyorsulás elveszett az összegben: az S1-ütem javult, de a nagy tömb kívül volt.

## 4. A három fő gyökérok és a DT1123

1. **Nincs véges „kész”** (megíráskor a régi lap, javításkor „minden látható hiba”, rögzített lista és küszöb nélkül). A DT1123 a mércét kezeli (F282: fogyó helyszám, kapuval), kiadási küszöböt nem mond ki, az új hibát csak az F286 hozza. **Részben kezeli.** Irány: kiadási küszöb a helylistán, előre rögzítve.
2. **A javítás tárgya nem azonos a hibák forrásával** (örökölt, jóváhagyatlan sablonszöveg és az adatmező kerül a lapra, a módszerek a kódra irányultak). A DT1123 az indoklás-mezőt előrehozza (F283), ez a legnagyobb tömb; az 577 döntés nélküli sablonsor jóváhagyási lefedettsége **kívül marad**. Irány: a lapon megjelenő sablonsorok jóváhagyási lefedettsége mint mérce.
3. **A koordináció költsége és a darabolás** (cserék, két gép, kis PR + teljes kapu + ellenőr, mondatonkénti jóváhagyás; a folyamat kb. 40%-a a keretnek). A DT1123 a PR-körítést csökkenti (két csomag), a cseréket, a két gépet és a döntési utat nem érinti; az F284 → F285 → F286 soros. **Többnyire kívül marad.** Irány: csomagonként mérve a hely/óra és a körítés aránya.

## 5. Amit nem lehetett mérni
- A megírás és a 11-23 → 12-05 közötti javítás ideje session-órában.
- A 143 tétel és a 112 számítási alapja.
- A teljes kapuk és újragenerálások száma a vonalon (a VPS gépsornaplója nem volt elérhető).
- A 12-09-i 22/129/21 helyszám összevethetősége a 12-07-i 214-gyel.
- A DT1085 12-09-re ígért mérése.
- Hogy az 577 döntés nélküli és a 138 várakozó sablonsorból hány jelenik meg a három lapon.
- A szerkesztőre várás órában.

`scope=origin/main a74d8fea; 218c/F241/F280/F267 vonal 2026-11-13 – 12-09; 323 merge-elt PR | forras=git log/diff (eszkozok/lapgen, adat/lapgen_sablonok.tsv a99a2fdd és origin/main), gh pr list, IRANY.md, DONTESEK.md, adat/terv_lepesek.tsv, naplok/ (F218, F241_Z12/Z15/Z16, F267, F269, F270, F278, F280, S2S4, FOLYAMAT, 218C_HALADAS, két OSSZEVETES), F282–F286 briefek, ~/.pardes/gepsor_naplo.tsv (helyi) | ts=2026-12-09`
