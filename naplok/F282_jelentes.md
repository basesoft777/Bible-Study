# F282 — a lapon látható hibahelyek gépi száma (az új mérce): jelentés

**A szerkesztő szava:** „túl keveset javult” / „tarthatatlan hogy órákig tartó folyamatok során csak néhány hiba tűnik el, valahol rossz a módszer” / „A javaslat szerint megyünk tovább. Te készítesz el minden feladat briefet. És inditod el őket. Párhozamosan ha lehetséges.” — a mért eredmény: a lapon látható élő hibahelyek száma ma gépileg mérhető. A Z19-kori 273-ból a main-en 183 él, a G2 ágán 172; a G1+G9 17 helyet tüntetett el, a G2 11-et. A korábbi mérce, a hibafajta-találat, ebből szinte semmit nem mutatott: a G2-nél 0-t. A táblázat a TEREMT / HAMART / ISTENTISZT bontást adja:

| lap | élő (main, a G2 előtt) | élő (a G2 ága) | G1+G9 helyhozam | G2 helyhozam | a gazda blokkszáma (G1+G9 · G2) |
|---|---|---|---|---|---|
| TEREMT | 26 | 22 | 5 | 4 | 9 · 5 |
| HAMART | 134 | 129 | 6 | 5 | 24 · 11 |
| ISTENTISZT | 23 | 21 | 6 | 2 | 12 · 6 |
| összesen | 183 | 172 | 17 | 11 | 45 · 22 |

- A Z19-kori lapon 49/177/47 hely élt; a G2 ágáig 83 + 11 = 94 hely tűnt el.
- Az `adat/lapgen_helyszam.tsv` alapvonala a main (a G2 merge-e után, 10ae4621) és az F282 friss lapja (`lapgen_helyszam.py --general --ir`, 2026-12-09): élő 22/129/21, javítva 26/47/24, nem igazolt 1/1/2.
- A blokkszám és a helyhozam azért tér el, mert egy blokk több változást is tartalmaz, és sok blokk nem a helylista helye.

`scope=naplok/F267_olvasoi_talalatok.tsv (294 hely, ebből 21 külső) × öt gyors-próba kimenet (~/.pardes/f267_gyors, ~/.pardes/f280/alap, uj, g2_alap, g2) | forras=eszkozok/lapgen_helyszam.py (d119656a) | ts=2026-12-09` (a helyenkénti döntés: `naplok/F282_meres.tsv`)

*A 241 generátor-gazda 4 (claude-opus-5-5, VPS) tervezte és ellenőrizte; a kódot a `vegrehajto-sonnet` írta (D9 (4)). Brief: `F282_HELYSZAM_MERCE_BRIEF.md`.*

## Mit tartalmaz a PR

- **`eszkozok/lapgen_helyszam.py`.** Helyenként eldönti: él / javítva / eltűnt, nem igazolt.
  - **Él:** a hely idézete a mai lapon ugyanannak a sablonkulcsnak vagy prózamezőnek a soraiban áll, a nyomfájl szerint. A normalizálás után kiesik a jelölés és a jegyzet- és lábjegyzetjel.
  - **Javítva:** az idézet eltűnt, és a mért lap nyoma igazolja. Vagy a kulcs mondata megváltozott, vagy a kulcs nem áll a lapon.
  - **Gyűjtősor** (`ISMETLODO`): akkor él, ha a minta a lapon legalább kétszer áll.
  - **Kimenet:** `adat/lapgen_helyszam.tsv` (SEMA 2.87), lap × forrásosztály (sablon / indoklás-mező / próza / adat / ismeretlen) × súlyosság.
  - **`--kapu`:** az élő szám laponként nem nőhet. Kivétel a számhoz kötött `jóváhagyta: DT… (… N)` sor, amelyet az `--ir` töröl, ha a szám N alá esik. A „nem igazolt” növekedése csak JELZÉS.
  - **`--pr-torzs`:** a PR-törzs első sora pontosan `Mérce: hibahely T/H/I <T>/<H>/<I>`.
- **`eszkozok/lapgen_gyors_proba.py`.**
  - A két zajos detektor (`ISMETLES`, `ALLITAS_SZAM`) kikerült az összegből és a bukásból, de külön sorban megmarad.
  - A `SZAMKEZDET` az összegben marad: a mai 3 találata valódi, mert az F241-K1 (3) kivétele a `SZAM_EGYEZTETES`-re szól.
  - A végén `HELYSZÁM` sor.
  - A kilépési kódot semmi nem használja.
- **`eszkozok/push_elott.py`.**
  - A helyszám-kapu a teljes kapuban csak a lapot érintő diffnél fut, ugyanazzal a feltétellel, mint a lapgen-tesztsor. Ilyenkor munkafánként saját könyvtárba (`~/.pardes/helyszam/<munkafa>_<hash>`) generálja a három lapot, és azt méri; a közös, régi gyors-próba kimenetet nem.
  - A `--gyors` módban KIHAGYVA.
  - A `teszt_lapgen_helyszam.py` a tesztlistán (55 ellenőrzés).
- **A forrásosztály szabálya:**

  | kulcs | osztály |
  |---|---|
  | `idezet:B<nn>` | adat |
  | `proza:indoklas*` (a `jeloltek.tsv` indoklása, B04) és `proza:olvasoi_indoklas` (B76) | indoklás-mező |
  | egyéb `proza:` | próza |
  | a sablontábla kulcsa | sablon |
  | `-` | ismeretlen |

  A HAMART 134 élő helyéből 82 az indoklás-mezőé (F283).

## A független ellenőrzés

`ELTÉRÉS: 10 tétel`, mind javítva (F282.5–F282.8):

| tétel | súlyosság | mi volt a hiba | javítás |
|---|---|---|---|
| E1 | magas | a teljes kapu minden PR-on, a közös, régi lapon mért | csak lapot érintő diffnél, saját friss lapon |
| E2 | magas | a lábjegyzetjel eltolódása (`(o)`→`(p)`) hamisan eltüntette a helyet | a jelek maszkolva |
| E3 | magas | a két `ISMETLODO` gyűjtősor kimaradt | feltétel a mintára |
| E4 | közepes | a jóváhagyás nem volt számhoz kötve | számhoz kötve |
| E5 | közepes | az „él” laptávú volt | helytávú, kulcsonként |
| E6 | közepes | a G2 11 helye a main sablontáblájához mérve „nem igazolt” lett | a mért lap nyoma igazol; mind a 11 javított |
| E7 | alacsony | a `SZAMKEZDET` egészében kiesett | visszakerült |
| E8 | alacsony | a docstring forrásmegjelölése | B04/B76 pontosítva |
| E9 | alacsony | nem volt SEMA-bejegyzés | felvéve |
| E10 | alacsony | a `HELYSZÁM` sor hibája megszakíthatta a próbát | kivételkezelés |

Saját szabály a Z19-önellenőrzésből: az azonos sor azonos idézete egy helynek számít (HAMART 1323). A Z19-kori lapon mind a 273 nem külső hely él.

## Kérdés az integrátornak (F241-K27, `var`)

**F241-K27 (2026-12-09, a gazda 4):** A brief ⛔ 5. pontja szerint négy hely gépileg nem dönthető el. A G2 ágán „eltűnt, nem igazolt”:
- TEREMT 212 (`idezet:B09`): a bemenet változása nem igazolható;
- HAMART 724 (`proza:indoklas_kh`): az 5 helyes csoportból a kulcs soraiban az idézet 1× áll, a 4-re nincs igazolás;
- ISTENTISZT 124 (kulcs nélküli hely);
- ISTENTISZT 1565 (`proza:valtozas`): a mező szövege változatlan, az idézet mégis eltűnt.

A szám ezeket nem élőnek veszi. Az ajánlásom: a záró friss olvasás (F286) döntse el, élnek-e; addig a „nem igazolt” oszlop mutatja őket. Jó így?

## A CI-bekötés (az integrátor, a merge előtt, a F282 ágára)

- **A `push_elott.py --ci-egyezes` ma 2 HIBA-t ad:**
  - `a push_elott.py lépéslistáján van, a workflow-ban nincs: eszkozok/teszt_lapgen_helyszam.py`
  - `a workflow-ban a hívás szövege eltér: python eszkozok/teszt_lapgen_helyszam.py`

  Emiatt bukik a `teszt_push_elott.py` 5 workflow-egyezési tesztje is.
- **A sor:** `.github/workflows/ellenorzes.yml`, a `feladatkovetes` job végére, az `F280 gyoker teszt` lépés után:

  ```
        - name: F282 helyszam teszt
          run: python eszkozok/teszt_lapgen_helyszam.py
  ```

  Kilépési kód: 0 rendben, 1 bukott ellenőrzés.
- **Ami nem kerül a CI-be:** a `lapgen_helyszam.py --kapu` és a `--pr-torzs`. Lapot igényelnek, a CI-ben nincs friss lap, ezért helyiek maradnak; a kapu a `push_elott.py` teljes futásában fut.
- **Ha a CI-ben is kell a `--pr-torzs`:** a hívás `python eszkozok/lapgen_helyszam.py --lapok <DIR> --pr-torzs <fájl>`, kilépés 0 egyezik, 1 eltér, 2 hívási hiba. A lap honnan vételéről a te döntésed.

## Munkaidő (D4)

2026-12-09 kb. 10:00–11:00, a független ellenőrzéssel és a javítókörrel; kb. 1,0 munkaóra a teljes kapu nélkül.
