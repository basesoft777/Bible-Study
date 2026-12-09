# F284 — az enyhe kör A csomagja (K25 + G4 + G5 + G8; a G7 az F285-be): jelentés

**A szerkesztő szava:** „A javaslat szerint megyünk tovább. Te készítesz el minden feladat briefet. És inditod el őket. Párhozamosan ha lehetséges.” — a mért eredmény: az A csomag a saját alapjához (D13) 172 → 138 élő helyet hagy a három lapon, ebből **33 igazoltan eltűnt** (≥ 30), a G7 nélkül (DT-F284a); a G4, G5, G8 egyetlen helye sem maradt élő.

`scope=TEREMT-001, HAMART-001, ISTENTISZT-001 (TUDOMANYOS nézet), az F282 helylistája (294 hely) | forras=eszkozok/lapgen_helyszam.py a gyors próbákon: ~/.pardes/f284/alap (f430c2bc, külön munkafában) és ~/.pardes/f284/<vege> (a csomag végső kódja); helyenként: naplok/F284_meres.tsv | ts=2026-12-09`

| lap | alap élő | vége élő | igazoltan eltűnt | „nem igazolt” lett |
|---|---|---|---|---|
| TEREMT-001 | 22 | 18 | 4 | 0 |
| HAMART-001 | 129 | 109 | 20 | 0 |
| ISTENTISZT-001 | 21 | 11 | 9 | 1 |
| összesen | 172 | 138 | **33** | 1 |

- Okcsoportonként (köztes próbák, élő T/H/I): alap 22/129/21 → K25 22/129/21 → G4 22/125/20 → G5 18/118/14 → G8 18/109/11. Az élő hely fogyása: G4 5, G5 17, G8 12 (ebből 1 „nem igazolt”); a mintaív becslése G4 6, G5 17, G8 12 volt.
- A „nem igazolt” hely (ISTENTISZT, 1Móz 25:21, „nem derül ki, melyik helyről mutat ide”) a lapon kézzel nézve javult: a cella közös jegyzetbe került, „(f) A Károli-fordítás kereszthivatkozása innen: az ApCsel 2:21.”; a helyszám a jegyzetszöveget nem igazolja, ezért nem számít (F241-K27).
- Élő maradt a csomag területén: a G7 négy helye (`kolofon.megjeloles`, TEREMT 3, HAMART 1; F241-K28) és a G10 két helye (`s9.tanu.ki.kor`, adatlépés, nem e csomagé).
- A régi detektorok bukásszáma minden próbán változatlan: 3/65/7.
- A kiadott `lexikon/` lap nem változott (a diff nem érinti).

## Mit tartalmaz a PR

| commit | tétel | mi változott |
|---|---|---|
| F284.0 | F241-K25 | `szamitas/kizart.py` `_suly`: a nem csoportos sor súlya a motívum versei nélkül, és a más sorban már számolt vers egyszer; a halmaz a `vizsgalat` új `bent_kodok` mezőjéből. Teszt: `teszt_kizart.py` `MotivumVersSuly`. |
| F284.1 | G4 (3.1–3.2) | `k3.jegyzet.kereses` a szó lapírásával; `s4.p7.nincs_lista.gorog/.heber` a `s4.p6.tars.nincs` alakján, „a SECE szólista …” |
| F284.2 | G5 (4.1–4.7) | táblafej-állandók (`elofordulas.FEJLEC_UBS`, `FEJLEC_PARDES`, `kapcsolatok.FEJLEC_SZINT`); `s4.p9.mutato`, `e2.ubs_magyarazat`, `s5.magyarazat` (+ `.tobb_sor`), `s7.hatokor`, `s7.lelet*` (a bizonyosság szavai a névtáblából), `k3.kh_masutt`, `s9.tanu.lab` család (a forráslista a modellből) |
| F284.4 | G8 (6.1–6.2) | a szavazatszám zárójelben (`s6.miert.szavazat`, `.tobb`, `s6.miert.reszlet`); a forráshely kiolvasása az „ApCsel” alakú rövidítésnél (`bemenet/kereszthiv._HELY_RX`) |
| F284.5 | térkép | `eszkozok/lapgen/TERKEP.md` (`lapgen_terkep.py --ir`) |
| F284.6 | F241-K28 | a G7 kérdése (`naplok/F284_kerdes.md`) |

Az F284.3 (G7) szándékosan hiányzik (DT-F284a).

## A menet

**K25 (F284.0).** `scope=ANTROP-001 bemenet-felmérés | forras=naplok/218C_ANTROP001_bemenet_felmeres.py a K25 commit külön munkafáján, ~/py311 | ts=2026-12-09` — `# szakasz: 19; hiba összesen: 0` (előtte: a 3. szakasz kapuja 1730 ≠ 1729). A három próbalap a K25 után betűre azonos az alappal (mind a hat fájl, `diff -q`).

**A 6.2 mérése.** `scope=adat/jeloltek.tsv, 302 kereszthivatkozás-jelölés | forras=a végrehajtó szkriptje | ts=2026-12-09` — kiinduló hely nélküli TSK+Károli utalás az adatban: **0**. A lapon álló 14 „hely nélküli” sor (mind ISTENTISZT) adata rögzíti a helyet; a kiolvasás hibázott (`_HELY_RX` nem ismerte a belső „ApCsel” alakot). A mintaív feltételes mondata ezért nem került a lapra.

**Osztálykapu.** `sablon_osztalykapu.py --kapu --alap origin/main` minden okcsoport után: új 0, elavult 0, jóváhagyás nélküli új sor 0; a három `KOD_NYERS` ismert sor kikerült.

**Az alap mérése külön munkafában.** A gyors próba a futás idején olvassa a munkafát; az alap ezért a kiinduló fejen (f430c2bc) külön munkafában futott, hogy a közben írt kód ne kerüljön bele. Az okcsoportonkénti próbák ugyanígy, commitonként külön munkafában.

## Talált hibák a briefen kívül

- **HF83** (a mintaív: „a mai lapon nem áll”): áll — a HAMART 6. szakaszában kétszer, „Egy másik motívum tárgya: … motívum (TEREMT-002) tagja” (Jer 4:23, 4:28). Az indoklás-mezőben van, az F283 területe: itt nem javítva; az F283-nak és az F286 záró olvasásának jelezve.
- **A mintaív 3.1 példaszava** (H:921 „καταράομαι”): a lapon az adat szerinti „καταφθείρω (kataftheiró)” áll; a mondat helyes, a példa volt téves. Nincs teendő.
- **Mintaíven kívüli esetek, a három lapon nem jelennek meg:** üres tanútáblánál a `s9.tanu.lab` forrásmondat elmarad (korábban akkor is kiíródott); tartomány-értékű szavazatnál (pl. `2–4`) a darabszám nem áll. Új mondat egyikhez sem kellett.

## A G7 (F241-K28)

A kérdés és a javaslat: `naplok/F284_kerdes.md`. A 2. kérdésre az integrátor döntött (DT-F284a): az F284 a G7 nélkül zár, a G7 az F285 első tétele; az 1. kérdésre a szerkesztő (az integrátoron át, a kérdés: „A Kolofon licenc-megjelölései licencadónként, a mintaív címkéivel álljanak (A)?”): „Igen, az A szerint”. A döntés helyőrzővel az F285 ágának döntésfájljába kerül; a G7 kódja ott készül.

<!-- FUGGETLEN -->

## Zárás

<!-- ZARAS -->

## Munkaidő (D4, a tervező gazda 5)

| nap | idő | tartalom |
|---|---|---|
| 2026-12-09 | 13:33– | indulás, átadó, alap; a kód (Sonnet) 13:36–14:20; mérés, K28 |
