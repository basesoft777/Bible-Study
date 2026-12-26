*Állapot: javaslat, a szerkesztő még nem hagyta jóvá.*

# SQL-es szótárkezelés — terv (2026-12-24; tervező: claude-fable-5-2, csak olvasott)
Mérés: `scope=A 8f7d92b36, B 0b3f34160, C 639ac83c5, KI24.2 e7817c516 (helyi ág), gyűjtőág 43711bf17 | forras=scratchpad/sqlterv/{mezok,minta,kapcsolat,tablak,parhuzam,kozos,sema_proba}.py (git show, csak olvasás) | ts=2026-12-24`. Ahol „mérve” áll, ebből való; a „becslés” az én számom, az alapjával.

## 0. Mit rögzítsünk már a mostani körben (javaslat, a közös beírás előtt kell)
**Reális-e a „mindent rögzítünk most”? Igen, mert a java megvan.** A beolvasztó-alakú listák tizenkét mezője ott, ahol a kapu kéri, mind ki van töltve; négy kiegészítés hiányzik, mind gépi, listaolvasás nélkül, együtt 2,5–4,5 session-óra (becslés), a beolvasztó változatlan. A beírás **előtt** egyetlen feltétel kötelező: a beadott lista pontos változata legyen a beírás commitjában. A többi a beírás lépése után, illetve mellette készül.

| Amit az SQL-nek át kell vennie (mérve) | A: LSJ, LXX, kereszthiv., híd | B: Thayer | C: KI23.5 és KI23.7 | KI24.2 |
|---|---|---|---|---|
| hely (tábla, kulcs, mező), régi, új, hányadik előfordulás, ok, proveniencia, cella-hash | 255 + 652 + 89 sor, mind; a kereszthivatkozás 13 732 sora sorszámmal és sor-hash-sel | 3341 / 3341 | 9694 / 9694; kivételek 4 / 4; a 17 745 jelnél az előfordulás „k”, „n” nélkül, `ok` és proveniencia nincs | 75 / 75 |
| tanúk szerkezetben (név, hely, ítélet, idézet) | 255 és 89: mind; a 652 kiürítésnél „-”, a döntés az indokban | mind: 1895 alaki, 1031 átemelt, 415 két tanús | mind: 9672 sorban két tétel, 22-ben több; a jeleknél szabad szöveg | mind |
| a régi alak próbája | mind | 415 (a többihez a kapu nem kéri) | 9484 `hibas`, 210 `nem_eldontheto` kézi ítélettel | mind |
| ítélet (vak, kézi) | 274 + 80 sor, Strong-, ill. token-kulccsal | `vak/`, `be_kezi.tsv` | 752 vak ítéletből 672, 69 kéziből 63 köthető tartalmi kulccsal beadható sorhoz | saját oszlopban |
| döntés száma vagy a szerkesztő mondata | LSJ-csere 0 / 255, LXX 0 / 89; kiürítés és kereszthiv.: mind | 1031 / 3341 (mondat dátummal, szám nélkül) | **0 / 9694** (csak csoportkód a `scope`-ban, 19 féle) | a csoportban |
| nyitott hely és oka | LSJ 104, LXX 145, kulccsal | 68, a változáslista azonosítójával | 132 + 46 + 5 + 58 sor négyféle alakban; a 132-ből 4-nek nincs cellája, 41-ben a régi alak nem áll az angol cellában; jelek: 14 488 | 4 sor |

1. **Azonosító-térkép (melyik naplósor melyik listasorból lett).** A naplóba a listából kilenc mező megy át, az előfordulás (`k/n`) és a cella-hash nem (`eszkozok/beolvaszto/beolvaszt.py:1930–1935`). A megmaradó öt mező nem egyedi: a C listán 103, a B listán 403 sor ismétlődik (mérve); a kapcsolat ma csak a sorrendből áll helyre. **Kérés:** minden lánc beírásának commitjában `azon_terkep.tsv` a lánc mappájában: `naplo_azon, lista_fajl, lista_sor, elofordulas, cella_hash, csoport_vagy_lista_azon, par, itelet_fajl, itelet_azon`. Kis szkript adja (sorban végigmegy a listán és a napló `csere` sorain, eltérésnél megáll); minta: `naplok/BEOLVASZTAS/bdb_pr/azon_terkep.tsv` (51 499 sor). A KI24.2 repón kívüli csere-fájljánál a térkép a beíráskor készül. **Ár:** 1–1,5 óra, Sonnet.
2. **Köteg-leíró.** A napló fejléce csak a láncot és az `alap` commitot hordozza. **Kérés:** `koteg.tsv`, beadott listánként egy sor: `lanc, task, lista_fajl, lista_blob_sha, sorok, alap_commit, beiro_commit, naplo_azon_elso, naplo_azon_utolso, iro_modell, ellenor_jelentes, vak_itelet_fajlok, nyitott_fajlok, tiltolista, tanu_allapot` (az utolsó pl. `PerseusDL/lexica@1c34cdf` és a Sefaria-archívum hash-listája). A generátorból jövő változás (a KI23.7 átváltás 232 sora, a Thayer zsoltárszámai) a generátor commitjával és a listája nevével kerül ide, mert naplóban nem áll. **Ár:** 0,3 óra, ugyanaz a szkript.
3. **Döntéstérkép.** **Kérés:** `dontes_terkep.tsv` (lánc, `ok`, csoport vagy tanú-előtag, döntésszám, a mondat helye), kb. 45 sor: a C 20 csoportja (`bdb_igehely/osszesito.tsv`), a B 16 `ok` értéke, az A kb. 8, a KI24.2 kb. 4. Kézzel a kapitány vagy a lánc gazdája, a `naplok/F241_IRANYITAS.md`-ből. **Ár:** 0,5–1 óra.
4. **Egységes nyitott-lista.** **Kérés:** lánconként gépi `nyitott_egyseges.tsv`: `nyitott_azon, lanc, szotar, tabla, kulcs, mezo, regi, javasolt_uj, ok_kod, ok_szoveg, tanuk, forras_fajl, forras_sor, cella_hash, helyezheto`. Amit a gép nem talál meg, `helyezheto=nem` jelet kap; kézzel senki nem keresi. A C listánál a tábla, a nyelv és a hash oszlopát a generátor (`valtozas.py`) írja ki. **Ár:** 1–1,5 óra, plusz egy ötperces újrafuttatás a VPS-en.

Mellette, ár nélkül: amikor a `jelek.py` a KI23.7 jellistáját beolvasztó-alakra hozza, az `ok` a csoportkód legyen (G0–G3, I1, J1), az `indok` nevezze meg a döntést, az előfordulás `k/n` legyen. Javítósor ne törlődjön elszámolási sor nélkül (a KI23.3 és a KI23.4 ma teljesíti; a KI26.1 táblatörlésénél is ez a mérce). Kapu: a szkript 0-val csak akkor lép ki, ha minden `csere` naplósornak van térképsora, és minden `ok` + csoport párnak döntéssora.
**Most nem kérem, mert drága:** soronkénti saját tanú az átemelt sorokhoz (BDB-napló 48 140, Thayer 1031 sor; osztálydöntéssel mentek be, D76; több tíz óra volna); vak ítélet minden sorra (a minta módszert igazol, D62 4.; a C listán kb. 9000 további ítélet); a régi javítótáblák sorainak eredeti indoka (a git őrzi; 3–6 óra, a kiadás után).

## 1. Válasz a szerkesztőnek
1. **Megéri, de két lépcsőben, és a drágább lépcső csak próba után.** Az első lépcső (a mai fájlokból és naplókból épülő adatbázis, verziózott modul, változásjegyzék, nyitott helyek listája) 8–14 session-óra, és ez adja azt, ami az eladható modulhoz kell. A második (maga a javítás is SQL-műveletként megy) további 40–68 óra; erről egy 3–5 órás próba dönt.
2. **A kérdésedre — a kiadás utánra szóljon, úgy, hogy most már mindent rögzítünk? Igen.** Most váltani 10–20 órát tenne a kiadás útjába, újra kellene igazolni a kétszer ellenőrzött beíró eszközt, és a hátralévő munkán 2–3 órát hozna; a listák a mai eszközre készültek el. Szótáranként sem érdemes előbb váltani.
3. **A „mindent rögzítünk most” reális, négy kiegészítéssel** (0. szakasz): 2,5–4,5 óra, gépi munka. Most kell megtenni: a listák újrakészülnek (a KI23.5 listája a mérésem alatt 9468-ról 9694 sorra változott), és utólag a napló és a lista kapcsolata csak 3–6 órás visszafejtéssel áll helyre.
4. **Mit nyersz:** egy javítás egy sor lesz kettő helyett (a BDB angol és magyar szakaszpárjainak 98,9%-a ugyanazt a héber szó- és versszámsort hordozza, mérve); megszűnik a „k-adik előfordulás”; a visszavonás egy tranzakció; a modulnak verziója, változásjegyzéke és nyitott-listája lesz; új hibafajtához nem kell új eszközfolt.
5. **Mit nem nyersz:** a tanúk keresése, a vak minta, a független ellenőr és a kapuk ideje marad; ez ma az idő kb. kétharmada. Egy javítási kör becslésem szerint 20–30%-kal lesz rövidebb, nem többel.
6. **Megtérülés:** a teljes átállás ára kb. 10 nagy javítási kör megtakarítása; a kiadás utánra már betervezett 6–8 kör ezt nem hozza vissza egészen. A többit az évekig tartó, kis kötegekben érkező javítás és a modulkiadás hozza; ha modul nem kerül eladásra, az első lépcsőnél tovább nem érdemes menni.
7. **Az adat a gitben marad, szövegként.** Nem adatbázisfájl lesz az elsődleges forrás, hanem elemenként egy soros táblák és egy javítási napló, szótáranként külön mappában. Az SQL a művelet nyelve; a mai TSV-k ebből készülő nézetek, így a CI és a fogyasztók nem változnak.
8. **Sorrend a kiadás után:** első lépcső → próba → LXX-megfelelők, SECE, LSJ (olcsók) → Thayer → BDB; mindegyik a saját következő javítási köre előtt.

## 2. Mi legyen az elsődleges forrás
| Változat | Ár (session-óra, becslés) | Haszon | Kockázat |
|---|---|---|---|
| A. Egy SQLite-fájl az elsődleges, a TSV exportált | 35–60 | SQL-művelet, tranzakció | bináris fájl: a git nem mutat különbséget és nem fésül; két ág két adatbázis; a helyi gép és a VPS között kézi másolás; a CI csak az exportot látja; a mentés külön feladat |
| B. A mai TSV az elsődleges, az SQLite munkaréteg (lekérdez, előellenőriz, kiad; a beírás a beolvasztóé) | 8–14 | lekérdezés, változásjegyzék, modulexport; semmi nem törik | marad a „k-adik előfordulás”, a kettős angol–magyar sor, a hash-lánc, és láncfajtánként az eszközfolt |
| C. Szótáranként külön adatbázisfájl az elsődleges | A + 5–10 | a modul maga a fájl; licenc szerint szétválik | az A gondjai ötször; a közös tanúk (TAHOT, Macula) és a szótárak közti változás (LXX-híd) több fájlon átívelő tranzakció |
| **D. Elemenként egy soros szövegtáblák és javítási napló a gitben; a művelet SQLite-tranzakció (betölt → SQL → visszaír); szótáranként külön mappa és külön épített adatbázis; a mai TSV-k exportált nézetek** | B + 40–68 | a B mindene, és: egy javítás egy sor, stabil cím, tranzakciós visszavonás, elemszintű ütközésjelzés | az elemekre bontásnak bájtra vissza kell adnia a mai szöveget; a tanúkaput újra kell igazolni; nagyobb fájlok (becslés: BDB kb. 0,9 millió, Thayer kb. 0,4 millió sor) |

**Ajánlás: D, lépcsőben; az első lépcsője maga a B.** Ha a próba (6. szakasz) elbukik, a B-nél megállunk, és semmit nem kell visszabontani.
- **Git-diff és CI:** a gitben szöveg áll (elemtábla, napló, exportált TSV), a CI a mai TSV-diffet ugyanúgy látja. Két új kapu: az export bájtra az elemtáblákból áll elő; minden megváltozott elemsorhoz van javítássor ugyanabban a PR-ban. A fogyasztók ma TSV-t olvasnak (a `forditasok.tsv`-t 54 kódfájl és 27 teszt nevezi meg, a `bdb_szakaszok.tsv`-t 33 és 20; mérve), ezért az export a mai alakban marad.
- **Ütközés több szálon:** kötegenként külön naplófájl, tehát két ág nem ír közös fájlt. Az elemtáblában egy elem egy sor: ha két ág más elemet ír, a git fésül; ha ugyanazt, a git ütközést jelez, pontosan ott, ahol kell. Ez váltja ki a cella-hash-t és az „idegen lánc” szabályait (`eszkozok/beolvaszto/README.md:43–56, 237–250`). A haszon itt részleges: a KI23.5 listájának és a KI23.7 jellistájának 2361 közös cellájában 6806 jelcsere áll, és ebből legfeljebb 3262 (48%, felső becslés) esik olyan szövegrészre, amelyet a KI23.5 is ír (mérve, `kozos.py`); a többi legalább 52% más elem, ott a két lánc nem zavarná egymást, a 48%-nál a sorrend SQL-ben is kötött marad.
- **Két gép:** adatbázisfájlt nem másolunk; mindkét gép a gitből épít, és az építés hash-e egyezik. Mérve: a tíz szótári tábla 393 555 sora 1,5 mp alatt töltődik be memóriába; a teljes `pardes.db` építése 84 mp (`naplok/SQLITE_EPIT_meres.md:17`).
- **Mentés:** a git. A kiadott modulfájl a repón kívül áll, a hash-e a kiadások táblájában.
- **Nyilvánosság és licenc:** a repó ma nyilvános; amíg az, az eladásra szánt javított szöveg és a napló is nyilvános. A privátra váltás kimondott szándék (`IRANY.md` „Külső lépések”: „privát lesz”); eladás előtt ez vagy egy külön zárt tároló kell. A nyílt adatmagba továbbra is csak exportált, saját generált fájl megy, táblaszintű licencszűréssel (ahogy a `sqlite_epit.py` `tabla_licenc` táblája ma is teszi). Sefaria-szövegből a naplóban csak rövid idézet áll (D92), a modulba csak a lenyomata megy.
- **Nem javítóréteg:** egy napló, egy építés, egy állapot. Megjelenítéskor senki nem javít, naplót fogyasztó nem olvas (kapu); a D56 tilalma áll.

## 3. Séma-vázlat
```sql
CREATE TABLE szotar  (szotar_id TEXT PRIMARY KEY, nev TEXT, licenc_dataset TEXT, alap_forras TEXT, alap_sha256 TEXT);
CREATE TABLE szocikk (szocikk_id INTEGER PRIMARY KEY, szotar_id TEXT REFERENCES szotar, strong TEXT, cimszo TEXT, forras_azon TEXT);
CREATE TABLE szakasz (szakasz_id INTEGER PRIMARY KEY, szocikk_id INT REFERENCES szocikk, sorszam INT, utvonal TEXT, jel TEXT,
                      UNIQUE (szocikk_id, sorszam));                       -- jelentéspont, fej, cím
CREATE TABLE elem    (elem_id INTEGER PRIMARY KEY, szakasz_id INT REFERENCES szakasz, nyelv TEXT CHECK (nyelv IN ('en','hu')),
                      sorrend INT, tipus TEXT CHECK (tipus IN ('szoveg','heber','gorog','hivatkozas','jel')),
                      tartalom TEXT, kozos_elem_id INT REFERENCES elem,    -- a magyar oldal közös eleme az angolra mutat
                      verzio INT DEFAULT 1, UNIQUE (szakasz_id, nyelv, sorrend));
CREATE TABLE hivatkozas (elem_id INT PRIMARY KEY REFERENCES elem, nyers TEXT, konyv TEXT, fejezet INT, vers INT, vers_ig INT,
                      mt_vers TEXT, karoli_vers TEXT, feloldas TEXT);
CREATE TABLE forditas (szakasz_id INT PRIMARY KEY REFERENCES szakasz, allapot TEXT, modell TEXT, datum TEXT, forras_verzio INT);
CREATE TABLE tanu_forras (tanu TEXT PRIMARY KEY, csalad TEXT, szerkesztett INT, szkennelt INT, allapot_azon TEXT, idezet_kiadhato INT);
CREATE TABLE koteg   (koteg_id TEXT PRIMARY KEY, szotar_id TEXT, task TEXT, iro_modell TEXT, letrehozva TEXT, ellenor TEXT,
                      allapot TEXT CHECK (allapot IN ('terv','beirva','visszavonva')), visszavonja TEXT REFERENCES koteg, indok TEXT);
CREATE TABLE javitas (javitas_id INTEGER PRIMARY KEY, koteg_id TEXT REFERENCES koteg, elem_id INT REFERENCES elem,
                      muvelet TEXT CHECK (muvelet IN ('csere','beszuras','torles')), regi TEXT, uj TEXT, elvart_verzio INT, ok TEXT,
                      bizonyitek TEXT CHECK (bizonyitek IN ('ket_tanu','mert_tanu','alaki_szabaly','osztalydontes','szerkesztoi_dontes')),
                      dontes TEXT, regi_proba TEXT, indok TEXT, proveniencia TEXT, visszavonta INT REFERENCES javitas, regi_naplo_azon TEXT);
CREATE TABLE javitas_tanu (javitas_id INT REFERENCES javitas, tanu TEXT REFERENCES tanu_forras, hely TEXT,
                      itelet TEXT CHECK (itelet IN ('igazol','cafol','nem_dont')), idezet TEXT, idezet_sha256 TEXT, mert_arany REAL);
CREATE TABLE itelet  (itelet_id INTEGER PRIMARY KEY, javitas_id INT, nyitott_id INT, fajta TEXT CHECK (fajta IN ('vak','kezi','ellenor')),
                      itelo TEXT, itelet TEXT, indok TEXT, mikor TEXT);
CREATE TABLE nyitott (nyitott_id INTEGER PRIMARY KEY, elem_id INT REFERENCES elem, ok_kod TEXT, ok_szoveg TEXT, javasolt_uj TEXT,
                      tanuk TEXT, miota TEXT, lathato_jel INT, lezarta INT REFERENCES javitas);
CREATE TABLE tiltott (elem_id INT REFERENCES elem, regi TEXT, uj TEXT, ok TEXT, forras TEXT);
CREATE TABLE kiadas  (kiadas_id TEXT PRIMARY KEY, szotar_id TEXT, verzio TEXT, elozo TEXT REFERENCES kiadas, utolso_javitas INT,
                      datum TEXT, export_sha256 TEXT, nyitott_db INT, licenc_ellenorizve TEXT);
```
A vázlatot memóriában kipróbáltam (`sema_proba.py`, SQLite 3.50.4): a 14 tábla létrejön, a 4. szakasz példatranzakciója és a visszavonás lefut, és a magyar szöveg a közös elemen át külön sor nélkül követi az angolt.
- **A cellán belüli csere ma** (639ac83c5): a KI23.5 listájának 9694 sora 5576 cellát ír, egy cellát legfeljebb 37-szer; az érintett angol cellák hossza medián 386, legfeljebb 6966 karakter, a cserélt részlet medián 11 karakter (mérve). A cím a cella és a „k-adik előfordulás”; ezért kell a cella-hash, a kötött sorrend és minden beírás után a szomszéd láncok újrafuttatása.
- **Ami megszünteti:** a szakasz szövege elemek sorozata (sima szöveg, héber vagy görög futam, hivatkozás, jel). A javítás egy elemet címez az azonosítójával és a várt verziójával. A hivatkozás saját sor; ilyen tábla generáltként ma is van (`adat/bdb_vers_jelentes.tsv`, 162 054 sor `poz` és `nyers` mezővel), csak megfordul az irány: a hivatkozás az adat, a szöveg a nézet. A szórend-javítás egy héber futam `tartalom` mezőjének cseréje. A magyar oldal közös elemei (héber futam, hivatkozás) az angol elemre mutatnak, és a könyvnév a normalizáló táblából jön: egy javítás, két nyelv.
- **Mérve:** a KI23.5 cseréiből a 1734 igehelyből 1728 tiszta hivatkozás, a 7879 szórendből 5289 tiszta héber futam; összesen 7063 / 9694 (73%) egyetlen típusos elemet ír. A maradék 27% héber futam a szomszéd jellel vagy rövidítéssel együtt; ezekhez a futam határát kell jól megvonni, vagy két elem egy kötegsorban változik.
- **Kiváltja a hash-láncot is:** a BDB-napló 72 657 sorából 21 015 (29%) származtatott könyvelő sor: a fordítás `forras_hash`-e 13 301, a megjegyzés mezője 7711, a belső fejek pozíciója 3 (mérve). Itt az elavult fordítás egy lekérdezés: `forditas.forras_verzio` kisebb, mint az angol elemek verziója.
- **Köteg-visszavonás:** új köteg (`visszavonja` = a régi), amely minden élő sorhoz ellenirányú javítást ír; megáll és megnevezi, ha egy elemet azóta más élő javítás írt. Ugyanaz a szabály, mint ma, de elemre szól, nem cellára.
- **Mit veszítünk:** az elemazonosítót egyszer osztjuk ki, a szeletelő (`bont.py`) többé nem futtatható újra (ma sem: az újragenerálás felülírná a beírt cseréket, `README.md:264`); a kézi TSV-szerkesztés megszűnik; a rosszul felismert hivatkozás rossz címet ad, ezért az ismeretlen rész sima szöveg marad, és ott a csere továbbra is részszöveg, csak rövid elemen belül; a mai naplók visszajátszása archív bizonyítékká válik.

## 4. A javítás menete egy mai példán
Példa a KI23.5 „igehely” fajtájából (IG2, két tanú): H7937 5. szakasz, „Jer 51:27” → „Jer 51:57”; tanúk: a Sefaria BDB-szövege és a Macula héber szava a Jer 51:57-ben (`bdb_igehely/csere/ki23_5.tsv`).

| Ma (a fájlokból összeszámolva) | SQL-ben |
|---|---|
| 1. jelöltkeresés külön szkripttel (`igehely.py`) → 2. tanúgyűjtés → 3. változáslista (`valtozas.py`) → 4. vak minta, kérdőív, ítélet → 5. csere-lista `k/n`-nel, hash-sel, angolul és magyarul külön sorban (`csere_ir.py`) → 6. átfedés-ellenőrzés a többi lánccal (`elo.py`) → 7. próba a beolvasztóval → 8. beírás, napló, származtatott hash-sorok → 9. a magyar illesztés és a verstábla újragenerálása → 10. utómérés → 11. négy szám, olvasói összevetés, zárólista → 12. ellenőr, kapu, PR → 13. a következő lánc listáinak újrafuttatása, mert a cellák hash-e változott | 1. jelölt: lekérdezés a `hivatkozas` és a tanútáblák között (a szócikk szava nincs a hivatkozott versben, a javasoltban igen) → 2. tanúsorok a jelölthöz → 3. vak minta lekérdezéssel, ítélet az `itelet` táblába → 4. köteg: a két tanús, cáfolat nélküli jelöltek a `javitas` táblába, a tanúkapu ítéletével → 5. tranzakció, benne az utómérés → 6. export, git-diff → 7. olvasói összevetés, zárólista, ellenőr, kapu, PR |
| 13 lépés; a lánc mappájában 13 saját szkript és 2 beolvasztó-folt, plusz 5 közös eszköz: 20 eszköz | 7 lépés; 6 eszköz (lekérdezésfájl, tanúkapu, vak minta, építő-exportáló, olvasói összevetés, zárólista); becslés |

```sql
BEGIN;
INSERT INTO koteg (koteg_id, szotar_id, task, allapot) VALUES ('bdb-igehely-01', 'BDB', 'KU17.1', 'terv');
INSERT INTO javitas (koteg_id, elem_id, muvelet, regi, uj, elvart_verzio, ok, bizonyitek, dontes)
  SELECT 'bdb-igehely-01', elem_id, 'csere', regi, uj, verzio, 'igehely', 'ket_tanu', 'D56' FROM jelolt WHERE tanucsalad >= 2 AND cafol = 0;
UPDATE elem SET tartalom = j.uj, verzio = verzio + 1 FROM javitas j
  WHERE j.koteg_id = 'bdb-igehely-01' AND elem.elem_id = j.elem_id AND elem.verzio = j.elvart_verzio AND elem.tartalom = j.regi;
-- utómérés: a változott sorok száma = a köteg sorainak száma, tiltott elem nincs köztük; különben ROLLBACK
COMMIT;
```
**Visszavonás:** új köteg, amely a régi köteg élő soraiból ellenirányú `UPDATE`-et futtat ugyanilyen tranzakcióban; ma `beolvaszt.py visszavon` soronként, a későbbi sorok átfedésének kézi feloldásával (`README.md:233–244`).
A tanúkapu itt is Python-függvény (megvan-e az idézet a tanúnál, két család, van-e szerkesztett; mért tanú; a régi alak próbája), nem SQL-megszorítás; a köteg csak a kapu ítéletével írható. Az SQL a nyilvántartást veszi át, az ítéletet nem.

## 5. Modul-kiadás
- **Hogyan készül:** a modul egy `kiadas` sor: a szótár állapota egy javítássorszámig, exportálva (az olvasó blokkjaihoz és az offline csomaghoz ugyanabból), `sha256`-tal. A változásjegyzék lekérdezés: az előző és az új kiadás közti élő javítások ok szerint csoportosítva, mellé a nyitott helyek listája. Ez illik az offline terv jegyzékéhez (`naplok/OLVASO_OFFLINE_JOGOSULTSAG_TERV_2026-11-30.md:140`: csomag, verzió, előző verzió, darabonkénti `sha256`, licenc) és ahhoz, hogy a megvett modul a kiadásra és a javításaira szól (ugyanott, 71. sor).
- **„Kiadható”, mérhetően, szótáranként:** (1) a nyitott listán kívül 0 ismert, bizonyított, javítatlan hiba; (2) minden nyitott hely látható jellel vagy megjegyzéssel áll a szövegben; (3) elavult fordítás 0; (4) 200 véletlen szakasz vak olvasásán a hibás szakasz legfeljebb 2% (a küszöb a szerkesztőé; a D62 98%-ának párja); (5) két építés exportja azonos hash-ű; (6) a változásjegyzék az előző kiadáshoz előáll; (7) a licencsor `tisztazott`, és a jogi átnézés megtörtént.
- **Hol tart ma (átvett számok):** BDB: 8099 Strong mind lefordítva (`naplok/BDB_KIADVANY_ALLAPOT.md` 2.); páratlan zárójel 519, kieső jel 2472, 2789 el nem döntött hivatkozás (tervtábla, KU17). Thayer: 5426 Strong lefordítva; 486 zárójel, 580 jel, 3442 hivatkozás, 68 nyitott sor. LSJ: 104 nyitott, 652 kiürített helykitöltő. LXX-megfelelők: 145 tanú nélküli szó.
- **Jogi kérdések, csak jelölöm:** a Thayer formázási rétege „used with permission”, az eladásra való kiterjedése nem ismert (`naplok/THAYER_KIADVANY_ALLAPOT.md` 4. a); az LSJ CC BY-SA 4.0 (`adat/licencek.tsv`), és az offline terv szabálya szerint BY-SA blokk nem lehet zárt modulcsomag (`…JOGOSULTSAG_TERV…:127`); a Sefaria felhasználási feltételeinek kereskedelmi mondata jogi átnézést kér (D92); a Macula, az LXX_OS, a TAHOT és a TAGNT megjelölést kér; a `licencek.tsv` fejléce szerint kereskedelmi kiadás előtt jogásznak kell átnéznie. A BDB licence a szerkesztő döntése szerint tisztázott (DT966).

## 6. Átállás lépésekben
**Mikor? Három lehetőség, nyitottan mérlegelve:**

| Mikor | Ár | Kockázat | Ítélet |
|---|---|---|---|
| Most, a közös beírás előtt | 10–20 óra a kiadás útjában (FABLE_40_ORA 6. b), a kész listák átalakítása, a beíró eszköz újraigazolása; haszon a hátralévő munkán 2–3 óra | a két lap egy-két nappal csúszik; két beíró eszköz ugyanazon a cellán | nem |
| Szótáranként eltérően: LXX, SECE és LSJ most, Thayer és BDB később | 5–9 óra most, a kiadási keretből | az A szál listái (255 + 652 + 89 + 13 732 sor) a mai eszközre készültek, és a próbájuk azzal futott le | nem; ugyanez a kiadás után az első lépés |
| A kiadás után, most mindent rögzítve | most 2,5–4,5 óra (L0), utána L1–L4 | ha a rögzítés kimarad: 3–6 óra visszafejtés, a közben újrakészült listák kapcsolata részben elvész | **igen** |

| Lépés | Mit ad | Session-óra (becslés) | Alap |
|---|---|---|---|
| L0, most | a 0. szakasz négy kiegészítése | 2,5–4,5 | mért hiánylista |
| L1, a kiadás után | egy adatbázis a mai TSV-kből, a naplókból és a kísérőfájlokból: javítás, tanú, köteg, nyitott, kiadás; változásjegyzék és modulexport; a beírás még a beolvasztóé | 8–14 | az `elo.py` (24 KB) ma készült el alágenssel, és 15–25 mp alatt fut (kapitányi átadó, 17:20); öt napló importja |
| L2, próba | lent | 3–5 | – |
| L3a | LXX-megfelelők, SECE, LSJ az új úton; az LXX-híd nézet lesz | 5–9 | ezek ma is soronként kulcsoltak (`xml_id`, Strong) |
| L3b | Thayer | 9–15 | 17 220 szakasz, 64 679 hivatkozás |
| L3c | BDB | 14–24 | 36 621 szakasz, 162 054 hivatkozás; a BDB-lánc egyedül kb. 14,5 óra volt (FABLE_40_ORA 1.) |
| L4 | kiadási csővezeték, kapuk, SEMA és CSAPDAK, ellenőri körök | 9–15 | a beolvasztó PR-jai kb. 11 órát álltak nyitva (ugyanott, 6.) |
| **Összesen L1–L4** | | **48–82, közép kb. 63** | az alsó határ × 1,7 a felső |

- **Kiváltható:** a beolvasztó beíró, visszajátszó, elavulás- és idegenlánc-része (a 3456 sorból becslésem szerint a nagyobbik fele) és 4766 soros tesztjének megfelelő része; a `sornaplo.py`; a `hu_illeszt.py` és a `bdb_szakasz_hu.tsv` mint tárolt tábla; a `forras_hash` származtatott sorai; a híd-sorlista; a javítótáblák (a soraik a `nyitott` táblába kerülnek javasolt alakkal, alkalmazás nélkül); a lánconkénti foltok (ma mind az öt lánchoz kellett: `atemelt.py`, `atemelt_thayer.py`, `tobbi/folt/`, `bdb_igehely/folt/`, `bdb_jel/folt/`). Kapuk: az elavulás-őr, a „tábla = alap + napló” visszajátszás, a magyar illesztés újraépítését kérő szabály (`ellenoriz.py` 26.) és a `forras_hash`-egyezés helyére két kapu lép: az export egyezése és az elem–javítás párosság.
- **Marad:** a tanúkapu szabályai, az alaki szabályok, a mért tanúk jegyzéke, a tiltólista, a vak minta, a minőségőr, a négy szám, az olvasói összevetés, a zárólista, a CI és a PR.
- **Visszaút:** az export bájtra a mai TSV; bármelyik lépésnél megállva a mai beolvasztó a TSV-n tovább használható, a `javitas` tábla pedig a mai naplóalakba kiírható. Elvész: az addig ráfordított óra.
- **A próba (L2), eldobható:** 200 BDB-szócikk (köztük a négy lap 12 héber kulcsszava), 50 Thayer-szócikk és az LXX 89 sora; elemekre bontás, export, a KI23.5 e szócikkekre eső cseréinek újrajátszása kötegként, visszavonás, változásjegyzék. **Siker, ha mind igaz:** (1) az export bájtra a mai cellákat adja, kivétel nélkül; (2) a cserék legalább 95%-a egyetlen elemet ír (ma, előfeldolgozás nélkül 73%); (3) a magyar oldal legalább 95%-ban külön sor nélkül követi az angolt (ma a párok 98,9%-a egyezik, mérve); (4) beírás, utómérés, visszavonás és újrabeírás együtt egy percen belül, és az eredmény bájtra a beolvasztóé; (5) ugyanarra a kötegre az eszközlépések száma legfeljebb a mai 60%-a; (6) a ráfordítás legfeljebb 5 óra. Ha bármelyik nem teljesül, az L1-nél megállunk.
- **Van-e pont, ahol a váltás most olcsóbb, mint később?** Egy van, és az nem váltás, hanem rögzítés: az L0 ma 2,5–4,5 óra, utólag 3–6 óra visszafejtés (becslés). A KI23.7 17 745 félretett jele új alaki szabályt kér, és SQL-ben egy művelet volna; de 2361 cellát a KI23.5 is ír (mérve), és két beíró eszköz egy cellán nem fér meg. Ezért most ott sem.

## 7. Megtérülés és cáfolat
- **Megtakarítás körönként (becslés):** nagy körnél 4–9 óra (közép 6): a nyilvántartás 2–4 óra (a BDB-lánc 14,5 órájából; FABLE_40_ORA 6. a), a láncra szabott eszközfolt 2–5 óra, a magyar pár külön kezelése 0,5–1,5 óra. Kis kötegnél (néhány javítás) 0,5–1 óra, mert ott a kapu, a CI és a PR az idő.
- **Megtérülés:** 63 óra / 6 óra ≈ 10 nagy kör. A tervtábla soraiból a kiadás utánra 6–8 nagy szótári kört számolok (KU15.1, KU17.1–KU17.3 szótáranként, KU19.1; becslés); ezek 36–48 órát hoznak vissza. Az L1 magában nem időt hoz (körönként 1–2 óra; FABLE_40_ORA 6. b), hanem azt adja, ami a modul eladásához amúgy is kell: verziót, változásjegyzéket, nyitott-listát.
- **A te feltevésed („sokkal kevesebb eszközművelet”) igaz a lépésekre, nem igaz az időre.** Igaz: 13 lépés helyett 7, 20 eszköz helyett 6; a napló 29%-a könyvelés; mind az öt lánc eszközfoltot kért. Nem igaz: a hátralévő kb. 37 órából a csere 1–1,5 óra, a döntés 11–13, az ellenőrzés és a folyamat 22–25 (FABLE_40_ORA 2.); a 24 romlott olvasói hely, a beírás utáni két ellenőri kör és a beírás utáni szabályváltozások (D90, D92) SQL-ben ugyanúgy megtörténtek volna (ugyanott, 6. a).
- **Az én feltevésem (az elemekre bontás megéri) is megdőlhet:** a BDB szövege zajos, és a felismerő bonyolultsága visszahozhatja a beolvasztóét más alakban; a 73% csak a tiszta eseteket méri; a 98,9% szósor-egyezés, nem bájtegyezés; és a két BDB-lánc közös celláiban a jelcserék akár 48%-a ugyanarra a szövegrészre eshet, tehát az „elemenként nincs ütközés” csak félig igaz (mérve). Ezt a próba 1–3. feltétele méri.
- **Mitől dől meg az ajánlás:** a próba bármelyik feltétele elbukik; a KI23.4 zárásának mérőpontja (D103) azt mutatja, hogy a Thayer-láncon a nyilvántartás és az eszköz az idő ötödénél kevesebb; a kiadás után ötnél kevesebb szótári kör marad; a modulokat mégsem adjuk el vagy nem javítjuk évekig; az új olvasó más adatréteget kap. Mindegyik esetben az L1 marad.

## 8. A szerkesztő döntései, és amit nem ellenőriztem
1. **Mikor?** A kiadás után, úgy, hogy a mostani kör a 0. szakasz négy kiegészítésével mindent rögzít. **Ajánlás: igen**; a négy kiegészítés a közös beírás része legyen.
2. **Mi az elsődleges forrás?** Elemenként egy soros szövegtáblák és javítási napló a gitben, SQLite-művelettel, szótáranként külön (D változat), lépcsőben. **Ajánlás: igen az L1-re; a többire a próba után.**
3. **Mehet-e a próba (3–5 óra) közvetlenül a kiadás után, a KU17 körei előtt, a hat sikerfeltétellel?** **Ajánlás: igen**; bukásnál az L1-nél megállunk, új kérdés nélkül.
4. **Elfogadod-e a „kiadható” hét feltételét, és hogy az első eladott modul a BDB legyen?** **Ajánlás: igen**; a vak minta küszöbe (2%) a te számod; a jogi átnézés (Thayer formázási réteg, LSJ, Sefaria) külön lépés, a te szavadra.

**Nem ellenőriztem:** beolvasztót, tesztet, kaput nem futtattam; a próbamásolatok naplóit nem láttam, ezért az azonosító-térkép szkriptje élő naplón nincs kipróbálva; a sornapló saját azonosítóinak kapcsolatát a listával nem néztem; az elemekre bontás bájtra pontos visszaírását nem mértem (csak a szósor-egyezést); az A szálat a 8f7d92b36 fejen mértem, a felhőben futó #1510 lehet újabb; a VPS-t nem néztem; a KI23.4 mérőpontjának száma még nincs; a session-óra megtakarítások becslések, a 14,5 óra, a 37 óra bontása és a 11 óra átvett szám; a SEMA szótári szakaszait címsor szinten és a 2.30 elején olvastam; a jogi kérdésekben nem ítéltem; a vevői igényt nem vizsgáltam.
