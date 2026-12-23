ELTÉRÉS: 2 tétel

F75 TL1.1 · mérce: `origin/main:naplok/F75_TERV_2026-12-23.md` 0., 3., 9.2 · tartomány: `4a014170c^..4a014170c` · szint: teljes (`feladatok.py szint 75`) · modell: claude-opus-5-6 (kért: `opus`)

A munkafa HEAD-je `29eea0588` (a main behozása a vizsgált commit fölött). A tesztek és az audit ezen futottak. Az `eszkozok/ellenorzes/`, a `sablonok/` és a döntésfájl a két commit között azonos (`git diff 4a014170c HEAD -- …`: csak a workflow-ban van eltérés).

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 0. modell | OK | `.claude/agents/fuggetlen-ellenor.md:5` | kért `opus`, tényleges Opus 5.6. A diff `modell` mezőt nem ír |
| Kész 1: 23 tanulmány, E20 = 0 | OK | – | `tanulmany_audit.py` → scratchpad: 23 tanulmányfájl, E20: 0 találat, 0 fájl. Egyikben sincs `## 4/b.` címsor, tehát a 0 a szabályváltozásból jön |
| Kész 2: új tanulmány blokk nélkül HIBA | OK | `futtat.py:443-451` | saját próba ideiglenes git-repóban, `fut(…, diff_alap, diff_fej)`: 1 HIBA, „hianyzik a kotelezo szakasz: ## 4/b.” |
| Kész 3: átnevezett régi tanulmány nem új | OK | `szabalyok.py:1229-1260` | `test_uj_tanulmanyok_valodi_gitben`. A naplóból átnevezett viszont új |
| Kész 4a: a kapu nem gyengült, későbbi módosítás | **ELTÉRÉS (1)** | `szabalyok.py:1295-1297` | l. lent |
| Kész 4b: nincs néma út új tanulmánynak | **ELTÉRÉS (2)** | `szabalyok.py:1258` | l. lent |
| Diff-alap: CI, PR | OK | `ellenorzes.yml:109-113`, `.github/actions/diff/action.yml` | az alap a merge-base, `--diff-alap`/`--diff-fej` mindig átmegy |
| Diff-alap: CI, push | OK | `action.yml` | üres vagy nullás alapnál a fájllista is üres, a `futtat.py` nem fut; ez a változás előtt is így volt |
| Diff-alap: `push_elott.py` | OK | `push_elott.py:1469` | átadja. `--gyors` módban az alap az utolsó zöld gyors próba, a teljes kapu az ág alapjától mér |
| Diff-alap: `tanulmany_audit.py` | OK, megjegyzéssel | `tanulmany_audit.py:81`, `ellenorzes.yml:146` | egyargumentumos hívás, jelentés mód (`\|\| true`), kapu nem volt. Új, blokk nélküli tanulmányra is 0-t mutat (M3) |
| Git-hiba | OK | `futtat.py:448-451` | `test_git_hiba_nem_megy_at`: HIBA, nem néma |
| Tuple 4 → 5 elem, fogyasztók | OK | `szabalyok.py:1270`, `1281`, `1295`; `test_tanulmany.py:209-210` | `git grep tanulmany_sablon_szakaszai`: egy éles hívó (az E20) és egy új teszt. A kibontás 5 elemű, a többi hozzáférés index szerinti (`s[2]`, `s[4]`). Törött fogyasztó nincs |
| Tesztek | OK | `test_tanulmany.py` | 39 teszt, OK. A terv négy új tesztet kért, hét van. CI-ben fut (`ellenorzes.yml:394`), a `push_elott.py:111` is hívja |
| `futtat.py` a diffen | OK | – | `--valtozott <5 fájl> --diff-alap 4a014170c^ --diff-fej 4a014170c`: kilépés 0, HIBA nincs; E5, E16, E20, E26: 0 találat |
| CI-egyezés | OK | – | `push_elott.py --ci-egyezes`: RENDBEN |
| CI-jelentés | NEM ELLENŐRIZHETŐ | – | az ág nincs a távoli repóban (`git ls-remote`: üres), PR és CI-futás nincs |
| Terv 3.: sablonból jövő lista, jel a 4/b. címsorában, `TÖRLÉS-SZÁNDÉKOS:` sor | OK | `2_PaRDeS_bovitett_sablon.md:206` | mind teljesül. A jel véletlen törlését az `E20ElesTeszt` elkapja |
| Döntés helye, helyőrző | OK | `dontesek/uj/f75-tl1-1.md` | DT-F75x a terv kiosztása szerint; az `origin/main`-en nincs ütköző `DT-F75x` |
| code-review (medium) | OK (lefutott) | – | 2 lelet, mindkettőt saját próbával igazoltam: ez az (1) és a (2) |
| A1–A6 | nem érintett | – | a diffben nincs tanulmány-, adat- vagy lapszöveg |
| Lista 1.: törölt sorok | OK | – | `--numstat`: 7 törölt sor (`futtat.py` 1, `szabalyok.py` 5, sablon 1), mind helyben módosított sor |
| Lista 2.: kulcstartomány | nem érintett | – | adattábla nem változott |
| Lista 3.: a „nulla” hatóköre | – | – | az E20 = 0 csak a kötelező szakaszokra szól. A 23 fájlon ma is van E8: 32, E13: 206, E12: 195 találat |
| Lista 4.: táblák sorszáma | OK | – | `.tsv` nincs a diffben, Δ = 0 |
| Lista 5.: ⛔ pontok | OK | – | adat, lapgen, `jeloltek.tsv`, `general.py`, `ellenoriz.py` nem íródott |

## Eltérések, súlyossági sorrendben

**(1) A meglévő 4/b. blokk későbbi PR-ban némán kiüríthető (közepes).** Az `if csak_uj and not uj: continue` nemcsak a hiány, hanem a cím és az üres törzs vizsgálatát is átugorja. Próba: az alapban kitöltött 4/b.-vel álló tanulmány, a következő diffben üres törzzsel: E20 = 0, E5 = 0. A változás előtt ez E20-HIBA volt. Ha a címsor is törlődik, az E5 jelez, de a `TÖRLÉS-SZÁNDÉKOS:` sor azt kikapcsolja. A terv mondata („csak ezeken kéri”) a hiányra szól. A teszt (`test_regi_tanulmany_jelolt_szakasz_nelkul`) viszont rögzíti, hogy a címet és a törzset sem ítéli, tehát ez szándékos, de a terv nem mondja ki.
Javaslat: régi tanulmánynál csak a hiány maradjon el; a meglévő 4/b. címét és törzsét az E20 ítélje tovább. A 23 régi fájlban nincs 4/b., ezért az E20 = 0 megmarad.

**(2) Új tanulmány átnevezettnek látszhat, és blokk nélkül átmegy (közepes–alacsony, ritka).** A `git diff -M` 50%-os hasonlóságtól átnevezésnek veszi, ha egy PR egy régi tanulmányt töröl és egy hasonló szövegű újat ad hozzá. Próba: `R072 1Moz_90 → 1Moz_91`, 4/b. nélkül: E20 = 0. Pusztán új fájl hozzáadásakor (törlés nélkül) ez nem fordul elő.
Javaslat: magasabb küszöb (pl. `-M90%`). A repó történetében látott négy tanulmány-átnevezés mind R100. Az ára: egy erősen átírt, átnevezett régi tanulmány újnak számít, vagyis a kapu a szigorúbb irányba téved.

## Megjegyzések (nem eltérés)

- **M1, a diff előtti hiba:** ékezetes fájlnevű új tanulmány a CI-ben kiesik a kapuból. A `git diff --name-only` idézőjelezi az utat (`"genezis/1M\303\263z_…md"`), ezért a `tanulmany_fajl_e` hamisat ad; próbában E20 = 0. Az új `e20_uj_tanulmanyok` a `-z` miatt helyesen látja a fájlt, de a fájllista nem. A mai fájlnevek mind ASCII-k. Az `action.yml` és a `push_elott.py` `git -c core.quotepath=off` hívása megoldja.
- **M2:** diff-refek nélkül (vagy csak az egyikkel) a `futtat.py --valtozott` új, blokk nélküli tanulmányra 0-t ad, figyelmeztetés nélkül. A docstring leírja, a CI és a `push_elott.py` nem így hívja. Egy kiírt sor elég volna.
- **M3:** a `tanulmany_audit.py` jelentésében semmi nem jelzi, hogy a 4/b. szakaszt az audit nem vizsgálja.
