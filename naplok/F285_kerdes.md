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
