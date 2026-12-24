# N326: az Alkalmazás-rész kivétele a három tematikus tanulmányból (2026-12-24)

**A szerkesztő szava:** „Igen, vegyük ki” (2026-12-24; a kérdés: „Kikerüljön az Alkalmazás rész és a nevesített tanítók a három tematikus tanulmányból is (Melkizedek, Rafaim, Isten fiai–Nefilim)?”) — a mért eredmény: a három fájlban 0 Alkalmazás-szakasz és 0 tanítóra épülő mondat maradt; csak a verziósorok és a megszűnt Q5 említi őket.

Modell: `claude-opus-5-6` (a tanulmány-szál 5. kapitánya). Ág: `claude/f75-n326`. Proveniencia: manual (szövegtörlés, lexikai lekérdezés nem futott).

## Mi került ki

| Tanulmány | Törölt hely |
|---|---|
| Melkizedek | az egész 5. pont; a 4. pont Prince-re mutató tagmondata és a mögötte álló naplóblokk; a 6. pont (c) eleme; az önellenőrzés tanítói félmondata |
| Rafaim | az egész 5. pont; az önellenőrzés tanítói félmondata |
| Isten fiai–Nefilim–Gibborim | az egész 5. pont; a 2. és a 4. pont Prince-mondata |

A számozás nem tolódik (DT1261 (4)): a 6. pont száma marad, a Q1 öt szakaszt kér, a Q5 elavultként áll, ahogy a 4. sablonban.

## Elveszett-e lelet vagy érv

Nem. A törölt részek saját (nem tanítótól vett) állításai máshol is állnak:

| Törölt állítás | Ahol megmarad |
|---|---|
| Melkizedek: a kenyér és a bor az utolsó vacsora előképe; Isten kegyelme megelőzi az ember válaszát | 3. pont, Sod |
| Melkizedek: honnan jön az áldás, az önkéntes tized | 3. pont, Peshat és Drash |
| Melkizedek: „királyi papság” (1Pét 2:9, 2Móz 19:6) | 1. pont táblázata, 4. pont |
| Rafaim: a legyőzhetetlennek látszó hatalom átmeneti; a hanyatlás íve Ógtól Dávid koráig | 3. pont, Remez és Drash |
| Rafaim: a 4Móz 13:34 a kémek szava | 3. pont, (a) vita; a versszám javítása a v3 verziósorban és a 6. pontban |
| Isten fiai: a határok átlépése, a hírnév hajszolása, Bábel | 3. pont, Drash |

Az azonosító olvasat két érve (szintaktikai közelség, a Septuaginta γίγαντες szava) változatlan. Prince csak képviselője volt, nem érve.

## Lapot érint-e

Nem. A `lap_hibaszam.py` `lapbemenet_e()` függvénye szerint a három tanulmány nem lapbemenet; a KIRALY-001, a MENNY-001 és a HODIT-001 lapja befagyasztott (`adat/lap_befagyasztas.tsv`), újat a cikk nulláról írása hoz.

## Ami elavult, és szándékosan nem változott

Mindegyik lapbemenet vagy abból generált fájl, ezért a módosításuk új lapmérést kér; az N328-hoz kötve:
- `adat/res_forras.tsv`: a KIRALY-001, a MENNY-001 és a HODIT-001 `alkalmazas` és `tanitoi` sora (6 sor) a megszűnt 5. pontra mutat;
- `motivumok/KIRALY-001.md` (29. és 36. sor), `motivumok/MENNY-001.md` (19. sor), `motivumok/HODIT-001.md` (26. sor): a nevesített tanítói keresés említése; ugyanez a `Lezart_tematikus_tanulmanyok_index.md`-ben is.
