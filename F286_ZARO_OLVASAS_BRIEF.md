---
feladat: 286
cim: Záró friss olvasás a három próbalapon az enyhe kör és az indoklások után (DT-F241y 5. lépés)
kod: ZARO_OLVASAS
tipus: feladat
fazis: folyamat
munka: folyamat
modell: opus
sav: CONTENT
allapot: lezarva
ag: claude/f286-zaro-olvasas
alap: e43de6aa
merce_vakfolt: egy olvasó egy menete; a próza értelmezési hibáit nem keresi, csak a lapon látható hibát
szerkeszto_szava: „A javaslat szerint megyünk tovább. Te készítesz el minden feladat briefet. És inditod el őket. Párhozamosan ha lehetséges.” (2026-12-09, chat az integrátoron át)
ad: friss helylista a három lapról a Z19 módszerével; az F282 helyszáma ezzel frissül; a szerkesztő látja, mennyi hiba maradt és milyen fajtából
kovetkezo: "lezárva"
olvas: [naplok/F241_IRANYITAS.md, naplok/Z19_FRISS_OLVASO_BRIEF_tervezet.md, naplok/F267_jelentes.md, naplok/F267_hibafajtak.tsv, naplok/KULSO_MODSZER_2026-12-09/OSSZEVETES.md]
ir: [naplok/F286_jelentes.md, naplok/F286_olvasoi_talalatok.tsv, adat/lapgen_helyszam.tsv]
fugg: [283, 285]
nem_fugg: [282, 284]
lezarva_osszegzes: "KU6-takarítás (2026-12-22): elkészült: PR #1158 (29ed286ae); naplok/F286_jelentes.md és F286_olvasoi_talalatok.tsv. A brief és a FELADATOK.md állapotmezője elavult."
---

# Záró friss olvasás a három próbalapon

*FELADATOK #286 · Modell: opus · v1 · 2026.12.09 · a módszerváltás 5. lépése (DT-F241y) · friss session, nem a javító (DT1053) · **becslés** (manual): 1–2 session-óra (a Z19 0,8 óra volt)*

## 1. Cél

Az F282–F285 után egy friss olvasó egyszer, a helyén végigolvassa a három lapot (TEREMT-001, HAMART-001, ISTENTISZT-001), a Z19 módszerével (`naplok/Z19_FRISS_OLVASO_BRIEF_tervezet.md`, `naplok/F267_jelentes.md`), és új helylistát ad: mi maradt, mi új.

## 2. Hatókör

**Benne van:** a három lap olvasása; helylista (`naplok/F286_olvasoi_talalatok.tsv`, a Z19 oszlopaival); a helyek összevetése a Z19 listával (eltűnt / maradt / új); az F282 helyszámának frissítése az új listával.
**Nincs benne:** javítás; a próza értelmezési bírálata.

## 3. Lépések (⛔ a kötelező megállások)

1. Modell-ellenőrzés; az F283 és az F285 bent (`--is-ancestor`); a lapok a main-ből, a VPS Python 3.11-es generálásából.
2. Olvasás, helylista, összevetés.
3. ⛔ Súlyos (S1) új hely: azonnal kérdés az integrátornak (`F241-K<n>`, `var`).
4. Zárás: jelentés (`naplok/F286_jelentes.md`, első sor: a látható hibahelyek száma laponként, előtte → utána, és az új helyek száma); PR; merge az integrátoré.

## 4. Elfogadási feltételek

- A helylista minden sora lapon álló idézettel és hellyel; az összevetés számmal; az F282 helyszáma frissítve.

## 5. Döntésnapló

| dátum | döntés | ki |
|---|---|---|
| 2026-12-09 | felvétel az integrátor briefje szerint (DT-F241y, 5. lépés); indítás az F283 és az F285 után | az integrátor (local_a7d847a4) |
