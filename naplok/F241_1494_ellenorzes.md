ELTÉRÉS: 7 tétel

Brief: `GYUJTO_AKADALYOK_brief.md` · PR #1494 (draft) · tartomány: `140f5d1f2..11a73b097` (3 commit, 7 fájl, +262/−13) · szint: teljes, lapgenerálás nélkül · ts=2026-12-23
Modell: kért `claude-opus-5-6`, tényleges `claude-opus-5-6` (egyezik).

A próbák saját, leválasztott munkafákban futottak, azóta eltávolítva. A `#1480` az ellenőrzés közben beolvadt a gyűjtőágba (`ee70a28d4`), a beolvadás előtti utolsó feje `923e8be3d`.

## Eltérések, súlyosság szerint

1. **(magas) A gyűjtőág mai fejével összefésülve az új próba bukik.** `teszt_elszamolas.py:267` a két `MEGSZUNT_TABLAK` szótárat értékestül veti össze. A #1480 utolsó commitja (`923e8be3d`) az értéket útvonal-tuple-re cserélte, itt szöveg áll (`elszamolas.py:156`). A kulcs egyezik, az érték nem. A teszt bukása 4-ről 5-re nő.
2. **(közepes) Az üres és a csak fejléces tábla továbbra is csendben 0 sort ad.** `elszamolas.py:171` csak a fájl létét nézi. A brief csak a hiányzó fájlt kérte, de a #1480 a folt-kapuban már azt is megköveteli, hogy az utódtábla adatsorral álljon.
3. **(közepes) VALASZJAVASLAT 6.: a 100 „hibából” 3 nem hiba.** A `tobbszor_all_a_szakaszban` mindhárom sorában (H3207 Jóel 4:3, H4261 Jóel 4:5, H8563 Hós 12:15) a régi vers a héber számozásban létezik, és a Strong-szó ott áll. Ugyanez az eset, mint a nem hibának vett `regi_vers_MT_ben_helyes`. A „mindhárom ok az alkalmazás akadálya, nem a cáfolata” itt nem áll. Beírva három jó hivatkozás romolhat el. Az „akadály megszűnik” érv is csak a 88 `nem_all_a_magyarban` sorra szól, a másik 12-re nem.
4. **(közepes) VALASZJAVASLAT 4.: eltér az elfogadott tervtől, és ezt nem mondja ki.** A terv (`F241_EGYADAT_TERV_2026-12-22.md:124`, elfogadva: D56) szerint a gyanús magyar javításnál a nyers hely áll vissza név szerint, a két tanú ellentmondásánál pedig a mai adat marad, nyitottként. A javaslat mind a 143 sorra „soronként igazolás vagy visszaállítás”-t ír.
5. **(alacsony) VALASZJAVASLAT 10.: a táblánkénti 5 sor nem támasztja alá, hogy „a minta a kötés hibáját megmutatja”.** 5 hibátlan sor mellett a hibaarány 95%-os felső határa kb. 45%. A 921 sor 16 táblában áll, ebből háromban 5-nél kevesebb sor van. Csak az egész táblát érintő kötéshibát fogja meg.
6. **(alacsony) VALASZJAVASLAT 3.: az indok nem szól a már bent lévő 239 sorról.** Ha a `valószínű` nem igazolt, akkor 239 igazolatlan javítás ma részben bent van; a javaslat csak a jövőbeli beírásról rendelkezik.
7. **(alacsony) VALASZJAVASLAT 2.: a #173 nem „ugyanezzel a mintával mér”.** A briefje (`F173_…_BRIEF.md:39`) új mérést ír elő a #172 *módszerével*. A 4,5% rétegzett minta (8 × 200 pár) aránya, nem a teljes állományé.

## Táblázat

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 0. modell | OK | `naplok/F241_gyujto_akadalyok_jelentes.md` | A jelentés és mindhárom commit `Co-Authored-By` sora Opus 5.6. Adattábla `modell` mezője nem változott |
| Kérés 1: a tartalmi ágat méri-e | OK | `eszkozok/teszt_sqlite_epit.py:216` | `teszt_sqlite_epit.py Negativ.test_11_res_forras_egyezes`: épen OK. Négy rontás az `ellenoriz.py`-on, mind bukik: az összevetés ága `if False`; `res_egyezik` mindig igaz; minden motívum kihagyva; `res_egyezik` mindig hamis. Az alapon (140f5d1f2) a teszt hibával áll le |
| Kérés 1: ír-e valódi táblába | OK | ugyanott | `adat/res_forras.tsv` sha1 előtte és utána `4d30aefa…`, `git status` üres. Az írás `mkdtemp` alá megy |
| Kérés 1: teljes tesztfájl | OK | – | Az ágon 80 teszt OK |
| Kérés 2: nem név szerinti hiány HIBA-e | OK | `elszamolas.py:171–183` | Hiányzó fájl és fájl helyén álló mappa: `FileNotFoundError`, a tábla nevével. A régi `tabla()` visszatételével az új próba 4 hibát ad, az új kóddal 0-t |
| Kérés 2: üres vagy csak fejléces fájl | **ELTÉRÉS** (2.) | `elszamolas.py:171` | Mindkettő `[]`, jelzés és hiba nélkül. A név szerint megszűnt tábla csak fejléccel szintén jelzés nélkül 0 |
| Kérés 2: a megszűnt tábla jelzése | OK, megjegyzéssel | `elszamolas.py:176` | `JELZÉS` sor a stderr-en, környezetenként egyszer. A `JELENTES.md`-be és az `osszesito.tsv`-be nem kerül be. Tábla nélkül a nyitott helyek száma 38 356-ról 0-ra esik, és ezt a kimeneti fájl olvasója nem látja |
| Kérés 2: változott-e más szám | OK | – | Teljes mérés az alapon és a fejen, azonos ideiglenes jegyzékkel (20 új jelölt fájl kizárva): `sorok.tsv` és `osszesito.tsv` bájtra azonos. 37 349 ítélet, bevitt 1051, hiányzó 7846, kimaradt 28 452, maradék 0 |
| Kérés 2: `jelentes.py` | OK | `jelentes.py:306` | A hiányzó `igehely.tsv` most hiba |
| Kérés 3: a „csendes nulla: 0” táblázat | OK | jelentés 2. pont | Mind a 9 sor újramérve. Táblával: L11 9173; L12 3-as kód; HEBER-SORREND 0; GLOSSZA-ELSO-ALANY 31; ROVIDITES-NYERS 0; ZAROJEL 519; SZEMELYJEL 0; leltár 1366; L11-lista 8349. Tábla nélkül az első négy és az L11-lista a fájl nevével megáll |
| Kérés 3: a változatlan számok oka | OK | – | Nyitásfigyelővel (`sys.addaudithook`) a ROVIDITES-NYERS, a ZAROJEL, a SZEMELYJEL és a leltár 0-szor próbálja megnyitni a táblát; a változatlan szám nem elfedett hiány |
| Kérés 3: a táblázaton kívül | OK | `hibaok_szamlalo.py:1051` | A HEBER-SORREND-számláló a tábla nélkül `FileNotFoundError`-ral megáll |
| Jelentés: az elnéző helyek a BDB-ágon | OK | jelentés 2. pont | `git grep` az `origin/claude/f241-ki23-9-bdb` ágon: az `ellenoriz.py`, `szabalyok.py`, `bdb_rovidites.py`, `bont.py` már nem hivatkozik a táblára. Az `adatmero.py` és a `ki16_szamlalo/adat.py` igen, ahogy a jelentés írja |
| Kérés 4: próbafésülés, ütközés | OK | – | Ütközés nélkül összeáll a `f2fa032c4`, a `923e8be3d` és az `ee70a28d4` fejjel is |
| Kérés 4: tesztek a `923e8be3d` fejjel | **ELTÉRÉS** (1.) | `teszt_elszamolas.py:267` | `teszt_folt_kapu.py` 60 OK; `teszt_sqlite_epit.py` 80 OK; `teszt_elszamolas.py` 5 hiba, az új: „a folt-kapu és az elszámolás megszűnt táblái eltérnek”. A `f2fa032c4` fejjel még csak a 4 régi hiba |
| Kérés 4: a két lista | **ELTÉRÉS** (1.) | `elszamolas.py:156`, `folt_kapu.py:118` | `('adat/bdb_szakaszok.tsv', 'adat/bdb_szakasz_hu.tsv')`, illetve `'adat/bdb_szakaszok.tsv, adat/bdb_szakasz_hu.tsv (F241 KI23.9)'` |
| Kérés 4: az E56 F1 hiánya | OK | `lap_hibaszam.py` `ellenoriz` | Az E56 nem mér, ha a diff sem lapbemenetet, sem mérőt, sem kapufájlt nem érint; ez a 7 fájl egyik sem. Ugyanaz a függvény: `140f5d1f2..11a73b097` 0 bukás; `140f5d1f2..923e8be3d` F1; `origin/main..11a73b097` F1 és F3. A terv 620. sora adatláncokra várja az F1-et. A main felé mért kapun az F1 továbbra is bukik |
| Kérés 5 / 1. | OK, megjegyzéssel | VALASZJAVASLAT 1. | 13 tábla 237 sor, 12 tábla 1434 sor: egyezik. A 2. szabály csak az előfordulás → jelölt irányt nézi, tehát nem „ugyanazt mérné”. A másik irány ma hibátlan: 251 beépített jelöltből 0 hiányzik az előfordulásokból |
| Kérés 5 / 2. | **ELTÉRÉS** (7.) | VALASZJAVASLAT 2. | A számok egyeznek: 12 tábla, 6833 sor; 1600 párból 72 hibás |
| Kérés 5 / 3. | **ELTÉRÉS** (6.) | VALASZJAVASLAT 3. | A számok egyeznek: 525 = 239 + 248 + 38 (23 + 12 + 3) |
| Kérés 5 / 4. | **ELTÉRÉS** (4.) | VALASZJAVASLAT 4. | A számok egyeznek: 530; bent 143 = 139 + 4; `gyanus_magyar` 46, mind bent. A 49 és 46 közti eltérést a javaslat helyesen jelzi |
| Kérés 5 / 5. | OK | VALASZJAVASLAT 5. | 1461 = 289 + 524 + 648; a legnagyobb egyéb a `bdb_szabaly_minta.tsv` 230 sora. A tárolt main-szám 1451 |
| Kérés 5 / 6. | **ELTÉRÉS** (3.) | VALASZJAVASLAT 6. | A számok egyeznek: 88 (62 + 26), 9, 3; nem hiba 26. A `macula_betolt()` szerint a 3 sor régi versében ott a Strong-szó; a 88 és a 9 sornál ilyen nincs |
| Kérés 5 / 9. | OK | VALASZJAVASLAT 9. | 1671 = 1008 + 663; a main-szám 1787. A 116 sor különbség egyezik a bevitt sorok növekedésével (935 → 1051). A 663 mindegyikében van jó és nem jó réteg is |
| Kérés 5 / 10. | **ELTÉRÉS** (5.) | VALASZJAVASLAT 10. | A számok egyeznek: 921 = 351 + 260 + 242 + 68 |
| Kérés 5 / 14. | OK | VALASZJAVASLAT 14. | 136 kulcs; a két tanúlistával 0 közös. Saját, lazább fejezet:vers kereséssel 135 az angolban és 135 a magyarban (a javaslat 136 és 133; a keresés módja más, a 133-at nem reprodukáltam). 19 kulcs angol szövegét megnéztem: 18-ban a nem létező hivatkozás könyvvel együtt ott áll; a H8478 2Móz 22:37-nél a keresés elsőként a „2Sam 22:37” helyet adta, ezt külön nem igazoltam |
| Döntési szint | OK | VALASZJAVASLAT | 4 + 9 + 2 = 15; a tartalmi és fenntartott pontokban adat nem változott |
| Brief 1.: az `ellenoriz.py` érintetlen | OK | – | Nincs a diffben. Hogy élesben ma tartalmi egyezést nem mér, a jelentésben áll |
| Brief 2.: a #1480 négy fájlja érintetlen | OK | – | `git diff --name-only`: egyik sincs benne |
| Brief: minden javításhoz bukó teszt | OK | – | l. Kérés 1. és 2. |
| Brief: „egyetlen megengedett bukás az E56 F1” | NEM ELLENŐRIZHETŐ | PR-leírás | A gyors kaput nem futtattam újra; a „0 HIBA” az író állítása. Az E56-ot külön mértem |
| CI | NEM ELLENŐRIZHETŐ | futás 51397529625 | A fejre szól, de drafton kihagyva (E1–E37, tesztek). A `sablon-osztalykapu` és a `lepes-jelzes` zöld |
| Jelentés 3.2 és 3.4 | NEM ELLENŐRIZHETŐ | jelentés 3. pont | Az adatmérő tesztjének 26 bukását és a `teszt_adat.py` meghajtó-hibáját nem futtattam újra |
| Jelentés 3.3 | OK | jelentés 3. pont | 4 bukás, 20 be nem sorolt fájl, 601 eltérés: egyezik |
| code-review (`medium`) | OK | `teszt_elszamolas.py:267` | Egy lelete az 1. eltérés; külön, saját futással igazolva |
| A1 | OK | – | A számok mérésből jönnek, a proveniencia-sorok megvannak |
| A2 | OK | jelentés 3. pont | Az 1. és a 3. nyitott tétel a BDB-ágon, ill. futással ma is fennáll. A 2. és a 4. tétel: l. fent |
| A3–A6 | nem érintett | – | A diffben nincs motívum-, lexikon- vagy tanulmányszöveg |
| Lista 1.: törölt sorok | OK | – | 13 törölt sor, mind kód: a régi teszttörzs 10, `elszamolas.py` 1, `jelentes.py` 1, `teszt_elszamolas.py` 1 |
| Lista 2.: kulcstartomány | nem érintett | – | Kulcsos tábla nem változott |
| Lista 3.: a „nulla-diff” hatóköre | OK | – | Az azonosság a `sorok.tsv`-re és az `osszesito.tsv`-re áll, a megszűnő tábla meglétekor. A KI23.9 utáni, tábla nélküli állapotra nem mértem |
| Lista 4.: adattáblák sorszáma | OK | – | `adat/` és `konkordancia/`: Δ 0, egyetlen tábla sem változott |
| Lista 5.: a brief tiltásai | OK | – | Draft PR a gyűjtőágra; lapgenerálásnak nincs nyoma |

## Az ellenőrzés mellékhatása

A próbamunkafáim 2026-12-23 18:53 körül rövid időre megtöltötték a C: meghajtót („No space left on device”). Azonnal töröltem belőlük, és a többit a D:-n futtattam. Ha ekkor más folyamat írási hibát adott, ez lehetett az oka. A C: most 4,7 GB szabad (97%). Más munkafáját és folyamatát nem érintettem.


## Javítókör

*Végrehajtó: claude-sonnet-5-6 · ts=2026-12-23 · a jelentés fenti része változatlan.*

| eltérés | állapot | hol | teszt |
|---|---|---|---|
| 1. `MEGSZUNT_TABLAK` eltér a folt-kapuétól | javítva: egy forrás, az `elszamolas.py` a `folt_kapu`-ból importálja | `eszkozok/elszamolas/elszamolas.py` | `teszt_elszamolas.py` `hianyzo_tabla` |
| 2. az üres és a csak fejléces tábla csendben 0 sor | javítva: hiányzó, üres, csak fejléces tábla hiba; a megszűnt tábla utódai létező, adatsoros fájlok; egy név szerinti kivétel (`adat/sece_javitas.tsv`, KI23.2) | `elszamolas.py` `kotelezo_tsv`, `CSAK_FEJLECES_LEHET`; `jelentes.py` `kerdesek` | `hianyzo_tabla` (a javítás előtti `elszamolas.py`-val bukik) |
| 3. a három `tobbszor_all…` sor nem hiba | javítva tartalmi feltétellel (a régi vers a héber számozásban létezik, a Strong-szó ott áll); a `hiba` sorok közül pontosan ezt a 3-at érinti; további hatás: 7 korábbi olvasat `felulirta` helyett `ellentmondas` (mind kimaradt marad; 530 → 537) | `elszamolas.py` `regi_hely_jo`, `REGI_HELY_VIZSGALT` | `t8_regi_hely` |
| 4. a VALASZJAVASLAT 4. eltér az elfogadott tervtől | javítva: a terv 124. sora áll | `naplok/ELSZAMOLAS_meres/VALASZJAVASLAT.md` 4. | – (szöveg) |
| 5. a táblánkénti 5 sor nem mér hibaarányt | javítva: szűkebb állítás, kis táblánál minden sor | ugyanott 10. | – (szöveg) |
| 6. a 239 részben bent lévő sor | javítva: a D76 áll rájuk, a KI23.5 listázza | ugyanott 3. | – (szöveg) |
| 7. a #173 nem ugyanezzel a mintával mér | javítva | ugyanott 2. | – (szöveg) |

A táblázat „OK, megjegyzéssel” és mellékes megjegyzései: az 1. pont indoka a 251-ből 0 hiányra hivatkozik; a 14. pont 133-as száma leírt módszerrel újramérve egyezik (az ellenőr más kereséssel 135-öt mért). A `JELZÉS` a kimeneti fájlokba továbbra sem kerül be (a táblázat „OK, megjegyzéssel” sora), ezt nem módosítottam.
