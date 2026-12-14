# F241-K54: a KAROLI-SZOTARI-ALAK újramérése a #1237 után (2026-12-14)

**Első lelet:** a KAROLI-SZOTARI-ALAK pontossága 18/18 = 1,00 (a teljes populáció, n=18), teljessége 0/6 (kis minta). A 26 okból bukó módban ma 3-on lenne HIBA (eddig 4), 3-on figyelmeztetés, 20-on jelzés. Mérés: `python eszkozok/szamlalo_pontossag.py --allapot` | scope=a munkafa 26 oka, a main 758101651-en | forras=adat/hibaokok.tsv × adat/szamlalo_meresek.tsv × naplok/K54_meres/*.tsv | ts=2026-12-14.

*Gazda: Opus 5.5; mérés: `szamlalo-ellenor` (Sonnet 5.5); lapgen nem futott. Ág `claude/f241-k54-karoli`. Csak az `adat/szamlalo_meresek.tsv` KAROLI-sora, a mérő TSV és ez a jelentés változott. A `hibaokok.tsv`-hez és a számlálókhoz nem nyúltam.*

- **Számláló:** 18 találat, kivétel 0, „nyitott: n” sort nem ír; a tárolt `utana` 18 egyezik (`--futtat --ok KAROLI-SZOTARI-ALAK`: 0 eltérés).
- **Pontosság:** mind a 18 VALÓDI. Mindegyik az -alom/-elem tőváltó osztályba esik: fejedelmeik, fejedelmid, fejedelmekét, fejedelmül → helyesen fejedelem; fájdalmaik, félelmül, oltalmunkul, szerelmimet, szidalmaik, gerjedelmeitekből, gerjedelmeitekre. Réteg: generátor (`eszkozok/szoto/hibrid.py`). Szűkítés nem kell.
- **Teljesség:** az ok 11 ismert helyéből 6 igazolható, ezért kis minta, csak figyelmeztetés. Mind a 6 ÁLNEGATÍV, és mind a kiejtő magánhangzós tőváltó osztályba esik (N-F302a), amelyet a számláló a leírása szerint nem lát: vétkei, vétkét, vétkek, vétkeket, titkát, barmok. Helyesen: vétek, titok, barom. Az 5 többi ismert hely javított: fájdalmait, ragadománynyal, elveszessek, Lévita, torokkal.
- **Bővítési javaslat** (egy sor, nem munka): a számláló az `[ae]lm` mintához hasonlóan vegye fel a kiejtő magánhangzós tőváltókat is (vétek, barom, titok, féreg, haszon, ajak, lepel, dolog, tegez, sátor), ha a visszaállított szó a Károli-lexikonban áll. A hamis egyezéseket (karj, pers) ki kell zárni. Az N-F302a (b) osztály kb. 127 sora soronként nem ellenőrzött, a tényleges hiány nagyobb lehet.

**Bukó módban ma HIBA lenne (3):** SECE-HEBER-BETUCSERE (0,36; a C5 utáni záró kör), pontcim (0,67; a #1251 után), gondolatjel_nem_jelentes (a PR-ja után).
