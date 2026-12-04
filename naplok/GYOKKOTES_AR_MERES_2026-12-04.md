# A BDB-gyök szóhoz kötésének ára (DT-F241w) — 2026-12-04

**Lelet: a kötés kész adat, nem kell építeni. Az `konkordancia/OSHL_lexikalis_index.tsv` (OpenScriptures, BDB-azonosítókkal, F99) 930 Strong-szám nélküli gyöksort tartalmaz, és minden származékot a gyökéhez köt (`etym_tipus`, `etym_cel`, `gyok`). A 8 718 héber Strong-szóból 2 300-nál a Strong-lánc és a BDB-gyök egyezik, 364-nél eltér (felső korlát, helyesírási zajjal), 1 626 maga a gyök; 3 514-nek az OSHL-ben nincs gyökcsaládja. A saját sorrend-heurisztika (BDB.lexicon) megbízhatatlan, elvetve.**

*Mérte: az integrátor (local_84458fe9, `claude-opus-5-5`), a szerkesztő kérésére („most mérd meg”).*
*scope=`konkordancia/OSHL_lexikalis_index.tsv` (10 221 sor) × `konkordancia/Strong_szotar.tsv` (8 718 héber sor; a „from H…” lánc a végéig követve) × `konkordancia/lexikonok_nyers/BDB.lexicon` (a heurisztika próbája) | forras=a repón kívüli szkriptek (`oshl_gyok.py`, `bdb_kotes.py`, `bdb_kotes2.py`, az integrátor scratchpadjében); összevetés mássalhangzókra normalizálva (pont, ékezet, végső betűalak nélkül) | ts=2026-12-04*

## 1. Az elvetett út: kötés a BDB.lexicon sorrendjéből

A sorrend-heurisztika (a szó a legutóbbi gyökfejléchez vagy gyökigéhez tartozik) 8 619 Strong-számból 8 614-et köt, de a 25 elemű eltérésmintában szinte minden eset a módszer hibája: a BDB.lexicon sorrendje nem tisztán gyökcsoportos (pl. az אָב a אָבָה ige előtt áll), és az igefelismerés is téved (az אָזַן igét a אָזַל alá köti). Ezt az utat nem javaslom.

## 2. A kész út: az OSHL-index gyökcsaládja

| Kategória (héber Strong-szó) | db |
|---|---|
| a Strong-lánc és a BDB-gyök (OSHL) egyezik | 2 300 |
| a Strong-lánc és a BDB-gyök eltér | 364 |
| a Strong nem származtat (gyök vagy idegen szó) | 2 540 |
| ebből a szó maga a gyök, és egyezik | 1 626 |
| az OSHL-ben nincs gyökcsalád (`single`, `—` vagy nincs sor) | 3 514 |

A 364 eltérés felső korlát: egy része helyesírási változat (üreges és kettőzött gyök: דממ / דומ, קיננ / קינ, גוב / גבה), nem tartalmi eltérés; tartalmi például a tehóm (Strong: הום, BDB: תהם) és az עֵת (Strong: עדה, BDB: ענה). A lapra csak a motívum szavainak eltérése kerül, ezért a 364 átnézése nem előfeltétel; a végrehajtó PR-nak viszont kell egy normalizáló szabály, hogy a helyesírási változat ne jelenjen meg eltérésként.

**A mért szavak:** H8415 תְּהוֹם — Strong: הום, OSHL/BDB: תהם (eltér); H2416 חַי — mindkettő חיה; H5315 נֶפֶשׁ és H5314 נָפַשׁ — mindkettő נפש (a BDB szerint az ige a főnévből képzett; az irányt az OSHL nem jelöli, csak a BDB-szöveg).

**A görög oldal** (nem mérve most): a Strong 5 629 görög sorából 4 268 ad származtatást; a Thayer szócikkfeje zárójelben adja az eredetet (pl. `(πνέω)`, `(ψύχω, to breathe, blow)`), ennek gépi kinyerése a végrehajtó PR része.

## 3. Ár

- **A gyök szóhoz kötése:** 0 új adatlépés (az OSHL-index kész, CC BY 4.0, `adat/licencek.tsv` OSHL_BDB sora).
- **A végrehajtó PR** (a szerepmátrix két sora, a nyelvi háttér a lapon a Strong-lánccal és a BDB-gyökkel, illetve görögül a Thayer/LSJ eredettel, forrás- és hallgatásjelölés, normalizáló szabály a helyesírási változatra, gépi kapu mindkét nyelvre, tesztek): kb. **2,5–3,5 session-óra Sonnettel**, a korábbi 1,5–2,5 helyett (a normalizálás és a görög kinyerés miatt). Nehéz kör: a lapot érinti, ezért független ellenőrzés és a VPS lapgen-tesztsora (kb. 22 perc) kell hozzá.
- **Ütközés:** a lap nyelvi háttér része a generátorban készül (`eszkozok/lapgen/bemenet/nyelvi_hatter.py`, `eszkozok/lapgen/szamitas/nyelvi_hatter.py`; a #1010 a `lapgen/` közös fájljait, pl. `fo.py`, `szoveg.py`, `adat/lapgen_sablonok.tsv`, is írja), amelynek egy gazdája van (a gazda-vonal, most a gazda 21 a #1010-zel). A PR ezért vagy a gazda-vonalon megy a #1010 után, vagy külön sessionben, de csak a #1010 merge-e után indítva, hogy két ág ne írja ugyanazt a kódot.
