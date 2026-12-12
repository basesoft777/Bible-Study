# A generátorjavítás integrátorának átadója — 2026-12-12 este (pillanatfelvétel)

**Érvényesség:** a 2026-12-12 ~19:30-i állapot. Induláskor élőben ellenőrizd (lent „Első lépések”); ez az átadó nem írja felül az azóta változott állapotot. A tartós szálállapot: `naplok/F241_IRANYITAS.md` (D20 és a hozzáadott „2026-12-12” szakasz). Előző integrátori session: `local_3067497c-3492-4566-a4d7-d23553ad0de3`, Opus 5.5, kb. 680 ezer token a végén.

## Cél és felhatalmazás

- A Biblialex lapgenerátora (F241); a mérce a **D20**: okonként gépi számláló a teljes adaton, egy ok kész, ha 0; javítás a gyökérokon, nem laponként; javítósor csak okhoz kötve (folt-kapu E49). Az `IRANY.md` szerint az ANTROP-001 próbalapig csak a generátor fut.
- **Szerep** (a szerkesztő, 2026-12-12): „Te csak a generátor javitás integrátora vagy”; utána „már a te feladatod” (a Thayer–BDB-szál is ide tartozik). Az integrátor nem hajt végre (kódot, adatot nem ír, nem commitol); kioszt, ellenőriz, felhatalmazott tartalmi kérdésben dönt („a jóváhagyottból jött hiba : te hagyod jóvá!”), a fenntartott döntést a szerkesztő elé viszi (határ DT938, kiadás C5, törlés, pénz).
- **Munkamód** (a szerkesztő, 2026-12-12): „Minden lehetséges feladat alágensben menjen”; „Minél több alágens, hogy ne a fő kontextus telítődjön”; „Minden feladatot osszál ki, legyen a teljes a lefedettség”; „alkalmazd a 2 gépes futást is”. Átadó csak a szerkesztő kérésére, 600 ezer tokennél figyelmeztetés (PR #1177).

## Futó munkaszálak (gazda, hely, állás)

| szál | session | ág / hely | állás |
|---|---|---|---|
| Generátor-PR | generátor-gazda `local_d53a0c87-f5ef-47aa-bb75-e98131c6a59c` | `claude/f241-d20-okszamlalo`; helyi `D:\Claude\Bible-Study\mm-okszamlalo`, fej `96351f0f3` (a távoli `f6731efc3`, a push előtti kapu javításai még nincsenek fenn) | Visszaállítások: `szotari_jel` ok vissza (`f10184eb2`), `b4486418f` (A) út (`7fd6c5502`); a K38-javítás `7246e08e3`; main behúzva. Teljes lapgen-tesztsor a VPS-en: 1034/0. **Akadály:** az ANTROP-001 határ-bekezdés visszaállítása megállítja a lapot (lent, nyitott 1). PR még nincs. |
| Thayer–BDB-adat | `local_280eb5df-ba35-4736-b27f-6769971c0560` | `claude/f241-d20-thayer-bdb-9b0c2c`, helyi fej `dfe3a2459`, **nincs pusholva** | K40/K41/K43/K44/K45 bent; THAYER-SZORA 0; K39 sigla-sorok írása; a `thayer_hu` bekötése a normalizálóra a csapat-ág commitja után; egy örökölt Thayer-tesztbukás vizsgálata (`teszt_bont.py` `Javitas.test_forras_javit_ellenoriz`). |
| VPS-csapat (5 tag) | Team-vezető `local_77bdca64-0232-4805-905c-924ac4f90e7b`, a `biblialex-vps`-en | `/home/biblialex/Bible-Study/.claude/worktrees/d20-team`, ág `claude/f241-d20-team`, fej `f0220e440`, **nincs pusholva**, kb. 30 commitolatlan fájl | Tagok: merok, forras, normalizalo, bdbzarojel(+K47, kartya276), secetabla, pontcim. Kész: SECE-tábla B82 (`3bad86ab4`), BDB-ZAROJEL 598 → 525 és K47 P3. Commitolatlanul: normalizáló (1402/17 220 szöveg, 0 eltérés), tm7 szófaj-fej (2744 új glossza, minta 37/40), `szotari_jel` 7 645 → 2, `pontcim` besorolás, SECE-ítéletsorok. A folt-kapu HIBA a félbeszakadt B81-beírás miatt (`adat/sece_homonim_alsor.tsv` 32–36). Handoff-mutató: `/home/biblialex/Bible-Study/.git/handoffs/claude__f241-d20-team.md`. |
| Lezárt, megálló | mérők-kapuk `local_aaa2f494-…`, forrás-maradék `local_802bd142-…` | ágaik pusholva (`66baab292`, `eef6a2bb5`), a csapat-ágba behúzva | a munkájuk a csapatnál folytatódik; archiválás a PR-ok után |
| Doku-PR-ok | – | #1177 (kontextusszabály), #1178 (Teams-tanulság), CI zöld | a szerkesztő merge-ére várnak |
| Jelző hook | alágens (megszakadt a keretnél) | `claude/alagens-modell-szabaly`, helyi `e3f24b7c5`, **nincs pusholva** | a CSAPDAK-bekezdés és a `eszkozok/alagens_modell_figyelo.py` + teszt; push, PR, bekötés hátra |

**PR-sorrend (közös táblák):** generátor-PR → Thayer–BDB → csapat-ág. Fájlhatárok: `eszkozok/lapgen/` a generátor-gazdáé (a PR-ig), utána a csapat lapgen-tagjaié; a Thayer/BDB javítótáblák (`szotar_hu_javitas.tsv`, `thayer_forras_javitas.tsv`, `bdb_*_javitas.tsv`) és a `folt_szamlalo.py` `thayer_hu` része a Thayer–BDB-sessioné; a `hibaokok.tsv`-be mindenki csak a saját okai sorát írja.

**Gépek:** helyi gépsor: a Thayer–BDB; VPS-gépsor: a csapat és a generátor-gazda nehéz futásai (lapgen-osztályúból gépenként egyszerre egy).

## A mai fő döntések (a részletek az ágak döntésfájljaiban)

- K38 (`F241k`, generátorág): új `s4.p2.helyein.cimke` sor; az „egyiket sem idézi” csak valódi üres esetben.
- Thayer: K40 jóváhagyva (a szerkesztő: „K40 jóváhagyva, mehet a javítás”); K46 „…” idézőjel, a DT537 felülírva (a szerkesztő: „Igen, „…” legyen”); K39 görögös szerzőnevek (Ailianosz, Sztrabón, Pindarosz), K41, K42, K43, K44 (kivétellista, a számláló külön sorban), K45 (a szerkesztő: „csináljuk”); a normalizáló öt döntése (F241ab–af), a (B) út (F241tm2: a kiválasztás a nyersből, a megjelenés normalizált).
- ALVIL-001: egy vers egy okban (a szerkesztő: „Igen, az ALVIL-javaslatot elfogadom”; F241fm).
- SECE: ítélettábla, a `nem_eldontheto` nem nulla, hanem név szerint nyitott (F241tm1); a B81-be csak a független ellenőrzésen átment sor; G1941–H7760H, G2374, G1386 nem kerül be; a „vagy”-sorok maradnak (F241tm4/tm5).
- K47: P3 (F241tm7); kiterjesztve a `kartya_lap.py` 276. sorára; a szófaj-fej kezelése párhuzamosan.
- `pontcim`: teljes besorolás most; a „kontextusfüggő” nyitott, nem nem-hiba.
- B55 (Károli-szótövező) újragenerálása mehet a lapra jutás mérése után; mért: HAMART 2 tartalmi változás, ISTENTISZT 0.
- B19/mérce: a teljes mérce frissítése okonkénti hash-sorokkal, a csapat-ág utolsó lépéseként, lapgen-regresszió után.
- Modell: minden alágens kifejezett `model`-lel (mért: 65 M Opus-token ment gépi munkára öröklés miatt; jelző hook készül).

## Nyitott kérdések és akadályok

1. **ANTROP-001 határ-bekezdés** (DT938, a szerkesztőé): a visszaállított régi szöveg szó szerint megismétli a kritériumot, ezért a lap megáll. A javasolt (b): a régi bekezdés marad, az ismétlő rész rövid utalás; a generátor-gazda írja meg a régi/új szöveget jóváhagyásra. Addig a generátor-PR nem nyitható.
2. **C5 a szerkesztőnek** (a kiadott TEREMT-, HAMART-, ISTENTISZT-lapok változásai): a K47 6 kiürülő glosszája (látható: HAMART H7843/11), a tm7 kb. 32 + 11 új glossza (felső becslés), a B55 két HAMART-változása, a normalizáló 51 glosszája (0 kiadott lapon). A végleges listát lapgen-regresszió adja (a csapat-ág végén).
3. **D20-lezárás:** elfogadható-e, hogy egy ok „kész”, ha a hiba 0, de név szerinti nyitott tétel marad (SECE 227 nem eldönthető; `pontcim` kontextusfüggő; BDB-kivételek)? A szerkesztőé, amikor előáll.
4. **Árva munkafák törlése** (a szerkesztő szava kell): `thayer-a10` (adag710), `competent-murdock`, `f275-sablon-osztalykapu`; a `betu-szin-valaszto` megtartandó (a távoli ág meglétét ellenőrizni).
5. **TEREMT-002** a B76-on áll (kézi olvasói mondat kell, F283): próza, a lap befagyasztott.
6. **Mélyebb lelet:** a generátor a SECE-alakokat NFC nélkül hasonlítja (3 084/14 074 nem NFC); most a szabály a nyers egyezés, a normalizálás a következő kör kérdése (kiadott lapot érinthet).
7. **Gerinc-teszt:** a `teszt_szotari_gerinc` 13 bukással fut a csapat-ágon; a vezető a commit előtt vizsgálja.

## Kipróbált és elvetett utak (újrapróbálni kockázatos vagy fölösleges)

- **Agent Teams a desktop appból:** nem kapcsol be. A desktop (helyben és SSH-n) `--input-format stream-json` módban indítja a Claude Code-ot; a dokumentáció: „Agent teams … are available in the CLI, not in Desktop.” A névvel indított tagok közönséges, üzenni tudó alágensek. Terminálos CLI-ben a csapat létrejön, de in-process; a desktopos integrátor nem tud vele üzenni. (PR #1178.)
- **Csak a kimeneti kapu visszavonása** a `b4486418f`-nél: a generátor maga is az új szabályt használja, a lapgen elszáll; ezért az (A) út (mindkét oldal vissza).
- **„Bájtra azonos glossza” a normalizálónál:** 51 helyen ütközik; helyette a (B) út.
- **Szabállyal javítani a SECE-betűcseréket:** az S2-rétegben 47% a pontosság, a szabály felülírná a valódi lexikai eltéréseket; tételenként, Macula-bizonyítékkal.
- **Modell nélkül indított alágensek:** a hívó Opusát öröklik (mért kár fent).

## Az utód első lépései

1. Élő ellenőrzés alágensben: `git fetch origin`; a fő munkafa állása; nyitott PR-ok és CI (#1177, #1178, a generátor-PR, ha közben megnyílt); a három D20-ág és a VPS `claude/f241-d20-team` feje (`ssh biblialex-vps`), pusholva van-e.
2. `mcp__ccd_session_mgmt__list_sessions {"linked": true}` helyett az új integrátor a fenti session-azonosítókat használja; a sessionök az előző integrátorhoz vannak kötve, a jelentéseik oda mennek, ezért mindegyiknek egy üzenetben meg kell adni az új integrátor azonosítóját.
3. Az ANTROP határ-javaslat (nyitott 1) a szerkesztő elé; utána a generátor-PR (push, PR, független ellenőr, a merge a szerkesztőé).
4. A `claude/alagens-modell-szabaly` ág pusholása és PR-ja (egy alágens); a hook bekötése a szerkesztő szavára.
5. A csapat-ág zárása: a félbeszakadt B81-beírás okkötése (folt-kapu), a tagok commitjai, lapgen-regresszió, C5-lista, záró mérés a `C:\Users\bases\AppData\Local\Temp\claude\s\172081549283\scratchpad\team_meres\meres.py` / `modellek.py` szkripttel az alapvonalhoz (`alapvonal.tsv`, `modellek.tsv`) képest.
6. A VPS-csapat felszámolása (lent).

## A VPS-csapat felszámolása (a szerkesztő kérése, 2026-12-12: „Majd a vps teams felszámolásáról ne feletkezzünk el”)

A csapat-ág PR-jának merge-e és a záró mérés után, ebben a sorrendben:
1. A Team-vezető session (`local_77bdca64-0232-4805-905c-924ac4f90e7b`) archiválása, előtte ellenőrizni, hogy minden tag leállt, és nincs commitolatlan munka.
2. VPS-munkafák eltávolítása (tiszta és beolvasztott állapot ellenőrzése után): `/home/biblialex/Bible-Study/.claude/worktrees/d20-team` és `.../d20-team-proba`. Mindkettőben van egy `.claude/settings.local.json` a `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1` beállítással; a munkafával együtt megszűnik.
3. A terminálos próba maradványai a VPS-en: a `tmux` `d20team` session (ha még fut: `tmux kill-session -t d20team`), és a `~/.claude/teams/session-d8572e3d/` vezetői bejegyzés.
4. A handoff-jegyzet: `/home/biblialex/Bible-Study/.git/handoffs/claude__f241-d20-team.md`. Az ág törlése után a `handoff prune` takarítja, vagy kézzel törlendő.
5. A generátor-gazda VPS-es tesztfuttató munkafája (ha külön worktree-ben futott), a gépsor maradék jegyei (`python eszkozok/gepsor.py leszed`).
6. A helyi gépen: a lezárt sessionök (mérők-kapuk, forrás-maradék, generátor-gazda, Thayer–BDB) archiválása a PR-jaik merge-e után, a rögzítettek kivételével; a pusholt munkaágak (`claude/f241-d20-merok-kapuk-7299b2`, `claude/f241-d20-forras-maradek-b0e515`) törlése csak a szerkesztő szavára.

## Gép és egyéb

- A marveen (Ubuntu WSL) leállítva, a systemd-felhasználói egységei letiltva (vissza: `systemctl --user enable …`).
- A fő munkafa (`main`, 2 committal az `origin/main` mögött) helyi fájljai: `eszkozok/thayer_jelolt/teszt_bont.py` (a tesztje mentve a forrás-maradék ágon, `7f4f8a8fb`; a helyi példány sorsa a szerkesztőé), három nem követett jegyzet, köztük ez az átadó.
- 14 tiszta, beolvasztott worktree eltávolítva, 2 session archiválva (a rögzítettek maradtak).

## Kiegészítés az átadás pillanatában

- **`pontcim`:** 837 jelölt = 271 hiba + 349 alak-szerkezeti + 210 kontextusfüggő (nyitott) + 7 nem eldönthető. Döntés (integrátor): a 271 hiba javítása most indul a VPS-csapatnál, csoportonként (C 112, majd D–H 137 egymás után, mert ugyanaz a fájl; az A 15 + I 6 a generátor-PR után; a B 1 (`forditasok.tsv` H9004) B78-sorként a Thayer–BDB-sessionnél). Mérce: a csoport hibái 0, a meglévő helyes glossza nem változik, a minta legalább 23/40 tiszta, C5-lista lapgenből.
- **ALVIL-001:** a B06 adatként javítva (`adat/jeloltek.tsv` 731: 18 → 15, 732: 68 → 67). Új megállás: az elutasítási ok („szótári összevető hely, a szó nem áll benne”) olvasói cellája hiányzik. **A szerkesztő elé vitt kérdés (D7, új lapmondat):** (a) „a szótár a szócikkében idézi a verset, de a szó nem áll benne” (ajánlott, okszintű) vagy (b) „…a seól, illetve a hádész szócikkében…”. Válasz még nincs.
- **Gerinc-teszt:** az `eszkozok/teszt_szotari_gerinc.py` 13 bukása örökölt (a main-en is); a team-ágon igazítva az adathoz, számolt várt értékkel és CI-bekötéssel (döntés, végrehajtás folyamatban).
- **Thayer–BDB:** a K39 11 szerzőneve bent (`40320dd2e`). Az `ellenoriz.py` 44. kapuja (Macula LXX-párok) egy sértést jelez, vizsgálatlan. Nyitott: a K45 két feliratának jóváhagyása, a közös `pardes.db` újraépítése.
- **Keretfogyasztás** (mért, a délutáni állapotig): Opus 237 M, Sonnet 102 M gyorsítótár-olvasás; az integrátor fő-sessionje kb. 110 M. A legnagyobb tétel a hosszú integrátori kontextus fordulónkénti újraolvasása; ezért történik az átadás. A sessionöktől csak eredményjelentést kérünk, köztes „várok” üzenetet nem.
- **Folyamatban lévő integrátori alágensek** (az előd sessionjében, eredményük az átadás után nem érkezik meg az utódhoz): a `claude/alagens-modell-szabaly` push és PR (helyi `e3f24b7c5`), és a `claude/f241-iranyitas-2026-12-12` doku-PR (ez az átadó és a D21). Az utód ellenőrizze, megnyíltak-e a PR-ok; ha nem, egy alágenssel fejezze be.
