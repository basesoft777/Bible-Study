# KI23.3 A szál — eszközök a beírás előtt

**Lelet: a rövidített KH-táblán a `karoli_kh_epseg.py` gyanús forrásversei 5105-ről 233-ra esnek, az `--osszevet` 23 079 eltérő sort ad; a KK4-lánc 925 versnél (üres javítótáblával 1361-nél) a régi állapotot állítja elő. Mindkettőre folt készült, a másolaton zöld.**

`scope=4 előkészítő tétel a 27e49ef4f fán, eldobható klónokon | forras=a lent megnevezett eszközök és tesztek futtatása | ts=2026-12-24` · mérte: claude-sonnet-5-6

## 1. `eszkozok/azonossag/naplo.py`: a kiürített LSJ-cella ága (beírva a munkafába)

- Az ág feltétele: `ok` = `lsj_potszoveg_torles`, a tábla `LSJ_teljes.tsv`, és a visszajátszott cella üres. Angol `J`, ha a mai cella üres, különben `R`. Olvasó `-`, csak a pontos „nem ad blokkot” üzenetre.
- Próba a valódi 652 cellán, a valódi mérővel (a javítótábla `modul_hash` = `e3b0c44298fc1c14`, `ellenoriz` 0 hiba): angol **652/652**, magyar, cikk és olvasó `-` 652, a négy szám rendben. A minőségőrt a próba kihagyta.
- Teszt: `teszt_azonossag_egyseg.py`, új `Kiurites` osztály (7 teszt); összesen 78, zöld (4 kihagyva). Az `ok`-feltétel kivételével a „nem kiürítésre szánt üres cella” teszt bukik.
- `--negy-szam sece`: a kimenet a módosítás előtt és után azonos (angol 98/100, a minőségőr bukik: régi állapot).
- `--vegig`: előtte és utána ugyanaz a 3 bukás (`test_h0423_mindket_nyelven`, `SeceFoproba` 2).

## 2. KK4 generátor: `folt/kk4.patch`

- A mai fán a generátor a kanonikus célra az elején megáll; más célra a `naplo_or` dobja el, írás nélkül. A lánc nyers kimenete a kanonikus táblától: 925 eltérő sor (924 más `igehely_mt`, 9 sor hiányzik); üres javítótáblával 1361 eltérő (273 hiányzik).
- A folt: a `javit()` után a zárolt sorok a kanonikus táblából (csak olvasva, a zár SHA-1-ével ellenőrizve), majd a versszám-napló visszajátszása, végül `naplo_or`. A kanonikus célra a tiltás marad.
- Folttal a kimenet **bájtra a kanonikus tábla** (sha256 `f6f93dbc…`), teli és kiürített javítótáblával is; `teszt_versmegf_javitas.py` 55/55 mindkét állapotban.
- A folt 3 új tesztet ad (`KK4Lanc`); folt nélkül mind a 3 bukik.
- Az alap a `ff31c1e48` (a `-kod` ág generátor-őre); nélküle a folt nem illeszkedik.

## 3. Károli-kereszthivatkozás: `folt/kh_eszkozok.patch`

Mérés a mai táblán (32 407 sor) és a `kh_sorlista.tsv` alkalmazása után (23 979 sor), mindkettő klónon.

| mérés | mai | rövidített, folt nélkül | rövidített, folttal |
|---|---|---|---|
| `epseg`: forrásvers | 19 817 | 13 132 | 19 817 |
| `epseg`: gyanús forrásvers | 5105 | 233 | 5105 |
| `gyanus_general`: gyanús / KH-sor | 5078 / 7971 | 229 / 236 | 5078 / 7971 |
| `osis_konverzio --osszevet`: eltérő sor | 0 | 23 079 (kód 1) | 0 |
| `teszt_karoli_kh_gyanus` (3) | zöld | 1 bukás, 1 hiba | zöld |
| `teszt_kesz_lap_hamart` (67) | 3 bukás | 5 bukás | 3 bukás |

- Folt nélkül a két további bukás: `test_kh_masolt_kapu_rontott`, `test_kh_reszlista_masolat`. Az `olvasoi_kapu.py` `KH_MASOLT` jelzése is ebből a mérésből él.
- A folt: mindkét eszköz a nyers HunKar-táblát olvassa (`karoli_kh_mek.hunkar_nyers`, teljes git-történet kell). A folttal a `teszt_karoli_kh_mek.py` 67/67 (2 új teszt; folt nélkül a rövidítést szimulálva mindkettő bukik). A mai táblán a folt nem változtat a kimeneten.
- Az `--osszevet` valódi bemenettel futott: `hunkaroli_rev.osis.xml`, HunKar@`0e244494`, sha256 `d54b72e4a0f7d63f464835a2ee0a988f386eccd40c0bc1dc56dec41e00b2b7bd` (csak az ideiglenes mappában).
- Más fogyasztói tesztek a mai és a rövidített táblán azonosak: `teszt_olvasoi_kapu`, `teszt_ellenoriz_32`, `teszt_f194_szopar`, `teszt_gyokerok_kapuk`, `teszt_szotari_gerinc` zöld; `teszt_f212_cs3` mindkettőn 1 bukás (`test_a_repo_hetet_fagyaszt`).

## 4. `szo_eredet.py` és `lsj_csonk` a 255 beírt cellával

- **Pontosan 32 Strong** ad mást a `lsj_fej_zarojel`-ben és a `kiolvas()` LSJ-sorában, mind a 255-ből; a lista egyezik a `LSJ_JAVITOSOR_PROBA.md`-vel. Zárójelet talál: 8 → 29 (25 új, 4 eltűnik, 3 más).
- Név szerint: G0153 G0455 G0499 G0611 G0664 G0680 G0905 G0998 G1097 G1595 G1766 G1888 G2041 G2159 G2255 G2292 G2461 G2560 G2571 G2774 G2947 G3016 G3062 G3359 G3539 G3627 G4511 G4754 G5072 G5150 G5320 G5493.
- Egyik sem áll az `elofordulasok`, `motivumok`, `lexikon_hivatkozasok` táblában.
- A lapgen szűrője után 14 szónál változna az LSJ-eredet-állítás, ha a lapra kerülne: G0499 G1595 G1766 G2159 G2292 G2461 G2560 G2571 G2774 G3062 G4511 G5072 G5150 G5320 (ebből G2159 `szurt`, G2560 `nincs` lesz).
- `lsj_csonk`: a 255 cellán **35 → 0**; a teljes táblán 36 → 1 (G1901), a 652 kiürítéssel 0. A kiürítés a zárójelen nem változtat.
- `teszt_szo_eredet.py` a beírt cellákkal 20/20.

## Nyitva

- A `konkordancia/Karoli_kereszthivatkozasok_README.md` 91. sora („A tábla a forrás XML-hez hű”) a rövidítéssel elavul; a beírás lépésében átírandó, a folt nem érinti.
- A futás közben a közös munkafában másik író is dolgozott (`naplok/BEOLVASZTAS/tobbi/`: `sornaplo.py`, a listák fejléce, `proba_beiras.py`, `olvaso_osszevet.py`, `folt/a_*.patch`). Ezekhez nem nyúltam; a méréseim a commitolt `27e49ef4f` fán futottak. A `kh_sorlista.tsv`-ben csak a fejlécsor változott, az adatsorok azonosak.
- Nem futott: lapgen, teljes gyors kapu, minőségőr az LSJ-láncra.
