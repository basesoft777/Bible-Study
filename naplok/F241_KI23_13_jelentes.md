# F241 KI23.13 — versszámozás: a hiányzó vagy elcsúszott héber versszámok

**Mért lelet:** 924 Károli-vers héber (MT) száma volt hibás vagy hiányzó a 23 204-ből — mind javítva; 1 nyitott (Neh 7:68).

*Gazda: claude-opus-5-6; kódolás: Sonnet alágens; ellenőr: Opus, külön kontextus. PR: basesoft777/Bible-Study#1427, a `claude/f241-egyadat-gyujto` ágra. Alap: `c4d20be55`. Döntés: D60. ts=2026-12-22.*

## 1. Mi változott

| | Sor |
|---|---:|
| üres cella kapott héber számot | 895 |
| kitöltött, de elcsúszott szám javult (Ézs 9:1–20) | 20 |
| a táblából hiányzó vers pótolva (4Móz 13:1; Jób 39:1–3; Préd 2:1; 9:1–2; 12:1–2) | 9 |
| nyitottként jelölve (Neh 7:68) | 1 |

- 912 sort két szövegtanú egyező gépi mérése adott (TAHOT; a KJV Strong-szavai; mindkettő a Macula `ref` és `strong` oszlopához mérve). 12 sor egyenkénti ítélet: `itelet.tsv`.
- A 20 329 üres cellából 20 328 igazoltan azonos számot jelent: `ures_igazolt.tsv` (ezt olvassa a KI22.2 mérője).
- **A TAHOT Károli-kulcsa független a javított oszloptól:** az F85 a versmegfeleltető tábla KJV-oszlopát használta összevetésre, az `igehely_mt`-t nem követte; az Ézs 9-nél épp ellentmondott neki. A Macula `karoli` oszlopa nem volt tanú.
- **A két tanú együtt is tévedhet:** az 1Krón 6:1 és 6:16 (azonos magyar szöveg) mindkettőnél fel volt cserélve. A láncpróba fogta meg: a héber számoknak a Károli sorrendjében folytonosan kell nőniük. Ez most teszt.
- A tervező számaihoz képest: 881 helyett 912 gépi, 61 helyett 18 ítélet (12 írás, 5 marad, 1 nyitott). Az ő 26 + 20 el nem dőlt sorát a szomszédos versek közrefogása és a láncpróba döntötte el.

## 2. Hol él a javítás

- Csak a `konkordancia/Karoli_versmegfeleltetes.tsv`-ben. A javítótábla bájtra a main állapota (a kapitány döntése).
- Soronként visszavonható napló: `naplok/BEOLVASZTAS/versszam/naplo.tsv`, eszköze a `versszam_naplo.py` (`ellenoriz`, `visszavon`, `szamol`). Csak alakra közös: a `beolvaszt.py` nem tudja lejátszani, mert üres cellát tölt és sort pótol, és a KJV nincs a tanújegyzékében.
- **Minden csere a szándékolt sorba került:** 3561 naplósorból 3561, a git alap-táblájával és a kész táblával külön szkripttel összevetve; naplón kívüli változott cella 0. Meglévő sor kulcsoszlopa nem változott, kulcs csak a 9 pótolt sorban íródott.
- **A KI23.3-nak:** a `naplok/KAROLI_KK4_tabla_veglegesit.py` újrafuttatása a régi számokat adná; a `versmegf_javitas.py` őre (`naplo_or`) írás előtt megállítja. A javítótábla kiürítésekor ezt a generátort is rendezni kell.
- Új hibaok: `VERSSZAM-MT-HIANY`, előtte 925, utána 1. Az előtte-szám 925, nem 924, mert a számláló a nyitott Neh 7:68-at is hibának veszi.

## 3. A négy szám és az újramérés

Az azonosságmérőnek nincs `versszam` típusú mérője, ezért a láncot a saját teszt méri (`eszkozok/teszt_versmegf_javitas.py`, 40 teszt). A `teszt_azonossag.py` és a `minta.py --szamozas` a javítás előtt és után:

| | előtte | utána |
|---|---:|---:|
| nem mérhető Károli-szám a BDB-cikkekben | 9897 | 410 |
| biztosan jelöletlen héber szám | 39 | 31 |
| kétértelmű (Károli-számként is értelmes) | 224 | 238 |
| eltérő szakasz, cikk és olvasó: Thayer | 2046 | 2046 |
| eltérő szakasz, cikk és olvasó: BDB | 11 540 | 11 540 |

A kétértelműek közül 8 a korábban biztosnak vett 39-ből került át, 6 új.

### A 31 biztos hely — a szerkesztő dönt a javításukról

**26 javítandó:**

| Strong | a cikkben | Károli-szám | a nyers magyarban is áll |
|---|---|---|---|
| H0430 | Préd 4:17 | 5:1 | igen |
| H0834 | Préd 4:17 | 5:1 | igen |
| H1300 | Ez 21:33 | 21:28 | nem |
| H1581 | Neh 7:68 | 7:69 | igen |
| H1581 | Neh 7:68 | 7:69 | igen |
| H1980 | Préd 4:17 | 5:1 | igen |
| H2077 | Préd 4:17 | 5:1 | igen |
| H2077 | Préd 4:17 | 5:1 | igen |
| H2086 | Mal 3:19 | 4:1 | nem |
| H2543 | Neh 7:68 | 7:69 | igen |
| H3045 | Préd 4:17 | 5:1 | igen |
| H3254 | 4Móz 25:19 | 26:1 | igen |
| H3318 | 4Móz 17:23 | 17:8 | nem |
| H3772 | Náh 2:14 | 2:13 | nem |
| H3808 | Hós 2:25 | 2:22 | igen |
| H4046 | 4Móz 25:19 | 26:1 | igen |
| H4480 | Préd 4:17 | 5:1 | igen |
| H4480 | Préd 4:17 | 5:1 | igen |
| H6543 | Dán 6:29 | 6:28 | igen |
| H7126 | Préd 4:17 | 5:1 | igen |
| H7126 | Préd 4:17 | 5:1 | igen |
| H7131 | 4Móz 17:14 | 16:49 | nem |
| H7914 | Jób 40:31 | 41:7 | igen |
| H8100 | 2Kir 12:22 | 12:21 | nem |
| H8104 | Préd 4:17 | 5:1 | igen |
| H9009 | Préd 11:10 | 12:2 | igen |

**5 téves riasztás, nem javítandó:** a BDB itt a lovak és öszvérek versét idézi (az Ezsd 2:66 párja, a Maszóra elhagyja); ez a Károliban is a Neh 7:68. A mérő a tevék versének (MT 7:68) veszi.

| Strong | a cikkben | a mérő szerint | a nyers magyarban is áll |
|---|---|---|---|
| H0705 | Neh 7:68 | 7:69 | igen |
| H5483 | Neh 7:68 | 7:69 | igen |
| H6505 | Neh 7:68 | 7:69 | igen |
| H6505 | Neh 7:68 | 7:69 | igen |
| H7651 | Neh 7:68 | 7:69 | igen |

## 4. Lapok és próza

- **Jóváhagyott prózát nem érint.** Az ALVIL-001 prózája a Préd 9:12-t Károli-számmal idézi; az nem változott.
- **Motívumvers:** Préd 9:12 (ALVIL-001), 4Móz 13:34 (HODIT-001, MENNY-001).
- **Látható változás a mai lapszövegek alapján:** az ALVIL-001 Préd 9:12 sorában ma „nincs DBH-hivatkozás: versszámozás-eltérés” áll; újrageneráláskor ez megszűnhet, mert a héber szám (9:10) megvan.
- Érintett vers említése a mai kiadott lapokon (vers / hely): HAMART 24/69, ANTROP 7/7, ALVIL 3/17, MENNY 3/11, HODIT 2/9, TEREMT-002 3/6, ISTENTISZT 2/2, TEREMT-001 1/1. Ez említés, nem változás: lapot nem generáltam.

## 5. Engedélyezett hatókörbővítés (a kapitány döntései)

- `eszkozok/teszt_szakasz_cimke_levezet.py`: a Mik 5:1 elvárt héber száma 4:14 (tanú: TAHOT, KJV-Strong); a „nincs MT” ágat a Neh 7:68 őrzi.
- `eszkozok/tsk_kulcs.py`: csak a docstring.
- `adat/bdb_vers_jelentes.tsv`: generátorral újraírva; 162 054 sorból 8 változik, mind Neh 7:68, és a fejléc. Más tábla nem rögzíti a versmegfeleltetés hash-ét (a `thayer_vers_jelentes.tsv` sem).
- `adat/hibaokok.tsv`: egy új sor; ez a jelentés.
- `adat/szamlalo_meresek.tsv` (egy sor) és `naplok/K54_meres/VERSSZAM-MT-HIANY__2026-12-22.tsv`: az új hibaok kötelező mérése (E51). A 925 → 1-et az ellenőr a szerző számlálójával ismételte meg; független mérése a 924 javított versre szól.
- `naplok/MINOSEG_meres/vak_versszam.tsv`: a minőségőr kötelező vak mintája.

## 6. Független ellenőrzés

Egy kör, Opus-ellenőrrel (`fuggetlen-ellenor`, külön kontextus), saját méréssel, a mérőszkript nélkül.

- **A 924 sorban hibás héber szám nem volt.** A kitöltött, nem érintett 1951 cella és az üres cellák is egyeztek a saját igazításával; a Károli magyar szövegét közvetlenül is a Macula szavaihoz mérte.
- **7 tétel (magas 0, közepes 3, alacsony 4):** 5 javítva és lezárva (Neh 7:68 jelölése, Ézs 64:1 indoka, összevont versek listája, három tesztrés, a csak a szomszédokból következtetett sorok megjegyzése); 2 a hatókörön kívül, továbbadva (`bsb_import.py`, `konkordancia/README.md`).
- **A lezáró részben 1 új, alacsony tétel:** a `teszt_versmegf_javitas.py` nincs a CI-ban és a push előtti kapuban, továbbadva.
- **Minőségőr, vak minta:** 150 sorból 150 jó, 0 hiba; az ítélő az ellenőr, nem a szerző.

## 7. Nyitott és továbbadott

- **Neh 7:68:** a Macula héber szövegében nincs ilyen vers; a táblában nyitottként áll.
- **KU15.1:** az `eszkozok/fj2/bsb_import.py` R4-őre a javított táblával 50 további fejezetet jelezne (18 → 68), és a BSB újragenerálásakor kihagyná őket. Az őr feltevése hibás, a tábla jó. A mai BSB-adatot nem érinti.
- **A kapitány döntésére vár:** a `teszt_versmegf_javitas.py` bekötése a `push_elott.py`-ba és a CI-ba (3,6 mp). A láncpróbát és a visszaírás elleni védelem egy részét csak ez a teszt őrzi.
- **A `bdb_vers_jelentes.tsv` három sora** (H1581 kétszer, H2543) a tevék versénél Károli 7:68-at ír, helyesen 7:69; most bizonytalannak jelölve, a 26 javítandó között szerepel.
- **KI23.9** (övé a SEMA is): a `konkordancia/README.md` versmegfeleltetésről szóló része elavult.
- **Összevont versek:** 11 Károli-vers két héber verset fed, a cellában az első áll: `osszevont_versek.tsv`. Hét héber vers ezért azonos számmal ma is rossz Károli-versre mutat vissza (1Krón 12:5; 4Móz 30:1; Hós 2:3; 12:1; Jób 17:1; 37:1; Péld 12:1). Régi állapot.
- A Macula-táblák `karoli` oszlopa a régi táblából készült, nincs újragenerálva.
- **A javítás előtt is bukó tesztek:** `teszt_szakasz_cimke_levezet` (`test_alvil_72`, `test_istentiszt_33`), `teszt_bdb_vers_jelentes` (`test_karoli_f85_es_tahot`, `test_regi_oszlopok_bajtra_azonosak`), `teszt_szerepmatrix` (6), `teszt_sqlite_epit` (`test_11`).
- **Nem futott:** a teljes kapu és a lapgenerálás (a gyűjtő-PR-é).
- **A gyors kapun várt bukás, a gyűjtő-PR rendezi:** E56 F1 (elavult lapmérés) és F3 (a versmegfeleltető tábla a lapszámláló bemenete, ezért az alap újramérése is kell). Mindkettő négy lap újragenerálását kéri.

*(proveniencia: scope=teljes ÓSZ, 23 204 Károli-vers | forras=naplok/BEOLVASZTAS/versszam/versszam_meres.py, versszam_naplo.py; eszkozok/azonossag/minta.py --szamozas; a 31 hely ítélete manual | ts=2026-12-22)*
