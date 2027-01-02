# Futólap: a nyolc beírás (F241-KI23.26, 3. lépés; D114–D116)

Egyetlen író, a VPS-en, a `claude/f241-foproba` ágon. A menetet a `foproba.py` viszi; ez a lap azt mondja meg, mit kell kiadni, mit kell látni, és mikor kell megállni.

**Állapot, 2026-12-28:** minden bemenet ezen az ágon áll össze (`OSSZEILLESZTES.md`). A teljes száraz menet mind a kilenc lépésen végigment (2026-12-27, 16:41 – 12-28, 01:40; próbaértékkel, ítélet nélkül). Az utána készült javításokkal külön próba méri a lépéseket, a végleges alak egyben a főpróbában fut először.

## 1. Mielőtt elindul
| Feltétel | Hol |
|---|---|
| a foltsor-ág (`claude/f241-foproba-elokeszites`) kész, egy ellenőr átnézte; a fejét a `bemenetek.tsv`, minden commitját a `kodcommitok.tsv` sorolja; ugyanígy az olvasói kapu és a lapgátak ága | `foproba.py fejek`: szálanként „besorolatlan 0” |
| egyetlen `ISMERT_…` vagy `VART_…` helyőrző sem maradt | a 6. pont szerint; az éles menet az első fázisban név szerint megáll |
| az `elo` kilenc örökölt minőségőr-párja jóváhagyva | kész (kapitány, 2026-12-27): `elfogadas.tsv`, `jovahagyta` |
| az `a`, `b`, `c`, `jel` lépés hat saját párja jóváhagyva | kész (kapitány, 2026-12-27 és 12-28): `elfogadas.tsv`, `jovahagyta`; a menetnek újra ezt az értéket kell mérnie |
| az `adatok`, az `ismert`, a `jeloles` és a `proza` párja | kész: a száraz menet egyetlen párt mért, `ismert_szotar:M1`, jóváhagyva. Az `adatok`, a `jeloles` és a `proza` lépésnek **mérten nincs párja**, ezért nincs soruk. Ha a `rogzit` mégis meg nem nevezett bukást ír ki, a menet megáll: a kiírt pár új sor, indokkal, a kapitány elé |
| a 4.9 szakasz héber sorairól a szerkesztő döntött | kész (2026-12-27): `beallitas.tsv`, `heber_49` |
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

**A teljes száraz menet** egyetlen hívás, eldobható klónon, a futólap-ág tiszta munkafájából (9 GB szabad hely kell hozzá):
```
nohup bash naplok/BEOLVASZTAS/foproba/szaraz_menet.sh ~/.pardes/f241_szaraz > /dev/null 2>&1 &
```
Az ítéletek helyén kimondott próbaérték áll, ezért nem kell hozzá ítélő; a mért minőségőr-párokat a `munka/parok_uj.tsv` gyűjti a kapitány elé. Egyik sem ítélet, és nem jóváhagyás. Napló: `menet.log`; a nem várt mérés megállítja.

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
| `zaras` | `jegyzek/<L>.tsv` (sha256), commit, a lánc mentése (`mentes.bundle`); **push nincs**, az a teljes lánc után a `kitol` (6. pont 2.) | – |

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
| `elo` | gyűjtőág `99f624faf`; foltsor-ág; az olvasói kapu és a lapgátak ága (`320d429d8`) | adat nincs; két minőségőr-alap | – | – | – | – |
| `a` | `cb1f5a418`, hat lista | `tobbi/proba_beiras.py --foltok-fent --ir` | LSJ 249, kiürítés 0 (a lánc kimarad, kapitányi döntés, 2026-12-27), LXX 89, híd 2, kereszthivatkozás 13 732, versmegfeleltetés 436 törölt sor | 4 napló; a két sorműveleté `teszt_sornaplo.py` | 249/249; 89/89; 2/2; 13 732/13 732 | romlott hely 0 |
| `b` | `b72d64789`, 3414 sor | jegyzéksor; `beolvaszt.py --lanc thayer`; 11 adatfolt | 3414 csere, 2532 cella | `thayer` | 517/656; 3316/3316; 3238/3285; 3275/3414 | romlott hely 0 |
| `c` | `381f9bd0e` és a kivétel foltja, 10 055 sor | tiltólista; `--lanc bdb_igehely`; `hu_illeszt.py`; javítósorok; `bdb_vers_jelentes.py` | 10 055 csere, 7807 cella | `bdb_igehely`, `bdb_pr` | 6050/6065; 6051/6065; 1049/1056; 8672/8852 | saját: 0; beépített: 50 ismert jelzés, új 0 |
| `jel` | `142d2655b`, négy lista; a név szerinti engedély kódja: `ac81cf40f` (a `claude/f241-foproba-nevengedely` helyi ágon, fej `8fdffbd25`; a VPS-en áll, nincs kitolva) | átváltás; címketábla; H6307; `ki23_7`, `ki23_7h`, `ki23_7j`, `ki23_7k`, `nev_engedely`; `regi_hash.py` | 233 táblasor; 4 + 2 + 17 387 + 293 + 5 csere | 7 napló | 2/2 mind; 1/1 és 0/1; 8132/8173, 9158/9214, 12 645/13 321; 174/174, 119/119, 131/133 | 248 ismert jelzés, új 0 |
| `adatok` | `6485141de` | `--lanc ki16_7`; `beir_karoli_halo.py`; `beir_1355.py` | 47 csere, 22 cella; Károli-háló 89 + 54 − 5 sor; #1355: 28 csere, 3 új sor | `ki16_7` és a közös cellát író naplók | 26/26; 28/28; 5/5; 44/44 | 3 ismert jelzés, új 0 |
| `ismert` | `31fa0105a` és az összeillesztés foltja | `--lanc ismert_szotar`; `ismert/beir_ismert.py --lepes ismert_szotar` | 27 csere, 10 cella; 2 soros csere | `ismert_szotar` és a közös cellát író naplók | 16/16; 16/16; 4/4; 25/25; TBESG-cella 1/1 | új 0 |
| `jeloles` | `7b2d6000a` | `olvasott_frissit.py`; `folytatas_jelolt.py ujraszamol`; H7235-folt; a séma mondata; `regi_hash.py` | 710 jel; K1, K2, határkapu, öt szakasz rendben | **minden napló** (13 és az `ismert_szotar`) | – | 350 ismert jelzés, új 0 (a javított jelöléssel számítva; a száraz menetben, a javítás előtt 354) |
| `proza` | `f8d33a9df` | `beir_proza.py`; a `teszt_resek.py` foltja; `ismert/beir_ismert.py --lepes ismert_lap` és két foltja (kód, teszt), utánuk az egyes számú „kapcsolódó szócikk:” sablonsora és a kapcsolat-teszt várt értéke; újraolvasás; `zaras.py --ir` | 18 mondat, 15 forrássor, 3 bekezdés, 3 névtáblasor; a lap-fél: 29 csere, 15 új sor, 1 mondat, 1 új fájl | – | – | `teszt_resek.py` |

**Mért idők** (a teljes száraz menet, VPS, eldobható klón, más futások mellett; másodperc; az ítélő ideje nincs benne):

| Lépés | Beírás | Mérés | Minta | Rögzítés | Vak minta, sor |
|---|---|---|---|---|---|
| `elo` | 254 | – | – | 233 | – |
| `a` | 377 | 168 | 171 | 231 | 691 |
| `b` | 260 | 163 | 172 | 234 | 314 |
| `c` | 326 | 834 | 500 | 571 | 729 |
| `jel` | 2391 | 3147 | 1203 | 1272 | 500 |
| `adatok` | 300 | 2336 | 1219 | 1270 | 101 |
| `ismert` | 341 | 2100 | 1214 | 2542 | 67 |
| `jeloles` | 153 | 3031 | 1213 | 1270 | 150 |
| `proza` | 158 | 14 | 1230 | 1284 | 1 |

Az `ismert` rögzítése kétszer futott, mert a párja akkor még nem volt jóváhagyva; az `a` mintájában a kimaradt `lsj_uritett` 150 sora is benne van; a `jel` mintájához a `nev_engedely` 24 sora jön.

### Ami az egyes lépésekben más
- **`elo`:** itt jön át a jelzésenként mérő olvasói kapu is (`63ed8f5e1`, a `c` lépés már ezt használja), a H8104 egy várt jelzésével, és a várt lenyomatok futólapon mért sorai (`vart_allapot_futolap.tsv`). A minőségőr örökölt alapja, majd a szálak naplómappái és egy második alap, elfogadás nélkül (`MINOSEGOR.md` 3.). Adatot nem ír.
- **`a`:** a beírás az A-szál saját vezérszkriptje, `--foltok-fent` kapcsolóval.
- **`b`:** a 01–18. folt adatrésze a beírás után. A `hu_illeszt.py` itt nem fut: a `forditasok.tsv`-t a C is írja, ott fut először.
- **`c`:** a tiltólista levétele a beírás előtt. A magyar javítósorok foltja a B után `git apply`-jal nem megy fel (a B kivette a környezetét); a szkript ilyenkor teljes sorok szerint illeszti (`sorfolt.py`), és kiírja.
- **`jel`:** hat al-lépés, külön commitokkal: átváltás; címketábla; a H6307 visszavonása; majd a négy lista, mindegyik után újragenerált táblák; a jellista után a jel-kivételtábla foltja (H1558, H6307; nélküle az 50. szabály 3 SÉRTÉS), a rafe-lista (`vart_levezet.py`) és a várt értékek tesztfoltja. Az átváltás kódja után a lapgátak-ág javítása jön (a kiemelés címe nem szótári hivatkozás). A címkefolt után egy kis folt a DT749 számát írja a régi helyőrző helyére. Az átváltás nem írhat szöveget; a 233 sorát az `atvaltas_ellenoriz.py` a tételes listához méri. Lista nem készül.
- **`adatok`:** előbb a szótári lista (47), aztán a kizárások, majd a lapgátak: a TEREMT-001 blokklistájának másolata a meglévő szkripttel újra (a kimenete bájtra a kipróbált folté, különben megáll), két olvasói mondat és egy névtáblasor az ALVIL-001-hez, a forrássora és a tesztek. Az `ellenoriz.py`-nak a beírás előtt kell futnia; utána szükségszerűen hibát ad.
- **`ismert`:** a szerkesztő által jóváhagyott ismert javítások (a nyolcadik beírás), a saját águk listájából és beírójával (`ismert/beir_ismert.py`), **két félben**:
  - **szótári fél, itt, a jelölés előtt:** a `csere/ismert_szotar.tsv` a közös beolvasztóval, tanúkapuval (`ismert_szotar` lánc), és a `lap_csere.tsv` `ismert_szotar` sorai (címketábla), amelyek kiegészítő naplót kapnak. Előtte a `folt/00_beolvaszto_tbesg.patch`: a TBESG rövid jelentése (G1093) csak ezzel mehet a beolvasztón át. Nyersen írva a `forditasok.tsv`-t író láncok visszajátszása elbukik (mérve), ezért a szkript ilyen sornál az írás előtt megáll.
  - **lap-fél, a `proza` lépésben:** a `lap_csere.tsv` `ismert_lap` sorai (motívum-, előfordulás-, jelölt-, ok-, sablontábla, kézi próza).
  - **A kézi próza és a 18 mondat:** a két lista egy mondatban ér össze (HM103, a november 12-i számok), ezért kötött a sorrend: a lap-fél régi oldala a 18 mondat beírása utáni állapot. Előtte futtatva megállna; ha a `proza` listája változik, a `lap_csere.tsv` is újra készül. A `zaras.py` csak ítélettel rendelkező mondatot enged át: az Ézs 24:5-6 új mondatainak és a HM103 új alakjának a KI16.8 két táblájába is be kell kerülnie, még a zárás előtt; a lista ezt hozza. Mérve a listával, kis fán (a Károli-háló, a #1355 és a 18 mondat után): hiba 0, ítélet nélküli mondat 0.
  - **A `jeloles` zárt sorai:** a hash csak az angol szakaszszövegre szól, a kézi próza, a motívum- és a címketábla nem érinti. A szótári csere akkor, ha a 28 olvasott sor egyikét írja: ott a lépés név szerint megáll, mert az `olvasott_frissit.py` az `ismert_szotar` láncot nem ismeri, és új olvasás kell. A lista négy angol szakaszt ír (H2403/19, H7121/14, H8034/9, H8104/6), egyik sem zárt sor (a H2403 zárt sora a 13.); a gép minden futáskor méri.
  - **A H8104 pótlása** (kapitányi döntés, 2026-12-27) a szótári listán áll, a beolvasztón át. A lista készítője a két cella végső szövegét bájtra a jóváhagyott `olvasojelek/h8104_javaslat.tsv`-hez méri.
  - A jelölés a szótári fél után is 710 jelet ad (a bővített listával is mérve, `OSSZEILLESZTES.md`).
  - **A négy szám:** a TBESG rövid jelentésének (G1093) nincs mérője az `eszkozok/azonossag` csomagban, és egyetlen ilyen sor az egész lánc mérését megállította. A `negy.py` ezt a sort kiveszi, és a cellát közvetlenül méri. A zárólista és a `teszt_azonossag.py` saját hívása erre a láncra továbbra is megállna.
- **`jeloles`:** előtte a H9004 tagolásának javítása (`529ff7994`; a jelölés előtt egy kártyát sem változtat). A 11 zárt sor hash-ének újraszámolása (**hívási pont**), a jelölés, a `regi_hash.py`, és annak mérése, hogy csak a megengedett oszlopok változtak. A séma mondata („az oszlop hiányzik”) is itt javul, hogy a lapgenerálás után ne kelljen fájlt írni. **Itt fut a teljes utómérés**, minden naplón, párhuzamosan.
- **`proza`:** az írás is tiszta fán indul, és csak a várt fájlok kerülnek a commitba. A 18 mondat beírása után a szkript megáll, és kiírja az újraolvasandó állításokat (a próbán 49; a 3. ellenőr a jelölés nélkül 43-at mért; a nyolcadik beírás után több lehet, mert a motívumtábla sorára is hivatkoznak). Az ítélő az adattal összeveti őket; az igazak azonosítója a `proza_elfogad.txt`-be kerül (commitolni nem kell); a nyolcadik lista gazdájának 11 elolvasott azonosítója az `ismert/proza_elfogad_ismert.txt`-ben áll, ezt az ítélő veszi át. A lap-fél egy mért táblát is ír (`kapcsolatok.tsv`), ezért itt is van vak minta (1 sor) és rögzítés. Hamis állításnál megállás. Ugyanaz a hívás ezután írja meg az `adat/proza_forras.tsv`-t.

## 5. Fájlok
| Fájl | Mi |
|---|---|
| `foproba.py` | a vezérszkript; `allapot`, `fejek`, `lepes`, `javit`, `vissza`, `sema`, `kitol`, `olvaso` |
| `szaraz_menet.sh` | a teljes száraz menet egy hívásban, eldobható klónon |
| `beallitas.tsv`, `bemenetek.tsv`, `listak.tsv` | a dátum és a hívási pont; a rögzített fejek, és ahol a `folt` mező kitöltött, a fejre kerülő folt; a listák, amelyeket bájtra összevet, a várt sorszámukkal |
| `vart.tsv` | a beírások várt számai és záró sorai, egy helyen, a fejjel, amelyből jönnek; a kódban nincs beégetett szám |
| `javitasok.tsv` | a két fázis közti javítások, tételenként, jóváhagyva (`javit`) |
| `kodcommitok.tsv`, `adatfoltok.tsv` | a szálak commitjai lépésre osztva; a foltok adatrésze; `utofolt/`: a foltok, amelyek a foltsor-ágon nincsenek (séma-mondat, `teszt_resek.py`, DT749, a H8104 várt jelzése, a nyolcadik lista bővítése, a TEREMT-másolat mérése, az egyelemű szócikklista sablonsora, a `teszt_kapcsolatok.py`) |
| `vart_allapot_futolap.tsv` | a táblalenyomat az összeillesztett bemenettel mérve, ahol a foltsor-ágétól eltér; új mért tábla a TEREMT-lista másolata; az `elo` a `VART_ALLAPOT.tsv`-be fűzi |
| `lancok.tsv`, `meresek.tsv` | az utómérendő naplók, a mintát kérő láncok; a négy szám és az összevetések, várt eredménnyel |
| `elfogadas.tsv`, `elteres_elfogadva.tsv` | a kapitány jóváhagyásai |
| `beir_karoli_halo.py`, `beir_proza.py` | két kézi lista beírója; mindkettő próba módban is fut. A nyolcadiké a saját mappájában áll |
| `teszt_beirok.py` | a védelmek bukó próbái eldobható kis repón |
| `karoli_halo_regi.tsv` | a Károli-háló 94 régi sorának teljes sor szerinti lenyomata a `99f624faf` tábláján; ha a lista régi sorai változnak, `beir_karoli_halo.py --regi 99f624faf` írja újra |
| `lista_meret.py`, `sorfolt.py`, `kieg_ir.py`, `negy.py`, `atvaltas_ellenoriz.py`, `jeloles_ellenoriz.py`, `nevsor.py` | segédek |
| `jegyzek/`, `eredmeny/` | a menet írja |

## 6. Nyitott
1. **A 4.9 szakasz héber sorai: elfogadva** (a szerkesztő, 2026-12-27: „Igen, kerüljön be”). A folt a `proza` lépésben, a nyolcadik lista foltjai után jön; kapcsolója a `beallitas.tsv` `heber_49` sora. Várt eredmény: a HAMART-001 lapján pontosan nyolc mondat változik (`lapgatak/hamis_helyek_49.tsv`), a másik három lapon semmi.
2. **A push előtti kapu és a mentés.** A `proza` lezárása után a `foproba.py sema` kötelező (a gépsoron át): felépíti a végállapot olvasó-adatbázisát, és commitolja a tárolt sémát; nélküle a `kitol` és az `olvaso` megáll. Ha a `sema` után javító commit kerül a fára, a `sema` új `--db` úttal újra futtatandó: az elavult sémát a gép nem veszi észre. Köztes push nincs: a félig beírt adaton a kapu szükségszerűen piros, és megkerülni tilos. Minden lépés zárása a teljes láncot egy git bundle-ba menti (`$M/mentes.bundle`, az előzőt váltja; mellette az `allapot.tsv`). Folytatás elveszett munkafánál: `git fetch $M/mentes.bundle HEAD`, új munkafa a `FETCH_HEAD`-ről a `claude/f241-foproba` ágon, ugyanaz a `lepes` hívás. Push egyszer, a teljes lánc és a zárómérés után: `foproba.py kitol --munka $M --pr-cim "<a PR címe>"`; ez a teljes kaput futtatja, és piros kapunál nem tol ki.
3. **A száraz menet értékei beírva** (a 4. pont táblái, `MINOSEGOR.md` 4.). A `vart.tsv` minden sora a mellette álló fejtől függ: a fej változásakor újramérendő.
4. **Ami valódi beírással a főpróbában fut először:** a `proza` lépés két új utófoltja, a `sema` valódi adatbázissal, a `kitol`, és a `javitosor_ok.tsv` számított lenyomatai együtt. Eltérésnél a menet megáll; nem várt szám: KÉRDÉS a kapitánynak.
5. **A foltsor és az olvasói kapu ága** (a `claude/f241-foproba-nevengedely`, benne a `73149d5a8`, illetve az olvasói kapu ága, `f5036b9fc`) csak a VPS repójában áll, mert a kapu a beírt adat nélkül piros. A főpróbának elég, hogy a commitok ugyanabban a repóban vannak; a VPS-en a két helyi ág nem törölhető a főpróba végéig.

**Lezárva, 2026-12-27:** a `teszt_resek.py` foltja kész (`utofolt/proza_teszt_resek.patch`): az `f8d33a9df` és a `99f624faf` adatán a próza beírása után nélküle 1 bukás, vele 16 / 16 zöld; a `jegyzekbeli` állítás nem gyengült, a két nem jegyzékbeli naplófájlt név szerint várja. A beírók független ellenőre 8 leletet adott, hat javítva (az 1., 2., 5., 6., 7. tétel és a proza-lépés idegen fájlja), bukó próbával (`teszt_beirok.py`); a 3. és a 4. tétel és a 6.-ból a lenyomat bővítése elvetve, a 8. tisztázva (kapitányi döntés).

*Proveniencia: scope=a nyolc beírás | forras=a szálak rögzített fejeinek futtatási leírásai; az eldobható klón naplói | ts=2026-12-27*
