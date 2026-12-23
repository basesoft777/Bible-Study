*Tényleges modell: Claude Opus 5.6 (`claude-opus-5-6`). Kelt: 2026-12-23. Ág: `claude/laughing-cannon-c6xlr8` (a felhős környezet adta név).*

# F75 TM1.1, az 5. menet: `genezis/1Moz_6v9-22_bovitett.md`

*Alap: a szerkesztő, 2026-12-23: „Igen, indítsd mindet”. Rend: `naplok/F75_IRANYITAS.md`, `naplok/F75_MENET_BRIEF.md`, `naplok/F75_TERV_2026-12-23.md` 9.2.*

## Leletek

1. **6:17, H5315 (audit, ELTÉRÉS):** a kulcsszó-tábla a 17. vershez a נֶפֶשׁ חַיָּה (*nefesh chajjá*) kifejezést adja, de a versben רוּחַ חַיִּים (*rúach chajjim*) áll.
2. **Ugyanez a 7. szakasz audittáblájában** (a terv 2. pontja, 4. lelet).
3. **Az „Alkalmazás és tanítványság” rész** kikerül (F75_IRANYITAS, DT1244).
4. **Nevesített tanító:** a fájl végi „Nyitott kérdés” kikerül (ugyanott).

## Elszámolás

| Lelet | Eredmény |
|---|---|
| 1. kulcsszó-tábla, 17. v. | **javítva:** רוּחַ חַיִּים (*rúach chajjim*), H7307+H2416 |
| 2. a 7. szakasz audittáblája | **javítva:** ugyanaz a kifejezés; a BDB-hely, a származtatás, az előfordulásszám (378 / 498) és a 7:15, 7:22 párhuzam lekérdezésből |
| 3. Alkalmazás és tanítványság | **törölve:** a 6. szakasz utolsó pontja, a cím és mindhárom válasz |
| 4. nevesített tanító | **törölve:** a fájl végi „Nyitott kérdés (előző körből)” (Derek Prince) és az előtte álló elválasztó |

A hibás kulcsszóra két további mondat épült, ezek a lelettel együtt javultak (DT-F75k):

- **2. szakasz, „Megjegyzés a πνεῦμα/ψυχή-párhuzamról” (*pneuma*/*pszükhé*):** azt állította, hogy a 17. versben a *nefesh chajjá* áll. Most a két kifejezést külön nevezi meg. A megjegyzés állítása (állatra és emberre közös életkategória) megmarad: a *rúach chajjim* a 6:17-ben is „minden testre” vonatkozik.
- **6. szakasz, „Bibliai nyelvek”:** a hivatkozott kifejezés *rúach chajjim*.

A Peshat, a Remez, a Drash és a Sod egyike sem hivatkozott a hibás kulcsszóra, ezért változatlan. A kivett részekre más mondat nem mutatott.

Keresés a tanulmányban a tanítói lista neveire, az „Alkalmazás és tanítványság”-ra és a „képviselő nem azonosítva”-ra: a verziósoron kívül 0 találat.

## Lekérdezések

- `scope=range:1Móz 6:17 | forras=TAHOT_kivonat.tsv | strong=H5315 | n=0 | ts=2026-12-23T15:20Z`
- `scope=range:1Móz 6 | forras=TAHOT_kivonat.tsv | strong=H5315 | n=0 | ts=2026-12-23T15:20Z`
- `scope=range:1Móz 6:17 | forras=TAHOT_kivonat.tsv | strong=H7307 | n=1 | ts=2026-12-23T15:20Z`
- `scope=range:1Móz 6 | forras=TAHOT_kivonat.tsv | strong=H2416 | n=2 | ts=2026-12-23T15:20Z` (6:17, 6:19)
- `scope=TAHOT-teljes | forras=TAHOT_kivonat.tsv | strong=H7307 | n=348 | ts=2026-12-23T15:20Z` (378 szó)
- `scope=TAHOT-teljes | forras=TAHOT_kivonat.tsv | strong=H2416 | n=449 | ts=2026-12-23T15:20Z` (498 szó)
- `scope=TAHOT-teljes+TAGNT-teljes | forras=TAGNT_kivonat.tsv+TAHOT_kivonat.tsv | strong=H7307+H2416 | n=14 | ts=2026-12-23T15:20Z`
- `scope=TAHOT-teljes+TAGNT-teljes | forras=TAGNT_kivonat.tsv+TAHOT_kivonat.tsv | strong=H5315+H2416 | n=61 | ts=2026-12-23T15:20Z` (benne 1:20, 1:24, 2:7; a 6:17 nincs)
- `scope=range:1Móz 6:17 | forras=Karoli_1908.tsv+Karoli_kereszthivatkozasok.tsv+Karoli_KH_MEK.tsv(MEK 00161)+Karoli_KH_javitott.tsv | n=0 | ts=2026-12-23T15:20Z` (a Károli-szöveg; ugyanígy a 2:7)
- BDB H7307, 1.e: `BDB_teljes_unabridged.tsv`, a szócikk olvasata, `manual`.
- Adattáblák: az 1Móz 6:17 H5315-tel sem az `elofordulasok.tsv`-ben, sem a `jeloltek.tsv`-ben, sem a `kulcsszavak.tsv`-ben nem áll (`manual`, szöveges keresés, 2026-12-23).

## Észrevett, nem javított

- A 17. v. Károli-idézete „elvesszek”; a `Karoli_1908.tsv`-ben „elveszessek”.
- Az `1Moz_6v1-8` és az `1Moz_7v1-24` audittáblája a H7307-re 377 előfordulást ad; a mai lekérdezés 378-at.

## Kapu

- Az E12 a tanulmány új proveniencia-soraira figyelmeztet, mert `.tsv` fájlnevet tartalmaznak. A sorokat a brief B. 4. pontja kéri, ezért maradnak.
