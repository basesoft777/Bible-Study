# F284 — az enyhe kör A csomagja (K25 + G4 + G5 + G8; a G7 az F285-be): jelentés

**A szerkesztő szava:** „A javaslat szerint megyünk tovább. Te készítesz el minden feladat briefet. És inditod el őket. Párhozamosan ha lehetséges.” — a mért eredmény: az A csomag a saját alapjához (D13) 172 → 140 élő helyet hagy a három lapon, ebből **32 igazoltan eltűnt** (≥ 30), a G7 nélkül (DT-F284a); a G4, G5, G8 egyetlen helye sem maradt élő, a lapon minden „… kereszthivatkozása innen: X” forráshelyét a megnevezett tábla igazolja (gépi kapu, DT-F284c).

`scope=TEREMT-001, HAMART-001, ISTENTISZT-001 (TUDOMANYOS nézet), az F282 helylistája (294 hely) | forras=eszkozok/lapgen_helyszam.py a gyors próbákon: ~/.pardes/f284/alap (f430c2bc, külön munkafában) és ~/.pardes/f284/vege5 (1be5dd43, a csomag végső kódja, a K29-kör után); helyenként: naplok/F284_meres.tsv | ts=2026-12-09T16:07`

| lap | alap élő | vége élő | igazoltan eltűnt | „nem igazolt” lett |
|---|---|---|---|---|
| TEREMT-001 | 22 | 18 | 4 | 0 |
| HAMART-001 | 129 | 109 | 20 | 0 |
| ISTENTISZT-001 | 21 | 13 | 8 | 0 |
| összesen | 172 | 140 | **32** | 0 |

- Okcsoportonként (köztes próbák, élő T/H/I): alap 22/129/21 → K25 22/129/21 → G4 22/125/20 → G5 18/118/14 → G8 18/109/11 → 1. és 2. javítókör 18/109/11 → K29-kör 18/109/13. Az élő hely fogyása: G4 5, G5 17, G8 12; a mintaív becslése G4 6, G5 17, G8 12 volt.
- A K29-kör két ISTENTISZT-helyet visszaadott az élők közé, helyesen: a „nem derül ki, melyik helyről mutat ide” helyeken (1Móz 25:21 ← ApCsel 2:21, Károli-cella; és a 1286. sor, `s6.miert.tsk_karoli.hely_nelkul`) a G8 a jelölt-adat forráshelyét tette ki, de azt a megnevezett tábla nem igazolja, ezért a forráshely ismét nem jelenik meg (DT-F284c). Előtte a 33-ból az egyik ilyen hely számított eltűntnek, a másik „nem igazolt” volt.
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
| F284.7–F284.8 | dokumentum | DT-F284a, a jelentés váza, az 1. ellenőrzés jelentése |
| F284.9 | 1. ellenőrzés 1. | a szavazat és a darabszám a TSK-táblából (`bemenet/kereszthiv.b44_par_szavazatok`, `szamitas/kereszthiv.ajanlas_miert`), nem a jelölt-sor csoportszintű listájából |
| F284.10, F284.16 | 1. ellenőrzés 2. | a 3.1 kódos visszaesése névelővel; a 3.2 szótári alak nélküli SECE-sora megáll (`KapuHiba`) |
| F284.11–F284.12 | 1. ellenőrzés 3.–4. | G4-tesztek (`teszt_kizart.G4Mondatok`); `teszt_lxx.py` `unittest.main()` |
| F284.13 | 1. ellenőrzés 5. | a `s9.tanu.lab` (több forrás, verslánc nélkül) és a `s9.tanu.lab.verslanc.egy` sor ki; ilyen kombinációnál a generátor megáll |
| F284.14 | 1. ellenőrzés 6. | üres tanútábla: nincs kettős üres sor |
| F284.17 | code-review 1. | több forráshelynél szavazat csak forráshelyenként pontosan egy igazolt párral |
| F284.18 | code-review 2. | a hívatlan `s6.miert.tartomany` sablonsor ki |
| F284.20–F284.21 | dokumentum | a javítókör jelentése, a mérés, a 2. ellenőrzés jelentése |
| F284.22 | 2. ellenőrzés 1. | a TSK-cellában csak a TSK-ból igazolt forráshely áll (DT-F284b (1)) |
| F284.23 | 2. ellenőrzés 2. | tipográfiai mínuszjel a szavazatban (`s6.miert.szavazat.negativ` jelölősor; DT-F284b (2)) |
| F284.24 | 2. ellenőrzés | a `Miert` docstring |
| F284.26–F284.29 | dokumentum | DT-F284b, a mérés, a 3. ellenőrzés jelentése, F241-K29 |
| F284.30–F284.31 | F241-K29 (DT-F284c) | a vegyes TSK–Károli és a Károli-cellák címkéje az igazoló gyűjteményt mondja (TSK: `b44_par_szavazatok`; Károli-KH: `b43_karoli_kh` megerősített sorai), különben forráshely nélkül; gépi kapu (`szamitas/kereszthiv._forras_kapu`, `KapuHiba`) minden „… innen: X” cellára; teszt: `teszt_kereszthiv.CimkeEsKapu` |
| F284.15, F284.19, F284.25 | térkép | `TERKEP.md` |

Az F284.3 (G7) szándékosan hiányzik (DT-F284a).

## A menet

**K25 (F284.0).** `scope=ANTROP-001 bemenet-felmérés | forras=naplok/218C_ANTROP001_bemenet_felmeres.py a K25 commit külön munkafáján, ~/py311 | ts=2026-12-09` — `# szakasz: 19; hiba összesen: 0` (előtte: a 3. szakasz kapuja 1730 ≠ 1729). A három próbalap a K25 után betűre azonos az alappal (mind a hat fájl, `diff -q`).

**A 6.2 mérése.** `scope=adat/jeloltek.tsv, 302 kereszthivatkozás-jelölés | forras=a végrehajtó szkriptje | ts=2026-12-09` — kiinduló hely nélküli TSK+Károli utalás az adatban: **0**. A lapon álló 14 „hely nélküli” sor (mind ISTENTISZT) adata rögzíti a helyet; a kiolvasás hibázott (`_HELY_RX` nem ismerte a belső „ApCsel” alakot). A mintaív feltételes mondata ezért nem került a lapra.

**Osztálykapu.** `sablon_osztalykapu.py --kapu --alap origin/main` minden okcsoport után: új 0, elavult 0, jóváhagyás nélküli új sor 0; a három `KOD_NYERS` ismert sor kikerült.

**Az alap mérése külön munkafában.** A gyors próba a futás idején olvassa a munkafát; az alap ezért a kiinduló fejen (f430c2bc) külön munkafában futott, hogy a közben írt kód ne kerüljön bele. Az okcsoportonkénti próbák ugyanígy, commitonként külön munkafában.

## Talált hibák a briefen kívül

- **HF83** (a mintaív: „a mai lapon nem áll”): áll — a HAMART 6. szakaszában kétszer, „Egy másik motívum tárgya: … motívum (TEREMT-002) tagja” (Jer 4:23, 4:28). Az indoklás-mezőben van, az F283 területe: itt nem javítva; az F283-nak és az F286 záró olvasásának jelezve.
- **A mintaív 3.1 példaszava** (H:921 „καταράομαι”): a lapon az adat szerinti „καταφθείρω (kataftheiró)” áll; a mondat helyes, a példa volt téves. Nincs teendő.
- **Mintaíven kívüli esetek, a három lapon nem jelennek meg:** üres tanútáblánál a tanúk forrásmondata elmarad (korábban akkor is kiíródott); a 4.7 két nem jóváhagyott kombinációjánál és a szótári alak nélküli SECE-sornál (3.2) a generátor `KapuHiba`-val megáll, a mondat ilyenkor mintaként a szerkesztő elé megy. A 3.2 javasolt mondatmintája (`s4.p7.nincs_lista.<nyelv>.csak_strong`: „**{strong}** — *a forrás nem tárgyalja* *(a SECE szólista nem ad hozzá héber/görög megfelelőt)*”) a B csomag mintaívére vár.
- **A TSK-tábla kulcsa KJV-számozású.** `scope=Préd 9:3–9:6 | forras=konkordancia/Karoli_versmegfeleltetes.tsv (KEZI sorok) és konkordancia/TSK_kereszthivatkozasok.tsv (1Móz 6:5 sorai) | ts=2026-12-09` A Préd 9:5 (Károli) a KJV 9:3-nak felel meg (`konkordancia/Karoli_versmegfeleltetes.tsv`), ezért az „1Móz 6:5 → Préd 9:3 = 21” a Préd 9:5 sor szavazata: helyes, nem adateltérés (az 1. ellenőrzés és a besorolás ezt félreolvasta).
- **Több forráshelyes TSK-sorok: a jelölt-adat egyik forráshelye a TSK-táblában nem igazolt** `scope=HAMART-001, TSK-forrású minősítési sorok | forras=adat/jeloltek.tsv × konkordancia/TSK_kereszthivatkozasok.tsv a B34-megfeleltetéssel (bemenet/kereszthiv.b44_par_szavazatok), a végrehajtó sorlistája a c2f83e32 után | ts=2026-12-09` — 14 sor; a cellából a nem igazolt forráshely kiesett (F284.22, DT-F284b (1)), az adat nem változott (lelet): az 1Móz 4:11 esett ki a 3Móz 26:20, 26:36, 5Móz 28:23, 28:24, 28:65, 28:66 sorából; az 1Móz 4:12 az 5Móz 28:15, 28:20, 29:19, 29:21 sorából; az 1Móz 6:13 az 1Pét 3:19, 3:20, 2Pét 2:5 sorából; az 1Móz 6:12 a Zsid 11:7 sorából. A TEREMT-001 és az ISTENTISZT-001 sorain forráshely nem esett ki.
- **Negatív és nulla szavazat** (DT-F284b (2)) `scope=HAMART-001, az 1Móz 3:17 és 3:18 TSK-utalásai | forras=konkordancia/TSK_kereszthivatkozasok.tsv (eszkozok/lekerdez.py tsk) és a vege4 próbalap | ts=2026-12-09`: a HAMART-on a Zsolt 90:7, 90:9, Mt 22:12 sora „… az 1Móz 3:17 (olvasói szavazat: −1).”, a Róm 14:2 sora „… az 1Móz 3:18 (olvasói szavazat: 0).”; a TSK-tábla igazolt értékei, tipográfiai mínuszjellel.

## A G7 (F241-K28)

A kérdés és a javaslat: `naplok/F284_kerdes.md`. A 2. kérdésre az integrátor döntött (DT-F284a): az F284 a G7 nélkül zár, a G7 az F285 első tétele; az 1. kérdésre a szerkesztő (az integrátoron át, a kérdés: „A Kolofon licenc-megjelölései licencadónként, a mintaív címkéivel álljanak (A)?”): „Igen, az A szerint”. A döntés helyőrzővel az F285 ágának döntésfájljába kerül; a G7 kódja ott készül.

## Code-review

*A `/code-review high` (a tervező, claude-opus-5-5) a `f430c2bc..f871b726` tartományon. **Sorrend-eltérés:** a `teljes` szint a független ellenőrzés elé kéri (BRIEF_SABLON „Jelentés” 1b); elmaradt, ezért az 1. ellenőrzés után, a javítókör végén, a 2. ellenőrzés előtt futott (az integrátor, 2026-12-09: „A pótolt `/code-review` sorrendjét a jelentés jelezze”).*

| # | lelet | súly | kimenet |
|---|---|---|---|
| 1 | több forráshelynél a TSK-szavazat nem köthető a forráshoz (`szamitas/kereszthiv.py` `ajanlas_miert`, a lapított lista): „az 1Móz 4:11 és 4:12 (olvasói szavazat: 4)”, HAMART 14 sor | fontos | javítva (F284.17): szavazat csak forráshelyenként pontosan egy igazolt párral |
| 2 | a `s6.miert.tartomany` sablonsor a `_szavazat` törlése óta hívatlan | apró | javítva (F284.18): a sor ki; hivatkozás nem volt rá |
| 3 | a K25 `latott_versek` halmaza csoportokon átível: más adatnál a második csoport fejléce kevesebb verset mondhat a sorainál | apró | elvetve: a brief K25-szabálya („a vizsgálatban már számolt versek nélkül”) és a kapu egyezése ezt kéri; a három lapon nem fordul elő |

## Független ellenőrzés — 1. ellenőrzés

*A `fuggetlen-ellenor` (claude-fable-5-2) jelentése szó szerint, a `f430c2bc..d646e048` tartományon; a hívó session mentette, változtatás nélkül.*

ELTÉRÉS: 7 tétel

Brief: `F284_A_CSOMAG_BRIEF.md` (végrehajtó: `naplok/F284_VEGREHAJTO_BRIEF.md`) · tartomány: `f430c2bc..d646e048` · szint: `teljes` (`python eszkozok/feladatok.py szint 284` → `SZINT #284 teljes 2 kör`) · munkafa: `/home/biblialex/Bible-Study/.claude/worktrees/f284-a-csomag-75081a`

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 0. modell | OK | `.claude/agents/fuggetlen-ellenor.md:5` | A kért modell `fable`, a session Fable 5.2 (`claude-fable-5-2`). A diff adattábláiban nincs `modell` mező. A commitok társszerző-sora (`git log --format='%h %(trailers:key=Co-Authored-By,valueonly)'`): 5× Claude Sonnet 5.5, 1× Claude Opus 5.5; ez a brief szereposztásával egyezik, a tényleges modellt innen nem tudom igazolni. |
| 3. CI | NEM ELLENŐRIZHETŐ | — | `gh run list --commit d646e048` és `--branch claude/f284-a-csomag` üres: a fejre nincs CI-futás. Helyette magam futtattam: `PARDES_E28_CSAK=HAMART-001 python eszkozok/ellenorzes/futtat.py --valtozott <a diff 20 fájlja> --diff-alap f430c2bc --diff-fej d646e048` → rc=0, HIBA 0. E2–E16, E19, E20, E26, E28, E29, E31–E33, E35–E48: 0 találat. JELENTÉS: E25 (2), E27 (45), E34 (13), E30 (2: ékezet a 23e7270f és az 5598ba5f üzenetében). Az E28 szűkítve futott, mert a hívó nehéz futást tiltott; generátorváltozásnál a szabály szerint nem szűkíthető, a teljes E28 a CI-re marad. Az E17 a kimenetben nem szerepel. |
| Hívó 1.: sablonsorok a mintaív szerint (3.1, 3.2, 4.1–4.6, 6.1 alapesetei) | OK | `adat/lapgen_sablonok.tsv` | `git diff f430c2bc..d646e048 -- adat/lapgen_sablonok.tsv` és `git diff --no-index -U0 ~/.pardes/f284/alap/lexikon/<ID>_TUDOMANYOS.md ~/.pardes/f284/g8/…` mindhárom lapra. Betűre egyeznek a mintaívvel és a g8 lapon így állnak. A 3.2 `<sup class="strong">` alakja a `s4.p6.tars.nincs` sorát követi, ahogy a mintaív kéri. |
| Hívó 1.: mintaívben nem szereplő változat (4.7) | ELTÉRÉS | `adat/lapgen_sablonok.tsv:889`, `:892` | A `s9.tanu.lab` (több forrás, verslánc nélkül) és a `s9.tanu.lab.verslanc.egy` (egy forrás, verslánccal) kombinációt a mintaív 4.7 nem írja le; ott csak „egy forrás verslánc nélkül” és „több forrás verslánccal” áll. A három lapon egyik sem jelenik meg. A brief 3. ⛔ pontja szerinti kérdés nem készült róluk. |
| Hívó 5.: `dontes` mezők (D12) | ELTÉRÉS | `adat/lapgen_sablonok.tsv:889`, `:892` | A fenti két sor `dontes` mezője „szerkesztői döntés (a szerkesztő, 2026-12-08: „jóváhagyom”; … DT1120 …)”. A D12 elve szerint a jóváhagyás szava nem állhat a mintaív által le nem írt változaton („analógia; a mintaív szó szerint nem írja le”). A többi új `dontes` sor mintaív-mondatot vagy annak darabját hordozza. Az ismert-lista: `git diff … -- adat/sablon_osztalykapu_ismert.tsv` → 5 sor törölve (KOD_NYERS ×3, HIVATKOZAS ×2), új sor 0, új „jóváhagyta” 0. |
| Hívó 2.: K25 számolás | OK | `eszkozok/lapgen/szamitas/kizart.py:203-215`, `szamitas/vizsgalat.py:125-128,176-182` | Kódolvasás: a `_suly` nem csoportos ága a vizsgálat `egyen` szótárával azonos (a `bent_halmaz` nélkül, versenként egyszer); a csoportos ág változatlan. `teszt_kizart.py` → 26 teszt OK, köztük az ANTROP-001 kapuja. `~/.pardes/f284/k25_meres.tsv`: `hiba összesen: 0`. `git diff --no-index --numstat alap/… k0/…` a három lap TUDOMANYOS és KIZARASOK fájljára üres: a K25 után a lapok betűre azonosak. |
| Hívó 2.: a `latott` hatása más adatnál | OK (megjegyzéssel) | `szamitas/kizart.py:232,302` | A három lap mai számai nem változhatnak, mert eddig a kapu megbukott volna ott, ahol a `latott` vagy a `bent` szűr. Más adatnál a csoportonkénti versszám a `CSOPORT_REND` sorrendjétől függ: a két csoportban álló vers az elsőnél számít, a második fejléce („n eset, v vers”) kevesebbet mond a sorai celláinál. Csak motívum-versekből álló sor súlya 0. Kétszer felvett vers eddig kapuhibát adott, most némán összevonódik. Ez megfelel a végrehajtó briefnek; ilyen esetre teszt nincs. |
| Hívó 3.: G8 darabszám | ELTÉRÉS | `eszkozok/lapgen/megjelenites/md/kereszthiv.py:97-101` | A „két/három utalás” a jelölt-sor szavazatlistájának hossza, nem a sor versére mutató utalások száma. `adat/jeloltek.tsv`: a Préd 7:29 és a Préd 9:5 sor egyaránt `TSK 1Móz 6:5 (20, 21)`. `konkordancia/TSK_kereszthivatkozasok.tsv`: `1Móz 6:5 → Préd 7:29 = 20`, `1Móz 6:5 → Préd 9:3 = 21`. A g8 lapon mindkét sorban „az 1Móz 6:5 (két utalás, olvasói szavazat: 20, 21)” áll, pedig egy-egy utalás mutat rájuk. Ugyanígy: Jób 16:18 és 31:38 „(két utalás … 4, 2)” (TSK: 4, ill. 2); 2Pét 3:10 és 3:12 „(két utalás … 4, 5)” (TSK: mindkettő 5; a 4 a 2Pét 3:6–7-é). A mondat betűre a mintaív 6.1-é, a kitöltés a sorra nézve félrevezető. A közös jegyzetben (ISTENTISZT (n): Róm 10:12, 15/18/15 három sorra) az állítás helytálló. |
| Hívó 3.: több forráshely + darabszám | ELTÉRÉS (az előző része) | HAMART g8 lap, (s) jegyzet | „az 1Móz 6:12 és 6:13 (három utalás, olvasói szavazat: 3, 4, 2)”: a mintaív változata „több utalás ugyanonnan”; a két forráshelyes eset nincs benne. |
| Hívó 3.: tartomány-érték, `_HELY_RX` | OK | `bemenet/kereszthiv.py:48`, `megjelenites/md/kereszthiv.py:98` | Tartománynál nincs darabszám: lapon „(olvasói szavazat: 2–4)”, teszt `test_tartomany_szavazatnal_nincs_darabszam`. Az „ApCsel” kiolvasása: ISTENTISZT g8-on 14 sor kap forráshelyet. `teszt_kereszthiv.py` → 27 teszt OK, köztük a teljes `adat/jeloltek.tsv`-n futó hely-nélküli mérés (0). A normalizáló táblában belső nagybetűs magyar rövidítés csak az `ApCsel`; a „JSir” lap-alakot a minta továbbra sem olvasná, a mai adatban ilyen nincs. |
| Hívó 4.: 4.7 a modellből | OK | `megjelenites/md/hatastortenet.py:349-363` | A lista `{t.forras for t in tk.sorok}`, ugyanaz a mező, amelyből a „Forrás” oszlop készül. A `TanuForras` négy értéke mind le van fedve, a sorrend a mintaívé. `teszt_s9_hatastortenet.py` → 25 teszt OK. A g8 lapokon T, H, I a mintaív szerint áll. |
| Hívó 4.: üres tanútábla | ELTÉRÉS (enyhe) | `megjelenites/md/hatastortenet.py:410-412` | Üres `tk.sorok` mellett a forrásmondat kimarad, de az `iro.ures()` lefut az `olvasoi_bekezdes` saját üres sora után, így két üres sor keletkezik. Erre az ágra nincs teszt. |
| Hívó 6.: tiltott fájlok, `lexikon/` | OK | — | `git diff --numstat f430c2bc..d646e048 -- adat konkordancia lexikon nyilt_mag .github eszkozok/lapgen/alakosztaly.py eszkozok/lapgen/bemenet/olvasoi_indok.py` → csak `adat/lapgen_sablonok.tsv` (24/14) és `adat/sablon_osztalykapu_ismert.tsv` (1/6). Az `adat/olvasoi_indoklasok.tsv` és az `adat/olvasoi_nevtabla.tsv` nem változott. E28 (HAMART-001): 0 találat. |
| Hívó 7.: G4 hiány-ága | ELTÉRÉS | `megjelenites/md/szocikkek.py:264-265`; `megjelenites/md/kizart.py:86` | 3.2: ha `tabla.szo.alak is None`, a `szo_iras` a Strong-számot adja, a sor `**G1944**<sup …>G1944</sup> — …` lesz (kétszer a nyers kód). A szomszédos `tabla_cim` ágnak van `csak_strong` változata, ennek nincs. 3.1: szótári alak nélkül a `szo_nevelovel` a `d12.szo.strong` ágra esik, a mondat „Forrás: keresés G2704 szóra; …”, névelő nélkül, nyers kóddal. A három lapon egyik sem áll. |
| Hívó 7.: G4 tesztje | ELTÉRÉS | `eszkozok/lapgen/tesztek/` | Az F284.1 commit tesztet nem hozott. A tesztfájlokban sem a `k3.jegyzet.kereses` új mondatára, sem a `s4.p7.nincs_lista` új alakjára nincs állítás (keresés a tesztfájlokban: csak `teszt_kizart.py:203`, az a jegyzet fajtáját nézi, nem a szövegét). Fedetlen: az egy- és a több szavas mondat, valamint mindkét hiány-ág. |
| Hívó 7.: a `teszt_lxx.py` közvetlen futtatása | ELTÉRÉS | `eszkozok/lapgen/tesztek/teszt_lxx.py` (fájlvég) | A fájlban nincs `if __name__ == '__main__': unittest.main()`. A brief szerinti közvetlen futtatás (`…/.venv/bin/python eszkozok/lapgen/tesztek/teszt_lxx.py`) rc=0, üres kimenettel, 0 tesztet futtat, így a 4.3 új `TablaMagyarazat` osztálya sem fut. `python -m unittest teszt_lxx` (a `tesztek/` könyvtárból) → 22 teszt OK. A hiány korábbi, de a commit ide tett új teszteket. |
| Hívó 7.: a többi tesztfájl | OK | — | Közvetlen futtatás: `teszt_kizart.py` 26 OK, `teszt_kereszthiv.py` 27 OK, `teszt_kapcsolatok.py` 21 OK, `teszt_s9_hatastortenet.py` 25 OK. A `python eszkozok/teszt_futtat.py --diff f430c2bc` nem futott (a hívó nehéz futást tiltott). Két tesztfutásom rövid ideig átfedte egymást. |
| G: helyszám ≥ 30 (DT1126, D13) | OK | `~/.pardes/f284/alap_helyszam.txt`, `g8_helyszam.txt` | Élő T/H/I 22/129/21 → 18/109/11; „javítva” 97 → 130 (+33); „nem igazolt” 4 → 5. A g8 a 23e7270f-en készült; `git diff --stat 23e7270f..d646e048` csak a `TERKEP.md`-t, a briefet és a kérdésfájlt érinti. A helyszám szkriptjét nem futtattam újra. |
| G: az ismert-lista valódi sorai fogynak | OK | `adat/sablon_osztalykapu_ismert.tsv` | 5 „valódi” sor törölve, új 0. A kaput (`sablon_osztalykapu.py --kapu`) nem futtattam: NEM ELLENŐRIZHETŐ, hogy „új 0, elavult 0”. |
| ⛔ 3. (új lapmondat → kérdés) | részben | `naplok/F284_kerdes.md` | A G7-re megvan (F241-K28, `var`; a brief döntésnaplójában is). A 4.7 két változatára és a 6.1 két forráshelyes esetére nincs (l. fent). |
| D: döntésnapló | OK | `F284_A_CSOMAG_BRIEF.md:55-56` | Két sor; `allapot: dontesre_var`. A `dontesek/uj/f284-a-csomag.md` és a `naplok/F284_jelentes.md` a diffben nincs (a zárás még hátra van). |
| A1 | OK | `naplok/F284_kerdes.md:7,54` | A kérdésfájl mindkét mérése proveniencia-sort visel. |
| A2 | OK | — | `git diff --stat … -- NYITOTT_FELADATOK.md FELADATOK.md nyitott dontesek` üres; nyitott tételt a diff nem érint. |
| A3–A5 | OK (nem érintett) | — | A diff nem hoz tematikus párhuzamot, Remez/Sod réteget vagy nevesített tanítót; sablon- és megjelenítőkód változik. |
| A6 | OK | — | E12–E15: 0 találat a saját futásban. |
| Lista 1.: törölt vagy kiszűrt sorok | OK | — | Sablontábla: 14 sor szövege cserélődött (törlés + új alak), tényleges sortörlés 0. Ismert-lista: 5 sor törölve (KOD_NYERS: `k3.jegyzet.kereses`, `s4.p7.nincs_lista.gorog`, `.heber`; HIVATKOZAS: `s4.p9.mutato`, `s7.hatokor`), plusz a fejléc cseréje. |
| Lista 2.: kulcstartomány | OK | — | A `megbizhatosag` névtábla mindhárom kulcsa megvan (`magas` → biztos, `közepes` → kevésbé biztos, `alacsony` → bizonytalan). A négy `TanuForras`-értékhez négy `s9.tanu.lab.forras.*` sor tartozik. |
| Lista 3.: a „nulla-diff” hatóköre | OK | — | A K25 utáni azonosság a három próbalap `~/.pardes/f284/alap` és `k0` kimenetére szól (TUDOMANYOS és KIZARASOK). Nem szól az ANTROP-001 lapra és más motívumra. A kiadott `lexikon/` a diffben érintetlen. |
| Lista 4.: táblák sorszáma | ELTÉRÉS (enyhe) | `adat/lapgen_sablonok.tsv` | `git diff --numstat … -- 'adat/*.tsv' 'konkordancia/*.tsv'`: `lapgen_sablonok.tsv` +24/−14 = **+10 sor**; `sablon_osztalykapu_ismert.tsv` +1/−6 = **−5 sor**; `konkordancia/` 0. A +10 eléri a küszöböt, bontási napló a diffben nincs. A saját bontásom: `s5.magyarazat.tobb_sor` 1; `s6.miert.szavazat.tobb`, `s6.miert.reszlet` 2; `s9.tanu.lab.egy`, `.verslanc`, `.verslanc.egy` 3; `s9.tanu.lab.forras.*` 4. |
| Lista 5.: ⛔ pontok | részben | — | L. a „⛔ 3.” sort. |

Az eltérések súlyossági sorrendben:

1. **G8 darabszám** (`/home/biblialex/Bible-Study/.claude/worktrees/f284-a-csomag-75081a/eszkozok/lapgen/megjelenites/md/kereszthiv.py:97-101`): a „két/három utalás” a napló-csoport szavazatlistájának hossza, soronként kiírva. A Préd 7:29, Préd 9:5, Jób 16:18, Jób 31:38, 2Pét 3:10 és 2Pét 3:12 sorában így a lap több utalást és idegen szavazatot mond, mint amennyi a TSK szerint arra a versre mutat. A mondat a mintaívé, ezért a kitöltés sorsa a szerkesztőé.
2. **G4 hiány-ágai**: szótári alak nélkül a 3.2 sora kétszer írja ki a Strong-számot, a 3.1 mondata névelő nélküli nyers kódot ad. A mai három lapon nem áll elő.
3. **G4 teszt nélkül** ment be (3.1, 3.2).
4. **`teszt_lxx.py`** közvetlenül futtatva 0 tesztet futtat; a 4.3 tesztjei csak `python -m unittest`-tel futnak (úgy zöldek).
5. **4.7 két változata** (`s9.tanu.lab` többes alakja verslánc nélkül, `s9.tanu.lab.verslanc.egy`) nincs a mintaívben, mégis „jóváhagyom” hivatkozást visel, és kérdés nem készült róla.
6. **Üres tanútábla**: kettős üres sor, teszt nélkül.
7. **Bontási napló** hiányzik a sablontábla +10 sorához.

Megjegyzések, nem eltérések:
- A 7. szakasz bekezdésében a lelet most „30 kevésbé biztos”-t mond, a következtetés (`s7.biz.kozepes_tobbseg`, változatlan) ugyanott „közepes bizonyosságú”-t. A mintaív 4.5 csak a leletet érinti.
- A mintaív 3.1 H:921 példaszava (καταράομαι) nem a G2704-é. A `konkordancia/TBESG.txt` szerint G2704 = καταφθείρω; a lap az adat szerint helyesen ezt írja.
- A `megjelenites/md/lxx.py` `_HATASTORTENET` állandóját a fájl már nem használja.
- A fejre nincs CI-futás; a teljes E28 és a `teszt_futtat.py --diff` a záró kapura marad.

### Az 1. ellenőrzés besorolása (az `/elteres` 1. köre)

*Az integrátor döntése (local_06616e3b, 2026-12-09): „a besorolás mehet, mind a 7 tétel mechanikus”; az 1. tételnél a lapon csak a TSK-táblából igazolt darabszám és szavazat állhat, az adateltérés (Préd 9:5 ← 1Móz 6:5) lelet, nem javítás; az 5. tételnél a két jóváhagyatlan változat kikerül, a generátor megáll (ha a három lap valamelyikén előfordulna: ⛔).*

| # | kategória | javítás |
|---|---|---|
| 1 | mechanikus | a sor szavazata és darabszáma a TSK-táblából (B44), a forráshely → a sor verse pár szerint |
| 2 | mechanikus | a G4 hiány-ágai: a Strong-szám egyszer, a kódos visszaesés névelővel |
| 3 | mechanikus | tesztek a 3.1-re és a 3.2-re |
| 4 | mechanikus | `teszt_lxx.py` `__main__` |
| 5 | mechanikus | a két jóváhagyatlan 4.7-változat ki; ilyen kombinációnál a generátor megáll |
| 6 | mechanikus | üres tanútábla: egy üres sor; teszt |
| 7 | mechanikus | a sablontábla sorszámának bontása a jelentésben |

### A javítókör (1. kör, F284.9–F284.19)

- Mind a hét tétel javítva (a 7.: lent, „Táblák sorszáma”); a 2. tétel 3.2-fele a tervező technikai döntésével (az 5. tétel szabálya szerint): új sablonsor helyett megállás.
- Tesztek (közvetlen futtatás, a végrehajtó): `teszt_kereszthiv.py` 31 OK, `teszt_kizart.py` (benne `G4Mondatok` 5) OK, `teszt_lxx.py` 22 OK, `teszt_s9_hatastortenet.py` 28 OK, `teszt_sablontabla.py` 10 OK; osztálykapu: új 0, elavult 0, jóváhagyás nélküli új sor 0.
- A lapon (vege3 a g8-hoz): csak a G8 cellái változtak (pl. „Préd 7:29 … az 1Móz 6:5 (olvasói szavazat: 20).”); „két/három utalás” egyik lapon sem maradt; a régi detektorok 3/65/7, változatlan.

### Táblák sorszáma (1. ellenőrzés 7.)

`scope=adat/lapgen_sablonok.tsv, adat/sablon_osztalykapu_ismert.tsv | forras=git diff --numstat f430c2bc..d826417f és a kulcsok bontása | ts=2026-12-09`

- `adat/lapgen_sablonok.tsv`: +22/−15 = **+7 sor** (a 2. körrel +23/−15 = **+8**: a `s6.miert.szavazat.negativ` jelölősor). Új 9 (+1): `s5.magyarazat.tobb_sor`; `s6.miert.reszlet`, `s6.miert.szavazat.tobb`; `s9.tanu.lab.egy`, `s9.tanu.lab.verslanc`; `s9.tanu.lab.forras.hcf`, `.sefaria`, `.glossa`, `.chain_lineage`. Törölt 2: `s6.miert.tartomany` (hívatlan), `s9.tanu.lab` (a mintaív nem írja le a több forrás, verslánc nélkül alakot). Szövegében változott 13: `e2.ubs_magyarazat`, `k3.jegyzet.kereses`, `k3.kh_masutt`, `s4.p7.nincs_lista.gorog`, `.heber`, `s4.p9.mutato`, `s5.magyarazat`, `s6.miert.karoli_is`, `s6.miert.szavazat`, `s7.hatokor`, `s7.lelet`, `.alacsony`, `.mind_magas`.
- `adat/sablon_osztalykapu_ismert.tsv`: +1/−6 = **−5 sor** (KOD_NYERS 3, HIVATKOZAS 2; a +1/−1 a fejléc proveniencia-sora).

## Független ellenőrzés — 2. ellenőrzés

*A `fuggetlen-ellenor` (claude-fable-5-2) jelentése szó szerint, a `1b7db7ad..a93a9457` tartományon (a javítókör); a hívó session mentette, változtatás nélkül.*

ELTÉRÉS: 4 tétel

Brief: `F284_A_CSOMAG_BRIEF.md` · tartomány: `1b7db7ad..a93a9457` (F284.9–F284.20) · szint: `teljes` (`python eszkozok/feladatok.py szint 284` → `SZINT #284 teljes 2 kör`) · munkafa: `/home/biblialex/Bible-Study/.claude/worktrees/f284-a-csomag-75081a`

Az 1. ellenőrzés hét tétele és a code-review két javítása a besorolás szerint javult. A négy eltérés közül kettő a javítókör új következménye a lapon, kettő dokumentációs.

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 0. modell | OK | `.claude/agents/fuggetlen-ellenor.md:5` | A kért modell `fable`, a session Fable 5.2 (`claude-fable-5-2`). A diff adattábláiban nincs `modell` mező. A commitok társszerző-sora (`git log --format='%h %(trailers:key=Co-Authored-By,valueonly)' 1b7db7ad..a93a9457`): 11× Claude Sonnet 5.5, 1× Claude Opus 5.5; a tényleges modell innen nem igazolható. |
| 3. CI | NEM ELLENŐRIZHETŐ | — | `gh run list --commit a93a9457` és `--branch claude/f284-a-csomag` → `[]`: a fejre nincs CI-futás. A `futtat.py`-t nem futtattam: generátorváltozásnál az E28 nem szűkíthető, a hívó nehéz futást tiltott. Az E1–E48 és a teljes E28 a záró kapura marad. |
| 1. tétel (G8: szavazat és darabszám csak a TSK-ból) | OK | `eszkozok/lapgen/bemenet/kereszthiv.py:163-178`, `eszkozok/lapgen/szamitas/kereszthiv.py:121-137`, `eszkozok/lapgen/megjelenites/md/kereszthiv.py:90-97` | A pár forráshely → a sor verse, Károli-kulcsra váltva. `python eszkozok/lekerdez.py tsk "1Móz 6:5"` → `Préd 9,5 Votes=21`, `Préd 7,29 Votes=20`; `tsk "Róm 10:12"` → Fil 4,19 = 18, Jel 17,14 = 15, Róm 3,22 = 15. A záró próbalapon (`git diff --no-index ~/.pardes/f284/g8/… ~/.pardes/f284/vege3/…`, csak a G8 cellái) ugyanez áll soronként, „két/három utalás” nem maradt. További 25 HAMART-sor szúrópróbája (`tsk` az 1Móz 3:17, 3:18, 4:11, 4:12, 6:11, 6:13 helyre) mind egyezik. |
| 1. tétel mellékhatása: negatív és nulla szavazat a lapon | ELTÉRÉS | `eszkozok/lapgen/megjelenites/md/kereszthiv.py:93` | A vege3 HAMART-lapon új: „(e) … az 1Móz 3:17 (olvasói szavazat: -1).” (Zsolt 90:7, 90:9, Mt 22:12) és „Róm 14:2 … az 1Móz 3:18 (olvasói szavazat: 0).” A g8-on ezek „1–8”, illetve „2–3” tartományban álltak. Az érték igazolt (`tsk "1Móz 3:17"` → `Votes=-1` mindháromra; `tsk "1Móz 3:18"` → `Róm 14,2 Votes=0`). A mintaív 6.1 ilyen példát nem hoz, teszt nincs rá, a jelentés nem említi. A mínuszjel ASCII kötőjel. |
| 1. tétel maradéka: a forráshely-lista nem igazolt | ELTÉRÉS | `naplok/F284_jelentes.md:58` | 14 HAMART-sor cellája „utalása innen: az 1Móz 4:11 és 4:12.”, illetve „… 6:12 és 6:13.” (számolva: `git diff --no-index -U0 /dev/null …/vege3/…HAMART… \| grep -cE "\((n\|w)\) \|"` → 14). A TSK soronként csak az egyik forráshelyről ad utalást (`tsk "1Móz 4:11"`: 5Móz 28:15, 28:20, 29:19, 29:21; `tsk "1Móz 4:12"`: 3Móz 26:20, 26:36, 5Móz 28:23, 28:24, 28:65, 28:66; `tsk "1Móz 6:12"`: 1Pét 3:19, 3:20, 2Pét 2:5; `tsk "1Móz 6:13"`: Zsid 11:7). A lap állítása félig igazolatlan. A jelentés leletként az F286-ra hagyja, de nyitott tétel nincs róla (`nyitott/uj/f284-a-csomag.md` nem létezik). |
| code-review 1. (több forráshely: szavazat csak forráshelyenként egy párral) | OK | `eszkozok/lapgen/szamitas/kereszthiv.py:131-136` | Kódolvasás és teszt: `teszt_kereszthiv.py` → 31 teszt OK (négy új eset a `_parokkal` segédfüggvénnyel). A lapon a 14 sor szavazat nélküli. |
| code-review 2. (`s6.miert.tartomany` ki) | OK | `adat/lapgen_sablonok.tsv` | `git grep -n "s6\.miert\.tartomany\|_szavazat(" a93a9457` (a `lexikon`, `generalt*`, `naplok` nélkül) → 0 találat; a hívó `_szavazat` függvény is törölve. |
| 2. tétel (G4 hiány-ágai) | OK | `eszkozok/lapgen/megjelenites/md/kizart.py:78-83`, `eszkozok/lapgen/megjelenites/md/szocikkek.py:264-266` | 3.1: szótári alak nélkül „keresés a G9999 szóra”. 3.2: `KapuHiba`; az import megvan (`szocikkek.py:16`). `teszt_kizart.py G4Mondatok` → 5 teszt OK. |
| 3. tétel (G4 tesztek) | OK | `eszkozok/lapgen/tesztek/teszt_kizart.py:420-485` | Öt teszt: egy szó, több szó, kódos visszaesés, a 3.2 görög és héber sora, a megállás. Futtatva, zöld. |
| 4. tétel (`teszt_lxx.py`) | OK | `eszkozok/lapgen/tesztek/teszt_lxx.py:277-278` | Közvetlen futtatás: `Ran 22 tests … OK`. |
| 5. tétel (4.7: a két változat ki, megállás) | OK | `adat/lapgen_sablonok.tsv`, `eszkozok/lapgen/megjelenites/md/hatastortenet.py:360-369` | A `s9.tanu.lab` és a `s9.tanu.lab.verslanc.egy` sor törölve; hivatkozás csak a hiányukat állító tesztben maradt (`teszt_s9_hatastortenet.py:361`). A megállás a mai adatot nem érinti: `adat/visszhang_tanuk.tsv` motívumonkénti forrásai HAMART: chain_lineage, glossa, hcf, sefaria; TEREMT: chain_lineage, glossa, hcf; ISTENTISZT: hcf. Mind jóváhagyott alak, más motívumnak nincs sora. Két célzott teszt zöld. |
| 6. tétel (üres tanútábla) | OK | `eszkozok/lapgen/megjelenites/md/hatastortenet.py:416-418` | Az `iro.ures()` a mondat ágába került; `UresTanutabla` teszt zöld. |
| 7. tétel (bontási napló) | OK | `naplok/F284_jelentes.md:151-156` | `git diff --numstat f430c2bc..a93a9457 -- adat konkordancia lexikon nyilt_mag` → `lapgen_sablonok.tsv` 22/15, `sablon_osztalykapu_ismert.tsv` 1/6. A bontás (új 9, törölt 2, változott 13) a számmal egyezik. |
| Új kivétel a lapgenerálás útján | OK | — | Két új `KapuHiba`; egyik sem áll elő a mai adaton (a vege3 mindhárom lapja elkészült, a tanútábla kombinációi fent). |
| Tesztek teljessége | NEM ELLENŐRIZHETŐ | — | A `teszt_s9_hatastortenet.py`-ból csak három tesztet futtattam (zöld); a jelentés „28 OK” állítását és a `python eszkozok/teszt_futtat.py --diff 1b7db7ad` futást nem (nehéz futás tiltva). |
| G: helyszám ≥ 30 | NEM ELLENŐRIZHETŐ | `naplok/F284_meres.tsv` | A helyszám szkriptjét nem futtattam újra. Közvetve: a g8 → vege3 eltérés mindhárom lapon csak a TUDOMANYOS fájlban van (15/15, 132/124, 21/23 sor), a KIZARASOK azonos. A vege3 a `dfbb39f2`-n készült; `git diff --stat dfbb39f2..a93a9457` csak a `TERKEP.md`-t, a briefet, a jelentést és a mérést érinti. |
| G: a kiadott lap nem változik | OK | — | `git diff --numstat 1b7db7ad..a93a9457 -- lexikon nyilt_mag .github` üres. Az E28 a fejen nem futott (l. CI). |
| D: döntésnapló | ELTÉRÉS (enyhe) | `F284_A_CSOMAG_BRIEF.md:55-56`, `dontesek/uj/f284-a-csomag.md:1` | Az integrátor javítóköri döntései (az 1. tétel szabálya; az 5. tétel szabálya; „lelet, nem javítás”) csak a jelentés szövegében állnak. A brief döntésnaplója két soros maradt, a döntésfájlban csak a DT-F284a áll. A `CLAUDE.md` „Döntés az integrátoron át” szerint a session a döntést a döntésfájlba írja. |
| ⛔ 3. (új lapmondat → kérdés) | OK | — | A javítókör új sablonsort nem hozott (a sablontábla 0/−3). A jóváhagyatlan alakoknál megállás van. |
| A1 | ELTÉRÉS (enyhe) | `naplok/F284_jelentes.md:57-58` | A „Talált hibák” két új tétele (a Préd 9:5 ↔ KJV 9:3 megfeleltetés; a 14 sor hiányzó párja) lekérdezésből származik, de nincs mellette proveniencia-sor, és `manual` jelölés sincs. A „Táblák sorszáma” szakaszé megvan. |
| A2 | OK (a fenti kivétellel) | — | `git diff --numstat 1b7db7ad..a93a9457` nem érinti a `NYITOTT_FELADATOK.md`, `FELADATOK.md`, `nyitott/`, `dontesek/` fájlokat. A hiányzó nyitott tétel az „1. tétel maradéka” sorban áll. |
| A3–A5 | OK (nem érintett) | — | A diff megjelenítő- és számítókód, sablonsor-törlés és teszt; tematikus párhuzam, Remez/Sod réteg, nevesített tanító nincs benne. |
| A6 | NEM ELLENŐRIZHETŐ | — | Az E12–E15 a fejen nem futott. |
| Lista 1.: törölt sorok | OK | `adat/lapgen_sablonok.tsv` | Három sablonsor törölve: `s6.miert.tartomany` (hívatlan), `s9.tanu.lab`, `s9.tanu.lab.verslanc.egy` (jóváhagyatlan). |
| Lista 2.: kulcstartomány | OK | — | A megmaradt `s9.tanu.lab.egy` és `.verslanc` sorra a kód hivatkozik (`hatastortenet.py:364,366`); a négy `s9.tanu.lab.forras.*` sor megvan. |
| Lista 3.: a „nulla-diff” hatóköre | OK | — | „A helyállapot egyetlen helyen sem változott” a helyszámra szól, nem a lapszövegre: a lapszöveg a G8 celláiban változott. A kiadott `lexikon/` érintetlen. |
| Lista 4.: táblák sorszáma | OK | — | A javítókörben: `adat/lapgen_sablonok.tsv` −3 sor; más `adat/` és `konkordancia/` tábla 0. Az ág egészén: `lapgen_sablonok.tsv` +7, `sablon_osztalykapu_ismert.tsv` −5; a küszöb alatt, bontás van. |
| Lista 5.: ⛔ pontok | OK | — | L. a „⛔ 3.” sort. |

Az eltérések súlyossági sorrendben:

1. **A 14 két forráshelyes sor** a lapon mindkét forráshelyet a TSK utalásaként mondja, a TSK soronként csak az egyiket igazolja. A szavazat lekerült, a forráshely-állítás maradt, és követő nyitott tétel nincs róla.
2. **Negatív és nulla szavazat** jelent meg a HAMART-lapon (négy sor: háromszor −1, egyszer 0). Igazolt értékek, de a mintaív nem mutat ilyet; a szerkesztő nézése kell, a mínuszjel alakjára is.
3. **Az integrátor javítóköri döntései** nincsenek a döntésfájlban, sem a brief döntésnaplójában.
4. **Két lelet proveniencia-sor nélkül** áll a jelentésben.

Megjegyzések, nem eltérések:

- **Célhelyes sor:** az `ajanlas_miert` a forráshely → a sor verse párt keresi, a „→ célhely” mezőt nem. Ma a célhely mindhárom ilyen sorban a sor verse (Róm 10:11, Róm 10:12, Zsolt 105:15), ezért helyes. Eltérő célhelynél a szavazat más párhoz kötődne; teszt nincs rá.
- **Két forráshely szavazattal:** ha mindkét forráshelynek pontosan egy párja van, a cella „az 1Móz 6:12 és 6:13 (olvasói szavazat: 3, 4)” (`teszt_kereszthiv.py`, `test_ket_forrashely_mindket_par_megvan_sorrendben`). Ez az alak nincs a mintaívben, és a generátor itt nem áll meg, szemben a 4.7 megoldásával. A három lapon nem fordul elő.
- **Elavult docstring:** a `Miert` (`szamitas/kereszthiv.py:51`) még „(tól, ig) párok”-at ír; a mező már egész számok sora.
- **Saját eljárásom:** a megengedett körön túl egyszer `git grep`-et futtattam, és a `git diff --no-index … | grep` alakot a diffen kívüli fájlokra is használtam (próbalapok, `adat/visszhang_tanuk.tsv`, a mintaív). Mind csak olvasás. A próbalapokból csak a G8 celláit néztem.

## Független ellenőrzés — 3. ellenőrzés

*A `fuggetlen-ellenor` (claude-fable-5-2) jelentése szó szerint, a `27a5eb8e..d647856b` tartományon (a 2. javítókör); a hívó session mentette, változtatás nélkül.*

ELTÉRÉS: 2 tétel

Brief: `F284_A_CSOMAG_BRIEF.md` · tartomány: `27a5eb8e..d647856b` (F284.22–F284.27) · szint: `teljes` (`python eszkozok/feladatok.py szint 284` → `SZINT #284 teljes 2 kör`) · munkafa: `/home/biblialex/Bible-Study/.claude/worktrees/f284-a-csomag-75081a`

A 2. ellenőrzés négy tétele a DT-F284b szerint javult. Az egyik eltérés ugyanaz a hibaosztály egy másik cellafajtán (a vegyes „TSK és Károli” cellák az ISTENTISZT-lapon), a másik dokumentációs.

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 0. modell | OK | `.claude/agents/fuggetlen-ellenor.md:5` | A kért modell `fable`, a session Fable 5.2 (`claude-fable-5-2`). A diff adattábláiban nincs `modell` mező. Társszerző-sorok (`git log --format='%h %(trailers:key=Co-Authored-By,valueonly)' 27a5eb8e..d647856b`): 4× Claude Sonnet 5.5, 2× Claude Opus 5.5; a tényleges modell innen nem igazolható. |
| 3. CI | NEM ELLENŐRIZHETŐ | — | `gh run list --commit d647856bc456…` és `--branch claude/f284-a-csomag` → `[]`: a fejre nincs CI-futás. A `futtat.py`-t nem futtattam: generátorváltozásnál az E28 nem szűkíthető, a hívó nehéz futást tiltott. Az E1–E48, a teljes E28, az E46 (térkép) és az osztálykapu a záró kapura marad. |
| 2. ell. 1. tétel (csak igazolt forráshely; DT-F284b (1)) | OK | `eszkozok/lapgen/szamitas/kereszthiv.py:127-144` | A nem igazolt forráshely kiesik; ha egy sem igazolt, minden forráshely marad szavazat nélkül. A vege4 HAMART-lapon a 14 sor mind egy forráshelyet mond, a saját szavazatával. `python eszkozok/lekerdez.py tsk "1Móz 4:11"` → 5Móz 28:15, 28:20 = 3; 29:19, 29:21 = 2. `tsk "1Móz 4:12"` → 3Móz 26:20, 26:36 = 4; 5Móz 28:23, 28:24 = 3; 28:65, 28:66 = 2. `tsk "1Móz 6:12"` → 1Pét 3:19, 3:20 = 3; 2Pét 2:5 = 4. `tsk "1Móz 6:13"` → Zsid 11:7 = 2. A lap ugyanezt írja. |
| A lapon minden „TSK utalása innen” cella (HAMART) | OK | `~/.pardes/f284/vege4/lexikon/HAMART-001_TUDOMANYOS.md:2572-2718` | A 99 soros tábla minden TSK-celláját és közös jegyzetét összevetettem a `tsk` kimenetével (1Móz 3:17, 3:18, 4:11, 4:12, 6:5, 6:11, 6:12, 6:13): forráshely és szavazat mind egyezik. Két forráshelyes cella és „… utalás,” darabszám nem maradt (szűrt keresés a lapon: 0 találat). |
| A lapon minden „TSK utalása innen” cella (ISTENTISZT, TEREMT) | OK | `…/vege4/lexikon/ISTENTISZT-001_TUDOMANYOS.md:1182-1268` | Róm 10:12 → Fil 4:19 = 18, Jel 17:14 = 15, Róm 3:22 = 15; 1Krón 16:8 → Zsolt 105:15 = 22; Jóel 2:32 → Róm 10:11 = 19; Zak 13:9 és 2Tim 2:22 mind a 12 célsora megvan a `tsk` kimenetében. A TEREMT-lapon nincs TSK-cella. |
| Vegyes „TSK és Károli” cellák (ISTENTISZT) | ELTÉRÉS | `eszkozok/lapgen/megjelenites/md/kereszthiv.py:92-94`; `szamitas/kereszthiv.py:128` | A javítás csak a szavazatlistás TSK-fajtára fut; a `TSK_KAROLI` fajta ellenőrzés nélkül megy a lapra. A lapon 21 sor mondja: „A Treasury of Scripture Knowledge és a Károli-fordítás kereszthivatkozása innen: …”. `tsk` és `python eszkozok/lekerdez.py karoli` a hat forráshelyre: mindkettő csak 4 sorban igaz, 7 sorban egyik sem (részletek a táblázat alatt). |
| 2. ell. 2. tétel (negatív és nulla szavazat; DT-F284b (2)) | OK | `megjelenites/md/kereszthiv.py:78-81,99`; `adat/lapgen_sablonok.tsv:673` | A lapon: „(e) … az 1Móz 3:17 (olvasói szavazat: −1).” U+2212 jellel, és „Róm 14:2 … az 1Móz 3:18 (olvasói szavazat: 0).” `tsk "1Móz 3:17"` → Zsolt 90:7, 90:9, Mt 22:12 = −1; `tsk "1Móz 3:18"` → Róm 14:2 = 0. Teszt: `test_negativ_szavazat_tipografiai_minusszal_a_nulla_nulla`. |
| Az új jelölősor és `dontes` mezője | OK | `adat/lapgen_sablonok.tsv:673` | `s6.miert.szavazat.negativ`, sablon `−{n}`, paraméter `n:szam`, szakasz „6 Minősítés”. A `dontes`: „szerkesztői döntés (az integrátor, a felhasználó felhatalmazásával, 2026-12-09; DT-F284b (2) …)”; nem a szerkesztő „jóváhagyom” szavát viseli. A helyőrzőt a számkiosztás ebben a táblában is cseréli (`git log -S'DT-F' -- adat/lapgen_sablonok.tsv` → `4122cd05 szamkiosztas: DT-F280b → DT1120`). Az osztálykaput nem futtattam. | <!-- szamkiosztas-kihagy -->
| Hívók | OK | `szamitas/kereszthiv.py:214`, `szamitas/kizart.py:135`, `megjelenites/md/kizart.py:55` | Az `ajanlas_miert` két hívója `b`-vel és verssel hív; a 3. szakasz ugyanazt a `miert()` megjelenítőt használja. Az új sablonkulcs egyetlen hívója a `_szavazat`. A küszöbös utalások (`s6.utalas.tsk`, `s6.min.par.tsk`) legalább 15 szavazatúak, negatív oda nem jut. |
| Tesztek | OK | `eszkozok/lapgen/tesztek/teszt_kereszthiv.py:241-284` | Magam futtattam: `python eszkozok/lapgen/tesztek/teszt_kereszthiv.py` → `Ran 36 tests … OK`; `teszt_sablontabla.py` → `Ran 10 tests … OK`. A `teszt_futtat.py --diff` nem futott (nehéz futás tiltva). |
| `Miert` docstring | OK | `szamitas/kereszthiv.py:51-52` | A mai alakot írja (igazolt forráshelyek, egész szavazatok). |
| 2. ell. 3. tétel (döntések rögzítése) | OK | `dontesek/uj/f284-a-csomag.md:2`, `F284_A_CSOMAG_BRIEF.md:57-59` | A DT-F284b mind a négy elemmel a döntésfájlban áll, `scope=manual` provenienciával; a brief döntésnaplója három új sort kapott. |
| 2. ell. 4. tétel (leletek forrás-sorral) | OK | `naplok/F284_jelentes.md:61-62` | Mindkét lelet proveniencia-sort kapott. A 14 soros lista (6 + 4 + 3 + 1) a fenti `tsk` lekérdezésekkel egyezik. |
| A1 | ELTÉRÉS (enyhe) | `naplok/F284_jelentes.md:63` | Az új „Negatív és nulla szavazat” lelet lekérdezett adatot mond, proveniencia-sor és `manual` jelölés nélkül. Az értékek helyesek. |
| A2 | OK | — | `git diff --numstat 27a5eb8e..d647856b -- NYITOTT_FELADATOK.md FELADATOK.md nyitott DONTESEK.md` üres. A kiesett forráshelyek a DT-F284b szerint lelet a jelentésben, nem nyitott tétel. |
| A3–A5 | OK (nem érintett) | — | A diff számító- és megjelenítőkód, egy jelölősor, teszt és dokumentum; tematikus párhuzam, Remez/Sod réteg, nevesített tanító nincs benne. |
| A6 | NEM ELLENŐRIZHETŐ | — | Az E12–E15 a fejen nem futott. |
| G: helyszám ≥ 30 | NEM ELLENŐRIZHETŐ | `naplok/F284_meres.tsv:1` | A helyszám szkriptjét nem futtattam. Közvetve: a mérésfájlban csak a fejlécsor változott (1/1). A vege4 a `0ffbb800`-on készült; `git diff --stat 0ffbb800..d647856b` csak a briefet, a döntésfájlt, a jelentést, a mérés fejlécét és a sablontábla egy `dontes` mezőjét érinti. |
| G: a kiadott lap nem változik | OK | — | `git diff --numstat 27a5eb8e..d647856b -- lexikon nyilt_mag .github` üres. |
| ⛔ 3. (új lapmondat → kérdés) | OK | `adat/lapgen_sablonok.tsv:673` | Az egyetlen új lapszöveg a „−{n}”; az integrátor döntése (DT-F284b (2)) fedi. |
| Lista 1.: törölt sorok | OK | — | Adatsor nem törlődött. Egy teszt átnevezve és átírva, egy teszt bemenete cserélve (a régi bemenet az új szabály szerint szavazatot adna). |
| Lista 2.: kulcstartomány | OK | `eszkozok/lapgen/TERKEP.md:7,210,371,404` | 1143 → 1144 sablonkulcs, `s6` 54 → 55, `s6.miert` 16 → 17; egyezik a +1 sorral. |
| Lista 3.: a „nulla-diff” hatóköre | OK | — | A „vege3-mal helyre azonos” a helyszámra szól. A lapszöveg a vege3 → vege4 között a HAMART Minősítés-táblájában változott (14 cella, a mínuszjel, a jegyzetbetűk); a TEREMT- és az ISTENTISZT-lapon csak a `ts=` jelölők. |
| Lista 4.: táblák sorszáma | OK | — | A tartományban: `adat/lapgen_sablonok.tsv` +1; minden más `adat/` és `konkordancia/` tábla 0. Az ág egészén (`git diff --numstat f430c2bc..d647856b`): `lapgen_sablonok.tsv` 23/15 = +8, `sablon_osztalykapu_ismert.tsv` 1/6 = −5; küszöb alatt, a bontás a jelentés 160. sorában a számmal egyezik. |
| Lista 5.: ⛔ pontok | OK | — | L. a „⛔ 3.” sort. |

Az eltérések súlyossági sorrendben:

1. **A vegyes „TSK és Károli” cellák az ISTENTISZT-lapon nem igazoltak.** A forráshelyüket ez az ág adta nekik (F284.4), a DT-F284b (1) szerinti ellenőrzés rájuk nem fut. A 21 sor bontása a `tsk` és a `karoli` lekérdezés szerint:
   - **Mindkettő igazolja (4 sor):** 1Kor 6:11, Róm 2:10, Róm 2:11, Zsid 12:28.
   - **Csak a TSK (5 sor):** ApCsel 2:38, Mk 16:15, Mk 16:16, ApCsel 10:34, ApCsel 10:35.
   - **Csak a Károli (5 sor):** Gal 4:6 és Róm 2:6–2:9 az 1Pét 1:17-ből; a Gal 1:23-nál a TSK csak a Gal 1:13 és 1:24 sort adja.
   - **Egyik sem (7 sor):** 1Sám 13:13, 13:14, Zsolt 89:21, 89:22 az ApCsel 9:14-ből; Jón 1:5 az ApCsel 22:16-ból; 1Móz 3:15 a Róm 10:14-ből. A Károli-oldalon ezeknél „0 kapcsolódó igehely (megerősített)”, 1–2 nem megerősített sor kihagyva.
   
   Az adat forrásmezője csoportszintű „TSK/Károli-KH <hely>”. Az érintett kód a tartományon kívül esik, de a lapállítás ennek az ágnak a terméke. Hogy a DT-F284b ezekre is kiterjed-e, az integrátor döntése.
2. **A „Negatív és nulla szavazat” lelet proveniencia-sor nélkül áll** (`naplok/F284_jelentes.md:63`).

Megjegyzések, nem eltérések:

- **Róm 10:12 sora (ISTENTISZT):** az adat két forráshelyet ad szavazattal (Zak 13:9 = 18, ApCsel 2:21 = 29), a lap csak az elsőt írja, szavazat nélkül. A `tsk` mindkettőt igazolja. Az állítás igaz, de hiányos; a kiolvasás a tartomány előtti kód.
- **„A forráshelyen 46 / 7 TSK-találat”:** a szám az adatból jön, és a legalább 15 szavazatú utalásokat számolja (kézzel megszámolva egyezik); a `tsk` összesen 52, illetve 28 sort ad. A mondat a küszöböt nem mondja ki; régi sablonsor, a diff nem érinti.
- **`ajanlas_miert` docstringje** (`szamitas/kereszthiv.py:124-125`) még azt írja, „Ahol a pár a táblában nincs, szavazat nélküli a cella”; ez ma csak akkor igaz, ha egy forráshely sem igazolt.
- **Negatív szavazat tesztje:** kézzel épített modellen fut; valós adatú sorra (pl. Zsolt 90:7 az 1Móz 3:17-ből) nincs teszt. A vege4 lap helyesen adja.
- **A brief `kovetkezo` mezője** még a 2. ellenőrzésre hivatkozik; a jelentésben a 2. kör besorolásának nincs külön szakasza, a tételek a „Mit tartalmaz a PR” táblában és a leletekben állnak.
- **Saját eljárásom:** a megengedett körön túl `git diff --no-index … | grep` alakot használtam a diffen kívüli fájlokra (`adat/jeloltek.tsv`, `szamitas/kizart.py`, `megjelenites/md/kizart.py`, a próbalapok), és a próbalapokból a Minősítés tábláit olvastam ki. Mind csak olvasás. A `teszt_kereszthiv.py` futása 115 másodpercig tartott.

## A K29-kör (a javítókör-korlát fölött, DT-F284c)

*Az integrátor döntése (local_06616e3b, a felhasználó felhatalmazásával): „(A). A hamis forráshelyet ez az ág tette a lapra, ezért ez a PR nem mehet be vele.” Új független ellenőrzés nem indul; a bizonyíték a gépi kapu, a gyors próba és a helyszám. Tartomány: `05001651..1be5dd43` (F284.30–F284.31, egy commitban: a címke és a kapu ugyanabban a függvényben köt össze).*

`scope=a három lap minden „… kereszthivatkozása innen: X” cellája | forras=a gyors próba ~/.pardes/f284/vege5 (1be5dd43; a kapu a generálásban fut) és a végrehajtó cellalistája | ts=2026-12-09T16:05`

- A gépi kapu (`_forras_kapu`) a három lapon nem bukott; `teszt_kereszthiv.py` 42 OK (a `CimkeEsKapu`: a négy címkeág, a Károli-cella két esete, a kapu 3 átmenő és 4 bukó esete), `teszt_kizart.py` 31 OK; osztálykapu: új 0, elavult 0, jóváhagyás nélküli új sor 0; új sablonsor nincs.
- Az ISTENTISZT-en 28 cella változott (a TEREMT és a HAMART cellái nem): TSK-ra váltott 5 (ApCsel 2:38; Mk 16:15, 16:16; ApCsel 10:34, 10:35); Károli-ra váltott 6 (Gal 1:23 ← ApCsel 9:21; Gal 4:6, Róm 2:6–2:9 ← 1Pét 1:17); forráshely nélküli „TSK és Károli” 6 (1Sám 13:13, 13:14, Zsolt 89:21, 89:22, Jón 1:5, 1Móz 3:15); forráshely nélküli Károli-cella 11 (Róm 3:13, Jak 3:8, 2Sám 7:9, Zsolt 113:3, 114:2, 1Móz 25:21–26). A „mindkettő igazolja” 4 sor (1Kor 6:11, Róm 2:10, 2:11, Zsid 12:28) változatlan.
- A 3. ellenőrzés 2. tétele (a negatív szavazat lelet forrás-sora) ebben a körben javult.


## Zárás

- **Mi készült:** K25 (az ANTROP-001 bemenete 0 hibás), G4, G5, G8; két javítókör (1. ellenőrzés 7, 2. ellenőrzés 4 tétel) és a K29-kör; a G7 az F285-be (DT-F284a; a címkék: F241-K28 (A)).
- **Mérce:** 172 → 140 élő hely, 32 igazoltan eltűnt (≥ 30, D13); a régi detektorok 3/65/7, változatlan; a kiadott `lexikon/` nem változott.
- **Ellenőrzés:** 3 független ellenőrzés (ELTÉRÉS 7 → 4 → 2); a korlát fölötti K29-kör bizonyítéka a gépi kapu és a gyors próba; a `/code-review high` a 2. ellenőrzés előtt (sorrend-eltérés, l. „Code-review”).
- **Döntések:** DT-F284a, DT-F284b, DT-F284c (`dontesek/uj/f284-a-csomag.md`).
- **Nyitott:** a G7 és a 3.2 `.csak_strong` mondatmintája (F285 mintaíve); a HF83 (F283); a kiesett, nem igazolt forráshelyek a jelölt-adatban (lelet, F286).
- **Teljes kapu:** az első futás (b1f6776e) 3 lépésen bukott: a helyőrző-átíró az ellenőr idézett „DT-F280b → DT1120” szövegét írta volna át (a sor `szamkiosztas-kihagy` jelölést kapott, a szöveg változatlan); a `teszt_lxx.py` UTF-8 wrappere (K2); a lapgen-tesztsor GK-01, GK-05, GK-08a szabálya (javítva: F284.33). A második futás a végső fejen; a kimenete a PR leírásában. **Merge:** az integrátoré (DT1127 nem teljesül).

## Munkaidő (D4, a tervező gazda 5)

| nap | idő | tartalom |
|---|---|---|
| 2026-12-09 | 13:33–16:10 | indulás, átadó, alap; a kód (Sonnet) 13:36–14:20; mérés, K28; 1. ellenőrzés és javítókör (14:40–15:30); 2. ellenőrzés és kör (15:30–15:55); 3. ellenőrzés, K29-kör (15:55–16:07) |
