# Takarítás 2026-12-04 (Sonnet 5.5; `git fetch origin` mindkét gépen)

Eredmény: 21 helyi + 5 VPS worktree törölve; 24 session archiválva; 8 tétel a szerkesztő döntésére (2 session, 6 worktree; a 3. szakasz második táblája); a védettek külön szerepelnek.

Törlés feltétele (mindhárom): nem védett session; `status --porcelain` üres; a HEAD benne van valamelyik `origin/*` ágban (`branch -r --contains`) vagy `git cherry origin/main` szerint nincs `+`. Helyi/távoli ágat nem töröltem, `--force` nem volt.

## 1. Törölt worktree-k

| Gép | Út | Ág | Miért törölhető |
|---|---|---|---|
| helyi | Desktop\…\worktrees\agent-a1a9c7f81323588f3 | gb-fix | tiszta, remote-ban benne |
| helyi | Desktop\…\worktrees\agent-a41ad8961c73fd8f6 | claude/csere-300-gazda | tiszta, remote-ban benne |
| helyi | Desktop\…\worktrees\agent-ae361c1bd7e3c86ca | gb-fix2 | tiszta, remote-ban benne |
| helyi | Desktop\…\worktrees\agent-ae815c80585de660e | claude/jegyzet-kivetel-megkereses | tiszta, remote-ban benne |
| helyi | E:\Claude\Bible-Study\affectionate-fermat-a363f8 | claude/integrator-bdb-thayer-ujra | tiszta, remote-ban benne |
| helyi | …\beautiful-proskuriakova-0234f1 | (detached 7ad62db9) | tiszta, remote-ban benne |
| helyi | …\doku-generator-elv-5aa42c | claude/doku-generator-elv-5aa42c | tiszta, remote-ban (PR #1011 merged) |
| helyi | …\f252-szukitett-4a54aa | claude/f252-szukitett-4a54aa | tiszta, remote-ban |
| helyi | …\f253-akadaly-szemle-d62145 | claude/f253-akadaly-szemle-d62145 | tiszta, remote-ban |
| helyi | …\f254-gepsor-helyek-e5a08d | claude/f254-gepsor-helyek-e5a08d | tiszta, remote-ban |
| helyi | …\gracious-brahmagupta-4de58d | claude/gracious-brahmagupta-4de58d | tiszta, remote-ban |
| helyi | …\infallible-mcnulty-d1f9a6 | claude/infallible-mcnulty-d1f9a6 | tiszta, remote-ban |
| helyi | …\integrator-1202-delutan-400691 | claude/integrator-ket-gep | tiszta, remote-ban |
| helyi | …\integrator-1202-reggel-b1e097 | claude/integrator-1202-reggel-b1e097 | tiszta, remote-ban |
| helyi | …\javaslat-or-fc549a | claude/javaslat-or-fc549a | tiszta, remote-ban |
| helyi | …\kjv-elteres-david-4a68a3 | claude/kjv-elteres-david-4a68a3 | tiszta, remote-ban |
| helyi | …\modest-kepler-93fee6 | claude/modest-kepler-93fee6 | tiszta, remote-ban |
| helyi | …\normalizalas-c-felmeres-0bf35b | claude/normalizalas-c-felmeres-0bf35b | tiszta, a 2 commit a remote ágon (PR #1004 closed) |
| helyi | …\peaceful-rhodes-f71d5c | claude/vps-kornyezet-csapda | tiszta, remote-ban |
| helyi | …\vigilant-lamport-1a91c9 | claude/integrator-1201-akadaly-szemle | tiszta, remote-ban |
| helyi | …\xenodochial-germain-52c515 | claude/xenodochial-germain-52c515 | tiszta, remote-ban |
| VPS | ~/Bible-Study/.claude/worktrees/218c-gazda20 | (detached 58294cf2) | tiszta, remote-ban |
| VPS | …/218c-gazda21 | 218c-gazda21-munka | tiszta, remote-ban |
| VPS | …/modest-almeida-9cdf61 | claude/modest-almeida-9cdf61 | tiszta, remote-ban |
| VPS | …/musing-kilby-1f48a3 | claude/218c-f241r-jeloles-port | tiszta, remote-ban (az ágat nem töröltem) |
| VPS | …/musing-perlman-e27c28 | claude/musing-perlman-e27c28 | tiszta, remote-ban (gazda19) |

## 2. Archivált sessionök (24)

| Id | Cím | PR |
|---|---|---|
| local_1980565e | Héber transzliterációs rendszer | nincs |
| local_bd05534e | Biblialex beakadt szál figyelése | nincs |
| local_4012738f | Biblialex reggeli jelentés | nincs |
| local_aa908571 | btw: ez micsoda? (side chat) | nincs |
| local_1bfa4c42 | Berean Bible OSIS XML format | #1008 MERGED |
| local_ec8fb9d1 | KJV-eltéréslista és levéltervezet Davidnek | #1006 MERGED |
| local_51c1ab81 | Integrátor-csere (b0902eb7 után) | #1009 MERGED |
| local_eda3dad8 | Integrátor-csere (4b031570 után) | nincs |
| local_b0902eb7 | Integrátor-csere (019b5cb6 után) | #1005 MERGED |
| local_a90edefe | (C) felmérés: bemenet-réteg | #1004 CLOSED |
| local_019b5cb6 | Integrátor-csere (eda3dad8 után) | nincs |
| local_a0c9a2c4 | Javaslat-őr: F82 kiterjesztése | #1003 MERGED |
| local_6fb8e6ae | F254: párhuzamos futások | #1000 MERGED |
| local_19dcf309 | F253: akadály-jelentés | #997 MERGED |
| local_4b031570 | Integrátor-csere (8cdeb384 után) | #996 MERGED |
| local_f1cebe4c | Integrátor-csere (3209632e után) | #990 MERGED |
| local_8cdeb384 | Integrátor-csere (f1cebe4c után) | #993 MERGED |
| local_f63259aa | F252 folytatója | #994 MERGED |
| local_b8467af5 | VPS beállítása | #989 MERGED |
| local_9cf20769 | F251 harmadik | #979 MERGED |
| local_3209632e | Integrátor-csere (bd6a2240 után) | #985 MERGED |
| local_a7084142 | Integrátor-csere (d1d3a081 után) | #977 MERGED |
| local_7335630f | 218c F241r jelölés port (VPS fő checkout cwd, nem nyúltam hozzá) | #1010 MERGED |
| local_58a01412 | Gazda 19 (VPS) | #1010 MERGED |

A fő checkout (`Desktop\Bible-Study`) érintetlen (status üres) az archiválások után.

## 3. Meghagyottak

### Védett (nem nyúltam)
- Rögzített: c94cf2c5, 84458fe9, 9ec523db, 4310a3c4, fc025e60 (kuszob-kapu), 885ad849 (gazda21), 81daacee, aaa131df, e2d19264, 5d1ceec6, a57923e3, 5cdb9ebe, 756347cd, 4be06ce4, 1905ba56, ab27fc9e, fe00b66e, 1486b24f, ccf0791d, db40201b, 70a9ff20 — és a worktree-jeik.
- „Útravaló” csoport: 79ce6396, 2bdddbc7.
- Futó/dolgozó: 980a398c (felmérés); needs_input: bd6a2240 (worktree: focused-tereshkova-ccf38e).
- Nyitott PR: 0325a51b (#1002, gazda-16), 0a0d9af1 (#998), e498399a (#980; worktree recursing-bardeen), 531c6212 (#762), aaa131df (#763), e2d19264 (#762); VPS worktree `218c-zaro-lista-111532` (ága a #1002 ága), `agitated-jennings-55fa33`, `218c-gazda16-73af3b`, `amazing-blackwell-e50821`.
- Fő checkoutok: `C:\Users\bases\Desktop\Bible-Study` (main), `/home/biblialex/Bible-Study` (a VPS-é dirty=1, nem nyúltam).

### A szerkesztő döntésére
| Mi | Miért maradt |
|---|---|
| session 9a5fa91d (Gazda 15, PR #995 MERGED), VPS `218c-zaro-lista-111532` | A worktree-n a #1002 nyitott PR ága van, 3 egyedi commit; nem archiváltam |
| session c8cc3610 (Orkesztrátor, PR #843 MERGED), worktree `orkesztrator-uj-cikkek-ba7133` | A worktree-t a rögzített 81daacee is használja, 1 piszkos fájl; nem archiváltam |
| helyi worktree `competent-murdock-2598f0` (ág: nervous-kare-local) | Piszkos: 27 fájl; nincs hozzá session |
| helyi worktree `thayer-a10-075149` | Piszkos: 2 fájl; nincs hozzá session |
| helyi scratchpad-worktree `kwt` | Piszkos 4 fájl, 1 egyedi commit (nem remote-ban); más session scratchpadje |
| helyi scratchpad-worktree `mwt` | Piszkos 2 fájl, 1 egyedi commit (nem remote-ban); más session scratchpadje |
| helyi scratchpad-worktree `meres_wt` | Piszkos 1 fájl; más session scratchpadje |
| VPS scratchpad-worktree `main_fa` | Tiszta, de más session scratchpadje; nem biztos, hogy nem használja |

Nem volt szabály-ellentmondás, az integrátornak nem írtam.
