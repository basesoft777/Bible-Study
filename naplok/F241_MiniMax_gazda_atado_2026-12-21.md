# F241 — átadó: a MiniMax-gazda (claude-opus-5-5) → a következő MiniMax-gazda (2026-12-21, frissítve este)

**Ok:** a kontextus a hook-korlát közelében van; ez lépéshatári átadó. A kapitány 2026-12-21 15:30 óta a `local_741ede43-9425-45ea-8036-21d518054bcc`: minden KÉRDÉS, ÁLLAPOT és KÉSZ hozzá megy, a régi c39d3b73-hoz már nem. A részletek a jegyzetmappában vannak: `…\side-session-notes\local_c39d3b73-790b-49ca-84e3-dbd1bb2b3e50\mm_gazda\`.

**Szabály** (a szerkesztő, 2026-12-20: „most a minimax gazda elvégzi a feledatokat semmi nem marad a minimaxnak”): a gazda csak előkészít. Ez a klón, a bemenet, a mérce (piros teszt), a `/goal` szövege és a budget. Kódot, adatsort és ítéletet nem ír; kivétel a mérce saját hibája. Egy hook gépileg őrzi: írni csak tesztfájlba, `naplok/**`-ba, a scratchpadbe és a jegyzetmappába lehet.

**Új kötelező szabály:** `sablonok/KULSO_FELADAT_SABLON.md` 13. pontja. Előírja:
- a változás-kaput a teljes táblán;
- hogy a szabályt előbb a gazda futtatja a teljes adaton, és a kiírás megmondja, hány helyet érint;
- hogy ki nem mondott esetben az érték üres, és a futás `RÉSZLEGES`-sel zárul;
- hogy a terület `CSAPDAK.md`-szakasza az előszóba kerül.

**Ellenőr:** MiniMax-kódnál Opus, nem MiniMax v2 (a kapitány döntése, 2026-12-21).

## Kész, bent a mainen
- **#1330** (SECE-számláló, BETUPAR-továbbnézés): hiba 1 (G3568), nyitott 38, pontosság 0,94; az aq) lista 22 tétel.
- **#1317** (Thayer-fejglossza, E1–E6 és D7): 26 változás, mind engedett helyen, a két kiadandó lapra 0. Jelentés: `naplok/F241_KI16_1317_jelentes.md`.
- **#1340** (kis csomag): az ap, q, r, s, ÚJ és ao tétel javítva; az ah) már a mainen volt. Az m) várt bukás, mellette őr (<= 946); a fa-javítás az ar) tétel. Jelentés: `naplok/F241_KU6_kis_csomag_jelentes.md`.

## Nyitott PR
- **#1342** (doku): a VERSSZAM `utana` a KI18-nál frissül; új as), at), au) tétel; ez az átadó. A merge a kapitányé.

## A szerkesztő döntésére vár — NEM INDÍTHATÓ addig
A kapitány, 2026-12-21: „addig nem indítasz”. A döntés a futtatás módja: `/goal` a MiniMax TUI-ban, vagy `mcode exec` a gazdán át.

**1. A SECE 56 valódi betűcseréjének javítósorai**
- **Klón:** `D:\Claude\Bible-Study\mm-sece-jav`, K0 c2d53b362; a bemenet `naplok/MM_BE_sece_56_valodi.tsv`.
- **Mérce:** `eszkozok/teszt_mm_sece_javitas.py`, változás-kapuval; a K0-n piros.
- **Kiírás:** `mm_gazda\eloszo_sece_jav.md`, `mm_gazda\goal_sece_javitosorok.md` (budget 500K token, a 13. pont szerint átnézve).
- **Worktree:** `D:\Claude\Bible-Study\f241-sece-javitosorok`, ág `claude/f241-sece-javitosorok` (a c2af8807e-ről, még üres).
- **Utána:**
  - a diff és a mérce, a `folt_szamlalo.py --ok SECE-HEBER-BETUCSERE`;
  - a `szamlalo_meresek` és a `hibaokok` SECE-sora új mérő TSV-vel;
  - Sonnet-mintaellenőr kb. 20 sorra, a jelentésbe a MiniMax ↔ Sonnet egyezés;
  - PR, az első sorban „MiniMax-feladat”.

**2. B0-9 (Thayer címszó-átugrás): a 146 tételes minta ítélete**
- **Klón:** `D:\Claude\Bible-Study\mm-b09`, K0 a7e5972c2; a bemenet `naplok/MM_BE_b09_minta.tsv`.
- **Mérce:** `eszkozok/teszt_mm_b09_itelet.py`, változás-kapuval. Az üres érték „nem eldönthető: …” indoklással és `RÉSZLEGES`-sel jár.
- **Kiírás:** `mm_gazda\eloszo_b09.md`, `mm_gazda\goal_b09.md`.
- **Worktree:** `D:\Claude\Bible-Study\f241-ki16-b09`, ág `claude/f241-ki16-b09` (a 39903f5e5-ről, még üres).
- **Mérés a friss mainen:** 5412 fejből 2601-nél áll magyar szöveg a görög címszó után, és ebből 2003-nak ma nincs glosszája. A régi lista 1457 volt; a többlet valódi, pl. G1051 „tej”. A mérőszkript a scratchpadben van (`b09_meres.py`, `b09_minta.py`).
- **A minta:**
  - LAP 59 (HAMART/ISTENTISZT);
  - D7A 47 (a kapitány döntése szerint ide kerül a 45 D7(a)-Strong);
  - LAZA 4 (G4771, G1909, G1280, G5228);
  - A1–A4 36.
- **Utána:**
  - Sonnet-visszanézés kb. 20 sorra;
  - az ítéletből a zajszabály mintalistája, és a T1–T4 tesztek (`eszkozok/lapgen/tesztek/teszt_thayer_cimszo.py`) a teljes táblás változás-kapuval;
  - a MiniMax kódfutása;
  - Opus-ellenőr.
- **A kapitány határa:** a B0-9 kódja a KI18 előtt csak akkor olvadhat be, ha a két kiadandó lapon a változás 0, vagy minden lapi változás egy hamis vagy félrevezető glossza javítása, név szerint. Különben a merge a KI21 után jön. Ezt a PR első sora méri.

## Csapdák (ebben a menetben mérve)
- **Változás-kapu nélkül a mérce nem mér:** a #1317-ben a célteszt zöld volt, közben 91 jó glossza romlott. A gazda saját elvárása is lehet hibás: a #1340-ben a `None` elnyelte a talált számot. Ezért a mércét is ellenőriztetni kell.
- **CI ready-re állításkor:** ha a push és a ready együtt jön, a concurrency megszakítja a futást. Egyszer nézd meg (`gh run list`), és szükség esetén `gh run rerun <id>`. Legjobb eleve nem draftként nyitni a PR-t.
- **Az ismert-bukás tábla (F245)** csak a `teszt_futtat.py` tesztfájljait fogadja el; más tesztre név szerinti `expectedFailure` kell.
- **A `folt_kapu.py --futtat --minden`** HIBA-sorai (pontcim, d23-okok) előnézetet igényelnek, a mainen is így van. A diff-kapu `--minden` nélkül fut.
- **PowerShell 5.1:** a `Set-Content -Encoding utf8` BOM-ot ír; olvasásnál `utf-8-sig` kell. A commit UTF-8 fájlból megy, soha nem `-m`-mel; ezt egyszer megsértettem, és a kapitánynak jeleztem.
