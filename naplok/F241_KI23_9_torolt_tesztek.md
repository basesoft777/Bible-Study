# F241 KI23.9: a törölt BDB-tesztek lefedettsége és a csendes nullák

**Mért lelet:** 50 törölt tesztesetből 6 átkerült, 12 tárgytalan, 20 pótolva, 12 nyitott: a rafe-maqqéf feloldása angolul 225 helyen nem áll az adatban, és nyitott listán sincs (a magyar oldalon is).

A törölt sorok alakja: `git show bf3ead404:eszkozok/teszt_bdb_rovidites.py`, ill. `teszt_heber_sorrend_lefedes.py`.
Mérce a `RegiMegjelenites` esetekben az archivált függvény és tábla (archivum/bdb_egyreteg/); elfogadott kivétel a név szerint nyitott hely (nyitott_cserek.tsv, nyitott_kotesek.tsv), darabszám nincs beégetve.

## 1. Esettábla

| régi teszteset | mit mért | ma mi felel érte | hol mérjük | állapot |
|---|---|---|---|---|
| Atiras.test_csere_toldalekkal | torz átírás cseréje, magyarul Seól | gondozott szöveg (adat/bdb_szakaszok.tsv, forditasok.tsv, bdb_szakasz_hu.tsv) | teszt_bdb_egyreteg.py::Adat.test_nincs_torz_atiras_es_a_magyar_seol; teszt_bdb_egyreteg.py::RegiMegjelenites.test_atiras_zarojel_alef_nem_ir_at | pótolva |
| Atiras.test_kezi_sorok_h7121_h2416 | Korán / Qorʾân, Lehi | gondozott szöveg (adat/bdb_szakaszok.tsv, forditasok.tsv, bdb_szakasz_hu.tsv) | teszt_bdb_egyreteg.py::Adat.test_atiras_es_sorrend_konkret_helyei; teszt_bdb_egyreteg.py::RegiMegjelenites.test_atiras_zarojel_alef_nem_ir_at | pótolva |
| Atiras.test_tabla | a tábla soraiból melyik cserél | gondozott szöveg (adat/bdb_szakaszok.tsv, forditasok.tsv, bdb_szakasz_hu.tsv); a tábla archív | teszt_bdb_egyreteg.py::RegiMegjelenites.test_atiras_zarojel_alef_nem_ir_at | pótolva |
| HeberSorrend.test_csere_betu_szerint | fordított héber futam javított alakja | gondozott szöveg (adat/bdb_szakaszok.tsv, forditasok.tsv, bdb_szakasz_hu.tsv) | teszt_bdb_egyreteg.py::RegiMegjelenites.test_a_sorrend_parok_a_szovegben_allnak; Adat.test_atiras_es_sorrend_konkret_helyei | pótolva |
| HeberSorrend.test_strong_kitoltes | a csere csak a saját Strongon | futásidejű csere nincs (hívó nincs) | teszt_bdb_egyreteg.py::RegiMegjelenites.test_a_sorrend_parok_a_szovegben_allnak (az adatra gyakorolt hatás) | tárgytalan |
| HeberSorrend.test_heber_betuvel_hataros_nem | nincs csere szó belsejében | futásidejű csere nincs (hívó nincs) | teszt_bdb_egyreteg.py::RegiMegjelenites.test_a_sorrend_parok_a_szovegben_allnak (az adatra gyakorolt hatás) | tárgytalan |
| HeberSorrend.test_c1_vezerlo_a_keresesben | a keresés tűri a C1 jelet | futásidejű csere nincs (hívó nincs) | teszt_bdb_egyreteg.py::RegiMegjelenites.test_a_sorrend_parok_a_szovegben_allnak (az adatra gyakorolt hatás) | tárgytalan |
| HeberSorrend.test_lanc_nem_fut_tovabb | nincs láncolt második csere | futásidejű csere nincs (hívó nincs) | teszt_bdb_egyreteg.py::RegiMegjelenites.test_a_sorrend_parok_a_szovegben_allnak (az adatra gyakorolt hatás) | tárgytalan |
| HeberSorrend.test_hosszabb_par_celja_vegleges | a hosszabb pár elsőbbsége | futásidejű csere nincs (hívó nincs) | teszt_bdb_egyreteg.py::RegiMegjelenites.test_a_sorrend_parok_a_szovegben_allnak (az adatra gyakorolt hatás) | tárgytalan |
| HeberSorrend.test_tabla | mely párok töltődnek be | gondozott szöveg (adat/bdb_szakaszok.tsv, forditasok.tsv, bdb_szakasz_hu.tsv) | teszt_bdb_egyreteg.py::RegiMegjelenites.test_a_sorrend_parok_a_szovegben_allnak | pótolva |
| HeberSorrend.test_b78_zarojel_a_keresesben | H2048: „הֵתֶל (בִּי” | gondozott szöveg (adat/bdb_szakaszok.tsv, forditasok.tsv, bdb_szakasz_hu.tsv) | Adat.test_atiras_es_sorrend_konkret_helyei (H2048); teszt_bdb_egyreteg.py::RegiMegjelenites.test_a_sorrend_parok_a_szovegben_allnak | pótolva |
| HeberSorrend.test_ugyanaz_a_par_nem_fut_ujra_a_sajat_celjan | H3588/15: „גַּם כִּי גַּם” | gondozott szöveg (adat/bdb_szakaszok.tsv, forditasok.tsv, bdb_szakasz_hu.tsv) | Adat.test_atiras_es_sorrend_konkret_helyei (H3588) | pótolva |
| Zarojel.test_h7121 | elveszett zárójel, angolul és magyarul | gondozott szöveg (adat/bdb_szakaszok.tsv, forditasok.tsv, bdb_szakasz_hu.tsv) | teszt_bdb_egyreteg.py::Adat.test_h7121_zarojel (kibővítve); teszt_bdb_egyreteg.py::RegiMegjelenites.test_atiras_zarojel_alef_nem_ir_at | pótolva |
| Maqqef.test_masodik_szo_elso_betuje | rafe-maqqéf feloldási szabály | futásidejű feloldás nincs; a kötés az adatban áll, de nem mindenütt | teszt_bdb_egyreteg.py::RegiMegjelenites.test_a_rafe_maqqef_a_szovegben_all (expectedFailure) | HIÁNYZIK (nyitott) |
| Maqqef.test_mater_betus_szokezdet | rafe-maqqéf feloldási szabály | futásidejű feloldás nincs; a kötés az adatban áll, de nem mindenütt | teszt_bdb_egyreteg.py::RegiMegjelenites.test_a_rafe_maqqef_a_szovegben_all (expectedFailure) | HIÁNYZIK (nyitott) |
| Maqqef.test_vegbetu_a_szohatar_utana | rafe-maqqéf feloldási szabály | futásidejű feloldás nincs; a kötés az adatban áll, de nem mindenütt | teszt_bdb_egyreteg.py::RegiMegjelenites.test_a_rafe_maqqef_a_szovegben_all (expectedFailure) | HIÁNYZIK (nyitott) |
| Maqqef.test_nyitott_szotag_utan_a_szohatar_utana | rafe-maqqéf feloldási szabály | futásidejű feloldás nincs; a kötés az adatban áll, de nem mindenütt | teszt_bdb_egyreteg.py::RegiMegjelenites.test_a_rafe_maqqef_a_szovegben_all (expectedFailure) | HIÁNYZIK (nyitott) |
| Maqqef.test_szon_beluli_rafe_marad | rafe-maqqéf feloldási szabály | futásidejű feloldás nincs; a kötés az adatban áll, de nem mindenütt | teszt_bdb_egyreteg.py::RegiMegjelenites.test_a_rafe_maqqef_a_szovegben_all (expectedFailure) | HIÁNYZIK (nyitott) |
| Maqqef.test_nema_alef_szon_beluli | rafe-maqqéf feloldási szabály | futásidejű feloldás nincs; a kötés az adatban áll, de nem mindenütt | teszt_bdb_egyreteg.py::RegiMegjelenites.test_a_rafe_maqqef_a_szovegben_all (expectedFailure) | HIÁNYZIK (nyitott) |
| Maqqef.test_sva_nem_zarja_a_szotagot | rafe-maqqéf feloldási szabály | futásidejű feloldás nincs; a kötés az adatban áll, de nem mindenütt | teszt_bdb_egyreteg.py::RegiMegjelenites.test_a_rafe_maqqef_a_szovegben_all (expectedFailure) | HIÁNYZIK (nyitott) |
| Maqqef.test_token_vegi_rafe_a_szohatar_utana | rafe-maqqéf feloldási szabály | futásidejű feloldás nincs; a kötés az adatban áll, de nem mindenütt | teszt_bdb_egyreteg.py::RegiMegjelenites.test_a_rafe_maqqef_a_szovegben_all (expectedFailure) | HIÁNYZIK (nyitott) |
| Maqqef.test_elozo_betu_vegbetu_alakra | rafe-maqqéf feloldási szabály | futásidejű feloldás nincs; a kötés az adatban áll, de nem mindenütt | teszt_bdb_egyreteg.py::RegiMegjelenites.test_a_rafe_maqqef_a_szovegben_all (expectedFailure) | HIÁNYZIK (nyitott) |
| Maqqef.test_rovidites | rafe-maqqéf feloldási szabály | futásidejű feloldás nincs; a kötés az adatban áll, de nem mindenütt | teszt_bdb_egyreteg.py::RegiMegjelenites.test_a_rafe_maqqef_a_szovegben_all (expectedFailure) | HIÁNYZIK (nyitott) |
| Maqqef.test_valtozatlan_es_idempotens | rafe-maqqéf feloldási szabály | futásidejű feloldás nincs; a kötés az adatban áll, de nem mindenütt | teszt_bdb_egyreteg.py::RegiMegjelenites.test_a_rafe_maqqef_a_szovegben_all (expectedFailure) | HIÁNYZIK (nyitott) |
| Maqqef.test_a_sorrend_cserevel_egy_lepes | rafe-maqqéf feloldási szabály | futásidejű feloldás nincs; a kötés az adatban áll, de nem mindenütt | teszt_bdb_egyreteg.py::RegiMegjelenites.test_a_rafe_maqqef_a_szovegben_all (expectedFailure) | HIÁNYZIK (nyitott) |
| MaqqefAlef.test_a_valodi_alakok_javulnak | maqqéf helyén álló álef | gondozott szöveg (adat/bdb_szakaszok.tsv, forditasok.tsv, bdb_szakasz_hu.tsv) | teszt_bdb_egyreteg.py::RegiMegjelenites.test_atiras_zarojel_alef_nem_ir_at; Adat.test_maqqef_helyen_allo_alef_nincs; teszt_hibaok_szamlalo.py::test_bdb_maqqef_alef | átkerült |
| MaqqefAlef.test_maqqef_utani_szo | maqqéf helyén álló álef | gondozott szöveg (adat/bdb_szakaszok.tsv, forditasok.tsv, bdb_szakasz_hu.tsv) | teszt_bdb_egyreteg.py::RegiMegjelenites.test_atiras_zarojel_alef_nem_ir_at; Adat.test_maqqef_helyen_allo_alef_nincs; teszt_hibaok_szamlalo.py::test_bdb_maqqef_alef | átkerült |
| MaqqefAlef.test_alpozitivok_valtozatlanok | maqqéf helyén álló álef | gondozott szöveg (adat/bdb_szakaszok.tsv, forditasok.tsv, bdb_szakasz_hu.tsv) | teszt_bdb_egyreteg.py::RegiMegjelenites.test_atiras_zarojel_alef_nem_ir_at; Adat.test_maqqef_helyen_allo_alef_nincs; teszt_hibaok_szamlalo.py::test_bdb_maqqef_alef | átkerült |
| MaqqefAlef.test_kornyezetben_es_idempotens | maqqéf helyén álló álef | gondozott szöveg (adat/bdb_szakaszok.tsv, forditasok.tsv, bdb_szakasz_hu.tsv) | teszt_bdb_egyreteg.py::RegiMegjelenites.test_atiras_zarojel_alef_nem_ir_at; Adat.test_maqqef_helyen_allo_alef_nincs; teszt_hibaok_szamlalo.py::test_bdb_maqqef_alef | átkerült |
| HeberSorrendF105Tabla.test_hivatkozott_vers_sorok | a tábla ≥1800 versproba-sora | gondozott szöveg (adat/bdb_szakaszok.tsv, forditasok.tsv, bdb_szakasz_hu.tsv); a tábla archív | teszt_bdb_egyreteg.py::RegiMegjelenites.test_a_sorrend_parok_a_szovegben_allnak | tárgytalan (a darabszám); a hatás pótolva |
| HeberSorrendF105Tabla.test_h1245_amos_8_12 | „דבר י׳ Amos 8:12” | gondozott szöveg (adat/bdb_szakaszok.tsv, forditasok.tsv, bdb_szakasz_hu.tsv) | teszt_bdb_egyreteg.py::Adat.test_heber_alakok | átkerült |
| HeberSorrendF105Tabla.test_ket_kezi_sor | H2638, H3801 | gondozott szöveg (adat/bdb_szakaszok.tsv, forditasok.tsv, bdb_szakasz_hu.tsv) | teszt_bdb_egyreteg.py::Adat.test_ket_kezi_sorrend | átkerült |
| EgyszeriBetoltes.test_azonos_a_regi_beolvasassal | egy beolvasás = osztályonkénti | a betöltő az archívumban; élő hívó nincs | teszt_bdb_egyreteg.py::NincsJavitoreteg | tárgytalan |
| EgyszeriBetoltes.test_publikus_gyorsitotarak_egyeznek_a_regivel | gyorsítótárak | a betöltő az archívumban; élő hívó nincs | teszt_bdb_egyreteg.py::NincsJavitoreteg | tárgytalan |
| EgyszeriBetoltes.test_egyszerre_kert_betoltes_egyszer_olvas | szálbiztos betöltés | a betöltő az archívumban; élő hívó nincs | teszt_bdb_egyreteg.py::NincsJavitoreteg | tárgytalan |
| SorrendLefedes.test_annotalt_hosszabb_par | annotált pár lefedése | `_sorrend_lefedett` megszűnt | teszt_bdb_egyreteg.py::RegiMegjelenites.test_a_sorrend_parok_a_szovegben_allnak | pótolva (adaton) |
| SorrendLefedes.test_tobbszavas_hosszabb_par_azonos_futamon | többszavas hosszabb pár | `_sorrend_lefedett` megszűnt | teszt_bdb_egyreteg.py::RegiMegjelenites.test_a_sorrend_parok_a_szovegben_allnak | pótolva (adaton) |
| SorrendLefedes.test_kritikai_pont_annotacio_nem_nyelvtani_pontozas | kritikai pont | `_sorrend_lefedett` megszűnt | teszt_bdb_egyreteg.py::RegiMegjelenites.test_a_sorrend_parok_a_szovegben_allnak | pótolva (adaton) |
| SorrendLefedes.test_nfd_prezentacios_alak_es_poziciok | NFD / prezentációs alak | `_sorrend_lefedett` megszűnt | teszt_bdb_egyreteg.py::RegiMegjelenites.test_a_sorrend_parok_a_szovegben_allnak | pótolva (adaton) |
| SorrendLefedes.test_minden_konkret_elofordulas_kell | minden előfordulás rendezve | `_sorrend_lefedett` megszűnt | teszt_bdb_egyreteg.py::RegiMegjelenites.test_a_sorrend_parok_a_szovegben_allnak | pótolva (adaton) |
| SorrendLefedes.test_masutt_allo_cel_nem_menti_fel | másutt álló cél nem ment fel | a mai mérőt FELMENTI (vakfolt) | teszt_hibaok_szamlalo.py::test_heber_sorrend_a_szamlalo_vakfoltjai; teszt_bdb_egyreteg.py::RegiMegjelenites.test_a_sorrend_parok_a_szovegben_allnak | pótolva |
| SorrendLefedes.test_szo_halmaz_hibas_sorrendben_nem_eleg | hibás sorrend hiba | szamol_heber_sorrend_magyar_atrendez | teszt_hibaok_szamlalo.py::test_heber_sorrend_hibas_es_beagyazott_futam | pótolva |
| SorrendLefedes.test_mas_token_helyen_allo_cel_nem_lefedes | ismételt token | gondozott szöveg (adat/bdb_szakaszok.tsv, forditasok.tsv, bdb_szakasz_hu.tsv) | teszt_bdb_egyreteg.py::RegiMegjelenites.test_a_sorrend_parok_a_szovegben_allnak | pótolva (adaton) |
| SorrendLefedes.test_nyelvtani_pontozas_elterese_nem_annotacio | eltérő pontozás | a mai mérőnek más szó (nem talál) | teszt_hibaok_szamlalo.py::test_heber_sorrend_hibas_es_beagyazott_futam | pótolva |
| SorrendLefedes.test_kozbeszurt_teljes_heber_szo_nem_rovid_cel | közbeszúrt szó | gondozott szöveg (adat/bdb_szakaszok.tsv, forditasok.tsv, bdb_szakasz_hu.tsv) | teszt_bdb_egyreteg.py::RegiMegjelenites.test_a_sorrend_parok_a_szovegben_allnak | pótolva (adaton) |
| SorrendLefedes.test_c1_elteres_miatt_nem_alkalmazott_par | C1 miatt elmaradt csere | gondozott szöveg (adat/bdb_szakaszok.tsv, forditasok.tsv, bdb_szakasz_hu.tsv) | teszt_bdb_egyreteg.py::RegiMegjelenites.test_a_sorrend_parok_a_szovegben_allnak | pótolva (adaton) |
| SorrendLefedes.test_atfedes_miatt_kihagyott_par_nincs_a_nyomban | a csere nyomkövetése | nyom nincs: a mérő nem használja | - | tárgytalan |
| SorrendLefedes.test_nyom_tartomanyai_valtozo_hosszu_cserek_utan | a csere nyomkövetése | nyom nincs: a mérő nem használja | - | tárgytalan |
| SorrendLefedes.test_ures_vagy_nincs_par_nincs_nyom | a csere nyomkövetése | nyom nincs: a mérő nem használja | - | tárgytalan |
| SorrendLefedes.test_szamlalo_annotalt_es_beagyazott_csoportja | beágyazott külön csoport, annotált pár | a mai mérő az adaton mér, csoport nincs | teszt_hibaok_szamlalo.py::test_heber_sorrend_hibas_es_beagyazott_futam; …vakfoltjai | pótolva |

A tárgytalanság bizonyítéka: `git grep` a `heber_sorrend_javit|maqqef_javit|maqqef_alef_javit|atiras_javit|zarojel_javit|betu_javit|sorrend_javitasok|_sorrend_csere|_sorrend_lefedett` nevekre az archívumon kívül csak az eszkozok/illesztes/ (leltar.py:453-456, hangosan bukik) és egy-két egyszeri naplok/-szkriptet ad.

## 2. Csendes nulla

Próbák futtatással (scope=ez a munkafa | forras=saját futás, claude-sonnet-5-6 | ts=2026-12-23).

| fogyasztó | viselkedés | írható itt? |
|---|---|---|
| eszkozok/folt_kapu.py `LELTAR_TABLAK` (104. sor) | CSENDES: 0 sor, 0 hibaüzenet; a BDB-javítás az adat/bdb_szakaszok.tsv-ben nincs a leltárban | nem (tiltott) |
| eszkozok/folt_kapu.py `KEZI_FORRAS_KOD` (74. sor) | CSENDES: a fájl archivált, `fajl_refnel` None; a KEZI-listák befagyasztása nem véd (az E49 szövege még hivatkozik rá) | nem |
| eszkozok/ki16_szamlalo/adat.py `_l11_betolt` / `talalatok` | CSENDES: 2892 kulcs-előtag a törölt táblából készült rögzített listából; `forras_sha`, `--epit-l11` hangos (FileNotFoundError; `import forras_javit` 879. sor) | nem |
| eszkozok/adatmero/adatmero.py `BEMENETEK` (850. sor) | CSENDES a proveniencia-hash-ben: hiányzó bemenet = „nincs” (BDB-GLOSSZA-ELSO-ALANY, HEBER-SORREND-MAGYAR-ATRENDEZ listája is megnevezi) | nem |
| eszkozok/adatmero/adatmero.py `--ok L11-SORREND`, `L12-BETUCSERE` | hangos: FileNotFoundError | nem |
| eszkozok/adatmero/teszt_adatmero.py | hangos: FileNotFoundError | nem |
| eszkozok/illesztes/leltar.py | hangos: AttributeError `bdb_rovidites.atiras_javit` | nem |
| eszkozok/beolvaszto/teszt_beolvaszto.py z3 | hangos: `nincs ilyen tábla` | nem |
| eszkozok/minoseg/minoseg.py `TABLA_KULCS` (78. sor) | hatástalan kulcsbejegyzés (nem mér semmit) | nem |
| eszkozok/teszt_folt_kapu.py test_valodi_leltar_kulcsoszlopai | hangos: FAIL (CI-lépés); a gyökérok a tiltott folt_kapu.py | a tesztet nem gyengítettem |
| eszkozok/olvaso_szerver/manifest_pardes_db.tsv, teszt_adat/pardes_sema.sql, pardes_meretek.tsv | elavult pillanatkép a törölt táblával; a manifest eltérése a célgépen hangos (frissesseg.py), a tesztséma csendes, de lekérdezés nem olvassa | gépből készül, kézzel nem írtam |

## 3. Nyitott: rafe-maqqéf (adatdöntés)

A régi megjelenítés a `maqqef_javit`-tal a rafés egybeírást megjelenítéskor bontotta; az egyrétegű migráció csak a tanúval igazolt kötéseket írta be. Az itt álló helyek sem javítva, sem nyitott listán nincsenek. Nem mind helyes bontás (pl. „אבמע־תתר”), ezért gépi beírás nem javasolt: vagy a tanú nélküli helyek is név szerint nyitott listára kerülnek (javaslat), vagy egyenként ítélve az adatba. Amíg nincs döntés, a `test_a_rafe_maqqef_a_szovegben_all` expectedFailure; ha az adat rendben van, „unexpected success”-szel buktat, ekkor a jelölő törlendő. A magyar oldalon (forditasok.tsv 238, bdb_szakasz_hu.tsv 222 hely) ugyanez áll. Angol helyek:

| Strong | szakasz | ma | a régi megjelenítés |
|---|---|---|---|
| H0039 | 2 | אבמעתֿתר, Abmi | אבמע־תתר, Abmi |
| H0045 | 2 | אביבֿעל (see | אבי־בעל (see |
| H0171 | 2 | אהלעתֿתר, chief | אהלע־תתר, chief |
| H0251 | 3 | אחֿיהו) CIS^iv.1, | א־חיהו) CIS^iv.1, |
| H0269 | 2 | אחֿתאמהו Os^ZMG | א־חתאמהו Os^ZMG |
| H0309 | 2 | אחֿר Osiander^ZMG | א־חר Osiander^ZMG |
| H0312 | 2 | אאחֿר, Assyrian | אא־חר, Assyrian |
| H0352 | 6 | אֵלֵיהֵמָֿה 40:16; | אֵלֵיהֵ־מָה 40:16; |
| H0401 | 2 | וְאֻכָֿל Prov | וְאֻ־כָל Prov |
| H0477 | 2 | יתֿעאל DHM^ZMG | י־תעאל DHM^ZMG |
| H0582 | 5 | ׳כִּיאֿ וּבֶן־אָדָם | ׳כִּיא־וּבֶן־אָדָם |
| H0643 | 2 | אַפַּדְֿנוֺDan 11:45 | אַףַּ־דְנוֺDan 11:45 |
| H0754 | 2 | אַרְכָֿה (Baer^Dan | אַרְ־כָה (Baer^Dan |
| H0802 | 2 | אנתֿת etc. | אן־תת etc. |
| H0815 | 2 | אתֿל SabDenkm^65 | א־תל SabDenkm^65 |
| H0834 | 19 | מִכָּלאֲֿשֶׁרלְֿךָ of | מִכָּלאֲֿשֶׁר־לְךָ of |
| H0834 | 19 | אֶתאֲֿשֶׁרלֿוֺ that | אֶתאֲֿשֶׁר־לוֺ that |
| H0935 | 5 | וצֿאם Hal^152) | ו־צאם Hal^152) |
| H1004 | 5 | הַמְֿבַשְּׁלִים Ezek | הַ־מְבַשְּׁלִים Ezek |
| H1008 | 3 | אֶלֿ עָלָה; | אֶל־עָלָה; |
| H1009 | 2 | ַארְבֵֿאל proper | ַארְ־בֵאל proper |
| H1121 | 14 | הַמְֿקֻדָּשׁ הכהנים | הַ־מְקֻדָּשׁ הכהנים |
| H1323 | 14 | ב׳צֿ׳ 2Kin | ב׳־צ׳ 2Kin |
| H1323 | 14 | ב׳צֿ׳ Isa | ב׳־צ׳ Isa |
| H1472 | 2 | גְּוִיֹּתֵיהֶ֑נָֿה 1:11; | גְּוִיֹּתֵיהֶ֑־נָה 1:11; |
| H1516 | 7 | צְפַ֖תָֿה לְמָרֵשָׁה2Chr | צְףַ֖־תָה לְמָרֵשָׁה2Chr |
| H1656 | 2 | גֻּשְֿׁמָהּ Ezek | גֻּ־שְׁמָהּ Ezek |
| H1768 | 20 | כָּלקֳֿבֵל דִּי | כָּל־קֳבֵל דִּי |
| H1822 | 2 | כְּדֻמָֿה; Co | כְּדֻ־מָה; Co |
| H1842 | 2 | דַּנָֿה יַעַן | דַּ־נָה יַעַן |
| H1877 | 2 | דתֿא fresh | ד־תא fresh |
| H1878 | 4 | יְדַשְּׁנֶהֶֿסּלָה Psa | יְדַשְּׁןֶ־הֶסּלָה Psa |
| H1888 | 3 | הֵאכְּֿ דִי | הֵאכְּ־דִי |
| H1888 | 3 | הֵאכְּֿ דִי | הֵאכְּ־דִי |
| H1930 | 2 | חוֺהֿוֺ יאֹמְרוּ | חוֺ־הוֺ יאֹמְרוּ |
| H1961 | 17 | לָהֶםחָקעֿוֺלָם וְהָיָה | לָהֶםחָק־עוֺלָם וְהָיָה |
| H1961 | 30 | וְהָיָההַכֹּהֵןבֶּןאַֿהֲרֹן עִם־הַלְוִיִּם | וְהָיָההַכֹּהֵןבֶּן־אַהֲרֹן עִם־הַלְוִיִּם |
| H1980 | 44 | לְַכַּֿנְפֵי רוּחַ | לְַ־כַּנְפֵי רוּחַ |
| H1980 | 46 | הַמְֿהַלְּכִים תַּחַת | הַ־מְהַלְּכִים תַּחַת |
| H2022 | 5 | אָלֿ עָלָה | אָל־עָלָה |
| H2027 | 2 | אַבְדָֿ֑ן); מָטִים | אַבְ־דָ֑ן); מָטִים |
| H2038 | 2 | וְהִשְׁלַכְתֶּנָֿה הַהַרְמ֫וֺנָה | וְהִשְׁלַכְתֶּ־נָה הַהַרְמ֫וֺנָה |
| H2049 | 2 | הֲתֻלִֿים noun | הֲתֻ־לִים noun |
| H2063 | 7 | דֿ דֿת, | ד־דֿת, |
| H2098 | 6 | רֶשֶׁתשֿזוּ so | רֶשֶׁת־שזוּ so |
| H2119 | 2 | זחֿל withdraw, | ז־חל withdraw, |
| H2142 | 2 | ידֿכראל DHM^Epigr. | י־דכראל DHM^Epigr. |
| H2145 | 6 | אנתֿים DHM^l.c.); | אן־תים DHM^l.c.); |
| H2148 | 2 | ידֿכראל DHM^Epigr. | י־דכראל DHM^Epigr. |
| H2154 | 2 | זִמַּתְכֶ֫נָֿה 23:48-49, | זִמַּתְךֶ֫־נָה 23:48-49, |
| H2172 | 5 | ׳שְׂאוּזֿ נעים | ׳שְׂאוּז־נעים |
| H2232 | 12 | ואתבֿ ישׂראל | ואתב־ישׂראל |
| H2266 | 15 | שֶׁח׳לָֿהּ Psa | שֶׁח׳־לָהּ Psa |
| H2366 | 3 | compareחֻשִֿׁם בְּנֵי | compareחֻ־שִׁם בְּנֵי |
| H2367 | 2 | חֻשָֿׁם, proper | חֻ־שָׁם, proper |
| H2367 | 2 | חֻשָֿׁם Gen | חֻ־שָׁם Gen |
| H2398 | 2 | החֿטא חֿטא, | ה־חטא חֿטא, |
| H2405 | 2 | מַרְבַֿדִּים), see | מַרְ־בַדִּים), see |
| H2490 | 29 | הַמְֿחֻלָּל הַגָּדוֺל | הַ־מְחֻלָּל הַגָּדוֺל |
| H2696 | 2 | חצֿרן proper | ח־צרן proper |
| H2700 | 2 | חצֿרמת חצֿרמות,, | ח־צרמת ח־צרמות,, |
| H2710 | 3 | חֲקֻקִֿים Ezek | חֲקֻ־קִים Ezek |
| H2712 | 3 | [חֻקֹֿק] proper | [חֻ־קֹק] proper |
| H2712 | 3 | חֻקֹֿ֑קָה Josh | חֻ־קֹ֑קָה Josh |
| H2776 | 2 | וּבְשַׁעַלְבִֿים Judg | וּבְשַׁעַלְ־בִים Judg |
| H2873 | 3 | לִטְבֿוֺחַ Psa | לִטְ־בוֺחַ Psa |
| H2873 | 4 | לִטְבֿ֑וֺחַ יוּבַל | לִטְ־ב֑וֺחַ יוּבַל |
| H2904 | 5 | יֻטָֿ֑ל Job | יֻ־טָ֑ל Job |
| H2904 | 6 | יֻטָֿ֑ל Job | יֻ־טָ֑ל Job |
| H3014 | 3 | מִן־הַמְֿסִלָּה 2Sam | מִן־הַ־מְסִלָּה 2Sam |
| H3014 | 3 | מִן־הַמְֿסִלָּה הַשָּׂדֶה | מִן־הַ־מְסִלָּה הַשָּׂדֶה |
| H3018 | 4 | כלאֿשׁרלֿוֺ), Isa | כלאֿשׁר־לוֺ), Isa |
| H3026 | 2 | גַּלעֵֿד). | גַּל־עֵד). |
| H3108 | 2 | ידֿכראל Hal^187) | י־דכראל Hal^187) |
| H3157 | 2 | אלדֿרא Mordt^ZMG | אל־דרא Mordt^ZMG |
| H3254 | 9 | כלאֿשׁרהֿיה לְפָנַי | כלאֿשׁר־היה לְפָנַי |
| H3381 | 30 | לִטְבֿוֺחַ Jer | לִטְ־בוֺחַ Jer |
| H3411 | 2 | יַרְכָֿתוֺ Gen | יַרְ־כָתוֺ Gen |
| H3423 | 15 | וַיֹּרֶשׁאֶתהָֿהָר 1:19 | וַיֹּרֶשׁאֶת־הָהָר 1:19 |
| H3426 | 7 | אםיֿשׁךנֿא מצליח | אםיֿשׁך־נא מצליח |
| H3467 | 3 | יתֿע (royal | י־תע (royal |
| H3467 | 3 | עמיתֿע יתֿעאל, | עמי־תע י־תעאל, |
| H3467 | 3 | אליתֿע,, e.g. | אלי־תע,, e.g. |
| H3474 | 2 | יתֿרן אהל | י־תרן אהל |
| H3474 | 2 | הותֿר, ותֿר, | הו־תר, ו־תר, |
| H3539 | 2 | כַּדְכֹֿד Isa | כַּדְ־כֹד Isa |
| H3559 | 23 | וְהֻכַֿן Nahum | וְהֻ־כַן Nahum |
| H3569 | 2 | כֻּשִֿׁים Dan | ךֻּ־שִׁים Dan |
| H3569 | 6 | כֻּשִֿׁים Dan | ךֻּ־שִׁים Dan |
| H3605 | 15 | כָּלֿ כֹּל,: | כָּל־כֹּל,: |
| H3611 | 3 | ׳יֶחֱרַץכֿ לִשֹׁנוֺ | ׳יֶחֱרַץכ־לִשֹׁנוֺ |
| H3615 | 22 | סְעִפֶֿיהָ; || | סְעִ־פֶיהָ; || |
| H3651 | 22 | יֵאָמַ֔רעלכֿן, 11:9 | יֵאָמַ֔רעל־כן, 11:9 |
| H3651 | 24 | וְכֵןכְּֿ תִיב | וְכֵןכְּ־תִיב |
| H3671 | 2 | כַּנְפָֿא, ; | כַּןְ־פָא, ; |
| H3672 | 2 | ִכּנְַֿרוֺת כִּנֶּ֫רֶתֵ, | ִךּ־נְַרוֺת כִּנֶּ֫רֶתֵ, |
| H3672 | 2 | ִכּנְַֿרוֺת (so | ִךּ־נְַרוֺת (so |
| H3672 | 4 | ִכּנְַֿרוֺת 12:3 | ִךּ־נְַרוֺת 12:3 |
| H3678 | 7 | עַֿ מַמְלַכְתְּךָ | עַ־מַמְלַכְתְּךָ |
| H3678 | 7 | ׳עַלכֿ ישׁב | ׳עַלכ־ישׁב |
| H3722 | 17 | לָכֶםאִםיְֿכֻפַּר 22:14 | לָכֶםאִם־יְכֻפַּר 22:14 |
| H3789 | 7 | (אֶלֿׅ וישׁלח | (אֶלׅ־וישׁלח |
| H3864 | 2 | לֻבִֿים לוּבִים, | לֻ־בִים לוּבִים, |
| H3864 | 3 | לֻבִֿים Dan | לֻ־בִים Dan |
| H3864 | 3 | כֻּשִֿׁים מִצְרַיִם,), | ךֻּ־שִׁים מִצְרַיִם,), |
| H3894 | 2 | וּלְחֻמֿם כַּגְּלָלִים | וּלְחֻמ־ם כַּגְּלָלִים |
| H3947 | 8 | ׳כִּילֿ אלהים | ׳כִּיל־אלהים |
| H3947 | 30 | לְֻקָֿחָהֿ 2:23, | לְֻ־קָחָהֿ 2:23, |
| H3952 | 4 | הַמְֿלַקְקִים Judg | הַ־מְלַקְקִים Judg |
| H3966 | 6 | ׳עַדמֿ גְּדֹלָה | ׳עַדמ־גְּדֹלָה |
| H4018 | 2 | הִמְֿבַשְּׁלִים 46:24). | הִ־מְבַשְּׁלִים 46:24). |
| H4065 | 2 | מַשְֿׂאוֺת שָׁוְא | םַ־שְׂאוֺת שָׁוְא |
| H4098 | 2 | מְדֻשָֿׁתִי Isa | מְדֻ־שָׁתִי Isa |
| H4166 | 3 | בְּמֻעַֿקְתּוֺ יְצוּקִים2Chr | בְּםֻ־עַקְתּוֺ יְצוּקִים2Chr |
| H4196 | 2 | מדֿבח DHM^Epigr. | ם־דבח DHM^Epigr. |
| H4210 | 2 | לַמְֿנַצֵּחַ 4:1; | לַ־מְנַצֵּחַ 4:1; |
| H4210 | 2 | ׳לַמְֿנַצֵּחַ 65:1, | ׳לַ־מְנַצֵּחַ 65:1, |
| H4210 | 2 | לַמְֿנַצֵּחַ מ׳ | לַ־מְנַצֵּחַ מ׳ |
| H4210 | 2 | לַמְֿנַצֵּחַ שׁיר | לַ־מְנַצֵּחַ שׁיר |
| H4210 | 2 | לַמְֿנַצֵּחַמַ֗֗֗שְׂכִּיל שׁיר | לַ־מְנַצֵּחַמַ֗֗֗שְׂכִּיל שׁיר |
| H4210 | 2 | לַמְֿנַצֵּחַ לבני־קרח | לַ־מְנַצֵּחַ לבני־קרח |
| H4210 | 2 | למנצחל֗֗֗בניקֿרח מ׳ | למנצחל֗֗֗בני־קרח מ׳ |
| H4210 | 2 | ׳לַמְֿנַצֵּחַמ֗֗֗ שׁיר | ׳לַ־מְנַצֵּחַמ֗֗֗ שׁיר |
| H4210 | 2 | לַמְֿנַצֵּחַ 77:1; | לַ־מְנַצֵּחַ 77:1; |
| H4210 | 2 | לַמְֿנַצֵּחַ, of | לַ־מְנַצֵּחַ, of |
| H4238 | 3 | חדֿית preposition | ח־דית preposition |
| H4261 | 2 | מַמְתַֿקִּים); elsewhere | מַםְ־תַקִּים); elsewhere |
| H4272 | 2 | מחֿץֿ DHM^ZXG | ם־חץֿ DHM^ZXG |
| H4277 | 4 | מחֿר receive, | ם־חר receive, |
| H4329 | 2 | מוּסַחהַֿשַּׁכָּת 2Kin | מוּסַח־הַשַּׁכָּת 2Kin |
| H4379 | 2 | מִכְרֵדהמֶֿלַךְ Zeph | מִכְרֵדה־מֶלַךְ Zeph |
| H4427 | 3 | בְּכֹלאֲשֶׁרתְּֿאַוֶּה נַפְשֶׁ֑ךָ | בְּכֹלאֲשֶׁר־תְּאַוֶּה נַפְשֶׁ֑ךָ |
| H4471 | 9 | מַמְתַֿקִּים see | מַםְ־תַקִּים see |
| H4477 | 2 | מַמְתַֿקִּים noun | מַםְ־תַקִּים noun |
| H4519 | 5 | הַמְֿ׳ Josh | הַ־מְ׳ Josh |
| H4519 | 5 | הַמְֿ׳ Josh | הַ־מְ׳ Josh |
| H4520 | 2 | הַמְֿ׳ Deut | הַ־מְ׳ Deut |
| H4540 | 2 | [מְסֻכָֿה] noun | [מְסֻ־כָה] noun |
| H4540 | 2 | מְסֻכָֿתָ֑ךָ Ezek | מְסֻ־כָתָ֑ךָ Ezek |
| H4714 | 5 | ׳יָםמֿ לְשׁוֺן | ׳יָםמ־לְשׁוֺן |
| H4727 | 2 | מִקַּחשֹֿׁחַד2Chr 19:7 | מִקַּח־שֹׁחַד2Chr 19:7 |
| H4758 | 5 | ׳לֹאמֿ וְנֶחְמְדֵהוּ | ׳לֹאמ־וְנֶחְמְדֵהוּ |
| H4800 | 2 | מֶרְחֲבֵיאֶֿרֶץ Hab | מֶרְחֲבֵי־אֶרֶץ Hab |
| H4856 | 2 | מִקַּחשֹֿׁחַד). | מִקַּח־שֹׁחַד). |
| H4872 | 2 | ׳אֶתמֿ כַּאֲשֶׁר, | ׳אֶתמ־כַּאֲשֶׁר, |
| H4916 | 5 | ׳בְּכָלמֿ פ | ׳בְּכָלמ־פ |
| H4950 | 3 | מִשְׁקַעמַֿיִם תִּשְׁתּו | מִשְׁקַע־מַיִם תִּשְׁתּו |
| H5021 | 2 | נְבוּשַׁזְבַֿן proper | נְבוּשַׁזְ־בַן proper |
| H5060 | 15 | אֶלֿ מִדָּם,); | אֶל־מִדָּם,); |
| H5074 | 10 | מֻנָֿד 2Sam | םֻ־נָד 2Sam |
| H5077 | 5 | הַמְֿנַדִּים לְיוֺם | הַ־מְנַדִּים לְיוֺם |
| H5110 | 13 | מֻנָֿד 2Sam | םֻ־נָד 2Sam |
| H5144 | 2 | נדֿר vow | ן־דר vow |
| H5203 | 4 | פָלהָֿאָרֶץ עַל־פְּנֵי | פָל־הָאָרֶץ עַל־פְּנֵי |
| H5226 | 8 | אלנֿ וְהִזָּה | אלנ־וְהִזָּה |
| H5296 | 2 | ׳מְּתִילהַֿנּ Judg | ׳מְּתִיל־הַנּ Judg |
| H5378 | 6 | לֹאנָֿשִׁיתִי וְלֹאנָֿשׁוּבִֿי | לֹאנָֿשִׁיתִי וְלֹאנָֿשׁוּ־בִי |
| H5422 | 3 | וַתִּתְֿצוּ Isa | וַתִּ־תְצוּ Isa |
| H5422 | 3 | לִנְתֿוֺץ Jer | לִןְ־תוֺץ Jer |
| H5422 | 3 | לִנְתֹֿץ 31:28 | לִןְ־תֹץ 31:28 |
| H5428 | 3 | לִנְתֿוֺשׁ 1:10; | לִןְ־תוֺשׁ 1:10; |
| H5428 | 3 | לִנְתֿוֺשׁ 1:10 | לִןְ־תוֺשׁ 1:10 |
| H5480 | 3 | וָאֲסֻכֵֿךְ Ezek | וָאֲסֻ־כֵךְ Ezek |
| H5509 | 4 | סִגִֿים Ezek | סִ־גִים Ezek |
| H5585 | 5 | וּבִסְעִפֵֿי הַסְּלָעִים | וּבִסְעִ־פֵי הַסְּלָעִים |
| H5585 | 6 | סְעִפֵֿי הַפֹּרִיָּה | סְעִ־פֵי הַפֹּרִיָּה |
| H5623 | 2 | סַרְגֿוֺן proper | סַרְ־גוֺן proper |
| H5648 | 3 | עַבְדֵֿת 3:15; | עַבְ־דֵת 3:15; |
| H5676 | 7 | ׳אֶלעֿ בָּ֑יְתָה | ׳אֶלע־בָּ֑יְתָה |
| H5728 | 2 | עֲדֶ֫נָֿה Eccl | עֲדֶ֫־נָה Eccl |
| H5728 | 3 | עַלהֵֿן עַד־הֵנָּה,; | עַל־הֵן עַד־הֵנָּה,; |
| H5746 | 3 | תְּעֻגֶנָֿה (so | תְּעֻגֶ־נָה (so |
| H5800 | 32 | עדֿב restore, | ע־דב restore, |
| H5966 | 3 | בֻדָֿ֑ם לַ | בֻ־דָ֑ם לַ |
| H6086 | 5 | סֲבָחעֵֿץ Psa | סֲבָח־עֵץ Psa |
| H6095 | 4 | עצֿם wood | ע־צם wood |
| H6253 | 2 | עתֿתר see | ע־תתר see |
| H6253 | 2 | עתֿתר) in | ע־תתר) in |
| H6258 | 4 | עַתָּהכְּֿיָדֶ֑ךָ חֲכַף, | עַתָּה־כְּיָדֶ֑ךָ חֲכַף, |
| H6440 | 43 | ׳אֶתפֿ עֵלִי | ׳אֶתפ־עֵלִי |
| H6440 | 71 | פֶּרֶץעַלפְּֿנֵיפֶֿרֶץ. (d) | פֶּרֶץעַל־פְּנֵי־פֶרֶץ. (d) |
| H6465 | 3 | פעֿר); — | ף־ער); — |
| H6499 | 2 | ב׳בֿ׳ Exod | ב׳־ב׳ Exod |
| H6499 | 2 | ב׳בֿ׳ אֶחָד | ב׳־ב׳ אֶחָד |
| H6598 | 2 | [פַּתבָּֿג] (read | [פַּת־בָּג] (read |
| H6598 | 2 | פַּתבַּֿג הַמֶּלֶךְ | פַּת־בַּג הַמֶּלֶךְ |
| H6598 | 2 | פַּתבָּֿגָם 1:16, | פַּת־בָּגָם 1:16, |
| H6612 | 4 | דְַמָֿתַי פְּתָיִם | דְַ־מָתַי פְּתָיִם |
| H6817 | 12 | אֶליֿ ׳וַיַּצְעֵקאֶתהָֿעָם | אֶליֿ ׳וַיַּצְעֵקאֶת־הָעָם |
| H6833 | 4 | ׳כָּלצֿ טְהוֺרָה | ׳כָּלצ־טְהוֺרָה |
| H6903 | 9 | כָּלקֳֿבֵל כֹּל, | כָּל־קֳבֵל כֹּל, |
| H6903 | 12 | כָּלקֳֿבֵל דְּנָה | כָּל־קֳבֵל דְּנָה |
| H6903 | 12 | ׳כָּלקֳֿבֵל on | ׳כָּל־קֳבֵל on |
| H6903 | 14 | כָּלקֳֿבֵל because | כָּל־קֳבֵל because |
| H6936 | 2 | וְעַדקֿ רֶגֶל | וְעַדק־רֶגֶל |
| H7069 | 6 | הַרוֶֿה 78:54. | הַר־וֶה 78:54. |
| H7097 | 4 | וְעַרקָֿצֵהוּ גְּבוּל־מִצְרַיִם | וְעַר־קָצֵהוּ גְּבוּל־מִצְרַיִם |
| H7105 | 5 | קְ׳חֿ׳ הַיּוֺם | קְ׳־ח׳ הַיּוֺם |
| H7138 | 13 | אֵירמֿוֺאָב Jer | אֵיר־מוֺאָב Jer |
| H7186 | 6 | עַםקְֿשֵׁהעֹֿרֶף a | עַםקְֿשֵׁה־עֹרֶף a |
| H7219 | 3 | עִנְּכֵירֿוֺשׁ Deut | עִנְּכֵי־רוֺשׁ Deut |
| H7257 | 2 | מרבצֿן CIS^iv. | מרב־צן CIS^iv. |
| H7354 | 4 | רחֿם id.; | ר־חם id.; |
| H7407 | 2 | רֻכְסֵיאִֿישׁ Psa | רֻכְסֵי־אִישׁ Psa |
| H7484 | 3 | רעֿמה near | ר־עמה near |
| H7521 | 2 | רצֿו favour | ר־צו favour |
| H7521 | 2 | רצֿים good, | ר־צים good, |
| H7604 | 8 | דְַבִּֿלְתִּי הִשׁ׳ | דְַ־בִּלְתִּי הִשׁ׳ |
| H7646 | 23 | לְבָלחַֿי Psa | לְבָל־חַי Psa |
| H7698 | 2 | ׳כָּלטֿ רֶחֶם | ׳כָּלט־רֶחֶם |
| H7704 | 15 | לְַפְּֿנֵי ׳(אֶל) | לְַ־פְּנֵי ׳(אֶל) |
| H7714 | 3 | סתֿ סדתֿ,, | סת־סדתֿ,, |
| H7725 | 2 | התֿב תֿיב,, | ה־תב תֿיב,, |
| H7737 | 4 | פֶּןתִּֿשְׁוֶהלֿוֺ 26:4 | פֶּןתִּֿשְׁוֶה־לוֺ 26:4 |
| H7944 | 2 | לְַהַֿשַּׁל 2Sam | לְַ־הַשַּׁל 2Sam |
| H7980 | 5 | אַלתַּֿשְׁלֶטבִּֿי כָּל־אָ֑וֶן | אַלתַּֿשְׁלֶט־בִּי כָּל־אָ֑וֶן |
| H8147 | 4 | מִשְּׁתֵֿי Judg | מִשְּׁ־תֵי Judg |
| H8245 | 4 | לְַעָֿרֵיהֶם Jer | לְַ־עָרֵיהֶם Jer |
| H8269 | 12 | ׳יֿ׳צֿ׳שׂ Josh | ׳יֿ׳־צ׳שׂ Josh |
| H8274 | 3 | שַׁרְבּֿיט see | שַׁרְ־בּיט see |
| H8275 | 2 | שַׁרְבִֿיט noun | שַׁרְ־בִיט noun |
| H8313 | 5 | עַעֵָֿצִים), 4:21 | עַ־עֵָצִים), 4:21 |
| H8317 | 5 | עַל־הָּרֶָּֿץ), 11:43; | עַל־הָּ־רֶָּץ), 11:43; |
| H8463 | 3 | פחֿטאת she | ף־חטאת she |
| H8542 | 2 | אֶתהַֿיּ ׳מְבַכּוֺת | אֶת־הַיּ ׳מְבַכּוֺת |

## 4. hibaokok.tsv és egyéb leletek

- BDB-KONYVFELOLDAS: utana 201 → 296 (nyitott 1; 198 kivételsorból 197 találat, 99 új). A 99 a bf3ead404 adatán 0 volt besorolatlan kivételen kívüli találat: a korábbi magyar hivatkozás-javítások vissza lettek állítva (mintán: nyitott_cserek.tsv, H0001 Eszt 11:32, H0113 Neh 1:11). A szerkesztő/gazda ítéljen róla.
- HEBER-SORREND-MAGYAR-ATRENDEZ: utana 0 → 6, kesz → nyitott: H3789|7, H4985|6, H5307|4, H5769|14, H5771|6, H8415|9.
- L11-SORREND, L12-BETUCSERE: a leírás igazítva, a szám változatlan (a mérő a törölt táblát olvassa). Az adat/bdb_forras_jelolt.tsv-ben 19352 `heber_sorrend` / `jelolt_marad` sor áll (a régi táblában 19269).
- C1 vezérlőjel a héber futamban: angolul 16, forditasok 8+, a régi megjelenítés is így mutatta a páron kívül; nem rögzítettem teszttel.
- H5769|14 angol: „עד ע ׳חק” (a magyar kézi javítás „חק עד ע׳”); a régi megjelenítéssel azonos.
