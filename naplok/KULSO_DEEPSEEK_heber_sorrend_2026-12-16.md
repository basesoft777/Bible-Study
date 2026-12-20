KÜLSŐ VÉLEMÉNY (DeepSeek, javítás-előkészítés) | modell=deepseek-v4-pro | alagens=deepseek-flash | commit=2ce83781cb75d87420e1b38ba2afd8fa15aa4765 | ts=2026-12-16T20:06:08+01:00

# F241 HEBER-SORREND-MAGYAR-ATRENDEZ — összesítő (javítás-előkészítés)

## 1. Kiinduló mérés

**49 hiba + 15 beágyazott** — egyezik a várttal, a MEGÁLLÁS nem lépett be.
Kimenet: `naplok/KULSO_DEEPSEEK_heber_sorrend_1_alap_2026-12-16.tsv` (64 adatsor, 6 oszlop: csoport / strong / javitosor / forras_futam / javitott_futam / hu_reszlet).

## 2. Osztályozás (49 sor)

| osztály | darab |
|---|---|
| C1 (vezérlő karakter a futamban) | 4 |
| lánc (egymásba érő párok) | 1 |
| átrendezve | 43 |
| szétírva | 0 |
| más | 1 |

Kimenet: `naplok/KULSO_DEEPSEEK_heber_sorrend_2_osztaly_2026-12-16.tsv` (8 oszlop).

**Fő lelet:** a 43 „átrendezve” sorból **41 hamis jelzés** — a magyar szöveg a héber futamot zárójeles prefix-annotációval idézi (`(הָ)אֵשׁ עַמּוּד`), és a tábla ugyanahhoz a Stronghoz egy hosszabb párt is tartalmaz (`(הָ)אֵשׁ עַמּוּד` → `עַמּוּד (הָ)אֵשׁ`), amit a `_sorrend_csere` már ma alkalmaz; a megjelenítésben a sorrend **már helyreáll**. A számláló csak azért lát hibát, mert a rövid pár pontos `javitott_alak`-ja (`עַמּוּד אֵשׁ`) a hosszabb pár kimenete miatt nem áll szó szerint a szövegben. Valódi átrendezett: **2** (#07 H1984/24, #26 H4828/2); „más”: **1** (#06 H1980/17).

## 3. Kódjavaslat (C1 + lánc)

- **Számláló:** 49 → **44** (beágyazott 15 → **14**); új hiba nincs, a maradék 44 egyenként egyezik a 2. lépéssel (43 átrendezve + 1 más). A MEGÁLLÁS nem lépett be.
- **Tesztek:** a teljes `teszt_bdb_rovidites.py` **44/44 OK**, benne a 2 új teszt (`test_c1_vezerlo_a_keresesben`, `test_lanc_egymasba_ero_parok`).
- **Diff:** `naplok/KULSO_DEEPSEEK_heber_sorrend_3_kod_2026-12-16.diff` (4946 bájt) — a `_sorrend_csere` módosítása repón kívüli másolatban:
  - **C1:** új `_sorrend_keres` segédfüggvény: a futam keresésekor a C1-vezérlőket (U+0080–U+009F) szóköznek/üresnek is megfelelteti; csak a találati tartomány cserélődik, a kimenetből más nem tűnik el.
  - **lánc:** a csere menetét fixpontig ismétli (`range(len(parok)+1)` védőháló), így az egymásba érő párok együtt rendeződnek.

Környezeti megjegyzés: a teljes teszt a Python 3.14.7 `os.mkdir(0o700)` Windows-DACL hibája miatt (a `HivatkozottVers.setUpClass` `tempfile.mkdtemp`-je `PermissionError`-t ad a változatlan kódban is) csak `os.mkdir`-megkerüléssel fut — nem regresszió.

## 4. Javaslat az átrendezve sorokra

**a 41 hamis sor:** a **számláló** javítása (nem adat-törlés, nem `_sorrend_csere`). A rövid párok az angol forrásszöveget javítják (ott a zárójeles prefix nem áll), a hosszabb párok a magyar annotált futamot — mindkettő kell. A számlálóban a `j in a` pontos egyezés helyett „lefedés”-felismerés: egy `javitva` sor ne legyen `atrendezett`, ha `f not in a` ÉS ugyanannak a Strongnak egy másik, alkalmazott sora lefedi (a hosszabb `f'` a rövid `f`-et részsorozatként / annotáció-érzéketlenül tartalmazza). A `f not in a` feltétel megőrzése fontos.

**a 2 valódi sor (#07, #26):** **(b) kézi javítósor** a DT445 szerint. Az (a) (második keresési alak) rétegsértés volna: a generikus `_sorrend_csere` az angol ÉS a magyar szövegre is fut, a magyar toldalékot (`-t`) és a fordítási központozás-áthelyezést adatként kell tartani, nem kódként. A kézi sorok a t2 `hu_futam` → `hu_javaslat` oszlopából vehetők: H1984/24 „קָדְשׁוֺ בְּשֵׁם” → „בְּשֵׁם קָדְשׁוֺ”; H4828/2 „מֵרָעָה-t (יָסֻר)” → „(יָסֻר) מֵרָעָה-t”.

**a „mas” #06:** kézi döntés (a geresek és a „)” is eltolódik a magyar idézetben); ezután kézi javítósor lehet.

**Várható végállapot:** 49 → 44 (3. lépés) → **3** (a 41 hamis sor a számláló-lefedéssel megszűnik) → **1** (a #07/#26 kézi sorral megszűnik) → **0** (ha a #06 is kézi sort kap). Beágyazott: 14 (a 4. lépés nem érinti).

## 5. Amit nem tudtam eldönteni

1. A számláló „lefedés”-szabályának pontos alakja (részsorozat vs annotáció-érzéketlen héber-betű-összevetés) — az orkesztrátor döntése.
2. A #06 H1980/17 pontos magyar futama és megfordított alakja (a geresek/zárójel helye) — kézi döntés.
3. A 3. lépés mellékhatása, hogy a beágyazott 15 → 14 lett (egy beágyazott sor a C1-tűrés miatt most már lefut) — a mérce szempontjából jó, de érdemes egyszer megnézni, melyik sor és miért.
4. A repó gyökerében maradt két nem követett, hibás jogosultságú üres könyvtár (`_t3_proba3/`, `_t3_tmp_proba/`; Python 3.14 `os.mkdir(0o700)` DACL-mellékhatás) — a törlésük a szokásos joggal nem megy (hozzáférés megtagadva), jogosultság-javításhoz engedély kell.
