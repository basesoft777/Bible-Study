# Azonosság: a négy szám mérője (KI22.2)

Egy szótári hibahelyre négy réteget mér a valódi megjelenítő függvényekkel.

## A négy szám

- `angol`: a nyers angol adat (BDB/Thayer szakasztábla, SECE, LSJ), javítóréteg nélkül.
- `magyar`: a nyers magyar adat (BDB: `bdb_szakasz_hu`; Thayer: `forditasok`, `sz<n>`, nem elavult). SECE, LSJ: `-`.
- `cikk (lap nélkül mérve)`: a lapgen függvényeivel (javítótáblák, Károli-számozás). LSJ: `-`.
- `olvasó`: az olvasó render-függvényei memóriában épített SQLite-on; a csukott angol eredeti is látható szöveg.

Ítéletek: `R` rossz, `J` jó, `H` hiányzik vagy nem mérhető (mindig bukás), `-` nem értelmezhető.
`J` csak akkor, ha a `ma` nem áll ott, és a `helyes` legalább annyiszor áll, ahányszor a `c666ad894` nyers
rétegében a kettő együtt. Az ismeretlen könyvű hely, amely a `ma` lehet, kétes, tehát `H`.
Jó helynél (`ma` = `helyes`) az érték azt méri, hogy a hely ott áll-e. A TAHOT/TAGNT tanú mindig csak jelzés: a szótár
olyan verset is idéz, amelyben a szó maga nem áll (250 jó BDB-helyből 27).

## Parancsok

    python eszkozok/azonossag/teszt_azonossag.py                      azonosságpróba a mai fán (--lista FÁJL)
    python eszkozok/azonossag/teszt_azonossag.py --probahelyek FÁJL [--allapot c666ad894|munkafa]
    python eszkozok/azonossag/teszt_azonossag.py --hely SZOTAR STRONG MA HELYES [--hely ...] [--allapot ...]
    python eszkozok/azonossag/teszt_azonossag.py --negy-szam LÁNC [--elobb SZKRIPT]
    python eszkozok/azonossag/teszt_azonossag_egyseg.py

`--allapot` alapértéke `c666ad894` (`--probahelyek`, `--hely`); a `--negy-szam` és az azonosságpróba a mai fát méri.

## Lánc-mód

A napló a `naplok/BEOLVASZTAS/<LÁNC>/naplo.tsv` (KI23.1 formája; a megfeleltetés: `naplo.py`). A visszavont sor nem
hely, a származtatott sem. A cellát a napló `alap` commitjából játssza vissza. Ismeretlen tábla, fajta, kulcs,
hibás pozíció: bukás. Bukás az is, ha a minőségőr (`eszkozok/minoseg/teszt_minoseg.py`) nincs bekötve.

## Mit nem mér

- Ha a `ma` a szócikkben máshol jogosan is áll (H3372, Péld 31:30), a javítás után is `R`: a hely ott csak lánc-módban mérhető.
- A cikk a Thayer-fej második és későbbi szakaszát elhagyja (`thayer_fa`); az ott álló hely a cikkben `H`.
- A kiadott lapot (`kiadott_lap` oszlop).
- BDB `forditasok`-sort a naplóban (a BDB magyar rétege a `bdb_szakasz_hu.tsv`): bukás.
- A lapon kívüli nézeteket (vers-nézet, keresés) és a `BDB_teljes_unabridged` eltérését.
- Lánc-módban a megjelenítés által átírt szövegkörnyezetet nem találja meg: `H`.
- Nem igazolja, hogy a `helyes` tartalmilag helyes: azt a tanú és a tanúkapu dolga.
