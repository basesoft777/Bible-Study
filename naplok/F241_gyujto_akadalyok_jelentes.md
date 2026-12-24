# F241 — a gyűjtőág teljes kapujának akadályai (jelentés)

**Mért lelet:** mindkét ismert akadály javítva (1 elavult teszt, 1 csendes nulla); a megszűnő táblát kereső többi vizsgált mérő közül csendes nullát 0 ad. A 15 kérdésből 4 technikai, 9 tartalmi, 2 fenntartott (`naplok/ELSZAMOLAS_meres/VALASZJAVASLAT.md`).

*Végrehajtó: claude-opus-5-6. Ág: `claude/f241-gyujto-akadalyok`, a `claude/f241-egyadat-gyujto` 140f5d1f2 fejéről. Alap: a szerkesztő, 2026-12-23: „Igen”. ts=2026-12-23.*

## 1. Elavult teszt

A `teszt_sqlite_epit.py` `test_11_res_forras_egyezes` nem befagyasztott motívumot keresett, de mind a 9 befagyasztott, ezért `StopIteration` hibával leállt (80 tesztből 1 hiba). Most egy nem létező motívum kilenc réssorával és ideiglenes lapjával mér: egyező lapra RENDBEN, egy átírt mondatra pontosan egy SÉRTÉS. Próbasértés: ha a tartalmi összevetést kiiktatom, a teszt bukik.

**A 11. szabály élesben ma tartalmi egyezést nem mér.** Az `ellenoriz.py` a befagyasztott motívumot kihagyja, és ma mind a 9 az. A RENDBEN csak a réslista teljességét jelenti. A szabályhoz nem nyúltam; az első feloldott motívumnál újra mér.

## 2. Csendes nullák

**Javítva:** az elszámolás `Kornyezet.tabla()` függvénye a hiányzó fájlt üres listának vette. Most a hiányzó, az üres és a csak fejléces kötelező tábla is hibával áll meg, a tábla nevével. Két név szerinti kivétel van: a megszűnt `adat/bdb_forras_javitas.tsv` hiányozhat, ha mindkét utódja adatsorral áll (kiírt `JELZÉS` sorral; a lista egy helyen, a `folt_kapu.py`-ban áll), és az `adat/sece_javitas.tsv` állhat csak fejléccel (a KI23.2 a javításokat az adatba írta). Ugyanitt a jelentés 11. kérdése a hiányzó igehely-tanú táblára 0-t írt volna; ez is hiba lett.

**Mérve, a táblát a munkafából ideiglenesen kivéve:**

`scope=a megszűnő táblát kereső mérők, táblával és tábla nélkül | forras=eszkozok/adatmero/adatmero.py --ok, eszkozok/illesztes/leltar.py --ertek lapgen_pelda, eszkozok/ki16_szamlalo/adat.py epit_l11 | ts=2026-12-23`

| mérő | táblával | tábla nélkül | csendes nulla |
|---|---|---|---|
| adatmérő L11-SORREND | 9173 | megáll, a fájl nevével | nem |
| adatmérő L12-BETUCSERE | elavult (3-as kód) | megáll, a fájl nevével | nem |
| adatmérő HEBER-SORREND-MAGYAR-ATRENDEZ | 0 | megáll, a fájl nevével | nem |
| adatmérő BDB-GLOSSZA-ELSO-ALANY | 31 | megáll, a fájl nevével | nem |
| adatmérő BDB-ROVIDITES-NYERS, BDB-ZAROJEL, HU-ILLESZT-SZEMELYJEL | 0, 519, 0 | ugyanaz | nem |
| illesztési leltár (`lapgen_pelda`); a mintái rögzített H7451-részletek | 1366 | 1366 | nem |
| `ki16_szamlalo/adat.py`, L11-lista építése | 8349 kulcs | megáll, a fájl nevével | nem |

Ezekhez ezért nem nyúltam. A tábla hiányát ma elnéző többi hely (`ellenoriz.py` 13. és 26. szabálya, az E19, a `bdb_rovidites.py`, a `bdb_jelolt/bont.py`) a `claude/f241-ki23-9-bdb` ágon már nem hivatkozik a táblára.

## 3. Ami a gyűjtőágon nyitva marad

A kapitánynak jelentve, itt nem javítva.

1. **A KI23.9 merge-e után két mérő megáll:** az adatmérő (négy ok és a tesztje) és a `ki16_szamlalo` L11-lista építése a tesztjével. A hiba hangos, de egyik fájl sincs a KI23.9 írható körében. Dönteni kell, mit mérjen az L11 a tábla nélkül.
2. **Az adatmérő tesztje már ma piros a gyűjtőágon** (26 bukás). A versmegfeleltetés változott, és a BDB-szabálytáblák nem készültek újra (`eszkozok/tanu/bdb_szabaly.py --ir`); a `VERSSZAM-MT-HIANY` ok pedig nincs az adatmérő regiszterében. A teljes kapunak ez a teszt nem lépése.
3. **Az elszámolás tesztje már ma piros a gyűjtőágon** (4 bukás, a javítás előtt és után név szerint ugyanaz a négy): 20 új jelölt fájl nincs a jegyzékben, és a tárolt sorok elavultak (601 eltérés; a javítókör régi-hely szabálya után 611). A D83 szerint a teszt a KI23.5 előtt fut, addig frissítendő.
4. **A `ki16_szamlalo/teszt_adat.py` egyik tesztje Windowson bukik**, ha a repó és az ideiglenes mappa más meghajtón áll. A gyűjtőágtól független.

## 4. Javítókör (a független ellenőr 7 eltérése)

*Végrehajtó: claude-sonnet-5-6, ts=2026-12-23. Tételenként: `naplok/F241_1494_ellenorzes.md`, „Javítókör”.* Az elszámolásban 3 sor került a „hiányzó”-ból a „kimaradt: nem hiba” osztályba (hiányzó 7846 → 7843, kimaradt 28 452 → 28 455), és 7 korábbi olvasatuk „felülírta” helyett „ellentmondás” (530 → 537). A `VALASZJAVASLAT.md` most döntés.
