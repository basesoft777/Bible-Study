# F264 jelentés — Az átadó önálló (E48)

**A szerkesztő szava:** „Igen, most” (2026-12-05, chat az integrátoron át; a három gépi javítás indítására) — a mért eredmény: az E48 kapu a Z16 nyolc átadójából (az `origin/claude/f241-z16-teremt001-javitokor` ágról) hatot buktat (a 2., 3., 4., 6., 7. és 8. átadót), összesen 13 sorral; az 1. és az 5. átadó átmegy (a független ellenőr javítókörében szigorítva: az első változat 4 átadót, 7 sort fogott, a 3. és 4. átadó fájlnév-hivatkozása átcsúszott).

## Mérce
A gépi teszt (5 eset) a Z16 7. átadó mintamondatát, a másik átadó fájlnevére és az „előző/korábbi átadó”-ra utaló sort buktatja, az önálló átadót, a fejlécsort, a saját fájlnevet, a történeti jelölővel ellátott sort és a nem átadó fájlt átengedi; a teljes (`__TELJES__`) futás nem bünteti a régi átadókat. Nem méri, hogy az átadó tartalmilag teljes-e (a kapu a hivatkozás alakját látja), és azt sem, hogy a gazdák a kapu után valóban önálló átadót írnak.

## A menet
- Kód: `eszkozok/ellenorzes/szabalyok.py` (E48), teszt: `test_szabalyok.py` `E48Teszt`; a SEMA 3.11 kapulistája újragenerálva.
- Szabályszöveg: `CSAPDAK.md` „Az átadó önálló” (egy hely); a `MUNKAMENET.md` „Lépéshatári átadás” szakaszba csak egy hivatkozó tagmondat került, és az induló teher mért adata (100–120 ezer token) a `CSAPDAK.md`-be költözött, hivatkozással, így a mindig betöltött szakasz nem nőtt érdemben (integrátori feltétel, DT944/DT952).
- A 2026-12-01-i döntés (DT1004) kivétele: `dontesek/uj/folyamat-harom-08378c.md` (DT-F264) és az `IRANY.md` kilencedik kivétel-mondata (39 sor).

## Ellenőrzés
`push_elott.py --gyors` 0 HIBA (a PR címe `[ELLENŐRZŐ]` előtaggal). A teljes `push_elott.py` megáll, mert a diff a lapgen-tesztsort is futtatná (F251), a helyi gépen pedig az nem megy; a teljes sort a CI futtatja. A független ellenőr jelentése alább.

## A független ellenőr leletei és a javítókör (ELTÉRÉS: 10 tétel)
- Javítva: az E48 hézagai (`ATADO_1` kiterjesztés nélkül, fejezetcím, „N. gazda átadója”, „legutóbbi/megelőző átadó”) és hamis pozitívjai (számozott lista „Átadó előtt”, a brief fájlneve); a CSAPDAK-fejléc a szabályt egy helyre mutatja.
- Az integrátornak: az E48 a merge után a nyitott Z16 PR-t buktatja (átadói a diffben érintett fájlok; 13 sor): a meglévő átadók átírása nincs a briefben; a jelölő `<!-- atado-tortenet -->` kezeli, vagy a kapu hatókörét kell szűkíteni — döntést kér.
- Hatókör (az integrátor technikai döntése, 2026-12-05): az E48 csak azt az átadót nézi, amelynek első commitja 2026-12-06 00:00 (helyi idő) utáni; a régi átadókat (a Z16 PR-t és a ma futó ágakat) visszamenőleg nem buktatja, átírni sem kell; a fenti 6 átadó/13 sor mérés ezért a kapu hatókörén kívüli, a minta-szabály méréseként érvényes. Teszt: küszöb előtti és utáni átadó.
- Teljes push előtti kapu a VPS-en (venv Python, saját worktree, a gép sorában `--hatul`, a 9. gazda mögött), a `ff1017ec` fejen: 0 HIBA, 43 RENDBEN lépés, köztük „F251 lapgen-tesztsor: nincs új bukás” (1587 mp). A main beolvasztása (`0321fb94`) óta a fej más; a beolvasztás csak az `IRANY.md`-ben ütközött.
