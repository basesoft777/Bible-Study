# Sornapló a kereszthivatkozáshoz és az LXX-hídhoz (KI23.3) — SZÁRAZ PRÓBA

Az éles táblán semmi nem futott `--ir`-rel; adat nem változott.

`proveniencia: scope=Karoli_kereszthivatkozasok.tsv, Karoli_KH_javitott.tsv, adat/kulso/lxx_bridge.tsv, Macula_heber_*.tsv a mai fán | forras=naplok/BEOLVASZTAS/tobbi/sornaplo.py (a mellékmérések: ideiglenes mappa, manual) | ts=2026-12-23`

## Parancsok

```
S=naplok/BEOLVASZTAS/tobbi/sornaplo.py
python $S lista kh                                  # kh_sorlista.tsv
python $S tokenek --ki <tokenek.tsv>                # a mai 89 πρωι token
python $S lista hid --tokenek <tokenek.tsv>         # hid_sorlista.tsv
python $S <lista>                                   # próba, nem ír
python $S alkalmaz <lista> <napló> --ir             # napló + tábla (a napló útja kötelező)
python $S ellenoriz <napló>                         # tábla = alap + élő naplósorok, bájtra
python $S visszavon <napló> <s-NNNNN|mind> --indok "…" [--ir]
python $S ujramer <lista> [--tokenek <tokenek.tsv>]
python naplok/BEOLVASZTAS/tobbi/teszt_sornaplo.py   # 9 teszt, kb. 20 s
```

A lista és a napló alakja a `sornaplo.py` docstringjében. Egy napló egy táblához tartozik; az alap a naplóból és a mai
táblából visszafejthető. Ha a táblát a naplón kívül módosítják, minden mód megáll.

## Károli-kereszthivatkozás

- Törlés **11 080** (`kiesik` 11 034, `jelolt` 42, kettőzött 4), beszúrás **2 652** a tábla végére; marad 21 327, utána
  **23 979** adatsor, kettőzött STEP-kulcs 0. A törlések `sor_hash`-e egyezik a `kh_valtozas.tsv`-vel.
- A fogyasztói lánc (`egyedi` + `elfogad`) kimenete bájtra azonos, sorrenddel (23 979).
- **Ami mégis változik:** a „nem megerősített, kihagyva” számláló 11 076 sorról (6 723 forrásvers) 0-ra esik
  (`lekerdez.py` KH-fejsora, `lexikon_general.py:5509` → a lap hatókör-sorai, `lapgen` `elvetett`).

### Könyvnevek

A beszúrt 2 652 sor mind a normalizáló tábla alakjában van, az érintett 530 (13 könyv) is: **semmit nem írtam át**. A régi
alak a tábla sajátja. A maradó 21 327 sorból **4 976** tér el a normalizáló táblától (15 könyv); ezekben a könyvekben a kész
tábla két alakot hordoz.

| könyv (tábla → normalizáló) | maradó sor |
|---|---|
| Ésa → Ézs | 1194 |
| Mát / Máté → Mt | 951 / 190 |
| Csel → ApCsel | 662 |
| Ezék → Ez | 468 |
| Márk → Mk | 426 |
| Eféz → Ef | 346 |
| 1Thess → 1Thessz | 156 |
| Ezsdr → Ezsd | 144 |
| Bir → Bír | 129 |
| Nehem → Neh | 82 |
| 2Thess → 2Thessz | 70 |
| Siral / Sir → JSir | 67 / 1 |
| Malak → Mal | 47 |
| Énekek → Én | 26 |
| Agge → Hag | 17 |

A mezőt megjelenítő fogyasztók mind átalakítják (`hu_megjelenites`): `eszkozok/lekerdez.py:601`,
`eszkozok/olvaso_pilot/adat.py:203`, `eszkozok/lexikon_general.py:5507` (kiírás: 5557, 6692),
`eszkozok/olvaso_mockup/nav_kinyer.py:49`. A `eszkozok/lapgen/bemenet/kereszthiv.py` `_kh_cel` a könyvet a STEP-célból veszi,
a mezőből csak a számokat. A `sqlite_epit.py` a mezőt nem olvassa.

### `karoli_kh_mek.py osszevet` — a rövidített táblán NEM futtatható újra

Igen, a `Karoli_KH_javitott.tsv` ebből a táblából készül (`karoli_kh_mek.py:52`, `hunkar_sorok`). Ideiglenes mappába futtatva:

| | mai táblából | a rövidített táblából |
|---|---|---|
| sor | 35 200 (bájtra a tárolt) | 24 168 |
| `megerositett` HunKar+MEK | 21 315 | 23 967 |
| `megerositett` MEK | 2 652 | 23 |
| `kiesik` | 11 040 | 6 |
| fogyasztói lánc | 23 979 | 24 002 |

11 076 kulcs (a `kiesik` 11 034 és a `jelolt` 42) eltűnik, 2 652 csak-MEK sor hamisan két tanút kap, 10 `jelolt` MEK-sor
`megerositett` lesz, 44 új kulcs áll elő. A beírás előtt az `osszevet` bemenetét rendezni kell (az alap a naplóból
visszafejthető, vagy külön forrásfájl). Ugyanígy 4 teszt bukik a rövidített táblán (`teszt_karoli_kh_mek.py`, `RepoTablak`:
`test_e2_teljes_meres`, `test_egyedi_kulcs_szerint_a_fogyasztoknak`, `test_minden_hunkar_sor_pontosan_egyszer`,
`test_nincs_azonos_kulcsu_sor`; a mai táblán 63/63). A `karoli_kh_epseg.py`-t és a `karoli_kh_osis_konverzio.py`-t nem mértem.

**A kieső sorok megmaradnak:** a `Karoli_KH_javitott.tsv`-ben (`kiesik` 11 034, `jelolt` 42; csak amíg nem generálják újra),
a sorlista és a napló `regi` mezőjében, a git történetében.

## LXX-híd

- Tokenlista: **89** `πρωι` (mind LXX_OS + TAGNT; az LXX_OS nincs a tanújegyzékben).
- Módosul **2** sor, új 0, eltűnik 0:
  `H1242 G5459` 88 → 1, `H1242 G4404` 47 → 134. (A további 2 token `H7673`, ill. `H1241`: a híd küszöbe alatt.)
- Mind a 234 javítással: módosul 13, új 7, eltűnik 10. A 89-es híd ettől **30 sorban** tér el: a maradék 145 token javítása
  nélkül a híd ezekben a régit mondja, pl. `H1242 G5459` 1 (a teljes javítással megszűnik), `H1241 G2353` 15, `H6499 G3448`
  76 (helyette 97), és nincs benne a `G0071` új párjai (`H0935` 61 stb.).
- **Sorrend:** a híd-lista a javítás előtti hídból és Maculából készül. Alkalmazás után, javítatlan Macula mellett újra
  futtatva kétszer vonná le a különbséget; és amíg a 89 Macula-cella nincs beírva, a `bridge_sorok()`-ot hívó fogyasztók
  (`sqlite_epit.py:1060`, `bdb_adatblokk.py:281`, `olvaso_pilot/adat.py:182`) a megírt hídra még egyszer ráteszik a
  javítást. A híd sorai és a Macula-cellák egy lépésben írandók.
