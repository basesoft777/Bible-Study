# F264 jelentés — Az átadó önálló (E48)

**A szerkesztő szava:** „Igen, most” (2026-12-05, chat az integrátoron át; a három gépi javítás indítására) — a mért eredmény: az E48 kapu a Z16 nyolc átadójából (az `origin/claude/f241-z16-teremt001-javitokor` ágról) négyet buktat (a 2., 6., 7. és 8. átadót), összesen 7 sorral; az 1., 3., 4., 5. átadó átmegy.

## Mérce
A gépi teszt (5 eset) a Z16 7. átadó mintamondatát, a másik átadó fájlnevére és az „előző/korábbi átadó”-ra utaló sort buktatja, az önálló átadót, a fejlécsort, a saját fájlnevet, a történeti jelölővel ellátott sort és a nem átadó fájlt átengedi; a teljes (`__TELJES__`) futás nem bünteti a régi átadókat. Nem méri, hogy az átadó tartalmilag teljes-e (a kapu a hivatkozás alakját látja), és azt sem, hogy a gazdák a kapu után valóban önálló átadót írnak.

## A menet
- Kód: `eszkozok/ellenorzes/szabalyok.py` (E48), teszt: `test_szabalyok.py` `E48Teszt`; a SEMA 3.11 kapulistája újragenerálva.
- Szabályszöveg: `CSAPDAK.md` „Az átadó önálló” (egy hely); a `MUNKAMENET.md` „Lépéshatári átadás” szakaszba csak egy hivatkozó tagmondat került, és az induló teher mért adata (100–120 ezer token) a `CSAPDAK.md`-be költözött, hivatkozással, így a mindig betöltött szakasz nem nőtt érdemben (integrátori feltétel, DT944/DT952).
- A 2026-12-01-i döntés (DT1004) kivétele: `dontesek/uj/folyamat-harom-08378c.md` (DT-F264) és az `IRANY.md` kilencedik kivétel-mondata (39 sor).

## Ellenőrzés
`push_elott.py --gyors` 0 HIBA (a PR címe `[ELLENŐRZŐ]` előtaggal). A teljes `push_elott.py` megáll, mert a diff a lapgen-tesztsort is futtatná (F251), a helyi gépen pedig az nem megy; a teljes sort a CI futtatja. A független ellenőr jelentése alább.
