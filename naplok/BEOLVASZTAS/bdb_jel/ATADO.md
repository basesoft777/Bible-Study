# F241 KI23.7 — átadó (2026-12-26, claude-opus-5-6)

**Kész:** a végleges C (`381f9bd0e`) be van fésülve, a lánc a D80 sorrendjében egyben lefutott, a négy lista commitolva. Számok, bukó esetek, nyitott helyek: `JELENTES.md`.
- Ág: `claude/f241-ki23-7-szal`, munkafa `~/wt-f241-ki23-7`. Döntések: `~/.pardes/briefek/KI23_7_dontesek.md`, `KI23_7_zaro_brief.md`.
- **A munkafában nem minden fájl áll a lemezen** (`skip-worktree`): lista `git ls-files -v | grep '^S'`.

## A beírás sorrendje a főpróbán (a C után; lista ott már nem készül)
1. `folt/atvaltas.patch`, majd `bdb_vers_jelentes.py --ts <nap>`: külön commit a naplóval; a két szótári tábla, a `bdb_szakasz_hu` és a versmegfeleltetés hash-e nem változhat. Utána `folt/cimke.patch`, `folt/olvaso_elrejt.patch`, és a tábla újra.
2. `h6307.sh` (visszavonás a `bdb_pr` naplóban). Elavult B78-sor most nincs.
3. A `csere/h0423_mert_szorend_sorok.tsv` sorai a `bdb_igehely/mert_szorend.tsv` végére; `csere/ki23_7_kivetelek.tsv` (lánc: `ki23_7`), `csere/h0423_szorend.tsv` (`ki23_7h`).
4. `folt/alaki_tablak.patch`, `folt/egyes_jel.patch`, a `bdb_jel/` mappa a fában; `csere/rovidites_jel.tsv` (`ki23_7j`); utána `folt/h0558_javitosor.patch`.
5. `folt/kieses_kapu.patch` (a lenyomat benne a commitolt listáé); `csere/kieses_jel.tsv` (`ki23_7k`).
6. Minden írás után `hu_illeszt.py` és `bdb_vers_jelentes.py`, saját commitban; a végén `regi_hash.py`, utómérés mindkét módban, visszajátszás.

A minta: `ujrafuttat.sh` (a listákat is újraszámolja; kétszer futtatva bájtra azonos listát és táblát adott). Idő: kb. 95 perc, ebből az utómérés 35.

## Csapdák
- Futó bash-szkriptet ne írj felül helyben: új fájl, majd `mv`.
- A lista fejlécébe az `ALAP_COMMIT` kerül; a próbaklón saját HEAD-je helyi commit, azt a közös szűrő nem látja.
- Az X11 újramérése a `jelek.py` két futását kéri (`--eredeti` nélkül és a C előtti állapottal), git-klónban, mert a `vak_iteletek.py` régi commitból olvas.

## Klónok (`~/.pardes/ki23_7/`, a végén törlendők)
`veg3/fa` (a végállapot), `veg/fa` (az első futás), `alap894`, `x11`. A `~/.pardes/ki23_5/utod/j5/proba9/klon` a végleges C beírt állapota; a `veg*` klónok az objektumait használják, ezért előbb nem törölhető. Mérések: `meres/`.
