# F241 KI23.4 — a közös zárólista első teljes futása a Thayer-láncon

**Mért lelet:** a zárólista a tiszta fejen a 2. tételnél megáll, mert a `folt/elotte/` mappát nem ismeri. A 15. előfolttal együtt 102 tétel ÁTMENT, 3 KIVÉTEL, 26 BUKOTT. A 26 bukásból 18 tesztfájl az alapon pontosan ugyanígy bukik. Négy bukást a listám foltjai okoztak; ezek a zárókörben javítva. Négy tétel nem teszt (6., 7., 9., 12.), okkal lent.

`scope=eszkozok/zarolista.py a 14ef7309d commitból, lánc=thayer, alap=e303e18a7, VPS | forras=a két teljes futás: ref=5ed90c368 (tiszta fej) és ref=5ed90c368 + folt/elotte/15; a zárókör rövid futása: ref=689586668 + folt/elotte/15 | ts=2026-12-25`

Nyers napló a VPS-en: `~/wt-ki23-4-javito.tmp/` (`zl_tiszta.log`, `zl_foltos.log`, `zl3_foltos.log`, `zl3_elotte.log`).

**A 12. tétel (gyors kapu) a beírás ELŐTTI ágat mérte, nem a beírt állapotot:** a zárólista a `ref`-et klónozza. A beírt és foltozott fán az E2–E39 és az F244 még nem futott.

## 1. A bukott tételek
| Tétel | Ok | Állapot |
|---|---|---|
| 4. `bdb_jelolt/teszt_bont.py` | a `bdb_szakasz_hu.tsv` fejléce a `forditasok.tsv` lenyomatát hordozza, a beírás után elavul | javítva: a beírás utolsó lépése a `hu_illeszt.py --ts 2026-12-24`; utána a teszt zöld |
| 4. `teszt_idezes.py`, `teszt_kartya.py`, `teszt_szerkezet.py` | a foltjaim hiánya: a B85 bemenet betöltője nem a jegyzék szerinti nevű, a 15 beszúrást a teszt még a régi állapotban várta | javítva a 16. folttal |
| 4. a többi 18 tesztfájl | az alapon pontosan ugyanez bukik | nem a listáé; névsor a 3. pontban |
| 6. négy szám | az angol és az olvasó 139 helyén az angol szöveg változatlan névalakja vagy héber szava áll (az angolt nem magyarítjuk); a cikkben 47 hely nem mérhető be | várt; a magyar 3269/3269 |
| 7. minőségőr | M2, M4, M5: a zárólista a rögzített alaphoz mér, és ebben a teljes BDB-lánc is benne van; az M5 3736 sora mind BDB (az ellenőr mérése). A Thayer része az e303e18a7 alaphoz mérve: M1, M2, M5 OK, M3 a 15 beszúrás miatt, M4-hez nincs `vak_thayer.tsv` | nem a listáé, ill. okkal; a jelentés 5. pontja |
| 9. nincs nyitott kérdés | a tétel csak a `JELENTES.md` fájlt nézi, és a „Nyitott kérdés: nincs” sort keresi | a nyitott pontok a szál jelentésének 7. pontjában, mind a kiadás utánra |
| 12. gyors kapu | F244: a gyűjtőág `naplok/F241_KI23_18_jelentes.md` fájljában már kiosztott döntés-helyőrző áll (a végleges száma DT445); E2–E39: az E16 és az E56 örökölt hibái | nem a listáé |

## 2. Mi kell a zárólistának a `folt/elotte/` kezeléséhez
A kódot nem javítottam. A `LANCOK['thayer']` két mezője változna, más nem:

```
'lepesek': [('folt', 'folt/elotte/*.patch'),
            ('thayer_jegyzek', 'irhato_csereterv.tsv'),
            ('beolvaszt', 'irhato_csereterv.tsv', 'thayer'),
            ('folt', 'folt/*.patch'),
            ('parancs', ['eszkozok/bdb_jelolt/hu_illeszt.py', '--ts', '2026-12-24'])],
'folt': ['folt/elotte/*.patch', 'folt/*.patch'],
```

- **Miért elöl:** a 15. folt a beolvasztót bővíti (zárt `forras_hash`-lista, üres zárójel); a lenyomat és a beírás már ezzel fut. A `folt` lépés commitol, így a `thayer_jegyzek` a foltozott HEAD-et veszi alapnak; a kettő együtt helyes.
- **Miért a végén a `hu_illeszt.py`:** e nélkül a `bdb_jelolt/teszt_bont.py` a beírt fán bukik. A `--ts` a tábla mai fejlécének napja, nem a listáé: más nappal mind a 36 621 sor proveniencia-napja átíródna.
- **Kipróbálva** egy eldobható, átírt másolaton, a tiszta fejen: 1–3. tétel ÁTMENT, 3367 sor, 0 elutasított, 16 folt (a 15. előfolttal), utómérés archívummal és nélküle RENDBEN.
- **Reprodukálás, a mai kóddal:** `python eszkozok/zarolista.py thayer --ref 5ed90c368 --alap e303e18a7 --csak 1.,2.` → „a jegyzéksor lenyomata nem készült el”. **Félrevezető üzenet:** a hibasor az utolsó kiírt sort, a hibátlannak látszó lenyomatot idézi, a valódi okot (az elutasított sorokat) nem.

## 3. Az alapon is ugyanúgy bukó tesztfájlok

**Javítás (2026-12-25):** a `teszt_adatmero.py` és a `teszt_elszamolas.py` NEM ugyanúgy bukik. A zárólista itt csak egy kiírt sort vetett össze (folyamatjelzőt, ill. az utolsó hibát); a teljes hibasorok szerint a beírt állapoton új tételük is van (`naplok/F241_KI23_4_szal_jelentes.md` 5. pont). A többi 16 fájl összevetése változatlan.

- `eszkozok/adatmero/teszt_adatmero.py`
- `eszkozok/elszamolas/teszt_elszamolas.py`
- `eszkozok/illesztes/teszt_illesztes.py`
- `eszkozok/lapgen/tesztek/teszt_bemenet.py`
- `eszkozok/olvaso_pilot/teszt_olvaso_pilot.py`
- `eszkozok/olvaso_szerver/teszt_angol_javitott.py`
- `eszkozok/olvaso_szerver/teszt_olvaso_szerver.py`
- `eszkozok/olvaso_szerver/teszt_sebesseg.py`
- `eszkozok/olvaso_szerver/teszt_szokartya_egyseges.py`
- `eszkozok/olvaso_szerver/teszt_tervor.py`
- `eszkozok/teszt_bdb_adatblokk.py`
- `eszkozok/teszt_bdb_zaras.py`
- `eszkozok/teszt_ellenoriz_11.py`
- `eszkozok/teszt_forditas_vedelem.py`
- `eszkozok/teszt_futtat.py`
- `eszkozok/teszt_glossza_api_koteg.py`
- `eszkozok/teszt_kesz_lap_hamart.py`
- `eszkozok/teszt_lektor_kerdesek.py`

Név szerinti kivétel: `teszt_lanc.py`, `teszt_szakasz_bemenet.py`, a törölt `teszt_thayer_normalizalo.py` (a 01. folt az archívumba viszi).

## 4. A zárókör rövid futása (1–3., 8., 10–11. tétel)
```
ÁTMENT      0. tiszta fa, érintetlen táblák
ÁTMENT      0. a gyűjtőág friss feje | gyűjtőág: 1009be17e, közös ős: e303e18a7
ÁTMENT      1. csere-lista | irhato_csereterv.tsv: 3367 sor
ÁTMENT      2. próbamásolat, 0 elutasított sor | FELTÉTEL: a 0 elutasított csak a próbamásolatba írt jegyzéksorral (`atemelt_naplok.tsv`) igaz; az ágon ez nincs meg; beadott sor: 3367, elutasított: 0, folt: 15
ÁTMENT      3. utómérés, archívummal | 1 napló; RENDBEN
ÁTMENT      3. utómérés, --archivum-nelkul | 1 napló; RENDBEN
ÁTMENT      8. a négy lap nyitott helyei (D98) | név szerint: 54 hely; a lapok saját szava: 27; nyitott sor összesen: 94
ÁTMENT      10. szűrő: hamis tartomány | új tartomány: 0; biztos hiba: 0, gyanú: 0, átnézve: 0
ÁTMENT      10. szűrő: hamis „kiesett igehely” mondat | megnézett jel: 124; biztos hiba: 0, gyanú: 0, átnézve: 20
ÁTMENT      10. szűrő: összetapadt szavak | megnézett szakaszpár: 1985; biztos hiba: 0, gyanú: 0, átnézve: 10
ÁTMENT      10. szűrő: elavult forras_hash | megnézett fordítássor: 17220; a lista után lett elavult: 0; biztos hiba: 0, gyanú: 0, átnézve: 0
ÁTMENT      10. szűrő: próba nélküli „hibas” | megnézett próba: 405, mérési táblával igazolt: 402; biztos hiba: 0, gyanú: 0, átnézve: 0
ÁTMENT      10. szűrő: kettőzött könyvnév | megnézett cella: 2242; biztos hiba: 0, gyanú: 0, átnézve: 0
ÁTMENT      10. szűrő: a nyitott lista valódisága | nyitott sor: 94; biztos hiba: 0, gyanú: 0, átnézve: 2
ÁTMENT      11. gyanúlista: tanúidézet | megnézett tanús sor: 622; biztos hiba: 0, gyanú: 0, átnézve: 0
ÁTMENT      11. gyanúlista: latin műcím magyarítása | megnézett névcsere: 675; biztos hiba: 0, gyanú: 0, átnézve: 12
ÖSSZESÍTŐ: RÉSZLEGES | ÁTMENT: 16
```

## 5. A teljes futás tételesen: 5ed90c368 + folt/elotte/15
```
ÁTMENT      0. tiszta fa, érintetlen táblák
ÁTMENT      0. a gyűjtőág friss feje | gyűjtőág: 1009be17e, közös ős: e303e18a7
ÁTMENT      1. csere-lista | irhato_csereterv.tsv: 3367 sor
ÁTMENT      2. próbamásolat, 0 elutasított sor | FELTÉTEL: a 0 elutasított csak a próbamásolatba írt jegyzéksorral (`atemelt_naplok.tsv`) igaz; az ágon ez nincs meg; beadott sor: 3367, elutasított: 0, folt: 14
ÁTMENT      3. utómérés, archívummal | 1 napló; RENDBEN
ÁTMENT      3. utómérés, --archivum-nelkul | 1 napló; RENDBEN
KIVÉTEL     4. törölt tesztek | várt bukás: a 01. folt a kivezetett Thayer-normalizálóval együtt az archívumba viszi (naplok/BEOLVASZTAS/thayer/folt/01_normalizalo_ki.patch)
              - az alap óta eltűnt teszt: eszkozok/lapgen/tesztek/teszt_thayer_normalizalo.py
BUKOTT      4. teszt: eszkozok/adatmero/teszt_adatmero.py | kód 1; az alapon pontosan ugyanez bukik
              - ... BDB 8000/8090 Strong
ÁTMENT      4. teszt: eszkozok/azonossag/teszt_azonossag_egyseg.py | 71 teszt, KIHAGYVA 4
BUKOTT      4. teszt: eszkozok/bdb_jelolt/teszt_bont.py | kód 1; az alapon ÁTMENT
              - FAIL: test_ellenoriz (__main__.HuIlleszt.test_ellenoriz): AssertionError: 1 != 0 : Strong (fordítással): 8099; a táblában nincs: 9 ['H0747', 'H1753', 'H3367', 'H3848', 'H4123', 'H4725', 'H6433', 'H7560', 'H8065']
ÁTMENT      4. teszt: eszkozok/bdb_jelolt/teszt_hu_illeszt.py | 35 teszt
KIVÉTEL     4. teszt: eszkozok/bdb_jelolt/teszt_szakasz_bemenet.py | várt bukás: a gyűjtőágon is bukik (naplok/F241_KI23_9_jelentes.md, „Tesztek, amelyek a gyűjtőágon is buknak”); a BDB fordítási sorait nézi, a Thayer-lista nem érinti
              - FAIL: test_kezi_regi_sor_dt_f128f (__main__.EmelesSzakaszag.test_kezi_regi_sor_dt_f128f): AssertionError: Lists differ: [('—', 'sonnet'), ('—', 'sonnet'), ('—', 'so[95 chars]et')] != [('sz1', 'sonnet'), ('sz2', 'sonnet')]
ÁTMENT      4. teszt: eszkozok/beolvaszto/teszt_beolvaszto.py | szkript: 136 teszt, 0 hiba
BUKOTT      4. teszt: eszkozok/elszamolas/teszt_elszamolas.py | kód 1; az alapon pontosan ugyanez bukik
              - HIBA: t6_azonos: KeyError: ('adat/sece_betucsere_itelet.tsv', 'L6 G0236|שְׁנָא')
BUKOTT      4. teszt: eszkozok/illesztes/teszt_illesztes.py | kód 1; az alapon pontosan ugyanez bukik
              - ERROR: test_a_lapgen_szurt_bemenetevel (__main__.H7451.test_a_lapgen_szurt_bemenetevel): KeyError: 'szakasz_sorszam'
              - ERROR: test_a_talalatok_visszakovethetok (__main__.Ertek.test_a_talalatok_visszakovethetok): KeyError: 'szakasz_sorszam'
              - ERROR: test_eltunt_szakasz_latszik (__main__.Seged.test_eltunt_szakasz_latszik): KeyError: 'szakasz_sorszam'
              - ERROR: test_minden_sorral_a_terv_szamai (__main__.H7451.test_minden_sorral_a_terv_szamai): KeyError: 'szakasz_sorszam'
              - ERROR: test_utolso_sor_es_a_proba_hianya (__main__.Ertek.test_utolso_sor_es_a_proba_hianya): KeyError: 'szakasz_sorszam'
ÁTMENT      4. teszt: eszkozok/ki16_szamlalo/teszt_adat.py | 59 teszt, KIHAGYVA 3
ÁTMENT      4. teszt: eszkozok/lapgen/tesztek/teszt_alaklista_glossza.py | 54 teszt
BUKOTT      4. teszt: eszkozok/lapgen/tesztek/teszt_bemenet.py | kód 1; az alapon pontosan ugyanez bukik
              - FAIL: test_a_mai_pillanatkepek_atmennek (__main__.Gk03Pillanatkep.test_a_mai_pillanatkepek_atmennek): AssertionError: Lists differ: [1, 7, 2] != [1, 8, 2]
ÁTMENT      4. teszt: eszkozok/lapgen/tesztek/teszt_elofordulas.py | 34 teszt
ÁTMENT      4. teszt: eszkozok/lapgen/tesztek/teszt_f269.py | 10 teszt
ÁTMENT      4. teszt: eszkozok/lapgen/tesztek/teszt_f270.py | 44 teszt
ÁTMENT      4. teszt: eszkozok/lapgen/tesztek/teszt_f270_b.py | 29 teszt
ÁTMENT      4. teszt: eszkozok/lapgen/tesztek/teszt_f280_g1.py | 39 teszt
ÁTMENT      4. teszt: eszkozok/lapgen/tesztek/teszt_f285.py | 16 teszt
ÁTMENT      4. teszt: eszkozok/lapgen/tesztek/teszt_futas.py | 15 teszt
BUKOTT      4. teszt: eszkozok/lapgen/tesztek/teszt_idezes.py | kód 1; az alapon ÁTMENT
              - FAIL: test_gk07_a_fajlok_az_olvasasokbol (__main__.Forrashalmaz.test_gk07_a_fajlok_az_olvasasokbol): AssertionError: 'B85' not found in ('B01', 'B12', 'B13', 'B47', 'B51', 'B59', 'B63', 'B65', 'B66', 'B68', 'B76', 'B80', 'B81', 'B83', 'B84', 'B73', 'B75', 'B48', 'B49', 'B50', 'B76', 'B77', 'B78', 'B8
BUKOTT      4. teszt: eszkozok/lapgen/tesztek/teszt_kartya.py | kód 1; az alapon ÁTMENT
              - FAIL: test_gk_n178_a_15_strong_a_javitott_forrasbol (__main__.Thayer.test_gk_n178_a_15_strong_a_javitott_forrasbol): AssertionError: 0 != 15
ÁTMENT      4. teszt: eszkozok/lapgen/tesztek/teszt_kartya_k47.py | 13 teszt
ÁTMENT      4. teszt: eszkozok/lapgen/tesztek/teszt_kolofon.py | 36 teszt
ÁTMENT      4. teszt: eszkozok/lapgen/tesztek/teszt_regresszio.py | 35 teszt
ÁTMENT      4. teszt: eszkozok/lapgen/tesztek/teszt_s9_hatastortenet.py | 30 teszt
ÁTMENT      4. teszt: eszkozok/lapgen/tesztek/teszt_sablontabla.py | 10 teszt
BUKOTT      4. teszt: eszkozok/lapgen/tesztek/teszt_szerkezet.py | kód 1; az alapon ÁTMENT
              - FAIL: test_gk01_bemenetenkent_egy_fuggveny (__main__.Jegyzek.test_gk01_bemenetenkent_egy_fuggveny): AssertionError: Items in the second set but not the first:
ÁTMENT      4. teszt: eszkozok/lapgen/tesztek/teszt_szocikkek.py | 45 teszt
ÁTMENT      4. teszt: eszkozok/lapgen/tesztek/teszt_szofaj_fej_glossza.py | 3 teszt
ÁTMENT      4. teszt: eszkozok/lapgen/tesztek/teszt_szotar_javitas.py | 14 teszt
ÁTMENT      4. teszt: eszkozok/lapgen/tesztek/teszt_szotar_javitas_utalasjel.py | 11 teszt
ÁTMENT      4. teszt: eszkozok/lapgen/tesztek/teszt_thayer_versszam.py | 14 teszt
ÁTMENT      4. teszt: eszkozok/minoseg/teszt_minoseg.py | szkript: OK   AT5: a tanúkapun bukó átemelt sor HIBA
BUKOTT      4. teszt: eszkozok/olvaso_pilot/teszt_olvaso_pilot.py | kód 1; az alapon pontosan ugyanez bukik
              - FAIL: test_ertekazonos_a_prototipussal (__main__.TestRegresszioProto.test_ertekazonos_a_prototipussal): AssertionError: Lists differ: ["/versek[0]/karoli_kh[4]: 'Csel 14,15' !=[476 chars],2'"] != []
              - FAIL: test_lemma_argumentum_pontosan_8_lapot_modosit (__main__.TestRegresszioProto.test_lemma_argumentum_pontosan_8_lapot_modosit): AssertionError: Items in the first set but not the second:
              - FAIL: test_versmegfeleltetes_tabla_ellentmondas_jelezve (__main__.Bovites.test_versmegfeleltetes_tabla_ellentmondas_jelezve): AssertionError: False is not true
              - FAIL: test_versszam_eltereskor_jelzes (__main__.Zsolt22.test_versszam_eltereskor_jelzes): AssertionError: '22:31' != ''
              - FAIL: test_versszam_tablak_ellentmondasa (__main__.Zsolt22.test_versszam_tablak_ellentmondasa): AssertionError: Tuples differ: ('22:1', '22:1') != ('22:2', '22:1')
BUKOTT      4. teszt: eszkozok/olvaso_szerver/teszt_angol_javitott.py | kód 1; az alapon pontosan ugyanez bukik
              - FAIL: test_bdb_angol_a_szakasztablabol (__main__.TestAngolAdatbazis.test_bdb_angol_a_szakasztablabol): AssertionError: "H1. [61 chars]abic , Sabean אב CIS^iv, 1, 37 1. 2 and others[4716 chars]GI.)" != "H1. [61 chars]abic […], Sabean אב CIS^iv, 1, 37 1. 2 and oth[4722 chars]GI.)"
              - FAIL: test_bdb_h0026_hivatkozas (__main__.TestAngolAdatbazis.test_bdb_h0026_hivatkozas): AssertionError: 'Kt 1Sam 25:18' not found in 'H26. Abigayil אֲבִיגַ֫יִל proper name, feminine (my father is joy (?) originally אבגל? (אֲבִגֵל? compare ᵑ0 below & Nö^ZMG 1883, 537 Anm2). 1 wife of Naba
ÁTMENT      4. teszt: eszkozok/olvaso_szerver/teszt_bekotes_osszevet.py | 15 teszt
ÁTMENT      4. teszt: eszkozok/olvaso_szerver/teszt_indito.py | 116 teszt, KIHAGYVA 2
ÁTMENT      4. teszt: eszkozok/olvaso_szerver/teszt_kereses.py | 36 teszt
ÁTMENT      4. teszt: eszkozok/olvaso_szerver/teszt_olvaso_alak_kapu.py | 12 teszt
ÁTMENT      4. teszt: eszkozok/olvaso_szerver/teszt_olvaso_hibak.py | 7 teszt
ÁTMENT      4. teszt: eszkozok/olvaso_szerver/teszt_olvaso_javitocsomag.py | 34 teszt
BUKOTT      4. teszt: eszkozok/olvaso_szerver/teszt_olvaso_szerver.py | kód 1; az alapon pontosan ugyanez bukik
              - FAIL: test_1moz_1_25 (__main__.TestD2PilotEgyezes.test_1moz_1_25): AssertionError: 'vers:tsk_darab' != 'gorog_szo:usz_elofordulas'
              - FAIL: test_zsolt_22 (__main__.TestD2PilotEgyezes.test_zsolt_22): AssertionError: 'heber_szo:bdb_magyar' != 'gorog_szo:usz_elofordulas'
ÁTMENT      4. teszt: eszkozok/olvaso_szerver/teszt_olvasoi_merce.py | 20 teszt
ÁTMENT      4. teszt: eszkozok/olvaso_szerver/teszt_pilot_aranymintaval.py | 22 teszt
BUKOTT      4. teszt: eszkozok/olvaso_szerver/teszt_sebesseg.py | ismert helyi bukás, kód 0; az alapon pontosan ugyanez bukik
              - ismert helyi: TestSebesseg.test_idokorlat_es_lekerdezesszam
ÁTMENT      4. teszt: eszkozok/olvaso_szerver/teszt_szintek.py | 13 teszt
ÁTMENT      4. teszt: eszkozok/olvaso_szerver/teszt_szokartya.py | 27 teszt
BUKOTT      4. teszt: eszkozok/olvaso_szerver/teszt_szokartya_egyseges.py | kód 1; az alapon pontosan ugyanez bukik
              - FAIL: test_leading_geres_nincs_a_mintan (__main__.Kapu.test_leading_geres_nincs_a_mintan): AssertionError: 'א׳ אדני אברהם' not found in 'data-blokk="szo.bdb_apparatus">\nSzótár: BDB-szócikk (Brown–Driver–Briggs) forrásadat modell-kimenet gépi feldolgozás\nLefordítva · gépi fordítás, 2026.10
ÁTMENT      4. teszt: eszkozok/olvaso_szerver/teszt_tanulmany_oldal.py | 17 teszt
ÁTMENT      4. teszt: eszkozok/olvaso_szerver/teszt_tervezo.py | 51 teszt
BUKOTT      4. teszt: eszkozok/olvaso_szerver/teszt_tervor.py | kód 1; az alapon pontosan ugyanez bukik
              - FAIL: test_sema_egyezik_az_adatbazissal (__main__.TestTervor.test_sema_egyezik_az_adatbazissal): AssertionError: Lists differ: [('hiány', 'index', 'ix_bdb_szakaszok_0')] != []
ÁTMENT      4. teszt: eszkozok/olvaso_szerver/teszt_thayer_hianyjel.py | 2 teszt
ÁTMENT      4. teszt: eszkozok/olvaso_szerver/teszt_thayer_hivatkozas.py | 3 teszt
ÁTMENT      4. teszt: eszkozok/olvaso_szerver/teszt_ubs_dbh.py | 7 teszt
ÁTMENT      4. teszt: eszkozok/olvaso_szerver/teszt_vers_szabaly.py | 6 teszt
ÁTMENT      4. teszt: eszkozok/szoto/teszt_hibrid_szotari_alak.py | 109 teszt
ÁTMENT      4. teszt: eszkozok/teszt_adatvedelem_tesztek.py | 5 teszt
BUKOTT      4. teszt: eszkozok/teszt_bdb_adatblokk.py | kód 1; az alapon pontosan ugyanez bukik
              - FAIL: test_blokk_javitas_szakasz (__main__.Javitas.test_blokk_javitas_szakasz): AssertionError: 'a forrásban `Eccl 17:10` → helyesen `Préd 7:10`' not found in '### ADATBLOKK H7223 (gépi, a projekt adataiból; nem értelmezés; max. 2500 karakter; levágás: példák/alak 3→2→1, kevesebb
              - FAIL: test_minden_kesz_szocikk_szerepel_proveniencival (__main__.KaroliTabla.test_minden_kesz_szocikk_szerepel_proveniencival): AssertionError: Lists differ: ['H0001', 'H0006', 'H0034', 'H0040', 'H0053', 'H0068', '[6005 chars]009'] != ['H0001', 'H0002', 'H0003', 'H0005', 'H0006', 'H0008', '[72830 chars]
ÁTMENT      4. teszt: eszkozok/teszt_bdb_egyreteg.py | 27 teszt
BUKOTT      4. teszt: eszkozok/teszt_bdb_zaras.py | kód 1; az alapon pontosan ugyanez bukik
              - FAIL: test_28_cimkek_valtozatlanok (__main__.DTF38f.test_28_cimkek_valtozatlanok): AssertionError: 'elavult' not found in ('kezi', 'opus') : H8415
              - FAIL: test_28_sorai_kapusor_es_normalizalo (__main__.DTF38f.test_28_sorai_kapusor_es_normalizalo): AssertionError: False is not true : ('H7121', [('1_gorog_heber', 'SERTES', 'hianyzik: ׳ק×3, י×5, ׳מועדי×1, ׳×3, עלא×2, נק×1, ׳מעיר×1, אתשמך×1, ׳נקרא×1; tobblet: ק׳×3, מועדי×1, י׳×5, על־×2, נקרא×1, מעי
              - FAIL: test_28_sorai_nem_sonnet (__main__.Cimkek.test_28_sorai_nem_sonnet): AssertionError: 'sonnet' == 'sonnet' : G1311
              - FAIL: test_f38_sorok_sonnet (__main__.Cimkek.test_f38_sorok_sonnet): AssertionError: 'elavult' != 'sonnet'
              - FAIL: test_kapusor_atmegy_f38_soron (__main__.Kapuk.test_kapusor_atmegy_f38_soron): AssertionError: False is not true : ('H0853', [('1_gorog_heber', 'SERTES', 'hianyzik: אתכל׃×1, אתמי×1, אתמה×1, תקחלך×1, אםאתה×1, אתעירד×1, אתשמך×1, מהמכה×1; tobblet: את־כל׃×1, את־מי×1, את־מה×1, אם־אתה
              - FAIL: test_normalizalo_nem_talal_javitando_helyet (__main__.Kapuk.test_normalizalo_nem_talal_javitando_helyet): AssertionError: Lists differ: [('igehely_rov', 1)] != []
ÁTMENT      4. teszt: eszkozok/teszt_bemenet_teljesseg.py | 14 teszt
ÁTMENT      4. teszt: eszkozok/teszt_d23_szamlalok.py | 20 teszt
ÁTMENT      4. teszt: eszkozok/teszt_dontes_allapot.py | 6 teszt
BUKOTT      4. teszt: eszkozok/teszt_ellenoriz_11.py | kód 1; az alapon pontosan ugyanez bukik
              - FAIL: test_pozitiv_korabbi_ts_ma_is_rendben (__main__.Szabaly11Ts.test_pozitiv_korabbi_ts_ma_is_rendben) (res='alatamasztas'): AssertionError: False is not true
              - FAIL: test_pozitiv_korabbi_ts_ma_is_rendben (__main__.Szabaly11Ts.test_pozitiv_korabbi_ts_ma_is_rendben) (res='minosites'): AssertionError: False is not true
              - FAIL: test_pozitiv_tegnapi_ts (__main__.Szabaly11Ts.test_pozitiv_tegnapi_ts) (res='alatamasztas'): AssertionError: False is not true
              - FAIL: test_pozitiv_tegnapi_ts (__main__.Szabaly11Ts.test_pozitiv_tegnapi_ts) (res='minosites'): AssertionError: False is not true
ÁTMENT      4. teszt: eszkozok/teszt_ellenoriz_13.py | 76 teszt
ÁTMENT      4. teszt: eszkozok/teszt_ellenoriz_29.py | 4 teszt
ÁTMENT      4. teszt: eszkozok/teszt_ellenoriz_30.py | 12 teszt
ÁTMENT      4. teszt: eszkozok/teszt_ellenoriz_31.py | 9 teszt
ÁTMENT      4. teszt: eszkozok/teszt_ellenoriz_32.py | 8 teszt
ÁTMENT      4. teszt: eszkozok/teszt_ellenoriz_33.py | 35 teszt
ÁTMENT      4. teszt: eszkozok/teszt_ellenoriz_35.py | 10 teszt
ÁTMENT      4. teszt: eszkozok/teszt_ellenoriz_36.py | 3 teszt
ÁTMENT      4. teszt: eszkozok/teszt_ellenoriz_37_38.py | 11 teszt
ÁTMENT      4. teszt: eszkozok/teszt_ellenoriz_vedokorlat.py | 40 teszt
ÁTMENT      4. teszt: eszkozok/teszt_f194_szopar.py | 19 teszt
ÁTMENT      4. teszt: eszkozok/teszt_f278_b.py | 5 teszt
ÁTMENT      4. teszt: eszkozok/teszt_feladatok.py | 300 teszt
ÁTMENT      4. teszt: eszkozok/teszt_folt_kapu.py | 60 teszt
ÁTMENT      4. teszt: eszkozok/teszt_folt_szamlalo.py | 57 teszt
ÁTMENT      4. teszt: eszkozok/teszt_forditas_kapuk.py | 141 teszt
BUKOTT      4. teszt: eszkozok/teszt_forditas_vedelem.py | kód 1; az alapon pontosan ugyanez bukik
              - FAIL: test_rontott_masolat_jelez (__main__.LaponAll.test_rontott_masolat_jelez): AssertionError: ('G1311', 'Thayer', 'sz3') not found in []
BUKOTT      4. teszt: eszkozok/teszt_futtat.py | ismert helyi bukás, kód 1; az alapon pontosan ugyanez bukik
              - ismert helyi: CsoportOszlop.test_regi_oszlopok_bajtra_azonosak
              - ismert helyi: Tabla.test_karoli_f85_es_tahot
              - ismert helyi: TestSebesseg.test_idokorlat_es_lekerdezesszam
BUKOTT      4. teszt: eszkozok/teszt_glossza_api_koteg.py | kód 1; az alapon pontosan ugyanez bukik
              - ERROR: test_bevesz_kapuz_javit_rogzit_beir (__main__.TeljesUt.test_bevesz_kapuz_javit_rogzit_beir): SystemExit: UBS_DNTG|G4151|004054001003000|12.37|glosszak_hu: érvényes fordítás ugyanarra a forrásra (allapot=sonnet) — nem fordul újra (F31); a pótlás csak a hiányzó és az elavult sort érinti
ÁTMENT      4. teszt: eszkozok/teszt_gorog_rovid_jelentes.py | 4 teszt
ÁTMENT      4. teszt: eszkozok/teszt_gyokerok_kapuk.py | 43 teszt
ÁTMENT      4. teszt: eszkozok/teszt_hibaok_szamlalo.py | 65 teszt
BUKOTT      4. teszt: eszkozok/teszt_kesz_lap_hamart.py | kód 1; az alapon pontosan ugyanez bukik
              - FAIL: test_egyszerusitett_kolofon_az_adatbol (__main__.Lap.test_egyszerusitett_kolofon_az_adatbol): AssertionError: '**A motívum.** A bűn következménye az 1Mózes 3–9. fejezetében nem marad az elkövetőnél: a kígyótól és az első emberpártól Kainon és Lámeken át az özönvíz egész nemzedékéig terjed, a s
              - FAIL: test_idezes_egy_helyen_helyorzo_nelkul (__main__.Lap.test_idezes_egy_helyen_helyorzo_nelkul): AssertionError: '**Hogyan idézd.** Demeter Tamás: *Biblia-Lexikon*' not found in '<!-- GENERÁLT: general.py --cel lexikon | rések: motivumok/HAMART-001.md -->\n\n# 📖 HAMART-001 — A bűn következményein
              - FAIL: test_kolofon_datum (__main__.GyorsKor.test_kolofon_datum): AssertionError: Regex didn't match: '\\| Szerkesztői átnézés és javítás \\|[^\\n|]*\\(2026\\.11\\.11–13\\) \\|' not found in '<!-- GENERÁLT: general.py --cel lexikon | rések: motivumok/HAMART-001.md -
ÁTMENT      4. teszt: eszkozok/teszt_ki_sece_betucsere.py | 19 teszt
ÁTMENT      4. teszt: eszkozok/teszt_lap_hibaszam.py | 132 teszt
ÁTMENT      4. teszt: eszkozok/teszt_lekerdez_naplo.py | 8 teszt
BUKOTT      4. teszt: eszkozok/teszt_lektor_kerdesek.py | kód 1; az alapon pontosan ugyanez bukik
              - FAIL: test_az_istentiszt_mind_a_22_kerdesehez_van_osszefoglalo (__main__.OsszefoglaloTeszt.test_az_istentiszt_mind_a_22_kerdesehez_van_osszefoglalo): AssertionError: 25 != 22
ÁTMENT      4. teszt: eszkozok/teszt_lsj_forras_javit.py | 27 teszt
ÁTMENT      4. teszt: eszkozok/teszt_muhely_allapot.py | 36 teszt
ÁTMENT      4. teszt: eszkozok/teszt_proza_1a.py | 11 teszt
ÁTMENT      4. teszt: eszkozok/teszt_proza_lefedettseg.py | 27 teszt
ÁTMENT      4. teszt: eszkozok/teszt_push_elott.py | szkript: RENDBEN  F276: új szkript a workflow-ban, a lépéslistán kívül: HIBA
ÁTMENT      4. teszt: eszkozok/teszt_sqlite_epit.py | 80 teszt
ÁTMENT      4. teszt: eszkozok/teszt_strong_util.py | 24 teszt
ÁTMENT      4. teszt: eszkozok/teszt_szamlalo_pontossag.py | 121 teszt
ÁTMENT      4. teszt: eszkozok/teszt_szotar_kisero.py | 52 teszt
ÁTMENT      4. teszt: eszkozok/teszt_szotari_gerinc.py | 103 teszt
ÁTMENT      4. teszt: eszkozok/teszt_terv_futtat.py | 124 teszt
ÁTMENT      4. teszt: eszkozok/teszt_terv_taskok.py | 65 teszt
ÁTMENT      4. teszt: eszkozok/teszt_ures_szakasz.py | 18 teszt
ÁTMENT      4. teszt: eszkozok/thayer_jelolt/teszt_bont.py | 56 teszt
ÁTMENT      4. teszt: eszkozok/thayer_jelolt/teszt_forditas_atkulcsol.py | 22 teszt
KIVÉTEL     4. teszt: eszkozok/thayer_jelolt/teszt_lanc.py | várt bukás: a teszt rögzített szakaszszáma a gyűjtőágon is elavult (17 220 sor áll a táblában); a listától független, az ellenőr leletét l. a #1515 jelentésében (E7)
              - FAIL: test_ellenoriz (__main__.Betolto.test_ellenoriz): AssertionError: 17220 != 17219
ÁTMENT      4. teszt: eszkozok/thayer_jelolt/teszt_vers_jelentes.py | 30 teszt
ÁTMENT      4. teszt: naplok/BEOLVASZTAS/thayer/teszt_osz_szamozas.py | szkript: a versszámok már be vannak írva (naplo.tsv): a mérés bemenete, a beírás előtti t
ÁTMENT      4. teszt: naplok/BEOLVASZTAS/thayer/teszt_valtozaslista.py | szkript: hibás teszt: 0
ÁTMENT      5. olvasói összevetés: naplok/BEOLVASZTAS/thayer/osszevet_thayer.py | romlott hely: 0
BUKOTT      6. négy szám: thayer | angol 517/656; `-` 2711: a hely a másik nyelvben nem jelenik meg (2), szövegcsere, a másik nyelv szövege más (2705), törlés: a megmaradt hivatkozás a másik nyelvben nem azonosítható (4); magyar 3269/3269; `-` 98: szövegcsere, a másik nyelv szövege más (98); cikk (lap nélkül mérve) 3191/3238; `-` 129: a hely a másik nyelvben nem jelenik meg (2), nem jelenik meg (29), szövegcsere, a m
              - angol thayer-00008 Thayer G2671: R a kivett szó a másik nyelvben még áll: 'Verfiuchung'
              - olvaso thayer-00008 Thayer G2671: R a kivett szó a másik nyelvben még áll: 'Verfiuchung'
              - angol thayer-00009 Thayer G2671: R a kivett szó a másik nyelvben még áll: 'כְּלָלָה'
              - olvaso thayer-00009 Thayer G2671: R a kivett szó a másik nyelvben még áll: 'כְּלָלָה'
              - angol thayer-00011 Thayer G0012: R a kivett szó a másik nyelvben még áll: 'ος'
              - olvaso thayer-00011 Thayer G0012: R a kivett szó a másik nyelvben még áll: 'ος'
              - … (a többi hibajel a négy szám és a teszt saját kimenetében)
BUKOTT      7. minőségőr: thayer | M2 bájtazonosság: HIBA (3); M3 arány: HIBA (1); M4 vak minta: HIBA (3); M5 szórend: HIBA (3736)
              - M2 bájtazonosság: HIBA (3)
              - M3 arány: HIBA (1)
              - M4 vak minta: HIBA (3)
              - M5 szórend: HIBA (3736)
ÁTMENT      8. a négy lap nyitott helyei (D98) | név szerint: 7 hely; a lapok saját szava: 27; nyitott sor összesen: 75
BUKOTT      9. nincs nyitott kérdés
              - egyik jelentés sem mondja ki: „Nyitott kérdés: nincs”
ÁTMENT      10. szűrő: hamis tartomány | új tartomány: 0; biztos hiba: 0, gyanú: 0, átnézve: 0
ÁTMENT      10. szűrő: hamis „kiesett igehely” mondat | megnézett jel: 124; biztos hiba: 0, gyanú: 0, átnézve: 20
ÁTMENT      10. szűrő: összetapadt szavak | megnézett szakaszpár: 1985; biztos hiba: 0, gyanú: 0, átnézve: 10
ÁTMENT      10. szűrő: elavult forras_hash | megnézett fordítássor: 17220; a lista után lett elavult: 0; biztos hiba: 0, gyanú: 0, átnézve: 0
ÁTMENT      10. szűrő: próba nélküli „hibas” | megnézett próba: 405, mérési táblával igazolt: 402; biztos hiba: 0, gyanú: 0, átnézve: 0
ÁTMENT      10. szűrő: kettőzött könyvnév | megnézett cella: 2242; biztos hiba: 0, gyanú: 0, átnézve: 0
ÁTMENT      10. szűrő: a nyitott lista valódisága | nyitott sor: 75; biztos hiba: 0, gyanú: 0, átnézve: 2
ÁTMENT      11. gyanúlista: tanúidézet | megnézett tanús sor: 622; biztos hiba: 0, gyanú: 0, átnézve: 0
ÁTMENT      11. gyanúlista: latin műcím magyarítása | megnézett névcsere: 675; biztos hiba: 0, gyanú: 0, átnézve: 12
BUKOTT      12. gyors kapu | kód 1
              - HIBA     F244 helyőrző-átírás (helyorzo_atiras.py --ir) [11 mp] (kilépési kód: 1)
              - HIBA     E2-E39 (futtat.py) [114 mp] (kilépési kód: 1)
              - HIBA: 2 bukott lépés: F244 helyőrző-átírás (helyorzo_atiras.py --ir); E2-E39 (futtat.py)
ÖSSZESÍTŐ: BUKOTT | BUKOTT: 26, KIVÉTEL: 3, ÁTMENT: 102
```

## 6. A teljes futás tételesen: a tiszta 5ed90c368
```
ÁTMENT      0. tiszta fa, érintetlen táblák
ÁTMENT      0. a gyűjtőág friss feje | gyűjtőág: 1009be17e, közös ős: e303e18a7
ÁTMENT      1. csere-lista | irhato_csereterv.tsv: 3367 sor
BUKOTT      2. próbamásolat, 0 elutasított sor
              - a jegyzéksor lenyomata nem készült el: bajt=1426414 sha1=846a9663a937f2d3f87e8e52de97d85d35636b33 tilto_bajt=2656 tilto_sha1=1acd00299dab2faebe7ce09040b550e74074070f engedely_bajt=- engedely_sha1=-
NEM MÉRHETŐ 3. utómérés, archívummal | a próbamásolat megállt: a jegyzéksor lenyomata nem készült el: bajt=1426414 sha1=846a9663a937f2d3f87e8e52de97d85d35636b33 tilto_bajt=2656 tilto_sha1=1acd00299dab2faebe7ce09040b550e74074070f engedely_bajt=- engedely_sha1=-
NEM MÉRHETŐ 3. utómérés, --archivum-nelkul | a próbamásolat megállt: a jegyzéksor lenyomata nem készült el: bajt=1426414 sha1=846a9663a937f2d3f87e8e52de97d85d35636b33 tilto_bajt=2656 tilto_sha1=1acd00299dab2faebe7ce09040b550e74074070f engedely_bajt=- engedely_sha1=-
NEM MÉRHETŐ 4. teszt:  | a próbamásolat megállt: a jegyzéksor lenyomata nem készült el: bajt=1426414 sha1=846a9663a937f2d3f87e8e52de97d85d35636b33 tilto_bajt=2656 tilto_sha1=1acd00299dab2faebe7ce09040b550e74074070f engedely_bajt=- engedely_sha1=-
NEM MÉRHETŐ 5. olvasói összevetés | a próbamásolat megállt: a jegyzéksor lenyomata nem készült el: bajt=1426414 sha1=846a9663a937f2d3f87e8e52de97d85d35636b33 tilto_bajt=2656 tilto_sha1=1acd00299dab2faebe7ce09040b550e74074070f engedely_bajt=- engedely_sha1=-
NEM MÉRHETŐ 6. négy szám | a próbamásolat megállt: a jegyzéksor lenyomata nem készült el: bajt=1426414 sha1=846a9663a937f2d3f87e8e52de97d85d35636b33 tilto_bajt=2656 tilto_sha1=1acd00299dab2faebe7ce09040b550e74074070f engedely_bajt=- engedely_sha1=-
NEM MÉRHETŐ 7. minőségőr | a próbamásolat megállt: a jegyzéksor lenyomata nem készült el: bajt=1426414 sha1=846a9663a937f2d3f87e8e52de97d85d35636b33 tilto_bajt=2656 tilto_sha1=1acd00299dab2faebe7ce09040b550e74074070f engedely_bajt=- engedely_sha1=-
NEM MÉRHETŐ 8. a négy lap | a próbamásolat megállt: a jegyzéksor lenyomata nem készült el: bajt=1426414 sha1=846a9663a937f2d3f87e8e52de97d85d35636b33 tilto_bajt=2656 tilto_sha1=1acd00299dab2faebe7ce09040b550e74074070f engedely_bajt=- engedely_sha1=-
NEM MÉRHETŐ 9. nincs nyitott kérdés | a próbamásolat megállt: a jegyzéksor lenyomata nem készült el: bajt=1426414 sha1=846a9663a937f2d3f87e8e52de97d85d35636b33 tilto_bajt=2656 tilto_sha1=1acd00299dab2faebe7ce09040b550e74074070f engedely_bajt=- engedely_sha1=-
NEM MÉRHETŐ 10. szűrő:  | a próbamásolat megállt: a jegyzéksor lenyomata nem készült el: bajt=1426414 sha1=846a9663a937f2d3f87e8e52de97d85d35636b33 tilto_bajt=2656 tilto_sha1=1acd00299dab2faebe7ce09040b550e74074070f engedely_bajt=- engedely_sha1=-
NEM MÉRHETŐ 11. gyanúlista:  | a próbamásolat megállt: a jegyzéksor lenyomata nem készült el: bajt=1426414 sha1=846a9663a937f2d3f87e8e52de97d85d35636b33 tilto_bajt=2656 tilto_sha1=1acd00299dab2faebe7ce09040b550e74074070f engedely_bajt=- engedely_sha1=-
BUKOTT      12. gyors kapu | kód 1
              - HIBA     F244 helyőrző-átírás (helyorzo_atiras.py --ir) [11 mp] (kilépési kód: 1)
              - HIBA     E2-E39 (futtat.py) [115 mp] (kilépési kód: 1)
              - HIBA: 2 bukott lépés: F244 helyőrző-átírás (helyorzo_atiras.py --ir); E2-E39 (futtat.py)
ÖSSZESÍTŐ: BUKOTT | BUKOTT: 2, NEM MÉRHETŐ: 10, ÁTMENT: 3
```
