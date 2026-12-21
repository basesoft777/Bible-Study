# F241-KI16.6–KI16.9 — a javító gazda átadója (2026-12-21)

*A javító gazda (claude-opus-5-5, effort high) írta a kontextus-küszöbnél (300 ezer), lépéshatáron (`MUNKAMENET.md` „Lépéshatári átadás”). A három ág előkészítése és előmérése kész; a beolvasztás a KI16.5-re vár. Az utódot a kapitány indítja (local_52894e18-47bd-43ed-9f5a-25ce7c7c445b). Az előd átadója: `naplok/F241_KI16_gazda_atado_2026-12-21.md`. A brief: a kapitány jegyzetmappájában `KI16_javito_gazda_brief.md`.* <!-- atado-tortenet -->

**Közös jegyzetmappa** (a kapitányé): `C:\Users\bases\AppData\Local\Claude-Data\claude_pzs8sxrjxfjjc\side-session-notes\local_b7ad8861-0a6b-4f4c-8d8e-29517285a46a\`. Az itt hivatkozott tartalmi jegyzetek: `KI16_elomeres.md` (előmérési táblák), `KI16_9_KU6_jeloltek.md` (KU6-lista), `KI16_6_D7_mintak.md`, `KI16_7_dontesi_mintak.md`, `KI16_7_dontes_vegrehajtas.md`, `KI16_7_kindok_fuggesek.md`, `KI16_8_proza_D7_minta.md` (az utóbbi a repóban is: `naplok/F241_KI16_8_proza_D7_minta.md`). A KI16.9 jelentése előtt a KU6-listát és az előmérési táblákat a `naplok/`-ba kell vinni (`jegyzet_leltar.py --kapu`).

## Ágak és PR-ok (mind draft, munkafa a `D:\Claude\Bible-Study\` alatt)

| task | PR | ág fej | commitolva | nincs commitolva |
|---|---|---|---|---|
| KI16.6 generátor | #1357 | d82c9d5cd | mind a 7 ok; döntésfájl a PR-ban, három sor: a három lapmondat; NEV-DOMAIN (NEV-DOMAIN, a névtábla írását a kapitány engedte); egytagú tőcsalád (egytagú tőcsalád, a ritka sor ki) | – |
| KI16.7 adat | #1355 | 531aa9033 | mind a 6 ok (8 commit); döntésfájl a PR-ban, négy sor (a–d); L11-kivétellista `naplok/F241_KI16_7_L11_kivetelek.tsv` (11 sor) | – |
| KI16.8 próza | #1349 | 798da286e | a két mondat; döntésfájl a PR-ban, egy sor | – |

Nyitott alágens-munka: nincs (mindkét `vegrehajto-opus` alágens befejezte).

## Előmérés (a KI16.5 előtt; a szerkesztő, 2026-12-21: „Csak az előmérést”)

Előtte: a KI14-lap (743417bc8; a VPS-en `~/.pardes/ki14/lap`). Utána: az ág előnézete a VPS-en (`gepsor.py futtat --kizarolagos`, `lapgen_gyors_proba.py`, `~/.pardes/ki16_<n>/lap`; szkriptek: `~/ki166_elo.sh`, `~/ki167_elo.sh`, `~/ki168_elo.sh`). A számláló a mérő fejéről futott, az ágba nem került (E56 6.).

**KI16.6** (számláló: `origin/claude/f241-ki16-1-generator` dca7bd606; ág b646ea343, azóta csak helyőrző-csere és a ritka-sor kivétele, a lap nem változik):

| ok | HAMART | ISTENTISZT | TEREMT | ANTROP |
|---|---|---|---|---|
| KI-ATLAG | 1 → 0 | 1 → 0 | 0 → 0 | 1 → 0 |
| EREDET-SZURO | 1 → 0 | 0 → 0 | 0 → 0 | 0 → 0 |
| F-TART | 2 → 0 | 4 → 0 | 0 → 0 | 0 → 0 |
| OSHL-BDB | 1 → 0 | 0 → 0 | 0 → 0 | 0 → 0 |
| LXX-TOCSALAD | 2 → 0 | 0 → 0 | 0 → 0 | 0 → 0 |
| LXX-TOKEN | 0 → 0 | 1 → 0 | 0 → 0 | 0 → 0 |
| NEV-DOMAIN | 1 → 0 | 1 → 0 | 1 → 0 | 1 → 0 |

Az ANTROP 157/158 (a mérő KI16.1-e találta) a KI-ATLAG oka volt: a lapon most 158, nem KU6-maradék.

**KI16.7** (számláló: `origin/claude/f241-ki16-2-adat` 9e2f4e558; ág 531aa9033):

| ok | HAMART | ISTENTISZT | TEREMT | ANTROP |
|---|---|---|---|---|
| K-INDOK | 3 → 0 | 1 → 0 | 0 → 0 | 0 → 0 |
| THAYER-OCR | 2 → 0 | 0 → 0 | 0 → 0 | 0 → 0 |
| L11-SORREND | 19 → 7 | 9 → 2 | 4 → 4 | 1 → 1 |
| L12-BETUCSERE | 3 → 0 | 8 → 2 | 0 → 0 | 0 → 0 |
| BDB-VERSHIV | 1 → 0 | 1 → 0 | 0 → 0 | 0 → 0 |
| USZ-ONOMA | 0 → 0 | 3 → 1 | 0 → 0 | 0 → 0 |

**KI16.8** (számláló: main `eszkozok/ki16_szamlalo/proza.py`, #1353; ág 11d2c639c): PROZA-TENY HAMART 1 → 0, ISTENTISZT 1 → 0 (a TEREMT és az ANTROP nem érintett, 0).

A gyors próba hibafajta-találatai (HAMART 4, ISTENTISZT 3, TEREMT 2; SZAMKEZDET, SZAM_EGYEZTETES) mindhárom ágon a KI14-futás fajtái, egyik sem esik a változtatott helyre.

## Ami a KI16.7-ben a két lapon még nem 0 (az utód első munkája)

- **L11, HAMART 7, ISTENTISZT 2:** mind a 9 a kivétellistán áll (`naplok/F241_KI16_7_L11_kivetelek.tsv`: gerésszel rövidített futam vagy nem bibliai idézet). A beolvasztáskor (a KI16.4 után) az `adat/lap_hibaszam_kivetelek.tsv`-be kerülnek, a #1355 döntésfájlja L11-sorának hivatkozásával (a kapitány döntése, 2026-12-21: „Ami nem dönthető el … kivétel lesz indokkal”). Ellenőrizni: a lista 11 sorából 2 (HAMART 1561 „בח ׳דבק”, 1800 „׳וְשׁ אַרְצָה”) a mérő mai számlálóján már nem találat.
- **L12, ISTENTISZT 2, új hely, nem a KI15 leletei:** 753 „בְּאָוְבֵי” (ו/ז?) és 831 „שְׁמוֺ׳(א עְבָאוֺת)” (ע a צ helyén). A kapitány 10 kézi sort hagyott jóvá; a két további sor új döntés: a kapitánynak kérdés, a TAHOT-tanúval.
- **ÚSZ-ONOMA, ISTENTISZT 1:** a 1041. sor „**név** (16)”. A szerkesztő 1.2 A döntése a hatókörmondatot szűkítette, a sort nem; a mérő számlálója a sort számolja. Kérdés a kapitánynak: a számláló mércéje igazodjon-e a jóváhagyott A változathoz (kivétel a #1355 döntésfájljának L11-sorával), vagy a sor is változzon (a B, új D7).

## Várt bukások

- **E49 a #1355-ön:** 11 „ismeretlen ok_id” (`L12-BETUCSERE`): az okot a KI16.5 hozza az `adat/hibaokok.tsv`-be (a gazda technikai döntése, 2026-12-21).
- **`teszt_nyilt_mag` `nincs_feloldatlan_dt`:** a táblákban álló helyőrző miatt bukik, a számkiosztásig.
- **`teszt_kesz_lap_hamart` „Hogyan idézd”:** a commitolt lap a régi nevet tartja, az újragenerálásig (KI18.1).
- **Main-en is bukó tesztek:** `teszt_kartya` `BdbJelekFeloldasa` 1; `teszt_nyilt_mag` 3.
- **`push_elott`:** a helyi gépen megáll (lapgen-tesztsor), a VPS-en kell futtatni, ágonként.

## A beolvasztás menete (az utódé)

1. A KI16.5 (#1360) és a KI16.4 bent: a három ág újraalapozása a main-re (rebase vagy merge, a mérési táblák ütközése miatt sorban: 16.6 → 16.7 → 16.8).
2. Ágonként lapmérés a VPS-en a main mérőjével (`lap_hibaszam.py --kapu`), az ok `adat/hibaokok.tsv`-sora (előtte/utána, számláló, proveniencia) a PR utolsó commitjában (D20, D22, E49); zöld E56.
3. Egy független Opus-kör PR-onként (`fuggetlen-ellenor`), adat-PR-nál mellette Sonnet-minta; újraellenőrzés nincs (D46 4., a kapitány helyesbítése, 2026-12-21). Az ELTÉRÉS javítását teszt vagy számláló igazolja.
4. Draft levétele után `gh run rerun` (a draft ágon a fő CI kimarad), `push_elott` a VPS-en, KÉSZ a kapitánynak; a merge és a `kesz` a kapitányé.
5. KI16.9: `naplok/F241_KI16_jelentes.md` a 14 ok előtte/utána számával laponként, a KU6-lista név szerint; zöld `--ki18-kapu`.

## KU6-ra menő (eddig, név szerint)

TEREMT/ANTROP L11-sorai (5); K-INDOK I6: a 9 egyszerkezetes vers kiválása; L12 általános betűcsere-típusok (~790 jelölt), mérési feladatként; LXX-TOCSALAD: a ritka sáv tőcsalád-mondata; BDB H7121 „65:11” → Ézs 65:15 (a két lapon való megjelenése nem igazolt). A KI16.7 alágens két kérdése (H22 „אִישׁ רע” pontozatlan רע; ISTENTISZT 831 „[לְשַׁכֵּן] לָשׂוּם” a zárójel túloldalán) még nem ment a kapitányhoz.

## Saját tanulságok

1. A `forras=` mezőben fájlnak kell állnia (a B47-kapu megállította a generálást); a `split('\t')` magában nem bemenet.
2. A helyőrző betű utáni számot nem kaphat (`szamkiosztas.py` mintája: a `DT-F` után szám, majd csak betűk); a KI16.8 helyőrzője ezért csupa betűs utótagot kapott. Átadóban más nyitott PR helyőrzőjét név szerint ne idézd (CI-hiba, 2026-12-21).
3. `git commit -am x -F …` hibát ad, és a hiba után a VPS a régi fejet mérte: commit után mindig `git log -1` a mérés előtt.
4. A lapmondatot hordozó megjegyzés-oszlopok (az `elutasitasi_okok.tsv` `megjegyzes`-e, a nyílt kódkönyv) a D7-mintából kimaradtak; a mintának a lap minden érintett helyét fel kell sorolnia.
