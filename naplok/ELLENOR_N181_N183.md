ELTÉRÉS: 3 tétel

Brief: nincs (a feladat szövege: `NYITOTT_FELADATOK.md` N181 és N183 a base-en). PR: #1499. Tartomány: `b457de2bad11b448270d9c9e0507da6079de7ef7..5759c2987e8e7f6fa938a1a98d48ad3aac4aa336`. Szint: teljes. Az ellenőr tényleges modellje: `claude-opus-5-6`.

A mérések a kicsekkolt fejen, memóriában futottak (a `tabla_ir` elfogóra cserélve). A munkafa a végén tiszta (`git status --short` üres). A szkriptek: `C:\Users\bases\AppData\Local\Temp\claude\s\684881204797\scratchpad\ell1499` (`lxx.py`, `illeszt.py`, `ablak.py`, `nez.py`, `hat.py`, `ossz.py`, `sim.py`, `teszt.py`).

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 0. modell | OK | `naplok/MEGFELELO_KINYER/jelentes.md:5` | A jelentés és a három commit Opus 5.6-ot ír. A diff adattáblát, így `modell` mezőt nem ír. A saját kért modellem fejlécét a bemenet nem tartalmazza. |
| 1. N183: őrzött sorok | OK | `eszkozok/visszhang/megfelelo_kinyer.py:393,405` | `lxx.py`, mindhárom motívum: HAMART-001 4/4, ISTENTISZT-001 14/14, TEREMT-001 5/5 őrzött sor mezőnként változatlan. A régi kóddal 1/4, 0/14, 0/5. |
| 1. N183: kettős kulcs, kieső pár | OK | ua. | Kettős kulcs 0. A táblához és a régi kód kimenetéhez képest sem esik ki kulcs. Más motívum vagy forrás sora nem sérül (0). |
| 1. N183: gépi sorok | OK | ua. | A gépi sorok azonosak a régi kód kimenetével: 34/34, 6/6, 39/39. Hat HAMART-001 sor jelentése a mai táblához képest frissül (pl. „cursed (fordításra vár)” helyett „átkozott”); ez a szótár frissülése. |
| 1. mellékhatás | megfigyelés, nem a PR hibája | `megfelelo_kinyer.py:396` | Az `lxx` újrafuttatása ÚSZ-i helyekre új LXX-sorokat is felvesz: HAMART-001 +6 (Róm 8:21, Gal 3:13 kétszer, Zsid 6:8, Jel 11:18, 19:2), TEREMT-001 +9 (Luk 8:31, Róm 10:7, Jel 9–20). A régi kód ugyanezt teszi. A docstring „csak a motívum gépi LXX-sorait írja újra” mondata ezért nem teljes. Éles futás előtt szűrendő. |
| 2. N181: versazonosság | OK, az alábbi két tétel kivételével | `megfelelo_kinyer.py:133` | `ablak.py`: szótársítási modell a Károli és a Targum szövege között, versenként a ±3 szomszéddal összevetve. 14 981 / 15 123 versnél a saját vers a legjobb. A háromverses ablakokban egyetlen jelzés van (4Móz 29:20–22, ismétlődő áldozati formula). Eltolt szakasz nincs. |
| 2. határhelyek | OK | — | `nez.py`, szemre: a Tízparancsolat két szakasza (2Móz 20:1–26, 5Móz 5:5–33) és 1Móz 31–32, 2Móz 7–8, 35–36, 3Móz 5–6, 4Móz 12–13, 16–17, 25–26, 29–30, 5Móz 12–13, 22–23, 28–29, Józs 21, 1Sám 20–21, 23–24, 2Sám 18–19, 1Kir 4–5, 22, 2Kir 11–12, Ézs 2–4, 63–64, Jer 8–9, Ez 20–21, Hós 1–2, 11–14, Jóel 2–3, Mik 4–5, Náh 1–2, Zak 1–3, Mal 3–4. Könyvenként 3 véletlen vers (78) is jó. |
| **2. összevont Károli-versek** | **ELTÉRÉS** | `megfelelo_kinyer.py:149` | Három Károli-vers csak a Targum-szövege első felét kapja: 4Móz 29:39 (hiányzik az MT 30:1), Hós 1:11 (hiányzik az MT 2:3), Hós 11:11 (hiányzik az MT 12:1). Ezek a Targum-versek egyetlen kulcsra sem kerülnek (`illeszt.py`, „MT vers sehol”). Negyedik, részleges eset: az Ézs 64:1 eleje („Oh, vajha megszakasztanád az egeket”) az MT 63:19 végén áll, a kulcs csak az MT 64:1-et adja. Az összevonásokat az `f22/versosszevonas.tsv` 6., 8., 12., 13. sora tartja nyilván; ezt a táblát az N181 mintaként meg is nevezi, a kód nem olvassa. Hatás: helyes alak „nem áll a forrásban” ítéletet kap. A mai táblában e versekre nincs sor (`grep` 0 találat). A jelentés és a teszt nem jelzi. |
| **2. Zak 3:2** | **ELTÉRÉS** (kisebb) | `eszkozok/teszt_visszhang.py`, `test_targum_hianyzo_versek`; `jelentes.md` „Mi javult” | A vers szöveg nélkül marad, és a teszt ezt várt állapotként rögzíti „nincs MT-párja” indokkal. A nyers Targum Zak 3:2 megvan, és pontosan a Károli 3:2 szövege (ואמר יי ליחטא יזיף יי בך …). A térkép óvatossági szabálya üríti ki. Azonos számú párral pótolható. |
| 2. Onkelos és Jonatan ütközése | OK | `konkordancia/Targum_PD.tsv` | 15 142 sor (5846 Onkelos, 9296 Jonatan), ismételt kulcs 0, közös könyv 0. |
| 2. Ézs 9 kihagyása | OK | `megfelelo_kinyer.py:130` | A térkép 9:v → 9:v párt ad, a Károli 9:2 szövege viszont az MT 9:1. A kihagyás indokolt. |
| 3. 47 → 53 alakos sor | OK | — | `lxx.py`: régi kód 47/53, új kód 53/53. A hat új: 1Kir 18:24, 18:25, 18:26, 2Kir 5:11, Jóel 2:32, Sof 3:9. Vulgata: 99/99 mindkét kóddal. |
| 3. 15 123 / 15 144 | OK | — | `illeszt.py`: hiányzik az Ézs 9:1–20 és a Zak 3:2. A nyers táblától eltérő: 667. A régi kód eltérése a várt hiánylistától: 9311. Mind egyezik a jelentéssel. A szám a kulcs meglétét méri, a szöveg teljességét nem. |
| 3. 22 + 1 őrzött sor | OK | `adat/visszhang_megfelelok.tsv` | `modell`: 3 + 14 + 5; `kezi`: 1 (HAMART-001). |
| **4. a hat vers** | **ELTÉRÉS** (a szerző által jelzett, nyitva hagyott) | `megfelelo_kinyer.py:149` | `hat.py`: igaz mind a hatra, hogy a Károli szövege pontosan a lista első MT-versével egyezik: 1Móz 5:31 = 5:31, 50:22 = 50:22, 2Móz 35:15 = 35:15, 37:13 = 37:13, 5Móz 23:24 = 23:25, 23:25 = 23:26. A második vers mindig egy másik Károli-versé. A négy 1Móz- és 2Móz-versnél ez visszalépés, mert a régi kód ott csak a saját verset adta; az 5Móz kettőnél a régi is hibás volt. A mai táblában e hatra nincs sor. |
| 4. más több-MT-verses Károli-vers | OK | — | `illeszt.py`: a Targum könyveiben csak ez a hat kap egynél több MT-verset. Helyes összefűzés ma egy sincs; ahol kellene (4Móz 29:39, Hós 1:11, 11:11), ott a térkép csak egy verset ad. |
| 4. szűk javítás | javaslat | `megfelelo_kinyer.py:148` | Lent. |
| 5. fogyasztók | OK | `megfelelo_kinyer.py:258` | `git grep versszoveg`: a `versszoveg('targum')` hívója csak a `beolvas` és az új teszt. A `karoli_mt_terkep` másik két hívója (`f17/macula_futtat.py`, `f91_macula_hatasmeres.py`) érintetlen, a modul nem változott. Az `lxx` nem használja. |
| 5. a tábla ellenőrzése | OK | — | `megfelelo_kinyer.py ellenoriz` (csak olvas): 285 sor, 0 hiba. |
| 6. a tesztek fogják-e a hibát | OK, hiánnyal | `eszkozok/teszt_visszhang.py:361` | `teszt.py`, az új osztály memóriában cserélt kóddal: régi kód 12 bukás; csak a szűrő javítva 3; csak a kihagyás javítva 3; Tízparancsolat-kivétel nélkül 4; Ézs 9 benne hagyva 1. A hat verset és az összevont verseket egyik teszt sem méri: az „első MT-vers” változat is 0 bukás. |
| 6. hatókör | OK | — | `git diff --numstat`: pontosan 5 fájl (2/2, 75/0, 43/8, 54/0, 1/0). `git diff --check` tiszta. |
| 6. helyőrző, commit, jelentés | OK | `nyitott/uj/jolly-cerf-36fw9t.md:1` | Az `N324` illeszkedik az E26 mintájára (`szabalyok.py:1496`). A három commit magyar, tételazonosítóval kezd, `Co-Authored-By` sora van. A jelentés első tartalmi sora a mért lelet, számmal. |
| CI | NEM ELLENŐRIZHETŐ | — | `gh pr view 1499`: a PR draft, az `ellenorzes` futás (51417934772) minden feladata SKIPPED a fejen. Zöld: `lepes-jelzes`, `sablon-osztalykapu`. Az E1–E37 és az E28 e fejre nem futott a CI-ben; a megbízás szerint teljes kaput itt sem futtattam. |
| code-review (`medium`) | lefutott | — | Két lelet: a három összevont vers és a hat vers. Mindkettőt saját futással igazoltam, fent. |
| A1–A2 | OK | `NYITOTT_FELADATOK.md:129` | Az N181 maradéka valóban nyitott: 6 Targum- és 3 Vulgata-sor ellenőrizetlen (`lxx.py`). |
| A3–A6 | nem érintett | — | A diffben nincs motívum-, lexikon- vagy tanulmányszöveg. |
| Lista 1. törölt sorok | OK | — | Adatsor 0; 10 törölt sor: 8 kód, 2 átírt nyitott tétel. |
| Lista 2. kulcslefedettség | l. 2. és 3. pont | — | 21 vers szöveg nélkül, további 4 csonka szöveggel. |
| Lista 3. nulla-diff | OK | — | Az `adat/` és a `konkordancia/` nem változott. Ez nem jelenti, hogy az `lxx` éles futása ne változtatna a táblán: fent, „mellékhatás”. |
| Lista 4. sorszám-változás | OK | — | `adat/`, `konkordancia/`: Δ = 0 minden táblában. |
| Lista 5. ⛔ pontok | nem értelmezhető | — | Nincs brief. |

ELTÉRÉS-ek súlyossági sorrendben:

1. **A hat vers idegen Targum-szöveget is kap.** Hamis egyezést engedhet át, négy versnél visszalépés a régi kódhoz képest.
2. **Az összevont Károli-versek csonka szöveget kapnak** (4Móz 29:39, Hós 1:11, Hós 11:11, részben Ézs 64:1). Hamis elutasítást okozhat, és sehol nincs jelezve.
3. **A Zak 3:2 indokolatlanul marad ki,** és a teszt ezt rögzíti.

Egyik sem érint ma meglévő táblasort.

A 4. kérdéshez, a biztonságos szűk javítás a kinyerőben, a közös térkép (`macula_kk.py`) érintése nélkül:

- A lista első MT-verse mindig marad. A további MT-vers csak akkor fűzendő hozzá, ha egyetlen másik Károli-versnek sem az első párja.
- `sim.py`: ez pontosan a hat verset változtatja meg, mind a hat a saját versét kapja, a többi 15 117 kulcs változatlan.
- Az egyszerű `ertek['mt'][:1]` ma ugyanezt az eredményt adja, de egy később helyesen felvett összevonást is levágna.
- A 2. tétel ettől nem javul. Ahhoz az `f22/versosszevonas.tsv` szerinti pótlás kell: 4Móz 29:39 = MT 29:39 + 30:1; Hós 1:11 = 2:2 + 2:3; Hós 11:11 = 11:11 + 12:1; Ézs 64:1 = 63:19 + 64:1. Az utolsónál a 63:19 eleje a Károli 63:19-é, ezért ott az egész vers hozzáfűzése döntést kíván.
- Teszt: a hat vers pontos egyezése, és az, hogy ne maradjon Károli-kulcs nélküli Targum-vers a felsorolt kivételeken túl.
