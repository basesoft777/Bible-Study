# F241 — kapitányi átadó (2026-12-22 délelőtt)

*A szerep: orkesztrátor, a terv kapitánya (D41). A kért modell `claude-opus-5-6` (a szerkesztő, 2026-12-22: „Az új Kpaitány / nem most már 5.6 legyen”), effort medium (D42). Írta a `local_3161cd7c` kapitány, 300 ezer token fölött. A szerkesztő mondata szó szerint: „adjuk át a kapitány szerepet”. A közös jegyzetmappa: `C:\Users\bases\AppData\Local\Claude-Data\claude_pzs8sxrjxfjjc\side-session-notes\local_6d5da992-e3c7-4d6f-9096-937cfdd20c81\`; minden alább hivatkozott brief és terv ott van.*

## A lényeg: irányváltás a KI16-ban (a szerkesztő, 2026-12-22)
Kiderült, hogy a hibajavítás foltozásba csúszott. Három jele volt:
- a számlálók egy része csak a rögzített listát nézte a lapon;
- a kézi javítások kódba írt listákban álltak;
- a nyers adat mellett javítórétegeket tartottunk karban, és 21 program közül 11 nem illesztette rá őket. Példa: az ISTENTISZT 831-es helyén a hibás „26:35” látszik.

A szerkesztő döntései, szó szerint:
- „igen, előbb a számlálók rését javítsa”
- „Védjük ki!”
- „Igen, írd be”
- „Igen, add át”: az új kész-feltétel. Az ok akkor kész, ha a teljes hatókörű mérésen 0 a maradék. A kivétel nem nulláz: külön szám, és csak igazolt forrás-egyedi hibára adható.
- „Nem mondtam hogy a forrástábla javuljon. Hanem azt hogy az adat javuljon. És ezzel dolgozzon minden fogyasztó. És ne javitó rétegeket tartsunk karban.”
- „Igen, folytathatja”
- „Változás Sonnet 5.6 model ás Opuis 5.6 modell lesz az alapértelmezés az új sessionokban”

**Figyelem:** a „hogy a generátor javuljon” mondatot ne idézd erre az ügyre. Egy 2026-12-10-i, más ügyről szóló döntésből való, és a szerkesztő kifogásolta.

A tervek és a bírálat:
- `foltozas_terv_2026-12-22.md`, `foltozas_terv2_kiegeszites.md`, `foltozas_terv3_kesz_feltetel.md`, `foltozas_terv4_egyretegu_forras.md`;
- `biralat_jo_irany_2026-12-22.md`. A „kisebb út”, vagyis a szabály az importban, elvetve, mert az is réteg. A többi pontja beépült.

## Merge-sorrend
1. Mérő-PR
2. Kapu-PR
3. BDB-egyrétegű forrás
4. #1355 (KI16.7)
5. Kis mérő-PR: az L11 kulcslista újraépítése a #1355 tábla-hash-ére
6. KI16.9-jelentés
7. „KI18.1 indulhat”

A #1349 (KI16.8) független, de a `hibaokok.tsv` miatt sorban olvad be.

## Élő sessionök
| szerep | session | állapot |
|---|---|---|
| mérő-utód, KI16.7-M | local_c0e4a7fe | Ág `claude/f241-ki16-7-mero`. Az E56 F3 (a) döntésem szerint javítva: mérőváltozásnál az alapot az új mérővel újraméri, 6 teszttel; élesben a romlás 0. Hátra: commit, push, PR, Opus-kör, KÉSZ. Brief: `KI16_7_mero_res_brief.md`. |
| kapu-utód, KI16-K | local_897d48e6 | Ág `claude/f241-ki16-folt-kapu`, munkafa `D:\Claude\Bible-Study\f241-ki16-folt-kapu-b981ac`. Menet közben Opus 5.6 lett; jóváhagytam, a jelentésbe kerül. Egy félbehagyott merge áll, SEMA.md-ütközéssel. Brief: `KI16K_utod_szukitett_brief.md`: `bdb_forras_kezi.tsv` nincs; új kész-feltétel; a leltár befagyasztva; közös fájl a mérővel (`lap_hibaszam.py`) és a G3-mal (`terv_futtat.py`). |
| BDB-egyrétegű forrás | local_3479876d | Új worktree a main-ről. Brief: `BDB_beolvaszto_brief.md`, benne a „Pontosítás”: mind a 21 fogyasztó átáll, a 831-es hely az övé, a ZAROJEL nyitott maradék, az `eredet` mező csak jelöl. **Plusz két HAMART-hiba:** a „16:10” Ézs/Jer (BDB-KONYVFELOLDAS, az adatban), és az „arab […]” (a DT1018 KIVETEL megszűnik a `bdb_sefaria_csere.py`-ban). |
| javító utód, KI16.7/8 | local_52894e18 | A kontextusa a küszöbnél jár; átadója: #1375 (`naplok/F241_KI16_javito_atado2_2026-12-22.md`). A #1375 CI-ja bukott, mert a 21. sor egy másik nyitott PR döntés-helyőrzőjére hivatkozik; a javítást kértem tőle. A #1355 TARTÁS-ban áll (kézi sorok); a teendői: `...\local_b7ad8861-...\KI16_7_teendok_kapu_utan.md`. A #1349 KÉSZ (CI zöld), de merge előtt kell a teljes `push_elott` a VPS-en, a fej 5f4635b0f (MUNKAMENET 394, F276); ezt kértem tőle. Ha nem bírja, az utódja viszi. | <!-- atado-tortenet -->
| KI18.1 kiadás-gazda | local_74a5c474 | Készenlétben. Tudja, hogy a C5 előtt táblánként kimutatja a foltokat. |
| ütemező-kapitány | local_047eee65 | **Független, nem nekünk jelent** (a szerkesztő: „az független feladat kapitánya, nem tartozik hozzád”). Közös fájlok: `terv_taskok.tsv` (a KU12.5 bent, 14 oszlop) és `terv_futtat.py` (a G3 előre megy). |

## Nyitott ügyek
- **A main-en a `--ki18-kapu` 13 F1-hibával bukik** („elavult mérés”). A KI18.1 előtt rendezni kell.
- **A KI16.5 és KI16.6 kesz-sora** a kapu-PR után kerül be, az új kész-feltétellel. A KI16.5 E56-bukásának oka a felülírt scratch-mappa.
- **D55 doku-PR** (`.claude/commands/gazda-indit.md` 36: a gazda modellje `claude-opus-5-6`): egy Sonnet-alágens futtatja, ág `claude/f241-d55-modellvaltas`. Ellenőrizd, bent van-e.
- **A KI16.7 5–6. lelete** (Préd 8:11 sorrend, 2Móz 20:24 betoldás): meglévő úton le a lapról, vagy KU6 és a KI16.9 jelentésének „ismert, a lapon maradó hibák” szakasza.
- **OLVASO-GYORS PR:** a `blokkok.py` 1020–1022. sorában a `betu_javit` ↔ `heber_sorrend_javit` sorrendje. A KI16.8 után.
- **`teszt_kartya` BdbJelekFeloldasa:** a main-en bukik; kis PR és KU a gyökérokra.
- **A „1Krón 12:16” lelet** (egy másik rendszerező sessionből) nem igazolt: a lapon mindkét előfordulás helyes.
- **A fizetős API-kód** `claude-sonnet-5-5`-öt használ; az átállás pénzkérdés, a szerkesztőé.
- **Az alkalmazás csak a hívó modelljénél nem magasabbat indít.** Ezért 5.6-os sessiont 5.6-os kapitány indít.
- **A tanulság** („a kész csak teljes mérésen”, „javítóréteg nincs”) a kapu-PR CSAPDAK-szövegébe kerül.

## A kapitány döntései ebben a sessionben (a felhatalmazással)
- #1357 merge (ac58e20e).
- A KI16.7 8 lelete: 1–4 → számlálórés.
- Az 1Kir 18:24 mondat (KI16.8) javítása.
- A KI16.8 előrevétele.
- A mérő E56 F3 (a).
- Az L11 lista külön PR-ban.
- A kapu 20 újranyitása.
- A fejléc-hash változása elfogadva.
- A kapu-utód 5.6-tal folytathat.
