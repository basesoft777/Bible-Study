# BDB egyréteg — 4. átadó (a 3. utód gazda, claude-opus-5-6, 2026-12-22)

Ág `claude/f241-bdb-egyreteg`, munkafa `D:\Claude\Bible-Study\zen-goldstine-19fc7b`. A brief 1–2. lépése kész; a 3–5. lépés a kapitány döntése szerint az egységes tervre vár.

## Tételes listák (bármelyik úton felhasználhatók; oszlopok: strong, szakasz, nyelv, osztaly, regi, uj, tanu)
- `naplok/BDB_BEOLVASZTAS_3_2026-12-22.tsv`: a megváltoztatott kötések, kötésenként egy sor (több kötésű futam többször áll). A `regi` a `0f45c235b` alakja.
- `naplok/BDB_MAQQEF_IGAZOLT_2026-12-22.tsv`: a megtartott kötések a tanújukkal.
- `naplok/BDB_MAQQEF_MARADEK_2026-12-22.tsv`: nyers alakra visszaállított, nyitott kötések (más oszloprend: nyelv, strong, hely, visszaallitott_alak, elvetett_kotes, ok).
- Szkriptek: `archivum/bdb_egyreteg/beolvaszt_maqqef_javit.py`, majd `beolvaszt_maqqef_kezi.py` (az átolvasás igazításai).

## Számok (előfordulás, angol / magyar)
Megtartva: saját cikk 3661/4315, idézett vers 393/474, a TAHOT-ban máshol pontosan így kötve 56/64, kézzel 8/12.
Javítva: Sefaria-rend 74/86, szóköz 46/53, kézi hely 5/5, betűcsere 5/6. Visszaállítva (nyitott): 87/107.

## Tudnivaló a folytatónak
- `adat/bdb_szakasz_hu.tsv`, `adat/bdb_vers_jelentes.tsv` és az L11-lista a régi szövegből készült: újragenerálandó.
- `teszt_bdb_egyreteg` 12-ből 1 bukik: a „מִפֶּה־אֶל־” alakot várja; az adat most „מִפֶּה אֶל־פֶּה” (Ezsd 9:11, TAHOT). Az elvárt érték avult el; nem írtam át.
- `ki16_szamlalo/teszt_adat` 31-ből 4 bukik (előtte 1): az L11-lista hash-e elavult, az újragenerálás rendezi; utána újramérendő.
- A visszaállított kötések nagy része valószínűleg helyes (tulajdonnév, a szócikk nincs meg a gépen lévő Sefariában). Hiányzik a tanú, ezért a szöveg ott egybeírt rafés alak.
- Szomszédos, nem javított hibák: H3672 sz4 „יָם ִכּנְַֿרוֺת”; H2015 sz6 „יֲמֹרָה” (helyesen עֲמֹרָה); a közelítő egyezéssel megtartott kötések (123/143) egy részében betűhiba áll (pl. „מִצִּגִּים”).
- 412 megtartott kötés olyan futamban áll, amelynek a szórendje a Sefariában más: a kötés jó, a futam rendje a régi szórend-maradék (4445) része.
- Az idézett vers alapján szóközre cserélt 42/48 helyen a nyers rafe maqqéfet jelzett, a héber Biblia versében viszont szóköz áll; a vers alakját vettem át.
