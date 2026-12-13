# B19: a regresszió nem futtatható — a mérce elavult (DT-F241tmi/1), a frissítés elmaradt

Futás: `general.py --cel lexikon2 --id HAMART-001` (EXIT 0), majd `eszkozok/lapgen/regresszio.py --id HAMART-001 --uj <scratch>/uj/lexikon` (gépsor, kizárólagos; HEAD af5ace5f6, tiszta fa). Eredmény: „A MÉRCE NEM FUTTATHATÓ” (EXIT 2). `--hash-mod munka`-val is ugyanez (az olvasási napló összevetése módtól független). Lapeltérés-lista ezért nem készült; a fa nem változott, a `naplok/F218_referencia.tsv` érintetlen.

## Az ok: 36 olvasott bemenet nincs a mércével egyezően rögzítve

**30 bemenet más tartalommal olvasva** (a mérce hash-e elavult):
- adat: B01 licencek, B03 elofordulasok, B04 jeloltek, B14 forditasok, B16 szotar_szakasz_cimke, B17 bdb_forras_javitas, B18 bdb_szakasz_hu, B19 bdb_vers_jelentes, B20 thayer_szakaszok, B21 thayer_vers_jelentes, B38 visszhang_megfelelok, B39 visszhang_tanuk, B45 kapcsolatok, B46 motivum_kapcsolatok, B47 res_forras, B48 kiadasok és lap_javitasok, B52 szotar_szerepek, B55 szoto/karoli_szotari_alak, B56 elutasitasi_okok, B65 olvasoi_nevtabla, B66 lapgen_sablonok, B68 lapgen_bemenetek, B70 tematikus_temak, B76 olvasoi_indoklasok;
- konkordancia: B22 BDB_teljes_unabridged, B24 BDB_rokon_irasok, B34 Karoli_versmegfeleltetes;
- forrás: B47 `motivumok/HAMART-001.md`.

**6 bemenet nincs a referencia-táblában** (új azóta): B77 lsj_forras_javitas, B78 szotar_hu_javitas, B79 konkordancia/Thayer_teljes, B80 Karoli_KH_MEK_konyvaliasok, B81 sece_homonim_alsor, B82 sece_javitas.

A hash-sorok utoljára az F239.47-ben (ee0f2f011) frissültek; azóta a main és a team-ág sok bemenetet változtatott. A DT-F241tmi/1 „a lapok eltérése pontosan a jóváhagyott/C5-lista” feltétele így nem mérhető a mércén: a regresszió előbb a teljes mérce frissítését kívánja (kör: a referencialap is a régi állapoté).

## Következmény és javaslat
- A „frissítés a regresszió után” sorrend nem tartható: a regresszió csak frissített hash-sorokkal fut, a frissítés pedig a lap eltérésének előzetes igazolását kívánná. Az eltérés-lista (jóváhagyott/C5) egyetlen független forrása a már kész `naplok/F241_D20_team_jegyzetek/c5/C5_lista.md` (régi vs. új kód, azonos bemeneten), amely HAMART-001-en 1 glossza-változást, a TEREMT-001 és ISTENTISZT-001 lapon 0-t mutat.
- Döntés kell a szerkesztőtől/integrátortól: a 36 sort a C5-lista mint igazolás alapján okonként frissítsük-e (és a regressziót utána futtassuk, az engedélyfájl hash-eivel együtt), vagy a mérce frissítése külön, a main-nel egyesített állapoton történjen.
