# A KJV szavankénti Strong-rétegének licence és tiszta forrása — felmérés (F271)

**Mért lelet:** 0 igazoltan nyílt licencű (PD, CC0, CC BY), Strong-címkés KJV létezik. Minden nyomon követhető példány a CrossWire KJV-moduljára megy vissza, és annak címkéje „GPL”. Saját tiszta adatból egy egyszerű, betanítás nélküli módszer a mintán (Jónás 1–2, Márk 1; 72 vers) a mai réteg 890 címkéjéből 616-ot ad vissza azonos Strong-számmal. Ez **69,2%**. Ahol mindkettő címkéz, az egyezés **93,1%** (616 / 662). A minta 1 659 KJV-szavára vetítve a gépi módszer 843 szónak ad Strong-számot (**50,8%**), ebből 616 egyezik a maival (37,1%). Összevetésül: a mai réteg maga 890 szót címkéz (53,6%).

*Alap: `cc264edf`. Értelmezés, nem jogi vélemény. A szerkesztő szava: „tisztázzuk a licenszet a kjv kell” / „Igen, most” (2026-12-07, chat az integrátoron át).*

Amit nem mértem újra, mert megvan: az eBible-csomag és a `KJV_Strongs_teljes.tsv` bájtra azonossága (`naplok/KJV_SZOVEG_M0.md` 1. pont, 349 308 címke). Az eBible-oldalak hallgatása a címkékről (`naplok/FORRASKIVEZETES_M0.md` 6. pont). A licencsorok: `adat/licencek.tsv` `KJV_Strongs_teljes`, `KJV_teljes_szoveg`. A döntések: DT-F42d, DT124, DT126 (🟡 nyitott), DT210, DT212.

## 1. A mai réteg eredete és licence

### 1.1 Elsődleges források, szó szerint

**CrossWire `kjv.conf`** (a modul konfigurációja, a GPL-jelölés helye). A fájl ma bájtra azonos a 2026-10-05-ivel.
*proveniencia: scope=kjv.conf teljes | forras=https://www.crosswire.org/ftpmirror/pub/sword/raw/mods.d/kjv.conf, sha256=a9d97ba99e04722fe516327ca5fbda13498b554ecb972b11007467323d71608c (azonos a `licencek.tsv` 2026-10-05-i hash-ével) | ts=2026-12-07T07:18:18Z (HTTP Date)*

- `Description=King James Version (1769) with Strongs Numbers and Morphology  and CatchWords`
- `DistributionLicense=GPL`
- `TextSource=https://gitlab.com/crosswire-bible-society/kjv`
- `Version=3.1`, `SwordVersionDate=2023-07-19`
- About: „The rights to the base text are held by the Crown of England.”
- About: „The Strong's numbers in the OT were obtained from The Bible Foundation: http://www.bf.org.”
- About: „The NT Strong's data was obtained from The KJV2003 Project at CrossWire: http://www.crosswire.org.”
- About: „It is in this spirit that we in turn offer the KJV2003 Project text freely for any purpose.”
- About: „Any copyright that might be obtained for this effort is held by CrossWire Bible Society © 2003-2023 and CrossWire Bible Society hereby grants a general public license to use this text for any purpose.”
- `Copyright`-elem a fájlban nincs.

**CrossWire wiki, „CrossWire KJV”** (a modul karbantartói oldala). Ez új a repóban.
*proveniencia: scope=wiki.crosswire.org/CrossWire_KJV, a licenc- és Strong-mondatok | forras=https://wiki.crosswire.org/CrossWire_KJV, a lekért HTML sha256=3a7c52ed69bd6e427aaad151cc89496da8c27d4b9e47495a90cac52d2174e686 | ts=2026-12-07T07:21:55Z*

- „Currently the files kjv.conf and kjva.conf used to contain the following key: DistributionLicense=General public license for distribution for any purpose”
- „This form of words did not match any of the defined options listed in Copyright & Licensing related elements.”
- „We should change this to one of the specified items. Modules version 3.1 and thereafter now has DistributionLicense=GPL.”
- „The tagging of Strong's numbers to the NT text is a unique effort of our KJV2003 project – Copyright © 2003-2023 The CrossWire Bible Society.”
- „The Strong's numbers in the OT are from The Bible Foundation.”

**CrossWire wiki, a conf-mezők leírása:**
*proveniencia: scope=DistributionLicense sor | forras=https://wiki.crosswire.org/DevTools:conf_Files | ts=2026-12-07 (WebFetch, az oldal utolsó szerkesztése 2025-05-02)*

- „Use one of these strings verbatim. The actual copyright and/or license information is held in other elements.”

**A forrásrepó (GitLab, crosswire-bible-society/kjv):** a projekt licencmezője üres, a fájllistában nincs LICENSE vagy COPYING. Az OSIS-fejlécben (`kjv.osis.xml`) nincs `<rights>`-elem.
*proveniencia: scope=projekt-metaadat és fájllista, az OSIS első 20 000 bájtja | forras=https://gitlab.com/api/v4/projects/crosswire-bible-society%2Fkjv (license: null; fájlok: README.md, kjv.conf, kjv.osis.xml, kjva.conf, kjva.osis.xml, kjvdc.conf, kjvdc.xml, kjvfull.xml, kjvfull2kjva.sh) | ts=2026-12-07T07:18:45Z*

**eBible copr.htm** (a mi csomagunk kiadója). Mai állapota: az oldal dátuma 2026-11-15, a 2026-10-02-i idézetekkel egyezik.
*proveniencia: scope=copr.htm teljes | forras=https://ebible.org/eng-kjv/copr.htm | ts=2026-12-07 (WebFetch)*

- „Public Domain” (címke)
- „This royal decree has no effect outside of the UK, where this work is firmly in the Public Domain.”
- „You may copy the King James Version of the Holy Bible freely.”
- „…courtesy of the Crosswire Bible Society…” (töredék)
- A Strong-számokról, eredetükről és licencükről egy szó sincs. Ugyanez igaz a `details.php?id=eng-kjv` oldalra (WebFetch, 2026-12-07).

**Bible Foundation (bf.org):** a kezdőlap tartalma nem olvasható, licenc- vagy jogi nyilatkozatot nem találtam. **Nem igazolt.**
*proveniencia: scope=http://www.bf.org kezdőlap | forras=WebFetch | ts=2026-12-07*

### 1.2 Az eredet: a mi rétegünk a CrossWire-modulé

A mintán szóról szóra összevetettem a CrossWire forrását a mi táblánkkal (1Móz 1:1–4). A `<w>`-elemek száma és Strong-sorrendje azonos: 34 / 34. Ahol a CrossWire egy szóhoz két számot ad (pl. „created”: H0853 + H01254), ott a mi táblánk a másodikat tartja meg.
*proveniencia: scope=1Móz 1:1–4 | forras=gitlab.com/crosswire-bible-society/kjv/-/raw/master/kjv.osis.xml (0–20000. bájt) + konkordancia/KJV_Strongs_teljes.tsv | ts=2026-12-07T07:18:45Z | manual: kézi összevetés a repón kívül, nem a repó lekérdezőeszközével*

Ez a DT-F42d „valószínű, nem bizonyított” eredetét megerősíti. A mintán az eBible-címkék a CrossWire-modul címkéi. A teljes Bibliára ezt nem mértem: a teljes OSIS-fájl letöltése engedélyköteles lett volna.

### 1.3 A GPL a címkékre vagy a modulra vonatkozik?

Értelmezés, nem jogi vélemény. A források szerint a kérdés három rétegre bomlik.

1. **A „GPL” egy címke, nem a licenc szövege.** A wiki szerint a 3.1 előtti bejegyzés „General public license for distribution for any purpose” volt. Ezt azért cserélték a „GPL”-re, mert nem illett a megengedett értékek közé. A mezőleírás szerint a tényleges jogi információ „other elements”-ben áll, ez pedig az About-szöveg: „grants a general public license to use this text for any purpose”. A szöveg tehát inkább megengedő (bármilyen célra), mint a GNU GPL feltételrendszere. A formális mező viszont ma GPL, és a kettő ellentmond egymásnak. Ezt csak a jogtulajdonos tudja feloldani.
2. **Az ÚSZ-címkék:** a CrossWire kifejezetten a sajátjának mondja őket („a unique effort of our KJV2003 project – Copyright © 2003-2023”). A licencük az, amit a CrossWire ad, tehát a fenti kettősség.
3. **Az ÓSZ-címkék:** a Bible Foundationtől származnak. A CrossWire saját szerzői jogot csak „this effort”-ra, a KJV2003-ra mond, a Bible Foundation jogairól nem nyilatkozik, és a bf.org licence nem igazolt. A CrossWire válasza tehát az ÓSZ-felet nem feltétlenül rendezi.

A szöveg maga közkincs (DT210), ezt a kérdés nem érinti. A mai `licencek.tsv`-sor (`tisztazatlan`) és a DT124 olvasata („a címkeréteg GPL”) óvatos alapként helytálló. A javaslat a 4. pontban áll.

## 2. Van-e nyílt licencű, Strong-címkés KJV?

**Nincs igazolt.** Élő lekérés, 2026-12-07, elsődleges forrásból (WebFetch és a GitHub/GitLab API).
*proveniencia: scope=8 jelölt és 4 további repó (a tábla 9 sora) | forras=a lent megnevezett URL-ek, WebFetch és GitHub API, egy háttér-ügynök lekérése; jelöltenkénti időbélyeg és hash nincs rögzítve | ts=2026-12-07 | manual: nem a repó lekérdezőeszköze futott, a lekérés kézi vezérlésű webes olvasás volt*

| Jelölt | Mit tartalmaz | Licencmondat szó szerint | Ítélet |
|---|---|---|---|
| STEPBible-Data (github.com/STEPBible/STEPBible-Data) | TAHOT, TAGNT, TTESV (ESV); **KJV nincs**, csak verzifikációs alapként | „Data created for www.STEPBible.org, available to other projects under CC BY 4.0” | nyílt, de nincs KJV |
| OpenScriptures (api.github.com/orgs/openscriptures/repos) | 8 repó (morphhb, strongs szótár …); **KJV nincs** | — | nincs KJV |
| Berean / BSB (berean.bible/terms.htm) | BSB és Majority Bible, Strong-gal; **KJV nincs** | „The Berean Bible and Majority Bible texts are officially dedicated to the public domain as of April 30, 2023.” | nyílt, de nincs KJV |
| Bible Foundation (bf.org) | az ÓSZ-címkék forrása | nem olvasható | **nem igazolt** |
| Strong-konkordancia, 1890 (archive.org/details/exhaustiveconcor1890stro) | szkennelt oldalak, rossz OCR; szerkezetes adat nincs | a metaadatban licencmező nincs | **nem igazolt**, adatkészlet nincs |
| scrollmapper/bible_databases (sources/en/KJV/README.md) | a CrossWire-modulból; a kimenetből a Strong-számok kivéve | „**License:** GPL” | GPL |
| eBible eng-kjv2006 (ebible.org/eng-kjv2006/copyright.htm) | „with Strong's numbers added” | „…where this work is firmly in the Public Domain.”; „courtesy of the Crosswire Bible Society and eBible.org” | a kiadó PD-t mond, a címkék CrossWire-eredetűek: a címkékre **nem igazolt** |
| Clear-Bible/Alignments (github.com/Clear-Bible/Alignments) | angol–héber/görög illesztés **csak BSB-re és YLT-re** | „All alignment data is licensed under a Creative Commons Attribution 4.0 International License.” | nyílt, de nincs KJV |
| kaiserlik/kjv, mattatanner/kjv_strongs, geiroffenberg/kjv_strongs_morph, luvlylavnder/bible-app-data | KJV, részben Strong-gal; forrás nincs megnevezve | licenc nincs, vagy forrás nélküli CC0-állítás (a luvlylavnder NKJV-t is tartalmaz, amely nem közkincs) | **nem igazolt** |

Következtetés: a nyílt, szavankénti címkézés (TAHOT/TAGNT, OSHB, BSB, Clear-illesztés) mind más szövegen van, nem a KJV-n. A KJV-re a nyílt út csak a saját előállítás (3. pont).

## 3. Előállítható-e a réteg saját, tiszta adatból?

### 3.1 A mérés

- **Bemenet (csak tiszta forrás):** a KJV-szöveg (`KJV_teljes_szoveg.tsv`, közkincs). A forrásvers Strong-számai: ÓSZ-ben a `Macula_heber_Jonas.tsv` (CC BY 4.0) és a `BSB_Strongs.tsv` (CC0), ÚSZ-ben a `TAGNT_kivonat.tsv` (CC BY 4.0), csak a TR-be tartozó szavak. A KJV→MT versszám a `Karoli_versmegfeleltetes.tsv`-ből jön (Jón 1:17 = MT 2:1, Jón 2:1–10 = MT 2:2–11). A tábla Jón 2:1-sora „újraellenőrizendő a teljes KJV-szövegen (N-F117c)” megjegyzést hordoz; a mintán az eltolás a szövegek szerint helyes, a teljes Bibliára a nyitott tétel érvényes. Az angol szó → Strong gyakorisági szótárat a BSB (ÓSZ) és a TAGNT-glosszák (ÚSZ) adják.
- **Módszer (egyszerű, betanítás nélküli):** minden KJV-szóhoz a forrásvers Strong-számai közül választ. Az „A” szint: a szó (archaizmus-normalizálás és tövezés után) benne van az adott Strong-szám glosszájában. A „B” szint: a szótár szerinti valószínűség ≥ 0,30. A kiosztás mohó, egy forrásszó legfeljebb annyiszor kerül kiosztásra, ahányszor a versben áll. A „the/a/an” címkézetlen marad, a KJV-réteg konvenciója szerint.
- **Mérce:** a mai `KJV_Strongs_teljes.tsv` (GPL-jelölésű), csak összevetésre, belső használatban. Nem tanítóadat. Egyezés: versenként a (szó, Strong-szám) párok multihalmazának metszete, a mérce szava a címkézett kifejezés utolsó szava.
- **Minta:** Jónás 1–2 (ÓSZ, 27 vers) és Márk 1 (ÚSZ, 45 vers), 1 659 KJV-szó, 890 mércecímke.

*proveniencia: scope=Jón 1–2 + Mk 1 (72 vers) | forras=konkordancia/KJV_teljes_szoveg.tsv, BSB_Strongs.tsv, Macula_heber_Jonas.tsv, TAGNT_kivonat.tsv, Karoli_versmegfeleltetes.tsv, mérce: KJV_Strongs_teljes.tsv @ cc264edf; szkript: a repón kívül, kjv_strong_minta.py sha256=666303477a19a8756a7e625bd6c5a44993f438ce44032794f2014d33c721da51 (felmérés-brief: kód nem kerül a repóba) | ts=2026-12-07*

### 3.2 Eredmény

| | ÓSZ (Jón 1–2) | ÚSZ (Mk 1) | Együtt |
|---|---|---|---|
| mércecímke | 258 | 632 | 890 |
| gépi címke | 321 | 522 | 843 |
| egyező | 194 | 422 | 616 |
| **lefedés** (egyező / mérce) | **75,2%** | **66,8%** | **69,2%** |
| KJV-szó a versekben | | | 1 659 |
| gépi címke a KJV-szavakra vetítve | | | 50,8% (843 / 1 659) |
| a mai réteg címkéje a KJV-szavakra vetítve | | | 53,6% (890 / 1 659) |

- **Megbízhatóság szintenként:** „A” szint (glossza-egyezés): 825 gépi címke, ebből 600 egyező, 46 eltérő, 179 olyan szón áll, amelyet a mérce nem címkéz. „B” szint (csak szótár): 18 gépi címke, ebből 16 egyező, 0 eltérő, 2 a mérce által nem címkézett szón. **Ahol a mérce is címkéz, az egyezés 616 / 662 = 93,1%.**
- **Érzékenység:** lazább küszöbbel (0,15) és 4 betűs előtag-egyezéssel a lefedés 69,7% (620 / 890), az egyezés gyakorlatilag nem változik. Az egyszerű módszer tehát kb. 70%-on telítődik.

### 3.3 Hibafajták (a mérce 274 el nem talált címkéje)

| db | Fajta | Példa | Javítható? |
|---|---|---|---|
| 185 | a szó nem kapott számot: a KJV szókincse eltér a modern glosszáktól | Jón 1:2 „cry” H7121 (BSB: call), Jón 1:4 „mighty” H1419 (great), Jón 1:4 „out” H2904 (hurl) | igen: a KJV teljes szövegén tanított statisztikus illesztés megtanulja a KJV-szó ↔ Strong párokat (a mércét nem használja) |
| 45 | ÚSZ: a mérce Strong-száma nincs a forrásversben, mert a TR-szöveg eltér, vagy a `TAGNT_kivonat` hiányos | Mk 1:2 „As” G5613 (TR ὡς, NA καθώς), „prophets” G4396 (a TR-alak hiányzik a kivonatból), Mk 1:6 „was” G2258 | részben: a teljes TAGNT TR-szavai és egy régi-szám táblázat (G2258 → G1510 stb.) |
| 18 | ÚSZ: a görög névmás-alak régi, külön Strong-száma | Mk 1:2 „my” G3450, „thy/thee” G4675, Mk 1:8 „you” G5209 | igen: kis szabálytábla (G1473 / G4771 + eset → régi szám) |
| 21 | rossz választás a vers jelöltjei közül | Jón 1:5 „ship” (mérce: H5600, a gépi más számot adott), Jón 1:14 „thee” (mérce: H577) | részben, az illesztéssel |
| 2 + 2 | ÓSZ-konvenció: H3212 a H1980 helyett, illetve H7945 (a kötőszó-előtag) | Jón 1:2 „go”, Jón 1:12 „sake” | igen: szabálytábla |
| 1 | tokenizálás | Mk 1:5 „Judaea” | igen |

**A többlet:** 181 gépi címke olyan szón áll, amelyet a mai réteg nem címkéz, például „unto” H413 (17×) és Jón 1:1 „came” H1961. Ezek többnyire nyelvileg helyesek, csak a mai réteg címkézési szokásától térnek el. A mi rétegünk ezért nem lesz bájtra azonos a mostanival, és nem is kell annak lennie.

### 3.4 Becslés a teljes Bibliára

A mért szám csak a mintára érvényes: két könyv három fejezetére, egy egyszerű módszerrel. A teljes Bibliára és a jobb módszerre **nem mértem**. Az irány:
- az egyszerű módszer mintabeli 69% / 93%-a kiindulópont;
- a 185 + 18 + 4 + 1 tétel szabályokkal és statisztikus illesztéssel (a teljes KJV-szövegen, a mérce nélkül) javítható; a várható javulás mértékét nem mértem, ez a következő lépés első mérése;
- a 45 ÚSZ-tétel egy része a teljes TAGNT-vel javul, más része (a TR és a TAGNT eltérése) kézi döntést kér.

## 4. Ajánlás

**Ajánlott út: saját Strong-réteg a KJV-re, tiszta forrásból** (KJV-szöveg PD, BSB CC0, Macula és TAGNT CC BY 4.0, Károli-versmegfeleltetés). Közben, a szerkesztő döntésére, egy levél a CrossWire-nek, ha a mai réteget meg akarjuk tartani.

- **Ár** (a ×1,7-es szorzóval):
  - illesztő és szabálytáblák, a teljes KJV-n: kb. 4 session-óra;
  - mérés a mércén (belső), a hibafajták második köre: kb. 2 session-óra;
  - adatsor, licencsor, olvasóbekötés: kb. 1–2 session-óra.
  - Összesen 7–8 nyers session-óra × 1,7 ≈ **12–14 session-óra**, 3–4 sessionben.
- **Haszon:**
  - a `vers.kjv` és a `biblia.kjv` Strong-rétege a fizetős kiadásban is használható a CrossWire engedélye nélkül; a KJV-szöveg feltétele marad: az Egyesült Királyságban a nyomtatás és az import a Korona engedélyéhez kötött (`licencek.tsv` `KJV_teljes_szoveg`: `kereskedelmi=feltetelesen`, „kereskedelmi UK-kiadás előtt jogásznak átnézni”);
  - a réteg a projekt saját adata, kötelező megjelöléssel: a Macula (© Biblica, CC BY 4.0), a TAGNT és a TAHOT (STEPBible, CC BY 4.0), a versmegfeleltetésen át a lxx-morph (© Seth Kushniryk, CC BY 4.0);
  - a GPL-kérdés a kiadásból kikerül.
- **Ára még:** a réteg nem lesz azonos a maival. A mintán az egyszerű módszer a mai címkék 69%-át adja vissza; a cél és az elfogadási küszöb a következő brief kérdése.
- **Átmenetileg, munka nélkül:** a `biblia.kjv` szövege (közkincs, DT210) Strong-szavak nélkül már most kiadható. A `vers.kjv` a saját rétegig kimarad.

**Kell-e levél a CrossWire-nek?** A saját úthoz nem kell. A mai réteg megtartásához kell, mert a „GPL” mező és a „for any purpose” szöveg ellentmondását csak a CrossWire tudja feloldani. Az ÓSZ-felet a CrossWire válasza sem feltétlenül rendezi: azt a Bible Foundation adta, licence nem igazolt. A levél külső közlés, a szerkesztőé; tervezetet nem írtam.

**Licencsor-javaslat (csak javaslat, nem írtam át):** a `KJV_Strongs_teljes` sor `forras_hely` mezője kapja meg a wiki két mondatát (a „General public license for distribution for any purpose” → „GPL” csere, és az ÚSZ-címkék CrossWire-szerzői joga) és a GitLab-repó hiányzó LICENSE-ét. Az állapot marad `tisztazatlan`.

### A négy út: bizonyosság és ár

A jogi bizonyosság kérdése a szerkesztőé, a jelentés után (integrátori döntés, 2026-12-07).

- **Saját réteg tiszta forrásból:** a Strong-rétegre a licencben magas bizonyosság, mert minden komponens licence a repóban szó szerint igazolt (PD, CC0, CC BY 4.0, megjelöléssel), és a CrossWire-től nem függ. A KJV-szöveg UK-beli Korona-joga ettől független, és mind a négy útnál megmarad (kereskedelmi UK-kiadás előtt jogászi átnézés, `licencek.tsv`). A minőség mért (minta: 69% lefedés, 93% egyezés), a teljes Bibliára nem. Ár: ≈ 12–14 session-óra (×1,7-tel), pénz nem kell.
- **Nyílt licencű kész réteg:** nincs mit átvenni, mert igazoltan nyílt, Strong-címkés KJV nem létezik (2. pont). Ár: 0, haszon: 0.
- **Levél a CrossWire-nek:** az ÚSZ-címkékre magas bizonyosságot ad, ha a válasz írásos és a kereskedelmi használatra is kiterjed. Az ÓSZ-címkékre csak részlegeset, mert azok a Bible Foundationtől jönnek, és lehet, hogy hozzájuk is írni kellene. A válasz ideje és tartalma bizonytalan. Ár: a szerkesztő ideje, kb. 0,5 session-óra előkészítés, utána várakozás.
- **Jogász:** a meglévő mondatok értelmezésében (GPL-mező vagy „for any purpose”, közkincs-szöveg, Korona-jog) a legnagyobb bizonyosságot adja. A hiányzó tényeket viszont nem pótolja: a Bible Foundation jogait és a CrossWire szándékát nem tudja. Ár: pénz, a szerkesztő köre; nem becsültem.
