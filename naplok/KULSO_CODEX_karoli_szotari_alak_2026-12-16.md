KÜLSŐ VÉLEMÉNY (Codex, programozás) | modell=GPT-6 (Codex, pontos változat nem látható) | effort=nem látható | alagens=gpt-6-luna | commit=2ce83781cb75d87420e1b38ba2afd8fa15aa4765 | ts=2026-12-16T16:14+01:00

# Károli-szótövező · KAROLI-SZOTARI-ALAK

**A teljes lexikonon 2 851-ről 2 606-ra csökkent a jelöltek száma (−245, −8,59%).** A 246 megváltozott sorból 245 egyezik az előre megadott javítási javaslattal. Egyetlen sor esett a jelöltlistán kívülre (0,41%). A független ellenőr ezt és mind a 40 kisorsolt javítást helyesnek ítélte. A számláló mindkét változatában maradhatnak fel nem ismert hibák.

## Mit mér a két parancs?

| Vizsgálat | Előtte | Utána |
|---|---:|---:|
| Alapértelmezett parancs, a két rész együtt | 18 | 0 |
| Ebből csak a motívumszavak ragvizsgálata | 0 | 0 |
| Ebből a teljes tábla külön `-alom/-elem` vizsgálata | 18 | 0 |
| A teljes tábla ragvizsgálata önmagában | 2 833 | 2 606 |
| **`--teljes`, a két lexikonszintű vizsgálat uniója** | **2 851** | **2 606** |

Az alapértelmezett parancs az `adat/elofordulasok.tsv` 214 különböző, kisbetűsített motívumszavából indul, majd hozzáadja a teljes táblán talált tőváltókat. Ez magyarázza a 18-as kiinduló értéket. A jelöltek közül például a `fejedelmeiteken` korábban a `fejedelmeit` alakig jutott.

A [december 12-i mérés](F241_D20_team_jegyzetek/forras_jelentes.md) **2 847** találatát pontosan visszaadja a `2f0492452^` állapotú tábla az öt betűnél hosszabb alakokon, a második oszlopra alkalmazott `RAG_RX` szabállyal. Az N302 két táblafrissítése után 2 836, majd 2 833 maradt. Összesen 14 korábbi találat tűnt el, például az `alkalmával`, a `fájdalmukban` és a `nyugalmában`. A mai külön tőváltó-vizsgálat 18 további sort adott, az átfedés nulla. Az eltérés így +4 sor (+0,14%), a 10%-os megállási határon belül.

A kapcsoló a generált tábla `alak` és `szotari_alak` oszlopát olvassa. A kis- és nagybetűs írásváltozatok külön sorok. Ha mindkét szabály talál, a pontosabb tőváltó-javaslat szerepel egyszer. A kivételtábla egyik mérésből sem vett ki sort.

## A jelöltek osztályozása

Az [alaplista](KULSO_CODEX_karoli_1_alap_2026-12-16.tsv) minden sorhoz egy elsődleges mintát és egy javasolt Károli-szótári alakot ad. A példákban a nyíl után a javaslat áll. Az álpozitívoknál ez a korábbi szótári alak.

| Minta | Alap | Szándékolt javítás | Marad | Három példa |
|---|---:|---:|---:|---|
| `ragos_to` | 2 525 | 199 | 2 326 | utazásban → utazás, szakgatásnak → szakgatás, jóságban → jóság |
| `mas_tovalto` | 68 | 27 | 41 | vétkünkben → vétek, férgével → féreg, markával → marok |
| `alom_elem` | 19 | 19 | 0 | fájdalmaik → fájdalom, fejedelmeiteken → fejedelem, sokadalmadban → sokadalom |
| `ragtalan_igeto` | 9 | 0 | 9 | szomjúhozom → szomjúhozik, megszomjúhozék → megszomjúhozik, elnyelettek → elnyeletik |
| `alpozitiv` | 219 | 0 | 219 | elhozom → elhoz, műveltem → művel, éneket → ének |
| `egyeb` | 11 | 0 | 11 | hűtlenek → hűtlen, képtelenek → képtelen, utóljára → utóljára |
| **Összesen** | **2 851** | **245** | **2 606** | |

A besorolás a végződések, a tőcsaládok és a kézzel áttekintett kivételek alapján készült. A felismert tőváltás elsőbbséget kapott a raggal szemben. A `sokadalmadban` csak a ragvizsgálatban jelent meg, a szótári `sokadalom` önállóan hiányzik a lexikonból. Ez adja a 19. sort. A `ragos_to` a megmaradt igei személyragokat is tartalmazza. Az `egyeb` csoportban többek között a többes jelre végződő melléknevek állnak.

A `helyes_jelolt` oszlop nyelvi javaslat. Különösen a ritka nevek, a régies igék és a többértelmű alakok szorulnak még versenkénti ellenőrzésre. A `szomjúhoz` önálló igealakként is előfordul (Zsolt 63:2), az ikes változat is adatolt (2Móz 17:3). E csoport besorolása ezért bizonytalan. A négy helyi mintatáblával való egyeztetéskor két, a kód által érintetlen sor a felhasználó által jóváhagyott alakot kapta (`eleitől → elő`, `törekesznek → törekedik`).

**Álpozitív-próba.** A tábla eredeti sorrendjében, fejléc nélkül vett 50 elemű mintában 4 ilyen sor volt (8%). A Python 3.14.7 alatt használt kiválasztás `random.Random(20261216).sample(sorok, 50)`. A négy eset `míveljétek → mível`, `tervel → tervel`, `műveltem → művel`, `elhozom → elhoz`. A 20%-os küszöb nem teljesült, a mérési szabályt változatlanul hagytam.

## A kód és hatása

A [diff](KULSO_CODEX_karoli_szotari_alak_2026-12-16.diff) a számlálót, a CK szótövezőt és a két tesztfájlt tartalmazza. A javítás a korábbi elemzés után lép be. A K tábla, a névág, a kivételek és az azonosított igék elsőbbsége megmarad.

- A ragos töveknél a szabály az `-ás/-és` és `-ság/-ség` végű főneveket kezeli, amikor a korábbi elemzés meghagyta a teljes alakot. A rövid tövek és a mondat belsejében nagybetűvel adatolt nevek külön védelmet kapnak.
- Az egyéb tőváltóknál megadott tövekhez kapcsolódhat többes vagy birtokos jel és esetrag. A közös rag- és birtokosjel-lista változatlan.
- Az `-alom/-elem` családban a hosszabb toldaléksorokra is kiterjed a vizsgálat, beleértve a részlegesen levágott alakokat. A `hatalmas`, `irgalmaz`, `szerelmes`, `alkalmas`, `fejedelmi` változatlan.

A módosítás előtti CK-generálás mind a 66 824 adatsort visszaadta. Az összevetés a három megjegyzéssor és az oszlopfejléc nélkül, azonos sorrendű és egyedi `alak` kulcsokon, mind a nyolc oszlopon történt. **246 sor változott, mindegyikben a szótári alak is.** A 245 korábbi jelölt új értéke egyezik a javaslattal. Eltérő célra vitt jelölt, kizárólag kísérőadatot érintő változás és új találat egyaránt 0.

Az egyetlen lehetséges romlás az `élelműl → élelem` (1Móz 41:35). A korábbi szótári alak `élelműl` volt. A számláló az `-űl` írásváltozatot nem ismerte fel, a szótövező az `-ül` alakra normalizálta. A sor a vakpróba eredményétől függetlenül bennmaradt az 1/246 = **0,41%** kockázati arányban. A megállási határ 1%.

## Független ellenőrzés

| Csoport | Vizsgált | Helyes | Hibás | Nem eldönthető |
|---|---:|---:|---:|---:|
| Szándékolt javítások | 40 / 245 | 40 | 0 | 0 |
| Lehetséges romlások | 1 / 1 | 1 | 0 | 0 |

**Hibásnak ítélt sorok nincsenek.** A [soronkénti értékelés](KULSO_CODEX_karoli_4_ellenorzes_2026-12-16.tsv) tartalmazza az indokokat. A második csoportból az összes elérhető sort felvettem, így a minta 41 elemű. A táblasorrendű csoportokból egyetlen `random.Random(20261217)` példánnyal, egymás után `sample` hívással választottam 40 és 1 sort, majd a két lista összefűzése után ugyanazzal a példánnyal kevertem a sorrendet. A szándékoltakból 35 ragos, 4 egyéb tőváltó és 1 `-alom/-elem` alak került be.

A gpt-6-luna elkülönített beszélgetésben csak az alakpárokat kapta meg, verskörnyezet nélkül. A csoportot, a mintát, a régi alakot és az eredeti javaslatot az ítélet után kapcsoltam vissza. A 41 helyes ítélet a kiválasztott sorokra vonatkozik. A többi 205 változást az alágens nem vizsgálta.

## Tesztek és megismétlés

| Ellenőrzés | Eredmény |
|---|---|
| `teszt_hibrid_szotari_alak.py` | 19/19, ebből 4 új teszt |
| `teszt_folt_szamlalo.py` | 46/46, ebből 1 új teszt |
| `git apply --check --whitespace=error` | Sikeres. A HEAD négy fájljára külső másolatban alkalmazott diff soronként a tesztelt kódot adta. |
| `meres.py`, 4. független minta, CK | Előtte és utána 81/113, a K tábla alakjai nélkül 61/93. |

A számláló első tesztfutásában két BDB-teszt importáláskor megállt, mert a részleges másolatból hiányzott a `naplok/FORDITAS_P4_ellenoriz.py`. A függőség pótlása után a teljes csomag változatlan ellenőrzésekkel lefutott. A BDB-olvasó lezáratlan fájlokra figyelmeztetett (`ResourceWarning`). Egyetlen tesztet sem hagytam ki.

A táblafejléc 98,4%-os M2-értéke a szótári alak **vagy** Strong szerinti (c) keresés korábbi mérése. A tisztán szótári (a) mód ott a K nélküli lemmákon 91,8%. A jelenlegi mérés sorokat számol, a `meres.py` pedig a mintabeli alakokat ellenőrzi. Az M2-t nem mértem újra.

A parancsok a repón kívüli másolat gyökeréből futtathatók. A diff alkalmazása után, még a régi táblával a `--teljes` mérés már megismételhető. Az eredeti alapértelmezett parancsot a diff előtt kell futtatni, mert a motívumszavakat az éppen betöltött kód tövezi.

```powershell
python -B eszkozok/folt_szamlalo.py --ok KAROLI-SZOTARI-ALAK
python -B eszkozok/szoto/meres.py --valtozatok CK --minta adat/szoto/szoto_minta_4_fuggetlen.tsv --csak-felhasznalo --fuggetlen --hibak
git apply naplok/KULSO_CODEX_karoli_szotari_alak_2026-12-16.diff
python -B eszkozok/folt_szamlalo.py --ok KAROLI-SZOTARI-ALAK --teljes
python -B eszkozok/szoto/teszt_hibrid_szotari_alak.py
python -B eszkozok/teszt_folt_szamlalo.py
python -B eszkozok/szoto/szotari_alak_epit.py
python -B eszkozok/folt_szamlalo.py --ok KAROLI-SZOTARI-ALAK
python -B eszkozok/folt_szamlalo.py --ok KAROLI-SZOTARI-ALAK --teljes
python -B eszkozok/szoto/meres.py --valtozatok CK --minta adat/szoto/szoto_minta_4_fuggetlen.tsv --csak-felhasznalo --fuggetlen --hibak
```

## Következő kör

A 2 606 megmaradt találatból 219 várható álpozitív. A legnagyobb csoportban a `-nak/-nek` igei személyragot, névszói ragot és valódi szóvéget is jelölhet. A tulajdonneveket érdemes külön, a többi névalak és a vershely alapján ellenőrizni.

Az N315 folytatásához először külön számlálót javaslok a részlegesen visszafejtett tőváltókra. A `vétkében → vétke` és az `álmában → álma` típus a mostani ragvizsgálatból már kiesik. A `vétek`, `barom`, `titok` családjában a teljes toldaléksort kell összevetni a tőváltozattal. A ragtalan igetöveknél először az ikes és iktelen, illetve a szenvedő és cselekvő olvasatot kell vershelyenként elkülöníteni. Az `elveszessek` típushoz önálló, ellenőrzött igei minta szükséges.
