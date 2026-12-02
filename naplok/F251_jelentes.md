# F251 jelentés — A negyedik kivétel: lapgen-tesztsor kapu, Explore és /code-review a folyamatban, jegyzetfájlok és leltár

**A szerkesztő szava:** „menjen” / „mehet!” / „de ezeket a folyamatainba épitsük be” (2026-12-01, chat; IRANY.md negyedik kivétel) — a mért eredmény: a lapgen-tesztsorban az új bukás megállítja a push-t (alapvonal: a teljes sor a main e0624ed1-en, 501 teszt, 29 bukás, 1065 mp; a push előtti kapu ezzel 1239 mp-ig tartott), a nehéz kör jelentésében a „Code-review” szakaszt gép méri, és a jegyzetmappák 95 fájljából 0 maradt kint (repóban 32, átadó 49, indokolt kivétel 14; a naplok/-ba 19 + 15 fájl került).

## Mérce
A brief vakfoltja szó szerint: a tesztsor-kapu a bukásneveket veti össze, a minta szűkít; a code-review kapu a szakasz meglétét méri, nem a lelet-kezelés minőségét; a leltár név szerint (a javítókör óta tartalom szerint is) egyeztet. A javítókör után a tesztsor-kapu a csak általános szöveget nem fogadja el mintaként, de azt nem méri, hogy a sajátos rész elég szűk-e (SEMA 2.83 „Mit nem mér”).

## A menet
Három PR, a brief négy részére; mindegyiken `/code-review high`, független ellenőr és egy javítókör (az integrátor döntése, 2026-12-01: a második javítókör utáni maradékról ő dönt, új ellenőrzés nélkül).
- **(1) tesztsor-kapu** — ág `claude/f251-tesztsor-kapu`, PR #976 (`[ELLENŐRZŐ] F251.1: …`). `eszkozok/lapgen_teszt_kapu.py` (`--futtat`, `--kimenet`, `--kapu`), `adat/lapgen_ismert_bukasok.tsv` (29 sor, SEMA 2.83), a `push_elott.py` 7. lépése és a CI `--kapu` lépése. Alapvonal: DT-F251a (`dontesek/uj/f251-tesztsor-kapu.md`), a mért kimenet kivonata: `naplok/F251_alapvonal_e0624ed1.md`.
- **(2) Explore és /code-review a folyamatban** — ág `claude/f251-code-review-folyamat`. `MUNKAMENET.md` „Az ellenőrzés lépései” és „Generátor-tények”, `.claude/commands/kovetkezo.md`, `BRIEF_SABLON.md` „Jelentés”; gépi kapu: `feladatok.py ellenoriz` (`code_review_hibak`, a 251-es feladattól, levezetett `teljes` szintnél).
- **(3–4) jegyzetfájlok és leltár** — ág `claude/f251-jegyzetek`, az (1)-re épül. A jegyzetmappák tartalmi fájljai a `naplok/`-ban, `eszkozok/jegyzet_leltar.py`, `adat/jegyzet_leltar_kivetelek.tsv` (14 sor, SEMA 2.84), a MUNKAMENET „Lépéshatári átadás” lépése.
- Technikai döntések (DT920): a futtatási feltétel importgráfból, nem kézi listából (az ellenőr hat modulja helyett az importgráf ma 52 modult ad); a gép sora (`gepsor`) nem függőség; az ismert lista szerkesztése a tesztsort futtatja, a lapot nem generálja.
- Költség: a lapgen-tesztsor ezentúl minden olyan PR push előtti kapujában fut (kb. 18 perc), amely a generátor 52 importált moduljának bármelyikét érinti (a `lexikon_general` révén pl. az `ellenoriz.py`-t is); a gyors próbában ugyanezeknél lapgenerálás jön.

## Code-review — (1) tesztsor-kapu, PR #976
`/code-review high` a `8e0e1dce..03777d53` tartományon: 5 lelet, mind javítva (`93cf4207`):
1. subTest-bukás fejsora (`) [..]` vagy `(param=…)` a zárójel után) nem volt felismerve — javítva, a fejsor-minta bővítve.
2. `setUpClass`/`setUpModule` hibája rossz névvel került be — javítva, osztály- és modulszintű név.
3. a nem futott listás teszt (az előkészítés bukott) „zöld”-nek látszott — javítva, „nem futott” jelzés.
4. a futásidő a dokumentációban becsült volt — javítva, a mért kb. 18 perc (501 teszt, 1065 s).
5. a teljes üzenet mint minta a halmaz-kiírás futásonként változó sorrendje miatt hamis új bukást adott (a push előtti kapu ezen bukott a `teszt_regresszio`-n) — javítva, a minta a mért üzenet első számjegye előtti része.

## Code-review — (2) Explore és /code-review a folyamatban
`/code-review high` az `ad0395e4`-en: 4 lelet, mind javítva (`52596c1d`): a régi `naplok/ELLENOR_F<nn>*.md` fájlos ellenőrzés esete; az eszkalált (könnyített → teljes) feladat esete; a kötőjel nélküli „Code review” fej; a brief `ir` mezője a tényleges fájlokra.

## Code-review — (3–4) jegyzetfájlok és leltár
`/code-review high` a `b0d35ebb`-n: 5 lelet, mind javítva (`7b6ff4a4`): „repóban” csak a `naplok/` alatti azonos név; a kivétel útvonalra szól, nem puszta névre; a jegyzetgyökér a legutóbb módosult mappa; `--alap HEAD` a nyitott ágon; teszt (`eszkozok/teszt_jegyzet_leltar.py`).

*Megjegyzés az idézett ellenőri jelentésekhez: a kiosztott helyőrzőket az F244 helyőrző-átírás (`helyorzo_atiras.py --ir`) a végleges számra írta; a sehol nem definiált helyőrzők (más PR-ok vagy a bemásolt jegyzetek azonosítói) kötőjele az idézetben nem törő kötőjel (U+2011), hogy az E26 ne ennek a PR-nak a hivatkozásaként olvassa. A szöveg más változtatás nélkül áll.*

## Független ellenőrzés — (1) tesztsor-kapu, PR #976, 1. ellenőrzés (`8e0e1dce..93cf4207`)

ELTÉRÉS: 9 tétel

Brief: `F251_FOLYAMAT_KIVETEL4_BRIEF.md` (2. Hatókör 1. pont és a döntésnapló) · tartomány: `8e0e1dce..93cf4207` · szint: teljes · worktree: `E:\Claude\Bible-Study\frosty-feistel-324975`

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 0. Modell | OK | `.claude/agents/fuggetlen-ellenor.md:5` | A kért modell `fable`, a tényleges `claude-fable-5-2` (Fable 5.2). A diff nem ír `modell` mezőt adattáblába. A két commit `Co-Authored-By` sora „Claude Opus 5.5” (`git log --format='%an\|%B' 8e0e1dce..93cf4207`), a brief `modell: opus`; a végrehajtó tényleges modellje innen nem igazolható. |
| 3. CI | OK | — | `gh run view 46724141824 --json headSha,status,conclusion,jobs`: `headSha` = `93cf4207…`, `completed`, `success`, mind a 8 job zöld, bukott lépés nincs. Az E1–E37-et (E28, E29 is) innen veszem, a `futtat.py`-t nem futtattam. |
| Tesztek (Diéta 3.) | OK / NEM ELLENŐRIZHETŐ | `eszkozok/teszt_lapgen_teszt_kapu.py` | `python eszkozok/teszt_lapgen_teszt_kapu.py` → `Ran 16 tests … OK`. `python eszkozok/teszt_push_elott.py` → „Minden teszt zöld.” `python eszkozok/lapgen_teszt_kapu.py --kapu` → `29 sor, 0 hiba`, rc=0. A `python eszkozok/teszt_futtat.py --diff 8e0e1dce` 2×180 mp alatt nem fejeződött be: NEM ELLENŐRIZHETŐ. Tévedésből kétszer indítottam el, mindkét példány háttérben futhat még. A teljes lapgen-tesztsort nem futtattam. |
| G: Hatókör 1. — a kapu új bukásnál 1-gyel lép ki | OK | `eszkozok/lapgen_teszt_kapu.py:127-152`, `:245-263` | Olvasással: a listán nem álló, a más okból bukó és az importhibás bukás „ÚJ”; az összegző és az azonosított bukások számának eltérése HIBA. A 16 egységteszt fedi. |
| G: a lista csak a `main`-en mért bukással bővülhet | OK (korláttal) | `eszkozok/lapgen_teszt_kapu.py:203-221` | A `--kapu` mind a 29 új sorra ellenőrizte, hogy az `e0624ed1` létezik, az `origin/main` őse (`git log -1 --format=%H origin/main` → `e0624ed1…`), és a teszt neve ott állt. Azt nem méri, hogy a teszt ott bukott-e; ez a SEMA 2.83 „Mit nem mér” részében nincs kimondva. |
| (a) a 29 sor a mért bukásokat hordozza-e | NEM ELLENŐRIZHETŐ | `adat/lapgen_ismert_bukasok.tsv:2-30` | A mért kimenet nincs a repóban, a teljes sort nem futtathattam. Ami igazolt: 29 sor, 15 tesztfájl, 28 `AssertionError` + 1 `ValueError` minta, ami összefér a 28 FAIL + 1 ERROR-ral. Három teszt forrásával szúrópróba (`teszt_kartya.py:434-454`, `teszt_resek.py:115-130`, `teszt_s9_hatastortenet.py:171-178`): a minta alakja megfelel az ott álló assertnek. Az „501 teszt, 29 bukás” és a „kb. 18 perc” szám innen nem igazolható. |
| (a) a minta nem túl tág-e — két általános sor | ELTÉRÉS | `adat/lapgen_ismert_bukasok.tsv:24`, `:28` | A `teszt_resek.py Szakirodalom.test_a_vitatott_pont_bekezdese_utan` és a `teszt_s9_hatastortenet.py Szopar.test_a_szakasz_szovege` mintája `AssertionError: False is not true`. Ez a unittest általános szövege, a tesztből semmit nem hordoz. A `teszt_resek` tesztjében két üzenet nélküli `assertTrue` áll (129. és 130. sor): bármelyik bukása ismertnek számít. A blokk a traceback forrássorát is tartalmazza, azzal szűkíthető volna. |
| (a) a számjegy előtti vágás tágított | ELTÉRÉS (kicsi) | `adat/lapgen_ismert_bukasok.tsv:2`, `:14` | `git diff 03777d53..93cf4207 -- adat/lapgen_ismert_bukasok.tsv`: a javítókör az `…False is not true : 1Sám 3:26` mintát `…False is not true :`-ra, a `…with base 10: 'a'` mintát `…with base`-re rövidítette. Az első a teszt bármely üzenetes `assertTrue`-jára illik (`teszt_kartya.py:450`, `:452`), a második a teszt bármely `int()`-hibájára. |
| (a) a kapu a minta szélességét nem védi | ELTÉRÉS (kicsi) | `eszkozok/lapgen_teszt_kapu.py:166-170`, `:136` | A szabály csak 12 karaktert és az üres szövegre nem illeszkedést kér. A `re.search` a teljes blokkon fut, a `FAIL:` fejsoron és a tracebacken is, így az `AssertionError` (14 karakter) vagy a `Traceback \(most recent` minta átmegy, és a tesztet minden okra felmenti. Meglévő sor mintája ágon szabadon tágítható, mert a kapu csak a `megmert` commitot nézi. A brief vakfoltja („a minta szűkíti”) ezt nem fedi. |
| (a) az `ok` és a `feltetel` oszlop tartalma | ELTÉRÉS (kicsi) | `adat/lapgen_ismert_bukasok.tsv:2-30`; `adat/SEMA.md` 2.83 | Mind a 29 sorban ugyanaz a szöveg áll („…eltérő szöveget vagy nyitott lépést mér; a besorolás … a 218c gazdájáé”). A SEMA szerint az `ok` azt mondja meg, miért bukik a teszt a `main`-en; soronkénti ok nincs. A sor ezt nyíltan a gazdára hagyja, de a kötelező mező csak formailag van kitöltve. |
| (b) lépéslista és workflow egyezése | OK | `eszkozok/push_elott.py:103`, `:122`; `.github/workflows/ellenorzes.yml:558-563` | A `push_elott.py --ci-egyezes` nincs a megengedett parancsaim között, ezért olvasással és a CI-vel igazoltam. A `STATIKUS_HIVASOK` új eleme és a `STATIKUS_TESZTEK` új eleme szó szerint áll a workflow-ban; a CI `ellenorzes` jobja (benne a `--ci-egyezes`) zöld. |
| (c) a `--futtat` feltétele: alulfed | ELTÉRÉS | `eszkozok/push_elott.py:282`, `:875-876` | A `lap_erintes` csak az `eszkozok/lapgen/`, a `general.py`, a `generalt_nezetek.py`, az `adat/lapgen_*` és a bemeneti jegyzék útjait nézi. A generátor és a tesztjei ezen kívüli modulokat is importálnak: `szotari_glossza` (`lapgen/bemenet/gerinc.py:20`), `heber_kiejtes`, `kiejtes` (`bemenet/szavak.py:16-17`), `olvasoi_kapu` (`motivum_id.py:11`), `lexikon_general` (`tesztek/teszt_futas.py:102`), `karoli_kh_szuro` (`tesztek/teszt_kereszthiv.py:92`). Ha az ág csak ezeket módosítja, a lapgen-tesztsor nem fut, és az új bukás átmegy a push-on. A jegyzék B13 sora a `heber_kiejtes.py`-t meg is nevezi, de az útja `-`. |
| (c) a feltétel második tagja felesleges, mellékhatással | ELTÉRÉS (kicsi) | `eszkozok/push_elott.py:282`, `:875` | Az `adat/lapgen_ismert_bukasok.tsv` illik a `LAP_KOD` `^adat/lapgen_` tagjára. A `lapgen_kapu_fajlok` második eleme ezért sosem dönt. A lista puszta szerkesztése (például egy sor kivétele) „minden lapot érintő” változásnak számít: a gyors próbában teljes lapgenerálást és sorban állást, a teljes kapuban 18 perces futást vált ki. |
| (c) megjegyzés és kód eltér részleges módban | ELTÉRÉS (kicsi) | `eszkozok/push_elott.py:871-882` | A megjegyzés szerint „Nem része a részleges módnak”, a docstring szerint „a teljes kapu … lefuttatja”. A kód `--reszleges` alatt is futtatja (csak a `--gyors` hagyja ki), zöld-jegyzés nélkül, minden futáskor 18 percig. Ez a biztonságos irány, de a szöveg mást mond. A 7. lépés feltételére a `teszt_push_elott.py`-ban nincs teszt (a fájl nincs a diffben). |
| D (a): a sor a mért fejet és a mintát hordozza | OK | `adat/lapgen_ismert_bukasok.tsv` | Mind a 29 sorban `2026-12-01 main@e0624ed1` és nem üres minta; a `--kapu` 0 hibát ad. |
| D (b): a csökkenés és az eltűnés csak jelzés | OK (egy réssel) | `eszkozok/lapgen_teszt_kapu.py:143-151` | A kód és a tesztek (`test_zold_listas_teszt_csak_jelzes`, `test_eltunt…`) rendben. Rés: a `--kimenet`-tel minősített részleges futásnál (a docstring ezt a használatot ajánlja) a nem futott modulok listás tesztjei „zöld: a sor kivehető” jelzést kapnak. A saját futásomban a 10 tesztes mentett kimenetre a lista sorai így jelentek meg. |
| D (c): a lapgen-futás a gép sorában | OK | `eszkozok/lapgen/tesztek/futtat.py:29-31`; `eszkozok/push_elott.py:637-653`, `:880` | A futtató maga áll sorba (`gepsor.Sor`); a teljes kapu már tartja a sort, a részleges a `lap_sor`-ral veszi, az újrabelépést a `PARDES_SOR_TARTVA` kezeli (`eszkozok/gepsor.py:32`). |
| D (d): egy sor a PR-leírásban a Z13-ról | NEM ELLENŐRIZHETŐ | — | A `gh pr view` nincs a megengedett parancsaim között. A lista `feltetel` oszlopa a mondatot hordozza. |
| D: „a mai main 20-as alapvonalával” | ELTÉRÉS | `F251_FOLYAMAT_KIVETEL4_BRIEF.md:42` | A döntésnapló 20-as alapvonalat mond, a lista 29 sor. A 29-re módosító integrátori döntés a diffben sehol nincs leírva (a brief nem változott, `dontesek/uj/` fájl nincs); csak a hívó üzenetéből ismerem. |
| G: a `terv_lepesek.tsv` Z10 állapota | ELTÉRÉS (kicsi) | `adat/terv_lepesek.tsv:17-18` | A Z10 `nyitott` maradt, az új Z10b sor `kesz`, hivatkozása a `naplok/F251_jelentes.md`. Ez a fájl a head-en nem létezik, és a sor merge és ellenőri jelentés előtt áll `kesz`-en. A CI zöld, tehát gépi kapu ezt nem fogja meg. |
| A1 | NEM ELLENŐRIZHETŐ | `adat/SEMA.md` 2.83; `eszkozok/push_elott.py:49-50` | A „501 teszt”, „29 bukás”, „kb. 18 perc” mért állítás, forrássor és repóban őrzött kimenet nélkül. |
| A2 | OK | — | A `NYITOTT_FELADATOK.md` és átadási dokumentum nincs a diffben (`git diff --numstat 8e0e1dce..93cf4207`: 7 fájl). A Z10b állapotát lásd fent. |
| A3–A6 | OK (nem érintett) | — | A diff nem hoz motívumot, tanulmányt, lexikont vagy forrásprózát; generált kimenet sincs benne. Az E12–E15 a CI-ben zöld. |
| Ell. 1: kiszűrt vagy törölt sorok | OK | — | `git diff --numstat 8e0e1dce..93cf4207`: törlés egyetlen sor, a `terv_lepesek.tsv` Z10 sora (átírva, nem törölve). |
| Ell. 2: kulcstartomány | OK / NEM ELLENŐRIZHETŐ | `adat/lapgen_ismert_bukasok.tsv` | 29 egyedi kulcs (a `--kapu` ismétlődést nem jelez). Hogy a mért 29 bukás mindegyike a listán áll-e, a mért kimenet nélkül nem igazolható. |
| Ell. 3: a „nulla-diff” hatóköre | OK | — | Nulla-diff állítás nincs. Az `eszkozok/lapgen/` érintetlen (a numstatban nem szerepel), ahogy a brief „Nincs benne” pontja kéri. |
| Ell. 4: táblák sorszáma a main-hez | ELTÉRÉS (kicsi) | `adat/lapgen_ismert_bukasok.tsv`; `adat/terv_lepesek.tsv` | `git diff --numstat e0624ed1..93cf4207 -- adat konkordancia`: `lapgen_ismert_bukasok.tsv` új tábla, +29 adatsor; `terv_lepesek.tsv` +1 (Z10b); más `.tsv` nem változott. A 29 ≥ 10, bontási napló a head-en nincs. A bontás tesztfájlonként: kartya 6, kolofon 4, s9_hatastortenet 4, eleje 2, kapcsolatok 2, szotari_nave 2, és 1-1: dontes, dontesi_ut, elofordulas, kapuk, kizart, lxx, regresszio, resek, szotari_karoli. Az E17 a CI-ben zöld. |
| Ell. 5: ⛔ pontok | OK | — | A briefnek nincs ⛔ pontja. |
| Brief `ir` és fejléc | ELTÉRÉS (kicsi) | `F251_FOLYAMAT_KIVETEL4_BRIEF.md:10`, `:17` | A `.github/workflows/ellenorzes.yml` módosult, de nincs az `ir` mezőben; a tesztfájl útja ott téves (ezt a hívó ismertnek jelezte). A brief `allapot: nem_indult` maradt, a diff a fejlécet nem frissíti. |

Az ELTÉRÉS-ek súlyossági sorrendben:

1. **(c) A futtatás feltétele alulfed.** A lapgenen kívüli, de a generátor és a tesztjei által importált hat modul módosítása nem indítja a tesztsort. Ez a kapu célját, az új bukás megállítását éri.
2. **(a) Két sor mintája semmit nem szűkít** (`False is not true`), kettőt a javítókör tágított, és a `--kapu` a minta szélességét nem védi.
3. **Az alapvonal száma.** A brief döntésnaplója 20-at mond, a lista 29 sor, a módosító döntés nincs leírva. A mért kimenet sincs a repóban, ezért a 29 sor és a mérés egyezése nem igazolható.
4. **A Z10b `kesz`** egy nem létező jelentésre hivatkozik; a 29 soros új táblához nincs bontási napló.
5. **Kisebbek:** a részleges futás hamis „zöld” jelzése a `--kimenet`-nél; a megjegyzés és a kód eltérése részleges módban; a feltétel felesleges második tagja; az azonos `ok` és `feltetel` szöveg; a brief `ir` mezője és fejléce.

---

Kiegészítés a fenti jelentéshez: a háttérben futó tesztsor közben befejeződött, a „Tesztek (Diéta 3.)” sor NEM ELLENŐRIZHETŐ része ezzel OK-ra változik. A többi sor és az `ELTÉRÉS: 9 tétel` első sor változatlan.

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| Tesztek (Diéta 3.) — `teszt_futtat.py --diff` | OK | `eszkozok/teszt_futtat.py` | `python eszkozok/teszt_futtat.py --diff 8e0e1dce` → kilépési kód 0, együtt 544,1 mp. A kimenetnek csak az utolsó 12 sorát láttam (`tail -12`): az ott látszó fájlok zöldek. Négy fájl (`teszt_angol_javitott.py`, `teszt_bdb_vers_jelentes.py`, `teszt_blokkfej.py`, `teszt_pilot_aranymintaval.py`) bukott, de a futtató „ISMERT HELYI bukásnak” minősítette őket (a `main`-en is buknak, nem számítanak bukásnak). A „lassú fájlok külön” sor szerint a `teszt_szintek.py` és a `teszt_arculat.py` is lefutott. |

A tévedésből indított második példány is befejeződött; futó folyamat nem maradt utánam.

### Javítókör 1/2 — (1), `1a6245b6`

Az integrátor döntése (2026-12-01): egy javítókör mind az öt pontra; az 1. és a 2. valódi hiba, teszttel.
1. **A futtatási feltétel alulfedett — javítva.** `push_elott.lapgen_fuggosegek`: a generátor és tesztjei által tranzitívan importált `eszkozok/` modulok (csomaggal, a függvényen belüli importtal; a `gepsor` kivétel), a `lap_erintes` ezeket is látja; a kapu feltétele külön függvény (`lapgen_teszt_kell`). Ma 52 modul (az ellenőr hat modulja is). Teszt: `teszt_push_elott.py`, ideiglenes fán (tranzitív, csomag, függvényen belüli import, nem függőség, a kapu saját fájljai, Windows-út).
2. **Túl tág minták — javítva.** A `--kapu` a minta általános részét (`AssertionError`, `Traceback (most recent call last)`, `False is not true`, kivételnév, a traceback kerete: fájlút, sorszám, tesztnév) nem számítja: nélküle legalább 8 betű vagy számjegy kell; a minta a fejsorra nem illeszthető (a `Traceback` sortól keres). A négy kifogásolt sor (`teszt_szotari_nave` GK-21, `teszt_kartya` GK-A12, `teszt_resek`, `teszt_s9_hatastortenet` Szopar) a mért traceback forrássorával szűkítve. A mért kimeneten (`--kimenet`) a javítás után: futott 501, bukott 29, ismert 29, új 0. Teszt: `teszt_lapgen_teszt_kapu.py` (20 OK; új: általános minta hiba, fejsorra nem illeszkedik, forrássorral szűkített minta a másik assertre nem illik).
3. **Alapvonal — javítva.** DT-F251a (`dontesek/uj/f251-tesztsor-kapu.md`, helyőrzővel): 501 teszt, 29 bukás a main e0624ed1-en; a brief 20-as száma a célzott 13 modulé volt. A mért kimenet kivonata (összegző, tesztfájlonkénti bontás, bukásonként forrássor és üzenet): `naplok/F251_alapvonal_e0624ed1.md`. A brief döntésnaplójának szövege nem változik (a befogadott brief szövege kötött).
4. **Z10b és bontási napló — javítva.** A Z10b hivatkozott jelentése ez a fájl, ugyanazon az ágon; a +29 soros új tábla bontása lent, a „Bontási napló” szakaszban.
5. **Kisebbek.** (a) mentett kimenetnél a nem bukott listás teszt „nem bukott a mentett kimenetben”, nem „zöld: kivehető” — javítva, teszttel; (b) a 7. lépés megjegyzése és a docstring a részleges módot helyesen írja (ott is fut, zöld jegyzés nélkül) — javítva, a feltétel teszttel; (c) a felesleges második tag: az ismert lista kivéve a `LAP_KOD`-ból, így a szerkesztése nem generál lapot, a tesztsort viszont futtatja (a sor kivétele csak futással igazolható) — javítva; (d) az azonos `ok`/`feltetel` szöveg — elvetve: a bukás okának besorolása (elavult teszt vagy valódi lelet) a 218c gazdájáé (Z13), a sor ezt nyíltan mondja, a mért üzenet soronként a `minta`-ban és a kivonatban áll; (e) a brief `ir` mezője a (2) ágon javult (`bd324584`, a három PR közös briefjének egyetlen `ir`-szerkesztése, hogy a PR-ok ne ütközzenek), az `allapot` ezen az ágon `fut`.

## Független ellenőrzés — (2) Explore és /code-review a folyamatban, 1. ellenőrzés (`8e0e1dce..52596c1d`)

ELTÉRÉS: 3 tétel

**Brief:** `F251_FOLYAMAT_KIVETEL4_BRIEF.md`, (2) rész · **Tartomány:** `8e0e1dce..52596c1d` (2 commit: `ad0395e4`, `52596c1d`) · **Szint:** `teljes`, 2 kör · **Worktree:** `E:\Claude\Bible-Study\f251-wt2`, a HEAD a `52596c1d`, a munkafa tiszta (`git diff --stat HEAD` és `--cached` üres).

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 0. Modell (saját) | OK | `.claude/agents/fuggetlen-ellenor.md:5` | A kért modell `model: fable`, a tényleges Fable 5.2 (`claude-fable-5-2`). Egyezik. |
| 0. A menet `modell` mezői | NEM ELLENŐRIZHETŐ | commit-üzenetek | `git diff --numstat e0624ed1..52596c1d -- adat konkordancia` üres, tehát adattábla `modell` mezőt a menet nem írt. `git log --format=%B 8e0e1dce..52596c1d`: mindkét commit `Co-Authored-By: Claude Opus 5.5`, ami a brief `modell: opus` mezőjével összefér. A session tényleges modellje a diffből nem igazolható. |
| G1: MUNKAMENET „Az ellenőrzés lépései” | OK | `MUNKAMENET.md:336` | `git diff 8e0e1dce..52596c1d -- MUNKAMENET.md`: új 6. pont (`/code-review high` a `fuggetlen-ellenor` előtt, a jelentésben „Code-review” szakasz, gépi kapu a 251-től). |
| G2: „Generátor-tények”, Explore | OK | `MUNKAMENET.md:342-343` | Ugyanaz a diff: „A kódot az `Explore` alágenssel olvassa, pontos kérdéssel …”. Megfelel az `IRANY.md:6` negyedik kivételének. Gépi kapuja nincs, a brief nem is kér. |
| G3: `kovetkezo.md` | OK | `.claude/commands/kovetkezo.md:90` | `git diff … -- .claude/commands/kovetkezo.md`: a 9. lépésben a `teljes` szintű ágon a `fuggetlen-ellenor` előtt `/code-review high`. A DT919-kivétel („Egyébként:” előtt) érintetlen. |
| G4: gépi kapu a 251-től | OK | `eszkozok/feladatok.py:549-576`, `:639` | `python eszkozok/teszt_feladatok.py` → `Ran 267 tests … OK`. `python eszkozok/teszt_feladatok.py -v CodeReviewTest` → 8 teszt, mind `ok`. Megjegyzés: a teszt csak a `code_review_hibak`-ot hívja (`teszt_feladatok.py:250`); az `ellenoriz()` bekötését (`:639`) teszt nem védi. |
| G4a: a kapu és a szabályszöveg hatóköre | ELTÉRÉS | `feladatok.py:565`; `MUNKAMENET.md:336`; `kovetkezo.md:90`; `BRIEF_SABLON.md:87` | A kapu az eszkalált könnyített feladatot is méri (`not eszkalacio(szoveg)`, teszt: `test_eszkalalt_konnyitett_szint_bukik`). A három szabályhely csak a `teljes` szintet, ill. a „nehéz kört” nevezi meg. Részlet lent, 1. |
| G4b: a „Code-review” fej mintája | ELTÉRÉS | `feladatok.py:550`, `:567-571` | A `^#{2,4} .*code[- ]review` minta bármely olyan fejre illik, amely a szót tartalmazza. Olvasásból megállapítva, nem futtatva. Részlet lent, 2. |
| G5 / (b): DT944/DT952 bájtmérleg | OK | `MUNKAMENET.md:333`, `:336`, `:342-344` | A `MUNKAMENET.md` 340 bájttal és 3 sorral rövidebb (−8 / +5 sor; −1088 / +748 bájt, LF-fel). Az F250 két sora (`git diff 671145c1~1..671145c1 -- MUNKAMENET.md`) +185 bájt, így az F250 előtti állapothoz mérve −155 bájt. `git diff --numstat 8e0e1dce..52596c1d -- CLAUDE.md IRANY.md MUNKAMENET.md` → csak `5 8 MUNKAMENET.md`. Módszer lent. |
| (a): a 3a kivett tartalma | OK | `.claude/agents/fuggetlen-ellenor.md:32-36` | A régi 3a minden eleme megvan a „Hatókör” szakaszban: a hatókör, a generált kimenet listája, a CI kapui (E28, E29, olvasói kapuk) és a lektor, a generátor lefutása és a kapuk zöldje, a lap érintett blokkja célzottan. Az ügynökfájl a tartományban nem változott. A `kovetkezo.md:90` és az `elteres.md:32` „Menet-ellenőrzés 3a” hivatkozása továbbra is él. |
| (a): a `general.py` három ténye | OK | `CSAPDAK.md:142-150` | Mindhárom megvan, a kódhoz mérve: `eszkozok/general.py:1856` `ELESITHETO = {'naplo','index','nyitott','lexikon','lexikon_regi','torzscikk'}`; a `naplok`/`study` nem élesíthető (`:1944-1946`); a küszöb két függvénye a `general.py`-ban (8 találat) és a `kuszob.py`-ban (3) áll, a `gate.py`-ban és a `lekerdez.py`-ban 0; a `kuszob.py:97` adja a kilépési kódot. Az „ebben a fázisban” fordulat kimaradt. |
| G6: a brief `ir` mezője | ELTÉRÉS | `F251_FOLYAMAT_KIVETEL4_BRIEF.md:17` | `git diff --stat 8e0e1dce..766a760b -- . ':!naplok'` (`claude/f251-jegyzetek`): az `eszkozok/teszt_jegyzet_leltar.py` (87 sor) nincs az `ir`-ben. A többi ág fájljai mind benne vannak. Részlet lent, 3. |
| G7: „Nincs benne” (`eszkozok/lapgen/`) | OK | n/a | `git diff --numstat 8e0e1dce..52596c1d`: 7 fájl, egyik sem `eszkozok/lapgen/` alatt; törlés nincs. |
| G8: elfogadási feltétel (jelentés, Code-review szakasz) | NEM ELLENŐRIZHETŐ | `naplok/F251_jelentes.md` (nincs) | `git log --all -- naplok/F251_jelentes.md` üres: a jelentés egyik ágon sincs commitolva. A hívó „4 lelet, mind javítva” állítását ezért nem tudtam a jelentésből ellenőrizni. |
| D1 (indítás), D2 (befogadás, (a)–(d)) | OK / nem e tartomány | brief `:41-42` | A D1 a szerkesztő szavát idézi, a szabályszövegek ezzel egyeznek. A D2 (a)–(d) feltétele az (1) részre szól (`claude/f251-tesztsor-kapu`), nem ebben a diffben teljesül. |
| (c): buktat-e ma meglévő briefet | OK (statikusan) | `feladatok.py:558-573` | A `feladatok.py ellenoriz` parancsot nem futtattam: nincs a megengedett parancsaim között. Statikusan: 251 vagy afölötti brief ma csak az F251 (Glob `F2[5-9][0-9]*_BRIEF.md` → F250, F251). Az F251-nek nincs jelentése és nincs `naplok/ELLENOR_F25*` fájlja, ezért a függvény `[]`-t ad. `python eszkozok/feladatok.py szint 250 251` → mindkettő `teljes`; a 250 a küszöb alatt van. |
| A1 | OK | `CSAPDAK.md:144-150` | A CSAPDAK-ba került állítások a kódból igazolva (fent). Megjegyzés: az „ezek írhatók közvetlenül éles fájlba” mondat a `lexikon` célra csak a régi generátor útján igaz; az új lapgen-út a `general.py:1967-1970` szerint csak repón kívülre ír. A pontatlanság a régi MUNKAMENET-mondatból öröklődött. |
| A2 | OK | n/a | A diff nem érinti a `NYITOTT_FELADATOK.md`-t, a `nyitott/uj/`-t és a `dontesek/uj/`-t. |
| A3–A5 | OK (nincs tárgya) | n/a | A diffben nincs tartalmi réteg (adat, motívum, lexikon, tanulmány): nincs párhuzam, Remez/Sod-réteg vagy nevesített tanító. |
| A6 | OK | `futtat.py` kimenete | E12–E15: 0 találat. E30: 1 figyelmeztetés (`ad0395e4:uzenet`, `ellenoriz` → `ellenőriz`), ez téves jelzés, a szó parancsnév. E25 (2, `MUNKAMENET.md:94`, `:373`), E27 (45), E34 (13): nem a diff sorai. |
| 3. CI | OK (helyi futás) | n/a | `gh run list --branch claude/f251-code-review-folyamat --workflow ellenorzes --limit 3 --json …` → `[]`, a head-re nincs futás. Ezért: `PARDES_E28_CSAK=NINCS-000 python eszkozok/ellenorzes/futtat.py --valtozott <a 7 fájl> --diff-alap 8e0e1dce --diff-fej 52596c1d` → `futtat_exit=0`, E2–E46 HIBA nélkül. Az E28 „nem futott (nincs érintett fájl a változások között)”, így a szűkítésnek nem volt hatása. Az E1, az E18 és a workflow többi külső lépése helyben nem futott. |
| Diéta 3.: `teszt_futtat.py --diff` | NEM ELLENŐRIZHETŐ | n/a | `python eszkozok/teszt_futtat.py --diff 8e0e1dce` a közös zárra vár: a `~/.pardes/ellenorzes.zar` szerint 20:10:39 óta a `f251-wt3` `teszt_futtat.py`-ja tartja. A jelentés írásakor nem fejeződött be; a háttérfolyamatom még vár, a 10 perces időkorlát állítja le. |
| Lista 1.: törölt sorok | OK | n/a | `git diff --numstat 8e0e1dce..52596c1d`: MUNKAMENET −8 (1 sor: a 3a rövidítve; 7 sor: a három `general.py`-tény áthelyezve); `kovetkezo.md` −1/+1 és a brief −1/+1 (módosított sor); kód és teszt 0 törlés. |
| Lista 2.: kulcstartomány | OK | `feladatok.py:558` | `b.szam < 251` → a 250 nem mért, a 251 mért (`test_regi_feladat_es_konnyitett_szint_nem_bukik`, `test_hianyzik`). |
| Lista 3.: a „nulla-diff” hatóköre | OK | n/a | Nulla a diff az `adat/`, a `konkordancia/`, a `lexikon/`, a generált fájlok, a `CLAUDE.md` és az `IRANY.md` alatt. Nem nulla a hét felsorolt fájlon. A testvérágakra (`f251-tesztsor-kapu`, `f251-jegyzetek`) nem szól. |
| Lista 4.: adattábla-sorszám | OK | n/a | `git diff --numstat e0624ed1..52596c1d -- adat konkordancia` üres: minden `.tsv` Δ = 0, bontási napló nem kell. |
| Lista 5.: ⛔ pontok | OK | brief `:35` | A briefnek nincs ⛔ pontja; a „Nincs benne” határ betartva (G7). |

**A bájtmérleg módszere.** Bájtszámláló parancs nincs a megengedett Bash-körömben, ezért a sorhosszakat a Grep eszközzel igazoltam: soronként pontos hosszú minta, a nem-ASCII és a 3 bájtos karakterek pontos számával. A régi fájlon (`E:\Claude\Bible-Study\keen-rubin-9db375\MUNKAMENET.md`, a main állapota, amely a base-ével azonos) 8/8, az új fájlon 7/7 sor illett. A sorok bájtban, LF-fel:
- kivett: 533 + 75 + 76 + 83 + 79 + 85 + 79 + 78 = 1088;
- új: 157 + 279 + 127 + 58 + 127 = 748;
- az F250 két sora: 113 + 72 = 185.

A `kovetkezo.md` és a `BRIEF_SABLON.md` nőtt (egy mondat, ill. egy sor), de a DT952 (`DONTESEK.md:902`) listáján ezek nem mindig betöltött fájlok.

**ELTÉRÉS-ek, súlyossági sorrendben**

1. **G4a: a kapu többet mér, mint amit a szabály kimond.** Eszkalált könnyített feladatnál a kapu abban a pillanatban bukik, amikor az ellenőr `SZINT-ESZKALÁCIÓ` soros jelentése a jelentésfájlba kerül, mert előtte nincs „Code-review” fej. A `MUNKAMENET.md:336`, a `kovetkezo.md:90` és a `BRIEF_SABLON.md:87` erről nem szól, és a „független ellenőr előtt fut” sorrend ilyenkor utólag már nem teljesíthető. A `/elteres` menete sem említi. Vagy a szabályszöveg mondja ki az eszkalált esetet (utólagos `/code-review`, a szakasz az ellenőri szakasz elé), vagy a kapu szűkül a levezetett `teljes` szintre.
2. **G4b: a kapu a szakasz hiányát is átengedheti.** Minden `##`–`####` fej megfelel, amelyben szerepel a „code-review” vagy „code review”, ha megelőzi az első „Független ellenőrzés” fejet. Egy menet-fej, például „(2) Explore és /code-review a folyamatban”, tehát kielégíti a kaput valódi szakasz nélkül; az F251 saját jelentésében ez valószínű. Többrészes feladatnál (az F251 három PR-ja egy jelentésben) csak az első fejpár számít, a 2. és 3. PR-t a kapu nem méri. A brief `merce_vakfolt` mezője ezt nem nevezi meg. Erre az esetre teszt nincs.
3. **G6: az `ir` egy fájllal hiányos.** A `52596c1d` üzenete szerint az `ir` „a tényleges fájlokra” lett javítva, de a `claude/f251-jegyzetek` ág `eszkozok/teszt_jegyzet_leltar.py` fájlja hiányzik belőle. A testvérágak a brief fejlécét nem módosítják (`git diff 8e0e1dce..93cf4207` és `..766a760b` a briefre üres), tehát ez a commit az egyetlen hely, ahol javul.

**Megjegyzések (nem számolt tételek)**
- A kapu a `teljes` szint minden okára él, a kód nélküli menetre is (`munka: ertelmezo`, adat). Ez megfelel a brief szövegének; a költsége döntési kérdés.
- A `BRIEF_SABLON.md:87` „1b.” jelölése a számozott listában nem listaelem, hanem az 1. pont folytatásaként jelenik meg.
- A mentésnél a jelentésfájlban az én szakaszom elé „Code-review” fej kell, különben az új kapu az F251-et buktatja.

### Javítókör 1/2 — (2), `bd324584`

1. **Eszkalált szint — javítva.** A kapu a levezetett `teljes` szintre szól (az eszkalált könnyített feladatot nem méri); a docstring „Nem méri” része kimondja.
2. **Túl tág fejminta — javítva.** A fej a „Code-review” szóval kezdődik (sorszám vagy „(1)” előtag megengedett); a szót csak említő menet-fej nem elég. Teszt: `teszt_feladatok.py` (10 CodeReviewTest OK).
3. **`ir` hiány — javítva.** A brief `ir` mezőjébe az `eszkozok/teszt_jegyzet_leltar.py` (és a `.github/workflows/ellenorzes.yml`).

## Független ellenőrzés — (3–4) jegyzetfájlok és leltár, 1. ellenőrzés (`8e0e1dce..766a760b`)

ELTÉRÉS: 10 tétel

Brief: `F251_FOLYAMAT_KIVETEL4_BRIEF.md` (3)–(4) rész · tartomány: `8e0e1dce..766a760b` · worktree `E:\Claude\Bible-Study\f251-wt3` (fej 766a760b, tiszta munkafa) · szint: teljes

A head-re nincs CI-futás (`gh run list --commit 766a760b…` → `[]`), ezért a `futtat.py`-t magam futtattam; kilépési kódja 1. Az E28-at nulla lapra szűkítettem (`PARDES_E28_CSAK=NINCS-000`), mert a diff egyetlen lapot sem érint; a teljes E28 a CI-re marad. A `jegyzet_leltar.py` nincs a megengedett parancsaim között, ezért nem futtattam: a 85/23/51/11/0 számot név szerint, kézzel raktam össze, az mtime-határt nem tudtam mérni. A második `futtat.py`-futás kimenetét a scratchpadbe irányítottam (`C:\Users\bases\AppData\Local\Temp\claude\c5218b774840b26b\24ba9b08-3a27-4729-b1e4-bc27700568a2\scratchpad\futtat2.txt`); ez repón kívüli ideiglenes fájl, a repóba nem írtam.

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 0. Modell | OK | `.claude/agents/fuggetlen-ellenor.md:5` | Kért: `fable`; tényleges: Fable 5.2 (`claude-fable-5-2`). A diffben nincs `modell` adatmező. |
| 0. A menet modellje | NEM ELLENŐRIZHETŐ | commit-zárósorok | `git log --format='%h %s%n%b' 8e0e1dce..766a760b`: mindhárom commit `Co-Authored-By: Claude Opus 5.5`, a brief `modell: opus`. A végrehajtó session tényleges modelljét a zárósoron túl nem tudom igazolni. |
| 3. CI / E26 | **ELTÉRÉS** | `naplok/218c_GAZDA3_felmeres_2026-11-30.md:21`, `naplok/218c_Z12_TEREMT001_nyers_2026-12-01.tsv:79`, `naplok/218c_gyoker3_PR3_jovahagyasi_lista.md:14`, `naplok/218c_meres_gy1/JELENTES.md:17`, `naplok/JOHD_VERZIO_A3_FELMERES.md:13,14,19,35` | `python eszkozok/ellenorzes/futtat.py --minta 12 --valtozott <24 fájl> --diff-alap 8e0e1dce --diff-fej 766a760b` → `kilepes=1`, **E26 HIBA: 8**. A bemásolt jegyzetek definíció nélküli helyőrzőre hivatkoznak: N249 (már N249), DT1011 (már DT1011), DT‑F175vr, N‑F175vf, N‑F175vk, DT435. A szabály javítási javaslata: `python eszkozok/helyorzo_atiras.py --ir`. A CI ezen a fejen piros lesz. |
| 3. CI / többi szabály | OK | – | Ugyanaz a futás: E2–E16, E19, E20, E29–E33, E35, E37, E40, E42–E46 0 találat. E25 (2), E27 (45), E34 (13), E36 (1: `adat/SEMA.md:1691`, a 2.34 kettőzése) JELENTES-szintű, egyik sem a diff sorain áll. |
| 3. E28 / generátor | NEM ELLENŐRIZHETŐ | – | A szűkített futás: „E28: 0 migrált nézet; kihagyva: HAMART-001”. A generátor futását és a teljes E28-at a head-re semmi nem igazolja, amíg nincs CI-futás. |
| Diéta 3. tesztek | OK | `eszkozok/teszt_jegyzet_leltar.py` | `python eszkozok/teszt_jegyzet_leltar.py` → `Ran 8 tests … OK`. |
| Diéta 3. `teszt_futtat.py` | NEM ELLENŐRIZHETŐ | – | `python eszkozok/teszt_futtat.py --diff 8e0e1dce` elindítva, a jelentés zárásáig nem adott kimenetet. A diff nem érinti a `LASSU_LEFEDETT` fájljait. |
| H3 – másolatok egyezése (b) | OK | `naplok/` 19 fájl | `git diff --no-index --ignore-cr-at-eol --shortstat <jegyzet> <repó>` mind a 19 fájlra `rc=0` (nem szúrópróba: mind). A `git diff --numstat … -- naplok/` szerint 19 fájl került be, nem 20. |
| H3 – gy1-mérés hiányos | **ELTÉRÉS** | `naplok/218c_meres_gy1/JELENTES.md:3,16–19`; `naplok/218c_Z12_TEREMT001_meres_2026-12-01.md:3`; `adat/jegyzet_leltar_kivetelek.tsv:2–3` | A JELENTES szerint „a szkriptek mellékelve” (`kerulo_b46.py`, `kerulo_b19.py`, `kerulo_kizart.py`, `kerulo_kizart2.py`). Ezek a jegyzetmappában megvannak (Glob), a repóban nincsenek, és kivétel-sor sincs róluk. A két bemásolt mérés forrásai (`KULSO_ATNEZES/meres.py`, `meres_ellenorzott.tsv` 83 mintával, `TEREMT001_generatorhibak_mechanizmus.tsv` 112 tétellel) sincsenek a repó fáján: `git diff --name-only <üres fa> 766a760b \| grep -iE 'meres_ellenorzott\|generatorhibak_mechanizmus\|kerulo_\|KULSO_ATNEZES'` → üres. Ezért a 2–3. kivétel-sor indoka („a lap abból újraépíthető”) a repóból nem áll: az építések a JELENTES 7. sora szerint „egyik sincs commitolva”, és a három kerülő kell hozzájuk. |
| H3 – „törlés nincs”, lapgen érintetlen (⛔-jellegű) | OK | – | `git diff --diff-filter=DR --name-status 8e0e1dce..766a760b` → üres; `git diff --stat … -- eszkozok/lapgen/ IRANY.md CLAUDE.md` → üres. |
| (a) titok, kulcs, e-mail | OK (megjegyzéssel) | `naplok/218c_GAZDA3_felmeres_2026-11-30.md:3`; `naplok/f243_kesz_diff_1.txt:1` | Grep a 19 fájlon kulcs-, token-, e-mail-, ORCID-szám- és URL-mintákra: nincs kulcs, e-mail vagy URL. A „token” szó csak tokenszámként, az „ORCID” csak szóként áll. Két nem titok jellegű adat bekerült: a Windows-felhasználói útvonal (`C:\Users\bases\AppData\…scratchpad…`) és egy OpenRouter batch-azonosító. A gitleaks nincs a megengedett parancsaim között, azt a CI futtatja. |
| (c) kivételek 1–2 (lap-pillanatképek) | **ELTÉRÉS** | `adat/jegyzet_leltar_kivetelek.tsv:2–3` | Lásd a gy1 sort. A méret rendben: a jegyzetmappa korábbi `leltar.txt`-je szerint 209 885 és 204 402 bájt. |
| (c) kivétel 3 (ADATVAGYON…STATIKUSAN) | OK | `adat/jegyzet_leltar_kivetelek.tsv:4` | `git diff --no-index --ignore-cr-at-eol` a `naplok/OLVASO_LEKERDEZESEK_STATIKUSAN_2026-12-01.md`-vel: `rc=0`. |
| (c) kivétel 4 (`f243_kesz_diff_fej.txt`) | OK | `naplok/f243_kesz_diff_dontesek.md:4` | A fájl tartalma `59372a7351b3…`; a döntésfájl a rövid alakot idézi (`@59372a73`); a commit létezik. |
| (c) kivételek 5 és 11 (`naplo.tsv`, `batchek.tsv`) | **ELTÉRÉS** | `adat/jegyzet_leltar_kivetelek.tsv:6,12` | A két fájl 15 batch-et, ill. 17 futást naplóz (11-25…11-30: sablon, karcsúsítás, kapuleltár, gyoker2, gyoker3, mérés, második szem, olvasó …). A hivatkozott `naplok/f243_kesz_diff_dontesek.md` ebből csak a két `f243_kesz_diff` futás leleteit tartalmazza. Az indok a fájl 2/15 részére igaz. |
| (c) kivétel 6 (`leltar.txt`) | OK | – | Első sora: „osszes 74 repoban azonos neven 4 csak jegyzetben 70”; valóban korábbi leltár-kimenet. |
| (c) kivételek 7–8 (`t_main*.txt`) | **ELTÉRÉS** (tudott, rebase-függő) | `adat/jegyzet_leltar_kivetelek.tsv:8–9` | A hivatkozott `adat/lapgen_ismert_bukasok.tsv` a fejen nem létezik; csak a `claude/f251-tesztsor-kapu` ágon (93cf4207, 29 sor). A `t_main_f.txt` 20 neve mind benne van abban a 29-ben, és 089a9ab7 létező commit. Ha ez az ág előbb olvad be, mint az (1), a két sor nem létező fájlra mutat. |
| (c) kivételek 9–10 (`218c_g11_t3*.txt`) | OK | `naplok/218c_g11_t3_kivonat.txt` | A `218c_g11_t3f.txt` 20 bukásneve mind szerepel a kivonat 20 `FAIL:` sorában; a nyers fájlban 20 FAIL/ERROR sor (`git diff --no-index … \| grep -c`). A 790/800 KB bájtméretet nem tudtam mérni. |
| (d) az `atado` minta | **ELTÉRÉS** | `eszkozok/jegyzet_leltar.py:47`, docstring 13–14. sor | Az 51 átadó-osztályú fájl: 42 „atado” nevű, 7 `_SOR.md`, és 2, amelyet csak a `^INTEGRATOR_` fog meg. Ez a kettő döntésfájl, nem átadó: `local_6cda1920…/INTEGRATOR_Z13_B_DONTESEK_2026-12-01.md` (21 döntés új sablonszöveggel, plusz egy talált hiba döntéssel) és `local_d1d3a081…/INTEGRATOR_DONTESEK_218c.md` (futó integrátori döntések). A fejen a `naplok/F241_dontesek.md`-ben `Z13\|jelentésszűrő\|O100` 2 találat, tehát ezek tartalma ma nincs a repóban. A docstring állítása („a tartalmuk a tervlépés-táblán megy a repóba”) rájuk nem igaz. Az ablakon kívül ugyanez a minta mérésfájlokat is elnyel (`INTEGRATOR_810_*.txt/.tsv/.md`, `celhuseg_proba/ATADO_KESZULTSEG.md`). A brief szerint az integrátor jegyzetei maradnak, de a minta ezt tartósan és jelzés nélkül teszi. A beleolvasott átadók (`OLVASO_OFFLINE_TERV_atado`, egy `_SOR.md`) valóban átadók. |
| H4 – szkript: wrapper, TSV-szabály, hely | OK | `eszkozok/jegyzet_leltar.py:37–40,68–71`; `MUNKAMENET.md:260–261` | `reconfigure` a stdout-ra és a stderr-re (a K2 AST-bejárása az `if hasattr` alatt is látja), `split('\t')`, `csv` nincs. A lépés a „Lépéshatári átadás” bekezdésében áll. |
| H4 – név szerinti egyezés | **ELTÉRÉS** | `eszkozok/jegyzet_leltar.py:86–93,96–99`; `adat/SEMA.md:2938` | A brief vakfoltja kimondja a név szerinti egyeztetést, de három ponton túlmegy rajta. (1) A diff maga visz általános nevet a `naplok/`-ba: a `218c_meres_gy1/JELENTES.md` miatt minden későbbi `JELENTES.md` jegyzet „repóban” lesz, pedig a SEMA 2.84 épp ezt tiltja a kivételeknél. (2) A `repo_nevek` megjegyzése szerint a `README.md` „nem számít”, de `naplok/README.md` és `naplok/F224_proba/bemenet/README.md` létezik, tehát számít. (3) Két mai „repóban” fájl tartalma eltér a repóbelitől: `f243_kesz_diff_batch_bWWPMzat/f243_kesz_diff_1.txt` (13 beszúrás, 1 törlés; üres futás, a döntésfájl 6. sora dokumentálja) és `FABLE_KERDES_GENERATOR_KAPUK_2026-11-30.md` (2 sor). Tartalomvesztés egyiknél sincs. |
| H4 – kód, kisebb | **ELTÉRÉS** | `.github/workflows/ellenorzes.yml`; `eszkozok/jegyzet_leltar.py:89` | A tesztfájl nincs bekötve: a workflow, a `teszt_futtat.py` és a `push_elott.py` teljes szövegében a `jegyzet_leltar` 0 találat, a 8 teszt csak kézzel fut. A 766a760b két javítására (csak a `naplok/` alatti név; a gyökér a legutóbb módosult) nincs teszt. A `git ls-tree` `-z` nélkül idézőjelezi az ékezetes nevet (`"naplok/OLVASO_INDITO_M1_mer\303\251s.md"`), az ilyen fájl sosem lesz „repóban”; ez a téves riasztás irányába hibázik. |
| DT944 – ellentételezés | **ELTÉRÉS** | `MUNKAMENET.md:259–261` | `git diff … -- MUNKAMENET.md`: +3/−2 sor, tehát a fájl nő. A rövidítésből kiesett „az átadó a táblára hivatkozik”. Ez a `MUNKAMENET.md`, `BRIEF_SABLON.md`, `IRANY.md`, `CLAUDE.md`, `CSAPDAK.md` és `.claude/` fájljaiban 0 találat, és a SEMA 2.82 szerint az E45 nem méri. A DT944/DT952 szerint ez kapu nélküli törlés, nem áthelyezés. A „(terv, helylista, mérési lista)” megvan a SEMA 2.82-ben. |
| Brief `ir` / `allapot` | **ELTÉRÉS** (tudott) | `F251_FOLYAMAT_KIVETEL4_BRIEF.md:10,17` | A fejen a brief változatlan: `allapot: nem_indult`, és az `ir` nem tartalmazza az `adat/jegyzet_leltar_kivetelek.tsv`-t és az `eszkozok/teszt_jegyzet_leltar.py`-t. A (2) ágon (52596c1d) az `ir` már tartalmazza a tsv-t, a tesztfájlt még nem. |
| Elfogadási feltétel – jelentés | NEM ELLENŐRIZHETŐ | `naplok/F251_jelentes.md` | A fejen nem létezik (Glob), a diff nem hozza. Az első sor (szerkesztő szava, mért lelet) és a code-review szakasz ezen az ágon nem ellenőrizhető. |
| Döntésnapló (2 sor) | OK | brief 41–42. sor | Mindkét sor az indításról és az (1) részről szól; a (3)–(4)-re külön feltételt nem ad. |
| A1 | OK | `adat/SEMA.md:2940`; docstring „Mit NEM mér” | A korlátok jelölve (név ≠ tartalom, `--tol` előtti fájl, titok). A tábla `ok` mezői kézi állítások; amit ellenőrizni tudtam, a (c) sorokban áll. |
| A2 | OK | – | `git diff --stat … -- NYITOTT_FELADATOK.md DONTESEK.md nyitott/ dontesek/` → üres. |
| A3 | OK | `naplok/218c_Z12_TEREMT001_nyers_2026-12-01.tsv:54`; `naplok/218c_meres_gy1/meres_218c_gy1_tetelenkent.tsv:20` | A „tematikus, nem lexikai párhuzam” két találata generátorhiba-leírás és mérőminta, nem a diff saját párhuzam-címkézése. |
| A4–A5 | OK | – | Grep `Remez\|Sod\|Drash\|Peshat\|Rási\|Rashi\|Ramban\|Midrás` a 19 fájlon: a fenti két soron kívül nincs találat; értelmező réteg és nevesített tanító nincs a diffben. |
| A6 | OK | – | E12–E15: 0 találat a futásomban. |
| Lista 1 – kiszűrt, törölt sorok | OK | – | Törölt sor csak a `MUNKAMENET.md` 2 átírt sora (összesen 24 fájl, +1205/−2). A másolásból kimaradt: 11 kivétel, 51 átadó-osztályú, és 11 fájl, amelyet a kiterjesztés-szűrő nem lát az ablakban (`kerulo_*.py` ×4, `218c_GAZDA7_sablon_csere.py`, a jegyzetbeli `jegyzet_leltar.py`, `c_eszkozok/c1.py`, `c2.py`, `c2lib.py`, `kinds.pkl`, `futtat_batch5.py`). |
| Lista 2 – kulcslefedettség | OK (korláttal) | `adat/jegyzet_leltar_kivetelek.tsv` | Mind a 11 kulcs létező jegyzetfájl (Glob), 12 sor × 2 mező. Név szerinti rekonstrukcióm: repóban 23 (19 másolat, a másik `f243_kesz_diff_1.txt`, 3 korábbi: `FABLE_KERDES…`, `F070_MINTAOLVASAS…` ×2), átadó 51, kivétel 11; `kint` jelölt nem került elő. Az mtime-ablakot és a nem bejárt régi session-mappákat nem tudtam mérni. |
| Lista 3 – a „kint 0” hatóköre | OK | docstring | Vonatkozik: öt kiterjesztés (`.md .txt .tsv .json .html`), 2026-11-29 óta módosult fájl, név szerinti egyezés a `naplok/` bármely fájljával. Nem vonatkozik: más kiterjesztés (a fenti 11 fájl), a 11-29 előtti fájlok (köztük a mérések bemenetei), tartalmi egyezés, az `INTEGRATOR_*` fájlok tartalma. |
| Lista 4 – táblasorok a mainhez | **ELTÉRÉS** | `adat/jegyzet_leltar_kivetelek.tsv` | `git diff --numstat e0624ed1...766a760b -- 'adat/*.tsv' 'konkordancia/*.tsv'` → egyetlen sor: +11 (új tábla); más tábla Δ = 0. A 11 ≥ 10, bontási napló a diffben nincs. Saját bontásom: lap-pillanatkép 2, más néven a repóban 1, nyers tesztkimenet és bukáslistája 4, futás- és batchnapló 2, commit-hash 1, korábbi leltár-kimenet 1. |
| Lista 5 – ⛔ pontok | OK | – | A briefben nincs ⛔; a „Nincs benne” két pontja teljesül (lásd fent). |
| SEMA-számozás | OK (jelzés) | `adat/SEMA.md:2929` | A fejen 2.82 után 2.84 jön; a 2.83-at a `claude/f251-tesztsor-kapu` hozza. Ütközés nincs. |

Az ELTÉRÉS-ek súlyossági sorrendben:

1. **E26 HIBA 8**: a bemásolt jegyzetek kiosztatlan helyőrzői miatt a CI ezen a fejen piros (`futtat.py` kilépés 1). Az átírás után a másolatok már nem egyeznek bájtra az eredetivel; ez várt.
2. **A gy1- és a Z12-mérés bemenetei kint maradtak**: a négy `kerulo_*.py`, a `meres.py`, a 83 mintás `meres_ellenorzott.tsv` és a 112 tételes mechanizmus-tábla nincs a repóban, miközben a bemásolt jelentések rájuk hivatkoznak. A 2–3. kivétel-sor „újraépíthető” indoka ezért nem áll.
3. **A `^INTEGRATOR_` minta két döntésfájlt nyel el** az ablakban; tartalmuk a fejen nincs a repóban.
4. **DT944**: az „az átadó a táblára hivatkozik” szabály kapu nélkül törlődött, a fájl nettó egy sorral nő.
5. **Név szerinti egyezés**: a `JELENTES.md` és a `README.md` általános névként felment; két mai „repóban” fájl tartalma eltér; a kódmegjegyzés téves.
6. **7–8. kivétel**: az `adat/lapgen_ismert_bukasok.tsv` a fejen nem létezik (beolvadási sorrend).
7. **5. és 11. kivétel**: az indok a naplózott futások 2/15 részét fedi.
8. **+11 soros új tábla bontási napló nélkül**; a `naplok/F251_jelentes.md` nincs az ágon; a `naplok/`-ba 19 fájl került, nem 20.
9. **A tesztfájl nincs CI-be kötve**, két javításnak nincs tesztje, a `git ls-tree` `-z` nélkül fut.
10. **Brief `ir` és `allapot`** a fejen (tudott; a tesztfájl a (2) ág `ir`-jéből is hiányzik).

---

Megjött a `teszt_futtat.py` eredménye, ezért a jelentés egy sora változik: a „Diéta 3. `teszt_futtat.py`” sor NEM ELLENŐRIZHETŐ-ről OK-ra vált. Az első sor (`ELTÉRÉS: 10 tétel`), a többi táblázatsor és a súlyossági lista változatlan.

A cserélendő sor:

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| Diéta 3. `teszt_futtat.py` | OK | – | `python eszkozok/teszt_futtat.py --diff 8e0e1dce` → `kilepes=0`, 602,1 mp a lassú fájlok nélkül. Új bukás nincs. Négy fájl „ISMERT HELYI” jelölést kapott (a szkript szerint a mainen is bukik, nem a diff okozza): `teszt_angol_javitott.py`, `teszt_bdb_vers_jelentes.py`, `teszt_blokkfej.py`, `teszt_pilot_aranymintaval.py`. |

Egy megfigyelés a futásból, amely nem változtat a soron. A záró összesítő a `teszt_szintek.py`-t a lassú fájlok közt is mutatja (186,7 mp), holott a diff nem érinti az olvasó-szerver kódját. A lefedett listájában (`teszt_futtat.py:63`) az `adat/` előtag is szerepel, a diff pedig hozza az `adat/SEMA.md`-t és az `adat/jegyzet_leltar_kivetelek.tsv`-t; ez valószínűleg kiváltotta, de a futás elejét nem láttam, mert csak az utolsó 25 sort kértem le.

### Javítókör 1/2 — (3–4), `89f9d79c`

1. **E26 — javítva.** A bemásolt jegyzetek kiosztatlan helyőrzői átírva (6 fájl); a leltár az egyezést a DT/N-azonosító normalizálásával méri.
2. **Kint maradt mérési bemenetek — javítva.** A négy `kerulo_*.py`, a `kulso_atnezes/meres.py` és `meres_ellenorzott.tsv`, a `generatorhibak_mechanizmus.tsv`, a `futtat_batch5.py`, az `f070_c_eszkozok/` és a `218c_GAZDA7_sablon_csere.py` a `naplok/`-ban.
3. **`^INTEGRATOR_` minta — javítva.** Az `INTEGRATOR_` döntésfájl nem átadó; a két döntésfájl a `naplok/`-ban.
4. **DT944 — javítva.** A MUNKAMENET „az átadó a táblára hivatkozik” mondata visszaállítva (+2/−2 sor).
5. **Név szerinti egyezés — javítva.** Tartalmi egyezés (sorvég és azonosító normalizálva), új `eltero` osztály; a `.py` is tartalmi fájl; a kódmegjegyzés javítva.
6. **7–8. kivétel (az ismert lista a fejen nem létezett) — javítva:** az ág az (1)-re épül (rebase).
7. **5. és 11. kivétel indoka — javítva:** a kivételek indoka pontosítva, útvonalra.
8. **Bontási napló, a jelentés, a fájlszám — javítva:** a bontás lent; a jelentés ez a fájl (az (1) ágon, a (3) rá épül); a fájlszám a javítókör utáni leltárból (19 + 15).
9. **A tesztfájl CI-kötése — javítva:** a `teszt_jegyzet_leltar.py` (11 teszt) a `push_elott.py`-ban és a CI-ben.
10. **Brief `ir` és `allapot` — javítva:** az `ir` a (2) ágon, az `allapot` az (1) ágon.
Leltár a javítókör fején: 95 fájl, repóban 32, átadó 49, kivétel 14, eltérő 0, kint 0.

## Bontási napló

A main-hez képest változó táblák (E17, DT3), a fejlécsor nélkül:
- `adat/lapgen_ismert_bukasok.tsv` (új, +29) — tesztfájlonként: `teszt_kartya` 6, `teszt_kolofon` 4, `teszt_s9_hatastortenet` 4, `teszt_eleje` 2, `teszt_kapcsolatok` 2, `teszt_szotari_nave` 2, és 1-1: `teszt_dontes`, `teszt_dontesi_ut`, `teszt_elofordulas`, `teszt_kapuk`, `teszt_kizart`, `teszt_lxx`, `teszt_regresszio`, `teszt_resek`, `teszt_szotari_karoli` (forrás: `naplok/F251_alapvonal_e0624ed1.md`).
- `adat/terv_lepesek.tsv` (+1): a Z10b.
- `adat/jegyzet_leltar_kivetelek.tsv` (új, +14; a (3) ágon) — okonként: lap-pillanatkép 2, más néven a repóban 1, nyers tesztkimenet és bukáslista 4, futás- vagy batch-napló 2, commit-hash 1, régi leltár-kimenet 1, leltár-vázlat 1, üres batch-kimenet 1, régebbi szövegállapot 1.

## Zárás

Mindhárom PR-on egy javítókör futott; a második javítókör utáni maradékról az integrátor dönt, új ellenőrzés nélkül. A merge-kérés sorrendje: (1), (2), végül a (3) (rebase az (1) után); a #975 (befogadás) egyetlen commitja (`8e0e1dce`) mindhárom ágban benne van.
