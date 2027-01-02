---
feladat: 297
cim: A szellem és lélek (pneuma, pszükhé) motívumcikke, új prózával
kod: ANTROP001_CIKK
tipus: feladat
fazis: 1
modell: opus
sav: CONTENT
allapot: nem_indult
munka: ertelmezo
alap: d600c13d5
szerkeszto_szava: „Akkor az ANTROP egy új TASK a tervező tervezze meg az előzetes véleménye alapján.” / „elfogadva” (2026-12-23, chat, az integrátoron át)
merce_vakfolt: a zöld kapuk és az egyeztetett adat nem veszik észre, ha a próza gondolatmenete gyenge vagy unalmas, és az olvasó számára visszalépés; ezt csak a végső nézés ítélheti meg
kovetelmeny: [KOV-F297-1]
ad: az ANTROP-001 (szellem és lélek) új cikke, egy kézből írt prózával, a meglévő gyűjtésre és határra építve, a hatástörténet adataival, friss lappal, a szerkesztő végső nézéséig
kovetkezo: "Gazda: az AN1 előkészítés fut (a szerkesztő, 2027-01-02: „Igen, így menjen”). Te: az előkészítés után a nyolc hiányzó bemenetről és a hatástörténet költségéről döntesz (AS1)"
olvas: [IRANY.md, MUNKAMENET.md, adat/SEMA.md, naplok/F297_TERV_2026-12-23.md, naplok/F241_IRANYITAS.md, sablonok/9_PaRDeS_motivum_forras_sablon.md, sablonok/10_PaRDeS_U3_proza_prompt_sablon.md, sablonok/6_PaRDeS_lexikon_oldal_sablon.md, sablonok/KESZ_LAP_KOVETELMENY.md, motivumok/ANTROP-001.md, archivum/ANTROP-001/, "tematikus_lezart/ANTROP-001*", "tematikus_lezart/naplok/ANTROP-001*", adat/jeloltek.tsv, adat/elofordulasok.tsv, adat/motivumok.tsv, adat/kapcsolatok.tsv, adat/visszhang_megfelelok.tsv, adat/visszhang_tanuk.tsv, "naplok/F123_*ANTROP*", eszkozok/teljesseg_meres.py, eszkozok/proza_allitas.py, eszkozok/bizonyiteklap.py, eszkozok/visszhang/]
ir: [motivumok/ANTROP-001.md, "motivumok/naplok/ANTROP-001*", lexikon/ANTROP-001_TUDOMANYOS.md, archivum/ANTROP-001/, adat/jeloltek.tsv, adat/elofordulasok.tsv, adat/kapcsolatok.tsv, adat/motivum_kapcsolatok.tsv, adat/visszhang_megfelelok.tsv, adat/visszhang_tanuk.tsv, adat/vitatott_forrasok.tsv, adat/kozel_keleti_hatar.tsv, adat/tematikus_sajat_szo.tsv, adat/olvasoi_indoklasok.tsv, adat/bemenet_teljesseg_kivetelek.tsv, adat/proza_forras.tsv, adat/lap_befagyasztas.tsv, adat/lap_atnezesek.tsv, adat/kiadasok.tsv, adat/lap_hibaszam.tsv, naplok/BIZONYITEK_ANTROP-001.md, naplok/ERVNAPLO_ANTROP-001.md, naplok/BIRALAT_ANTROP-001.md, naplok/VITALAP_ANTROP-001.tsv, "naplok/ALLITAS_ANTROP-001*", "naplok/KIADAS_ANTROP-001*", naplok/ANTROP_FOLYT/, naplok/KI16_meres/lapmeres/, naplok/F123_teljesseg_ANTROP-001.tsv, "naplok/F297_*"]
fugg: []
nem_fugg: [123, 205, 239, 241, 243, 273, 274, 291, 292]
---

# F297_ANTROP001_CIKK_BRIEF.md — a szellem és lélek cikke

*FELADATOK #297 · Modell: opus · v1 · 2026.12.23 · a szerkesztő elfogadta a két önálló tervet (F241-D75)*

## 1. Cél

Az ANTROP-001 (szellem és lélek) új cikke. A próza nulláról, egy kézből készül; a gyűjtés, a 33 jelölt és a motívum határa marad (F241-D75, amely a D35 „Igen, nulláról” szavát a prózára szűkíti). A cikk a meglévő cikkírási menet szerint megy (F241-D72). Az `F123_MIGRACIO2_BRIEF.md` ANTROP-001-részét ez a brief váltja ki.

**Angolul is elkészül (2027-01-02, DT-F241cif):** a cikkhez a magyar próza után angol próza is készül ugyanabból az adatból, a KJV-vel (`naplok/TERV_CIKKIRAS_EGYSEGES_2026-12-28.md` 3. pont); a magyar cikk nem vár az angol generátorra.

## 2. Hatókör

**Benne:** az előkészítés (gépi keresés, Károli-háló, a hiányzó bemenetek), a hatástörténet adatai és az érvek, az új próza, a friss lap, a szerkesztő megállásai.

**Nincs benne:** a jelöltek döntéseinek és a határnak az újranyitása; új motívum-ID; kiadás a szerkesztő külön szava nélkül.

## 3. Lépések (⛔ a kötelező megállások)

A lépések gépi sorai az `adat/terv_lepesek.tsv` 297. szálán, a task-szerződések a `naplok/F297_TERV_2026-12-23.md` fájlban állnak; ez a brief nem ismétli őket.

| Lépés | Mi | Megállás |
|---|---|---|
| AJ1 | jel: a 241 KU24.1 kész | |
| AN1 | előkészítés; adattáblát nem ír | ⛔ AS1: a nyolc hiányzó bemenet és a költség |
| AN2 | a hatástörténet adatai, érvek, vitalap | ⛔ AS2: a vitalap, az új szöveg előtt |
| AN3 | új próza egy kézből, állítás-ellenőr, lektor | |
| AJ2 | jel: a 241 KU24.2 kész | |
| AN4 | ismételt keresés és egyeztetés, friss lap | ⛔ AS3: a szerkesztő végső nézése |

A laplépés (AN4) a 239 TE4, a 241 KU18.2 és a 241 KU20.1 lapmunkájával nem fut egyszerre.

## 4. Elfogadási feltételek

A lépéssorok `kesz_merce` oszlopa és a lenti követelmény-nyomvonal.

## Követelmény-nyomvonal

| Azonosító | Értelmezett cél | Kötelező korlát | Elfogadási feltétel | Bizonyíték |
| --- | --- | --- | --- | --- |
| KOV-F297-1 | az ANTROP-001 (szellem és lélek) új cikke: a meglévő gyűjtésre és határra új, egy kézből írt próza és friss lap | a 33 jelölt döntése és a motívum határa nem nyílik újra; a munka a kiadás után, a 241 KU24 jeleire indul; a megállásoknál a szerkesztő dönt | a lap generálható és kapuzöld, a próza és az adat egyeztetett, és a szerkesztő végső nézésének szó szerinti ítélete rögzítve | naplok/F297_TERV_2026-12-23.md, adat/terv_lepesek.tsv 297. szál, naplok/F297_jelentes.md |

## 5. Döntésnapló

- 2026-12-23: a szerkesztő: „A Károli a most futó tervbe. Ha jól értettem. Az ANTROP és a TEREMNT 2 új terv”.
- 2026-12-23: a szerkesztő: „elfogadva”, az ANTROP-001 és a TEREMT-001 két önálló tervére (F241-D75).
