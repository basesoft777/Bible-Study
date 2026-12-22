# F241 KI22.9 — kéttanús lista (mérő, claude-sonnet-5-6, 2026-12-22)

**Beírható két tanúval: 387 igehely (386 a 652-es listából + 1 kiegészítő) és 293 szórend. Az első változat 463 + 499-et adott; a független ellenőr téves sorokat talált benne, a szigorítás 76 igehelyet és 206 szórendet kivett, újat nem tett be. A terv 202 szórendjéből csak 42 van benne a 293-ban (160 kiesett, 251 új). A tanúarchívum 9113 fájlja (1 111 394 580 bájt) a helyi gépen és a VPS-en bájtra egyezik.**

Ellenőrző: `python eszkozok/tanu/teszt_tanu.py` → OK. Proveniencia: a sorok `proveniencia` oszlopa; alap `cd1ebe1f3`.

## Független ellenőri kör (claude-opus-5-6; egy kör, D46 4.): ELTÉRÉS, 4 tétel

| Eltérés | Javítás | Igazolás |
|---|---|---|
| Legalább 24 téves igehely: a Sefaria az új helyet a szócikk más pontján idézte | a Sefaria-tanú csak a javítandó ponton áll (a két szomszédos hivatkozás egyezik); célpont csak a ma régi könyvben feloldódó hivatkozás | `teves_proba.tsv`: 26 sor egyike sem beírható; H7723 Hós 5:11 külön kivétel (`kivetel_igehely.tsv`) |
| 2 téves és 4 egytanús szórend | prefixumként csak valódi prefixum választható le; kihagyásjeles sor kimarad; beírható csak, ha az igazoló verset a szócikk idézi | `teves_proba.tsv`: 6 sor egyike sem beírható |
| Maqqéf és kihagyásjel elveszett a javasolt alakból | a kötés megmarad, ha a pár együtt marad; különben a sor `akadaly`; szélső írásjel és az eredeti bájtok megmaradnak | teszt |
| Sefaria-szöveg a repóban (`LICENC.txt` 5.) | a listákban csak lenyomat (`sha256:`); betű szerinti idézet: `--idezettel <repón kívüli mappa>` | teszt: az újragenerált lista egyezik, az idézet a fájlban megvan; 0 betű szerinti idézet a listákban |

A javításokat a teszt igazolja, új ellenőri kör nem futott.

## Szórend: a terv 202 sora és a 293 (`python eszkozok/tanu/terv202.py`)

A terv mérése reprodukálva: 202 igazolt, 34-nél a mai rend, 3206-nál nem dönt (ugyanezek a számok, mint a tervben). **A 202-ből 42 van benne a 293-ban, 160 kiesett, 251 új.** Soronként: `szorend_202.tsv` (`halmaz`, `ok`).

| Kiesett (160), ok | Sor |
|---|---|
| a Macula szóhatáros próbája nem dönt | 88 |
| a futamon belül írásjel áll | 61 |
| a futam egyik rendben sem áll a Sefaria-futamokban (prefixum, rövidítés vagy írásjelhatár) | 7 |
| kihagyásjeles sor | 2 |
| a Macula a mai rendet igazolja | 1 |
| az igazoló verset a szócikk nem idézi | 1 |

A terv a teljes szócikk betűvázában, szóhatár nélkül, csak a futam teljes megfordítását kereste, és a TAHOT-ot csak a szócikk verseiben. A mostani próba a Sefaria egybefüggő héber futamaiban keres (vessző megszakítja), és a mai rendet az egész héber Bibliában: ha az is megvan valahol, nem dönt. Ez a 88 „nem dönt” sor fő oka; köztük lehet valódi fordított sor, amelyet a szigorúbb próba ejt ki.

**Az új 251 sor, név szerint** (`Strong/sorszám`, ×n: több hely a szakaszban). Fő ok: a terv csak a teljes megfordítást nézte, ezért a részleges sorrendcserét (például `בָּעֶרֶב בֶּכִי יָלִין` → `בָּעֶרֶב יָלִין בֶּכִי`) és a rövidítést tartalmazó futamot nem igazolhatta. Négy okcsoportból három-három sort szemre megnéztem (12): a javasolt rend a Sefariában és a Maculában egyezik. Ez nem vak minta.

- **a terv módszere a teljes szócikkben egyik rendet sem találta (108):** H0254/3, H0310/6, H0369/15, H0705/4, H0802/6, H0806/2, H0953/6, H1035/2, H1568/7, H1697/21, H1768/5, H1768/13, H1768/18, H1931/14, H1932/3, H1961/5, H1961/11, H1961/25, H1979/6, H1980/21, H1980/31, H1980/34, H1980/36, H1980/53, H1980/55, H2194/5, H2233/7, H2470/16, H2554/4, H2617/20, H2719/14, H2821/5, H2850/4, H3027/8×2, H3027/9, H3027/15, H3027/33, H3117/3, H3302/6, H3318/44, H3381/15, H3559/8, H3559/33, H3563/2, H3627/10, H3651/8, H3651/10, H3721/4, H3863/11, H3885/9, H3895/3, H3898/3, H3918/2, H3947/6, H3947/20, H3966/5, H3967/4, H3988/10, H4100/18×2, H4100/27, H4136/9, H4136/11, H4191/5, H4310/2, H4310/8×3, H4310/9×2, H4421/2, H4427/7, H4445/3, H4452/3, H4478/2, H4537/4, H4605/17, H4644/2, H4672/28, H4745/4, H4970/4, H4984/6, H5039/3, H5048/10, H5051/2, H5061/4, H5377/5, H5399/3, H5414/17, H5674/37, H5782/5, H5800/25, H5844/4, H5920/45, H5920/47, H5920/69, H6311/5, H6588/9, H6629/4, H6643/4, H6666/12, H7185/5, H7280/9, H7392/9, H8415/4, H8432/2, H8454/3
- **a terv módszerében a TAHOT nem döntött (71):** H0410/10, H0457/3, H0559/2, H0559/8, H0854/11, H0905/6, H0957/4, H1242/13, H1265/3, H1316/2, H1330/2, H1661/2, H1697/32, H1870/3, H1929/2, H1931/19, H1935/3, H1980/36, H1980/37, H2351/4, H2351/5, H2447/2, H2902/3, H2940/5, H3027/8, H3027/34, H3196/6, H3220/15, H3303/2, H3320/6, H3322/3, H3548/7, H3588/8, H3605/12, H3605/14, H3808/5, H3820/17, H3898/4, H4100/8, H4217/6, H4310/2, H4310/4, H4310/7, H4310/8, H4411/2, H4421/2, H4521/2, H4605/11, H4758/9, H4809/4, H5381/5, H5643/7, H5650/3, H5704/5, H5756/4, H5771/14, H5920/5×2, H5920/9, H5920/22, H5920/35, H5971/4, H5971/14, H6098/2, H6160/4, H6206/4, H6817/6, H7230/3, H7452/2, H8289/4, H8415/4
- **a terv módszere a teljes szócikkben mindkét rendet megtalálta (67):** H0410/6, H0410/10×5, H0430/13, H0854/16, H0994/2×3, H1004/5, H1004/19, H1097/7, H1121/14×2, H1121/22, H1145/2×2, H1285/8, H1285/24, H1323/18, H1697/25, H1992/6, H2022/5, H2416/4, H2534/9, H2600/5, H2734/5, H2896/28, H2919/2, H3117/13, H3264/9, H3289/4, H3588/8×3, H3605/14, H3808/4, H3808/13, H3820/9×2, H4100/19, H4191/10, H4191/11, H4310/7, H4310/8, H4325/4, H5414/11, H5703/3, H5704/25×2, H5704/29, H5920/12, H5920/17×2, H5920/30, H5920/32, H5975/43, H6258/20, H6440/74, H6865/2, H7031/2, H7093/4, H7451/21, H7534/10, H8478/18
- **a terv módszere a teljes szócikkben csak a mai rendet találta (5):** H1568/9, H1870/3, H2233/19, H4174/3, H7218/13

## Igehely (652 vizsgált)

| Osztály | Sor |
|---|---|
| `ket_tanu` (beírható) | **386** |
| `mas_helyet_idez`: a Sefaria a ponton harmadik helyet idéz | 52 |
| `gyanus_magyar`: a Sefaria a ponton a régit idézi, a TAHOT nem igazolja az újat | 46 |
| `ellentmondo`: a Sefaria a ponton a régit idézi, a TAHOT az újat igazolja | 37 |
| `vegyes`: a pont nem azonosítható, vagy a TAHOT nem dönt | 130 |
| `kivetel` | 1 |

Kiegészítő (terv 3.1): **H5462 (Préd 12:4) beírható; H7725 (3Móz 5:23) és H4480 (1Sám 14:28) nem** (`vegyes`).

## Szórend (19 211 jelölt)

| Osztály | Sor |
|---|---|
| a Sefaria más rendet ad (`mas_rend`, a lista sorai) | 2591 |
| a Biblia igazolja | 319, ebből **293 beírható**; 26-nál az igazoló verset a szócikk nem idézi |
| a Biblia a mai rendet igazolja; nem dönt | 70; 2202 |
| a mai rend áll a Sefariában; kettős; több más rend | 1786; 48; 1 |
| írásjel a futamban; nem mérhető; kihagyásjel; nincs a tanúban; nincs szócikk | 6182; 5207; 221; 2514; 661 |

## A kapitánynak (a KI23.5 kerete)

1. **Szórend (a kapitány döntése: a mérce a két tanú, nem a darabszám):** az összevetés fent áll; a `KI23.5` kerete a döntés szerint az összevetésig 202 volt, a 293-ra váltásról a kapitány dönt. Beírni csak a `KI23.5` írhat, a vak minta után.
   **Igehely:** a terv 455-öt ír, nálam 386 (+1 kiegészítő). A terv módszere nincs a repóban; a különbséget a pontszintű egyezés adja (szócikkszintű idézéssel 461-et mértem, téves sorokkal).
2. **A magyar szövegben ma álló javítások** a `gyanus_magyar`, `ellentmondo` és `mas_helyet_idez` 135 soron hibásak lehetnek: visszaellenőrzendők (`KI22.3` / `KI23.5`).
3. A lista a `claude/f241-bdb-egyreteg` (`cd1ebe1f3`) adatára áll. Az `elofordulas` oszlop megnevezi, a régi alak hányadik (a régi könyvben feloldódó) előfordulása javítandó; írás előtt a régi alak egyezését ellenőrizni kell.
4. A `teszt_tanu.py` nincs a CI-ben. Az `aa41110a2` commit (#1399, lezárt ág) Sefaria-idézeteket tartalmaz; a mainre nem kerül, a GitHubon a régi ág megmarad: törléséről a szerkesztő dönt.

## Nem ellenőrzött

- Vak minta a javítás után nem futott (`KI22.14` / `KI23.5` kész-feltétele).
- A `vegyes` sorok között lehet jó javítás, amelyet a szigorú pont-egyezés ejtett ki.
- A szórendnél a Sefaria-tanú a szócikk szintjén áll, nem a ponton.
- A Sefaria szövegének keletkezése; a Macula és a TAHOT ugyanarra a héber szövegre épül.

## Archívum

`D:\pardes_tanu` (bdb, sefaria, hcf, syriac, vulgata) → `biblialex-vps:~/tanu_archivum/pardes_tanu` (jogosultság 700, webről nem elérhető). Hash-lista: `naplok/TANU_ARCHIVUM/`. Eredetit nem töröltem és nem mozgattam.
