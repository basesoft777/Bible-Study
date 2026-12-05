Magyarul válaszolj. Termék- és architektúra-tanácsadó vagy. Egy magyar nyelvű, tudományos igényű bibliai motívumlexikon (munkacím: Biblialex) olvasóját tervezzük újra. Kérdés: **milyen olvasói architektúrát javasolsz, abból kiindulva, hogy a felhasználók mit részesítenek előnyben a mai trendek szerint?**

## A termék röviden
- Tartalom: a Károli-fordítás (1908) teljes szövege versenként; héber és görög szavak Strong-számmal, szókártyákkal (BDB-, Thayer-, LSJ-, Louw–Nida-adatok, egy részük magyarra fordítva); Septuaginta-megfelelők; kereszthivatkozások (TSK, Károli); motívumcikkek (hosszú, tudományos lexikonlapok: előfordulások táblája, szótári háttér, ókori fordítások, hatástörténet, kolofon). Az adat TSV-táblákban és egy SQLite-adatbázisban él; a lapokat Python-generátor állítja elő Markdownba.
- Mai olvasó: saját Python-webszerver (szerveroldali HTML-sablonok), fejezetnézet, szónézet („szó-lap”), keresés, motívumcikk-nézet. Lassú pontjai: első megnyitás 1–3 s, néhány lassú lekérdezés.
- Tervezett irány (még nem döntött): a megjelenítés egy „blokk-jegyzékből” renderel (adatként leírt blokkok), négy dimenzióban: nézet × nyelv (magyar/angol) × mélység (három fokozat: kezdő olvasó → haladó → kutató) × jogosultság (ingyenes / előfizetéses; a jogosultság a mélység határa). Felvetés volt a PWA (offline) is.
- Közönség: magyar bibliaolvasók, lelkészek, teológushallgatók, kutatók; később angol nyelvű kör. Kis csapat, korlátozott üzemeltetési kapacitás.

## Amit kérünk
1. **Trendek** (2024–2026): mit részesítenek előnyben a felhasználók bibliaolvasó és bibliatanulmányozó alkalmazásokban (pl. YouVersion, Logos, Accordance, Olive Tree, Blue Letter Bible, STEPBible, BibleProject, Dwell), és általában tudásbázis-/lexikonolvasókban: mobil kontra asztali használat, offline, sebesség, fokozatos elmélyülés (progressive disclosure), interlineáris nézet, keresés, jegyzetelés/kiemelés, hang, MI-alapú funkciók, közösségi funkciók, előfizetési modellek. Minden állításnál jelöld, mennyire biztos (ismert tény / általános tapasztalat / feltevés), és ha nem tudsz friss adatot, mondd ki. Ne találj ki számot vagy forrást.
2. **Javasolt architektúra** ehhez a termékhez és csapatmérethez: kliens (pl. statikus oldal + kis API, SPA, szerveroldali renderelés, PWA), adatkiszolgálás (előre generált statikus JSON/HTML vs. élő lekérdezés), keresés, offline, a négydimenziós blokk-jegyzék megvalósítása, jogosultság és fizetés, kétnyelvűség. Indokold a trendekkel és a korlátokkal.
3. **Prioritás:** mi legyen az első 3 lépés, és mit NE csináljunk most.
4. **Kockázatok:** mi az, amit a felhasználók rosszul fogadnak (pl. túlzsúfolt felület, lassúság, fizetőfal rossz helyen).

Formátum: szakaszonként tömören, legfeljebb kb. 1200 szó. A végén egy 5 soros összefoglaló.
