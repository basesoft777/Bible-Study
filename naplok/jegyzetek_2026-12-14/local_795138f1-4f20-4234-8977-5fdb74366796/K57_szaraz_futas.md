# K57 száraz futás (előre hozott mérés) — 2026-12-13

Hol/mi: VPS, eldobható munkafa `/home/biblialex/wt-k57-szaraz` a main `bd0d47d2f` fején (nem a kért `78c27fbed`: azóta csak számkiosztás-commitok), gépsoron át (`--kizarolagos`), **commit nélkül**. `ujraalapoz.py --id HAMART-001 --ir` (munkafában írt), utána `regresszio.py --teljes --hash-mod munka` az üres engedélytáblával a jóváhagyott `lexikon/HAMART-001_*.md`-re. A K57-kód (E52 stb.) nincs a futásban; csak a main-é.

**Mért lelet: 2335 engedély nélküli diff-sor** (TUDOMÁNYOS 2020 + KIZÁRÁSOK 155 + a duplán számolt „5. A Septuaginta” 65 → a jelentés összege 2335).

| Szakasz (TUDOMANYOS) | diff-sor |
|---|---|
| a lap eleje | 5 |
| Kivonat | 1 |
| Tartalomjegyzék | 3 |
| Jelmagyarázat és rövidítések | 12 |
| 1. Döntési út | 110 |
| 2. Előfordulások | 75 |
| 3. Kizárt és vizsgált helyek | 577 |
| 4. Szótári háttér | 490 |
| 5. LXX-fordítói döntések (hiányzik; az új lapon „5. A Septuaginta görög megfelelői”) | 65 |
| 6. Kereszthivatkozások | 393 |
| 7. Kapcsolatok | 168 |
| 8. Kapcsolódó motívumok | 7 |
| 9. Hatástörténet | 37 |
| 10. Értelmezés | 3 |
| 11. Módszertan és nyitott kérdések | 0 (egyezik) |
| 12. Irodalom és idézés | 55 |
| Kolofon | 114 |

KIZARASOK: a lap eleje 1 · Csoportosan kizárt versek 146 · Egyenként elutasított 3 · A teljesség-mérés forrássorai 5.

**Váratlan változás a prózasorokban — IGEN, mind átfogalmazás/forma, tartalmi nincs a mintában:**
- Lap eleje (5): a cím elveszti a „HAMART-001 — ” előtagot; az „A motívum”, „Mi tartozik ide”, „A tágabb kör” bekezdések elé `<a id="…"></a>` horgony kerül (3 sor, a szöveg egyéb eltérését nem vetettem össze karakterre); a technikai adatok mondata átfogalmazva.
- Kivonat (1): egy bekezdés változott (a sor eleje azonos, a vége eltér; nem olvastam végig).
- Értelmezés (3): a „Remez” bekezdés egy sora (eleje azonos, vége eltér — kézi olvasás kell), két „Szakirodalom” sor a „(Keresve: …)” helyett „*(A keresés … adatbázisában történt, …)*” formát kapja. Ez prózát érint: a C5-ben az orkesztrátor + független olvasó dönti el.
- Más szakaszban: pl. 2. oldal „A kérdések kifejtése a 10. … áll” átfogalmazva; KIZARASOK eleje: „Összeadás:” → „Összesen:”.
- Az Értelmezés egyetlen tartalmi sorát (Remez) érdemes szó szerint összevetni a részletes listában.

**Újraalapozás-kimenet (fejléc nélkül):** referencia-sor 210 (208 bemenet); 9 régi bemenet kiesik (pl. `adat/grammatikai_strongok.tsv`, `motivumlog/PaRDeS_motivumok.md`, `motivumok/HAMART-001.md`), 29 új (B74–B82 stb.). Generálási figyelmeztetések (kiadási módban BUKÁS lenne): 2 sor, ahol motívum-azonosító áll olvasói név helyett (TEREMT-002, sor 2692–2693), és 101 ismétlődő szósor a látható lapon (a „más szó áll a versben…” kizárás-sablonmondatok).
**Figyelem a kiadási módra:** a futás munka módú hash-őrrel ment; kiadási módban a fenti 2+101 figyelmeztetés BUKÁS.

Nyers: `K57_szaraz_futas_reszletes.txt` (7005 sor, szakaszonkénti régi/új sorok). A VPS-en a `/tmp/k57_*.log` fájlok maradnak; a munkafa takarítva.
