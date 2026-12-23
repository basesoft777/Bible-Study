---
feladat: 278
cim: A generátoros S1-maradék hibafajtánként (241 Z20, 3. kör): a 2. tábla, a Kolofon-előtti tanútábla, az 5. és a 6. szakasz tíz súlyos helye
kod: S1MARADEK
tipus: feladat
allapot: lezarva
ag: claude/f278-s1-maradek
fazis: folyamat
munka: folyamat
modell: opus
sav: CONTENT
alap: 92d524e1
merce_vakfolt: a kész lapot néző kapuk és a lap újraolvasása csak a javított fajtákat mérik, más hibát nem; hogy a javítás más motívum lapján új hibát szül-e, azt a kapuk nem mérik, más motívumon csak jeleznek; a Z19 után megjelent új S1-hely kimarad, ha a 2. lépés mérése nem találja meg
szerkeszto_szava: „Igen, így” (2026-12-07, chat az integrátoron át)
ad: a Z19 tíz, ma is álló generátoros S1-helye (HF15, HF16, HF19, HF42–HF48) eltűnik a három lapról, mindegyik a kész lapot néző saját kapujával vagy generátortesztjével; az új vagy átfogalmazott lapmondat kód előtt mintaként jóváhagyott (D7)
kovetkezo: "lezárva"
olvas: [naplok/F267_hibafajtak.tsv, naplok/F267_olvasoi_talalatok.tsv, naplok/F241_IRANYITAS.md, naplok/F270_jelentes.md, eszkozok/lapgen/TERKEP.md, adat/lapgen_sablonok.tsv]
ir: [eszkozok/lapgen/, adat/lapgen_sablonok.tsv, eszkozok/lapgen/tesztek/, eszkozok/lapgen/TERKEP.md, eszkozok/lapgen_gyors_proba.py, naplok/F278_jelentes.md, naplok/F278_kerdes.md, adat/olvasoi_nevtabla.tsv, adat/sablon_osztalykapu_ismert.tsv, adat/lap_javitasok.tsv]
fugg: []
nem_fugg: [291, 292]
lezarva_osszegzes: "KU6-takarítás (2026-12-22): elkészült: PR #1104 (41ca0d452) beolvadt; naplok/F278_jelentes.md: 10/10 hely eltűnt. A brief és a FELADATOK.md állapotmezője elavult."
---

# A generátoros S1-maradék hibafajtánként (241 Z20, 3. kör)

*FELADATOK #278 · Modell: opus · v1 · 2026.12.07 · a #241 szál Z20 lépése, a súlyos maradék (`naplok/F241_IRANYITAS.md` D6 (1), D8 „A gazdának”; F241-K16 válasza: (a)) · alap: DT1053, DT1064, DT1080, DT1082 (D7), DT1084 (D9) · gép: VPS · a terv és az ellenőrzés opus (a gazda), a kódot a `vegrehajto-sonnet` írja; a független fájlokat érintő javítások párhuzamosan, csoportonként külön munkapéldányban (az F270 2. szakaszának menete) · minta: `F270_HIBAFAJTA2_BRIEF.md`, `naplok/F270_jelentes.md` · **becslés** (manual, nem mérés): az F270 2. szakaszának mért ára szerint (11 fajta, 2,2 munkaóra) kb. 2–2,5 munkaóra, és a D7-minta egy kérdés-köre.*

## 1. Cél

A Z19 alapmérésének (`naplok/F267_hibafajtak.tsv`) generátoros S1-fajtái közül az F269 és az F270 után a mai lapon (main fe8f6e03, a gazda gyors próbája: `~/.pardes/f274/uj2`) tíz hely áll még, tíz fajtában. A kör ezeket javítja, hibafajtánként, a kész lapot néző kapuval.

| fajta | forráskulcs | hely (Z19) | a hiba (a Z19 olvasója) | a mai lapon |
|---|---|---|---|---|
| HF15 | `d13.bent.miert` | I:139 | „egyes hivatkozások több verset fognak át” — a 20 hely mind egyetlen vers | áll |
| HF16 | `e2.ubs.nem_egyertelmu` | H:260 | a κατάρα (G2671) sorában az UBS-jelentés melléknév („átkozott; elátkozott”), ellentmond a sor „átok” jelentésének | áll |
| HF19 | (ismeretlen forrás; 1.2 tábla) | I:124 | „A szavak minden előfordulása | 204” — a kárá egymagában 680 versben áll; a szám együttes keresés, a címke félrevezető | áll |
| HF42 | `s5.hid.par` | I:1107 | „Ezek 15 ószövetségi versében …” — a szavak 16 versben állnak (13+2+1) | áll |
| HF43 | `s6.min.parok` | H:2568 | „**Külső megerősítés** (6 pár)” — 6 utalás, de 4 különböző helypár | áll |
| HF44 | `s9.tanu.bevezeto` | I:1455 | „görög, latin, szír, rabbinikus” — a táblában csak latin és görög tanú | áll |
| HF45 | `s9.tanu.bevezeto.kozepkori` | T:1114 | ugyanez a TEREMT-en (szír tanú nincs) | áll |
| HF46 | `s9.tanu.db` | H:3048 | „6 helyén 9 értelmező tanú” — a tábla 10-et sorol | áll |
| HF47 | `s9.usz.lxx` | I:1449 | a felsorolásból kimarad az 1Kir 18:24 (az 5. szakasz szerint ott is ἐπικαλέω) | áll |
| HF48 | `s9.usz.mit.reszben.szopar` | I:1449 | „azon 12 ószövetségi versében” — a szomszédos oszlop 14, az 5. szakasz 15 | áll |

(A HF17 `idezet:B09` az F270 HF-F270b javításával eltűnt. A HF05 és a HF18 `idezet:B18` a BDB-hivatkozás rossz könyvre oldása: adathiba, a D3 szerint nem a Z20-ban (N280).)

## 2. Hatókör

**Benne van:**
- a tíz fajta, fajtánként a kész lapot néző kapuval (`eszkozok/lapgen/hibafajta.py`), egy ismerten rossz és egy ismerten jó esettel; ahol a lap nem ad mérhető jegyet, generátorteszt (a jelentés vakfoltként sorolja);
- ha a javítás közös forráskulcson további helyet is megszüntet, az is számít, de nem cél;
- a menet közben talált, azonos területű hiba, adat is (D9 (1));
- a 2. lépés mérése a mai lapon: a Z19 olvasójának azon S1-találatai, amelyek a hibafajta-táblában nem kaptak S1-fajtát (pl. I:1435 `s9.cella.resz`, H:3056/3061 `s9.tanu.ki.kor`), ha ma is állnak: a jelentés sorolja őket; javítás csak az integrátor döntésével.

**Nincs benne:** az S2–S4 (az enyhe kör, D8, külön brief); a kézi próza (F273); az N280; a zajos kapuk szűkítése.

## 3. Lépések (⛔ a kötelező megállások)

1. Modell-ellenőrzés; az ág a friss `origin/main`-ből; a `naplok/F241_IRANYITAS.md` az `origin/main`-ből.
2. Alapvonal: gyors próba a main lapján a gép sorában, a kapuk a három lapon; a tíz hely mérése (és a fenti, fajta nélküli S1-találatoké).
3. Okkeresés fajtánként (a gazda, a modultérképből és a nyomból; párhuzamos olvasó alágensekkel), és a javítás terve. A független fájlokat érintő csoportok párhuzamosan (külön munkapéldány), a közös fájlt érintők sorban.
4. ⛔ **Mintaív (D7):** ha egy javítás új vagy átfogalmazott lapmondatot kér (az `adat/lapgen_sablonok.tsv` új sora, vagy meglévő sor szövegének változása), a mondat minden változata (egy-, több-, nullaelemes) a három lap egy-egy valódi, kitöltött példájával kérdésként megy (`naplok/F278_kerdes.md`, `F241-K<n>`, `var`; pusholva; a köröd záró üzenetének első mondata). Kód és sablonsor csak a jóváhagyás után. Ha csak a kitöltés változik, minta nem kell.
5. Kód (`vegrehajto-sonnet`), a gazda `git show --stat`-tal nézi; köztes push előtt `push_elott.py --gyors`.
6. Gyors próba a javított lapon: a tíz hely kapuja 0; a régi kapuk találata nem nő; a visszaesés-kapu a három lapon.
7. Zárás (D9 (3)): független ellenőr egyszer; a teljes `push_elott.py` PR-onként egyszer, a végső fejen (az elavult saját futás leáll); jelentés (`naplok/F278_jelentes.md`, első sor: `**A szerkesztő szava:** „Igen, így” — a mért eredmény: …`, a munkaidő a D4 szerint); PR; merge az integrátoré, a lapnézése után.

## 4. Elfogadási feltételek

- A tíz helyből egy sem áll a három lapon (a Z19 helylistáján és a kapuval mérve, számmal).
- Minden új kapu a main lapján bukik a Z19 helyén, a javított lapon 0; a tesztjében ismert rossz és ismert jó példa.
- A régi kapuk találata nem nő; a visszaesés-kapuban nincs indokolatlan romlás; a lapgen-tesztsorban nincs új bukás; a CI zöld.
- Új vagy átfogalmazott lapmondat csak D7-jóváhagyással (a kérdés és a válasz hivatkozása a jelentésben).
- A jelentés első sora a mért lelet; benne a fajtánkénti ár és a vakfolt.

## 5. Döntésnapló

- 2026-12-07, az integrátor (local_149610fb): F241-K16 válasza: (a) — előbb a generátoros S1-maradék, hibafajtánként, saját briefben és PR-ban; a briefet a gazda írja (`/befogad`), a befogadás jóváhagyása az integrátoré; az enyhe kör utána, külön briefben, az F275 kapujával.
- A tíz hely a Z19-tábla S1-fajtáiból (a `proza:*` és az F269/F270 által javított fajták nélkül), a mai lapon mérve (a gazda, 2026-12-07; `~/.pardes/f274/uj2`): technikai (DT920).
- 2026-12-07, az integrátor (local_149610fb): a befogadás mehet. Kikötések: (1) új vagy átfogalmazott lapmondat a D7 szerint kód előtt mintaként (`F241-K<n>`, a három lap valódi példájával, minden változatban); (2) a Z19 fajta nélküli S1-találatai (I:1435, H:3056/3061) csak mérés, javítás az integrátor jóváhagyásáig nem; (3) a HF05/HF18 (N280) kimarad; a jelentésben a kör munkaideje a D4 szerint.
- A befogadás a feladat ágán, külön befogadási PR nélkül (a gazda, technikai; D9: kevesebb darab; az F274 befogadási draftja a végrehajtási PR mellett fölösleges volt).
- 2026-12-07, a gazda (technikai): az `ir` mező a független ellenőr A2-pontja szerint bővült (`adat/olvasoi_nevtabla.tsv`); az `adat/forditasok.tsv`, az `eszkozok/ellenoriz.py` és az `eszkozok/teszt_f278_b.py` (a K18 (1) javítása és kapuja, D9) nem került bele, mert a #239 olvasásán át függési kört zárna (#239 ↔ #241 ↔ #270 ↔ #274 ↔ #278).
