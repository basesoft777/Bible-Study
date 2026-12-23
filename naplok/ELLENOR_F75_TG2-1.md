ELTÉRÉS: 1 tétel

*Kivágás a közös ellenőri jelentésből (2026-12-23, 1. ellenőrzés); a közös pontok és a tanulmány blokkja szó szerint. Az ellenőr: `fuggetlen-ellenor`, `claude-opus-5-6`.*

## Közös rész

- **Tárgy:** PR #1493, F74 TG2.1, `F74_TANULMANY_JAVITAS_GEPI_BRIEF.md` 2. rész; tartomány `c1326c3ae..80400e816`; szint: teljes.
- **Modell:** kért `opus`, tényleges `claude-opus-5-6`; egyezik. A menetnapló és a commitok ugyanezt a modellt nevezik meg; adattábla `modell` mezőjét a diff nem érinti.
- **CI:** `gh pr checks 1493`, futás 51399230915, `headSha` = `80400e8165d5…` (a vizsgált fej). Bukott job: nincs. Az `allo-draft` kihagyva. A PR állapota: `MERGEABLE`, `CLEAN`.
- **Korlátok:**
  - A `futtat.py`-t nem futtattam újra, a CI erre a fejre lefutott.
  - `/code-review` nem futott: a diffben csak `.md` fájl van.
  - A `teszt_tanulmany_kinyer.py` a CI vizsgált naplóiban nem szerepel, ezért helyben futott, a fő munkafán (`f24cdf84a`), nem a fejen. Az eredmény átvihető: a teszt, a kinyerő és a 2. sablon 4/b. szakasza a fejen azonos (az utóbbi sha256-ja `7e7a3342…` mindhárom állapotban).
  - A „23 tanulmányon 0 E20-találat” állítást külön, tanulmányonként nem mértem.

## A. TG2.1 — PR #1493

**Ítélet: ELTÉRÉS: 1 tétel**

### Tételek

**1. Az alap sablon két további szabálya kimaradt a 2. sablonból, a napló viszont csak három hiányzó mondatot nevez meg.** (kis súly)

- **Hely:** `sablonok/2_PaRDeS_bovitett_sablon.md:127` (Remez) és `:131` (Sod); `naplok/TANULMANY_JAVITAS_GEPI_sablon.md`, „Az alap sablon három mondata” szakasz.
- **Idézet, Remez.** Alap sablon: „csak azonosítás, következtetés **vagy alkalmazás** nélkül”. 2. sablon: „következtetés nélkül”. Az alkalmazás tiltása hiányzik.
- **Idézet, Sod.** Alap sablon: „*(tudatosan tömör, **néhány mondatos**; fegyelmezett)* Elrejtett spirituális titok, mélyebb kinyilatkoztatás **Isten természetéről vagy országáról**”. 2. sablon: „*(tömör, fegyelmezett)* — csak a … rétegekből ténylegesen levezethető mélyebb igazság”. A Sod tárgya és a terjedelme hiányzik.
- **Bizonyíték:** `git grep -n -i -E 'Isten természetéről|alkalmazás nélkül' 80400e816 -- sablonok`: egyik mondatrész sem áll élő sablonban. A gyorsreferencia Remez- és Sod-sora sem tartalmazza.
- **Miért tétel:** a brief 2. része és a 4. lépés ⛔ pontja minden hiányzó normatív mondatra szól. A kapitány csak a naplóban felsorolt háromról dönthetett. A `PaRDeS_gyorsreferencia.md:43` („tartalma a Tanulmány sablonban”) emiatt nem egészen pontos.
- **Javaslat:** a kapitány döntsön. Vagy bekerül a két hely szó szerint a 3. pontba, vagy a napló és a DT-F74d egy sorban kimondja, hogy szándékosan marad ki.

### A hét kérdés

| Pont | Eredmény | Fájl:sor | Parancs / indok |
|---|---|---|---|
| 1. Archív alap sablon | OK | `archivum/sablonok/1_PaRDeS_alap_sablon.md:1-3` | A régi fájl és az új a 4. sortól: mindkettő sha256 `8d44a36c…`. Az ARCHÍV fejléc megvan: dátum, DT-F37-1, #74, v26. |
| 2a. „Alap sablon” hivatkozás | OK | `2_…:3,15`; `PaRDeS_gyorsreferencia.md:3,43` | A 2. sablonban csak verziósorban áll. A gyorsreferencia 43. sora a brief által előírt állapotsor. |
| 2b. Tanítói nevek | OK | – | Keresés a fő nevekre (Prince, Capps, Hagin, Copeland, Osborn, Mumford, Basham, Baxter, Simpson, Oral Roberts) a két fájlban: 0 találat. |
| 2c. Alkalmazás pont | OK, megjegyzéssel | `PaRDeS_gyorsreferencia.md:169` | A 2. sablonban nincs. A gyorsreferenciában egy élő „(5) Alkalmazás” maradt; a 4. sablont írja le, amely ma is tartalmazza. A napló és a DT-F74d (3) megindokolja. |
| 2d. A négy hivatkozott hely | OK | `2_…:77-91`, `:274-281` | Az 1. pont, a Hermeneutika és a Történelmi kontextus szó szerinti. A Bibliai nyelvek zárójeles mondata a 2. pontra mutat (DT-F74d (1)). |
| 2e. Elveszett szabálytartalom | **ELTÉRÉS** | `2_…:127,131` | 1. tétel. A terminológiai, a konfliktuskezelési és az önellenőrzési szabály megvan. |
| 3. Három átvett mondat | OK | `2_…:125,127,129` | A Peshat, a Remez és a Drash szövege karakterre egyezik az alap sablonéval, a saját rétegénél áll; ellentmondás nincs. |
| 4. „Vitatott pontok jelzése” | OK | `2_…:283` | A szabály mind a négy hangot megnevezi (szövegmagyarázó, tudós, rabbinikus, egyházatyai), forrást kér, és az állítás kimarad, ha nincs képviselő. Egyezik a DT1244 (3)-mal és az `F75_IRANYITAS.md` 3. pontjával. |
| 5a. Címsorok, E20 | OK | `2_…:69-287` | A `## ` címsorok listája a két végponton azonos (sha256 `8bda6b63…`), az E20 ebből olvas. |
| 5b. Tesztek | OK | – | `test_tanulmany.py` a CI `tesztek_2` jobjában: 40 teszt, OK. `teszt_tanulmany_kinyer.py` helyben: 29 teszt, OK. |
| 5c. Címsor-példák | OK | `2_…:363` | A `Zsolt` és a `Zsid` rövidítést a `tanulmany_regiszter.py` a Károli-könyvnevekből felismeri (kódolvasás alapján, futtatás nélkül). |
| 6. A régi út hivatkozásai | OK | – | `git grep 1_PaRDeS_alap 80400e816`: a naplókon kívül minden élő mutató az archív útra áll. A régi út csak az F74-brief feladatleírásában maradt (57., 119. sor); a kapitány szerint a brief szövege nem változik. E27: nincs erre szóló találat. |
| 7a. Hatókör, írási jog | OK | – | 9 fájl. A terv 9.2 TG2.1 sorában áll hét; az F74-briefet és a `GitHub_feltoltesi_workflow.md`-t a kapitány engedélyezte a PR-ban. |
| 7b. Döntésfájl | OK | `dontesek/uj/f74-tg2-1.md:1` | Az ág nevét viseli, helyőrzője DT-F74d, az irányítófájl szerint. |
| 7c. `TÖRLÉS-SZÁNDÉKOS` | OK | – | Mindkét tartalmi commitban (`d3a5eea0b`, `80400e816`) áll, indokkal. |
| 7d. Magyar szöveg | OK | – | A diff új szövegében nyelvi hibát nem találtam. |

### Kötelező ellenőrzőlista

| Pont | Eredmény | Indok |
|---|---|---|
| Törölt tartalom | OK | 2. sablon: az Alkalmazás pont 3 kérdéssel, a „Forrás” bekezdés, a tanítói keresés 5 lépése. Gyorsreferencia: 2 Alkalmazás-sor, a tanítói szakasz, egy félmondat a tematikus sorból. A napló „Törölt helyek” szakasza felsorolja. |
| Kulcstartomány | nem érintett | Nincs adattábla a diffben. |
| „Nulla-diff” hatóköre | OK | Az archív fájl fejléc alatti szövegére és a 2. sablon címsoraira igaz; a 2. sablon és a gyorsreferencia szövegére nem. |
| Adattáblák sorszáma | OK | `git diff --numstat -- adat konkordancia '*.tsv'`: üres, Δ = 0. |
| A brief ⛔ pontja | részben | A gazda megállt és kérdezett, de a kérdés nem volt teljes (1. tétel). |
| A1–A6 | OK / nem érintett | A diff nem hoz tanulmányt, igehelyi vagy szótári állítást. A4: a Sod levezethetőségi szabálya a sablonban megmaradt. |

### Élő hivatkozások a megszűnt pontokra (utófeladat, nem tétel)

A naplóban szerepel:

- `sablonok/PaRDeS_tanitok_lista.md:5` és `:7`: a 2. sablon Alkalmazás pontjára és tanítói módszerére mutat.
- `sablonok/4_PaRDeS_tematikus_sablon.md:217`: „A Tanulmány sablon logikája szerint”; ide tartozik a `:145` (P7), a `:219` és a `:347` (Q5) is.
- `.claude/agents/fuggetlen-ellenor.md:62`: az A5 pont a jóváhagyott tanítói listát kéri számon.
- `naplok/CI_E5_teszt.py:173`: a régi utat keresi.

A naplóból hiányzik, a TZ1 listájára javaslom (egyik sem a 2. sablon pontjára mutat, hanem a tanítói listára vagy a tanítói részre):

- `.claude/agents/tanito-kereso.md:3` és `:9-10`: a tanítói listából dolgozik; a lista archiválásakor üresre mutatna.
- `sablonok/6_PaRDeS_lexikon_oldal_sablon.md`, a „Miért fontos ez ma?” pont (kb. 386–388. sor): nevesített tanító említését engedi.

### Megjegyzések (nem tételek)

- Az archív fájl fejléce csak a négy hivatkozott helyet nevezi meg, a később átvett három mondatot nem.
- A 6. pont új mondata szerint a kimaradó állítás helyére hiányjelölés sem kerül, a 4/b. pont vita-sora viszont `üres — [ok]` jelölést kér. A kettő más helyre szól (olvasói szöveg, illetve gépi blokk), ezért nem ellentmondás; egy félmondat egyértelművé tenné.
