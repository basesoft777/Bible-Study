### M1. Meleg lapelőállítás (folyamaton belül, lap-LRU kiürítve, n=7 kérés/lap), ms

| lap | URL | valódi teljes (median / p95 / max) | db | python | render | flask | lekérdezés (db) | sor | LRU-találat | 304 | válasz (B) | gzip (B) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Károli-fejezet | `/1Moz/1` | 79 / 124 / 124 | 32 (40%) | 35 (44%) | 12 (15%) | 0.9 (1%) | 17 | 4234 | 0.5 | 0.6 | 91076 | 13530 |
| Károli-fejezet | `/1Moz/3` | 85 / 116 / 116 | 36 (44%) | 34 (42%) | 11 (13%) | 1.0 (1%) | 20 | 4088 | 0.5 | 0.3 | 81338 | 13397 |
| Károli-fejezet | `/Zsolt/23` | 52 / 62 / 62 | 35 (66%) | 11 (20%) | 6.5 (12%) | 0.9 (2%) | 19 | 1270 | 0.4 | 0.3 | 53420 | 10264 |
| Károli-fejezet (a leghosszabb) | `/Zsolt/119` | 273 / 333 / 333 | 110 (43%) | 111 (44%) | 31 (12%) | 1.4 (1%) | 29 | 12565 | 0.6 | 0.4 | 210469 | 27584 |
| Károli-fejezet | `/Ez/1` | 91 / 100 / 100 | 42 (49%) | 33 (38%) | 10 (11%) | 0.8 (1%) | 20 | 4599 | 0.5 | 0.3 | 88724 | 13567 |
| Károli-fejezet (ÚSZ) | `/Rom/8` | 25 / 26 / 26 | 5.5 (22%) | 7.9 (32%) | 11 (43%) | 0.8 (3%) | 12 | 1682 | 0.4 | 0.3 | 93033 | 14584 |
| szó-lap héber (gyakori) | `/szo/H0430` | 275 / 430 / 430 | 143 (48%) | 146 (50%) | 4.3 (1%) | 1.3 (0%) | 48 | 8564 | 0.5 | 0.5 | 192100 | 42495 |
| szó-lap héber (közepes) | `/szo/H1254` | 103 / 267 / 267 | 76 (70%) | 29 (27%) | 3.3 (3%) | 0.8 (1%) | 48 | 396 | 0.5 | 0.4 | 50207 | 11005 |
| szó-lap héber (ritkább) | `/szo/H0216` | 126 / 155 / 155 | 90 (71%) | 31 (25%) | 4.0 (3%) | 0.9 (1%) | 51 | 551 | 0.5 | 0.3 | 48416 | 10303 |
| szó-lap görög | `/szo/G3056` | 113 / 122 / 122 | 80 (75%) | 22 (20%) | 3.5 (3%) | 0.9 (1%) | 49 | 1230 | 0.4 | 0.3 | 134260 | 39456 |
| szó-lap görög | `/szo/G0026` | 92 / 105 / 105 | 79 (83%) | 12 (12%) | 3.5 (4%) | 0.7 (1%) | 49 | 517 | 0.3 | 0.3 | 51030 | 14649 |
| motívumcikk / tanulmány | `/tanulmany/1Moz_1v1` | 13 / 15 / 15 | 0.3 (2%) | 11 (80%) | 1.7 (12%) | 0.8 (6%) | 3 | 3 | 0.4 | 0.4 | 36242 | 12955 |
| motívumcikk / tanulmány | `/tanulmany/1Moz_1v2-2v3` | 20 / 21 / 21 | 0.3 (2%) | 16 (83%) | 2.0 (11%) | 0.9 (5%) | 3 | 3 | 0.4 | 0.3 | 61796 | 20248 |
| keresés: magyar szó | `/kereses?szo=szeretet` | 13 / 16 / 16 | 1.9 (16%) | 7.2 (58%) | 2.4 (19%) | 0.8 (7%) | 7 | 1103 | 0.4 | 0.3 | 20897 | 7496 |
| keresés: magyar szó (gyakori) | `/kereses?szo=Isten` | 38 / 43 / 43 | 15 (40%) | 19 (51%) | 2.8 (7%) | 0.9 (2%) | 8 | 7878 | 0.4 | 0.4 | 23011 | 7251 |
| keresés: Strong | `/kereses?strong=H0430` | 30 / 35 / 35 | 16 (50%) | 14 (42%) | 2.1 (6%) | 0.8 (2%) | 7 | 4518 | 0.4 | 0.4 | 20020 | 6460 |
| keresés: frázis | `/kereses?frazis=Isten+szeretete` | 6.9 / 8.4 / 8.4 | 1.6 (24%) | 2.5 (38%) | 1.8 (27%) | 0.7 (11%) | 3 | 95 | 0.4 | 0.4 | 9323 | 3651 |
| keresés: héber | `/kereses?heber=%D7%91%D7%A8%D7%90%D7%A9%D7%99%D7%AA` | 8.9 / 13 / 13 | 2.5 (28%) | 3.6 (41%) | 1.9 (22%) | 0.8 (9%) | 7 | 1412 | 0.5 | 0.4 | 10680 | 4013 |
| töredék /r/szo | `/r/szo/H0430` | 234 / 238 / 238 | 119 (50%) | 117 (49%) | 0.3 (0%) | 0.9 (0%) | 48 | 8564 | 0.5 | 0.3 | 188048 | 40667 |
| töredék /r/vers | `/r/vers/1Moz/1/1` | 125 / 143 / 143 | 114 (91%) | 11 (9%) | 0.2 (0%) | 0.8 (1%) | 38 | 1763 | 0.3 | 0.4 | 47250 | 7842 |

### M2. Hideg (friss folyamat, kiürített OS-gyorsítótár; n=5), s

| lap | változat | teljes (median / min–max) | db | python | render | flask | lekérdezés | indulás: import + létrehozás | előmelegítés vége |
|---|---|---|---|---|---|---|---|---|---|
| fej_1Moz1 | első kérés a folyamat indulása után, elomelegit=0 | 13.10 / 9.48–19.33 | 11.70 | 0.33 | 0.04 | 0.59 | 22 | 10.25 | — |
| fej_Zsolt119 | első kérés a folyamat indulása után, elomelegit=0 | 11.41 / 5.31–21.07 | 10.58 | 0.30 | 0.05 | 0.41 | 34 | 6.00 | — |
| szo_H0430 | első kérés a folyamat indulása után, elomelegit=0 | 14.35 / 10.09–36.15 | 8.98 | 2.30 | 0.05 | 0.43 | 48 | 7.27 | — |
| szo_G3056 | első kérés a folyamat indulása után, elomelegit=0 | 6.54 / 3.06–11.39 | 6.17 | 0.09 | 0.04 | 0.25 | 49 | 4.71 | — |
| mot_1Moz1v1 | első kérés a folyamat indulása után, elomelegit=0 | 0.67 / 0.44–1.07 | 0.31 | 0.13 | 0.03 | 0.22 | 4 | 3.77 | — |
| ker_szo | első kérés a folyamat indulása után, elomelegit=0 | 4.92 / 2.27–9.96 | 4.64 | 0.06 | 0.03 | 0.24 | 7 | 3.35 | — |
| ker_frazis | első kérés a folyamat indulása után, elomelegit=0 | 0.80 / 0.75–0.98 | 0.50 | 0.04 | 0.03 | 0.21 | 3 | 3.33 | — |
| fej_1Moz1 | új lap bemelegedett folyamatban, elomelegit=0 | 1.22 / 0.82–5.17 | 1.17 | 0.04 | 0.01 | 0.00 | 17 | 4.35 | — |
| fej_Zsolt119 | új lap bemelegedett folyamatban, elomelegit=0 | 2.81 / 1.14–4.86 | 2.70 | 0.08 | 0.03 | 0.00 | 29 | 3.87 | — |
| szo_H0430 | új lap bemelegedett folyamatban, elomelegit=0 | 9.07 / 5.28–10.31 | 8.94 | 0.14 | 0.01 | 0.00 | 48 | 3.54 | — |
| szo_G3056 | új lap bemelegedett folyamatban, elomelegit=0 | 9.71 / 8.19–13.13 | 9.66 | 0.04 | 0.01 | 0.00 | 49 | 2.97 | — |
| mot_1Moz1v1 | új lap bemelegedett folyamatban, elomelegit=0 | 0.20 / 0.18–0.74 | 0.11 | 0.09 | 0.00 | 0.00 | 4 | 3.04 | — |
| ker_szo | új lap bemelegedett folyamatban, elomelegit=0 | 0.09 / 0.08–0.21 | 0.07 | 0.01 | 0.00 | 0.00 | 7 | 6.69 | — |
| ker_frazis | új lap bemelegedett folyamatban, elomelegit=0 | 0.19 / 0.17–0.57 | 0.18 | 0.00 | 0.00 | 0.00 | 3 | 3.87 | — |
| fej_Zsolt119 | első kérés a folyamat indulása után, elomelegit=1 | 3.07 / 1.74–7.74 | 2.90 | 0.11 | 0.03 | 0.00 | 29 | 4.12 | 9.65 |

A hideg első kérés leglassabb lekérdezései (a futások közül az elsőé):

- `fej_1Moz1`: SELECT strong, teljes_szocikk FROM bdb WHERE strong IN (?,?,?,?,?,?,?,… 3.67 s (92 sor); SELECT DISTINCT v.konyv, v.fejezet FROM vers v WHERE EXISTS (SELECT 1 … 3.45 s (929 sor); SELECT strong, szofaj FROM strong_szotar WHERE strong IN (?,?,?,?,?,?,… 1.70 s (110 sor)
- `fej_Zsolt119`: SELECT strong, teljes_szocikk FROM bdb WHERE strong IN (?,?,?,?,?,?,?,… 2.67 s (315 sor); SELECT DISTINCT v.konyv, v.fejezet FROM vers v WHERE EXISTS (SELECT 1 … 1.54 s (929 sor); SELECT tk.igehely, tk.sorszam, tk.szo, tp.er_sorszam, tp.er_szo, tp.st… 1.08 s (2467 sor)
- `szo_H0430`: SELECT igehely, lxx_strong FROM token_macula WHERE strong=? ORDER BY i… 3.68 s (2601 sor); SELECT hu_szo, bizonyossag FROM token_par WHERE strong=?… 2.16 s (2624 sor); SELECT COUNT(*), COUNT(DISTINCT substr(igehely, 1, instr(igehely, ' ')… 0.34 s (1 sor)
- `szo_G3056`: SELECT hu_szo, bizonyossag FROM token_par WHERE strong=?… 4.51 s (328 sor); SELECT COUNT(*), COUNT(DISTINCT substr(igehely, 1, instr(igehely, ' ')… 0.94 s (1 sor); SELECT COUNT(*) FROM token_strong s JOIN token_eredeti e ON e.igehely=… 0.50 s (1 sor)
- `mot_1Moz1v1`: SELECT szoveg FROM tanulmany_szoveg WHERE tanulmany_id=?… 0.24 s (1 sor); SELECT tanulmany_id, tipus, cim, tartomany, fajl FROM tanulmany WHERE … 0.13 s (1 sor); SELECT kezdo, veg FROM tanulmany_tartomany WHERE tanulmany_id=? ORDER … 0.10 s (1 sor)
- `ker_szo`: SELECT igehely, sorszam, szo FROM token_karoli WHERE oldal='hu' AND ig… 3.09 s (885 sor); SELECT strong, COUNT(*) FROM token_par WHERE hu_szo_kis=? GROUP BY str… 1.60 s (9 sor); SELECT igehely, sorrend, karoli_szoveg FROM vers WHERE igehely IN (?,?… 0.88 s (50 sor)
- `ker_frazis`: SELECT a.igehely, a.sorszam FROM token_karoli a JOIN token_karoli b ON… 0.24 s (4 sor); SELECT igehely, sorszam, szo FROM token_karoli WHERE oldal='hu' AND ig… 0.21 s (87 sor); SELECT igehely, sorrend, karoli_szoveg FROM vers WHERE igehely IN (?,?… 0.03 s (4 sor)

### M3. HTTP (gunicorn gthread 1×4, loopback, új kapcsolat/kérés), ms; az indulás a `/statusz` első válaszáig: 4.3 s

| lap | 1. kérés teljes (X-Cache) | LRU-találat: TTFB median | teljes median | p95 | válasz (B) | gzip (B) | letöltés-többlet (teljes−TTFB) |
|---|---|---|---|---|---|---|---|
| fej_1Moz1 | 201 (MISS) | 2.1 | 16 | 34 | 91076 | 13530 | 0.1 |
| fej_1Moz3 | 82 (MISS) | 5.9 | 5.9 | 29 | 81338 | 13397 | 0.1 |
| fej_Zsolt23 | 47 (MISS) | 1.5 | 1.6 | 1.7 | 53420 | 10264 | 0.0 |
| fej_Zsolt119 | 274 (MISS) | 1.6 | 1.8 | 3.1 | 210469 | 27584 | 0.2 |
| fej_Ez1 | 91 (MISS) | 2.2 | 2.3 | 18 | 88724 | 13567 | 0.1 |
| fej_Rom8 | 24 (MISS) | 2.0 | 2.0 | 13 | 93033 | 14584 | 0.1 |
| szo_H0430 | 242 (MISS) | 2.2 | 2.4 | 2.7 | 192100 | 42495 | 0.2 |
| szo_H1254 | 123 (MISS) | 2.1 | 2.2 | 2.7 | 50207 | 11005 | 0.1 |
| szo_H0216 | 117 (MISS) | 1.9 | 1.9 | 2.9 | 48416 | 10303 | 0.0 |
| szo_G3056 | 99 (MISS) | 2.0 | 2.1 | 2.5 | 134260 | 39456 | 0.1 |
| szo_G0026 | 98 (MISS) | 1.6 | 1.6 | 2.0 | 51030 | 14649 | 0.0 |
| mot_1Moz1v1 | 121 (MISS) | 1.5 | 1.6 | 2.0 | 36242 | 12955 | 0.0 |
| mot_1Moz1v2 | 17 (MISS) | 1.7 | 1.8 | 2.5 | 61796 | 20248 | 0.0 |
| ker_szo | 14 (MISS) | 1.6 | 1.7 | 9.3 | 20897 | 7496 | 0.0 |
| ker_szo2 | 29 (MISS) | 1.5 | 1.6 | 2.3 | 23011 | 7251 | 0.0 |
| ker_strong | 28 (MISS) | 1.9 | 1.9 | 10 | 20020 | 6460 | 0.0 |
| ker_frazis | 6.8 (MISS) | 1.6 | 1.7 | 2.4 | 9323 | 3651 | 0.0 |
| ker_heber | 10 (MISS) | 1.9 | 1.9 | 8.3 | 10680 | 4013 | 0.0 |
| frag_szo | 253 (MISS) | 2.4 | 2.5 | 31 | 188048 | 40667 | 0.1 |
| frag_vers | 161 (MISS) | 1.8 | 1.9 | 2.6 | 47250 | 7842 | 0.0 |

Statikus erőforrások (az első oldalon hivatkozottak):

| erőforrás | B | gzip B | teljes median (ms) | Cache-Control |
|---|---|---|---|---|
| `/arculat.css?v=cb26d634e004c8b8` | 4750 | 1501 | 1.6 | public, max-age=31536000, immutable |
| `/statikus/fonts.css` | 9208 | 793 | 7.0 | no-cache |
| `/statikus/olvaso.css` | 58109 | 12976 | 7.4 | no-cache |
| `/statikus/olvaso.js` | 39969 | 11365 | 7.1 | no-cache |
| `/statikus/tema.js` | 1054 | 644 | 6.9 | no-cache |

### M4. A 10 leglassabb lekérdezés (meleg, egy kérésben; a lekérdezés teljes ideje az execute + a sorok olvasása)

| # | idő (ms) | sor | hívás / oldalak | SQL (rövidítve) | terv |
|---|---|---|---|---|---|
| 1 | 97 | 8 | 1 / frag_vers | `SELECT DISTINCT r.strong, r.lexid, j.domen, j.definicio_rovid, j.glosszak FROM ubs_dbh_referenciak r JOIN ubs_dbh_jelentesek j ON j.lexid=r.lexid WHER` | SCAN r USING INDEX ix_ubs_dbh_referenciak_0<br>SEARCH j USING AUTOMATIC COVERING INDEX (lexid=?)<br>USE TEMP B-TREE FOR DISTINCT<br>USE TEMP B-TREE FOR RIGHT PART OF ORDER BY |
| 2 | 32 | 2087 | 1 / fej_Zsolt119 | `SELECT strong, jelentes_szam, mezo, forditas_hu, allapot, modell, datum FROM forditasok WHERE szotar='BDB' AND strong IN (?,?,?,?,?,?,?,?,?,?,?,?,?,?,` | SCAN forditasok |
| 3 | 25 | 69 | 4 / szo_H1254, szo_H0430, szo_H0216, frag_szo | `SELECT sorszam, nyers, konyv_feloldas, mt_vers, karoli_vers, vers_feloldas, szakasz, resz, utvonal, okkod, szurt, csoport FROM bdb_vers_jelentes WHERE` | SCAN bdb_vers_jelentes<br>USE TEMP B-TREE FOR ORDER BY |
| 4 | 22 | 1004 | 1 / fej_Ez1 | `SELECT strong, jelentes_szam, mezo, forditas_hu, allapot, modell, datum FROM forditasok WHERE szotar='BDB' AND strong IN (?,?,?,?,?,?,?,?,?,?,?,?,?,?,` | SCAN forditasok |
| 5 | 20 | 876 | 1 / fej_1Moz3 | `SELECT strong, jelentes_szam, mezo, forditas_hu, allapot, modell, datum FROM forditasok WHERE szotar='BDB' AND strong IN (?,?,?,?,?,?,?,?,?,?,?,?,?,?,` | SCAN forditasok |
| 6 | 19 | 516 | 1 / fej_Zsolt23 | `SELECT strong, jelentes_szam, mezo, forditas_hu, allapot, modell, datum FROM forditasok WHERE szotar='BDB' AND strong IN (?,?,?,?,?,?,?,?,?,?,?,?,?,?,` | SCAN forditasok |
| 7 | 15 | 680 | 1 / fej_1Moz1 | `SELECT strong, jelentes_szam, mezo, forditas_hu, allapot, modell, datum FROM forditasok WHERE szotar='BDB' AND strong IN (?,?,?,?,?,?,?,?,?,?,?,?,?,?,` | SCAN forditasok |
| 8 | 14 | 1 | 13 / fej_Zsolt23, szo_H1254, fej_Zsolt119, szo_H0430 | `SELECT jelentes_szam, mezo, forditas_hu, allapot, modell, datum FROM forditasok WHERE szotar='BDB' AND strong=? ORDER BY rowid` | SCAN forditasok |
| 9 | 11 | 17 | 4 / szo_H0430, szo_H1254, szo_H0216, frag_szo | `SELECT * FROM bdb_szakasz_hu WHERE strong=?` | SCAN bdb_szakasz_hu |
| 10 | 10 | 2 | 1 / frag_vers | `SELECT tema, cimke, igehely, tema_id FROM nave_basokant WHERE hely_tipus='fejezet' AND igehely=? ORDER BY rowid` | SCAN nave_basokant |

N+1-gyanú (≥10 azonos SQL egy kérésben):

