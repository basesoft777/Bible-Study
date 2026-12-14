# F241-K54 újramérés, 1. kör (2026-12-14)

**Első lelet:** a 25 okból bukó módban ma 6-on lenne HIBA (a #1244-kor 9), 1-en figyelmeztetés, 18-on jelzés. Mérés: `python eszkozok/szamlalo_pontossag.py --allapot` | scope=a munkafa 25 oka, a main 10d20e71d-n (a #1245 után) | forras=adat/hibaokok.tsv × adat/szamlalo_meresek.tsv × naplok/K54_meres/*.tsv | ts=2026-12-14.

*Gazda: Opus 5.5; mérés: `szamlalo-ellenor` (Sonnet 5.5), négy, illetve öt párhuzamos alágens; lapgen nem futott. Ág `claude/f241-k54-ujrameres-1`. Az `adat/hibaokok.tsv`-hez nem nyúltam.*

## Mérések
| ok | mérés | eredmény |
|---|---|---|
| BDB-KONYVFELOLDAS | `BDB-KONYVFELOLDAS__2026-12-14.tsv` | n=1 (H5462 Préd 12:14 VALÓDI, adat; a javítás kimondása a DT1166 szerint a szerkesztőé); teljesség 1/1; a 7 javított hely (DT1202) helyes. Rendben: jelzés (kis minta, 1 név szerint nyitott) |
| SECE-HEBER-BETUCSERE | `SECE-HEBER-BETUCSERE__2026-12-14.tsv` (n=20 a 226 név szerint nyitottból, seed 241) | VALÓDI 4 / ÁLPOZITÍV 7 / NEM ELDÖNTHETŐ 9 → **pontosság 0,36** (HIBA lenne). VALÓDI (adat): G0455, G5166, G0880, G3474. Álpozitív-osztályok: névmási toldalék a Macula-oldalon; LXX-szövegváltozat; azonos Strong, írásváltozat; a lista más alakban már tartalmazza |
| MOTIVUM-HIV-AZONOSITO | `MOTIVUM-HIV-AZONOSITO__2026-12-14.tsv` (a #1241 friss kimenete, `~/.pardes/motivumhiv_utana2`) | 0 találat; az ismert Jer 4:23/4:28 hely javított; a befagyasztott HAMART-lap 2 sora kizárva. Jelzés: 0/0 |
| HELYSZAM-ESETSZAM-EGYEZES | `HELYSZAM-ESETSZAM-EGYEZES__2026-12-14.tsv` (a VPS gyors próbája, `~/.pardes/gyors_proba_helyszam410`) | 0 találat; a 17 ismert hely javított (a 4.10 négy neve minősített mondatban, a számok az `elofordulasok.tsv`-vel egyeznek). Jelzés: 0/0. Vakfolt: a számláló (c) mintája a 4.5 „N helyén, M ószövetségi versében” alakot nem illeszti; ma nem takar el hibát |

## sece_homonim: a 3 nem_hiba-jelölt (javaslat, KÉRDÉS az orkesztrátornak)
- G0639|H6565 → **hiba** (közepes biztonság): a token (Ézs 24:19, Hithpolel) a jelölt H6565B „to split” szócikkében áll (TBESH:8945).
- G1228|H6862 → nem_hiba (kontextus): Károli „az ellenség”, διάβολος.
- G5421|H0953 → nem_hiba (szinonim érzék): a H0953B helynév („Cistern of Sirah”).

Ezekkel a szűrt mintán a pontosság 4/6 = 0,67, továbbra is 0,8 alatt. Szűkítési javaslat a `nev` ágra (a TBESH „X of Y” alakú névjelentése); csak a H0953B-t érinti. A `sece_homonim_itelet`-hez a döntésig nem nyúltam.

## Bukó módban ma HIBA lenne (6)
SECE-HEBER-BETUCSERE (0,36), KAROLI-SZOTARI-ALAK (nyitott + 0), pontcim (0,67), sece_homonim (0,50), gondolatjel_nem_jelentes (a „kész” hamis), VERSSZAM-ELIRAS-IDEZET (elavult mérés).
