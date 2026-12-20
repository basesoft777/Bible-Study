KÜLSŐ VÉLEMÉNY (Codex, programozás) | modell=gpt-6-luna | forrás=spawn_agent futtatási model paraméter | alagens=gpt-5.6-luna | commit=2ce83781cb75d87420e1b38ba2afd8fa15aa4765 | ts=2026-12-16T19:30+01:00

# Károli-szótövező · a tőváltó-diff javítóköre

## 1. Alapállapot

Az első diff utáni négy forrásfájlt és a 66 824 soros alapot használtam. A második diff két hibáját a külső másolatban javítottam. A `--teljes` eredeti számlálóval 2 606 találatot adott. A bővített számláló ugyanazon az alap táblán 2 973 találatot adott.

## 2. Családok és új jelöltek

A korábbi [családlista](KULSO_CODEX_karoli_tovalto_1_csaladok_2026-12-16.tsv) 408 sora 55 családhoz tartozik. Ebből 41 a korábbi jelölt, 367 a kiterjesztés új jelöltje. A családok közé tartozik például a vétek (57), a barom (48), a szamár (26), az álom (22) és az út (22). Az előző kör 30 új jelöltből álló saját mintájában 0 álpozitív szerepelt. A mostani vakpróba 10 további új jelöltet vizsgált.

## 3. A javítás hatása

A ritka tövek ágában a `-ból/-ből` ragot is elfogadja a szabály. A `csodadolgaiból` eredménye `csodadolog`, a `csudadolgokból` eredménye `csudadolog`. A `-ből` ragot az `öccséből` is teszteli. A `levének` igei kivétel szótári alakja `lesz`, régies múlt T/3 jeggyel. Az 1Krón 5:20, Zsolt 78:57 és Zsolt 106:36 szövegét ellenőriztem. A `levében` eredménye továbbra is `lé`.

| Mérés | Előtte | Utána |
|---|---:|---:|
| `--teljes`, eredeti számláló az alap táblán | 2 606 | — |
| `--teljes`, bővített számláló | 2 973 | 2 565 |
| Szótövezőtesztek | 19/19 az első diff után | 25/25 |
| Számlálótesztek | 46/46 az első diff után | 47/47 |
| `meres.py`, teljes független minta | 81/113 | 81/113 |
| `meres.py`, K tábla nélkül | 61/93 | 61/93 |

A nyolc oszlop soronkénti összevetése 411 változást mutatott. A 408 előre jelzett cél mind megvalósult, ebből 41 régi és 367 új jelölt. A korábban nem jelölt három sor a `juhaklokkal → juhakol`, `levének → lesz` és `rudakkal → rúd`. Ezeket a romlási arányban óvatosságból mind beszámítottam. Az arány 3/411 = 0,73%, az 1%-os határ alatt. Eltérő célra vitt jelölt és kizárólag kísérőadatban változott sor nem volt.

A generált tábla a másolaton készült. A [diff](KULSO_CODEX_karoli_tovalto_2026-12-16.diff) az első diff utáni forrásfájlokra alkalmazható. A `git apply --check --whitespace=error` sikeres volt. A régi diff a [v1 példányban](KULSO_CODEX_karoli_tovalto_2026-12-16_v1.diff) maradt meg.

## 4. Független ellenőrzés

A `gpt-5.6-luna` alágens csak a megkevert alakpárokat kapta meg, korábbi érték és indok nélkül. A 40 régi szándékolt javítás, 10 külön új jelölt és mindhárom korábban nem jelölt sor ítélete egyaránt `helyes`. A [vakellenőrzés TSV-je](KULSO_CODEX_karoli_tovalto_4_ellenorzes_2026-12-16.tsv) az ítéleteket a mérési adatokkal összekapcsolva tartalmazza. Ez egyetlen modell ellenőrzése.

## 5. Ami marad

A bővített számláló 2 565 találatából az előző besorolás szerint 2 326 `ragos_to`, 219 `alpozitiv`, 9 `ragtalan_igeto` és 11 `egyeb`. A következő vizsgálatra a `-nak/-nek` végű 1 370 sor kínálkozik, a ragos maradék 58,9%-a. Az igei személyragot, a névszói ragot és a tulajdonneveket érdemes külön vizsgálni.

Az előző összesítő a [v1 példányban](KULSO_CODEX_karoli_tovalto_2026-12-16_v1.md) maradt meg.
