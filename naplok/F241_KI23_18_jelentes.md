# F241 KI23.18 — C1: a BDB maradékának beolvasztó-kódja: jelentés

**Mért lelet:** a `jel_valtozasok.tsv` (C ág, ad8756879) 17 745 sorából az üres mintatáblával 0 megy be; csoportonkénti vak mintát feltételezve 17 582 megy be, 163 nem (151 I1 és 4 J1 nem rövidítőjel-sor, 8 G1 a jelet a szó belsejébe tenné); a 14 488 nyitott sorból egy sem megy be.

*Gazda: claude-sonnet-5-6 (kódoló alügynök). Alap: a szerkesztő, 2026-12-24: „Igen, induljon a három szál, a négy ág is feltölthető”; alapcommit 43711bf17.*

## Mi készült (`eszkozok/beolvaszto/`)
1. **`ALAKI::rovidites_jel`** (KI23_7 4. pont): a C ág `jelek.py` szabályának másolata; G0–G3, csak címszó- vagy Jahve-tanúval (DT-F131z); X1, X2, X11 (két elcsúszott jel) és X13 (új: a jel a szó belsejébe kerülne) nem megy be. Csoportonként és táblánként csak akkor lép, ha az `alaki_mintak.tsv`-ben legalább 50 soros, 98%-os vak minta áll naplóval. A tábla üres.
2. **`fej_lep`** (3. pont): bármely lánc `szoveg`-írását követi; a kiírás megáll, ha egy írt szakasz `belso_fejek` mezője a végső szövegben nem a jelére mutat.
3. **Visszavonási hash** (KI23_5 utolsó pontja): ha a fordítás a visszavonás előtt a szakaszéval egyezett, és a hash-ét a lánc egyetlen sora sem írta, `ok` = `forras_hash_visszavonas` származtatott sor követi a szakaszt. A rögzített naplók visszajátszása nem változik. A H6307 sz3 (`bdb_pr-28193`) visszavonása írás nélkül kipróbálva ezt a sort adja; adatba nem került.
4. **Versszám-felismerő:** a C ágon kész (`bdb_jel/folt/atvaltas.patch`), nem írtam meg újra; a kódomra ráillik.

Bukó próbák: `test_zd1`, `test_zd2`, `test_zd3` a régi kódon buktak; az X11, az X13 és a G2 próbasora a szűkítés előtt bukott.

## Mérés
- `teszt_beolvaszto.py` 121 teszt és `teszt_minoseg.py` zöld (hat részben, párhuzamosan).
- `utomeres` (bdb_pr, sece, sece_itelet, versszam; Sefaria-archívummal) a régi és az új kódon bájtra azonos, RENDBEN.
- Eldobható klón (D:, törölve): a KI23.5 listája a C ág foltjaival az új kód tetején 9468 sor, 0 elutasított; utána a jel-lista próbája, visszajátszás egyezik, `belso_fejek` baj 0.

## A C ágnak
- `bdb_jel/folt/beolvaszt_belso_fejek.patch`: **nem alkalmazandó**, a 2. tétel váltja. `mero.patch`: tartalma már a gyűjtőágon van. A többi folt (`beolvaszt_egyenkent`, `mert_tanuk`, `atvaltas`, `cimke`) a kódomra ráillik.
- A `jelek.py`-ben is megvan az X13 hibája (8 G1 sor a listában, pl. „׳נַ֫חַלשׂ” típus: a jel a szó belsejébe kerülne): ezek nyitottba teendők.
- A címszót a `fej` sorokból a geresh nélkül olvasom; a `jelek.py` a geresnél megáll, ezért a lánc saját cseréi után a tanú a sorrendtől függhetne.

## Nem futott
Lapgen-teszt, lapgenerálás, teljes push előtti kapu, CI; PR nem nyílt. A `bdb_jel` csere-TSV-je és a H6307 visszavonása nincs beírva.

## Nyitott kérdések
1. A vak mintákat (C ág, `vak/eredmeny_jel2.tsv`) ki veszi fel az `alaki_mintak.tsv`-be, és elérik-e csoportonként és nyelvenként az 50-et? Nem ellenőriztem. Ezek nélkül a szabály semmit nem enged be.
2. A G0-t a C ág soronkénti vak ítélethez köti; az osztály a csoportmintára épül. Kell-e soronkénti kapu a G0-ra?
3. A Jahve-tanút (DT-F131z) átvettem a `jelek.py`-ből; a 4. pont csak a címszót nevezi meg. Marad?
