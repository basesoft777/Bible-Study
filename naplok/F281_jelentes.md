# F281 jelentés: kísérleti olvasófelület a Jónás 1-en

**A szerkesztő szava:** „világos hogy abból amink van a modellel szeretném megterveztetni a felületet” / „igen csakhogy én inkább kisérletezek magam sem tudom mivel adat blokkal gazdagodnak az oldal” / „és az adat terve lekeérdezései és a biblia appook mockupjai?” / „írd meg a kísérleti felület briefjét” — a mért eredmény: a kísérleti felület elkészült, 233 elem (136 adatblokk, 29 lekérdezés, 68 forma) kapcsolható rajta valós adattal, a választás exportálható és visszatölthető; hogy mely blokk gazdagítja az oldalt, azt a szerkesztő próbája dönti el, ez még hátravan.

**Mért lelet:** a 30 szavas mintaolvasásban csak 18 szó magyar jelentése jó; 6 félrevezető, 5 pontatlan, 1 nem eldönthető. A gépi kapu 0 bukással fut.

*Gazda: `claude-opus-5-6` (két session); a felületet `claude-sonnet-5-6` alágens építette. Az adat commitja: `d93d7d62f`; a BDB- és Thayer-táblák a kiadási szál javításai előtti állapotban vannak.*

## A kapu

Proveniencia: scope=Jón 1 | forras=`naplok/f268_kiserlet/adat.json`, `adat_nagy.json.gz`, `kiserlet.html`; elvárt érték: `konkordancia/Macula_heber_Jonas.tsv`, `adat/glosszak_heber_hu.tsv`, `konkordancia/Karoli_1908.tsv`; `eszkozok/olvaso_kiserlet/kapu.py` | ts=2026-12-24

- 16 vers, 409 héber elem, 254 írott szó; a 139 többelemű szóból 139 jelenik meg részeire bontva, az egész szóval fölötte.
- 5594 kitöltött blokk, 2061 „nincs adat”.
- 74 helyen angol töredék maradt a magyar szótári szövegben (BDB, Thayer); ezek jelölve vannak, a többi magyar mezőben jelöletlen angolt a kapu nem talált.
- A kapu tesztje (`eszkozok/teszt_olvaso_kiserlet.py`) 4 teszt, 20 ismerten rossz esettel; a push előtti listában és a CI-ben is benne van.

## Mintaolvasás

Proveniencia: scope=30 véletlen szó a Jónás 1 nem nyelvtani 91 szavából (mag: 281) | forras=BDB angol szövege, `szo.bdb_angol` | ts=2026-12-24; friss, a tervet nem ismerő alágens (`claude-opus-5-6`).

| Szó | Hely | Lelet |
|---|---|---|
| H0335, H0370 | Jón 1:8 | „hová”, a jelentése hol; itt honnan |
| H0776 | Jón 1:8 | „föld: talaj”, itt ország, haza |
| H1486 | Jón 1:7 | „kiosztott”, a jelentése sors, sorsvetés |
| H0591 | Jón 1:5 | „flotta”, itt egyetlen hajó (már ismert) |
| H6245 | Jón 1:6 | „csillogni”: a hasonló alakú másik szó jelentése; itt gondolni valakire |
| H2803, H5088, H2654, H0376, H5680 | 1:4, 1:16, 1:14, 1:7, 1:9 | pontatlan vagy hiányos |

Mind a 11 „ismert hiba” címkét kapott (`eszkozok/olvaso_kiserlet/mintaolvasas.tsv`). A fejezet többi 61 szavát senki nem olvasta végig.

## Böngészős nézés

1440 és 375 képpont szélességen, világos és sötét témában. Képek: `naplok/f268_kiserlet/kep_asztal.jpg`, `kep_telefon.jpg`.

- Mind a 68 forma egyenként ki-be kapcsolva: 67 látható változást vagy magyarázó üzenetet ad; az FM6 (motívum-javaslat) kikapcsolása nem látszik, mert a fejezetben nincs motívum.
- Mind a 163 blokk és lekérdezés bekapcsolva mind a hat megjelenítési formában: JavaScript-hiba 0, egy váltás legfeljebb 1,3 mp. Az export visszatöltése után az állapot azonos.
- Párkiemelés mindkét irányban, a többszavas „Egymásnak” ↔ אִישׁ אֶל רֵעֵהוּ megfelelésen (Jón 1:7) is.
- Az öt összevonás a validációs ív sablonjának kódjával összevetve; a két felület képe egymás mellett nem készült.
- Telefonon vízszintes görgetés nincs. A mért szövegkontraszt legalább 5:1; névtelen vezérlő 0. A `design:*` bírálati eszközök ebben a sessionben nem voltak elérhetők, a nézés azok nélkül ment.

A nézés közben javítva: az oldalsávok görgetéskor eltűntek; minden vers egyszerre nyílt ki (31 ezer képpontos oldal); a szókártyán a hosszú szótári hivatkozáslista állt elöl; telefonon a két fő gomb elgörgött; a kártyák billentyűzettel nem voltak elérhetők.

Csak „nincs adat” vagy indoksor: FM6, FM43–FM47 (nincs motívum a fejezetben), FM10b (nincs leírása), FM12, F13, F20 (szerver vagy fiók kellene).

## Talált hibák

- **Rövid jelentések (`adat/glosszak_heber_hu.tsv`):** H0335, H0370, H1486, H6245 a szó minden helyén hibás; a kapitányra vár, ez a brief adatot nem javít.
- **BDB magyar fordítása:** fordítatlan angol részletek, pl. H9003, H0559, H3201, H1961; a kapitányra vár.
- **A mai olvasó szópárosítása** (`_heber_csempek`): Jónásban 9 versben rossz pár; a mérését a kapitány indítja. A kivonatot nem érinti: az „Ebben a versben” kártya 314 esetből 314-ben a versbeli szó adatát adja, ezt a kapu is méri.
- A kapu mércéje csak a formát nézi; a fenti félrevezető jelentéseket nem veszi észre.
