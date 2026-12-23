# F241 KI23.9: a törölt BDB-tesztek lefedettsége és a csendes nullák

**Mért lelet:** 50 törölt tesztesetből 6 átkerült, 12 tárgytalan, 32 pótolva, 0 nyitott. A rafe-maqqéf feloldása 627 helyen (angol 206, magyar 217 + 204) nem áll az adatban; mind név szerint nyitva van (`naplok/BEOLVASZTAS/bdb_pr/nyitott_rafe.tsv`, gazda: KI23.5), és a teszt a listán kívüli és az elavult tételre is bukik.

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
| Maqqef.test_masodik_szo_elso_betuje | rafe-maqqéf feloldási szabály | futásidejű feloldás nincs; a kötés az adatban áll, de nem mindenütt | teszt_bdb_egyreteg.py::RegiMegjelenites.test_a_rafe_maqqef_a_szovegben_all (névsor: nyitott_rafe.tsv) | pótolva, az adat név szerint nyitva |
| Maqqef.test_mater_betus_szokezdet | rafe-maqqéf feloldási szabály | futásidejű feloldás nincs; a kötés az adatban áll, de nem mindenütt | teszt_bdb_egyreteg.py::RegiMegjelenites.test_a_rafe_maqqef_a_szovegben_all (névsor: nyitott_rafe.tsv) | pótolva, az adat név szerint nyitva |
| Maqqef.test_vegbetu_a_szohatar_utana | rafe-maqqéf feloldási szabály | futásidejű feloldás nincs; a kötés az adatban áll, de nem mindenütt | teszt_bdb_egyreteg.py::RegiMegjelenites.test_a_rafe_maqqef_a_szovegben_all (névsor: nyitott_rafe.tsv) | pótolva, az adat név szerint nyitva |
| Maqqef.test_nyitott_szotag_utan_a_szohatar_utana | rafe-maqqéf feloldási szabály | futásidejű feloldás nincs; a kötés az adatban áll, de nem mindenütt | teszt_bdb_egyreteg.py::RegiMegjelenites.test_a_rafe_maqqef_a_szovegben_all (névsor: nyitott_rafe.tsv) | pótolva, az adat név szerint nyitva |
| Maqqef.test_szon_beluli_rafe_marad | rafe-maqqéf feloldási szabály | futásidejű feloldás nincs; a kötés az adatban áll, de nem mindenütt | teszt_bdb_egyreteg.py::RegiMegjelenites.test_a_rafe_maqqef_a_szovegben_all (névsor: nyitott_rafe.tsv) | pótolva, az adat név szerint nyitva |
| Maqqef.test_nema_alef_szon_beluli | rafe-maqqéf feloldási szabály | futásidejű feloldás nincs; a kötés az adatban áll, de nem mindenütt | teszt_bdb_egyreteg.py::RegiMegjelenites.test_a_rafe_maqqef_a_szovegben_all (névsor: nyitott_rafe.tsv) | pótolva, az adat név szerint nyitva |
| Maqqef.test_sva_nem_zarja_a_szotagot | rafe-maqqéf feloldási szabály | futásidejű feloldás nincs; a kötés az adatban áll, de nem mindenütt | teszt_bdb_egyreteg.py::RegiMegjelenites.test_a_rafe_maqqef_a_szovegben_all (névsor: nyitott_rafe.tsv) | pótolva, az adat név szerint nyitva |
| Maqqef.test_token_vegi_rafe_a_szohatar_utana | rafe-maqqéf feloldási szabály | futásidejű feloldás nincs; a kötés az adatban áll, de nem mindenütt | teszt_bdb_egyreteg.py::RegiMegjelenites.test_a_rafe_maqqef_a_szovegben_all (névsor: nyitott_rafe.tsv) | pótolva, az adat név szerint nyitva |
| Maqqef.test_elozo_betu_vegbetu_alakra | rafe-maqqéf feloldási szabály | futásidejű feloldás nincs; a kötés az adatban áll, de nem mindenütt | teszt_bdb_egyreteg.py::RegiMegjelenites.test_a_rafe_maqqef_a_szovegben_all (névsor: nyitott_rafe.tsv) | pótolva, az adat név szerint nyitva |
| Maqqef.test_rovidites | rafe-maqqéf feloldási szabály | futásidejű feloldás nincs; a kötés az adatban áll, de nem mindenütt | teszt_bdb_egyreteg.py::RegiMegjelenites.test_a_rafe_maqqef_a_szovegben_all (névsor: nyitott_rafe.tsv) | pótolva, az adat név szerint nyitva |
| Maqqef.test_valtozatlan_es_idempotens | rafe-maqqéf feloldási szabály | futásidejű feloldás nincs; a kötés az adatban áll, de nem mindenütt | teszt_bdb_egyreteg.py::RegiMegjelenites.test_a_rafe_maqqef_a_szovegben_all (névsor: nyitott_rafe.tsv) | pótolva, az adat név szerint nyitva |
| Maqqef.test_a_sorrend_cserevel_egy_lepes | rafe-maqqéf feloldási szabály | futásidejű feloldás nincs; a kötés az adatban áll, de nem mindenütt | teszt_bdb_egyreteg.py::RegiMegjelenites.test_a_rafe_maqqef_a_szovegben_all (névsor: nyitott_rafe.tsv) | pótolva, az adat név szerint nyitva |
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

## 3. Nyitott: rafe-maqqéf (KI23.5)

A régi megjelenítés a `maqqef_javit`-tal a rafés egybeírást megjelenítéskor bontotta; az egyrétegű migráció csak a tanúval igazolt kötéseket írta be. A többi hely nyers. Nem mind helyes bontás (pl. „אבמע־תתר”), ezért gépi beírás nincs: 621 sor (627 hely) név szerint a `naplok/BEOLVASZTAS/bdb_pr/nyitott_rafe.tsv`-ben, egyenkénti ítéletre a KI23.5-nek.

## 4. hibaokok.tsv és egyéb leletek

- BDB-KONYVFELOLDAS: utana 201 → 296 (nyitott 1; 198 kivételsorból 197 találat, 99 új). A 99 a bf3ead404 adatán 0 volt besorolatlan kivételen kívüli találat: a korábbi magyar hivatkozás-javítások vissza lettek állítva (mintán: nyitott_cserek.tsv, H0001 Eszt 11:32, H0113 Neh 1:11). A szerkesztő/gazda ítéljen róla.
- HEBER-SORREND-MAGYAR-ATRENDEZ: utana 0 → 6, kesz → nyitott: H3789|7, H4985|6, H5307|4, H5769|14, H5771|6, H8415|9.
- L11-SORREND, L12-BETUCSERE: a leírás igazítva, a szám változatlan (a mérő a törölt táblát olvassa). Az adat/bdb_forras_jelolt.tsv-ben 19352 `heber_sorrend` / `jelolt_marad` sor áll (a régi táblában 19269).
- C1 vezérlőjel a héber futamban: angolul 16, forditasok 8+, a régi megjelenítés is így mutatta a páron kívül; nem rögzítettem teszttel.
- H5769|14 angol: „עד ע ׳חק” (a magyar kézi javítás „חק עד ע׳”); a régi megjelenítéssel azonos.
