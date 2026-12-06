---
feladat: 269
cim: A hibafajtánkénti javítás első köre: a BDB-példa jelentéscímkeként és a nem bibliai sorrendű igehelyek (241 Z20, 1. kör)
kod: HIBAFAJTA1
tipus: feladat
allapot: lezarva
ag: claude/f269-hibafajta1
pr: 1058
lezarva_osszegzes: "a 21 S1-helyből 21 eltűnt (HF01 13, HF02 8), a HF113 5 helye is; négy új kész-lap kapu, a javított lapon 0/3/0 (a 3 a HF130 'Sir' adata, F241-K3: külön adat-PR); a régi hét kapu 29/109/43 változatlan; visszaesés-kapu RENDBEN; kb. 1,6 session-óra + két kapufutás, 2 gyors-próba-generálás"
fazis: folyamat
munka: folyamat
modell: opus
sav: CONTENT
alap: PR #1048 merge-e után
merce_vakfolt: a kapu és a lap újraolvasása csak a két javított hibafajtát méri; hogy a javított sablon más motívum lapján vagy más értékosztályban új hibát szül-e, azt a kapuk más motívumokon csak jelzik, az olvasó nem látja; a többi 132 hibafajta e kör után változatlan
szerkeszto_szava: „a generátor javitási módszere kell” / „Igen, így” / „a generátornál nem, tudom elfogadni hogy ilyen hosszú a folyamat” / „Mehet a Z20 a gazdának” (2026-12-06, chat az integrátoron át)
ad: a súlyos (S1) helyek közül 27 eltűnik a három lapról két hibafajta-javítással, mindkettő a kész lapot néző saját kapujával; kiderül, hogy a hibafajtánkénti módszer egy kör alatt mennyibe kerül, a megállási pont (Z21) előtt
kovetkezo: "Te: az integrátor a javított mondatokat a lapon nézi, és a 2. kört (a 4. szakasz számokat felmondó mondatai) ütemezi"
olvas: [naplok/F267_jelentes.md, naplok/F267_hibafajtak.tsv, naplok/F267_olvasoi_talalatok.tsv, naplok/F241_IRANYITAS.md, eszkozok/lapgen/TERKEP.md, adat/lapgen_sablonok.tsv, eszkozok/lapgen/hibafajta.py]
ir: [eszkozok/lapgen/, adat/lapgen_sablonok.tsv, eszkozok/lapgen/tesztek/, eszkozok/lapgen/TERKEP.md, naplok/F<nn>_jelentes.md]
fugg: [267]
nem_fugg: [250, 266]
---

# A hibafajtánkénti javítás első köre (241 Z20, 1. kör)

*A #241 szál Z20 lépése (`adat/terv_lepesek.tsv`) · alap: DT1053, DT1064 (3), DT1065, DT1067 · gép: VPS · a tervező gazda (Opus) tervez és ellenőriz, a kódot olcsó alágens írja (a modultérkép „Munkamegosztás” bekezdése) · a bemenet a Z19 alapmérése (`naplok/F267_jelentes.md`, `naplok/F267_hibafajtak.tsv`; #1047)*

## 1. Cél

A Z19 alapmérése szerint a három próbalapon 309 hibás hely van 134 hibafajtában, ebből 86 súlyos (S1). Az első kör a két legolcsóbb, nagy súlyú hibafajtát javítja a generátorban, mindkettőt a kész lapot néző saját kapujával. Közben mérjük, mennyibe kerül egy kör, mielőtt a megállási pontnál (Z21) a módszerről döntünk.

## 2. Hatókör

**Benne van.**
- **HF01** (S1, 13 hely, TEREMT-001): `e2.jelentes.cimke` — a BDB egy jelentésének első példája jelentés-címkévé válik („(mély) tenger, amely elborítja Tírust · 2”), és a sor hamisan azt állítja, hogy az adott versben ez a jelentés áll.
- **A nem bibliai sorrendű igehelyek családja** (14 hely, HAMART-001): HF02 (S1, 8 hely; `k3.miert.teljesseg.halo.csoport`, `halok=1,n=tobb`: a csoport „első” verse betűrendi, nem bibliai sorrend szerinti), HF113 (5 hely; `d13.egyen.torzs`), HF130 (1 hely; `s6.hely`). Ha a három ugyanarra a közös okra megy vissza (igehely-rendezés), egy javítás és egy kapu; ha nem, külön.
- Minden javított hibafajtához egy kész lapot néző kapu (`eszkozok/lapgen/hibafajta.py`), egy ismerten rossz és egy ismerten helyes példával a tesztben (Z20d); a Tartalomjegyzékre, a Jelmagyarázatra és a Kolofonra is.
- A mondatminták egy-, több- és nullaelemes változata, ahol a javított sablonnak számos paramétere van (DT1064 (3)).

**Nincs benne.** A többi hibafajta (a 2. kör a 4. szakasz számokat felmondó mondatai; a kézi próza 19 S1-helye külön, nem a generátor útján); a zajos kapuk szűkítése (Z20e); a BDB-adat könyvfeloldási hibája (N-F267a, a BDB-maradékkal).

## 3. Lépések

1. Modell-ellenőrzés; a gazda indításkor és lépéshatáron az `origin/main`-ből olvassa a `naplok/F241_IRANYITAS.md`-t.
2. Hibafajtánként: a forráskulcs és az ok megkeresése a modultérképből és a nyomból; terv (a gazda) → kód (olcsó alágens) → kapu a tesztjével.
3. Gyors próba a gép sorában (`lapgen_gyors_proba.py`), a kapuk a három lapon: a javított fajták 0 találat; a többi kapu találata nem nő.
4. ⛔ **Az új mondatszöveg jóváhagyása:** a javított sablonsor lapon látható új mondatát (helyenként egy-egy példával, a régivel szemben) az integrátor hagyja jóvá (a szerkesztő, 2026-11-30: „a jóváhagyottból jött hiba : te hagyod jóvá!”). A kérdés az ágra kerül (`naplok/F<nn>_kerdes.md`, pusholva), és a köröd záró üzenetének első mondatába (VPS: `CSAPDAK.md` „Üzenet a VPS-ről”).
5. Visszaesés-kapu a három lapra, lapgen-tesztsor (a gép sorában, kizárólagosan, csak a PR előtt egyszer), CI, PR. Könnyített zárás (DT1064 (1)): független ellenőr nélkül; a mérést az integrátor végzi a lapon.

## 4. Elfogadási feltételek

- A három lapon a HF01, HF02, HF113, HF130 helyei közül egy sem maradt (a Z19 helylistáján és a kapuval mérve, számmal).
- Az új kapuk a mai main lapján bukanak a Z19 helyein, a javított lapon átmennek; a tesztjükben ismert rossz és ismert jó példa.
- A többi kapu találatszáma nem nő; a visszaesés-kapuban nincs indokolatlan romlás; a lapgen-tesztsorban nincs új bukás; a CI zöld a pusholt fejen.
- A jelentés első sora a mért lelet: hány S1-hely tűnt el, és a kör ára (session-óra, újragenerálások száma) a becsléshez (1–2 session-óra) képest.

## 5. Döntésnapló

A technikai döntések (a javítás helye, a kapu mintája) a jelentésben (DT920); a mondatszöveg az integrátoré (3. lépés 4.).
