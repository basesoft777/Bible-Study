# F241-D20 — forrás- és adatmaradék (2026-12-12)

KAROLI-SZOTARI-ALAK: 6 → 0 (`python eszkozok/folt_szamlalo.py --ok KAROLI-SZOTARI-ALAK`); SECE-HEBER-BETUCSERE: a 796-ból 31 javítósor-tervezet tiszta Macula-bizonyítékkal, 3 lexikai jelölt, 53 helyesírási változat kizárva, 279 nem eldönthető; TEREMT-002: 3 megállás adatként javítva; ALVIL-001: 4 sor `külön sor` jelet kapott (DT-F241fm). A két lap újramérése nem futott.

Modell: claude-opus-5-5 (főszál); alágensek: Sonnet. Állapot: részleges, az integrátor átszervezése (2026-12-12) miatt a lépéshatáron megállva.

## 1. SECE-HEBER-BETUCSERE (796)

- Az integrátor mérése (minta, Wilson-intervallum): kb. 173 hiba; S1 (412) és S3 (18) 0 hiba; S2 (366) kb. 47% hiba. Gyökérok: `konkordancia/SECE_G_teljes.tsv` forrásadat-hibája, szabállyal nem javítható.
- Az S2-ből gépi elvvel (א/ע pár, a SECE-alak a listában, egyetlen Macula-jelölt, Macula n≥2): 31 sor → `naplok/F241_D20_sece_javitas_tervezet_2026-12-12.tsv` (oszlopok: `gorog_strong, hibas_alak, javitott_alak, ok, bizonyitek`; a bizonyíték lekérdezés-proveniencia a `konkordancia/Macula_heber_*.tsv`-ből).
- 3 sor (G0999, G2664, G4907) csak az integrátori mintaítélettel: `naplok/F241_D20_sece_javitas_lexikai_jeloltek_2026-12-12.tsv`, külön, döntésre.
- Kizárva 53 helyesírási változat (י/ו, ת/ה); nem eldönthető 279 (48 א/ע n=1, 2 többjelöltes, 229 gépi bizonyíték nélkül).
- Ütközés a `_SECE_JAVITAS`-szal (`eszkozok/lapgen/bemenet/szotari.py:275`, egy kulcs: G2671): nincs.
- Specifikáció a generátor-gazdának (`adat/sece_javitas.tsv`-be költöztetés): a `szotari.py` a `gorog_strong|hibas_alak → javitott_alak` leképezést a táblából töltse, ugyanazzal az NFC-normalizálással és strip-pel, mint a `szotari.py:300` körül, a szócikk-szétbontás után cserélve; a számláló (`eszkozok/folt_szamlalo.py:254`) ugyanezt a táblát olvassa, különben a sorok nem csökkentik a 796-ot; E49: soronként `javitosor_ok.tsv`-sor (`kulcs` = `G0685|עָלָה`), a `hibaokok.tsv` SECE-sorának `allapot`-ja nem lehet `egyedi`.

## 2. KAROLI-SZOTARI-ALAK (6 → 0)

- Okok: 5 tulajdonnév (`baálnak`, `refaimnak`, `seolban`, `seolnak`, `sálemben`) a `to()` névága csak nagybetűs alakra futott; 1 (`torkában`) a `TOVALTO`-ból hiányzó `tork→torok`.
- Javítás szabályként (`eszkozok/szoto/hibrid.py`): `TOVALTO` + `'tork': 'torok'`; kisbetűs névág négy feltétellel (a nagybetűs iker mondatbelsőben gyakoribb; a tő kisbetűvel nem áll; a tő nagybetűvel legalább olyan gyakori; a köznévi ág nem változtatott).
- Teljes-adat hatás: a kiadott táblában 11 alak változott, mind szándékolt (köztük `sátánnak→Sátán`), 0 nem szándékolt. A `adat/szoto/karoli_szotari_alak.tsv` újragenerálva (`eszkozok/szoto/szotari_alak_epit.py`, 66 824 sor, ±12 sor a fejléc-hash-sel).
- Teszt: `eszkozok/szoto/teszt_hibrid_szotari_alak.py` (6 teszt, zöld; a HEAD-kódon 3 bukik). CI-be nincs bekötve.
- Észrevett, nem javított: `Lévita→Lévit` (nagybetűs), `torokkal` (`-kkal` hasonulás); a `javitosor_ok.tsv` `ragadománynyal` kivétele szabállyal kiváltható volna.

## 3. TEREMT-002 (három megállás)

1. `adat/res_forras.tsv` 76. sor (`tanitoi`) törölve: a `bemenet/motivum.py:221` minden `tanitoi` sort kézi forráshoz köt; lapgen-megjelenítője nincs, és a SEMA szerint a rés sor nélkül nem renderel (a TEREMT-001, HAMART-001, ISTENTISZT-001-nek sincs ilyen sora).
2. `motivumok/TEREMT-002.md`: a `【NAPLO: F12.6 …】` blokk a `RÉS-VÉGE: kivonat` után (`szamitas/eleje.py:53`); a próza bájtra azonos.
3. `adat/jeloltek.tsv` 280–298: a 19 csupasz `scan H8414` forrásmező mellé a tényleges `python eszkozok/lekerdez.py scan H8414` futás proveniencia-sora; a 19 találat halmaza gépileg egyezik a 19 sor igehelyeivel. (A 66 TEREMT-002-sorból 19-ben áll `scan H8414`; a többi más forrásra hivatkozik.)

## 4. ALVIL-001

A szerkesztői döntés (DT-F241fm) szerint a 705, 716, 723, 729. sor `forras_kereses` mezőjébe `; külön sor` került; minden más mező és sor változatlan.

## Nyitott

- A két lap újramérése (helyi gépsor) nem futott.
- SECE homonima-utómunka és az árva munkák felmérése: alágens futott, az eredmény nem került be ebbe a lezárásba.
- Független ellenőrzés nem futott.
