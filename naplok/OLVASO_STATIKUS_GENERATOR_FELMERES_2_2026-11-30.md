# Statikus olvasó kész eszközzel — második, hosszabb felmérés

*Webes és repó-felmérés, 2026-11-30, az integrátor (local_25dec3c6) alügynöke (claude-opus-5-5). A szerkesztő kérésére: „keressünk újra statikus gyártókat / nem létezik hogy nincs ilyen , sajnálok rá ennyi üzemidőt”; „inkább tartson tovább a kutatás”. proveniencia: scope=web+repó | forras=a lenti [n] URL-ek és repófájlok | ts=2026-11-30. Csak felmérés: semmi nem települt, a repóba az alügynök nem írt. Az első felmérés: `naplok/OLVASO_STATIKUS_GENERATOR_FELMERES_2026-11-30.md`.*

**Lelet:** a statikus olvasóhoz nem kell új sablon. A repóban már megvan a Flasktól független lapgyár (`oldalak.OldalGyar`) és egy export-váz (`eszkozok/olvaso_szerver/export.py`, #76 M2), amely ugyanazokból a sablonokból ír lapot, mint a szerver. Az út 2,5–4 session-óra a 8–12 helyett (kb. 60–75%-kal kevesebb). Csak gyorsítótárral (Cloudflare + nginx, generátor nélkül) 1–1,5 óra, de az nem valódi statikus réteg.

## A döntő lelet a repóban

- **Export-váz:** az `eszkozok/olvaso_szerver/export.py` szerver nélkül ír fejezet-lapot (`gyar.fejezet_lap(...)`); a docstringje szerint a teljes statikus változat (összes szó-lap, hivatkozások) „külön feladat”. Ez a hiányzó rész, nem a sablon.
- **`pardes.db` mérete: 1,18 GB** (`naplok/OLVASO_LASSUSAG_MERES_2026-11-30.md`, `epites_ts` 2026-11-22).
- **Mért meleg lapidők** (ugyanott): fejezet 25–91 ms (a leghosszabb 273 ms), szó-lap 92–275 ms, motívumcikk 13–20 ms; hidegen az első kérés 0,7–14 s.
- **A lap sütitől és paramétertől függ** (`alkalmazas.py:147–174, 218–226`): a réteg (`pardes_reteg` süti, `?reteg=`) és a szint változtatja a HTML-t, ezért ma `Vary: Cookie` és `Cache-Control: public, max-age=300` megy ki; a fejezetnek `?szo=`, `?ful=`, `?biblia=`, a szó-lapnak `?vers=` változata is van. Mindkét statikus útnál ez a fő buktató.

## Összevető tábla

A becslés session-órában értendő, nem mérés.

| Megoldás | Verzió / dátum | Licenc | Nálunk megírandó | Amit ingyen ad | Buktató |
|---|---|---|---|---|---|
| **Saját befagyasztó a meglévő lapgyárra** (az `export.py` bővítése) | repó, #76 M2 | saját | 2,5–4 ó: URL-felsorolás a DB-ből, párhuzamos író, nginx `try_files` élő tartalékkal, réteg- és paraméterkezelés, kapu | minden sablon és lapgyártó kód kész; a hivatkozások szerver-abszolútak, `…/index.html` elrendezéssel nem kell átírni őket | a query-változatok nem fagyaszthatók; a réteg kliensoldalra vagy élőbe kerül |
| **Frozen-Flask** | 1.0.2, 2024-02-09 [1]; utolsó commit 2024-11-12 [1b] | BSD-3 [1] | ugyanannyi, +0,5 ó betanulás | URL-generátorok, `url_for`-követés, `skip_existing`, időbélyeges újrafagyasztás [2] | a query stringet levágja [2]; egyszálú, a párhuzamítás nyitott [5]; „150K lap után nagyon lassú”, egy jelentés szerint ~6000 után [3]; a javítás (#139) 2024-07-19 óta a main-ben, PyPI-kiadásban nincs [1][4] |
| **wget / HTTrack tükör** | [nem találtam aktuális verziót] | GPL | 0,5–1 ó + utólagos javítás | a futó appból bejárással tükör | a wget elveti/összevonja a query-t, a HTTrack hash-elt fájlnevet ad; csak a linkelt lapot találja; JS nincs [8] |
| Flask-Static / fss | 0.1 (2011), 0.2.1 (2014) [7] | BSD / Apache | – | – | halott projektek |
| django-distill (összevetés) | 4.0.6, 2026-09-30 [6] | MIT | (Django kellene) | a Frozen-Flaskkal azonos minta, karbantartva | nem Flask |
| **Cloudflare Cache Rule + nginx `proxy_cache`** | CF-dokumentáció 2026-08…11 [9–16]; nginx [19] | szolgáltatás; nginx BSD | 1–1,5 ó: `s-maxage` és `Cache-Tag` fejléc, süti nélküli publikus lap, 1 szabály, nginx-blokk, előmelegítő bejáró | HTML a CDN-élen, címkés ürítés ingyen is [9]; az nginx lemezcache lejárt lapot is ad, ha a Flask áll [19] | nem statikus: a ritkán kért lapot a CF LRU-val kiüríti, a megtartás nem állítható [12], hideg kérés jut az originre (mérve 1–14 s); a Cache Reserve fizetős [13]; a `Vary: Cookie` szétszabdalja a cache-t [16] |
| sql.js-httpvfs (phiresky) | npm 0.8.12, 2022-09-23; push 2024-08-06 [21] | Apache-2.0 | 6+ ó: kliensoldali nézetek újraírása | csak olvasható SQLite HTTP Range-dzsel | demószintű; nincs cache-ürítés; lekérdezésenként 7 lapolvasás, join 10–20 GET [21]; a CF Free 512 MB fölött nem cache-el [15] |
| sqlite-wasm-http | npm 1.2.0, 2023-12-12 [22] | ISC | mint fent | hivatalos SQLite WASM-ra épül | „Experimental”; COOP/COEP fejléc kell [22] |
| Datasette Lite | aktív (push 2026-11-28) | Apache-2.0 | – | – | a teljes DB-t letölti; a Range-kérés 2022 óta nyitott [24]; 1,18 GB-ra alkalmatlan |
| Datasette (+ `datasette-template-sql`) | 0.65.6 stabil, 1.0a44 2026-11-23 [25] | Apache-2.0 | 6–10 ó: sablonok újraírása | `{slug}.html` útvonal, `sql()` a sablonban [25] | ugyanaz a sablonmunka; nincs beépített statikus export |
| SQLPage | v0.48.0, 2026-11-12 [26] | MIT | 8+ ó | lap SQL-ből | csak szerver, statikus kimenet nincs [26] |
| Evidence.dev | 40.1.8, 2026-02-06 [27] | MIT | 8+ ó | sablonlap, statikus build | dashboard-szemlélet [27] |
| Observable Framework | v1.13.4, 2026-03-02 [28] | ISC | 8+ ó | `[param].md`, `dynamicPaths` [28] | laponként külön folyamat [28]; dashboard-szemlélet |
| Quarto | v1.11.9, 2026-10-30 | MIT/GPL [nem ellenőrizve] | 10+ ó | – | soronkénti lap nincs beépítve [29] |
| Bolls (bain) | aktív, push 2026-11-30 [30] | GPL-3.0 | 15+ ó: adatport | olvasó, szótár-előugró, MyBible-import [30] | Django + PostgreSQL + SPA, nem statikus; a motívumcikk nem fér bele; a GPL-es kliens-JS ütközhet a „kód nem nyílt” elvvel |
| STEPBible (step) | push 2026-11-25 [31] | BSD-3 | 20+ ó | teljes tanulmányozó felület | Java/Tomcat/Lucene, nehéz [31] |
| Bible SuperSearch | kliens 6.1.1 [32] | GPL-3 (egy harmadik fél „nem kereskedelmi”-t ír) [32] | nem illik | Strong-keresés | PHP; a licenc tisztázatlan |
| browserbible-3 | utolsó kódcommit 2019-02-03 [33] | MIT | nem illik | böngészős statikus olvasó USFM-ből | nem karbantartott |

## Esettanulmány: kjvstudy.org [34]

Ugyanez az architektúra (Python, Jinja2, SQLite-keresés, Strong).
- 2026-02-01: ~1 277 lapot (kezdőlap, könyv, fejezet) előre renderelt a saját app tesztkliensével, 251 soros szkripttel, szálkészlettel; az nginx a fájlt adta, minden más egy FastAPI-hoz ment; a szó- és verslapok élőben maradtak.
- 2026-06-24: a kézi slug-lista elcsúszott, a generátor 404-es URL-eket írt és a lapok többségét kihagyta; javítás: az URL-ek a kanonikus adatból.
- 2026-04-10 és 07-06: előbb az nginx kikerült, aztán a statikus réteg is törlődött.
- Tanulság: a tesztkliens + URL-lista minta kb. 250 sor; az URL-listát az adatból kell venni, kapuval; a statikus réteg karbantartási teher, ha a meleg app amúgy is gyors.

## Rangsor a legkevesebb saját munka szerint

1. **Cache a futó app előtt** (1–1,5 ó): a legkevesebb kód, de nem statikus olvasó. A hosszú farok (13 525 szó-lap, 31 102 vers-lap) Free csomagon az LRU miatt originre kerül, nginx lemezcache nélkül hidegen 1–14 s-mal. Gyors első lépésnek jó, a lassúságot magában nem oldja meg.
2. **Saját befagyasztó a meglévő `OldalGyar`-ra, hibrid kiszolgálással** (2,5–4 ó). **Ez az ajánlás.** A statikus olvasót ez adja a legkevesebb új kóddal, 5–9 órával kevesebbel a 8–12-nél. nginx: `try_files $uri $uri/index.html @flask`; a query-s kérés, a keresés, a belépés és a fizetős blokk élőben; rá az 1. pont Cloudflare-szabálya a fájlokra (+0,5 ó). A Frozen-Flask nem csökkenti a munkát (a PyPI-változatból hiányzik a teljesítményjavítás, a query-t eldobja, egyszálú); egy saját, 150–250 soros, párhuzamos író legalább ugyanannyi, és a lapgyár közvetlen hívásával a Flask-réteg is kimarad.
3. **wget-tükör** (0,5–1 ó, törékeny): csak az elérhető linkeket menti, a query-változatot elrontja; ellenőrzésre jó, alapnak nem.
4–7. Datasette, SQLPage, Evidence, Observable, Quarto: mind új sablonokat kér, vagyis ugyanazt a 8–12 órát vagy többet.
8. Böngészős SQLite: csak akkor kellene, ha a keresés is statikus lenne; az elfogadott irányban élő marad.
9. Bibliai olvasók: lecserélnék az olvasót, nem újrahasznosítanák; adatport és motívumcikk miatt 15+ ó.

**Építési idő becslése** (a mért meleg időkből, nem mérés): 1 189 fejezet × ~0,1 s + 13 525 szó-lap × ~0,2 s ≈ 45–50 perc egy folyamatban; a 31 102 vers-lappal kb. +1,7 óra; 8 folyamattal kb. 10–20 perc. Az N230–N232 indexek a meleg időt harmadára-felére vinnék. Előtte a DB-t az OS-cache-be érdemes olvasni.

## Kockázatok

- **Réteg és szint:** a statikus lap csak az alapréteget hordozhatja; a rétegváltás kliensoldali (CSS/JS) vagy élő legyen, különben a mai süti-alapú működés eltörik. A CF 2026-07-02 óta minden csomagban kezeli a Vary-t [16], de a süti szerinti változat szétszabdalja a cache-t; Willison mintája a süti nélküli publikus domain [18].
- **Query-változatok** (`?szo=`, `?ful=`, `?biblia=`, `?vers=`): élőben maradnak; ha gyakoriak, kisebb a statikus nyereség.
- **Lapszám a Cloudflare-tárhelyen:** Pages és Workers Static Assets Free 20 000 fájlig, fizetősben 100 000-ig [20]. A 15–50 ezer lap a VPS nginx-én, Cloudflare mögött ingyenes; a Cloudflare-tárhely csomagdöntés (pénz: a szerkesztőé).
- **Cloudflare Free korlátai:** minimális edge TTL 2 óra [11], 10 cache-szabály [10]; címke-, előtag- és hostname-ürítés percenként 5 kéréssel, URL-ürítés másodpercenként 800 URL-lel [9]; mért ürítési idő P50 149 ms (2024) [17]; a Tiered Cache csak a Smart topológiában ingyenes [14].
- **URL-lista elcsúszása** (a kjvstudy hibája): a felsorolás a DB-ből jöjjön, és kapu vesse össze a szerver útvonalaival.
- **A szerver ma nem tömörít** (mért, 6–10× a nyereség): statikusan `gzip_static`, a CDN-en élen tömörítés.

## Nyitott kérdések

1. A 31 102 vers-lap statikus legyen, vagy fejezet + horgony + `/r/vers` töredék? (felezi a lapszámot)
2. A rétegváltás kliensoldalra kerüljön, vagy maradjon élő útvonal?
3. A Cloudflare-szabály felvétele fiókművelet: a szerkesztőé.
4. Az 1–1,5 órás cache-lépés menjen-e előre gyorsjavításként a befagyasztó előtt?

## Források (mind 2026-11-30-án lekérve)

[1] https://pypi.org/pypi/Frozen-Flask/json · [1b] https://github.com/Frozen-Flask/Frozen-Flask · [2] https://frozen-flask.readthedocs.io/en/latest/ · [3] https://github.com/Frozen-Flask/Frozen-Flask/issues/93 · [4] https://github.com/Frozen-Flask/Frozen-Flask/pull/139 · [5] https://github.com/Frozen-Flask/Frozen-Flask/issues/124 · [6] https://pypi.org/pypi/django-distill/json · [7] https://pypi.org/pypi/Flask-Static/json, https://pypi.org/project/fss/ · [8] https://anarc.at/services/archive/web/, https://www.httrack.com/html/cmdguide.html · [9] https://developers.cloudflare.com/cache/how-to/purge-cache/ · [10] https://developers.cloudflare.com/cache/how-to/cache-rules/ · [11] https://developers.cloudflare.com/cache/how-to/edge-browser-cache-ttl/ · [12] https://developers.cloudflare.com/cache/concepts/retention-vs-freshness/ · [13] https://developers.cloudflare.com/cache/advanced-configuration/cache-reserve/ · [14] https://developers.cloudflare.com/cache/how-to/tiered-cache/ · [15] https://developers.cloudflare.com/cache/concepts/default-cache-behavior/ · [16] https://developers.cloudflare.com/cache/concepts/vary/, https://developers.cloudflare.com/changelog/post/2026-07-02-vary-for-cache-rules/ · [17] https://blog.cloudflare.com/instant-purge/ · [18] https://til.simonwillison.net/cloudflare/cloudflare-cache-html, https://simonwillison.net/2024/Jan/7/page-caching-and-custom-templates-for-datasette-cloud/ · [19] https://nginx.org/en/docs/http/ngx_http_proxy_module.html · [20] https://developers.cloudflare.com/pages/platform/limits/, https://developers.cloudflare.com/workers/platform/limits/ · [21] https://github.com/phiresky/sql.js-httpvfs, https://phiresky.github.io/blog/2021/hosting-sqlite-databases-on-github-pages/ · [22] https://github.com/mmomtchev/sqlite-wasm-http · [24] https://github.com/simonw/datasette-lite/issues/28 · [25] https://docs.datasette.io/en/latest/custom_templates.html, https://datasette.io/plugins/datasette-template-sql · [26] https://sql-page.com/, https://github.com/sqlpage/SQLPage · [27] https://github.com/evidence-dev/evidence · [28] https://observablehq.com/framework/params · [29] https://andrewheiss.com/blog/2024/11/04/render-generated-r-chunks-quarto · [30] https://github.com/Bolls-Bible/bain · [31] https://github.com/STEPBible/step · [32] https://wordpress.org/plugins/biblesupersearch/, https://sourceforge.net/projects/biblesuper/files · [33] https://github.com/digitalbiblesociety/browserbible-3 · [34] https://github.com/kennethreitz/kjvstudy.org/commit/2ab3dfa142 (ill. c65a1e11a8, 9e20b9a067, facdcf4701)
