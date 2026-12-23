# KI23.4 — átadó a beíró gazdának (2026-12-23, claude-opus-5-6)

**Állás:** az előkészítés kész, a döntések átvezetve, adattábla nem változott. Ág: `claude/f241-ki23-4-thayer-elokeszites` (a gyűjtőág `140f5d1f2` fejével), draft PR a gyűjtőágra: #1468. Beírás a kapitány jelzésére, a KI23.3 beolvadása után. Döntések: `JELENTES.md` 6. pont. **Az előkészítésből egy lépés hátravan: a versszám-lista javítása (lent); ezt utód viszi, mert az első gazda kontextusa betelt.** A lépés után a #1468 a gyűjtőágba mehet.

## ELSŐ TEENDŐ: a versszám-lista javítása (adattábla írása nélkül)
A szerkesztő, 2026-12-23: „Mehet”, erre: „Javítsák-e most a zsoltárokon kívüli versszámokat is, a Tervező feltételeivel?”. A Tervező szövege: `naplok/THAYER_143_VERSSZAM_tervezo.md`. A lista: `osz_szamozas_atvaltas.tsv`, a szkript: `osz_szamozas.py`. A kapitány pontjai (local_76a8613f); még egyik sincs elkezdve:
1. Az `egyetlen_karoli_jelolt` szabály nem adhat „biztos”-t. Mind a 32 sorát el kell olvasni (köztük 4 zsoltár: G1067:11, G2038:48, G2816:13, G4221:20).
2. A Tervező javításait előbb a szövegen ellenőrizd: Dán 4:23 marad; Jób 40:22 → 41:3; Sof 1:18 kikerül; G0194:2 és G2372:20 → Jer 25:15; G5578:19 → Jer 27:9.
3. A 89 kétes és a 27 „változatlan” sort egyenként második, vak olvasó ítéli: marad / átváltás / nincs link. Eltérésnél nyitva, név szerint; ahol a mai link jó, nem vesszük le.
4. A 140 jónak talált sort is megnézi a vak olvasó. 3-nál több hibánál megállás és jelzés.
5. Kapu a beíráshoz: csak a listán lévő sorok változnak; a `szoveg`, a `forditas_hu` és a `forras_hash` bájtra azonos; a második futás 0 változás; fejezetszabály nincs; próbasértés a Dán 4:23-ra és a „Jer 33:8 (Jer 26:8)” párra.
6. A kiírás alakjára előbb minta megy a kapitánynak, 3 példával: ahol a héber, a görög és az angol szám azonos (43 hely; a Tervező javaslata: „(a Thayernél: 9:1)”), és ahol a Károli-szám már ott áll mellette (23 hely).

Az első gazda megjegyzései:
- A vak olvasó nem nyithatja meg a Tervező fájlját, a `JELENTES.md`-t, az `ATADO.md`-t és az `osz_szamozas*` fájlokat: mind elárulja a választ. A feladatfájlban csak a Thayer angol és magyar mondata, a címszó és a mai hivatkozás álljon. A közös ítélőszabály: `vak/SZABALY.md`.
- A zsoltároknál a `konyv_szabaly` alapú sorokat senki nem olvasta végig, csak 12-es mintát; a szabály 98,4%-a csak a zárójeles sorok nélkül jön ki. Javaslat: ezek is menjenek a vak olvasónak.
- A gépi szóegyezés a rokon szót nem ismeri (οὐρανός / οὐράνιος): ezért lett rossz a Dán 4:23.
- A kapitány üzenete legfeljebb 1200 karakter lehet; a részlet fájlba megy.

## Mi van kész
| Fájl | Mire való |
|---|---|
| `valtozaslista.tsv` | minden csere, állapottal (`irhato` / `atemelt` / `nyitott` / `helyettesitett`) és okkal |
| `irhato_csereterv.tsv` | a beírandó 3341 sor a kötött sorrendben, `cella_hash`-sel: 2310 kapun át, 1031 átemelt (`ATEMELT::<osztály>`) |
| `nyitott_nev_szerint.tsv` | a 68 kimaradó sor, okkal |
| `jel_magyarazat.tsv` | a 72 szócikk, amelynek a végére a hiányjel mondata kerül |
| `be_kezi.tsv` | kézi felülbírálatok; döntés után itt vagy a szkriptben változik az állapot, a listát nem szerkesztjük |
| `normalizalo_hamis.tsv` | a mai cikk 16 hamis helye, a helyes alakkal; a normalizáló kivezetésekor ezek nem kerülhetnek az adatba |
| `vak/` | feladat, kulcs, válasz, eredmény; `rontott*.tsv` a rossz cserék |
| `osz_szamozas*.tsv` | a versszámozás mérése; `_atvaltas` a kész átváltási lista |

Futtatás: `python naplok/BEOLVASZTAS/thayer/<szkript>.py [--ellenoriz]`. Idő: a változáslista kb. 2 perc, a tesztje kb. 5 perc (háttérben), a többi 1 percen belül.

## A beírás menete
1. A friss gyűjtőág behozása; `valtozaslista.py --ellenoriz`. Eltérésnél a lista újra készül, nem a hash íródik át. A beolvasztó közben változott (#1450), ezért a kaput újra kell próbálni.
2. Előbb a beolvasztó bővítése (lent), külön PR-ban; utána a csereterv beadása.
3. A magyar és az angol pár (`par` mező) egyszerre megy be. Kulcsoszlopot egyik sor sem ír.
4. Ugyanabban a PR-ban kerül ki a lapgenből a normalizáló és a B78 Thayer-sorai: a beírt szövegre a sorok már nem illenek, a héber lépés pedig visszafordítana.
5. A 15 beszúrás a listában már szóközös; beírás után az `adat/thayer_forras_javitas.tsv` sorai kikerülnek.
6. A `thayer_szakaszok.tsv` és a `thayer_vers_jelentes.tsv` generált: az újragenerálás a beírt cserét felülírja. A 13 versszám és a G1487 a `vers_jelentes.tsv`-t is érinti; ezt a generátorban kell megoldani.
7. A G4151 6. szakasz `forras_hash`-e kézi ellenőrzést kér.
8. Utána: napló, négy szám, tesztek (`test_h` várt száma), minőségőr, egy független Opus-kör, gyors kapu, KÉSZ a kapitánynak.
9. Külön commitok: a zsoltárszámok (`osz_szamozas_atvaltas.tsv`, `irhato` sorok; a `vers_jelentes.py` és a cikk felismerője), az elnyelt hivatkozás, és a hiányjel mondata a cikkben és az olvasóban.

## A beolvasztó bővítése a Thayerhez
Az 1031 átemelt sort a kapu ma elutasítja (`atemelt_nincs_rogzitve` 522, `atemelt_osztaly` 509). A minta: `eszkozok/beolvaszto/atemelt.py` (#1456). Ma mindenhol egyetlen napló, a `bdb_pr` áll benne. Kell:
1. **Láncprofil az állandók helyett:** `LANC`, `NAPLO`, `DONTES`, `TILTO`, `CSERE_MEZOK` láncanként. A Thayer mezői: `adat/forditasok.tsv` `forditas_hu` (`szotar=Thayer`) és `adat/thayer_szakaszok.tsv` `szoveg`.
2. **Két soros jegyzék:** az `atemelt_naplok.tsv` ma pontosan egy sort enged (`beolvaszt.py`, `rogzitett` és a jegyzék-ellenőrzés).
3. **Osztályok:** `szorend`, `arva_jel`, `zarojel`, `heber_betu`, `egyeb`, `ketseges_nev`, `beszuras`, `kiesesjel`, `sofista`. Mindegyikhez tartalmi szabály: az `arva_jel` csak „>”-t törölhet, a `zarojel` csak zárójelet, a `szorend` csak ugyanazokat a héber szavakat rendezheti át, a `kiesesjel` csak „[…]”-t írhat, a `sofista` pontosan a négy hely.
4. **Az `ok` → osztály megfeleltetés** a Thayer okneveire (`heber_sorrend`, `b78:…`).
5. **Tiltólista:** a `nyitott_nev_szerint.tsv` 10 kizárt sora (héber szórend 7, egyéb 3) és a hamis Filemon (G1487), hogy más úton se kerülhessenek be.
6. **Lenyomat** a kész naplóra (`beolvaszt.py lenyomat`), utána új átemelt sor nem jöhet.
7. **Minőségőr:** az `atemelt_parok` (`eszkozok/minoseg/minoseg.py`) csak a `bdb_pr` naplót olvassa.
8. **Teszt:** a BDB-lánc viselkedése nem változhat; idegen osztály, idegen tábla és utólag hozzáírt sor bukjon.

Az `eszkozok/beolvaszto/` és az `eszkozok/minoseg/` nincs a KI23.4 írható körében: a kapitány bővíti, vagy külön task viszi.

## Csapdák
- A tanúkapu azt nézi, hogy a címszó áll-e a versben, azt nem, hogy a Thayer arról beszél-e (így ment át a G1487).
- A 1932 mellett 114 azonos szövegű szakasz hiányzik a cikkből (további fej-szakaszok): ez generátorkérdés, nem adat.
- A kapu 98% alatt az „egyforma” ítéletet is hibának veszi; a héber szórendnél ezért a teljes sokaság a mérce, nem a minta (96%).
