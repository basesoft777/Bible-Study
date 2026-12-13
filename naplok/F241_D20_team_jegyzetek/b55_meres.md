# B55 (adat/szoto/karoli_szotari_alak.tsv) újragenerálása — mérés (F241-D20, forras tag, 2026-12-12)

**Az újragenerált B55-ben 1116 sor változik a 66 824-ből (a kódbeli kizárás nélkül 1123 lett volna). A lapokon: a HAMART-001 2 helyen változik, az ISTENTISZT-001 0 helyen. A TEREMT-002 és az ALVIL-001 nem mérhető, mert ezek a lapok lapgen-megállás miatt nem készülnek el.**

Modell: claude-opus-5-5. Kód: `eszkozok/szoto/hibrid.py` (CK). Gyökérok: (1) a hasonult `-val/-vel` alak leválasztásának hiánya; (2) a ragtalan név birtokosjel-leválasztása aránymérce nélkül (Lévita 12 → Lévit 1).

## Lapra jutás (lapgen a gépsorban, repón kívül; a B55 folyamaton belül átirányítva)

- HAMART-001:
  - (a) A 4.13 „erőszak” sorában az `erőszakosság` és az `erőszakossággal` sorrendje felcserélődik; a 6 alak és a 9 hely nem változik.
  - (b) A 4.14 „föld” kulcsszó: 1951 → 1952 vers; az együttes keresés 2543 → 2548 találat; a hamis párhuzam 2066 → 2067 vers. Az új vers az 5Móz 31:4 („földjökkel”, mögötte אֶרֶץ).
- ISTENTISZT-001: 0 tartalmi változás.
- TEREMT-002 (a B76-on, 1Sám 12:21) és ALVIL-001 (a B06-on, Ez 26:20): a lap mindkét táblával megáll, ezért nem mérhető.

## Új tő a testvéralak-próba szerint (1123 sor)

A próba a hasonult alak új tövét a régi tábla testvéralakjaiéval veti össze (ugyanaz a tő más raggal). Eredmény: 1000 egyezik, 11 eltér, 87-nek nincs testvére, 25 nem hasonult alak. Az eltérő és a testvér nélküli sorokat egyenként átnéztem.

- **Téves tő, kizárva (7):** félszemmel→félsz, figyelemmel→figyel, ismeretekkel→ismer, sártökkel→sárt, karommal→karom, öveddel→öve, étkemmel→étke. A kód `_HASONULT_TEVES` halmazában állnak; a régi értékük marad (DT-F241tm3).
- **Csonka tő, bent marad, nyitott lelet (8):** munkatársaimmal→munkatársaim, prédikálásommal→prédikálásom, szarvaitokkal→szarvait, Gonoszságukkal→gonoszságuk, Trombitákkal→trombiták, Arábiabeliekkel→Arábiabeliek, drágaságokkal→drágaságok, esedezésekkel→esedezések. A javítás iránya: a hasonult tőre is fusson le a `_csupasz` többes- és birtokosjel-menete.
- **A három ismert minta**, régi → új (1123-as tábla): ismeret*→ismer 1 → 2, erőd*→erőd 3 → 4, fiaik*→fiaik 6 → 7. A kizárás után az ismeretekkel a régi értékén marad, így 1 → 1.

Mérőszkriptek: a scratchpad `lapgen_b55.py`, `diff.py`, `testver.py` és `maradek.py` fájljai; a kimenetük ebben a jegyzetben áll.
