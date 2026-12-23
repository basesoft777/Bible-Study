# F74 TG1.1: a versformátum gépi cseréje 13 tanulmányban — napló (2026-12-23)

**Mért lelet:** 32 jelzett sorban 41 hibás versformátum állt 13 tanulmányban; a csere után az E8-találat 0 mind a 23 tanulmányon. A tanulmány-regiszter kimenete nem azonos a korábbival: 1660 helyett 1663 hivatkozást ismer fel (lent).

*Gazda, besorolás, átnézés: `claude-opus-5-6`; a szkriptet írta: `claude-sonnet-5-6`. Terv: `naplok/F75_TERV_2026-12-23.md` 2. pont, 2. lelet; brief: `F74_TANULMANY_JAVITAS_GEPI_BRIEF.md` 2. (1.) és 3. (2–3., 5.) pont. Döntés: DT-F74c (a brief `a` betűje az E26 szerint nem használható, mert a main-en álló brief már tartalmazza).*

## Csere

- Tábla: `naplok/TANULMANY_JAVITAS_GEPI_csere.tsv`, 44 csere 32 soron: 40 `proza`, 1 `kulcs`, 3 `kiejtes`. A cserét az `eszkozok/f74_e8_csere.py` csak ebből végzi, szabad regex nélkül.
- **`kulcs` (1 hely):** `1Moz_3v7-24` 300. sor, a `Karoli_Strong_kivonat.tsv` sorkulcsa; az alak marad, backtickben. A 292. sor `proza`: ott a mondat a `TAHOT_kivonat.tsv`-ről szól, amelynek a kulcsa maga is `1Móz 3:7` alakú.
- **Névelő (2 hely):** `1Moz_3v7-24` 298. sor, „a Gen.…” → „az 1Móz …”. Toldalék sehol nem változott.
- **Rövidített folytatás (1 hely):** `1Moz_3v7-24` 295. sor, „Gen.3.7, 3.10 és 3.11” → „1Móz 3:7, 3:10 és 3:11”.
- **Kiejtés (3 szó, 2 soron, E13):** `1Moz_2v8-25` 103. sor: *cela*, *issá* (a szótábla 99. és 100. sorából); `1Moz_3v7-24` 10. sor: *erumím* (a szótábla 51. sorából).

## Ellenőrzés

- `python eszkozok/f74_e8_csere.py --ellenoriz`: táblán kívüli eltérő sor 0, E8-találat 0. Merge után a kiinduló commitot az `--alap` adja meg. Rontási próba: egy táblán kívüli bájt átírására 1-es kilépés.
- **A regiszter eltérése.** Előtte és utána a `eszkozok/tanulmany_regiszter.py` teljes kimenete összevetve: egyetlen szakasz tér el (`1Moz_3v7-24`, a v.7 Strong-számáról szóló megjegyzés). Két sorban a hivatkozás szövege `2:25` és `3:7` helyett `1Móz 2:25` és `1Móz 3:7`; három sor új: 1Móz 3:1, 3:10, 3:11. Kulcs szerint (tanulmány, szakasz, igehely) a régi 1660 mind megvan, hiányzó 0; teljes sorral azonos 1658, a maradék kettő a fenti két szövegváltozás. Forrásuk: a 295. sor (3:10, 3:11) és a 296. sor (3:1). Mindhárom valódi hivatkozás, amelyet a régi `Gen.` alakban a regiszter nem ismert fel. A terv „a regiszter kimenete azonos” mércéje ezért szó szerint nem teljesül; veszteség nincs.

## Észrevett, nem javított

- `1Moz_3v7-24` 290. sor (címsor): az עֵרֻמִּם mellett *arummim* áll, a szótábla és a 259. sor szerint *erumím*; az *arummim* a 2:25 szava.
- `1Moz_2v8-25` 232. sor: a צֵלָע átírása *céla*, a szótáblában *cela*.
