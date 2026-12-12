# A „forras” tag átadója (2026-12-12, leállás). A részletek: forras_jelentes.md, b55_meres.md, sece_besorolas/ne_bontas.md.

- **ALVIL-001 névtábla-lánc.** Az `adat/olvasoi_nevtabla.tsv`-be beírt sorok:
  - (1) `ok_leiras_cella` | szótári összevető hely… | „A szótár a szócikkében idézi a verset, de a szó nem áll benne” | a `külön sor` okozta (a B56-megjegyzés is erre változott, DT-F241tm12 (B));
  - (2) `ok_cella` | a Septuaginta többlete, a héberben nincs seól | „A Septuaginta többlete, a héberben nincs seól” | `külön sor`;
  - (3) `ok_leiras_cella` | ugyanez az ok | „A görög fordítás ᾍδης-t hoz, a héber szövegben nem a seól áll” | `külön sor`;
  - (4) `ok_cella` | a Károli-szó itt más szót fordít | „A Károli-szó itt más szót fordít” | régi hiány (a ciklus 1. köre).
  - A ciklus további körei: `alvil_nevtabla_lanc.log`.
- **ALVIL-001, `adat/jeloltek.tsv`.** 731. sor: 18 → 15 vers; 732. sor: 68 → 67 vers (a B06-megállás, a `külön sor` okozta).
- **B55.** 1116 sor beírva, a megálló kapuval (`b55_ujrair.py`), és mérve. A lapgen-tesztek: 72 OK. A `teszt_sqlite_epit` 1 ERROR-ja nyitott lelet: minden `res_forras`-motívum befagyasztott.
- **SECE.** 338 → 0 hiba. 56 javítósor, 48 nem_hiba, 227 nem eldönthető (231 nyitott); a bontás: `ne_bontas.md`.
- **B81.** 30 sor, okhoz kötve. A `sece_homonim_itelet.tsv`-ben 18 sor.
- **CI.** ellenorzes.yml K22 (szótövező) és K23 (gerincteszt); a `push_elott.py`-ban 3 sor. A `--ci-egyezes` RENDBEN, a folt-kapu a munkafán RENDBEN (a lánc előtt mérve).
- **Hátravan:**
  - a lánc eredménye: lefutott-e az ALVIL-001, mi a következő megállás;
  - a folt-kapu újrafuttatása a lánc után;
  - a 7-es ok (más szó a Károli-fordításban) megjegyzése belső zsargon, ezért ha ez kerül sorra, a ciklus megáll.
- **Futó gépsori jegy.** `alvil_nevtabla_lanc.py` (pid 4157065), jegy: „forras: ALVIL-001 nevtabla-lanc 2 (d20-team)”. Leállítani nem szabad.
