# F241 — a héber versszámok átváltása: a Tervező terve

- **Forrás:** friss Tervező (Opus), a válasz változtatás nélkül, a vonal alatt.
- **Dátum:** 2026-12-23.
- **Jóváhagyás** (a szerkesztő, szó szerint): „Igen, kerüljön be” (F241-D80; végrehajtó: KI23.7).

---

**Ajánlás: a szótár adatában ne írjunk át egyetlen számot sem; a meglévő átváltást kell megjavítani, a kiadás előtt, a KI23.7 első lépéseként, és nemcsak a 26 helyre, hanem az ugyanilyen okú többire is.**

*Alap: `origin/claude/f241-egyadat-gyujto` (bf3ead404) és `origin/claude/f241-ki23-9-bdb` (a735301f1). Csak olvastam. A cikkszöveget a `meres.py` függvényeivel mértem a D:-s gyűjtő-munkafán; annak érintett fájljai azonosak az ággal.*

## A kérdés rosszul van feltéve
- **A szabály már megvan (F182/F32):** a cikk Károli-számot ír, a héber megőrzésével, pl. „2Krón 14:15 (héber számozás: 14:14)” (`eszkozok/lapgen/bemenet/kartya.py:392, 510`; `naplok/F182_jelentes.md:147`). A 26 helyen ez az átváltás marad el.
- **A „jelöletlen” nem pontos.** 26-ból 18 helyen a cikk téves jelet tesz ki: „Préd 4:17 *(a Károli-fordításban nincs ilyen vers…)*” (`kartya.py:391, 537`). Pedig van: Károli Préd 5:1. (17-et a kész szövegben láttam, a 4Móz 17:23-at a kódból következtetem.)
- **Mind a 26 BDB-hely.** A `minta.py --szamozas` a Thayert nem méri, arról ez a szám semmit nem mond.
- **A 238 „kétértelmű” nagy része ugyanez a hiba:** 157 a Préd 5-ben áll, ahol a Károli-szám rendre eggyel nagyobb. Ez rosszabb a 26-nál, mert létező, de másik versre küld. Példa: H7451 „Préd 5:12”; ott a Károliban „Édes az álom a munkásnak” áll, a „gonosz nyavalya” az 5:13.
- Megáll: a 31 / 26 / 5 / 238 szám, és hogy az 5 téves riasztás (Neh 7:68, lovak) jó helyen van.

## 1. Hol a hiba

| Réteg | Hely | Bizonyíték |
|---|---|---|
| A `bdb_vers_jelentes` generátora a Macula régi `karoli` oszlopából vált; a KI23.13-ban javított táblát csak ellentmondás jelzésére nézi | 16: Préd 4:17 (11), 4Móz 25:19 (2), Neh 7:68 (3) | `eszkozok/olvaso_szerver/bdb_vers_jelentes.py:571, 578, 720`; `adat/bdb_vers_jelentes.tsv:7531` (`nincs_karoli`) |
| A cikk hivatkozás-felismerője a szám utáni kettőspontnál nem vált | 2: Hós 2:25, Dán 6:29 | `kartya.py:60`; ugyanez a minta: `lexikon_general.py:4565` |
| Fölös szóköz a nyers magyarban („Náh 2 :14”, „2Kir 12 :22”); a takarítás az átváltás után fut | 2 | `kartya_lap.py`, a lépések sorrendje |
| Az átváltó térkép szavanként, az angol szövegből készül; ami ott más vagy kiszűrt, kimarad | 6: Ez 21:33, Mal 3:19, 4Móz 17:23, 4Móz 17:14, Jób 40:31, Préd 11:10 (itt kettőspont is) | `gerinc.py:663, 817` |

- **A versmegfeleltetés mind a 26-nál jó, a nyers angol héber száma szándékos.**
- **A 6 „nem” sor:** négynél a nyers magyarban más, hibás szám áll (pl. Mal 4:19, 1Sám 17:14), és ma futás közbeni javítás írja át. A KI23.9 ága ezt a négyet már beírta az adatba. A másik kettő a szóközös alak: a szám ott van, csak a mérő nem ismeri fel.
- **Olvasó:** a szövegben a héber szám marad, alatta „Versszámozás: … = Károli …” sor áll ugyanebből a táblából (`blokkok.py:1808`). Ott ezeknél a pár hiányzik vagy hibás.
- **A teljes kör a táblában:** 176 sor tér el a versmegfeleltetéstől (Préd 5: 155; Préd 4: 11; Neh 7: 8; 4Móz 25: 2). Ebből 171 javítandó, 5 (lovak) marad. A KI23.9 ágán ugyanennyi, tehát az a task nem oldja meg.

## 2. Lehetőségek

| Lehetőség | Mi mozdul | Ítélet |
|---|---|---|
| A) Átírás az adatban | magyar szöveg, `forras_hash`, `forditasok`, javítónapló; az angol és a magyar szétválik; az átváltó a már átírt számot újra eltolhatja (5:1 → 5:2); a 238 marad | nem |
| B) Az átváltás javítása (generátor + felismerő + tartalék a teljes verstáblából) | 171 táblasor `karoli_vers`, `vers_feloldas`, `okkod` mezője és a cikk száma; a kulcs (`strong`, `sorszam`, `poz`), a szöveg és a hash nem | **igen** |
| C) Kettős szám kézzel az adatban | mint A, és a megjelenítő megduplázza | nem |
| D) Semmi | a cikk létező versre azt írja, hogy nincs | nem |

- **Próbafutás memóriában, a teljes verstáblával és a kettőspont-javítással:** a biztos hiba 31 → 2 (a két szóközös alak), a kétértelmű 238 → 47.
- **Ez a próba az 5 lovas helyet is tévesen átírta,** ezért név szerinti kivétel kell (H0705, H5483, H6505 kétszer, H7651).
- A 47 maradék főleg „v.6:19” alakú, könyvnév nélküli utalás és az 1Krón 6 és 12.
- Tartományoknál a mérő a belső verseket nem látja; ezt a vak minta nézze.
- **Kiadvány:** a kettős alak ott is jó. A cikk és az olvasó közös megjelenítése a KI23.6-é.

## 3. Ütemezés
- **KI23.7, a kiadás előtt, új task nélkül.** A tábla, a `lapgen/` és az `olvaso_szerver/` már írható benne; a KI23.5 után fut, amely a hivatkozásokat még mozgatja. Külön commit és napló, a jeljavítások előtt.
- **A tasksorba kell:** leírás és mérce; az írhatók közé `eszkozok/lexikon_general.py`, `eszkozok/ellenoriz.py` és új feloldásértéknél `adat/SEMA.md`.
- **A KI23.9-et ne bővítsük:** írhatná, de most zárul, és a tábla utána még kétszer változik. A KI23.4 Thayer, nem ide tartozik.
- **A KI24.1 már a jó számokat kapja,** mert a KI23.7-re vár. A KU15.1-ben (kiadás után) marad az 1Krón 6 és 12, az 5Móz 5 és az összevont versek.
- **A két kiadandó cikk szótárkártyáin:** a 26-ból 0. A HAMART-001-ben 6 kétértelmű hely van: H7451 öt (Préd 5:12 kétszer, 5:13, 5:15, 12:14), H0056 egy (Ézs 3:26). Az ISTENTISZT-001-ben 0. A mai HAMART-lapon az öt Préd-hely nem látszik; újrageneráláskor jelenhet meg.

## 4. Mérce
1. **Tábla:** a változott sorok halmaza pontosan az írás előtt újramért lista (ma 171); csak a három mező változik; a többi sor (ma 161 883) bájtra azonos, a fejléc kivételével.
2. **Szöveg:** a `bdb_szakaszok`, `bdb_szakasz_hu`, `forditasok` és a versmegfeleltetés hash-e változatlan ebben a commitban.
3. **`minta.py --szamozas`:** biztos hiba 31 → 5, pontosan a lovas helyek; a kétértelmű maradék soronként megnevezve.
4. **Új számláló:** „nincs ilyen vers” jel olyan helyen, amelynek van Károli-párja: 0.
5. **Cikkszöveg előtte/utána mind a 8090 szócikken:** csak hivatkozás-szám és a jele változhat.
6. **Tanú:** a szó álljon a TAHOT szerint az új Károli-versben. A 269 helyből 187-nél csak ott áll, 26-nál mindkét versben, 45-nél egyikben sem, 11-nél csak a régi szám alatt (ebből 4 lovas hely). Az utóbbi két csoportot el kell olvasni; a többire 50 soros vak minta.
7. **Próbasértés:** egy régi `nincs_karoli` sor visszatéve; egy lovas hely átírva; egy már átváltott szám újra eltolva; kettőspontos és szóközös alak. Mindnek buknia kell.

## Bizonytalan
- A 171 sort nem olvastam el egyenként; a Préd 5-öt néhány versen és a TAHOT-tal ellenőriztem.
- A teljes verstábla mint tartalék más kiadás számát („van d. H.”) is átírhatja; ezt ki kell zárni.
- A Thayer ószövetségi idézeteinek számozása nincs megmérve. Külön mérés kell, mielőtt bárki hibátlannak mondja.
- Hány motívumvers kap új BDB-helyet a lapokon, csak a próbagenerálás mutatja meg.

## A szerkesztőnek
A szótár szövegében nem írunk át versszámot, mert a cikk már most is Károli-számot mutat, mellette zárójelben a héberrel. Ez az átváltás néhány helyen elakad, és van, ahol tévesen azt írja, hogy a vers nincs meg a Károliban. A hiba nem 26 helyet érint, hanem jóval többet, főleg a Prédikátor 5. fejezetében, ahol a szám egy verssel arrébb mutat. Az átváltót javítjuk meg a kiadás előtt, a szótár szövege közben nem változik. A két kiadandó cikk közül csak a bűnről szólót érinti, hat helyen.

**Eldöntendő kérdés nincs:** az érvényes szabályt kell végrehajtani.

### Critical Files for Implementation
- C:\Users\bases\Desktop\Bible-Study\eszkozok\olvaso_szerver\bdb_vers_jelentes.py
- C:\Users\bases\Desktop\Bible-Study\eszkozok\lapgen\bemenet\kartya.py
- C:\Users\bases\Desktop\Bible-Study\eszkozok\lapgen\bemenet\gerinc.py
- C:\Users\bases\Desktop\Bible-Study\adat\bdb_vers_jelentes.tsv
- C:\Users\bases\Desktop\Bible-Study\eszkozok\azonossag\minta.py