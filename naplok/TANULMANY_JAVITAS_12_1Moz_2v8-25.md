Modell: `claude-opus-5-6` (gazda, felhő; a kért modell Opus 5.6, egyezik)

# F75 TM2.7, 12. menet: `genezis/1Moz_2v8-25_bovitett.md` — menetnapló (2026-12-23)

*Ág: `claude/f75-tm2-7`. Brief: `naplok/F75_MENET_BRIEF.md`; terv: `naplok/F75_TERV_2026-12-23.md` 9.2; felülíró: `naplok/F75_IRANYITAS.md`. A tanulmánynak nincs kereszthivatkozás-naplója a `genezis/naplok/` alatt.*

## A leletek

| # | Lelet | Forrás | Állapot |
|---|---|---|---|
| 1 | 3. szakasz, Sod: az Ef 5:31-32 (Krisztus és az egyház) nincs levezetve a P/R/D rétegekből | audit, 4. pont (RÉSZBEN) | javítva: levezetés a Peshat és a Drash 2:24-ről szóló pontjából, az előremutatás Pál olvasataként |
| 2 | 4. szakasz, Sod alatt: az 1. lelet párja (cím, irányjelölés, magyarázó sor) | saját keresés a teljes fájlban | javítva: ugyanaz a megkötés |
| 3 | 6. szakasz: az „Alkalmazás és tanítványság” rész | irányítás, 1. pont | javítva: az egész rész törölve |
| 4 | 3. szakasz, Remez: a 2:25 és a 3:1 hasonló hangzása „sok kommentátor szerint tudatos irodalmi szójáték”, név és forrás nélkül | irányítás, 3. pont; brief B5; a DT1248 (2) mintája | javítva: az állítás kikerült; a két szó közelsége mint megfigyelés maradt |
| 5 | 7. szakasz, a H6174 sora: a 4. lelet párja („irodalmi szójáték”) | saját keresés a teljes fájlban | javítva: „hangzásbeli közelség” |

**Mérleg: 5 lelet, 5 javítva, 0 meghagyva.** Döntés: DT-F75r (`dontesek/uj/f75-tm2-7.md`).

## Mi változott, és miért

- **1–2. Sod.** A levezetés két pontra mutat: a Peshatra (2:24: elhagyás, ragaszkodás, egy test) és a Drashra (a házasság teremtési rendelés, erősebb a szülő és a gyermek kötelékénél). Az új elem, Krisztus és az egyház, az Ef 5:31-32-ből jön, és a szöveg ezt ki is mondja. Kikerült, hogy az előremutató jel „már itt, a teremtés hajnalán” a házasságban van, és hogy a következtetés „nem önkényes ráépítés”. A Sod-állítás nem dőlt meg, új Sod-tartalom nincs.
- **4–5. Remez.** A „sok kommentátor” mögött nincs név, a forráslapon sincs, ezért a narrátor szándékáról szóló állítás kimaradt. A Remez érve (a két szó közel áll, de közös gyökük nem igazolt) nem változott. **A kapitány figyelmébe**, mert az audit leletei közt nem szerepelt; a minta a DT1248 (2).

## Törölt helyek (irányítás, 6. pont)

- 6. szakasz, „Alkalmazás és tanítványság”: mind a három számozott pont. Rá mutató mondat, címrész vagy önellenőrző tétel a tanulmányban nem volt; nevesített tanító sem.
- 3. szakasz, Remez: a „sok kommentátor szerint tudatos irodalmi szójáték a narrátor részéről” állítás.

## Lekérdezések

- `lekerdez.py karoli "1Móz 2:24"`: 4 kapcsolódó igehely, köztük Ef 5:31. `scope=range:1Móz 2:24 | forras=Karoli_1908.tsv+Karoli_kereszthivatkozasok.tsv+Karoli_KH_MEK.tsv(MEK 00161)+Karoli_KH_javitott.tsv | n=4 | ts=2026-12-23T17:10Z`
- `lekerdez.py karoli "Ef 5:31"`, n=3, és `"Ef 5:32"`, n=0: a tanulmány idézete egyezik a repó szövegével. `scope=range:Ef 5:31`, ill. `range:Ef 5:32`, ugyanaz a `forras`, `ts=2026-12-23T17:10Z`
- `lekerdez.py tsk "1Móz 2:24"`: 31 igehely, köztük Ef 5:31 (Votes=60). `scope=range:1Móz 2:24 | forras=TSK_kereszthivatkozasok.tsv+Karoli_versmegfeleltetes.tsv (tsk_kulcs, KJV->Károli) | n=31 | ts=2026-12-23T17:10Z`
- `lekerdez.py scan H1320` és `scan H0259 --szakasz "1Móz 2:24"`: „egy test”, n=1 és n=1. `scope=range:1Móz 2:24 | forras=TAHOT_kivonat.tsv | ts=2026-12-23T17:10Z`
- `lekerdez.py scan G3466 --szakasz "Ef 5:32"` (*müsztérion*) és `scan G4561 --szakasz "Ef 5:31"` (*szarx*), n=1 és n=1. `forras=TAGNT_kivonat.tsv | ts=2026-12-23T17:10Z`
- `lekerdez.py scan H5828`: 21 igehely, 21 szó-előfordulás. `scope=TAHOT-teljes | forras=TAHOT_kivonat.tsv | strong=H5828 | n=21 | ts=2026-12-23T17:10Z`
- A Sod megfogalmazása és a levezetés: `manual`.

## Észrevett, nem javított

- **7. szakasz, az *ézer kenegdó* sora: „151 / 151”.** Az *ézer* (H5828) száma 21 (a fenti lekérdezés); a 151 csak a *neged* (H5048) szó-előfordulása (`scope=TAHOT-teljes | forras=TAHOT_kivonat.tsv | strong=H5048 | n=143 | ts=2026-12-23T17:10Z`, 143 igehely, 151 szó). Hibás szám.
- Ugyanebben a táblában a „Teljes-előfordulás” oszlop szó-előfordulást ad, kivéve a *dávak* (H1692) sorát, ahol 52 igehely áll (54 szó). Több szám 1–4-gyel kisebb a mai lekérdezésnél (H6086: 330, H3808: 5170, H0376: 1664, H1320: 270, H0259: 971 szó; mind `scope=TAHOT-teljes | forras=TAHOT_kivonat.tsv | ts=2026-12-23T17:10Z`).
- 7. szakasz, a H6174 sora: az 1Móz 2:9 és a Jel 22:2 LXX-kapcsolata nem ehhez a szóhoz tartozik.
- **Az *avad*–*sámar* vita egyik oldala több helyen jelzés nélkül áll:** a 2. szakasz megjegyzése („Ez nem véletlen szóhasználat”) és a 4. szakasz Remez-hivatkozása („ami megerősíti a … szentély-párhuzamot”), miközben a Drash ⚠️ (1) nyitva hagyja. Az audit nem jelezte.
- A Drash ⚠️ (2) „hagyományos olvasat” oldalán fordítások állnak (LXX, Károli), szövegmagyarázó nem; az audit rendben lévőnek ítélte.
- 4. szakasz: a Jel 22:1-2, a 4Móz 3:7-8 és a Mal 2:14-15 idézete eltér a repó Károli-szövegétől; a Mal 2:15-ben „hiszen egygyé tett titeket” nem áll (`lekerdez.py karoli`, `forras=Karoli_1908.tsv+… | ts=2026-12-23T17:10Z`). A Drash kereszthivatkozása erre a szövegre épít.
- 4. szakasz, „Új motívum, amit érdemes felvenni”: a két motívum a naplóban már áll (`motivumlog/PaRDeS_motivumok.md` 281. és 283. sor, `manual`).
- `genezis/1Moz_3v1-6_bovitett.md`, 42. és 129. sor: a 4. lelet állítása („tudatos irodalmi eszközöket alkalmaz”) ott is áll; a fájl nem ezé a meneté.

## Ellenőrzés

- A verziósorokon kívül a tanítói lista nevei, az „Alkalmazás és tanítványság”, a „képviselő nem azonosítva” és a „sok kommentátor”: 0 találat (`manual`, szkriptes keresés).
- `futtat.py` a tanulmányon (alap: a merge-base, `c539d2e42`): 0 HIBA; az E12- és E13-jelentések csak meg nem érintett sorokon állnak.

## Javítókör (2026-12-23)

*Alap: a #1491 PR „Besorolás” kommentje (a 3. kapitány; az 1. ellenőrzés RENDBEN). A fenti „Észrevett, nem javított” lista a kör előtti állapotot mutatja.*

| # | Tétel | Állapot |
|---|---|---|
| J1 | 7. szakasz: az *ézer* (H5828) száma; az *echád* (H0259) száma | javítva: 151 → 21, 969 → 971; a H5048 száma (151) maradt; a megérintett két sor kiejtést és négyjegyű Strong-számot kapott |
| J2 | 4. szakasz, Drash: a Mal 2:14-15 idézete és magyarázata | javítva: a repó Károli-szövege; feltételes alak. Az *echád* a 2:15-ben megvan (két szó-előfordulás), ezért a kulcsszó marad |
| J3 | 2. és 4. szakasz: az *avad*–*sámar* szentély-olvasat jelzés nélkül | javítva: mindkét helyen „vitatott”, a Drash ⚠️ (1) pontjára mutatva; az „Ez nem véletlen szóhasználat” kikerült |
| J4 | 4. szakasz, Sod: „a legközvetlenebb, legexplicitebb újszövetségi visszautalás” | javítva: kikerült |

**Mérleg: 4 tétel, 4 javítva.**

Lekérdezések (mind `ts=2026-12-23T17:33Z`):

- `scan H5828`: 21 igehely, 21 szó. `scope=TAHOT-teljes | forras=TAHOT_kivonat.tsv | strong=H5828 | n=21`
- `scan H5048`: 143 igehely, 151 szó. `scope=TAHOT-teljes | forras=TAHOT_kivonat.tsv | strong=H5048 | n=143`
- `scan H0259`: 740 igehely, 971 szó. `scope=TAHOT-teljes | forras=TAHOT_kivonat.tsv | strong=H0259 | n=740`
- `scan H0259 --szakasz "Mal 2:15"`: 1 igehely, 2 szó. `scope=range:Mal 2:15 | forras=TAHOT_kivonat.tsv | strong=H0259 | n=1`
- `karoli "Mal 2:14"` (n=1), `"Mal 2:15"` (n=2), `"Mt 19:5"` (n=1; a kereszthivatkozása az 1Móz 2:24): `forras=Karoli_1908.tsv+Karoli_kereszthivatkozasok.tsv+Karoli_KH_MEK.tsv(MEK 00161)+Karoli_KH_javitott.tsv`
- A Mal 2:15 feltételes magyarázata: `manual`, a kapitány szövege szerint.

Nem módosítva, mert a besorolásban nem szerepel: a *bászár echád* sorában a H1320 száma 269 (a lekérdezés 270 szót ad); a 4. szakasz Összegzése a házassági egységet „a Szentírás egészén át” normatívnak mondja, a Mal 2:15 feltétele nélkül.
