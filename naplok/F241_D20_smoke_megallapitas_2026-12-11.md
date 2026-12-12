# F241-D20 — a friss smoke maradékának tételes megállapítása

**Dátum:** 2026-12-11  
**Hatókör:** a TEREMT-001, HAMART-001 és ISTENTISZT-001 legfrissebb külső előnézete; a kiadott `lexikon/` lapokhoz nem nyúltam.  
**Bemeneti jegyzék:** `D:/Claude/Bible-Study/D20-nem-bdb-final-20261211-smoke-latest.tsv` (96 jelzéssor, köztük zajosak).  
**Futtatás:** `python eszkozok/lapgen_gyors_proba.py --csak-kapu --kimenet D:/Claude/Bible-Study/D20-nem-bdb-final-20261211 --tsv D:/Claude/Bible-Study/D20-nem-bdb-final-20261211-smoke-latest.tsv`.

## Eredmény

A kapu 10 nem zajos jelzést ad: TEREMT 2, HAMART 4, ISTENTISZT 4. A kilépési kód 1 maradt. Ez a detektor jelzésszáma, nem a lapon lévő igazolt hibák száma.

| Lap, sor, sablon | Jelzés és kimenet | Megállapítás |
|---|---|---|
| TEREMT, 140, `d13.bent.miert.egy` | `SZAMKEZDET`: „43 igehely; közülük egy több verset fog át.” | A számkezdet detektora helyesen észleli, hogy a cella számjeggyel indul. A `43` és az „egy több verset fog át” a D12/D13 számításából jön; tartalmi hibát nem igazol. |
| HAMART, 139, `d13.bent.miert` | `SZAMKEZDET`: „49 igehely; közülük 6 több verset fog át.” | Ugyanez a tipográfiai jelzés; a 49 és 6 az ellenőrzött D12/D13 bontásból származik. Tartalmi hiba nem igazolt. |
| ISTENTISZT, 139, `d13.bent.miert.egyverses` | `SZAMKEZDET`: „20 igehely, mindegyik egyetlen vers.” | Ugyanez a tipográfiai jelzés; a forrásbeli számolás és a valós adatos teszt igazolja a 20 egyverses helyet. Tartalmi hiba nem igazolt. |
| TEREMT, 1078, `s8.lelet.egy.nyitott` | `SZAM_EGYEZTETES`: „egy: közös igehely”; „további 1 kapcsolat megítélése nyitott”. | Helyes: az „egy” a látható, már meglevő kapcsolatot, a „további 1” a nyitott kapcsolatot számlálja. |
| HAMART, 2373, `s5.osszesites.eset.eltero` | `SZAM_EGYEZTETES`: 1 eltérő eset, továbbá 20 eset a szópár összefüggésében. | Helyes: az 1 és a 20 külön kategóriákra vonatkozik. |
| HAMART, 3004, `s8.lelet.egy.nyitott` | `SZAM_EGYEZTETES`: egy közös hely, további 1 nyitott kapcsolat. | Helyes: a már létező közös hely és a nyitott kapcsolat két külön mennyiség. |
| HAMART, 3046, `s9.usz.bevezeto.tematikus` | `SZAM_EGYEZTETES`: két szócsalád, közülük 1-nél azonos a Vulgata latin szócsaládja. | Helyes: az 1 a két szócsalád részhalmazából választ ki egyet; nem a többes állítmány alanya. |
| ISTENTISZT, 1112, `s5.osszesites.eset.minusz` | `SZAM_EGYEZTETES`: 1 görög megfelelő nélküli eset. | Helyes, egyes számú érték és esetmegnevezés. |
| ISTENTISZT, 1377, `s7.alat.indoklas_nelkul` | `SZAM_EGYEZTETES`: a kapcsolatok közül 1 esetében nem közöl adatot a szócikk. | Helyes: az „1” egy kapcsolat eseteire vonatkozik. |
| ISTENTISZT, 1423, `s9.usz.bevezeto.szopar.nulla` | `SZAM_EGYEZTETES`: 1 görög szócsalád; a Vulgata egyiknél sem használ azonos családot mindkét szövetségben. | Helyes: az egyetlen szócsaládot a „sem” tagadott állítás követi; nincs többes-egyes egyeztetési hiba. |

## Következtetés és folytatás

A hét `SZAM_EGYEZTETES` találat álpozitív, mert a szabály közeli számokat és kvantorokat talál, de nem vizsgálja, milyen nyelvtani állításhoz tartoznak. A három `SZAMKEZDET` valódi tipográfiai jelzés a detektor saját feltétele szerint, de nem bizonyít adat- vagy tartalmi hibát. A jelzések elnémítására nem változtattam a generátoron, a sablonokon vagy a detektoron.

A korábbi öt névelőhiba nincs benne a friss listában. A másik párhuzamos, nem BDB-s forrás→modell→megjelenítés audit sem talált új, bizonyított gyökérhibát: a T:853 korábbi esete javítva van, az I:1423 jelenlegi mondata részleges egyezést ír le és a „mindenütt” állítása igaz. A mostani 10 maradék tehát nem új javítási cél.

Következő javítást új, forrással igazolt hiba alapján válasszunk. A smoke eredménye külön marad a D20 teljes adattáblás okonkénti mérésétől és a lap-hatásmutatótól. *Proveniencia: scope=három friss, külső próbalap összes nem zajos smoke-találata | forras=F266 TSV, generált mondatsorok és hívott sablonok; D12/D13 valós-adat tesztek; párhuzamos read-only nem BDB audit | ts=2026-12-11.*
