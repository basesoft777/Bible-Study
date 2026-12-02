# Ág-takarítás 2026-11-30

**Törölve: 145 távoli (`origin/claude/*`), 162 helyi ág.** Mind teljesen benne volt az `origin/main`-ben (`merge-base --is-ancestor`, ill. `branch --merged`), nem védett, helyit worktree sem használt. Helyit `git branch -d`-vel, távolit `git push origin --delete`-tel. A teljes lista a git-reflogban/PR-okban visszakereshető (a tartalom a mainben van); külön névsor nem készült.

## Védett (nem nyúltam hozzá)
- Rögzített: charming-hawking-6ea9d8, integrator-1130-keso-3d9313, compassionate-hertz-f37e04, eloquent-haslett-1f8870, trusting-ellis-4793b2, orkesztrator-uj-cikkek-ba7133, johd-kezirat-98caac, johd-validacio-70cc1f, betu-szin-valaszto-a1599e.
- „Útravaló” csoport (utravalo-eft, UTR TEF): ágtalan session (Desktop-mappa), nincs mit védeni.
- Nyitott PR: nervous-kare-9d2361 (#820), johd-kezirat (#763), johd-validacio (#762); festive-leavitt-8dedfd és competent-murdock-2598f0 sessionjeinek PR-ja (#820) nyitott.
- Fut / 24 órán belül aktív, nincs merge-elt PR: helyorzo-kapu-252693 (fut), nyersjel-bdb-thayer-054c3f, nyitott-lezart-archival-201988, youthful-greider-838908, practical-greider-a2c6e9, thayer-a10-075149.
- Ez a session: ag-takaritas-bc4fce. `main`.
- Worktree-ben kiváltott helyi ágat nem töröltem (pl. gazda5-820, nervous-kare-local, teremt-u6).

## Be nem olvasztott ágak döntésre (K = 12 nem védett)
Távoli:
| ág | utolsó commit | PR |
|---|---|---|
| claude/f235-tervor-piros-proba | 2026-11-22 | #800 CLOSED |
| claude/f241-5b-d23-sablon | 2026-11-24 | nincs |
| claude/f241-5b-onref | 2026-11-24 | nincs |
| claude/lapnev-biblialex | 2026-11-24 | nincs |

Csak helyi (nincs PR, nincs távoli párja; a gazdasession ismeretlen):
| ág | utolsó commit | megjegyzés |
|---|---|---|
| claude/blissful-carson-c3627e, dreamy-ardinghelli-1b03d5, eager-grothendieck-21007e, epic-pasteur-e821c0, musing-hamilton-99c004, quirky-curran-f1e689 | 2026-11-23 | nincs PR, nincs worktree |
| claude/f241-5-merce | 2026-11-24 | worktree kiváltva |
| u3-mentes, u3-mentes2 | 2026-11-23 | F239 U3, nincs PR |
Továbbá a f235-tervor-piros-proba, f241-5b-d23-sablon, f241-5b-onref, lapnev-biblialex helyi másolata is megvan.
(Védett, de be nem olvasztott, nem számolt: gazda5-820, nervous-kare-local, teremt-u6 — a #820 szálé.)

## Archiválható sessionök (befejezett, MERGED PR, nem rögzített, nem fut) — csak listázva
Nem rögzítettek: 218c-gazda-3-ut-d (#919), thayer-kiadvany (#920), thayer-h-rom-kapu-t-tel (#917), ci-parhuzam (#916), hash-m-rce-friss-t-se (#914), 218c-gener-tor-gazda-ut/distracted-shaw (#899), thayer-a4 (#888), nyito-pr-ok (#880), bdb-l8 (#904), kulfoldi-eladas (#908), bdb-tobblet (#900), tarhely-elofizetes (#902), generator-gazda (#876), bdb-eladhatosag (#895), olvaso-meres (#893), f243-folytat-s (#887), olvaso-offline (#890), f243-karcsusitas (#887), integrator-1124-este (#874), integrator-1123-este (#838), integrator-1123 (#814), 218c-folytat-s-876 (nincs PR, 11-25), merce-vakfolt-kapu (#859), 218c-lsj-mondatok-vissza (#876), lxx-bdb-adatjavitas (#821), betu-vaszon (#757).
Megjegyzés: a 218c-gazda-5 (youthful-greider) és a practical-greider 24 órán belüli, PR nélküli → még védett.
