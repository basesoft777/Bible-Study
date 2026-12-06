# Kérdés a Fable-tanácsadónak: van-e jobb módszer a generátor javítására, mint a lépésenkénti, mondatonkénti javítás

**Pontosítás (a szerkesztő, 2026-12-05 kb. 21:3x): „a generátor javitási módszere kell”.** A kérdés tárgya tehát nem a TEREMT-001 három lapjának kijavítása, hanem az, hogyan javítsuk a generátort (a sablontáblát, a modulokat, a kapukat), hogy a lapjai jók legyenek — a TEREMT-001 javítóköre ennek a mért esete.

*Az integrátor (local_c5bcb922, claude-opus-5-5) állította össze, 2026-12-05 kb. 21:2x, az előd (local_3c838c71) átadójából és a repó adatából. Jelölés: **[I]** = repóadatból igazolt (hely megadva), **[K]** = következtetés. A szerkesztő szava: „komolyan nincs ettől jobb módszer, kérdezd a fable tanácsadót”; előtte: „biztos jó ez a tipusu javitási módszer?”, „miért nem igy csináltuk az elejétől?”, „mi lenne ha megpróbálnánk egészben javitani, nem lépésenkét szüttyögni”.*

## Háttér
- Az új lapgenerátor (218c) három lapot ad ki: TEREMT-001, HAMART-001, ISTENTISZT-001. **Kiadási minimum:** minden látható hiba javul a három lapon; **visszaesés-kapu:** a régi laphoz mért romlás megállítja a lapot (`IRANY.md` 1. pont) [I].
- A TEREMT-001 volt a generátor próbája, és megbukott: 143 tételből 112 generátorhiba, három gyökér: a sablontábla szövege 53%, a közös hely hiánya 30%, nyers bemenet 17% (`IRANY.md` 1. pont) [I]. A 143 tétel az **észrevett** hibák listája volt (gépi lista + a szerkesztő nézése), nem a lap minden mondatfajtájáé [I: előd-átadó; K].
- A generált mondatok egy sablontáblából (`adat/lapgen_sablonok.tsv`) és a generátor moduljaiból jönnek; a közös fájlokat (sablontábla, modulok) egyszerre csak egy session írja („a generátornak egy gazdája van”, `IRANY.md`) [I].
- Szereposztás: szerkesztő (ember) → integrátor (Opus, jóváhagyja a sablonszöveget, merge-el) → a generátor gazdája (Opus medium, a VPS-en). Session-csere 300 ezer tokennél, átadóval. A javító nem lát mérőmintát és nem méri a saját munkáját; a záró mérést külön session végzi kézi lapolvasással (`naplok/F241_Z16_jelentes.md` a Z16-ágon) [I].

## Mért tények a mai javítókörről (Z16, ág `claude/f241-z16-teremt001-javitokor`)
1. **A Z15 újramérése (ma reggel, `naplok/F241_Z15_TEREMT001_meres.md`)** [I]: a 112 tételből 62 megszűnt, 40 megmaradt, 10 átfogalmazva él → 50 tétel él valamilyen alakban. Mechanizmusonként a legnagyobbak: belső szó 30 (ebből 21 él), ráterhelődés 21 (7 él), sablonillesztés 18 (10 él), két forrás 13, nyers 13.
2. **A Z16 menete** [I: az ág commitjai és `naplok/F241_Z16_ATADO_1..8.md`]: ma 9 gazda dolgozott rajta, 8 átadóval (10:47–17:28; ebből 5 csere még a régi 250 ezres jelzés miatt, azóta kivéve). Kb. 6 újragenerálási kör, mindegyik ~50 perc gépidő (lapgen-tesztsor ~25 perc + a három lap generálása ~25 perc); a VPS-en egyszerre egy lapgen-futás mehet.
3. **Minden átolvasás új hibát talált** [I: `naplok/F241_Z16_atolvasas.md` a Z16-ágon; az integrátori döntésfájl]: a javítókör 33 új sablonmondatából 18 rendben, 12 hibás, 3 nem jelenik meg a lapon; a módosított mondatokban 6–7 nyelvi vagy olvashatósági hely. Ezek a mondatlistán (a sablontábla sorain) nem látszottak, a kész lapon, a helyükön igen (pl. ellentmondás a lap egy másik bekezdésével; „minden sorára érvényes”, holott 589 versnyi sorra nem; Strong-szám a szó neve helyett).
4. **Visszatérő hibafajták** [I: döntésfájl, a 9. gazdának szóló szakasz]: a javítások utáni átolvasásban a kijelölt helyek rendben voltak, de két régi hibafajta újra előjött: „A vizsgált görög szócsaládok száma A 2” (a main-en is, a 156d59ea óta), és a számjeggyel kezdődő generált mondat (harmadszor). Mellette 56 további „Strong-szám a szó helyett” táblacella a HAMART-001-en, amelyet az átolvasás nem látott (`naplok/F241_Z16_jelentes.md`).
5. **Takarékossági döntés** [I: előd-átadó]: a körök után csak az új vagy javított mondatokat olvastuk át, nem a teljes lapot. Az előd tanulsága: „a mondatlista és a »csak a javítottak« átolvasása a javítást méri, nem a lapot”.
6. **A 9. gazda most** [I: 2a79b1fa, 21:01]: a „száma {n|A}” és a mondatkezdő számjegy javítása kapuval; utána tesztsor, generálás, átolvasás, PR, ellenőr. A (2) csomag (Strong-számos cellák, „a 1Móz”, egész lapot néző nyelvi kapu, a szerkesztő 2026-12-05: „Igen, most”) ezután jönne.

## Korlátok
- Közös fájlok → a generátort írók sorban; egy lapgen-futás egyszerre a VPS-en.
- 300 ezres kontextus-csere; egy gazda kb. 1–3 óránként cserél.
- A javító nem méri magát; a mérőmintát nem látja.
- Kiadási minimum és visszaesés-kapu (fent).
- A parkoló motívumok régi adata nem javul; a generátor új részeit más motívum nem próbálja (az ANTROP-001 előről írt próbalapja a TEREMT-001 után jön).

## Az előd javaslata (nem döntés)
A Z16 bemegy; utána **egyszeri teljes leltár** a három lapról (minden generált mondatfajta a helyén, hibafajtánként, nem csak az észrevett hibák), **egy, a repóban rögzített munkalista**, **egy javító szál hibafajtánként, kapuval**, kevés újragenerálással; a végén egy átolvasás és záró mérés.

## Kérdések
1. **Miért talál minden kör új hibát?** Rangsorold az okokat (pl. a leltár csak az észrevett hibákat fogta; a mondatlistán javítunk, a lapon mérünk; a sablonmondat sok helyre kerül és a helyén más az értelme; a kapuk csak a már ismert hibafajtát fogják; a csak-javítottak átolvasása), és jelöld, melyik a gyökér.
2. **Mi a jobb módszer?** Értékeld az előd javaslatát (teljes leltár → munkalista → hibafajtánkénti javító szál → egy átolvasás), és mondd meg, van-e ennél jobb. Gondolj például erre: a lap összes generált mondatának gépi kigyűjtése a helyével és a forrás-sablonkulccsal (mondatfajta-leltár), mindegyik egyszeri átolvasása a lapon; hibafajtánként gépi kapu, amely a három lapon és más motívumokon is fut; a nyelvi szabályok (mondatkezdő szám, névelő, Strong-szám a szó helyett, ismétlés) egy közös, egész lapot néző ellenőrzőben; „arany” mintalap; a sablonmondatok szűkítése, ahol a mondat helyfüggő.
3. **Sorrend és ár:** a Z16 most bemenjen-e, vagy álljon meg a teljes leltárig? Hány session és hány újragenerálási kör kell az általad javasolt úthoz (session-órában), és mi a kockázata? Mit ad a szerkesztőnek (mikor lát kiadható lapot)?
4. **Miért nem így csináltuk az elejétől?** Egy-két mondat a szerkezeti okról, és mi akadályozza meg, hogy a módszer a következő motívumnál (ANTROP-001) visszacsússzon a lépésenkénti javításba.
5. Van-e kész eszköz (Claude Code beépített skill, alágens, nyílt forrású magyar nyelvi ellenőrző, pl. helyesírás- vagy stílusellenőrző), amely a nyelvi hibafajták egy részét kiváltja?

Válasz: legfeljebb kb. 1 500 szó, az elején egy rangsorolt táblával és egy mondatos ajánlással; minden állításnál jelöld, ha a repó adatából igazoltad ([I], hellyel), és ha csak következtetés ([K]). Csak olvass; ne írj fájlt, ne commitolj.
