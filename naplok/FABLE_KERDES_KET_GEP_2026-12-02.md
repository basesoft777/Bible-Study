# Kérdés a Fable-tanácsadónak: hogyan dolgozzunk két gépen (helyi gép + VPS)?

*Az integrátor (local_f1cebe4c, claude-opus-5-5) állította össze, 2026-12-02 este. A szerkesztő szava, szó szerint: „ezt az irányitás az integrátor részéve kell tenni / vagyis most már lokal és vps-el megyünk tovább”, majd: „a kétgépes szabályt küldjük el fable tanácsadónak tervezze meg”. Kért válasz: kb. 40–60 sor, **kritikus második vélemény, nem megerősítés**. A kivonat csak tényeket gyűjt forrással; ahol nincs adat, kiírom. A repó: `E:\Claude\Bible-Study\integrator-1202-delutan-400691` (ág `claude/integrator-ket-gep`, a main 0ffa0400 fölött egy commit).*

## 1. A két gép (mért)
- **Helyi gép** (Windows 11, natív Python 3.14): egy lapgen-futásra 3–4 GB jut, a lapgen-tesztsor egyben kb. 17–18 perc (`CLAUDE.md` „Munkamód” 7.; `naplok/VPS_BEALLITAS_2026-12-02.md` 3.2). A szerkesztő: „a local gép sokszor volt freeze”. A WSL-ben a tesztsor egyben 7,65 GB-nál OOM (`naplok/VPS_FELMERES_2026-12-01.md`).
- **VPS** (Forpsi, Ubuntu 24.04, 8 vCPU Broadwell, 15 GB RAM, 16 GB swap, 157 GB; kb. 9 652 Ft/hó [számított], `naplok/VPS_PIACKUTATAS_2026-12-01.md`): lapgen-tesztsor egyben 21,8 perc, csúcs 14,7 GB; fájlonként 45,5 perc, csúcs 6,66 GB; teljes `push_elott.py` üres diffen 8 p 25 mp, 0 HIBA (`naplok/VPS_BEALLITAS_2026-12-02.md`). Egy szálon a VPS lassabb; a nyereség a memória.
- Elérés: csak kulcsos SSH (jelszó kikapcsolva 2026-12-02); egyetlen kulcsfájl a helyi gépen és a szerkesztő Termiusában; GitHub HTTPS `gh` tokennel, a VPS-en sima szövegfájlban (`~/.config/gh/hosts.yml`).

## 2. Ma így megy
- **Sessionök:** az integrátor a helyi gépen fut; a 218c gazda 15 a VPS-en (az app `BibliaLex` környezete, saját worktree a `~/Bible-Study/.claude/worktrees/` alatt). A következő szál (F252: gépsor-elsőbbség; `#980`, `#981` draft, plusz egy csak helyben létező, nem pusholt ág a `E:\Claude\Bible-Study\recursing-bardeen-1a717a` worktree-ben) indításra vár.
- **Gépsor:** `eszkozok/gepsor.py`, FIFO, `~/.pardes/gepsor/`, gépenként külön; a két gép között nincs közös sor (`MUNKAMENET.md` „Az ellenőrzés lépései” 5.). Az F252 épp ezt a sort fejleszti (`--elore`, türelmi idő).
- **Korlát:** egyszerre legfeljebb 2 szál (`IRANY.md`, `CLAUDE.md` „Munkamód” 4.); a próbalapig csak a generátor fut, öt kivétellel (DT1004, DT1020).
- **Jegyzetek és átadók:** a helyi sessionök az app jegyzetmappájában (`C:\Users\bases\AppData\Local\Claude-Data\…\side-session-notes\…`); a VPS-session ezt nem látja, ezért az integrátor `scp`-vel másolja a `~/jegyzetek/218c/`-be (döntésfájl, átadók), és minden döntésnél kézzel szinkronizál.
- **Üzenet:** a VPS-session `SendMessage`-ét az app a helyi integrátornál visszatartja (nem kapja meg a küldő jogosultsági módját); munkarend: a kérdés a kör záró üzenetének első mondatába (az app ennek első 400 karakterét hozza), teljes szöveg a VPS `~/jegyzetek/` fájljába. Az integrátor → VPS irány működik.
- **Hook:** a kontextusfigyelő mindkét gépen fut (a VPS-en igazolva 2026-12-02 19:57); a handoff bővítmény mindkét gépen.
- **CI:** GitHub Actions, gépfüggetlen; a merge az integrátoré.

## 3. Az integrátor vázlata (a mai ágon, 0f81a9ff)
`MUNKAMENET.md` „Az integrátor munkarendje”, új pont: „**Két gép** (DT1022). Munka a helyi gépen és a VPS-en fut; a gépválasztás az integrátoré. Indítás előtt mindkét gép szabad memóriáját és terhelését nézed (`free -h`, `uptime`), és oda teszed a munkát, ahol elfér: lapgen és teljes kapu elsősorban a VPS-re, a helyi gépen egyszerre legfeljebb egy nehéz futás. Ha a VPS-en van hely, nem vársz vele; a 2 szálas korlát (`IRANY.md`) változatlan.” Tények: `CSAPDAK.md` „Két gép”.

## 4. Kérdések
1. Jó-e a vázlat elve (az integrátor gépet választ szabad erőforrás szerint), vagy legyen fix szereposztás (pl. minden munkasession a VPS-en, a helyi gépen csak az integrátor)? Mi a gépválasztás mérhető szabálya?
2. A 2 szálas korlát a régi gép memóriájából jött-e, vagy a szerkesztő átnézési kapacitásából? Ha a kettő külön kérdés, mit javasolsz a szerkesztőnek (az `IRANY.md` az övé)?
3. Gépsor: kell-e a két gép között közös sor vagy foglalás, és hogyan viszonyul ez az F252-höz (folytatandó, átírandó, szűkítendő)?
4. Jegyzetek, átadók, döntésfájl: hol éljenek, hogy mindkét gép sessionjei lássák kézi `scp` nélkül (pl. repóban, privát gistben, a VPS-en egyetlen helyen)? A jegyzetfájlok a repóba kerülnek-e (F251 negyedik kivétel: a jegyzetfájlok a repóba)?
5. Kockázatok: a VPS kiesése, az egyetlen kulcs, a token sima szövegben, a gépek eltérő Python-verziója (3.14 helyben, 3.12 a VPS-en, 3.11 a CI-n). Mi legyen a minimális védelem?
6. Mit ne csináljunk (amit a vázlat vagy a mostani gyakorlat túlbonyolít)?
