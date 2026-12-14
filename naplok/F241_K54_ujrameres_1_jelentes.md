# F241-K54 újramérés, 1. kör (2026-12-14)

**Első lelet:** a 25 okból bukó módban ma 5-ön lenne HIBA (a #1244-kor 9; a sece_homonim-döntés előtt 6), 1-en figyelmeztetés, 19-en jelzés. Mérés: `python eszkozok/szamlalo_pontossag.py --allapot` | scope=a munkafa 25 oka, a main 10d20e71d-n (a #1245 után) | forras=adat/hibaokok.tsv × adat/szamlalo_meresek.tsv × naplok/K54_meres/*.tsv | ts=2026-12-14.

*Gazda: Opus 5.5; mérés: `szamlalo-ellenor` (Sonnet 5.5), négy, illetve öt párhuzamos alágens; lapgen nem futott. Ág `claude/f241-k54-ujrameres-1`. Az `adat/hibaokok.tsv`-ben csak a sece_homonim sora változott, a döntés után (lent).*

## Mérések
| ok | mérés | eredmény |
|---|---|---|
| BDB-KONYVFELOLDAS | `BDB-KONYVFELOLDAS__2026-12-14.tsv` | n=1 (H5462 Préd 12:14 VALÓDI, adat; a javítás kimondása a DT1166 szerint a szerkesztőé); teljesség 1/1; a 7 javított hely (DT1202) helyes. Rendben: jelzés (kis minta, 1 név szerint nyitott) |
| SECE-HEBER-BETUCSERE | `SECE-HEBER-BETUCSERE__2026-12-14.tsv` (n=20 a 226 név szerint nyitottból, seed 241) | VALÓDI 4 / ÁLPOZITÍV 7 / NEM ELDÖNTHETŐ 9 → **pontosság 0,36** (HIBA lenne). VALÓDI (adat): G0455, G5166, G0880, G3474. Álpozitív-osztályok: névmási toldalék a Macula-oldalon; LXX-szövegváltozat; azonos Strong, írásváltozat; a lista más alakban már tartalmazza |
| MOTIVUM-HIV-AZONOSITO | `MOTIVUM-HIV-AZONOSITO__2026-12-14.tsv` (a #1241 friss kimenete, `~/.pardes/motivumhiv_utana2`) | 0 találat; az ismert Jer 4:23/4:28 hely javított; a befagyasztott HAMART-lap 2 sora kizárva. Jelzés: 0/0 |
| HELYSZAM-ESETSZAM-EGYEZES | `HELYSZAM-ESETSZAM-EGYEZES__2026-12-14.tsv` (a VPS gyors próbája, `~/.pardes/gyors_proba_helyszam410`) | 0 találat; a 17 ismert hely javított (a 4.10 négy neve minősített mondatban, a számok az `elofordulasok.tsv`-vel egyeznek). Jelzés: 0/0. Vakfolt: a számláló (c) mintája a 4.5 „N helyén, M ószövetségi versében” alakot nem illeszti; ma nem takar el hibát |

## sece_homonim: a 3 nem_hiba-jelölt (a döntés előtti javaslat; a végrehajtás lent)
- G0639|H6565 → **hiba** (közepes biztonság): a token (Ézs 24:19, Hithpolel) a jelölt H6565B „to split” szócikkében áll (TBESH:8945).
- G1228|H6862 → nem_hiba (kontextus): Károli „az ellenség”, διάβολος.
- G5421|H0953 → nem_hiba (szinonim érzék): a H0953B helynév („Cistern of Sirah”).

Ezekkel a szűrt mintán a pontosság 4/6 = 0,67, továbbra is 0,8 alatt. Szűkítési javaslat a `nev` ágra (a TBESH „X of Y” alakú névjelentése); csak a H0953B-t érinti. A `sece_homonim_itelet`-hez a döntésig nem nyúltam.

## Bukó módban HIBA lett volna a sece_homonim-döntés előtt (6; a mai 5 lent)
SECE-HEBER-BETUCSERE (0,36), KAROLI-SZOTARI-ALAK (nyitott + 0), pontcim (0,67), sece_homonim (0,50), gondolatjel_nem_jelentes (a „kész” hamis), VERSSZAM-ELIRAS-IDEZET (elavult mérés).

## A sece_homonim döntés végrehajtása (DT1207, az integrátor döntése)
- `adat/sece_homonim_itelet.tsv`: G1228|H6862 és G5421|H0953 → `nem_hiba`; a G0639|H6565 sora kivéve (a séma csak `nem_hiba`/`nem_eldontheto` ítéletet ismer; ítélet nélkül a pár a DT1176 szerint hiba).
- A számláló: 1 hiba (G0639|H6565 → H6565B), 17 név szerint nyitott; `adat/hibaokok.tsv` sece_homonim `utana` 0 → 1 (csak ez a sor).
- A szűrt mérés újra: a mai kimenet 18 párjából 9 van a mintában; a G0639 újraítélve VALÓDI. VALÓDI 4 / ÁLPOZITÍV 0 / NEM ELDÖNTHETŐ 5 → pontosság 1,00 (n=9, kis minta).
- Utána bukó módban **5 okon** lenne HIBA: SECE-HEBER-BETUCSERE (0,36), KAROLI-SZOTARI-ALAK, pontcim (0,67), gondolatjel_nem_jelentes, VERSSZAM-ELIRAS-IDEZET.
- A záró szűkítési kör (sece_homonim `nev`-ág, SECE-HEBER-BETUCSERE szűkítései és 4 VALÓDI javítása) külön PR-ban, a #1224 és a #1237 után.

## Halasztva a C5 utáni záró körbe (az orkesztrátor döntése, 2026-12-14)
- A küszöbös lapok párjai: H7451 (HAMART-001) G0092 és G0093 `nem_eldontheto` marad, G2556 `nem_hiba`; H2416 (ANTROP-001) G2342 és G2934: B81-sor H2416C-re (független ellenőrzéssel, DT1176), és a számláló „animal”-glossza jelöltválasztási hibája. Olvasói hatás a küszöbös lapokon nincs.
- A sece_homonim `nev`-ág bővítése, a SECE-HEBER-BETUCSERE három szűkítése és 4 VALÓDI javítása; utána egyetlen újramérés, a 0,8 alatt maradóra „elfogadott pontosság” sor.
- A H7451 4.5-ös Strong-glosszája („nyomorúság: kár” a melléknévi tokeneknél is): az orkesztrátor külön méri.
- Megfigyelés (független ellenőr): a sece_homonim minta 4 VALÓDI eleméből hármat (G1404, G1587, G2342) az ítélettábla `nem_eldontheto`-ként tart; a mérés és a tábla régi feszültsége.

## Opus-átnézés a DT1207 ítéleteire (2026-12-14, az orkesztrátor döntése; DT-F241kmod)
- G0639|H6565 hiba és G5421|H0953 nem_hiba: megáll; a G0639 sorának kivétele a DT1176 szerint helyes.
- G1228|H6862: nem_hiba → **nem_eldontheto** (a TAHOT is a jelölt B-t címkézi; ismert értelmezési vita). A számláló: 1 hiba, 18 név szerint nyitott; a szűrt minta n=10, pontosság 1,00. A javító PR: `claude/f241-k54-g1228`.
