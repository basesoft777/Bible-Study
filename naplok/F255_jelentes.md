# F255 jelentés — javaslat és halasztott feladat nem eshet ki

**Mért lelet:** a hat Fable-válaszban 94 különálló javaslat; 48 igazolt állapotú (feladat, döntés, nyitott tétel, lezárva commit-tal; elvetett 0), ebből kettő részben kész, a maradékuk `N-F255a` (S17, K14), 19 bizonytalan, 27 bizonyíték nélküli — a 46 nem igazolt sor állapota `N-F255a (<azonosító>)`, döntésre vár; 5 csonk (#256–#260); 15 új teszt (a javaslat-őr 14, a számfoglalás 1); 1 kérdés ment az integrátornak a csonkokról (B51), 1 a megállásról (27 > 20) — az integrátor a (b) utat választotta. Az első számolás 93-at adott; a táblákban 94 sor áll (a GENERATOR_KAPUK-ban 18).

**A szerkesztő szava:** „Vegyük végig a megoldás. Kell megoldás hogy javaslat , feladat ne essen ki. Eddig a kovetkezo jól mukodott” / „de akkor a karcsúsitást újra felhizlaljuk” / „1-3 mehet” (2026-12-03, chat, az integrátoron át)

## Alap és határ
Brief nélküli indítás (precedens: F253, F254); alap: a szerkesztő fenti szava, az integrátor (local_019b5cb6) indításával; ág `claude/javaslat-or-fc549a`, a main 65f4080f-ről. Mindig betöltött fájl nem nőtt, kivéve a két kért IRANY-módosítást (a sorszám 40 maradt).

## Mi készült
1. **Az őr kiterjesztése** (`eszkozok/feladatok.py`): új jelölő, `<!-- JAVASLAT-MUTATO -->`, a `naplok/` minden `.md` fájljában (almappákkal). A `naplok/FABLE_VALASZ_*.md`-ben a tábla kötelező, hiánya HIBA; máshol, ha van, ugyanígy mérjük. Érvényes állapot: létező `#nn` vagy kód, `DT`/`D` (a `dontesek/uj/` helyőrzőivel), `N` (a `nyitott/uj/` helyőrzőivel), `OT` (`adat/otlettar.tsv`), elavult/feltételes/lezárva, `elvetve: <indok>` (legalább három betűs indok). A „rád vár” csak létező DT- vagy N-azonosítóval érvényes. A forma egyetlen leírása a `feladatok.py` docstringje; Fable-kérés sablonja nincs a repóban. A táblabejárás közös függvénybe került (`_jelolt_tablak`), a `TERVELEM-MUTATO` szabálya változatlan: a három tervfájl 0 hibával megy át, ezt a `test_terv_mutato_valtozatlan` is őrzi. A `/kovetkezo` 1. lépése és a CI a `feladatok.py ellenoriz`-t futtatja, így az új őr ott is fut.
2. **A hat Fable-válasz táblája**, a fájl végére fűzve, a szöveg érintetlen. A bizonyítékot három csak olvasó alágens gyűjtötte az origin/main-ről (DONTESEK, IRANY, FELADATOK, briefek, NYITOTT, ötlettár, git log); a táblák bizonyíték-oszlopa megnevezi. Az F241-döntésnapló D-sorai (D48, D52, D56) nem a `DONTESEK.md`-ben állnak, ezért ezeknél a sor állapota a `#241` (a Z10/Z5 tervlépés), a D-szám a bizonyíték. A nem igazolt 46 sor: `N-F255a` (`nyitott/uj/javaslat-or-fc549a.md`), a fiókműveletek külön alpontban, a szerkesztő döntéseként; a lista: `naplok/F255_fable_javaslatok_bizonyitek_nelkul.md`. Az őr menet közben egy hibát fogott: az IRANY „Rád vár” szakasznevét állapotnak olvasta az O13 sorban; a cella átírva.
3. **A „próbalap után” lista:**

| # | tétel | hol van |
|---|---|---|
| 1 | közös push→PR szkript | csonk #256 |
| 2 | gépsor-hatásmérés | csonk #257 |
| 3 | a VPS gépsor-naplójának lehozása, kétgépes akadály-szemle | csonk #258 |
| 4 | #980/#981 és a DT1023 többi része | draft PR #980, #981 (nem kapott csonkot) |
| 5 | B51: a csak döntésfájlt érintő push ne álljon sorba | csonk #259, `kovetkezo: Te:` (tartalmi kérdés, az integrátor válasza szerint) |
| 6 | a `keret_meres.py` ISMERETLEN-sávja | csonk #260 |

Technikai döntés: a csonkoknak nincs `fugg` mezője (a #241 egésze túl késő volna, a próbalap a #241 egy lépése); a kiváltó az `alap: PR #1002 merge-e után` (a próbalap draft PR-ja) és a `kovetkezo` szövege. A `/kovetkezo` a `brief_kell` csonkot okkal listázza (`ALT_KIHAGYVA … állapot: brief_kell`), így nem esik ki. A #259 `ir`-je csak a `push_elott.py` (az `adat/lapgen_bemenetek.tsv` hamis levezetett függést adott volna a #236-nak).

## Mellékjavítás
`feladatok.py kovetkezo_szam --tavoli/--foglal`: a brief nélküli menetek (F253, F254) számát csak a `naplok/F<nn>_jelentes.md` őrzi, ezt a számláló nem látta, és a foglalás a már használt 253-at adta volna ki; most a helyi jelentésfájlok számát is figyelembe veszi (`naplo_szamok`, teszttel).

## Ellenőrzések
- `feladatok.py ellenoriz`: 0 HIBA (1 régi FIGYELEM, F251).
- `teszt_feladatok.py`: a három érintett tesztosztály zöld.
- A push előtti kapu első futása: 2 HIBA, mindkettő a saját szövegből (E26: két helyőrző-hivatkozás a táblában és a listában; az F244 automatikus átírása értelmetlen mondatot adott, „DT997 → DT997”); a cellák átírva, helyőrző-név nélkül.
- Független ellenőr (Fable 5.2): ELTÉRÉS, 5 tétel, mind javítva egy körben: (1) az őr átengedte a „lezárva, részben” és a „nem lezárva” cellát, ezért a „részben” mellé a maradék helye kell, a tagadott jelölés nem számít, a K14 maradéka `N-F255a`; (2) az O13 „elvetve” hamis volt (a javaslatot az IRANY követi), ezért „lezárva”; (3) a csupasz `Dnn` két névtérben él, a javaslattáblában nem érvényes; (4) a `PR #nn` nem feladatszám, és az indok nélküli „elvetve” más hivatkozás mellett is hiba; (5) a #257–#260 `szerkeszto_szava` mezője nem a szerkesztő mondata volt, most a szerkesztő 2026-12-03-i célmondata. Új teszt: `test_reszleges_tagadott_dnn_pr_nem_eleg` (így 15 új teszt). Megjegyzésként maradt (nem javítva, egy sor indokkal): a párhuzamos brief nélküli menetek számütközése a távoli ágakon (a `foglal` a foglalást pusholja, ez véd); a 4. tétel csonk nélkül, mert él draft PR-ként.
- `/code-review high`: nem futott, a kontextusplafon miatt; az integrátor dönti el, kell-e utólag (a független ellenőr a kódot tesztfuttatással nézte).

## Modell
Session: Opus 5.5 (`claude-opus-5-5`); a kért modell Opus, egyezik.
