# F75, TM5.2: négy tanulmány, csak törlés — modell: `claude-opus-5-6`

**Lelet:** 4 tanulmányból 4 Alkalmazás-rész, 2 „nyitott kérdés” sor és 1 önellenőrző tagmondat törölve; megdőlt érv vagy Sod-állítás: 0. A javítókörben 6 szó-előfordulási szám (7 táblahelyen) javítva, és 1 vitatott pont képviselője cserélve.

*2026-12-23 · ág: `claude/f75-tm5-2` · brief: `naplok/F75_IRANYITAS.md` „Tanítók, Alkalmazás, hivatkozható hangok”, `naplok/F75_MENET_BRIEF.md` A és B*

## Leletek

| # | Tanulmány | Hely | Állapot |
|---|---|---|---|
| 1 | `genezis/1Moz_7v1-24_bovitett.md` | 6. szakasz, „Alkalmazás és tanítványság”: cím és három kérdés-válasz | **törölve** |
| 2 | ugyanott | záró „Nyitott kérdés (korábbi körből)”: a Derek Prince-integráció, az előtte álló elválasztóval | **törölve** |
| 3 | `genezis/1Moz_8v1-22_bovitett.md` | 6. szakasz, „Alkalmazás és tanítványság”: cím és három kérdés-válasz | **törölve** |
| 4 | ugyanott | záró „Nyitott kérdés (korábbi körből)”: a Derek Prince-integráció, az előtte álló elválasztóval | **törölve** |
| 5 | `ujszovetseg/1Thessz_5v23_bovitett.md` | 6. szakasz, „Alkalmazás és tanítványság”: cím és három kérdés-válasz | **törölve** |
| 6 | `ujszovetseg/Rom_8v10_bovitett.md` | 6. szakasz, „Alkalmazás és tanítványság”: a cím (tanítói forrásjelöléssel), a tanítás ismertetése, három kérdés-válasz, forrássor | **törölve** |
| 7 | ugyanott | önellenőrző sor: „Derek Prince-forrás ellenőrizve és megjelölve ✓” | **törölve** |

Az auditnak (`naplok/TANULMANY_AUDIT_ugynok.md`) a négy tanulmányra nincs ELTÉRÉS- vagy RÉSZBEN-lelete. Kereszthivatkozás-napló egyikhez sincs a `genezis/naplok/` alatt.

Mind a négy tanulmány új verziósort kapott, amely megnevezi a kivételt. A régi verziósorok változatlanok (a `Rom_8v10` két v2-sora is, bár a tanítót megnevezi).

## Javítókör (a 3. kapitány besorolása, PR #1487 kommentje, 2026-12-23)

| # | Tétel | Állapot |
|---|---|---|
| 1 | Az ellenőr 1. tétele: a menetnapló öt elavult számot mondott, hat van (a H8064 kimaradt) | **javítva**: a lenti szövegben és táblában |
| 2 | 1Thessz 5:23, a Drash vitatott pontja: Watchman Nee kikerül, mert nem szövegmagyarázó vagy tudós | **javítva**: a zárójel helyén „(pl. **Órigenész**, **Nüsszai Gergely**; l. az 5. szakaszt)”; a név a fájlban máshol sem áll. Az 5. szakasz állításának forrását a menet nem ellenőrizte (`manual`) |
| 3 | A hat elavult szám a két Genezis-tanulmányban | **javítva**: 7 táblahely (a H7307 mindkét tanulmányban); a proveniencia-sorok a tanulmányok 7. szakaszában is; a „csak törlés” alól a kapitány kifejezett kivétele. Három megérintett táblasor (H0699+H8064, H5397+H7307+H2416, H6509+H7235) az E13 miatt kiejtést kapott, a tanulmány saját 2. szakaszából |

## A teljes fájl átnézése a törlés után

- **Üresre mutató „lásd …”:** 0. A négy fájl belső visszautalásai („lásd fent”, „lásd 4 lent”, „lásd 5”, „l. Remez”) meglévő helyre mutatnak; a törölt részre egyik sem mutatott.
- **Feltételes vagy projekt-olvasat párja:** a menet egyetlen olvasatot sem tett feltételessé, így pár sincs.
- **Igehely- és szó-előfordulás:** a két Genezis-tanulmány 7. szakaszának „Teljes-előfordulás” oszlopa szó-előfordulást ad, nem igehelyet; keveredés nincs, hat szám viszont eggyel kisebb volt a mai lekérdezésnél (lent; a javítókörben javítva).

## Ellenőrzés

- A tanítói lista neveire (a nem jóváhagyott és a mérlegelt nevekre is), az „Alkalmazás és tanítványság”-ra és a „képviselő nem azonosítva”-ra futtatott keresés a verziósorokon kívül 0 találat.
- Új döntés nem született, ezért döntésfájl sincs.

## A javított számok

A 7. szakasz táblájának száma és a mai lekérdezés szó-előfordulása:

| Szó | Tanulmány | Volt | Javítva | Proveniencia |
|---|---|---|---|---|
| H7307 (*rúach*) | 7:1-24 és 8:1-22 | 377 | 378 | scope=TAHOT-teljes \| forras=TAHOT_kivonat.tsv \| strong=H7307 \| n=348 \| ts=2026-12-23T17:33Z |
| H8415 (*tehóm*) | 7:1-24 | 35 | 36 | scope=TAHOT-teljes \| forras=TAHOT_kivonat.tsv \| strong=H8415 \| n=35 \| ts=2026-12-23T17:33Z |
| H5462 (*szágár*) | 7:1-24 | 90 | 91 | scope=TAHOT-teljes \| forras=TAHOT_kivonat.tsv \| strong=H5462 \| n=87 \| ts=2026-12-23T17:33Z |
| H8064 (*sámajim*) | 7:1-24 | 420 | 421 | scope=TAHOT-teljes \| forras=TAHOT_kivonat.tsv \| strong=H8064 \| n=395 \| ts=2026-12-23T17:33Z |
| H2142 (*zácsár*) | 8:1-22 | 231 | 232 | scope=TAHOT-teljes \| forras=TAHOT_kivonat.tsv \| strong=H2142 \| n=223 \| ts=2026-12-23T17:33Z |
| H7235 (*rávú*) | 8:1-22 | 226 | 227 | scope=TAHOT-teljes \| forras=TAHOT_kivonat.tsv \| strong=H7235 \| n=212 \| ts=2026-12-23T17:33Z |

A proveniencia-sor `n` mezője igehelyet számol, a „Javítva” oszlop a lekérdezés fejsorának szó-előfordulása. A H7307 a `7v1-24`-ben már a TZ1 listáján volt; a `8v1-22` párja és a másik öt szám új.
