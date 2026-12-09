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
