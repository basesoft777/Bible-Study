# A bemenet-bukás terve, repóhoz kötve (2026-12-03)

*Író: `claude-opus-5-5` (kért: Opus, high), integrátor local_b0902eb7. Kiinduló: a szerkesztő javaslata („Szerintem a 3 motivumra kellene normalizálni , a többit meg majd megcsináljuk előről?”) és kifogása („mégis bebuktuk és most sem a repo-tartalmát veszed hanem emlékezből állitasz, és el akarsz végezni olyan feladatot ami már megvan”); a Fable-válasz: `naplok/FABLE_VALASZ_NORMALIZALAS_2026-12-03.md`. Munkát nem indít; a szerkesztő dönt.*

**Mért lelet:** a jelöltnapló jelölés-forrása nem rendezetlen. A régi generátor besorolója (`eszkozok/szerep_kizart.py:211–281`, `jeloles_oka`) mind a 9 motívum 599 elutasított vagy nyitott előfordulás-sorát besorolja, 0 hibával. Az ANTROP-001 B04-bukása abból jön, hogy az új generátor ezt a besorolót csak a 3 kész lapon előforduló fajtákra portolta (`eszkozok/lapgen/bemenet/vizsgalt.py:114`). A régi 21 ágból 8 ágnak és egy alesetnek (szókeresés TSK-val együtt) nincs párja az újban; ezekre 25 sor esik az 5 parkoló motívumban, a 3 kész motívumban 0. Az ANTROP-001-re a számítás 7 sort ad, ugyanazt a 7-et, amelyen a próbalap bukott. A normalizálás (új oszlopok, migráció) tehát nem a B04 hiányát pótolja. A hiány a portban van.

Mérőszkriptek (csak olvasnak, a repó gyökerével hívandók; mindegyik másodpercek alatt fut):
`naplok/NORMALIZALAS_meres_regi_besorolo.py`, `naplok/NORMALIZALAS_meres_hianyzo_agak.py`, `naplok/NORMALIZALAS_meres_b65.py`. Alap: 37b0384b (a main 65f4080f + a Fable-fájlok).

## 1. Mit mond a repó (mérve)

| réteg | mi van meg | mi hiányzik | szám |
|---|---|---|---|
| B04, a jelölés forrása | a régi besoroló 21 ága (`szerep_kizart.py:211–281`), és a DT674 („ne legyen olyan indok, hogy egyéb” / „sehol”, 2026-11-04) gátló kapuja, az `ellenoriz.py` 28. szabálya (`:1848–1900`), amely a CI E1-lépésében fut | az új besorolóból (`vizsgalt._jeloles`) hiányzó 8 ág és 1 aleset: rokon szópár ±1 vers, döntési fájl/tanulmány, BDB, nevesített tanító, Seol-ablak, visszakeresés, szókeresés TSK-val együtt, motívumközi mérés (0 sor), és az általános `scope=` szabály (0 sor) | 599/599 sor besorolható a régivel; az új ágak hiánya 25 sort érint: KIRALY 8, ANTROP 7, HODIT 4, ALVIL 3, TEREMT-002 3; a kész 3 motívumban 0 |
| B04, a mondat | a régi olvasói szövegek a besoroló ágaiban (pl. „gépi szópár-keresés: … (±1 vers)”) | a sablontáblában (`adat/lapgen_sablonok.tsv`, 1005 sor) a 7 sort érintő ágnak nincs mondata (keresve: `grep "±1\|tanító\|szótári felvetés\|Seol\|visszakeres"`; csak a tematikus sor van meg, `:989`) | 7 új sablonmondat, jóváhagyással |
| B65, az elutasítási ok cellája | a cellák előállító szkriptje: `naplok/F239_U3_nevtabla.py` (egy motívumra, `MOT='TEREMT-001'`, csak a hiányzó sort írja) | az 5 parkoló motívum `ok_cella` sorai | 15 címke: ALVIL 5, ANTROP 5, KIRALY 2, TEREMT-002 2, HODIT 1; a kész 3 motívumban 0. Az ANTROP 5-öse azonos a próbalap B65-leletével. |
| B47, a kézi forrásfájl | a jegyzék (`adat/lapgen_bemenetek.tsv`, 73 bemenet) és a névtábla `kezi_forrasfajl` típusa | az ANTROP-001 3 sora (`LXX_OS/…`); a többi parkoló **nem mérve** | 3 (ANTROP) |
| B56, megjelenítés | — | **nem mérve**, mert a felmérés renderelés nélkül nem látja (`naplok/218C_ANTROP001_PROBALAP_2026-12-03.md` „A felmérés határa”, a #1002 ágán) | ismeretlen |

Ugyanez a minta a kód más részein: 16 helyen áll „nincs portolva” vagy „a lapon előforduló” jelölés a `eszkozok/lapgen/` alatt (`grep -rn "nincs portolva\|nem portolt\|lapon előforduló"`, a tesztek nélkül). Ebből 6 a szótárkártyán van (`kartya_lap.py`), 6 az LXX-szakaszban (`szamitas/lxx.py`, `megjelenites/md/lxx.py`), 3 a szócikkekben (`szamitas/szocikkek.py`), 1 a B04-ben. **Ez a portolási hiányok kész leltára**: az új motívum várható bukásait nem kell újra felmérni, itt olvashatók.

## 2. Az előző terv lépései, egyenként

| # | lépés (a mai terv) | megvan | a repóban nincs | ítélet |
|---|---|---|---|---|
| 0 | leltár: a szabad szöveget olvasó bemenetek | `naplok/F218_GENERATOR_TERKEP_SPEC_2026-11-13.md`; `adat/lapgen_bemenetek.tsv` (73 bemenet); `eszkozok/lapgen/TERKEP.md`; a 16 „nincs portolva” jelölés; az egy motívumot mérő felmérő (`naplok/218C_ANTROP001_bemenet_felmeres.py`, a #1002 ágán) | oszlopszintű fogyasztás-napló (keresve: `eszkozok/lapgen`, `naplok/`; a Fable 6. javaslata) | nem kell új leltár; a B47 és a B56 mérése a nyitott kérdés (3. pont, C) |
| 1 | szerződés a sémában és parkoló lista | az értékkészlet a régi besoroló 21 ága és a DT674; a parkoló lista az `adat/lap_befagyasztas.tsv` (DT816: a 6 motívum „új cikkként, nulláról készül újra”) | a `SEMA.md` 2.4 a mezőt „szabad szöveg”-nek írja (`:350`), a besorolót és a 28. szabályt nem említi | séma-munka nem kell, legfeljebb a 2.4 sorának egy hivatkozása |
| 2 | migráció a 3 motívumra és íráskori kapu | a 3 kész motívum minden sora besorolható (0 hiba), a 28. szabály minden lapos motívumra fut (9 lap) | olyan kapu, amely az **új** besorolót futtatja minden soron (keresve: `_jeloles(` és `vizsgalt_sorok(` hívói; csak a generálás hívja, motívumonként); és a kanonikus író alakja (`eszkozok/jelolt.py:156`: `jelolt.py <szakasz>`) egyik besorolóban sincs ág (`grep -c "jelolt.py"` = 0 mindkettőben), ezért az első `jelolt.py`-vel írt sor a 28. szabályon is bukna | migráció nem kell; a kapu és a `jelolt.py`-alak ága hiány |
| 3 | a generátor a kódolt mezőt olvassa | — | a 8 hiányzó ág és az aleset (1. pont) | a port befejezése, nem átállás új mezőre |
| 4 | a 3 lap újragenerálása 0 eltéréssel | a hash-őr (`eszkozok/lapgen/hash_or_kapu.py`), a visszaesés-kapu (`visszaeses_kapu.py`) | — | a 3 kész motívum 0 sora esik az új ágakra, ezért a lapjuk várhatóan bájtra változatlan. A hash-őr ezt igazolja; külön migráció-igazolás nem kell. |

## 3. A Fable 19 javaslata a mérés után

- **Ami a mérés után tárgytalan:** 1, 2, 8, 9, 10, 19 (értékkészlet a módszerből, a 142 alak besorolása, két új oszlop, a migráció igazolása, „senki nem bontja a mezőt” kapu, a nyílt mag ellenőrzése). Az értékkészlet megvan és működik (599/599). Új oszlop nincs, így a nyílt mag sémája sem változik.
- **Ami megvan:** 13 (a „leképezetlen” sor megakasztja a lapot: a `BeNemSorolhato` és a 28. szabály ezt teszi), 15 (`adat/lap_befagyasztas.tsv`), 6 nagyobb része (a jegyzék és a térkép).
- **Ami hiány marad:** 7 és a 2. pont kapuja (az új besoroló minden soron); 18 (a B65 mérve: 15 címke); 11–12 (gyűjtő felmérés a B47/B56 rétegre); 3 (a ±1 verses rokon pár szerkesztői döntés: új mondat a lapon); 16 (az `IRANY.md` mércéje); 14 (a szótárkártya 6 „nincs portolva” ága: előre látható, nem mérve).
- **Nem ellenőriztem:** a 17. pont állítását (`naplok/F218_jelentes.md` G2, két tétellé nem vált figyelmeztetés).

## 4. A döntés (a szerkesztőé)

- **(A) A port befejezése, a mai adaton.**
  - Benne: a 8 ág és az aleset az új besorolóban; 7 sablonmondat jóváhagyással (a régi olvasói szövegből indulva); az `F239_U3_nevtabla.py` lefuttatása az 5 parkoló motívumra (15 sor, gépi); egy kapu, amely az új besorolót minden soron futtatja (a 28. szabály mintájára); a `jelolt.py`-alak ága.
  - A 3 kész lap a hash-őr szerint változatlan marad.
  - Becslés: 2–3 session, és a 7 mondat jóváhagyása. A B47 (3 sor) és a renderelési réteg ára ismeretlen.
- **(B) A te javaslatod: a 3 motívum normalizálása új oszlopokkal, a többi előről.**
  - A B04-et nem oldja meg jobban, mert a 3 kész motívumon a mai mezővel is 0 a hiba.
  - Az előről írt motívum ugyanezekbe a hiányzó ágakba ütközik, ha ilyen keresést használ: az ANTROP ±1 verses keresése ilyen.
  - Becslés: 4–6 session (Fable).
- **(C) Előbb mérés:** az ANTROP-felmérő (#1002 ág) futtatása az 5 parkoló motívumon, hogy a B47 és a többi bemenet-réteg is látsszon. 42 mp motívumonként, a gép sorában, kb. 0,5 session. Ez a megjelenítési réteget nem méri.

**Javaslatom:** az (A). A hiány mérve van, a kész lapokat nem érinti, és a módszer valódi keresésfajtáit (±1 vers, BDB, tanító) a lap ismerni fogja. Az előről írt motívumnak is ez kell.

Két kérdés a te szavadra, bármelyik változatnál:
1. A „javítás nélküli próbalap” mércéje (`IRANY.md` 1. pont) az (A) után nem tartható, mert a generátor ezekre az ágakra javul. Az ANTROP-001 újrafuttatása a port után próbalap legyen, vagy a mérce az első előről írt motívum legyen?
2. A ±1 verses rokon szópár (6 ANTROP-sor) új mondat lesz a lapon. Elfogadod-e mint a módszer keresésfajtáját?
