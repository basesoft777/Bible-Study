Modell: `claude-opus-5-6`. F75 TM1.2, a 2. menet: `genezis/1Moz_14_bovitett.md` — menetnapló (2026-12-23)

**Mért lelet:** 5 lelet, ebből 4 javítva, 1 (a Sod) a szerkesztő döntése szerint megmaradt, a javítókörben két helyen igazítva; a tanítói nevekre, az „Alkalmazás és tanítványság”-ra és a „képviselő nem azonosítva”-ra a verziósorokon kívül 0 találat.

*Brief: `naplok/F75_MENET_BRIEF.md`; terv: `naplok/F75_TERV_2026-12-23.md`; irányítás: `naplok/F75_IRANYITAS.md`. Ág: `claude/determined-allen-4yvfe6` (a környezet adta). A sorszámok a javítás előtti állapoté (`bca25fbc6`). Döntés: DT-F75h.*

## A leletek

| # | Lelet | Forrás | Hely | Állapot |
|---|---|---|---|---|
| 1 | Az 1Móz 14:22 szava nem H5375, hanem H7311; a héber alak is téves | audit, 1. pont; a brief 2. szakasza | 62. és 195. sor | **javítva** mindkét sorban: הֲרִימֹתִי יָדִי (*harímóti jádí*), H7311+H3027; a 195. sor száma 656 helyett 190 |
| 2 | Sod RÉSZBEN: az utolsó vacsora-párhuzam | audit; DT1243 | 92. sor | **meghagyva**: feltételes („Ha …”), és csak előképet feltételez, nem krisztofániát; a javítókör két helyen igazította (lent) |
| 3 | A krisztofánia-olvasat állítása kimarad, a tudósok olvasata marad | DT1243; irányítás, TM1.2 sora | 96. és 154. sor | **javítva**: az olvasat és a két olvasatot összemérő zárómondat kikerült |
| 4 | Az „Alkalmazás és tanítványság” rész és a rá mutató helyek kikerülnek | irányítás, 1. szabály | 1., 156–174., 203. sor | **javítva** |
| 5 | Nevesített tanító máshol | irányítás, 2. szabály | 134. sor | **javítva** |

## A törölt helyek

- 1. sor: a címből a „(nevesített tanítói alkalmazással)”.
- 96. sor: a krisztofánia-olvasat a képviselőjével, és a „Mindkét olvasat …” zárómondat, mert már csak egy olvasat áll ott.
- 134. sor: a mai pünkösdi/karizmatikus folytatásról szóló mondat.
- 154. sor: a krisztofánia-olvasat ismétlése, vele az „óvatosabb” összehasonlítás.
- 156–174. sor: a teljes „Alkalmazás és tanítványság” rész, a két tanítói alponttal és a hat kérdés-válasszal.
- 203. sor: a „nevesített tanítói alkalmazás …” önellenőrző tétel.

A v2 verziósor (történet) változatlan.

## Lekérdezések

- `scan H7311 --szakasz "1Móz 14:22"`: scope=range:1Móz 14:22 | forras=TAHOT_kivonat.tsv | strong=H7311 | n=1 | ts=2026-12-23T15:20Z
- `scan H5375 --szakasz "1Móz 14"`: scope=range:1Móz 14 | forras=TAHOT_kivonat.tsv | strong=H5375 | n=0 | ts=2026-12-23T15:20Z
- `scan H3027 --szakasz "1Móz 14:22"`: scope=range:1Móz 14:22 | forras=TAHOT_kivonat.tsv | strong=H3027 | n=1 | ts=2026-12-23T15:20Z
- `scan H7311`: scope=TAHOT-teljes | forras=TAHOT_kivonat.tsv | strong=H7311 | n=185 | ts=2026-12-23T15:20Z (190 szó-előfordulás)
- `scan H3027`: scope=TAHOT-teljes | forras=TAHOT_kivonat.tsv | strong=H3027 | n=1447 | ts=2026-12-23T15:20Z (1619 szó-előfordulás)
- `eredet H7311` („a primitive root”): scope=Strong+OSHL+TAHOT-teljes | forras=Strong_szotar.tsv+OSHL_lexikalis_index.tsv+TAHOT_kivonat.tsv | strong=H7311 | n=13 | ts=2026-12-23T15:20Z
- `karoli "Zsid 7:3"` (a 96. sor idézete): scope=range:Zsid 7:3 | forras=Karoli_1908.tsv+Karoli_kereszthivatkozasok.tsv+Karoli_KH_MEK.tsv(MEK 00161)+Karoli_KH_javitott.tsv | n=0 | ts=2026-12-23T15:21Z (az n a kereszthivatkozásoké)

## Megjegyzések a javításhoz

- **A héber alak.** A TAHOT ragozott alakja הֲרִימֹ֨תִי, jóddal; a brief és az audit jód nélkül írja (הֲרִמֹתִי). A tanulmányba a TAHOT alakja került, ékezési jel nélkül. A kiejtés a tanulmány saját átírási módját követi (*násáti jádí* mintájára), `manual`.
- **A BDB** (`BDB_teljes_unabridged.tsv`, H7311) a kézfelemelésnél maga idézi az 1Móz 14:22-t, tehát a 195. sor BDB-jele a javított szóra is áll. A 2/d és a 2/e oszlop értéke a régi sorból maradt, új lekérdezés nélkül (`manual`).
- **A 96. sor Zsid 7:3-idézete** eddig nem a Károli szövege volt („sem kezdete, sem vége”); az átírt mondatban a Károli-szöveg áll.
- **Adattábla:** az `elofordulasok.tsv`, a `jeloltek.tsv` és a `kulcsszavak.tsv` egyik 1Móz 14-es során sem áll H5375 vagy H7311 (szkriptes keresés, `manual`); visszavezetni való nincs.
- **A regiszter** (`eszkozok/tanulmany_regiszter.py`) 1663 helyett 1662 hivatkozást ismer fel; a különbség a törölt rész hivatkozásaiból adódik.

## Javítókör: a Sod két helye (92. sor)

A kapitány kérte; közlése szerint a szerkesztő jóváhagyta (2026-12-23: „Mehet”). A Sod többi része változatlan.

- „(lásd a ⚠️ pontot lent)” → „(lásd az 5. pont patrisztikus olvasatát)”. A ⚠️ pont a krisztofánia-olvasat kivétele óta nem beszél előképről; az 5. pont igen („Krisztus örök papságának előképe”; ellenőrizve).
- „ingyen, kérés nélkül, mielőtt bármit kapna” → „ingyen, mielőtt bármit kapna”. A „kérés nélkül” a törölt tanítói ismertetésben szó szerint állt, a P/R/D nem támasztja alá.

## Észrevett, nem javított

- A 96. sorban Wenham, Mathews és Hamilton olvasatához a TD1.1 nem talált forrást (`naplok/TANULMANY_JAVITAS_T0.md` 5. eset); az irányítás 5. szabálya szerint a menet nem ellenőrzi újra.
- A 114. sorban szerkesztőhöz szóló félmondat áll („ha Basesoft kéri”).
- A 118. sor Zsid 7:2-idézetének vége („a mi azt teszi: békesség királya”) eltér a repó Károli-szövegétől („azaz békesség királya”).
- A `tematikus_lezart/Melkizedek_tematikus.md` 51. és 157. sora ugyanezt a tanítói hivatkozást és krisztofánia-állítást hordozza; a hatókörön kívül áll.
