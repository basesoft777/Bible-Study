# KÜLSŐ VÉLEMÉNY (DeepSeek, programozás)

| mező | érték |
|---|---|
| modell | deepseek-v4-pro |
| alagens | nincs |
| commit | 2ce83781cb75d87420e1b38ba2afd8fa15aa4765 |
| ts | 2026-12-16 |

**Mért lelet:** a bemenet-teljesség kapu 30 hiányzó (motívum × bemenet) párt jelez a mai adaton, ebből 6 valódi
adathiány (köztük az **ANTROP-001 B38/B39** — a kiváltó eset — és az **ALVIL-001 B38/B39**), a többi 24 jogos üresség
(kivétel-javaslat); az üres szakasz kapu a 17 generált lapon 0 üres szakaszt talál (a kiváltó, friss ANTROP-lap nincs a
repóban — az a nulláról-írás ágán van), a mintaillesztést a teszt a valódi `s9.bevezeto`-val is igazolja.

## 1. kapu: bemenet-teljesség (`eszkozok/bemenet_teljesseg.py`)

Küszöbös motívumok (6): ALVIL-001, ANTROP-001, HAMART-001, ISTENTISZT-001, TEREMT-001, TEREMT-002.
Jóváhagyott kivétel: 0 (a kivétellista még nincs; javaslat lent).

### Táblázat — küszöbös motívum × kötelező motívumonkénti bemenet (sorszámmal)

| sorsz. | motívum | bemenet (utvonal) | sorok | állapot |
|---|---|---|---|---|
| 1 | ALVIL-001 | B03 (adat/elofordulasok.tsv) | 74 | rendben |
| 2 | ANTROP-001 | B03 (adat/elofordulasok.tsv) | 11 | rendben |
| 3 | HAMART-001 | B03 (adat/elofordulasok.tsv) | 49 | rendben |
| 4 | ISTENTISZT-001 | B03 (adat/elofordulasok.tsv) | 20 | rendben |
| 5 | TEREMT-001 | B03 (adat/elofordulasok.tsv) | 43 | rendben |
| 6 | TEREMT-002 | B03 (adat/elofordulasok.tsv) | 3 | rendben |
| 7 | ALVIL-001 | B59 (adat/lap_befagyasztas.tsv) | 1 | rendben |
| 8 | ANTROP-001 | B59 (adat/lap_befagyasztas.tsv) | 1 | rendben |
| 9 | HAMART-001 | B59 (adat/lap_befagyasztas.tsv) | 1 | rendben |
| 10 | ISTENTISZT-001 | B59 (adat/lap_befagyasztas.tsv) | 1 | rendben |
| 11 | TEREMT-001 | B59 (adat/lap_befagyasztas.tsv) | 1 | rendben |
| 12 | TEREMT-002 | B59 (adat/lap_befagyasztas.tsv) | 1 | rendben |
| 13 | ALVIL-001 | B67 (adat/tematikus_sajat_szo.tsv) | 0 | **HIBA** |
| 14 | ANTROP-001 | B67 (adat/tematikus_sajat_szo.tsv) | 0 | **HIBA** |
| 15 | HAMART-001 | B67 (adat/tematikus_sajat_szo.tsv) | 1 | rendben |
| 16 | ISTENTISZT-001 | B67 (adat/tematikus_sajat_szo.tsv) | 0 | **HIBA** |
| 17 | TEREMT-001 | B67 (adat/tematikus_sajat_szo.tsv) | 0 | **HIBA** |
| 18 | TEREMT-002 | B67 (adat/tematikus_sajat_szo.tsv) | 0 | **HIBA** |
| 19 | ALVIL-001 | B04 (adat/jeloltek.tsv) | 110 | rendben |
| 20 | ANTROP-001 | B04 (adat/jeloltek.tsv) | 33 | rendben |
| 21 | HAMART-001 | B04 (adat/jeloltek.tsv) | 448 | rendben |
| 22 | ISTENTISZT-001 | B04 (adat/jeloltek.tsv) | 142 | rendben |
| 23 | TEREMT-001 | B04 (adat/jeloltek.tsv) | 76 | rendben |
| 24 | TEREMT-002 | B04 (adat/jeloltek.tsv) | 66 | rendben |
| 25 | ALVIL-001 | B56 (adat/elutasitasi_okok.tsv) | 20 | rendben |
| 26 | ANTROP-001 | B56 (adat/elutasitasi_okok.tsv) | 20 | rendben |
| 27 | HAMART-001 | B56 (adat/elutasitasi_okok.tsv) | 46 | rendben |
| 28 | ISTENTISZT-001 | B56 (adat/elutasitasi_okok.tsv) | 23 | rendben |
| 29 | TEREMT-001 | B56 (adat/elutasitasi_okok.tsv) | 19 | rendben |
| 30 | TEREMT-002 | B56 (adat/elutasitasi_okok.tsv) | 16 | rendben |
| 31 | ALVIL-001 | B02 (adat/motivumok.tsv) | 1 | rendben |
| 32 | ANTROP-001 | B02 (adat/motivumok.tsv) | 1 | rendben |
| 33 | HAMART-001 | B02 (adat/motivumok.tsv) | 1 | rendben |
| 34 | ISTENTISZT-001 | B02 (adat/motivumok.tsv) | 1 | rendben |
| 35 | TEREMT-001 | B02 (adat/motivumok.tsv) | 1 | rendben |
| 36 | TEREMT-002 | B02 (adat/motivumok.tsv) | 1 | rendben |
| 37 | ALVIL-001 | B47 (adat/res_forras.tsv ; motivumok/<ID>.md) | 9 | rendben |
| 38 | ANTROP-001 | B47 (adat/res_forras.tsv ; motivumok/<ID>.md) | 9 | rendben |
| 39 | HAMART-001 | B47 (adat/res_forras.tsv ; motivumok/<ID>.md) | 7 | rendben |
| 40 | ISTENTISZT-001 | B47 (adat/res_forras.tsv ; motivumok/<ID>.md) | 7 | rendben |
| 41 | TEREMT-001 | B47 (adat/res_forras.tsv ; motivumok/<ID>.md) | 7 | rendben |
| 42 | TEREMT-002 | B47 (adat/res_forras.tsv ; motivumok/<ID>.md) | 8 | rendben |
| 43 | ALVIL-001 | B53 (adat/funkcio_kapcsolok.tsv) | 3 | rendben |
| 44 | ANTROP-001 | B53 (adat/funkcio_kapcsolok.tsv) | 2 | rendben |
| 45 | HAMART-001 | B53 (adat/funkcio_kapcsolok.tsv) | 3 | rendben |
| 46 | ISTENTISZT-001 | B53 (adat/funkcio_kapcsolok.tsv) | 3 | rendben |
| 47 | TEREMT-001 | B53 (adat/funkcio_kapcsolok.tsv) | 2 | rendben |
| 48 | TEREMT-002 | B53 (adat/funkcio_kapcsolok.tsv) | 3 | rendben |
| 49 | ALVIL-001 | B70 (adat/tematikus_temak.tsv) | 37 | rendben |
| 50 | ANTROP-001 | B70 (adat/tematikus_temak.tsv) | 12 | rendben |
| 51 | HAMART-001 | B70 (adat/tematikus_temak.tsv) | 34 | rendben |
| 52 | ISTENTISZT-001 | B70 (adat/tematikus_temak.tsv) | 22 | rendben |
| 53 | TEREMT-001 | B70 (adat/tematikus_temak.tsv) | 11 | rendben |
| 54 | TEREMT-002 | B70 (adat/tematikus_temak.tsv) | 0 | **HIBA** |
| 55 | ALVIL-001 | B38 (adat/visszhang_megfelelok.tsv) | 0 | **HIBA** |
| 56 | ANTROP-001 | B38 (adat/visszhang_megfelelok.tsv) | 0 | **HIBA** |
| 57 | HAMART-001 | B38 (adat/visszhang_megfelelok.tsv) | 133 | rendben |
| 58 | ISTENTISZT-001 | B38 (adat/visszhang_megfelelok.tsv) | 64 | rendben |
| 59 | TEREMT-001 | B38 (adat/visszhang_megfelelok.tsv) | 88 | rendben |
| 60 | TEREMT-002 | B38 (adat/visszhang_megfelelok.tsv) | 0 | **HIBA** |
| 61 | ALVIL-001 | B45 (adat/kapcsolatok.tsv) | 0 | **HIBA** |
| 62 | ANTROP-001 | B45 (adat/kapcsolatok.tsv) | 0 | **HIBA** |
| 63 | HAMART-001 | B45 (adat/kapcsolatok.tsv) | 56 | rendben |
| 64 | ISTENTISZT-001 | B45 (adat/kapcsolatok.tsv) | 16 | rendben |
| 65 | TEREMT-001 | B45 (adat/kapcsolatok.tsv) | 0 | **HIBA** |
| 66 | TEREMT-002 | B45 (adat/kapcsolatok.tsv) | 5 | rendben |
| 67 | ALVIL-001 | B46 (adat/motivum_kapcsolatok.tsv) | 3 | rendben |
| 68 | ANTROP-001 | B46 (adat/motivum_kapcsolatok.tsv) | 0 | **HIBA** |
| 69 | HAMART-001 | B46 (adat/motivum_kapcsolatok.tsv) | 1 | rendben |
| 70 | ISTENTISZT-001 | B46 (adat/motivum_kapcsolatok.tsv) | 3 | rendben |
| 71 | TEREMT-001 | B46 (adat/motivum_kapcsolatok.tsv) | 1 | rendben |
| 72 | TEREMT-002 | B46 (adat/motivum_kapcsolatok.tsv) | 0 | **HIBA** |
| 73 | ALVIL-001 | B39 (adat/visszhang_tanuk.tsv) | 0 | **HIBA** |
| 74 | ANTROP-001 | B39 (adat/visszhang_tanuk.tsv) | 0 | **HIBA** |
| 75 | HAMART-001 | B39 (adat/visszhang_tanuk.tsv) | 10 | rendben |
| 76 | ISTENTISZT-001 | B39 (adat/visszhang_tanuk.tsv) | 2 | rendben |
| 77 | TEREMT-001 | B39 (adat/visszhang_tanuk.tsv) | 16 | rendben |
| 78 | TEREMT-002 | B39 (adat/visszhang_tanuk.tsv) | 0 | **HIBA** |
| 79 | ALVIL-001 | B40 (adat/vitatott_forrasok.tsv) | 0 | **HIBA** |
| 80 | ANTROP-001 | B40 (adat/vitatott_forrasok.tsv) | 0 | **HIBA** |
| 81 | HAMART-001 | B40 (adat/vitatott_forrasok.tsv) | 3 | rendben |
| 82 | ISTENTISZT-001 | B40 (adat/vitatott_forrasok.tsv) | 0 | **HIBA** |
| 83 | TEREMT-001 | B40 (adat/vitatott_forrasok.tsv) | 4 | rendben |
| 84 | TEREMT-002 | B40 (adat/vitatott_forrasok.tsv) | 0 | **HIBA** |
| 85 | ALVIL-001 | B48 (adat/kiadasok.tsv ; adat/lap_atnezesek.tsv ; adat/lap_javitasok.tsv) | 6 | rendben |
| 86 | ANTROP-001 | B48 (adat/kiadasok.tsv ; adat/lap_atnezesek.tsv ; adat/lap_javitasok.tsv) | 5 | rendben |
| 87 | HAMART-001 | B48 (adat/kiadasok.tsv ; adat/lap_atnezesek.tsv ; adat/lap_javitasok.tsv) | 117 | rendben |
| 88 | ISTENTISZT-001 | B48 (adat/kiadasok.tsv ; adat/lap_atnezesek.tsv ; adat/lap_javitasok.tsv) | 31 | rendben |
| 89 | TEREMT-001 | B48 (adat/kiadasok.tsv ; adat/lap_atnezesek.tsv ; adat/lap_javitasok.tsv) | 0 | **HIBA** |
| 90 | TEREMT-002 | B48 (adat/kiadasok.tsv ; adat/lap_atnezesek.tsv ; adat/lap_javitasok.tsv) | 0 | **HIBA** |
| 91 | ALVIL-001 | B50 (adat/kozel_keleti_hatar.tsv) | 1 | rendben |
| 92 | ANTROP-001 | B50 (adat/kozel_keleti_hatar.tsv) | 0 | **HIBA** |
| 93 | HAMART-001 | B50 (adat/kozel_keleti_hatar.tsv) | 0 | **HIBA** |
| 94 | ISTENTISZT-001 | B50 (adat/kozel_keleti_hatar.tsv) | 0 | **HIBA** |
| 95 | TEREMT-001 | B50 (adat/kozel_keleti_hatar.tsv) | 1 | rendben |
| 96 | TEREMT-002 | B50 (adat/kozel_keleti_hatar.tsv) | 0 | **HIBA** |
| 97 | ALVIL-001 | B76 (adat/olvasoi_indoklasok.tsv) | 0 | **HIBA** |
| 98 | ANTROP-001 | B76 (adat/olvasoi_indoklasok.tsv) | 0 | **HIBA** |
| 99 | HAMART-001 | B76 (adat/olvasoi_indoklasok.tsv) | 73 | rendben |
| 100 | ISTENTISZT-001 | B76 (adat/olvasoi_indoklasok.tsv) | 10 | rendben |
| 101 | TEREMT-001 | B76 (adat/olvasoi_indoklasok.tsv) | 16 | rendben |
| 102 | TEREMT-002 | B76 (adat/olvasoi_indoklasok.tsv) | 0 | **HIBA** |

### A HIBA-k (0 sor, kivétel nélkül) — 30

A kiváltó eset és a vele rokon valódi adathiányok (**valódi HIBA**, nem kivétel):

- **ANTROP-001  B38** (visszhang_megfelelok) — 0 sor; a kiváltó eset.
- **ANTROP-001  B39** (visszhang_tanuk) — 0 sor; a kiváltó eset.
- **ALVIL-001  B38** — 0 sor (a D35 szerint a kinyert sor a naplóban lehet, a táblában nincs).
- **ALVIL-001  B39** — 0 sor (ugyanaz).
- **TEREMT-002  B38** — 0 sor (küszöbös, „feldolgozás alatt”; a kinyerés nem futott — döntést kér, l. lent).
- **TEREMT-002  B39** — 0 sor (ugyanaz).

Jogos üresség (**kivétel-javaslat**, 24 sor, l. a „Javasolt kivétellista” szakaszt): B67 (5), B70 (1), B45 (3),
B46 (2), B40 (4), B48 (2), B50 (4), B76 (3).

### nem_motivumonkenti (nem motívumonkénti) — 52

B01, B07, B51, B63, B65, B66, B08, B09, B12, B13, B14, B32, B33, B34, B16, B17, B18, B19, B21, B22, B68, B10,
B15, B52, B29, B30, B31, B35, B36, B28, B42, B55, B69, B57, B71, B25, B26, B37, B24, B20, B58, B44, B43, B72,
B41, B74, B77, B78, B79, B81, B82, B83.
(Ezek szótári, konkordancia-, név- vagy folyamattáblák; nincs motívumazonosító-oszlopuk, ezért a kapu nem nézi őket.)

### nem_eldontheto — 0

Nincs nem eldönthető tábla: minden kötelező-aktív bemenet vagy egyértelműen motívumoszlopos, vagy egyértelműen nem az.
(A `lapgen_bemenetek.tsv` saját `id` oszlopa `B01…` alakú, nem motívumazonosító — helyesen nem motívumoszlop.)

### Javasolt kivétellista (`adat/bemenet_teljesseg_kivetelek.tsv`)

Séma: `motivum	bemenet	indok	dontes_ref	proveniencia` (a séma leírása a diff `adat/SEMA.md` 2.102 szakaszában).
A `dontes_ref` itt helyőrző (`F241-K<nn>`), a számot az orkesztrátor adja.

```
motivum	bemenet	indok	dontes_ref	proveniencia
ALVIL-001	B67	a motívumnak nincs tematikus saját szava	F241-K<nn>	scope=manual | forras=KÜLSŐ DeepSeek javaslat | ts=2026-12-16
ANTROP-001	B67	a motívumnak nincs tematikus saját szava	F241-K<nn>	scope=manual | forras=KÜLSŐ DeepSeek javaslat | ts=2026-12-16
ISTENTISZT-001	B67	a motívumnak nincs tematikus saját szava	F241-K<nn>	scope=manual | forras=KÜLSŐ DeepSeek javaslat | ts=2026-12-16
TEREMT-001	B67	a motívumnak nincs tematikus saját szava	F241-K<nn>	scope=manual | forras=KÜLSŐ DeepSeek javaslat | ts=2026-12-16
TEREMT-002	B67	a motívumnak nincs tematikus saját szava	F241-K<nn>	scope=manual | forras=KÜLSŐ DeepSeek javaslat | ts=2026-12-16
TEREMT-002	B70	a motívumnak nincs tematikus index-témája (feldolgozás alatt)	F241-K<nn>	scope=manual | forras=KÜLSŐ DeepSeek javaslat | ts=2026-12-16
ALVIL-001	B45	a motívumnak nincs belső igehely-pár kapcsolata	F241-K<nn>	scope=manual | forras=KÜLSŐ DeepSeek javaslat | ts=2026-12-16
ANTROP-001	B45	a motívumnak nincs belső igehely-pár kapcsolata	F241-K<nn>	scope=manual | forras=KÜLSŐ DeepSeek javaslat | ts=2026-12-16
TEREMT-001	B45	a motívumnak nincs belső igehely-pár kapcsolata	F241-K<nn>	scope=manual | forras=KÜLSŐ DeepSeek javaslat | ts=2026-12-16
ANTROP-001	B46	a motívumnak nincs eldöntött motívumközi kapcsolata	F241-K<nn>	scope=manual | forras=KÜLSŐ DeepSeek javaslat | ts=2026-12-16
TEREMT-002	B46	a motívumnak nincs eldöntött motívumközi kapcsolata	F241-K<nn>	scope=manual | forras=KÜLSŐ DeepSeek javaslat | ts=2026-12-16
ALVIL-001	B40	a motívumnak nincs lektorált szakirodalommal ellátott vitatott pontja	F241-K<nn>	scope=manual | forras=KÜLSŐ DeepSeek javaslat | ts=2026-12-16
ANTROP-001	B40	a motívumnak nincs lektorált szakirodalommal ellátott vitatott pontja	F241-K<nn>	scope=manual | forras=KÜLSŐ DeepSeek javaslat | ts=2026-12-16
ISTENTISZT-001	B40	a motívumnak nincs lektorált szakirodalommal ellátott vitatott pontja	F241-K<nn>	scope=manual | forras=KÜLSŐ DeepSeek javaslat | ts=2026-12-16
TEREMT-002	B40	a motívumnak nincs lektorált szakirodalommal ellátott vitatott pontja	F241-K<nn>	scope=manual | forras=KÜLSŐ DeepSeek javaslat | ts=2026-12-16
TEREMT-001	B48	a motívum lapja még nem jelent meg kiadásban (nincs kiadás/átnézés/javítás sor)	F241-K<nn>	scope=manual | forras=KÜLSŐ DeepSeek javaslat | ts=2026-12-16
TEREMT-002	B48	a motívum lapja még nem jelent meg kiadásban (nincs kiadás/átnézés/javítás sor)	F241-K<nn>	scope=manual | forras=KÜLSŐ DeepSeek javaslat | ts=2026-12-16
ANTROP-001	B50	a Kolofon nem mond közel-keleti hatókör-mondatot ehhez a motívumhoz	F241-K<nn>	scope=manual | forras=KÜLSŐ DeepSeek javaslat | ts=2026-12-16
HAMART-001	B50	a Kolofon nem mond közel-keleti hatókör-mondatot ehhez a motívumhoz	F241-K<nn>	scope=manual | forras=KÜLSŐ DeepSeek javaslat | ts=2026-12-16
ISTENTISZT-001	B50	a Kolofon nem mond közel-keleti hatókör-mondatot ehhez a motívumhoz	F241-K<nn>	scope=manual | forras=KÜLSŐ DeepSeek javaslat | ts=2026-12-16
TEREMT-002	B50	a Kolofon nem mond közel-keleti hatókör-mondatot ehhez a motívumhoz	F241-K<nn>	scope=manual | forras=KÜLSŐ DeepSeek javaslat | ts=2026-12-16
ALVIL-001	B76	a motívum jelöltjeinek nincs kézzel írt olvasói indoklása	F241-K<nn>	scope=manual | forras=KÜLSŐ DeepSeek javaslat | ts=2026-12-16
ANTROP-001	B76	a motívum jelöltjeinek nincs kézzel írt olvasói indoklása	F241-K<nn>	scope=manual | forras=KÜLSŐ DeepSeek javaslat | ts=2026-12-16
TEREMT-002	B76	a motívum jelöltjeinek nincs kézzel írt olvasói indoklása	F241-K<nn>	scope=manual | forras=KÜLSŐ DeepSeek javaslat | ts=2026-12-16
```

## 2. kapu: üres szakasz (`eszkozok/ures_szakasz.py`)

Futtatva a `generalt_proba/lexikon/*_TUDOMANYOS.md` (8) és a `lexikon/*_TUDOMANYOS.md` (9) lapon — összesen 17 lap,
708 felismerhető sablonmondat (a 20 betűnél rövidebb, csupa-helyőrző mondat kihagyva).

**Eredmény laponként: 0 üres (HIBA), 0 jelzett_hiany.** A kiváltó eset (a friss ANTROP-001 9. Hatástörténet szakasza:
címsor + `s9.bevezeto`, tartalom nélkül) nincs a repóban — az a nulláról-írás ágán, a friss lapon áll; a kapu a valódi
`s9.bevezeto` szövegével minta-lapon igazolva jelzi (a teszt `test_ures_szakasz_hiba`, ill. a lenti bemutató).

**A szabály szűkítése (álpozitív-mérés).** Az első, tág változat 248 „üres” találatot adott, ebből a kézi ránézés
túlnyomó része (a „Kivonat *(kézi)*”, a „2/b *(kézi, ha van)*” kézi helyőrzők, a szótári `#### H…` alszakaszok) nem
üresség volt — álpozitív. A szűkítés három lépése:
1. **hossz-küszöb:** csak a legalább 20 szó szerinti betűt hordozó sablonmondat számít mintának (a csupa-helyőrző
   `{n}`, `{versek|, }`, `—` minden sorra illene); 248 → 1;
2. **a „nincs adat” felismerése:** a `.nincs`/`.hiany` kulcsú vagy hiányt kimondó sablon `jelzett_hiany`, az
   `<!-- ÜRES-BLOKK -->` + `*(üres blokk: …)*` jelölő szintén;
3. **csak bevezetővel üres:** a bevezető nélküli, csak címsorból álló szakasz (pl. a 4.11 kereszthivatkozás-átirányítás)
   nem üres.
A szűkített szabály a 17 lapon 0 álpozitívet ad; az álpozitív-becslés a tág változatnál >99%, a szűkítettnél 0 (a
mintán).

**Bemutató (a cél-eset):** a valódi `s9.bevezeto` mondattal, tartalom nélküli 9. szakasszal a kapu `üres`-nek jelzi
a `9. Hatástörténet: ókori fordítások és értelmezők` címsort; tartalommal vagy „nincs adat” mondattal nem jelzi.

## Tesztek

| teszt | darab | eredmény |
|---|---|---|
| `eszkozok/teszt_bemenet_teljesseg.py` | 7 | mind zöld (OK) |
| `eszkozok/teszt_ures_szakasz.py` | 6 | mind zöld (OK) |

A bemenet-teljesség esetei: hiányzó sor → HIBA; kivétellel → nincs HIBA; nem motívumonkénti tábla → nem számít; nem
küszöbös motívum → nem számít; a „*” minden-motívum érték; a pár-tábla (id_a/id_b). Az üres szakasz esetei: üres szakasz
→ HIBA; tartalommal → nem HIBA; csak „nincs adat” mondattal → jelzett_hiany; alszakaszok helyes kezelése; a {…}
helyőrzők mintaillesztése; a csak címsorból álló (átirányító) szakasz nem hiba.

## Ami nem ment, vagy döntést kér

1. **TEREMT-002 B38/B39 (0 sor).** A TEREMT-002 küszöbös (`fo_elofordulas` 3), de „feldolgozás alatt”; a
   visszhang-kinyerés hozzá még nem futott. Ez a szabály szerint HIBA (nincs kivétel), de lehet „még nem kész” és
   nem „visszaesés”. Döntés az orkesztrátoré: valódi hiány (kinyerendő a reset utáni körben) vagy jóváhagyott
   kivétel. (Az ANTROP-001 és az ALVIL-001 B38/B39-hiánya viszont valódi: az ANTROP a kiváltó eset, az ALVIL-nál a
   D35 szerint a kinyert sor a naplóban van, a táblában nincs.)
2. **A `dontes_ref` számát a kivételsorokban az orkesztrátor adja** (`F241-K<nn>` helyőrző).
3. **A kapu tág, és a kivétellistára támaszkodik.** A 30 találatból 24 jogos üresség; ezek a kivétellistával
   takarhatók el. Amíg a kivétellista nincs bekötve, a `--kapu` mód mind a 30-at HIBA-ként jelzi (kilépési kód 1).
4. **A 2. kapu a régi, kiadott lapok régi bevezetőit nem ismeri fel** (a régi szöveg nem a mai sablontábla mondata),
   ezért az ottani „üres blokk” jelölők „nem üres”-nek számítanak; a mai generátor kimenetére ez nem hat. Ha a régi
   lapokon is kell a jelzett_hiany, a kaput a régi sablonokkal bővíteni kell — ezt most nem tettem meg (álpozitív-
   kockázat).
5. **A kapu nincs bekötve a CI-be** (a diff csak a teszt-futtatás sorait javasolja a `.github/workflows/ellenorzes.yml`-be);
   a kapu önmaga `--kapu` móddal a `push_elott.py`-ból vagy külön CI-lépésből hívható, ha az orkesztrátor úgy dönt.
