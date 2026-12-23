# F241 KI22.16 — L12-BETUCSERE és BDB-VERSHIV: általános szabály a teljes BDB-n (gazda, claude-opus-5-6, 2026-12-23)

**Mért lelet: a teljes BDB-n 658 betűcserés alak (eddig 16) és 844 hibás versszám (eddig 3); új véletlen 30-as mintán a pontosság 29/30 (0,97) és 30/30 (1,00), a független ellenőr saját mintáján 28/30 (0,93) és 29/30 (0,97); minden ismert valódi hely megvan.**

Ellenőrző: `python eszkozok/adatmero/teszt_adatmero.py`, `python eszkozok/tanu/teszt_bdb_szabaly.py`. Szótári adatot ez a task nem írt.
Alap: main `fbdea9466`; a mért fájlok hash-e a két tábla fejlécében, a hely cellájának sha1-e soronként (`cella_hash`).
Proveniencia: `scope=a teljes BDB | forras=eszkozok/tanu/bdb_szabaly.py --ir, eszkozok/adatmero/adatmero.py --ok … | ts=2026-12-23`.

## A két szabály (kód: `eszkozok/tanu/bdb_szabaly.py`)

- **Betűcsere:** a mai alak a Sefaria BDB-szócikkében sehol nem áll; a kilenc betűpár valamelyikével cserélt alak ugyanazon a helyen igen; a TAHOT a hivatkozott versben (`egy_csere`, `ket_csere`), eldöntő vers híján a teljes szövegben (`alak_biblia`) a cserélt alakot igazolja, a mait nem.
- **Versszám:** `pont`: a Sefaria ugyanazon a ponton ugyanabban a könyvben más verset idéz, és a szócikk szava csak abban áll. `futam`: a hivatkozás melletti héber idézet a megadott versben nem áll, a fejezet más versében igen, és a Sefaria vagy ugyanazt a hibás helyet hozza (nyomdai hiba; pl. 1Móz 32:9, Ézs 65:11), vagy a célverset idézi.
- A „STRONG-NINCS” jel magában nem számít (7183 sor, változatlanul eldöntetlen).

## Számok (`ÉRTÉK` = ismert hiba + számító, ma is élő sor)

| Ok | Ismert | Szabály | ÉRTÉK | Jelölt, nem számít |
|---|---|---|---|---|
| L12-BETUCSERE | 15 (+1 `nem_hiba`: H0374 אושׁ) | egy_csere 568, ket_csere 8, alak_biblia 95; 13 egybeesik az ismerttel, 15 kézzel `nem_hiba` | **658** | ketiv 20, betoldas 103, csak_sefaria 57, slot_nelkul 339; a régi 470 (pe_mem, res_dalet, atiras) más ok |
| BDB-VERSHIV | 3 | pont 761, futam 85; 3 egybeesik, 2 kézzel `nem_hiba` | **844** | pont_ketes 673, futam_tanu_nelkul 16, szamozas 10 |

## Pontosság (kézi ítélet: `bdb_szabaly_minta.tsv`)

| Minta | 1. kör | 2. kör (új mag, a szigorítás után) |
|---|---|---|
| L12, minden számító sor | 27/30 | **29/30** |
| ebből `alak_biblia` | 27/30 (az ellenőr javítása: H0017) | 26/30 |
| ebből `ket_csere` (mind a 9) | 7/9 (a másik 2 helyen is hibás az alak, de a javaslat rossz) | – (egy sor kiesett) |
| VERSHIV, minden számító sor | 29/30 | **30/30** |
| ebből `futam` | 26/30 | 29/30 |

Az 1. kör négy téves `futam`-sorából három és két ketív-alak szabályszerű volt; ezek kizárva (`szamozas`, két zárójeles eset, `ketiv`). A 2. kör ezért friss mintán mért; a két kör sorai részben átfednek a kis csoportoknál.

A minták a kézi `nem_hiba` lista előtti állapotot mérik.

## Független ellenőri kör (claude-opus-5-6; egy kör, D46 4.): ELTÉRÉS, 4 tétel

| Eltérés | Javítás (teszt igazolja, új kör nem futott) |
|---|---|
| Az elavulás-őr üres vagy csonka táblánál és táblán kívüli cella változásánál hallgatott | sorszám és négy bemenet-hash a fejlécből ellenőrizve; eltérésnél `ELAVULT`, szám nélkül |
| Ismerten téves sorok számítottak; az `alak_biblia` mind a 95 sorát átnézve kb. 14 téves (0,85) | `bdb_szabaly_nem_hiba.tsv`: 17 hely (15 L12, 2 VERSHIV), indokkal; nem számít, de látható |
| Egy mintaítélet téves volt (H0017 @209) | javítva |
| Az L12 élő próbája részszóra is illeszkedett | szóhatáros; egy sor állapota sem változott |

## Ismert helyek (ellenpróba, teszt őrzi)

- L12: a KI22.6 mind a 15 valódi helye és a korábban kimaradt Zsolt 118:12 (H6975) a táblában van. Kettő (`קְלרא`, `מאת־שמי`) nem betűpár-csere, hanem fölös betű: a szabály `betoldas` jelöltként találja, a számba a kézi listáról kerül.
- VERSHIV: mind a három (H7843 5Móz 4:28, H8034 1Móz 32:9, H7121 Ézs 65:11) számító jellel.

## Korlátok

- A szám alsó korlát: a szabály a Sefaria nélküli szócikkeket (10 248 hivatkozás) és az azonosíthatatlan vagy többféleképp idézett pontokat (14 690) csak részben vagy nem látja; a `betoldas` csoport szemre nagyrészt valódi hiba, de a pontosságát nem mértem, ezért nem számít.
- A `javasolt_vaz` és az `uj` javaslat, nem beírható javítás: beíráshoz a D56/D62 tanúszabálya és a régi alak próbája kell.
- Az egyetlen nem élő sor (H4725 @5003, Ézs 33:21) nem javítás miatt az: a H4725-nek egy sora sincs a `bdb_szakaszok` és a `bdb_szakasz_hu` táblában.
- A Sefaria-tanú repón kívüli; a táblában csak lenyomat áll. A tanú nélkül a táblák nem generálhatók újra; ha a nyers BDB, a TAHOT, a versmegfeleltetés vagy az alias-tábla változik, az adatmérő `ELAVULT`-at ad szám nélkül.

## A kapitánynak

1. **`adat/hibaokok.tsv` és `adat/szamlalo_meresek.tsv`** nem írható ebben a taskban. Az L12 `utana` értéke ott 16, a mért 658; a VERSHIV-é 3, a mért 844. A `folt_kapu.py --futtat` addig eltérést jelez. A két sor és a `teljes` hatókör átírása a KI24.2 dolga, vagy külön hatókör kell.
2. A KI23.9/KI23.5 beolvasztása után az élő szám (`el`) magától csökken; a `Karoli_versmegfeleltetes` cseréje (a gyűjtőágon már megvan) után előbb `bdb_szabaly.py --ir` kell az archívummal, különben `ELAVULT`; a `bdb_szakaszok` / `bdb_vers_jelentes` cseréje után `adatmero.py --ir` kell.
