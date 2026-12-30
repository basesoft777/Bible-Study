ELTÉRÉS: 1 tétel

**Brief:** `BSB_ELHELYEZES_brief.md` (F214) · **tartomány:** `c2838249e..20aa806d0` (1 commit, 2 naplófájl) · **szint:** teljes, újraellenőrzés csak a különbségre · **modell:** claude-opus-5-6

Az előző kör két eltérésének javítása helyes. Az új eltérés az én első jelentésem hibájából ered: a „hét további” összevont vers közé tévesen vettem fel a Zsolt 13:6-ot, és a napló ezt átvette.

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| Hatókör | OK | – | `git diff --stat`: csak `naplok/BSB_VERSEK_HELYE_2026-12-29.md` (4 sor) és `naplok/ELLENOR_BSB_VERSEK_HELYE.md` (új). Kód, teszt, adattábla nem változott. |
| 1. eltérés javítása (4Móz 30:1–2) | OK | `naplok/BSB_VERSEK_HELYE_2026-12-29.md:28` | Az építő BSB-ágát újrafuttatva (memóriában): 10 vers küszöb alatt, 2 ütközés. `Num.30.2` → 4Móz 30:1 1,00; `Num.30.1` ugyanoda 0,60. A `Num.30.1` szövege a KJV 29:40-é. |
| 2. eltérés javítása (Ézs 64:1) | OK | `naplok/BSB_VERSEK_HELYE_2026-12-29.md:36` | A Károli-vers a KJV 64:1–2-t vonja össze, mellette csak az `Isa.64.2` áll. |
| 0,60 és 0,69 | OK | `…:36` | Jób 36:33 ← `Job.37.1`: 0,6000. Ézs 64:1 ← `Isa.64.2`: 0,6875, kerekítve 0,69. |
| „mind a 12 hiányzott” | OK | `…:28` | A 12 BSB-kulcs egyike sincs a 2026-12-13-i adatbázis `bsb` táblájában (a javítás nélküliben és a javítottban sem). |
| 623 sor | OK | `…:22` | `vers_szamozas`, javítás nélküli → javított: 623 sor tér el, mind a `szamozas` és a `szamozas_forras` oszlopban, `nincs_adat`-ról kitöltöttre. A mondat a javítás előttihez viszonyít, helyesen; a 2026-12-13-ihoz képest ez 252 sor. |
| A hét további összevont vers | **ELTÉRÉS** | `…:36` | A felsorolás a „félig jelenik meg” esetek folytatása. Hat versre igaz (4Móz 29:39, Hós 1:11, Jób 16:22, Préd 2:26, Péld 11:31, Ézs 9:20): a másik rész BSB-verse nincs az adatbázisban. **A Zsolt 13:6-ra nem igaz:** ott a BSB héber számozású, a `Psa.13.6` a teljes Károli-verset adja (illeszkedés 1,00; „But I have trusted in Your loving devotion … for He has been good to me”), a `Psa.13.5` pedig a saját helyén, a Zsolt 13:5-nél áll. Nincs hiányzó rész, tehát az olvasónak sincs mit jeleznie. |
| Fejléc (brief) | OK | `…:5` | A „brief nélkül” helyett a session-jegyzetbeli brief áll, megjegyezve, hogy a repóban nincs. |
| A jelentés másolata | OK | `naplok/ELLENOR_BSB_VERSEK_HELYE.md` | `diff --strip-trailing-cr` az `ELLENOR_bsb_1.md`-vel: azonos. |
| CI | NEM ELLENŐRIZHETŐ | – | A 20aa806d0-ra három futás áll sorban (`ellenorzes`: 52494141773), eredmény még nincs. |

**Az eltérés javítása.** A naplóban „Hét további” helyett „Hat további”, a Zsolt 13:6 törlésével. Alacsony súlyú, csak szöveg; a vers helye jó.

**Helyesbítés az első jelentéshez** (`ELLENOR_bsb_1.md`, „Megjegyzések” első pontja): a „hét további” helyesen hat, a Zsolt 13:6 nem tartozik oda. A másolatot szó szerint érdemes hagyni, ezzel a jelentéssel mellette.
