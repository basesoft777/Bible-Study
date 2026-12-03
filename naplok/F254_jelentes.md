# F254 jelentés — a gép sora több futást enged, a lapgen-osztályúból egyet

**Mért lelet:** 49/49 gépsor-teszt zöld (a korábbi 29 + 20 új: helyek 1/3, kizárólagos + rendes, két kizárólagos, hátsó, régi-új vegyesen, két valódi folyamatpár: két hellyel átfedik egymást, két kizárólagos nem); a teljes kapu helyi futásán minden lépés RENDBEN volt, a lapgen-tesztsor (F251) 980 mp alatt, kizárólagos jegyen, nincs új bukás; egyetlen HIBA az E26 `DT-F01` helyőrző-ütközése volt (a #997/F252 jelentésében ugyanez a helyőrző áll), ezért a döntés helyőrzője `DT-F254`.

## Alap
Brief nélküli indítás (`alap:` sor). A szerkesztő, 2026-12-03, szó szerint: „nem kell mérni, engedjünk rá mást is a gépre, nem mutatkozik valós kockázat”. Előzmény: 11:10-kor a VPS 8 magjából kb. 1,6 dolgozott, miközben a gazda teljességmérése egy `push_elott` mögött várt. Döntés: `dontesek/uj/f254-gepsor-helyek-e5a08d.md` (DT-F254).

## Mi változott
- `eszkozok/gepsor.py`: a helyek száma a repón kívülről jön (`PARDES_SOR_HELYEK`, különben a sorkönyvtár melletti `gepsor.json` `{"helyek": N}`; hiányzó vagy hibás érték: 1, így a helyi gépen semmi nem változik). A jegy `kizarolagos` mezőt kap. Szabály: a jegy indul, ha az előtte álló élő jegyek száma kisebb a helyeknél, és kizárólagosnál előtte nincs kizárólagos jegy. A `kizarolagos` mező nélküli (régi kódú) jegy kizárólagosnak számít. `Sor(..., kizarolagos=, helyek=)`, `futtat --kizarolagos`; az `allapot` kiírja a helyek számát és a kizárólagos jelzést. A FIFO, a `--hatul` (most: nincs várakozó rendes jegy és van szabad hely), a halott jegy, az újrabelépés és a napló marad; a napló fejléce nem változott (a régi olvasók és a meglévő napló érvényesek).
- Kizárólagos: `eszkozok/lapgen/tesztek/futtat.py`; a `push_elott.py` F251 lapgen-tesztsor lépése; a teljes kapu, ha a diffje lapgen-tesztsort indít (`lapgen_teszt_kell`; diff-hibánál az óvatos irány). A `general.py`, az F217 és az E2–E39 lépés rendes jegy maradt (lásd: Kérdés).
- Szöveg: `MUNKAMENET.md` „Két gép” és „Menet-ellenőrzés” 5., `CSAPDAK.md` „Két gép” „A gépek”, `IRANY.md` hatodik kivétel (szó szerint), `dontesek/uj/`.

## Holtpont-érv
Az új szabály szerint a jegy csak az előtte állókra vár, és a jegyek csak elfogynak a sor elejéről, így a váró mindig korábbi jegyre mutat: kör nincs. A régi kód csak az első jegyre vár, így nála is a sor elején álló mindig indul. A régi jegyet az új kód kizárólagosnak és (a második helytől) várónak tekinti, tehát óvatosabb. Teszt: `test_holtpont_nincs_regi_es_uj_vegyesen` (modell-szimuláció a valódi `akadalyok`-kal, 4 helyszám × 60 forgatókönyv), és az egyes helyzetek fájlrendszeres tesztjei.

## Ellenőrök
- `/code-review medium`: 4 nit (általános lapgen-lépések rendes jegyen; a kiírt hely kizárólagosnál; a szimuláció üres feltétele és hátsó jegy nélkül; napló nem jelöli a kizárólagosságot). Javítva: a szimuláció feltétele és leírása. Elvetve egy sorral: a kiírt hely (csak szöveg), a napló jelölése (a fejléc bővítése a régi olvasókat és a naplót érvénytelenné tenné; külön tétel, ha kell).
- Független ellenőr (ELTÉRÉS: 7 tétel), javítva: (F1c) kizárólagos futás rendes jegy alatt FIGYELEM-sort ír, teszttel; (F1e) a `_hatul_akadaly` ugyanazt a feltételt nézi, mint a `_hatul_indul`, teszttel; (F1f, F4a) a docstringek és a `MUNKAMENET.md` 5. pont pontosítva; (F3b) a szimuláció leírása; (F4c) `DT-F254`. Nem javítva: (F1d) a várakozó kizárólagos helyet foglal — lásd Kérdés; (F3c) a `sorban` kizárólagosságát külön teszt nem méri (a `teszt_push_elott.py` ál-`Sor`-ja elnyeli) — kis, külön teszt, ha az integrátor kéri; (F1g) a jegy `helyek` mezője nem olvasódik (csak információ).

## Kérdés az integrátornak (tartalmi)
1. **Várakozó kizárólagos helyet foglal.** A számlálás az előtte álló összes jegyet nézi, nem a futókat: 3 helynél a sor `K1 (fut), K2 (vár), K3 (vár), R` esetén R vár, pedig egy futás megy. Biztonságos, szigorúan FIFO-hű, de kisebb a kihasználás. Ha kell, a várakozó kizárólagos kivehető a számlálásból (a futók ismeretéhez a jegyeknek állapotot kellene jelezniük).
2. **Általános lapgen-lépések** (`general.py`, F217, E2–E39 a teljes kapun kívül): rendes jegy, 3–4 GB-os futások. Három ilyen egyszerre + egy kizárólagos tesztsor (14,7 GB csúcs) a 15 GB fölé vihet (lassulás, kill nem várható). A brief szerint csak a tesztsor és a teljes kapu kizárólagos; változtatás a szerkesztő szavára.
3. **F241-brief 62. sora** a régi `gepsor.py futtat … futtat.py` alakot adja (kizárólagos jelölés nélkül): a belső jegy most FIGYELEM-sort ír; a brief igazítása a gazdáé.

## Az integrátor döntése a két kérdésre (technikai, DT920; #999 bent, merge 4f0fdaff)
1. A várakozó kizárólagos jegy marad a számlálásban (biztonságos, FIFO-hű); a kihasználás a gépsor-napló hatásmérésével a próbalap után dől el.
2. A `general.py`, az F217 és az E2–E39 rendes jegy marad, a szerkesztő szava szerint: „nem kell mérni, engedjünk rá mást is a gépre, nem mutatkozik valós kockázat”; a 16 GB swap miatt lassulás jöhet, leállás nem; a próbalap utáni hatásmérés nézi. Az F241-brief 62. sorának igazítása a gazdáé (az integrátor továbbítja).
A VPS-en a `~/.pardes/gepsor.json` `{"helyek": 3}`, a `gepsor.py allapot` első sora „Helyek száma: 3” (az integrátor jelzése).

## A VPS beállítófájlja (a PR-ban nincs; a merge után az integrátor hozza létre)
`/home/biblialex/.pardes/gepsor.json`, tartalma:
```json
{"helyek": 3}
```
Ellenőrzés: `python eszkozok/gepsor.py allapot` első sora: `Helyek száma: 3 (…/gepsor.json)`. A VPS régi kódú worktree-jei óvatosabbak (csak az első jegyre várnak).

## Sorrend
A #997 (F253) előbb megy be (mindkettő a `MUNKAMENET.md`-hez nyúl); a merge előtt a main behúzása.
