# A főpróba foltsora — száraz előkészítés, (a) rész (F241-KI23.26, claude-opus-5-6, 2026-12-26)

**Mért lelet: a kiegészített foltsorral az adat-okok, a Károli-háló és a jelölés a jelek utáni állapotról hiba nélkül végigfut: 47 szótári csere; a Károli-hálóból 89 csere, 54 új és 5 törölt sor; az ISTENTISZT-001 és a #1355 soraiból 28 csere és 3 új sor; elutasított sor 0. A korábban mért 17 tábla mind azonos maradt. A teljes lánc az elejétől a mostani kódsorral egyben még nem futott.** Részletek: 10. pont.

Az első futás (2026-12-26, a kiegészítés előtt): a hét beírás kódja és adata eldobható klónon végigment, 31 579 csere, 0 elutasított sor; nyolc ütközést kellett feloldani, ebből öt eddig ismeretlen volt.

`scope=a gyűjtőág 99f624faf és a hét rögzített fej | forras=felrak.py, szaraz_futas.sh eldobható VPS-klónon, KODSOR.tsv | ts=2026-12-26` · Éles adattábla az ágon nem változott; cseresor nem módosult.

## 1. A kódsor
Az ág commitjai a beírás sorrendjében. A főpróba lépésenként veszi át őket (`git cherry-pick`), ugyanebben a sorrendben: egy lépés kódja az előző lépés adata UTÁN kerül be. Gépi alakja: `KODSOR.tsv`. Az átvételi sorrend (a … próza) külön, tiszta klónon végigpróbálva: ütközés 0, a végeredmény az ág fejével azonos.

| Lépés | Commit | Tartalom |
|---|---|---|
| A | `c73ef5cd6`, `3e1dfb34b`, `dfb38b497`, `733a5fcb7` | naplómappa; az ág közvetlen kódja (16 fájl) + 10 folt; a jelentés két sora; `--foltok-fent` |
| B előtt | `0096ca590`, `51af3cc50` | naplómappa; az ág közvetlen kódja (9 fájl) + a 15. előfolt |
| B után | `67cc6e6d2` | a 01–18. folt kód- és tesztrésze |
| C | `b35af43ee`, `68d88491b` | naplómappa; `mert_tanuk`, `beolvaszt_egyenkent`, `tesztek_varthato` |
| versszám | `8796b2d26`, `d0066aeed` | naplómappa; `atvaltas` (D80: saját commit) |
| jelek | `ddb269c6d` | `cimke`, `olvaso_elrejt`, `alaki_tablak`, `egyes_jel`, `kieses_kapu` |
| adat-okok | `2b8a8cf02`, `c268bbaf7`, `66a094634` | naplómappa a `4af5f7465` fejről; ugyanaz a végleges `b282db156` fejre; a `teszt_f280_g1.py` várt mondata |
| kódsorok | `72a520e5a` | a 3. pont két kódsora |
| jelölés | `40e89413b`, `3858e1fce` | naplómappa; a jelölés kódja |
| próza | `0d4f8e3b0` | naplómappa |
| várt értékek | `a721d3c9c`, `009593331` | a 4. pont tesztfoltja; a jellista beírása után zöld, ezért a jellista lépése után veendő át |
| várt értékek (adat-okok) | `68ff11189` | két várt érték, a `ki16_7.tsv` beírása után |
| kapuk | `4df0aad64`, `cdf8fd7c4`, `e55469b24`, `56e1f6dfe` | az adat-mérő a main változata (E56 F6); a nulla-mérce két lapra (D112); az ág öt döntése |

A `KODSOR.tsv` sorai a tényleges átvétel sorrendjében állnak. Az első 25 commit tiszta klónon, ebben a sorrendben átvéve: ütközés 0, a végeredmény a `foproba/` mappán kívül az ág fejével azonos.

**Az adatrészek** (`adat/*.tsv`, a naplótáblák, a beolvasztó `atemelt_naplok.tsv` jegyzéke) nincsenek az ágon. A `felrak.py . adat …` az eredeti foltokból illeszti őket az aktuális fára; kész adatfolt azért nincs eltéve, mert a B jegyzéksora a futás alap-commitjának hash-ét hordozza.

## 2. Kézi és szabállyal végzett feloldások
| # | Fájl | A két változat | Feloldás | Indok |
|---|---|---|---|---|
| 1 | `adat/SEMA.md` | gyűjtőág: 2.108 `terv_inditas.tsv`; B 05. folt: 2.NN `thayer_versszam_atvaltas.tsv`, ugyanott | mindkét szakasz, előbb a 2.108 | két független új szakasz; a 2.NN helyőrző marad |
| 2 | `eszkozok/beolvaszto/mert_tanuk.tsv` | A: új `PERSEUS_XML` sor; C: az öt BDB-sor mérése és öt `_HU` sor | a C tíz sora, utána a `PERSEUS_XML` | az A az öt közös sort nem írta át; sor nem veszett el |
| 3 | `eszkozok/beolvaszto/teszt_beolvaszto.py`, `test_y4` leírása | A: a `PERSEUS_XML` kivétele; C: a `_HU` párok kivétele | mindkét kivétel, név szerinti felsorolással és ellenpéldákkal | kapitányi döntés, 2026-12-25 (a próbalap-menet `feloldas/teszt_y4_leiras.txt` szövege változtatás nélkül) |
| 4 | ugyanott, a `test_y4` feltétele | A: név + tábla + mező; C: `_HU` végződés | a név szerinti `engedett()` hívása | ugyanaz a döntés; a végződésre engedő feltétel tágabb volna |
| 5 | `eszkozok/beolvaszto/atemelt_naplok.tsv` (adatrész) | B: új `thayer` sor; C: a `bdb_pr` tiltólistájának új lenyomata | mindkét sor, láncnév szerint kulcsolva | különböző sorok, csak szomszédosak. **A korábbi menetekben nem látszott, mert a B és a C együtt nem futott** |
| 6 | `adat/javitosor_ok.tsv` (adatrész) | B: 15 `thayer_forras_javitas` sor; C: a H8415/9 új sora, ugyanott | mind a 16, elöl a C sora | a C sora az előtte álló `szotar_hu_javitas` sorokhoz tartozik |
| 7 | `adat/szotar_szakasz_cimke.tsv` (adatrész) | B 18. folt: hat Thayer-címke; KI23.7 `cimke`: a H3334 | mind a hét sor, a B-éi elöl | két független hozzáfűzés a tábla végén |
| 8 | `adat/szotar_hu_javitas.tsv` (adatrész), a `h0558_javitosor` folt | a folt szomszédos sorai Thayer-javítósorok; a B lista ezeket törölte | csak a H0558 sora változik, a B törlései maradnak | a cserélt sor a mai fában pontosan egyszer, változatlanul áll |

Az 5–8. feloldást a `felrak.py` három szabálya végzi (`szabaly`: soronként kulcsolt tábla; `beszuras`: két beszúrás ugyanott; `soros_csere`: sor sorra, törölt szomszédok mellett), teszttel (`teszt_felrak.py`); más ütközésnél megáll.
**Ütközés nélküli háromutas illesztés:** `eszkozok/minoseg/minoseg.py` és `teszt_minoseg.py` (az A bemenetilista-kivétele a gyűjtőág új mércekódja mellé), `adat/szotar_hu_javitas.tsv` (a C 40 törlése a B 708 törlése után; 975 → 227 sor). Minden más folt közvetlenül felment.

**A B lista 01. foltja** azért nem megy fel magában a gyűjtőágra (`eszkozok/szotari_glossza.py` 411. sor), mert a B ágán készült, és annak közvetlen kódváltozására épül: a `7d738cc21` commit a rövid jelentés kiválasztóját átírta („…” és '…' egyformán), és ez egyetlen foltban sem áll. A közvetlen kóddal együtt a folt változtatás nélkül felmegy; ugyanez a teszt a `git apply --check`-kel mérve: nélküle 1-es, vele 0-s kód. A B átadója csak a foltokat sorolja fel, ezért a főpróbán a kilenc közvetlen kódfájl is kell.

**Tárgytalan két folt:** a KI23.5 ágának `bdb_jel/folt/` mappájában álló `mero.patch` és `beolvaszt_belso_fejek.patch` tartalma a KI23.18-cal már a gyűjtőágon van; a KI23.7 végleges ágán egyik sem szerepel. A `teszt_gerinc.patch` archívumban.

## 3. Két kapitányi kódsor
1. **A D94 megjegyzése** („[helyesen 32:28; a héber számozásban 32:29]”): az `atvaltott()` a teljes, zárt megjegyzés két számát nem váltja át, a `lexikon_general.py`-ban és a `lapgen/bemenet/kartya.py`-ban egyformán. Más alakú szögletes zárójel („[helyesen 32:28]”, záratlan, kettősponttal írt) száma átváltódik. Teszt: `teszt_kartya.py` `HelyesbitoMegjegyzes`, mindkét úton; bármelyik fájlból kivéve a feltételt a teszt bukik.
2. **H2555, 1Krón 12:17:** a kért sor (`('H2555', '1Krón 12:17'): 1`) **magában nem hat:** a kivétel csak a versmegfeleltetést hagyta ki, de a Macula `karoli` oszlopa is 12:16-ot ad. Ezért a név szerinti hely most a BDB számát írja be, ha a TAHOT abban a Károli-versben hordozza a szót (`azonos_tahot`, `karoli_tahot`), különben megáll. A korábbi hat hely (Neh 7:68, Préd 5:1) kimenete változatlan. Teszt: `teszt_bdb_vers_jelentes.py` `KaroliSzamuHely`, ellenpróbával; a `SEMA.md` 2.29 mondata igazítva.

## 4. A KI23.7 elavult várt értékei
Mind a 12 eset zöld a végállapoton. Az új értéket a `vart_levezet.py` a cseresorokból számolja: a jellista előtti cellán végrehajtja a lista sorait (a `cella_hash` egyezik), és a régi várt alak helyét követi. Bizonyíték soronként: `VART_ERTEKEK.tsv` (46 tétel).

| Teszt | Eset | Mi avult el | Új érték |
|---|---|---|---|
| `teszt_bont.py` | 3 | 11 nyitott hely „mai alakja” és a visszavont H6307-jel | `teszt_bdb_nyitott_seged.py` `KI237`; `KI237_VISSZAVONT` |
| `teszt_bdb_egyreteg.py` | 3 | ugyanez; a H8611 alakja; 9 rafe-tétel új környezete | `KI237`; `nyitott_rafe.tsv` (adat, a `--rafe-ir` írja) |
| `teszt_bdb_zaras.py` | 4 | a naplószkriptek „׳י” jelhelye (H3847, H5117, H5307, H8033) | a teszt `KI237` táblája; a 2026-10-i naplószkriptek nem változtak |
| `teszt_angol_javitott.py` | 1 | H6133 | `KI237` |
| `teszt_alaklista_glossza.py` | 1 | a H3334 kódbeli kivétele | a cím a `szotar_szakasz_cimke.tsv`-ből |

- **18 új tétel a nyitott rafe-listán** (6 hely, H1215, H1321, H4519, H4520, H7668, H8111; angol, magyar, szakasz): „׳הַמְֿ” → „הַמְֿ׳”. A rafe régi, nyitott hiba; az archivált szabály a régi jelhelyen nem illett rá, ezért eddig nem látszott. A listára veszi, nem javítja.
- **Az adat-okok után további két várt érték avul el** (nem a 12 közül): a Jób 14:23 és az 1Kir 19:26 a `ki16_7.tsv`-ben javítva (`teszt_folt_szamlalo.py` 111 → 109 kivétel; `teszt_kartya.py` GK-A12: a lapon jellel álló hely 1 → 0, a jelet szerkesztett mondat méri).

## 5. A jelölés zárt listája
`olvasott_frissit.py`: a C, a jellista (`ki23_7j`) és az adat-okok (`ki16_7`) naplózott cseréit az olvasott szövegre visszajátssza, és csak akkor ír, ha mind a 28 sor bájtra a mai szöveget adja, és a változott sorok névsora pontosan a várt 11. Más lánc, napló nélküli változás, elmaradt vagy új sor: megállás, írás nélkül. Teszt: `teszt_olvasott_frissit.py`. A főpróbán, a végállapoton futtatandó; az ágon az `olvasott_folytatas.tsv` és az `OLVASOTT_LENYOMAT` a régi. **A száraz futáson:** pontosan a várt 11 sor, az új lenyomat `1b958712c6f7f6f3`; mind a 11 hash és a lenyomat azonos azzal, amit a független ellenőr a saját klónján, az adat-okok nélkül mért. Az adat-okok listája a 28 sor egyikét sem érinti. Utána az `ujraszamol` 0-s kóddal futott: 710 jel, 100 cellás határlista, K1, K2, határkapu, öt szakasz rendben.

## 6. A KI24.2 maradéka
Forrás: `claude/f241-ki24-2-elokeszites` `e7817c516` (**az ág csak a helyi gépen áll, a távoli repóban nincs**; a két listája ezért ide másolva: `ki24_2/`). Soronkénti állás a száraz futás tábláin mérve: `KI24_2_maradek.tsv` (75 sor).
- **70 sor kimarad:** a #1355-tel közös helyeket a KI16.7 vagy a C listája írja, a többit a C lista, a KI23.9, ill. a 3. pont kódsora.
- **Elfogadott és még beírandó sor: nincs.**
- **5 sor névvel nyitva, új elfogadást kér:**
  - H8034 sz8, angol és magyar (k-20): a C lista a rendet írja („עָשָׁה לוֺ”); a helyes עָשָׂה betűpontja csak a KI24.2 listáján áll, vak ítélettel.
  - G2671 sz2, az angol Thayer-cella két helye (g-01, g-02): a D93 csak a magyar szöveget mondja ki, az angol „to being cursed” elcsúszva marad.
  - G2671 sz2, angol „Verfiuchung” (g-03): tanú nincs rá; a magyar párját a B lista javítja.

## 7. Lépéssor a főpróbára
A teljes, lefuttatott parancssor: `szaraz_futas.sh` (`a b c jel1 jel2 jel3 jel4 okok jeloles`). Ami az átadókhoz képest új vagy eltér:
1. Alap: `99f624faf`; előbb `git checkout origin/claude/f241-foproba-elokeszites -- naplok/BEOLVASZTAS/foproba`.
2. A: `proba_beiras.py --foltok-fent --ir` (a foltok már a kódsorban állnak; a két kötelező tanúsort így is megköveteli).
3. B: a jegyzéksor és a beírás a „B előtt” kódon; a „B után” kód és az adatrész csak utána.
4. C: a tiltólista adatrésze a beírás előtt, a javítósoré és a `nyitott_rafe.tsv`-é a `hu_illeszt.py` után.
5. Jelek: a `h0423_mert_szorend_sorok.tsv` két sora fejléc nélkül a `bdb_igehely/mert_szorend.tsv` végére; a jellista után `vart_levezet.py --elott <a jellista előtti commit> --rafe-ir`, majd a várt értékek commitja.
6. Adat-okok, sorrendben: `beolvaszt.py` (`ki16_7.tsv`) → `ellenoriz.py` (0 hiba) → `beir_karoli_halo.py`, előbb próba a pontos darabszámmal, aztán `--ir` → `beir_1355.py --ir`. A Károli-háló beírója a `claude/f241-foproba-futolap` ágon áll; amíg az az ág nincs befésülve, a `szaraz_futas.sh` `okok` lépése itt megáll.
7. **Jelölés:** `olvasott_frissit.py --ir` → `folytatas_jelolt.py ujraszamol --ts <nap> --ir` → **`naplok/BEOLVASZTAS/bdb_jel/regi_hash.py --gyoker .`** (különben a `test_regi_oszlopok_bajtra_azonosak` piros) → `lapgen_terkep.py --ir`. A `teszt_bdb_folytatas.py` `test_zart_lista` a kódátvétel és az újrabélyegzés között szükségszerűen piros.

## 8. Mért futás
**A beírások** (klón: `99f624faf` + a kódsor; rögzített nap: 2026-12-26):

| Lépés | Csere | Változott cella | Elutasított | Idő, perc |
|---|---|---|---|---|
| A | LSJ 249, LXX 89; kiürítés és sornaplók a vezérszkripttel | 249 + 89 | 0 | 6 |
| B | 3414 | 2532 | 0 | 5 |
| C | 10 057 | 7810 | 0 | 7 |
| átváltás és címkék | – | – | – | 2 |
| H6307, kivételek, H0423 | 1 visszavonás, 4 + 2 | 2, 6 + 3 | 0 | 26 (a H6307 visszavonása 20) |
| rövidítőjelek | 17 424 | 13 189 | 0 | 11 |
| kiesésjelek | 293 | 415 | 0 | 10 |
| adat-okok | 47; a #1355 12 cseréje és 3 új sora | 22 | 0 | 5 |
| jelölés | 710 jel | – | – | 2 |

Összesen 31 579 csere. Tiszta idő kb. 74 perc, a várakozás nélkül, három-négy más nehéz futás mellett.

**Független egyezés:** a jel-lánc végén a `bdb_szakaszok.tsv` sha256-ja `14555804defa…`, azonos a KI23.7 saját láncáéval (`veg3`); a `bdb_szakasz_hu.tsv`, a `bdb_vers_jelentes.tsv` és a `forditasok.tsv` BDB-sorai a `#` sorok nélkül szintén. A C utáni három BDB-tábla a dátumoktól eltekintve azonos a KI23.5 próbájáéval. Tehát az A és a B lista, valamint az illesztett kód a BDB-oldalon semmit nem változtatott. Lépésenként 17 tábla lenyomata: `VART_ALLAPOT.tsv`; összevetés a főpróbán: `python naplok/BEOLVASZTAS/foproba/allapot.py --lepes <lépés>`.

**A két kódsor a beírt valódi adaton, mindkét úton:** H8034: „1Móz 32:8 (héber számozás: 32:9) [helyesen 32:28; a héber számozásban 32:29]”; H2555: „1Krón 12:17”.

**Tesztek a végállapoton** (kb. 9 perc, 4 folyamat): a beolvasztó 144 tesztje mind zöld; 35 tesztfájlból 32 zöld. A három piros esetei névre azonosak a `99f624faf`-éval: `teszt_bdb_zaras.py` 6 (a sor–kapu a javítatlan nyers forráshoz mér), `teszt_thayer_api_koteg.py` 3, `teszt_bdb_vers_jelentes.py` 1 (`test_karoli_f85_es_tahot`). A `test_regi_oszlopok_bajtra_azonosak` az alapon piros volt, a `regi_hash.py` után zöld.
**Az ágon, adat nélkül** a beolvasztó 144 tesztjéből 143 zöld; a `test_za1_rogzitett_naplo` és a `teszt_folt_kapu.py` `test_valodi_leltar_kulcsoszlopai` a beírt adatot várja.

## 9. Nyitva
1. **H7235, lezárva** (jóváhagyva, DT-F241fpb): a jelölés a határ helyretételekor a 23. szakasz elejét a 21.-be viszi, és vele a „(מְאֹדׅ” helyet; a javítósor kulcsa (`BDB|H7235|23`) ott marad, ezért a `teszt_szotar_javitas.py` piros, és a lapgen a H7235-öt hordozó lapon megállna. A jelölés ágán ez azért nem látszott, mert a tábla ott nincs újragenerálva. Kész folt: `folt/h7235_javitosor.patch` (a kulcs 23 → 21, szöveg nem változik); a száraz futásban benne van, vele a teszt zöld.
2. **Károli-háló (KI16.7), a beíró javítandói** (a futólap ágán; 10. pont): három hiány, a mai adaton egyik sem ad hibás eredményt.
3. **KI24.2:** az 5 névvel nyitott sor (6. pont).
4. **ISTENTISZT 133., 134., 146–148. sor, lezárva:** a szerkesztő elfogadott szövege a `b282db156` listájában áll, a `beir_1355.py` beírja (28 csere, 3 új sor).
5. **Nem futott** (a kiegészítés után sem; a lánc az elejétől minden kiegészítés után egyszer fut): az utómérés és a visszajátszás a végállapoton, a négy szám, a minőségőr, a lapgen-tesztsor, a teljes kapu, lapgenerálás. A `szaraz_futas.sh` végleges alakja egyben nem futott végig: a C és a jellista utáni adatfoltnál megállt, a javított szabállyal onnan folytattam; a várt értékek és a H7235 lépése utólag került a szkriptbe, a parancsokat ugyanebben az alakban, kézzel futtattam.
6. **Független ellenőr** a 2. pont nyolc feloldását, a 3. pont kódját, a tesztfoltokat és a 10. pontot még nem nézte.
7. **Külön mérő-PR a KI26.3 előtt:** a `folt/ki16_szamlalo_l11_vedelem.patch` (az `--epit-l11` forráskényszere és tesztje) a mainre; addig az L11-lista nem építhető újra.
8. **Új lelet, döntést kér: az `ellenoriz.py` 50. szabálya a jelek beírása után SÉRTÉS (3), a kilépési kód 1;** a `99f624faf`-on RENDBEN. Már a `jel4` állapoton áll, tehát nem a kiegészítés okozza. (a) H1558 sz2: a rövidítőjel a helyére került („׳י” → „י׳”), ezért a szabály kivételsora elavult, és a hely kivétel nélkül maradt (2 tétel). (b) H6307 sz3: a hamis „[…]” jel visszavonása (DT-F241kibdbe) után a szabály a jel hiányát hibának látja. A főpróba PR-ja előtt a szabály kivétellistája (`naplok/BEOLVASZTAS/bdb_pr/jel_kivetelek.tsv`) igazítandó; nem nyúltam hozzá.
9. **E56 F6, döntést kér:** az `adat.py` visszaállítása a main felé rendezi az F6-ot, de a gyűjtőághoz (`99f624faf`) mérve maga lesz mérőváltozás a lapbemenettel egy diffben, ezért a főpróba-ág gyűjtőágra menő PR-ja F6 HIBA-t kap.
10. **Kiosztott helyőrző a Károli-hálóban, döntést kér:** a `csere.tsv` 34 új sorának forrás-mezője „DT-F123o minta”, ez a DT564 régi neve. A kapu (F244, E26) a hozzáadott sorban bukik rajta, a beírás után a `jeloltek.tsv`-ben is. A `b282db156` listájában így áll, ezért nem írtam át; a gyűjtőág `jeloltek.tsv`-jében is 27 ilyen sor van. Ugyanez az E26 a próza-előkészítés három sorában a DT-F241kpa hivatkozásra.
11. **ALVIL-001:** a Ján 11:31 és az Mk 7:26 egyverses sora a mai, többes számú szöveggel íródik be; az ALVIL-lap generálása ezen megállna (F283-kapu). A főpróba négy lapját nem érinti.

## 10. A kiegészítés (2026-12-26, este)
`scope=a jelek utáni állapottól az okok és a jeloles lépés | forras=szaraz_futas.sh, allapot.py eldobható VPS-klónon | ts=2026-12-26`

**A kiinduló állapot.** Az első futás klónja már nem volt meg. Az új klón a kódsorból (`a` … `vart`) és a futólap-próba jelek utáni adatából (`18943291c`) állt össze; két tábla ott eltért (a rafe-lista 17 sora és a szakaszcímkék sorrendje), ezeket a foltsor saját szabálya szerint igazítottam. A `jel4` várt állapotával a 17 tábla mind azonos.

**Az eredmény.** Az `okok` és a `jeloles` lépés 0-s kóddal futott; a régi 17 tábla lenyomata mindkét lépés után azonos az első futáséval. A `VART_ALLAPOT.tsv` kilenc új táblát is mér: `jeloltek` (961 → 1010 sor), `elutasitasi_okok` (69 → 70), `olvasoi_indoklasok` (99 → 25), `olvasoi_nevtabla` (337 → 338), `nyilt_kodkonyv` (451 → 452), a HAMART-001 (1563 → 1549), a TEREMT-001 (107 → 98), az ALVIL-001 (295) és az ISTENTISZT-001 (574) blokklistája. Ezek a `jel4` lépésig a gyűjtőágéival azonosak.

**A `b282db156` és a Károli-háló darabszámai.** A számok nem változnak: a négy lista (`csere`, `okok_csere`, `blokk_csere`, `arva_olvasoi_indoklasok`) a két fejen bájtra azonos. Az Ézs 40:26 és a Zsolt 80:19 átsorolása az ISTENTISZT-001 blokklistáját írja, a háló a HAMART-001, a TEREMT-001 és az ALVIL-001 listáját. Az ok-táblában a #1355 a 4., az 5. és a 124. mintát cseréli és a 127.-et veszi fel, a háló a 119.-et és a 99.-et. Közös sor nincs; a két beírás bármelyik sorrendben ugyanazt adja. A #1355 új mintái a 143 új sor egyikének sem adnak más címkét; árva olvasói indoklás egyik motívumnál sem marad.

**A Károli-háló beírója.** A futólapé (`beir_karoli_halo.py`, `bdbeb9931`) marad; a külön készült saját változat nem kerül az ágra. A kettő kimenete a hat táblán azonos, csak a `dontes_ref` alakja tér el. Tíz rontással próbálva:

| Eset | Megáll írás nélkül? |
|---|---|
| átírt indoklás, kétszer álló régi sor, átírt minta, átírt vagy eltolt blokksor | igen (5 eset) |
| a régi sor más mezője (`dontes`, `karoli_szo`) változott | **nem:** kulcs + indoklás + forrás szerint illeszt, nem a teljes sor szerint |
| csonka lista (kevesebb csere, blokk- vagy árva sor) | **nem:** a darabszámot kiírja, de nem veti össze; a `szaraz_futas.sh` ezért maga követeli meg |

Javítandó a futólap ágán: (1) a jelölt-sor illesztése a teljes régi sorra; (2) a várt darabszám a szkriptben; (3) teszt, mert nincs. Kisebb eltérés: a blokksort a sorszám és a teljes sor sha1-e együtt azonosítja, tehát eltolt listán megáll, rossz sort nem ír.

**E56 F6.** Az `adat.py` két változata öt részben tér el (`epit_l11`, `forras_sha`, `main`, a hibaosztály és egy kiíró); a `talalatok` hívási láncának 31 függvénye azonos. 42 lapon 61 találat, eltérő lap 0. A main tesztje az ágon: 58 teszt zöld, ebből 3 kihagyva (a KI14-lap csak a helyi gépen van meg).

**D112.** `LAPOK_MERCE` = a két kiadandó lap; a `teszt_lap_hibaszam.py` 139/139 zöld. Megmaradt: a mérce lapjának mértnek kell lennie, a TEREMT-001 és az ANTROP-001 mérése, a növekedés tilalma (F3). A `zarolista.py` négylapos listája (D113) nem változott.

**Tesztek a végállapoton** (17 érintett tesztfájl): mind zöld; a `99f624faf` alapján ugyanezek közül az a 14, amely ott megvan, szintén zöld. Az első futás három pirosát (`teszt_bdb_zaras.py`, `teszt_thayer_api_koteg.py`, `teszt_bdb_vers_jelentes.py`) és a beolvasztó tesztjeit nem futtattam újra, mert a kiegészítés a bemenetüket nem érinti.
