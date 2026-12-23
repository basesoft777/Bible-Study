# F75, TM5.2: négy tanulmány, csak törlés — modell: `claude-opus-5-6`

**Lelet:** 4 tanulmányból 4 Alkalmazás-rész, 2 „nyitott kérdés” sor és 1 önellenőrző tagmondat törölve; új mondat a verziósorokon kívül: 0; megdőlt érv vagy Sod-állítás: 0; a kapitányra vár: 1 kérdés (Watchman Nee, 1Thessz 5:23).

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

## Kérdés a kapitánynak (nem javítva)

Az `1Thessz_5v23` Drash-pontjának vitatott pontjában a trichotomista oldal egyetlen megnevezett hangja Watchman Nee („hatása nyomán elterjedt karizmatikus körökben”). Nincs a `sablonok/PaRDeS_tanitok_lista.md`-ben, ezért a 2. szabály nem törli; népszerű tanító, nem szövegmagyarázó vagy tudós, ezért a 3. szabálynak viszont nem felel meg. Tartalmi döntés, ezért a sor érintetlen.

- **Ajánlás:** csak a zárójeles rész törlése („(pl. **Watchman Nee** hatása nyomán elterjedt karizmatikus körökben)”). Az oldal nem marad hang nélkül: az 5. szakasz Órigenészt, Nüsszai Gergelyt, Baszileioszt és Luthert a hármas felosztás mellé állítja. Ezt az 5. szakaszt a menet nem ellenőrizte forrásból (`manual`).
- **A másik út:** az egész trichotomista sor törlése; ekkor a vitatott pont egyoldalú lenne, és a 6. szakasz „lásd fent (trichotómia/dichotómia)” mondata is javítást kérne.

## A teljes fájl átnézése a törlés után

- **Üresre mutató „lásd …”:** 0. A négy fájl belső visszautalásai („lásd fent”, „lásd 4 lent”, „lásd 5”, „l. Remez”) meglévő helyre mutatnak; a törölt részre egyik sem mutatott.
- **Feltételes vagy projekt-olvasat párja:** a menet egyetlen olvasatot sem tett feltételessé, így pár sincs.
- **Igehely- és szó-előfordulás:** a két Genezis-tanulmány 7. szakaszának „Teljes-előfordulás” oszlopa szó-előfordulást ad, nem igehelyet; keveredés nincs, öt szám viszont eggyel kisebb a mai lekérdezésnél (lent).

## Ellenőrzés

- A tanítói lista neveire (a nem jóváhagyott és a mérlegelt nevekre is), az „Alkalmazás és tanítványság”-ra és a „képviselő nem azonosítva”-ra futtatott keresés a verziósorokon kívül 0 találat.
- Új döntés nem született, ezért döntésfájl sincs.

## Látott, nem javított (a hatókörön kívül)

A 7. szakasz táblájának száma és a mai lekérdezés szó-előfordulása:

| Szó | Tanulmány | Táblában | Lekérdezve | Proveniencia |
|---|---|---|---|---|
| H7307 (*rúach*) | 7:1-24 és 8:1-22 | 377 | 378 | scope=TAHOT-teljes \| forras=TAHOT_kivonat.tsv \| strong=H7307 \| n=348 \| ts=2026-12-23T17:10Z |
| H8415 (*tehóm*) | 7:1-24 | 35 | 36 | scope=TAHOT-teljes \| forras=TAHOT_kivonat.tsv \| strong=H8415 \| n=35 \| ts=2026-12-23T17:10Z |
| H5462 (*szágár*) | 7:1-24 | 90 | 91 | scope=TAHOT-teljes \| forras=TAHOT_kivonat.tsv \| strong=H5462 \| n=87 \| ts=2026-12-23T17:10Z |
| H2142 (*zácsár*) | 8:1-22 | 231 | 232 | scope=TAHOT-teljes \| forras=TAHOT_kivonat.tsv \| strong=H2142 \| n=223 \| ts=2026-12-23T17:10Z |
| H7235 (*rávú*) | 8:1-22 | 226 | 227 | scope=TAHOT-teljes \| forras=TAHOT_kivonat.tsv \| strong=H7235 \| n=212 \| ts=2026-12-23T17:10Z |

A proveniencia-sor `n` mezője igehelyet számol, a „Lekérdezve” oszlop a lekérdezés fejsorának szó-előfordulása. A H7307 a `7v1-24`-ben már a TZ1 listáján van; a `8v1-22` párja és a másik négy szám új.
