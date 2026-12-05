# F241 Z16 — átadó a 4. gazdától (2026-12-05; élő jegyzet, a csere előtt frissítve)

Ág: `claude/f241-z16-teremt001-javitokor`. Modell: claude-opus-5-5. Gép: VPS. Irányadó: ATADO_1 (munkamód), ATADO_3 (a 3. köteg helyei); ez a változást írja le.

## Kész (f9577491 és utána)
- **Jób 41 (DT-F241z16b) és 4Móz 30, Hós 12 (DT-F241z16c):** `naplok/F241_Z16_versmegf.py` 64 KEZI-sort ír a `konkordancia/Karoli_versmegfeleltetes_javitas.tsv`-be (tanú: a `naplok/F146_mt_felmeres.tsv` mérése, mind `rendben`, 1-1, J ≥ 0,75; a határversek első héber szava TAHOT = Macula). A tábla újragenerálva (`naplok/KAROLI_KK4_tabla_veglegesit.py`); a `versmegf_javitas.py` fejléc-jegyzete a javított fejezeteket sorolja (`_fejezetek`). Teszt: `eszkozok/teszt_versmegf_javitas.py` (436/90 sor, új Jób/4Móz/Hós teszt).
- **A lánc lelete (a jelentésbe):** a F146 (2026-10-28) mindhárom fejezetet már igazoltan mérte; a DT398 („Igen, csak a Jóel”) miatt maradt ki, az N-F146a 956 sorának része. Az **Ézs 8 nem hibás** (Károli 8:1–22 = KJV = MT 8:1–22; a Károli az MT 8:23-at a 9:1-be vonja); az Ézs 9 eltolt `MT|tvtms` sorai az ismert N-F85a/N-F146a tétel, nem nyúltam hozzá.
- **Fogyasztó:** az `adat/bdb_vers_jelentes.tsv` (B19) a tábla hash-ét rögzíti → újragenerálva (`bdb_vers_jelentes.py --ts 2026-11-10`): csak a fejléc-hash változott (a tartalom a Macula-tanúból már helyes). A `sqlite_epit.py` BSB-leképezése (`_bsb_szamozas`) az új MT-oszlopot használja: a közös `PARDES_DB`-t NEM építettem újra (másoké is); ha a push_elott F232 lépése kéri, saját DB a scratchpadbe.
- **O82:** `szamitas/lxx._Szamito._strong_lemmahoz` — kisbetűs lemma nem kapcsolódik nagybetűs szótári alakú Strong-számhoz (2Móz 15:5 πόντος ≠ G4195 Πόντος); a forrás javítása N249, külön PR.
- **O66:** `bemenet/kartya.kiemel` (cél: (kereső, azon[, címke]); extra: {kereső: címke}), `bdb_pontok` (átkulcsolt sornál a kereső a `mt_vers`), `kartya_lap.Kornyezet._szotari_alak` (B34-ből); `szocikkek._kartyak` adja a B34-et. Teszt: `teszt_kartya.test_heber_szamozasu_idezet_a_karoli_versre_mutat`. **Más lapon is új kiemelést adhat (az átkulcsolt BDB-sorok, kb. 9000): a visszaesés-kapuban nézd.**
- **Kapu:** `lapgen/munkaszo.py` (belső munkaszó a SABLON-tartományban; azonos ≥8 szavas mondat egy tábla oszlopának ≥3 cellájában), `fo.py` a `kriterium_kapu` után hívja; konfig `TABLA_ISMETLES_*`; teszt `teszt_munkaszo.py`. A kapu 6 sablont talált, javítva (`cserek.txt` „Zárás” blokk).
- **Mondatlista:** `naplok/F241_Z16_mondatok_md.py` → `naplok/F241_Z16_mondatok.md` (107 mondat, 30 `var`).

## Hátra
1. A TEREMT-001 generálása (`gen.sh` az ATADO_1 szerint; az 1. próba a B19 hash-én bukott, javítva) és a lap ellenőrzése: a 3. köteg 11 tétele (ATADO_3; O78 a legkockázatosabb), O66 (Jób 41:32 kiemelt a 4.2-ben), O82 (2Móz 15:5 „pontosz” Strong nélkül), a munkaszó-kapu nem bukik.
2. Alaplapok a main 4592d666-ról: `<scratch>/alapki` (a gépsorban sorba állítva); visszaesés-kapu a három lapra; HAMART-001 és ISTENTISZT-001 3. szakaszának sorrendje, O66 új kiemelései → jelentés.
3. Teljes lapgen-tesztsor a gépsorban (`eszkozok/lapgen/tesztek/futtat.py` maga is sorba áll); a `teszt_kartya` régi szövegei.
4. `push_elott.py` (venv), PR, `/code-review high`, független ellenőr, `naplok/F241_Z16_jelentes.md`.
