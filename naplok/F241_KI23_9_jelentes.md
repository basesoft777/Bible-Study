# F241 KI23.9 — a BDB-szótár javítórétegének beolvasztása: jelentés

**Hibajavítás (ok):** 0; folt (kézi sor/kivétel): 260

**Mért lelet:** 51 499 élő BDB-csere áll a gondozott adatban (51 524-ből 25 visszavonva), 0 bukó sorral; egyetlen hibaok sem zárult le, két ok száma nőtt a gyűjtőághoz képest (BDB-KONYVFELOLDAS 201 → 274, BDB-HIVATKOZAS-STRONG-NINCS 7183 → 7271), mert a tanúval nem igazolt hivatkozásjavítások a D76 szerint nyersre kerültek vissza.

*Gazda: claude-opus-5-6 (harmadik gazda); kódolás: Sonnet alágens. Célág: `claude/f241-egyadat-gyujto` (behozott fej: `80cb0dd9f`). Döntések: D76, D79, D92; `dontesek/uj/f241-ki23-9-bdb.md` (a, b, c). Folt: a javítótáblába a D76 miatt visszatett, név szerint álló sorok; 1118 sorból 575 az adatban áll, 258 visszakerült, 285 nyitott (`javitotabla_besorolas.tsv`).*

## 1. A beírás

| Mérce | Eredmény |
|---|---|
| tervezett változás a javító beírásban (`a59d18489`) | 1878 (szakaszok 895, fordítások 862, jelölttábla 121) |
| tanúkapun bukott, tanú elleni ellentmondás, tiltólistás élő csere | 0, 0, 0 |
| listán kívüli változás | 0: a két szövegtábla az alapból és a naplóból bájtra újraáll (`utomeres`: RENDBEN) |
| új jelöltsor / kikerült jelöltsor | 104 / 15 |

scope=bdb_pr/naplo.tsv, adat/bdb_szakaszok.tsv, adat/forditasok.tsv | forras=beolvaszt.py utomeres; cellánkénti összevetés a59d18489^..a59d18489 | ts=2026-12-23

**Négy szám** (az előd futása, 41 perc): angol 26668/26768, magyar 26131/26197, cikk (lap nélkül mérve) 874/882, olvasó 37064/38991. Nem tiszta: 49 bizonyított bukás, a többi nem mérhető. Nem létező versre mutató sor: 476 → 328, ebből 12 új.
scope=bdb_pr | forras=python eszkozok/azonossag/teszt_azonossag.py --negy-szam bdb_pr | ts=2026-12-23

**Hibaokok a gyűjtőághoz (`80cb0dd9f`) képest**

| Ok | Gyűjtőág | Ma | Magyarázat |
|---|---:|---:|---|
| BDB-KONYVFELOLDAS | 201 | 274 | romlott: nyersre visszavett, tanú nélküli hivatkozás (KI23.5) |
| BDB-HIVATKOZAS-STRONG-NINCS | 7183 | 7271 | ugyanaz |
| HEBER-SORREND-MAGYAR-ATRENDEZ | 2 | 29 | egyenként ítélve: romlott hely 0; 28 helyen csak az egyik nyelv javult, a másik változatlanul rossz (magyar 15, angol 13); 1 álpár |
| BDB-ZAROJEL | 519 | 513 | javult |
| BDB-IRASJEL-MARADEK (új ok) | 263 | 130 | javult; 30-as mintán mind valódi, 20 a fordított szórend mellé csúszott vessző (a „,;” → „;” csere ott nem javítás; KI23.5, KI23.7) |

scope=teljes adat | forras=eszkozok/folt_szamlalo.py --ok, eszkozok/hibaok_szamlalo.py --ok, mindkét fejen | ts=2026-12-23

## 2. Vak minta

Friss Opus-ítélők: párba átvitt hivatkozás 60/60, harmadik alak 50/50, alef 45/45, két könyvnév 19/19, „[…]” 59/60; a kettőzött könyvnév 12-ből 10 (egyenként ítélve, a két hibás nem íródott be). A 32 megváltozott „[…] ()”: 18 jó, 5 pontatlan helyű, 9 nem igazolt. A minőségőr 2114 soros M4-mintája nem készült el (döntés: c, 5. pont).
scope=bdb_pr csoportonként | forras=~/.pardes/ki23_9_atado2/m4, v98 (VPS) | ts=2026-12-23

## 3. Név szerint nyitott helyek (`naplok/BEOLVASZTAS/bdb_pr/`)

| Lista | Sor | Gazda |
|---|---:|---|
| `nyitott_cserek.tsv` | 796 | KI23.5 |
| `nyitott_kotesek.tsv` | 321 | KI23.5 |
| `nyitott_rafe.tsv` (új) | 621 (627 hely) | KI23.5 |
| `nyitott_szorend_atrendez.tsv` (új) | 29, ebből 24 két tanúval javítható | KI23.5 |
| `nyitott_kieg.tsv` | 15 | KI23.5, a H7121 a KI23.7 |
| `m1_hivatkozasok.tsv`, `elveszett` | 8 | KI23.5 |
| `javitotabla_besorolas.tsv`, `nyitott` | 285 | KI23.5, KI23.7 |

- **A 12 nem létező versre mutató új sor és a 8 elveszett hivatkozás** soronként ellenőrizve: a hibás alak mindenütt a gyűjtőág szövegtáblájában is ugyanígy áll, a javítását korábban a javítótábla adta megjelenítéskor. Nem a mi cserénk rontotta el. A H5750 sz4 (2Móz 4:18) és a H9000 sz18 (Zsolt 105:34) két tanúval már ma javítható volna.
- **H7121 sz40, hiányzó „(”:** a Sefaria mutatja („be read aloud (cf. Qal 4)”), de a beolvasztó szerkesztett tanút is kér, és a zárójelhez ilyen nincs. Ezért nyers, szöveghez kötött nyitott tétel; a lapon a javítótábla pótolja.

scope=a nyitott listák | forras=git show 80cb0dd9f és a mai táblák összevetése; Sefaria-archívum | ts=2026-12-23

## 4. Ami nem zöld

- **Minőségőr:** M2 (a jelölttábla és a javítótábla naplón kívüli), M4 (nincs minta), M5 3714 (a generált `bdb_szakasz_hu` nem esik a kivétel alá). M1 és M3 rendben.
- **Régi bukás, a gyűjtőágon is:** `teszt_szakasz_bemenet` `test_kezi_regi_sor_dt_f128f`.
- **Csendes nulla, itt nem írható fájlban:** `eszkozok/elszamolas/elszamolas.py` `tabla()`.
- **Nem ellenőrzött:** a mérő gyorsítása a nagy celláknál; a vak ítélők „szomszédos hiba” megjegyzései.

scope=6ebc18a21 | forras=eszkozok/minoseg/minoseg.py ellenoriz --lanc bdb_pr; a tesztek futása mindkét fejen | ts=2026-12-23
