---
feladat: 283
cim: A kizárt helyek indoklásának olvasói alakjai (B76): a HAMART-lap kb. 94 látható hibahelye (DT-F241y 2. lépés)
kod: INDOKLAS_OLVASOI
tipus: feladat
fazis: folyamat
munka: adat
modell: opus
sav: CONTENT
allapot: lezarva
lezarva_osszegzes: a HAMART-lap kizárt helyeinek 64 olvasói indoklás-sora a B76-táblában és az olvasói kapu (Strong-szám, egyversű többes szám); HF49 59 → 0, HF89 31 → 0, HF52 1 → 0
ag: claude/f283-indoklas-olvasoi
alap: e43de6aa
merce_vakfolt: a más motívumok indoklás-mezőjét a mintaív nem látja (csak a három próbalapét); azt csak a szókincs-kapu jelzi, ha a lapjuk generálódik
szerkeszto_szava: „A javaslat szerint megyünk tovább. Te készítesz el minden feladat briefet. És inditod el őket. Párhozamosan ha lehetséges.” (2026-12-09, chat az integrátoron át)
ad: a HAMART-lap (és a másik két próbalap) kizárt helyeinek indoklása olvasói alakban áll a lapon: nincs Strong-szám a szó helyén (HF49), nincs „ezekben a versekben” egyetlen versre (HF89), HF52; a szókincs-kapu a Strong-szám mintát is tiltja
kovetkezo: "Te: az integrátor merge-e (PR #1135); a VPS push_elott eredménye a jelentés Zárásába"
pr: 1135
olvas: [naplok/F241_IRANYITAS.md, naplok/KULSO_MODSZER_2026-12-09/OSSZEVETES.md, naplok/KULSO_MODSZER_2026-12-09/fable_valasz.md, naplok/S2S4_FELMERES_2026-12-07.md, naplok/F267_olvasoi_talalatok.tsv, naplok/F267_hibafajtak.tsv, adat/olvasoi_indoklasok.tsv, eszkozok/lapgen/bemenet/olvasoi_indok.py, adat/SEMA.md, eszkozok/lapgen/TERKEP.md]
ir: [naplok/F283_jelentes.md, naplok/F283_MINTAIV.md, naplok/F283_kerdes.md, adat/olvasoi_indoklasok.tsv, eszkozok/lapgen/bemenet/olvasoi_indok.py, eszkozok/teszt_f283_indoklas.py, dontesek/uj/f283-indoklas-olvasoi.md]
fugg: []
nem_fugg: [241, 263, 270, 273, 278, 280, 282, 284, 285, 286]
---

# A kizárt helyek indoklásának olvasói alakjai

*FELADATOK #283 · Modell: opus, high · v1 · 2026.12.09 · a módszerváltás 2. lépése (DT-F241y) · helyi gép, saját worktree, párhuzamosan a 241 generátor-gazdával · **becslés** (manual): 2–3 session-óra*

## 1. Cél

A három próbalapon élő enyhe hibák kb. fele (12-07: 214-ből 102) nem a generátorból és nem értelmező prózából jön, hanem az `adat/jeloltek.tsv` `indoklas` mezőjéből (`proza:indoklas_kh`): HF49 (Strong-szám a szó helyén) 58, HF89 („ezekben a versekben” egyetlen versre) 31, HF52 5 hely, szinte mind a HAMART-lapon. A lapra kerülő olvasói alak útja már megvan: `adat/olvasoi_indoklasok.tsv` (B76) hash-kulccsal, és a generálást megállító szókincs-kapu (`eszkozok/lapgen/bemenet/olvasoi_indok.py`). Hiányoznak a sorok.

## 2. Hatókör

**Benne van:**
- A HF49, HF89, HF52 helyek indoklásainak csoportosítása vázmintákba (a Fable szerint kb. 62 szöveg, 6 vázminta).
- **A mintaív** (`naplok/F283_MINTAIV.md`): mintánként a mai lapon álló alak és az új olvasói alak, valós példákkal, a három lapról. Egyszer megy a szerkesztő elé, az integrátoron át (D7).
- A jóváhagyás után a B76-sorok (`adat/olvasoi_indoklasok.tsv`), a meglévő sorok mintájára, `manual` provenienciával és a döntés hivatkozásával.
- A szókincs-kapu bővítése: a lapra kerülő indoklásban Strong-szám minta (`[HG]\d{3,4}`) és az egy versre vonatkozó többes szám nem állhat; teszt ismerten rossz és ismerten helyes példán.

**Nincs benne:** az `adat/jeloltek.tsv` átírása (a forrásadat marad; DT28 egyirányúság); az értelmező próza; a generátor más része (a gazda fájljai: `eszkozok/lapgen/` a `bemenet/olvasoi_indok.py` kivételével). A kiadott HAMART-lap a következő kiadásig nem változik (C5): ha a generálás a kiadott lapot változtatná, ⛔ megállás.

## 3. Lépések (⛔ a kötelező megállások)

1. Modell-ellenőrzés; a `naplok/F241_IRANYITAS.md` az `origin/main`-ből.
2. A HF49, HF89, HF52 helyek kigyűjtése a helylistából (az F282 szkriptje, ha már bent van; különben a `naplok/F267_olvasoi_talalatok.tsv`-ből) és a hozzájuk tartozó indoklás-hashek; vázmintákba sorolás.
3. ⛔ **A mintaív a szerkesztő elé** (`F241-K<n>`, `var`, a kérdés első mondata a köröd záró üzenetének első mondata; az integrátor viszi). Kérdés: jóváhagyja-e a mintákat, és a sorok „egy kézben” készülő szövegnek számítanak-e.
4. A jóváhagyás után a B76-sorok és a kapu-bővítés; a három lap újragenerálása a gép sorában (helyi gépen a lapgen-tesztsor a VPS-re utal: `push_elott.py`).
5. Mérés: az F282 szkriptjével (ha bent van) hány hely tűnt el laponként; különben a HF49/HF89/HF52 helyek kézi visszakeresése a lapon.
6. Zárás: független ellenőr egyszer; a teljes `push_elott.py` egyszer (a lapgen-tesztsor a VPS-en); jelentés (`naplok/F283_jelentes.md`, első sor: eltűnt helyek laponként); PR; merge az integrátoré.

## 4. Elfogadási feltételek

- A három lapon a HF49 és HF89 helyek száma 0 (mérve), a HF52 helyeké a jelentésben.
- A szókincs-kapu a Strong-szám mintát elbuktatja (teszt).
- A `jeloltek.tsv` nem változott; a kiadott HAMART-lap nem változott; a régi kapuk találata nem nő; CI zöld.

## 5. Döntésnapló

| dátum | döntés | ki |
|---|---|---|
| 2026-12-09 | indítás az integrátor briefje szerint (DT-F241y, 2. lépés) | az integrátor (local_a7d847a4) |
| 2026-12-09 | a 2–4. kérdés eldöntve (DT-F283a–c): 64 sor, egy kézben, a DT1055-sor kiejtése is javul; az 1. kérdés (a minták) a szerkesztőnél | az integrátor (local_162b810f) |
