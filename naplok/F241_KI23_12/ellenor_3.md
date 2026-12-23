ELTÉRÉS: 3 tétel

# KI23.12, 1. PR: független ellenőrzés, 3. kör (a 2. kör 3 leletének javítása)

- Ellenőrzött fej: `2edb79eb6cf6396d2702bf7c2050a4a271c5bc88`; javító commit: `bb702d10d` (a rákövetkező main-merge az `eszkozok/beolvaszto/` mappát nem érinti). Tartomány: `d99cbd7b4..2edb79eb6`.
- Modell: kért `opus`, tényleges `claude-opus-5-6`: egyezik.
- A kód a commitból kibontva (`git show`), a munkafa érintetlen. Próbák: `C:/Users/bases/AppData/Local/Temp/claude/s/480140566211/scratchpad/`: `s23.py`, `s33.py`, `q23.py`, `p3_.py`, `fz3.py` (a korábbi próbák az új kódon), `t3.py`, `t4.py`, `u3.py`, `z.py` (újak).
- CI a fejre: `ellenorzes`, `lepes-jelzes`, `sablon-osztalykapu`: mind `success`.

**Összkép.** A 2. kör mindhárom lelete lezárult. A három új tétel a (b) kérdésre adott válasz és két kisebb következmény; egyik sem a javítás által elrontott működés.

## (a) A 2. kör leletei

| lelet | eredmény | parancs / kimenet |
|---|---|---|
| 1. MAGAS: rossz sorba írás átcímkézés után | LEZÁRT | `s33.py g2`: mind a négy eset 2-es kóddal áll meg („a kulcs oszlopát idegen lánc átírta (l2-…)”), a tábla nem változik; `s23.py g3`: a mai kulcs új láncnévvel bemegy |
| 2. KÖZEPES: a másik lánc elakad | LEZÁRT | `s23.py g1`: `visszavon l1-00001` után mindkét utómérés zöld, `visszavon l2-00002` lefut |
| 3. ALACSONY: commit-tanács | LEZÁRT | `s23.py n1`: „előbb commitold; utána a csere új láncnévvel adható be …”; a tanácsolt utat a `test_v16` végigjárja |

## (b) Új leletek

### 1. KÖZEPES: egy fájlon (vagy egy régi listán) belül a csere továbbra is más sorba íródhat, mint amelyre készült
Hely: `beolvaszt.py:1027` (`kulcs_atirva` csak idegen láncot néz); `teszt_beolvaszto.py` `terv_ellenoriz`. Próba: `t3.py t1`, `t2`, `t4`.
1. A sor H0001, B sor H0002, a glossza mindkettőben `in`.
2. Egy fájl, sorban: B `H0002→H0003`; A `H0001→H0002`; végül `Strong-szám=H0002`, `in`→`IN`, a fájl előtti cella hash-ével. A fájl előtti táblában a H0002 a **B** sor.
- **Várt:** a B sor változik, vagy megállás. A `hash` parancs és a `--terv` elavulás-őre a kulcsot a fájl, ill. a mappa előtti táblán oldja fel, tehát a hash a B cellára szól.
- **Kapott:** 0-s kód, az **A** sor lett `IN`; az utómérés zöld, a `--terv` is „RENDBEN”.
- Ugyanez két lépésben: az átcímkézés előtt készült lista a saját láncba (`t2`) vagy commit után új láncnévvel (`t4`) beadva szintén az A sorba ír.
- A hash itt azért nem véd, mert a két cella szövege azonos. A hash csak a cellát igazolja, a sor azonosságát nem.
- Az egy fájlon belüli viselkedés a base-en is ilyen (`z.py k0`), tehát nem ez a PR hozta; a hash-őr és a `--terv` viszont itt ad rá hamis biztosítékot. A README a kulcsról nem mondja meg, melyik állapotra szól.
- Irány: hash-es sornál a kulcs a fájl előtti állapotban és a sor feldolgozásakor ugyanarra a sorindexre illjen, különben Hiba. A `t2` és a `t4` esetet ez nem fogja meg; arra README-korlát kell: kulcsoszlopot író lánc után a korábban készült lista kulcsait újra kell készíteni.

### 2. ALACSONY: átcímkézés után a másik sor jogos cseréje „már be van írva”
Hely: `beolvaszt.py:1495`, `:1499` (`_csere_azonossag`, `mar_beirt`: a kulcs szövegét hasonlítja, nem a sort). Próba: `t3.py t5`.
1. l1: H0002 (B sor) `in`→`IN`, commit; l2 átcímkéz (B: H0003, A: H0002), commit.
2. l3, a mai kulccsal (H0002 = A sor, `in`), friss hash-sel ugyanaz a csere.
- **Várt:** bemegy; a README szerint a kulcsoszlop átírása után „új láncnévvel, a mai kulccsal adandó be”.
- **Kapott:** 2-es kód, „ez a csere már be van írva (l1-00001)”, pedig az A cella javítatlan. A „hosszabb környezettel” tanács itt nem segít, mert a cella teljes szövege `in`. Rossz adat nem íródik.

### 3. ALACSONY: a README egy mondata a régi működést írja le
Hely: `README.md:98`: „Az idegen napló sorának kulcsa a mérő lánc állapotán oldódik fel; ha ott nem pontosan egy sorra illik …, az idegen lánc saját visszajátszott állapota adja a sort.”
- A kód most mindig az idegen lánc saját visszajátszásából veszi az indexet (`_sorindexek`). A mondat épp azt a működést írja le, amely a 2. kör 2. leletét okozta.

## A kérések többi pontja

| pont | eredmény | parancs / indok |
|---|---|---|
| (b) más úton más sorba írás | az 1. leleten kívül nem találtam | `t4.py fuzz`, 1–6. mag: 4 TAHOT-sor, 5 lánc, véletlen átcímkézés és glosszacsere a mai kulccsal, commitok között; 57 sikeres írás mind pontosan a mai kulcs sorának várt celláját írta, 46 megállás nem írt semmit, minden lépés után minden lánc utómérése zöld, a végén minden visszavonható, a tábla bájtra az eredeti |
| (b) elavulhat-e a sorindex-gyorsítótár | nem | kódolvasás: a kulcs gyökér + teljes alap-SHA + a napló bájtjainak hash-e, az érték csak ezekből (változtathatatlan commit és a napló) számolódik; hiba nem kerül bele |
| (c) `fz3.py` 11, 21, 22 | OK a változatlansági feltételekre | minden lépés utáni utómérés és a végső visszaállás jó; csak a záró darabszám-küszöb (legalább 3 „későbbi lánc” ütközés) nem teljesül, az a rögzített maghoz van hangolva |
| az 1. kör leletei (visszaesés) | OK | `p3_.py p1 p2 p8`, `q23.py p3 p9 p19`: a 2. körben leírt, jó viselkedés |
| adattáblák Δ, törölt adatsor | OK | az ellenőrzött különbség 3 fájl, mind `eszkozok/beolvaszto/`; adatsor 0 |

## Megjegyzés, nem számolt tétel

Egy láncon belül, ha a glossza az új címkével készült, és utána a címkecserét visszavonják, a glossza sora már nem vonható vissza: „a kulcs 0 sorra illik” (`u3.py w1`; a `t3.py fuzz` találta). A címkecsere újbóli beadása után megy (`z.py`). A base-en ugyanígy működik, adatkár nincs; az üzenet megnevezhetné az előbb szükséges lépést. A visszavonást is tartalmazó véletlen próba (`t3.py fuzz`) ezen állt meg, ezért a `t4.py` a menet közbeni visszavonást kihagyja, és csak a végén, fordított sorrendben von vissza.

A `/code-review` skillt és a teljes tesztsort nem futtattam újra (a CI zöld).
