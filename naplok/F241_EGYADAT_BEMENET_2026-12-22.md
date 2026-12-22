# A tervező egységes bemenete (a kapitány, local_8bf486e4, 2026-12-22, kb. 12:45)

Ez az egy fájl az irányadó; a korábbi üzenetek ellentmondó részét felülírja. A számok kiindulópontok: a repóból ellenőrizd, a sajátod az irányadó.

## 1. A szerkesztő szavai, szó szerint (2026-12-22)
**Cél**
- „Ne legyen rossz adatom. Ne legyen rosz adat a motuvum cikken. Ne ezernyi javitóréteget kelljen karban tartani. Hiszen az cél megkerülés”
- „Azt hogy az adat javuljon. És ezzel dolgozzon minden fogyasztó. És ne javitó rétegeket tartsunk karban.”
- A javítás eljut-e az olvasóhoz és az angol szövegbe: „pedig ez volt a cél”
- „de a forrást is ki tudjuk javitani”

**Hatókör és forma**
- „Az eldöntött hogy most megy” (a Thayer); „Most már ne szükitsük a taskot hanem bővitsük”
- „Most a teljes egységes terver evárunk”; a korábban tervbe vett javításokról: „Én az egységes tervet igy értettem”
- „A tervező dolgozon repo adattal , ne feltételezzen”; „Igen, ne legyen körköös terv”
- „Ez is menjen vissza a Tervezőnek ha indokolt. mert még nem egységes ennek hiányában a terv” (a kész mérések)

**Menet**
- „Szerepeljenek benne a párhuzamositás lehetőségei. Mérje fel a workflow használatát.”; „az erőforrásokat / sessionokat két gépre kell tervezni”
- „vagy eleve a wokflow szolgál ki több taskot” — „csak ötlett”
- Köztes lapelőnézet: „igy” (eldöntve). Gyűjtőág: „ha nincs jobb”; a kockázatáról: „Persze egy rossz megoldás is később deről ki”
- Az ütemező-szálról: „ilysmi ott épül”

## 2. Kész munka, amelyet nem szabad újrakezdeni
| Mi | Hol | Állás |
|---|---|---|
| nyomtatott BDB (Sefaria), kb. 8291 fájl, repón kívül | `D:\pardes_tanu\bdb\api\`, olvasó: `eszkozok/olvaso_szerver/bdb_sefaria_tanu.py` | egy gépen, mentés nincs |
| BDB nem létező és rossz igehelyek | `naplok/KULSO_DEEPSEEK_BDB_*`, `KULSO_CLAUDEAPI_BDB_*` | 466 kétkezesből legalább 308 a B78-ban (328 sor); 106 biztos: 0; 525 valószínű: nem tudjuk |
| BDB szórend a Sefaria szerint | `BDB_egyreteg_atado_3.md`, `BDB_egyreteg_meres_3\` (a `local_8bf486e4…` mappában) | 4445 más rend, 2752 a mai rend jó, 5338 nincs a tanúban; mintával nem ellenőrzött |
| angol BDB-igehelyek | `naplok/BDB_ANGOL_IGEHELY_MARADEK_2026-12-22.tsv` (BDB-ág) | 652 vizsgált, 650 hibás |
| SECE betűcsere, homonim | `naplok/KULSO_CODEX_SECE_*`, `KULSO_SECE_*` | 52 valódi sorból szó szerint 48-hoz van javítósor; 108 eldönthetetlen |
| Károli-szótövező | `naplok/KULSO_CODEX_karoli_*` (a 4. és az 5. kör maradéklistája, bevitel) | 2062 sor bevive, 1004 kétes |
| Thayer | `adat/thayer_ocr_itelet.tsv` | 125 ítélet, 124 nem hiba; külső mérést nem találtam |
| LSJ | `adat/lsj_forras_javitas.tsv` (Perseus) | külső mérést nem találtam |
| ütemező | KU12.1–12.5 kész; KU12.6, KU12.7, KU14.1 nyitott; új `vegrehajtas` oszlop készül | az ütemező-kapitányé |

## 3. A futó munka
| Szál | Állás |
|---|---|
| mérő, `claude/f241-ki16-7-mero` | PR még nincs |
| kapu, #1378 | Opus-kör megvolt, a mérőre vár. Döntés: a `--ki18-kapu` szigorú; a KI16.6–16.8 csak teljes hatókörű számlálóval kész; a BDB-ZAROJEL 519 nyitott, nem kivétel |
| BDB, `claude/f241-bdb-egyreteg`, `0f45c235b` | a fogyasztók átállítva; az 50 változott besorolás mind javulás; **a beolvasztás hibát is vitt be:** 4314 új maqqéf-kötésből legalább 52 rossz, 297 igazolatlan; a 3. utód (local_ab6a3f3a) javítja, PR nincs |
| #1355 | tartásban, szűkül; #1349: teljes kapu fut a VPS-en |

A kiadott HAMART-cikken ma 7 hibás igehely áll (1375., 1511., 1663., 1835. sor); a cikk 2026-12-09-i, a BDB-mérés 12-15/16-i, a bevitel 12-19-i.

## 4. Amit a mai nap tanított (a terv szabályai legyenek)
1. Kész = négy egyező szám: hány hiba tűnt el az angol, a magyar adatból, hány hely jó a cikkeken és az olvasóban. Gép ellenőrzi.
2. Csere csak a szócikk saját tanújával vagy más megnevezett tanúval; beolvasztás után utómérés a tanú ellen, ellentmondás 0. Tanú nélkül a nyers alak marad, nyitott tételként.
3. Lezárt mérés eredménye nem maradhat a naplóban: ítélet → adat → cikk → olvasó elszámolás minden `KULSO_*` és ítélettáblára. Az igazolt, de be nem vitt javítás a kiadás előtt megy be.
4. Minden taskhoz: „mi van már kész hozzá”, vagy „kerestem, nincs”, a hellyel.
5. „Nyitott” csak az, amit minden elérhető tanú átnézése után sem lehet eldönteni; a szerző nyomtatásban is meglévő tévedése külön osztály, a szerkesztő dönt.
6. A mérce az eltűnt hiba, nem a PR-ok száma: december 19. óta 97 PR-ból 8 javított adatot vagy cikkszöveget, 9 generátort, lapmondatot vagy olvasót.
7. A gazdák ma átlagosan egy-két lépés után teltek meg: a task legyen kisebb, a diagnózis és a javítás külön task, a nyers kimenet fájlba.

## 5. A kért kimenet
A teljes egységes terv egyben (3. változat): az 1. pont céljai szerint, a 2. pont kész munkáira építve, a 3. pont állásából indulva, a 4. pont szabályaival; taskokra bontva a két tábla alakjában; körmentesség bizonyítva; a szerkesztő döntései rövid listában, ajánlással. A 2. változat C) mellékletére hivatkozhatsz, csak a módosuló sorait add meg.

## 6. Kiegészítés, 12:50 — a réteg kérdése (felülírja, ami fent ellentmond)
A szerkesztő, 2026-12-22, szó szerint: „Nekem mindegy hogy van egy adatjavitó réteg / és technikailag nem a forrásban javul. de ne cikkekhez szabott rétegek legyenek”.
- Megengedett: egyetlen, közös adatjavító réteg. Nem kötelező, hogy a javítás a forrásszövegbe íródjon.
- Nem megengedett: cikkre szabott réteg vagy kivétel; és több, külön karbantartott réteg („Ne ezernyi javitóréteget kelljen karban tartani”).
- A kapitány feltétele a célból: a réteg eredményét minden fogyasztó egy helyről, már javítva olvassa (lap, olvasó, mérő, fordítás; angol és magyar). Fogyasztó maga nem illeszt rá semmit.
- A tervező feladata: láncanként vesse össze a két utat mért alapon: (a) a javítás az adatba íródik; (b) egy közös javítótábla és egy építő lépés, amely javított adatot állít elő, és mindenki azt olvassa. Szempont: hibaveszély (a BDB-beolvasztás ma legalább 52 hibás kötést vitt be), visszavonhatóság, átállítandó fogyasztók száma, idő, karbantartás. Egyet válasszon, egységesen; a már beolvasztott BDB-nél mondja meg, kell-e változtatni.

## 7. Sorrend: előbb az adat, a próza utána
A szerkesztő, 2026-12-22, szó szerint: „ezért kellene először az adatott javitani, mert változik és hibás lesz a próza”.
A kézi próza, a jóváhagyott mondatminta és minden, ami az adatból vesz számot, verset vagy jelentést, a rá ható adatláncok után jön; utána teljes próza–adat egyeztetés. A #1349 addig nem olvad be (a kapitány döntése).

## 8. Tapasztalat a sorrendről (a szerkesztő kérésére: „Ezt a tapasztalatot is küldd a tervezőnek”)
1. **Ami lejjebb van a láncban, előbb javul:** forrás és tanú → adat → számított táblák → generátor és mondatminta → kézi próza → lap → kiadás. Lépés nem előzheti meg azt, amiből dolgozik.
2. **A függés nem csak fájlütközés.** A 2. változat írásütközése 0 volt, köre sem volt, mégis rossz helyen állt a próza, mert a tartalmi függést (a próza az adatból mond számot) semmi nem jelölte. Minden taskhoz kell egy „miből vesz tartalmat” sor, és a sorrendet erre is ellenőrizni kell. A kapitány ellenőrzése sem vette észre.
3. **Ami változó adatra épül, elavul és kétszer készül el:** így járt a prózajavítás (#1349), a többször újragenerált és átnézett lap, és ma a BDB kódmunkája, amelyről a terv még dönt.
4. **Döntésre váró munka mellett azonnal nézni kell,** melyik futó szál veszti el az értelmét, és mi kerülhet a helyére (ma az ütemező későn kapott elsőbbséget).
5. **A teszt az értéket hasonlítsa, ne a kód szövegét** (a `BdbJelekFeloldasa` így bukott hamisan a main-en).

## 9. Lap csak a teljes adatváltozás után (pontosítja az előnézet „igy” döntését)
A szerkesztő, 2026-12-22, szó szerint: „De ne generáljuk újra és újra ellenúrizendő lapokat, mig az adatváltozás végig nem megy”. Állandó szabály a sorrendre: „mert mindig igaz lesz”.
- Az adatláncok alatt nem készül átolvasandó, bírálandó lap. A láncokat az adaton ellenőrizzük: számláló, tanú elleni utómérés, azonosságpróba (a megjelenítő függvények hívása lap nélkül).
- Köztes generálás csak gépi összevetésre, ahol az adatszintű próba nem elég; olvasója nincs, eredménye szám: hány nem várt eltérés. A tervező mérje meg, kell-e egyáltalán a próbaláncon túl, és a lehető legkevesebbet tervezze.
- Ha a merge-út (láncanként a main-re) az E56 F1 miatt láncanként új generálást kényszerít ki, ez érv ellene: a merge-út választását e szabály szerint vizsgálja újra.
- Átolvasandó lap egyszer készül, minden adatlánc és a próza-egyeztetés után.

## 10. Külön hibatípus: a generátor és az adat közti illesztés
A szerkesztő, 2026-12-22, szó szerint: „erre is adjon javaslatot a tervező - mivel ez egy másik habatipus”.
Nem az adat rossz, és nem a mondat: a kód két szöveget vagy kulcsot illeszt össze, és az adat változása után nem találja, vagy mást talál. Ismert esetek: a H7451 négy szakaszának hivatkozásszáma elveszne (a javított szöveg elejét a nyers forrásban keresi); az E19 BDB-ága csendben kimaradt; a 23 `jp_illesztes` álriasztás; a B78 `hibas_alak`-ja nem illeszkedik a javított szövegre; a héber sorrend-lépés és a B78 kötött sorrendje.
A terv adjon rá saját megoldást:
1. Leltár: minden hely a lapgenben, az olvasóban, az építőkben és a kapukban, ahol szöveg, karakterpozíció, hash vagy sorszám köti össze a két oldalt; darabszám, fájl:sor.
2. Megelőzés: ahol lehet, stabil kulcs a szövegillesztés helyett.
3. Hangos hiba: sikertelen illesztés soha ne legyen üres eredmény vagy csendes kihagyás; számláló, elvárt értéke 0 vagy név szerinti lista.
4. Felismerés lap nélkül: illesztési próba közvetlenül az adaton, minden szóra (nem csak a cikkekére), minden adatlánc után, előtte/utána számmal.
5. Saját hibaok(ok) a `hibaokok.tsv`-ben, saját mérővel, task és sorrend.

## 11. A 10. ponthoz: meglévő eszköz és ötlet
A szerkesztő, 2026-12-22, szó szerint: „Nem erre volt jó a smoke teszt? És a deepsekkes smoke visszakövetés ötlet?”
- Megvan: a gyors próba (`eszkozok/lapgen_gyors_proba.py`, F266, DT1064 (2)): a lapokat egy folyamatban generálja, a hibafajta-kapukkal méri, `--osszevet` módja előtte/utána összevet; és a nyomfájl (`eszkozok/lapgen/nyom.py`, `<ID>_nyom.tsv`): minden látható szövegdarab sablonkulcsa, hívó függvénye, paraméterei. Ezzel egy lapmondat a bemenetéig visszakövethető.
- Megvan: a visszakövetés módszere (`.claude/agents/szamlalo-ellenor.md`: lap mondata → sablon → bemeneti mező).
- A „DeepSeekkel végzett visszakövetés” feljegyzését a repóban, a jegyzetekben és a sessionátiratokban ezen a néven nem találtam. Tekintsd ötletnek: a gyors próba kimenetéről vett, okonként rétegzett mintát olcsó külső modell követi vissza az adatig; a BDB-nél a DeepSeek vak próbája 60/60 volt.
- A terv mondja meg: (a) mit fog meg a gyors próba a 10. pont öt ismert esetéből, és mit nem (csak a generált lapok szavait látja; a hiányzó, elmaradt szöveget jelzi-e); (b) a nyomfájllal kiegészíthető-e úgy, hogy az elveszett illesztést is jelezze (várt és tényleges darabszám); (c) hol éri meg a külső visszakövetés, mintával, árral; fizetős futás a szerkesztőé. Új eszköz csak arra, amit ezek nem fognak meg.

## 12. A szombati (2026-12-19) külső modellmunka összesítője
A szerkesztő erre mutatott: „Szombati visszaolvastás”, „külső model munkát”. Forrás: `naplok/F241_KULSO_FELADATOK_OSSZESITO_2026-12-19.md` (Codex, DeepSeek, Anthropic API; négy független Opus-ellenőr); a kihagyottak: `naplok/F241_BDB_kihagyott_2026-12-19.tsv`.
- Helyesbítés a 2. ponthoz: a 466 kétkezes BDB-javításból 328 bekerült (B78), 138 okkal kimaradt. Az okok: 88 „nem áll a magyarban”, 26 „a régi vers az MT-ben helyes”, a többi 24 egyéb. A 88 az ANGOL adatban ma is hibás lehet: ellenőrizendő.
- A 106 új biztos BDB-jelölt „második kézre vár” (KU2): ez a hiányzó lépés, nem a mérés.
- SECE: a 138 nyitottból 15 két kézzel egyezik (bevitel: #1282, 50 sor = 35 + 15).
- Munkamegosztás, 2026-12-16-i mérésből: a DeepSeek tömeges, gépies és héber–görög adatra jó, magyar szöveg megítélésére nem (elnéző); magyar hibakeresésre a Codex.
- A csomagok táblája végigvezetendő: mi „bevihető”, mi ment be, mi maradt.

## 13. A smoke visszakövetése: megvan a naplókban (a 11. pontot helyesbíti)
A szerkesztő: „Szerintem a naplókban ott lesz”. Ott van:
- `naplok/F241_D20_smoke_megallapitas_2026-12-11.md` és `naplok/F241_D20_CLAUDE_ATADO_2026-12-12.md` „Tételes visszakövetési módszer” (külső modell, Codex munkamenet írta): öt lépés, a lap sorától a sablonon és a kimeneti ágon át a bemeneti mezőig; generátorhiba csak akkor, ha a forrás → modell → szöveg útban a kód hibája bizonyított. Ebből lett a `szamlalo-ellenor` ügynök módszere.
- Eredmény: 15 jelzésből 1 valódi generátorhiba, 13 álpozitív vagy jóváhagyott alak, 1 forráshű; a jelzésszám tehát nem hibaszám.
- **A szerkesztő által megadott további helyek (ez a teljes kép):**
  - `naplok/F241_D20_okszamlalo_jelentes.md` 309. sortól: a 118 zajos jelzés (70 `ISMETLES`, 48 `ALLITAS_SZAM`) soronkénti visszakövetése. 2 további valódi generátorhiba: az egyik javítva (8. szakasz, üres kapcsolatlista), a másik a 4.2 „egyiket sem idézi” ellentmondása, akkor BDB-engedélyre várt: nézd meg, javult-e azóta, és ha nem, kapjon taskot. Tehát a „zajos” jelzések közt is van valódi hiba, elhagyni őket nem szabad.
  - `naplok/F241_D20_konyvfeloldas_visszakovetes_2026-12-13.md`: ugyanez a módszer az ADATON, a szócikktől a Macula-tokenig, soronkénti bizonyítékkal: 34 maradékból 16 javítható, 12 bizonyított álpozitív, 6 (végül 8) nyitott. Bizonyíték az idézett alak, a láncszomszéd és az egyetlen token a könyvben; a puszta Strong-egyezés nem.
  - Következtetés: a visszakövetés két szinten kész módszer (lap → adat, adat → tanú). A terv közös ítélő eszköze (KI22.3, KI24.1, KU17.1) ezt használja, a két napló TSV-alakjával, ne új mércével. A könyvfeloldás-napló ismert maradéka (H1369 „10:17”, H5591 „, 12” a `bdb_vers_jelentes`-ben) és a 8 nyitott tétel a BDB-taskba kerül, ha a BDB-ág még nem rendezte.
- **Ismert vakfoltok, máig nyitva (ellenőrizd):** a nyomfájl a paraméterértéket 200 karakternél levágja (151 hivatkozásból 51 hiányzott vagy részleges volt a mérő számára); a pontosvesszős tanúlisták 21 helye kimarad; a könyvnév-ellenőrző csak az első könyvet olvassa.
- Következtetés a 10. ponthoz: a módszer kész, a mérő vakfoltjait kell megszüntetni, és hozzátenni a várt és a tényleges darabszám összevetését, mert a hiányzó adatot a smoke nem jelzi.
