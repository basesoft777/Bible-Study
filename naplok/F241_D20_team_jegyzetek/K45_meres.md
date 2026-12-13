# F241-K45 — a „csak szabállyal” lépés mérése (2026-12-12)

*Proveniencia: scope=vers–jelentéspont szabályréteg, előtte/utána | forras=`python eszkozok/vers_szabaly_pont.py --meres` (a `plusz_meres2.py` mércéje, a munkafán: TAHOT/TAGNT, bdb/thayer_szakaszok, bdb/thayer_vers_jelentes, adat/vers_szabaly_pont.tsv, adat/vers_nyelvtani_lista.tsv) | ts=2026-12-12 | worktree f241-d20-thayer-bdb-9b0c2c @ c1ce411e7 + munkafa | modell=claude-opus-5-5. Fizetős API nem futott, lapgen nem futott.*

## 1. Lefedés (nevező: szócikkes szó; H n=287 485)

| Lépés | Héber | Görög |
|---|---|---|
| előtte (idézett + triviális) | 49,8% | 47,5% |
| a mérő lista (16 H, pānîm egészen; 28 G) — a felmérés 64,1 / 84,8-a, visszajön | 64,1% | 84,8% |
| (1) nyelvtani, döntés szerint (kōl benne; pānîm csak összetételben: 1 610 token a 2 127-ből) | 64,0% | 84,8% |
| + (2) YHWH-fordulatok (+804 token) | 64,3% | 84,8% |
| + (3) wayhî (+279 token) | 64,4% | 84,8% |

A görög oldalon csak az (1) hat (a (2)–(3) héber szabály). A (2)+(3) együtt +1 083 token = +0,38 pp (a felmérés becslése: kb. +0,4 pp).

## 2. Szabálysorok és az egyezés az idézett versekkel (pontosság-közelítés)

| Szabály | Token | A szótár is idézi a verset | ebből ugyanaz a pont | Csak szabály |
|---|---|---|---|---|
| nyelvtani_panim (II. rész = elöljárós) | 1 610 | 527 | 513 (97,3%) | 1 083 |
| yhwh_elohim (H3068 II.1.a–h) | 625 | 160 | 155 (96,9%) | 465 |
| yhwh_ani (H3068 II.2) | 203 | 140 | 138 (98,6%) | 63 |
| yhwh_cebaot (H6635 4.a/b/c) | 257 | 71 | 64 (90,1%) | 186 |
| wayhi (H1961 Qal I.2.a) | 342 | 91 | 82 (90,1%) | 251 |
| yhwh_malak (H4397 3.) — **elvetve** | 68 | 57 | 40 (70,2%) | 11 |

Javítások a mérés alapján: (a) אֲנִי יהוה אֱלֹהֵיכֶם → II.2 (nem II.1.b; előtte 29 eltérés); (b) יהוה צְבָאוֹת אֱלֹהֵי … → 4.b (előtte 5 eltérés);
(c) a malʾak-szabály nem jelöl: a BDB a fordulatot a 2. pontban is idézi (2Kir 1:3, 15), a fordulat nem elég a ponthoz (DT914).

## 3. Bizonyíték (DT914)
A szkript minden szabálypontnál ellenőrzi, hogy a pont szövege idézi-e a fordulat kulcsszavát (`BIZONYITEK`), és megáll, ha nem.
H3068 II.1.a–h: „with אֱלֹהֶיךָ / אֱלֹהֵיכֶם / … / אלהים”; II.2: „the phrase יהוה אֲנִי”; H6635 4.a–c: „׳י הַצְּבָאוֺת אֱלֹהֵי”, „׳י צְבָאוֺת אֱלֹהֵי”,
„as proper name Sebaoth: ׳י צבאות”; H1961 Qal I.2.a: „וַיְהִי and it came to pass that … followed by …” (α–κ időhatározók).
A YHWH token a YHWH Cebáótban nem kap pontot: a H3068 3. pontja csak utal („see צָבָא”).

## 4. pānîm
Macula-morfológia: H6440 status constructus (szuffixumos is) közvetlenül לְ / מִן / (מִן+)לְ előtag után, ill. az előző szó עַל (מֵעַל).
Absolutus (לְפָנִים „azelőtt”), בִּפְנֵי, אֶל־פְּנֵי, אֶת־פְּנֵי nem tartozik ide. Az idézett verseken 97,3% egyezik a BDB II. részével
(14 eltérés, főként I.5 „a föld színe” az עַל־פְּנֵי הָאֲדָמָה típusban) → a megkülönböztetés megbízható, a pānîm a listán marad.
