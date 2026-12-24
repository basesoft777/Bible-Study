# F241 — a BDB-mérők átállítása a megszűnt javítótábláról (2026-12-24)

**Mért lelet:** 4 deklarált bemenet és 2 mérő (L11-SORREND, L12-BETUCSERE) olvasta a megszűnt `adat/bdb_forras_javitas.tsv`-t — az L11 ma újra mér: 9438 (a régi táblán 9173); az L12 viszont továbbra sem ad számot, mert a szabálytáblája más okból elavult (`ELAVULT`, kilépés 3).

scope=eszkozok/adatmero, eszkozok/ki16_szamlalo, eszkozok/elszamolas | forras=saját futás a `c731376a0` fejen, ág: claude/f241-merok-bdb, claude-opus-5-6 | ts=2026-12-24

## Tesztek előtte és utána

| teszt | előtte | utána |
|---|---|---|
| `adatmero/teszt_adatmero.py` | összeomlás a teljes mérésnél (`FileNotFoundError`), számolt eset nincs | végigfut: 449 eset, 14 bukás, egyik sem a megszűnt táblából |
| `ki16_szamlalo/teszt_adat.py` | 58 teszt, 1 hiba | 59 teszt, 0 hiba |
| `elszamolas/teszt_elszamolas.py` | 4 hiba | 4 hiba, ugyanaz a négy (az új próba zöld) |
| `ki16_szamlalo/teszt_generator.py` | 55 zöld | nem érintett, nem futott újra |

A brief jelzése (elszámolás 4, adatmérő 26, ki16 1) közül a 26 nem állt elő: a teszt az első hiányzó tábláig jutott.

## Mit mért, és mi a mai bemenete

| ok, hely | eredetileg | ma |
|---|---|---|
| L11-SORREND | a javítótábla `heber_sorrend` / `jelolt_marad` sorai | `adat/bdb_forras_jelolt.tsv` (SEMA 2.31), ugyanaz a szűrő. Sorok 19269 → 19363; `heber_sorrend` jelű 9173 → 9438, `geres_helyzet` 8883 → 8718, `sziglum_helyzet` 1213 → 1207 |
| L12-BETUCSERE, jelöltek | `pe_mem` / `res_dalet` / `atiras`, `jelolt_marad` | ugyanaz a tábla; 333 / 134 / 3 → 336 / 153 / 3 |
| HEBER-SORREND-MAGYAR-ATRENDEZ, BDB-GLOSSZA-ELSO-ALANY | csak a bemenetjegyzékben állt a tábla, a mérő nem olvasta | az elsőnél a ténylegesen olvasott `adat/bdb_szakaszok.tsv`, a másodiknál törölve |
| `ki16_szamlalo` L11 lapszámláló | rögzített kulcslista (KI22.8), élő táblát nem olvas | változatlan |
| `--epit-l11` (a kulcslista újraépítése) | a tábla `javitva` sorai is kellettek (a helyes sorrendek kizárása) | **értelmét vesztette alapforrás nélkül**: megnevezett hibával áll meg (kilépés 2). Új forrást nem jelöltem ki |
| `elszamolas` `javitoreteg` | „a nyers szöveg rossz, de a javítótábla javítja” | erre a táblára tárgytalan: a javítás a szövegben áll, az angol és a magyar réteg közvetlenül méri |

A ki16-teszt hibája nem a megszűnt táblából jött: a repó a D:, az ideiglenes mappa a C: meghajtón volt, és a relatív útvonal képzése elszállt. Javítva.

## Hiányzó bemenet: hangos hiba

- Adatmérő: a hiányzó, üres, csak fejléces vagy más oszlopú jelölttábla hiba. A bemenet-ujjlenyomat eddig csendben „nincs”-et írt a hiányzó fájlra; most hibával áll meg.
- `--epit-l11`: hiányzó, üres, más szerkezetű, `javitva` sor nélküli vagy kulcsot nem adó forrásnál kilépés 2, a rögzített lista érintetlen.
- Elszámolás, `tabla()`: nem csendes. A megszűnt táblára `JELZÉS`-t ír a stderr-re, és az utódok meglétét megköveteli; minden más hiányzó tábla hiba. A kódja nem változott. A jelentése viszont „0 sor”-t írt volna; ma „Tárgytalan, nem mért”.
- Az új próbák kis, saját mintán futnak, és a régi kódon buktak. Az L11 élő próbájából a beégetett 19269 kikerült: a darabot a teszt a táblából, a mérőtől független olvasással számolja.

## Ami piros maradt

**Adatmérő, 14 bukás:**
- 12: az L12 és a BDB-VERSHIV `ELAVULT`. A `konkordancia/Karoli_versmegfeleltetes.tsv` a KI23.13-mal változott, a `naplok/TANU_meres/bdb_szabaly_{l12,vershiv}.tsv` nem készült újra. Teendő: `python eszkozok/tanu/bdb_szabaly.py --ir` (itt nem írható). Próbaként, az elavulás-őrt a memóriában kikapcsolva, az L12 636-ot, a VERSHIV 565-öt ad; ez csak azt mutatja, hogy a mérő végigfut, mért értéknek nem vehető.
- 1: a `hibaokok.tsv` két oka nincs az adatmérő jegyzékében: `BDB-IRASJEL-MARADEK`, `VERSSZAM-MT-HIANY`. A felvétel a mérési táblák újraírásával (`adatmero.py --ir`) együtt járna, ezért nem végeztem el.
- 1: `pontcim`: a teszt a hibaszámot (90) a régi számláló jelöltszámával (681) veti össze; a mért érték a rögzítettel egyezik (90, 681). Ez a teszt összevetésének hibája, nem a BDB-tábláé; nem nyúltam hozzá.

**Elszámolás, 4 hiba** (egyik sem a megszűnt táblából):
- 57 új ítéletfájl nincs besorolva a `tablak.tsv`-ben (17 a `bdb_pr`, a többi a Thayer-, SECE- és versszám-láncé, ill. önálló napló).
- Az 1794 tárolt eltérésből a kiírt példák és két további hiba (`t1_d62`, `t6_azonos`) a SECE ítélettáblára mutat: ez a régi, ismert hiba.

## Teendő más fájlban

- `adat/hibaokok.tsv` L11-SORREND: ma 9173 / 9173 áll, a mért érték 9438; a KI23.9 zárása után újra kell mérni.
- `naplok/ADATMERO_meres/` (a `referencia.tsv` is) és `naplok/TANU_meres/`: újraírás a végleges adaton.
- `naplok/ELSZAMOLAS_meres/`: az újrafuttatás után a `teszt_elszamolas.py` `k2_nyitott` tételének a tárolt táblát néző része bukni fog, mert `bdb_forras_javitas` rétegű sor (ma 212) nem lesz. Azt akkor kell a mai szerkezethez igazítani.

## A független ellenőrzés két eltérése (javítás, 2026-12-24)

scope=eszkozok/adatmero, .claude/commands/lap-javit.md | forras=saját futás a `ea4868644` fejre épülő munkafán, claude-sonnet-5-6 | ts=2026-12-24

**1. `--ir` hiányzó bemenetnél.** Az `ir()` előbb minden deklarált bemenetet ellenőriz, mind az öt kimenetet a memóriában állítja elő, és csak utána ír (ideiglenes fájl, majd csere). A `--ir` hiányzó bemenetnél a mérés előtt, magyar hibával, 2-es kilépéssel áll meg. Próbasértés ideiglenes klónon (`bdb_szabaly_nem_hiba.tsv` elmozdítva): kilépés 2, az öt tábla SHA-256-a változatlan, `.tmp` fájl nem maradt. A tesztben: `proba_ir_hianyzo`.

**2. L11 = 9438, nem 9436.** A H4480 14. szakaszának két helye ma nyitott: a `bdb_szakaszok.tsv`-ben „14:9 יַפְרִחַ מַיִם מֵרֵיחַ” áll, a TAHOT szerint Jób 14:9 „מֵרֵיחַ מַיִם יַפְרִחַ”. A mérő most a `javitott_alak` mezőt is olvassa (ha az `indok`-ban nincs javaslat), ezért a két sor `geres_helyzet` helyett `heber_sorrend`; más sor jele nem változott (`sziglum_helyzet` 1207).

**Lap-javit 62. sor:** a mai helyre mutat (249 → 239 karakter). A 61. és a 65. sor a rebase utáni commitban javult (lent, „Kiegészítés”).

**Tesztek az alaphoz (`ea4868644`, klónban) mérve:** `teszt_adatmero.py` 460 eset, 14 bukás, a bukáslista az alapéval azonos; `teszt_bdb_egyreteg.py` 25 teszt, rendben (alapon is). Az `elszamolas` kódja nem változott, a tesztje nem futott újra.

## Nyitott kérdés

Az összetett okú nyitott sorok (`heber_sorrend+hivatkozas` 4, `hivatkozas+pe_mem` 4) beszámítsanak-e az L11-be, ill. az L12-be? Ma nem számítanak; a mérő megjegyzése darabra kiírja őket.

## Kiegészítés a rebase után (2026-12-24)

scope=eszkozok/teszt_bdb_zaras.py, .claude/commands/lap-javit.md | forras=saját futás a `7f4347178` fejre épülő munkafán, claude-opus-5-6 | ts=2026-12-24

- **`teszt_bdb_zaras.py`: 7 bukásból 6 maradt, és a 6 a main-en (`479c336ca`) is ugyanaz.** A hetedik (`test_ir_ketszer_futtatva_nem_duplikal`) teszthiba volt: a 2026-10-es, egyszeri `BDB_FORDITAS_zaras3.py` a nyers angol BDB-vel veti össze a magyart, amely a KI23.9 óta a gondozott táblát követi. A próba az ismételt írást méri, ezért ott a kapu ki van váltva; a szkript nem változott.
- **A kapu a gondozott angollal sem lenne egészben zöld** (próbamérés, 683 „teljes” BDB-sor, `jel` + `szoveg`, a gyakoriságszám nélkül): a nyers ellen 89, a gondozott ellen 226 sor megy át. A bukások egy része csak a hiányzó gyakoriságszám; a többi nincs besorolva.
- **Lap-javit 61. és 65. sor:** a javítás helye a forrásadat, a felmérés a mai táblákon keres.
