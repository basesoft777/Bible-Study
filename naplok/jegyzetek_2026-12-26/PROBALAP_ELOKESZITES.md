*Másolat a kapitányi jegyzetmappából, 2026-12-26 (F241). A gyűjtőágon élő döntéshelyőrzők kötőjel nélkül, „DT/F…” alakban állnak, hogy a számkiosztás ne írja át őket; más nem változott.*

# Próbalap-menet előkészítése (F241) — A + C kész, a B helye áll (2026-12-25, claude-opus-5-6)

**Mért lelet:** a HAMART-001 és az ISTENTISZT-001 próbalapja az A és a C listával elkészült; 0 elutasított sor, minden utómérés RENDBEN. A két lista a két lapon együtt 31 helyen változtat (19 és 12). A menet egészben kb. 24 perc tiszta gépidő; a sorban állás ennél hosszabb volt.

**Ez próba, nem végleges eredmény:** az A és a C végleges feje és a B lista még hiányzik. Éles adat nem változott, push nem volt.

## 1. Mi hol van (VPS, `~/probalap/`)
| Út | Mi |
|---|---|
| `ac/lap_uj/lexikon/<LAP>_TUDOMANYOS.md` | a két próbalap (A + C + a KI25.1 két mondata) |
| `ac/lap_alap/lexikon/` | ugyanaz a generátor és ág, listák nélkül |
| `ac/lap_main/` | a mainen álló lap (679aa8a8a) |
| `ac/<LAP>_elteres_alap.md`, `_elteres_main.md` | szakaszonkénti eltéréslista: a listák hatása; a mainhez képest minden |
| `ac/illesztett/`, `ac/illesztes.tsv` | az egymásra illesztett 14 folt; foltonként egy sor: eredeti, sha1, mi változott, miért |
| `ac/fa` | a beírt, eldobható klón (külön commit az A és a C után; a push címe tiltva) |
| `ac/naplo/`, `ac/allapot.tsv`, `ac/fejek.tsv` | lépésnaplók, idők, fejek |
| `probalap.py`, `illeszt.py`, `feloldas/`, `osszevet.py`, `jegyzek.py`, `helyor.sh`, `szaraz.py`, `maradek_teszt.sh` | a szkriptek |

Fejek: gyűjtő e303e18a7, A 34d436c13, C 2ae57d98d, KI25.1 20128d156. Az öt ág ütközés nélkül olvad össze.

## 2. Újrafuttatás a végleges fejekkel
**Előbb mentsd el a mostani lapokat, ha még kellenek: az `--elolrol` a `MAPPA` egészét törli.** Új klón helyett ugyanazt a mappát használd.

```
cd ~/probalap
cp -r ac/lap_uj lapok_ac_2ae57d98d; cp ac/*_elteres_*.md ac/illesztes.tsv lapok_ac_2ae57d98d/
P=~/Bible-Study/.venv/bin/python
$P probalap.py --munka ~/probalap/ac --elolrol --gyujto <FEJ> --a <FEJ> --b <FEJ> --c <FEJ> --ki25 <FEJ> --meddig klon
$P szaraz.py ac/fa ac/szaraz          # csak az illesztés próbája, kb. 1 perc; ismeretlen ütközést itt mutat meg
setsid nohup $P probalap.py --munka ~/probalap/ac --gyujto … --a … --b … --c … --ki25 … --b-vart <csere>/<cella> > ac.log 2>&1 < /dev/null &
setsid nohup bash helyor.sh > /dev/null 2>&1 < /dev/null &     # 4 GB szabad hely alatt csak ezt a menetet állítja le
```
- A fej ágnév, vagy olyan commit, amely a VPS-en már megvan. A fejeket mindkét hívásban azonosan kell írni.
- A `--b-vart` a B jelentésének száma; eltérésnél megáll.
- Megállás után ugyanaz a hívás `--elolrol` nélkül az utolsó kész lépéstől folytatja. Részleges lap: `--kihagy a|b|c`.
- Sorrend: klon → alaplap → A → B → C → lap → osszevet → teszt.

**A B lépése kódban kész, de egyszer sem futott:** előfolt (`folt/elotte/`) → lenyomat → jegyzéksor → csere → két utómérés → a 01–14. folt → utómérés → a B saját ellenőrzői. A `jegyzek.py` a B-javító ideiglenes mappájából való másolat (12-25, 01:08); a B végleges változatával össze kell vetni. A helyi, fel nem töltött B-állapot 15-ös és 01-es foltja a gyűjtőágra közvetlenül nem illett; ott az illesztőre és várhatóan új feloldásra lesz szükség. A `TERKEP.md` generált: a folt helyett a saját generátora írja újra.

## 3. Mért számok
| Lépés | Eredmény |
|---|---|
| A, LSJ | 254 csere, 652 kiürítés, 0 elutasított |
| A, LXX | 89 csere, 0 elutasított |
| A, többi | Károli-kereszthivatkozás, versmegfeleltetés: a vezérszkript „KÉSZ: a beírás és a gépi ellenőrzés rendben” |
| C | 10 094 csere, 2867 származtatott, 7851 változott cella, 0 elutasított; utómérés archívummal és nélküle RENDBEN |
| Beolvasztó tesztjei a beírt fán | 139 teszt, 0 hiba |
| Hibafajta-kapu | HAMART-001 4, ISTENTISZT-001 3 találat; a listák nélküli alaplapon is ugyanennyi |
| Eltérés, listák hatása | HAMART-001 19 hely, ISTENTISZT-001 12 hely; csak a 4.H2 és a 6. szakaszban |
| Eltérés, a mainhez | HAMART-001 2334, ISTENTISZT-001 1398 hely: a lap szerkezete is más, ezért ezt a listát keresésre használd, ne végigolvasásra |

**Futásidő** (tiszta idő, a gépsor naplójából): klón 15 mp; alaplap 97; A 386; C összesen 615 (csere 257, magyar illesztés 14, versjelentés 65, két utómérés 279); két lap 106; beolvasztó-teszt 221. Sorban állás ebben a futásban: 51 perc.

**Hely:** a menet 1,65 GB, ebből a klón szinte az egész. A B-vel becslésem szerint 1,8 GB. A 4 GB-os tartalékkal együtt induláskor kb. 6 GB szabad hely kell, ha a mappa nincs meg, és kb. 4,5 GB, ha a mostanit használja újra.

## 4. Az illesztés
14 foltból 11 változatlanul ment fel, 3-at kellett illeszteni:
| Folt | Ütközés | Megoldás |
|---|---|---|
| A `a_sornaplok` | a #1514 ugyanazt a kötelezőteszt-listát bővítette | mindkét új teszt benne van |
| C `mert_tanuk` | az A PERSEUS_XML sora ugyanott | soronként kulcsolva, minden sor megmaradt |
| C `beolvaszt_egyenkent` | a `test_y4` elvárása az A-ban és a C-ben más | kapitányi döntés szerint: név szerinti felsorolás és ellenpéldák |

**A `test_y4` döntése és amit ellenőriztem:**
- A beolvasztó kódja soronként is csak BDB-cellára engedi a magyar mért tanút: `mert_baj`, „csak a BDB magyar celláján tanú”.
- Az ellenpéldák (ismeretlen `_HU` név; a PERSEUS_XML más táblán; az öt név más mezőn és más táblán) bent vannak, és a teszt zöld. A „más tábla” a SECE és a fordítástábla: az angol BDB-szakasztáblán a mai szabály névtől függetlenül enged, ezt nem szűkítettem.
- Négy név a hibafajtán mérve 98% fölött van: SEFARIA_BDB_SZOREND_HU 99,7; BDB_VERS_SZOREND_HU 99,6; SEFARIA_BDB_BETU_HU 99,9; BDB_VERS_BETU_HU 99,8. A két betűcsere-tanú vak mintája 50 alatti (17 és 1): ezt a D95 engedi.
- **BDB_VERS_IGEHELY_HU: 57/59 = 96,6%, a 98% alatt.** A D86 és a D96 név szerinti szerkesztői szava miatt vettem fel; a kód is csak a zárt lista 54 sorát engedi. A két döntés az igehelyeket nevezi meg, a magyar cellát külön nem mondja ki, és a `_HU` sorokhoz külön mérés nem készült. **Kérem a megerősítést.**
- Nem a teszt, hanem a beolvasztó betöltője továbbra is a „_HU” végződésre enged (azonos mérésű angol pár kell hozzá). Kódhoz nem nyúltam.

Az illesztés ismételhető: a két C-fejen ugyanaz a feloldás ment. Ha egy fej az ütköző részt átírja, a menet ismeretlen ütközéssel megáll.

## 5. Megakadások és nyitott pontok
1. **Saját hibám, javítva:** az illesztő a `diff --git` fejléc nélküli `tilto_lekerult.patch`-et üresnek vette, és „változatlan”-ként átengedte; emiatt állt meg kétszer a C a H0220 tiltósorán. A lista ezen a ponton jó. Most minden üres vagy ismeretlen szerkezetű folt megállít.
2. **Hely:** a szabad hely 3983 MB-ra csökkent (nem a menettől), a helyőr ekkor leállította a teszt lépést. **Nem futott a C beírása után:** `teszt_sornaplok` (az A beírása után zöld volt), `teszt_versmegf_javitas`, `teszt_szotar_kisero`. Pótlás, ha van 4,3 GB: `bash ~/probalap/maradek_teszt.sh`.
3. **G1941 (ISTENTISZT-001):** a DT/F241kaa (gyűjtőági helyőrző) által elfogadott új LSJ-mondat a próbalapon nem jelenik meg. Az a régi generátor mondata; a mostani lapon listával és lista nélkül is ugyanaz a mondat áll, amely csak a καλέω szócikkét említi. Az olvasó feladatában név szerint szerepel.
4. **A C lista tartalma még változik:** 57 angol és 57 magyar szórendcsere elhagyja a kihagyásjelet (a C-gazda átadója szerint), a KI23.7 jelei nincsenek benne.
5. **Nem futott és nincs ellenőrizve:** `visszajatszas`, minőségőr, négy szám, lapgen-tesztsor, teljes kapu; az illesztett foltok független ellenőrzése; a lapok tartalma (olvasást nem végeztem).

## 6. A két olvasó feladatszövege (laponként egy friss Opus; csak `<LAP>` és `<MAPPA>` cserélendő)

> Feladat (F241, próbalap-olvasás, `<LAP>`). alap: a szerkesztő, 2026-12-24: „Nem kellene egy probalap olvasás? Ne legyen kesőbb nagyobb meglepetés”, a javaslatra: „Igen”. Magyarul dolgozz. Csak olvasol: nem javítasz, repóba, adatba nem írsz, lapot nem generálsz.
>
> **A lap** a VPS-en (`ssh biblialex-vps`): `<MAPPA>/lap_uj/lexikon/<LAP>_TUDOMANYOS.md`. Olvasd végig elejétől a végéig, részletekben, sorhatárral (`sed -n`), kihagyás nélkül; a végén írd le, melyik sortól melyik sorig olvastad. Ne az eltéréslistával kezdd: előbb a lapot olvasd, ahogy egy olvasó tenné.
>
> **Utána vesd össze:**
> - `<MAPPA>/<LAP>_elteres_alap.md`: csak a szótári listák hatása (ugyanaz a generátor, lista nélkül és listával). Ennek minden helyét nézd meg.
> - `<MAPPA>/<LAP>_elteres_main.md`: a mainen álló lap és a próbalap közti teljes eltérés, szakaszonként. Itt azt keresd, mi romlott vagy tűnt el; a régi lap: `<MAPPA>/lap_main/<LAP>_TUDOMANYOS.md`.
>
> **Leletenként egy bejegyzés, hat mezővel:**
> 1. hely: sorszám és szakaszcím;
> 2. idézet a lapról, szó szerint;
> 3. miért hibás, egy-két mondatban;
> 4. igazolás az adatból: a tábla, a kulcs és a cella szövege a `<MAPPA>/fa` fájából (`split('\t')`, `csv` modul nélkül), igehelynél a Károli-vers is; ha nem igazolható, írd ki: „nem igazolt”;
> 5. az ok helye: lista (melyik: A, B, C, és a naplósora) / adat / generátor / próza / nem tudom;
> 6. súly: hamis vagy félrevezető / romlás a régihez képest / szépséghiba.
>
> Emlékezetből ne állíts hibát: ami a lapon szokatlan, azt előbb az adatból nézd meg. Várt változás, nem lelet: az eltűnt „MEK … nem erősíti meg” mondatok, az N137 („a teljes szakaszban N hivatkozás”) és az N149 (rokon alakok külön számítanak) új mondata; ezeknél is lelet viszont, ha a mondat vagy a szám hamis. Ismert, még be nem vitt javítás: a C lista 57 szórendcseréje elhagyja a „…” kihagyásjelet, és a H7451 „אושׁ רע” betűhibája (helyesen „אִישׁ רע”) a lista előtt is megvolt; ha ilyet találsz a lapon, egy sorban jelezd, helyével.
>
> **Név szerint nézendő** (mindegyikhez írj egy sort akkor is, ha rendben van):
> - HAMART-001: H2403, H7451, H7843 (a „Hiph'il 2” pont is: a régi lapon rossz szövegrész állt), valamint a H2403 sz15 és a H7451 sz9, ahol a lap írásjel-takarítása kiesett szöveg jelét törölhette.
> - ISTENTISZT-001: H8034 (sz2 és sz7 is), G1941 sz7, H7121 sz15: ugyanez a takarítási gyanú.
> - ISTENTISZT-001, G1941 LSJ-mondata („Ez a szócikk az LSJ-szótár anyagát nem dolgozza fel; a felsorolt rokon szó LSJ-szócikke …: καλέω”): a tábla G1941 cellájában a beírás után már saját szócikk áll; félrevezető-e így a mondat?
> - Az N137 mondat N száma a hamis szakaszhatároknál (H2403/19, H7451/17 és 22, H7843/10, H8034/8 és 9): számold meg a teljes szakasz hivatkozásait az `adat/bdb_szakaszok.tsv`-ben, és vesd össze a lap N-jével.
> Azt, amelyik nem a te lapod szava, hagyd ki.
>
> **Kimenet:** a hívó által megadott fájl; első sora: „LELET: <n> (hamis vagy félrevezető: a, romlás: b, szépséghiba: c)”. Utána a leletek súly szerint, a név szerinti lista, a végén: mit nem néztél meg. Válaszod: az első sor, a hamis vagy félrevezető leletek egy-egy sora, és ami kimaradt.

`<MAPPA>` most: `/home/biblialex/probalap/ac`.
