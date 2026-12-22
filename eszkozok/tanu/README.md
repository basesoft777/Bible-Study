# tanu — kéttanús BDB-lista és tanúarchívum (F241 KI22.9, D56)

`python eszkozok/tanu/tanu.py {igehely|szorend|hash|hash-tavoli|hash-osszevet}` a repó gyökeréből.
Ellenőrző: `python eszkozok/tanu/teszt_tanu.py`. Az eszköz adatot nem ír, az archívumból csak olvas.

## Tanúk

| Tanú | Fajta | Mire |
|---|---|---|
| `SEFARIA_BDB` | gépi szöveg, repón kívül (`D:\pardes_tanu\bdb\api`) | csak jelez |
| `TAHOT` | szerkesztett | igehely: a szócikk szava a hivatkozott versben (MT → Károli: `bdb_vers_jelentes`) |
| `MACULA_HEBER` | szerkesztett | szórend: a szavak egymás után, szóhatárral |

`beirhato=igen` csak ha mindkét tanú `igazol`, és egyik sem `cafol`. A tanúmező alakja a `KI23.1` beolvasztóé
(`NEV::hely::itelet::idezet`, ` ;; `). Az idézet a tanú betű szerinti részlete.

## Szabályok

**Igehely** (`naplok/TANU_meres/igehely.tsv`; bemenet: a 652-es angol lista az alap commitról és `kiegeszito_igehely.tsv`):
a Sefaria az új helyet idézi és a régit nem; a TAHOT-ban a szó az új versben áll, a régiben nem. Osztályok:
`ket_tanu`, `ellentmondo` (az egyik tanú a régit, a másik az újat igazolja), `gyanus_magyar` (a Sefaria a régit idézi, és
az új versben a szó sem áll), `vegyes`.

**Szórend** (`szorend.tsv`; bemenet: az `adat/bdb_forras_jelolt.tsv` `heber_sorrend` / `jelolt_marad` sorai az alap
commitról): a Sefaria szócikkében egyetlen, a maitól eltérő rend áll; a Macula szóhatáros próbáján a javasolt rend
megvan, a mai nincs meg (a mai rend a toldalék leválasztásával sem). Egyetlen teljes szó és rövidítés nem elég.
A `biblia_idezett=igen` sorban az igazoló verset a szócikk maga is idézi: erősebb bizonyíték.

## Alap és korlátok

- Alap: `cd1ebe1f3` (a `claude/f241-bdb-egyreteg` ága, még nincs a main-en). A sorok a `KI23.9` utáni adatra
  vonatkoznak; írás előtt a `regi` alak egyezését a fogyasztónak ellenőriznie kell. Újrafuttatáshoz a commit kell.
- A Sefaria-idézet csak a megnevezett fájlban kereshető vissza; archívum nélkül a teszt ezt a részt kiírva kihagyja.
- A Macula és a TAHOT ugyanarra a héber alapszövegre épül (Westminster): a héber szórendre egy tanúnak számít.
- A nem mért osztályok (`irasjel`, `nem_merheto`, `nincs_benne`, `nincs_szocikk`, `kettos`) nem javaslatok.
