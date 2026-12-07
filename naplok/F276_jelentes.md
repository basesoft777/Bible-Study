# F276 jelentés — Kapuritkítás

**A szerkesztő szava:** „a teljes gyorsitásos verzió kell” (a kérdésre: „Elfogadod most a generátoros enyhe kör ajánlását?”) — a mért eredmény: a három utolsó lapgen-PR (#1058 F269, #1076 F270, #1091 F274) mindegyike `.py`-t is érintett, így a `LAP_KOD`-bontás múltbeli nyeresége 0 perc PR-onként; sablon-szöveges PR-on a tesztsor 26,8–34,9 perc (1 609 és 2 092 mp), amit a bontás megspórol; a részleges mód mostantól dokumentum-commit után nem futtatja újra a tesztsort; egy csak dokumentumot érintő PR helyi kapuja 625 mp-ről (10,4 perc) 19 mp-re csökkent (l. 5.).

Modell: claude-sonnet-5-5 (kért: sonnet; egyezik). Mérés: `naplok/F276_meres_2026-12-07.md` (az integrátor doku-PR-ja viszi a main-re, `claude/integrator-74b74525`; ebben a PR-ban nincs).

## 1. Egyeztetett eltérés
A mérés a brief 2. pontja szerint megállást váltott ki (0 perc múltbeli nyereség); az integrátor (`local_149610fb`, technikai döntés a D8 szaván belül) továbbengedte, és a hatókört bővítette: (a) a sablon-only ágon az osztálykapu a `push_elott.py`-ban is fut, a `--ci-egyezes` a workflow-egyezés bővítésével (nem `EGYEZES_KIVETEL`-lel); (c, a második integrátor, local_74b74525: ugyanabban a fájlban) ha a PR teljes diffje csak dokumentum, a helyi kapu a gyors próba, a teljes kaput a CI adja (feltételek: a `--ci-egyezes` egyezése, egy jó és egy rossz példa a tesztben, a mért idő előtte/utána); (b) a csak dokumentumot érintő commit `--reszleges` módban ne indítson teljes kaput, teszttel mindkét útra.

## 2. Mi készült (`eszkozok/push_elott.py`)
- `sablon_csak_szoveg` / `lapgen_teszt_kell`: az `adat/lapgen_sablonok.tsv` változása nem kér tesztsort, ha csak a `mondat` oszlop tér el (fejléc, megjegyzéssorok, sorszám és -sorrend, kulcs, paraméterlista, szakasz, eredet, döntés változatlan; új, nem deklarált helyőrző sem). Alap nélkül, olvashatatlan változatnál a tábla kódnak számít.
- `sablon-osztalykapu` lépés (`LEPES_AZON`, `ZOLD_VERZIO` 3): `sablon_osztalykapu.py --kapu`, `--kapu --alap <merge-base>`, `teszt_sablon_osztalykapu.py`; a tábla, az ismert-lista, a kapu és a `lapgen/szoveg.py`, `hibafajta.py` változása érinti (részleges és gyors mód).
- `osztalykapu_egyezes`: a `.github/workflows/sablon_osztalykapu.yml` szkriptjei, hívásainak szövege, az `--alap` argumentum, a `continue-on-error` és `|| true` hiánya egyezik a lépéslistával (`ci_egyezes` a fájlból olvasva mindkettőt ellenőrzi).
- `f251_kell` és zöld jegyzés (`F251` kulcs): a részleges mód a tesztsort csak az utolsó zöld futása óta változott fájlokra futtatja; a helyi gép „megáll” döntése (`lapgen_helyben_megall`) ugyanezt követi.
- Tesztek: `teszt_push_elott.py`, `kapuritkitas_teszt`: 44 új ellenőrzés, zöld. Mért kimenet: a sablontábla szövegváltozása → `lapgen_teszt_kell` hamis; paraméterlista-változás, `.py`, más lapgen-tábla → igaz; zöld jegyzés után csak dokumentum → nem fut újra.
- `MUNKAMENET.md` „Menet-ellenőrzés” 5.: egy mondat a PR-onkénti egyszeri teljes kapuról. **Nettó hosszabbodás egy mindig betöltött fájlban** (a mondat ~330 karakter, egy régi mondat rövidítése ~60-at spórolt); a `CLAUDE.md` méretkapuja zöld. Az integrátor dönt, kell-e még rövidíteni.

## 3. Nem készült, és az ára
- **Merge előtti gépi jelzés** („a végső fejen futott-e zöld teljes kapu”, `merge_kesz.py`): nem olcsó. A zöld jegyzés a szerző gépén, a `.git` alatt él; az integrátor gépe nem látja. Hozzá a PR-nak kellene hordoznia egy jelzést (pl. egy gép által írt PR-megjegyzés vagy státusz a végső fej sha-jával, amelyet a `push_elott.py` ír és a `merge_kesz.py` olvas), tehát `gh`-írás-jogosultság és új hamisítható jel; kb. 1 session-óra. Döntés az integrátoré.
- Az F232 olvasó-tesztek lépése továbbra is minden részleges futáskor lefut (nem része a zöld jegyzésnek); ugyanaz a minta alkalmazható rá, külön tétel.
- A mérés alapján a dokumentum-commit utáni „teljes kapu” pontos kiváltója az F269/F270 jelentéséből nem rekonstruálható (a mai `RESZLEGES_LEKEPEZES` a `naplok/*.md`-t és a brief-fejlécet ismeri); az igazolt ok a tesztsor újrafutása minden részleges futáskor.

## 4. Merce_vakfolt
A sablonszöveg-változás a lapgen-tesztsor nélkül megy át; ha egy sablonsor szövege olyan kódutat tör el, amelyet csak a tesztsor lát (nem az osztálykapu, nem a visszaesés-kapu), az a PR végső teljes kapujáig rejtve marad. A bontás ezt szűkíti: új, nem deklarált helyőrzőt tartalmazó szöveg nem számít puszta szövegváltozásnak; a PR végső teljes kapuja (és a CI) változatlanul fut.

## 5. Ellenőrzés
- `push_elott.py --gyors`: 0 HIBA (33b89dd4).
- **Teljes `push_elott.py`** (d0b7d6a5, a kód- és tesztcommit utáni fej): 0 HIBA, a lapgen-tesztsor nem futott (a diff nem érinti a lapot); az új `sablon-osztalykapu` lépés három alépése RENDBEN (2 + 2 + 10 mp).

### Mért idő egy csak dokumentumot érintő PR-on (előtte / utána)
Azonos kísérlet: egy új `naplok/*.md` fájl egyetlen commitban az `origin/main` (af71e4e9) tetején, külön munkapéldányban, `python eszkozok/push_elott.py`, a gép más futása nélkül.
- **Előtte** (a main kódja, F252 sor nélküli teljes kapu): **625 mp (10,4 perc)**, 42 RENDBEN lépés. A gép sorának naplója (`gepsor.py naplo --nap 2`) 2026-12-07-én ugyanezt mutatja: kb. 15 teljes kapu 10,6–18,1 perc, kétszer 8–11 perc sorban állással.
- **Utána** (F276, `csak_dokumentum_pr`): **19 mp**, 7 RENDBEN lépés (gyors próba), 0 HIBA; a kimenet jelzi: a teljes kaput a CI adja, a merge zöld CI-hez kötött.
- A `--ci-egyezes` a gyors úton is fut (0. lépés); `--teljes` a teljes kaput kényszeríti. Tesztek: 1 jó és 9 rossz példa (adat, kód, lexikon, sablon, nem `.md`, törlés/átnevezés, üres diff, más könyvtár `.md`-je, lapot érintő doc-diff).
- **Zöld jegyzés és törlés:** egy dokumentum *törlése* (nem hozzáadás/módosítás) a részleges módban a teljes kaput kéri (a tervezett biztonsági szabály); ezt a menet közben egyszer elszenvedtem (14,8 perc). Nem módosítottam: a törlés hivatkozást törhet.
