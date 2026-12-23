*Tényleges modell: Claude Opus 5.6 (`claude-opus-5-6`; a kért modell Opus 5.6, egyezik). Kelt: 2026-12-23. Ág: `claude/f75-tm1-3`.*

# F75 TM1.3, a 16. menet: `genezis/1Moz_6v1-8_bovitett.md`

*Alap: a szerkesztő, 2026-12-23: „Igen, indítsd mindet”; „Mehet”. Rend: `naplok/F75_IRANYITAS.md`, `naplok/F75_MENET_BRIEF.md`, `naplok/F75_TERV_2026-12-23.md` 9.2. A tanulmánynak nincs kereszthivatkozás-naplója a `genezis/naplok/` alatt.*

## Leletek

1. **3. szakasz, a יָדוֹן (*yadon*) ige (audit, 5. pont, RÉSZBEN):** egyik olvasatnak sincs megnevezett képviselője, csak fordítások állnak.
2. **3. szakasz, a 120 év (audit, 5. pont, RÉSZBEN):** az élettartam-olvasat képviselője „néhány korábbi kommentár”.
3. **7. szakasz, H7307:** a 377-es előfordulásszám elavult (az indító prompt kiegészítése).
4. **Az „Alkalmazás és tanítványság” rész** és a nevesített tanító kikerül (`naplok/F75_IRANYITAS.md`).

## Elszámolás

**4 lelet, 4 javítva, 0 meghagyva; megdőlt érv vagy Sod-állítás: 0; új döntés: 0** (a javítások alakját a brief B. 5. és 7. pontja, valamint az irányítás 3. szabálya adja, ezért döntésfájl sincs).

| # | Eredmény |
|---|---|
| 1 | **javítva** a forráslap 2a és 2b pontjából: „ítélkezik, uralkodik” = Keil és Delitzsch; „marad” = a NET Bible fordítása és jegyzete. A „marad” olvasat דור (*dor*) gyökhöz kötése kimaradt: képviselője nincs, a NET jegyzete sem említi. A név nélküli „több modern fordítás” is kimaradt. |
| 2 | **javítva** a forráslap 2d pontjából: az élettartam-olvasat képviselője Josephus Flavius. A „többségi tudományos vélemény” állítása kimaradt, mert nem volt forrása; helyette a tanulmány a saját ítéletét mondja ki, amely a Peshatban eddig is állt („valószínűbben”), és az érv (a pátriárkák életkora) megmaradt. |
| 3 | **javítva:** 377 → 378 szó-előfordulás (348 igehely), proveniencia-sorral. |
| 4 | **törölve**, l. lent. |

**A lelet párjai a teljes fájlban:** a 6. szakasz „Vitatott pontok jelzése” sora a יָדוֹן (*yadon*) „gyöke” helyett a „jelentését” nevezi meg; az önellenőrző sor névsora kiegészült. A 2. szakasz megjegyzése („marad” vagy „perel”) és a Peshat 120 éves mondata a javított ⚠️ ponttal egybehangzó, ezért változatlan. A kivett részre más mondat nem mutatott; üres „lásd …” nem maradt.

## Törölt helyek

- 6. szakasz, „Alkalmazás és tanítványság”: a cím és mind a négy számozott pont; a negyedik a Derek Prince-szemszög, a két forrásával.

## Lekérdezések

- `scope=TAHOT-teljes | forras=TAHOT_kivonat.tsv | strong=H7307 | n=348 | ts=2026-12-23T17:06Z` (348 igehely, 378 szó-előfordulás)
- `scope=range:1Móz 6:1-8 | forras=TAHOT_kivonat.tsv | strong=H7307 | n=1 | ts=2026-12-23T17:07Z` (6:3)
- `scope=range:1Móz 6:3 | forras=TAHOT_kivonat.tsv | strong=H1777 | n=1 | ts=2026-12-23T17:07Z` (a TAHOT az igét a דין (*din*) számával jelöli)
- `scope=range:1Móz 6:3 | forras=LXX_OS/genesis.tsv+TAGNT_kivonat.tsv | n=31 | ts=2026-12-23T17:08Z` (a Septuaginta igéje καταμείνῃ (*katameiné*), G2650, „marad”)
- A két vitás pont forrásai: `naplok/TANULMANY_JAVITAS_FORRASLAP.md` 2. pont. A külső oldalakat ez a menet nem tudta újra megnyitni (a felhő hálózata a négy hostot tiltja), ezért a forráslap leírására támaszkodik.
- A megfogalmazás és a párok megítélése: `manual`.

## Ellenőrzés

- A tanítói lista neveire, az „Alkalmazás”-ra és a „képviselő nem azonosítva”-ra futtatott keresés a verziósorokon kívül 0 találat.

## Látott, nem javított (a hatókörön kívül)

- 7. szakasz: a H1121 száma 4941, a mai lekérdezésben 4943 szó; a H1320 száma 269, ma 270 szó. A többi sor (H0430, H1323, H0120, H5303, H1368, H3336, H5162, H6087, H4229, H2580) egyezik. `scope=TAHOT-teljes | forras=TAHOT_kivonat.tsv | strong=H1121 | n=3659 | ts=2026-12-23T17:07Z`; `scope=TAHOT-teljes | forras=TAHOT_kivonat.tsv | strong=H1320 | n=241 | ts=2026-12-23T17:07Z`
- H7307 = 377 áll az `1Moz_1v2-2v3` 7. szakaszában is (az `1Moz_7v1-24`-é már a TZ1 listáján van).
- A fájl végi „Motívum-napló frissítésre váró elemek” jegyzet és a „Szólj, ha …” mondat elavultnak látszik; az audit ennél a tanulmánynál nem jelezte.
