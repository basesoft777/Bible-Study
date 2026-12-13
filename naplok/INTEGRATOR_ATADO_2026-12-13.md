# Integrátori (orkesztrátori) átadó — 2026-12-13 10:35 CET, pillanatfelvétel

*Átadó szerkesztői kérésre. A tartós szálállapot: `naplok/F241_IRANYITAS.md` (D20–D25, „Nyitott kérdések”). Ez a fájl pillanatkép; ha valami azóta változott, az élő állapot (git, `gh`, `gepsor.py allapot`) az irányadó. Előd: az „Integrátor” session (local_795138f1…), Opus 5.5, kb. 540 ezer token.*

## 1. Cél és engedélyezett munka

- **Cél:** a Biblialex motívumlexikon generátorának hibamentesítése a gyökérokon (F241-D20), okonkénti gépi számlálóval a teljes kimeneten; egy ok kész, ha 0, vagy maradéka név szerint nyitott (D22). Utána a három kiadott lap (TEREMT-001, HAMART-001, ISTENTISZT-001) új kiadása (C5, a szerkesztőé).
- **Engedélyezve most:** a D20 három ágának beolvasztása (sorrend: generátor ✔ → Thayer–BDB → csapat-ág), a D23-kör (a záró olvasás 8 oka), és a D25-ben rögzített utólépések. A szálkorlát feloldva (D24/#1185); a fájlhatár és a gépenkénti egy lapgen-futás marad (a VPS-en a szerkesztő: „Maradjon egy”, memória-korlát).
- **Mérce ma reggel óta (az ágakon mérve):** a 16 eredeti D20-okból 14 kész vagy név szerint lezárt; a 8 D23-okból 5 kész; a négy lapon a hibahelyek 87 → 6. A main-en a generátor-PR (#1184) és a kis PR-ok vannak bent; a többi az ágakon.

## 2. Futó szálak (élőben ellenőrizve 10:35-kor)

| szál | session (gazda) | ág / fej | állapot |
|---|---|---|---|
| Thayer–BDB PR | [d20-thayer-bdb-2](#local_4f1a8575-8272-4f90-9f7c-76cbd744c1b6), Sonnet | `claude/f241-d20-thayer-bdb-9b0c2c` @ `560cae8df` (10:35) | ⚠ A VPS-kapu a `843def427`-en fut (10:27 óta) — a fej azóta újra változott, a futás valószínűleg elavult. Első lépés: tisztázni a gazdával (a „YHWH Elohim Cebaót” javítás került-e be később). Utána: független ellenőr, C5-lista, PR „[ELLENŐRZŐ]”, merge nélkül. |
| Csapat-ág beolvasztás | [d20-team-merge](#local_66f5aca7-b175-4722-88d2-92c9a6bed39c), Opus | `claude/f241-d20-team-merge-c414d6` @ `a41c8882f` | A Thayer–BDB `63787c4fd`-re épül; a Thayer új fejére újra rá kell építeni. Számlálók zöldek (Thayer-okok 0, `szotari_jel` 0, BDB-ZAROJEL 24 név szerint). C5 és kapu vár. A csak-VPS `claude/f241-d20-team-ci` (`a6f32a838`, workflow) a helyi gépről pusholandó ebben a PR-ban. |
| D23-generátorkör | [d23-generator](#local_ab0f9c30-8eaa-4851-8119-9e3a48219f9b), Opus | `claude/f241-d23-generator` @ `768ea18aa` (09:58) | M1–M6, K1–K5, K55, arámi rövidítés commitolva; az M7b és a közös kereső (szerkesztő: „Mindkettő mehet”) commitja, utána négylapos próba helyben, újramérés, ellenőr, C5-lista, PR. Az új okok a két ág merge-éig külön fájlban (`adat/hibaokok_d23_jelolt.tsv`), a K5-javítósor a merge után. |
| Apparátus-visszaesés | (alágens volt) | PR [#1190](https://github.com/basesoft777/Bible-Study/pull/1190), CI zöld | Rövid olvasó-sáv; a szerkesztő látta az előnézetet, merge-szót még nem adott. A Thayer–BDB után, rebase-szel (mindkettő a `blokkok.py`-t írja). |
| Független ellenőr → Opus | (alágens) | PR [#1194](https://github.com/basesoft777/Bible-Study/pull/1194) | ⚠ CI: 1 FAILURE — megnézni, mi bukott; a szerkesztő: „opus legyen”. |
| Eszközök 3 | (alágens fut) | `claude/integrator-eszkozok-3` | gépsor: elavult jegyek kiszűrése; kontextus-kapu hook 300 → 600 (a szerkesztő: „mehet mind a három”). |

**VPS:** a gépsorban csak a Thayer–BDB-kapu fut. Claude-folyamatok: a feloszlatott VPS-Team-vezető (`d20-team` munkafa, tétlen, a csapat-ág merge-éig marad), és egy 17 órás, kézi bash-ból indított `claude --model claude-opus-5-5` (pid 4102190, ismeretlen gazda — a szerkesztőt kérdezni, mielőtt bárki hozzányúl).

## 3. Döntések, nyitott kérdések, akadályok

- **Rögzítve:** `naplok/F241_IRANYITAS.md` D23 (#1182), D24 (#1183), D25 (#1192, #1193). A ma még be nem vitt döntések (a görög glossza, a független ellenőr modellje) a közös jegyzetben: `side-session-notes/local_3067497c…/INTEGRATOR_DONTESEK_IRANYITASBA_2026-12-12.md` → a következő doku-PR-ban a D-szakaszba.
- **Nyitott (a szerkesztőé):** C5 a Thayer–BDB, a csapat-ág és a D23 PR-jaihoz (a kiadott lapokhoz mérve, commitonként; a prózasorokat az integrátor ítéli meg, D25); a TEREMT-001 896-os prózasora és új hamis-párhuzam része (befagyasztott lap); a #1181 hookjának bekötése a `.claude/settings.json`-ba.
- **Nyitott (integrátori, sorrend):** a Thayer–BDB merge-e után: (1) #1190 rebase + merge; (2) görög nyelvtani lista: 6 szó glossza-bővítése, a διά/ὑπό eset szerinti szétválasztása (`D:\Claude\scratch-szabaly\gorog28.tsv`); (3) a csapat-ág PR. A három ág merge-e után: a D23-okok beemelése a `hibaokok.tsv`-be, a K5 javítósora, a számláló-pontossági kapu (K54), a `pontcim` és a `sece_homonim` maradéka. A következő C5 előtt: a B19 gépi újraalapozása (K57).
- **Akadályok:** a VPS-sor egyfutásos (elavult jegyeket kivonni, kapu csak a végleges fejen); a helyi C: meghajtón 22 GB szabad.
- **Mérések, bizonyítékok:** a szabályréteg vak mintája 149/150 = 99,3% (`D:\Claude\scratch-szabaly\minta_itelet.tsv`); a D23-számlálók v2 (`D:\Claude\scratch-d23\SPEC.md`); a K56 első csere-mérése: átadóval 101 ezer token az első érdemi lépésig, átadó nélkül 268 ezer; a B19-eltéréslista archívuma `D:\Claude\mentes-b19-2026-12-13\`; munkafa-mentések `D:\Claude\mentes-worktree-2026-12-13\` (22 bundle).

## 4. Elvetett megoldások (újrapróbálni kockázatos)

- **Batch API a szótári zárójelekre (N253):** az F0.70-ben 35% hibaarány, visszavonva; a szerkesztő ma is: „Igen, maradjon” (kézzel, B78-sorral).
- **Teams a VPS-en:** nem kapcsolt be, a csapat feloszlott; alágensek kifejezett modellel.
- **Két lapgen-futás egyszerre a VPS-en:** a memória nem bírja (szerkesztő: „Maradjon egy”).
- **A B19 1 485 eltérésének soronkénti engedélyezése:** a soronkénti hash-kötés tette elavulttá; helyette újraalapozás a következő C5-nél, okhoz kötött engedély (D25).
- **A hamis párhuzam szövetségi szűkítése:** az új generátor visszaesése volt a kiadott laphoz képest; a döntés: teljes Károli, közös kereső.
- **Modell nélküli alágens-hívás:** a hívó Opusát örökli; tilos.

## 5. Az utód első lépései

1. Modell-ellenőrzés; az `allapot-felmero` agent hívása (`origin/main`, a fenti öt ág és a PR-ok, VPS kérésre); a fő munkafa `git merge --ff-only origin/main` (ma reggel 67 commitot állt).
2. A Thayer–BDB-gazdától: a `560cae8df` fej végleges-e, és fut-e rajta kapu; a régi (`843def427`) jegy kivonása.
3. A #1194 bukó CI-lépése: ok, javítás.
4. A futó szálak jelentéseinek fogadása; PR-ok C5-listái a szerkesztő elé (ajánlással).
5. A közös jegyzet még be nem vitt döntéseinek doku-PR-ja (a `/doku-pr` skill).

**Szabályok, amelyeket ma tanultunk:** átadó csak a szerkesztő kérésére, 600 ezernél egy figyelmeztetés (a hook még 300-at ír; javítás folyamatban); csere: repóbeli átadó + `handoff`-mutató (`/csere`); a gazdák minden gépi lépést kifejezett modellű alágensre bíznak, ellenőrzés: `atirat-ellenor`; határkérdés a megnyitott cikkeknél csak új bizonyítékkal, előtte `adat/jeloltek.tsv`.
