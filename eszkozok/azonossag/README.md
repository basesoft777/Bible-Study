# Azonosság: a négy szám mérője (KI22.2)

Egy szótári hibahelyre négy réteget mér a valódi megjelenítő függvényekkel.

## A négy szám

- `angol`: a nyers angol adat (BDB/Thayer szakasztábla, SECE, LSJ), javítóréteg nélkül.
- `magyar`: a nyers magyar adat (BDB: `bdb_szakasz_hu`; Thayer: `forditasok`, `sz<n>`, nem elavult). SECE, LSJ: `-`.
- `cikk (lap nélkül mérve)`: a lapgen függvényeivel (javítótáblák, Károli-számozás). LSJ: `-`.
- `olvasó`: az olvasó render-függvényei memóriában épített SQLite-on; a csukott angol eredeti is látható szöveg.

Ítéletek: `R` rossz, `J` jó, `H` hiányzik vagy nem mérhető (mindig bukás), `-` nem értelmezhető (okkal).
`J` csak ott áll, ahol a mérő a helyet látta.

- Az ismeretlen könyvű vagy bizonytalan alakú hely (tartomány belseje, „és” utáni vers, latin betűhöz tapadt szám,
  „1Móz 24,11”, a `ma` szórészletként) kétes, tehát `H`.
- „(héber számozás: f:v)” jelölésnél a hely azonossága a héber szám.
- A cikk Károli-számozású: ha a héber szám Károli-párja más, és a cikk a héber számot jelölés nélkül (vagy jelöléssel
  rossz Károli-számot) írja, `R`; ha a pár nem ismert, `H`. A pár forrása, ebben a sorrendben:
  1. a `Karoli_versmegfeleltetes.tsv` kitöltött `igehely_mt` mezője; ha a vers szövege mást mond, a pár vitatott (`H`);
  2. a `naplok/BEOLVASZTAS/versszam/ures_igazolt.tsv` (a KI23.13 írja): az üres mező igazoltan azonos szám;
  3. üres mezőnél a vers szövege: az a Károli-vers a TAHOT-ban, amelyben a héber vers Strong-számainak (Macula `ref` és
     `strong`) legalább 80%-a áll, ha a többi verset legalább 30 százalékponttal megelőzi. Különben a pár nem ismert.
  A szócikk egyetlen szava nem igazol számot. A Macula `karoli` oszlopa nem forrás.
- Más kiadás („van d. H.”, Baer, Ginsburg) melletti száma nem héber számozású: Károli-számként mérendő, a mellette álló fő
  hivatkozás párja szerint. `R` csak akkor, ha a két idézett szám egyike sem a Károli-szám; ha nem dönthető el, `H`.
- Az olvasó „Versszámozás: … = Károli …” megjegyzése nem a szócikk szövege: a mérő nem számolja.
- Ha a `ma` az alapállapot egyik nyers rétegében sem állt: minden réteg `H` (elírás?).
- Jó helynél a TAHOT/TAGNT tanú jelzés (az okban), nem ítélet.

## Parancsok

    python eszkozok/azonossag/teszt_azonossag.py                      azonosságpróba a mai fán (--lista FÁJL)
    python eszkozok/azonossag/teszt_azonossag.py --probahelyek FÁJL [--allapot c666ad894|munkafa]
    python eszkozok/azonossag/teszt_azonossag.py --hely SZOTAR STRONG MA HELYES [--hely ...] [--allapot ...]
    python eszkozok/azonossag/teszt_azonossag.py --negy-szam LÁNC [--elobb SZKRIPT]
    python eszkozok/azonossag/teszt_azonossag_egyseg.py [--vegig VegpontokKozott]
    python eszkozok/azonossag/minta.py --rossz | --jo MAG | --szamozas [--lista FÁJL]

`--allapot` alapértéke `c666ad894`. A `--hely` kilépőkódja: 0, ha minden mért réteg `J` vagy `-`; 1, ha van `R`;
2, ha van `H`. Egyszerre egy mód adható; `--elobb` csak `--negy-szam`, `--lista` csak az azonosságpróba mellett.

## Lánc-mód

A napló a `naplok/BEOLVASZTAS/<LÁNC>/naplo.tsv` (KI23.1; a megfeleltetés: `naplo.py`). A visszavont és a
származtatott sor nem hely. A cellát a napló `alap` commitjából játssza vissza.

- Az összevetés egysége a szócikk: a keret addig bővül, amíg az utána-alak a Strong várt szövegében egyértelmű.
  Előbb szó szerint, majd a megjelenítésre érzéketlen jel-sorozattal (latin szavak és igehelyek).
- Mind a négy réteg mért, akkor is, ha a napló egy nyelvet ír: a másik nyelvben a régi hivatkozás (szövegcserénél a
  kivett szó) nem maradhat.
- Ha a hely az `alap` megjelenítésében sem jelent meg: `-`, okkal. Kimenet rétegenként `jó/mért` és a `-` okai.
- A négy szám mellett lefut a minőségőr (`eszkozok/minoseg/minoseg.py ellenoriz --lanc <LÁNC>`, KI22.14). Előtte a
  lánc vak mintája kell: `minoseg.py minta --lanc <LÁNC> --iro NÉV`, és az ítéletek nem az írótól.
- Bukás: bármely `R` vagy `H`, hiányzó vagy üres napló, naplóhiba, sérülő mérce, hiányzó minőségőr-eredmény.
- `python eszkozok/azonossag/foproba.py sece`: a teljes parancs főpróbája ideiglenes git-klónon.
- A `forditasok` BDB-sora elfogadott hely (az olvasó teljes szövege innen jön; a cikk `-`).

## Mit nem mér, ismert korlátok

- A kiadott lapot (`kiadott_lap` oszlop), a vers-nézetet, a keresést, a `BDB_teljes_unabridged` eltérését.
- Ha a javítandó helyhez még él a `szotar_hu_javitas` (B78) sora, a javított adaton a lapgen elutasítja a sort
  („elavult”), és a cikk `H`: a javítósort a lánccal együtt ki kell vezetni.
- Az olvasó kártyája a `^` jelet felső indexként mutatja; a hozzátapadt szám (pl. „Co^1:22”) ott kétes.
- Ha a megjelenítés a csere környezetét úgy írja át, hogy egyik keret sem található, `H` (vagy `-`, ha az `alap`
  megjelenítésében sem állt).
- A `--hely` és a próbahelyek a hivatkozást darabszámmal keresik a szócikkben, nem a konkrét mondatban.
- Nem igazolja, hogy a `helyes` tartalmilag helyes: azt a tanú és a tanúkapu dolga.

## Hibatűrés (KI23.9)

- Ha a renderelés egy fajtában (cikk, olvasó, nyers réteg, azonosságpróba) a próbált elemek több mint 1%-án kivételt
  dob, a mérő nem ad számot, és 3-as kóddal áll meg; a hívó nem nulla kóddal bukik.
- 1% alatt a hibák száma a szám mellett áll (`renderelési hiba`, `nem renderelhető szócikk`).
- 0 vizsgált elem hiba.
