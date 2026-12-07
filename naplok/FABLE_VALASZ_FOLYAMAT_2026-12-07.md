Modell: Fable 5.2 (claude-fable-5-2)

# Tanácsadói válasz: folyamat vagy munka, csere vagy hosszú session (2026-12-07)

**Fő ajánlás: a szerepenkénti munkamegosztás jó, a szerepenkénti hosszú kontextus csak a generátor-gazdánál és a prózánál. A cserehatárt ne emeljük 600 ezerre: a csere a keret legfeljebb 13%-a, a folyamatrész 91%-a viszont az integrátor teljes működése, és azt a fordulók száma hajtja, nem a csere.**

*Proveniencia:* `scope=FOLYAMAT_VS_MUNKA_MERES_2026-12-07.md, naplok/218C_HALADAS_OKOK_2026-12-01.md, MUNKAMENET.md „Az integrátor munkarendje” és „Lépéshatári átadás”, naplok/F241_IRANYITAS.md D5–D9, IRANY.md „Így dolgozunk” | forras=kézi olvasás, a mérés számaiból kézi számolás | ts=2026-12-07`. Új mérés nem futott; ami lent becslés, az `manual`.

## 1. Mi a 40% oka

- **Mért:** a folyamat 200,1 egységéből 181,7 (91%) a 14 integrátor-session. Az „Integrátor-csere” a sessionök címe, nem a csere ára: ez az integrátor egész munkája.
- **Mért:** a csere saját ára kicsi. Az integrátorok betanulása 25,0 egység (a keret 5,0%-a, az integrátor 14%-a), a munka-sessionöké legfeljebb 39,0 (7,8%). A csere összesen legfeljebb 12,8%.
- **Becslés:** az integrátor maradék kb. 157 egységének fele-kétharmada (a keret 15–20%-a) a saját működése: sok kis forduló, amelyek mindegyike a teljes, átlagosan kb. 150 ezres kontextust újraolvassa. Egy „még fut” válasz ugyanannyiba kerül, mint egy döntés. Ha a várakozás alatt a gyorsítótár lejár, a forduló többszörös áron megy (nem igazolt, a keret számolási módja nem ismert).
- A fordulók száma és kiváltója nincs mérve; ez a hiányzó szám (4. pont).
- A 35,6% → 36,2% azt mutatja, hogy a 12-06-i szabály („nincs közvetítés”, merge alügynökön) a héten még nem hatott, vagy nem tartatik be.

## 2. Hosszú session 600 ezres határral

**Nem jobb, a keretben drágább.** A forduló ára a kontextus méretével arányos. A 300–600 ezres szakasz átlagos kontextusa 450 ezer, az első szakaszé 150 ezer: ugyanaz a munka háromszor annyiba kerül.

- **Becslés** az integrátorra: egy 300 ezres session 13,0 egység, ebből betanulás kb. 1,8. Folytatva 600 ezerig: 13,0 + 3 × 11,2 = kb. 47 egység, két 300 ezres session 26 helyett (+79%). Hét hosszú session a 14 rövid helyett kb. +140 egység, a keret kb. 28%-a.
- A hosszú session haszna nem keret, hanem megbízhatóság: nincs elveszett üzenet, kiesett tervpont (12-01: legalább 1 nap).
- Ezért szerepenként:
  - **generátor-gazda:** marad hosszú (D5), mert a kódismeret elvesztése mért kár; kevés, nagy fordulóval;
  - **próza:** motívumonként egy session, a 400 ezres lezárási szabállyal;
  - **integrátor:** marad 300 ezer és napi csere, kevesebb fordulóval;
  - **kapu, infrastruktúra:** rövid, feladatonkénti Sonnet-session, nincs megőrzendő tudás.

## 3. A három leghatásosabb lépés

| lépés | ár | várható haszon | kockázat |
|---|---|---|---|
| **1. Integrátor-fordulók kötegelése.** Az integrátort csak a szerkesztő szava és a session záró jelentése ébreszti; a session köztes üzenetet nem küld, a kérdés az irányító fájlba megy, az integrátor lépéshatáron olvassa. CI, merge, várakozás mindig alügynökön vagy háttérben. Gépi számláló: forduló kiváltó szerint. | 1–2 session-óra | a keret 8–12%-a (becslés: a fordulók harmada elmarad) | a gazda kérdése lassabban kap választ; a D9 kevesebb kérdést szül |
| **2. Kapuritkítás most (F276).** Teljes kapu PR-onként egyszer, a végső fejen; az elavult fejen futó teljes kapu gépileg leáll. | 2–3 session-óra, a brief kész | 150–250 perc VPS-várakozás 2,5 naponként (becslés: a 427 perc 35–60%-a); keretben 1–3% | köztes fejen átcsúszó hiba; a CI és a visszaesés-kapu marad |
| **3. Egy feladat = egy session.** A brief akkora, hogy 300 ezerbe férjen; a kódot és a nyers kimenetet alügynök viszi (D9), a szülő csak eredménysort kap; csere csak feladathatáron. | 1 session-óra (briefméret-ellenőrzés a befogadásnál) | a keret 3–4%-a (becslés: a betanulás 7,8% → 4–5%; F273: 3 helyett 2 session), kevesebb elveszett üzenet | nagyobb brief, nagyobb újramunka, ha félremegy |

Együtt a folyamatrész becsülten 40% → 27–30%.

## 4. Mit mérjünk két nap múlva

1. `keret_meres.py`, azonos módszerrel: az integrátor aránya (ma 36,2%; bevált: legfeljebb 30%), a munka aránya (ma 40,8%; bevált: legalább 47%).
2. **Új mérés:** integrátor-forduló session-enként, kiváltó szerint (szerkesztő, session-üzenet, saját eszközkör), és egység fordulónként. Ez dönti el az 1. pont becslését.
3. `gepsor.py naplo`: VPS-várakozás percben naponta (ma kb. 190 perc/nap; bevált: 100 alatt), az elavult fejen futó teljes kapuk száma (cél: 0).
4. Session feladatonként (cél: legfeljebb 1,5), az első commit előtti egység.
5. Elveszett üzenetek száma; a gazda kérdésének várakozási ideje (`var` → `valaszolt`).

**Döntési szabály:** ha az integrátor aránya nem esik legalább 5 százalékponttal, a baj szerkezeti. Akkor a következő lépés nem a cserehatár, hanem az, hogy az integrátor ne állandó session legyen, hanem naponta két-három kötegelt körre induljon.

## A javaslatsorok állapota (F255)

<!-- JAVASLAT-MUTATO -->
| # | javaslat | állapot |
| --- | --- | --- |
| 1 | Az integrátor kötegelve dolgozik: csak a szerkesztő szava és az eredményt hozó jelentés ébreszti, a várakozás alügynökön megy | DT-F276a |
| 2 | Kapuritkítás most: a teljes kapu PR-onként egyszer, az elavult fejen futó kapu gépileg leáll | #276 |
| 3 | Egy feladat = egy session: 300 ezerbe férő brief, kód és nyers kimenet alügynökön, csere feladathatáron | DT-F276a |
| 4 | Az integrátor cserehatára ne emelkedjen 600 ezerre; hosszú kontextus csak a gazdánál és a prózánál | DT-F276a |
| 5 | Mérés két nap múlva (integrátor-arány, munka-arány, VPS-várakozás, session feladatonként) és döntési szabály | DT-F276a |
<!-- /JAVASLAT-MUTATO -->
