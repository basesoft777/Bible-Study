# KI16 számláló-csomagok — közös specifikáció (mérő-gazda, 2026-12-21)

Alap: D53; terv: `naplok/F241_KI16_TERV_2026-12-21.md` (3. pont: a 14 ok fájl:sorral; 4. pont: task-sorok). Vizsgalista: `naplok/KI16_meres/ki15_leletek.tsv` (oszlopok: ok_id, lap, lelet, sor_ki14, idezet).

## Cél
Az ok számlálója a KÉSZ LAP SZÖVEGÉT nézi (nem a táblát): egy `*_TUDOMANYOS.md` fájlt soronként. A számláló az ok MINDEN előfordulását keresse, ne csak a vizsgalista idézeteit: az ok oka (generátor-sor / adat / próza) alapján írt MINTA az ok jellegzetes alakját jelöli. A vizsgalista a teljességi mérce (álnegatív-teszt): minden rá eső sort MEG KELL TALÁLNI. Álpozitívot is kerülni kell (a találat a lapon valódi hiba legyen; ami nem hiba, azt nem számolja).

## Kötelező interfész (a KI16.4 kapu ezt importálja — ne térj el)
Minden modul (`generator.py`, `adat.py`, `proza.py`) a `eszkozok/ki16_szamlalo/` mappában, és:

```python
OK_IDK = (...)                       # a modul okai, pl. ('KI-ATLAG', ...)
def talalatok(lap_id: str, szoveg: str) -> list[tuple[str, int, str]]:
    """(ok_id, sor_szam (1-tol), idezet) -- a lap teljes szovegere; tiszta fuggveny, nincs fajl/halo/DB."""
```
- A lap szövegét UTF-8-ból, NFC-re normalizálva add át; a sorszám az eredeti szöveg 1-alapú sora.
- CLI: `python eszkozok/ki16_szamlalo/<modul>.py --elonezet <mappa> [--lap HAMART-001 ...] [--tsv <ki>] [--proba-ki15 <ki15_leletek.tsv>]`
  - `--elonezet`: a mappa, amelyben `lexikon/<ID>_TUDOMANYOS.md` van (pl. `D:/Claude/scratch-ki14/lap`); alapból mind a 4 lap (HAMART-001, ISTENTISZT-001, TEREMT-001, ANTROP-001), ami megvan.
  - kiírás: ok_id-nként `<ok_id>\t<lap>\t<találatszám>`, a végén a modul összes találata; `--tsv`: `lap\tsor\tok_id\tidezet` fejléccel (a szamlalo-ellenor ezt olvassa).
  - `--proba-ki15`: a vizsgalista modulhoz tartozó okainak minden sorára kiírja `MEGTALÁLT` / `ÁLNEGATÍV` (a sor_ki14 mezőben több szám lehet vesszővel: mindegyik helynek kell találat ±0 sorban; ha a lap sorszámozása a KI14 óta ugyanaz, mert a KI14-lap a bemenet, a sor pontos). Kilépési kód 0 csak ha MINDEN sor MEGTALÁLT; egyébként 1.
- TSV: `split('\t')`, `'\t'.join()`; `csv` modul tilos. A fájl docstring + importblokk után a `sys.stdout/stderr.reconfigure(encoding='utf-8')` wrapper (CLAUDE.md „Shell”). Héber/görög/magyar szöveget tartalmazó kódot nem inline `bash -c`-vel futtatsz, hanem fájlból.
- Teszt (`teszt_<modul>.py`, unittest vagy sima assert-fájl, `python eszkozok/ki16_szamlalo/teszt_<modul>.py` zöld): (a) pozitív: az ok minden vizsgalista-idézete egy rövid szintetikus lapszövegben találat; (b) NEGATÍV: legalább egy jó (nem hibás) mondat NEM találat okonként; (c) a valódi KI14-lapon a vizsgalista minden sora MEGTALÁLT (ha a lap a gépen megvan, különben skip).
- Konstans, ami a lapból nem derül ki (pl. a helytelen alak): a terv 3. pontjának fájl:sorából olvasd a generátor/adat forrását, és dokumentáld a modul fejében: az ok, a hiba alakja, a minta oka, a kizárt álpozitív-osztályok.

## Munka- és írási szabály
- Csak a task `irhato` fájljait írod (a worktree-ben). A javításhoz (lapbemenet: generátor, adat, próza) nem nyúlsz.
- Commit magyarul, `F241-KI16.<n>: …`, Co-Authored-By sor a tényleges modellel; UTF-8 fájlból: `git -c i18n.commitEncoding=UTF-8 commit -F <fájl>`, soha `-m`. Push csak a saját `claude/f241-ki16-<n>-…` ágra. Merge nem a tiéd, PR-t nem nyitsz (a mérő-gazda nyit).
- Lapgen-futás helyben tilos. Nyers adat kivonata, nem teljes tartalma jön vissza a válaszba.
- A válasz legfeljebb 8 sor: következtetés / bizonyíték (fájl, parancs, találatszám laponként) / akadály / következő lépés. A vizsgalista egy sora, amely a lapon nem található, megállás és jelentés (a lelet maga hibás lehet), nem szűkítés.
