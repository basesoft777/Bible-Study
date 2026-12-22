# A Thayer eldöntetlen jelzéseinek szabály szerinti besorolása (F241 KI23.14, D61)

**Lelet:** a 16 833 jelzésből 4 796 kapott `besorolt` állapotot (LXX-igazolt 4 042, zsoltárszámozás 343, a TAGNT-ben nem szereplő Strong-szám 411), 12 037 jelölt maradt; mindhárom szabály 30-as kézi mintája 30/30 helyes, ami legfeljebb kb. 10%-os hibaarányt enged (95%, 0/30).

Mérő: `eszkozok/adatmero/thayer_belso.py` (`szabaly_besorolas`), a számok: `osszesito.tsv` `besorolt` oszlopa és a `szabaly/…` sorai. Adatot (`adat/`, `konkordancia/`) nem írtam; sor nem törlődött.
A minták sorai és ítéletei: `mintak.tsv`. Proveniencia: `scope=a teljes Thayer-szakaszanyag | forras=eszkozok/adatmero/adatmero.py --ir, a kontrollok a mérő tiszta függvényeivel, eltolt versen | ts=2026-12-22`. A kézi ítéletek proveniencia: `manual` (claude-sonnet-5-6, a szakasz angol szövegéből).

## Szabályok

| szabály | mit mond | sorok | kontroll (véletlen egyezés) | kézi minta | döntés |
|---|---|---|---|---|---|
| `lxx_igazolt` | az ÓSZ-i versben az LXX hozza a szót | 4 042 (a 4 056-ból 14 „olvadt könyvszám”) | eltolt versen (+7, −7, +3, ±1 fejezet) 75–232 / 4 056 (1,8–5,7%) | 30/30 valós LXX-idézet | besorol |
| `zsoltar_szamozas` | a Thayer LXX-számozású zsoltára a következő zsoltárban igazolt | 343 (a 428 nem igazolt zsoltárhelyből) | +1 fejezet: 343; −1: 1; +2: 4; +3: 2 | 30/30 | besorol |
| `strong_nincs_tagnt` | a szócikk Strong-száma a TAGNT-ben sehol sincs, **és a címszó a hivatkozott versben lemmaként vagy szóalakként áll** | 411 (a 638 Strong nélküli sorból) | a címszó eltolt versen: 5/638 (+7), 18/638 (+3) | 30/30 | besorol |
| `szomszed_vers` | a szó a ±1 versben áll | 445 | egy eltolásra 258 / 244, a ±7 és +3 versen 80–141 (a 2 787-ből): kb. fele véletlen | 4/30 egyértelmű verseltolódás (Zsid 12:22/23, Ef 2:14/15, ApCsel 3:19/20, Fil 2:7/8) | **nem sorol be**, csak megjegyzés |

Két további megjegyzés-szabály (az állapot `jelolt`):
- `strong_nincs_tagnt_cimszo_nincs` (227 sor): nincs a Strong a TAGNT-ben, és a címszó sem áll a versben; köztük hibás hivatkozás is (pl. Ján 10:21, ApCsel 16:23, Mt 7:8, Fil 1:16 → Filem 1:16), de szövegváltozat és helyesírási eltérés is.
- `konyvszam_olvadt` (122 sor): a szakaszban a hely verse után elválasztó nélkül „Macc”/„Esdr” áll („Gen 15:2 Macc. 7:9”). Felső becslés: az azonos helyű valódi hivatkozást is visszatartja.

A G1399 és a G1400 címsora egyaránt „δοῦλος”, és hivatkozásaik nagyrészt azonosnak látszanak: a besorolt sorok közt kettőzés lehet (nem mértem).

A görög alakokra szabály nincs (a brief szerint tanú kell).

## A maradék fajtánként

| jel | összes | besorolt | marad `jelolt` |
|---|---|---|---|
| usz_hiv_szo_nincs | 3 425 | 411 | 3 014 (ebből 445 szomszéd vers, 227 címszó nélküli; a Strongot ismerő 2 787 sorból 477-ben a címszó a versben áll más Strong-számon, kontroll 134–169) |
| nem_usz_hiv | 5 751 | 4 385 | 1 366 (1 249 LXX-ben nincs ott, 59 nem mérhető, 14 olvadt könyvszám, 44 egyéb) |
| gorog_ismeretlen | 6 345 | 0 | 6 345 |
| zarojel_paratlan | 598 | 0 | 598 |
| kieso_elem | 580 | 0 | 580 |
| filemon_filippi | 134 | 0 | 134 |
| heber_alak | 134 | 0 | 0 (133 nem_hiba, 1 nyitott) |
| ismert_alak | 2 | 0 | 0 (2 hiba) |

## A jelek pontossága (a maradék jelölteken)

Pontosság = a jelzések hány százaléka valódi hiba. 30-as véletlen minta, kivéve ahol más áll. A két hivatkozás-jel mintája a független ellenőri kör előtti maradékból való (a címszó nélküli és az olvadt könyvszámú sorok még nem voltak külön jelölve).

| jel | valódi hiba | megjegyzés |
|---|---|---|
| usz_hiv_szo_nincs (besorolás és szomszéd nélkül) | 2/30 (7%) | 1Tim 6:18 → 6:13 (TAGNT 6:13 ζῳογονοῦντος), Róm 14:7,9 → Jel 14:7,9 (TAGNT: λέγων φωνῇ μεγάλῃ) |
| nem_usz_hiv (maradék, LXX-ben nincs ott) | 4/30 (13%) | „… 12:1 Macc.” típus: az „1 Macc” egyese versszámmá olvadt (Zek 12:1, 3Móz 26:1), ill. „Dán 7:2 Esdr.”; 1 Salamon zsoltárai hivatkozás Zsoltárnak feloldva |
| gorog_ismeretlen | 5/30 (17%) | ἀπαντεως, ἐλαχιστερα, ὀνομαατων, két „έ᾿κχειν”; a többi ritka, de helyes alak |
| kieso_elem | 30/30 | ebből 2 gyenge (fölös vessző „cf., p.”) |
| zarojel_paratlan | 30/30 | gépi: a 30 szakasz zárójelszáma az angolban és a magyarban sem egyezik; 582/598 már a forrásban is |
| filemon_filippi (mind, 134) | 134/134 | a magyar szövegben „Fil 1:N” áll; az átkulcsolást a TAGNT-Strong 130/134 helyen igazolja |

## Korlátok

- A minták egy olvasó (a mérő) ítéletei; a `lxx_igazolt` és a `strong_nincs_tagnt` helyességét a szakasz szövegének összefüggése adja, nem nyomtatott Thayer (D56).
- 30/30 a besorolt csoportban 95%-on kb. 10% alatti hibaarányt enged, ez nem különbözik biztosan a maradék 7–13%-ától. A független ellenőri kör a 30-as mintán át nem látott hibás besorolásokat talált (a szigorítás előtt 9 a `strong_nincs_tagnt`, 7 hely az `lxx_igazolt` csoportban); a szigorítás a megtalált hibatípusokat zárja ki, más típust nem mér.
- A `szabaly` nem javít: a besorolt sorok a szöveg helyességéről nem mondanak semmit a hivatkozáson kívül.
