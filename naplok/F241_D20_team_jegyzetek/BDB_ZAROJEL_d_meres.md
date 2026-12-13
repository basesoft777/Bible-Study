# BDB-ZAROJEL (d): az utalásjeles álpozitív a `zarojel_hibak`-ban

**Lelet:** a BDB-ZAROJEL a teljes adaton **598 → 525** (−73). *Proveniencia: scope=`python eszkozok/folt_szamlalo.py --ok BDB-ZAROJEL`, teljes adat (adat/bdb_szakasz_hu.tsv, a B78 cseréivel), előtte és utána | forras=a számláló kimenete; a kikerülők összevetése az angollal: adat/bdb_szakaszok.tsv | ts=2026-12-12.*

## A szabály (`eszkozok/lapgen/bemenet/szotar_javitas.py`)

- `utalasjelek(szoveg)` azokat a „)” jeleket adja vissza, amelyek a Kautzsch- vagy Marti-féle nyelvtani utalás pont- vagy alpontjelei. Két alakjuk van:
  - betűjel: „b)”, „8b)”, „β)”;
  - szám, amelyet „)” vagy betűjel követ: „7))”, „1) a)”.
- A jelnek „K^§”, „M^§” (vagy „(§”, „?^§”) után induló láncban kell állnia. A lánc csak számokból, egybetűs jelekből, írásjelekből, „Beisp.”-ből és „Anm.”-ből áll, legfeljebb 40 karakter.
- A Gesenius-, Driver-, Stade-, Olshausen- és Ewald-utalás „)”-je valódi zárójel („Ges^§ 67v)”, „Dr^§ 141, 142)”): ezek nem jelek.
- `zarojel_hibak` csak akkor ad üres eredményt egy páratlan szövegre, ha a jelek **mindegyikét** kihagyva a zárójelek párban állnak. Ha a jelek kihagyása után is páratlan, az eredeti hibalista marad, így valódi hibát a szabály nem takar el. Páros szövegen a kimenet változatlan.
- A lapgen nyersjel-kapuja (`nyersjel_hibak`), a számláló (`folt_szamlalo.ok_bdb_zarojel`), a `nyersjel_meres.py` és a `nyersjel_zarojel.py` ugyanezt a függvényt hívja, ezért mindegyik egyformán mér.

## Ellenőrzés

- A 73 kikerülő Strong mindegyikének jelét kontextussal átnéztem (scratchpad `utana_lista.txt`); mind Kautzsch- vagy Marti-utalás.
- 69 Strongnál a magyar és az angol zárójelszám azonos: a jel a BDB nyomtatott alakja.
- 4 Strongnál a két zárójelszám eltér; ezeket szakaszonként néztem meg:
  - H2399: egy teljes pár veszett el („(miért panaszkodik)”);
  - H5074: a magyar „(מִן)” a forrás elveszett zárójelét pótolja;
  - H5181: a „(were)” pár elmaradt;
  - H7760: szakaszhatár-eltolódás.
  Egyik sem páratlan zárójel.
- A C_zarojel (d) 4 kétes Strongja közül a H4955 („vö. √ 2a)”, nincs §-lánc) és a H6789 hibaként marad.
- A Thayer-szócikkeken a változás 0.
- A C_zarojel 61-es száma más (§-lánc nélküli) mintával készült, és a listája nem maradt meg; a 61 és a 73 közti eltérést ezért nem tudom tételesen magyarázni.
- Elvetett változat: ha bármely §-lánc (a Gesenius-, Driver- és Stade-féle is) jelet adhatna, 74 Strong kerülne ki. Ebben valódi zárójelek is jelnek számítanának („(Ges^§ 67v)”, „(Dr^§ 141, 142)”, „(Ges^§ 87e)”), és így valódi hibát takarna el.
