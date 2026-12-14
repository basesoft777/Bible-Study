# F241 — MOTIVUM-HIV-AZONOSITO: más motívum nyers azonosítója a 6. szakasz indoklásában (2026-12-14)

**Mért lelet:** 2 → 0 link nélküli más-motívum-azonosító a három próbalapon (`python eszkozok/d23_szamlalok.py --ok MOTIVUM-HIV-AZONOSITO`; előtte: HAMART-001 2692–2693. sor, `TEREMT-002`); a kiadási mód B-BUKÁS-a (`motivum_id.talalatok`) ezzel megszűnik, az A/A′ (GK-27 átnézés-sor) a C5-é marad.

Proveniencia: scope=TEREMT-001, HAMART-001, ISTENTISZT-001 gyors próba (munka mód) | forras=VPS `/home/biblialex/wt-motivumhiv`, gépsoron át (`--kizarolagos`); előtte: origin/main `ebb95e10a` → `~/.pardes/motivumhiv_elotte`; utána: `f42782370` → `~/.pardes/motivumhiv_utana` (VPS), a javítókör utáni `3738bdb2e` → `~/.pardes/motivumhiv_utana2` (helyi gép, a helyi gépsoron át); mindkettőn 0. A gyors próba laponkénti (nem zajos) találatszáma előtte és utána azonos: TEREMT 2, HAMART 4, ISTENTISZT 4 | ts=2026-12-14

Alap: a szerkesztő 2026-12-14: „folytassuk a munkát”; a terv: `naplok/F241_KIADASI_MOD_FELMERES_2026-12-13.md` 1a. és 3. szakasz (B). Szerep: gazda, Opus 5.5 (a session tényleges modellje: claude-opus-5-5; egyezik). Kódolás: Sonnet 5.5 alágens; független ellenőr: Opus 5.5.

## A javítás (a lánc végig)

1. **Generátor.** `szamitas/kereszthiv.py`: a `[ID: …]` motívum-hivatkozás darabja (`IndokResz`) a másik motívum olvasói nevét is hordozza (`motivum_nev(b, motivum)`: B02 `ui_cimke`; ha nincs, a lap megáll). A 8. szakasz (`szamitas/kapcsolatok.py`) ugyanezt a függvényt hívja. `adat/lapgen_sablonok.tsv` `s6.motivum`: `[{nev}]({motivum}_TUDOMANYOS.md)` — a név a motívumlap linkjével, betűre a 8. szakasz linkjének alakjában. A 3. szakasz (`megjelenites/md/kizart.py`) ugyanezen az úton rajzol.
2. **Adat a forrásban (B76).** `adat/olvasoi_indoklasok.tsv` új sor (HAMART-001, `e1769f4fafac`; a `jeloltek.tsv` 442–443 azonos szövegére): „A két hely (Jer 4:23, 4:28) egy közös ajánlásból jött; a Jer 4:23 a [ID: TEREMT-002] motívum tagja.” A régi idézett név („תהו/בהו (tóhú/bóhú) — teremtés-visszavonás”, nem a TEREMT-002 mai neve) nem áll a link-név mellett; a Jer 4:28 sorában nem áll a Jer 4:23-ra szóló, félrevezető indok. Döntés: DT-F241mh (az integrátor, a felhasználó felhatalmazásával; `dontesek/uj/f241-motivum-hiv-azonosito.md`).
3. **Számláló.** `eszkozok/d23_szamlalok.py --ok MOTIVUM-HIV-AZONOSITO` (a `motivum_id.talalatok` logikája, az `olvasoi_kapu.MOTIVUM_ID` mintájával); ok-sor: `adat/hibaokok.tsv` `MOTIVUM-HIV-AZONOSITO` (előtte 2, utána 0).

A HODIT-001 (1Móz 6:4) és a MENNY-001 (1Móz 14:5) `[ID: …]`-indoklásához nem kellett B76-sor (régi idézett név nincs bennük); a generátorjavítás után linkelt nevet kapnak. Lapgenerálással nem igazoltam (nem próbalapok, nem kiadottak).

## A C5-listára (lapmondat a kiadott HAMART-001-en)

- 6. Kereszthivatkozások, Minősítés, Jer 4:23 és Jer 4:28 „Indok” cellája — régi: „Egy másik motívum tárgya: A Jer 4:23 a „תהו/בהו (tóhú/bóhú) — teremtés-visszavonás” motívum (TEREMT-002) tagja”; új: „Egy másik motívum tárgya: A két hely (Jer 4:23, 4:28) egy közös ajánlásból jött; a Jer 4:23 a [Tohu va-vohu](TEREMT-002_TUDOMANYOS.md) motívum tagja.”
- Kolofon, forrástábla, „Motívumtábla” sora: a felhasználó szakaszok közé bekerül a „6. Kereszthivatkozások” (a 6. szakasz most olvassa a B02-t).
- A B76 a jóváhagyás bemenete (`konfig.JOVAHAGYAS_BEMENETEK`): a HAMART-001 GK-27-ítélete ettől is ELAVULT; a C5 átnézés-sorának `lap_commit`-ja ez után legyen.

A TEREMT-001 és az ISTENTISZT-001 lapon látható változás nincs (csak a megjegyzésbeli bemenet-hash).

## Ellenőrzés

- Független ellenőr (Opus), `34c98e763..f42782370`: ELTÉRÉS 3 tétel — (1) E46: a gépi térkép kézzel írva → `lapgen_terkep.py --ir` (`0305305c5`); (2) a B76 `dontes_ref`-je terv, nem döntés → DT-F241mh; (3) a Jer 4:28 sorában a Jer 4:23-ra szóló indok (előzmény) → tartalmi kérdés az orkesztrátornak, döntés (a) (`3738bdb2e`). Újraellenőrzés a különbségre (`f42782370..3738bdb2e`): RENDBEN (E46 0, E26 0; a B76-sor és a döntéssor a SEMA 2.74 és a DONTESEK-forma szerint).
- VPS teljes kapu (`push_elott.py`, a `f42782370` fején): az E46 és a belőle következő `test_szabalyok` E16/E46 bukás a javított térképpel megszűnik; a `olvaso_szerver/teszt_tervor.py` sémabukása (`ix_vers_szabaly_pont_…` index hiánya) a közös VPS-adatbázis régi sémája, nem ennek a diffnek a része.

## Technikai döntések (DT920)

- A link a sablonszövegben áll (`[{nev}]({motivum}_TUDOMANYOS.md)`), nem `Jel`-darabokból: a `lista(lathato)` elem csak `Lathato` lehet; előzmény: `d12.forrassorok`, `kz.bevezeto`, `s6.strong`.
- A közös névfüggvény a `szamitas/kereszthiv.py`-ba került (a `kapcsolatok.py` már onnan importált); a hibaüzenet „8.:” előtagja elmaradt (teszt nem állította).
- Az új teljes kaput a javítókör után nem futtattam újra a VPS-en (a gépsorban három másik gazda várt); a javítókör különbsége (térkép, docstring, egy B76-sor, döntésfájl) a gyors próbán és a CI-n mérve.
