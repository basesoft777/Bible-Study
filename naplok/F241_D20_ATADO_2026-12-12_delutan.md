# F241/D20 átadó — 2026-12-12 délután (Opus 5.5 orkesztrátor után)

Előző átadó: `naplok/F241_D20_CLAUDE_ATADO_2026-12-12.md` (Codex). Ez azt folytatja; ami ott áll és itt nem változott, érvényes. <!-- atado-tortenet -->

## Állapot

- Munkafa: `D:\Claude\Bible-Study\mm-okszamlalo`, ág `claude/f241-d20-okszamlalo`, HEAD `454d01797` (ezzel az átadóval eggyel több), munkafa tiszta. **Nincs push, nincs PR.** Az ág 5 committal le van maradva az `origin/main`-től (F296 doku-merge-ek; ütközés nem várható), merge-base `c63684686`.
- Új helyi commitok (a `93731c431` után):
  - `f6b6e89ca` LSJ-rokon egyes/többes, B81 SECE-alsor, ANTROP okpéldák kánoni rendje (a Codex-munka, ellenőri javításokkal);
  - `fd3100803` 8. szakasz: üres kapcsolatlistánál nincs kettőzött mondat (új, bizonyított generátorhiba);
  - `4bf3a520f` SECE-számláló a B81-ből, B81 a folt-kapu leltárában, új ok `SECE-HOMONIM-ALSOR` (elotte 4, utana 0);
  - `454d01797` jelentés, megállapítások, Codex-átadó.
- Kapuk a `93731c431..HEAD`-en: `folt_kapu.py` RENDBEN (a `--futtat` is: mindkét SECE-ok 0); `kis_kapuk.py` 0 HIBA; `lapgen_terkep.py --ellenoriz` naprakész; `sablon_osztalykapu.py --kapu` új 0. Célzott tesztek: `teszt_kapcsolatok.py` 23/23, `NyelviHatterGorog` 8/8, `teszt_hibaok_szamlalo.py` 16/16, `teszt_folt_kapu.py` 18/18. **A teljes lapgen-tesztsor (`futtat.py`) az új commitokra még nem futott** (utolsó teljes: 1026/0 bukás, a Codex-állapoton).
- Friss négylapos próba: `D:/Claude/Bible-Study/D20-generator-s8-20261212/` (+ `.tsv`): nem zajos 2/4/4/4; TEREMT/HAMART/ISTENTISZT tartalma a hash-bélyegen kívül bájtra azonos az előzővel; ANTROP-ból csak a 8. szakasz 4 kettőzött sora esett ki; `ISMETLES` 70 → 69.
- Részletek és számok: `naplok/F241_D20_okszamlalo_jelentes.md`, 2026-12-12-i utolsó szakasz.

## Fut / folyamatban

- **A 14 régi commit (`c63684686..93731c431`) független ellenőrzése** (`fuggetlen-ellenor` alágens) az átadáskor még futott; eredménye nem került be. Az utód futtassa újra, ha nem kapja meg (tárgy: commitonként állítás–diff, folt-kapu, kis kapuk, `hibaokok.tsv` értékei; a BDB-tartalomhoz nem javasolhat új munkát). A javítókör a leletekből: egy kör (`CLAUDE.md`/memória: takarékos).

## A szerkesztőre / integrátorra vár (nem az utód dönti)

1. **ANTROP-001 4.2 „egyiket sem idézi” ellentmondás** (generátorhiba-jelölt, nem javítva): „a szótár egyiket sem idézi. A szótár idézi a verset … : 1Móz 2:7.” Gyökérok: az `s4.p2.helyein.ures` választója csak a csoportlistát nézi, a `pont_nelkul` listát nem. BDB olvasói réteg → a szerkesztő külön engedélye kell (a BDB-szál tiltott).
2. **B81 G5351–H2254 sor**: token-tanú nincs (a teljes Maculában 0 pár), csak SECE-definíció; `indok` jelölve. Maradjon-e (a lapon „elpusztítani” vs. a fő glossza „zálogba venni”)?
3. **`ALLITAS_SZAM` és jóváhagyott sablonok**: `s4.p9.kov.mind`/`.szinte` (K23/DT1120), `s9.usz.mit.belul` (2026-11-25), `s8.hatokor` „minden sort” szám nélkül — ütközés a DT1064 „minden/csak csak számmal” szabályával.
4. **B19 hash** (örökölt, `origin/main`-en is): `naplok/F218_referencia.tsv:6` frissítése regresszió-futás után, külön tételben.
5. **Push/PR**: csak a szerkesztő szavára. PR előtt: main behúzása, teljes lapgen-tesztsor (VPS vagy gépsor), a 14 commit ellenőrzésének lezárása. A generált kimenet változik (E28): kiadott lapot nem generálunk újra (C5).

## Javasolt gépi kapu (új ötlet, nem munka a szerkesztő szava nélkül)

A két új hibafajta (szakaszon belül kétszer álló mondat; „nem idézi” + „idézi” ugyanabban a bekezdésben) gépi kapuvá tétele, hogy a zöld eredmény ezekre is mérjen. A tanulság: a „zajos” smoke-detektorok 118 jelzését senki nem követte vissza, és 2 valódi hiba volt köztük.

## Gép

- A marveen (Ubuntu WSL) le van állítva, a systemd-egységei letiltva (`systemctl --user enable …` visszakapcsolja); az Ubuntu az alapértelmezett disztró maradt.
- A főmunkafa (`C:\Users\bases\Desktop\Bible-Study`, `main` @ `4ad740613`) gazdátlan helyi fájljai érintetlenek: `eszkozok/thayer_jelolt/teszt_bont.py`, `naplok/F241_D20_smoke_jeloltek_szerepmatrix_2026-12-11.md`, `naplok/INTEGRATOR_ATADO_2026-12-12.md`. <!-- atado-tortenet -->

*Proveniencia: scope=claude/f241-d20-okszamlalo 93731c431..HEAD; négy előnézet | forras=git log; folt_kapu.py; kis_kapuk.py; lapgen_terkep.py; célzott tesztek; lapgen_gyors_proba.py | ts=2026-12-12.*

## A 14 régi commit független ellenőrzése — megérkezett (ELTÉRÉS: 9)

Tárgy `c63684686..93731c431`; a folt-kapu és a kis kapuk ott is zöldek. Besorolás (a gazda, Opus 5.5; a 2., 3., 5., 6. pont nem technikai):
1. A számláló tesztje a fejen bukott → **javítva** a `4bf3a520f`-ben (16/16). Nyitott: a `teszt_hibaok_szamlalo.py` nincs bekötve a futtatóba/CI-be (gépi kapu, technikai).
2. `SECE-HOMONIM-G1311-H2254`: egypáros folt, a számlálója önigazoló volt, `elotte=1` nem mért → az ok általánosítva (`SECE-HOMONIM-ALSOR`, B81, `f6b6e89ca`/`4bf3a520f`); a régi sor `elotte`-je és `kesz` állapota még helyesbítendő (mért érték vagy üres + `egyedi`).
3. A `szotari_jel` (B18, 7 645) ok az `fcdad130a`-ban szó nélkül kikerült a `hibaokok.tsv`-ből → **mérceváltozás: az integrátor/szerkesztő dönt** (visszaállítás `nyitott`-ként vagy rögzített elhagyás).
4. `pontcim` és `sece_homonim`: nincs mért szám → a jelentés első sorában hiányként kell állnia.
5. Az `fcdad130a` átírta a `motivumok/ANTROP-001.md:15` határ-bekezdését (kikerült a TR-mérce, 1Móz 2:7, 1Kor 2:14–15 név szerinti kivétele) egy kapu miatt → **határszöveg, szerkesztői kör (DT938)**: jóváhagyás vagy visszaállítás.
6. A `b4486418f` a közös címkeismétlés-szabállyal a kimeneti kaput is lazította; 129 korábban elnyomott címke tér vissza (HAMART 64, ISTENTISZT 34, TEREMT 29, ANTROP 2), a kiadott HAMART-ot is érinti (C5, E28) → **szerkesztői döntés**, kiadás előtt tételes átnézés.
7. Több commithoz nincs a javítás nélkül bukó teszt (`fcdad130a`, `a7d3fadbd`, `4f67d2b4b`; `3e0dbe07b` részleges visszavonás, `kartya_lap.py:546`) → technikai javítókör (tesztek), BDB-tartalom nélkül.
8. A `de73a95ac` kézzel írta át a `jeloltek.tsv` TEREMT-001/1Sám 17:49 indoklását (tartalmilag helyes) → döntésnyom frissítése.
9. Commit-forma: 11 commit törzs és `Co-Authored-By` nélkül, az első háromban „MiniMax M3 (OpenRouter)” → a történet nincs pusholva; átírás csak a szerkesztő szavára.
