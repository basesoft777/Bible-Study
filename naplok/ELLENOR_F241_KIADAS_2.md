ELTÉRÉS: 2 tétel

Brief: `KIADAS_gazda7_brief.md`, 2. ellenőrzés: csak a javítókör. Tartomány: `fc63ff56e350cba72a7d2b63487499b196738c8a..a55ab8cde3923e9ea2f5c3c211c627eb92fffc7d` (négy commit, három fájl). PR #1554, a távoli ág feje a55ab8cde. Az 1. ellenőrzés 4–10. tételét nem vizsgáltam.
Modell: kért `opus`, tényleges `claude-opus-5-6`; egyezik.

**A merge-et egyik eltérés sem állítja meg; mindkettő kiadás után is javítható.** Két futás eredménye még hiányzik: a teljes `teszt_futas.py` a VPS-en (benne a TEREMT-001-et generáló próba), és a CI `feladatkovetes` jobjának vége.

## Eltérések

1. **Bukó hash-őr mellett a CI-ben nem fut le az F217 és az E2–E37.** `.github/workflows/ellenorzes.yml`, `e2_e37` job. A két lépés feltételének szövege nem változott, a hatása igen: egyikben sincs `always()`, ezért egy előttük bukó lépés után kimaradnak. Eddig az őr utánuk állt, a bukása nem takarta el őket. A PR ilyenkor is piros marad (az `ellenorzes` job az üres kilépési kódot is hibának veszi), tehát hiba nem csúszik át, de az E2–E37 lelete csak az őr javítása után látszik. A mostani PR-t nem érinti: az őr zöld, mindkét lépés lefutott. Javaslat: az őr bukása ne állítsa meg a jobot azonnal, hanem a végén buktasson.
2. **A helyi kapuban ugyanaz a sorrendi hiba megmaradt.** `eszkozok/push_elott.py:1525` az F217-tel felülírja a lapokat, az őr a `:1549`-en, utána fut, a visszaállítás csak a futás végén jön (`:1389`). A következő kiadásnál a teljes helyi kapu így ugyanazt a hamis F218-bukást adhatja, amelyet a DT-F241dos a CI-ben megszüntetett. Kódolvasásból; teljes kaput nem futtattam. A `push_elott.py --ci-egyezes` a sorrendet nem nézi, ezért zöld.

## Táblázat

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| (a) 1. tétel, a repón belüli próba | OK | `teszt_futas.py:90` | `Befagyasztas.test_gk30_az_eles_repoban_a_befagyasztott_minta_kimarad`: kód 0. Nincs már ciklus és feltétel; ha a TEREMT-001 feloldódik, az `fo.futtat` 2-t ad, és a próba elbukik. Üresen nem tud lefutni |
| (a) 1. tétel, a repón kívüli próba | OK (kódolvasás), a futása NEM ELLENŐRIZHETŐ | `teszt_futas.py:74` | először `assertIn`-nel megköveteli, hogy a TEREMT-001 be legyen fagyasztva (az `adat/lap_befagyasztas.tsv` 3. sora), utána kötelezően generál. Itt nem futtattam, mert lapot generál. Az E56-mérésben az új generátor a TEREMT-001-et elkészítette, tehát várhatóan zöld |
| (a) Gyengülés | OK | – | az állítások ugyanazok (kód 0, nincs „kihagyva”, a lap létrejön). Két mintalap helyett egy motívumon mér; ma csak ez a befagyasztott lap készül el az új generátorral a mért körből az ANTROP-001 mellett |
| (a) A `Befagyasztas` többi próbája | OK | – | három próba egyenként: kód 0 |
| (a) `Celnev`, `G01Mod` | OK (az 1. ellenőrzésből) | – | ott 9 teszt OK, a kódjuk azóta nem változott. Most nem futott végig: a gép sorára várt |
| (a) 2. tétel, UTF-8 wrapper | OK | `teszt_futas.py:17` | `kis_kapuk.py --alap e187a3650…`: 0 HIBA; a CI F243-lépése zöld |
| (a) 3. tétel, hash-őr | OK | – | a CI-ben az F218-lépés zöld; helyben `hash_or_kapu.py --mod kiadas`: 211 egyezik, 0 eltér |
| (b) Tiszta áthelyezés | OK | `ellenorzes.yml:48` | a két változat sorainak összevetése: egyetlen új sor van (a sorrend okát leíró megjegyzés), törölt sor nincs |
| (b) A bemenet megvan | OK | `.github/actions/diff/action.yml` | a `valtozott_fajlok.txt`-t az „Alap es fej, valtozott fajlok” lépés írja, közvetlenül az őr előtt; az `origin/main` a teljes checkoutból elérhető |
| (b) F217, E2–E37 feltételei | ELTÉRÉS (1.) | `ellenorzes.yml`, `e2_e37` | a szöveg azonos, a hatás bukó őrnél más |
| (b) F216, a workflow tesztje | OK | – | `push_elott.py --ci-egyezes`: RENDBEN; `teszt_workflow_szetosztas.py`: 24 teszt, OK |
| (b) A merge utáni állapot | OK | `hash_or_kapu.py` | a main Action új lapja után a mérce elavul, de új kiadás-kulcs nélkül az őr munka módban fut és csak figyelmeztet; az újraalapozás külön PR (DT-F241dnr) |
| (c) DT-F241dor | OK | `dontesek/uj/f241-kiadas.md:13` | az oszlopszám egyezik a többi sorral; a szó, a kérdés és a három sor egyezik a kapitány jegyzetével (`KAPITANY_SZAVAK_2026-12-29b.md`), a szó csak ezekre vonatkozik. Lásd az időzítést lent |
| (c) DT-F241dos | OK | `dontesek/uj/f241-kiadas.md:14` | a forma jó, a forrás helyesen az integrátor; a leírt ok egyezik a méréssel. A döntés a CI-re szól, a helyi kapura nem (2. tétel) |
| (c) Ütközés a mainnel | OK | – | `git grep` az origin/mainen: a DT-F241dor, dos nem szerepel |
| (d) Lapbemenet | OK | – | `git diff --numstat`: `ellenorzes.yml`, a döntésfájl, `teszt_futas.py`. `lap_hibaszam.py --kapu --alap e187a3650…` az a55ab8cde fejen: ZÖLD |
| (e) Új hiba | ELTÉRÉS (2.) | `eszkozok/push_elott.py:1549` | l. fent; más új hibát nem találtam |
| CI a fejen | OK, egy job még fut | futás 52587240224 | headSha a55ab8cde. Zöld: `e2_e37` (F218, F217, E2–E37), `e1`, `gyokerok`, `tesztek_1`, `tesztek_2`, `titokkereses`, `ellenorzes`. A `feladatkovetes` az utolsó lekéréskor még futott, az F243- és az F251-lépése zöld |
| code-review | nem futott újra | – | a különbség kódrésze egy tesztfájl, soronként elolvastam |

## Megjegyzések

- **Időzítés:** a DT-F241dor a dátumot 2026-12-29-ben rögzíti, és minden más eltérésnél megállást ír. A lap dátuma a merge-commit UTC napja (`generalt_nezetek.py:313`). Ha a merge 2026-12-30 01:00 (magyar idő) utánra csúszik, a lapon 2026-12-30 áll; a PR leírása ezt várt esetnek mondja, a döntéssor viszont nem engedi.
- **Várakozó folyamat:** a 9972-es folyamat (`teszt_futas.py Celnev G01Mod`, 19:18 óta) a gép sorában áll. A gazda parancsából indult, nem az enyém; nem nyúltam hozzá.
