---
feladat: 244
cim: Helyőrző → végleges szám gépi átírás
kod: HELYORZO_ATIRAS
tipus: feladat
fazis: folyamat
munka: folyamat
modell: sonnet
sav: SYSTEMS
allapot: lezarva
pr: 967
lezarva_osszegzes: "A számkiosztó táblába írja a helyőrző → végleges szám párt; a push előtti kapu az ágon átírja a kiosztott helyőrzőt; az E26 megnevezi a végleges számot (1036 pár, 925 helyőrző)."
ag: claude/helyorzo-atiras
alap: 14b60828
merce_vakfolt: a gépi átírás nem veszi észre, ha a helyőrző szövege olyan hivatkozásban áll, amelyet nem a számkiosztó vitt át
szerkeszto_szava: „ne ajánlottad magadtól , pedig sokadjára gond” / „Igen, vedd fel” / „igen, vedd előre” (2026-12-01, chat)
ad: a számkiosztás párja állandó táblában él, az ágon a kiosztott helyőrzőt gép írja át, az E26 megnevezi a végleges számot és a javító parancsot
kovetkezo: a független ellenőr köre
olvas: [eszkozok/szamkiosztas.py, eszkozok/push_elott.py, eszkozok/ellenorzes/szabalyok.py, adat/SEMA.md]
ir: [adat/szamkiosztas_naplo.tsv, eszkozok/szamkiosztas.py, eszkozok/helyorzo_atiras.py, eszkozok/push_elott.py, eszkozok/ellenorzes/szabalyok.py, adat/SEMA.md, .github/workflows/]
fugg: []
---

# F244_HELYORZO_ATIRAS_BRIEF.md — Helyőrző → végleges szám gépi átírás

*FELADATOK #244 · Modell: sonnet · v1 · 2026.12.01*

## 1. Cél

Az ágon írt új döntés és nyitott tétel helyőrzőt kap (`DT-F…`, `N-F…`); a végleges számot a main-en az `eszkozok/szamkiosztas.py` adja merge után, és csak a main-en írja át. Egy később vágott vagy átadóból dolgozó ág a már kiosztott helyőrzőre hivatkozik, az E26 jogosan buktatja, és egy kör elmegy (esetek: #945 (a hivatkozás a kiosztás előtti helyőrzőre mutatott, a végleges szám N254), #820 (N249)). A párosítás ma csak a számkiosztó commit üzenetében él.

## 2. Hatókör

Benne: (1) a `szamkiosztas.py` a helyőrző → végleges szám párt állandó táblába (`adat/szamkiosztas_naplo.tsv`, SEMA-felvétellel) is írja a main-en; a tábla egyszeri visszamenőleges feltöltése a git log számkiosztó commitjaiból; (2) új eszköz vagy lépés a `push_elott.py`-ban, amely az ágon a táblában szereplő helyőrzőt a végleges számra írja át, és jelenti, mit írt át; (3) az E26 hibaüzenete kiosztott helyőrzőnél megnevezi a végleges számot és a javító parancsot; tesztek mindháromra; új CI-teszt a workflow-ba és a `push_elott.py` lépéslistájára (F216-egyezés).
Nincs benne: a helyőrző-szabályok (E26) lazítása; nem táblabeli helyőrző átírása.

## 3. Lépések

1. Az (1) és (2) rész. 2. A (3) rész: az #932 bent van a main-en (d2a9a9f4), a friss main-re hozva. 3. Független ellenőr (egy kör), szükség esetén egy javítókör. 4. Jelentés: első sora mért szám (hány kiosztott pár került a táblába).
⛔ Az új döntés és nyitott tétel ágon csak helyőrzővel.

## 4. Elfogadási feltételek

A tábla a git log összes számkiosztó párját tartalmazza (a jelentés számmal); az átíró a táblabeli párt az ágon átírja és jelenti; az E26 üzenete nevezi a végleges számot és a parancsot; a tesztek zöldek, a CI-teszt a workflow-ban és a `push_elott.py` listáján is szerepel.
