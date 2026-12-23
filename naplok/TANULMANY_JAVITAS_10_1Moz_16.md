Modell: `claude-opus-5-6`. F75 TM2.5, a 10. menet: `genezis/1Moz_16_bovitett.md` — menetnapló (2026-12-23)

**Mért lelet:** 6 lelet, ebből 5 javítva, 1 (nevesített tanító az Alkalmazás részen kívül) 0 találattal zárva; megdőlt érv vagy Sod-állítás: 0; új döntés: 0.

*Brief: `naplok/F75_MENET_BRIEF.md`; terv: `naplok/F75_TERV_2026-12-23.md`; irányítás: `naplok/F75_IRANYITAS.md`. Ág: `claude/f75-tm2-5`. A sorszámok a javítás előtti állapoté.*

## A leletek

| # | Lelet | Forrás | Hely | Állapot |
|---|---|---|---|---|
| 1 | Elavult jegyzet: „Motívumnaplózásra váró elemek” | audit, 6. pont | 200–205. sor | **javítva**: állapotmondat, proveniencia-sorral |
| 2 | Sod RÉSZBEN: Mózes, Illés és Krisztus pusztai találkozása a P/R/D-ben nincs meg | audit, 4. pont | 104. sor | **javítva**: Hágár a Peshatra, Mózes a Remezre (2Móz 3:2-6) vezetve (a helyszín igehelye a javítókörben cserélve); Illés és Krisztus feltételes alakban („Ha …”), igehellyel; a zárómondat a feltétel következménye |
| 3 | Öt nullázatlan Strong-szám | N-F62c | 52., 53., 191. és 192. sor (itt kettő) | **javítva**: H0410 (2), H0883 (2), H0875; az érték nem változott |
| 4 | Az „Alkalmazás és tanítványság” rész kivétele | irányítás, 1. szabály | 167–176. sor | **javítva** |
| 5 | Nevesített tanító máshol | irányítás, 2. szabály | – | 0 találat, nincs teendő |
| 6 | Üresre mutató hivatkozás: az 1Móz 14 krisztofánia-kérdése, amelyet a TM1.2 kivett | az első hullám ellenőri mintája | 108. sor | **javítva**: a visszautalás kikerült; a vita két oldala változatlan |

A 191. és a 192. sor a megérintés miatt kiejtést is kapott (E13): Él Rói, Beér lachaj rói a tanulmány saját átírásából; a ראה (*ráá*) a tanulmány átírási módját követi, `manual`.

## A törölt helyek

- 108. sor: „A projekt korábban (1Móz 14, Melkizedek kapcsán) hasonló óvatossággal kezelte a krisztofánia-kérdést — itt is”.
- 167–176. sor: a teljes „Alkalmazás és tanítványság” rész, a három kérdés-válasszal. Nevesített tanító nem állt benne; rá mutató mondat, címrész vagy önellenőrző sor nem volt.
- 200–205. sor: az elavult jegyzet öt tétele.

## Lekérdezések

- scope=range:1Móz 16:13 | forras=TAHOT_kivonat.tsv | strong=H0410 | n=1 | ts=2026-12-23T17:09Z
- scope=range:1Móz 16:13 | forras=TAHOT_kivonat.tsv | strong=H7210 | n=1 | ts=2026-12-23T17:09Z
- scope=range:1Móz 16:14 | forras=TAHOT_kivonat.tsv | strong=H0883 | n=1 | ts=2026-12-23T17:09Z
- scope=range:1Móz 16 | forras=TAHOT_kivonat.tsv | strong=H0875 | n=1 | ts=2026-12-23T17:09Z
- scope=range:1Móz 16 | forras=TAHOT_kivonat.tsv | strong=H6031 | n=2 | ts=2026-12-23T17:09Z (16:6, 16:9)
- A 7. szakasz számai szó-előfordulások: scope=TAHOT-teljes | forras=TAHOT_kivonat.tsv | strong=H0410 | n=231 | ts=2026-12-23T17:09Z (241 szó); scope=TAHOT-teljes | forras=TAHOT_kivonat.tsv | strong=H0883 | n=3 | ts=2026-12-23T17:09Z
- A Sod igehelyei (`karoli`): scope=range:2Móz 3:1, 1Kir 19:8, 1Kir 19:9, Mt 4:1, egyenként futtatva | forras=Karoli_1908.tsv | ts=2026-12-23T17:09Z
- A motívumok állapota: scope=motivumlog/PaRDeS_motivumok.md, adat/motivumok.tsv | forras=manual | ts=2026-12-23

## Ellenőrzés

- A tanítói lista neveire, az „Alkalmazás és tanítványság”-ra és a „képviselő nem azonosítva”-ra futtatott keresés a verziósorokon kívül 0 találat.
- `futtat.py` a tanulmányon: 0 HIBA.

## Javítókör (2026-12-23, a független ellenőr 2 tétele és a kapitány besorolása szerint)

| # | Tétel | Hely (a javítókör előtt) | Állapot |
|---|---|---|---|
| J1 | A Sod „névtelen” szava ellentétes a Peshattal | 108. sor | **javítva**: a szó kikerült |
| J2 | A „pusztán túl” idézet nem igazolja a pusztai helyszínt | 108. sor | **javítva**: az ApCsel 7:30 áll a helyén („a Sínai hegy pusztájában”) |
| J3 | Az *inná* a 16:11-ben nem áll | 13. sor | **javítva**: 16:9; a mondat csak az igére épít, a 16:11 főneve (*oni*, H6040) nem kellett bele |
| J4 | H0410 = 240 | 184. sor | **javítva**: 241 szó |
| J5 | A 2Móz 3:2 idézete eltér a repó Károli-szövegétől | 123. sor | **javítva**: a teljes idézet a repó szövege |
| J6 | „Az első és a második” eset, miközben a Remez az 1Móz 22:11-18-at is hozza | 125. sor | **javítva**: a mondat a Remez három igehelyéhez igazodik |

- scope=range:ApCsel 7:30 | forras=Karoli_1908.tsv+Karoli_kereszthivatkozasok.tsv+Karoli_KH_MEK.tsv(MEK 00161)+Karoli_KH_javitott.tsv | n=1 | ts=2026-12-23T17:27Z
- scope=range:2Móz 3:2 | forras=Karoli_1908.tsv+Karoli_kereszthivatkozasok.tsv+Karoli_KH_MEK.tsv(MEK 00161)+Karoli_KH_javitott.tsv | n=1 | ts=2026-12-23T17:27Z
- scope=range:1Móz 16 | forras=TAHOT_kivonat.tsv | strong=H6031 | n=2 | ts=2026-12-23T17:27Z (16:6, 16:9)
- scope=range:1Móz 16:11 | forras=TAHOT_kivonat.tsv | strong=H6040 | n=1 | ts=2026-12-23T17:27Z
- scope=TAHOT-teljes | forras=TAHOT_kivonat.tsv | strong=H0410 | n=231 | ts=2026-12-23T17:27Z (241 szó)
- scope=range:1Móz 22 | forras=TAHOT_kivonat.tsv | strong=H4397 | n=2 | ts=2026-12-23T17:27Z (22:11, 22:15)

## Észrevett, nem javított

- A 4. szakaszban a Hágár-tipológia „Drash/Sod” jelölést visel, de sem a Drash, sem a Sod nem tárgyalja.
- A 4. szakaszban szerkesztőhöz szóló mondat áll („szólj, ha szeretnéd”).
- A motívumnapló 131., 343. és 458. sora az *inná* helyét szintén 16:11-nek írja (az ellenőr lelete; a TZ1 listájára kerül).
