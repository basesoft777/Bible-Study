# A Fable-tanácsadó válasza: statikus, dinamikus vagy saját app az olvasónak

*Modell: Fable 5.2 (`claude-fable-5-2`), alügynökként, csak olvasott. Dátum: 2026-12-01. **Tanácsadói vélemény, nem döntés.** A kérdés: `naplok/FABLE_KERDES_OLVASO_UJRAVIZSGALAT_2026-12-01.md`; a bírált felülvizsgálat: `naplok/OLVASO_STATIKUS_UJRAVIZSGALAT_2026-12-01.md`. Egy kör, a két kiegészítő kérdéssel (6., 7.) a körön belül kiegészítve. A válasz változatlanul következik; a hivatkozott sorszámok („:44”, „:114” stb.) a felülvizsgálat akkori változatára mutatnak.*

---

**Legfontosabb javaslat:** a DT990-et ne írjátok át „élő web”-re; rögzítsetek négy szabályt és egy közös építéskulcsot, a kiadás kapuja pedig a teljes bejárás legyen, mert az egyszerre adja az előgyártást és a legtöbb néma hiba kiszűrését. Az előre-vagy-lustán kérdést két olcsó mérés döntse el (3–5 session-óra).

*Fable 5.2 (`claude-fable-5-2`), csak olvasva. Jelölés: **[R]** repó (fájl:sor), **[L]** saját, csak olvasó lekérdezés a `pardes.db`-n, **[G]** saját `gh api` lekérés (mind 2026-12-01), **[B]** saját becslés vagy következtetés (`manual`), **[T]** saját tudás, ma nem ellenőriztem. Az óraszám session-óra.*

## 1. Igaz-e a feltevés, jól mért-e a felülvizsgálat?

- **A 757-es szám nem érv a statikus út ellen.** Az M1 feltételes laptervet mér, és a hivatkozó lapterv szabálya minden útra érvényes [R: ÚJRAVIZSGÁLAT:44]. Az ajánlás indoka mégis a statikus út áraként hozza [R: :114]. [B]
- **A mai fejezetlap** szavanként csak a fő Strong-számot és a párosítás osztályát ágyazza be [R: `sablonok/fejezet.html`:2; `oldalak.py`:455]. Szócikk-szöveg nincs benne.
- **Egy lexikonfüggő elem mégis van:** a „BDB magyarul: N/M” számláló [R: `oldalak.py`:487, 606–611, 620]. Ma 8 099 héber Strongnak van magyar BDB-sora [L] a 8 557-ből [R: OFFLINE:11]. A hiányzó kb. 458 szó mindegyike lefordításakor az összes őt tartalmazó fejezetlapot átírja. Kerüljön le a lapról.
- **Hiányzó kiváltók:**
  - a minden lapba ágyazott navigáció [R: `oldalak.py`:373–414, 495];
  - a tanulmány-margójel [R: `oldalak.py`:458–460];
  - a fordított irány: egy Károli–Strong párosítás javítása hány szókártyát ír át (nem mért) [B];
  - az offline keresőindex [R: OFFLINE:44].
- **A gyakoriság túlbecsült.** A 16 sablon- és 179 adatcommit [R: :57] nem kiadás. Teljes építés csak éles kiadáskor kell, az pedig a szerkesztő kapuja. [B]
- Apró hiba: a lelet „mediánja 3”, a tábla szerint 2 [R: :3, :32].

## 2. Az 1 vCPU / 2 GB-os gép

- **Reális, de a határon.** Az 1,18 GB-os adatbázis mellé kb. 0,4–0,6 GB kell a rendszernek és a folyamatoknak. [B] A Python-folyamat memóriája nincs mérve.
- **A gyenge pont az adatcsere.** Az új adatbázis feltöltése kiszorítja a régit a memóriából; ha ugyanekkor ürítés is megy, a hideg adatbázis és az üres gyorsítótár egybeesik. [B]
- **Vitatom, hogy az indexek a hideg időn nem segítenek** [R: LASSUSAG:18]. A hideg idő zöme teljes táblaolvasás, index mellett néhány lap olvasandó. [B, nem mért]
- **Kihagyott kar: külön olvasói adatbázis.** A `pardes.db`-ben munkatáblák is ülnek (`heti_keret`, `jeloltek`, `lapgen_*`, `auditok`) [L]. A származtatott fájl méretét nem tudtam mérni (a `dbstat` nincs befordítva [L]); a mérés 0,5–1 óra.
- **Előbb mérendő (2–3 óra):** WSL-ben 2 GB / 1 CPU korláttal, az N230–N232 indexekkel, 200 véletlen cím gyorsítótár nélkül; az adatcsere utáni első kérések; a folyamat memóriája.
- **Küszöb [B]** (gyorsítótár nélküli lap, p95):

| mért érték | következmény |
|---|---|
| 0,5 s alatt, az adatbázis a memóriában marad | a lusta út elég |
| 0,5–2 s | a forró halmaz előre készül (1 189 fejezet + kb. 2 000 gyakori szó) |
| 2 s fölött, vagy az adatbázis nem fér be | a szókártyák is előre készülnek (a mai DT990) |

## 3. Felváltja-e a lemez-gyorsítótár az előgyártást?

- **Elvben igen, a mai lapokkal nem.** Négy akadály:
  - **`Vary: Cookie` és sütiből olvasott réteg** [R: `alkalmazas.py`:130, 173]. Az nginx sütiváltozatonként tárol. A Cloudflare a `Vary: Cookie`-t nem veszi figyelembe, tehát rossz réteget adhat. [T]
  - **Robotcsapda.** Minden szó külön paraméteres címre mutat [R: `fejezet.html`:2], és mindegyik teljes fejezetlapot gyárt. A `token_strong`-ban 478 147 különböző (vers, Strong) pár áll [L]. 80 KB-os lappal [R: OFFLINE:43] ez kb. 38 GB, a lemez 20 GB. [B]
  - **A belépett olvasó** a süti miatt megkerüli a gyorsítótárat, így a fizető kapja a leglassabb utat. Ezt csak a nyilvános váz + API-ból jövő fizetős blokk oldja meg, ami a DT990 szövege. [B]
  - **Ürítés.** A nyílt nginxben nincs beépített ürítés [T]; a teljes ürítés a Flask-kiesés elleni védelmet is eldobja.
- **Következtetés:** a D útnak ugyanaz az átalakítás kell, mint a statikusnak [R: FABLE_VALASZ 11-30:26–27]. A felülvizsgálat ezt nem árazta be.
- **Jobb a `proxy_cache`-nél: fájl-kiírás építéskulcs szerinti könyvtárba.** [B]
  - A Flask a nyilvános lapot fájlba írja, az nginx `try_files`-szal adja.
  - A könyvtár neve a mai gyorsítótár-kulcs [R: `alkalmazas.py`:151–152]; új kulcs új könyvtár, ürítés nincs.
  - Az előgyártás ennek a bejárása. A fejezetek 1 189 × 25–91 ms ≈ 0,5–2 perc [B, a LASSUSAG számaiból].
  - Az offline csomag ugyanezekből a fájlokból épülhet; a `proxy_cache` fájljaiból nem.

## 4. Az offline csomag alakja

- **Vakfolt:** az építési időt a szókártyák adják (14 347 × 92–275 ms ≈ 22–66 perc [B]), és a D2 szerint ezek előrenderelve mennek a csomagba [R: OFFLINE:57]. A D út csak a fejezetek 1–2 percét spórolja meg.
- **A darabhash sablonváltásnál nem véd.** Minden darab hash-e változik, minden offline olvasó újra letölti a kb. 80 MB-ot. A szerkesztő aggálya itt a legerősebb, és az olvasó fizeti. [B]
- **A DT983 méretei adatalakra szólnak;** előrenderelve kb. 95 MB [R: OFFLINE:196]. Az ingyenes alapszótár 1,44 MB-ja csak adat lehet, tehát kliensoldali megjelenítő eleve van. [B]
- **Javaslat:** a szókártya adatként menjen (23–25 MB), és ugyanaz a kis kliensoldali megjelenítő rajzolja a koppintásra nyíló kártyát online is. Szerveroldali HTML csak a keresőnek szánt `/szo/` lap ingyenes részéhez marad; a kettőt 50 kártyás aranyminta-összevetés fogja. Többlet 8–14 óra. [B]
- Ha az „egy renderelő” elv erősebb, a (c) csomag csak a kártyasablon megállapodása után adható ki.

## 5. Az app

- **A sorrend jó, az időzítés nem.** Az iOS-próbának legalább 7 nap naptári átfutása van, és nem függ az újraírástól: most induljon (2–3 óra + várakozás). [B] Várhatóan átmegy [R: OFFLINE:160, 222].
- **A 34–68 óra alábecsült:** két áruházi fizetéssel és nyugta-ellenőrzéssel 50–100 óra. [B]
- **A vékony héj olcsóbb:** Androidon 3–6, iOS-en 8–15 óra [B]. Az iOS-kockázat az áruházi elutasítás és a fizetési szabály, nem a munka. [T]

## 6. Hibalehetőség: a 4.1 táblája

- **A szerkesztő érzése helyes, a tábla számolása viszont a D útnak kedvez.** A „kiadás-azonosító mint kulcs” nem a D sajátja: a statikus útnak ugyanígy jár (építéskulcsos könyvtár). Ezzel az A és a D lépésszáma kiegyenlítődik. [B]
- **Nem a lépések száma számít, hanem a tartalom önállóan verziózott másolatainak száma.** Ez minden webes úton ugyanannyi: forrás, VPS-fájl vagy -gyorsítótár, Cloudflare, service worker, offline csomag. [B]
- **A döntő különbség a táblában nincs benne: mikor derül ki a hiba.**
  - Előgyártásnál a kapu a közzététel előtt a teljes kimenetet látja: minden hivatkozás, minden fizetős blokk-azonosító.
  - Lusta útnál a lap élesben, az első kéréskor születik. A „fizetős tartalom a gyorsítótárban” kapu [R: 4.1] csak mintát lát, a hibás lap a kapu után keletkezhet.
  - A legdrágább hibára (fizetős tartalom nyilvánosan) tehát az előgyártás kapuja teljes, a lusta úté nem. [B]
- **Ebből következik a javaslat:** a kiadási kapu járja be a teljes címlistát. Ha bejárta, a lapok már el is készültek, vagyis az előgyártás a kapu mellékterméke, nem külön költség. [B]
- **Hiányzó néma hibák:**
  - **rétegkeveredés** a süti miatt (3. pont);
  - **régi service worker új adattal:** ez appverzió-eltérés a weben is, a tábla „–”-t ír [R: 4.1];
  - **kevert darabok a készüléken:** félbemaradt frissítés után két kiadás darabjai együtt;
  - **eltérő keresési találat azonos kiadáson:** a szerver magyar szótövezéssel keres [R: DONTESEK DT129 (5)], a kliens saját indexszel. Ezt a kiadás-azonosító nem fogja meg, csak közös kérdéslista-teszt;
  - **robot által megtöltött gyorsítótár**, és a jegy lejárata rossz készülékórával.
- **Gépi kapuk, sorrendben [B]:**
  - egy építéskulcs a lapban, a válaszfejlécben, a manifestben, a service worker tárnevében és az adatbázisban;
  - telepítés utáni füstteszt a Cloudflare-en át;
  - a kliens a manifestet atomian cseréli, kulcseltérésnél jelez;
  - 50 kártyás és 50 keresési kérdéses összevetés online és csomagból.
- **Legkevesebb néma hiba:** nem az A vagy a D, hanem az építéskulcsos könyvtár teljes bejárással. A legtöbb a C és az UBA-fork útnál van; ebben a tábla helyes.

## 7. UniqueBible

- **(a) Licenc: helyes.** A GitHub-metaadat `GPL-3.0` [G]. Egy terjesztett fork forrását ki kell adni, ez ütközik a „kód nem nyílt” iránnyal [R: 3.1]. Pontosítás: a GPL (nem AGPL) a saját szerveren futtatást nem tekinti terjesztésnek, de ez nem segít, mert a cél a készülékre kerülő app. [T] A külön fájlban adott adatmodul zártsága jogászi kérdés.
- **(b) Modulformátum:** a `Lexicon(Topic, Definition)` leírást nem ellenőriztem külön [R: 3.1]. A lényeg áll: egy szócikk egy HTML, a blokk-jegyzék mélysége és jogosultsága nem fér bele.
- **(c) Platform, karbantartás: helyes, és rosszabb.**
  - Python 9,0 MB + JavaScript 1,8 MB kód, 188 csillag [G]. Az utolsó öt commitból négy a README-t írta (2026-06-22 … 11-30) [G].
  - A README az utódokhoz küld. Ezek GitHub-metaadata nem mutat licencet: `biblemateweb` 4 csillag, `biblematedesktop` 1 csillag [G]. Licenc nélkül egyik sem vehető át.
  - Áruházi mobilapp nincs [R: 3.1], tehát a legfontosabb követelményt (mobil offline) nem adja.
- **(d) Megspórolt óra:** a 4–8 óra felső korlát. A mobil offline, a fizetés és a jegy felől nézve a megtakarítás nulla, miközben egy 9 MB-os idegen, kifutó kódbázis karbantartása jön. [B] **Fork ne legyen.**
- **Modul-export a szabad rétegre: most ne.** 3–6 óra reális, de új nyilvános terjesztési csatorna (külső közlés, a szerkesztő döntése), újabb verziózott másolat a 6. pont értelmében, és a közönsége nem a magyar olvasó. Egy sor feljegyzés. [B]
- **A „ne nulláról” jó válasza** nem idegen app, hanem a saját webes olvasó becsomagolása (5. pont) és a UBA szemlélete: modulonkénti adatfájl, ami a 4. pont adatalakja. [B]

## 8. Egyéb

- **Az ajánlás iránya védhető, a megfogalmazása nem.** A kezdeti munka azonos (21–34 óra) [R: :108]; a statikus folyamatos költségét túlbecsüli, a dinamikusét alábecsüli. Egy egynapos döntést mérés nélkül átírni nem indokolt. [B]
- **A DT990 pontosítása elég, négy szabállyal:**
  - a nyilvános lap csak a címtől és az építéskulcstól függ, sütitől nem;
  - a fejezetlap szócikk-adatot és lexikon-számlálót nem ágyaz be;
  - a panel a kliensben nyílik, paraméteres lapcím nincs;
  - a fizetős blokk csak API-ból jön.
- **A legvalószínűbb végállapot a vegyes út:** a fejezetek előre, a szókártyák adatból vagy lustán. A felülvizsgálat ezt nem vette föl. [B]
- **Az 5 000 lapos próbaépítést ne húzzátok ki** [R: :127]: 1 óra, és a kapu-bejárás idejét és memóriáját is megadja.
- **A Cloudflare-ürítés elhagyható:** rövid HTML-lejárat (ma 300 s [R: `alkalmazas.py`:170]) és építéskulcsos ETag mellett a lap magától frissül. [B]
- A kjvstudy.org gyenge ellenpélda (kis adatbázis, nincs fizetős réteg) [R: :76]. A Workers + R2-t a DT974 után nem nyitnám újra. A 17–27 órás offline-becslés forrás nélküli [R: :110].

## Javaslattábla (F255)

*Az F255 illesztette be, a fenti szöveg változatlan; az állapot forrása a repó (origin/main 65f4080f), a bizonyíték nélküli és a bizonytalan sor `N-F255a`: döntésre vár; lista: `naplok/F255_fable_javaslatok_bizonyitek_nelkul.md`.*

<!-- JAVASLAT-MUTATO -->
| # | javaslat | állapot | bizonyíték |
| --- | --- | --- | --- |
| O1 | A DT990-et ne írják át „élő web”-re, hanem négy szabállyal pontosítsák. | DT1007 | DT1007; IRANY „Rád vár” |
| O2 | A lexikonszámláló kerüljön le a fejezetlapról. | DT1007 (2) | DT1007 |
| O3 | Közös építéskulcs a lapban, a fejlécben, a manifestben, a service workerben és az adatbázisban. | N-F255a (O3) | bizonytalan: csak a felülvizsgálat vette át |
| O4 | A kiadási kapu a teljes címlistát járja be. | N-F255a (O4) | bizonytalan: csak a felülvizsgálat vette át |
| O5 | Az előre vagy lustán kérdést VPS-mérés döntse el. | DT1007 (nyitva hagyva) | DT1007: „a VPS-mérés … dönti el” |
| O6 | Az 5 000 lapos próbaépítést ne húzzák ki. | DT1007 (nyitva hagyva) | DT1007 |
| O7 | Mérni a munkatáblák nélküli, külön olvasói adatbázist. | N-F255a (O7) | nincs bizonyíték |
| O8 | A Flask írja fájlba a lapot építéskulcsos könyvtárba, az nginx `try_files`-szal adja. | N-F255a (O8) | nincs bizonyíték |
| O9 | A szókártya adatként menjen, kliensoldali megjelenítővel. | DT1007 (nyitva; a próbalap után) | IRANY „Rád vár” |
| O10 | Az iOS főképernyős offline próba most induljon. | DT1007 (a próbalap utánra) | IRANY „Rád vár” |
| O11 | Ha app kell, vékony héj a webes olvasón saját app helyett. | N-F255a (O11) | bizonytalan: az IRANY csak a „saját app most nem”-et mondja |
| O12 | További gépi kapuk: füstteszt Cloudflare-en át, atomi manifestcsere, 2×50 összevetés. | N-F255a (O12) | nincs bizonyíték |
| O13 | UniqueBible-fork ne legyen. | lezárva: az IRANY olvasó-pontja követi („UniqueBible-fork nem (GPL-3.0)”) | külön DT-sor nincs |
| O14 | A UniqueBible-modulexport most ne, csak feljegyzés. | DT1007 (nyitva; a próbalap után) | IRANY „Rád vár” |
| O15 | A Cloudflare-ürítés elhagyható rövid HTML-lejárattal és ETag-gel. | N-F255a (O15) | nincs bizonyíték |
<!-- /JAVASLAT-MUTATO -->
