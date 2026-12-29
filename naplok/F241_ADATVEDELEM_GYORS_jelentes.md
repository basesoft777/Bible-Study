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
