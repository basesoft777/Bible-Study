# F241-KI23.21 — a magyar BDB-szakaszok hibás illesztése

**Mért lelet:** 86 sor (47 szó) magyar szövege vagy annak része másik lap-szakaszban áll; a javított illesztő próbamásolaton 102 cellát (41 szó) tesz helyre. Adattábla nem változott. A hamis angol szakaszok gépi besorolása: 1161 sor (715 szó).

*Alap: `43711bf17` (a gyűjtőág). Proveniencia: `scope=adat/bdb_szakaszok.tsv + adat/bdb_szakasz_hu.tsv, 36 621 sor | forras=naplok/F241_KI23_21/meres/ | ts=2026-12-24`. Modell: Claude Opus 5.6.*

## 1. Az üres cellák

Az 1208 üres magyar cellából 576 címsor, amelynek a szövege a szócikkfej elején áll. A többi 632 besorolása:

| Osztály | Üres | Van magyarja |
|---|---:|---:|
| hamis: a nyers forrás mondat közben tört bekezdést | 407 | 754 |
| hamis, ellenőrzendő | 3 | 5 |
| címszó folytatása (címszó / szófaj külön sorban) | 59 | 177 |
| utalósor („מַשֶּׁה see נשׁה”) | 85 | 1399 |
| valódi bekezdés | 27 | 133 |
| megjegyzés („Note.”) | 20 | 37 |
| valódi, jeles szakasz vagy szócikkfej | 17 | – |
| jelöletlen igetörzs („Hithpa.”) | 10 | 31 |
| valódi alcímszó | 4 | 9 |

Név szerint: `naplok/F241_KI23_21/angol_szakasz_osztaly.tsv`. Ez a táblázat váltja az első jelentés becslését (380 biztos, 252 vegyes, 666 magyarral bíró sor); a 252 vegyes sor is itt van szétválogatva. A besorolás gépi, vak mintával nem ellenőrzött.

**Gyökér.** A nyers `DictBDB.json` a félkövér szavak előtt bekezdést tör, az utalásoknál is: `see רֹעַ </p><p><b>4</b>); …` (H7451). Az `eszkozok/bdb_jelolt/bont.py` `strong_sorok` függvénye felismeri, hogy ez nem fej (`fej_valodi`, `hamis_fej_kornyezet`, `lexikon_szerint_hivatkozas`), de csak a jelölőt veszi el, a sort nem fűzi az előzőhöz. A `bont.py` nem változott. Javasolt teszt: a H7451 17. sora („4); בֶּצַע רע…”) ne legyen önálló, jelöletlen szakasz. Megírva nincs.

**Rossz útvonal.** Egy korábbi, szűkebb szűrés szerint 29 utalásgyanús sor útvonala eltér az előzőétől, 209 példahellyel; ezek egy része valódi szócikkhatár (H0058). Biztosan hibás például H3899 sz4 (61 példahely), H7650 sz6 (37), H2351 sz6 (32), H7307 sz39 (19). Szkript: `meres/utv.py`.

## 2. A 86 csúszás

**Ok.** Az illesztő a sor jelét a szócikkfej egy számához is köthette, és az igehelyekkel nem vetette össze. H0559 2. pontja a 91. karakterhez kötődött a 4491. helyett; H9004-nél ettől 14 további sor csúszott el vagy maradt üres.

**Javítás** (`hu_illeszt.tanus_hatarok`): az angol és a magyar igehelyek és héber szavak sorrendje kijelöli, hol lehet a határ. Új határ csak akkor kerül be, ha a sor saját jele vagy a szócikkfej címszava ott egyértelmű.

- 61 határ mozdul, 102 cella változik. A szavankénti összefűzött magyar szöveg szóköz nélkül karakterre azonos (a listaíró ellenőrzi, eltérésnél megáll).
- Lista: `naplok/F241_KI23_21/hatar_lista.tsv`. Újra: `python eszkozok/bdb_jelolt/hu_illeszt.py --hatar-lista UT`.
- Név szerint nyitva 8 sor (`HATAR_KIVETEL`): H0854 sz18, H1323 sz15, H2351 sz6, H3754 sz4, H3899 sz4, H7307 sz39 és H7650 sz6 (az angol sor hamis szakasz); H3651 sz24 (a fordítás a szócikkfejet összevonta az előző utalással).
- Kapu: `python eszkozok/bdb_jelolt/hu_illeszt.py --hatar-kapu`. A mai táblán bukik: 77 hiba (75 csúszott, 2 üres). A frissen generált táblán 0, a 8 kivétellel.
- Vak minta: 86 határ (61 javított, vagyis mind, és 25 változatlan kontroll), egy vak Opus-olvasó: 86 jó, 0 hiba. Határeset a 37. tétel (H9004 „3b. b.”). Anyaga: `naplok/F241_KI23_21/vak/`.

## 3. A négy lap

Az üres cellák egyik gerincszónál sem rontják a lap szövegét vagy számát: H2403, H7451, H7843 és H8034 üres sorai az előző sorral azonos szócikk és útvonal alatt állnak, a lap pedig e szerint fűz össze. TEREMT-001 és ANTROP-001 gerincén nincs érintett szó. H7451 10.d: a lapon és a táblában is 28 hivatkozás.

**Más okú laphiba:** a kiadott HAMART-001 lapon a H7843 „Hiph'il 2” pontja alatt a ragozási sor és az 1. jelentés szövege áll, a „Hiph'il” pont pedig megszakad. Az ok a HU-ILLESZT-SZEMELYJEL; a mai táblában már javítva, a lap régebbi. Hogy újrageneráláskor eltűnik, azt lapgenerálással nem igazoltam.

## 4. Tesztek

`teszt_hu_illeszt.py`: 41 tesztből 37 zöld, **4 piros** (`Kapu`: `test_elavult_szakaszforditas`, `test_hianyzo_strong`, `test_naprakesz_es_ts_fuggetlen`, `test_nem_bdb_sor_nem_bukik`). Ok: az illesztő változott, a `bdb_szakasz_hu.tsv` nem. Az `ellenoriz.py` 26. szabálya ugyanezt a függvényt hívja, ezért várhatóan szintén bukik. Mindkettő a tábla újragenerálásáig áll fenn. Más tesztet, lapgent és teljes kaput nem futtattam; független ellenőrzés nem volt.

## Zárás

**Kész:** az illesztő javítása, a határlista, a kapu, a vak minta, a nem címsor üres cellák besorolása, a négy lap vizsgálata.

**Félkész (a kapitány szavára abbahagyva):** a két sorszám-változat hatásmérése. **Részleges** eredmény: 1161 hamis sor, 715 szó, 1021 befogadó sor; teljes átszámozásnál 3971 megmaradó sor sorszáma változna. A táblák, naplók, kapuk és a KI23.5/KI23.7 listáinak hivatkozásai nincsenek megmérve (`meres/hatas.py`; két percen belül nem futott le).

**Nincs elkezdve:** a hamis szakaszok jelölése (a szerkesztő, a kapitány továbbításában: „Mehet most a jelölés, az összevonás a kiadás után”) és összevonása; a tábla újragenerálása a KI23.5 és a KI23.7 után; a határlista és a KI23.5 listájának cellaszintű átfedése; a `bont.py` tesztje.

**Folytatási pont:** a KI23.5 és a KI23.7 beírása után `hu_illeszt.py --hatar-lista`, átnézés, majd `hu_illeszt.py --ts <nap>` és `--hatar-kapu`. Ha a hamis szakaszok jelölése a bemenetet módosítja, a `HATAR_KIVETEL` is újranézendő.

A mérőszkriptek másolata a `naplok/F241_KI23_21/meres/` alatt áll, rögzített útvonalakkal; az eredetik és a köztes fájlok: `D:/Claude/scratch/kapitany-fb3b42c6/szakaszolo/`.
