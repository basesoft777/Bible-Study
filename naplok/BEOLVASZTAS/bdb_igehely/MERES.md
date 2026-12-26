# KI23.5 — a mért tanúk mérése (a `csere_ir.py` állítja elő; kézzel nem szerkeszthető)

# proveniencia: scope=a mért módszerek számpárjai | forras=szorend_meres.tsv@14bae3aa9387 + betu_meres.tsv@64da6f006cb5 + vak/eredmeny.tsv@4dddf6cb6120 | ts=2026-12-25

| módszer | teljes anyag | hibafajta | vak minta | arány | forrás |
|---|---|---|---|---:|---|
| SEFARIA_BDB_SZOREND (és `_HU` párja) | 12359/12442 | 12168/12198 | 50/50 | 99.7 | szorend_meres.tsv: „Sefaria, minden sor” (teljes), „Sefaria, az írandó fajta” (fajta); vak/eredmeny.tsv: „2. kör: SZS-javasolt” |
| BDB_VERS_SZOREND (és `_HU` párja) | 9787/9819 | 9787/9819 | 50/50 | 99.6 | szorend_meres.tsv: „idézett vers, az írandó fajta”; vak/eredmeny.tsv: „2. kör: SZV” |
| SEFARIA_BDB_BETU (és `_HU` párja) | 2381/2383 | 2381/2383 | 17/17 | 99.9 | betu_meres.tsv: „pe_mem, Sefaria” + „res_dalet, Sefaria”; vak/eredmeny.tsv: „BT-BTS” (50 alatt: D95) |
| BDB_VERS_BETU (és `_HU` párja) | 1615/1617 | 1615/1617 | 1/1 | 99.8 | betu_meres.tsv: „pe_mem, idézett vers” + „res_dalet, idézett vers”; vak/eredmeny.tsv: „BT-BTV” (50 alatt: D95) |
| BDB_VERS_IGEHELY (és `_HU` párja) | 57/59 | 57/59 | 42/42 | 96.6 | vak/eredmeny.tsv: „IG44” + „IG44U” (minden csak versre támaszkodó, egyenként ítélt hely: teljes és fajta), „IG44” (vak; 50 alatt: D86, D96) |

A `_HU` sor ugyanaz a mérés: a magyar cella az angol hely párja, külön ítélet nem készült róla.
Kivétel a `BDB_VERS_IGEHELY_HU`: nem a mért arány az alapja, hanem az F241-D86 és az F241-D96; csak a zárt, egyenként átnézett lista (`egyenkent_atnezett.tsv`) „igazolt” során tanú, ha az angol párja ugyanazt cseréli.
Ahol a `kuszob` „-” (idézett vers), a gép a teljes és a hibafajta arányát nem küszöbli, csak a vak mintát.

- `BDB_VERS_IGEHELY`: A vak 42/42 csak az IG44 csoporté; az IG44U saját mintája 15/17 volt, a két rossz helyet kihagytuk, a többit az F241-D96 engedi.
- `SEFARIA_BDB_SZOREND`: A vak 50/50 az SZS javasolt rendű mintájáé; az erre hivatkozó 251 SZSH-sorok saját mintái 48/50 és 49/50 voltak, ezek a sorok mind egyenkénti `igazolt` ítélettel írhatók.
