# A BDB-kiadvány — állás, a szerkesztő szavai, nyitott döntések

*Élő állapotfájl; gazdája az integrátor (bármelyik). Indult 2026-11-30, az integrátor local_2802426e. A szerkesztő kérése (2026-11-30): „a bdb -val kapcsolatos felmérés is maradjon meg valahol ha ez az integrátor megszünne”. Az `IRANY.md` „Bevétel” sora ide mutat. Frissítés: minden új szerkesztői szó és döntés ugyanabban a menetben ide kerül.*

## 1. A cél

A szerkesztő (2026-11-30): „bevételi forrásra van szükségem , ha kevés nem baj, Mit értékesithetünk most? Szerkesztett bdb-t?”

## 2. A felmérések (a repóban)

| Fájl | PR | Mit mond |
|---|---|---|
| `naplok/BDB_ELADHATOSAG_FELMERES_2026-11-30.md` | #895 | A magyar BDB 8 099 Strong-száma mind lefordítva (29 902 sor); négy akadály: licenc, L7, L8, gépi fordítás; méret kb. 2 030 A4 / 3 600 A5 oldal; 6. pont: angol, könyvenkénti szelet. |
| `naplok/BDB_KIADVANY_TOBBLET_2026-11-30.md` | #900 | Könyvenkénti BDB-szelet ma nincs; a 17% tagolatlan sor a BDB saját tagolatlansága (nincs mit javítani); a verssorrendes, ritka szavas (< 50) kötetben a mai adat a vers-szavak 93–97%-ához pontos jelentéspontot ad (Jónás 20 A5 oldal, szöveggel 27; Zsoltárok 368 / 591); a versszintű LXX-párok 89,8%-a zaj (a Macula szóillesztése kell); 15 ötletes rangsor; kirakat-jelöltek. A #895 Jónás-becslése (82 oldal) túl optimista volt. |
| `naplok/TARHELY_ELOFIZETES_VPS_NELKUL_2026-11-30.md` | #902 | Tárhely és előfizetés VPS nélkül; a szerkesztő döntése után a VPS marad (lent). |

## 3. Eldöntve (a szerkesztő szava szó szerint)

| Döntés | Szám | A szerkesztő szava |
|---|---|---|
| A BDB közkincs, a Wong-féle digitális réteg nem szerkesztett anyag: a licenc tisztázott | DT966 | „Szerintem a BDB közkincs. Ezért a licensu tisztázot. A wong teljesebb de az sem plusz betoldás. Tehát nem szerkesztett anyag.” |
| A gépi fordítást a kiadványon nem jelöljük | DT967 | „nem kell jelölni” |
| Mellékállású egyéni vállalkozás, saját könyveléssel | DT968 | „mellékállás”; „mellékállásban nincs plusz költség ha a könyvelés magam végzem” |
| A kiesett arab/etióp (és más sémi) szavak javítása most | DT969 | „javitsuk” |
| Angol kiadvány is, olvasóbarát szeleteléssel | — (irány) | „szerintem angolnak is van alapja , olvasóbarát szeleteléssel” |
| A rangsor két tengelye; előny a meglévő munkára épülőnek | — (irány) | „értéknövelés szerint rendezzük majd őket / de munkaigény szerint is - előnyben az ami már meglévő elvégzet munkára épül.” |
| Külön digitális termék és az olvasó kiegészíti egymást | — (irány) | „persze lehet külön digitális termék / csak az interaktivitás elvész - de az előny jobban mutat / amit az olvasó adhat” |
| A kirakat NEM a szó-lap; kiindulás a szakasz-nézet | DT971 (e fájl ága) | „látszik az előny / ha nem nagyon aprozódik szét - de szerintem ez nem a szó-lap”; „igen, ilyesmire gondoltam, de jöhet más terv , de biztós nem a szó nézet a kirakat” |
| A tanulmányozó maga az olvasó; külön prototípus nincs; sorrend: generátor → alap olvasó (Károli-szöveggel) → szakasz-nézet → fizetős réteg | DT972 (e fájl ága) | „én a tanulmányozó alatt is az olvasót értem”; „akkor ez ismét plusz munka lenne, nem is tudom mire ülne rá ha nincs azt alap olvasó károli szöveggel” |
| A VPS marad (DT127/DT129), elé ingyenes Cloudflare-gyorsítótár | DT974 | „de a vps sokkal nagyobb szabadságot ad, és nem is óriási költség”; „Igen, maradjon” |
| A teljes verssorrendes kötet a termék (minden szó: jelentés magyarul, Károli-pár, LXX); az ismétlés köztes: a szó teljes bejegyzése az első előfordulásnál, a későbbi fejezetekben rövid sor visszautalással | DT976 (e fájl ága) | „legyen a köztes megoldás, a teljes a termék”; „de nem akarok mutatónak egy teljes könyvet odaadni / és ne legyen két változat”. Egy változat van, tömör kiadás nincs; az ingyenes minta egy részlet (pl. Jónás 1), nem egész könyv. |
| Fizetés (F1–F5) és angol/amerikai eladás (K1–K6): a javaslat szerint (5. pont); a K2–K4 külső lépése és fizetős tanácsadása előtt külön szó kell | DT978, DT979 (e fájl ága) | „Igen, javaslat szerint” (mindkettőre, a kérdésdobozban) |
| A PDF-kötet védelme: személyre szóló vízjel (a vevő neve és a rendelésszám minden oldalon, rejtett azonosító a metaadatban; a név az adatkezelési tájékoztatóba) + lejáró letöltési link (72 óra, legfeljebb 3 letöltés, a Stripe-fizetés után); jelszó/másolástiltás és DRM nem; +2–3 session-óra | DT1086 (e fájl ága) | „Igen, így írd be” |
| A PDF-kötet egyelőre nem készül; a DT1086 (védelem) vele szünetel, a verssorrendes tartalom (DT976) ezzel nem vész el | DT-F241ic (e fájl ága: `claude/integrator-5ab5a3dd-pdf`) | „egyenlőre elvetem a pdf-et” |

## 4. Fut

- **F240.L8** (session local_22ec8a64, ág `claude/f240-l8-*`): a DictBDB.json-ból minden arab, szír és etióp írás hiányzik — 3 742 előfordulás 2 277 szócikkben, a magyarban 1 025 sor árva írásjellel; további 163 hely (arámi, szamaritánus, perzsa, mandeus, újszír). Integrátori döntés: most jelölő („arab […]”) gépi kapuval; utána visszaállítás a Sefariából, előbb 20 szócikkes pilot (elérés, illeszthetőség, költség). Ugyanitt a licencek.tsv BDB-sora a DT966 szerint.
- **F240.L8 állapota:** PR #904 — angolul 3 627 jelöletlen hely → 0, a magyarban 918 árva írásjeles sor → 0; a kiadott HAMART-001 lapon lapjavításként (integrátori döntés, D3), a régi/új sor a szerkesztő végső átnézésére. **Bent (2026-11-30):** a szerkesztő kérdése: „de ezeket most javaitjuk nem?”; a válasz: most jelölő, a szavak visszaállítása a Sefaria-pilot után; a szerkesztő szava: „Igen, most mehet”.
- **Nyers jelek a szótári szövegben** (a 218c nyersjel-kapu lelete, 2026-11-30): a BDB **888 / 8 090** szócikkében nyers jel áll — páratlan zárójel 723, „,;” 224 (egy szócikkben több típus is lehet); a teljes verssorrendes kötet előtt javítandó, a Thayer 849 szócikkével egy eszközzel (`naplok/THAYER_KIADVANY_ALLAPOT.md` 4. (d)).
  - **Javítás (F0.70, 2026-11-30; mérés `eszkozok/nyersjel_meres.py`, proveniencia: `scope=BDB+Thayer | forras=eszkozok/nyersjel_meres.py | ts=2026-11-30`):** a BDB hibás szócikke **888 → 70** / 8 090; „,;” 224 → **0**; páratlan zárójel 723 → **70** (a forrásban is 62, csak a fordításban 8). A páratlan zárójelet Batch-kör javította (a modell a beszúrás/törlés helyét mondta, a gép ellenőrizte; nem emberi olvasat); a javítás az `adat/szotar_hu_javitas.tsv`-ben (B78) áll, a forrás- és a fordítássor nem íródik át. A 70 maradék listája: `naplok/F070_nyersjel_maradek.tsv`.
  - **F0.81 C (2026-12-01; proveniencia: `scope=BDB+Thayer | forras=eszkozok/nyersjel_meres.py | ts=2026-12-01`):** az F0.70 Batch-zárójeljavítás 1 529 sorából 1 440 visszavonva (a mintaolvasás szerint 35% rossz; DT995: a beszúrt „)” csak gépi igazolással marad, 89 sor marad); ezért a BDB hibás szócikke **70 → 610** / 8 090 (páratlan zárójel 610: a forrásban is 591, csak a fordításban 19; `[ET]`, „,;”, tapadás 0). A nyersjel-plafon BDB 610 / Thayer 486; a maradék a forrás állapota (N255). Jelentés: `naplok/F0.81_C_jelentes.md`. A B-rész (L8 25 sora, árva írásjelek, Sefaria-pilot, `bdb_szakaszok.tsv` 283 könyvneve, L7, O82) folyamatban: `naplok/F0.81_B_jelentes.md`.
- **Kész:** #902 (tárhely és előfizetés; VPS marad; Revolut Business: 1% + 80 Ft, van előfizetés-API, de egyéni vállalkozó Business-fiókja kérdéses; a Pro fiók a 11-04-i jegyzet szerint nem terhel automatikusan), #905 (a teljes kötet oldalszáma: Jónás 100 A5, Zsoltárok 1 068 egyszeri bejegyzéssel).

## 5. Nyitott döntések (a szerkesztőé) és az integrátor javaslata

A #900 11 pontja (a teljes szöveg a fájl végén):

| # | Kérdés | Javaslat |
|---|---|---|
| 1 | Első termék | A teljes kötet a termék (DT976); nyitott: melyik könyv és nyelv elsőként — javaslat: magyar Jónás (kb. 100 A5) |
| 2 | Kirakat | Szakasz-nézet, Jónás 1 ingyenes mintaoldal (a DT971 szerint) |
| 3 | Statikus csomag vagy olvasó | Az olvasó része, a sorrend szerint (DT972) |
| 4 | Ritka-szó küszöb | 50 |
| 5 | Bibliaszöveg a kötetben | Magyarban héber + Károli; angolban BSB (CC0) a KJV helyett |
| 6 | Ismétlés | ELDÖNTVE (DT976): köztes — teljes bejegyzés egyszer, a későbbi fejezetekben rövid visszautaló sor |
| 7 | Közelítő bejegyzés | Igen, jelölve |
| 8 | „Minden előfordulás jelentésponthoz” (110–150 USD) | A kötethez nem; a kirakat építésekor 1–2 USD-s próba |
| 9 | További ötletek | Héber alapszókincs (300 szó, kb. 180 A5) elsőként |
| 10 | Intézményi licenc | Az első termék után |
| 11 | Magyar versenytárs (Egeresi 2022) | Könyvtári adatból, külső megkeresés nélkül |

A #902 nyitott pontjai (a VPS-döntés után) és az integrátor javaslata (local_e2c29571, 2026-11-30 este):

| # | Kérdés | Javaslat | Állás |
|---|---|---|---|
| F1 | Fizetés közvetlenül (Stripe) vagy viszonteladóval (Paddle) | Közvetlen Stripe; a Paddle csak az angol kiadás külföldi vevőinek jöhet szóba | **eldöntve, javaslat szerint** (DT978, 2026-11-30: „Igen, javaslat szerint”) |
| F2 | A Revolut szerepe | Csak párhuzamos tisztázás (Business fiók egyéni vállalkozónak?); a döntés addig a Stripe | **eldöntve, javaslat szerint** (DT978, 2026-11-30: „Igen, javaslat szerint”); a Pro-n nincs előfizetés: a szerkesztő: „nem érhető el , ez már volt tisztázva” |
| F3 | Belépés | Clerk ingyenes csomag (e-mail-link, 50 000 havi felhasználóig); alternatíva: saját e-mail-link a VPS-en | **eldöntve, javaslat szerint** (DT978, 2026-11-30: „Igen, javaslat szerint”); korábban: a szerkesztő: „mi ez a clerk?”, megválaszolva |
| F4 | Számlázó | Számlázz.hu (kis forgalomnál olcsóbb, a NAV-bejelentést kifejezetten vállalja) | **eldöntve, javaslat szerint** (DT978, 2026-11-30: „Igen, javaslat szerint”); a Billingót megnéztük (lent) |
| F5 | Induló ár | Az első termékkel együtt | **eldöntve, javaslat szerint** (DT978, 2026-11-30: „Igen, javaslat szerint”) |

Nexi (2026-12-02, `naplok/FIZETES_NEXI_FELMERES_2026-12-02.md`, #984): **Döntés (a szerkesztő, 2026-12-02, szó szerint): „Igen, marad a Stripe”.** A Nexi elengedve; a DT978/DT979 változatlan.

**Billingo** (a szerkesztő: „népszerű, meg kellene nézni akkor mit tud”; webes felmérés, 2026-11-30, fiók nélkül): az API-s számlázás minden csomagban külön díjas kiegészítő; az API tud számlát, sztornót, kiküldést, PDF-et, külföldi partnert, 36 pénznemet, AAM-jelölést, díjbekérőt; NAV-szinkron minden csomagban (az API-számla automatikus bejelentését hivatalos szöveg nem mondja ki); webhook és beépített Stripe-összekötés nincs (a Számlázz.hu-nál sincs). Havi nettó, Basic + API-kiegészítő: 50 számla 4 080 Ft (Számlázz.hu Agent 2 690), 500 számla 7 680 Ft (Számlázz.hu 9 990). Forrás: billingo.hu/arak, billingo.hu/szolgaltatasok/api, api.swaggerhub.com/apis/Billingo/Billingo/3.0.14 (ts=2026-11-30). Ebből: 50 számla/hó alatt a Számlázz.hu olcsóbb, 51 fölött a Billingo [számítás, a sávhatárok szerint].

**Külföldi vevők** (a szerkesztő kérdése: „mi a helyzet a külföldi vevőkkel?”; forrás: `naplok/kutatas_2026-10-27/jelentesek/Tamogatoi_es_elofizetesi_adoterhek.md` 51–55. sor): EU-s magánvevő 10 000 EUR/év együttes határ alatt a magyar szabály (az alanyi mentesség is), fölötte OSS; EU-s intézmény fordított adózás, közösségi adószám kell [könyvelő]; Szerbia az első eladástól regisztráció. EU-n kívül (UK, USA): a felmérés kész (#908, `naplok/KULFOLDI_ELADAS_UK_USA_TERV_2026-11-30.md`; a szerkesztő: „már most tervezzük be az amerikai / angol eladás - tehát a lehetőségnek / tervnek késznek kell lennie”).

**Az angol/amerikai eladás nyitott döntései** (a #908 7. pontja; a szerkesztőé):

| # | Kérdés | Javaslat | Állás |
|---|---|---|---|
| K1 | UK/US vevő: viszonteladó (MoR) vagy közvetlen eladás saját UK- és amerikai regisztrációval | MoR: Stripe Managed Payments, tartaléknak Paddle (kb. 8–12% összdíj; 15 USD-s kötet ≈ 1,26 USD, 6 USD/hó ≈ 0,70 USD) | **eldöntve, javaslat szerint** (DT979, 2026-11-30: „Igen, javaslat szerint”) |
| K2 | Stripe-kérdés: elfogadja-e a mellékállású EV-t és a szótár-előfizetést; USD→HUF kifizetés | Igen, a fiók megnyitásakor; Paddle csak elutasítás után | **eldöntve, javaslat szerint** (DT979, 2026-11-30: „Igen, javaslat szerint”); a fióknyitás külső közlés: előtte a szerkesztő külön szava |
| K3 | Magyar könyvelői vélemény a MoR-bevétel könyveléséről és NAV-jelentéséről | Igen, az első angol eladás előtt (hivatalos forrás nincs: a terv gyenge pontja) | **eldöntve, javaslat szerint** (DT979, 2026-11-30: „Igen, javaslat szerint”) |
| K4 | Amerikai adótanácsadói vélemény (W-8BEN, forrásolás; a HU–US egyezmény 2024 óta nem él) | Igen, egyszer, az első amerikai eladás előtt | **eldöntve, javaslat szerint** (DT979, 2026-11-30: „Igen, javaslat szerint”) |
| K5 | Az angol ár bruttó vagy adó felül | USA: adó felül; UK: áfával együtt | **eldöntve, javaslat szerint** (DT979, 2026-11-30: „Igen, javaslat szerint”) |
| K6 | Az előfizetés UK-besorolása a HMRC-től | Most nem; csak közvetlen útnál | **eldöntve, javaslat szerint** (DT979, 2026-11-30: „Igen, javaslat szerint”) |

**Stripe a saját dokumentációja szerint** (a szerkesztő: „a stripe infónak te keress utánna”; webes felmérés fiók nélkül, ts=2026-11-30):
- **Fióknyitás:** magyar egyéni vállalkozó nyithat fiókot („businesses (including sole proprietors)”, https://stripe.com/legal/ssa/hu 1.1); csak a magáncélú használat kizárt, a mellékállás nem.
- **Managed Payments (MP):** Magyarország, az e-könyv (`txcd_10302000`) és a csak megtekinthető, előfizetéses digitális könyv/szótár (`txcd_10302003`) támogatott; díj +3,5% (https://docs.stripe.com/payments/managed-payments/eligibility, https://stripe.com/hu/pricing). Egyéni elbírálás dönt; csak Checkout/Payment Links mellett működik.
- **Az MP jogi szerkezete:** a szerződő fél a Sold through Link, LLC (amerikai); MoR, de nem könyveli a bevételt, rejtett ügynökként a saját nevében számláz a vevőnek; ahol a jog engedi, **önszámlázás**: a kereskedő nem állít ki számlát neki (https://stripe.com/legal/managed-payments 2.1(a), 4.1(e), 4.5). Az MP-díjról a Link ad számlát.
- **Adóűrlap:** W-8BEN csak amerikai bankszámla vagy cím esetén; 1099-K magyar fióknak nem jár; DAC7-jelentésről a NAV felé állítás nincs [nem találtam].
- **Kifizetés:** az átváltás 2%; devizás elszámolás az EU-ban legfeljebb 18 devizában, azonos devizájú bankszámlával; hogy Wise- vagy Revolut-számlát elfogad-e: [nem találtam]. A Wise blogja (2025) is 2%-ot ír.
- **Nyitva a könyvelőnél (K3):** a rejtett ügynöki szerkezet és az önszámlázás magyar áfa- és SZJA-kezelése alanyi mentességben; kell-e közösségi adószám az amerikai díjszámla miatt.
- **Nyitva a fióknyitáskor (K2):** átmegy-e az EV az MP elbírálásán; a devizaszámla elfogadása és díja.

## 6. Munkaigény session-időben

*A szerkesztő (2026-11-30): „ismét 13  nap / ha ezt egy session pár óra alatt elvégzi ne igy becsülj”. A régi, munkanapos becslés a #895/#900 fájlokban marad; itt session-idő áll, az emberi idő külön.*

| Munka | Session-idő | Emberi idő |
|---|---|---|
| Verssorrendes generátor (a teljes kötethez) | 1 session, kb. 5 óra (#905, ×1,7-tel) | – |
| PDF/EPUB-szedés (héber jobbról balra, betűkészlet), egyszer | 2–3 session (#905: kb. 14 óra ×1,7-tel); az integrátor szerint kevesebb | – |
| Utána könyvenként | kb. 1 óra | mintaolvasás kb. 2 óra (a szerkesztő) |
| LXX jelentéspontonként (Macula) | kevesebb mint 1 session | – |
| Héber alapszókincs (300 szó) | kevesebb mint 1 session | átnézés kb. 1–2 nap |

A teljes kötet méretei (#905, A5, szöveg nélkül / héber + Károli szöveggel): Jónás 100 / 107; Zsoltárok 1 068 / 1 290 (egyszeri bejegyzéssel; a köztes ismétlés ennél kicsit több). Károli-pár a kötet héber szavainak 97,8–99%-ánál; LXX a bejegyzések 55–72%-ánál.
