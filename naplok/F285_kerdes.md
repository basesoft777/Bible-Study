# F285 — kérdések az integrátornak

*A 241-es tervező gazda 6 (claude-opus-5-5, VPS) írja; a válasz a `naplok/F241_IRANYITAS.md` nyitott kérdései közé, a main-re kerül. A tartalmi kérdésnél a gazda azon a ponton nem lép tovább (`MUNKAMENET.md` „A4 és B5”).*

## F241-K30 — az F285 visszamérési küszöbe · `valaszolt` · 2026-12-09

**Válasz** (technikai döntés, az integrátor, local_06616e3b, 2026-12-09, SendMessage; szó szerint): „igen, 20 eltűnt élő hely a három lapon, a D13 szabályaival (saját alap a kiinduló fejen, az F284 merge-e utáni main-en; „nem igazolt” nem számít; a D14 13 indoklás-helye, ha a csomag javítja, beleszámít). 20 alatt ⛔.”

**Kérdés.** Mi az F285 (B csomag) visszamérési küszöbe, azaz a csomag saját, a kiinduló fejen mért alapjához képest a három lapon összesen hány eltűnt élő hely alatt álljak meg (⛔)? Az `F285_B_CSOMAG_BRIEF.md` 4. pontja szerint ezt „az F284 eredménye után az integrátor írja ide”; sem a brief, sem a gazda 5 átadója (`naplok/F241_GAZDA5_atado_2026-12-09.md`, 2. 1.) nem adja meg. A kód indítása ezen áll.

**A számok (manual, a meglévő mérésekből):**
- Az F284-nél a becslés 39 hely volt, a küszöb 30 (≈ 77%); a mért hozam 32 (172 → 140, `naplok/F284_meres.tsv`, a `claude/f284-a-csomag` ágon).
- Az F285 briefjének becslése 18–26 hely (G6, G11, 9.1–9.7, 10., G10, HF56). Ehhez jön a G7 négy élő helye (`kolofon.megjeloles`), amely a DT-F284a szerint átkerült ide: összesen kb. 22–30.
- A D14 13 indoklás-mező-helye közül csak az számít bele, amelyik a B csomag okcsoportjában javul; a többi külön sorként kerül a jelentésbe, kérdéssel.

**Ajánlás:** a küszöb **20** eltűnt élő hely a három lapon összesen (a becslés közepének kb. 77%-a, az F284 arányával), a D13 szabályaival: a csomag saját alapjához mérve, „nem igazolt” hely nem számít bele (F241-K27), az F283 helyei sem.

**Ha más a válasz:** a küszöböt ide és az IRANYITAS-ba kérem; addig a kódot nem indítom, csak olvasok, és az F284 merge-ére várok.

## F241-K31 — a mintaív 10. adatfajtái és a brief `ir` listája · `valaszolt` · 2026-12-09

**Válasz** (technikai döntés, az integrátor, local_06616e3b, 2026-12-09, SendMessage; szó szerint): „igen, az ajánlásod (1)–(3) szerint, a brief `ir` listája ezzel bővül. Kiegészítés: (2)-nél a javító- vagy kivételtábla minden fogyasztóját ellenőrizd (melyik eszköz olvassa még: `grep` a tábla nevére), és ha az olvasó-szerver vagy más motívum lapja is olvassa, a jelentés egy sora mondja ki, mi változik ott; a nyers `konkordancia/` nem változik. Ha egy HF-fajta oka nem dönthető el gépileg (generátor vagy adat), mechanikusan ne találgass: a jelentésben lelet, az F286-ra.”

**Kérdés.** A mintaív 10. szakasza négy adatfajtát a csomagba sorol (HF56: a Thayer-szócikk tagolása, B14; HF82: a BDB-gyök töredéke; HF95: ragozott igealak a szótári alak helyén; HF116: a kiejtés „epikaleomai”), de a brief `ir` listájában adattábla csak az `adat/visszhang_tanuk.tsv`. Javíthatom-e ezek hordozó tábláját?

**Miért most:** a csomag élő helyei az F284 végső lapjain (`~/.pardes/f284/vege5_helyek.tsv`, manual összevetés) kb. 26, ebből 6 ezen a négy fajtán áll (H:1147, I:555, H:2042, H:2190, H:2199, I:922). Nélkülük a csomag elérhető hozama kb. 20, épp a küszöb (F241-K30); a D14 13 indoklás-helyéből csak az számít, amit a csomag okcsoportja javít.

**Ajánlás:** (1) ha a mérés szerint az ok a generátorban van, a kódban javul (`eszkozok/lapgen/` az `ir`-ben); (2) ha az ok adat, a javítás csak az `adat/` alatti javító- vagy kivételtáblába kerül (`manual` proveniencia, írás előtt sor-összevetés), a `konkordancia/` nyers forrása nem változik; a konkrét tábla és sor a jelentésbe kerül. (3) Ha a javítás a hat helyen túl más motívum lapját is érintené, az ⛔.

**Addig:** a négy fajtához nem nyúlok; a csomag többi része megy.

## F241-K32 — a mért hozam a küszöb alatt · `valaszolt` · 2026-12-09

**Válasz** (szerkesztői döntés, az integrátor, local_b40a6dd8, a felhasználó felhatalmazásával, 2026-12-09, SendMessage): a szerkesztő a kérdésre („Bemehet az F285 így, és a mérce által nem látott 10 helyet az F286 olvasója döntse el (F241-K32)?”): „Igen, menjen be”. Az (A) szerint: a PR a mostani tartalommal megnyílik; a 4 + 10 nem éri el a 20-at, a döntés ezt elfogadja, a 10 hely az F286 olvasójáé (mint a K27 négy „nem igazolt” helye); a mérce nem íródik át.

**Kérdés.** Az F285 mért hozama 4 eltűnt élő hely (T/H/I 18/46/13 → 16/45/12, 77 → 73), a küszöb 20 (F241-K30): megnyithatom-e így a PR-t, vagy mi a teendő?

**Mért (`naplok/F285_jelentes.md` 1–3.):** további 10 hely javult, de a mérce nem látja, mert a `lapgen_helyszam.py` az F267-idézet szó szerinti jelenlétét nézi, és ezeknél az idézet változatlanul a lapon maradt, csak a mondat körülötte változott (G7: 4, G6: 3, 9.1: 3). Velük is 14 < 20. A csomag többi helye nem a B csomag okcsoportja vagy nem a mintaív szerinti ok (HF76, HF56, HF82/N252, HF95, HF116, HF63), új mondatváltozatot kér (9.7, K33), tartalmi döntést kér (HF132), vagy a kiadott lapot változtatná (HF133, C5); ezek a K34-ben.

**Ajánlás (A):** a PR megnyílik a mostani tartalommal (`push_elott.py --gyors`, CI), a 10 „a mérce nem látja” hely a jelentés táblájával és a mondatlistával (`naplok/F285_mondatlista.md`) igazolva; a küszöb ebben a csomagban 4 + 10. **(B):** a mércét javítani (a helyszám a kulcs mondatának változását is nézze), külön feladatként, és utána mérni. **(C):** a csomag nem megy be.

## F241-K33 — a 9.7 alakja új sorváltozatot kér · `valaszolt` · 2026-12-09

**Válasz** (az integrátor, local_b40a6dd8, 2026-12-09): a szerkesztő elé mintaként, egy későbbi körben; a lapra most nem kerül.

**Kérdés.** A mintaív 9.7-e (I:1411, kárá „Mit mutat”) ezt kéri, „a meglévő sorokkal”: „Septuaginta: a vizsgált verseken kívüli {n} versből {m} versben ({p}%) is ez a szó áll; {minősítés}; egy versben nincs megfelelő szó.” A meglévő szokásos-mondatok (`s9.lxx.szokasos` stb.) ponttal zárulnak és önálló „Septuaginta:” kezdetük van, ezért az összefűzés új, pont nélküli sorváltozatot kér (soronként egy új sablonsor). Emellett a kárá LXX-cellájában három görög szó áll (ἐπικαλέω, καλέω, βοάω, 15/16): az alapvonal ma csak egy szóra (vagy szócsaládra) mér. Mehet-e új sorváltozattal, és melyik szóra mérjen?

**Ajánlás:** a 9.7 a mintaívvel együtt, egy következő körben, a szerkesztő elé mintaként (D7), a három szó mérésének szabályával.

## F241-K34 — a csomag tartalmi maradéka · `valaszolt` · 2026-12-09

**Válasz** (az integrátor, local_b40a6dd8, 2026-12-09): (1) HF76 szegmentáló → külön feladat (technikai döntés); (2) a műcímek nyelve és (3) a HF133 `/lap-javit` útja → a szerkesztőre vár; (4) a 23 indoklás-hely élő marad, az F283-vonalé; (5) a tanúk „kor” oszlopa → külön adatlépés. A PR-nak nem akadálya; az IRANYITAS táblájába az integrátor írja.

1. **HF76 (H:1788):** az ok nem a mintaív szerinti (futam-összevonás a kódban), hanem a generált `adat/bdb_szakaszok.tsv` szegmentálója (H7843, sorszám 8–9: az alaktani „1. egyes szám” és „2. hímnemű többes szám” pontjelként). A javítás a szegmentálóban (`eszkozok/bdb_jelolt/`) és a tábla újragenerálásával: minden BDB-lapot érinthet. Ajánlás: külön feladat.
2. **HF132 (T:1124):** a tanútábla műcímei vegyesen magyarul, latinul és angolul állnak. Melyik nyelv legyen a szabály? Ajánlás: a latin standard cím (Clavis-alak), ahol van, különben a forrás nyelvén, dőlten — a szerkesztő döntése.
3. **HF133 (H:3052):** a „(2nd éd.)” törlése a `adat/visszhang_tanuk.tsv`-ben a kiadott HAMART-lapot változtatná (C5); az ágon visszavettem. Ajánlás: `/lap-javit HAMART-001` útján, a szerkesztő jóváhagyásával.
4. **D14:** a 23 élő indoklás-mező-hely (T 7, H 13, I 3) egyike sem a B csomag okcsoportja (névelő, ismétlés, csonka folytatás, belső szerkesztési megjegyzés, Strong-szám az indoklásban). Ajánlás: az indoklás-próza gazdájához (F283-vonal), a DT1126 listáján élő marad.
5. **K18 (3):** a tanúk „kor” oszlopa forrásolt évszázadot kér soronként; a mintaív 10. tétele csak a műcímet hozza. Ajánlás: külön adatlépés.
