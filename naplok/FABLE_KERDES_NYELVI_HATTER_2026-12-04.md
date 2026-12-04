# Fable-kérdés: a szó eredete (gyök, származtatás) a scanben vagy a lapon (2026-12-04)

*Író: az integrátor (local_84458fe9, `claude-opus-5-5`). Címzett: a Fable-tanácsadó, alügynökként, csak olvas. Tanácsadói vélemény kell, nem döntés; a döntés a szerkesztőé. A Fable heti keretének 50%-os plafonja fölött fut, a szerkesztő kivételével („most”, 2026-12-04; get_usage: Fable 52%).*

## A szerkesztő mondatai, szó szerint
- A kiinduló hiba után: „de ez nem rendezi azt a kérdést a próza miért ment el a bdb irányába”; „és görög oldalon?”; „igy legyen , de mérjük be milyen hatással lehet az antropra”; „ellenőrizzük”; „Mindkét forrás”; „most mérd meg”.
- A most véleményezendő kérdés: „ez nem a scanben van?” — „ha a scanbe lenne nem kellene a generátorban/ de valószinű túl sok jelelt jöbbe fel igy” — „fable tanácsadó véleményezze”.

## Háttér (a repóban ellenőrizhető)
- **Az eset:** a tehóm gyöke a TEREMT-001 új prózájából döntés nélkül esett ki (N-F241h 7.; `naplok/FABLE_VALASZ_HOMONIMA_2026-12-04.md` [I]/[K] a tehómról). Döntések: DT-F241v (a lapon mindkét forrás levezetése), DT-F241w (a nyelvi háttér forrása mindkét nyelven a Strong-származtatás is) — `dontesek/uj/busy-nightingale-b2ac85.md`.
- **Az ok:** a szótári szerepmátrix (`adat/szotar_szerepek.tsv` 10. és 20. sor; `RENDER_BRIEF.md` D14) a nyelvi háttérhez egy forrást ad (héber: BDB-etimológia, görög: „LSJ, ha releváns”); a `Strong_szotar` csak feltételes (`adat/datasetek.tsv`).
- **A „BDB hallgat” téves volt:** a Strong-kulcsú BDB-tábláinkból a gyökfejléc kiesik; a BDB maga ad gyököt (`naplok/BDB_GYOKFEJLEC_ELLENORZES_2026-12-04.md`).
- **Hatás az ANTROP-001-re:** `naplok/NYELVI_HATTER_ANTROP_HATAS_2026-12-04.md` (a 2 héber szónál ma nincs eredet a lapon).
- **A gyökkötés kész adat:** `konkordancia/OSHL_lexikalis_index.tsv` (930 gyöksor, `etym_tipus`/`etym_cel`/`gyok`); 8 718 héber szóból 2 300 egyezik a Strong-lánccal, 364 eltér (felső korlát); a gyökcsalád átlagosan 1,65 tag, medián 1, 90%-ban legfeljebb 4, max 18 (`naplok/GYOKKOTES_AR_MERES_2026-12-04.md`). A végrehajtás a generátorban 2,5–3,5 session-óra (Sonnet), a #1010 után.
- **Hol van ma a gyök:** a scan (`eszkozok/lekerdez.py scan`, a kutatási menet 3. lépése) sem a Strong-származtatást, sem az OSHL-gyökcsaládot nem olvassa; a generátor nyelvi háttere (`eszkozok/lapgen/bemenet/nyelvi_hatter.py`, `eszkozok/lapgen/szamitas/nyelvi_hatter.py`) sem; csak az olvasó szókártyája mutatja („Rokon szavak (OSHL-gyökcsalád)”, `eszkozok/olvaso_szerver/blokkok.py`).
- **Elvek:** egyirányúság forrás → `adat/jeloltek.tsv` → adat → kimenet (DT28; `CLAUDE.md` „Rétegek”); nincs közvetlen út találatból sorba (`CLAUDE.md` 2. szabály); a hiányt nem töltjük ki, az üres eredmény jelölendő (3. szabály); a módszert nem a generátor kényelme határozza meg (DT1030); a forrásválasztás ne döntsön csendben (DT-F241u); a határ a szerkesztőé (DT938). A kutatási menet: `MUNKAMENET.md` „A kutatási menet sorrendje”.
- **Az integrátor középút-javaslata** (a szerkesztő elé ment, még nem döntött): a scan minden szóhoz tájékoztató blokkban kiírja a nyelvi hátteret (Strong-lánc, BDB-gyök, gyökcsalád-tagok, forrással), nem jelöltként; ez adatba megy, onnan a lapra (a generátor csak megjelenít); a rokon szavak előfordulásai csak a kutató kérésére és indoklással jönnek jelöltként.

## Kérdések
1. **Hol a helye a szó eredetének?** A scanben (kutatási lépés, adatba rögzítve), a generátorban (a lap számítja), vagy mindkettőben más-más szereppel? Mit mond erről az egyirányúság (DT28) és a DT1030?
2. **„Túl sok jelölt”:** igaz-e a szerkesztő aggodalma, ha a gyökcsalád jelöltet hoz? Becsüld meg olcsón a versszámban mért terhet egy tipikus motívumnál (pl. az ANTROP-001 két héber szaváé: H2416 a חָיָה-családban, H5315 a נפשׁ-családban; vagy a TEREMT-001 tehómja), és mondd meg, ha a becsléshez mérés kellene.
3. **A középút:** jó-e (tájékoztató blokk, jelölt csak kérésre)? Van-e jobb alak, amely a gyököt a kutatás elején láthatóvá teszi, de nem árasztja el a jelölttáblát, és nem teszi egyetlen szótár (BDB vagy Strong) ítéletét a kutatás vezetőjévé?
4. **A görög oldal:** ugyanaz a megoldás működik-e (Strong-származtatás, Thayer-fej eredete, LSJ), vagy más kell?
5. **Ár** session-órában a javasolt alakra, és mi drágul a halasztással (az ANTROP-001 előről írása előtt vagy után).

## A válasz formája
Magyarul, [I] igazolt (repóhely) / [K] következtetés jelöléssel, legfeljebb kb. 15 olvasás/lekérdezés; repóba ne írj (mérőszkript csak a repón kívül). Elején egy mondatban a legfontosabb javaslat. A végén javaslattábla a `<!-- JAVASLAT-MUTATO -->` és `<!-- /JAVASLAT-MUTATO -->` jelölők közt, oszlopok: `| # | javaslat | mit szolgál | ár session-órában | állapot |`, az állapot mindenhol `rád vár`.
