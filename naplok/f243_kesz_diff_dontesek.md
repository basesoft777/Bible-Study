# F243 — a #887 kész diffjének más gyártójú átnézése: leletek és döntések (2026-11-30, claude-opus-5-5)

- Modell: `google/gemini-4-hydrogen` (OpenRouter batch, ZDR, `data_collection: deny`); nem Anthropic, nem a tervező GPT-6 Sol.
- Bemenet: `git diff origin/main...origin/claude/f243-karcsusitas-7e4237` (@59372a73), az érintett fájlok új állapota, a régi
  CLAUDE.md, a CLAUDE.md-szakaszra mutató hivatkozások grep-kivonata; a `futtat_batch4.py` öt kérdése + (6) a kis kapuk és a CI-bekötés.
- Futások: `f243_kesz_diff_batch_bWWPMzat` (üres: a 40 000 kimeneti token mind gondolkodásra ment; ~0,26 USD),
  `f243_kesz_diff_batch_AvqXGYpQ` (149 502 be / 20 545 ki; ~0,19 USD). Összesen ~0,45 USD. Szkript: `futtat_batch5.py`.

| # | Súly | Lelet | Döntés |
|---|---|---|---|
| 1 | fontos | integrátor nélküli menetben nincs mutató a „tétel a DONTESEK-be, majd megállás” szabályra | **javítva** (F243.8): „indító integrátor nélkül a szerkesztőnek (tétel és megállás: `MUNKAMENET.md` „A4 és B5”)” |
| 2 | fontos | a DT938-kivételből kiesett a határ-ellenőr és a bíráló pontja és az „átadott kérdés” feltétel | **javítva** (F243.8): „…új ID, a határ-ellenőr és a bíráló ilyen pontjai is (…; kifejezetten átadott kérdésben az integrátor dönt; DT938)” |
| 3 | apró | „fiókművelet” nincs a Döntés-listában; a playbook 1. pontjára mutató archív-utalás kiesett | **elvetve**: a fiókművelet a Munkamód 9.-ben áll (a régi Döntés-listában sem volt); a 96 KB-os archívum csak a rá vonatkozó feladatnál nyílik, a playbook a táblában szerepel, és a 12 000 bájtos cél alatt nincs hely |
| 4 | apró | lezárt briefek, `ADATVAGYON_TERV.md`, `KESZ_LAP` A21 a régi CLAUDE.md-tartalomra mutat | **elvetve**: lezárt dokumentum, a címsor megmaradt és továbbmutat; a KESZ_LAP A21 múltbeli állapotjegyzet |
| 5 | apró | a jelentés első sora: CLAUDE.md „mért lelet” vs. BRIEF_SABLON `szerkeszto_szava`-alak | **elvetve**: a CLAUDE.md a `BRIEF_SABLON.md` „Jelentés”-re mutat, és a szerkesztő-szava alak is a mért eredményt hordja |
| 6 | fontos | K2 nem nézi a `sys.stderr`-t; a `'__main__' in szoveg` hamis negatív/pozitív | **javítva** (F243.8): stdout és stderr is kell; a `__main__` a modulszintű `if __name__ == '__main__'` AST-ból; +3 teszt |
| 7 | apró | K1 aliasokat átenged, saját `reader()`-t elkaphat; a kivétel-jelölő sztringben is érvényes | **javítva** (F243.8): `import csv as c` és `from csv import reader as r` követve, csak csv-ből importált név; kivétel csak önálló kommentsorban; +5 teszt. A sorösszevetés kapuja nincs: a szabály szövege a CLAUDE.md-ben maradt (nem törölt szabály) |
| 8 | apró | `push_elott --gyors` a kis kapukat a gyors ponttól méri (K4 csomagot nem lát) | **javítva** (F243.8): a kis kapuk az ág alapjától (`ag_alap`) mérnek. A gitleaks draft PR-on nem fut: elvetve, szándékos (a workflow dokumentálja; ready előtt fut) |
