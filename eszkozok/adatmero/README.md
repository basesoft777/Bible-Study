# Közös adatmérő (F241 KI22.1)

Minden szótári forrást egyszer olvas, és a meglévő számlálók szabályait (`folt_szamlalo.py`, `hibaok_szamlalo.py`,
`d23_szamlalok.py`, `ki16_szamlalo/`) alkalmazza, közös jelöltsémával. Szabályt nem ír újra.

## Futtatás

```
python eszkozok/adatmero/adatmero.py                 # teljes mérés, összesítő a kimenetre
python eszkozok/adatmero/adatmero.py --ir            # a táblák írása
python eszkozok/adatmero/adatmero.py --ok A,B        # kilépés: 0 nincs hiba, 1 hiba, 2 rossz hívás, 3 LAP_KELL, TABLA_MERT vagy ismeretlen ok
python eszkozok/adatmero/adatmero.py --itelet <mappa> | --tetelek <mappa>
python eszkozok/adatmero/teszt_adatmero.py
```

Ha `--ok` pontosan egy ismert, `MERT` okot kér, a kimenet utolsó sora `ÉRTÉK: <n>` (a `hiba` száma, `L11-SORREND`-nél a
`heber_sorrend` jelű jelöltek + `hiba`; `L12-BETUCSERE` és `BDB-VERSHIV`-nél `hiba` + a `szabaly_` jelű jelöltek); ezt olvassa a `szamlalo_pontossag.py` és a `folt_kapu.py --futtat`.

Az `L11-SORREND` és az `L12-BETUCSERE` nyitott jelöltjei az `adat/bdb_forras_jelolt.tsv` (SEMA 2.31) `jelolt_marad` sorai: a
KI23.9 előtti javítótábla megszűnt, a javításai a szótárszövegben állnak. A hiányzó, üres, csak fejléces vagy más oszlopú
tábla, és bármely deklarált bemenet (`BEMENETEK`) hiánya az ujjlenyomatnál hiba, nem nulla. Az összetett okú (`a+b`) nyitott
sor nem számít, a megjegyzés darabra megnevezi.

Az `L11-SORREND` sorainak három jele van: `heber_sorrend` (legalább két elem sorrendje kérdéses; ez az `ÉRTÉK`); ha a
forrásalakban kettőnél kevesebb héber szó áll, vagy a javaslat héber betű- és pontozássora a forrásévval azonos (nem
szórendhiba), akkor `geres_helyzet`, ill. ha a sorban sziglum (`ᵐ`, `ᵑ`, `⅏`) áll, `sziglum_helyzet` (a sziglum helye
vakon nem írható). A `geres_helyzet` és a `sziglum_helyzet` sora nyitott jelölt, nem kivétel. Az `ILLESZTES-ELVESZETT` sorai az
`eszkozok/illesztes/leltar.py` `nem_azonositott` találatai (lapgen-bemenet, b19-szűréssel), `hiba` állapottal.

`--gyoker` csak `--itelet` / `--tetelek` mellett él: másik fát a saját `adatmero.py`-jával kell mérni. `--elonezet <mappa>` (vagy `ADATMERO_ELONEZET`): a kész lapok (`lexikon/<ID>_TUDOMANYOS.md`)
mappája a lapot olvasó okokhoz. Lap nélkül az ok `LAP_KELL`: a számok üresek, ez nem 0 és nem siker. Kivétel: `PROZA-TENY`
(a `motivumok/*.md` forráson) és `K-INDOK` (a `jeloltek.tsv` elutasított sorain). `TABLA_MERT`: négy kétoldalú ok
(`szotari_jel`, `S9-USZ-EGYELEMU`, `SECE-HOMONIM-ALSOR`, `SECE-HOMONIM-G1311-H2254`), amelynek lap nélkül csak a táblaoldala
szám.

A jelölt nem hiba, ezért a 0-s kilépés nem jelenti, hogy nincs jelölt: a számuk a kimenetben áll. Az L12, a BDB-VERSHIV és a
THAYER-OCR `hiba` sorai az ismert alakok találatai (nem mind igazolt: az L12-ből a KI22.6-ban álpozitívnak mért H0374 `אושׁ` `nem_hiba`, a THAYER-OCR 2 sorából 1 nem eldönthető); a lista nem teljes hibaszám.

**L12 és BDB-VERSHIV szabály (KI22.16).** A `naplok/TANU_meres/bdb_szabaly_{l12,vershiv}.tsv` (írja:
`eszkozok/tanu/bdb_szabaly.py --ir`) számító sorai `jelolt`, `szabaly_<jel>` jellel, ha a hiba még él az adatban (élő
próba: L12: az alak a strong szakaszaiban vagy azok magyar szövegében áll; VERSHIV: a `bdb_vers_jelentes`-ben a régi vers a
`poz` ±200-as környezetében) és nem esik egybe `hiba` sorral; a nem számító jelek `nyitott_<jel>` jelöltek. Ha egy táblasor
`cella_hash`-e nem egyezik a mai cellával, az ok `ELAVULT`: nincs szám, nincs `ÉRTÉK`, a kilépés 3 (a táblát újra kell
generálni). Ugyanez (fail-closed), ha a tábla hiányzik, üres, nincs `# forras:` / `# sorok:` sora, a sorszám eltér, vagy a
BDB_teljes_unabridged, TAHOT_kivonat, Karoli_versmegfeleltetes, BDB_strong_alias hash-e nem a mai (a `bdb_szakaszok`,
`bdb_szakasz_hu`, `bdb_vers_jelentes` a javítással jogosan változik, az nem számít). A kézi
`bdb_szabaly_nem_hiba.tsv` számító sorai `nem_hiba` állapotúak; a táblában nem található (árva) sora is `ELAVULT`. Az L12
`el`-próbája egész tokent keres, nem részszót. A megjegyzés jelenként kiírja az él / nem él darabszámot.

Ha a kilépés 4, egy fájlt kétszer olvasott vagy a gyorsítótár sorait átírta valaki.

## Kimenet

`naplok/ADATMERO_meres/` (`jeloltek.tsv`: minden ok a Thayer belső jelei nélkül; `osszesito.tsv`; `referencia.tsv`, kézzel
rögzített várt számok) és `naplok/THAYER_BELSO_meres/` (`jeloltek.tsv`, `osszesito.tsv`, `MERHETETLEN.md`).

Jelöltséma: `ok_id, jel, szotar, strong, szakasz, kulcs, alak, hely, allapot, biro, tanu, proveniencia`.
`kulcs` a régi számláló találatszövege (a tabulátor `\t` két jelként); ahol nincs régi számláló, `Strong sz… …` alakú
(az L11/L12 ismétlődő alakja `#2`, `#3` utótagot kap). A régi szövegek között maradhat ismétlődő kulcs.

| allapot | jelentése |
|---|---|
| `hiba` | a régi számláló hibaszáma, ill. ismert, megerősített hibás alak |
| `jelolt` | jelölt, nem hibaszám |
| `nyitott` | név szerint nyitott tétel |
| `nem_hiba` | ítélettábla vagy feloldó tábla lezárta |
| `besorolt` | szabály sorolta be (F241 KI23.14, `THAYER-OCR`): a sor megmarad, a `tanu` a szabály nevével; a `jelolt` + `besorolt` a jelzések száma. Mért pontosság: `naplok/THAYER_BELSO_meres/SZABALY_naplo.md` |
| `kivetel` | `adat/hibaok_kivetel.tsv` |

Az összesítőben a `hibaok_szamlalo` jelöltlista nélküli okai `reszletezve=nem` (csak szám). A `pontcim` sorai mind
jelöltek, a hibaszám az ítélettáblából jön.

## Ítélet- és tételtábla

- `--itelet`: `kulcs, ok_id, forras_fajl, forras_alak, itelet, javaslat, tanu_fajl, tanu_hely, tanu_szoveg,
  megnezett_tanuk, kez, modell, proveniencia` (`itelet`: `hiba|nem_hiba|nyitott`). A `tanu_hely`: `sor:<n>`, `a|b`
  (mindkét mező a sorban), vagy egy mező pontos értéke. A tanú csak a `TANU_FAJLOK` szerkesztett adata lehet. „Beírható”: két
  különböző `kez`, azonos `ok_id`, `kulcs`, `hiba` ítélet és javaslat.
- `--tetelek`: `tetel, cikk, strong, fajta, allapot, fajl, kulcs, bizonyitek, proveniencia` (`fajta`:
  `adat|generator|proza`; `allapot`: `kesz|nyitott`; `strong`: `H1234` vagy `-`). A `bizonyitek` a `fajl` azon sorában áll,
  amelyikben a `kulcs`.

## Mérhetetlen fajta

`THAYER-HELYTELEN-SZO-JELOLETLEN`: értelmes angol szó rossz helyen (elcsúszott vagy felcserélt szó) a Thayer szövegében.
Egyik jel sem látja; leírása és a G2671 példa: `naplok/THAYER_BELSO_meres/MERHETETLEN.md`.
