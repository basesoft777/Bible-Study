# F241 KI23.4 — a Thayer-lista próbamásolaton (B szál, 2. pont)

> **Az érvényes lista 3414 csere, 2532 változott cella** (2026-12-26): `naplok/BEOLVASZTAS/thayer/JELENTES.md` 0. pont. Az alábbi 3369-es számok a 2026-12-25-i mérésé; a 3/b menet várt sora már az új.

**Hibajavítás (ok):** 3369; folt (kézi sor/kivétel): 16

**Mért lelet:** a 3369 csere (sha256 `ad9d1562631b02f1fc1bddaf3e05170ffed2e80ae5d989aff63cb3016b720881`) elutasítás nélkül beíródik (a beírt állapoton a 17. folttal a `teszt_adatmero.py` és a `teszt_elszamolas.py` pontosan az alap hibáit hozza; a minőségőr új alapja nem rögzíthető, amíg az eszköz nincs szűkítve; a teljes `push_elott.py` a beírt állapoton 5 lépésen bukik, ebből új az E51; az E5 és a `teszt_nyersjel_meres.py` azóta javítva), a kivett 720 javítósorból 0 hiányzik, az utómérés `RENDBEN`, az olvasó szövegében 0 romlott hely van. A „0 elutasított” feltétele: a beírás előtt fent van a `folt/elotte/15`, és a leendő napló lenyomata bekerült az `atemelt_naplok.tsv`-be. Nélkülük mind az 1071 átemelt sor elbukik (`atemelt_nincs_rogzitve`).

`scope=241 KI23.4, eldobható munkafa a VPS-en, alap: a gyűjtőág e303e18a7 feje | forras=naplok/BEOLVASZTAS/thayer/irhato_csereterv.tsv, folt/elotte/15, folt/01–14 | ts=2026-12-25`

**A független különbségi ellenőrzés** (5ed90c368, három eltérés, a beírást egyik sem akadályozza) mindhárom tétele javítva: az indok és a 19 hely, a négy lap névsora, a `forras_hash_14.tsv` G4404-sora. A 3367 csere bájtra ugyanaz maradt.

Gazda: claude-opus-5-6; a javítókört is ez a modell írta, alágens nélkül (az első foltok kódja: két claude-sonnet-5-6 alágens). Az ágon adattábla nem változott, valódi jegyzéksor nem készült.

## 1. A lista
| Mérce | Eredmény |
|---|---|
| csere / ebből átemelt / alaki / származtatott | 3369 / 1073 / 1891 / 313 |
| változott cella, elutasított sor | 2505, 0 |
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
| 17 | a mérőtáblák a beírt adaton: a `THAYER-TSV-SZOVEGVESZTES` ok mért sora, az elszámolás 79 sorának javítórétege (lent, 5. pont) |
| 16 | a lapgen három tesztje a beolvadt adaton (a teljes zárólista találta): a versszámtábla betöltője saját nevű függvény, a 15 beszúrás már a táblában áll |

- **Az új alapon** a 01. folt egy helyen nem ment fel tisztán (`eszkozok/beolvaszto/alaki_szabalyok.py`, fejlécszöveg); újra elkészült, a többi változatlanul felment.
- **A jegyzéksor nem lehet foltban:** a lenyomat a napló fejlécében álló alap-commitot is tartalmazza, ezért csak a valódi alapon számolható ki. Ezt a `jegyzeksor.py` végzi.

## 3/b. A beírás menete az egyetlen közös írónak (kapitányi döntések, 2026-12-25)

`scope=eldobható klón a VPS-en, a d5c88ee1f fáján, a lenti parancsok sorban | forras=~/wt-ki23-4-kor4/log, eszkozok/beolvaszto/README.md, jegyzeksor.py, hu_illeszt.py, minoseg.py | ts=2026-12-25`

**Sorrend a listák közt:** A (LSJ/LXX), aztán B (Thayer), aztán C (BDB). A 6. lépéstől (`hu_illeszt.py`, minőségőr) **egyszer** kell futni, az utolsó `adat/forditasok.tsv`-írás után: ha a C lista követi a Thayert, a 6–8. lépés a C utánra marad.

**Környezet:** Git Bash vagy Linux, a repó gyökerében, tiszta munkafán, a végleges gyűjtőfejből nyitott saját ágon. `T=naplok/BEOLVASZTAS/thayer`; `N=$T/naplo.tsv`. Tanúarchívum: `PARDES_TANU_BDB` (a VPS-en `~/tanu_archivum/pardes_tanu/bdb/api`). Gép: a nehéz futások a `python eszkozok/gepsor.py futtat --leiras "…" -- <parancs>` soron át. Commit-üzenet mindig UTF-8 fájlból: `git -c i18n.commitEncoding=UTF-8 commit -F <fájl>`.

**0. Előfeltétel: a 10. folt újrakészítése, majd a foltok próbája írás előtt.** A 10. folt a gyűjtőág `8a9bc1233` fejére 3 helyen nem megy fel (`eszkozok/lapgen/TERKEP.md` 112. sor, `eszkozok/lapgen/bemenet/kartya_lap.py` 125. és 987. sor): újrakészítendő a végleges gyűjtőfejen, a `takaritas` és a `hianyjel` egymás mellett marad. Ma nem készült újra, mert a gyűjtőágra még két PR megy. A 16. folt a 10. után épül, ezért 10 nélkül az is bukik (a régi alapon ugyanígy). A próba a munkafához nem nyúl: A gyűjtőág 2026-12-25-i fején (`df536849d`) a 10. és a 16. folt nem megy fel (kapitányi közlés); az újrakészítésük a #1524 sorsa után jön.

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

Elvárt: kilépési kód 0; `csere: 3414, visszavonás: 0, származtatott: 313, változott cella: 2532, elutasított: 0`.

**4. Utómérés és commit.**

```
python eszkozok/beolvaszto/beolvaszt.py utomeres $N                        # RENDBEN
python eszkozok/beolvaszto/beolvaszt.py utomeres $N --archivum-nelkul      # RENDBEN
git status --short                                                         # pontosan a négy fájl
git add adat/forditasok.tsv adat/thayer_szakaszok.tsv eszkozok/beolvaszto/atemelt_naplok.tsv $N
git -c i18n.commitEncoding=UTF-8 commit -F <üzenet: „F241-KI23.4: a Thayer-lista beírása, 3414 csere, 0 elutasított”>
```

**5. A többi folt** (mind commit; a 17. az elszámolás és az adatmérő tábláit igazítja: ha az A lista ezeket módosította, a 0. lépés próbája megáll, és a foltot az `f17_*.py` szkriptekkel újra elő kell állítani): `git am --keep-cr $T/folt/[01]*.patch`. Ha megáll: `git am --abort`, és jelentés a kapitánynak; a 3–4. lépés commitja helyben marad, push nem megy.

**6. A magyar BDB-szakasztábla, egyszer, az utolsó `forditasok.tsv`-írás után.** A `--ts` a tábla akkori fejlécének napja (nem beégetett dátum: a BDB-lista más napot ír bele).

```
python eszkozok/ellenoriz.py                                               # előtte: 0 sértés
TS=$(head -1 adat/bdb_szakasz_hu.tsv | sed -n 's/.*--ts \([0-9-]*\).*/\1/p'); echo $TS      # nem lehet üres
python eszkozok/bdb_jelolt/hu_illeszt.py --ts $TS
git diff --numstat -- adat/bdb_szakasz_hu.tsv
```

Elvárt, ha a BDB-táblákba csak a B lista óta nem került más írás (csak a B lista ment be): `1	1	adat/bdb_szakasz_hu.tsv`; **minden más megállás**. Ha más lista is bement, az elvárt értéket annak a listának a jelentése adja. A szkript összevetés nélkül felülír, ezért ez a két ellenőrzés a védelem. Utána: `git add adat/bdb_szakasz_hu.tsv`, commit („F241-KI23.4: a BDB magyar szakasztábla fejléce az utolsó fordításírás után”).

**7. Minőségőr: mérés a régi alapon.** `python eszkozok/minoseg/minoseg.py ellenoriz --lanc thayer` (kilépési kód 1, ez várt). A csak B listával mért állapot a `23692f109` alaphoz: M1 OK; M2 HIBA (3: `adat/bdb_forras_jelolt.tsv`, `adat/szotar_hu_javitas.tsv`); M3 HIBA (1: görög 88,0299% -> 88,0255%); M4 HIBA (3: `bdb_pr`, `listak`, `thayer` vak mintája); M5 HIBA (3736, `adat/bdb_szakasz_hu.tsv`). A beírás nélküli `e303e18a7` fán M2, M5 és a `bdb_pr`, `listak` M4 ugyanígy bukik; a `thayer` része az `e303e18a7`-hez mérve (`--alap e303e18a7 --lanc thayer`): M1, M2, M5 OK, csak M3 és a `thayer` M4.

**8. Megállás: a minőségőr eszközének szűkítése kell** (kapitányi döntés, 2026-12-25). Az új alapot a `rogzit --elfogad` írná, de az **minden** sérülést elfogad, a más láncok (`bdb_pr`, `listak`) hiányzó vak mintáját is, ezért nem futtatható. Szűkítő kapcsoló nincs. A módosítás helye: `eszkozok/minoseg/minoseg.py`, `rogzit()` (769. sortól): a `mind_meres(gy, regi, …, None)` hívás (776.) minden láncot mér, és a `--elfogad` (783., kapcsoló: 845.) a teljes mércelistát nyeli el; kell mellé, hogy mely mérce és mely lánc sérülése fogadható el (itt: `M3`, `thayer`), és minden más megállítson. A szűkítés után is marad a régi alaphoz (`23692f109`) örökölt M2, M5 és a `bdb_pr`, `listak` M4, amiről külön döntés kell. A minőségőr eszközét ez a kör nem írta át, az `adat`-oldali beírás ettől független. A szűkítés külön kis PR-ban készül a gyűjtőágra (kapitányi döntés, 2026-12-25; más végzi).

**8/b. Az öt számláló újramérése (E51), egyszer, az utolsó lista beírása után** (kapitányi döntés, 2026-12-25: most nem mérendő, mert a másik két lista is változtatja a számot). Az öt ok: `THAYER-FORRAS-OCR`, `THAYER-NEVALAK-ANGOL`, `THAYER-SZORA`, `THAYER-IDEZOJEL-ANGOL` (elavult mérés) és `THAYER-TSV-SZOVEGVESZTES` (még nincs mérése). Okonként a `szamlalo-ellenor` alágens mérőtáblát ír (`naplok/K54_meres/<OK>__<nap>.tsv`), majd:

```
python eszkozok/szamlalo_pontossag.py --futtat --ok <OK>                          # a számláló mai értéke
python eszkozok/szamlalo_pontossag.py --meres naplok/K54_meres/<OK>__<nap>.tsv --sor <OK>   # az `adat/szamlalo_meresek.tsv` sorába illő mezők
python eszkozok/szamlalo_pontossag.py --allapot                                   # mind az öt rendben
```

A mérőtáblának ugyanabban a PR-ban kell állnia (E51 diff-kapu). Addig az E51 bukása várt.

**9. A beírt állapot kapui** (push előtt, mind):

```
python eszkozok/beolvaszto/teszt_beolvaszto.py
python eszkozok/thayer_jelolt/forras_javit.py --ellenoriz
python naplok/BEOLVASZTAS/thayer/kivett_javitosorok.py --alap <az A commit>     # hiányzik 0, kilépési kód 0
python naplok/BEOLVASZTAS/thayer/teszt_kivett_javitosorok.py
python naplok/BEOLVASZTAS/thayer/kapu_versszam.py --alap <a 4. lépés commitja>      # 609 sor
python eszkozok/teszt_futtat.py --diff origin/main
python eszkozok/push_elott.py --lepes E2-E39 --alap $(git merge-base e303e18a7 HEAD)
```

A `teszt_valtozaslista.py` újraépítése és a `teszt_osz_szamozas.py` a beírás után kimarad (8. pont). Az ismert, alapon is bukó tesztek a `ZAROLISTA.md` 3. pontjában. A `teszt_adatmero.py` (14 bukás) és a `teszt_elszamolas.py` (4 hibasor) a beírt állapoton az alappal azonosat hoz (5. pont).

**Megállási feltételek egy helyen:** a 0. lépés bármely sora; jegyzéksor vagy beírás nem 0 kilépési kóddal; 0-tól eltérő `elutasított`; nem `RENDBEN` utómérés; a 4. lépésben a négytől eltérő fájlhalmaz; `git am` megállás; üres `TS` vagy az elvárttól eltérő `numstat`; a 7. lépésben M1-sérülés, a fentitől eltérő fájl az M2-ben vagy más M3-szám; a 8. lépés (a minőségőr új alapja nincs rögzítve); az alapon nem bukó teszt bukása (a ma ismert ilyenek az 5. pont kapu-táblázatában). Megállásnál nincs push, a commitok a saját ágon maradnak, a kapitány kapja a jelentést.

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
| M3 arány | SÉRÜL: 88,0299% → 88,0255%. A mért ok a 15 beszúrás (90 görög szóból 75 ismert alak); nélkülük az arány pontosan a régi. A mércének nincs naplós kivétele; az új alap nem rögzíthető, amíg az eszköz nincs szűkítve (3/b, 8. lépés) |
| M4 vak minta | SÉRÜL: a `vak_thayer.tsv` nem készült el (ez a kör nem kérte) |
| M5 szórend | OK |

**`teszt_adatmero.py` és `teszt_elszamolas.py`: az alap és a beírt állapot a 17. folttal** (`scope=két külön klón, e303e18a7 és a beírt, foltozott fa (6db37a9a4) | forras=a két teszt teljes kimenete, E.jegyzek_hibak és E.visszaellenorzes teljes listája, VPS ~/wt-ki23-4-kor4/log | ts=2026-12-25`). **Azonos halmaz:** adatmérő 14 = 14 bukás név szerint; elszámolás 4 = 4 hibasor, és a teljes lista (66 teljesség + 1789 visszaellenőrzés) soronként azonos.

A 17. folt előtt a beírt állapot 1 + 81 tétellel többet bukott; ezek oka és rendezése:

- **Adatmérő, 1:** a 13–14. folt új `THAYER-TSV-SZOVEGVESZTES` okának nem volt sora. A sor a mérő saját kimenetéből került be (mért 0; `f17_meroablak_sor.py`).
- **Elszámolás, 2 besorolatlan fájl:** `tablak.tsv`, `kizart`: az `olvasoi_osszevetes.tsv` generált ellenőrző kimenet, a `zarolista_atnezett.tsv` a zárólista 10–11. tételének bemenete; egyik sem javításítélet.
- **Elszámolás, 79 `javitoreteg`-eltérés:** elévült javítósor: a 02. folt a Thayer-sorokat a forrásszövegbe olvadtként kiveszi. **Mind a 79 visszavezetve** a csereterv sorára (`elszamolas_visszavezetes.tsv`: elszámolás-sor, `b78:<n>`, csereterv-sorszám; `f17_visszavezet.py`: a régi javítósor megfelel a tételnek, a hibás alak a beírás előtti cellában áll, a javított a beírtban). Visszavezethetetlen nincs. Egy sornál (G4337 sz6) a javított szakaszon belül egy idézőjel-csere is áll, ez a második csereterv-sora.
- **A várt érték következményei** (csak a 79 sor és az összesítő): 8 sor `hianyzo/reszben`-ből `hianyzo/nem_merheto` lett (a „J” réteget eddig a kivett javítósor adta; a rétegek nincsenek újramérve); a `kimaradt_de_bent` 469-ről 401-re esett (68 `eldontetlen` sor javítása a forrásszövegben áll, de a mérőnek már nincs hozzá javítórétege). A teszt és a kapu nem változott.

**A 8 `hianyzo/reszben` → `hianyzo/nem_merheto` sor** (`scope=sorok.tsv, a 17. folt | forras=a folt diffje és elszamolas_visszavezetes.tsv | ts=2026-12-25`). Mindnél ugyanaz az ok: az angol réteg „-” (magyar nyelvű javítás), a magyar, a cikk és az olvasó réteg „H” (a mérő kétesnek látja: a javított alak egy nyitó zárójellel rövidebb része a régi alaknak), a „J” réteget eddig egyedül a most kivett javítótábla-sor adta.

| Elszámolás-sor | Strong | Javítás | Csereterv-sor |
|---|---|---|---|
| `glossza.tsv` L10 | G0018 | „(ή, (roko” → „ή, (roko” | 636 |
| `glossza.tsv` L11 | G0020 | „(εως, ἡ (” → „εως, ἡ (” | 1827 |
| `glossza.tsv` L12 | G0026 | „(ης, ἡ, t” → „ης, ἡ, t” | 596 |
| `glossza.tsv` L16 | G0105 | „(οῦ, ὁ (m” → „οῦ, ὁ (m” | 1828 |
| `glossza.tsv` L19 | G0219 | „(ας, ἡ (ἀ” → „ας, ἡ (ἀ” | 2574 |
| `glossza.tsv` L20 | G0250 | „(ης, ἡ, (” → „ης, ἡ, (” | 2576 |
| `glossza.tsv` L23 | G0351 | „(εως, ἡ, vizsgá” → „εως, ἡ, vizsgá” | 2583 |
| `kotott_sorrend.tsv` L67 | G0240 | „(ου” → „ου” | 643 |

**Ellenőrzés nélkül marad-e hely:** az adat nem, a megjelenés igen. A nyolc csere értékét a `thayer` napló utómérése (a push-kapu adatvédelmi tesztjei közt is) folyamatosan őrzi. Azt viszont, hogy a javított alak a cikkben és az olvasóban jól jelenik meg, **az elszámolás ennél a nyolc helynél többé nem igazolja** (`nem_merheto`; az újramérés csak a `bevitt` sorokat nézi), és más gépi kapu erre a nyolc helyre nincs.

**A kivett javítósorok mérése** (`scope=a 02. és 03. folt által kivett/kikapcsolt Thayer-javítósorok a beírt, foltozott fán | forras=naplok/BEOLVASZTAS/thayer/kivett_javitosorok.py --alap e303e18a7, ellenpélda: teszt_kivett_javitosorok.py (4 eset) | ts=2026-12-25`):

| Tábla | Kivett | Megvan | Átírva (a lista döntése) | Hiányzik |
|---|---|---|---|---|
| `szotar_hu_javitas` | 705 | 555 | 150 | 0 |
| `thayer_forras_javitas` (beszúrások) | 15 | 15 | 0 | 0 |

- **Első mérés** (a mostani javítás előtt): 708 kivett, 5 hiányzó. Kettő (G2882 sz2, G2899 sz2, „, ;” → „;”) a listába került, mint a ma élő F0.70 sor átvétele. Három (G1105 sz2, G1188 sz2, G4750 sz3) nem vehető át egyszerűen: a vak ítélet a javított alakot elutasította, ezért a 02. folt ezt a három sort (és a `javitosor_ok` sorukat) bent hagyja.
- **A bent maradt három sort a lap nem alkalmazza** (a lapgen Thayer-javítóréteget nem olvas): a beírás után ennél a három helynél a javítás előtti alak jelenik meg, nem az, ami ma. Az adat a táblában megmarad. A számláló (`folt_szamlalo.thayer_hu`) sem alkalmazza őket (01. folt).
- **„Átírva”, 150:** a javítósor helyére a lista a saját, rögzített `b78:<n>` cseréjét írja (zömében „, […];” jel vagy pótolt igehely; G1944: „3:12 (3:13)”). A lista: a mérés `--lista` kimenete.
- A mérés a javítósorokat nézi; a lapgen kivett Thayer-normalizálója kód, nem javítósor, azt nem méri.

**A beírt állapoton lefutott még** (`scope=beírt, foltozott fa, 3369 csere | forras=VPS ~/wt-ki23-4-kor4/log/k8_*, k10_* | ts=2026-12-25`): `teszt_beolvaszto.py` 136 teszt, 0 hiba; `forras_javit.py --ellenoriz` azonos; `kapu_versszam.py` rendben; `ellenoriz.py` 0 sértés; `teszt_nyersjel_meres.py` zöld; `teszt_szotar_javitas`, `teszt_idezes`, `teszt_kartya`, `teszt_szerkezet`, `teszt_thayer_versszam`, `teszt_folt_szamlalo`, `teszt_hibaok_szamlalo`, `thayer_jelolt` és `bdb_jelolt` tesztek, `teszt_ellenoriz_13`, olvasó `teszt_thayer_*`, `teszt_minoseg`, `teszt_folt_kapu` zöld. `teszt_adatmero.py` 14 = 14 és `teszt_elszamolas.py` 4 = 4 hibasor az alappal. A négy szám (cikk, olvasó) mérése a 3367 soros listáról való, nem ismételtem meg.

**A teljes `push_elott.py` a beírt állapoton, egyszer** (`scope=a beírt, 17 folttal foltozott klón (6db37a9a4), alap e303e18a7, PR nélkül | forras=eszkozok/push_elott.py, VPS ~/wt-ki23-4-kor4/log/push_elott.log; az alap-összevetés ugyanott, az alap/ klónban | ts=2026-12-25`): **5 bukott lépés, a kapu szerint a push ebben az állapotban nem mehet.** A beírás előtti fán az E2–E39 korábban 0 HIBA volt (5ed90c368). A táblázat az E5 javítása előtti futás; utána új próbabeírás (7317ad4f1: 3367 csere, 0 elutasított, utómérés RENDBEN, `numstat` 1 1) és célzott E2–E39: az E5 eltűnt, E16, E51 (5), E56 maradt; `teszt_nyersjel_meres` 2 „,;”.

| Lépés | Bukás | Honnan |
|---|---|---|
| E2–E39, E51 (5) | `adat/szamlalo_meresek.tsv`: `THAYER-FORRAS-OCR` (mérés 1, ma 7), `THAYER-NEVALAK-ANGOL` (0, 13), `THAYER-SZORA` (0, 1), `THAYER-IDEZOJEL-ANGOL` (0, 41); `adat/hibaokok.tsv`: `THAYER-TSV-SZOVEGVESZTES` mérés nélkül | a beírás és a 13. folt; új számláló-mérés kell (adattábla, ez a kör nem írta) |
| E2–E39, E5 (1) | `eszkozok/beolvaszto/README.md`: törölt címsor „A Thayer-lánc teendői” | **javítva** a 01. foltban: a címsor marad, alatta egy sor (7317ad4f1); az új próbabeíráson nem jelentkezik |
| E2–E39, E56 (1) | `adat/lap_hibaszam.tsv`: elavult a lapok hibamérése | a beírás (lapbemenet változott); várt, a lapméréssel zárul |
| E2–E39, E16 (1) | a diff érinti az ellenőrzőt, a PR-cím „[ELLENŐRZŐ]” előtagot kíván | PR-cím |
| lapgen-tesztsor, 1272-ből 2 | `teszt_nyersjel_meres.py NyersjelMeres.test_gepi_tipusok_nullan`: 2 Thayer „,;” (G2882 sz2, G2899 sz2, a 7. pont nyitott tétele) | **javítva** (2 csere); az új próbabeíráson zöld |
| | `teszt_bemenet.py Gk03Pillanatkep.test_a_mai_pillanatkepek_atmennek` | az alapon ugyanígy |
| olvasó-tesztek | `teszt_angol_javitott`, `teszt_olvaso_szerver`, `teszt_szokartya_egyseges`, `teszt_tervor`, `teszt_tetelmerce` | az alapon ugyanazok a bukott tesztnevek |
| `teszt_akadaly_szemle.py` | `test_valodi_repo_latja_a_nagybetus_atadokat` | az alapon ugyanígy |
| olvasó bekötés-összevetés | nincs `pardes.db` | a klón környezete, mindkét fán |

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

Nem futott még (a teljes `push_elott.py` azóta lefutott, 5. pont): a CI, a lapgenerálás (a próbalap-menet része), az olvasó tesztjei a beírt adatból épített adatbázison, `/code-review`.

## 7. Nyitott, a kiadás utánra (kapitányi döntés, 2026-12-25)
Ezek név szerint állnak a nyitott listákon, a kiadás utánra. Külön áll, és a beírás PR-ja előtt rendezendő: a minőségőr eszközének szűkítése (3/b, 8. lépés) és az 5. pont kapu-táblázatának új bukásai.
1. **G2882 sz2 és G2899 sz2:** a kiesett elem (146 B.C.; „Hem of Garment”) mindkét nyelvben hiányzik, az angolban a „, ;” is marad. A magyar „,;”-t a lista a ma élő F0.70 javítósorból átveszi (kapitányi döntés, 2026-12-25).
1b. **G1105 sz2, G1188 sz2, G4750 sz3:** a ma élő javítósor alakját a vak ítélet elutasította; a sor a táblában marad, de a lap nem alkalmazza (5. pont).
2. **A 14 beszúrásnál a nyers lexikon szövegéből is hiányzik.** A lexikon 19 helyén „<” jel után sima szöveg áll; a konverzió címkének vette és eldobta, a beszúrás ezért nem tartalmazza. Félrevezető: G3536 sz2, G0846 sz23, G3563 sz4; csonka: G4404 sz2. A pótláshoz új magyar fordítás kell.
3. **346 üres zárójel;** közte két hely az ANTROP-001 saját szaván: G4151 sz13 és G4152 sz7. A kapu a jóeli helyeken túl nem bővül.

4. **G2671 sz2, angol „Verfiuchung” elírás:** a német „Verfluchung” hibás alakja a `thayer_szakaszok.tsv`-ben bent marad; a magyar javítva. Angol csere a kiadás utánra (`nyitott_nev_szerint.tsv`, `ang-01`). A szó a HAMART-001 lap saját szava (κατάρα). Magán a lapon (`lexikon/HAMART-001_TUDOMANYOS.md`, a G2671 szótári apparátusa) ma a „Verfiuchung” egyszer látszik, de a MAGYAR szövegben; ezt a csereterv javítja (a lap újragenerálása után tűnik el). Az angol szöveg a lapon nem áll; a lapról nyíló szónézet (`/szo/G2671`) angol és nyers Thayer-rétegében viszont látható marad (kódból és a nyers táblából megállapítva, megjelenítést nem futtattam).

**A zárólista gyanúi:** 44 sor átnézve, okkal (`zarolista_atnezett.tsv`; a gazda átnézése, nem független ellenőrzés). A négy lap saját szavaira egy gyanú sem esik. A szűrő talált egy valódi hibát is: a G1586 sz2 szórendtanúja (1Móz 48:22) más szó volt; a tanúkeresés azóta szóhatárra kötött, az új tanú 1Sám 10:24.

## 8. Amit a közös írónak tudnia kell
- A naplónak és a foltoknak egy PR-ban kell bemenniük: a SEMA és az elszámolás a `thayer/naplo.tsv`-re hivatkozik.
- A beírás után a `thayer_szakaszok.tsv` nem generálható újra a nyers forrásból; a `bont.py` ezért nem írja felül.
- A `teszt_valtozaslista.py` újraépítési része és a `teszt_osz_szamozas.py` a beírás után kimarad, mert a bemenetük a beírás előtti tábla; a beírt állapotot az `utomeres`, a `kapu_versszam.py --alap` és a `versszam_tabla.py --ellenoriz` méri.
- A cikkben ki nem írható vagy kettőzve maradó számok: G1096 (Zsolt 68:23, két sor), G2620, G3863, G3886.
