# Közös adat-beolvasztó (F241-KI23.1)

Tanúkapus cserék a kanonikus táblákban, csak bővülő naplóval, visszajátszással és visszavonással. Tanú nélküli csere nem kerülhet adatba; a kapu megkerülésére nincs kapcsoló.

## Parancsok

Mindegyik fogadja a `--gyoker` kapcsolót (a repó gyökere). Alapértelmezés a próba: `--ir` nélkül semmi nem íródik.

```
python eszkozok/beolvaszto/beolvaszt.py beolvaszt CSERE.tsv --lanc NEV [--naplo UT] [--alap REF] [--elutasitott UT] [--ir]
python eszkozok/beolvaszto/beolvaszt.py visszavon NAPLO AZON --indok "..." [--ir]
python eszkozok/beolvaszto/beolvaszt.py visszajatszas NAPLO [NAPLO ...]
python eszkozok/beolvaszto/beolvaszt.py utomeres NAPLO [NAPLO ...]
python eszkozok/beolvaszto/thayer_proba.py
python eszkozok/beolvaszto/teszt_beolvaszto.py
python eszkozok/beolvaszto/teszt_beolvaszto.py --terv MAPPA [--gyoker MAPPA]
```

Kilépési kód: 0 rendben; 1 elutasított sor vagy bukott ellenőrzés; 2 szerkezeti hiba (semmi nem íródott).

## Csere-TSV

Oszlopok: `tabla, kulcs, mezo, elofordulas, regi, uj, ok, tanuk, indok, proveniencia`.

- `kulcs`: `oszlop=érték|oszlop=érték`, pontosan egy sorra illik. A `adat/forditasok.tsv` kulcsában kell a `szotar=BDB` vagy `szotar=Thayer`.
- `elofordulas`: `k/n`; a `regi` a cella akkori szövegében pontosan n-szer áll (átfedőn számolva), a k-adik cserélődik.
- Üres `regi`, `regi == uj`, tab és sortörés tilos; üres `uj` (törlés) szabad. A cserék sorban, egymásra épülnek.
- `indok` kötelező; `proveniencia`: `manual` vagy `scope=…`.

Javítható táblák: `adat/bdb_*`, `adat/thayer_*`, `adat/forditasok.tsv`, `adat/kulso/lxx_bridge.tsv`, `konkordancia/{SECE_,LSJ_,Karoli_,TAHOT,TAGNT,LXX_,Macula_}*.tsv`.

## Tanúk

Mező: tételek ` ;; ` jellel, egy tétel `NEV::hely::itelet::idezet`, az ítélet `igazol` / `cafol` / `nem_dont`. A nevek a `tanuk.tsv`-ben. Elfogadás: nincs `cafol`; a számító `igazol` tételek (nem szkennelt, nem a tábla családja, nem maga a javított tábla) legalább két családból jönnek, köztük legalább egy `szerkesztett`; minden számító idézet megtalálható a tanú fájljában a `hely` alatt (NFC, szóközök nélkül, legalább 2 karakter). A kulcsoszlop és a `proveniencia` oszlop szövege nem tanúság. Hiányzó fájl vagy mappa: elutasítás.

Okkódok: `tanu_nelkul`, `egytanus`, `nincs_szerkesztett`, `ellentmondo`, `tanu_ismeretlen`, `idezet_nincs_meg`, `alak_hibas`.

## Napló

Alapértelmezett helye: `<gyoker>/naplok/BEOLVASZTAS/<lánc>/naplo.tsv`. Első sora `# BEOLVASZTÁSI NAPLÓ | lanc=… | alap=<teljes commit-SHA> | fogyasztó nem olvassa`, a fejléc:

`azon, lanc, fajta, tabla, kulcs, mezo, pozicio, regi, uj, ok, tanuk, indok, proveniencia, vonatkozik`

`fajta`: `csere` / `visszavonas` / `szarmaztatott`. A napló csak bővül. A `szarmaztatott` sor a `forditasok.tsv` `forras_hash`-ét követi, ha egy szakasz `szoveg` vagy `jel` mezője változik, és a régi hash a szakasz SHA-1-e volt; a motor állítja elő, bemenetként nem adható meg.

## Visszavonás

Csak `csere` sor vonható vissza, egyszer. A hely a későbbi naplósorokon át a mai szövegre vetül; ha későbbi élő sor átfedi, a parancs megáll és megnevezi, mit kell előbb visszavonni. Tanú nem kell hozzá.

## Gyűjtőág: kész-jelölés

A láncok saját ágon dolgoznak, a gyűjtőágba `--no-ff` merge-dzsel mennek. Kész-jelölés: `terv_futtat.py kesz <szál> <task> --merge <a lánc merge-commitja>`; ekkor csak a lánc diffje mérődik. Nyitott (akár draft) gyűjtő-PR-ral (`--pr`) a diff az egész ágé: a többi lánc fájljai „írhatón kívül” esnek, hacsak a task nem függ (`fugg`) azoktól.

## Korlátok

- A kapu azt ellenőrzi, hogy az idézet ott áll a tanúnál, azt nem, hogy a cserét alátámasztja. A tartalmi ítélet a csere-terv készítőjéé és az ellenőré.
- A származtatott hash a tábla `(jel, szoveg)` alakjára számol. Ahol a fordítás a javítóréteg szövegére készült (`*_forras_javitas.tsv`; 2026-12-22-én BDB 2309, Thayer 15 szakasz), előbb a javítóréteg sorait kell beolvasztani: utána a hash magától egyezik. Ami a csere után sem egyezik, azt a parancs „FIGYELEM” sorban megszámolja.
- A Thayer-próba várt számai (17 220 / 1932) a Thayer-lánc (KI23.4) előtti adatra érvényesek; a lánc után a `test_h` várt értékét át kell írni.
- A `visszavon` és a hozzáfűző `beolvaszt` akkor fut, ha a munkafa érintett táblái = alap commit + ez a napló. Ha közben másik lánc is módosította ugyanazt a táblát, megáll.
- A `bdb_szakaszok.tsv` és a `thayer_szakaszok.tsv` generált: az újragenerálás a beolvasztott cserét felülírja. `javitassal` Thayer-soron a `sor_poz` előtti módosítás megtöri a javítótábla `elotte` igazolását.
- Thayer-beolvasztás a lapgennel együtt megy: a beolvasztott szövegre a B78 sorai már nem illenek (a lapgen megáll), és a `heber_sorrend` másodszor visszafordítaná a futamot.
- A `SEFARIA_BDB` tanú repón kívüli mappa; a `PARDES_TANU_BDB` környezeti változó átirányítja.
