ELTÉRÉS: 8 tétel

# Független ellenőrzés: 241 KI22.2

- Szerződés: `python eszkozok/terv_futtat.py brief 241 KI22.2`; terv: `naplok/F241_EGYADAT_TERV_2026-12-22.md` 13–82. és 710. sor.
- Tartomány: `origin/main...HEAD`, HEAD = `511bad978` (két commit; a második csak a jelentés számait javítja, az ellenőrzés közben érkezett). Szint: teljes.
- Modell: kért `opus`, tényleges `claude-opus-5-6`: egyezik.
- A munkafa a végén tiszta (`git status --short` üres).
- A saját próbáim: `C:\Users\bases\AppData\Local\Temp\claude\s\027771851277\scratchpad\p1.md … p6.md` (Python-kód `.md` néven, mert a `Write` nekem csak ezt engedi; futtatás: `python p2.md`). A lánc-módot a `negy_szam` beadható paramétereivel hívtam; a minőségőrt „rendben”-re állítottam, különben ma minden lánc 1-gyel lép ki. A végponttól végpontig próbához a c666ad894 kivonatának ideiglenes másolatát írtam át, ezt töröltem (a `p5.md` előtt a `p3.md` újra létrehozza).

## Eltérések, súly szerint

### 1. A négy számot nem veti össze; a félig javított lánc 0-val lép ki (KRITIKUS, hamis jó)
`naplo.py:354–355`, `383–388`. A terv 710. sora: „Kész egy adattask, ha négy szám egyezik”; a termék: „hiányzó vagy eltérő számnál bukik”. A kód csak azt nézi, hogy minden *naplózott* sor jó-e. Ha a napló csak az angolt javítja, a magyar és a cikk száma „-”, és ez nem bukás.

Végponttól végpontig, valódi adaton (`python p5.md`): H0349, az angolban `2Kin 6:13` → `Exod 6:13`, a magyar érintetlen:

    angol 1/1
    magyar - (a naplóban nincs ide tartozó hely)
    cikk (lap nélkül mérve) - (a naplóban nincs ide tartozó hely)
    olvasó 1/1
    KÓD 0
       magyar {'t': ['2Kir 6:13']}          <- rossz maradt
       olvaso {'hu': ['2Kir 6:13'], 'en': ['Exod 6:13']}   <- az olvasó magyarja rossz

Ugyanebben a futásban a cikk mérhetetlen volt (`h`: elavult pillanatkép, mert a másolatban a fejléc-lenyomatot nem frissítettem), és a kód így is 0. Fordítva is igaz (`p2.md` A6): csak magyar javítás, az olvasó angolja rossz → kód 0. Két angol és egy magyar javítás esetén sincs összevetés.

Javaslat: a „-” csak indokkal (terv 710.) legyen elfogadható; az angol javításnál a mérő nézze meg a magyar, a cikk és az olvasó ugyanazon helyét is.

### 2. A hivatkozás-elemző valódi helyeket nem lát, és ilyenkor `J`-t ad (KRITIKUS, hamis jó)
`elemzo.py:86–95`. A héber szóhoz, betűhöz vagy ponthoz tapadt `f:v`, a betűs vers utáni folytatás, a tartomány vége és az „és/and/&” utáni vers kimarad, jelzés („kétes”) nélkül.

    python eszkozok/azonossag/teszt_azonossag.py --hely BDB H0197 '2Krón 15:8' '2Krón 8:12'
      angol J · magyar J · cikk J · olvaso J        (kód 0)

A nyers adat (`adat/bdb_szakaszok.tsv`, H0197, 3. szakasz): `2Chr 29:7, ׳א יהוה 29:17; 8:12 (altar in front of); ׳א יהוה15:8 (id.)`. A `ma` tehát ott áll, a mérő mégis mind a négy rétegben azt mondja, hogy már nincs ott. (A párt én választottam; a 15:8 nem adathiba.)

Mennyiség a c666ad894-en (`python p1.md`):

| Vak alak | BDB angol | BDB magyar | Thayer angol | Thayer magyar |
|---|---|---|---|---|
| `f:v`, amelyet egyáltalán nem lát | 253 | 220 | 12 | 12 |
| folytatás betűs vers után (`53f, 56`, `39:3b, 13`); a szám felső becslés | 3 | 5 | 214 | 8 |
| tartomány (a vége nem hely) | 3503 | 3418 | 319 | 319 |

Függvényszinten (`p2.md` B2) `J`: `24:41; שֵׁם24:11`, `1Móz24:11`, `v.24:11`, `24:3b, 11`, `24:3 és 11`, `24:9-11`, `24:3, 11 Isten szava`, `1Móz 24,11`. Szövegnél (B3) `J`: `Verfiuchungot`, `verfiuchung`.

Mikor ad `J`-t és nem `H`-t: ha a `helyes` a szócikkben máshol már áll. Az ismert 595 rossz helyen ez nem fordult elő.

Javaslat: minden `\d+:\d+`, amelyet az elemző nem sorol be, legyen kétes; a tartomány és a betűs vers olvasása.

### 3. H0056: a mérő jónak veszi a rossz Károli-versre mutató cikket (SÚLYOS, hamis jó)
A terv 22. sora: „A mérő mindkét számot várja, különben jónak venne egy rossz versre mutató hivatkozást.” Az `elemzo.szamol` a két számot *vagy*-ként kezeli.

    python eszkozok/azonossag/teszt_azonossag.py --hely BDB H0056 '1Sám 3:26' 'Ézs 3:26 (Károli 3:27)'
      cikk J (`helyes` 1, elvárt 1)   … kapuk Ézs 3:26; föld Ézs 24:4 …

A cikk Károli-számozású, máshol kiírja a „(héber számozás: …)” jelölést, itt nem. A Károliban az Ézs 3:26 „Férfiaid fegyver által hullnak el”, a keresett vers a 3:27 „És sírnak és gyászolnak kapui” (`Karoli_1908.tsv` 17797–17798; `Karoli_versmegfeleltetes.tsv` 22555: 3:27 = MT 3:26; TAHOT Ézs 3:27: H0056). A cikk tehát ma is rossz versre mutat. Az 595 helyből 7-nél más a Károli-szám, ebből 2-nél ad a mérő `J`-t jelölés nélküli héber számra: H0056 és H6340 (Jóel 3:3, Károli 2:30).

A próbahely-lista 1. sora is `J`-t vár a cikkre, de a lista fejléce szerint ez „következtetett”, nem mért érték. **Döntés a kapitányé:** a lista 1. sora javítandó-e R-re. A mérő szerzője a listát nem írhatja.

### 4. A lánc-mód négy további hamis `J`-je (SÚLYOS; függvényszinten igazolva, valódi adaton nem kerestem rá esetet)
`python p2.md`, mind **kód 0**, cikk 1/1, olvasó 1/1:

| Eset | Mi rossz | Ok |
|---|---|---|
| A1 csere: `atya, 1Kir` → `apa, 1Móz` | a cikkben és az olvasóban `atya` maradt | `naplo.py:368, 376`: hivatkozást érintő cserénél a szöveget nem nézi |
| A2 rövid cella: `atya` → `apa` | a szakasz a cikkből és az olvasóból hiányzik | `naplo.py:371, 382`: a keret csak a cellában egyértelmű, de az egész szócikkben keresi |
| A3 `1Kir 50:1` → `1Móz 50:1` | a cikkben a régi maradt meg, a másik, jogos `1Kir 50:1` tűnt el | `naplo.py:224`: csak darabszám |
| A4 törlő csere (`1Kir 50:1` → üres) | a szakasz a cikkből teljesen hiányzik | nincs, ami az „áll-e még a hely” kérdést nézné |

### 5. A helyes javítás gyakran nem mehet át (SÚLYOS, hamis riasztás; láncot állít meg)
- **A BDB-fej angolja az olvasóban nem látszik, a mérő mégis várja.** H0423, angolban és magyarban is jól javítva: `olvaso e-0 BDB H0423: H az új hivatkozás 1Móz 24:41 nem áll` (`p5.md`). Az 595 ismert BDB-helyből 263-nál az olvasó angolja kevesebbszer mutatja a helyet, mint a nyers angol (`p4.md`); ezeknél a helyes angol javítás is `H` lehet. A KI23.5 455 helyét ez közvetlenül érinti.
- **A `forditasok` BDB-sora:** az olvasó a magyar BDB-szöveget innen is kiírja (`blokkok.py:1665`, `hu_nyers`; H0423 `sz2` sorában ott a 24:11). Ha a napló kihagyja, az olvasó joggal `R` (`olvaso m-0 … R a régi hivatkozás 1Móz 24:11 még áll`); ha felveszi, „naplóhiba” (`naplo.py:256`). BDB-lánc így nem zárható, pedig a KI23.5 írható fájljai közt a `forditasok.tsv` ott van. A README a bukást leírja, az okát tévesen („a BDB magyar rétege a `bdb_szakasz_hu.tsv`”), a jelentés korlátai közt pedig nincs.
- **Kettős számlálás:** az olvasó a magyar szöveget kétszer írja ki (kártya és csukott teljes szöveg). Ha a régi hivatkozás máshol jogosan áll (H3372-típus), a helyes javítás `R` (`p6.md`). A README szerint éppen ez az eset „csak lánc-módban mérhető”: ott sem.
- **Hozzáírás a cella végén:** `egy két három` → `egy két három négy` mindhárom rétegben `R` (`p2.md` A5; `naplo.py:178, 200`).
- **Károli-szám = régi szám:** `Zsolt 51:3 (héber számozás: 51:5)`, `ma` = 51:3, `helyes` = 51:5 → `R` (`p2.md` B4).

### 6. Kilépési kód: a `--hely` rossz helyre 0-t ad (KÖZEPES)
`teszt_azonossag.py:119, 129`: csak a `H` buktat, az `R` nem.

    python eszkozok/azonossag/teszt_azonossag.py --hely BDB H0423 '1Móz 24:11' '1Móz 24:41' --allapot munkafa
      angol R · magyar R · cikk J · olvaso R      KOD=0

A README nem írja le. Kapuként vagy szkriptből hívva a rossz hely sikernek látszik.

### 7. Csendben figyelmen kívül hagyott vagy téves bemenet (KÖZEPES)
- `--elobb` csak a `--negy-szam` mellett él. `--elobb eszkozok/nincs.py --probahelyek …` → kód 0; `--elobb eszkozok/nincs.py --hely …` → kód 0. Figyelmeztetés nincs. (`--negy-szam` mellett a hiányzó szkript jól buktat: `--elobb HIBA (2)`, kód 1.)
- Elírt `ma`: `--hely BDB H0423 '1Móz 24:12' '1Móz 24:41'` → mind a négy `J`, kód 0, miközben a valódi hiba (24:11) ott áll. A mérő tudja, hogy a `ma` az alapállapot nyers rétegében sem állt (`itelet.elvart_darab`), de nem szól.

### 8. A jelentés és a README pontatlan állításai (KÖZEPES)
- „Ha a megjelenítés átírja a csere környezetét, a lánc-mód H-t ad, nem hamis J-t.” Nem igaz: 4. pont, A2.
- A lánc-mód korlátai közt nem szerepel, hogy a négy számot nem veti össze (1.), hogy a BDB-fej angolja miatt a helyes javítás `H` (5.), és hogy a BDB `forditasok`-sor bukás.
- A „hivatkozás-elemző nem látja” korlátból csak a H6205 „H.” esete áll benne; a 2. pont vak alakjai nem.
- Az 595-ös és a két 500-as próba szkriptje nincs a repóban, a jelentés nem ad parancsot hozzájuk.

## Táblázat

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| Modell | OK | `.claude/agents/fuggetlen-ellenor.md` | kért `opus`, tényleges `claude-opus-5-6` |
| Ellenőrző parancs | OK | `teszt_azonossag.py:68` | `--probahelyek naplok/F241_EGYADAT_probahelyek.tsv` → 17 sor egyezik, „eltérés vagy H: 0”, kód 0, 21 s |
| Termék: hiányzó vagy eltérő számnál bukik | ELTÉRÉS | `naplo.py:354, 383` | 1. pont |
| Termék: az ismert hibát mind jelzi, a jó helyet nem | ELTÉRÉS | `elemzo.py:86–95` | a rögzített listán teljesül; saját helyen nem (2., 3.) |
| Termék: öt vak hely | NEM ELLENŐRIZHETŐ | – | a kapitány próbája |
| Termék: a minőségőr eredménye | OK | `teszt_azonossag.py:132` | hiánya buktat: „minőségőr: nincs bekötve”, kód 1; a KI22.14 felülete még nincs meg |
| `--elobb` | OK / ELTÉRÉS | `teszt_azonossag.py:143, 194–200` | `--negy-szam` mellett hiányzó szkriptnél bukik; más móddal elnyelődik (7.) |
| Hiányzó napló | OK | `naplo.py:316` | `--negy-szam nincsilyen` → „hiányzó napló”, kód 1 |
| Üres vagy hibás napló | OK | `naplo.py:53–79` | `teszt_azonossag_egyseg.py`: 29 teszt zöld (üres napló, hibás kulcs, tábla, fajta, `regi`) |
| Valódi megjelenítő függvények | OK | `meres.py:198–297` | cikk: `kartya_fa`/`thayer_fa`, `forrasjavitas`, `karoli_szamozas`, `takaritas`, a `kartya_lap.py:934–945` sorrendjében; a `rovidites` és a `szakszavak` kimarad (csak feloldás-jelölést tesznek a szövegre, igehelyet nem). Olvasó: `blokkok._f_/_r_` függvények |
| Jelentés: 595 / 594, H3372 | OK | `KI22_2_jelentes.md` | `p4.md`: 595 sor, 594 `RRJR`, 1 `RRRR` (H3372) |
| Jelentés: 13 586, 2046, 11 540, 1916, 130 | OK | u.o. | `teszt_azonossag.py` → ugyanezek, 48 s, kód 1 |
| Jelentés: két 500-as minta (496, 493) | NEM ELLENŐRIZHETŐ | u.o. | szkript nincs. Saját, 200-as minta (mag: 99): 196 `JJJJ`, 2 csak a cikkben `H`, 2 `HHHH`: hasonló arány |
| Jelentés: H1097 | OK | u.o. | `bdb_szakaszok.tsv`: „(in Num 14:16 מִבִּלְתִּי)”; javítósor: `szotar_hu_javitas.tsv` 1142 |
| Jelentés: kivonat kb. 440 MB | OK | u.o. | `du -sh` → 442M |
| Jelentés és README: korlátok | ELTÉRÉS | u.o., `README.md` | 8. pont |
| A1, A2 | OK | u.o. | a feltevések jelölve („valószínűleg”, „nem néztem végig”); a KI22.14 és a KI23.1 valóban nyitott a fában |
| A3–A6 | nem érintett | – | a diffben nincs tartalmi réteg |
| code-review (medium) | lefutott | – | 9 lelet; saját futással igazolva: hozzáírás a cella végén, rövid cella, hivatkozás és szó együtt, tapadt hivatkozás, `--hely` kód, kettős számlálás, Károli-szám. Nem futtattam: folytatás a „(héber számozás …)” után, `Amos.2:7` |
| CI | NEM ELLENŐRIZHETŐ | – | az ágon nincs PR és nincs CI-futás; a teljes kaput a megbízás szerint nem futtattam |
| 1. Kiszűrt vagy törölt sorok | OK | – | 0; csak új fájlok (9 fájl, 1816 sor) |
| 2. Kulcstartomány | nem érintett | – | táblát nem ír |
| 3. Nulla-diff hatóköre | nem érintett | – | nincs ilyen állítás |
| 4. Adattáblák sorszáma | OK | – | `git diff --numstat origin/main...HEAD -- '*.tsv'` üres; Δ = 0 |
| 5. Tilos: hatókör, írható fájlok | OK | – | minden változás az `eszkozok/azonossag/` és a `naplok/AZONOSSAG_meres/` alatt; a próbahely-lista érintetlen |

Sorrend: 1., 2., 3., 4. (hamis jó), 5. (a jó lánc sem zárható), 6., 7., 8.
