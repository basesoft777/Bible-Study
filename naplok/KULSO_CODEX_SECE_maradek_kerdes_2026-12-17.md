# Feladat a Codexnek — a SECE betűcsere-gyanúk 138 nyitott sorának második ítélete (egymásra épülő csomag), 2026-12-17

**Csak ezt a feladatfájlt hajtsd végre; más kérdésfájlt ne kezdj el.**

*Kiadta: az F241 orkesztrátora, a szerkesztő kérésére („A Minimaxos SECE-t is ird át CODEX-re”, 2026-12-17; az eredeti MiniMax-kiírás: `naplok/KULSO_CODEX_SECE_maradek_kerdes_2026-12-16.md`, nem futott). Alap: `naplok/F241_KIADAS_UTANI_TETELEK_2026-12-14.md` d) pont, `SECE-HEBER-BETUCSERE`. Az első ítéletet a Codex adta (`gpt-6.3-astra`). Ez a feladat egy **második vélemény** a nyitva maradt sorokon, más modellel, mint az első. Ugyanattól a szolgáltatótól jön, ezért a függetlensége korlátozott; ezt az orkesztrátor az összevetésnél figyelembe veszi. A kimeneted ítéletjavaslat, nem adat: adattáblába az orkesztrátor visz be sort, ellenőrzés után.*

**Modell:**
- fő menet, az ítéletek: **`gpt-6.1-sol`**;
- alágens, a tanúgyűjtés (gépies, ítélet nélkül): **`gpt-5.6-luna`**.

Astrát ne használj: az első ítéletet az astra adta, és az 5 órás keretbe sem fér bele.

A fejlécbe lépésenként a tényleges azonosító kerül, a forrással.

**Keret:** a Codex-előfizetés (5 órás ablak). Ha az ablak a 3. lépés közben fogy el, a már elkészült sorokat mentsd, és jelöld, hol álltál meg.

## A probléma

A SECE (Strong-alapú görög–héber szótár) görög szócikkei felsorolják a szó héber megfelelőit. Egy számláló azokat jelölte meg, amelyek **egy betűben eltérnek** attól a héber lemmától, amelyhez a Macula a görög szót a szövegben ténylegesen illeszti. Ez lehet forráshiba (betűcsere), de lehet ártatlan eltérés is.

- **Valódi hiba (példa):** G2671 κατάρα („átok”): a SECE-ben עָלָה („felmenni”), helyesen אָלָה („átok”).
- **Nem hiba (példa):** G0049: a SECE חַטָּאָה, a Macula חטאת alakja ugyanannak a szónak (H2403) szótári változata.

## Meglévő szkriptek és adatok — ezeket használd, ne írj újat helyettük

| mi | hol | megjegyzés |
|---|---|---|
| a számláló és a mássalhangzós alak | `eszkozok/folt_szamlalo.py`: `massalhangzo` (`:54`), `ok_sece_heber_betucsere` (`:666`) | csak olvasásra, importálva; a `--ok SECE-HEBER-BETUCSERE` futtatható, csak olvas |
| TAHOT- és TAGNT-lekérdezés | `eszkozok/lekerdez.py` | Strong → versek, vers → Strong-ok |
| a SECE görög kötete | `konkordancia/SECE_G_teljes.tsv` | |
| a Macula héber illesztése | `konkordancia/Macula_heber_*.tsv` | tokenenként görög glossza |
| a LXX versszintű együtt-előfordulás | `konkordancia/LXX_versszintu_parok.tsv` | Strong-szinten, **nem szóillesztés** |
| a héber szó jelentése | `konkordancia/BDB_teljes_unabridged.tsv`, `konkordancia/TBESH.txt` | |
| a már javított SECE-hibák | `adat/sece_javitas.tsv` | |

## Munkamód — kötelező

- Magyarul írsz; a héber és a görög szó eredeti írással.
- Csak olvasol, és csak az alább felsorolt új fájlokat írod a `naplok/` alá. **Adattáblába nem írsz.** Segédkódot a repón kívül, ideiglenes mappában futtatsz.
- Nem commitolsz, nem pusholsz, ágat nem váltasz.
- TSV: `split('\t')` / `'\t'.join()`; a `csv` modul alapbeállítással nem használható. A `#`-kal kezdődő sor megjegyzés.
- **Vak ítélet.** Az első kéz fájljának (`naplok/KULSO_CODEX_SECE_elso_kez_betucsere_itelet_2026-12-15.tsv`) csak az első négy oszlopát (`strong`, `sece_alak`, `macula_alak`, és a kalibrációnál a `javitott_alak`) olvasod. Az ítélet-, a tanú- és az indoklás-oszlopot **nem**. A kalibráció második kezének fájlját (`naplok/KULSO_SECE_betucsere_masodik_kez_2026-12-16.tsv`) csak a 2. lépés **után** nyitod meg.
- **Egy ítélet csak tanúval áll meg.** A saját nyelvtudás támpont; ha csak arra épül az ítélet, akkor `NEM_ELDONTHETO`. Az üres eredmény elfogadható.

## A lépések egymásra épülnek; ha egy lépés bizonytalan, állj meg ott

### 1. Tanúgyűjtés (alágens, `gpt-5.6-luna`)

**A sorok:** az első kéz fájljának azon sorai, ahol az első kéz ítélete (ezt csak a sorok kiválasztásához használod, az alágensnek nem adod tovább):
- **a 138 nyitott sor:**
  - `NEM_ELDONTHETO` (94);
  - `VALODI` + `valoszinu` (27);
  - `ALPOZITIV` + `valoszinu` (17);
- **a kalibrációs sorok:** `VALODI` + `biztos` (38).

Soronként gépiesen gyűjtsd ki:
- a görög szó SECE-meghatározásának első mondatát;
- a Macula-tokeneket, ahol a görög szó a Macula-alakkal áll együtt: legfeljebb 5 db (vers, héber alak, glossza), és az összes darabszámát;
- ugyanezt a SECE-alakra, ha a Macula azt is illeszti;
- a LXX-együttelőfordulás versszámát: görög Strong ~ a Macula-alak Strong-ja, illetve ~ a SECE-alak Strong-ja (a Strong-számot a TAHOT vagy a BDB lemmájából kapod);
- mindkét héber alak BDB- vagy TBESH-jelentését, egy-egy rövid angol glosszával;
- hogy a SECE-alak vagy a javított alak szerepel-e már az `adat/sece_javitas.tsv`-ben.

**Kimenet:** `naplok/KULSO_CODEX_SECE_tanuk_2026-12-16.tsv`, soronként egy tétel.

**Megállás:** ha egy sorhoz egyetlen tanú sem jön össze, a sor üres tanúval marad, nem pótlod. Ha a sorok száma nem 138 + 38, állj meg, és írd le.

### 2. Kalibráció (fő menet, `gpt-6.1-sol`)

A 38 kalibrációs sort ítéld meg az 1. lépés tanúiból: `VALODI` / `ALPOZITIV` / `NEM_ELDONTHETO`, egy mondat indokkal. **Csak utána** nyisd meg a `naplok/KULSO_SECE_betucsere_masodik_kez_2026-12-16.tsv`-t, és vesd össze. Ott két kéz egyezően 35 sort ítélt `jo`-nak (valódi hiba), hármat `elvet`-nek (G0683, G0948, G1459).

**Megállás:** ha a 35 egyezőből kevesebb mint 30-at ítélsz `VALODI`-nak, a módszered túl óvatos vagy hibás. Állj meg, és az összesítőbe írd le, hol tért el. Ilyenkor a 3. lépés nem fut.

### 3. A 138 nyitott sor ítélete (fő menet, `gpt-6.1-sol`)

Ugyanazzal a módszerrel, mint a kalibrációban:
- **VALODI:** a SECE-alak betűcsere. Add meg a javított alakot pontozással, ahogy a SECE írná. Erős tanú:
  - a LXX-ben a görög Strong a Macula-alak Strong-jával sok versben áll együtt, a SECE-alakéval soha vagy elszigetelten;
  - vagy a SECE-alak jelentése nem fér a görög szóhoz, a Macula-alaké igen.
- **ALPOZITIV:** a SECE-alak helyes. Az osztálya:
  - `alakvaltozat`;
  - `nevmasi_toldalek`;
  - `lxx_szovegvaltozat`;
  - `mas_alakban_benne`;
  - `onallo_szo`;
  - `egyeb`.
- **NEM_ELDONTHETO:** kevés vagy ellentmondó tanú; írd le, mi döntené el.

A bizonyosság: `biztos` / `valoszinu`.

## Kimenet

`naplok/KULSO_CODEX_SECE_itelet_2026-12-16.tsv`, a kalibrációs és a nyitott sorok külön `csoport` oszloppal. Oszlopai:

```
csoport	strong	sece_alak	macula_alak	javasolt_itelet	alpozitiv_osztaly	javitott_alak	tanuk	indoklas	bizonyossag	proveniencia
```

- `csoport`: `kalibracio` · `nyitott`;
- a `strong`, a `sece_alak` és a `macula_alak` bájtra az első kéz fájljából;
- `proveniencia`: `scope=SECE-HEBER-BETUCSERE <csoport> | forras=<a ténylegesen használt fájlok> | modell=<tényleges> | alagens=<tényleges> | ts=<ÉÉÉÉ-HH-NNTÓÓ:PP>`.

## Összesítő

`naplok/KULSO_CODEX_SECE_2026-12-16.md`:
1. **Fejléc:** `KÜLSŐ VÉLEMÉNY (Codex, második vélemény) | modell=… | alagens=… | ts=…`
2. **Kalibráció:**
   - a 35 egyezőből hányat ítéltél `VALODI`-nak;
   - a 3 elvetettből hányat nem;
   - az eltérések egy-egy sorban;
   - ha megálltál, miért.
3. **A 138 nyitott sor:** VALODI / ALPOZITIV (osztályonként) / NEM_ELDONTHETO; biztos / valószínű.
4. **A VALODI sorok listája:** görög szó, SECE-alak → javított alak, egy sor tanú.
5. **Módszer röviden:** mit gyűjtött az alágens, és mi volt a döntési szabály.
6. **Amit nem tudtam eldönteni:** mintázatként.

Az első kézzel való összevetést (egyezik / eltér) **nem te** készíted. Azt az orkesztrátor végzi a két fájlból.
