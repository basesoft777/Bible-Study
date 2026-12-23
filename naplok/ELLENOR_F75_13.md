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

## D. `1Moz_9v18-29_bovitett` — PR #1476, TM1.4

**Ítélet: RENDBEN** (a (c) olvasat kivételének besorolása a kapitányé)

Tartomány: `bca25fbc6..4e56a66f1` (`git merge-base origin/main` alapján)

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 1. leletek | OK | `genezis/1Moz_9v18-29_bovitett.md:106, :142, :144` | A „sok értelmező” a Sodból és a 4. szakaszbeli párjából is kikerült; az Ef 2:13 levezetést és feltételt kapott; az Összegzés is igazodott. |
| 2. kivétel | OK | – | Név, „Alkalmazás”, „nem azonosítva”, „sok értelmező”: csak az új verziósorban. Charles Capps és a záró Derek Prince-mondat kikerült; a kimondott szó teremtő erejéről szóló gondolat máshol nem áll. A Noé-*toledot* zárómondata helyesen megmaradt. |
| 3. Sod | OK | `:106` | Kétszeresen feltételes („Ha Sém sátrai …”, „Ha ez az olvasat áll …”). A Peshat (27. v.) és a Drash („Sém Istene”, 26. v.) valóban tartalmazza, amire hivatkozik. Új név vagy új következtetés nincs. A 142. sor jelölése „tipológiai, feltételes”. |
| 4. számok | OK | `:142` | `tsk "1Móz 9:27"`: n=13, Ef 2:13 Votes=1. A proveniencia-sor valódi. Strong-szám nem változott. |
| 5. hatókör, verziósor | OK | `:3–7` | A v2 sor érintetlen. A v3 minden leletet megnevez; az Összegzés igazítását nem említi külön (a naplóban szerepel). |
| törölt sorok (11) | OK | – | Sod 1, (c) olvasat sora 1, 4. szakasz 2, Alkalmazás-rész 6, záró mondat 1. `TÖRLÉS-SZÁNDÉKOS` sor a commitban. |
| tan. 5. | OK | `:110–114` | A megmaradt ⚠️ olvasatoknak van képviselőjük (Goldenberg, Wenham, Hamilton, Bassett, rabbinikus hagyomány). |

**A külön kérdés: a kivett (c) olvasat, tények**

1. **A kivett szöveg:** „(c) mások a naplóban már ⭐ küszöbön túli "bűn következményeinek gyűrűzése" motívum egy újabb, nemzedéken átívelő megnyilvánulásaként értik.”
2. **Képviselő:** a tanulmányban nem volt, sem névvel, sem forrással; csak „mások”. A forráslapon ehhez a tanulmányhoz nincs szakasz. A forráslapban és a T0-ban Kánaánra, Khámra, a 9:18-ra és a 9:25-re 0 találat (`grep`). Az audit ezt a pontot az 5. szempontból OK-nak jelölte, megjegyzés nélkül.
3. **Mi volt az állítás:** a „mások” a projekt saját motívumára hivatkozott, tehát a szöveg a projekt megfigyelését adta névtelen értelmezőknek. A motívumnapló a 9:25-öt ma is a motívum lexikai tagjaként tartja számon („kizárólag a *arar*-lánc lexikai tagjaként”, 485. sor), így a kapcsolat a kivétellel nem vész el a repóból.
4. **Épül-e rá más mondat:** nem. A „gyűrűz” szó a bázison egyetlen sorban állt, magában a (c)-ben; a fejen 0 találat. A Remez, a Drash, a Sod, a kereszthivatkozások és a motívumlista nem hivatkozik rá.
5. **Kerek-e a pont a kivétel után:** igen. Az (a) és a (b) két külön választ ad, mindkettőnek van képviselője, a mondat ponttal zárul, és „(c)”-re utaló hely nem maradt.
6. **Hatókör:** az F75_IRANYITAS 3. pontja vitás állításra szól („ha nincs … igazolt képviselője, az állítás kimarad”), az 5. pontja a hatókört „az audit leletei és a fenti kivétel”-ben adja meg. A menet a DT-F75s-ben és a naplójában is jelezte a lépést.

Tájékoztatás:
- Az Ef 2:13 idézete („kik régen”) és a 9:26 idézete eltér a repó Károli-szövegétől („kik egykor”; „Sémnek Istene”). Régi hiba, naplózva.
- A TSK-mondat új, forrással jelölt kiegészítés a javított soron; a Votes=1 súlyt a szöveg kiírja.
- A 27. v. „lakozzék” igéjének alanya Isten is lehet; a tanulmány ezt nem említi. A menet naplózta.
