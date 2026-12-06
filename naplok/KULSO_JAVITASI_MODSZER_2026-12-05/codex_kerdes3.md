<!-- proveniencia: scope=a generátor javítása, a kóddal | forras=OpenRouter openai/gpt-5.3-codex (kért: openai/gpt-5.3-codex), provider=OpenAI | ts=2026-12-05T22-09-21 -->
# Kérdés a kódolásra szánt csúcsmodellnek: a generátor javítása, a kóddal

**Ajánlás:** azonnal vezessetek be mondatszintű forrásnyomot és hibafajta‑kaput, közben vágjátok ki a „számokat felmondó” prózát táblára—különben még hónapokig javítjátok ugyanazt a hibakört.

## 1) Miért nehéz javítani (szerkezeti ok, kódból)

1. **A nyelvi kimenet túl sok, túl szétterített, túl újrakombinált.**  
   [T] `TERKEP.md`: 127 modul, ebből 91 nem teszt; 1060 sablonkulcs, ebből 1027 kódból elérve.  
   [K] Ez már nem „sablonrendszer”, hanem diszperz nyelvgép: egy hiba sok helyen jelenik meg, és ugyanaz a kulcscsalád több modulban él.

2. **Ugyanaz a kulcs több helyen használódik, más kontextusban.**  
   [T] `TERKEP.md / Fordított mutató`: pl. `jel.nincs`, `e2.*`, `s6.*` sok modulban ismétlődik.  
   [K] Egy „egyszerű” mondatjavítás mellékhatásos, mert nem egy kontextushoz kötött.

3. **Előtaggal képzett kulcsok rontják a követhetőséget.**  
   [T] `TERKEP.md`: sok kulcs „csak előtaggal” (`cim.*`, `s4.nyelv.*`, `szamnev.*`, stb.).  
   [K] Statikus kereséssel nem látod teljesen, hol milyen mondat lesz; ez AI-session környezetben regressziómágnes.

4. **A minőségprobléma nem csak adat, hanem mondatlogika.**  
   [T] `Z16`: 33 új `var` mondatból 12 hibás a lapon; 3 nem is jelenik meg; régi hibafajták visszatértek.  
   [K] A rendszer képtelen stabilan „szövegminőséget tartani”, mert a mondatalkotás szabályai nincsenek kellően formálisra húzva.

5. **Nincs végigfutó, kötelező mondat-proveniencia a kész szöveghez.**  
   [T] `szoveg.py`: van típusfegyelem (`Lathato`, `SablonSor`, `kiiras()`), de a `Kiirt.tartomanyok` csak fajtát tart (`PROZA/SABLON/IDEZET/HORGONY`), nem sablonkulcsot/paramétert.  
   [K] Emiatt hibát javítani „vakon” megy: az olvasói hibahelyet kézzel kell visszakötni a gyártási ponthoz.

6. **A kezdeti cél (betű szerinti visszaadás) rossz optimalizálás volt.**  
   [T] Leírásotok szerint első cél: régi jóváhagyott lap betű szerinti visszaadása.  
   [K] Ez konzerválta a régi rossz mondatokat és szerkezeti furcsaságokat; most ezekkel együtt kell élni.

## 2) Rossz technológiai választás volt?

### Elv: „a lap adatból generálódik”  
**Nem, ez jó.**  
[T] A projekt alapelve, plusz a `szoveg.py` típusos védelmei (nyers sztring tiltás, forrásburkolók, szivárgásvédelem) jó irányt mutatnak.  
[K] Auditálhatóság, reprodukálhatóság, kanonikus adatból nézet — ez helyes architektúra.

### Megvalósítás: jelen formában több ponton hibás
1. **1060 kulcsos mondatbirodalom**: túl sok természetes nyelvű variáns.  
2. **Számokból gyártott hosszú próza**: olvasási érték alacsony, hibakitettség magas.  
3. **Modulszórás**: mondatfelelősség nem elég izolált.  
4. **„Var” életciklus gyenge**: [T] `Z16` szerint új mondatokból sok hibás / nem található.  
[K] A probléma nem Python meg TSV, hanem hogy túl sok nyelvi döntést bíztok a generátorra, ahol inkább strukturált megjelenítés kellene.

## 3) A mai módszer jó-e, és hogyan raknám be konkrétan

**Igen, ez végre jó irány, de félkész.**

### Konkrét implementáció ebben a kódban

1. **Forrásnyom rögzítése a sablonhívásnál**  
   - Hely: `bemenet/nyelv.py`, `Sablonok.__call__`.  
   - Itt biztosan megvan `kulcs` + `parameterek`.  
   - Adj minden hívásnak `mondat_id`-t, logold: `kulcs`, paraméter-típusok, paraméter-értékek kanonikus alakja.

2. **A `Lathato`-hoz meta csatolás**  
   - Hely: `szoveg.py`, `Lathato` (`__slots__` bővítés pl. `_nyom`).  
   - `sablon()` tegye rá a `mondat_id`-t a megfelelő szegmensekre.  
   - `proza()`/`idezet()` is kapjon minimál meta eredetet.

3. **Pozíció-kötés kiíráskor**  
   - Hely: `szoveg.py: kiiras()` és/vagy `md/iro.py` írási pontjai.  
   - A kiírás tudja a karaktertartományokat; ehhez add hozzá a `mondat_id`-t.  
   - Eredmény: sidecar JSONL: `lap`, `sor`, `oszlop`, `char_from/to`, `kulcs`, `params`, `szakasz`.

4. **Mondatfajta-leltár automatikusan**  
   - Sidecarból gyárts listát: `kulcs × paraméter-alak × előfordulás`.  
   - Ebből kézi egyszeri olvasás (pont jó, amit ma eldöntöttetek).

5. **Kapu generálás nélkül**  
   - Új eszköz: `eszkozok/lapgen/kapu_lap.py`  
   - Bemenet: már legenerált `.md` + sidecar.  
   - Ellenőrzések: tiltott fordulat, mondatkezdő szám, névelő mintahibák, ismétlődésküszöb, jóváhagyási státusz (`kulcs+alak` whitelist).  
   - Futás: másodpercek, nem 50 perc.

6. **Gyors próba a 50 perc helyett**  
   - Modul-szintű snapshot tesztek az érintett `md/*` függvényekre minimál modellekkel.  
   - Plusz „mini-lap” fixture (3–5 sor/szakasz) célzott kulcsokra.  
   - Full generálás csak checkpointnál.

### Mi hiányzik a ma döntött módszerből
- [K] **Döntési kritériumok számszerűsítése** (mikor álltok le / váltotok).  
- [K] **Sablon-életciklus**: `var -> approved -> deprecated`, kötelező „nincs lapon” riasztással.  
- [K] **Ismétlődésbudget**: pl. max X ismétlődő mondat / szakasz (Z15 52 figyelmeztetés túl sok).  
- [K] **Tulajdonos kulcsonként**: ki hagyta jóvá, meddig él.

## 4) Két nyitott javaslat

### (a) Ismétlődően hibás, számfelmondó mondat táblára/rövid címkére cserélése  
**Igen. Azonnal.**  
[T] `Z15`: 52 ismétlődő szósor figyelmeztetés; `Z16`: olvasói ugrálás, jegyzetduplikáció, körülményes mondatok.  
[K] A hosszú számpróza rossz UX + magas hibaráta. Tábla/fact-chip olvashatóbb és stabilabb.

### (b) Megállási pont ~20 session-óránál vagy 2. lapnál, majd irányváltás ha nem fogy a hiba  
**Igen. Kötelező.**  
[T] `Z15`: 112-ből 50 él valamilyen alakban; `Z16`: új körben is 12/33 hibás új mondat, régi hibák vissza.  
[K] Ez klasszikus csökkenő hozadék. Ha nincs meredek hibacsökkenés, architecture pivot kell, nem még egy „javítókör”.

## 5) Mit csinálnék a következő 30 session-órában

### 0–4 óra: mérési infrastruktúra
1. Sidecar nyom implementáció (`Sablonok.__call__` + `Lathato` meta + `kiiras` kötés).  
2. Mondatfajta-leltár script.  
**Kimenet:** első teljes, visszakövethető leltár TEREMT-re.

### 4–8 óra: kapuk
3. `kapu_lap.py` generálás nélkül futó ellenőrzésekkel.  
4. CI-be két kapu:  
   - „új/érintett mondatfajta nincs jóváhagyva”  
   - „ismétlődés és nyelvi alakhiba küszöb felett bukik”.

### 8–14 óra: nagy hibafajták kiirtása TEREMT-en
5. Top 10 hibafajta javítás (kulcscsaládonként, nem tételenként).  
6. Számfelmondó próza rövidítése/táblásítása ott, ahol a legtöbb ismétlés van (3., 6., 4.8 környék).  
**Checkpoint:** teljes TEREMT újragenerálás egyszer.

### 14–18 óra: szerkesztői review kör
7. Szerkesztő csak a leltárban érintett mondatfajtákat olvassa, nem az egész lapot.  
8. Jóváhagyás rögzítése kulcs+alak szinten.

### 18–24 óra: HAMART pilot
9. Ugyanazok a kapuk HAMART-on; mérés, hogy a hibafajták újranyílnak-e.  
10. Ha újranyílnak > előre rögzített küszöb: pivot döntés (táblás, kevés mondatos mód).

### 24–30 óra: stabilizálás + kiadási jelölt
11. TEREMT végső teljes olvasás.  
12. HAMART legalább „olvasható jelölt” szintre hozás.  
13. ISTENTISZT-re csak akkor mennék, ha HAMART hibafajta‑száma tényleg esett.

## Mikor lát a szerkesztő kiadható lapot?
- **Reális:** 16–20 session-óra után egy kiadható TEREMT‑001 jelöltet.  
- **Feltétel:** a mostani módszer *instrumentálva* legyen (nyom + kapu), és közben a számpróza csökkenjen.  
- **Ha ez nincs:** nem lesz stabil kiadható lap, csak újabb körök ugyanazzal a hibaprofillal.
