# F241: a lassú adatvédelmi CI-lépés oka és javítása (2026-12-29)

**Mért lelet:** 2055 → 299 mp — az „F241 adatvedelem tesztek” CI-lépés ideje a javítás előtt és után; mind a 21 utómérés kimenete azonos a régivel.

*Gazda: claude-opus-5-6 (kért: claude-opus-5-6); kódolás: `kodolo-sonnet` (Sonnet 5.6). PR: 1555, a kód commitja `ac86aad8f`. Lap nem generálódott, lapbemenet nem változott.*

## 1. Az ok

A feltevés (ismételt betöltés) csak részben állt meg. Mind a 21 napló egyetlen hívásban, a régi kóddal is 1330 mp volt a helyi, terhelt gépen.

Az utómérés minden naplónál a többi, ugyanazt a táblát író láncot is visszajátssza, ezért egy 7 soros napló (`ki23_7`) is 237 mp volt a CI-ben. A visszajátszás négy számítást ismételt fölöslegesen (`ki23_7`, 656 mp profil alatt):

| Hely (`eszkozok/beolvaszto/beolvaszt.py`) | Mit ismételt | Idő |
|---|---|---|
| `Allapot._geres_mozdult` | soronként a lánc összes korábbi sorának bejárása | 215 mp |
| `idegen_hatasok` → `_sorindexek` | soronként az egész idegen napló SHA-1-e | kb. 116 mp (a teljes SHA-1-idő) |
| `Rogzitett._nyers` | hívásonként új tábla betöltése és indexelése | 77 mp |
| `Allapot._itelt` | hívásonként `git ls-files` és naplóolvasás | 40 mp |

Proveniencia: scope=utomeres ki23_7 a dbdeb8925 fejen | forras=cProfile, helyi gép | ts=2026-12-29.

## 2. A javítás

- A négy helyen index, ill. példányonkénti gyorsítótár; az ítéletek feltételei nem változtak.
- `eszkozok/adatvedelem_tesztek.py`: naplónként továbbra is külön folyamat fut, de párhuzamosan (a GitHubon legfeljebb 4, máshol 2 szálon). A kimenet a naplók sorrendjében áll, a bukás napló szerint látszik.

## 3. Azonos védelem

- **CI, ép adat:** 21/21 utómérés szövege és sorrendje azonos a két futásban; a zárósor mindkettőben „27 lépés futott, 0 bukott, 0 hiányzik”.
- **Rontáspróba másolaton:** 14 eset (1 ép, 13 rontott), 28 futás; a régi és az új kód kimenete és kilépési kódja 28/28 bájtra egyező. Rontások: naplózott és naplózatlan táblacella; napló idézete, pozíciója, hash-sora, törölt sora, alapja, új alakja; ítélettábla; nem követett és hiányzó ítéletnapló; engedélylista; rögzített napló. Mind a 13 rontás legalább egy naplónál bukást ad.
- **Tesztek:** `teszt_beolvaszto.py` 155 teszt, 0 hiba (3 új); `teszt_adatvedelem_tesztek.py` zöld (2 új).

## 4. Idő a CI-ben

| | Előtte | Utána |
|---|---|---|
| az F241 adatvédelmi lépés | 2055 mp | 299 mp |
| ebből a 6 teszt | 78 mp | 68 mp |
| ebből a 21 utómérés | 1977 mp | 228 mp |
| a `feladatkovetes` job | 2264 mp | 479 mp |
| a teljes workflow | 2330 mp | 485 mp |

Proveniencia: scope=ellenorzes.yml futásai | forras=GitHub Actions 52498988576 (main, dbdeb8925) és 52609484356 (PR 1555, ac86aad8f) | ts=2026-12-29. Futásonként egy mérés.

## 5. Ami piros, és nem ebből a PR-ból jön

- **CI:** a „Szabaly-tesztek (2/2)” négy tesztje bukik (`test_411_csak_mutato`, `test_szakaszrend`, `test_valtozat_mondat`, `test_cella_glosszaval`). Ugyanez a négy bukik a main `4b43117fc` fején is (futás: 52603566125).
- **Helyi teljes kapu:** két bukás. `teszt_folt_szamlalo.py`: WinError 1314, a fióknak nincs joga szimbolikus linket létrehozni; a mainen ugyanígy bukik. `teszt_gepsor.py` (`test_valodi_folyamatok_ket_hellyel_atfedik_egymast`, `1 != 2`): önállóan az ágon és a mainen is zöld. Valószínű ok: a teszt két folyamata egyszerre fűz ugyanahhoz a fájlhoz, és Windowson egy sor elveszhet; ezt külön próba nem igazolta.

## Független ellenőrzés — 1. ellenőrzés

TISZTA

Brief: `LASSU_CI_brief.md` · tartomány: `dbdeb89258303615506de3caa238c919d583ae24..ac86aad8f` (PR 1555) · szint: teljes · ellenőr modellje: `claude-opus-5-6`

**Két dolog, amely nem a diff eltérése, de a merge előtt tudni kell:**
- **A CI a fejen piros** (futás 52609484356, `conclusion=failure`). A bukó job a `tesztek_2`, négy lapteszttel; ugyanez a négy bukik a mainen is (`4b43117fc`, futás 52603566125). A gyorsított lépés zöld.
- A `naplok/F241_ADATVEDELEM_GYORS_jelentes.md` nem követett fájl a munkafában, a diffben nincs benne; nem olvastam.

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 0. Modell | OK | `.claude/agents/fuggetlen-ellenor.md:5` | kért: `opus`; tényleges: `claude-opus-5-6`. A diffben `modell` mező nincs. |
| code-review | OK | – | `code-review medium 1555`: `[]`, nincs lelet. |
| Fő kérdés: más ítélet a régi és az új kód között | OK (nem találtam ilyet) | `eszkozok/beolvaszto/beolvaszt.py` | Saját próba (`ellenor/fuzz.py`): 70 mag × 12 = 840 véletlen lépés a CLI `main`-jén, magonként egy folyamatban, hogy a gyorsítótárak éljenek a lépések között. Műveletek: `beolvaszt`, `visszavon`, `eredet`, `lenyomat`, `utomeres`, `visszajatszas`, commit; rontott napló és tábla (törölt, kettőzött, csonkolt, átírt sor), törölt vagy nem követett ítéletnapló. Kilépési kód, kimenet és a repó összes fájljának hash-e: `cmp r2.txt u2.txt` → AZONOS (3601 sor). Korlát: a próba nem ad ki átemelt (`bdb_pr`, `thayer`) láncot; ezt a CI éles futása és a rontáspróba fedi. |
| `cella_sorok` és a `sorok` írási helyei | OK | `beolvaszt.py:2114-2115`, `1902-1907` | `grep` az `eszkozok/` alatt: az `Allapot.sorok`-ba csak a `lep` ír, a következő sor az indexet tölti, kettejük között nem dobódhat kivétel. Törlés, másolás, átnevezés nincs; a visszavonás a `visszavont` halmazba megy, azt az index használója is nézi. A feltételek sorrendje cellán belül változatlan. |
| `_nyers_tablak` élettartama, írás a megosztott `Tablak`-ba | OK | `beolvaszt.py:2873`, `2941-2945` | Csak a `_nyers` használja, és csak a cella szövegét adja vissza. A `keres` legfeljebb a kulcsindexet építi. A `Rogzitett.alap` és `.gyoker` csak a konstruktorban kap értéket. Olvasási hibánál a tábla nem kerül a tárba, a `Hiba` minden hívásnál újra dobódik, mint eddig. |
| Ítéletnapló: találat sorhatáron át | OK | `beolvaszt.py:1866-1887` | A keresett rész mezői `\n`-re és tabra vágott sorból jönnek (`tsv_sorok`, 2500., 2516. sor), ezért `\n` nem lehet bennük; az összefűzés határa viszont `\n`. `ellenor/itelt.py`: 200 000 véletlen napló (CRLF, dupla `\r`, kettévágott sor, üres mező, nem UTF-8 bájt, U+2028): 101 210 találat, 0 eltérés a régi alakhoz képest. |
| Az ítéletnapló tárának élettartama | OK | `beolvaszt.py:1810`, `1876` | Állapotonkénti. A kiírás előtti ellenőrzés (`ellenoriz_eredmeny`) új `Allapot`-tal, frissen olvas. A `beolvaszt` és a `visszavon` csak a legvégén ír (`iras`). Eltérés csak akkor lehetne, ha külső folyamat futás közben írja át a naplót; ott a régi kód is időzítésfüggő volt. |
| A `Hiba` helye és sorrendje az `idegen_hatasok`-ban | OK | `beolvaszt.py:3387-3393` | Az első, `nevek`-be eső sornál dobódik, mint eddig; a naplók sorrendje, az előtag-ellenőrzés és a hibaszöveg változatlan. A `nevek`-et nem érintő naplót a régi kód sem játszotta vissza. |
| `lenyomat` | OK, a sikeres ág próbája nélkül | `beolvaszt.py:3219-3242` | A próbában csak a hibaága futott (kód 2, azonos szöveg). A kód szerint a négy módosított hely egyikét sem hívja, csak a `Rogzitett` konstruktorát. |
| Párhuzamos futás: elvesző bukás, kivétel, kimenet | OK | `adatvedelem_tesztek.py:81-96` | `ellenor/futtato.py`: régi és új futtató 14 lépéses csonkgyökéren (3 MB kimenet, kivétel, `os._exit(139)`, nem UTF-8 bájt, 2-es kód, bukó teszt), CI-módban és anélkül: kód 1 = 1, a teljes kimenet bájtra azonos, mind az 5 bukás név szerint megjelenik. Következmény: a naplók kimenete csak a sorukra kerülve látszik, ezért megszakított futásnál a kész, de még ki nem írt rész elvész; a kilépési kód ettől nem lesz zöld. |
| Közös fájlt író párhuzamos folyamat | OK | `beolvaszt.py:335`, `4049` | Az utómérés git-hívásai olvasók (`show`, `ls-files`, `ls-tree`, `rev-parse`, `merge-base`). Az őrző tesztek közül a `teszt_sdbh_nev.py` és a `teszt_versmegf_javitas.py` ideiglenes mappába ír. A `teszt_sornaplok.py`-t (két napló őrzője) külön nem néztem végig; a CI-ben mindkét naplója zöld és azonos kimenetű. |
| Gyengült teszt vagy CI-feltétel | OK | `git diff --numstat` | 42/1, 31/11, 63/0, 34/1 sor. A tesztfájlokban csak új teszt és egy docstring-sor változott; a `.github/` nem változott, `continue-on-error` vagy feltétel nem került be. |
| Brief 1: az ok számmal | OK | PR-leírás | A négy ismételt számítás a kódban igazolható. A profil nyers számait nem mértem újra. |
| Brief 2: azonos eredmény naplónként, rontott adaton is | OK | `rontas_regi/`, `rontas_uj/` | `cmp` fájlonként: 28/28 azonos (6 futás kód 0, 22 kód 1). A CI-kimenetek (régi: 52603566125, új: 52609484356) `diff`-je a lépésre: mind a 21 utómérés blokkja azonos; az eltérés csak a 3 új teszt neve és a 152 → 155 tesztszám. |
| Brief 3: tesztek, `push_elott.py`, PR, mért idő | OK, megjegyzéssel | `push_elott.log` | CI-lépés: 2055 mp (52498988576) és 1604 mp (52603566125) → 299 mp (52609484356), „27 lépés futott, 0 bukott, 0 hiányzik”. A `push_elott.py` 2 bukott lépéssel zárt (`teszt_gepsor.py`; `teszt_folt_szamlalo.py`, WinError 1314), és a szkript szerint ilyenkor nem mehet push; a PR-leírás ezt megnevezi, a két teszt nem a módosított kódot méri. A PR-leírásban az „utána” idő még nincs benne. |
| Brief: a kódolás `sonnet` alágensben | NEM ELLENŐRIZHETŐ | – | A diffből nem látszik; a commit záró sora Opus 5.6-ot ír. |
| Brief, megállási pontok (lapbemenet, kihagyott lépés) | OK | – | `git diff --numstat … -- adat konkordancia eszkozok/lapgen .github motivumok lexikon '*.tsv'`: 0 sor. |
| A1–A2 | OK | – | A diffben nincs adatállítás és nyitott tétel. |
| A3–A6 | OK | – | A diffben nincs tartalmi réteg (4 `.py` fájl). |
| 3. CI a fejen | OK a fejre szól; a futás piros, örökölt | `tesztek_2` | `headSha` = `ac86aad8f`. Bukik: `test_411_csak_mutato`, `test_szakaszrend`, `test_valtozat_mondat`, `test_cella_glosszaval`; a main `4b43117fc` futásán ugyanez a négy. Az `e2_e37`, `e1`, `gyokerok`, `tesztek_1`, `feladatkovetes`, `titokkereses` zöld. A `futtat.py`-t ezért nem futtattam újra. |
| Célzott tesztek | OK | `teszt_beolvaszto.py`, `teszt_adatvedelem_tesztek.py` | 22 kiválasztott teszt (`y_*`, `ze1`, `ze3`, `zf*`, `v*`, `zd3`): 0 hiba; `teszt_adatvedelem_tesztek.py`: OK. A teljes `teszt_beolvaszto.py` a CI-ben: 155 teszt, 0 hiba. A `teszt_futtat.py --diff`-et a gép terhelése miatt nem futtattam. |
| Lista 1: kiszűrt vagy törölt sorok | OK | – | Adatsor: 0. Kódban 13 törölt sor, mind helyettesítve. |
| Lista 2: kulcstartomány-lefedettség | OK | – | Nem érintett (nincs adatváltozás); mind a 21 napló lefut. |
| Lista 3: a „nulla-diff” hatóköre | OK | – | Vonatkozik: 21 ép napló CI-kimenete, 28 rontott/ép futás, 840 véletlen lépés, a futtató kimenete. Nem vonatkozik: a Sefaria-archívummal futó helyi teljes utómérésre (a CI és a rontáspróba is `--archivum-nelkul` futott); ezt az ágat a diff nem érinti. |
| Lista 4: táblák sorszáma | OK | – | Az `adat/` és a `konkordancia/` alatt egyetlen `.tsv` sem változott, Δ = 0. |
| Lista 5: ⛔ pontok | OK | – | A briefben ⛔ jel nincs; a megállási pontokat l. fent. |

ELTÉRÉS nincs. A próbák: `C:\Users\bases\.pardes\claude-tmp\claude\s\154804527769\scratchpad\ellenor\` (`fuzz.py`, `itelt.py`, `futtato.py`, kimenetek).
