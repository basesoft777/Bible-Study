# KI23.4 — a beolvasztó bővítése a Thayer átemelt soraira

**Mért lelet:** 1031 átemelt sor — mind átment másolaton (bukó sor nincs), a teljes csereterv 3341 sora is, 0 elutasítottal; a 10 kizárt sor és a G1487 bukik.

`scope=F241-KI23.4 beolvasztó, másolaton (alap: 5341637f0) | forras=origin/claude/f241-ki23-4-thayer-elokeszites (4b9bc5cd2) irhato_csereterv.tsv, eszkozok/beolvaszto/beolvaszt.py 8dbeccdc3 | ts=2026-12-23`

Gazda: claude-opus-5-6. Adattábla nem változott, valódi jegyzéksor nem készült (a beíró gazdáé).

## 1. A nyolc pont
| Pont | Eredmény |
|---|---|
| 1. láncprofil | `atemelt.PROFILOK`: `bdb_pr` és `thayer`; a BDB állandói és szabályai változatlanok |
| 2. két soros jegyzék | láncanként egy sor, kötött sorrendben, a `bdb_pr` kötelező |
| 3. osztályok | kilenc, mind tartalmi szabállyal: `atemelt_thayer.py` |
| 4. `ok` → osztály | `OK_OSZTALY`, egy az egyhez; más párosítás bukik |
| 5. tiltólista | `naplok/BEOLVASZTAS/thayer/elutasitott_cserek.tsv`: 10 hely (8 a 10 kizárt sorból, 2 a G1487), ezeken semmilyen átírás nem mehet be, a `thayer` napló megléte után más láncról sem |
| 6. lenyomat | `lenyomat <napló> --csere <terv> --alap <commit>` előre kiszámolja; a beírás csak pontosan ezt a naplót engedi |
| 7. minőségőr | az `atemelt_parok` mindkét rögzített naplót olvassa |
| 8. tesztek | `test_zc1`–`test_zc7`, a minőségőrnél AT7 és AT8 |

Átemelt sorok osztályonként: árva jel 342, héber szórend 309, „[…]” 179, zárójel 91, kétséges név 42, egyéb 34, héber betű 15, beszúrás 15, *A szofista* 4.

## 2. Mérések
- **Teljes lánc tiszta másolaton:** tervezett lenyomat kétszer, több mint egy perc különbséggel: azonos. Beírás: 3341 csere, 288 származtatott, 2460 változott cella. Utómérés: 0 bukott, `RENDBEN`.
- **Tiltott helyek:** a beírt másolaton, másik láncról 16 próba; mind „tiltólistás csere él”. A G1487 `Filem`, `Filemon`, `Philem` és `Phm` alakja is, két tanúval.
- **Tesztek:** a beolvasztó 107 tesztje zöld (ebből 100 a régi, változatlan szöveggel); a minőségőr tesztje zöld.

## 3. Amit a beíró gazdának tudnia kell
- A menet: `eszkozok/beolvaszto/README.md`, „A Thayer-lánc átemelt sorai”. Az `--alap` a két lépésnél ugyanaz a commit.
- A jegyzéksorral együtt a `test_za1` várt láncnévsora is bővül.
- A fenti lenyomat próbaérték; a valódi alappal újra kell számolni.
- 14 fordítássor `forras_hash`-e a beírás után sem a mai szakaszé; ezt az eszköz kiírja, az átadó 13 beszúrásos esetet és a G4151-et említi.
- Amíg a `thayer` napló nincs meg, a tiltólistája más láncot nem állít meg.

## 4. Talált hiba
- A `teszt_minoseg.py` az 5341637f0 commiton bukott, mert a tesztjegyzék nem követte az engedélylista három új oszlopát. Itt javítva; a rebase-nél a BDB-lánc esetleges saját javításával ütközhet.

## 5. Az ellenőri kör és a javítás
Egy Opus-kör, 8 lelet, mind javítva (`8dbeccdc3`). Második kör nem volt; a javítást teszt igazolja.

| Lelet | Javítás | Teszt |
|---|---|---|
| 1. a lenyomat a futás percétől függ (blokkoló) | az első napló időbélyege az alap commité | `zc1`, léptetett órával |
| 2. szórend és „szóra” minta | csak összefüggő, tisztán héber szósor; kötött mondatminta | `zc4` |
| 3. héber betű | zárt lista, 15 sor | `zc4` |
| 4. zárójel | szám és szó nem olvadhat össze; egy kivétel név szerint (G2775) | `zc4` |
| 5. „[…]” | a BDB `csak_jelet_ir` szabálya is feltétel | `zc4` |
| 6. kétséges név | zárt lista, 42 hely | `zc4`, `zc5` |
| 7. tiltólista más alakban | a tíz helyen bármilyen átírás bukik | `zc7` |
| 8. elavult jegyzékfejléc | javítva | – |
