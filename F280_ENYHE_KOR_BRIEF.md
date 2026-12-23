---
feladat: 280
cim: Az enyhébb (S2–S4) generátoros hibák köre a gyorsított úton (241 Z20, enyhe kör), előtte a main CI zöldítése
kod: ENYHE_KOR
tipus: feladat
fazis: folyamat
munka: folyamat
modell: opus
sav: CONTENT
allapot: lezarva
ag: claude/f280-gyoker
alap: 0ae86509
merce_vakfolt: a sablontábla-osztálykapu a valós adatból kitöltött lapot nem látja (tartalmi hiba, táblán kívüli értékkészlet), a kártya jelentésfáját (G6) és a pont-hozzárendelést (G11) sem; a gyors próba és a kapuk csak a három próbalapot mérik, más motívum lapján csak jeleznek; a mintaív a három lap értékeivel készül, a más motívumon előálló kitöltést a szintetikus próba (F275) fedi
szerkeszto_szava: „a teljes gyorsitásos verzió kell” / „folytassuk a generátort” (2026-12-08, chat az integrátoron át; az első 2026-12-07, D8, DT1083)
ad: a generátoros S2–S4 hibák (a felmérés 62 nem prózai fajtája, 24 gyökér) közös ok szerint javulnak, okcsoportonként egy javítással és a kapujával; az új vagy átírt lapmondatok egy mintaíven, kód előtt jóváhagyva (D7); előtte a main `feladatok-frissites` futása zöld
kovetkezo: "lezárva"
olvas: [naplok/F241_IRANYITAS.md, naplok/S2S4_FELMERES_2026-12-07.md, naplok/GYORSITAS_KERDES_2026-12-07.md, naplok/GYORSITAS_VALASZ_FABLE_2026-12-07.md, naplok/GYORSITAS_VALASZ_KULSO_2026-12-07.md, naplok/F267_hibafajtak.tsv, eszkozok/lapgen/TERKEP.md, adat/lapgen_sablonok.tsv]
ir: [naplok/F280_MINTAIV.md, naplok/F280_jelentes.md, naplok/F280_kerdes.md, eszkozok/tablajegyzet.py, eszkozok/teszt_f280_ismetlo.py, eszkozok/teszt_f280_gyoker.py, dontesek/uj/f280-enyhe-kor.md, eszkozok/lapgen/, eszkozok/lapgen/tesztek/, eszkozok/lapgen/TERKEP.md, adat/lapgen_sablonok.tsv, adat/sablon_osztalykapu_ismert.tsv, adat/olvasoi_nevtabla.tsv, eszkozok/lexikon_general.py, eszkozok/generalt_nezetek.py, adat/lap_javitasok.tsv]
fugg: []
nem_fugg: [241, 270, 278, 291, 292]
lezarva_osszegzes: "KU6-takarítás (2026-12-22): elkészült: G1+G9 és G2: PR #1123, #1136 (naplok/F280_jelentes.md); a mintaív többi csoportja F284 (#1151) és F285 (#1156). A maradék hibákat a D19/D20 és a KI16 okonkénti menete vette át. A brief és a FELADATOK.md állapotmezője elavult."
---

# Az enyhébb generátoros hibák köre a gyorsított úton

*FELADATOK #280 · Modell: opus (tervez és ellenőriz), a kódot a `vegrehajto-sonnet` írja (D9 (4)) · v1 · 2026.12.08 · a #241 szál Z20 lépése, az enyhe kör (`naplok/F241_IRANYITAS.md` D8, DT1083) · a 241 generátor-gazda 3 (tervező, VPS; D10, DT1097) · alap: DT1053, DT1064, DT1082 (D7), DT1083 (D8), DT1084 (D9) · gép: VPS · **becslés** (manual, nem mérés): a kör 6–8 munkaóra (D8), a D4 munkaóra-számolásával.*

## 1. Cél

A felmérés (`naplok/S2S4_FELMERES_2026-12-07.md`) szerint a három próbalapon 62 nem prózai S2–S4 fajta él, 24 gyökérrel: 11 okcsoport (G1–G11), 12 egyedi fajta, 1 adatfajta. A kör ezeket közös ok szerint javítja: egy javítás egy okcsoportot vagy egy egyedi gyökeret visz, a kapujával. Fajtánkénti új kapu csak a G6-nak és a G11-nek készül (amit a sablontábla-osztálykapu nem lát).

Előtte, a kör első kódtételeként (D9 (1): ugyanaz a terület): a main `feladatok-frissites` futása a #1086 (e82e4a74) óta minden futáson bukik (E39 HAMART-001, K01). A javítás a lánc igazolásából indul.

## 2. Hatókör

**Benne van:**
- **1. szakasz (az F278 merge-éig, kód nélkül):** (a) a mintaív (D8 3., D7): a kör új vagy átírt sablonsorainak régi és új mondata a három lap valós értékeivel, okcsoportonként, a javítási sorrenddel; egyszer megy a szerkesztő elé, az integrátoron át (`F241-K<n>`); (b) a main CI-bukás láncának igazolása és a legkisebb helyes javítás terve.
- **2. szakasz (az F278 merge-e után):** a main befésülése, az előd átadójának olvasása; első kódtétel a CI zöldítése (kapuval: a helyőrzős és a feloldott állapot lapja csak DT-számban térhet el); utána okcsoportonként, az F275 osztálykapujával és az F276 kapuritkításával.
- A menet közben talált, azonos területű hiba, adat is (D9 (1)).

**Nincs benne:** a próza 122 enyhe helye (D8 „Nem tartozik ide”); a táblára cserélés (Z22); a súlyos S1-maradék (F278); a zajos kapuk szűkítése.

## 3. Lépések (⛔ a kötelező megállások)

1. Modell-ellenőrzés; a `naplok/F241_IRANYITAS.md` az `origin/main`-ből (indításkor, lépéshatáron, commit előtt).
2. A mintaív (`naplok/F280_MINTAIV.md`): a mai lap (az F278 ágának gyors próbája) értékeivel, okcsoport és egyedi gyökér szerint, a javítási sorrenddel. ⛔ **Kérdés (D7):** `F241-K23` (`var`), pusholva; a köröd záró üzenetének első mondata. Sablonsor és mondatot változtató kód csak a jóváhagyás után.
3. A CI-lánc igazolása egy friss klónon (Python 3.11): a szamkiosztás előtti és utáni lap összevetése; a legkisebb helyes javítás terve. Ha a kiadott lapnak most is változnia kell, az lapváltozás: ⛔ a lap-diff betűre a kérdésben, a szerkesztő nézi. Hamis lapjavítás-sor az őr kijátszására nem írható.
4. Az F278 merge-e (`git merge-base --is-ancestor <az F278 fej> origin/main`); ha még nincs bent, a kör a mintaív kérdésével zárul (nincs várakozó hurok).
5. A main befésülése; a CI-javítás (`vegrehajto-sonnet`), a kapujával.
6. Okcsoportonként a javítás, a jóváhagyott mondatokkal; a gép sorában (`gepsor.py`), lapgen-osztályúból egy fut.
7. Zárás: független ellenőr PR-onként egyszer; a teljes `push_elott.py` PR-onként egyszer, a végső fejen; jelentés (`naplok/F280_jelentes.md`, első sor: a mért lelet számmal, a munkaidő a D4 szerint); PR; merge az integrátoré.

## 4. Elfogadási feltételek

- A main `feladatok-frissites` futása zöld; a helyőrzős és a feloldott állapot lapja csak DT-számban tér el (kapu).
- A felmérés 62 nem prózai fajtájából a javított okcsoportok fajtái nem állnak a három lapon (a Z19 helylistáján és kapuval mérve, számmal); az osztálykapu ismert-listája csak fogy.
- Új vagy átfogalmazott lapmondat csak a mintaív jóváhagyásával (a kérdés és a válasz hivatkozása a jelentésben).
- A régi kapuk találata nem nő; a visszaesés-kapuban nincs indokolatlan romlás; a CI zöld.

## 5. Döntésnapló

| dátum | döntés | ki |
|---|---|---|
| 2026-12-08 | indítás az integrátor briefje szerint (local_499ba731) | az integrátor |
| 2026-12-08 | a kérdés száma F241-K23 (a K22 az elődé); a CI-javítás útja az (a): a csak döntésre utaló jegyzet ismétlő, a kiadott lap nem változik (DT1107) | az integrátor (local_9045ea14) |
| 2026-12-08 | a mintaív jóváhagyva a (A) számozással és az 5.1 bevezető sorának pontosításával (F241-K23 (1), a szerkesztő: „jóváhagyom”); a gyökérjavítás az enyhe kör első tétele, külön PR-ban | az integrátor (local_faea29c9) |
