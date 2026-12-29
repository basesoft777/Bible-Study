ELTÉRÉS: 1 tétel

Brief: F241 (a HAMART-001 3. és az ISTENTISZT-001 2. kiadása), PR #1554, 3. kör, csak a különbségre. Briefet és szintet a bemenet nem adott; a mérce a hívó (a)–(e) kérdése.
Tartomány: `a55ab8cde3923e9ea2f5c3c211c627eb92fffc7d..371a126e20892461c1ec7186b5a2f33bcf63ab9d`

**Merge-et megállító tétel: a tartományban nincs.** Két feltétel nyitva: a CI `feladatkovetes` jobja a méréskor még futott; ha pedig a lapok 2026-12-30-i dátummal készülnek, az E1 tételt előbb tisztázni kell.

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 0. Modell | OK | `.claude/agents/fuggetlen-ellenor.md:5` | Kért: `opus`; tényleges: Opus 5.6 (`claude-opus-5-6`). A tartomány adattáblát nem ír, `modell` mező nem változott. |
| (a) Elavult tesztbemenet, nem takart generátorhiba | OK | `eszkozok/lapgen/bemenet/jovahagyas.py:170-215`; `adat/lap_atnezesek.tsv:11` | Kódolvasás: a `NINCS_ATNEZES` csak akkor jön, ha nincs érvényes sor (`ki` = felhasználó, nem üres idézet, legalább 7 jegyű commit, őse a HEAD-nek). A HAMART-001 11. sora ezt mind teljesíti, ezért a régi próba hamis gittel `CSAK_GENERALT`-ot kap: a kód helyes, a várt érték avult el. A sort a 6c86cf89e hozta (`git log -- adat/lap_atnezesek.tsv`). A régi próba bukását magam nem futtattam újra. Az új fej CI-jében az F217 újragenerálás és az E2–E37 zöld. |
| (b) Az állítás ereje | OK | `teszt_kolofon.py:455-462` | A `NINCS_LAP` állítás változatlan. A `NINCS_ATNEZES` állítás ugyanaz az `assertIs`, más motívumon. Új előfeltétel: `assertNotIn` kimondott üzenettel. Futtatva: `python -m unittest -v teszt_kolofon.Frissesseg` → 13 teszt, 3,256 s, OK. |
| (b) A TEREMT-001 mint minta | OK | `lexikon/TEREMT-001_TUDOMANYOS.md`; `adat/lap_atnezesek.tsv:3-12` | A lap commitolt (`git log -3 -- lexikon/TEREMT-001_TUDOMANYOS.md` → 273564b04, 9bce1fd34, bfc7ee109). Az átnézés-táblában TEREMT-001 sor nincs (a 10 adatsort elolvastam). |
| (b) Bukik-e, ha a minta megváltozik | OK, megjegyzéssel | `teszt_kolofon.py:457-461` | Átnézés-sornál kimondva bukik. A „commitolt lapú” feltételt csak a megjegyzés mondja, a teszt nem méri: a `_HamisGit('f' * 40)` lap nélkül is commitot ad. A mért ág ettől nem függ, ezért nem eltérés. |
| (c) A tartomány hatóköre | OK | – | `git diff --name-status a55ab8cde 371a126e2` → pontosan két fájl: `dontesek/uj/f241-kiadas.md` (+2), `eszkozok/lapgen/tesztek/teszt_kolofon.py` (+8 −1). A munkafa tiszta (`git status --short` üres), feje 371a126e2. |
| (c) A döntésfájl a lapgenerátor bemenete | OK, igazolva, hogy nem hat | `adat/lapgen_bemenetek.tsv:6`; `lapgen/bemenet/alap.py` (`_DONTES_SOR_RX`, `b51_dontesek`); `lapgen/konfig.py:76-78`; `lapgen/regresszio.py:80` | A B51 bemenet a `dontesek/uj/*.md` is, tehát a „csak döntésfájl” önmagában nem elég indok. Nem hat: (1) a sorminta legfeljebb két betűs utótagot enged, a `DT-F241dot` és a `DT-F241dov` háromjegyű, be sem töltődik; (2) a lap csak a DT272, DT277 és DT393 dátumát kéri; (3) a hash-őr a B51-et kiveszi, és az új fejen zöld. Dátum nélküli (munka módú) lapon a `ts=b:…` hash változik; a kiadás dátummal fut. |
| (c) A többi F251-eredmény és az adatvédelem érvényessége | OK | `teszt_szerkezet.py`; `kozos.py:50-63`; `eszkozok/adatvedelem_tesztek.py` | A kódot vizsgáló lapgen-tesztek a `tesztek/` mappát kihagyják, a NevDomain próba a `teszt_kolofon.py`-t is. A lapgen-tesztekben `dontesek/` útvonalra a keresés nem talált. Az adatvédelmi lépés hat megnevezett tesztet és a beolvasztási naplók utómérését futtatja; ezek egyikében sem találtam a két fájl olvasását (a `teszt_szotar_kisero.py` saját próbafájlt ír). |
| (c) Az a55ab8cde fejen mért eredmények | NEM ELLENŐRIZHETŐ | – | Az F251 és az archívumos adatvédelem kimenetét nem kaptam meg. Az érvényességük megmaradását igazoltam, azt nem, hogy zöldek voltak. A teljes `teszt_kolofon.py`-t sem futtattam az új fejen, csak a Frissesseg osztályt; a DT-F241dov a teljes fájl újrafutását írja elő. |
| (d) Más próba, amely a sorok hiányára épít | OK (statikus keresés) | `teszt_kolofon.py:242-252, 279-288`; `teszt_futas.py:23-25, 74-94, 191-198`; `teszt_szocikkek.py:149` | A két motívum, az `atnezes`, `kiadas`, `befagyaszt`, `b48`, `b59` és `Mod.KIADAS` előfordulásait néztem át. A Kolofon-próbák a táblából számolják a várt értéket. A befagyasztás-próbák mintája TEREMT-001, őrrel. A `test_kiadott_lap_kiadas_modban` a HAMART-001 kiadott voltát várja. Hiányra építő másik próbát nem találtam. |
| (e) A két új sor formája | OK | `dontesek/uj/f241-kiadas.md:15-16` | Grep a nyolccellás sormintára: 16 találat a 16 sorból. Mindkét új sor: `igen`, 🟢, és a forráscella a fájlban használt két alak egyike. |
| (e) DT-F241dov tartalma | OK | `dontesek/uj/f241-kiadas.md:16` | A leírt ok, minta és bukási feltétel egyezik a kóddal. A DT-F241dor tárgyát nem érinti. |
| (e) DT-F241dot a DT-F241dor mellett (E1) | **ELTÉRÉS** | `dontesek/uj/f241-kiadas.md:15` és `:13`; `lapgen/fo.py:79-81`; `megjelenites/md/keret.py:33-34` | A `dor` megengedi, hogy a rejtett `ts=` mező eltérjen. A `dot` szerint 12-30-i dátumnál „Csak az »Elkészítés dátuma« sor és a kizárási mellékletek »generálva« sora változhat, a lapokon más nem”. A kód szerint a dátum a `ts=`-be is bekerül, minden generált blokk nyitó jelölőjében. Szó szerint véve a 12-30-i lap a `dot`-ot mindenképp megsérti. |
| code-review | OK | – | `medium`, a tartományra: üres lista, lelet nincs. |
| CI az új fejen | NEM ELLENŐRIZHETŐ (még fut) | – | `gh run view 52597370090`: a `headSha` 371a126e2. Zöld: tesztek_1, tesztek_2, e2_e37, gyokerok, titokkereses, e1, ellenorzes. Fut: `feladatkovetes` (ebben van az „F241 adatvedelem tesztek” lépés). A lapgen-tesztsort (F251) a DT-F241doq szerint a CI nem futtatja. |
| Lista 1. Kiszűrt vagy törölt sorok | OK | `teszt_kolofon.py` | Egy törölt sor: a HAMART-os `frissesseg` hívás, a TEREMT-001-es váltja. |
| Lista 2. Kulcstartomány | nem érintett | – | Adat nem változott. |
| Lista 3. A nulla-diff hatóköre | OK | – | A két fájlon kívül minden követett fájlra áll; a dátum nélküli generálás `ts=b:` hash-ére nem. |
| Lista 4. Adattáblák Δ-ja | OK | – | `git diff --numstat a55ab8cde 371a126e2 -- adat konkordancia` üres: minden tábla Δ-ja 0. |
| Lista 5. A brief ⛔ pontjai | NEM ELLENŐRIZHETŐ | – | Briefet nem kaptam. |
| A2, A6 | nem érintett | – | A tartomány nyitott tételt nem ír; E12–E15 figyelmeztetést nem vizsgáltam. |
| A1, A3–A5 | nem érintett | – | A tartományban nincs motívum-, lap- vagy tanulmányszöveg. |

ELTÉRÉS-ek súlyosság szerint:

1. **E1, csekély, 2026-12-29-i dátumnál nem hat.** A DT-F241dot kizáró mondatából hiányzik a rejtett `ts=` mező. Egy félmondat rendezi (például „és a rejtett `ts=` mező, ahogy a DT-F241dor”). Mivel szerkesztői döntés szövege, a kiegészítésről a hívó dönt.

Saját eljárási megjegyzés: a `futtat.py --help` nem súgót ad, hanem beállt a gép tesztsorába (2. helyre, a 23844-es folyamat mögé). Leállítani nem tudtam. A kód szerint, ha sorra kerül, egy nem létező `teszt_--help` betöltési hibájával azonnal kilép, tesztsort nem futtat. A Frissesseg osztályt ezért a gépsoron kívül, közvetlenül unittesttel futtattam.
