# F270 — kérdések az integrátornak (241 Z20, 2. kör, 1. szakasz: részmérés-pont)

*A tervező gazda (claude-opus-5-5), ág: `claude/f270-hibafajta2`. Út: `naplok/F241_IRANYITAS.md` „Kérdés a gazdától”; a választ a „Nyitott kérdések” táblában várom, a main-en. A gazda a szerkesztő döntése szerint (2026-12-06, „Igen, ott cserélj”) itt átad: `naplok/F270_atado.md`; a választ az új gazda hajtja végre. A lapok: a gyors próba kimenete a VPS-en (`~/.pardes/f270/alap` = a main b5253133, `~/.pardes/f270/uj` = az ág c55db64b), proveniencia: `scope=TEREMT-001,HAMART-001,ISTENTISZT-001 | forras=lapgen_gyors_proba.py --osszevet | ts=2026-12-06`. A mérés: `naplok/F270_jelentes.md`.*

## F241-K7 — a Z21-mérés: hogyan folytatódjon a 2. kör? · `valaszolt`

**Kérdés:** a 2. szakasz (a maradék S1-fajták) mondatfajtánként fusson, egy körben (ajánlás: kb. 3–4 munkaóra), vagy a 4. szakasz menjen táblára cserélésre (Z22, kb. 6–10 munkaóra, és a tartalmi hibák kb. fele utána is javítandó)?

1. **Az 1. szakasz:** a 7 fajta 13 S1-helyéből 13 eltűnt; mellékesen a HF34 és a HF27 is. Ár: kb. 1,7 munkaóra (becslés: kb. 3), 3 generálás. A D4 szerint eddig kb. 6,7 munkaóra a 20-ból.
2. **Közös gyökér:** a 7 fajtából 5 két számítási okra ment vissza (tartomány-vers; az LXX-összevetés helyettesített tokenje). A maradék 12 fajta kb. 9 gyökér; a HF29 és a HF38 ugyanezekre megy vissza, a HF35–HF37 egy közös gyökér (tulajdonnévi homográf a társlistán).
3. **Miért nem a tábla:** a maradék 12-ből csak egy-kettő számot felmondó mondat; a többi tartalmi állítás (rossz szó, hamis „mögött” szó, ellentmondó gyök-adat, sajtóhibás hely jelölése). A tábla ezeket más alakban mutatná, nem javítaná.
4. **A szakaszba javasolt mellék-tételek** (ha a K7 válasza a mondatfajtánkénti út):
   - a K4 (HF-K4: a BDB-glossza első tagmondata példaleírás, 2 hely, a közös `eszkozok/szotari_glossza.py`-ban, mert az olvasó szókártyája is ugyanazt mutatja);
   - a HF-F270b (a tagolatlan Thayer-szócikk 2. táblás „—”-ja, 7 hely, TEREMT);
   - a HAMART-001 visszaesés-kapujának VISSZHANG BUKÁS (0 → 1) sora: a main lapján is áll, a K5 törlése nem okozta; új elfogadási sor vagy javítás kell (a szerkesztőé, ha elfogadás).

## F241-K8 — a javított lapszöveg jóváhagyása (a brief ⛔ 8. pontja) · `valaszolt`

**Kérdés:** jóváhagyod-e az alábbi új lapszöveget? Új sablonmondat nincs; a jóváhagyott mondatok szövege változatlan, csak az értékeik és a hely változnak. A 4. pont egy nullaelemes mondatra kér döntést.

1. **HF13, HF14, HF33 (+ HF34, adámá), 4.5 LXX-híd, HAMART:** a szó versszáma a szó saját versei (az áttekintő táblával és a 4.8-cal egyezik).
   - régi: `Az אָבַל (ával) a motívum 4 ószövetségi versében áll; … A görög fordításban 4 vers görög megfelelője nincs megállapítva.`
   - új: `Az אָבַל (ával) a motívum 2 ószövetségi versében áll; … A görög fordításban 2 vers görög megfelelője nincs megállapítva.`
   - továbbá: álá 3 → 2, árar 7 → 4 („3 versben ugyanaz a görög szó …; 1 versben ugyanannak a szócsaládnak egy másik tagja”), chámász 11 → 12, sáchat 8 → 7, iccávón 1 → 2, adámá 10 → 11.
2. **HF32, ISTENTISZT 4.5:**
   - régi: `A שֵׁם (sém) a motívum 16 ószövetségi versében áll; a görög fordításban 13 versben ugyanaz a görög szó áll, mint az Újszövetségben; 2 versben ugyanannak a szócsaládnak egy másik tagja áll; 1 versben a szónak nincs görög megfelelője.`
   - új: `A שֵׁם (sém) a motívum 16 ószövetségi versében áll; a görög fordításban 16 vers görög megfelelője nincs megállapítva.`
   - A sém LXX-megfelelője (ὄνομα) nem a motívum szava, és a társítási adat nem nevezi meg; az új mondat ezt mondja, hamis egyezést nem.
3. **HF07, 4.2 kártya, HAMART:** a „nem idézi” lista csak olyan verset sorol, amelyben a szó áll.
   - régi: `**A motívum helyein:** Jer 12:4, Hós 4:3 → Qal — gyászol, búsul. A szótár ezt a helyet nem idézi: Hós 4:1, 4:2.`
   - új: `**A motívum helyein:** Jer 12:4, Hós 4:3 → Qal — gyászol, búsul.`
   - ugyanígy: álá (az Ézs 24:5 kimarad), árar („nem idézi: 5Móz 28:18”, az 1Móz 4:10 kimarad).
4. **HF11, 4.11 Rejtett / hamis párhuzam:** a kulcsszó csak a saját szövetségében mér; a zárójel a motívum bármely más szavát megnevezi.
   - HAMART: `**Hamis párhuzam:** 2066 olyan Károli-vers …` (régi: 2310), 23 sorban zárójellel, pl. `2Móz … 8:24 (a versben: שָׁחַת (sáchat))`, `4Móz … 13:20 (a versben: רַע (ra))`.
   - ISTENTISZT: a 17 ószövetségi vers (a görög ἐπικαλέω „hív”-ja) kiesik; a lapon: `**Hamis párhuzam** nincs. Aki a Károliban a „hív” vagy … szóra keres, a 18 találat 0%-a nem a motívumhoz tartozik, és a motívum 2 helyét nem találja meg; …`
   - **Döntés kell:** a „18 találat 0%-a nem a motívumhoz tartozik” igaz, de esetlen nullaelemes alak (DT1064 (3)). Javaslat új sablonsorra (`s4.p14.kov.rejtettel.nulla`): „Aki a Károliban {kulcsszavak| vagy } szóra keres, a {talalat} találat mind a motívumhoz tartozik, de a motívum {rejtett} helyét nem találja meg; …” (a mondat folytatása változatlan). Jóváhagyod ezt, vagy más szöveget kérsz?
5. **HF12, 4.2 kártya:** a kétszer álló szó verse a 2. táblával egyezően pont nélkül.
   - TEREMT, régi: `… · 5Móz 8:7, Zsolt 42:8, Ez 31:4, 31:15 → 4. mély, mélység, folyóról …`; új: `… · 5Móz 8:7, Ez 31:4, 31:15 → 4. … A szótár idézi, de a jelentéspont nem azonosítható: Zsolt 42:8.`
   - ISTENTISZT, új: `**A motívum helyein:** 1Móz 12:8, 13:4, 21:33, 26:25 → első szócikk, 3. név: Isten megjelölése · 1Kir 18:26 → első szócikk, 4. név: hamis istenekről. … A szótár idézi, de a jelentéspont nem azonosítható: 1Móz 4:26, 1Kir 18:24.`
   - **Mellékhatás, HAMART H7843 (שָׁחַת):** `1Móz 6:12, Zsolt 14:1, 53:2 → Hiph'il 2 — erkölcsileg megront, romlottan cselekszik` (régi: az 1Móz 6:12 a Niph'al alatt is); az apparátusban a „Pi'el 2” és a „Hiph'il 1” egy futamban: `Pi'el 2 – Hiph'il 1 (3 szakasz): elferdíteni, megrontani, a bölcsesség tárgyesetével · elront, tönkretesz (termést, földet)`.
6. **K6, HAMART 3. Kizárt, 1.3 és 4.11:** `| JSir 3:47 |`, `| JSir 2:8 |` a Jeremiás után (régi: `Sir`, a Jelenések után); a 4.11 listájában `- JSir 2:1, 2:2, …`.

## A K7 és a K8 válasza (az integrátor üzenete az új gazdának, 2026-12-06; a benne álló válaszok döntések)

- **F241-K7:** mondatfajtánként. A szerkesztő: „Igen, így” (a kérdés: „A maradék 12 hibafajta is mondatfajtánként menjen, mint az eddigi 7?”). A táblára cserélés (Z22) nem indul. A 2. szakasz: a 12 maradék S1-fajta, a K4 (HF-K4, a közös `eszkozok/szotari_glossza.py`-ban, az olvasó szókártyáján is mérve), a HF-F270b (7 hely) és a K8 alábbi tétele. A HAMART-001 VISSZHANG BUKÁS (0 → 1): az okát keresni kell; ha javítás helyett elfogadási sor kell, az kérdésként jön.
- **F241-K8:** az 1–3., 5. és 6. pont jóváhagyva a kérdésfájl alakjában; a 4. pontból a HAMART zárójeles „másik szó”-ja és a hamis lista szövetségi szűrése is. A 4.14 következtető mondata (`s4.p14.kov`, `s4.p14.kov.rejtettel`) **nem jóváhagyott**, és a javasolt nullaelemes sablonsor (`s4.p14.kov.rejtettel.nulla`) nem készül. A szerkesztő a javasolt változatra: „ez nem értelmes mondat”. Az integrátor mérése: a `konkordancia/Karoli_1908.tsv`-ben a „hív” 366 versben áll, a „segítségül hív” 30-ban, a lap 18 találatot mond; a `{talalat}` (a kulcsszavas motívumsorok − rejtett + hamis) nem az, amit a Károliban kereső olvasó kap: hamis olvasói állítás. Tétel a 2. szakaszban: a kulcsszavas keresés mérése a teljes Károli-szövegen (kulcsszavak és kombinációk szerint), és a mondat azt mondja, amit mért, egy-, több- és nullaelemes változatban; ugyanez a HAMART „2079 találat, 99%” mondatára. Az új mondat a lapon látott alakban kérdésként jön jóváhagyásra.
