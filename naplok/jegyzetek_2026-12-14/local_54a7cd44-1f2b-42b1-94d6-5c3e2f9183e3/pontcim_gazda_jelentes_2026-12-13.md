# pontcim-gazda — jelentés (2026-12-13, PR #1224)

Mért: a pontcim (B17) kétirányú hibaszáma 216 → 97 (157 → 96 üres hiba-sor, 59 → 1 fordított). A lap teljes BDB-tábláján a régi laphoz képest 0 romlás; négy név szerinti kivételen a régi (üres) kimenet áll: H4191/17, H4529/3, H6626/3, H7502/5.

- Ág és PR: `claude/f241-pontcim`, https://github.com/basesoft777/Bible-Study/pull/1224 (fej: 54709c695). A CI fut; merge és C5 nem az enyém.
- Kapu: a `push_elott.py --helyi-lapgen` a pusholt fejen 0 HIBA-t adott, az F251 lapgen-tesztsorban nincs új bukás. Az olvasói mérce eltérése figyelmeztetés (7/18 oldal); a /szo/H0251 eltérése szándékos.
- Ellenőrzés: Opus-minősítés a táblán kívüli 557 változásra. A független ellenőr (Opus) két kört futott: az 1. kör S1-et, a 2. kör 9 romlást talált, mindkettő javítva. A 2. kör utáni javítást harmadik kör nem ellenőrizte; az érintett sorokat a main értékeivel összevetettem.
- Döntés: a #1224 döntésfájljának kétirányú számláló döntése (`dontesek/uj/f241-pontcim.md`).
- Mérőeszközök a scratchpadben (`C:\Users\bases\AppData\Local\Temp\claude\s\529535073446\scratchpad\`):
  - `alap_minden.tsv`: a main glossza-pillanatképe;
  - `valt_itelet.tsv`, `valt_itelet_2.tsv`: Opus-ítéletek;
  - `kiert.py`: kiértékelő;
  - `regi/`: a main ideiglenes munkafája.
- Nyitott:
  - 96 üres hiba-sor: ragozott vagy személyes arany, héber szó a glosszában, S7/EN-arany;
  - 10 régi NEM_RESZLET glossza: régi hamis olvasói tartalom, döntésre;
  - a következő kör (orkesztrátor): `gondolatjel_nem_jelentes`, mert a számláló vak (H1895/3, H1854/7, H1931/7, H2015/22). A PR merge-e után indul.
