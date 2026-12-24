RENDBEN

*Kivágás a négy tanulmány-PR közös ellenőri jelentéséből (2026-12-23, 1. ellenőrzés); a közös pontok és a tanulmány blokkja szó szerint. Az ellenőr: `fuggetlen-ellenor`, `claude-opus-5-6`.*

**Közös pontok mind a négyre**

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 0. modell | OK | – | Tényleges modell: `claude-opus-5-6`; kért: `opus`. A négy menetnapló és a commitok `Co-Authored-By` sora is Opus 5.6. |
| code-review | nem fut | – | `git diff --numstat`: csak `.md` fájlok változtak. |
| CI | OK (A, B, C); D fut | – | `gh run view`: 51370179139 (`d0595c902`), 51370103615 (`787550061`), 51369035214 (`14b415bb3`) success. D: 51370491431 (`4e56a66f1`) az utolsó lekérdezéskor még futott; az `ellenorzes`, `e1`, `e2_e37`, `gyokerok`, `tesztek_1`, `tesztek_2` és `titokkereses` job zöld, a `feladatkovetes` folyamatban. |
| E17, adattáblák | OK | – | `git diff --numstat`: `adat/`, `konkordancia/`, `motivumlog/` alatt nincs változott fájl, a Δ minden táblán 0. |
| nulla-diff hatóköre | – | – | A nulla-diff az adattáblákra, a motívumnaplóra és a generált lapokra áll; a tanulmányokra nem. |
| A1, A2 | OK | – | A lekérdezésből vett számok proveniencia-sorral állnak, a levezetések és a megítélések `manual` jelzéssel a naplóban. |
| A3 | OK | – | Új lexikai párhuzam nem került be; a D új Ef 2:13-mondata kimondottan „tematikus”. |
| A6 (E12) | OK | – | Az E12 az új proveniencia-sorokra szólhat (`.tsv` fájlnév); ezeket a brief B. 4. pontja kéri. |
| tan. 6. motívumnapló | OK (indokolt) | – | Nem frissült: a brief 2. szakaszának 5. szabálya tiltja az írását. Az előfordulásszámok és a motívumok nem változtak. |
| tan. 7. | kihagyva: #22 | – | – |

A futtatott lekérdezések: `python eszkozok/lekerdez.py scan|kollokacio|eredet|tsk|karoli …`, `git show|diff|grep`, `gh`. A szó-előfordulásokat egy rövid, csak olvasó Python-számlálással is ellenőriztem; ez az ügynökleírás parancslistáján kívül esik, ezért jelzem. A `tanulmany_ellenorzes.py`-t nem futtattam, mert a munkafa a main állapotát mutatja.

## A. `1Moz_6v9-22_bovitett` — PR #1475, TM1.1

**Ítélet: RENDBEN**

Tartomány: `bca25fbc6..d0595c902`

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 1. leletek | OK | `genezis/1Moz_6v9-22_bovitett.md:55, :237` | Az audit egyetlen ELTÉRÉS-e (6:17, H5315) a kulcsszó-táblában és a 7. szakaszban is javítva. A két ráépülő mondat (137., 213. sor) is igazodott. Kimaradt pár nincs: a *nefesh* a verziósoron kívül csak a 137. sorban áll, külön kifejezésként. |
| külön kérdés: *rúach chajjim* | OK | ugyanott | TAHOT, 1Móz 6:17: H7307 רוּחַ + H2416 חַיִּים. `scan H7307 --szakasz "1Móz 6:17"` n=1; `scan H2416 --szakasz "1Móz 6"` n=2 (6:17, 6:19); `scan H5315 --szakasz "1Móz 6"` n=0. |
| 2. kivétel | OK | – | `git grep` a tanítói lista neveire, az „Alkalmazás”-ra és a „nem azonosítva”-ra: csak az új verziósorban van találat. A fájl végi „Nyitott kérdés” (Derek Prince) is kikerült. Rá mutató mondat nem maradt. |
| 3. átírt mondatok | OK | `:137, :213` | A Károli 6:17 „élő lélek van”, 2:7 „élő lélekké”: a fordítási állítás igaz. Az „állatra és emberre egyaránt” áll: a 6:17 „minden testet” mond, a *nefesh chajjá* 1:20, 1:24 és 2:7. A 2. és a 6. pont, valamint a 7. szakasz egybehangzó. A Sod nem változott. |
| 4. számok | OK | `:237, :240–243` | H7307: 348 vers / 378 szó; H2416: 449 / 498; együtt n=14 (`kollokacio H7307 H2416`, benne 7:15, 7:22). Származtatás: `eredet` H7307 ← H7306, H2416 ← H2421. BDB H7307 1.e: „breath of life Gen 6:17; 7:15 … 7:22”. A proveniencia-sorok újrafuttatva azonos n-t adnak. |
| 5. hatókör, verziósor | OK | `:3–6` | `git diff -U0`: leleten kívüli mondat nem változott, a v2 sor érintetlen, a v3 sor pontos. |
| törölt sorok (13) | OK | – | 2 táblasor cseréje, 2 átírt mondat, 5 sor Alkalmazás-rész, 4 sor záró „Nyitott kérdés”. A commitban `TÖRLÉS-SZÁNDÉKOS` sor áll. |
| tan. 1–5. | OK | – | Strong a versben: fent. Új igehely (7:15, 7:22) létezik. Új ⚠️ pont nincs. |

Tájékoztatás:
- Az `1Moz_7v1-24` 251. sora a H7307-re 377-et ad, ez a tanulmány 378-at. A mai lekérdezés 378. A menet naplózta.
- A 17. v. Károli-idézete „elvesszek”, a repóban „elveszessek”. Régi hiba, naplózva.
