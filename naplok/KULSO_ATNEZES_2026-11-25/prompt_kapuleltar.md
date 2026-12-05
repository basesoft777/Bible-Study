Magyarul válaszolj. Független átnéző vagy. Egy kutatási projekt mindig betöltött szabályfájlját (`CLAUDE.md`) rövidíteni akarjuk; a szabály: szöveges szabályt csak akkor törlünk, ha ma MŰKÖDŐ gépi ellenőrzés (kapu) méri. Mellékelve a `CLAUDE.md`, a projekt ellenőrző kódja (`eszkozok/ellenorzes/`, `eszkozok/ellenoriz.py`, `eszkozok/push_elott.py`, `eszkozok/feladatok.py`) és a GitHub Actions munkafolyamatai (`.github/workflows/`).

Feladat: a `CLAUDE.md` minden önálló szabályára (egy szabály = egy mérhető előírás) állapítsd meg, van-e ma kapuja.

Kimenet: kizárólag egy Markdown-táblázat, utána legfeljebb 8 sor összegzés:
| szabály (rövid, a CLAUDE.md szakaszával) | kapu van? (igen / részben / nincs) | hol (fájl:függvény vagy szabálykód, pl. E27; és hogy CI-ben fut-e, vagy csak helyben / push előtt) | mit mér pontosan, és mit NEM | bizonyíték (1 idézett sor vagy hívási lánc) |

Szabályok: csak a mellékelt kódban látott kaput írd; ha a kód létezik, de nem fut CI-ben vagy push előtt, írd ki („csak kézi”). Ha egy szabály tartalmi (ítéletet kíván, pl. motívumhatár), írd: „tartalmi, kapu nem mérheti”. Ne találj ki fájlt, függvényt, szabálykódot.
