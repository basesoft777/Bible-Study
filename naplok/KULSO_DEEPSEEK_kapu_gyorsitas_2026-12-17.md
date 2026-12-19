# KÜLSŐ VÉLEMÉNY (DeepSeek, programozás, csapat) — a push előtti kapu gyorsítása

**KÜLSŐ VÉLEMÉNY (DeepSeek, programozás, csapat) | modellek=gyujto:deepseek/deepseek-v4.1-flash(low), kivalaszto/sorfejleszto/ellenor:deepseek/deepseek-v4-pro-0813(high) | commit=2ce83781c | ts=2026-12-19T15:15+01:00**

*Összesítő a `KULSO_DEEPSEEK_kapu_gyorsitas_kerdes_2026-12-17.md` kérdésfájlhoz. A kód nem ebben a fájlban, hanem a kísérő diffben: `naplok/KULSO_DEEPSEEK_kapu_gyorsitas_2026-12-17.diff` (4 fájl: a t4 `push_elott.py`/`teszt_push_elott.py`, és a t2 `gepsor.py`/`teszt_gepsor.py`).*

## 1. Fejléc

A fejléc fent, a tényleges modellekkel. A tagok tényleges modellje a `team.json`-ból (a `reasoningEffort` ott rögzített értékével), nem a kérdésfájl tervéből: a `gyujto` végül `deepseek/deepseek-v4.1-flash` (low), a másik három `deepseek/deepseek-v4-pro-0813` (high). A `commit` a közös HEAD: `2ce83781c` (a repó és a t4-másolat egyaránt onnan indult).

---

## 2. A szivárgások okai darabszámmal (1. lépés, t3)

A 61 teljes kapu futás (`push_elott.py teljes kapu` `vege` sorai, `~/.pardes/gepsor_naplo.tsv`). A t1 küszöbe („a futások több mint fele nem deríthető → állj meg") **nem lépett be**: 8/61 ≈ 13% nem deríthető.

- **Szerkezeti főok — a TELJES kapu sosem szűkít.** `kapu()`-ban `futo = set(LEPES_AZON)` mindig (`eszkozok/push_elott.py:1186`); a `zold` gyorsítótár és a `lepesek_futtatasa` csak `--reszleges`-nél fut (`:1193-1194`). A zöld kulcs fej-SHA-re kötött, de a teljes út meg sem nézi.
- **1. Üres diff, mégis teljes kapu — 16 futás, ≈239 perc** (14 307 mp). `fej == alap` (merge-bázis), 0 kihagyható lépés kellene, a kapu mégis mindent futtat (csak E2–E39 marad ki).
- **2. A „kód és CI" minta túl tág — 27 futás, ≈562 perc** (33 724 mp). `RESZLEGES_LEKEPEZES` `('kód és CI', r'^(?:eszkozok|\.github)/', _MIND)` (`push_elott.py:213`) minden `eszkozok/` és `.github/` fájlt minden lépés érintőjévé tesz, holott a legtöbb kapu csak a saját szkriptjét olvassa.
- **3. Ismeretlen útvonal → kényszer-teljes — 5 futás, ≈152 perc.** A napló-minta csak `.md`-t ismer, a `naplok/` alatti `.py`/`.tsv` → `None` → teljes.
- **4. Adatréteg — 5 futás, ≈69 perc.** Célzott futás elég lett volna.
- **5. Nem deríthető — 8 futás, ≈249 perc** (törölt munkafa, se reflog, se egyértelmű ág; #19 wt-f241-d6, #20–22 wt-f272-kapu, #47 scratchpad/wt-gyoker, #48 bold-saha-caa85a, #56–57 team-merge-rb). Korlát, nem lelet.

## 3. A javítások, és ami kimaradt — indokkal (2. lépés, t2+t4)

**t4 — a `push_elott.py` (`eszkozok/push_elott.py`, `eszkozok/teszt_push_elott.py`):**

- **F290** (a 2. okra): a „kód és CI" minta szétbontva. A `.github/` továbbra is mindent érint (a kapu által egyeztetett lépéslistát írja át); az `eszkozok/*.py` kódot a `kod_lepesei` import-bizonyítás térképezi — a lépés akkor érintett, ha a változott fájl a saját szkriptje/tesztje, vagy arra tranzitívan hivatkozó kód (842 fájl, ~4,4 mp, gyorstárral).
- **F291** (a főokra + a 4. okra): a teljes mód is `teljes_lepesek()`-kel (`push_elott.py:972`) szűkít, ugyanazzal a bizonyított leképezéssel, mint a részleges mód — a lépés fut, ha a zöld jegyzése óta (jegyzés nélkül az ág alapja óta) érintő fájl változott. `ZOLD_VERZIO` 3→4.
- **Konzervatív irány minden ágon** (a biztonságot ezek tartják): nem statikusan bontható forrás (`exec`/`eval`), relatív import, ismeretlen/új fájl, gráfépítési hiba, az A/M-től eltérő állapot, olvashatatlan diff/jegyzés → **minden lépés**. A CI-egyezés, az E2–E39, és a saját feltételű lépések (lapgen-tesztsor, olvasó, helyszám-kapu) **kívül maradnak** ezen a szűkítésen.

**t2 — a `gepsor.py` (`eszkozok/gepsor.py`, `eszkozok/teszt_gepsor.py`):**

- **`--rovid`** rövid sáv a gép sorában: `Sor(..., rovid=True)`, `.rovid` utótag, `PARDES_SOR_ROVID_HELYEK` / `gepsor.json` `{"rovid_helyek": N}` (alap 0 = a sáv zárva, a régi viselkedés). A rövid jegy csak a rövid jegyekre vár (FIFO a `rovid_helyek`-ig), a hosszú/kizárólagos futás mellett is elindulhat, **soha nem indít második kizárólagos futást**, és a rendes/kizárólagos sorrendjét nem akadályozza (a `.rovid` kiterjesztést a rendes nézés nem látja). A meglévő `helyek`/`hatul` logikára épül.

**Ami kimaradt, indokkal:**

- **A 3. ok (napló `.py`/`.tsv` ismeretlen-teljes útvonala)** nem kapott külön szűkítést — a F291 teljes-mód szűkítése részben lefedi, a maradék biztonságos irányba esik (ismeretlen → minden fut). Szándékosan maradt, a konzervatív irány megőrzése végett.
- **A t6 nedves end-to-end falidője** a sandbox `tempfile.mkdtemp`-írás-tiltása miatt (a kapu a `push_elott.py:1425-1427` `open(tmp/…)` során `PermissionError`-ral áll meg) és a `git fetch` utáni szandbox-kódolási hibán nem volt mérhető; ezért a t6 falidője a t5 lépésenkénti mediánjaira horgonyzott, a ténylegesen mért mennyiség a kiválasztás valós futási ideje. A gép során átfutása (gepsor.py) viszont valódi lefutás (belep/indul/vege).

## 4. A mérés (3. lépés, t5+t6)

**Száraz mérés (t5) — a becsült megtakarítás a 30 napra:**

- A szcenárió (zöld jegyzés nélkül, az ág merge-base-étől; 53/61 futás számolható): **14 474 mp = 241,2 perc = a naplózott 1 270,0 perc 19,0%-a** (medián lépésidővel) / **269,2 perc, 21,2%** (átlaggal). Futásonként átlag 4,6 perc; a 61 futásra kiterjesztve ~277,6 perc.
- B szcenárió (zöld jegyzés az ág előző futásának fejével): **15 898 mp = 265,0 perc = 20,9%**; ~305,0 perc a 61 futásra.
- A régi leképezés 13 054 mp = 217,6 percet adna; az új 17 futásban szűkít tovább (+1 420 mp = +23,7 perc): 14× az `E1, teszt-kinyer, sablon-osztálykapu` hármas marad ki, 3× a `sablon-osztálykapu`.
- Lépésenkénti kihagyás (53 futás): E1 29, E38-E39 16, teszt-szabály 21, teszt-kapuk 16, teszt-kinyer 29, E18 21, sablon-osztálykapu 38; 16 futásnál mind a 7 kimarad (üres diff). A 7 kihagyható lépés naplózott ideje együtt 724 mp (medián) / 819 mp (átlag).

**Valódi mérés (t6) — 3 diff × régi (origin/main) és új (t4) kód:**

| diff | régi lépés | új lépés | régi idő | új idő | megtakarítás | kiválasztás ideje (új) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `.github/workflows/ellenorzes.yml` (biztonsági irány) | 7 | 7 | 724 mp | 724 mp | 0 (0%) | 0,055 mp |
| `eszkozok/kontextus_figyelo.py` (F290 kód) | 7 | 4 | 724 mp | 624 mp | 100 mp (−14%) | 4,4 mp |
| `adat/hibaokok.tsv` (F291 adat) | 7 | 4 | 724 mp | 430 mp | 294 mp (−41%) | 0,055 mp |

Az új kód lefutott/kihagyott lépései: **ci** fut {E1, E38-E39, teszt-szabály, teszt-kapuk, teszt-kinyer, E18, sablon-osztálykapu}, kihagyva [] · **kód** fut {E38-E39, teszt-szabály, teszt-kapuk, E18}, kihagyva {E1, sablon-osztálykapu, teszt-kinyer} · **adat** fut {E1, E38-E39, teszt-kapuk, teszt-kinyer}, kihagyva {E18, sablon-osztálykapu, teszt-szabály}. A régi kód mindhármon `futo = set(LEPES_AZON)`, tehát mind a 7 lépés (724 mp).

## 5. Az ellenőr ítélete (4. lépés, t7)

**PASS (`verdict=pass`), leletek nélkül.** A három kritérium teljesült:

1. *A biztonság nem csökkent* — a diff a `.github/workflows/ellenorzes.yml`-t **nem érinti** (0 sor), a CI változatlanul teljes futás; minden kihagyott lépésre bizonyító teszt van (10a1: 8 állítás az F290-re, 10c2: 7 állítás az F291-re); az ismeretlen/új fájl, `exec`/`eval`, gráfhiba, olvashatatlan diff → minden lépés; `ZOLD_VERZIO` 3→4, így a régi jegyzés érvénytelenné válik; a zöld jegyzés csak tiszta fán, zöld teljes futás után keletkezik, a bukott lépésé törlődik.
2. *A megtakarítás a mérésből jön* — a t5 száraz mérés a `teljes_lepesek()` újraszámolása, a t6 valódi mérés 3 különböző kiválasztási kimenetű diffen, régi vs új kódon (0% / −14% / −41%).
3. *A tesztek zöldek* — `teszt_push_elott.py` „Minden teszt zöld." exit 0; `teszt_gepsor.py` 88/88 OK (a kapitány nyílt temp-mappával futtatta, mert a tag-sandbox a rendszer-TEMP-be nem enged írni).

## 6. A csapatfutás adatai (tagonként és feladatonként)

*A tokent és a költséget a `team.json` nem tárolja; a `naplok/KULSO_DEEPSEEK_kapu_gyorsitas_token_meres_sablon_2026-12-18.tsv` sablonjának tokenoszlopai üresek, a modelloszlopa pedig téves (t2-t `qwen4-max`-ra, t7-t `glm-5.4`-re írja, a tényleges `deepseek-v4-pro-0813` helyett; a `durable_id` oszlop is elcsúszott) — ezért az nem használható.* Ez a rovat tehát csak a modellt, a gondolkodási szintet és a csapat időbélyegzőit tudja tényként adni; a token–költség **nem elérhető, nem becsültem**.

| feladat | tag | tényleges modell | effort | `updatedAt` (completed) | a jóváhagyástól (approx.) |
| --- | --- | --- | --- | --- | ---: |
| t1 gyűjtés | gyujto | deepseek-v4.1-flash | low | 09:39:35 | 9,3 min |
| t2 rövid sáv (gepsor) | sorfejleszto → **captain** | deepseek-v4-pro-0813 | high | 10:25:56 | 55,6 min |
| t3 okok | kivalaszto | deepseek-v4-pro-0813 | high | 09:47:28 | 17,2 min |
| t4 javítás (push_elott) | kivalaszto | deepseek-v4-pro-0813 | high | 11:17:12 | 106,9 min |
| t5 száraz mérés | gyujto | deepseek-v4.1-flash | low | 11:27:26 | 117,1 min |
| t6 valódi mérés | kivalaszto | deepseek-v4-pro-0813 | high | 12:48:32 | 198,2 min |
| t7 ellenőrzés (review) | ellenor | deepseek-v4-pro-0813 | high | 12:58:20 | 208,0 min |

- **t2** három kísérlet volt: az `sorfejleszto` első futtatását a sandbox `tempfile`-írás-tiltása akasztotta, a másodikat egy 402-es `in_flight_budget_exhausted` (OpenRouter repülő-keret) állította le, végül a **kapitány vitte saját kézbe** (`assignee: captain`, attempt 3) és a repó working tree-jében hagyta a diffet. Ez a 55,6 perces sáv ezért a teljes t2-történetet foglalja magában, nem egyetlen tiszta futást.
- A pontos **indulás → completed** időket a `team.json` nem rögzíti (csak `createdAt` és `updatedAt`); a fenti „a jóváhagyástól" oszlop a jóváhagyás → `completed` falidő, nem a feladat saját futásideje.
- Tokenhasználat és költség: **nem elérhető** (l. fenti megjegyzés), nem becsültem.

## 7. A csapat teljes futásideje, párhuzamosság, várakozás

- **Teljes falidő** (jóváhagyás → t7 `completed`): **208,0 perc ≈ 3,5 óra**.
- **Tervezett párhuzamosság** (a gráfból és az időbélyegekből, a pontos átfedési percek a `team.json`-ból nem számolhatók): t1 és t2 indulásra együtt futott; t2 (gép sora) a t3–t4-gyel végig párhuzamos; t5 és t6 a t4 után párhuzamos. A t6 valódi mérése sorban ment a gép során (egyszerre egy nehéz futás, szándékos).
- **Várakozás a függőségre:** a t3 (függése t1) a 09:39-es t1-zárás után futott; a t4 (függése t3) a 09:47-es t3-zárás után; a t6 (függései t2+t4+t5) csak 11:27 (t5) után indulhatott; a t7 (függései t5+t6) a 12:48-as t6-zárás után. A sorba állási percek pontos összege a hiányzó indulás-időbélyegek miatt nem adható, de a t6→t7 lánc a soros szakasz.

## 8. A team.json adattartalma

A csapatállapot **nem tárol** tokent és költséget — csak tagonként a modellt és a gondolkodási szintet (l. 6. rovat). A feladatok ideje a `team.json` `createdAt`/`updatedAt` időbélyegeiből jön. A tokenszám a tagok subsessionjeinek fordulónkénti kijelzőjéről lett volna gyűjthető, de az a kijelző a futtatás során nem lett kimentve, és a fent jelzett sablonfájl sem használható; ezért ezeket az adatokat **nem becsültem**, hanem hiányzóként jelöltem (a kérdésfájl 8. pontjának „ahol egy adat nem elérhető, azt írd, ne becsüld" szabálya szerint).

## 9. Ami a szerkesztő döntése

A teljes kapu PR-onként egyszer **a szabály szerint kötelező** (`.claude/commands/kovetkezo.md` „PUSH ELŐTT"; `MUNKAMENET.md` „Menet-ellenőrzés" 5.). Ezt a szabályt ez a munka **nem változtatja** — a gyorsítás a teljes kapu **belsejéből** jön (a F291 révén a teljes mód is csak a ténylegesen érintett lépéseket futtatja), nem a kötelezőség megszüntetéséből. **Nincs olyan pont, ahol a szabály változtatására lenne szükség**; ha a szerkesztő mégis tovább akarna gyorsítani (pl. a teljes kapu egyes lépéseinek ritkítása), az külön döntés, itt javaslatot nem teszek rá, mert a mérés a meglévő kereten belül is eléri a fenti 19–21%-ot.

---

### Melléklet: ennek az összesítőnek az előállítása (a hiány pótlása)

A kérdésfájl végső kimenete (a `…_2026-12-17.diff` és ez az összesítő) a csapatfutás záró lépéseként nem készült el: a `team.json` `phase` mezője `"running"` maradt, mielőtt a csapat archiválva lett. A kód és a mérések azonban maradéktalanul megvannak, ezért ez az összesítő **utólag, az archívumból** készült, az alábbi forrásokból: `.agent-teams/archive/kapu-gyorsitas/team.json` (t1–t7 outputjai, modellek, időbélyegek, t7 ítélete), a t2-diff a repó working tree-jéből (`eszkozok/gepsor.py`, `eszkozok/teszt_gepsor.py`), a t4-diff a másolatból (`C:\Users\bases\AppData\Local\Temp\dsh-ZWb4wp\kapu_t4_masolat\eszkozok\push_elott.py` + `teszt_push_elott.py`), a t5 naplói (`naplok/KULSO_DEEPSEEK_kapu_gyorsitas_5_szaraz_meres_2026-12-17.tsv` + `.md`) és a t6 `meres_eredmeny.tsv`-je. Újrafuttatás nem történt. A kísérő diff `git apply --numstat`-tal érvényesítve: 4 fájl, 198/51/58/107 beszúrt − 5/1/10/1 törölt sor.