# F245 jelentés — ismert helyi tesztbukások

**A szerkesztő szava:** „mehet , de mára ennyi” — a mért eredmény: a `main`-en (b2bc1371) helyben mért 8 bukó teszt (4 fájl, `--gyors`) és 1 a lassú `teszt_arculat.py`-ból, összesen **9 ismert helyi bukás** került a listára; ebből **3 a régi `pardes.db` miatt** (2026-11-23-i építés; friss, a mai main-ből épített adatbázison zöld), **0 a WSL és 0 a `markupsafe` miatt** (ilyen bukás ezen a gépen nem állt elő; a WSL `python3`-ban a `markupsafe` importálható), **6 más ok** (friss adatbázison is buknak: 4 a `teszt_bdb_vers_jelentes.py`-ban, 1 a `teszt_blokkfej.py`-ban, 1 a `teszt_arculat.py`-ban; N-F245a).

**Mért lelet:** 9 sor a `adat/ismert_helyi_bukasok.tsv`-ben; 3 + 0 + 0 + 6.

## Mérés

- `python eszkozok/teszt_futtat.py --gyors` a `main`-nel egyező fán (b2bc1371): 4 bukó fájl a 24-ből (`teszt_angol_javitott`, `teszt_bdb_vers_jelentes`, `teszt_blokkfej`, `teszt_pilot_aranymintaval`); `teszt_arculat.py` külön, a lassú sorból, szintén buk.
- Friss adatbázis: `sqlite_epit.py --mod teljes` a worktree-ből, WSL-natív úton (6 p 51 mp), `PARDES_DB`-vel újrafuttatva: `teszt_angol_javitott` és `teszt_pilot_aranymintaval` zöld (3 sor: régi `pardes.db`), a másik három fájl változatlanul bukik (6 sor).
- A CI az olvasó-tesztekből csak a `teszt_tervor.py`-t futtatja, ezért a CI-zöld nem mond semmit ezekről.
- Az F240 jelentés szerint az olvasó gyors tesztsora az ágból épített adatbázison zöld; a mérés ennek ellentmond (4 teszt az F240.L8 adatváltozása után). Ez az N-F245a-ban szerepel.
- A `teszt_blokkfej.py` sora (`BlokkfejKapu.test_main_elemei_az_agon`) **olvasói visszaesés lehet**: a rögzített leltár a G0264 „Magyar fordítás nincs · az angol eredeti áll.” sort láthatónak várja (`/szo/G0264`, `/Rom/3/23?szo=G0264`), a mai main nem adja. Az olvasó a próbalapig szünetel (integrátor, 2026-12-01); a tétel az N-F245a-ban marad.

## Eltérés a brieftől

A `minta` hatodik oszlop; a lista kulcsa `Osztály.metódus`. A `markupsafe`-, ill. WSL-bukásra nincs sor (nem mérhető a main-en).

## Független ellenőrzés — 1. ellenőrzés

ELTÉRÉS: 9 tétel

Brief: `F245_ISMERT_HELYI_BUKASOK_BRIEF.md` · tartomány: `origin/main...HEAD` = `ae3a77ba..f2235584` (3 commit) · szint: `teljes`.

A head-re nincs CI-futás, és a tiltásod miatt a `futtat.py`-t, a `teszt_futtat.py --diff`-et és a lassú teszteket nem futtattam. Egyedül a `python eszkozok/teszt_ismert_helyi.py` futott: 31 teszt, OK.

Az ELTÉRÉS-ek súlyossági sorrendben:

1. **A2 / „Talált hiba”:** a 9 sorból 6 a main valódi hibáját parkolja a listán, tétel nélkül; a `teszt_blokkfej` soránál olvasói visszaesés sem zárható ki. Ez tartalmi kérdés, az integrátor dönt róla.
2. **(2a):** a kapu „main-en mért” feltétele bármely main-SHA-val teljesül. Gépileg szűkíthető: a fájl és a `def <teszt>` létezzen a `megmert` commiton.
3. **(2b):** meglévő sor `megmert`, `ok` és `minta` mezője ellenőrzés nélkül átírható.
4. **(4) ellentmondás:** az F240 jelentés „zöld” állítása és a lista 5 sora nem lehet egyszerre igaz.
5. **(1a):** azonos metódusnév másik osztályban átcsúszik; ma nincs ütközés.
6. **(1d):** a `minta` oszlop a nevesített soron hatástalan, az ismert fájl kimenete pedig rejtve marad.
7. **(1c):** a `*` sor mintájának szűkségét semmi nem kényszeríti ki, és a `*` ágban nincs kilépésikód-feltétel; ma nincs `*` sor.
8. **(1b):** az `unexpected successes` kimarad a bukásszámból; ma nem él.
9. **F245.4:** a `teszt_futtat.py` bekötését csak szövegegyezés teszteli.

(A jelentés részletes táblázata — pontonként OK / ELTÉRÉS / NEM ELLENŐRIZHETŐ, fájl:sor hivatkozásokkal — a session átiratában áll; itt a lezáró, súlyossági sorrendű lista szó szerint. Nem ellenőrizhető maradt: a CI-futás a headre, a 8 sor oka futtatás nélkül, a lassú tesztek.)

## Válasz az 1. ellenőrzéshez

A 2–9. tétel javítva az F245.5 commitban (a 9 → viselkedési teszt a `fut()`-ra; a 2–3 → a kapu a `megmert` commiton a fájlt és a `def`-et is nézi, a módosított sor új sorként ellenőrzött; 5, 6, 7, 8 → `Osztály.metódus` azonosítás, érvényesülő `minta`, szűk `*` minta kilépési kód 1-gyel, `unexpected successes`). Az 1. és 4. tétel: N-F245a (`nyitott/uj/ismert-helyi-bukasok-f50af7.md`), a tartalmi döntés az integrátoré.
