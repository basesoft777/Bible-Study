**Fő lelet: VPS nélkül megy, szerver nélkül nem: a statikus mag ≈ 15 600 fájl a Cloudflare ingyenes 20 000-es fájlkerete alatt (a Pagefind alapbeállítása oldalanként még egy fájlt írna, ez ≈ 31 000-re vinné: `max_fragments` kell), az előfizetéshez pedig egyetlen kis Worker-kód kell (webhook + jegykiadás), nem külön gép; havi költség 2 000 Ft-os árnál 0 / ≈ 27 400 / ≈ 143 500 Ft (0 / 100 / 1 000 előfizető), a könyvelés nélkül. A szerkesztő döntése (DT-F0a): a VPS mégis marad, elé Cloudflare-gyorsítótár; a lenti Worker- és Pages-rész ehhez igazítva olvasandó (lásd 0. pont).**

# Tárhely és előfizetés VPS nélkül — felmérés (2026-11-30)

*Készítette: `claude-sonnet-5-5`. A szerkesztő kérdése (2026-11-30), szó szerint: „egyik felmérésben volt cloudflare pages - nem is kell vps?”, majd: „mérjük fel - de a előfizetés kezeléshez sem kellene server?”. Felmérés: fiók nem nyílt, külső féllel nem léptem kapcsolatba, fizetős szolgáltatást nem próbáltam.*

*Proveniencia: scope=tárhely-, keresés-, Worker-, hitelesítés-, fizetés- és számlázás-keretek, a #890/#893 tervek méreteivel összevetve | forras=a repó (`naplok/OLVASO_LASSUSAG_MERES_2026-11-30.md`, `naplok/OLVASO_OFFLINE_JOGOSULTSAG_TERV_2026-11-30.md`, `naplok/BDB_ELADHATOSAG_FELMERES_2026-11-30.md`, `naplok/kutatas_2026-10-27/jelentesek/Tamogatoi_es_elofizetesi_adoterhek.md`, `ADATVAGYON_TERV.md` 3. és 8., DT127, N-F76a) és élő oldalak, URL-lel a szövegben | ts=2026-11-30. Jelölés: [élő] = ma lekért elsődleges oldal; [repó] = a projekt saját anyaga, nem újraellenőrzött; [becslés]/[feltevés] = számolt; [nem találtam] = az oldalon nincs; [nem ellenőrzött] = nem olvastam.*

## 0. Mi volt már a repóban (nem kutattam újra)

- `ADATVAGYON_TERV.md` 3. és 8.: a Cloudflare Workers + D1 már opció volt (Netlify-függvény mérethatára miatt); N-F76a: a Supabase mint 4. opció; DT127/DT129: akkor a KVM S VPS lett a célszerver, mert a `pardes.db` 938–970 MB.
- A 11-26-i külső vélemények (`OLVASO_ARCHITEKTURA_kulso_valaszok_2026-11-26.md`) nevezték meg a Cloudflare Pages + Pagefind + Supabase/Clerk + Stripe + Billingo/Számlázz.hu kombinációt; a 11-30-i vélemény szerint a fizetős blokkot vékony API adja ki.
- Az adó- és díjalap: `Tamogatoi_es_elofizetesi_adoterhek.md` és a #895 felmérés (mellékállású EV, alanyi mentesség, MoR 5% + 50 cent és 27% áfa, Stripe 1,5% + 85 Ft nem hivatalosan, Számlázz.hu #start/#digital).
- **Ami hiányzott, és itt pótolom:** a tárhelykeretek élő számai, a Pagefind fájlkimenete, a Worker/D1/R2 keretek, a hitelesítők díja, a hivatalos Stripe-díj, a Számla Agent díjsávjai, az MoR-ok mai állapota.

**Eldöntve (DT-F0a, `dontesek/uj/tarhely-elofizetes-felmeres-61d2cc.md`; a szerkesztő, 2026-11-30, az integrátoron át, szó szerint):** „de a vps sokkal nagyobb szabadságot ad, és nem is óriási költség”, majd: „Igen, maradjon” (a „Maradjon a VPS, elé Cloudflare-gyorsítótárral?” kérdésre). **A VPS marad (DT127/DT129), elé ingyenes Cloudflare-gyorsítótár; a statikus előgenerálás megmarad** (a VPS szolgálja ki, a Cloudflare gyorsít; az offline-hoz is kell). A jelentés „VPS nélkül” címe és szakaszai ezért **változatként** értendők: ami lent a Cloudflare Pages-keretre és a Workerre épül, VPS mellett így módosul — a statikus fájlokat a VPS szolgálja ki, a Cloudflare 20 000 fájlos Pages-kerete és a Pagefind-fájlszám így nem köt; a webhook és a jegykiadás a VPS-en futhat (Worker nem kell, a CPU-korlát és a Workers Paid sem); a fizetős csomag a VPS lemezén lehet, nem R2-ben; a fizetős blokk nem kerülhet a Cloudflare nyilvánosan gyorsítótárazott útvonalára (a gyorsítótár csak az ingyenes lapokra, a jogosultsághoz kötött kiadás kihagyva). A fizetés, a belépés és a számlázás (4. pont) a VPS-től független, változatlanul érvényes; a költségtáblából a Cloudflare-sor (≈ 1 800 Ft) helyére a VPS havidíja lép [a KVM S ára nem szerepelt a forrásaimban].

**A VPS-kérdés lényege (a döntés előtti állapot):** a VPS a mai olvasó (Flask + 1 GB SQLite) miatt kellett. Az újraépítés iránya (statikus mag + vékony API) már nem a teljes adatbázist szolgálja ki, ezért az indok megszűnik: a #893 mérés szerint a fejezet (1 189), a szó-lap (14 347) és a cikk (24) előgenerálható; a keresés és a jogosultság marad élő.

## 1. Statikus tárhely VPS nélkül

### 1.1 A mi méreteink (a repó adatából)

| elem | darab | méret | forrás |
|---|---|---|---|
| Károli-fejezet | 1 189 | ≈ 100 MB nyers; 53–210 KB/lap, gzip 10–28 KB | [repó] #893 |
| szó-lap (héber 8 718 + görög 5 629) | 14 347 | ≈ 1,1 GB nyers (a mai, minden blokkot tartalmazó lap), 48–192 KB/lap, gzip 10–42 KB | [repó] #893 |
| motívumcikk | 24 | 36–62 KB/cikk | [repó] #893 |
| közös eszközök (CSS, JS, betűk, manifest) | ≈ 10 | ≈ 113 KB + betűtípusok | [repó] #893 |
| ingyenes offline csomag darabjai (Károli könyvenként 66, alapszótár Strong-tartományonként) | ≈ 100–150 [becslés] | ≈ 6,3 MB gzip | [repó] #890 D1(b), D9 |
| **összesen a nyilvános statikus csomag** | **≈ 15 600–15 800 fájl** [becslés: összeadás] | **≤ 1,3 GB nyers** (a szó-lap a nyilvános példányban csak az ingyenes blokkokat tartalmazza, ezért kisebb; fölső becslés) | |

A legnagyobb egyedi fájl 210 KB. **A fizetős blokk nem kerül a nyilvános csomagba** (§3), ezért a nyilvános szó-lap generálásához a blokk-jegyzék jogosultsági szűrése kell: ez generátor-feladat, nem tárhely-kérdés.

### 1.2 A keretek [élő, 2026-11-30]

| | Cloudflare Pages / Workers statikus fájlok | Netlify | GitHub Pages |
|---|---|---|---|
| ingyenes ár | 0 | 0, 300 kredit/hó, kemény korlát | 0 |
| fájl / telepítés | **20 000** (Free); 100 000 (fizetős, `PAGES_WRANGLER_MAJOR_VERSION=4`) | nem találtam korlátot | nem találtam fájlszám-korlátot; az oldal ≤ 1 GB |
| fájlméret | 25 MiB/fájl | nem találtam | — |
| sávszélesség | a Pages-oldal nem említ korlátot; Workers: a statikus kérés „free and unlimited” | **20 kredit/GB → 15 GB/hó** ingyen; telepítés 15 kredit | **100 GB/hó (soft)** |
| build | 500 build/hó (Free), 20 perc időkorlát; 1 egyidejű | — | 10 build/óra (soft), 10 perc |
| fizetős lépcső | Pages Pro (a tábla szerint 5 000 build/hó); Workers Paid $5/hó | Personal $9/hó (1 000 kredit), Pro $20/hó (3 000) | nincs |
| üzleti használat | az olvasott oldalak nem tiltják; a Service Specific Terms-t **nem olvastam** [nem ellenőrzött] | az oldalak nem mondják ki [nem találtam] | **tiltja** a fő célként tranzakciót vagy SaaS-t szolgáló oldalt (adomány-gomb és közösségi finanszírozás engedett) |

Források: <https://developers.cloudflare.com/pages/platform/limits/> (módosítva 2026-11-28); <https://developers.cloudflare.com/workers/platform/limits/> (2026-11-25); <https://developers.cloudflare.com/workers/platform/pricing/> (2026-11-18); <https://www.netlify.com/pricing/> és <https://docs.netlify.com/manage/accounts-and-billing/billing/billing-for-credit-based-plans/credit-based-pricing-plans/> (2026-10-30); <https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits> és a GitHub-feltételek „Pages” pontja (2026-08-27).

**Következtetések:**
1. **Cloudflare**: a 15 700 fájl belefér az ingyenes 20 000-be (≈ 4 300 fájl tartalék), a fájlméret messze alatta, a sávszélességnek nincs megadott korlátja. Ha a csomag a 20 000-et átlépi, a fizetős lépcső 100 000 fájlt enged ([élő] Pages-limits).
2. **GitHub Pages kiesik** az üzleti oldalra: a fizetős olvasó „elsősorban tranzakciót szolgáló” oldal, a feltétel kimondottan tiltja.
3. **Netlify** működne, de 15 GB/hó ingyenes sávszélesség (≈ 1,1 millió gzip-elt fejezet-letöltés; csak a lapok, nem az offline csomagok) és a kemény korlát („a projekt szünetel”) miatt a Cloudflare-nál kockázatosabb; csak tartaléknak.
4. **A szó-lapok generálása (≈ 30 perc, #893 becslés) nem fér a Cloudflare 20 perces build-időkorlátjába**, és a `pardes.db` (1 GB) nincs a repóban. A csomagot tehát a szerkesztő gépén vagy CI-ben kell előállítani, és kész fájlként feltölteni (Direct Upload / `wrangler`); a tartalomhash-os fájlnevek (D9) miatt a feltöltés csak a változott fájlokat viszi [következtetés; hogy a Direct Upload telepítés beleszámít-e az 500 build/hóba, nem találtam].
5. **A Pages és a Workers statikus fájljai azonos keretet kapnak** (20 000 ingyenes / 100 000 fizetős, 25 MiB, [élő] Workers-limits): egyetlen Cloudflare-projekt szolgálhatja a statikus magot és az API-t is.

## 2. Keresés statikusan: Pagefind

| tény | érték | forrás |
|---|---|---|
| magyar szótövezés | **támogatott** (`hu`: UI-fordítás ✅, szótövezés ✅) | [élő] <https://pagefind.app/docs/multilingual/> |
| nyelvenként külön index | igen, az `<html lang>` alapján | ugyanott |
| fájlkimenet | „alapból oldalonként egy fragmentum-fájl”; a `max_fragments` (CLI `--max-fragments`) több oldalt tesz egy fájlba, nyelvenként érvényes | [élő] <https://pagefind.app/docs/config-options/> |
| `max_fragments` támogatása | a PR (#1020) 2026-11-01-én került be [élő, a GitHub-lista dátuma]; hogy melyik kiadásban van, **nem találtam** | <https://github.com/Pagefind/pagefind/issues?q=max_fragments> |
| indexméret | az oldal-kijelentés „10 000 oldalnál < 300 kB hálózati terhelés” a kereső-találat szerint; a dokumentációs oldalon **nem találtam** [nem ellenőrzött]; a mi 15 600 oldalunkra mért adat nincs | keresési találat, nem elsődleges |
| nagy oldal | egy fórumos tapasztalat: 250 000 oldalnál még épp elfutott [kéretlen közlés, nem ellenőrzött] | Hugo-fórum |

**A fájlszám-csapda:** 15 600 oldal + alapbeállításnál 15 600 fragmentum ≈ **31 000 fájl > 20 000** (ingyenes keret). Megoldás: `max_fragments` (pl. 1 000 → ≈ +1 000 fájl, összesen ≈ 16 800, a keret alatt) vagy fizetős Pages/Workers (100 000). Ez a repóban eddig nem szerepelt.

**Amit a Pagefind nem old meg magától:** a mai keresés szó, Strong, frázis, héber, igehely szerint külön lekérdezés (#893: `?szo=`, `?strong=`, `?frazis=`, `?heber=`). Pagefind teljes szövegű; a Strong-szám és a szó a lap szövegében, szűrőként (`data-pagefind-filter`) kereshetővé tehető; az igehely-ugrás kliensoldali útvonal; a pontos frázis- és héber keresés Pagefindban **nem ellenőrzött**. Az ingyenes oldalakat indexeljük, a fizetős blokkot nem (§3), így a keresés az ingyenes tartalomra korlátozódik. **Mérés kell** (egy próbaépítés a 15 600 oldalon) a kimeneti méretről és a magyar találati minőségről, mielőtt a terv erre épül.

## 3. Fizetős tartalom szerver nélkül: Workers + R2 / D1 / KV (vagy Supabase)

**Alapelv (a #890 D4 szerint):** a fizetős blokk soha nem lehet nyilvános statikus fájlban, mert a CSS-sel vagy a kliens-JS-sel elrejtett tartalom kinyerhető. A nyilvános csomag csak az ingyenes blokkot tartalmazza; a fizetős blokk privát tárolóban van, és csak érvényes jogosultság-jegyre kerül kiadásra.

| keret [élő] | Free | Paid ($5/hó alap) |
|---|---|---|
| Workers kérés | 100 000/nap; **10 ms CPU/hívás**; 50 alkérés | 10 M kérés/hó (utána +0,30 $/M); CPU-idő 30 M ms/hó; 5 perc/hívás |
| Workers kód | 64 MiB | 64 MiB |
| R2 | 10 GB-hó tár; 1 M „A” és 10 M „B” művelet/hó; **kimenő forgalom ingyen** | 0,015 $/GB-hó; „A” 4,50 $/M, „B” 0,36 $/M; kimenő ingyen |
| D1 | 5 GB; 5 M sor-olvasás/nap; 100 000 sor-írás/nap; 10 adatbázis | 5 GB benne, utána 0,75 $/GB-hó; olvasás 25 Mrd/hó benne; írás 50 M/hó benne |
| KV | 1 GB; 100 000 olvasás/nap; 1 000 írás/nap | 1 GB benne; olvasás 10 M/hó benne |

Források: <https://developers.cloudflare.com/workers/platform/pricing/>, <https://developers.cloudflare.com/d1/platform/pricing/> (2026-10-30), <https://developers.cloudflare.com/kv/platform/pricing/> (2026-11-24), <https://developers.cloudflare.com/r2/pricing/> (2026-10-30).

**Mi fér bele:** a #890 szerint a teljes előfizetői csomag adatként ≈ 25 MB gzip, előrenderelt kártyaként ≈ 95 MB [repó]: az R2 10 GB-os ingyenes tára töredékét használja; a kimenő forgalom díjtalan, ezért a letöltés nem drágul az előfizetőszámmal. A jogosultság-tábla (fiók, modul, időszak, eszköz) és a webhook-események D1-be férnek (1 000 előfizetőnél évi néhány százezer sor [becslés]).

**A fő kockázat és a javaslat:**
1. **A nyilvános kiadásnak jogosultság-szűrten kell készülnie, és gépi kapu kell rá** (a nyilvános kimenet nem tartalmazhat `jog≠ingyenes` blokkot). Ez a legnagyobb szivárgási kockázat, nem a szolgáltató.
2. **A 10 ms-os CPU-korlát (Free) szűk** egy ECDSA P-256 jegyellenőrzésre és egy R2-kiadásra: a Web Crypto natív, de a mérést nem végeztem [nem ellenőrzött]. A **Workers Paid $5/hó** (≈ 1 800 Ft [feltevés: 360 Ft/USD]) kiküszöböli, ezért ezt javaslom az első fizetős kiadástól.
3. **Supabase mint alternatíva** ([élő] <https://supabase.com/pricing>): Free 500 MB adatbázis, 50 000 MAU, 5 GB kimenő forgalom, 1 GB fájltár, **1 hét inaktivitás után szünetel**, mentés nincs; Pro 25 $/hó (8 GB, 100 000 MAU, 250 GB kimenő forgalom, napi mentés 7 napig). Egy fizetős termékhez az ingyenes szünetelés elfogadhatatlan, a Pro pedig 25 $/hó ≈ 9 000 Ft [feltevés] a Workers 5 $-jával szemben; a 1 GB-os `pardes.db` (N-F76a) sem fér az 500 MB-ba. **Nem javaslom**, ha Cloudflare-en van a statikus mag.
4. **D1 vs R2:** a fizetős csomag fájl-alakú (darabok, hash, manifest; #890 D9), ezért R2 való hozzá; a D1 csak a jogosultság- és eseménytáblának.

## 4. Előfizetés és egyszeri vásárlás szerver nélkül

**A szerkesztő kérdésére (szó szerint: „az előfizetés kezeléshez sem kellene server?”):** saját gép (VPS) nem kell. Kell viszont **egy kis szerver nélküli kódrészlet** (Cloudflare Worker), mert valakinek fogadnia kell a fizetési szolgáltató értesítését (webhook), jogosultságot kell rögzítenie, és jegyet kell kiadnia. A bejelentkezést, a kártyaadatot, a lemondási felületet, az újrapróbálkozást és a számlalevelet a külső szolgáltatók viszik.

### 4.1 Belépés

| | díj [élő] | megjegyzés |
|---|---|---|
| **Clerk** | Hobby: 0 Ft, **50 000 MRU/app**, e-mail-linkes belépés benne; Pro 25 $/hó (20 $ éves), +0,02 $/MRU 50 001–100 000 között | MRU = havi visszatérő felhasználó (a regisztráció után ≥ 24 órával visszatérők) <https://clerk.com/pricing> |
| **Supabase Auth** | Free 50 000 MAU; Pro 100 000 MAU, utána 0,00325 $/MAU | a beépített e-mail **2 levél/óra** [élő] <https://supabase.com/docs/guides/auth/rate-limits>, tehát saját SMTP kell; az ingyenes projekt szünetel (§3) |
| **saját e-mail-linkes belépés a Workerben** | 0 + az e-mail-küldő díja [nem ellenőrzött] | kevesebb szolgáltató, de saját biztonsági kód (hibaforrás) |

**Javaslat: Clerk (ingyenes).** Egyetlen szerep sem terheli a Workert: a Worker csak a Clerk-jegyet ellenőrzi. Az ingyenes olvasóknak (D8: az első változatban nincs szinkron) nem kell fiók.

### 4.2 Fizetés

| | díj [élő] | erősség | kockázat |
|---|---|---|---|
| **Stripe, közvetlen** (<https://stripe.com/hu/pricing>) | EEA-kártya **1,5% + 85 Ft**; prémium EEA 2,8% + 85 Ft; UK 2,5% + 85 Ft; nemzetközi 3,15% + 85 Ft; **Billing +0,7%**; havidíj nincs; vitatott fizetés **7 000 Ft**; Stripe Tax 0,5% (csak ahol regisztrált) | Payment Link és vevői portál (kártyacsere, lemondás, számlák) kód nélkül [élő] <https://docs.stripe.com/payment-links>, <https://docs.stripe.com/customer-management>; újrapróbálás alapból legfeljebb 8-szor 2 héten belül [élő] <https://docs.stripe.com/billing/revenue-recovery/smart-retries>; webhook: `invoice.paid`, `invoice.payment_failed`, `customer.subscription.deleted` [élő] | mellékállású **egyéni vállalkozó** nyithat-e fiókot: [nem találtam]; HUF-kifizetés: [nem találtam]; a Stripe-számla nem magyar számla [nem találtam állítást] |
| **Stripe Managed Payments** (MoR) | a fenti díjak **+3,5%** | Magyarország a támogatott országok közt [élő] <https://docs.stripe.com/payments/managed-payments/eligibility.md>; e-könyv és online kurzus engedett | csak Checkout/Payment Link; magánszemély/EV elfogadása: [nem találtam]; „felülvizsgálat”; a vevő országának áfáját felszámítja |
| **Paddle** (MoR) | **5% + 50 cent**/tranzakció, havidíj nincs [élő] <https://www.paddle.com/pricing> | Magyarország nincs a tiltott országok közt; a számla, az áfa és az OSS az ő dolga | EV-t elfogad-e: [nem találtam]; „szoftvercégeknek” épül, tartalom-előfizetést a tiltólista nem említ, de a „nincs valódi szoftver vagy szolgáltatás” pont (közösségi hozzáférés, adomány) határeset lehet [élő, AUP 2026-04-13: <https://www.paddle.com/help/start/intro-to-paddle/what-am-i-not-allowed-to-sell-on-paddle>] |
| **Lemon Squeezy** (MoR) | 5% + 50 cent | — | **kiesik:** 2026-11-16 óta nem fogad új boltot, **2027-03-31-én leáll** [élő] <https://www.lemonsqueezy.com/blog/saying-goodbye-to-lemon-squeezy> |
| **SimplePay** | díj nincs közölve; „csatlakozási díj és tranzakciós jutalék” | magyar kártyás belépők; recurring/egykattintásos fizetés **külön kérendő**, a csomag nem tartalmazza automatikusan [élő] <https://simplepay.hu/online-fizetes/> | szerződéskötés, egyedi ajánlat; az előfizetés feltételeit nem találtam |
| **Barion** | fix csomag **1,49%/tranzakció** (feltétel: átlagos kosár > 25 USD, kevesebb mint 2% üzleti/külföldi kártya), IC++ csomag +1,09% [élő] <https://www.barion.com/hu/price-calculator/new/> | magyar fizetési mód | az átlagkosár-feltétel (> 25 USD ≈ 9 000 Ft) a 2 000 Ft-os havi árnál **nem teljesül**; ismétlődő fizetés: [nem találtam] |

### 4.2a Revolut Business (a szerkesztő kiegészítése, 2026-11-30: „A revolut buisniss és benne volt mint előfizetésat kezelő”)

**Hol volt már:** a repóban (`origin/main`) a „revolut” szó nem szerepel. A közös jegyzetmappában igen: `…\side-session-notes\local_20eed447-6712-47c6-9507-f36d4e0b11cc\86_fizetes_osszevetes_2026-11-08.md` (Barion / SimplePay / Revolut összevetés; a Revolut a #86 terv 2.4b szakaszában, chat-válasz 2026-11-04) és `BEVETELI_SESSION_KIVONAT_2026-11-18.md` 42. sor („11-04: Revolut harmadik jelölt (Pro: 2,5%, nincs automata terhelés; Business: magyar díj ismeretlen)”). **Az akkori „magyar díj ismeretlen” ma megvan, és a „Pro: 2,5%, nincs automata terhelés” a mai oldalakkal nem egyezik** (lent).

A szokásos oldalletöltő a Revolut-oldalakra 403-at kapott; az alábbiakat a beépített böngészőben olvastam [élő, 2026-11-30].

| kérdés | lelet | forrás |
|---|---|---|
| **díj, online kártya (HU)** | belföldi és európai fogyasztói Visa/Mastercard **1% + 80 Ft**; belföldi üzleti kártya és minden nemzetközi kártya **2,8% + 80 Ft**; Amex belföldi fogyasztói 1,7% + 80 Ft; Revolut Pay (személyes) 1% + 80 Ft; Pay by Bank 1% + 80 Ft (max. 2 050 Ft); visszatérítés díjmentes; **chargeback 6 000 Ft**; beállítási díj nincs; a havidíj „a Revolut Business csomagokban benne van”; a szám a „Revolut Pay, Subscriptions, Payment Links és Invoices” sorra vonatkozik | <https://www.revolut.com/en-HU/business/accept-payments-pricing/> |
| **csomagár** | Basic 3 800 Ft/hó-tól, Grow 10 000 Ft/hó-tól, Scale 35 000 Ft/hó-tól [csak keresési találat az angol HU-oldalra, én nem láttam az árlapot; nem ellenőrzött]; Revolut Pro havidíja 0 Ft, fizetésfogadási díj 1% + 80 Ft-tól | keresési találat; <https://revolut.com/hu-HU/revolut-pro> (a Pro-ár ott olvasva) |
| **ki nyithat** | a Revolut Business „cégeknek, társaságoknak és **a helyi cégnyilvántartásban bejegyzett egyéni vállalkozóknak**” szól; a Pro azoknak az egyéni vállalkozóknak, **akik nem szerepelnek a helyi cégnyilvántartásban** (mellékállást is említ). A magyar egyéni vállalkozó besorolása (nyilvántartás-e) a lapból **nem dönthető el**; egy keresési találat szerint a magyar Business-oldal „nem lehet egyéni vállalkozásként bejegyezve”-t írna [nem ellenőrzött, ellentmond] | <https://help.revolut.com/hu-HU/business/help/account-management-plans-and-billings/billings-and-allowances/changes-to-our-freelancer-plans/> |
| **előfizetés (Subscriptions API)** | létezik, a Merchant API-ban (verzió 2026-10-06): terv → változat → fázis (próbaidő, bevezető ár); a Revolut a mentett fizetési módot **maga terheli a ciklus elején**; hosztolt első fizetési oldal (setup order); fizetésimód-csere, lemondás, számlázási előzmény; újrapróbálás alapból be; ha kimerül, a folyó ciklus végén lemondódik; a lemondott/lejárt előfizetés végleges, újrakezdés új előfizetéssel | <https://developer.revolut.com/docs/api/merchant#tag-subscriptions>, <https://developer.revolut.com/docs/guides/merchant/billing-subscriptions/subscription-lifecycle> |
| **webhook a jogosultsághoz** | `SUBSCRIPTION_INITIATED`, `SUBSCRIPTION_FINISHED`, `SUBSCRIPTION_CANCELLED`, `SUBSCRIPTION_OVERDUE`; a tartalom csak mutató (`subscription_id`, `external_reference`), az állapotot le kell kérdezni; **aktiválásra és sikeres megújulásra nincs esemény** (lekérdezéssel kell követni), sorrendet nem garantál; hibánál 3 újrapróbálás 10 percenként; aláírás: `Revolut-Signature` + időbélyeg; forrás-IP-k megadva; legfeljebb 10 webhook-URL | <https://developer.revolut.com/docs/guides/merchant/billing-subscriptions/api/webhooks>, <https://developer.revolut.com/docs/guides/merchant/monitor-and-observe/webhooks/using-webhooks> |
| **egyszeri vásárlás** | Order + Checkout Widget; `ORDER_COMPLETED`, `ORDER_PAYMENT_FAILED`, `ORDER_PAYMENT_DECLINED`; fizetési link a Business + Merchant fiókkal | <https://developer.revolut.com/docs/guides/merchant/monitor-and-observe/webhooks/using-webhooks>; <https://revolut.com/en-HU/business/payment-links> |
| **vevői önkiszolgáló portál** (kártyacsere, lemondás) | **nem találtam** (a Stripe-nak van kód nélküli vevői portálja); a lemondás és a fizetésimód-csere API-művelet, a felületet nekünk kell adni | az API-lap |
| **MoR vagy feldolgozó** | **feldolgozó** [következtetés: az oldalak a kereskedőt „merchant”-nak, a Revolutot fizetésfeldolgozónak írják, MoR-t nem említenek; az áfáról és a NAV-ról semmit nem találtam]: a vevői számla, az áfa és a NAV-adatszolgáltatás a szerkesztőé, tehát **Számla Agent továbbra is kell** | keresési találat, nem ellenőrzött |

**Összevetés a Stripe-pal (2 000 Ft-os havi ár, EEA-kártya):** Revolut 1% + 80 Ft = **100 Ft/fizetés (5,0%)**, Stripe 1,5% + 85 Ft + Billing 0,7% = **129 Ft (6,45%)**. A különbség 29 Ft/fizetés: 100 előfizetőnél 2 900 Ft/hó, 1 000-nél 29 000 Ft/hó. A Revolut csomagdíja (Basic ≈ 3 800 Ft/hó [nem ellenőrzött]) 100 előfizetőnél ezt elnyeli; 1 000-nél ≈ 25 000 Ft/hó marad megtakarításként. Vitatott fizetés: 6 000 Ft (Stripe 7 000 Ft).

**Egyszerűbb-e a többinél?** Csak részben:
- **Egyszerűbb** a Barionnál és a SimplePay-nél, mert a Revolut ütemezi a terhelést és az újrapróbálást (ezt a repó 11-08-i jegyzete is megállapította), és a díjtáblája nyilvános.
- **Nem egyszerűbb a Stripe-nál**: nincs kész vevői portál (kártyacsere, lemondás saját felület), nincs sikeres-megújulás esemény (lekérdezés kell), a webhook csak mutató, és a Stripe-fiók EV-feltétele sem tisztább, mint itt; a Revolutnál viszont **a fióktípus (Business vs Pro) maga is kérdés**, és hogy a Pro-n elérhető-e a Merchant/Subscriptions API, **nem találtam**.
- Mindkettőnél ugyanaz marad: a Számla Agent hívása, az áfa-határ és az OSS, a jogosultság-jegy (Worker + D1).

**Hibalehetőség:** a 11-04-i jegyzet „Pro: 2,5%, nincs automata terhelés” állítása ma nem igazolható; a Pro-oldal 1% + 80 Ft-ot ír és előfizetésről nem szól. A kettőt a Revolut felé kellene tisztáztatni (külső közlés, a szerkesztő dönti).

**Javaslat: közvetlen Stripe**, mert egyetlen szolgáltatóval fedi a fizetést, az előfizetést, a lemondást és az újrapróbálást; a MoR-okat az EV-elfogadás és a tartalomkör kérdése miatt csak ellenőrzés után lehet mérlegelni, és ez külső megkeresés (a szerkesztő dönti). A hazai szolgáltatók (SimplePay, Barion) az ismétlődő fizetés feltételei és a Barion átlagkosár-határa miatt kisebb ívű opciók; ezekre ajánlatot kérni külső közlés.

### 4.3 Webhook → jogosultság; megújítás, lemondás, türelmi idő

A #890 D10 normalizált eseménymodellje változatlanul fut Cloudflare-en:

1. A Stripe a megújuláskor terhel; `invoice.paid` → a Worker a D1-ben meghosszabbítja az `ervenyes_ig`-et (idempotens: az esemény azonosítója egyszer).
2. `invoice.payment_failed` → a Stripe maga újrapróbál (alap: ≤ 8 próba 2 hétig [élő]); a kliens jegye a 30 napos időszak + a türelmi idő (D3: javaslat 7 nap) végéig él, ezért a Stripe-újrapróbálás és a jegy türelmi ideje **két külön óra**, a kettőt össze kell hangolni (a türelmi időt a Stripe újrapróbálási ablakához igazítani, vagy az ablakot rövidíteni) [következtetés].
3. `customer.subscription.deleted` → `lejart`; lemondás a vevői portálban, a jog a folyó időszak végéig él (D6).
4. A Stripe a webhookot sikertelen kézbesítésnél legfeljebb 3 napig, exponenciális várakozással próbálja újra [élő] <https://docs.stripe.com/webhooks>; a Worker kiesése tehát nem veszít eseményt, de a jegykiadás késik.
5. Egyszeri vásárlás (BDB, Thayer, motívumcikk; DT964): Payment Link, `checkout.session.completed`-jellegű esemény → `jogosultsag.fajta=vasarlas`, vég nélkül [az esemény nevét nem olvastam, a #890 modellje szerint `vasarlas`].

### 4.4 Áfa, EU OSS, számla a NAV felé

- **Alanyi adómentesség:** 2026-ban 20 M Ft, 2027-ben 22 M Ft [repó, `Tamogatoi_es_elofizetesi_adoterhek.md` 49. sor; NAV-oldalon a cím megvan, az összeget ma **nem sikerült újra kiolvasni**]; 2 000 Ft/hó × 12 = 24 000 Ft/előfizető/év → a 20 M Ft **≈ 833 fizető**. **1 000 előfizetőnél a határ az év közben átlépődik**: közvetlen értékesítésnél ekkor áfás lesz a szerkesztő (az ár 27%-a áfa; a mostani 2 000 Ft-ból 1 575 Ft marad) [számítás].
- **EU OSS:** a repó szerint 10 000 EUR fölött a vevő országának áfája jár [repó]; **ma nem sikerült újra lekérni** (az EU- és NAV-oldal 404 / nincs szám). Magyar vevőközönségnél a határ gyakorlatilag nem számít.
- **Számlázás:** a Stripe-számla/nyugta magyar számlaként való megfelelőségéről **nem találtam állítást**; a repó a számlát a magyar számlázón át tartja szükségesnek [repó, `Tamogatoi_es_elofizetesi_adoterhek.md` 64–76. sor].

| számlázó [élő] | díj (Ft + áfa) | API | NAV |
|---|---|---|---|
| **Számlázz.hu** <https://www.szamlazz.hu/csomagok-es-arak>, <https://www.szamlazz.hu/szamla-agent-api> | #free 0; #start 1 990/hó (éves 1 690); #digital 2 890 (éves 2 490); #profi 3 790 (éves 3 290) | **Számla Agent**: működik a #free csomaggal; **1–50 dokumentum 2 690/hó, 51–3 000: 9 990/hó, 3 001–10 000: 14 990/hó**, utána +14 990/10 000; az előző havi darabszám szerint, utólag | „ha összekapcsoltad a két rendszert, az adatszolgáltatást mi elvégezzük” [élő, tudástár]; hogy az Agent-számlák automatikusan mennek-e: nem mondja ki kifejezetten |
| **Billingo** <https://www.billingo.hu/arak> | Free 0; Basic 1 690/hó (éves 20 280); Standard 2 490; Pro 3 290; Business 3 999 | „API és tömeges számlagenerálás” **1 999/hó-tól** + a csomag; az API-kulcs minden csomagban | NAV-szinkron minden csomagban „igen” |

A Számla Agent hívása szerver nélkül elvégezhető: HTTP POST `https://www.szamlazz.hu/szamla/`, `multipart/form-data`, az XML az `action-xmlagentxmlfile` mezőben, az Agent-kulcs az XML-ben, **a kulcsot kliensoldalon tartani tilos** [élő] <https://docs.szamlazz.hu/agent/generating_invoice/request>; Workerből, titokként tárolva hívható. A Billingo API-dokumentációja ma nem volt elérhető (404): a számítás és az ajánlás a Számlázz.hu-ra épül.

**A MoR (Paddle) a számlát, az áfát és az OSS-t levenné a szerkesztőről, de 5% + 50 cent (a 2 000 Ft-os jegyen 100 + 180 = ≈ 280 Ft, 14% [számítás, 360 Ft/USD]) és a 27% áfa a magyar vevő árába** [repó, #895]; ez az 1 000 előfizetős határnál nem rosszabb, mint az áfás saját értékesítés, de kis forgalomnál drágább az alanyi mentes közvetlen értékesítésnél.

## 5. Ajánlott, legegyszerűbb összeállítás (VPS nélkül)

| feladat | szolgáltatás | hol fut |
|---|---|---|
| statikus mag (fejezet, szó-lap, cikk, ingyenes csomag) | Cloudflare Pages (vagy Workers statikus fájlok), Direct Upload a szerkesztő gépéről / CI-ből | Cloudflare |
| keresés | Pagefind, `max_fragments`-szel, csak az ingyenes oldalakra | böngésző |
| fizetős csomag | Cloudflare R2 (privát) | Cloudflare |
| jogosultság, jegykiadás, webhook | egy Cloudflare Worker + D1; Workers Paid $5/hó | Cloudflare |
| belépés | Clerk (ingyenes, e-mail-link) | Clerk |
| fizetés, előfizetés, lemondás, újrapróbálás | Stripe közvetlen (Payment Link + vevői portál) | Stripe |
| számla + NAV | Számlázz.hu #free + Számla Agent, a Workerből hívva | Számlázz.hu |

**Költség havonta** [feltevés: 2 000 Ft-os havi ár, minden fizető EEA-kártyás, 360 Ft/USD; fizetési díj = 1,5% + 85 Ft + 0,7% Billing = 129 Ft/fizetés; nem tartalmazza a könyvelőt (13 600–37 500 Ft/hó [repó, #895]), a domaint, az áfát és a személyi adókat]:

| tétel | 0 előfizető | 100 | 1 000 |
|---|---|---|---|
| Cloudflare (Pages, R2, D1; Workers Paid $5) | 0 (ingyenes; a fizetős réteg nincs) | ≈ 1 800 | ≈ 1 800 |
| Clerk | 0 | 0 | 0 |
| Stripe | 0 | 12 900 | 129 000 |
| Számla Agent (+27% áfa, mert EV alanyi mentes, nem levonható) | 0 [nem ellenőrzött, hogy 0 dokumentum díjtalan-e] | 12 687 (51–3 000 sáv: 9 990 + áfa) | 12 687 |
| **összesen** | **0 Ft** | **≈ 27 400 Ft** | **≈ 143 500 Ft** |
| a bevétel | 0 | 200 000 | 2 000 000 |
| a költség a bevétel %-a | — | ≈ 13,7% | ≈ 7,2% |
| *összevetésül: ugyanez Revolut Business-szel* (1% + 80 Ft = 100 Ft/fizetés; Basic ≈ 3 800 Ft/hó [nem ellenőrzött]; a többi sor változatlan) | 0 | ≈ 28 300 | ≈ 118 300 |

Megjegyzések: (1) 50 vagy kevesebb számlánál a Számla Agent 2 690 + áfa = 3 416 Ft; a sávhatár ≈ 50 előfizető. (2) 1 000 előfizetőnél az éves bevétel (24 M Ft) az alanyi mentesség határa fölött van: **a táblában áfa nincs**, mert a 20 M Ft átlépése utáni adózás a #895 és a könyvelő kérdése. (3) Vitatott fizetés 7 000 Ft/db. (4) Nem-EEA kártyáknál a díj 3,15% + 85 Ft.

**Mi marad ki:** VPS-díj (a KVM S ára nem szerepelt a mai forrásaimban, ezért összevetést nem adok), mert az új irány nem használja.

### 5.1 Mit kell a szerkesztőnek (csak felsorolva, én nem nyitottam semmit)

1. Cloudflare-fiók; a domain DNS-ének átvétele (vagy aldomain beállítása).
2. Stripe-fiók: azonosítás, bankszámla, vállalkozói adatok; termékek és árak; vevői portál beállítása; webhook-végpont.
3. Clerk-fiók.
4. Számlázz.hu-fiók, az Agent-kulcs létrehozása; NAV-összekapcsolás.
5. Felhasználási feltételek (ÁSZF), adatkezelési tájékoztató; a fogyasztói elállási tájékoztató a digitális tartalomhoz (jogász).
6. Áfa-státusz kérdése és az AAM-választás határideje (a repó szerint 2026-12-31 [repó, nem igazolt]).
7. Ha MoR kell: megkeresni a Paddle-t vagy a Stripe Managed Payments-et (EV-elfogadás, tartalomkör) — külső közlés.

## 6. A felmérés korlátai

- A Cloudflare Service Specific Terms-t (üzleti használat), a Stripe fiókfeltételeit EV-re, a Paddle EV-elfogadását, a SimplePay és a Barion előfizetési feltételeit, a Billingo API-dokumentációt, a Számla Agent NAV-automatizmusát nem sikerült elsődleges forrásból igazolni.
- A Pagefind méretét és magyar találati minőségét nem mértem; a kereső-oldal „300 kB / 10 000 oldal” állítása másodlagos.
- A Direct Upload elszámolása az 500 build/hó keretben és a Worker CPU-ideje (10 ms) nem ellenőrzött.
- Az árfolyam (360 Ft/USD) és az átlagár (2 000 Ft) feltevés; az ár a szerkesztőé.
- A modell: `claude-sonnet-5-5`.

## A szerkesztő döntései

0. **Te döntesz (Revolut): kérjünk-e a Revolut felől írásos megerősítést arról, hogy a mellékállású egyéni vállalkozásod Business (vagy Pro) fiókot nyithat, és hogy azon elérhető-e a Subscriptions API?** A díj kedvezőbb a Stripe-nál (100 Ft a 129 Ft-tal szemben egy 2 000 Ft-os fizetésen), de nincs kész vevői portál, és a fióktípus kérdése nyitott; levélváltás külső közlés, én nem küldök. (Javaslat: igen, párhuzamosan a Stripe-pal; a döntés addig a Stripe-on marad.)
1. **Eldöntve (DT-F0a): a VPS marad, elé Cloudflare-gyorsítótár.** „Igen, maradjon” (a szerkesztő, 2026-11-30, az integrátoron át); a statikus előgenerálás megmarad. A lenti 2–7. pont ennek fényében nyitott marad; a Worker és a Pages-keret helyett a webhook és a jegykiadás a VPS-en futhat.
2. **Te döntesz: közvetlen Stripe-pal értékesítünk, vagy kérjünk megerősítést egy MoR-tól (Paddle, Stripe Managed Payments), hogy elfogad-e mellékállású egyéni vállalkozót és tartalom-előfizetést?** A közvetlen mód alanyi mentesen olcsóbb, de a számlát és az áfa-határt te viseled; a MoR ≈ 14%-ba kerül, de leveszi a számlát és az áfát. A megkeresés külső közlés, én nem küldök. (Javaslat: közvetlen Stripe; a MoR csak tartalék.)
3. **Te döntesz: vállaljuk-e az 5 USD/hó Cloudflare Workers Paid csomagot az első fizetős kiadástól?** Az ingyenes csomag 10 ms CPU-korlátja a jegyellenőrzésnél kockázat. (Javaslat: igen. **A VPS maradása (DT-F0a) után ez a pont csak akkor él, ha a webhook és a jegykiadás mégis Workerre kerül; a VPS-en futva elesik.**)
4. **Te döntesz: Clerk legyen-e a belépés, vagy az olvasók belépés nélkül, csak e-mail-címmel és vásárlási linkkel jussanak a jogosultságukhoz?** (Javaslat: Clerk ingyenes csomag.)
5. **Te döntesz: Számlázz.hu legyen-e a számlázó (a Számla Agent 2 690 Ft + áfa/hó 50 számláig, 9 990 Ft + áfa/hó 3 000-ig)?** Billingo a másik jelölt, az ő API-ját nem tudtam megnézni. (Javaslat: Számlázz.hu.)
6. **Te döntesz: induló ár.** A költségtáblám 2 000 Ft/hónappal számolt; az 1 000 előfizetős határnál a 20 M Ft-os áfa-határ átlépődik, ez külön könyvelői kérdés, nem a mostani döntés.
7. **Az integrátornak, nem a szerkesztőnek:** a Pagefind próbaépítése a 15 600 oldalon (méret, magyar minőség, `max_fragments` kiadása) a felmérés következő, mérésnyi lépése; csak a szerkesztő jóváhagyása után indítható.
