**Mért: 4968 angol hely írható (szórend 3641, igehely 1308, betűcsere 19), 342 tanúval bíró sor név szerint nyitva; a csak Sefariával igazolt, harmadik rendű szórend (265 sor) megbukott a 0 hibás vak mintán.**

# F241 KI23.5 — írás nélküli előkészítés (claude-opus-5-6, 2026-12-23)
Alap: `75e281327` (KI23.9, a valódi beírása előtt). Adattábla, konkordancia, kód nem változott. Minden szám a `futtat.py`-ból jön; a bemeneti hash-ek a listák első sorában.

## 1. Csoportok (`osszesito.tsv`, `valtozas.tsv`, `nyitott.tsv`)
| Csoport | Írható | Nyitva | Terv | Vak minta: jó / minta |
|---|---:|---:|---|---|
| SZ2 szórend, Sefaria + idézett vers | 1341 | 11 | 1314 | 50/50, a szigorítás után 50/50 |
| SZS szórend, csak Sefaria, a javasolt rend | 2104 | 22 | 2592 (a harmadik renddel) | 49/50 (1 nem dönthető), majd 50/50 |
| SZSH szórend, csak Sefaria, harmadik rend | **0** | **265** | – | **48/50, a szigorítás után 49/50: bukott** |
| SZV szórend, csak az idézett vers | 136 | 2 | 142 | 49/50, a szigorítás után 50/50 |
| SZ87 a DT445 gyanús sorai, mind megnézve | 60 | 9 (+18 tanú nélkül) | 87 | 69/69 az új rend a jobb |
| IG2, IG2H igehely, két tanú | 1117 | 8 | 387 és 408 | 59/60 és 11/11 |
| IG2SZ két tanú, szomszédos vers | 101 | 4 | – | 50/50 |
| IG2K két tanú, héber–Károli számpár | 20 | 0 | – | 20/20 |
| IG44 + KEZI44, a D86 44 helye egyenként | 43 (45 csere) | 1 | 44 | 42/42 |
| IG44U egy tanú, a 44-en kívül | 1 | 16 | – | 15/17 |
| BT2, BTS, BTV betűcsere, mind megnézve | 4 + 13 + 1 | 1 + 4 + 0 | 9 + 20 + 9 | 23/23 |
| KEZI név szerinti hely, két tanú | 9 | 0 | – | nem volt a mintában |
| KISERO kiírt könyvnév, hogy a következő hely ne csússzon el | 16 | 0 | – | géppel ellenőrizve |

A KI22.9 251 új szórendsorából 30 + 30 (két külön húzás): 0 hiba.

## 2. Miért más a szám, mint a tervben
- **Szórend.** A KI23.9 szövegén újramérve. Az 1. vak kör két szabályhibát talált: a rövidítés szerepe harmadik rendnél a gépi javaslatból jött (H4932, H0113), és a vers több rendet is igazolhatott (H4691). Javítás után új mag, friss olvasók. A harmadik rend ekkor is hibázott (H3820 sz13: a Sefaria rendje maga rossz), ezért a csoport nyitva; harmadszor nem húztam.
- **Új zár:** ha a mai rend a Bibliában szomszédos szavakként áll, az új nem, a sor ellentmondó (36).
- **Igehely.** A régi mérés a 7183 jelzésen és szűkebb ponton futott; most minden hivatkozás, ahol a szó nincs a versben, vagy a vers nem létezik. A 387-ből 375 azonos alakkal írható, 1 már rendezve, 11 nyitva (`nevsor.tsv`).
- **A magyar 428 igehelynél már a jó számot írja**, csak az angol hibás.
- **A KI23.9 végső listája 408 helyet szintén érint** (`ki239_atfedes`): ezek a beírása után kiesnek vagy változnak.

## 3. Mért tévedés ismert jó helyeken
Sefaria-szórend az írandó fajtán 12166/12204 (99,69%), szócikkszinten 1996/2005 (99,55%); idézett vers 9757/9807 (99,49%); elrontott hivatkozás visszakövetése 22699/22729 (99,87%); betű: Sefaria 2308/2310 és 73/73, vers 1565/1567 és 45/45. Az ismert jó halmaz a TAHOT-tal készült, ezért a versre nem független.

## 4. Névsorok (`nevsor.tsv`)
- **D86, 44 igehely:** 43 igazolt; a H3190 (5Móz 5:25) nem hiba: a Tízparancsolat kétféle versbeosztása. A 17 új egytanús helyből 14 igazolt (egynek, H1984 Péld 31:28, két tanúja van), 3 nem: H4069 (Ez 18:19 a jó), H7453 (Jer 3:20), H4480 28:18 (a mai jó).
- **Szórend:** a 293-ból 7 ellentmond, nyitva. A terv 160 kiesett sorából 54-nek két tanúja, 73-nak Sefaria-tanúja van: nyitva maradnak.
- **46 gyanús magyar** (a terv 49-et írt; a táblában 46 áll, a különbség oka nem derült ki): 3 helyen áll még a javaslat a magyarban, a többi nyers.
- **Vakon eldöntetlen (23 + 2):** 11 írható; 9 helyen a nyomtatott mű maga téved (H3518, H5826, H3196, H5768, H5676, H3381, H8083, H2094, H5046): nyitva.
- **Nyitott „harmadik alak”:** 40 sor (az átadó 19-et írt; a mai `nyitott_cserek.tsv` szerint), 40 áll a szövegben; nem írható, név szerint.
- **Nem létező versre mutat** 481 hely (a VALASZJAVASLAT 136 kulcsa szűkebb mérés, kulcsonként nem vetettem össze): 284 írható, 197 nyitva.
- **„Valószínű” BDB-sorok:** igehely alakú 407; 290 helyén az angol már a javaslatot írja, 106-nál a régi hely nem áll.
- **H2398** Préd 5:5, **H6045** Préd 5:13: két tanú, írható. **H3254** 4Móz 25:19: a mű hibája (valószínűleg 22:19), nyitva; a 25:25 → 22:25 írható. **H2403, H7725 5:23, H4480 14:28:** az alapon rendben; **H5462** 12:14 → 12:4 írható; a H7725 Jób 40:4 héber szám, nem hiba.
- **Az öt új hiányjel:** H1697 (2Krón 12:12; 19:3), H1984 (31:28), H8100 (2Krón 24:26) írható; a H7843 Sir 30:11 és a H8414 45:19 szövege jó, ott a felismerő téved (KI23.7).
- **H1962:** az alapon „Job 6:2” áll, és ez a jó; a KI23.9 listája „Hab Micah 6:2”-re viszi vissza, utána írandó.
- **H0411 93:3:** a CIS feliratszáma, nem igehely; csak könyvnévtörléssel javítható, ezért nyitva. **H7122** (magyar „_53”: 5 + „3.”) és **H1320** („RS_k”): nyitva.
- **Javítósorok, amelyek nem térhetnek vissza:** H3077 (Neh 12:10 a jó), H1484 (Náh 2:14 a jó), H1097 (4Móz 14:16 מִבִּלְתִּי a jó); az alapon egyik sincs a táblában.
- **Új lelet:** 7 már javított szórendnél a Sefaria és a vers is mást mutat: H1144/3, H3563/2, H4634/4, H5923/2, H6285/5, H6607/2, H6666/7 (`szorend_meres_eltero.tsv`). A H6285-öt a KI23.9 visszaállítja.

## 5. Mellékhatás (`hatas.tsv`)
5572 cella hash-e és 1984 `forras_hash` avul el; 1453 hivatkozás más versre mutat; 0 kieső „[…]”; 18 cellában `belso_fejek` pozíció (a beolvasztó `fej_lep` bővítése előfeltétel); 2 javítósor avul el; 7 cellában a szórendcsere eddig fel nem ismert hivatkozást szabadít fel.

## 6. Kérdések a kapitánynak
1. Írható-e a 101 szomszédos és a 20 számpáros igehely? A 2026-12-22-i szabály a ±1 verset kizárta, a KI22.9 listája nem. Javaslat: igen, két tanú és 70/70.
2. A 265 harmadik rendű szórend: nyitva marad, vagy friss olvasó mindet megnézi? Javaslat: mind megnézendő.
3. A terv kiesett 160 sorából az 54 két tanús írható-e? Javaslat: igen, tételes olvasás után.
4. A 14 egytanús betűcsere (és 4, amely ma egy szórendcserével ütközik) kevesebb, mint 50: elég-e, hogy mind meg lett nézve? A D62 4. pontja 50-et kér, a D86 csak a 44 igehelyre szól. Javaslat: a szerkesztő elé (lent).
5. 98 szócikknek a szakaszos mellett régi `teljes` magyar sora is van; ezt a lista nem írja. Maradhat? Javaslat: igen, ha megjelenítő nem olvassa.
6. A KI24.2 versszám-listája (844) ugyanezeket a helyeket érinti: egy író legyen, a KI23.5.
7. A H0411 könyvnévtörlése felkerülhet-e az engedélylistára? Javaslat: igen.
8. A vak olvasó 11 + 9 helyen a mai szórendet is elfogadhatónak tartotta, bár a Sefaria az újat írja; ezek nyitva. Elég-e ez, vagy a csoport többi sorára is nézessük?

## 7. Kérdések a szerkesztőnek
1. Tizennégy szótári helyen egy elírt betűt csak egyetlen másik forrás igazol (13-at a BDB másik digitális szövege, egyet az idézett bibliai vers), és független olvasó mindet egyenként jónak találta. Beírhatjuk őket, bár a szabály ötvenes mintát kér, és ennyi hely nincs?
2. További tizenhárom igehelynél, ahol a szótár száma elírás, csak az idézett bibliai vers mutatja a jó helyet; ezek nem voltak azon a 44-es listán, amelyről már döntöttél. Egyenként átnézve jók. Beírhatjuk ezeket is?

## 8. Nem ellenőrzött, nem futott
- A „24 fordított héber hely” névsora, a visszatett könyvnév- és igehelysorok (`javitotabla_besorolas.tsv`) és a KI23.9 valódi beírása az alapon nincs: az újrafuttatásnál pótlandó.
- Lapgenerálás, teljes kapu, tesztek, négy szám, a beolvasztó próbája nem futott; a cserék visszajátszása a saját szkriptben igen.
- A vak minta korlátai: 50-ből 0 hiba kb. 6%-os felső határ; az igehelyeknél a „nem létező vers” felirat elárulja a rosszat; az olvasók több versre emlékezetből hivatkoztak. A 2. körben egy ismert jó kontrollsort bizonytalanul rossznak ítéltek.
- A KEZI 9 sorát csak én néztem meg.
