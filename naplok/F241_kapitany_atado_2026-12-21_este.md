# F241 — kapitányi átadó (2026-12-21 este)

*Szerep: orkesztrátor, a terv kapitánya (D41); kért modell `claude-opus-5-5`, effort medium (D42). A szerkesztő, 2026-12-21: „Minden dokumentációt csinálj meg. Add át a kapitány szerepet . Az új Kapitány indítja a Taskot.” Az előd: a 2026-12-21 15:30-kor indult kapitány, kb. 300 ezer tokennél.*

## A lényeg egy bekezdésben

A KI15 lezárult. A szerkesztő döntése (D53): a KI16 mérhető taskokra bomlik, a mérőt nem a javító írja, a PR csak gépi kapuval olvad be, a KI18 a végén fut egyszer. A teljes terv: `naplok/F241_KI16_TERV_2026-12-21.md`. **Az új kapitány dolga a taskok indítása.** Ehhez három PR-nak kell a main-en lennie (lent, 1–3.), utána két gazda indul párhuzamosan (4.).

## Teendők sorrendben

1. **#1347** (ez a PR, csak dokumentum és tervtábla): D53, a terv, a KI15 besorolása, a mérő vizsgalistája (`naplok/KI16_meres/ki15_leletek.tsv`, 34 sor), a tervtábla (KI15, KU11 kész; KI16, KI18, KI19 a D53 szerint), ez az átadó. Zöld CI után `python eszkozok/merge_kesz.py 1347`.
2. **A task-tábla két új oszlopa** (`modell_effort`, `indok`; a szerkesztő: „igen / ezzel teljes a terv”): ág `claude/f241-taskok-modell`, worktree `D:\Claude\Bible-Study\f241-taskok-modell`. **PR #1348** (`kodolo-sonnet` alágens írta, nem merge-elt): `teszt_terv_taskok.py` 20 OK, `teszt_terv_futtat.py` 55 OK. Az alágens eltérései: a `-` modell_effort csak `kulso:<név>` gazdánál; a mérce-tesztfájlt a brief szerint bővítette (a fejléce szerint a megvalósítás nem módosíthatná: az ellenőr nézze meg); a változott fájlokra az E36 egy HIBÁT ad az `adat/SEMA.md:1696`-on (a 2.34 szakaszszám kétszer áll), ez a main-en már megvolt — ha a CI ezen bukik, a javítása a PR-ba kerül. Az ellenőr Opus (`fuggetlen-ellenor`; a MiniMax kerete elfogyott, D44), egy kör, utána merge.
3. **A 10 task-sor:** kész piszkozat a közös mappában: `KI16_task_sorok_piszkozat.tsv` (`side-session-notes\local_c39d3b73-790b-49ca-84e3-dbd1bb2b3e50\`), az új fejléccel és a `modell_effort`/`indok` értékekkel a terv 6. pontja szerint. Egy kis PR-ral az `adat/terv_taskok.tsv`-be; az E45 zöld legyen. Utána: `python eszkozok/terv_futtat.py szabad 241` a KI16.1–KI16.4-et szabadnak mutatja.
4. **Két gazda, párhuzamosan** (`gazda-indit` váz; a brief a közös mappába, a promptba csak az útja):
   - **Mérő-gazda** (KI16.1–KI16.5): cím „Mérő (241 KI16) · indult …”, **Sonnet 5.5, effort high**. A KI16.1–KI16.3 számlálókat Sonnet-alágensekkel párhuzamosan írja, a KI16.4 gépi kaput Opus-alágensre (`vegrehajto-opus`, high) adja; a számláló-pontosságot a `szamlalo-ellenor` méri. A javításhoz nem nyúl.
   - **Javító gazda** (KI16.6–KI16.9): a KI16-gazda (`local_64abcd5a-e51d-419e-b959-9f143165470c`, a plafonnál) utódja, átadója a main-en: `naplok/F241_KI16_gazda_atado_2026-12-21.md`. Cím „Gazda (241 KI16) · indult … (64abcd5a után)”, **Opus 5.5, effort high**. Az indulástól három ágon, draft PR-ként előkészít (generátor, adat; a prózát maga, alágens nélkül, a két motívumfájl teljes olvasásával). Beolvasztás csak a KI16.5 után, sorban (16.6 → 16.7 → 16.8), mindegyik zöld E56-tal és `kesz` KÉSZ-sorral. <!-- atado-tortenet -->
   - A taskok `kesz`-jelölése a kapitányé (`python eszkozok/terv_futtat.py kesz 241 <task>`).

## A szerkesztő döntései ma (szó szerint a D53-ban)

- A négy pont (mérő előbb, gépi kapu, egy kéz, generálás a végén), „Nem improvizálunk”, „kérem a párhuzamositást”, „igen / ezzel teljes a terv”.
- Többi lap: TEREMT-001, ANTROP-001; a kapu a KI21-ig bukik.
- ÚSZ-ONOMA: most szűkítés (D7-minta a szerkesztő elé), a kulcsszó-bővítés KU6.
- Próza: a javító gazda, teljes olvasással (a szerkesztő kérdezte, szükséges-e; a válasz: a CLAUDE.md szabálya, kb. 20 ezer token; nem oldotta fel).
- „113 eset” (`kizart.py:233`): KU6.
- Cím: „Biblia-Lexikon”, angolul „Bible Lexicon”, domain https://biblialex.org; a lap mai „Logosz-lexikon” / logoszlexikon.hu sora hamis → 14. ok (NEV-DOMAIN, KI16.6).
- A KI16- és a MiniMax-gazda cseréje: „azokat ne téves inditás volt” (akkor nem indult utód). A javító gazda indítását most a D53 és a „Az új Kapitány indítja a Taskot” adja.

## Állapot és tudnivalók

- **Ma bent:** #1343, #1346 (a két gazda-átadó), #1319 (KU11 task-tábla, E45T).
- **A MiniMax:** a KI15-olvasó kerete elfogyott (a HAMART kb. 68%-áig, az ISTENTISZT kb. 64%-áig jutott); a SECE 56 javítósora és a B0-9 futtatási módja (`/goal` vagy `mcode exec`) a szerkesztőnél nyitott. A MiniMax-gazda (`local_c8e330bb-59af-4136-b40f-add1eb9cba64`) a plafonnál, utód nélkül, vár.
- **A tervező szerepe:** a Plan alágens (a szerkesztő: „Tervet a tervező készit xhigh on”). A VPS-en futó „tervező-gazda” session nem fogad üzenetet.
- **A szerkesztő kérése a tervhez:** „egy ilyen terv akkor van kész ha ilyen részletességgel elém hozod. plusz kellenek a modelek és effor szintek és ezek indokolása”.
- **Csapdák:**
  - Más session ágára a push-kapu nem enged; ilyenkor saját ágra cherry-pick, a régi PR lezárva (így lett a #1346).
  - Az ellenőrzőt érintő PR címéből az `[ELLENŐRZŐ]` előtag nem vehető le (E2-kapu).
  - A draft PR frissített ágán a fő CI kimarad, a draft levétele után kézzel kell újrafuttatni (`gh run rerun`).
  - A session munkakönyvtára a közös jegyzetmappára válthat; ilyenkor a kontextusfigyelő hook nem találja a szkriptjét. Abszolút utakat használj.
- **Takarítás:** a `D:\Claude\Bible-Study\ki15-olvasas` worktree a KI15 lezárultával törölhető (a szerkesztő szavával, a `takaritas` menetben).

## K56-mérés (az előd beérkezésekor)

Első érdemi lépés (PR az átadóra, #1343) kb. 50 ezer tokennél (becslés); 0 kérdés az elődhöz; pótolt tény: a MiniMax-gazda 2. utódjáról az átadó két helye ellentmondott (a frissítés volt az érvényes).
