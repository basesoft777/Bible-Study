# Takarítás-felmérés 2026-12-06 (Sonnet 5.5; `git fetch origin` mindkét gépen, 10:04Z-kor)

Eredmény: 12 worktree törölhető (helyi 7, VPS 5) és 13 session archiválható (helyi 8, VPS 5); 7 session és 18 worktree kétes (a 3. tábla); védett 27 session és 21 worktree; 13 session (és tiszta worktree-jeik) 24 órán belül tétlen, ezek ma még nem jelöltek (5. szakasz). Aktív session összesen 60 (27 + 13 + 7 + 13). Semmit nem töröltem, nem archiváltam, ágat nem módosítottam.

Módszer: a `naplok/TAKARITAS_2026-12-04.md` feltételei. Worktree-jelölt, ha nem védett, `status --porcelain` üres, és a HEAD benne van valamelyik `origin/*` ágban vagy `git cherry origin/main` szerint nincs `+` sora. Session-jelölt, ha nem védett, a PR-ja beolvadt vagy lezárt (vagy nincs PR-ja és a munkája biztonságban van), és 2026-12-05 10:04Z óta tétlen. A `pinned` mező a mostani állapot (`list_sessions`, archiváltakkal együtt, 500 sor).

Futtatási megjegyzés a végrehajtónak: a VPS-en a worktree-t a `~/Bible-Study` fő checkoutból kell eltávolítani (`git worktree remove <út>`), `--force` nélkül; ha bármelyik sor `status` ellenőrzése a törlés előtt nem üres, az a sor kimarad.

## 1. Törölhető worktree-k

| Gép | Teljes út | Ág | Miért törölhető | Session (teljes id) |
|---|---|---|---|---|
| helyi | E:\Claude\Bible-Study\vigilant-murdock-707afb | claude/vigilant-murdock-707afb | tiszta, a HEAD a remote-ban (nincs `+`) | local_d3df99f9-1e51-457a-a808-e0ca2fb9d03b |
| helyi | E:\Claude\Bible-Study\integrator-doku-edd44f | claude/helyorzo-kapu-z15 | tiszta, a HEAD a remote-ban (a session PR #1021 MERGED) | local_9389e6d9-4c1f-4724-8aed-1f772d80e2b2 |
| helyi | E:\Claude\Bible-Study\jegyzet-leltar-3d72ae | claude/jegyzet-leltar-3d72ae | tiszta, a HEAD a remote-ban (PR #1019 MERGED) | local_c422f5d9-919a-4424-8414-c7c70c4d5982 |
| helyi | E:\Claude\Bible-Study\integrator-78c-utod-175e94 | claude/integrator-78c-utod-175e94 | tiszta, a HEAD a remote-ban | local_d84155ba-6dfa-427b-829d-bdcc0f1cf87d |
| helyi | E:\Claude\Bible-Study\integrator-c94-utod-28e0b0 | claude/integrator-c94-utod-28e0b0 | tiszta, a HEAD a remote-ban | local_78c317ee-bf1f-4587-93c5-537899a298f9 |
| helyi | E:\Claude\Bible-Study\portolatlan-felmeres-c131e2 | claude/portolatlan-felmeres-c131e2 | tiszta, a HEAD a remote-ban (PR #1013 MERGED) | local_980a398c-42fe-4481-a3ac-ce12473e800f |
| helyi | E:\Claude\Bible-Study\lucid-morse-c5d863 | claude/kjv-elteres-david-4a68a3 | tiszta, a HEAD a remote-ban (PR #1006 MERGED) | local_ec8fb9d1-78c3-41c0-8f4f-d0db911a8bd2 |
| VPS | /home/biblialex/Bible-Study/.claude/worktrees/z15-teremt001-ujrameres-f88c57 | claude/z15-teremt001-ujrameres-f88c57 | tiszta, a HEAD a remote-ban (PR #1020 MERGED) | local_01189e25-9996-4bf0-9e55-23efad70a752 |
| VPS | /home/biblialex/Bible-Study/.claude/worktrees/szoeredet-generator-2-b911fe | claude/szoeredet-generator-2-b911fe | tiszta, a HEAD a remote-ban (PR #1018 MERGED) | local_cdcdd29a-3211-49e3-ae08-8c8c6705e44d |
| VPS | /home/biblialex/Bible-Study/.claude/worktrees/szoeredet-generator-71676c | claude/szoeredet-generator-71676c | tiszta, a HEAD a remote-ban | local_462362c1-aca1-46f8-8633-339737956b3e |
| VPS | /tmp/claude-1001/-home-biblialex-Bible-Study--claude-worktrees-szoeredet-generator-71676c/fe9878c1-4332-4d30-bfb4-9e566aadab51/scratchpad/base | (detached) | tiszta, a HEAD a remote-ban; a fenti jelölt session scratchpadje | local_462362c1-aca1-46f8-8633-339737956b3e |
| VPS | /home/biblialex/Bible-Study/.claude/worktrees/szoeredet-kiolvaso-29d684 | claude/szoeredet-kiolvaso-29d684 | tiszta, a HEAD a remote-ban (PR #1015 MERGED) | local_cfb514f0-23ad-4acd-8d13-4712e0599057 |

Ágat egyiknél sem kell törölni (a 12-04-i szabály).

## 2. Archiválható sessionök

| Id (teljes) | Cím | PR és állapota | Utolsó aktivitás (UTC) |
|---|---|---|---|
| local_d3df99f9-1e51-457a-a808-e0ca2fb9d03b | Integrátor-csere (d84155ba után, 300 ezer token) | nincs (a munka a remote-ban) | 2026-12-05 09:56 |
| local_9389e6d9-4c1f-4724-8aed-1f772d80e2b2 | Doku-PR: Z15 újramérés, átlettér, kiolvasó-leírás | #1021 MERGED | 2026-12-05 09:32 |
| local_c422f5d9-919a-4424-8414-c7c70c4d5982 | Jegyzet-leltár: a kint maradt fájlok a repóba | #1019 MERGED | 2026-12-05 09:05 |
| local_d84155ba-6dfa-427b-829d-bdcc0f1cf87d | Integrátor-csere (78c317ee után, 300 ezer token) | nincs (a munka a remote-ban) | 2026-12-05 08:37 |
| local_78c317ee-bf1f-4587-93c5-537899a298f9 | Integrátor-csere (c94cf2c5 után, 300 ezer token) | nincs (a munka a remote-ban) | 2026-12-04 17:19 |
| local_980a398c-42fe-4481-a3ac-ce12473e800f | DT1031: a portolatlan generátorágak felmérése | #1013 MERGED | 2026-12-04 13:38 |
| local_c5129879-78c0-4b0c-bf1c-e0df8da3ed12 | Doku-PR: generátor-elv, IRANY-sor, jegyzet-leltár | #1011 MERGED | 2026-12-04 06:44 (a worktree-je már nincs) |
| local_ec8fb9d1-78c3-41c0-8f4f-d0db911a8bd2 | KJV-eltéréslista és levéltervezet Davidnek | #1006 MERGED | 2026-12-03 17:58 |
| local_01189e25-9996-4bf0-9e55-23efad70a752 | 241 Z15: a TEREMT-001 112 tételének újramérése (VPS) | #1020 MERGED | 2026-12-05 09:20 |
| local_cdcdd29a-3211-49e3-ae08-8c8c6705e44d | 241 P6b folytatás: a szó eredete a lapon — PR (VPS) | #1018 MERGED | 2026-12-05 08:40 |
| local_462362c1-aca1-46f8-8633-339737956b3e | 241 P6b: a szó eredete a lapon — generátor-PR (VPS) | nincs (a munka a remote-ban) | 2026-12-04 17:24 |
| local_cfb514f0-23ad-4acd-8d13-4712e0599057 | 241 P6a: a szó eredetének közös kiolvasója (VPS) | #1015 MERGED | 2026-12-04 16:54 |
| local_9a5fa91d-8b5f-4184-953a-a43f0098aa66 | 218c gazda 15: a záró lista lapot író része (VPS) | #995 MERGED | 2026-12-03 11:49 — **csak a session**; a worktree-je (`…/218c-zaro-lista-111532`) marad: a nyitott #1002 draft PR ágán áll (`claude/218c-antrop-probalap`, 3 egyedi commit) |

## 3. Kétes tételek a szerkesztőnek

Sessionök:

| Mi | Mi veszne el, ha törlődik |
|---|---|
| local_84458fe9-809a-4304-b579-a0abcb01f366 (Integrátor-csere 9ec523db után) és worktree-je E:\Claude\Bible-Study\busy-nightingale-b2ac85 (`claude/busy-nightingale-b2ac85`); korábban rögzített, most nem | 16 commit nincs egy remote ágon sem; ebből 2 (`DT1037`, `DT1038`, a generátor-próba és a homonima-előfeltétel elvetése) a main-ben sincs meg, a többi más úton beolvadt |
| local_9ec523db-6661-4492-8fd6-2815166ca074 (Integrátor-csere 4310a3c4 után) és worktree-je E:\Claude\Bible-Study\bold-shamir-4ec8df; korábban rögzített, most nem | ugyanaz a 2 pusholatlan döntéscommit (`DT1037`, `DT1038`) elveszne |
| local_4310a3c4-1714-4e5a-a349-50e8e3f52ee6 (Integrátor-csere 51c1ab81 után, unread) és worktree-je E:\Claude\Bible-Study\beautiful-newton-df8688; 12-04-én rögzített volt, most nem | semmi (tiszta, pusholt); csak azt kell eldönteni, a pin levétele szándékos volt-e |
| local_fc025e60-d9f5-44a9-ac3b-d0e6c315a677 (Küszöb alatti motívumok gépi kapuja, #1012 MERGED) és worktree-je E:\Claude\Bible-Study\kuszob-kapu-3ba047; 12-04-én rögzített volt, most nem | semmi (tiszta, pusholt); ugyanaz a pin-kérdés |
| local_885ad849-8a26-4d28-8642-9e9b93adb30a (Gazda 21, VPS, #1010 MERGED) és worktree-je …/worktrees/amazing-blackwell-e50821; 12-04-én rögzített volt, most nem | semmi (tiszta, pusholt); ugyanaz a pin-kérdés |
| local_c8cc3610-84cb-4dc5-a316-803281316097 (Orkesztrátor, #843 MERGED; idle 11-24) | a worktree-je (Desktop\…\worktrees\orkesztrator-uj-cikkek-ba7133, 1 piszkos fájl) a rögzített local_81daacee-é is; a session archiválása a közös worktree-t veszélyeztetheti |
| local_2aca1ec8-8e5f-4849-a856-6c96649ea837 (241 Z16 fő session, VPS, nincs PR) és worktree-je …/z16-teremt001-javitokor-ff646f | 113 nem commitolt fájl a worktree-ben |

Worktree-k session nélkül vagy piszkosan:

| Gép és út | Mi veszne el |
|---|---|
| helyi E:\Claude\Bible-Study\competent-murdock-2598f0 (ág: nervous-kare-local; nincs session) | 27 nem commitolt fájl |
| helyi E:\Claude\Bible-Study\thayer-a10-075149 (nincs session) | 2 nem commitolt fájl |
| helyi …\scratchpad\kwt (C:\Users\bases\AppData\Local\Temp\claude\07259993e15cb6a3\52ff6a9e-48ac-4f0c-80ba-bb4c4b7b039d\scratchpad\kwt) | 4 piszkos fájl és 1 egyedi, sehol nem pusholt commit (56b8423a); más session scratchpadje |
| helyi …\scratchpad\mwt (ugyanott, `mwt`) | 2 piszkos fájl és 1 egyedi, pusholatlan commit (9ca805a9) |
| helyi …\scratchpad\meres_wt (C:\Users\bases\AppData\Local\Temp\claude\36ca80b43bf2ecae\3201e9c8-a5b8-454f-80f7-278317f26f03\scratchpad\meres_wt) | 1 piszkos fájl; más session scratchpadje |
| VPS …/worktrees/brave-mendel-8f0242 (session local_28c69929…, 22,7 órája tétlen) | 93 nem commitolt fájl |
| VPS …/worktrees/infallible-spence-7f583d (session local_9e44a571…, 21 órája tétlen) | 78 nem commitolt fájl |
| VPS ~/wt-folyamat-harom (detached, tiszta, remote-ban) | semmi, de a gazdája a rögzített local_a40ddec0 (kapuproba); a gazda mondja meg, kell-e még |
| VPS /tmp/claude-1001/…/scratchpad/{alap, mainfej, main_fa, alapfa} (tiszták, remote-ban; `main_fa` a 12-04-i is) | semmi, de más sessionök scratchpadjei (brave-mendel, infallible-spence, suspicious-lichterman, zealous-curran, a fő checkout sessionje); ezek szülő sessionjének archiválásakor tűnnek el maguktól |

Megjegyzés: a VPS fő checkout (`~/Bible-Study`, ág `claude/f241-z17-mondatnyom`) piszkos (10 fájl) és 2 pusholatlan commitja van; védett, nem nyúlni, de a tervező gazda (local_a28284b1) tudjon róla.

## 4. Védettek

Rögzített (pinned): local_dbdadfeb (integrátor), local_a28284b1 (tervező gazda, VPS), local_db8c019d (koord-mag), local_f71a68ff (előd), local_a40ddec0 (folyamat-harom), local_3c838c71 (integrator-8), local_1bfa4c42 (Berean OSIS), local_81daacee, local_aaa131df, local_e2d19264, local_5d1ceec6, local_a57923e3, local_5cdb9ebe, local_756347cd, local_4be06ce4, local_1905ba56, local_ab27fc9e, local_fe00b66e.
„Útravaló” csoport: local_2bdddbc7, local_79ce6396. (Az „Integrátor: aktív szálak” csoport 11 sessionje mind archivált; nem érintett.)
Futó, kérdésre váró: local_979b4ff7 (Takarítás: végrehajtás, a cwd-je a dreamy-tereshkova worktree), local_bd6a2240 (needs_input), local_ab19a2ec (needs_input, VPS).
Nyitott PR-ú: local_0325a51b (#1002), local_0a0d9af1 (#998), local_e498399a (#980), local_531c6212 (#762); a #981 (f252-kiegeszitok) és #1031 (befogadas, a28284b1) ága is.
Védett worktree-k: Desktop\Bible-Study (main) és `.claude\worktrees\orkesztrator-uj-cikkek-ba7133`; D:\Claude\Bible-Study\{compassionate-leakey-3f4ecd, dreamy-tereshkova-c6e241, koordinacio-mag-7eb7fa, folyamat-harom-08378c, practical-bell-f278a2}; E:\Claude\Bible-Study\{focused-tereshkova-ccf38e, betu-szin-valaszto-a1599e, johd-kezirat-98caac, johd-validacio-70cc1f, nostalgic-torvalds-bd6c3d, recursing-bardeen-1a717a}; VPS: ~/Bible-Study, ~/kapu-koordmag, …/worktrees/{218c-gazda16-73af3b, 218c-zaro-lista-111532, agitated-jennings-55fa33, suspicious-lichterman-a2e7ae}, a befog és alapfa scratchpad.

## 5. Még nem jelölt: 24 órán belül tétlen (újramérendő, ha később fut a végrehajtás)

Sessionök (a 24 órát ekkor töltik): local_badfd258 (z16-gazda2, 12-06 10:08), local_ce12b9b9 (z16-gazda3, 12-06 10:40; worktree priceless-ritchie-a42731 tiszta), local_4bf1ce95 (#1022 MERGED; nice-greider-c7ae56 tiszta, 12-06 11:11), local_28c69929 (12-06 11:26, piszkos worktree), local_1e4722bc (keen-gagarin-0283db tiszta, 12-06 11:30), local_9e44a571 (13:01, piszkos worktree), local_59df084f (#1025 MERGED, kontextus-300-f3a5fa tiszta, 13:30), local_7fb5af7e (#1024 MERGED, quizzical-aryabhata-d7fbc7 tiszta, 14:45), local_63998d3a (zealous-curran-b86cb5 tiszta, 15:19), local_c3185862 (z16-gazda8, 16:28), local_c5bcb922 (#1028 MERGED, eloquent-swartz-224765 tiszta, de a worktree ágát valaki `claude/generator-modszer-kulso2`-re váltotta: előbb kiderítendő, ki használja; 21:18), local_d8282d7c (#1029 MERGED, 12-06 08:23 ma), local_ac7cf1ac (#1029 MERGED, 12-06 09:06 ma).

## Végrehajtás (2026-12-06, a takarítás-session, local_ced620ae)

Összesítés: 22 worktree törölve (helyi 14, VPS 8); 26 session archiválva; 0 kihagyva. Semmit nem töröltem `--force`-szal, ágat nem töröltem, a `kwt`, `mwt`, `meres_wt` és a többi kizárt scratchpad-worktree érintetlen.

**Worktree-k törölve** (`git worktree remove`, előtte `status --porcelain` üres és a HEAD a remote-ban vagy a `cherry` szerint nincs `+`; a busy-nightingale és bold-shamir csak a `status` ellenőrzésen ment át, az integrátor kivételével; `git worktree prune` mindkét gépen):
- Helyi, 1. tábla (7): vigilant-murdock-707afb, integrator-doku-edd44f, jegyzet-leltar-3d72ae, integrator-78c-utod-175e94, integrator-c94-utod-28e0b0, portolatlan-felmeres-c131e2, lucid-morse-c5d863
- Helyi, 3. tábla B-rész (4): beautiful-newton-df8688, kuszob-kapu-3ba047, busy-nightingale-b2ac85, bold-shamir-4ec8df
- Helyi, 5. szakasz C-rész (3): nice-greider-c7ae56, kontextus-300-f3a5fa, quizzical-aryabhata-d7fbc7 (D:\)
- VPS, 1. tábla (5): z15-teremt001-ujrameres-f88c57, szoeredet-generator-2-b911fe, szoeredet-generator-71676c, szoeredet-kiolvaso-29d684, a szoeredet-generator-71676c scratchpad `base` worktree-je
- VPS, 3. tábla B-rész (1): amazing-blackwell-e50821
- VPS, 5. szakasz C-rész (2): priceless-ritchie-a42731, z16-gazda2-aa2c54

**Sessionök archiválva** (`get_session` után, nem rögzített, nem Útravaló, nem working/needs_input):
- 1. és 2. tábla (13): d3df99f9, 9389e6d9, c422f5d9, d84155ba, 78c317ee, 980a398c, c5129879, ec8fb9d1, 01189e25, cdcdd29a, 462362c1, cfb514f0, 9a5fa91d (a worktree-je marad)
- 3. tábla B-rész (5): 4310a3c4, fc025e60, 885ad849, 84458fe9, 9ec523db
- 5. szakasz C-rész (8): 4bf1ce95, 59df084f, 7fb5af7e, d8282d7c, ac7cf1ac, ce12b9b9, badfd258, c3185862

**Megjegyzések:**
- Az archiválás kaszkádolt: a d3df99f9 mellékesen archiválta a local_2aca1ec8-at (a D-listán, érintetlenül kell maradnia). Ezt az `unarchive_session`-nel visszaállítottam; a worktree-je nem változott.
- d8282d7c, ac7cf1ac és c3185862 sessionjének nincs worktree-je (`worktreePath` üres); a session-feltételek alapján archiváltam. A c3185862-nek nincs saját PR-ja a `list_sessions`-ben (a többi a #1029-hez tartozik); ezt az integrátor döntésére hagytam, de az archiválás visszavonható.
- A `get_session` ellenőrzés a törlések és archiválások előtt, egy körben történt, nem közvetlenül minden egyes archiválás előtt.
- Érintetlen: local_c8cc3610, 2aca1ec8, c5bcb922, 1e4722bc, 63998d3a, 28c69929, 9e44a571, a session nélküli piszkos worktree-k (competent-murdock, thayer-a10), minden scratchpad-worktree (kwt, mwt, meres_wt, a többi `alap`/`mainfej`/`main_fa`/`alapfa`), a VPS ~/wt-folyamat-harom, a 4. szakasz védettjei és a 5. szakasz többi tétele.
