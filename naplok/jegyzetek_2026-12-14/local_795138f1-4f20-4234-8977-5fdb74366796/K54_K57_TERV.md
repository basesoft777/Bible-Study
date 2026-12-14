# F241-K54 és F241-K57: megvalósítási terv (a három D20-ág merge-e utánra)

*Készítette: Opus-tervező alágens az orkesztrátor (local_54a7cd44) kérésére, 2026-12-13, a main `49587a32f`-en. Kód nincs, commit nincs.*

Ágak: TB = `claude/f241-d20-thayer-bdb-9b0c2c`, TM = `claude/f241-d20-team-merge-c414d6` (#1198), D23 = `claude/f241-d23-generator`.

## (1) F241-K54 — számláló-pontossági kapu (kiindulás: a #1186 PR-leírásának „Kapu — csak terv” része)
- **Séma:** `adat/hibaokok.tsv` + három oszlop a `proveniencia` elé: `pontossag` = VALÓDI/(VALÓDI+ÁLPOZITÍV); `teljesseg` = megtalált/ismert az ok forráshelyeire (F286, F293, D23-leletek; álnegatív-minta); `meres` = a mérő TSV útja a `naplok/` alatt, `n=<minta>`. SEMA 2.88 bővül; új E51 a 3.11-ben (sehol nem foglalt).
- **Fájlok:** új `eszkozok/szamlalo_pontossag.py` (mérő TSV olvasása, újraszámolás, `split('\t')`); E51 a `eszkozok/ellenorzes/szabalyok.py`-ban az E49 `_folt_kapu_modul` mintájára; `eszkozok/folt_szamlalo.py --lista` adja a találatszámot; lépés a `push_elott.py`-ban és az `ellenorzes.yml`-ben (E-egyezés); `.claude/agents/szamlalo-ellenor.md` ÁLNEGATÍV móddal (a hívó megadja az ok ismert helyeit; `itelet` új értéke `ÁLNEGATÍV`).
- **Kapu (HIBA)** a base..head diff minden új, `szamlalo`-parancsában változott vagy `kesz`-re váltó `ok_id` sorára: a `meres` létező, a diffben szereplő `naplok/` TSV; sorszáma = a számláló találatszáma (mintánál `n=`); az újraszámolt `pontossag`/`teljesseg` = a mező. `kesz`-nél nincs találat → kötelező a `teljesseg`.
- **Küszöb és hatály:** javaslat ≥0,8 és n≥10 (n<10: csak „kis minta” jelzés) — **szerkesztői döntés**. Régi sorra nem hat (`-`), a pótló mérés név szerinti nyitott tétel (D22).
- **Sorrend:** a D23-okok beemelése (`adat/hibaokok_d23_jelolt.tsv`, 8 ok) a K54 előtt → hatályon kívül.
- **Tesztek:** `eszkozok/teszt_szamlalo_pontossag.py` (push_elott tesztlistájába): egyező mérés; eltérő sorszám; rossz pontosság; hiányzó mérőfájl; `kesz` `teljesseg` nélkül; n<10; régi sor; CI–push_elott E-egyezés.
- **Ütközés:** `hibaokok.tsv` (TB, TM, D23-beemelés); `folt_szamlalo.py` (TB +230, TM +361); `push_elott.py` (TB +1, TM +3); `SEMA.md` (TB, TM 2.93–2.98); `ellenorzes.yml` (TB, TM). A `szabalyok.py`-t és a `folt_kapu.py` logikáját egyik sem írja.
- **Már most írható:** `szamlalo_pontossag.py` + tesztek (fixture-ön), E51 a `szabalyok.py`-ban kapcsolatlanul, az agent ÁLNEGATÍV módja. **Merge után:** oszlopok, SEMA, push_elott, CI. **Becslés:** 3–4 session-óra (+ régi okok utólagos mérése okonként ~0,5 óra).

## (2) F241-K57 — a B19 lapszintű regresszió újraalapozása
- **Ma:** mérce `eszkozok/lapgen/regresszio.py`, hash-őr `hash_or_kapu.py` (push_elott + CI); `adat/kapu_modok.tsv` `hash_or` = `figyelmeztet`; referencia `lexikon/HAMART-001_{TUDOMANYOS,KIZARASOK}.md`, hash-sorok `naplok/F218_referencia.tsv` (188 bemenet, 21 új, 2 referencia); engedélyek `naplok/F218_elteres_engedely.tsv` (156 `sor`-kötésű, 1 `ok`-kötésű → a `sor` kötés miatt avult el).
- **Lépések** (a három merge és a #1190 után, a végső main-en):
  - (a) új `eszkozok/lapgen/ujraalapoz.py --id HAMART-001`: újragenerál olvasási naplóval; a bemenet-hasheket a naplóból számolja (`regresszio._olvas` + sha256); a nem olvasott sorok kiesnek, az újak bekerülnek; fejléc `forras=`/`ts=`; az engedélyfájlból csak a fejléc marad, új sémával; piszkos munkafán megáll.
  - (b) regresszió üres engedélytáblával a jóváhagyott lapra (ismert állapot) → szakaszos eltéréslista = **az összevont C5 bemenete**; próza: orkesztrátor + független olvasó, generált szakaszok: D20-számlálók (D25 (3)).
  - (c) a kiadás után `--kiadas` mód: a referencia az új kiadott lap → 0 diff, 0 engedély.
- **Engedélytábla új sémája:** `id fajl szakasz ok_id kotes regi uj elvart_db dontes_ref proveniencia`; `kotes` ∈ {`minta`, `ok`} (a `sor` megszűnik); `ok_id` kötelező, FK a `hibaokok.tsv`-re. Új SEMA-szakasz a TM 2.98 után.
- **Kapu:** E52 (séma + FK) a push_elott-ban és a CI-ben; a `/kiadas` és a C5 lépésként: `regresszio.py --id HAMART-001 --teljes --mod kiadas` → 0 engedély nélküli sor.
- **Tesztek:** `eszkozok/lapgen/tesztek/teszt_regresszio.py`: ismeretlen `ok_id` → `MerceHiba`; `sor` kötés → hiba; `ujraalapoz` fixture-repón (hash = `_olvas`+sha256, engedélyfájl kiürül, utána 0 diff); kétszeri futás azonos.
- **Ütközés:** a TB/TM/D23 nem írja a `regresszio.py`-t, `hash_or_kapu.py`-t, az `F218_*`-ot és a `lexikon/HAMART-001*`-ot; átfedés csak `push_elott.py`, `SEMA.md`, és az FK miatt a beemelt D23-okok listája.
- **Már most írható:** `ujraalapoz.py`, a `regresszio.py` kétsémás betöltője, a tesztek. **Merge után:** futtatás, SEMA, E52. **Becslés:** 3–4 session-óra + ~0,5 óra futtatás; a C5 megítélése külön.

## Közös sorrend
három merge → D23-okok beemelése → K54 → K57 (a)(b) → összevont C5 → kiadás → K57 (c).

## A K54-bekötéshez: a második mérőkör kapu-kérdései (#1211, 2026-12-13) — orkesztrátori döntések
1. Csupa-javított `kesz` ok teljessége 0/0 (nincs élő ismert hely): NEM hiba; a kapu „nem értelmezett” jelzést ad, a `teljesseg` mező `-`, a `meres` a mérőfájl.
2. `nyitott` ok 0-s számlálóval (SECE-HEBER-BETUCSERE, KAROLI-SZOTARI-ALAK): ellentmondás → HIBA: a számláló vak vagy az állapot elavult; a bekötés előtt rendezni (KAROLI teljesség 0/1 → a számláló vak).
3. `hibaok_szamlalo.py --ok sece_homonim_alsor --lap-kimenet` RuntimeError a 4 lapos előnézeten: hiba, javítandó (a SECE-homonim kör vagy a K54-bekötés).
4. Teljesség 0/n, élő helyen: gondolatjel_nem_jelentes 0/4, KAROLI 0/1 — a számláló vak; a HELYSZAM 0/1 és LAPON-BELUL 0/2 a D23-körre ment; SECE-HOMONIM-ALSOR 0/1 az ANTROP befagyasztott lapján (nem mérhető).
