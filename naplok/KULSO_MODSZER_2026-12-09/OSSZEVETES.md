<!-- proveniencia: scope=a generátor javítási módszere (F280 enyhe kör), a négy vélemény összevetése | forras=naplok/KULSO_MODSZER_2026-12-09/kerdes.md, fable_valasz.md, astra_valasz.md, codex_valasz.md, argon_valasz.md, naplo.tsv; szúrópróba: naplok/F270_jelentes.md 35., naplok/F278_jelentes.md 36., naplok/S2S4_FELMERES_2026-12-07.md 18., 65., adat/kiadasok.tsv, IRANY.md „Így dolgozunk”, DONTESEK.md DT1055/DT1111/DT1113 (origin/main e43de6aa); a gazda 2026-12-09-i mérése nem ellenőrzött | ts=2026-12-09 | modell=claude-opus-5-5 -->
# A javítási módszer: a négy vélemény összevetése (2026-12-09)

**Ajánlás:** A jelentett szám legyen egyetlen, gépileg a helylistából számolt, laponként csak fogyó látható hibahely-szám; a hátralévő generátoros javítás öt PR helyett kevesebb, nagyobb csomagban menjen, csomagonként egy teljes kapuval és egy ellenőrrel; a prózának címkézett tömb (főleg az `indoklas_kh` 102 helye) ne a sor végére kerüljön: a hozama most mérendő, és a szerkesztő döntésével előrevehető.

*Források: Fable 5.2 (a repót olvasta, tényeket ellenőrzött), GPT-6.2 Astra, GPT-5.3-Codex (OpenAI), Gemini 4 Argon (Google). A három külső modell költsége 0,60 USD (`naplo.tsv`). A szerkesztő mondata: „túl keveset javult”; „tarthatatlan hogy órákig tartó folyamatok során csak néhány hiba tűnik el, valahol rossz a módszer”. Javaslat, nem döntés.*

*A gazda mérése (2026-12-09, nem ellenőrzött): a G1+G9 kb. 3,8 óra (12-08 18:31 → 22:20), a lapon látható javított blokk 9/24/12 (TEREMT/HAMART/ISTENTISZT); a G2 után 5/11/6 blokk; a gyors próba száma a G2-vel nem változott. A blokk nem hely: a Fable a mintaív fejléceiből a G1+G9 hozamát legfeljebb 17 helyre becsli. A kettő egyeztetése az 1. lépés dolga.*

## Amiben mind egyetért
1. **A mérce rossz volt.** A szerkesztő elé a gyors próba összege ment (31→28, 103→102, 40→33), amely nem a látható hibahely; a brief saját mércéjét (a Z19 helylistáján, számmal) senki nem jelentette. A gyors próba csak őr marad.
2. **Egy kanonikus szám kell, gépileg:** a helylistából szkript számolja, lapra bontva, előtte → utána; nem a session beszámolója.
3. **Az ismert-lista nettó száma semmit nem mutat** (146 → 146 csere mellett); nem eredménymérce.
4. **A körítés aránytalan:** az okcsoportonkénti PR, teljes kapu és független ellenőr a hátralévő lépésekre túl drága; kevesebb, nagyobb csomag kell, a célzott tesztek és a gyors próba lépésenként, a teljes kapu a csomag végén.
5. **A hatókör kizárja a látható hibák nagyobb részét:** a „próza” tömb nem várhat a kör végéig változatlan kérdésként.
6. **A becsült hozamszám az első mérés nélkül találgatás;** pontos alapszám előbb kell.
7. **Az ANTROP névtábla-hiánya** (nyolc futás egy hiányra) külön, mellékszálon kezelendő; három vélemény szerint a bemeneti ellenőrzés egyszerre sorolja az összes hiányzó kulcsot.

## Ahol eltérnek
| Kérdés | Fable | Astra | Codex | Argon |
|---|---|---|---|---|
| Az első ok | a javítás tárgya (a látható hely fele egy adatmező) | a mérce | a mérce | a lépésméret és a körítés |
| Hány csomag a 3–7. lépésre | 2 (G4+G5+G7+G8; G6+G11+egyedi+adat) | 2 (meglévő kapus; G6/G11 saját kapuval) | 2 (3–5; 6–7) | 1 |
| Zajos detektor | csak ki az összegből | most nem; pozitív példával védve később | igen, 1 óra, nem blokkoló | csak ki az összegből (5 perc) |
| A próza ideje | párhuzamosan (`indoklas_kh`, B76) | hozam most mérve; előrevétel prioritásváltás | párhuzamos gyorssáv | az F280 után azonnal, kötelezően |
| Merge-kapu a számra | laponként csak fogyhat, a PR-sor egyezik | a CI írja a PR-sort; új hiba növeli; a javító nem törölhet helyet | „nincs nettó csökkenés = nincs merge” | a kapu bukik, ha nem csökken; az ismert-lista nem nőhet |
| Mikor zárul egy hely | fajtánként „javítva, ha…” feltétel | ha jóváhagyott alak áll a helyén; eltűnt horgony nem siker | — | helyenként szöveges minta |
| Független ellenőr | csomagonként; jelentés- és briefmező-tétel a linté | csomagonként | csomag végén | egyszer, a végén; adminisztratív elírás nem blokkol |
| Szerepek | nem fő ok | szerephiba: a javítótól független eredménymérés hiányzott | az integrátor szűk keresztmetszet | az integrátor nem állította meg a darabolást |
| Záró friss olvasás | igen | igen | — | — |
| Ár, hozam (becslés) | 8,5–11,5 óra, 145–160 hely | 7–15 óra; szám csak az 1. lépés után | 10–13 óra, 37–68 hely | 6–7,5 óra, ~200 hely (kettős számolással, l. 6.) |

## Az integrátor négy javaslatának sorsa
| Javaslat | Fable | Astra | Codex | Argon | Javasolt végső alak |
|---|---|---|---|---|---|
| 1. Új mérce: a PR első sora az eltűnt látható hely, lapra bontva | módosítva | igen | igen | módosítva | **Módosítva:** a számot szkript adja a Z19 helylistából (lap × forrásosztály), commitolt TSV-be; a CI veti össze a PR első sorával, laponként csak fogyhat; egy hely csak a jóváhagyott alak megjelenésével zárul, a horgony eltűnése nem siker. |
| 2. A két zajos detektor szűkítése (~1 óra) | nem most | nem | igen, nem blokkoló | nem | **Nem:** a két detektor kikerül az összesített számból; a szűkítés csak akkor, ha mérten blokkol, rögzített pozitív példákkal. |
| 3. A 3–7. lépés egy körben | módosítva (2 PR) | módosítva (2) | módosítva (2) | igen | **Módosítva:** két csomag, mindkettő egy ág, okcsoportonként egy commit, egy teljes kapu, egy ellenőr; a G6/G11 a másodikban, okuk előbb mérve. |
| 4. A próza utána, külön kérdés | nem | módosítva | módosítva | módosítva | **Módosítva:** nem „utána”: az `indoklas_kh` 102 helye a B76 úton, külön sessionben, párhuzamosan, a szerkesztő döntése után; a maradék 20 kézi prózahely külön kérdés marad. |

## A javasolt lépéssor
| # | Lépés | Ár (session-óra) | Várható eltűnő látható hely | Szám jellege | Szerkesztői döntés |
|---|---|---|---|---|---|
| 1 | A G2 lezárása; a helylista-számláló és CI-kapuja; a két zajos detektor ki az összegből; visszamérés alap → G1+G9 → G2, a gazda blokkszámaival egyeztetve | 1–2 | 0; a mai szám (Fable felső becslése ≤197, a G2 után ~187) | ár: becslés; a 214 élő hely (12-07) mért | nem; az integrátor dönti (szabályhiány gépi kapuval) |
| 2 | Az `indoklas_kh` olvasói alakjai a B76 táblában: 6 vázminta mintaíven, kb. 62 sor; a szókincs-kapu Strong-szám mintát is tilt; külön session, párhuzamosan | 2–3 | 89–94 (HAMART) | a 58+31+5 hely mért (12-07); az eltűnés becslés | **igen** (l. lent) |
| 3 | Csomag A: G4+G5+G7+G8 egy ágon, egy teljes kapuval, egy ellenőrrel | 2–4 | 39 | becslés (mintaív-fejlécek) | igen, ha az „egy lépés = egy kis PR” szabály (`IRANY.md` „Így dolgozunk”) módosul |
| 4 | Csomag B: G6+G11+egyedi+adatlépések; a G6 és G11 oka előbb mérve | 2,5–3,5 | 18–26 | becslés | nem (a csomagszabályt a 3. lépés dönti el) |
| 5 | Záró friss olvasás a három lapon; a számláló egyeztetése | 1–2 | 0; új helyet hozhat | — | nem |

Összesen kb. 8,5–14,5 session-óra (becslés), kb. 146–159 eltűnő hely (becslés); marad kb. 30–40, köztük a 20 kézi prózahely és az S1 `idezet:B18` 4 helye. A 2. és a 3–4. lépés párhuzamosan két szál; a G2 lezárásáig a 2. lépés indulhat, a 3. nem.

**A szerkesztő döntését kérő pontok (nem itt dől el):**
- **A B76-sorok és a kiadott lap.** A HAMART-001 kiadott lap (2. kiadás, 2026.11.12, `adat/kiadasok.tsv`), az ISTENTISZT-001 is (1. kiadás); a TEREMT-001 nem. A 2. lépés olvasói alakjai a HAMART következő kiadásában jelennének meg. Érinti-e ez a kiadott lapot olyan módon, amely lapkiadási (C5) döntést kér, és a fagyasztott motívumok közül egyet sem érint-e: a szerkesztő kérdése.
- **„Egy kézben” készülő szöveg-e** a kb. 62 B76-sor (a próza egy modellel, egy kézben szabálya), vagy adatréteg-javítótábla. Előzmény: a DT1055, DT1111 és DT1113 B76-sorai az integrátor felhatalmazott döntésével mentek; a `jeloltek.tsv` maga nem íródik át (SEMA 2.74, D13 (b)).
- **A próza előrevétele** prioritásváltás a DT1053 rendjéhez képest (Astra).
- **A kis PR szabálya** (`IRANY.md` „Így dolgozunk”: „Egy lépés = egy kis PR”) a 3–4. lépés csomagjaihoz módosul.

## A kérdés pontatlan tényei (a Fable szerint)
- „Gyors próba kb. 12 perc”: mérve 106,9 mp (`F270_jelentes.md` 35.) és 127 mp (`F278_jelentes.md` 36.); szúrópróbával igazolva.
- „A próza 122 enyhe helye”: ebből 102 az `adat/jeloltek.tsv` indoklás-mezője (adatréteg, B04), nem kézi forráspróza; a 122 a 12-07-i felmérésben szúrópróbával igazolva (`S2S4_FELMERES_2026-12-07.md` 18., 65.).
- „15 ki, 15 be”: kulcs és szabály szerint igaz, de ugyanarra a diffre a D12 26/26-ot, a commit 16/16-ot ír.
- Az ismert-lista nettó 146 → 146 mögött a valódi sorok 82 → 68-ra fogytak, a zajsorok 46 → 61-re nőttek.
- „38 tétel (61 sablonsor)”: a mintaív 39 számozott tételt és 38 jóváhagyandó mondatot ír; a 61 csak a K23-sorban áll.
- A G2 állapota nem ellenőrizhető (az ág nincs az `origin`-on).

A vélemények pontatlanságai (szúrópróba): az Argon a 59 HAMART Strong-szám-hibát a 122 prózahely mellé adja, holott a 122-ben benne van (HF49, 58 hely), ezért ~200 helye kettős számolás (az Astra ezt kifejezetten tiltja); az Argon szerint a DT1064 kizárja a független ellenőrt, de az csak a Z16-ra szól, az `IRANY.md` „Így dolgozunk” szerint generátornál nehéz kör jár ellenőrrel (DT919); az Argon a gyors próbát 12 percnek veszi a kérdés nyomán.

## Javaslatok állapota

<!-- JAVASLAT-MUTATO -->
| # | javaslat | állapot |
| --- | --- | --- |
| 1 | a lapon látható hibahelyek gépileg számolt, laponként csak fogyó száma (CI-kapuval); a két zajos detektor ki az összegből | DT-F241y |
| 2 | az indoklás-mező (`indoklas_kh`) olvasói alakjai a B76 táblában, párhuzamos sessionben | DT-F241y |
| 3 | A csomag: G4+G5+G7+G8 egy PR-ban, egy teljes kapuval, egy ellenőrrel | DT-F241y |
| 4 | B csomag: G6+G11+egyedi+adat, a G6 és G11 oka előbb mérve | DT-F241y |
| 5 | záró friss olvasás a három lapon | DT-F241y |
<!-- /JAVASLAT-MUTATO -->
