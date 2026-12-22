# Illesztési leltár és lap nélküli próba (F241, KI22.13)

**Lelet:** 21 illesztőből a némán veszítők: a lapgen a 36 621 BDB-szakaszból 8822 kezdetét nem találja (ebből 7880 eleve 15 karakternél rövidebb); 162 054 példahelyből 1395-nek nem azonosítja a szócikkét (a lapgen bemenetén 1366), további 1167-nek a kulcsa nem létező szakaszra mutat (1161); a saját magyar szakaszában 131 644 hivatkozásból 1142-t nem emel ki; a verstartomány-keresés 135 311 idézetcsoportból 35 023-at hagy ki; a vers → jelentés tábla 341, a magyar szakaszra bontás 10 jelölős soron akad el (további 109 csak horgonnyal illeszthető), a szócikkfej-horgony 3, a betűjavítás 8 javítópárt veszít. A H7451 esete reprodukálva (BDB-ág: 545 hivatkozás veszti el a szócikkét vagy a szakaszát, 434 kap, 91 létező szakasz esik nullára). A hangos illesztők (B78, Thayer-beszúrások, kézi hivatkozás-javítás) hiánya 0.

`scope=eszkozok/illesztes | forras=eszkozok/illesztes/leltar.py | ts=2026-12-22`

- `leltar.tsv`: függvény, fájl, `def` sor, viselkedés (`nema` / `hangos`).
- `proba.tsv`: függvény, egység, várt, tényleges, hiány.
- Futtatás: `python eszkozok/illesztes/leltar.py` (kb. 3 perc, lap nélkül).
- Lánc utánpróbája: `python eszkozok/illesztes/leltar.py --osszevet <alap-ref> <új-ref|munkafa>`; elveszett hivatkozásnál vagy nullára eső szakasznál 1-gyel lép ki. Csak a `bdb_szakaszok.tsv` jön a két ref-ből, a többi bemenet a munkafából: nem az ág teljes állapotát méri.
- Teszt: `python eszkozok/illesztes/teszt_illesztes.py`; a `H7451Elo` az élő adaton fut. A CI-be nincs bekötve.

**A H7451 négy szakasza:** ha minden példahelysor beleszámít, 23, 32, 48 és 44 → 0 (a terv számai). A lapgen szűrt bemenetén (`b19`: kiszűrt és Károli-vers nélküli sor nélkül) a negyedik 41. A négy szakasz azért esik ki, mert az ág szakaszszövegének eleje a H7451 8 szakaszánál (köztük ennél a négynél) nem található meg a nyers angol szócikkben (`_sor_kezdetek`: mind a 8 szövege változott), ezért a `poz` ablaka két szócikkre tágul, és a több szócikkben álló útvonal hivatkozása nem azonosítható. A `_poz_megbizhato` a H7451-re mindkét adatállapotban igaz, nem ez az ok (a minta `h7451_*` fájljain közvetlenül ellenőrizve). A terv 92 nullára eső szakaszából egy (H8599, `-/1`, 2 hivatkozás) nem létező szakaszra mutató kulcs, ezért itt 91.

**Hogyan mért, ahol nem a függvény hívása:**
- `tartomanyban` / `bdb_tartomanyban`: a függvény darabszám-feltételének másolata a fejezet teljes sorkészletére; a hiányban benne van a szakaszszöveg nélküli `tagolatlan` útvonal.
- `kiemel`: a valódi függvény, a hivatkozás saját magyar szakaszán (kibontott ág); azok a hivatkozások, amelyek kulcsához nincs azonos kulcsú magyar szakasz, nincsenek a nevezőben (a számuk a `proba.tsv` megjegyzésében), az okuk nincs szétválogatva.
- A forrásjavítások (`atiras_javit`, `_sorrend_csere`, `betu_javit`, `zarojel_javit`): egy javítópár akkor talált, ha a Strong angol vagy magyar szövegében változtat.

**Olvasat:** a hiány nem mindenütt hiba. A `_gj_jelolt` üres jelöltje (28) részben szándékos (utalás, használati leírás); a `pelda_szocikk` 1395 hiányából a valóban nem eldönthető homonimák is itt vannak. Tételes szétválogatás nem történt.

**Nem mértem:** a smoke három vakfoltja (KI23.6); a Thayer normalizálás lap–olvasó eltérése (KI22.2); a `szovegbe_igazit` átugrott szöveg utáni téves találatai.
