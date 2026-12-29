# Bible Lexicon — open data core: biblical motifs

<!-- GENERATED: export of the Bible Lexicon open data core, generated from the project data; do not edit by hand. -->

An open dataset of biblical motifs: the defining and excluding features of the motifs, their occurrences on the words of the Hebrew and Greek text, the passages examined but excluded with reasons, the relations between passages, and the decision log. One of the open data cores of the Bible Lexicon. *Magyar változat: `OLVASSEL.md`.*

- **Licence:** CC BY 4.0 (`LICENSE`); the `cc_by_sa_reteg/` directory is under a separate licence, CC BY-SA 4.0. Attribution of the third-party data used, and the excluded sources: `ATTRIBUCIO.md`.
- **DOI:** 10.5281/zenodo.24141611 — release identifier and content hash: `RELEASE.txt`.
- **Author:** Demeter Tamás (ORCID 0009-0005-9254-9731).

## Contents

| file | content | rows |
|---|---|---:|
| `motivumok.tsv` | the motifs: title, definition, carrier of identity, exclusion criterion, superordinate concept, processing stage | 9 |
| `elofordulasok.tsv` | the occurrences: passage, anchor word and its Strong's number, dictionary meaning, Károli word, provenance | 251 |
| `beepitesi_dontesek.tsv` | the inclusion decisions, with rationale | 254 |
| `kizarasok.tsv` | the passages examined but excluded, with reason and rationale; a summary row stands for a group | 635 |
| `kizaras_csoportok.tsv` | every verse of the summary-row groups | 4,154 |
| `kapcsolatok.tsv` | relations between passages within a motif | 86 |
| `motivum_kapcsolatok.tsv` | relations between two motifs | 4 |
| `dontesnaplo.tsv` | the editorial decisions referred to (`NYD-nnn`) | 40 |
| `visszhang_megfelelok.tsv` | the counterparts of the anchor words in the Targum, the Vulgate and the Septuagint | 231 |
| `visszhang_tanuk.tsv` | patristic, rabbinic and Glossa Ordinaria witnesses, without quotation | 14 |
| `vitatott_forrasok.tsv` | the peer-reviewed literature on the disputed points (bibliographic data) | 9 |
| `sblgnt_apparatus.tsv` | the critical apparatus of the SBL Greek New Testament for the New Testament passages | 58 |
| `forrasok_es_licencek.tsv` | the project's source inventory: licence and role in the package | 65 |
| `kodkonyv.tsv` | description of the columns, values and codes (Hungarian and English) | 460 |
| `KODKONYV.md` | the same in readable form |  |
| `cc_by_sa_reteg/szemantikai_domenek.tsv` | semantic domains (UBS SDBH/SDGNT), **separate licence: CC BY-SA 4.0** | 231 |
| `cc_by_sa_reteg/OLVASSEL.md` | licence and attribution of the separate layer |  |
| `METHODS.md` | how the data were made (Hungarian: `MODSZER.md`) |  |
| `KNOWN_ISSUES.md` | known issues and limitations (Hungarian: `ISMERT_HIBAK.md`) |  |
| `ATTRIBUCIO.md` | attribution, licences, excluded sources |  |
| `LICENSE` | the licence of the package |  |
| `CITATION.cff` | citation metadata |  |
| `RELEASE.txt` | release identifier and content hash (Hungarian: `KIADAS.txt`) |  |
| `ELLENORZO_OSSZEG.sha256` | SHA-256 checksum of every file |  |

## In numbers

- 9 motifs. Closed releases: 0; earlier processing, being rewritten: 9, and their data stay in the package (`motivumok.tsv`, `feldolgozasi_allapot`).
- 251 occurrences and 254 inclusion decisions.
- 635 exclusion rows with 74 reasons: 459 passages decided one by one, and 176 summary rows standing for 4,154 verses.
- 86 relations between passages, 4 relations between motifs, 40 public editorial decisions.
- In the echo layer: 231 counterparts, 14 witnesses, 9 disputed points and 58 apparatus notes.

**Known issues:** `KNOWN_ISSUES.md`. **Methods:** `METHODS.md`.

## How to read

Three questions, step by step, on the motif `HAMART-001`. The numbers in the answers are generated from this release. The column names and values are Hungarian: next to each closed-vocabulary column the `_en` column gives the English label, next to each passage column the `_osis` column gives the OSIS reference, and every column is explained in `KODKONYV.md`.

### 1. Which verses belong to HAMART-001, and on which word?

1. Open `elofordulasok.tsv` and filter the `motivum_azonosito` column on `HAMART-001`.
2. The result is 49 rows: each row is one passage (`igehely`), a verse or a range of verses.
3. The `horgony` column gives the Hebrew or Greek word (Strong's number or word combination) the verse rests on: `H0127` (10 rows), `H7843` (7 rows), `málé + chámász` (6 rows), and 13 further anchors. The `karoli_szo` column gives the corresponding word of the Károli translation (e.g. 1Móz 12:3: "megátkozom").
4. The processing stage of the motif is in the `feldolgozasi_allapot` column of `motivumok.tsv`: "korábbi feldolgozás, újraírás alatt".

### 2. Why is 1Móz 9:25 not included?

1. Open `kizarasok.tsv` and filter on `motivum_azonosito` = `HAMART-001` and `igehely` = `1Móz 9:25` (`jelolt_tipus` = `elofordulas`).
2. The `kizaras_oka` column: "átkozódás vagy átok-szó más értelemben, nem a genezisi lánc folytatása". The `indoklas` column states the reason in full.
3. The `dontesek` column (`NYD-010`) is the public identifier of the decision; its text is in `dontesnaplo.tsv`.

### 3. Was every place where the words of the motif occur examined?

1. Among the `HAMART-001` rows of `kizarasok.tsv`, those with a filled `csoport_versszam` column are summary rows: there are 91. Each stands for a group of verses excluded for one reason: "a motívum tematikus szava áll, a lánc szava nélkül" (571 verses, word: רַע, ra‘; first verse: 1Kir 1:52); "a szó áll, de általános használatban, a lánc nélkül" (255 verses, word: חַטָּאת, chattát; first verse: 1Kir 8:36); "a szó áll, de általános használatban, a lánc nélkül" (173 verses, word: אֲדָמָה, adámá; first verse: 1Kir 7:46); and 88 further groups.
2. `kizaras_csoportok.tsv` lists every verse of these groups (filter: `motivum_azonosito` = `HAMART-001`): 1586 verses.
3. Together: 49 occurrences, 220 passages excluded one by one and 1586 verses excluded in groups, 1855 rows with a decision in all. The unit of counting is the row, and one row may cover several verses (for example: 1Kir 14:15-16); this total may therefore differ from the number of verses in the decision path of the lexicon page. Candidates not yet decided are not in the package; their number is given under "What is in it and what is not".

## What is in it and what is not (the data core and the lexicon)

The open data core is the data layer of the lexicon; the lexicon itself (its interpretive text, the Hungarian translation of the dictionaries, and the printed volume) is a separate work, all rights reserved.

**Included (data layer):** the motif identifier, title and exclusion criterion; the occurrences (passage, lexical base, dictionary meaning, Károli word); the exclusions and inclusion decisions with rationale; the relations; provenance (the naming of the source, its licence, the type of query, the date); the decision log.

**Not included (the lexicon):** the interpretive prose (summary, interpretation, passage-by-passage exposition), the Hungarian dictionary translations, the volume material and the lexicon pages.

**Also not in the package:** candidates not yet decided (20); the text of the sources (quotation); internal working marks (identifiers, working files, query traces). Where a row refers to a decision, the public identifier (`NYD-nnn`) can be resolved in `dontesnaplo.tsv`.

## Citation and place of publication

**Cite as:** Demeter Tamás (ORCID: 0009-0005-9254-9731): Bible Lexicon — open data core: biblical motifs. DOI: 10.5281/zenodo.24141611. Citation metadata: `CITATION.cff`.

The canonical place of publication of the package: `https://doi.org/10.5281/zenodo.24141611`. A version is identified by the release identifier (`RELEASE.txt`: the date of the data state and the content hash), not by a development repository or a commit. The website of the lexicon: `https://biblialex.org`.

## Related datasets

- Károli 1908 – Strong word alignment: https://doi.org/10.5281/zenodo.24141883
- Modernised Károli – Strong: https://doi.org/10.5281/zenodo.24141949

The full Strong's alignment of the Károli text is in these; this package gives only the Károli counterpart of the motif word.

## Verification

The file `ELLENORZO_OSSZEG.sha256` contains the SHA-256 sum of every released file; rerunning the export is byte-identical. The `kozlemeny/` folder holds the draft announcement; it is not part of the release.
