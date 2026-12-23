# F241 KI23.9 — az Opus-kör 15 lelete az egyesített ágon

**Mért lelet:** a 15 leletből 2 zárult le teljesen (3., 4.), 1 részben (5.); 12 nyitott.
Alap: `cd1ebe1f3` egyesítve a gyűjtőággal (`bf3ead404`) és a mainnel (`fbdea9466`), commit `273a499ad`; saját futás, 2026-12-23. A leletek szövege: `naplok/F241_BDB_egyreteg_opus_kor_2026-12-22.md`.

| # | Lelet | Állapot | Bizonyíték | Teendő |
|---|---|---|---|---|
| 1 | H7451 szakaszai 0 hivatkozásra esnek | nyitott | `gerinc.py` `_sor_kezdetek` és `lexikon_general.py` `_bdb_sor_kezdetek` ma is a nyersben keres | stabil szakaszkulcs a versjelentés-táblában |
| 2 | E19 TypeError | nyitott | `E19SzakaszTeszt`: 12-ből 5 hiba; a zárolás megszűnt (#1378 beolvadt) | a harmadik argumentum ki |
| 3 | H6910 sz2, H8432 sz2 | **lezárt** | H6910: „אֶל־תּוֺךְ כּוּר” áll az adatban; H8432 a kötésjavításban | az ellenőr nézze újra |
| 4 | H3672 sz4, H0518 sz9 | **lezárt** | „כָּל־כִּנְרוֺת”, „וְאִם־בִּינָה” áll | a szomszédos „יָם ִכּנְַֿרוֺת” külön nyitott hely |
| 5 | Bukó tesztek, L11-lista | részben | az L11-lista a KI22.8 óta rögzített pillanatkép, a `ki16_szamlalo/teszt_adat` 58/58 zöld; a `teszt_bdb_egyreteg` 2, a `teszt_hu_illeszt` 4, a `teszt_szakasz_bemenet` 1, a `teszt_bont` 3, a `teszt_kartya` 7 bukás (az utóbbi az elavult `bdb_szakasz_hu` miatt) | újragenerálás, tesztek |
| 6 | Három javítóeszköz a nyerset írja | nyitott | kód | a gondozott táblára vagy archívumba |
| 7 | A B78 öt BDB-sora futásidejű | nyitott | H8415 (2), H8085 (2), H6340 (1) ma is a B78-ban | a KI23.7 feladata („öt javítósor”), itt nem írjuk |
| 8 | Rafés, összetapadt magyar helyek | nyitott | H4727, H4856, H6903 (4), H5203, H3026, H3678, H1121 | nyers alak, név szerint nyitott; a megjelenítés mérése |
| 9 | Nyers szöveg a kimenetben | nyitott | `lexikon_hivatkozasok.tsv`, 9 szakasztábla nélküli Strong | nem írható fájl; név szerint a jelentésbe |
| 10 | Elveszett tesztállítások | nyitott | a négy teszt szűkült | rögzített minta; a CI-bekötés másik ágé |
| 11 | `bont.py` `egyesit` csendes vesztése | nyitott | kód | hangos hiba |
| 12 | Gyakoriságszám az olvasóban | nyitott | 717 sor `gyakorisag` mezővel, a lekérdezés nem olvassa | lekérdezés |
| 13 | `forras_javitas` sorszintű; `jp_illesztes` álriasztás | nyitott | `tabla_hivatkozas_javit` a sor `eredet`-jét nézi, a tábla nyers alakját nem adja tovább | generátor |
| 14 | Csendes visszaesés a nyersre; `folt_kapu.py` | nyitott | `lekerdezesek._szakasz_szovegek` üreset ad | hangos hiba; a `folt_kapu.py` nem írható itt |
| 15 | `geresh_javit` a H5127 sz8-at elrontja | nyitott | az adat „בּוֺ ׳י”, a függvény változatlan | szabály és teszt |
