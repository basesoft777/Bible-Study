# A nyolcadik beírás: a két lap ismert hibái (F241-KI23.26, claude-opus-5-6, 2026-12-27)

**Mért lelet: a szerkesztő mind a 15 elfogadott pontja és a 12 technikai sor beírható: 61 csere és új sor (16 a beolvasztón át, 45 soros), 0 elutasított, három kódfolt; elfogadott szöveget nem kellett kihagyni. A hét beírás viszont ettől függetlenül két másik lapot megállít: a TEREMT-001 az adat-okok, az ALVIL-001 a jellista után nem generálható.**

`scope=NYITOTT_HELYEK 2026-12-26, 1–15. pont, 12 technikai sor | forras=eldobható klón: 99f624faf, a foltsor-ág 87adcb3b0, az adat-okok b282db156, a próza f8d33a9df | ts=2026-12-27` · Éles adat, kód, próza, sablon az ágon nem változott.

**Az összeillesztéskor (2026-12-27) három kapitányi döntéssel bővült** (DT-F241isme; a számok a bővítés utániak, ahol a lenti táblák még a régit mutatják, ez az irányadó):
- a H8104 Qal 1.b pótlása a szótári listán: `ismert_szotar` 16 → 27 csere, 8 → 10 cella, 0 elutasított; a két cella új szövege bájtra a jóváhagyott `olvasojelek/h8104_javaslat.tsv`-é (a készítő szkript méri);
- a két új ok angol címkéje a soros listán (K08, K13; a `kodkonyv_javaslat.tsv` megszűnt): `ismert_lap` 13 → 15 új sor, 14 → 15 fájl;
- a 138. sor szövege: „(a szó 2. szócikke a 2 közül)”;
- a kód- és a tesztfolt a négy bukó lapgen-teszttel: az altétel döntéskulcsa a bemeneti rétegben (`nave.py`), a `teszt_szocikkek.py` és a `teszt_dontes.py` várt értéke tételesen igazolva (a κατάρα a Gal 3:13-ban; a „föld gyásza” öt verse három ok alatt).
A várt táblalenyomat a futólap mappájában áll (`foproba/vart_allapot_futolap.tsv`); a `vart_allapot_ismert.tsv` a bővítés előtti állapoté.

## 1. Sorrend: két lépés
| Lépés | Hol | Miért ott |
|---|---|---|
| `ismert_szotar` | az `adatok` UTÁN, a `jeloles` ELŐTT | a szótári cellák régi alakja az adat-okok listája utáni; a jelölés a végleges szövegen számol |
| `ismert_lap` | a `proza` (`beir_proza.py`) UTÁN, a `zaras.py --ir` ELŐTT | a 10. pont a próza-lépés HM103 mondatát pontosítja; a 4. és a 13. pont az adat-okok sorait váltja; így az állításokat egyszer kell újraolvasni |

## 2. Parancsok (`I=naplok/BEOLVASZTAS/ismert`, a fa gyökeréből; `TS=2026-12-27`)
**`ismert_szotar`**
```
git apply $I/folt/00_beolvaszto_tbesg.patch            # külön kódcommit
A=$(git rev-parse HEAD)
python $I/szotar_keszit.py --gyoker .                  # csere: 27, cella: 10; a listafájl bájtra változatlan maradjon
python eszkozok/beolvaszto/beolvaszt.py beolvaszt $I/csere/ismert_szotar.tsv --lanc ismert_szotar --alap $A          # próba
python eszkozok/beolvaszto/beolvaszt.py beolvaszt $I/csere/ismert_szotar.tsv --lanc ismert_szotar --alap $A --ir
python $I/beir_ismert.py --lepes ismert_szotar --ir    # próba --ir nélkül
python eszkozok/bdb_jelolt/hu_illeszt.py --ts $TS; python eszkozok/olvaso_szerver/bdb_vers_jelentes.py --ts $TS
python naplok/BEOLVASZTAS/bdb_jel/regi_hash.py --gyoker .
```
**`ismert_lap`**
```
git apply $I/folt/01_kod.patch $I/folt/02_tesztek.patch
python $I/beir_ismert.py --lepes ismert_lap            # próba
python $I/beir_ismert.py --lepes ismert_lap --ir
python eszkozok/karoli_strong/egyesit.py --konyv Ézs --ellenoriz
python eszkozok/lapgen_terkep.py --ir
python naplok/KI16_8_ELOKESZITES/zaras.py --elfogad <a próza elfogadó fájlja + $I/proza_elfogad_ismert.txt>
```
Az `ismert_lap` kódja, tesztje és adata **egy commit**: külön-külön a sablon paraméterei nem illenek a kódhoz, és a generálás megáll. A `beir_ismert.py` a teljes régi sort keresi, sorszámot soha; egyetlen eltérésnél semmit nem ír.

## 3. Várt számok (mért)
| Mi | Várt |
|---|---|
| `ismert_szotar`, beolvasztó | csere: 16, változott cella: 8, elutasított: 0 |
| `ismert_szotar`, soros | csere: 2, új sor: 0, hiba: 0 |
| utómérés, visszajátszás a saját naplón | RENDBEN; EGYEZIK: 16 sor, 8 cella |
| `ismert_lap` | csere: 29, új sor: 13, mondat: 1, új fájl: 1, fájl: 14, hiba: 0 |
| jelölés az `ismert_szotar` után | 710 jel; 11 zárt sor; K1, K2, határkapu, öt szakasz rendben; tiltott oszlop 0 |
| táblalenyomat | `vart_allapot_ismert.tsv`; a `jeloles` sorai a `VART_ALLAPOT.tsv` öt sorát váltják |
| Károli–héber párok, Ézs | `egyesit.py` újraépítése a beírt táblákkal bájtra azonos (25 489 pár) |
| HAMART-001, 1.3 | 1 542 + 242 + 56 = 1 840, változatlan; az egyenkénti okok száma 28 → 29 |
| ISTENTISZT-001, 1.3 | 470 + 109 + 20 = 599, változatlan; az egyenkénti okok száma 12 → 13 |
| `ellenoriz.py` | a kimenet a lap-lista előtt és után azonos |

**Utómérés kell:** `ismert_szotar` (két módban), és a közös cellákat író naplók (`thayer`, `bdb_igehely`, `bdb_pr`, `ki23_7j`, `ki16_7`); a `jeloles` lépés utómérendő listájára (`lancok.tsv`) az `ismert_szotar` is felkerül. A minőségőr az új láncból vak mintát kér; a `szotar_szakasz_cimke.tsv` két sora naplón kívül változik, ezért a `kieg_ir.py` hívása is kell rá.

## 4. Pontonként
| Pont | Hol | Megjegyzés |
|---|---|---|
| 1. | három sablonsor | a mondat eredeti vége („, a nyelvtani alakokkal és az igehelyekkel”, ill. „, a görög alakokkal, a klasszikus párhuzamokkal és az igehelyekkel”) az új szöveg után nem maradhat meg; kimaradt, a „motívum igehelyei kiemelve szerepelnek” önálló mondat lett |
| 2., 9., 14. | `motivum_kapcsolatok`, `elofordulasok`, `kapcsolatok` | – |
| 3. | három sablonsor | mind a 20 sorra igaz: λύπη, ἄκανθα, γῆ (8), ἁμαρτάνω, πονηρός, ἀνομία (4), ἀδικία, ἀσέβεια (2), ἀδικέω; egyik sem a διαφθείρω, ἐπικατάρατος, κατάρα, φθείρω, φθορά |
| 4. | négy sablonsor | a 2026-12-21-én elfogadott mondatot váltja |
| 5. | új sablonsor, névtábla-sor, kód | csak a HAMART-001 lapján |
| 6. | `motivumok.tsv`, `elofordulasok.tsv` | külön döntéssor (DT938); a határszöveg máshol nem áll. A `motivumok/HAMART-001.md` 27. és 157. sora a királyi földvesztést a szövetség megszegésével zárja ki: a kivétel nem mond ellent, mert az ottani indok második fele („nem a Genezis láncát hozza vissza”) az Ézs 24:5-6-ra nem áll. Angol: lent |
| 7. | `jeloltek`, új minta a meglévő „csak tematikus párhuzam, lexikai kapcsolat nélkül” okhoz | a közös kép a föld megnyíló szája, a lánc egyik szava sem áll a versben; 14 → 13 és 3 → 4 vers |
| 8. | új ok | az ok és a meglévő indok kezdete hasonló, a cellában egymás után áll |
| 10. | `motivumok/HAMART-001.md`, a próza listája | a 2026-12-24-én elfogadott mondatot váltja; az ISTENTISZT-001 testvérmondata marad |
| 11. | két szakaszcímke, kód | az 1Móz 6:12: „Niph'al — megromlik, tönkremegy; Hiph'il 2 — erkölcsileg megront, romlottan cselekszik”; a szabály a kilenc motívumban csak ezt az egy helyet érinti |
| 12. | egy döntéssor, két sor kód | adatból, kód nélkül csak a forrástábla sorának törlésével ment volna; a téma verssorában az 1Móz 6:17 marad |
| 13. | négy `jeloltek`-sor, új ok | névadás 2, előzmény 4; az összegek egyeznek |
| 15. | új sablonsor, kód | csak szócikkcím előtt; a „nem szerepel teológiai szócikk” mondat változatlan |
| 16. sor | kód | κατάρα: 2 hely; „1 helyen egy jelentés, 1 helyen több lehetséges jelentés” (UBS: Gal 3:13); más motívumban egyetlen görög szó száma sem változik |
| 25. sor | beolvasztó | a `szotar=TBESG` kulcshoz a 00. folt kell: soros csere után minden `forditasok.tsv`-lánc visszajátszása bukik (mért) |
| 27. sor | két `jeloltek`-sor, egy minta | az Ef 2:3 idézete is szó szerinti |
| 128. sor | javító válaszfájl, öt táblasor | a „segítségül” 23 → 24 pár a teljes Ószövetségben; hogy a lap 17-et ír, csak a kész lap igazolja |
| 135. sor | kód | minden lap vázlatsora teljes szóval végződik |
| 138. sor | sablonsor, kód | a sorban két sorszám áll, ezért a második: „(a szó 2. szócikke a 2 közül)” (elfogadva, DT-F241isme) |
| 149. sor | beolvasztó | a két tanú (LSJ, BDB) a „Xenophón, Cyr.” műcím-rövidítést igazolja, nem ezt a mondatot |
| 58., 155., 191., 193., 195. sor | beolvasztó | angol és magyar cella együtt |

## 5. Ütközés a többi listával
| Hely | Melyik listával közös | Feloldás |
|---|---|---|
| H8034/9, H7121/14, H2403 teljes cella | C, jellista, adat-okok | a régi alak az adat-okok utáni; `cella_hash` őrzi |
| G1941 sz7 | B | ugyanaz |
| `s4.p6.szo.nincs_par*` (4), az okok 5. és 127. sora, a Hós 10:5 csoportja | adat-okok (`pr1355_atvitel.tsv`) | a mi régi alakunk az ő új alakja |
| HM103; `javasolt_mondatok.tsv`, `allitasok.tsv` | próza | az `ismert_lap` után a `proza` lépés bemenet-ellenőrzése már nem egyezne: a próza írása nem futtatható újra |
| `teszt_f280_g1.py`, `teszt_kartya.py` | a foltsor tesztfoltjai | a 02. folt az ő állapotukra készült |

## 6. Mely más lapok változnak
- **1. és 15. pont, 135. sor:** minden lap (szócikk-bevezető, felirat, teológiai sorok, vázlatsorok).
- **3. és 4. pont:** a TEREMT-002 (bóhú, tóhú mondata; az összesítő sor). A TEREMT-001-en és az ANTROP-001-en egyik sem áll: a szavaiknak van újszövetségi párja.
- **138. sor:** ANTROP-001 (a חַי két arámi szócikke). **25. sor:** minden lap, ahol a γῆ buboréka áll.
- A TEREMT-001 és az ANTROP-001 megváltozó mondatai közül hamisat nem találtam (modellszinten, kész lap nélkül).

## 7. Nyitva
1. **A TEREMT-001 és az ALVIL-001 a hét beírás után nem generálható** (a mi listánktól függetlenül; a `99f624faf`-en mindkettő jó). TEREMT-001: „B06: 1Kir 4:29: a csoport 7 versének taglistája nem igazolja a számot”, az `adatok` lépés óta. ALVIL-001: „a pozíció (1368) jelölés belsejébe esik (mark_nyit)”, a jellista (`ki23_7j`) óta. A main nézetgenerálása ezeken megállna.
2. **Új, nem javított hiba, látszik a lapon:** a 4.9 héber soraiban a „{n} helyhez a szótár nem rendel jelentést” hamis ott, ahol a szó más kulcsszó sorában áll (pl. árar, 1Móz 3:17 és 5:29: az UBS ad jelentést). A görög szónál ezt a 16. sor kódja megoldja; a héberre egy feltétel elhagyása lenne.
3. **Angol szöveg:** a két új ok angol címkéje jóváhagyva (DT-F241isme), a soros listán áll. A `nyilt_angol.tsv` elavult cellái 287 → 290; a HAMART-001 negatív kritériumáé már előtte elavult volt, az Ézs 24:5-6 szövegének nincs angol cellája; az export az elavultat üresen hagyja.
4. **Újraolvasás:** a 11 mondatot, amelynek a forrássorát ez a beírás változtatta meg, elolvastam, igaz (`proza_elfogad_ismert.txt`); a többi 52 a próza gazdájáé.
5. A kimaradó helyek: `KIADAS_UTAN.tsv`.

## 8. Próba
Eldobható helyi klón, a teljes lánc: a `szaraz_futas.sh` lépései a Károli-hálóval és a prózával, minden lépés után a `VART_ALLAPOT.tsv`-vel 17/17 egyezéssel (a, b, c, jel1, okok, jeloles). Négy adatfoltot (C javítósorok, címke, H0558, H7235) a futólap `sorfolt.py`-ja vitt fel, mert a `felrak.py` a Windows-gépen ütközést jelzett. Utána a két új lépés és a jelölés. **Tesztek a végállapoton:** a beolvasztó 145 tesztje zöld; az új `teszt_f241_ki23_26_ismert.py` 7/7; a kész lapot nem generáló lapgen-tesztekben és hét további tesztfájlban új bukás nincs (a meglévők a lista előtt is buktak: `teszt_bdb_zaras.py` 6, `teszt_szakasz_cimke_levezet.py` 2, `teszt_kesz_lap_hamart.py` 3). **Nem futott:** lapgenerálás és az azt hívó tesztek, a teljes utómérés, a minőségőr, a teljes kapu; a foltsor-ág 87adcb3b0 utáni öt commitjára a foltok nincsenek kipróbálva.
