# F241 KI26.1 -- a záró kapuk kódja (beírás előtt)

Mért lelet: a javítóréteg-kapu a javítókör után 103 leletet ad (ebből 66 elszámolatlan mérés; bontás és indoklás: „Negyedik kör”); a KI26.1 ezzel nem kész. Az első három kör végén 93 lelet volt (7 nem üres javítótábla, 11 javítótáblát olvasó megjelenítési modul, 10 modul listán kívüli javító hívással, 1 cikkazonosítós feltétel, 64 elszámolatlan mérés), korábban 28 lelet és 20 jelzés; a lapmérő `--ki18-kapu` a TEREMT-001 és az ANTROP-001 lapon 5 és 1 találatot mutat (mind L11-SORREND, ma még `nyitott` ok, ezért F4 csak `--ki18-kapu`-nál).

Modell: claude-sonnet-5-6 (az első három kör; a tervsor kért modellje opus), claude-opus-5-6 (a negyedik kör). Lapgenerálás és lapgen-tesztsor nem futott.

## Kapu 1 -- nulla-mérce négy lapra (D98), módja: bukik (a meglévő E56 bővítése)
- `eszkozok/lap_hibaszam.py`: `LAPOK_MERCE` (HAMART-001, ISTENTISZT-001, TEREMT-001, ANTROP-001) az F4-ben, a kivételtábla F7-ében és ezzel az F9-ben; `LAPOK_KIADANDO` változatlan (kimaradt-tiltás, `--meres`/kilépési kód).
- Hozzáadás a brief betűjén túl: `--ki18-kapu` F4, ha a mérce lapja nincs mérve (kimaradt vagy nincs a motívumok közt).
- `teszt_lap_hibaszam.py`: új `T12NullaMerce` (6 teszt; a régi kóddal 4 bukik); három meglévő teszt az új mércéhez igazítva (`test_bukik_kesz_ok_a_teremt_lapon`, `test_kivetel_nem_engedi_a_novekedest`, `T8ZoldUt`).

Tesztek: `teszt_folt_kapu.py` 67 OK; `teszt_lap_hibaszam.py` 139-ből 138 OK az első teljes futásban, a `T8ZoldUt` javítás után külön OK (a teljes sor nem futott újra). PR-cím `[ELLENŐRZŐ]` előtaggal kell (E16: a diff a CI-fájlt érinti).

## Kapu 2 -- javítóréteg-kapu, módja: figyelmeztet (`adat/kapu_modok.tsv` `javitoreteg`)
- `python eszkozok/folt_kapu.py --javitoreteg`, a CI-ben külön lépés. `bukik` vagy hiányzó sor: kilépési kód 1.
- T: nem üres javítótábla (sorszám és olvasók). O: megjelenítési modul javítótáblát említ (név, azonosító, import, literál). C: cikkazonosítós feltétel. J: javító nevű függvény hívása, csak jelzés.
- Próbasértéses tesztek: `teszt_folt_kapu.Javitoreteg` (7 teszt).
- E44 miatt az `IRANY.md`-ben `kapcsoló: javitoreteg (figyelmeztet)` jelölő.
- A kapcsolótábla `szerkeszto_szava` mezője a D56 terv-jóváhagyó mondata; a `figyelmeztet` induló mód kapitányi döntés, ezt a mező kimondja.

## Nem üres javítótáblák (sor)
| tábla | sor |
|---|---|
| adat/lsj_forras_javitas.tsv | 1024 |
| adat/szotar_hu_javitas.tsv | 974 |
| konkordancia/Karoli_versmegfeleltetes_javitas.tsv | 436 |
| adat/bdb_igehely_javitas.tsv | 93 |
| adat/lxx_strong_javitas.tsv | 35 |
| konkordancia/BDB_etimologia_kezi_hatarok.tsv | 26 |
| adat/thayer_forras_javitas.tsv | 15 |

Üres: `adat/sece_javitas.tsv` (0 sor), de a `lapgen/bemenet/szotari.py` még olvassa (O-lelet). Az olvasókat a kapu kimenete soronként kiírja.

## Nem készült el, a brief körén kívül
A KI26.1 sorából: az "elszámolatlan lezárt mérés" kapu, az üres táblák törlése, a sorrend-szabály helye.

## Korlátok
- A javítás statikus, név szerinti keresés: a nem táblanevű javító függvény (például `bdb_rovidites`) csak akkor látszik, ha a neve "javit"-ot tartalmaz, és akkor is csak jelzés.
- A `bukik`-ra váltáshoz a kapcsolótábla és az `IRANY.md` jelölője együtt változik.

## Tartalmi kérdések (nem döntöttem)
1. `BDB_etimologia_kezi_hatarok.tsv` (kézi határok, a `_kezi` mintára esik): javítóréteg-e, vagy bemenő adat?
2. `adat/bdb_igehely_javitas.tsv` (93 sor) a KI26.1 írható listáján nincs: ki üríti?
3. A `sqlite_epit.py` 4 cikkazonosítós helye adatbázis-önpróba: kivétel-e a feltétel-tilalom alól? A terv 3. pontja hat ilyen feltételről ír, "szöveget egyik sem javít"; a `lexikon_general.py` 872., 3830., 7032. sora viszont megjelenítést vezérel.
4. `general.py:846` (HAMART-001) is lelet: a generátor belépőpontja beletartozik-e?
5. A J-jelzések közül melyik adatjavítás (például `nevelo_javit`, `geresh_javit` nem az)? Ami az, a `bukik` előtt leletté kell tenni.
6. A `kiejtes_kivetelek`, `kiejtes_heber_kivetelek`, `sece_homonim_alsor` kivételtáblát a kapu nem tekinti javítótáblának: jó-e így?

## Második kör (kapitányi döntések: `dontesek/uj/f241-ki26-1-kapuk.md`)
A „Nem üres javítótáblák” alatti rész és a „Korlátok” érvényes; a J pont, a kivételek és a „Tartalmi kérdések” helyett ez áll.
- Kivétel csak a `folt_kapu.JAVITORETEG_KIVETEL` zárt listán (tábla 4, feltétel 4, hívás 15); `teszt_folt_kapu`: fajtánként bukó próba és halott bejegyzés elleni próba.
- Listán kívüli javító hívás lelet (nincs többé JELZÉS): `gerinc`, `jelolt`, `kartya`, `szotar_javitas`, `szotari`, `lxx_strong_javitas`, `bdb_vers_jelentes`, `lekerdezesek`, `sqlite_epit`, `thayer_bemenet`.
- `BDB_etimologia_kezi_hatarok.tsv`: lelet marad, mert a `nyelvi_hatter` szöveget a lexikonlap a saját másolatából írja ki, és több sora eltér a mai BDB-szövegtől (például H0127, H7121: a mai szövegben álló arab szó vagy „[…]” hiányzik).
- `bdb_igehely_javitas.tsv` (93 sor): a KI23.5 beírása üríti; a KI26.1 nem, a tervtáblát ez az ág nem írta.
- `TEMATIKUS_SAJAT_SZO`: lelet; javasolt hely `adat/elofordulasok.tsv`, új `tematikus_szo` mező.
- Elszámolatlan mérés: az `elszamolas.jegyzek_hibak` a `--javitoreteg` része (`figyelmeztet`); a 64 hiányzó jegyzéksor pótlása nem készült el.
- Nem készült el: az üres táblák törlése és a sorrend-szabály helye.

## Harmadik kör (zárás)
- `teszt_folt_kapu.py` 73 teszt és `teszt_lap_hibaszam.py` 139 teszt zöld; az első, párhuzamos futásban `git commit` 128-as hibák jöttek (29, ill. 3), az újrafutásban nem ismétlődtek.
- A helyi gyors próba HIBÁT adott: a `folt_kapu.py --javitoreteg` CI-lépés hiányzott a `push_elott.py` lépéslistájáról; pótolva, `--ci-egyezes` rendben, `teszt_push_elott.py` zöld.
- Az `IRANY.md`-ben csak a kapcsoló-jelölő maradt.
- A helyi gyors próbát a kapitány leállította a gépsor foglalása miatt (nem bukás, nem zöld); a gyors kapu a VPS-en fut.

## Negyedik kör (2026-12-25): a független ellenőr öt eltérése (PR #1520)
1. **Cikkazonosítós feltétel.** Az írásmód helyett maga a szövegállandó a lelet: a cikkazonosító és a nagybetűs töve (`HAMART`) is. Az új próbák a régi kódon buktak (24 tesztből 47 hibajelzés, a részpróbákkal együtt), az újon zöldek.
2. **A vizsgált kör.** Benne van a `*_kapu.py`, az útról vagy névről betöltött modul, a `sys.path`-on át importált almappai modul, a sablon, a .js, a .css és a konfiguráció. Az álnéven importált, továbbadott, `getattr`-ral elért javító függvény is lelet. Feloldhatatlan betöltési út: lelet.
3. **A kivétel tartalma.** Minden kivételhez ujjlenyomat tartozik; új cikk, új adatjavítás vagy más függvénytörzs ugyanazon név alatt lelet. A megjegyzés és a sortörés nem számít.
4. **Leírások.** Az F4, az F7 üzenete, a 2.105, a 2.106 és az E56 sora a nulla-mérce négy lapját írja; a TEREMT-001 és az ANTROP-001 mércelap, nem kiadandó.
5. **Állapot.** A KI26.1 nem kész: hét javítótábla nem üres, az üres táblák törlése és a sorrend-szabály helye hátravan.

**A leletszám változása (93 → 103).** A gyűjtőág behozása +2 elszámolatlan mérés (64 → 66). A többi +8 új lelet, korábbi lelet nem tűnt el. A CI-ben mindkét szám eggyel több (94 → 104): az `eszkozok/terkep_kjv_kulcs_felmeres.py` a CI Python 3.11-ével nem elemezhető, a helyi 3.14-gyel igen.

| új lelet | mi az |
|---|---|
| `forditas_kapuk.py` (3) | eddig a neve miatt kimaradt: javítótáblát olvas, javítót hív, és a `naplok/` alól tölt be modult |
| `bdb_konyvfeloldas_javit.py`, `bdb_rokon_kieses.py` | javító nevű modul importja; ellenőrző eszközök, valószínű álriasztás |
| `lapgen/regresszio.py` | eddig név szerint kizárva; javítótáblát említ, valószínű álriasztás |
| `general.py` `NAPLO_ID_TERKEP` | cikkenkénti naplófájlnév a kódban |
| `nyilt_mag_export.py` `PELDA_MOTIVUM` | egy cikk a leírás példája |

Korlát: a több darabból összerakott azonosító, a „javit” nélküli nevű csere és a kivételbe vett kapcsoló új felhasználási helye nem látszik. Az `adat/lap_hibaszam_kivetelek.tsv` fejmegjegyzése ma is „a kiadandó lapon”-t ír; adattáblát ez a kör nem írt.
