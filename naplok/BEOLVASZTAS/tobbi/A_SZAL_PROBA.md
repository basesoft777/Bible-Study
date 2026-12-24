# KI23.3 A szál — a teljes beírás próbamásolaton

**Lelet: a próbamásolaton 0 elutasított sor (LSJ 255/0, LXX 89/0), mind az 5 utómérés RENDBEN Sefaria-archívum nélkül, a négy szám rendben (lsj 255/255, lsj_uritett 652/652); az olvasói szövegben a Károli-számláló ismert kiesésén kívül 1 mondat változik (ISTENTISZT-001, G1941), ezért a „0 romlott hely” mérce nem teljesül maradéktalanul.** A minőségőr a beírás előtt és után is SÉRÜL.

`scope=teljes beírás eldobható klónokon (/tmp/…/alC/klon_p1, klon_p4) a claude/f241-ki23-3-szal ágon, a commitolt e147f37c6 és a még nem commitolt szál-fájlok | forras=proba_beiras.py, olvaso_osszevet.py, a lent megnevezett eszközök | ts=2026-12-24` · mérte: claude-sonnet-5-6

## 1. A beírás számai

| lépés | eredmény |
|---|---|
| LSJ-csere (közös beolvasztó, `lsj`) | 255 cella, elutasított 0 |
| LSJ-kiürítés (saját sornapló, `lsj_uritett`) | 652 cella |
| `lsj_forras_javitas` `modul_hash` | 907 sor (652: `e3b0c44298fc1c14`; 255: az új cella hash-e) |
| LXX-csere (közös beolvasztó, `lxx`) | 89 cella, elutasított 0, 23 Macula-fájl |
| híd (`lxx_hid`) | 2 sormódosítás |
| versmegfeleltetés javítótáblája | 436 sor törölve, a fő tábla nem változik |
| Károli-kereszthivatkozás (`karoli_kh`) | 13 732 művelet (11 080 törlés, 2 652 beszúrás); 23 979 adatsor, 13 132 forrásvers |
| `mert_tanuk.tsv`, `tanuk.tsv` | a `PERSEUS_XML` sora és az `LXX_OS` tanúsor (család `lxx`, `gepi`) a foltban |

- **Utómérés** (`--archivum-nelkul`): `lsj`, `lsj_uritett`, `lxx`, `lxx_hid`, `karoli_kh` mind RENDBEN. A `lsj` és az `lxx` 59 Sefaria-idézetét archívum híján nem keresi vissza (név szerint kiírja).
- `versmegf_zar.py --ellenoriz`, `lsj_forras_javit.py --ellenoriz`, `teszt_sornaplok.py`: rendben.
- **Determinizmus:** két független futás minden fájlja bájtra azonos, kivéve a naplók `alap=` mezőjét (a klónok commitja más).
- **Megállás:** beírt fán és módosított táblán „ÁLLJ”, semmi nem íródik.
- **Visszavonás:** `beolvaszt.py visszavon` a `lsj_uritett-00001`, `lsj-00001`, `lxx-00001` sorra 0 elutasított. A sornaplók teljes visszavonása bájtra az alapot adja (`teszt_sornaplo.py`, beírás utáni mód). LSJ-visszavonás után a `lsj_forras_javitas` érintett `modul_hash`-ét is vissza kell állítani.
- A main Károli–Strong (`Karoli_Strong_*`) egyetlen fájlja sem változik.

## 2. Ellenőrzések

| ellenőrzés | beírás előtt | beírás után |
|---|---|---|
| `adatvedelem_tesztek.py` (`GITHUB_ACTIONS=true`) | — | 13 lépés, 0 bukott |
| 46 további CI-teszt (lapgen- és elszámolás-tesztek nélkül) | 45 zöld, `lapgen_teszt_kapu.py` kód 2 | azonos |
| `ellenoriz.py` | RENDBEN 35, SÉRTÉS 0 | RENDBEN 35, SÉRTÉS 0 |
| `folt_kapu.py --alap <a beírás előtti commit>` | — | RENDBEN |
| `teszt_sornaplo.py` | 10/10 | 10/10 |
| `minoseg.py ellenoriz --lanc lsj` | SÉRÜL: M2 3, M4 3, M5 3768 | SÉRÜL: M2 4, M4 9, M5 3768 |

A minőségőr két növekménye:
- **M2 +1:** `Karoli_kereszthivatkozasok.tsv`, 4 megváltozott kulcs nem egyedi. Ez a 4 kettőzött sor törlése; a kulcsképzés kettőzött sorokat nem tud soronként naplózni.
- **M4 +6:** a `karoli_kh`, `lsj`, `lsj_uritett`, `lxx`, `lxx_hid`, `tobbi`, `versmegf_javitas` láncnak nincs vak mintája; a `lsj` alapon futó „nincs naplózott változás” jelzése eltűnik. Független ítélő kell hozzá.

Az igazolt hivatkozás (BDB 146023 → 146483, Thayer 55489 → 55489) és az M1, M3 nem változik.

## 3. Olvasói szöveg előtte/utána

`python naplok/BEOLVASZTAS/tobbi/olvaso_osszevet.py --elotte <beírás előtti fa> --utana <beírt fa> --ki <mappa>` (a kimenet a „romlott hely: 1” sorral és 1-es kóddal zárul).

| réteg | vizsgált | eltérő |
|---|---|---|
| olvasó LSJ-blokkja (907 érintett Strong) | 907 | 0 |
| `pardes.db` `lsj` tábla | 5 522 | 0 |
| LSJ-javítótábla jelzései (lapgen) | 1 024 | 0 |
| Macula-token görög Strongja a javítósegéden át | 475 911 | 0 |
| `lxx_bridge` | 3 298 | 0 |
| `tanulmany_kinyer.versmegfeleltetes` (`proveniencia` nélkül) | 23 204 | 0 |
| Károli-lista versenként (`lekerdez` lánca és lapgen) | 13 132 | 0 |
| **lexikonlap LSJ-hivatkozásmondata** | 9 motívum | **1** |
| „nem megerősített, kihagyva” számláló (ismert) | 6 723 vers | 11 076 sor → 0 |
| nyers cellát olvasók (ismert) | 5 522 | 68 |

**Lexikonlapok.** A 9 lapot mindkét fán generáltam (`general.py --cel lexikon`, a klónban a befagyasztás feloldva). Pontosan 9 sor tér el, a `KIZARASOK` mellékletek azonosak. `MENNY-001` nem változik.

- **8 sor, ismert változás:** eltűnik a „MEK 00161 nem erősíti meg” mondat: ALVIL-001 (26 sor, 19 igehely), ANTROP-001 (5, 3), HODIT-001 (2, 2), KIRALY-001 (2, 2), TEREMT-001 (16, 11), TEREMT-002 (7, 2), HAMART-001 (5 hely 8 utalása), ISTENTISZT-001 (5 hely 7 utalása). A listák nem változnak.
- **1 sor, döntést kér (ISTENTISZT-001, G1941):**
  - előtte: „az összetett ige LSJ-szócikke az alapigéhez irányít (καλέω …) … az alapige LSJ-szócikke a rokon szavaknál áll (alább): G2564.”
  - utána: „a motívum saját szavaihoz nincs LSJ-sor (forrás: a lexikon szótári hivatkozástáblája); LSJ-szócikk a rokon szavaknál (alább): G2564.”
  - Ok: a G1941 cellája csonkból teljes Perseus-szócikk lett, ezért a régi mondat hamissá válna. Az új mondat igaz, de a `lexikon_hivatkozasok.tsv`-ben nincs G1941 LSJ-sor, pedig a szótárban már van teljes szócikk.

**Nyers cellát olvasók (ismert).** `szo_eredet.lsj_fej_zarojel` 32 Strongon ad mást (lista: `A_SZAL_ESZKOZOK.md` 4.). `lsj_csonk` 36 Strongon változik (36 → 0); ezek közül csak a G1941 áll `elofordulasok`, `motivumok` vagy `lexikon_hivatkozasok` táblában.

## 4. A négy szám

`python eszkozok/azonossag/teszt_azonossag.py --negy-szam <lánc>` a beírt fán:

| lánc | angol | magyar | cikk | olvasó |
|---|---|---|---|---|
| `lsj` | 255/255 | 0/0 (`-` 255: nincs magyar réteg) | 0/0 (`-` 255) | 255/255 |
| `lsj_uritett` | 652/652 | 0/0 (`-` 652) | 0/0 (`-` 652) | 0/0 (`-` 652: az olvasó nem ad blokkot) |

Mindkettő 1-es kóddal zárul a minőségőr miatt. Az LXX és a KH táblája nincs a mérő tábláin, ezért ott négy szám nem mérhető.

## 5. Futtatás a közös írónak

1. Perseus-ellenőrzés a helyi gépen (PerseusDL/lexica@`1c34cdf756c63cf37db61bd366d733431dbd7aa0`, 27 XML; csak összevet, nem ír):
   `python naplok/BEOLVASZTAS/tobbi/szaraz_proba.py lsj --perseus D:/Claude/scratch/perseus_lexica_1c34cdf/CTS_XML_TEI/perseus/pdllex/grc/lsj --ellenoriz`
2. Előfeltételek (nem ír): `python naplok/BEOLVASZTAS/tobbi/proba_beiras.py`
3. Beírás és gépi ellenőrzés: `python naplok/BEOLVASZTAS/tobbi/proba_beiras.py --ir`
4. Teljes utómérés Sefaria-archívummal, láncanként: `python eszkozok/beolvaszto/beolvaszt.py utomeres naplok/BEOLVASZTAS/<lánc>/naplo.tsv`
5. `python eszkozok/adatvedelem_tesztek.py`, majd az `olvaso_osszevet.py` a 3. pont szerint.

Feltételek:
- A fa commitolt legyen, és teljes git-történetű (a `kh_eszkozok.patch` a nyers HunKar-táblát a git-objektumból olvassa).
- A naplók `alap=` mezője a futtatás HEAD-je, illetve a listák alap-commitja. Ezeknek az összeolvadás után is elérhetőnek kell maradniuk, mert az utómérés és a négy szám a git-történetből olvas.
- A `kk4.patch` a `ff31c1e48` generátor-őrére épül.

Foltok (`folt/`, a vezérszkript alkalmazza): `a_tanuk.patch` (tanúsorok és a `test_y4` kivételsora), `a_sornaplok.patch` (`SAJAT_SORNAPLOK`, `teszt_sornaplok.py`), `a_folt_kapu_teszt.patch` (üres javítótábla), `a_readme.patch` (két README), `kk4.patch`, `kh_eszkozok.patch`, `a_kereszthiv.patch` (`teszt_kereszthiv.py`), `a_elszamolas.patch` (`elszamolas.py`, tesztje), `a_sema.patch` (SEMA 2.75, `karoli_kh_szuro.py` docstring).

A beírás után nem futtatható újra: `eszkozok/f17/macula_futtat.py` (felülírná az LXX-cserét) és a `karoli_kh_mek.py osszevet` a rövidített táblán.

## 6. Nyitott helyek

**A négy motívum szavai** (`HAMART-001`, `ISTENTISZT-001`, `TEREMT-001`, `ANTROP-001`; `elofordulasok`, `motivumok`, `lexikon_hivatkozasok` görög és héber Strongjai): **egyetlen nyitott LSJ- vagy LXX-hely sem esik rájuk.**

A generált lapjaikon rokon szóként vagy szólistában előforduló nyitott helyek:

| lap | LSJ nyitott | LXX nyitott (a Strong régi vagy új értéke áll a lapon) |
|---|---|---|
| HAMART-001 | G0095, G4720 | `μόσχους` G2353→G3448 (42 hely), Jób 12:23 `ἀπολλύων` G0623→G0622 |
| ISTENTISZT-001 | — | `ἄγω`-alakok G0033→G0071 (41 hely), `ἀνοίξει` G0457→G0455 (Ez 46:12, Jób 11:5, 12:14, 41:14) |
| TEREMT-001 | G4195 | `ἀνοίξει` G0457→G0455 (ugyanaz a 4 hely) |
| ANTROP-001 | — | — |

**LSJ, 104 nyitott** (`lsj_zaras.tsv`, `allapot=nyitott`):
- nincs szócikk (80): G0090 G0095 G0117 G0147 G0230 G0274 G0493 G0625 G1102 G1179 G1302 G1416 G1490 G1499 G1509 G1513 G1527 G1536 G1676 G1895 G1926 G1966 G2008 G2131 G2148 G2363 G2495 G2534 G2543 G2544 G2945 G2956 G3078 G3363 G3465 G3488 G3532 G3564 G3764 G3851 G3951 G4194 G4195 G4539 G4555 G4565 G4569 G4613 G4681 G4720 G4736 G4770 G4809 G4947 G5019 G5024 G5090 G5114 G5116 G5124 G5126 G5129 G5161 G5174 G5181 G5184 G5190 G5192 G5211 G5328 G5359 G5371 G5372 G5376 G5378 G5402 G5403 G5405 G5410 G5435
- gépi lemma-egyezés (13): G0471 G0858 G0925 G1174 G1452 G2082 G2277 G2655 G3391 G3660 G4275 G4517 G4668
- pontos döntés (8): G1390 G1650 G2046 G2442 G3555 G4556 G4833 G5315
- kézi lemmaváltozat (1): G4483
- szülő-döntés (2): G2102 G3305

**LXX, 145 nyitott:** a `lxx_kiserolap.tsv` azon `xml_id`-i, amelyek nincsenek a `lxx_irhato.tsv`-ben. A híd emiatt 30 sorban tér el a teljes javítástól.

**Egyéb:**
- A teljes Perseus-ellenőrzés és a teljes, Sefaria-archívumos utómérés nem futott.
- Lapgen és lapgen-teszt nem futott.
- Az `URES_CELLA.md` szerint a kiürített szavak közül a G0076, G2591, G2653, G4191 (HAMART-001) és a G4590 (ISTENTISZT-001) kiadott lapon csak szólistában vagy táblasorban áll.

## Javítások az ellenőr után

**Lelet: a javított munkafa friss klónján a beírás 0 elutasított sorral és 5 RENDBEN utóméréssel lefutott (9 folt), de a beírás tartományán a CI E56 szabálya HIBA (a lapszintű hibaszám-mérés elavul, újramérés kell); beírás nélkül ugyanez a tartomány 0-s kóddal zárul.**

`scope=eldobható klón a claude/f241-ki23-3-szal ágon (15605b54c + a még nem commitolt javítások, klónbeli commit 16aa165dc, beírás után 0d787aa92) | forras=proba_beiras.py, a lent megnevezett tesztek, teszt_azonossag.py --negy-szam, futtat.py | ts=2026-12-24` · mérte: claude-sonnet-5-6

| mérés | eredmény |
|---|---|
| `proba_beiras.py --ir` | kód 0, 3 p 25 mp; LSJ 255/0, kiürítés 652, `modul_hash` 907, LXX 89/0, híd 2 művelet, versmegf 436, KH 13 732 művelet |
| utómérés (5) | RENDBEN; a `SEFARIA_BDB` idézet-visszakeresés kimaradt (nincs tanúarchívum) |
| `adatvedelem_tesztek.py` (`GITHUB_ACTIONS=true`) | 13 lépés, 0 bukott, 0 hiányzik |
| `teszt_sornaplok.py`, `teszt_sornaplo.py` | 10/10, 11/11 |
| `teszt_azonossag_egyseg.py` | 79 OK (4 kihagyva) |
| `teszt_beolvaszto.py` | 106 teszt, 0 hiba |
| `teszt_lsj_forras_javit`, `teszt_karoli_kh_mek`, `teszt_versmegf_javitas`, `teszt_folt_kapu` | 27, 67, 55, 60 OK |
| `teszt_karoli_kh_gyanus`, `teszt_szo_eredet`, `teszt_proba_beiras` | 3, 20, 3 OK |
| lapgen: `teszt_kereszthiv`, `teszt_szocikkek`, `teszt_vaz`, `teszt_lxx`, `teszt_regresszio` | 49, 45, 4 (2 kihagyva), 23, 35 OK |
| `teszt_elszamolas.py` | 4 HIBA, visszaellenőrzés 1789 eltérés: beírás előtt és után azonos (a head-en is bukik) |
| `ellenoriz.py` | RENDBEN 35, SÉRTÉS 0 |
| négy szám, `lsj` | angol 255/255, olvasó 255/255 |
| négy szám, `lsj_uritett` | angol 652/652, olvasó 0/0 (`-` 652) |
| minőségőr | SÉRÜL: M2 4, M4 9, M5 3768 (a 2. szakasz „beírás után” oszlopával azonos) |
| `futtat.py`, `8f7d92b36`..beírt fej | E26 0 találat; **E56 HIBA 1** (F1: elavult a mérés) |

Valódi adatos ellenpéldák a beírt klónon (régi őr → új őr, kilépési kód):

| eset | régi | új |
|---|---|---|
| `karoli_kh/naplo.tsv` törölve, 100 sor kivéve a KH-táblából | 0 | 1 |
| `lxx_hid/naplo.tsv` törölve | 0 | 1 |
| G0026 cella kiürítve + 653. naplósor | 0 | 1; a négy szám angol 652/653 (a régi `naplo.py`-vel 653/653) |

Nem futott újra: `olvaso_osszevet.py` (a négy újragenerált listában csak az `indok`, ill. a `szoveg` oszlop változott, adatoszlop nem), a 2. szakasz „46 további CI-teszt” köre, a Perseus-ellenőrzés, a Sefaria-archívumos utómérés.

**A kapitány döntésére vár:**

- **G1941 mondata (ISTENTISZT-001).** A 3. szakasz szerinti 1 romlott hely változatlan.
- **5 hibás előtagú cella:** G1920 (ἐπιγενν-γίνομαι), G1921 (ἐπιγενν-γῑνώσκω), G2607 (καταγηρ-γῑνώσκω), G4266 (προγεωργ-γίνομαι), G4267 (προγεωργ-γῑνώσκω). Az előtag más szóé (helyesen ἐπι-, κατα-, προ-); a javítótáblán át ma is így látszik, a beírás a forrásadatba viszi. Hogy a Perseus-XML-ben is így áll-e, nincs ellenőrizve.
- **G0211 és G2436 jelzése** (`MERES.md`: „a jelzés ellenőrizendő”): a két sor a 255 között, a jelzéssel együtt kerül be.
- **A „MEK nem erősíti meg” mondatok eltűnése** (8 lap; az ellenőr nem talált rá döntést).

## 7. Leltárlisták

A `lxx_fogyasztok.tsv` (13 sor) és a `versmegf_helyek.tsv` (74 sor, 22 fájl) újragenerálva: sorszám-eltolódás és az azóta bekerült hivatkozások. A `szaraz_proba.py lxx|versmegf|kh --ellenoriz` 0 eltérést ad.

## G1941 (ISTENTISZT-001): kapitányi döntés és a hiányzó sor oka

A kapitány 2026-12-24-i üzenete: „az új mondat elfogadott, mert igaz, a régi hamissá válna; ez nem romlott hely, hanem névvel megadott, várt változás” (DT-F241ka233a). Az `olvaso_osszevet.py` ezt az egy mondatot név szerint várt változásnak veszi; más új szöveg ugyanott továbbra is romlott hely.

**Miért nincs G1941 LSJ-sor:** a régi LSJ-cella pótszöveg volt („ἐπικαλεìομαι Middle voice from G1909 and G2564”), nem volt mire hivatkozni; LSJ-sora csak az alapigének, a G2564-nek van. **Egy sor nem pótolja:** az `adat/lexikon_hivatkozasok.tsv` LSJ-sora mellé az `adat/forditasok.tsv` `forditas_hu` sora (magyar fordítás) is kell, különben a lapon „fordításra vár” jelenik meg (`lexikon_general.py`, a `FORDITASRA_VAR` ág). A két sort ez a szál nem írja.

`scope=adat/lexikon_hivatkozasok.tsv, adat/forditasok.tsv (LSJ-sorok), konkordancia/LSJ_teljes.tsv G1941, eszkozok/lexikon_general.py | forras=manual (grep, awk, kódolvasás) | ts=2026-12-24`
