# Elszámolás (KI22.11): ítélet → adat → cikk → olvasó

Minden ítélettábla minden ítéletsora pontosan egy osztályba kerül. Az eszköz adatot nem ír, ítéletet nem bírál felül.

## Parancsok

    python eszkozok/elszamolas/elszamolas.py                  elszámolás, kimenet: naplok/ELSZAMOLAS_meres/
    python eszkozok/elszamolas/elszamolas.py --helyi MAPPA    a helyi, követetlen fájlokkal is (csak név és darab megy a repóba)
    python eszkozok/elszamolas/elszamolas.py --gyujto REF     a BDB-sorok összevetése egy másik ág fáján (gyujto.tsv)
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

1. **Felülírás** (láncon, kulcson és helyen belül: a szakasz és az előfordulás egyezzen, ha mindkét sor megadja): egy magasabb rangú, döntő (`hiba`, `nem_hiba`, `elvetett_javaslat`) sor
   felülírja az alacsonyabbat (`kimaradt: felulirta`). Ha igazolt hibát (`hiba`) egy későbbi döntő sor cáfol, az
   `ellentmondas`, nem felülírás. A magasabb rangú `ellentmondas` a még nyitott hibát `ellentmondas`-ra teszi.
   Bizonytalan későbbi sor nem ír felül.
2. A `hiba`, `nem_igazolt` és `mar_kezelt` sorok mérése:
   - `negyreteg`: a KI22.2 mérője (`itelet.ertekel`, alap `c666ad894`, mért a mai fa);
   - `adat:*`: a mérőn kívüli táblák adatállapota (`adat` oszlop);
   - `nincs`: nincs (strong, ma, helyes) vagy nincs mérő.
   Emellett a javítótáblák (`szotar_hu_javitas`, `bdb_forras_javitas`, `bdb_igehely_javitas`, `thayer_forras_javitas`,
   `sece_javitas`, `lsj_forras_javitas`) ellenőrzése: a sor (`ma` → `helyes`) javítósora megvan-e (`javitoreteg` oszlop).
3. Osztályok:
   - `bevitt`, két alfajjal: üres (minden értelmezhető réteg J) és `adatban_megjelenites_nem_mert` (az adatrétegek J,
     R sehol, a cikk/olvasó H; vagy mérőn kívüli táblánál az adat J). A dokumentum-javítás adata J: teljes `bevitt`.
   - `hianyzo`: `reszben` (R és J is, vagy a javítás javítótáblában bent), `nincs_bevive` (csak R), `nem_merheto`
     (H vagy nincs mérő; vagy csak a nyers angol R, a többi H). A H soha nem jó.
   - `nem_igazolt` / `mar_kezelt` sor csak akkor számít, ha bent van (`bevitt` vagy `reszben`); különben `kimaradt`.
4. **Bevitelre való** = `bevitt` + `hianyzo`. A `kimaradt` sor nem hiányzó sor; ha a javítása mégis bent van, az
   `osszesito.tsv` `kimaradt_de_bent` oszlopa számolja.

Zárt okkódlista: `nem_hiba`, `eldontetlen`, `nem_igazolt`, `elvetett_javaslat`, `felulirta`, `ellentmondas`,
`befagyasztott`, `nem_adatjavitas`.

További `hianyzo` alfajok és szabályok:
- `d62_vak_minta`: a D62 szerint írható sor (profil `irhato` lista, ill. `vak_mintara` érték), amely nincs bent; a
  `sorok.tsv` `feltetel` oszlopa minden D62-sort jelöl.
- `mar_kezelt_nincs_bent`: „már kezelt” ítélet, a mérés szerint nincs bent.
- A javítás előtti értékkel azonos javaslat `nem_hiba` (Károli-lemmánál a `6237b632c^` tábla a mérce).
- A javítósor szakaszszáma (profil `szakasz`) a javítótábla saját számozásában egyezzen (`szotar_hu_javitas`: magyar,
  `bdb_forras_javitas`: nyers szakaszolás); a `jelolt_marad` helyre más előfordulás javítósora nem számít. A
  `jelolt_marad` sor csak akkor zár ki, ha ugyanarra a szakaszra és előfordulásra nincs a záró írásjeltől eltekintve
  azonos alakú `javitva` sor. Ha a futam a szakaszban több előfordulásban nyitott, és nem mindegyikhez van pár, nem
  döntjük el: a nyitott sor érvényes, a jelentés név szerint felsorolja.

## Független próba

A `proba.tsv` a javító commitok diffjéből vett sorokat rögzít (és két kontrollt); a teszt a `035ef16e7` adatállapoton
ellenőrzi, hogy a számláló látja őket. Új felismerési hibánál először ide kerül próbasor, aztán a javítás.

## Hiányzó tábla

A hiányzó, az üres (0 bájt) és a csak fejléces segédtábla hiba, nem nulla sor. Két név szerinti kivétel van:

- **Megszűnt tábla** (`MEGSZUNT_TABLAK`, egy helyen: `eszkozok/folt_kapu.py`): a fájlja hiányozhat, ha minden utódja
  legalább egy adatsorral áll; a futás `JELZÉS` sort ír a stderr-re. Ma egy ilyen van: `adat/bdb_forras_javitas.tsv`.
  A `javitoreteg` ennél nem csendes nulla: a javítás a szótárszövegben áll, a bevitelt az angol és a magyar réteg méri; a
  jelentés „Nem eldöntött javítósor-megfeleltetés” pontja ilyenkor „Tárgytalan, nem mért”.
- **Jogosan csak fejléces tábla** (`elszamolas.py` `CSAK_FEJLECES_LEHET`): ma az `adat/sece_javitas.tsv` (a KI23.2 a
  javításokat az adatba írta). Hiányozni és 0 bájtos lenni ez sem lehet.

## Kihagyott BDB-sor: a régi hely

A kihagyott-lista (`bdb_kihagyott`) „hiba” sora a be nem írás okából jön, nem ítéletből. Ha a régi igehely verse a héber
(Macula) számozásban létezik, és ott a sor Strong-szava áll, a sor `nem_hiba` (`regi_hely_jo`).

## Kimenet

- `sorok.tsv`: soronként tábla, sorkulcs, ítéletérték, szótár, strong, ma, helyes, osztály, ok, angol, magyar, cikk,
  olvaso, adat, javitoreteg, indok. A dokumentum-láncban (`dok`) a `strong` a fájl útja.
- `osszesito.tsv`: táblánként ítélet, bevitt, hiányzó alfajonként, kimaradt okonként, maradék, rétegenkénti J/R/H/-.
- `JELENTES.md`, `proba.tsv`, `helyi.tsv` (csak `--helyi` után), `gyujto.tsv` (csak `--gyujto` után).

## Korlátok

- A „-” csak ott áll, ahol a réteg az adatot nem jeleníti meg (LSJ a cikkben, magyar nyelvű javítás az angolban,
  generátor-/próza-lelet az adatrétegekben).
- A mérő a darabszámot a szócikkben nézi, a kiadott lapot nem méri (KI22.2 korlátai).
- A nyers héber BDB a maqafot rafe-jellel kódolja: a maqafos `ma` alak a nyers rétegben nem található (H).
- Az LXX-címke ítéletek adatellenőrzése a `konkordancia/LXX_OS` (lemma, Strong) párjait nézi (N249).
- A K54 (számláló) ítéletek lap/sor kulcsa a lap változásával elcsúszhat, ezért duplikátum maradhat.
- A K47 / tm7 minták `R`/`H`/`N` jele `rossz`/`helyes`/`nem eldönthető` olvasattal szerepel (a táblákban nincs jelmagyarázat).
