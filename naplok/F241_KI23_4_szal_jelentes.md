# F241 KI23.4 — a Thayer-lista próbamásolaton (B szál, 2. pont)

**Hibajavítás (ok):** 3367; folt (kézi sor/kivétel): 15

**Mért lelet:** a 3367 csere elutasítás nélkül beíródik (a beírt állapoton a `teszt_adatmero.py` 1, a `teszt_elszamolas.py` 81 tétellel többet bukik az alapnál), az utómérés `RENDBEN`, az olvasó szövegében 0 romlott hely van. A „0 elutasított” feltétele: a beírás előtt fent van a `folt/elotte/15`, és a leendő napló lenyomata bekerült az `atemelt_naplok.tsv`-be. Nélkülük mind az 1071 átemelt sor elbukik (`atemelt_nincs_rogzitve`).

`scope=241 KI23.4, eldobható munkafa a VPS-en, alap: a gyűjtőág e303e18a7 feje | forras=naplok/BEOLVASZTAS/thayer/irhato_csereterv.tsv, folt/elotte/15, folt/01–14 | ts=2026-12-25`

**A független különbségi ellenőrzés** (5ed90c368, három eltérés, a beírást egyik sem akadályozza) mindhárom tétele javítva: az indok és a 19 hely, a négy lap névsora, a `forras_hash_14.tsv` G4404-sora. A 3367 csere bájtra ugyanaz maradt.

Gazda: claude-opus-5-6; a javítókört is ez a modell írta, alágens nélkül (az első foltok kódja: két claude-sonnet-5-6 alágens). Az ágon adattábla nem változott, valódi jegyzéksor nem készült.

## 1. A lista
| Mérce | Eredmény |
|---|---|
| csere / ebből átemelt / alaki / származtatott | 3367 / 1071 / 1891 / 313 |
| változott cella, elutasított sor | 2503, 0 |
| `forras_hash`-pótló sor | 14 |
| utómérés; Sefaria-archívum nélkül | mindkettő `RENDBEN` |
| szórendsor elfogadó vak ítélettel | 309-ből 309 |
| „[…]” sor, amelynek görög tanúversében a címszó áll | 10-ből 10 |
| név szerint nyitva | 95 (`nyitott_nev_szerint.tsv`: 75 csere, 19 hely, ahol a nyers lexikon szövege elveszett, és 1 angol oldali elírás), továbbá 346 üres zárójel (`ures_zarojel_nyitott.tsv`) |

## 2. A független kör hét eltérése
| Tétel | Állapot | Mi történt |
|---|---|---|
| 1. G1944 sz2 | javítva | „(Bölcs 3:12 (3:13); 14:8;”, az `EGYEB_ZART` listán is. Más ilyen hely nincs: a vak ítéletek közt ez az egy szól eltérő számozásról, és tartomány más sorból nem keletkezik |
| 2. G2899 sz2, G2882 sz2 | nyitva, név szerint | a „[…]” sor és a mondatuk lekerült. A nyers lexikon meg is mondja, mi esett ki: „Hem of Garment”, illetve „146 B.C.”, tehát nem igehely |
| 3. a 14 `forras_hash` | javítva | zárt lista a kódban, a pótló sort a lánc első felvétele írja a napló végére; a régi hash géppel áll elő; visszavonásnál a régi hash áll vissza; elutasító teszt a 15. sorra és az idegen régi hash-re (`test_zc13`) |
| 4. összetapadt magyar szavak | javítva | a hat szakasz kilenc szóköze a hash-pótlás előtt áll; a pótlás feltétele, hogy éljenek |
| 5. `regi_proba`, tanúk | javítva | 402 sor a `regi_proba_meres.tsv` mért sorára mutat; a 188 szórendsor a teljes verset idézi; minden héber betűcsere tanúja a jó szót igazolja (G0133: 3Móz 7:13, G3796: 1Móz 24:11, G5043: 2Kir 2:3); a zárójelsorok nem igazoló tétele törölve: hét helyett tíz ilyen sor volt, ezek átemelt sorok lettek |
| 6. a feltétel, az `osszesito.tsv` | javítva | a feltétel a „Mért lelet”-ben; az összesítő a mai kapuval újramérve (1071 sor, egységesen `atemelt_nincs_rogzitve`) |
| 7. latin műcím | javítva | G2532 „Quaest. Lucian” marad; a gépi szűrés még hármat talált: G0445 „comp. Demosthenes”, G2309 „ex Diodorus”, G4893 „jud. Thucydides” |

**A javítókör közben:**
- **G4404 sz2, javítva:** az angol beszúrás belsejében öt tapadás állt (pl. „πρωιMat”), a magyarban négy. A teljes listán más görög–latin tapadást a lista nem ír.
- **Üres zárójel, 12 hely, javítva:** a Jóel 2:28–32 utáni „()” „([…])” lett (24 sor). A beolvasztó a nyers `Thayer.lexicon`-ból maga ellenőrzi, hogy a hely ott is üres (`test_zc14`). A „kiesett egy igehely” mondatot ez a jel nem váltja ki; a G1510 cikkének végén a mondat a sz8 és a sz17 miatt áll.
- **358 vagy 12:** a Thayerben 358 üres zárójel áll 300 szakaszban, mindkét nyelven; ebből 12 a jóeli. A többi 346 név szerint nyitva marad a kiadás utánra.

## 3. A foltok (`naplok/BEOLVASZTAS/thayer/folt/`)
A beírás lépései a 3/b pontban állnak, a foltok tartalma itt.

| Folt | Tartalom |
|---|---|
| elotte/15 | a beolvasztó: `forras_hash`-pótlás zárt listából, az új zárt sorok, üres zárójelbe írt „[…]” |
| 01 | a lapgen Thayer-normalizálója és a `thayer_proba.py` az archívumba |
| 02 | a javítótábla 708 Thayer-sora kikerül |
| 03 | a 15 beszúrás `beolvasztva` állapotot kap, a G4404 szóközeivel; az indok 14 sornál megnevezi a hiányzó szöveget |
| 04 | SEMA és jegyzékek |
| 05–07, 11 | a versszámok külön táblája, a generátor és az újragenerált tábla: 609 sor változik |
| 08 | a cikk a Károli-számot írja, mellette a Thayerét (463 szakasz) |
| 09 | az olvasó nem nyeli el a „, 3Móz 13:17” alakú hivatkozást |
| 10 | „A […] helyen a forrásszövegből kiesett egy igehely.” a 70 szócikk végén, egyszer |
| 12 | a jegyzékteszt a `thayer` sorral |
| 13 | a hibaokok új számai (a névalak maradéka 13) |
| 14 | a hat nyitott szórendhely a számláló tesztjében |
| 16 | a lapgen három tesztje a beolvadt adaton (a teljes zárólista találta): a versszámtábla betöltője saját nevű függvény, a 15 beszúrás már a táblában áll |

- **Az új alapon** a 01. folt egy helyen nem ment fel tisztán (`eszkozok/beolvaszto/alaki_szabalyok.py`, fejlécszöveg); újra elkészült, a többi változatlanul felment.
- **A jegyzéksor nem lehet foltban:** a lenyomat a napló fejlécében álló alap-commitot is tartalmazza, ezért csak a valódi alapon számolható ki. Ezt a `jegyzeksor.py` végzi.

## 3/b. A beírás menete az egyetlen közös írónak (kapitányi döntések, 2026-12-25)

`scope=eldobható klón a VPS-en, a d5c88ee1f fáján, a lenti parancsok sorban | forras=~/wt-ki23-4-kor4/log, eszkozok/beolvaszto/README.md, jegyzeksor.py, hu_illeszt.py, minoseg.py | ts=2026-12-25`

**Sorrend a listák közt:** A (LSJ/LXX), aztán B (Thayer), aztán C (BDB). A 6. lépéstől (`hu_illeszt.py`, minőségőr) **egyszer** kell futni, az utolsó `adat/forditasok.tsv`-írás után: ha a C lista követi a Thayert, a 6–8. lépés a C utánra marad.

**Környezet:** Git Bash vagy Linux, a repó gyökerében, tiszta munkafán, a végleges gyűjtőfejből nyitott saját ágon. `T=naplok/BEOLVASZTAS/thayer`; `N=$T/naplo.tsv`. Tanúarchívum: `PARDES_TANU_BDB` (a VPS-en `~/tanu_archivum/pardes_tanu/bdb/api`). Gép: a nehéz futások a `python eszkozok/gepsor.py futtat --leiras "…" -- <parancs>` soron át. Commit-üzenet mindig UTF-8 fájlból: `git -c i18n.commitEncoding=UTF-8 commit -F <fájl>`.

**0. Előfeltétel: a 10. folt újrakészítése, majd a foltok próbája írás előtt.** A 10. folt a gyűjtőág `8a9bc1233` fejére 3 helyen nem megy fel (`eszkozok/lapgen/TERKEP.md` 112. sor, `eszkozok/lapgen/bemenet/kartya_lap.py` 125. és 987. sor): újrakészítendő a végleges gyűjtőfejen, a `takaritas` és a `hianyjel` egymás mellett marad. Ma nem készült újra, mert a gyűjtőágra még két PR megy. A 16. folt a 10. után épül, ezért 10 nélkül az is bukik (a régi alapon ugyanígy). A próba a munkafához nem nyúl:

```
export GIT_INDEX_FILE=$(mktemp -u); git read-tree HEAD
for f in $T/folt/elotte/15_*.patch $T/folt/[01]*.patch; do git apply --cached --whitespace=nowarn $f || echo "NEM MEGY FEL: $f"; done
rm -f "$GIT_INDEX_FILE"; unset GIT_INDEX_FILE
```

Megállás: bármely „NEM MEGY FEL” sor. Írni csak néma próba után szabad.

**1. A beolvasztó foltja** (commitot is készít): `git am --keep-cr $T/folt/elotte/15_*.patch`.

**2. Jegyzéksor.** Az `--alap` a 15. folt utáni `HEAD`, vagyis az a commit, amelyen a `thayer` adata még beírás előtti; a napló első sora és a jegyzék lenyomata ezt hordozza. A 3. lépésben betű szerint ugyanez az érték megy.

```
A=$(git rev-parse HEAD)
python $T/jegyzeksor.py --alap $A          # próba, kiírja a sort
python $T/jegyzeksor.py --alap $A --ir
```

**3. Beírás.**

```
python eszkozok/beolvaszto/beolvaszt.py beolvaszt $T/irhato_csereterv.tsv --lanc thayer --alap $A          # próba
python eszkozok/beolvaszto/beolvaszt.py beolvaszt $T/irhato_csereterv.tsv --lanc thayer --alap $A --ir
```

Elvárt: kilépési kód 0; `csere: 3367, visszavonás: 0, származtatott: 313, változott cella: 2503, elutasított: 0`.

**4. Utómérés és commit.**

```
python eszkozok/beolvaszto/beolvaszt.py utomeres $N                        # RENDBEN
python eszkozok/beolvaszto/beolvaszt.py utomeres $N --archivum-nelkul      # RENDBEN
git status --short                                                         # pontosan a négy fájl
git add adat/forditasok.tsv adat/thayer_szakaszok.tsv eszkozok/beolvaszto/atemelt_naplok.tsv $N
git -c i18n.commitEncoding=UTF-8 commit -F <üzenet: „F241-KI23.4: a Thayer-lista beírása, 3367 csere, 0 elutasított”>
```

**5. A többi folt** (mind commit): `git am --keep-cr $T/folt/[01]*.patch`. Ha megáll: `git am --abort`, és jelentés a kapitánynak; a 3–4. lépés commitja helyben marad, push nem megy.

**6. A magyar BDB-szakasztábla, egyszer, az utolsó `forditasok.tsv`-írás után.** A `--ts` a tábla akkori fejlécének napja (nem beégetett dátum: a BDB-lista más napot ír bele).

```
python eszkozok/ellenoriz.py                                               # előtte: 0 sértés
TS=$(head -1 adat/bdb_szakasz_hu.tsv | sed -n 's/.*--ts \([0-9-]*\).*/\1/p'); echo $TS      # nem lehet üres
python eszkozok/bdb_jelolt/hu_illeszt.py --ts $TS
git diff --numstat -- adat/bdb_szakasz_hu.tsv
```

Elvárt, ha a BDB-táblákba csak a B lista óta nem került más írás (csak a B lista ment be): `1	1	adat/bdb_szakasz_hu.tsv`; **minden más megállás**. Ha más lista is bement, az elvárt értéket annak a listának a jelentése adja. A szkript összevetés nélkül felülír, ezért ez a két ellenőrzés a védelem. Utána: `git add adat/bdb_szakasz_hu.tsv`, commit („F241-KI23.4: a BDB magyar szakasztábla fejléce az utolsó fordításírás után”).

**7. Minőségőr: mérés a régi alapon.** `python eszkozok/minoseg/minoseg.py ellenoriz --lanc thayer` (kilépési kód 1, ez várt). A csak B listával mért állapot a `23692f109` alaphoz: M1 OK; M2 HIBA (3: `adat/bdb_forras_jelolt.tsv`, `adat/szotar_hu_javitas.tsv`); M3 HIBA (1: görög 88,0299% -> 88,0255%); M4 HIBA (3: `bdb_pr`, `listak`, `thayer` vak mintája); M5 HIBA (3736, `adat/bdb_szakasz_hu.tsv`). A beírás nélküli `e303e18a7` fán M2, M5 és a `bdb_pr`, `listak` M4 ugyanígy bukik; a `thayer` része az `e303e18a7`-hez mérve (`--alap e303e18a7 --lanc thayer`): M1, M2, M5 OK, csak M3 és a `thayer` M4.

**8. Az új alap rögzítése, egyszer, minden lista után, tiszta, commitolt adaton.** Ez elfogadja a 7. lépés **összes** sérülését, ezért előbb a listát a fentivel kell összevetni.

```
python eszkozok/minoseg/minoseg.py rogzit --elfogad "F241 KI23 beírás: M3 a 15 Thayer-beszúrás (görög 88,0299% -> 88,0255%); M4 nincs vak_thayer.tsv, a lista vak ítéletei a naplok/BEOLVASZTAS/thayer/vak/ alatt; M2, M5 és a bdb_pr, listak vak mintája a 23692f109 alap óta örökölt, nem a Thayer-listáé"
git add naplok/MINOSEG_meres/alap.tsv
git -c i18n.commitEncoding=UTF-8 commit -F <üzenet: „F241-KI23: a minőségőr új alapja a beírás után, indokkal”>
python eszkozok/minoseg/minoseg.py ellenoriz --lanc thayer                 # M1–M5 OK
```

**Indok:** az M3 mércének nincs naplós kivétele, a csökkenés egyetlen mért oka a 15 beszúrás (90 görög szóból 75 ismert alak). **Figyelem:** az `--elfogad` az M4 hiányzó vak mintáit is elnyeli (nem készült ítélet hozzájuk ebben a körben). Más lista beírásával az indokot annak a jelentése egészíti ki. A próbán az utolsó `ellenoriz` MINŐSÉGŐR: OK (mind az öt mérce).

**9. A beírt állapot kapui** (push előtt, mind):

```
python eszkozok/beolvaszto/teszt_beolvaszto.py
python eszkozok/thayer_jelolt/forras_javit.py --ellenoriz
python naplok/BEOLVASZTAS/thayer/kapu_versszam.py --alap <a 4. lépés commitja>      # 609 sor
python eszkozok/teszt_futtat.py --diff origin/main
python eszkozok/push_elott.py --lepes E2-E39 --alap $(git merge-base e303e18a7 HEAD)
```

A `teszt_valtozaslista.py` újraépítése és a `teszt_osz_szamozas.py` a beírás után kimarad (8. pont). Az ismert, alapon is bukó tesztek a `ZAROLISTA.md` 3. pontjában. A `teszt_adatmero.py` és a `teszt_elszamolas.py` a beírt állapoton az alapnál TÖBBET bukik (5. pont, név szerint).

**Megállási feltételek egy helyen:** a 0. lépés bármely sora; jegyzéksor vagy beírás nem 0 kilépési kóddal; 0-tól eltérő `elutasított`; nem `RENDBEN` utómérés; a 4. lépésben a négytől eltérő fájlhalmaz; `git am` megállás; üres `TS` vagy az elvárttól eltérő `numstat`; a 7. lépésben M1-sérülés, a fentitől eltérő fájl az M2-ben vagy más M3-szám; a 8. lépés után bármely sérült mérce; az 5. pontban felsoroltakon túli új tesztbukás. Megállásnál nincs push, a commitok a saját ágon maradnak, a kapitány kapja a jelentést.

## 4. Az olvasói összevetés és a négy lap
`scope=17 220 magyar és 17 220 angol szakasz | forras=naplok/BEOLVASZTAS/thayer/osszevet_thayer.py | ts=2026-12-25`

- Romlott hely: 0. Minden jelzett hely rögzített döntéshez kötött, soronként az okkal.
- **A négy lap saját görög szavain nyitott hely: 4.** Három az ANTROP-001-en: G4151 sz13 és G4152 sz7 (üres zárójel, a nyers forrásban is üres), G4151 sz6 (a nyers lexikonból egy vessző hiányzik; a jelentés nem sérül). Egy a HAMART-001-en: G2671 sz2, az angol szakasz német „Verfiuchung” elírása (a magyarban a lista javítja). Az ISTENTISZT-001 és a TEREMT-001 saját szavain 0.
- A lapokon említett más szavakon 51 (`nyitott_negy_lap.tsv`): 43 üres zárójel, 1 elveszett lexikonhely és a korábbi 7.

## 5. Négy szám, minőségőr, tesztek
`scope=thayer lánc, a beírt és foltozott munkafa (VPS) | forras=teszt_azonossag.py --negy-szam thayer; minoseg.py ellenoriz --alap e303e18a7 --lanc thayer; az egyes tesztfájlok | ts=2026-12-25`

| Négy szám | Jó / mérhető | A maradék |
|---|---|---|
| angol | 517/656 | 139: az angolban változatlan névalak vagy héber szó (az angol szöveget nem magyarítjuk), pár változatlan hivatkozás |
| magyar | 3269/3269 | – |
| cikk (lap nélkül) | 3191/3238 | 47 hely a cikkben nem mérhető be, vagy a versszám kiírása változtat a szövegen |
| olvasó | 3228/3367 | ugyanaz a 139, mint az angolnál |

**A minőségőr, a Thayer része az alaphoz mérve** (a kiegészítő napló: `kieg_m1.tsv`, `kieg_m2.tsv`, `kieg_m3.tsv`, a `kieg_minosegor.py` írja, és minden kulcs változását a megnevezett okhoz méri):

| Mérce | Eredmény |
|---|---|
| M1 igazolt hely | OK; 1 naplózott ok: G1487 Filem 1:18, hamis hivatkozás szándékos megszűnése. Az igazolt helyek száma 55 489 → 55 501 |
| M2 bájtazonosság | OK; 1588 naplózott kulcs: javítótábla 708, beszúrások 15, versszámtábla 256, új átváltási tábla 609 |
| M3 arány | SÉRÜL: 88,0299% → 88,0255%. A mért ok a 15 beszúrás (90 görög szóból 75 ismert alak); nélkülük az arány pontosan a régi. A mércének nincs naplós kivétele: az új alapot a közös író rögzíti, `rogzit --elfogad` indokkal |
| M4 vak minta | SÉRÜL: a `vak_thayer.tsv` nem készült el (ez a kör nem kérte) |
| M5 szórend | OK |

**`teszt_adatmero.py` és `teszt_elszamolas.py`: az összes hibasor, alap és beírt állapot** (`scope=két külön klón, e303e18a7 és d5c88ee1f + a 3/b pont 1–8. lépése | forras=a két teszt teljes kimenete, E.jegyzek_hibak és E.visszaellenorzes teljes listája, VPS ~/wt-ki23-4-kor4/log | ts=2026-12-25`). **A két halmaz nem azonos; az alap hibái mind megvannak, és a beírt állapoton új is van:**

| Teszt | Alap | Beírt | Új, a listáé |
|---|---|---|---|
| `teszt_adatmero.py` | 460 eset, 14 bukás | 449 eset, 15 bukás | `naplok/ADATMERO_meres/osszesito.tsv: a commitolt sorok egyeznek az újraszámolttal (24 / 25)`: a 13–14. folt új `THAYER-TSV-SZOVEGVESZTES` oka (mért 0) nincs benne a commitolt táblában |
| `teszt_elszamolas.py` | 4 hibasor (teljesség 66, visszaellenőrzés 1789, `t1_d62`, `t6_azonos` KeyError) | 4 hibasor, ugyanaz a négy név (teljesség 68, visszaellenőrzés 1868) | 2 + 79 tétel, lent |

- **Teljesség, 2 új:** `nincs besorolva (új jelölt fájl)`: `naplok/BEOLVASZTAS/thayer/olvasoi_osszevetes.tsv` és `naplok/BEOLVASZTAS/thayer/zarolista_atnezett.tsv`.
- **Visszaellenőrzés, 79 új, mind egy alakú** (`eltér a javitoreteg … tárolt 'szotar_hu_javitas', újraszámolva ''`), mert a 02. folt a javítótábla Thayer-sorait kiveszi, a tárolt elszámolás pedig még rájuk mutat: `naplok/F241_EGYADAT_probahelyek.tsv` 1 sor (L10); `naplok/THAYER_DONTESEK/glossza.tsv` 23 sor (L4–L26); `naplok/THAYER_DONTESEK/kotott_sorrend.tsv` 55 sor (L4–L14, L16, L18–L26, L29–L39, L42, L43, L46–L59, L61–L64, L66–L68).
- Az adatmérőben a 11-gyel kevesebb eset oka: a referenciasorok közül 44-nek változott a bemenete (az alapon 34), és az élő számláló nélküli `THAYER-OCR` sorok ilyenkor csak kiíródnak.
- A javítás egyik helyen sem történt meg (a foltokhoz és az elszámoláshoz ez a kör nem nyúlt).

**Tesztek a beírt fán**
- **Zöld:** a beolvasztó mind a 136 tesztje; `teszt_valtozaslista`, `teszt_folt_szamlalo`, `teszt_bont`, `teszt_vers_jelentes`, `teszt_forditas_atkulcsol`, `teszt_hu_illeszt`, `teszt_thayer_versszam`, `teszt_ellenoriz_13`, `teszt_hibaok_szamlalo`, `teszt_thayer_hianyjel`, `teszt_thayer_hivatkozas`, `teszt_minoseg`, `teszt_folt_kapu`; `kapu_versszam.py --alap` (609 sor); `ellenoriz.py`: 0 sértés.
- **Zöld a 16. folttal:** `teszt_idezes`, `teszt_kartya`, `teszt_szerkezet`; nélküle a beírt fán buktak.
- **Zöld a `hu_illeszt.py` lépés után:** a `bdb_jelolt/teszt_bont`.
- **Bukik, az alapon is ugyanúgy:** `teszt_lanc` (17220 a várt 17219 helyett) és a zárólista 18 tesztfájlja, név szerint a `ZAROLISTA.md`-ben.
- **A beírás előtti listán zöld:** `teszt_valtozaslista` az újraépítéssel, `teszt_osz_szamozas`, `lista_feltetelek`.

## 6. A push előtti kapu
A diff alapja kétféle, `push_elott.py --lepes E2-E39`:
- **A célág alapjával** (`--alap e303e18a7`): 0 HIBA, kilépési kód 0 (az 5ed90c368 fejen, a VPS-en). A zárókör fejére ugyanez a lépés a push feltétele; az eredménye a KÉSZ-üzenetben áll.
- **Az origin/main alapjával:** két szabály bukik, mindkettő a gyűjtőág már meglévő diffjéből. Az én diffem a `naplok/BEOLVASZTAS/thayer/` és ez a jelentés.

> E16: „a PR erinti az ellenorzot (eszkozok/ellenoriz.py, eszkozok/ellenorzes/szabalyok.py, eszkozok/ellenorzes/tesztek/test_szabalyok.py), de a cim nem "[ELLENŐRZŐ]" elotagu” — hozta: 0f45c235b, d1f8d62dd, c9c581022, f1a790cda. PR nincs, ezért cím sincs.

> E56 F6: „ugyanez a diff írja a mérőt (eszkozok/ki16_szamlalo/adat.py) és a lapbemenetet (adat/bdb_szakasz_hu.tsv, adat/bdb_szakaszok.tsv): előbb a mérő, külön PR-ban” — hozta: b08b0ca22 (a mérő), 0de755e24 és 0f45c235b (az adat).

> E56 F1: „elavult a mérés: a mért fej (a5e02be) óta lapbemenet vagy mérő változott (adat/bdb_forras_javitas.tsv, adat/bdb_szakasz_hu.tsv, adat/bdb_szakaszok.tsv, …): újramérés kell” — hozta: 0de755e24, c89e60293, 0f45c235b.

> E56 F3: „nő a szám: a mérő az alap (479c336caf143ef139254fc098fc8f8fc068355f) óta változott, és nincs alap-újramérés (naplok/KI16_meres/lapmeres/alap_a5e02be_1ceae76.tsv): az alap száma az új mérővel nem ismert” — hozta: b08b0ca22.

A teljes zárólista kimenete és az értékelése: `naplok/BEOLVASZTAS/thayer/ZAROLISTA.md`.

Nem futott még: a teljes `push_elott.py`, a CI, a lapgenerálás (a próbalap-menet része), az olvasó tesztjei a beírt adatból épített adatbázison, `/code-review`.

## 7. Nyitott, a kiadás utánra (kapitányi döntés, 2026-12-25)
Ezek név szerint állnak a nyitott listákon, a kiadás utánra. Külön áll, és a beírás előtt a kapitányé: az 5. pont új tesztbukásai (javítás a foltban, vagy elfogadás névvel).
1. **G2899 sz2 és G2882 sz2:** a kiesett elem ismert (szótári címszó, évszám), a jóváhagyott mondat viszont csak igehelyre szól.
2. **A 14 beszúrásnál a nyers lexikon szövegéből is hiányzik.** A lexikon 19 helyén „<” jel után sima szöveg áll; a konverzió címkének vette és eldobta, a beszúrás ezért nem tartalmazza. Félrevezető: G3536 sz2, G0846 sz23, G3563 sz4; csonka: G4404 sz2. A pótláshoz új magyar fordítás kell.
3. **346 üres zárójel;** közte két hely az ANTROP-001 saját szaván: G4151 sz13 és G4152 sz7. A kapu a jóeli helyeken túl nem bővül.

4. **G2671 sz2, angol „Verfiuchung” elírás:** a német „Verfluchung” hibás alakja a `thayer_szakaszok.tsv`-ben bent marad; a magyar javítva. Angol csere a kiadás utánra (`nyitott_nev_szerint.tsv`, `ang-01`).

**A zárólista gyanúi:** 44 sor átnézve, okkal (`zarolista_atnezett.tsv`; a gazda átnézése, nem független ellenőrzés). A négy lap saját szavaira egy gyanú sem esik. A szűrő talált egy valódi hibát is: a G1586 sz2 szórendtanúja (1Móz 48:22) más szó volt; a tanúkeresés azóta szóhatárra kötött, az új tanú 1Sám 10:24.

## 8. Amit a közös írónak tudnia kell
- A naplónak és a foltoknak egy PR-ban kell bemenniük: a SEMA és az elszámolás a `thayer/naplo.tsv`-re hivatkozik.
- A beírás után a `thayer_szakaszok.tsv` nem generálható újra a nyers forrásból; a `bont.py` ezért nem írja felül.
- A `teszt_valtozaslista.py` újraépítési része és a `teszt_osz_szamozas.py` a beírás után kimarad, mert a bemenetük a beírás előtti tábla; a beírt állapotot az `utomeres`, a `kapu_versszam.py --alap` és a `versszam_tabla.py --ellenoriz` méri.
- A cikkben ki nem írható vagy kettőzve maradó számok: G1096 (Zsolt 68:23, két sor), G2620, G3863, G3886.
