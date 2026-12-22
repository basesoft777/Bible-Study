---
feladat: 262
cim: A szó eredetének közös kiolvasója (héber és görög) és külön alparancsa a lekerdez.py mellett
kod: SZOEREDET_KIOLVASO
tipus: feladat
fazis: folyamat
munka: folyamat
modell: sonnet
sav: SYSTEMS
allapot: lezarva
alap: c572d028
merce_vakfolt: a gépi teszt azt védi, hogy a kiolvasó a táblák mai tartalmából a mért számokat adja és nem ítél; azt nem, hogy egy kutató a forrásonként külön sorokból jól olvassa ki, mi a szó valódi eredete (a Strong és az OSHL néha ellentmond, és a címke csak „közös gyök”), és a görög lemma-kötés a homonim szavakat egybeteheti
szerkeszto_szava: „Minden együtt / két gépes” (2026-12-04, chat; DT1042; az indításra: „Igen, indítsd”)
ad: egy közös, determinisztikus kiolvasó függvény a szó eredetére (`eszkozok/szo_eredet.py`) és egy külön `lekerdez.py eredet <Strong>` alparancs, amely forrásonként külön sorban adja a Strong-származtatást, az OSHL-gyököt és -családot (héber), a Strong-, Thayer-, LSJ-eredetet és a lemma szerint kötött családot (görög), minden futásnál proveniencia-sorral
kovetkezo: "lezárva"
olvas: [eszkozok/strong_util.py]
ir: [eszkozok/szo_eredet.py, eszkozok/lekerdez.py, eszkozok/teszt_szo_eredet.py, naplok/F262_jelentes.md]
fugg: []
lezarva_osszegzes: "KU6-takarítás (2026-12-22): elkészült: eszkozok/szo_eredet.py létezik, eszkozok/lekerdez.py:434 cmd_eredet; PR #1015 (237a6576c). A brief és a FELADATOK.md állapotmezője elavult."
---

# F262_SZOEREDET_KIOLVASO_BRIEF.md — A szó eredetének közös kiolvasója

*FELADATOK #262 · Modell: sonnet · v1 · 2026.12.04 · nehéz kör (független ellenőr)*

## 1. Cél
A szó eredete a szó tulajdonsága, nem a motívumé: determinisztikus kiolvasás a `konkordancia/` tábláiból. A DT1042 szerint (Fable-válasz 1., 4., 5., 6. javaslat, `naplok/FABLE_VALASZ_NYELVI_HATTER_2026-12-04.md`) egy közös függvény készül, amelyet a `lekerdez.py` új alparancsa a kutatónak mutat, és amelyre a generátor-PR (P6b, külön session) később épül. A gyökcsalád **nem jelölt**: nem kerül a `jeloltek.tsv`-be, a kutatási módszer és a motívum határa nem változik (DT1041).

## 2. Hatókör
Benne:
- `eszkozok/szo_eredet.py`: `kiolvas(strong)` → forrásonként külön sorok (rangsor és alapértelmezett forrás nélkül); `szoveg(eredmeny)` → kiírható alak; a táblák útja felülírható a tesztekhez.
- **Héber:** (1) Strong-származtatás egy lépésben: a „from H…” származtatás, a „compare H…” külön „vö.” sor, az egyéb viszony (feminine of, the same as, corresponding to …) külön „egyéb hivatkozás” sor; a nyers Strong-szöveg szó szerint is áll. (2) OSHL-gyök (a BDB-azonosítóval) és -család (a gyök `etym_cel` tagjai, a Strong-számosak, a szó maga külön jelölve); a családtagok versszámmal (TAHOT-ban különböző versek), versek nélkül; a tulajdonnév (OSHL `Np`) jelölve, nem kiszűrve; a címke „közös gyök”.
- **Görög:** Strong-származtatás (nyers szöveg + a G-számos hivatkozások), Thayer-fej (a szócikk fejének zárójeles eredete), LSJ-fej (zárójeles eredet, különben „nem ad eredetet”), és a család szótári alak szerint kötve (ékezet és kisbetű nélkül normalizált lemma: a szó lemmája és a Strong-eredet G-számmal megnevezett lemmái szerint; az összetett szavak, amelyeknek az eredete nem önálló Strong-szám, megmaradnak a családban), egyforrásúként jelölve (görögül nincs OSHL-megfelelő).
- Forráshallgatás kiírva („… nem negatív lelet”): üres Strong-származtatás, OSHL-család nélkül, a Thayer/LSJ-fej zárójelének hiánya.
- `lekerdez.py eredet <Strong>` külön alparancs; a `scan` kimenete **bájtra nem változik**; minden futás egy `proveniencia:` sort ír, amelyet a meglévő `--naplo ID --lepes B4` az `adat/auditok.tsv`-be visz.
- `eszkozok/teszt_szo_eredet.py`: a négy ANTROP-szóra (H2416, H5315, G4151, G5590) és a tehómra (H8415); a számok a `naplok/FABLE_VALASZ_NYELVI_HATTER_2026-12-04.md` és a `naplok/GYOKKOTES_AR_MERES_2026-12-04.md` mérései (saját vers: 449, 683, 351, 96, 35; OSHL-család tag / új vers: H2416 6 / +254, H5315 2 / +3, H8415 1 / +0), és a `scan` versszámával egyező.
- Az `eredet` alparancs a B4 sor parancslistájába (`MUNKAMENET.md`) a lezáráskor, külön lépésben kerül; ebben a PR-ban nincs.
Nincs benne: a generátor (`eszkozok/lapgen/`) és a szerepmátrix; az olvasó szókártyája (`olvaso_szerver/lekerdezesek.py` 902. sor: későbbi összevonás, külön tétel); a BDB.lexicon-sorrendű heurisztika (elvetve, `naplok/GYOKKOTES_AR_MERES_2026-12-04.md` 1.); a gyökcsalád jelölttéválása; a Strong-lánc családja (a Fable mérése szerint zajos, a blokk egy lépést ad); új döntés a motívum határáról.

## 3. Lépések (⛔ a kötelező megállások)
1. A kiolvasó és a tesztek megírása; futtatás a mért számokkal.
2. ⛔ Ha a kimenetbe tartalmi kérdés kerül (mi kerüljön ki, mi hiba, a brief határa): megállás; a kérdés a záró üzenet első mondata, a teljes szöveg a `naplok/`-ban, pusholva.
3. `python eszkozok/push_elott.py --reszleges` a venv Pythonjával, gépsoron; push; PR a main-re; független ellenőr; `naplok/F262_jelentes.md`.

## 4. Elfogadási feltételek
- A teszt zöld; a számok a fenti mérésekkel egyeznek, vagy a jelentés megnevezi az eltérés okát.
- A `scan` kimenete a négy ANTROP-szóra bájtra azonos a változtatás előttivel.
- Nincs `csv` modul; a fájl UTF-8 `reconfigure` wrapperrel indul.
- PR zöld CI-vel; független ellenőri jelentés; a jelentés első tartalmi sora a mért lelet, számmal.

## 5. Döntésnapló
- 2026-12-04 (szerkesztő, az integrátor közvetítésével): „Minden együtt / két gépes” (DT1042); a gyökcsalád nem jelölt (DT1041).
- 2026-12-04 (session, technikai): a lépéskód `B4` (a meglévő `NAPLO_LEPESEK`), új kód nem kell; a „from” és „compare” szétválasztása a Strong-szöveg elemzésében áll.
