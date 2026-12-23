# F75, 4. menet (TM3.1): `genezis/1Moz_1v1_bovitett.md` — menetnapló, modell: `claude-opus-5-6`

*Kelt: 2026-12-23. Alap: a szerkesztő, 2026-12-23: „Igen, indítsd mindet”. Döntés: DT1241, B) feltételes. Bemenet: `naplok/TANULMANY_JAVITAS_T0.md` 3. eset; `naplok/F75_IRANYITAS.md`; `naplok/TANULMANY_AUDIT_ugynok.md`.*

## A leletek

| # | Lelet | Forrás |
|---|---|---|
| 1 | az אֵת (*ét*) „nincs önálló Strong-szám” | audit, 1. pont |
| 2 | csonka ⚠️-hivatkozás az Alapkérdésekben (szerzőség) | audit, 4. pont |
| 3 | csonka ⚠️-hivatkozás a tanítói részben (az *elohím* többes alakja) | audit, 4. pont |
| 4 | a *bará* „soha” állítása és a rá épülő érv a semmiből teremtés mellett | DT61 3. eset, DT1241 |
| 5 | Sod: az idő teremtése levezetés nélkül | audit, 5. pont |
| 6 | a nevesített tanítók és az „Alkalmazás” rész kivétele | `naplok/F75_IRANYITAS.md` |

## Elszámolás

| # | Eredmény | Mi változott |
|---|---|---|
| 1 | javítva | a kulcsszótábla cellája H0853; a tábla alatt a lekérdezés sora |
| 2 | javítva | a „lásd lent a ⚠️ jelzésnél” kikerült: a tanulmányban nincs ilyen pont |
| 3 | javítva | a hivatkozás a tanítói résszel együtt kikerült |
| 4 | javítva, feltételes alakban | kulcsszótábla; a 2. pont ⚠️ megjegyzése; a lexikai teljesség-ellenőrzés utolsó mondata; Drash első mondata; Drash ⚠️ 2 lexikai adaléka; Zsolt 33:6; a Drash-idézet címe és a Zsid 11:3 magyarázata; 6. pont, „Bibliai nyelvek” és „Vitatott pontok jelzése”; 7. pont, a *bará* sora |
| 5 | javítva, feltételes alakban | a Sod a Peshat merizmusára, a ⚠️ 1–2. pontra és Augustinusra (5. pont) épül |
| 6 | javítva | lásd „Törölt helyek” |

A kihagyás érvet és Sod-állítást nem döntött meg: a Sod sem a tanítói részre, sem az Alkalmazás részre nem hivatkozott.

## Eltérés a T0 kész szövegétől

- **A *bará* proveniencia-sora saját futásból való, `n=47`.** A T0-ban `n=55` áll; a `lekerdez.py` `n` mezője az igehelyek száma (47), az 55 a szó-előfordulásoké.
- A Drash ⚠️ 2-ben Ibn Ezra és Ramban mellé bekerült a kommentár hivatkozása, a T0 képviselő-táblájából. A két oldalt ez a menet nem nyitotta meg újra.
- Három, a T0-ban szöveggel nem megadott hely a szűkített érvhez igazodott: a lexikai teljesség-ellenőrzés utolsó mondata („új, eddig ki nem használt megfigyelés”), a „Vitatott pontok jelzése” zárójele, és a „Bibliai nyelvek” zárójeles mondata (törölve, a T0 szerint).
- A megérintett sorok E12- és E13-találata is javult: két helyen a 2026-09-02-i dátum kikerült (a v5 verziósorban megvan), a 7. pont *bará*-sora kiejtést kapott.

## Törölt helyek

- 6. pont, „Alkalmazás és tanítványság”: a három kérdés a válaszokkal.
- 6. pont, „Nevesített tanítói szemszög”: Derek Prince, Kenneth Hagin, Charles Capps, a forrássor és az összegzés.
- A korábbi verziósorok (v3–v6) változatlanok.

## Lekérdezések

| Mit | Proveniencia |
|---|---|
| az *ét* a versben (1 igehely, 2 szó) | `scope=range:1Móz 1:1 \| forras=TAHOT_kivonat.tsv \| strong=H0853 \| n=1 \| ts=2026-12-23T15:21Z` |
| a *bará* minden előfordulása (47 igehely, 55 szó) | `scope=TAHOT-teljes \| forras=TAHOT_kivonat.tsv \| strong=H1254 \| n=47 \| ts=2026-12-23T15:21Z` |
| a *bará* igetörzsei: Qal 38, Nifal 10, Piél 5, Hifil 1 | `scope=Macula_heber-teljes \| forras=Macula_heber_*.tsv (strong, morf oszlop) \| strong=H1254 \| n=54 \| ts=2026-12-23T15:24Z` (saját olvasó szkript) |

A TAHOT 55 és a Macula 54 szavának különbsége a 2Sám 12:17 „evék” igéje: a TAHOT H1254, a Macula H1262 alá sorolja (`scope=range:2Sám 12:17 | forras=TAHOT_kivonat.tsv | strong=H1254 | n=1 | ts=2026-12-23T16:14Z`). Ez az „enni” ige, a Qal-állítást nem érinti.

A Piél öt helye: Józs 17:15, 17:18; Ez 21:19 (kétszer); 23:47. A cselekvő megállapítása `manual`, a T0 és a BDB nyomán.

## Javítókör (az ellenőr 1. köre után, a kapitány döntése, 2026-12-23)

1. **Peshat:** a „grammatikailag önálló” helyett „a tanulmány … olvassa (lásd ⚠️ 1)”; a „minden más létezőt megelőzően” kikerült, mert a Drashban és a Sodban ez feltétel.
2. **2. pont, a *bará* NAPLO-blokkja:** a TAHOT és a Macula számának különbsége megnevezve (2Sám 12:17).
3. **4. pont, Zsid 11:3:** *ex phainoménon* helyett *mé ek phainomenón*; a tagadószó hiányzott. `scope=range:Zsid 11:3 | forras=TAGNT_kivonat.tsv | strong=G3361 | n=1 | ts=2026-12-23T16:14Z`; `scope=range:Zsid 11:3 | forras=TAGNT_kivonat.tsv | strong=G5316 | n=1 | ts=2026-12-23T16:14Z`.
4. **Drash ⚠️ 2:** „Ibn Ezra ezért tagadja” helyett „az 1:21 és az 1:27 alapján tagadja”, a T0 képviselő-táblája szerint.

Az ellenőr jelentése: `naplok/ELLENOR_F75_04.md`.

## Észrevett, nem javított

- 2. pont: az אֵת (*ét*) jelentése „jelöletlen tárgyeset-jelölő partikula”; a „jelöletlen” itt félreérthető.
- 6. pont: az *elohím* többes alakjának két olvasata („majestic plural”, trinitárius) képviselő nélkül áll; az audit nem jelölte.
- Két nullázatlan Strong-szám (H430, H776) a nem érintett sorokon marad (terv, 2. pont).
