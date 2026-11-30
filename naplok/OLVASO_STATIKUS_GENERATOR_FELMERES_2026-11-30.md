# Statikus lapgyártók és statikus keresés — felmérés

*Webes felmérés, 2026-11-30, az integrátor (local_25dec3c6) alügynöke (claude-opus-5-5), a szerkesztő kérésére: „van olyan megoldás ami legyárt ennyi statikus léapot, kutassunk utánna , nem muszály megirni, hátha van profi megoldás”. proveniencia: scope=web | forras=a táblákban jelölt URL-ek | ts=2026-11-30. Csak felmérés: semmit nem telepített, nem töltött le, a repóba nem írt. Hivatkozza: `naplok/OLVASO_DESIGN_MUNKAFOLYAMAT_2026-11-30.md` 5. pont.*

**Lelet:** a Biblialex-lapokat egyetlen kész eszköz sem gyártja le. A legkisebb saját kódot a meglévő Python-generátor adja, Jinja2-sablonokkal és a Pagefind Python-API-jával; a sablonok, az indexelés és a PWA együtt kb. 8–12 session-óra. A tartalék út a Hugo; a legközelebbi mért adat erre: 49 286 lap 111 másodperc alatt (2023).

## 1. Általános statikus oldalgenerátorok

| Eszköz | Verzió | Licenc | Építési idő ennyi lapra | Lapgyártás adatból | i18n / RTL | Illeszkedés a Python-adathoz | Karbantartottság |
|---|---|---|---|---|---|---|---|
| **Hugo** (Go) | v0.171.0, 2026-11-30 ([releases](https://github.com/gohugoio/hugo/releases)); a Wikipédián még 0.170.1, 2026-11-17 ([wiki](https://en.wikipedia.org/wiki/Hugo_(software))) | Apache-2.0 ([wiki](https://en.wikipedia.org/wiki/Hugo_(software))) | 49 286 lap 111 s alatt, a lapozósablon javítása után; előtte 12 403 lap 600 s ([fórum, 2023](https://discourse.gohugo.io/t/building-a-site-with-50-000-pages-taking-a-very-long-time/43037?page=4)). Kb. 50 ezer lapnál memóriahiány 64 GB-os gépen is ([fórum](https://discourse.gohugo.io/t/i-think-im-out-of-memory-again-50k-site-build-failing-on-v115-4-to-v118-2-with-300gb-of-memory-used/45995)). | Van: tartalomadapter (`_content.gotmpl`). A doksi példája távoli JSON-t olvas; helyi JSON vagy CSV használatát nem igazoltam ([doksi](https://gohugo.io/content-management/content-adapters/)) | Van: nyelvenként `direction: rtl`, a `dir` attribútum viszi a lapra; a `languageDirection` 0.158 óta elavult ([doksi](https://gohugo.io/configuration/languages/)) | Közepes: SQLite → JSON export kell, a sablonok Go-ban újraírva | Aktív, havi kiadások |
| **Zola** (Rust) | v0.23.6, szeptember 12., az év nem látszik ([releases](https://github.com/getzola/zola/releases)) | MIT, 0.22 után EUPL-1.2 ([repo](https://github.com/getzola/zola)) | [nem találtam] | Gyenge: lap csak `.md` fájlból; a `load_data` csak sablonba tölt ([doksi](https://www.getzola.org/documentation/templates/overview/)) | „Alapszintű” többnyelvűség; RTL: [nem találtam] ([repo](https://github.com/getzola/zola)) | Gyenge: rekordonként egy `.md` fájl kellene | Aktív |
| **Eleventy** (JS) | 3.1.8 stabil, 4.0.0-alpha.12 ([doksi](https://www.11ty.dev/docs/pages-from-data/)) | MIT ([repo](https://github.com/11ty/eleventy)) | 4000 Markdown-fájl 1,93 s; ugyanott Hugo 0,68 s, Astro 22,9 s (2022-es mérés; [doksi](https://www.11ty.dev/docs/performance/)). 15–50 ezer lapra: [nem találtam] | Van: lapozás `size: 1`-gyel, rekordonként egy lap ([doksi](https://www.11ty.dev/docs/pages-from-data/)) | i18n bővítménnyel; RTL: [nem találtam] | Közepes: JSON export kell | Aktív. A növekményes építés csak helyi fejlesztésre; CI-ben teendőlistán ([doksi](https://www.11ty.dev/docs/usage/incremental/)) |
| **Astro** (JS) | astro@7.4.13, nov. 18., az év nem látszik ([releases](https://github.com/withastro/astro/releases)) | MIT ([repo](https://github.com/withastro/astro)) | 10 000 lap 18 s, M2 Max, saját közlésű mérés ([dev.to](https://dev.to/johalputt/benchmark-astro-5-vs-hugo-0120-vs-jekyll-4-for-static-site-build-time-and-bundle-size-5bfl)) | Van: Content Layer betöltők; cél a „tíz- és százezres” lapszám ([blog](https://astro.build/blog/content-layer-deep-dive/)) | [nem ellenőriztem] | Közepes–gyenge: Node-lánc és komponensmodell, a projekttől idegen | Aktív |
| **Pelican** (Python) | 4.12.0, 2026-04-20 ([PyPI](https://pypi.org/project/pelican/)) | **AGPLv3+** ([PyPI](https://pypi.org/project/pelican/)) | [nem találtam] | Blogra szabott; adatból lapgyártás: [nem találtam] | [nem ellenőriztem] | Jinja2-alapú, Python | Aktív; az AGPL kockázat, mert a kód nem nyílt |
| **MkDocs** (Python) | 1.6.1 (2024-08-30); 2.0.dev6 (2026-09-15) csak előzetes ([PyPI](https://pypi.org/project/mkdocs/)) | BSD-2 ([PyPI](https://pypi.org/project/mkdocs/)) | [nem találtam] | Dokumentációra szabott | – | – | Bizonytalan: a Material téma karbantartási módban, a 2.0 nem kompatibilis vele ([blog](https://squidfunk.github.io/mkdocs-material/blog/2026/02/18/mkdocs-2.0)). **Nem javasolt.** |
| **Jinja2 + saját szkript** | Jinja2 3.1.6, 2025-03-05 ([PyPI](https://pypi.org/project/Jinja2/)) | BSD ([PyPI](https://pypi.org/project/Jinja2/)) | Közvetlen mérés: [nem találtam]. Tájékozódásnak egy Python-generátor (Bengal) saját mérése: 10 000 lap kb. 35 s, legjobb esetben ([benchmark](https://lbliii.github.io/bengal/docs/about/benchmarks/index.txt)) | Teljes: közvetlenül SQLite-ból és TSV-ből | A sablon kézben van: `dir` és `lang` | **Natív**: a meglévő lánc folytatása | Stabil, lassú kiadási ütem |

## 2. Kliensoldali keresés

| Eszköz | Verzió | Licenc | Magyar | Héber | Görög | Méret, offline |
|---|---|---|---|---|---|---|
| **Pagefind** | v1.6.0, 2026-11-01 ([releases](https://github.com/CloudCannon/pagefind/releases)) | [nem találtam a lapon] | Szótövezés és UI-fordítás ([doksi](https://pagefind.app/docs/multilingual)) | UI-fordítás, **nincs szótövezés** ([doksi](https://pagefind.app/docs/multilingual)) | Szótövezés ([doksi](https://pagefind.app/docs/multilingual)) | 10 000 lapnál a teljes letöltés < 300 kB ([főlap](https://pagefind.app/)); teljesen statikus, offline működést a forrás nem mond ki. **Python-API** (`add_html_file`, `add_custom_record`; [doksi](https://pagefind.app/docs/py-api/)) |
| **FlexSearch** | 0.8.2, dátum nem látszik | Apache-2.0 | Előre beállított nyelv: [nem találtam]; saját szótövező beköthető | Héber karakterkészlet, `rtl: true` | Görög karakterkészlet | Tartós index IndexedDB-ben ([repo](https://github.com/nextapps-de/flexsearch)) |
| **Lunr + lunr-languages** | lunr-languages 1.22.0 | [nem ellenőriztem] | Van ([README](https://cdn.jsdelivr.net/npm/lunr-languages@1.22.0/README.md)) | Van | Van | Teljes index letöltése; nagy korpuszra mérés: [nem találtam] |
| **Stork** | – | – | – | – | – | Leáll: a szerző befejezi ([repo](https://github.com/jameslittle230/stork)) |

A héber magánhangzó-pontok (nikkud) és a görög ékezetek egységesítésére a Pagefindnél forrás nincs; próbaindexen nézendő.

## 3. Kifejezetten bibliai kész megoldások

| Projekt | Mit ad | Strong-szám, szótár | Saját adathoz illeszthető | Licenc, állapot |
|---|---|---|---|---|
| **OpenBibleData** (Python + Rust) ([repo](https://github.com/Freely-Given-org/OpenBibleData)) | Statikus bibliaoldal kb. 40 fordításból; versenkénti, párhuzamos, interlineáris lapok | Szó- és lemmalapok; Strong szerinti szótár nincs | Részben (USFM/USX). Teljes építés kb. 4,4 millió lap, 65 perc, majdnem 64 GB RAM | CC0-1.0; URL-mintának jó, eszköznek nehéz |
| **Haiola** (eBible.org) ([repo](https://github.com/kahunapule/haiola/)) | USFM/USFX → HTML, EPUB, Sword | Strong-számos KJV HTML egy harmadik fél kiadásában ([demó](https://freely-given.org/Software/BibleDropBox/Demos/KJV.USFM.Demo/Haiola_Output/Outputs/html/copyright.htm)); szótárlap nincs | A bibliaszövegre igen; BDB/Thayer/motívumlapra nem | Licenc: [nem találtam] |
| **Free Use Bible API** (HelloAO) ([repo](https://github.com/HelloAOLab/bible-api)) | Statikus JSON fejezetenként (`/{fordítás}/{könyv}/{fejezet}.json`) + `bible.db` SQLite; saját példány parancssorból | Nem említi | Igen (USFM/USX); a vékony API mintájának jó | MIT |
| **SIL appbuilder-pwa** ([repo](https://github.com/sillsdev/appbuilder-pwa)) | Svelte + Proskomma PWA-sablon | Nem említi | Scripture App Builder-projekt kell | MIT. **SPA, ellentmond az elfogadott architektúrának** |
| **SermonIndex.net** ([fórum, 2026-03-23](https://discourse.gohugo.io/t/sermonindex-net-1-080-000-static-pages-with-hugo-bible-commentaries-hymns-books-more/56906)) | Esettanulmány, nem eszköz: 1,08 millió Hugo-lap, köztük kb. 14 200 Strong-lap | Van | Python-szkriptek → Markdown → Hugo; a keresés élő API | A legközelebbi minta a mi architektúránkhoz |

Proskomma-alapú statikus generátort nem találtam, olyan kész eszközt sem, amely a BDB/Thayer- és motívum-blokk adatunkat kezelné.

## 4. PWA és offline

**Workbox** v7.4.1 (május 5., az év nem látszik; licenc nem ellenőrizve; [releases](https://github.com/GoogleChrome/workbox/releases)). A szűk PWA-hoz (app-héj, legutóbb olvasott fejezetek) elég egy Workbox-alapú vagy kézzel írt, kb. 100 soros service worker futás közbeni gyorsítótárazással. Hogy a Pagefind-indexdarabok offline is kiszolgálhatók a service workerből: saját következtetés, forrás nem mondja ki.

## Javaslat

**Elsődleges út: Jinja2 + a meglévő Python-lapgenerátor + Pagefind Python-API + Workbox.**
- Az adat (SQLite, TSV, blokk-jegyzék) közvetlenül a sablonba megy, köztes JSON-export és második nyelvű eszközlánc nélkül.
- Az RTL egy `dir` attribútum a sablonban; a HU/EN felület egy szótárfájl.
- A Pagefind közvetlenül Pythonból indexel, a héber és görög szólapokat is.
- A növekményes építés laponkénti tartalom-hash-sel a saját kezünkben van (a Hugónál szegmensekkel, az Eleventynél CI-ben ma nincs).

| Saját kód | Session-óra |
|---|---|
| Sablonok (fejezet, vershorgony, szólap, motívumcikk, mutatók, HU/EN) | 4–6 |
| Pagefind-bekötés | 1–2 |
| Hash-alapú növekményes építés | 1–2 |
| Service worker | 1–2 |
| **Összesen** | **kb. 8–12** |

**Tartalék út: Hugo**, tartalomadapterrel vagy Python → Markdown/JSON exporttal (a SermonIndex mintájára), mellé Pagefind parancssorból. Akkor érdemes, ha a Python-építés 50 ezer lapnál mérhetően lassú. Költség: a sablonok Go-sablonnyelvre (6–10 session-óra), az export (2–3), a lánc (1–2); összesen kb. 10–15 session-óra, plusz egy második eszköz karbantartása.

## Kockázatok és nyitott kérdések

- **Megjegyzés az integrátortól (2026-11-30):** a felmérés nem tudott a meglévő keresőről. Az olvasónak van működő, SQLite-alapú keresője (`eszkozok/olvaso_szerver/kereses.py`, F76); ez marad a vékony API keresője. A Pagefind csak kiegészítés az API nélküli vagy offline útra, nem csere.

- **A Python-építés ideje 15–50 ezer lapra nem mért.** Egy 5000 lapos próbaépítés dönti el, kell-e a tartalék út (a gépen egyszerre egy nehéz futás mehet).
- **Héber keresés:** a Pagefind héberre nem tövez, a nikkud-egységesítés nem igazolt; lehet, hogy Strong-szám vagy lemma szerinti egyedi rekordokkal (`add_custom_record`) kell indexelni. Próba kell.
- **A Hugo memóriaigénye** kb. 50 ezer lapnál több fórumszálban 16–64 GB-on is gond volt; a tartalék csak szegmensekkel végzett építéssel jó.
- **Licencek:** a Pelican AGPL-es (kerülendő, a kód nem nyílt); a Zola újabb kódja EUPL; a Pagefind, a Haiola és a Workbox licencét az elsődleges forráson nem látta a felmérés.
- **A mélység-blokkok:** ha a mélység a böngészőben dől el, minden blokk benne van a lapban; ez a lapméretet érinti, és **a fizetős tartalom nem kerülhet a statikus lapba**, csak az élő API-ból jöhet.
- **Dátumok:** több kiadásnál (Astro, Zola, Workbox) az év nem látszott; nem pótolva.
