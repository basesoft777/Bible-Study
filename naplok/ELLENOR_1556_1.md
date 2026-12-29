TISZTA

Brief: `KIADAS_UTAN_gazda_brief.md`, „0. PR” szakasz · PR basesoft777/Bible-Study#1556 · tartomány `4b43117fc..1994fb027` · szint: teljes (`feladatok.py szint 241`)

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 0. modell | OK | – | kért: opus; tényleges: Claude Opus 5.6 (`claude-opus-5-6`). A diff adattáblát, `modell` mezőt nem ír. |
| code-review (medium, 1556) | OK | – | a skill lefutott, 0 lelet |
| (1) a CI-bukások köre | OK | – | `gh run view 52603566125 --log-failed`: 4 FAIL: `test_411_csak_mutato`, `test_szakaszrend`, `test_valtozat_mondat`, `test_cella_glosszaval` |
| (1a) szakaszrend | OK | `lexikon/HAMART-001_TUDOMANYOS.md:3094` | az alcím „Ókori értelmezők” → „Ókori és középkori értelmezők”; a 10 tanú mindkét lapon megvan; a 9. szakasz táblasorainak száma 22 → 22 |
| (1b) 4.11 | OK | régi lap 2177. sor; új lap 3065. sor | a régi 4.11 egyetlen címsor volt, benne link a 9. szakaszra, törzs nélkül. A tábla mindkét lapon a 9.-ben áll; mind a 7 sor első négy mezője (héber, Targum, Vulgata, LXX) azonos, ha a „3:16:” utáni kettőspontot nem számítjuk. Csak a „Mit mutat” szövege és az arányszámok változtak (a kiadás lapszövege, nem ennek a PR-nak a tárgya). |
| (1c) változat-mondat | OK | új lap 3089. sor | „ugyanabban a görög szócsaládban marad: a lánc szava minden kiadásban áll” → „ugyanahhoz a görög szócsaládhoz tartozik: a szócsalád minden kiadásban jelen van”; a Jel 19:2 változata és a kiadások listája azonos |
| (1d) glosszás cella | OK | új lap 226., 231., 235. sor | a cellák szövege azonos; a lábjegyzetjel a Jelentés cellából kikerült, az Igazolás oszlopban korábban is, ma is áll. A 2. szakasz 49 helye a két lapon azonos. |
| (1e) `Arany.test_G6_hianyjel` | OK | `lexikon/ISTENTISZT-001_TUDOMANYOS.md:185-` | a régi lapon 11 „nincs hozzárendelés” cella; az újon 10 helyén „—”, az 1Móz 4:26-nál valódi jelentés („név: Isten megjelölése · 3”). Sor nem tűnt el. |
| (1f) `test_rontott_masolat_jelez` | OK | új lap 1.5. pont | a „10. (Értelmezés)” alak helyett ma „a 10. szakasz (Értelmezés)” áll; a mondat megvan |
| (2) próbák ereje, HAMART-lap | OK | `eszkozok/teszt_hatastortenet.py:55-83`, `:113-115` | memóriabeli rontás, mind BUKIK: harmadik alcím törölve; két alcím felcserélve; számozott alcím; tábla törölve / megkettőzve a 4.-ben / átköltöztetve; régi fejlécű második tábla; a régi 4.11 mutató visszatéve; mondat csonkolva; a görög változat törölve. A régi lapon mind a négy próba bukik. |
| (2) glosszás cella | OK | `eszkozok/teszt_szotari_gerinc.py:1270-1279` | mindhárom helyen (1Móz 4:7, 3:16, 5:29) mind BUKIK: cella kiürítve; jel a cellában; jel törölve; sor törölve. Erősebb a réginél, mert sorhoz kötött. |
| (2) olvasói kapu | OK | `eszkozok/teszt_olvasoi_kapu.py:218-225`, `:513-519`, `:658-668` | a G6 mindkét lapon BUKIK, ha a hiányjelet egy valódi cellába visszatesszük, és a régi ISTENTISZT-lapon is. A szintetikus minta BUKIK, ha a kapu mintája a két jel közül csak az egyiket ismeri. A `test_rontott_masolat_jelez` BUKIK, ha a SZAKASZ_HIV vagy a MUNKASZO kapu üres listát ad. |
| (2) üresen teljesülő állítás | OK | ugyanott | nem találtam. A G6 tagadó állítását a fájl létezésének ellenőrzése és a fenti rontás fedi; a 4. szakaszra szóló tagadást a `0 < a < b` védi; a beszúrást az `assertNotEqual`. |
| (3) lap, adat, generátor | OK | – | `git diff --name-status`: 3 fájl, mind `eszkozok/teszt_*.py`; az `adat`, `konkordancia`, `lexikon`, `nyilt_mag`, `eszkozok/lapgen`, `lexikon_general.py` numstatja üres |
| (4) a három tesztfájl | OK | – | egyszerre futtatva mindhárom kilépési kódja 0; `teszt_olvasoi_kapu`: 99 teszt, OK |
| (5) E5, törölt címsor | OK | `eszkozok/ellenorzes/szabalyok.py:345-` | a szabály csak a `base..head` diff törölt `##`/`###` sorait nézi; ebben a diffben 0 ilyen sor van (`grep -cE '^-#{2,4} '`). A 4b43117fc futásában 33 ilyen HIBA volt. |
| (5) E56 | OK | `eszkozok/lap_hibaszam.py:956`, `:509`, `:533`, `:542` | `kotelezo=False` mellett üres eredménnyel tér vissza, ha a diff sem lapbemenetet, sem mérőt, sem kapufájlt nem érint. A `teszt_e` a tesztfájlt az első kettőből kizárja, a harmadik zárt lista. Push-eseménynél az E56 nem mér (`e56_lap_hibaszam`). |
| CI a fejen | OK (egy job még fut) | – | `gh run view 52611961061`: `headSha` = 1994fb027; `e1`, `e2_e37`, `tesztek_1`, `tesztek_2`, `gyokerok`, `ellenorzes`, `titokkereses` success; a `feladatkovetes` a jelentés írásakor még futott |
| Brief: „a workflow-ban a neve nem szerepel” | OK | `.github/workflows/ellenorzes.yml` | a `teszt_olvasoi_kapu` valóban nem szerepel; a `teszt_hatastortenet` (416.) és a `teszt_szotari_gerinc` (459.) igen |
| Brief: „nézd át a többi lapolvasó tesztet is” | NEM ELLENŐRIZHETŐ | – | a tartományban nincs nyoma. A munkafában két további tesztfájl (`teszt_kesz_lap_hamart.py`, `olvaso_szerver/teszt_visszhang_kapu.py`) módosítása készül; egyik sem szerepel a workflow-ban, így a CI-t nem viszik pirosra. A PR leírása nem említi őket. |
| Brief: mérce (lap bájtra változatlan) | OK | – | a diff lapot és lapbemenetet nem érint; lapot nem generáltam |
| Brief: „a main CI-je zöld” | NEM ELLENŐRIZHETŐ | – | csak a merge után mérhető |
| A1–A2 | OK | – | a PR és a commit állításai a fenti mérésekkel egyeznek; nyitott tételt nem ír |
| A3–A6 | OK (nem érintett) | – | a diffben nincs motívum-, próza- vagy adatsor |
| 1. törölt sorok | OK | – | 27 törölt sor, mind tesztkód és docstring: 12 + 12 + 3 (`git diff --numstat`), lapsor 0 |
| 2. kulcstartomány | OK (nem érintett) | – | adat nem változott |
| 3. nulla-diff hatóköre | OK | – | lapra, adatra, generátorra áll; a három tesztfájlra nem |
| 4. adattáblák sorszáma | OK | – | az `adat/` és a `konkordancia/` alatt nincs változott `.tsv`, Δ = 0 |
| 5. ⛔ pontok | OK | – | a megállási feltétel (valódi tartalomhiány a lapon) nem állt be, l. (1) |

ELTÉRÉS nincs.

A mérés módja: a rontásokat a commitolt lapok memóriabeli másolatán futtattam a tesztosztályok saját metódusaival (soron belüli, csak ASCII-t tartalmazó Python). A repóba nem írtam; a régi két lap ideiglenes másolata és a három teszt kimenete a session scratchpad mappájában áll. A munkafában a másik alágens két módosított fájlja a mérést nem érinti.
