# Feladat a Codexnek — számláló-pontossági mérések a K54 kapuhoz: a hiányzó és a kis mintás okok (egymásra épülő csomag), 2026-12-18

**Csak ezt a feladatfájlt hajtsd végre; más kérdésfájlt ne kezdj el.**

*Kiadta: az F241 orkesztrátora, a szerkesztő kérésére („még adjunk 3 feladatot a codexnek”, 2026-12-18).*

*A K54 kapu (`python eszkozok/szamlalo_pontossag.py --allapot`) ma figyelmeztető módban fut. Bukó módban ezeken lenne HIBA:*
- *`HU-ILLESZT-SZEMELYJEL`: **nincs mérés**;*
- *`HEBER-SORREND-MAGYAR-ATRENDEZ`: **nincs mérés**;*
- *`SECE-HEBER-BETUCSERE`: 0,36. Ezt egy másik Codex-feladat rendezi, **ne nyúlj hozzá**.*

*Kis mintával (n vagy k < 10, a küszöb nem alkalmazható):*
- *`KAROLI-SZOTARI-ALAK` (k=6);*
- *`VERSSZAM-ELIRAS-IDEZET` (n=1, k=1);*
- *`LAPON-BELUL-ELLENTMOND` (n=1, k=2).*

*A cél: minden okra legalább 10 elemű pontossági (és ahol értelmezett, teljességi) mérés, a `adat/szamlalo_meresek.tsv` sémája szerint. A kimeneted **javasolt mérési sor és ítélettábla**; a táblába az orkesztrátor viszi be.*

**Modell:**
- fő menet: **`gpt-6.1-sol`**;
- a 3. lépés alágense: **`gpt-5.6-luna`**.

Astrát ne használj. A fejlécbe lépésenként a tényleges modell kerül, a forrással.

## Meglévő szkriptek és szabályok

| mi | hol |
|---|---|
| a kapu és a mérés szabálya | `eszkozok/szamlalo_pontossag.py` (`--allapot`); a sémák: `adat/SEMA.md`, a `szamlalo_meresek.tsv` és a `hibaokok.tsv` szakasza |
| a számlálók | `python eszkozok/folt_szamlalo.py --ok <OK>`, `python eszkozok/hibaok_szamlalo.py --ok <ok>`, `python eszkozok/d23_szamlalok.py --ok <OK>` (a `hibaokok.tsv` `szamlalo` oszlopa mondja meg, melyik) |
| a független mérés módszere | `.claude/agents/szamlalo-ellenor.md` (VALÓDI / ÁLPOZITÍV / NEM ELDÖNTHETŐ; ÁLNEGATÍV mód: MEGTALÁLT / ÁLNEGATÍV). **Ezt a módszert kövesd.** |
| a meglévő mérések mintája | `naplok/K54_meres/` (például `SECE-HEBER-BETUCSERE__2026-12-14.tsv`), `naplok/F241_K54_ujrameres_1_jelentes.md` |
| a héber szórend friss lelete | `naplok/KULSO_DEEPSEEK_heber_sorrend_2026-12-16.md`: a 49 jelzésből 41 álpozitív lehet. **Ezt mérd, ne vedd át.** |

**A Károli-szótövező a mai `main`-en még a régi:** a négy Codex-kör diffje nincs bent. A `KAROLI-SZOTARI-ALAK` mérését a mai `main`-en végezd, és jelöld, hogy a diffek után újra kell mérni.

## Munkamód — kötelező

- Magyarul írsz. Csak olvasol, és csak az alább felsorolt új fájlokat írod a `naplok/` alá. Adattáblába nem írsz. Nem commitolsz, nem pusholsz.
- TSV: `split('\t')`, a `csv` modul nélkül. A számlálókat a repón csak olvasva futtatod.
- **A minta véletlen és megismételhető:** `random.Random(20261218)`. Ha a teljes halmaz kicsi, írd le, és ne töltsd fel mesterségesen.

## A lépések egymásra épülnek; ha egy lépés bizonytalan, állj meg ott

### 1. Futtatás és mintavétel

Az öt okra futtasd a számlálót, és vegyél legalább 20 elemű mintát; ahol kevesebb van, az összeset.

A teljesség (ÁLNEGATÍV mód) ott kell, ahol van ismert hely: a `hibaokok.tsv` és a korábbi naplók szerint.

**Megállás:** ha egy számláló nem fut, az okot jelöld, és lépj a következőre.

### 2. Ítélet visszakövetéssel (fő menet)

Mintaelemenként: a lap vagy a tábla mondata → a sablon- vagy kódág → a bemeneti mező, majd ítélet egy sor bizonyítékkal.

Okonként: pontosság, teljesség. Ahol 0,8 alatt van, **szűkítési javaslat** a számlálóra: melyik minta okozza az álpozitívokat.

**Kimenet:** okonként `naplok/K54_meres/<OK>__2026-12-18.tsv`, a meglévő fájlok szerkezetében.

### 3. Vak második vélemény (alágens: `gpt-5.6-luna`)

Okonként 5 véletlen mintaelem, a te ítéleted nélkül. Az eltérőket az adat vagy a versszöveg alapján vizsgáld felül.

### 4. Javasolt mérési sorok

Okonként egy sor a `szamlalo_meresek.tsv` sémája szerint (n, k, pontosság, teljesség, proveniencia). Ahol 0,8 alatt marad: a szűkítési javaslat, vagy az „elfogadott pontosság” sor szövege; erről az orkesztrátor dönt.

**Kimenet:** `naplok/KULSO_CODEX_k54_meresek_sorok_2026-12-18.tsv`.

## Összesítő

`naplok/KULSO_CODEX_k54_meresek_2026-12-18.md`:
1. **Fejléc** lépésenként a modellel.
2. **Okonként:** n, k, pontosság, teljesség, a küszöbhöz képest.
3. **A szűkítési javaslatok,** várható hatással.
4. **Az alágenssel való eltérések.**
5. **Mi lenne a kapu állapota bukó módban ma** (a SECE nélkül).
