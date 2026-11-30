# Az olvasó lassúságának szétmérése (2026-11-30)

*Az olvasó-újraépítés 1. lépése (`naplok/OLVASO_ARCHITEKTURA_VELEMENY_2026-11-30.md` 4. szakasz). Csak mérés: a szerverkódot nem javítottam. Készítette: `claude-sonnet-5-5`; kód: `eszkozok/olvaso_szerver/meres/`, nyers adat: `naplok/meres_nyers_2026-11-30/`.*

*Proveniencia: scope=a mai olvasó-szerver (`main` 158af1df) 20 URL-lel, oldaltípusonként 2–6 URL, kérésenként ≥5 ismétlés (meleg n=7, hideg n=5) | forras=a repó `meres/lassusag_meres.py`, a WSL `pardes` disztribúció (8 mag, 7,9 GB, ext4 a vhdx-en), `~/pardes/pardes.db` (1,18 GB, `epites_ts` 2026-11-22T17:57:40Z), Python 3.12, SQLite 3.45.1, Flask 3.1.3, gunicorn 26.2.0 | ts=2026-11-30T08:40Z–09:47Z.*

## Viszony az F235-höz (rövid)

Az F235 (`naplok/F235_jelentes.md`, N230–N233) a kiinduló első/meleg-miss időket, a lekérdezésszámot és a hideg-DB kérdést már mérte (11-12-i DB, `/1Moz/1` 884 ms, `/Zsolt/119` 2965 ms az F235 előtt). **Új ebben a naplóban:** a válaszidő megoszlása adatbázis / Python / sablon / Flask / méret szerint oldaltípusonként, a 11-22-i DB-n és a 11-30-i kódon (az F235 óta a `/1Moz/1` meleg-miss 884 → 79 ms), továbbá az, hogy a hideg lemezolvasás maradt a fő baj. Új mérés nem indul; a kész számok maradnak.

**Statikus előgenerálás oldaltípusonként** (a mért meleg és hideg számokból kiolvasható; a fájlkiszolgálás idejét nem mértem): fejezet és szó-lap nyer a legtöbbet (a hideg 1–14 s és a meleg 25–275 ms helyett egy fájl), a motívumcikk keveset (13–20 ms meleg, 0,2–0,7 s hideg), a keresés nem előállítható, élő marad.

## Lelet (a kérdés: mennyit nyer a statikus előgenerálás, és mi marad élő)

1. **A mai olvasó melegen nem lassú.** Lapelőállítás, lap-LRU nélkül (a szerverbeli idő): Károli-fejezet 25–91 ms (Zsolt 119, a leghosszabb: 273 ms), szó-lap 92–275 ms (`/r/szo/H0430` töredék 234 ms), motívumcikk 13–20 ms, keresés 7–38 ms. Lap-LRU-találatnál a teljes HTTP-idő 1,5–2,4 ms (loopback).
2. **A lassúság a hideg lemezolvasás.** Kiürített OS-gyorsítótárral az első kérés 0,7–14 s (fejezet 11–13 s, szó-lap 6,5–14 s, magyar szó keresés 4,9 s); ennek döntő része adatbázis (a nagy lapoknál a medián-összetevők 63–99%-a). Már futó folyamatban, kiürített OS-gyorsítótárral egy új lap: fejezet 1,2–2,8 s (ez az „1–3 s”), szó-lap 9–10 s, motívumcikk 0,2 s, keresés 0,1–0,2 s. A folyamat indulása további 3–10 s (import + létrehozás), az előmelegítés vége kb. 10 s.
3. **Meleg bontás.** Fejezet: db 40–66% / Python 20–44% / sablon 11–15% (az ÚSZ-fejezetnél db 22%, sablon 43%); szó-lap: db 48–83% / Python 12–50% / sablon 1–4%; motívumcikk: Python 80–83% / sablon 11–12% / db 2%; keresés: Python 38–58%, db 16–50%. A Flask-keret ≈1 ms (a lapidő 0–11%-a).
4. **A szó-lapok DB-idejének 72–91%-a és a fejezetek 49–82%-a** az N230 táblái (`forditasok` 1–8 hívás/kérés, `bdb_vers_jelentes`, `bdb_szakasz_hu`, `bdb_szakaszok`, `thayer_vers_jelentes`): teljes tábla-végigolvasás (SCAN), egyenként 8–32 ms. Az indexek (N230–N232) a meleg időt kb. harmadára-felére vinnék, a hideg olvasást nem.
5. **Válaszméret:** 9–210 KB (fejezet 53–210, szó-lap 48–192, motívumcikk 36–62, keresés 9–23 KB), a szerver **nem tömörít**; gzip-pel 3,6–42 KB (6–10×). A 4 statikus fájl (113 KB) `no-cache`: minden betöltésnél újraellenőrzés.
6. **Hálózat/átvitel** loopbacken 0,0–0,2 ms: itt nem mérhető; valódi hálón a méret (és a tömörítés hiánya) számít.
7. **Következtetés.** A statikus előgenerálás a hideg első nézetet viszi el (1–14 s → egy fájl olvasása, nem mértem) és a meleg 7–275 ms-ot a 2 ms-os fájlkiszolgálásra cseréli: a legtöbbet a szó-lap (14 347 lap: 8 718 H + 5 629 G) és a fejezet (1 189) nyeri, a motívumcikk (24 cikk) keveset (a hideg 0,2–0,7 s). Élő marad: a keresés (a hideg első kérés a magyar szóra 4,9 s, utána 7–38 ms; a keresés lekérdezései indexet használnak, SCAN nincs), a `/r/…` töredékek, ha nem váltják ki a statikus lapok. Az előgenerálás becsült építési ideje (a meleg medián × a lapszám, egy szál): fejezet kb. 2 perc (1 189 × ~70 ms átlag), szó-lap kb. 30 perc (14 347 × ~130 ms); helyigény (a mintákból): fejezet ≈100 MB, szó-lap ≈1,1 GB nyers, gzip-pel kb. a tizede.

## Módszer és korlátok

- **Meleg:** egy folyamat, Flask-teszt-kliens (nincs hálózat), minden kérés előtt a lap-LRU kiürítve = valódi lapelőállítás; 7 kérés lapónként. A „valódi teljes” a műszerezetlen futás, a bontás (db / python / render / flask) a műszerezetté, kizárólagos (verem) kategóriákkal; a táblázatban a százalék ez utóbbi részesedése. A műszerezés soronként ~1–2 µs-ot ad, ezért a bontás összege kissé nagyobb a valódi időnél (soksoros lekérdezéseknél: `/szo/H0430`, `/Zsolt/119`).
- **Hideg:** minden futás új folyamat (`elso`: első kérés a folyamat indulása után; `uj_lap`: a folyamat 3 lapot kiszolgál, majd `sync; echo 3 > /proc/sys/vm/drop_caches`, és egy új lap jön), 5 ismétlés; előmelegítés kikapcsolva, kivéve a külön jelölt sort (a bekapcsolt előmelegítő a `/1Moz/1`, `/szo/H0430`, `/kereses?q=szeretet` lapokat tölti: ezek az LRU-ból jönnének, ezért a hidegmérésbe az `elomelegit=0` sorok számítanak; `fej_Zsolt119 … elomelegit=1`: 3,07 s az 5,65 s ellenében). A `drop_caches` a WSL-vendég oldalán hat; a Windows-oldali (vhdx) gyorsítótár nem üríthető, ezért a hideg szám nem a valódi hideg SSD-olvasás.
- **HTTP:** gunicorn a `gunicorn_conf.py` szerint (gthread, 1 worker, 4 szál), a mérő kliens új kapcsolattal kérdez, loopback; 1 kérés = MISS, utána 7 = LRU-találat. Egyetlen futásnál (az első HTTP-futásnál) egy kérés 60 s-os időtúllépést adott, a három ismétlésnél nem reprodukálódott (ok nem ismert; a mérőszkript azóta naplózza).
- **Korlátok:** egy gép, a futás alatt más session is terhelhette (a load average 1,5–3); az adatbázis 8 nappal régebbi a kódnál (11-22 vs 11-30); egy-egy példa-URL típusonként, nem a teljes populáció; a statikus előgenerálás nyeresége **becslés**, a fájlkiszolgálást és az építést nem mértem.

## Mérési táblák (a `meres/osszefoglal.py` kimenete)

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


## Oldaltípusonként: a statikus előgenerálás nyeresége

| típus | lapszám | meleg most (ms) | hideg most | statikus fájl (becslés) | élő marad? |
|---|---|---|---|---|---|
| Károli-fejezet | 1 189 | 25–91 (Zsolt 119: 273) | új lap 1,2–2,8 s; első kérés 11–13 s | ≈2 ms; 53–210 KB (gzip 10–28 KB) | nem |
| szó-lap héber/görög | 8 718 + 5 629 | 92–275 | 9–10 s | ≈2 ms; 48–192 KB (gzip 10–42 KB) | nem (a `?vers=` kontextus változat kérdés) |
| motívumcikk (`/tanulmany`) | 24 | 13–20 | 0,2–0,7 s | ≈2 ms; 36–62 KB | nem |
| keresés | — | 7–38 | 0,1–0,2 s (új lap), első kérés 0,8–4,9 s | nem előállítható | **igen** (kis válasz, 9–23 KB) |
| `/r/szo`, `/r/vers` töredék | — | 125–234 | — | a statikus lap váltja ki, vagy külön JSON | a döntés függvénye |

## Apró, nyilvánvaló hibák (csak felsorolom, nem javítottam)

1. `/statikus/*` (`olvaso.css` 58 KB, `olvaso.js` 40 KB, `fonts.css`, `tema.js`): `Cache-Control: no-cache`, minden lapbetöltés 4 újraellenőrzést kér; az `/arculat.css?v=…` már `immutable`. Tartalomhash a névben megoldaná.
2. A szerver nem tömörít (nincs `Content-Encoding`); a válaszok 6–10×-esen tömöríthetők.
3. Az első kérés egyszeri költsége (az `oldalak`/`bibliak` lusta memója, pl. a `token_eredeti:H/G` `SELECT DISTINCT v.konyv, v.fejezet …` 929 sor, hidegen 1,5–3,5 s, és a BDB `IN (…)` lekérdezés 2,7–3,7 s) nem az előmelegítő útjain van, így az első felhasználói kérés fizeti; az előmelegítő vége kb. 10 s után van.
4. A `COUNT(*), COUNT(DISTINCT substr(igehely, …))` két hívása a szó-lapon 3–3,6 ms/hívás meleg, hidegen 0,3–0,9 s; a szó-lap `token_par WHERE strong=?` hidegen 2,2–4,5 s (index van: `ix_token_macula_1`, fedő index nincs, N232).
5. A tervellenőr (N231) szerint a frázis-kereső önillesztése nem gond: mért 10 ms meleg, az `EXPLAIN` valódi paraméterekkel `SEARCH`.

## Mérőszkript

- `eszkozok/olvaso_szerver/meres/lassusag_meres.py` (módok: `meleg`, `hideg`, `http`, `lassu`), `osszefoglal.py` (a táblák), `fut.sh` (a WSL-es belépő). Futtatás rootként, a repó gyökeréből:

```powershell
wsl -d pardes -u root -- bash /mnt/e/<repó>/eszkozok/olvaso_szerver/meres/fut.sh meleg --ki /tmp/meres --ismetles 7
```

A mérések sorrendje: `meleg` → `lassu` → `http` → `hideg --valtozat elso`, `hideg --valtozat uj_lap` (`--kifajl`), `osszefoglal.py /tmp/meres`. A mérőszkript csak a futás idejére patcheli a modulokat (`Adatbazis._uj`, `jinja2.Template.render`, az `OldalGyar` lap-metódusai); a repó szerverkódját nem módosítja, az adatbázishoz `mode=ro`-val nyúl.
