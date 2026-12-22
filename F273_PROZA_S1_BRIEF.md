---
feladat: 273
cim: A három próbalap kézi prózájának súlyos (S1) hibahelyei a forrásrétegben (241 Z20, 3. kör)
kod: PROZA_S1
tipus: feladat
allapot: lezarva
ag: claude/proza-s1-bee183
fazis: folyamat
munka: ertelmezo
modell: opus
sav: CONTENT
alap: b3220321
merce_vakfolt: a mérés csak azt nézi, hogy a 23 hely kifejezése eltűnt-e a friss lapról; hogy az átírt mondat a lap más helyén új ellentmondást szül-e, azt csak a hibafajta-kapuk és a független ellenőr látja, friss olvasó nem olvassa újra a lapot
szerkeszto_szava: „párhuzamosan” / „Igen, maradjon kizárva” (2026-12-07, chat az integrátoron át; a második a Mt 7:16-ról)
ad: a három próbalap kézi prózájának (és kézi adatmezőinek) 23 súlyos helye közül a mai lapon meglévők javulnak a forrásban, és a friss lapon eltűnnek; ami a generátor oka, az leírva a gazdának megy
kovetkezo: "lezárva"
olvas: [naplok/F267_jelentes.md, naplok/F267_hibafajtak.tsv, naplok/F267_olvasoi_talalatok.tsv, naplok/F241_IRANYITAS.md, adat/SEMA.md, adat/olvasoi_indoklasok.tsv, adat/elutasitasi_okok.tsv, tematikus_lezart/HAMART-001*, tematikus_lezart/naplok/HAMART-001*, tematikus_lezart/TEREMT-001*, tematikus_lezart/naplok/TEREMT-001*, tematikus_lezart/ISTENTISZT-001*, tematikus_lezart/naplok/ISTENTISZT-001*]
ir: [motivumok/HAMART-001.md, motivumok/TEREMT-001.md, motivumok/ISTENTISZT-001.md, adat/olvasoi_indoklasok.tsv, adat/jeloltek.tsv, adat/elofordulasok.tsv, adat/kapcsolatok.tsv, adat/kiadasok.tsv, dontesek/uj/proza-s1-bee183.md, naplok/F273_jelentes.md, naplok/F273_atado.md, adat/lap_javitasok.tsv, lexikon/HAMART-001_TUDOMANYOS.md, lexikon/HAMART-001_KIZARASOK.md, eszkozok/lapgen/tesztek/teszt_dontes.py, eszkozok/lapgen/alakosztaly.py]
fugg: [267]
nem_fugg: [123, 239, 241, 292]
lezarva_osszegzes: "KU6-takarítás (2026-12-22): elkészült: PR #1086 (e82e4a749) beolvadt; naplok/F273_jelentes.md: 23/23 prózai S1 javítva. A lapnézés az összevont C5 (241 KI20). A brief és a FELADATOK.md állapotmezője elavult."
---

# A három próbalap kézi prózájának súlyos hibahelyei (241 Z20, 3. kör)

*FELADATOK #273 · Modell: opus · v1 · 2026.12.07 · a #241 szál Z20 lépésének 3. köre (`naplok/F241_IRANYITAS.md` D3 3.) · alap: a szerkesztő szava („párhuzamosan”), az integrátor (local_13c2d1eb) indítja · a próza egy kézben: a három forrás claude-opus-5-5-tel készült, a session is az.*

## 1. Cél

A Z19 felmérése (`naplok/F267_hibafajtak.tsv`) szerint a három próbalap kézi prózájában (`forras` = `proza:*`) 23 súlyos (S1) hely áll 12 hibafajtában, ebből 3 külső ítéletből. A D3 3. pontja szerint ezek nem a generátor útján javulnak, hanem a forrásrétegben, a próza gazdájánál. A kör célja: a mai lapon még meglévő helyek javítva a forrásban, újragenerálva, a lapon ellenőrizve.

## 2. Hatókör

**Benne van:** a 12 fajta (HF03, HF04, HF06, HF08, HF09, HF10, HF20, HF21, HF22, HF23, HF24, HF25) mai lapon meglévő helyei. A javítás útja rétegenként:
- kézi próza: `motivumok/*.md` rései;
- a döntésnapló lapra kerülő indoka: olvasói alak (`adat/olvasoi_indoklasok.tsv`, B76; a napló a D13 (b) szerint marad), kivéve a tényszerűen hamis indokot (D1, D4: a napló helyesbül, a régi szöveg a mezőben marad);
- kézi adatmező (`elofordulasok.kapcsolodas`, `kapcsolatok.funkcio`, `kiadasok.valtozas`), `manual` provenienciával.

**Nincs benne:** a lapgen kódja (`eszkozok/lapgen/`, a generátor-gazdáé); generált fájl kézi szerkesztése; a motívum határa (a szerkesztőé).

## 3. Lépések (⛔ a kötelező megállások)

1. Modell-ellenőrzés; a próza eredeti modellje.
2. Mérés a friss lapon (gyors próba a gép sorában, a kimenet a repón kívül): melyik hely van még meg.
3. ⛔ A minták (D7: minden új vagy átírt lapmondat kód előtt) és a tartalmi kérdések az integrátornak; a szöveg csak jóváhagyás után kerül a forrásba.
4. Javítás a forrásban és az adatban; újragenerálás; mérés a lapon; kapuk.
5. Jelentés (`naplok/F273_jelentes.md`), független ellenőr egyszer; PR a `push_elott.py` 0 HIBA-ja után; merge az integrátoré.

## 4. Elfogadási feltételek

- A jelentés első tartalmi sora: a 23 helyből hány tűnt el a friss lapról.
- Minden meg nem javított hely egy sor indokkal az integrátornál.
- A generátoros ok egy bekezdésben leírva (szakasz, modul, mechanizmus).
- A három lap generálása hiba nélkül fut; a hibafajta-kapuk találatszáma nem nő.

## 5. Döntésnapló

A tartalmi döntések az integrátortól (a felhasználó felhatalmazásával), egy a szerkesztőtől; a döntésfájl: `dontesek/uj/proza-s1-bee183.md` (DT1111, DT1112).
