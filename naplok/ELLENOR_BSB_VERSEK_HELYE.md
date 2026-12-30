ELTÉRÉS: 2 tétel

**Brief:** `BSB_ELHELYEZES_brief.md` (F214, a session-jegyzetben; a repóban nincs) · **tartomány:** `e500e14ca..c2838249e` (2 commit, 3 fájl: `eszkozok/sqlite_epit.py`, `eszkozok/teszt_sqlite_epit.py`, `naplok/BSB_VERSEK_HELYE_2026-12-29.md`) · **szint:** teljes (`feladatok.py szint 214`) · **kockázat:** kód

Mindkét eltérés a napló szövegében van. A kódban és a versek elhelyezésében hibát nem találtam.

**Módszer.** A három adatbázist `mode=ro` kapcsolattal, csak olvasva kérdeztem le (a hívó kérésére, az ellenőr szokásos parancskörén túl). Az építő BSB-ágát a memóriában futtattam a valódi táblákon, adatbázis írása nélkül. Rövidítések: *élő* = `pardes.db` (2026-12-13), *nélküli* = `pardes.db.uj` (2026-12-28), *javított* = a munkafa próbaépítése. A javított építés a 25d6fa214 kódja; a c2838249e ehhez csak tesztet és naplót ad (`git log -1 -- eszkozok/sqlite_epit.py` = 25d6fa214), tehát a head kódjának felel meg.

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 0. Modell | OK | `.claude/agents/fuggetlen-ellenor.md:5` | Kért: `opus`; tényleges: `claude-opus-5-6`. A napló `modell: claude-opus-5-6` sora egyezik a commitok `Co-Authored-By: Claude Opus 5.6` sorával. |
| code-review (medium) | OK | – | A skill lefutott az ágra, lelete nincs (`[]`). Csak olvasott, tesztet nem futtatott. |
| (a) Enyhült-e a tartalmi őr | OK | `eszkozok/sqlite_epit.py:208,227` | A `bsb_bizonytalan` és a 0,5-ös küszöb nincs a diffben. A változás csak azt dönti el, melyik célt kapja meg az őr; a KJV szerinti cél is átmegy a küszöb- és az ütközésvizsgálaton. |
| (a) Kerülhet-e vers rossz helyre | OK | `eszkozok/sqlite_epit.py:872-885` | Két tanú. (1) TAHOT, a teljes könyvön belül: 21 683 versből 5-höz illik jobban más vers, mind ismétlődő szöveg (Zsolt 106:1, 107:1, 118:1, 118:29 ↔ 136:1; Jer 30:23 ↔ 23:19), és mind a saját számán áll. (2) A `kjv` tábla Strongjai ±35 versen: 6 vers (2Móz 12:28, 4Móz 22:39, 1Kir 18:34, 22:44, 2Kir 13:2, 15:4), ugyanaz a hat az élőben is; a nélküliben 17. A módszer nem lát olyan cserét, ahol két vers Strong-halmaza azonos. |
| (b) `kjv_szamozas` módú versek | OK | `eszkozok/sqlite_epit.py:872` | 648 vers, 8 322 sor. Mind a 648-nál a BSB-kulcs szerepel a `kjv` tábla ugyanazon Károli-versének KJV-kulcsai között. |
| (b) Fejezetdöntések | OK | `naplok/BSB_VERSEK_HELYE_2026-12-29.md:43-44` | Újraszámolva: 105 fejezet, 35 KJV, 70 héber, 1601 szavazó vers, 0 ellentétes, 3 döntetlen vers (3Móz 6:1, 4Móz 17:1, Ez 21:1). Döntetlen fejezet nincs. Neh 7: 1,6 : 4,0 (4 vers); 4Móz 30: 16,0 : 6,4 (16 vers). Az egyetlen verssel szavazó hat fejezet egyezik a naplóval. |
| (b) Vegyes fejezetek, határok | OK | – | Károli és BSB szövege összeolvasva: 4Móz 30:2–4, Neh 7:69–73, 9:38, 10:1, Jóel 2:27–32, 3:1–2, 3:5, Hós 1:10–11, 2:1–3, 2:21–22, 3Móz 5:19, 6:1, 6:8, 1Krón 5:26, 6:1, 6:15–16, Jób 38:38, 39:1–4. Mind a helyén. |
| (b) 4Móz 30:1–2 indoka | **ELTÉRÉS** | `naplok/BSB_VERSEK_HELYE_2026-12-29.md:37` | A napló szerint a 12 kimaradó vers „összevont vagy a küszöböt el nem érő”. A 4Móz 30:1–2 egyik sem: az ok `ütközés: a 4Móz 30:1 Károli-versre 2 BSB-vers esik`. A `Num.30.2` („Then Moses said to the heads…”) 1,00-val illik a Károli 4Móz 30:1-hez, tehát a helyén állna. Azért esik ki, mert a `Num.30.1` („So Moses spoke all this…”, tartalma szerint KJV 29:40) tartalék úton ugyanoda jut 0,60-nal. Az élőben is így volt, nem visszaesés; a leírt ok téves. |
| (b) Összevont Károli-versek | **ELTÉRÉS** | `naplok/BSB_VERSEK_HELYE_2026-12-29.md:46` | A napló csak a Jób 36:33-at nevezi meg olyan új versként, amelynél a BSB csak a fél verset adja. Az Ézs 64:1 ugyanilyen: a Károli-vers a KJV 64:1–2-t vonja össze, a BSB-ből csak a `Isa.64.2` áll ott („as fire kindles the brushwood…”), az „Oh, vajha megszakasztanád az egeket” fele hiányzik. A vers az élőben még üres volt, tehát most jelenik meg félig. |
| (c) Elveszett / megjelent / áthelyezett | OK | napló 3. pont | BSB-kulcsra és Károli-versre is: élő → javított: 0 elveszett, 261 megjelent, 0 áthelyezett. Nélküli → javított: 0 / 641 / 12. Élő → nélküli: 563 / 183 / 12. Versek: 21 422 / 21 042 / 21 683; sorok: 275 167 / 269 891 / 278 057. A közös 21 422 vers szavai, Strongjai, alaktana és sorrendje eltérés nélkül egyezik. |
| (c) A 12 rossz helyű vers | OK | napló 7. pont | A lista tételesen egyezik. Mind a 12 az élővel azonos helyre került vissza. |
| (c) A megjelent versek mintája | OK | – | A 261 új vers 17 fejezetből való; fejezetenként legfeljebb 2, összesen 31 vers Károlival összeolvasva, mind a helyén (köztük a Jób 36:33 félig, l. fent). |
| (d) Jelentéssorok | OK | `eszkozok/sqlite_epit.py:887` | `bsb` sorok a `normalizalas_jelentes`-ben: élő 273, nélküli 653, javított 12 (10 bizonytalan, 2 ütközés). A nyers fájl 21 695 verséből 21 683 van benn, a hiányzó 12 pontosan a jelentett 12. |
| (d) „nincs ilyen Károli-vers” ág | OK | `eszkozok/sqlite_epit.py:877-883` | Élő 21, nélküli 3 (Hós 13:16, Én 6:13, Ézs 64:12), javított 0. Az ág megmaradt, a célválasztás után fut, és soronként jelent, mint korábban. |
| (e) A 6. rész számai | OK | napló 6. pont | A csökkenő táblák listája és mind a 11 sorszámpár egyezik a két adatbázis `count(*)` értékével. |
| (e) A 6. rész okai és commitjai | OK | napló 6. pont | Mind a 20 commit létezik és az `e500e14ca` őse; ahol adattábla-változást neveznek meg, a `--numstat` igazolja. A `hibaok_kivetel` levezethető: −36 (03937ce3d), +22, −78 (066751a40), +65, −74 (3c4e54d13) = −101. Megjegyzés: a `szotar_hu_javitas` és a `javitosor_ok` listájából kimaradt az e065c9ab1 (−40, −39) és a c89e60293 (−32, −47); a `tanulmany_hivatkozas`-éból a 09a79759f és az ac50faccd. A megadott okot ezek nem változtatják meg. |
| (f) Elkapják-e a tesztek a hibát | OK | `eszkozok/teszt_sqlite_epit.py:359,446` | Memóriában elrontott kóddal, a két érintett osztály 14 tesztjén: javítás nélkül bukik (köztük a 12 vers tesztje és a kihagyottaké); „mindig KJV” mellett bukik (köztük a héber fejezeteké); 0,3-ra lazított küszöbnél bukik (`test_a_kihagyott_versek`, `test_kuszob_es_nem_ellenorizheto`). Ép kóddal 14/14. |
| (f) Teljes tesztfájl | OK | `eszkozok/teszt_sqlite_epit.py` | `python -m unittest teszt_sqlite_epit`: 91 teszt, OK, 474 s. |
| (g) `kk_leképezés` fogyasztója | OK | `eszkozok/olvaso_szerver/lekerdezesek.py:471,1564` | `git grep`: a `kk_leképezés` értékét az építőn és tesztjén kívül kód nem olvassa. Az olvasó a `bsb` táblából csak igehelyet, sorszámot, szót, Strongot, alaktant és `szamozas`-t kér. |
| (g) `vers_szamozas` fogyasztója | OK | `eszkozok/olvaso_szerver/lekerdezesek.py:466,667` | Nélküli → javított: csak a `szamozas` és a `szamozas_forras` változik, 623 sorban (`nincs_adat` → 596 `ellenorizetlen`, 26 `kjv`, 1 `mt`); a többi oszlop azonos. Az olvasó az `osztaly`, `kjv_igehely`, `mt_igehely`, `megfeleltetes_forras` oszlopot kéri, a változókat nem. |
| Brief 1. feladat | OK | `eszkozok/sqlite_epit.py:870-875` | L. az (a) és (b) sorokat. |
| Brief 2. feladat | OK | – | `git diff --numstat … -- adat konkordancia`: üres. |
| Brief 3. feladat | OK | napló 3., 5., 7. pont | Elveszett 0. A két szövegi pontatlanság fent. |
| Brief 4. feladat | OK | napló 6. pont | Táblánként egy sor, commit megnevezve. |
| Brief 5. feladat | OK | `eszkozok/teszt_sqlite_epit.py:485-489` | 1Krón 6:1, Neh 10:1, 1Krón 12:10 tesztelve. |
| Kapitányi kérések | OK | `eszkozok/sqlite_epit.py:224` | Döntetlennél a héber cél marad (`k > a`, külön teszttel). A 12 rossz helyű versre teszt van. |
| Megállási pontok | OK | – | Az őr nem lazult, az elveszett versek száma 0; megállási ok nem állt fenn. |
| „A kódolás Sonnet-alágensben” | NEM ELLENŐRIZHETŐ | – | A diffből nem látszik; mindkét commit Opus 5.6-ot nevez meg. |
| CI-jelentés | NEM ELLENŐRIZHETŐ | – | Az ág nincs a távoli repóban (`git branch -r --contains` üres), a head-re nincs futás (`gh run list --commit` üres). A `futtat.py`-t nem futtattam: a hívó szerint a teljes kapu a kiadás utánra marad, és lapgen nem futhat. Az E1–E37 eredménye ezért nem ismert. |
| A1 | OK | napló | Minden mérési blokk alatt proveniencia-sor áll, az olvasással végzett rész `manual` jelölésű. |
| A2 | OK | napló 4. pont | A 12 kimaradó vers valóban kimarad; a 36 könyv mérve. |
| A3–A5 | OK | – | A diffben nincs párhuzam, Remez/Sod-szöveg vagy vitás állítás. |
| A6 | NEM ELLENŐRIZHETŐ | – | Az E12–E15 kimenete CI-futás híján nem áll rendelkezésre. |
| Lista 1. Kiszűrt sorok | OK | – | 12 vers: 10 küszöb alatt (Préd 2:25 0,20; Hós 2:1 0,28; 11:11 0,45; 12:1 0,12; Ézs 9:19 0,43; 64:1 0,38; Jób 17:1 0,45; 36:33 0,50; Péld 12:1 0,46; Zsolt 145:13 0,50), 2 ütközés (4Móz 30:1–2). |
| Lista 2. Lefedettség | OK | – | 36 könyv a nyers fájlban és az adatbázisban is. |
| Lista 3. A „nulla-diff” hatóköre | OK | napló 3. pont | „A többi tábla sorszáma nem változik” igaz: csak `bsb`, `meta`, `normalizalas_jelentes` tér el. Ez sorszámra szól, nem tartalomra: a `vers_szamozas` 623 sora tartalmában változik, és ezt a napló nem mondja ki. A `meta` 130 sorral kevesebb, mert a munkafában nincsenek ott a `konkordancia/_nyers/` helyi fájljai; nem az ág hatása. |
| Lista 4. Adattáblák Δ-ja | OK | – | `adat/` és `konkordancia/`: egyetlen `.tsv` sem változott, Δ = 0. |
| Lista 5. ⛔ pontok | OK | – | A briefben ⛔ jelű pont nincs; a „Megállás” feltételei fent. |

**ELTÉRÉS-ek súlyossági sorrendben**

1. **4Móz 30:1–2 kimaradásának oka téves** (napló 4. pont). Ütközés, nem összevonás és nem küszöb: a `Num.30.2` a helyén állna, ha a `Num.30.1` nem esne ugyanarra a Károli-versre. Alacsony súlyú, régi állapot.
2. **Az Ézs 64:1 félig megjelenő vers, és nincs megnevezve** (napló 5. pont). Ugyanaz az eset, mint a megnevezett Jób 36:33. Alacsony súlyú.

**Megjegyzések, nem eltérések**

- Az olvasó az összevont Károli-versnél nem jelzi, hogy a BSB csak a vers egy részét adja. Két új ilyen vers van; hét további, két KJV-verset összevonó Károli-versnél már az élőben is csak egy BSB-vers állt (4Móz 29:39, Hós 1:11, Jób 16:22, Préd 2:26, Péld 11:31, Zsolt 13:6, Ézs 9:20).
- A napló fejléce szerint a munka „brief nélkül” ment; a session-jegyzetben van brief. A brief az ellenőrzés közben módosult a lemezen: a jelzett részben a címzett sora más, a feladat, a korlátok és a megállási pontok újraolvasva változatlanok.
- A munkafába nem írtam; `git status --short` a végén is üres.
