# BDB egyréteg — a Sonnet-kód Opus-köre (`85f5058c9..0f45c235b`, claude-opus-5-6, 2026-12-22)

ELTÉRÉS: 15 tétel. „Gazda igazolta” = a 2. utód saját futással ellenőrizte; a többi az ellenőr állítása.

## Javítandó a PR előtt
1. **HAMART-kártya, H7451: négy BDB-szakasz hivatkozásszáma 0-ra esik** (BDB8033 `-/1` 23→0, `-/3` 32→0; BDB8034 `-/1` 48→0, `-/2` 41→0). `lapgen/bemenet/gerinc.py` `_sor_kezdetek` a szakasz első 40 karakterét a NYERS TSV-ben keresi; a javított szöveg ott nincs. Ugyanez: `lexikon_general.py:3363`. Összesen 545 példahely vesztette el a szócikkét, 434 kapott, más szócikkre 0 ment; motívum-Strongon csak a H7451 (147 sor). HAMART-vers nem vész el. Javaslat: a `bdb_vers_jelentes.py` írja a sorba a szakasz `bdb_id`-jét, a lapgen ne keressen a nyersben. *Gazda igazolta a horgonyvesztést: H7451-ben a megtalált szakaszkezdet 23 → 15 (a szakaszszámok 0-ra esését nem futtattam).*
2. **E19 törött:** `ellenorzes/szabalyok.py` 3 argumentummal hívja a 2 argumentumos `szakaszok()`-ot; `E19SzakaszTeszt` 12-ből 5 TypeError, a CI-ben fut, tehát piros lesz. Élesben a BDB-ág kimarad, 4 hamis HIBA (`lexikon_hivatkozasok.tsv` 48, 60, 61, 70). Javítás: a `jav` ki az E19-ből és a `test_szabalyok.py:739, 754` fixtúrából. *Gazda igazolta a tesztbukást.* A fájl a #1378 beolvadásáig zárolt!
3. H6910 sz2, H8432 sz2 (EN+HU): l. az átadó 5. pontja, a Sefaria igazolja.
4. **H3672 sz4 (EN+HU) `כָּלִֿךּ־נְַרוֺת`**, helyesen `כָּל־כִּנְרוֹת`; gyanús a H0518 sz9 `וְאִםִ־בּינָה`.
7. **A B78 5 BDB-sora ma is futásidejű réteg** (`gerinc.py:550-561`): H8415 sz10, sz11, H8085 sz27 (2), H6340 sz7; az olvasó nem alkalmazza, ott „1Móz 21:7” (21:17) és „5Móz 3:36” (3:26) áll. (Az előd szerint a beírás a szakaszhatárok miatt akadt el.)
12. Gyakoriságszám: `lekerdezesek._szakasz_szovegek`; az adat 717 sorban hordozza, 17-ben több érték. A szövegen belüli hely nincs az adatban.
13. `forras_javitas` okkód sorszintű: 28 → 37; H1369 „10:17” (örökölt könyv) tévesen „sajtóhiba” indokot kaphat. A `ketes:jp_illesztes` álriasztás: l. az átadó 1. pontja. A `kartya.py:878` és a `lexikon_general.py:4417` a nyers számot keresi a magyarban (csak kiemelést véthet).

## Kockázat, eldöntendő
5. Tesztek. **Az ellenőr az L11-tesztet elavultnak mondja; ezzel nem értek egyet:** a H8478 futama ma is rossz szórendű, és a kiesett 89 kulcsból 69 a maqqéf összevonása miatt tűnt el, nem javulás miatt (l. az átadó 4. pontja). A `teszt_bdb_vers_jelentes` 2 bukása ismert, a main-en is megvan.
6. A `bdb_konyvfeloldas_javit.py`, `bdb_konyvketto_javit.py`, `bdb_rokon_kieses.py --ir` a nyers TSV-t írja, a `bdb_szakaszok.tsv`-t nem; az `ellenoriz.py` 47., 49., 50. szabálya is a nyerset méri. A gondozott táblán 47 és 49 tiszta, 50: egy találat (H0108 sz4, jelöletlen arab kiesés).
8. Kb. 200 magyar helyen visszatért a rafés alak; a jók közül összetapadt: H4727, H4856, H6903, H5203, H3026; motívum-Strongon H3678 sz7 (2), H1121 sz14. A lapgen törli a rafét, így a lapon egybeírt szó áll.
9. Nyers szöveg a kimenetben (a diff előtt is): `lexikon_hivatkozasok.tsv` `szoveg_en` 27-ből 16; `BDB_etimologia_kezi_hatarok.tsv` 2; az olvasóban a szakasztáblán kívüli 9 Strong, ebből a H4725 angolja romlott.
10. Elveszett tesztállítás: a 28 `hivatkozas_kezi` tételes listája (`teszt_bont`), `test_nezet_csak_jovahagyott_elteres` (8090-ből 2790 Strong), `teszt_kartya` GK-18 (6 beégetett pár), `teszt_angol_javitott` (271 → 4 Strong). Javaslat: rögzített minta a `naplok/BDB_BEOLVASZTAS*.tsv`-ből, CI-ben. A `teszt_bdb_egyreteg.py` és a `bdb_jelolt/teszt_*.py` nincs a workflow-ban.
11. `bont.py` `egyesit` csak a `szoveg`-et nézi: kézi `utvonal` / `belso_fejek` elveszhet, duplikált kulcsnál az első sor csendben kiesik. A mai adaton veszteség 0.

## Apróság
14. `lekerdezesek.py:728` hiányzó táblánál csendben a nyerset adja; `folt_kapu.py:56` a megszűnt táblát sorolja (zárolt fájl).
15. `szokartya_szoveg.geresh_javit` a H5127 sz8 javított futamát elrontja (`בּוֺ ׳י` → `בּוֺ׳ י`).

## A kérdésekre
Ráillesztés: a megszűnt tábláé minden fogyasztóból kikerült; maradt a B78 5 sora, a geres-szabályok, a `kartya.py` `KODBELI_FORRASJAVITASOK` maradéka, és a `JELENTESPONT_KEZI` / `FORRAS_HIBA` lista. Kétszeres csere: nincs. `eredet`: csak jelöl. Jelölttábla: lapgen és olvasó nem olvassa.
Nem ellenőrizve: generált lapok, teljes lapgen, az olvasó adatbázisos tesztjei, a beolvasztott javítások egyenként a nyomtatott BDB-vel.
