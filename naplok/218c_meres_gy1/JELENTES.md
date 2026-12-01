# 218c 1. gyökér — TEREMT-001 mérés (D28), 2026-11-30

*Író: `claude-opus-5-5` (kért: Opus), a 218c generátor-gazda utódja. Mérő: a `KULSO_ATNEZES/meres.py` másolata (a kimenet a scratchpadbe megy, `--alap` nem futott), a 83 ellenőrzött mintával.*

**Lelet: a 83 ellenőrzött tételből a #899-cel 58 maradt meg és 25 szűnt meg; a #899 nélküli kontrollon 81 maradt meg és 2 szűnt meg; az alaplapon 82 maradt meg és 1 szűnt meg (O15, a mintája az alapon is [1, 0]). A #899 hatása: 23 tétel szűnt meg, és nincs olyan tétel, amely a kontrollon megszűnt, a #899-cel pedig visszatért.**

## Építések (helyben, egyik sincs commitolva)
| lap | kód | eredmény |
|---|---|---|
| alap | `F239_U5_elonezet/lexikon/TEREMT-001_TUDOMANYOS.md` (D27) | 82 megmaradt / 1 megszűnt |
| kontroll | main (fa8fb23c) + #820 (ce14e1ef) + a 3 kerülő | 81 / 2 (O79, O15) |
| 1. gyökér | #899 (a7764f61; D27–D29) + main + #820 + a 3 kerülő | **58 / 25** |

Mindkét új lap: `general.py --cel lexikon2 --id TEREMT-001 --kimenet <scratch>`, a gép sorában.

## A három helyi kerülő (jelölve, csak a mérőépítésben; a szkriptek mellékelve)
- **B46** (`kerulo_b46.py`): az Ez 31:15 kapcsolat `indoklas`-ából a „ Döntés: DT-F239a (a felhasználó, 2026-11-23).” mondat kivéve (1 sor). → a #820 tétele.
- **B19** (`kerulo_b19.py`): H8415, Zsolt 135:6 (BDB sorszam 21 „-/1” és 35 „-/2, ketes:jp_tanu_elter”) — csak ezen a helyen nem áll meg a generátor, a BDB-példa nem kerül a tokenre; minden más többútvonalas hely továbbra is megáll. → a #820 tétele.
- **kizart.py arány-ág** (`kerulo_kizart.py`, `kerulo_kizart2.py`): a ValueError helyett helyőrző sablonsor (`k3.kov.szorzo`) és fokozatonként egy szorzó-sor (itt csak a „több mint kétszer annyi”); a TEREMT-001-en 100 vizsgált vers / 43 hely.

## Tételenként
`meres_218c_gy1_tetelenkent.tsv` (tétel, típus, alaplap, új lap, darabszám az alapon / az új lapon, minta). Megszűnt a #899-cel (25): O38 O46 O47 O50 O54 O55 O60 O61 O67 O69 O71 O72 O73 O79 O89 O92 O102 O111 O112 O114 O118 O6 O15 O19 O24. Típus szerint: szöveg 13 megszűnt / 41 megmaradt; szerkezet 12 / 17.
**Korlát:** a „megszűnt” azt jelenti, hogy a minta nem talál. Átfogalmazott, de megmaradt hibát a mérő nem lát (több tétel feltétele kézi ellenőrzést kér, ha a minta eltűnik). A hibaszámot az integrátor számolja újra.

## 0. kapu (olvasói kapu), mindhárom lapon ugyanazzal a kapukóddal (main + #820 + #899 + 5d9573d2)
| kategória (BUKÁS/FIGY) | alap | kontroll | #899-cel |
|---|---|---|---|
| összesen | 5/21 | 6/25 | 6/21 |
| ANGOL_SOR | 0/7 | 0/10 | 0/10 |
| ATIRAS_VALT | 0/0 | 0/0 | **0/1** |
| HIANYJEL | 0/1 | 0/2 | 0/0 |
| KIVONAT_SZAM | 0/7 | 0/7 | 0/7 |
| LISTA_NEVELO | 1/0 | **3/0** | **3/0** |
| MINTA | 1/0 | 1/0 | 1/0 |
| MI_HANG | 1/0 | 1/0 | 1/0 |
| MOTIVUM_ID | 0/2 | 0/2 | 0/2 |
| MUNKASZO | 1/0 | 0/0 | 0/0 |
| ONREF | 0/2 | 0/2 | 0/0 |
| SZINT_ALATT | 0/2 | 0/2 | 0/1 |
| ZAROJEL | 1/0 | 1/0 | 1/0 |

- **KOLOFON — a #899 okozta, javítva a #899-ben (5d9573d2):** a v2 a „Próza modellje” sort „A szöveg készítéséhez használt modell”-re írta, a kapu a régi nevet kereste → hamis BUKÁS. A kapu most mindkét nevet elfogadja, teszttel. A javítás előtt a #899-es lapon 7 BUKÁS volt.
- **LISTA_NEVELO +2 (BUKÁS) a régi laphoz képest — nem a #899 okozta** (a kontrollon is ott van): az 1. táblában a „Jelentés (a szó)” cella névelővel kezdődik („az ősóceán, mélység a héber kozmogóniában · 3”; 185., 203., 210. sor). A régi lapon ugyanez a szöveg csak számozott listában állt. Visszaesés a régi laphoz képest: a TEREMT-001 megállítója. Valószínűleg a 3. gyökér (nyers bemenet) vagy az új generátor táblacellája; ez az integrátor besorolása.
- **ATIRAS_VALT +1 FIGY (a #899-cel jelent meg):** az 5Móz 8:7 sorában „abüsszón”, a lapon máshol „abüsszon”.
- **ANGOL_SOR +3 FIGY:** az új generátortól jön, nem a #899-től.

## Javaslat: a `kizart.py` arány-ága (generátorhiány; az elvárt szöveg a szerkesztőé)
Ma: ha a vizsgált/hely arány kerekítve legfeljebb 10, a generátor ValueError-ral megáll (a régi `olvasoi_kovetkeztetes.kizart_uj` ilyenkor szorzószót mondott). **A régi TEREMT-001 alaplapon itt nincs arány-mondat**; a Következtetés csak ennyi: „a határt leginkább ez az ok húzza meg: …”.
- **(A) javaslat:** új sablonsor `k3.kov.szorzo` = „{szorzo} vers került vizsgálat alá, mint ahány hely a motívumhoz tartozik ({v}, illetve {n})”. A `{szorzo}` fokozatonként egy-egy sablonsor a régi `_szorzo` szerint: „kevesebb”, „körülbelül annyi”, „másfélszer annyi”, „N-szer annyi”, „majdnem N-szer annyi”, „több mint N-szer annyi”, N = kétszer … tízszer. A TEREMT-001-en: „Több mint kétszer annyi vers került vizsgálat alá, mint ahány hely a motívumhoz tartozik (100, illetve 43)”.
- **(B) változat:** 10-szeres arány alatt nincs arány-mondat, a régi TEREMT-lap szerint. Ehhez nem kell új szöveg, csak a ValueError helyett kihagyás.
