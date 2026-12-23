Modell: `claude-opus-5-6` (gazda, felhő; a kért modell Opus 5.6, egyezik)

# F75 TM2.3, 9. menet: `genezis/1Moz_13v1-18_bovitett.md` — menetnapló (2026-12-23)

*Ág: `claude/f75-tm2-3`. Brief: `naplok/F75_MENET_BRIEF.md`; terv: `naplok/F75_TERV_2026-12-23.md` 9.2; felülíró: `naplok/F75_IRANYITAS.md`. A tanulmánynak nincs kereszthivatkozás-naplója a `genezis/naplok/` alatt.*

## A leletek

| # | Lelet | Forrás | Állapot |
|---|---|---|---|
| 1 | 3. szakasz, „A »mint a föld pora« ígéret hatóköre”: mindkét oldal név nélkül | audit, 5. pont (ELTÉRÉS) | javítva: mindkét oldal név szerint, a forráslap 5a és 5b pontja alapján |
| 2 | ugyanott: „a fent idézett református igehirdetői hagyomány” üres visszautalás | irányítás, TM2.3 sora | javítva: a mondat kikerült |
| 3 | ugyanott: a 2Krón 1:9 mint a beteljesedés bizonyítéka nem igazolt | irányítás, TM2.3 sora | javítva: a 2Krón 1:9 kikerült, helyén az 1Kir 4:20 áll (Matthew Henry hivatkozása) |
| 4 | 6. szakasz: az „Alkalmazás és tanítványság” rész, benne nevesített tanítók | irányítás, 1–2. pont | javítva: az egész rész törölve |
| 5 | alcím: „nevesített tanítói alkalmazással” | irányítás, 1. pont | javítva: az alcím fele törölve |

**Mérleg: 5 lelet, 5 javítva, 0 meghagyva.** Döntés: DT-F75o (`dontesek/uj/f75-tm2-3.md`).

## Mi változott, és miért

- **1–3. A vitás pont.** Salamon korára érti Matthew Henry, Joseph Benson és a Jamieson–Fausset–Brown; tágabban Keil–Delitzsch és Albert Barnes; mindkettőt tartja John Gill. A nevek és az állításaik a `naplok/TANULMANY_JAVITAS_FORRASLAP.md` 5. szakaszából jönnek.
- **A források újranyitása nem sikerült:** a `biblehub.com` és a `biblegateway.com` ebben a felhős környezetben nem érhető el. A szöveg ezért pontosan annyit állít, amennyit a forráslap rögzít; szó szerinti idézet nincs benne.
- **A Róm 4:16-17** a tágabb olvasat mellett maradt, de már nem vitázó „képviselőként”. A mondat jelzi, hogy Pál az 1Móz 17:5-öt idézi, nem a 13:16-ot. Azt, hogy a megnevezett magyarázók a Róm 4-re hivatkoznának, a szöveg nem állítja, mert nincs igazolva.
- **Épül-e rá más:** nem. A Remez, a Drash, a Sod és a 4. szakasz a hatókör-vitára nem hivatkozik; a Sod-állítás nem változott.

## Törölt helyek (irányítás, 6. pont)

- 6. szakasz, „Alkalmazás és tanítványság”: az A) rész három kérdése és a B) rész, benne a tanítói névsor (Derek Prince, Kenneth Hagin, Kenneth Copeland, Charles Capps), a keresési napló és a Prince-tanítás ismertetése (*Hope Beyond This Life*).
- Alcím: „— nevesített tanítói alkalmazással”.
- 3. szakasz: „a fent idézett református igehirdetői hagyomány”, a 2Krón 1:9 mint bizonyíték, és a „nem homályos »egyesek szerint« álláspont” önminősítő mondat.

## Az első hullám leletei a teljes fájlban

- **Üres vagy rossz helyre mutató utalás:** a megmaradt „lásd” utalások (a 2. és a 3. pontra, a Remez „4 pontban” fordulata a 4. szakaszra) létező helyre mutatnak.
- **Feltételes vagy projekt-olvasat jelzés nélküli párja:** nincs; a menet nem tett feltételessé állítást.
- **Igehely és szó-előfordulás:** a 7. szakasz „Teljes-előfordulás” oszlopa szavakat számol, nem igehelyeket. Az oszlop az egységet nem írja ki; naplózva, lásd lent.

## Lekérdezések

- `karoli "1Móz 13:16"`: `scope=range:1Móz 13:16 | forras=Karoli_1908.tsv+Karoli_kereszthivatkozasok.tsv+Karoli_KH_MEK.tsv(MEK 00161)+Karoli_KH_javitott.tsv | n=2 | ts=2026-12-23T17:10Z` (Róm 4:17, Zsid 11:12)
- `karoli "1Kir 4:20"`: `scope=range:1Kir 4:20 | forras=Karoli_1908.tsv+Karoli_kereszthivatkozasok.tsv+Karoli_KH_MEK.tsv(MEK 00161)+Karoli_KH_javitott.tsv | n=3 | ts=2026-12-23T17:10Z` (köztük 1Móz 13:16)
- `karoli "Róm 4:17"`: `scope=range:Róm 4:17 | forras=Karoli_1908.tsv+Karoli_kereszthivatkozasok.tsv+Karoli_KH_MEK.tsv(MEK 00161)+Karoli_KH_javitott.tsv | n=1 | ts=2026-12-23T17:10Z` (1Móz 17:4-5)
- `tsk "1Móz 13:16"`: `scope=range:1Móz 13:16 | forras=TSK_kereszthivatkozasok.tsv+Karoli_versmegfeleltetes.tsv (tsk_kulcs, KJV->Károli) | n=38 | ts=2026-12-23T17:10Z` (köztük 1Kir 4:20, Votes=2)

## Észrevett, nem javított

- **7. szakasz, három elavult szám** (H5869, H7200, H6083): a javítókörben javítva, lásd lent. A napló első változata tévesen két elavult számot írt; a többi kilenc szám a szó-előfordulások számával egyezik.
- **A 3. szakasz Lót-pontja:** Derek Kidner olvasata mellett nincs forrás. Az audit nem jelezte, az irányítás 5. pontja szerint a menet nem ellenőrzi.
- **Nullázatlan Strong-szám** (`H776`): a javítókörben javítva, lásd lent.

## Javítókör (2026-12-23)

*A független ellenőr 1. köre: ELTÉRÉS, 1 tétel. A 3. kapitány besorolása a PR #1485 kommentjében, három pont; mindhárom javítva.*

| # | Pont | Állapot |
|---|---|---|
| 1 | A napló két elavult számot írt, a H5869 kimaradt | javítva: három szám (fent, „Észrevett”) |
| 2 | A 7. szakasz három elavult száma a tanulmányban | javítva: H5869 886 → 887, H7200 1299 → 1300, H6083 109 → 110 |
| 3 | Nullázatlan `H776` a 2. táblázatban és a 7. szakaszban | javítva: `H0776`, a két soron három helyen |

- H5869: 827 igehely, 887 szó-előfordulás; `scope=TAHOT-teljes | forras=TAHOT_kivonat.tsv | strong=H5869 | n=827 | ts=2026-12-23T17:33Z`
- H7200: 1200 igehely, 1300 szó-előfordulás; `scope=TAHOT-teljes | forras=TAHOT_kivonat.tsv | strong=H7200 | n=1200 | ts=2026-12-23T17:33Z`
- H6083: 103 igehely, 110 szó-előfordulás; `scope=TAHOT-teljes | forras=TAHOT_kivonat.tsv | strong=H6083 | n=103 | ts=2026-12-23T17:33Z`
- **A megérintett sorokon (brief B8, E13):** a 7. szakasz két sora kiejtést kapott a tanulmány 2. táblázatának átírásából. A három új szám proveniencia-sora a 7. szakasz táblája alatt áll (brief B4).
