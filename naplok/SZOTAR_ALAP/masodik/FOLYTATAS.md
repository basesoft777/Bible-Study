# F241-KU28.9: folytatási pont, a beírás előkészítése (terv 6–8. lépés)

**Mért lelet: a valódi ítéletekkel a lista 7260 angol és 5759 magyar sor; az előző, írásjel nélküli változatból (7260 + 5531) a kapu 0-t utasított el. Az 1120 igehely-jelzésből 55 kerül be, 188 egy tanúval kint marad. A 614 üres magyar cellából 553 rendeződik.**

*proveniencia: scope=masodik/alap.tsv 8481 cseréje, leletek.tsv 1120 igehely-jelzése, bdb_szakasz_hu.tsv üres cellái | forras=masodik/cserelista.py, igehelyek.py, ures_hu.py, vegig.py | ts=2026-12-30*

## Itt folytasd (megállás 2026-12-31, a szerkesztő szavára: „a zárómérés után álljunk meg”)

**A szerkesztő kérése a munkamódra (2026-12-31): „alágensekben dolgozz”.** A folytatás az ő szavára indul.

**Kész, commitolva, push nincs; az `origin/main` (fba875282) beolvasztva:**
- A 2. adag (7260 angol, 5759 magyar csere), az angolul maradt szavak (157), a hét név szerint jóváhagyott hely (14 csere, lánc: `zart_hely`, DT-F241dpz).
- A piros helyek soronként átnézve (`piros_a.tsv`, `piros_b.tsv`). Valódi rontás: H4803 sz9 magyar (kettőzött könyvnév), H6601 három sorának útvonala (lánc: `piros_hely`), hat magyar cella zárójele (`rontas_zarojel.tsv`, a `sef_opus_bdb` láncban visszavonva és jól újra beadva; a keresés mind a 20 434 cserét nézte, angolban 0). Mind javítva.
- `bdb_vers_jelentes.py`: az eltérő hosszúságú szakasz is párosít; 14 hivatkozás javult (`parositas_valtozas.tsv`).
- `adat/szotar_hu_javitas.tsv`: 26 + 13 fölösleges sor törölve, 9 igazítva (`b78_valtozas.tsv`).
- Záró futás (2026-12-31): `ellenoriz.py` 35 rendben, 0 sértés; adatvédelmi sor 31 lépés, 0 bukás; `teszt_beolvaszto` 160 teszt, 0 hiba; a négy lánc utómérése RENDBEN. Piros csak a `teszt_folt_szamlalo` két WinError 1314 hibája (gépi jog).
- A vers-jelentés tábla 100 sora változott: 54 versváltozás szövegjavításból vagy párosításból, 46 egyéb (jelzés, útvonal, sorszám). A 46-ból csak minta lett elolvasva: a független ellenőr nézze meg.

**Hátravan, ebben a sorrendben:** E41 (`proza_allitas.py --frissesseg-ir`), E28 (a kiadott HAMART-001 és ISTENTISZT-001 változása soronként a szerkesztő elé; minta: `D:/Claude/Bible-Study/ku28-olvasas/lap_elonezet/ELTERES.md`), `lap_hibaszam.py`, `folt_kapu.py`, jelentés, független ellenőr (Opus), push, PR, zöld CI; a merge a szerkesztő jóváhagyásával, mert kiadott lapot érinthet.

**A szerkesztő elé, a lapváltozással együtt (nem javítva):**
- Három régi magyar hiba, nem a 2. adagból: H5953 sz7 „(vö. arab l. )” → „arab V.”; H8400 sz2 „arab ragozás, l. infinitivus” → „V. … infinitivus” (mindkettőt a Sefaria igazolja, második tanú nincs); H5471 sz2 „ἔ Αἰγύπτῳ” és „Ζωαν” (az angolban már ἐν és Σωαν).
- H4761 magyar: egy ismétlés maradt benne, amelyet az angolból a 2. adag törölt.
- H5920 23 magyar: „שָׁת,, 1Móz 41:33” és „פָּקִיד,, stb.”: kettőzött vessző.

Záró mérés (2026-12-30): ugyanaz az 500 véletlen angol szakasz, a modell a javítás előtt 229, utána 112 helyet jelez; ellenőrizetlen modelljelzés, a magyart nem méri (`zaro_meres.tsv`).

## Parancsok

- Próba az ítélet után: `python -u eszkozok/szotar_alap/masodik/vegig.py . D:/pardes_tanu/bdb/api D:/Claude/Bible-Study/ku28-olvasas/masodik/vegig_teljes --valaszok D:/Claude/Bible-Study/ku28-olvasas/masodik/teljes > D:/Claude/Bible-Study/ku28-olvasas/masodik/vegig_teljes.log 2>&1`
- Terhelési próba (minden csere elfogadva, írni nem tud): ugyanez `vegig_mind` mappával, `--valaszok …` helyett `--mind`.
- Írás: a próba parancsa `--ir` kapcsolóval, tiszta munkafán. Utána külön: `hu_illeszt.py`, `bdb_vers_jelentes.py`, `vers_szabaly_pont.py`, `ellenoriz.py`, tesztek, commit.
- Vége: `KILEPES <kód>` (0 rendben, 1 elutasított sorok, 2 hiba); számok: a munkamappa `osszesito.md` fájlja, a sorok: `elutasitott.tsv`, `kihagyott.tsv`; a beolvasztó naplója: `proba.log`.

## Állás

- `vegig_teljes2` (a valódi ítéletek: 7206 elfogadva, 1274 elutasítva, 1 az ellenőr miatt kint): 7260 angol, 5531 magyar sor, 0 elutasítás, `KILEPES 0`, 16 perc.
- **Fut:** `vegig_teljes3` a bővített párkapuval (írásjel, szóköz; DT-F241dpv): 7260 angol, 5759 magyar sor; a beolvasztó eredménye a `vegig_teljes3.log` végén lesz.
- A két korábbi megállító ok (már élő, azonos szövegű csere; belső fej jelét átíró csere) javítva, teszttel. A `--mind` futás ezután leállítva, mert a valódi lista végigment.

## Magyar párok (minden csere elfogadva)

- A bővített párkapuval 8477 angol és 6858 magyar sor (írásjel vagy szóköz: 248 csere; a 336 jelöltből 88 kimarad: 77 helyen nem csak írásjel változik, hanem betű, szám vagy héber mellékjel is, illetve a rész betű nélküli; 8 magyar szónak látszik; 3 egyéb). Az alábbi bontás a bővítés előtti állapot: 5954 angol cserének van magyar párja, 2524-nek nincs. Az új, szűkebb keresés (az írásjelek nélkül) 330 cserénél ad párt.
- Nincs pár, mert: az angol szó le van fordítva 1159; a magyarban már a jó alak áll 518; csak írásjel vagy szóköz változik 521 (ebből 336 helyen a hibás alak a magyarban is betűre ott áll); más alakú héber szó vagy szám 149; eltérő hely vagy darabszám 55; nincs átvihető rész 42; egyéb 80.

## Igehelyek (`igehelyek.tsv`)

| ítélet | darab |
|---|---|
| csak a javasolt versben áll a szó | 597 |
| csak a maiban | 18 |
| mindkettőben | 96 |
| egyikben sem | 202 |
| nem mérhető (nincs javaslat vagy feloldható javasolt hivatkozás) | 207 |

Az 597-ből: a Sefaria a mait támogatja 297 (DT-F241dpr: nem javítjuk), egy tanú 188, két tanú 55, nincs lecserélt hivatkozás 49, héber szó is változik 7, zárójel vagy megjegyzés 1.

- A kapu az 55 sort `SEFARIA_BDB` és `TAHOT` tanúval fogadja el; itt nincs mérési küszöb.
- A 188-hoz mért tanú kellene 98%-kal és legalább 50 vak hellyel. A meglévő `BDB_VERS_IGEHELY` csak a zárt listáján érvényes.
- A véletlen egyezés esélye (a javasolt fejezet hányad részében áll a szó): a kettő tanúsoknál medián 0,05, az egy tanúsoknál 0,08.

## Üres magyar cellák: rendezve az illesztőben (DT-F241dpw)

*proveniencia: scope=bdb_szakasz_hu.tsv 614 üres cellája; 7514 szakaszonként fordított Strong ismert határai | forras=masodik/ures_hu.py lista, pontossag, kerdes | ts=2026-12-30*

- A 614 üres cellából (címsor nélkül) 553 a saját szövegét kapja: a 30 jelnél hosszabb angolú 499-ből 446, a rövid 115-ből 107. Nyitva marad 61 (53 és 8).
- A szabály: `eszkozok/bdb_jelolt/hu_illeszt.py`, `ures_hatarok`. Mind a 8090 Strong összefűzött magyar szövege betűre azonos a maival; más cella kezdete nem változott, a határkapu 0 hiba.
- Pontosság olyan határokon, ahol a valódi hely ismert: 13 564 / 13 577 (99,90%), a többi 706 helyen a szabály nem dönt. A leggyengébb jel (az előző sor jellel zár) 98–99%.
- A nyitva maradt 61-nél 57 helyen a határ mindkét oldalán lefordított szöveg áll, közös jel nélkül. A kérdés kész (`ures_hu.py . kerdes D:/Claude/Bible-Study/ku28-olvasas/masodik/ures`), várt ára 0,22 USD, 2 kérés; hívás nem történt.
- A kérdést a 2. adag beírása UTÁN kell újraépíteni és feltenni: a beírás a magyar szöveget átírja, és az `itelet` lépés a megváltozott szövegű választ eldobja.

### Az éles beíráskor

1. `vegig.py … --ir`; utána `python eszkozok/bdb_jelolt/hu_illeszt.py --ts <nap>`. Addig ezen az ágon az `ellenoriz.py` 26. szabálya és a `teszt_hu_illeszt.py` `Kapu.test_naprakesz…` tesztje piros, mert a tábla a régi illesztővel készült.
2. Az üres cellák név szerinti listája is újraépítendő, különben az 53. szabály elavult listasort jelez: `python -c "import sys; sys.path[:0]=['eszkozok/bdb_jelolt','eszkozok']; import folytatas_jelolt as J; J.ures_lista('.', '<nap>', True)"`.
3. `bdb_vers_jelentes.py`, `vers_szabaly_pont.py`, `ellenoriz.py`, tesztek.
4. Az `adat/SEMA.md` 2.32 szakaszába ez kerül: „**Az üres sor szövege (F241-KU28.9, DT-F241dpw).** Az üresen maradt sor kezdetét a két nyelv közös jelei adják (`hu_illeszt.ures_hatarok`): az egymáshoz illesztett igehelyek és héber szavak közti résben a változatlan jelek (szám, alpontbetű, igetörzs, szigla, görög szó), a szófaj neve, az írásjelek sora vagy az egyetlen mondatvég; ennek híján az `eszkozok/bdb_jelolt/ures_hatar_itelet.tsv` ítélete (`strong`, `sorszam`, `kezdet_idezet`). A szöveg az előző sorból átkerül, nem kettőződik; a `proveniencia` jelzi: `a sor kezdete: <jel>`. A kétes sor üres marad.”

A lépések próbája másolaton: `D:/Claude/Bible-Study/ku28-olvasas/masodik/ures_proba.log` (vége: `KILEPES 0`; tesztenként egy sor a kilépési kóddal).

A teljes `teszt_beolvaszto.py` a párkapu bővítése után háttérben fut: `D:/Claude/Bible-Study/ku28-olvasas/masodik/teszt_beolvaszto.log`, vége: `KILEPES 0`. Az érintett három teszt (`test_y3i…`, `test_y3h…`, `test_y3e…`) külön zöld.
