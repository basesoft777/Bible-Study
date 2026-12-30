# F241-KI23.21 — a hamis BDB-szakaszok jelölése

**Mért lelet:** 705 sor kap jelet (574 `zarojel`, 131 `utalas`), 812 sor név szerint nyitott. Éles tábla nem változott. A valódi `bdb_pr` naplón a visszajátszás, az utómérés és a kiírt visszavonás a beírt oszloppal is a várt eredményt adta.

*A számok a független ellenőrzés (PR #1525) utáni javítókör mérései; az ellenőrzés előtti állás 708 jel és 582 nyitott sor volt. Alap: `f9636c22d`. Proveniencia: `scope=adat/bdb_szakaszok.tsv, 36 621 sor | forras=eszkozok/bdb_jelolt/folytatas_jelolt.py; naplok/F241_KI23_21_JELOLES/ | ts=2026-12-24`. Modell: Claude Opus 5.6; a javítókör (2026-12-25) Claude Sonnet 5.6.*

## 1. A beolvasztó és az import (0. lépés)

A mai beolvasztó az új oszlopot elutasította. A kapitány döntése (A változat, 2026-12-24) szerint:

- `sema_nezet` név szerint csak a `folytatas` oszlopot hagyja ki, csak a `bdb_szakaszok.tsv`-ben, csak utolsó oszlopként, csak üres / `zarojel` / `utalas` értékkel. Más oszlop, más hely és más érték bukik; cserével az oszlop nem írható.
- Ha egy lánc alapjában az oszlop már benne van, a jel későbbi változása nem töri el a visszajátszást.
- A K1 kapu az `utomeres` kötelező része.
- Az importban a megváltozott forrásszövegű jelölt sor ütközés.

Tesztek: `test_jeloszlop_a_naplon_kivul`, `test_jeloszlop_az_alapban_is`, `test_k1_az_utomeres_resze` (kis próbarepón), `test_folytatas_jelu_sor_valtozott_forrasa_utkozes`.

**Valódi napló** (klónon, a VPS-en, `d4aa33383`; `proba/valodi_naplo.log`): a visszajátszás oszlop nélkül, az oszloppal és a kiírt visszavonás után is egyezik. A visszavonás egyetlen sort írt, a jel nem változott. Ismeretlen érték és ismeretlen oszlopnév mellett megáll. Az utómérés a K1 miatt pirosat ad, amíg a várt sorok a listán állnak, kiürítve zöld.

A beolvasztó teljes tesztsora ugyanitt: 139 tesztből 138 zöld. A `test_q2_regi_lista_valtozatlan` a ritkított klón hiányzó naplófájlja miatt bukott; a teljes munkafán zöld.

## 2. Jelöltlista (1. lépés)

`naplok/F241_KI23_21_JELOLES/jeloltek.tsv`

| Osztály | Sor |
|---|---:|
| `zarojel` | 574 |
| `utalas` | 131 |
| nyitott: vegyes (a KI23.21 szerint hamis, szövegbeli bizonyíték nincs) | 404 |
| nyitott: a címszó folytatása, bizonyíték nincs | 228 |
| nyitott: csak a tervező listáján áll | 109 |
| nyitott: a tanú ellene szól | 36 |
| nyitott: nincs tanú | 33 |
| nyitott: a folytatás mellett valódi új fej is áll (H7533/9, H7725/48) | 2 |

- **Második tanú:** a Sefaria-BDB vagy a `BDB.lexicon`. Jelet az a sor kap, amelyet egyik felelő tanú sem tart határnak; 320 jelnél csak a lexikon, 7-nél csak a Sefaria felel, 28 az olvasott lista sora.
- **Ellentmondás (28 sor, köztük H2403/13):** a lexikon határt lát, a Sefaria nem; az ellenőr mind a 28 sort folytatásnak ítélte (`olvasott_folytatas.tsv`, soronként indokkal). **Jelet kapnak.** A szerkesztő 2026-12-25-én jóváhagyta (a kapitány továbbításában). Kérdés: „Mehet a #1524 beolvasztása, a rövidebb mondat, a 28 BDB-szakasz jelölése és az utódom indítása?” A válasza szó szerint: „Mind a 4”. Ez a F241-D62 3. pontja alóli kivétel, csak erre a 28 név szerinti sorra. A lista zárt (darabszám, lenyomat, soronként a szöveg hash-e): 29. sor vagy megváltozott szöveg megállítja a jelölőt. Minden más ellentmondó sor név szerint nyitott (ma ilyen nincs). Ha az A, B vagy C lista e 28 sor valamelyikének szövegét átírja, a beíró megáll, és a sort újra kell olvasni.
- **H7751/4 kikerült:** ha a sor eleje jelentéssel nyitó új törzsnév („Po`l. go …”), és az előző sor „below” vagy „above” szóval zár, a sor nem jelölt. Az ellenőr másik 14 ilyen sora mind jelölt (a H1004/5 az olvasott listáról).
- **228 címszó-folytatás:** név szerint a nyitott listán, saját okkal (`cimszo_folytatas.tsv`, motívum-oszloppal). A HAMART-001, ISTENTISZT-001, TEREMT-001, ANTROP-001 `elofordulasok.tsv` szerinti Strong-számait **egyik sem érinti**.
- **A négy motívum szavai:** jelet kap H2403/19, H7451/17 és /22, H7843/10, H8034/8 és /9, H7121/9, H8415/6, H5315/31, /35, /37, /40, /42, /43, továbbá az olvasott listáról H2403/13 és H5315/34. Nyitott: H2416/8 (tanú ellene), H2416/23 és H5315/6 (vegyes).
- **Az 1102 és az 1161 sor:** `elteres_1102_1161.tsv` (az ellenőrzés előtti összevetés).
- **Útvonal:** a jelölt folytatássor az előző szakaszhoz kerül. Megmarad a saját útvonala, ha az előző sor utolsó belső fejének pontját folytatja (H2351/6, H7426/5, H7650/6), vagy ha saját igetörzset hordoz, és az előző sor törzs nélküli `fej` (H2095/3, H2685/3, H4449/3). 8 jelöletlen sor (H0834/32, H5920/15–21) valószínűleg hibás útvonalat visz tovább; ezt a jel nem javítja.

**Vak minta, olvasva:** `vak/feladat.md` (240 tétel), ítélet `vak/itelet.md` (Claude Opus 5.6), kulcs `vak/kulcs.tsv`.

> `scope=vak/itelet.md × vak/kulcs.tsv, 240 tétel | forras=a két fájl összevetése azonosító szerint | ts=2026-12-25`
> 100 jelölt sorból (50 `zarojel`, 50 `utalas`) 99 folytatás; a téves a H7751/4 (T049). A 20 rontott kontrollból egyet sem ítélt folytatásnak (mind `N`). A 20 ismert folytatás mind `F`.
> Nem jelölt minták: a `vegyes` 50 sorából 46 `F`, 3 `O`, 1 `N`; a KI23.21 szerint nem hamis 50 sorból 46 `O`, 4 `F` (H6105/3, H7884/5, H7126/3, H8083/3).

## 3. Kód (2. lépés)

A közös szabály helye: `eszkozok/bdb_folytatas.py`. Ráállítva: a lap tagolója (`bdb_tagolas.py`, `lapgen/bemenet/gerinc.py`, `lexikon_general.py`), a `bdb_vers_jelentes.py` (a saját zárójel-szabálya csak a beírásig él), a `hu_illeszt.py` (az üres folytatássor indoka a `proveniencia` mezőben).

Magyar nézetben az olvasó tagolója az üres magyar cella helyére eddig angolt írt; most üresen hagyja. Ettől az igehelyek kettős számolása is megszűnt a négy lap szavainál, a magyar és az angol nézet száma most egyezik (`scope=bdb_tagolas.szeletelo_alak, a szócikk összes hivatkozása | forras=naplok/F241_KI23_21_JELOLES/proba_tablak.py | ts=2026-12-25`): H2403 282 helyett 269, H7451 174 helyett 169, H7843 156 helyett 137, H8034 292 helyett 215.

**Más ágak teendője:**
- **#1516 kísérleti olvasó:** a sorokat `bdb_folytatas.logikai_szakaszok(sorok)` csoportjai szerint jelenítse meg, a szövegeket `osszefuz()`-zel; az üres magyar cella helyére ne írjon angolt.
- **N137 számláló (`claude/f241-ki25-1-generator`):** az N-t a logikai szakasz összes sorára számolja (`logikai_szakaszok`), ne egyetlen táblasorra.

## 4. Kapuk (3. lépés)

| Kapu | Hol | Mai állapot |
|---|---|---|
| K1 jelöletlen hamis határ, bizonyíték nélküli jel | `ellenoriz.py` 52., `utomeres` | zöld; 705 várt sor név szerint, a beíráskor ki kell ürülnie |
| K2 üres magyar cella csak indokkal | `ellenoriz.py` 53. | zöld; 632 üres cella (címsor nélkül): 300 várt, 332 indokolt |
| K3 angol a magyar kártyán, önálló folytatássor | `teszt_bdb_tagolas.py` `MagyarKartya` | zöld; várt kivétel a H9004, a magyar tábla újragenerálásáig |
| K4 hibaok | `folt_szamlalo.py --ok BDB-HAMIS-SZAKASZ` | 705, nyitott 812 |

A K4 táblasora nincs beírva, mert az `adat/` tábláit nem írom: `naplok/F241_KI23_21_JELOLES/hibaokok_sor.tsv`.

**Várt piros az ágon, a beírásig** (ok mindegyiknél: a KI23.21 illesztője és kódja új, a generált tábla régi):
- `teszt_hu_illeszt.py` `Kapu`: `test_elavult_szakaszforditas`, `test_hianyzo_strong`, `test_naprakesz_es_ts_fuggetlen`, `test_nem_bdb_sor_nem_bukik`;
- `teszt_bont.py` `HuIlleszt`: `test_ellenoriz`, `test_osszefuzo_a_mai_adaton_valtozatlan` (a `bdb_szakasz_hu.tsv` nem a mai illesztő kimenete);
- `teszt_bdb_vers_jelentes.py` `test_bajtra_azonos` (a tábla fejlécében a kód-hash változott, a törzs azonos);
- az `ellenoriz.py` 26. szabálya.

**Régi piros, nem ettől az ágtól:** `teszt_bdb_vers_jelentes.py` `test_karoli_f85_es_tahot` és `test_regi_oszlopok_bajtra_azonosak`; az `f9636c22d` kódján is bukik.

## 5. A beírás sorrendje és a parancs

**Sorrend:** A lista → B lista → C lista → KI23.7 → a `hu_illeszt.py` egyszer, az utolsó `forditasok.tsv`-írás után → utána ez a PR és a jelölés. **A #1525 tehát a közös beírás után olvad be.**

`python eszkozok/bdb_jelolt/folytatas_jelolt.py ujraszamol --ts <nap> --ir`

Újraszámolja a jelölteket (az eltérés név szerint), beírja az oszlopot, újragenerálja a magyar illesztést, a határlistát, a versjelentést és az `adat/vers_szabaly_pont.tsv`-t, kiüríti a várt sorokat, lefuttatja a K1-et, a K2-t és a határkaput, és ellenőrzi, hogy az öt, átmenetileg üres szakasz (H3988/11, H5117/13, H5676/5, H5676/6, H6485/12) egyike sem üres. Idegen `--gyoker` mellett `--ir` minden írás előtt megáll. Külön marad: a `hibaokok.tsv` sora, az SQLite-séma mintája, és a `HATAR_KIVETEL` fölösleges tételei.

**Próba a javítókör után** (eldobható munkafa, `8e0c4097a`, `ujraszamol --ts 2026-12-25 --ir`, 2026-12-25): kilépési kód 0, a jelöltlista nem tér el a commitolttól, 705 jel beírva, 102 cellás határlista, K1, K2, határkapu és az öt szakasz rendben, a `teszt_bdb_folytatas.py` a beírt állapoton is zöld. Négy `adat/` tábla íródik (`bdb_szakaszok`, `bdb_szakasz_hu`, `bdb_vers_jelentes`, `vers_szabaly_pont`); a repó tábláit nem írtam.

## 6. Az oszloptól független mérések

`forras=naplok/F241_KI23_21_JELOLES/meres2.py | ts=2026-12-24`

- **KI23.5 és a 102 cella:** 23 közös cella (32 angol csere 18 cellán, 38 magyar csere 23 cellán).
- **Páratlan zárójelű magyar cella:** 1572, ebből 751 a tervező hamis sora vagy annak megelőzője.
- **BDB-ZAROJEL:** a szakaszhatár a találatait nem befolyásolja, mert a számláló szavanként összefűzi a szakaszokat.

## 7. Táblapróba klónon

`proba_tablak.py`; a végleges kód (`649744287`) futása, 2026-12-25: minden pont a várt eredményt adta. Napló és eltéréslisták: `proba/`.

1. **Az oszlop beírása után, a régi kóddal** a `bdb_szakasz_hu`, a `bdb_vers_jelentes` és a `vers_szabaly_pont` törzse bájtra azonos, a teljes szócikk nézete is. A `#` fejlécsorok hash-e változik.
2. **Az új kóddal, oszlop nélkül** ugyanez a három tábla szintén azonos.
3. **A beírt állapotban** a négy lap szavaira egyik táblában sincs eltérő cella. Összesen: `bdb_szakasz_hu` 282 `proveniencia`-cella; `bdb_vers_jelentes` 158 `utvonal`, 97 `szakasz`, 137 `bizonyossag`; `vers_szabaly_pont` 0.
4. **Megjelenítés:** a szótári kártya 16 szónál tér el, a négy lap szavainál nem. Az olvasó magyar fája 255 szónál tér el, a négy lap szavainál csak a fenti kettős szövegben és számban.
5. **Kapuk és tesztek a beírt állapoton:** K1, K2, határkapu, az `ellenoriz.py` 26., 52. és 53. szabálya és hat tesztfájl zöld, a két régi piros kivételével.

A korábbi futások két hibát találtak a saját kódomban (a belső fej utáni útvonal: H7650, H7426, H0559); mindkettő javítva.

## Javítósorok a beírásban (2026-12-28)

**Hibajavítás (ok):** 21; folt (kézi sor/kivétel): 3

- A javítás az okán, a beolvasztás listáiból áll be: az `LSJ-PERSEUS-ATIRAS` számlálója 276-ról 255-re megy. A maradék 255 találatból a menet saját ítélete szerint 181 valódi, 74 álpozitív; független mérés még nincs. Az ok `nyitott`.
- A 15 módosult LSJ-javítósor ehhez az okhoz kötött. Két régi B78-sor (H0558/2, H7235) új kulcsot kapott, a meglévő `BDB-ZAROJEL` okhoz kötve; új hibát nem javítanak.
- A 3 a kapu mérte kézi (`manual`) sorok száma a két régi sorral együtt (`folt_kapu.py`, `kezi_db`); új kivételsor nincs.

`scope=a főpróba végállapota (száraz menet), 99f624faf..HEAD | forras=eszkozok/folt_kapu.py vizsgalat; eszkozok/folt_szamlalo.py --ok LSJ-PERSEUS-ATIRAS | ts=2026-12-28`

## Zárás

**`push_elott.py --lepes E2-E39`:** az E9 és az E37 jelzése javítva, utána helyben nem futott újra. **Az E56 piros marad:** a lapszintű hibaszám mérése régi (`a5e02be`), a kapu pedig a lapkód változása miatt újramérést kér. Az újramérés lapgenerálás, és az `adat/lap_hibaszam.tsv`-t írja, ezért nem végeztem el; döntést kér, hogy a beírás utánra maradjon-e.

**Nem futott:** lapgenerálás és a lapgen-tesztsor (a `gerinc.py` és a `lexikon_general.py` egy-egy sora változott), a teljes `push_elott.py`.

**Marad:** a beírás a fenti sorrendben; a K4 sora a `hibaokok.tsv`-be.
