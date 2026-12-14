# F241-D20 `pontcim` — gazda-átadó (2026-12-14)

> **Elavult (az utód, 2026-12-14):** a lapi egységű mérés elkészült, a „0 romlás” a lapi egységen, hét nézetben igazolt; az állapot és a menet: `naplok/F241_pontcim_lapi_jelentes_2026-12-14.md`. Ez az átadó az előd állapotát rögzíti.

*Az előd: pontcim-gazda (Opus 5.5, a stoic-cray-7427b3 munkafában), a kontextus-küszöb miatt (CLAUDE.md, Munkamód 10.). Az utódot az orkesztrátor (local_5886a615) indítja. Ág: `claude/f241-pontcim`, PR [#1224](https://github.com/basesoft777/Bible-Study/pull/1224); merge és C5 nem a gazdáé.*

## Hol tart

**Mért (sorszintű mérővel, 7011da312 + szövegjavítás):** a pontcim kétirányú hibaszáma 216 → 95 (94 üres hiba-sor és 1 régi fordított: H6566/6, a régi lapon is így állt), 234 név szerint nyitott, 0 besorolatlan. A számláló: `python eszkozok/hibaok_szamlalo.py --ok pontcim`. A `gondolatjel_nem_jelentes` 0.

**A „0 romlás a régi laphoz” mérce még NINCS igazolva a lapi egységen.** Ez a következő lépés (lent). A sorszintű mérő (`eszkozok/pontcim_mero.py`) a `bdb_szakasz_hu.tsv` sorain mér. A lap viszont a `(bdb_id, utvonal)` szerint összevont szakaszt glosszázza (`bdb_tagolas.szocikkek`, 1020 többsoros kulcs), a B78 (`szotar_hu_javitas.tsv`) javításával és a zárójel-javítással. Az Opus-ellenőr összevont emulációja valós romlást talált:
- H7430 Qal: új hamis glossza („alany a föld”);
- H3334 Qal: „szűkös, szorongatott…” → „köt vagy felköt”;
- rövidülés: H3885/12, H3925/5, H6743/5.

Az emuláció: `C:\Users\bases\AppData\Local\Temp\claude\s\670112366752\scratchpad\ov_main.tsv` és `ov_fej.tsv` (B78 nélkül).

## Következő lépés (az orkesztrátor kérése, 2026-12-14)

1. **Lapi mérő.** A `pontcim_mero.py` kapjon `--lapi` módot. A lapgen saját bemenetéből dolgozzon: `bemenet.Bemenet(gyoker)` → `gerinc_be.gerinc(b)` → Strongonként `g.kartya_fa(strong)` → minden `sz['szakaszok']` elem `(kk, jel, hu, en, kat)`. A glossza ugyanúgy készül, ahogy a lap hívja: `_szakasz_glossza(jel, g.cimke_nyers('BDB', strong, kk), hu, False, kk)`; a main kódja `kk` nélkül hívandó, a mérő ezt `inspect`-tel már kezeli. Az egység kulcsa: `strong|bdb_id|utvonal`. Pillanatkép kell a main kódjáról (ideiglenes worktree; a mérőt bele kell másolni) és a fejről. A `kartya_fa` `BemenetHiba`-t dobhat: a hibát egységenként naplózni kell, nem elnyelni.
2. **Gépi besorolás, verziózott ítélettel.** Minden lapi változás (régi → új) egy repóbeli táblába kerül, ítélettel; javasolt helye `naplok/F241_pontcim_lapi_valtozasok.tsv`. A mérő kapuként ellenőrizze, hogy minden változásnak van-e ítélete, és nincs-e romlás-ítélet. A gépi előbesorolás:
   - régi nem üres → új üres, és az egység minden sora nem-hiba ítéletű: rendben;
   - régi üres → új nem üres, és az arany egyezik: rendben;
   - minden más (rövidülés, csere, új glossza nem-hiba egységen) ítéletet kér, Opus-alágenssel, mintán ellenőrizve.

   A sorszintű Opus-ítéletek (scratchpad: `valt_itelet.tsv`, `valt_itelet_2.tsv`) csak segédletek, nem bizonyítékok.
3. **A romlások javítása az okon,** a sorszintű körökben használt módon. Ahol szerkezeti szabály nem választja el a romlást a helyes esettől, ott név szerinti kivétel kell (`kartya_lap._PONTCIM_REGI_KIMENET_KIVETEL`, az `adat/javitosor_ok.tsv`-ben okhoz kötve). Ma négy kivétel van: H4191/17, H4529/3, H6626/3, H7502/5, mind üres régi kimenettel. Figyelem: a kivétel kulcsa `(bdb_id, utvonal)`, és az összevont egységet egészében érinti.
4. **A main-re építés (rebase).** A #1223 is átírja a `hibaokok.tsv` pontcim-sorát (elotte 155): a mi értékünk marad (elotte 216, utana a végső mérés). Az `adat/javitosor_ok.tsv` 622. sora utáni helyre a #1223 és a #1225 is fűz: tartalmilag kell feloldani (minden sor marad).
5. **Kapu és ellenőrzés.**
   - A teljes kapu a gépsoron, a végső fejen: `python eszkozok/push_elott.py --helyi-lapgen`.
   - A lassú `teszt_szintek.py` a `szotari_glossza.py` miatt kötelező, ez is a gépsoron fut.
   - Opus-ellenőr a kapuval párhuzamosan.
   - A PR-leírás frissítése: négy kivétel, a lapi mérés eredménye, a külső bírálat válasza.

## Fontos tények és csapdák

- **A 12. tétel Unicode-tartománya.** A felbontott „יִ” (U+05D9 U+05B4) miatt a tartomány ténylegesen U+05B4–U+FB4F, és ütközőként működik: görög bővített betű, sigla (ᵐ5), √, arab, gondolatjel, „…”. A szűk javítás (U+FB1D) 61 lapi glosszát rontott, ezért explicit `\u0590-\ufb4f` lett, változatlan viselkedéssel. A valódi szűkítés (külön HÉBER és NEM-LATIN-ÜTKÖZŐ osztály) külön, mért kör. Ugyanez a hiba a `lexikon_general.py`-ban (6), az `olvaso_szerver/bdb_szokartya.py`-ban (1) és az `olvasoi_kapu.py`-ban (1) is megvan: más sáv, követő tétel.
- **A külső (Codex) bírálat 15 tétele.** A tételenkénti válasz: `side-session-notes/local_54a7cd44…/KULSO_CODEX_pontcim_1224_valasz.md`. Javítva: 1–7, 9–14; részben elvetve: 8; elvetve: 15.
- **Mért kerülőutak, amelyek romlást okoztak (ne ismételd):**
  - a személyjel-szabály („1. egyes szám” → üres) 9 helyes glosszát vitt el;
  - a „csupasz” egyszavas példafarok-levágás a „balga, esztelen” szinonimát vágta;
  - a `-nak/-nek` egyszavas igealak-szűrő régi helyes glosszákat vitt el;
  - a tág zárójel-csonk szabály 285 helyes glosszát vitt el;
  - a régi fő ágra tett záró tisztító 1714 sort változtatott.
- **Shell.** Magyar vagy héber szöveget tartalmazó kódot csak fájlból futtass; az üres `python -` heredoc háttérben pörög. A push-őr hook a `2>&1`-et célágnak olvassa: `git push` átirányítás nélkül.
- **Segédeszközök a scratchpadben** (`C:\Users\bases\AppData\Local\Temp\claude\s\529535073446\scratchpad\`):
  - `alap_minden.tsv`: a main soros pillanatképe;
  - `kiert.py`: kiértékelő az Opus-ítéletekre;
  - `regi/`: a main ideiglenes worktree-je, a végén eltávolítandó: `git worktree remove`.

## Döntések
- DT-F241pa (kétirányú számláló): `dontesek/uj/f241-pontcim.md`.
- Az orkesztrátor, 2026-12-13: „a PR-on 0 romlás, név szerint felsorolt kivételekkel”.
- Az orkesztrátor, 2026-12-14: a 0 romlás a lapi egységen, gépi besorolással igazolva.
