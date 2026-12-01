# F245 jelentés — ismert helyi tesztbukások

**A szerkesztő szava:** „mehet , de mára ennyi” — a mért eredmény: a `main`-en (b2bc1371) helyben mért 8 bukó teszt (4 fájl, `--gyors`) és 1 a lassú `teszt_arculat.py`-ból, összesen **9 ismert helyi bukás** került a listára; ebből **3 a régi `pardes.db` miatt** (2026-11-23-i építés; friss, a mai main-ből épített adatbázison zöld), **0 a WSL és 0 a `markupsafe` miatt** (ilyen bukás ezen a gépen nem állt elő; a WSL `python3`-ban a `markupsafe` importálható), **6 más ok** (friss adatbázison is buknak: 4 a `teszt_bdb_vers_jelentes.py`-ban, 1 a `teszt_blokkfej.py`-ban, 1 a `teszt_arculat.py`-ban; N-F245a).

**Mért lelet:** 9 sor a `adat/ismert_helyi_bukasok.tsv`-ben; 3 + 0 + 0 + 6.

## Mérés

- `python eszkozok/teszt_futtat.py --gyors` a `main`-nel egyező fán (b2bc1371): 4 bukó fájl a 24-ből (`teszt_angol_javitott`, `teszt_bdb_vers_jelentes`, `teszt_blokkfej`, `teszt_pilot_aranymintaval`); `teszt_arculat.py` külön, a lassú sorból, szintén buk.
- Friss adatbázis: `sqlite_epit.py --mod teljes` a worktree-ből, WSL-natív úton (6 p 51 mp), `PARDES_DB`-vel újrafuttatva: `teszt_angol_javitott` és `teszt_pilot_aranymintaval` zöld (3 sor: régi `pardes.db`), a másik három fájl változatlanul bukik (6 sor).
- A CI az olvasó-tesztekből csak a `teszt_tervor.py`-t futtatja, ezért a CI-zöld nem mond semmit ezekről.
- Az F240 jelentés szerint az olvasó gyors tesztsora az ágból épített adatbázison zöld; a mérés ennek ellentmond (4 teszt az F240.L8 adatváltozása után). Ez az N-F245a-ban szerepel.

## Eltérés a brieftől

A `minta` hatodik oszlop; a lista kulcsa `Osztály.metódus`. A `markupsafe`-, ill. WSL-bukásra nincs sor (nem mérhető a main-en).

## Független ellenőrzés — 1. ellenőrzés

(A `fuggetlen-ellenor` jelentése szó szerint a következő commitban kerül ide; első sora: `ELTÉRÉS: 9 tétel`. A javítókör az F245.5 commitban: Osztály.metódus azonosítás, `unexpected successes`, szűk `*` minta, érvényesülő `minta`, a `megmert` commit tartalmi ellenőrzése, módosított sor újraellenőrzése, viselkedési teszt a `fut()`-ra, N-F245a a hat main-hibáról. Nyitva marad: a 8 sor oka a mérés szerint, de nincs külön diagnózis; az `ok` mezők a mérés tényét rögzítik.)
