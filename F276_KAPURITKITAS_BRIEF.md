---
feladat: 276
cim: Kapuritkítás: a 60 perces teljes kapu PR-onként egyszer, a 18 perces lapgen-tesztsor csak kódváltozásnál
kod: KAPURITKITAS
tipus: feladat
fazis: folyamat
munka: folyamat
modell: sonnet
sav: SYSTEMS
allapot: lezarva
pr: 1097
lezarva_osszegzes: a doku-PR helyi kapuja 625 mp-ről 19 mp-re; a sablontábla szövegváltozása nem kér lapgen-tesztsort (osztálykapu fut helyette, a tesztsor a következő kódos PR-on bukhat); a részleges mód a tesztsort dokumentum-commit után nem futtatja újra; code-review (7 lelet) és egy független ellenőrzés (5 tétel) javítva, újraellenőrzés nem futott; a merge előtti gépi jelzés nincs megvalósítva (ára a jelentésben)
ag: claude/f276-kapuritkitas
alap: 9df15f24
merce_vakfolt: a sablonszöveg-változás a lapgen-tesztsor nélkül megy át; ha egy sablonsor szövege olyan kódutat tör el, amelyet csak a tesztsor lát (nem az osztálykapu, nem a visszaesés-kapu), az a PR végső teljes kapujáig rejtve marad
szerkeszto_szava: „a teljes gyorsitásos verzió kell” (2026-12-07, chat az integrátoron át; a kérdés: „Elfogadod most a generátoros enyhe kör ajánlását?”)
ad: az enyhe kör sablonszöveg-PR-jai körönként nem várnak a 18 perces tesztsorra, és a 60 perces teljes kapu PR-onként egyszer fut
kovetkezo: "PR-átnézés és merge az integrátortól"
olvas: [eszkozok/push_elott.py, eszkozok/teszt_push_elott.py, eszkozok/sablon_osztalykapu.py, MUNKAMENET.md, naplok/F241_IRANYITAS.md, naplok/GYORSITAS_VALASZ_FABLE_2026-12-07.md, naplok/GYORSITAS_VALASZ_KULSO_2026-12-07.md]
ir: [eszkozok/push_elott.py, eszkozok/teszt_push_elott.py, MUNKAMENET.md, naplok/F276_jelentes.md, dontesek/uj/f276-kapuritkitas.md]
fugg: [275]
nem_fugg: [241]
---

# F276_KAPURITKITAS_BRIEF.md — Kapuritkítás

*FELADATOK #276 · Modell: sonnet (medium) · v1 · 2026.12.07 · teljes szint · gép: helyi (lapgen nem fut) · az F275 után (közös: a sablonszöveg-ág az F275 kapuját hívja)*

## 1. Cél
A szerkesztő 2026-12-07-én a gyorsított utat választotta (`naplok/F241_IRANYITAS.md` D8 4., DT1083). Ma minden `adat/lapgen_*` változás (a `push_elott.py` `LAP_KOD` mintája) a 18 perces lapgen-tesztsort kéri, a sablontábla puszta szövegváltozása is; a 60 perces teljes kapu körönként és javítás után újrafut. A tanácsadók (Fable, két külső modell) egybehangzóan: a teljes kapu PR-onként egyszer, a végső fejen; a tesztsor csak kódváltozásnál.

## 2. Hatókör
Benne:
- Mérés előbb (a repóból, nem becslés): az F269–F270 PR-jain hány teljes kapu és hány lapgen-tesztsor futott PR-onként, és ebből hány csak sablonszöveg miatt (gépsor-napló, jelentések). Ha a mérés szerint a nyereség PR-onként 30 percnél kisebb, állj meg, és jelezd az integrátornak.
- `push_elott.py`: a `LAP_KOD` kettébontása: az `adat/lapgen_sablonok.tsv` olyan változása, amely csak a szövegoszlopot érinti (kulcs, paraméterlista, változatjelölő nem változik), nem kér lapgen-tesztsort; helyette a sablontábla saját tesztjei és az F275 osztálykapuja fut. Kódváltozás (`.py`), paraméterlista-változás és minden más `adat/lapgen_*` változás változatlanul kéri. A visszaesés-kapu és a gyors próba változatlan.
- A teljes kapu PR-onként egyszer: a menetszabály a `MUNKAMENET.md` „Menet-ellenőrzés” szakaszában egy mondattal (közbenső push `--reszleges`-szel, a teljes kapu a PR végső fején, merge előtt), és ha olcsón megoldható, gépi jelzés: a merge előtti ellenőrzés (`eszkozok/merge_kesz.py` olvasása) lássa, hogy a végső fejen futott-e zöld teljes kapu. Új szabály helyett kapu (`CLAUDE.md` „Szabályhiány”); ha a kapu nem olcsó, a jelentés mondja meg az árát, és az integrátor dönt.
- Tesztek: a sablonszöveg-diff nem kér tesztsort; a paraméterlista-diff és a `.py`-diff kér.

Nincs benne: a CI változtatása (marad), a visszaesés-kapu, a lapgen fájljai (a gazdáé), az F275 kapujának módosítása.

## 3. Lépések
1. Mérés (fent); `git fetch origin`, a D8 az `origin/main`-ről.
2. Kód és teszt; `python eszkozok/push_elott.py` (teljes kapu, a diff nem lapgen-függőség); jelentés `naplok/F276_jelentes.md`; PR; független ellenőr (egy kör).

## 4. Elfogadási feltételek
- Egy csak szövegoszlopot változtató sablontábla-diffen a `lapgen_teszt_kell` hamis, és az osztálykapu fut; paraméterlista-változáson igaz (a jelentésben mért kimenettel).
- A jelentés első sora: a szerkesztő szava és a mért nyereség (perc PR-onként, a mérésből).

## 5. Döntésnapló
- 2026-12-07 (szerkesztő, az integrátor közvetítésével): „a teljes gyorsitásos verzió kell” — kapuritkítás (D8 4.).
