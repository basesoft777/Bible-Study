# A #1224-re adott külső (Codex) bírálat — a pontcim-gazda válasza (2026-12-14, commit 7011da312)

Mért a javítás után: a pontcim hibaszáma 216 → 95 (94 üres hiba-sor és 1 fordított: H6566/6, a régi lapon is így állt). A lap teljes BDB-tábláján (16 223 sor) a régi laphoz képest 0 romlás. A mérő most a táblán belüli változást (157 sor) és az alapból kieső kulcsot (0) is mutatja; a táblán belül és kívül minden változott sort átnéztem a main értékével.

| # | Ítélet | Indok / javítás |
|---|---|---|
| 1 | igazolt (mérési rés), javítva | A mérő a táblán belüli sornál nem vetett össze az alappal. Új `BELUL_VALTOZOTT` kategória: 157 sor, ebből 26 régi nem üres glossza változott, ezeket átnéztem. Egyetlen romlást találtam (H7819/8: „(alany állat)” farok), javítva. |
| 2 | igazolt (a kódon), javítva | A gondolatjel-ágban a „nép, amelynek nyelve dadogó” egész marad. A mai adaton nem okozott romlást. |
| 3 | igazolt, javítva | A névutó („felett”, „mellett”, „előtt” stb.) nem igekötős múlt idő. Adaton nem fordult elő. |
| 4 | igazolt, javítva | A névelős gondolatjeles jelölt glossza lehet. Kizárva marad a vonzat, a rövidítés, a „talán” és a ragozott ige; a H2077/3 hiba-sor így megoldódott. |
| 5 | igazolt, javítva | A példatag tárgyragja egyértelmű alakra szűkült (-ot/-öt/-át/-ét/-őt/-kat/-ket); a „kutat” marad. |
| 6 | igazolt, javítva | A távolodó igekötős ige vonzata marad („letérni az útról”). A vesszővel elválasztott „-ról” tag továbbra is használati farok. |
| 7 | igazolt, javítva | A zárójel-csonk minden előfordulást néz. |
| 8 | részben elvetve | A számláló definíció szerint az üres pontcímet méri (B17); a tartalmi helyességet a mérő `HIBA_ELTER`/`HIBA_RESZ` kategóriája és az Opus-átnézés méri. HIBA_ELTER 8: négy sor a zárójeles betoldás nélküli helyes glossza, a H6965/81–82 és a H8210/12 régi eltérés, a H1869/6 aranya angol (EN). A hibaokok-leírás nem változott, mert a K54-bekötésé. |
| 9 | igazolt (kódon), javítva; adaton 0 | A kulcskészlet most az alap és a mai kulcsok uniója (`KIESETT_ALAPBOL`, `UJ_KULCS`): 0/0. A kézi címkés sor kizárása helyes, mert ott a címke áll, és a PR nem érinti. |
| 10 | igazolt (kódon), javítva; adaton 0 | Az üres arany `HIBA_ARANY_NELKUL` lesz, nem részleges egyezés: 0 sor. |
| 11 | igazolt, javítva | A számláló szóhatárral keres, és csak a páratlan vagy fordított sorrendű zárójel számít hibának. A `gondolatjel_nem_jelentes` értéke 0. |
| 12 | igazolt, javítva viselkedésmegőrzően | A felbontott „יִ” (U+05D9 U+05B4) miatt a tartomány ténylegesen U+05B4–U+FB4F, 20 helyen, többnyire a PR előtti kódban. A szűk U+FB1D-s javítást mértem: 61 lapi glossza romlott, mert a görög bővített betű, a sigla (ᵐ5), a √ és az arab szöveg ütköző nélkül befutott a glosszába. Ezért explicit `֐-ﭏ` lett, megjegyzéssel, változatlan viselkedéssel. A valódi szűkítés (külön HÉBER és NEM-LATIN-ÜTKÖZŐ osztály) külön mért kör. Ugyanez a hiba a `lexikon_general.py`-ban (6), az olvasószerver `bdb_szokartya.py`-jában (1) és az `olvasoi_kapu.py`-ban (1) is megvan, ezek más sáv. |
| 13 | igazolt, javítva | Az alaklista-kivágás nem dolgozza fel újra a zárójeles csoportot (`atugor`). |
| 14 | igazolt, javítva | A `t0 in ('l', 'l.')` feltétellel az „l. fent/lent” ág elérhető. |
| 15 | elvetve | Mind a négy (bdb_id, utvonal) kivételkulcs pontosan egy Strong-sorra illik a `bdb_szakasz_hu.tsv`-ben (H4191/17, H4529/3, H6626/3, H7502/5). |

Tesztek: `teszt_alaklista_glossza` 37 OK (új `test_kulso_biralat`), `teszt_hibaok_szamlalo` 36 OK, `teszt_kartya_k47` 9 OK; a folt-kapu RENDBEN. A teljes kapu a 7011da312-en fut.
