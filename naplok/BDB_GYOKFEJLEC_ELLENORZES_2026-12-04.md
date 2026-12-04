# A „BDB hallgat” ellenőrzése: a gyökfejléc a mi kivonatunkból esik ki, nem a BDB-ből — 2026-12-04

**Lelet: a BDB 10 022 szócikkéből 846 nem visel Strong-számot, köztük 616 gyökfejléc („√ of following”); a Strong-kulcsú tábláink (`BDB_teljes_unabridged.tsv`, `BDB_etimologia_kezi_hatarok.tsv`) ezeket nem tartalmazzák, ezért a gyök a Strong-szócikk felől nem látszik. A tehóm (H8415), a חַי (H2416) és a נֶפֶשׁ (H5315) gyökét a BDB megadja; a „BDB hallgat” mindhárom esetben a kivonat hibája volt.**

*Mérte: az integrátor (local_84458fe9, `claude-opus-5-5`), a szerkesztő kérésére („ellenőrizzük”).*
*scope=`konkordancia/lexikonok_nyers/BDB.lexicon` (BDB-sorrendű, 18 642 sor, ebből 10 022 `BDB…` szócikk), `konkordancia/lexikonok_nyers/DictBDB.json` (8 091 elem: 8 090 Strong-kulcsú szócikk + 1 info), `adat/bdb_szakaszok.tsv` | forras=a repón kívüli szkriptek (`bdb_gyok.py`, `bdb_lex.py`, `bdb_gyokszam.py`, az integrátor scratchpadjében), a Strong-szám a szócikk `[ H… ]` jeléből | ts=2026-12-04*

## Miért esett ki

- A `BDB_teljes_unabridged.tsv` forrása, a `DictBDB.json` Strong-szám szerint rendezett, és csak Strong-kulcsú szócikkeket tartalmaz; a BDB gyökfejlécei (amelyeknek nincs Strong-számuk) már a forrásban sincsenek benne (`konkordancia/_convert_bdb.py`: a nem `H<szám>` kulcsú elemet kihagyja, de ilyen a JSON-ban csak a `DictInfo`).
- A BDB-sorrendű `BDB.lexicon` megőrzi őket: a gyökfejléc a szócikk előtt áll („√ of following”), a szócikkek elő-utó lánca (`BDB9115 [ H8415 ] BDB9114`) a sorrendet adja.
- Az `adat/bdb_szakaszok.tsv` a 616 gyökfejlécből 589-et tartalmaz külön szócikként, de Strong-szám nélkül; a Strong-szócikkhez nem kötődnek, ezért a Strong-kulcsú lekérdezés (így a Fable-válasz és a DT-F241v alapja is) nem találja őket.

## A négy, illetve három szó

| Strong | szó | Strong | BDB (a `BDB.lexicon` szerint) | viszony |
|---|---|---|---|---|
| H8415 | תְּהוֹם | ← H1949 (הוּם) | **BDB9114:** „תהם (probably √ of following, in view of Assyrian tiâmtu, tâmtu (= תְּהוֹם) …; all from √ הום Thes Ew § 161 Ol § 213 d Sta §264 and others)” | a BDB a תהם gyököt tartja valószínűnek (az akkád tiâmtu alapján), és megnevezi, hogy Gesenius (Thesaurus), Ewald, Olshausen, Stade és mások a הום-ból vezetik le; a Strong ez utóbbit követi. A régi lap „תה"ם” gyöke a BDB-t követte. |
| H2416 | חַי | ← H2421 (חָיָה) | a חָיָה ige (BDB2715, = H2421, H2425) szócikke alatt áll, közvetlenül utána (BDB2716) | egyezik |
| H5315 | נֶפֶשׁ | ← H5314 (נָפַשׁ ige) | **BDB5309:** „נפשׁ (√ of following; compare Arabic soul, life, … breathe, sigh …)”; a נָפַשׁ ige (BDB5311, = H5314) „verb denominative” | közös gyök (נפשׁ), de az irány fordított: a Strong szerint a főnév az igéből jön, a BDB szerint az ige a főnévből képzett |
| G4151, G5590 | — | — | (görög, a BDB-t nem érinti) | — |

## Mit jelent a döntésekre

- **DT-F241w:** a héber oldalon a lapra nem „a BDB-kivonat nem nevez meg gyököt” jelölés kerül, hanem a BDB gyökfejléce, ha a Strong-szócikket a gyökfejlécéhez kötjük (a `BDB.lexicon` lánca vagy az `adat/bdb_szakaszok.tsv` sorrendje alapján). Ez adatfeldolgozó lépés (616 fejléc), a szerkesztő döntése.
- **DT-F241v:** az alapja („a BDB gyököt nem ad, hallgat”) nem áll: a BDB ad gyököt (valószínűleg תהם), és a הום-levezetést is megnevezi, mások nézeteként. A szerkesztő döntése (2026-12-04): „Mindkét forrás”: a lap a két levezetést forrásjelöléssel, egymás mellett mutatja (DT-F241v (d)).
