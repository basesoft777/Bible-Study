# F241 — kapitányi átadó (2026-12-21, éjfél előtt)

*Szerep: orkesztrátor, a terv kapitánya (D41); kért modell `claude-opus-5-5`, effort medium (D42). Írta a `local_6d5da992-e3c7-4d6f-9096-937cfdd20c81` kapitány 300 ezer tokennél (KONTEXTUS-300). Csere csak a szerkesztő szavára. A taskok állapota: `adat/terv_taskok.tsv`, `python eszkozok/terv_futtat.py szabad 241`. A közös jegyzetmappa: `C:\Users\bases\AppData\Local\Claude-Data\claude_pzs8sxrjxfjjc\side-session-notes\local_b7ad8861-0a6b-4f4c-8d8e-29517285a46a\`.*

## A lényeg
A KI16.1–KI16.5 munkája a main-en van (#1351–#1354, #1359, #1360, #1363). A javító utód a KI16.6–KI16.9-et viszi (16.6 → 16.7 → 16.8, majd a KI16.9 jelentése). A KI18.1 kiadás-gazda készenlétben vár. Mellette fut a KU12 ütemező-csomag a saját kapitányával (a szerkesztő jóváhagyta).

## Élő sessionök
| szerep | session | állapot |
|---|---|---|
| javító utód (KI16.6–KI16.9) | `local_52894e18-47bd-43ed-9f5a-25ce7c7c445b` | „KI16.6 indulhat” megkapta (a #1359 után); KÉSZ-eket küld, a merge és a `kesz` a kapitányé |
| KI18.1 kiadás-gazda | `local_74a5c474-673b-4b65-b92b-3db6d2800ca7` | készenlét: „KI18.1 indulhat”, ha a KI16.9 kész és a `--ki18-kapu` zöld |
| ütemező-kapitány (KU12–KU14) | `local_047eee65-f6a2-4cb8-9bcb-4957e1d02f42` | a terv átadva; doku-PR-t készít (`naplok/F241_KU12_TERV_2026-12-21.md`), utána G1/G2 gazdák |
| mérő-utód (KI16.5, #1359) | `local_6dee0c3c-2ac8-4c81-be84-d31195abf15c` | kész; nincs nyitott munkája |

## Teendők sorrendben
1. A KI16.6, 16.7, 16.8 PR-jai sorban: zöld CI, E56 zöld, egy Opus-kör `--elonezet-gyoker`-rel (a #1359 F2-döntésének feltétele), a jelentés szó szerint a `naplok/F241_KI16_jelentes.md`-ben, majd `merge_kesz.py`.
2. A KI16.5 `kesz`-e: ebben a PR-ban nyitott maradt, l. lent.
3. A KI16.9 után: „KI18.1 indulhat” a kiadás-gazdának. A C5 a szerkesztőé.
4. A `terv_taskok.tsv`-t a KU12.5 fejlécet váltva írja: amíg az nincs bent, kesz-sor doku-PR-t csak az ütemező-kapitánnyal egyeztetve nyiss.

## A kesz-jelölés csapdái
- A `terv_futtat.py kesz` a munkafa-változást is számolja. A beolvasztás utáni táblapótlást ezért `git update-index --skip-worktree adat/terv_taskok.tsv` mellett, leválasztott worktree-ben (`D:\Claude\Bible-Study\kapitany-kesz`) a merge-commiton futtasd, `--alap <merge>^1`-gyel.
- A KI16.5 (#1360, merge 131b0d7b): a diff mind írható (20 fájl, a pótolt `irhato`-val), de az ellenőrző (`lap_hibaszam.py --kapu --alap origin/main --elonezet-gyoker D:/Claude/scratch-ki16`) a mai main-en `E56: BUKÁS (17)`-et ad, miközben a mérő a PR fején ZÖLD-et mért. Valószínű ok: a #1359 (FEJ-ős szabály, E1–E6) a mérés után ment be; nem igazolt. A kibontás és a kesz-sor a következő kapitányé (alágensben; a KU12.1 `--pr` módja után egyszerűbb). Addig a KI16.5 `nyitott`.

## A kapitány döntései ebben a sessionben (a felhatalmazással)
- #1359 F2 („tábla és lista együtt kézzel”): nem javítandó; a mentés a `kesz` sha256 + KI18 sha; feltétel: a KI16.6–KI16.8 ellenőrzője `--elonezet-gyoker`-rel fut.
- PROZA-TENY `lanc_pont`: `generator`, a mondat a `leiras` végén; a `forras` érték KU-tétel.
- #1363: 3 ELTÉRÉS, mind javítandó (javítva). #1359 Opus-kör: E1–E6 javítandó (javítva), E7 KU6. A `.yaml` nem került vissza a kiterjesztés-listába (nincs yaml lapbemenet).
- KI16.7: L11 9 hely kivétel; L12 két új hely: egyértelmű TAHOT-tanúnál kézi sor, különben kivétel; ÚSZ „név (16)”: a szerkesztő 1.2 A döntése áll, kivétel indokkal; H22 B (kézi sor, 1Sám 30:22 tanúval); ISTENTISZT 831 A (kivétel, KU6).

## A szerkesztő mondatai (2026-12-21, szó szerint)
- „Add át a kapitány szerepet”; „Csináld meg a szabályokat. E szerint működjön!”; „Adjuk át ezt is egy gazdának” (→ #1365 bent).
- „Most csináljuk meg. A tervező tervezze meg Teams kivitelezésre. Ahogy az előző menetet is. A végrehajtást egy másik Kapitány intézi.”; „minden tételét”.
- „Tervező tervének átadása az ütemező-kapitánynak - jóváhagyásom nélkül nem”.
- „Elfogadom a tervet. Mehet végrehajtásra a kapitánynak. Most a 60% keret felett is , mivel van két ingyen reszet.” (a KU13 válasza: igen).

## Függő
- Takarítás (worktree-k, sessionök): csak a szerkesztő igenjére.
- KU-tételek ebben a PR-ban: a `lanc_pont` `forras` értéke; az E56 kijárata hibás alap-táblánál (E7, KU6).

## Független ellenőrzés — 1. ellenőrzés (#1366, fuggetlen-ellenor, sonnet, kockázat: adat-minta)

RENDBEN

PR #1366, base e725f3c92 (merge-base) .. origin/claude/f241-kapitany-kesz-ki16. Szint: könnyített, kockázat: adat-minta. A kódot nem érinti a diff, ezért code-review nem futott. A kért modell sonnet (adat-minta), a session Sonnet 5.5.

1. OK. `git diff --word-diff=porcelain --word-diff-regex='[^\t]+' -U0` szerint a táblában csak az `allapot`, a `hivatkozas` és az `irhato` mező változott. KI16.1–KI16.3: allapot és hivatkozas. KI16.4: allapot, hivatkozas és irhato. KI16.5: csak irhato. KI16.6: csak irhato. Sor nem jött létre és nem szűnt meg (numstat 6/6 a táblában). A diff többi fájlja három napló (`naplok/F241_KI16...`, `F241_kapitany_atado...`, `KULSO_CODEX_KI16-4-kapu...`).
2. OK. `git log -1 --format='%h %p | %s'` az öt commitra mind "Merge pull request" üzenetet mutat. c476bf4bb a #1351, 792480462 a #1352, 688bd8e9d a #1353, 9dfd38141 a #1354, e725f3c92 a #1359. Az `--alap <merge>^1` egyezik az első szülővel (pl. c476bf4bb^1 = 928af158e).
3. OK.
   - KI16.4: a pótolt útvonalak `eszkozok/ellenorzes/futtat.py`, `adat/lap_hibaszam.tsv` és `naplok/F241_KI16_jelentes.md`. Mind létezik a main-en (`git ls-tree`). A `git diff --name-only 9dfd38141^1 9dfd38141` listájában benne van a futtat.py és a lap_hibaszam.tsv. A jelentés az e725f3c92^1..e725f3c92 listában van.
   - KI16.5: a pótolt útvonalak `eszkozok/ki16_szamlalo/`, `naplok/F241_KI16_jelentes.md`, `naplok/K54_meres/` és `naplok/f241_ki16_mero_atado2_2026-12-21.md`. Mind léteznek a main-en (6, 1, 65 és 1 fájl). <!-- atado-tortenet -->
   - KI16.6: a pótolt `adat/olvasoi_nevtabla.tsv` létezik.
   - A KI16.5 sor nyitott maradt, ezért a KI16.5 pótlása nem KÉSZ-sorhoz kötött, csak az `irhato`-t bővíti.
4. OK. Az `eszkozok/ellenorzes/futtat.py --valtozott adat/terv_taskok.tsv` a `D:/Claude/scratch-wt-ellenor1366` munkafában az E45-re 0 találatot adott. Az E46–E56 is 0 találatú. Csak FIGYELMEZTETÉS-ek jelentek meg az `adat/szamlalo_meresek.tsv` soraira (a `terv_taskok.tsv`-nek nem része), hiba nem. A munkafát `git worktree remove --force` eltávolította.

Kötelező lista: kiszűrt vagy törölt sor nincs. Táblasor-Δ: `adat/terv_taskok.tsv` 0 (6 sor mindkét oldalon), más adat- vagy konkordancia-tábla nem változott, a küszöb (10) nem teljesül. A ⛔ pontok nem érintettek.
