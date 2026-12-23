---
feladat: 291
cim: A C csomag — az F285 után maradt adatoldali okok és a ma eldöntött két tanú-hely a három próbalapon (F241-K34)
kod: C_CSOMAG
tipus: feladat
fazis: folyamat
munka: adat
modell: opus
sav: CONTENT
allapot: lezarva
ag: claude/f291-c-csomag
alap: 95057583
merce_vakfolt: az F282 helyszáma az idézet szó szerinti jelenlétén dönt; a mondat körüli javítást nem látja (F241-K32); a generált táblák újragenerálása a három lapon túl más szavak adatát is változtatja, ezt a helyszám nem méri
szerkeszto_szava: „vezényeld le este az generátor javitást” / „Igen, ma este” / „Latin, különben eredeti” / „Igen, javítsuk” (2026-12-09, chat az integrátoron át; az utolsó három az F241-K34 1., 2., 3. pontjára)
ad: az F285 jelentésének 3. táblájából 9 hely (H:1788, H:2190, H:2199, H:1147, I:555, I:922, H:263, T:1124, H:3052) okonként mérve és javítva; a kiadott HAMART-lap egy tanú-sora a lapjavító úton
kovetkezo: "lezárva"
olvas: [naplok/F241_IRANYITAS.md, naplok/F285_jelentes.md, naplok/F285_kerdes.md, eszkozok/lapgen/TERKEP.md, .claude/commands/lap-javit.md, adat/SEMA.md, tematikus_lezart/HAMART-001*, tematikus_lezart/naplok/HAMART-001*]
ir: [naplok/F291_jelentes.md, naplok/F291_kerdes.md, eszkozok/bdb_jelolt/, eszkozok/lapgen/, eszkozok/lapgen/tesztek/, eszkozok/lapgen/TERKEP.md, adat/bdb_szakaszok.tsv, adat/szoto/, adat/szotar_hu_javitas.tsv, adat/visszhang_tanuk.tsv, adat/lap_javitasok.tsv, adat/lapgen_sablonok.tsv, lexikon/HAMART-001_TUDOMANYOS.md, dontesek/uj/f291-c-csomag.md]
fugg: [285]
nem_fugg: [286, 292]
lezarva_osszegzes: "KU6-takarítás (2026-12-22): elkészült: PR #1163 (efffb6b12) beolvadt; naplok/F291_jelentes.md; a maradék az F241-D19 okonkénti menetébe ment. A brief és a FELADATOK.md állapotmezője elavult."
---

# A C csomag: az F285 után maradt adatoldali okok (F241-K34)

*FELADATOK #291 · Modell: opus, a gazda maga kódol · v1 · 2026.12.09 · az integrátor (local_b40a6dd8) briefje · a 241 tervező gazda 6 (VPS) · **becslés** (manual): 1,5–2,5 session-óra; ×1,7 = legfeljebb kb. 4 óra*

## 1. Cél

Az F285 a 9 alábbi helyet azért nem javította, mert az okuk nem a mintaív szerinti generátor-ág volt, hanem generált adattábla vagy tartalmi szabály (`naplok/F285_jelentes.md` 3.). A szerkesztő ma este mindhármat a csomagba engedte. A cél: a 9 hely okonként mérve, a lánc azon pontján javítva, ahol a hiba keletkezik (nyers forrás → konverzió → tábla → feldolgozó), úgy, hogy kiadott lap csak a 3. pont szerint változzon.

## 2. Hatókör

| hely | fajta | ok (az F285 mérése) | mit kell |
|---|---|---|---|
| H:1788 | HF76 | a `adat/bdb_szakaszok.tsv` szegmentálója (`eszkozok/bdb_jelolt/`) a Hiph'il alaktani „1. egyes szám”, „2. hímnemű többes szám” jelét pontjelnek olvasta (H7843, sorszám 8–9) | a szegmentáló szabálya, a tábla újragenerálása |
| H:2190, H:2199 | HF95 | az `adat/szoto/karoli_szotari_alak.tsv` („elveszessek” → önmaga, `lexikon`) | a kivételtábla sora és újragenerálás |
| H:1147, I:555 | HF56 | a Thayer-szócikk tagolása (B14) a generált szakasztáblából jön; nem vizsgálta | okmérés, javítás a láncon |
| I:922 | HF116 | a kiejtés a B12 táblákon át egy másik lemmaalakból („ἐπικαλέομαι”) képződik; generátor vagy adat, nem dőlt el | okmérés, javítás a láncon |
| H:263 | HF63 | a saját szavú tematikus sornak nincs jelentés-tokenje | okmérés; ha a token építése a generátor nagyobb változása, ⛔ kérdés |
| T:1124 | HF132 | a tanútábla műcímei vegyesen magyar, latin, angol | a szerkesztő szabálya (3.) |
| H:3052 | HF133 | „(2nd éd.)” a `adat/visszhang_tanuk.tsv` 3. sorában; a kiadott HAMART-lapot változtatja | a szerkesztő jóváhagyása (3.), lapjavító út |

**Nincs benne:** H:2042 (HF82: a szándékos „[…]”, az N252 viszi); I:1435 (F241-K33: új mondatváltozat, mintaívre vár); a tanúk „kor” oszlopa (K18 (3), külön adatlépés); a D14 23 indoklás-mező-helye (az indoklás-próza vonaláé); az F286 új helyei (a következő listára mennek, DT1126).

## 3. A szerkesztő mai döntései (szó szerint, az integrátoron át)

- **Adatoldali okok ma este** (F241-K34 (1)). Kérdés: „Ma este a megmaradt hibák adatoldali okait is javítsuk? Ezek: a BDB-szócikkek szakaszbontása, a szótári alak táblája és a Thayer-tagolás. A javítás a három próbalapon túl más szavak adatát is változtatja, a kiadott lapokat viszont nem.” — „Igen, ma este”. A feltétel része: ha egy javítás kiadott lapot változtatna (a 3. pont kivételével), az ág visszaveszi, és a hely lelet lesz.
- **A műcímek nyelve** (F241-K34 (2)). Kérdés: „A tanúk műveinek címe a lapon most vegyesen áll magyarul, latinul és angolul. Mi legyen a szabály?” — „Latin, különben eredeti”. A szabály: ahol van szabványos latin cím (Clavis-alak), az áll; ahol nincs, a forrás nyelvén; mindkettő dőlten.
- **A HAMART „(2nd éd.)”** (F241-K34 (3)). Kérdés: „A kiadott HAMART-lapon egy tanú-sorban hibásan „(2nd éd.)” áll. Javítsuk a lapjavító úton (/lap-javit), a kolofonban változásjegyzékkel?” — „Igen, javítsuk”. Régi → új: „In Numeros homiliae XXVIII (2nd éd.)” → „In Numeros homiliae XXVIII”.

## 4. Lépések (⛔ a kötelező megállások)

0. Modell-ellenőrzés; az F285 bent (`--is-ancestor`); a main-en futó teljes kapu lezárult (ha új bukást hozott, előbb az a javító PR). Alap: gyors próba a kiinduló fejen (`~/.pardes/f291/alap`).
1. **C.0 okmérés, kód előtt.** Mind a 9 helyre: hol keletkezik a hiba a láncban, és melyik javítás tünteti el. Az eredmény a jelentés 1. táblája (hely, ok, javítási pont, várható eredmény: eltűnik / mondat körül javul / nem javítható). **A csomag küszöbe a C.0-ban „eltűnik” jelű helyek száma**; a vége ennél kevesebb eltűnt hellyel ⛔, kérdés ide.
2. **C.1 adatlánc-javítások** (HF76, HF95, HF56, HF116, HF63). Generált táblát kézzel szerkeszteni tilos: a generátor vagy a javító- vagy kivételtábla javul, és a tábla újragenerálódik. Kézi javító- vagy kivételsor `manual` provenienciával. Táblát író szkript írás előtt a sorokat összeveti az eredetivel (`CLAUDE.md` „TSV-olvasás”). Minden újragenerált táblánál a jelentés egy sora: hány sor változott összesen, ebből hány a három lapon, és 10 minta a három lapon kívülről (régi → új). Minden fogyasztót ellenőrizz (`grep` a tábla nevére): ha az olvasó-szerver is olvassa, egy sor mondja ki, mi változik ott.
3. **C.2 műcímek (HF132)** a 3. szakasz szabálya szerint, a három lap tanú-soraira. **Latin címet csak ellenőrizhető forrásból írj:** a Clavis-szám vagy a forrás saját mezője, soronként provenienciával; emlékezetből cím nem kerül a táblába (`CLAUDE.md` 3. szabály). Ahol a latin cím nem igazolható, a forrás nyelvén marad, és lelet lesz.
4. **C.3 HAMART „(2nd éd.)” (HF133)** a `.claude/commands/lap-javit.md` útján, a szerkesztő 3. pontbeli jóváhagyásával: az `adat/lap_javitasok.tsv` sora, a kiadott HAMART-lap újragenerálása, kiadásszám és változásjegyzék a kolofonban. A kiadott lapon más nem változhat (`generalt_nezetek.py --ellenoriz`).
5. **Kiadott lap őre:** a C.1–C.2 után `generalt_nezetek.py --ellenoriz`; ha a C.3-on kívül bármely kiadott lap változna, az okozó javítás visszavéve, és lelet lesz.
6. **⛔ Új lapmondat** (nem a mintaív vagy a 3. szakasz szövege): nem kerül a lapra; kérdés ide (`F241-K<n>`, `var`).
7. **Zárás:** gyors próba a végén (`~/.pardes/f291/vege`), helyszám (alap → vége, a D13 szabályaival), célzott tesztek, adatállítás-kapu (DT-F285b); **egy** független ellenőrzés (`fuggetlen-ellenor`), csak a C.1 adatdiffjére és a kiadott lap őrére, legfeljebb **egy** javítókör; a teljes kapu egyszer, a PR előtt (az adatváltozás a három lapon túl hat). Jelentés, PR; a PR törzsében a lapon új vagy megváltozott mondatok listája (lap, szakasz, régi → új). A merge az integrátoré.

## 5. A menet

- **A HAMART forrása** (a gazda 7, technikai döntés): az `olvas` mező `tematikus_lezart/HAMART-001*` mintái egy fájlra sem illenek, de az E18 kapu megköveteli őket; az olvasnivaló (a szerkesztő: „lexikon könyvtár alatt vannak a lexikon cikkek. a hamart is”, az integrátoron át) a kiadott cikk, `lexikon/HAMART-001_TUDOMANYOS.md` és `lexikon/HAMART-001_KIZARASOK.md`, és a forrása, `motivumok/HAMART-001.md`; az `archivum/HAMART-001/` csak kérdés eldöntéséhez. A három fájl az `olvas` mezőbe nem kerülhet: a `feladatok.py ellenoriz` függési kört jelez (#123 ↔ … ↔ #291; „a döntés a felhasználóé”), ezért itt áll.
- A gazda maga kódol; a mechanikus besorolást és javítást maga dönti el (DT920), és a jelentésbe írja; kérdés csak tartalmi tételnél, küszöb alatt, új lapmondatnál és kiadott lap nem engedett változásánál.
- A gyors próba és a helyszám kétszer fut (alap és vége); okonként célzott teszt.
- A független ellenőr és a teljes kapu azért van benne (a D16-tal ellentétben), mert ez a csomag generált adattáblát ír, amely a három lapon túl hat (DT919). A szűkítés: egy ellenőrzés, csak az adatdiffre, egy javítókör.
- Az F286 olvasó ugyanekkor olvas a VPS-en; a gépsorban várj a sorodra, más session folyamatát ne állítsd le.

## 6. Elfogadási feltételek

- A jelentés első sora: helyszám alap → vége laponként, az eltűnt helyek száma a C.0 küszöbéhez mérve, és a javítókörök száma.
- Minden újragenerált táblánál a változásszám és a minta; a kiadott lapok közül csak a HAMART-001 változott, és csak a 3. pont sorában.
- Latin műcím csak forrással, provenienciával.

## 7. Döntésnapló

| dátum | döntés | ki |
|---|---|---|
| 2026-12-09 | felvétel; a hatókör az F285 jelentésének 3. táblája és a K34 (1)–(3) szerint; a küszöb a C.0-ban mért „eltűnik” helyek száma; egy független ellenőrzés az adatdiffre, egy teljes kapu a PR előtt | az integrátor (local_b40a6dd8), a szerkesztő mai szavaira |
