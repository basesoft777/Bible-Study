# Futólap: a hét beírás (F241-KI23.26, 3. lépés; D114–D116)

Egyetlen író, a VPS-en, a `claude/f241-foproba` ágon. A menetet a `foproba.py` viszi; ez a lap azt mondja meg, mit kell kiadni, mit kell látni, és mikor kell megállni.

PROBA_ALLAPOT

## 1. Mielőtt elindul
| Feltétel | Hol |
|---|---|
| a foltsor-ág (`claude/f241-foproba-elokeszites`) kész, egy ellenőr átnézte; a fejét a `bemenetek.tsv`, minden commitját a `kodcommitok.tsv` sorolja | `foproba.py fejek`: „besorolatlan 0” |
| a kilenc örökölt minőségőr-pár jóváhagyva | `elfogadas.tsv`, `jovahagyta` (`MINOSEGOR.md` 2.) |
| a dátum rögzítve: **2026-12-27** | `beallitas.tsv`, `ts`; ez az egyetlen hely, a menet közben nem írható át |
| a zárt sorok hash-számolója (`olvasott_frissit.py`) és a H7235 foltja a foltsor-ágról átvéve | `beallitas.tsv`: `zart_hash` (a hívási pont), `h7235` (jóváhagyva) |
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
| Lépés | Bemenet (rögzített fej) | Beírás | Várt csereszám (elutasított: 0) | Utómérés, visszajátszás | Négy szám, a várt eredmény | Olvasói összevetés |
|---|---|---|---|---|---|---|
| `elo` | gyűjtőág `99f624faf`; foltsor-ág | adat nincs; két minőségőr-alap | – | – | – | – |
| `a` | `cb1f5a418`, hat lista | `tobbi/proba_beiras.py --foltok-fent --ir` | LSJ 249, kiürítés 641, LXX 89, híd 2, kereszthivatkozás 13 732, versmegfeleltetés 436 törölt sor | 5 napló; a két sorműveleté `teszt_sornaplo.py` | 249/249; 641/641; 89/89; 2/2; 13 732/13 732 | romlott hely 0 |
| `b` | `b72d64789`, 3414 sor | jegyzéksor; `beolvaszt.py --lanc thayer`; 11 adatfolt | 3414 csere, 2532 cella | `thayer` | 517/656; 3316/3316; 3238/3285; 3275/3414 | romlott hely 0 |
| `c` | `381f9bd0e`, 10 057 sor | tiltólista; `--lanc bdb_igehely`; `hu_illeszt.py`; javítósorok; `bdb_vers_jelentes.py` | 10 057 csere, 7810 cella | `bdb_igehely`, `bdb_pr` | 6052/6067; 6053/6067; 1050/1057; 8674/8854 | saját: 0; beépített: 50 ismert jelzés, új 0 |
| `jel` | `142d2655b`, négy lista | átváltás; címketábla; H6307; `ki23_7`, `ki23_7h`, `ki23_7j`, `ki23_7k`; `regi_hash.py` | 233 táblasor; 4 + 2 + 17 424 + 293 csere | 6 napló | 2/2 mind; 1/1 és 0/1; 8149/8190, 9178/9234, 12 668/13 345; 174/174, 119/119, 131/133 | JEL_OLV |
| `adatok` | `b282db156` | `--lanc ki16_7`; `beir_karoli_halo.py`; `beir_1355.py` | 47 csere, 22 cella; Károli-háló 89 + 54 − 5 sor; #1355: 28 csere, 3 új sor | `ki16_7` és a közös cellát író naplók | ADAT_NEGY | ADAT_OLV |
| `jeloles` | `7b2d6000a` | `olvasott_frissit.py`; `folytatas_jelolt.py ujraszamol`; H7235-folt; `regi_hash.py` | 710 jel; K1, K2, határkapu, öt szakasz rendben | **mind a 13 napló** | – | JELOLES_OLV |
| `proza` | `f8d33a9df` | `beir_proza.py`; újraolvasás; `zaras.py --ir` | 18 mondat, 15 forrássor, 3 bekezdés, 3 névtáblasor | – | – | `teszt_resek.py` |

**Mért idők** (VPS, eldobható klón, más futások mellett; másodperc):

| Lépés | Beírás | Mérés | Minta | Rögzítés | Vak minta, sor |
|---|---|---|---|---|---|
IDO_TABLA

### Ami az egyes lépésekben más
- **`elo`:** a minőségőr örökölt alapja, majd a szálak naplómappái és egy második alap, elfogadás nélkül (`MINOSEGOR.md` 3.). Adatot nem ír.
- **`a`:** a beírás az A-szál saját vezérszkriptje, `--foltok-fent` kapcsolóval.
- **`b`:** a 01–18. folt adatrésze a beírás után. A `hu_illeszt.py` itt nem fut: a `forditasok.tsv`-t a C is írja, ott fut először.
- **`c`:** a tiltólista levétele a beírás előtt. A magyar javítósorok foltja a B után `git apply`-jal nem megy fel (a B kivette a környezetét); a szkript ilyenkor teljes sorok szerint illeszti (`sorfolt.py`), és kiírja.
- **`jel`:** hat al-lépés, külön commitokkal: átváltás; címketábla; a H6307 visszavonása; majd a négy lista, mindegyik után újragenerált táblák; a jellista után a rafe-lista (`vart_levezet.py`) és a várt értékek tesztfoltja. Az átváltás nem írhat szöveget; a 233 sorát az `atvaltas_ellenoriz.py` a tételes listához méri. Lista nem készül.
- **`adatok`:** előbb a szótári lista (47), aztán a kizárások. Az `ellenoriz.py`-nak a beírás előtt kell futnia; utána szükségszerűen hibát ad.
- **`jeloles`:** a 11 zárt sor hash-ének újraszámolása (**hívási pont**), a jelölés, a `regi_hash.py`, és annak mérése, hogy csak a megengedett oszlopok változtak. **Itt fut a teljes utómérés**, mind a 13 naplón, párhuzamosan.
- **`proza`:** a 18 mondat beírása után a szkript megáll, és kiírja az újraolvasandó állításokat (a próbán 49; a 3. ellenőr a jelölés nélkül 43-at mért). Az ítélő az adattal összeveti őket; az igazak azonosítója a `proza_elfogad.txt`-be kerül. Hamis állításnál megállás. Ugyanaz a hívás ezután írja meg az `adat/proza_forras.tsv`-t.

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
1. **A foltsor-ág még mozog.** A `bemenetek.tsv` a `8477a4d84`-et rögzíti (a VPS-munkafán áll; a távoli ágon ennél régebbi, `87adcb3b0` van). Minden új commitja után a `kodcommitok.tsv` és a `foltsor` sora igazítandó; a `fejek` mód név szerint kéri. A `lap_hibaszam.py` és a séma változása (F6, D112) az `elo` lépésbe van sorolva. Ha nyolcadik beírás is lesz, a vezérszkriptben új lépés kell, a `jeloles` elé, ha szótári szöveget ír.
2. **Hiányzó tesztfolt a prózához.** A 18 mondat után a `teszt_resek.py` `test_a_kezi_forrassor_helyen_olvasoi_forrassor` esete bukik, mert a forrássorok változnak; a foltsor-ágon nincs rá folt. Az adatból mért új értékek: Miért fontos `(B03, B07, B55, B08)`; Értelmezés `(B08, B07, naplok/F123_teljesseg_HAMART-001_blokkok.tsv)`, `(B08)`; Módszertan négy sor: `(B08, B09, B07, B55, B19, B21, naplok/F123_teljesseg_HAMART-001.tsv, B03, naplok/F123_teljesseg_HAMART-001_blokkok.tsv, B04)`, `(B04)`, `(B09)`, `(B08, B07)`; a két naplófájl nem jegyzékbeli, ezért a `jegyzekbeli` állítás is szűkítendő. A `proza` lépés mérése enélkül megáll.
3. **Független ellenőr** erre a mappára nem futott. A két új beíró (`beir_karoli_halo.py`, `beir_proza.py`) és a `sorfolt.py` ad új írási utat; ezeket kell nézni.
4. **A végleges alak egyben nem futott végig.** Minden lépés írási fázisa lefutott eldobható klónon, de menet közben a szkript négy ponton javult (l. fent); a végleges adat-okok-lista (`b282db156`) és a jelölés H7235-foltja csak külön próbálva.

*Proveniencia: scope=a hét beírás | forras=a szálak rögzített fejeinek futtatási leírásai; az eldobható klón naplói | ts=2026-12-26*
