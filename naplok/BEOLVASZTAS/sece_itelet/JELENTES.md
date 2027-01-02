# 241 KI23.11: a SECE be nem vitt ítéletei, jelentés (2026-12-23)

**Mért lelet:** 42 jelöltből 40 csere került az adatba (a KI22.3 40 sorából 38, és a két kihagyott jelölt, G0402, G2192), 2 sor és egy kétszer álló elem második példánya név szerint nyitott. A G4088 cseréjét a tanúkapu átengedte volna, pedig a régi alak Ruth 1:20 miatt nem zárható ki.

Modell: a gazda, a beírás előtti ellenőr és a vak minta ítélője `claude-opus-5-6`; a szkript és a két vak olvasó `claude-sonnet-5-6` (alágens).

## Darabszámok

| Mérés | Előtte | Utána |
|---|---|---|
| Élő betűcsere-javítás a két SECE-naplóban | 100 | 140 |
| Bontott שׁ/שׂ kódpontú listaelem a SECE_G-ben | 12 | 12 (nem került be, l. lent) |
| `SECE-HEBER-BETUCSERE` hiba / nyitott | 1 / 39 | 0 / 9 |
| `sece_homonim` | 3 | 2 (G0639–H6565 régi; G4531–H7363 új) |
| `adat/sece_betucsere_itelet.tsv` sorai | 233 | 193 (40 lezárva; a G3568 és a G4088 indoka bővült) |
| `adat/sece_homonim_itelet.tsv` sorai | 63 | 65 |

A 40 lezárt sor (39 lecserélt alak és a G2928 árva sora) változatlan tartalommal a `lezart_iteletek.tsv`-ben áll. Az `adat/hibaokok.tsv`-t ez a task nem írta: a számlálósort a KI23.3 frissíti.

**Négy szám:** angol 40/40, cikk 40/40 (lap nélkül mérve), olvasó 40/40; magyar réteg a SECE-ben nincs. **Minőségőr:** M1–M5 rendben. **Utómérés** a két SECE-naplón: a tanúkapun bukott 0. **`ellenoriz.py`:** 0 sértés.

## Hogyan dőlt el egy sor

1. A 40 sor két kezét a KI22.3 adta (`naplok/JELOLT_ITELET/`). A G0402, a G2192 és a két homonimpár két új, vak olvasót kapott, a korábbi ítéletek nélkül; mind a négyben egyeztek.
2. A régi alak próbája minden sorra lefutott. 13 sornál a régi alak a görög szó versében is áll; ezeknél megnevezett kézi ítélet kell (`kezi_itelet.txt`): 12-t az Opus-ellenőr írt, a G0101 (Ámós 2:2) a gazdáé, a vak ítélő a sort jónak találta.
3. Az Opus-ellenőr a beírás előtt mind a 41 sort és a két homonimpárt megnézte: 40 sor mehet, 1 nyitott, a homonimoknál a jelölt alsort mindkétszer kizárta. A három kéz válasza: `kezek.md`. A vakság nála a G0402-nél és a G2192-nél nem volt teljes: az új alakot és a két olvasó egyezését látta.
4. Vak minta (külön Opus-ítélő, `naplok/MINOSEG_meres/vak_sece_itelet.tsv`): a 82 sor állása: 82 jó, 0 hiba. Az első körben a két homonimsor `hiba` volt, mert a jelentés nem nevezte meg az ellenőri forrást; a `kezek.md` pótlása után lett jó.

## Homonimok

- **G0246–H0758:** a jelölt H0758G személynév, kizárva; a fő alsor H0758I („Syria”) illik (2Kir 8:28, egyetlen token). `nem_hiba`.
- **G2549–H7451:** a jelölt H7451B (רַע) kizárva; a listaelem רָעָה, 73 tokenből 69. A C és az azonos lemmájú I között a token nem dönt. `nem_hiba`.

## Név szerint nyitott

| Sor | Ok |
|---|---|
| G0700 עָנָה → אָנָה | nincs két tanú: a Péld 12:21 Macula-tokenjének nincs Károli-helye |
| G4088 מָרָא → מָרָה | az új alak igazolt, a régi nem zárható ki: Ruth 1:20 מָרָא ~ Πικράν |
| G3568 עָטָה, második elem | két azonos elem külön bizonyítandó; az első עַתָּה lett |
| G4531–H7363 | a csere után látszó új homonimjelölt; a vak ítélő szerint a H7363A („elgyengülni”, Jer 23:9) illik, második kéz nincs |
| 12 elem שׁ/שׂ kódolása (G0161, G0163, G0447, G0994, G1282, G2062, G2380, G2896, G2933, G2983, G3727, G4907) | a cserelista kész (`csere_keszit.py --sin`, `sin_kezi.txt`), a beolvasztó átengedi, de a négy szám nem tudja mérni: a két alak NFC után azonos, ezért a `keret_itelet` (`eszkozok/azonossag/naplo.py`) `H`-t ad (angol 40/52). Előbb a mérő bővítése kell |
| G2309, G3474 második eleme; G4133; G1658 | új tanú nincs, a KI23.2 ítélete marad |
| G1386, G1404 és a KI22.3 többi nem vihető sora | a KI22.3 szerint nem igazolt (`naplok/JELOLT_ITELET/README.md`) |

Gyengébb alapú, de beírt sorok: G0654, G1330 (אֹור), G1614 (הָיָה), G2513, G3708: egy-két tokenen álló, szabad fordítás vagy tartalék tanúút.

## A KI23.2 száz élő cseréje a javított kereséssel (írás nélkül)

A keresés most a Strong nélküli LXX-szót is látja. Új találat 3 sornál, elolvasva egyik sem valós megfelelés:

| Sor | Hely | A görög szó párja |
|---|---|---|
| sece-00048, sece-00049 (G4189, G4190 רָאָה) | 1Móz 37:18 | ἐπονηρεύοντο = יתנכלו; a ראה görögje προεῖδον |
| sece-00126 (G0877 שָׂכַל) | Jer 10:21 | ἠφρονεύσαντο = נבערו; a שׂכל görögje ἐνόησεν |

29 sornál van Strong-számos közös vers; ezeket ez a task nem olvasta újra, a KI23.2 vak ítélője vizsgálta őket. Két régi alak ezzel a pontozással sehol nem áll (sece-00013 G0873 גָּבָהּ, sece-00021 G1392 עֲדַר).

**A hiány a közös beolvasztóban is megvan** (`eszkozok/beolvaszto/beolvaszt.py`, a régi alak próbájának 1. köre), nem csak a szkriptben volt. Bukó minta: `bukominta_g4088.txt` (G4088 מָרָא → מָרָה, `hibas::2Móz 15:23::gepi`); a próba kimenete ma „csere: 1 … elutasított: 0”, a várt `regi_proba_nem_eldontheto`. A javítás nem ennek a tasknak a dolga.

## Korlátok

- A rokon görög szó keresése közös tőre megy, ezért csak jelez, nem dönt.
- A `csere_keszit.py` a beírás előtti állapotra (`de3656c26`) fut; a mai adaton a `--kezi` sorokra megáll, mert a régi alakok már nincsenek ott.
- Lapgenerálás nem futott; a laphatás a gyűjtő-PR teljes kapujában mérhető.
- Hatókörön kívül látott, nem ítélt gyanús elem: G0654 נָתַשׁ, G4088 מַרְאָה, G4531 מוּת. A `folt_szamlalo.py --lista` a `BDB-HIVATKOZAS-STRONG-NINCS` oknál leáll (hiányzó docstring).

scope=SECE_G 40 csere (sece_itelet-00001–00040) + 2 homonimpár | forras=csere_keszit.py, beolvaszt.py utomeres, folt_szamlalo.py, hibaok_szamlalo.py | ts=2026-12-23
