# Mérők és kapuk vonala — kontextus-felmérés (2026-12-12, Sonnet-alágens, csak olvasott)

Ág: `claude/f241-d20-merok-kapuk-7299b2`, HEAD `66baab292` (pusholva, új commit nincs). Kódváltozás nem történt.

## Kódhelyek
- `eszkozok/hibaok_szamlalo.py`: ok = `szamol_<ok>()` → `(tabla_db, lap_db, peldak)`; `REGISZTER` :418–426; kimenet `ir_egy_ok` :458–478 (az utolsó egész a mért érték, folt-kapu ezt olvassa).
  - `szotari_jel` :158–192: `forras.count(m)` részsztring (:188), minták :66 (`ᵐ5 ᵑ6 Kt Qr Jastr We Dy`); a lapoldal (`minta_db` :112–122) szóhatáros → két definíció. `elavult` sor-szűrés nincs.
  - `pontcim` NotImplementedError :197; `sece_homonim` :408.
  - Teszt: `eszkozok/teszt_hibaok_szamlalo.py` (CI `ellenorzes.yml:597`).
  - `adat/hibaokok.tsv`: oszlopok `ok_id, leiras, lanc_pont, szamlalo, elotte, utana, allapot, proveniencia`; `szotari_jel` :17 (utana=7645), `pontcim` :13, `sece_homonim` :14.
- Nyom-csonkítás: `eszkozok/lapgen/szoveg.py:646`, konstans `_NYOM_ERTEK_HOSSZ = 200` :652.
- `eszkozok/lapgen/hibafajta.py`: `_igehely_elemek` :639–660 (`split(', ')`, pontosvesszőt nem bont); `IGEHELY_SORREND` :663–684; `IGEHELY_KONYV` :694–705 (`_KONYV_NEV_RX` :688, csak az elem eleje). Teszt: `eszkozok/lapgen/tesztek/teszt_hibafajta.py` :523, :558.
- Kettőzött mondat: már van `ISMETLES` detektor (`hibafajta.py` ~:416, `_mondat_ismetlesek` :1541), de `lapgen_gyors_proba.py` `ZAJOS` → nem bukik. Új kapu: szűkített, nem zajos FAJTA a `hibafajta.py`-ban (a `eszkozok/ellenorzes/kis_kapuk.py` diff-kapu, nem lapkapu). NB: a `hibafajta.py` a fájlhatár szerint a mi írási területünk.
- `eszkozok/folt_szamlalo.py` `OKOK` :319; SECE-HEBER-BETUCSERE :243–282.
- Régi kimenetek a kapu-teszthez: kettőzés `D:/Claude/Bible-Study/D20-generator-final-20261212/lexikon/ANTROP-001_TUDOMANYOS.md:1277,1281` (javítás `fd3100803`); 4.2 ellentmondás `D:/Claude/Bible-Study/D20-generator-s8-20261212/lexikon/ANTROP-001_TUDOMANYOS.md:780` (javítás `7246e08e3`). Javított négy előnézet: `D:/Claude/Bible-Study/D20-generator-g2-20261212/`.
- B19: `naplok/F218_referencia.tsv:6` = `34446858…`, 25 775 792 bájt; a mai fájl `c6c2d6b9…`, 25 775 911 bájt (+119). Menet: HAMART-001 generálás (gépsor), `python eszkozok/lapgen/regresszio.py --id HAMART-001 --uj <dir>`; bájtegyezésnél külön commit (F218a 8.1; minta `ee0f2f011`).
- `bdb_jelek.tsv`: oszlopok `jel, feloldas, csoport, proveniencia, olvasoi`; `We` van (:31), `Dy` és `Jastr` nincs. :4 szerint a BDB-rövidítésjegyzék nincs a repóban → forrás nélkül hiányként jelölendő, nem kitöltendő.

## Az integrátor döntései (2026-12-12, a nyitott kérdésekre)
1. A kettőzött mondat: új, szűkített, nem zajos FAJTA a `hibafajta.py`-ban (ugyanazon szakaszblokkon belül, szó szerint azonos mondat), a meglévő zajos `ISMETLES` mellett. Regressziós teszt a régi ANTROP 8. szakaszos kimenettel (`D20-generator-final-20261212/lexikon/ANTROP-001_TUDOMANYOS.md:1277,1281`).
2. Dy/Jastr: webes forrás kereshető a BDB rövidítésjegyzékéhez (a közkincs BDB-kiadás előszava, ill. rövidítéslistája, pl. archive.org-szken). Csak elsődleges forrásból, URL-lel és oldalszámmal, proveniencia-sorral; egyértelmű feloldás nélkül hiányként jelölendő.
3. Az ág (`claude/f241-d20-merok-kapuk-7299b2`) a helyes alap; a `7246e08e3` és az `fd3100803` benne van.
4. Az 5. pont (B19-regresszió) lapgen-futása a VPS-en, annak gépsorában; a 6. pont: SECE-HEBER-BETUCSERE szűkítése (`folt_szamlalo.py:243-282`), S1-réteg kizárása, י/ו és ת/ה csak teljes adaton igazolva (minta: `C:\Users\bases\AppData\Local\Temp\claude\s\172081549283\scratchpad\sece_betucsere\`).
