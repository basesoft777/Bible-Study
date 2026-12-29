# Feladat a MiniMaxnak — döntéshivatkozás a lapgenerátor szabályfüggvényei mellé, 2. változat (egymásra épülő csomag), 2026-12-29

*Kiadta: az F241 gazdája a szerkesztő szavára („ez is mehetne minimaxnak”, 2026-12-29). Alap: KU6.1, D64. Ez a fájl a teljes feladat; az első változat (`FELADAT_MINIMAX_2026-12-29.md`) nem érvényes.*
**Modell:** `MiniMax-M4`, effort `high`.

## A cél
A lapgenerátorban 719 függvény dönt arról, mi kerül a lapra és hogyan. Ebből 555 mellett ma nem áll, melyik döntés vagy tétel írta elő a szabályt. Mindegyik `def` sorának végére kerüljön oda a bizonyítható hivatkozás, vagy a `NINCS`, ha a teljes keresés után sincs ilyen.

**Két hiba van, és egyenlő súlyú:** a hivatkozás, amely nem erről a szabályról szól; és a `NINCS`, amely mellett a repóban ott áll a szabályt kimondó tétel.

## Amit az első 40 mutatott
Egy másik modell mind a 40-et összevetette a források szövegével: 29 jó, 11 hibás. A 17 hivatkozásból 2, a 23 `NINCS`-ből 9 volt hibás.
- **Kihagyott tétel (9):** a nyom a commitüzenet **törzsében** állt, nem a címében; vagy `DT-F…` alakban, átszámozás előtt; vagy a függvény nevével a `NYITOTT_FELADATOK.md`-ben; vagy csak a PR-ben.
- **Azonos tárgy, más szabály (1):** a döntés arról szólt, honnan jön a cella szövege, a függvény arról dönt, mi áll a cellában.
- **Fölös második azonosító (1):** egy jó azonosító mellé egy munkamenet-szabály is bekerült.

## Mit írhatsz
- Csak ezt: `eszkozok/lapgen/**/*.py`, a `tesztek/` mappa **nélkül**.
- Csak a listán levő függvény `def`-kezdősorának **végére**, két szóközzel, pontosan így:

```python
def elso(x, y):  # ok: DT123
def masodik(szo):  # ok: KI12.3, F241-K12
def harmadik(sor):  # ok: NINCS
def tobbsoros(elso,  # ok: DT123
              masodik):
```

(A fenti azonosítók csak az alakot mutatják.)
- Magyarázat, magyar mondat, új sor, átnevezés, formázás **tilos**. A kód és a sorok száma nem változik. Ha hibát látsz a kódban, nem javítod: a végén egy sorban jelented.
- A mércét, a teszteket, a döntésfájlokat és minden mást csak olvasol. Segédszkriptet a repón kívüli ideiglenes mappába írj.

## Mi a jó hivatkozás
| Rend | Azonosító | Hol áll a szövege |
|---|---|---|
| 1. | `DT123`, `DT-F241abc` | `DONTESEK.md` (egy sor egy döntés), `dontesek/uj/`; átszámozás: `adat/szamkiosztas_naplo.tsv` |
| 1. | `D12` | `naplok/F241_IRANYITAS.md`, `### D…` szakasz |
| 2. | `KI12.3`, `KU12.3` | `adat/terv_taskok.tsv`, `adat/terv_lepesek.tsv` |
| 2. | `N123`, `N-F241a` | `NYITOTT_FELADATOK.md`, `nyitott/uj/` |
| 2. | `GK-12` | `F218_GENERATOR_UJ_A_BRIEF.md`, `naplok/F218_GENERATOR_TERKEP_SPEC_2026-11-13.md` |
| 2. | `F241-K12` (mindig előtaggal) | `naplok/F241_IRANYITAS.md`, `F241-K…` táblasor |
| 3. | `#123` | beolvadt PR, amely ezt a fájlt módosította |

1. **A próba:** fogalmazd meg magadnak egy mondatban, mit dönt el a függvény (mit szűr ki, mit enged át, mikor áll meg, mit választ). A hivatkozott szöveg ezt mondja ki. Azonos szakasz, fájl vagy tárgy nem elég.
2. **Több ága van a függvénynek:** elég, ha a szöveg a függvény **fő** szabályát kimondja (l. „Határesetek”).
3. **Az alacsonyabb rend is hivatkozás:** ha 1. rendű nincs, a 2. rendűt írd; ha az sincs, a PR-számot, **ha a commit üzenete vagy a PR leírása kimondja a szabályt**. Csak ezután jöhet a `NINCS`.
4. **Egy azonosító az alap.** Második csak akkor, ha a szabály egy másik részét mondja ki, amelyet az első nem. Munkamenet-szabály (ki mikor mit futtat) nem hivatkozás.
5. Nyitott tétel (`N…`) akkor jó, ha a függvény mai szabályát írja le, akkor is, ha javítást kér.
6. **Nem jó:** puszta `F241`-féle feladatszám, `B07`-féle bemenetjel, `S3`-féle lépésjel, puszta `K12`; érvénytelen (⛔) döntés: ott a felülíró azonosítója kell.

## Határesetek — ugyanezt a szabályt kapja az ellenőr is
| Eset | Mit írj | Példa |
|---|---|---|
| A szöveg a függvény fő szabályát kimondja, a részleteket (számformátum, segédtábla) nem | hivatkozás | a döntés: „legalább két vers és egy százalék kell”; a függvény ezzel szűr, és mellette rendez is |
| A szöveg csak egy mellékágat vagy a sok ellenőrzés egyikét mondja ki | `NINCS`, ha a fő szabályra sincs más | a függvény öt okból állhat meg, a döntés egyetlen oszlop értékeit sorolja fel |
| A szöveg ugyanarról a tárgyról szól, de mást dönt el | `NINCS`, ha nincs más | a döntés: honnan jön a cella szövege; a függvény: mi áll a cellában |
| A szöveg általános elv az egész lapra, és a függvény pontosan ezt hajtja végre | hivatkozás | az elv: „a forrásjelölés csak megjegyzésben állhat”; a függvény megjegyzésbe teszi |
| Az általános elvből a függvény szabálya csak következtetéssel jön ki | `NINCS`, ha nincs más | az elv: „a lap legyen olvasható”; a függvény húsz elemnél vág |
| Döntés vagy tétel nincs, de a commit üzenete vagy a PR leírása **kimondja a szabályt** | a PR száma: `# ok: #123` | az üzenet: „a javítás csak idézetet ír, jelölésbe nem nyúl”; a függvény ezt ellenőrzi |
| A PR csak annyit mond, hogy a függvény elkészült, átkerült vagy „a régi viselkedés átvéve” | `NINCS` | „a 3. szakasz az új generátorban” |
| A függvény segédfüggvény, saját szabály nélkül, és csak a hívójának van döntése | `NINCS` | szöveget bont darabokra a kapu számára |

Ha két sor is illik az esetre, a táblázatban **előbb** álló dönt.

## A kötelező keresés — `NINCS` csak mind a négy után
1. `python eszkozok/teszt_ok_hivatkozas.py --nyom <fájl>::<függvény>`: a gépi nyomok (commitok, azonosítók, a végleges számok, PR, névtalálatok). Ez jelöltlista, nem válasz: **minden jelölt szövegét olvasd el**, mielőtt elfogadod vagy elveted.
2. A commitok **teljes** üzenete: `git show -s <hash>`.
3. A függvény neve: `git grep -n "<név>" -- DONTESEK.md NYITOTT_FELADATOK.md naplok/F241_IRANYITAS.md`.
4. A szabály kulcsszavai magyarul, legalább két alakban (kötőjellel és anélkül is): `git grep -n -i "<szó>" -- DONTESEK.md naplok/F241_IRANYITAS.md NYITOTT_FELADATOK.md adat/terv_taskok.tsv adat/terv_lepesek.tsv F218_GENERATOR_UJ_A_BRIEF.md naplok/F218_GENERATOR_TERKEP_SPEC_2026-11-13.md`.

Ha a négy lépés után sincs a szabályt kimondó szöveg, a `NINCS` a helyes válasz. Ne tölts ki hiányt valószínű, de nem bizonyított azonosítóval.

## A mérce
- `--lista hianyzo` — a tennivalók; `--lista elso40`, `--lista masodik40` — a két minta.
- `--elso40`, `--masodik40` — a célteszt a mintára; kapcsoló nélkül a teljes munkára.
- `--valtozas` — csak azt írtad-e, amit szabad.
- `--gyanus` — a gépi nyom nélküli hivatkozásaid, és a `NINCS`-ek, amelyeknél van nyom. Mindegyiket nézd meg újra.
- `eszkozok/lapgen/TERKEP.md` — a generátor kész modultérképe. Ne térképezd újra.

(Mind a `python eszkozok/teszt_ok_hivatkozas.py` kapcsolója.) A zöld mérce az alakot és az azonosító létezését igazolja, azt nem, hogy a hivatkozás jó.

Tilos: lapot generálni, a teljes tesztsort futtatni, `git push`, `merge`, `rebase`, `stash`, ágat váltani, a `ku6-1-alap2` taget mozgatni.

## Amit a repóról tudnod kell
- Magyar szöveget tartalmazó kódot fájlból futtass (`CSAPDAK.md` „Shell”). A TSV-t `split('\t')`-vel olvasd, a `csv` modul hibásan olvassa (`CSAPDAK.md` „TSV-olvasás”).
- A `DONTESEK.md` nagy: `git grep`-pel keress, és a talált sort olvasd végig.
- Commit: UTF-8 fájlból, `git -c i18n.commitEncoding=UTF-8 commit -F <fájl>`, `F241-KU6.1: …` kezdettel, az utolsó sora `Co-Authored-By: MiniMax-M4 <noreply@minimax.io>`. Csak a saját ágadra (`claude/f241-minimax-dontes-hivatkozas-2`), push nélkül.

## A lépések egymásra épülnek
### 1. Az első 40 újranézése
A hivatkozásaid már a kódban állnak. Mind a 23 `NINCS`-re futtasd le a kötelező keresést, és mind a 17 hivatkozást mérd a fenti hat pontra és a „Határesetek” táblázatára. Javítsd, amit kell. A 11 hibás név szerint nincs megadva.
**Kész:** `--elso40` és `--valtozas` zöld, commitoltad.
### 2. A második 40 függvény
Függvényenként: a függvény és a modul fejszövege; a szabály egy mondatban; a kötelező keresés; a jelöltek szövege; beírás.
**Kész:** `--masodik40` és `--valtozas` zöld, a `--gyanus` tételeit újranézted, commitoltad.
### 3. Megállás
Írd ki: `MÁSODIK 40 KÉSZ`, és külön a két számot: hány hivatkozás, hány `NINCS`. **Állj meg**, a többi függvényhez még ne nyúlj. Egy másik modell ellenőrzi, a két 40-et külön; a folytatás új célként érkezik.
### 4. A maradék (csak a folytatás-cél után)
Ugyanígy, fájlonként haladva, legfeljebb 40 függvényenként egy commit, minden commit előtt zöld `--valtozas`.
**Kész:** `--minden` zöld.

## Megállás kérdéssel
- Szabálykérdésnél `RÉSZLEGES: <kérdés>`, és a többi függvényen dolgozz tovább.
- Ha a `--valtozas` olyan fájlt jelez, amelyet nem te módosítottál: állj meg.
- Addig dolgozz, amíg haladsz; a körök száma nincs korlátozva. Akkor állj meg, ha már minden hátralevő tétel kérdésre vár.

## Összesítő (a képernyőre)
Két szám: hány hivatkozás, hány `NINCS`; fajtánként hány; mi maradt nyitva és miért; „Amit nem tudtam eldönteni”; a mérce utolsó kimenete szó szerint.
