# F241-D20 — okonkénti számláló váz; első futás jelentése (2026-12-10)

## Mért lelet (első sor, számmal)

| ok_id | tabla_db | lap_db | összesen | állapot |
|---|---|---|---|---|
| `szotari_jel` (B18, DT445 nélkül) | 7645 | 108 | **7753** | kész |
| `pontcim` (B17) | 704 | 0 | **704** | kész (a lapokon nem mértem; ld. „Bizonytalan”) |
| `sece_homonim` (H:1200) | — | — | — | **NotImplementedError** |

A teljes TSV (6 oszlop + megjegyzés): `naplok/F241_D20_okszamlalo_elso_futas.tsv`.

A (a) és (b) mérést függetlenül is visszaszámoltam (`bontas`):
- (a) szotari_jel: `ᵐ5` 3899 + `ᵑ6` 438 + `Kt` 918 + `Qr` 927 + `Jastr` 58 + `We` 1368 + `Dy` 37 = **7645** (táblában); lapokon: `We` 92 + többi 16 = **108**. A kettő összege 7753. A `folt_kapu.szamlalok_futtatasa` ugyanazt az eredményt adja (mert=7753).
- (b) pontcim: 704 sor (ebből `utvonal='cim'` 576, a többi `-/N/-`).

## Mi kész

1. `eszkozok/hibaok_szamlalo.py` — a D20 számláló váza. Három függvény:
   - `szamol_szotari_jel`: a `forditasok.tsv` `forditas_hu` oszlopában (BDB és Thayer sorokra szűrve) és a generált lapokon (`lexikon/*.md`, `generalt_proba/**/*.md` rekurzívan) számolja a 7 szövegkritikai mintát (`ᵐ5`, `ᵑ6`, `Kt`, `Qr`, `Jastr`, `We`, `Dy`).
   - `szamol_pontcim`: a `bdb_szakasz_hu.tsv` `jelolo_nelkul` kategóriájú soraiból a `cim` vagy `-/N/-` útvonalút és üres `szoveg_hu`-t veszi.
   - `szamol_sece_homonim`: `NotImplementedError` (a SECE tábla 3 oszlopos, 8674 sor, és a homonim-alsor mintája nem azonosítható; a gazda 9 említi a H:1200-as példát, de a gépi szabály nem látható).
   - Két futtatási mód: `--ok <név>` (egy ok részletes kimenete a folt-kapu E49-hez; NotImplementedError esetén kilépési kód 1, így a kapu „a számláló nem adott számot" jelet ad); default mód (minden ok, per-ok elkapással, hogy a teljes futás befejeződjön a `naplok/*.tsv` számára).
   - Kimenet: `ok_id\ttabla_db\tlap_db\tpelda` (max 3 példa), `scope=adat+lex | forras=eszkozok/hibaok_szamlalo.py | ts=<ISO>`, és az utolsó sor a mért összeg (a folt-kapu az utolsó egész számot veszi).

2. `eszkozok/teszt_hibaok_szamlalo.py` — 9 unit-teszt szintetikus TSV-vel és lapokkal: (a) tábla-találat, (a) lap-találat, (a) nincs találat, (b) tábla-találat, (b) nincs találat, (c) NotImplementedError, és három segédfüggvény-teszt (`prov_sor`, `sor_4col`, `iras_ts`). Mind a 9 átmegy.

3. `adat/hibaokok.tsv` — 3 új sor a SEMA 2.88 séma szerint, `szamlalo` oszlopuk a fenti függvényekre mutat; a folt-kapu validációja (`ok_tablak`) üres hibát ad, és a `szamlalok_futtatasa` mindhármat lefuttatja. A (c) sor `allapot='nyitott'` és `elotte=0` (a mért érték nem ismert, a sor a szerkesztői döntésig helyőrző).

## Mi `NotImplementedError`

A SECE homonim alsor (H:1200). A `szamol_sece_homonim` függvény a teljes 8674 soros `konkordancia/SECE_H_teljes.tsv` táblát végigolvasta: 3 oszlop (Strong_padded, Strong_eredeti, Teljes_szocikk), nincs explicit „homonim" marker, nincs duplikált Strong_padded sor, és a H1200-as sor önálló, nem másol. A „homonim alsor" mintája a tábla struktúrájából nem olvasható ki.

A döntés a szerkesztőé: mit jelent pontosan a „homonim alsor" a SECE-re, és milyen szöveges jegy azonosítja géppel (vö. `MUNKAMENET.md` „A motívum határa, a negatív kritérium és új ID" → DT938). Amíg ez nem születik meg, a (c) sor `elotte=0` és a `--ok sece_homonim` kilépési kódja 1, így a CI a hiányt egyértelműen jelzi.

## Mi bizonytalan

- **(a) szotari_jel lap_db**: a „We" minta a lapokon 92-szer fordul elő, és ez a szám magasnak tűnik; valószínű, hogy a „We" mintát a lapokon a magyar „We…" szókezdetek is adják (a rövid minta miatt a számláló nem tudja megkülönböztetni a szövegkritikai „We"-t a közszövegtől). A határ tisztázása (mely lapokon milyen kontextusban kellene a „We"-t szövegkritikait jelnek tekinteni) a későbbi döntés. A többi 6 minta esetén a rövidség vagy a speciális karakter (`ᵐ5`, `ᵑ6`) miatt ez a zavar nem jellemző.
- **(b) pontcim lap_db**: a „cim" minta a lapokon túl általános (bármely szakaszcím illeszkedik rá), ezért a `szamol_pontcim` szándékosan 0-nak veszi a lap-előfordulást, és a teljes 704-es szám a táblából jön. Ha a szerkesztő a lapokon is pontosabb mintát kér (pl. „B17" horgonysztring), az újabb számlálóval pótolható.
- **(a) szotari_jel**: a 7645-ös tábla-szám és a 108-as lapszám együtt 7753 — az `adat/hibaokok.tsv` `elotte` oszlopába az összeget írtam (a folt-kapu az utolsó egész számot méri). Ha a szerkesztő külön akarja látni a tábla- és a lapszámot, a kimeneti formátum bővíthető.

## Fájlok, amiket ez a lépés érintett

- új: `eszkozok/hibaok_szamlalo.py`, `eszkozok/teszt_hibaok_szamlalo.py`, `naplok/F241_D20_okszamlalo_elso_futas.tsv`, `naplok/F241_D20_okszamlalo_jelentes.md`
- módosított: `adat/hibaokok.tsv` (3 sor hozzáadva a fejléc után)
- nem érintett: más `adat/*.tsv`, `konkordancia/*.tsv`, `lexikon/*.md`, `generalt_proba/**/*.md`, `adat/javitosor_ok.tsv` (nincs bekötött sor, amíg a javítás nem készül)

## Következő lépés (a szerkesztő döntésére vár)

A (c) SECE homonim alsor mintájának definiálása (MUNKAMENET.md „A motívum határa, a negatív kritérium és új ID" → DT938). A döntésig a `sece_homonim` sor helyőrző a `hibaokok.tsv`-ben, és a `szamlalok_futtatasa` CI-jelzésként a „nem adott számot" üzenetet adja.
