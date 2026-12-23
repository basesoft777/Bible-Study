# F75, 6. menet (TM3.2): `genezis/1Moz_15_bovitett.md` — menetnapló, modell: `claude-opus-5-6`

*Kelt: 2026-12-23. Alap: a szerkesztő, 2026-12-23: „Igen, indítsd mindet”; „Mehet”. Döntés: DT1240, A) marad, a projekt olvasataként jelölve. Bemenet: `naplok/TANULMANY_JAVITAS_T0.md` 2. eset; `naplok/F75_IRANYITAS.md`; `naplok/TANULMANY_AUDIT_ugynok.md`.*

## A leletek

| # | Lelet | Forrás |
|---|---|---|
| 1 | 15:6: a vita egyik oldalára épülő mondatok jelölés nélkül; a Peshat „helyettesítő igazságként” kifejezése | audit, ⛔-jelöltek (DT61 2. eset), DT1240 |
| 2 | az „idegen igazság” Kálvin itteni szövegében nem található; Wright helye hiányzik | T0 2. eset, „Mindenképp” |
| 3 | Sod: a golgotai sötétség (Mt 27:45) párhuzama a P/R/D rétegekben nem áll | audit, 4. pont |
| 4 | a nevesített tanítók és az „Alkalmazás” rész kivétele | `naplok/F75_IRANYITAS.md` |

## Elszámolás

| # | Eredmény | Mi változott |
|---|---|---|
| 1 | javítva | Peshat, az első bekezdés utolsó mondata; Drash, az első mondat eleje; ⚠️ 15:6, utolsó mondat: a T0 A) szövege |
| 2 | javítva | ⚠️ 15:6: az „idegen igazság” helyett Kálvin állítása; Wright mellé a Róm 4:11 fordítása; a két hivatkozás a T0 képviselő-táblájából |
| 3 | javítva, feltételes alakban | a Sod a Peshat második jelenetére, a Remez első pontjára és a Drash második bekezdésére épül; a Mt 27:45 párhuzama „Ha …” alakban áll, és a szöveg kimondja, hogy az 1Móz 15 nem utal a Golgotára |
| 4 | javítva | lásd „Törölt helyek” |

A kihagyás érvet és Sod-állítást nem döntött meg: a Sod sem a tanítói részre, sem az Alkalmazás részre nem hivatkozott, és nem a 15:6 vitájára épül.

## Eltérés a T0 kész szövegétől

- A proveniencia-sor időbélyege a menet saját futásáé (`17:05Z`); az érték egyezik (2 vers).
- Két hely a T0-ban szöveg nélkül maradt, de ugyanarra az olvasatra épül, ezért jelölést kapott: a 4. szakasz „hit mint betudott igazság” alcíme és a „Motívum-napló frissítés” azonos nevű eleme.
- A ⚠️-pont megérintett sorában a „Genesis 15:6” `1Móz 15:6`, a „Calvin” Kálvin lett.
- Az 1/b. szakasz „a Remez/Sod rétegben” utalásából a Remez kikerült: a Remez a sötétségről nem szól (a 3. lelet párja).

## Meghagyva, indokkal

- A 4. szakasz Róm 4:3-idézete és az összegzés „hit-igazság tanítás” íve: a T0 szerint az idézés tény, nem a vita tárgya.
- Az 5. szakasz Pál-olvasata: Pálnak tulajdonított állítás, nem a tanulmányé.

## Törölt helyek

- 6. szakasz, „Alkalmazás és tanítványság”: a három kérdés a válaszokkal.
- 6. szakasz, „Nevesített tanítói alkalmazás”: mind az öt lépés, Kenneth Copeland és Derek Prince ismertetése a forrássorral, Kenneth Hagin és Charles Capps említése.
- A korábbi verziósor (v2) változatlan; Copeland és Prince neve már csak ott áll.

## Lekérdezések

| Mit | Proveniencia |
|---|---|
| *chásav* és *cedaká* egy versben (1Móz 15:6; Zsolt 106:31) | `scope=TAHOT-teljes+TAGNT-teljes \| forras=TAGNT_kivonat.tsv+TAHOT_kivonat.tsv \| strong=H2803+H6666 \| n=2 \| ts=2026-12-23T17:05Z` |
| a „nagy setétség” szava a fejezetben (15:12) | `scope=range:1Móz 15 \| forras=TAHOT_kivonat.tsv \| strong=H2825 \| n=1 \| ts=2026-12-23T17:04Z` |
| a golgotai sötétség verse a Károliban | `scope=range:Mt 27:45 \| forras=Karoli_1908.tsv+Karoli_kereszthivatkozasok.tsv+Karoli_KH_MEK.tsv(MEK 00161)+Karoli_KH_javitott.tsv \| n=3 \| ts=2026-12-23T17:04Z` |

A két webes forrást (Kálvin, Wright) ez a menet nem nyitotta meg újra; a hivatkozásuk a T0-ból való. A Sod levezetése `manual`.

## Javítókör (az ellenőr 1. köre után, a kapitány besorolása, 2026-12-23)

Az ellenőr ítélete RENDBEN; a naplózott apró hibákból négy javult:

1. **1. szakasz:** a „later” helyett „később”, a „still” helyett „még”.
2. **Peshat:** „chásav le-cedaká” helyett „chásav cedaká”. A TAHOT szerint a H6666 előtt az 1Móz 15:6-ban nincs elöljáró, a Zsolt 106:31-ben van (H9005). `scope=range:1Móz 15:6 | forras=TAHOT_kivonat.tsv | strong=H6666 | n=1 | ts=2026-12-23T18:17Z`; `scope=range:Zsolt 106:31 | forras=TAHOT_kivonat.tsv | strong=H9005 | n=1 | ts=2026-12-23T18:18Z`. A 15:6-ban is van egy H9005, de az a „neki” (לוֹ, *ló*) része; a szavak sorrendjének olvasása `manual`.
3. **2. szakasz, tükörfordítás:** „számította-őt” helyett „számította-azt”. A rag nőnemű: a TAHOT-ban H9034 (Os3f), a Maculában Sp3fs; a sorok olvasása `manual`. A javítás a két olvasat egyik érvét sem érinti, mert a tanulmány a ragra nem épít.
4. **Strong-szám:** H539 helyett H0539 mindkét helyen (kulcsszótábla, 7. szakasz). `scope=range:1Móz 15:6 | forras=TAHOT_kivonat.tsv | strong=H0539 | n=1 | ts=2026-12-23T18:18Z`.

## Észrevett, nem javított

- ⚠️, első pont: a teofánia három képviselője (Wenham, Mathews, Hamilton) forrás nélkül áll; az audit nem jelölte.
