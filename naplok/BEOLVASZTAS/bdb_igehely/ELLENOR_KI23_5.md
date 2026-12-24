ELTÉRÉS: 7 tétel

# F241-KI23.5, független Opus-kör (BDB-igehelyek csere-listája)

- **Tartomány:** `af58be493..8d0ada9f7`. Tárgy: `naplok/BEOLVASZTAS/bdb_igehely/`, `dontesek/uj/f241-ki23-5-szal.md`; fő fájl a `csere/ki23_5.tsv` (9772 csere: 4905 angol, 4867 magyar).
- **Modell:** kért `opus`, tényleges `claude-opus-5-6`. Egyezik.
- **Környezet:** helyi munkafa `D:/Claude/Bible-Study/f241-c-ellenor`, csak olvasva; Sefaria: `D:/pardes_tanu/bdb/api` (8292 fájl); a proba9 csak `cat`-tal és `awk`-kal olvasva. A kontextus-kapu nem jelzett.
- **Saját szkriptek:** `D:/Claude/scratch/kapitany-fb3b42c6/ki23_5/ell/` (a C: betelése miatt oda költöztetve). A kódoló szkriptjeit nem futtattam, saját olvasót és illesztőt írtam.

**Mért lelet: tartalmilag rosszabb cserét (rossz vers, rossz szórend, rossz betű) nem találtam. A 164 soros rétegzett mintában 0 hiba van. 22 igehelysor viszont kettőzött könyvnevet hagy a szövegben („Jer Jer 8:2”).**

## Eltérések, súly szerint

### 1. KÖZEPES: 22 csere a könyvnév csonkja mellé írja a teljes könyvnevet
A szám jó, de az olvasó kettőzést lát. Példa, `#1152` H6912/5: ma `Gen 15:15Jer 8:2`, a csere után `Gen 15:15Jer Jer 8:2`; a Sefaria: `Gn 15:15 Je 8:2`.

A `#` a csere 0-tól számolt sorszáma a listában.

| Szócikk | Angol sor | Magyar sor | Mi marad a szövegben |
|---|---|---|---|
| H0251 | #75 (sz7) | #5108 | `Ze Zech 7:10` / `Ze Zak 7:10` |
| H0549 | #149 (sz3) | #5182 | `ct Song 4:8` |
| H1129 | #238 (sz6) | #5296 | `1 k 1Kin 7:1` |
| H1931 | #344 (sz25) | #5397 | `EC Eccl 1:17` |
| H1945 | #354 (sz2) | #5421 | `je Jer 22:18` |
| H3318 | #570 (sz4) | #5746 | `2 h 2Chr 26:20` |
| H3427 | #585 (sz10) | #5785 | `MI Micah 1:11` |
| H4191 | #732 (sz13) | #6042 | `EC Eccl 7:17` |
| H6666 | #1125 (sz10) | #6622 | `1k 1Kin 3:6` |
| H6912 | #1152 (sz5) | #6655 | `Jer Jer 8:2` |
| H7233 | #1203 (sz2) | #6721 | `ct Song 5:10` |

**Javaslat:** a `regi` mező vegye magába a csonkot (pl. `MI 1:11` → `Micah 1:11`), a tanúk maradhatnak. Teszt: az `uj` könyvneve előtt ne álljon könyvnév-csonk.

### 2. KÖZEPES: a `nyitott.tsv` nem a nyitott helyek névsora
- **48 sor oka „ELÁRVULT ÍTÉLET”**, ami gépi üzenet, nem tartalmi ok.
  - 33 helyen a cellában ma már a javasolt alak áll, köztük a D96-ban engedélyezett H0739 és H6607. Ezek nem nyitottak.
  - H4853/8 (9:36 → 23:36) nyitottként áll, pedig a csere a listában van (`#833`).
  - 9 helyen a régi alak áll, az új sehol, például H7580/4 (Joel 3:16), H6256/2 (1Móz 24:12), H4219/2 (Neh 7:70) és H5060/8 (Neh 7:73). Ez a 9 a H4853/8-at is tartalmazza. Ezek közül több vak ítélete „jó”; a kimaradás valódi oka az `igehely_osszes.tsv`-ben van, itt nincs kiírva.
- **Hiányzik, bár döntés szerint név szerint nyitott:**
  - H4671/7 (Hós 13:8 → 13:3) és H8382/5 (Én 5:2 → 4:2): `KI23_5_dontesek`, „név szerint NYITVA”.
  - H3190 (5Móz 5:25): a D86 44 helyéből az egyetlen nem írt.
  - H6213/15, H1931/13, H4758/5: csak a `csere/kimaradt.tsv`-ben állnak.
  - A 31 „a Sefaria kiírt szövege a mait írja” helyből 21 (20 szakasz) sem a `nyitott.tsv`-ben, sem más igehelycsere szakaszában nem áll: H1144/3 (kettő), H1875/4, H1908/7, H1961/11, H2086/2, H2851/2, H3063/11, H3588/20, H3947/12, H4046/5, H4679/2, H4829/2, H4940/7, H5594/3, H5930/3, H6327/3, H7184/2, H8179/3, H8382/4, H8487/3.
- **Sehol nem szerepel:** H1870/6 második `43:24`-e. A Sefaria ott `ד׳ הדרום v 24(×2)`, tehát mindkettő 40:24; a lista csak az elsőt javítja (`#323`), a cellában `40:24; 43:24` marad, magyarul is.

**Javaslat:** az elárvult sorok közül a rendezettek törlendők, a valóban állók valódi okot kapnak; a hiányzók felveendők. A H1870/6 második helye új jelölt.

### 3. KICSI: tanúidézet a szócikk másik pontjáról
- **H4735/4** (`#3361`, magyar `#8549`): az idézet `רעי מ׳`, de ez a Sefariában az 1Móz 13:7-nél áll. A javított ponton (1Móz 46:32, 34) a Sefaria `אנשׁי מ׳`-t ír. A csere a sorrendet jól fordítja, a `רעי` szó viszont ott maga hibás, így a tanú az új alakot nem igazolja. **Javaslat:** a sor nyitva, vagy a teljes alak (`אנשׁי מ׳`) külön, két tanúval.
- **H7704/19** (`#37`, magyar `#5056`): az idézet `sim.) Ru 2:2`, ami nem a Mik 2:4-et igazolja. A jó idézet ugyanabban a fájlban: `Mi 2:2, 4`. A csere maga jó.
- **H4803/7** (`#15`, `#16`): az idézet a szócikk másik pontjáról való. **H2091/8** (`#39`), **H2574/2** (`#43`): az idézetben nincs benne a két fejezetszám (`28. 29`; `47, 48`). A cserék jók.

### 4. KICSI: a régi alak próbája 88 angol szórendsornál nem a sor saját versén futott
A próba a javítás előtti (rossz) hivatkozást, vagy egy másik hivatkozást nézett meg. A nem rövidített sorokat a helyes versen újramértem: egynél változik az eredmény.
- **H8609/3** (`#1415`, magyar `#7015`): `hibas::Préd 3:6::gepi`, de a szó a Préd 3:7-ben áll, és ott a régi `לתפור עת` szósor is megvan (`ועת לתפור עת לחשׁות`). A helyes ítélet `nem_eldontheto`, kézi indokkal. A csere (`עת לתפור`) jó, a Sefaria is ezt írja.

**Javaslat:** a próba helye a cella végső állapotának hivatkozásából jöjjön; a H8609/3 kapjon kézi ítéletet.

### 5. KICSI: a zárt lista két H3051-sora túlmegy az egytanús engedélyen
A D86 helye az Ezsd 7:4 → Dán 7:4. A másik kettő (`5:14` → `Ezra 5:14`, `Ezra 5:28` → `Dan 5:28`, magyar párral négy sor) is egytanúsként, „D86” címkével áll az `egyenkent_atnezett.tsv`-ben. Engedély nem is kell hozzájuk, mert a Sefaria ugyanott kiírja: `יהיבת 5:28; 7:12, 27; 3 mpl. ויהיבו Ezr 5:14`.
**Javaslat:** SEFARIA_BDB + vers tanúval menjenek; a zárt lista 140-ről 136-ra csökken, új lenyomattal.

### 6. KICSI: a mért tanúk vak számpárja két csoportnál másik csoporté
- `BDB_VERS_IGEHELY`: a jegyzékben 42/42 áll (csak IG44). Az IG44U saját mintája 15/17 volt; a két rossz helyet kihagyták, a többit a D96 engedi.
- `SEFARIA_BDB_SZOREND`: 50/50 (SZS, javasolt rend). Az erre hivatkozó 251 SZSH-sor saját mintái 48/50 és 49/50.

A sorok írhatók, mert mind egyenként igazolt (ellenőriztem: 251/251), de ezt sem a `MERES.md`, sem a jegyzék megjegyzése nem mondja ki.
**Javaslat:** egy-egy mondat a `MERES.md`-be és a `megjegyzes` mezőbe.

### 7. KICSI: a proba9 összevetése 28 „romló helyet” és 36 besorolatlan sort ír, az átadó erről hallgat
`proba9.log`: `romló hely: en 14, hu 14; besorolás nélkül: 36`. A szál szerződése 0 romlott helyet kér. Átnézve téves riasztásnak látom: többségük az IG2K csoport, amely a mű héber számozására vált. A proba9 táblájában 12 ilyen szócikket megnéztem, a Károli-vers mindnél a jó. Példa: H2940/4 az alapon tévesen az 1Sám 21:12-re, a csere után a 21:13-ra mutat.
**Javaslat:** a sorok kapjanak besorolást, hogy a 0 igazolható legyen.

## A nyolc kérdés

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 0 modell | OK | – | kért opus, tényleges claude-opus-5-6 |
| 1 rosszabb csere | ELTÉRÉS (1. tétel) | `csere/ki23_5.tsv` | `minta.py`: 164 angol sor, 0 tartalmi hiba. Egyenként: KEZI és KEZI44 29, IG44U 12, betűcsere 18, SZV 134, a 38 volt tiltólistás. `dup.py`: 22 kettőzött könyvnév |
| 1 H4148 sz4 | OK | `#727` | Sefaria: `in Proverbs, … חכמה ומ׳ 1:2, 7; 23:23`; a Péld 1:2-ben `חכמה ומוסר` áll. A könyvet a bekezdés eleje adja, a csere jó |
| 2 tanúmező | ELTÉRÉS (3., 5. tétel) | `#3361`, `#37` | `q.py`: minden Sefaria-idézet a saját szócikkében; 13 a szűk ablakon kívül, egyenként megnézve. TAHOT és Macula sehol nem számít két tanúnak |
| 2 kiírt szám | OK | – | `ig.py`: IG2, IG2H, IG2K, IG2SZ: az új szám az illesztett ponton ki van írva; a régi versben a szócikk szava egyik sornál sincs |
| 2 egytanús sorok | OK | `egyenkent_atnezett.tsv` | IG44 42 + H3051, IG44U (11 egytanús), BTS/BTV 14: engedélyezett csoportok; SZSH 251, SZ160 54, SZ7 1, SZ87 60 mind „igazolt” ítélettel |
| 3 régi alak | ELTÉRÉS (4. tétel) | `#1415` | `regi2.py`, `hely.py` |
| 3 kitalált ítélet | OK | `regi_itelet.tsv`, `vak/` | `vak.py`: 206 kézi ítélet mind visszakereshető (azonosító, kulcs, indok, válasz), 4 a gazdáé (H5262, H4803), indoka a Sefariával egyezik. Az indokok igehelyhez kötöttek, nem sablonosak |
| 4 fa-sorrendű lapok | OK | `vak/kerdoiv_*.md` | `fa.py`: 830 megmutatott versből 25 más sorrendű (22 beírt sor, 1 kontroll, 2 nem írt). Mind a 22 ítélete a valódi versrenddel is jó |
| 5 magyar cellák | OK (az 1. tétel kivételével) | – | `hszv.py`: 4867 magyar sorból 4848-nak azonos változású angol párja van; a 19 eltérőt elolvastam, jó. `kov.py`: a könyvöröklés miatt változó puszta számok közt nincs új rossz könyv |
| 6 foltok | OK | `folt/beolvaszt_egyenkent.patch` | Olvasással: csak a D86, D95, D96 mintaméretét és a `_HU` párt engedi. A zárt lista lenyomata egyezik (140 sor, `5e0d5177…`), a listával kölcsönösen fedi egymást. A 2594 `par=` jel mind létező, azonos szócikkű és szakaszú angol cserére mutat. Kerülőutat nem találtam |
| 6 számok | OK (l. 6. tétel) | `MERES.md` | mind az öt számpár egyezik a `szorend_meres.tsv`, `betu_meres.tsv`, `vak/eredmeny.tsv` értékeivel |
| 7 javítósorok | OK | `folt/szotar_hu_javitas.patch` | `jav.py`: a törölt sorok hatása a végső cellában áll. H1330 (Jer 18:13), H1612 (Én 7:9), H2389 (2Móz 32:11): a csere a jó, Sefaria és vers is ezt adja, a régi javítósor tévedett. H8415 sz9 igazítva, nem törölve |
| 8 nyitott sorok | ELTÉRÉS (2. tétel) | `nyitott.tsv` | `dup.py`, `p9.py` |
| 8 döntésfájl | OK / NEM ELLENŐRIZHETŐ | `dontesek/uj/f241-ki23-5-szal.md` | A 678 hely, a 38 jelölt és a kapitányi döntések tartalma egyezik a forrással. Az „Igen, minta után” idézetnek az átadón kívül forrását nem találtam |

## Kötelező ellenőrzőlista

| pont | eredmény | indok |
|---|---|---|
| Kiszűrt sorok | OK | 5 jelölt a `kimaradt.tsv`-ben: 2 kísérő és a 2 fő cseréje (nincs Sefaria-fájl), 1 tiltólistás (H6213/15) |
| Elavulás, darabszám | OK | mind a 9772 `cella_hash` és `k/n` jó, a saját visszajátszásomban 0 hiba |
| Nulla-diff hatóköre | OK | a saját végállapotom a proba9 mind a 66 621 BDB-cellájával bájtra egyezik. Más táblára ezt nem néztem |
| Adattáblák sorszáma | OK | az ág `adat/` és `konkordancia/` táblát nem érint (`git diff --stat`) |
| ⛔ és tilalmak | OK | nincs adatírás az ágon; a H6213/15 nyitva maradt |
| CI | NEM ELLENŐRIZHETŐ | PR nincs, CI-azonosítót nem kaptam |
| code-review skill | nem futott | a feladat a nyolc kérdésre szólt; a foltokat olvastam, a mérőszkripteket nem vizsgáltam |

## Minta és hibaarány
Mag: `random.Random(20261224)`, csoportonként rétegezve, 164 angol sor. Tartalmi hiba mindenhol 0.

| Csoport | Minta | Hiba | Csoport | Minta | Hiba |
|---|---:|---:|---|---:|---:|
| SZ2 | 22 | 0 | IG2 | 20 | 0 |
| SZS | 24 | 0 | IG2SZ | 10 | 0 |
| SZSH | 20 | 0 | IG2K | 8 | 0 |
| SZV | 10 | 0 | IG44 | 8 | 0 |
| SZ160 | 8 | 0 | KISERO | 14 | 0 |
| SZ87 | 8 | 0 | KOT | 12 | 0 |

A 164-ből 0 hiba kb. 2%-os felső határt ad (95%). Mellette teljes körű gépi próba: a 3805 Sefariával is mérhető szórendsorból 3787-nél az új rend az illesztett Sefaria-ablakban szó szerint áll; a 18 kivételt elolvastam, közülük csak a H4735/4 vitatható. A kettőzött könyvnév aránya 11 az angol és 11 a magyar igehelysorok közt (kb. 1,2%).

## Amit nem néztem meg
- A beolvasztó tesztjeit, az utómérést és a minőségőrt nem futtattam; a proba9 naplóját olvastam (124 teszt, 0 bukott, 0 elutasított).
- Azt, hogy a foltok a #1513 javított fejére ráillenek-e. Az átadó szerint újra illesztendők és tesztelendők.
- A `bdb_jel/` mappát (KI23.7), a négy számot, a lapokat és az olvasót.
- A magyar sorokból a szöveget csak géppel és az eltérőknél olvastam, külön rétegzett magyar minta nem volt.
- A rövidítéses szórendsorok közül a rossz versen próbáltakat a helyes versen nem mértem újra.
- Mellékesen: H6471/8 (`מ׳ חמישׁית`, a Sefariában `פ׳`) és H0113/3 (`ארון`, a versben `אדון`) betűhibája a sorrendcsere után is megmarad. Nem rosszabb a mainál; a H6471 a `nyitott.tsv`-ben sem áll.
