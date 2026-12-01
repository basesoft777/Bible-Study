# F248 — jelentés: push_elott --gyors, main-beolvasztás a gyors pont után

**Mért lelet:** a regressziós teszt (ideiglenes git-repó) a javítás előtt elbukik (a régi `pont..fej` tartomány `main1.txt`-t és `main2.txt`-t is az ágnak tulajdonítja), a javítás után mind a 12 új „gyors alap” és „gyors bekötés” állítás átmegy; `python eszkozok/teszt_push_elott.py`: 0 BUKOTT.

Szerkesztői szó (2026-12-01): „csináljuk meg ezt a javitást” — kivétel a DT1004 alól (`DT-F248a`).

## Javítás
`gyors_alap(pont, alap)`: a gyors pont csak akkor az alap, ha az ág alapja (merge-base) a pont őse; különben az ág alapja marad. A kapu a `gyors_pont_alapja()`-n át használja. A kis kapuk (`ag_alap`, F243.8) eddig is az ág alapjától mértek; a nem-gyors út változatlan.

## Technikai döntés (DT920)
Az ág alapjától mérés a szűrés helyett: egyszerű, és csak a következő zöld gyors próbáig tart (az új pont már tartalmazza a beolvasztott mainet).

## Független ellenőr, első kör
ELTÉRÉS 5: (1) a bekötés nem tesztelt → `gyors_pont_alapja` + 4 teszt; (2) a Napló-hivatkozás hiányzott → ez a fájl; (3) a régi döntéshelyőrző a tesztkommentben → `DT-F248a`; (4) a modul fejléce → bővítve; (5) a teszt `g()` segédje nem nézte a git kilépési kódját → hibát dob.

## Más hiba (egy sor)
Az F248 nincs a `FELADATOK.md`-ben (a foglalás az originen van); a main Action írja.
