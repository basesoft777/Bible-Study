# F279 jelentés — pgrep-hurok kapu

**A szerkesztő szava:** „Igen, készüljön” (2026-12-08, az integrátoron át) — a mért eredmény: az élő próba helyben **2 kísérletből 2 elutasítás**: a `timeout 5 bash -c 'until ! pgrep -f "zzqq_proba_minta"; do sleep 1; done'` Bash-hívást a `PreToolUse:Bash` hook elutasította (az okkal és a javítással), a hurok el sem indult; a második elutasítás **téves pozitív** volt (a jelentésfájlt író here-document szövegében álló példahurok): ezt javítottam. Az egységteszt 18 esete zöld (a mért két alak bukik, 9 átengedési eset átmegy).

## Mi készült
- `eszkozok/pgrep_hurok_or.py`: PreToolUse-hook. A Bash `command` mezőjében `while`/`until` feltételéből kiveszi a `pgrep` hívást; ha `-f`/`--full` van rajta, nincs `-x`, és a minta reguláris kifejezésként illeszkedik a parancs saját szövegére (ezt a `pgrep -f` a `bash -c` parancssorán is megtenné), elutasít (JSON `permissionDecision: deny`, 0 kilépés). Az ok és a három javítás (`kill -0 <pid>`, `[f]uttat.py`, `run_in_background`) az üzenetben áll. Átenged: `[f]uttat.py`, `-x`, `-f` nélküli `pgrep`, hurkon kívüli és hurok-törzsbeli `pgrep`, változós (`$M`) minta, here-document törzsében álló szöveg, minden más parancs, üres/hibás/váratlan bemenet, nem Bash eszköz.
- `eszkozok/teszt_pgrep_hurok_or.py`: 18 eset (a két mért alak, `while` idézőjel nélkül, többsoros, `$(pgrep …)`, kapcsoló-klaszterek, here-document törzs és az utána álló valódi hurok, a fenti átengedések, rossz JSON, teljes folyamat alprocesszel).
- Bekötés: projekt `.claude/settings.json` (PreToolUse, matcher `Bash`, `python eszkozok/pgrep_hurok_or.py`); helyben a felhasználói `~/.claude/settings.json` (PreToolUse, `Bash`) és az új `~/.claude/hooks/pgrep_hurok_indito.py` (a `kontextus_figyelo_indito.py` mintájára, a cwd-ből megkeresi a repó szkriptjét). A régi felhasználói settings mentve a session scratchpadjébe (`user_settings_elotte.json`); az új érvényes JSON. A hook ebben a sessionben a settings-módosítás után azonnal élt.
- `CSAPDAK.md` „Shell”: egy bekezdés a mért kárral és a kapura hivatkozással.

## Technikai döntések (sonnet)
- Az „önmagára illeszkedés” mércéje a tényleges `re.search(minta, parancs)`, nem a szó szerinti egyezés: így az `[f]uttat.py` természetesen átmegy, az alternáció (`a|b`) és a pont a mért alakokon bukik. Ha a parancs máshol is tartalmazza a nyers `futtat.py` szöveget, a `[f]uttat.py` is bukik (ez igaz: a valódi `pgrep` is megtalálná).
- Csak a hurok **feltétele** számít (a brief szerint); a törzsben álló `pgrep -f … && break` nem (vakfolt).
- A here-document törzse nem számít hurokforrásnak (téves pozitív, élőben mérve); az önillesztést a teljes parancson méri.

## Vakfolt és ismert téves pozitív
A kapu csak a parancs szövegét látja: szkriptfájlba rejtett vagy változóból épített mintát nem fog. Idézőjelben álló példahurok (`echo "until ! pgrep -f x; do …"`) a here-document kivételén kívül téves pozitívot adhat; a javítás ilyenkor a fájlírás `Write`-tal, vagy a minta `[x]`-alakú írása.

## VPS (az integrátornak)
A VPS-en a projekt-hook fut (`CSAPDAK.md` „Két gép”), tehát a kapu ott akkor él, ha a generátor-gazda worktree-je tartalmazza ezt a PR-t (merge után új ág a `main`-ről / `git pull`). A VPS felhasználói beállításához nem nyúltam. Ha a már futó VPS-sessionökre is rá akarja kapcsolni: a VPS `~/.claude/settings.json`-ba PreToolUse/`Bash` hook, amely `python3 <worktree>/eszkozok/pgrep_hurok_or.py`-t hív (vagy a helyi `pgrep_hurok_indito.py` másolata, `python3`-ra igazítva). A már futó árva hurkokat ez nem állítja le (azokhoz a VPS-gazda nyúl, `CLAUDE.md` Munkamód 7.). Nem ellenőrzött: a hook élő futása a VPS-en.

## Független ellenőr (egy kör) és a javítás
Eredmény: `ELTÉRÉS: 7 tétel` (a szint a gépi szabály szerint teljes, mert a `pgrep_hurok_or.py` nincs a könnyített listán). Javítva (21 teszt zöld): `-c` mint számláló (nem nyel argumentumot); abszolút útú `pgrep` (`/usr/bin/pgrep`); shellnek adott here-document (`bash <<EOF`) nem esik ki; `do` nélküli „while/until” szó nem hurok (téves pozitív); a projekt-hook parancsa `… || true` (a kapu saját hibája, pl. relatív út, nem blokkolhat); a `CSAPDAK.md` vakfolt-mondata kiegészítve. A `-u<név>` egybeírt argumentum finomsága nincs javítva. A brief `allapot: nem_indult` fejlécét a lezáráskor az integrátor állítja. `teszt_futtat.py --diff`: kilépés 0.

## Nyitva
- Megoldva (az integrátor döntése, 2026-12-08): a teszt bekerült a `push_elott.py` `STATIKUS_TESZTEK` listájába és a CI-ba (`pgrep_hurok_or tesztek` lépés; `--ci-egyezes` rendben). A `-u<név>` finomság elvetve (a mért kárhoz nem kell). A merge és a VPS-bekötés az integrátoré.
