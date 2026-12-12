# D_bdb — A) BDB-KONYVFELOLDAS (317) lelet

scope=BDB-KONYVFELOLDAS számláló (eszkozok/folt_szamlalo.py ok_bdb_konyvfeloldas) × naplok/BDB_KONYVFELOLDAS_csere.tsv × TAHOT_kivonat + Macula_heber (bdb_konyv_javit.macula_betolt/tahot_betolt) | forras=a repó adata és kódja, saját szkriptek (scratchpad a1–a7.py) | ts=2026-12-12

(B és C: a koordinátor szűkítése miatt nem készült; nincs leletem.)

## 1. A javaslattábla
- `naplok/BDB_KONYVFELOLDAS_csere.tsv` (F46, 1032 adatsor; a `dt_f46` oszlop a döntés) és `naplok/BDB_KONYVFELOLDAS_kezi.tsv` (kézi lista, 779 sor, N-F46a). Döntés: DT-F46 (DONTESEK.md:88) + két kiegészítés.
- dt_f46 állapotok a csere.tsv-ben: `csere` 253, `kezi (...)` 72, `—` (nincs döntés/nincs javaslat) 707. Elvetett állapot nincs.
- A számláló: minden nem-csere sor, amelynek hibás hivatkozása a magyar BDB-szövegben (B78-cserékkel) áll: 317.
- A csere sorok javítása a magyar szövegben: adat/szotar_hu_javitas.tsv (F241-D19-BDBHIV, 322 javítósor); a forrásban: bdb_forras_javitas.tsv `hivatkozas` (4072 javitva) — pl. H0056 „1Sám 3:26” csere sor, javítva. A 640 → 317 ezzel hullt le.

## 2. A 317 bontása (saját mérés)
- 317 = 283 nem létező hivatkozás + 34 létező hivatkozás.
- Nem létező (valódi forráshiba: OCR/számjegy- vagy könyvrövidítés-hiba: pl. „Joel 4:30”, „1Ki 61:7”, „Gen 81:48”): 240 vers_tullepes + 34 psi_maradek + 1 fejezet_tullepes (nincs egyedi jelölt: 275) és 8 (7 vers_tullepes + 1 fejezet_tullepes) egyedi javasolt jelölttel.
- Létező hivatkozás (34): 8 osszeolvadt_alak (a „32Chr 35:9”-féle listaszám-tapadás; a forrásvers létezik, a Strong benne áll: a hely HELYES), 25 mas_konyv_ervenyes_fejezettel, 1 egyéb. Ezek közül bizonyított álpozitív: 8 osszeolvadt + H5553 1Sám 23:28 ×2 (Szela-hammahlekot, a BDB „compare 23:25”) + H6040 2Sám 16:12 ×2 (Kt/Qr-hely) = 12; további ~22 létező hely (pl. Exod 29:28, Exod 20:23, Lev 2:15, Eccl 12:14, 2Kin 9:14) sem bizonyított hiba (a Strong-próba hiánya nem hiba-bizonyíték).
- Egyedi javasolt jelölt (24 sor): 14 „más könyv érvényes fejezettel” (a forráshely is létezik: a javaslat gyanús, ld. álpozitív) + 8 nem létező helyre. A 8-ból a Strong-próba mind „nem szelektív”/gyenge (H3808 „nem”, H4480 „-ból”: bármely versben áll) → közepesnél alacsonyabb bizonyosság.
- Valódi hiba tehát: 283. Determinisztikusan javítható (egyedi, igazolt jelölt): legfeljebb a 8, és azok bizonyossága is `kezi`. A maradék 275-nél több egyenrangú jelölt vagy egyik sem („tobb egyenrangu jelolt”, „nincs olyan konyv/vers…”): nincs determinisztikus javítás.

## 3. Gyökér és javítási pont
- Ok kétféle: (a) a BDB-forrás (DictBDB.json → konkordancia/BDB_teljes_unabridged.tsv) nyomtatási/OCR/átírási hibája a hivatkozásban (számjegy, rövidítés) — ez a 283; (b) a számláló túl tág: a hely LÉTEZIK, a forrás helyes → ez a 34, a számláló hibája, nem adathiba.
- Javítási pont: a számlálót a létező hivatkozásokra szűkíteni (csak nem létező vers/fejezet számítson hibának; a 12 bizonyított álpozitív és a létezők kerüljenek ki), a 8 egyedi jelöltet szerkesztői döntés után a `hivatkozas`/`hivatkozas_kezi` úton (bdb_forras_javitas.tsv, forras_javit.py) + szotar_hu_javitas.tsv-be; a 275 nem javítható sort a `KIVETEL`/„nem_eldontheto” jelöléssel (mint bdb_konyvfeloldas_javit.py, E49/49. szabály) vagy a hivatkozás jelölt-állapotra állításával kell kezelni. A cserenapló pozíciói a 3.6 előtti forrásra szólnak: `bdb_konyv_javit.py --ir --dt-f46` nem futtatható újra (N-F46a).
- Determinisztikus-e: a csere sorokra igen (pozícióhoz kötött, mezőkulcsos könyvnévcsere, Károli-alakkal a magyarban); a 317-re nem, mert nincs egyedi cél.

## 4. Ki dönthet
- Döntésfájl nincs a sorokra; a kézi lista tétele N-F46a (779 sor, „a nyomtatott BDB alapján”, soronként/blokkban). Döntés: szerkesztő (a motívumhatár/adat tartalmi kérdés) vagy az integrátor kifejezett átadással.
- Tartalmi kérdések: (1) a 275 nem javítható sor: kivétel-listára (hiba marad a forrásban, jelöléssel), vagy a hivatkozás elhagyása/jelölése a magyar szövegben? (2) a 8 egyedi jelölt cseréje elfogadható-e gyenge Strong-próbával? (3) a 34 létező hely kikerül-e a számlálóból (javaslat: igen).
