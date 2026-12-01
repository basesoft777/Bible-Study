---
feladat: 247
cim: Terv-lépések kapuja: egy futó szál lépése ne eshessen ki némán
kod: TERV_LEPES_KAPU
tipus: feladat
fazis: folyamat
munka: folyamat
modell: sonnet
sav: SYSTEMS
allapot: lezarva
alap: origin/main
ag: claude/tervlepes-kapu-e963b5
merce_vakfolt: a kapu azt védi, hogy a táblában álló lépés nem tűnik el és a lezárt szálon nincs nyitott; azt nem, hogy egy lépés egyáltalán bekerül a táblába (aki új lépést nem vesz fel, azt nem fogja meg)
szerkeszto_szava: „csináljunk kaput” (2026-12-01, chat; az integrátor javaslatára: „a terv egy pontja menet közben kiesett … gépi kapu fogja meg”)
ad: a futó szálak terv- és záró-lista-lépései a repóban állnak adatként (`adat/terv_lepesek.tsv`); a mainhez képest törölt lépés, a döntés nélküli `elvetve` és a lezárt szál nyitott lépése a CI-n és a push előtti kapun bukik
kovetkezo: "lezárva: a PR #961 mergelve (2026-12-01, gépi lezárás: eszkozok/brief_lezaras.py)"
olvas: [adat/kapu_modok.tsv]
ir: [adat/terv_lepesek.tsv, eszkozok/ellenorzes/szabalyok.py, eszkozok/ellenorzes/futtat.py, eszkozok/ellenorzes/tesztek/test_szabalyok.py, adat/SEMA.md, naplok/F247_jelentes.md]
fugg: []
---

# F247_TERV_LEPES_KAPU_BRIEF.md — Terv-lépések kapuja

*FELADATOK #247 · Modell: sonnet · v1 · 2026.12.01*

## 1. Cél
A 218c ütemterv 2. lépése („2. gyökér — egy mennyiség, egy hely”, 34 tétel) döntés nélkül kiesett a generátor-gazda átadóiból és záró listájából: a lépéslista a repón kívüli jegyzetfájlban élt, átadóról átadóra másolva. A cél gépi kapu, nem szöveges szabály.

## 2. Hatókör
Benne: (1) az `adat/terv_lepesek.tsv` tábla és SEMA-bejegyzése (2.79), első tartalma a 218c ütemterv 1–5. lépése és a záró lista Z1–Z13 tétele; (2) az E45 kapu (`szabalyok.py`, bekötve a `futtat.py`-ba, így a CI-ben és a `push_elott.py` E2-E39 (futtat.py) lépésében fut); (3) teszt a `test_szabalyok.py`-ban.
Nincs benne: a 218c tartalma, a generátor; a `push_elott.py` és a workflow nem változik (az E-szabályok a `futtat.py`-n át futnak).

## 3. Elfogadási feltételek
A kapu a main-en; a jelentés első sora mért szám; a gazda a merge után a táblában viszi tovább a záró listát.

## 4. Döntésnapló
- 2026-12-01 (session, technikai): a szál kulcsa a brief száma, mert a repó a szál lezárását gépileg csak a brief `allapot: lezarva` fejlécéből látja; az `IRANY.md` sora próza.
