# F241-KU6 — a kiadás utáni lista kis kód- és tesztcsomagja (MiniMax-feladat): jelentés

**Mért lelet:** 6 tételből 5 javult (ap, q, r, s, ÚJ `lap_utak`), és ao) is, egy MiniMax-futásból (15,9 perc, javítókör nélkül); a négy érintett tesztkészlet OK (120 + 18 + 59 + 79). Az ah) a mainen már javítva volt (f24e2a084). Az m) gyökéroka megvan, de a javítás lapot érinthet: kapitányi döntés kell. Lapot ez a PR nem generál, a két kiadandó lap szövegét nem érinti (csak számlálók, mérőkapu és az állításlista-ellenőr változik).

Alap: a szerkesztő, 2026-12-21: „Igen, a csomagot”; a kapitány briefje (`mm_gazda\4_munka_kis_csomag_2026-12-21.md`). Szerepek:
- gazda: claude-opus-5-5 (a mérce Opus-alágenssel);
- kód: MiniMax-M4.

## Tételek
| tétel | kódhely | mérce (előtte piros) | eredmény |
|---|---|---|---|
| ap) | `szamlalo_pontossag.py:111` `_LEJARAT_RX` → `[\w-]+` | `Allapot.test_lejarat_kotojeles_lepes_nem_csonkol` | OK |
| q) | `d23_szamlalok.py` `szamol_versszam`, `betolt`: a `bdb_vers_jelentes.tsv` örökölt sorai | `test_versszam_orokolt_vers_jelentes_sor_a_b78_utan_is_latszik` (+ őr) | OK; teljesség 0/1 → 1/1 (H0423) |
| r) | `d23_szamlalok.py` HELYSZAM (c) minta: „N helyén, M ószövetségi versében” | `test_helyszam_c_hely_es_vers_alak_szameltero_talalat` (+ őr) | OK |
| s) | `hibaok_szamlalo.py` 546–549.: a hiányzó referencia-pár nem állítja le a `--lap-kimenet`-et | `test_s_alsor_lap_kimenet_hianyzo_referenciaparral_sem_omlik_ossze` (+ őr) | OK; a dokumentált G0172–H0441 omlást már a 3bf19478a megszüntette |
| ÚJ | `hibaok_szamlalo.py:116–123` `lap_utak()`: a hiányzó lap figyelmeztetéssel kimarad | `test_uj_lap_utak_hianyzo_lap_kimarad_figyelmeztetessel` | OK |
| ao) | `proza_allitas.py:618` (`POZITIV`), új `NEGALT_SZOJELENLET`, a pozitív ág | `GepiProbak.test_tagadott_szojelenlet_nem_elter` (+ őr) | OK |
| ah) | — (a mainen javítva: f24e2a084, `lekerdezesek.py:607` `ORDER BY … domen_kod`) | a meglévő `teszt_ubs_dbh.py` `UbsDbhDomenSorrend…` (a javítás előtt piros, ma zöld) | nincs teendő |

## m) — gyökérok (kód nélkül; a MiniMax mérése, `mm-kis\_ki\fan_kivuli_meres.py`)
- **A `test_repo_szintu_regresszioor` 946 > 440 bukásának oka:** a 43290e331 (2026-11-17, F197 N212). Ez a 2.29 (`bdb_vers_jelentes`) pont-meghatározását javította; a `bdb_tagolas.py` és a 2.30 azóta nem változott.
- **A fán kívüli pontok száma a 2.29 változatai szerint:**
  - a 8da9febb6-on 440;
  - a 053c75619-en 440;
  - a 43290e331-en 947;
  - a fejen 946.
- **A növekmény** döntően a `-/1` útvonal: 388 sor; az érintett szócikkek száma 35 → 173.
- **Példák:**
  - H0349: a sorbelső fej a fában nem csomópont (N144);
  - H1984: Hithpa'el ↔ Hithpo'el, névtani eltérés.
- **A MiniMax értékelése:** a 946 a jobb 2.29 következménye; a hiány valós, mert a fán kívüli pont az olvasóban „nem azonosítható” jelöléssel jelenik meg.
- **A MiniMax javaslata:** fa-javítás a `bdb_tagolas.py`-ban (a sorbelső fej csomópont legyen), ismert-bukás sor helyett.
- **Feltétel:** a fa-változás lapot érinthet, ezért kell a hat küszöbös lap és a B19 referencia-ellenőrzés.
- **A H1984-típus** adatoldali döntés (2.29/2.30).
- **A kapitány döntése (2026-12-21, szó szerint):** „m): most név szerinti ismert-bukás sor, okkal (43290e331, 440 → 946 fán kívüli pont). A `bdb_tagolas.py` fa-javítása külön KU6-tétel, a KI21 után, mert a lapot is érintheti. Ebben a PR-ban nem javul.”
  - **Végrehajtva:** új sor az `adat/ismert_helyi_bukasok.tsv`-ben (`teszt_bdb_tagolas.py` `ValodiAdat.test_repo_szintu_regresszioor`, az okkal); a sort a MiniMax írta.
  - **Nyitott:** a fa-javítás a kiadás utáni lista ar) tétele.

## 1. javítókör (az Opus-ellenőr ELTÉRÉS: 5 tétele után, 2026-12-21)
- **Mérce:**
  - a gazda Opus-alágense (4ac8ee401): q) MT ≠ Károli fixture és fej-hatókörön kívüli örökölt sor; ÚJ) a scope csak a mért lapokat nevezi; s) a hiányzó pár `lap_db = None` („nem mérhető”), a valódi példa előtte;
  - a gazda (0ac9dec45): a `test_repo_szintu_regresszioor` név szerinti `@unittest.expectedFailure`, mellé az őr-teszt (`test_repo_szintu_or_946`).
- **A kapitány döntése, 2026-12-21:** „(A) elfogadva. Név szerinti `@unittest.expectedFailure` … mellé őr-teszt (<= 946); az ismert-bukás sor kikerül, a 440 marad.” Indok: az F245-kapu csak a `teszt_futtat.py` tesztfájljait fogadja el, a `teszt_bdb_tagolas.py` nincs köztük.
- **Kód és adat:** a MiniMax 1. javítóköre, 8,3 perc.
  - A VERSSZAM örökölt ága a Károli-versen egyeztet, csak a számláló fej-hatókörén belül.
  - A `meresi_scope` a ténylegesen mért lapokat nevezi meg.
  - A `lap_db` `None`, ha a referencia-pár hiányzik.
  - Az ismert-bukás sor kikerült.
- **Tesztek:** 20 + 62 OK; a bdb_tagolas 11, OK (1 várt bukás); F245 rendben.
- **A valódi adaton (a kapitány kérése; a hatókör a három alaplap — HAMART, ISTENTISZT, TEREMT — 13 Strongja, nem a 2.29 mind a 2009 örökölt fej-sora):** a VERSSZAM örökölt ága javítás előtt 8 találatot adott: a H0423 1Móz 24:11 és hét arámi H8034 (Ezsd 5:10, 5:14, 6:12; Dán 4:5, 4:15, 4:16, 5:12), mind a fejrészen kívül, álpozitív. Javítás után 1 maradt: a H0423 1Móz 24:11. A számláló táblai találatai: H7121 Hós 4:4 (fej-ág) és H0423 1Móz 24:11 (örökölt ág).
- **A mért szám (`hibaokok.tsv` VERSSZAM `utana`):** a számláló teljes futása előnézetet kíván, helyben nem futtatható (kilépési kód 2, a mainen is). A tábla `utana` értéke ezért ebben a PR-ban nem változik; a q) a teljességet 0/1 → 1/1-re emeli. A kapitány döntése (2026-12-21): a VERSSZAM `utana` a KI18-as előnézetes mérésnél frissül.
- **Látens kockázatok (az újraellenőrzés, ma egyik sem ad hibás számot):** a kiadás utáni lista as), at), au) tételébe kerültek, a kapitány döntése szerint (2026-12-21).

## Ellenőrzés
- **E49:** `folt_kapu.py --futtat` RENDBEN.
- **A `--minden` HIBA-sorai** (pontcim 681 ≠ 90; a d23-okok kilépési kódja 2) a mainen is azonosak: előnézetet igényelnek, nem e diff okozza.
- **Független ellenőr: Opus**, nem MiniMax v2. A kód szerzője a MiniMax, ugyanaz a modell a saját vakfoltjait nem látja (KU11-minta). A kapitány döntése, 2026-12-21: „Az Opus-ellenőr a #1340-en helyes”. Az eredménye: l. a PR-ban.

## Ráfordítás
- **MiniMax:** 1 futás, 15,9 perc; cél-prompt nem (kódfeladat).
- **Claude-oldal:** a mérce egy Opus-alágenssel (kb. 190 ezer token), és a gazda integrációja.
