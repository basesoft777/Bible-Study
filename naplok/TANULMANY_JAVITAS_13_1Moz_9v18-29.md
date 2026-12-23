Modell: `claude-opus-5-6` (gazda, felhő; a kért modell Opus 5.6, egyezik)

# F75 TM1.4, 13. menet: `genezis/1Moz_9v18-29_bovitett.md` — menetnapló (2026-12-23)

*Ág: `claude/sleepy-wright-t40jq1` (a környezet adta név). Brief: `naplok/F75_MENET_BRIEF.md`; terv: `naplok/F75_TERV_2026-12-23.md` 9.2; felülíró: `naplok/F75_IRANYITAS.md`. A tanulmánynak nincs kereszthivatkozás-naplója a `genezis/naplok/` alatt.*

## A leletek

| # | Lelet | Forrás | Állapot |
|---|---|---|---|
| 1 | 3. szakasz, Sod: „sok értelmező szerint”, forrás nélkül | audit, 4. pont (RÉSZBEN) | javítva: kikerült, név nem került a helyére |
| 2 | 3. szakasz, Sod: az Ef 2:13 nincs levezetve a P/R/D rétegekből | audit, 4. pont (RÉSZBEN) | javítva: feltételes alak, levezetéssel |
| 3 | 4. szakasz, Sod alatt: az 1. lelet párja („sok értelmező … előképeként érti”) | saját keresés a teljes fájlban | javítva: kikerült, a Sod feltételére utal |
| 4 | 6. szakasz: az „Alkalmazás és tanítványság” rész, benne Charles Capps | irányítás, 1–2. pont | javítva: az egész rész törölve |
| 5 | záró jegyzet: Derek Prince és az „Alkalmazás 4. pont” említése | irányítás, 1–2. pont | javítva: a mondat törölve |
| 6 | 3. szakasz, „Miért Kánaán kap átkot”, (c) olvasat: „mások”, képviselő nélkül | irányítás, 3. pont; brief B5 | javítva: az olvasat törölve |

**Mérleg: 6 lelet, 6 javítva, 0 meghagyva.** Döntés: DT-F75s (`dontesek/uj/sleepy-wright-t40jq1.md`).

## Mi változott, és miért

- **1–2. Sod.** Az állítás ma két lépésben feltételes. Az első feltétel: Sém sátrai azt a közösséget jelentik, amelynek Istene „Sém Istene”. A levezetés a Peshat (Jáfet áldása: tágasság és lakás Sém sátraiban, 27. v.) és a Drash („Sém Istene”, 26. v.) pontjára mutat. A második: ha ez áll, az Ef 2:13 ugyanezt a mozgást írja le. Új Sod-tartalom nincs, a Sod-állítás nem dőlt meg.
- **3. A 4. szakasz párja** ugyanezt a feltételt kapta. A két vers kapcsolatát névtelen értelmezők helyett a TSK sora adja, a gyenge súly (Votes=1) kiírásával. Az Összegzés „a pogányok jövőbeli befogadása” fordulata is a Sod feltételére utal.
- **6. A (c) olvasat.** Az audit az 5. pontot (⚠️ képviselő) ennél a tanulmánynál OK-nak ítélte. Az irányítás 3. szabálya későbbi és szigorúbb: képviselő nélkül az állítás kimarad. A forráslapon ehhez a tanulmányhoz nincs név. Az (a) Wenham és Hamilton, a (b) a rabbinikus hagyomány, ezért a pont megáll nélküle. **A kapitány figyelmébe**, mert az audit leletei közt nem szerepelt.

## Törölt helyek (irányítás, 6. pont)

- 6. szakasz, „Alkalmazás és tanítványság”: mind a négy számozott pont, a negyedik a Charles Capps-szemszög és a forrássora (*The Tongue: A Creative Force*, 1976).
- Záró jegyzet: a Derek Prince-integrációról szóló „Lezárt kérdés” mondat; a Noé-*toledot* lezárását kimondó mondat maradt.
- 3. szakasz: a (c) olvasat. A Sodban és a 4. szakaszban: a „sok értelmező” fordulat.

## Lekérdezések

- `lekerdez.py tsk "1Móz 9:27"`: 13 igehely, köztük Ef 2:13 (Votes=1). `scope=range:1Móz 9:27 | forras=TSK_kereszthivatkozasok.tsv+Karoli_versmegfeleltetes.tsv (tsk_kulcs, KJV->Károli) | n=13 | ts=2026-12-23T15:21Z`
- `lekerdez.py karoli "Ef 2:13"`: `scope=range:Ef 2:13 | forras=Karoli_1908.tsv+Karoli_kereszthivatkozasok.tsv+Karoli_KH_MEK.tsv(MEK 00161)+Karoli_KH_javitott.tsv | n=1 | ts=2026-12-23T15:21Z`
- `lekerdez.py scan H8035 --szakasz "1Móz 9:26-27"`: Sém neve mindkét versben áll. `scope=range:1Móz 9:26-27 | forras=TAHOT_kivonat.tsv | strong=H8035 | n=2 | ts=2026-12-23T15:21Z`
- `lekerdez.py scan H3315 --szakasz "1Móz 9:27"` (Jáfet), n=1; `scan H7931` („lakik”), n=1; `scan H0168` („sátor”), n=1: mind `scope=range:1Móz 9:27 | forras=TAHOT_kivonat.tsv | ts=2026-12-23T15:21Z`
- A Sod feltételes megfogalmazása és a levezetés: `manual`.

## Észrevett, nem javított

- 4. szakasz, az Ef 2:13 idézete: „kik régen távol valátok”; a repó Károli 1908-as szövegében „kik egykor távol valátok” áll (a fenti lekérdezés).
- 2. szakasz, a 9:26 Károli-idézete: „Sém Istene, néki légyen szolgája Kanaán”; a repó szövege: „Sémnek Istene” (`scope=range:1Móz 9:26 | forras=Karoli_1908.tsv+… | ts=2026-12-23T15:21Z`).
- A 27. vers „lakozzék” igéjének alanyát a tanulmány vita nélkül Jáfetnek veszi; hogy Istenre is érthető, nem említi (`manual`). A Sod erre a Peshat-olvasatra épül.
- 4. szakasz, Összegzés: angol szó a magyar szövegben („world-order”); 3. szakasz: „genuinely nyitott”.
- 7. szakasz: `Gen 9:27` régi versalak; a TZ1 listáján már rajta van.

## Ellenőrzés

- A verziósorokon kívül a tanítói lista nevei, az „Alkalmazás és tanítványság”, a „képviselő nem azonosítva” és a „sok értelmező”: 0 találat (`manual`, szkriptes keresés).
