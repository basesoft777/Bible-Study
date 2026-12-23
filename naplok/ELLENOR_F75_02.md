ELTÉRÉS: 1 tétel

*Kivágás a több tanulmány-PR közös ellenőri jelentéséből (2026-12-23, 1. ellenőrzés); a közös pontok és a tanulmány blokkja szó szerint. Az ellenőr: `fuggetlen-ellenor`, `claude-opus-5-6`.*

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

## B. `1Moz_14_bovitett` — PR #1474, TM1.2

**Ítélet: ELTÉRÉS: 1 tétel** (és 1 NEM ELLENŐRIZHETŐ, kapitányi döntésre)

Tartomány: `bca25fbc6..787550061`

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 1. leletek | OK | `genezis/1Moz_14_bovitett.md:64, :179` | Az öt lelet elszámolva; a 14:22 mindkét táblában javítva. H5375 a naplósoron és a verziósoron kívül nem maradt. |
| külön kérdés: 14:22 | OK | `:64, :179, :181` | TAHOT: H7311 הֲרִימֹ֨תִי, `ha.ri.Mo.ti`, és H3027 יָדִ֤. A tanulmány alakja (הֲרִימֹתִי, *harímóti*) ezzel egyezik, a jóddal együtt; a brief jód nélküli alakja a pontatlan. `scan H7311`: 185 vers / **190 szó**; `scan H3027`: 1447 / 1619; `scan H5375 --szakasz "1Móz 14"` n=0. BDB H7311 1.a idézi a Gen 14:22-t. „Primitív”: `eredet` H7311 „a primitive root”, H3027 „a primitive word”. |
| külön kérdés: a Sod bájtra azonos | OK | `:94–96` | A Sod-szakasz md5-je a bázison és a fejen azonos (`d132d951…`); a diffben nem szerepel. |
| 2. kivétel | OK | `:1, :138, :158, :189` | Név, „Alkalmazás és tanítványság”, „nem azonosítva”, „krisztofánia”, „karizmatikus”: csak a v2 és a v4 verziósorban. A címrész, a patrisztikus rész visszautalása és az önellenőrző tétel is kikerült. |
| **2–3. a Sod mutatója** | **ELTÉRÉS (1)** | `:96` ↔ `:100` | A Sod így kezdődik: „Ha Melkizedek megjelenése valóban Krisztus-előkép (**lásd a ⚠️ pontot lent**)”. A ⚠️ pontból a krisztofánia-olvasattal együtt kikerült minden, ami Krisztushoz köti Melkizedeket; ma csak a genealógia hiányáról szól. Az olvasó a feltételre nem talál választ ott, ahová a szöveg küldi. A Sod a DT1243 szerint nem írható, és a menet a következményt nem jelezte. Lehetséges irányok: a mutató az 5. pontra cserélve (ott áll az egyházatyák „előképe” olvasata), a szerkesztő engedélyével; vagy a hiány elfogadva. |
| **külön kérdés: „ingyen, kérés nélkül”** | **NEM ELLENŐRIZHETŐ** (döntést kér) | `:96` | Idézetek és mérlegelés a táblázat alatt. |
| 3. átírt mondatok | OK | `:100, :158` | A Zsid 7:3-idézet most szó szerint a Károli: „sem napjainak kezdete, sem életének vége nincs” (`karoli "Zsid 7:3"`). A tudósok olvasata tartalmilag változatlan. Új név vagy Sod-tartalom nincs. |
| 5. hatókör, verziósor | OK | `:3` | A v3 és a v2 sor érintetlen, a v4 pontos. Leleten kívüli mondat nem változott. |
| törölt sorok (27) | OK | – | Cím 1, táblasor 2, ⚠️ pont 1, patrisztikus sor 1, 6. pont ismétlése 1, Alkalmazás-rész 20, önellenőrző sor 1. `TÖRLÉS-SZÁNDÉKOS` sor a commitban. |
| tan. 5. ⚠️ képviselő | OK | `:100` | Wenham, Mathews, Hamilton megnevezve (mű nélkül, mint eddig). |
| ⛔ | nincs | – | A Sod feltételes; DT62 (b), DT1243. |

**Az „ingyen, kérés nélkül” fordulat.**

- A Sod (megmaradt): „**a kenyér és a bor**, amelyet egy név szerint nem genealogizált, örökkévalónak tűnő király-pap ad — ingyen, kérés nélkül, mielőtt bármit kapna — előlegezi azt a mintát, amelyet Jézus az utolsó vacsorán betölt.”
- A kivett tanítói ismertetés (Derek Prince): „Melkizedek viszont **kérés nélkül, elsőként** ad kenyeret és bort Ábrámnak — ugyanazokat az elemeket, amelyeket Jézus az utolsó vacsorán az új szövetség jeleivé tesz.”

Három elem közös: a „kérés nélkül” szó szerint, az elsőként adás, és az utolsó vacsora. Ez a maradék mellett szól. A saját megállapítás mellett szól, hogy az elsőként adás a versrendből következik (14:18 előbb, 14:20 a tized), a Peshat pedig maga írja: „nem harci zsákmányt kér, hanem kenyeret és bort hoz”. Az utolsó vacsora-párhuzamnak az 5. pontban is van támasza („a kenyér és bor előképe az eucharisztiának”). A „kérés nélkül” fordulatnak viszont a P/R/D-ben nincs pontos megfelelője. A két szöveg ugyanazzal a committal került a repóba (`git log -S`, `fd08f46b8`), ezért az eredet a történetből nem dönthető el. A gondolat a tanulmányból is levezethető, a megfogalmazás közel áll a kivett szöveghez. A menet ezt a naplójában a kapitány elé tette.

Tájékoztatás:
- A „Melkizedek kiléte” ⚠️ pontban egyetlen olvasat maradt, tehát a címe vitát ígér, a szövege nem mutat be vitát. Ez az irányítás TM1.2-sorának következménye.
- Wenham, Mathews és Hamilton olvasatához a T0 sem talált forrást; az irányítás 5. pontja szerint nem tétel.
- A 7. szakasz új sorában a 2/d és a 2/e érték a régi sorból maradt, lekérdezés nélkül; ezt csak a napló mondja ki.
- A `tematikus_lezart/Melkizedek_tematikus.md` a menet naplója szerint ugyanezt a tanítói hivatkozást hordozza (nem ellenőriztem).
