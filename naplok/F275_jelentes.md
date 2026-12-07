# F275 jelentés — Sablontábla-osztálykapu

**A szerkesztő szava:** „a teljes gyorsitásos verzió kell” — a mért eredmény: a kapu az 1104 sablonsoron lapgenerálás nélkül, 1,6–2,0 s alatt fut, 140 találat: SZAM_EGYEZTETES 53, NEVELO_SZAM 18, SZAM_VALTOZAT 23, NEVELO_ROGZITETT 32, NEVELO_HIANY 5, KOD_NYERS 7, HIVATKOZAS 2. Mind a 140 találatot átnéztem: **valódi 81 (58%)**, látens 17 (12%: a szabály helyes, a mai adat nem hozza elő), zaj 42 (30%). A legzajosabb szabály a SZAM_EGYEZTETES (19 valódi az 53-ból, 36%). A felmérés 32 G1/G2/G4/G5 élő helyéből 17-et fog meg (`scope=adat/lapgen_sablonok.tsv@dacc669d | forras=eszkozok/sablon_osztalykapu.py | ts=2026-12-07`).

Modell: claude-opus-5-5 (kért: opus; egyezik), mindkét sessionben. Két session: az első megírta a kaput (8798d312), és a kontextusplafonnál átadóval megállt; a második (ez) végezte a mintavételt, az ismert-listát, a tesztet, a CI-t és a PR-t.

## 1. A kapu (első session)

`eszkozok/sablon_osztalykapu.py`: a kitöltő a lapgen motorján fut (`lapgen.szoveg.SablonSor`, `sablon()`, `kiiras()`, `KeszSor`; importálva, nem másolva). A két hibafajta-kapu (`hibafajta.talalatok`: `SZAM_EGYEZTETES`, `NEVELO_SZAM`) a kitöltött soron fut, öt statikus szabály a sor szövegén. A lapgen fájljaihoz nem nyúltam. A brief 1106 sort mond, a mai tábla 1104 soros.

Szűkítések (technikai döntések; a docstringben is):
1. A változat-utótag (`<kulcs>.egy/.ures/.nulla/.nincs`, a `.tobb` sornál a testvér is) kizárja az adott osztály próbáját.
2. A '0' próba `SZAM_EGYEZTETES`-találata csak akkor marad, ha a nullázott mezőtől legfeljebb 40 karakterre számhoz kötött szó áll.
3. `SZAM_VALTOZAT`: a „többi” és az „összesen” nem számít; a szó legfeljebb 40 karakterre legyen; a sorszám-mező (`{x}.`) nem számláló.
4. `KOD_NYERS`: nem találat a link- és attribútumcél, a `<sup>`, a „— szó” címke, a „Strong…:” címke, a zárójeles címke, az URL-út, a látható szómezővel közös sor és a csak mezőből álló sor.
5. `HIVATKOZAS`: pontos (kisbetűs) egyezés a szakasz `*.fejlec.*` állandóival; a név legfeljebb két szó.
6. `NEVELO_HIANY`: a sor elején álló pontszám nem találat; egyes mezőnél kötelező a pont.
7. `NEVELO_ROGZITETT`: a `nev(T)` mező nem találat, ha a névtábla T típusának minden neve ugyanazt a névelőt kéri.

## 2. Mintavétel: mind a 140 találat

Minden szabályt teljesen átnéztem (a legkisebbek amúgy is 10 alattiak). Az ítéletek mércéje:
- **valódi**: a sor a lap valós értékkészletén hibás szöveget ad;
- **látens**: a szabály helyes (rögzített névelő szakasz- vagy pontszám előtt, a `{x|a}` módosító hiányzik), de a mai szakaszszámok nem kezdődnek 1-gyel vagy 5-tel;
- **zaj**: a próba a lapon nem jön létre (egymásnak ellentmondó próbaértékek, a „vegyes”/„mindkét” ág, csak a 0 próba bukik), vagy a mondat egyre is helyes.

A soronkénti ítélet az `adat/sablon_osztalykapu_ismert.tsv` `ok` mezőjében áll, HF-számmal, ahol van.

| Szabály | Találat | Valódi | Látens | Zaj | Valódi arány |
|---|---|---|---|---|---|
| SZAM_EGYEZTETES | 53 | 19 | 0 | 34 | 36% |
| NEVELO_SZAM | 18 | 10 | 8 | 0 | 56% (látenssel 100%) |
| SZAM_VALTOZAT | 23 | 21 | 0 | 2 | 91% |
| NEVELO_ROGZITETT | 32 | 17 | 9 | 6 | 53% (látenssel 81%) |
| NEVELO_HIANY | 5 | 5 | 0 | 0 | 100% |
| KOD_NYERS | 7 | 7 | 0 | 0 | 100% |
| HIVATKOZAS | 2 | 2 | 0 | 0 | 100% |
| **Összesen** | **140** | **81** | **17** | **42** | **58%** |

Megjegyzések:
- A NEVELO_SZAM 18 sora a NEVELO_ROGZITETT soraival átfed: ugyanaz a hiba két szabályon jön ki, egyszer kitöltve, egyszer statikusan.
- Élő bizonyíték a generált lapon: „a 575 verse” (`d13.melleklet.mind`, HF97).
- A NEVELO_ROGZITETT zaja 6 sor. Négy sorban a `{mivel}` mező értéke mindig „szóval” vagy „szócsaláddal”, kettőben a `{kolofon}` mező értéke mindig „Kolofon”: a névelő itt mindig helyes.
- Az ítéletek egy része (zaj: „a vegyes ág csak két nem üres csoportra fut”, „a fej csak n≥2-re fut”) a generátor elágazásán múlik. Ezt a táblán nem lehet látni: a hívóhelyet csak szúrópróbával néztem (`hatastortenet.py`, `kizart.py`, `szocikkek.py`).

**A SZAM_EGYEZTETES zajáról (technikai döntés): nem szűkítettem tovább.** A maradék zaj három fajtája:
- egymásnak ellentmondó próbaértékek ugyanabban a sorban („1 utalásból 2”);
- a generátor ágszűrése („vegyes”, „mindkét”, n≥2);
- a csak a 0 próbára bukó sor.

Az első kettő a sorból nem dönthető el. A harmadik szűkítése a valódi nullás eseteket is elrejtené. A zaj költsége csak annyi, hogy egy új sablonsornál esetleg egy hamis jelzést kell egy sorral az ismert-listára venni vagy a sorban változatot írni. A meglévő zaj a listán áll, és nem bukik.

## 3. Ismert-lista és SEMA

- `adat/sablon_osztalykapu_ismert.tsv`: 140 sor, a `--ismert-ir` írta. Az `ok` mező alakja: `valódi (HF<nn>): …` / `látens: …` / `zaj: …`. Az első sor proveniencia-megjegyzés. A lista csak fogyhat. A fájlnév nem `adat/lapgen_`-kezdetű.
- `adat/SEMA.md`: a fájltábla új sora és a 2.86 szakasz (oszlopok, kulcs, kapu, mit nem mér).

## 4. Teszt és CI

- `eszkozok/teszt_sablon_osztalykapu.py`, 21 teszt, OK, kb. 5 s:
  - szabályonként bukó és átmenő sor;
  - a testvér-változat kizárása (SZAM_EGYEZTETES, SZAM_VALTOZAT);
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
| G4 | HF61 | s4.p7.nincs_lista.heber | igen | KOD_NYERS |
| G4 | HF81 | s4.p7.nincs_lista.gorog | igen | KOD_NYERS |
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
4. A testvér-változat felismerése a mélyebb leszármazottat (`X.egy.foo`) és a nem számos `.ures`-t is változatnak veszi. **Elvetve**: ez szándékos szűkítés (1. szűkítés), a kimaradó próba a változatsoron fut; a hamis kizárás ára egy elmaradó jelzés, a mai táblán nincs ilyen mért eset.
5. A rövid táblasor KeyError-ral omlott. **Javítva**: `TablaHiba`, a `main` HIBA-sorral 1-gyel lép ki; teszt: `test_rovid_tablasor_hiba`.
6. A `_TOBBES_FONEV` a -k végű egyes számú szót (pl. „alak:”) többesnek veheti. **Elvetve**: a mai táblán nincs ilyen találat (a 21 valódi SZAM_VALTOZAT-ból egyik sem ez). Új sornál a hamis jelzés egy sorral kezelhető; a lista bővítése vak találgatás volna.
7. A sablonsort javító gazda-PR az elavult ismert sorra bukik, és az üzenet nem mondta, mi a teendő. **Javítva**: a BUKOTT üzenet megnevezi az `--ismert-ir`-t; a PR „A gazdának” szakasza leírja.

## Zárás

(a push_elott, a code-review és a független ellenőrzés után kitöltve)
