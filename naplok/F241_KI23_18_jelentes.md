# F241 KI23.18 — C1: a BDB maradékának beolvasztó-kódja: jelentés

**Mért lelet:** a `jel_valtozasok.tsv` (C ág, ad8756879) 17 745 sorából az üres mintatáblával 0 megy be; csoportonkénti vak mintát feltételezve 17 582 megy be, 163 nem (151 I1 és 4 J1 nem rövidítőjel-sor, 8 G1 a jelet a szó belsejébe tenné); a 14 488 nyitott sorból egy sem megy be.

*Gazda: claude-sonnet-5-6 (kódoló alügynök). Alap: a szerkesztő, 2026-12-24: „Igen, induljon a három szál, a négy ág is feltölthető”; alapcommit 43711bf17.*

## Mi készült (`eszkozok/beolvaszto/`)
1. **`ALAKI::rovidites_jel`** (KI23_7 4. pont): a C ág `jelek.py` szabályának másolata; G0–G3, csak címszó- vagy Jahve-tanúval (DT445); X1, X2, X11 (két elcsúszott jel) és X13 (új: a jel a szó belsejébe kerülne) nem megy be. Csoportonként és táblánként csak akkor lép, ha az `alaki_mintak.tsv`-ben legalább 50 soros, 98%-os vak minta áll naplóval. A tábla üres. (Az ellenőr 9 eltérése utáni szabályok: lent, „Javítókör”.)
2. **`fej_lep`** (3. pont): bármely lánc `szoveg`-írását követi; a kiírás megáll, ha egy írt szakasz `belso_fejek` mezője a végső szövegben nem a jelére mutat.
3. **Visszavonási hash** (KI23_5 utolsó pontja): ha a fordítás a visszavonás előtt a szakaszéval egyezett, és a hash-ét a lánc egyetlen sora sem írta, `ok` = `forras_hash_visszavonas` származtatott sor követi a szakaszt. A rögzített naplók visszajátszása nem változik. A H6307 sz3 (`bdb_pr-28193`) visszavonása írás nélkül kipróbálva ezt a sort adja; adatba nem került.
4. **Versszám-felismerő:** a C ágon kész (`bdb_jel/folt/atvaltas.patch`), nem írtam meg újra; a kódomra ráillik.

Bukó próbák: `test_zd1`, `test_zd2`, `test_zd3` a régi kódon buktak; az X11, az X13 és a G2 próbasora a szűkítés előtt bukott.

## Mérés
- `teszt_beolvaszto.py` 121 teszt és `teszt_minoseg.py` zöld (hat részben, párhuzamosan).
- `utomeres` (bdb_pr, sece, sece_itelet, versszam; Sefaria-archívummal) a régi és az új kódon bájtra azonos, RENDBEN.
- Eldobható klón (D:, törölve): a KI23.5 listája a C ág foltjaival az új kód tetején 9468 sor, 0 elutasított; utána a jel-lista próbája, visszajátszás egyezik, `belso_fejek` baj 0.

## A C ágnak
- `bdb_jel/folt/beolvaszt_belso_fejek.patch`: **nem alkalmazandó**, a 2. tétel váltja. `mero.patch`: tartalma már a gyűjtőágon van. A többi folt (`beolvaszt_egyenkent`, `mert_tanuk`, `atvaltas`, `cimke`) a kódomra ráillik.
- A `jelek.py`-ben is megvan az X13 hibája (8 G1 sor a listában, pl. „׳נַ֫חַלשׂ” típus: a jel a szó belsejébe kerülne): ezek nyitottba teendők.
- A címszót a `fej` sorokból a geresh nélkül olvasom; a `jelek.py` a geresnél megáll, ezért a lánc saját cseréi után a tanú a sorrendtől függhetne.

## Nem futott
Lapgen-teszt, lapgenerálás, teljes push előtti kapu, CI; PR nem nyílt. A `bdb_jel` csere-TSV-je és a H6307 visszavonása nincs beírva.

## Javítókör: a független ellenőr 9 eltérése (kapitányi döntésekkel)

**Mért lelet:** a 9 eltérés mindegyikére van próba (`test_ze1`–`test_ze9`); mind a 9 bukik az 1fe0d343b kódján (viselkedésen) és zöld az újon.

*Gazda: claude-sonnet-5-6 (kódoló alügynök). Alap: a szerkesztő, 2026-12-24: „Rendben, folytasd a kiadás előkészítését”.*

| # | Döntés | Megvalósítás | Próba |
|---|---|---|---|
| 1 | G0 soronkénti ítélet | új `alaki_iteletek.tsv` (ma üres); pontosan egy egyező `igazolt` sor, amelyet a megnevezett napló tartalmaz | `test_ze1` |
| 2 | Jahve külön csoport | `JAHVE` kód, saját mintasor; a G1–G3 mintája nem engedi be és fordítva; G0 helyzetben a G0 szabálya | `test_ze2` |
| 3 | X1/X2/X11/X13 a lánc előtti szövegen is | az alapszöveg besorolása a geres sorszáma szerint; eltérő gereszámnál, ha az alapban van tiltott hely, a cella egy helye sem írható | `test_ze3` |
| 4 | fej-jel | érintett jel többször áll: megállás a hely megnevezésével; a változatlan részen álló jel eltolódik; visszavonás a csere előtti értéket állítja vissza, a visszaállító sor nélküli napló utómérése bukik | `test_ze4` |
| 5 | mintakapu | számhatáros arány; a csoport, a nyelv és az arány egy naplósorban; bármely hibás vagy bukó mintasor megállít | `test_ze5` |
| 6 | kettőzött geres | `_R_LAP` nem illeszkedik, ha a betű után geres áll | `test_ze6` |
| 7 | címszó-tanú | csak Strong-lemma és `jelolo` = fej sor | `test_ze7` |
| 8 | tanú visszavonása | a visszavonás megáll, megnevezi a függő sorokat; a többi lánc naplóit is nézi | `test_ze8` |
| 9 | DT445 | a tanúszöveg és a README | `test_ze9` |

## A 7. tétel mérése (a mai BDB-táblákon, csak olvasva)
39 hely veszti el a tanúját (angol 19: G1 9, G2 4, G3 6; magyar 20: G1 9, G2 4, G3 7). Strong szerint: H5666 (angol 7, magyar 7), H5920 (4, 4), H2011 (2, 2), H0953, H4522, H6223, H7336, H7708, H9004, H9005 (mindkét nyelven 1–1), H6435 (magyar 1). Tanús helyek az új szabállyal (angol / magyar): G0 27 / 33, G1 5075 / 5628, G2 1213 / 1320, G3 1123 / 1237, JAHVE 2101 / 2365. Ezek a tanús helyek; beírásukhoz továbbra is minta, ill. ítélet kell.

## Viselkedésváltozás, amelyet a kapitánynak tudnia kell
- `test_zd3` két sora módosult a döntéseknek megfelelően: a bukó mintasor (49/49, 48/50) most kilépés 2 (korábban 1), az X11 próbasor JAHVE mintát is kap; a tesztrepó mérési naplója a csoportot és a nyelvet is megnevezi. Teszt nem lazult.
- A 4. tételnél a cserén kívüli vagy a csere változatlan elején/végén álló jel a helyére tolódik, akkor is, ha többször áll (ott nincs kétértelműség).
- A `szabaly` tanúmezőben a C szál listája a döntésszám helyén még a régi helyőrzős szöveget használja; a kód csak a DT445-öst adja (a csere `tanuk` mezője `ALAKI::rovidites_jel`, ezért beadott sort ez nem érint).

## Korlátok
- A C ág 17 745 soros listájának fenti számait (17 582 be / 163 nem) a javítás után nem mértem újra: a JAHVE, a G0-ítélet, a lánc előtti tiltás és a címszó-szűkítés csökkentheti.
- A lánc előtti szöveg a lánc alapcommitja. Ha egy másik lánc javítása már az alapban van, a tiltás azt nem látja.
- A `alaki_mintak.tsv` csak bővül, és egy bukó sor megállít: hibásan felvett sort csak a kapitány döntésével lehet kivenni.

## Nem futott
Lapgen-teszt, lapgenerálás, teljes push előtti kapu. Adattábla nem íródott.

## Független ellenőrzés — 1. ellenőrzés

ELTÉRÉS: 9 tétel

Tétel: 241 KI23.18. Tartomány: `43711bf17..1fe0d343b` (origin/claude/f241-egyadat-gyujto..origin/claude/f241-ki23-18-bdb-kod, egy commit). Szint: teljes. Modell: kért `opus`, tényleges claude-opus-5-6.
Mérce: F241_IRANYITAS.md D56, D59, D62; KI23_7_dontesek.md (benne „A KI23.18 három kérdése”), KI23_5_dontesek.md.

Módszer: a próbák két eldobható klónon futottak (`D:/Claude/scratch-ell-ki2318/uj` = 1fe0d343b, `regi` = 43711bf17; a mérés után a törlésüket elindítottam). A megmaradt szkriptek ugyanott: `poc.py`, `poc2.py` (a valódi parancssoron, ideiglenes tesztrepóban), `tamad.py`, `x11.py`, `adat.py` (csak olvasó mérés a mai BDB-táblákon, minden csoportot engedélyezettnek véve). Az `alaki_mintak.tsv` ma üres, ezért az 1–3. és az 5–8. tétel adatot még nem rontott; a minták felvételével válik élessé. A 4. tétel már most él.

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 0. modell | OK | – | tényleges: claude-opus-5-6. A commit és a jelentés Sonnet 5.6-ot ír; hogy a kódoló valóban az volt-e: NEM ELLENŐRIZHETŐ |
| (6) G0 soronkénti vak ítélet | **ELTÉRÉS 1** | `alaki_szabalyok.py:452`, `beolvaszt.py:1324` | A kapitányi döntés: „csak az a sor írható, amelynek saját, soronkénti vak ítélete van; a csoportminta önmagában nem elég”. A kód a G0-t a G1–G3-mal azonosan, puszta csoportmintával engedi. `poc.py` P1: G0-sor egyetlen `G0 50/50` mintasorral, soronkénti ítélet nélkül: kód 0, a cella átíródott. Soronkénti ítéletet a kód sehol nem olvas. Érintett: 27 angol + 33 magyar hely |
| Jahve-tanú külön csoport | **ELTÉRÉS 2** | `alaki_szabalyok.py:360-361`, `:391`, `:452` | A döntés: „külön csoportként, saját mintával, ugyanazzal a mércével”. A kódban nincs ilyen csoport: a Jahve-sor a G0–G3 mintájával megy be. P2: `׳י` → `י׳` pusztán `G1 50/50` mintával: kód 0. A saját `test_zd3` is ezt a viselkedést rögzíti (X11 próba, 2/2 sor). Érintett: 1928 G1 + 175 G2 + 8 G0 angol, 2161 + 206 + 12 magyar hely |
| (1) X11-zár megkerülése | **ELTÉRÉS 3** | `alaki_szabalyok.py:408`, `beolvaszt.py` `cserek_alkalmazasa` | A README és a docstring szerint az X11 (két elcsúszott jel) „sosem megy be”. Ha a szomszédos jel javítása előbb beíródik, a hely többé nem X11, és tanú nélkül bemegy. P4a: az X11 hely egyedül: `alaki_nem_szabaly`. P4b: ugyanaz a szomszéd sora után, EGY fájlban: kód 0, az `utomeres` is 0. A mai adaton (`x11.py`) 106 angol és 127 magyar X11 hely válik így írhatóvá; pl. H0113 `׳הָא ׳י`, H0702 `׳א ׳א פָנִים`. A csoportot az eredeti (a lánc előtti) szövegen is mérni kell |
| (3) `fej_lep` néma félremutatása | **ELTÉRÉS 4** | `beolvaszt.py:1695`, `atemelt.py:620` | A docstring szerint a nem követhető pozíciónál a kiírás megáll. Ha a csere a fej jelét érinti, és ugyanaz a jel máshol is áll, a `fej_kovetes` bármilyen távolságra a legközelebbi előfordulásra ugrik, a `fej_baj` pedig csak a jel szövegét nézi. P6: `abc qal x section qal y`, `4\|qal\|x`; az első `qal` cseréje után `18\|qal\|x`, kód 0, `utomeres` 0. A visszavonás a szöveget visszaállítja, a pozíciót nem (`18\|qal\|x` marad), az `utomeres` ekkor is 0. Második alak: a cserélt rész mindkét azonos jelet tartalmazza, a fej a rossz (első) jelre kerül. A mai 54 belső fejből 6-nál áll fenn a veszély (`adat.py`): H2232/24, H2351/6, H3881/14, H5066/3, H7725/41, H7725/48. Eddig csak a `bdb_pr` láncnál volt így, most minden láncnál. `test_zd1` csak egyszer előforduló jelet próbál |
| (3) több csere egy cellában | OK | `beolvaszt.py:1695` | az eltolás soronként, a lépés utáni szövegen számolódik; a jel előtti vagy utáni cserék sorozata helyes (kódolvasás, `test_za13`, `test_zd1` zöld) |
| (2) `alaki_mintak.tsv` kapuja | **ELTÉRÉS 5** | `beolvaszt.py:1324-1338` | Megkerülhető (P3, mind kód 0): (a) a napló `150/500`-at ír, a mintasor `50/50`-et: a puszta részszöveg-keresés elfogadja, pedig a mért tanúk kapuja (`mert_baj`) számhatáros mintát használ; (b) a napló `G3, magyar: 50/50`, a mintasor `G1` angol: a csoportot és a nyelvet nem veti össze a naplóval; (c) későbbi, rossz sor (`80/100`) nem zárja ki a csoportot, mert elég egy jó sor. Megfogja: a naplóból hiányzó arány, 49/49, 48/50, a mintasorban más tábla vagy más csoport (P3, `test_zd3`). Hibás sornál a kapu szó nélkül kihagy, nem jelez |
| (1) kettőzött geres | **ELTÉRÉS 6** | `alaki_szabalyok.py:357` | Az `_R_LAP` nem zárja ki, hogy a betű után már geres álljon (az `_R2` és a `geres_hely` igen). P5: H6343/3 `׳י׳פ` → `י׳׳פ`, kód 0. Valós helyek: H6343/3, H7050/2, H8269/12, angolul és magyarul is (3 + 3) |
| (1) hamis címszó-tanú | **ELTÉRÉS 7** | `alaki_szabalyok.py:370`, `beolvaszt.py:1340` | A `cimszavak` minden `utvonal=fej` sorból az első héber szót veszi, bárhol álljon; e sorok közül 1464 `bekezdes` és 316 `alcimszo` jelölőjű, ott az első héber szó gyakran utalás. Így 19 angol és 20 magyar hely kap tanút kizárólag nem címszó sorból (`adat.py`). Példa: H6435 magyar `׳פֶּן־` tanúja `פנה` (a `פֶּן` teljes szó, nem rövidítés); H5920 `שֻׁלְחַן ׳עַל` tanúja `עלי` / `ועל`; H7708 `׳ע` tanúja `עמק`. A G3-hoz tartozó teljes szavaknál ez rossz helyre teheti a jelet |
| (1) a tanú kihúzható | **ELTÉRÉS 8** | `beolvaszt.py:1490` | A `visszavonas_helye` csak az ugyanabban a cellában álló alaki sort védi; az új szabály tanúja másik cella (`fej` sor). `poc2.py` P7: a címszót javító csere, majd a rá épülő `rovidites_jel` sor; a címszó-csere visszavonása kód 0, az alaki sor érvényes tanú nélkül a táblában marad, `utomeres` 0 |
| CI a headre | **ELTÉRÉS 9** | `alaki_szabalyok.py:361` | `gh run view 51626769040`: headSha = 1fe0d343b, `ellenorzes` = failure. Egyetlen bukott szabály: `HIBA`, `DT-F131z` kiosztott helyőrző string-literálban (a végleges DT-szám írandó, vagy `e32-kihagy`). A `tesztek_1`, `tesztek_2`, `gyokerok`, `e1`, `titokkereses` zöld | <!-- szamkiosztas-kihagy -->
| (1) változik-e betű | OK | – | `tamad.py`: a G1–G3 minden írható szerkesztése karakterre ugyanazokat a jeleket tartalmazza, csak a geres mozdul; a G0 ezen felül a rafét cseréli maqqéfre. Tetszőleges új szöveg az osztályon nem jut be (bájtazonosság, `szabaly_szerint`). A maradék kockázat a jel rossz szóhoz rendelése: 3., 6., 7. tétel |
| 8 G1 sor (X13) | OK | `alaki_szabalyok.py:421` | a szó belsejébe kerülő hely nem írható; a mai adaton 7 angol + 7 magyar X13, mind nyitott |
| (4) visszavonási hash | OK, két megjegyzéssel | `beolvaszt.py:1657-1693`, `:2520` | Csak a visszavonás előtt egyező, a lánc által sosem írt hash követ; elavult hash marad; kézzel írt sor bukik (`test_zd2`, `test_p_hash_fuzz`, `test_o*`, `test_v1` zöld). Megjegyzés: (a) az ág minden visszavonásra érvényes, nem csak a „[…]” jelre: a javított szövegből készült fordítás ezután frissnek látszik a visszavont szövegen, figyelmeztetés nélkül; tartalmi csere visszavonásánál a magyar sort kézzel nézni kell; (b) a követő sor elhagyható a visszajátszásban, ez a régi naplókhoz kell |
| Új `fej_bajok` megállás | OK, megjegyzéssel | `beolvaszt.py:2777` | egy hibás kiinduló mező a lánc minden későbbi írását és visszavonását megállítaná, de a mai táblában 0 ilyen szakasz van (`adat.py`) |
| (5) négy rögzített napló | OK | – | `beolvaszt.py utomeres naplok/BEOLVASZTAS/<versszam, sece_itelet, sece, bdb_pr>/naplo.tsv` a régi és az új kódon, Sefaria-archívummal: mind RENDBEN, kód 0; `cmp` a két teljes kimenetre: AZONOS. bdb_pr: 51 611 csere, 31 visszavonás, 21 015 származtatott, 34 014 változott cella |
| Bukó próba mindegyikre | OK, megjegyzéssel | `teszt_beolvaszto.py:4751-4890` | az új tesztek a régi kódon mind buknak. `test_zd1` és `test_zd2` a viselkedésen; `test_zd3` csak hiányzó attribútumon (`ALAKI_MINTAK_UT`), tehát ott nem a szabályt méri |
| Célzott tesztek | OK | – | `teszt_beolvaszto.py` 24 érintett tesztje (visszavonás, hash, alaki, maqqéf, geres, belső fej, zd1–zd3): 24 teszt, 0 hiba. Teljes kapu és lapgen kérésre nem futott |
| code-review | lefutott (medium) | – | 7 lelet; hat igazolva saját próbával (4., 5. két lelete, 6., 7., 8.), egy a mai adaton nem éles (`fej_bajok` sor) |
| A1, A2 | OK | `naplok/F241_KI23_18_jelentes.md` | a „nyitott kérdések” három pontját a kapitány azóta eldöntötte, a jelentés és a kód még nem követi (1., 2. tétel). A 17 745 / 17 582 / 163 sorszám: NEM ELLENŐRIZHETŐ (nem futtattam újra) |
| A3–A6 | nem érintett | – | a diffben nincs tanulmány, motívum vagy próza |
| Lista 1. törölt sorok | OK | – | `git diff --numstat`: README 4/2, alaki_mintak 4/0, alaki_szabalyok 131/7, beolvaszt 108/8, teszt 162/0, jelentés 31/0; adatsor nem törlődött |
| Lista 2. kulcstartomány | nem érintett | – | a diff adattáblát nem ír |
| Lista 3. nulla-diff hatóköre | OK | – | a négy napló utómérésére vonatkozik; az új alaki osztály valós írására nem, mert ilyen sor egyik naplóban sincs |
| Lista 4. sorszám-változás | OK | – | `git diff --numstat 43711bf17 1fe0d343b -- adat konkordancia`: üres, minden tábla Δ = 0 (az alap a gyűjtőág, nem a main) |
| Lista 5. a tétel sora | NEM ELLENŐRIZHETŐ | `adat/terv_taskok.tsv` | a KI23.18 sora sem az ágon, sem az origin/mainen nincs meg; a mérce a hívó szövege és a döntésfájlok |

Súlyossági sorrend:
1. A döntéssel ellentétes: G0 soronkénti ítélet (1.), Jahve külön csoport (2.).
2. Rossz adat néma beírása: X11 megkerülése (3.), `fej_lep` félremutatása (4., már most él), kettőzött geres (6.), hamis címszó-tanú (7.).
3. Kapuerősség: mintakapu (5.), a tanú visszavonhatósága (8.).
4. CI-bukás (9.), egysoros javítás.

## Független ellenőrzés — 2. ellenőrzés

ELTÉRÉS: 6 tétel

Tétel: 241 KI23.18, PR #1513, 2. ellenőrzés (a különbségre). Tartomány: `1fe0d343b..21f957b96`. Szint: teljes, a hívó szűkítésével (a 9 tétel, a javítás új hibái, a tesztek). Modell: kért `opus`, tényleges claude-opus-5-6.

Módszer: két eldobható klón a scratch mappában (`uj` = 21f957b96, `regi` = 1fe0d343b az új tesztfájllal). A munkafában csak olvastam, a végén `git status` tiszta. Szkriptek: `C:/Users/bases/AppData/Local/Temp/claude/s/133155031753/scratchpad/` alatt `poc3.py`, `poc4.py` (valódi parancssor, ideiglenes tesztrepó; Q3, Q8, Q9, Q12–Q14, ill. R1, R2; a Q1, Q2, Q4, Q5, Q11 a `poc3.py` korábbi változatában futott, a `for` sorból azóta kikerült, a függvények benne vannak), `m1.py`, `m2.py`, `m3.py` (csak olvasó mérés a mai BDB-táblákon), `q6.py`; plusz az 1. ellenőrzés `poc.py` és `poc2.py` szkriptje az új kódon.

A mintatábla és az ítélettábla ma üres, ezért egyik eltérés sem rontott még adatot. A minták felvételével válnak élessé.

## A 9 tétel

| # | eredmény | fájl:sor | saját próba |
|---|---|---|---|
| 1. G0 soronkénti ítélet | javítva, egy réssel: **ELTÉRÉS 5** | `alaki_szabalyok.py` `_rovidites_jel`, `beolvaszt.py` `_itelt` | `poc.py` P1: G0 csoportmintával kód 1 (volt 0). R1: jó ítélettel kód 0, `utomeres` 0; az ítélet törlése után `utomeres` 1 |
| 2. JAHVE külön csoport | javítva | `alaki_szabalyok.py` `rovidites_helyek` | P2: Jahve-hely `G1 50/50` mintával kód 1 (volt 0). R2: saját mintával bemegy. A mai adaton 2101 angol, 2365 magyar JAHVE hely |
| 3. X11 a lánc előtti szövegen | egy láncon belül javítva, két kerülővel: **ELTÉRÉS 2, 3** | `rovidites_helyek`, `Allapot.lanc_elotti` | P4b: kód 1 (volt 0). `m2.py`, a teljes mai adat szimulációja: alapszöveg nélkül 106 angol és 127 magyar X11 hely vált írhatóvá, alapszöveggel 0 |
| 4. `fej_lep` | javítva | `atemelt.py` `_valtozatlan_hely`, `fej_kovetes` | P6/1: kód 2, semmi nem íródott (volt: néma ugrás 18-ra). P6/2: a fej a helyes 29-re kerül. Visszavonás után a tábla bájtra az eredeti, `utomeres` 0. Q8 (két fej, két csere, sorrenden kívüli visszavonás) és Q14 (közbenső mozdulás): az eredeti áll vissza |
| 5. mintakapu | részben: **ELTÉRÉS 1** | `beolvaszt.py` `_minta_baj` | P3 mind a négy alakja kód 2 (volt 0). Egy naplósorban több csoport vagy nyelv: átmegy |
| 6. kettőzött geres | javítva, új mellékhatással: **ELTÉRÉS 4** | `alaki_szabalyok.py` `_R_LAP` | P5: kód 1 (volt 0). `m1.py`: a mai adaton 14 hely (7 angol, 7 magyar) G1-ből X2 lett; kettőzött geres írható helyen 0 |
| 7. címszó-tanú | javítva | `beolvaszt.py` `cimszo_halmaz` | H6435 címszava már csak `פנ`, H5920-é `על`, H7708-é `שדה`, `שדימ`: a három hamis példa tanúja eltűnt. A csak fő címsorból jövő tanú 108 angol, 123 magyar hely; 20 véletlen hely átnézve, mind értelmes (pl. H3083 `יונתן`, H0834 `כאשר`). Megjegyzés: a H6965 fő címsoraiból egy `לב` is bekerül |
| 8. a tanú visszavonása | javítva, egy réssel: **ELTÉRÉS 6** | `beolvaszt.py` `_fuggo_rovidites` | P7 újra: a visszavonás nem írt, a szöveg változatlan. Q11: a másik lánc függő sorát is megnevezi (`l2-00001`), kód 2 |
| 9. DT445 / CI | javítva | `alaki_szabalyok.py` `JAHVE_TANU` | `gh run view 51635677549`: headSha = 21f957b96, `ellenorzes` = success. `adat/szamkiosztas_naplo.tsv:419`: DT-F131z → DT445 | <!-- szamkiosztas-kihagy -->

## Eltérések, súlyossági sorrendben

| # | leírás | igazolás |
|---|---|---|
| **1. A mintakapu egy sorban több csoportot vagy nyelvet összekever** (az 5. tétel maradéka) | A kapu csak azt nézi, hogy a csoport, a nyelv és az arány ugyanabban a naplósorban valahol szerepel-e, nem azt, hogy összetartoznak. Egy szokásos táblázatsor (`csoport, angol arány, magyar arány`) elég hozzá. A „csoportonként és nyelvenként 98%” döntés így megkerülhető | Q2, mintasor `G1` angol 50/50, mind kód 0: `G1 angol: 45/50, magyar: 50/50`; `G1 angol: 49/50; G2 angol: 50/50`; `G1 angol nem mérve; 50/50 a G3 magyar mintája`; `G1-G3 angol: 50/50` (összevont minta). Javaslat: kötött alakú naplósor, pl. `minta: rovidites_jel <tab> angol <tab> G1 <tab> 50/50`, pontos egyezéssel |
| **2. Az X11-tiltás új lánccal megkerülhető** (a 3. tétel maradéka) | Az alapszöveg a lánc alapcommitja. Ha a szomszéd jel javítása commitolva van, egy új lánc X11 helye már G-nek vagy JAHVE-nak látszik, és bemegy. Egy második kör, amely a mai szövegből számol listát, pontosan ilyen. A jelentés „Korlátok” pontja ezt leírja, a README nem | Q4: `׳אָב ׳י`, az első jel az `l1` láncon, commit, a második az `l2` láncon: kód 0, a cella `אָב׳ י׳`. Kapitányi döntés: elfogadott korlát (README-be, és a BDB-maradék egyetlen láncon megy), vagy a korábbi `rovidites_jel` naplósorok visszafejtése |
| **3. A geres-sorszám eltolható** (új, a javítás hozta) | A tiltás a geres sorszáma szerint párosít, és csak a darabszám eltérésénél óvatos. Ha ugyanaz a lánc egy cellában egy gerest töröl és máshol egyet betesz, a darabszám egyezik, a sorszámok elcsúsznak, és az X11 hely írhatóvá válik. Fordítva egy jogos sort is tilthat | Q3: `sec ׳ג, x ׳אָב ׳י y; end`; két tartalmi csere (geres törölve elöl, betéve hátul), utána a szomszéd és az X11 hely is kód 0, `utomeres` 0. Egyetlen (−1) cserénél helyesen megáll. Ritka eset |
| **4. X1 hely G2-ként írhatóvá vált** (új, a 6. tétel javítása hozta) | Az X1 felismerése ugyanazt az `_R_LAP` mintát használja, amely most kizárja az utána álló gerest. A lap szabálya (`eszkozok/bdb_rovidites.py:30`, `ROVIDITES_RE`) ezt nem zárja ki, tehát a két szabály ütközik, de a kód már nem látja | `q6.py`: `א ׳ב׳`: régi kód X1, tanú nélkül; új kód G2, tanúval. Parancssorból: kód 0, a cella `א׳ ב׳`. A mai adaton 0 ilyen hely (`m1.py`), tehát rejtett. Javítás: az X1 vizsgálata a régi mintával, a geres-kizárás csak a G1 ágon |
| **5. A G0 ítélet naplója lehet maga az ítélettábla** (új) | A `_itelt` azt kéri, hogy a megnevezett napló tartalmazza a sort; ezt az `alaki_iteletek.tsv` saját sora is teljesíti, így külön vak ítélet nyoma nélkül is átmegy | Q1: `naplo` = `eszkozok/beolvaszto/alaki_iteletek.tsv`: kód 0. Javítás: a két kaputábla nem lehet napló |
| **6. A visszavonás-őr nem a teljes tanút számolja újra** (a 8. tétel maradéka) | A `cimszo_elveszett` csak azt nézi, hogy a rövidítésnek maradt-e címszava. A `_rov_tanu` akkor is elutasít, ha a futam másik szava is lehet rövidítés; ha a visszavonás ilyen versengő címszót hoz vissza, a sor tanú nélkül marad | Q9: visszavonás kód 0, pedig a visszaállt címszavakkal a hely tanúja üres. Ugyanez tartalmi cserével (Q5): a címszót elvivő újabb csere kód 0, az alaki sor él, `utomeres` 0. A Q5 alak az 1. ellenőrzésben nem szerepelt, a visszavonásról szóló döntés szövege nem fedi |

## Tesztek és egyéb pontok

| pont | eredmény | parancs / indok |
|---|---|---|
| `teszt_beolvaszto.py`, teljes | OK | 6 párhuzamos részben: 4 × 22 + 2 × 21 = **130 teszt, 0 hiba** |
| az új tesztek a régi kódon | OK | `regi` klón, az új tesztfájllal: `test_ze1`–`test_ze9` mind a 9 bukik, mind állításon (viselkedésen), nem hiányzó attribútumon. A módosított `test_zd3` is bukik |
| jogos sor átmegy-e | OK | R2: G1, G2, G3, JAHVE egy cellában, angolul és magyarul, 8 sor egy fájlban, előre és fordított sorrendben: kód 0, `utomeres` 0. A tanús helyek száma a mai adaton egyezik a jelentéssel (G0 27/33, G1 5075/5628, G2 1213/1320, G3 1123/1237, JAHVE 2101/2365) |
| `fej_lep` szigora | OK, megjegyzéssel | Q13: `abc qal x` → `abd qal z` megáll, ha a `qal` máshol is áll, bár a jel változatlan. A „kétértelműségnél megáll” döntés szerint jó; két külön cserével beadható |
| a négy rögzített napló utómérése | OK | az új kódon versszam, sece_itelet, sece, bdb_pr: mind RENDBEN, kód 0. bdb_pr: 51 611 csere, 31 visszavonás, 21 015 származtatott, 34 014 változott cella, mint az 1. ellenőrzésben |
| README „az egész futást megállítja” | megjegyzés | kódolvasás szerint a mintatábla csak akkor töltődik be, ha van `rovidites_jel` sor; más csere futását bukó mintasor nem állítja meg |
| code-review skill | nem futott | a hívó a különbségre és a 9 tételre szűkített; a különbséget kézzel, végig olvastam |
| 0. `modell` mezők | NEM ELLENŐRIZHETŐ | a két commit és a jelentés Sonnet 5.6-ot ír |
| a jelentés állításai | OK | „mind a 9 bukik a régin, zöld az újon”, a tanús helyek száma és a DT445: igazolva. A 39 tanúvesztés Strong szerinti bontását nem mértem újra |
| A3–A6 | nem érintett | nincs tanulmány, motívum vagy próza a diffben |
| Lista 1–2. törölt sor, kulcstartomány | OK | adatsor nem törlődött; az új `alaki_iteletek.tsv` üres (fejléc) |
| Lista 3. nulla-diff hatóköre | OK | a négy napló utómérésére szól; `rovidites_jel` sor egyik naplóban sincs, az új osztályra ez nem bizonyíték |
| Lista 4. sorszám-változás | OK | `git diff --numstat -- adat konkordancia` a különbségre és az alaphoz képest is üres: minden tábla Δ = 0 |
| lapgen, teljes kapu | nem futott | kérésre |

## Javítókör 2: a 2. ellenőrzés 6 eltérése (kapitányi döntésekkel)

**Mért lelet:** 6 eltérés, 6 új teszt (`test_zf1`–`test_zf6`): mind a 6 bukik a 21f957b96 kódján (viselkedésen) és zöld az újon; `teszt_beolvaszto.py` 136 teszt, a négy rögzített napló utómérése RENDBEN.

*Gazda: claude-sonnet-5-6 (kódoló alügynök).*

| # | Döntés | Megvalósítás | Próba |
|---|---|---|---|
| 1 | a mintasor kötött alakú | a napló egyik sora pontosan `minta:<tab>rovidites_jel<tab><nyelv><tab><csoport><tab><jo>/<osszes>`; más alakú sor nem minta, a futás megáll | `test_zf1` |
| 2 | új lánc nem ír a korábbi `rovidites_jel` sor mellé | a többi szabványos napló élő sora ugyanabban a cellamezőben: megállás a sor azonosítójával (README) | `test_zf2` |
| 3 | geres-sorszám | ha a lánc bármely élő tartalmi cseréje a cellamezőben gerest töröl vagy tesz be (cserénként, `difflib`; az áthelyezés is), a mezőbe nem megy `rovidites_jel` sor; párosítási kísérlet nincs | `test_zf3` |
| 4 | X1 a lap mintájával | külön `_R_LAP` (X1) és `_R_G1` (geres-kizárás) | `test_zf4` |
| 5 | a G0 ítéletnaplója | csak `naplok/` alatti, git által követett fájl | `test_zf5` |
| 6 | a teljes tanú az őrben | visszavonás és tartalmi csere után minden élő `rovidites_jel` sor `_rov_tanu`-ja újraszámolva (versengő címszó is); üresnél megállás a sorok azonosítójával. A `cimszo_elveszett` törölve | `test_zf6` |

**Teszt-változás (nem lazítás):** a `_rov_repo` mintanaplója és a `test_ze5` esetei az új mintasor-alakot írják; a `test_ze1` az ítéletnaplót `git add`-dal követetté teszi.

**Mérés.** `teszt_beolvaszto.py` 136 teszt, 8 párhuzamos részben. Az ellenőr próbáinak saját másolata az új kódon: a jogos sorok (G1, G2, G3, JAHVE, angolul és magyarul, mindkét sorrendben; G0 jó ítélettel) átmennek és az utómérés 0; a Q1–Q5, Q9, Q11 és Q6 megkerülés megáll, ill. a hely X1. Utómérés (Sefaria-archívummal): versszam, sece_itelet, sece, bdb_pr RENDBEN (bdb_pr: 51 611 csere, 31 visszavonás, 21 015 származtatott, 34 014 változott cella, mint korábban). `adat/` és `konkordancia/` nem változott; az `alaki_mintak.tsv` és az `alaki_iteletek.tsv` adatsor nélkül.

**Korlátok.**
- A `_fuggo_rovidites` őr a beolvasztó `beolvaszt` és `visszavon` parancsán fut; az utómérés nem számolja újra a tanút a kiírás utáni állapotra.
- A 3. tétel a saját lánc tartalmi cseréit nézi; más lánc alapban lévő gereszmozdítása (rövidítőjel-sor nélkül) a lánc előtti szövegen nem látszik.
