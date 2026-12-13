# SECE-HEBER-BETUCSERE: a nem eldönthető tételek bontása betűpár szerint, és egy Macula-alapú szabály mérése

A 231 nyitott tétel 227 egyedi kulcs (a további 4 ismétlődő SECE-elem). Ebből 188 olyan, amelyben a Macula-alakot egyetlen token köti a görög szóhoz. A legnagyobb csoport az א/ע-pár: 49 tétel, ebből 47 egytokenes. Ugyanennek a párnak a 2+ tokenes, eldöntött tételei közül 30 hiba, 0 nem_hiba és 2 nem eldönthető. Szabályt nem hoztam be (DT-F241tmi (5)).

Mérés: `ne_bontas.py` → `ne_bontas.tsv`, a `sece_jellemzo.tsv` és a `dontesek.tsv` alapján. Modell: claude-opus-5-5; ts=2026-12-12.

## Bontás (rendezetlen betűpár; a nagyobb csoportok)

| pár | nem eld. | ebből n=1 | ebből n≥2 | hiba | nem_hiba |
|---|---|---|---|---|---|
| א/ע | 49 | 47 | 2 | 30 | 0 |
| ט/ת | 17 | 15 | 2 | 2 | 1 |
| ב/ה | 10 | 5 | 5 | 0 | 0 |
| ס/ש | 8 | 8 | 0 | 3 | 0 |
| א/ה | 7 | 5 | 2 | 0 | 13 |
| ו/י | 7 | 3 | 4 | 0 | 2 |
| ה/ת | 5 | 3 | 2 | 0 | 3 |
| ב/ו | 5 | 4 | 1 | 5 | 0 |
| többi (≤4) | 119 | | | 16 | 29 |

## Szabályjelöltek

1. **א/ע, egytokenes Macula-tanú (47 tétel) → hiba.** Erre szól a legtöbb adat: a 2+ tokenes analóg csoportban 30/32 a hiba (94%), nem_hiba 0. Az egytokenes csoportra ez azonban csak kiterjesztés. Javaslat: előbb kézi minta (20 tétel, Wilson-intervallum); szabály csak akkor, ha az intervallum alsó határa legalább 90%. A kivételeket (pl. a G0093 אוה~און, ahol a Macula-alak maga is gyanús) a szabály nem látná.
2. **א/ה (arám emfatikus vagy írásváltozat) → nem_hiba.** Az eldöntött 13 tétel mind nem_hiba, de mind egyedi bizonyítékkal: a TBESH-lemmával vagy a felszíni alakkal. A maradék 7-nél ilyen bizonyíték nincs, a szabály tehát nem adna hozzá megbízható ítéletet. Nem javaslom.
3. **Bizonyíték nélküli kis csoportok (ט/ת, ב/ה, ס/ש stb.).** Az eldöntött arány vegyes vagy túl kicsi (ט/ת: 2 hiba, 1 nem_hiba). Szabály nem javasolható.
