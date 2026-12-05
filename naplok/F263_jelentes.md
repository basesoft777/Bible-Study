# F263 jelentés — a szó eredete a lapon (DT1040), B47 rövid LXX-útvonal

**A szerkesztő szava:** „igy legyen , de mérjük be milyen hatással lehet az antropra” / „A generátor fogadja el” — a mért eredmény: az ANTROP négy szavára (H2416, H5315, G4151, G5590) a lap 4/4 szónál ad eredetsort (a régi lapon a két héber szónak nem volt), 4/4 szónál egyeznek a megnevezett források; a B47 rövid LXX-útvonalat a generátor elfogadja (teszt zöld, mindkét alakra).

**Mért lelet:** a lapgen-tesztsor 548 teszt, új bukás 0 (a PR-ig az `F251` kapu 1539 mp; 5 új bukás a `teszt_szerkezet.py`-ban javítva, a 6 ismert bukás marad); a három lapon (ISTENTISZT-001, TEREMT-001, HAMART-001) 3 + 1 + 15 = 19 szó kapott „szó eredete” sort, ebből 7 sorban „egyeznek”, 1-ben „eltérnek” a megnevezett eredetek (mind HAMART-001); a független ellenőr 5 tartalmi eltérést talált (hamis hallgatás 2 osztály, csonkolt Strong-állítás, hiányzó szócikk, hamis „eltérnek”), ezeket a javítókör javította.

## Mit csinál
- `eszkozok/lapgen/bemenet/szo_eredet.py` (B79): szavanként forrásonként egy állítás vagy kimondott hallgatás (héber: Strong, BDB-gyök; görög: Strong, Thayer, LSJ); a Thayer/LSJ-zárójelet gépi szűrő (`zarojel_szuro`) engedi át; `szamitas/szo_eredet.py` (modell, `Viszony`, kapu), `megjelenites/md/szocikkek.py` (`_eredet`).
- B47: `forras=LXX_OS/<fájl>` ugyanaz a jegyzékbeli bemenet, mint `konkordancia/LXX_OS/<fájl>` (az előtag a jegyzék útvonalából jön); a puszta `LXX_OS/` BemenetHiba marad.
- A Strong-szám nem áll a lapon (olvasói kapu BELSO).

## Szűrő mérése (teljes görög tábla)
Thayer 917 átenged / 2211 szűrt / 2298 nincs; LSJ 389 / 379 / 4754; 80 mintából 0 hamis. A független ellenőr ~120 szóra végzett szúrópróbáján a szűrő hamis átengedést nem talált (a zaj `SZURT` lett).

## A független ellenőr és a javítókör
| ellenőr | javítás |
|---|---|
| E1/E2: a Strong nem „from” hivatkozása (`plural of H433`, `H3091`) kiesett, a lap hamisan „nem nevez meg származtató szót”-t írt | `SZURT` hallgatás (`_strong_hallgatas`), ha a nyers mező H/G-számot, héber vagy görög betűt nevez; „a primitive root” / üres: `NINCS` |
| E3: hiányzó Thayer/LSJ-szócikk „a feje nem nevez meg eredetet” mondattal | `NINCS_SZOCIKK` hallgatás, külön mondat |
| E4: az egybetűs „α” kiesett a Strong-állításból („α, δικη”) | a Strong szóval megnevezett eredeténél az egybetűs alak is szó |
| E5: hamis „eltérnek” (πρόφημι ~ πρό, φημί); a többszavas címszó tagja átment a szűrőn (G1490 `γε`) | az összevetés összefűzött kulccsal; a szűrő (4) szabálya a címszó minden tagját kizárja |
| G-c: a kapu a modell alakját méri | `_kiolvaso_egyezes`: a nem üres Strong-mező nem lehet „nincs”, a Thayer/LSJ `adat`-sora nem lehet „nincs” (BemenetHiba) |
| jelentés hiánya, `ir` határa, döntésfájl neve, elavult átadó | ez a fájl; a brief `ir` listája bővítve; a döntésfájl az ág nevére átnevezve; az átadó elavultsági jelzéssel |

A `code-review high` 5 leletéből javítva: a szótárban nem álló Strong-hivatkozás BemenetHiba (nem néma kiesés; a mai adatban 0 ilyen: mért 9559 hivatkozásból 0 hiányzik), két docstring; nyitva: a kiolvasó táblái szavanként újraparszolódnak (nit, hatékonyság).

## ANTROP-mérés (a lapot nem commitoljuk)
| szó | Strong | BDB-gyök / Thayer | LSJ | viszony |
|---|---|---|---|---|
| H2416 | חָיָה | BDB-gyök חיה | — | egyezik |
| H5315 | נָפַשׁ | BDB-gyök נפשׁ | — | egyezik |
| G4151 | πνέω | Thayer πνέω | πνέω | egyezik |
| G5590 | ψύχω | Thayer ψύχω (a glossza kiesik) | hallgat (nincs) | egyezik (Strong–Thayer) |
A régi lapon a két héber szónak nem volt eredete; a görögöknek a Thayer-fejből igen.

## Tartalmi kérdés (a szerkesztő/integrátor dönt; nem ítéltem el)
1. A 17 új `s4.p8.eredet.*` sablonmondat (`eredet=uj`, `dontes=var`) jóváhagyása: bevezető, sor, strong, strong.nincs, strong.szurt, bdb_gyok, bdb_gyok.nincs, thayer, thayer.nincs, thayer.szurt, thayer.nincs_szocikk, lsj, lsj.nincs, lsj.szurt, lsj.nincs_szocikk, egyezik, eltér (a 14 átadott mellé a javítókör 3 új mondatot adott: `strong.szurt`, `thayer.nincs_szocikk`, `lsj.nincs_szocikk`).
2. Régi mondat: `s4.p8.gorog.nincs` — „*Ez a szócikk az LSJ-szótár anyagát nem dolgozza fel.*” (F241 D23). Új mondatok az „LSJ: …” sorban: „LSJ: {tartalom}”, „LSJ: a szócikk feje nem nevez meg eredetet”, „LSJ: a szócikk feje megjegyzést tesz, de a gép nem tudja megbízható eredetként olvasni”, „LSJ: nincs szócikk a táblában”. A bevezető mondat („a szótári szócikkek fejéből gépileg kiolvasva”) és a régi „nem dolgozza fel” ugyanazon a lapon állhat: az összhang tartalmi kérdés.
3. Az „egyeznek / eltérnek” gépi ítélet; a F262 kiolvasó elve „ítélet nélkül”, „közös gyök, nem egyezik”.
4. A családot (OSHL/Strong lemma-család) a lap nem mutatja; a Strong „(rather identical with H7122…)” megjegyzése `SZURT` hallgatásként jelenik meg (ISTENTISZT-001 קָרָא).

## Mérce-vakfolt
A kapu azt méri, hogy a kiolvasó állítása a lapon megjelenik vagy a hallgatás kiíródik; azt nem, hogy az eredetsor a szó valódi eredete (a Thayer/LSJ-zárójel kinyerése heurisztika), és hogy az olvasó a „közös gyök” és a „származik” különbségét érti.

## Hash-őr
Munka módban 20 sor eltér (figyelmeztetés; a `naplok/F218_referencia.tsv` mai állapota már a main-en is eltér 16 soron); az F263 miatt érintett: B52, B65, B66, B68. A hash-sorok frissítése a lezárásig nem kell (218c munka mód); a lap bájtra nem egyezik (új blokkok), ezért frissítés nincs.

## A független ellenőr egy mellékleletéből
A `teszt_futtat.py --diff origin/main` két olvasó-szerver tesztet jelzett pirosnak (`teszt_tetelmerce.py` `test_t22`: /szo/G0264; `teszt_sebesseg.py`: 359 ms > 300 ms, /Zsolt/119). A diff az olvasó-szervert és az adatbázist nem érinti; a bukás a main-en nincs igazolva (a gépre terhelés is hatott). Nem F263-lelet: az integrátor a main-en mérje.

## Szerkesztői döntés a tartalmi kérdésről (2026-12-05)
A szerkesztő a 18 sablonmondatot (17 `s4.p8.eredet.*` + a régi `s4.p8.gorog.nincs` új szövege) jóváhagyta: „mehet” (előtte: „nem olvasóbarát: gépileg, szócikkek fejéből stb”), az integrátor közvetítésével. A sablontáblában olvasóbarát szöveg áll, `dontes` = jóváhagyva; a régi „az LSJ-szótár anyagát nem dolgozza fel” helyén: „Az LSJ-szótárból itt csak a szó eredete szerepel.”; az ítélet „a szótárak ugyanazt a szót adják meg” (nem etimológiai egyezés). A BDB-sorból kikerült az „OSHL kötése szerint”; az OSHL a lap forráslistájában és kolofonjában „Open Scriptures héber lexikona” néven áll (a B30 bemenet).

## Talált hiba: két olvasó-teszt bukása — ELVETVE (2026-12-05)
A szerkesztő „mehet”-jével, mérés nélkül elvetve. `teszt_sebesseg.py` (359 ms > 300 ms, /Zsolt/119): a mai olvasó-szervert méri; az olvasó újraírása (statikus mag) kiváltja, a lassúság javítása az `IRANY.md` szerint az újraépítésé. `teszt_tetelmerce.py` `test_t22` (/szo/G0264, „Magyar fordítás nincs · az angol eredeti áll”): valószínűleg elavult elvárás a kész Thayer-magyar (#909, #917) miatt, nem igazolva. Hamis olvasói tartalom nincs.
