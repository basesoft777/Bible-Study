---
feladat: 285
cim: Az enyhe kör B csomagja: G6+G11, az egyedi tételek és az adatlépések egy PR-ban (DT-F241y 4. lépés)
kod: B_CSOMAG
tipus: feladat
fazis: folyamat
munka: folyamat
modell: opus
sav: CONTENT
allapot: lezarva
ag: claude/f285-b-csomag
alap: e43de6aa
merce_vakfolt: a G6 (kártya jelentésfája) és a G11 (pont-hozzárendelés) oka a mintaív szerint nem mért; a sablontábla-osztálykapu a valós kitöltést nem látja
szerkeszto_szava: „A javaslat szerint megyünk tovább. Te készítesz el minden feladat briefet. És inditod el őket. Párhozamosan ha lehetséges.” (2026-12-09, chat az integrátoron át)
ad: a mintaív G6, G11, egyedi (9.1–9.7, 10.) tételei és az adatlépések (G10, HF56) a három lapon; kb. 18–26 látható hibahely eltűnik, egy PR-ban
kovetkezo: "lezárva"
olvas: [naplok/F241_IRANYITAS.md, naplok/KULSO_MODSZER_2026-12-09/OSSZEVETES.md, naplok/F280_MINTAIV.md, naplok/S2S4_FELMERES_2026-12-07.md, eszkozok/lapgen/TERKEP.md, adat/lapgen_sablonok.tsv, adat/sablon_osztalykapu_ismert.tsv]
ir: [naplok/F285_jelentes.md, naplok/F285_kerdes.md, eszkozok/lapgen/, eszkozok/lapgen/tesztek/, eszkozok/lapgen/TERKEP.md, adat/lapgen_sablonok.tsv, adat/sablon_osztalykapu_ismert.tsv, adat/visszhang_tanuk.tsv, dontesek/uj/f285-b-csomag.md]
fugg: [284]
nem_fugg: [205, 236, 237, 241, 251, 263, 270, 274, 275, 278, 280, 282, 283, 286, 291, 292]
lezarva_osszegzes: "KU6-takarítás (2026-12-22): elkészült: PR #1156 (c8237d4e4) beolvadt (DT1142, a küszöb alatti hozammal); naplok/F285_jelentes.md. A brief és a FELADATOK.md állapotmezője elavult."
---

# Az enyhe kör B csomagja (G6+G11, egyedi tételek, adat)

*FELADATOK #285 · Modell: opus (tervez és ellenőriz), a kódot a `vegrehajto-sonnet` írja · v1 · 2026.12.09 · a módszerváltás 4. lépése (DT-F241y) · a 241 generátor-gazda 4 (VPS) · **becslés** (manual): 2,5–3,5 session-óra*

## 1. Cél

A mintaív 11. szakaszának 6–7. sora és az adatlépések (G6, G11: 8.1–8.2; egyedi: 9.1–9.7, 10.; G10, HF56 és a tanúk „kor” oszlopa a K18 (3) szerint) egy csomagban. A G6 és a G11 oka nem igazolt: előbb mérés, és ha a mérés mást mutat, az a csomagot nem tartja fel (külön kérdés).

## 2. Hatókör

**Benne van:** a G6 és G11 okának mérése a kódban, utána a javítás a saját kapujával (D8 1.: kapu a kész lapon); az egyedi tételek fajtánként (osztálykapu vagy lap-diff); az adatlépések `manual` provenienciával.
**Nincs benne:** az A csomag (F284); az indoklás-mező (F283); a táblára cserélés (Z22).

## 3. Lépések (⛔ a kötelező megállások)

1. Modell-ellenőrzés; a `naplok/F241_IRANYITAS.md` az `origin/main`-ből; az F284 bent (`--is-ancestor`).
2. A G6 és G11 okának mérése; ha nem a mintaív szerinti ok: ⛔ kérdés (`F241-K<n>`, `var`), és a csomag többi része megy tovább nélküle.
3. Tételenként kód vagy adat, kapu, célzott teszt, gyors próba; commit. Teljes kapu és független ellenőr tételenként nem fut.
4. ⛔ Új vagy a jóváhagyottól eltérő lapmondat: kérdés a mondatmintával (D7).
5. Zárás: teljes `push_elott.py` egyszer; független ellenőr egyszer; egy javítókör; jelentés (`naplok/F285_jelentes.md`, első sor: az F282 helyszáma laponként előtte → utána, falióra); PR; merge az integrátoré.

## 4. Elfogadási feltételek

- Az F282 helyszáma laponként fogy; a csomag fajtáinak helyei 0-ra, vagy a maradék kérdésként a jelentésben.
- **Menet (DT1126):** az új lapmondatok egy mintaíven mennek a szerkesztő elé; ugyanaz a gazda-vonal, mint az F284-é; merge a gazdától a DT1127 feltételeivel, különben az integrátortól. A visszamérés küszöbét az F284 eredménye után az integrátor írja ide.
- A régi kapuk találata nem nő; a kiadott HAMART-lap nem változik (ha változna: ⛔ C5); CI zöld.

## 5. Döntésnapló

| dátum | döntés | ki |
|---|---|---|
| 2026-12-09 | indítás az integrátor briefje szerint (DT-F241y, 4. lépés), az F284 után | az integrátor (local_a7d847a4) |
