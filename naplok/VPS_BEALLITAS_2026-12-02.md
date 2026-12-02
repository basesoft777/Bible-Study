**Mért lelet (VPS, Ubuntu 24.04, Python 3.12.3, 8 vCPU Broadwell, 15 GB RAM): a lapgen-tesztsor egyben 21,8 perc, csúcs 14,7 GB (nincs OOM; a WSL-en 7,65 GB-nál OOM-kill, Windowson 3–4 GB); fájlonként külön folyamatban 45,5 perc, fájlonkénti csúcs legfeljebb 6,66 GB; 8 bukás, mind a `lapgen_ismert_bukasok.tsv`-ben szereplő; a teljes `push_elott.py` 8 p 25 mp, 0 HIBA.**

# VPS-beállítás és az első lapgen-mérés — 2026-12-02

*Készítette: `claude-sonnet-5-5` (a kért modell). Jelölés: [M] mért, [I] a repóból igazolt, [K] következtetés.*

**Miért kell a VPS (a szerkesztő, 2026-12-02, szó szerint):** „biztos indokolt volt, a local gép sokszor volt freeze”. A nehéz futások (lapgen, kapuk) a munkagépről a VPS-re kerülnek; a munkasessionök az asztali appból SSH-n csatolva ezen futnak. A mérce ezért a **memória**, nem az idő.

## 1. A gép és ami települt [M]

| Elem | Érték |
|---|---|
| Gép | Ubuntu 24.04 LTS, kernel 6.8.0-36, 8 vCPU (Intel Broadwell, IBRS), 15 GB RAM, 157 GB lemez (a mérés után 23 GB foglalt, 129 GB szabad) |
| Időzóna | `Europe/Budapest` |
| Swap | a gép eleve hozott egy 512 MB-os `/swap` fájlt (megmaradt); új 16 GB `/swapfile` (fstab-ban), `vm.swappiness=10` (`/etc/sysctl.d/99-swappiness.conf`) |
| Rendszer | `apt update && upgrade` lefutott |
| Csomagok | git 2.43.0, python3 3.12.3 (+ `python3-venv`, `python3-pip`), `build-essential`, sqlite3 3.45.1, `time`, `htop`, `curl` |
| GitHub CLI | gh 2.106.0, a hivatalos apt-tárolóból (cli.github.com) |
| GitHub-belépés | `gh auth login --web` (a szerkesztő hagyta jóvá), fiók: `basesoft777`; `gh auth setup-git` kész; `user.name` = `Basesoft777` |
| Repó | `~/Bible-Study` (a `main`, `b538f1a8`; `.git` 442 MB, a fa 1,4 GB) |
| Venv | `~/Bible-Study/.venv` (Python 3.12.3): flask 3.1.3, jinja2 3.1.6, werkzeug 3.1.9, markupsafe 3.0.4, requests 2.34.2, simplemma 2.0.0, pillow 13.0.0 |

**A függőségek forrása:** a CI-workflow (`ellenorzes.yml`) **nem telepít pip-csomagot** (csak `setup-python` 3.11), és a repóban nincs `requirements*` [I]. A lapgen és a kapu csak a standard könyvtárral fut. A venv csak a külső importok (az importok átvizsgálása alapján) fedezésére van: Flask-család (olvasó-szerver), `requests`, `simplemma` (szótövezés; a `F94` brief szerint 2.0.0), `PIL`. A `push_elott.py` is a venv Pythonjával futott.

## 2. A kontextusfigyelő hook [M]

- `~/.claude/hooks/kontextus_figyelo_indito.py` (Linuxos indító): a hook-bemenet `cwd` mezőjéből felfelé keresi az `eszkozok/kontextus_figyelo.py`-t, a bemenetet átadja neki, hibánál csendben 0-val kilép.
- `~/.claude/settings.json`: `PostToolUse`, `matcher: "*"`, `python3 /home/biblialex/.claude/hooks/kontextus_figyelo_indito.py`.
- **Próba (szintetikus átirat, 320 ezer tokenes kontextussal, a repó `naplok/` almappájából indítva):** az első futás kiadta a „KONTEXTUS-KAPU … a 300 ezres cserehatár fölött” `additionalContext`-et; a második futás ugyanarra a sessionre nem szólt, kilépési kód 0; a `--proba` mód 320 010 tokent és 300 000-es szintet adott.
- **Nem igazolt:** hogy az asztali app az SSH-n csatolt sessionben a távoli `~/.claude/settings.json` hookját ténylegesen futtatja-e. A hook-próba a parancsot és a küszöblogikát igazolja, az app általi meghívást nem; ezt az első valódi sessionben kell megnézni (nyitott pont).

## 3. A mérés [M]

Módszer a `VPS_FELMERES_2026-12-01.md` 3. pontja szerint: `/usr/bin/time -v`, `PARDES_SOR_TARTVA=1`, egyszerre egy lapgen-futás a gépen; a gép RAM- és swaphasználatát 5 másodpercenként mintáztam. Eltérés a felméréstől: a klón **valódi `.git`-tel** fut (a felmérés `git archive`-os másolata nélküle futott, ezért ott a `kolofon` tesztjei a hiányzó `.git` miatt is bukhattak).

### 3.1 Memória (a mérce)

| Mérés | Csúcs-RSS | Megjegyzés |
|---|---|---|
| **VPS, egy folyamatban, az egész sor** | **14,73 GB** (14 734 036 kB) | a 15 GB RAM-ot csaknem kitölti; OOM nincs, a folyamat `Swaps: 0`, a gép swaphasználata a mintavételben legfeljebb 16 MB (az eleve meglévő érték) |
| VPS, fájlonként, a legnagyobb | **6,66 GB** (`szocikkek`) | utána `idezes` 5,00 GB, `kolofon` 3,89 GB, `elofordulas` / `lxx` 3,43 GB, `festek` 3,29 GB; a többi nagy fájl 2,6–3,3 GB, a kicsik 0,02–1,4 GB |
| VPS, a teljes `push_elott.py` | 2,48 GB a legnagyobb folyamat; a gép összes RAM-használata a mintavétel szerint legfeljebb 3,2 GB | |
| **WSL-alap** (felmérés, 8 GB gép, 2 GB swap) | **7,65 GB, utána OOM-kill** | egyben a sor ~53%-nál állt le; fájlonként 3,2–6,5 GB |
| **Windows-alap** (a repó szerint) | **3–4 GB** | natív Python 3.14.7 |

**Olvasat [K]:** (1) az egyben futó sor a WSL-en nem fér el (OOM 7,65 GB-nál), és a VPS-en is csak majdnem: a 14,7 GB az itt rendelkezésre álló RAM szinte egésze, tehát a gazdán a lapgen-tesztsor mellett más nehéz folyamat (második lapgen, olvasó-DB építése) nem futhat. (2) A 14,7 GB **nem a legkisebb szükséges érték**: a Python szabad RAM mellett nem ad vissza memóriát. A küszöb a 7,65 GB (ennél elbukott) és a 14,7 GB között van; pontosabban nem mértem. (3) A fájlonkénti futtatás a csúcsot 6,66 GB-ra csökkenti, ára a futásidő duplázódása (alább). (4) A `szocikkek` (6,66 GB) és az `idezes` (5,0 GB) teszt a legnehezebb; ha a gazda egyetlen fájlt futtat, ezek a számok a mérvadók.

### 3.2 Idő és bukás

| Mérés | Falióra | CPU | Tesztek | Bukás |
|---|---|---|---|---|
| **(a) egy folyamatban, az egész sor** | **21 p 46 mp** | 99% (egy mag) | 511 futott, 5 kihagyva | **8** (7 FAIL + 1 ERROR) |
| **(b) fájlonként (33 fájl, egymás után)** | **45,5 perc** (fájlonként 0–279 s) | egy mag | 511 futott, 5 kihagyva | **8** (azonos lista) |
| WSL-alap (felmérés) | (a) OOM 9 p 2 mp után; (b) 22,9 perc | egy mag | 501 | 30 (28 FAIL + 2 ERROR; a `.git` hiánya miatt kb. 5) |
| Windows-alap | kb. 17–18 perc egyben [I] | | 501 | 29 [I] |
| **Teljes `python eszkozok/push_elott.py`** | **8 p 25 mp**, kilépés 0, **0 HIBA: a push mehet** | | | 0 |

- A fájlonkénti futás itt **kb. 2× lassabb**, mint a WSL-en (45,5 : 22,9 perc): a Broadwell mag lassabb a Ryzen 3 3100-nál, ahogy a felmérés jósolta [K]. A lapgen egyszálú, a 8 vCPU nem gyorsítja.
- **A tesztszám 511, nem 501**: a repó azóta nőtt (a felmérés napja óta új tesztek).
- **A 8 bukás neve** (az (a) és a (b) futásban azonos): `teszt_szotari_nave` `test_gk21_a_nave_blokk_nem_ures` (ERROR) és `test_az_angol_nev_csak_ramutatasra_latszik`; `teszt_dontes` `test_a_melleklet_szerkezete`; `teszt_kapcsolatok` `test_a_kovetkeztetes_agai` és `test_ures_ag_sablonjai`; `teszt_kapuk` `test_gk_a11_a14_a15_b5_b8`; `teszt_regresszio` `test_mindket_lapon_egyeznek`; `teszt_resek` `test_a_vitatott_pont_bekezdese_utan`. **Mind a nyolc szerepel az `adat/lapgen_ismert_bukasok.tsv`-ben** (a főgépen is bukó, ismert, elavult elvárás) [M, I]. Új, VPS-specifikus bukás nincs. A 30 → 8 csökkenés a Windows-alapra (29) vetítve: a felmérés számai a `.git` nélküli másolatból és más repó-állapotból jöttek, ezért a két szám közvetlenül nem vethető össze; a névsor egyezése (8 : 8 a tsv-vel) a mérvadó.
- **A `push_elott.py` ideje korlátos érték:** a futás a `main` fején, **0 változott fájllal** ment (az ágon még nem volt commit), ezért az E2–E39 lépések „nincs változott fájl” miatt nem futottak le, és a lapgenes lépések közül csak az F217 generált nézetek (82 mp) futott. A 8 p 25 mp tehát az **üres diffű kapu** ideje; egy lapot érintő PR-nál a lapgenes lépések miatt több lesz. A mérés a CI-egyezést, a fix költséget és a Linux-kompatibilitást igazolja.

## 4. Eltérések a feladattól

1. **A `git config user.email` a GitHub noreply cím** (`<id>+basesoft777@users.noreply.github.com`), nem a primary e-mail: a `gh api user/emails` 404-et adott, mert a tokennek nincs `user` scope-ja, és ennek megadása újabb jóváhagyást kérne a szerkesztőtől. A noreply cím a GitHubon a fiókhoz kötődik, a commitokat a fiók nevén mutatja; ha a primary cím kell, a szerkesztő jóváhagyja a `gh auth refresh -h github.com -s user`-t.
2. **A venv Python 3.12.3, a CI-é 3.11** (a gép Ubuntu 24.04 rendszer-Pythonja 3.12). A kapu és a lapgen ezen lefutott; a CI 3.11-es eltérése továbbra is a CI dolga.
3. **A gép nagyobb, mint a felmérés bérlési javaslata:** 8 vCPU / 15 GB RAM / 157 GB (a felmérés a Webkomfort 4 vCPU / 8 GB / 35 GB csomagot írta). A mérés ezen a gépen készült, a számok a 15 GB-os géphez tartoznak.
4. A `gh auth login`-t `--skip-ssh-key` kapcsolóval futtattam (nincs SSH-kulcs feltöltés; a git-protokoll HTTPS); a feladat kapcsolóit egyébként követtem.
5. A mérést a `.git`-tel rendelkező klónon végeztem, nem `git archive`-os másolaton; ezért a felmérés és e jelentés bukásszámai nem azonos alapon készültek (l. 3.2).

## 5. Nyitott pontok

- **A hook ténylegesen lefut-e az asztali app SSH-s sessionjében:** a következő valódi sessionben igazolandó (2. pont).
- **Újraindítás szükséges:** az `apt upgrade` után a `/var/run/reboot-required` fent van (libc6, apparmor, dbus, kernel); nem indítottam újra, mert futó SSH-sessionöket szakítana meg. A szerkesztő időzítse; az újraindítás után az `ssh`/fail2ban beállítás változatlan marad (a mostani beállításhoz nem nyúltam).
- **A `gh` token sima szövegben van** (`~/.config/gh/hosts.yml`, a VPS-en nincs kulcstároló): a gépet ennek megfelelően kell védeni; az SSH-hozzáférés (jelszavas belépés, root) a szerkesztő döntése, ehhez nem nyúltam.
- **A memória küszöbe:** a 7,65 GB (OOM) és a 14,7 GB közötti tartomány pontosan nem mért; ha a gazda gépét szűkíteni kell, egy `ulimit -v` / cgroup-korlátos mérés adna alsó határt.
- **A generátor éles futásának memóriája nem mért:** a 14,7 GB és a 6,66 GB a lapgen-**tesztsoré**; egy `general.py --cel lexikon2 --id <ID>` futás külön, `time -v`-vel mérendő (a szerkesztő kérése esetén).
- A lemez: a mérés után 23 GB foglalt a 157-ből; a venv, a repó és a gazda 3–4 worktree-je bőven elfér.
