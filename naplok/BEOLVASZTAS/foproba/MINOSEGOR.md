# A minőségőr alapja és az elfogadó parancsok (F241-KI23.26, 2. lépés; D114)

**Mért lelet:** a befagyasztott gyűjtőágon (`99f624faf`) a minőségőr a beírások nélkül is sérül: M1 és M3 rendben; M2 3, M4 3, M5 3736 hiba. A rögzítéshez **kilenc örökölt párt** kell elfogadni, nem hatot. A lenti parancs eldobható klónon 0-s kóddal lefutott.

`scope=99f624faf, alap: 23692f109712 | forras=eszkozok/minoseg/minoseg.py ellenoriz --lanc lsj; rogzit; PARDES_TANU_BDB beállítva | ts=2026-12-26`

## 1. Az alap
| Mérce | Mért | Mi ez |
|---|---|---|
| M1 igazolt hely | rendben (BDB 146 023 → 146 483; Thayer 55 489, változatlan) | – |
| M2 bájtazonosság | 3 hiba, 2 tábla | `bdb_forras_jelolt.tsv`: új tábla napló nélkül, 22 455 kulcs; `szotar_hu_javitas.tsv`: 861 kulcs |
| M3 arány | rendben (héber 89,56% → 93,74%; görög 88,03%, változatlan) | – |
| M4 vak minta | 3 hiba | két láncnak (`bdb_pr`, `listak`) nincs mintafájlja; a harmadik sor csak azt mondja, hogy a megadott láncnak még nincs változása |
| M5 szórend | 3736 hiba | mind a BDB tábláiban |

**A korábbi 4, 8 és 3736 oka:** az a szám az A listával beírt fáé, nem az alapé. Az A hozzáad 1 M2-hibát (a kereszthivatkozás négy kettőzött sora) és 5 M4-hibát (a saját láncai minta nélkül); az M5-höz semmit. Ezért volt mind az öt A-láncon ugyanaz.

**A 3768 és a 3736 oka:** a minőségőr a rögzített átemelt BDB-naplót csak a Sefaria-archívummal tudja igazolni. `PARDES_TANU_BDB` nélkül 32-vel több az M5-hiba (3768), és az elfogadó érték is más (`3768-c9ebc85e`). A vezérszkript a változót beállítja, és archívum nélkül megáll.

## 2. Jóváhagyásra: az elfogadó parancs, szó szerint
Egyszer fut, a főpróba előtt, a főpróba-ágon, a naplómappák átvétele **előtt**. A vezérszkript `elo` lépése ugyanezt adja ki az `elfogadas.tsv`-ből.

```
export PARDES_TANU_BDB=~/tanu_archivum/pardes_tanu/bdb/api
python eszkozok/minoseg/minoseg.py rogzit \
  --elfogad "bdb_pr:M4=90197-fbfdf940" \
  --elfogad "bdb_pr:M5=3736-01e38b64" \
  --elfogad "lancon_kivul:M2:adat/bdb_forras_jelolt.tsv=22455-af543cc8" \
  --elfogad "lancon_kivul:M2:adat/szotar_hu_javitas.tsv=861-344bb727" \
  --elfogad "listak:M4=1112-7022d235" \
  --elfogad "listak:M5=276-c2726cbf" \
  --elfogad "sece:M4=212-4108cde6" \
  --elfogad "versszam:M4=975-63f5a638" \
  --elfogad "versszam:M5=13-b948a3af" \
  --indok "<az elfogadas.tsv `elo` sorainak indokai>"
```

| Pár | Ok |
|---|---|
| `bdb_pr:M4` | a KI23.9 rögzített átemelt naplójának nincs `vak_bdb_pr.tsv` mintája (2105 sor kellene); a saját vak ítéletei a `naplok/BEOLVASZTAS/bdb_pr/vak/` alatt állnak |
| `bdb_pr:M5` | a BDB szórendje a Macula szomszédpárjain kívül; a beírandó listák egyik sort sem írták |
| két `lancon_kivul:M2` | a KI23.9 két táblája naplóalakú sor nélkül változott |
| `listak:M4`, `listak:M5` | a `bdb_pr/listak` segédlistái külön láncnak látszanak; az M5 sorai a `bdb_pr` sorai közt is ott vannak |
| `sece:M4`, `versszam:M4` | **új a hat párhoz képest:** van megítélt mintájuk, de a KI23.11, ill. a KI23.9 később is írta a táblát, ezért elavult. Az `ellenoriz` ezt nem jelzi, a `rogzit` igen |
| `versszam:M5` | 13 sor, a `bdb_pr:M5` része |

**Nem fogadja el:** az értékhez kötött, tehát más adatra ugyanez a parancs megáll. **Amit a jóváhagyás jelent:** ezek a hibák innentől az alap részei, a minőségőr többé nem jelzi őket. Az alternatíva (friss minták: 2105 + 317 + 150 + 165 sor vak ítélete) a főpróba egyik kérdésére sem felel.

**Jóváhagyás módja:** az `elfogadas.tsv` `jovahagyta` mezője (név, nap) a kilenc `elo` sorban, commitolva. „-” mellett az éles menet megáll.

## 3. Lépésenként
**A lépésenkénti hívás minta nélkül megáll** (kódból: `itelet_hibak`; mérve a 6. pontban). Hiányzó, üres vagy részben megítélt mintánál az `ellenoriz` és a `rogzit` is 1-es kódú. Ezért a futólap minden szótári lépés után mintát kér, és a következő lépés csak a rögzítés után indul:

1. `minta --lanc <lánc> --iro claude-opus-5-6` a lépés minden láncára (`lancok.tsv`, `minta` oszlop), commit;
2. független ítélet: friss Opus, nem az író; csak az `itelet` (`jo` vagy `hiba`), az `itelo` és a `megjegyzes` mezőt tölti;
3. `rogzit`, csak a lépés saját, jóváhagyott párjával. A `rogzit` minden mércét lemér, ezért külön `ellenoriz` nem kell.

„hiba” ítéletnél a sor visszavonva, név szerint nyitva, a minta törölve és újra sorsolva; a lista nem készül újra (D115 3.).

**Két buktató, a vezérszkriptben kezelve:**
- A szálak naplómappáiban a beírandó listáknak is van `tabla` és `kulcs` oszlopa, ezért a minőségőr naplónak, külön láncnak (`tobbi`, `csere`) olvassa őket: új mintát kérne, és a be nem írt sort is naplózottnak venné. Megoldás: a naplómappák átvétele **után**, a beírás előtt egy második `rogzit` fut, elfogadás nélkül; az alapban már álló sor nem számít.
- Ugyanez a szabály a B és a C kiegészítő naplóit (`kieg_m*.tsv`) is hatástalanná tenné. Ezért az `elo` lépés kiveszi őket, és a saját lépésük adja vissza, az adattal együtt.

## 4. Előre látható saját párok
Az értékük csak a lépés végén ismert; az elfogadás a mért értékkel, a kapitány jóváhagyásával kerül az `elfogadas.tsv`-be.

SAJAT_PAROK

## 5. Idő
Egy `rogzit` a VPS-en 190–250 mp, 1,7 GB memória (a `jelentes.md` 30–45 mp-e a kis alapé volt). Az `alap.tsv` 0,4 MB lesz, mert az elfogadott bukások szövegét is őrzi.

## 6. Mérve eldobható klónon
MERVE_KLONON
