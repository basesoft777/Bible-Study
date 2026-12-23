---
feladat: 284
cim: Az enyhe kör A csomagja: G4+G5+G7+G8 egy PR-ban (DT-F241y 3. lépés)
kod: A_CSOMAG
tipus: feladat
fazis: folyamat
munka: folyamat
modell: opus
sav: CONTENT
allapot: lezarva
ag: claude/f284-a-csomag
alap: e43de6aa
merce_vakfolt: a Z19 helylista utáni új hibát az F282 helyszáma nem látja; azt csak a záró olvasás (F286) hozza
szerkeszto_szava: „A javaslat szerint megyünk tovább. Te készítesz el minden feladat briefet. És inditod el őket. Párhozamosan ha lehetséges.” (2026-12-09, chat az integrátoron át)
ad: a mintaív (`naplok/F280_MINTAIV.md`) G4, G5, G7, G8 okcsoportjának jóváhagyott mondatai a három lapon; kb. 39 látható hibahely eltűnik, egy PR-ban, egy teljes kapuval és egy független ellenőrrel
kovetkezo: "lezárva"
olvas: [naplok/F241_IRANYITAS.md, naplok/KULSO_MODSZER_2026-12-09/OSSZEVETES.md, naplok/F280_MINTAIV.md, naplok/F280_jelentes.md, naplok/S2S4_FELMERES_2026-12-07.md, eszkozok/lapgen/TERKEP.md, adat/lapgen_sablonok.tsv, adat/sablon_osztalykapu_ismert.tsv]
ir: [naplok/F284_jelentes.md, naplok/F284_kerdes.md, eszkozok/lapgen/, eszkozok/lapgen/tesztek/, eszkozok/lapgen/TERKEP.md, adat/lapgen_sablonok.tsv, adat/sablon_osztalykapu_ismert.tsv, adat/olvasoi_nevtabla.tsv, dontesek/uj/f284-a-csomag.md]
fugg: [282]
nem_fugg: [236, 237, 241, 251, 263, 270, 274, 275, 278, 280, 283, 285, 286, 291, 292]
lezarva_osszegzes: "KU6-takarítás (2026-12-22): elkészült: PR #1151 (583b0add0) beolvadt; naplok/F284_jelentes.md; a G7 az F285-be került (DT1136). A brief és a FELADATOK.md állapotmezője elavult."
---

# Az enyhe kör A csomagja (G4+G5+G7+G8)

*FELADATOK #284 · Modell: opus (tervez és ellenőriz), a kódot a `vegrehajto-sonnet` írja · v1 · 2026.12.09 · a módszerváltás 3. lépése (DT-F241y) · a 241 generátor-gazda 4 (VPS) · **becslés** (manual): 2–4 session-óra*

## 1. Cél

A mintaív 11. szakaszának 3–5. sora (G4: nyers kód a szövegben, 3.1–3.2; G5: hivatkozás, táblafej, 4.1–4.7; G7, G8: 5.1, 6.1–6.2) egy csomagban, a szerkesztő 2026-12-08-i jóváhagyásával (DT1120; a mondatok nem változnak). A DT-F241y szerint a körítés csomagonként egyszer fut, nem okcsoportonként.

## 2. Hatókör

**Benne van:** a négy okcsoport javítása okcsoportonként egy commitban, a saját gépi kapujával (F275 `KOD_NYERS`, `HIVATKOZAS`, a táblafej-állandó; a 6.2 előbb mérve, mintaív „Nem mért”); a menet közben talált azonos területű hiba.
**Nincs benne:** G6, G11, egyedi tételek, adatlépések (F285); az indoklás-mező (F283); új mondat (ha kell: ⛔ mintaként a szerkesztő elé, D7).

## 3. Lépések (⛔ a kötelező megállások)

1. Modell-ellenőrzés; a `naplok/F241_IRANYITAS.md` az `origin/main`-ből; az F282 bent (`--is-ancestor`), a helyszám szkriptje a main-en.
2. Okcsoportonként: kód, kapu, célzott teszt, gyors próba (a gép sorában); commit. Teljes kapu és független ellenőr okcsoportonként **nem** fut.
3. ⛔ Új vagy a jóváhagyottól eltérő lapmondat: kérdés (`F241-K<n>`, `var`), a mondatmintával.
4. Zárás: a teljes `push_elott.py` egyszer, a végső fejen; független ellenőr egyszer; egy javítókör; jelentés (`naplok/F284_jelentes.md`, első sor: az F282 helyszáma laponként előtte → utána, és a falióra kezdés → PR); PR (első sor: Mérce = a helyszám); merge az integrátoré.

## 4. Elfogadási feltételek

- Az F282 helyszáma laponként fogy, a G4, G5, G7, G8 fajták helyei 0-ra (mérve); a kapu zöld.
- **Visszamérés (DT1126):** a csomag végén a három lapon összesen legalább 30 eltűnt élő hely (az F282 helylistáján, a merge-kori alaphoz). Ha kevesebb: ⛔ megállás, a jelentés első sora a szám és az ok, a szerkesztő elé az integrátoron át.
- **Menet (DT1126):** az új lapmondatok egy mintaíven, egyszerre mennek a szerkesztő elé (nem mondatonként); az F284 és az F285 ugyanazon a gazda-vonalon fut, csere csak a két csomag között (indulás előtt becslés a tokenigényről, DT1125); merge a gazdától, ha a CI zöld, a független ellenőr eltérés nélkül zárt és kiadott lap nem változik (DT1127), különben az integrátortól.
- Az osztálykapu ismert-listájának valódi sorai fogynak (a nettó szám nem mérce).
- A régi kapuk találata nem nő; a visszaesés-kapuban nincs indokolatlan romlás; a kiadott HAMART-lap nem változik (ha változna: ⛔ C5); CI zöld.

## 5. Döntésnapló

| dátum | döntés | ki |
|---|---|---|
| 2026-12-09 | indítás az integrátor briefje szerint (DT-F241y, 3. lépés), az F282 után | az integrátor (local_a7d847a4) |
| 2026-12-09 | a G7 (mintaív 5.1) ⛔: a címkék nincsenek a mintaívben; kérdés F241-K28 (`naplok/F284_kerdes.md`), a többi okcsoport kész | a tervező gazda 5 (claude-opus-5-5) |
| 2026-12-09 | DT1136: az F284 a G7 nélkül zár (33 ≥ 30, D13); a G7 az F285 első tétele (F241-K28, 2.) | az integrátor (local_06616e3b), technikai |
| 2026-12-09 | F241-K28, 1.: a Kolofon-megjelölések licencadónként, a javasolt címkékkel (A); a döntésfájl az F285 ágán | a szerkesztő, az integrátoron át: „Igen, az A szerint” |
| 2026-12-09 | DT1137: a javítókör szabályai — a lapon csak a TSK-táblából igazolt forráshely, darabszám és szavazat (tipográfiai mínuszjellel); a jóváhagyatlan 4.7-változatoknál a generátor megáll | az integrátor (local_06616e3b), a felhasználó felhatalmazásával |
| 2026-12-09 | DT1138 (F241-K29): a vegyes TSK–Károli és a Károli-cellák címkéje az igazoló gyűjteményt mondja, különben forráshely nélkül; gépi kapu; új ellenőrzés nem indul, a merge az integrátoré | az integrátor (local_06616e3b), a felhasználó felhatalmazásával |
