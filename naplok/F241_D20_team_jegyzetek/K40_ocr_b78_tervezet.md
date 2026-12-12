# F241-K40 — THAYER-FORRAS-OCR: B78 javítósorok tervezete (NEM alkalmazva)

*Proveniencia: scope=THAYER-FORRAS-OCR, a számláló `folt_szamlalo.py` mai (d6bfcabb3 utáni, maqafos egységeket párosító) állapota, 283 találat | forras=adat/forditasok.tsv × adat/szotar_hu_javitas.tsv × konkordancia/Macula_heber_*.tsv, B_thayer_ocr_szora.md | ts=2026-12-12. A repóban semmi nem módosult.*

**Fájl:** `K40_ocr_b78_tervezet.tsv` — 148 sor, 9 oszlop (a fejléc a 2. sor), az `adat/szotar_hu_javitas.tsv` végére fűzendő, ebben a sorrendben. A sorrend számít: egy (szótár, strong, kulcs) alatt a sorok jobbról balra haladnak, így a B78 „pontosan egyszer” kapuja minden sornál teljesül, és egyetlen hibás alak sem szorult környezetes bővítésre (G5438 sz5, G1067 sz2 is így egyedi).

## Mérés (szimuláció egy másolaton: a `b78` kiegészítve, a valódi `thayer_hu` és `ok_thayer_forras_ocr` futtatva)
- Tervezett sor: **148** = **135 sorrend-futam** + **13 betű-OCR**; 130 Thayer-szakasz módosul; mind a 148 csere lefut (a szimulált szöveg egyezik a `thayer_hu` kimenetével).
- Számláló: **283 → 133** (139 fordított pár + 144 ismeretlen → 2 fordított + 131 ismeretlen). **Új találat: 0** (az eredeti 283 sor részhalmaza marad).
- A 131 maradék „ismeretlen” a B_thayer_ocr_szora.md szerinti álpozitív (maqaf-, arámi/targumi, plene/defektív, név) és a 7 nem eldönthető (M2); ezekhez nincs javítósor.

## Megjegyzések a sorokhoz
- Futam = a magyar szövegben szóközzel szomszédos héber egységek teljes sora, **egészében megfordítva**; az egység belseje (maqaffal összekötött szavak, niqqud) változatlan. 127 futamnál a megfordított sor minden szomszédos párját a Maculában igazolja; 8 részleges (a hiányzó párt idióma fedi): G0190 sz4, G1067 sz2 (`בְּנֵי־הִנֹּם גֵּי`), G1303 sz6, G2212 sz4, G3152 sz2, G3788 sz2, G4369 sz4, G4750 sz3. A 8 korábban elveszett maqafos futam (G1909 sz8, G1473 sz8, G2212 sz4, G1538 sz4, G0305 sz4, G4750 sz3, G4383 sz4, G4369 sz4) benne van.
- **G4750 sz3** (`אֶל־פֶּה פֶּה דִּבֶּר`): nem a teljes futam, hanem csak az első két egység cserélődik (`פֶּה אֶל־פֶּה דִּבֶּר`, 4Móz 12:8; az ige a végén áll). A teljes megfordítás új találatot adna, és hibás is volna.
- **Betű-OCR (13):** csak a hibás betű változik, a szó pontozása marad (nem pótoltam dagest), kivéve a **G4435 sz2**-t: `אֶנְרוף` → `אֶגְרֹף`, mert a Macula (2Móz 21:18, Ézs 58:4) defektív alakot ír, a plene `אגרוף` új „ismeretlen” találat volna. Három betű-sor egyúttal a szópár sorrendjét is megfordítja (a számláló e párokat nem látta, mert a hibás alak ismeretlen): G5043 sz4 (`בְּנֵי הַנְּבִיאִים`), G0133 sz2 (`זֶבַח הַתּודָה`), G3326 sz11 (`נִלְחַם עִם פ`). A Macula-alak előfordulási száma és első helye az `indok` mezőben áll (pl. התודה: LEV 7:12).
- A `dontes_ref` minden sorban `F241-K40 (függő)`; a javított szöveg a lapon megjelenő új szöveg, ezért jóváhagyás kell.

## Nem tervezett (2 számlálótalálat, 2 hely)
1. **G1909 sz41** `פ עַל בְּרִית כָּרַת` (Zsolt-idézet, „szövetséget kötni valakivel”): a teljes megfordítás (`כָּרַת בְּרִית עַל פ`) új találatot ad (`ברית על`: a Macula `על ברית` sorrendet ismeri). Csak a `בְּרִית כָּרַת` → `כָּרַת בְּרִית` pár bizonyított; a `פ עַל` helye nem egyértelmű, ezért szerkesztői/integrátori döntés kell.
2. **G2476 sz6** `נִצַּב עָמַד קוּם` (a Septuaginta ... helyett): felsorolás, az eredeti sorrend (és a hiányzó vesszők) a forrásból nem rekonstruálható; a Maculából csak egy pár igazolt.

## Nem a tervezet köre, de jelzem
- A számláló nem lát olyan fordított futamot, ahol a hibás alak ismeretlen (G5043, G0133, G3326 voltak ilyenek; ezeket a betűsorok tartalmazzák), sem olyat, amelynek a Macula-párja nincs: a „legalább” becslés marad.
- Szkriptek: `C:\Users\bases\AppData\Local\Temp\claude\s\513276596537\scratchpad\k40.py`, `k40_gen.py` (a TSV-t ez állítja elő).
