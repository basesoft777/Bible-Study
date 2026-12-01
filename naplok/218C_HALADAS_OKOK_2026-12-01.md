# A 218c (új lapgenerátor) lassú haladásának okai — felmérés, 2026-12-01

**Lelet: a 11-28-i ütemterv 4 lépéséből 1 kész (1. gyökér), 1 félig (3. gyökér: 3 PR-ból 2 bent), 2 nem indult; a nyitás 2 napot csúszott (11-26 és 11-29 között 0 commit a main-en). A 11-28-i keret-hétben a generátor-gazdák a keret 16,5%-át kapták, az integrátorok 35,6%-át, a BDB/Thayer-szál 24,7%-át; 11-30 óta a 76 merge-elt PR-ból 7 (9%) a 218c-é, és ebből 4 gyökérjavítás.**

A szerkesztő kérdése szó szerint: „nem túl jó haladás - vizsgáljuk meg az okokat”.

*Proveniencia:* `scope=origin/main 730ee21a, merge-elt PR-ok 2026-11-23 – 12-01 (146 db), gh run list a 218c tíz ágán, keret_meres.py a 2026-11-28-i hétre (56 session, 472,2 egység, kalibráció nélkül: csak arány), side-session-notes (UTEMTERV_…_2026-11-28, INDITAS_2026-11-28, 218c_GAZDA* 6 db, INTEGRATOR_ATADO_* 10 db), naplok/F241_* | forras=git log, gh pr list/view, gh run list, eszkozok/keret_meres.py (beolvas+osszesit, teljes session-lista), kézi olvasás | ts=2026-12-01`. A PR-idők UTC-ben. A PR-ok kategóriája cím és ág szerinti kézi szabály (szkript a felmérő scratchpadjében), ±2–3 PR hibával.

## 1. Hová ment az idő

**Napok (merge-elt PR / nem-merge commit a main-en):**

| nap | PR | commit | ebből 218c-PR | megjegyzés |
|---|---|---|---|---|
| 11-23 | 36 | 100 | 4 | 21 PR IRANY/szabály/integrátori |
| 11-24 | 32 | 126 | 7 | 14 kapu/mérce/BDB-adat PR |
| 11-25 | 2 | 3 | 0 | |
| 11-26 – 11-29 | 0 | 0 | 0 | **4 nap holtidő**; a 11-28-i nyitás „ELMARADT, a sessionök 11-25 óta állnak” (INTEGRATOR_ATADO_531c6212) |
| 11-30 | 61 | 201 | 8 | ebből 22 BDB/Thayer/kiadvány, 10 olvasó, 11 integrátori |
| 12-01 | 15 | 36 | 0 | a #820 nyitva, a PR3 erre vár |

**Kategóriák (146 PR, 11-23 – 12-01):** integrátori/IRANY/szabály 38 · BDB/Thayer/kiadvány/eladás 34 · kapu/mérce/BDB-adat 26 · olvasó 21 · **218c 19** (ebből generátorkód 12: F218 2, F241 A-szelet 2, F241.5b 4, gyökér 4; + #897 gyorsítótár; a többi IRANY-sor) · karcsúsítás 4 · JOHD 4. Commit szerint 466-ból 117 (25%) 218c-jelölésű (11-23–27: 72/228; 11-28 óta: 45/238).

**Keret a 11-28-i héten (keret_meres.py, arány):**

| sáv | egység | arány | session |
|---|---|---|---|
| integrátor | 168,0 | 35,6% | 11 (11-30-án 7) |
| BDB/Thayer/kiadvány | 116,7 | 24,7% | 14 |
| generátor-gazda (5 session) | 77,9 | 16,5% | 3201e9c8, 52ff6a9e, 6c1ed2f6, 74b0c42a, b079e0e6 |
| 218c-hez kötött mérce/hash/nyitó PR | 27,8 | 5,9% | nyitó PR-ok, hash-őr (3), tervlépés-kapu |
| egyéb kapu, karcsúsítás, olvasó, felmérés | 81,8 | 17,3% | |

**Gazda-vonal:** 5 gazda-session két nap alatt (11-30-án 4, mind kontextus-plafon miatt cserélve), 5 átadó jegyzet; a gazda 11-30-án 4 különböző integrátornak címzett (local_2802426e, local_e2c29571, local_ce865397, local_f8f7d3d3). A gyökérjavítás saját PR-jai (#899, #919, #922, #923) 11-30 09:54 és 15:13 között születtek és mentek be: **a tényleges gyökérmunka kb. egy munkanap**, a többi idő várakozás, előfeltétel és körítés.

**Merge, ütközés, kapu, CI:**
- Hash-mérce fenntartása más szálak adatváltozása miatt: **5 külön PR** (#891 a #821 után, #901 a #878 után, #914 a #904 után, #915, #932). A #899 CI-je a #904 (BDB L8) merge-e miatt lett piros; a #914 13:09-es merge-éig állt, 13:17-kor ment be.
- A #899 háromszor hozta be a main-t (#901; #904/#911/#912), egy commitot visszavont (D29).
- CI-bukások a 218c ágain: #820 19 (mind 11-23-án, 11:50–18:48, 18 egymás után), a többi kilenc ágon 1–1 (összesen 7 bukás, 39 siker).
- A gép sora: történeti napló nincs (a `~/.pardes/gepsor` csak a mai jegyeket tartja); jegyzetek: „a gép sora a szűk keresztmetszet (egy teljes kapu ~20+ perc, a 218c gyors kapuja is mögötte vár)” (INTEGRATOR_ATADO_18836de8), egy helyi teszt elmaradt egy 5 GB-os idegen futás miatt (218c_GAZDA_atado_2026-11-30). **Mennyisége nem igazolt.**

## 2. Az ütemterv lépései (UTEMTERV_generator_gyokerjavitas_2026-11-28)

| lépés | terv | tény | csúszás | ok (forrás) |
|---|---|---|---|---|
| 0a karcsúsítás | 11-28 első | #887 11-30 08:41 | +2 nap | a nyitás elmaradt, a sessionök 11-25 óta álltak; a 0a a gazda elé volt kötve (INDITAS_2026-11-28: „a karcsúsítás merge-e után”). Hogy 11-28 14:00 után miért nem indult: **nem igazolt** (11-28/29 hétvége) |
| 0 nyitó PR-ok | 11-28 | #891, #878, #876, #877 09:34–09:50; #880 11:12; #897 13:22 (11-30) | +2 nap | ugyanaz; a #876/#877 CI-je a #891-ig csak a hash-őrön bukott (218c_GAZDA_atado_2026-11-30) |
| 1. gyökér | 11-28 – 11-30 | #899 11-30 13:17 | 0 (a terv végéhez) | a döntési pont („ha nagyrészt eltűntek → tovább; ha nem → megállás, ok”) **nem állt meg**: az 1. gyökér 45 mérhető tételéből 15 szűnt meg (33%); helyette D31–D36 tételenkénti pótlás (20 (b)-tétel, 27 sablonsor + 6 kódmodul), utána 43/83 megszűnt (F241_gyoker1_meres, 218c_GAZDA_atado_este) |
| 3. gyökér | az 1. mérése után | PR1 #919, PR2 #922 11-30; +#923 (MOTIVUM_ID, terven kívül); PR3 nyitva | ≥1 nap, folyik | a PR3 a #820-ra vár (D44); a #820 11-23 óta nyitva, 11-24 08:00 és 12-01 06:54 között egyetlen CI-futás sincs rajta („nincs élő gazdája”, GAZDA4 átadó); 12-01-én az integrátor a #945–#947-et a #820 elé engedte („hiba”, INTEGRATOR_ATADO_535ed8af) → újabb main-behozás |
| 2. gyökér | az 1. mérése után | nem indult | ≥1 nap | a 3. gazda-átadónál **kiesett** a listából (a 2. utód átadójában még ott: „3. gyökér → 2. gyökér → ALVIL”; a GAZDA3 „Utána” és a D44 sorrend már nélküle); 12-01-én visszavéve (Z13) |
| 4. próbalap | ~12-05 (×1,7: ~12-08) | nem indult | — | előtte ma: #820 → PR3 → Z12 mérés → Z13 2. gyökér → záró lista (Z1–Z11, közte a D48 négy kapuja) → ANTROP-001; a záró lista 0 → 13 tételre nőtt (GAZDA5_zaro_lista) |

## 3. Okok hatás szerint

1. **Induló holtidő (2 nap a 4-ből).** 11-26 – 11-29: 0 commit; a nyitás 2 napot csúszott, ami a 12-08-as becslés tartalékát (×1,7 ≈ +3 nap) nagyrészt elvitte. A 11-25-i leállás oka a keret (az ütemterv: „a keret 11-28 14:00-kor nullázódik; addig semmi új”); a 11-28 délután – 11-29 kiesés oka **nem igazolt**.
2. **Párhuzamos szálak a „csak a generátor fut” szabály ellenére.** Az ütemterv: „Egyszerre csak a generátor fut; a többi szál … szünetel a mérésig”. Tény 11-30 óta: 76 PR-ból 7 a 218c-é, 30 BDB/Thayer/kiadvány; a keretből a gazdák 16,5%-a, az integrátoroké 35,6%; 4 futó munkasession a 2-es limit fölött (INTEGRATOR_ATADO_b3f0dfde). Közvetlen kára mérve: a BDB-adat PR-ok (#821, #878, #904) a mérce bemeneteit változtatták → 5 hash-PR, a #899 piros CI-je, két main-behozás.
3. **Integrátori teher és -csere.** 11 integrátor-session egy hét alatt, a keret 35,6%-a (több, mint az öt gazdáé együtt); a gazda minden cserénél új címzettnek ír, a döntések (D26–D51) integrátoronként jönnek. A kár órában **nem igazolt**, a keretarány mérve.
4. **Árva függőség: a #820.** Egy 8 napja nyitott, gazdátlan PR (B46, B19 adat-tétel) lett a PR3 előfeltétele; a gazdának kellett befejeznie (D44), és 12-01-én a sorrendet más PR-ok megelőzték.
5. **Tételenkénti javítás a gyökér helyett (1. gyökér).** A sablontábla-átírás az 1. gyökér tételeinek 33%-át szüntette meg; a döntési pont nem állította meg a menetet, a maradékot tételenként pótolták (D31–D36). Ez az ütemtervben nem szereplő munka; a mérés szerint hatásos volt (25 → 43), de a gyökér-elv („egy gyökér = egy javítás”) itt nem érvényesült.
6. **Kontextuscserék és tervpont-kiesés.** 5 gazda-session 2 nap alatt; egy átadónál kiesett a 2. gyökér (≥1 nap). A cserék saját költsége **nem igazolt** (gazdánként kb. 4–26 egység, az olvasási rész nem választható le).
7. **Kapu- és listabővülés.** A záró lista 0 → 13 tétel (Z1–Z13), a D48 négy új kapuja (11-30) a próbalap elé került; a MOTIVUM_ID (#923) terven kívül. A próbalapot késlelteti; hogy mennyivel, **nem igazolt**.
8. **A gép sora.** Jegyzetek szerint szűk keresztmetszet; napló nélkül **nem igazolt**.

## 4. Javaslatok (becslés ×1,7-tel, session-órában)

| ok | változtatás (gépi vagy egyszerűsítés) | becsült nyereség |
|---|---|---|
| 1 holtidő | a nyitó lépés ne legyen más lépéshez kötve (a 0a és a gazda párhuzamosan indulhatott volna); keret-nullázódáskor ütemezett indítás (scheduled task) a kész INDITAS-szövegből | 0 session-óra; 1–2 naptári nap |
| 2 párhuzam | CI-kapu: a mérce-bemenetet (hash-őr B-sor) változtató PR a saját hash-sorát ugyanabban a PR-ban frissíti, különben bukik (külön hash-PR nincs); amíg a 218c nyitott, nem-218c adat-PR a mérce bemenetét csak integrátori jelöléssel érintheti | 5 hash-PR × ~0,7 ó + #899 kiesés ~1 ó → kb. 4,5 ×1,7 ≈ **7–8 session-óra** |
| 3 integrátor | merge-kérések kötegelése (egy kör óránként, nem PR-onként); a gazda kérdései egy fájlban (döntésfájl), ne üzenetben címzetthez kötve; az integrátor nem indít 218c-n kívüli munkát a próbalapig | ma az integrátorok a gazdák keretének 2,2-szeresét fogyasztják; a nyereség órában **nem igazolt** |
| 4 árva PR | gépi jelzés (a meglévő `lepes-jelzes` mintájára): az ütemterv-lépés előfeltételéül megnevezett PR, amelyen >48 órája nincs commit, piros jelzés az integrátornak; merge-sorrend: függőként megjelölt PR előtt az azonos gyűjtőfájlt író kis PR nem megy be | kb. 2 ó ×1,7 ≈ **3–4 session-óra** |
| 5 gyökér-elv | a mérés döntési pontja gépi küszöb (pl. <50% megszűnt → megállás és integrátori ok-sor a döntésfájlban) | a tételenkénti kör elkerülhető része **nem igazolt** |
| 6 tervpont-kiesés | a tervlépés-kapu (külön session fut rajta): az átadó lépéslistája gépileg összevetve az ütemtervvel | ≥1 naptári nap; kb. 1 ó ×1,7 ≈ **2 session-óra** |
| 7 bővülés | a záró listára új tétel csak a próbalapot nem késleltető helyre (a D48 kapuk közül ami nem blokkoló, a próbalap utánra) — szerkesztői döntés | **nem igazolt** |
| 8 gép sora | a `gepsor.py` írjon várakozási naplót (kezdet, vége, várt perc), hogy a hatás mérhető legyen | mérhetővé teszi; nyereség **nem igazolt** |

A három legerősebb ok: (1) a 2 napos induló holtidő, (2) a párhuzamos szálak és a mérce-ütközések (5 hash-PR, a gazdák keretrésze 16,5%), (3) az integrátori teher (35,6%, 11 session egy hét alatt), amelyhez a gazdátlan #820 mint előfeltétel társul.
