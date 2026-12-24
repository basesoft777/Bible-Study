Modell: `claude-opus-5-6`. F75 TM6.1, zárómenet: a 23 régi tanulmány maradék hibái — menetnapló (2026-12-23)

**Mért lelet:** 88 élő sorból 83 javítva, 2 meghagyva (a szerkesztő 2. döntése), 1 elvetve, 1 javaslat, 1 a kapitányé; megdőlt érv, Sod-állítás vagy motívumhatár: 0; kérdés nyitva: 2 (a Melkizedek-tanulmány tanítói része, a `tanito-kereso` ügynök), mindkettő a szerkesztőnél. A független ellenőr 7 eltérést talált, ebből 6 javítva, 1 (két útvonal) jelezve; az „Észrevett” listából további 3 javítva, 1 elvetve, 1 a zárójelentésbe kerül.

*Bemenet: `naplok/TANULMANY_JAVITAS_TM6_lista.tsv` (106 sor, ebből 18 `MAR_JAVITVA`). Szabályok: `naplok/F75_MENET_BRIEF.md`, `naplok/F75_IRANYITAS.md`; a nyolc döntés a feladatleírásé (TM6.1). Ág: `claude/f75-tm6-1`. A „hely” a javítás előtti sorszám, a „#” a lista sora.*

## Hogyan készült

- A tanulmányok érintett prózaszakaszait és a környezetüket olvastam el, nem mind a 23 fájlt elejétől a végéig; ez eltér a menetbrief B1 pontjától.
- A 7. szakaszok számait külön szkript vetette össze a `TAHOT_kivonat.tsv` nyers szószámával, minden soron: pontosan a listában szereplő 25 sor avult el, a javítás után 0 eltérés.
- A szám, az idézet és a versszám friss `lekerdez.py`-futásból jön; a proveniencia-sor a tanulmány végén és lent áll.

## Elszámolás

| # | Fájl | Hely | Osztály | Állapot |
|---|---|---|---|---|
| 2 | `1Moz_12v1-20_bovitett.md` | 179 | GEPIES | **javítva**: 1548 → 1549 |
| 3 | `1Moz_14_bovitett.md` | 176 | GEPIES | **javítva**: 240 → 241 |
| 4 | `1Moz_15_bovitett.md` | 158 | GEPIES | **javítva**: 62 → 63 |
| 5 | `1Moz_15_bovitett.md` | 161 | GEPIES | **javítva**: 121 → 124 |
| 6 | `1Moz_15_bovitett.md` | 168 | GEPIES | **javítva**: 283 → 284 |
| 7 | `1Moz_1v1_bovitett.md` | 179 | GEPIES | **javítva**: 420 → 421 |
| 8 | `1Moz_1v2-2v3_bovitett.md` | 334 | GEPIES | **javítva**: 35 → 36 |
| 9 | `1Moz_1v2-2v3_bovitett.md` | 336 | GEPIES | **javítva**: 120 → 121 |
| 10 | `1Moz_2v8-25_bovitett.md` | 234 | GEPIES | **javítva**: 329 → 330 |
| 11 | `1Moz_2v8-25_bovitett.md` | 238 | GEPIES | **javítva**: 5166 → 5170 |
| 12 | `1Moz_2v8-25_bovitett.md` | 242 | GEPIES | **javítva**: 1663 → 1664 |
| 13 | `1Moz_2v8-25_bovitett.md` | 243 | GEPIES | **javítva**: 52 → 54 |
| 14 | `1Moz_2v8-25_bovitett.md` | 244 | GEPIES | **javítva**: 269 → 270 |
| 15 | `1Moz_3v7-24_bovitett.md` | 220 | GEPIES | **javítva**: 886 → 887 |
| 16 | `1Moz_3v7-24_bovitett.md` | 231 | GEPIES | **javítva**: 109 → 110 |
| 17 | `1Moz_3v7-24_bovitett.md` | 234 | GEPIES | **javítva**: 98 → 99 |
| 18 | `1Moz_3v7-24_bovitett.md` | 237 | GEPIES | **javítva**: 412 → 413 |
| 19 | `1Moz_6v9-22_bovitett.md` | 231 | GEPIES | **javítva**: 1548 → 1549 |
| 20 | `1Moz_6v9-22_bovitett.md` | 238 | GEPIES | **javítva**: 283 → 284 |
| 21 | `1Moz_9v1-17_bovitett.md` | 202 | GEPIES | **javítva**: 283 → 284 |
| 22 | `1Moz_9v1-17_bovitett.md` | 204 | GEPIES | **javítva**: 75 → 76 |
| 23 | `1Moz_9v1-17_bovitett.md` | 205 | GEPIES | **javítva**: 231 → 232 |
| 24 | `1Moz_9v1-17_bovitett.md` | 206 | GEPIES | **javítva**: 437 → 438 |
| 25 | `1Moz_9v18-29_bovitett.md` | 178 | GEPIES | **javítva**: 1663 → 1664 |
| 26 | `1Moz_9v18-29_bovitett.md` | 179 | GEPIES | **javítva**: 185 → 186 |
| 27 | `1Moz_12v1-20_bovitett.md` | 193 | GEPIES | **javítva**: 164 → 165 |
| 28 | `1Moz_9v1-17_bovitett.md` | 174 | SZOVEG | **javítva**: a hely nem igazolható (az *Isten városa* XV–XVI. könyve megnyitva, a Noé-szövetségről nem szól, a XV. 17–27. és a XVI. 22–43. fejezet csak gépi összefoglalóból nézve), ezért a hivatkozás kikerült; a szövetség egyetemessége a 9:9-17 szövegére hivatkozik |
| 29 | `1Moz_9v1-17_bovitett.md` | 130 | SZOVEG | **javítva**: a visszautalás törölve; a képviselő Keil és Delitzsch, megnyitott forrással (javítókör) |
| 30 | `1Moz_9v1-17_bovitett.md` | 116 | SZOVEG | **javítva**: *záchar* mindkét tanulmányban (8:1-22 is); a motívumnapló élő szövegében is (javítókör) |
| 31 | `1Moz_14_bovitett.md` | 118 | SZOVEG | **javítva**: a félmondat törölve |
| 32 | `1Moz_14_bovitett.md` | 122 | GEPIES | **javítva**: „a mi azt teszi: békesség királya” → „azaz békesség királya” |
| 33 | `1Moz_14_bovitett.md` | 100 | DONTES | **javítva**: 1. döntés: a három név marad, a pont megjegyzés; a 6. pont és az önellenőrzés igazítva |
| 34 | `Melkizedek_tematikus.md` | 157 | MOTIVUMNAPLO | **javítva**: a krisztofánia-olvasat megmaradt, mert érv épül rá; képviselője Molinaeus, Cunaeus és Hottinger (másodlagos); a Copeland-pont törölve. Az 5. pont tanítói része nyitva, lásd lent |
| 35 | `1Moz_4v1-24_bovitett.md` | 142 | SZOVEG | **javítva**: „ugyanazzal a két szóval” |
| 36 | `1Moz_4v1-24_bovitett.md` | 118 | SZOVEG | **javítva**: a képviselő nélküli olvasat helyett a 4:15 szövege |
| 37 | `1Moz_4v1-24_bovitett.md` | 210 | SZOVEG | **javítva**: az önellenőrző sor a valós állapotot írja |
| 38 | `1Moz_1v1_bovitett.md` | 63 | SZOVEG | **javítva**: „tárgyeset-jelölő partikula” |
| 39 | `1Moz_1v1_bovitett.md` | 162 | SZOVEG | **javítva**: a két, képviselő nélküli olvasat kikerült; a nyelvtani megfigyelés marad |
| 40 | `1Moz_6v9-22_bovitett.md` | 108 | GEPIES | **javítva**: elvesszek → elveszessek |
| 41 | `1Moz_15_bovitett.md` | 105 | DONTES | **meghagyva**: 2. döntés, nincs teendő |
| 42 | `1Moz_15_bovitett.md` | 182 | SZOVEG | **javítva**: a tagmondat törölve; a párja (117. sor) is |
| 43 | `1Moz_1v2-2v3_bovitett.md` | 227 | DONTES | **javítva**: 3. döntés: a két szervezet kikerült; a két olvasat marad, Keil–Delitzsch, illetve az Ellicott-féle kommentár képviseletével; Morris és Ross kikerült |
| 44 | `1Moz_1v2-2v3_bovitett.md` | 299 | SZOVEG | **javítva**: teljes archív útvonal; a szomszédos Hadesz-hivatkozásé is, és a vegyes írású görög szó |
| 45 | `1Moz_10v1-11v32_bovitett.md` | 92 | GEPIES | **javítva**: „…az ő népeik között, és ezektől szaporodának el a népek a földön, az özönvíz után.” |
| 46 | `1Moz_10v1-11v32_bovitett.md` | 185 | SZOVEG | **javítva**: a 3/d. a 3. pont után áll, a kétszeres anyag egyszer; az egyetlen többlet (III. Adad-nirári) átkerült |
| 47 | `1Moz_10v1-11v32_bovitett.md` | 238 | SZOVEG | **javítva**: a sor törölve |
| 48 | `1Moz_10v1-11v32_bovitett.md` | 171 | SZOVEG | **javítva**: a *migdal*–12:2 kapcsolat a felsorolásban |
| 49 | `1Moz_13v1-18_bovitett.md` | 114 | DONTES | **meghagyva**: 2. döntés, nincs teendő |
| 50 | `1Moz_16_bovitett.md` | 135 | SZOVEG | **javítva**: a címke „Újszövetségi visszatekintés” |
| 51 | `1Moz_16_bovitett.md` | 133 | SZOVEG | **javítva**: mind a felsorolt helyen, és ugyanez a 3:7-24, a 4:25–5:32 és a 6:1-8 tanulmányban |
| 52 | `1Moz_2v4-7_bovitett.md` | 66 | GEPIES | **javítva**: נֶפֶשׁ חַיָּה (*nefes chajjá*) |
| 53 | `1Moz_2v8-25_bovitett.md` | 245 | SZOVEG | **javítva**: a lelet a H6086 sorában (a cella szövege a javítókörben pontosítva), a H6174 cellája „nem releváns” |
| 54 | `1Moz_2v8-25_bovitett.md` | 172 | GEPIES | **javítva**: „És megmutatá nékem az élet vizének tiszta folyóját… életnek fája vala, mely tizenkét gyümölcsöt terem vala…” |
| 55 | `1Moz_2v8-25_bovitett.md` | 178 | SZOVEG | **javítva**: Károli-szöveg, a héber igék a magyarázatban |
| 56 | `1Moz_2v8-25_bovitett.md` | 199 | SZOVEG | **javítva**: a bekezdés törölve, az önellenőrzés igazítva |
| 57 | `1Moz_2v8-25_bovitett.md` | 240 | GEPIES | **javítva**: céla → cela |
| 58 | `1Moz_3v1-6_bovitett.md` | 130 | DONTES | **javítva**: 4. döntés; a két párja (43. és 147. sor) is |
| 59 | `1Moz_3v1-6_bovitett.md` | 134 | DONTES | **javítva**: 5. döntés: Gilgames-eposz XI. tábla, Kovacs fordítása megnyitva; az állítás a kígyó-szimbólumtól elválasztva |
| 60 | `1Moz_3v1-6_bovitett.md` | 161 | SZOVEG | **javítva**: a tétel törölve |
| 61 | `1Moz_3v7-24_bovitett.md` | 137 | SZOVEG | **javítva**: feltételes alak („ha … egyénileg olvassuk”) |
| 62 | `1Moz_3v7-24_bovitett.md` | 175 | SZOVEG | **javítva**: a „tudatosan” kikerült, a ⇒ jel feltételhez kötve; az idézet Károli |
| 63 | `1Moz_3v7-24_bovitett.md` | 270 | GEPIES | **javítva**: a cím az egész szakasszal törölve |
| 64 | `1Moz_3v7-24_bovitett.md` | 280 | SZOVEG | **javítva**: a teljes fájlvégi szakasz törölve (a tartalma a 7. szakaszban áll; a H5903 3:10-es és 3:11-es helye a javítókörben került vissza) |
| 65 | `1Moz_9v18-29_bovitett.md` | 140 | GEPIES | **javítva**: régen → egykor |
| 66 | `1Moz_9v18-29_bovitett.md` | 77 | GEPIES | **javítva**: Sém Istene, néki → Sémnek Istene, néki |
| 67 | `1Moz_9v18-29_bovitett.md` | 76 | DONTES | **javítva**: 6. döntés: új vitatott pont megnyitott forrású képviselőkkel; a Sod nem változott |
| 68 | `1Moz_9v18-29_bovitett.md` | 144 | GEPIES | **javítva**: world-order → világrend |
| 69 | `1Moz_9v18-29_bovitett.md` | 112 | GEPIES | **javítva**: genuinely → valóban |
| 70 | `1Moz_9v18-29_bovitett.md` | 183 | GEPIES | **javítva**: Gen 9:27 → 1Móz 9:27 |
| 71 | `Zsid_4v12_bovitett.md` | 22 | GEPIES | **javítva**: (katapauszisz), (meriszmosz), (harmón kai müelón) |
| 72 | `Zsid_4v12_bovitett.md` | 16 | DONTES | **javítva**: 7. döntés: mindhárom marad: Barnabás Tertullianusnál (elsődleges), Apollós és Priscilla az ISBE szerint (másodlagos) |
| 73 | `1Moz_4v25-5v32_bovitett.md` | 126 | DONTES | **javítva**: 8. döntés: az olvasat kikerült, a pont a maszoréta számokkal és Wenham, Hamilton bírálatával kerek; az önellenőrzés igazítva |
| 74 | `1Moz_6v1-8_bovitett.md` | 244 | SZOVEG | **javítva**: minden felsorolt blokk törölve, a párjaik is (3:7-24, 4:25–5:32, 9:18-29: „NEM tett meg”); a motívumok a naplóban állnak, egy kivétel lent |
| 75 | `1Moz_3v1-6_bovitett.md` | 144 | SZOVEG | **javítva**: „2/c Teljes-előfordulás (szó)” minden ilyen táblában; előtte gépi egyeztetés: minden oszlopérték szót számol |
| 76 | `1Moz_1v1_bovitett.md` | 97 | GEPIES | **javítva**: Gen → 1Móz |
| 77 | `1Moz_13v1-18_bovitett.md` | 204 | GEPIES | **javítva**: 1Mózes → 1Móz |
| 78 | `1Moz_1v1_bovitett.md` | 62 | GEPIES | **javítva**: négyjegyűre nullázás (H430 → H0430) |
| 79 | `PaRDeS_motivumok.md` | 131 | MOTIVUMNAPLO | **javítva**: 16:9, a negyedik helyen (548. sor) is |
| 80 | `PaRDeS_motivumok.md` | 280 | MOTIVUMNAPLO | **javítva**: az *eikón*-felsorolásból kivéve, tematikus párhuzamként marad; a darabszám (5, illetve Efézus: 5) nem változott |
| 81 | `Motivum_azonosito_sema_javaslat.md` | 88 | MOTIVUMNAPLO | **javítva**: „tematikus”, a „Magas” kikerült |
| 82 | `1Moz_1v2-2v3_kereszthivatkozas_naplo.md` | 88 | MOTIVUMNAPLO | **javítva**: mind az öt helyen |
| 83 | `PaRDeS_tanitok_lista.md` | 5 | ESZKOZ_SABLON | **javítva**: `archivum/sablonok/`, ARCHÍV fejléccel, nyolc fájl hivatkozása frissítve |
| 84 | `4_PaRDeS_tematikus_sablon.md` | 217 | ESZKOZ_SABLON | **javítva**: az 5. pont, a P7 és a Q5 megszűnt, a számozás nem tolódik |
| 85 | `fuggetlen-ellenor.md` | 62 | ESZKOZ_SABLON | **javítva**: A5 a DT1244 (3) szerint |
| 86 | `tanito-kereso.md` | 3 | ESZKOZ_SABLON | **javaslat**, lásd lent; csak a lista útvonala frissült |
| 87 | `6_PaRDeS_lexikon_oldal_sablon.md` | 387 | ESZKOZ_SABLON | **javítva**: a félmondat törölve |
| 88 | `CI_E5_teszt.py` | 173 | ESZKOZ_SABLON | **elvetve**: egyszeri próba (a feladatleírás szerint) |
| 89 | `terv_lepesek.tsv` | F75 TG2, | ESZKOZ_SABLON | **a kapitányé** (a feladatleírás szerint) |

## Megnyitott külső források (2026-12-23)

- 1Móz 9:27: biblehub.com/commentaries/genesis/9-27.htm (Barnes, Keil–Delitzsch: Jáfet; Gill közli az Onkelosz- és a Rási-olvasatot).
- 1Móz 1:5: biblehub.com/commentaries/kad/genesis/1.htm; biblehub.com/commentaries/ellicott/genesis/1.htm (R. Payne Smith).
- Gilgames XI.: ancienttexts.org, Maureen Gallery Kovacs fordítása (sorszám nélkül). Az Adapa-mítoszhoz forrás nem nyílt meg, ezért róla a tanulmány nem állít semmit.
- Zsid szerzője: tertullian.org/anf/anf04/anf04-19.htm (*De pudicitia* 20); ISBE, „Hebrews, Epistle to the”, biblestudytools.com.
- Zsid 7:3: biblehub.com/commentaries/hebrews/7-3.htm (a Meyer-féle kommentár listája; az olvasatot maga elutasítja).
- Ágoston: newadvent.org/fathers/120115.htm, 120116.htm: a Noé-szövetségről nem találtam helyet.

A forrásokat olvasó alágens nyitotta meg és idézte; én a jelentését használtam, az oldalakat magam nem néztem újra.

## Lekérdezések

- 12v1-20: scope=TAHOT-teljes | forras=TAHOT_kivonat.tsv | strong=H1980 | n=1349 | ts=2026-12-23T21:36Z (1549 szó); scope=TAGNT-teljes | forras=TAGNT_kivonat.tsv | strong=G1484 | n=153 | ts=2026-12-23T21:36Z (165 szó)
- 14: scope=TAHOT-teljes | forras=TAHOT_kivonat.tsv | strong=H0410 | n=231 | ts=2026-12-23T21:36Z (241 szó); scope=range:Zsid 7:2 | forras=Karoli_1908.tsv+Karoli_kereszthivatkozasok.tsv+Karoli_KH_MEK.tsv(MEK 00161)+Karoli_KH_javitott.tsv | n=0 | ts=2026-12-23T21:37Z
- 15: scope=TAHOT-teljes | forras=TAHOT_kivonat.tsv | strong=H4043 | n=60 | ts=2026-12-23T21:36Z (63 szó); scope=TAHOT-teljes | forras=TAHOT_kivonat.tsv | strong=H2803 | n=122 | ts=2026-12-23T21:36Z (124 szó); scope=TAHOT-teljes | forras=TAHOT_kivonat.tsv | strong=H1285 | n=264 | ts=2026-12-23T21:36Z (284 szó)
- 1v1: scope=TAHOT-teljes | forras=TAHOT_kivonat.tsv | strong=H8064 | n=395 | ts=2026-12-23T21:36Z (421 szó)
- 1v2-2v3: scope=TAHOT-teljes | forras=TAHOT_kivonat.tsv | strong=H8415 | n=35 | ts=2026-12-23T21:36Z (36 szó); scope=TAHOT-teljes | forras=TAHOT_kivonat.tsv | strong=H0216 | n=110 | ts=2026-12-23T21:37Z (121 szó)
- 2v8-25: scope=TAHOT-teljes | forras=TAHOT_kivonat.tsv | strong=H6086 | n=289 | ts=2026-12-23T21:37Z (330 szó); scope=TAHOT-teljes | forras=TAHOT_kivonat.tsv | strong=H3808 | n=3952 | ts=2026-12-23T21:37Z (5170 szó); scope=TAHOT-teljes | forras=TAHOT_kivonat.tsv | strong=H0376 | n=1431 | ts=2026-12-23T21:37Z (1664 szó); scope=TAHOT-teljes | forras=TAHOT_kivonat.tsv | strong=H1692 | n=52 | ts=2026-12-23T21:37Z (54 szó); scope=TAHOT-teljes | forras=TAHOT_kivonat.tsv | strong=H1320 | n=241 | ts=2026-12-23T21:37Z (270 szó); scope=range:4Móz 3:7 | forras=TAHOT_kivonat.tsv | strong=H5647 | n=1 | ts=2026-12-23T21:37Z; scope=range:4Móz 3:7 | forras=TAHOT_kivonat.tsv | strong=H8104 | n=1 | ts=2026-12-23T21:37Z; scope=range:4Móz 3:8 | forras=TAHOT_kivonat.tsv | strong=H5647 | n=1 | ts=2026-12-23T21:37Z; scope=range:4Móz 3:8 | forras=TAHOT_kivonat.tsv | strong=H8104 | n=1 | ts=2026-12-23T21:37Z; scope=range:Jel 22:1 | forras=Karoli_1908.tsv+Karoli_kereszthivatkozasok.tsv+Karoli_KH_MEK.tsv(MEK 00161)+Karoli_KH_javitott.tsv | n=0 | ts=2026-12-23T21:37Z; scope=range:Jel 22:2 | forras=Karoli_1908.tsv+Karoli_kereszthivatkozasok.tsv+Karoli_KH_MEK.tsv(MEK 00161)+Karoli_KH_javitott.tsv | n=3 | ts=2026-12-23T21:37Z; scope=range:4Móz 3:7 | forras=Karoli_1908.tsv+Karoli_kereszthivatkozasok.tsv+Karoli_KH_MEK.tsv(MEK 00161)+Karoli_KH_javitott.tsv | n=4 | ts=2026-12-23T21:37Z; scope=range:4Móz 3:8 | forras=Karoli_1908.tsv+Karoli_kereszthivatkozasok.tsv+Karoli_KH_MEK.tsv(MEK 00161)+Karoli_KH_javitott.tsv | n=0 | ts=2026-12-23T21:37Z
- 3v7-24: scope=TAHOT-teljes | forras=TAHOT_kivonat.tsv | strong=H5869 | n=827 | ts=2026-12-23T21:37Z (887 szó); scope=TAHOT-teljes | forras=TAHOT_kivonat.tsv | strong=H6083 | n=103 | ts=2026-12-23T21:37Z (110 szó); scope=TAHOT-teljes | forras=TAHOT_kivonat.tsv | strong=H5785 | n=82 | ts=2026-12-23T21:37Z (99 szó); scope=TAHOT-teljes | forras=TAHOT_kivonat.tsv | strong=H2719 | n=372 | ts=2026-12-23T21:37Z (413 szó); scope=TAHOT-teljes | forras=TAHOT_kivonat.tsv | strong=H8669 | n=3 | ts=2026-12-23T21:37Z (3 szó); scope=range:Róm 16:20 | forras=Karoli_1908.tsv+Karoli_kereszthivatkozasok.tsv+Karoli_KH_MEK.tsv(MEK 00161)+Karoli_KH_javitott.tsv | n=1 | ts=2026-12-23T21:37Z
- 4v1-24: scope=TAHOT-teljes | forras=TAHOT_kivonat.tsv | strong=H4910 | n=74 | ts=2026-12-23T21:37Z (81 szó); scope=range:1Móz 4:15 | forras=Karoli_1908.tsv+Karoli_kereszthivatkozasok.tsv+Karoli_KH_MEK.tsv(MEK 00161)+Karoli_KH_javitott.tsv | n=0 | ts=2026-12-23T21:37Z
- 4v25-5v32: scope=range:1Móz 5:27 | forras=Karoli_1908.tsv+Karoli_kereszthivatkozasok.tsv+Karoli_KH_MEK.tsv(MEK 00161)+Karoli_KH_javitott.tsv | n=0 | ts=2026-12-23T21:37Z; scope=range:1Móz 7:6 | forras=Karoli_1908.tsv+Karoli_kereszthivatkozasok.tsv+Karoli_KH_MEK.tsv(MEK 00161)+Karoli_KH_javitott.tsv | n=0 | ts=2026-12-23T21:37Z
- 6v9-22: scope=TAHOT-teljes | forras=TAHOT_kivonat.tsv | strong=H1980 | n=1349 | ts=2026-12-23T21:36Z (1549 szó); scope=TAHOT-teljes | forras=TAHOT_kivonat.tsv | strong=H1285 | n=264 | ts=2026-12-23T21:36Z (284 szó); scope=range:1Móz 6:17 | forras=Karoli_1908.tsv+Karoli_kereszthivatkozasok.tsv+Karoli_KH_MEK.tsv(MEK 00161)+Karoli_KH_javitott.tsv | n=0 | ts=2026-12-23T21:37Z
- 9v1-17: scope=TAHOT-teljes | forras=TAHOT_kivonat.tsv | strong=H1285 | n=264 | ts=2026-12-23T21:36Z (284 szó); scope=TAHOT-teljes | forras=TAHOT_kivonat.tsv | strong=H7198 | n=74 | ts=2026-12-23T21:37Z (76 szó); scope=TAHOT-teljes | forras=TAHOT_kivonat.tsv | strong=H2142 | n=223 | ts=2026-12-23T21:37Z (232 szó); scope=TAHOT-teljes | forras=TAHOT_kivonat.tsv | strong=H5769 | n=413 | ts=2026-12-23T21:37Z (438 szó)
- 9v18-29: scope=TAHOT-teljes | forras=TAHOT_kivonat.tsv | strong=H0376 | n=1431 | ts=2026-12-23T21:37Z (1664 szó); scope=TAHOT-teljes | forras=TAHOT_kivonat.tsv | strong=H1540 | n=167 | ts=2026-12-23T21:37Z (186 szó); scope=range:1Móz 9:26 | forras=Karoli_1908.tsv+Karoli_kereszthivatkozasok.tsv+Karoli_KH_MEK.tsv(MEK 00161)+Karoli_KH_javitott.tsv | n=0 | ts=2026-12-23T21:37Z; scope=range:1Móz 9:27 | forras=Karoli_1908.tsv+Karoli_kereszthivatkozasok.tsv+Karoli_KH_MEK.tsv(MEK 00161)+Karoli_KH_javitott.tsv | n=0 | ts=2026-12-23T21:37Z; scope=range:Ef 2:13 | forras=Karoli_1908.tsv+Karoli_kereszthivatkozasok.tsv+Karoli_KH_MEK.tsv(MEK 00161)+Karoli_KH_javitott.tsv | n=1 | ts=2026-12-23T21:37Z
- 10v1-11v32: scope=range:1Móz 10:32 | forras=Karoli_1908.tsv+Karoli_kereszthivatkozasok.tsv+Karoli_KH_MEK.tsv(MEK 00161)+Karoli_KH_javitott.tsv | n=0 | ts=2026-12-23T21:37Z

## Törölt helyek (a verziósorok ezt röviden megnevezik)

- „Motívum-napló frissítésre váró elemek” blokk: 6:1-8, 6:9-22, 7:1-24, 8:1-22, 9:1-17, 9:18-29; a javaslat-blokk: 13:1-18; a záró felsorolás: 4:25–5:32; önellenőrző sor: 10–11.
- 3:7-24: a fájlvégi, 2026.08.24-i Strong-megjegyzés; 2:8-25: az „Új motívum” bekezdés; 10–11: a 3. pontbeli Szemiramisz-bekezdés (a 3/d. szakasz azonos anyaga maradt).
- 9:1-17: az Ágoston-hivatkozás; 4:25–5:32: Henry Morris olvasata; 1:2–2:3: Henry Morris, Hugh Ross és a két szervezet.
- 4. sablon: az 5. pont teljes szövege.

## Nyitva, a kapitány elé

1. **Melkizedek-tanulmány, 5. pont** (`tematikus_lezart/Melkizedek_tematikus.md`): az „Alkalmazás” és Derek Prince ott végig megmarad (a 4. pontban és a zárólistában is). A lista csak a két nevesített helyet kérte, a DT1244 a 23 régi tanulmányra szól. Ajánlás: a rész kivétele külön, rövid lépésben, a szerkesztő szavára.
2. **`tanito-kereso` ügynök:** a DT1034 és a DT1244 óta nincs feladata. Ajánlás: archiválás a 7. sablon ARCHÍV jelölésének mintájára, a szerkesztő szavára.

## Észrevett, nem javított

- `motivumok/naplok/ISTENTISZT-001_tanitoi_kereses.md:40` és `TEREMT-002_tanitoi_kereses.md:37`: a tanítói lista régi, `sablonok/` alatti útvonala; ma `archivum/sablonok/PaRDeS_tanitok_lista.md`. A következő lapmérést hozó PR-ban cserélhető.
- `1Moz_7v1-24`: „Whitcomb & Morris”: marad a kapitány döntésével, a zárójelentésbe kerül.
- `1Moz_7v1-24`: a *nismat rúach chajjím* mint motívumjavaslat: elvetve (a kapitány); a lelet a tanulmány Remez részében megmaradt.

## Javítókör (2026-12-23, `naplok/ELLENOR_F75_TM6-1.md` és a 4. kapitány besorolása szerint)

| # | Tétel | Állapot |
|---|---|---|
| 1 | 3:7-24: a H5903 a 3:10-ben és a 3:11-ben is áll | **javítva**, proveniencia-sorral |
| 2 | 9:18-29: elszakadt visszautalás | **javítva**: a „Ki lakik Sém sátraiban” bekezdés a „Khám vétkének” bekezdés után áll, szövegváltozás nélkül |
| 3 | 2:8-25: a μέσῳ (*meszó*) cellája | **javítva**, a kapitány szövegével |
| 4 | 9:1-17: Whitcomb forrás nélkül | **javítva**: az olvasat képviselője Keil és Delitzsch (biblehub.com/commentaries/kad/genesis/9.htm, a gazda maga nyitotta meg). Ők az eső hiányára épülő indokot elvetik, ezért az kikerült; érv, Sod-állítás nem épült rá |
| 5 | 7. sablon: a megszűnt 5. pontra mutat | **javítva**, az ellenőr mondatával |
| 6 | két `motivumok/naplok/` fájl régi útvonala | **nem javítva**, lent jelezve (az ellenőr másik változata): a két fájl lapbemenet, a módosításuk az `adat/lap_hibaszam.tsv` új mérését kérné (CI-kapu HIBA) |
| 7 | névelő két briefben | **javítva** |
| 8 | 3:7-24, Mt 27:51: „tudatosan idézi fel” | **javítva** |
| 9 | 2. sablon: az oszlop neve | **javítva** (v27) |
| 10 | motívumnapló: zácsár | **javítva** az élő szövegben: *záchar*; a régi changelog-bejegyzések és a PISZKOZAT-tábla változatlan |

- scope=TAHOT-teljes | forras=TAHOT_kivonat.tsv | strong=H5903 | n=10 | ts=2026-12-23T22:18Z (10 szó; köztük 1Móz 3:7, 3:10, 3:11)

## Ellenőrzés

- `futtat.py` a változott fájlokon, a merge-base és a fej között: 0 HIBA (kód 0). Az első futás 19 E13-hibát adott a megérintett sorokon; a hiányzó kiejtések pótolva, ahol a tanulmánynak van saját átírása, azzal, a többi `manual`.
- A 7. szakaszok számainak gépi egyeztetése (saját szkript, `TAHOT_kivonat.tsv`): 0 eltérés.
- A verziósorokon kívül „szólj, ha”, „frissítésre váró”, „Basesoft”: 0 találat.
- A teljes kapu a VPS gépsorában fut; az eredménye a PR leírásában áll.
