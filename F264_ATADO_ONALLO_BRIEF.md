---
feladat: 264
cim: Az átadó önálló: gépi kapu a korábbi átadóra utaló átadó ellen
kod: ATADO_ONALLO
tipus: feladat
fazis: folyamat
munka: folyamat
modell: sonnet
sav: SYSTEMS
allapot: lezarva
alap: 4e8cece0
merce_vakfolt: a kapu a hivatkozás alakját méri (egy másik átadó fájlneve vagy „n. átadó” munkautasításként), azt nem, hogy a saját szövegű átadó tartalmilag teljes-e
szerkeszto_szava: „Igen, most” (2026-12-05, chat az integrátoron át; a három gépi javítás indítására)
ad: az új gazda egyetlen átadót olvas, nem egy egyre hosszabb láncot: a gépi kapu elbuktatja azt az átadót, amely korábbi átadóra utal munkautasításként
kovetkezo: "lezárva"
olvas: [MUNKAMENET.md, CSAPDAK.md, eszkozok/ellenorzes/szabalyok.py, naplok/F241_Z16_ATADO_7.md]
ir: [eszkozok/ellenorzes/szabalyok.py, eszkozok/ellenorzes/tesztek, dontesek/uj/folyamat-harom-08378c.md, naplok/F264_jelentes.md]
fugg: []
nem_fugg: [123, 239, 240, 241, 245, 246, 249, 250, 251, 257, 258, 265, 294]
lezarva_osszegzes: "KU6-takarítás (2026-12-22): nem lesz rá szükség: Belső folyamatszabály."
---

# F264_ATADO_ONALLO_BRIEF.md — Az átadó önálló

*FELADATOK #264 · Modell: sonnet · v1 · 2026.12.05 · könnyített szint*

## 1. Cél
Mért (2026-12-05): a Z16 7. átadója a 6. és az 5. átadóra utal vissza munkautasításként („Irányadó: …, a 6. átadó, az 5. átadó »Munkamód« szakasza”); így minden új gazda egyre hosszabb láncot olvas be (ma 9 gazda, 8 átadó 10:47–17:28 között). Az átadó önálló: a szükséges munkamódot maga tartalmazza; a jelentésre és a döntésfájlra hivatkozni szabad.

## 2. Hatókör
Benne: új E48 kapu (HIBA, fájlszintű): a diffben érintett `naplok/*atado*` / `*ATADO*` fájl nem utalhat másik átadó fájlra vagy „n. átadó” alakban munkautasításként; a szabály szövege a `CSAPDAK.md`-ben (egy hely), a `MUNKAMENET.md` „Lépéshatári átadás” szakaszában csak egy rövid hivatkozó tagmondat, a szakasz hosszát egy meglévő mondat hivatkozássá rövidítése ellensúlyozza (CLAUDE.md „Szabályhiány”); a kapu üzenete mondja meg a javítást.
A `CSAPDAK.md`, `MUNKAMENET.md`, `IRANY.md` kis szövegsorai nem állnak az `ir`-ben (különben a levezetett függés kört zár a #241-gyel; technikai döntés).
Nincs benne: a meglévő átadók átírása (a kapu csak a diffben érintett fájlra fut); más fájltípus.

## 3. Lépések
1. E48 + teszt (bukó minta a Z16 7. átadó mondata, átmenő minta önálló átadó, jelentésre/döntésfájlra hivatkozó átadó).
2. Szabályszöveg és hivatkozás; `push_elott.py --gyors`; PR; független ellenőr.

## 4. Elfogadási feltételek
- A bukó minta bukik, az átmenő átmegy; a meglévő teszt zöld; a jelentés első tartalmi sora a mért lelet, számmal. PR zöld CI-vel.

## 5. Döntésnapló
- 2026-12-05 (szerkesztő, az integrátor közvetítésével): „Igen, most”; szabályszöveg a `CSAPDAK.md`-be (integrátor, 2026-12-05).
