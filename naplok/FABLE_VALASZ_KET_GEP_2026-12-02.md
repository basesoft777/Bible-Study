# A Fable-tanácsadó válasza: két gép (2026-12-02)

*Fable 5.2 (`claude-fable-5-2`), alügynökként, 2026-12-02 este; csak olvasott (22 olvasás/keresés). Tanácsadói vélemény, nem döntés. A kérdés: `naplok/FABLE_KERDES_KET_GEP_2026-12-02.md`. Jelölés: **[I]** = fájlból igazolt, **[K]** = következtetés. Az integrátor (local_f1cebe4c) mentette, tartalmi változtatás nélkül.*

## 1. A legfontosabb javaslat

A gépválasztás szabálya ne a pillanatnyi `free -h` legyen, hanem a munka fajtája és a már mért csúcsok. A VPS-en az egyben futó lapgen-tesztsor csúcsa 14,7 GB a 15-ből [I: `naplok/VPS_BEALLITAS_2026-12-02.md` 3.1], ezért a DT1022 kérdésének „mellette szabad memória marad” állítása csak addig igaz, amíg a gazda tesztsora nem fut [I: `dontesek/uj/integrator-ket-gep.md`]. Az indításkor mért szabad memória nem mondja meg a 15 perccel későbbi csúcsot, tehát a „ha van hely, nem vársz” a helyi fagyást viheti át a VPS-re [K]. A két gép valódi nyeresége a két külön sor: gépenként egy nehéz futást fogyasztó session, így a gazda nem vár senkire [K]. A munkafajta szerinti alapértelmezés kód nélkül megadja ezt.

## 2. A hat kérdés

1. **Elv.** Egyik véglet sem jó. A „minden munkasession a VPS-re” visszahozza a közös sort, amely tegnap a fő lassító volt [I: `naplok/FABLE_VALASZ_LASSITOK_2026-12-01.md` 1.], és minden session kérdése a visszatartott `SendMessage` kerülőútjára kerül [I: `CSAPDAK.md` „Két gép”]. Javaslat: a lapgent vagy teljes kaput futtató session a VPS-re, gépenként legfeljebb egy ilyen; a nehéz futás nélküli session (dokumentum, felmérés, folyamat) a helyi gépre. A vázlat `free -h`/`uptime` parancsa a helyi Windowson nem is létezik [K].
2. **A 2 szálas korlát.** Nem a memóriából jött [K]. A memóriaszabály külön áll (`CLAUDE.md` „Munkamód” 7.), a 2-es korlát a `MUNKAMENET.md` „Keret” pontjában van a kerettel együtt [I: 204. sor], a DT1004 indoka pedig a párhuzamos munka (76 PR-ból 7 a generátoré) [I: `DONTESEK.md` DT1004]. A korlát eredeti döntését nem találtam meg, nincs adat. A szerkesztőnek: a próbalapig ne változzon; utána külön kérdés, az átnézések számával és a heti kerettel mérve.
3. **Gépsor.** Közös sor nem kell. A sor a gép memóriáját védi, a gépek nem osztoznak rajta. Közös könyvtárban a más gép jegye mindig élőnek számít és nem törölhető [I: `eszkozok/gepsor.py` `jegy_el`], ami beragadó sort adna [K]. F252: szűkítendő, nem átírandó. Ha a gazda egyedül fogyaszt a VPS-en, az `--elore` haszna kicsi; a várakozási napló viszont kell, mert az méri, hogy a kétgépes elosztás működik-e [K]. A DT1020 szerkesztői döntés, a szűkítés ezért kérdésként menjen elé. Az F252 briefjét nem találtam a repóban, nincs adat. A csak helyben létező, nem pusholt ág a legsürgősebb tétel: egyetlen példány.
4. **Jegyzetek.** A repóba, ahová az F251 már tette: tartalmi jegyzet a `naplok/` alá, leltár-szkripttel [I: `naplok/F251_jelentes.md` 12. sor]; döntésfájl a `dontesek/uj/<ágnév>.md` [I: `CLAUDE.md` „Git”]. A VPS-session lépéshatáron pushol, az integrátor `git fetch` után olvas; az integrátor → VPS irány üzenettel megy [I: a kérdés 2. pontja], így az `scp` megszűnik [K]. Gist és VPS-en élő egyetlen hely ne legyen: harmadik hely, és külső közlés. Két ellenőrizendő pont: a „Push csak kérésre” szabály mellé állandó felhatalmazás kell az átadó-pushra, és a DT1020 döntésfájl-jelző hookja melyik útvonalat figyeli a VPS-en (nincs adat).
5. **Kockázatok, minimális védelem.**
   - **Kiesés:** ami nincs pusholva, az nincs meg; tartalék a helyi gép, amely tegnapig egyedül vitte a munkát. A függő újraindítás [I: `VPS_BEALLITAS` 5.] két session közé időzítendő.
   - **Kulcs:** a szolgáltató webkonzolja mint visszaút, egyszer kipróbálva. A szerkesztő dolga; hogy megvan-e, arról nincs adat.
   - **Token:** egyetlen repóra szűkített, lejáratos token és `chmod 600`. A mai token jogköreit a jelentés nem sorolja fel, nincs adat. Fiókművelet, tehát a szerkesztőé.
   - **Python:** a mérce a CI 3.11-e. A valódi kockázat a generált kimenet eltérése (a `unicodedata` verziónként más, héber és görög szövegnél számít) [K]. Egy mérés elég: ugyanaz a lap mindkét gépen generálva, bájtra összevetve, a sorvégekkel együtt. Ez nem mért; a 8 azonos bukás csak részleges jel [I: `VPS_BEALLITAS` 3.2]. Addig a commitolt generált fájl egy kijelölt gépről jöjjön.
6. **Szabályhiány-teher.** A `MUNKAMENET.md` mindig betöltött fájl, új szabály csak egy régi kivételével vagy rövidítésével kerülhet be, és a beszámoló jelzi [I: `CLAUDE.md` „Döntés az integrátoron át”, DT944/DT952]. Hogy a 0f81a9ff ezt megtette-e, nem ellenőriztem.

## 3. Javasolt szabályszöveg (a vázlat helyére)

> - **Két gép** (DT1022). A gépválasztás az integrátoré, munkafajta szerint: lapgent vagy teljes kaput futtató session a VPS-en indul; gépenként egyszerre legfeljebb egy ilyen session fut, a második a helyi gépre kerül, vagy a VPS-en minden nehéz futása `--hatul`. Nehéz futás nélküli session (dokumentum, felmérés, folyamat) a helyi gépen megy. Nehéz futás mindkét gépen csak a gép sorában indul; a VPS-en egyben futó lapgen-tesztsor (csúcs 14,7 GB a 15-ből) mellé sor nélkül semmi. A VPS-session lépéshatáronként pushol, átadója és döntésfájlja az ágon van (`naplok/`, `dontesek/uj/`); `scp` és repón kívüli jegyzet nincs. Ha a VPS 15 percig nem érhető el, a munka a pusholt fejről a helyi gépen folytatódik. A 2 szálas korlát (`IRANY.md`) változatlan. Tények: `CSAPDAK.md` „Két gép”.

A 15 perc az én becslésem, nem mért érték.

## 4. Mit ne csináljunk

- **Ne legyen gépek közötti közös sor, foglalás vagy ütemező.** Két gép és két szál mellett a munkafajta szerinti alapértelmezés elég.
- **Ne mérjünk indításonként `free -h`-val.** Pillanatkép, és fordulókat visz; a csúcsok már megvannak.
- **Ne emeljük a szálszámot a VPS-re hivatkozva.** A korlát oka a figyelem és a keret, nem a RAM.
- **Ne bővítsük az F252-t kétgépes funkcióval.** Ami a draft PR-okban kész, menjen be; új hatókör ne.
- **Ne legyen harmadik jegyzethely** (gist, a VPS `~/jegyzetek/` tartósan). A mai `scp` átmenet maradjon, ne váljon szabállyá.
- **Ne tekintsük a VPS-t gyorsítónak.** Egy szálon lassabb (21,8 perc a helyi 17–18-hoz képest) [I: `VPS_BEALLITAS` 3.2]; a nyereség a memória és a külön sor.
- **Ne mérjük most a generátor éles futásának memóriáját és a 7,65–14,7 GB közti küszöböt.** Nyitott pontok [I: `VPS_BEALLITAS` 5.], de a fenti szabály nélkülük is áll.

**Nem ellenőrizte:** az F252 briefjét és ágait, a 2 szálas korlát eredeti döntését, a token jogköreit, a repó láthatóságát, a döntésfájl-hook VPS-beli útvonalát, a DT952 szövegét, és hogy a 0f81a9ff rövidített-e régi szabályt (rövidített: a „Keret” pont hook-mondata, l. a commitüzenetet).

## Javaslattábla (F255)

*Az F255 illesztette be, a fenti szöveg változatlan; az állapot forrása a repó (origin/main 65f4080f), a bizonyíték nélküli és a bizonytalan sor `N-F255a`: döntésre vár; lista: `naplok/F255_fable_javaslatok_bizonyitek_nelkul.md`.*

<!-- JAVASLAT-MUTATO -->
| # | javaslat | állapot | bizonyíték |
| --- | --- | --- | --- |
| K1 | A gép a munka fajtája szerint dőljön el, ne a pillanatnyi memória szerint. | DT1022 | DT1022; 0f81a9ff |
| K2 | Gépenként egyszerre legfeljebb egy nehéz session. | DT1022, DT1026 | a DT1026 szerint a VPS-en 3 hely, lapgen-osztályúból egy |
| K3 | Ne legyen gépek közötti közös sor vagy ütemező. | DT1022 | `CSAPDAK.md` 75. sor |
| K4 | A 2 szálas korlát a próbalapig ne változzon. | DT1024 (eltér: három szál) | DT1024 |
| K5 | Az F252 szűküljön: csak a várakozási napló, az `--elore` maradjon ki. | DT1023; lezárva: F252 (PR #994) | `naplok/F252_jelentes.md` |
| K6 | A csak helyben létező, nem pusholt ág a legsürgősebb. | lezárva: F252 (cherry-pick, a6649cd1) | `naplok/F252_jelentes.md` |
| K7 | A jegyzetek a repóba kerüljenek, a VPS lépéshatáron pusholjon. | DT1022 | `MUNKAMENET.md` 203. sor |
| K8 | Állandó felhatalmazás kell a VPS lépéshatári pusholásához. | N-F255a (K8) | bizonytalan: a „Push csak kérésre” szabály változatlan |
| K9 | Ellenőrizni, melyik útvonalat figyeli a döntésfájl-hook a VPS-en. | N-F255a (K9) | bizonytalan: a hook a próbalap utánra halasztva |
| K10 | Ha a VPS 15 percig nem érhető el, a munka a helyi gépen folytatódik. | DT1022 | `MUNKAMENET.md` 203. sor |
| K11 | A függő újraindítást két session közé kell időzíteni. | N-F255a (K11) | nincs bizonyíték |
| K12 | A szolgáltató webkonzolja legyen visszaút, egyszer kipróbálva. | N-F255a (K12) | nincs bizonyíték |
| K13 | A tokent egy repóra szűkíteni, lejárattal, `chmod 600`-zal. | N-F255a (K13) | nincs bizonyíték |
| K14 | A Python-eltérést bájtos összevetés mérje; addig a generált lap egy kijelölt gépről jöjjön. | lezárva, részben: 3a21e101, PR #992; a maradék (bájtos összevetés a helyi géppel, kijelölt gép): N-F255a (K14) | csak a két Python-verzió összevetve |
| K15 | A `MUNKAMENET.md` új szabálya egy régi rövidítésével kerüljön be. | lezárva: 0f81a9ff | a commit üzenete |
| K16 | Most ne mérjék a generátor éles memóriáját. | DT1026 | DT1026: „nem kell mérni” |
<!-- /JAVASLAT-MUTATO -->
