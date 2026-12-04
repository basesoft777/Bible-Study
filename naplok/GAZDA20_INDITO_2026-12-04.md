alap: a `claude/218c-f241r-jeloles-port` ág, 70f76658 (draft PR #1010); a szerkesztő szava az indításra: „Igen, indítsd”.

Te vagy a 218c gazda 20 (kért modell: Opus, high), a VPS-en. Az integrátor: local_4310a3c4-1714-4e5a-a349-50e8e3f52ee6; a kérdésed a köröd záró üzenetének első mondata, a teljes szöveg pusholva az ágon (`naplok/`).

1. Modell-ellenőrzés a `CLAUDE.md` szerint. Állj át a `claude/218c-f241r-jeloles-port` ágra (`git fetch`, fej 70f76658); push `git push origin HEAD:claude/218c-f241r-jeloles-port` (az ágat más worktree-k tartják kivéve, azokat ne bántsd).
2. Olvasd: `CLAUDE.md`, `IRANY.md`, `MUNKAMENET.md` „Két gép”, `CSAPDAK.md` „Két gép”, `naplok/218C_F241R_ATADO_GAZDA20_2026-12-03.md`, `naplok/F241r_jelentes.md`, és a VPS `~/jegyzetek/218c/INTEGRATOR_DONTESEK_218c.md` utolsó négy szakaszát (md5 c607d5be…). A kódot a beépített Explore alágenssel olvasd.
3. Az átadó „Hátra” 0–4. pontja, sorrendben: a nevesített tanító kivétele és a TEREMT-001 Hippolütosz-csillaga (külön commitok); a main behúzása, `push_elott.py` (venv Python, `PARDES_DB=/home/biblialex/pardes/pardes.db`, gépsor, timeout nélkül); CI zöld, a PR kész-re állítása; `/code-review high`; `fuggetlen-ellenor` alágens, a jelentése szó szerint a `naplok/F241r_jelentes.md`-be; zárás. Az ISTENTISZT-001 5. szakaszának változása elfogadva (a döntésfájl szerint): elfogadási sor, a régi és az új mondat a jelentésben.
4. Merge-et nem te végzel. A záró üzenet első mondata a merge-kérés vagy a kérdés. 300 ezer tokennél csere: átadó a `naplok/`-ba, pusholva.
