# F241-K54 előmunka: a régi okok számlálóinak pontosság- és teljességmérése (2026-12-13)

*Mérő: `szamlalo-ellenor` (Sonnet 5.5), 4 párhuzamos alágens; a main `6d804594c`-n. Lapgen nem futott; a `lexikon/` committolt lapjait olvasták. Seed: 241. Minta-TSV: ugyanebben a mappában, `<ok_id>.tsv` (fejléc: `lap sor csoport itelet reteg bizonyitek`). A `hibaokok.tsv`-hez nem nyúltunk.*

**Első lelet:** a THAYER-FORRAS-OCR pontossága a 20-as mintán 1/19 (5%, a 18 „ismeretlen” mind álpozitív). A négy `kesz` ok (THAYER-SZORA, BDB-ROVIDITES-NYERS, SECE-HOMONIM-G1311-H2254, SECE-HOMONIM-ALSOR) teljessége a befagyasztott `lexikon/` lapokon nem mérhető (0/n; a régi kiadás áll ott, a `lap_befagyasztas.tsv` miatt); a friss kimeneten (a „Pontosítás” szakasz) az ellenőrizhető 8 helyből (2+1+1+4) mind a 8 javított, k/n = 8/8; az ANTROP-001 551. sor ott nem ellenőrizhető.

| ok | állapot | mérés | n | pontosság | teljesség | Wilson 95% | megjegyzés |
|---|---|---|---|---|---|---|---|
| BDB-KONYVFELOLDAS | nyitott (8) | pontosság | 8 (teljes populáció) | 8/8 = 100% | – | 0,68–1,00 | kis minta (n<10). 5 nem létező vers, 3 létező vers Strong nélkül; ezek közül 2 (H5462, H5930) versszám-elírás az upstream forrásban, nem könyvfeloldás: az ok leírása rájuk nem illik. Az F46-javaslat (1Sám 24:28 → „1Móz 24:28”, 2Sám 9:15 → „Ézs 9:15”) nem igazolt. Réteg: adat. |
| THAYER-FORRAS-OCR | nyitott (133) | pontosság | 20 (rétegzett: 2 fordított + 18 véletlen ismeretlen a 131-ből) | ismeretlen 0/18 = 0%; fordított 1/1 (+1 NEM ELDÖNTHETŐ); együtt 1/19 = 5% | – | ismeretlen 0,00–0,18; együtt 0,01–0,25 | a 18 „ismeretlen” forráshű (arám/targumi/talmudi szó, nem bibliai név, Thayer saját plene alakja: הודה, הורה, שות). Szűkítési javaslat: a káld./arám/Targum/Talmud jelölés ±80 karakteres környezete és az angol szakasszal azonos token kizárása; a minta VALÓDI „ismeretlen”-t nem tartalmaz, a veszteség nem mérhető. Mellékelet: G5516 sz2 „קסר נרון” valódi fordított pár, a detektor nem látja (Macula nem ismeri a szavakat). A számláló a `thayer_normalizalo.py` híján nyersen mér. |
| THAYER-SZORA | kesz (0) | teljesség | 2 lapsor (+2 adatsor JAVÍTVA-HELYES) | – | befagyasztott lapon nem mérhető (0/2); friss kimeneten 2/2 javítva | 0,00–0,66 | adatszinten a 0 helyes (`szotar_hu_javitas.tsv`); a lapokon ma is áll: ISTENTISZT-001 605. sor, HAMART-001 1157. sor. A számláló nem olvas lapot. Réteg: generátor (újragenerálás). |
| BDB-ROVIDITES-NYERS | kesz (0) | teljesség | 1 lapsor (+1 adatsor JAVÍTVA-HELYES) | – | befagyasztott lapon nem mérhető (0/1); friss kimeneten 1/1 javítva | 0,00–0,79 | „Jastr s.see” ISTENTISZT-001 805. sor; ez az egyetlen előfordulás a `lexikon/` mappában. n=1. |
| SECE-HOMONIM-G1311-H2254 | kesz (0) | teljesség | 1 | – | befagyasztott lapon nem mérhető (0/1); friss kimeneten 1/1 javítva | 0,00–0,79 | HAMART-001 1244. sor: „zálogba venni” (várt: H2254B „elpusztítani”). Az adat javított (B81), a tábla-szám 0; a lap-oszlop üres, mert `lap_utak()` csak a `--lap-kimenet` útvonalból olvas. `--lap-kimenet <repó gyökere>` mellett a számláló látja. |
| SECE-HOMONIM-ALSOR | kesz (0) | teljesség | 5 ismert hely (4 ÁLNEGATÍV, 1 NEM ELDÖNTHETŐ) | – | befagyasztott lapon nem mérhető (0/4); friss kimeneten 4/4 javítva (+1 nem ellenőrizhető) | 0,00–0,49 | HAMART-001 1244., 1245., 1270., 1280. sor hibás; ANTROP-001 551. sor nem eldönthető. Ugyanaz a hiányzó feltétel (a committolt lapot nem olvassa). Repó-gyökérrel a számláló 5 lapi eltérést ad, példát csak kettőt listáz. |

## Pontosítás: a befagyasztott lap és a friss kimenet (az orkesztrátor kérésére)
A `lexikon/` kiadott lapjai befagyasztottak, ezért ott a régi kiadás áll, és az ismert hibahely látszik, miközben a mai generátor már nem hozza. Lapgen nem futott; a friss kimenet: `~/.pardes/helyszam/team-merge-rb_3958bc31/lexikon/` (2026-12-13 12:07; a #1198 team-merge ág generátora, nem a main-é), a `generalt_proba/` mappa régi próbákat tartalmaz (F09 stb., október), a main friss lapkimenete nem érhető el. Ugyanazon helyek:

| hely | befagyasztott `lexikon/` | friss kimenet |
|---|---|---|
| ISTENTISZT-001 „a Septuaginta nagyon gyakran a קָרָא szóra;” | megvan (605. sor) | nincs |
| HAMART-001 „Septuaginta a שִׁחֵת szóra;” | megvan (1157. sor) | nincs |
| ISTENTISZT-001 „Jastr s.see” | megvan (805. sor) | nincs |
| HAMART-001 G1311 חָבַל H2254 „zálogba venni” | megvan (1244. sor) | nincs |
| HAMART-001 G5351 H2254 „zálogba venni” / G1311 H2717 „pusztává lenni; elpusztítani” | megvan (1270., 1245. sor) | nincs |
| HAMART-001 G5356 H2256 „kötél” | megvan (1280. sor) | H2256 = „pusztulás” (a várt H2256D) |
| ANTROP-001 551. sor (G5590 H2416) | megvan | a friss kimenetben az ANTROP-001 lap nincs: nem ellenőrizhető |

Következmény: a teljesség a befagyasztott lapra nem mérhető (a hiba ott a régi kiadásé, nem a mai generátoré); a friss kimenetre minden ellenőrizhető hely javított (THAYER-SZORA 2/2, BDB-ROVIDITES-NYERS 1/1, SECE-HOMONIM-G1311-H2254 1/1, SECE-HOMONIM-ALSOR 4/4; ANTROP nem ellenőrizhető). Ez nem a számláló teljessége: a számláló attól még nem olvas lapot, tehát a friss kimenet hibamentességét nem ő igazolja. A friss kimenet a #1198-ág generátorából való, a main generátorával a mérést a #1198 merge után meg kell ismételni.

## Közös tanulság
- **A `kesz` + 0 a lapra nem bizonyít.** Mind a négy `kesz` ok számlálója adat-/előnézet-szintű; a committolt `lexikon/` lapokat (utolsó generálás 2026-11-12) alapértelmezésben nem olvassa. A K54 `teljesseg` mezője ezekre csak a lapszkenneléssel vagy újragenerálás után lesz igaz; addig a `kesz` állapot csak az adatra érvényes. Javaslat: a számlálók alapértelmezett lapforrása a `lexikon/*_TUDOMANYOS.md` legyen (vagy a K54 kapu mérje `--lap-kimenet`-tel).
- **Az „ismeretlen” ág nem ad pontos találatot** (0%); a „fordított” ág pontossága n=1-ből nem állítható.

## Kihagyott okok (nyitott PR érinti)
- **#1198** (`claude/f241-d20-team-merge-c414d6`) hibaokok.tsv-sora változik: THAYER-NEVALAK-ANGOL, THAYER-ZAROJEL-SZETES, THAYER-IDEZOJEL-ANGOL, BDB-ZAROJEL, SECE-HEBER-BETUCSERE, KAROLI-SZOTARI-ALAK, pontcim, sece_homonim, szotari_jel (+ új: gondolatjel_nem_jelentes).
- **#1202** (`claude/f241-d23-generator`): a 8 új D23-ok (`adat/hibaokok_d23_jelolt.tsv`): SZAKASZLISTA-HIANY, HELYSZAM-ESETSZAM-EGYEZES, FUNKCIO-BEZART-MELYSEG, LAPON-BELUL-ELLENTMOND, KATEGORIA-NEM-LEXEMA-ELLENTMOND, UNIVERZALIS-ALLITAS-SABLON, BDB-ROVIDITES-MAGYARAZAT, VERSSZAM-ELIRAS-IDEZET; a main sorait nem érinti.
- **`NotImplementedError`-os számláló:** a main hibaokok.tsv-ben nincs ilyen ok a mérhető körben (a `pontcim` és a `sece_homonim` számlálója a main-en `nyitott`, üres számmal, és #1198 amúgy is érinti).
- Nem mérhető, nincs ismert forráshely: nem volt ilyen a mérhető okok között.

---

# Második kör (2026-12-13, a main `0a42e57b5`-n; a #1198 és #1202 beolvadása után)

*Mérő: `szamlalo-ellenor` (Sonnet 5.5), 4 párhuzamos alágens, lapgen nélkül, seed 241. A friss lapkimenet: a D23-ág kapu-kimenete (`~/.pardes/helyszam/f241-d23-generator-e530f6_3cd6324c/lexikon/`, 2026-12-13 17:32, a #1198 merge utáni generátor; csak HAMART-001, ISTENTISZT-001, TEREMT-001); az ANTROP-001 a befagyasztott main-lap (régi generátor), ahol számít, jelölve. A `__friss` végű TSV az első kör azonos nevű mérésének ismétlése a friss kimeneten. A TSV-k mind lefutnak a `szamlalo_pontossag.py --meres`-szel; a validátor nem ismeri a „javítva” és „nem mérhető” állapotot, ezeket az `itelet` oszlopban `NEM IGAZOLT`, a `bizonyitek` elején szögletes zárójelben (`[JAVÍTVA-HELYES]`, `[NEM MÉRHETŐ]`) jelöljük.*

**Első lelet:** a mai számlálók közül a pontosság n≥10 mintán a `sece_homonim` 7/15 = 47%, a `pontcim` 10/15 = 67% (a „hiba” rétegben 10/10, a „nyitott” rétegben 0/5 és 5 nem eldönthető), a THAYER-FORRAS-OCR 1/19 = 5%; teljességben a `gondolatjel_nem_jelentes` 0/4, a HELYSZAM-ESETSZAM-EGYEZES 0/1, a LAPON-BELUL-ELLENTMOND 0/2, a KAROLI-SZOTARI-ALAK 0/1 és a SECE-HOMONIM-ALSOR 0/1 (az ANTROP-001 551. sor, befagyasztott lap). A többi ok ismert helyei a friss kimeneten mind javítottak, ott a teljesség nem értelmezhető (0/0).

## Okonkénti táblázat (mai számláló-érték, állapot, pontosság, teljesség)
`n` = a pontosság mintája; `TELJ` = MEGTALÁLT/(MEGTALÁLT+ÁLNEGATÍV) az ismert helyekre; „javítva” = az ismert hely a friss kimeneten/adatban már nem hiba.

| ok | számláló ma | állapot | pontosság (n; Wilson 95%) | teljesség | megjegyzés |
|---|---|---|---|---|---|
| BDB-KONYVFELOLDAS | 8 | nyitott | 8/8 = 100% (n=8, teljes; 0,68–1,00) | – | első kör; adat |
| THAYER-FORRAS-OCR | 133 | nyitott | 1/19 = 5% (n=20; 0,01–0,25) | – | az „ismeretlen” ág 0/18; első kör |
| THAYER-NEVALAK-ANGOL | 0 | kesz | – | nem értelmezhető: az ismert hely (HAMART-001 „Aiszkhülosz és Hérodotosz óta”) javított (n=1) | nyersen 533 az adatban; a `thayer_normalizalo` a fogyasztónál javít |
| THAYER-ZAROJEL-SZETES | 0 | kesz | – | nem értelmezhető: ismert hely javított (n=1) | nyersen 177 |
| THAYER-SZORA | 0 | kesz | – | nem értelmezhető: 2/2 hely javított (a befagyasztott lapon 0/2) | |
| THAYER-IDEZOJEL-ANGOL | 0 | kesz | – | nem értelmezhető: ismert hely javított (n=1) | nyersen 779 |
| BDB-ROVIDITES-NYERS | 0 | kesz | – | nem értelmezhető: 1/1 javított (a befagyasztott lapon 0/1) | |
| BDB-ZAROJEL | 24 | nyitott | 24/24 = 100% (n=24, teljes; 0,86–1,00) | – | a 24-ből 23 forrás-eredetű páratlanság (az angol szakasz azonos irányban páratlan), csak H4955 fordítási veszteség; a DT1156 kivétel-feltétele ezekre teljesülne, a kivétellistán mégsem szerepelnek: tartalmi döntés (a mérce 23-ra változna) |
| SECE-HEBER-BETUCSERE | 0 | nyitott (!) | – | nem mérhető: egyetlen független ismert hely (G2671 κατάρα) javított; a 55 további javított sor a számláló saját jelöltje, nem független | a `nyitott` állapot 0-s számlálóval: a 226 „nem eldönthető” sor nem ismert hibahely |
| KAROLI-SZOTARI-ALAK | 0 | nyitott | – | 0/1 = 0% (n=1; 0,00–0,79): „fájdalmait → fájdalma” ma is áll (4.10, tábla 24646. sor) | `RAG_RX` csak ragvégű tövet keres; 4 másik hely javított; réteg: generátor/szótövező |
| pontcim | 693 (jelölt-szám; hiba=155, nyitott=190) | nyitott | 10/15 = 67% (n=20; 0,42–0,85); „hiba” 10/10, „nyitott” 0/5 + 5 NEM ELDÖNTHETŐ | – | a hibaokok.tsv-ben tárolt 693 nem hibaszám; a nyitott rétegből a besorolás nem egyezik a független ítélettel |
| sece_homonim | 82 (jelöltek=131, nyitott=13) | nyitott | 7/15 = 47% (n=20; 0,25–0,70); a 13 nyitottból 3/8 | – | álpozitív-osztályok: szinonim érzékek, tulajdonnévi alsor, szótő-egyeztetési műtermék |
| SECE-HOMONIM-G1311-H2254 | 0 | kesz | – | nem értelmezhető: javított (HAMART-001 1209. sor „elpusztítani”; a befagyasztott lapon 0/1) | |
| SECE-HOMONIM-ALSOR | 0 | kesz | – | 0/1 (ANTROP-001 551., befagyasztott lap; n=1) ; a HAMART négy régi helye javított | a `--lap-kimenet` a 4 lapos előnézettel `RuntimeError`-ral leáll („G0172–H0441 sor nem található”); lap-mérésre nem alkalmas, javaslat: csak a `SECE_ALSOR_REFERENCIA` öt párján fusson |
| szotari_jel | 0 | kesz | – | nem mérhető: nincs ismert forráshely (a K48 80 tételes mintája 0 hibát talált) | a lapokon 11 nyers szigla áll, de forráshű jelek, a megjelenítés oldja fel |
| gondolatjel_nem_jelentes | 0 | kesz | – | 0/4 = 0% (n=4; 0,00–0,49) | a K47 78 kézzel N-ítéletű sorából 74-nél ma nincs nem-jelentés; 4 sornál van, és a számláló nem látja (H1895\|3, H1854\|7, H1931\|7, H2015\|22); a 4 sor lapon való megjelenése nem igazolt |
| SZAKASZLISTA-HIANY | 0 | kesz | – | nem értelmezhető: 11/11 ismert hely javított | D23 |
| HELYSZAM-ESETSZAM-EGYEZES | 0 | kesz | – | 0/1 = 0% (n=12 ismert hely, 11 javított; 0,00–0,79) | hiányzó minta: a 4.10 „N helyéből” és a 4.5 „N helyén” alak (adámá 15 vs 10, chámász 13 vs 12, árar 6 vs 4, sáchat 8 vs 7); réteg: generátor |
| FUNKCIO-BEZART-MELYSEG | 0 | kesz | – | nem értelmezhető: 5/5 javított | |
| LAPON-BELUL-ELLENTMOND | 1 | nyitott | 0/1 = 0% (n=1; 0,00–0,79): TEREMT:896 álpozitív (a Thayer-szócikk maga nevez két használatot) | 0/2 (n=6 ismert hely, 3 javított, 1 nem igazolt; 0,00–0,66) | hiányzik: HAMART 486 és 457 mérce-hely ütközés (kézi próza ill. adat); a „két jelentés × számozatlan szócikk” feltétel szűkítendő |
| KATEGORIA-NEM-LEXEMA-ELLENTMOND | 0 | kesz | – | nem értelmezhető: 5/5 javított (fenntartás: HAMART 1289. sor szigorú olvasatban maradék) | |
| UNIVERZALIS-ALLITAS-SABLON | 0 | kesz | – | nem értelmezhető: 8/8 javított | |
| BDB-ROVIDITES-MAGYARAZAT | 0 | kesz | – | nem értelmezhető: 2/2 javított | |
| VERSSZAM-ELIRAS-IDEZET | 3 | nyitott | 2/2 = 100% (n=3 számláló-találat, 1 NEM ELDÖNTHETŐ; 0,34–1,00) | a TSV-ben nincs MEGTALÁLT sor, a teljesség nem képezhető (n=5 ismert hely: 4 javított, 1 = a számláló saját találata HAMART:1442, ezt a pontosság VALÓDI-ja számolja) | a két VALÓDI egy gyökér: H0423 „24:11” (a TAHOT-ban csak 24:41); réteg: adat |

*(Az első kör részletei fent; az első kör ugyanazon okainak ismétlése a `__friss` TSV-kben.)*

## Kihagyott / nem mérhető
- **`NotImplementedError`-os számláló:** nincs; a `pontcim` és a `sece_homonim` számlálója ma már megvalósított.
- **Nem mérhető teljesség:** szotari_jel (nincs ismert forráshely), SECE-HEBER-BETUCSERE (nincs független ismert fennálló hely). A `sece_homonim_alsor` lap-hatása a 4 lapos előnézeten nem mérhető.
- **A hibaokok.tsv-hez nem nyúltunk** (a D23-gazda írja).

## A kapunak szánt megállapítások (tartalmi döntés a szerkesztőnek/integrátornak)
1. **`kesz` ok, amelynek minden ismert helye javított:** a K54 „kesz ok találat nélkül: a teljesseg kötelező” szabály ezt hibának venné, pedig a teljesség 0/0. A kapunak vagy `JAVÍTVA-HELYES` ítéletet kell fogadnia (a mérő itt `NEM IGAZOLT` + `[JAVÍTVA-HELYES]` előtaggal jelöl), vagy a csupa-javított okot elfogadni.
2. **A számlálók nem olvassák a `lexikon/` lapokat alapértelmezetten** (az első kör lelete); a `--lap-kimenet` hiányában a lap-oszlop üres. A kapu mérje a számlálót lap-kimenettel.
3. **`nyitott` állapot 0-s számlálóval** (SECE-HEBER-BETUCSERE, KAROLI-SZOTARI-ALAK): az állapot és a számláló nem egyezik; a KAROLI-nál a számláló álnegatív.
4. **A 693 (pontcim) jelölt-szám, nem hibaszám;** a `hibaokok.tsv` `utana` mezője félrevezető a K54-mérés szempontjából.
