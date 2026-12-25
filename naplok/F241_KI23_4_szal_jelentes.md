# F241 KI23.4 — a Thayer-lista próbamásolaton (B szál, 2. pont)

**Hibajavítás (ok):** 3367; folt (kézi sor/kivétel): 15

**Mért lelet:** a 3367 csere elutasítás nélkül beíródik, az utómérés `RENDBEN`, az olvasó szövegében 0 romlott hely van. A „0 elutasított” feltétele: a beírás előtt fent van a `folt/elotte/15`, és a leendő napló lenyomata bekerült az `atemelt_naplok.tsv`-be. Nélkülük mind az 1071 átemelt sor elbukik (`atemelt_nincs_rogzitve`).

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
| név szerint nyitva | 94 (`nyitott_nev_szerint.tsv`: 75 csere és 19 hely, ahol a nyers lexikon szövege elveszett), továbbá 346 üres zárójel (`ures_zarojel_nyitott.tsv`) |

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
Sorrend: (1) `git am --keep-cr folt/elotte/15_*.patch`; (2) `python naplok/BEOLVASZTAS/thayer/jegyzeksor.py --alap <commit> --ir`; (3) beírás, utómérés, commit; (4) `git am --keep-cr folt/*.patch`; (5) `python eszkozok/bdb_jelolt/hu_illeszt.py --ts 2026-12-24`, mert a `bdb_szakasz_hu.tsv` fejléce a `forditasok.tsv` lenyomatát hordozza.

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

## 4. Az olvasói összevetés és a négy lap
`scope=17 220 magyar és 17 220 angol szakasz | forras=naplok/BEOLVASZTAS/thayer/osszevet_thayer.py | ts=2026-12-25`

- Romlott hely: 0. Minden jelzett hely rögzített döntéshez kötött, soronként az okkal.
- **A négy lap saját görög szavain nyitott hely: 3,** mind az ANTROP-001-en: G4151 sz13 és G4152 sz7 (üres zárójel, a nyers forrásban is üres), G4151 sz6 (a nyers lexikonból egy vessző hiányzik; a jelentés nem sérül). A HAMART-001, az ISTENTISZT-001 és a TEREMT-001 saját szavain 0.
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
Eldöntendő kérdés a beíráshoz nincs; ezek név szerint állnak a nyitott listákon.
1. **G2899 sz2 és G2882 sz2:** a kiesett elem ismert (szótári címszó, évszám), a jóváhagyott mondat viszont csak igehelyre szól.
2. **A 14 beszúrásnál a nyers lexikon szövegéből is hiányzik.** A lexikon 19 helyén „<” jel után sima szöveg áll; a konverzió címkének vette és eldobta, a beszúrás ezért nem tartalmazza. Félrevezető: G3536 sz2, G0846 sz23, G3563 sz4; csonka: G4404 sz2. A pótláshoz új magyar fordítás kell.
3. **346 üres zárójel;** közte két hely az ANTROP-001 saját szaván: G4151 sz13 és G4152 sz7. A kapu a jóeli helyeken túl nem bővül.

**A zárólista gyanúi:** 44 sor átnézve, okkal (`zarolista_atnezett.tsv`; a gazda átnézése, nem független ellenőrzés). A négy lap saját szavaira egy gyanú sem esik. A szűrő talált egy valódi hibát is: a G1586 sz2 szórendtanúja (1Móz 48:22) más szó volt; a tanúkeresés azóta szóhatárra kötött, az új tanú 1Sám 10:24.

## 8. Amit a közös írónak tudnia kell
- A naplónak és a foltoknak egy PR-ban kell bemenniük: a SEMA és az elszámolás a `thayer/naplo.tsv`-re hivatkozik.
- A beírás után a `thayer_szakaszok.tsv` nem generálható újra a nyers forrásból; a `bont.py` ezért nem írja felül.
- A `teszt_valtozaslista.py` újraépítési része és a `teszt_osz_szamozas.py` a beírás után kimarad, mert a bemenetük a beírás előtti tábla; a beírt állapotot az `utomeres`, a `kapu_versszam.py --alap` és a `versszam_tabla.py --ellenoriz` méri.
- A cikkben ki nem írható vagy kettőzve maradó számok: G1096 (Zsolt 68:23, két sor), G2620, G3863, G3886.
