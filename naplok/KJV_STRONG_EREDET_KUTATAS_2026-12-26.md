# A KJV Strong-címkéinek eredete és jogállása: második kutatási kör (2026-12-26)

**Mért lelet:** a mai réteg két külön eredetű rész. Az ószövetségi címkék a Bible Foundationtől jönnek, de „eredetileg az Online Bible számára” készültek: a CrossWire-fájl 134 igealak-kódjából 131 vethető össze az Online Bible-féle szótári darabszámokkal, 97 pontosan, 129 két százalékon (vagy két darabon) belül egyezik. Az újszövetségi címkék a CrossWire új munkája (KJV2003), amelyet közkincsnek hirdettek meg. A „GPL” egy 2023-as mezőcsere, nem az eredeti engedély.

*A szerkesztő szava, 2026-12-26: „Tiszázzuk mi a licensz probléma a kjv stronggal”, „Kutasson Strong licensz után”, „Mélykutatás. Több kísérletet”. Folytatja: `naplok/KJV_STRONG_LICENC_FELMERES_2026-12-07.md` (F271). Értelmezés, nem jogi vélemény. Adattábla, `adat/licencek.tsv` és döntés nem változott.*

## 1. Az eredet, a teljes Biblián mérve

| Rész | A mi címkéink | Ebből megvan a CrossWire mai fájljában, ugyanabban a versben |
|---|---|---|
| Ószövetség | 226 772 | 226 763 (99,996%) |
| Újszövetség | 122 112 | 111 810 (91,6%) |

Az újszövetségi eltérés okát nem mértem; a megnézett versekben átszámozás (G2258 → G1510) és új névelő-címke (G3588) áll. A 0. versű zsoltárfeliratok kimaradtak.
*proveniencia: scope=66 könyv, versenkénti Strong-multihalmaz | forras=konkordancia/KJV_Strongs_teljes.tsv + gitlab.com/crosswire-bible-society/kjv kjv.osis.xml sha256=4bcbfe45722fca396adbeac9c81025bbb173cb1e30296da90864f0400cb0e3f5 | ts=2026-12-26 | manual: repón kívüli szkript*

**Az igealak-kódok** (`strongMorph:TH8675`–`TH8809`): például TH8804 a CrossWire-nél 12 586, a szótári darabszám 12 562. Összesen 71 288 és 70 931. A CrossWire wikije nem tudja, melyik szótárhoz tartoznak. Az Online Bible-hez kötés alapja a CrossWire fejlesztőinek levelezése (2. pont), nem az Online Bible nyilatkozata.
*proveniencia: scope=131 kód | forras=kjv.osis.xml + studybible.info/strongs/H<kód> „Count” | ts=2026-12-26 | manual*

## 2. Kik és mit állítottak a jogokról (szó szerint)

*proveniencia: scope=sword-devel archívum, 330 havi fájl | forras=http://www.crosswire.org/pipermail/sword-devel/ (2000-July, 2002-February, 2003-January, 2005-October, 2011-January) | ts=2026-12-26 | manual*

- **2000-07-04, Brandon Staggs:** „the Online Bible asserts copyright ownership of the Strong's numbers keyed into the KJV text which SWORD uses”. Ez még a régi, azóta lecserélt modulra szól.
- **2000-07-06, Jerry Hastings (Bible Foundation):** a KJV–Strong munkáról: „The agreement was that when all the files were done he would place the finished work on BF as PD.” Hogy ez az ószövetségi fájlra is kiterjedt-e, a levélből nem egyértelmű.
- **2002-02-24, Chris Little (CrossWire):** „You can find a Strongs keyed KJV Old Testament at www.bf.org that is public domain, or at least freely usable.”
- **2003-01-07, Troy Griffitts (CrossWire):** Larry Pierce (Online Bible) követelésére leveszik a régi modult, és 14 önkéntes újracímkézi az Újszövetséget.
- **2005-10, a KJV2003 projektoldala** (Vladimir Támara idézi): „a KJV / Textus Receptus parallel text which will be placed into the public domain upon completion.” Az oldal ma 404, az idézet másodkézből van.
- **2005-10-18, Wade Maxfield** (a KJV2003 egyik közreműködője), arra a kérdésre, hogy átvihetők-e a KJV2003 számai más szövegre: „In brief, yes. You can do anything you wish with public domain material.” Nem hivatalos nyilatkozat.
- **2008-07-08, DM Smith (CrossWire):** „The KJV is free for your use.”
- **2011-01-20, Troy Griffitts:** „The KJV OT uses a source to which Larry Pierce does not claim copyright on (he claimed copyright on the NT, thus our KJV2003 effort) but was produced initially for OLB.”

**Ma élő nyilatkozatok** (2026-12-26): a Bible Foundation e-text oldala: „These e-texts were freely made available” (https://bf.org/bfetexts.htm; a KJV–Strong fájlt nem nevezi meg, az oldal ma nem kínálja). CrossWire wiki: a „General public license for distribution for any purpose” sort azért cserélték „GPL”-re, mert nem illett a választható értékek közé (https://wiki.crosswire.org/CrossWire_KJV). eBible: „Public Domain”, a testvérkiadásnál „with Strong's numbers added” (https://ebible.org/eng-kjv2006/copyright.htm).

## 3. Védhető-e maga a számozás?

- **Magyarország, EU:** a szerzői jogtól független adatbázis-jog csak EGT-beli előállítót illet (Szjt. 84/A. § (9)), és 15 évig tart, jelentős új ráfordításnál újraindul (84/F. §; 96/9/EK irányelv 10–11. cikk). A Bible Foundation arizonai bejegyzésű, a CrossWire is amerikai szervezet. Ezen az alapon tehát nem látszik joguk. *(net.jogtar.hu, 99900076.tv, ts=2026-12-26)*
- **USA:** a Feist-ítélet (499 U.S. 340) szerint a puszta munka nem ad szerzői jogot, eredetiség kell. Strong-címkézésről szóló ítéletet nem találtam.
- **Ami marad:** a szó–szám párosításban lehet egyéni döntés, főleg az Újszövetségben. Erre viszont ott az „any purpose” engedély. James Strong 1890-es számozása közkincs.

## 4. Nyílt, független Strong-címkés KJV

Továbbra sincs igazolt. A GitHub- és webkeresés új jelöltjeinél (crizin/bible-db, kitcosby/bible-project, thephimart/openbiblicaldataset) a keresési kivonat CrossWire-eredetet jelez; a spcpza/truth CC0-t ír, de a címkék eredetét nem ellenőriztem, a repókat nem nyitottam meg.

## 5. Mi változik az F271-hez képest

1. A „GPL” olvasat (DT124) gyengébb, a megengedő olvasat erősebb: közkincs-ígéret, 2005-ös igen, 2008-as megerősítés.
2. Új kockázat: az Online Bible. A mai ószövetségi réteg a kódjait hordozza. Griffitts szerint erre nem tart igényt, de ezt az Online Bible-től nem láttuk.
3. A mi táblánkban igealak-kód nincs (a `Morfológiai kód` oszlop üres), tehát a leginkább vitatott elem nálunk nem szerepel.

## 6. Javaslat (a szerkesztő dönt)

- **`adat/licencek.tsv`:** az állapot maradjon `tisztazatlan`, a megjegyzés kapja meg a 2. pont idézeteit.
- **Fizetős kiadás előtt** egy írásos megerősítés a CrossWire-től: (a) az „any purpose” kiterjed-e a zárt, fizetős használatra; (b) mi az ószövetségi fájl eredete és jogállása.
- **DT126** (a fájl a nyilvános repóban): nyitott.
- **A kutatás utáni döntés** (2026-12-26): az angol fő szöveg a KJV, a CrossWire-réteg az ingyenes olvasóban megjelenhet (DT-F271a).

## 7. Átadás

Nem készült el: az archive.org régi bf.org-mentései (a környezetből nem engedélyezhető); az Online Bible mai licencoldalának közvetlen olvasása. A két amerikai ítélet közül, amely számkódokról szól (ADA v. Delta Dental, Southco v. Kanebridge), egyiket sem ellenőriztem.
