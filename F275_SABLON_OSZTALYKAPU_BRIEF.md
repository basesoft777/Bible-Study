---
feladat: 275
cim: Sablontábla-osztálykapu lapgenerálás nélkül: minden sablonsor 0/1/több elemmel, névelővel, kódszivárgás és szöveges hivatkozás nélkül
kod: SABLON_OSZTALYKAPU
tipus: feladat
fazis: folyamat
munka: folyamat
modell: opus
sav: SYSTEMS
allapot: lezarva
ag: claude/f275-sablon-osztalykapu
alap: 9df15f24
merce_vakfolt: a kapu a sablonsor szövegét és a szintetikus kitöltést látja, a valós adatból kitöltött lapot nem; a tartalmi (nem alaktani) hibát, a kártya jelentésfáját (G6) és a pont-hozzárendelést (G11) nem fogja meg
szerkeszto_szava: „a teljes gyorsitásos verzió kell” (2026-12-07, chat az integrátoron át; a kérdés: „Elfogadod most a generátoros enyhe kör ajánlását?”)
ad: a sablontábla egyeztetési, névelő-, kódszivárgási és hivatkozási hibáit másodpercek alatt, lapgenerálás nélkül megfogja, minden jövőbeli lapra; az enyhe kör fajtánkénti kapuit kiváltja
kovetkezo: "lezárva"
olvas: [adat/lapgen_sablonok.tsv, adat/SEMA.md, eszkozok/lapgen/TERKEP.md, eszkozok/lapgen/szoveg.py, eszkozok/lapgen/nevelo.py, eszkozok/lapgen/alakosztaly.py, eszkozok/lapgen/hibafajta.py, naplok/S2S4_FELMERES_2026-12-07.md, naplok/GYORSITAS_VALASZ_FABLE_2026-12-07.md, naplok/GYORSITAS_VALASZ_KULSO_2026-12-07.md, naplok/F241_IRANYITAS.md]
ir: [eszkozok/sablon_osztalykapu.py, eszkozok/teszt_sablon_osztalykapu.py, adat/sablon_osztalykapu_ismert.tsv, adat/SEMA.md, .github/workflows/, naplok/F275_jelentes.md, dontesek/uj/f275-sablon-osztalykapu.md]
fugg: []
nem_fugg: [241, 292]
lezarva_osszegzes: "KU6-takarítás (2026-12-22): elkészült: PR #1081 (f2283daf3); .github/workflows/sablon_osztalykapu.yml; naplok/F275_jelentes.md; a D23-ban is használták (0190f823a). A brief és a FELADATOK.md állapotmezője elavult."
---

# F275_SABLON_OSZTALYKAPU_BRIEF.md — Sablontábla-osztálykapu lapgenerálás nélkül

*FELADATOK #275 · Modell: opus (medium) · v1 · 2026.12.07 · teljes szint (code-review, független ellenőr) · gép: helyi (lapgen nem fut)*

## 1. Cél
A szerkesztő 2026-12-07-én a gyorsított utat választotta az enyhébb (S2–S4) generátoros hibákra (`naplok/F241_IRANYITAS.md` D8, DT1083). A felmérés (`naplok/S2S4_FELMERES_2026-12-07.md` 2. pont) szerint a 62 nem prózai fajtából a G1 (szám-egyeztetés, 12 fajta), a G2 (névelő, 7), a G4 (belső azonosító az olvasói név helyén, 4) és a G5 (a mondat nem a kiírt táblához igazodik, 9), valamint a G3 hivatkozási fele osztályszinten, a sablontáblán megfogható: kb. 33 fajta. Ez a kapu ezeket egyszerre fogja meg, lapgenerálás nélkül, minden jövőbeli lapra. A kapu az enyhe kör előtt kész legyen: a gazda (VPS) a súlyos maradék után ezzel indul.

## 2. Hatókör
Benne:
- `eszkozok/sablon_osztalykapu.py`: az `adat/lapgen_sablonok.tsv` minden sorát a paraméterei típusából képzett próbaértékekkel kitölti (szám: 0, 1, 2, 5, 1000; lista: üres, egy-, többelemű; látható szó: magán- és mássalhangzós kezdet, héber szó, link), a lapgen saját sablonmotorján át (importálva, nem másolva; a motor helye: `eszkozok/lapgen/TERKEP.md`, újratérképezni tilos), és a kimeneten a meglévő hibafajta-kapukat futtatja (`SZAM_EGYEZTETES`, `NEVELO_SZAM`, `eszkozok/lapgen/hibafajta.py`). Mellé három statikus szabály: (a) változó mező előtt rögzített „a/az” nem állhat, csak a névelő-módosító (`{x|a}`); (b) Strong-szám és azonosító típusú paraméter nem jelenhet meg nyersen, csak a típus megjelenítőjén át; (c) oszlop-, tábla- és pontnév a mondatban szövegként nem állhat ott, ahol a lap ugyanazt állandóból írja ki (a G5 mért példái a felmérésben).
- A nullaelemes és egyelemes változat hiánya (G1): ha a sor számot vagy listát kap, és nincs egy-/nullaelemes változata, a kapu jelez (a `leltar_hiany` oszlop jelzését használd, ha megvan).
- `adat/sablon_osztalykapu_ismert.tsv`: a mai bukások listája (sorkulcs, szabály, ok), amely csak fogyhat: új bukás bukik, a lista sora törlődik, ha a hiba eltűnt. **A fájlnév nem kezdődhet `adat/lapgen_`-nel** (a `push_elott.py` `LAP_KOD` mintája különben a 18 perces lapgen-tesztsort kérné). SEMA-sor az `adat/SEMA.md`-ben.
- Bekötés: a CI-be (a változott fájltól függetlenül, másodpercek), és teszt a `teszt_sablon_osztalykapu.py`-ban, a hibás és a jó sorra is.
- A jelentésben fajtánként (HF-szám a felmérés táblájából): a kapu megfogja-e a mai élő helyet; ami nem, az miért nem.

Nincs benne: a sablontábla sorainak javítása (az a gazda enyhe köre, mintaív után, D7), a lapgen fájljainak módosítása (`eszkozok/lapgen/`, `adat/lapgen_*`: a VPS-en futó gazda fájljai; ha a motor importja nem megy módosítás nélkül, állj meg, és kérdezd az integrátort), a `push_elott.py` (az F276 köti be), a próza.

## 3. Lépések
1. Indulás: `git fetch origin`, a `naplok/F241_IRANYITAS.md` D8 az `origin/main`-ről; a motor és a két kapu helye a TERKEP.md-ből, célzott olvasással (Explore alágens).
2. Kitöltő és a két meglévő kapu a teljes táblán; a találatok mintavételes kézi átnézése (szabályonként legalább 10, vagy mind, ha kevesebb): valódi vagy zaj. A zajos szabályt szűkítsd, a szűkítést a jelentés indokolja.
3. A három statikus szabály; ismert-bukás lista; teszt; CI.
4. `python eszkozok/push_elott.py` (teljes kapu; lapgen-tesztsor nem futhat, ha mégis kéri, állj meg); jelentés `naplok/F275_jelentes.md`; PR; `/code-review`; független ellenőr (egy kör, `/elteres` szerint).

## 4. Elfogadási feltételek
- A kapu a teljes táblán (1106 sor) lefut, lapgenerálás nélkül, a helyi gépen 60 másodpercen belül (mért idővel a jelentésben).
- A felmérés G1, G2, G4, G5 fajtáinak mai élő helyeiből legalább a sablonsorból eredők a kapu találatai közt vagy az ismert-bukás listán vannak (fajtánként táblában; a kimaradó okkal).
- Minden szabályhoz van bukó és átmenő teszt; a CI zöld.
- A jelentés első sora: a szerkesztő szava és a mért lelet (hány sor, hány találat szabályonként, a minta valódi aránya).

## 5. Döntésnapló
- 2026-12-07 (szerkesztő, az integrátor közvetítésével): „a teljes gyorsitásos verzió kell” — a sablontábla-osztálykapu most, párhuzamosan (D8 2.).
- Tartalmi kérdés (mi számít hibának a lapon, a mondat szövege) az integrátorhoz megy `SendMessage`-dzsel; technikai kérdésben (szabály szűkítése, fájlszerkezet) a session dönt, és a jelentésbe írja.
