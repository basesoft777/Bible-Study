- **N-F241uvk** — (F214, 2026-12-29) **nyolc összevont Károli-vers mellett a Berean (BSB) csak a vers egyik felét adja, és az olvasó ezt nem jelzi.** A Károli ezekben két verset von össze; az adatbázisba csak az egyik BSB-vers kerül, a másikat a tartalmi őr (`bsb_bizonytalan`) kihagyja. Az olvasó így félrevezet: a fél angol vers teljesnek látszik. Hat eset régi, kettő (Jób 36:33, Ézs 64:1) a #1553-mal jelenik meg; előtte ott nem volt angol szöveg.

  | Károli-vers | megvan | hiányzik | a hiányzó rész |
  |---|---|---|---|
  | 4Móz 29:39 | Num.29.39 | Num.30.1 | a vers vége: Mózes elmondja Izráel fiainak, amit az Úr parancsolt |
  | Jób 16:22 | Job.16.22 | Job.17.1 | a vers vége: „Lelkem meghanyatlott, napjaim elfogynak, vár rám a sír” |
  | Jób 36:33 | Job.37.1 | Job.36.33 | a vers eleje: a dörgés és a közeledő vihar |
  | Péld 11:31 | Pro.11.31 | Pro.12.1 | a vers vége: „A ki szereti a dorgálást, szereti a tudományt…” |
  | Préd 2:26 | Ecc.2.26 | Ecc.2.25 | a vers eleje: „Mert kicsoda ehetnék és élhetne gyönyörűségére rajtam kivül?” |
  | Ézs 9:20 | Isa.9.20 | Isa.9.19 | a vers eleje: „Jobbkézre vág és megéhezik…”, „karjoknak húsát eszik” |
  | Ézs 64:1 | Isa.64.2 | Isa.64.1 | a vers eleje: „Oh, vajha megszakasztanád az egeket…” |
  | Hós 1:11 | Hos.1.11 | Hos.2.1 | a vers vége: „Mondjátok atyátokfiainak: Ammi!…” |

  Mind a nyolc hiányzó fél megvan a `konkordancia/BSB_Strongs.tsv`-ben. Két lehetséges megoldás:
  - **(a) A két fél összevonása a Károli-vers mellé: adatjavítás**, az adatbázis tartalma teljes lesz. A forrásfájl nem változik; a két fél összetartozását adatként kell megadni, és az építő (`eszkozok/sqlite_epit.py`) ezt olvassa. Az őrt nem lazítja, ha a két fél együttes Strong-halmazát méri a Károli-vershez; ezt mérni kell. A `sqlite_epit.py` lapbemenet, tehát E56-újraméréssel és adatbázis-cserével jár. Mellékhaszon: a Num.30.1 helyre kerülésével megszűnik a 4Móz 30:1 ütközése, amely ma a jól illő Num.30.2-t is kizárja.
  - **(b) Rövid jelzés az olvasóban** („a Berean itt a versnek csak egy részét adja”): **olvasó-kód** (`eszkozok/olvaso_szerver/`). A hiányzó angol szöveg továbbra sem jelenik meg.

  Állapot: a szerkesztő döntésére vár (a kapitány a két lap kiadása után teszi elé); munka addig nem indul. *(proveniencia: scope=`bsb` tábla (a 25d6fa214 próbaépítése), BSB_Strongs.tsv, Karoli_1908.tsv | forras=sqlite-lekérdezés; a hiányzó rész megnevezése a szövegek összeolvasásából (manual) | ts=2026-12-29)*
