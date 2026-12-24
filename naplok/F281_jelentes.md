# F281 jelentés: kísérleti olvasófelület a Jónás 1-en

**A szerkesztő szava:** „világos hogy abból amink van a modellel szeretném megterveztetni a felületet” / „igen csakhogy én inkább kisérletezek magam sem tudom mivel adat blokkal gazdagodnak az oldal” / „és az adat terve lekeérdezései és a biblia appook mockupjai?” / „írd meg a kísérleti felület briefjét” — a mért eredmény: a kísérleti felület elkészült, 233 elem (136 adatblokk, 29 lekérdezés, 68 forma) kapcsolható rajta valós adattal, a választás exportálható és visszatölthető; hogy mely blokk gazdagítja az oldalt, azt a szerkesztő próbája dönti el, ez még hátravan.

**Mért lelet:** a 30 szavas mintaolvasásban csak 18 szó magyar jelentése jó; 6 félrevezető, 5 pontatlan, 1 nem eldönthető. A független ellenőr 13 eltérést, a saját code-review 11 hibát talált; mind javítva, és az újrafuttatott kivonaton, illetve a böngészőben igazolva. A gépi kapu 0 bukással fut.

*Gazda: `claude-opus-5-6` (három menet); a felületet `claude-sonnet-5-6` alágens építette. Az adat commitja: `d93d7d62f`; a BDB- és Thayer-táblák a kiadási szál javításai előtti állapotban vannak.*

## A kapu

Proveniencia: scope=Jón 1 | forras=`naplok/f268_kiserlet/adat.json`, `adat_nagy.json.gz`, `kiserlet.html`; elvárt érték: `konkordancia/Macula_heber_Jonas.tsv`, `adat/glosszak_heber_hu.tsv`, `konkordancia/Karoli_1908.tsv`; `eszkozok/olvaso_kiserlet/kapu.py` | ts=2026-12-24

- 16 vers, 409 héber elem, 254 írott szó; a 139 többelemű szóból 139 jelenik meg részeire bontva, az egész szóval fölötte.
- 6302 kitöltött blokk, 2671 „nincs adat”.
- 368 helyen angol töredék maradt a magyar szótári szövegben (BDB, Thayer és két, a forrást idéző kártya); ezek jelölve vannak. Az első változat 74-es száma alábecsült volt: a felismerő az egész bekezdést magyarnak vette, ha egy magyar szó állt benne. A többi magyar mezőben jelöletlen angolt a kapu nem talált; az ellenőr szigorúbb keresése a javított adaton csak egy magyar szövegre („erre is, arra is”) jelez.
- A kapu tesztje (`eszkozok/teszt_olvaso_kiserlet.py`) 5 teszt, 26 ismerten rossz adat- és felületesettel (19 adat, 6 felület, 1 beágyazás) és a felület kódjának névütközés-vizsgálatával; a push előtti listában és a CI-ben is benne van.

## Mintaolvasás

Proveniencia: scope=30 véletlen szó a Jónás 1 nem nyelvtani 91 szavából (mag: 281) | forras=BDB angol szövege, `szo.bdb_angol` | ts=2026-12-24; friss, a tervet nem ismerő alágens (`claude-opus-5-6`).

| Szó | Hely | Lelet |
|---|---|---|
| H0335, H0370 | Jón 1:8 | „hová”, a jelentése hol; itt honnan |
| H0776 | Jón 1:8 | „föld: talaj”, itt ország, haza |
| H1486 | Jón 1:7 | „kiosztott”, a jelentése sors, sorsvetés |
| H0591 | Jón 1:5 | „flotta”, itt egyetlen hajó (már ismert) |
| H6245 | Jón 1:6 | „csillogni”: a hasonló alakú másik szó jelentése; itt gondolni valakire |
| H2803, H5088, H2654, H0376, H5680 | 1:4, 1:16, 1:14, 1:7, 1:9 | pontatlan vagy hiányos |

Mind a 11 „ismert hiba” címkét kapott (`eszkozok/olvaso_kiserlet/mintaolvasas.tsv`). A fejezet többi 61 szavát senki nem olvasta végig.

## Böngészős nézés

A javítások utáni felületen újramérve, 1440 és 375 képpont szélességen. Képek: `naplok/f268_kiserlet/kep_asztal.jpg`, `kep_telefon.jpg`.

Proveniencia: scope=Jón 1, a teljes felület | forras=`naplok/f268_kiserlet/kiserlet.html` a beépített böngészőben, helyi kiszolgálóról; a várt számok a beágyazott adatból | ts=2026-12-24

- Mind a 68 forma egyenként ki-be kapcsolva: 67 látható változást vagy magyarázó üzenetet ad; az FM6 (motívum-javaslat) kikapcsolása nem látszik, mert a fejezetben nincs motívum.
- Mind a 163 blokk és lekérdezés bekapcsolva mind a hat megjelenítési formában: JavaScript-hiba 0, egy váltás legfeljebb 1 mp, mindkét szélességen. Az export visszatöltése után az állapot azonos.
- Párkiemelés mindkét irányban, a többszavas „Egymásnak” ↔ אִישׁ אֶל רֵעֵהוּ megfelelésen (Jón 1:7) is; billentyűzettel az Enter rögzíti, a második Enter oldja.
- Az öt összevonás a validációs ív sablonjának kódjával összevetve; a két felület képe egymás mellett nem készült.
- Vízszintes görgetés egyik szélességen sincs. Névtelen vezérlő 0. A legkisebb szövegkontraszt világosban 5,05:1, sötétben 4,82:1 (alapállás, egy kijelölt szóval, asztali szélességen; sötét téma telefonon nem mérve). A `design:*` bírálati eszközök nem voltak elérhetők.
- Kiszolgáló nélkül, `file://` címről, fej nélküli Edge-ben megnyitva a vezérlősáv és a blokkok betöltődnek; külső kérés nincs.

A javítások utáni első megnyitás két hibát adott, amelyet a kapu nem látott, mindkettő javítva: a „nincs adat” feliratot adó függvényt egy azonos nevű helyi változó elfedte, ezért a vezérlősáv be sem töltődött (a teszt azóta méri); az azonosítók és a sötét kiemelés kontrasztja 3,4–3,8:1 volt, a korábbi „legalább 5:1” állítás tehát nem állt meg.

Az első nézés közben javítva: az oldalsávok görgetéskor eltűntek; minden vers egyszerre nyílt ki (31 ezer képpontos oldal); a szókártyán a hosszú szótári hivatkozáslista állt elöl; telefonon a két fő gomb elgörgött.

Csak „nincs adat” vagy indoksor: FM6, FM43–FM47 (nincs motívum a fejezetben), FM10b (nincs leírása), FM12, F13, F20 (szerver vagy fiók kellene).

## Talált hibák

- **Rövid jelentések (`adat/glosszak_heber_hu.tsv`):** H0335, H0370, H1486, H6245 a szó minden helyén hibás; a kapitányra vár, ez a brief adatot nem javít.
- **BDB magyar fordítása:** fordítatlan angol részletek, pl. H9003, H0559, H3201, H1961; a kapitányra vár.
- **A mai olvasó szópárosítása** (`_heber_csempek`): Jónásban 9 versben rossz pár; a mérését a kapitány indítja. A kivonatot nem érinti: az „Ebben a versben” kártya 314 esetből 314-ben a versbeli szó adatát adja, ezt a kapu is méri.
- A kapu mércéje csak a formát nézi; a fenti félrevezető jelentéseket nem veszi észre.
- A görög szavak gyakorisága csak az Újszövetségből számol, és ezt a felület nem írja ki (az ellenőr megjegyzése, nem eltérés); a kapitányra vár.

## Code-review

`/code-review high` a `479c336ca..b7cdc954e` tartomány kódján: 11 lelet, mind javítva (`83630c0eb`), és a böngészőben az új adaton kipróbálva.

1. A három szótári kártya minden szónál „ismert hiba” címkét kapott: javítva; H3124-nél nincs címke, H7307-nél csak a hibás szócikken.
2. Az Enter a párkiemelést rögtön feloldotta (kettős kezelő): javítva; valódi billentyűvel rögzít, majd old.
3. Más szoftverek neve a formák listájában: javítva, a kapu is méri.
4. A kereszthivatkozások száma kisebb volt a valósnál: javítva; mind a 16 versnél egyezik az adattal.
5. A témák száma eggyel több volt: javítva; mind a 16 versnél egyezik.
6. A konkordancia szűrője szóváltáskor megmaradt: javítva; H6440 2 / 60 sor után H3220 60 / 60.
7. A gyorsugró nem fogadta a számmal kezdődő könyveket: javítva („1Ján 1:1”).
8. A teljes szólap a kikapcsolt blokkokat is mutatta: javítva; kikapcsolt blokk 0.
9. A teljes szólap hivatkozása a réteg mögött váltott: javítva; a réteg bezárul, a szó vált.
10. A rövid jelentés hibája a szó minden kártyájára címkét tett: javítva; csak a jelentést mutató négy kártyán áll.
11. A szó-lap link Enterre nem nyílt: javítva; a kattintás megtörténik, a kijelölés nem változik.

## Független ellenőrzés — 1. ellenőrzés

ELTÉRÉS: 13 tétel

Brief: `F281_OLVASOKISERLET_BRIEF.md` · tartomány: `479c336ca..b7cdc954e` · szint: `teljes` (`python eszkozok/feladatok.py szint 281`) · CI: a head-re nincs futás, PR nincs (`gh run list --branch …`, `gh pr list --head …`: üres). A 8. lépés a szerkesztő próbája után jön, nem hiány.

Az `e1`–`e7` jelű lekérdezések a scratchpadban futó, csak olvasó Python-szkriptek (`e1.py`–`e7.py`); az `adat.json`-t, az `adat_nagy.json.gz`-t, a nyers TSV-ket és a `D:/Claude/f281_munka/pardes.db`-t (`mode=ro`) olvassák.

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 0. modell | OK | `.claude/agents/fuggetlen-ellenor.md:5` | kért: `opus`; tényleges: `claude-opus-5-6`. A jelentés gazdája `claude-opus-5-6`, a felületé `claude-sonnet-5-6`; `modell` mezős adattáblát a diff nem ír. |
| code-review | OK (lefutott) | – | `code-review medium`, 9 lelet. Saját lekérdezéssel igazolt: a 2.–7. és a 11. tétel. Nem igazolt vagy enyhébb: a „Megjegyzések” alatt. |
| 1. angol a magyar helyén (brief 3. lépés, 4. szakasz) | **ELTÉRÉS** | `eszkozok/olvaso_kiserlet/angol.py:131-133` | `_angolnak_latszik` az egész szövegcsomót magyarnak veszi, ha egyetlen ékezetes betű vagy magyar szó van benne. Ezért egész angol bekezdések jelöletlenek. `e7`: legalább 4 szavas, legalább 2 angol kötőszavas futam jelölés nélkül: `szo.bdb_apparatus` **274 helyen, 24 szónál**; `szo.magyar_gorog` 49 helyen, 24 szónál (ezek egy része KJV- vagy RV-idézet). Példa, H0595: a magyar cikk után „appear to be two parallel formations (both containing the element ani…”, `en-maradek` jelölés: 0, az „ismert hibák” közt sem áll. A kártyán csak az általános „részben angol eredeti” címke van. A jelentés „74 helyen angol töredék maradt” száma ezért erősen alábecsült. A kapu a jelentéspontban (`jp`), a `strongok.hu`-ban és a kalauzban álló angolt sem fogja meg (`e4`: „to come to pass, happen”, „sea”: nem bukik). |
| 2. jelentéspont, „a szótár idézi a verset” | **ELTÉRÉS** | `eszkozok/olvaso_kiserlet/kivonat.py` `bdb_idez`, `bdb_pont` | Jón 1:4 H1961: a kártya „I. 1. a. Megesni, történni … 1Sám 4:16” szöveget ad, amely nem idézi a verset. Az `adat/bdb_vers_jelentes.tsv:35317` szerint az idézet a **II.** részben van (`resz=II`, `Qal/1/a`). Az útvonal kétszer áll a szócikkben, a kód a részt nem nézi. `e2`: a BDB-idézte pontok közül ez az egy hibás; H0006 1:14 és H3374 1:16 pontja helyes (versszám rövidítve). |
| 3. `szoveg.par` | **ELTÉRÉS** | `kivonat.py` `szovegoszlop` (`paros.setdefault`) | `e7`: **34** magyar szó az előtagra vagy elöljáróra mutat, pedig van tartalmas párja: „Jónáshoz” → H0413 (H3124 helyett), „mondván” → H9005 (H0559), „Ninivébe” → H0413 (H5210), „tengeren” → H9003 (H3220). A mai olvasó `fo_szo` szabálya (`lekerdezesek.py:270`) a tartalmas szót választja. |
| 4. `biblia.tahot` | **ELTÉRÉS** | `kivonat.py` `biblia` | A héber szöveg elemenként szétvágva: „אֶל הַ יָּ֔ם”, „וַ יְהִ֥י”, „לֵ אמֹֽר” (`e3`). A `parhuzamos.heber` és a folyószöveg ugyanezt egybeírja; a mai olvasó `_tahot_szavak` szabálya (`bibliak.py:123`) is. A kártya alapállásban be van kapcsolva. |
| 5. H6440 a „színe elől” helyén | **ELTÉRÉS** | `adat/vers_szabaly_pont.tsv:1556-1559` | Jón 1:3 (kétszer) és 1:10 „millifnê”, 1:2 „lifnê”: a repó szabálya „elől, színe elől”, ill. „előtt”; a kártya és a jelentéspont „arc” (`e5`). A kivonat a táblát nem olvassa, a helyek „ismert hiba” címkét sem kaptak. |
| 6. P3 lekérdezés | **ELTÉRÉS** | `kivonat.py` `l_P3` | A lista az első 8 alaknál levágva, jelzés nélkül. `e7`: **105** szónál a felsorolt darabok összege kisebb a fejlécben írt számnál; „az első N” felirat 0. Példa: H0559 fejléce 5381, a felsoroltak összege 4045. |
| 7. P19 lekérdezés | **ELTÉRÉS** | `kivonat.py` `l_P19` | „Ugyanazt a magyar szót más eredeti szóra is használja”: **120-ból 80** válaszban elöljáró vagy névelő áll „más szóként” (H0413, H5921, G3588, G1519, G1722, G1909). Példa: H3220 „tengerbe” ↔ G1519 εἰς (13), „tengerig” ↔ H5704 עַד (10): ezek ugyanannak a kifejezésnek a részei. |
| 8. kapu: hiányzó versadat és elrendezés | **ELTÉRÉS** | `eszkozok/olvaso_kiserlet/kapu.py:189` | `e4`, valódi adaton: egy vers `el` listája üres, vagy a vers hiányzik → `KeyError: ('H0591', 'Jón 1:3')`; a kapu összeomlik, a VERS és SZOADAT bukást nem írja ki (a kilépés így is nem nulla). A brief 3. lépésének „minden versnek van szóadata” pontjára teszt sincs. Az „egész szó fölöttük” sorrendjét sem méri: a keret aljára tett egész szó nem bukik. |
| 9. billentyűzetes rögzítés | **ELTÉRÉS** | `sablon.js` `diszit` (`k.onkeydown`) és `esemenyek` (`versek` `keydown`) | Kódolvasás, böngészőben nem próbáltam: Enterre a kártya saját kezelője `click()`-et hív (rögzít), majd ugyanaz az esemény a `#versek` kezelőjéhez ér, amely újra `szoKattint`-ot hív (felold). A héber kártya kiemelése billentyűzettel ezért nem marad rögzítve. |
| 10. „nincs adat” kiírása | **ELTÉRÉS** | `sablon.js` `sorFrissit`, `tartalom`; `epit.py` `versek_html` | a) „Interlineáris sor” formában az üres blokk nem ír semmit; b) a bekapcsolt `kiserlet.lxx_elem` a 409-ből 75 elemnél üres, felirat nélkül (`e5`); c) 44 blokkban 1589 értéknél „nincs adat ehhez a **fejezethez**” áll, pedig a fejezet más szavára vagy versére van adat (`e3`): a felirat ott nem igaz. |
| 11. görög szavak a lekérdezésekben | **ELTÉRÉS** | `kivonat.py` `valasz_osszes` | A 8 szó-hatókörű lekérdezésnek (P1, P3, P6, P13, P14, P15, P19, PD3) egyetlen görög kulcsa sincs, noha a fejezet 122 görög szava kiválasztható (`e3`). A README szerint a hiányzó kulcs hiba, és a kapunak buktatnia kell; a kapu átengedi, a felület pedig „nincs adat”-ot ír arra, ami nem futott le. |
| 12. „Code-review” szakasz | **ELTÉRÉS** | `naplok/F281_jelentes.md`; `BRIEF_SABLON.md:97` | `teljes` szintnél a 251-es feladattól a jelentésben a független ellenőrzés előtt kötelező; `grep -c "Code-review"`: 0. |
| 13. ismert hiba jelölése | **ELTÉRÉS** | `sablon.js` `kalauz`, `renderPanel`, `elemzesFul` | A szókártyán és a blokkfejlécen van címke; a fejezetkalauz „Ritka szavak” listája viszont címke nélkül írja: „flotta” (H0591), „csillogni” (H6245), „hová” (H0335, H0370). Ugyanígy a panel fejléce, az előzmények és az Elemzés-táblázat. |
| G: kivonat (2.1) | OK | `naplok/f268_kiserlet/adat.json` | `e1`, nyers forrásból: 16 vers, 409 elem, 254 írott szó, 139 többelemű; a rövid jelentés mind a 409-nél a glosszatábla `fo=igen` sora; `e7`: 391 pár, eltérés a `token_par`-tól 0. |
| G: kapcsolócsoportok (2.2) | OK | `jegyzek.py` | `e1`: 136 kártya (66 kell, 66 nem kell, 2 kérdés, 2 kísérleti), 12 kiemelt; 29 lekérdezés (21/1/6/1); 68 forma (36+10+1+21). Alapállás a csoport szerint. |
| G: vitatott csoport (2.3) | OK | `sablon.js` `vitSor` | 19 kártya, 6 lekérdezés, 18 elem; mind a 43-nál három modell, üres indok 0. |
| G: export (2.4) | OK | `sablon.js` `exportElemek`, `betoltValasztas` | Azonosító, csoport, be/ki, forma megvan; másolás, letöltés, visszatöltés a kódban. |
| G: ismert hibák (2.5) | OK | `adat.json` `ismert_hibak` | H0591 (3 hely), H2088 (3 hely) él, ALVIL-001 `megszunt`; a mintaolvasás 11 tétele mind benne (`e1`). A megjelenés hiánya: 13. tétel. |
| G: öt összevonás (2.7) | OK | `epit.py` `versek_html`, `sablon.js` `kifejezes`, `sablon.css` | A validációs sablonnal kód szerint összevetve (`git show origin/claude/johd-validacio-70cc1f:…sablon.html`): keret és egész szó, folyószöveg, vesszős párok és „+” a magyar soron, kétlépéses kiemelés, nyelvtani sor. |
| G: blokkonkénti forma | OK | `sablon.js` `FORMAK` | Hat forma; az interlineáris sor csak szó-blokknál. Hiánya: 10. a). |
| 4. lépés, GENERÁLT | OK | `kiserlet.html` | `epit.epit()` újrafuttatva memóriában: bájtra azonos (`e1`). |
| 5. lépés, mintaolvasás | OK | `mintaolvasas.tsv` | 91 nem nyelvtani szó; 6 félrevezető és 5 pontatlan a táblában; a „többi 61” stimmel. |
| 6. lépés, böngészős nézés | NEM ELLENŐRIZHETŐ | `naplok/F281_jelentes.md` | A két kép megvan, és a leírt állapotot mutatja. A „67/68 forma”, „JavaScript-hiba 0”, „1,3 mp”, „kontraszt 5:1” állítást böngésző nélkül nem tudtam mérni. |
| Kapu és teszt | OK | – | `kapu.py`: 0 bukás, a számok egyeznek a jelentéssel; „Ebben a versben” 314/314. `teszt_olvaso_kiserlet.py`: 4 teszt, OK. A felsorolt hibaosztályok közül bukik: angol rövid jelentés, angol név, a négy szakszó, nyers kód, „noun”, „[x?]”, üres nyelvtani sor, sablonjel, üres blokk (`e4` és a teszt). |
| Szerkesztő mondatai | OK | `naplok/F281_jelentes.md:3` | `e6.py`: mind a négy idézet betűre azonos a briefben, a jelentésben és az átadóban. |
| Az indítás idézete („Igen, induljon a kísérleti olvasófelület külön sessionben”) | NEM ELLENŐRIZHETŐ | `naplok/F281_atado_2026-12-24.md` | A `naplok/F241_IRANYITAS.md`-ben és az `IRANY.md`-ben nincs meg. |
| Hatókör | OK | – | `git diff --name-status … -- adat konkordancia eszkozok/olvaso_szerver lexikon`: 0 fájl. |
| `karoli_strong_morf.py` | OK | – | `git rev-parse`: mindkét ágon `95011fdb0868478531a58f2b1665b07e2490783b`. |
| A1 | OK | – | A mért számok mellett proveniencia-sor áll; a „nem olvasta végig” és a „nem készült” kiírva. |
| A2 | OK | `naplok/F281_jelentes.md` „Talált hibák” | A hibás rövid jelentések az adatban ma is állnak (`e1`). |
| A3, A4, A5 | OK (nem érintett) | – | A diffben nincs tanulmány, motívum vagy PaRDeS-réteg. |
| A6 | OK | – | E12–E15 találat 0 a változott fájlokon. |
| CI | NEM ELLENŐRIZHETŐ | – | A head-re nincs futás. Helyette: `PARDES_E28_CSAK=ALVIL-001 python eszkozok/ellenorzes/futtat.py --valtozott <diff fájljai> --diff-alap 479c336ca --diff-fej b7cdc954e`: 1 HIBA, E16 (a PR érinti a `.github/workflows/ellenorzes.yml`-t, ezért a címe `[ELLENŐRZŐ]` előtagú legyen; PR még nincs). A többi csak figyelmeztetés (E25, E27, E34, E51). A teljes E28 nem futott. |
| Lista 1. kiszűrt, törölt sorok | OK | – | `git diff --numstat`: törölt sor 2 (`ellenorzes.yml` 1, a brief `allapot` sora 1), mindkettő csere. |
| Lista 2. kulcstartomány | OK | – | A 121 héber szó mindnek van rövid jelentése; `strongok` magyar mező nélkül 0. Görög kulcshiány: 11. tétel. |
| Lista 3. nulla-diff | OK | – | A nulla az `adat/`, `konkordancia/`, `lexikon/` és az `olvaso_szerver/` fájlokra szól; a `push_elott.py` és a CI-munkafolyamat változott. |
| Lista 4. adattáblák sorszáma | OK | – | `adat/` és `konkordancia/` `.tsv`: változott tábla 0, Δ = 0. |
| Lista 5. ⛔ pontok | OK | – | 7. lépés: a session megállt, PR és merge nincs. |

**Az eltérések súly szerint.** Hamis vagy félrevezető olvasói tartalom: 2, 5, 3, 7, 6, 1, 4. Felirat és működés: 10, 11, 13, 9. Kapu és jelentés: 8, 12.

**Megjegyzések (nem eltérésként számolva).**
- A jelentés 20 rossz esetet ír; a tesztben 21 van (15 adat, 5 felület, 1 beágyazás).
- A Vitatott csoportban a modellek indoka egy lenyíló mögött áll; a sorban csak a mi besorolásunk látszik, rövidítve („igen (1)”).
- A görög szavak gyakorisága csak az Újszövetségből számol (pl. G2830: 2); a felületen ezt semmi nem írja ki.
- A `meta.adat_commit` a munkafa commitja, nem az adatbázisé; a kettő egyezését a kivonat nem ellenőrzi. Most eltérésre nem találtam jelet.

### Válasz az 1. ellenőrzéshez

Proveniencia: scope=az ellenőr 13 tétele | forras=az újrafuttatott `adat.json`, `adat_nagy.json.gz`, `kiserlet.html`, saját lekérdezéssel, illetve böngészőben | ts=2026-12-24

| Tétel | Állapot | A mért eredmény a javított kimeneten |
|---|---|---|
| 1. jelöletlen angol | javítva | az ellenőr felismerője szerint a BDB-ben 274 helyből 0 valódi (2 jelzés magyar szövegre), a Thayerben 0; a kalauz és a `strongok` angolja bukik |
| 2. jelentéspont | javítva | Jón 1:4 H1961: a II. rész „támadni, megjelenni” pontja, amely idézi a verset; a többi BDB-pont is idézi a versét |
| 3. `szoveg.par` | javítva | nyelvtani elemre mutató szó tartalmas pár mellett: 34-ből 0 |
| 4. `biblia.tahot` | javítva | 16 versből 16 azonos az egybeírt folyószöveggel |
| 5. H6440 | javítva | 1:2 „előtt, színe előtt”, 1:3 (kétszer) és 1:10 „elől, színe elől” |
| 6. P3 | javítva | 108 hosszabb válasz, mind a 108-on ott a levágás felirata |
| 7. P19 | javítva | elöljáró vagy névelő „más szóként”: 155 válaszból 0; más nyelvű szó 0 |
| 8. kapu | javítva | üres szóadat → SZOADAT, hiányzó vers → VERS, összeomlás nélkül, a valódi adaton; a sorrendet a teszt méri |
| 9. Enter | javítva | valódi billentyűvel rögzít, majd old |
| 10. „nincs adat” | javítva | interlineáris sorban 410 kivonatból 151 „nincs adat”, üres 0; LXX nélküli elem 75, felirat 75; a fejezetre szóló hamis felirat a három próbált szónál 0 |
| 11. görög szavak | javítva | mind a 8 szó-lekérdezés lefutott mind a 122 görög szóra; a gyökcsalád (P6) mindnél „nincs adat”, mert görög tábla nincs |
| 12. „Code-review” szakasz | javítva | fent |
| 13. ismert hiba címkéje | javítva | a kalauz ritka szavainál, a panel fejlécében, az előzményekben és az Elemzésben is áll |

Újraellenőrzés: friss ellenőr végzi, még hátravan.
