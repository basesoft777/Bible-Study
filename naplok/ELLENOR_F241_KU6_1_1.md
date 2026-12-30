ELTÉRÉS: 3 tétel

**Független ellenőrzés — 1. ellenőrzés, F241-KU6.1.** Forrás: `naplok/KU6_1_meres/FELADAT_MINIMAX_2_2026-12-29.md`, `dontesek/uj/f241-minimax-dontes-hivatkozas-2.md` és a kapitány (a)–(c) feltétele.
Tartomány: `dbdeb89258303615506de3caa238c919d583ae24..40cffde2f5d7e2ca8502a72ef0feb8246aede1b1` (9 commit, 51 fájl). Szintet a bemenet nem adott; `teljes` szerint néztem.
Tényleges modell: `claude-opus-5-6`; a kért modell `opus`: egyezik.

A rontáspróbák saját ideiglenes ritka klónban futottak: `C:/Users/bases/.pardes/claude-tmp/claude/s/291379313552/scratchpad/proba`; szkriptek mellette: `ast_tok.py`, `ront.py`, `ront2.py`, `minta.py`, `nfugg.py`. A munkafa végig tiszta, a feje `40cffde2f`.

## Válasz a négy kérdésre
1. **A (b) feltétel teljesül.** 40 lapgen-fájl, 80 eltérő sor, mind a `def` kezdősorának végére fűzött `  # ok: …`. Az AST (sor- és oszlopszámmal), a megjegyzés nélküli tokensor és a sorok száma mind a 40 fájlban azonos.
2. **A kapu a kért eseteket megfogja, de három helyzetben hamisan piros** (1–3. eltérés). Zölden megkerülhető: `NINCS`-csel (szándékos), bármely létező DT említésével a docstringben, és olyan szabályalakkal, amelyet a gépi kiválasztás nem ismer fel.
3. **A mai main (`de182f8c9`) behozása tiszta, és a kapu utána zöld** (475/475). Ha a main új szabályfüggvényt hoz, a kapu név szerint bukik; a nyitott listára nem vehető fel, `# ok:` kell mellé.
4. **A 11 javított sorból 11, a 15 véletlenből 15 helytálló**; ebből öt vitatható.

## Táblázat
| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 0. modell | OK | – | `claude-opus-5-6`; a commitok társszerző-sorai MiniMax-M4, Sonnet 5.6 és Opus 5.6; adattábla `modell` mezője a diffben nincs |
| (b) csak megjegyzés változott | OK | `eszkozok/lapgen/` 40 fájl | `python ast_tok.py`: „fajl 40 … sor 80 rossz 0 NINCS 33”; minden fájl `M`, mód 100644 változatlan |
| (a) a 475 nyitott hiány nem bukik | OK | `eszkozok/ok_hivatkozas_nyitott.tsv` | `python eszkozok/teszt_ok_hivatkozas.py --ci`: „CI: ZÖLD (hivatkozas nelkul 475, listan 475, 0 hiba)”, 5,6 s; 475 egyedi sor |
| (a) új hiány bukik | OK, korláttal | `eszkozok/teszt_ok_hivatkozas.py:964` | új függvény `# ok:` nélkül: exit 1, (a). A korlátot l. „Megkerülés” |
| (c) a lista csak szűkülhet | OK | `teszt_ok_hivatkozas.py:971` | új függvény és kézzel felvett sor: exit 1, (d). Ez csak akkor él, ha a lista már a mainen van; ennél a PR-nál a (d) kimarad, és ezt kiírja |
| átnevezett függvény | OK | – | `_csupasz_kivetel` → `_csupasz_kiv2`: exit 1, (a) és (c) |
| áthelyezett fájl | OK (piros), l. 1. megjegyzés | `teszt_ok_hivatkozas.py:416` | `munkaszo.py` almappába: exit 1, 20 hiba; a hiány 475 → 477 |
| fájl a `tesztek/` alá | OK | – | exit 1, (c): 4 elavult listasor |
| nem létező azonosító | OK | – | `# ok: DT-[nem létező]`: exit 1, (a) és (b); docstringben álló DT-[nem létező]: exit 1, (a) |
| hiányzó / 0 bájtos / csak fejléces lista | OK | – | mindhárom exit 1 |
| jó hivatkozás törlése | OK | – | a két DT871 törölve: exit 1, (a) |
| listán levő függvény `NINCS`-csel, a lista érintetlen | OK | – | exit 1, (c) |
| bekötés a CI-ben | OK | `.github/workflows/ellenorzes.yml:479` | `K31` bekerült a kilépési feltételbe; a job `fetch-depth: 0`-val fut, tehát az `origin/main` ott elérhető |
| bekötés a push előtti kapuban | OK | `eszkozok/push_elott.py:182`, `:1559` | `python eszkozok/push_elott.py --ci-egyezes`: „RENDBEN” |
| önteszt | OK | – | `--onteszt --alap HEAD`: 33 eset, 0 hibás; a CI-be nincs bekötve |
| **lezárt N-tétel** | **ELTÉRÉS 1** | `teszt_ok_hivatkozas.py:333`; `eszkozok/lapgen/bemenet/nyelvi_hatter.py:246` | az N284 kivéve a `NYITOTT_FELADATOK.md`-ből: exit 1, (a) `_alakok` és (b) „N284: nincs a jegyzékben” |
| **a mainhez képest lemaradt ág** | **ELTÉRÉS 2** | `teszt_ok_hivatkozas.py:987` | a main listája 1 sorral szűkebb, az ág érintetlen: exit 1, (d) „a nyitott-lista bovult” |
| **PR-hivatkozás a main behozása után** | **ELTÉRÉS 3** | `teszt_ok_hivatkozas.py:368` | a #1549 előtti ágba behozva a H állapot: exit 1, „#1549: nincs ilyen beolvadt PR” |
| 3. kérdés: a mai main | OK | – | `git merge-tree --write-tree 40cffde2f de182f8c9`: exit 0, ütközés nincs. A kapu az összefésült fán zöld, ág- és CI-szülősorrenddel is; hozzáadott új szabályfüggvénnyel exit 1, (a) |
| 4. kérdés: a javított 11 | OK | l. a lenti táblát | `minta.py`: a függvény és a hivatkozott szöveg egymás mellett; a `NINCS`-ekre `--nyom`, a commitok teljes szövege és `git grep` |
| 4. kérdés: véletlen 15 | OK | l. a lenti táblát | mag: `KU6.1-ellenor-1`, a maradék 69-ből |
| D: DT-F241doz állításai | OK | `dontesek/uj/f241-minimax-dontes-hivatkozas-2.md:1` | 80 sor, 47 hivatkozás, 33 `NINCS`, 475 nyitott: mind egyezik a mérésemmel |
| code-review (`medium`) | lefutott, 4 lelet | – | hármat saját próbával igazoltam (1–3. eltérés); a negyedik (fájláthelyezés) az 1. megjegyzésben |
| A1 | OK | `naplok/KU6_1_meres/jelentes_2026-12-29.md` | a jelentés számaihoz áll `scope/forras/ts` sor |
| A2 | OK | `naplok/F241_KU6_1_gazda_atado_2026-12-29.md` | a 475 függvény valóban nyitott |
| A3–A5 | nem érintett | – | a diffben nincs motívum, lexikon, tanulmány vagy forrás |
| A6 / CI-jelentés | NEM ELLENŐRIZHETŐ | – | az ág nincs pusholva, a fejre nincs CI-futás; a teljes kaput a megbízás szerint nem futtattam |
| lista 1: törölt sorok | OK | – | törölt fájl 0; a 80 lapgen-sor módosítás, nem törlés |
| lista 2: kulcslefedettség | OK | – | a kapu 475 hiánya = a lista 475 sora |
| lista 3: a nulla-diff hatóköre | OK | – | a lapgen kódjára szól (AST, tokenek); a generált lapokat nem mértem |
| lista 4: adattáblák | OK | – | `git diff --numstat … -- adat konkordancia lexikon motivumok nyilt_mag`: 0 fájl, Δ = 0 |
| lista 5: tiltások | OK | `ellenorzes.yml`, `push_elott.py`, `teszt_ok_hivatkozas.py` | a MiniMax-commitok lapgen-sorai csak `# ok:`; a kaput és a 11 javítást Claude-commit hozta, a DT-F241doz szerint |

## Az eltérések, súlyossági sorrendben
1. **Egy N-tétel rendes lezárása pirosra állítja a CI-t mindenkinek.** A kapu az N-számot csak a `NYITOTT_FELADATOK.md`-ben és a `nyitott/uj/` alatt keresi, az `archivum/NYITOTT_FELADATOK_lezart.md`-ben nem. Az `_alakok  # ok: N284` egy nyitott hibára mutat: amint kijavítják és archiválják, a kapu bukik, olyan PR-on is, amely a lapgent nem érinti. Ma egy ilyen sor van, a maradék 475-tel több lehet. Javítás: az archívum beolvasása is.
2. **A lemaradt ág hamis vádat kap.** A (d) az `origin/main` csúcsához mér, nem az ág alapjához. Ha a main listája közben szűkült, a listához nem nyúló ág push előtti kapuja elbukik, és a tanács egy idegen függvény jelölését kéri. A CI-t ez nem érinti (ott az összefésült állapot fut). Javítás: `git merge-base origin/main HEAD`, vagy az `ag_alap` átadása, ahogy a szomszédos kapuk teszik.
3. **A main behozása után a helyi kapu nem látja a mainnel jött PR-okat.** A `pr_fajlok` `--first-parent` láncon keres a HEAD-től, ez pedig az ágon halad. Egy régebbi ág a main behozása után hibátlan `# ok: #<PR>` sorokra bukik. A CI-ben ez zöld, tehát a két eredmény ellentmond. Ennek az ágnak a mai main behozása nem okoz ilyen bukást. Javítás: a PR-ok listája az `origin/main` láncából is.

## Megkerülés: zöld marad, pedig nem kellene vagy nem látszik
- **Létező DT bárhol a docstringben:** `"""Nem a DT1 szerint."""` mellett az új függvény ellátottnak számít (exit 0). A jelentés ezt nem mondja ki.
- **Fel nem ismert szabályalak:** `return bool(re.search('tilos', s))`, `if s.startswith('tilos'): return True` és a `lambda` exit 0. A jelentés korlátként közli, hogy a ki nem jelölt 20-ból 2 szabály kimaradt.
- **`NINCS`:** új függvényen, és meglévő jó hivatkozás helyén is zöld (DT871 → `NINCS`: exit 0). Szándékos, de a `--ci` a `NINCS`-ek számát nem írja ki, így a lista keresés nélkül is „elfogyhat”.
- **Rossz, de létező azonosító:** DT871 → DT1: exit 0. A feladatszöveg kimondja, hogy a mérce ezt nem fogja.
- **Nincs `origin/main`:** a bővített lista is zöld (exit 0), figyelmeztető sorral. A CI-ben nem áll elő.

## A 26 sor tételesen
A saját ítéletemet a `itelet_2_proba` tábla megnyitása előtt hoztam meg. A 11 javítás indokait viszont a gazda jelentésében már láttam, ezért azokra az ítéletem nem teljesen vak.

| Függvény | Érték | Ítélet | Indok |
|---|---|---|---|
| `Festo.jel` (jav.) | GK-08b | jó | a brief 2. pont 3.: „egyedi jelzőszót kap (`ZZQ<mező>ZZ`)”; maga a GK-08b sor csak erre a pontra utal |
| `_jegyzek_betolt` (jav.) | NINCS | jó | fejléc- és értékkészlet-ellenőrzés, kimondó szöveg nincs |
| `_egy_utvonal` (jav.) | NINCS | jó | a GK-01 mást dönt el |
| `_kibontott_cim` (jav.) | #1251 | jó | „közös BDB-utószűrő … a kibontott címre (`_kibontott_cim`)” |
| `Lsj.sajat_szocikk` (jav.) | DT961 | jó, vitatható | a jelzés feltétele a saját címszó hiánya; a függvény ennek a fordítottját adja |
| `b28_sece` (jav.) | NINCS | jó | a PR-ok csak mellékágakat mondanak ki |
| `_csoport_torzs` (jav.) | NINCS | jó | a #983 a blokk fejlécéről szól, a törzséről nem |
| `_szamolt_kh` (jav.) | #797 | jó | „a lap számai a regresszió saját számlálásával … KH-darabszám” |
| `hid_fok` (jav.) | NINCS | jó, vitatható | a #729 a küszöbök helyét mondja, a képletet nem |
| `_rokon` (jav.) | DT645 | jó | „nyelvenként egy sor”; „az igei tő szócikkéből” |
| `_osztaly` (jav.) | #1035 | jó | „értékosztálya 0/1/tobb” |
| `_usz_lxx` | NINCS | jó | a #1104 csak a kapu nevét adja |
| `b79_szo_eredet` | DT1040 | jó | eredetállítás forrásonként, mindkét nyelven |
| `sablon` | DT823 | jó | nyers szöveg nem adható át |
| `kizart.kapu` | F241-K25 | jó, vitatható | a kérdés szövege leírja az összegfeltételt; a döntés arról szól, ki vizsgálja |
| `_szakasz_szovege` | NINCS | jó | segédfüggvény |
| `gorog_gepi_atiras` | DT426 | jó, vitatható | „görögül gépi”, a kettőshangzó javítása; mindhárom hívója magyar kiejtést képez belőle |
| `_bent_tobbverses` | NINCS | jó, vitatható | az F241-K17 a mondat alakját hagyja jóvá, a szám egyezését nem |
| `_cella` | F241-K19 | jó | a 9. szakasz cellájának alakja |
| `_van_adatsora` | #1549 | jó | „csak létező, adatsort tartalmazó fájl lehet” |
| `_szamolt_dontesi_ut` | DT757, DT1333 | jó | mindkét azonosító külön részt mond ki |
| `tabla_jegyzetek` | DT1059 | jó | a függvényt név szerint említi |
| `heber_csaladok` | #1076 | jó | a commit a függvény szabályát írja le |
| `_egesz` | NINCS | jó | kimondó szöveg nincs |
| `_sablon_hivas` | NINCS | jó | segédfüggvény |
| `_tobb_szocikkben` | DT871 | jó | a döntés feltétele maga a függvény |

A korábbi ítélettáblával összevetve a 26 sorból egy sem ütközik. A `hid_fok` és a `Lsj.sajat_szocikk` ott is vitás volt.

## Megjegyzések (nem eltérés)
1. **Fájláthelyezés:** változatlan tartalmú, átmozgatott fájlban a `# ok: #<PR>` sorok érvénytelenné válnak, mert a PR a régi utat módosította, a listán levő függvények pedig új hiányként jelennek meg. A lista nem követheti a mozgást, ezért a szerző keresés nélküli `NINCS`-re kényszerül.
2. **Beolvasztás után:** a már zölden lefutott, még nyitott PR-ok új szabályfüggvényei a mainen buktathatják a kaput. Beolvasztás előtt friss CI-futás kell rajtuk.
3. **E55:** az átadó azt kéri, hogy a PR leírása ne „MiniMax-feladat” kezdetű legyen. Így az E55 nem mér ezen a PR-on, pedig 80 sorából 69-et a MiniMax írt. A 11 sor Claude-javítását a DT-F241doz fedezi, a kapu kikerülését nem; erről a kapitány döntsön.
4. **Saját hiba:** egy üres `python -` hívásom hurokba ment. A folyamatot azonosítás után leállítottam; kb. 134 MB kimenete a session ideiglenes `tasks` mappájában maradt (`bryouktcs.output`). A repót nem érintette.

*A naplóba mentéskor egyetlen csere történt: a próba kitalált, ötjegyű döntésszáma helyett „DT-[nem létező]” áll (E26), 2 helyen.*
