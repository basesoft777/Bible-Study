# Illesztési leltár és lap nélküli próba (F241, KI22.13)

**Lelet:** 13 illesztő közül a némán veszítők: a lapgen a 36 621 BDB-szakaszból 8822 kezdetét nem találja (ebből 7880 eleve 15 karakternél rövidebb), a vers → jelentés tábla 341, a célvers-kiemelés 495, a magyar szakaszra bontás 10 jelölős soron akad el (további 109 csak horgonnyal illeszthető); a H7451 esete reprodukálva (BDB-ág: 545 hivatkozás veszti el a szócikkét, 434 kap, 92 szakasz esik nullára). A hangos illesztők (B78, Thayer-beszúrások, kézi hivatkozás-javítás) hiánya 0.

`scope=eszkozok/illesztes | forras=eszkozok/illesztes/leltar.py | ts=2026-12-22`

- `leltar.tsv`: függvény, fájl, `def` sor, viselkedés (`nema` / `hangos`).
- `proba.tsv`: függvény, egység, várt, tényleges, hiány.
- Futtatás: `python eszkozok/illesztes/leltar.py` (kb. 80 mp, lap nélkül).
- Lánc utánpróbája: `python eszkozok/illesztes/leltar.py --osszevet <alap-ref> <új-ref|munkafa>`; elveszett hivatkozásnál 1-gyel lép ki.

**A H7451 négy szakasza:** ha minden példahelysor beleszámít, 23, 32, 48 és 44 → 0 (a terv számai). A lapgen szűrt bemenetén (`b19`: kiszűrt és Károli-vers nélküli sor nélkül) a negyedik 41. A négy szakasz azért esik ki, mert az ág szakaszszövegének eleje a H7451 8 szakaszánál (köztük ennél a négynél) nem található meg a nyers angol szócikkben (`_sor_kezdetek`: mind a 8 szövege változott), ezért a `poz` ablaka két szócikkre tágul, és a több szócikkben álló útvonal hivatkozása nem azonosítható. A `_poz_megbizhato` a H7451-re mindkét adatállapotban igaz, nem ez az ok (a minta `h7451_*` fájljain közvetlenül ellenőrizve).

**Olvasat:** a hiány nem mindenütt hiba. A `_gj_jelolt` üres jelöltje (28) részben szándékos (utalás, használati leírás); a `pelda_szocikk` 1395 hiányából a valóban nem eldönthető homonimák is itt vannak. Tételes szétválogatás nem történt.

**Nem mértem:** a smoke három vakfoltja (KI23.6); a Thayer normalizálás lap–olvasó eltérése (KI22.2).
