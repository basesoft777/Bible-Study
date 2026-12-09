# F283 — jelentés: a kizárt helyek indoklásának olvasói alakjai (B76)

**A szerkesztő szava:** „A javaslat szerint megyünk tovább. Te készítesz el minden feladat briefet. És inditod el őket. Párhozamosan ha lehetséges.” — a mért eredmény: a módszerváltás 2. lépése (DT1123) kész. A három próbalapon a kizárt helyek indoklásában lapsoronként mérve: HAMART-001-en HF49 59 → 0, HF89 31 → 0, HF52 1 → 0. TEREMT-001: 0 → 0, ISTENTISZT-001: 0 → 0 (mindhárom fajtában).

*Alap: `f7913634` (a mérés alapja a main `385f160a`) · modell: claude-opus-5-5 · ág: `claude/f283-indoklas-olvasoi` · a mintaív a szerkesztőnél: „Igen, mehet” (DT-F283d); a 2–4. pont az integrátoré (DT-F283a–c)*

## 1. A menet

**1.1 Kigyűjtés és mintaív.** A hibahelyeket a próbalapok mai generálásán, a nyomfájl `proza:indoklas_kh` és `proza:olvasoi_indoklas` helyein mértem. Csoportsornak az számít, amelynek jegyzete „kizárt N versből”; a generátor `<sup class="strong">` jelölője és a `/szo/` link nem számít Strong-hibának. A 12-06-i felmérés számai visszajöttek (HF49 58 → 59, HF89 31). A HF52 öt helyéből négyet a DT1111 B76-sorai már kiváltottak, így egy maradt. Mögöttük 61 szöveg áll, négy vázban. A minták, valós példákkal, a `naplok/F283_MINTAIV.md`-ben vannak.
`scope=TEREMT-001,HAMART-001,ISTENTISZT-001 TUDOMANYOS | forras=lapgen_gyors_proba.py (main 385f160a) → ~/.pardes/f283_alap/lexikon, a nyomfájl hely-sorai; mérőszkript: a csoport közös jegyzetmappájában meres.py | ts=2026-12-09`

**1.2 Döntések.**
- M1–M4: a szerkesztő, „Igen, mehet” (DT-F283d).
- DT-F283a (az integrátor): az M3 váz a három csoportsorban is olvasói alakot kap; a brief határa 64 sor.
- DT-F283b: a sorok egy kézben készülnek.
- DT-F283c: a DT1055 2Móz 10:7-sorában „ábad” → „ávad”.

**1.3 A sorok** (`adat/olvasoi_indoklasok.tsv`): 64 új sor és 1 javított sor, mind HAMART-001.
- M1: 54 sor. A Strong-szám helyére a szótári alak került (TBESH/TBESG), gépi kiejtéssel: héber `heber_kiejtes.kiejt`, görög `kiejtes.atir`. Mellé rövid magyar jelentés: a héber glosszatáblából, görögnél kézzel, többjelentésű szónál a vers szerint (סִיר „tövis”, חָבַל „megromlik”, אָטָד „tövisbokor”, שַׁמָּה „pusztaság”). Csoportsoron többes szám áll, egyversű soron egyes; ezt az „Összesítő sor N versre” előtag dönti el, N>1 csoport. A „-csoport szava (X)” helyére „szócsaládjába tartozó szó” került. A „teljes keresés egy másik csoportja” mondat olvasói alakot kapott.
- M2: 5 sor (H6089, H6093 → עֶצֶב, עִצָּבוֹן).
- M3: 4 sor (Bír 2:3 és a három csoportsor).
- M4: 1 sor.

A régi sorok bájtra változatlanok. Ezt a beíró szkript írás előtt soronként összevetette. A `jeloltek.tsv` és a `lexikon/` nem változott (`git diff origin/main -- adat/jeloltek.tsv lexikon/` üres).

Régi → új (DT-F283c):
- régi: „a Károli „romlás”-csoport szava (romlás) ezekben a versekben az אָבַד (ábad, „elveszni”) szót fordítja; …”
- új: „a Károli „romlás” szócsaládjába tartozó szó ezekben a versekben az אָבַד (ávad, „elveszni”) szót fordítja; …”

**1.4 A kapu** (`eszkozok/lapgen/bemenet/olvasoi_indok.py`). A kapu két helyen fut: a B76 olvasói alakján betöltéskor, és az olvasói alak nélkül átmenő indokláson a `lapra()` hívásban. Két esetben állítja meg a generálást:
- Strong-szám áll a szövegben (`[HG]` + 3–4 jegy, a `/szo/` link nem számít);
- egyversű hashnél „ezekben a versekben”, „e versekben” vagy „bennük” áll.

A hiba megnevezi az azonosítót, az igehelyet és a hasht. Teszt: `eszkozok/teszt_f283_indoklas.py`, 9 teszt (ismerten rossz és helyes példa egy mini-repón, és a valódi adat a három próbalapon, a generátor két gyűjtőjén át), felvéve a CI-be (`ellenorzes.yml`) és a `push_elott.py` statikus listájába (`--ci-egyezes`: rendben). A mai adaton a kapu más motívumban is fogna: TEREMT-002 28, HODIT-001 5, KIRALY-001 2 Strong-számos szöveg. Ezek lapja ma nem az új generátorból készül (`ATALLT_MOTIVUMOK = ()`); átálláskor B76-sor kell hozzájuk (a brief `merce_vakfolt` mezője).

**1.5 Mérés** az újragenerált lapokon (`~/.pardes/f283_uj/lexikon`, gépsor, 73 mp):

| lap | HF49 | HF89 | HF52 | a régi kapuk találata (`lapgen_gyors_proba`) |
|---|---|---|---|---|
| HAMART-001 | 59 → 0 | 31 → 0 | 1 → 0 | 102 → 43 |
| TEREMT-001 | 0 → 0 | 0 → 0 | 0 → 0 | 28 → 28 |
| ISTENTISZT-001 | 0 → 0 | 0 → 0 | 0 → 0 | 33 → 33 |

A TEREMT-001 és az ISTENTISZT-001 lapja csak a `ts=b:` bemenet-hash jelölőben tér el, mert a B76-tábla változott; a tartalmuk bájtra azonos. A kiadott HAMART-lapot ez nem érinti: minden lexikonlap a régi generátorból jön, és a HAMART be is van fagyasztva.
`scope=három próbalap TUDOMANYOS | forras=lapgen_gyors_proba.py az ág 14db97fc-jén → ~/.pardes/f283_uj/lexikon; meres.py | ts=2026-12-09`

**1.6 Tesztek.** `teszt_f283_indoklas.py` 9/9, a lapgen `teszt_olvasoi_indok` 12/12. A teljes `push_elott.py` a lapgen-tesztsorral a VPS-en, külön worktree-ben fut (`/home/biblialex/f283_proba`, a gazda checkoutja érintetlen). Az eredmény az átadáskor még nem volt meg: a log helye `/home/biblialex/f283_proba_push_elott.log`.

*Menetsorrend:* a szint `teljes` (`feladatok.py szint 283`: 2 kör). A „Code-review” szakasznak (`/code-review high`) a független ellenőrzés előtt kellett volna futnia; ez kimaradt. Pótlása az utód dolga (átadó: `naplok/F283_atado.md`).

## Code-review

*Pótolva a javítókörben (`/code-review high`, a `f7913634..05637c8c` tartományon (az F283.8 feje), 2026-12-09; modell: claude-opus-5-5). A független ellenőrzés előtt kellett volna futnia; ez a menetsorrend-hiba nem pótolható, a lelet-sorsokat a javítókör viszi.*

| # | lelet | súly | sors |
|---|---|---|---|
| 1 | Öt sor záró mondata („Ez a vers egy másik Károli-szó keresésében is előkerül.”) hamis: a blokklista (`naplok/F123_teljesseg_HAMART-001_blokkok.tsv`) szerint a másik csoport mind az öt esetben ugyanaz a Károli-szó, más héber/görög szóval (4Móz 33:55 tövis\|H7899, Ez 2:6 tövis\|H5621, Jer 22:17 erőszak\|H6233, Mik 7:4 tövis\|H4534, Mt 11:12 erőszak\|G0973) | fontos (olvasói tartalom) | a javítókörben, az integrátor döntésével (DT-F283f) |
| 2 | A Mik 7:4 + Péld 15:19 csoportsoron az „Ez a vers” nem azonosít (= az 1. ellenőrzés 5. tétele) | fontos | az 1. lelettel együtt |
| 3 | A többes-szám kapu három fordulatot fog, a „a versekben nem áll” egyversű soron átmegy (= az 1. ellenőrzés 4. tétele) | apró | a javítókörben (DT-F283e (3)) |
| 4 | A `lapra()` ismeretlen hashnél (`_egy.get(h, False)`) kihagyja a többes-szám ellenőrzést | apró | elvetve: mindkét hívó (`vizsgalt._indoklas`, `kereszthiv` 485. sor) a `lathato_reszek` egyik szövegét adja, ezért a hash mindig a térképben van |
| 5 | Az `egyversu()` a verstartományos igehelyet (pl. „5Móz 9:26-27”) egyversűnek veszi | apró | elvetve: a teljes `jeloltek.tsv`-ben 0 ilyen sor van többes számmal (a `split('\t')`-es szkenneléssel mérve) |
| 6 | A Strong-minta az 1–2 jegyű, nullával ki nem töltött számot (H8, G26) átengedi | apró | elvetve: a brief mintája `[HG]\d{3,4}`, és a teljes `jeloltek.tsv`-ben 0 ilyen szöveg van |

`scope=adat/jeloltek.tsv minden lathato_reszek-szövege | forras=split('\t'), olvasoi_indok.egyversu, _TOBBES_RX, [HG]\d{1,2} | ts=2026-12-09`

## 2. Független ellenőrzés — 1. ellenőrzés

ELTÉRÉS: 7 tétel

**Brief:** `F283_INDOKLAS_OLVASOI_BRIEF.md` · **tartomány:** `f79136341628cee168d2a05694fb8e4a33303029..14db97fcf91612fe8db6abc2e5802cfa2e2a2a69` · **szint:** `teljes` (`python eszkozok/feladatok.py szint 283` → `SZINT #283 teljes 2 kör`)

Három dolog nem zárult le: a héber kiejtést a `kiejt()` futtatása nélkül, kézzel vetettem össze; az E28 HAMART-ága nem futott; a `python eszkozok/teszt_futtat.py --diff <base>` a jelentés írásakor még futott (WSL, háttérfeladat `bq0u4j193`), eredménye nincs. Egyszer a megengedett körön kívüli parancsot futtattam (`ls` a két mért lapkönyvtárra); csak olvasott.

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 0. modell | OK | `.claude/agents/fuggetlen-ellenor.md:5` | Kért: `fable`; tényleges: `claude-fable-5-2`. A menet `modell` mezői: `naplok/F283_MINTAIV.md:3`, `naplok/F283_kerdes.md:3` „claude-opus-5-5”; a négy commit `Co-Authored-By` sora „Claude Opus 5.5” (`git log --format='%h %(trailers:key=Co-Authored-By,valueonly)' base..head`). A brief `modell: opus`. A táblában nincs `modell` oszlop. |
| 3. CI | NEM ELLENŐRIZHETŐ | – | `gh run list --commit 14db97fc…` → `[]`: a head-re nincs futás. Helyben futtattam: `PARDES_E28_CSAK=NINCS-000 python eszkozok/ellenorzes/futtat.py --valtozott <a 9 fájl> --diff-alap <base> --diff-fej 14db97fc`. |
| CI: E46 | ELTÉRÉS | `eszkozok/lapgen/TERKEP.md` | `HIBA … a eszkozok/lapgen/TERKEP.md elavult (a lapgenerátor kódja vagy a sablontábla változott); futtasd: python eszkozok/lapgen_terkep.py --ir`. A CI ezzel piros lesz. |
| CI: E16 | NEM ELLENŐRIZHETŐ | `.github/workflows/ellenorzes.yml` | Helyben HIBA, mert nincs PR-cím. A PR címének `[ELLENŐRZŐ]` előtag kell, különben a CI-ben is HIBA. |
| CI: E28, E29 | NEM ELLENŐRIZHETŐ (E28) · OK (E29) | – | E28: „szűkítve (PARDES_E28_CSAK=NINCS-000); kihagyva: HAMART-001”. A kérés szerint lapot nem generáltam, ezért a „kiadott lap őrzése” ág nem futott. E29: 0 találat. A többi szabály: 0 HIBA (E25, E27, E34 csak JELENTÉS, nem a diff fájljain). |
| tesztek | OK (részben) | `eszkozok/teszt_f283_indoklas.py` | `python eszkozok/teszt_f283_indoklas.py` → `Ran 9 tests … OK`; `cd eszkozok/lapgen/tesztek && python -m unittest teszt_olvasoi_indok` → `Ran 12 tests … OK`. A `teszt_futtat.py --diff` eredménye hiányzik (l. fent). |
| G: a `jeloltek.tsv` és a kiadott lap nem változott | OK | – | `git diff --stat base..head -- adat/jeloltek.tsv lexikon eszkozok/lapgen` → csak `eszkozok/lapgen/bemenet/olvasoi_indok.py` (42+/6−). |
| G: a generátor más fájlja nem változott | OK | – | Ugyanaz a parancs. A `.github/workflows/ellenorzes.yml` (+2) és az `eszkozok/push_elott.py` (+1) csak a teszt felvétele. |
| G: HF49 és HF89 = 0 a három lapon | OK | `C:\Users\bases\.pardes\f283_uj\lexikon\HAMART-001_TUDOMANYOS.md` | Grep `a [HG]\d{3,4} szót fordítja\|<sup>[HG]\d{3,4}</sup> \(ecev\)`: előtte 54 sor, utána 0. Grep `^\|.*(H6093 iccávón\|H6089)`: előtte 4, utána 0. A (b) lábjegyzet (előtte 2674. sor, `H6089`/`H6093`): utána `:2676` tiszta. Összesen 54 + 4 + 1 = 59. Egyversű sor többes számmal (Grep `^\| [^|]*\| \([a-z]+\) \|[^|]*(ezekben a versekben\|bennük)`): előtte 31, utána 0. Utána mind a 38 többes számú sor csoportsor. A TEREMT és az ISTENTISZT lapon 0 előtte és utána. |
| G: a két másik lap csak a `ts=b:` jelölőben tér el | OK | – | `git diff --no-index -U0 <alap> <uj> \| grep '^[+-]' \| grep -v 'ts=b:'` mindkét lapra üres (TEREMT 15, ISTENTISZT 18 sor, mind `ts=b:`). |
| G: HF52 | OK | `…f283_uj…:684` | 1Móz 8:11: „…de a lánc egyik szava sem: ez az átok-szó…”; a „lexémalist” mintára utána 0 találat. |
| G: a kapu elbuktatja a Strong-mintát | OK | `eszkozok/teszt_f283_indoklas.py:70,97,114` | A tesztek lefedik a szöveget, az olvasói alak nélküli indoklást és a táblasort. |
| DT-F283a (64 sor) | OK | `adat/olvasoi_indoklasok.tsv:37–100` | `git diff --numstat` 65+/1−: 64 új sor és 1 módosított. Bontás: M1 54, M2 5, M3 4 (Bír 2:3 és a három csoportsor: 86, 11, 15 vers), M4 1. |
| DT-F283b: (a) élő hash | OK | `eszkozok/lapgen/bemenet/olvasoi_indok.py:124` | A valódi adatos teszt (`ValodiAdat`) a betöltéskor árva sorra megállna; zöld. A párosítást a forrással soronként vetettem össze (Grep az `adat/jeloltek.tsv:736–804` sorokra), a lapon szúrópróbával (2Móz 10:7, 3Móz 22:25, Bír 2:3, Zsolt 35:8, Péld 13:13, Jer 19:8, Zsolt 58:10, Mt 11:12, Préd 2:12). |
| DT-F283b: (b) eltérés csak M1–M4 szerint | OK, egy kivétellel | `adat/jeloltek.tsv:742–804` | Mind a 30 `1 versre` M1-sor egyes számban áll, a 24 új és az 1 módosított csoportsor (N = 2–13) többesben. Az öt záró mondat (756, 764, 770, 781, 784) átírva. Kivétel: a 781. sor, l. lent. |
| DT-F283b: (c) szótári alak | ELTÉRÉS (2 sor) | `adat/olvasoi_indoklasok.tsv` `0d05c574abcc`, `0c847491977f` | A többi 41 héber és 14 görög szótári alak egyezik a `konkordancia/TBESH.txt` / `TBESG.txt` 4. oszlopával. A két hibát l. lent. |
| DT-F283b: (c) kiejtés, görög | OK | `adat/kiejtes_szabalyok.tsv` | A szabálytáblát kézzel alkalmaztam a TBESG 5. oszlopára, mind a 14 egyezik (pl. `aphthartos` → afthartosz, `biazō` → biadzó, `suntrimma` → szüntrimma). Az `atir()` nem futott. |
| DT-F283b: (c) kiejtés, héber | NEM ELLENŐRIZHETŐ | `eszkozok/heber_kiejtes.py` | A `kiejt()` futtatása nincs a megengedett parancsaim között. Kézi összevetés a pontozással és a TBESH átírásával: ellentmondást nem találtam (az „ávad” is egyezik: `a.vad`). |
| DT-F283b: (d) jelentés a vershez | OK | `konkordancia/TAHOT_kivonat.tsv` | H5518 (Préd 7:6, Ézs 34:13, Náh 1:10: `thorn`) „tövis”; H2254 Péld 13:13 (`to destroy`) „megromlik”; H0329 Zsolt 58:10 (`bramble`) „tövisbokor”; H8047 Jer 19:8 (`a waste`) „pusztaság”. A glosszatáblától eltérő, de a vershez illő: H4288 „romlás”, H4072 „bukás”, H6563 „rablás”, H7701 „pusztítás”. |
| DT-F283b: (e) névelő | OK | – | „az” a 13 magánhangzós kiejtés előtt (ávad, anathema, afthartosz, olethrosz, álá, akanthinosz, ásúkím, anathematidzó, ásak, ara, átád, oská, iccávón); máshol „a”. |
| DT-F283c („ábad” → „ávad”) | OK | `adat/olvasoi_indoklasok.tsv:33` | A diff `33cd40dc38a5` sora; a lapon `…f283_uj…:698`. |
| DT-F283d | OK | `dontesek/uj/f283-indoklas-olvasoi.md:4` | Mind a 64 sor `dontes_ref` mezőjében. |
| A1 | OK | `adat/olvasoi_indoklasok.tsv` | Mind a 65 sor provenienciája `scope=manual`. |
| A2 | ELTÉRÉS | `F283_INDOKLAS_OLVASOI_BRIEF.md:10,16`; `naplok/F283_kerdes.md:3` | A head-en a brief `allapot: dontesre_var`, a `kovetkezo` a jóváhagyásra vár, a kérdésfájl `var`, pedig a DT-F283d megszületett és a sorok készen állnak. |
| A3–A5 | OK (nem érintett) | – | A diff nem hoz párhuzamot, Remez/Sod réteget vagy nevesített tanítót. |
| A6 | OK | – | E12–E15: 0 találat. |
| kapu: Strong-minta | OK, megjegyzéssel | `eszkozok/lapgen/bemenet/olvasoi_indok.py:34` | A `/szo/H6089` link nem riaszt, a `<sup>H6089</sup>` és a `H6093a` igen, a „HF49” nem. Az 1–2 jegyű, nem nullával kitöltött Strong (`H8`, `G26`) átmegy; ez a brief `[HG]\d{3,4}` mintáját követi. |
| kapu: többes szám | ELTÉRÉS | `eszkozok/lapgen/bemenet/olvasoi_indok.py:35`; `eszkozok/teszt_f283_indoklas.py:81` | L. lent. |
| lista 1: törölt sorok | OK | – | 0 törölt, 1 módosított (`33cd40dc38a5`). |
| lista 2: lefedettség | OK | `adat/jeloltek.tsv:736–804` | A forrásban 59 Strong-számos vagy belső szavas szöveg van; mind kapott sort. A 768, 774, 775, 783. sor korábbi (DT1111/DT1113) alakot visel. |
| lista 3: a nulla-diff hatóköre | OK | – | Nulla: `adat/jeloltek.tsv`, `lexikon/`, az `eszkozok/lapgen/` többi fájlja. Nem nulla: a helyben generált HAMART-próbalap (`git diff --no-index --numstat`: 161+/159−). A repó kiadott HAMART-lapja a próbalaptól eleve eltér (1414/1406), tehát a mérés a próbalapra szól. |
| lista 4: táblák sorszáma | ELTÉRÉS (napló) | `adat/olvasoi_indoklasok.tsv` | `git diff --numstat base..head -- 'adat/*.tsv' 'konkordancia/*.tsv'`: csak ez a tábla, Δ = +64 (≥ 10); más tábla Δ = 0. Egyben álló bontási napló nincs: a mintaív 61 szöveget bont, a +3 a DT-F283a-ban áll, a `naplok/F283_jelentes.md` nincs a diffben. |
| lista 5: ⛔ pontok | NEM ELLENŐRIZHETŐ (3. lépés) · OK (kiadott lap) | – | A mintaív commitja 10:13:31, a soroké 10:19:23; hogy a „Igen, mehet” a kettő között érkezett-e, a repóból nem látszik. A kiadott lap nem változott. |
| dokumentáció | ELTÉRÉS | `adat/SEMA.md:2736–2741` | A 2.74 „Kapuk” felsorolása nem említi az új kaput (Strong-szám, egyversű többes szám). |

**Az ELTÉRÉS-ek súly szerint**

1. **E46: a `TERKEP.md` elavult (magas).** A brief szerint az `eszkozok/lapgen/` más fájlja nem változhat, az E46 viszont a térkép újragenerálását kéri. Ezt a határt az integrátornak kell eldöntenie.
2. **3Móz 22:25, hash `0d05c574abcc`: rossz homonima (közepes; olvasói tartalom).** A sor „מִשְׁחַת (mischat, „romlottság”)”. A `TAHOT_kivonat.tsv` szerint a versben `מָשְׁחָת` („corruption”, TBESH `H4893b`) áll; a `מִשְׁחַת` a `H4893a` („mutilation”, Ézs 52:14). A szótári alak és a kiejtés az a-változaté, a jelentés a b-változaté. Ez a mintaív 1. példája is (`naplok/F283_MINTAIV.md:37`), vagyis a jóváhagyott minta hordozza.
3. **Zsolt 35:8, hash `0c847491977f`: rossz homonima (közepes; olvasói tartalom).** A sor „שׁוֹא (só, „pusztulás”)”. A TAHOT szerint a versben kétszer `שׁוֹאָה` („devastation”, `H7722b`) áll; a `שׁוֹא` (`H7722a`, „ravage”) csak a Zsolt 35:17-ben. A jelentés a b-változaté, az alak és a kiejtés az a-változaté.
4. **A többes szám kapuja szűkebb, mint a brief szövege (közepes).** Csak három fordulatot fog: „ezekben a versekben”, „e versekben”, „bennük”. Egyversű soron átmegy „a versekben nem áll”, „a versek nem tartoznak”, „egyik versben sincs”; a teszt 81. sora ezt elvárt viselkedésként rögzíti. Így a forrásmondat második fele („a motívum saját szava a versekben nem áll…”) egyversű soron ma is átmenne.
   - A fordított irányt (egyes szám csoportsoron) a kapu nem nézi; l. az 5. tételt.
   - Ha egy szöveg egyversű és csoportsorban is áll, a többes szám megengedett.
   - Verstartományos igehely (pl. `5Móz 9:26-27`) összesítő előtag nélkül egyversűnek számít. Ez hamis riasztást adhat; a mai adaton nincs ilyen.
5. **Péld 15:19 és Mik 7:4, hash `7eb00fcea0d9`: egyes szám kétversű csoportsoron (alacsony–közepes; olvasói tartalom).** A sor „ezekben a versekben … Ez a vers egy másik Károli-szó keresésében is előkerül.” A lapon `…f283_uj…:757`: „(j) (u) … (k) (l) (o)”. Nem derül ki, melyik versre szól. A forrás (`adat/jeloltek.tsv:781`) is így áll, az átírás hű, de a hiba a lapra kerül.
6. **A2: a brief fejléce és a kérdésfájl állapota elavult; a +64 sorhoz nincs egy helyen álló bontási napló (alacsony).** A bontás a táblázat DT-F283a sorában áll; a jelentésbe kell kerülnie.
7. **A `SEMA.md` 2.74 kapuleírása nem frissült (alacsony).**

**Megfigyelések, nem számolt tételek**

- **Mt 7:16 (`…f283_uj…:805`, hash `55f848b150a6`, DT1113):** a lapon ez az egyetlen sor, amely a régi „„tövis”-csoport szava (tövis)” fordulatot viseli. Az M1 (3) ezt a többi 55 sorban lecserélte. Kívül esik a 64 soron; a mérőszkript nem látja.
- **M4 (`79a549fce8c8`):** a „qalal” kiejtés a forrásból jön, nem a gépi szabályból. A mintaív szó szerint így hagyta jóvá.
- **Bír 2:3 (`…f283_uj…:727`):** a generátor előtagjával együtt a mondat ismétel („Más szó áll a versben, nem a motívum lexémája: … szó áll a versben, de nem a motívum héber szavát fordítja: a versben…”). A „lexémája” előtag a generátoré, nem e diffé; a kizárt-tábla kb. 60 sorában áll.

### Az 1. ellenőrzés kiegészítése (az ellenőr háttérfutása után)

Kiegészítés a fenti jelentéshez: a háttérben futó teszt lezárult, így a „tesztek” sor nyitott része lezárható. A tételszám nem változik (ELTÉRÉS: 7 tétel).

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| tesztek: `teszt_futtat.py --diff` | OK | `eszkozok/teszt_futtat.py` | `python eszkozok/teszt_futtat.py --diff f79136341628cee168d2a05694fb8e4a33303029` → kilépési kód 0. A lassú `teszt_szintek.py` is lefutott (175,6 mp, zöld), mert a diff az `adat/` alatt változtat. A futás négy ismert helyi bukást jelez, amelyet maga a futtató nem számít bukásnak, mert a main-en is buknak: `teszt_angol_javitott.py`, `teszt_bdb_vers_jelentes.py`, `teszt_blokkfej.py`, `teszt_pilot_aranymintaval.py`. Azt, hogy ezek a main-en valóban buknak, nem ellenőriztem külön. |

A másik két nyitott pont változatlan: a héber kiejtés gépi (`kiejt()`) összevetése és az E28 HAMART-ága továbbra is NEM ELLENŐRIZHETŐ.

## 3. Javítókör (1. kör, `[elteres_kor 1/2]`)

*A javítókört az utód végezte (claude-opus-5-5; az előd a kontextus-plafonnál átadott, `naplok/F283_atado.md`). A besorolás az integrátoré: a DT-F283e és a DT-F283f, valamint az indító üzenet. Szint: `teljes` (K = 2); egy javítókör volt a cél.*

| tétel (1. ellenőrzés) | besorolás | mit tettünk | commit |
|---|---|---|---|
| 1. E46, `TERKEP.md` | mechanikus (DT-F283e (1)) | `python eszkozok/lapgen_terkep.py --ir` | F283.6 |
| 2. 3Móz 22:25, rossz homonima | mechanikus | מִשְׁחַת (mischat) → מָשְׁחָת (máschát), H4893b; a mintaívben egy sor a talált hibáról | F283.5, F283.8 |
| 3. Zsolt 35:8, rossz homonima | mechanikus | שׁוֹא (só) → שׁוֹאָה (sóá), H7722b | F283.5 |
| 4. a többes-szám kapu szűk | tartalmi (DT-F283e (3)) | **elvetve**: a TEREMT-lapon a „A tehóm és az ἄβυσσος a versekben nem áll” mondat a kizárt-tábla közös (b) lábjegyzetébe kerül, amelyet csoportsorok (1Móz 2:21: 6, 3Móz 13:3: 15 vers) is hivatkoznak, ezért a lapon a többes szám helyes; egy szövegszintű kapu ezt nem látja, és a 4 DT1111-sort, valamint 8 további egyversű TEREMT-indoklást tévesen buktatná | – |
| 5. Mik 7:4 + Péld 15:19, „Ez a vers” | tartalmi (DT-F283f) | l. a következő tételt; a csoportsoron „A Mik 7:4-ben …” | F283.12 |
| 6. A2: brief, kérdésfájl, bontás | mechanikus | a kérdésfájl állapota `eldöntve`; a brief fejléce; a bontás a Zárásban | F283.9, F283.10, ez a commit |
| 7. SEMA 2.74 | mechanikus | egy bekezdés az olvasói kapuról | F283.7 |
| megfigyelés: Mt 7:16, DT1113-sor | mechanikus (DT-F283e (2)) | „„tövis”-csoport szava (tövis)” → „„tövis” szócsaládjába tartozó szó” | F283.5 |

**Külön tétel: a „másik csoport” záró mondata hamis volt (talált hiba, DT-F283f).** A jóváhagyott M1-minta öt sorában ez állt: „Ez a vers egy másik Károli-szó keresésében is előkerül.” A blokklista (`naplok/F123_teljesseg_HAMART-001_blokkok.tsv`) szerint azonban a másik csoport mind az öt esetben ugyanaz a Károli-szó, csak más héber/görög szóval. Az integrátor jóváhagyta az új alakot, és a másik szó mind az öt versben ott áll:

| sor | a másik csoport | a szó a versben (TAHOT/TAGNT) | új záró mondat |
|---|---|---|---|
| 4Móz 33:55 (`6dc9594f3491`) | tövis\|H7899 | שֵׂךְ | „A versben a „tövis” szócsaládnak egy másik héber szava is áll.” |
| Ez 2:6 (`171ef8a95332`) | tövis\|H5621 | סָרָב | ugyanez |
| Jer 22:17 (`229dd6ee6883`) | erőszak\|H6233 | עֹשֶׁק | „A versben az „erőszak” szócsaládnak egy másik héber szava is áll.” |
| Mik 7:4 csoportsor, Péld 15:19-cel (`7eb00fcea0d9`) | tövis\|H4534 | מְסוּכָה | „A Mik 7:4-ben a „tövis” szócsaládnak egy másik héber szava is áll.” |
| Mt 11:12 (`fab76b7f0d52`) | erőszak\|G0973 | βιαστής (minden kritikai kiadásban) | „A versben az „erőszak” szócsaládnak egy másik görög szava is áll.” |

Elmaradt mondat nincs. A Jer 22:17 és a Mt 11:12 sorában a saját szócsalád neve áll, nem a „tövis”.
`scope=a négy héber és az egy görög vers, a másik csoport Strong-száma | forras=konkordancia/TAHOT_kivonat.tsv, konkordancia/TAGNT_kivonat.tsv, kulcs szerint (split('\t')) | ts=2026-12-09`

**Az M1-szótári alakok újranézése.** Mind az 54 M1-sort, a DT-F283c-sort (ávad) és a Mt 7:16-sort összevetettem a sor versének (csoportsornál a csoport minden versének) TAHOT/TAGNT-szótövével, a TBESH/TBESG bővített számával és a gépi kiejtéssel (`heber_kiejtes.kiejt`, `kiejtes.atir`). Csak a két ismert homonima tért el. Az ellenőr „NEM ELLENŐRIZHETŐ” héber kiejtése ezzel gépileg is lezárult: mind a 41 héber alak egyezik a `kiejt()` kimenetével, a 15 görög a `kiejtes.atir()`-ével.
`scope=adat/olvasoi_indoklasok.tsv HAMART-001 M1-sorai (56) × jeloltek.tsv hash → igehely, F123-blokklista | forras=TAHOT_kivonat.tsv, TAGNT_kivonat.tsv, TBESH.txt, TBESG.txt, heber_kiejtes.kiejt, kiejtes.atir | ts=2026-12-09`

**Mérés a javítás után** (`~/.pardes/f283_uj2/lexikon`, a gép sorában, 74 mp; mérőszkript: `meres.py`, a csoport közös jegyzetmappájában):

| lap | HF49 | HF89 | HF52 | a régi kapuk találata |
|---|---|---|---|---|
| HAMART-001 | 59 → 0 | 31 → 0 | 1 → 0 | 102 → 43 |
| TEREMT-001 | 0 → 0 | 0 → 0 | 0 → 0 | 28 → 28 |
| ISTENTISZT-001 | 0 → 0 | 0 → 0 | 0 → 0 | 33 → 33 |

A HAMART-lap az előző mérés óta (`f283_uj`) csak a javított sorokban és a lábjegyzetbetűkben változott. A régi (o) lábjegyzet („Ez a vers…”) megszűnt, mert az öt új mondat soronként más, ezért a betűk eggyel lejjebb tolódtak (indoklás-sor: 277 → 276). A TEREMT- és az ISTENTISZT-lap tartalma bájtra azonos (`git diff --no-index`, a `ts=b:` jelölőn kívül 0 sor).
`scope=három próbalap TUDOMANYOS | forras=lapgen_gyors_proba.py az ág 66cfad2c-jén → ~/.pardes/f283_uj2/lexikon; meres.py | ts=2026-12-09`

## Zárás

- **Bontás (DT-F283a):** 64 új B76-sor, mind HAMART-001: M1 54, M2 5, M3 4 (a Bír 2:3 és a három csoportsor: romlás 86, erőszak 11, átok 15 vers), M4 1. Ezen felül két javított régi sor: a DT1055 2Móz 10:7-sora (DT-F283c) és a DT1113 Mt 7:16-sora (DT-F283e (2)).
- A `jeloltek.tsv`, a `lexikon/` és a kiadott HAMART-lap nem változott.

## 4. Független ellenőrzés — 2. ellenőrzés

ELTÉRÉS: 1 tétel

**Brief:** `F283_INDOKLAS_OLVASOI_BRIEF.md` · **tartomány:** `4def31ba..a381449be12339bc60eb7ba6aa572f60e07d5412` (F283.5–F283.13, 9 commit) · **szint:** `teljes` (`python eszkozok/feladatok.py szint 283` → `SZINT #283 teljes 2 kör`)

Három dolog nem zárult le: a `kiejt()` nem futott (fájlt nem írhatok, a modulnak nincs parancssori belépője), a head-re nincs CI-futás, és az E28 HAMART-ága nem futott. A generált lapot és a helyben mért próbalapokat nem olvastam.

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 0. modell | OK | `.claude/agents/fuggetlen-ellenor.md:5` | Kért: `fable`; tényleges: `claude-fable-5-2`. A menet: `git log --format='%h %(trailers:key=Co-Authored-By,valueonly)' 4def31ba..a381449b` → mind a 9 commit „Claude Opus 5.5”; a jelentés javítókör-szakasza „claude-opus-5-5”; a brief `modell: opus`. A táblában nincs `modell` oszlop. |
| 3. CI | NEM ELLENŐRIZHETŐ | – | `gh run list --commit a381449b… --json …` → `[]`, és `gh run list --branch claude/f283-indoklas-olvasoi` → `[]`. Helyben futtattam: `PARDES_E28_CSAK=NINCS-000 python eszkozok/ellenorzes/futtat.py --valtozott <a 8 fájl> --diff-alap 4def31ba --diff-fej a381449b` → kilépési kód 0, HIBA 0. |
| CI: E46, E26, E27, E16 | OK | `eszkozok/lapgen/TERKEP.md` | Ugyanaz a futás: E46 0 találat (az 1. ellenőrzésben HIBA volt), E26 0, E16 0, E12–E15 0, E29 0. E27 45 és E25 2, E34 13, E36 1 JELENTÉS, a mutatott sorok egyike sem a diff fájlja. Külön „K6 idézet-kapu” nevű szabály a kimenetben nincs. |
| CI: E28 | NEM ELLENŐRIZHETŐ | – | „szűkítve (PARDES_E28_CSAK=NINCS-000); kihagyva: HAMART-001”. A diff HAMART-sorokat érint, de lapot nem generáltam (a gépen egyszerre egy lapgen-futás mehet); a „kiadott lap őrzése” ág így nem futott. |
| 1. ell. 1. tétel: E46, `TERKEP.md` | OK | `eszkozok/lapgen/TERKEP.md:125` | A diff 1 sor: `egyversu(), olvasoi_hibak()` bekerült; E46 zöld. Felhatalmazás: DT-F283e (1). |
| 1. ell. 2. tétel: 3Móz 22:25, `0d05c574abcc` | OK | `adat/olvasoi_indoklasok.tsv:53` | `python eszkozok/lekerdez.py scan H4893 --szakasz "3Móz 22:25"` → n=1. Grep `H4893` a `konkordancia/TAHOT_kivonat.tsv`-ben: `:69506` szótő `מָשְׁחָת` („corruption”), az Ézs 52:14 (`:342030`) `מִשְׁחַת`. `TBESH.txt:6603` H4893b `מָשְׁחָת`. A tábla sora kódpontra ezt viseli (Grep `\x{05DE}\x{05B8}\x{05E9}[\x{05B0}\x{05C1}]{2}\x{05D7}\x{05B8}\x{05EA} \(máschát` → 1 találat). |
| 1. ell. 3. tétel: Zsolt 35:8, `0c847491977f` | OK | `adat/olvasoi_indoklasok.tsv:92` | `scan H7722 --szakasz "Zsolt 35:8"` → 1 igehely, 2 előfordulás; `TAHOT_kivonat.tsv:292417,292428` szótő `שׁוֹאָה`; `TBESH.txt:10422` H7722b. A tábla sora kódpontra egyezik (Grep `\x{05E9}\x{05C1}\x{05D5}\x{05B9}\x{05D0}\x{05B8}\x{05D4} \(sóá` → 1). |
| a két homonima kiejtése a `kiejt()` szerint | NEM ELLENŐRIZHETŐ | `eszkozok/heber_kiejtes.py:99–231` | Futtatás nem volt. A kódot kézzel követve: `מָשְׁחָת` → „máschát” (a kámec á, a sevá hosszú magánhangzó után meteg nélkül néma, 206–207. sor), `שׁוֹאָה` → „sóá” (holam male, szóvégi néma hé). Mindkettő egyezik a táblával, de ez kódolvasás, nem kimenet. A jelentés „mind a 41 héber alak egyezik” állítását nem igazoltam. |
| 1. ell. 4. tétel: többes-szám kapu | OK (elvetve, döntéssel) | `dontesek/uj/f283-indoklas-olvasoi.md:5` | DT-F283e (3) eredménye „elvetve”, indokkal. A kapu kódja a tartományban nem változott (`git diff --numstat`: nincs `.py`). Az indok ténybeli alapját (a TEREMT-lap közös lábjegyzete) nem néztem: generált lap. |
| 1. ell. 5. tétel: Mik 7:4-csoportsor | OK | `adat/olvasoi_indoklasok.tsv:78` | „A Mik 7:4-ben a „tövis” szócsaládnak egy másik héber szava is áll.” `scan H4534 --szakasz "Mik 7:4"` → n=1; `--szakasz "Péld 15:19"` → n=0. A mondat a jó verset nevezi meg. |
| 1. ell. 6. tétel: A2 | OK | `F283_INDOKLAS_OLVASOI_BRIEF.md:10,16`; `naplok/F283_kerdes.md:3`; `naplok/F283_jelentes.md` „Zárás” | `allapot: megallt`; `kovetkezo: "Te: [elteres_kor 1/2] /elteres 283 — újraellenőrzés függ: 2. ellenőrzés"`; a kérdésfájl `eldöntve`; a bontás a Zárásban (M1 54, M2 5, M3 4, M4 1 = 64). |
| 1. ell. 7. tétel: SEMA 2.74 | OK | `adat/SEMA.md:2740–2745` | A bekezdés egyezik a kóddal: `olvasoi_indok.py:34` `[HG]\d{3,4}[a-zA-Z]?`, a `/` előtag kizárva; `:35` „ezekben a versekben\|e versekben\|bennük”. |
| DT-F283f: a másik csoport ugyanaz a Károli-szó, más Strong-számmal | OK | `naplok/F123_teljesseg_HAMART-001_blokkok.tsv:1379–1380, 1406–1407, 1418–1419, 1444–1446, 1449–1450` | Grep az öt igehelyre: tövis\|H6796 + tövis\|H7899; tövis\|H5544 + tövis\|H5621; erőszak\|H4835 + erőszak\|H6233; tövis\|H2312 (Mik 7:4, Péld 15:19) + tövis\|H4534 (csak Mik 7:4); erőszak\|G0971 + erőszak\|G0973. |
| DT-F283f: a másik szó áll a versben | OK | `konkordancia/TAHOT_kivonat.tsv:96063, 381861, 358176, 427261`; `TAGNT_kivonat.tsv:5921` | `scan H7899 --szakasz "4Móz 33:55"`, `H5621 "Ez 2:6"`, `H6233 "Jer 22:17"`, `H4534 "Mik 7:4"`, `G0973 "Mt 11:12"` → mind n=1. Szótövek: שֵׂךְ, סָרָב, עֹשֶׁק, מְסוּכָה, βιαστής (NA28+…+Byz). |
| DT-F283f: a mondat alakja | OK | `adat/olvasoi_indoklasok.tsv:56, 64, 70, 78, 80` | Grep `szócsaládnak egy másik (héber\|görög) szava is áll\.\t` → 5. „a „tövis”” háromszor, „az „erőszak”” kétszer, „görög szava” csak a Mt 11:12-n. A régi mondatra (`Károli-szó keresésében`) 0 találat. A `dontes_ref` mind az ötön `DT-F283d · DT-F283f`. |
| DT-F283f: a mondat tartalma a Károli-szöveg szerint | ELTÉRÉS | `adat/olvasoi_indoklasok.tsv:56, 64, 70` | L. lent. `python eszkozok/lekerdez.py karoli "<vers>"` az öt versre, és `scan H7899` / `H5621` → 1–1 előfordulás az egész Bibliában. |
| DT-F283e (2): Mt 7:16, `55f848b150a6` | OK | `adat/olvasoi_indoklasok.tsv:36` | „„tövis”-csoport szava (tövis)” → „„tövis” szócsaládjába tartozó szó”; a mondat többi része változatlan. A proveniencia bővült, `ts` 12-07 → 12-09, `dontes_ref` + `DT-F283e`. A „-csoport szava” már csak ennek a sornak a proveniencia-oszlopában áll (Grep → 1, `:36`). |
| más sor a táblában | OK | `adat/olvasoi_indoklasok.tsv` | `git diff --numstat 4def31ba..a381449b` → 8+/8−; a diff 8 hash-e pontosan a megnevezett nyolc. |
| G: `jeloltek.tsv`, `lexikon/` változatlan | OK | – | `git diff --numstat 4def31ba..a381449b -- adat/jeloltek.tsv lexikon 'adat/*.tsv' 'konkordancia/*.tsv'` → csak `olvasoi_indoklasok.tsv`. `git diff --numstat origin/main...a381449b` ugyanarra → csak ez a tábla, 66+/2−. |
| G: HF49 és HF89 = 0; a régi kapuk találata nem nő | NEM ELLENŐRIZHETŐ | `naplok/F283_jelentes.md` „Mérés a javítás után” | A számok (59 → 0, 31 → 0, 102 → 43) helyben generált próbalapokon, a repón kívüli `meres.py`-jal készültek; nem mértem újra. |
| G: a kapu elbuktatja a Strong-mintát | OK | `eszkozok/teszt_f283_indoklas.py` | `python eszkozok/teszt_f283_indoklas.py` → `Ran 9 tests … OK`. |
| tesztek | OK | `eszkozok/lapgen/tesztek/teszt_olvasoi_indok.py` | `cd eszkozok/lapgen/tesztek && python -m unittest teszt_olvasoi_indok` → `Ran 12 tests … OK`. A `teszt_futtat.py --diff` nem futott: a tartomány nem érint `.py` fájlt. |
| A1 | OK | `adat/olvasoi_indoklasok.tsv` | Mind a 8 változott sor `scope=manual`; a TAHOT/TAGNT-állítás lekérdezés-provenienciája a jelentésben áll. |
| A2: a mintaív két „talált hiba” sora | OK | `naplok/F283_MINTAIV.md:38, 48` | Az 1. példa sora (H4893b a 3Móz 22:25-ben, H4893a az Ézs 52:14-ben) egyezik a TAHOT-tal; a 3. példa sora (erőszak\|G0973, βιαστής) a blokklistával és a TAGNT-tal. |
| A2: megfigyelés a briefről | OK, megjegyzéssel | `F283_INDOKLAS_OLVASOI_BRIEF.md:18, 56–61` | Az `ir` mezőben nincs `adat/SEMA.md` és `eszkozok/lapgen/TERKEP.md`, pedig a javítókör írta őket (DT-F283e (1), illetve az 1. ellenőrzés 7. tétele alapján). Az 5. Döntésnapló a DT-F283d–f sorait nem viseli. Kapu egyikre sem jelzett. |
| A3–A5 | OK (nem érintett) | – | A diff nem hoz párhuzamot, Remez/Sod réteget vagy nevesített tanítót. |
| A6 | OK | – | E12–E15: 0 találat a helyi futásban. |
| lista 1: kiszűrt vagy törölt sorok | OK | – | 0 törölt, 0 új, 8 módosított: 2 homonima, 5 záró mondat, 1 M1-egységesítés. |
| lista 2: lefedettség | OK | – | A kért 8 hash mind a diffben; a régi záró mondat 5 sorból 5-ben cserélve, a forrásban is 5 ilyen szöveg van (Grep `teljes keresés egy másik csoportjában` az `adat/jeloltek.tsv`-ben → `:756, 764, 770, 781, 784`). |
| lista 3: a nulla-diff hatóköre | OK | – | Nulla: `adat/jeloltek.tsv`, `lexikon/`, minden `.py`, minden más tábla. Nem nulla: 8 táblasor, `TERKEP.md` 1 sor, `SEMA.md`, a brief, a döntésfájl és három napló. A helyben generált próbalapokra nem terjed ki. |
| lista 4: táblák sorszáma | OK | `adat/olvasoi_indoklasok.tsv` | A tartományban minden tábla Δ = 0. A main-hez képest csak ez a tábla: +64 (≥ 10); a bontás a jelentés Zárásában áll. |
| lista 5: megállási pontok | OK (kiadott lap) | – | A `lexikon/` nem változott. A 3. lépés megállása a tartomány előtti. |

**Az ELTÉRÉS**

1. **A DT-F283f záró mondata három versben csak a blokklista értelmében igaz (alacsony–közepes; olvasói tartalom).** A sor előbb „a Károli „tövis” szócsaládjába tartozó szót” mond, a záró mondat pedig azt, hogy a szócsaládnak „egy másik héber szava is áll” a versben. A Károli-szöveg szerint a másik szót ott nem a szócsalád szava fordítja:
   - **4Móz 33:55** (`6dc9594f3491`): „szálkákká lesznek a ti szemeitekben, és tövisekké a ti oldalaitokban”. A שֵׂךְ (H7899) a „szálka”, a „tövis” a צָנִין. A H7899 egyetlen bibliai előfordulása ez, vagyis a Károli sehol sem fordítja „tövis”-szóval.
   - **Ez 2:6** (`171ef8a95332`): „bogácsok és tövisek”. A סָרָב (H5621) a „bogács”; ez is egyetlen előfordulás.
   - **Jer 22:17** (`229dd6ee6883`): „ragadozásra és erőszak elkövetésére”. Az עֹשֶׁק (H6233) a „ragadozás”.
   - A **Mt 11:12**-ben („erőszakoskodnak … az erőszakoskodók”) és a **Mik 7:4**-ben („tövisbokor” = מְסוּכָה) a mondat a Károli-szöveg szerint is igaz.

   A sorok szó szerint követik a döntés szövegét, tehát ez nem a végrehajtás hibája: a döntés „ugyanaz a Károli-szó” előfeltevése a gépi blokklistára áll, a fordításra három versben nem. Az integrátornak kell eldöntenie, hogy a mondat így maradhat-e.

**Megfigyelés, nem számolt tétel**

- **Mik 7:4, a `7eb00fcea0d9` sor főmondata** (a tartományban nem változott): „a Károli „tövis” szócsaládjába tartozó szó ezekben a versekben a חֵדֶק szót fordítja”. A Mik 7:4-ben a Károli a חֵדֶק-et „tüske”-nek adja, a „tövisbokor” a מְסוּכָה. A főmondat így csak a Péld 15:19-re („tövises sövény”) áll biztosan. A forrás (`adat/jeloltek.tsv:781`) is így szól.

## 5. A 2. ellenőrzés tételének javítása (DT-F283g; új ellenőrzés nélkül, K = 2 kimerült, az integrátor döntése)

- A 4Móz 33:55, az Ez 2:6 és a Jer 22:17 sorában a DT-F283f záró mondata elmarad (a másik héber szót a Károli „szálka”, „bogács”, „ragadozás” szóval fordítja); a Mik 7:4 és a Mt 11:12 sorában marad. A három sor főmondata a Károli szerint igaz (צָנִין „tövisek”, סַלּוֹן „tövisek”, מְרוּצָה „erőszak”).
- A Mik 7:4 + Péld 15:19 csoportsor főmondata a két versre külön szól (az ellenőr megfigyelése): „a Károli „tövis” szócsaládjába tartozó szó a Péld 15:19-ben („tövises sövény”) a חֵדֶק (chédek, „tüskebokor”) szót fordítja; a Mik 7:4-ben ugyanezt a szót „tüske” fordítja, a szócsalád szava („tövisbokor”) ott egy másik héber szót ad vissza. …” A חֵדֶק jelentése „tövisbokor” → „tüskebokor”, hogy ne ütközzön a Mik 7:4 „tövisbokor”-ával; a régi záró mondat a főmondatba olvadt.
- A csoportépítési ok forrásszintű: N-F283a (`nyitott/uj/f283-indoklas-olvasoi.md`).
`scope=4Móz 33:55, Ez 2:6, Jer 22:17, Mik 7:4, Péld 15:19, Mt 11:12 | forras=lekerdez.py karoli (Karoli_1908.tsv), TAHOT_kivonat.tsv | ts=2026-12-09`
- Az integrátor átnézése után két szóváltozás a Mik 7:4-csoportsoron (új ellenőrzés nélkül, az integrátor döntése): a חֵדֶק jelentése „tüskebokor” → „tövis” (az `adat/glosszak_heber_hu.tsv` fő glosszája, H2312; a „tövisbokor” csak Károli-szóként marad), és „ugyanezt a szót „tüske” fordítja” → „Károli ugyanezt a szót „tüske” szóval fordítja”.
- PR: #1135 (draft, `[ELLENŐRZŐ]`). A VPS teljes `push_elott` (lapgen-tesztsor) a `/home/biblialex/f283_proba2` worktree-ben, a végleges adat-fejen (`ed59e465`) a gépsorban vár; az eredménye a PR-ba kerül. A merge az integrátoré.
- A VPS teljes `push_elott` (ed59e465): 2 HIBA. (1) F244: a jelentés első sorában a helyőrző végleges száma (DT1123 → DT1123), javítva. (2) A lapgen-tesztsor 940 tesztjéből 1 új bukás: `teszt_kapuk.CsupaszStrong.test_minden_tetel_elofordul_a_mintalapokon`. Az `alakosztaly.ISMERT_CSUPASZ_STRONG` A- (H6093) és B-tételei (`_B_STRONGOK`) az F283 soraival a mintalapról eltűntek. A DT-F283h szerint törölve, az F273 mintájára; a `teszt_kapuk.py` két próbája a megmaradt D-tételre íródott át; a main befésülve (F283.21).
- VPS (a5d19a23): a lapgen-tesztsor RENDBEN, nincs új bukás (2714 mp); a két HIBA (E26 helyőrző) a main befésülésével és a `helyorzo_atiras.py --ir`-rel javítva (3dd2bcf0). Helyben `push_elott --gyors`: 0 HIBA. VPS (3dd2bcf0) `push_elott --lepes "F282 élő hibahelyek"`: RENDBEN.
- F282-mérce (`lapgen_helyszam.py`, élő helyek, a main táblája → az ág lapjai): HAMART-001 összes 129 → 66; ebből az indoklás-mező 75 → 13 (S2 33 → 2, S3 38 → 8, S4 4 → 3). A várt 82-höz képest a csökkenés 62; a maradék 13 hely más hibafajta, ennek a vizsgálata az integrátornál.
`scope=HAMART-001 TUDOMANYOS | forras=lapgen_helyszam.py --lapok ~/.pardes/helyszam/f283_proba2_e1f34f40 (VPS, 3dd2bcf0) × adat/lapgen_helyszam.tsv (main) | ts=2026-12-09`
