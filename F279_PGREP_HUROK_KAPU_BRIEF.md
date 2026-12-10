---
feladat: 279
cim: Gépi kapu az önmagát megtaláló pgrep -f várakozó hurok ellen (PreToolUse hook a Bash-hívásra)
kod: PGREP_HUROK_KAPU
tipus: feladat
fazis: folyamat
munka: folyamat
modell: sonnet
sav: SYSTEMS
allapot: nem_indult
alap: a220002a
merce_vakfolt: a kapu csak a parancs szövegét látja; a `while/until pgrep -f` alakot és a szó szerint benne álló mintát fogja, a szkriptfájlba rejtett vagy változóból épített mintát nem
szerkeszto_szava: „Igen, készüljön” (2026-12-08, az integrátoron át)
ad: a Bash-hívás előtt elutasítódik az olyan várakozó hurok, amelynek `pgrep -f` mintája a hurok saját parancssorában is áll, így soha nem érne véget
kovetkezo: szkript, egységteszt, bekötés (projekt-hook és helyi felhasználói indító), CSAPDAK-bekezdés, élő próba, PR, független ellenőr
olvas: [CSAPDAK.md, eszkozok/kontextus_figyelo.py]
ir: [eszkozok/pgrep_hurok_or.py, eszkozok/teszt_pgrep_hurok_or.py, .claude/settings.json, CSAPDAK.md, naplok/F279_jelentes.md]
fugg: []
nem_fugg: [243, 245, 251, 264, 265, 277, 294]
---

# F279_PGREP_HUROK_KAPU_BRIEF.md — pgrep-hurok kapu

*FELADATOK #279 · Modell: sonnet · könnyített szint · gép: helyi*

## 1. Cél
Mért kár: a VPS-en a generátor-gazda (F278) alügynöke 10 háttérhurkot indított `while/until pgrep -f "<minta>"` alakban; a minta a hurok saját `bash -c` parancssorában is állt, ezért a hurok soha nem ért véget (2 perc – 34 óra, 0% CPU; 2026-12-08 08:11Z élő ellenőrzés), és 08:16Z-kor újabb indult (`until ! pgrep -f "futtat.py regresszio"`).

## 2. Hatókör
- `eszkozok/pgrep_hurok_or.py`: PreToolUse-hook; a Bash `command` mezőjét nézi, elutasít, ha `while`/`until` feltételében `pgrep -f <minta>` áll, és a minta szó szerint benne van a parancsban, kivéve `[x]yz` karakterosztályos kezdetű mintát. Javaslat: `kill -0 <pid>` hurok, `[f]uttat.py` alakú minta, vagy `run_in_background`. Hibás/üres bemenetnél átenged.
- `eszkozok/teszt_pgrep_hurok_or.py`: egységteszt.
- Bekötés: projekt `.claude/settings.json` (PreToolUse, Bash); helyi gépen a felhasználói `~/.claude/settings.json` indítója (a szerkesztő jóváhagyásával); a VPS felhasználói beállítását az integrátor dönti el (a jelentésben a pontos lépés).
- `CSAPDAK.md` „Shell” szakasz: egy rövid bekezdés.
Nincs benne: a VPS-beállítás módosítása, `MUNKAMENET.md`-módosítás.

## 3. Elfogadási feltétel
Egységteszt zöld; élő próba helyben: önmagát megtaláló hurkot tartalmazó Bash-hívás elutasítódik; `push_elott.py` zöld.

## 4. Döntésnapló
- 2026-12-08 (szerkesztő, az integrátoron át): „Igen, készüljön” (a kérdés: „Készüljön gépi kapu (hook) az önmagát megtaláló várakozó hurok ellen?”); a felhasználói settings-módosítást is jóváhagyta.
