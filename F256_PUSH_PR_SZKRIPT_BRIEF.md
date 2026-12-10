---
feladat: 256
cim: Közös push→PR szkript — a push és a draft PR nyitása egy paranccsal, minden sessionnek
kod: PUSH_PR_SZKRIPT
tipus: feladat
fazis: folyamat
modell: opus
sav: SYSTEMS
munka: folyamat
allapot: brief_kell
alap: PR #1002 merge-e után
merce_vakfolt: a szkript futása nem mutatja meg, hogy a sessionök valóban ezt használják-e a kézi push helyett
szerkeszto_szava: „A próbalap után” (2026-12-02, chat, az integrátor átadója szerint)
ad: a push előtti kapu, a push és a draft PR nyitása (első sor: Mérce · Állapot · Következő · Akadály) egy közös szkriptből fut, nem sessionönként kézzel
kovetkezo: "brief kell az ANTROP-001 próbalap után (a #241 lépése, PR #1002 merge-e); forrás: az integrátori átadó „a próbalap utánra” listája, F255"
olvas: [eszkozok/push_elott.py, .claude/commands/kovetkezo.md, MUNKAMENET.md]
ir: [eszkozok/push_pr.py]
nem_fugg: [294]
---

# F256_PUSH_PR_SZKRIPT_BRIEF — csonk

*FELADATOK #256 · csonk-brief: nem végrehajtható, csak a feladat fejlécét hordozza; 2026-12-03; az F255 vette fel az integrátori átadó „a próbalap utánra” listájáról, hogy a tétel a feladatcsatornán legyen, ne átadó-sorként.*

- **Mit ad, ha kész:** egy közös szkript a push előtti kapuval, a pusht és a draft PR nyitását (a PR első sorával) egy lépésben végzi.
- **A szerkesztő szava:** „A próbalap után” (az integrátor átadója szerint).
- **Következő lépés:** brief kell az ANTROP-001 próbalap után. A szkript útvonala (`ir`) a brief írásakor véglegesedik.

A valódi briefet a `/befogad` csonk-kitöltése váltja fel, ugyanezen a számon és néven.
