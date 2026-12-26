*Másolat a kapitányi jegyzetmappából, 2026-12-26 (F241). A gyűjtőágon élő döntéshelyőrzők kötőjel nélkül, „DT/F…” alakban állnak, hogy a számkiosztás ne írja át őket; más nem változott.*

ELTÉRÉS: 4 tétel

Merge-akadály: egyik sem. Mind a négy a `figyelmeztet` módú javítóréteg-kaput vagy egy leírást érint; az 1–3. a `bukik` módra váltás előtt javítandó. A CI ettől függetlenül piros (E56 F1, újramérés kell).

Tárgy: PR #1520 (F241-KI26.1), különbségi újraellenőrzés. Tartomány: `4c9f3a138..917e6fee3`; a gyűjtőág (e303e18a7) behozott tartalma nem tárgy. Szint: teljes. CI: 51758087979, `headSha` = 917e6fee3, `failure`.

A próbák saját, eldobható munkafán (`D:/Claude/Bible-Study/ellenor-1520-2`) és ideiglenes tárolóban futottak. „Régi kód” = a 4c9f3a138 `folt_kapu.py`-ja.

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 0. modell | OK | `.claude/agents/fuggetlen-ellenor.md:5` | kért `opus`, tényleges `claude-opus-5-6`. A jelentés a negyedik körre `claude-opus-5-6`-ot ír, az öt commit aláírása ezzel egyezik |
| merge-feloldás (b2ba39834) | OK | — | a `git merge-tree` fája azonos a commitéval (`e19275845…`): kézi feloldás nem volt |
| 1/1. cikkazonosítós feltétel | javult | `eszkozok/folt_kapu.py:1045` | saját próbák: `startswith`, `match`, szótárindex, argumentum, `split`, reguláris kifejezés, `HAMART_001`: a régi kódon 0 lelet, az újon mind bukik |
| 1/2. a vizsgált kör | javult, de **ELTÉRÉS 1** | `eszkozok/folt_kapu.py:1257`, `:1250`, `:1089` | javult: `*_kapu.py`, útról betöltött modul, `.js`, álnéven továbbadott függvény (régi kód: 0 lelet, új: bukik). Nem igaz viszont a jelentés mondata: „Feloldhatatlan betöltési út: lelet”. Saját próbával 0 lelet: (a) ha a fájlban egy betöltés feloldható, a mellette álló feloldhatatlan nem látszik; (b) számított nevű `import_module('almappa.'+n)`; (c) javító nevű modul `import_module`-lal betöltve (sima `import`-tal lelet). A (c)-nek élő esete van: `eszkozok/olvaso_szerver/bdb_szelet.py:668` a `bdb_konyv_javit`-et így tölti be, és nem lelet; itt a könyvalak-táblákat használja, szövegcserét nem találtam. (d) `szo_javit = lambda …` álnéven importálva szintén 0 lelet |
| 1/3. a kivétel tartalma | javult, de **ELTÉRÉS 2** | `eszkozok/folt_kapu.py:1183`, `:877` | javult: új cikk a halmazban, adatjavítás a név alatt, bővítés külön sorban (régi kód: 0 lelet, új: bukik). Rés a kizárt `ellenoriz.py`-nál: l. az ELTÉRÉS-ek 2. pontját |
| 1/3. sablon-kivétel | **ELTÉRÉS 3** | `eszkozok/folt_kapu.py:1355` | az ujjlenyomat soronként készül, a kulcs viszont (fájl, név). Próba: ha a `feliratok.tsv`-ben a kivételbe vett név két sorban áll, mindig marad egy „megváltozott” lelet, amelyet a lista átírása sem szüntet meg. Ma egy sor van, a hiba nem él |
| 1/4. leírások | javult | `eszkozok/lap_hibaszam.py:728`; `adat/SEMA.md:3561`, `:3607`, `:3617`, `:3635`, `:4029`; `eszkozok/ellenorzes/szabalyok.py:5397` | mind a négy lapot írja; az F7 üzenetére új teszt van. Más kétlapos leírás a kapu körül nem maradt (keresve a sémában, a kapuk kódjában és a parancsfájlokban) |
| 1/4. maradék: a SEMA 2.106 címsora | OK | `adat/SEMA.md:3605` | nem félrevezető: a következő bekezdés négy lapot ír, és kimondja, hogy a címsor a D98 előtti. Az E5 tényleg törlésnek veszi (a függvényt a két címsorral lefuttatva). Kijárata van: `TÖRLÉS-SZÁNDÉKOS:` sor a commit-üzenetben; ez viszont a tartomány minden E5-találatát elnémítja, ezért a meghagyás védhető |
| 1/4. maradék: a kivételtábla fejmegjegyzése | **ELTÉRÉS 4** | `adat/lap_hibaszam_kivetelek.tsv:1` | „a kiadandó lapon a kész ok találata…” ma már pontatlan. Enyhén félrevezető: a tábla kitöltője ezt látja először, a TEREMT-001-re és az ANTROP-001-re is felvehető a kivétel. Kapu nem akadályozza: az átírt szöveggel a `kivetel_ertelmez` hiba nélkül fut. A jelentés sem kaput nevez meg, csak azt, hogy adattáblát nem írt; a fájl a tervsor írható listáján nem áll |
| 1/5. a PR állapota | javult | `naplok/F241_KI26_1_jelentes.md:3`, `:70` | a jelentés első sora és 5. pontja kimondja, hogy a KI26.1 nem kész |
| 2. a 10 új kivétel | OK (a szám egyezik: 22 → 32) | `eszkozok/folt_kapu.py:876` | egyenként megnézve; valódi javítóréteget ma egyik sem enged át. `KAPUK`: szabályleírás szövege; `ARANY`: a szószám-mérce lapja; `javitasok` (2): dátummező a kolofonban; `forras_javitott`: a sajtóhiba-jegyzet feltétele; `nevelo_javit` (2): a/az szám előtt; `kh_javitott`: sorszámlálás; `kezi_identitas_javitas`: felirat kulcsa. A tizedik az `ellenoriz.py`: l. ELTÉRÉS 2 |
| 2. a DT/F241kikf (gyűjtőági helyőrző) sor | OK, egy hiánnyal | `dontesek/uj/f241-ki26-1-kapuk.md:6` | technikai döntés (DT920), szerkesztői döntést kívánó pont nincs benne: motívum határát, ID-t, kiadást, adattörlést nem érint. A (4) pont nem mondja ki, hogy a kizárás hány leletet takar (ma 11) |
| 3. a +2 | OK | `naplok/BEOLVASZTAS/dontes_terkep.tsv`, `naplok/BEOLVASZTAS/bdb_pr/kisero_terkep.tsv` | az elszámolatlan mérések (66) és a merge új fájljainak metszete pontosan ez a kettő |
| 3. a +8 | OK | — | régi és új kód ugyanazon a fán: 29 → 37 lelet (+66 = 103). Nyolc új sor, eltűnt lelet nincs; a lista a jelentés táblázatával egyezik. Két meglévő sor bővült |
| 3. „3 valószínű álriasztás” | OK | `eszkozok/bdb_konyvfeloldas_javit.py:37`, `eszkozok/bdb_rokon_kieses.py:50`, `eszkozok/lapgen/regresszio.py:83` | igaz. Az első kettő csak az `ellenoriz.py` 49. és 50. szabályán át kerül a körbe, a fájlíró águk le van zárva; a `regresszio.py` egy megszűnt tábla nevét tartja állandóban, és csak a hash-őr és az újraalapozó importálja. Egyik sem ír a lapra |
| 3. CI 104 | OK, meglévő kódhiba | `eszkozok/terkep_kjv_kulcs_felmeres.py:187` | a CI naplója ezt a modult nevezi meg. Az ok: azonos idézőjel az f-sztringen belül, ez csak a Python 3.12-től érvényes. Valódi hiba a 3.11-en (mind a hét CI-lépcső és a többi munkafolyamat 3.11-es): a modul ott el sem indul. Nem ennek a PR-nak a hibája (F91.4 / F91.12), az előző fejen is megvolt (94), és nincs a megjelenítési körben. `bukik` módban viszont a CI-t állandóan pirosan tartaná |
| 4. a kimondott vakfoltok | elfogadható figyelmeztet módban | `naplok/F241_KI26_1_jelentes.md:82` | mindhárom létezik (próba: összerakott azonosító, `HAMART001`, kisbetűs `hamart`, új csere az `UJ_LAPSZERKEZET` alatt: 0 lelet). A négylapos nulla-mércénél nem adnak hamis zöldet: a `lap_hibaszam.py` nem használja a `folt_kapu.py`-t, a lapon talált hibát számolja |
| 4. hol áll a korlát | megjegyzés | `eszkozok/folt_kapu.py:30-44`; `adat/SEMA.md:2832` | a vakfoltokat csak a feladatjelentés írja le, a kapu leírása és kimenete nem; a séma ma is „nincs cikkazonosítós feltétel”-t ígér. `bukik` előtt a kapu leírásába is be kell írni, különben a „0 lelet” többet állít a mértnél |
| 5. lazult-e kapu vagy teszt | OK | `eszkozok/teszt_folt_kapu.py` | nem. Az átírt tesztek szigorúbbak. A 24 javítóréteg-teszt a régi kódon 47 hibajelzést ad, a jelentés száma egyezik. CI: 84, ill. 140 teszt zöld. A `push_elott.py`, a CI-fájl és a `kapu_modok.tsv` a tartományban nem változott |
| 5. a CI piros tétele | OK | futás 51758087979 | a naplóban egyetlen `HIBA`: E56 F1 („a mért fej (a5e02be) óta lapbemenet vagy mérő változott”). Bukott lépés: az `e2_e37` job E2–E37 lépése és az összesítő `ellenorzes`. A többi job zöld |
| code-review (medium) | lefutott | — | 8 lelet. Saját próbával igazolva 5: az ELTÉRÉS 1–3-ba került. Egy (segédfüggvény más fájlban) csak részben áll: a kapu a segédfájlra „nem oldható fel” leletet ad. Egy (`X = E` átnevezés a kizárt modulnál) NEM ELLENŐRIZHETŐ, nem próbáltam; egy (lambda) igazolva, az 1. (d) pontban |
| A1, A2 | OK | `dontesek/uj/f241-ki26-1-kapuk.md` | helyőrzős sorok, megnevezett forrással |
| A3–A6 | nem értelmezhető | — | nincs motívum, tanulmány vagy olvasói szöveg a diffben |
| L1. törölt sorok | OK | — | adatsor nem törlődött, 0 kategória |
| L2. kulcstartomány | nem értelmezhető | — | kulcsolt adat nem változott |
| L3. nulla-diff | OK | — | a nulla-mérce a négy lapra szól, a többi motívumra csak az F3 |
| L4. táblasorok | OK | — | `git diff --stat 4c9f3a138 b2ba39834 -- adat konkordancia`: `.tsv` nem változott; a PR egészében csak a `kapu_modok.tsv` +1 |
| L5. tiltott pontok | OK | — | a tervsorban nincs ⛔; a `LAPOK_KIADANDO` változatlan |

ELTÉRÉS-ek súlyosság szerint (merge-akadály: egyik sem):
1. **A kör nem teljes, és a jelentés mást állít.** A feloldhatatlan betöltés egy része, a számított nevű betöltés és az `import_module`-lal betöltött javító modul lelet nélkül átmegy; az utóbbira ma is van élő eset (`bdb_szelet.py:668`).
2. **Az `ellenoriz.py` kizárása tágabb a leírtnál.**
   - A rögzített 20 függvény törzsét védi, az általuk hívott segédfüggvényeket és állandókat nem. Próba: csere, cikkfeltétel vagy javítótábla a segédfüggvényben, illetve más tartalmú állandó: 0 lelet.
   - Az indok azt írja, hogy „a hivatkozott moduljai benne vannak”. Nem igaz: a kizárás nélkül a kör 196 helyett 211 modul.
   - A kizárás ma 11 leletet takar: 6 az `ellenoriz.py`-é, 5 további moduloké (`bont.py`, `f08_dontesek.py` 2, `macula_futtat.py`, `felmeres.py`). Ezt a jelentés nem írja.
   - A lapra ma ezen az úton javítás nem jut: a 20 nevet csak az adatbázis-építő, a `glossza_lexikon_forditas.py` és az olvasói kapu használja, ellenőrzésre és forrásszöveg keresésére.
3. **A sablon-kivétel két azonos nevű sornál nem rögzíthető.** `bukik` módban feloldhatatlan piros lenne.
4. **A kivételtábla fejmegjegyzése a régi kört írja.** Egyszavas javítás, kapu nem tiltja.

Külön tétel, nem ennek a PR-nak a hibája: `terkep_kjv_kulcs_felmeres.py:187` a CI Python-verzióján szintaktikai hiba.

Nem ellenőriztem: a teljes `push_elott.py`-t, a teljes `futtat.py`-t és a lapgen-tesztsort (tiltás szerint); a 3.11-es futást helyben (nincs telepítve, a CI naplójából való); a VPS Python-verzióját; a 66 elszámolatlan mérést tételenként; a lapok újramérését.
