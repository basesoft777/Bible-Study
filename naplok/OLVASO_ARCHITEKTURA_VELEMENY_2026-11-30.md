# Olvasói architektúra — összegző vélemény (2026-11-30)

*Készítette: az integrátor (`claude-opus-5-5`), a szerkesztő kérésére („Az Olvasói architektúra — a külső modellek teljes válaszai alapján készítsd el az összegző véleményt. Ezt tedd be a rám vár feladatok közé.”). Bemenet: három külső modell teljes, változatlan válasza ugyanarra a kérdésre (`naplok/OLVASO_ARCHITEKTURA_kulso_valaszok_2026-11-26.md`: GPT-6 Sol, Gemini 4 Hydrogen, Grok 4.7; OpenRouter, 2026-11-26). A kérdés: milyen olvasói architektúra illik a Biblialexhez, abból kiindulva, mit részesítenek előnyben a felhasználók a mai trendek szerint.*

*Proveniencia: scope=három külső modell válasza, saját mérés nélkül | forras=OpenRouter (openai/gpt-6-sol batch, google/gemini-4-hydrogen batch, x-ai/grok-4.7 azonnali) | ts=2026-11-26. A modellek trend-állításai nem ellenőrzött források: mindhárom maga jelzi, hogy friss használati adata nincs, ezért ezek általános tapasztalatnak tekintendők, nem mérésnek.*

## 1. Amiben mindhárom egyetért (erős jel: három gyártó, egymástól függetlenül)

1. **Statikus mag + vékony API, nem SPA.** A ritkán változó tartalmat (Károli, szó-lap, motívumcikk) előre kell generálni (HTML vagy JSON-blokk), és statikusan, gyorsítótárral kiszolgálni; élő lekérdezés csak a keresés, a bejelentkezés, a fizetős blokk és (Grok szerint) a saját jegyzet. A meglévő Python-generátor erre jó alap. Ez a mai 1–3 s-os első megnyitás és a lassú lekérdezések fő ellenszere.
2. **A négy dimenziót (nézet × nyelv × mélység × jogosultság) nem szabad kirenderelni.** A blokk-jegyzék legyen adat: blokkonként azonosító, nézet, nyelv, minimális mélység, jogosultság; az olvasó szűr. A mélység **olvasói beállítás**, nem három külön tartalom.
3. **Letisztult alapnézet, fokozatos elmélyülés.** Alapban a vers; a Strong, a szótár, az LXX, a hatástörténet koppintásra/kattintásra. A legnagyobb kockázat a túlzsúfolt kezdőképernyő.
4. **A fizetős tartalmat a szerver adja ki**, nem elrejtett HTML-ben/JSON-ban.
5. **A Károli-szöveg, az alap navigáció és az alapszótár maradjon ingyenes**; fizetőfal a mély, saját tudományos szintézis (motívumcikk mély blokkjai, hatástörténet, kutatói apparátus), esetleg az offline csomag és a szinkron mögé.
6. **Keresés:** magyar szó, igehely-hivatkozás, Strong-szám, motívumcím; SQLite FTS (vagy statikus index, pl. Pagefind) elég, külön keresőfürt nem kell.
7. **PWA csak szűken:** app-héj és a legutóbb olvasott fejezetek; teljes offline korpusz nem az első lépés.
8. **Most ne:** natív mobilapp, SPA-átírás, saját auth/számlázás, közösségi funkciók, forrásmegjelölés nélküli MI-válaszoló.
9. **Stabil, hivatkozható linkek** vers-, szó- és blokkszinten (Gemini, Grok kifejezetten; Sol a „közvetlen URL”-lel).

## 2. Ahol eltérnek vagy többet mondanak

| téma | Sol | Gemini | Grok |
|---|---|---|---|
| hangsúly | óvatos: előbb mérni, hol vész el az 1–3 s; egy szeleten kipróbálni | konkrét eszközök (Cloudflare Pages, Pagefind, Supabase/Clerk, Stripe, Billingo/Számlázz.hu) | offline-t alapelvárásnak tekinti; szelektív letöltés |
| jegyzet | csak igazolt igény után | ne legyen saját jegyzet-szinkron | egyszerű saját jegyzet az elejétől (az egyetlen dinamikus olvasói adat) |
| fizetés | külső szolgáltató, a határ helyét termékteszt döntse el | Stripe + magyar számlázás | SimplePay/Barion vagy Stripe, webhook → jogosultság-tábla |
| hiányzó fordítás | ne tüntessük fel kész fordításként | az angolt `[EN]` jelöléssel mutatni | angol felületet üres angol cikkekkel ne élesíteni |
| állítások | a legtöbbet „feltevésnek” jelöli | néhány ellenőrizetlen konkrétum (pl. „100–200 ms”, „a Logos 2024-ben előfizetésre állt”) | számot nem ad |

## 3. Az integrátor véleménye

**A konszenzus jó irány, és illik a projekthez.** Három okból: (a) a statikus mag éppen azt használja ki, amit most javítunk — az új lapgenerátor eleve előre generál, tehát a „statikus olvasóút” a generátor kimenetének közvetlen kiszolgálása lehet, nem új rendszer; (b) a blokk-jegyzék mint adat egyezik a már megtervezett tervezőtáblával (nézet × nyelv × mélység × jogosultság, „a jogosultság a mélység határa”); (c) a „most ne” lista egybevág a karcsúsítás tanulságával: kevesebb mozgó rész, kevesebb üzemeltetés.

**Két ponton a mi korábbi döntésünkhöz kell igazítani, ezek a te döntéseid:**
1. **Fizetőfal.** Mindhárom modell szerint a Károli-szöveg és az alapszótár ingyenes legyen, mert máshol is az. A korábbi irány („Károli-párosítás nyílt, a megjelenítés fizetős”) ezzel részben ütközik. Javaslatom: a Károli-szöveg, a navigáció és az alap szókártya ingyenes; fizetős a motívumcikkek mély blokkjai, a kutatói apparátus és később az offline csomag.
2. **Hiányzó magyar fordítás.** A Gemini az angolt `[EN]` jelöléssel mutatná. Ez ütközhet az alapnézet „csak magyar/Károli” elvével; javaslatom: alapnézetben a hiány jelölve marad (nem töltjük angollal), kutatói mélységben az angol eredeti `[EN]` jelöléssel látható.

**Óvatosság.** A trend-állítások nem mért adatok (egyik modell sem ad forrást, egy-két konkrétumuk ellenőrizetlen). A döntést a saját mérésre kell építeni: az első lépés a mai olvasó lassúságának szétmérése (adatbázis, sablon, hálózat), és egy szeleten (egy fejezet, egy szó-lap, egy motívumcikk) a statikus út kipróbálása.

**Időzítés.** Az IRANY szerint az olvasó újraépítése a generátor után jön („Utána”), és addig az olvasó-szerverre csak nagyon indokolt esetben költünk. Ez a vélemény ezért nem indít munkát; a generátor lezárása után az olvasó-újraépítés kiindulópontja.

## 4. Javasolt sorrend (az olvasó-újraépítés indulásakor)

1. Mérés: a mai olvasó első és ismételt betöltése, a lassú lekérdezések okai.
2. Statikus olvasói szelet a generátor kimenetéből: egy fejezet, egy szó-lap, egy motívumcikk, mobilbarát HTML, mélységváltóval, stabil URL-ekkel.
3. A blokk-jegyzék mint adat (`id`, nézet, nyelv, minimális mélység, jogosultság) + a fizetős blokkok szerveroldali kiadása.
4. Keresés SQLite FTS-sel (magyar szó, igehely, Strong, motívumcím).
5. Szűk PWA (app-héj, legutóbb olvasott fejezetek).

Most nem: SPA, natív app, saját auth/számlázás, közösségi funkciók, forrás nélküli MI.

## 5. Ami tőled kell
- Elfogadod-e ezt az irányt az olvasó-újraépítés kereteként.
- A fizetőfal elve (3. pont, 1.).
- A hiányzó magyar fordítás kezelése (3. pont, 2.).
