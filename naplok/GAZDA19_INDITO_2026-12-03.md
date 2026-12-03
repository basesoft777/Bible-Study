# Gazda 19 indító (előkészítve, az integrátor local_4310a3c4, 2026-12-03)

Hely: preset `BibliaLex` (biblialex-vps · /home/biblialex/Bible-Study), saját worktree, `claude-opus-5-5`, high. A kártya nem viheti a VPS-helyet, ezért a szerkesztő szavára „user_asked” indítással megy.

alap: a `claude/218c-f241r-jeloles-port` ág, c7f6f568 (a main 7ad62db9, zöld).

Teendők: modell-ellenőrzés; olvasás (`CLAUDE.md`, `IRANY.md`, `MUNKAMENET.md` „Két gép”, `CSAPDAK.md` „Két gép”, `naplok/218C_F241R_ATADO_GAZDA19_2026-12-03.md`, a VPS `~/jegyzetek/218c/INTEGRATOR_DONTESEK_218c.md` „DT-F241r”, „csere 300 ezernél” és „gazda 18 záró, gazda 19” szakasza, md5 c4f02248); a döntésfájl 4 javítása (1–3 jóváhagyott mondat; 4: HAMART-001 `s5.hid.tobbi` előbb a kész lapon ellenőrizve, ha ott is hibás: javítás, újragenerálás py311-gyel, elfogadási sor); festék-próba és teljes lapgen-tesztsor a gépsorban (várható: csak a 6 ismert bukás); hash-őr, B19 a main-en; `push_elott.py` a venv Pythonjával; PR, zöld CI, `/code-review high`, független ellenőr, jelentés `naplok/F241r_jelentes.md`; Explore a kódolvasáshoz; push lépéshatáronként, kérdés a záró üzenet első mondatában; csere 300 ezernél, átadóval.
