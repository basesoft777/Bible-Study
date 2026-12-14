# F241-K54 újramérés, 2. kör (2026-12-14)

**Első lelet:** a 26 okból bukó módban ma 4-en lenne HIBA (a #1246 után 6), 2-n figyelmeztetés, 20-on jelzés. Mérés: `python eszkozok/szamlalo_pontossag.py --allapot` | scope=a munkafa 26 oka, a main ceaee4a2f-n (a #1246 után) | forras=adat/hibaokok.tsv × adat/szamlalo_meresek.tsv × naplok/K54_meres/*.tsv | ts=2026-12-14.

*Gazda: Opus 5.5; mérés: `szamlalo-ellenor` (Sonnet 5.5), két párhuzamos alágens; lapgen nem futott. Ág `claude/f241-k54-ujrameres-2`. Csak az `adat/szamlalo_meresek.tsv` két sora és a két mérő TSV változott; a `hibaokok.tsv` és a számlálók érintetlenek.*

| ok | mérés | eredmény |
|---|---|---|
| VERSSZAM-ELIRAS-IDEZET (nyitott, 1) | `VERSSZAM-ELIRAS-IDEZET__2026-12-14.tsv`; a VPS gyors próbájának helyi másolata (`~/.pardes/gyors_proba_helyszam410`, e737b1f39) és az adat | n=1: a H7121 Hós 4:4 nem eldönthető (a BDB nyomtatott szövege kell); a mérés már nem elavult. Teljesség 0/1 (kis minta, csak figyelmeztetés): a H0423 1Móz 24:11 örökölt sora az `adat/bdb_vers_jelentes.tsv` 7114. sorában ma is áll, a számláló nem látja (csak a BDB-szócikk fejét nézi, azt a B78 után javítottnak veszi). A friss lapon a hely helyes („24:41 +”); a 6 többi ismert hely javított. A befagyasztott HAMART-lap 1464. sora („24:11 +”) kizárva |
| GK27-HIANY-ELFEDES (kész, 0) | `GK27-HIANY-ELFEDES__2026-12-14.tsv` | 0 találat; lappangó ok, valós ismert hely nincs (a 15 jóváhagyási bemenet 18 útvonala a munkafán mind létezik). Jelzés: 0/0. Megjegyzés: a számláló a javított kapu ellenőrzése (a hiányzó jóváhagyási útvonalakat számolja), a régi csendes elfedést nem méri |

## Bukó módban ma HIBA lenne (4)
SECE-HEBER-BETUCSERE (0,36; a C5 utáni záró kör), KAROLI-SZOTARI-ALAK (nyitott + 0; a #1237 után), pontcim (0,67; a #1224 után), gondolatjel_nem_jelentes (kész, ÁLNEGATÍV 4/4; a PR-ja után).
Figyelmeztetés: LAPON-BELUL-ELLENTMOND, VERSSZAM-ELIRAS-IDEZET (kis minta).

## Javaslat (egy sor, nem munka)
VERSSZAM-ELIRAS-IDEZET: a számláló olvassa a `bdb_vers_jelentes.tsv` örökölt sorait is a TAHOT-kivonattal (a B78-kivétel nélkül); a H0423 24:11 örökölt sora ma köztes adatban áll, a lapra nem jut.
