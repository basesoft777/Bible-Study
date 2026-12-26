**Mért: a B csoport 70 sorából 61 igazolt, 8 téves, 1 nem eldönthető. A versszám-átváltás mind a 70 sornál jó; a 8 téves sornál a szótár angol szövegében álló szám rossz, ezért az átváltott szám is rossz versre mutat. A négy szóból három javaslata igazolódott (H1802, H3051, H0423), a H3334 négy helyéből egy szó szerint, kettőnek a sorrendje, egynél a י׳ helye téves.**

# F241 KI23.7 — a 70 új sor egyenkénti olvasása (claude-opus-5-6, 2026-12-24)
Soronként: `OLVASAS_70_sor.tsv`. Adat, konkordancia és kód nem változott. **Korlát:** az olvasás nem volt vak, a tábla javasolt számát az ítélet előtt láttam; az idézetek meglétét a versben gép ellenőrizte (héber: TAHOT, magyar: Károli 1908).

## 1. A számozás
A Macula héber (MT) versének szövege mind a 35 érintett versnél ugyanazon a Károli-számon áll a TAHOT-ban (33 betűre azonos; a 2Móz 35:29 és a Zsolt 13:2 csak a szavak fájlbeli sorrendjében tér el).

| Külön kért hely | sor | ítélet |
|---|---|---|
| 1Móz 5:32 (ma 5:31) | 7 | mind igazolt: Noé, Sém, Khám, Jáfet és az ötszáz év az 5:32-ben áll |
| 1Móz 50:23 (ma 50:22) | 9 | mind igazolt: Efraim, Mákhir, Manassé, „József térdén” az 50:23-ban áll |
| 2Móz 35:16 (ma 35:15) | 6 | mind igazolt: az égőáldozat oltára, rostélya és a mosdómedence a 35:16-ban áll |
| H1980 „Eccl 5:1” (kivétel, nem a 70 közt) | 1 | igazolt: a תלך אל בית האלהים a héber 4:17 = Károli 5:1; a héber 5:1-ben (Károli 5:2) nincs הלך. A szótár itt az angol számot írja, a szám maradjon 5:1 |

## 2. A nyolc téves sor
Az átváltás helyett a szótár száma javítandó. A mai üres mező ezeknél kevesebb kárt okoz, mint a kitöltött.

| Szó, sorszám | A szótárban | Helyesen | Tanú |
|---|---|---|---|
| H0269, 35 | Én 5:12 | Én 5:1, 2 | héber szöveg + Sefaria-BDB |
| H1431, 58 | Én 5:15 | Én 5:13 | héber szöveg + Sefaria-BDB |
| H3045, 107 | Hós 13:14 | Hós 13:4 | héber szöveg + Sefaria-BDB |
| H6440, 26 | 2Móz 35:29-30 | 2Móz 34:29-30 | héber szöveg + Sefaria-BDB |
| H6440, 27 | 2Móz 35:35 | 2Móz 34:35 | héber szöveg + Sefaria-BDB |
| H8127, 53 | Én 5:15 | Én 5:14 | héber szöveg + Sefaria-BDB |
| H4671, 7 | Hós 13:8 | Hós 13:3 | héber szöveg, és ugyanez a szakasz elöl a 13:3-at írja; Sefaria-szócikk nincs a gyűjtésben |
| H8382, 5 | Én 5:2 | Én 4:2 | csak a héber szöveg; a Sefaria-BDB is 5:2-t ír, a hiba a szótáré |

**Nem eldönthető:** H3823, 3 („compare 5:6”, Én 5:6). A szó nincs a versben, a hivatkozás tartalmi összevetés; az 5:6-ra és az 5:4-re is illik.

A `JELENTES.md` mondata („a szám átváltása biztos, a hivatkozás tartalmát nem ellenőriztem”) tehát megállt, de a 48 korábban üres sorból 8-nál a tartalom rossz.

## 3. A négy szó a Sefaria-BDB szövegén
Forrás: a VPS `tanu_archivum/pardes_tanu/bdb/api` gyűjtése, csak olvasva.

| Szó | Javaslat | Ítélet | Sefaria |
|---|---|---|---|
| H1802, 3. szakasz | 2:6, 19 → 2:16, 19 | **igazolt** | „Ex 2:16, 19(×2)” |
| H3051, 16. szakasz | Ezra 7:4, 6 → Dan 7:4, 6 | **igazolt**, az együtt írandó helyekkel | „יְהִיב Dn 7:4, 6, יְהִב v 14, 22 … 5:28; 7:12, 27; … Ezr 5:14” |
| H0423, 2. szakasz | 24:11 → 24:41 | **igazolt** | „Gn 24:41 + (4 times)” |
| H0423, 2. szakasz | אָלָתִי, אָלָתוֺ | **igazolt** | „sf. אָלָתִי, אָלָתוֹ” |
| H0423, 3. szakasz | בא באלה; הביא באלה | **igazolt** (mindkettő) | „בא באלה … Ne 10:30; הביא באלה … Ez 17:13” |
| H3334, 4. szakasz | צָרַר רוּחַ אֹתָהּ בִּכְנָפֶיהָ | **igazolt** | szó szerint így, „Ho 4:19” |
| H3334, 4. szakasz | נֶפֶשׁ י׳ צְרוּרָה בִּצְרוֺר הַחַיִּים, | **téves a י׳ helye** | „preserved by י׳, נֶפֶשׁ צְרוּרָה בִּצְרוֹר הַחַיִּים” |
| H3334, 8. szakasz | לְעֶזְרָה לוֺ, | **igazolt a sorrend és a vessző**, de a ᵐ5 jel is odébb való | „opp. לְעֶזְרָה לוֹ, 𝔊 Kit” |
| H3334, 8. szakasz | כִּי אִם לְצָרָה לוֺ | **igazolt a sorrend**; a ל pontozása eltér (לִצָרָה), ez nyitva | „read כִּי אִם לִצָרָה לוֹ” |

- **H3334, a י׳ helye:** a jel az angol mondathoz tartozik („preserved by י׳”, vagyis az Úr őrzi meg), nem a héber idézethez. Helyesen: `preserved by י׳, נֶפֶשׁ צְרוּרָה בִּצְרוֺר הַחַיִּים 1Sam 25:29`. Ezzel az 1Sám 25:29 kérdése is megoldódik: a versben אדני áll, a י׳ nem az idézet része.
- **H0423:** a `kivetelek.tsv` megjegyzése („Sefaria-BDB más helyet ad”) a szövegre nem áll: a Sefaria szövege 24:41-et ír.

## 4. Mellékesen talált számhibák (nem a feladat része, a KI23.5 listájára valók)
- H0423, 3. szakasz: Péld 29:23 → 29:24. A TAHOT-ban az אלה a 29:24-ben áll; a Sefaria is 29:24-et ír.
- H6440, 5. szakasz: 3Móz 13:14 → 13:41. A פנים a 13:41-ben áll, a 13:14-ben nincs; a Sefaria is 13:41-et ír.
- H1290, 2. szakasz: Bír 16:10 → 16:19. A ברך a 16:19-ben áll, a 16:10-ben nincs; a Sefaria is 16:19-et ír.

## 5. Nyitva
H3823 (Én 5:6); H8382 és H4671 második tanúja; a H3334 לצרה pontozása.

*Proveniencia: scope=az `atvaltas_tabla.tsv` B csoportja (70 sor), H1980 „Eccl 5:1”, H1802, H3051, H3334, H0423 | forras=adat/bdb_szakaszok.tsv, konkordancia/TAHOT_kivonat.tsv, konkordancia/Macula_heber_*.tsv, konkordancia/Karoli_1908.tsv, Sefaria-BDB helyi gyűjtése (VPS) | ts=2026-12-24*
