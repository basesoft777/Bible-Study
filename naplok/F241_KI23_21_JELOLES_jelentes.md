# F241-KI23.21 — a hamis BDB-szakaszok jelölése

**Mért lelet:** 708 sor kap jelet (574 `zarojel`, 134 `utalas`), 582 sor név szerint nyitott. Éles tábla nem változott. **A valódi naplón a visszajátszás és a táblapróba még nem futott le** (a gép sorában vár).

*Alap: `f9636c22d`. Proveniencia: `scope=adat/bdb_szakaszok.tsv, 36 621 sor | forras=eszkozok/bdb_jelolt/folytatas_jelolt.py; naplok/F241_KI23_21_JELOLES/ | ts=2026-12-24`. Modell: Claude Opus 5.6. Független ellenőrzés nem volt.*

## 1. A beolvasztó és az import (0. lépés)

A mai beolvasztó az új oszlopot elutasította. A kapitány döntése (A változat, 2026-12-24) szerint:

- `sema_nezet` név szerint csak a `folytatas` oszlopot hagyja ki, csak a `bdb_szakaszok.tsv`-ben, csak utolsó oszlopként, csak üres / `zarojel` / `utalas` értékkel. Más oszlop, más hely és más érték bukik; cserével az oszlop nem írható.
- Ha egy lánc alapjában az oszlop már benne van, a jel későbbi változása nem töri el a visszajátszást.
- A K1 kapu az `utomeres` kötelező része.
- Az importban a megváltozott forrásszövegű jelölt sor ütközés.

Tesztek: `test_jeloszlop_a_naplon_kivul`, `test_jeloszlop_az_alapban_is`, `test_k1_az_utomeres_resze` (kis próbarepón), `test_folytatas_jelu_sor_valtozott_forrasa_utkozes`.

## 2. Jelöltlista (1. lépés)

`naplok/F241_KI23_21_JELOLES/jeloltek.tsv`

| Osztály | Sor |
|---|---:|
| `zarojel` | 574 |
| `utalas` | 134 |
| nyitott: vegyes (a KI23.21 szerint hamis, szövegbeli bizonyíték nincs) | 404 |
| nyitott: csak a tervező listáján áll | 109 |
| nyitott: a tanú ellene szól | 36 |
| nyitott: nincs tanú | 33 |

- **Második tanú:** a Sefaria-BDB vagy a `BDB.lexicon`. Ha ellentmondanak, a Sefaria dönt (28 sor, köztük H2403/13): a lexikon a félkövér szám előtt maga is gépi blokkot nyit. Ez a saját technikai döntésem. 320 jelnél csak a lexikon a tanú.
- **A négy lap szavai:** H2403/13 és H2403/19, H7451/17 és H7451/22, H7843/10, H8034/8 és H8034/9. Mind jelet kap, az útvonaluk egyezik az előző soréval. A tervező hat sorához képest új: H2403/13.
- **1102 és 1161:** 990 közös, 283 eltérő sor, soronként okkal: `elteres_1102_1161.tsv`. A csak a tervezőnél álló 112 sorból 91 önálló utalósor. A csak a KI23.21-nél álló 171 sorból 113 törzsnévvel, nagybetűvel vagy héberrel nyit.
- **Útvonal:** 21 jelölt sor útvonala eltér az előzőétől; ezek a jel után az előző szakaszhoz kerülnek. Utánuk 8 jelöletlen sor (H0834/32, H5920/15–21) valószínűleg ugyanazt a hibás útvonalat viszi tovább; ezt a jel nem javítja.

**Vak minta:** `naplok/F241_KI23_21_JELOLES/vak/feladat.md` (240 tétel). Négy osztályból 50 sor és 10 kontroll: `zarojel`, `utalas`, `vegyes`, és a KI23.21 szerint nem hamis sorok. Az első kettő kontrollja rontás, amelyről a szkript ellenőrzi, hogy a megmutatott részletben látszik. A kulcs: `vak/kulcs.tsv`, az olvasónak nem adandó. Ítélet nincs.

## 3. Kód (2. lépés)

A közös szabály helye: `eszkozok/bdb_folytatas.py`. Ráállítva: a lap tagolója (`bdb_tagolas.py`, `lapgen/bemenet/gerinc.py`, `lexikon_general.py`), a `bdb_vers_jelentes.py` (a saját zárójel-szabálya csak a beírásig él), a `hu_illeszt.py` (az üres folytatássor indoka a `proveniencia` mezőben).

Magyar nézetben az olvasó tagolója az üres magyar cella helyére eddig angolt írt; most üresen hagyja.

**Más ágak teendője:**
- **#1516 kísérleti olvasó:** a sorokat `bdb_folytatas.logikai_szakaszok(sorok)` csoportjai szerint jelenítse meg, a szövegeket `osszefuz()`-zel; az üres magyar cella helyére ne írjon angolt.
- **N137 számláló (`claude/f241-ki25-1-generator`):** az N-t a logikai szakasz összes sorára számolja (`logikai_szakaszok`), ne egyetlen táblasorra.

## 4. Kapuk (3. lépés)

| Kapu | Hol | Mai állapot |
|---|---|---|
| K1 jelöletlen hamis határ, bizonyíték nélküli jel | `ellenoriz.py` 52., `utomeres` | zöld; 708 várt sor név szerint, a beíráskor ki kell ürülnie |
| K2 üres magyar cella csak indokkal | `ellenoriz.py` 53. | zöld; 632 üres cella (címsor nélkül): 300 várt, 332 indokolt |
| K3 angol a magyar kártyán, önálló folytatássor | `teszt_bdb_tagolas.py` `MagyarKartya` | zöld; várt kivétel a H9004, a magyar tábla újragenerálásáig |
| K4 hibaok | `folt_szamlalo.py --ok BDB-HAMIS-SZAKASZ` | 708, nyitott 582 |

A K4 táblasora nincs beírva, mert az `adat/` tábláit nem írom: `naplok/F241_KI23_21_JELOLES/hibaokok_sor.tsv`.

**Várt piros az ágon:** `teszt_hu_illeszt.py` `Kapu` négy tesztje (`test_elavult_szakaszforditas`, `test_hianyzo_strong`, `test_naprakesz_es_ts_fuggetlen`, `test_nem_bdb_sor_nem_bukik`) és várhatóan az `ellenoriz.py` 26. szabálya: a KI23.21 illesztője új, a `bdb_szakasz_hu.tsv` régi.

## 5. A beíró parancsa

`python eszkozok/bdb_jelolt/folytatas_jelolt.py ujraszamol --ts <nap> --ir` a KI23.5 és a KI23.7 után. Újraszámolja a jelölteket (az eltérés név szerint), beírja az oszlopot, újragenerálja a magyar illesztést, a határlistát és a versjelentést, kiüríti a várt sorokat, és lefuttatja a K1-et, a K2-t és a határkaput. Külön marad: a `hibaokok.tsv` sora, az SQLite-séma mintája, és a `HATAR_KIVETEL` fölösleges tételei.

## 6. Az oszloptól független mérések

`forras=naplok/F241_KI23_21_JELOLES/meres2.py | ts=2026-12-24`

- **KI23.5 és a 102 cella:** 23 közös cella (32 angol csere 18 cellán, 38 magyar csere 23 cellán).
- **Páratlan zárójelű magyar cella:** 1572, ebből 751 a tervező hamis sora vagy annak megelőzője.
- **BDB-ZAROJEL:** a szakaszhatár a találatait nem befolyásolja, mert a számláló szavanként összefűzi a szakaszokat.

## Zárás

**Fut, eredmény nélkül:** `proba_naplo.py` (a valódi napló visszajátszása, utómérése, visszavonása klónon) és `proba_tablak.py` (a generált táblák és a megjelenítés összevetése), egymás után a gép sorában. Ha az első bukik, a második nem indul.

**Nem futott:** a `push_elott.py`, a beolvasztó teljes tesztsora, lapgenerálás.
