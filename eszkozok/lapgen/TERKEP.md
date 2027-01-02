# GENERÁLT: `python eszkozok/lapgen_terkep.py --ir` — kézzel ne szerkeszd; kapu: E46 (CI). Forrás: `eszkozok/lapgen/**/*.py` (AST), `adat/lapgen_sablonok.tsv`.

# A lapgenerátor modultérképe

**Munkamegosztás** (DT1064 (3), DT1067; a szerkesztő, 2026-12-06: „Igen, írd be”): a generátor kódját a tervező gazda tervezi és ellenőrzi, a kódot az ő terve szerint olcsó alágens írja; más session vagy alágens a generátor kódjához csak a gazda tervlépése szerint nyúl (`adat/terv_lepesek.tsv`, `naplok/F241_IRANYITAS.md`), saját tervet nem kezd.

175 modul (ebből 74 teszt); 1241 sablonkulcs, ebből a kódban konstansként vagy előtaggal elérve 1206. Jelölés: `ny` nyilvános nevek, `imp` belső importok, `kulcs` sablonkulcs-csoport (db), `→sz` a kulcsok `szakasz` mezője. Az `md/` = `megjelenites/md/`.

## Lapszakaszok (szakaszok.py rendje, bekotes.py)

| # | azonosító | számít | megjelenít | kapu |
|---|---|---|---|---|
| – | fej | szamitas/eleje.szamit_fej | md/eleje.megjelenit_fej |  |
| – | kivonat | szamitas/eleje.szamit_kivonat | md/eleje.megjelenit_kivonat |  |
| – | tartalom | szamitas/eleje.szamit_ures | md/eleje.megjelenit_tartalom |  |
| – | jelmagyarazat | szamitas/eleje.szamit_ures | md/eleje.megjelenit_jelmagyarazat |  |
| 1 | dontesi_ut | szamitas/dontesi_ut.szamit | md/dontesi_ut.megjelenit | szamitas/dontesi_ut.kapu |
| 2 | elofordulasok | szamitas/elofordulas.szamit | md/elofordulas.megjelenit |  |
| 3 | kizart | szamitas/kizart.szamit | md/kizart.megjelenit | szamitas/kizart.kapu |
| 4 | szocikkek | szamitas/szocikkek.szamit | md/szocikkek.megjelenit | szamitas/szocikkek.kapu |
| ↳szocikkek | miert_fontos | szamitas/resek.szamit_miert_fontos | md/resek.megjelenit_miert_fontos |  |
| 5 | lxx | szamitas/lxx.szamit | md/lxx.megjelenit |  |
| 6 | kereszthivatkozasok | szamitas/kereszthiv.szamit | md/kereszthiv.megjelenit | szamitas/kereszthiv.kapu |
| 7 | kapcsolatok | szamitas/kapcsolatok.szamit | md/kapcsolatok.megjelenit | szamitas/kapcsolatok.kapu |
| 8 | kapcsolodo | szamitas/kapcsolatok.szamit_kapcsolodo | md/kapcsolatok.megjelenit_kapcsolodo | szamitas/kapcsolatok.kapu_kapcsolodo |
| 9 | hatastortenet | szamitas/hatastortenet.szamit | md/hatastortenet.megjelenit |  |
| 10 | ertelmezes | szamitas/resek.szamit_ertelmezes | md/resek.megjelenit_ertelmezes |  |
| 11 | modszertan | szamitas/resek.szamit_modszertan | md/resek.megjelenit_modszertan |  |
| 12 | idezes | szamitas/idezes.szamit | md/idezes.megjelenit |  |
| – | kolofon | szamitas/kolofon.szamit | md/kolofon.megjelenit | szamitas/kolofon.kapu |
| – | kizarasok_melleklet | szamitas/kizarasok.szamit | md/kizarasok.megjelenit | szamitas/kizarasok.kapu |

## Réteg: egyéb

- **lapgen/__init__** — a rétegzett lapgenerátor (F218a).
- **alakosztaly** — az alakosztály-kapu, típus szerint (GK-24; a brief 2. pontja).
  ny: AlakHiba, talalatok(), kapu() · imp: bemenet/jegyzek, szoveg
- **bekotes** — a kész szakaszok bekötése a szakaszrendbe.
  ny: bekot() · imp: md/dontesi_ut, md/eleje, md/elofordulas, md/hatastortenet, md/idezes, md/kapcsolatok, md/kereszthiv, md/kizarasok, md/kizart, md/kolofon, md/lxx, md/resek, md/szocikkek, szamitas/dontesi_ut, szamitas/eleje, szamitas/elofordulas, szamitas/hatastortenet, szamitas/idezes, szamitas/kapcsolatok, szamitas/kereszthiv, szamitas/kizarasok, szamitas/kizart, szamitas/kolofon, szamitas/lxx, szamitas/resek, szamitas/szocikkek
- **cimke_ismetles** — Bizonyítható címkeismétlés az indoklás elején és szövegében.
  ny: teljes_szovegben(), elejen()
- **dontetlen** — a teljesség-mérés döntés nélkül maradt versei (F241-KI23.26, 8. folt).
  ny: hivatkozas(), hivatkozott_tagok(), dontes_nelkul()
- **ertekek** — az adattáblák zárt értékkészletei felsorolásként.
  ny: Megbizhatosag, Igazolas, UbsForras, DbhOk, JelentesFajta, IndokFajta, PontKetesseg, JegyzetFajta, SzovetsegKod, MaradtFajta, JelFajta, FeloldasFajta, Dontes, Gyujtemeny, AjanlasFajta, MegerositesFok, KapcsolatTipus, KapcsolatSzerkezet, KapcsolatBiztossag, MotivumKapcsolatTipus, KerdesRes, ForrasAllapot, TanuForras, ResElemFajta, IrodLicenc, HordozoFajta, VizsgaltCsoport, JelolesFajta, VizsgaltJegyzetFajta, Frissesseg, Jovahagyas
- **festek** — a festékpróba (GK-08b): bizonyíték arra, hogy belső szöveg nem szivárog a lapra.
  ny: szivargasok(), proba(), main() · imp: fo, md/iro, szoveg
- **fo** — az új lapgenerátor belépési pontja.
  ny: Mod, Kornyezet, Keret, Eredmeny, szakaszrend(), nyersjel_dontes(), motivum_id_dontes(), lap_keszit(), Forrasok, takaritas_osszesites(), futtat() · imp: alakosztaly, bekotes, bemenet, bemenet/gerinc, bemenet/jegyzek, bemenet/kartya, bemenet/motivum, bemenet/szotar_javitas, ismetles, konfig, md/iro, motivum_id, munkaszo, nevelo, nyom, szakaszok, szamitas/szocikkek, szerkezet, szoveg
- **hash_or_kapu** — a regressziós mérce hash-őre a push előtti kapuban és a CI-ben (F218a, 6. ellenőrzés E1).
  ny: uj_kiadas_kulcsok(), alap_kiadasok_szoveg(), kiadas_jel_e(), referencia_utvonalak(), erintett(), main() · imp: regresszio
- **hibafajta** — hibafajta-kapuk a kész lap mondatain.
  ny: talalatok(), fajtankent(), sorok_md() · imp: ismetles, md/iro, munkaszo, szoveg · kulcs: e2(5), k3(3), s4(41), s6(1) · →sz 2, 3, 4.2, 4.6, 4.7, 4.8, 4.9, 4.14, 6
- **ismetles** — az ismétlés két kapuja a kész lap látható szövegén.
  ny: Szo, jeloles_nelkul(), szavak(), sor_szavai(), KriteriumIsmetles, kriterium_egyszer(), kriterium_hiba_szoveg(), kriterium_kapu(), Ismetles, ismetlesek() · imp: konfig, szamitas/vizsgalat, szoveg
- **konfig** — a generátor küszöbei, szűrő-halmazai és kiadási azonosítói egy helyen.
- **lapszakasz** — egy kész lap címsorának szakaszazonosítója a lapmodell szerint (F241.3, N243 (3)).
  ny: cim_alap(), terkep(), azonosito() · imp: bemenet, szakaszok · kulcs: cim(1), cim.* · →sz 2.1
- **motivum_id** — más motívum azonosítója link nélkül a kész lap látható szövegében (218c, a MOTIVUM_ID tétele).
  ny: talalatok()
- **munkaszo** — három kapu a kész lap gépi szövegén (F241.Z16, a javítókör zárása).
  ny: maszk(), mondat_reszek(), munkaszo_talalatok(), szamkezdet_talalatok(), tabla_ismetlesek(), kapu(), tabla_jegyzetek() · imp: ismetles, konfig, md/iro, szamitas/vizsgalat, szoveg
- **nevelo** — a lista- és táblaelem névelő-kapuja, a cella típusa szerint (F241.5b, D16 (c)).
  ny: elemek(), nevelos(), nevelo_helye(), mentes(), mentes_fv(), terkep_szoveg(), terkep_mentes(), terkep_idegen(), talalatok(), NeveloHiba, kapu() · imp: bemenet/jegyzek, szoveg
- **nyom** — a lap szövegdarabjainak forrásnyoma mellékfájlban (F266, a #241 Z17 lépése).
  ny: iras(), takaritas_szoveg(), olvas() · imp: konfig, md/iro, szoveg
- **regresszio** — az új lap összevetése a referenciával (F218a brief 8.1).
  ny: MerceHiba, olvas(), van_fajl(), szoveget_ir(), tsv_sorok(), sor_hash(), kapu_mod(), megszunt_utod(), hash_or(), hash_or_reszletes(), naplo_or(), alblokkok(), szakaszol(), sor_diff(), osszevet(), hibaok_tabla(), hibaok_azonositok(), engedelyek_betolt(), meres(), jelentes_szoveg(), reszletes_szoveg(), szamlalok(), szamlalo_jelentes(), main() · imp: bemenet, bemenet/hibaok, dontetlen · kulcs: d13(5), s5(10) · →sz 1, 5
- **szakaszok** — a lap szakaszmodellje: a szakaszok rendje, száma, nézete és a hozzájuk tartozó számító és megjelenítő függvény.
  ny: SzakaszLeiro, Szakaszrend · imp: konfig, szoveg · kulcs: cim.*
- **szerkezet** — a pozitív szerkezeti kapu a kész lapon (GK-25 futásidejű része; a GK-26 mutációs próba kapuja a fajta-térkép nélkül felismerhető hibákra).
  ny: SzerkezetHiba, hibak(), kapu() · imp: bemenet/jegyzek, md/iro, szoveg
- **szokincs** — a szókincs-kapu: a lapra kerülő kézi és sablonszöveg két hibája (F241.5b, D11 (1), D12, D15, D17).
  ny: talalatok(), bevezetett(), tagabb_nev()
- **szoveg** — a lap szövegének típusai (alapszabály: DT823).
  ny: SzovegHiba, SablonHiba, MondatHiany, Strong, MotivumId, Horgony, Igehely, Kezi, Forrasszoveg, Belso, Kulcs, Utvonal, Pontjel, Nev, Fajta, Hivas, nyom_gyujtes(), Lathato, proza(), idezet(), nevelo(), SablonSor, sablon(), mondatkezdo(), mondatzaro(), Kiirt, kiiras(), osszetett_horgony(), cim_horgony(), Proveniencia, prov(), prov_fuz(), prov_szoveg()
- **ujraalapoz** — a B19 lapszintű regresszió újraalapozása (F241-K57; D25: a jóváhagyott lap az ismert állapot).
  ny: tiszta_munkafa(), aktualis_commit(), general(), referencia_sorok(), referencia_szoveg(), engedely_szoveg(), ujraalapoz(), main() · imp: regresszio

## Réteg: bemenet

- **bemenet/__init__** — a bemeneti réteg: az egyetlen hely, amely adatfájlt nyit.
  imp: bemenet/alap, bemenet/elofordulas, bemenet/jegyzek, bemenet/konyvek, bemenet/nyelv
- **bemenet/alap** — a lap keretéhez tartozó kis bemenetek: befagyasztás (B59), licenc (B01), döntések (B51).
  ny: b59_befagyasztott(), Licencek, b01_licencek(), Dontesek, b51_dontesek() · imp: bemenet/jegyzek, szoveg
- **bemenet/bdb_jelek** — a BDB-szöveg jelmagyarázata (B84; F241-KI16, D7).
  ny: BdbJel, attr_escape(), b84_bdb_jelek() · imp: bemenet/jegyzek, szoveg
- **bemenet/dontes** — a vizsgálat döntésnaplója és a teljesség-mérés.
  ny: tartomany_versei(), Jelolt, jeloltnaplo_tabla(), b04_jeloltek(), Ok, Okok, b56_okok(), Kereses, b05_teljesseg(), Csoportlista, b06_csoportlista(), vers_igehely() · imp: bemenet/jegyzek, bemenet/kereszthiv, ertekek, szokincs, szoveg
- **bemenet/elofordulas** — a motívum előfordulás-sorai (B03) és a Károli-szöveg (B07).
  ny: ProvResz, ElofordulasBe, szopar_motivum(), b67_sajat_szavak(), b03_elofordulasok(), Karoli, b07_karoli() · imp: bemenet/jegyzek, bemenet/konyvek, ertekek, szoveg
- **bemenet/frissesseg** — a pillanatkép-bemenetek frissességi kapui.
  ny: fejlec_hashek(), fejlec_ellenoriz(), fejlec_kapu(), lefedettseg_b36(), lefedettseg_b38() · imp: bemenet/jegyzek
- **bemenet/gerinc** — a szótári gerinc: a szótárak tagolása, a szakaszcímkék és a szótárak saját példahelyei.
  ny: pelda_mellekmondat_nelkul(), GerincHiba, utvonal_vag(), szakasz_jel(), ala_esik(), kulcs_ala_esik(), kutatoi_kulcs(), pontos_jel(), szotaras_jel(), hanyszor(), nevelo(), forras_javitott(), lapit(), szakasz_token_glossza(), fej_glossza_szocikk(), fej_alap_gyok(), FejRovid, BdbFej, Tartomany, Peldahely, ThayerPelda, Szocikk, Gerinc, b16_szakasz_cimkek(), b17_bdb_szakaszok(), b18_bdb_szakasz_hu(), KaroliTerkep, VersJelentes, b19_bdb_vers_jelentes(), b20_thayer_szakaszok(), b21_thayer_vers_jelentes(), b22_bdb_teljes(), gerinc() · imp: bemenet/frissesseg, bemenet/jegyzek, bemenet/kartya, bemenet/kartya_lap, bemenet/konyvek, bemenet/nyelv, bemenet/szavak, bemenet/szotar_javitas, bemenet/thayer_versszam, bemenet/ubs
- **bemenet/hatastortenet** — a „9. Hatástörténet” szakasz bemenetei (S7).
  ny: OkoriSor, okori_sorok(), GorogLemma, tagnt_lemma(), TanuSor, b39_tanuk(), Valtozat, alak_tovek(), Valtozatok, b41_valtozatok(), b74_apparatus(), TargumLefedes, b64_targum(), b73_peshitta(), lxx_alapvonal(), lxx_tocsalad_tagok() · imp: bemenet/frissesseg, bemenet/jegyzek, bemenet/konyvek, bemenet/szavak, bemenet/szotari, ertekek, konfig, szoveg
- **bemenet/hibaok** — a hibaok-tábla (B83): a generált és adathibák okai (SEMA 2.88).
  ny: b83_hibaok_azonositok()
- **bemenet/irodalom** — a 12. szakasz (Irodalom és idézés) forráslistájának bemeneti oldala (S8c).
  ny: IrodFajl, irodalom_fajlok(), KulsoForras, kulso_forrasok(), szarmaztatott_forrasok() · imp: bemenet/alap, bemenet/hatastortenet, bemenet/jegyzek, bemenet/nyelv, ertekek, konfig
- **bemenet/jegyzek** — a bemeneti réteg magja: jegyzék, fájlolvasás, olvasási napló, festés.
  ny: BemenetHiba, Tabla, JegyzekSor, Olvasas, Festo, b68_jegyzek(), Bemenet · imp: szoveg
- **bemenet/jelolt** — a szegmentált idézet: a szótári szöveg és a generátor jelölései külön darabokban (S3b).
  ny: Feloldas, KaroliSzam, Jeloles, JeloltHiba, Jelolt, cserek() · imp: bemenet/jegyzek, ertekek
- **bemenet/jovahagyas** — a szerzői jóváhagyás frissessége kiadás módban (GK-27, T9; N221, DT933 (1)).
  ny: lap_utvonal(), Git, utvonalak(), hianyzo_utvonalak(), lenyomat(), frissesseg() · imp: bemenet/jegyzek, ertekek, konfig
- **bemenet/kapcsolat** — a motívum igehelyei közötti kapcsolatok és a motívumközi kapcsolatok (S6).
  ny: Kapcsolat, b45_kapcsolatok(), MotivumKapcsolat, b46_motivum_kapcsolatok(), motivumkozi_nyitott() · imp: bemenet/dontes, bemenet/jegyzek, bemenet/kereszthiv, bemenet/konyvek, ertekek, szoveg
- **bemenet/karoli_kereso** — a Károli teljes szövegén kereső olvasó találata (F270, K8): a bemeneti oldal.
  ny: szo_kis(), KeresoIndex, karoli_kereso() · imp: bemenet/elofordulas, bemenet/karoli_szo
- **bemenet/karoli_szo** — a Károli-fordítás magyar szavainak bemenetei (a 4.13 és a 4.14 ponthoz).
  ny: SzotariAlakok, b55_szotari_alakok(), b53_karoli_pontok(), Nyelvtani, b69_nyelvtani(), szavak(), szoalak(), kotelezo_karoli_szo()
- **bemenet/kartya** — a 4.2 kártya szövegeinek feldolgozása (S3b): a szótári szöveg szegmentált idézetként.
  ny: hivatkozasok(), atvaltott(), nem_tartalek(), szotari_hivatkozasok(), elso_tagmondat(), alak_utani_glossza(), gondolatjel_utani_glossza(), alakkal_nyilik(), Bekezdes, mark_nyit(), csonk(), kiejtes_jel(), kiemel(), izolal(), rovidites(), szakszavak(), karoli_szamozas(), azonosito_kapu(), TakaritasTorles, takaritas_torlesei(), takaritas(), belso_jelek_torlese(), digitalizalas_jelei(), bdb_jelek(), nfc(), Keret, Pontok, bizonytalan_kodok(), idezo_pontok(), ketes_pont(), mas_igetorzs(), pelda_ketes_szo(), bdb_pontok(), utvonal_vag(), hivatkozas_szam(), latott_kulcsok(), kiejtes_potlas(), thayer_pontok() · imp: bemenet/bdb_jelek, bemenet/gerinc, bemenet/jegyzek, bemenet/jelolt, bemenet/szavak, ertekek, konfig, szoveg
- **bemenet/kartya_lap** — a 4.2 Mélységi szócikk kártyáinak tartalma (S3b: BDB; S3c: Thayer).
  ny: b58_tiltott_fordulatok(), OlvasoiSor, PontNev, HelyCsoport, Osszecsukott, AppElem, Kartya, Kornyezet, Glossza, reszletek(), szakasz_token_glossza(), sajat_cimszo_kell(), tartomany_bontas(), bdb_kartya(), thayer_kartya(), kiejtes_menet() · imp: bemenet/gerinc, bemenet/jelolt, bemenet/kartya, bemenet/thayer_versszam, szoveg
- **bemenet/kereszthiv** — a két hagyományos kereszthivatkozás-gyűjtemény a 6. szakaszhoz és a Minősítéshez (S5).
  ny: Utalas, b44_tsk(), tsk_par_szavazatok(), b72_karoli_kh_javitott(), b43_karoli_kh(), karoli_igazolja(), Ajanlas, IndokDarab, KhJelolt, ProvSor, cimke_tartalom_ismetles(), cimke_ismetles(), ajanlasbol(), naplobol(), kereszthivbol_vizsgalt(), jelolt_kimarad(), nem_olvasoi(), nevelo_felold(), kereszthiv_jeloltek() · imp: bemenet/dontes, bemenet/jegyzek, bemenet/konyvek, bemenet/olvasoi_indok, cimke_ismetles, ertekek, szoveg
- **bemenet/kolofon** — a Kolofon saját bemenetei (S8d): a lap kiadásai, átnézései és javításai (B48), a modell- lektor kérdéslistája (B49), a közel-keleti határ motívumai (B50) és a közel-kele…
  ny: datum_ertek(), Kiadas, KiadasiAdatok, b48_kiadasi_adatok(), Lektor, b49_lektor(), KozelKeleti, b50_kozel_keleti(), b75_kozel_keleti_reteg() · imp: bemenet/jegyzek, ertekek, konfig
- **bemenet/konyvek** — a könyvek rendje, szövetsége és teljes neve (B63).
  ny: Konyvek, b63_konyvek(), b80_karoli_konyvalak() · imp: bemenet/jegyzek, szoveg
- **bemenet/lxx** — az „5. LXX-fordítói döntések” szakasz és a 4.6 (LXX-híd) bemenetei (S4).
  ny: ekezet_nelkul(), lxx_vers(), LxxSzo, Septuaginta, septuaginta(), Dontes, LxxDontesSorok, dontes_sorok(), Tarsitas, lxx_tarsitasok(), koznev_tulajdonnevre(), tulajdonnevi_lemma(), azonos_alak() · imp: bemenet/jegyzek, konfig, szoveg
- **bemenet/motivum** — a motívum saját sora, a szavak rövid jelentése és a kézi forrás nyitott kérdései.
  ny: MotivumSor, b02_motivum(), kriterium_szoveg(), LancMag, lanc_mag(), tagabb_kor_rovid(), Rovid, RovidJelentes, b15_heber_glosszak(), rovid_jelentes(), b47_resek(), nyitott_kerdesek(), ResSor, Res, kezi_res() · imp: bemenet/jegyzek, bemenet/nyelv, bemenet/szavak, bemenet/ubs, konfig
- **bemenet/nave** — a tematikus index (Nave, 1897) bemenetei a 4.12 ponthoz.
  ny: TemaNev, Nave, b57_nave_sorok(), b70_tema_dontesek(), b71_tema_nevek(), nave(), vers() · imp: bemenet/elofordulas, bemenet/jegyzek, szoveg
- **bemenet/nyelv** — a látható szókészlet két táblája: a névtábla (B65) és a sablontábla (B66).
  ny: NevHiba, Nevtabla, Sablonok, Nyelv, b65_nevtabla(), cimke_cellaalakok(), folerendelt_mondatkezdo(), ok_cellaalakok(), ok_leiras_cellaalakok(), b66_sablonok(), nyelv() · imp: bemenet/dontes, bemenet/jegyzek, szoveg
- **bemenet/nyelvi_hatter** — a 4.8 pont (Nyelvi háttér) görög részének bemenetei.
  ny: Hivatkozasok, b25_hivatkozasok(), modul_hash(), Lsj, b26_lsj(), b77_lsj_forras_javitas(), LxxDontesek, b37_lxx_dontesek(), RokonIrasok, b24_rokon_irasok(), irott_alakok(), RokonAlak, RokonSor, Visszhang, b38_visszhang() · imp: bemenet/jegyzek, bemenet/szavak, konfig, szoveg
- **bemenet/olvasoi_indok** — B76: a döntésnapló indoklásának kézzel írt olvasói alakja (F241.5b, D15 (1)).
  ny: indok_hash(), lathato_reszek(), egyversu(), olvasoi_hibak(), OlvasoiIndoklasok, b76_olvasoi_indoklasok() · imp: bemenet/dontes, bemenet/jegyzek, bemenet/nyelv, bemenet/vizsgalt, szokincs · kulcs: fej(1) · →sz fej
- **bemenet/szakirodalom** — a vitatott pontok lektorált szakirodalma (B40, `adat/vitatott_forrasok.tsv`).
  ny: VitatottForras, b40_vitatott_forrasok() · imp: bemenet/jegyzek
- **bemenet/szavak** — a héber és a görög szöveg szavai a kiejtésükkel: egy kiejtés-szolgáltatás.
  ny: Szo, b08_tahot(), b09_tagnt(), b12_kiejtes_tablak(), Parositas, parositas_konyvtara(), b54_karoli_parok(), b10_lemmak(), heber_alsorok(), heber_pontozott(), b13_heber_gepi(), Kiejtes, gorog_alak_tovek(), gorog_gepi_atiras(), kiejtes(), latott_kulcsok(), potlas_helyek() · imp: bemenet/jegyzek, bemenet/szotari, konfig, szoveg
- **bemenet/szo_eredet** — a 4.8 pont (Nyelvi háttér) szó-eredet sorainak bemenete (F263, DT1040).
  ny: Forras, Hallgatas, Allitas, SzoEredet, norm_gorog(), norm_heber(), zarojel_szuro(), b79_szo_eredet(), egyesitett_kulcs() · imp: bemenet/gerinc, bemenet/jegyzek, szoveg
- **bemenet/szotar_javitas** — B78: a szótári magyar szöveg javítótáblája és a nyersjel-kapu (218c 3. gyökér).
  ny: SzotarHuJavitas, nyersjel_talalatok(), utalasjelek(), zarojel_hibak(), nyersjel_kapu(), nyersjel_hibak(), b78_szotar_hu_javitas() · imp: bemenet/jegyzek
- **bemenet/szotari** — a „Szótári háttér” szakasz kisebb bemenetei.
  ny: nyelv_kulcs(), Szerepek, b52_szerepek(), TwCikk, b29_tw(), b30_twot(), Domenek, b31_domenek(), LxxParok, b36_lxx_parok(), b35_lxx_szo_versszam(), lxx_lemmak(), nfc(), Sece, sece_javitas_ertelmez(), sece_itelet_ertelmez(), sece_homonim_itelet_ertelmez(), pontcim_itelet_ertelmez(), b82_sece_javitas(), b28_sece(), b81_sece_homonim_alsor(), b42_szarmazas(), lemma_strong_index() · imp: bemenet/frissesseg, bemenet/jegyzek, bemenet/szavak, szoveg
- **bemenet/thayer_versszam** — a Thayer magyar szövegének hivatkozásai a Károli számozásával (241 KI23.4).
  ny: atir(), van_hianyjel(), b85_thayer_versszam(), alkalmaz()
- **bemenet/ubs** — az UBS-szótárak igehelyszintű jelentései és a fordítások.
  ny: Forditas, Forditasok, b14_forditasok(), UbsDntg, b32_ubs_dntg(), UbsDbh, b33_ubs_dbh(), Versmegfeleltetes, b34_versmegfeleltetes(), usz_versek() · imp: bemenet/konyvek, ertekek
- **bemenet/vizsgalt** — a vizsgált helyek döntésnaplójának soronkénti szerkezete a „3. Kizárt és vizsgált helyek” táblájához (S9a).
  ny: Jeloles, Jegyzet, VizsgaltSor, nyom_lapra(), indoklas_bontas(), vizsgalt_sorok(), osszevonas_kulcs(), kozos_zaro(), proveniencia_harmasok(), proveniencia_csere(), prov_olvasoi() · imp: bemenet/dontes, bemenet/jegyzek, bemenet/kereszthiv, bemenet/konyvek, bemenet/nyelv, bemenet/olvasoi_indok, ertekek, szoveg

## Réteg: számítás

- **szamitas/__init__**
- **szamitas/dontesi_ut** — az „1. Döntési út” szakasz lapmodellje (1.1–1.5).
  ny: Targy, LancSzo, MaradtHely, MaradtCsoport, Hatareset, DontesiUt, szamit(), kapu() · imp: bemenet, bemenet/dontes, bemenet/motivum, bemenet/szavak, bemenet/vizsgalt, ertekek, szamitas/kereszthiv, szamitas/lxx, szamitas/vizsgalat, szoveg
- **szamitas/eleje** — a lap kerete, első rész (S8a): a lap eleje (cím, meghatározás, kritérium, tágabb kör), a Kivonat, a Tartalomjegyzék és a Jelmagyarázat modellje.
  ny: Fej, szamit_fej(), Kivonat, szamit_kivonat(), Ures, szamit_ures() · imp: bemenet/jegyzek, bemenet/motivum, szoveg
- **szamitas/elofordulas** — a „2. Előfordulások” szakasz és a „2.1 Az igehelyek szövege” pont lapmodellje.
  ny: Osszegzes, VersSzoveg, IgehelyTetel, SzoAlak, UbsGlossza, UbsOk, UbsToken, UbsCella, SorJegyzet, ElofordulasSor, ElofordulasSzakasz, ubs_cellak(), ubs_szo_tokenek(), szamit() · imp: bemenet, bemenet/elofordulas, bemenet/gerinc, bemenet/szavak, bemenet/ubs, ertekek, konfig, szamitas/szotari_gerinc, szoveg
- **szamitas/hatastortenet** — a „9. Hatástörténet: ókori fordítások és értelmezők” szakasz (S7).
  ny: Forditas, Hiany, CellaFajta, OkoriSzo, Elteres, OkoriCella, Sav, Alapvonal, LxxFajta, LxxMondat, EgyesitesFajta, Egyesites, Utalas, Mondat, OszSor, BetoldasFajta, BetoldasCella, BetoldasSor, OszTabla, UszVulgata, UszValtozat, UszMit, UszSor, UszTabla, Tanu, Tanuk, Hatastortenet, szam_rag(), szamit() · imp: bemenet, bemenet/hatastortenet, bemenet/lxx, bemenet/motivum, bemenet/szavak, bemenet/szotari, ertekek, konfig, szamitas/nyelvi_hatter, szamitas/szocikkek, szamitas/szotari_tipusok, szoveg
- **szamitas/idezes** — „12. Irodalom és idézés” (S8c): a szakasz modellje.
  ny: Licenc, SzotarSor, AdatSor, Hivatkozas, Idezes, licenc_lista(), szamit() · imp: bemenet/irodalom, bemenet/kolofon, bemenet/szakirodalom, ertekek, szoveg
- **szamitas/kapcsolatok** — a „7. Kapcsolatok” szakasz, az Alátámasztás és a „8. Kapcsolódó motívumok” szakasz lapmodellje (S6).
  ny: KapcsolatSor, GrafEl, AlatSor, Alatamasztas, KapcsolatSzakasz, MotivumKapcsolatSor, KapcsolodoSzakasz, szamit(), kapu(), szamit_kapcsolodo(), kapu_kapcsolodo() · imp: bemenet, bemenet/kapcsolat, ertekek, konfig, szamitas/kereszthiv, szamitas/vizsgalat, szoveg
- **szamitas/kartya** — a 4.2 Mélységi szócikk lapmodellje (S3b: BDB; S3c: Thayer).
  ny: OlvasoiFajta, Tartalom, PontFajta, Bizonytalansag, AppFajta, Karoli, KartyaJel, TagoltGlossza, OlvasoiSor, PontNev, HelyCsoport, Vazlat, Futam, AppElem, Megjegyzes, TartomanyHely, UbsElem, Kartya, darabok(), thayer_forras(), modell(), ubs_sor() · imp: bemenet/jelolt, bemenet/kartya_lap, bemenet/ubs, ertekek, konfig, szamitas/szotari_tipusok, szoveg
- **szamitas/kereszthiv** — a „6. Kereszthivatkozások” szakasz és a Minősítés lapmodellje (S5).
  ny: KhUtalas, KhHely, MinPar, Miert, StrongHiv, IndokResz, MinJelolt, Minosites, KhSzakasz, ajanlas_miert(), motivum_nev(), indok_resz(), osszekotott_parok(), szamit(), kapu() · imp: bemenet, bemenet/dontes, bemenet/kereszthiv, bemenet/motivum, bemenet/nyelv, ertekek, konfig, szamitas/vizsgalat, szoveg
- **szamitas/kizarasok** — a kizárt és vizsgált versek mellékletének lapmodellje.
  ny: KonyvSor, MellekletIndok, MellekletOk, Melleklet, szamit(), korny_versek(), kapu() · imp: bemenet, bemenet/dontes, bemenet/konyvek, bemenet/motivum, bemenet/vizsgalt, ertekek, szamitas/kereszthiv, szamitas/vizsgalat, szoveg
- **szamitas/kizart** — a „3. Kizárt és vizsgált helyek” szakasz lapmodellje (S9a).
  ny: KapuHiba, SzoNev, Jeloles, Jegyzet, TablaSor, CsoportTabla, OkSor, KizartSzakasz, jeloles_modell(), csoportos_sor(), szamit(), kapu() · imp: bemenet, bemenet/konyvek, bemenet/motivum, bemenet/nyelv, bemenet/szavak, bemenet/vizsgalt, ertekek, konfig, szamitas/kereszthiv, szamitas/vizsgalat, szoveg
- **szamitas/kolofon** — a Kolofon (S8d): a szakasz modellje.
  ny: Szerzoseg, ForrasNev, MegjelolesMondat, MegjelolesCimke, KeziRes, KolofonMezo, KiadasSor, LektorSor, ForrasSor, Megjeloles, Kolofon, licenc_meres(), licenc_hianyok(), szamit(), kapu() · imp: bemenet, bemenet/irodalom, bemenet/jegyzek, bemenet/jovahagyas, bemenet/kolofon, bemenet/motivum, ertekek, konfig, szakaszok, szamitas/idezes, szamitas/vizsgalat, szoveg
- **szamitas/lxx** — az „5. LXX-fordítói döntések” szakasz lapmodellje és a 4.6 (LXX-híd) számai (S4).
  ny: lemma_tulajdonnevi(), tars_szo(), Itelet, GorogFajta, Kulcsszo, Gorog, LxxHely, LxxSor, Szamlalo, SzoSzamlalo, HidFok, hid_fok(), Osszevetes, osszevetes(), szamit(), SzoMondat, TarsElem, Tarslista, LxxHid, formula_neve(), formula_neve_sorokbol(), hid(), egyezes_kapu() · imp: bemenet, bemenet/lxx, bemenet/szavak, bemenet/szotari, konfig, szamitas/szocikkek, szamitas/szotari_sece, szamitas/szotari_tipusok, szamitas/vizsgalat, szoveg
- **szamitas/nyelvi_hatter** — a 4.8 pont (Nyelvi háttér) héber része.
  ny: HeberSzoHatter, Megjegyzes, RokonAlak, RokonNyelvSor, Hiany, RokonSzo, HeberHatter, lanc_szavak(), lanc_szo(), szamit() · imp: bemenet, bemenet/gerinc, bemenet/motivum, bemenet/nyelvi_hatter, bemenet/szavak, konfig, szamitas/szotari_tipusok, szoveg
- **szamitas/resek** — a kézi rések modellje (S8b): a 4. szakasz „Miért fontos ez a lelet” rése, a 10. Értelmezés és a 11. Módszertan.
  ny: Szakirodalom, ForrasNev, ResElem, Res, szamit_miert_fontos(), szamit_ertelmezes(), szamit_modszertan() · imp: bemenet/jegyzek, bemenet/motivum, bemenet/szakirodalom, ertekek, szoveg
- **szamitas/szo_eredet** — a 4.8 pont (Nyelvi háttér) szó-eredet sorainak modellje (F263, DT1040).
  ny: Forras, Hallgatas, Viszony, EredetAllitas, EredetSzo, szamit(), kapu() · imp: bemenet/szo_eredet, szamitas/szotari_tipusok, szamitas/vizsgalat, szoveg
- **szamitas/szocikkek** — a „Szótári háttér” szakasz lapmodellje.
  ny: Nyelv, Fok, fok(), ForditasFajta, ForditasJelzes, ForditasAllapot, AttekintoSor, SzoJelentes, Teologiai, DomenSor, VersenkentiSzo, Versenkenti, HatterFajta, LsjSzulo, GorogHatter, Nyelvresz, Szocikkek, tablaban(), motivum_szavai(), Tarsulas, tarsulas(), forrasok(), elavult_jelez(), szamit(), pont_szamozas(), pont_horgony(), kapu() · imp: bemenet, bemenet/bdb_jelek, bemenet/gerinc, bemenet/kartya, bemenet/kartya_lap, bemenet/motivum, bemenet/nyelvi_hatter, bemenet/szavak, bemenet/szotari, bemenet/ubs, konfig, szamitas/elofordulas, szamitas/kartya, szamitas/lxx, szamitas/nyelvi_hatter, szamitas/szo_eredet, szamitas/szotari_karoli, szamitas/szotari_nave, szamitas/szotari_sece, szamitas/szotari_tipusok, szamitas/vizsgalat, szoveg
- **szamitas/szotari_gerinc** — a „Jelentés (a szó)” oszlop: egy szó jelentéscímkéje egy versen.
  ny: SzocikkNev, SzakaszJel, Indok, TokenJelentes, token_jelentes() · imp: bemenet/gerinc, bemenet/kartya, ertekek, szamitas/vizsgalat, szoveg
- **szamitas/szotari_karoli** — a Károli-fordítás magyar szavai: a 4.13 (Károli-megfelelők) és a 4.14 (rejtett és hamis párhuzam) pont lapmodellje.
  ny: Megfelelo, SzoMeres, Megfelelok, Kulcsszavas, Rejtett, HamisVers, HamisKonyv, Mogott, Parhuzam, KaroliPontok, egyutt_versek(), szamit() · imp: bemenet, bemenet/karoli_kereso, bemenet/karoli_szo, bemenet/szavak, konfig, szamitas/szotari_tipusok, szamitas/vizsgalat, szoveg
- **szamitas/szotari_nave** — a 4.12 pont (tematikus index) lapmodellje.
  ny: TemaNev, Altetel, Tema, Tematikus, szamit(), kapu() · imp: bemenet, bemenet/motivum, bemenet/nave, konfig, szamitas/vizsgalat, szoveg
- **szamitas/szotari_sece** — a „Megfelelők a másik nyelven” pont: a kétnyelvű szótár (SECE) megfelelői.
  ny: Maradek, SeceSor, SeceTabla, JelentesesSzo, HidCsalad, HidPontos, Sece, szamolo(), szamit() · imp: bemenet/szotari, konfig, szamitas/szotari_tipusok, szamitas/vizsgalat, szoveg
- **szamitas/szotari_tipusok** — a „Szótári háttér” szakasz pontjainak közös adatosztályai (a szó, a rövid jelentés, a fordítás-állapottal jelölt rövid szöveg).
  ny: Szo, Jelentes, Szoveg · imp: szoveg
- **szamitas/vizsgalat** — a vizsgálat számai: mi tartozik a motívumhoz, mi esett ki és miért.
  ny: KapuHiba, adatallitas(), html_ben(), Pelda, OkCsoport, Kereses, Vizsgalat, szamit(), kapu() · imp: bemenet, bemenet/dontes, bemenet/konyvek, dontetlen, konfig, szoveg

## Réteg: megjelenítés

- **megjelenites/__init__**
- **md/__init__**
- **md/dontesi_ut** — az „1. Döntési út” szakasz (1.1–1.5).
  ny: megjelenit() · imp: ertekek, md/keret, szakaszok, szoveg · kulcs: cim(6), d1(3), d11(6), d12(18), d13(24), d14(17), d14.nev.*, d15(5), ertek(1), fej(1), jel(1), kz(1) · →sz 1, fej, keret, melleklet
- **md/eleje** — a lap kerete, első rész (S8a): a lap eleje, a Kivonat, a Tartalomjegyzék és a Jelmagyarázat.
  ny: megjelenit_fej(), megjelenit_kivonat(), tartalom_elemek(), megjelenit_tartalom(), megjelenit_jelmagyarazat() · imp: konfig, md/iro, md/keret, szakaszok, szamitas/szocikkek, szoveg · kulcs: cim(4), fej(9), jm(39), kivonat(1), tartalom(3) · →sz Jelmagyarázat, Kivonat, Tartalomjegyzék, fej, keret
- **md/elofordulas** — a „2. Előfordulások” szakasz és a „2.1 Az igehelyek szövege” pont.
  ny: ures_jel_kulcs(), megjelenit() · imp: ertekek, md/iro, md/keret, szamitas/vizsgalat, szoveg · kulcs: cim(2), e2(101), e2.jelentes.*, e2.ubs.*, e21(5), ertek(1), jel(1), lista(1) · →sz 2, 2.1, keret
- **md/hatastortenet** — a „9. Hatástörténet: ókori fordítások és értelmezők” szakasz (S7).
  ny: megjelenit() · imp: ertekek, konfig, md/dontesi_ut, md/iro, md/keret, md/szocikkek, szamitas/hatastortenet, szamitas/szocikkek, szamitas/vizsgalat, szoveg · kulcs: cim(4), e2(1), ertek(1), jel(1), s4(2), s9(179) · →sz 2, 4, 4.8, 9, keret
- **md/idezes** — „12. Irodalom és idézés” (S8c).
  ny: licenc_szoveg(), megjelenit() · imp: ertekek, md/keret, szoveg · kulcs: cim(1), irod(7), irod.licenc.* · →sz 12, keret
- **md/iro** — a Markdown-lap írója.
  ny: Jel, lj_hivatkozas(), lj_fej(), horgony_jel(), behuzas(), mermaid_csucs_nyit(), mermaid_el_nyit(), mermaid_el_zar(), lap_link_zar(), KeszSor, Lapiro, lap_szoveg() · imp: konfig, szoveg
- **md/kapcsolatok** — a „7. Kapcsolatok” szakasz, az Alátámasztás és a „8. Kapcsolódó motívumok” szakasz (S6).
  ny: olvasoi(), megjelenit(), olvasoi_kapcsolodo(), megjelenit_kapcsolodo() · imp: ertekek, konfig, md/elofordulas, md/iro, md/keret, szoveg · kulcs: cim(1), e2(1), ertek(1), jel(1), s4(1), s7(35), s8(24) · →sz 2, 4, 7, 7 Alátámasztás, 8, keret
- **md/kartya** — a 4.2 Mélységi szócikk kártyái.
  ny: darabok(), kartya(), melysegi() · imp: ertekek, md/iro, md/keret, szamitas/kartya, szoveg · kulcs: lista(1), s4(85), s4.p2.app.fejcim.*, s4.p2.app.teljes.*, s4.p2.bevezeto.*, s4.p2.bevezeto.dolt.*, s4.p2.bizonytalan.*, s4.p2.cim.*, s4.p2.rend.* · →sz 4, 4.2, keret
- **md/kereszthiv** — a „6. Kereszthivatkozások” szakasz és a Minősítés (S5).
  ny: olvasoi(), min_olvasoi(), miert(), indok_darab(), indok_cella(), megjelenit() · imp: ertekek, konfig, md/iro, md/keret, md/lxx, szoveg · kulcs: cim(1), k3(1), s6(55), s6.min.lelet.*, szam(1) · →sz 3, 6, 6 Minősítés, keret
- **md/keret** — a szakaszok közös kerete: címsor, a generált blokk nyitó és záró jelölője.
  ny: szamozott_cim(), szakasz_cim(), szakasz_horgony(), blokk_nyit(), blokk_zar(), melleklet_ok_cim(), olvasoi_bekezdes() · imp: konfig, md/iro, szoveg · kulcs: cim(1), kz(2) · →sz keret, melleklet
- **md/kizarasok** — a kizárt és vizsgált versek melléklete (külön nézet: `<ID>_KIZARASOK.md`).
  ny: megjelenit() · imp: konfig, md/iro, md/kereszthiv, md/keret, szoveg · kulcs: d12(1), kz(18), s6(1) · →sz 1, 6 Minősítés, melleklet
- **md/kizart** — a „3. Kizárt és vizsgált helyek” szakasz (S9a).
  ny: miert_csoportos(), miert(), jegyzet(), indok_cella(), olvasoi(), megjelenit() · imp: ertekek, konfig, md/dontesi_ut, md/iro, md/kereszthiv, md/keret, md/szocikkek, szakaszok, szamitas/kizart, szoveg · kulcs: cim(3), d12(1), e2(1), fej(1), jel(1), k3(59), k3.forras.honnan.*, s4(1), s6(7), szam(1) · →sz 1, 2, 3, 4, 6, 6 Minősítés, fej, keret
- **md/kolofon** — a Kolofon (S8d).
  ny: megjelenit() · imp: md/idezes, md/iro, md/keret, szakaszok, szamitas/kolofon · kulcs: cim(2), cim.*, fej(1), kolofon(64), kolofon.megjeloles.cimke.*, kolofon.megjeloles.folytatas.*, kolofon.mezo.* · →sz Kolofon, Kolofon,, fej, keret
- **md/lxx** — az „5. LXX-fordítói döntések” szakasz (S4).
  ny: szamnev(), jelzo(), hid_bekezdes(), nincs_gorog_mondat(), magyarazat(), megjelenit(), osszesites(), rovid_mondat(), szavankent_all(), hid() · imp: md/keret, md/szocikkek, szamitas/hatastortenet, szamitas/lxx, szoveg · kulcs: d12(2), jel(1), s4(30), s5(52), s5.itelet.*, s5.jelzo.*, s5.osszesites.eset.*, szam(1), szamnev.* · →sz 1, 4.6, 5, keret
- **md/resek** — a kézi rések (S8b): a 4. szakasz „Miért fontos ez a lelet” rése, a 10. Értelmezés és a 11. Módszertan.
  ny: megjelenit_miert_fontos(), megjelenit_ertelmezes(), megjelenit_modszertan() · imp: ertekek, md/keret, szamitas/resek · kulcs: cim(1), res(6) · →sz 4 Miért fontos, 10, 11, rések
- **md/szocikkek** — a „Szótári háttér” szakasz: a váz, az áttekintő tábla és a szótári pontok.
  ny: szo_iras(), szoveg_allapottal(), jelentes(), szo_nevelovel(), megjelenit() · imp: konfig, md/elofordulas, md/iro, md/kartya, md/keret, md/lxx, md/szotari_karoli, md/szotari_nave, szamitas/nyelvi_hatter, szamitas/szo_eredet, szamitas/szocikkek, szamitas/vizsgalat · kulcs: cim(5), cim.szocikkek.nyelv.*, d12(3), e2(2), ertek(1), jel(1), s4(122), s4.att.labjegyzet.resz.*, s4.bevezeto.darab.*, s4.bevezeto.fo.*, s4.bevezeto.fo.egy.*, s4.bevezeto.hiv.*, s4.bevezeto.lista.*, s4.nyelv.*, s4.p1.bevezeto.*, s4.p3.bevezeto.*, s4.p7.bevezeto.*, s4.p7.nincs_lista.*, s4.p7.tabla_cim.*, s4.p7.zaro.*, s4.p9.kov.*, s4.p9.sor.*, s4.p9.sor.nincs.* · →sz 1, 2, 4, 4 Áttekintés, 4.1, 4.3, 4.4, 4.7, 4.8, 4.9, keret
- **md/szotari_karoli** — a 4.13 (Károli-megfelelők) és a 4.14 (rejtett és hamis párhuzam) pont.
  ny: forrassor(), megfelelok(), kovetkezo(), parhuzam() · imp: konfig, md/iro, md/keret, szoveg · kulcs: d14(1), ertek(1), s4(44) · →sz 1, 4, 4.13, 4.14, keret
- **md/szotari_nave** — a 4.12 pont (tematikus index: témák és igehely-hivatkozások).
  ny: tematikus() · imp: konfig, md/keret, md/szotari_karoli · kulcs: s4(7) · →sz 4, 4.12

## Tesztek (`eszkozok/lapgen/tesztek/`)

futtat, kozos, teszt_alaklista_glossza, teszt_bemenet, teszt_cimszo_glossza, teszt_d23_karoli_egyhely, teszt_dontes, teszt_dontesi_ut, teszt_dontetlen, teszt_eleje, teszt_elofordulas, teszt_f241_dnm, teszt_f241_dno_a, teszt_f241_dno_b, teszt_f241_dnz, teszt_f241_ki23_26_ismert, teszt_f241_ki23_26_kiemeles, teszt_f241_ki23_26_lapgatak, teszt_f241_ki25_1_mondatok, teszt_f269, teszt_f270, teszt_f270_a, teszt_f270_b, teszt_f270_c, teszt_f270_d, teszt_f270_e, teszt_f270_f, teszt_f278_a, teszt_f278_c1, teszt_f278_c2, teszt_f278_c3, teszt_f278_d, teszt_f280_g1, teszt_f280_g2, teszt_f285, teszt_f291, teszt_festek, teszt_futas, teszt_hibafajta, teszt_hibafajta_d20, teszt_idezes, teszt_ismetles, teszt_kapcsolatok, teszt_kapuk, teszt_kartya, teszt_kartya_k47, teszt_kereszthiv, teszt_kizart, teszt_kolofon, teszt_kozos_gyorsitotar, teszt_kriterium, teszt_lxx, teszt_motivum_id, teszt_munkaszo, teszt_nevelo, teszt_nyersjel_meres, teszt_nyom, teszt_olvasoi_indok, teszt_regresszio, teszt_resek, teszt_s9_hatastortenet, teszt_sablontabla, teszt_sece_javitas, teszt_szerkezet, teszt_szo_eredet_lap, teszt_szocikkek, teszt_szofaj_fej_glossza, teszt_szotar_javitas, teszt_szotar_javitas_utalasjel, teszt_szotari_karoli, teszt_szotari_nave, teszt_szoveg, teszt_thayer_versszam, teszt_vaz

## Fordított mutató: kulcscsoport → modul:függvény

A teszteket nem számolja. `(modul)`: modulszintű konstans (pl. kulcstábla). Ha egy kulcscsalád minden csoportja ugyanott áll, egy sor (`x.*`). Az előtaggal (változóból) összerakott kulcsok a lista végén.

- `cim.alatamasztas`(1): md/kapcsolatok:_alatamasztas
- `cim.alpont`(1): md/dontesi_ut:_alpont; md/elofordulas:megjelenit; md/kizart:olvasoi; md/szocikkek:_pont_cim
- `cim.dontesi_ut`(6): md/dontesi_ut:_forrasok,_hatar,_kiesett,_maradt,_targy; md/kizart:olvasoi
- `cim.elofordulasok`(2): lapszakasz:(modul); md/elofordulas:megjelenit
- `cim.ertelmezes`(1), `cim.hatastortenet`(2), `cim.idezes`(1), `cim.kapcsolatok`(1), `cim.kapcsolodo`(1), `cim.kereszthivatkozasok`(1), `cim.kizart`(1), `cim.modszertan`(1): csak előtaggal: `cim.*`
- `cim.jelmagyarazat`(1): md/eleje:megjelenit_jelmagyarazat
- `cim.kivonat`(1): md/eleje:megjelenit_kivonat
- `cim.kolofon`(1): md/eleje:megjelenit_fej; md/idezes:megjelenit; md/kolofon:megjelenit
- `cim.lxx`(1): md/szocikkek:_attekintes
- `cim.miert_fontos`(1): md/resek:megjelenit_miert_fontos
- `cim.minosites`(1): md/kereszthiv:_minosites; md/kizart:megjelenit
- `cim.s4`(1): md/szocikkek:_rokon_tabla
- `cim.s9`(4): md/hatastortenet:_osz,_tanuk,_usz
- `cim.szamozott`(1): md/keret:_szamozott_cim; md/kolofon:_szakasz_nev
- `cim.szocikkek`(9): md/szocikkek:_attekintes,_kozos
- `cim.tartalom`(1): md/eleje:megjelenit_tartalom
- `d1.bevezeto`(1): md/dontesi_ut:megjelenit
- `d1.szam`(2): md/dontesi_ut:_forrasok,_kiesett
- `d11.*` (6): md/dontesi_ut:_targy
- `d12.ajanlas`(3): md/dontesi_ut:_forrasok; md/kizarasok:megjelenit
- `d12.fejlec`(3): md/dontesi_ut:(modul)
- `d12.forrassorok`(1), `d12.lxx`(1), `d12.osszesen`(2), `d12.szavak`(2): md/dontesi_ut:_forrasok
- `d12.szo`(4): md/dontesi_ut:_forrasok,_szo; md/kizart:_szo_nevelovel; md/lxx:_heber; md/szocikkek:_sece_sor,_szo_nagy_nevelovel,szo_iras,szo_nevelovel
- `d12.szotar`(2): md/dontesi_ut:_halo_leiras
- `d13.bent`(5): md/dontesi_ut:_bent_miert,_kiesett; regresszio:(modul)
- `d13.csoport`(2), `d13.nyitva`(1), `d13.osszes`(2): md/dontesi_ut:_kiesett; regresszio:(modul)
- `d13.egyen`(3): md/dontesi_ut:_egyen_torzs,_kiesett; regresszio:(modul)
- `d13.fejlec`(3): md/dontesi_ut:(modul)
- `d13.melleklet`(2), `d13.pelda`(1), `d13.peldak`(1): md/dontesi_ut:_csoport_torzs
- `d13.ok`(4): md/dontesi_ut:_kiesett,_ok_fej
- `d14.blokk`(1): md/dontesi_ut:_maradt
- `d14.bontas`(2), `d14.egy`(3), `d14.resz`(3): md/dontesi_ut:_bontas
- `d14.hely`(5): md/dontesi_ut:_bontas,_maradt
- `d14.nev`(7): md/dontesi_ut:_csoport_nev; md/szotari_karoli:_kombo,_kombo_nevelovel
- `d15.*` (5): md/dontesi_ut:_hatar
- `e2.alak`(2): md/elofordulas:_alak
- `e2.dbh`(12): md/elofordulas:(modul),_dbh_ok,_ubs,_ubs_glossza
- `e2.fejlec`(8): md/elofordulas:(modul)
- `e2.hatokor`(1), `e2.ubs_magyarazat`(1): md/elofordulas:megjelenit
- `e2.igazolas`(5): md/elofordulas:(modul),_igazolas
- `e2.igehely_link`(1): hibafajta:(modul),_tabla2_heber_versek,_tabla2_versek; md/elofordulas:_tabla_sor; md/hatastortenet:_tanuk
- `e2.jegyzet`(32): md/elofordulas:_jegyzet,_szavankent; md/kizart:jegyzet
- `e2.jel`(3): md/elofordulas:_szakaszjel,_token_jel
- `e2.jelentes`(14): hibafajta:(modul),_tabla2_versek; md/elofordulas:_jelentes,_jelentes_token; md/szocikkek:_sece_sor
- `e2.jm`(18): md/elofordulas:_hanyszor,_jelentes_mondat,_ketes_mondat,_kutatoi,_tartomany,_tomor
- `e2.kov`(6): md/elofordulas:(modul),_osszegzo
- `e2.kulcsszo`(3): md/elofordulas:_kulcsszo
- `e2.lelet`(3), `e2.megb`(2), `e2.osszegzo`(1): md/elofordulas:_osszegzo
- `e2.megb_cella`(1): md/elofordulas:_tabla_sor
- `e2.pardes`(1): md/elofordulas:_tabla_sor; md/kapcsolatok:_pardes
- `e2.strong`(2): hibafajta:(modul),_tabla2_heber_versek,_tabla2_versek; md/elofordulas:_tabla_sor
- `e2.ubs`(15): md/elofordulas:_ubs,_ubs_glossza; md/szocikkek:_teologiai
- `e2.ures_jel`(3): md/elofordulas:ures_jel_kulcs
- `e21.bevezeto`(1): md/elofordulas:megjelenit
- `e21.funkcio`(1), `e21.igehely`(1), `e21.nincs_vers`(1), `e21.vers`(1): md/elofordulas:_tetel
- `ertek.nev`(1): md/dontesi_ut:_forrasok,_halo_leiras; md/elofordulas:_nev_vagy_jel; md/hatastortenet:_szamszo; md/kapcsolatok:_nev; md/szocikkek:_pont_cim; md/szotari_karoli:forrassor
- `fej.cim`(1), `fej.kolofon`(1), `fej.motivum`(4): md/eleje:megjelenit_fej
- `fej.hatar`(2): md/dontesi_ut:_targy; md/eleje:megjelenit_fej; md/kizart:megjelenit; md/kolofon:_tabla
- `fej.tagabb`(1): bemenet/olvasoi_indok:b76_olvasoi_indoklasok; md/eleje:megjelenit_fej
- `irod.forrasok`(1), `irod.hogyan`(2), `irod.olvasoi`(1): md/idezes:megjelenit
- `irod.licenc`(5): csak előtaggal: `irod.licenc.*`
- `irod.szakirodalom`(3): md/idezes:_hivatkozas,megjelenit
- `jel.nincs`(1): md/dontesi_ut:_kiesett; md/elofordulas:_jelentes,_kulcsszo,_nev_vagy_jel,_tabla_sor; md/hatastortenet:_osz,_usz; md/kapcsolatok:_pardes,_vagy_jel; md/kizart:_okok; md/lxx:_gorog,_heber,_lxx; md/szocikkek:(modul),_attekintes,_rokon_cellak,_rokon_tabla,_sece_sor,jelentes
- `jm.hatokor`(1), `jm.olvasoi`(1): md/eleje:megjelenit_jelmagyarazat
- `jm.szotari_pontok`(1), `jm.t01`(1), `jm.t02`(1), `jm.t03`(1), `jm.t04`(1), `jm.t05`(1), `jm.t06`(1), `jm.t07`(1), `jm.t08`(1), `jm.t09`(1), `jm.t10`(1), `jm.t11`(1), `jm.t12`(1), `jm.t13`(1), `jm.t14`(1), `jm.t15`(1), `jm.t16`(1), `jm.t17`(1), `jm.t18`(1), `jm.t19`(1), `jm.t20`(1), `jm.t21`(1), `jm.t22`(1), `jm.t23`(1), `jm.t24`(1), `jm.t25`(1), `jm.t26`(1), `jm.t27`(1), `jm.t28`(1), `jm.t29`(1), `jm.t30`(1), `jm.t31`(1), `jm.t32`(1), `jm.t33`(1), `jm.t34`(1), `jm.t35`(1), `jm.t36`(1): md/eleje:(modul)
- `k3.csoport`(2): md/kizart:_tabla
- `k3.forras`(6), `k3.hatokor`(2), `k3.kh_masutt`(1), `k3.kozos_indok`(1), `k3.kriterium`(1), `k3.nyitott`(1), `k3.ures`(1): md/kizart:megjelenit
- `k3.hely`(1): hibafajta:(modul); md/kizart:_hely
- `k3.indok`(2): md/kizart:indok_cella
- `k3.jegyzet`(5): md/kizart:jegyzet
- `k3.kov`(3), `k3.olv`(1): md/kizart:olvasoi
- `k3.miert`(22): hibafajta:(modul); md/kereszthiv:miert; md/kizart:(modul),miert
- `k3.okok`(9): md/kizart:(modul),_okok
- `k3.olvasoi`(2): md/kizart:megjelenit,olvasoi
- `k3.szo`(3): md/kizart:_szo
- `kivonat.olvasoi`(1): md/eleje:megjelenit_kivonat
- `kolofon.cim`(2), `kolofon.lektor`(2), `kolofon.mezo`(16), `kolofon.modell`(1), `kolofon.nincs_kiadva`(1), `kolofon.nincs_rogzitve`(1), `kolofon.statusz`(1), `kolofon.tabla`(2): md/kolofon:_tabla
- `kolofon.datum`(3): md/kolofon:_datumok,_valtozasjegyzek
- `kolofon.ertek`(6): md/kolofon:_forrastabla,_tabla,_valtozasjegyzek
- `kolofon.forras`(4): md/kolofon:_forrastabla
- `kolofon.hatokor`(4): md/kolofon:_hatokor
- `kolofon.hogyan`(3): md/kolofon:_hogyan
- `kolofon.jovahagyas`(2), `kolofon.szerzoseg`(6): md/kolofon:_szerzoseg
- `kolofon.lista`(1): md/kolofon:_licencek,_szakaszok
- `kolofon.megjeloles`(17): md/kolofon:_megjelolesek
- `kolofon.modszer`(1), `kolofon.olvasoi`(1): md/kolofon:megjelenit
- `kolofon.szerkesztoi`(2): md/kolofon:_szerkesztoi
- `kolofon.ures`(1): md/kolofon:_ertek,_tabla
- `kolofon.valtozas`(5): md/kolofon:_valtozasjegyzek
- `kz.bevezeto`(1), `kz.cim`(3), `kz.forras`(2), `kz.osszeadas`(1): md/kizarasok:megjelenit
- `kz.forrassorok`(5): md/dontesi_ut:_forrasok; md/kizarasok:megjelenit
- `kz.indok`(4): md/kizarasok:_indokok
- `kz.konyv_sor`(1), `kz.lista_cim`(1): md/kizarasok:_ok
- `kz.ok_cim`(2): md/keret:melleklet_ok_cim
- `lista.vesszo`(1): md/elofordulas:_jelentes_mondat; md/kartya:_versek
- `res.forras`(1): md/resek:_torzs
- `res.olvasoi`(3): md/resek:megjelenit_ertelmezes,megjelenit_miert_fontos,megjelenit_modszertan
- `res.szakirodalom`(2): md/resek:_szakirodalom
- `s4.att`(12): md/szocikkek:(modul),_attekintes
- `s4.bevezeto`(10): md/szocikkek:_bevezeto
- `s4.felulvizsgalat`(1): md/kartya:_gl; md/szocikkek:jelentes,szoveg_allapottal
- `s4.forditasra_var`(1): md/szocikkek:jelentes,szoveg_allapottal; md/szotari_nave:_nev,_pelda
- `s4.forrassor`(1): md/szotari_karoli:forrassor
- `s4.hatokor`(1): md/szocikkek:megjelenit
- `s4.hely`(1), `s4.tovabbiak`(1): md/szocikkek:_helyek
- `s4.idezett`(2): md/kapcsolatok:megjelenit; md/szotari_karoli:_idezett
- `s4.jelentes`(1): md/szocikkek:jelentes
- `s4.kozos`(1): md/szocikkek:_kozos
- `s4.mondatok`(1): md/hatastortenet:_bevezeto; md/szocikkek:_sece_bevezeto; md/szotari_karoli:_bevezeto,megfelelok
- `s4.nyelv`(11): md/szocikkek:_nyelvresz
- `s4.p1`(3): md/szocikkek:_alapjelentes
- `s4.p12`(6): md/szotari_nave:_nev,tematikus
- `s4.p13`(15): md/szotari_karoli:megfelelok
- `s4.p14`(26): hibafajta:(modul),_hamis_masik; md/szotari_karoli:_bevezeto,_hamis_peldak,_hamis_vers,kovetkezo,parhuzam
- `s4.p2`(111): hibafajta:(modul),_pont_hozzarendeles; md/kartya:(modul),_app_elem,_futam,_gl,_helyein,_karoli,_olvasoi_sor,_pont_nev,_szocikk_nev,_tartomany_pont,_versek,darabok,kartya
- `s4.p3`(12): md/szocikkek:_teologiai,_tw_cim
- `s4.p4`(4): md/szocikkek:_domen
- `s4.p6`(30): hibafajta:(modul); md/lxx:(modul),_szo_mondat,_tars_elem,hid,rovid_mondat
- `s4.p7`(28): hibafajta:(modul); md/szocikkek:(modul),_masik_nyelv,_sece_bevezeto,_sece_sor
- `s4.p8`(59): hibafajta:(modul),_eredet_gyok,_iras_nelkul; md/hatastortenet:_osz; md/szocikkek:(modul),_eredet,_gorog_hatter,_heber_hatter,_rokon_cellak,_rokon_tabla
- `s4.p9`(23): hibafajta:(modul),_szo_versszam; md/szocikkek:_versenkent,_versenkenti_bevezeto
- `s4.szam`(1): md/szocikkek:_attekintes
- `s4.szo`(5): md/kizart:_szo_nevelovel; md/szocikkek:_jelenteses,_szo_nagy_nevelovel,szo_nevelovel
- `s4.szonezet`(1): md/szocikkek:_tomor
- `s5.bevezeto`(1), `s5.vers`(1): md/lxx:megjelenit
- `s5.fejlec`(5): md/lxx:(modul)
- `s5.gorog`(6): md/lxx:_gorog
- `s5.hid`(24): md/lxx:hid_bekezdes,nincs_gorog_mondat
- `s5.itelet`(9): md/lxx:_itelet
- `s5.jelzo`(3): csak előtaggal: `s5.jelzo.*`
- `s5.lxx`(2): md/lxx:_lxx
- `s5.magyarazat`(2): md/lxx:magyarazat
- `s5.osszesites`(14): md/lxx:megjelenit,osszesites; regresszio:(modul),_lxx_osszesites
- `s5.strong`(2): md/lxx:_hivatkozas,_tars_elem
- `s6.hatokor`(4): md/kereszthiv:_hatokor
- `s6.hely`(1): hibafajta:(modul); md/kereszthiv:_minosites,megjelenit; md/kizart:_hely
- `s6.indok`(1): md/kereszthiv:_indok; md/kizarasok:_indok; md/kizart:indok_cella
- `s6.miert`(17): md/kereszthiv:(modul),_szavazat,miert
- `s6.min`(26): md/kereszthiv:(modul),_minosites,_par,indok_cella,min_olvasoi; md/kizart:(modul),indok_cella
- `s6.motivum`(1), `s6.strong`(2): md/kereszthiv:indok_darab
- `s6.olvasoi`(2): md/kereszthiv:olvasoi
- `s6.ures`(1): md/kereszthiv:megjelenit
- `s6.utalas`(2): md/kereszthiv:_utalas
- `s7.alat`(9): md/kapcsolatok:(modul),_alatamasztas
- `s7.biz`(5), `s7.fejlec`(6): md/kapcsolatok:(modul)
- `s7.graf`(1): md/kapcsolatok:_graf
- `s7.hatokor`(1): md/kapcsolatok:megjelenit
- `s7.hely`(1): md/kapcsolatok:_graf,megjelenit,megjelenit_kapcsolodo
- `s7.lelet`(3), `s7.olvasoi`(3), `s7.tipus_db`(1): md/kapcsolatok:olvasoi
- `s7.par`(1): md/kapcsolatok:_par
- `s7.szerk`(4): md/kapcsolatok:(modul),olvasoi
- `s7.ures`(1): — (nincs konstans hivatkozás)
- `s8.fejlec`(8): md/kapcsolatok:(modul)
- `s8.forras`(1), `s8.hatokor`(1), `s8.motivum`(1), `s8.nyitott`(2): md/kapcsolatok:megjelenit_kapcsolodo
- `s8.kov`(1), `s8.lelet`(4), `s8.motivum_db`(1), `s8.olvasoi`(3), `s8.tipus`(2): md/kapcsolatok:olvasoi_kapcsolodo
- `s8.nincs`(1): — (nincs konstans hivatkozás)
- `s9.betoldas`(7), `s9.mit`(1), `s9.szakasz_link`(1): md/hatastortenet:_osz
- `s9.bevezeto`(5): md/hatastortenet:_bevezeto
- `s9.cella`(11): md/hatastortenet:_cella,_hiany_mondat,_vers
- `s9.cimke`(5), `s9.nincs_targum`(1): md/hatastortenet:_cella
- `s9.egy`(8): md/hatastortenet:(modul),_egyesites
- `s9.hiany`(3): md/hatastortenet:(modul),_osz
- `s9.lxx`(16): md/hatastortenet:(modul),_lxx_mondat
- `s9.nev`(8), `s9.peshitta`(1): md/hatastortenet:(modul)
- `s9.osz`(25): md/hatastortenet:(modul),_egy_meres,_osz,_osz_bevezeto
- `s9.szam`(1): md/hatastortenet:_szamszo
- `s9.szo`(6): md/hatastortenet:_okori_szo,_osz,_szo_nev
- `s9.tanu`(32): md/hatastortenet:(modul),_tanu_forras,_tanu_lab,_tanuk
- `s9.usz`(46): md/hatastortenet:_usz
- `s9.utalas`(1): md/hatastortenet:_mondat
- `s9.versek`(2): md/hatastortenet:_cella,_usz,_versek
- `szam`(1): md/kereszthiv:_szavazat; md/kizart:_okok; md/lxx:szamnev
- `szamnev.*` (10): csak előtaggal: `szamnev.*`
- `tartalom.*` (3): md/eleje:megjelenit_tartalom

Előtaggal elért kulcsok:

- `cim.*` (41): lapszakasz:terkep; md/kolofon:_szerzoseg; szakaszok:Szakaszrend.cim_kulcs
- `cim.szocikkek.nyelv.*` (6): md/szocikkek:_nyelvresz
- `d14.nev.*` (7): md/dontesi_ut:_csoport_nev
- `e2.jelentes.*` (14): md/elofordulas:_jelentes
- `e2.ubs.*` (15): md/elofordulas:_ubs
- `irod.licenc.*` (5): md/idezes:licenc_szoveg
- `k3.forras.honnan.*` (4): md/kizart:megjelenit
- `kolofon.megjeloles.cimke.*` (9): md/kolofon:_megjelolesek
- `kolofon.megjeloles.folytatas.*` (2): md/kolofon:_mondatsor
- `kolofon.mezo.*` (16): md/kolofon:_tabla
- `s4.att.labjegyzet.resz.*` (1): md/szocikkek:_attekintes
- `s4.bevezeto.darab.*` (2): md/szocikkek:_bevezeto
- `s4.bevezeto.fo.*` (3): md/szocikkek:_bevezeto
- `s4.bevezeto.fo.egy.*` (1): md/szocikkek:_bevezeto
- `s4.bevezeto.hiv.*` (2): md/szocikkek:_bevezeto
- `s4.bevezeto.lista.*` (2): md/szocikkek:_bevezeto
- `s4.nyelv.*` (11): md/szocikkek:_nyelvresz
- `s4.p1.bevezeto.*` (2): md/szocikkek:_alapjelentes
- `s4.p2.app.fejcim.*` (8): md/kartya:_app_elem
- `s4.p2.app.teljes.*` (2): md/kartya:kartya
- `s4.p2.bevezeto.*` (4): md/kartya:melysegi
- `s4.p2.bevezeto.dolt.*` (2): md/kartya:melysegi
- `s4.p2.bizonytalan.*` (8): md/kartya:_pont_nev
- `s4.p2.cim.*` (2): md/kartya:kartya
- `s4.p2.rend.*` (2): md/kartya:kartya
- `s4.p3.bevezeto.*` (2): md/szocikkek:_teologiai
- `s4.p7.bevezeto.*` (2): md/szocikkek:_sece_bevezeto
- `s4.p7.nincs_lista.*` (2): md/szocikkek:_masik_nyelv
- `s4.p7.tabla_cim.*` (6): md/szocikkek:_masik_nyelv
- `s4.p7.zaro.*` (2): md/szocikkek:_sece_bevezeto
- `s4.p9.kov.*` (5): md/szocikkek:_versenkenti_bevezeto
- `s4.p9.sor.*` (4): md/szocikkek:_versenkent
- `s4.p9.sor.nincs.*` (2): md/szocikkek:_versenkent
- `s5.itelet.*` (9): md/lxx:_itelet
- `s5.jelzo.*` (3): md/lxx:jelzo
- `s5.osszesites.eset.*` (5): md/lxx:osszesites
- `s6.min.lelet.*` (2): md/kereszthiv:min_olvasoi
- `szamnev.*` (10): md/lxx:szamnev

## Fordított mutató: lapszakasz (a kulcsok `szakasz` mezője) → modulok

- 1: md/dontesi_ut, md/kizarasok, md/kizart, md/lxx, md/szocikkek, md/szotari_karoli, regresszio
- 2: hibafajta, md/elofordulas, md/hatastortenet, md/kapcsolatok, md/kizart, md/szocikkek
- 2.1: lapszakasz, md/elofordulas
- 3: hibafajta, md/kereszthiv, md/kizart
- 4: md/hatastortenet, md/kapcsolatok, md/kartya, md/kizart, md/szocikkek, md/szotari_karoli, md/szotari_nave
- 4 Miért fontos: md/resek
- 4 Áttekintés: md/szocikkek
- 4.1: md/szocikkek
- 4.2: hibafajta, md/kartya
- 4.3: md/szocikkek
- 4.4: md/szocikkek
- 4.6: hibafajta, md/lxx
- 4.7: hibafajta, md/szocikkek
- 4.8: hibafajta, md/hatastortenet, md/szocikkek
- 4.9: hibafajta, md/szocikkek
- 4.12: md/szotari_nave
- 4.13: md/szotari_karoli
- 4.14: hibafajta, md/szotari_karoli
- 5: md/lxx, regresszio
- 6: hibafajta, md/kereszthiv, md/kizart
- 6 Minősítés: md/kereszthiv, md/kizarasok, md/kizart
- 7: md/kapcsolatok
- 7 Alátámasztás: md/kapcsolatok
- 8: md/kapcsolatok
- 9: md/hatastortenet
- 10: md/resek
- 11: md/resek
- 12: md/idezes
- Jelmagyarázat: md/eleje
- Kivonat: md/eleje
- Kolofon: md/kolofon
- Kolofon,: md/kolofon
- Tartalomjegyzék: md/eleje
- fej: bemenet/olvasoi_indok, md/dontesi_ut, md/eleje, md/kizart, md/kolofon
- keret: md/dontesi_ut, md/eleje, md/elofordulas, md/hatastortenet, md/idezes, md/kapcsolatok, md/kartya, md/kereszthiv, md/keret, md/kizart, md/kolofon, md/lxx, md/szocikkek, md/szotari_karoli
- melleklet: md/dontesi_ut, md/keret, md/kizarasok
- rések: md/resek
