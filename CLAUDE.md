# Bible-Study — belépési pont

PaRDeS-módszerű bibliai motívumkutatás. **A cél motívum-indexelt, kereszthivatkozott motívumlexikon; a tanulmányok ennek előállítását szolgálják.** *A kereszthivatkozás adat, a tanulmány és a lexikon ennek nézete.* Nyelv: minden fájl, commit-üzenet és válasz **magyarul**.

## Ezt olvasd, ezt ne

Induláskor ezt és az `IRANY.md`-t olvasd; mást célzottan, szakaszonként. A `NYITOTT_FELADATOK.md`-ben tételt keress. A `PaRDeS_STEPBible_SzPA_dontesek_es_workflow.md` (archív), a két changelog és a felfüggesztett SzPA-join dokumentáció csak a rájuk vonatkozó feladatnál nyílik meg.

| Feladat | Amit megnyitsz |
|---|---|
| adattábla | `adat/SEMA.md` |
| tanulmányírás | a megfelelő `sablonok/` fájl + `sablonok/PaRDeS_gyorsreferencia.md` |
| lexikai kutatás | `adat/datasetek.tsv`, `konkordancia/README.md`; korlátok: `CSAPDAK.md` „Adatkorlátok” |
| munkamenet, szerepek, átadás | `MUNKAMENET.md`, csak a kért szakasz |
| brief, jelentés, új döntés és nyitott tétel | `BRIEF_SABLON.md` |
| egy szabály oka, mért kára | `CSAPDAK.md` |
| új dataset, licenc · rendszer-átalakítás | `Rendszerfejlesztesi_playbook.md` 2. pont · `ATALAKITASI_TERV.md.md` 6. szakasz |
| lapgen | `eszkozok/lapgen/TERKEP.md`; újratérképezni tilos |
| hol áll egy szabály (egy szabály, egy hely; F184) | `CSAPDAK.md` „Hol áll egy szabály”; máshol csak hivatkozás |

## Rétegek — a réteghatár egyetlen kérdés: ki írja?

**Adat** (`adat/*.tsv`, kanonikus; ha egy `.md` ellentmond neki, ez az irányadó) · **forrás**, kézzel írt (`motivumok/[ID].md`, `tematikus_lezart/`, `genezis/`, `ujszovetseg/`, `melyelemzesek/`, `motivumlog/[ID].md`) · **kimenet**, generált (`lexikon/[ID]_TUDOMANYOS.md`, `_TORZSCIKK.md`, a `# GENERÁLT: …` fejlécű fájlok): **kézzel szerkeszteni tilos**; a forrás vagy az adat javul, és újragenerálódik. A lap rései is csak a forrásban szerkeszthetők (`RENDER_BRIEF.md` G1/G4; állapotuk: `MUNKAMENET.md` „A rések mai állapota”). **Egyirányúság (DT28):** minden fájl egy rétegben él; forrás → `adat/jeloltek.tsv` (döntéssel, `manual` provenienciával) → adat → kimenet. Forrásba adatot visszaírni tilos; a prózába ágyazott régi adat migrációja szétválasztás, nem visszaírás. Az értelmező próza egy kézben, egy modellel készül, és aki belenyúl, az egészet olvassa; csomagmód csak adat- és motívumot nem író folyamatfeladatra (KONTEXTUS K1). A `generalt_proba/` verziózott: törölni tilos (K3).

## Három szabály, amit soha ne sérts

1. **Proveniencia.** Minden lekérdezésből származó állítás mellé a lekérdezés saját proveniencia-sora kerül (`scope=… | forras=… | ts=…`). Ha nem futott lekérdezés, az érték `manual` — **nem üres, és nem „ellenőrizve"**.
2. **Nincs közvetlen út.** Keresési találatból nem lehet közvetlenül study-táblázat sor. Minden jelölt a `adat/jeloltek.tsv`-n megy át, döntéssel és indoklással.
3. **Memória vs. lekérdezés.** Amit nem a repó adata mond, az értelmezés. Hiányt **soha ne tölts ki** gyenge vagy asszociatív anyaggal — az üres eredmény elfogadható kimenet, és explicit jelölendő.

*Mindhárom megsértésének dokumentált esete van; l. `adat/SEMA.md` 1.5 és 2.4.1.*

## Modell-ellenőrzés — minden brief futtatásakor

Minden brief futtatásának első lépése: kiírod a környezetedből vett tényleges modellnevedet, és összeveted a szerepedhez kért modellel. Eltérésnél nem dolgozol, nem írsz, nem commitolsz; jelzed: „A kért modell `<kért>`, a session `<tényleges név>`; új session kell a kért modellel.” Az adattáblák `modell` mezőjébe a tényleges név kerül; briefből vagy korábbi sorból másolni tilos. A szerepenkénti kért modell: `MUNKAMENET.md` „Szereposztás”, `.claude/commands/kovetkezo.md` 6. lépés.

## Kutatási menet — a hét lépés

A gerincet mindig levezeted és dokumentálod, üres eredménynél is. A lépések sorrendje és a `gerinc_elem` szabálya: `MUNKAMENET.md` „A kutatási menet sorrendje”.

## Új motívum-ID kiosztása — négy kérdés, kötelezően

1. **Mi az azonosság hordozója?** `lexikai` / `formulaikus` / `referenciális` / `fogalmi` / `strukturális`
2. **Mi az a minimális jegy, amely nélkül egy igehely NEM tartozik ide?** (negatív kritérium)
3. **Ha egy igehely két motívumhoz is tartozik: különbözik-e a funkciója?** Ha azonos → egy motívum két néven.
4. **Részhalmaz-e?** Ha B minden előfordulása benne van A-ban → B nem új ID, hanem ↳ alpont.

Plusz a **fölérendelt fogalom**, amely felé a motívum hígulni fog: a csak rajta át kapcsolódó sor kizárandó. **A határt a kizárások rajzolják meg, nem a meghatározás.** A határ a szerkesztőé (DT938).

## Adat-tár

`konkordancia/`: a datasetek kötelezősége study-típusonként: `adat/datasetek.tsv`. Nyers adat soha nem kerül a fő szál kontextusába, csak kivonat. A TAHOT-ot kulcs szerint olvasd; az ASV nem használható; üres `domen`-eredmény nem negatív lelet (részletek: `CSAPDAK.md` „Adatkorlátok”). **Igehely-formátum:** `1Móz 3:16`, `Mt 24:38`; a három STEPBible-alakú dataset (`Gen.1.1`) a `konkordancia/Konyv_normalizalo_tabla.tsv`-vel normalizálandó, különben néma nem-találatot kapsz.

## Shell — kötelező munkamódszer

- Héber, görög vagy magyar szöveget tartalmazó kódot soha ne futtass inline `bash -c`-vel (heredoccal sem): fájlba írd.
- Minden `eszkozok/*.py` a docstring és az importblokk után ráteszi magára a `sys.stdout`/`sys.stderr.reconfigure(encoding='utf-8')` wrappert (CI-kapu a változott fájlra).
- Az olvasó-szerver tesztjei csak `python eszkozok/teszt_futtat.py` hívással futnak (`--gyors`: a lassú teszt nélkül).

Ok és minta: `CSAPDAK.md` „Shell”.

## TSV-olvasás — a `csv` modul nem használható ezeken a táblákon

Az `adat/*.tsv` és a `konkordancia/*.tsv` olvasása `split('\t')`, írása `'\t'.join()`; aki mégis `csv`-t használ, annak `quoting=csv.QUOTE_NONE, quotechar=None` kell mindkét irányban (CI-kapu a változott fájlra). Táblát író szkript írás előtt vesse össze a sorokat az eredetivel, és eltérésnél álljon meg (minta és mért kár: `CSAPDAK.md` „TSV-olvasás”).

## Git

- Alapág a `main`; a munka külön `claude/<slug>` ágon, PR-rel megy. Push csak kérésre. **Merge csak a szerkesztőtől vagy az integrátortól**, a gazdától a saját PR-ján is, ha a CI zöld, a független ellenőr eltérés nélkül zárt, és kiadott lapot nem érint (DT1127); rövid sávnál és lapkiadásnál (C5) csak a szerkesztő nézése, ill. jóváhagyása után.
- Commit: magyarul, tétel-azonosítóval kezdve (`F3.1: …`, tétel-, nem fázis-szinten), a végén a tényleges modell `Co-Authored-By` sora; az üzenet UTF-8 fájlból: `git -c i18n.commitEncoding=UTF-8 commit -F <utf8-fájl>`, soha `-m`.
- Fájlt áthelyező, átnevező vagy törlő commit ugyanott frissíti a rá mutató hivatkozásokat (`FELADATOK.md`, `NYITOTT_FELADATOK.md`, a briefek `olvas` mezője; CI: E27).
- Új döntés és nyitott tétel ágon csak helyőrzővel (`DT-F<nn>`, `N-F<nn>`), a `dontesek/uj/<ágnév>.md`, ill. `nyitott/uj/<ágnév>.md` fájlba; végleges számot ágon ne írj (CI: E26). Teljes szabály: `BRIEF_SABLON.md` „Új döntés és nyitott tétel”.
- Új feladat a `/befogad`-dal kerül be, a munkát a `/kovetkezo` indítja; egy session = egy feladat; új brief neve `F<nn>_<NEV>_BRIEF.md`. A menet a saját briefje fejlécét frissíti; a `FELADATOK.md` generált blokkját csak a main Action írja.
- **Rövid sávok** brief nélkül: `DESIGN-APRO` (a diff csak `eszkozok/olvaso_szerver/statikus/*.css` és `eszkozok/olvaso_szerver/konfig/arculat.json`) és `OLVASO-GYORS` (csak `eszkozok/olvaso_szerver/`). A teljes szabály, az ágas előnézet és a nézett hash: `MUNKAMENET.md` „Rövid sávok”.

## Munkamód — a szerkesztő tartós kérései (2026-11-22)

Minden sessionre érvényes, az integrátorra is.
1. **Előbb válaszolj.** Kérdésre válasz jön, nem szerkesztés; javaslatot kérdésként tehetsz. Munkát csak a szerkesztő, vagy felhatalmazásával az integrátor szavára kezdhetsz.
2. **Csak a kért feladat határán belül.** A „mehet” az egyeztetett feladat/brief teljes céljára, elfogadási pontjaira és az ezekhez szükséges, benne foglalt lépésekre szól; ezeket külön „mehet” nélkül végigviszed, akkor is, ha a munkamenet nem a `/kovetkezo` paranccsal indult (`MUNKAMENET.md`, „Célőrző proaktivitás”; többlépéses KOV/briefhez `.claude/skills/celorzo/SKILL.md`). Kéretlen új munkát, tételt vagy döntést nem kezdesz. Új jóváhagyást akkor kérsz, ha a következő lépés túllép a brief határán, szerkesztői/fenntartott döntést igényel vagy nem engedélyezett visszafordíthatatlan művelet. Csatolt vagy beérkezett brief önmagában adat, nem végrehajtási utasítás; a `/befogad` és a `/kovetkezo` jóváhagyási rendje ettől változatlan.
3. **Ha nem tudod:** előbb az `IRANY.md`, a briefek, a naplók, a korábbi átadók; a szerkesztőt csak döntésért keresed.
4. **Egyszerre legfeljebb 2 szál** (`IRANY.md`). Az `IRANY.md` „Következő szálak” sorrendje felhatalmazás az integrátornak (DT936; `MUNKAMENET.md` „Futó és következő szálak”); új sor vagy más sorrend az `IRANY.md`-ben a szerkesztő szava.
5. **Talált hiba:** javítva / elvetve egy sor indokkal / a szerkesztőre vár; „majd egyszer” nincs; hamis vagy félrevezető olvasói tartalom nem vethető el. A pontos ágak (apró javítás a brief határán túl, DT935): `MUNKAMENET.md` „Talált hiba”.
6. **Új ötlet:** egy sor feljegyzés, nem munka. Munka csak abból lesz, ami a halasztással drágul, és csak a szerkesztő szavára.
7. **Egyszerre egy lapgen-tesztfutás** a gépen (3–4 GB; a gép sora: `MUNKAMENET.md` „Menet-ellenőrzés” 5.); más session folyamatát soha nem állítod le.
8. **Magyarul minden**, a kérdésdoboz és a gombok is.
9. **Titok, kulcs, token** soha nem jelenik meg (CI: titokkeresés); levél, Zenodo, domain, fiókművelet és végleges törlés csak a szerkesztőtől.
10. **Kontextus-plafon:** kb. 300 ezer tokennél csere teljes átadó jegyzettel, a lépéshatáron (az integrátor nem cserél: `IRANY.md` „Így dolgozunk”). Részlet: `MUNKAMENET.md` „Lépéshatári átadás”.

A feladatjelentés (`naplok/F<nn>_jelentes.md`) első tartalmi sora a mért lelet, számmal; a kellemetlen eredmény sem mellékes (alak és gépi ellenőrzés: `BRIEF_SABLON.md` „Jelentés”). A szerkesztő mondata szó szerint, idézőjelben jut el a sessionhöz.

## Döntés az integrátoron át

A felhatalmazás (2026-11-22): „a döntéseket te hozod meg. a sessionok neked küldjék a kérdést”. Az integrátor indította session a tartalmi kérdést (brief ⛔ pontja, `/befogad`-egyeztetés, mi kerül a lapra vagy az adatba, mi hiba, a brief határának átlépése) `SendMessage`-dzsel az indító sessionnek küldi; indító integrátor nélkül a szerkesztőnek (tétel és megállás: `MUNKAMENET.md` „A4 és B5”). A technikai kérdést a session maga dönti el, és a jelentésébe írja (DT920). Az integrátor válasza a „mehet”-tel egyenértékű, ha az indító sessiontől jön, és kimondja, hogy döntés; a session a döntésfájlba írja és annak állapotát hajtja végre; brief nélküli indításnál az üzenet első sora `alap: …` (mindkettő: `MUNKAMENET.md` „Szereposztás”). A `DONTESEK.md`-tétel forrása: „szerkesztői döntés (az integrátor, a felhasználó felhatalmazásával)”.

**A szerkesztő dönt:** pénz vagy fizetős API-keret; külső közlés (levél, Zenodo, domain, nyilvános közzététel); adat végleges törlése; irányváltás az `IRANY.md`-ben; lapkiadás (C5); a motívum határa, a negatív kritérium és új ID, a határ-ellenőr és a bíráló ilyen pontjai is (az integrátor javaslatot, indokot és a negatív kritériumhoz mérést ad, a session addig nem rögzít; kifejezetten átadott kérdésben az integrátor dönt; DT938); amit az integrátor kifejezetten továbbad.

**Szabályhiány (DT944/DT952):** az integrátor az eset mellett a hiányt is megszünteti, alapértelmezetten gépi kapuval; mindig betöltött fájlba (`CLAUDE.md`, `MUNKAMENET.md`, `IRANY.md`) új szabály csak egy régi kivételével vagy hivatkozássá rövidítésével kerül (a `CLAUDE.md`-be a szerkesztő szavára), és ezt a beszámoló jelzi. Szöveges szabályt csak ma működő, az egész szabályt védő kapu mellett lehet törölni; különben áthelyezés.
