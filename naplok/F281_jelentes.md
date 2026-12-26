# F281 jelentés: kísérleti olvasófelület a Jónás 1-en

**A szerkesztő szava:** „világos hogy abból amink van a modellel szeretném megterveztetni a felületet” / „igen csakhogy én inkább kisérletezek magam sem tudom mivel adat blokkal gazdagodnak az oldal” / „és az adat terve lekeérdezései és a biblia appook mockupjai?” / „írd meg a kísérleti felület briefjét” — a mért eredmény: a kísérleti felület elkészült, 233 elem (136 adatblokk, 29 lekérdezés, 68 forma) kapcsolható rajta valós adattal, a választás exportálható és visszatölthető; hogy mely blokk gazdagítja az oldalt, azt a szerkesztő próbája dönti el, ez még hátravan.

**Mért lelet:** a lapon ma 19 szónál áll hibás vagy félrevezető szöveg, egy huszadiknak nincs szótári szócikke (`naplok/F281_ISMERT_HIBAK.md`); mindegyik „ismert hiba” címkét kap a hibás szöveg mellett, a javításuk a szótári munkáé. A 30 szavas mintaolvasásban csak 18 szó magyar jelentése jó; 6 félrevezető, 5 pontatlan, 1 nem eldönthető. A független ellenőr három körben 13, 8, majd 12 eltérést, a saját code-review 11 hibát talált; a szerkesztő a magyar BDB-kártyán fordítatlan angolt. A 3. kör 12 tételéből 7 javítva, 1 félig, 3 az ismert hibák közé véve (adat), 1 kimaradt; a 3. javítókört független ellenőr még nem nézte. A gépi kapu 0 bukással fut.

*Gazda: `claude-opus-5-6` (három menet); a felületet `claude-sonnet-5-6` alágens építette. Az adat commitja: `d93d7d62f`; a BDB- és Thayer-táblák a kiadási szál javításai előtti állapotban vannak.*

## A kapu

Proveniencia: scope=Jón 1 | forras=`naplok/f268_kiserlet/adat.json`, `adat_nagy.json.gz`, `kiserlet.html`; elvárt érték: `konkordancia/Macula_heber_Jonas.tsv`, `adat/glosszak_heber_hu.tsv`, `konkordancia/Karoli_1908.tsv`; `eszkozok/olvaso_kiserlet/kapu.py` | ts=2026-12-24

- 16 vers, 409 héber elem, 254 írott szó; a 139 többelemű szóból 139 jelenik meg részeire bontva, az egész szóval fölötte.
- 6312 kitöltött blokk, 2661 „nincs adat”.
- 184 helyen áll „ismert hiba” címke a kártyákon és a válaszokban; a kapu mindkét irányt méri: a hibás szöveg címkézhető jel nélkül bukik, a jó szövegre eső címke is.
- 116 helyen áll jelölt angol részlet a magyar szótári szövegben (BDB, Thayer és két, a forrást idéző kártya): idézett angol bibliafordítás, könyvcím vagy magyarázott angol szó, név szerinti listán. A korábbi 368 nagyobb része a hamis szakaszhatár következménye volt (2. javítókör, 9. tétel).
- A kapu tesztje (`eszkozok/teszt_olvaso_kiserlet.py`) 14 teszt, ismerten rossz adat- és felületesetekkel és a felület kódjának névütközés-vizsgálatával; a push előtti listában és a CI-ben is benne van.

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

Mind a 11 „ismert hiba” címkét kapott (`eszkozok/olvaso_kiserlet/ismert_hibak.tsv`). A fejezet mind a 121 héber és 122 görög rövid jelentését a 3. ellenőrzés olvasta végig: további 7 hibás szót talált.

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

- **Rövid jelentések (`adat/glosszak_heber_hu.tsv`):** H0335, H0370, H1486, H6245 a szó minden helyén hibás; a kapitányra vár, ez a brief adatot nem javít. A 3. ellenőrzés további hét szava (H7227, H7307, H7451, H2904, G2495, G2819, G4098) és a H9004 2. pontja ugyanígy: `naplok/F281_ISMERT_HIBAK.md`.
- **A BDB hamis szakaszhatárai:** a „fordítatlan angol részletek” (pl. H9003, H0559, H3201, H1961) nem hiányzó fordítások voltak: az üres magyar cella szövege az előző vagy egy másik szakaszban áll, a megjelenítő az angolt írta a helyére. A felületen javítva (2. javítókör); a tábla javítása az F241 szakaszoló szálé. A H9004 tíz pontjának nincs külön magyar szövege: ott felirat áll.
- **A mai olvasó szópárosítása** (`_heber_csempek`): Jónásban 9 versben rossz pár; a mérését a kapitány indítja. A kivonatot nem érinti: az „Ebben a versben” kártya 314 esetből 314-ben a versbeli szó adatát adja, ezt a kapu is méri.
- A kapu mércéje csak a formát nézi; a fenti félrevezető jelentéseket nem veszi észre.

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

Újraellenőrzés: lent, a 2. ellenőrzés.

## Független ellenőrzés — 2. ellenőrzés

ELTÉRÉS: 8 tétel

Brief: `F281_OLVASOKISERLET_BRIEF.md` · PR #1516 · tartomány: `b7cdc954e..66b70af77` (a javítás), a teljes: `479c336ca..66b70af77` · szint: `teljes` (`python eszkozok/feladatok.py szint 281`) · CI a fejre: 51649213485 `ellenorzes` success, mind a 8 job zöld, `headSha` = `66b70af77…`.

A „próba” jelű sorok csak olvasó, memóriában futó Python-lekérdezések az `adat.json`-on, az `adat_nagy.json.gz`-n, a `kiserlet.html`-en és a `D:/Claude/f281_munka/pardes.db`-n (`mode=ro`). Ez túlmegy az ellenőr szokásos parancskörén; a hívó „saját próbát” és reprodukálhatósági ellenőrzést kért. A felületet böngészőben nem néztem.

### Új vagy megmaradt eltérések

| # | Akadálya a szerkesztő próbájának? | Hely | Lelet és igazolás |
|---|---|---|---|
| 1. Görög szó „összes verse” | **igen** | `kivonat.py` `gyak`, `l_P1`, `kwic`; `sablon.js` `kwicFul` | A „Hányszor és hol fordul elő?” kérdésre (P1, alapból bekapcsolva) a válasz fejléce „Az összes vers (N)”, de csak az Újszövetségből számol. Próba: G0310 ἀναβοάω „Az összes vers (1)”, Mt 27:46, pedig a szó a Jónás 1 görög szövegében áll, onnan választja ki az olvasó. G2281: 83 vers, G2830: 2. A P1-nek 111 görög szóra van ilyen válasza. A Konkordancia-fül 11 görög szónál (G0848, G1691, G2248, G2254, G2257, G2258, G4675, G5124, G5127, G5209, G5216) „0 / 0 sor”-t ír. Korlátozó felirat sehol. A P1 görög válaszait a 11. tétel javítása hozta be. Elég hozzá egy felirat: „csak az Újszövetségben”. |
| 2. Hibás rövid jelentés címke nélkül | **igen** | `sablon.js:115-121` `JELENTES_KARTYA`, `hibaBlokk`; `:325`, `:587`, `:790` | A 13. tétel csak részben javult. A `hibaBlokk` hat szó-kártyát ismer. Címke nélkül adja a hibás jelentést (próba): `vers.eredeti`, `vers.heber_csempe`, `vers.jelentespont`, P1, P2, P6, P14, P17, `szo.oshl_csalad`, `szo.heber_hatter`; mind alapból bekapcsolva. Kódolvasás szerint a teljes szólap címe, a Konkordancia fejléce és a gyorsugró („Jelentés: csillogni (H6245)”) is. Részletek a 3. kérdésnél. |
| 3. Kiejtés rossz kártyán | **igen** (a szerkesztő külön kérése) | `kivonat.py:310` (`'k': w['atiras']`), `epit.py:108-109` | Az egész írott szó kiejtése a tő kártyáján áll, az előtagén semmi. Jón 1:3: פְנֵי alatt „millipné”, בְרֹחַ alatt „libróach”; 1:8: אֵי alatt „veé”. Próba: a 139 többelemű szóban 129 elem visel kiejtést, 165 egyet sem. A brief 2.7. 1. pontja „saját alakkal, kiejtéssel” kártyát kér; a validációs ív elemenként adja (`karoli_strong_validacio_minta.py:597`, a TAHOT-ból: `li` + `v.Ro.ach`). A mai olvasó az egész szó mellé írja, a csempén nem ismétli (`blokkok.py:729-738`). A kapu nem méri; az 1. ellenőrzés sem vette észre. |
| 4. Görög szó a panel fejlécében | nem | `sablon.js:472` `renderPanel` | Görög szó választásakor a fejléc a héber alakot írja a görög Strong-szám és jelentés elé (ים-alak + „G2281 tenger”). Régebbi hiba, kódolvasás. |
| 5. Elveszett címke a görög szócikken | nem | `sablon.js:119` | Új hiba. A címke `h.strong === sel.s` egyezést kér; héber szó választásakor `sel.s` H-szám, a kártya viszont az LXX-pár (G) szócikkét mutatja. A 37 görög `szo.magyar_gorog` hibajelölés ilyenkor nem látszik. A „(angol)” jel a szövegben megmarad. |
| 6. Bezáruló szólap | nem | `sablon.js:233` `strongValaszt` | Új hiba. A teljes szólap réteg bezárul, mielőtt kiderülne, van-e adat a célszóra; ha nincs, csak egy üzenet marad, és az olvasó elveszti a helyét. |
| 7. Magyar szöveg „(angol)” jellel | nem | `angol.py` `angol_futamok` | Új hiba. A futam ékezet nélküli magyar szavakat is bevesz: „a mi on, at szavunk” (3-szor), „amelyet mi up on, on to” (3-szor), „b. in (on) valamely hely”, „legyenek (R. V. to walk in”. A 368-as szám ilyeneket is tartalmaz. |
| 8. „Más szóra is használja” (P19) | nem | `kivonat.py` `l_P19` | A 7. tétel csak részben javult. Egy kifejezés tartalmas tagjai még „más szóként” állnak: H3220 „sóstenger” ↔ H4417, H0376 „egymásnak” ↔ H7453. Próba: 10 847 héber tételből 354 csak ugyanabból a magyar szóból ered; H5210-nél az egész válasz ilyen. |

### Az 1. ellenőrzés 13 tétele

| Tétel | Eredmény | Saját próba |
|---|---|---|
| 1. jelöletlen angol | javítva | Saját felismerővel (legalább 4 szavas futam, 2 angol jelzőszó) a BDB-ben 0, a Thayerben 2, mindkettő könyvcím. Mellékhatás: fenti 7. |
| 2. jelentéspont | javítva | Jón 1:4 H1961: a II. rész „támadni, megjelenni” pontja, benne „vihar Jón 1:4”. |
| 3. `szoveg.par` | javítva | 299 összekötött szóból 0 mutat nyelvtani elemre tartalmas pár mellett. |
| 4. `biblia.tahot` | javítva | 16 versből 16 egyezik az egybeírt szöveggel. |
| 5. H6440 | javítva | 1:2 „előtt, színe előtt”; 1:3 (kétszer) és 1:10 „elől, színe elől”; a kártyán is. |
| 6. P3 | javítva | 232 válaszból jelzetlen levágás 0. |
| 7. P19 | **részben** | Elöljáró, névelő és más nyelvű szó kiszűrve; maradék: fenti 8. |
| 8. kapu | javítva | Valódi adaton: üres `el` → SZOADAT, hiányzó vers → VERS, alulra tett egész szó → KERET, angol a jelentéspontban, a `strongok`-ban, a kalauzban → ANGOL; összeomlás nincs. Megjegyzés: görög szónál a rövid angol („sea” a G2281-nél) nem bukik. |
| 9. Enter | javítva a kódban | A kettős kezelő megszűnt, egy `keydown` maradt (`sablon.js:1157-1162`). Billentyűvel nem próbáltam. |
| 10. „nincs adat” | javítva | „LXX: nincs adat” 75 kártyán; `sorFrissit` és `uresFelirat` a kódban helyes. |
| 11. görög szavak | javítva | Mind a 8 lekérdezésben megvan a 122 görög kulcs. Mellékhatás: fenti 1. |
| 12. „Code-review” szakasz | javítva | `naplok/F281_jelentes.md:60`. |
| 13. ismert hiba címkéje | **részben** | Kalauz, panelfejléc, előzmény, Elemzés: a kódban megvan; a többi hely: fenti 2. |

A jelentés „mind javítva” állítása tehát a 7. és a 13. tételre nem áll.

### A 2. kérdés: reprodukálhatóság, tesztek, kapu

| pont | eredmény | parancs / indok |
|---|---|---|
| kivonat a forrásokból | OK | `kivonat.epit()` a `pardes.db`-ből memóriában újraszámolva: a commitolt `adat.json` + `adat_nagy.json.gz` tartalmától 0 eltérés (csak a futás `ts`-e más), hiány 0. A `pardes.db` építését nem ismételtem meg. |
| felület az adatból | OK | `epit.epit()` memóriában: karakterre azonos (9 690 469). |
| kapu | OK | `python eszkozok/olvaso_kiserlet/kapu.py`: 0 bukás; 16 vers, 409 elem, 254 írott szó, 139/139 bontva, 6302 blokk, 2671 „nincs adat”, 368 angol töredék; egyezik a jelentéssel. |
| teszt | OK | `python eszkozok/teszt_olvaso_kiserlet.py`: 5 teszt, OK; a CI-ben is fut. |
| code-review | lefutott | `medium` a javítás tartományára, 3 lelet; saját olvasással, illetve lekérdezéssel igazolva: 5., 6., 7. |

### A 3. kérdés: mit lát a felhasználó

- **H0335, H0370, H1486, H6245:** a kártyán a hibás szó áll („hová (kérdő)”, „hová (kérdő)”, „kiosztott”, „csillogni”), mellette „ismert hiba” címke, alatta a helyes Károli-pár („miféle”, „honnan”, „sorsot”, „gondol”). A címke magyarázata egérrel, illetve koppintásra a szókártyán olvasható (FM19, alapból bekapcsolva), és a Formák fül is felsorolja. **Nem látszik viszont a hiba** a Vers fül három táblázatában és a 2. tétel többi helyén: ott a hibás jelentés helyesnek tűnik. Ugyanez igaz a H0591 „flotta” jelentésre.
- **Görög gyakoriság:** maga a szám a szókártyán nem jelenik meg (az csak héber szóra nyílik); a P1-ben, a P3-ban és a Konkordanciában igen, korlátozás kiírása nélkül: fenti 1.

### A 4. kérdés: a héber szókártya

Részben áll. OK: a többelemű szónál az egész írott szó felül, alatta az elemek külön kártyán (kapu: 139/139, a sorrend mérve), saját alakkal, Strong-számmal, rövid jelentéssel, Károli-párral; a nyelvtani sor a validációs ív fordítójából jön (`karoli_strong_morf.heber()`, mind a 409 elemnél egyezik), pl. „ige, hifil perfectum, E/3 hn.”. Eltér: a kiejtés, fenti 3.

### Kötelező lista

| pont | eredmény | indok |
|---|---|---|
| 0. modell | OK | kért: `opus`; tényleges: `claude-opus-5-6`. `modell` mezős adattáblát a diff nem ír. |
| A1–A2 | OK / eltérés | A számok mellett proveniencia áll; a „mind javítva”: a 7. és a 13. tételre nem. |
| A3–A6 | nem érintett | Tanulmány, motívum, PaRDeS-réteg nincs a diffben. |
| 1. törölt sorok | OK | Adatsor nem törlődött. |
| 2. kulcstartomány | OK | 243 kiválasztható szó (121 héber, 122 görög), mind megvan a lekérdezésekben. |
| 3. nulla-diff | OK | `git diff --numstat 479c336ca..66b70af77 -- adat konkordancia lexikon eszkozok/olvaso_szerver`: 0 fájl. |
| 4. adattáblák Δ | OK | `adat/`, `konkordancia/`: Δ = 0; bontási napló nem kell. |
| 5. ⛔ pontok | OK | A PR nyitva, merge nincs. |
| böngészős mérések | NEM ELLENŐRIZHETŐ | Kontraszt, 67/68 forma, JavaScript-hiba, valódi Enter: nem az én feladatom volt. |

**Súly szerint:** 1., 2., 3. a szerkesztő próbája előtt javítandó; 4., 8., 5., 6., 7. nem akadály.

### Válasz a 2. ellenőrzéshez és a szerkesztő leletéhez

Proveniencia: scope=az ellenőr 8 tétele és a BDB-kártya angol szövege | forras=az újrafuttatott `adat.json`, `adat_nagy.json.gz`, `kiserlet.html`, saját lekérdezéssel, illetve a beépített böngészőben | ts=2026-12-24

| Tétel | Állapot | A mért eredmény |
|---|---|---|
| 1. görög szó „összes verse” | javítva | az Újszövetség és a Septuaginta együtt, külön is kiírva: G0310 35 vers (34 + 1), G2281 406 (323 + 83); a 0 / 0 sor helyén érthető magyarázat (G4675) |
| 2. hibás jelentés címkéje | javítva | egy közös függvény teszi ki; H0335, H0370, H1486, H6245, H0591: a Vers fülön 21 jelentésből 21, a Szó fülön 9-ből 9, a kérdések válaszaiban (H6245) 4-ből 4 címkés; a fejlécben, az előzményekben, a konkordanciában, a gyorsugróban és a szólapon is; a kapu méri |
| 3. kiejtés | javítva | a 139 többelemű szónál az egész szó alatt áll, elemhez kötve 0; mind a 254 írott szónak van kiejtése; a kapu méri |
| 4. görög szó a fejlécben | javítva | „ἀνεβόων G0310 kiáltani” |
| 5. címke a görög szócikken | javítva a kódban | a kártya saját szava számít; most nincs ilyen hiba az adatban, amelyen látszana |
| 6. bezáruló szólap | javítva | ismeretlen szónál nyitva marad, ismertnél vált |
| 7. magyar szöveg „(angol)” jellel | javítva | az ékezet nélküli magyar szót a Károli szókészlete ismeri fel |
| 8. „Más szóra is használja” | javítva | az ugyanahhoz a magyar szóhoz kötött másik eredeti szó nem számít; H3220-nál H4417 eltűnt, H5210-nél „nincs adat” |
| 9. angol a magyar BDB-kártyán (a szerkesztő lelete) | javítva | 159 üres magyar cella: 133 az előző szakasz folytatása, 25 szövege másik szakaszban áll, 1 pontnak nincs; H0595-ön angol 0; a BDB-kártyák jelölt angol részleteiből csak idézett bibliafordítás és könyvcím maradt, a Thayerrel együtt név szerinti listán (`angol_kivetel.tsv`); a kapu 256 kártyán a szótár öt egymást követő angol szavára is bukik |

Az élő próba a beépített böngészőben, helyi kiszolgálóról, asztali és 375 képpontos szélességen futott; konzolhiba 0. A kivonat a `pardes.db`-ből újraszámolva: 0 eltérés (a futás időbélyegén kívül). Újraellenőrzés: lent, a 3. ellenőrzés.

## Független ellenőrzés — 3. ellenőrzés

ELTÉRÉS: 12 tétel

Brief: `F281_OLVASOKISERLET_BRIEF.md` · PR #1516 · tartomány: `80b49a695..354a7b552` · szint: `teljes` (`python eszkozok/feladatok.py szint 281`) · CI a fejre: 51773386448, success, `headSha` = `354a7b552…` (`gh run view`).

**Merge-akadály: 0. Javítandó: 8. Szépséghiba: 4.** A 2. ellenőrzés 9 tételéből 8 javult, 1 (a hibás jelentés címkéje) csak részben. A javítókör új hibája: a 2. tétel (hibacímke jó jelentésen). A szerkesztő próbája előtt az 1., 2. és 3. javítását javaslom, mert ezek téves vagy félrevezető olvasói szövegek.

**Módszer.** Saját, csak olvasó Python-szkriptek a scratchpadból (`b.py`–`y.py`) az `adat.json`-on, az `adat_nagy.json.gz`-n, a `kiserlet.html`-en és a `D:/Claude/f281_munka/pardes.db`-n (`mode=ro`). A felületet fej nélküli Edge-ben, a kész HTML eldobható másolatán próbáltam, a lap saját függvényeit hívva. Ez túlmegy az ellenőr szokásos parancskörén; a hívó kérte a saját lekérdezést és az elrontott bemenetet. A munkafa a végén tiszta (`git status --short`: üres).

### 1. kérdés: a 2. ellenőrzés tételei és a kilencedik

| Tétel | Eredmény | Saját igazolás |
|---|---|---|
| 1. görög szó „összes verse” | OK | Mind a 122 görög és 121 héber szó P1-száma egyezik a `token_strong` + `lxx_token` lekérdezéssel, eltérés 0. G0310: 34 + 1 = 35; G2281: 323 + 83 = 406; G2830: 4 + 2 = 6. A konkordancia száma 243 szóból 243-nál egyezik. G4675-nél magyarázat áll a „0 / 0 sor” helyén. |
| 2. hibás jelentés címkéje | **RÉSZBEN** | Élőben az öt szónál a Vers, a Szó és a Kérdések fülön a szó saját hibás jelentése mindenütt címkés, ha a héber szó van kiválasztva. Görög szó választásakor a PD3 címke nélkül adja: 1. eltérés. |
| 3. kiejtés | OK | 254 írott szó, 139 többelemű; elemhez kötött kiejtés 0; a felületen 139 `eszo-kiej`. Jón 1:3 מִלִּפְנֵי: „az egész szó … kiejtése: millipné”. A 254 kiejtést a TAHOT-átírással is összevetettem: ami eltér, az a `heber_kiejtes.py` leírt szabálya (R3: „jireá”), nem hiba. |
| 4. görög szó a fejlécben | OK | Élőben: „Jón 1:5 · ἀνεβόων G0310 kiáltani”. |
| 5. címke a görög szócikken | OK a kódban | `sablon.js` `hibaBlokk`: a kártya saját kulcsa számít. A mai adatban nincs kártyahiba, amelyen látszana. |
| 6. bezáruló szólap | OK | Élőben: ismeretlen szónál (H9999) nyitva marad, H1486-nál bezárul és vált. |
| 7. magyar szöveg „(angol)” jellel | OK | A négy megnevezett eset megszűnt; 116 jelölt részlet maradt. Apró maradék: 11. eltérés. |
| 8. „Más szóra is használja” | OK | 15 505 tétel újraszámolva a `token_par`-ból, eltérés 0. H3220-nál nincs H4417, H5210-nél nincs adat. |
| 9. BDB-folytatások összefűzése | OK | H0595 magyar kártyáján angol nincs. A fejezet szavainál 159 üres magyar sor: 133 folytatás, 25 másutt, 1 nincs. A H9004 tíz pontján felirat áll (9 + 1). Saját felismerővel jelöletlen angol a BDB- és a Thayer-kártyán: 0. |

### Eltérések

| # | Súly | Hely | Lelet és bizonyíték |
|---|---|---|---|
| 1. Hibás jelentés címke nélkül, görög szónál | **javítandó** | `kivonat.py:1269` (`l_PD3`) | A „Ebben a versben” kérdés (PD3, alapból be) görög szó kiválasztásakor a héber pár hibás jelentését jel nélkül írja: `self.jelentes(...)` csak akkor fut, ha `s == t['s']`. 8 hely: G1295@1:6 „csillogni”, G4143@1:3, 1:4, 1:5 „flotta”, G4159@1:8 „hová (kérdő)”, G1538@1:5, 1:7 és G0444@1:14 „férfi”. Élőben: a válaszban „ismert hiba” nincs. A kapu nem veszi észre, mert a sorban nincs `data-strong`. A jelentés „a kapu méri” állítása erre nem áll. |
| 2. „Ismert hiba” címke jó jelentésen | **javítandó**, új | `sablon.js` `szoHiba`, `hibaJel`, `jelentes` | A közös függvény a szó bármely hibáját a rövid jelentés mellé teszi. Három szónál nem a rövid jelentés hibás. Élőben a fejlécben: „H2088 ez **ismert hiba**” (a hiba: nincs BDB-szócikk), „H5680 héber **ismert hiba**” és „H5088 fogadalom **ismert hiba**” (a hiba a jelentéspontban van). Az olvasó a jó jelentést véli hibásnak; az ok csak rámutatva látszik. |
| 3. „János” és „lót” | **javítandó** | `adat/forditasok.tsv:33897`, `:34215`; a felületen `strongok` | G2495 Ἰωνᾶς (Jónás) magyar jelentése „János”, G2819 κλῆρος (sors) jelentése „lót” (az angol „lot” átírva, magyarul értelmetlen). Élőben: „Jón 1:1 · Ἰωνᾶς G2495 János”, „Jón 1:7 · κλήρους G2819 lót”; H1486-nál a „Görög megfelelő” kártyán is „lót 51”. Címke nincs. Helyesen: „Jónás” (Thayer: „Jonah, the O. T. prophet”), „sors, sorsvetés, osztályrész” (TBESG: „a lot … that which is cast or drawn”). Régebbi adathiba, a mai main-en is áll; a korábbi ellenőrzések nem nevezték meg. |
| 4. További félrevezető rövid jelentések címke nélkül | **javítandó** | `adat/glosszak_heber_hu.tsv` | Négy héber szó, lásd a 3. kérdésnél: H7227, H7307, H7451, H2904. |
| 5. Konkordancia: rossz szó kiemelve | **javítandó**, régebbi | `sablon.js:601` `kornyezet` | A Károli-párt részszóként keresi. Élőben a Jónás 1 saját párjain 374-ből 18-nál más szó kap kiemelést: H5600 „hajó” → „hajósok”, H0935 „méne” → „Leméne”, H2063 „e” → „Egymásnak”, H9031 „te” → „mester”. |
| 6. Felugró kártya a régi szóval | **javítandó**, régebbi | `sablon.js` `render`, `popup` | Élőben: P1 „felugró kártya” formában H1486-ra megnyitva („Az összes vers (67)”); H3220-ra váltva a kártya továbbra is a 67 verset mutatja, és a kérdés kikapcsolása után is nyitva marad. |
| 7. Keresés a kapcsolók közt | **javítandó**, régebbi | `sablon.js:1084` | Élőben: a `lex.1_2` „nem kell” elemre keresve a találat rejtett dobozban marad, helyette egy nem illő sor látszik („bibliaválasztó: KJV”). A szerkesztő azt hiheti, hogy az elem nincs meg. |
| 8. H9004 2. pontja | **javítandó**, adat | `adat/bdb_szakasz_hu.tsv`, H9004, 11. sor | A magyar szöveg „2 R. n.”; az angol: „repeated, כְּ…כְּ, to signify the completeness of the correspondency between two objects”. A kártyán értelmetlen fejként áll, címke nélkül. A szakaszoló szálé. |
| 9. A kapu vakfoltjai | szépséghiba | `kapu.py` | Átmegy a kapun: következetesen hamis görög versszám (45 = 44 + 1), hamis héber versszám (H3220: 7), másik szó kiejtése (דְּבַר „jóná”), a 8. tétel visszaesése (H4417 a H3220-nál). A számokat ma csak az újraszámolás védi, az a CI-ben nem fut. |
| 10. „Mind nyit” | szépséghiba, régebbi | `sablon.js:531` | Élőben: „Mind csuk” 5 blokkot rejt el, „Mind nyit” után is rejtve marad mind az 5. A keresett `csukva` osztályt semmi nem állítja be. |
| 11. Nyelvjel és nyers címke | szépséghiba | `szo.ubs_dntg`, `szo.tbesh`, `angol_kivetel.tsv` | a) A G1941, G4151, G5590 UBS-kártyáján magyar szöveg áll („hívni; nevezni”) „angol eredeti” címkével és `lang="en"`-nel (régebbi). b) 22 héber szó TBESH-kártyáján nyers HTML-címke látszik, pl. H0006: „Aramaic equivalent: &lt;i&gt;a.vad&lt;/i&gt;” (régebbi). c) A kivétellistán magyar vagy német szó is „(angol)” jelet kap: „bei, azaz at, on”, „Begriffe … Theol. Studien und Kritiken for 1839, o. 873 kk”. |
| 12. A teszt élő adattól függ | szépséghiba, új | `teszt_olvaso_kiserlet.py` `test_h0595`; `.github/workflows/ellenorzes.yml:469` | A teszt az élő `bdb_szakasz_hu.tsv`-ben a „két párhuzamos képzés” szót várja; egy jogos átfogalmazás más PR-ját buktatja. A munkafolyamat megjegyzése („a repó adata nélkül”) már nem igaz. |

### 2. kérdés: hozott-e új hibát a javítókör

- **Számok:** a kivonat a `pardes.db`-ből teljesen újraszámolva (715 mp) a commitolttal azonos, csak a futás `ts`-e más. A `kiserlet.html` az `epit.py` kimenetével karakterre egyezik.
- **Közvetlen lekérdezéssel is 0 eltérés:** P1 (243 szó), P3 (összeg és az első 3 alak minden szónál), P19 (15 505), `strong_parok` (909 sor), TSK-szám (16 vers, a P17-tel együtt), előfordulás és könyvszám (121 szó).
- **Minta:** minden kitöltött kártya- és lekérdezésfajtából egy véletlen példányt elolvastam (mag: 281).
- **Kiejtés:** új hiba nincs.
- **Angol magyarként címkézve:** a kártyákon nincs; a fordítottja a 11. a).
- **Új hiba:** a 2. és a 12. eltérés. JavaScript-hiba 1227 panelrajzolásnál (409 elem, három fül): 0.

### 3. kérdés: ismert adathibák

A „ma látszik” mind az ötnél a héber szó kiválasztásakor, „ismert hiba” címkével áll; a main-en a tábla sora ma ugyanez.

| Szó | Hely | Ma látszik | Helyes | Forrás |
|---|---|---|---|---|
| H0335 אַי | 1:8 | „hová (kérdő)” | „hol; melyik (kérdő)”; itt אֵי מִזֶּה: „honnan” | BDB360: „where?”, magyarul „kérdő határozószó hol?”; a vers BDB-pontja: „אֵימִזֶּה honnan?” |
| H0370 אַיִן | 1:8 | „hová (kérdő)” | „honnan” (csak מֵאַיִן alakban) | BDB366: „only in the compound מֵאַיִן whence?”; Károli: „honnan” |
| H1486 גּוֹרָל | 1:7 (3×) | „kiosztott” | „sors, sorsvetés; osztályrész” | BDB1744: „lot”; TBESH: „1) lot … 2) portion”; Károli: „sorsot”, „sors” |
| H6245 עָשַׁת | 1:6 | „csillogni” | „gondolni (valakire)” | BDB6470 (II.): „Hithpa`el think … Jonah 1:6”; a tábla H6245B sora már „gondolkodni”, de a `fo=igen` a H6245A soron áll |
| H0591 אֳנִיָּה | 1:3, 1:4, 1:5 | „flotta” | „hajó” | BDB582: „of individual meaning a ship”; TBESH: „1) ship”. A „flotta” a H0590 אֳנִי jelentése (BDB581) |

**Más hasonló hibás rövid jelentés a fejezetben, címke nélkül:**

| Szó | Hely | Ma látszik | A versben | Forrás |
|---|---|---|---|---|
| H7227 רַב | 1:6 | „sok” | „főnök, mester” | a magyar BDB: „הַחֹבֵל רַב Jón 1:6 a matrózok főnök…”; a tábla H7227B sora „főnök”; Károli: „mester” |
| H7307 רוּחַ | 1:4 | „szellem” | „szél” | BDB 2. pont: „szél (117-szer)”; Károli: „szelet” |
| H7451 רָעָה | 1:2 | „nyomorúság: kár” | „gonoszság” (1:7-ben és 1:8-ban a „veszedelem” jó) | TBESH H7451C: „1c) evil (ethical)”; Károli: „gonoszságuk” |
| H2904 טוּל | 1:4, 1:5, 1:12, 1:15 | „elvetni” | „hajítani, vetni”; az „elvetni” elutasítást vagy magvetést is jelent (pontatlan) | BDB fej: „hajít, vet”; TBESH: „to hurl, cast” |
| G2495 Ἰωνᾶς | 1:1 és a többi hely | „János” | „Jónás” | 3. eltérés |
| G2819 κλῆρος | 1:7 | „lót” | „sors” | 3. eltérés |
| G4098 πίπτω | 1:7 | „összeomlani” | „esni” | TBESG: „to fall”; Károli: „esék” |

Az olvasatot a fejezet mind a 121 héber és 122 görög rövid jelentésén végeztem, a Károli-párral összevetve; a szótári igazolás a felsorolt tételekre készült. Enyhébb, csak feljegyzés: H2864 „ásni” az 1:13-ban „evez”, de ott a BDB-pont kiírja.

### 4. kérdés: bukik-e a kapu elrontott bemeneten

Igen, a mért hibaosztályokra. A valódi adat memóriabeli másolatán (`k.py`), a jó adat 0 bukásával:

| Elrontás | Kapu |
|---|---|
| kiejtés a tő eleméhez kötve; üres kiejtés; a felületen elhagyott vagy más kiejtés | KIEJTES |
| P1 csak az Újszövetségből (35 helyett 1) | GOROG |
| hibás jelentés jel nélkül a jelentéspontban, illetve a P17-ben | HIBACIMKE |
| angol mondat a H0595 magyar szövegében | ANGOL |
| angol rövid jelentés | GLOSSZA, ANGOL |
| hiányzó vers | VERS, BLOKK, EBBEN, összeomlás nélkül |
| üres kártya | BLOKK |
| elhagyott egész szó a keretből | KERET |
| következetesen hamis szám, hamis kiejtés, a P19 visszaesése | **nem bukik** (9. eltérés) |

`python eszkozok/olvaso_kiserlet/kapu.py`: 0 bukás; 16 vers, 409 elem, 254 írott szó, 139/139 bontva, 6312 blokk, 2661 „nincs adat”, 116 jelölt részlet, 256 BDB-kártya; egyezik a jelentéssel. `teszt_olvaso_kiserlet.py`: 11 teszt, OK.

### Kötelező lista

| pont | eredmény | indok |
|---|---|---|
| 0. modell | OK | kért: `opus` (`fuggetlen-ellenor.md:5`); tényleges: `claude-opus-5-6`. `modell` mezős adattáblát a diff nem ír; a jelentés gazdája és a commitok társszerzője Opus 5.6. |
| code-review | lefutott | `medium`, 6 lelet; mind saját próbával, illetve kódolvasással igazolva: 1., 5., 6., 7., 10., 12. |
| G/D pontok a diffben | OK, az 1. és a 2. eltérés kivételével | A 2.7. 1. pont kiejtése az egész szó alatt áll, nem elemenként; a jelentés ezt kimondja. A 2.5 (ismert hibák jelölve): fenti 1. és 2. |
| A1–A2 | OK, illetve eltérés | A számok mellett proveniencia áll. A „mind javítva” a 2. tételre nem áll. |
| A3–A6 | nem érintett | Tanulmány, motívum, PaRDeS-réteg nincs a diffben. |
| 1. törölt sorok | OK | Adattábla-sor nem törlődött. A kisebb „jelölt angol” szám (368 → 116) az összefűzésből és a pontosabb felismerésből jön. |
| 2. kulcstartomány | OK | 243 szó (121 H, 122 G), mind megvan a P1-ben és a konkordanciában. |
| 3. nulla-diff | OK | `git diff --numstat 80b49a695..354a7b552 -- adat konkordancia lexikon eszkozok/olvaso_szerver`: 0 fájl. Az `eszkozok/olvaso_kiserlet/angol_kivetel.tsv` új, nem adattábla. |
| 4. adattáblák Δ | OK | `adat/`, `konkordancia/`: változott tábla 0, Δ = 0; bontási napló nem kell. |
| 5. ⛔ pontok | OK | A PR nyitva, merge nincs; a szerkesztő próbája hátravan. |

**Nem ellenőrzött:** kontraszt, telefonos szélesség, valódi billentyűleütés, a `file://` megnyitás más böngészőben, a `pardes.db` felépítése. A két képernyőkép a javítás előtti állapotot mutatja; a jelentés ezt kimondja.

**Súly szerint:** 3., 1., 2., 4. (olvasói szöveg); 8. (adat); 5., 6., 7. (működés); 9., 11., 12., 10.

### Válasz a 3. ellenőrzéshez

Proveniencia: scope=az ellenőr 12 tétele | forras=az újrafuttatott `adat.json`, `adat_nagy.json.gz`, `kiserlet.html`; élő próba fej nélküli Edge-ben, a lapon kattintva | ts=2026-12-26

| Tétel | Állapot | A mért eredmény |
|---|---|---|
| 1. görög szó, héber pár hibája | javítva | a „Ebben a versben” válaszban G1295 „csillogni”, G4143 „flotta”, G4159 „hová (kérdő)”, G1538 (1:7) „férfi” mellett címke; G0444 (1:14) „férfi” mellett nincs, ott a jelentés jó; a kapu a régi adaton bukik rá |
| 2. címke jó jelentésen | javítva | a címke csak akkor áll ki, ha a kiírt szöveg maga a hibás szöveg: H2088, H5680, H5088 fejlécében és kártyáján nincs; a H5680 és a H5088 szótári pontján és a H2088 „Nincs adat” sorában van; H7451 az 1:2-ben címkés, az 1:7-ben és az 1:8-ban nem |
| 3., 4., 8. és a 3. kérdés szavai | az ismert hibák közt | az adattábla változatlan; mind a 7 szó és a H9004 2. pontja címkét kap, a helyes alakkal; a szerkesztőnek: `naplok/F281_ISMERT_HIBAK.md`. Ugyanilyen hibaként felvéve: H0376 az 1:5-ben („férfi”, Károli: „kiki”) |
| 5. rossz szó kiemelve | javítva | a kiemelés a párosítás szószáma szerinti helyen áll: a kapu 10 297 páros sorból 10 297-nél a Károli-pár egész szavait találja; élőben H0935 „méne” + „be”, H2063 „e”, H9031 „te” + „miattad” |
| 6. felugró kártya a régi szóval | javítva | H1486 „(67)”, H3220-ra váltva „(339)”; a kérdés, a blokk vagy a forma kikapcsolásakor bezárul |
| 7. keresés a kapcsolók közt | javítva | `lex.1_2` és `P12`: egyetlen találat, látható; a keresés törlése után a rejtett doboz újra zárt |
| 9. a kapu vakfoltjai | kimaradt | a kapitány döntése szerint; a hamis számot ma is csak az újraszámolás védi |
| 10. „Mind nyit” | javítva | „Mind csuk” után 0, „Mind nyit” után 25 látható blokk, rejtve maradt 0 |
| 11. a) magyar UBS „angol eredeti” jellel | javítva | ahol van magyar fordítás, csak a domén angol; a kártya felirata „részben angol eredeti” (a G2495 is ilyen volt) |
| 11. b) nyers címke | javítva | a TBESH 22 kártyáján, és ugyanilyen hibaként a 30 nyelvtani kártyán (`<p>`) és az UBS-kártyák belső kódjain (`{N:001}`, `<SDBG…>`); a kapu buktatja |
| 11. c) magyar vagy német szó „(angol)” jellel | kimaradt | a kapitány döntése szerint |
| 12. a teszt élő adattól függ | javítva | a H0595 sorai rögzített másolatból (`minta_h0595.json`) |

Élő próba asztali szélességen: 409 elem, három fül, 1227 panelrajzolás, JavaScript-hiba 0; 375 képponton vízszintes görgetés nincs. Mindkét képernyőkép új. A kivonat a `pardes.db`-ből teljesen újraszámolva, utána egyetlen kártya (`t.bdb_forras_javitas`, amely a forrás jeleit idézi) külön, a tisztítás nélkül; a szövege a javítás előttivel azonos. Az `adat/` és a `konkordancia/` táblái változatlanok.

A szerkesztő próbája: a `naplok/f268_kiserlet/kiserlet.html` egyetlen önálló fájl (10,3 MB), kiszolgáló és hálózat nélkül nyílik telefonon is; nyilvános vagy privát címe nincs.
