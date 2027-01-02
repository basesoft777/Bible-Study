# F241-KU28.9: a modell-ítélet mérése (a mért tanú alapja)

**Mért lelet: a két vak ellenőr 324 elfogadott sorból 323-et talált hibátlannak; a hat fajtából 6 felel meg (kodtoredek, kotojel, rovidites_jel, betucsere, szorend, egyeb).**

*proveniencia: scope=meres_kulcs.tsv 324 sora (mag=20261235) | forras=meres_ellenor_1.tsv, meres_ellenor_2.tsv, vak A/B ítélet; meres.py osszesit | ts=2026-12-30*

„Helyes”: az ellenőr szerint a javaslat hibátlan; a nem tökéletes és a nem eldönthető sor nem helyes. „Rontás”: az ellenőr a mai szöveget tartja jónak vagy jobbnak. A modell a Sefaria-részletet is látta. Emberi ellenőrzés és nyomtatott BDB nem volt.

## Fajtánként

| fajta | helyes/minta | küszöb | rontás | megfelel |
|---|---|---|---|---|
| kodtoredek | 54/54 | 90% | 0 | igen |
| kotojel | 53/54 | 90% | 0 | igen |
| rovidites_jel | 54/54 | 90% | 0 | igen |
| betucsere | 54/54 | 95% | 0 | igen |
| szorend | 54/54 | 95% | 0 | igen |
| egyeb | 54/54 | 95% | 0 | igen |

## A jegyzéksorok számpárjai

`helyes/osszes` (a megfelelő fajták mintáinak összege; külön, a teljes anyagon végzett mérés nincs): 323/324. A `fajta_*` és a `vak_*` pár a fajta fenti sora.

## Rontássorok (gépi)

rontas:	OPUS_ITELET_KODTOREDEK	54/54	0
rontas:	OPUS_ITELET_KOTOJEL	53/54	0
rontas:	OPUS_ITELET_ROVIDITES_JEL	54/54	0
rontas:	OPUS_ITELET_BETUCSERE	54/54	0
rontas:	OPUS_ITELET_SZOREND	54/54	0
rontas:	OPUS_ITELET_EGYEB	54/54	0

## A nem helyes sorok

| fajta | tétel | jelzés | Strong | ítélet | mai | javaslat | indok |
|---|---|---|---|---|---|---|---|
| kotojel | Ta1ec51bc4ca5 | L05691 | H3068 | nem tökéletes | יְהוֺֿ יָֿהוּ, | יְהוֺ־, ־יָהוּ | Az A-ban ráfe áll a kötőjel helyén, és a vessző elcsúszott; a B jelei jók, de a két alak rendje a Sefariáéhoz képest fordított. |
