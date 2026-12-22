# F241 KI22.9 — kéttanús lista (mérő, claude-sonnet-5-6, 2026-12-22)

**Beírható két tanúval: 387 igehely (386 a 652-es listából + 1 kiegészítő) és 293 szórend. Az első változat 463 + 499-et adott; a független ellenőr téves sorokat talált benne, a szigorítás 76 igehelyet és 206 szórendet kivett, újat nem tett be. A tanúarchívum 9113 fájlja (1 111 394 580 bájt) a helyi gépen és a VPS-en bájtra egyezik.**

Ellenőrző: `python eszkozok/tanu/teszt_tanu.py` → OK. Proveniencia: a sorok `proveniencia` oszlopa; alap `cd1ebe1f3`.

## Független ellenőri kör (claude-opus-5-6; egy kör, D46 4.): ELTÉRÉS, 4 tétel

| Eltérés | Javítás | Igazolás |
|---|---|---|
| Legalább 24 téves igehely: a Sefaria az új helyet a szócikk más pontján idézte | a Sefaria-tanú csak a javítandó ponton áll (a két szomszédos hivatkozás egyezik); célpont csak a ma régi könyvben feloldódó hivatkozás | `teves_proba.tsv`: 26 sor egyike sem beírható; H7723 Hós 5:11 külön kivétel (`kivetel_igehely.tsv`) |
| 2 téves és 4 egytanús szórend | prefixumként csak valódi prefixum választható le; kihagyásjeles sor kimarad; beírható csak, ha az igazoló verset a szócikk idézi | `teves_proba.tsv`: 6 sor egyike sem beírható |
| Maqqéf és kihagyásjel elveszett a javasolt alakból | a kötés megmarad, ha a pár együtt marad; különben a sor `akadaly`; szélső írásjel és az eredeti bájtok megmaradnak | teszt |
| Sefaria-szöveg a repóban (`LICENC.txt` 5.) | a listákban csak lenyomat (`sha256:`); betű szerinti idézet: `--idezettel <repón kívüli mappa>` | teszt: az újragenerált lista egyezik, az idézet a fájlban megvan; 0 betű szerinti idézet a listákban |

A javításokat a teszt igazolja, új ellenőri kör nem futott.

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

1. **A terv 455 igehelyet és 202 szórendet ír, nálam 386 és 293.** A terv módszere nincs a repóban. Az igehelynél a különbséget a pontszintű egyezés adja: a terv száma a szócikkszintű idézésre épülhet (azzal 461-et mértem, téves sorokkal). A `KI23.5` „a 652-ből 455” és „legfeljebb 202 szórend” kerete erről a listáról döntést kér.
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
