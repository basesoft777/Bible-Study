# 241 KI22.14 — minőségőr

Lelet a `23692f109` alapon: a Biblia 121 249 BDB- és 52 082 Thayer-(Strong, vers) párt igazol; az ismert alakok aránya héber 86,7231%, görög 88,0299%.

Proveniencia: `scope=23692f109712 | forras=eszkozok/minoseg/minoseg.py rogzit | ts=2026-12-22` (a számok: `alap.tsv`).

## Hívás a KI22.2-nek és a láncoknak

    python eszkozok/minoseg/minoseg.py ellenoriz --lanc <név>

Kilépési kód: 0 = minden mérce teljesül · 1 = sérül (vagy a vak minta hiányos) · 2 = nem futtatható.

Menet egy láncnál:

1. A lánc előtt, ha a main adata a rögzítés óta lánctól függetlenül változott: `rogzit` (tiszta adaton).
2. A lánc naplót ír: `naplok/BEOLVASZTAS/<lánc>/*.tsv`, oszlopok: `fajl`, `kulcs`, és szükség szerint `indok`, `elveszett_vers`, `iro`. Ezt a KI23.1 beolvasztója adja; más oszlopnevű naplót az őr kihagy, és a változást naplón kívülinek veszi.
3. `minta --lanc <név>`: legfeljebb 150 megváltozott sor a `vak_<lánc>.tsv`-be; az `itelet` (`jo` / `hiba`) és az `itelo` mezőt nem az író tölti ki.
4. `ellenoriz --lanc <név>`.

## A számok és a terv eltérése

A terv 5. pontjának számait nem reprodukáltam; a mérőszkriptjüket a repóban nem találtam.

| Mérce | Terv | Ez az eszköz |
|---|---|---|
| Igazolt BDB-hely | 138 355 | 121 249 egyedi (Strong, vers) pár; 146 023 hivatkozás |
| Igazolt Thayer-hely | 55 503 | 52 082 pár; 55 489 hivatkozás |
| Héber ismert alak | 86,4% | 86,7% |
| Görög ismert alak | 92,45% | 88,0% |

Az őr a lánc előtti és utáni értéket ugyanazzal a szabállyal méri, ezért az abszolút eltérés a mércét nem érinti.

## Amit az őr nem lát

- M1 a `bdb_vers_jelentes` / `thayer_vers_jelentes` táblából mér. Ha egy lánc a szöveget írja, de a táblát nem generálja újra, az M1 nem jelez (ezt a generátorok frissesség-ellenőrzése fogja).
- M1 halmazt mér: ha egy szócikk ugyanazt a verset többször idézte, és csak az egyik vész el, nem jelez.
- M5 a Macula szomszédos szópárjait ismeri; versen átnyúló vagy nem bibliai fordulat új sorrendje HIBA lesz.
- A nyilvántartó táblák (`hibaokok`, `hibaok_kivetel`, `javitosor_ok`, `szamlalo_meresek`, `lap_hibaszam`) nincsenek mérve.
- A teszt nincs bekötve a `push_elott.py`-ba és a CI-ba (a fájlkörön kívül van).
