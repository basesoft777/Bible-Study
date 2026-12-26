# Futólap: a hét beírás (F241-KI23.26, 3. lépés; D114–D116)

Egyetlen író, a VPS-en, a `claude/f241-foproba` ágon. A menetet a `foproba.py` viszi; ez a lap azt mondja meg, mit kell kiadni, mit kell látni, és mikor kell megállni.

PROBA_ALLAPOT

## 1. Mielőtt elindul
| Feltétel | Hol |
|---|---|
| a foltsor-ág (`claude/f241-foproba-elokeszites`) kész, egy ellenőr átnézte; a fejét a `bemenetek.tsv`, minden commitját a `kodcommitok.tsv` sorolja | `foproba.py fejek`: „besorolatlan 0” |
| a kilenc örökölt minőségőr-pár jóváhagyva | `elfogadas.tsv`, `jovahagyta` (`MINOSEGOR.md` 2.) |
| a dátum rögzítve: **2026-12-27** | `beallitas.tsv`, `ts`; ez az egyetlen hely, a menet közben nem írható át |
| a 133. sor (ISTENTISZT-001, 1Móz 41:52 feltétele) eldöntve, vagy a `pr1355` értéke marad `12/3/5` | `beallitas.tsv`; a szerkesztőnél |
| a zárt sorok hash-számolója megvan | `beallitas.tsv`, `zart_hash`: a hívási pont |
| szabad hely legalább 7 GB; Sefaria-archívum a helyén | a `bemenet` fázis méri |

## 2. Az ág és a munkafa
```
cd ~/Bible-Study && git fetch origin
git worktree add -b claude/f241-foproba ~/wt-f241-foproba origin/claude/f241-foproba-futolap
cd ~/wt-f241-foproba
export PATH=~/Bible-Study/.venv/bin:$PATH PARDES_TANU_BDB=~/tanu_archivum/pardes_tanu/bdb/api
M=~/.pardes/f241_foproba_munka
python naplok/BEOLVASZTAS/foproba/foproba.py fejek --munka $M
```
Az ág a futólap-ág fejéről nyílik (`99f624faf` + ez a mappa), nem a foltsor-ágról: a kódot lépésenként, cherry-pickkel veszi át. Így minden lépésnek saját kód-, adat- és tábla-commitja van, és hibánál csak az adott lépés vész el.

## 3. Egy lépés, mindig ugyanígy
```
python eszkozok/gepsor.py futtat --fej-kotes-nelkul --leiras "F241 foproba: <L>" -- \
  python naplok/BEOLVASZTAS/foproba/foproba.py lepes <L> --munka $M
```
`<L>` sorrendben: `elo`, `a`, `b`, `c`, `jel`, `adatok`, `jeloles`, `proza`. Megszakítás vagy javítás után **ugyanaz a hívás** az első be nem fejezett fázistól folytatja.

| Fázis | Mit csinál | Mikor áll meg |
|---|---|---|
| `bemenet` | a fa tiszta; a fej az utoljára rögzített; az előző lépés sha256-jegyzéke egyezik; a listák bájtra a rögzített fejekéi | bármely eltérés |
| `iras` | kód-commit(ok); beírás (egyetlen elutasított sornál sem ír semmit); várt csereszám, **0 elutasított**; adat-és-napló commit; adatfoltok, újragenerált táblák, tábla-commit | elutasított sor, más szám, nem illő folt, nem várt fájl |
| `meres` | naplónként külön folyamat, legfeljebb négy egyszerre: utómérés két módban, visszajátszás; láncanként a négy szám; olvasói összevetés; a szál saját ellenőrzői | bármi, ami nem a várt (`meresek.tsv`) |
| `minta` | vak minta láncanként, commit | meglévő, régi minta |
| `minoseg` | ítélet nélkül **10-es kóddal kilép**; ítélet után `rogzit` a jóváhagyott párokkal, új alap | „hiba” ítélet; meg nem nevezett bukás |
| `zaras` | `jegyzek/<L>.tsv` (sha256), commit, push | – |

- **Ítélet:** a 10-es kilépés után egy friss Opus tölti ki a `naplok/MINOSEG_meres/vak_<lánc>.tsv` fájlokat (`itelet`, `itelo`, `megjegyzes`). Nem lehet az író. A gépsor addig szabad.
- **Jogos mérési eltérés:** egy sor az `elteres_elfogadva.tsv`-be, a kiírt eredménnyel szó szerint, a kapitány nevével és napjával; commit; ugyanaz a hívás újra. A jóváhagyó táblák és a szkript módosítása az egyetlen kézi commit, amelyet a szkript két fázis közt elfogad.
- **Félbemaradt fázis:** `foproba.py vissza --munka $M`: a fa a fázis indulásáig megy vissza, a megállt állapot a `refs/foproba/megallt_*` alatt megmarad.
- **Bukásnál** a következő lépés nem indítható. Kódhiba: vissza, egy javítás, újrafutás; második megállásnál a szerkesztő dönt. Hibás listasor: név szerint kimarad; hash-t átírni tilos.

## 4. A lépések
LEPES_TABLA

### Ami az egyes lépésekben más
- **`elo`:** a minőségőr örökölt alapja, majd a szálak naplómappái és egy második alap, elfogadás nélkül (`MINOSEGOR.md` 3.). Adatot nem ír.
- **`a`:** a beírás az A-szál saját vezérszkriptje, `--foltok-fent` kapcsolóval.
- **`b`:** a 01–18. folt adatrésze a beírás után. A `hu_illeszt.py` itt nem fut: a `forditasok.tsv`-t a C is írja, ott fut először.
- **`c`:** a tiltólista levétele a beírás előtt. A magyar javítósorok foltja a B után `git apply`-jal nem megy fel (a B kivette a környezetét); a szkript ilyenkor teljes sorok szerint illeszti (`sorfolt.py`), és kiírja.
- **`jel`:** hat al-lépés, külön commitokkal: átváltás; címketábla; a H6307 visszavonása; majd a négy lista, mindegyik után újragenerált táblák. Az átváltás nem írhat szöveget; a 233 sorát az `atvaltas_ellenoriz.py` a tételes listához méri. Lista nem készül.
- **`adatok`:** előbb a szótári lista (47), aztán a kizárások. Az `ellenoriz.py`-nak a beírás előtt kell futnia; utána szükségszerűen hibát ad.
- **`jeloles`:** a 11 zárt sor hash-ének újraszámolása (**hívási pont**), a jelölés, a `regi_hash.py`, és annak mérése, hogy csak a megengedett oszlopok változtak. **Itt fut a teljes utómérés**, mind a 13 naplón, párhuzamosan.
- **`proza`:** a 18 mondat beírása után a szkript megáll, és kiírja az újraolvasandó állításokat (a 3. ellenőr szerint 43). Az ítélő az adattal összeveti őket; az igazak azonosítója a `proza_elfogad.txt`-be kerül. Hamis állításnál megállás. Ugyanaz a hívás ezután írja meg az `adat/proza_forras.tsv`-t.

## 5. Fájlok
| Fájl | Mi |
|---|---|
| `foproba.py` | a vezérszkript; `allapot`, `fejek`, `lepes`, `vissza`, `olvaso` |
| `beallitas.tsv`, `bemenetek.tsv`, `listak.tsv` | a dátum és a hívási pont; a rögzített fejek; a listák, amelyeket bájtra összevet |
| `kodcommitok.tsv`, `adatfoltok.tsv` | a foltsor-ág commitjai lépésre osztva; a foltok adatrésze |
| `lancok.tsv`, `meresek.tsv` | az utómérendő naplók, a mintát kérő láncok; a négy szám és az összevetések, várt eredménnyel |
| `elfogadas.tsv`, `elteres_elfogadva.tsv` | a kapitány jóváhagyásai |
| `beir_karoli_halo.py`, `beir_proza.py` | a két beíró, amely eddig hiányzott; mindkettő próba módban is fut |
| `sorfolt.py`, `kieg_ir.py`, `negy.py`, `atvaltas_ellenoriz.py`, `jeloles_ellenoriz.py`, `nevsor.py` | segédek |
| `jegyzek/`, `eredmeny/` | a menet írja |

## 6. Nyitott
NYITOTT_PONTOK

*Proveniencia: scope=a hét beírás | forras=a szálak rögzített fejeinek futtatási leírásai; az eldobható klón naplói | ts=2026-12-26*
