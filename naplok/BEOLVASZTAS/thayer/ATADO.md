# KI23.4 — átadó a beíró gazdának (2026-12-23, claude-opus-5-6)

**Lezárás (2026-12-26, claude-sonnet-5-6), ez az érvényes állás:** ág `claude/f241-ki23-4-szal`, a gyűjtőág `894f6db08` fejével; a lista 3371 csere, a próbabeírás 0 elutasított. Beírás: `JELENTES.md` 0. pontja és a szál jelentésének 3/b menete, ezekkel a módosításokkal: a 3. lépés várt sora `csere: 3371, visszavonás: 0, származtatott: 313, változott cella: 2505, elutasított: 0`; az 5. lépés után `python eszkozok/lapgen_terkep.py --ir` és commit; a 9. lépésben a `kivett_javitosorok.py` `döntés 1 / hiányzik 0`. A lenti, 2026-12-23-i szöveg az előkészítés idejéé.

**Állás:** az előkészítés kész, a döntések átvezetve, adattábla nem változott. Ág: `claude/f241-ki23-4-thayer-elokeszites` (a gyűjtőág `140f5d1f2` fejével), draft PR a gyűjtőágra: #1468. Beírás a kapitány jelzésére, a KI23.3 beolvadása után. Döntések: `JELENTES.md` 6. pont. A versszám-lista is javítva (lent).

## A versszám-lista: kész, minden döntés átvezetve
A 344 szóegyezéses zsoltárátváltásból 339 helyes, 5 eltért (1,5%): 3 javítva, 2 nyitva. A lista (`osz_szamozas_atvaltas.tsv`, 707 sor): 589 átváltás, 101 marad, 6 link nélkül, 11 nyitott. Mérés: `JELENTES.md` 5a, 5b; döntések: ott, 6. pont 9–14.
1. **Vak olvasás (kapitányi döntés):** a 344 sort mind vak olvasó nézte; a 26 gép ↔ olvasó sort második vak olvasó is. Két egyező ítélet érvényes, különben a sor nyitott.
2. **A 11 nyitott sor** (`teendo=nyitott`; név szerint `JELENTES.md` 5b) nem ír, a mai link marad. Új ítélet a `vak_versszam_ertekel.py`-ba kerül (a `TERVEZO` mintájára), a listát nem szerkesztjük.
3. **A kiírás alakja** a lista `cikk_alak` mezője és a `kiiras_minta.tsv`:
   - A minta (szerkesztői döntés), 50 hely: ahol a héber, a görög és az angol szám azonos: „Préd 9:3 (a Thayernél: 9:1)”.
   - B minta (kapitányi döntés), 26 hely: ahol a Károli-szám már ott áll, a hely egyszer íródik ki. A cikk a `mondatresz_ma` helyére a `mondatresz_uj` szövegét teszi; csak a cikkben, a szótár szövege nem változik. A `mondatresz_ma` a mai szöveg: az árva „>” törlése után a „>” nélküli alakot kell keresni.
   - Nyitva: G3886:9 (Jer 27:15, 27:43): a kettőzés itt marad, a versátváltás beírható.

**A beíró kód dolga (`eszkozok/thayer_jelolt/vers_jelentes.py`):**
- A listát soronként, `strong:sorszam` kulccsal alkalmazza, a mai érték ellenőrzésével (minta: `kapu_versszam.py` `beir`). Csak a `karoli_vers` változik; a `konyv`, `fejezet`, `vers` a Thayer száma marad. Könyv- vagy fejezetszabályt nem írhat.
- A `nincs_link` sor `karoli_vers`-e üres; a `nyitott` és a `valtozatlan` sor nem ír.
- A kapu a beírás után: `python naplok/BEOLVASZTAS/thayer/kapu_versszam.py --alap <a beírás előtti commit>`. Ez a szövegmezőket is összeveti, ezért a versszámok külön commitban menjenek, a szövegcserék után. Állandó kapu csak a beíró gazda `eszkozok/` alatti tesztjével lesz belőle.
- **Más könyvre visz:** G3319:10, „Jer 44:4 (Psa 37:4)” → Jer 37:4. Az olvasó és a cikk ne a `konyv` mezőből építse a linket.
- **Tartomány:** ahol a hivatkozás tartomány (pl. G0932:130, „104:11-13” → 145:11), a kiírt alaknak a végét is át kell váltania.

Futtatás: `vak_versszam.py`, `vak_versszam2.py`, `vak_versszam_ertekel.py`, `osz_szamozas.py`, `kiiras_minta.py` (`--ellenoriz`), `kapu_versszam.py`, `teszt_osz_szamozas.py`; ebben a sorrendben. Az `elojavit.py --ir` az egész repót javítja: az `eszkozok/versmegf_javitas.py`-t is átírta, ezt visszaállítottuk.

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
| `osz_szamozas*.tsv` | a versszámozás mérése; `_atvaltas` a kész átváltási lista; `vak/versszam_itelet.tsv` az ítéletek (`vak2_*`: a második olvasó), `kapu_versszam.py` a beírás kapuja, `kiiras_minta.tsv` a kiírás mintája |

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
