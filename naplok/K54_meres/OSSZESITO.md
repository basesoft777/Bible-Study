# F241-K54 előmunka: a régi okok számlálóinak pontosság- és teljességmérése (2026-12-13)

*Mérő: `szamlalo-ellenor` (Sonnet 5.5), 4 párhuzamos alágens; a main `6d804594c`-n. Lapgen nem futott; a `lexikon/` committolt lapjait olvasták. Seed: 241. Minta-TSV: ugyanebben a mappában, `<ok_id>.tsv` (fejléc: `lap sor csoport itelet reteg bizonyitek`). A `hibaokok.tsv`-hez nem nyúltunk.*

**Első lelet:** a THAYER-FORRAS-OCR pontossága a 20-as mintán 1/19 (5%, a 18 „ismeretlen” mind álpozitív). A négy `kesz` ok (THAYER-SZORA, BDB-ROVIDITES-NYERS, SECE-HOMONIM-G1311-H2254, SECE-HOMONIM-ALSOR) teljessége a befagyasztott `lexikon/` lapokon nem mérhető (0/n; a régi kiadás áll ott, a `lap_befagyasztas.tsv` miatt); a friss kimeneten (a „Pontosítás” szakasz) a négy ok ismert helyei közül 5/5 hiba már nincs meg (k/n = 6/6 a megtalálható helyekre, ANTROP-001 551. sor ott nem ellenőrizhető).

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
