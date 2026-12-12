# F241/D20 átadó — 2026-12-12 délután (Opus 5.5 orkesztrátor után)

Előző átadó: `naplok/F241_D20_CLAUDE_ATADO_2026-12-12.md` (Codex). Ez azt folytatja; ami ott áll és itt nem változott, érvényes.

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
- A főmunkafa (`C:\Users\bases\Desktop\Bible-Study`, `main` @ `4ad740613`) gazdátlan helyi fájljai érintetlenek: `eszkozok/thayer_jelolt/teszt_bont.py`, `naplok/F241_D20_smoke_jeloltek_szerepmatrix_2026-12-11.md`, `naplok/INTEGRATOR_ATADO_2026-12-12.md`.

*Proveniencia: scope=claude/f241-d20-okszamlalo 93731c431..HEAD; négy előnézet | forras=git log; folt_kapu.py; kis_kapuk.py; lapgen_terkep.py; célzott tesztek; lapgen_gyors_proba.py | ts=2026-12-12.*
