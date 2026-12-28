# F241 KI23.9 — a BDB-szótár javítórétegének beolvasztása: jelentés

**Hibajavítás (ok):** 0; folt (kézi sor/kivétel): 260

**Mért lelet:** 51 580 élő BDB-csere áll a gondozott adatban (51 611-ból 31 visszavonva), 0 bukó sorral; az olvasó által látott szövegben a gyűjtőághoz képest 0 romlott hely (73 242 cella), 467 angol és 65 magyar hivatkozás javult; hibaok nem zárult le, két ok száma nőtt (BDB-KONYVFELOLDAS 201 → 274, BDB-HIVATKOZAS-STRONG-NINCS 7183 → 7271), mert a tanúval nem igazolt hivatkozásjavítások a D76 szerint nyersre kerültek vissza.

*Gazda: claude-opus-5-6 (harmadik gazda); kódolás: Sonnet alágens. Célág: `claude/f241-egyadat-gyujto` (behozott fej: `80cb0dd9f`). Döntések: D76, D79, D92; `dontesek/uj/f241-ki23-9-bdb.md` (a, b, c). Folt: a javítótáblába a D76 miatt visszatett, név szerint álló sorok; 1118 sorból 572 az adatban áll, 260 visszakerült, 286 nyitott (`javitotabla_besorolas.tsv`).*

## 1. A beírás

| Mérce | Eredmény |
|---|---|
| tervezett változás a javító beírásban (`a59d18489`) | 1878 (szakaszok 895, fordítások 862, jelölttábla 121) |
| tanúkapun bukott, tanú elleni ellentmondás, tiltólistás élő csere | 0, 0, 0 |
| listán kívüli változás | 0: a két szövegtábla az alapból és a naplóból bájtra újraáll (`utomeres`: RENDBEN) |
| új jelöltsor / kikerült jelöltsor | 104 / 15 |

scope=bdb_pr/naplo.tsv, adat/bdb_szakaszok.tsv, adat/forditasok.tsv | forras=beolvaszt.py utomeres; cellánkénti összevetés a59d18489^..a59d18489 | ts=2026-12-23

**Négy szám** (az előd futása, 41 perc): angol 26668/26768, magyar 26131/26197, cikk (lap nélkül mérve) 874/882, olvasó 37064/38991. Nem tiszta: 49 bizonyított bukás, a többi nem mérhető. Nem létező versre mutató sor: 476 → 328, ebből 12 új.
scope=bdb_pr | forras=python eszkozok/azonossag/teszt_azonossag.py --negy-szam bdb_pr | ts=2026-12-23

**Hibaokok a gyűjtőághoz (`80cb0dd9f`) képest**

| Ok | Gyűjtőág | Ma | Magyarázat |
|---|---:|---:|---|
| BDB-KONYVFELOLDAS | 201 | 274 | romlott: nyersre visszavett, tanú nélküli hivatkozás (KI23.5) |
| BDB-HIVATKOZAS-STRONG-NINCS | 7183 | 7271 | ugyanaz |
| HEBER-SORREND-MAGYAR-ATRENDEZ | 2 | 2 | az első beírás után 29 volt; a szövegtáblában a másik nyelv változatlan maradt, az olvasói szövegben viszont 24 hely romlott (E2); 27 hely javítva, marad a H3789 (álpár) és a H5048 |
| BDB-ZAROJEL | 519 | 513 | javult |
| BDB-IRASJEL-MARADEK (új ok) | 263 | 130 | javult; 30-as mintán mind valódi, 20 a fordított szórend mellé csúszott vessző (a „,;” → „;” csere ott nem javítás; KI23.5, KI23.7) |

scope=teljes adat | forras=eszkozok/folt_szamlalo.py --ok, eszkozok/hibaok_szamlalo.py --ok, mindkét fejen | ts=2026-12-23

## 2. Vak minta

Friss Opus-ítélők: párba átvitt hivatkozás 60/60, harmadik alak 50/50, alef 45/45, két könyvnév 19/19, „[…]” 59/60; a kettőzött könyvnév 12-ből 10 (egyenként ítélve, a két hibás nem íródott be). A 32 megváltozott „[…] ()”: 18 jó, 5 pontatlan helyű, 9 nem igazolt. A minőségőr 2114 soros M4-mintája nem készült el (döntés: c, 5. pont).
scope=bdb_pr csoportonként | forras=~/.pardes/ki23_9_atado2/m4, v98 (VPS) | ts=2026-12-23

## 3. Név szerint nyitott helyek (`naplok/BEOLVASZTAS/bdb_pr/`)

| Lista | Sor | Gazda |
|---|---:|---|
| `nyitott_cserek.tsv` | 743 | KI23.5 |
| `nyitott_kotesek.tsv` | 321 | KI23.5 |
| `nyitott_rafe.tsv` (új) | 621 (627 hely) | KI23.5 |
| `nyitott_szorend_atrendez.tsv` (új) | 2 (H3789 álpár, H5048) | KI23.5 |
| `nyitott_kieg.tsv` | 14 | KI23.5, a H7121 a KI23.7 |
| `m1_hivatkozasok.tsv`, `elveszett` | 8 | KI23.5 |
| `javitotabla_besorolas.tsv`, `nyitott` | 286 | KI23.5, KI23.7 |

- **A 12 nem létező versre mutató új sor és a 8 elveszett hivatkozás** soronként ellenőrizve: a hibás alak mindenütt a gyűjtőág szövegtáblájában is ugyanígy áll, a javítását korábban a javítótábla adta megjelenítéskor. Nem a mi cserénk rontotta el. A H5750 sz4 (2Móz 4:18) és a H9000 sz18 (Zsolt 105:34) két tanúval már ma javítható volna.
- **H7121 sz40, hiányzó „(”:** a Sefaria mutatja („be read aloud (cf. Qal 4)”), de a beolvasztó szerkesztett tanút is kér, és a zárójelhez ilyen nincs. Ezért nyers, szöveghez kötött nyitott tétel; a lapon a javítótábla pótolja.

scope=a nyitott listák | forras=git show 80cb0dd9f és a mai táblák összevetése; Sefaria-archívum | ts=2026-12-23

## 4. Ami nem zöld

- **Minőségőr:** M2 (a jelölttábla és a javítótábla naplón kívüli), M4 (nincs minta), M5 3714 (a generált `bdb_szakasz_hu` nem esik a kivétel alá). M1 és M3 rendben.
- **Régi bukás, a gyűjtőágon is:** `teszt_szakasz_bemenet` `test_kezi_regi_sor_dt_f128f`.
- **Visszavont állítás:** az `elszamolas.py` `tabla()` nem csendes, a megszűnt táblát a hibakimeneten jelzi (E12).
- **Nem ellenőrzött:** a mérő gyorsítása a nagy celláknál; a vak ítélők „szomszédos hiba” megjegyzései.

scope=6ebc18a21 | forras=eszkozok/minoseg/minoseg.py ellenoriz --lanc bdb_pr; a tesztek futása mindkét fejen | ts=2026-12-23

## Független ellenőrzés — 1. ellenőrzés

ELTÉRÉS: 12 tétel

**Tárgy:** F241-KI23.9, a BDB-javítóréteg beolvasztása · **tartomány:** `80cb0dd9f..3dab99314` · **szint:** teljes · **ellenőr:** claude-opus-5-6 (kért: opus)

**Módszer.** Saját szkriptek: `scratchpad/el9/*.py`. A táblák a két commitból kivonva (`git show`), `split('\t')`. „Régi megjelenítés” = a gyűjtőág szövegtáblája + az ottani megjelenítési lánc (`bdb_forras_javitas.tsv` az archivált `bdb_rovidites.py`-jal, hivatkozásjavítás, `szotar_hu_javitas.tsv`), 73 242 cellán. Lapot nem generáltam: a megjelenítést újraszámoltam. Az ellenőrzés közben a gazda új commitot tett az ágra (`6b81a0aca`); az nem tárgya a jelentésnek.

## Eltérések, súlyosság szerint

| # | Lelet | Hibás adat jut be? | Teszttel igazolható? |
|---|---|---|---|
| E1 | 9 helyen (19 élő naplósor) rossz héber szórend van „javított”-ként beírva | igen | igen |
| E2 | A 29 szórendi hely „romlott 0” ítélete csak a szövegtáblára igaz; a megjelenítésben 24 hely romlott | a tábla nem romlik, az olvasói szöveg igen | igen |
| E3 | H5532 sz3: „Jób 22:22” a helyes 22:2 helyett, angolul és magyarul | igen | igen |
| E4 | 14 könyvcserénél a Sefaria „igazol” tanú, pedig az idézete a régi könyvet írja | nem (a vers az újat igazolja), a proveniencia téves | igen |
| E5 | A tiltósor-levétel szabálya (DT-F241kibdba, 4. pont) nem teljesül, és a névsor hiányos | nem | igen |
| E6 | A jelentés első sora szerint két hibaok száma nőtt; a saját táblája szerint három | nem | igen (szöveg) |
| E7 | `teszt_bdb_adatblokk.py`: 3 bukás a 7 törölt sor miatt, a jelentés nem említi; a generátor visszaírná őket | ma nem, `--javitas-epit` futásakor igen | igen, a teszt megvan |
| E8 | `bdb_hu_szir_jelolo.py` elindulni sem tud, a jelentés nem említi | nem | igen |
| E9 | H1639 sz5: az angolban nincs „[…]”, a magyarban van, ellentétes indokkal | kis mértékben (jelöletlen kiesés az angolban) | igen |
| E10 | `bont.egyesit` a gondozott `jel` mezőt csendben felülírhatja | ma nem (0 `jel`-csere él) | igen |
| E11 | H6440 sz2: a 2123 gyakoriságszám a rossz szó mögött áll az olvasóban | megjelenítési hiba | igen |
| E12 | A jelentés „csendes nulla” állítása az `elszamolas.py` `tabla()`-ról nem igaz | nem | - |

**E1 részletesen.** A mai alak a szövegben, mellette a helyes. H5315-nél és a szórendi soroknál a tanúkapu osztálya `ATEMELT::szorend` vagy `mem_pe`, saját tanú nélkül. Egyik hely sincs a nyitott listán.

| Hely | Ma | Helyes | Bizonyíték | Naplósor (`bdb_pr-`) |
|---|---|---|---|---|
| H1696 sz8 | את הדברים האלה ד׳ | ד׳ את הדברים האלה | Sefaria דָּבַר, Ex 20:1 | 05742, 42249 |
| H3563 sz2 | שמה ושממה כ׳ | כ׳ שמה ושממה | Sefaria כּוֹס; Ez 23:33 | 15225, 55356 |
| H3563 sz2 | ביד י׳ כ׳ זהב | כ׳ זהב ביד י׳ | Sefaria כּוֹס; Jer 51:7 | 15227, 55358 |
| H4634 sz4 | אלהים חיים מ׳ | מ׳ אלהים חיים | Sefaria מַעֲרָכָה; 1Sám 17:26 | 20429, 57202 |
| H5315 sz17 | על נ׳ כפר | כפר על נ׳ | Sefaria נֶפֶשׁ; 2Móz 30:15 | 23277, 39654, 55118 |
| H5923 sz2 | ע׳ עלה עליהם | עלה עליהם ע׳ | Sefaria עֹל²; 1Sám 6:7 | 26513, 51858 |
| H6607 sz2 | שער בית י׳ פ׳ | פ׳ שער בית י׳ | Sefaria פֶּתַח; Jer 36:10 | 30719, 47365 |
| H8269 sz18 | שבטי יש׳ ש׳ | ש׳ שבטי יש׳ | Sefaria שַׂר²; 1Krón 27:22 | 37066, 44674 |
| H8611 sz2 | לפנים ות׳ | ות׳ לפנים | csak a vers: Jób 17:6 (TAHOT 17:5) „וְתֹפֶת לְפָנִים” | 38128, 64109 |

- Nyolc helyen a nyers alak is rossz volt, a csere másik rossz alakra írta. A H8611-nél a nyers „וְת ׳לְפָנִים” szórendje jó volt, a csere rontotta el.
- Közös ok: az egybetűs rövidítés (a címszó helyén) a futam szélén áll, és a szabály a teljes megfordításkor a rossz végén hagyta.
- A gyűjtőág megjelenítése ugyanezeket a rossz alakokat mutatta (8 helyen lemértem; a H8269-nél csak a mai alakot).
- Teszt: a rövidítést a címszóval kibontva az idézett versben a mai sorrend nem áll, a másik igen.

**E2 részletesen.** A `nyitott_szorend_atrendez.tsv` 28 „változatlan” sorából 24-nél a gyűjtőág megjelenítése a helyes alakot adta, ma a fordított látszik: H0183, H0520, H1285, H1330, H1612, H1980 sz21, H1980 sz33, H2389, H2742, H3092, H3486, H3499, H3856, H4148, H4985, H5002, H5315 sz13, H5384, H5399, H5750, H6965 (2), H7307, H8267.
- A jelentés 1. pontja szerint „a másik változatlanul rossz”. Ez a nyers táblára igaz, az olvasónak nem.
- Teljes körben 28 angol és 26 magyar cellában tűnt el igazolt héber alak a megjelenítésből (`d2.py`; van köztük igaz nyers alak is, ezek nem mind hibák). A régi szabály 122 cellahelyen (76 egyedi alak) javítana még; mind a nyitott listán áll.
- Egyik ok: a szórendjavítást a könyvcserével vagy jellel egy csomagban vették vissza (16 nyitott sor ilyen), pedig a szórend a D76 szerint marad.
- A saját új számláló a gyűjtőág nyers tábláin 2, a megjelenítésén 3, ma 29.

**E3.** Nyers: „Eccl 22:22t.”, azaz „22:2 2t.” (Sefaria סָכַן: „22:2 + 2 times”). A csere csak a könyvet javította (`bdb_pr-24259`, `-58524`). A Jób 22:22-ben nincs סכן, a sor saját tanúja is a Jób 22:2. A nem létező versből létező, de téves lett, ezért a versellenőrzés már nem jelzi. A javítótábla-besorolás „benne”-ként könyveli.

**E4.** Az új könyvet a vers igazolja, a Sefaria-idézet viszont a régit írja, tehát `cafol`, nem `igazol`: `bdb_pr-21476, 36879, 47430, 47670, 48707, 48843, 49355, 49513, 50682, 51308, 55376, 55613, 56786, 58061`. Példa: H7230 „Ez 27:18; Lv 27:16” az Ez 27:16-hoz. A kapu a könyvet és a számot külön is elfogadja. Ezek egytanús helyek.

**E5.** A 23 soros `tilto_lekerult.tsv`-ben 17 sornak pontosan egy, azonos helyű engedélysora van, 6-nak nincs („-”): H5307, H6908, H7843, H5973, H7218, H4920; ezeket az átadó „jóváhagyásra vár”-ként írja. A lista git-története szerint 124 sor került le: 100 helyén hosszabb tiltósor áll, 3 a névsorban van, 21-nek nyoma sincs a névsorban.

## Ellenőrzési táblázat

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 0. modell | OK | - | tényleges: claude-opus-5-6, kért: opus. A commitok társszerzői Opus 5.6 és Sonnet 5.6; a naplók `modell` értékeit ezzel nem ellentétesnek találtam, a tényleges futást nem tudom igazolni |
| 1. D79, jelkivételek | OK, egy eltéréssel (E9) | `bdb_pr/jel_kivetelek_mind.tsv` | `c3.py`: 47 angol és 40 magyar kivétel, nem 51. Mind a 47 és mind a 40 a tiltólistán áll; a 40 magyar jel a szövegből kikerült (31 engedélysorral). 7 angol kivétel magyar párja jellel maradt: H1558, H1639, H4985, H7531, H7549, H8288, H9005; hatnál a D79-hez képest is nyitva, név szerint |
| 1. `jel_magyar_nelkul.tsv` | OK | - | 52 sor, egyezik az összegzéssel |
| 2. tiltósor–engedélysor pár | ELTÉRÉS (E5) | `bdb_pr/listak/tilto_lekerult.tsv` | `a4.py`, `c3.py`, `j1.py`. A `cd18f0280` magát a listafájlt nem módosította, a levétel az `a59d18489`-ben történt. A párban álló konyvcsere-sor 3, nem 15. Tizenöt olyan levett könyvcsere van, amelyhez nem tartozik engedélysor: 13-at az újraítélés igazolt, a H6908 és a H5973 helyén harmadik alak áll. Tiltósor élő csereként: 0 |
| 3. az öt fajta és az EGYTANUS | OK | `eszkozok/beolvaszto/atemelt.py:60-90` | a lista kulcsra, `cella_hash`-re, előfordulásra és alakra kötött, lenyomattal; a négy EGYTANUS sor szó szerinti. Általános kiskaput nem találtam. Gyengeség: E4 |
| 3. a 83 `hely_ellenorzes` | OK | `engedelyezett_torlesek.tsv` | `a3.py`, `c1.py`, `c3.py`: mind a 83 sor hash-e és alakja egyezik, mind él; minden Sefaria-idézet megvan a megnevezett fájlban (szóköz nélkül összevetve). 52 könyves sorból 44-nél a szócikk Strong-száma a célversben áll; a többi 8 utaló bejegyzés vagy ismétlés |
| 4. H3594, H1992 | OK, nyitott | - | a jel mindkét nyelven áll; a helye nem a kiesés pontos helye, név szerint nyitva |
| 4. H2450 | OK | - | angol „judges 16:19”, magyar „5Móz 16:19”; Sefaria „Dt 1:13, 15, judges 16:19”, a versben חֲכָמִים |
| 4. H4136, H8659 két tanúja | OK | - | Józs 8:33 מוּל és „Jos 8:33”; 1Kir 10:22 תַרְשִׁישׁ és „1 K 10:22”. Mellette a H4136 sz9 angolban rafés „אלמֿול וְאַליִֿרְעוּ” áll, a magyarban javított; a `nyitott_kotesek.tsv`-ben szerepel |
| 4. H0411 | OK, nyitott | - | ma „Deut 93:3”; a Sefaria szerint CIS-feliratszám, könyvnév nélkül. A magyar „Zsolt 93:3” is téves, nyitva |
| 4. H1639 | ELTÉRÉS (E9) | `nyitott_cserek.tsv`, `jel_kivetelek.tsv` | az angol kivétel szerint nincs kiesett szó, a magyar sor szerint „a Sefaria idézete maga is szóhiányos” |
| 4. H3063, H8581, H8548 | OK | - | „Joel 4:30” a Sefariában is ez, nyitva; „Job Job 19:19” szándékosan marad; „Neh Neh” → „Neh 10:35” |
| 5. javítótábla 575 / 258 / 285 | OK, egy tartalmi hibával (E3) | `javitotabla_besorolas.tsv` | `a1.py`, `a2.py`, nem mintán, hanem mind az 1118 soron: a 575 `benne` alak a cellában áll, a hibás már nem; a 258 `visszakerul` mind a táblában van, és a hibás alakja illik; nyom nélkül eltűnt sor 0. A 285 nyitottból 118 helyére „[…]” került. A 97 vakítéletes sort elolvastam, versre nem ellenőriztem mindet |
| 6. a 14 nyitott jel | OK | `nyitott_cserek.tsv` | `i1.py`: 5 „kiesés igazolt” (H5110, H5123, H5564, H5710, H5973) és 9 „nem igazolt”, mindkét nyelven név szerint. H5110, H5564, H5710 kiesését a Sefariában láttam; H5123, H5973 nálam nem illeszkedett |
| 7. törölt tesztek | OK | `naplok/F241_KI23_9_torolt_tesztek.md` | az 50 eset kiváltása áll; `teszt_bdb_egyreteg.py` nálam 22/22 zöld |
| 7. NYITOTT_ZAROJEL, `nyitott_rafe.tsv` | OK | `eszkozok/teszt_bdb_egyreteg.py` | mindkettő pontos hely és darab, az új és az elavult tétel is bukik. Elfedés nincs, de a lista a megjelenítés változását nem jelzi: a rafés jelek száma angolul 379-cel, magyarul 363-mal nőtt az olvasói szövegben; a régi feloldás sok helyen hibás volt |
| 7. a szórendteszt mentesítése | OK | u. o. | `h2.py`: mind a 122 mentesített hely nyitott tétele ugyanarra a cellára szól |
| 7. élő kód a megszűnt táblára | ELTÉRÉS (E8, E12) | `eszkozok/bdb_hu_szir_jelolo.py:61`, `eszkozok/elszamolas/elszamolas.py:194` | az előbbi futtatva: `AttributeError: … 'ford_sorok'`. Az utóbbi stderr-re „JELZÉS … megszűnt” sort ír, és az utódokat megköveteli. A `folt_kapu`, `ki16_szamlalo`, `adatmero`, `illesztes/leltar.py` esete a gazda naplójában áll |
| 8. a mérő módosítása | OK, megjegyzéssel | `eszkozok/azonossag/naplo.py:304` | `h4.py`: a keretkeresés 1876/1876 csoportnál azonos eredményt ad (386 mp helyett 15). A `_konyv_vegen` nem teljesen egyenértékű: 2500 véletlen szövegvégből 1 eltér („Josh 3:16 (J E;”: régi Ez, új Józs), tehát ritkán a szám változhat. A `meres.py` szigorúbb: a kétoldali renderelési hiba már H, nem „-” |
| 9. a 7 szórend | ELTÉRÉS (E1) | - | rossz: H3563 (2 hely), H4634, H5923, H6607. Jó: H6666. H1144 sz3 „יהודה וב׳ בית” részben javított, ma is rossz (Sefaria: „בית יהודה וב׳”, 1Kir 12:23), nincs a nyitott listán. H6285 sz5 nyers „פ ׳קֵדְמָה”, név szerint nyitva; helyes: „פ׳ קֵדְמָה” |
| 10. a 12 új nem létező vers és a 8 elveszett | OK | `nyitott_kieg.tsv`, `m1_hivatkozasok.tsv` | `n1.py`, `d4.py`: a 14 megvizsgált hibás alak mind áll a gyűjtőág szövegtáblájában; a javítást ott a megjelenítés adta. A cserénk nem rontotta el, az olvasó viszont ma rosszabbat lát, ahogy a jelentés írja. A két tanúval javítható H5750 sz4 és H9000 sz18 igaz |
| 10. a 29 szórend | ELTÉRÉS (E2) | `nyitott_szorend_atrendez.tsv` | `d3.py`, mind a 29 soron |
| 11. minta a beírt cserékből | OK, E1 és E3 kivételével | `naplo.tsv` | gépi próba mind az 51 499 élő cserén: 40 623-nál az új héber alak a Sefariában vagy a Bibliában áll, 9531-nél nincs mássalhangzós változás, 1345-nél egyik sem igazolja. Könyvet és számot együtt cserélő 644 sorból 630-nál a szó a célversben áll. Szemmel osztályonként 10–12 sort néztem (B78, átírás, egyéb, hivatkozás, igehely, kiesésjel, kötőjel, két tanú, mém–pé); hibát ott nem találtam. A rés–dálet és a szórend osztályt csak gépileg |
| 11. ahol a régi is jó volt | OK | - | 16 helyen a Sefaria a régi rendet írja, az új a versé; a 7 angol helyet versre ellenőriztem, jó (pl. Józs 10:11, 5Móz 21:6) |
| 12. a jelentés számai | ELTÉRÉS (E6) | `naplok/F241_KI23_9_jelentes.md` | egyezik: 51 499 / 51 524 / 25; 1878; 796, 321, 621 (627), 29, 15, 8, 285; 476 → 328; 2 → 29; 263 → 130. Nálam 11 új nem létező vers jött ki a 12-vel szemben (más kulcs szerint számolva). Eltér: „két ok nőtt”, közben a táblában HEBER-SORREND 2 → 29 is |
| utómérés | OK | - | `beolvaszt.py utomeres …`: RENDBEN, bukott 0, ellentmondás 0 (88 mp) |
| code-review | 6 lelet | - | igazolva: `teszt_bdb_adatblokk` (E7), `bdb_hu_szir_jelolo` (E8), `bont.egyesit` (E10, kódolvasással), H6440 (E11). A gyakoriságszám-leletből 39 gyanús helyből csak ez az egy hibás. A `leltar.py` és az `adatmero.py` hibája igaz, de a gazda naplójában már áll |
| E7 bizonyíték | ELTÉRÉS | `eszkozok/teszt_bdb_adatblokk.py:215` | futtatva: 5 bukás a 46-ból. A 7 törölt `javitva` sorból jön: `test_tabla_egyezik_az_algoritmussal`, `test_blokk_javitas_szakasz`, `test_javitva_sorban_nincs_figyelem`. A másik kettőt a gyűjtőágon nem futtattam. A teszt a CI-ben és a `push_elott.py`-ban nem szerepel |
| G/D: D76 | ELTÉRÉS (E2) | - | az igazolatlan csere nyers és név szerint nyitott; a csomagban visszavett szórend a megtartott osztályba tartozna |
| G/D: DT-F241kibdba | ELTÉRÉS (E5) | - | az (1)–(3) pont teljesül, a (4) nem |
| G/D: DT-F241kibdbb | OK | - | a javítótábla-mérce (igazoltan javított hely nem esik vissza) a besorolás szerint teljesül |
| G/D: DT-F241kibdbc, D92 | OK | - | a vak minták számait nem mértem újra; teljes Sefaria-szócikket a megnyitott listákban nem láttam |
| A1, A2 | OK | - | a nyitott tételek ma is nyitottak, a mintában ellenőrizve; kivétel a H1984 sz24, amelyet a javítótábla ma is pótol |
| A3–A6 | nem érintett | - | a diffben nincs tanulmány, Remez/Sod réteg vagy tanítói hivatkozás |
| CI | NEM ELLENŐRIZHETŐ | - | `gh run list --branch claude/f241-ki23-9-bdb`: nincs futás. A teljes `futtat.py`-t nem futtattam, a gyors kaput a gazda futtatja |

## Kötelező ellenőrzőlista

| pont | eredmény | részlet |
|---|---|---|
| 1. kiszűrt, törölt sorok | OK | javítótábla: 860 törölt, 3 rövidített új sor, 0 besorolatlan; 575 / 258 / 285 bontás |
| 2. kulcstartomány | OK | szakasztábla 36 622 → 36 622, BDB-kulcsok változatlanok |
| 3. a „listán kívüli 0” hatóköre | OK | a két szövegtábla `szoveg`, `jel`, `forditas_hu` mezőire szól, naplóból visszajátszva. Nem szól a megjelenített szövegre (E2), a generált táblákra és a javítótáblára |
| 4. sorszámváltozás | részben | `bdb_forras_javitas` 47 511 → 0 (archívum), `bdb_forras_jelolt` 0 → 22 485, `szotar_hu_javitas` 1830 → 973, `javitosor_ok` 831 → 204, `bdb_igehely_javitas` 94 → 87, `hibaokok` 49 → 50 (fejléccel számolva); a többi tábla Δ = 0. A `javitosor_ok` −627 sorának külön bontását a jelentésben nem találtam |
| 5. ⛔ pontok | NEM ELLENŐRIZHETŐ | külön brief-fájlt nem kaptam; a döntésfájlhoz mértem |

## Amit nem néztem

- Lapgenerálás, lapgen-tesztsor, a teljes négy szám, `push_elott.py` (kérésre); az olvasó tényleges HTML-je.
- A vak minták ítéletei és a „32 megváltozott jel” egyenkénti helye.
- A rés–dálet és a szórend osztály szemmel; az 1345 semmivel nem igazolt héber alak egyenként.
- A `bdb_vers_jelentes.tsv` és a `bdb_szakasz_hu.tsv` újragenerálása (csak a mai táblát olvastam); a „104 új / 15 kikerült jelöltsor”.
- BDB-KONYVFELOLDAS, BDB-HIVATKOZAS-STRONG-NINCS, BDB-ZAROJEL számai; a minőségőr M1–M5.
- Az E1-hez hasonló, nem rövidítéses rossz sorrendekből csak a Sefaria azonos helyéhez köthetőket láttam. További 30–40 angol helyen a kötőjel vagy a mém–pé jó, de a futam szórendje nyersen rossz maradt (pl. H0168 sz5, H1544 sz2, H3996 sz4); ezek nem a mi rontásaink, és nem mind állnak a nyitott listán.

## Az ellenőri kör lezárása (4. gazda, claude-opus-5-6)

| # | Állapot | Mi történt |
|---|---|---|
| E1, E3 | javítva | két tanúval, a rendes beolvasztón (`listak/ellenori_kor_javitas.tsv`); a H8611 cseréje visszavonva |
| E2 | javítva | 17 csere a tiltólistáról levéve, mert a tiltás oka egyiknél sem cáfolta az új alakot (`ellenori_kor_tiltott.tsv`); 14 csere két tanúval (`olvasoi_osszevetes.tsv`); 20 csere a zárt, tíz szakaszos listán (`olvasoi_vers_szerint.tsv`, DT-F241kibdbf) |
| E4 | rögzítve | `naplo_helyesbites.tsv`; közülük három (H7230, H7243 sz4, H8045) a szövegben visszavonva, az olvasói alakot a javítótábla adja |
| E5 | javítva | a levett tiltósorok mind a névsorban állnak (`listak/tilto_lekerult.tsv`): engedélysor, két tanú, vagy a két zárt lista (5 egytanús hely, 3 nem igazolt jel); a teszt mind a négy utat méri. A H6307 sz3 és a H9004 sz5 hamis jele: az utóbbi visszavonva, az előbbi ismert hamis jelként nyitva, a KI23.5 vonja vissza (a visszavonás a magyar fordítás forráshash-ét elszakítaná) |
| E6, E12 | javítva | a jelentés szövegében |
| E7, E8, E10, E11 | javítva | `1860a267e` |
| E9 | nyitva, név szerint | H1639 sz5: az angolban a D79 szerint nincs jel, a magyarban van; KI23.5 |

**Olvasói összevetés** (`megjelenites/osszevet.py`, a gyűjtőág `80cb0dd9f` megjelenítése a mai mellett): eltűnt igazolt héber alak 3 cellában, mind a háromban a mai a jó (H0766 két nyelven: „ארנים”; H6449: „ראש הפ׳”). Eltűnt jó hivatkozás angolul 0, magyarul 58 cellában: 48-nál a régi alakot tanú cáfolta, vagy harmadik, igazolt alak áll a helyén (`javitotabla_besorolas.tsv`); a maradék tízet egyenként megnéztem (H0113, H0595, H1961 sz11, H2063 sz15, H3091, H3947 sz12, H4191 sz10, H5019, H7307, H7704 sz19): kilencnél a mai könyv a jó vagy a szöveg a szomszéd szakaszba került, a H7704 régi alakját („Neh 5:4”) a Sefaria cáfolja, nyitva.
- **Korlát:** a jó hivatkozás próbája a szócikk Strong-számát keresi a versben, ezért az elöljárós szócikkeknél (pl. H4480) nem lát; ott a nem létező versekre külön szűrtem, új romlás nem volt.
scope=73 242 megjelenített cella | forras=python naplok/BEOLVASZTAS/bdb_pr/megjelenites/osszevet.py --alap 80cb0dd9f | ts=2026-12-24

## Zárás (5. gazda, claude-opus-5-6)

**L11-SORREND:** a gyűjtőágon 9173, a `c731376a0` fejen 9436, a kész adaton 9427. A növekmény (+254) nem új szövegromlás, hanem átsorolás. Belépett 864, kilépett 610 sor. A belépőkből 727 új alakú sor (724 olyan szakaszban, ahonnan régi alakú jelöltsor került ki: ugyanaz a hely nyers, rafés alakból kötőjelesre váltott, ezért a mérő két szónak látja), 135 korábban `valodi_sorrend` volt, és a szigorúbb szóhatár-próba nem igazolta, 2 pedig `javitva`. A 9436 és a 9427 közti 9 a 28 kivett, megoldott jelöltsorból a szórendi jelű.
scope=adat/bdb_forras_jelolt.tsv, `heber_sorrend` · `jelolt_marad`, `heber_sorrend` jel | forras=a claude/f241-merok-bdb (`ea4868644`) `adatmero.py` `l11_jel` szabálya mindhárom állapotra | ts=2026-12-24

**Talált és javított hiba:** a `bdb_szakasz_hu.tsv` részleges (`--strong`) frissítése a `# forras:` fejlécben a régi `bdb_szakaszok.tsv`-hash-t hagyta, ezért a lapgenerátor B18-kapuja „elavult pillanatkép” hibával megállt (`test_h_thayer_proba`). A tábla teljes újragenerálása után a 36 621 adatsorból egyiknek sem változott a szövege, csak a fejléc és a proveniencia dátuma.
scope=adat/bdb_szakasz_hu.tsv | forras=eszkozok/bdb_jelolt/hu_illeszt.py --ts 2026-12-24, cellánkénti összevetés az előző alakkal | ts=2026-12-24

**A zárókommitok független ellenőrének négy tétele** (a jelentése lent, változtatás nélkül):

| # | Állapot | Mi történt |
|---|---|---|
| (1) | javítva, a beolvasztón át | H0457 sz4, H5057 sz6: `javitott:hivatkozas`; H3486 sz2, H6631 sz4: `javitott:heber_sorrend,maqqef`. Ok: a `beolvaszt.py` az `eredet` oszlopot csak kihagyta az összevetésből, de sosem írta; korábban a külön javítószkriptek írták. Most minden új csere osztályait felveszi, a meglévő hiányt az `eredet NAPLO --ir` parancs pótolta: pontosan ez a négy sor. Teszt: `test_eredet_koveti_a_cseret`. Korlát: a már `javitott:` jelű sorokból hiányzó osztályokat (az ellenőr szerint 17 mai és 272 régebbi csere) nem pótoltam. |
| (2) | javítva | `teszt_bont.py` `FELULIRT`: H6588 sz11 (ma „יִטַּמְּאוּ”, két tanúval) |
| (3) | javítva | a `javitosor_ok.tsv` árva H1984-sora törölve; a régebbi árva H0567-sor marad |
| (4) | javítva | a javítótábla bontása a végleges adaton: 572 / 260 / 286 |

**Három hibás alakú döntésazonosító** (E26 kapuhiba: betű után szám állt) ebben a jelentésben, az idézett korábbi ellenőri táblában is, a döntésfájl valódi azonosítóira javítva (ez okozta a gyors kapu első futásának E26-bukását): DT-F241kibdba, DT-F241kibdbb, DT-F241kibdbc.

**Tesztek, amelyek a gyűjtőágon is buknak** (`80cb0dd9f`, ugyanott lefuttatva): `teszt_szakasz_bemenet` (f128f), `teszt_bdb_vers_jelentes` (2: rögzített H0068-pozíció és oszlop-hash), `teszt_bdb_szabaly` (2), `teszt_bdb_adatblokk` (2), `teszt_bdb_aram_potlas`, `teszt_bdb_strong_potlas`, `teszt_bdb_zaras` (6). Az utóbbiban ezen az ágon egy új hiba van: `test_ir_ketszer_futtatva_nem_duplikal`. Oka: a teszt és a `BDB_FORDITAS_zaras3.py` a javított magyart a **nyers** angol BDB-vel veti össze, ezért minden igazolt héber javítás eltérésnek látszik (a 683 „teljes” sorból a nyers ellen 585 bukik, a gyűjtőágon 1). Nem adathiba; a teszt forrását a gondozott táblára kell állítani, ez nem készült el.

**Új lelet, nem ennek az ágnak a rontása:** 26 szakaszban a magyar szöveg mém–pé hibája megmaradt, míg az angol már javított, és a szócikk egyik nyitott listán sem áll: H0120 sz3, H0224 sz3, H1390 sz5, H1697 sz12, H1818 sz14, H1869 sz11, H2141 sz6, H2719 sz12, H3808 sz17, H4115 sz2, H4304 sz2, H4557 sz3, H4942 sz3, H5186 sz23, H6080 sz2, H6299 sz3, H6310 sz25, H6354 sz2, H6449 sz2, H6970 sz2, H7126 sz5, H7126 sz12, H7451 sz24, H7495 sz3, H7886 sz2, H8199 sz9. A magyar alak a gyűjtőágon is ugyanez. Javaslat: KI23.5.
scope=adat/bdb_szakaszok.tsv és adat/bdb_szakasz_hu.tsv, szakaszonként, csak a מ/פ-ben eltérő szópárok | forras=soron belüli Python-összevetés a `80cb0dd9f` és a mai táblákon | ts=2026-12-24

## Független ellenőr: a zárókommitok (`c731376a0..77fdde260`)

ELTÉRÉS: 4 tétel

Tárgy: F241-KI23.9 zárás, `claude/f241-ki23-9-bdb`, `c731376a0..77fdde260` (a hívó öt kérdésére szűkítve; második teljes kör nem készült). Modell: claude-opus-5-6 (kért: opus), egyezik.

**Módszer.** Csak olvasás a `D:/Claude/Bible-Study/f241-ki23-9-bdb` munkafában (HEAD = 77fdde260, a végén is tiszta). A szerep megengedett parancsain túl a hívó felhatalmazásával soron belüli, fájlt nem író Python-olvasást használtam (`git show <commit>:<tábla>`, `split('\t')`), a TAHOT-kivonatot és a helyi Sefaria-archívumot (`D:/pardes_tanu/bdb/api`), továbbá a számlálókat és négy tesztet (`python -B`). CI-futás az ágon nincs (`gh run list --branch …`: üres). A `/code-review` skill nem futott: a kérés szűk, a kódos diff két teszt, egy archív és egy mérőszkript.

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 1a. 17 tiltott csere | OK | `listak/ellenori_kor_tiltott.tsv` | Mind a 17: az új alak pontosan egyszer áll a cellában, a régi nem, van naplósora. Az idézet mind a két tanúban megtalálható. A Sefaria mind a 17-nél a teljes új szósort adja, a megfelelő igehelynél (a H7655 „עַל־דִּי”-t és a H9005 „כָּל”-t is). |
| 1a. a TAHOT korlátja a 17-ben | OK, megjegyzéssel | ugyanott | A TAHOT a szórendet igazolja, de öt cserénél nem betű szerint az alakot: H5002 (rövidítés: נ׳ = נְאֻם), H5315 (מְמַלֵּט אֶת־נַפְשְׁךָ a szótári „מלּט נפשׁ” helyén), H9005 sz36 két nyelven (כֹל, nem כָּל), H2063 a két vers külön-külön. A pontozott alakot ezeknél a Sefaria adja. |
| 1b. 14 romló hely | OK | `listak/olvasoi_osszevetes.tsv` | Mind a 14: új alak egyszer, régi nincs, naplósor van. Hivatkozásnál a TAHOT-vers tartalmazza a szót, a Sefaria a fejezet:verset. A könyvet a Sefaria nem írja ki H0457, H5656, H5750 (2), H8398, H9000 esetén (öröklött könyv); ezt a lista „idézet” mezője is így mutatja. H5057: angol 12:27, Sefaria 12:28 (Károli/MT eltolás), nem hiba. |
| 1c. 20 zárt listás csere | OK | `listak/olvasoi_vers_szerint.tsv` | Mind a 20: a vers az egész új mássalhangzós szósort tartalmazza, összefüggően. Csak sorrend, szóköz/maqqéf változik, betű csak a H4709 és a H6307 helyén (מ → פ). A tíz szakasz a DT-F241kibdbf 2. névsorával egyezik. A Sefaria-idézetek a szót és a helyet igazolják, az alakot nem; a döntés ezt engedi. |
| 2. H7230, H7243 sz4, H8045 | OK | `adat/szotar_hu_javitas.tsv`, `adat/forditasok.tsv` | A cellában a régi könyv áll (3Móz 27:16, Ezsd 10:14, 2Kir 14:16), az új nem; a `bdb_szakasz_hu.tsv` ugyanaz. A három javítósor bájtra azonos a gyűjtőágéval (80cb0dd9f). Tiltólistán és a `nyitott_cserek.tsv`-ben is szerepelnek, a `javitosor_ok.tsv`-ben is. |
| 2. H9004 sz5 | OK | `adat/bdb_szakaszok.tsv` | „with many Arabic examples; also W^AG”: a jel eltűnt, naplósor bdb_pr-72582, tiltósor, `jel_kivetelek.tsv` sor megvan. |
| 3. Változott szótárcella napló nélkül | OK | `adat/bdb_szakaszok.tsv`, `adat/forditasok.tsv` | 33 `szoveg`, 18 `forditas_hu` és 21 `forras_hash` cella változott. Az 51 szövegcella mindegyike a 72582–72657. naplósorok visszajátszásával betűre kijön; napló nélküli hash 0, cellaváltozás nélküli naplósor 0. Sorszám és sorrend változatlan. Új hash-elszakadás a szakasz és a magyar fordítás között: 0. |
| 3. `eredet` mező | **ELTÉRÉS (1)** | `adat/bdb_szakaszok.tsv` H0457 sz4, H3486 sz2, H5057 sz6, H6631 sz4 | A négy szakasz szövege javított, az `eredet` mégis `nyers`. A gyűjtőághoz képest változott 11 793 szakaszból csak ez a négy ilyen, mind ebben a körben keletkezett. A tábla fejléce és a SEMA (1411., 1440., 1446. sor) `javitott:<osztály>`-t ír elő. Következmény: `teszt_bont.py` `test_nezet_csak_jovahagyott_elteres` BUKIK (H3486). További 17 mai cserénél az osztály hiányzik a már `javitott:` mezőből (pl. H4039, H8267, H5750: `hivatkozas`; H2742, H3092: `heber_sorrend`); a `hivatkozas` osztály 272 korábbi cserénél is hiányzik, ez régebbi. |
| 3. `teszt_bont.py`, H6588 | **ELTÉRÉS (2)** | `eszkozok/bdb_jelolt/teszt_bont.py:283` | `test_a_javitott_alak_a_tablaban_all` BUKIK: a H6588 sz11 jó cseréje (יִפַּמְּאוּ → יִטַּמְּאוּ) felülírt egy régi javítást, de a teszt `FELULIRT` listája nem követte. Az adat jó, a teszt névsora elavult. A tesztfájl utolsó változása a tartomány előtti. |
| 3. generált táblák | OK | `adat/bdb_szakasz_hu.tsv`, `adat/bdb_vers_jelentes.tsv` | A fejléc hash-ei a mai táblákéi (`854d5c01903f`, `10107ce484ff`). A `szoveg_hu` 18 szakaszon változott, mind a naplózott cserékhez tartozik. A 13 változott versjelentés-sor mind javulás. |
| 3. tiltólista | OK | `elutasitott_cserek.tsv` | 44 sor ki, 5 be; mind a 44 név szerint a `tilto_lekerult.tsv`-ben; kettőzött vagy a két listán egyszerre álló sor 0. |
| 3. árva ok-sor | **ELTÉRÉS (3)** | `adat/javitosor_ok.tsv:202` | A `BDB\|H1984\|24\|קָדְשׁוֺ בְּשֵׁם követi` javítósor ebben a körben kikerült a `szotar_hu_javitas.tsv`-ből (a szövegben javult), az ok-sora ottmaradt. (Egy régebbi árva sor is van: H0567, az nem e köré.) |
| 4. `teszt_beolvaszto.py` | OK, nem gyengült | `eszkozok/beolvaszto/teszt_beolvaszto.py:777-890` | A két régi út (engedélysor, két tanú) feltétele változatlan. A két új út zárt, név szerinti lista (5 + 4), a DT-F241kibdbe/f szerint, saját próbasértésekkel. `test_n_tilto_lekerult` lefutott, zöld. |
| 4. `teszt_bdb_egyreteg.py` | OK, erősödött | `eszkozok/teszt_bdb_egyreteg.py:219-290` | A régi 36-os lista megmaradt, mellé 17 + 14 + 20 rögzített darabszámmal, betűazonosság-próba és a három könyvcsere tesztje. 27 teszt, zöld. |
| 5. öt ok száma | OK | `adat/hibaokok.tsv` | Újrafuttatva: BDB-KONYVFELOLDAS 274, BDB-HIVATKOZAS-STRONG-NINCS 7271, HEBER-SORREND-MAGYAR-ATRENDEZ 2 (H3789, H5048), BDB-ZAROJEL 513, BDB-IRASJEL-MARADEK 130; mind egyezik az `utana` értékkel. |
| 5. mérőfájlok | OK, megjegyzéssel | `adat/szamlalo_meresek.tsv`, `naplok/K54_meres/` | HEBER 1 valódi / 1 álpozitív = 0,50; IRASJEL 30/30 és 12/12 = 1,00 / 1,00; STRONG-NINCS 3/19 = 0,16 és 3/3. A KONYVFELOLDAS (1 hely) és a ZAROJEL (0) mérőfájlja 2026-12-14-i, a mai 274-re és 513-ra pontosságot nem mér; a tábla ezt kimondja, nem e kör változása. |
| 5. a jelentés számai | **ELTÉRÉS (4)** | `naplok/F241_KI23_9_jelentes.md:7`, `:50` | A `javitotabla_besorolas.tsv` ma 572 `benne` / 260 `visszakerul` / 286 `nyitott`; a jelentés 575 / 258 / 285-öt ír (a 3. sor „folt: 260” már a mai szám). Egyezik: 51 611 / 31 / 51 580; 743; 14; 2; 321; 621. |

**Az ELTÉRÉS-ek súlyossági sorrendben**

1. A négy `nyers` jelölésű, javított szakasz (tesztbukás és hamis eredetjelölés). Teendő: `eredet` a négy soron `javitott:hivatkozas`, ill. `javitott:heber_sorrend` (a H6631-nél `maqqef` is).
2. A `teszt_bont.py` `FELULIRT` listájába a H6588 sz11.
3. Árva ok-sor (H1984).
4. A jelentés 575 / 258 / 285 számai.

A két tesztbukás nincs a hívó ismert tételei között. A 1. és a 2. miatt a `teszt_bont.py` ma 68-ból 2 bukással zár (`python -B eszkozok/bdb_jelolt/teszt_bont.py`). Az alap-commiton a tesztet nem futtattam; azt, hogy ott nem ez a két hely bukna, az adatdiffből következtetem (mindkét cella ebben a körben változott).

**Adattáblák sorszáma a tartományban:** `bdb_forras_jelolt.tsv` 22 483 → 22 455 (−28; mind a 28 kikerült sor helyén a javítás ma a szövegben áll, a bontás a jelentésben és a commitban), `javitosor_ok.tsv` +3, `szotar_hu_javitas.tsv` +3 −1; a többi 0. A main-hez mért Δ-t nem néztem (a korábbi kör tárgya).

**Megjegyzés (nem ELTÉRÉS):** a `naplok/F241_KI23_9_atado_2026-12-24.md` magát irányadónak mondja, de az „adatmunka commitolatlanul a VPS-en áll” mondata a 77fdde260 óta nem igaz.

**NEM ELLENŐRZÖTT:** az L11-SORREND 9173 / 9436 / 9427 számai; az olvasói összevetés „0 romlott hely” állítása (az `osszevet.py`-t nem futtattam); a `teszt_beolvaszto.py` többi tesztje; a gyors és a teljes kapu.
