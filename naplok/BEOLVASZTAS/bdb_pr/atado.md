# F241 KI23.9 — átadó (2026-12-23, 23:20; harmadik gazda, claude-opus-5-6; ez a szakasz az irányadó, az alatta álló a történet)

**Állapot:** a beírás ellenőrizve (utómérés RENDBEN, 1878 változás, listán kívüli 0), az ág feltöltve; hátravan a PR és a független Opus-kör lezárása. Kapitány: `local_d39e7f7b-df12-46b6-abdc-b6499548d15c`. A 241-es feladat szava: „Indítsd” (a szerkesztő, 2026-12-23).

**Kész (3. gazda):** `HELYET_IGAZOLO` átnevezés; a H7121 nyitott zárójele; `BDB-IRASJEL-MARADEK` ok, számlálóval és méréssel; `nyitott_rafe.tsv`; `nyitott_szorend_atrendez.tsv` (29 ítélet, romlott 0); a hibaokok újramért számai; `naplok/F241_KI23_9_jelentes.md`; `leletek.md`; a gyors kapu első futásának három lelete (E9, E26, E51).

**Hátra (23:55-ös állás)**
1. Gyors kapu a `6b81a0aca` fejen: egyetlen bukás, a várt E56 F1. Az ellenőri javítások után újra kell (VPS, `~/wt-ki23-9-zaras`, `/tmp/ki239/kapu.sh`, napló `/tmp/ki239/gyors.log`, kb. 15 perc).
2. **Opus-kör: ELTÉRÉS: 12 tétel** (`naplok/F241_KI23_9_jelentes.md`, `525a35d9c`); döntés: `DT-F241kibdbd`. Kész: E1 (8 hely két tanúval, a H8611 visszavonva), E3, E4, E5 (a hat sor), E7, E8, E10, E11; az E2 részben: 15 tétel beírva. Lista: `listak/ellenori_kor_javitas.tsv` (36 csere, 34 cella); teszt: `teszt_bdb_egyreteg.py` `EllenoriKor`. A beírás után: utómérés RENDBEN, `ellenoriz.py` 0 SÉRTÉS.
   - **Döntésre vár (kapitány): 17 csere-sor (16 cella) a tiltólistán áll**, ezért nem íródott be, pedig két tanú igazolja: `listak/ellenori_kor_tiltott.tsv` (H0520 sz3, H1980 sz21, H1984 sz24, H2742 sz5, H3092 sz12, H5002 sz4, H5315 sz13, H7307 sz23, H2063 sz19, H6965 sz76, H7655 sz4, H9005 sz36 és sz44). Javaslat: levenni a `DT-F241kibdbd` 1. pontja szerint (két megnevezett tanúval, a `tilto_lekerult.tsv`-be), új lenyomat (csak a két tiltó-mező), beírás. Előbb soronként megnézni, miért voltak tiltva.
   - **Nincs két tanú, ma rosszabb vagy nem igazolt a megjelenítésben:** ssz 12, 15, 19, 21 a szórendlistán; H3486, H3856, H4480 sz9, sz14, sz39, H4709 sz6, H4839, H5384, H6307, H6588, H6631, H9000 sz18. A `DT-F241kibdbd` 2. pontja szerint a gyűjtőág alakjára, név szerint nyitva; az alágens nem találta a Sefaria-tanút, kézzel is nézendő (pl. H5384 „גיד הנשה”). Vélhetően jó a mai alak: H0766, H6449.
   - A `nyitott_szorend_atrendez.tsv` ma 13 tétel; a számláló 13, a `hibaokok.tsv`, a `szamlalo_meresek.tsv` és a mérő TSV még 29-et ír (E51 bukna).
3. A gazdáé utána: E2 és E6 a jelentés szövegében (a „romlott 0” csak a szövegtáblára igaz; három ok nőtt, nem kettő); E9 a H1639 jele; E12: az `elszamolas.py` `tabla()` nem csendes (stderr-jelzést ír); a hibaokok és mérések számai újra, az E51 miatt a HEBER-SORREND mérőfájlja is.
4. **A 13 levett tiltósor végrehajtása** (`DT-F241kibdbe`, `listak/tilto_ket_tanu_nelkul.tsv`): feltételvizsgálat, visszavonás (`beolvaszt.py visszavon`), `elutasitott_cserek.tsv`, utána `lenyomat` az `atemelt_naplok.tsv`-be (csak a tiltólista két mezője változhat); a `test_n_tilto_lekerult` az egytanús zárt listát is ismerje.
5. **Az olvasó által látott szöveg összevetése a gyűjtőággal**, mérce: 0 romlás. Szkriptek: `megjelenites/` (az ellenőré és a gazdáé; munkakönyvtáruk az ellenőr scratchpadje volt, az útvonal átírandó). Hivatkozásokon a javítás előtti mérés: javuló hely 459 angol és 63 magyar, romlónak látszó cella 6 angol és 36 magyar. A magyarból 29-nél a régi alakot tanú cáfolta (`javitotabla_besorolas.tsv`), tehát nem romlás. Tisztázandó: angol H0457/4, H4039/2, H5057/6, H5750/6, H8267/5, H8398/2 (nyers alak, csak a vers a tanú); magyar H0113/6, H0595/2, H2063/15, H3091/7, H5019/2, H7307/10, H8193/4 (nincs hozzá besorolási sor).
6. Draft PR: `gh pr create --draft --base claude/f241-egyadat-gyujto`, cím: „[ELLENŐRZŐ] F241-KI23.9: a BDB-szótár javítórétege a gondozott adatban”; zöld kapu után nem draft, `KÉSZ:` a kapitánynak (PR-szám, fej, nyitott listák, a kapu új hash-e; kell-e második Opus-kör). Merge a kapitányé: sima, nem squash.

**Nyitott listák** (ebben a mappában; KI23.5, a jelzett kivétellel): `nyitott_cserek.tsv` 796, `nyitott_kotesek.tsv` 321, `nyitott_rafe.tsv` 621, `nyitott_szorend_atrendez.tsv` 13, `nyitott_kieg.tsv` 15 (H7121: KI23.7), `m1_hivatkozasok.tsv` „elveszett” 8, `javitotabla_besorolas.tsv` „nyitott” 285 (részben KI23.7). A 29-es lista `indok` oszlopa mellett az olvasó mellékes hivatkozáshibákat is talált: H-tételek 4., 5., 7., 9., 16., 23. sora (pl. „Jer 8:13” helyesen 18:13); ezek is a KI23.5-éi.

**Munkafák, a végén törlendők** (előtte megnézni; mind leválasztott): VPS `~/wt-ki23-9-zaras`, `-gyujto` (ezek a 3. gazdáé), `-proba`, `-atemelt`, `-kapu`, `-meres`, `-m4`, `-mero`; az ág írása a helyi `D:/Claude/Bible-Study/f241-ki23-9-bdb`-ben folyik, a `~/wt-f241-ki23-9-bdb` elavult.

**Tanulság:** a push-őr a VPS-repóba tolt ideiglenes ágat sem engedi; a mentés a saját ágra megy, a VPS onnan veszi át. A `teszt_tervor` index-bukása a VPS-en már nem jön elő.

---

# F241 KI23.9 — átadó a következő gazdának (2026-12-23, 22:50; claude-opus-5-6; történet)

**Állapot: a javító beírás a valódi táblákban áll** (`a59d18489`): 1878 változás, listán kívüli 0, a három adattábla bájtra azonos a próbamásolattal. A gyűjtőág (`80cb0dd9f`), az engedélylista-kapu (`7807b1f12`) és a mérő javítása (`98b8a79bd`) be van hozva, a lenyomat kitöltve (`a8eb96112`), a 11 E27-mutató javítva (`e74983cf2`). **Semmi nincs feltöltve, PR nincs;** a távoli fej 49b52832d. A feltöltés szabad (a szerkesztő: „Maradhatnak”, F241-D92), a szokásos gyors kapu után. A kapitány: local_8cd256ee-49db-4437-bd70-eb2c6249a92d (a VPS-ről a záró üzenet elején írj neki).

- Döntések: `dontesek/uj/f241-ki23-9-bdb.md` (a, b, c). Hasonló, név szerint nyitva hagyható egyedi sorról a gazda dönt ugyanezzel a mércével; KÉRDÉS csak új hibafajtánál vagy adatvesztésnél.
- Beolvasztás: sima merge, nem squash (a `jelolt_eloallit.py` az ág commitjaira hivatkozik). A távoli előzményt nem írjuk át.
- Munkaanyag: `~/.pardes/ki23_9_atado2/` (vak minta lapjai és ítéletei `m4/`, `v98/`; kulcsok; `mero/negy_vegso.log`; `b_j/` próbaszkriptek; `hatra.md`; `fut.sh`). Záró futások naplói: `/tmp/claude-1001/zaro/` (`ossz.txt` a kódokkal).
- Munkafák, a végén törlendők (előtte megnézni): `~/wt-ki23-9-proba`, `-atemelt`, `-kapu`, `-meres`, `-m4`, `-mero`.

## Záró ellenőrzések a behozás utáni fejen (a8eb96112)
| Futás | Eredmény |
|---|---|
| kapu, utómérés | RENDBEN |
| `ellenoriz.py`, `teszt_bont`, `teszt_minoseg` | zöld |
| `teszt_bdb_egyreteg` | 1 bukás: H7121 sz40, hiányzó „(” („felolvastatni vö. Qal 4)”); a javítósor pótolja, a szöveg nyers |
| `folt_kapu` | 2 HIBA: (a) `atemelt.py:60` `KEZI_FAJTAK` „új kódbeli javítószótár”: a neve miatt, fajtalista, nem javítás; (b) hiányzó „Hibajavítás (ok)” jelentéssor |
| minőségőr, `teszt_hu_illeszt`, `teszt_szotari_gerinc`, `teszt_ellenoriz_13`, `teszt_folt_kapu`, `teszt_azonossag_egyseg`, `teszt_beolvaszto` | az átadáskor még futottak: `ossz.txt` |

## Hátra, sorrendben
1. A még futó ellenőrzések eredménye. 2. H7121: igazolt-e a „(” (ha igen, a rendes úton írandó, új listával; ha nem, a teszt egyetlen, szöveghez kötött nyitott tétele, a H1962 mintájára; ez új engedély, a kapitányé). 3. `KEZI_FAJTAK` átnevezése a kapuban (pl. `HELYET_IGAZOLO`); a hash változik, a KI23.4 gazdája erre épít: jelezni. A gyűjtőág új fejét is behozni, ha változott. 4. H8415|5 ok_id-je ma `L12-BETUCSERE`, nem illik; javaslat új okra: `BDB-IRASJEL-MARADEK`. 5. Jelentés: `naplok/F241_KI23_9_jelentes.md`, első tartalmi sora „**Hibajavítás (ok):** N; folt (kézi sor/kivétel): M”, M ≥ 260; `leletek.md` végleges táblázata; SEMA 2.31 és a hibaokok számai újramérve; HEBER-SORREND-MAGYAR-ATRENDEZ 0 → 29 (tételes ítélet kell). 6. A törölt tesztek 12 nyitott tétele (`naplok/F241_KI23_9_torolt_tesztek.md`). 7. SEMA 2.30–2.31: „TÖRLÉS-SZÁNDÉKOS:” (E5). 8. Opus-kör (`fuggetlen-ellenor`, `model: opus`), egyszer; külön kérdései: nyit-e kiskaput az engedélylista; a `hely_ellenorzes` igaz-e; a tiltólistáról levett sorokhoz pontosan egy engedélysor tartozik-e; törölt tesztek lefedettsége; csendes nulla. 9. Gyors kapu (háttérben, kb. 15 perc). Várt bukás csak: E56 F1 és a `teszt_tervor` index-bukása; minden más megállít. 10. Push, draft PR a `claude/f241-egyadat-gyujto` ágra, „[ELLENŐRZŐ]” előtaggal; KÉSZ.

## Kiegészítés (2026-12-23, a kapitány kérésére)
- **A négy feltétel a beíráskor:** kapu 0 bukó sor, tiltólistás találat 0, listán kívüli változás 0 (angol, magyar), `ellenoriz.py` 0 SÉRTÉS; a behozás után az utómérés és az `ellenoriz.py` ismét zöld.
- **További záró eredmények:** `teszt_szotari_gerinc`, `teszt_ellenoriz_13`, `teszt_hu_illeszt` zöld. A `teszt_azonossag_egyseg` 0 mp alatt, kiírás nélkül adott 0-s kódot: NEM számít zöldnek, `python3 -m unittest -v`-vel újra kell futtatni.
- **Futó folyamatok az átadáskor (a mieink, `xargs … zaro/fut.sh`):** minőségőr, `teszt_folt_kapu`, `teszt_beolvaszto`; csak naplót írnak a `/tmp/claude-1001/zaro/` alá. Más folyamat, alágens nem fut.
- **Név szerint nyitott helyek** (mind ebben a mappában): `nyitott_cserek.tsv` (a fő lista), `nyitott_kieg.tsv` (a mérésben talált helyek), `m1_hivatkozasok.tsv` (`elveszett`: 8), `javitotabla_besorolas.tsv` (`nyitott`: 285), `vak/konyvszam_itelet.tsv` (23 „egyik sem”), `nyitott_kotesek.tsv`; a tiltólistáról levett sorok: `listak/tilto_lekerult.tsv`.
- **Opus-kör, külön kérdések:** (1) az engedélylista öt fajtája és a négysoros `EGYTANUS` lista nyit-e általános kiskaput; (2) a 83 engedélysor `hely_ellenorzes` mezője igaz-e; (3) a levett tiltósorokhoz pontosan egy, azonos kulcsú engedélysor tartozik-e; (4) a `nyitott_kieg.tsv` romlásai a D76-ból jönnek-e; (5) a mérő gyorsítása (`eszkozok/azonossag/naplo.py`); (6) a törölt tesztek lefedettsége és a csendes nullák.
- **Parancsok** (a munkafa gyökerében; `export PARDES_TANU_BDB=$HOME/tanu_archivum/pardes_tanu/bdb/api`):
```
python3 eszkozok/beolvaszto/beolvaszt.py utomeres naplok/BEOLVASZTAS/bdb_pr/naplo.tsv
python3 eszkozok/beolvaszto/beolvaszt.py lenyomat naplok/BEOLVASZTAS/bdb_pr/naplo.tsv   # a napló vagy a listák változása után az atemelt_naplok.tsv-be
python3 eszkozok/ellenoriz.py; python3 eszkozok/folt_kapu.py; python3 eszkozok/teszt_bdb_egyreteg.py
python3 eszkozok/minoseg/minoseg.py ellenoriz --lanc bdb_pr
python3 archivum/bdb_egyreteg/jelolt_eloallit.py --repo $PWD
python3 eszkozok/push_elott.py
```
- **Szövegváltozásnál** (pl. H7121) a `veglegesit.py beir` a `49b52832d` tábláit várja, a beírt állapotra már nem fut: a változás a rendes beolvasztón vagy új kiindulással megy, utána `hu_illeszt.py`, `bdb_vers_jelentes.py`, `javitotabla.py --ir`, lenyomat.
- **Amit csak a munka közben tanultunk:** a `naplo.tsv` futásonként más bájtú (időbélyeg), a lenyomat mindig az utolsó naplóból való; a `veglegesit.py` a `~/wt-ki23-9-atemelt` és `~/wt-ki23-9-kapu` munkafát is olvassa; a minőségőr M4-mintája minden adatváltozás után újrasorsolódik; a teljes négy szám futása kb. 41 perc.

## A jelentésbe
- **Vak minta** (friss Opus-ítélők): párba átvitt hivatkozás 60/60, harmadik alak 50/50, könyvnév- és számcsere, alef 45/45, két könyvnév 19/19, „[…]” 59/60, kettőzött könyvnév 12-ből 10 (egyenként ítélve); a két hibás (H8581, H5782) nem íródott be. A 32 megváltozott „[…] ()”: 18 jó, 5 pontatlan helyű, 9 nem igazolt. A 97 cáfolt könyv- és versszám-javítósor: 72 nyers jó, 23 egyik sem, 2 mindkettő, 0 javított jó.
- **Javítótábla:** 1118 sorból 575 benne, 258 visszakerült (713 → 972), 285 nyitott; valódi visszaeső 0. A H8415|5 sora rövidítve. Ma és utána: `lap_ma_es_utana.tsv` (20 369 hely; 146 címkézetlenből mind naplózott, egy csak kódolásban tér el).
- **Négy szám** (`teszt_azonossag.py --negy-szam bdb_pr`, 41 perc): angol 26668/26768, magyar 26131/26197, cikk 874/882, olvasó 37064/38991; NEM tiszta: 49 bizonyított bukás, a többi nem mérhető. Jelöletlen / kétértelmű / nem mérhető héber szám: gyűjtőág 31/238/410 → 29/230/409. Nem létező versre mutató sor: 476 → 328, de 12 új, név szerint: `nyitott_kieg.tsv` és `nyitott_cserek.tsv`. A korábbi mérés az ágon érvénytelen nulla volt (megszűnt függvény).
- **Minőségőr, ismert pirosak:** M4 (a kapitány döntése: a 2114 soros mintát nem ítéljük); M2: `bdb_forras_jelolt` (a `jelolt_eloallit.py` bájtra előállítja; a Sefaria-archívum nincs a gitben, a mappa hash-e a futás kimenetében: a naplóba írandó) és `szotar_hu_javitas`; M5: a régi mérővel 10 431, a #1456-osal kb. 3715 (a generált `bdb_szakasz_hu`-ra nem terjed ki a kivétel). A mintákban 24 fordított héber hely a KI23.5-é (`~/.pardes/ki23_9_atado2/m5_forditott_kezi.tsv`; a két nagy csoport csak mintán nézve: 754-ből 14, 3009-ből 10).
- **Nem ellenőrzött:** a mérő gyorsítása a nagy celláknál (a régi kód nem ért végig); a vak ítélők „szomszédos hiba” megjegyzései (`m4/itelet*.tsv` indok) a KI23.5-nek.
- **Csendes nulla, javítás nélkül:** `eszkozok/elszamolas/elszamolas.py` `tabla()`. A CI és a `push_elott.py` az azonossági mérőt nem hívja.

---

# F241 KI23.9 — átadó a következő gazdának (2026-12-23, 15:10; claude-opus-5-6)

**Állapot:** a BDB javítórétege az adatban van, az első végső beírás kész (`5138a4a60`, `4a140624f`), a két generált tábla utána újraépült (`5fda403e8`). Egy javító beírás van hátra: a próbamásolaton készül, a VALÓDI táblák a kapitány merge-jelzéséig nem írhatók. PR nincs.

## Hol mi van
- Ág `claude/f241-ki23-9-bdb`, munkafa `~/wt-f241-ki23-9-bdb` (VPS). Célág: `claude/f241-egyadat-gyujto` (friss feje a jelzéskor `eefb2e1ae`; a beírás után ezt kell behozni, a maint nem).
- Próbamásolat: `~/wt-ki23-9-proba` (leválasztott, `49b52832d` + a lista). A kapu eszköze: `~/wt-ki23-9-atemelt` (#1456, `b512d53b1`). Mindkettő a miénk, a végén törlendő.
- Kapitány: `local_98f69cea-6ca5-4c7f-bc80-f1c8fb3cd215`. A VPS-ről a SendMessage nem ér át: a KÉRDÉS/ÁLLAPOT/KÉSZ a záró üzenet elején álljon.
- Kapitányi iratok: `~/.pardes/briefek/`: `KI23_9_brief.md`, `EJSZAKAI_KOZOS.md` (4., 11., 14–16.), `ATEMELT_1456_jelentes.md`, `_2.md`, `_3.md`, `ATEMELT_1456_bukok_2.tsv`, `_3.tsv`.
- A javító beírás megbízása: `javito_brief.md` (ugyanitt), a későbbi kapitányi pontokkal együtt lent.

## Döntések (forrás: a szerkesztő, a kapitányon át)
1. 2026-12-23 „igen”: a már élő BDB-javítás marad, ha a csoportja mintája legalább 98%-ban jó. Marad: szórend, kötőjel, mém–pé, átírás, egyéb, csak mássalhangzós egyezés, valódi igehelycsere. Nyers, név szerint nyitva: a rés–dálet-, B78- és hivatkozáscsere, amelyet sem a Sefaria az adott helyen, sem az idézett vers nem igazol; az ellentmondó hely, ahol a vers nem az új alakot igazolja; a vak minták rontott sorai (31 + 4).
2. 2026-12-23 „mehet” (D79): a „[…]” jelek visszakerülnek, két kivétellel: ahol a Sefaria ugyanott folyamatos szöveget mutat, és a 4 ismert hamis jel (H2498, H7139, H5471, H5953); a magyar jel ott is kikerül. Más helyen a jel marad (a gazda korábbi 9 külön kivétele csak Sefaria-idézettel áll).
3. Kapitányi: javítás csak szó szerinti Sefaria- vagy versidézettel; a létező célvers önmagában nem igazolás; harmadik alak csak két tanúval (Sefaria ugyanott + idézett vers); csak törlő csere (szám, könyvnév, szó kiesik) igazolással sem mehet át, nyers marad.
4. Beírási rend: egy lista → próbamásolat → listán kívüli változás 0, szabályok és tesztek nem rosszabbak → valódi tábla azonos sha256-tal.
5. Egy Opus-kör (`fuggetlen-ellenor`, `model: opus`), újraellenőrzés nélkül; a javítást teszt igazolja. Ha hibás adat juthat be, és teszt nem igazolja: a kapitány dönt.
6. A 21 nem `irhato` fájl engedélyezve; további fájl előtt kérdezni kell.
7. A 12 álefes kötés kötőjellel áll (a gazda döntése az 1. pont alapján, a kapitánynak jelezve).

## Mi megy a listába (a futó alágens dolga, `listak/vegso_valtozasok_2.tsv`)
A 277 újraítélt helyből megfordult 21 (`atolvasas.tsv`, `/n` azonosító); harmadik alakok két tanúval; H5307 sz4; a nem létező versre mutató 13 hivatkozás; angol–magyar pár egyezése; a kapu 414 bukó sora (`bukok_3`); jelhelyek (H3594 a „Persian”, H1992 a „(one form)” után); H2450 → 5Móz 16:19 („judges”/„bírák”); a tiltólista bővítése; kieg_*.tsv naplósorok a minőségőrnek. Cél a próbamásolaton: 0 bukó sor, 0 tiltólistás találat.
A gazda hibája, hogy ne ismétlődjön: a rövid alak („Isa”) helyét pozícióval kell megadni, nem szövegkereséssel (`archivum/bdb_egyreteg/valodi_hely.py`).

## Mért számok
- Az első beírás: angol 2045/2045, magyar 567/567, listán kívüli 0. Napló akkor: 50 918 élő csere.
- A versjelentés 162 054 sora megvan; új oszlop `szakasz_sorszam`. A 23 „másik szócikk” példahelyből 23 új a jó (H7235 16, H5945 5, H5204 1, H1167 1).
- Gyakoriságszám az olvasóban: 738-ból 699 a nyers helyén, 39 máshol, mind jó szón.
- Sefaria-szórend a TAHOT ellen: 88 / 21 038 = 0,42% ellentétes.
- Vak minták: `dontes_elokeszites.md`, `vak/`; utólagos 150-ből 4 rontott (B78 3, rés–dálet 1); jelek: szócikk nélküli 50-ből 2 hamis, nem illeszthető 50-ből 3 hamis és 2 nem dönthető.
- Átolvasás: 1202 csere, 1237 hely (`atolvasas.tsv`).
- BDB-KONYVFELOLDAS 201 → 296 az első beírás után; a javító beírás után újramérendő. HEBER-SORREND-MAGYAR-ATRENDEZ 0 → 6, tételes ítélet kell.

## A 15 lelet
Lezárt: 1, 2, 3, 4, 6, 11, 12, 13, 14 (a lekérdezés), 15; 5: a tesztek lent; 7: a KI23.7-é; 8: a rafés helyek név szerint nyitva; 9: nem írható fájl, név szerint a PR-be (`lexikon_hivatkozasok.tsv` `szoveg_en`, a szakasztábla nélküli 9 Strong); 10: rögzített minták a naplóból, a CI-bekötés másik ágé. A végleges táblázat a `leletek.md`-be kerül (ma az induló állapotot mutatja).

## Tesztek az első beírás után
Zöld: egyreteg, hu_illeszt, rovidites, szotari_gerinc (a H0127 várt alakja igazítva), ellenoriz_13, hibaok, gyokerok, angol_javitott, ki16 teszt_adat, forditas_kapuk, f270_b; `ellenoriz.py` 0. Régi bukás (a gyűjtőágon is): szakasz_bemenet f128f; bdb_vers_jelentes 2; general_ellenorzo; f212_cs3; lektor_kerdesek.
Más feladat (tiltott mappa): `teszt_illesztes` 5; `teszt_tervor` (strong-index, `sqlite_epit.py`); `teszt_folt_kapu` 1 és `folt_kapu.py` 3 HIBA (CI-lépés, a gyűjtő-PR előtt kell); `teszt_adatmero`; `teszt_beolvaszto` z3. Nyitott kérdés: `teszt_beolvaszto` q1, q2 („regi 0-szer áll a cellában”): az okát az alágens nézi.
Törölt tesztek (50 eset) és csendes nullák: `naplok/F241_KI23_9_torolt_tesztek.md` (6 átkerült, 12 tárgytalan, 20 pótolva, 12 nyitott; a nyitottak a végső szövegen zárandók).
Nem futott: lapot generáló tesztek, adatbázisos olvasótesztek.

## Hátra, sorrendben
1. Az alágens próbajelentése; hibás tételek rendezése. 2. A kapitány merge-jelzése (#1456) → valódi beírás, hash-egyezés. 3. `git merge origin/claude/f241-egyadat-gyujto`. 4. `hu_illeszt.py --ts`, `bdb_vers_jelentes.py --ts`, SEMA 2.31 számai, hibaokok számai. 5. Tesztek, `ellenoriz.py`. 6. Négy szám: `teszt_azonossag.py --negy-szam bdb_pr` egyben 30 perc alatt sem futott le, üres kimenettel: részekre bontva, vagy leírni, mi mérhető. 7. Minőségőr (`minta --lanc bdb_pr`, vak ítélet más ítélővel; az M5 a #1456-tal). 8. Lenyomat: `beolvaszt.py lenyomat <napló>` → `atemelt_naplok.tsv`. 9. Opus-kör; külön kérdései: a törölt tesztek lefedettsége; nincs-e csendes nulla a megszűnt tábla miatt; a „S a nyerset írja, a vers dönt” helyek. 10. Próbafésülés commit nélkül: gyűjtőág + #1456 + ág. 11. `naplok/F241_KI23_9_jelentes.md` (első sora a mért lelet), `leletek.md`, draft PR a gyűjtőágra („[ELLENŐRZŐ]” előtaggal, az első sor Mérce · Állapot · Következő · Akadály), benne a tiltott mappák listája; KÉSZ.

## A KI23.5-nek átadandó mellékleletek
H0413 „1Sám 15:22” (Jób 15:22); H5704 „Ez 19:14” (Ezsd 9:14); me-257, 339, 386 szomszédos hivatkozásai; H7122 „53” (5 + „3”); H1320 „RS_k” elveszett „k”; H2015 sz6 „יֲמֹרָה”; a harmadik alakok két tanú nélkül (`nyitott_cserek.tsv`).

## Gyors kapu az `acd74edf2` fejen: 4 bukott lépés, ezért az ág NINCS feltöltve
Napló: `gyors_kapu_acd74edf2.log` (ugyanitt; kb. 15 perc, háttérben futtatandó).
1. **E2–E39:** E5: a SEMA 2.30 és 2.31 átírt címsorához „TÖRLÉS-SZÁNDÉKOS:” jelölés kell; E16: a PR címe „[ELLENŐRZŐ]” előtaggal; E27: 11 mutató a megszűnt fájlokra (`NYITOTT_FELADATOK.md:155`, F12, F128, F129, F133, F197, F202 … briefek `olvas` mezője). Az utóbbi fájlok nincsenek az `irhato` körben: kapitányi engedély kell.
2. **F218 mérce hash-őr:** a mérce bemenete (B17, `adat/bdb_forras_javitas.tsv`) hiányzik; a mérce mérőfájl, kapitányi döntés kell, ki igazítja.
3. **teszt_tervor:** a strong-index külön feladat. 4. **teszt_folt_kapu:** a törölt tábla, külön kis feladat.
A `cd18f0280` commit az alágensé: szerinte a szigorított kapu a próbamásolaton zöld; a zárójelentése még nem érkezett meg.

# Az alágens zárójelentése a próbamásolatról, és a gazda ítélete róla (2026-12-23)
A hash-eket, a valódi táblák érintetlenségét, a két bukó szabályt és a tiltólistáról levett sorokat a gazda maga ellenőrizte; a többi szám az alágensé (claude-sonnet-5-6), független ellenőrzés nem volt.

**A PRÓBAMÁSOLAT MAI ÁLLAPOTA NEM ÍRHATÓ BE VÁLTOZATLANUL.** A beírási rend szerint új bukásnál nincs írás, és három új bukás van:
1. **`ellenoriz.py` 47. (12 hely, pl. „Psalm Psa”, „Neh Neh”) és 49. (29 hely, pl. „Psalm Gen 34:1”) szabálya SÉRTÉS;** az első beírás után 0 volt. Ok: a csak törlő csere tilalma miatt a kettőzött könyvnevek visszakerültek. A két szabály ütközik: kapitányi döntés kell.
2. **Minőségőr M1: 50 elveszett, korábban igazolt BDB-hivatkozás** (az összes igazolt 146 023 → 146 430). Név szerint átnézendő; elveszni csak `elveszett_vers` sorral és indokkal lehet.
3. **`teszt_bont` 2 bukás:** 7 hely, ahol a jel a zárójel elé került (H6684, H6681, H6315, H8192, H7442, H7617, H4686), és 9 nyers szakasz, amely eltér a TSV-től.

## Számok
- Tervezett 1642 = tényleges 1642 (szakaszok 827, forditasok 682, bdb_forras_jelolt 133); listán kívüli: angol 0, magyar 0.
- sha256 a próbamásolaton: bdb_szakaszok `0e9d0b0d46ed2628bcf272929223a9f7d59fca04c940a8f53cd207aec9e8cdb4`; forditasok `ed08d909460526f8e91ad59f47c05123082481040b450e5b3a60d037bb60408a`; bdb_forras_jelolt `8642872b4a8c6a1f859e6aae2b19a5f7faf9acf10fbb5056275475a94c6d21c7`; bdb_szakasz_hu `cab20675…`; bdb_vers_jelentes `8f70d8fb…`; naplo.tsv `1f2c32d1…`.
- Kapu (`b512d53b1`, ideiglenes jegyzékkel): 0 bukó sor, 0 tiltólistás találat, 51 197 csere, 47 visszavont.
- Harmadik alak: 59 → 81 csere (69 átolvasás-sor); nyersen 43 naplósor. Saját igazolás híján nyers: 359 azonosító (`sajat_igazolas_nelkul.tsv`; a 207 sorsa is itt). Jelkivétel: 47 angol; magyar törlés 9 bement, 37 nyers.
- Tesztek a próbamásolaton: egyreteg, hu_illeszt, szotari_gerinc, gyokerok, forditas_kapuk, ellenoriz_13, angol_javitott zöld; bdb_vers_jelentes a 2 ismert régi; bont 2 bukás. 50. szabály rendben.
- Minőségőr: M1 HIBA (50); M2 HIBA (7 fájl, kieg_*.tsv hiányzik); M3 OK; M4 nincs vak minta; M5 HIBA 3715.

## A tiltólistáról levett sorok, név szerint (`listak/tilto_lekerult.tsv`)
A H2450-et a kapitány rendelte el („Bír 16:19 → 5Móz 16:19”: a vers az 5Móz-t igazolja). A további 6 az alágens SAJÁT döntése, **jóváhagyásra vár:**
| Strong | Nyelv | Tiltott régi | Tiltott új | Ok |
|---|---|---|---|---|
| H5307 sz4 | angol | יַמִּים בְּלֵב Ezekiel | בְּלֵב יַמִּים Jer | két tanús harmadik alak áll a helyen (ig-044) |
| H6908 sz10 | angol | Neh 106:4, | Psa 106:4, | harmadik alak: Zsolt 106:47 |
| H7843 sz8 | angol | 2Ki 36:10 (twice in verse) = 18:25 | Isa 36:10 (twice in verse) = 18:25 | ma „= 2Kin 18:25” áll; a lista okmezője „saját igazolás nélkül”: ellenőrizendő |
| H5973 | magyar | 2Sám 26:16 | 2Krón 26:16 | harmadik alak |
| H7218 | magyar | כשׂמ(יםׅ, | כשׂמ(ים), | harmadik alak |
| H4920 | magyar | מְשֶׁלֶיָ֫ה(וּׅ | מְשֶׁלֶיָ֫ה(וּ) | harmadik alak |

A lista ma 857 sor.

## A 13 nem létező vers
12 rendezve (H4480 #151, #329, H5307 #38, H5542 #94, H7843 #138, H9000 #327, H9005 #30, H9009 #264–265 a gyűjtőággal azonos; H5650 #111–112 → Ézs 65:13–14; H6908 #117 → Zsolt 106:47; H7797 #29 → Ézs 66:14). Nyitva: H0411 #12, ma „5Móz 93:3” (a gyűjtőágon Zsolt 93:3); az oka nincs megnézve. A H7797 új alakját az újraítélő csak valószínűnek mondta (ig-067): a két tanú ellenőrizendő.

## Döntésre vagy ellenőrzésre vár
- H2450 magyar: „5Móz 16:19”, a „bírák” szó tanú híján kimaradt; az angolban „judges 16:19” áll.
- **22 jel nem mozdult** a kiesés pontos helyére, köztük a kapitány által kért H3594 és H1992: az 50. szabály csak a nyelvnév utáni jelet fogadja el. H0853/3, H1826/2, H1984/6, H1992/4, H3541/8, H3557/2, H3594/2, H3634/2, H3832/2, H4984/2, H5130/2, H5234/3, H5254/2, H5373/2, H5414/2, H5737/4, H5749/2, H6921/3, H7136/2, H7363/4, H8130/2, H8257/2.
- **A magyarban 37 jel marad, ahol az angolban nincs** (a kapu a törlést nem igazolja); ez eltér a D79-től (`nyitott_cserek.tsv`).
- Valószínűleg hamis, de visszakerült jel: H6307 sz3, H7479 sz2, H7507 sz2, H9004 sz5, H7559 sz4.
- `[BDB: …]` idézeten belül 7 magyar hely nyers (Préd 17:10, Ezsd 16:17, 1Kir 29:41, Jer 57:57, 2Kir 33:34, Abd 3:7, Ezsd 16:8): saját szabály; az első kettő és a 4–6. korábban igazolt javítás volt, ellenőrizendő.
- Angol–magyar új eltérés: 35 cella (`listak/par_elteres.tsv`). H1004 sz17: kétszavas TAHOT-tanú („בֵית דָּוִד”).
- `teszt_beolvaszto` q1/q2: nem a mi adatunk; a sece-lánc már javított sorait olvasó régi teszt, a #1456 rögzített mintával zöld.

## A valódi beírás menete (csak a fenti bukások rendezése és a kapitány jelzése után)
A gyűjtőág behozása ELŐTT, mert a `beir` a `49b52832d` tábláit várja; a `~/wt-ki23-9-atemelt` (`b512d53b1`) kell hozzá.
```
cd /home/biblialex/wt-f241-ki23-9-bdb; export PARDES_TANU_BDB=$HOME/tanu_archivum/pardes_tanu/bdb/api
python3 archivum/bdb_egyreteg/veglegesit.py lista
python3 archivum/bdb_egyreteg/veglegesit.py beir --gyoker $PWD
python3 archivum/bdb_egyreteg/veglegesit.py naplo --gyoker $PWD
python3 eszkozok/bdb_jelolt/hu_illeszt.py --ts 2026-12-23
python3 eszkozok/olvaso_szerver/bdb_vers_jelentes.py --ts 2026-12-23
```
Előbb mindig a próbamásolaton (`--gyoker ~/wt-ki23-9-proba`). Segédszkriptek és naplók: `~/.pardes/ki23_9_atado/` (`j/kor.sh`, `j/proba.sh`, `j/meres.sh`, `j/min.sh`).
Futó folyamat nincs. A munkafa az utódé.
