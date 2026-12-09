# F283 — jelentés: a kizárt helyek indoklásának olvasói alakjai (B76)

**A szerkesztő szava:** „A javaslat szerint megyünk tovább. Te készítesz el minden feladat briefet. És inditod el őket. Párhozamosan ha lehetséges.” — a mért eredmény: a módszerváltás 2. lépése (DT-F241y) kész. A három próbalapon a kizárt helyek indoklásában lapsoronként mérve: HAMART-001-en HF49 59 → 0, HF89 31 → 0, HF52 1 → 0. TEREMT-001: 0 → 0, ISTENTISZT-001: 0 → 0 (mindhárom fajtában).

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
