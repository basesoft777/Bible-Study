Modell: `claude-opus-5-6`. F75 TM2.5, a 10. menet: `genezis/1Moz_16_bovitett.md` — menetnapló (2026-12-23)

**Mért lelet:** 6 lelet, ebből 5 javítva, 1 (nevesített tanító az Alkalmazás részen kívül) 0 találattal zárva; megdőlt érv vagy Sod-állítás: 0; új döntés: 0.

*Brief: `naplok/F75_MENET_BRIEF.md`; terv: `naplok/F75_TERV_2026-12-23.md`; irányítás: `naplok/F75_IRANYITAS.md`. Ág: `claude/f75-tm2-5`. A sorszámok a javítás előtti állapoté.*

## A leletek

| # | Lelet | Forrás | Hely | Állapot |
|---|---|---|---|---|
| 1 | Elavult jegyzet: „Motívumnaplózásra váró elemek” | audit, 6. pont | 200–205. sor | **javítva**: állapotmondat, proveniencia-sorral |
| 2 | Sod RÉSZBEN: Mózes, Illés és Krisztus pusztai találkozása a P/R/D-ben nincs meg | audit, 4. pont | 104. sor | **javítva**: Hágár a Peshatra, Mózes a Remezre (2Móz 3:2-6) vezetve; Illés és Krisztus feltételes alakban („Ha …”), igehellyel; a zárómondat a feltétel következménye |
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

## Észrevett, nem javított

- A 11. sor szerint az *inná* a 16:6-ban és a 16:11-ben tér vissza. A TAHOT szerint a H6031 a 16:6-ban és a 16:9-ben áll; a 16:11 szava az *oni* („nyomorúság”).
- A 191. sor H0410-száma 240, a mai lekérdezés 241 szó-előfordulást ad.
- A 104. sor „névtelen” szava ellentétes a Peshattal, amely szerint az angyal névvel szólítja Hágárt.
- A 4. szakasz a 2Móz 3:2-t „az első és a második” esetnek mondja, a Remez pedig közben az 1Móz 22:11-18-at is hozza; ugyanitt a Hágár-tipológia „Drash/Sod” jelölést visel, de sem a Drash, sem a Sod nem tárgyalja.
- A 4. szakaszban szerkesztőhöz szóló mondat áll („szólj, ha szeretnéd”); a 2Móz 3:2 idézetének vége („nem emésztetnék”) eltér a repó Károli-szövegétől („nem emésztetik vala”).
