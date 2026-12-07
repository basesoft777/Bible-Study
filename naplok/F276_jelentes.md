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
A sablonszöveg-változás a lapgen-tesztsor nélkül megy át; ha egy sablonsor szövege olyan kódutat tör el, amelyet csak a tesztsor lát (nem az osztálykapu, nem a visszaesés-kapu), az a PR végső teljes kapujáig rejtve marad. **Pontosítás (a független ellenőr 1. tétele alapján):** a csak szöveges sablon-PR-on a lapgen-tesztsor *semmilyen* módban nem fut, a végső teljes kapuban és a CI-ben sem (a CI-ben a tesztsor eleve nincs: `ellenorzes.yml`: „csak helyi”); ezt a rést csak az osztálykapu, a sablontábla tesztjei, a visszaesés-kapu és az integrátor lapnézése fogja, a tesztsor a következő lapgen-kódot érintő PR-on bukhat. Ezt a kockázatot az integrátor elfogadta (a szerkesztő D8-as szava, a 27–35 perces megtakarítás ellenében). A bontás szűkít: új, nem deklarált helyőrzőt tartalmazó szöveg nem számít puszta szövegváltozásnak.

## 5. Ellenőrzés
- `push_elott.py --gyors`: 0 HIBA (33b89dd4).
- **Teljes `push_elott.py`** (d0b7d6a5, a kód- és tesztcommit utáni fej): 0 HIBA, a lapgen-tesztsor nem futott (a diff nem érinti a lapot); az új `sablon-osztalykapu` lépés három alépése RENDBEN (2 + 2 + 10 mp).

### Mért idő egy csak dokumentumot érintő PR-on (előtte / utána)
Azonos kísérlet: egy új `naplok/*.md` fájl egyetlen commitban az `origin/main` (af71e4e9) tetején, külön munkapéldányban, `python eszkozok/push_elott.py`, a gép más futása nélkül.
- **Előtte** (a main kódja, F252 sor nélküli teljes kapu): **625 mp (10,4 perc)**, 42 RENDBEN lépés. A gép sorának naplója (`gepsor.py naplo --nap 2`) 2026-12-07-én ugyanezt mutatja: kb. 15 teljes kapu 10,6–18,1 perc, kétszer 8–11 perc sorban állással.
- **Utána** (F276, `csak_dokumentum_pr`): **19 mp**, 7 RENDBEN lépés (gyors próba), 0 HIBA; a kimenet jelzi: a teljes kaput a CI adja, a merge zöld CI-hez kötött.
- A `--ci-egyezes` a gyors úton is fut (0. lépés); `--teljes` a teljes kaput kényszeríti. Tesztek: 1 jó és 9 rossz példa (adat, kód, lexikon, sablon, nem `.md`, törlés/átnevezés, üres diff, más könyvtár `.md`-je, lapot érintő doc-diff).
- **Zöld jegyzés és törlés:** egy dokumentum *törlése* (nem hozzáadás/módosítás) a részleges módban a teljes kaput kéri (a tervezett biztonsági szabály); ezt a menet közben egyszer elszenvedtem (14,8 perc). Nem módosítottam: a törlés hivatkozást törhet.

## Code-review

`/code-review high` a PR-on (négy szög: soronkénti átnézés, eltávolított viselkedés, hívók, `CLAUDE.md`-szabályok), 7 lelet:
1. *important* — a csak szöveges sablon-PR-on a tesztsor sehol nem fut, a jelentés mást állított: **javítva** (a 4. szakasz pontosítása; a kockázat az integrátor elé).
2. *nit* — a gyors út nem futtatta az E18-at a `naplok/F<nn>_jelentes.md` változására: **javítva** (`GYORS_LEKEPEZES`, teszt).
3. *nit* — az `osztalykapu_egyezes` nem vette észre a sima `--kapu` lépés kiesését: **javítva** (külön követelmény, teszt).
4. *nit* — szabályhely-ellentmondás (docstring „soha”, `kovetkezo.md` „PUSH ELŐTT” a kivételt nem említi): **javítva** (a kivétel a `kovetkezo.md`-ben és a docstringben, egy mondatban; a `kovetkezo.md` a brief `ir` listáján kívül van, egy mondat, gépies).
5. *nit* — a `MUNKAMENET.md` nettó hosszabbodás, döntésfájl nincs: **egy sor indokkal elvetve / az integrátorra bízva**: a hosszabbodást a 2. szakasz jelezte; a bővítés az integrátor üzenete, a technikai döntés ebben a jelentésben áll (DT920), `dontesek/uj/` fájlt nem nyitottam.
6. *pre-existing* — az F232 olvasó-tesztek minden részleges futáskor újrafutnak: **nem javítottam** (nem része a feladatnak; külön tétel, ugyanaz a zöld jegyzés minta).
7. *nit* — a `sorban()` gyors ága és a `kapu()` F251-ágai végpontig nem tesztelt: **elvetve**: a doku-PR ágat valós PR-szerű kísérlettel mértem (625 mp → 19 mp), az F251-zöldjegyzés ágat a függvényteszt és a helyi részleges futás (14,8 perc, törlés miatti teljes kapu; majd 19 mp) fedi; integrációs teszt külön tétel lehet.

## Független ellenőrzés — 1. ellenőrzés

*(A `fuggetlen-ellenor` válasza változtatás nélkül; Fable 5.2. A CI a fejre még nem futott. A válasz két részletben érkezett.)*

**ELTÉRÉS: 5 tétel**

**Brief:** `F276_KAPURITKITAS_BRIEF.md` · **Tartomány:** `af71e4e9..650e69fc` (`git diff origin/main...HEAD`; 5 fájl) · **Szint:** teljes

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 0. Modell | OK | `.claude/agents/fuggetlen-ellenor.md:5` | Kért: `fable`; tényleges: Fable 5.2. A menet `modell` nyomai: a jelentés „claude-sonnet-5-5 (kért: sonnet)”, mind a 6 commit trailere `Claude Sonnet 5.5`. |
| 3. CI-jelentés | NEM ELLENŐRIZHETŐ (CI) / OK (helyi) | — | `gh run list --commit 650e69fc…` → `[]`. Helyette `futtat.py --valtozott <5 fájl> --diff-alap af71e4e9 --diff-fej 650e69fc` → 0. E30 1 figyelmeztetés, E34 13 figyelmeztetés (a diffen kívüli `adat/elofordulasok.tsv`). |
| Tesztek | OK | `eszkozok/teszt_push_elott.py` | „Minden teszt zöld”, 200 RENDBEN, 0 HIBA, 54 F276-os sor. Kiegészítés: `teszt_futtat.py --diff af71e4e9` → 0, 633,4 mp; négy ismert helyi bukás a mainen is. |
| G: szövegváltozáson `lapgen_teszt_kell` hamis, paraméterlistán igaz, az osztálykapu fut | OK | `push_elott.py:527-571`, `:1228-1233` | A teszt zöld sorai; a valódi fejléc egyezik a fixture-rel; új/elhagyott helyőrzőt a motor betöltéskor is megfog (`lapgen/szoveg.py:498-510`). |
| (1) a tesztsor kihagyásának hatóköre / `merce_vakfolt` | ELTÉRÉS | `push_elott.py:574-580`, `:1280-1290`; `naplok/F276_jelentes.md:24`; `teszt_szotari_karoli.py:109` | A csak szöveges sablon-PR-on a lapgen-tesztsor semmilyen módban nem fut, a végső teljes kapuban sem; a CI sem (`ellenorzes.yml:565`). A brief és a jelentés 4. pontja mást állít. Konkrét eset: `teszt_szotari_karoli.py:109` szó szerint az `s4.p14.hamis.cim` mondatát várja; a bukás a következő, lapgen-kódot érintő PR-on jön elő. |
| (2) `sablon-osztalykapu` lépés | OK | `push_elott.py:188-189`, `:217`, `:307-308` | Teljes módban mindig fut, részlegesben a tábla, az ismert-lista és az `eszkozok/` változására; `ZOLD_VERZIO` 2 → 3. |
| (2) `osztalykapu_egyezes` | ELTÉRÉS (alacsony) | `push_elott.py:829-831`; `sablon_osztalykapu.yml:32,37,42` | A szövegegyezés részsztring: ha a sima `--kapu` lépés kiesik, az egyezés zöld marad; a megmaradó `--alap` lépés feltételes. Erre nincs teszt. |
| (3) `f251_kell`, `F251` kulcs, `lapgen_helyben_megall` | OK | `push_elott.py:574-590`, `:969-976`, `:1287-1299` | Kikerülést nem találtam. |
| (4) `csak_dokumentum_pr`: téves kikerülés | OK | `push_elott.py:630-638`, `:1014-1022` | Törlés/átnevezés, üres diff, `--alap`, `--reszleges`/`--lepes`, nem `.md`, `DONTESEK.md`/`NYITOTT_FELADATOK.md` (→ E1) és le nem képezett gyökér-`.md` mind a teljes kapura megy. |
| (4) a gyors út helyi lefedése | ELTÉRÉS (közepes) | `push_elott.py:305-306`, `:1085-1093`, `:1224` | Csak `naplok/*.md` változásnál az E18 helyben nem fut (a gyors E18-mintában nincs `naplok/`), pedig az E18 a jelentést olvassa (`feladatok.py:740`). A hiba a CI-ben derül ki. |
| G/D: menetszabály, „egy szabály, egy hely” | ELTÉRÉS | `.claude/commands/kovetkezo.md:68`; `MUNKAMENET.md:344`; `push_elott.py:33` és `:54` | A `kovetkezo.md` „PUSH ELŐTT” változatlanul „a CI-t nem használod kapuként”; az új kód a dokumentum-PR-on a CI-t teszi kapuvá; a docstring önmagával ütközik (33. és 54. sor). Az integrátori bővítésről nincs döntésfájl. |
| G: `MUNKAMENET.md` nettó hosszabbodás | OK (jelzett) | `MUNKAMENET.md:344` | A jelentés 2. pontja maga jelzi. |
| Code-review szakasz | ELTÉRÉS | `naplok/F276_jelentes.md`; `feladatok.py:733-756` | `feladatok.py szint 276` → `teljes 2 kör`; a jelentésben nincs „Code-review” fej (az ellenőri szakasz mentése után E18-HIBA). |
| G: a jelentés első sora | OK / NEM ELLENŐRIZHETŐ | `naplok/F276_jelentes.md:3` | Az alak megvan; a mérésfájl nincs a PR-ban; szúrópróba: #1091: 4 kódfájl (egyezik), #1076: 34 (a mérés 35-öt ír). Az időket nem tudta újramérni. |
| ⛔ megállás 30 perc alatti nyereségnél | NEM ELLENŐRIZHETŐ | `naplok/F276_jelentes.md:8` | A továbbengedő integrátori üzenet a repóban nincs, csak a jelentés állítja. |
| Hatókör („Nincs benne”) | OK | — | Nincs `.github/`, lapgen-fájl vagy `sablon_osztalykapu.py` a diffben. |
| A1, A2 | OK | — | A számok mérésként jelöltek; a 3. pont három nyitott tétele a kód szerint valóban nincs kész. |
| A3–A6 | nem érintett | — | Nincs tartalmi réteg a diffben. |
| Lista 1–4 | OK / nem érintett | — | −17 sor: 14 `push_elott.py`, 2 brief-fejléc, 1 `MUNKAMENET`; adattábla Δ = 0; a 54 új teszt csak a függvényeket fedi, a `sorban()` gyors ágát és a `kapu()` F251-ágát végponttól végpontig nem. |

**Az ELTÉRÉS-ek súlyossági sorrendben:** (1) a tesztsor a csak szöveges sablon-PR-on soha nem fut, miközben a vakfolt-mondat védőhálóként említi; (2) szabályhely-ellentmondás, döntésfájl nincs; (3) a jelentésből hiányzik a „Code-review” szakasz; (4) a dokumentum-PR gyors útján az E18 nem fut a jelentés változására; (5) az `osztalykapu_egyezes` nem veszi észre a sima `--kapu` lépés kiesését. Megjegyzés: a `feladatok.py szint 276` 2 kört ír, a megbízás 1 kört nevezett meg.

### Javítókör (az 1. ellenőrzés után, ugyanebben a menetben)
- (1) a 4. szakasz pontosítva; a kockázat az integrátor elé (l. a lenti zárást); (2) a kivétel a `kovetkezo.md`-ben, a `MUNKAMENET.md`-ben és a docstringben; (3) „Code-review” szakasz fent; (4) `GYORS_LEKEPEZES` E18 + `naplok/F<nn>_jelentes.md`, teszt; (5) külön követelmény a feltétel nélküli `--kapu` lépésre, teszt.
- Újraellenőrzés: a javítókör után új független ellenőr nem futott (takarékosság: egy kör; a maradékról az integrátor dönt); helyi teljes kapu a javítás utáni végső fejen: l. lent.
