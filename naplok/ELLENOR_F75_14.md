ELTÉRÉS: 1 tétel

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

## C. `Zsid_4v12_bovitett` — PR #1473, TM1.5

**Ítélet: ELTÉRÉS: 1 tétel** (enyhe)

Tartomány: `bca25fbc6..14b415bb3`

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 1. leletek | OK | `ujszovetseg/Zsid_4v12_bovitett.md:73` | Mindkét RÉSZBEN-lelet elszámolva: a *logosz* megtestesülése feltételes, a főpapi téma igehellyel és a Drashra utalva áll. |
| **külön kérdés: a feltételes alak következetessége** | **ELTÉRÉS (2)** | `:107–111` | Négy helyen következetes: Sod (73.), Jel 1:16 (97.), Összegzés (113.), Órigenész (123.). Az ötödik hely, a „Sod” kereszthivatkozása, feltétel nélkül maradt: a címe „az élő ige és a megtestesült Logosz”, a jelölése „⇒ **Ján 1:1, 14** *(beteljesedés)*”. A Sod szerint viszont „a Zsid 4:12 ezt az azonosítást maga nem mondja ki, ezért az olvasat a feltétellel együtt érvényes”. A menet a helyet látta, és meghagyta azzal, hogy a „megtestesült valóság” a Ján 1:14 saját állítása. Ez a mondatra igaz („rezonál azzal”), a „beteljesedés” jelölésre nem. A párhuzamos D menet ugyanezt a jelölést feltételessé tette („tipológiai, feltételes”). Javítás: egy szó a jelölésnél, vagy utalás a Sod feltételére. |
| 2. kivétel | OK | `:3, :143` | Név és „Alkalmazás és tanítványság”: csak a v3 és a v4 verziósorban. Rá mutató mondat, címrész vagy önellenőrző tétel nincs. A kivett gondolatok (az ige „olvas minket”, az igét hittel vegyíteni, birkózó-kép) máshol nem állnak. |
| 3. átírt mondatok | OK | `:73, :97, :113, :123` | „A szöveg azzal indokol”: a Zsid 4:14 „Lévén annakokáért nagy főpapunk … Jézus”, a 4:16 „Járuljunk azért bizodalommal”; az állítás igaz. A járulás a Drashban is áll (4:14-16). Új név nincs. |
| 4. számok | OK | `:75` | `scan G0749 --szakasz "Zsid 4:14-16"` n=2 (4:14, 4:15); `scan G3056 --szakasz "Ján 1:1-14"` n=2 (1:1, 1:14). A proveniencia-sor valódi. |
| 5. hatókör, verziósor | OK | `:3` | A v1, v2 és v3 sor érintetlen. Leleten kívüli mondat nem változott. A „három mondat a 4. és az 5. pontban” pontos. |
| törölt sorok (14) | OK | – | Sod 1, igazított mondat 3, Alkalmazás-rész 10. `TÖRLÉS-SZÁNDÉKOS` sor a commitban. |
| tan. 5., ⛔ | OK / nincs | – | Delitzsch és Bruce megnevezve, a rész nem változott. |

Tájékoztatás:
- A verziósor szerint a főpapi téma „a Drashra van visszavezetve”. A Drash a kegyelem trónját említi, a főpapot név szerint nem; a főpapot a Sod közvetlenül a 4:14-15-ből veszi. Az igehely hordozza az állítást, ezért nem tétel.
