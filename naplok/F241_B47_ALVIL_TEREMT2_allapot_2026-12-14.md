Mérce: a két küszöbös lap (ALVIL-001, TEREMT-002) generálhatósága a gyors próbán · Állapot: WIP, kiadás utánra (a szerkesztő, 2026-12-14: „ha azt mutatja generálható elfogadjuk, ha nem elrakjuk kiadás utánra”) · Következő: a két új bukás (lent, 3.) · Akadály: mindkettő kézi szöveget kér (próza, ill. olvasói mondat)

# F241 B47-ALVIL-TEREMT2: állapot (2026-12-14)

**Mért lelet:** a B47-bukás a két lapon megszűnt (`eszkozok/b47_szamlalo.py`: 2 → 0 a küszöbös lapokon), de a gyors próbán egyik lap sem generálható: az ALVIL-001-et az ismétlés kapuja (a kritérium 28 részlete a Kivonatban is áll), a TEREMT-002-t a B76 (az 1Sám 12:21 indoklásának nincs olvasói alakja) állítja meg.

Alap: a szerkesztő, 2026-12-14, a kérdésre „Az ALVIL-001 és a TEREMT-002 generálhatósága mehet a kiadás utánra?”: „Nem, most kell”; később „token takarékosan oldjuk meg”, „csak gyorsteszt”, és „ha azt mutatja generálható elfogadjuk, ha nem elrakjuk kiadás utánra”. Ág: `claude/f241-b47-alvil-teremt2` (PR nincs). Gazda: Opus 5.5, kódoló: Sonnet 5.5. Független ellenőrzés nem volt (PR nélkül nem kért). A teljes kapu nem futott, a szerkesztő szavára.

## 1. A gyökérok és a javítás (commit `12084c56a`)

| Lap | Mai B47-üzenet (origin/main) | Ok a láncban | Javítás helye |
|---|---|---|---|
| ALVIL-001 | „a kézi forrássor `forras=` értéke nem fájl és nem ismert beolvasási mód: 'LXX_OS/*.tsv'” | forrás `motivumok/ALVIL-001.md` 51. sor (`miert_fontos` rés): `forras=TAHOT_kivonat.tsv+LXX_OS/*.tsv`; a rövid LXX-alakot a generátor csak fájlnévre fogadta el, a globot nem, pedig előtaggal betűre a jegyzék B35-mintája | generátor: `lapgen/bemenet/motivum.py` `_forrassor_bemenetei` (az LXX-előtag az osztályozás előtt, a jegyzékkulccsal betűre egyező glob fájl) |
| TEREMT-002 | „Kivonatában kézi forrássor vagy belső jelölő áll” | forrás `motivumok/TEREMT-002.md` 19. sor: egysoros `【NAPLO …】` a Kivonat résében; a `kezi_res` helyesen belsőnek jelöli, a `szamit_kivonat` a belső sort is elutasította | generátor: `lapgen/szamitas/eleje.py` `szamit_kivonat` (a belső sor kimarad, dupla/szélső üres sor nélkül; a kézi forrássor továbbra is hiba) |

A forrás (`motivumok/*.md`) nem változott. Tesztek: `teszt_resek` + `teszt_eleje` 28 OK, `teszt_b47_szamlalo` 2 OK, `lapgen_terkep.py --ellenoriz` naprakész; a teljes lapgen-tesztsor nem futott.

0 romlás a négy másik lapon (bemeneti szinten mérve, helyben): a Kivonat régi és új számítása HAMART-001, ISTENTISZT-001, TEREMT-001, ANTROP-001 (és ALVIL-001) esetén azonos; a forrássor-feldolgozás csak bővül (eddig elfogadott érték ugyanarra a bemenetre képződik). A gyors próbán a négy lap találatszáma: ANTROP 4 (JELZÉS), HAMART 4, ISTENTISZT 4, TEREMT 2; ezek a main-en is állnak (előtte-futás a takarékos menet miatt nem volt).

Proveniencia: scope=HAMART-001, ISTENTISZT-001, TEREMT-001, ANTROP-001, ALVIL-001, TEREMT-002 | forras=VPS gyors próba a gépsoron (`lapgen_gyors_proba.py --id …`, ág `12084c56a`, `~/.pardes/b47_utana`, napló `~/.pardes/b47_utana.log`); `eszkozok/b47_szamlalo.py` (előtte origin/main `5b2dd9bab`: 2, ill. `--mind` 5; utána 0, ill. 3) | ts=2026-12-14

## 2. A hibaok-sor (a PR-hoz, ha lesz)

`B47-KEZI-RES` · generator · `python eszkozok/b47_szamlalo.py` · előtte 2 · utána 0 · kesz. Még nincs az `adat/hibaokok.tsv`-ben (WIP, PR nélkül).

## 3. Az új bukások (a B47 mögött, eddig rejtve)

1. **ALVIL-001, ismétlés kapuja:** „a kritérium 28 részlete többször áll a lapon (sorok: 7, 21); az első: »ahol a károli sírt koporsót poklot vagy mélységet ír de az eredetiben«. A kritérium egyetlen teljes helye a lap eleje; máshol hivatkozás álljon”. A 21. sor a Kivonat kézi prózája: a javítás vagy a kézi próza (a forrás Kivonata) vagy a kapu szabálya, mindkettő tartalmi kérdés (a kézi próza nem változhat kérdés nélkül).
2. **TEREMT-002, B76:** „1Sám 12:21: a lapra kerülő indoklásnak nincs olvasói alakja (hash 0a25f0ac1496), és olvasói hibát hordoz (Strong-szám a szó helyén: H8414; … H0922): az olvasói-indoklás táblába (B76) kell a kézzel írt olvasói mondat (F283)”. Új lapmondat: előbb minta az indítónak (D7).

A HODIT-001, KIRALY-001, MENNY-001 B47-je más ok: a forrásjegyzék a Kivonat forrásául `tematikus_lezart/…`-t ad, nem a motívum kézi forrását (`b47_szamlalo.py --mind`: 3).
