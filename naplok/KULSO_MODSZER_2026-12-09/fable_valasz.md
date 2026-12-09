<!-- proveniencia: scope=a generátor javítási módszere (F280 enyhe kör) | forras=Fable-tanácsadó (claude-fable-5-2, alügynök, csak olvasás, origin/main e43de6aa) a naplok/KULSO_MODSZER_2026-12-09/kerdes.md kérdésre, plusz 5–6. kérdés | ts=2026-12-09 -->
# Fable-tanácsadó: a javítási módszer (2026-12-09)

**Ajánlás:** Ne a lépéseket gyorsítsátok, hanem a kör tárgyát cseréljétek: a még álló látható hibahelyek kb. fele egyetlen kézi adatmezőből jön (a kizárt helyek indoklása, HAMART), amelyet az enyhe kör kizár; ezt vegyétek előre, a maradék generátoros okcsoportot két PR-ban zárjátok, és a helylistából gépileg számolt élő hibahely legyen az egyetlen jelentett szám.

## 1. Hol rossz a módszer (rangsor)

**1. A javítás tárgya.**
- [T] A Z19 alapmérése 309 hely: sablon 154, „próza” 145, szótári idézet 7, ismeretlen 3 (`naplok/F267_hibafajtak.tsv`; egyezik az `F267_jelentes.md` 81. sorával).
- [T] A 12-07-i felmérés szerint 214 enyhe (S2–S4) hely él: 88 generátoros, 122 prózai, 2 adat, 2 ismeretlen (`naplok/S2S4_FELMERES_2026-12-07.md` 1.).
- [T] A 122 „prózai” helyből 102 egyetlen mező, a `proza:indoklas_kh`: HF49 (Strong-szám a szó helyén) 58, HF89 („ezekben a versekben” egy versre) 31, HF52 5 hely.
- [T] Ez a mező nem értelmező próza, hanem az `adat/jeloltek.tsv` `indoklas` oszlopa (B04). A HAMART-nál kb. 62 különböző szöveg, 6 vázmintában.
- [T] Az olvasói alak útja már megvan: `adat/olvasoi_indoklasok.tsv` (B76, 34 sor), hash-kulccsal és a generálást megállító szókincs-kapuval (`eszkozok/lapgen/bemenet/olvasoi_indok.py`).
- [K] Az enyhe kör a legjobb esetben is csak 92 helyet céloz a 214-ből (43%); a legnagyobb tömb „próza” címkével esett ki, pedig félig gépies adatmunka.

**2. Mérce.**
- [T] Három szám fut, egyik sem a látható hibahely. A gyors próba 174 találatából kb. 22 a kör célja.
- [T] Az ismert-lista nettó száma semmit nem mutat: a #1123 előtt 82 valódi / 46 zaj / 18 látens, utána 68 / 61 / 17 (14 valódi sor fogyott, 15 zajsor jött). A lista szintetikus kitöltést mér, nem a három lapot.
- [T] A brief szerinti mérést (a Z19 helylistáján, számmal) az `F280_jelentes.md` egyik része sem adja.
- [K] A G1+G9 valódi eredménye a mintaív fejlécei szerint legfeljebb 17 hely.

**3. Lépésméret és körítés.**
- [T] A G1+G9 ágon egy kódcommit (F280.19, 12-08 19:10), utána 12 körítő commit 21:28-ig; a merge 12-09 07:44, kb. 10 óra állt készen.
- [T] A kör 12-08 10:11 óta kb. 21,5 falióra alatt 4,2 „munkaórát” jelentett (D4: a 60 percnél hosszabb rés nem számít).
- [T] Mindhárom eddigi ellenőrzés hozott eltérést (5, 5, 6); az első kettőben 3, ill. 2 tétel a jelentés vagy a brief mezőiről szólt, nem a lapról.
- [K] PR-onként kb. 1,5–2 óra fix költség, 10–17 helyért. A szerkesztő a faliórát éli meg.

**4. Szerepek, átadások.** [T] Az egyszeri mintaív (D7) működött. [K] Nem fő ok; mellékhatás, hogy a gazda közben az ANTROP-bemenetet is vitte.

## 2. A négy javaslat

1. **Új mérce: igen, módosítva.** A számot szkript adja a helylistából, a CI veti össze a PR első sorával; fajtánként egy „javítva, ha…” feltétel is kell.
2. **A zajos detektorok szűkítése: nem most.** Elég a két detektort kivenni az összesített számból.
3. **A 3–7. lépés egy körben: módosítva, két PR**, kockázat szerint: G4+G5+G7+G8 (39 hely); G6+G11+egyedi+adat (26 hely; a G6 és G11 oka nem igazolt).
4. **A próza utána: nem.** Az `indoklas_kh` 102 helye párhuzamosan mehet (a B76 táblát érinti, nem a gazda fájljait).

## 3. Mit tennék másként

- **Egy kanonikus szám:** szkript a gyors próba kimenetén, lap × forrásosztály szerint az élő helyek, commitolt TSV-be; CI-kapu: laponként csak fogyhat, és a PR első sora egyezik vele.
- **Kapu az indoklás-mezőre:** a B76 szókincs-kapuja Strong-szám mintát is tiltson; a STRONG_SZO célja a HAMART-on 0.
- **Az ismert-listából csak a „valódi” sorok száma** jelentendő.
- **Elhagynám:** az okcsoportonkénti PR-t, teljes kaput és független ellenőrt sablonszöveg-változásnál; az ellenőr jelentés- és briefmező-tételeit (lint dolga); a gyors próba összegét mint „mért leletet”; a munkaóra-számot a szerkesztő felé (helyette falióra és eltűnt hely).

## 4. Öt lépés

| # | lépés | ár (session-óra) | várható eltűnő hely |
|---|---|---|---|
| 1 | A helylista-állapot szkriptje és CI-kapuja; a két zajos detektor ki az összegből | 1–1,5 | 0; a mai pontos szám (várhatóan 187–197) |
| 2 | Az `indoklas_kh` olvasói alakjai (B76): 6 vázminta mintaíven a szerkesztő elé, kb. 62 sor, a szókincs-kapu bővítése; külön session, párhuzamosan | 2–3 | 89, HF52-vel 94 (HAMART) |
| 3 | G4+G5+G7+G8 egy PR-ban, egy teljes kapuval, egy ellenőrrel | 2–2,5 | 39 |
| 4 | G6+G11+egyedi+adatlépések egy PR-ban; a G6 és G11 okát előbb mérni | 2,5–3,5 | 18–26 |
| 5 | Záró friss olvasás a három lapon | 1 | 0; új helyeket hozhat |

Összesen 8,5–11,5 óra, kb. 145–160 hely; marad kb. 30–40. A 2. lépés a szerkesztő szavát kéri (D8: a próza kérdése tanácsadói véleménnyel megy elé; a B76 sorai „egy kézben” készülő szövegnek számítanak-e).

## Hamis vagy pontatlan tények a kérdésben

- „A gyors próba kb. 12 perc”: a repó szerint 1,5–2 perc (mérve 106,9 mp, `F270_jelentes.md` 35.; 127 mp, `F278_jelentes.md` 36.).
- „A próza 122 enyhe helye”: 102 hely az `adat/jeloltek.tsv` indoklás-mezője (adatréteg), nem a kézi forráspróza.
- „15 ki, 15 be”: kulcs + szabály szerint igaz; a D12 ugyanerre „26 ki, 26 be”, a commit 16/16-ot ír: három szám egy diffre.
- „38 tétel (61 sablonsor)”: a mintaív 39 számozott tételt és 38 jóváhagyandó mondatot ír; a 61 csak a K23-sorban áll.
- Nem ellenőrizhető: a G2 állapota (az ág nincs az `origin`-on).

## 5. A látható hibahelyek mai száma

Eszközből nem, listából csak becsléssel: az `eszkozok/` alatt semmi nem olvassa a helylistát; az utolsó mért állapot (12-07) 214 élő enyhe hely; mai felső becslés a G1+G9 után ≤197, a G2 után kb. 187. A hátralévő terv 65 helyet céloz (35%); a 122 „prózai” helyet semmi nem célozza. S1: az `idezet:B18` 4 helye áll (N280).

## 6. A javítás tárgya

| állapot | sablon | indoklás-mező (`jeloltek.tsv`) | egyéb kézi próza | adat (idézet) | ismeretlen |
|---|---|---|---|---|---|
| Z19, 309 hely | 154 (50%) | 112 (36%) | 33 (11%) | 7 (2%) | 3 (1%) |
| élő enyhe 12-07, 214 | 88 (41%) | 102 (48%) | 20 (9%) | 2 (1%) | 2 (1%) |

A „próza” a Z19-ben laponként: TEREMT 9, HAMART 130, ISTENTISZT 6.
