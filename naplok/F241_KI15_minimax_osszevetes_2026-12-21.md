# KI15 — a MiniMax részleges átolvasásának összevetése a Codex-leletekkel (2026-12-21)

*Összevető: claude-opus-5-5 alágens, csak olvasott. Bemenet: `D:\Claude\Bible-Study\ki15-olvasas\ki15\kimenet\` két MiniMax-fájlja (17 + 2 lelet), a két Codex-fájl és a kész Codex-besorolás (`KI15_codex_besorolas_2026-12-21.md`, 13 KI16-okcsalád); a lapok `ki15\lap\` alatt (sha256 236aec7b…, 6d96c131…). Kódot és adatot a fő munkafa mai main-jén néztem.*

`scope=KI15 MiniMax-leletek (19), HAMART-001 + ISTENTISZT-001 | forras=a két lap szövege, a Codex két kimenete és besorolása, adat/lapgen_sablonok.tsv, adat/forditasok.tsv, konkordancia/Thayer_teljes.tsv, eszkozok/lapgen/* , eszkozok/olvaso_szerver/konfig/bdb_jelek.tsv, naplok/F241_KIADAS_HIBACSALADOK_2026-12-19.md | ts=2026-12-21`

## Összesítő

- **Lefedettség (becslés):** a MiniMax mindkét lapon a **4. szakasz „A motívum egészére vonatkozó adatok” blokkjának 4.11. pontjáig** jutott, utána nincs lelet.
  - HAMART-001: az utolsó lelet a **2227. sor** (4.11. Rejtett / hamis párhuzam; a 4.11 a 2225–2300. sor). Ez a 3292 sorból kb. **68%**. Az 5–12. szakaszból (2331–3292) nincs lelet, pedig a Codex 8 leletet talált ott (H32–H39): ezt a részt valószínűleg nem olvasta. Az 1–2. szakaszból (108–644) sincs lelet, pedig a Codex hármat talált (H1–H3). Ezt a részt vagy átfutotta, vagy kihagyta.
  - ISTENTISZT-001: az utolsó lelet az **1050. sor** (4.11; a 4.11 az 1048–1075. sor). Ez az 1641 sorból kb. **64%**. A két lelet a jelmagyarázatban (103) és a 4.11-ben (1050) van. A Codex a 174–1041. sorok között 21 leletet talált (I1–I21), ebből a MiniMax egyet sem jelzett. Ezen a lapon a 4.11-ig tartó olvasás is csak ritkásnak becsülhető.
  - A MiniMax-kimenetben nincs „Lefedettség” szakasz, ezért a fenti határ a leletek sorszámaiból becsült, nem igazolt.
- **Összevetés (19 lelet):** **KÖZÖS 6**, mind a HAMART-on (MiniMax 4 = H4; 9 = H10; 10 = H13; 11 = H10 + H13; 12 = H10; 14 = H14). **CSAK MINIMAX 13** (HAMART 11, ISTENTISZT 2).
- **A 13 csak MiniMax-lelet:** **VALÓDI 6**, **ÁLPOZITÍV 7**, NEM ELDÖNTHETŐ 0. **KI16: 0**, KU6: 6.
- **Új KI16-okcsalád a 13 mellett: nincs.** A 6 valódi lelet ismert családba tartozik: L21, L12 (2), L16, L13 (2). Mind zavaró vagy kisebb hiba, egyik sem hamis.
- **Melléklelet, nem MiniMax-lelet:** a MiniMax 5. leletének hibája az ISTENTISZT-en is megvan, és ott egyik olvasó sem jelezte. A 378. sor szerint „A táblázat 113 … esetet tartalmaz”, a két tábla viszont 43 + 9 = 52 esetet sorol fel, a 61 kereszthivatkozásos eset a 6. szakaszban áll (401. sor). Az ok ugyanaz a generátorsor; a KU6-ba a két lap együtt menjen.

## 1. Lefedettség laponként (becslés)

| lap | első lelet | utolsó lelet | utolsó elért 2. szintű szakasz | utolsó elért pont | sorarány | megjegyzés |
|---|---|---|---|---|---|---|
| HAMART-001 | 86 | 2227 | `## 4. Szótári háttér` (951–2330) | 4.11. Rejtett / hamis párhuzam (2225) | ~68% | az 5–12. szakasz (2331–3292) olvasatlannak becsülhető |
| ISTENTISZT-001 | 103 | 1050 | `## 4. Szótári háttér` (490–1097) | 4.11. Rejtett / hamis párhuzam (1048) | ~64% | a 2–4.10. szakaszban 0 lelet a Codex 21 leletével szemben: ritkás olvasás |

## 2. Összevetés: mind a 19 MiniMax-lelet

Jel: M = MiniMax-lelet, H/I = a Codex HAMART- és ISTENTISZT-lelete.

| lap | M# | sor | röviden | összevetés | Codex-ítélet (ha közös) |
|---|---|---|---|---|---|
| HAMART | 1 | 86 | a jelmagyarázat „וַיִּקְרָא (vajjikrá)” példája nincs a lapon | CSAK MINIMAX | – |
| HAMART | 2 | 100 | a ק׳/שׁ׳ példa a lapon nem létező szócikkekre utal | CSAK MINIMAX | – |
| HAMART | 3 | 103 | πνεῦμα/ψυχή-szabály a lapon nem szereplő szavakról | CSAK MINIMAX | – |
| HAMART | 4 | 649 | átlag 36 vizsgált vers | **KÖZÖS: H4** | VALÓDI, KI-ATLAG, KI16 |
| HAMART | 5 | 651 | „290 elutasított eset”, a tábla 176 + 15 | CSAK MINIMAX | – |
| HAMART | 6 | 968 | árar „6” hely az áttekintőben, az 1.4 szerint 4; az oszlop összege 59 ≠ 49 | CSAK MINIMAX | – |
| HAMART | 7 | 1029 | διεφθειρα stb. ékezet nélkül | CSAK MINIMAX | – |
| HAMART | 8 | 1120 | ἐφθειρα ékezet nélkül | CSAK MINIMAX | – |
| HAMART | 9 | 1120 | „L T Tr WH” feloldatlan | **KÖZÖS: H10** | VALÓDI, L13 (Thayer), KU6 |
| HAMART | 10 | 1120 | „R. V. waxeth corrupt” fordítatlan | **KÖZÖS: H13** | ÁLPOZITÍV (szó szerinti idézet; a hiány a jel feloldása, H10) |
| HAMART | 11 | 1120 | „A. V. corrupt” fordítatlan és feloldatlan | **KÖZÖS: H10 + H13** | a jel feloldatlansága VALÓDI (H10, KU6); a fordítatlanság ÁLPOZITÍV (H13) |
| HAMART | 12 | 1150 | „R. V.” feloldatlan | **KÖZÖS: H10** (a Codex a 1150. sort is felsorolja) | VALÓDI, L13, KU6 |
| HAMART | 13 | 1201 | két „4.5.” eltérő tartalommal | CSAK MINIMAX | – |
| HAMART | 14 | 1265 | „nem olvasható ki biztosan”, holott a Thayer κατά + ἄρα | **KÖZÖS: H14** | VALÓDI, EREDET-SZŰRŐ, KI16 |
| HAMART | 15 | 1561 | BDB-jelek: We, Kl. Proph., Targum Hi Or, We Prol. | CSAK MINIMAX (a H15 családja, de más jelek és más sor; a Codex H15 jelei: Dl, Pr, Fleisch., Nö, Zim, BP, Klo, Sta, De, Ri, J/E/D) | – |
| HAMART | 16 | 1603 | „si vera lectio, l. Co” | CSAK MINIMAX | – |
| HAMART | 17 | 2227 | „2548 találat 98%-a”, a bekezdés szerint 2294 hamis | CSAK MINIMAX | – |
| ISTENTISZT | 1 | 103 | πνεῦμα/ψυχή-szabály (mint H-M3) | CSAK MINIMAX | – |
| ISTENTISZT | 2 | 1050 | „49 találat 63%-a”, a bekezdés szerint 18 hamis | CSAK MINIMAX | – |

## 3. A 13 csak MiniMax-lelet besorolása

| lap | M# | ítélet | réteg | okcsalád | ok (fájl:sor) | KI16/KU6 | egy sor indok (a lap szövegén és a repó adatán igazolva) |
|---|---|---|---|---|---|---|---|
| HAMART | 1 | ÁLPOZITÍV | nem hiba | – | `adat/lapgen_sablonok.tsv:962` (`jm.t24`) ← `eszkozok/lexikon_general.py:729` | – | Ez a közös jelmagyarázat általános, igaz példája a kiejtési szabályra; az olvasónak nem kell a lapon megtalálnia, és a szabály (pontozott alakból gépi kiejtés) a lapon érvényes. |
| HAMART | 2 | ÁLPOZITÍV | nem hiba | – | `adat/lapgen_sablonok.tsv:971` (`jm.t33`) | – | A szabály („a címszó kezdőbetűje maga a címszó”) igaz, és a HAMART-on is működik: a ק׳ a קוֹץ (kóc) szócikkében áll (1646., 1650. sor). A példa általános, nem lapra szabott; hamis állítást nem tesz. |
| HAMART | 3 | ÁLPOZITÍV | nem hiba | – | `adat/lapgen_sablonok.tsv:974` (`jm.t36`) ← `eszkozok/lexikon_general.py:748-749` | – | Ez a szótári fordítások egészére érvényes fordítási konvenció, nem a lap szavairól szól; igaz. |
| HAMART | 5 | VALÓDI | generátor | L21 (a lap saját számai; a KI-ATLAG rokona, más sor) | `eszkozok/lapgen/megjelenites/md/kizart.py:233` (`n=sum(_esetek(t) for t in modell.tablak)`: a 6. szakaszban megjelenő `masutt` táblákat is beszámolja; vö. `:248-258`, ahol a `masutt` tábla nem rajzolódik ki) ← sablon `adat/lapgen_sablonok.tsv:1081` (`k3.hatokor.elutasitott`) | KU6 | A „táblázat 290 esetet tartalmaz” mondatnál a két tábla 176 + 15 = 191 esetet sorol fel, a 99 TSK-eset a 6. szakaszban áll. A lap 23 sorral lejjebb (674) ezt meg is mondja, ezért zavaró, nem hamis. Az ISTENTISZT-en ugyanez a hiba (113 = 52 + 61; 378/401. sor). Egysoros javítás: a `masutt` nélkül számolni, vagy a mondatba beírni, hogy „ebből N a 6. szakaszban”. |
| HAMART | 6 | ÁLPOZITÍV | nem hiba | – | lap 175–190 (1.4) ↔ 968 (áttekintő); 2.1: H0779 1Móz 3:14, 4:10-11, 12:3, 5Móz 28:18 + a verselemzés 1Móz 3:17, 5:29 | – | Az áttekintő azoknak a helyeknek a számát adja, ahol a szó előfordul. Az árar 6 helyen áll (1Móz 3:14, 3:17, 4:11, 5:29, 12:3, 5Móz 28:18). Az 1.4 minden helyet egyetlen fő szóhoz rendel, ezért ott árar = 4. Egy helyen több szó is állhat, így az 59 > 49 nem ellentmondás. Legfeljebb egy magyarázó jegyzet hiányzik (ötlet, nem hiba). |
| HAMART | 7 | VALÓDI | adat (nyers) | L12 (ékezet nélküli eredeti szó; az L12 leírása kifejezetten tartalmazza) | `konkordancia/Thayer_teljes.tsv:1304` (a nyers Thayerben is „διεφθειρα”, „διεφθαρμενος”, „διεφθαρην”) → `adat/forditasok.tsv:8075` | KU6 | A digitális Thayer egyes ragozott alakokról elhagyta az ékezetet, a mellettük álló alakokon (διαφθείρομαι) megvan; kisebb hiba. |
| HAMART | 8 | VALÓDI | adat (nyers) | L12 | `konkordancia/Thayer_teljes.tsv:5159` („ἐφθειρα”, mellette „ἐφθάρην”) → `adat/forditasok.tsv:8083` | KU6 | Ugyanaz a forráshiba, mint az M7-nél; kisebb. |
| HAMART | 13 | VALÓDI | generátor | L16 (ismert: „két »4.5.« eltérő tartalommal”, O58) | `eszkozok/lapgen/megjelenites/md/szocikkek.py:504-508` (a pontcím nyelvrészenként, `_pont_cim(…, nyelv, pont)`, külön számoz; a görög részből a LXX-híd kimarad, ezért ott a 4.5 a „Megfelelők”, a héber részben a 4.6). Részben igazolt: a számozó függvény belsejét nem néztem. | KU6 | A 4.1–4.7 nyelvrészenként kétszer áll, a 4.5 és a 4.6 tartalma a két részben eltér (görög 1201 = Megfelelők; héber 1882 = LXX-híd, 1932 = Megfelelők). Zavaró, nem hamis. |
| HAMART | 15 | VALÓDI | generátor/adat | L13 (BDB) | `eszkozok/olvaso_szerver/konfig/bdb_jelek.tsv:31` (We), `:36` (Hi) — ezek a #1337 óta bent vannak, a KI14-es lapon még nem; a „Kl. Proph.”, az „Or” és a „Prol.” nincs a táblában | KU6 (részben bent: #1337) | A lap 1561. sorában a „We Kl. Proph.”, a „Targum Hi Or” és a „We Prol.” feloldatlan; az új a KU6-ra: Kl. Proph., Or, Prol. (a KU6-listán ellenőrizendő, nincs-e már rajta). |
| HAMART | 16 | VALÓDI | adat (fordítási konvenció) + jelmagyarázat | L13/L14 (fordítatlan idegen nyelvű szakkifejezés; latin, nem angol) | `adat/forditasok.tsv:116` (és a `forditasok.tsv` összesen 247 „si vera lectio” előfordulása szándékosan latinul maradt, egy helyen van fordítás); a „Co” a `bdb_jelek.tsv:46`-ban (#1337 óta bent) | KU6 | Ez egységes konvenció, nem egyedi hiba, ezért a javítás nem a fordítás, hanem a jelmagyarázati feloldás („si vera lectio = ha az olvasat helyes”), egy helyen az összes lapra; kisebb. |
| HAMART | 17 | ÁLPOZITÍV | nem hiba | – | `eszkozok/lapgen/szamitas/szotari_karoli.py:425-443`: a `hamis_szam` azokat a verseket számolja, ahol a kulcsszó áll, de az eredetiben nem a motívum szava (2294); a `teves_szazalek` azokat, amelyek nem a motívum helyei (`talalat_versek - sajat_versek`) | – | Két különböző mérce, mindkettő helyes. A 98% azt mondja, hogy „nem a motívumhoz tartozik”, nem azt, hogy „nem a motívum szava”. A különbséget (kb. 200 vers) a motívum szavát hordozó, de kizárt versek adják. A lap ezt nem mondja ki: legfeljebb egy tagmondat hiányzik (ötlet). |
| ISTENTISZT | 1 | ÁLPOZITÍV | nem hiba | – | mint H-M3 | – | A közös jelmagyarázat fordítási konvenciója; igaz. |
| ISTENTISZT | 2 | ÁLPOZITÍV | nem hiba | – | `eszkozok/lapgen/szamitas/szotari_karoli.py:443` | – | Pontosan ellenőrizhető. A 20 helyből 2 rejtett (1053. sor), ezért a 49 találatból 18 a motívum helye, 49 − 18 = 31 = 63% nem a motívumhoz tartozik. Ebből 18 a hamis párhuzam, 13 pedig olyan vers, amelyben a קָרָא + שֵׁם áll, de nem motívumhely. A számok egymással összhangban vannak; a MiniMax a két mércét összekeverte. |

## Megjegyzés

- A közös leletek közül a MiniMax 10. lelete a Codex ÁLPOZITÍV H13-ával esik egybe, a 11. lelet fele szintén. A két olvasó tehát ugyanazt a hamis riasztást adta: az angol Revised Version és Authorized Version szó szerinti idézetét fordítatlannak nézték.
- A MiniMax „család” oszlopában háromszor szerepel az „ÚJ: másik motívum példája a közös blokkban” (M1–M3, I-M1). Ez nem hiba: a közös jelmagyarázat általános példái igazak. A „ÚJ: eredet-állítás ellentmond” (M14) a meglévő EREDET-SZŰRŐ család.
- A MiniMax ok-oszlopának hivatkozásai közül a `kizart.py:145` (M4) és a `lexikon_general.py:729/745/748` (M1–M3) helyes. A `teszt_szocikkek.py:75` (M6) és a `teszt_szo_eredet_lap.py:229` (M14) tesztfájl, nem a hiba oka.
