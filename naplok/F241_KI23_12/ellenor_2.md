ELTÉRÉS: 3 tétel

# KI23.12, 1. PR: független ellenőrzés, 2. kör (csak a különbség)

- Tartomány: `6c4b5f236..d99cbd7b4`, `eszkozok/beolvaszto/` (javító commit: `8f5a467df`; a rákövetkező main-merge ezt a mappát nem érinti). Szint: `teljes` szerint.
- Modell: kért `opus`, tényleges `claude-opus-5-6`: egyezik.
- A kódot a commitból bontottam ki (`git show d99cbd7b4:…`) a `C:/Users/bases/AppData/Local/Temp/claude/s/480140566211/scratchpad/k2/` alá; a munkafát nem olvastam és nem írtam. Próbák ugyanott: `p2.py`, `q2.py`, `r2.py` (az 1. kör próbái az új kódon), `s2.py`, `s3.py` (újak), `fz.py` (a `test_v7` más magokkal).
- CI: 51159918807, `headSha` = `d99cbd7b4…`, `success`.

**Összkép.** A 9 leletből 8 lezárult, az 1. részben. Az új próbák egy súlyosabb hibát találtak: a motor hibaüzenet nélkül rossz sorba írhat. Ezt nem a javítás hozta: a `6c4b5f236` ugyanígy viselkedik, az 1. körben nem vettem észre. Az akkori mondatom („hibás adat írását … nem sikerült előidézni”) ezzel nem áll.

## Leletek

### 1. MAGAS: átcímkézett tábla után az új csere hibaüzenet nélkül rossz sorba íródik
Hely: `beolvaszt.py:676` (`cellakulcs`): a csere kulcsát az alap + saját napló állapotán oldja fel, nem a mai táblán. Próba: `s3.py g2`.
1. TAHOT, 1Móz 1:1: A sor H0001, B sor H0002, a `Rövid jelentés` mindkettőben `in`; l1-nek már van naplója.
2. l2 egy eltolt címkézést javít: B H0002 → H0003, A H0001 → H0002; commit.
3. l1-be új csere a mai tábla kulcsával: `Igehely=1Móz 1:1|Strong-szám=H0002`, `in` → `IN`. A mai táblában ez egyértelműen az A sor.
- **Várt:** az A sor változik, vagy megállás.
- **Kapott:** 0-s kód, „írva: 2 fájl”; a **B** sor (ma H0003) változott, az A nem. Az `utomeres l1` zöld; csak az `utomeres l2` piros.
- A `cella_hash` nem véd: a két cella szövege azonos, a hash is.
- Új láncnévvel is előáll, ha az l2 nincs commitolva (az alap a HEAD).
- Feltétel: a két cella szövege (hash nélkül csak a `regi` darabszáma) egyezzen. Rövid glosszáknál és eltolt Strong-címkéknél ez reális.
- A base-en (kódolvasás szerint) a motor itt megállt volna, mert a munkafa nem egyezett az alap + napló alakkal.
- Enyhébb változat (`s2.py g3`): ha a mai kulcs a saját állapotban nem létezik, az üzenet „elavult: … (a sor eltűnt)”, pedig a sor ma megvan; új láncnévvel bemegy.
- Irány: az új csere kulcsát a munkafán is fel kell oldani; ha nem ugyanazt a sorindexet adja, Hiba („a kulcsot az l2 lánc átírta: új láncnévvel adandó be”), nem commitolt idegennél előbb commit.

### 2. KÖZEPES: az 1. lelet csak részben zárult: ha a régi kulcs ma egy MÁSIK sorra illik, a visszavonás továbbra is elakasztja a másik láncot
Hely: `beolvaszt.py:1202` (`if len(talalat) == 1`). Próba: `s2.py g1`.
1. l1 a B sort (H0002) javítja, commit; l2 átcímkéz, mint fent, commit. Mindkét utómérés zöld.
2. `visszavon l1-00001 --ir`: 0-s kód.
- **Várt:** az `utomeres l2` zöld, az l2 visszavonható.
- **Kapott:** `utomeres l2`: 1-es kód, `visszavon l2-00002`: 2-es kód: „a munkafa cellája nem áll elő az idegen láncok soraiból (l1-00002); lehetséges ok: kézi átírás, vagy párhuzamos ágakon írt azonos cella”. Egyik megadott ok sem igaz.
- A javítókör jelentése ezt gyenge pontként megnevezi (2.); a README nem. Az eltolt címkék láncszerű javítása pont ilyen átfedést ad.
- Irány: az idegen sor indexe mindig az idegen lánc saját állapotából jöjjön, ne csak visszaesésként. **Az 1. lelettel együtt javítandó:** ma épp ez a piros mérés az egyetlen jelzés a rossz sorba írásról; ha csak a 2. javul, az 1. teljesen láthatatlan lesz.

### 3. ALACSONY: meglévő, nem commitolt lánc mellett az „előbb commitold” tanács után ellentétes tanács jön
Hely: `beolvaszt.py:621`, README „A megállás két esetben mást tanácsol”. Próba: `s2.py n1`.
1. l2 (sz2 cella) és l1 (sz1 cella) beírva, egyik sincs commitolva. l2-be új csere az sz1 cellára: „a(z) l1 lánc sorai nincsenek commitolva: előbb commitold”.
2. Commit, ugyanaz a csere újra.
- **Várt:** a README szerint ilyenkor „sem visszavonás, sem új láncnév nem kell”, tehát a csere bemegy.
- **Kapott:** 2-es kód, „későbbi lánc írta ugyanezt a cellát; előbb vond vissza: l1-00001”. A jó út az új láncnév volna.
- A tanács csak akkor igaz, ha a saját lánc még új. Meglévő naplónál: commit és új láncnév.

## A 9 lelet állapota

| 1. köri lelet | eredmény | parancs / kimenet |
|---|---|---|
| 1. kulcsoszlop | RÉSZBEN | `p2.py p1`: commitolt és nem commitolt l1-gyel is zöld és visszavonható; másik sorra illő kulcsnál nem (2. lelet) |
| 2. párhuzamos ágak | LEZÁRT (üzenet és korlát) | `q2.py p19`: „párhuzamos ágakon írt cella (l1-00001, l2-00001): egyik lánc sem vonhatja vissza”; az új láncnév (l3) mindhárom esetben beír; README „Korlátok” megvan |
| 3. tanútlan idegen lánc | LEZÁRT | `p2.py p2`, `p8`: `utomeres l1` 1-es kód, `idegen lánc: …`; a hozzáfűzés beíródik, de a láncot felsorolja |
| 4. második előfordulás | LEZÁRT | `p2.py p4`: az üzenetben ott az útmutatás |
| 5. `hash --ki` | LEZÁRT | `p2.py p7`: 2-es kód, a tábla érintetlen |
| 6. eltűnt sor, beírt csere | LEZÁRT | `r2.py`: `elavult=1`, a másik sor beíródott |
| 7. beírt alaki sor | LEZÁRT | `q2.py p3`: `elavult=1`, a másik sor megy |
| 8. nem commitolt idegen | LEZÁRT az új láncra | `p2.py p5`; meglévő láncnál a 3. lelet |
| 9. `jel`/`szoveg` | LEZÁRT | `p2.py p6`: „a `jel` mezőt írta; … egy egység”; a fájl megállása szándékos |

## A (b) kérdés pontjai

| pont | eredmény | parancs / indok |
|---|---|---|
| a kulcs második feloldási útja | ELTÉRÉS | 1. és 2. lelet; ahol a kulcs nem egy sorra illik, jól működik |
| a párhuzamosság felismerése | OK | `q2.py p19`, soros láncnál `q2.py p9`: nincs téves riasztás; kódolvasás: a saját sor csak akkor számít, ha az idegen alap naplójában nincs benne |
| nem commitolt eset | ELTÉRÉS | 3. lelet |
| idegen láncok tanúkapuja | OK | `p2.py p2`, `p8`; szakasztáblánál `s2.py n2`: jó idegen láncra nincs téves piros |
| már beírt alaki sor | OK | `q2.py p3`; a jogos második alaki csere: `test_w12` olvasva |
| véletlen próba | OK a változatlansági feltételekre | `fz.py` 11, 12, 21, 22 mag: minden lépés utáni utómérés és a végső visszaállás jó; csak a teszt végi darabszám-küszöb (legalább 3 ütközés) nem teljesült, az a rögzített maghoz van hangolva |
| meglévő tesztek | OK | a tesztfájl diffjében 0 törölt sor |
| adattáblák Δ, törölt adatsor | OK | az ellenőrzött különbség csak az `eszkozok/beolvaszto/`; a main-merge tartalmát nem néztem |

A `/code-review` skillt a különbségre nem futtattam újra; a teljes tesztsort sem (a CI zöld).
