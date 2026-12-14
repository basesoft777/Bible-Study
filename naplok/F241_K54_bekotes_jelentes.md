# F241-K54: a számláló-pontossági kapu bekötése (2026-12-14)

**Első lelet:** a 24 okból ma 11-en jelezne HIBÁ-t a kapu bukó módban, 1-en figyelmeztet, 12-n csak jelez („nem értelmezett” vagy „kis minta”); 0 ok rendben jelzés nélkül. Mód: figyelmeztet (`adat/kapu_modok.tsv` `szamlalo_pontossag`), ezért ma senkit nem buktat.

*Gazda: Opus 5.5 (a modell-ellenőrzés egyezett); kód: Sonnet-alágens; ág `claude/f241-k54-bekotes`, alap az origin/main `34c98e763`. Lapgen nem futott (a kapu a commitolt mérő TSV-ket olvassa, számlálót nem futtat). A mérés: `python eszkozok/szamlalo_pontossag.py --allapot` | scope=a munkafa 24 oka | forras=adat/hibaokok.tsv × adat/szamlalo_meresek.tsv × naplok/K54_meres/*.tsv | ts=2026-12-14.*

## Mit jelezne ma (okonként a legsúlyosabb)
| ok | jelzés | miért |
|---|---|---|
| BDB-KONYVFELOLDAS | HIBA lenne | nyitott + 0 (a név szerint nyitott H5462-t a számláló nem számolja); a mérés 8 találatot ítél, a számláló ma 0 (elavult) |
| THAYER-FORRAS-OCR | HIBA lenne | nyitott + 0; a minta (n=20) nagyobb a mai 0-nál (elavult); pontosság 0,05 < 0,8 |
| BDB-ZAROJEL | HIBA lenne | nyitott + 0; a mérés 24-et ítél, ma 0 |
| SECE-HEBER-BETUCSERE | HIBA lenne | **nyitott + 0** (a 0 a nyitott állapottal ellentmondás: a számláló vak, vagy az állapot elavult); a mérő TSV 3 nem-találatot is pontossági sorként ítél |
| KAROLI-SZOTARI-ALAK | HIBA lenne | nyitott + 0; teljesség 0/1 (kis minta, csak figyelmeztetés) |
| sece_homonim | HIBA lenne | nyitott + 0; minta 20 > 0 (elavult); pontosság 0,47 |
| pontcim | HIBA lenne | pontosság 0,67 < 0,8 (n=20) |
| SECE-HOMONIM-ALSOR | HIBA lenne | kész, de ÁLNEGATÍV 1/1 (ANTROP-001 551., befagyasztott lap: az összesítő szerint „nem mérhető”, a mérő TSV mégis ÁLNEGATÍV-ot ír) |
| gondolatjel_nem_jelentes | HIBA lenne | kész, de ÁLNEGATÍV 4/4: a számláló vak |
| HELYSZAM-ESETSZAM-EGYEZES | HIBA lenne | a mérés 0 találatot ítél, a számláló ma 4 (a HELYSZAM 4.10-kör újranyitotta) |
| VERSSZAM-ELIRAS-IDEZET | HIBA lenne | a mérés 3-at ítél, a számláló ma 1 |
| LAPON-BELUL-ELLENTMOND | figyelmeztetés | pontosság 0/1, teljesség 0/2: kis minta, a küszöb nem alkalmazható |
| a többi 12 kész ok (THAYER-NEVALAK-ANGOL, THAYER-ZAROJEL-SZETES, THAYER-SZORA, THAYER-IDEZOJEL-ANGOL, BDB-ROVIDITES-NYERS, SECE-HOMONIM-G1311-H2254, szotari_jel, SZAKASZLISTA-HIANY, FUNKCIO-BEZART-MELYSEG, KATEGORIA-NEM-LEXEMA-ELLENTMOND, UNIVERZALIS-ALLITAS-SABLON, BDB-ROVIDITES-MAGYARAZAT) | jelzés | „a teljesség nem értelmezett (0/0)” (K54 kapu-döntés 1) |

Az „elavult mérés” sorok oka: a mérés óta a számlálók szűkültek vagy újranyíltak; ezeket a soron következő újramérés (a `szamlalo-ellenor` agent a mai számlálóra) zárja, nem a kapu.

## Döntések (technikai, a session saját döntése, DT920)
1. **A mérés külön táblában áll (`adat/szamlalo_meresek.tsv`, SEMA 2.101), nem a `hibaokok.tsv` három új oszlopában** (eltérés a K54_K57_TERV-től). Ok: a brief szerint a kapu a `hibaokok.tsv`-t nem írja, és öt párhuzamos kör írja ugyanazt a táblát; három új oszlop minden sorát megváltoztatná (biztos ütközés). FK az `ok_id`-re; árva és ismétlődő sor HIBA.
2. **A kapu a fej-állapot minden okát nézi (állapot-kapu), nem csak a diff sorait**; a diff-rész (B) csak azt követeli meg, hogy az új, számláló-parancsában változott vagy `kesz`-re váltó ok mérő TSV-je a diffben legyen (friss mérés). Ok: a hamis „kész” régi sorban is áll (gondolatjel, ALSOR).
3. **A mérés-tábla sorai** a mérő TSV-kből gépi újraszámolással (`--meres <tsv> --sor <ok_id>`) készültek; ahol van `__friss` mérés (a második kör ismétlése a friss kimeneten), az; mintás mérés: `pontcim`, `sece_homonim`, `THAYER-FORRAS-OCR` (`n=20`). A mérő TSV-khez nem nyúltam.
4. **Szintek:** a küszöb 0,8 és n≥10 (a szerkesztő, 2026-12-13: „Igen, mehet így”); n<10 alatt a küszöb alatti érték csak figyelmeztetés, egyébként jelzés. Figyelmeztető módban minden HIBA FIGYELMEZTETÉS-re fokozódik le, „[figyelmeztető mód: HIBA lenne]” előtaggal; a kilépési kód 0.
5. **IRANY.md:** a E44 miatt a `kapu_modok.tsv` új sorának jelölő kell; a meglévő F241-mondat végére került (`kapcsoló: szamlalo_pontossag (figyelmeztet)`), új szabály nélkül.

## Bukó módra váltás (külön, kis lépés)
Az orkesztrátor jelzésére: a `kapu_modok.tsv` `szamlalo_pontossag` sora és az `IRANY.md` jelölője `bukik`-re (az E44 egyezteti). Előtte a fenti 11 ok rendezése (újramérés vagy állapot-/számlálójavítás a gazdáknál).

## Független ellenőrzés (Opus 5.5, `fuggetlen-ellenor`): ELTÉRÉS 3 tétel
- **E1 (az orkesztrátor döntése):** a kész ok ÁLNEGATÍV helye a minta méretétől függetlenül HIBA (gondolatjel k=4, ALSOR k=1), vagyis bukó módban kis mintán is buktat. A gazda szerint ez helyes: a szerkesztő „kisebb mintánál csak jelzés” mondata a pontossági küszöbre szól, a kész ok élő hibahelye pedig a kapu-döntés 4 szerint „a számláló vak”, és ezt a bekötés előtt rendezni kell. Nyitva marad, amíg az orkesztrátor nem dönt; a kód nem változott.
- **E2:** a SECE-HOMONIM-ALSOR mérő TSV-je (`__friss` 6. sor) ÁLNEGATÍV-ot ír a befagyasztott ANTROP-lapra, a kapu-döntés 4 viszont „nem mérhető”-t mond. Ezt a mérés javítja (az ítélet `NEM IGAZOLT`), a kapu nem; a mérő TSV-hez a gazda nem nyúlt. Elvetve a kapu oldalán, a mérés gazdájára vár.
- **E3:** a táblázat utolsó sora pontatlan volt (a 12 jelzéses ok mind kész 0/0, kis minta egy sem). Javítva.
- Kis súlyú, igazolt megjegyzések, nem javítva: a CI-ben is ki nem értékelhető ref (RuntimeError) esetén a (B) diff-rész kimarad (a CI `fetch-depth: 0`, a kockázat kicsi); a módot a PR feje adja (az E44 és az ellenőr véd ellene); az `egyedi` állapotú okra egyik állapotszabály sem vonatkozik (ma nincs ilyen ok).

## Nyitva, nem ennek a körnek a része
- A `hibaok_szamlalo.py --ok sece_homonim_alsor --lap-kimenet` RuntimeError-ja (K54 kapu-kérdés 3) számláló-változás: a SECE-homonim kör gazdájáé.
