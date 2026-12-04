# Fable-kérdés: a homonima-jelzés és a kutatás vezetése (2026-12-04)

*Író: az integrátor (local_9ec523db, `claude-opus-5-5`). Címzett: a Fable-tanácsadó, alügynökként, csak olvas. Tanácsadói vélemény kell, nem döntés; a döntés a szerkesztőé.*

## A szerkesztő kérdése, szó szerint
„de he beraknánk a bdb forditói döntés vezetné a kutatást, nem a mi vezetett rendszerünk, kérdezd meg fable tanácsadót”

## Háttér (a repóban ellenőrizhető)
- **DT914** (`DONTESEK.md`, 2026-11-22): a Fable-lektor BDB-javaslatából két rész lett kötelező. A (2): „A homonima-jelzés a szerzőnek (a jelölt-soron, automatikus kizárás nélkül, a forrás pontos megnevezésével) az új motívumcikk indításának előfeltétele”; kivétel a TEREMT-001. A többi (homonim glossza a lapon, eltérés-sor) feljegyzés (N228). Az F205 K5-formulája (saját olvasat a BDB-é mellett) marad.
- A jelzés ma nem létezik: nincs feladat, brief, kód (`git grep -i "homonima-jelz"`: egy találat, az `F239_TEREMT001_CIKK_BRIEF.md` 46. sora).
- **A következő új motívumcikk az ANTROP-001** (Pneuma/pszükhé megkülönböztetés), előről írva, a generátor próbájaként (döntéssor DT-F241rt, a `claude/bold-shamir-4ec8df` ágon; `IRANY.md` 1. pont). Ehhez a DT914 szerint a jelzés előfeltétel.
- **Rokon elv, DT1030** (2026-12-03): „a módszert nem a generátor kényelme határozza meg”; az ismeretlen bemenet jelzés és tétel, nem gát a kutatásnál.
- **A határ a szerkesztőé** (DT938; `CLAUDE.md` „Új motívum-ID kiosztása”: a határt a kizárások rajzolják meg; a negatív kritérium).
- A kutatási menet: `MUNKAMENET.md` „A kutatási menet sorrendje”; a jelöltnapló: `adat/SEMA.md` 2.4 (`adat/jeloltek.tsv`); a datasetek: `adat/datasetek.tsv`, `konkordancia/README.md`; a BDB-adat: `adat/bdb_szakaszok.tsv`, `adat/bdb_szakasz_hu.tsv`, a 2.29/2.30 SEMA-szakasz; adatkorlátok: `CSAPDAK.md` „Adatkorlátok”.

## Kérdések
1. **Igaz-e a szerkesztő aggodalma?** Ha a jelöltsoron a BDB homonima-szétválasztása jelenik meg, az a gyakorlatban a BDB szerkesztőinek döntését teszi-e a kutatás vezetőjévé (horgony, alapértelmezés, a szerző „elfogadja”), még automatikus kizárás nélkül is? Mi a bizonyíték a repóban (pl. hogyan bántak eddig a szerzők a BDB jelentéspontjával, F205 K5, a jelentéspont-hibák N142, N166)?
2. **Mi a valódi kockázat, amit a jelzés kezelne?** A Strong-szám szerinti keresés hány motívumnál hozott eddig homonim hamis tagot (a repóból mérve, ha mérhető olcsón; ha nem, mondd meg, mi kellene a méréshez)? Az ANTROP-001 Strong-számainál releváns-e (`motivumok/ANTROP-001.md`, `adat/jeloltek.tsv`)?
3. **Van-e olyan alak, amely a mi rendszerünket hagyja vezetni?** Pl. a jelzés több forrás (BDB, Strong, saját lexikai adat, LXX-megfelelés) eltérését mutatja, nem a BDB ítéletét; vagy a jelzés csak a kutatás után, ellenőrző lépésként jön (nem a jelöltlistán); vagy a jelzés helyett negatív kritérium a motívum meghatározásában. Hol a helye a hét lépésben?
4. **Elhagyható-e** a DT914 (2) előfeltétel az ANTROP-001-nél (mint a TEREMT-001-nél), és mi az ára az elhagyásnak?
5. Ár session-órában, és mi az, ami a halasztással drágul.

## A válasz formája
Magyarul, [I] igazolt (repóhely) / [K] következtetés jelöléssel, legfeljebb kb. 15 olvasás/lekérdezés. Elején egy mondatban a legfontosabb javaslat. A végén javaslattábla a `<!-- JAVASLAT-MUTATO -->` és `<!-- /JAVASLAT-MUTATO -->` jelölők közt, oszlopok: `| # | javaslat | mit szolgál | ár session-órában | állapot |`, az állapot mindenhol `rád vár`.
