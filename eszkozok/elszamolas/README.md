# Elszámolás (KI22.11): ítélet → adat → cikk → olvasó

Minden ítélettábla minden ítéletsora pontosan egy osztályba kerül. Az eszköz adatot nem ír, ítéletet nem bírál felül.

## Parancsok

    python eszkozok/elszamolas/elszamolas.py                  elszámolás, kimenet: naplok/ELSZAMOLAS_meres/
    python eszkozok/elszamolas/elszamolas.py --helyi MAPPA    a helyi, követetlen fájlokkal is (csak név és darab megy a repóba)
    python eszkozok/elszamolas/teszt_elszamolas.py            teljesség, újraparszolás, szintetikus és valódi próbák
    python eszkozok/elszamolas/teszt_elszamolas.py --teljes   és a teljes újramérés a tárolt rétegekkel összevetve

A teljes futás és a `--teljes` teszt nehéz: a gépsoron át indítsd (`python3 eszkozok/gepsor.py futtat --leiras … -- …`).
**Adat-, mérő- vagy táblaváltozás után az elszámolást újra kell futtatni**, különben a tárolt sorok elavulnak.

## Jelölt fájlok (gépi szabály)

A git által követett fájlok az `adat/`, `naplok/`, `f172/` alatt (a `naplok/ELSZAMOLAS_meres/` kivételével), ha

- a **neve** illeszkedik: `kulso_`, `itelet`, `ítélet`, `iteletek`, `dontes`, `döntés`, `kihagyott`, `maradek`, `maradék`,
  illetve a `naplok/TANU_meres/`, `KOZVETETT_TANU_meres/`, `THAYER_DONTESEK/` mappák minden fájlja;
- vagy TSV-nél a **fejlécben** ítéletoszlop áll (`itelet`, `verdikt`, `dontes`, `besorolas`, `helyes`, `*_itelet`, `itelet_*`);
- vagy Markdown-táblájának fejlécében `ítélet` / `verdikt` oszlop áll, legalább egy adatsorral.

A névszabály a fájl teljes útjára illeszkedik (a `KULSO_…` mappák tartalma is jelölt).

## Besorolás (`tablak.tsv`)

| besorolás | jelentés |
|---|---|
| `elszamolt` | soronkénti ítélettábla; `profil` = oszlop- és ítéletérték-megfeleltetés, `rang` = a láncon belüli sorrend |
| `kizart` | tárgyszerű ok (kérdésfájl, kód, diff, mérés, döntésnapló, motívum-jelölt stb.) |
| `szulo` | összefoglaló vagy részhalmaz; a sorok a `szulo` táblában. `#oszlopok` esetén a teszt ellenőrzi a részhalmazt |
| `nem_gepi` | van soronkénti ítélete, de nem parszolható; becsült sorszám és ok, a jelentés elején |

Új jelölt fájl a jegyzék nélkül bukás.

## Megfeleltetés (`profilok.tsv`)

Oszlopok: `itelet` (kifejezés), `terkep` (érték => fajta, `||` elválasztva), `szotar`, `strong`, `ma`, `helyes`, `kulcs`,
`meres`, `retegek`, `befagy`, `join`, `md_oszlopok`. Kifejezések: `oszlop`, `oszlop~regex`, `a | b`, `a & b`, `oszlop?`,
`=állandó`, `@függvény`. Ismeretlen ítéletérték **maradék**, a futás bukik.

## Osztályozás

1. **Felülírás** (láncon és kulcson belül): egy magasabb rangú, döntő (`hiba`, `nem_hiba`, `elvetett_javaslat`) sor
   felülírja az alacsonyabbat (`kimaradt: felulirta`). Ha igazolt hibát (`hiba`) egy későbbi döntő sor cáfol, az
   `ellentmondas`, nem felülírás. A magasabb rangú `ellentmondas` a még nyitott hibát `ellentmondas`-ra teszi.
   Bizonytalan későbbi sor nem ír felül.
2. `hiba` és `nem_igazolt` sorok mérése:
   - `negyreteg`: a KI22.2 mérője (`itelet.ertekel`, alap `c666ad894`, mért a mai fa);
   - `adat:*`: a mérőn kívüli táblák adatállapota (csak az `adat` oszlop; a megjelenítés nincs mérve);
   - `nincs`: nincs (strong, ma, helyes) vagy nincs mérő.
3. `bevitt`: minden értelmezhető réteg J (dokumentumnál az adat J és nincs réteg). `hianyzo`: `nincs_bevive`,
   `reszben` (R és J is: pl. csak javítórétegben), `nem_merheto` (H vagy nincs mérő; vagy csak a nyers angol R, a többi H).
   A H soha nem jó. `nem_igazolt` (valószínű, egy kéz, egytanús) csak akkor `bevitt`, ha a mérés szerint teljesen bent van,
   különben `kimaradt`.

Zárt okkódlista: `nem_hiba`, `eldontetlen`, `nem_igazolt`, `elvetett_javaslat`, `felulirta`, `ellentmondas`,
`befagyasztott`, `mar_kezelt`, `nem_adatjavitas`.

## Kimenet

- `sorok.tsv`: soronként tábla, sorkulcs, ítéletérték, szótár, strong, ma, helyes, osztály, ok, angol, magyar, cikk,
  olvaso, adat, indok. A dokumentum-láncban (`dok`) a `strong` a fájl útja.
- `osszesito.tsv`: táblánként ítélet, bevitt, hiányzó alfajonként, kimaradt okonként, maradék, rétegenkénti J/R/H/-.
- `JELENTES.md`, `helyi.tsv` (csak `--helyi` után).

## Korlátok

- A „-” csak ott áll, ahol a réteg az adatot nem jeleníti meg (LSJ a cikkben, magyar nyelvű javítás az angolban,
  generátor-/próza-lelet az adatrétegekben).
- A mérő a darabszámot a szócikkben nézi, a kiadott lapot nem méri (KI22.2 korlátai).
- A K54 (számláló) ítéletek lap/sor kulcsa a lap változásával elcsúszhat, ezért duplikátum maradhat.
- A K47 / tm7 minták `R`/`H`/`N` jele `rossz`/`helyes`/`nem eldönthető` olvasattal szerepel (a táblákban nincs jelmagyarázat).
