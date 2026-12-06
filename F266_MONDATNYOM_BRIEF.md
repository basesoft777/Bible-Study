---
feladat: 266
cim: A lapgenerátor mondatforrás-nyoma, gyors próbája, mondatfajta-leltára és hibafajta-kapui (241 Z17–Z18)
kod: MONDATNYOM
tipus: feladat
fazis: folyamat
munka: folyamat
modell: opus
sav: CONTENT
allapot: lezarva
pr: 1035
lezarva_osszegzes: "a mondatforrás-nyom, a gyors próba, a mondatfajta-leltár és a hét hibafajta-kapu (241 Z17–Z18); PR #1035, 2026-12-06"
alap: PR #1030 merge-e után
merce_vakfolt: a bájtra azonos lap és a kapuk saját próbái nem mondják meg, hogy egy mondat igaz-e vagy félrevezető, és a kapuk csak a megnevezett hibafajtákat fogják meg; az értelmi hibát és az új hibafajtát csak a Z19 friss olvasója látja a lapon
szerkeszto_szava: „a generátor javitási módszere kell” / „Igen, így” / „a generátornál nem, tudom elfogadni hogy ilyen hosszú a folyamat” (2026-12-06, chat az integrátoron át: DT1053 2026-12-05 és DT1064)
ad: a generátor minden kiírt mondatának forrása (sablonkulcs, értékek, hely a lapon, a felülírt és az elmaradó mondat is) mellékfájlban áll, a lap bájtra azonos; egy parancs a három lapot kb. 2 perc alatt generálja és a kész szövegen méri; a három lap mondatfajta-leltára és a hét hibafajta kapuja kész, a kapuk a lap nyomából a hibás sablonkulcsot is megnevezik
kovetkezo: —
olvas: [eszkozok/lapgen/, eszkozok/general.py, eszkozok/gepsor.py, eszkozok/visszaeses_kapu.py, adat/lapgen_sablonok.tsv, adat/terv_lepesek.tsv]
ir: [eszkozok/lapgen/szoveg.py, eszkozok/lapgen/megjelenites/md/iro.py, eszkozok/lapgen/munkaszo.py, eszkozok/lapgen/fo.py, eszkozok/lapgen/konfig.py, eszkozok/lapgen/nyom.py, eszkozok/lapgen/hibafajta.py, eszkozok/lapgen/tesztek/teszt_nyom.py, eszkozok/lapgen/tesztek/teszt_hibafajta.py, eszkozok/lapgen/TERKEP.md, eszkozok/lapgen_gyors_proba.py, eszkozok/lapgen_leltar.py, eszkozok/teszt_lapgen_leltar.py, eszkozok/lapgen/bemenet/kereszthiv.py, eszkozok/lapgen/tesztek/teszt_szerkezet.py, eszkozok/ellenorzes/tesztek/test_szabalyok.py]
fugg: []
nem_fugg: [241, 250, 263]
---

# F266_MONDATNYOM_BRIEF.md — A lapgenerátor mondatforrás-nyoma, gyors próbája, leltára és hibafajta-kapui

*FELADATOK #266 · Modell: opus (tervez és ellenőriz; a kódot a `vegrehajto-sonnet` alágens írja, DT1064 (3)) · v1 · 2026.12.06 · a #241 szál Z17–Z18 lépése (`adat/terv_lepesek.tsv`) · gép: VPS (DT1053: „ezek a vps-n mennek”) · alap: a szerkesztő döntései az integrátoron át: DT1053, DT1064, DT1065, DT1067*

## 1. Cél

A TEREMT-001 javítóköre (Z16) után minden átolvasás új hibát talált, mert a kész lap mondatáról nem látszik, melyik sablonból és milyen értékkel jött (DT1053). Ez a feladat adja a mondatfajtánkénti javítás alapját: a mondat forrásának nyomát, a gyors próbát, a teljes mondatfajta-leltárt és a kész lapon futó hibafajta-kapukat. Javítást a lapon nem végez (az a Z20).

## 2. Hatókör

**Benne van.**
- (A) **Mondatforrás-nyom (Z17).** A generátor minden látható szövegdarab forrását feljegyzi: a sablonhívás kulcsát, a paraméterek kiírt értékét és értékosztályát (szám és lista: 0 / 1 / több), a hívó függvényt és a helyét a végső lapon (nézet, sor, oszlop). A kézi próza és az idézet is kap nyomot (a mezőjével, ill. a forrásával). A nyom a `Lathato` mellé kötve halad (a beágyazott sablon határa megmarad, bár a szegmensek összevonódnak), a lapíró és a lapot utólag átíró lépések (a mondatzáró pont, az idézet `*`-védelme, a tábla-oszlopbeli ismétlés jegyzetbe költöztetése) a nyomot is eltolják; a költöztetett vagy elvágott mondat jelet kap, az elkészült, de a lapra nem került hívás külön sorban áll. A nyom mellékfájlba kerül a lap mellé; a lap bájtra azonos.
- **Gyors próba (DT1064 (2)).** Egy parancs a három lapot (TEREMT-001, HAMART-001, ISTENTISZT-001) egy folyamatban generálja, a nyommal együtt, és csak a kész szövegen futtatja a hibafajta-kapukat; cél kb. 1,5–2 perc. Egy korábbi kimenettel bájtra összevethető.
- **Leltár (Z18).** Mondatfajta-leltár a három lap egyesített nyomából: sablonkulcs × értékosztály, előfordulás laponként, egy-egy példa a helyével; külön lista a várt, de meg nem jelenő mondatokról (a sablontábla meg nem hívott sorai, a lapra nem került hívások, és a számos paraméter meg nem látott 0 / 1 / több osztálya).
- (B) **Hibafajta-kapuk a kész lapon:** mondatkezdő számjegy (a Z16 kapujának kiterjesztése a tábla mondatszerű celláira is), a szám és a könyvrövidítés előtti rossz névelő („a 1Móz” → „az 1Móz”, „a 5.” → „az 5.”), nagybetűs névelő mondat közben, Strong-szám a szó helyett, ismétlés (közvetlen szóismétlés, azonos mondat egy szakaszban), egy- és nullaelemes számos mondat („száma 1; közülük 0 esetében”, „1 kapcsolat …, mind”), az adatról állító mondat („minden”, „csak” és hasonló) a szám igazolása nélkül (az integrátor kiegészítése, 2026-12-06, a szerkesztő kérésére, hogy semmi ne essen ki). A Tartalomjegyzékre, a Jelmagyarázatra és a Kolofonra is; a szótári idézet (BDB/Thayer) kivétel. Generálás nélkül is futtatható (a lap és a nyomfájl beolvasásával); a három lapon bukik, más motívum lapján jelez. Minden kapuhoz ismerten rossz és ismerten jó példa a tesztben.

**Nincs benne.** A hibák javítása (Z20); a lap átolvasása (Z19, friss olvasó); a kapuk bekötése a generálásba (BUKÁS a lapgenerálásban), mert a mai lapokon bukniuk kell; a teljes lapgen-tesztsor minden körben (csak a PR előtt egyszer, DT1064 (2)).

## 3. Lépések

1. A nyom a `szoveg.py`-ban, a lapíróban és a `munkaszo.tabla_jegyzetek`-ben; a nyomfájl író- és olvasómodulja (`lapgen/nyom.py`); a `fo.futtat` a lap mellé írja. Próba: a három lap bájtra azonos a main-en generálthoz.
2. Gyors próba (`eszkozok/lapgen_gyors_proba.py`), a gép sorában.
3. Hibafajta-kapuk (`lapgen/hibafajta.py`), tesztekkel; a gyors próba futtatja őket.
4. Leltár (`eszkozok/lapgen_leltar.py`) → `naplok/F266_leltar.md` (+ gépi tábla).
5. Tesztsor (gép sorában, kizárólagosan), CI, PR. ⛔ Tartalmi kérdés (mi kerül a lapra, mi hiba) az integrátorhoz.

## 4. Elfogadási feltételek

- A három lap mindkét nézete és az olvasási napló bájtra azonos a main-en generálttal (vagy a különbség indokolt elfogadási sorral).
- Minden látható lapkarakternek van nyoma (a leltár méri, a szám a jelentésben); a felülírt és az elmaradó hívás látszik.
- A gyors próba egy parancs, a mért ideje a jelentésben.
- A kapuk a három lap mai állapotán a talált helyekkel bukanak, ismert jó és rossz példán helyesen döntenek; a találatok a sablonkulcsot is megnevezik.
- A lapgen-tesztsorban nincs új bukás; a CI zöld a pusholt fejen.

## 5. Döntésnapló

A technikai döntések (a nyomfájl alakja, a kapuk pontos mintái) a jelentésben (DT920).
