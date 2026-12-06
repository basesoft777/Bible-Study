**Mért lelet:** a 82 adatkártyából **12 ad olyat, ami ma kész, és magyarul sehol nincs** (érték 3: a Károli–Strong párosítás öt nézete, a két magyar szótár, a szó a versben, a motívum, az LXX-fordítói döntések és az ókori megfelelők), 22 részben megkülönböztet, **48 ingyen máshol is megvan vagy belső tábla** (11 nem önálló blokk); a kártya nélküli adatokból **12 új kártya** jön, a két legerősebb a **szövegváltozat** (2 857 Károli-szó áll olyan görög olvasaton, amely a Nestle–Aland 28-ban nincs, az ÚSZ-versek 19,9%-ában) és a **versre érvényes jelentéspont önálló blokkja** (minden szóra H 49,8% / G 47,5%, a ritkáknál 94,4% / 94,9%); a tervezőtábla magyar lefedése több kártyán elavult (a Thayer 6,5% helyett **100%**, 5 426 / 5 426 szócikk), és a görög rövid magyar jelentés (N177) pótlása a mért szövegmérettel **kb. 5 USD**, nem nagy tétel.

# A teljes plusz: a 82 adatkártya és a kártya nélküli adatok felmérése (2026-12-06)

*Proveniencia: scope=a Biblialex blokk-tervezőtábla (artifact `d5408205-…`, `kartyak.json`, version 1795461118-131d, 122 kártya, ebből 82 adatkártya) és a repó minden adattáblája | forras=friss `pardes.db`, a mai main adatából építve (`python eszkozok/sqlite_epit.py --mod teljes`, main @ 602b8afc, 132 tábla, 119 s), a pardes.db-be be nem töltött `konkordancia/*.tsv` közvetlenül (`split('\t')`), `adat/forditasok.tsv`, `adat/datasetek.tsv`, `adat/licencek.tsv`; a mérőszkriptek: `naplok/plusz_adatblokk_2026-12-06/{tabla_profil,blokk_meres,forditas_lefedes,karakter_meres,kartya_mercek}.py` (csak olvasnak), kimenetük ugyanott; webes összevetés: egy alügynök, 30 keresés, 40 lapkérés (33 használható), 2026-12-06 | ts=2026-12-06 | modell=claude-opus-5-5. Fizetős API nem futott; adat, kód és a tervezőtábla nem változott. A [P] jelű számok a ma reggeli plusz-felmérés mérései (`naplok/PLUSZ_FELMERES_HEBER_GOROG_2026-12-06.md`), nem mértem újra őket (a mai adat ugyanaz).*

Kérés (a szerkesztő, 2026-12-06, az indító sessionön át, szó szerint): „ez az összes plusz: vizsgáld meg az összes elérhető adat blokkot” · „az adatblokkok szerintem megvannak egy artifactban” · „de ezzel növekedne az adatblokk lista is?” · „Igen, új sessionben, bővítéssel”. Előzmény: `naplok/PLUSZ_FELMERES_HEBER_GOROG_2026-12-06.md` (T1–T9), `naplok/BDB_KIADVANY_TOBBLET_2026-11-30.md` (#900), a plusz-dokumentum (Claude Doc, rev 13).

---

## 1. Mérce és alap

Kártyánként öt sor, a T1–T9 mércéjével: **(1)** mit kap az olvasó; **(2)** mennyi van belőle, héberül és görögül külön, élő lekérdezéssel (a kártya 2026-11-23-i `hu_pct`-jét nem vettem át); **(3)** megkülönbözteti-e a Biblialexet: megvan-e máshol angolul ingyen, magyarul, kötetben, szoftverben (a webes sor: W1–W18, 3. pont; a két szótáré a plusz-dokumentum 1. pontja, [D]); a mi többletünk **lexikon-mélységű**, ezért a szótári mélységű magyar megfelelő „részben”; **(4)** megjeleníthető-e: licenc (a kártya és az `adat/licencek.tsv`), réteg (ingyenes / előfizetői, ahol a szerkesztő már döntött; máshol „nincs eldöntve”); **(5)** munka, ha nincs kész: session-óra ×1,7, USD ×1,7. Utána **érték 1–3** (mit ad a ma ingyen elérhetőhöz képest; 3 = magyarul sehol, és kész) és **kész** (a ma megjeleníthető rész).

**Alap** [mérés, `blokk_meres.out`]: Károli-vers ÓSZ 23 204, ÚSZ 7 954; a szövegben előforduló Strong H 8 513 (a H9xxx nyelvtani előtagok nélkül), G 5 420. A fordítási költség rátája a Thayer magyar fordításának mért költsége: 112,59 USD a 4,49 millió karakteres angol szövegre = **25,1 USD / millió karakter**; a becslés ennek ×1,7-szerese (`karakter_meres.out`). A metaadat-oszlopos tábláknál (UBS, SDBH, SDGNT) a karakterszám **felső** becslés.

## 2. A fő lelet, csoportosítva

**2.1 A mag, amely ma kész és magyarul sehol nincs (érték 3, 12 kártya + 2 új):**

| Csoport | Kártyák | Szám | Miért egyedi |
|---|---|---|---|
| Károli–Strong párosítás | `vers.par`, `szoveg.par`, `szo.ebben`, `szo.karoli_alakok` (H, G), `kereses.strong`, `kereses.heber` | 598 715 pár; tartalmas héber 95,9%, görög 95,3% (névelő nélkül); pontosság 94,5% / 97,1% [P] | magyarul szavanként csak a Biblia-Felfedező, és annak Strong-lefedése csak az ÚSZ-ben igazolt (W1); héber kifejezésből a Károli szavához sehol |
| A két magyar szótár, versre szabva | `szo.bdb_apparatus`, `szo.magyar_gorog` | BDB 8 099, Thayer 5 426 szócikk magyarul (100%); 124 511 / 43 664 hivatkozás jelentésponthoz kötve [P] | lexikon-mélységű magyar szótár nincs; versre szabott jelentés angolul is csak a Logosban, fizetősen (W16) |
| Saját kutatás | `vers.motivum`, `vers.lxx_dontes`, `t.visszhang_megfelelok` | 9 motívum, 251 előfordulás; 96 LXX-döntés; 284 ókori megfelelő | saját; ma kicsi |
| **Új:** szövegváltozat | `vers.valtozat` | 2 857 Károli-szó TR-olvasaton, 1 580 ÚSZ-vers (19,9%) | magyarul sehol; angolul csak a görög oldalon, a magyar szó nélkül (W9) |
| **Új:** versre érvényes jelentéspont | `vers.jelentespont` | minden szóra H 49,8% / G 47,5%; ritkák 94,4% / 94,9% [P] | l. fent (W16) |

**2.2 Részben megkülönböztet (érték 2, 22 kártya + 6 új):** a Septuaginta szóillesztése (78,6%) és a héber háttér (91,4%), a héber igealak magyarul (122 / 124 kód), a Károli-kereszthivatkozások MEK-kel megerősítve (23 979 sor; a Biblia-Felfedező 2 000 Ft-os Károli-alapú utalójának forrása nem igazolt, W5), a modernizált Károli Strong-vetítéssel, a szótári alakos magyar kereső (66 824 alak), a gyökcsalád és a szókapcsolat (571 936 Strong-pár), a Károli-változatosság (42 799 sor), a tanulmányok és a kapcsolatok; újak: a nyelvtani szavak, a Targum, a Glossa, az egyházatyák, a rabbinikus helyek, a görög igealak magyarul.

**2.3 Ingyen máshol is megvan (érték 1, 48 kártya + 4 új):** a nyers szövegek (Károli, héber, görög, LXX, KJV, BSB, Vulgata), az angol szótárak (BDB és Thayer angolul, TBESH, TBESG, SECE, LSJ, MCGED, tW), a TSK, a tulajdonnevek, az előfordulásszám, és **11 belső tábla**, amely nem önálló blokk (a párosítás szóhelyei, minták, javítótáblák). Ezek a nézet teljességéhez kellenek, nem pluszként.

**2.4 A magyarra fordítás ára, ahol a kártya ma angol** [becslés, ×1,7; `karakter_meres.out`]:

| Kártya | Ma magyarul | Teljes fordítás ×1,7 | Javaslat [értelmezés] |
|---|---|---|---|
| görög rövid jelentés (`szo.szotar@g`, `vers.eredeti`; N177) | 267 / 5 420 (4,9%) | **kb. 5 USD** (a glossza-oszlop 109 935 karakter) | olcsó; a „Rád vár” N177-tétel ára ennyi |
| Nave témanév és alcímke (`vers.nave`) | 27 / 5 322 téma (0,5%) | kb. 25 USD | a témák fül csak így ad magyar többletet |
| SDGNT / SDBH (`szo.sdgnt`, `szo.sdbh`) | 0,1% / 0,2% | legfeljebb 44 / 85 USD | magyarul szemantikai domén nincs (W8); share-alike |
| UBS DNTG / DBH (`szo.ubs_dntg`, `szo.ubs_dbh`, `vers.ubs`) | 0,3% / 0,4% | legfeljebb 118 / 165 USD | share-alike; a két szótár mellett harmadik |
| tW (`szo.tw_h`, `szo.tw_g`) | 27 / 1 Strong | kb. 44 USD | feltételesen kereskedelmi; alacsony érték |
| Targum, Glossa (új) | 0% | kb. 86 / 207 USD | csak kutatói rétegben |
| TBESH, TBESG, LSJ szócikk-szövege | 0% | 131 / 179 / 277 USD | nem javasolt: a BDB és a Thayer lefedi |

**2.5 Négy eltérés a mai állapotban** (a 7. pontban kimenettel):
- a `szo.magyar_gorog` kártya 6,5%-ot mutat; a Thayer **5 426 / 5 426** szócikke magyar (`adat/forditasok.tsv`, 17 282 sor);
- a `vers.lxx_tobblet` kártya szerint „nincs adat”; a `konkordancia/LXX_tobblet_szakaszok.tsv` **106 jelölt sort** tart (83 teljes, 23 részleges Károli-megfeleléssel), csak nincs betöltve;
- az `adat/datasetek.tsv` az `openbible_crossrefs`-et „hiányzik” állapotban tartja, de a `tsk` tábla forrása már az OpenBible szavazatos adata (a scrollmapper-tükör, `votes` oszlop, `adat/licencek.tsv` TSK-sora): **kettős nyilvántartás**, új kártya nem kell;
- a görög szó **igealakja tokenenként nincs a pardes.db-ben** (a `token_eredeti`-nek nincs elemzés-oszlopa); a `konkordancia/Macula_gorog.tsv` 275 520 sora betöltetlen.

## 3. Webes összevetés — megvan-e máshol (W1–W18)

*Proveniencia: scope=18 blokkfajta, angol ingyenes web / magyar / nyomtatott / szoftver | forras=élő keresés és lapolvasás egy webes alügynökkel (30 keresés, 40 lapkérés, ebből 33 használható); „L” = a lap beolvasva, „K” = csak keresési kivonat, „–” = egy-két negatív keresés, nem bizonyított hiány | ts=2026-12-06 | modell=claude-opus-5-5. A magyar nyelvű keresésekre a kereső gyenge volt; nem néztük: a Bibliatársulat webshopját, az Arcanumot, a theWord és az e-Sword magyar moduljait, az abibliamindenkie.hu aloldalait.*

| # | Blokk | Angolul ingyen | Magyarul | Nyomtatva | Szoftverben | A mi lehetséges többletünk |
|---|---|---|---|---|---|---|
| W1 | Károli + Strong szavanként | STEPBible: a HunKar-modul Strong nélkül (L); CrossWire HunKar 2.0, Strong nélkül (L) | **Biblia-Felfedező** (mobilbiblia.hu): Károli Strong-számokkal, Strong-keresés; a lap szerint az újszövetségi szavakhoz kapcsolták, az ÓSZ nem igazolt (L); szeroczei Online Biblia: Strong-kereső, szóhoz kötött jel nélkül (L) | – | Logos, Olive Tree: Károli van, Strong-címkézés nem igazolt (K) | van, de csak az ÚSZ-ben igazolt |
| W2 | Héber/görög–magyar interlineáris | Bible Hub (L) | Biblia-Felfedező: eredeti szó és átírás a magyar mellett (L); az ujszov.hu szavankénti megfelelése ma a szentiras.hu görög szövegére irányít (L) | magyar interlineáris nincs (K) | – | van, de szótári mélységű |
| W3 | Igealak magyarul | Bible Hub, STEPBible (angolul, L) | Biblia-Felfedező: szófaj, eset, szám, nem (L); a címkék nyelve és az ÓSZ-lefedés nem látszott | – | – | van, de szótári mélységű |
| W4 | LXX és héber–görög megfelelés | STEPBible (L) | a Rahlfs-LXX görögül a szentiras.hu-n (L); teljes magyar LXX nincs, a Septuaginta Hungarica részfordításai (K) | – | – | nincs ilyen |
| W5 | Kereszthivatkozások | OpenBible: kb. 340 ezer, CC BY (L) | Biblia-Felfedező: Károli-alapú és Nave-alapú, 2 000 Ft (L; a Károli-alapú forrása nem látszott) | – | – | van |
| W6 | Tárgymutató | OpenBible Topical (L) | a Biblia-Felfedező a Nave-ot utalóként használja (L) | *Bibliai fogalmi szótár* (Kálvin, 1993, K) | – | van, de szótári mélységű |
| W7 | Tulajdonnevek | STEPBible TIPNR (L) | Biblia-Felfedező: a nevek magyar jelentése (L) | Siska Ágota: *Bibliai névtár* (K) | – | van |
| W8 | Szemantikai domén | UBS (CC BY-SA, K) | – | – | Louw–Nida a Logosban (K) | nincs ilyen |
| W9 | Görög szövegváltozat | STEPBible TAGNT: szavanként a kiadások (L) | magyar eszköz, amely a Károli szavánál jelzi, hogy a kritikai szövegben nincs: nincs; a RÚF online az 1Jn 5:7–8-nál sem jelez (L) | kétnyelvű magyar NA-kiadás nincs (K) | – | nincs ilyen |
| W10 | Targum | Sefaria: Onkelos angollal (L) | teljes magyar fordítás nincs (K) | – | – | nincs ilyen |
| W11 | Vulgata | – | **szentiras.hu**: Vulgata Clementina, Nova Vulgata, Káldi 1626 (L) | – | – | van |
| W12 | Glossa Ordinaria | Gloss-e: latinul, versenként, CC BY-NC-ND (L); angolul csak részletek (K) | – | – | – | nincs ilyen |
| W13 | Egyházatyák igehely-indexe | Catena Bible: 300+ atya, 200 000+ utalás, licenc nélkül (L); BiblIndex (K) | – | ACCS, 28 kötet, angolul (K) | ACCS az Olive Tree-ben (K) | nincs ilyen |
| W14 | Rabbinikus igehely-index | Sefaria kapcsolatai (L) | igehely-mutató nincs (K) | – | – | nincs ilyen |
| W15 | Chain Lineage Browser | versláncok kutatói keresője (Blidstein, Inowlocki, Verheyden); saját licenc nincs feltüntetve (L) | – | – | – | nincs ilyen |
| W16 | Versre szabott jelentés | ingyen nincs | – | – | `Logos Bible Sense Lexicon`, fizetős csomagban (K) | nincs ilyen |
| W17 | Nyelvtani szavak külön kezelése | – | – | – | Logos Reader's Edition: gyakoriság szerint rejt, szófaj szerint nem (K) | nincs ilyen |
| W18 | Magyar szóból az eredetihez | – | szeroczei Strong-kereső, Biblia-Felfedező szóelőfordulás-elemző (L) | Maklári Pap Lajos: *Bibliai egyezményes szótár* (1855), Strong nélkül (K) | – | van, de szótári mélységű |

**A fő magyar versenytárs a Biblia-Felfedező** (az alapprogram ingyenes; a szótárak darabonként 5 000 Ft, a kereszthivatkozás 2 000 Ft, a teljes csomag 17 000 Ft; L): a W1, W2, W3, W5 és W18 sorban van megfelelője, mindenütt szótári mélységben. A két szótár versenytárs-térképe a plusz-dokumentum 1. pontjában áll ([D]).

## 4. Kártyánként — az öt sor, érték és kész

*A sorok forrása és generátora: `naplok/plusz_adatblokk_2026-12-06/kartya_mercek.py` (`python kartya_mercek.py > kartya_mercek.md`). A „(belső)” kártya nem önálló olvasói blokk: a nézet egy másik blokkot táplál, vagy minőségmérés forrása.*

### Vers oszlop (41 kártya)

| Kártya | 1. Mit kap az olvasó | 2. Mennyi (héber / görög) | 3. Megkülönböztet? | 4. Megjeleníthető | 5. Munka | Érték | Kész |
|---|---|---|---|---|---|---|---|
| `vers.karoli` | a Károli-fordítás verse | ÓSZ 23 204, ÚSZ 7 954 vers (100%) | nem: ingyen sok helyen (szentiras.hu, W11) | közkincs; ingyenes | 0 (kész) | 1 | 100% |
| `vers.versszamozas` | a vers száma a héber (MT) és az angol (KJV) Bibliában | ÓSZ 23 195 sor; ÚSZ nem kell | részben: a STEPBible TVTMS angolul ad megfeleltetést, Károli–MT-t senki [D] | CC0 + saját; ingyenes | 0 (kész); a 956 igazolt eltérés javítása a próbalap után tervezett (IRANY) | 2 | 100% |
| `vers.lxx_versszam` | a vers helye a Septuagintában | ÓSZ 24 232 sor, 23 204 vers (100%) | részben: angol szoftverben van, magyarul nincs (W4) | CC BY 4.0 + saját; ingyenes | 0 (kész) | 1 | 100% |
| `vers.heber_csempe` | a héber szöveg szavanként, átírással | ÓSZ 23 204 vers (100%); ÚSZ — | nem: ingyen angolul (STEPBible, Bible Hub, W2) | CC BY 4.0; ingyenes | 0 (kész) | 1 | 100% |
| `vers.lxx_csempe` | a Septuaginta görög szövege | ÓSZ 22 821 vers (98,3%) | nem: ingyen (szentiras.hu Rahlfs, W4) | CC BY 4.0; ingyenes | 0 (kész) | 1 | 98% |
| `vers.par` | a Károli szava mellett az eredeti szó és Strong-száma | 598 715 pár; a tartalmas héber szavak 95,9%-a, a görög 95,3%-a (névelő nélkül); pontosság 94,5% / 97,1% [P, F172] | igen: magyarul szavanként csak a Biblia-Felfedező, az is csak ÚSZ-igazolt (W1) | CC BY 4.0 (nyílt adat); ingyenes, teljes | 0 (kész) | 3 | 100% |
| `vers.eredeti` | az eredeti szó, kiejtés, rövid jelentés | H 8 513 Strong: magyar glossza 100%; G 5 420: magyar 267 (4,9%), a többi angol | részben: szavankénti magyar megfelelés a Biblia-Felfedezőben (W2) | CC BY 4.0; ingyenes | a görög rövid jelentés: 109 935 karakter, kb. 3 USD ×1,7 = 5 USD + 1 session-óra ×1,7 (N177) | 2 | H 100%, G 5% |
| `vers.macula_morf` | a héber igealak kódja és a szófaj | ÓSZ 475 911 token (100%) | nem: ingyen angolul (W3) | CC BY 4.0; ingyenes | 0 (kész) | 1 | 100% |
| `vers.macula_gorog` | a héber szó görög (LXX) megfelelője szóhoz illesztve | 373 897 / 475 911 héber szó (78,6%) [P] | részben: angol szoftverben, magyarul nincs (W4) | CC BY 4.0; ingyenes | 0 (kész) | 2 | 79% |
| `vers.lxx_szavak` | a Septuaginta szavai elemzéssel | 616 873 token, 3 885 görög Strong | nem: angolul ingyen (W4) | CC BY 4.0; ingyenes | 0 (kész) | 1 | 100% |
| `vers.bsb` | angol szó szavanként (BSB) | ÓSZ 21 422 vers (92,3%); ÚSZ 0 (szándékos: a görög réteg a Macula) | nem: ingyen (BSB, Bible Hub) | CC0; ingyenes | 0 (kész) | 1 | ÓSZ 92% |
| `vers.kjv` | angol szó szavanként (KJV + Strong) | ÓSZ 23 126 (99,7%), ÚSZ 7 949 (99,9%) | nem: ingyen (BLB, STEPBible) | a Strong-réteg licence tisztázatlan; kereskedelmi kiadásból kizárva | 0; licenc-tisztázás a fizetős kiadás előtt | 1 | 100% |
| `vers.nave` | témák a vershez (Nave) | 156 214 sor; ÓSZ 22 224 (95,8%), ÚSZ 7 921 (99,6%) vers; magyar témanév 27 / 5 322 (0,5%) | részben: angolul ingyen; magyarul tárgymutató nincs, csak fogalmi szótár (W6) | közkincs + saját; ingyenes | a témanevek és alcímkék: 590 408 karakter, kb. 15 USD ×1,7 = 25 USD + 2 session-óra ×1,7 | 2 | magyarul 0,5% |
| `vers.tipnr` | a vers tulajdonnevei | 2 736 név; H 2 826 / G 640 Strong; ÓSZ 12 006 (51,7%), ÚSZ 2 999 (37,7%) vers | nem: magyar névtár nyomtatva van (W7) | CC BY 4.0; ingyenes | a magyar névalak a Károli-párból: 1 session-óra ×1,7 | 1 | 100% (angol névvel) |
| `vers.morf_hu` | a héber igealak magyarul feloldva | 122 / 124 kód; 475 911 héber token; görögül nincs (új kártya: vers.gorog_morf) | részben: a Biblia-Felfedező ad elemzést, a nyelve és az ÓSZ-lefedése nem igazolt (W3) | CC BY 4.0; ingyenes | 0 (kész) | 2 | H 98% |
| `vers.motivum` | a motívum, amelyhez a vers tartozik | 9 motívum, 251 előfordulás; ÓSZ 201, ÚSZ 45 vers | igen: saját kutatás | saját; réteg nincs eldöntve | 0 (kész) | 3 | 100% |
| `vers.tanulmany` | a lexikon tanulmányai erről a versről | 24 tanulmány, 1 660 hivatkozás; ÓSZ 467, ÚSZ 85 vers | igen: saját | saját; réteg nincs eldöntve | 0 (kész) | 2 | 100% |
| `vers.kapcsolat` | igehely-kapcsolatok a motívumon belül | 86 kapcsolat; 36 ÓSZ-, 2 ÚSZ-forrásvers | igen: saját | saját; réteg nincs eldöntve | 0 (kész) | 2 | 100% |
| `vers.lxx_dontes` | hogyan fordította a Septuaginta a kulcsszót, és miért érdekes | 96 döntés, 93 ÓSZ-vers | igen: magyarul sehol (W4) | saját; réteg nincs eldöntve | 0 (kész) | 3 | 100% |
| `vers.lxx_par` | a héber és a görög szó együttes előfordulása a versben | 104 518 sor, de csak 26 héber Strong (a motívumoké); 8 764 vers | nem: szűk, a vers.macula_gorog lefedi | saját + CC BY 4.0 | 0 (kész) | 1 | motívumszavak |
| `vers.lxx_tobblet` | a Septuaginta többlete és számozási eltérése | a kártya szerint „nincs adat”, de a konkordancia/LXX_tobblet_szakaszok.tsv 106 jelölt sort tart (83 teljes, 23 részleges Károli-megfelelés) | részben: angol szoftverben van (W4) | CC BY 4.0 (TVTMS) + saját | 106 sor ellenőrzése és betöltése: 1,5 session-óra ×1,7 = 2,5 | 1 | 0% (jelölt) |
| `vers.tsk` | kereszthivatkozások (TSK, OpenBible-szavazattal) | 432 442 hivatkozás; ÓSZ 21 568 (93,0%), ÚSZ 7 777 (97,8%) vers | nem: ingyen angolul (OpenBible, W5); a magyar versszám a többlet | CC BY 4.0; ingyenes | 0 (kész) | 1 | 100% |
| `vers.kh` | a Károli saját kereszthivatkozásai, a MEK-kiadással megerősítve | 23 979 megerősített sor; ÓSZ 8 927 (38,5%), ÚSZ 4 205 (52,9%) vers | részben: Károli-alapú utaló a Biblia-Felfedezőben (2 000 Ft), forrása nem igazolt; a megerősített változat sehol (W5) | közkincs + CC BY 4.0; ingyenes | 0 (kész) | 2 | 100% |
| `vers.ubs` | az UBS-szótár jelentése erre az előfordulásra | 389 212 hivatkozás, ÓSZ 23 211 vers (100%); magyar szócikk 28 / 7 924 (0,4%) | részben: angolul ingyen (W8); magyarul nincs | CC BY-SA 4.0 (a fordítás is share-alike) | a teljes DBH: legfeljebb 3,86 millió karakter, kb. 97 USD ×1,7 = 165 USD (felső becslés, metaadattal) | 1 | 0,4% |
| `szoveg.karoli` | a fejezet szövegoszlopa: Károli | ÓSZ 23 204, ÚSZ 7 954 vers | nem | közkincs; ingyenes | 0 (kész) | 1 | 100% |
| `szoveg.par` | a szövegoszlopban a párosított szó koppintásra a szó-panelt nyitja | 598 715 pár (l. vers.par) | igen (W1) | CC BY 4.0; ingyenes, teljes | 0 (kész) | 3 | 100% |
| `biblia.modern` | a Károli modernizált helyesírással | 31 158 vers, 585 621 token, Strong-vetítéssel | részben: van modern Károli-revízió, de jogvédett és Strong nélkül | CC BY 4.0; ingyenes | 0 (kész) | 2 | 100% |
| `biblia.tahot` | bibliaválasztó: héber Ószövetség | ÓSZ 23 204 vers | nem | CC BY 4.0; ingyenes | 0 (kész) | 1 | 100% |
| `biblia.tagnt` | bibliaválasztó: görög Újszövetség | ÚSZ 7 957 vers | nem | CC BY 4.0; ingyenes | 0 (kész) | 1 | 100% |
| `biblia.lxx` | bibliaválasztó: Septuaginta | ÓSZ 22 821 vers | nem (W4) | CC BY 4.0; ingyenes | 0 (kész) | 1 | 98% |
| `biblia.kjv` | bibliaválasztó: KJV | ÓSZ 23 126, ÚSZ 7 952 vers | nem | a szöveg közkincs; a Strong-réteg tisztázatlan | 0; licenc-tisztázás a fizetős kiadás előtt | 1 | 100% |
| `t.frazis_pozicio` | (belső) a pár szóhelyei a kiemeléshez | 1 144 551 sor | nem önálló blokk | CC BY 4.0 | 0 | 1 | 100% |
| `t.bdb_jp_sefaria` | (belső) a BDB-hivatkozás Sefaria-azonosítója | 161 244 sor, 8 027 H Strong | nem önálló blokk | közkincs + saját | 0 | 1 | 100% |
| `t.karoli_strong_kivonat` | (belső) a párosítás mintakivonata | 383 sor | nem önálló blokk | saját | 0 | 1 | 100% |
| `t.karoli_variancia` | hányféle Károli-szóval fordítja a szót könyvenként | 42 799 sor | igen: magyarul sehol (W18) | saját | blokk a szó-panelen: 1,5 session-óra ×1,7 = 2,5 | 2 | 100% |
| `t.igehely_tartomany` | (belső) igehely-tartományok feloldása | 1 436 tartomány | nem önálló blokk | saját | 0 | 1 | 100% |
| `t.jeloltek` | a vizsgált és kizárt helyek döntésnaplója | 961 sor; ÓSZ 598, ÚSZ 230 vers | igen: saját (a lexikon 3. szakasza) | saját | 0 (a lexikonban) | 2 | 100% |
| `t.visszhang_megfelelok` | a kulcsszó az ókori fordításokban, magyar magyarázattal | 284 sor; 11 H / 7 G Strong; ÓSZ 74, ÚSZ 18 vers | igen: magyarul sehol (W10) | saját | vers-blokk: 1 session-óra ×1,7 | 3 | 100% |
| `t.visszhang_tanuk` | ókori értelmezők a vershez | 28 sor (Chain Lineage 14, HCF 11, Glossa 2, Sefaria 1); ÓSZ 11, ÚSZ 8 vers | igen: magyarul sehol (W13) | saját (tényadat) | l. az új vers.atyak kártyát | 2 | 100% |
| `t.motivum_kapcsolatok` | motívumközi kapcsolatok | 4 sor | igen: saját | saját | 0 (a lexikonban) | 2 | 100% |
| `t.tematikus_sajat_szo` | (belső) a tematikus hely saját szava | 1 sor | nem önálló blokk | saját | 0 | 1 | 100% |

### Szó-panel, héber (21 kártya)

| Kártya | 1. Mit kap az olvasó | 2. Mennyi (héber / görög) | 3. Megkülönböztet? | 4. Megjeleníthető | 5. Munka | Érték | Kész |
|---|---|---|---|---|---|---|---|
| `szo.szotar` | a Strong-szótár szava magyar glosszával | 8 718 H Strong; magyar glossza a szövegben előforduló 8 513 Strong 100%-ánál | részben: magyar Strong-szócikk a szeroczei keresőben (W18), szótári mélységű | CC BY 4.0 + saját; ingyenes | 0 (kész) | 2 | 100% |
| `szo.elofordulas` | hányszor és hány könyvben fordul elő | H 8 513 Strong, 611 655 token (mindkét nyelv) | nem: ingyen (BLB) | CC BY 4.0; ingyenes | 0 (kész) | 1 | 100% |
| `szo.ebben` | a szó ebben a versben: alak, Károli-szó, glossza | minden párosított előfordulás (598 715 pár) | igen: a Károli szavával együtt sehol (W1, W2) | CC BY 4.0 + CC BY-SA 4.0 + saját; ingyenes | 0 (kész) | 3 | 100% |
| `szo.karoli_alakok` | milyen Károli-szavakkal fordítja, hányszor, mennyire pontosan | H 8 553 Strong párral; pontosság 94,5% [F172] | igen: magyar fordított mutató csak szótári mélységű (W18) | CC BY 4.0; ingyenes, teljes | 0 (kész) | 3 | 100% |
| `szo.bdb_apparatus` | a teljes BDB-szócikk magyarul, a versben érvényes pont kiemelve | 8 099 / 8 099 szócikk magyarul; 8 090 szakaszolt; 124 511 hivatkozás jelentésponthoz kötve, vak mintán 94,0% [P] | igen: magyarul nincs, versre szabva sehol [D, W16] | közkincs + saját; ingyenes: rövid, előfizető: teljes (BDB-modul) | 0 (kész) | 3 | 100% |
| `szo.bdb_angol` | a BDB angol nyers szövege | 8 099 szócikk | nem: ingyen (BLB, Sefaria) [D] | közkincs; ingyenes: rövid, előfizető: teljes | 0 (kész) | 1 | 100% |
| `szo.lxx_bridge` | a héber szó görög megfelelői a Septuagintában | 1 861 héber Strong (a szövegben előfordulók 21,9%-a); token-szinten 78,6% [P] | részben: angol szoftverben (W4) | CC BY 4.0; ingyenes | 0 (kész) | 2 | 100% |
| `szo.ubs_dbh` | az UBS héber szótár teljes szócikke | 7 924 H Strong; magyarul 28 (0,4%) | részben: angolul ingyen (W8) | CC BY-SA 4.0 | kb. 165 USD ×1,7-tel (felső) + 4 session-óra ×1,7 | 1 | 0,4% |
| `szo.sdbh` | szemantikai domén (SDBH) | 8 557 H Strong; magyarul 13 (0,2%) | igen, ha magyarul: ilyen magyarul nincs (W8) | CC BY-SA 4.0 | legfeljebb 1,99 millió karakter, kb. 50 USD ×1,7 = 85 USD (felső) | 1 | 0,2% |
| `szo.sece_h` | a SECE rövid szócikke | 8 674 H Strong; angol | nem: Strong-szintű, ingyen | közkincs; ingyenes | 0 (kész) | 1 | angol |
| `szo.oshl` | TWOT- és BDB-azonosító | 8 673 H Strong; BDB-helyek 2 814 Strongnál | nem: azonosító | CC BY 4.0; ingyenes | 0 (kész) | 1 | 100% |
| `szo.oshl_csalad` | rokon szavak (gyökcsalád) magyar glosszával | 8 673 H Strong az indexben | részben: angolul a BLB-ben; magyarul nincs | CC BY 4.0; ingyenes | 0 (kész) | 2 | 100% |
| `szo.tbesh` | a STEPBible bővített Strong-szócikke | 9 345 bejegyzés; magyar glossza 8 176 (87,5%), a szócikk-szöveg angol | nem: ingyen (STEPBible) | CC BY 4.0; ingyenes | a szócikk-szöveg: kb. 77 USD ×1,7 = 131 USD — nem javasolt (a BDB lefedi) | 1 | glossza 88% |
| `szo.tw_h` | translationWords fogalom-szócikk | 598 szócikk (537 H, 42 G Strong); magyarul 27 Strong | nem: ingyen angolul | CC BY-SA 4.0; feltételesen kereskedelmi | kb. 26 USD ×1,7 = 44 USD | 1 | 5% |
| `szo.nyelvtani` | a nyelvtani szavak szűrése | 126 Strong (61 H, 65 G); a tokenek 45,4%-a héberül (előtagokkal), 46,5%-a görögül | igen: ismert szoftverben szófaj szerinti szűrés nincs (W17) | saját | l. az új vers.nyelvtani kártyát | 2 | 100% |
| `t.strong_parok` | mely szavak állnak gyakran együtt egy versben | 571 936 Strong-pár | részben: Logosban van, magyarul nincs | CC BY 4.0 + saját | szó-panel blokk: 1,5 session-óra ×1,7 = 2,5 | 2 | 100% |
| `t.bdb_aranyminta` | (belső) a BDB-fordítás minőségmintája | 658 sor, 32 H Strong | nem önálló blokk (a pontosság forrása) | saját | 0 | 1 | 100% |
| `t.bdb_forras_javitas` | (belső) a BDB-forrás javított helyei | 47 492 sor, 6 380 H Strong (T2) | részben: eladási érv, magában láthatatlan [D] | saját | 0 | 1 | 100% |
| `t.bdb_karoli` | a BDB idézett alakja és a Károli szava | 62 526 sor, 674 H Strong | igen: magyarul sehol | saját | a szócikkbe: 1 session-óra ×1,7 | 2 | 100% |
| `t.bdb_igehely_javitas` | (belső) a BDB igehely-javításai | 93 sor, 63 H Strong | nem önálló blokk | saját | 0 | 1 | 100% |
| `t.kiejtes_heber_kivetelek` | (belső) a magyaros kiejtés kivétele | 1 sor | l. az új szo.kiejtes kártyát | saját | 0 | 1 | 100% |

### Szó-panel, görög (16 kártya)

| Kártya | 1. Mit kap az olvasó | 2. Mennyi (héber / görög) | 3. Megkülönböztet? | 4. Megjeleníthető | 5. Munka | Érték | Kész |
|---|---|---|---|---|---|---|---|
| `szo.szotar@g` | a Strong-szótár görög szava magyar glosszával | 5 629 G Strong; magyar glossza 267 / 5 420 (4,9%) | részben: a Biblia-Felfedező görög–magyar szótára (5 000 Ft), szótári mélységű [D, W2] | CC BY 4.0 + saját; ingyenes | a glossza-oszlop 109 935 karakter: kb. 3 USD ×1,7 = 5 USD + 1 session-óra ×1,7 (N177) | 2 | 5% |
| `szo.elofordulas@g` | hányszor és hány könyvben fordul elő | G 5 420 Strong | nem | CC BY 4.0; ingyenes | 0 (kész) | 1 | 100% |
| `szo.karoli_alakok@g` | milyen Károli-szavakkal fordítja, mennyire pontosan | G 5 333 Strong párral; pontosság 97,1% [F172] | igen (W18) | CC BY 4.0; ingyenes, teljes | 0 (kész) | 3 | 100% |
| `szo.magyar_gorog` | a teljes Thayer-szócikk magyarul, a versben érvényes pont kiemelve | 5 426 / 5 426 szócikk magyarul (a kártya 6,5%-a elavult); 43 664 ÚSZ-hivatkozás jelentésponthoz kötve, vak mintán 98,0% [P] | igen: lexikon-mélységű magyar görög szótár nincs [D] | közkincs + saját; ingyenes: rövid, előfizető: teljes (Thayer-modul) | 0 (kész) | 3 | 100% |
| `szo.usz` | az ÚSZ-előfordulások versekkel | 130 948 UBS-hivatkozás, ÚSZ 7 941 vers | nem | CC BY 4.0 + CC BY-SA 4.0; ingyenes | 0 (kész) | 1 | 100% |
| `szo.heber_hatter` | melyik héber szót fordítja a görög szó a Septuagintában | 1 565 görög Strong a hídban; az ÚSZ-szavak 91,4%-a [P] | részben: angol szoftverben (W4) | CC BY 4.0; ingyenes | 0 (kész) | 2 | 100% |
| `szo.sdgnt` | szemantikai domén (SDGNT) | 5 312 G Strong; magyarul 7 (0,1%) | igen, ha magyarul (W8) | CC BY-SA 4.0 | legfeljebb 1,03 millió karakter, kb. 26 USD ×1,7 = 44 USD (felső) | 1 | 0,1% |
| `szo.ubs_dntg` | az UBS görög szótár szócikke | 5 312 G Strong; magyarul 18 (0,3%) | részben: angolul ingyen (W8) | CC BY-SA 4.0 | kb. 69 USD ×1,7 = 118 USD (felső) | 1 | 0,3% |
| `szo.tbesg` | a STEPBible rövid görög szótára | 10 847 bejegyzés; magyar glossza 267 Strong | nem: ingyen (STEPBible) | CC BY 4.0; ingyenes | a szócikk-szöveg kb. 105 USD ×1,7 = 179 USD — nem javasolt (a Thayer lefedi) | 1 | 5% |
| `szo.thayer` | a Thayer angol szövege | 5 426 szócikk | nem: ingyen (BLB, StudyLight) [D] | közkincs; ingyenes: rövid, előfizető: teljes | 0 (kész) | 1 | 100% |
| `szo.lsj` | az LSJ klasszikus görög szótár | 5 522 G Strong; magyarul 2 | nem: ingyen (Perseus, Logeion) | CC BY-SA 4.0 | kb. 163 USD ×1,7 = 277 USD — nem javasolt | 1 | angol |
| `szo.mcged` | Mounce rövid szótára | 5 303 G Strong; angol | nem | © Mounce: csak nem kereskedelmi; a fizetős kiadásból kizárva | 0 | 1 | angol |
| `szo.sece_g` | a SECE rövid szócikke | 5 523 G Strong; angol | nem | közkincs; ingyenes | 0 (kész) | 1 | angol |
| `szo.tw_g` | translationWords fogalom-szócikk | 42 G Strong; magyarul 1 | nem | CC BY-SA 4.0; feltételesen kereskedelmi | l. szo.tw_h | 1 | 2% |
| `t.thayer_aranyminta` | (belső) a Thayer minőségmintája | 800 sor, 517 G Strong | nem önálló blokk | saját | 0 | 1 | 100% |
| `t.lexikon_hivatkozasok` | (belső) a lexikon szótári hivatkozásai | 68 sor; 16 H, 20 G Strong | nem önálló blokk (a lexikon 4. szakasza) | saját | 0 | 1 | 100% |

### Keresés (4 kártya)

| Kártya | 1. Mit kap az olvasó | 2. Mennyi (héber / görög) | 3. Megkülönböztet? | 4. Megjeleníthető | 5. Munka | Érték | Kész |
|---|---|---|---|---|---|---|---|
| `kereses.strong` | keresés Strong-számra: a versek a Károli szavával | H 8 553, G 5 333 Strong párral; 598 715 pár | részben: Strong-keresés a szeroczei és a Biblia-Felfedező oldalán, a Károli-szó kiemelése nélkül (W18) | CC BY 4.0; ingyenes | 0 (kész) | 3 | 100% |
| `kereses.szo` | keresés magyar szóra, szótári alakkal (ragozott alakok együtt) | 66 824 szótári alak, 72 766 keresőkulcs | részben: szóalak-keresés több helyen, szótári alakkal nem láttuk | saját + közkincs; ingyenes | 0 (kész) | 2 | 100% |
| `kereses.frazis` | keresés magyar kifejezésre | 1 210 763 Károli-token | nem: ingyen (szentiras.hu) | közkincs; ingyenes | 0 (kész) | 1 | 100% |
| `kereses.heber` | keresés héber kifejezésre: a versek a Károli szavával | ÓSZ 475 911 héber szó; a tartalmas szavak 95,9%-a Károli-párral | igen: magyarul sehol (W1, W18) | CC BY 4.0; ingyenes | 0 (kész) | 3 | 100% |

### Új kártyák (javaslat) (12 kártya)

| Kártya | 1. Mit kap az olvasó | 2. Mennyi (héber / görög) | 3. Megkülönböztet? | 4. Megjeleníthető | 5. Munka | Érték | Kész |
|---|---|---|---|---|---|---|---|
| `vers.valtozat` | hol áll a Károli szava olyan görög olvasaton, amely a kritikai szövegben (NA28) nincs, és fordítva | 2 857 Károli-szó 1 580 ÚSZ-versben (19,9%) TR-olvasaton; 3 834 csak TR-beli és 4 202 csak NA28-beli görög szó; 11 777 változatsor (4 736 vers), 6 934 SBLGNT-jegyzet | igen: magyarul sehol; angolul csak a görög oldalon, a magyar szó nélkül (W9) | CC BY 4.0; réteg eldöntendő | kb. 3 session-óra ×1,7 = 5 | 3 | adat kész |
| `vers.jelentespont` | a szó jelentése ebben a versben, a forrás jelölésével (a szótár idézi / egy jelentése van / közelítő) | pontos vagy egyjelentésű: H 49,8%, G 47,5% minden szóra; a ritka (< 50) szavaknál 94,4% / 94,9%; vak minta 94,0% / 98,0% [P] | igen: versre szabott jelentés csak a `Logos Bible Sense Lexicon`ban, angolul, fizetősen (W16) | közkincs + saját; réteg eldöntendő | kb. 3 session-óra ×1,7 = 5 (az adat kész) | 3 | H 50%, G 48% |
| `vers.nyelvtani` | a nyelvtani szavak szerepe (névelő, tárgyjelölő, kötőszó) a versben, a szótári pont helyett | 126 Strong; a tokenek 45,4%-a héberül (az előtagokkal), 46,5%-a görögül; a funkciószó-lista: H 46 506, G 63 999 token [P] | igen: ismert szoftverben szófaj szerinti kezelés nincs (W17) | saját; ingyenes | kb. 1,5 session-óra ×1,7 = 2,5; 0 USD | 2 | adat kész |
| `vers.targum` | a vers arám fordítása (Onkelos, Jonatán) | Onkelos 5 846, Jonatán 9 296 vers; ÓSZ 15 046 (64,8%) | részben: Sefaria ingyen, angollal; magyarul nincs (W10) | közkincs; ingyenes | betöltés + blokk: 1,5 session-óra ×1,7 = 2,5; magyar fordítás 2,03 millió karakter, kb. 51 USD ×1,7 = 86 USD | 2 | arámul 65% |
| `vers.vulgata` | a vers latinul (Vulgata Clementina) | ÓSZ 22 219 (95,8%), ÚSZ 7 946 (99,9%) vers | nem: a szentiras.hu-n ingyen, a Káldi-fordítással együtt (W11) | közkincs; ingyenes | betöltés + blokk: 1 session-óra ×1,7 = 1,7 | 1 | 98% |
| `vers.glossa` | a középkori Glossa Ordinaria jegyzete a vershez | 12 968 jegyzet, 4,85 millió karakter; ÓSZ 7 463 (32,2%), ÚSZ 5 006 (62,9%) vers | részben: latinul ingyen (Gloss-e, nem kereskedelmi licenccel); fordítás sehol (W12) | közkincs; ingyenes | betöltés + blokk: 1 session-óra ×1,7 = 1,7; magyar fordítás kb. 121 USD ×1,7 = 207 USD | 2 | latinul 32% / 63% |
| `vers.atyak` | mely egyházatyák magyarázzák a verset (szerző, mű, év, hivatkozás) | 97 572 hivatkozás, 311 szerző, 21 790 mű; ÓSZ 12 015 (51,8%), ÚSZ 7 799 (98,1%) kezdővers | részben: angolul a Catena Bible (licenc nélkül) és a BiblIndex; magyarul nincs (W13) | közkincs-dedikáció (az index); a szöveg nem kerül át | betöltés + blokk + 311 magyar névalak: 3 session-óra ×1,7 = 5 | 2 | index kész |
| `vers.rabbinikus` | a vers rabbinikus helyei (Talmud, Midrás, Misna) | ma 5 259 sor, csak 445 ÓSZ-vers (1,9%): a motívumversekre szűkítve | részben: a Sefaria ingyen, angolul; magyarul nincs (W14) | CC BY; ingyenes | a teljes futás (N-F191a) + blokk: 2,5 session-óra ×1,7 = 4 | 2 | 1,9% |
| `vers.verslancok` | egyházatyai versláncok: mely verseket idézi együtt egy szerző | 14 sor (a lexikon-cikkekhez lekérdezve); helyi tábla nincs | igen: kutatói eszköz, magyarul nincs (W15) | licenc nincs megadva: csak tényadat | nem mérhető: a teljes behúzás engedély nélkül nem lehet | 1 | — |
| `szo.rokon_nyelvek` | a héber szó arab, szír és etióp rokona a BDB szerint | 4 012 szóalak, 1 471 H Strong (arab 2 052, szír 1 425, etióp 535) | részben: az angol BDB-ben ott van, a magyar BDB-ből kiesett (L8) | közkincs; a BDB-modul része | a BDB-maradék Sefaria-pilotjában (L8): 1 session-óra ×1,7 | 1 | adat kész |
| `vers.gorog_morf` | a görög szó igealakja és szófaja magyarul feloldva | 275 520 token két kiadásban (N1904, SBLGNT), ÚSZ 7 940 vers (99,8%); a magyar kulcs hiányzik | részben: a Biblia-Felfedező ad elemzést (W3) | CC BY 4.0; ingyenes | betöltés + magyar kódkulcs: 3 session-óra ×1,7 = 5 | 2 | kód 100%, magyar 0% |
| `szo.kiejtes` | a szó magyaros kiejtése | szabály: 24 görög + 20 héber jelölt szabály, 33 kivétel; minden szóra gépi | részben: angol átírás mindenütt, magyaros sehol | saját; ingyenes | a szó-panelre: 1 session-óra ×1,7 | 1 | szabály kész |

Érték szerint (82): 3 = 12, 2 = 22, 1 = 48; ebből belső tábla (nem önálló blokk): 11
Az új kártyák (12): 3 = 2, 2 = 6, 1 = 4

Rangsor (érték 3): `vers.par`, `vers.motivum`, `vers.lxx_dontes`, `szoveg.par`, `t.visszhang_megfelelok`, `szo.ebben`, `szo.karoli_alakok`, `szo.bdb_apparatus`, `szo.karoli_alakok@g`, `szo.magyar_gorog`, `kereses.strong`, `kereses.heber`, `vers.valtozat`, `vers.jelentespont`

## 5. Bővítés — melyik adatnak nincs kártyája

*Proveniencia: scope=a kártyák `tablak` mezőjének uniója (81 tábla) a friss pardes.db 132 táblájával, az `adat/datasetek.tsv` 43 datasetjével és a `konkordancia/*.tsv` 136 fájljával összevetve | forras=`tabla_profil.tsv`, `kartyak.json` (version 1795461118-131d) | ts=2026-12-06.*

**5.1 A pardes.db-ben van, kártyán nincs: 51 tábla.** Mind belső vagy a lexikon-oszlopé, olvasói adatblokk egyik sem; egy sor indokkal:

| Csoport | Táblák | Miért nem kártya |
|---|---|---|
| Folyamat, kapu, keret | `auditok`, `dontes_hatas`, `elutasitasi_okok`, `funkcio_kapcsolok`, `generalt_nezetek`, `heti_keret`, `heti_keret_meres`, `heti_terv`, `ismert_helyi_bukasok`, `jegyzet_leltar_kivetelek`, `kapu_modok`, `keret_munkamappa`, `keret_sulyok`, `lap_atnezesek`, `lap_befagyasztas`, `lap_javitasok`, `lap_kuszob`, `lapgen_bemenetek`, `lapgen_ismert_bukasok`, `lapgen_sablonok`, `normalizalas_jelentes`, `otlettar`, `res_forras`, `szamkiosztas_naplo`, `terv_bemenetek`, `terv_lepesek`, `visszaeses_elfogadas` | a munkafolyamat táblái, nem olvasói adat |
| Metaadat | `datasetek`, `licencek`, `tabla_licenc`, `meta`, `konyv`, `olvasoi_nevtabla`, `szotar_szerepek`, `terminologia`, `tiltott_fordulatok`, `nyilt_kodkonyv` | a nézetet feliratozzák (forrásnév, licenc, könyvnév), nem blokkok |
| A lexikon-oszlopé | `tanulmany_szoveg`, `tematikus_temak`, `vitatott_forrasok`, `kozel_keleti_hatar`, `kiadasok`, `olvasoi_indoklasok` | a lexikonlap fejezeteit táplálják (a 40 kimaradt kártya) |
| Javítótábla | `szotar_hu_javitas` (1 095 sor), `lxx_strong_javitas` (35) | a szócikk, ill. a párosítás javítását adják, magukban nem látszanak (T2) |
| A szócikk része | `thayer_sigla` (255 rövidítés feloldása) | a `szo.magyar_gorog` kártyába tartozik; javaslat: a kártya `tablak` mezőjébe |
| Kiejtés | `kiejtes_szabalyok`, `kiejtes_kivetelek`, `kiejtes_heber_jeloltszabalyok` | **új kártya:** `szo.kiejtes` |
| Angol réteg | `nyilt_angol` (1 207 sor) | a saját magyar próza angol változata az /en rétegnek; a motívum-kártyák angol oldala, nem új blokk |
| Üres | `kulcsszavak` (0 sor) | nincs adat |

**5.2 Csak a `konkordancia/`-ban van (a pardes.db-be nincs betöltve), kártya nincs:** `TAGNT_valtozatok`, `SBLGNT_apparatus`, `Targum_PD`, `Vulgata_Clementina`, `Glossa_Ordinaria`, `Tanu_atyak_index`, `Tanu_atyak_mu`, `Tanu_rabbinikus_index`, `BDB_rokon_irasok`, `Macula_gorog`, `LXX_tobblet_szakaszok` → **mind új kártya**, ill. a `vers.lxx_tobblet` javítása (6. pont). Belső vagy már beolvasztott, nem kártya: `Karoli_KH_MEK`, `Karoli_KH_javitott` (a `kh` táblába szűrve), `KJV_Strongs_*`, `KJV_teljes_szoveg` (a `kjv`, `szoveg_kjv` táblában), `BDB_strong_alias*`, `BDB_strong_potlas`, `BDB_aram_potlas`, `BDB_etimologia_kezi_hatarok`, `Karoli_versmegfeleltetes*`, `LXX_versificacios_terkep`, `Verzifikacios_elteres_tabla`, `Konyv_normalizalo_tabla`, `Angol_konyvnev_STEPBible_tabla`, `Karoli_kereszthivatkozasok_gyanus`, `Karoli_adatminosegi_anomaliak`, `Karoli_ures_helyorzo_sorok`, `Nem_parszolhato_terkep_ertekek`, `Betu_utotag_kizarva`, `TAHOT_kivonat_nyitott_esetek`, `SDBH_SDGNT_anomaliak`, `UBS_*_anomaliak`; az `ASV_Strongs_*` nem használható (`CLAUDE.md`). A `SDBH_SDGNT_domenfa` (a domének fája) a `szo.sdbh` és `szo.sdgnt` kártyát gazdagíthatja, önálló blokk nem.

**5.3 Datasetként nyilvántartva, helyi fájl nélkül:** `openbible_crossrefs` (`hianyzik`) — a `tsk` tábla forrása már az OpenBible szavazatos adata (5.4); `Chain_Lineage_Browser` (`korlatos`, licenc nélkül) — új kártya `vers.verslancok`, tényadat-szinten.

**5.4 A `tsk` és az OpenBible** [mérés + forrásolvasás]: a `tsk` tábla 432 442 sora `votes` oszloppal jön, a licenc-sor szerint a scrollmapper `cross_references` tükréből, amely az OpenBible.info táblája (a lap szerint kb. 340 ezer hivatkozás, „főként a TSK-ból”, W5). A sorszám-különbség oka nem mért (feltehetően a tartomány-hivatkozások szétbontása). Az `openbible_crossrefs` „hiányzik” sora ezért kettős nyilvántartás; az eltérés javítása adatfájl-írás, nem ennek a felmérésnek a dolga (7. pont).

## 6. Új kártyák — javaslat (12)

A teljes mezősor (ugyanazok a mezők, mint a 122 kártyán): `naplok/plusz_adatblokk_2026-12-06/uj_kartyak.json`. **Felvéve (2026-12-06, D1, a szerkesztő: „Igen, így”):** 11 kártya a tervezőtáblába (version 1796577405-2eaa, 133 kártya; a D2 után 1796577498-70d7), a `vers.verslancok` nélkül; a Targum, Vulgata, Glossa, egyházatyák és rabbinikus helyek kártyája a `lexikon` oszlopba (a lexikonlap rétege); mind `nem_bekotott` típussal; a három nem magyar szövegű kártya `hu_allapot` értéke a D2 óta `eredeti` („eredeti nyelven, jelölve”; a D1-ben átmenetileg `angol` volt). Vele az E1 számai (8 régi kártya) és a `vers.lxx_tobblet` állapota (106 jelölt sor, új kérdés). Az öt mérce-sor a 4. pont „Új kártyák” táblájában áll.

| # | Kártya | Oszlop | Cím | Érték | Kész | Munka (×1,7) |
|---|---|---|---|---|---|---|
| 1 | `vers.valtozat` | vers | Szövegváltozat: a Károli szava és a kritikai szöveg | 3 | adat kész | 5 session-óra |
| 2 | `vers.jelentespont` | vers | A szó jelentése ebben a versben (BDB, Thayer), forrásjelöléssel | 3 | H 50%, G 48% minden szóra | 5 session-óra |
| 3 | `vers.nyelvtani` | vers | Nyelvtani szavak a versben | 2 | adat kész | 2,5 session-óra |
| 4 | `vers.targum` | vers | Targum (Onkelos, Jonatán) | 2 | arámul 65% | 2,5 session-óra (+ 86 USD magyarul) |
| 5 | `vers.vulgata` | vers | Vulgata (Clementina) | 1 | 98% | 1,7 session-óra |
| 6 | `vers.glossa` | vers | Glossa Ordinaria | 2 | latinul 32% / 63% | 1,7 session-óra (+ 207 USD magyarul) |
| 7 | `vers.atyak` | vers | Egyházatyák, akik a verset magyarázzák | 2 | index kész | 5 session-óra |
| 8 | `vers.rabbinikus` | vers | Rabbinikus helyek | 2 | 1,9% (szűkítve) | 4 session-óra |
| 9 | `vers.verslancok` | vers | Egyházatyai versláncok (Chain Lineage) | 1 | — | nem mérhető: engedély kell |
| 10 | `szo.rokon_nyelvek` | szo_h | Rokon nyelvek szavai (BDB) | 1 | adat kész | 1,7 session-óra (a BDB-maradékban) |
| 11 | `vers.gorog_morf` | vers | Görög igealak és szófaj magyarul | 2 | kód 100%, magyar 0% | 5 session-óra |
| 12 | `szo.kiejtes` | szo_h | Magyaros kiejtés | 1 | szabály kész | 1,7 session-óra |

A 12 új kártya együtt kb. **36 session-óra ×1,7-tel** (a 9. nélkül), fizetős fordítás nélkül; a két 3-as értékű kb. 10 session-óra. Mellé két kártya-javítás: a `vers.lxx_tobblet` adata (106 jelölt sor, 2,5 session-óra) és a `szo.magyar_gorog` `tablak` mezője (+`thayer_sigla`).

## 7. Talált eltérések — kimenet

| # | Eltérés | Kimenet |
|---|---|---|
| E1 | A tervezőtábla `hu_pct`-je elavult: `szo.magyar_gorog` 6,5% → **100%** (5 426 / 5 426); `vers.nave` 23 / 4 649 → 27 / 5 322 téma; `szo.sdbh` 10 → 13, `szo.sdgnt` 5 → 7 Strong; `vers.eredeti` 0% (angol TAHOT-glossza), holott a héber rövid magyar jelentés 8 513 / 8 513 | a szerkesztőre vár: a táblát csak jóváhagyással írom, az új kártyákkal együtt frissíthető |
| E2 | `vers.lxx_tobblet`: „nincs adat”, de 106 jelölt sor van (`konkordancia/LXX_tobblet_szakaszok.tsv`, `KUTATASI_JELOLT`) | a szerkesztőre vár: a kártya szövege és a kérdése („maradjon-e”) e nélkül született |
| E3 | `adat/datasetek.tsv` `openbible_crossrefs` = `hianyzik`, miközben a `tsk` az OpenBible-adat | a szerkesztőre vár (az integrátor döntheti): adatfájl-javítás, ennek a felmérésnek nem dolga írni |
| E4 | a görög igealak tokenenként nincs a pardes.db-ben; a `Macula_gorog.tsv` betöltetlen | új kártya (`vers.gorog_morf`); a betöltés a javaslat munkája |
| E5 | `vers.bsb` ÚSZ 0 vers | elvetve: szándékos, a `datasetek.tsv` szerint „ÚSZ szándékosan nincs (a görög réteg forrása a Macula, #87)” |

## 8. Amit nem mértem

- A párosított Károli-szavak **pontosságát** nem mértem újra (F172: 94,50% / 97,07%); a szövegváltozat-illesztés (2 857 szó) a párosításon múlik, vak mintája nincs.
- Az egyházatyák indexét **kezdőversre** számoltam; a tartományok szétbontása több verset adna (az 51,8% alsó becslés).
- A Biblia-Felfedező ÓSZ-oldali Strong-lefedését és a Károli-alapú kereszthivatkozása forrását a webes összevetés nem látta (üres aloldalak).
- A `tsk` 432 442 és az OpenBible kb. 340 ezer sora közti különbség okát nem mértem.
- A rétegek (ingyenes / előfizetői) az új kártyáknál nincsenek eldöntve: ez a szerkesztő döntése.

## 9. Kérdések a szerkesztőnek

1. **Bekerüljön-e a 12 új kártya a tervezőtáblába** (és vele az E1 elavult számainak frissítése, a `vers.lxx_tobblet` javítása)? A jóváhagyásig a tábla nem változik.
2. A két 3-as értékű új blokk (szövegváltozat, versre érvényes jelentéspont) **ingyenes vagy előfizetői** réteg legyen? (A kártyák `kerdes` mezőjében is.)
3. A görög rövid magyar jelentés (N177, „Rád vár”): a mért szövegméret alapján **kb. 5 USD ×1,7-tel**, a döntés a tiéd.

## 10. Hatás az olvasóterv kártya-lefedésére (`naplok/F268_OLVASO_TERV.md` 2.8–2.10, a #1056 ágán, `claude/f268-utak-kinalat-e121e8`)

*Az integrátor kérésére (2026-12-06). A sorszám a terv fájljának sora azon az ágon.*

**A tábla bővül:** 122 → 134 kártya (adatkártya 82 → 94); a 12 új kártya a terv egyik listáján sincs. Útonként [értelmezés]: a 6. útra (vers szavanként) `vers.valtozat`, `vers.jelentespont`, `vers.nyelvtani`, `vers.gorog_morf`; a 2. útra (szó) `szo.rokon_nyelvek`, `szo.kiejtes`; a hatástörténeti hat (`vers.targum`, `vers.vulgata`, `vers.glossa`, `vers.atyak`, `vers.rabbinikus`, `vers.verslancok`) egyik út kérdésére sem felel közvetlenül, a terv logikája szerint a lexikonlap 9. szakaszáé vagy kutatói rétegé — ez a szerkesztő döntése.

**A „nem kell” lista (2.9), ahol a felmérés mást mér:**
| Sor | Kártya | A terv indoka | A felmérés |
|---|---|---|---|
| 189 | `vers.lxx_tobblet` | „ma nincs adata” | **hamis alap:** 106 jelölt sor van (`konkordancia/LXX_tobblet_szakaszok.tsv`), csak betöltetlen (E2) |
| 195 | `szo.nyelvtani` | nem blokk, szűrő | új vers-blokk javaslat (`vers.nyelvtani`, érték 2): a tokenek 45,4% / 46,5%-a |
| 208 | `t.visszhang_megfelelok` | a lexikonlap 9. szakaszáé | érték 3 (magyarul sehol); vers-blokként is javasolt, 1,7 session-óra |
| 209 | `t.visszhang_tanuk` | a lexikonlap 9. szakaszáé | az új `vers.atyak` (97 572 hivatkozás) veszi át, a 28 sor marad a lapé |
| 197 | `t.strong_parok` | olvasói kérdés nincs rá | érték 2 (571 936 pár; Logosban van, magyarul nincs) — a terv indoka erős, a különbség súlyozás |
| 202, 205 | `t.karoli_variancia`, `t.bdb_karoli` | a `szo.karoli_alakok` fedi | érték 2-nek mértem; a terv „fedi” indokát nem cáfolja a mérés, a különbség súlyozás |

A többi 2.9-sor (KJV, LXX-par, SECE, OSHL, tW, MCGED, a belső `t.*` táblák) a felmérés szerint is 1-es értékű vagy belső: nem érinti.

**A szerkesztői kérdések (2.10):** sor 255 `vers.bsb` — a felmérés szerint érték 1 (ÚSZ szándékosan nincs), a „nem kell” javaslatot erősíti; sor 256 `vers.nave` — magyarul 0,5%, a témanevek és alcímkék fordítása kb. 25 USD ×1,7: ezzel a döntés bemenete változik.

**A „kell” lista (2.8) elavult magyar-lefedése** (a döntést nem változtatja, a számot igen): sor 143 `szo.magyar_gorog` „angol (6,5%)” → **magyarul 100%** (5 426 / 5 426); sor 160 `vers.eredeti` „angol (0%)” → héberül 100% (8 513), görögül 4,9%; sor 134 `szo.bdb_apparatus` 99,9% → 100% (8 099); sor 148 `szo.szotar@g` 4,8% → 4,9%; sor 149 `szo.tbesg` 2,5% (a 10 847 bejegyzésre; Strongra 4,9%); sor 145 `szo.sdbh` 0,1% → 0,2%. A 2.8 számlálója (56 kell / 64 nem kell / 2 kérdés) a 12 új kártyával és a fenti hat 2.9-sor felülvizsgálatával változhat.
