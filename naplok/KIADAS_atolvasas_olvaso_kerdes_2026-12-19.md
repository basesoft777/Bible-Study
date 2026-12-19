# Olvasói átolvasás — a kérdés (Opus-olvasó és Codex közös szövege), 2026-12-19

Ugyanez a szöveg megy az Opus-olvasó alágensnek és a Codexnek (`/codex-biralat`), laponként külön futásban; a `<LAP>` helyére a lap fájlneve kerül (`HAMART-001_friss.md`, ill. `ISTENTISZT-001_friss.md`). Minta: az ANTROP-001 két naplója (`naplok/KIADAS_ANTROP-001_atolvasas.md`, `naplok/KULSO_CODEX_ANTROP-001_atolvasas_2026-12-14.md`). Az olvasó nem kap döntéslistát, ellenőrzőlistát és korábbi leletet: a független felfedezés a cél (F241-D34, D35).

---

Egy magyar bibliai motívumlexikon kiadás előtti lapját kapod (`<LAP>`, Markdown). Figyelmes, szakértő olvasóként olvasd végig az egészet, az első sortól az utolsóig, kihagyás nélkül, a táblákat és a szótári blokkokat is.

Jegyezz fel minden helyet, ahol megakadsz: tárgyi tévedés (rossz igehely, rossz könyvnév, rossz versszám, hamis állítás a lap saját adatairól vagy a forrásról, ellentmondás a lap két helye között), zavaró hely (érthetetlen, csonka, elrontott szöveg; belső szerkesztői vagy táblanyelv az olvasónak szóló helyen; feloldatlan rövidítés; fordítatlan idegen szöveg; elrontott héber vagy görög), kisebb hiba (helyesírás, írásjel, ismétlés, formázás, számozás).

Szabályok:
- Csak azt írd le, amit a lap szövege mutat; ha egy állítást a lap más helye cáfol, add meg mindkét sorszámot.
- Bibliai szöveget, szótári tényt emlékezetből csak akkor állíts, ha biztos vagy; ilyenkor írd mellé: „(emlékezetből)”.
- Ne javíts, ne írj át, ne javasolj új szöveget; csak a hibát nevezd meg.
- Az azonos hiba ismétlődését egy tételbe vonhatod, az összes sorszámmal.

Kimenet: az első tartalmi sor egyetlen mondat: „A teljes lap (1–N. sor) átolvasása után X helyen akadtam meg: a tévedés, b zavaró, c kisebb.” Utána egy Markdown-tábla:

| # | sor/szakasz | idézet (≤15 szó) | mi a baj | súly |

ahol a súly: `tévedés` / `zavaró` / `kisebb`. A sorszám a fájl sorszáma. Más szöveg a tábla után ne álljon.
