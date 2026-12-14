# PR2 javaslat (skillek) — 2026-12-14, a kiadási-mód-gazda session

Csak javaslat, a bevitel a szerkesztő engedélyszabálya után jön. A tervezett ág `claude/f241-skill-folyamat`, origin/main-ről. Minden cél a repó bevett alakjában, a `.claude/commands/` alatt (a `doku-pr.md`/`pr-kor.md` mintájára), nem a `.claude/skills/` alatt.

| Fájl itt | Cél a repóban | Mit tesz |
|---|---|---|
| `gazda-indit.md` | `.claude/commands/gazda-indit.md` (új) | (f) a gazdaindító brief egységes váza (`title`/`prompt`/`background`); a szabályhelyekre hivatkozik, szabályt nem másol (F184). A bevitelnél a fájl 6. sorát (a `<!-- JAVASLAT … -->` megjegyzést) töröld. |
| `pr_kor_es_csere_modositas.py` | `.claude/commands/pr-kor.md` és `.claude/commands/csere.md` (módosítás) | (d) `pr-kor` 4. lépés: az ellenőri ítélet minden körben PR-kommentként (`gh pr comment`; első sor: kör és ítélet, második: base..head tartomány, ellenőr, szint; utána a tételek); a 6. lépés és a jelentés 2. sora ehhez igazítva. (e) `csere` 2. lépés: push előtt `python eszkozok/push_elott.py --lepes E2-E39` (a `futtat.py` a CI argumentumaival a változott fájlokra, a bemásolt jegyzetekre is); `HIBA`-nál nincs push; a jelentés 1. sora a kapu eredményével. |

Futtatás a bevitelkor: `python pr_kor_es_csere_modositas.py <a munkafa gyökere>`. Minden cseréhez pontosan egy találatot vár (`assert`), eltérésnél nem ír.

A szövegeket ellenőr még nem nézte; a bevitel után az Opus-ellenőr a `/pr-kor` szerint fut.
