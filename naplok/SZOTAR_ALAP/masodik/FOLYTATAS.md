# F241-KU28.9: folytatási pont, a beírás előkészítése (terv 6–8. lépés)

**Mért lelet: a 8481 cseréből, ha mind elfogadott, 8478 angol és 6575 magyar listasor lesz; az 1120 igehely-jelzésből 55-nek van két független tanúja, 188-nak csak a TAHOT. A 470 üres magyar cella szövege nem hiányzik, a magyar párokat nem akadályozza.**

*proveniencia: scope=masodik/alap.tsv 8481 cseréje, leletek.tsv 1120 igehely-jelzése, bdb_szakasz_hu.tsv üres cellái | forras=masodik/cserelista.py, igehelyek.py, ures_hu.py, vegig.py | ts=2026-12-30*

## Parancsok

- Próba az ítélet után: `python -u eszkozok/szotar_alap/masodik/vegig.py . D:/pardes_tanu/bdb/api D:/Claude/Bible-Study/ku28-olvasas/masodik/vegig_teljes --valaszok D:/Claude/Bible-Study/ku28-olvasas/masodik/teljes > D:/Claude/Bible-Study/ku28-olvasas/masodik/vegig_teljes.log 2>&1`
- Terhelési próba (minden csere elfogadva, írni nem tud): ugyanez `vegig_mind` mappával, `--valaszok …` helyett `--mind`.
- Írás: a próba parancsa `--ir` kapcsolóval, tiszta munkafán. Utána külön: `hu_illeszt.py`, `bdb_vers_jelentes.py`, `vers_szabaly_pont.py`, `ellenoriz.py`, tesztek, commit.
- Vége: `KILEPES <kód>` (0 rendben, 1 elutasított sorok, 2 hiba); számok: a munkamappa `osszesito.md` fájlja, a sorok: `elutasitott.tsv`, `kihagyott.tsv`; a beolvasztó naplója: `proba.log`.

## Állás

- A 100 soros próba válaszaival végigfutott: 145 angol (55 igehely) és 113 magyar sor, 0 elutasítás, `KILEPES 0`, 4 perc 38 mp. Utána a listakészítő még változott (lent), azzal ez a próba nem ismétlődött.
- Az első `--mind` futást a beolvasztó megállította: egy azonos szövegű csere már élt a cellában (`ki23_7j-02202`), és ez az egész listát elutasítja. Javítva: az ilyen csere hosszabb környezettel megy.
- A második `--mind` futást (8533 angol, 6621 magyar sor) szintén a beolvasztó állította meg: egy csere (L00947, H0559 2: `263.1Say` → `263. 1. Say`) egy belső fej jelét írta volna át. Javítva: az ilyen csere kimarad (`belso_fej_jelet_irna_at`, 1 sor), így a mért 8478 angol sorból 8477 marad.
- **Nincs lezárva:** a harmadik `--mind` futás, utána a 100 soros próba a végleges kóddal (`vegig_mind.log`, `vegig_proba100.log` a `D:/Claude/Bible-Study/ku28-olvasas/masodik` mappában). Ha valamelyikben nincs `KILEPES`, újra kell indítani; a `HIBA` sor az első akadályt nevezi meg.

## Magyar párok (minden csere elfogadva)

- 5954 angol cserének van magyar párja, 2524-nek nincs. Az új, szűkebb keresés (az írásjelek nélkül) 330 cserénél ad párt.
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

## Üres magyar cellák (`ures_hu.tsv`)

- Ma 499 ilyen cella van (30 jelnél hosszabb angollal, címsor nélkül). A szövegük a `forditasok.tsv` `teljes` sorában megvan, az illesztő az előző sorban hagyta. A listakészítő ezt a sort olvassa, ezért `nincs_magyar_cella` ok egyszer sem fordul elő.
- A betöltés áthelyezés volna: 227 cellánál a határ egyértelmű, 272-nél nem. A rövid angolú 115 cellából 59 egyértelmű.
- A `bdb_szakasz_hu.tsv` generált tábla: éles betöltéshez a `hu_illeszt.py`-ba kell bekötni a szabályt.
