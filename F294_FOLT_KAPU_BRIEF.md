---
feladat: 294
cim: A folt-kapu és a teljes szabály — javítósor csak okhoz kötve, számlálóval igazolva
kod: FOLT_KAPU
tipus: feladat
fazis: folyamat
munka: folyamat
modell: sonnet
sav: SYSTEMS
allapot: lezarva
ag: claude/f294-folt-kapu
alap: 0744310a
merce_vakfolt: a kapu csak azt nézi, hogy az új javítósor okhoz kötött-e és az ok számlálója ki van-e töltve; azt nem fogja meg, ha a számláló hamisan keveset számol, ha a generátor valójában nem javult, és a kapu előtti régi foltokat sem nézi
szerkeszto_szava: „de én sosem ezt kértem , hanem hogy a generátor javuljon” / „Igen, vidd be” (2026-12-10, chat az integrátoron át)
ad: a javítótáblák és kódbeli javítószótárak új sora csak okhoz kötve, számlálóval igazolva mehet be (E49), és a szabály egy helyen áll, a mért kárral
kovetkezo: "lezárva: a PR #1170 mergelve (2026-12-10, gépi lezárás: eszkozok/brief_lezaras.py)"
olvas: [CSAPDAK.md, adat/SEMA.md, eszkozok/ellenorzes/szabalyok.py, eszkozok/ellenorzes/futtat.py, eszkozok/push_elott.py, .github/workflows/ellenorzes.yml, adat/szotar_hu_javitas.tsv, adat/thayer_forras_javitas.tsv, archivum/bdb_egyreteg/bdb_forras_javitas.tsv, adat/bdb_igehely_javitas.tsv, adat/lsj_forras_javitas.tsv, adat/lxx_strong_javitas.tsv, adat/kiejtes_kivetelek.tsv, adat/kiejtes_heber_kivetelek.tsv, konkordancia/Karoli_versmegfeleltetes_javitas.tsv, eszkozok/lapgen/, eszkozok/szoto/hibrid.py]
ir: [adat/hibaokok.tsv, adat/javitosor_ok.tsv, adat/SEMA.md, eszkozok/folt_kapu.py, eszkozok/teszt_folt_kapu.py, eszkozok/ellenorzes/szabalyok.py, eszkozok/ellenorzes/futtat.py, eszkozok/push_elott.py, .github/workflows/ellenorzes.yml, CSAPDAK.md, naplok/F294_jelentes.md, dontesek/uj/f294-folt-kapu.md]
fugg: []
nem_fugg: [123, 133, 240, 241, 249, 275, 282, 291, 292]
---

# F294_FOLT_KAPU_BRIEF.md — a folt-kapu és a teljes szabály

*FELADATOK #294 · Modell: sonnet · v1 · 2026.12.10 · az integrátor (local_4ac5f7b6) indító üzenetéből, a szerkesztő „Igen, vidd be” szavára · **becslés** (manual): 1–2 session-óra*

## 1. Cél

A szerkesztő többször kérte, hogy a generált és adathibát az okán (generátor, tábla) javítsuk, ne laponként foltozzuk. 2026-11-03: „ez nagy hiba” (a BDB-hibát kézi sorokkal foltoztuk a generátor helyett). A szabály a 2026-11-30-i F243 karcsúsításkor kiesett (a tanulságfájl sorplafonja; az ellenőrzés a szabály nevét grep-pelte, nem a tartalmát). Utána a 12-09-i mérce (DT1123, DT1126: a három próbalapon látható helyek száma) és a helylistás briefek laponkénti foltozásra ösztönöztek: éjjel 7 egyedi Thayer-javítósor, egy SECE-javítás egy helyre, kézi B78-sorok kerültek be. A szerkesztő 2026-12-10: „de én sosem ezt kértem , hanem hogy a generátor javuljon”; „több mint egy hete ezt kértem , miért nem ezt történt?”; a javaslatra (kapu + a teljes szabály egy kis PR-ban): „Igen, vidd be”.

## 2. Hatókör

**Benne van:** a javítótáblák és kódbeli javítószótárak leltára; két új tábla (`adat/hibaokok.tsv`, `adat/javitosor_ok.tsv`) a SEMA-leírással; az E49 kapu tesztjével; a szabály egy helyen (`CSAPDAK.md`); a döntésfájl.
**Nincs benne:** a javítótáblák sémájának változtatása (a VPS-en a gazda 9, `claude/f241-okonkent`, okonkénti számlálóval javít ezekben a táblákban: vele közös fájlt nem írunk); a régi javítósorok visszamenőleges bekötése; a prózajavítás (`adat/lap_javitasok.tsv`, `/lap-javit`); a tanulságfájl (memória), azt az integrátor igazítja.

## 3. Lépések

1. **Leltár:** a javítótáblák és kódbeli javítószótárak listája (legalább: `adat/szotar_hu_javitas.tsv` (B78), `thayer_forras_javitas.tsv`, `bdb_forras_javitas.tsv`, `bdb_igehely_javitas.tsv`, `lsj_forras_javitas.tsv`, `lxx_strong_javitas.tsv`, `kiejtes_kivetelek.tsv`, `kiejtes_heber_kivetelek.tsv`, a `karoli_szotari_alak` kivételei, és az `eszkozok/lapgen/` `*_JAVITAS`/`*_KIVETEL` szótárai, pl. `_SECE_JAVITAS`).
2. **Új tábla:** `adat/hibaokok.tsv` (ok_id, leiras, lanc_pont: nyers|konverzio|tabla|generator, szamlalo: a parancs, amely az ok összes előfordulását a teljes adaton/minden generált lapon számolja, elotte, utana, allapot: nyitott|kesz|egyedi, proveniencia) és `adat/javitosor_ok.tsv` (tabla, kulcs, ok_id); a javítótáblák sémája NEM változik; SEMA-leírás mindkettőhöz.
3. **Kapu** (új E-szám, a `push_elott.py`-ban és a CI-ben, a meglévő kapuk mintájára, a változott fájlokra): a diffben új sor bármely leltározott javítótáblában (vagy új kulcs egy javítószótárban) csak akkor mehet be, ha a `javitosor_ok.tsv`-ben ok_id-hez kötött, és az ok a `hibaokok.tsv`-ben kitöltött számlálóval és `utana` értékkel áll; `egyedi` állapotú oknál a számláló `elotte` értéke legfeljebb a kötött sorok száma. Hatály: a kapu merge-e utáni új sorok (a régi sorokat nem kell visszamenőleg bekötni). Teszt: `eszkozok/teszt_folt_kapu.py` (jó és rossz eset). A számlálót a kapu nem futtatja, csak `--futtat` kapcsolóval.
4. **A szabály egy helyen** (`CSAPDAK.md` új szakasz, a „Hol áll egy szabály” listába is), a mért kárral (a 11-03-i BDB-eset, a 12-09/10-i éjszakai foltok) és a kiesés okával (F243); a szerkesztő mondatai szó szerint.
5. **Döntésfájl:** `dontesek/uj/f294-folt-kapu.md`, helyőrző DT1144; forrás: „szerkesztői döntés (a szerkesztő, 2026-12-10: „Igen, vidd be”)”.
6. **Zárás:** `push_elott.py`, commit tétel-azonosítóval UTF-8 fájlból, push, PR; a PR-törzs első sora `Mérce: … · Állapot: … · Következő: merge · Akadály: …`. A merge az integrátoré.

## 4. Elfogadási feltételek

- Az E49 a `futtat.py`-n át a CI-ben és a `push_elott.py`-ban fut; a teszt a jó és a rossz esetet is méri.
- A `szabalyok.py --kapulista` blokk (SEMA 3.11) naprakész; a `push_elott.py --ci-egyezes` rendben.
- A szabály egyetlen helyen áll szövegesen; máshol csak hivatkozás.

## 5. Döntésnapló

- DT1144 (`dontesek/uj/f294-folt-kapu.md`): a folt-kapu és a szabály helye.
