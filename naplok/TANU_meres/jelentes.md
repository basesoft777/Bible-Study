# F241 KI22.9 — kéttanús lista (mérő, claude-sonnet-5-6, 2026-12-22)

**Beírható két tanúval: 463 igehely (461 a 652-es listából + 2 kiegészítő) és 499 szórend; egytanús sor nincs köztük. A tanúarchívum 9113 fájlja (1 111 394 580 bájt) a helyi gépen és a VPS-en bájtra egyezik.**

Ellenőrző: `python eszkozok/tanu/teszt_tanu.py` → OK (helyben; mind a 962 beírható sor Sefaria-idézete megtalálható a megnevezett fájlban).
Proveniencia: a sorok `proveniencia` oszlopa; alap `cd1ebe1f3`.

## Igehely (652 vizsgált)

| Osztály | Sor | A terv száma |
|---|---|---|
| két tanú igazolja | **461** | 455 |
| `gyanus_magyar`: a Sefaria a régit idézi, az új versben a szó nincs | 48 | 49 |
| `ellentmondo`: a Sefaria a régit idézi, a TAHOT az újat igazolja | 18 | – |
| `vegyes` | 125 | 148 (a terv nem bontja; nálam `ellentmondo` + `vegyes` = 143) |

Kiegészítő (terv 3.1): H7725 (3Móz 5:23) és H5462 (Préd 12:4) két tanúval igazolt; **H4480 (1Sám 14:28) nem**: a Sefaria nem idézi, a TAHOT nem dönt.

## Szórend (19 211 jelölt)

| Osztály | Sor |
|---|---|
| a Sefaria más rendet ad (`mas_rend`) | 3898 |
| ebből: a Biblia igazolja (beírható) | **499**, ebből 464-nél az igazoló verset a szócikk is idézi, 35-nél nem |
| ebből: a Biblia a mai rendet igazolja | 49 |
| ebből: a Biblia nem dönt | 3350 |
| a mai rend áll a Sefariában; kettős; több más rend | 2395; 73; 6 |
| nem mérhető; írásjel a futamban; nincs a tanúban; nincs szócikk | 5780; 2367; 3752; 940 |

## A kapitánynak (a KI23.5 kerete)

1. **A terv 202 szórendet ír, nálam 499.** A terv módszere nincs a repóban, ezért az eltérést nem tudtam visszavezetni. A nem eldöntött sorok száma közel azonos (3350, illetve 3206), az eltérés a Biblia-próbában és a jelölthalmazban van (3898, illetve 3442). A `KI23.5` „legfeljebb 202 szórend” kerete erről a listáról döntést kér; a szűkebb választás: a 464 `biblia_idezett=igen` sor.
2. A lista a `claude/f241-bdb-egyreteg` (`cd1ebe1f3`) adatára áll; a `KI23.9` utáni adatra írás előtt a régi alak egyezését ellenőrizni kell.
3. A `gyanus_magyar` 48 sor és a `vegyes`/`ellentmondo` 143 sor nem írható; a 48 magyar javítás visszaellenőrzése a `KI22.3` / `KI23.5` dolga.

## Nem ellenőrzött

- A szórendből két 18 soros mintát szemre néztem (a szigorítás előtt és után); vak minta nem futott (az a `KI22.14` / `KI23.5` kész-feltétele).
- A Sefaria szövegének keletkezése; a Macula és a TAHOT ugyanarra a héber szövegre épül.

## Archívum

`D:\pardes_tanu` (bdb, sefaria, hcf, syriac, vulgata) → `biblialex-vps:~/tanu_archivum/pardes_tanu` (jogosultság 700, webről nem elérhető). Hash-lista: `naplok/TANU_ARCHIVUM/`. Eredetit nem töröltem és nem mozgattam. A Sefaria-szöveg a repóba nem került.
