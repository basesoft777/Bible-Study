# F241-KU28.9: folytatási pont, a beírás előkészítése (terv 6–8. lépés)

**Mért lelet: a valódi ítéletekkel a lista 7260 angol és 5759 magyar sor; az előző, írásjel nélküli változatból (7260 + 5531) a kapu 0-t utasított el. Az 1120 igehely-jelzésből 55 kerül be, 188 egy tanúval kint marad. A 614 üres magyar cellából 553 rendeződik.**

*proveniencia: scope=masodik/alap.tsv 8481 cseréje, leletek.tsv 1120 igehely-jelzése, bdb_szakasz_hu.tsv üres cellái | forras=masodik/cserelista.py, igehelyek.py, ures_hu.py, vegig.py | ts=2026-12-30*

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
