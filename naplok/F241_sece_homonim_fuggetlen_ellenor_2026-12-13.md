# F241-D20 · sece_homonim — független ellenőr (Opus), 2026-12-13

**Ellenőr:** `fuggetlen-ellenor` alágens, modell `claude-opus-5-5` (DT1174: a B81-be csak független ellenőrzésen átment sor kerül). Tartomány: a 82 párítélet (`naplok/F241_sece_homonim_parok_itelet_2026-12-13.tsv`), a 36 B81-sor élő Macula-/TBESH-/SECE-lekéréssel, 34 ítéletsor a 46-ból.

**Eredmény:** ELTÉRÉS 5 tétel; 32/36 B81-sor igazolt; 34 ellenőrzött ítéletsor igazolt.

| # | Tétel | Ellenőr | Javítókör (a gazda) |
|---|---|---|---|
| 1 | G2347\|H6862 → H6862B | hamis a saját szabály szerint (distress 5, anxiety 1, narrow 1, foe 3; egyik alsor sem éri el a 75%-ot) | B81-ből ki, `nem_eldontheto` |
| 2 | G1411\|H6635 → H6635A | vitatott (58/88 = 66% army; 22 „Seregek URa” formula) | B81-ből ki, `nem_eldontheto` (a 75%-os szabály szerint) |
| 3 | G0019\|H2896 → H2896C | az alsor igazolt, az indok hamis („főnév”: a Macula melléknévnek címkézi) | indok javítva: a lemma dönt |
| 4 | G2460\|H6571 nem_hiba | igazolt, az indok pontatlan („minden token”) | indok javítva: 17/19 |
| 5 | hatókör: a számláló szűkítése nem volt az ellenőrzés tárgya | jelzés | a szűkítés az orkesztrátor döntése (K54); a kiesett 33 jelölt mind ítélt álpozitív, valódi B81-pár nem esik ki (`naplok/F241_sece_homonim_szukites_2026-12-13.tsv`); 5 egységteszt |

**Következetlenség-jelzés (nem tétel):** G0601 nem_eldontheto, G0153/G0268 → H2790A. A szabály szerint következetes: a G0601-nél a két alsor lemmája azonos (פָּרַע), ezért a glossza és a SECE együtt dönt, és ellentmondanak; a G0153/G0268-nál a lemma (חָרַשׁ vs. חָרֵשׁ) választja el a lexémát, a SECE csak azonos lexémánál dönt.

Újraellenőrzés nem futott (takarékos szabály: egy független ellenőrzés és egy javítókör); a javítókör a két B81-sort a szigorúbb irányba (nyitott) vitte.
