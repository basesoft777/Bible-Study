# A folt-kapu, a javítóréteg-kapu és a lapmérő kapu
*Gépi kivonat a repóból; a számok az eredeti fájl sorszámai. Hivatkozz így: eredeti fájl:sor.*

### eszkozok/folt_kapu.py:1-72
1: #!/usr/bin/env python3
2: # -*- coding: utf-8 -*-
3: """
4: folt_kapu.py -- F294 (FELADATOK #294): a folt-kapu (E49). Javítósor csak okhoz kötve, számlálóval igazolva.
5: 
6: A szabály (egy hely: `CSAPDAK.md` „Az ok javul, nem a lap”): generált vagy adathibát az okán javítunk (generátor,
7: tábla); javítósor csak okhoz kötve, számlálóval igazolva; laponkénti folt nincs.
8: 
9: Mit néz a kapu (base..head, a változott állapotra):
10:   1. a leltározott javítótáblákban (`LELTAR_TABLAK`) és kódbeli javítószótárakban (`kod_szotarak`) a base-hez képest
11:      ÚJ kulcsot (új sort, ill. új szótárkulcsot);
12:   2. minden új kulcsnak sora kell az `adat/javitosor_ok.tsv`-ben (`tabla`, `kulcs`, `ok_id`);
13:   3. az ok az `adat/hibaokok.tsv`-ben áll, kitöltött számlálóval (`szamlalo`), `utana` értékkel és provenienciával;
14:   4. `egyedi` állapotú oknál a számláló `elotte` értéke legfeljebb az okhoz kötött javítósorok száma (a hiba máshol
15:      nem fordul elő: ez a feltétele annak, hogy egy-egy sor elég legyen);
16:   5. a két tábla sémája (SEMA 2.88, 2.89) a fej-állapotban mindig;
17: KI16-K (a szerkesztő, 2026-12-22: „Védjük ki!”; „Igen, mehet” az egyrétegű forrásra; `adat/SEMA.md` 2.88, 2.89, 2.93, 2.106):
18:   6. a `kesz` és az `egyedi` ok számlálója `teljes` hatókörű (`szamlalo_hatokor`); a `kesz` ok maradéka (`utana`) 0, és minden
19:      kivételsora igazolt `forras-egyedi` (a fej-állapotban mindig);
20:   7. a meglévő sor módosítása (a javítást hordozó mezőkben; a kísérő mezők nélkül: `KISERO_OSZLOPOK`) is kötésköteles;
21:   8. a javítóréteg leltára befagyasztva (`fagyasztas_vizsgalat`): új `*_javitas*` / `*_kezi*` tábla, új kódbeli
22:      javítószótár, a `forras_javit.py` KEZI-listáinak új vagy módosult sora HIBA (a javítás a forrásadatban áll); tábla
23:      csak akkor kerülhet le a leltárról, ha a fájlja is megszűnt (beolvadt a forrásadatba);
24:   9. a két kivételtábla (`KIVETEL_TABLAK`) új, módosult vagy átsorolt sora csak `forras-egyedi`, kitöltött `besorolta`-val,
25:      `teljes` hatókörű okhoz, amelynek `elotte` értéke legfeljebb a hozzá kötött sorok száma; a régi, besorolatlan sor JELZÉS;
26:  10. a hibajavító diffben (új vagy módosult kulcs, új kivétel) a változott `naplok/F*_jelentes.md` fájl- vagy szakasz-első
27:      sora „Hibajavítás (ok): N; folt (kézi sor/kivétel): M”, M legalább az új vagy módosult kézi sorok és kivételsorok száma; a hozzáadott sorban a
28:      „0 találat” nem állhat nem `teljes` hatókörű ok azonosítójával.
29: Hatály: a kapu merge-e utáni új sorok. A régi sorokat nem kell visszamenőleg bekötni (a base-ben már álló kulcs nem új).
30: Javítóréteg-kapu (F241-KI26.1, `--javitoreteg`, a munkakönyvtáron; `adat/SEMA.md` 2.78, `kapu_modok.tsv` `javitoreteg`):
31: betöltés és megjelenítés között nem fut adatjavítás, a lapgenben és az olvasóban nincs cikkazonosítós feltétel.
32:   T a javítótábla (`adat/`, `konkordancia/` `*_javitas*` / `*_kezi*` .tsv; a prózanapló nélkül) nem üres: sorszám és olvasók;
33:   O a megjelenítési út javítótáblát említ (név, azonosító, import, szöveg-literál; a megjegyzés és a docstring nem). A
34:     megjelenítési út: a lapkód, az olvasó-szerver, az általuk importált vagy fájlútról betöltött `eszkozok/` modulok (a
35:     `*_kapu.py` is), és a nem Python megjelenítési fájlok (sablon, .js, .css, konfiguráció);
36:   C ugyanott cikkazonosító vagy annak nagybetűs töve bármely szövegállandóban, az írásmódtól függetlenül;
37:   J javító nevű függvény hívása, importja (álnéven is), továbbadása vagy `javit…=` argumentum: adatjavításnak számít, ha a neve nincs a zárt listán.
38:     Adatjavítás az, ami betöltés és megjelenítés között szótári szöveget, igehelyet vagy Strong-számot cserél; a névelő-,
39:     írásjel- és kiejtés-formázó nem az;
40:   E (csak `--javitoreteg` a parancssorból) elszámolatlan mérés: az `eszkozok/elszamolas/` jegyzék-ellenőrzése
41:     (`jegyzek_hibak`): ítéletet hordozó fájl besorolás nélkül.
42: Kivétel csak a `JAVITORETEG_KIVETEL` zárt listán, fajtánként (modul, tábla, feltétel, hívás), indokkal és a tartalom
43: ujjlenyomatával: új név vagy megváltozott tartalom (új cikk, új adatjavítás ugyanazon név alatt) lelet.
44: T, O, C, J, E módja a kapcsolótáblából: `figyelmeztet` = FIGYELMEZTETÉS, kilépési kód 0; `bukik` vagy hiányzó sor = HIBA.
45: 
46: A számlálót a kapu nem futtatja (lassú lehet); a `--futtat` kapcsoló lefuttatja, és az utolsó kiírt egész számot az
47: `utana` értékkel veti össze.
48: 
49: Használat:
50:     python eszkozok/folt_kapu.py                       # origin/main..HEAD
51:     python eszkozok/folt_kapu.py --alap <ref> [--fej <ref>]
52:     python eszkozok/folt_kapu.py --futtat [--minden]   # a számlálók futtatása (az új sorok okai, ill. minden ok)
53:     python eszkozok/folt_kapu.py --leltar              # a leltár kiírása
54:     python eszkozok/folt_kapu.py --javitoreteg         # a javítóréteg-kapu (F241-KI26.1)
55: Kilépési kód: 0 rendben, 1 hiba, 2 használati vagy git-hiba.
56: """
57: import argparse
58: import ast
59: import hashlib
60: import os
61: import re
62: import subprocess
63: import sys
64: 
65: if hasattr(sys.stdout, 'reconfigure'):
66:     sys.stdout.reconfigure(encoding='utf-8')
67: if hasattr(sys.stderr, 'reconfigure'):
68:     sys.stderr.reconfigure(encoding='utf-8')
69: 
70: ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
71: 
72: HIBAOKOK = 'adat/hibaokok.tsv'

## A javítóréteg-kapu mai kimenete (2026-12-29, main e500e14ca; `python eszkozok/folt_kapu.py --javitoreteg`; 234 lelet, 0-s kilépés, figyelmeztető mód)
188 lelet: elszámolatlan mérés (eszkozok/elszamolas/tablak.tsv, új jelölt fájl nincs besorolva)
1 × eszkozok/forditas_kapuk.py | a fájlútról betöltött modul útja nem oldható fel: a kapu nem ítélhet zöldet
1 × eszkozok/ellenoriz.py | a kizárt modulból a megjelenítési kör mást használ, mint amit a kivétellista rögzít: _forditasok_forras_szoveg_idx, _szakasz_szoveg, _teljes_szocikk, lap_labjegyzet_hianyok, proveniencia_parse, szabaly10_v22_tablak, szabaly11_res_
1 × eszkozok/bdb_konyvfeloldas_javit.py | javítás a betöltés és megjelenítés között: javító hívás: bdb_konyvketto_javit
1 × eszkozok/bdb_rokon_kieses.py | javítás a betöltés és megjelenítés között: javító hívás: bdb_konyvketto_javit
1 × eszkozok/forditas_kapuk.py | javítás a betöltés és megjelenítés között: a megjelenítési modul javítótáblát olvas vagy alkalmaz (bdb_igehely_javit*, 74. sor)
1 × eszkozok/forditas_kapuk.py | javítás a betöltés és megjelenítés között: javító hívás: _vers_ocr_javit, ellenoriz_bdb_javitas, javitas_betolt
1 × eszkozok/general.py | cikkazonosítós feltétel a lapgenben vagy az olvasóban: ALVIL-001, HAMART-001, HODIT-001, ISTENTISZT-001, KIRALY-001, MENNY-001, TEREMT-001 (NAPLO_ID_TERKEP)
1 × eszkozok/glossza_lexikon_forditas.py | javítás a betöltés és megjelenítés között: a megjelenítési modul javítótáblát olvas vagy alkalmaz (BDB_etimologia_kezi_hatarok*, 74. sor)
1 × eszkozok/karoli_kh_mek.py | javítás a betöltés és megjelenítés között: javító hívás: proveniencia_javitott
1 × eszkozok/lapgen/bemenet/gerinc.py | javítás a betöltés és megjelenítés között: a megjelenítési modul javítótáblát olvas vagy alkalmaz (szotar_hu_javit*, 29. sor)
1 × eszkozok/lapgen/bemenet/gerinc.py | javítás a betöltés és megjelenítés között: javító hívás: _bdb_hu_javitott, b78_szotar_hu_javitas, javit, javitas_olvas, javitott_szoveg
1 × eszkozok/lapgen/bemenet/jelolt.py | javítás a betöltés és megjelenítés között: javító hívás: javit
1 × eszkozok/lapgen/bemenet/kartya.py | javítás a betöltés és megjelenítés között: javító hívás: javit
1 × eszkozok/lapgen/bemenet/nyelvi_hatter.py | javítás a betöltés és megjelenítés között: a megjelenítési modul javítótáblát olvas vagy alkalmaz (lsj_forras_javit*, 74. sor)
1 × eszkozok/lapgen/bemenet/szotar_javitas.py | javítás a betöltés és megjelenítés között: a megjelenítési modul javítótáblát olvas vagy alkalmaz (szotar_hu_javit*, 171. sor)
1 × eszkozok/lapgen/bemenet/szotar_javitas.py | javítás a betöltés és megjelenítés között: javító hívás: SzotarHuJavitas
1 × eszkozok/lapgen/bemenet/szotari.py | javítás a betöltés és megjelenítés között: a megjelenítési modul javítótáblát olvas vagy alkalmaz (sece_javit*, 273. sor)
1 × eszkozok/lapgen/bemenet/szotari.py | javítás a betöltés és megjelenítés között: javító hívás: b82_sece_javitas, sece_javitas_ertelmez
1 × eszkozok/lapgen/megjelenites/md/kolofon.py | a kivétel tartalma megváltozott: javitasok (hivas; ujjlenyomat: 8d5d0e337df3, a listán: 75adb8cbfe3d)
1 × eszkozok/lapgen/munkaszo.py | a kivétel tartalma megváltozott: _tabla_javit (hivas; ujjlenyomat: 4a57858b5d88, a listán: 5808cd445cd7)
1 × eszkozok/lapgen/regresszio.py | javítás a betöltés és megjelenítés között: a megjelenítési modul javítótáblát olvas vagy alkalmaz (bdb_forras_javit*, 86. sor)
1 × eszkozok/lapgen/szamitas/kolofon.py | a kivétel tartalma megváltozott: javitasok (hivas; ujjlenyomat: 1b9a7cb470ef, a listán: ba812e2ee62a)
1 × eszkozok/lexikon_general.py | javítás a betöltés és megjelenítés között: a megjelenítési modul javítótáblát olvas vagy alkalmaz (BDB_etimologia_kezi_hatarok*, 2094. sor)
1 × eszkozok/lexikon_general.py | cikkazonosítós feltétel a lapgenben vagy az olvasóban: HAMART-001 (TEMATIKUS_SAJAT_SZO)
1 × eszkozok/lsj_elotag.py | javítás a betöltés és megjelenítés között: javító hívás: javitasok
1 × eszkozok/lsj_forras_javit.py | javítás a betöltés és megjelenítés között: a megjelenítési modul javítótáblát olvas vagy alkalmaz (lsj_forras_javit*, 35. sor)
1 × eszkozok/lsj_forras_javit.py | javítás a betöltés és megjelenítés között: javító hívás: javit
1 × eszkozok/lxx_strong_javitas.py | javítás a betöltés és megjelenítés között: a megjelenítési modul javítótáblát olvas vagy alkalmaz (lxx_strong_javit*, 38. sor)
1 × eszkozok/lxx_strong_javitas.py | javítás a betöltés és megjelenítés között: javító hívás: javit, javitasok
1 × eszkozok/nyilt_mag_export.py | cikkazonosítós feltétel a lapgenben vagy az olvasóban: HAMART-001 (PELDA_MOTIVUM)
1 × eszkozok/olvaso_szerver/bdb_vers_jelentes.py | javítás a betöltés és megjelenítés között: a megjelenítési modul javítótáblát olvas vagy alkalmaz (bdb_jp_kezi*, 146. sor)
1 × eszkozok/olvaso_szerver/bdb_vers_jelentes.py | javítás a betöltés és megjelenítés között: javító hívás: tabla_hivatkozas_javit
1 × eszkozok/olvaso_szerver/lekerdezesek.py | javítás a betöltés és megjelenítés között: a megjelenítési modul javítótáblát olvas vagy alkalmaz (szotar_hu_javit*, 60. sor, thayer_forras_javit*, 1114. sor)
1 × eszkozok/olvaso_szerver/lekerdezesek.py | javítás a betöltés és megjelenítés között: javító hívás: thayer_javitas
1 × eszkozok/sqlite_epit.py | javítás a betöltés és megjelenítés között: a megjelenítési modul javítótáblát olvas vagy alkalmaz (lsj_forras_javit*, 61. sor, lxx_strong_javit*, 64. sor)
1 × eszkozok/sqlite_epit.py | javítás a betöltés és megjelenítés között: javító hívás: javit, javitasok, lsj_forras_javit, lxx_strong_javitas
1 × eszkozok/thayer_jelolt/thayer_bemenet.py | javítás a betöltés és megjelenítés között: a megjelenítési modul javítótáblát olvas vagy alkalmaz (thayer_forras_javit*, 39. sor)
1 × eszkozok/thayer_jelolt/thayer_bemenet.py | javítás a betöltés és megjelenítés között: javító hívás: javitas_olvas, javitott_szoveg
1 × adat/bdb_igehely_javitas.tsv | a javítótábla nem üres: 93 sor; olvassa a megjelenítési úton: eszkozok/forditas_kapuk.py:74; más: eszkozok/bdb_adatblokk.py:51, eszkozok/elszamolas/elszamolas.py:691, eszkozok/minoseg/minoseg.py:102, eszkozok/olvaso_pilot/felmeres
1 × adat/bdb_jp_kezi.tsv | a javítótábla nem üres: 1 sor; olvassa a megjelenítési úton: eszkozok/olvaso_szerver/bdb_vers_jelentes.py:146; más: senki
1 × adat/lsj_forras_javitas.tsv | a javítótábla nem üres: 1024 sor; olvassa a megjelenítési úton: eszkozok/lapgen/bemenet/nyelvi_hatter.py:74, eszkozok/lsj_forras_javit.py:35, eszkozok/sqlite_epit.py:61; más: eszkozok/azonossag/meres.py:311, eszkozok/beolvaszto/be
1 × adat/lxx_strong_javitas.tsv | a javítótábla nem üres: 35 sor; olvassa a megjelenítési úton: eszkozok/lxx_strong_javitas.py:38, eszkozok/sqlite_epit.py:64; más: eszkozok/adatmero/adatmero.py:88, eszkozok/azonossag/foproba.py:143, eszkozok/azonossag/sormero.py:2
1 × adat/sece_javitas.tsv | a javítótábla nem üres: 7 sor; olvassa a megjelenítési úton: eszkozok/lapgen/bemenet/szotari.py:273; más: eszkozok/adatmero/adatmero.py:87, eszkozok/azonossag/foproba.py:33, eszkozok/elszamolas/elszamolas.py:164, eszkozok/folt_sza
1 × adat/szotar_hu_javitas.tsv | a javítótábla nem üres: 226 sor; olvassa a megjelenítési úton: eszkozok/lapgen/bemenet/gerinc.py:29, eszkozok/lapgen/bemenet/szotar_javitas.py:171, eszkozok/olvaso_szerver/lekerdezesek.py:60; más: eszkozok/adatmero/adatmero.py:58,
1 × adat/thayer_forras_javitas.tsv | a javítótábla nem üres: 15 sor; olvassa a megjelenítési úton: eszkozok/olvaso_szerver/lekerdezesek.py:1114, eszkozok/thayer_jelolt/thayer_bemenet.py:39; más: eszkozok/azonossag/meres.py:329, eszkozok/ellenoriz.py:1065, eszkozok/el
1 × konkordancia/BDB_etimologia_kezi_hatarok.tsv | a javítótábla nem üres: 26 sor; olvassa a megjelenítési úton: eszkozok/glossza_lexikon_forditas.py:74, eszkozok/lexikon_general.py:2094; más: eszkozok/bdb_etim_hatarok_import.py:44, eszkozok/olvaso_pilot/felmeres.py:392

## A javítótáblák adatsorai (fejléc nélkül)
adat\bdb_igehely_javitas.tsv: 93 sor; fejléc: strong | forras_hivatkozas | javitott_hivatkozas | allapot | indok | proveniencia
adat\lap_javitasok.tsv: 144 sor; fejléc: id | hely | tipus | gond | regi | uj | javasolta | jovahagyta | datum | proveniencia
adat\lsj_forras_javitas.tsv: 1024 sor; fejléc: strong | tipus | osztaly | modul_hash | perseus_kulcs | perseus_azonosito | modszer | szoveg | jelzes | indoklas | proveniencia
adat\lxx_strong_javitas.tsv: 35 sor; fejléc: alak_norm | hibas_strong | helyes_strong | ok | indok | proveniencia
adat\sece_javitas.tsv: 7 sor; fejléc: strong | forras_alak | javitott_alak | indoklas | proveniencia
adat\szotar_hu_javitas.tsv: 226 sor; fejléc: szotar | strong | kulcs | hibas_alak | javitott_alak | tetel | indok | dontes_ref | proveniencia
adat\thayer_forras_javitas.tsv: 15 sor; fejléc: strong | sorszam | hiba | tsv_poz | sor_poz | elotte | javitott_alak | utana | hossz | allapot | indok | proveniencia
adat/bdb_jp_kezi.tsv: 1 sor; fejléc: strong | poz | szakasz | resz | utvonal | indok | proveniencia

### adat/kapu_modok.tsv:1-12
1: # A kapuk munka/kiadás módjának központi kapcsolótáblája (F0.76; a szerkesztő 2026-11-30: „kapu kell erre nem átadó jegyzet”). Egy sor egy kapcsoló; a kapu innen olvassa a módját (`figyelmeztet` = munka mód, `bukik` = kiadási mód). Az IRANY.md-ben a kapu módját kimondó mondat `kapcsoló: <név> (<mód>)` jelölőt kap; az E44 kapu a két helyet egyezteti. Séma: adat/SEMA.md 2.78.
2: kapcsolo	mod	meddig	szerkeszto_szava	datum
3: hash_or	figyelmeztet	a 218c lezárásáig (ANTROP-001 próbalap és független ellenőrzés)	„mérci kikapcsolhatok”	2026-11-24
4: szamlalo_pontossag	bukik	tartós (F241 KI13: pontatlan számlálóval egy ok sem lehet kész; a küszöb alatti okon lejárattal elfogadott pontosság vagy teljesség áll, DT1226)	„Igen, elfogadom” (a kiadásig vezető terv, D40; a KI13 a terv lépése)	2026-12-20
5: kemeny_csere	bukik	átmeneti: amíg a szerkesztő vissza nem veszi (akkor `figyelmeztet`, az IRANY.md jelölőjével együtt); itt a `bukik` = 500 ezernél kényszer, a `figyelmeztet` = csak a 300 ezres jelzés	„500 K-ra tegyünk hard limitet , ekkor mindenképpen cserész”; „ez csak átmeneti mivel csökkent a felügyeletem a gépnél”	2026-12-23
6: javitoreteg	figyelmeztet	a zárásig: a javítótáblák üresek, és a megjelenítési út egyet sem olvas (F241 KI26)	„Igen, elfogadom a tervet, mehet a repóba” (D56, a terv a KI26.1 kapuival; a `figyelmeztet` induló mód a kapitány döntése)	2026-12-22
7: 

### eszkozok/folt_kapu.py:881-1010
881: JAVITORETEG_KAPCSOLO = 'javitoreteg'
882: MOTIVUMOK = 'adat/motivumok.tsv'
883: JAVITOTABLA_MAPPAK = ('adat/', 'konkordancia/')
884: # A javítóréteg-kapu zárt kivétellistája, EGY helyen (F241-KI26.1): kulcs -> (indok, ujjlenyomat). Új név vagy megváltozott
885: # tartalom csak ide írva megy át; az új ujjlenyomatot a lelet kiírja, átírni a változás átnézése után szabad. A halott
886: # bejegyzést a `teszt_folt_kapu.JavitoretegKivetel` fogja. `modul`: út (a modul leleteit nem nézi; ujjlenyomat: a kör többi
887: # moduljában használt nevei és függvényeik törzse). `tabla`: út (a tartalom; a `CSAK_FEJLEC` tábláinál a fejléc). `feltetel`:
888: # (fájl, a cikkazonosítót hordozó legkülső függvény vagy modulszintű név) (az azonosítót hordozó utasítások). `hivas`:
889: # (fájl, hívott név) (a hívó utasítások és a függvény törzse; sablonnál a sor).
890: JAVITORETEG_KIVETEL = {
891:     'modul': {'eszkozok/ellenoriz.py': ('a repó adat- és lapellenőrzője, a lapra nem ír; a kör csak a rögzített neveit használja (a hivatkozott moduljai benne vannak)', 'c26dd4521563')},
892:     'tabla': {
893:         'adat/lap_javitasok.tsv': ('a prózajavítás naplója (/lap-javit), nem adatot javító tábla', '6b6443564f11'),
894:         'adat/kiejtes_kivetelek.tsv': ('a kiejtés-formázó kivételszótára, szótári szöveget, igehelyet, Strong-számot nem cserél', '799bcece31bc'),
895:         'adat/kiejtes_heber_kivetelek.tsv': ('a héber kiejtés-formázó kivételszótára, szótári szöveget nem cserél', 'e896e47343b6'),
896:         'adat/sece_homonim_alsor.tsv': ('a SECE homonim-alsorok jegyzéke (bemenő adat), nem cserél szöveget', '06e6145f6b05'),
897:     },
898:     'feltetel': {
899:         ('eszkozok/sqlite_epit.py', 'probak'): ('az adatbázis-építő önpróbája: elvárt értéket vet össze, megjelenítést nem vezérel', '5d4f22dbe19d'),
900:         ('eszkozok/general.py', 'K9_KULON_BLOKK_ID'): ('a generátor belépőpontjának hiánylista-bontása, szótári szöveget nem javít', '620bca85ae43'),
901:         ('eszkozok/olvasoi_kapu.py', 'KAPUK'): ('az olvasói kapu szabályleírásai (tételszám a mondatban), feltételt nem vezérel', '0c98d6011128'),
902:         ('eszkozok/olvasoi_kapu.py', 'ARANY'): ('az olvasói kapu mércelapja: ellenőriz, megjelenítést nem vezérel', 'dfc929d394ae'),
903:         ('eszkozok/lexikon_general.py', 'KETRETEGU_BDB_KARTYA'): ('szerkezeti kapcsoló, szöveget nem javít; a halmaz megszűnéséig', 'c5e78345afac'),
904:         ('eszkozok/lexikon_general.py', 'UJ_LAPSZERKEZET'): ('szerkezeti kapcsoló, szöveget nem javít; a halmaz megszűnéséig', '50afd1dff651'),
905:     },
906:     'hivas': {
907:         ('eszkozok/karoli_modern_export.py', 'nevelo_javit'): ('névelő-formázó (a/az), nem adatjavítás', 'a0418dfde994'),
908:         ('eszkozok/karoli_strong_export.py', 'nevelo_javit'): ('névelő-formázó (a/az), nem adatjavítás', 'bc13eb287087'),
909:         ('eszkozok/olvaso_szerver/szokartya_szoveg.py', 'geresh_javit'): ('a rövidítőjel helye (írásjel-formázó), betűt, szót nem cserél', '28c5e303bd57'),
910:         ('eszkozok/lapgen/munkaszo.py', '_tabla_javit'): ('a tábla ismétlődő mondatait jegyzetbe rendező tördelés', '5808cd445cd7'),
911:         ('eszkozok/lsj_forras_javit.py', 'JavitasHiba'): ('kivételosztály, nem javítás', 'ca36fc74f624'),
912:         ('eszkozok/lxx_os_import.py', 'lefedettseg_javit_konyv'): ('importkor futó, fájlt író lépés, a betöltés előtt', '3087e25eaa4e'),
913:         ('eszkozok/bdb_tagolas.py', 'javit'): ('paraméter-horog: javítást egy hívó sem ad át (a `javit=` argumentumot a kapu fogja)', '4f51f0b8a7d3'),
914:         ('eszkozok/lapgen/bemenet/gerinc.py', 'forras_javitott'): ('a példahely okkódjának olvasása (jelölés), cserét nem végez', 'ba9d72a5c61d'),
915:         ('eszkozok/lapgen/bemenet/gerinc.py', 'forras_javitott='): ('a példahely jelölő mezőjének átadása, cserét nem végez', 'd386a5eebef7'),
916:         ('eszkozok/lapgen/szamitas/kolofon.py', 'javitasok='): ('a kolofon javítási dátumai (a prózanapló), cserét nem végez', '00f9dd160dcf'),
917:         ('eszkozok/lapgen/szamitas/kolofon.py', 'javitasok'): ('ugyanaz a dátummező, az olvasása', 'ba812e2ee62a'),
918:         ('eszkozok/lapgen/megjelenites/md/kolofon.py', 'javitasok'): ('ugyanaz a dátummező, a kiírása', '75adb8cbfe3d'),
919:         ('eszkozok/lapgen/szamitas/szotari_gerinc.py', 'forras_javitott'): ('a példahely jelölő mezőjének olvasása, cserét nem végez', '6a03383f5e4e'),
920:         ('eszkozok/nyilt_mag_szovegek.py', 'nevelo_javit'): ('névelő-formázó (a/az), nem adatjavítás', 'f323622aa96e'),
921:         ('eszkozok/nyilt_mag_export.py', 'nevelo_javit'): ('névelő-formázó (a/az), nem adatjavítás', 'a48cb437ea65'),
922:         ('eszkozok/nyilt_mag_export.py', 'kh_javitott'): ('az ellenőrzött Károli-KH tábla szintjeinek számlálása, helyet nem cserél', 'feaec0d8abaf'),
923:         ('eszkozok/olvaso_szerver/konfig/feliratok.tsv', 'kezi_identitas_javitas'): ('a versmegfeleltetés forrásának olvasói felirata', 'e989a8d77455'),
924:         ('eszkozok/lapgen/bemenet/nyelvi_hatter.py', 'b77_lsj_forras_javitas'): ('jelző mondatot ad a lapra, szótári szöveget nem cserél', '0c9e31a803dc'),
925:         ('eszkozok/lapgen/bemenet/kereszthiv.py', '_javitott_epit'): ('az ellenőrzött Károli-KH tábla betöltése (sorválogatás), helyet nem cserél', 'faf1143e77a3'),
926:         ('eszkozok/lapgen/bemenet/kereszthiv.py', 'b72_karoli_kh_javitott'): ('az ellenőrzött Károli-KH tábla betöltése (sorválogatás), helyet nem cserél', '62a7ef2296de'),
927:         ('eszkozok/karoli_kh_szuro.py', '_javitott'): ('az ellenőrzött Károli-KH tábla betöltése (sorválogatás), helyet nem cserél', 'a7978b337daf'),
928:     },
929: }
930: # Növekvő napló: a sorai a rendes menetben szaporodnak, ezért csak a fejléce rögzített.
931: CSAK_FEJLEC = frozenset({'adat/lap_javitasok.tsv'})
932: # A `kivétel` / `alsor` nevű tábla a megjelenítési úton csak a zárt listáról olvasható.
933: KIVETELNEV_RX = re.compile(r'kivetel|alsor', re.IGNORECASE)
934: ELSZAMOLAS_MAPPA = 'eszkozok/elszamolas'
935: MOTIVUM_ID_RX = re.compile(r'^([A-Z]+-\d{3})\t', re.M)
936: JAVITO_HIVAS_RX = re.compile(r'javit', re.IGNORECASE)
937: # A nem Python megjelenítési fájlok: az olvasó-szerver és a lapgen mappájában mind, máshol az, amelyikre a kód hivatkozik.
938: SABLON_KIT = ('.js', '.mjs', '.html', '.htm', '.css', '.json', '.toml', '.svg', '.j2', '.jinja', '.jinja2', '.tmpl', '.tpl')
939: SABLON_MAPPAK = ('eszkozok/olvaso_szerver/', 'eszkozok/lapgen/')
940: SABLON_KONFIG_RX = re.compile(r'^eszkozok/olvaso_szerver/konfig/[^/]+\.tsv$')
941: UTROL_TOLTOK = frozenset({'spec_from_file_location', 'SourceFileLoader', 'load_source', 'run_path'})
942: NEVROL_TOLTOK = frozenset({'import_module', '__import__', 'run_module'})
943: 
944: 
945: def _szoveg(root, ut):
946:     with open(os.path.join(root, *ut.split('/')), encoding='utf-8', errors='replace') as f:
947:         return f.read()
948: 
949: 
950: def javitoreteg_mod(root):
951:     """`figyelmeztet` / `bukik` a kapcsolótábla `javitoreteg` sorából; hiányzó tábla vagy sor: `bukik`; egyéb érték: ValueError."""
952:     ut = os.path.join(root, *KAPU_MODOK.split('/'))
953:     if not os.path.isfile(ut):
954:         return 'bukik'
955:     sorok = [m for _n, m in tsv_sorok(_szoveg(root, KAPU_MODOK))[1] if m[0] == JAVITORETEG_KAPCSOLO]
956:     if not sorok:
957:         return 'bukik'
958:     if len(sorok) > 1 or len(sorok[0]) < 2 or sorok[0][1] not in ('figyelmeztet', 'bukik'):
959:         raise ValueError('%s: a `%s` kapcsoló kétszer áll vagy ismeretlen módú' % (KAPU_MODOK, JAVITORETEG_KAPCSOLO))
960:     return sorok[0][1]
961: 
962: 
963: def javitotablak(root):
964:     """A meglévő javítótáblák útjai."""
965:     return sorted(u for m in JAVITOTABLA_MAPPAK for u in fajlok_refnel(root, None, m)
966:                   if u.endswith('.tsv') and _javitotabla_e(u) and u not in JAVITORETEG_KIVETEL['tabla'])
967: 
968: 
969: def _tabla_to(ut):
970:     """A táblanév töve az `as`/`asok` rag nélkül (`lsj_forras_javitas` -> `lsj_forras_javit`): a modult is megtalálja."""
971:     return re.sub(r'as(?:ok)?$', '', os.path.splitext(os.path.basename(ut))[0])
972: 
973: 
974: def _fa(x):
975:     """Forrásszövegből szintaxisfa; a kész fát változatlanul adja."""
976:     return ast.parse(x) if isinstance(x, str) else x
977: 
978: 
979: def _bejar(fa):
980:     """A fa minden csomópontja, egyszer bejárva (a lista a fán marad: a kör 200 modulját több keresés is olvassa)."""
981:     if not hasattr(fa, 'bejart'):
982:         fa.bejart = list(ast.walk(fa))
983:     return fa.bejart
984: 
985: 
986: def _docstringek(fa):
987:     return {id(n.value) for n in _bejar(fa) if isinstance(n, ast.Expr) and isinstance(n.value, ast.Constant)}
988: 
989: 
990: def _nevek(n, docstringek):
991:     """A csomópont azonosítói és szöveg-literáljai."""
992:     if isinstance(n, ast.Constant) and isinstance(n.value, str) and id(n) not in docstringek:
993:         return [n.value]
994:     if isinstance(n, ast.Name):
995:         return [n.id]
996:     if isinstance(n, ast.Attribute):
997:         return [n.attr]
998:     if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
999:         return [n.name]
1000:     if isinstance(n, ast.alias):
1001:         return [n.name, n.asname or '']
1002:     if isinstance(n, ast.ImportFrom):
1003:         return [n.module or '']
1004:     return []
1005: 
1006: 
1007: def _emlitesek(forras, tovek):
1008:     """{tő: első sorszám}: mely javítótábla-tövet említi a modul."""
1009:     fa = _fa(forras)
1010:     docstringek, ki = _docstringek(fa), {}

### eszkozok/folt_kapu.py:1328-1417
1328: def javitoreteg_vizsgalat(root):
1329:     """[(fájl, sor, üzenet)]: a T, O, C, J pont leletei."""
1330:     leletek = []
1331:     tablak = javitotablak(root)
1332:     tovek = sorted({_tabla_to(t) for t in tablak} | {_tabla_to(t) for t in LELTAR_TABLAK if _javitotabla_e(t)})
1333:     fak, sablonok, feloldatlanok = megjelenitesi_kor(root)
1334:     megj = set(fak) - set(JAVITORETEG_KIVETEL['modul'])
1335:     leletek += [(u, 0, 'a fájlútról betöltött modul útja nem oldható fel: a kapu nem ítélhet zöldet') for u in feloldatlanok]
1336:     leletek += [(u, 0, 'a kivételtábla tartalma eltér a kivétellistán rögzítettől (ujjlenyomat: %s, a listán: %s)' % (uj, k[1]))
1337:                 for u, k in sorted(JAVITORETEG_KIVETEL['tabla'].items()) if os.path.isfile(os.path.join(root, *u.split('/')))
1338:                 for uj in [tabla_ujjlenyomat(root, u, u in CSAK_FEJLEC)] if uj != k[1]]
1339:     kivetel_tovek = sorted({os.path.splitext(os.path.basename(u))[0]
1340:                             for m in JAVITOTABLA_MAPPAK for u in fajlok_refnel(root, None, m)
1341:                             if u.endswith('.tsv') and KIVETELNEV_RX.search(os.path.basename(u))
1342:                             and u not in JAVITORETEG_KIVETEL['tabla']})
1343:     idk = set()
1344:     if os.path.isfile(os.path.join(root, *MOTIVUMOK.split('/'))):
1345:         idk = set(MOTIVUM_ID_RX.findall(_szoveg(root, MOTIVUMOK).replace('\r\n', '\n')))
1346:     if not idk:
1347:         leletek.append((MOTIVUMOK, 0, 'nincs motívum-azonosító: a cikkazonosítós feltétel nem kereshető'))
1348:     forrasok = {ut: (_szoveg(root, ut).lstrip('\ufeff'), fa) for ut, fa in fak.items()}
1349:     fuggvenyek = _fuggvenynevek(fak.values())
1350:     jmodulok = {n for n in (os.path.splitext(os.path.basename(u))[0] for u in fak) if JAVITO_HIVAS_RX.search(n)}
1351:     for ut, k in sorted(JAVITORETEG_KIVETEL['modul'].items()):
1352:         uj = modul_ujjlenyomat(ut, forrasok[ut][0], fak) if ut in fak else k[1]
1353:         if uj != k[1]:
1354:             leletek.append((ut, 0, 'a kizárt modulból a megjelenítési kör mást használ, mint amit a kivétellista rögzít: %s '
1355:                             '(ujjlenyomat: %s, a listán: %s)' % (', '.join(sorted(modul_hasznalat(ut, fak))), uj, k[1])))
1356: 
1357:     def kivetel(fajta, ut, nev, ujj):
1358:         """Igaz, ha a név a listán áll és a tartalma a rögzített; eltérő tartalomnál lelet, és szintén igaz."""
1359:         k = JAVITORETEG_KIVETEL[fajta].get((ut, nev))
1360:         if k is None:
1361:             return False
1362:         uj = ujj()
1363:         if uj != k[1]:
1364:             leletek.append((ut, 0, 'a kivétel tartalma megváltozott: %s (%s; ujjlenyomat: %s, a listán: %s)' % (nev, fajta, uj, k[1])))
1365:         return True
1366: 
1367:     for ut in sablonok:
1368:         for sor, fajta, nev, szoveg in sablon_leletek(_szoveg(root, ut), idk, tovek):
1369:             if not kivetel(fajta, ut, nev, lambda: _ujjlenyomat([szoveg])):
1370:                 leletek.append((ut, sor, ('cikkazonosítós feltétel a lapgenben vagy az olvasóban: %s (sablon)' if fajta == 'feltetel'
1371:                                           else 'javítás a betöltés és megjelenítés között: javító név a sablonban: %s') % nev))
1372:     olvasok = {}                                    # tő -> [modul:sor]
1373:     for ut in sorted(u for u in fajlok_refnel(root, None, 'eszkozok/') if u.endswith('.py')):
1374:         nev = os.path.basename(ut)
1375:         if nev.startswith(('teszt_', 'test_')) or '/tesztek/' in ut or ut == 'eszkozok/folt_kapu.py':
1376:             continue
1377:         forras = forrasok[ut][0] if ut in forrasok else _szoveg(root, ut).lstrip('\ufeff')
1378:         try:
1379:             fa = fak[ut] if ut in fak and fak[ut].body else ast.parse(forras)
1380:             em = _emlitesek(fa, tovek)
1381:             feltetelek = cikkazonosito_feltetelek(fa, idk) if ut in megj else []
1382:             kivetel_em = _emlitesek(fa, kivetel_tovek) if ut in megj else {}
1383:         except (SyntaxError, ValueError):
1384:             leletek.append((ut, 0, 'a modul nem elemezhető: a kapu nem ítélhet zöldet'))
1385:             continue
1386:         for to, sor in em.items():
1387:             olvasok.setdefault(to, []).append('%s:%d' % (ut, sor))
1388:         if ut not in megj:
1389:             continue
1390:         if em:
1391:             leletek.append((ut, min(em.values()), 'javítás a betöltés és megjelenítés között: a megjelenítési modul '
1392:                             'javítótáblát olvas vagy alkalmaz (%s)' % ', '.join('%s*, %d. sor' % x for x in sorted(em.items()))))
1393:         for to, sor in sorted(kivetel_em.items()):
1394:             leletek.append((ut, sor, 'a kivétellistán nem szereplő kivételtáblát olvas: %s' % to))
1395:         kivett = {nev for nev in sorted({x[2] for x in feltetelek})
1396:                   if kivetel('feltetel', ut, nev, lambda: feltetel_ujjlenyomat(forras, fa, idk, nev))}
1397:         for nev in sorted({x[2] for x in feltetelek} - kivett):       # nevenként egy lelet, minden azonosítóval
1398:             itt = [(sor, i) for sor, i, x in feltetelek if x == nev]
1399:             leletek.append((ut, itt[0][0], 'cikkazonosítós feltétel a lapgenben vagy az olvasóban: %s (%s)'
1400:                             % (', '.join(sorted({i for _s, i in itt})), nev)))
1401:         hivasok = {fn: sor for fn, sor in sorted(javito_hivasok(fa, fuggvenyek, jmodulok).items())
1402:                    if not kivetel('hivas', ut, fn, lambda: hivas_ujjlenyomat(ut, fn, forrasok, fuggvenyek, jmodulok))}
1403:         if hivasok:
1404:             leletek.append((ut, min(hivasok.values()), 'javítás a betöltés és megjelenítés között: javító hívás: %s'
1405:                             % ', '.join(sorted(hivasok))))
1406:     for t in tablak:
1407:         db = len(tsv_sorok(_szoveg(root, t))[1])
1408:         if not db:
1409:             continue
1410:         ki = olvasok.get(_tabla_to(t), [])
1411:         itt = [x for x in ki if x.rsplit(':', 1)[0] in megj]
1412:         mas = [x for x in ki if x not in itt]
1413:         leletek.append((t, 0, 'a javítótábla nem üres: %d sor; olvassa a megjelenítési úton: %s; más: %s'
1414:                         % (db, ', '.join(itt) or 'senki', ', '.join(mas) or 'senki')))
1415:     return leletek
1416: 
1417: 

### eszkozok/folt_kapu.py:1427-1443
1427: def javitoreteg_futtat(root, elszamolas=False):
1428:     """A `--javitoreteg` kimenete és kilépési kódja."""
1429:     try:
1430:         mod = javitoreteg_mod(root)
1431:         leletek = javitoreteg_vizsgalat(root)
1432:         if elszamolas:
1433:             leletek += elszamolatlan_meresek(root)
1434:     except (ValueError, OSError, ImportError, GitHiba) as e:
1435:         print('HIBA: %s' % e, file=sys.stderr)
1436:         return 2
1437:     cimke = 'HIBA' if mod == 'bukik' else 'FIGYELMEZTETÉS'
1438:     for f, n, u in leletek:
1439:         print('%s  %s:%d  %s' % (cimke, f, n, u))
1440:     print('javítóréteg-kapu (mód: %s): %d lelet' % (mod, len(leletek)))
1441:     return 1 if leletek and mod == 'bukik' else 0
1442: 
1443: 

### eszkozok/lap_hibaszam.py:1130-1164
1130:                     o, l, szam, ', több, mint a kivétel (%s)' % k[1]['db'] if k else ', és nincs rá kivétel'))
1131: 
1132:     # a KI18 előtt a mérce minden lapja mért (a ki nem mért lap nem 0)
1133:     if ki18:
1134:         for l in LAPOK_MERCE:
1135:             if l not in mertek:
1136:                 b('F4', TABLA, 0, 'a nulla-mércés %s lap nincs mérve (kimaradt vagy nincs a motívumok közt): a „nem tudom” '
1137:                                   'nem zöld' % l)
1138: 
1139:     # F8/F9 (KI16-K): a mérés hatóköre és a kivétel jelölése
1140:     if ki18:
1141:         for o, h in nem_teljes_okok(root, fej_hash):
1142:             b('F8', HIBAOKOK, 0, 'a(z) %s számlálójának hatóköre `%s`, nem `teljes`: a „nem tudom” nem zöld' % (o, h))
1143:     lapmappa, jelolesek = egyezes or elonezet, {}
1144:     for (o, l), a_ in sorted(allapot.items()):
1145:         if a_ != 'KIVÉTEL':
1146:             continue
1147:         kn, kd = kiv[(o, l)]
1148:         p = lap_ut(lapmappa, l) if lapmappa else None
1149:         if p is None:
1150:             if ki18:
1151:                 b('F9', KIVETELEK, kn, 'a (%s, %s) kivétel jelölése lap nélkül nem igazolható: add meg a lapok mappáját (--egyezes)' % (o, l))
1152:             continue
1153:         jel = unicodedata.normalize('NFC', kd['jeloles'].strip())
1154:         jelolesek.setdefault((l, jel), []).append((o, kn, int(sorok[(o, l)][1]['szam'])))
1155:         if any(len(m) == len(LISTA_OSZLOPOK) and m[0] == l and m[3].strip() == jel for _n, m in tsv(lszoveg)):
1156:             b('F9', KIVETELEK, kn, 'a (%s, %s) kivétel `jeloles`-e maga a talált hibás szöveg, nem jelölés: `%s`' % (o, l, jel))
1157:     for (l, jel), tetelek in sorted(jelolesek.items()):     # a közös jelölés darabszáma a kivételek közt oszlik meg
1158:         kell, db = sum(x[2] for x in tetelek), lap_szoveg(lap_ut(lapmappa, l)).count(jel)
1159:         if db < kell:
1160:             b('F9', KIVETELEK, tetelek[0][1], 'a %s lapon a `%s` jelölés %d helyen áll, a kivételek (%s) %d találatot takarnak: '
1161:               'néma kivétel nincs' % (l, jel, db, ', '.join(x[0] for x in tetelek), kell))
1162: 
1163:     # a lapon újraszámolt szám és sha256 (`--elonezet-gyoker`, a `kesz` a kapitány gépén)
1164:     if elonezet:

### adat/SEMA.md:2849-2868
2849: ### 2.78 `kapu_modok.tsv` — a kapuk munka/kiadás módjának központi kapcsolótáblája (F0.76, 2026-11-30)
2850: 
2851: Kézi tábla. Egy sor egy kapcsoló: egy kapu (ma a `hash_or`, a lapgenerátor mércéjének hash-őre, és a `szamlalo_pontossag`, az E51 kapu, 2.101) módja, a szerkesztő
2852: szavával és a határidővel. A kapu a módját innen olvassa (`eszkozok/lapgen/regresszio.py` `kapu_mod`), nem a kódból; a
2853: hiányzó tábla vagy sor kiadási mód (bukik). Oka: a szerkesztő szava („mérci kikapcsolhatok”, 2026-11-24) hat napig csak
2854: `IRANY.md`-mondat volt, gépi kapcsoló nélkül („kapu kell erre nem átadó jegyzet”, 2026-11-30).
2855: 
2856: | Oszlop | Tartalom |
2857: |---|---|
2858: | `kapcsolo` | a kapu azonosítója (`hash_or` · `szamlalo_pontossag` · `javitoreteg`: a javítóréteg-kapu, `eszkozok/folt_kapu.py --javitoreteg`, F241-KI26.1: betöltés és megjelenítés között nincs adatjavítás, nincs cikkazonosítós feltétel, a javítótábla üres, nincs elszámolatlan mérés (`eszkozok/elszamolas/`); kivétel csak a `JAVITORETEG_KIVETEL` zárt listán, a tartalom ujjlenyomatával · `kemeny_csere`: az 500 ezres kötelező session-csere hookja, `eszkozok/kemeny_csere_or.py`; itt `bukik` = kényszer, `figyelmeztet` vagy hiányzó sor = nincs kényszer) |
2859: | `mod` | `figyelmeztet` (munka mód: az eltérés FIGYELMEZTETÉS, kilépési kód 0) · `bukik` (kiadási mód: BUKÁS) |
2860: | `meddig` | a feltétel, amikor a sor `bukik`-re vált (szabad szöveg, kötelező) |
2861: | `szerkeszto_szava` | a szerkesztő szava szó szerint, idézőjelben (kötelező) |
2862: | `datum` | a szerkesztő szavának napja (`ÉÉÉÉ-HH-NN`, kötelező) |
2863: 
2864: **Kulcs:** `kapcsolo`. **Kapu (E44, 3.11):** az `IRANY.md`-ben a kapu módját kimondó mondat `kapcsoló: <név> (<mód>)`
2865: jelölőt kap; a jelölt kapcsolónak a táblában kell állnia ugyanazzal a móddal, és minden táblasornak legyen jelölője;
2866: érvénytelen mód, üres `meddig` / `szerkeszto_szava` / `datum` és kétszer álló kapcsoló HIBA. A nyersjel- és a
2867: motívum-azonosító kapu munka/kiadás módja nem ebből jön (futási paraméter: `general.py --mod`), egyelőre nincs a táblában.
2868: 

### eszkozok/szamlalo_pontossag.py:1-60
1: #!/usr/bin/env python3
2: # -*- coding: utf-8 -*-
3: """
4: szamlalo_pontossag.py -- F241-K54: a számláló-pontossági kapu (E51).
5: 
6: Egy okszámláló (`adat/hibaokok.tsv`, `szamlalo`) 0-s vagy kis találatszáma nem bizonyítja, hogy jól számol. A mérés a
7: `szamlalo-ellenor` agent TSV-je (`naplok/` alatt), fejléce: `lap sor csoport itelet reteg bizonyitek`. Két mód egy
8: fájlban (a NEM ELDÖNTHETŐ és a NEM IGAZOLT egyik hányadosba sem számít):
9:   * pontosság (a számláló találatai): `itelet` ∈ {VALÓDI, ÁLPOZITÍV, NEM ELDÖNTHETŐ};
10:     pontossag = VALÓDI / (VALÓDI + ÁLPOZITÍV);
11:   * teljesség (az ok ismert forráshelyei, ÁLNEGATÍV mód): `itelet` ∈ {MEGTALÁLT, ÁLNEGATÍV, NEM IGAZOLT};
12:     teljesseg = MEGTALÁLT / (MEGTALÁLT + ÁLNEGATÍV).
13: A pontossági sorok száma (VALÓDI + ÁLPOZITÍV + NEM ELDÖNTHETŐ) a számláló találatszáma, azaz `utana + nyitott` (a
14: `nyitott` a számláló „<ok> nyitott: n” sora szerinti, név szerint nyitott darab: a hiba 0, de a maradék nyitott; a D22
15: szerinti lezárás), mintavételnél a `meres` mező `n=` értéke. Kizárt sor: amelynek `bizonyitek` mezője
16: `[BEFAGYASZTOTT]` előtaggal kezdődik (a befagyasztott lap a régi kiadás, nem a mai generátor kimenete; az orkesztrátor, 2026-12-14): ítélettől függetlenül egyik hányadosba és az n-be sem
17: számít (`kizart` darab); a lapjának (az első `[A-Z][A-Z0-9]*-\\d{3}` azonosító) szerepelnie kell az
18: `adat/lap_befagyasztas.tsv` `id` oszlopában, különben az állapot-kapu HIBA.
19: 
20: A mérés és az ok kapcsa az `adat/szamlalo_meresek.tsv` (SEMA 2.101): `ok_id meres pontossag teljesseg nyitott elfogadva elfogadva_teljesseg proveniencia`;
21: a `hibaokok.tsv` sémája nem változik. A kapu két részből áll:
22:   (A) állapot-kapu: a fej-állapot MINDEN `hibaokok.tsv`-sorára: a `utana` egész; nyitott ok nem 0-s számlálóval nem
23:       lehet 0 (K54 kapu-döntés 2) -- kivéve, ha a számláló név szerint nyitottat ír (`nyitott` > 0: JELZÉS, következetes,
24:       D22); kész ok nem lehet >0, és `nyitott` > 0-val FIGYELMEZTETÉS; van mérés-sor, a `nyitott` nemnegatív egész, a mérő
25:       TSV olvasható, a pontossági sorok száma = a találatszám (`n=`, különben `utana + nyitott`; az `n` nem nagyobb
26:       ennél), a tárolt hányadosok = az újraszámoltak;
27:       a pontosság a küszöb alatt HIBA, ha n ≥ `min_n` (kisebb mintán FIGYELMEZTETÉS); `kesz` oknál az ÁLNEGATÍV hely
28:       HIBA, a 0/0 teljesség nem értelmezett (JELZÉS, K54 kapu-döntés 1); nem `kesz` oknál a teljesség a küszöb alatt
29:       HIBA, ha k ≥ `min_n`; a `szamlalo_meresek.tsv` sorai: fejléc, egyedi és létező `ok_id`, proveniencia;
30:   (B) diff-kapu (base..head): a hatályos ok (új sor, változott `szamlalo`, `kesz`-re váltó `allapot`) mérő TSV-je
31:       szerepel a diffben (friss mérés).
32: A küszöb (pontosság és teljesség ≥ 0,8, n ≥ 10) szerkesztői döntés: a szerkesztő, 2026-12-13: „Igen, mehet így” (F241-K54).
33: Elfogadott pontosság (az orkesztrátor döntése, a szerkesztő 2026-12-14-i szava alapján): az `elfogadva` mező `-` (nincs
34: elfogadás) vagy nem üres szöveg, amely a döntést nevezi meg; ha nem `-`, a küszöb alatti pontosság (n ≥ `min_n`) nem HIBA,
35: hanem JELZÉS. Csak a pontossági küszöbre hat: a nyitott+0, a kész ok ÁLNEGATÍV-ja, az elavult mérés és a teljesség
36: szabálya változatlan. Küszöb feletti (vagy nem értelmezhető) pontosságnál az elfogadás felesleges (FIGYELMEZTETÉS).
37: Elfogadott teljesség (a kapitány, F241 D41, 2026-12-20; DT1226): az `elfogadva_teljesseg` mező `-` vagy
38: `elfogadott teljesség <X.XX> (…)`, a zárójelben döntéshivatkozással ÉS `lejárat: N<szám>` résszel; mindig lejárattal. HIBA,
39: ha az alak rossz, nincs döntéshivatkozás, nincs lejárat, az érték nem egyezik a mérésből újraszámolt teljességgel, vagy a
40: lejárat lejárt. A lejárat két alakú (mindkét elfogadás-mezőre közös, `lejarat_lejart`): `lejárat: <szál>/<lépés>` (pl.
41: `241/KU6`): lejárt, ha az `adat/terv_lepesek.tsv` (szal, lepes) sorának `allapot`-a `kesz` vagy `elvetve`, vagy a sor nincs;
42: `lejárat: N<szám>`: lejárt, ha az `N<szám>` tétel nem nyitott: a `NYITOTT_FELADATOK.md` „## Lezárva” szakasz előtt
43: nincs olyan listaelem, amely `**N<szám>` jelöléssel kezdődik (`- **N320** — …`), vagy az (bármelyik) `~~`-jel kezdetű vagy az
44: első sorában „lezárva”, „lezárt” vagy „elvetve” áll (a legszigorúbb értelmezés: a hiányzó tétel és a hiányzó fájl is lejárt).
45: Ha rendben van, a küszöb alatti teljesség (k ≥ `min_n`, nem `kesz` ok) nem HIBA, hanem JELZÉS; hatástalan (küszöb feletti)
46: elfogadásnál FIGYELMEZTETÉS. Csak a teljességi küszöbre hat: a kész ok ÁLNEGATÍV-ja, a pontosság, a nyitott+0 és az elavult
47: mérés szabálya változatlan.
48: A pontosság elfogadása (`elfogadva`) is kaphat lejáratot (DT1226): ha van és lejárt, HIBA; ha nincs, az állapot-kapu (A)
49: FIGYELMEZTETÉST ad (a régi sorok miatt), a diff-kapu (B) viszont HIBÁT, ha egy új vagy megváltozott `elfogadva` nem nevez lejáratot.
50: A mód az `adat/kapu_modok.tsv` `szamlalo_pontossag` sora: `figyelmeztet` esetén minden HIBA FIGYELMEZTETÉSre
51: fokozódik le (`[figyelmeztető mód: HIBA lenne]` előtaggal, kilépési kód 0), `bukik` esetén bukik; hiányzó sor: `bukik`.
52: 
53: A `--futtat` (lassú, okonként perc): lefuttatja a `hibaokok.tsv` `szamlalo` parancsát, és a mért értéket a tárolt `utana`-val
54: és `nyitott`-tal veti össze. NEM fut a CI-ben és nem a push_elott-ban.
55: 
56: Használat:
57:     python eszkozok/szamlalo_pontossag.py --meres naplok/<f>.tsv [--csoport <ok_id>]   # a mérés újraszámolása
58:     python eszkozok/szamlalo_pontossag.py --meres naplok/<f>.tsv --sor <ok_id>         # `pontossag<TAB>teljesseg` a táblába
59:     python eszkozok/szamlalo_pontossag.py --allapot [--ref <ref>]                      # csak (A), a munkafán vagy a ref-en
60:     python eszkozok/szamlalo_pontossag.py --alap <ref> [--fej HEAD]                    # (A)+(B)
