KÜLSŐ VÉLEMÉNY (Codex, állítás-előmérés, csak olvasó) | modell=GPT-6 (Codex, pontos változat nem látható) | effort=nem látható | masodik_kez=gpt-6.2-astra | commit=2ce83781c | ts=2026-12-16T15:00

# A két motívum állítás-előmérése

**216 friss K-tételből 13 hamis és 24 vitatott.** A két kéz 13 hibát egybehangzóan jelölt meg. Egy tételen eltértek. A fennmaradó 179 tételből 158 igazolt, 21 a vizsgált adatokból nem eldönthető.

A mérés a helyi `main` ágon készült. A két régi generált listát a repón kívülre másoltam, és a másolatok ellenőrzőösszegét a futtatás előtt összevetettem az eredetivel. A parancsok `python -B -X utf8 eszkozok/proza_allitas.py HAMART-001` és `python -B -X utf8 eszkozok/proza_allitas.py ISTENTISZT-001` voltak. A modell pontos főmeneti változata és az effort nem látható. A második kézhez a Codexben kifejezetten a `gpt-6.2-astra` modellt választottam, magas erőfeszítési szinttel és üres előzménnyel. Ez szerkesztési előmérés, a hivatalos F2 külön lépés.

## Az eltérés mértéke

| Motívum | Régi K | Mai K | Igazolt | Hamis | Vitatott | Nem eldönthető | Hamis + vitatott | Ebből új | Ebből változott ítélet¹ | Ebből nincs régi ítélet |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [HAMART-001](KULSO_CODEX_ALLITAS_HAMART-001_elomeres_2026-12-16.md) | 113 | 139 | 102 | 9 | 20 | 8 | 29 (20,9%) | 5 | 2 | 19 |
| [ISTENTISZT-001](KULSO_CODEX_ALLITAS_ISTENTISZT-001_elomeres_2026-12-16.md) | 62 | 77 | 56 | 4 | 4 | 13 | 8 (10,4%) | 5 | 0 | 2 |

¹ A régi ítéletek csak részben azonosíthatók. A táblázatban a tartalmi egyezés alapján besorolt lektori és kézi megállapítások szerepelnek. A régi gépi részpróbákból nem következik a teljes mondat korábbi ítélete. A részletes fájlok a hiányokat és a besorolás módját tételenként jelzik.

### HAMART-001

| Forrás | K | Igazolt | Hamis | Vitatott | Nem eldönthető | Hamis és vitatott együtt | Hamis tételek |
| --- | --- | --- | --- | --- | --- | --- | --- |
| kivonat | 13 | 10 | 0 | 2 | 1 | 15,4% | – |
| miert_fontos | 23 | 21 | 0 | 2 | 0 | 8,7% | – |
| ertelmezes | 33 | 28 | 2 | 2 | 1 | 12,1% | K45, K46 |
| modszertan | 21 | 12 | 2 | 1 | 6 | 14,3% | K68, K80 |
| adat:kapcsolodas | 49 | 31 | 5 | 13 | 0 | 36,7% | K97, K102, K106, K111, K136 |

- Új K a hamis és vitatott körben (5) · K7, K26, K132, K136, K137
- Megváltozott ítélet a hamis és vitatott körben (2) · K5, K38
- Azonos ítéletkategória a hamis és vitatott körben (3) · K46, K80, K111
- Régi teljes ítélet nélkül a hamis és vitatott körben (19) · K18, K37, K45, K68, K86, K90, K93, K94, K96, K97, K99, K102, K104, K106, K107, K108, K117, K121, K133

**Szerkesztői javaslat** · A próza helyben javítható, mert az öt adatsori hiba egy-egy alanyt, tárgyat, igét vagy a jel szerepét érinti, a másik négy pedig két értelmező és két módszertani mondatra szorítkozik.

Az előfordulásokhoz írt szövegekben 18 kifogás van 49 tételből. A legerősebb közös ellenőrzési szempont az eredeti szó és a mondatbeli szerep megkülönböztetése. A számadatok közül a 49 hely, az 56 vers és az 1392 verses keresés megismételhető. A régi 47 helyhez Jer 12:4 és 23:10 járult (`adat/elofordulasok.tsv:246–247`).

### ISTENTISZT-001

| Forrás | K | Igazolt | Hamis | Vitatott | Nem eldönthető | Hamis és vitatott együtt | Hamis tételek |
| --- | --- | --- | --- | --- | --- | --- | --- |
| kivonat | 8 | 8 | 0 | 0 | 0 | 0,0% | – |
| miert_fontos | 14 | 12 | 1 | 1 | 0 | 14,3% | K15 |
| ertelmezes | 21 | 15 | 3 | 2 | 1 | 23,8% | K23, K62, K63 |
| modszertan | 14 | 4 | 0 | 0 | 10 | 0,0% | – |
| adat:kapcsolodas | 20 | 17 | 0 | 1 | 2 | 5,0% | – |

- Új K a hamis és vitatott körben (5) · K15, K59, K62, K63, K75
- Megváltozott ítélet a hamis és vitatott körben (0) · –
- Azonos ítéletkategória a hamis és vitatott körben (1) · K19
- Régi teljes ítélet nélkül a hamis és vitatott körben (2) · K23, K24

**Szerkesztői javaslat** · A próza helyben javítható, mert a négy megerősített hiba ugyanabban a kármeli jelenetben a megszólítottat és a név után álló szót érinti.

Az `ertelmezes` részben 21 tételből öt kifogás van. A 24–25. versben „a ti istenteknek” is szerepel, a 26. versben Baál neve. Illés a 24. vers előtt a néphez szól, a prófétákat a 25. versben nevezi meg címzettként a szöveg (`Karoli_1908.tsv:9365–9369`). A módszertan tíz nyitott tétele külön bizonyítékot igényel.

A döntés a szerkesztőé. A kifogások darabszáma ismétlődő állításokat is tartalmaz, így nem azonos a különálló javítások számával.

## Vak második kéz

Kizárólag az első kör 14 hamis tétele került az alágenshez. A friss K-listából, a versből és a hozzá tartozó adatokból dolgozott, az első ítéletet és indoklást nem látta. Az egyezés a végső kategóriára vonatkozik, a hét válaszban voltak kisebb különbségek.

| Motívum | Első kéz szerint hamis | Egyező hamis | Eltérő | Végső hamis | Végső vitatott összesen |
| --- | --- | --- | --- | --- | --- |
| HAMART-001 | 10 | K45, K46, K68, K80, K97, K102, K106, K111, K136 | K117 | 9 | 20 |
| ISTENTISZT-001 | 4 | K15, K23, K62, K63 | – | 4 | 4 |

**HAMART K117 · vitatott (két kéz eltér)** · Az első kéz a lap H0779-es átokigéjét kérte számon az 5Móz 21:23-ban, ahol H7045 és H0127 áll. A második kéz igazoltnak ítélte a mondatot, mert a két fogalom együtt áll, és a próza csak a Gal 3:13 görög szavát azonosítja kifejezetten a láncéval (G1944). Az áldáspárhuzamot az `adat/kapcsolatok.tsv:85` rögzíti. A HAMART első körében 10 hamis és 19 vitatott tétel volt, a második után 9 és 20.

## Amit nem tudtam eldönteni

- **HAMART-001** · K6, K62, K64, K65, K67, K69, K70, K73 (5,8%). A teljes korábbi kiválasztás, az olvasó függetlensége, az egykori kizárási csoportok, a szótövezett és szótári halmazok, illetve a forrásrétegekről szóló szakirodalmi állítás hiányos bizonyítékú.
- **ISTENTISZT-001** · K25, K38, K39, K40, K41, K42, K44, K45, K46, K47, K48, K55, K76 (16,9%). A 33 és 22 helyes munkalisták, a kizárások és keresések teljes háttere, a Targum négy további helye, az apparátus célpontja, a Vulgata, a TR pontos helyettesítő alakja és az önálló héber versszámozás nem ellenőrizhető teljesen a megadott forráskörből.

Az „új” a kézi K-listára vonatkozik. A gépi „egyezik” csak az ellenőrzött részletre érvényes, a „kézi” és a zászló feladatjelzés. Ha nincs azonosítható korábbi teljes ítélet, a szöveg egyezését vagy változását adom meg, és az ítéletváltozást külön méretlenül hagyom. A korábbi jegyzékek alapján a két motívumban rendre 7 és 5 új vagy megváltozott besorolású kifogás azonosítható. A 19, illetve 2 hiányos előzmény miatt ezek alsó határok. Az eltűnt K-tételek a részletes fájlokban szerepelnek.

## A mérés visszakeresése

- [HAMART-001 · tételes előmérés](KULSO_CODEX_ALLITAS_HAMART-001_elomeres_2026-12-16.md) · [mai K-lista](ALLITAS_HAMART-001.md) · régi lista a `2ce83781c:naplok/ALLITAS_HAMART-001.md` git-objektumban.
- [ISTENTISZT-001 · tételes előmérés](KULSO_CODEX_ALLITAS_ISTENTISZT-001_elomeres_2026-12-16.md) · [mai K-lista](ALLITAS_ISTENTISZT-001.md) · régi lista a `2ce83781c:naplok/ALLITAS_ISTENTISZT-001.md` git-objektumban.

Az előméréshez használt korábbi értékelések a [HAMART lektori kérdései](KIADAS_HAMART-001_lektor.md) és az [ISTENTISZT kézi átnézése](ALLITAS_ISTENTISZT-001_atnezes.md).
