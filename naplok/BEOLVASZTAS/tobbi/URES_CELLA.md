# A 652 helykitöltő LSJ-cella kiürítése: mit kezel, és mi méri kimaradásnak

*(2026-12-25: a kiürítési lista ma 646 sor; hat szó névvel nyitott. A mérés a 652 soros állapoté.)*

**Lelet: az olvasó, a lapgenerátor és a nyílt mag jól kezeli az üres cellát, de csak ha az `adat/lsj_forras_javitas.tsv` 652 sorának `modul_hash`-e együtt változik; a négy szám mérője a mai kódjával elbukik (angol 0/652, olvasó 0/652).**

`scope=a lsj_potszoveg_csere.tsv 652 sora, négy fa-változat ideiglenes másolatban | forras=LSJ_teljes.tsv, adat/lsj_forras_javitas.tsv, az eszközök közvetlen hívása | ts=2026-12-23` · mérte: claude-sonnet-5-6

Változatok: **A** = mai fa; **B** = cella üres, javítótábla változatlan; **C** = cella üres, a 652 javítósor törölve; **D** = cella üres, a javítósor marad, `modul_hash` = `e3b0c44298fc1c14` (az üres szöveg lenyomata). A 652 Strong mind a javítótáblában áll, mind `nincs_szocikk`, a hash ma mind egyezik.

## Fogyasztók

| fogyasztó | mit ad ma | mit ad üres cellával | ítélet |
|---|---|---|---|
| `sqlite_epit.py:1085` + `lsj_forras_javit.alkalmaz` (`:439`) | 5522 sor, a 652 cella üres | B: **`JavitasHiba: G0002 … modul_hash`**, a tábla nem épül. C, D: bájtra azonos `lsj` tábla A-val | rendezendő (javítótábla) |
| `lsj_forras_javit.ellenoriz` | 0 hiba | B: 652 hiba; C, D: 0 | D-vel rendben |
| `teszt_lsj_forras_javit.py` (27 teszt) | zöld | B: 3 bukik; C: 5 bukik; D: zöld | D-vel rendben |
| olvasó (`blokkok.py` `_f_lsj`, `_ures_lsj`) | 652/652: „A használt LSJ-forrásban (Perseus) ehhez a szóhoz nincs önálló szócikk.” | C, D: ugyanaz a mondat, 0 eltérés (B: nincs adatbázis) | rendben |
| lapgen, forrás-javítás (`bemenet/nyelvi_hatter.py:74` `szulo`) | mind None | B: **652 `BemenetHiba`**; C, D: mind None | D-vel rendben |
| lapgen, szó-eredet (`b79_szo_eredet`, `szo_eredet.lsj_fej_zarojel`) | 652 × `nincs`, zárójel 0 | 652 × `nincs`, 0 eltérés | rendben (lásd M1) |
| `lexikon_general.lsj_csonk` (nyers táblát olvas) | 1 találat: G1901 („Middle voice from G1909 and G1614”) | None: 1 eltérés | rendben: G1901 nincs az `elofordulasok`, a `motivumok`, a `lexikon_hivatkozasok` táblában és lapon sem |
| `teszt_szo_eredet.py` (20), `teszt_szocikkek.NyelviHatterGorog` (8) | zöld | B, C, D: zöld | rendben |
| `nyilt_mag_export.py` | az LSJ-t nem olvassa (a kódban nem szerepel; `nyilt_mag/forrasok_es_licencek.tsv`: „kizárva”) | ugyanaz (kódból) | rendben |
| négy szám (`azonossag/naplo.py`, `meres.py`), 652 törlő naplósorral | – | C, D: **angol 0/652** („nem egyértelmű hely”, `naplo.py:597`: üres cellára nincs keret), **olvasó 0/652** („az olvasó erre a szóra nem ad blokkot”, `meres.py:331`, `naplo.py:651`); magyar, cikk: `-`; `rendben: False` | **rendezendő** |
| `minoseg.py:415` (görög alakok) | 70 816 alak | 70 320 (−496). Ezek között 7 Thayer-token alakja; az arány 88,0299% → 88,0226%. Az M3 mindkét oldalt ugyanazzal a mai halmazzal méri, ezért nem bukik (kódból) | rendben |
| `adatmero/thayer_belso.py:46` (görög tanúalakok) | 110 342 alak | 110 099 (−243) | újrafuttatáskor több lelet jöhet |
| `cremer_ocr_javit.py:535` (LSJ+TBESG részszöveg) | – | a törölt cellák 730 görög alakjából 300 máshol nem található | újrafuttatáskor más jelölthalmaz |
| `olvaso_pilot/bovites.py:223` | 652 sor, szöveggel | 652 sor, üres szöveggel | rendben |
| `olvaso_pilot/felmeres.py:495` | LSJ „van” 652 | 0 (a helyes szám); a magyarázó címke „a tábla nem ad sort” pontatlan, a sor megvan (kódból) | egyszeri mérés, elfogadható |
| `olvaso_pilot/db_meres.py`, `meres.py`, `sablon.html` | sorszám; üresnél „nincs” jelzés | ugyanez (kódból, nem futott) | rendben |
| `ellenoriz.py` 13. szabály | 2 LSJ-fordítás (G2564, G0086) | egyik sincs a 652 között (adatból; az `ellenoriz.py` nem futott) | rendben |

Kiadott lapon a 652 közül 5 Strong áll, csak szólistában vagy táblasorban: G0076, G2591, G2653, G4191 (HAMART-001), G4590 (ISTENTISZT-001). A mért függvényeknél egyikük értéke sem változik (D).

## A beírással együtt változzon

1. `adat/lsj_forras_javitas.tsv`: a 652 sor **maradjon**, a `modul_hash` legyen `e3b0c44298fc1c14`. Ne töröljük (C): öt teszt bukik, és a `--keszit` visszaírná a sorokat (kódból). Az `alkalmaz` hívása (`sqlite_epit.py:1085`, `meres.py`) változatlan maradhat. A `modul_hash` a folt-kapuban kísérő oszlop (`folt_kapu.py:84`), nem kér okot (kódból).
2. `eszkozok/azonossag/naplo.py` `negy_szam`: ág a kiürült cellára (`c.szoveg == ''`): angol `J`, ha a mai cella üres, különben `R`; olvasó `-`, csak a pontos „nem ad blokkot” üzenetre, minden más hiba marad `H`. Ideiglenes másolatban kipróbálva: angol 652/652, olvasó `-` 652, `rendben: True`. Egységteszt is kell hozzá. A minőségőrt a próba nem futtatta.
3. A lánc naplójába a 652 cella mellé a 652 javítótábla-sor is (kiegészítő alak: `fajl`, `kulcs`): az `adat/lsj_*` mért fájl, az M2 különben bukik. Az M4 vak minta a törlésekre is kell (mindkettő kódból).

## Megjegyzés, nem feltétele a beírásnak

- **M1.** A lapgen a nyers táblát olvassa, ezért üres cellájú motívumszónál „Az LSJ nem ír az eredetéről.” állna (`s4.p8.eredet.lsj.nincs`), nem „Az LSJ-ben nincs ilyen címszó.” (`…nincs_szocikk`). Ma is ugyanez áll (a helykitöltőre), és a 652 egyike sem motívumszó a kiadott lapokon. A pontos mondathoz a `szo_eredet.py:380` előtt az üres mezőt „nincs szócikk”-ként kellene kezelni.
- Nem futott: lapgen, teljes db-építés, `minoseg.py ellenoriz`, az olvasó-szerver teljes tesztsora.
