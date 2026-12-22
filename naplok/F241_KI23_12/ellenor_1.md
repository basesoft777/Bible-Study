ELTÉRÉS: 9 tétel

# KI23.12, 1. PR: független ellenőrzés, 1. kör

- Brief: 241 KI23.12 (`python eszkozok/terv_futtat.py brief 241 KI23.12`); tartomány: `0a737b43c..6c4b5f236`; szint: a bemenet nem adta meg, `teljes` szerint néztem.
- Modell: a kért `opus` (`.claude/agents/fuggetlen-ellenor.md:5`), a tényleges Claude Opus 5.6 (`claude-opus-5-6`): egyezik.
- Próbák: ideiglenes repóban, a `teszt_beolvaszto.py` segédfüggvényeivel és a valódi CLI-vel. Szkriptek: `C:/Users/bases/AppData/Local/Temp/claude/s/480140566211/scratchpad/p.py`, `q.py`, `r.py` (`python p.py p1 p2 …`, `python q.py p3 p9 p19`, `python r.py`). A teljes tesztsort nem futtattam újra.
- Jelölés: `cs(regi, uj, …)`, `beolvaszt`, `kulcs` a tesztfájl segédei; ALFA = `alfa beta gamma alfa delta epsilon` (G0001 sz1).

**A leletek közös képe.** Hibás adat írását az alap-, visszavonás- és hash-ágon nem sikerült előidézni; a motor kétség esetén megáll. Az egyetlen adatromboló út a `hash --ki` (5.). A többi lelet elakadó jogos művelet, félrevezető üzenet, illetve egy zöld mérés tanútlan idegen cserével.

## Leletek súlyosság szerint

### 1. KÖZEPES–MAGAS: kulcsoszlopot átíró lánc után a visszavonás sikerül, de a másik láncot véglegesen elakasztja
Hely: `beolvaszt.py:1125` (`tablak.tabla(...).keres(s['kulcs'])` az idegen napló kulcsát a saját lánc utáni táblán keresi). Próba: `p.py p1`.
1. l1: TAHOT, kulcs `Igehely=1Móz 1:1|Strong-szám=H7225`, `Angol tükörfordítás`: beginning → start; commit.
2. l2: ugyanaz a sor, kulcs `Igehely=…|Szótő=…`, `Strong-szám`: H7225 → H7226; commit. Mindkét utómérés zöld.
3. `visszavon l1-00001 --ir`: 0-s kód, beíródik.
- **Várt:** mindkét lánc utómérése zöld marad, az l2 visszavonható (más cellák).
- **Kapott:** `utomeres l2`: 1-es kód, `visszavon l2-00001`: 2-es kód: „a(z) l1 lánc naplója, l1-00002: … a kulcs 0 sorra illik”. Az l2 innen nem mérhető, nem folytatható és nem vonható vissza.
- Ha az l1 nincs commitolva, már az l2 beírása is ezzel áll meg.
- Valós tábla: a `TAHOT_kivonat.tsv` 469 300 sorából az `Igehely`+`Strong-szám` 365 498 különböző kulcs, ebből 70 864 ismétlődik; a kulcshoz tehát gyakran kell további, maga is javítható oszlop.
- Irány: az idegen sor kulcsát annak a láncnak a saját állapotában (alapja + sorai) kell sorindexre oldani.

### 2. KÖZEPES: párhuzamos ágak ugyanazon a cellán: piros mérés vagy körbezárt visszavonás
Hely: `beolvaszt.py:1141` (`_osszefesulheto`), `:610` (`utkozes`). Próba: `q.py p19`. Két ág ugyanabból az alapból, l1 az `a`, l2 a `b` ágon, utána merge.

| eset | merge | utómérés | visszavonás |
|---|---|---|---|
| azonos csere (`beta`→`BETA` mindkettőben) | ütközés nélkül összemegy | l1 és l2 is piros: „a munkafa cellája nem áll elő az idegen láncok soraiból” | egyik sem megy |
| más hely, azonos hossz (`BETA`, `GAMMA`) | kézzel, mindkét csere megtartva | mindkettő zöld | l1: „előbb vond vissza: l2-00001”; l2: „előbb vond vissza: l1-00001” |
| más hely, más hossz (`B`, `GAMMA`) | kézzel, mindkét csere megtartva | l1 piros, l2 zöld | egyik sem megy |

- **Várt:** helyes összevonás után zöld mérés, és legalább egy járható visszavonási sorrend; ha nem támogatott, egyértelmű üzenet.
- **Kapott:** a második esetben a két üzenet egymásra mutat, egyik sem hajtható végre; „későbbi lánc” egyik sem.
- A README „Gyűjtőág” szakasza szerint a láncok saját ágon dolgoznak; a `test_v5` csak eltérő sorokat próbál.
- Új láncnévvel a cella továbbra is írható, tehát adat nem vész el.
- Irány: legalább a „Korlátok” közé felvenni és a kölcsönös ütközést néven nevezni.

### 3. KÖZEPES: tanú nélküli idegen naplósor mellett az l1 utómérése „RENDBEN”, és a hozzáfűzés is megy
Hely: `idegen_hatasok`, `varhato_tablak`, `utomeres`. Próba: `p.py p2`, `p8`.
1. l1 beír és commitol.
2. Kézzel átírt cella (`masik`→`HAMIS`), mellé kézzel írt `naplok/BEOLVASZTAS/hamis/naplo.tsv`, üres `tanuk` mezővel.
- **Várt:** az l1 mérése piros (a base-en az l1 egyedüli mérése az idegen módosításra megállt), vagy a kimenet jelzi, hogy nem mért idegen lánc sorára támaszkodik.
- **Kapott:** `utomeres l1`: 0-s kód, „RENDBEN”, a „hamis” láncról szó sincs; az l1 új cseréje is beíródik. Csak az `utomeres hamis` jelez (`tanu_nelkul`).
- Ugyanez kiváltó nélküli `szarmaztatott` sorral: a `forras_hash` tetszőleges értékre írható, az `utomeres l1` zöld.
- Irány: az idegen élő sorokra is fusson a tanúkapu és a visszajátszás, vagy az utómérés sorolja fel a figyelembe vett, de nem mért láncokat.

### 4. KÖZEPES: a második előfordulás hamisan „már be van írva” indokkal esik ki
Hely: `beolvaszt.py:1388`, `:1425`. Próba: `p.py p4`.
1. Egy fájlban két csere, mindkettő a kiinduló hash-sel: `alfa`→`ALFA` `1/2` (jó tanú) és `1/1` (üres tanú), `--ir --elutasitott`. Az első beíródik, a második `tanu_nelkul`.
2. A kiesett sor pótolt tanúval, változatlan hash-sel újra beadva.
- **Várt:** a sor bemegy (a hash a lánc kiinduló állapotára szól), vagy a hash nélküli ág útmutatását kapja („másik előfordulás: hosszabb környezettel”).
- **Kapott:** 1-es kód, „elavult: ez a csere már be van írva (l1-00001)”. A cellában a második `alfa` javítatlan (`ALFA beta gamma alfa …`), az üzenet mégis késznek mondja; az útmutatás ebből az ágból hiányzik.
- Ez az `--elutasitott` leírt munkamenete, ezért reális adatvesztési csapda (a javítás elmarad).

### 5. KÖZEPES: a `hash --ki` bármely fájlt felülír, kanonikus táblát is
Hely: `beolvaszt.py:1593`. Próba: `p.py p7`: `hash csere.tsv --ki <gyoker>/adat/forditasok.tsv`.
- **Várt:** megállás, mint az `--elutasitott` célnál („az --elutasitott célja nem írható felül”).
- **Kapott:** 0-s kód, „írva: …/adat/forditasok.tsv”; a tábla tartalma a csere-lista lett. A napló ugyanígy felülírható. Git-ből visszaállítható, ha commitolva volt.

### 6. KÖZEPES: eltűnt táblasor, ha a cseréje már naplóban áll: az egész fájl megáll
Hely: `beolvaszt.py:1388` (`t.keres`). A `/code-review` lelete, saját próbával igazolva: `r.py`.
1. l1 a BDB-sort írja, commit; a sor később eltűnik a táblából, commit.
2. l4: ugyanaz a csere a régi hash-sel, mellette egy érvényes, független sor, `--ir --elutasitott`.
- **Várt:** a README szerint a kulcs egy sorra sem illik: `elavult`, a többi sor bemegy (a 2. követelmény).
- **Kapott:** 2-es kód, „a kulcs 0 sorra illik”, a bemeneti sor száma nélkül; semmi nem íródik. Ha a csere nincs naplóban, ugyanez a sor helyesen `elavult`.

### 7. KÖZEPES–ALACSONY: már beírt alaki sor a saját láncban nem `elavult`, hanem megállítja a fájlt
Hely: `beolvaszt_keszit`, a `mar_beirt` ciklus alaki kivétele. Próba: `q.py p3`.
1. l1 beír egy `ALAKI::idezojel` sort a kiinduló hash-sel; ugyanaz a sor újra, mellette egy érvényes, független sor.
- **Várt:** mint a tartalmi sornál (`test_w8`): `elavult`, a többi bemegy.
- **Kapott:** l1-ben 2-es kód, „a `regi` 0-szer áll a cellában, nem 1-szer”, semmi nem íródik. Ugyanez l2 néven beadva helyesen `elavult`.
- A lista újbóli beadásakor az 1541 alaki sor közül bármelyik megállítja a fájlt.

### 8. ALACSONY: nem commitolt idegen lánc mellett az „új láncnévvel adandó be” tanács nem vezet sehová
Próba: `p.py p5`: l1 beírva, nem commitolva; l2, majd l3 (mindkettő új név) ugyanarra a cellára, a mai szöveg hash-ével.
- **Várt:** „előbb commitold az l1-et”.
- **Kapott:** l2 és l3 is: „új láncnévvel adandó be”. Hash nélkül: „későbbi lánc írta … előbb vond vissza: l1-00001”, vagyis egy jó csere visszavonására küld; valójában commit kell.

### 9. ALACSONY: `jel`/`szoveg` egység: rossz cellát nevez meg, és az egész fájl megáll
Hely: `beolvaszt.py:610`. Próba: `p.py p6`: l2 a `jel` mezőt írta; l1 a `szoveg` mezőt adja be érvényes hash-sel, mellette egy független sorral.
- **Várt:** az üzenet a `jel` mezőt nevezi meg; a független sor sorsa egyezik az azonos cellájú idegen írással (ott a sor `elavult`, a többi bemegy).
- **Kapott:** 2-es kód, „… szoveg: későbbi lánc írta ugyanezt a cellát”, holott a `szoveg` cellát senki nem írta; semmi nem íródik.

## Ellenőrzési táblázat

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 0. modell | OK | `.claude/agents/fuggetlen-ellenor.md:5` | `opus`, tényleges `claude-opus-5-6`; adattábla `modell` mezője nincs a diffben |
| (1) a hash a kiinduló állapotra szól | OK | `beolvaszt.py` `Allapot.elavult` | kódolvasás; a `test_w2`, `test_w3` lefedi; a p4 kivétel a 4. lelet |
| (2) külön `elavult` kód, a többi megy | ELTÉRÉS | `beolvaszt.py:1388`, `:1425` | `r.py`, `q.py p3`, `p.py p4`: 4., 6., 7. lelet |
| (3) a `--terv` lista hordozza a hash-t | OK | `teszt_beolvaszto.py:50`, `:62` | kódolvasás; `test_w5`, `test_w7` |
| visszavonás, más sor vagy cella | ELTÉRÉS | `beolvaszt.py:1125` | az alapeset jó (`p.py p1` 3. lépés); kulcsoszlopnál az 1. lelet |
| visszavonás, azonos cella: névvel megáll | ELTÉRÉS | `beolvaszt.py:610` | soros láncnál jó (`q.py p9`); párhuzamos ágon körbezár: 2. lelet |
| alaki sor és későbbi lánc (D59) | OK | – | `q.py p9`: l1 tartalmi, l2 alaki: l1 megáll az l2-00001 nevével; l2, majd l1 visszavonva az eredeti szöveg áll vissza, mindkét mérés zöld |
| szakasztábla, származtatott `forras_hash` több láncnál | OK, a 3. és a 9. lelettel | `beolvaszt.py` `egyseg`, `_hash_kovet` | `p.py p6`, `p8`; `test_v3`, `test_v7` olvasva |
| hozzáfűzés idegen lánc mellett | OK, a 3. lelettel | – | `p.py p2`, `p11` |
| visszavont, majd újra beírt idegen csere | OK (megáll, új láncnevet kér) | – | `p.py p11` |
| a meglévő tesztek nem változtak | OK | `teszt_beolvaszto.py` | `git diff … \| grep '^-'`: 7 törölt sor, mind a `--terv` módé és a tesztfuttatóé; teszttörzs nem változott |
| meglévő naplók | NEM ELLENŐRIZHETŐ | `naplok/BEOLVASZTAS/` | a repóban még nincs beolvasztási napló; a naplóformátum oszlopai változatlanok |
| 3. code-review | 1 lelet, igazolva | `beolvaszt.py:1394` | `/code-review medium`; 6. lelet, `r.py` |
| 4. CI | OK | – | `gh run view 51155128871`: `headSha` = `6c4b5f236…`, `success`, mind a 8 job zöld |
| A1–A6 | nem érintett | – | a diffben nincs tartalmi réteg |
| L1 kiszűrt vagy törölt sorok | OK | – | `--numstat`: README +22/−5, `beolvaszt.py` +358/−32, `teszt_beolvaszto.py` +604/−7; adatsor 0 |
| L2 kulcstartomány | nem érintett | – | nincs adatváltozás |
| L3 nulla-diff hatóköre | OK | – | az `adat/` és a `konkordancia/` változatlan; ez a motor viselkedésére nem állítás |
| L4 adattáblák Δ | OK | – | `git diff --numstat 0a737b43c..6c4b5f236 -- adat konkordancia`: üres, minden tábla Δ = 0 |
| L5 a brief tiltásai (merge, hatókör, tartalmi döntés) | OK | – | csak `eszkozok/beolvaszto/` változott, egy commit, merge nincs |

## Megjegyzés, nem számolt tétel

- A `hash` a régi listát is a mai szövegre bélyegzi, ha a sorban nincs `cella_sha1=`; azt nem nézi, hogy a `regi` egyáltalán áll-e a cellában (`r.py`, „regi nem illik”: 0-s kód). A README-ben érdemes kimondani, hogy a hash-t a lista készítésekor kell kitölteni.
- Meglévő `cella_hash` oszlop üres értékét a `hash` „elavult”-nak nevezi, holott hiányzik (`r.py`, „ures ertek”).
- A saját láncban, alap-hash-sel beadott sor, amelynek helyét a lánc már másképp írta át, az egész fájlt megállítja (`p.py p10`). A README ezt listahibának mondja, ezért nem eltérés.
