---
feladat: 245
cim: Ismert helyi tesztbukások — külön jelölés, csak csökkenő lista, gépi kapu
kod: ISMERT_HELYI_BUKASOK
tipus: feladat
fazis: folyamat
modell: sonnet
sav: SYSTEMS
allapot: lezarva
merce_vakfolt: a lista nem veszi észre, ha egy listán szereplő teszt a diff miatt még rosszabbul bukik, mint a main-en
szerkeszto_szava: „mehet , de mára ennyi” (2026-11-30, chat)
alap: b2bc1371
ad: a helyi tesztfutás külön, „ismert helyi” jelöléssel mutatja azokat a bukásokat, amelyek a main-en is buknak és nem a diff okozza őket, így senki nem tölt időt ilyen bukás vizsgálatával; a lista csak csökkenhet
kovetkezo: "lezárva"
munka: folyamat
olvas: [adat/SEMA.md, eszkozok/teszt_futtat.py, eszkozok/push_elott.py, .github/workflows/ellenorzes.yml, CSAPDAK.md]
ir: [adat/ismert_helyi_bukasok.tsv, adat/SEMA.md, eszkozok/teszt_futtat.py, eszkozok/ismert_helyi_kapu.py, eszkozok/teszt_ismert_helyi.py, eszkozok/push_elott.py, .github/workflows/ellenorzes.yml]
fugg: []
nem_fugg: [243, 294]
lezarva_osszegzes: "KU6-takarítás (2026-12-22): nem lesz rá szükség: Belső tesztkényelem."
---

# F245_ISMERT_HELYI_BUKASOK_BRIEF.md — Ismert helyi tesztbukások

*FELADATOK #245 · Modell: sonnet · v1 · 2026.12.01*

*Az integrátor indította (local_535ed8af) a szerkesztő szavára („mehet , de mára ennyi”, 2026-11-30; „Igen, indítsd”, 2026-12-01).*

## 1. Probléma

A helyi tesztfutásban (`python eszkozok/teszt_futtat.py`, a `push_elott.py` is hívja) olyan tesztek is buknak, amelyek a `main`-en is buknak, és nem a diff okozza őket: régi `pardes.db`, WSL-másolat, hiányzó `markupsafe` modul. 2026-11-30-án három session töltött időt ilyen nem-diff bukás vizsgálatával.

## 2. Feladat

1. **F245.1 — Lista adatként.** `adat/ismert_helyi_bukasok.tsv`: `tesztfajl`, `teszt`, `ok`, `feltetel`, `megmert` (dátum + a mérés alapja a `main`-en); a `adat/SEMA.md`-be felvéve. Az első feltöltés a `main`-en mért bukásokból, mindegyik okkal.
2. **F245.2 — Külön jelölés.** A `teszt_futtat.py` a listán szereplő bukást „ismert helyi” jelöléssel jelenti, és nem számítja a diff bukásai közé (kilépési kód 0, ha csak ismert helyi bukás van); minden más bukás változatlanul bukás.
3. **F245.3 — Csak csökkenő lista, gépi kapu.** `eszkozok/ismert_helyi_kapu.py`: új sort csak indokolt (`ok`, `feltetel` kitöltve), a `main`-en is mért bukással enged; a kapu a `push_elott.py` lépéslistájában és a CI-ben is fut (F216-egyezés).
4. **F245.4 — Teszt mindre.**

## 3. Mérce

A jelentés első sora: hány ismert helyi bukás került a listára, és ezek közül hány a régi `pardes.db`, a WSL és a `markupsafe` miatt.

## 4. Nincs benne

Az ismert bukások kijavítása (a régi `pardes.db` frissítése, a modul telepítése); más session folyamatának leállítása; a `push_elott.py` lépéslistájának más része (a futó F244 is írja: ha ugyanazt a részt érinti, az F244 megy be előbb, és erre hozom).

*Átadás:* a lépéshatáron, a PR első sorának frissítése után.
