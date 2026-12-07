---
feladat: 272
cim: A döntésfájl tartalma szerint döntő lapgen-kapu: új helyőrző-döntés nem indít lapgen-tesztet
kod: DONTESFAJL_KAPU
tipus: feladat
fazis: folyamat
munka: folyamat
modell: sonnet
sav: SYSTEMS
allapot: lezarva
lezarva_osszegzes: a push_elott.py a döntésfájlt (B51) tartalom szerint nézi; az új, érvényes helyőrző-döntés nem kér lapgent (a #1074 diffjén mérve); code-review (4 nit) és egy független ellenőrzés (4 tétel) javítva; második ellenőrzés az integrátor döntésével nem fut
alap: 0c7cd0bb
merce_vakfolt: a kapu csak a lapgen B51-olvasójának (b51_dontesek) sorfelismerését követi; ha a lapgen a jövőben más módon olvasná a döntésfájlt, a regex-egyezést őrző teszt ezt nem látja
szerkeszto_szava: „Igen, készüljön” (2026-12-07, chat az integrátoron át; a kérdés: „Elkészítsük a döntésfájlt tartalom szerint néző kaput?”)
ad: a csak dokumentumot és új döntést (helyőrzővel) hozó PR push előtti kapuja nem futtatja a 18 perces lapgen-tesztsort, és nem kell a VPS-re vinni
kovetkezo: tesztek, push_elott, PR, független ellenőr
olvas: [eszkozok/push_elott.py, eszkozok/teszt_push_elott.py, eszkozok/lapgen/bemenet/alap.py, eszkozok/lapgen/regresszio.py, adat/lapgen_bemenetek.tsv]
ir: [eszkozok/push_elott.py, eszkozok/teszt_push_elott.py, naplok/F272_jelentes.md, F259_B51_DOKU_PUSH_BRIEF.md, dontesek/uj/f272-dontesfajl-kapu.md]
fugg: []
nem_fugg: [241, 270]
---

# F272_DONTESFAJL_KAPU_BRIEF.md — A döntésfájl tartalma szerint döntő lapgen-kapu

*FELADATOK #272 · Modell: sonnet · v1 · 2026.12.07 · teljes szint (2 kör; a `push_elott.py` nincs a könnyített listán)*

## 1. Cél
Mért (2026-12-07, az integrátor): 2026-11-30 óta a main 185 merge-éből 51 érint `dontesek/uj/`-t, ebből 18 csak dokumentumot; ezek mindegyikén a `push_elott.py` a döntésfájlt a lap bemenetének vette (B51), és a 18 perces lapgen-tesztsort kérte (a `--reszleges` sem kerülte el; eset: #1074). A lap a B51-ből csak a `b51_dontesek()` (`eszkozok/lapgen/bemenet/alap.py`) által felismert `| DT… |` sorok érvényességét, utódját és dátumát olvassa, és ebből is csak a hivatkozott, végleges számú döntésekét (konfig `DONTES_*`, a B46 farkának `DT\d+` számai, az utódláncon át); ugyanezt a hash-őr már kimondja (`regresszio.py`, N240). Az ágon felvett új döntés helyőrzővel (`DT-F<nn><betű>`) áll, a lapra nem kerülhet.

## 2. Hatókör
Benne: a `lap_erintes` (és hívói: `lapgen_teszt_kell`, `dokumentum_diff`, a `--gyors` ág) a B51 útvonalain (`DONTESEK.md`, `dontesek/uj/*.md`) tartalmi döntést hoz, ha az alap (merge-base) ismert: a fájl alap- és fejváltozatát a lapgen sorfelismerőjével bontja (`(érvényes, utód, dátum)` kulcsonként; az új fájl alapja üres), és a fájl csak akkor érinti a lapot, ha a változott kulcsok közt van végleges számú döntés (`DT\d+[a-z]{0,2}`, nem `DT-F…`), vagy olyan kulcs, amelyre bármely B51-fájl fejváltozatában utódként (`FELÜLÍRVA → …`) mutat egy sor, vagy az alapban már létező (módosult, törölt) sor, illetve új, de érvénytelen vagy utódos sor, mert a régi generátor a helyőrzőt is feloldja (F272.3, F272.5). Ismeretlen alap, olvashatatlan fájl, törölt vagy átnevezett B51-fájl: a mai viselkedés (érinti). A regexeket a `push_elott.py` nem másolja vakon: a teszt összeveti őket a `lapgen.bemenet.alap` `_DONTES_SOR_RX`, `_UTOD_RX` mintáival. A docstring 59. sora az új szabályra javul. Nincs benne: a lapgen fájljainak módosítása (a VPS-en futó F270 gazda fájljai), a `RESZLEGES_LEKEPEZES` és a CI változtatása; a #981 (draft, szintén a `push_elott.py`-t írja) összefésülése nem e feladaté.

## 3. Lépések
1. Kód + teszt a `teszt_push_elott.py`-ban: (a) csak új `DT-F…` sor egy új `dontesek/uj/*.md`-ben: nem érinti a lapot, és a csak-dokumentum diff `dokumentum_diff` szerint igaz; (b) a `DONTESEK.md` egy `DT272` sorának dátumváltozása: érinti; (c) egy `DT-F…` sor, amelyre egy másik sor `FELÜLÍRVA → DT-F…` utódként mutat: érinti; (d) alap nélkül: érinti (mai viselkedés); (e) regex-egyezés a lapgennel. A meglévő tesztek zöldek.
2. `python eszkozok/push_elott.py --gyors`, majd teljes kapu (a diff nem lapgen-függőség, lapgen-tesztsor nem fut); jelentés `naplok/F272_jelentes.md`; PR; független ellenőr (egy kör).

## 4. Elfogadási feltételek
- A #1074 diffjén (`1ca64f06^..1ca64f06`) a `lap_erintes` nem érint, a `dokumentum_diff` igaz (a jelentésben mért kimenettel).
- A jelentés első sora a szerkesztő szava és a mért eredmény. PR zöld CI-vel.

## 5. Döntésnapló
- 2026-12-07 (szerkesztő, az integrátor közvetítésével): „Igen, hozz javaslatot a kapura”, az ajánlásra: „Igen, készüljön”.
