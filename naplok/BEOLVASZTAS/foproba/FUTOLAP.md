# Futólap: a nyolc beírás (F241-KI23.26, 3. lépés; D114–D116)

Egyetlen író, a VPS-en, a `claude/f241-foproba` ágon. A menetet a `foproba.py` viszi; ez a lap azt mondja meg, mit kell kiadni, mit kell látni, és mikor kell megállni.

PROBA_ALLAPOT

## 1. Mielőtt elindul
| Feltétel | Hol |
|---|---|
| a foltsor-ág (`claude/f241-foproba-elokeszites`) kész, egy ellenőr átnézte; a fejét a `bemenetek.tsv`, minden commitját a `kodcommitok.tsv` sorolja | `foproba.py fejek`: „besorolatlan 0” |
| a nyolcadik lista kész, és egyetlen `ISMERT_…` helyőrző sem maradt | a 6. pont listája szerint; az éles menet az első fázisban név szerint megáll |
| az `elo` kilenc örökölt minőségőr-párja jóváhagyva | kész (kapitány, 2026-12-27): `elfogadas.tsv`, `jovahagyta` |
| az `a`, `b`, `c`, `jel` lépés hat saját párja jóváhagyva | nyitva: a kapitány a teljes száraz menet után; a nyolcadik beírás előttiek, ezért az értéküket az nem írja át, de a menetnek újra ezt kell mérnie |
| az `adatok`, az `ismert`, a `jeloles` és a `proza` párja | **ma nincs soruk, mert e négy lépésen a minőségőr még nem futott** (nem azért, mert nincs mit elfogadni). Ha a `rogzit` a száraz menetben meg nem nevezett bukást ír ki, a kiírt pár új sor, indokkal, a kapitány elé |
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
`<L>` sorrendben: `elo`, `a`, `b`, `c`, `jel`, `adatok`, `ismert`, `jeloles`, `proza`. Megszakítás vagy javítás után **ugyanaz a hívás** az első be nem fejezett fázistól folytatja.

| Fázis | Mit csinál | Mikor áll meg |
|---|---|---|
| `bemenet` | a fa tiszta; a fej az utoljára rögzített; az előző lépés sha256-jegyzéke egyezik; a listák bájtra a rögzített fejekéi, és a sorszámuk a várt (`listak.tsv`, `sorok`); nincs kitöltetlen helyőrző | bármely eltérés |
| `iras` | kód-commit(ok); beírás (egyetlen elutasított sornál sem ír semmit); várt csereszám (`vart.tsv`), **0 elutasított**; a kézi listák beírói előbb próbában, írás után visszaolvasva; adat-és-napló commit; adatfoltok, újragenerált táblák, tábla-commit | elutasított sor, más szám, nem illő folt, nem várt fájl |
| `meres` | naplónként külön folyamat, legfeljebb négy egyszerre: utómérés két módban, visszajátszás; láncanként a négy szám; olvasói összevetés; a szál saját ellenőrzői | bármi, ami nem a várt (`meresek.tsv`) |
| `minta` | vak minta láncanként, commit | meglévő, régi minta (a `javit` utáni kör az elavultat maga cseréli) |
| `minoseg` | ítélet nélkül **10-es kóddal kilép**; ítélet után `rogzit` a jóváhagyott párokkal, új alap | „hiba” ítélet; meg nem nevezett bukás |
| `zaras` | `jegyzek/<L>.tsv` (sha256), commit, push | – |

- **Ítélet:** a 10-es kilépés után egy friss Opus tölti ki a `naplok/MINOSEG_meres/vak_<lánc>.tsv` fájlokat. `itelet`: `jo` vagy `hiba`; `itelo`: szó szerint **`fuggetlen-ellenor (vak ítélő; claude-opus-5-6)`**; `megjegyzes`. Az ítélő más session, mint az író. A puszta `claude-opus-5-6` nem jó: a minta `iro` mezője ugyanez, és a minőségőr az azonos nevet az író saját ítéletének veszi (M4); a szkript ezt a `minoseg` fázis elején jelzi. A gépsor addig szabad.
- **Jogos mérési eltérés:** egy sor az `elteres_elfogadva.tsv`-be, a kiírt eredménnyel szó szerint, a kapitány nevével és napjával; commit; ugyanaz a hívás újra. Két fázis közt a szkript csak e mappa kézi fájljainak commitját és a megítélt mintákat fogadja el; minden mást a `javit` visz.
- **„hiba” ítélet, hibás sor vagy kódhiba két fázis közt:** egy sor a `javitasok.tsv`-be, commit, majd a gépsoron át `foproba.py javit <L> --munka $M`, végül ugyanaz a `lepes <L>` hívás.
  - `sor`: egyetlen naplózott csere visszavonása. Kell a lánc és az `azon`, a naplósor `tabla` és `kulcs` mezője szó szerint, minden fájl, amely változni fog, az indok, a jóváhagyó neve és napja. A szkript a `beolvaszt.py visszavon` paranccsal ír, újragenerálja a táblából készülőket, és **megáll, ha nem pontosan a megnevezett fájlok változtak**. Utána a mérés és a minta újra fut; csak az elavult minta készül újra, az érvényes megmarad az ítéletével.
  - `kod`: egyetlen commit az `eszkozok/` alatt (cherry-pick), ugyanígy tételes fájllistával; a lapgen-térkép is megnevezendő, ha változik. Csak a mérés fut újra. Ha a kód generált táblát változtatna, nem ez az út, hanem `vissza`, és a javítás a `kodcommitok.tsv`-be.
  - Tételenként egy commit, az üzenetében az azonosító és a jóváhagyó. Visszavonás után a négy szám és a lenyomat eltér a várttól: az az `elteres_elfogadva.tsv` sora.
  - **Nincs soronkénti visszavonása** a két sorművelet-láncnak (`lxx_hid`, `karoli_kh`) és a napló nélkülieknek (`versmegf_javitas`, `atvaltas`, `jeloles`): ott a `javit` megáll, és a kapitány dönt. A jelölés 28 zárt sorának egyikén a visszavonást az `olvasott_frissit.py` nem fogadja el.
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
| `ismert` | `ISMERT_FEJ` | `--lanc ismert_szotar`; `ismert/beir_ismert.py --lepes ismert_szotar` | ISMERT_SZOTARI_CSERE; ISMERT_ZAROSOR | `ismert_szotar` és a közös cellát író naplók | ISMERT_NEGY | új 0 |
| `jeloles` | `7b2d6000a` | `olvasott_frissit.py`; `folytatas_jelolt.py ujraszamol`; H7235-folt; a séma mondata; `regi_hash.py` | 710 jel; K1, K2, határkapu, öt szakasz rendben | **minden napló** (13 és az `ismert_szotar`) | – | JELOLES_OLV |
| `proza` | `f8d33a9df` | `beir_proza.py`; a `teszt_resek.py` foltja; `ismert/beir_ismert.py --lepes ismert_lap` és két foltja (kód, teszt); újraolvasás; `zaras.py --ir` | 18 mondat, 15 forrássor, 3 bekezdés, 3 névtáblasor; ISMERT_LAP_ZAROSOR | – | – | `teszt_resek.py` |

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
- **`ismert`:** a szerkesztő által jóváhagyott ismert javítások (a nyolcadik beírás), a saját águk listájából és beírójával (`ismert/beir_ismert.py`), **két félben**:
  - **szótári fél, itt, a jelölés előtt:** a `csere/ismert_szotar.tsv` a közös beolvasztóval, tanúkapuval (`ismert_szotar` lánc), és a `lap_csere.tsv` `ismert_szotar` sorai (címketábla), amelyek kiegészítő naplót kapnak. **A TBESG-sor (I25, G1093, `adat/forditasok.tsv`) így nem írható:** a láncok visszajátszása a táblát pontosan alap + naplónak várja, a nyers sorcsere után mindegyik elbukik (mérve); a szkript az írás előtt megáll. L. 6/2.
  - **lap-fél, a `proza` lépésben:** a `lap_csere.tsv` `ismert_lap` sorai (motívum-, előfordulás-, jelölt-, ok-, sablontábla, kézi próza).
  - **A kézi próza és a 18 mondat:** a két lista egy mondatban ér össze (HM103, a november 12-i számok), ezért kötött a sorrend: a lap-fél régi oldala a 18 mondat beírása utáni állapot. Előtte futtatva megállna; ha a `proza` listája változik, a `lap_csere.tsv` is újra készül. A `zaras.py` csak ítélettel rendelkező mondatot enged át: az Ézs 24:5-6 új mondatainak és a HM103 új alakjának a KI16.8 két táblájába is be kell kerülnie, még a zárás előtt; a lista ezt hozza. Mérve a készülő listával, kis fán (a Károli-háló, a #1355 és a 18 mondat után): hiba 0, ítélet nélküli mondat 0.
  - **A `jeloles` zárt sorai:** a hash csak az angol szakaszszövegre szól, a kézi próza, a motívum- és a címketábla nem érinti. A szótári csere akkor, ha a 28 olvasott sor egyikét írja: ott a lépés név szerint megáll, mert az `olvasott_frissit.py` az `ismert_szotar` láncot nem ismeri, és új olvasás kell. A 2026-12-27-én álló lista három angol szakaszt ír (H2403/19, H7121/14, H8034/9), egyik sem zárt sor (a H2403 zárt sora a 13.); a kész listát a gép méri.
  - A BDB-szakaszok szövegének írása a 710 jelet is változtathatja: a száraz menetben mérendő.
- **`jeloles`:** a 11 zárt sor hash-ének újraszámolása (**hívási pont**), a jelölés, a `regi_hash.py`, és annak mérése, hogy csak a megengedett oszlopok változtak. A séma mondata („az oszlop hiányzik”) is itt javul, hogy a lapgenerálás után ne kelljen fájlt írni. **Itt fut a teljes utómérés**, minden naplón, párhuzamosan.
- **`proza`:** az írás is tiszta fán indul, és csak a várt fájlok kerülnek a commitba. A 18 mondat beírása után a szkript megáll, és kiírja az újraolvasandó állításokat (a próbán 49; a 3. ellenőr a jelölés nélkül 43-at mért; a nyolcadik beírás után több lehet, mert a motívumtábla sorára is hivatkoznak). Az ítélő az adattal összeveti őket; az igazak azonosítója a `proza_elfogad.txt`-be kerül (commitolni nem kell). A lap-fél egy mért táblát is ír (`kapcsolatok.tsv`), ezért itt is van vak minta (1 sor) és rögzítés. Hamis állításnál megállás. Ugyanaz a hívás ezután írja meg az `adat/proza_forras.tsv`-t.

## 5. Fájlok
| Fájl | Mi |
|---|---|
| `foproba.py` | a vezérszkript; `allapot`, `fejek`, `lepes`, `javit`, `vissza`, `olvaso` |
| `beallitas.tsv`, `bemenetek.tsv`, `listak.tsv` | a dátum és a hívási pont; a rögzített fejek; a listák, amelyeket bájtra összevet, a várt sorszámukkal |
| `vart.tsv` | a beírások várt számai és záró sorai, egy helyen, a fejjel, amelyből jönnek; a kódban nincs beégetett szám |
| `javitasok.tsv` | a két fázis közti javítások, tételenként, jóváhagyva (`javit`) |
| `kodcommitok.tsv`, `adatfoltok.tsv` | a foltsor-ág commitjai lépésre osztva; a foltok adatrésze; `utofolt/`: a két folt, amely a foltsor-ágon nincs (séma-mondat, `teszt_resek.py`) |
| `lancok.tsv`, `meresek.tsv` | az utómérendő naplók, a mintát kérő láncok; a négy szám és az összevetések, várt eredménnyel |
| `elfogadas.tsv`, `elteres_elfogadva.tsv` | a kapitány jóváhagyásai |
| `beir_karoli_halo.py`, `beir_proza.py` | két kézi lista beírója; mindkettő próba módban is fut. A nyolcadiké a saját mappájában áll |
| `teszt_beirok.py` | a védelmek bukó próbái eldobható kis repón |
| `karoli_halo_regi.tsv` | a Károli-háló 94 régi sorának teljes sor szerinti lenyomata a `99f624faf` tábláján; ha a lista régi sorai változnak, `beir_karoli_halo.py --regi 99f624faf` írja újra |
| `lista_meret.py`, `sorfolt.py`, `kieg_ir.py`, `negy.py`, `atvaltas_ellenoriz.py`, `jeloles_ellenoriz.py`, `nevsor.py` | segédek |
| `jegyzek/`, `eredmeny/` | a menet írja |

## 6. Nyitott
1. **A foltsor-ág még mozog.** A `bemenetek.tsv` a `8477a4d84`-et rögzíti (a VPS-munkafán áll; a távoli ágon ennél régebbi, `87adcb3b0` van). Minden új commitja után a `kodcommitok.tsv` és a `foltsor` sora igazítandó; a `fejek` mód név szerint kéri. A `lap_hibaszam.py` és a séma változása (F6, D112) az `elo` lépésbe van sorolva. A `8477a4d84` azóta az ágon nincs meg, a VPS-munkafán `f0c8c0786` áll: a két tábla `foltsor` sorai az összeillesztéskor igazítandók.
2. **A nyolcadik lista készül** (`claude/f241-foproba-ismert`). A két lépésbe a `46d05c75b` fejen álló alakja van bekötve (a lap-lista, a kód- és a tesztfolt, a döntéssorok), és a mellette álló, még nem commitolt szótári cserelista. Ha kész, igazítandó:

| Hol | Mi |
|---|---|
| `bemenetek.tsv`, `vart.tsv` | `ISMERT_FEJ`: az ág feje (a `vart.tsv` `fej` oszlopában is) |
| `listak.tsv` | `ISMERT_SZOTARI_SOROK`, `ISMERT_LAP_SOROK` (kétszer): a két lista adatsorai (ma 15 és 46, de a lista még készül) |
| `vart.tsv` | `ISMERT_ZAROSOR`, `ISMERT_LAP_ZAROSOR`: a beíró két próbájának záró sora, szó szerint; `ISMERT_SZOTARI_CSERE`, `ISMERT_SZOTARI_CELLA`: a beolvasztó próbájáé |
| `lancok.tsv` | `ISMERT_UTOMERES` (két helyen) és `ISMERT_MINTA`: `ismert_szotar`; `ISMERT_LAP_MINTA`: `ismert_lap`, amíg a lap-fél mért táblát ír, különben `-` |
| `meresek.tsv` | `ISMERT_NEGY`, `ISMERT_LENYOMAT`: a száraz menet adja |
| `adatfoltok.tsv` | a `folt/01_kod.patch` és `02_tesztek.patch` fájlnévsora, ha a két folt még változik (`proza`, `ismert_lap`) |
| `kodcommitok.tsv` | ma nem kell sor: az ág a listamappán kívül csak a döntésfájlját írja, azt a szkript átveszi. Ha mégis kódcommit kerül rá, a `fejek` mód név szerint kéri (`ismert` + `elotte` / `utana`, ill. `proza` + `ismert_lap`) |
| `VART_ALLAPOT.tsv` (foltsor-ág) | az `ismert` lépés sorai, és a `jeloles` sorai újramérve, mert a szótári fél ugyanazokat a táblákat írja |

**Döntésre vár: az I25 (G1093, „föld: bolygó” helyett „föld”).** A közös beolvasztó csak a BDB és a Thayer sorait írja a `forditasok.tsv`-ben, a nyers csere pedig minden lánc visszajátszását elrontja. Javaslat: a sor kimarad, és a kiadás utáni listára kerül (a lapon csak rámutatáskor látszik; a cella minden lapot érint). A másik út a beolvasztó bővítése a TBESG családdal, teszttel, a főpróba előtt.

A `kodkonyv_javaslat.tsv` (két angol címke) külön jóváhagyásra vár; a futólap nem írja be.

3. **Amit a száraz menet ad:** a JEL_OLV, ADAT_NEGY, ADAT_OLV, JELOLES_OLV, IDO_TABLA jel itt, a VEG_PAROK a `MINOSEGOR.md`-ben, és az előző pont `ISMERT_…` mérései. A `vart.tsv` minden sora a mellette álló fejtől függ: a fej változásakor újramérendő (név szerint az adat-okok 47 / 22 cseréje, a Károli-háló 89 + 54 − 5 és 504 + 23 sora, a #1355 28 + 3 sora, a jelölés 710 jele).
4. **A végleges alak egyben nem futott végig.** Minden lépés írási fázisa lefutott eldobható klónon, de menet közben a szkript több ponton javult; a végleges adat-okok-lista (`b282db156`) és a jelölés H7235-foltja csak külön próbálva. Az `ismert` lépés minden fázisa és a `javit` (egy hiányos fájllistán megállt, `vissza`, majd egy csere visszavonása és egy kódcommit; új mérés, új minta, rögzítés) végigment, de csak a gyűjtőág adatán, négysoros próbalistával, a valós szótári lista nélkül. A `proza` lépés írási fázisa a készülő lap-listával és mindhárom foltjával lefutott az újraolvasásig (2026-12-27, VPS).

**Lezárva, 2026-12-27:** a `teszt_resek.py` foltja kész (`utofolt/proza_teszt_resek.patch`): az `f8d33a9df` és a `99f624faf` adatán a próza beírása után nélküle 1 bukás, vele 16 / 16 zöld; a `jegyzekbeli` állítás nem gyengült, a két nem jegyzékbeli naplófájlt név szerint várja. A beírók független ellenőre 8 leletet adott, hat javítva (az 1., 2., 5., 6., 7. tétel és a proza-lépés idegen fájlja), bukó próbával (`teszt_beirok.py`); a 3. és a 4. tétel és a 6.-ból a lenyomat bővítése elvetve, a 8. tisztázva (kapitányi döntés).

*Proveniencia: scope=a nyolc beírás | forras=a szálak rögzített fejeinek futtatási leírásai; az eldobható klón naplói | ts=2026-12-27*
