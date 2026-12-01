# F247 jelentés — a terv-lépések kapuja

**A szerkesztő szava:** „csináljunk kaput” (2026-12-01, chat; az integrátor javaslatára: „a terv egy pontja menet közben kiesett … gépi kapu fogja meg”) — a mért eredmény: a 218c szál (241) lépéslistája eddig csak repón kívüli jegyzetfájlokban élt; most 18 sor áll a repóban (P1–P5 az ütemterv lépései, Z1–Z13 a gazda záró listájának tételei): 1 `kesz` (P1, #899), 17 `nyitott`, 0 `elvetve`. A kiesett 2. gyökér (34 tétel) két sorban van: P3 és Z13.

## Mi készült
- `adat/terv_lepesek.tsv` (SEMA 2.79) és az **E45** kapu (`eszkozok/ellenorzes/szabalyok.py`, bekötve a `futtat.py`-ba): HIBA a mainhez képest törölt lépés, a hivatkozás nélküli `kesz`/`elvetve`, a DT-hivatkozás vagy idézett szerkesztői mondat nélküli `elvetve`, a briefje nélküli szál és a lezárt (`allapot: lezarva`) brief szálának `nyitott` lépése.
- Teszt: `E45Teszt` a `test_szabalyok.py`-ban (a törlés-kapu valódi git-tárral).
- A kapu a CI-ben és a `push_elott.py` E2-E39 (futtat.py) lépésében fut a `futtat.py`-n át; a `push_elott.py` és a workflow nem változott (így az F244 és a #953 sorrendje nem érinti).

## A szál lezárása
A repó a szál lezárását gépileg a brief `allapot: lezarva` mezőjéből látja (`brief_lezaras.py`); az `IRANY.md` „Futó szálak” sora próza. Ezért a tábla `szal` oszlopa a brief száma (a 218c: 241).

## A gazdának a merge után
A záró lista vezetését az `adat/terv_lepesek.tsv`-ben folytatja: kész lépésnél `allapot: kesz` és `hivatkozas` (PR vagy napló), elvetésnél `elvetve` és DT-szám. Lépést törölni nem lehet. Új lépést (menet közben talált tétel) fel kell vennie: azt, hogy egy lépés egyáltalán bekerül, a kapu nem fogja meg (ez a brief mércéjének vakfoltja).

## Lépések állapotának forrása
A P1–P5 és Z1–Z13 mai állapota a 218c gazda (local_71bb7055, 5. utód) válasza szerint, 2026-12-01; a P1–P2 szövegét ő a PR-címekből és a döntésfájlból vette, az ütemterv lépésszövegét nem olvasta újra.
