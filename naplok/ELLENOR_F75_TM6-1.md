ELTÉRÉS: 7 tétel

Brief: `TM6_FELADAT.md` (F75 TM6.1), a szabályok: `naplok/F75_MENET_BRIEF.md`, `naplok/F75_IRANYITAS.md`. Tartomány: `5ab0727463c73ad9f928080ad8a04439c7d36b57..91ffed4e35606f26d908e0c0f672433c0ce4b5fe` (PR #1502). Szint: teljes. Ellenőr modellje: `claude-opus-5-6` (a kért: `opus`). A kicsekkolt fej (`D:\Claude\Bible-Study\f75-tm6-1`) egyezik, a munkafa tiszta.

Súlyos hiba (téves szám, hibás idézet, megdőlt érv vagy Sod, változott motívumhatár) nincs a leletek között. A hét tétel közepes vagy kis súlyú.

## Eltérések, súlyosság szerint

1. **Elveszett lelet (közepes).** `genezis/1Moz_3v7-24_bovitett.md`, a törölt fájlvégi szakasz (a régi 270–280. sor).
   - A törölt szöveg kimondta, hogy a H5903 az 1Móz 3:7 mellett a **3:10-ben és a 3:11-ben** is áll. Ez most sehol nincs a tanulmányban: a `3:10|3:11` keresés 0 találat.
   - A lelet igaz: `scan H5903` = 10 igehely, köztük 1Móz 3:7, 3:10, 3:11.
   - A napló #64 sora szerint „a tartalma a 7. szakaszban áll”; erre a részre ez nem igaz. A feladat szerint tartalmi lelet nem veszhet el.
   - Javítás a 241. sorban: „…az 1Móz 3:7 tényleges taggje **H5903** (עֵירֹם, *erom*)…” után: „, ugyanaz, mint a 3:10-ben és a 3:11-ben”. A proveniencia-sorba a H5903 lekérdezése is kell.

2. **Elszakadt visszautalás (közepes).** `genezis/1Moz_9v18-29_bovitett.md:114-116`.
   - Az új „Ki lakik Sém sátraiban” pont a Kánaán-átok félreértelmezéséről szóló bekezdés és a „Miért Kánaán kap átkot” közé került. Az utóbbi így kezdődik: „**ezen belül** is valóban nyitott exegetikai kérdés, függetlenül **a fenti félreértelmezéstől**”. Az utalás most a Sém sátrairól szóló pontra mutat.
   - Javítás: a 114. sor bekezdése a „Khám vétkének pontos természete” bekezdés után álljon; a szöveg nem változik.

3. **Új, pontatlan állítás a táblában (közepes).** `genezis/1Moz_2v8-25_bovitett.md:234`: „(μέσῳ, *meszó*; a közös szó a fa helyét jelöli)”.
   - A Jel 22:2-ben a szó az utcához tartozik: ἐν μέσῳ τῆς πλατείας αὐτῆς (TAGNT_kivonat, Jel 22:2, G1722 G3319 G3588 G4116 G0846). A tanulmány 175. sora is így mondja: „a várost átszelő utca leírásánál”. A cella ennek ellentmond, és új állítás.
   - Javítás: „(μέσῳ, *meszó*; a 2:9-ben a fa, a Jel 22:2-ben az utca közepe)”, vagy a pontosvessző utáni rész törlése.

4. **Képviselő forrás nélkül (közepes).** `genezis/1Moz_9v1-17_bovitett.md:132`: „(John Whitcomb nyomán)”.
   - Az üres visszautalás helyére puszta név került, mű és megnyitott forrás nélkül. A megnyitott források listájában (napló) nincs; a `TANULMANY_JAVITAS_01` naplója (47. sor) is azt írta, hogy a forrása nincs megadva. Ez a menetbrief B5 és a DT1244 (3) ellen van.
   - Javítás: megnyitott forrás pontos hellyel; ha nincs, az olvasat kimarad, és a pont annyi marad, hogy a szöveg a szivárvány jelentéséről szól.

5. **Megszűnt szakaszra mutató hivatkozás (kicsi).** `sablonok/7_PaRDeS_tanitoi_kereses_sablon.md:7-13` és `:50-52`.
   - A 7. sablon szerint az öt lépést és a ✅/⚠️ jelölés meghatározását „kizárólag” a 4. sablon 5. pontja hordozza. Ezt a pontot ez a PR törölte, a 7. sablonban pedig csak a lista útvonala javult. Az ARCHÍV sablon a meglévő tanítói fájlok értelmezéséhez maradt meg, de a jelölés magyarázata már sehol nincs a mai fában.
   - Javítás: a 7. sablon ARCHÍV dobozába egy mondat: „A hivatkozott módszer és a ✅/⚠️ meghatározása a 4. sablon v18-as változatában olvasható (`5ab072746`), a mai 4. sablonból kikerült (DT1244).”

6. **Két élő fájl a régi útvonallal (kicsi).** `motivumok/naplok/ISTENTISZT-001_tanitoi_kereses.md:40` és `motivumok/naplok/TEREMT-002_tanitoi_kereses.md:37` még a `sablonok/PaRDeS_tanitok_lista.md`-re mutat; a napló ezt nem említi.
   - Javítás: útvonalcsere ugyanebben a PR-ban, vagy egy sor a napló „Észrevett, nem javított” részébe.

7. **Névelő (kicsi).** `F12_TEREMT002_PROZA_BRIEF.md:133` és `F8_BRIEF.md:171`: „a `archivum/sablonok/…`”. A második commit az ilyen névelőket javította, ez a kettő kimaradt. Javítás: „az `archivum/…`”.

## Táblázat

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 0. modell | OK | `.claude/agents/fuggetlen-ellenor.md` | tényleges: `claude-opus-5-6`. A gazda sessionjének modellje (napló 1. sora, commit-lábléc: Opus 5.6) kívülről NEM ELLENŐRIZHETŐ |
| 1. lista | OK | `naplok/TANULMANY_JAVITAS_TM6_lista.tsv` | `cmp` a `maradek.tsv`-vel: bájtra azonos; 106 sor, ebből 18 MAR_JAVITVA, 88 élő (GEPIES 42, SZOVEG 25, DONTES 9, ESZKOZ_SABLON 7, MOTIVUMNAPLO 5) |
| 1. elszámolás | OK | `naplok/TANULMANY_JAVITAS_TM6.md` | gépi összevetés: a 88 élő sor mindegyike pontosan egyszer szerepel, fájl, hely és osztály egyezik; 83 javítva, 2 meghagyva, 1 javaslat, 1 elvetve, 1 a kapitányé |
| 1. a hibák párja | OK | 23 tanulmány | keresés a verziósorokon és az új NAPLO-sorokon kívül: nullázatlan Strong, `Gen N`, `1Mózes N`, „szólj”, „Basesoft”, „frissítésre vár”, „zácsár”, „céla”, „Én 7:11”: 0 találat (a 7:1-24:193 „Szóljatok” találata Károli-idézet) |
| 2. szó-előfordulások | OK | a 7. szakaszok | saját összeszámolás a TAHOT/TAGNT nyers soraiból, minden táblasoron: 153 egyezik, a maradék 5 jelzés csak eltérő írásmód (pl. „H0699: 9 / H8064: 421”), a számuk az is jó; elavult szám 0 |
| 2. igehely és szó | OK | NAPLO-sorok | az `n` mindenhol igehelyszám, a szószám zárójelben áll (pl. H1980 n=1349, 1549 szó; G1484 n=153, 165 szó); nem keverednek. Az oszlop neve: „(szó)” |
| 2. idézetek | OK | – | `lekerdez.py karoli`: 1Móz 6:17, 9:26, 9:27, 10:32; 4Móz 3:7, 3:8; Ef 2:13; Róm 16:20; Zsid 7:2; Jel 22:1, 22:2: mind egyezik (a „a mi/ami” típusú, régebbi írásmód-eltérés nem számít) |
| 2. igehelyek | OK | – | `scan H8669`: 1Móz 3:16, 4:7, Én 7:10; `scan H6031 --szakasz "1Móz 16"`: 16:6, 16:9; `scan G1504`: 20 igehely, az Ef 4:24 nincs köztük; 4Móz 3:7 és 3:8: H5647 és H8104 is áll bennük; a Károli-KH a Róm 16:20-nál az 1Móz 3:15-öt adja |
| 2. proveniencia | OK | – | az újrafuttatott lekérdezések ugyanazt a `scope`, `forras`, `n` értéket adták; az időbélyegek (21:36–21:37Z) a commit elé esnek (21:39:58Z) |
| D1 Melkizedek kiléte | OK | `1Moz_14_bovitett.md:100, 158, 189` | a három név marad, a pont megjegyzés; a tanulmányban nincs ⚠️ pont, a 158. sor ezt írja |
| D2 1Móz 15, 13 | OK | – | az érintett helyen nincs változás |
| D3 teremtési napok | OK | `1Moz_1v2-2v3_bovitett.md:229-230` | megnyitva: Keil–Delitzsch, 1Móz 1:5: „as simple earthly days”; Ellicott (R. Payne Smith): „not a period of twenty-four hours, but an œon, or period of indefinite duration”. A két olvasat maradt. Morris és Ross kivétele több a döntés szövegénél, a DT-F75zc kimondja |
| D4 „tudatos eszközök” | OK | `1Moz_3v1-6_bovitett.md:45, 132, 149` | mindhárom helyen kikerült |
| D5 Gilgames | OK | `1Moz_3v1-6_bovitett.md:136` | megnyitva (ancienttexts.org, Kovacs, XI. tábla): „A snake smelled the fragrance of the plant, silently came up and carried off the plant”. A 26. sor Adapa-említése általános háttér, nem a kígyós jelenet |
| D6 „lakozzék” | OK (a hely: 2. tétel) | `1Moz_9v18-29_bovitett.md:114` | megnyitva (biblehub, 9:27): Barnes Jáfetet veszi alanynak; a Pulpit-féle jegyzet Keilt és Delitzschet is ide sorolja; Gill: Onkelosz: „cause his Shechinah … to dwell”, „as Jarchi”. A Sod szövege nem változott |
| D7 Zsid szerzője | OK | `Zsid_4v12_bovitett.md:18` | megnyitva: Tertullianus, *De pudicitia* XX.: „an Epistle to the Hebrews under the name of Barnabas”; ISBE: „Harnack has argued … joint authorship by Priscilla and Aquila”, „Apollos has found favor with many scholars from Luther downward” |
| D8 Metusélah | OK | `1Moz_4v25-5v32_bovitett.md:128, 209` | Morris kikerült, a pont kerek, a névsor igazodik; 187 + 182 + 600 = 969 (5:25-28; 7:6) |
| SZOVEG | ELTÉRÉS (1., 3., 4.) | l. fent | a többi átírás új állítást nem hoz; a 10–11 Szemiramisz-anyagából minden adat megmaradt a 3/d-ben (`:136-142`) |
| Érv, Sod | OK | – | a Sod-rétegben egy változás: `1Moz_3v7-24_bovitett.md:139`, feltételes alak; ez a kért javítás |
| MOTIVUMNAPLO | OK | `PaRDeS_motivumok.md:131, 195, 280, 343, 458, 548, 557` | a darabszámok (2; 5; Efézus 5; 1Mózes 35), a küszöb és a határ változatlan; a changelogban csak az új v57 és a cím; a törölt blokkok motívumai a naplóban állnak, kivétel a *nismat rúach chajjím* javaslat, ezt a gazda jelezte, és a lelet a tanulmányban megmaradt |
| Melkizedek (a) pont | OK, egy megszorítással | `Melkizedek_tematikus.md:158` | megnyitva: Molinaeus, Cunaeus, Hottinger „supposed that in Melchisedec the Son of God Himself had appeared in human form”. Hogy ezt „a Zsid 7:3-at szó szerint véve” mondták, a forrásból NEM ELLENŐRIZHETŐ |
| Verziósorok | OK | – | mind a 23 tanulmányban pontosan egy új sor, eggyel nagyobb számmal; törölt régi verziósor 0 |
| 5. hatókör | OK, jelzéssel | – | az „Írható” listán kívül: `PaRDeS_gyorsreferencia.md`, `7_…sablon.md`, F8, F12, F37, F75, F130 brief. A 7. sablonban és az öt briefben csak az útvonal (és névelő) változott. **A gyorsreferenciában tartalom is:** az „(5) Alkalmazás” kikerült, új v13-as sorral; indokolt (a 4. sablont követi, DT-F75zc (4)), de nem puszta útvonalcsere |
| 5. tanítói lista | OK | `archivum/sablonok/PaRDeS_tanitok_lista.md` | a három fejlécsoron túl a régi és az új git-blob `diff`-je üres. Régi útvonal élő fájlban: 6. tétel |
| 5. ügynökfájlok | OK | `fuggetlen-ellenor.md:62`, `tanito-kereso.md:9` | az A5 a DT1244 (3) szerint; a `tanito-kereso.md`-ben csak az útvonal változott, a javaslat a naplóban áll |
| 5. kiadott lap, adat | OK | – | `git diff --name-only -- adat lexikon motivumok konkordancia eszkozok`: üres |
| 7. E8, E13 | OK | – | `futtat.py --valtozott … --diff-alap 5ab0727 --diff-fej HEAD --pr-cim … --commit-uzenet …`: E5 0, E8 0, E16 0, E26 0; E13 195 JELENTES, HIBA nélkül |
| CI | OK | – | `ellenorzes` futás 51449088844, `headSha` = head, minden job `success` |
| A1, A3 | OK | – | az Ef 4:24 mindenhol tematikus jelölést kapott; a képviselők forrása másodlagosként megnevezve |
| A2 | OK | napló, „Nyitva” | a két nyitott tétel valóban nyitott |
| A4 | OK | – | l. „Érv, Sod” |
| A5 | ELTÉRÉS (4.) | `1Moz_9v1-17_bovitett.md:132` | l. fent |
| A6 | OK | – | az E12/E13 jelzései közül a mintában látottak régi, nem érintett sorok |
| code-review | nem fut | – | a diffben nincs kódfájl |

## 6. keresés: tanítói nevek, „Alkalmazás és tanítványság”, „képviselő nem azonosítva”

**A 23 tanulmányban a verziósorokon kívül 0 tanítói hivatkozás.** A nyers találatok mind a fejlécbeli verziósorok folytatásai (`1Moz_13v1-18:9-10`, `1Moz_15:7-8, 13`, `1Moz_1v1:7`, `1Moz_1v2-2v3:10`, `1Moz_2v4-7:8`, `1Moz_2v8-25:9`, `1Moz_4v1-24:9`, `1Moz_4v25-5v32:8`, `1Moz_6v1-8:9`, `1Moz_6v9-22:7-8`, `1Moz_9v1-17:7`, `1Moz_9v18-29:9`), illetve a „tanítói” köznév (`1Moz_16:106`, `1Moz_7v1-24:219`). „képviselő nem azonosítva”: 0.

A `tematikus_lezart/Melkizedek_tematikus.md` (nem a 23 között) találatai:

| sor | tartalom | tanítói hivatkozás-e |
|---|---|---|
| 27 | „nevesített tanítói keresés”, a készülés története | név nélkül utal rá |
| 179 | 4. pont: „Derek Prince nevesített alkalmazásában” | igen |
| 185, 187 | 5. pont címe: „Alkalmazás és tanítványság”, „A nevesített tanítói egyezés-keresés eredménye” | igen, a rész címe |
| 195 | Derek Prince, négy átirat ismertetése | igen |
| 196 | Hagin, Copeland, Capps, Roberts, Osborn, Wigglesworth: hiányjelzés | igen |
| 198, 200, 201 | alkalmazási kérdések, „Prince tanítása szerint” | igen |
| 202 | 3. alkalmazási kérdés, név nélkül | az Alkalmazás rész része |
| 209 | 6. pont: „Derek Prince ✅” | igen |
| 219 | Q5: „Derek Prince ✅, öt … gap” (a 196. sorban hat név áll) | igen |
| 238 | záró önellenőrzés: „✅ Prince” | igen |

## Kötelező ellenőrzőlista

1. **Törölt sorok:** elavult naplóblokkok nyolc tanulmányban (6:1-8, 6:9-22, 7:1-24, 8:1-22, 9:1-17, 9:18-29, 13:1-18, 4:25–5:32) és egy önellenőrző sor (10–11); „NEM tett meg” záradék három tanulmányban (3:7-24, 4:25–5:32, 9:18-29); fájlvégi Strong-megjegyzés (3:7-24; 1. tétel); „Új motívum” bekezdés (2:8-25); áthelyezett 3/d és a kétszer álló Szemiramisz-bekezdés (10–11); Copeland-pont (Melkizedek); a 4. sablon 5. pontja. A többi törlés sorcsere.
2. **Kulcstartomány-lefedettség:** nem értelmezhető, adattábla nem változott.
3. **Nulla-diff hatóköre:** `adat/`, `lexikon/`, `motivumok/`, `konkordancia/`, `eszkozok/`. Nem vonatkozik a `motivumlog/`, `genezis/naplok/`, `sablonok/`, `.claude/agents/` fájljaira.
4. **Adattáblák sorszáma:** minden `adat/` és `konkordancia/` tábla Δ = 0; bontási napló nem kell.
5. **Megállási pontok:** érv, Sod, motívumhatár nem dőlt meg, megállási ok nem volt.

## Nem eltérés, a kapitánynak

- `1Moz_7v1-24_bovitett.md:171, 235, 262`: „Whitcomb & Morris” maradt, miközben Henry Morris két másik tanulmányból kikerült; a gazda jelezte.
- A Melkizedek-tanulmány 5. pontja a szerkesztő szavára vár.
- A 2. sablon 299. sorában az oszlop neve még „Teljes-előfordulás”; a gazda jelezte, a fájl nem volt írható.

## Az ellenőrzés módja

- A `Write` kapuja szkriptfájlt nem enged az ellenőrnek, ezért a méréseim ékezet nélküli, fájlba nem írt Python-kóddal futottak; szkript nem maradt.
- A külső oldalakat `curl`-lel nyitottam meg; hét letöltött oldal áll az `ell1502\web` mappában. Repófájlt nem írtam.
- Ágoston *Isten városa* XV–XVI. könyvét nem nyitottam meg: a napló állítása (a Noé-szövetségről nem szól) NEM ELLENŐRIZHETŐ. A hivatkozás kivétele ettől függetlenül helyes.
