---
feladat: 263
cim: A szó eredete a lapon (Nyelvi háttér, héber és görög): szerepmátrix, forrásonkénti kiírás a kiolvasóból, gépi kapu; a B47 rövid LXX-útvonal elfogadása
kod: SZOEREDET_GENERATOR
tipus: feladat
fazis: folyamat
munka: folyamat
modell: sonnet
sav: SYSTEMS
allapot: lezarva
alap: 237a6576
merce_vakfolt: a gépi kapu azt méri, hogy a kiolvasó eredetállítása a lapon megjelenik vagy a hallgatás kiíródik; azt nem, hogy a lapon álló eredetsor a szó valódi eredete (a Thayer- és LSJ-fej zárójel-kinyerése heurisztika, a szűrő a zajt csökkenti, a hamis negatívot nem látja), és hogy a szerkesztő olvasója a „közös gyök” és a „származik” különbségét érti
szerkeszto_szava: „igy legyen , de mérjük be milyen hatással lehet az antropra” / „A generátor fogadja el” (2026-12-04, chat az integrátoron át)
ad: a lapgenerátor a Nyelvi háttér szerep alatt szavanként, forrásonként külön sorban kiírja a szó eredetét a kiolvasóból (Strong-származtatás mindkét nyelven; héberül BDB-etimológia; görögül Thayer és LSJ, ha eredetet ad), a hallgatást jelöli; gépi kapu a kimaradt eredetállításra; a generátor a `LXX_OS/<fájl>` forrássort is elfogadja
kovetkezo: "lezárva"
olvas: [eszkozok/szo_eredet.py, adat/szotar_szerepek.tsv, naplok/F262_jelentes.md, naplok/NYELVI_HATTER_ANTROP_HATAS_2026-12-04.md]
ir: [eszkozok/lapgen/, eszkozok/szo_eredet.py, adat/szotar_szerepek.tsv, adat/SEMA.md, RENDER_BRIEF.md, adat/lapgen_bemenetek.tsv, adat/lapgen_sablonok.tsv, adat/olvasoi_nevtabla.tsv, dontesek/uj/szoeredet-generator-2-b911fe.md, naplok/F263_atado_2026-12-04.md, naplok/F263_jelentes.md]
fugg: []
lezarva_osszegzes: "KU6-takarítás (2026-12-22): elkészült: PR #1018 (9669db7bb); naplok/F263_jelentes.md; a friss lapokon megjelennek az eredetsorok (pl. ANTROP-001_TUDOMANYOS.md:693). A brief és a FELADATOK.md állapotmezője elavult."
---

# F263_SZOEREDET_GENERATOR_BRIEF.md — A szó eredete a lapon

*FELADATOK #263 · Modell: sonnet · v1 · 2026.12.04 · nehéz kör (`/code-review high`, független ellenőr)*

## 1. Cél
A DT1040 szerint a „Nyelvi háttér” szerep forrása mindkét nyelven a Strong-származtatás, mellé héberül a BDB-etimológia, görögül a Thayer (ha ad eredetet) és az LSJ (ha releváns). A lapon a szó eredete forrásonként, forrásjelöléssel áll, a hallgatás és az eltérés látszik (nem csend; `CLAUDE.md` 3. szabály). A tartalmat a F262 kiolvasója adja (`eszkozok/szo_eredet.py`), a generátor nem számol újra.

## 2. Hatókör
Benne:
- a) `adat/szotar_szerepek.tsv` két „Nyelvi háttér” sora; `adat/SEMA.md` 2.13 és `RENDER_BRIEF.md` D14 hivatkozása igazítva.
- b) a lapon szavanként a szó eredete a kiolvasóból; a Thayer- és LSJ-sor csak gépi szűrővel és teszttel kerülhet a lapra; ahol a szűrő nem tiszta, hallgatás áll, nem zaj; az elöljárószó-családok (pl. G1537) a lapon szűrve. A szűrő technikai döntés, a jelentésbe.
- c) gépi kapu mindkét nyelvre: kimaradt eredetállítás jelzés, nem csend.
- d) B47: a kézi forrássor `forras=LXX_OS/<fájl>` alakját a generátor ugyanannak a jegyzékbeli bemenetnek fogadja el, mint a `konkordancia/LXX_OS/<fájl>`-t; a puszta könyvtár (`LXX_OS/`) továbbra is BemenetHiba. Döntéssor helyőrzővel.
- Hatásmérés: a három lap (ISTENTISZT-001, TEREMT-001, HAMART-001) újragenerálása, régi és új mondat a jelentésben; az ANTROP-001 négy szavára (H2416, H5315, G4151, G5590) mérés, a lapot nem commitoljuk.
Nincs benne: a BDB-gyökfejléc Strong-szócikkhez kötése (külön adatlépés, a szerkesztő döntése); a TEREMT-001 prózája (DT1039); az ANTROP-001 írása (P6); a befagyasztott motívumok régi adata; a kiolvasó új tartalma (csak szűrőt kap, ha a lapon a zaj ezt kívánja).

## 3. Lépések (⛔ a kötelező megállások)
1. a)–d) megvalósítása teszttel.
2. ⛔ Tartalmi kérdésnél (mi kerül a lapra, a brief határa) megállás: a kérdés a záró üzenet első mondata, a teljes szöveg a `naplok/`-ban, pusholva.
3. A három lap újragenerálása a VPS `~/py311`-ével; a visszaesés-kapu minden változásra indokolt elfogadási sort kér.
4. `push_elott.py` a venv Pythonjával, gépsoron; push; PR; `/code-review high`; független ellenőr (egy kör, egy javítókör); `naplok/F263_jelentes.md`.

## 4. Elfogadási feltételek
- A lapgen-tesztsorban nincs új bukás; a b) szűrő és a c) kapu tesztje, a d) mindkét alakra.
- A három lap változása soronként indokolt; az ANTROP-mérés a jelentésben.
- A jelentés első tartalmi sora a mért lelet, számmal. PR zöld CI-vel.

## 5. Döntésnapló
- 2026-12-04 (szerkesztő, az integrátor közvetítésével): DT1040 (a), DT1042; B47: „A generátor fogadja el”.
