# C5: a hibafajta-kapuk találatai a team-ág kimenetén (TEREMT-001 2, HAMART-001 4, ISTENTISZT-001 4)

Futás: `eszkozok/lapgen_gyors_proba.py --csak-kapu --kimenet <scratchpad>/lapok_uj` (csak olvas). A zajos detektorok (ISMETLES, ALLITAS_SZAM) nem számítanak a bukásba. Régiség-próba: ugyanaz a kapu a régebbi kimeneten (`~/.pardes/gyors_proba`: 39/227/32 találat; `~/.pardes/merok_gyors`: a team-ág korábbi futása, ugyanaz a 2/4/4) és a kiadott lapokon (11/190/119; a szerkezet régi, a mondatok nem azonos szövegűek).

Eredmény: **0 új, 10 régi.** Mindegyik hibafajta ugyanabban a cellában akadt el a `gyors_proba` régebbi kimenetén is.

| lap:sor | fajta | kulcs | régi helye |
|---|---|---|---|
| TEREMT-001:140 | SZAMKEZDET | d13.bent.miert.egy („43 igehely; közülük egy több verset fog át.”) | régi 140 `d13.bent.miert` („43 igehely; egyes hivatkozások több verset fognak át.”): ugyanaz a cella, a mondat a team-ágon szebb, de számmal kezdődik |
| HAMART-001:139 | SZAMKEZDET | d13.bent.miert („49 igehely; közülük 6 több verset fog át.”) | régi 139, azonos kulcs |
| ISTENTISZT-001:139 | SZAMKEZDET | d13.bent.miert.egyverses („20 igehely, mindegyik egyetlen vers.”) | régi 139, azonos kulcs |
| TEREMT-001:1078 | SZAM_EGYEZTETES | s8.lelet.egy.nyitott („további 1 kapcsolat megítélése nyitott”) | régi 1072 `s8.lelet.nyitott` |
| HAMART-001:2373 | SZAM_EGYEZTETES | s5.osszesites.eset.eltero („1 eltérő eset, továbbá 20 eset…”) | régi 2376, azonos kulcs |
| HAMART-001:3004 | SZAM_EGYEZTETES | s8.lelet.egy.nyitott | régi 2995 `s8.lelet.nyitott` |
| HAMART-001:3046 | SZAM_EGYEZTETES | s9.usz.bevezeto.tematikus („családok száma 2; közülük 1 esetében…”) | régi 3037, azonos kulcs |
| ISTENTISZT-001:1112 | SZAM_EGYEZTETES | s5.osszesites.eset.minusz („1 görög megfelelő nélküli eset”) | régi 1132, azonos kulcs |
| ISTENTISZT-001:1377 | SZAM_EGYEZTETES | s7.alat.indoklas_nelkul („1 esetében ez a szócikk nem közöl…”) | régi 1399, azonos kulcs |
| ISTENTISZT-001:1423 | SZAM_EGYEZTETES | s9.usz.bevezeto.szopar.nulla | régi 1445 `s9.usz.bevezeto.szopar` |

Fajtánként: SZAMKEZDET 3, SZAM_EGYEZTETES 7. A ma kiadott lapokon e mondatok szó szerint nem találhatók (a kiadott TEREMT-001/ISTENTISZT-001 szerkezete régi), ezért a „régi” itt a régebbi generált kimenetet jelenti, nem a kiadott lapot.

Megjegyzés: a `gyors_proba` régebbi kimenetén a kapu sokkal több találatot adott (HAMIS_MASIK, STRONG_SZO, BDB_PELDA_CIMKE stb.); a team-ág ezeket már nem adja, azaz a team-ág javított, újat nem hozott. Az ISMETLES (TEREMT 11, HAMART 24, ISTENT 14 köré) és ALLITAS_SZAM (13) zajos detektor, nem számít.
