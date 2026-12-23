ELTÉRÉS: 2 tétel

*Kivágás a #1477 és a #1479 közös ellenőri jelentéséből (2026-12-23, 1. ellenőrzés, a `76f1a4e42` fejen); a fejléc, a közös pontok és a B. blokk szó szerint, az A. blokk a másik tanulmányé.*

*Független ellenőrzés, 1. kör · 2026-12-23 · modell: `claude-opus-5-6` (kért: opus) · szint: teljes · brief: `naplok/F75_MENET_BRIEF.md` (A, B), felülíró: `naplok/F75_IRANYITAS.md`. A két eltérés a B. blokkban áll, mindkettő enyhe; az A. blokk tiszta.*

## Közös pontok

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 0. modell | OK | mindkét menetnapló 1. sora | A naplók `claude-opus-5-6`-ot, a commitok `Claude Opus 5.6` társszerzőt írnak (`git log <bázis>..<fej>`). Adattábla-sor nem készült. |
| Bázis | OK | – | `git merge-base origin/main <fej>` mindkettőnél `bca25fbc6`. A PR-ok `headRefOid` értéke egyezik a kért fejjel; mindkettő `MERGEABLE` (`gh pr view`). |
| CI | OK | – | #1477: `ellenorzes` 51373310584, headSha `838eb5ad5`, success, minden job zöld. #1479: 51377736483, headSha `76f1a4e42`, success, minden job zöld. A `futtat.py`-t ezért nem futtattam újra. |
| code-review | nem fut | – | A diffben csak `.md` fájl van. |
| A1 | OK | mindkét napló | A lekérdezett és a `manual` rész külön jelölve; a Stander-cikk, illetve a két kommentár újra meg nem nyitása kimondva. |
| A2 | OK | mindkét napló, „Észrevett, nem javított” | A felsorolt tételek a fejen valóban állnak. |
| A3 | OK | – | A diff új párhuzamot nem hoz, meglévő címkét nem módosít. |
| A5 | OK | – | Nevesített tanító nem maradt (a blokkok 3. pontja). |
| A6 (E12–E15) | OK | – | A CI `e2_e37` jobja zöld mindkét fejen. |
| 1. törölt sorok | OK | – | Lásd a blokkok 3. pontját. Mindkét törlő commitban van `TÖRLÉS-SZÁNDÉKOS` sor. |
| 2. kulcstartomány | OK | – | H7198: 74 igehely, 76 szó. H1254: 47 igehely, 55 szó. H0853 az 1Móz 1:1-ben: 1 igehely, 2 szó. |
| 3. nulla-diff | OK | – | A diff mindkét PR-ban három fájl: tanulmány, menetnapló, döntésfájl. Lap, adat, motívumnapló nem változott. |
| 4. adattáblák | OK | – | `git diff --numstat … -- '*.tsv'`: üres mindkettőnél; Δ = 0 minden táblán. |
| 5. írható utak, ⛔ | OK | – | Csak az írható utak változtak; `jeloltek.tsv`, `general.py`, `ellenoriz.py` érintetlen. |
| Tanulmány-ellenőrző szkript | NEM ELLENŐRIZHETŐ | – | `tanulmany_ellenorzes.py` a D: meghajtón álló munkafára `ValueError: path is on mount 'D:'` hibával leáll. A Strong- és igehely-részt `lekerdez.py`-jal és közvetlen sorolvasással néztem. |
| Tanulmány 7. | kihagyva: #22 | – | – |

---

## B. PR #1479, TM3.1: `1Moz_1v1_bovitett`

**Ítélet: ELTÉRÉS: 2 tétel (mindkettő enyhe)**

Tartomány: `bca25fbc669bb9cf1107eefb9aa3991a92aa1132..76f1a4e422611b037c0058ed5ab49c777edb60a3`

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 1. leletek | OK | napló, „Elszámolás” | H0853; a két csonka hivatkozás; a *bará*-érv; az idő teremtése a Sodban; a kivétel: mind elszámolva. A T0 „Ami rá épül” táblájának minden sora javult, és három ott nem szereplő párja is. |
| 2. T0 átvezetése | OK | 59., 71., 88., 97., 100., 112., 124., 128., 160., 175. | A „Mindenképp” és a B) szövege áll. Eltérések, a naplóban indokolva: `n=47` az `n=55` helyett (ez a helyes); a két kommentár hivatkozása; kiejtés a 175. sorban. |
| **2. feltételesség a teljes fájlban** | **ELTÉRÉS (1.)** | Peshat, „A vers grammatikailag önálló, teljes tézismondatként áll …” | A Drash ⚠️ 2 és a Sod feltétele: „Ha a vers önálló főmondat (⚠️ 1)”, illetve „Ha a vers mindennek a kezdetéről szól”. A Peshat ugyanezt jelzés nélkül tényként mondja ki („minden más létezőt megelőzően”, „grammatikailag önálló”). Így a tanulmány a saját feltételét előre teljesültnek veszi, és a ⚠️ 1 vitáját (Rasi ↔ Cassuto, Young) is eldönti. Régi mondat; a T0 nem sorolta fel, a napló nem jelzi. |
| 3. kivétel | OK | – | A keresés találatai: 5. sor (új verziósor) és 25. sor (v3, régi verziósor). Törölve: a három Alkalmazás-válasz; Prince, Hagin, Capps ismertetése, forrássora és összegzése. Más nem törlődött; a gondolatuk név nélkül sem maradt. |
| 3. üres utalás a kivétel miatt | OK | 73., 97., 100. | „Vitatott pont (2)”, „⚠️ 1 és 2”, „5. pont”: mind élő hely. |
| 4. *bará*, igaz-e | OK | 59., 71. | A TAHOT mind az 55 előfordulását végignéztem, az igetörzset a Macula `morf` oszlopából (54 sor). **Qal 38:** alanya mindenütt Isten. **Nifal 10:** szenvedő, a teremtett dolog az alany (1Móz 2:4, 5:2; 2Móz 34:10; Ézs 48:7; Ez 21:30, 28:13, 28:15; Zsolt 102:19, 104:30, 148:5). **Piél 5:** emberi cselekvő (Józs 17:15, 17:18; Ez 21:19 kétszer; 23:47). **Hifil 1:** emberi (1Sám 2:29, hizlalni). A BDB a Qalra: „always of divine activity”. |
| **5. proveniencia, ellenpélda** | **ELTÉRÉS (2.)** | 71., NAPLO-blokk | A blokk 55 szót (TAHOT) és n=54-et (Macula) ad egymás mellett, magyarázat nélkül. A hiányzó egy a 2Sám 12:17 (בָרָ֥א, „nem is evék”). A TAHOT ezt H1254-nek veszi, alapigetörzsű alak, és az alanya ember (Dávid). A megadott TAHOT-forrásban ez az egyetlen látszólagos ellenpélda a „Qal: mindig Isten” állításra. A T0 megmagyarázta (a Macula H1262, „enni”), a tanulmányból és a naplóból kimaradt. Az állítás igaz, de a megadott forrásból így nem ellenőrizhető vissza. |
| 5. többi szám | OK | 65., 71., 175. | `scan H1254`: 47 igehely, 55 szó, `ts=2026-12-23T16:10Z`. Az igehely és a szó megkülönböztetve. Károli: Józs 17:15 „írts”, 17:18 „írtsd ki”, Ez 21:19 „kezet véss föl”, Ez 23:47 „vagdalják össze”. |
| H0853 minden helyen | OK | 61., 65. | A TAHOT 1Móz 1:1 két sora H0853. A „nincs önálló Strong-szám” alak a fájlban 0 találat. A 7. pont táblája csak az öt tartalmi szót sorolja, ott az *ét* nem hiányzik. |
| 4. Ibn Ezra, Ramban | OK (a T0-hoz mérve) | 97. | A mondat a T0 B) szövege. A két Sefaria-oldalt nem nyitottam meg. L. a 2. tájékoztatást. |
| 4. Sod | OK | 100. | Feltételes, a Peshat merizmusára, a ⚠️ 1–2-re és az 5. pont Augustinusára épül; új tartalom nincs. |
| 4. új név | OK | 97. | Csak Ibn Ezra, a T0 forrásával. |
| 6. leleten kívüli mondat | OK | – | A leletekhez nem köthető módosítás nincs; a két dátum kivétele E12, naplózva. A v3–v6 verziósor változatlan, a v7 pontos (a második csonka hivatkozás a tanítói résszel tűnt el, ezt a napló mondja ki). |
| Döntésfájl | OK | `dontesek/uj/f75-tm3-1.md` | `DT-F75j` = a 4. menet betűje. |
| ⛔ (⭐-küszöb, vita) | nincs | – | A vita következtetése feltételes. |

**Az eltérések, súlyossági sorrendben, javaslattal:**

1. **Peshat, a feltétel tényként kimondva.** A T0 erre nem ad szöveget, ezért a kapitány döntése. Lehetséges alak: „A tanulmány a verset önálló, teljes tézismondatként olvassa (lásd ⚠️ 1); a teremtéselbeszélés élén áll, …”.
2. **2Sám 12:17.** Egy tagmondat a NAPLO-blokkba: „a TAHOT 55. szava a 2Sám 12:17 »evék« igéje, a Macula H1262 alá sorolja”; ugyanez a napló lekérdezés-táblájába.

**Tájékoztatás (hatókörön kívül, nem eltérés):**

1. **Zsid 11:3, a hiányzó tagadószó.** Az *ex phainoménon* önmagában azt jelenti: „a láthatóból”, vagyis az átírás az idézet ellenkezőjét mondja. A TAGNT szövege: μὴ ἐκ φαινομένων (*mé ek phainomenón*), G3361 minden felsorolt kiadásban; az elöljáró itt *ek*, nem *ex*. A magyar szöveg („nem a láthatóból”) helyes, ezért az olvasó a jelentést jól kapja, csak a görög hibás. **Egy helyen áll:** a 127. sorban (`git grep -i phainom` a `genezis`, `ujszovetseg`, `motivumok`, `tematikus_lezart`, `motivumlog`, `melyelemzesek`, `lexikon` alatt: 1 találat). Régi hiba, a menet szabályosan naplózta. Félrevezető olvasói tartalom, ezért érdemes a javítókörben kijavítani, ha a kapitány engedi.
2. A 97. sorban az „Ibn Ezra **ezért** tagadja” a 2:7-re (a föld pora) is visszautal. A T0 képviselő-táblája és A) szövege szerint Ibn Ezra érve az 1:21 és az 1:27. Pontosabb: „Ibn Ezra az 1:21 és az 1:27 alapján tagadja”. A jelenlegi mondat a jóváhagyott T0-szöveg.
3. A 61. sor „jelöletlen tárgyeset-jelölő partikula” jelentése félreérthető; a napló jelzi.
4. A 112. sor „Gen 1:1-ben” alakja régi versformátum egy megérintett soron; az E8 nem jelzi, a TZ1 listájára tartozik.
