# A visszavett „[…]” jelek: mi menne vissza (F241-KI23.9, előkészítés, beírás nélkül)

**Vissza menne (1+3+4): 1120 csere (1182 jel); nem (2, cáfolt): 59 csere (60 jel).**

scope=1179 angol „[…]”-csere | forras=archivum/bdb_egyreteg/jel_igen_eset.py, helyi Sefaria-archívum | ts=2026-12-23

| csoport | csere | jel | a magyarban ma áll jel | nem áll | nincs magyar | az `en_jelol` ugyanoda teszi |
|---|---|---|---|---|---|---|
| 1 idegen írás áll | 125 | 128 | 118 | 7 | 0 | 125 |
| 2 folyamatos szöveg (cáfolt) | 59 | 60 | 46 | 13 | 0 | 59 |
| 3 nem illeszthető | 621 | 653 | 592 | 29 | 0 | 620 |
| 4 nincs szócikk | 374 | 401 | 362 | 12 | 0 | 374 |

A hely keresése: a Strong cikkei, a `bdb_jp_sefaria` rid-jei és a szomszédos gyökcikkek; ha ott nem dől el, az egész archívum erős (legalább négy jelű) egyezése (97 „igazolt”, 3 „cáfolt” hely így került elő).

Az `eszkozok/bdb_rokon_kieses.py` `en_jelol` szabálya a nyers szövegre futtatva 1241 jelet tesz ugyanoda (csak Arabic / Ethiopic / Syriac után jelöl).

50. szabály szerinti jelöletlen angol hely (teljes tábla): ma 1246; ha az 1+3+4 visszamegy, 61; ha mind visszamegy, 1.

Ellenőrzés a négy ismert hamis jelen: H2498 → 2. csoport; H7139 → 2. csoport; H5471 → 2. csoport; H5953 → 2. csoport.

Korlát: a besorolás gépi, a „cáfolt” a Sefaria folyamatos szövegén alapul; ha a Sefaria maga is szó nélkül, hézag nélkül hagyta ki az idegen szót, az is „cáfolt”-nak látszik. A vak minta (50 + 50) a 3. és 4. csoportból: `vak/jel_vak.tsv`.
