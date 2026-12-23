---
feladat: 249
cim: Terv-bemenetek kapuja: a tervlépés előkészített bemenete ne vesszen el átadáskor
kod: TERV_BEMENET_KAPU
tipus: feladat
fazis: folyamat
munka: folyamat
modell: sonnet
sav: SYSTEMS
allapot: lezarva
alap: origin/main
ag: claude/terv-bemenet-kapu-9d4d23
merce_vakfolt: a kapu azt védi, hogy a felvett bemenet nem tűnik el és létező repóbeli útvonal; azt nem, hogy a bemenet tartalma jó vagy teljes, és azt sem, hogy a lépéshez egyáltalán felvesznek bemenetet (ezt gép nem tudja eldönteni; az előkészítést megrendelő integrátor dolga)
szerkeszto_szava: „javitsunk ezen” (2026-12-01, chat; IRANY-PR #968)
ad: a tervlépés előkészített bemenete (terv, helylista, mérési lista) a repóban áll adatként (`adat/terv_bemenetek.tsv`); a felvett bemenet eltűnése vagy repón kívüli útvonala az E45 kapun bukik; a 218c 2. gyökerének Sol-terve a repóban van
kovetkezo: "lezárva"
olvas: [adat/terv_lepesek.tsv]
ir: [adat/terv_bemenetek.tsv, eszkozok/ellenorzes/szabalyok.py, eszkozok/ellenorzes/tesztek/test_szabalyok.py, adat/SEMA.md, naplok/218C_GYOKER2_SOL_TERV_2026-11-25.md, MUNKAMENET.md, naplok/F249_jelentes.md]
fugg: []
lezarva_osszegzes: "KU6-takarítás (2026-12-22): nem lesz rá szükség: Belső biztosíték, olvasói tartalmat nem ad."
---

# F249_TERV_BEMENET_KAPU_BRIEF.md — Terv-bemenetek kapuja

*FELADATOK #249 · Modell: sonnet · v1 · 2026.12.01*

## 1. Cél
A 218c 2. gyökerére 2026-11-25-én kódszintű terv készült (GPT-6 Sol, 10 hely). A fájl a repón kívül állt, a 11-30 utáni gazda-átadókból kiesett, és a Z13 elölről mérte fel ugyanazt. Második tervpont-kiesés átadáskor. A lépéseket az E45 védi, a bemenetüket nem.

## 2. Hatókör
Benne: (1) `adat/terv_bemenetek.tsv` (`szal`, `lepes`, `bemenet`, `leiras`) és SEMA 2.82; (2) az E45 bővítése: a `(szal, lepes)` nincs a `terv_lepesek.tsv`-ben; a `bemenet` nem repón belüli, létező útvonal; a nem `kesz`/`elvetve` lépés bemenet-sora eltűnik vagy üresre vált (a mainhez képest); regressziós teszt; (3) a Sol-terv másolata változatlanul, `241 P3` sorral; (4) hivatkozó mondat a `MUNKAMENET.md` „Lépéshatári átadás” szakaszában.
Nincs benne: a lapgenerátor, a `terv_lepesek.tsv`, a CLAUDE.md; a 3. gyökér terve (a P2 `kesz`).

## 3. Elfogadási feltételek
A kapu a main-en; a jelentés első sora mért szám; a „Mérce” rész a vakfoltot szó szerint tartalmazza.

## 4. Döntésnapló
- 2026-12-01 (integrátor, a felhasználó felhatalmazásával): F249 mehet; a vakfolt-mondat változatlan: azt, hogy egy lépéshez felvesznek-e bemenetet, gép nem tudja eldönteni.
- 2026-12-01 (session, technikai): a „sor eltűnik” a (szal, lepes) szerinti nem üres bemenet-sorok számának csökkenése; így a bemenet útvonalának átírása (áthelyezés) nem bukik, a törlés és az üresre váltás igen.
