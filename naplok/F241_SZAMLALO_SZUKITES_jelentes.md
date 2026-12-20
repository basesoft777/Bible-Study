# F241 — számláló-szűkítés MiniMaxszal (SECE-HEBER-BETUCSERE, BDB-GLOSSZA-ELSO-ALANY): jelentés

**A szerkesztő szava:** „Toljunk minimaxnak feledatott, de tervezetten”, majd: „A glosszát és a SECE-t” — a mért eredmény: a SECE-számláló szűkült. A kódot a MiniMax-M4 írta, egy futásból, javítókör nélkül. A pontosság 0,18 (KI13-minta), ill. 0,41 (a 171 teljes ítélete) helyett 0,94 (n=38). Az elfogadott pontosság lejárata lezárva. A glossza-szűkítés nem készült el, mert a formai szabály a holdouton 0,67 (n=3). A kapitány döntése: nem megy MiniMaxra, az elfogadás (0,39, lejárat 241/KU6) marad.

**Mért lelet:** SECE 33 VALÓDI / 2 ÁLPOZITÍV / 3 NEM ELDÖNTHETŐ a szűkített számláló 38 találatán (0,94). A kieső 23 valódi betűcsere név szerint a kiadás utáni lista aq) tételében áll. Teljesség a javítótábla ismert helyein: 83/107. Glossza: holdout 2 VALÓDI / 1 ÁLPOZITÍV (0,67), az 5 holdout-valódiból 3 kiesik.

Alap: a szerkesztő, 2026-12-20 (fent); a kapitány gazdaindító briefje (`local_1d45591b-…`), terv: `SZAMLALO_SZUKITES_MiniMax_terv.md` (közös mappa). A két ok kapitányi döntése (2026-12-20) e menet közben született: (1) glossza: megáll; (2) SECE: a javítótábla legalább ötször javított párjai, a הוא kizárásával. Szerepek:
- gazda: `claude-opus-5-5`;
- ítélők és szabályíró: `claude-sonnet-5-5` (szamlalo-ellenor ×4, general-purpose ×1);
- kódoló: `minimax/MiniMax-M4`, `--effort high`.

## 1. SECE-HEBER-BETUCSERE

**A mérce: a 171 név szerint nyitott tétel teljes ítélete.** Négy Sonnet-ellenőr ítélt (a `szamlalo-ellenor` négy részlistán, párhuzamosan, a betűpár-hipotézist nem ismerve). Eredmény: 56 VALÓDI / 79 ÁLPOZITÍV / 36 NEM ELDÖNTHETŐ, pontosság 0,41. A KI13 20 tételes mintája 0,18-at adott. Az ítélet: `naplok/F241_SZAMLALO_SZUKITES_SECE_171_itelet.tsv`.
`scope=a 171 nyitott tétel (main a5654d8b5) | forras=szamlalo-ellenor ×4, Sonnet 5.5 | ts=2026-12-20`

**A szabály és forrása.** A terv „csak ע↔א” szabálya a KI13-mintán kívüli friss részen 14/1/2-t adott (0,93, n=17). A 0,8-at tehát elérte, de az 56 valódiból csak 17-et tartott volna meg. Az ismert javításoknak (`adat/sece_javitas.tsv`, 107 egybetűs pár) is csak 61 ע↔א. A kapitány ezért a (b) szabályt választotta. Ez a javítótáblában legalább ötször javított párokat engedi: ע/א 61, ב/ו 9, ט/ת 7, ס/ש 6. **A párlista a javítótáblából jött, a 171 ítélete előtt rögzítve.** A הוא Macula-alak kizárt. Minden más pár `BETUPAR`, sorrendben az `S1` → `VALTOZAT` → `BETUPAR` → ítélettábla.

**Elfogadási tesztek (K0, Claude):** `eszkozok/teszt_ki_sece_betucsere.py`, 13 teszt (T1 négy engedett pár; T2 más pár; T3 הוא; T4 a nyitott szűkül; T5 S1, nem_hiba elsőbbsége; T6 élő adaton: pontosan a 38 várt nyitott, 0 hiba, ≥133 BETUPAR). A K0-n 10 bukás, a kontrollok zöldek. A meglévő `teszt_hibaok_szamlalo.py` SeceBetucsereTeszt-fixtúrája כ/ב helyett ו/ב lett, mert a régi pár az új definícióval kizárás volna; ez a definícióváltás része, Claude írta.

**MiniMax-futás.**

| futás | eredmény | falidő | megjegyzés |
|---|---|---|---|
| 1 (írófutás) | RÉSZLEGES → a kód elfogadva | 12,5 perc (20:48–21:00) | 11/13 zöld; a két bukás a TESZT hibája volt, nem a kódé (lent) |

A MiniMax két tesztbukást jelzett, és helyesen indokolta. (1) A T2 a שָׁוָה ~ שָׁבָה párt kizártnak várta, pedig az ב/ו, tehát engedett pár. (2) A T6 várt listáját az ellenőri TSV-ből vettem, ott a ש felbontott (U+05E9 U+05C1) alakú, a nyers adatban viszont prezentációs (U+FB2A/FB2B). A kódot nem igazította a hibás teszthez: a kísérleti NFC-kiírást visszaállította. A két teszthibát Claude javította (8c5fb5332): a T2 párja ע/נ lett, a T6 listája a régi függvény nyers kimenetéből jön, NFC-ben azonos. A javított teszt a K0-n piros, a MiniMax kódjával zöld; javítókör nem kellett.

A klón engedélyen kívüli fájljai nem változtak (`git status`: ` D CLAUDE.md`, a `folt_szamlalo.py`, a Claude bemásolta tesztfájl, `?? _ki/`). A diff +9 sor, csak a `sece_betucsere_jeloltek` és fölötte az új `SECE_BETUCSERE_PAROK` konstans. A kód: 3e9bd8de4.

**Mérés.**
- Élőben (`python eszkozok/folt_szamlalo.py --ok SECE-HEBER-BETUCSERE`): hiba 0, nyitott 38 (előtte 171).
- Pontosság a 38 találaton, a 171-es ítéletből: 33 / 2 / 3 → **0,94** (`naplok/K54_meres/SECE-HEBER-BETUCSERE__szukites_2026-12-20.tsv`).
- Teljesség az ismert helyeken: a javítótábla 107 egybetűs javításából a szabály 83-at látna (0,78). A 171-es ítélet 56 valódijából 33 marad. **A kieső 23 valódi nem tűnik el:** név szerint a kiadás utáni lista aq) tételében áll, javításra várva (kapitányi feltétel a).
- D51-ellenőrzés (kapitányi feltétel b): a HAMART-001 és az ISTENTISZT-001 mai lapján (cc5b71779) a SECE-blokk csak a G1311, G2671, G5351, G5356, ill. G1941 szónál áll. Az 56 valódi közül egyik sem: **0**. A KI16-gazdának így nincs mit továbbadni.
- Tesztek: `teszt_ki_sece_betucsere` 13 OK, `teszt_hibaok_szamlalo` 51 OK, `teszt_folt_szamlalo` 59 OK, `teszt_szamlalo_pontossag` OK. A `szamlalo_pontossag --allapot` szerint a SECE rendben, 0 HIBA. A `folt_kapu` (E49) RENDBEN.

`scope=teljes adat (SECE × Macula) | forras=python eszkozok/folt_szamlalo.py --ok SECE-HEBER-BETUCSERE; python eszkozok/szamlalo_pontossag.py --meres naplok/K54_meres/SECE-HEBER-BETUCSERE__szukites_2026-12-20.tsv | ts=2026-12-20`

## 2. BDB-GLOSSZA-ELSO-ALANY — megállás

**Felosztás:** a KI13 31 tétele `random.Random(242)`, tanító 16 (7 VALÓDI), holdout 15 (5 VALÓDI).

**A szabály:** egy Sonnet-alágens csak a tanítóból írta, a holdoutot és a tervet nem látta. Megkapta még az ismert helyek listáját: a `naplok/F241_pontcim_lapi_valtozasok.tsv` 111 javító vágását (`osszegzes`, `javulas`, „-ról” vég), ebből 102-t jelez a mai felismerő. Három kizárást adott. K1: a vágás után is marad „-ról” szó. K2: a forrásban zárójelen kívül nincs újabb „-ról” tag. K3: a levágott tag „minden …”.
- Tanító: 7 VALÓDI / 0 ÁLPOZITÍV (1,0).
- Ismert helyek: 102/102.
- **Holdout: 2 VALÓDI / 1 ÁLPOZITÍV → 0,67 (n=3 < min_n 10).** Az 5 holdout-valódiból 3 kiesik (H3220, H3588, H5703). Ezekben „általános jelentés + első alany” áll „-ról” alakban, és ez formailag nem válik el a kéttagú felsorolástól (H2580, H2896, H6965 …).

**Korlát:** a holdout csak 15 tétel. A gazda a felosztás után mind a 31 tételt látta, de a szabályt nem ő írta: a szabályíró a holdoutot nem látta. Független minta nincs, mert a számláló a teljes BDB-összegzésen csak 31 találatot ad.

**Döntés (a kapitány, 2026-12-20):** „Nem megy MiniMaxra; az elfogadott pontosság (0,39, lejárat 241/KU6) marad … A KU6-on ítéletes (nem formai) útként kell újragondolni.” A mondat az `adat/hibaokok.tsv` glossza-sorának proveniencia-mezőjébe került. A `szamlalo_meresek.tsv` `elfogadva` mezője változatlan, mert annak változása a diff-kapu (E51 B) szerint friss mérést kívánna. A számláló kódja nem változott. MiniMax-futás: 0.

`scope=a 31 KI13-tétel (main a5654d8b5) + a 111 javító vágás | forras=D:\Claude\scratch-szuk\glossza (tanito.tsv, holdout.tsv, szabaly\SZABALY.md, ellenoriz.py, holdout_mer.py) | ts=2026-12-20`

## 3. Ráfordítás
- MiniMax: 1 írófutás (SECE), 0 javítókör, kb. 12,5 perc falidő; a glosszára 0 futás. A kvótát a szerkesztő követi.
- Claude-oldal: kb. 1,5 session-óra (20:20–21:50, a gazda). Benne 4 Sonnet-ítélő (kb. 660 ezer token) és 1 Sonnet-szabályíró (kb. 83 ezer token).

## Zárás
- Elkészült a SECE-számláló BETUPAR-szűkítése (MiniMax-kód, Claude-tesztek). A `adat/hibaokok.tsv` és a `adat/szamlalo_meresek.tsv` SECE-sora frissült: 0,94, n=38, az elfogadás és a `lejárat: 241/KU6` lezárva. A glossza-sor elfogadása változatlan; a kapitány döntése a `hibaokok.tsv` proveniencia-mezőjében áll.
- Kiadás utáni lista: ap) kiegészítés, új aq) a 23 kieső valódi betűcserével.
- Lap: nem változik. A számláló nem generátor, a `kartya_lap.py`-hoz nem nyúltunk.
- Nyitott: a glossza-ok ítéletes újragondolása (KU6); a 23 betűcsere javítása (aq); a `BDB-HIVATKOZAS-STRONG-NINCS` nem volt a hatókörben.
