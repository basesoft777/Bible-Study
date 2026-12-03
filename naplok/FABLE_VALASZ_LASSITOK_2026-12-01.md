# A Fable-tanácsadó válasza: mi lassítja a generátort, és hogyan javítsuk

*Fable 5.2 (claude-fable-5-2), alügynökként, 2026-12-01 este; csak olvasott (23 olvasás/lekérdezés). Tanácsadói vélemény, nem döntés. A kérdés: `naplok/FABLE_KERDES_LASSITOK_2026-12-01.md`. Jelölés: **[I]** = repóadatból vagy élő lekérdezésből igazolt, **[K]** = következtetés. Az integrátor (local_a7084142) mentette, tartalmi változtatás nélkül, a szerkezet tömörítésével.*

**A legfontosabb javaslat:** a próbalapig a gép sora legyen a generátoré. Ne új szálat indítsunk (az (A) ötödik kivételként még 2–3 teljes kapufutást tenne ugyanebbe a sorba), hanem vegyük ki a sorból, ami nem a generátoré: az F251 2–3. PR-jának kapufutásai várjanak a Z13 PR-ig (integrátori döntés, kód nélkül); a csak dokumentumot érintő push ne álljon be a sorba; a `gepsor.py` kapjon `--elore` kapcsolót a gazdának. Mellé egy egysoros javítás: a 250 ezres hook-üzenet ma cserére hív, ezért a gazdák 300 helyett 250 ezernél adnak át.

## 1. A lassítók rangsora

| # | Lassító | Szerep | Hatás a próbalapig | Bizonyíték |
|---|---|---|---|---|
| 1 | A gép sora | gyökérok | legnagyobb: minden generátor-futás 40–80 percet várhat | [I] 20:52-kor 6 jegy (3 F251, 1 integrátori, 2 gazda); a gazda HAMART-generálása a 4.; az első jegy 34 perce első (`gepsor.py allapot`) |
| 2 | Öröklött lapgen-tesztbukás | gyökérok | nagy: a gazda 10, 11, 12 mind újramérte az alapot | [I] `218c_GAZDA10_atado`:18, `INTEGRATOR_a7084142_SOR.md`:11, `218c_GAZDA12_atado`:23–35 |
| 3 | Gazda-cserék | főleg következmény (1., 2. és a 250-es küszöb) | nagy: 127 ezres indulásnál 250-es cserével 123 ezer hasznos token, 300-zal 173 ezer | [I] `kontextus_figyelo.py`:75–76 („A következő lépéshatárra készítsd elő a cserét”); `218c_GAZDA12_atado`:15 (csere 250-nél), holott a küszöb 300 |
| 4 | F251 cseréi | következmény, az 1. táplálója | közepes | [I] `INTEGRATOR_a7084142_SOR.md`:33; [K] három PR, három teljes kapu egy sorban |
| 5 | Az integrátor diszpécser | szerkezeti ok | órákban kicsi, napokban nagy | [I] a keret 35,6%-a az integrátoroké, 16,5%-a a gazdáké (`218C_HALADAS_OKOK`:28–30) |
| 6 | El nem jutó üzenet, megtelt C: | tünet | kicsi; a C: a 2. ok mellékterméke | [I] `INTEGRATOR_a7084142_SOR.md`:27 |

Közös minta [K]: a „csak a generátor fut” kivételei ugyanazt a gépi erőforrást használják, mint a generátor. Az F251 első része (tesztsor-kapu, #976) a 2. gyökérok javítása, tehát a generátor munkája; a többi része nem.

## 2. A három javaslat és ami hiányzik

**(A) Közös gyorsítótár most: ne most.** [I] A „36 → 17 perc” egyetlen forrása az `IRANY.md`:9, mérési napló nélkül; a mai teljes sor 501 teszt, kb. 18 perc; a #897 gyorsítótár már bent van. [K] A nyereség nem igazolt; kockázat: új session és 2–3 teljes kapu a sorban, a tesztinfrastruktúra átírása a Z13 alatt (3–5 session-óra). A próbalap után, friss méréssel.

**(B) Kontextusmérés: jó irány, de ne várjon a cserére.** [K] A gazda 9–12 átiratából utólag mérhető; [I] a `kontextus_figyelo.py`:34–59 már olvassa az átirat `usage` mezőjét. Javítás: `eszkozok/kontextus_bontas.py` (eszközönként a visszaadott méret, a várakozó fordulók száma), kb. 1 session-óra, sor nélkül. A 250-es üzenet javítása ne várjon a mérésre.

**(C) Hook a döntésfájlra: jó irány, pontosítva.** PostToolUse-hook a `kontextus_figyelo.py` mintájára, a felhasználói `~/.claude/settings.json` indítóján át ([I] a projekt-hookot az asztali app nem futtatja, `kontextus_figyelo.py`:6–8). Az ágnévből képzett fájlt figyeli; ha nőtt, `additionalContext`-ben egy sort ad („új integrátori döntés: <út>, olvasd el”). [K] A futó fordulóba jut be, tehát a sorban álló üzenet hibáját oldja meg. Kb. 1–1,5 session-óra; hibánál csendben 0-val lépjen ki, csak az utat adja be.

**Hiányzó, nagyobb hatású javaslatok:**
1. **Az F251 2–3. PR kapufutásai a Z13 mögé** — integrátori döntés, 0 óra. [K] A próbalaphoz csak az (1) tesztsor-kapu kell.
2. **Csak dokumentumot érintő push ne álljon sorba.** [I] `push_elott.py`:756: a `lap_kell` csak `--gyors` módban lehet hamis; az F217 és az E2–E39 `--reszleges`-ben is beáll (761., 772.). Javítás: ha a diff minden fájlja a `RESZLEGES_LEKEPEZES` üres vagy csak E18-as sorára esik (179–184.), sor nélkül fusson; kb. 1 session-óra teszttel. Kockázat: az E28 lapgenerálása nem indulhat sor nélkül. [I] A CI mindig teljes futás, és nem áll a gép sorába.
3. **Elsőbbség a generátornak: `gepsor.py futtat --elore`.** [I] Ma csak `--hatul` van; minden worktree a saját példányát futtatja a közös sorkönyvtáron, ezért a régi kóddal is együtt kell működnie. [K] Az `--elore` jegy neve a sor elején álló jegy ideje + 1 ns: a futó mögé, minden váró elé kerül, futót nem szakít meg. Kb. 1–1,5 session-óra a `teszt_gepsor.py` bővítésével; csak a 218c-gazdáé, a sor kiírja, a próbalap után kikerül.
4. **Várakozás forduló nélkül.** [I] A MUNKAMENET:203 csak CI-re és batch-re írja elő a háttérfigyelőt. [K] A sorban álló helyi kapu és lapgen-futás is háttérben induljon, kimenete fájlba, a session csak az összegző sort olvassa. Kód nem kell; ez az F251 cseréinek közvetlen oka.
5. **Kevesebb csere:** a 250-es hook-üzenet: „döntések fájlba; a munka 300 ezerig folytatható, csere csak ott” (`kontextus_figyelo.py`:75–76). [K] Sessiononként kb. 40%-kal több hasznos kontextus; a hátralévő Z13-munkán kb. egy cserével kevesebb.
6. **A gép sorának várakozási naplója.** [I] A felmérés 8. javaslata (`218C_HALADAS_OKOK`:75) ma sincs meg. [K] Enélkül az akadály-szemle becsül. Kb. 0,5 session-óra, a 3. ponttal egy PR-ban.

A 2., 3., 5. és 6. egy PR-ban, egy sessionnel, egy teljes kapuval: kb. 3 session-óra, ×1,7 ≈ 5 [K].

## 3. Miért lett az integrátor diszpécser
- **Eseményvezérelt, nincs saját üteme** [K]: a munkarend minden pontja bejövő eseményhez kötött (MUNKAMENET:204–206); az akadály-szemle (DT1019) is szöveg, amelyet semmi nem indít el.
- **Nem lát mért adatot a lassítókról** [I]: a gép sorának nincs naplója (`218C_HALADAS_OKOK`:40, 62), a cserék okát csak az átadók prózája őrzi.
- **Az alkalmazás korlátja** [I]: üzenet-indította fordulóban csak kártya (MUNKAMENET:202); ma 5 kattintás.
- **A csere felejt** [I]: egy hét alatt 11 integrátor-session (`218C_HALADAS_OKOK`:57); [K] a mintázat több nap alatt látszik.

Szerkezeti változás [K]: (1) **gépi akadály-jelentés** (`eszkozok/akadaly_szemle.py`: a sor naplójából, az átiratok kontextus-bontásából és a `gh` adataiból: várt percek, cserék és okuk, ismétlődő bukások; az integrátor csak olvas és javasol); (2) **saját ütem**: ütemezett feladat naponta kétszer, a jelentéssel, a szerkesztő fordulójaként érkezik, tehát sessiont is indíthat (ellenőrizendő, hogy a rögzített integrátor-sessionbe érkezhet-e); (3) **a döntés-forgalom levétele**: a (C) hook és a döntésfájl aszinkronná teszi a gazda kérdéseit, az integrátor kötegben válaszol.

## 4. Kész eszköz vagy saját

| Feladat | Kész eszköz | Saját |
|---|---|---|
| Várakozás forduló nélkül | beépített háttérfuttatás, kilépéskor értesítés | nem kell |
| Kódolvasás a gazdánál | Explore alágens (F251) | nem kell |
| Elsőbbség a sorban | nincs [K] | `--elore`, napló |
| Döntésfájl-jelzés | a hook-mechanizmus kész | kb. 60 soros hook |
| Kontextus-bontás | `get_usage` összeg (bontása nem ellenőrizve) | átirat-olvasó szkript |
| Integrátori ütem | ütemezett feladat (scheduled-tasks) | csak a jelentés-szkript |
| Gyorsabb tesztsor | párhuzamos futtató van, de a 3–4 GB memória a korlát [K] | a próbalap után, méréssel |

Saját skill a gazda-cseréhez ma nem térül meg [K].

**Nem ellenőrizte:** a „36 → 17” mérés forrását, a `get_usage` kimenetét, a `.git/hooks` tartalmát, az F251 briefjét, és hogy a sor elején álló futás elakadt-e vagy csak lassú.

## Javaslattábla (F255)

*Az F255 illesztette be, a fenti szöveg változatlan; az állapot forrása a repó (origin/main 65f4080f), a bizonyíték nélküli és a bizonytalan sor `N-F255a`: döntésre vár; lista: `naplok/F255_fable_javaslatok_bizonyitek_nelkul.md`.*

<!-- JAVASLAT-MUTATO -->
| # | javaslat | állapot | bizonyíték |
| --- | --- | --- | --- |
| L1 | Az F251 2–3. PR-jának kapufutásai várjanak a Z13 PR-ig. | N-F255a (L1) | bizonytalan: a merge-sorrend egyezik, döntés nincs |
| L2 | A csak dokumentumot érintő push ne álljon a gép sorába. | DT1023; lezárva: F252 (PR #994) | `naplok/F252_jelentes.md`; a6649cd1 |
| L3 | Elsőbbség a generátornak a gép sorában (`--elore`). | DT1023 (a próbalap utánra; PR #980) | DT1023, DT1025 |
| L4 | A sorban álló helyi kapu háttérben induljon, a session ne fordulókkal várjon. | N-F255a (L4) | nincs bizonyíték |
| L5 | A 250 ezres hook-üzenet ne hívjon cserére, 300 ezerig lehet dolgozni. | N-F255a (L5) | bizonytalan: a DT1020 elfogadta, az F252 nem hozta át, csak a #980-ban van |
| L6 | A gép sora írjon várakozási naplót. | DT1023; lezárva: F252 (77dce7e1) | PR #994 |
| L7 | A közös tesztgyorsítótár most ne, csak a próbalap után, friss méréssel. | DT1020 | DT1020: „nem most” |
| L8 | Kontextus-bontó szkript: eszközönként a méret és a várakozó fordulók. | DT1023 (a próbalap utánra; PR #981) | DT1025 |
| L9 | Döntésfájl-jelző hook a futó gazdának; az integrátor kötegben válaszol. | DT1023 (a próbalap utánra; PR #981) | DT1025 |
| L10 | Gépi akadály-jelentés (`akadaly_szemle.py`). | DT1025; lezárva: F253 (PR #997) | `naplok/F253_jelentes.md` |
| L11 | Az integrátornak saját ütem: naponta kétszer ütemezett futás a jelentéssel. | DT1023 (a próbalap utánra) | DT1020 harmadik kiegészítője; a DT1025 csak a jelentést hozta előre |
<!-- /JAVASLAT-MUTATO -->
