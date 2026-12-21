# F241 — átadó: a MiniMax-gazda (utód, claude-opus-5-5) → a következő MiniMax-gazda (2026-12-21)

**Ok:** a kontextus túllépte a 300 ezret (D45); lépéshatári átadó. A folyamatban lévő lépés, a #1317 MiniMax-javítóköre, kapitányi kérdésen áll. Az utódot a kapitány (`local_c39d3b73-…`) indítja; minden KÉRDÉS, ÁLLAPOT és KÉSZ hozzá megy. Az üzenet kb. 1200 karakter; a részletek a kapitány jegyzetmappájába, az `mm_gazda\` alá kerülnek.
**Szabály** (a szerkesztő, 2026-12-20): a gazda csak előkészít. Ez a klón, a bemenet, a mérce (piros teszt), a `/goal` szövege és a budget. Kódot, javítósort és ítéletet nem ír; kivétel csak a mérce saját hibája. Egy hook ezt gépileg is őrzi: írni csak tesztfájlba, `naplok/**`-ba, a scratchpadbe és a jegyzetmappába lehet.

## 1. #1330 — KÉSZ, bent (c2af8807e)
A javítókör: mérce 344f3af49, MiniMax-kód 9f31f9c46 (1 futás, 2,7 perc), mérés f0090d884. Az eredmény: hiba 1 (G3568), nyitott 38, pontosság 0,94; az aq) 22 tétel. Az Opus-újraellenőrzés egyetlen lelete (30 változás, nem 29) a jelentésben javítva. A CI-ben a ready-futást a draft-futás concurrency-je megszakította, ezért `gh run rerun`-nal kellett újraindítani.

## 2. #1317 + B0-9 — NYITOTT, kapitányi kérdésen áll
- **Ág és worktree:** `claude/f241-ki16-thayer-cimkek`, `D:\Claude\Bible-Study\f241-ki16-thayer-cimkek`. A main be van olvasztva (13a0b80cc). A mérce: 7a94ae272 (E1–E6 + D7, 19 várt/tiltott érték, kapubővítés), plusz 8305d9d34 (változás-kapu a teljes táblán: `naplok/F241_KI16_1317_fej_elotte.tsv`, és 3 új tiltott érték).
- **A kapitány D7-pontosítása, 2026-12-21:** G1577 = „gyűlés”; G3122 = „különösen, főként, leginkább, mindenekfelett”; a D7(a) jelölője csak a „különösen + szó”; „a többi csonkos glossza a változás-összevetésben 0 marad”. **Ez a jelentésbe írandó**, a forrás: „kapitányi döntés, 2026-12-21”.
- **Klón:** `D:\Claude\Bible-Study\mm-1317` (a MiniMax-session folytatható `--continue`-val). A MiniMax kódja nincs commitolva.
  - Az 1. futás (14,9 perc) a mérce szerint zöld volt, de a teljes táblán 91 tiltott változást hozott. Ezért pótoltam a változás-kaput.
  - Az 1. javítókör (11,1 perc) RÉSZLEGES-sel zárt, 6 alteszt bukik.
  - A kérdés: `mm_gazda\kerdes_1317_k2.md` (K1: a D7(c) és a kapu ütközése; K2: G1894, G2596, G4771, G1909, G1280), a MiniMax válasza: `mm_gazda\valasz_1317_k2.md`.
- **A kapitány döntése a K1/K2-ről (2026-12-21, szó szerint):** „Kapitány, döntés a #1317-ről (D7, technikai): K1 → (A). Csak érvényes következő darabnál lépünk tovább. A kapu név szerint engedi a G1577-et, a G0662-t és a G0303-at (legfeljebb 5); mindhárom új értéke a jelentésbe kerül, és mindegyik javulás kell legyen, különben (B). K2 → mindhárom a javaslatod szerint: G1894-nél az E1 az előtag levétele után is fut, G2596-nál a teljes darab a negatív készletbe kerül, G4771/G1909/G1280-nál a mérce lazul, a végleges glossza a B0-9-ben. Írd az átadóba szó szerint, a 2. kört az utódod indítja.”
  A mérce teendője ebből:
  - `test_fej_glossza_valtozas_kapu`: a `szabad` halmazba név szerint a G0662 és a G0303 (a G1577 már benne van);
  - `ELLENORI_VART`: G1894 = „mikor már, minthogy már”;
  - `FORRAS_EGESZ`: a G2596 teljes darabja („mint a klasszikus görögben, birtokos esettel és tárgyesettel áll”);
  - `ELLENORI_TILTOTT`: a G4771, a G1909 és a G1280 marad, de csak tiltott értékként (a `_nem_jelentes`-feltétel marad, a None is elfogadott).
  A G0662 és a G0303 új értékét a jelentés tételenként megnevezi, és mindkettő javulás kell legyen, különben (B): a D7(c) csak a G1577-re szól.
- **Utána:**
  - a fenti mérce-igazítás (a teszt a gazdáé);
  - a MiniMax 2., utolsó javítóköre (`mcode exec --cwd D:\Claude\Bible-Study\mm-1317 --continue … --file <bukásfájl>`);
  - a `python eszkozok/teszt_futtat.py --gyors` a klónban (a kiindulás zöld volt, 3 ismert helyi bukással; egyszerre csak egy futás lehet a gépen);
  - a diff átvitele a worktree-be `Co-Authored-By: MiniMax-M4`-gyel;
  - Opus független ellenőr (a lap szövege változik);
  - KÉSZ a kapitánynak.
  Ha a 2. kör is bukik, a feladat a tesztekkel együtt a Sonnet-kódolóhoz megy (B0-9 próbaterv, 4. pont).
- **A B0-9 (címszó-átugrás) még nem kezdődött:** bemenete a `local_f0d3ff1f-…\KI16_B0-9_MiniMax_probaterv.md` és a `KI16_cimszo_atugras.tsv` (a #1317 után újramérendő). A 40 Strongos minta ítélete a MiniMax TUI-jában, `/goal`-lal fut; a G2692 várt értéke „megdöntés, pusztulás”.
- **Kaparék:**
  - `D:\Claude\scratch-szuk\t1317\`: `fejek.py`, `darabok.py`, `pillanatkep.py`, `elotte.tsv`, `utana.tsv`;
  - a scratchpadben: `osszevet.py`.

## 3. A SECE 56 valódi betűcseréjének javítósorai — ELŐKÉSZÍTVE, a szerkesztő `/goal`-jára vár
- **Worktree:** `D:\Claude\Bible-Study\f241-sece-javitosorok`, ág `claude/f241-sece-javitosorok` (a c2af8807e-ről, még üres).
- **Klón:** `D:\Claude\Bible-Study\mm-sece-jav`, helyi K0-commit c1c3ab826 a bemenettel és a mércével:
  - `naplok/MM_BE_sece_56_valodi.tsv`, a nyers kulccsal;
  - `eszkozok/teszt_mm_sece_javitas.py`, a K0-n piros: 56 tétel nincs elhelyezve.
- **Előszó és cél:** `mm_gazda\eloszo_sece_jav.md`, `mm_gazda\goal_sece_javitosorok.md` (budget 500K token). A kapitány adja tovább a szerkesztőnek.
- **Utána:**
  - a diff (csak a két adattábla és a `naplok/MM_KI_sece_kimaradt.tsv`), a mérce és a `folt_szamlalo.py --ok SECE-HEBER-BETUCSERE`;
  - a `szamlalo_meresek.tsv` SECE-sora (n = utana + nyitott) új mérő TSV-vel, a `hibaokok.tsv` provenienciája;
  - Sonnet-mintaellenőr kb. 20 sorra; a jelentésbe a MiniMax ↔ Sonnet egyezés;
  - a `MM_BE`/`MM_KI` fájl a repóba nem kerül, vagy a `naplok/` alá átnevezve, a döntés szerint;
  - PR: „MiniMax-feladat” az első sorban, a merge a kapitányé.

## 4. A kis kód- és tesztcsomag (4. munka) — NEM KEZDŐDÖTT
A brief: `mm_gazda\4_munka_kis_csomag_2026-12-21.md` (a tételek: q, r, ao, ap, s, m, ah, és a `hibaok_szamlalo.py` `lap_utak()`). A mérce a gazdáé, a kód a MiniMaxé.

## Csapdák (ebben a menetben mérve)
- **A mérce változás-kapu nélkül nem mér:** a MiniMax a célteszteket teljesítette, közben a teljes táblán 91 jó glosszát rontott. Glossza-szabálynál a T3-kaput a futás ELŐTT kell megírni.
- **Az ellenőri TSV-k kulcsa:** a nyers alakot NFC-összevetéssel kell visszakeresni (a `sece56.py`-minta a scratchpadben).
- **PowerShell 5.1:** a `Set-Content -Encoding utf8` BOM-ot és CRLF-et ír. Olvasásnál `utf-8-sig` kell; a git LF-re normalizál.
- **CI a draftból ready-re állított PR-on:** a concurrency megszakíthatja a futást. Egyszer meg kell nézni (`gh run list`), és szükség esetén `gh run rerun`-t indítani.
- **A `teszt_futtat.py --gyors` zárja** (`~/.pardes/ellenorzes.zar`): más session futása blokkolhatja. Nem kell erőltetni.
