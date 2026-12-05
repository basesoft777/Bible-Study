# F241 Z16 — átadó a 9. gazdától (2026-12-05 éjjel, kb. 275 ezer tokennél)

**Állapot:** a döntésfájl „a 9. gazdának” szakaszának (i)–(ii) pontja kész a kapujával (2a79b1fa); a lapgen-tesztsor **589 / 0 bukás**; a három lap generálása, a visszaesés-kapu (a main 4e8cece0 alaplapjaihoz) és a számlálók RENDBEN; a lapok a `~/jegyzetek/218c/lapok/`-ban (`FORRAS.txt`). A main 309cd46d beolvasztva (6a5e1206; csak dokumentum, újragenerálás nem kellett). A `push_elott` 4 korábbi bukott lépése javítva (af81f9e4); részletek: `naplok/F241_Z16_jelentes.md` 6d és 7. pont 9.

Ág: `claude/f241-z16-teremt001-javitokor`. Modell: claude-opus-5-5 (kért: Opus). Gép: VPS. Irányadó: ez az átadó, a jelentés 6d, a döntésfájl utolsó két szakasza (`~/jegyzetek/218c/INTEGRATOR_DONTESEK_218c.md`: „a 9. gazdának” és a DT-F241jm = DT1053 szakasz). Integrátor most: local_f71a68ff-a003-4aba-bc9f-af9ddd151890.

## Hátra (sorrendben)
1. **`push_elott` (lefutott af81f9e4-en; a 10. gazdánál csak a code-review utáni változásra)** (`~/Bible-Study/.venv/bin/python eszkozok/push_elott.py --pr-cim "[ELLENŐRZŐ] F241.Z16: …"`, kb. 25 perc): az utolsó futás eredménye a 9. gazda záró üzenetében / `naplok/F241_Z16_jelentes.md` 6d. Ami várhatóan marad: az F232 olvasó-lépés (`test_3b_thayer_fordites_nelkul_jelzes`, `teszt_tetelmerce.test_t22` — a main 4e8cece0-n is bukik, mérve; `teszt_sebesseg` — gépterhelés). Kérdés az integrátornál (jelentés 7. pont 9.): ismert helyi bukásnak vegyük-e fel.
2. **PR: kész, https://github.com/basesoft777/Bible-Study/pull/1029 (fej bb2f1f00; a `push_elott` utolsó futása: 2 nem ági HIBA, jelentés 6d).** Eredetileg: cím `[ELLENŐRZŐ] F241.Z16: …` (E16: az ág a `test_szabalyok.py`-t érinti); a leírás első sora: Mérce · Állapot · Következő · Akadály; a lapokat **nem nevezi kiadhatónak**: „a Z16 javítókör lezárása; a kiadás a mondatfajtánkénti javítás (DT1053, korábban DT-F241jm) után”.
3. `/code-review high`, a leletek a jelentés „Code-review” szakaszába (a 9. gazda része külön alpont).
4. Független ellenőr (`fuggetlen-ellenor`, base = a main beolvasztott feje, head = a PR feje), a jelentés „Független ellenőrzés — 1. ellenőrzés” szakaszába (`FUGGETLEN_HELYE`) szó szerint, külön commitban; „Zárás” (`ZARAS_HELYE`).
5. Merge nem a gazdáé.

## A (2) csomag
Nem indul külön körként (DT1053): a következő gazda a döntésfájl „a javítási módszer váltása a Z16 után” szakaszából indul (brief `/befogad`-dal, (A) forrásjegyzék, (B) hibafajta-kapuk). A 9. gazda mondatkezdő-számjegy kapuja (`lapgen.munkaszo.szamkezdet_talalatok`) már a kész lapot nézi (a `SABLON` tartományt); a (B) ezt terjeszti ki a többi hibafajtára és a Tartalomjegyzékre, Jelmagyarázatra, Kolofonra.

## Munkamód
- Szkriptek a scratchpadban (elvész): `gen.sh <fa> <ki> <ID…>` (soronként `general.py --cel lexikon2`), `ellenor.sh <ki>` (visszaesés-kapu + számlálók). Alaplapok (main 4e8cece0): `/tmp/claude-1001/-home-biblialex-Bible-Study/235a70b9-817b-495e-aed7-d87b1760a4de/scratchpad/alaplapok/lexikon` (ha elveszett: `git worktree add --detach <scratch>/alap 4e8cece0` + gen.sh).
- **Csapda:** a `konkordancia/Karoli_versmegfeleltetes.tsv` minden módosítása elavulttá teszi az `adat/bdb_vers_jelentes.tsv` fejléc-hashét (B19): `~/py311/bin/python eszkozok/olvaso_szerver/bdb_vers_jelentes.py --ts 2026-11-10` (csak a fejléc változik).
- **Csapda:** `pkill -f push_elott.py` a saját shelledet is megöli (a parancssor tartalmazza a mintát); pid szerint ölj.
- A `push_elott` a placeholdert a kiosztott számra írja (helyorzo_atiras): a futás után `git status`, és a változást commitold.

Mérőmintát nem nyitottam meg; a javító nem méri a saját munkáját.
