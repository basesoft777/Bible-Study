# F285 — a B csomag jelentése (a küszöb alatt, DT-F285d szerint bemegy)

**A szerkesztő szava:** „A javaslat szerint megyünk tovább. Te készítesz el minden feladat briefet. És inditod el őket. Párhozamosan ha lehetséges.” — a mért eredmény: a B csomag a javaslat szerint, egy menetben ment (G7, G11, G6, egyedi 9.1–9.6, HF127, HF128); a három lap élő hibahelye 77 → 73, további 10 javított hely a mércén nem látszik (F286).

**Mért lelet (F282 helyszám, a csomag saját alapjához, D13): T/H/I élő 18/46/13 → 16/45/12 az ág fején, 77 → 73: 4 hely igazoltan eltűnt (a küszöb 20, F241-K30) — ⛔ F241-K32; a válasz (DT-F285d, a szerkesztő: „Igen, menjen be”): a PR megnyílik, a 10 nem látott hely az F286 olvasójáé.** A javított, de a mércén nem látszó hely 10 (lent, 2.), velük is 14 < 20. Javítókör: 0 (független ellenőr nincs, DT-F285c); teljes kapu: nem futott (a PR előtt nem fut, DT-F285c 2. kiegészítés).

`scope=TEREMT-001, HAMART-001, ISTENTISZT-001 (TUDOMANYOS), az F282 helylistája (294 hely) | forras=eszkozok/lapgen_helyszam.py --hely-tsv a két gyors próbán: alap ~/.pardes/f285/alap (22fde53a, a #1151 merge-e utáni main, külön munkafa), vége ~/.pardes/f285/vege (2ddf8cae, külön munkafa); az ág fejének (b7390454) száma a vége mínusz a visszavett HF133-hely (H:3052) | ts=2026-12-09T19:05`

*A 241-es tervező gazda 6 (claude-opus-5-5, VPS) írta. Kód: a gazda maga (DT-F285c). Falióra: 18:12 (az F284 merge-e) → 19:10.*

## 1. Helyszám laponként

| lap | alap | vége (2ddf8cae) | ág feje (b7390454) | igazoltan eltűnt |
|---|---|---|---|---|
| TEREMT-001 | 18 | 16 | 16 | T:223 (G11 8.2), T:768 (G11 8.1) |
| HAMART-001 | 46 | 44 | 45 | H:1076 (HF128); a H:3052 (HF133) a vége-próbán eltűnt, az ágon visszavéve (C5, lent) |
| ISTENTISZT-001 | 13 | 12 | 12 | I:563 (HF127); az I:1565 (`proza:valtozas`) „nem igazolt”, nem számít (F241-K27) |
| **összesen** | **77** | **72** | **73** | **4** |

A gyors próba hibafajta-kapuja mindkét fejen 3/6/7 találat (az alapon is: nem új).

## 2. Javított, de a mérce nem látja (10 hely)

A `lapgen_helyszam.py` akkor mond „élő”-t, ha a kulcs a nyomban áll **és az F267-idézet szó szerint a lapon van**. Ezeknél a javítás a mondat körül történt, az idézett szöveg változatlanul a lapon maradt (a régi → új: `naplok/F285_mondatlista.md`):

| hely | fajta | az F267-idézet | mi változott |
|---|---|---|---|
| T:1315, T:1317, T:1329, H:3260 | G7 (HF58, HF69, HF120) | a licenc-mondat szó szerint | a mondat a licencadó címkéje alatt, bevezető sorral; az lxx-morph két mondata egy sorban (a HF120 ismétlése megszűnt) |
| T:762 | G6 (HF78) | „- **1.** mélység, …” | a 2–5. pont is félkövér (a G11-gyel: a pontok biztos hozzárendelésűek) |
| I:659, I:795 | G6 (HF77, HF79) | „Qal 1.a …”, „2.a rendszerint személyé” | a hiányzó szülőpont (Qal 1, Qal 2, Qal 4; 2.) külön meghatározás nélküli sorként; a fa szintjei helyesek |
| H:1267, H:1269, H:1271 | 9.1 (HF54) | „1 helyen több” | „1 helyen több lehetséges jelentés” |

A 9.4 (HF119, T:1226) a 12. szakasz mondatát javította; a Kolofon sora a mintaív szerint változatlan, ezért a hely a mércén élő marad.

## 3. Nem javult (ok és sors)

| hely | fajta | ok (mérve) | sors |
|---|---|---|---|
| H:1788 | G6 HF76 | nem a mintaív szerinti ok: a generált `adat/bdb_szakaszok.tsv` szegmentálója a Hiph'il alaktani „1. egyes szám”, „2. hímnemű többes szám” jelét pontjelnek olvasta (H7843 sorszám 8–9) | F241-K34 (1) |
| I:1435 | 9.7 HF86 | a kért alak a meglévő sorokból nem áll össze (a szokásos-mondatok ponttal zárulnak, önálló „Septuaginta:” kezdettel); új sorváltozat kellene; a kárá cellájában három görög szó | F241-K33 |
| T:1124 | G10 HF132 | a műcímek nyelve (magyar / latin / angol) tartalmi szabály, a mintaív nem adja | F241-K34 (2) |
| H:3052 | G10 HF133 | a „(2nd éd.)” törlése a `adat/visszhang_tanuk.tsv`-ben a kiadott HAMART-lapot (lexikon/, régi generátor) új kiadás nélkül változtatná: `generalt_nezetek.py --ir --id HAMART-001` kilépés 2 (a main táblájával 0) → visszavéve (C5) | F241-K34 (3) |
| H:263 | HF63 | a saját szavú tematikus sornak nincs jelentés-tokenje (a „Jelentés (a szó)” cella csak a tematikus mondatot kaphatja); a token építése nagyobb, kódban nem mért változás | lelet, F286 |
| H:1147, I:555 | HF56 | a Thayer-szócikk tagolása (B14) a generált szakasztáblából jön; nem vizsgáltam | lelet, F286 |
| H:2042 | HF82 | a „[…]” szándékos jelölés (L8-D3: a DictBDB-ből kiesett arab szó helye); a szó visszaállítása az N252 | N252 |
| H:2190, H:2199 | HF95 | a generált `adat/szoto/karoli_szotari_alak.tsv` („elveszessek” → önmaga, `lexikon`); javítás csak a kivételtáblában + újragenerálással, minden lapot érinthet (K31 (3)) | lelet, F286 |
| I:922 | HF116 | a kiejtés a B12 táblákon át egy másik lemmaalakból („ἐπικαλέομαι”) képződik; generátor vagy adat, gépileg nem dőlt el | lelet, F286 (K31) |
| D14: 23 indoklás-mező-hely (T 7, H 13, I 3) | — | egyik sem a B csomag okcsoportja (névelő, ismétlés, csonka folytatás, belső megjegyzés, Strong-szám az indoklásban) | F241-K34 (4) |
| K18 (3) | a tanúk „kor” oszlopa | forrásolt évszázad kell soronként (külső forrás), nem a mintaív 10. tétele | F241-K34 (5) |

## 4. Az adatállítás-kapu (DT-F285b) lefedettsége

`szamitas/vizsgalat.adatallitas` (grep `adatallitas(`): (1) a K29-kapu (`kereszthiv._forras_kapu`, 6. szakasz); (2) G7: a megjelölés-mondat címkéje ugyanaz minden hordozó forrásnál (`kolofon._cimke_kapu`), hiányzó címkénél a generátor megáll; (3) G11 8.2: a „két helyen más-más jelentéspontot ad” mondat csak pontosan két idéző pontnál áll (`szotari_gerinc._ketesseg`), máskor KapuHiba. A G6 szülősora meglévő mondat (`kulon`), adatot nem állít; a félkövér a meglévő szabályból jön.

## 5. A menet és a technikai döntések (DT920)

- **Mechanikus besorolás** a gazdáé (az integrátor technikai döntése, 2026-12-09): a jelentés sorolja.
- **Gyors próba kétszer** (az alap és a vége; az integrátor technikai döntése): okcsoportonként célzott tesztek; a TEREMT/HAMART/ISTENTISZT lapot a fejlesztés közben egy folyamatban generáltam célzott ellenőrzésre (nem gyors próba, nem a gépsorban).
- **G7 sorbeli elválasztó:** a mintaív két példája szerint (ponttal záruló mondat után szóköz, más után „ · ”), két sablonsorral (`kolofon.megjeloles.folytatas.*`).
- **G7 rend:** a saját mondatú források (LSJ, TWOT, tW) sorai elöl, változatlanul; utánuk a bevezető és a licencadói sorok, az első előfordulás rendjében.
- **9.5:** új fok (`Fok.MIND`, `konfig.FOKOK` 1,0) — a mintaív T:734 helyén túl a T:849 és az I:626 is „minden helyén” (a mért arány 1,0).
- **HF127:** `adat/szotar_hu_javitas.tsv` egy sora (Thayer G1941 sz7); olvasói: a lapgen és a nyersjel-ellenőrzők; az olvasó-szerver nem olvassa.

## 6. Kapuk

- célzott tesztek az ág fején (b7390454): `teszt_f285`, `teszt_kartya`, `teszt_kolofon`, `teszt_szerkezet`, `teszt_elofordulas`, `teszt_szotari_karoli`, `teszt_szocikkek`, `teszt_dontesi_ut`, `teszt_szotar_javitas`, `teszt_s9_hatastortenet`, `teszt_sablontabla`: 242 teszt, OK (594 mp); `teszt_kereszthiv` (az F285.0 után): OK;
- `sablon_osztalykapu.py --kapu`: új 0, elavult 0 (a `d13.bent.miert.egyverses SZAM_VALTOZAT` ismert sor a 9.6-tal eltűnt, törölve), jóváhagyás nélküli új sor 0;
- `kis_kapuk.py --alap origin/main`: 0 HIBA; `lapgen_terkep.py --ellenoriz`: naprakész;
- `push_elott.py --gyors` és a GitHub CI: nem futott (⛔, PR nincs);
- kiadott HAMART-lap: az ág fején változatlan (a HF133 visszavéve).

## 7. Munkaidő (D4)

| nap | idő | tartalom |
|---|---|---|
| 2026-12-09 | 17:20–18:12 | indulás, olvasás, K30–K31, a menet döntései (várakozás az F284-re) |
| 2026-12-09 | 18:12–19:10 | alap, F285.0–F285.2, vége-próba, mérés, C5-próba, jelentés |
