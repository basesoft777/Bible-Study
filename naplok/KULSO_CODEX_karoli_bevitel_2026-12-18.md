KÜLSŐ VÉLEMÉNY (Codex, programozás) | modell=GPT-6-alapú Codex, pontos futtatási változat nem hozzáférhető | forrás=a session fejlesztői környezetleírása | kért modell=gpt-6.1-sol, pontos egyezés nem igazolható | alágens=nincs | Astra=nincs | HEAD=2ce83781cb75d87420e1b38ba2afd8fa15aa4765 | ts=2026-12-18T16:40:53.395999+00:00

# F241 — Károli-szótövező bevitel-előkészítés, friss E51-méréssel

> **A gazda megjegyzése a bevitelkor (2026-12-19).** A repóba ebből a csomagból csak a sorok provenienciájához kellő fájlok kerültek: ez az összesítő, az `_E51_meres.tsv`, `_E51_talalatlista.txt`, `_E51_bemenet.json`, `_elotte_teljes.txt` és `_utana_teljes.txt`. A többi itt hivatkozott köztes napló a repón kívül van (az orkesztrátor költöztette: `D:\Claude\kulso_mentes_2026-12-19\naplok_koztes\`); az öt kör-diff és az összevont patch a fő munkafa `naplok/` mappájában maradt, követetlenül. Hivatkozásaik a repóból nem nyithatók. A független ellenőr leletére a bevitel egy generátorjavítást is tartalmaz: a szójegyzékes ragos ágak `szotari_alak_mai` mezője modern helyesírású (64 sor, pl. `arczának` → `arcz` / `arc`); a többi itt közölt szám erre a javításra újramérve változatlan.

**Friss E51: a 60 elemű pontossági mintában 59 VALÓDI, 0 ÁLPOZITÍV, 1 NEM ELDÖNTHETŐ; pontosság 59/59 = 1,00. A 40 ismert helyből 21 ma is igazolt és hatókörben: 5 MEGTALÁLT, 16 ÁLNEGATÍV; teljesség 5/21 = 0,24, a 0,80-as küszöb alatt.** A korábbi elavultsági jelzés megszűnt, de a számláló teljességi hiánya méréssel igazolt. Az öt diff utáni teljes jelöltszám továbbra is 3 008 → 1 004; a korábbi kódtesztek és mérések változatlanok.

**Megmaradó korlát:** az E51 az új, érvényes mérés alapján alacsony teljességet jelez. A repó meglévő `figyelmeztet` módjában a CLI kilépése 0; bukó módban ez a Károli-ok teljességi HIBA lenne. A kapu módját, az elfogadást és a számláló kódját nem változtattam meg. A részleges push-kapu továbbra is 0 commitolt változást lát: a végleges commitolt jelölt CI/push-kapuja a gazdánál futtatandó.

## Friss E51 — módszer, ítéletek és ellenőrzés

A felhasználó kifejezetten kérte az új teljes mérce friss pontossági és teljességi mérését. A mérés a külön másolatban, a valódi közös `ellenorzes.zar` alatt készült. A követett eredeti repófájlokhoz nem írtam. A rögzített bemeneti hash-eket a lezáráskor újraellenőriztem: a számláló, a hibrid, a generált TSV, a korpusz és a gold-minta változatlan.

Ítélettábla: [E51_meres.tsv](KULSO_CODEX_karoli_bevitel_2026-12-18_E51_meres.tsv). **Ez és az `adat/szamlalo_meresek.tsv` friss Károli-sora is benne van az összevont patchben.** Séma: SEMA 2.101; fejléc: `lap sor csoport itelet reteg bizonyitek`, tabulátorral. A kapcsolósor `meres` mezője `naplok/KULSO_CODEX_karoli_bevitel_2026-12-18_E51_meres.tsv n=60`, `pontossag=1.00`, `teljesseg=0.24`, `nyitott=0`, `elfogadva=-`. Nem írtam be elfogadási döntést.

| Mód | Ítéletek | Hányados és értelmezés |
|---|---|---|
| Pontosság | 59 VALÓDI, 0 ÁLPOZITÍV, 1 NEM ELDÖNTHETŐ | 59/(59+0) = 1,00; az eldönthető mintára, nem a teljes 1 004 sorra |
| Teljesség | 5 MEGTALÁLT, 16 ÁLNEGATÍV | 5/(5+16) = 0,2381 → a tárolt két tizedes 0,24 |
| Teljességből kizárt | 19 NEM IGAZOLT | 11 korábban ismert hely már javított; 8 eset a deklarált hatókörön kívül |

**Pontossági minta.** Egyszerű véletlen 60 különböző találatsor az élő, 1 004 elemű teljes listából, `random.Random(20261218051).sample(lista, 60)`; a kiinduló sorrend a számláló generált TSV-sorrendje. A lista SHA256-ja `4d8b7745cd317e4d19add8ce24ba9d849d6bd5d5a7c517a15483e124d6d6dd5f`. A teljes [találatlista](KULSO_CODEX_karoli_bevitel_2026-12-18_E51_talalatlista.txt) és a [rögzített bemenet, sorok és versbizonyítékok](KULSO_CODEX_karoli_bevitel_2026-12-18_E51_bemenet.json) megmaradtak. A lista és az előre rögzített seed alapján a minta újra előállítható. A sorok ítélete a vers és az alak nyelvi elemzéséből származik; nem a számláló döntésének visszaolvasása.

Mind az 59 VALÓDI eset javítási rétege **generátor** (`szotari_alak_epit.py` → `hibrid.py` → a generált TSV `szotari_alak` mezője). Példák: `krónikájának`, `Suához`, `cselekvének`, `élivel`. Egyetlen pontos jövőbeli lemma kiválasztása néhány esetben külön ellenőrzést kívánhat; a jelen ítélet azt igazolja, hogy a kimenetben bizonyíthatóan ragozott szóalak maradt.

A nem eldönthető eset: `hangosabban`. A szóvégi „ban” itt középfokú módhatározószó része, nem egyszerű belső helyrag. A repó elfogadott mintája nem rögzíti e típus szótári konvencióját (`hangosan` / `hangos` / változatlan határozószó), ezért nem írtam be biztos valódi vagy álpozitív ítéletet. Nem számít bele a pontosság nevezőjébe. Igazolt álpozitív nem volt a mintában, ezért nincs bizonyított szűkítési feltétel; a határozószói konvenció tisztázása javaslat, nem beépített szűkítés.

**Teljességi ismert helyek.** A forrás a fejlesztés előtt felhasználó által soronként elfogadott `adat/szoto/szoto_minta_4_fuggetlen.tsv` 113 sora és a korábbi K54-mérés 11 ismert helye. A gold-minta 29 mai szótárialak-eltérését és a korábbi 11 helyet tételesen ellenőriztem a mostani táblán és verseken. Ez ismert hibákon végzett lefedettségmérés; nem a teljes korpusz véletlen mintájából becsült visszahívás.

Az öt megtalált hely: `hívogatnak`, `törekesznek`, `felingereltessenek`, `keresztülszúrjanak`, `nyiratkoznak`. A tizenhat élő, hatókörbe eső kihagyás:

- `körülöttök`, `szombatimat`, `szolgáivá`: személyragos névutó, illetve birtokos többes maradt a lemmában.
- `lánczot`, `Girzeusokat`, `unokákat`: tárgyrag; `utczára`: -ra; `czédrusfából`: -ból; `kárbunkulusoknál`: -nál; `ötvenedesekké`, `veszszejévé`: többes/birtokos alak és -vá/-vé.
- `terítsék`, `elfeledték`, `kényszeríték`, `Üldözzem-é`, `űzzenek`: ragozott igei kimenet maradt. Az utóbbi kettő kimenete `üldözze`, illetve `űzze`, személyragozott felszólító alak, nem másik ragtalan szótári ige.

Ezeket a mostani raglista nem fedi le. Javasolt külön munka: a hiányzó névszói és igei végződéscsaládok bővítése csak nyelvileg igazolt paradigmákkal és álpozitív-ellenőrzéssel; a főnévi igenév és a rövid alakok hatóköréről külön, kifejezett döntés kell. Ezt a bővítést nem építettem be.

A 11 korábbi ismert helyen a hiba ma már javított (például `vétkei → vétek`, `barmok → barom`); mind NEM IGAZOLT, nem MEGTALÁLT. A nyolc hatókörön kívüli esetet külön, név szerint indokoltam: `közűlök`, `összegyűlekezének`, `tévelyedjék`, `ehetének`, `öltek` ragtalan lexikai/helyesírási/ikes igetőeltérés; `törlé` és `mikre` bemenete öt betűs, a ragvizsgálat deklarált határa `len(alak)>5`; `kioltani` főnévi igenévi képzőt visel, nem a ragmaradék-specifikáció szerinti ragot. Kizárásuk nem jelenti azt, hogy mind helyes lemmatizálás: a hatókörön kívüli lemmatizálási hibát a bizonyíték kifejezetten megőrzi. Az E51-ből nem töröltem kellemetlen, hatókörbe eső álnegatívot.

**Szerzői korlát.** Ezt a friss mérést ugyanaz a GPT-6-alapú Codex-menet készítette, külön modell, külön ellenőrző ágens vagy vakbíráló nélkül. A verseket és a goldot a számláló heurisztikájától külön vizsgáltam, de a mérést nem állítom másik szerző által végzett független ellenőrzésnek. A `.claude/agents/szamlalo-ellenor.md` visszakövetési és ítéletadási módszerét forrásként olvastam; Sonnet-ágens nem futott, és annak modellnevét nem másoltam a provenienciába.

**Gépi ellenőrzés.** A `szamlalo_pontossag.py --meres` újraszámolja a 60 pontossági és 21 élő teljességi esetet; a `--sor KAROLI-SZOTARI-ALAK` kimenete `1.00	0.24`. A `--futtat --ok KAROLI-SZOTARI-ALAK` élőben 1 004-et mér, egyezik a tárolt értékkel. Az állapot-kapuban a Károli-ok egyetlen, mód szerinti lefokozás előtti találata: **HIBA, teljesség 0,24 < 0,80 (k=21)**; elavultsági, sorhiány- vagy hányadoseltérés nincs. A meglévő figyelmeztető mód miatt a CLI kódja 0, ez nem jelent megfelelő teljességet.

A commit nélküli diff-frissességet a változatlan kapu `diff_ellenorzes('HEAD', None, root=masolat, valtozott=<a tényleges git diff HEAD fájllistája>)` API-jával ellenőriztem: **0 találat**. A `None` fej a kapu saját, támogatott munkafa-olvasása; nem helyettesítettem a kapu logikáját. A friss mérő TSV ténylegesen a diffben van. Naplók: [újraszámolás](KULSO_CODEX_karoli_bevitel_2026-12-18_E51_ujraszamolas.txt), [állapot](KULSO_CODEX_karoli_bevitel_2026-12-18_E51_allapot_friss.txt), [élő számláló](KULSO_CODEX_karoli_bevitel_2026-12-18_E51_elo_szamlalo.txt), [diff-kapu és a mód előtti állapot](KULSO_CODEX_karoli_bevitel_2026-12-18_E51_diff_kapu.json).

scope=friss E51 pontosság és teljesség a teljes Károli-mércéhez, n=60/1004 és 40 ismert hely | forras=az új E51_meres.tsv, rögzített mintabemenet, Károli-korpusz és felhasználó által elfogadott 4. minta; a kapu saját újraszámolója és élő számlálója | modell=GPT-6-alapú Codex, pontos változat nem hozzáférhető (session fejlesztői környezetleírása); nincs külön modell/vakbíráló | ts=2026-12-18T16:40:53.395999+00:00

## Előtte és utána

| Mérés | Mai HEAD | Öt kör után |
|---|---:|---:|
| `--teljes`, ugyanazzal a végleges számlálóval | 3 008 | 1 004 |
| Alapmód, ugyanazzal a végleges számlálóval | 433 | 0 |
| Tiszta motívumszavas rész | 0 | 0 |
| `meres.py`, CK, 1. minta | 192/213 | 194/213 |
| `meres.py`, CK, 2. minta | 157/180 | 159/180 |
| `meres.py`, CK, 3. minta | 92/113 | 96/113 |
| CK, 4. független minta, minden sor | 81/113 | 84/113 |
| Ugyanez a K tábla nélkül | 61/93 | 64/93 |
| Ugyanez K és a fejlesztés közben látott alakok nélkül | 60/90 | 63/90 |

A HEAD eredeti számlálója alapmódban **18**-at ad, és még nincs `--teljes` kapcsolója. Ezért a teljes, összehasonlítható **3 008 → 1 004** számpár mindkét oldalán a végleges számláló fut: előtte a változatlan HEAD hibridjén és TSV-jén, utána a jelölten. A 433 → 0 alapmód a teljes táblát érintő tőváltó-vizsgálatokat is tartalmazza; nem azonos a tiszta motívumszavas résszel. Az utóbbit a számláló első vizsgálatának sorai adják, a teljes táblás, helyes lemmát is feltüntető találatsorok nélkül. A korábbi körök összesítőinek más definícióval mért alapértékeit nem kevertem ebbe a számpárba.

Mérési környezet: Python 3.14.7, Windows, simplemma nélkül; CK a kiadott út. A `meres.py` alapértelmezett négy mintája és a külön `--fuggetlen --valtozatok CK` futás is elkészült mindkét állapotra. A natív számláló és a végleges definíció mérési módja a parancsnaplókban külön látszik.

A mérési HEAD-másolat: `C:\Users\bases\.codex\visualizations\2026\12\18\01a2893e-ea2c-7f22-879a-b56f1094fbb1\karoli_bevitel\meresi_HEAD`. A változatlan fájlok csak olvasott hardlinkek, az öt érintett fájl önálló, eredeti HEAD-példány. A mérés nem írt ezekbe. Az öt szakmai fájl a mérések és kapuk előtt/után bájtra változatlan.

Naplók: [_elotte_teljes.txt](KULSO_CODEX_karoli_bevitel_2026-12-18_elotte_teljes.txt), [_utana_teljes.txt](KULSO_CODEX_karoli_bevitel_2026-12-18_utana_teljes.txt), [_motivum_meres.txt](KULSO_CODEX_karoli_bevitel_2026-12-18_motivum_meres.txt), [_elotte_meres.txt](KULSO_CODEX_karoli_bevitel_2026-12-18_elotte_meres.txt), [_utana_meres.txt](KULSO_CODEX_karoli_bevitel_2026-12-18_utana_meres.txt), [_elotte_fuggetlen.txt](KULSO_CODEX_karoli_bevitel_2026-12-18_elotte_fuggetlen.txt), [_utana_fuggetlen.txt](KULSO_CODEX_karoli_bevitel_2026-12-18_utana_fuggetlen.txt). A többi parancsnapló ugyanezzel az előtaggal maradt meg.

## Git-környezet és alkalmazhatóság

A HEAD végig `2ce83781cb75d87420e1b38ba2afd8fa15aa4765`; egyezik az öt bemeneti diff eredeti alapjával. A main elmozdulása nem okozott ütközést. A repó munkafájának eleve módosított állományait nem másoltam be a jelöltbe.

Külön munkamásolat: `C:\Users\bases\.codex\visualizations\2026\12\18\01a2893e-ea2c-7f22-879a-b56f1094fbb1\karoli_bevitel\masolat`. Először `git archive HEAD` alapján készült, később a felhasználó kifejezett engedélyével saját Git-metaadatokat kapott egy helyi `--shared --no-checkout` klónból. A saját index `read-tree HEAD` alapján épült; ága `codex/karoli-bevitel`. Új commitobjektum nem készült; a közös objektumtárat csak olvassa. Nincs git worktree.

A Git-státusz az archívum Windows-kibontásából eredő nyolc hibás ékezetes útnevet és két további hiányzó fájlt is feltárt. A hibás nevű példányokat a másolaton kívül megőriztem, a hiányzó követett útvonalakat a HEAD-ből állítottam vissza. A szakmai öt fájl lenyomata ettől nem változott. A helyreállítás után pontosan az öt patchfájl volt módosítva; az E49-javaslat után hét, a friss E51-méréssel kilenc. Részletek: [_git_metaadat.json](KULSO_CODEX_karoli_bevitel_2026-12-18_git_metaadat.json).

Az ötödik kör végleges `.md` összesítője befejezett, zöld kört dokumentál, ezért bevontam. A `_v1` és `_v2` változatokat nem használtam.

| Sorrend | Bemeneti diff | `apply --check` | `apply` | Ütközés |
|---|---|---:|---:|---|
| 1 | [KULSO_CODEX_karoli_szotari_alak_2026-12-16.diff](KULSO_CODEX_karoli_szotari_alak_2026-12-16.diff) | 0 | 0 | nincs |
| 2 | [KULSO_CODEX_karoli_tovalto_2026-12-16.diff](KULSO_CODEX_karoli_tovalto_2026-12-16.diff) | 0 | 0 | nincs |
| 3 | [KULSO_CODEX_karoli_ragos_2026-12-16.diff](KULSO_CODEX_karoli_ragos_2026-12-16.diff) | 0 | 0 | nincs |
| 4 | [KULSO_CODEX_karoli_4kor_2026-12-17.diff](KULSO_CODEX_karoli_4kor_2026-12-17.diff) | 0 | 0 | nincs |
| 5 | [KULSO_CODEX_karoli_5kor_2026-12-17.diff](KULSO_CODEX_karoli_5kor_2026-12-17.diff) | 0 | 0 | nincs |

## Összevont patch

[KULSO_CODEX_karoli_bevitel_2026-12-18.diff](KULSO_CODEX_karoli_bevitel_2026-12-18.diff), SHA256: `88bc58635b5b73a87d2d116705f8fe78a2ca80908e5b936736d9a346469045f9`.

A kódot, teszteket, `--teljes` számlálóbővítést, a generátorral előállított 66 824 soros táblát és **külön javaslatként az E49 két adatváltozását**, továbbá az új E51-ítélettáblát és mérési kapcsolósort tartalmazza. A generált tábla kézi tartalmi szerkesztése nem történt. Azonos időbélyeggel a generátor külön kimenete bájtra egyezik a jelölttel; a fejléc forráshashét, nyolc oszlopát és a lexikon teljes alakhalmazát is ellenőriztem.

| Fájl | Hozzáadott sor | Törölt sor |
|---|---:|---:|
| `adat/hibaokok.tsv` | 1 | 1 |
| `adat/javitosor_ok.tsv` | 1 | 0 |
| `adat/szamlalo_meresek.tsv` | 1 | 1 |
| `adat/szoto/karoli_szotari_alak.tsv` | 2062 | 2062 |
| `eszkozok/folt_szamlalo.py` | 61 | 13 |
| `eszkozok/szoto/hibrid.py` | 704 | 11 |
| `eszkozok/szoto/teszt_hibrid_szotari_alak.py` | 531 | 0 |
| `eszkozok/teszt_folt_szamlalo.py` | 75 | 0 |
| `naplok/KULSO_CODEX_karoli_bevitel_2026-12-18_E51_meres.tsv` | 104 | 0 |
| **Összesen: 9 fájl** | **3540** | **2088** |

Gépi statisztika: [_statisztika.tsv](KULSO_CODEX_karoli_bevitel_2026-12-18_statisztika.tsv). A végleges diffet egy további, saját Git-metaadatokkal és indexszel rendelkező másolaton a meglévő HEAD nyolc fájljára és az új E51-mérő TSV-re alkalmaztam: `git apply --check` 0, `git apply` 0; **9/9 fájl bájtra egyezik** a végleges munkamásolattal. Napló: [_E51_patch_ellenorzes.txt](KULSO_CODEX_karoli_bevitel_2026-12-18_E51_patch_ellenorzes.txt).

A korábbi, Git nélküli segédpróbák a globális sorvég-beállítás miatt CRLF-re alakították a TSV-ket; normalizálva egyeztek. A végleges próba saját Git-checkoutja a repó `.gitattributes` szabályait használta. Az üres utolsó TSV-mezőt határoló tabulátorokat megőriztem; a kiegészítő `--whitespace=error` próba nem használható ezek tiltására.

## Közös zár és tesztek

A zár első írási hibáját a sandbox okozta: `PC\bases` teljes hozzáférést kap a `.pardes` mappához, a sandboxcsoport csak olvasást. A felhasználó engedélyével a futtatás `require_escalated` módban történt. ACL-átírás, másik zárút, zárat kihagyó kapcsoló és hamis `GITHUB_ACTIONS` környezet nem volt. A valódi `C:\Users\bases\.pardes\ellenorzes.zar` védte a futásokat; a generáló CI-lépés a gép kizárólagos sorában, majd a futtató saját közös zára alatt futott.

| Teszt | Eredmény |
|---|---|
| `python eszkozok/teszt_futtat.py`, teljes, nem gyors | 27 fájl végigfutott: 24 zöld, 2 ismert helyi, 1 Git-környezet miatti bukás; nyers kilépés 1 |
| Az érintett `teszt_indito` újrafutása a Git-metaadatok pótlása után | 116 teszt, 0 hiba, 1 kihagyás; kilépés 0 |
| `szoto/teszt_hibrid_szotari_alak.py` | 108/108; kilépés 0 |
| `teszt_szotari_gerinc.py` (a workflow kapcsolódó szótári tesztje) | 106/106; kilépés 0 |
| `teszt_folt_szamlalo.py` | 53/53; kilépés 0 |

A teljes parancs eredeti 1-es kódját nem nevezem át 0-ra. A Git-környezet javítása után az emiatt elbukott teljes tesztfájlt futtattam újra; az eredmény így a két futás együttese. A teljes sor két ismert helyi bukása: `teszt_angol_javitott.py::TestAngolAdatbazis.test_bdb_hivatkozas_javitasok_az_angol_szovegben` és `teszt_bdb_vers_jelentes.py::Tabla.test_karoli_f85_es_tahot`. Ezeket a változatlan futtató a HEAD meglévő ismert-listájából minősítette; új kivételt nem vettem fel. A kihagyások a nyers naplóban látszanak, köztük a hiányzó Node miatti szintaxispróba. A teljes futás WSL Python 3.12.3-at és a változatlan, 2026-12-13-i WSL-natív DB-t használta; az új TSV DB-importját ez nem bizonyítja.

A szintteszt és arculati teszt is futott, zöld lett. Az olvasói mérce 2/18 oldal eltérését jelezte (`/szo/G0264`, `/1Moz/1/5`), de a futtató szabálya szerint ez figyelmeztetés, a fájl kilépése 0. Mércét nem írtam át.

Naplók: [_teljes_teszt_folytatas.txt](KULSO_CODEX_karoli_bevitel_2026-12-18_teljes_teszt_folytatas.txt), [_git_teszt_ujra.txt](KULSO_CODEX_karoli_bevitel_2026-12-18_git_teszt_ujra.txt), [_hibrid_teszt.txt](KULSO_CODEX_karoli_bevitel_2026-12-18_hibrid_teszt.txt), [_szotari_gerinc_teszt.txt](KULSO_CODEX_karoli_bevitel_2026-12-18_szotari_gerinc_teszt.txt), [_szamlalo_teszt.txt](KULSO_CODEX_karoli_bevitel_2026-12-18_szamlalo_teszt.txt).

## Kapuk

| Lépés | Eredmény és hatókör |
|---|---|
| K1 csv és K2 stdout/stderr UTF-8 | A négy ténylegesen módosított Python-fájlon a változatlan `kis_kapuk.csv_hibak` és `wrapper_hiba` függvényei: 0 hiba |
| Generált fejléc, forráshash, teljes lexikon és 8 oszlop | 66 824 sor, rendben; azonos időbélyegű újragenerálás bájtra egyezik |
| `push_elott.py --ci-egyezes` | 0; a lépéslista egyezik a workflow-val |
| `indulo_teher.py --kapu` | 0; a HEAD-ből vett CLAUDE.md 12 592 bájt, korlát 12 600 |
| E49 első munkafa-futás, `--alap HEAD --fej - --futtat` | 1; új `levének` kivétel okkötés nélkül |
| E49 a feladatban kért adatsorjavaslattal, ugyanezekkel a kapcsolókkal | 0; a tényleges munkafát ellenőrzi, és az élő teljes számláló 1 004, egyezik az `utana` értékével |
| E51 `szamlalo_pontossag.py --allapot`, friss mérés | 0 a meglévő figyelmeztető módban; a Károli-mérés friss, de a mért teljesség 0,24, küszöb alatt |
| `ellenorzes/futtat.py --valtozott` a korábbi hétfájlos jelöltre | 0; gép során és a közös zárral; fájlszintű vizsgálat, commit-diff szerinti leminősítés nélkül |
| `push_elott.py --reszleges` | 0, de 0 commitolt változást lát; a patchre nem ad teljes PR-kapu-igazolást |

A munkafa-futtató E49 rovata diff-refek nélkül üres: az érdemi E49-eredmény a külön `--fej -` futásból származik. A commitüzenet-, PR- és commit-diffhez kötött ellenőrzéseket ez a commit nélküli csomag nem tudja teljes CI-futásként igazolni. A munkafa-futtató további meglévő figyelmeztetéseit a teljes napló tartalmazza.

A részleges CLI első futása a külső zár miatt sorvédelmi jelzést adott; ezért megismételtem a helyes **gép sora → közös zár → CLI** sorrendben, szintén 0 lett. A teljes push-kaput nem indítottam el. A részleges CLI „push mehet” kimenete itt a változatlan HEAD-re vonatkozik, nem a nem commitolt jelöltre.

E51: az új Károli-mérés sorhiány- és elavultsági gondját a friss ítélettábla lezárja; a mért 0,24-es teljesség azonban érdemi hiány. A többi ok korábbi figyelmeztetéseit nem módosítottam. A részletes, friss E51-napló a fenti új mérési szakaszban található.

Naplók: [_tartalmi_kapuk.txt](KULSO_CODEX_karoli_bevitel_2026-12-18_tartalmi_kapuk.txt), [_folt_kapu_javaslattal.txt](KULSO_CODEX_karoli_bevitel_2026-12-18_folt_kapu_javaslattal.txt), [_ci_szabalyok_munkafa.txt](KULSO_CODEX_karoli_bevitel_2026-12-18_ci_szabalyok_munkafa.txt), [_szamlalo_pontossag_allapot.txt](KULSO_CODEX_karoli_bevitel_2026-12-18_szamlalo_pontossag_allapot.txt), [_push_reszleges_sorban.txt](KULSO_CODEX_karoli_bevitel_2026-12-18_push_reszleges_sorban.txt).

## Külön jelölt E49-adatjavaslat és modellproveniencia

A feladat kifejezett kivétele szerint az E49 által kért adatjavaslat készült el; szakmai kódjavítás nem történt. A szükséges `utana` értéket élő méréssel állítottam elő, majd ellenőriztem az adatsorokat. A diffben külön kezelendő:

- `adat/javitosor_ok.tsv`: `eszkozok/szoto/hibrid.py:KIVETEL` / `levének` → `KAROLI-SZOTARI-ALAK`.
- `adat/hibaokok.tsv`: a meglévő ok sora frissítve a teljes számlálóparancsra, `elotte=3008`, `utana=1004`, `allapot=nyitott`; a régi proveniencia megőrzésével, az új mérésekkel és körönkénti modellekkel kiegészítve. Az „előtte” itt a mostani HEAD-re újramért alap, nem a történeti 247-es mérés.

Önállóan is megtekinthető: [_hibaok_javaslat.tsv](KULSO_CODEX_karoli_bevitel_2026-12-18_hibaok_javaslat.tsv), [_javitosor_javaslat.tsv](KULSO_CODEX_karoli_bevitel_2026-12-18_javitosor_javaslat.tsv). Mindkettő benne van az összevont diffben. A SEMA 2.88–2.89 szerinti E49-ellenőrzés zöld; ez nem helyettesíti a külön E51 pontossági mérését.

| Kör | Szakmai modell | Ellenőrző modell; forrás |
|---|---|---|
| 1., szótári alak | GPT-6 Codex, pontos változat nem látható | gpt-6-luna; az 1. kör végleges összesítőjének fejléce |
| 2., tőváltó | gpt-6-luna | gpt-5.6-luna; a 2. kör fejléce, spawn_agent paraméterként dokumentálva |
| 3., ragos | GPT-6-alapú Codex; utóellenőrzés gpt-6.1-sol | gpt-5.6-luna; a 3. kör fejléce |
| 4. | gpt-6.1-sol | gpt-5.6-luna; a 4. kör fejléce, spawn_agent / modelllista |
| 5. | gpt-6.1-sol | gpt-5.6-luna; az 5. kör fejléce, a javított párra friss ellenőrzéssel |
| Jelen összecsomagolás, környezet és mérések | GPT-6-alapú Codex, pontos változat nem hozzáférhető | nincs alágens; a session fejlesztői környezetleírása |

A korábbi körök modelljei átvett történeti állítások, nem ebben a menetben újrafuttatott bírálatok. Kért modellnevet nem másoltam tényleges azonosítóként.

scope=mai HEAD és öt végleges diff, regressziók, tényleges munkafa-kapuk, teljes és motívumszavas számlálás, meres.py | forras=a mellékelt parancsnaplók; alap_HEAD=2ce83781cb75d87420e1b38ba2afd8fa15aa4765; jelölt_hibrid_sha256=b4321e61ef59ad4e6a00f09549e7ce6fce872ec3636f80a5dbad96718ca8033e; végleges_patch_sha256=88bc58635b5b73a87d2d116705f8fe78a2ca80908e5b936736d9a346469045f9 | modell=GPT-6-alapú Codex, pontos változat nem hozzáférhető; forrás=session fejlesztői környezetleírása | ts=2026-12-18T16:26:19.759643+00:00

## Átadás a gazdának

Javasolt **egy commit**, `F241: a Károli-szótövező öt körének bevitele és teljes számlálója`, a kilenc fájllal együtt. Az egymásra épülő kódot, regressziós próbákat, generált táblát és E49-kötést ne válassza szét működésképtelen köztes állapotra. A friss E51-mérés már a csomagban van; alacsony teljességét a gazda értékelje ki, a számláló javítása külön feladat legyen. Szükség esetén másik szerző tételes ellenőrzése külön is elvégezhető. A Co-Authored-By sor a commit tényleges modellazonosításából származzon.

A gazda teendői:

1. Az aktuális main-en ellenőrizze és alkalmazza a végleges patch-et; a generált TSV-t a generátorral állítsa elő, tartalmi eltérés esetén álljon meg.
2. Értékelje ki a friss E51-mérés 16 hatókörbe eső álnegatívját. A számláló bővítését külön, célzott javításként, új pontossági és teljességi ellenőrzéssel készítse elő. Az 1 004 jelölt nem jelent 1 004 tételesen igazolt hibát; a 60 soros pontossági minta és az ismert helyek teljessége külön mutató.
3. A végleges commitolt diffen futtassa a változásfüggő CI-lépéseket és a `push_elott.py --reszleges` parancsot; a teljes push-kaput **a gép során át** futtassa. A jelen részleges CLI 0-s kódja ezt nem váltja ki.
4. A teljes olvasótesztet megfelelő Git-környezetből ismételje meg, ha a bevitel vagy a DB-bemenet az itt ellenőrzött jelölthöz képest változik. Az új TSV DB-be importálása/frissessége külön ellenőrzendő.

PR-leírás vázlata:

> A Károli-szótövező öt egymásra épülő körét vezeti be, kiterjeszti a teljes lexikon számlálóját, és a generátorral frissíti a 66 824 soros szótárialak-táblát. Az új `levének` kivétel hibaok-kötést kap.
>
> Azonos számlálódefinícióval a teljes jelöltszám 3 008 → 1 004, a tiszta motívumvizsgálat 0 → 0; a független CK-minta 81/113 → 84/113, K nélkül 61/93 → 64/93. Regressziók: 108/108, 106/106, 53/53. E49 élő számlálóval rendben. A teljes olvasóteszt Git-környezet miatti hibáját az érintett 116 teszt sikeres újrafutása lezárta; két korábbi ismert helyi bukás megmaradt.
>
> Friss E51-mérés: a 60 soros mintán 59 valódi és 1 nem eldönthető (pontosság 1,00); 21 élő ismert hibás helyből 5 megtalált (teljesség 0,24, a küszöb alatt). A mérés friss és a diffben van, elfogadási kivétel nélkül. Nyitott: a teljességi hiány külön javítási feladata és a commitolt jelölt CI/push-kapuja. A helyi részleges CLI a commit nélküli állapotban 0 commitolt fájlt látott.

A repóban csak új `naplok/` fájlok keletkeztek, illetve a jelen feladat már létrehozott naplói frissültek. A követett források és a feladat előtti idegen módosítások érintetlenek. Más kérdésfájlt nem kezdtem el. Commit, push, eredeti repó ágváltása, worktree és teljes push-kapu nem történt. A használt közös zár a lezárás után felszabadult; idegen zárat vagy folyamatot nem töröltem és nem állítottam le.
