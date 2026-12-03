---
feladat: 260
cim: A keretmérés ISMERETLEN sávjának csökkentése — a sávhoz nem rendelhető sessionök besorolása
kod: KERET_ISMERETLEN
tipus: feladat
fazis: folyamat
modell: sonnet
sav: SYSTEMS
munka: folyamat
allapot: brief_kell
alap: PR #1002 merge-e után
merce_vakfolt: az ISMERETLEN arány csökkenése nem fogja meg, ha egy session rossz sávba kerül
szerkeszto_szava: „Kell megoldás hogy javaslat , feladat ne essen ki” (2026-12-03, chat, az integrátoron át)
ad: a heti keretfogyás sávonkénti mérésében (`keret_meres.py`) kisebb lesz az ISMERETLEN sáv, így a heti beosztás a valós sávarányokból számol
kovetkezo: "brief kell az ANTROP-001 próbalap után (a #241 lépése, PR #1002 merge-e); forrás: az integrátori átadó „a próbalap utánra” listája, F255"
olvas: [eszkozok/keret_meres.py, adat/keret_munkamappa.tsv, eszkozok/heti_beosztas.py]
ir: [eszkozok/keret_meres.py, adat/keret_munkamappa.tsv]
---

# F260_KERET_ISMERETLEN_BRIEF — csonk

*FELADATOK #260 · csonk-brief: nem végrehajtható, csak a feladat fejlécét hordozza; 2026-12-03; az F255 vette fel az integrátori átadó „a próbalap utánra” listájáról, hogy a tétel a feladatcsatornán legyen, ne átadó-sorként.*

- **Mit ad, ha kész:** a heti keretfogyás sávonkénti mérésében (`keret_meres.py`) kisebb lesz az ISMERETLEN sáv, így a heti beosztás a valós sávarányokból számol.
- **Háttér:** A `keret_meres.py` a sessiont a kézi leképezés, a session-cím előtagja és az ág briefjének `sav` mezője szerint rendeli sávhoz; ami ezekből nem rendelhető, az ISMERETLEN. A brief előbb mérje meg az ISMERETLEN mai arányát és okait.
- **Következő lépés:** brief kell az ANTROP-001 próbalap után.

A valódi briefet a `/befogad` csonk-kitöltése váltja fel, ugyanezen a számon és néven.
