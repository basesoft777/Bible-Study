# Közös adatmérő (F241 KI22.1)

Minden szótári forrást egyszer olvas, és a meglévő számlálók szabályait (`folt_szamlalo.py`, `hibaok_szamlalo.py`,
`d23_szamlalok.py`, `ki16_szamlalo/`) alkalmazza, közös jelöltsémával. Szabályt nem ír újra.

## Futtatás

```
python eszkozok/adatmero/adatmero.py                 # teljes mérés, összesítő a kimenetre
python eszkozok/adatmero/adatmero.py --ir            # a táblák írása
python eszkozok/adatmero/adatmero.py --ok A,B        # kilépés: 0 nincs hiba, 1 hiba, 3 LAP_KELL vagy ismeretlen ok
python eszkozok/adatmero/adatmero.py --itelet <mappa> | --tetelek <mappa>
python eszkozok/adatmero/teszt_adatmero.py
```

`--gyoker` az adat gyökere; `--elonezet <mappa>` (vagy `ADATMERO_ELONEZET`): a kész lapok (`lexikon/<ID>_TUDOMANYOS.md`)
mappája a lapot olvasó okokhoz. Lap nélkül az ok `LAP_KELL`: a számok üresek, ez nem 0 és nem siker. Kivétel: `PROZA-TENY`
(a `motivumok/*.md` forráson) és `K-INDOK` (a `jeloltek.tsv` elutasított sorain).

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
| `kivetel` | `adat/hibaok_kivetel.tsv` |

Az összesítőben a `hibaok_szamlalo` jelöltlista nélküli okai `reszletezve=nem` (csak szám). A `pontcim` sorai mind
jelöltek, a hibaszám az ítélettáblából jön.

## Ítélet- és tételtábla

- `--itelet`: `kulcs, ok_id, forras_fajl, forras_alak, itelet, javaslat, tanu_fajl, tanu_hely, tanu_szoveg,
  megnezett_tanuk, kez, modell, proveniencia` (`itelet`: `hiba|nem_hiba|nyitott`). A `tanu_hely`: `sor:<n>`, `a|b`
  (mindkét mező a sorban), vagy egy mező pontos értéke.
- `--tetelek`: `tetel, cikk, strong, fajta, allapot, fajl, kulcs, bizonyitek, proveniencia` (`fajta`:
  `adat|generator|proza`; `allapot`: `kesz|nyitott`).

## Mérhetetlen fajta

`THAYER-HELYTELEN-SZO-JELOLETLEN`: értelmes angol szó rossz helyen (elcsúszott vagy felcserélt szó) a Thayer szövegében.
Egyik jel sem látja; leírása és a G2671 példa: `naplok/THAYER_BELSO_meres/MERHETETLEN.md`.
