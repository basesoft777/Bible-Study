# F269 — a hibafajtánkénti javítás első köre (241 Z20, 1. kör): jelentés

**A szerkesztő szava:** „a generátor javitási módszere kell” / „Igen, így” / „a generátornál nem, tudom elfogadni hogy ilyen hosszú a folyamat” / „Mehet a Z20 a gazdának” — a mért eredmény: a kör célzott 21 S1-helyéből 21 eltűnt a három lapról (HF01 13, HF02 8). Négy új, a kész lapot néző kapu készült; ebből három 0 találatot ad, az `IGEHELY_KONYV` 3-at (a HF130 adatkérdés, F241-K3). A régi hét kapu találatszáma nem nőtt (29 / 109 / 43). A kör ára kb. 1,6 session-óra (15:05–16:40, ebből 27 perc a lapgen-tesztsor; a becslés 1–2), 2 gyors-próba-generálás (alapvonal és javított), egy teljes lapgen-tesztsor és egy csak-kapu futás.

*FELADATOK #269 · a #241 Z20 lépése, 1. kör (`naplok/F241_IRANYITAS.md` D3 1.) · alap: DT1053, DT1064, DT1065, DT1067; a szerkesztő 2026-12-06: „Mehet a Z20 a gazdának” (az integrátoron át, local_72c1fb02) · brief: `F269_HIBAFAJTA1_BRIEF.md` · ág: `claude/f269-hibafajta1` · gép: VPS · modell: a terv és az ellenőrzés claude-opus-5-5, a kód claude-sonnet-5-5 (`vegrehajto-sonnet`, a modultérkép „Munkamegosztás” bekezdése)*

## Mérce

A brief `ad` mezője „27 S1-hely”-et írt. Az integrátor pontosítása (2026-12-06): 27 hely, ebből 21 S1 (HF01 13, HF02 8); a HF113 és a HF130 S4 (`naplok/F267_hibafajtak.tsv`). A mérce ez.

| hibafajta | súly | hely (Z19) | ok | javítás | kapu | kapu a main lapján | kapu a javított lapon |
|---|---|---|---|---|---|---|---|
| HF01 `e2.jelentes.cimke` | S1 | 13 (TEREMT) | a címke nélküli BDB-szakasz glosszája (első tagmondat) az első példa leírásával zárul: „(mély) tenger, amely elborítja Tírust” | `bemenet/gerinc.pelda_mellekmondat_nelkul`: a záró vonatkozó mellékmondat elmarad | `BDB_PELDA_CIMKE` | 14 / 0 / 0 | 0 / 0 / 0 |
| HF02 `k3.miert.teljesseg.halo.csoport` | S1 | 8 (HAMART) | a csoportsor helye a döntésnapló-sor igehelye („a blokk egy verse”, szövegként az első tag), a mondat szerint „az első” | `szamitas/vizsgalat`: `csoport_elso` (a csoport kánoni első tagja); `szamitas/kizart`: a táblasor helye ez | `CSOPORT_ELSO` | 8 / 24 / 0 | 0 / 0 / 0 |
| HF113 `d13.egyen.torzs` | S4 | 5 (HAMART) | a verslista a döntésnapló (szöveges) sorrendjében | `szamitas/vizsgalat._okcsoport`: kánoni rend | `IGEHELY_SORREND` | 0 / 18 / 5 | 0 / 0 / 0 |
| HF130 `s6.hely` | S4 | 1 (HAMART) | az adatban „Sir” áll a „JSir” helyett (Siralmak); a könyvtáblán kívüli könyv a tábla végére kerül | **nincs** (adatkérdés: F241-K3) | `IGEHELY_KONYV` | 0 / 3 / 0 | 0 / 3 / 0 |

A kapuszámok sorrendje TEREMT / HAMART / ISTENTISZT, mind a TUDOMANYOS nézeten (a KIZARASOK mellékleten mind 0). Proveniencia: `scope=TEREMT-001,HAMART-001,ISTENTISZT-001 | forras=lapgen_gyors_proba.py (alap: --csak-kapu a main 3bbc9f9a lapján; javított: a 15b6aebd generálása, --osszevet) | ts=2026-12-06`.

A kapuk a main lapján több helyet találnak, mint a Z19 olvasója: a HF02-nél a TEREMT 8 csoportsorát és a HAMART további csoportsorait, a HF113-nál 23 listát az 5 helyett. Ezek ugyanannak a hibafajtának a helyei; a javítás mindet fedi.

## A menet

1. **Modell-ellenőrzés.** A session claude-opus-5-5, a brief `modell: opus`: egyezik. Az alágens claude-sonnet-5-5 (a kért `sonnet`), saját ellenőrzéssel.
2. **Alapvonal.** Gyors próba a main 3bbc9f9a-n, a gép sorában (109,2 mp), kapuk 29 / 109 / 43.
3. **Okkeresés** a modultérképből és a nyomból (a gazda):
   - HF01: `megjelenites/md/elofordulas._jelentes_token` → `szamitas/szotari_gerinc.token_jelentes` (GLOSSZA ág) → `bemenet/gerinc.szakasz_glossza` → `eszkozok/szotari_glossza.olvasoi_glossza`.
   - HF02: `adat/jeloltek.tsv` indoklása („a sor igehelye a blokk egy verse”) és a B06 csoportlista.
   - HF113: `vizsgalat.szamit` `egyen_versek`.
   - HF130: `jeloltek.tsv` „Sir” + `bemenet/konyvek.kanoni_kulcs` (a könyvtáblán kívüli könyv a végére kerül).
   - A négy nem egy közös okra megy vissza, ezért négy kapu készült.
4. **Terv → kód.** A gazda terve alapján (a terv a fenti táblázat „javítás” és „kapu” oszlopa) a `vegrehajto-sonnet` írta a kódot. Commitok: F269.1 HF01 + kapu (c5ee1043), F269.2 HF113 + kapu (0f7fa56b), F269.3 az `IGEHELY_KONYV` kapu (a05180e6), F269.4 HF02 + kapu + a gyors próba `csoportok_be` (99940acb), F269.5 TERKEP (56228829), F269.6 a kimeneti csere tilalma (DT952) miatt számjegy-szűrés a `CSOPORT_ELSO`-ban (b89189a6). Tesztek: `teszt_f269` 10, `teszt_hibafajta` 57 (minden új kapuhoz ismerten rossz és ismerten helyes eset), a lapgen érintett tesztfájljai 229 teszt, 0 bukás.
5. **A gazda ellenőrzése** (a diff soronként; a javított lap soronként a main lapjához mérve):
   - TEREMT-001 24 eltérő sor: 14 címke; a kizárt tábla 8 csoportsora a kánoni első versre vált (ezzel a sorrend is); az ok-tábla egy sorának példái (a példák a látható hely szerinti kánoni rendből jönnek); egy lábjegyzetszám.
   - HAMART-001 170 eltérő sor (az eltérő sorok párjai): 18 verslista (csak a sorrend); 130 táblasor (20 csoportsor új helye, a többi a lábjegyzetbetűk új sorrendje); 18 lábjegyzet-szöveg sor (a betűk új sorrendje); 4 jegyzetszám.
   - ISTENTISZT-001 5 eltérő sor: 5 verslista (csak a sorrend).
   - A KIZARASOK mellékletek és az olvasási naplók bájtra azonosak.
   - Más eltérés nincs.
6. **A javított lap gyors próbája** (110,6 mp): az új kapuk 0 / 3 / 0 (a 3 = HF130), a régi hét 29 / 109 / 43, változatlan.
7. **⛔ (a brief 3. lépés 4.).** A javított lapszöveg jóváhagyása és a HF130 adatkérdése az integrátorhoz ment: `naplok/F269_kerdes.md` (F241-K2, F241-K3; köztes push f2192e88). **Válasz** (`naplok/F241_IRANYITAS.md` „Nyitott kérdések”, main 7bf1cef8, #1054):
   - **F241-K2:** „Jóváhagyva mindhárom, a kérdésfájl példáinak alakjában”, a HF01 esési szabályával együtt. A HAMART táblasorainak helyváltozása elfogadott mellékhatás.
   - **F241-K3:** „Javítjuk: külön, kis adat-PR, nem az F269-ben”, a gazda készíti az F269 PR-ja után.
8. **Visszaesés-kapu** (`visszaeses_kapu.py <ID> --uj <javított lap> --regi <a main 3bbc9f9a lapja>`): mindhárom lapon RENDBEN, egyik kategóriában sincs több találat. Elfogadási sor nem kellett.
   - A kimenet 4 `ELAVULT ELFOGADÁS` sort jelez az `adat/visszaeses_elfogadas.tsv`-ben (TEREMT ANGOL_SOR 1 → 2; HAMART ANGOL_SOR 2 → 3 és VISSZHANG 0 → 2; ISTENTISZT ANGOL_SOR 1 → 3). Ezek régebbi elfogadások, a mostani mérésben a növekedés már nincs.
   - Ezekhez a sorokhoz nem nyúltam (nem e kör tétele); a szerkesztőre, ill. az integrátorra vár.
9. **Teljes push előtti kapu** (f2192e88): 0 HIBA, a lapgen-tesztsorban nincs új bukás (1 609 mp). A záró dokumentum-commit után a részleges kapu ismeretlen fájl miatt teljes kaput indított; ezt a saját futásomat a válasz beírása előtt leállítottam, és a végleges fejen egyszer futtattam újra (l. Zárás).

## Technikai döntések (DT920)

- A HF01 szabálya a lapgen bemeneti rétegében él (`gerinc.pelda_mellekmondat_nelkul`), nem a közös `eszkozok/szotari_glossza.py`-ban, mert azt az olvasó-szerver szókártyája is használja; a kártya 4.2-es szakaszlistája így változatlan.
- A HF01 szabálya szűk: csak a záró vonatkozó mellékmondatot ejti el (`amely`, `aki`, `ami`, `ahol`, `amikor` és ragozott alakjaik). A tágabb, „több leírás + hivatkozás pár” szabályt mértem és elvetettem. Az összes BDB-szakaszon 1 594 szakaszt érintene, és a legitim szinonimákat is levágná („zsoltárcímekben, költői, liturgikus imádság” → „zsoltárcímekben, költői”).
- A HF02-nél a mondat marad, és a hely lesz igaz. A másik út egy új mondat lett volna („itt csak egy szerepel”), az viszont új sablonszöveget kért volna. A számolás (`_suly`, az egyedi versszám, a példák) a döntésnapló-sor igehelyén maradt.
- A `CSOPORT_ELSO` kapu a csoportokat a hívótól kapja (a gyors próba `csoportok_be`-je a B04/B06 bemenetből). A kapu fájlt nem olvas (GK-08a).
- A kapuk mintái a `hibafajta.py`-ban is állnak (a kapu a bemeneti réteget nem importálja); a mellékmondat-minta két helyen azonos, a docstring mondja ki.

## Megfigyelések (talált hiba, egy-egy sor)

- **H8034 1. „folyóé”** (ISTENTISZT 4.2 kártyájának összefoglalójában: „1. – 2.c (4 szakasz): folyóé · …”): a BDB-pont első tagmondata ott is egy példa leírása („name of river”). A kártya nem a HF01 útja (`e2`), a Z19 nem jelölte; a szerkesztőre (az integrátorra) vár: a 2. körben sorolandó, vagy elvetendő.

## Zárás

- **Kész:** a HF01, a HF02 és a HF113 javítva a generátorban. Négy új kapu (`BDB_PELDA_CIMKE`, `IGEHELY_SORREND`, `IGEHELY_KONYV`, `CSOPORT_ELSO`), mindegyik ismerten rossz és ismerten helyes tesztesettel.
- **Mérés:** a 21 S1-helyből 21 eltűnt. Az új kapuk a javított lapon 0 / 3 / 0 találatot adnak; a 3 a HF130 („Sir”), amely nincs javítva. A régi hét kapu 29 / 109 / 43, változatlan.
- **Lapeltérés:** TEREMT 24, HAMART 170, ISTENTISZT 5 sor, mind a javítás szándékolt következménye (5. pont). A KIZARASOK mellékletek és az olvasási naplók bájtra azonosak.
- **Tesztek:** `teszt_f269` 10 és `teszt_hibafajta` 57 teszt zöld. A teljes push előtti kapu (`push_elott.py`, f2192e88) 0 HIBA, a lapgen-tesztsorban nincs új bukás (1 609 mp).
- **Ár:** kb. 1,6 session-óra, 2 gyors-próba-generálás (109,2 és 110,6 mp), 1 csak-kapu futás, 1 teljes lapgen-tesztsor.
- **Könnyített zárás** (DT1064 (1), a brief 3. lépés 5.): független ellenőr nem futott. A kódot a gazda soronként átnézte, a lapot a main lapjához mérte; a mérés a lapon az integrátoré. A gép (`feladatok.py szint 269`) `teljes` szintet mond, mert a brief az `eszkozok/lapgen/`-et írja; a brief könnyített zárását követtem.
- **Visszaesés-kapu:** mindhárom lapon RENDBEN.
- **Kérdések:** F241-K2 jóváhagyva. F241-K3: külön adat-PR az F269 után, a gazdától.
- **Nyitott:**
  - a „Sir” adat-PR (F241-K3);
  - a H8034 „folyóé” megfigyelés sorolása;
  - a 4 elavult elfogadási sor.
- **Merge:** az integrátoré; az integrátor a PR-on a lapot nézi.
