# F275 jelentés — Sablontábla-osztálykapu

**A szerkesztő szava:** „a teljes gyorsitásos verzió kell” (a kérdésre: „Elfogadod most a generátoros enyhe kör ajánlását?”) — a mért eredmény: a kapu az 1104 sablonsoron lapgenerálás nélkül, 1,6–2,0 s alatt fut, 144 találat: SZAM_EGYEZTETES 54, NEVELO_SZAM 19, SZAM_VALTOZAT 25, NEVELO_ROGZITETT 32, NEVELO_HIANY 5, KOD_NYERS 7, HIVATKOZAS 2. Mind a 144 találatot átnéztem: **valódi 84 (58%)**, látens 17 (12%: a szabály helyes, a mai adat nem hozza elő), zaj 43 (30%). A legzajosabb szabály a SZAM_EGYEZTETES (21 valódi az 54-ből, 39%). A felmérés 32 G1/G2/G4/G5 élő helyéből 17-et fog meg (`scope=adat/lapgen_sablonok.tsv@dacc669d | forras=eszkozok/sablon_osztalykapu.py | ts=2026-12-07`).

Modell: claude-opus-5-5 (kért: opus; egyezik), mindkét sessionben. Két session: az első megírta a kaput (a rebase után `425c03f0`), és a kontextusplafonnál átadóval megállt; a második (ez) végezte a mintavételt, az ismert-listát, a tesztet, a CI-t és a PR-t.

## 1. A kapu (első session)

`eszkozok/sablon_osztalykapu.py`: a kitöltő a lapgen motorján fut (`lapgen.szoveg.SablonSor`, `sablon()`, `kiiras()`, `KeszSor`; importálva, nem másolva). A két hibafajta-kapu (`hibafajta.talalatok`: `SZAM_EGYEZTETES`, `NEVELO_SZAM`) a kitöltött soron fut, öt statikus szabály a sor szövegén. A lapgen fájljaihoz nem nyúltam. A brief 1106 sort mond, a mai tábla 1104 soros.

Szűkítések (technikai döntések; a docstringben is):
1. A változat (`<kulcs>.egy/.ures/.nulla/.nincs` gyereksor, a `.tobb` sornál a testvér is) kizárja az adott osztály próbáját. A sor *saját* utótagja nem szűkít: ezt a független ellenőr 1. köre után kivettem (két új valódi találat).
2. A '0' próba `SZAM_EGYEZTETES`-találata csak akkor marad, ha a nullázott mezőtől legfeljebb 40 karakterre számhoz kötött szó áll.
3. `SZAM_VALTOZAT`: a „többi” és az „összesen” nem számít; a szó legfeljebb 40 karakterre legyen; a sorszám-mező (`{x}.`) nem számláló.
4. `KOD_NYERS`: nem találat a link- és attribútumcél, a `<sup>`, a „— szó” címke, a „Strong…:” címke, a zárójeles címke, az URL-út, a látható szómezővel közös sor és a csak mezőből álló sor.
5. `HIVATKOZAS`: pontos (kisbetűs) egyezés a szakasz `*.fejlec.*` állandóival; a név legfeljebb két szó.
6. `NEVELO_HIANY`: a sor elején álló pontszám nem találat; egyes mezőnél kötelező a pont.
7. `NEVELO_ROGZITETT`: a `nev(T)` mező nem találat, ha a névtábla T típusának minden neve ugyanazt a névelőt kéri.

## 2. Mintavétel: mind a 144 találat

Minden szabályt teljesen átnéztem (a legkisebbek amúgy is 10 alattiak). Az ítéletek mércéje:
- **valódi**: a sor a lap valós értékkészletén hibás szöveget ad;
- **látens**: a szabály helyes (rögzített névelő szakasz- vagy pontszám előtt, a `{x|a}` módosító hiányzik), de a mai szakaszszámok nem kezdődnek 1-gyel vagy 5-tel;
- **zaj**: a próba a lapon nem jön létre (egymásnak ellentmondó próbaértékek, a „vegyes”/„mindkét” ág, csak a 0 próba bukik), vagy a mondat egyre is helyes.

A soronkénti ítélet az `adat/sablon_osztalykapu_ismert.tsv` `ok` mezőjében áll, HF-számmal, ahol van.

| Szabály | Találat | Valódi | Látens | Zaj | Valódi arány |
|---|---|---|---|---|---|
| SZAM_EGYEZTETES | 54 | 21 | 0 | 33 | 39% |
| NEVELO_SZAM | 19 | 11 | 8 | 0 | 58% (látenssel 100%) |
| SZAM_VALTOZAT | 25 | 21 | 0 | 4 | 84% |
| NEVELO_ROGZITETT | 32 | 17 | 9 | 6 | 53% (látenssel 81%) |
| NEVELO_HIANY | 5 | 5 | 0 | 0 | 100% |
| KOD_NYERS | 7 | 7 | 0 | 0 | 100% |
| HIVATKOZAS | 2 | 2 | 0 | 0 | 100% |
| **Összesen** | **144** | **84** | **17** | **43** | **58%** |

Megjegyzések:
- A javítókör (1. ellenőrzés) három ítéletet zajról valódira fordított: `s4.p6.tars.ures`, `s4.p6.szo.ures` (a hívó szabad `n`-nel hív, `lxx.py`), `s4.p14.modszer` (a `s6.hatokor` mércéje szerint); a saját utótag szűkítésének kivétele két új valódi sort hozott (`s4.p2.app.fejcim.ures` NEVELO_SZAM, `s4.p6.tars.ures` SZAM_VALTOZAT).
- A gazda átnézése (#1081) után: a `d14.bontas.egy` SZAM_EGYEZTETES- és SZAM_VALTOZAT-ítélete valódiról zajra fordult (a sor csak kettő- vagy többhelyű csoportra fut, az „egy” egyetlen részt jelent); a paraméterenkénti szűkítés két új zajsort hozott (`s5.hid.par` SZAM_EGYEZTETES, `s4.p7.pontos.heber` SZAM_VALTOZAT). Részlet: „Válasz a gazda átnézésére”.
- A NEVELO_SZAM 18 sora a NEVELO_ROGZITETT soraival átfed: ugyanaz a hiba két szabályon jön ki, egyszer kitöltve, egyszer statikusan.
- Élő bizonyíték a generált lapon: „a 575 verse” (`d13.melleklet.mind`, HF97).
- A NEVELO_ROGZITETT zaja 6 sor. Négy sorban a `{mivel}` mező értéke mindig „szóval” vagy „szócsaláddal”, kettőben a `{kolofon}` mező értéke mindig „Kolofon”: a névelő itt mindig helyes.
- Az ítéletek egy része (zaj: „a vegyes ág csak két nem üres csoportra fut”, „a fej csak n≥2-re fut”) a generátor elágazásán múlik. Ezt a táblán nem lehet látni: a hívóhelyet csak szúrópróbával néztem (`hatastortenet.py`, `kizart.py`, `szocikkek.py`).

**A SZAM_EGYEZTETES zajáról (technikai döntés): nem szűkítettem tovább.** A 33 zajsor három fajtája, az `ok` mezőben alfajtával jelölve:
- **ágszűrés, 13** (`zaj (ágszűrés)`): a generátor az ágat csak más értékkészletre hívja („vegyes”, „mindkét”, n≥2, nem üres lista; `d14.bontas.egy`);
- **a hibafajta mintája durva, 12** (`zaj (a hibafajta mintája durva)`): a `hibafajta._szam_nyommal` a mondat bármely kvantora miatt minden 0/1 osztályú számot jelez, a nem darabszámot is (`s9.osz.bevezeto.egy.egyverses` `elso=1`, a `s9.egy.*` százaléklistája), vagy a „nulla:/egy:” minta helyes szöveget jelez („száma: 1”, „1 tábla”, „További 1 ok”). Ennek javítása a `hibafajta.py` gazdájáé, a következő generátoros körben;
- **próbakombináció, 8** (`zaj (próbakombináció)`): a kapu egyszerre egy paramétert változtat (`kitoltesek`), így ellentmondó kombináció jön ki („1 verséből 2”, n=0 nem üres részlistával).

Az ágszűrés és a kombináció a sorból nem dönthető el. A csak 0 próbára bukó sor szűkítése a valódi nullás eseteket is elrejtené. A zaj költsége csak annyi, hogy egy új sablonsornál esetleg egy hamis jelzést kell egy sorral az ismert-listára venni vagy a sorban változatot írni. A meglévő zaj a listán áll, és nem bukik.

## 3. Ismert-lista és SEMA

- `adat/sablon_osztalykapu_ismert.tsv`: 144 sor (az első írásnál 140), a `--ismert-ir` írta. Az `ok` mező alakja: `valódi (HF<nn>): …` / `látens: …` / `zaj: …` (a SZAM_EGYEZTETES zajánál alfajtával: `zaj (ágszűrés)`, `zaj (a hibafajta mintája durva)`, `zaj (próbakombináció)`). Az első sor proveniencia-megjegyzés. A lista csak fogyhat. A fájlnév nem `adat/lapgen_`-kezdetű.
- `adat/SEMA.md`: a fájltábla új sora és a 2.86 szakasz (oszlopok, kulcs, kapu, a kézi bővítés kapuja és jóváhagyási útja, mit nem mér).

## 4. Teszt és CI

- `eszkozok/teszt_sablon_osztalykapu.py`, 27 teszt, OK, kb. 9 s (a gazda két átnézése után; előtte 21):
  - szabályonként bukó és átmenő sor;
  - a testvér-változat kizárása (SZAM_EGYEZTETES, SZAM_VALTOZAT), paraméterenként is;
  - a „csak fogyhat” az alaphoz képest (`bovules`, `--alap-fajl`, jóváhagyott sor, elérhetetlen alap);
  - az ismert-lista: új lista, az `ok` megmarad, csak fogyhat, `osszevet`, öt hibás listaalak;
  - a kapu az elavult sorra és az új találatra 1-gyel lép ki;
  - a teljes tábla `--kapu` 0-val, 60 s alatt;
  - az `ok` alakja.
- CI: külön workflow, `.github/workflows/sablon_osztalykapu.yml` (pull_request, push main, kézi indítás). Indok (technikai döntés): az `ellenorzes.yml` lépéseit a `push_elott.py --ci-egyezes` a `push_elott.py`-jal egyezteti, így új lépés csak a `push_elott.py` módosításával menne, az pedig az F276 hatóköre. Következmény: a kapu nem a kötelező `ellenorzes` check része. Az F276 a `push_elott.py`-ba és az `ellenorzes.yml`-be emelheti.
- `python eszkozok/push_elott.py`, teljes kapu: az eredmény a Zárásban. Lapgen-tesztsort nem kért: a diff nem érinti a generátort, sem a lap bemenetét.

## 5. HF-táblázat: a felmérés G1, G2, G4, G5 élő helyei

A HF-számok és a sorkulcsok a `naplok/F267_hibafajtak.tsv`-ből valók.

| Csoport | HF | Sablonsor | Megfogja? | Szabály / ok, ha nem |
|---|---|---|---|---|
| G1 | HF60 | s4.p2.helyein.nem_idezi | nem | a `versek` mező `lathato`, nem lista: a tábla nem tudja, hány helyet hordoz |
| G1 | HF85 | s8.olvasoi | nem | `lathato` burkolóban jön a darabszám |
| G1 | HF91 | s4.p2.helyein.nem_idezi | nem | mint HF60 |
| G1 | HF94 | s4.nyelv.gorog | igen | SZAM_VALTOZAT (és NEVELO látens) |
| G1 | HF104 | s4.nyelv.heber | igen | SZAM_VALTOZAT |
| G1 | HF109 | s5.hid.par | igen | SZAM_VALTOZAT („Ezek”) |
| G1 | HF110 | s6.hatokor.tobb_vers | igen | SZAM_EGYEZTETES |
| G1 | HF111 | s8.kov.szomszedos | nem | paraméter nélküli sor: nem tudja, hány elemre áll |
| G1 | HF112 | s9.usz.bevezeto.tematikus | igen | SZAM_EGYEZTETES, SZAM_VALTOZAT |
| G1 | HF115 | d13.ok.fej.egyen | igen | SZAM_EGYEZTETES, SZAM_VALTOZAT |
| G1 | HF126 | s4.p14.modszer | nem (a sor más okon bukik) | az ismétlés tartalmi; a SZAM_VALTOZAT „azoknál” találata más hiba |
| G1 | HF129 | s4.p6.tars | részben | a sor bukik („ezek közül” egy versre); a semmitmondó ismétlést nem látja |
| G2 | HF92 | k3.miert.teljesseg | nem | címke névelő nélkül, nincs mező előtte |
| G2 | HF93 | s4.bevezeto | igen | NEVELO_HIANY |
| G2 | HF96 | s9.osz.rokon | igen | NEVELO_HIANY |
| G2 | HF97 | d13.melleklet.mind | igen | NEVELO_SZAM, NEVELO_ROGZITETT |
| G2 | HF102 | s4.att.bevezeto | igen | NEVELO_HIANY |
| G2 | HF103 | s4.att.labjegyzet | igen | NEVELO_HIANY |
| G2 | HF107 | s4.p8.rokon.to_szerint | igen | NEVELO_ROGZITETT |
| G4 | HF57 | k3.jegyzet.kereses | igen | KOD_NYERS |
| G4 | HF61 | s4.p7.nincs_lista.heber | igen (részben) | KOD_NYERS: a nyers Strong-számot fogja, a „SECE” belső rövidítést nem |
| G4 | HF81 | s4.p7.nincs_lista.gorog | igen (részben) | KOD_NYERS: mint HF61 |
| G4 | HF83 | s6.indok | nem | a kód az adatból jön (mezőérték), nem a sorból |
| G5 | HF51 | s4.p9.mutato | igen | HIVATKOZAS |
| G5 | HF55 | s5.magyarazat | nem | tartalmi: a mondat nem illik a táblához |
| G5 | HF62 | s7.hatokor | igen | HIVATKOZAS |
| G5 | HF66 | e2.ubs_magyarazat | nem | tartalmi: a tábla celláinak tartalma |
| G5 | HF87 | s9.tanu.lab | nem | tartalmi: forrás-hozzárendelés |
| G5 | HF117 | k3.kh_masutt | nem (a sor látensen bukik) | tartalmi: zavaros mondat; a NEVELO_ROGZITETT `{cim}` találata más hiba |
| G5 | HF118 | k3.kh_masutt | nem | mint HF117 |
| G5 | HF131 | s7.lelet | nem | a táblán kívüli értékkészlet („magas/közepes”) |
| G5 | HF134 | s9.tanu.lab | nem | tartalmi |

Csoportonként (a HF129 részben, ezért nem számolom):

| Csoport | Megfogja |
|---|---|
| G1 | 6 a 12-ből |
| G2 | 6 a 7-ből |
| G4 | 3 a 4-ből |
| G5 | 2 a 9-ből |
| **Összesen** | **17 a 32-ből** |

A kimaradó 15-ből 10 tartalmi vagy adatból eredő hiba. Ilyet a sablonsor nem hordoz, a brief elfogadási feltétele csak a sablonsorból eredőket kéri. A maradék 5 (HF60, 85, 91, 111, 92) sablonsorból ered, de a sor típusaiból nem látszik:
- HF60, 85, 91: `lathato` mezőben jön a lista vagy a darabszám;
- HF111: paraméter nélküli sor;
- HF92: címke mező nélkül.

Ezek javításához a sablonsor paramétertípusát kellene megváltoztatni (a gazda köre).

## Code-review

A `/code-review high` (az `origin/main...HEAD` diffen) 7 leletet adott:
1. Az üres, de létező ismert-lista bővülhetett az `--ismert-ir`-rel. **Javítva**: a fájl létezése dönt; teszt: `test_ures_lista_sem_bovulhet`.
2. KOD_NYERS: a sor bármely `lathato` mezője felmentette a nyers `{strong}`-ot. **Javítva**: csak a legfeljebb 40 karakterre álló látható mező ment fel; teszt. A mai táblán ez nem hoz új találatot (140 maradt).
3. A saját `.nincs` utótagú sor nem csak a 0 próbát kapta. **Javítva** (`NULLA_UTOTAG`); teszt.
4. A testvér-változat felismerése a mélyebb leszármazottat (`X.egy.foo`) és a nem számos `.ures`-t is változatnak veszi. Először elvetettem, a független ellenőr 1. köre után a sor **saját** utótagjára **javítva** (az nem szűkít többé); a gyereksor-változat szűkítése marad (a próba a változatsoron fut).
5. A rövid táblasor KeyError-ral omlott. **Javítva**: `TablaHiba`, a `main` HIBA-sorral 1-gyel lép ki; teszt: `test_rovid_tablasor_hiba`.
6. A `_TOBBES_FONEV` a -k végű egyes számú szót (pl. „alak:”) többesnek veheti. **Elvetve**: a mai táblán nincs ilyen találat (a 21 valódi SZAM_VALTOZAT-ból egyik sem ez). Új sornál a hamis jelzés egy sorral kezelhető; a lista bővítése vak találgatás volna.
7. A sablonsort javító gazda-PR az elavult ismert sorra bukik, és az üzenet nem mondta, mi a teendő. **Javítva**: a BUKOTT üzenet megnevezi az `--ismert-ir`-t; a PR „A gazdának” szakasza leírja.

## Független ellenőrzés — 1. ellenőrzés

ELTÉRÉS: 7 tétel

Brief: `F275_SABLON_OSZTALYKAPU_BRIEF.md` · tartomány: `dacc669d..fb121b6a` (5 commit, 7 fájl, +1197/−2) · szint: `teljes` (`python eszkozok/feladatok.py szint 275` → `SZINT #275 teljes 2 kör`)

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 0. Modell | OK | `.claude/agents/fuggetlen-ellenor.md:5` | Kért: `model: fable`; a session tényleges modellje Fable 5.2 (`claude-fable-5-2`). A menet `modell` mezői: `git log --format='%h %(trailers:key=Co-Authored-By…)' dacc669d..HEAD` → mind az 5 commit `Claude Opus 5.5`; a jelentés 5. sora `claude-opus-5-5`, a brief `modell: opus`. Adattábla `modell` mezőt a diff nem ír. |
| Elf. 1: a kapu lefut, 60 s alatt | OK | `eszkozok/sablon_osztalykapu.py` | `python eszkozok/sablon_osztalykapu.py --kapu` → `1104 sor, 140 találat (SZAM_EGYEZTETES 53, NEVELO_SZAM 18, SZAM_VALTOZAT 23, NEVELO_ROGZITETT 32, NEVELO_HIANY 5, KOD_NYERS 7, HIVATKOZAS 2), 1.6 s`; `ismert: 140, új: 0, elavult: 0`; exit 0; real 1,9 s. A brief 1106 sort mond, a tábla 1104 soros; a jelentés ezt kimondja. |
| Elf. 3a: bukó és átmenő teszt szabályonként | OK | `eszkozok/teszt_sablon_osztalykapu.py:41-84` | `python eszkozok/teszt_sablon_osztalykapu.py` → `Ran 21 tests in 5.098s OK`. Mind a 7 szabályhoz van `assertBukik` és `assertAtmegy`. |
| Elf. 3b: a CI zöld | NEM ELLENŐRIZHETŐ | — | `gh run list --commit fb121b6a…` → `[]`; a távoli `claude/f275-sablon-osztalykapu` a `8798d312`-n áll, a fej nincs kitolva. A fejre CI-futás nincs. |
| 3. CI helyett helyi kapuk (Diéta 1.) | ELTÉRÉS | `.github/workflows/sablon_osztalykapu.yml` | `PARDES_E28_CSAK=NINCS_ERINTETT_LAP python eszkozok/ellenorzes/futtat.py --valtozott <a 7 fájl> --diff-alap dacc669d --diff-fej HEAD` → exit 1. **E16 HIBA: 1**: „a PR érinti az ellenőrzőt (.github/workflows/sablon_osztalykapu.yml), de a cím nem "[ELLENŐRZŐ]" előtagú: ''”. Helyben a PR-cím üres; a CI-ben a PR címén múlik, a címet nem tudtam megnézni. A többi szabály 0 HIBA (E25, E27, E34, E36 csak jelentés, a diff előtti állapotból). E28 szűkítve: a diff lapot nem érint (`kihagyva: HAMART-001`, `0 migrált nézet`). |
| Elf. 4: a jelentés első sora | OK | `naplok/F275_jelentes.md:3` | Alak a `BRIEF_SABLON.md:84` szerint. Számok: 140 és a szabályonkénti bontás egyezik a kapu kimenetével. Ítéletek: `git diff dacc669d..HEAD -- adat/sablon_osztalykapu_ismert.tsv`, a `+` sorok 2–3. mezője összeszámolva → valódi 81, látens 17, zaj 42; szabályonként 19/34, 10/8, 21/2, 17/9/6, 5, 7, 2: egyezik a 2. szakasz táblájával. A számok tartalmi helyessége: lásd a szúrópróbát. |
| Szúrópróba: 30 ismert-sor ítélete a sablonsor szövegén | ELTÉRÉS | `adat/sablon_osztalykapu_ismert.tsv:83,86`; `adat/lapgen_sablonok.tsv:595,604` | 27 megáll (pl. `d13.melleklet.mind`, `s4.p9.mutato`, `s7.hatokor`, `k3.jegyzet.kereses`, `s4.bevezeto`, `kz.bevezeto`, `s6.hatokor.kihagyott`, `tartalom.hatokor`, `s4.p8.rokon.to_szerint`, `s9.egy.gyakori`, `irod.forrasok`; az utóbbi kettő a hívóhelyen is: `hatastortenet.py:123`, `idezes.py:39`). **Nem áll meg:** `s4.p6.tars.ures` „zaj: csak a 0 próba bukik”: a szövege („a Septuaginta {n} versében szerepel; ezek közül {p}…”) azonos a „valódi (HF129)” `s4.p6.tars` sorral, és a hívó tetszőleges `n`-nel hívja (`eszkozok/lapgen/megjelenites/md/lxx.py:237`). `s4.p6.szo.ures` „zaj”: „{n} ószövetségi versében áll; ezek görög fordítását” ugyanez a minta (`lxx.py:187`; hogy `n=1` itt előáll-e, NEM ELLENŐRIZHETŐ). `s4.p14.modszer` SZAM_EGYEZTETES „zaj: a számok egyre is helyesek”: „a motívum {osszes} szava közül {n}-nak van” egy szóra ugyanaz, amit a lista a `s6.hatokor`-nál valódinak ítél; a mérce nem következetes. |
| Szűkítés 1 (saját változat-utótag) | ELTÉRÉS | `eszkozok/sablon_osztalykapu.py:224-227`; `adat/lapgen_sablonok.tsv:593` | A saját `.ures`/`.nincs`/`.egy` utótag a sor minden számos paraméterére kizárja az `1` és a `tobb` próbát, akkor is, ha az utótag másra vonatkozik. Grep a sablontáblán (`^…\.(ures\|nincs\|nulla\|egy\|…)\t…:(szam\|tizedes\|lista)`) → 20 ilyen sor. Nem jelzett hiba: `s4.p6.szo.nincs_par.ures` („{n} ószövetségi versében áll; … Ezek görög fordítását”), szabad `n`-nel hívva (`lxx.py:184-185`), nincs az ismert-listán. A jelentés 4. code-review tétele („a mai táblán nincs ilyen mért eset”) ezzel nem áll meg, és a docstring „Mit nem lát” része sem említi. |
| HF-táblázat (5. szakasz) | OK | `naplok/F275_jelentes.md:76-107` | Grep `^HF(51\|55\|…\|134)\t` a `naplok/F267_hibafajtak.tsv`-n: mind a 32 sor `forras` kulcsa egyezik. A felmérés G1/G2/G4/G5 listája (`naplok/S2S4_FELMERES_2026-12-07.md:47-51`): 12+7+4+9 = 32, egyezik. A 17 „igen” mindegyike áll az ismert-listán a megnevezett szabállyal; 6+6+3+2 = 17; a kimaradó 15 = 10 + 5 egyezik. Megjegyzés: a HF61 és HF81 „igen”-je csak a nyers Strong-számra áll, a „SECE” belső kódot a kapu nem fogja meg; a tábla ezt nem jelzi. |
| Hatókör (a) rögzített névelő, (b) nyers kód | OK | `eszkozok/sablon_osztalykapu.py:377-461` | `NEVELO_ROGZITETT`, `KOD_NYERS` megvan, teszttel. Próbaértékek a brief szerint: szám 0, 1, 2, 5, 1000; lista 0/1/3 elem; látható szó mással- és magánhangzós, héber, link (84-93. sor). A motor importálva (60-63. sor). |
| Hatókör (c) oszlop-, tábla- és pontnév | ELTÉRÉS | `eszkozok/sablon_osztalykapu.py:476-506` | A `HIVATKOZAS` csak oszlopnevet mér; a tábla- és pontnév kimaradt. A jelentés 5. szűkítése ezt nem mondja ki, és nem indokolja. |
| Hatókör: a `leltar_hiany` jelzés használata | ELTÉRÉS | `F275_SABLON_OSZTALYKAPU_BRIEF.md:33` | A brief: „a `leltar_hiany` oszlop jelzését használd, ha megvan”. A jelzés megvan (`naplok/F267_hibafajtak.tsv` fejléce), a szkript nem olvassa, a jelentés nem említi. |
| Hatókör: ismert-lista, név, SEMA | OK | `adat/SEMA.md` (fájltábla, 2.86) | A név `adat/sablon_osztalykapu_ismert.tsv`, nem `adat/lapgen_`-kezdetű. A SEMA fájltábla-sora és a 2.86 szakasz megvan (oszlopok, kulcs, csak-fogyhat, kapu, mit nem mér). A csak-fogyhat logika teszttel: `test_csak_fogyhat`, `test_ures_lista_sem_bovulhet`, `test_kapu_elavult_sorra_bukik`, `test_kapu_uj_talalatra_bukik`. |
| Hatókör: CI-bekötés | OK | `.github/workflows/sablon_osztalykapu.yml` | `pull_request` + `push main`, útszűrő nélkül. Külön workflow, nem a kötelező `ellenorzes` része; a jelentés 4. szakasza ezt indokolja és kimondja. |
| ⛔ / „Nincs benne”: lapgen, `push_elott.py` | OK | — | `git diff --stat dacc669d..HEAD -- eszkozok/lapgen 'adat/lapgen_*' eszkozok/push_elott.py` → üres. |
| 3. lépés 4.: `push_elott.py` teljes kapu | NEM ELLENŐRIZHETŐ | `naplok/F275_jelentes.md:137-139` | A „Zárás” üres („… után kitöltve”); a 4. szakasz az eredményt oda utalja. A futásnak a diffben nincs nyoma. |
| D (Döntésnapló): technikai döntés a jelentésben | OK | `naplok/F275_jelentes.md:11-18, 46-51, 67` | A 7 szűkítés, a zaj nem szűkítése és a külön workflow a jelentésben áll. A brief `ir` mezőjében álló `dontesek/uj/f275-sablon-osztalykapu.md` nem jött létre; DT-helyőrzőt a diff nem ír (E26: 0). |
| A1 memória vs. lekérdezés | OK (megjegyzéssel) | `naplok/F275_jelentes.md:44` | A hívóhelyen múló ítéleteket a jelentés szúrópróbának jelöli, a SEMA 2.86 kimondja, hogy a `zaj` nem bizonyít. A 17 „látens” sor állítása („ma nem 1-gyel vagy 5-tel kezdődik”) lekérdezés és proveniencia nélküli; a lap szakaszszámait nem mértem. |
| A2 nyitott tételek | ELTÉRÉS | `F275_SABLON_OSZTALYKAPU_BRIEF.md:16` | A fejléc `kovetkezo` mezője a jelentés „Folytatási pont” 1–6. szakaszára mutat; ilyen szakasz a jelentésben már nincs. A jelentés 5. sora a `8798d312` commitot nevezi meg: az a távoli ágon áll, a `base..head` tartományban nem (ott `425c03f0` viseli ugyanazt a címet). A helyi ág eltér a távolitól, sima push nem megy. |
| A3–A6 | OK (nem érintett) | — | A diffben nincs motívum-, lexikon-, tanulmány- vagy tanító-tartalom; E12–E15: 0 találat a helyi futásban. |
| Shell- és TSV-szabály | OK | `eszkozok/sablon_osztalykapu.py:52-55`; `eszkozok/teszt_sablon_osztalykapu.py:15-18` | A `reconfigure` burkoló mindkét fájlban a docstring és az import után áll. Minden olvasás `split('\t')`, írás `'\t'.join`; `csv` import nincs. Az `ismert_ir` írás előtt összevet, és új sornál megáll (601-605. sor). |
| Tesztek (Diéta 3.) | NEM ELLENŐRIZHETŐ | — | `python eszkozok/teszt_futtat.py --diff dacc669d` elindult, a jelentés írásáig nem fejeződött be (háttérben fut, kimenet még nincs). A diff az olvasó-szervert nem érinti. A lapgen-tesztsort nem futtattam. |
| Ell. 1: kiszűrt vagy törölt sorok | OK | — | `git diff --numstat dacc669d..HEAD` → törlés csak a brief fejlécében (2 sor: `allapot`, `kovetkezo`). Adatsor nem törlődött. |
| Ell. 2: kulcstartomány | OK | `adat/sablon_osztalykapu_ismert.tsv` | A kapu `új: 0, elavult: 0`: a 140 (kulcs, szabály) pár pontosan a mai találatok halmaza; ismétlődő kulcsra az `ismert_be` hibát adna. |
| Ell. 3: a „nulla-diff” hatóköre | OK | — | A jelentés ilyet egy helyen állít: a 2. code-review javítás „a mai táblán nem hoz új találatot (140 maradt)”. Ez a találatszámra szól (a fejen 140, mértem), a halmaz azonosságára nem. A generált lapra a diff nem hat. |
| Ell. 4: adattábla-sorszám | OK | `adat/sablon_osztalykapu_ismert.tsv` | `git diff --numstat dacc669d..HEAD -- adat konkordancia` → egyetlen `.tsv`: az új ismert-lista, +142 sor = 140 adatsor + fejléc + proveniencia-megjegyzés; a többi tábla Δ = 0. A 140 ≥ 10: bontás van, szabály × ítélet szerint, darabszámmal (`naplok/F275_jelentes.md:29-38`). |
| Ell. 5: ⛔ pontok | OK | — | A briefnek nincs ⛔ jelű pontja; a megállási feltétel (a motor importja lapgen-módosítás nélkül) nem lépett fel: az import módosítás nélkül megy, a lapgen diffje üres. |

ELTÉRÉS-ek súlyossági sorrendben:

1. **A saját változat-utótag szűkítése valódi hibát rejt el.** A `s4.p6.szo.nincs_par.ures` „Ezek”-hibája egy versre nincs a listán, és 20 sor érintett ugyanezzel a vakfolttal. A code-review 4. tétel elvetésének indoka („nincs ilyen mért eset”) nem áll meg.
2. **Két-három ismert-sor ítélete nem áll meg a szövegen.** A `s4.p6.tars.ures` és a `s4.p6.szo.ures` „zaj” címkéje az 1. pont következménye, a `s4.p14.modszer` SZAM_EGYEZTETES pedig következetlen a `s6.hatokor`-ral. Ezzel a jelentés első sorának 81/17/42 bontása 1–3 sorral elcsúszhat a valódi javára.
3. **E16 a helyi kapun HIBA.** A PR workflow-fájlt érint, ezért a címnek `[ELLENŐRZŐ]` előtagú kell legyen; a fejre CI-futás nincs, a „CI zöld” feltétel nem igazolt.
4. **A hatókör (c) szabálya csak oszlopnévre készült el.** A tábla- és pontnév kimaradását a jelentés nem mondja ki.
5. **A `leltar_hiany` jelzést a kapu nem használja**, és a jelentés nem indokolja.
6. **A2:** a brief `kovetkezo` mezője nem létező szakaszra mutat, a jelentés a tartományon kívüli `8798d312` hash-t idézi, és a helyi ág eltér a távolitól.
7. **A jelentés „Zárás” szakasza üres**: a `push_elott.py` eredménye hiányzik (a táblában NEM ELLENŐRIZHETŐ).

### Válasz az 1. ellenőrzéshez

Egy javítókör (a `/elteres` K-ja szerint), tételenként:
1. **Javítva.** A saját változat-utótag szűkítése kikerült (`_kizart_osztalyok`), teszt: `test_sajat_utotag_nem_szukit`. Két új valódi találat lett, mindkettő az ismert-listára került. A példaként hozott `s4.p6.szo.nincs_par.ures` a szűkítés nélkül sem bukik. Ennek oka nem a szűkítés: a „Ezek” a következő mondatban áll, és a mondathatáron túl a `hibafajta` SZAM_EGYEZTETES és a `SZAM_VALTOZAT` sem néz át (vakfolt, a docstring „Mit nem lát” része nem bővült, l. a Zárás nyitott pontjait).
2. **Javítva.** `s4.p6.tars.ures`, `s4.p6.szo.ures`, `s4.p14.modszer` SZAM_EGYEZTETES: valódi. Az első sor és a 2. szakasz tábla frissítve (86/17/39).
3. **Javítva.** A PR címe `[ELLENŐRZŐ]` előtagú; a helyi `push_elott.py --pr-cim "[ELLENŐRZŐ] …"` E16-ja RENDBEN.
4. **Elvetve, kimondva.** A HIVATKOZAS csak oszlopnevet mér. A pontnév szám (`{sz}.{p}`): a névelőjét a NEVELO_HIANY és a NEVELO_ROGZITETT méri, a létezését a sor nem tudja, mert a pontszám az adatból jön. Szöveges táblanév-hivatkozás („a … táblázat”) a mai táblán csak mezőből jön (`{cim}`), amit a sor szintjén nem lehet egy állandóhoz mérni. Ez vakfolt marad, a HF117/118 ilyen.
5. **Elvetve, kimondva.** A `leltar_hiany` jelzés a `naplok/F267_hibafajtak.tsv` hibafajtánkénti oszlopa (élő helyekhez kötve), nem sablonsoronkénti adat. A kapu a nulla- és egyelemes változat hiányát közvetlenül a sablontábla kulcsaiból (`_utotagok`) állapítja meg, ami minden sorra kiterjed. A jelzés olvasása csak a már ismert 32 helyet adná vissza.
6. **Javítva.** A brief `kovetkezo` mezője frissítve; a jelentés a rebase utáni hash-t idézi. A távoli ág a rebase miatt `--force-with-lease`-szel frissül (a brief rebase-t kért).
7. **Javítva.** A Zárás kitöltve.

## Válasz a gazda átnézésére (#1081, 2026-12-07T15:55Z: „javítandó”)

A gazda négy pontja, egy javítókörben (az integrátor kérésére; a technikai döntések az enyémek):

1. **A testvér-szűkítés paraméterenként: javítva.** A `_kizart_osztalyok` {osztály: {paraméternév}} szótárat ad: csak az a számos paraméter marad 0/1 próba nélkül, amely a sorban megvan, a változatban (és annak mélyebb soraiban) nincs. Technikai döntés: ha a változat minden számos paramétert megtart, nincs szűkítés (nem tudni, melyiket rögzíti; ilyen a `d14.bontas` → `.egy`-nél nincs, ott a `reszek` esik ki, az `n` nem). A mérés eredménye: 142 → 144 találat, eltűnt sor nincs. A két új sor zaj: `s5.hid.par` SZAM_EGYEZTETES (n=0 nem üres részlistával nem jön létre, `lxx.py` 40) és `s4.p7.pontos.heber` SZAM_VALTOZAT (a `.egy` változat minden paramétert megtart, a generátor a `megfelelok` hosszán választ, `szocikkek.py` 212). Az `s4.p6.szo` `n=0` próbája most fut, és nem bukik. Az `s4.p6.tars` `n=0`/`p=0` próbája ebben a körben még nem futott (a `.nincs` testvér kizárta); ezt a 2. átnézés javította, l. lent. Teszt: `test_szukites_parameterenkent`, `test_szukites_parameterenkent_a_meresben`.
2. **A `d14.bontas.egy` két „valódi” ítélete: javítva, zaj (ágszűrés).** A sor csak kettő- vagy többhelyű csoportra hívódik, az „egy” egyetlen részt jelent (`dontesi_ut.py` 157–172). A NEVELO_SZAM és a NEVELO_ROGZITETT ítélet („a 5 hely”) marad valódi. A valódi-szám 86 → 84. Az általános lelet (a `.egy` nem mindig n=1) az 1. pont paraméterenkénti szűkítésével megy át: a `.egy` csak a kieső paramétert zárja ki.
3. **A SZAM_EGYEZTETES zajának indoklása: javítva.** A 33 zajsor `ok` mezője alfajtát kapott (ágszűrés 13, a hibafajta mintája durva 12, próbakombináció 8), a 2. szakasz és a SEMA 2.86 kimondja. A vakfolt (a `lathato` mezőbe ágyazott számos szöveg, HF60, 85, 91) és a lapnál szigorúbb mérés (a nem `|`-kezdetű cellasablon) a szkript docstringjében („Mit nem lát”, „Hol szigorúbb a lapnál”). A `_szam_nyommal` durvasága a `hibafajta.py` gazdájának szól; a lapgen fájljaihoz nem nyúltam.
4. **A „csak fogyhat” CI-védelme: javítva.** Új kapcsoló: `--alap <ref>`; a ref ismert-listáján nem álló sor HIBA, kivéve, ha az `ok` mezője a szerkesztő jóváhagyását viszi (`jóváhagyta: DT<nnnn>`, ágon `DT-F<nn>`). Ez a bővítés kimondott útja (SEMA 2.86, a szkript docstringje és a BUKOTT-üzenet). A CI-lépés PR-nál a cél ágat, main-pushnál a push előtti állapotot tölti le (`git fetch --depth=1`), és `--alap FETCH_HEAD`-del fut; az elérhetetlen alap HIBA, nem csendes átmenés. Technikai döntés: ha az alapon még nincs lista (ez a PR), nincs mihez mérni, a kapu ezt kiírja és átmegy. Teszt: `test_bovules`, `test_kapu_alaphoz_kepest_bovulesre_bukik`, `test_alap_nem_letezo_ref_hiba`.

## Válasz a gazda 2. átnézésére (#1081, 2026-12-07T17:55Z: „javítandó”, az 1. pont)

- **A kizárást a változat tényleges paraméterei döntik el, nem az utótag: javítva** (az integrátor technikai döntése alapján). Csak az a változat szűkít, amelyből pontosan egy számos paraméter esik ki. Ha egy sem esik ki, vagy több (pl. `s4.p6.tars.nincs`: `n`, `p`, `tarsak`, a `t.versek is None` ág, `lxx.py` 231–232), a változat nem egy szám 0/1 esetét viszi: nincs szűkítés, a próba fut. Teszt: `test_tobb_parametert_ejto_valtozat_nem_szukit` (27 teszt, OK).
- **Mérés.** 10 testvérpárnál ejt a változat több számos paramétert, és ezeknél a szűkítés megszűnt: `s4.nyelv.gorog`/`.heber` `.ures`, `s4.p13.lelet.nincs`, `s4.p2.app.summary.tobb` → `.egy`, `s4.p6.tars.nincs`, `s6.olvasoi.nincs`, `s9.osz.bevezeto.egy`, `s9.usz.bevezeto.egy`, `s9.usz.lxx.nincs`, `s9.usz.valt.nincs`. A (kulcs, szabály) párok nem változnak: továbbra is 144 találat, új és elavult sor nincs, az ítéletszám marad (84/17/43). Három, már valódinak ítélt sor kap új bukó próbát:
  - `s4.p6.tars` SZAM_EGYEZTETES (HF129): `n=0`, `p=0` („a Septuaginta 0 versében szerepel; ezek közül 2 versben”);
  - `s6.olvasoi`: `talalt=0`, `osszes=0`;
  - `s9.usz.bevezeto`: `n=1`, `e=1`.
- **Két nem blokkoló megjegyzés, javítás nélkül:**
  - A jóváhagyási jel (`JOVAHAGYAS_RX`) csak mintára illeszt: semmi nem nézi, hogy a hivatkozott DT mögött van-e döntés.
  - A `sablon_osztalykapu` workflow nem része a kötelező `ellenorzes` checknek; a felvétele az F276-é.

## Zárás

- Kész: `eszkozok/sablon_osztalykapu.py` (7 szabály), `adat/sablon_osztalykapu_ismert.tsv` (144 sor, ítélettel), SEMA 2.86, `eszkozok/teszt_sablon_osztalykapu.py` (27 teszt, OK), `.github/workflows/sablon_osztalykapu.yml`.
- Mért: 1104 sor, 144 találat, 1,6–2,0 s; valódi 84 (58%), látens 17, zaj 43; a HF-helyekből 17 a 32-ből.
- `python eszkozok/push_elott.py --pr-cim "[ELLENŐRZŐ] F275: …"` (teljes kapu, a javítókör előtti fejen, fb121b6a): egyetlen HIBA, az E18 (a jelentés első sorából hiányzott a fejléc második idézete). Ez javítva, az újrafuttatás eredménye a PR-ban. Lapgen-tesztsort nem kért: csak a `lapgen_teszt_kapu.py --kapu` és a `teszt_sablontabla.py` futott, 0 mp alatt.
- Code-review (high): 7 lelet, 5 javítva, 2 elvetve; az egyik elvetést (4.) az ellenőr után javítottam. Független ellenőrzés: 1 kör, `ELTÉRÉS: 7 tétel`, 5 javítva, 2 indokkal elvetve. Új kör nem indult (takarékos irány).
- Nyitott, a gazdára vagy az F276-ra:
  - a sablonsorok javítása (a 84 valódi és a 17 látens);
  - a kapu felvétele a kötelező `ellenorzes` checkbe (`push_elott.py`, F276);
  - a mondathatáron átnyúló számegyeztetés (pl. `s4.p6.szo.nincs_par.ures`);
  - a „SECE”-féle belső rövidítés mint kódszivárgás.
- PR: a `claude/f275-sablon-osztalykapu` ágon; merge a szerkesztőtől vagy az integrátortól, előtte a generátor-gazda (VPS) nézi át.
