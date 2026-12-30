# A Thayer három forrásjelöltjének felhasználhatósági próbája: mérés, 2026-12-28

*Mérő: claude-sonnet-5-6 alágens, a szerkesztő szavára („egy alágens most nézze meg a falhasználhatóságát”). Független ellenőrzés nem volt. A letöltött anyag és a mérőszkriptek a repón kívül állnak (`D:/pardes_tanu/thayer_jeloltek_2026-12-28/`, a szkriptek a `_meroszkriptek` almappában).*
*proveniencia: scope=adat/thayer_szakaszok.tsv, konkordancia/Thayer_teljes.tsv és a TAGNT a main-en; a három letöltött jelölt | forras=a mérő alágens saját szkriptjei, seed 20261228 | ts=2026-12-28*

A jelöltek: A = github.com/jyves23-code/sources-lexique-grec-nt; B = github.com/nigelmsipa/thayers-greek-lexicon-dataset; C = a Wikisource átirata az 1889-es kiadásról. A terv, amelyhez a mérés készült: `naplok/TERV_SZOTAR_UJ_ALAP_2026-12-28.md` 13. pont.

**A legfontosabb szám:** a B jelölt a teljes tartományból vett 50 ép igehely-hivatkozásból 50-et visszaad (A: 38, a C-sávban C: 47/50); görög alakra egyik jelölt sem éri el a 98%-ot (ékezet nélkül legfeljebb 47/50). Modell: Sonnet 5.6.

**Letöltés** (2026-12-28) → `D:/pardes_tanu/thayer_jeloltek_2026-12-28/{A,B,C}`; LICENSE-fájl egyik repóban sincs; SQLite, szkript, epub, pdf nem jött le.
- A: jyves23-code/sources-lexique-grec-nt @5957597b6df5: thayer_grimm_greek_lexicon_cleaned.txt 5 194 730 B 945dba1ecddf; README.md 4 814 B abaa15b77085. A Thayer-fájlra **nincs licencmondat** (az egyetlen CC BY-mondat a BDB-fájlé).
- B: nigelmsipa/thayers-greek-lexicon-dataset @e4a42b1cea86: thayer_lexicon.jsonl 15 789 792 B 837eceefc48f; .csv 5 120 089 B cc47f864e121; README.md 2 521 B bc1dea427d63. „The original 1889 Thayer's Lexicon is in the **Public Domain**.” „This digitized dataset format and the automated extractions herein are released into the public domain under the **CC0 1.0 Universal** license.”
- C: en.wikisource.org MediaWiki API (nincs commit; lapverziók a JSON-ban): wikiszoveg_lapok.json 842 437 B 983cd0e62325; _lapjegyzek.json 44 756 B e98ef7f9a547. Licencmondatot nem kértem le. 128 létező lap; a törzsszöveg az 1–116. djvu-lapokon (109 lap; lapszint 1: 88, 3: 9, 4: 6, 0: 6), **Βαθύνω-ig (≈G0900)**.

**Mérések** (seed 20261228; C-sáv = G0001–G0900; „teljes” = G0001–G5623, 5426 címszó)

| mérés | A | B | C |
|---|---|---|---|
| 1. címszó megvan, 100 egyenletes (A, B: teljes; C: sávban) | 78/100 | 99/100 | 99/100 |
| 1b. ugyanaz a C-sávban / teljes állomány | 74/100; 4528/5426 | 100/100; 5358/5426 | 99/100; 885/5426 |
| 2. 30 hiányhely (C-sáv): jelölt ép / ugyanaz a hiány / nem eldönthető / nincs szócikk | 17/0/3/10 | 29/1/0/0 | 29/0/1/0 |
| 4. hivatkozás, teljes / C-sáv | 38/50; 34/50 | 50/50; 48/50 | –; 47/50 |
| 4. görög ékezettel, teljes / C-sáv | 32/50; 30/50 | 39/50; 38/50 | –; 37/50 |
| 4. görög ékezet nélkül, teljes / C-sáv | 35/50; 36/50 | 44/50; 47/50 | –; 46/50 |
| 5. 200 görög szó TAGNT-ben: ékezettel; nélküle | 162; 166 | 161; 170 | 149; 162 |

- 5. viszonyítás, a mi szövegünk: teljes 166; 167, C-sáv 154; 156 (/200). A nem-TAGNT szavak zöme klasszikus/LXX-alak, ezért ez nem hibaarány; a latin betűkre esett görögöt (A-ban sok) ez a mérés nem látja.
- 2. (kézi ítélet, `manual`): B/C 29 „ép” helyéből kb. 23-ban valódi kiesett tartalom áll (pl. „[xv. 27]”, „(12)”, „[xvi. 13]; xv. 26”), kb. 6-ban a nyomtatott alakban nincs is mit pótolni (a „()” a mi műterméke). B egyetlen közös hiánya: szír szó helyén „[Syriac]” (C-ben megvan).
- Ismert hibák: hamis „:1/:2” versszám (105 gyanús hely; 10-es minta): egyik jelölt sem hordozza, mindenütt „…; 2 Macc.” áll (A 9/9, B 10/10, C 1/1 ellenőrizhető). G2671: B „Verfluchung” helyes, A „Ver fluchung” (másféle törés), C nem ér odáig. „ἀγαπαι,,”: mindhárom helyes.
- **3. A vs B függetlenség:** A eltérése a mi (TAGNT-igazolt) alakunktól: 3719 hely (2906 görög, 813 hivatkozás). 50-es mintán B helyes 31, ugyanúgy hibás **1**, másképp eltér 16, hiányzik 2. Teljes halmaz: helyes 2566, ugyanúgy 43 (1,2%), másképp 1005 (benne illesztési zaj), hiányzik 105. A és B **nem ugyanabból a felismerésből** való.
- A C-sáv 2 közös hivatkozás-hiánya (G0684 2Pt 2:3, G0817 Lk 22:35) B-ben és C-ben egyformán jelentkezik: lehet a mi szövegünk eltérése a nyomtatottól (nem igazoltam szkennen).

**Jelölőnek felhasználható-e**
- **A:** csak korlátozottan, hivatkozás „második szavazatnak”; görög alakra, teljességre nem (a szócikk a 100-as mintában 22%-ban, a teljes állományban 898/5426 = 16,5%-ban nem található, görög gyakran latin betűs: „eis”, „yap”, „twos”).
- **B:** igen, a legjobb jelző a teljes tartományban kiesett tartalomra és hivatkozásra; görög alakra csak gyanújelzésre (ékezet nélkül 88–94%); javításra és önálló bírónak nem (gépi LLM-felismerés, ellenőrizetlen).
- **C:** igen, a G0900-ig kiesett tartalomra, hivatkozásra és görög/héber/szír alakra; azon túl nincs.

**Nem mértem / nem igazoltam; gyanús**
- B: mind a 6134 rekord `needs_review`, felismerő: `gemini`, egy menet; a README „verified”-et ír. LLM-OCR hihető, de hamis „simítást” is adhat; a nyomtatott szkennel nem vetettem össze. 585 „[Hebrew]” helyőrző (833 héber betűs szó megvan); egyes szócikkek több rekordra szakadnak; 125/3139 hosszabb szócikk a miénk 70%-ánál rövidebb.
- B Strong-azonosítói nem megbízhatók: azonosító+címszó csak 3456/5426-nál egyezik, a többit címszó alapján párosítottam (68 nincs).
- B és C nagyon hasonló szöveget ad; hogy B merített-e a Wikisource-ból, nem igazolható.
- A: forrásszkenje ismeretlen; nincs Strong-kulcs, a szócikkhatár saját szeletelés (címszó a bekezdés elején), ez a 1., 2., 4. számot lefelé torzíthatja (308 szócikk túl hosszúra szelt).
- A 4. mérés a mi modulunk szövegéhez mér: ahol az eltér a nyomtatott Thayertől, a jelölt „hibájának” látszik, ezért a 98%-os küszöb görög alakon így nem is biztos, hogy elérhető.
- Minden szám saját mérőszkriptből (`scratchpad/lib.py`, `m1.py`, `m45.py`, `m2run.py`, `m3.py`, `known.py`), nem nyomtatott példányhoz mérve. Letöltött anyagban nekem szóló utasítást nem találtam. A repóba nem írtam (a git status az induláskori 11 követetlen fájlt mutatja).
