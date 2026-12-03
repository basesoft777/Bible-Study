---
feladat: 257
cim: A gép sorának hatásmérése — a kizárólagos jegy és a párhuzamos futások valós hatása a gépsor-naplóból
kod: GEPSOR_HATASMERES
tipus: feladat
fazis: folyamat
modell: sonnet
sav: SYSTEMS
munka: folyamat
allapot: brief_kell
alap: PR #1002 merge-e után
merce_vakfolt: a napló a várakozást és a futásidőt méri, a swap miatti lassulást nem látja közvetlenül
szerkeszto_szava: „nem kell mérni, engedjünk rá mást is a gépre, nem mutatkozik valós kockázat” (2026-12-03, IRANY, hatodik kivétel)
ad: mérés a gépsor-naplóból: mennyit vár a kizárólagos jegy (a teljes lapgen-tesztsor) a rendes futásokra, és lassít-e a swap, ha egy tesztsor és két rendes futás egyszerre megy; ebből dől el, maradjon-e a várakozó kizárólagos jegy a számlálásban
kovetkezo: "brief kell az ANTROP-001 próbalap után (a #241 lépése, PR #1002 merge-e); forrás: az integrátori átadó „a próbalap utánra” listája, F255"
olvas: [eszkozok/gepsor.py, eszkozok/akadaly_szemle.py, naplok/F254_jelentes.md, naplok/F252_jelentes.md]
ir: [naplok/GEPSOR_HATASMERES.md]
---

# F257_GEPSOR_HATASMERES_BRIEF — csonk

*FELADATOK #257 · csonk-brief: nem végrehajtható, csak a feladat fejlécét hordozza; 2026-12-03; az F255 vette fel az integrátori átadó „a próbalap utánra” listájáról, hogy a tétel a feladatcsatornán legyen, ne átadó-sorként.*

- **Mit ad, ha kész:** mérés a gépsor-naplóból: mennyit vár a kizárólagos jegy (a teljes lapgen-tesztsor) a rendes futásokra, és lassít-e a swap, ha egy tesztsor és két rendes futás egyszerre megy; ebből dől el, maradjon-e a várakozó kizárólagos jegy a számlálásban.
- **Háttér:** Az F254 jelentésének integrátori döntése (1. és 2. pont): „a kihasználás a gépsor-napló hatásmérésével a próbalap után dől el”; a három rendes lapgen-futás és egy kizárólagos tesztsor egyidejű memóriaigényét (14,7 GB csúcs, 15 GB gép) is ez a mérés nézi.
- **Következő lépés:** brief kell az ANTROP-001 próbalap után.

A valódi briefet a `/befogad` csonk-kitöltése váltja fel, ugyanezen a számon és néven.
