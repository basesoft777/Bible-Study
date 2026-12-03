---
feladat: 258
cim: A VPS gépsor-naplójának lehozása és a két gépre kiterjedő akadály-szemle
kod: VPS_GEPSOR_NAPLO
tipus: feladat
fazis: folyamat
modell: sonnet
sav: SYSTEMS
munka: folyamat
allapot: brief_kell
alap: PR #1002 merge-e után
merce_vakfolt: a lehozott napló zónaeltérése az ablak szélét csúsztathatja, és a két gép egyidejű terhelését nem méri
szerkeszto_szava: „Kell megoldás hogy javaslat , feladat ne essen ki” (2026-12-03, chat, az integrátoron át)
ad: az integrátor napi akadály-szemléje (F253) a helyi gép mellett a VPS gépsor-naplóját is látja, így a két gép várakozásai egy jelentésben állnak
kovetkezo: "brief kell az ANTROP-001 próbalap után (a #241 lépése, PR #1002 merge-e); forrás: az integrátori átadó „a próbalap utánra” listája, F255"
olvas: [eszkozok/akadaly_szemle.py, eszkozok/gepsor.py, naplok/F253_jelentes.md, MUNKAMENET.md]
ir: [eszkozok/akadaly_szemle.py, eszkozok/teszt_akadaly_szemle.py]
---

# F258_VPS_GEPSOR_NAPLO_BRIEF — csonk

*FELADATOK #258 · csonk-brief: nem végrehajtható, csak a feladat fejlécét hordozza; 2026-12-03; az F255 vette fel az integrátori átadó „a próbalap utánra” listájáról, hogy a tétel a feladatcsatornán legyen, ne átadó-sorként.*

- **Mit ad, ha kész:** az integrátor napi akadály-szemléje (F253) a helyi gép mellett a VPS gépsor-naplóját is látja, így a két gép várakozásai egy jelentésben állnak.
- **Háttér:** Az F253 az `akadaly_szemle.py`-t a helyi gép naplójával futtatta (`--naplo` többször megadható); a VPS naplójának rendszeres lehozása és a kétgépes összesítés a próbalap utánra került.
- **Következő lépés:** brief kell az ANTROP-001 próbalap után.

A valódi briefet a `/befogad` csonk-kitöltése váltja fel, ugyanezen a számon és néven.
