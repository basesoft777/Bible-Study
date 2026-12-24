# Kódolási feladat: olvasas.py (F241 KI23.5, a teljes egyenkénti olvasás kérdőíve)
Munkafa: `/home/biblialex/wt-f241-ki23-5-szal` (csak itt dolgozz; `cd` minden parancsban). Mappa: `naplok/BEOLVASZTAS/bdb_igehely/`.
Futtatás előtt: `export PARDES_TANU_BDB=$HOME/tanu_archivum/pardes_tanu/bdb/api KI235_SCRATCH=$HOME/.pardes/ki23_5 KI235_TS=2026-12-24`.
Új fájl: `naplok/BEOLVASZTAS/bdb_igehely/olvasas.py`. Más fájlt NE módosíts, adattáblát (`adat/`, `konkordancia/`) ne írj, ne commitolj. Magyar docstring és megjegyzés, a mappa stílusában (a stdout-wrappert a `kozos` import adja, de tedd ki a fájlban is a docstring és az importblokk után). TSV: csak `split('\t')`, a `csv` modul tilos. Olvasd el előbb: `kozos.py`, `szorend.py`, `vak_minta.py`; a függvényeiket használd (`kornyezet`, `rendben`, `vers`, `LEMMA`, `mai_alak`, `vizsgal`, `akadaly`, `atrendez`, `atomok`, `ir`), ne másold.

## `python olvasas.py huz`
Tételek a mai `szorend_osszes.tsv`-ből (újrafuttatni nem kell):
- `SZSH`: a `csoport`=SZSH sorok (264 várt).
- `SZ160`: `ki229`=kiesett_160, `dontes`=`két tanú`, nem üres `uj` (54 várt).
- `SZ7`: a `szorend_meres_eltero.tsv` sorai a H1144, H3563, H4634, H5923, H6285, H6607, H6666 szócikkben, ahol a mai szövegben az alak ma is áll ÉS az idézett vers nem a mait igazolja. Az `uj` a Sefaria rendje: `vizsgal(strong, sorszam, F, ' '.join(reversed(F.split())), k)` → `r['uj']`, `r['jelek']`, majd `atrendez`. Írd ki, a hétből melyik esett ki és miért.
- `KONTROLL-SZ`: 30 ismert jó sor, ahogy a `vak_minta.huz` kontrollja, de legalább 3 szavas (a másik alak: a szavak egy véletlen, a maitól eltérő sorrendje, rögzített maggal), és ne szerepeljen a `vak/kulcs.tsv`-ben, `vak/kulcs2.tsv`-ben.
Mag: 20261224. Keverés után négy kérdőív (`$KI235_SCRATCH/vak/kor3_olvasas1.md` … `4.md`), azonosító `O1001`… (kérdőívszám + sorszám). Tétel alakja, mint a `vak_minta.tetel`-é: szócikk, hely (környezet: 200 karakter előtte, 160 utána), 1) és 2) alak véletlen sorrendben, azonos írásmóddal, idézett vers(ek) teljes szövege, a szócikkbeli következő hivatkozás megnevezésével. Az olvasó ne lássa, melyik a mai, sem a csoportot, sem a tanút.
Kulcs: `vak/kulcs3.tsv` ugyanazokkal az oszlopokkal, mint a `kulcs2.tsv`, plusz a végén `hanyadik`.
Ha egy meglévő `vak/kulcs3.tsv` áll, a `huz` hibával álljon meg (ne írja felül).

## `python olvasas.py ertekel`
A `$KI235_SCRATCH/vak/valasz_o1.tsv`…`valasz_o4.tsv` (oszlopok: `azon, valasz, biztos, masik_is_jo, indok`; `valasz` ∈ 1, 2, egyik_sem, nem_dont) bemásolása a `vak/` alá, és `vak/itelet_olvasas.tsv` írása: `csoport, strong, sorszam, regi, uj, itelet, indok, azon`; csoport SZSH / SZ160 / SZ7; `itelet`=`igazolt` csak akkor, ha a válasz az új alak, `biztos`=igen és `masik_is_jo`=nem; különben `nyitva`, az indok végén az olvasó mondatával. A kontrollsorok eredménye csak kiírva és a `vak/eredmeny3.tsv`-be (csoport, minta, jó, ellene, egyik sem, nem dönt, a másik is elfogadható, bizonytalan). Hiányzó vagy ismeretlen azonosító: hiba, megállás.

Próbáld ki: `huz` fusson le, a darabszámokat írd ki; az `ertekel`-t mesterséges válaszokkal egy ideiglenes mappában próbáld, utána a próbafájlokat töröld a `vak/`-ból. Jelentés (magyarul, röviden): darabszámok csoportonként, a kimaradt sorok oka, a négy kérdőív útja és tételszáma.
