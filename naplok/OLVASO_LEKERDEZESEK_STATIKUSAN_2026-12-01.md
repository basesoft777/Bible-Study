# Az ADATVAGYON_TERV lekérdezései a statikus olvasóval (DT990) — működnek-e? (2026-12-01)

*A szerkesztő kérdése: „a lekerédezések a tervben működnek statikus lappal. mert ezt sehol nem láttam”. Sonnet-alügynök, csak olvasott; az integrátor a D-sorok forrását maga ellenőrizte (`kereses.py:9–21`, `OLVASO_ARCHITEKTURA_VELEMENY:14`, `ADATVAGYON_TERV.md:183, :223`).*

**Lelet:** 29 olvasói lekérdezésből 21 előre legyártható statikus lapként (A; a fizetős blokkok szerverről), 2 szerver kell (B), 1 böngészőben egy letöltött indexből (C), **4-re nincs terv (D)**.

## A — előre legyártható (21)
Strong → versek, → Károli-szóalakok, gyök/származékok, szócikk/LXX-híd/kiejtés, rejtett kapcsolat, hamis párhuzam, vers → motívumok, vers-lap és négy mélység, kapcsolatok, TSK, Károli-változat, motívum-metszet, ◆, elutasított hagyomány, LXX-lelet, motívum → előfordulások, könyv → nyíló motívumok, ★ lelet-lap, openbible-rangsor. Feltétel: a fizetős mélységű blokk helyőrző + szerveroldali kiadás; a vers-lap alakja (fejezetfájl + horgony) nyitott.

## B — szerver kell (2)
Magyar szó → Strong-lista; igehely-ugrás (ez böngészőben is megoldható).

## C — letöltött index (1)
Két Strong egy versben (offline Strong → vers index, 1,09 MB; online a mai `/kereses?strong=H1+H2`).

## D — nincs rá terv (4)
1. **Magyar és héber frázis-keresés** (ADATVAGYON:183; ma él: `kereses.py` `frazis=`, `heber=`, előtag-toleranciával). Az architektúra-vélemény keresése csak „magyar szó, igehely, Strong, motívumcím” (ARCH:14). Javaslat: a mai végpont marad a vékony API-ban, névvel a tervben; offline a magyar frázis FTS5-tel, a héber csak online. Technikai; ha az offline hiányt jelezni kell: szerkesztő.
2. **Szabadszavas keresés a tanulmányokban** (ADATVAGYON:223). Javaslat: építéskor készült statikus index (9 cikk, ~0,37 MB). A fizetős cikk szövege nem kerülhet nyilvános indexbe → **mit kereshet a nem fizető (cím / kivonat / teljes szöveg): a szerkesztő dönt**.
3. **Szó-kártya vers-kontextussal** („Ebben a versben”; ma `/r/szo/<strong>?ig=`, `alkalmazas.py:248–259`; nincs az ADATVAGYON-ban). (szó × vers) nem gyártható ki; javaslat: kis töredék vagy szűrés a betöltött verspanelből. Technikai.
4. **AI/jelentés-alapú keresés** (ADATVAGYON:491, :437): kizárva („most ne”, ARCH:16); teendő nincs.

Az ADATVAGYON-ban nincs: könyv/szófaj/morfológia szerinti szűrés, párhuzamos fordítások, statisztika. A ritka együttállás (23) belső munkalap.

Nem ellenőrzött: `olvaso.js`, `oldalak.py` (a 3. megoldásához); a motívumlapok teljes száma; a tervezőtábla; nem futott semmi.
