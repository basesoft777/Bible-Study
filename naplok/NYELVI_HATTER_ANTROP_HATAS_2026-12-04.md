# A nyelvi háttér kétforrású szerepének hatása az ANTROP-001-re (DT-F241w) — 2026-12-04

**Lelet: az ANTROP-001 4 szavából 2-nél (a két héber: H2416, H5315) ma hiányzik a lapról a szó eredete, pontosan a tehóm mintájára; a 2 görögnél (G4151, G5590) megvan, a Thayer fejéből. A kétforrású szerep a lapon 2 új származtatássort és 3 forráshallgatás-jelölést hoz.**

*Mérte: az integrátor (local_84458fe9, `claude-opus-5-5`), a szerkesztő kérésére („igy legyen , de mérjük be milyen hatással lehet az antropra”).*
*scope=ANTROP-001 Strongjai (G4151, G5590, H2416, H5315; `naplok/F123_adat_ANTROP-001_szerepkinalat.tsv`) × `konkordancia/Strong_szotar.tsv`, `BDB_teljes_unabridged.tsv`, `BDB_etimologia_kezi_hatarok.tsv`, `Thayer_teljes.tsv`, `LSJ_teljes.tsv` | forras=grep a Strong-kulcsra; a lap: `lexikon/ANTROP-001_TUDOMANYOS.md`, a forrás: `motivumok/ANTROP-001.md` | ts=2026-12-04*

| Strong | szó | Strong-származtatás | BDB (héber) / Thayer (görög) | LSJ | a mai lapon | a kétforrású szereppel |
|---|---|---|---|---|---|---|
| G4151 | πνεῦμα | ← πνέω (G4154) | Thayer: (πνέω) | (πνέω) | megvan (331. sor, a Thayer fejéből) | változatlan tartalom, + Strong-forrásjelölés; a három forrás egyezik |
| G5590 | ψυχή | ← ψύχω (G5594) | Thayer: (ψύχω, lélegezni, fújni) | nem ad eredetet | megvan (423. sor, a Thayer fejéből) | + Strong-forrásjelölés; az LSJ hallgatása jelölve |
| H2416 | חַי | ← H2421 | a fejsor nem ad gyököt; **a BDB-sorrend szerint a חָיָה (H2421) alatt áll: egyezik** (`naplok/BDB_GYOKFEJLEC_ELLENORZES_2026-12-04.md`) | — | **nincs** (a 613. és a 836–840. sor gyök nélkül; 0 találat: H2421, חָיָה) | **új sor:** a H2421-ből (Strong); a BDB-kivonat hallgatása jelölve |
| H5315 | נֶפֶשׁ | ← H5314 | a fejsor nem ad gyököt; **a BDB gyökfejléce: √ נפשׁ, a נָפַשׁ ige „denominative”: közös gyök, fordított irány** | — | **nincs** (a 700. és a 842. sor gyök nélkül; 0 találat: H5314, נָפַשׁ) | **új sor:** a H5314-ből (Strong); a BDB-kivonat hallgatása jelölve |

## Két megjegyzés a végrehajtáshoz

1. **Ellenőrizve (a szerkesztő: „ellenőrizzük”): a „BDB hallgat” a mi kivonatunk tulajdonsága, nem a BDB-é** (`naplok/BDB_GYOKFEJLEC_ELLENORZES_2026-12-04.md`; az eredeti feltevés:) A `BDB_teljes_unabridged.tsv` Strong-szócikkenként tárolja a BDB-t; a BDB gyök szerinti fejléce (a √-szócikk, amely alá a szó tartozik) nincs a táblában. Hogy a nyomtatott BDB ad-e gyököt e szavaknál (és a tehómnál), azt a repó adata nem mondja meg. Ezért a lapon a jelölés ne „a BDB nem ad gyököt” legyen, hanem „a BDB-szócikk (a repó kivonata) nem nevez meg gyököt”, amíg a gyökfejléc nincs adatként; ez a végrehajtó PR kérdése, nem új mérés.
2. **Az ANTROP-001 előről íródik** (DT-F241rt): a szókészlete változhat. A mérés a mai négy szóra szól; az előről írt cikk szavaira a kapu (DT-F241w (c)) méri ugyanezt.
