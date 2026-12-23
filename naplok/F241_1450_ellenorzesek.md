# F241: a #1450 független ellenőrzései (szó szerint)

## Független ellenőrzés — 1. ellenőrzés

ELTÉRÉS: 7 tétel

Tárgy: basesoft777/Bible-Study#1450 (brief fájlnevét a megbízás nem adott; a mérce a megbízás öt része és a PR leírása). Tartomány: `origin/main..c17167bb1` (merge-base fbdea9466). Szint: teljes.
Az 1–4. rész próbái először a 82cb975c0-n futottak; a `kesz`- és az LSJ-próbák, valamint a beolvasztó tesztje a c17167bb1-en megismételve, azonos eredménnyel. A régi alak mérése (3. eltérés, G4088, gyűjtőág) csak a 82cb975c0-n futott; a `82cb975c0..c17167bb1` diff ezt a kódot nem érinti.
Modell: kért `opus`, tényleges Claude Opus 5.6 (`claude-opus-5-6`): egyezik.
Módszer: saját próbasértések ideiglenes repókban, a gyűjtőág külön munkafájában (bf3ead404) és a teszt segédfüggvényeivel; a repóba semmi nem került.

## Eltérések, súlyossági sorrendben

1. **`kesz`: a task merge-commitban eltüntetheti a gyűjtőág más munkáját, és KÉSZ lesz. Ezt ez a PR hozta be.** A `behozott_utak` (`eszkozok/terv_futtat.py`) a merge-commitokat kihagyja (`--no-merges`), és ami a main állapotával egyezik, azt behozottnak veszi.
   - A1: a gyűjtőág javította az `adat/x.tsv`-t, a task a main beolvasztásakor a main változatát választotta: `KÉSZ … 1 változott fájl, mind írható`.
   - A10: a gyűjtőág új fájlját a task a merge-commitban törölte: KÉSZ.
   - Kontroll: kivétel nélkül (`behozott_utak` → üres halmaz) mindkettő `NEM … írhatón kívül: adat/x.tsv`, ill. `adat/gy_uj.tsv`.
   - Javaslat: csak az a fájl legyen kivétel, amelyet a gyűjtőág (`a`) a saját main-alapjához képest nem változtatott.
2. **`sajat_sornaplo`: tanú nélküli napló átcsúszik (5. rész).** Az `orzo` tesztnek csak léteznie, bekötve és zöldnek kell lennie; azt semmi nem nézi, hogy a teszt ezt a láncot vagy ezt a táblát őrzi-e (`sornaplo_hiba`, `eszkozok/beolvaszto/beolvaszt.py:2287`).
   - A `sece_itelet` naplójába kitalált szót és nem létező tanút írtam. Tanúkapus mérés: 2 hiba, kilépés 1. A fejléchez téve: `fajta=sajat_sornaplo | orzo=eszkozok/teszt_versmegf_javitas.py` → `RENDBEN`, kilépés 0. Közben a napló a táblával sem egyezett.
   - Részleges védelem: ha ugyanarra a táblára másik, tanúkapus napló is van, annak utómérése a rontott naplót elkapta (`sece`: 1 hiba, a visszajátszáson). Ez csak a táblával nem egyező naplónál segít; az idegen láncnál is elmarad a tanúkapu.
   - A valódi esetre a megoldás jó: a `versszam` napló a saját őrzőjével zöld, 21 sor törlése után bukik (9 teszthiba).
   - Javaslat: a kódban zárt lista lánc + tábla + őrző hármasokkal (ma egyetlen sor: `versszam`).
3. **A régi alak próbája a Strong nélküli LXX-szavak egy részét továbbra sem látja.** A G4088 esete javítva, de két rés maradt:
   - 6887 Strong nélküli Macula-token görög alakja az LXX_OS-ben sehol nincs meg; ezek nem kerülnek a `strongtalan` listára, tehát jelzés nélkül kimaradnak. Legalább 196-nak van a mérce szerint rokon Strong-lemmája (pl. Dán 3:28 λατρευσωσι ~ G2999, προσκυνησωσι ~ G4353).
   - A rövid szavak ragozott alakja nem rokon: `_rokon_gorog` hamis a λογω/λογος, οδον/οδος, υιου/υιος, θεου/θεος párra, mert a négy betű a ragot is tartalmazza. Valódi adaton durva tőméréssel 350 ilyen token–lemma pár van; sok közülük téves tőegyezés (pl. Ἀμμών ~ ἄμμος), de van köztük valódi is (Ámós 8:11 διψαν ~ G1373).
4. **LSJ: a `modszer` oszlop nincs a lenyomatban.** Az `LSJ_LISTA_SHA1` csak a 292 kulcsot köti, pedig a felmentés a `modszer` szerint dől el. A meg nem ítélt `gepi_lemma_egyezes` sorok átnevezésével a megítélt 60 gépi sor átment (eredetileg 0), a lenyomat nem jelzett. Javaslat: a (strong, tipus, modszer) hármasok lenyomata.
5. **LSJ: hiányzó ítéletfájlnál a két nem jó sor bemehet.** Ha az `lsj_vak_itelet.tsv` nincs a fában, a rendes feltételek élnek; 98% feletti mért tanúval ekkor a G1390 és a G1650 is `rendben`. A fájl ma sem a mainen, sem a gyűjtőágon nincs. A nem `ep_` sorokból számolt arány 169/171 = 98,8%, tehát a helyzet reális. A README ezt a viselkedést leírja, de a „csak a jó sor” feltételt megkerüli. Javaslat: a 292 kulcson a hiányzó ítéletfájl legyen hiba.
6. **CI: meglévő védő teszt eltűnése zöld.** Az `adatvedelem_tesztek.py` minden hiányzó fájlt csak kiír: üres fában `0 lépés futott, 0 bukott, 4 hiányzik`, kilépés 0. Nem néma, de nem is buktat. A mainen már meglévő `teszt_beolvaszto.py`, `teszt_versmegf_javitas.py` és `beolvaszt.py` törlése vagy átnevezése így zölden menne át. Javaslat: ezek kötelezők, hiányozni csak név szerint felsorolt függő tétel hiányozhat.
7. **`kesz`: a main javításának visszacsinálása nem látszik. Régi vakfolt, nem ez a PR hozta be.** Ha a task a behozott main-változtatást a gyűjtőág régi tartalmára állítja vissza, az `a..b` diffben a fájl nem szerepel. KÉSZ lett: saját visszaállító commit (A2), `-s ours` merge (A2b), a main által törölt fájl visszahozása (A3), a main új fájljának törlése (A6b). A kivétel nélküli kontroll az A2-re és az A6b-re szintén KÉSZ. A gyűjtőág mainbe olvadásakor a main javítása elveszhet.

## Táblázat

| pont | eredmény | fájl | parancs / indok |
|---|---|---|---|
| 0. modell | OK | `.claude/agents/fuggetlen-ellenor.md:5` | kért opus, tényleges Opus 5.6 |
| 1. saját tilos fájl, squash, több szülő | OK | `eszkozok/terv_futtat.py` | A4 squash + `b.py`: NEM; A7 háromszülős merge: NEM; A9 merge-commitban írt új tartalom: NEM. Squashnál a main fájljai is a taskéi (túl szigorú, nem téves zöld) |
| 1. a mainnel közös fájl átírása | OK | ugyanott | A2c más tartalom: NEM; A8 a mainnel azonos tartalmat író saját commit: NEM |
| 1. átnevezett, törölt fájl | OK | ugyanott | A5 behozott fájl átnevezése: NEM, mindkét út; A6 törlése: NEM. Kivétel: A3, A6b, A10 (1. és 7. eltérés) |
| 1. merge-feloldásban eltüntetett munka | ELTÉRÉS | ugyanott | A1, A10; 1. eltérés |
| 1. main változtatásának visszacsinálása | ELTÉRÉS | ugyanott | A2, A2b, A3, A6b; 7. eltérés |
| 2. G4088 | OK | `eszkozok/beolvaszto/beolvaszt.py` | מָרָא → מָרָה: régi kód `None` (átengedi), új kód `regi_proba_nem_eldontheto` (RUT 1:20!9 ~ πικράν) |
| 2. tömeges téves elutasítás a beírt cseréken | OK | ugyanott | a gyűjtőág 154 cseréjén régi és új kód azonos: `sece_itelet` 40/40 átmegy; `sece` 107/114 átmegy, 7 bukik mindkettővel. A `sece` naplójában nincs próbamező, ott a próbát én képeztem (`hibas::<tanúhelyek>::gepi`); a 7-ből a két `regi_alak_valos` (00023, 00026) már visszavont sor |
| 2. új csere várható többletmunkája | OK (megjegyzés) | ugyanott | 400 véletlen görög Strongból 157 kapott legalább egy bizonytalan rokon párt; van köztük téves (κατεσθίω ~ κατέσπασεν). Csak kézi ítéletet kér, és csak ha a héber szó is egyezik |
| 2. teljes lefedettség | ELTÉRÉS | ugyanott | 3. eltérés |
| 3. hiányzó tesztfájl | ELTÉRÉS | `eszkozok/adatvedelem_tesztek.py` | 6. eltérés |
| 3. bukó teszt pirosra visz | OK | `.github/workflows/ellenorzes.yml` | bukó teszttel `bash -e` alatt kilépés 1; a `feladatkovetes` jobban nincs rajta `continue-on-error`. Valódi piros CI-futást nem indítottam |
| 3. gyűjtőágra menő PR | OK, feltétellel | ugyanott | a `pull_request` ágra nem szűr; a gyűjtőágra menő #1445-ön a `feladatkovetes` futott, és bukott. Az új lépés ott csak akkor él, ha ez a PR a gyűjtőágba is bekerül. Drafton nem fut. **A piros ott nem akadályoz:** a gyűjtőág nem védett (a GitHub 404-et ad), és a #1445 01:13:43-kor (UTC), a CI befejezése előtt olvadt be; a `feladatkovetes` 01:14:26-kor bukott (E18 lépés) |
| 4. csak PERSEUS_XML | OK | `eszkozok/beolvaszto/beolvaszt.py` | más név és más család: betöltési hiba; más, nem mért tanú: `tanu_nelkul`; `magaban=nem`: `tanu_nelkul` |
| 4. csak a 292 kulcs | OK | ugyanott | a `4f49f9249` listája 292 kulcs, azonos a kódéval; G0002: `tanu_nelkul`; más tábla: `mert_hatokor`; kettőzött kulcsmező: hiba |
| 4. valódi ítéletfájl, gyenge arányok | OK | ugyanott | bemegy 52 + 24 + 33 = 109; nem megy be G1390, G1650 és a 181 gépi sor |
| 4. hamisított vagy hiányos ítéletfájl | OK | ugyanott | G1390 átírva vagy törölve: hiba, a futás megáll |
| 4. `modszer` hamisítása | ELTÉRÉS | ugyanott | 4. eltérés |
| 4. hiányzó ítéletfájl | ELTÉRÉS | ugyanott | 5. eltérés |
| 4. más tanú cáfolata | OK | ugyanott | `TAHOT … cafol`: `ellentmondo`. Csak a csere-sorba beírt cáfolatot látja |
| 5. `sajat_sornaplo` | ELTÉRÉS | `eszkozok/beolvaszto/beolvaszt.py:2287` | 2. eltérés |
| 5. hiányzó, be nem kötött, piros őrző; fajta nélküli napló | OK | `teszt_beolvaszto.py` `test_s1_sajat_sornaplo` | mind bukik, ahogy kell |
| CI a fejen | OK | futás 51292006179 | `ellenorzes`: success, minden job zöld; `81 teszt, 0 hiba`; `2 lépés futott, 0 bukott, 2 hiányzik` (`teszt_elszamolas.py`, beolvasztási napló) |
| helyi tesztek | OK | — | `teszt_beolvaszto.py` 81/81 (c17167bb1); `teszt_terv_taskok.py` 53/53 és `teszt_adatvedelem_tesztek.py` 3/3 (82cb975c0); `push_elott.py --ci-egyezes` egyezik |
| code-review | OK | — | `medium 1450`: 5 lelet, mind az öt saját próbával igazolva (1., 2., 3., 4., 6. eltérés) |
| A1–A6 | nem érintett | — | a diffben nincs tartalmi réteg |
| kiszűrt sorok, kulcstartomány, táblák sorszáma | OK | — | a diff 9 fájl, `.tsv` nincs köztük: minden táblánál Δ = 0 |
| nulla-diff hatóköre | OK | — | adat és generált lap nem változik; a kapuk ítélete változik |
| a brief G, D és ⛔ pontjai | NEM ELLENŐRIZHETŐ | — | a megbízás nem adott briefet |

## Megjegyzések (nem számolt tételek)

- **Az LSJ-ítélet a kulcsra szól, nem a szövegre.** A tanúkapu a G0111-en kitalált `uj` szöveget is elfogadott, ha a tanú idézete megvan az eredménytáblában. A vak ítélet viszont egy konkrét szócikkszövegről szólt. Beíráskor érdemes az `uj` mezőt a `lsj_csere.tsv` szövegéhez kötni.
- A gyűjtőág `versszam` naplójának fejlécében még nincs `fajta` és `orzo`: amíg nem kerül bele, az utómérése bukik (82cb975c0-n mérve: 926 hiba).

## Fő parancsok

- `python eszkozok/beolvaszto/beolvaszt.py utomeres naplok/BEOLVASZTAS/<lánc>/naplo.tsv` (a gyűjtőág munkafájában, a fej kódjával)
- `gh run view 51292006179 --json conclusion,jobs`, és a `feladatkovetes` job naplója
- `git diff --numstat origin/main...c17167bb1`
- saját próbák: `kesz_proba.py`, `kesz_regi.py`, `lsj_proba.py`, `regi_proba3.py`, `rovid.py` (a munkamenet ideiglenes mappájában)


## Független ellenőrzés — 2. ellenőrzés

ELTÉRÉS: 3 tétel

Tárgy: basesoft777/Bible-Study#1450, 2. ellenőrzés, csak a különbségre. Brief nincs; a mérce az 1. ellenőrzés hét eltérése. Tartomány: `c17167bb1..4ca5847f5` (menet közben bővült az `5f3b450a7`-ről). Szint: teljes, erre a tartományra.
Modell: kért `opus`, tényleges Claude Opus 5.6 (`claude-opus-5-6`): egyezik.
Módszer: az 1. ellenőrzés próbasértései megismételve ideiglenes repókban, leválasztott munkafában; a gyűjtőágon a `bf3ead404` és a `4ca5847f5` commit nélküli egyesítésén. A munkafa eltávolítva, a repóba semmi nem került.
A `kesz`-próbák a `4ca5847f5`-ön futottak. A beolvasztó, az LSJ- és a CI-szkript próbái egy része az `5f3b450a7`-en futott; a két fej között ezek a fájlok nem változtak.

## Az 1. ellenőrzés hét eltérése

| # | tárgy | állapot |
|---|---|---|
| 1 | merge-ben eltüntetett gyűjtőági munka | megszűnt (A1, A10: NEM) |
| 2 | idegen őrzővel felmentett napló | az eredeti eset megszűnt; szűk rés maradt (2. eltérés) |
| 3 | régi alak próbája, LXX | megszűnt a leírt esetekre; a maradék korlátot a README kimondja |
| 4 | `modszer` átírása | megszűnt |
| 5 | hiányzó ítéletfájl | megszűnt |
| 6 | törölt kötelező tesztfájl | megszűnt |
| 7 | a main változtatásának visszacsinálása | az A2, A2b, A3, A6b megszűnt; más úton még elveszhet (1. eltérés) |

## Eltérések, súlyossági sorrendben

1. **`kesz`: a main változtatása teljesen elveszhet, és az ítélet KÉSZ.** Két külön eset:
   - **Figyelmeztetéssel KÉSZ.** Írható fájlnál a „továbbírt” ágba nemcsak a részleges, hanem a teljes elvesztés is beleesik, ha a fájl nem pontosan a régi állapotára állt vissza:
     - C1: a task a main előtt írta az `eszkozok/a.py`-t, majd `-s ours` módon olvasztotta be a maint. A main sora teljesen eltűnt.
     - C2: a main-merge után a task a main sora nélkül írta felül a fájlt.
     - C4: a task törölte a main által módosított fájlt.
   - **Figyelmeztetés nélkül KÉSZ.** B3: ugyanazt a fájlt a gyűjtőág is, a main is módosította (más sorban), a task `-s ours` módon a gyűjtőág változatát tartotta meg. Ezt az `5f3b450a7` sem fogta meg; a 7. eltérés maradéka.
   - **A figyelmeztetés nem elég.** A szabályos esetnél (B1, tiszta merge) ugyanaz a szöveg jön, tehát nem különböztet meg. Csak a stderr-re megy; a kapitány menete viszont az egyetlen `KÉSZ`/`NEM` sort és a kilépési kódot olvassa (`.claude/commands/terv-futtat.md:14`).
   - **Javaslat:** `git merge-file -p <b változata> <közös alap> <main-állapot>`. Ha az eredmény azonos a `b` változatával, a main változtatása megvan, nem kell figyelmeztetés; ha tisztán lefut, de eltér, a main változtatása hiányzik: NEM; ha ütközik: figyelmeztetés a KÉSZ sorban is. Kipróbálva: B1 azonos, C1 tiszta és eltér, azonos sor átírása ütközik. A gyűjtőág által is írt fájlokra is futhat, így a B3-at is megfogná (ezt nem próbáltam).
2. **A CI-lépés a gyűjtőágon piros lesz, a naplófejléc javítása után is.** Nem ez a diff okozza, de ez a PR köti be a lépést.
   - A `test_q1_regi_proba` és a `test_q2_regi_lista_valtozatlan` a csupasz `bf3ead404`-en is bukik: `a regi 0-szer áll a cellában`. A `_sece_repo` (`eszkozok/beolvaszto/teszt_beolvaszto.py:2522`) az élő SECE-táblából másol sorokat, a gyűjtőág pedig ezeket már kijavította.
   - A gyűjtőág mainbe olvadásakor a main CI-je is piros lenne.
   - Javaslat: a teszt a régi cellaszöveget rögzítve tartalmazza, ne az élő táblából vegye.
   - Ettől külön: a `versszam` napló fejlécébe kell a `fajta=sajat_sornaplo | orzo=eszkozok/teszt_versmegf_javitas.py`; enélkül 926 hiba. Ezzel az utómérése zöld.
3. **A `versszam` mentesség a napló helyéhez nincs kötve (szűk rés).** Egy második, kitalált napló (`naplok/BEOLVASZTAS/hamis/naplo.tsv`, `lanc=versszam`, ugyanarra a táblára, nem létező `NINCS_ILYEN` tanúval) `RENDBEN`, kilépés 0. Javaslat: a zárt lista sora a napló útvonalát is tartalmazza.

## A külön kérdés

**Van-e olyan eset, amelyet az `5f3b450a7` elkapott, és most figyelmeztetés nélkül KÉSZ? Nincs.** A régi halmaz (`(fo - gyujto) & eltero`) most két részre oszlik: `- irt` mindig NEM, `& irt` mindig figyelmeztet. Elkapott volt, és most figyelmeztetéssel KÉSZ: B1 (jogosan), C2, C4 és C1 (nem jogosan). A B1-et az `5f3b450a7`-en futtattam (NEM); a C1, a C2 és a C4 ottani NEM ítélete a kódból következik, külön nem futtattam.

## Táblázat

| pont | eredmény | fájl | parancs / indok |
|---|---|---|---|
| 0. modell | OK | — | kért opus, tényleges Opus 5.6 |
| 1. A1, A10 | OK | `eszkozok/terv_futtat.py` | `NEM … írhatón kívül: adat/x.tsv`, ill. `adat/gy_uj.tsv` |
| 7. A2, A2b, A3, A6b | OK | ugyanott | mind `NEM … a main változtatása visszacsinálva` |
| 7. írható fájl pontosan a régi állapotra (C3) | OK | ugyanott | NEM |
| 7. teljes elvesztés más úton (C1, C2, C4, B3) | ELTÉRÉS | ugyanott | 1. eltérés |
| többi régi próba (A2c, A4–A9) | OK | ugyanott | mind NEM, mint korábban |
| szabályos task: továbbírt írható fájl (B1), a gyűjtőág hozta be a maint (B5) | OK | ugyanott | KÉSZ; a B1 az `5f3b450a7`-en még tévesen NEM volt |
| szabályos task: a gyűjtőág és a main ugyanazt a nem írható fájlt írta, tiszta merge (B4) | OK (megjegyzés) | ugyanott | NEM. Túl szigorú, de a kód szerint a `c17167bb1` is így ítélt (`b` eltér a main-állapottól); nem új hiba |
| 2. idegen lánc a `versszam` őrzőjével | OK | `eszkozok/beolvaszto/beolvaszt.py` | `sece_itelet`: `nincs a zárt listán`, kilépés 1 |
| 2. második `versszam` napló | ELTÉRÉS | ugyanott | 3. eltérés |
| 2. valódi naplók | OK | ugyanott | `sece`, `sece_itelet`: RENDBEN; `versszam` a fejléccel RENDBEN, 21 sor törlése után (fejléc mellett) bukik |
| 3. Strong nélküli, az LXX_OS-ben meg nem levő alak | OK | ugyanott | bizonytalan párok: G2999 12 → 13, G4353 0 → 1, G1373 0 → 7 |
| 3. rövid ragozott szó | OK | ugyanott | λογω/λογος, οδον/οδος, υιου/υιος, θεου/θεος: rokon. A durva tőméréssel kimaradó token–lemma pár 350 → 208, sok köztük téves tőegyezés |
| 3. téves elutasítás | OK | ugyanott | a gyűjtőág 154 cseréjén a régi és az új kód ítélete azonos; 400 véletlen Strongból bizonytalan párral 152 → 155 |
| 4. `modszer` átírása (L10–L12) | OK | ugyanott | mindhárom: `eltér a jóváhagyott 292 kulcstól` |
| 5. hiányzó ítéletfájl; G1390, G1650 | OK | ugyanott | hiba, ill. `mert_vak … semmilyen úton`, jó arányokkal is; a valódi ítéletfájllal 52 + 24 + 33 = 109 sor megy be, mint korábban |
| 6. kötelező fájl hiánya | OK | `eszkozok/adatvedelem_tesztek.py` | mindhárom fájlra kilépés 1 (`test_kotelezo_hianya_buktat`); a függő tétel hiánya nem buktat |
| a tesztek megfogják-e a hibát (`kesz`) | OK | `eszkozok/teszt_terv_taskok.py` | négy elrontott változat: 2, 5, 2, 1 bukó teszt. A többi új tesztnél nem végeztem ilyen próbát |
| CI-lépés a mainen | OK | futás 51312121548 | a három kötelező fájl a mainen megvan; `81 teszt, 0 hiba`, `2 lépés futott, 0 bukott, 2 hiányzik`; a mainnel való egyesítés ütközésmentes |
| CI-lépés a gyűjtőágon | ELTÉRÉS | `eszkozok/beolvaszto/teszt_beolvaszto.py:2522` | 2. eltérés; a kötelező fájlok ott is megvannak, a naplófejléccel `5 lépés futott, 1 bukott, 1 hiányzik` |
| CI a fejen | OK | futás 51312121548 | `headSha` = `4ca5847f5`, `success`, minden job zöld |
| helyi tesztek | OK | — | `teszt_terv_taskok.py` 62/62 (`4ca5847f5`); `teszt_adatvedelem_tesztek.py` 4/4, `teszt_beolvaszto.py` 81/81, `teszt_versmegf_javitas.py` 24/24 (`5f3b450a7`) |
| code-review | NEM ELLENŐRIZHETŐ | — | nem futott: a megbízás tiltja az alágenst |
| A1–A6 (tartalmi) | nem érintett | — | a diffben nincs tartalmi réteg |
| kiszűrt sorok, kulcstartomány, táblák sorszáma | OK | — | `git diff --numstat`: 8 fájl, `.tsv` nincs köztük: Δ = 0 |
| nulla-diff hatóköre | OK | — | adat és generált lap nem változik; a kapuk ítélete igen |
| a brief G, D és ⛔ pontjai | NEM ELLENŐRIZHETŐ | — | nincs brief |

## Megjegyzések (nem számolt tételek)

- A `FUGGO` listáról a `teszt_elszamolas.py`-t beolvadás után kézzel kell törölni, erre kapu nincs; addig a későbbi eltűnése zöld marad.
- Az LSJ-ítélet továbbra sem kötődik az `uj` szövegéhez: a G0111-en kitalált szöveg is `rendben` (az 1. ellenőrzés megjegyzése változatlan).

## Fő parancsok

- `git diff c17167bb1..4ca5847f5`; `git merge --no-commit --no-ff 4ca5847f5` a `bf3ead404`-en
- `python eszkozok/beolvaszto/beolvaszt.py utomeres naplok/BEOLVASZTAS/<lánc>/naplo.tsv`
- `python eszkozok/adatvedelem_tesztek.py`; `python eszkozok/teszt_terv_taskok.py`
- `python eszkozok/beolvaszto/teszt_beolvaszto.py test_q1_regi_proba test_q2_regi_lista_valtozatlan` (a `bf3ead404`-en: 2 teszt, 2 hiba)
- `gh run view 51312121548 --json headSha,conclusion,jobs`
- saját próbák: `kesz3.py`, `lsj_proba.py`, `rovid.py`, `rp.py` (a munkamenet ideiglenes mappájában)

## Független ellenőrzés — 3. ellenőrzés

ELTÉRÉS: 2 tétel

Tárgy: basesoft777/Bible-Study#1450, 3. ellenőrzés: szűk utóellenőrzés a 2. ellenőrzés három tételére. Tartomány: `4ca5847f5..e801f2dc3` (egy commit, 5 fájl). Brief nincs. Modell: Claude Opus 5.6 (`claude-opus-5-6`), a kért `opus`-szal egyezik.
Módszer: próbák ideiglenes repókban és leválasztott munkafában (eltávolítva). A teljes tesztsort a megbízás szerint nem futtattam, és a tartományra CI-eredményt nem néztem.

## A 2. ellenőrzés három tétele

| # | tárgy | állapot |
|---|---|---|
| 1 | a main változtatása elveszhet | C1, C2, B3: most NEM. C4 (a task törölte a fájlt): KÉSZ, a kiírt sorban FIGYELEM. Az eredeti esetek megszűntek; a javítás két új, szűkebb hibája lent |
| 2 | a gyűjtőágon bukó `test_q1`, `test_q2` | megszűnt: a #1451 fejével (`519c7f191`) egyesítve zöld |
| 3 | második `versszam` napló | megszűnt: a kitalált napló bukik (`..`-os útvonallal is), a valódi RENDBEN (abszolút úttal is) |

## Eltérések

1. **Szabályos eset tévesen NEM: a main új sorát a task áthelyezi.** Ha a merge-próba tisztán lefut, de az eredmény eltér, az ítélet „elveszett”, a sorhalmazt ilyenkor semmi nem nézi. Pedig a main sora megvan, csak máshol áll.
   - Próba végponttól végpontig (E2): a main a tábla végére fűzte az `r15` sort, a task a rendezett helyére tette. Eredmény: `NEM … a main változtatása visszacsinálva`.
   - Ugyanez, ha a task közben saját sort is ad, vagy ha a main új függvényét a fájl más helyére teszi.
   - Rendezett TSV-knél valós helyzet, és a NEM alól nincs felmentés.
2. **Elvesztés FIGYELEM nélkül KÉSZ, a sorhalmaz-összevetésen át.** Ütközésnél a sorok darabszáma dönt, a helyük nem:
   - **Áthelyezés (E3, végponttól végpontig):** a main egy sort előbbre vitt (`zar()` a műveletek elé), a task a régi helyen hagyta, és mellé írt. A két sorhalmaz azonos, ezért nincs mit ellenőrizni, az eredmény „megvan”: KÉSZ, FIGYELEM nélkül. Két felcserélt sornál ugyanez.
   - **Ismétlődő sor (csak a függvényen próbálva):** a main a `g`-be tett egy `return None` sort, a task azt kihagyta, de az `f`-be írt egyet. A darabszám kijön: „megvan”.
   - Kódfájlnál ez valódi vesztés, de szűk eset: csak ütközésnél, és csak ha a main változtatása áthelyezés vagy a fájlban már meglévő sor.

**Közös javaslat a `main_megmaradt`-ra** (nem próbáltam ki). Mindkét helyen a „kérdéses” (KÉSZ, FIGYELEM a kiírt sorban) a jó ítélet:
   - Tiszta, de eltérő merge-nél: ha a main minden új sora megvan és minden törölt sora hiányzik, „kérdéses”, különben „elveszett”. A C1 így is NEM marad.
   - Ütközésnél: „megvan” csak akkor, ha a két sorhalmaz különbözik, és a main egyetlen új sora sem állt már a régi fájlban; különben „kérdéses”.

## Táblázat

| pont | eredmény | parancs / indok |
|---|---|---|
| C1, C2, B3 | OK | `NEM … a main változtatása visszacsinálva` |
| C4 | OK | `KÉSZ … FIGYELEM, nézd meg, megmaradt-e a main változtatása: eszkozok/a.py` |
| C3, A1, A2b, A3, A6b | OK | NEM, mint korábban |
| B1, B5 | OK | KÉSZ, FIGYELEM nélkül |
| B4 (a gyűjtőág és a main ugyanazt a nem írható fájlt írta) | OK (megjegyzés) | továbbra is NEM az írhatóság miatt; nem új |
| hozzáfűzött TSV-sor (main és task is a végére, mindkét sorrend) | OK | megvan |
| rendezett táblába beszúrt sorok, távol és szomszédosan | OK | megvan |
| teljes sorrend megfordítása; a main átírt sorának áthelyezése | OK | megvan |
| a main új sorának vagy blokkjának áthelyezése | ELTÉRÉS | 1. eltérés |
| sorcsere, sor áthelyezése, ismétlődő sor elvesztése | ELTÉRÉS | 2. eltérés |
| behúzás átírása; a main által törölt sor visszahozása | OK | kérdéses, tehát FIGYELEM |
| ékezetes fájlnév (`adat/árvíz.tsv`) | OK | NEM, az elvesztést látja |
| `test_q1`, `test_q2`, `test_s1` a gyűjtőággal egyesítve | OK | `3 teszt, 0 hiba` |
| `utomeres` a `versszam`, `sece`, `sece_itelet` naplón | OK | mind RENDBEN |
| kitalált `naplok/BEOLVASZTAS/hamis/naplo.tsv` | OK | `nincs a zárt listán`, HIBA: 1 |

## Megjegyzés

A gyűjtőág CI-lépése a #1451 beolvadásáig a `versszam` fejléce miatt piros maradna: a #1451 kerüljön be előbb, vagy ezzel együtt.

## Fő parancsok

- `git diff 4ca5847f5..e801f2dc3`
- `python eszkozok/beolvaszto/teszt_beolvaszto.py test_q1_regi_proba test_q2_regi_lista_valtozatlan test_s1_sajat_sornaplo`
- `python eszkozok/beolvaszto/beolvaszt.py utomeres naplok/BEOLVASZTAS/<lánc>/naplo.tsv`
- saját próbák: `e2e.py` (végponttól végpontig), `mm.py` (a `main_megmaradt` 17 bemenete), a munkamenet ideiglenes mappájában
