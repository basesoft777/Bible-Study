# F241 — számláló-szűkítés MiniMaxszal (SECE-HEBER-BETUCSERE, BDB-GLOSSZA-ELSO-ALANY): jelentés

**A szerkesztő szava:** „Toljunk minimaxnak feledatott, de tervezetten”, majd: „A glosszát és a SECE-t” — a mért eredmény: a SECE-számláló szűkült. A kódot a MiniMax-M4 írta, egy futásból, javítókör nélkül. A pontosság 0,18 (KI13-minta), ill. 0,41 (a 171 teljes ítélete) helyett 0,94 (n=38). Az elfogadott pontosság lejárata lezárva. A glossza-szűkítés nem készült el, mert a formai szabály a holdouton 0,67 (n=3). A kapitány döntése: nem megy MiniMaxra, az elfogadás (0,39, lejárat 241/KU6) marad.

**Mért lelet (az 1. javítókör után, 2026-12-21):** hiba 1 + nyitott 38, 34 VALÓDI / 2 ÁLPOZITÍV / 3 NEM ELDÖNTHETŐ (0,94); az aq) 22 tétel. **Az eredeti mért lelet:** SECE 33 VALÓDI / 2 ÁLPOZITÍV / 3 NEM ELDÖNTHETŐ a szűkített számláló 38 találatán (0,94). A kieső 23 valódi betűcsere név szerint a kiadás utáni lista aq) tételében áll. Teljesség a javítótábla ismert helyein: 83/107. Glossza: holdout 2 VALÓDI / 1 ÁLPOZITÍV (0,67), az 5 holdout-valódiból 3 kiesik.

Alap: a szerkesztő, 2026-12-20 (fent); a kapitány gazdaindító briefje (`local_1d45591b-…`), terv: `SZAMLALO_SZUKITES_MiniMax_terv.md` (közös mappa). A két ok kapitányi döntése (2026-12-20) e menet közben született: (1) glossza: megáll; (2) SECE: a javítótábla legalább ötször javított párjai, a הוא kizárásával. Szerepek:
- gazda: `claude-opus-5-5`;
- ítélők és szabályíró: `claude-sonnet-5-5` (szamlalo-ellenor ×4, general-purpose ×1);
- kódoló: `minimax/MiniMax-M4`, `--effort high`.

## 1. SECE-HEBER-BETUCSERE

**A mérce: a 171 név szerint nyitott tétel teljes ítélete.** Négy Sonnet-ellenőr ítélt (a `szamlalo-ellenor` négy részlistán, párhuzamosan, a betűpár-hipotézist nem ismerve). Eredmény: 56 VALÓDI / 79 ÁLPOZITÍV / 36 NEM ELDÖNTHETŐ, pontosság 0,41. A KI13 20 tételes mintája 0,18-at adott. Az ítélet: `naplok/F241_SZAMLALO_SZUKITES_SECE_171_itelet.tsv`.
`scope=a 171 nyitott tétel (main a5654d8b5) | forras=szamlalo-ellenor ×4, Sonnet 5.5 | ts=2026-12-20`

**A szabály és forrása.** A terv „csak ע↔א” szabálya a KI13-mintán kívüli friss részen 14/1/2-t adott (0,93, n=17). A 0,8-at tehát elérte, de az 56 valódiból csak 17-et tartott volna meg. Az ismert javításoknak (`adat/sece_javitas.tsv`, 107 egybetűs pár) is csak 61 ע↔א. A kapitány ezért a (b) szabályt választotta. Ez a javítótáblában legalább ötször javított párokat engedi: ע/א 61, ב/ו 9, ט/ת 7, ס/ש 6. **A párlista a javítótáblából jött; a (b) választása viszont az (a) szabály 171-en mért teljességének ismeretében történt, ezért a 0,94 mintán belüli érték, nem független holdout-mérés** (az 1. ellenőrzés 4. lelete). A הוא Macula-alak kizárt. Minden más pár `BETUPAR`, sorrendben az `S1` → `VALTOZAT` → `BETUPAR` → ítélettábla.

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
- D51-ellenőrzés (kapitányi feltétel b; módszer: a SECE_G „Hebrew:” listája a lapon csak a `**G<szám> — … · SECE — héber megfelelők` fejű blokkban jelenik meg; `grep -o "\*\*G[0-9]\{4\} — [^*]*\*\* · SECE" lexikon/<ID>_TUDOMANYOS.md`; a lap többi G-találata — szótábla, SECE_H héber→görög lista — nem a SECE_G héber eleme): a HAMART-001 és az ISTENTISZT-001 mai lapján (cc5b71779) a SECE-blokk csak a G1311, G2671, G5351, G5356, ill. G1941 szónál áll. Az 56 valódi közül egyik sem: **0**. A KI16-gazdának így nincs mit továbbadni.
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

## Független ellenőrzés — 1. ellenőrzés

ELTÉRÉS: 4 tétel

Független ellenőrzés, 1. kör. Brief helyett a jelentés: `naplok/F241_SZAMLALO_SZUKITES_jelentes.md`. Tartomány: `cc5b71779..3305f3024` (claude/f241-szamlalo-szukites, PR #1330). Szintet nem kaptam, ezért `teljes` szinten ellenőriztem.

Munkafa: `D:\Claude\Bible-Study\f241-szamlalo-szukites`. A munkafa HEAD-je az ellenőrzés közben előrelépett: 580fecb7d (main-beolvasztás), majd 844dfb69c. A SECE-számlálóhoz tartozó fájlok viszont azonosak a 3305f3024 állapotával. A `git diff --stat 3305f3024 HEAD` szerint a folt_szamlalo.py, a teszt_ki_sece_betucsere.py, az adat/sece_javitas.tsv, az adat/sece_betucsere_itelet.tsv, az lxx_strong_javitas.py és a SECE_G_teljes.tsv nem változott. Egyedül a teszt_hibaok_szamlalo.py kapott +17 sort a main-ből. A helyi futások ezért a head-re érvényesek.

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 0. modell | OK | – | Én `claude-opus-5-5` vagyok. A kért modell (kódos diff, pr-kor D44) Opus. A menet `modell` mezői: a mérő-TSV fejléce „Sonnet 5.5 (claude-sonnet-5-5)”, a 171-es ítéleté ugyanez. Hogy valóban ezek futottak-e, azt lekérdezéssel nem tudom igazolni (NEM ELLENŐRIZHETŐ). |
| code-review | OK | – | `Skill code-review medium 1330` → `[]`, nincs fontos lelet. A skill a PR mai fejét nézte. Az 1. sorban leírt sorrendhibát nem találta meg. |
| K1 párlista = javítótábla ≥5 | OK | `adat/sece_javitas.tsv:3-109`, `eszkozok/folt_szamlalo.py:588` | A tábla mind a 107 sorát olvasással, kézzel számoltam (Read, a 3–109. sor; `Grep ^G\d` → 107). ע/א 61, ב/ו 9, ט/ת 7, ס/ש 6, minden más pár legfeljebb 2 (ם/ס 2, ר/ד 2, נ/צ 2, a többi 1). A 107 mind egybetűs eltérés, 61+9+7+6 = 83, tehát a 83/107 stimmel. Az 5-ös küszöb tisztán elválaszt, a párlista nem a 171 ítéletéből jön. A `Grep` szerint a `frozenset('אע')…('סש')` literálok pontozás nélküli mássalhangzók. |
| K1 „az ítélet előtt rögzítve” | ELTÉRÉS | `naplok/F241_SZAMLALO_SZUKITES_jelentes.md:155`, `adat/szamlalo_meresek.tsv` SECE-sor | A jelentés maga írja le, hogy az (a) „csak ע↔א” szabályt a 171-es ítéleten mérték (14/1/2; az 56-ból 17 marad), és „ezért” választották a (b)-t. A szabályok közötti választás tehát látta az ítéletet. A 0,94 mintán belüli (in-sample) érték, nem független holdout-mérés. A párlista adatból jön, ezért a túlillesztés kockázata kicsi, de a sor és a jelentés „az ítélet előtt rögzítve” állítása így félrevezető. |
| K2 párszámítás: sorrend és `break` (MiniMax-vakfolt) | ELTÉRÉS | `eszkozok/folt_szamlalo.py:639-650` | A kód a `sorted(gorog_lemmak[g])` első egybetűs szomszédján dönti el a párt, utána `break`. Ha ugyanannak a SECE-alaknak engedett párú szomszédja is van, de az ábécében később áll, a jelölt BETUPAR lesz. Igazolt eset: **G3568 עָטָה**. A számláló az עשה-szomszédot vette (ט/ש → BETUPAR; a 171-es ítélet 130. sora is ezt írja), pedig az עתה is a G3568 Macula-lemmája: `Grep "\tG3568(\t|$)" Macula_heber_Ruth.tsv` → RUT 3:2!1, 3:11!1 עַתָּה H6258 G3568. Ez ט/ת, vagyis engedett pár. A ש (U+05E9) a ת (U+05EA) előtt áll, ezért az עשה nyer. Ugyanez a hiba (עָטָה~עתה) a G2073 és a G2400 alatt bent maradt a 38 között, itt kiesett. A szabály szövege (a hibaokok.tsv definíciója, a docstring) nem egyezik a megvalósítással, és ezt egyik teszt sem fedi. |
| K2 végső betűk, ש pontja, NFC, `הוא` | OK | `eszkozok/folt_szamlalo.py:42-55,647` | `massalhangzo` = NFC, majd a U+0591–U+05C7 tartomány törlése. A ש pontja (U+05C1/C2) ebbe esik. Az U+FB2A/FB2B kompozíciós kizárás, ezért az NFC felbontja, és a pont törlődik. A négy engedett párban nincs végső betű, a végső és nem végső forma eltérése mindig kizárt párt ad. A `Grep "masik == 'הוא' or"` találata a 647. sor, tehát a literál pontozatlan. A `masik` a Macula-lemma mássalhangzós alakja (`gorog_lemmak` ← `massalhangzo(r['lemma'])`). A הוא-kizárás a mai adaton hatástalan: a 171 tétel minden הוא-sora eleve kizárt párú (ב/ה, ש/ה, ח/ה, נ/ה …). |
| K2 elsőbbség (S1 / VALTOZAT / ítélettábla) | OK, megjegyzéssel | `eszkozok/folt_szamlalo.py:577-581,640-650` | Az S1 és a VALTOZAT a BETUPAR előtt fut, ezért a kódjuk nem változik. A `nem_hiba` és `nem_eldontheto` sorok közül a kizárt párúak BETUPAR-t kapnak, a darabszám ettől nem módosul. Megjegyzés: a `sece_valtozat` docstringje („hamis (a jelölt bent marad)”) elavult. Ha a ו/י vagy a ת/ה nem igazolt változat, a jelölt mindig BETUPAR lesz. |
| K3 a 38 = élő nyitott | OK | `naplok/K54_meres/SECE-HEBER-BETUCSERE__szukites_2026-12-20.tsv:3-40` | `python eszkozok/folt_szamlalo.py --ok SECE-HEBER-BETUCSERE` → „nyitott: 38”, „SECE-HEBER-BETUCSERE: 0”. A 38 név tételenként egyezik a mérő-TSV soraival és a teszt `VART_NYITOTT` listájával. |
| K3 az ítéletek = a 171-es sorok | OK | `naplok/F241_SZAMLALO_SZUKITES_SECE_171_itelet.tsv` | Mind a 38 sort összevetettem (Read): az ítélet és a bizonyíték azonos. ÁLPOZITÍV: G2233, G3039. NEM ELDÖNTHETŐ: G0450 אזר, G1839, G3778 עַז. A 171-es fájl: `Grep -c "\tVALÓDI\t"` → 56, `"\tÁLPOZITÍV\t"` → 79, a maradék 36, összesen 171. |
| K3 a pontosság újraszámolva | OK | – | `python eszkozok/szamlalo_pontossag.py --meres naplok/K54_meres/SECE-HEBER-BETUCSERE__szukites_2026-12-20.tsv` → `n=38 · VALÓDI 33 / ÁLPOZITÍV 2 / NEM ELDÖNTHETŐ 3 · pontossag=0.94`. `--futtat --ok SECE-HEBER-BETUCSERE` → „utana=0, nyitott=38 (tárolt = mért)”. |
| K3 az `--allapot` kapu | OK | – | `szamlalo_pontossag.py --allapot --ref 3305f3024` → „0 okon HIBA, 3 okon figyelmeztetés, 27 okon jelzés”. A SECE nem szerepel a jelzések között. |
| K3 az `--alap cc5b71779` kapu (E51 B) | ELTÉRÉS | `adat/szamlalo_meresek.tsv:32` | `szamlalo_pontossag.py --alap cc5b71779 --fej 3305f3024` → `HIBA … BDB-GLOSSZA-ELSO-ALANY: a hatályos ok mérése nem friss: a mérő TSV … nem szerepel a diffben`, „E51 (bukik): 1 okon HIBA”. Ugyanezt adta a `futtat.py` is (E51 HIBA: 1). A head-en tehát piros. Tartományon kívül a 844dfb69c javítja: `--alap cc5b71779 --fej 844dfb69c` → „0 okon HIBA”. |
| K4 aq) = a 23 kieső VALÓDI | OK | `naplok/F241_KIADAS_UTANI_TETELEK_2026-12-14.md:129` | Az 56 VALÓDI-ból kivontam a 38-ban maradt 33-at. A maradék 23 (G0402, G0444, G1157, G1529, G1614, G1994, G2064×2, G2192, G2347, G2476, G2478, G2597×2, G2799, G2992, G3182, G3568, G3708, G3936, G4088, G4169, G4531) tételenként egyezik az aq) listájával. |
| K4 az aq) indoklása | ELTÉRÉS | `naplok/F241_KIADAS_UTANI_TETELEK_2026-12-14.md:128,131` | Két állítás nem igaz minden tételre. (1) „Ezek a valódi hibák más betűpárral íródtak”: a G3568 hibája ט/ת, ez engedett pár, csak a sorrend ejtette ki (l. a K2 sorrend-sort). A G3182 helyes alakja az ítélet szerint רוה, ez is engedett pár (ב/ו), de G3182-vel címkézett רוה Macula-token nincs: `Grep "\tG3182\t" Macula_heber_*.tsv` → csak ראה és utótag. (2) „A számlálót nem kell bővíteni”: a G3568-at a számláló a sorrend javításával maga is látná. |
| K4 D51 (HAMART-001, ISTENTISZT-001: 0) | NEM ELLENŐRIZHETŐ | `lexikon/HAMART-001_TUDOMANYOS.md:1938,1946,1961,2055`, `lexikon/ISTENTISZT-001_TUDOMANYOS.md:901,907,915` | Az 56 VALÓDI Strong-számára futtatott `Grep` a két lapon több találatot ad: G0863, G1863, G4160, G0654, G2400, G1632, G2799, G3306. Amit célzottan megnéztem (1961. sor), az a SECE_H héber→görög listája (H0056 → G2400), nem a SECE_G „Hebrew:” mező. A többi sor teljes tartalmát a generált lap tilalma miatt nem olvastam. A 0 állítást így nem tudom igazolni. |
| K5 TSV-olvasás | OK | `eszkozok/folt_szamlalo.py:45-47` | A `tsv()` `split('\t')`-tel olvas. A diffben nincs `csv`; a `Grep "import csv\|csv\."` a teszt_ki_sece_betucsere.py-ban 0 találat. |
| K5 a fogyasztók és a lap | OK | – | A `Grep folt_szamlalo\|sece_betucsere` szerint a generátor nem importálja. A lapgen alatt csak megjegyzésben szerepel (thayer_normalizalo.py:94). A hibaok_szamlalo.py csak a `b78`, `javit`, `massalhangzo` függvényt használja (`git grep "FSZ\." 3305f3024`). A lap nem változik. |
| K6 az új teszt | OK | `eszkozok/teszt_ki_sece_betucsere.py:65-185` | `python eszkozok/teszt_ki_sece_betucsere.py` → 13 OK. A régi kódot nem futtattam (ehhez checkout vagy fájlírás kellene). Levezetés: a régin a T2 (6 subTest), a T3, a T4 és két T6 bukik, az S1, a nem_hiba-teszt és a T1 zöld. Ez kiadja a jelentés 10 bukását, tehát a teszt nem triviális. Hiány: a többszomszédos sorrend-esetre (G3568) nincs teszt. |
| K6 a teszt_hibaok_szamlalo fixtúracseréje | OK | `eszkozok/teszt_hibaok_szamlalo.py:493-496,537-583` | Az NFC-tulajdonságot a változatlan `H_BALA_NEM_NFC`/`H_BALA_NFC` hordozza. A `H_KALA` csak Macula-lemma, a ב/ו csere ezért indokolt. `python eszkozok/teszt_hibaok_szamlalo.py` → 52 OK. Apróság: a `H_KALA` név ma már félrevezető. |
| teszt_folt_szamlalo | OK | – | `python eszkozok/teszt_folt_szamlalo.py` → 59 OK (47 s). |
| CI (4. pont) | NEM ELLENŐRIZHETŐ → helyi futás | – | A 3305f3024-re nem futott `ellenorzes`. `gh run list --workflow ellenorzes` → a 580fecb7d és a 844dfb69c is `skipped` (pull_request, minden job skipped). Ezért helyben futtattam: `PARDES_E28_CSAK=HAMART-001 python eszkozok/ellenorzes/futtat.py --pr-cim "[ELLENŐRZŐ] …" --valtozott <a diff 11 fájlja> --diff-alap cc5b71779 --diff-fej 3305f3024`. Eredmény: az E2–E54 közül egyedül az E51-ben van HIBA (1, l. a K3 E51 B sort). E25 JELENTÉS 2, E27 JELENTÉS 46, E34 JELENTÉS 13; E28 0, E29 0, E49 0, E16 0. Az E28-at a HAMART-001-re szűkítettem, mert a diff nem érint lapot és generátort. |
| G/D (jelentés-döntések) | OK | `naplok/F241_SZAMLALO_SZUKITES_jelentes.md:145,172-173` | A kapitány (a) feltétele, a kieső valódiak listázása, teljesül (aq). A (b) feltétel, a D51, NEM ELLENŐRIZHETŐ (l. fent). A glossza-szűkítés elmaradt, a kód nem változott: a `git diff` csak a `elfogadva` szöveget mutatja. |
| A1 | OK | – | Az ítéletek modellítéletként vannak jelölve (Sonnet, proveniencia-sorral), nem adatként. |
| A2 | NEM ELLENŐRIZHETŐ | – | Hogy az aq) 23 tétele nyitott-e az `adat/sece_betucsere_itelet.tsv`-ben, azt nem kérdeztem le. |
| A3–A6 | nem érintett | – | Nincs tanulmány, motívum- vagy Remez/Sod-réteg. |
| Ell. 1. kiszűrt sorok | OK | – | Adatsor nem törlődött. A számlálóból 171 → 38 lett, 133 BETUPAR. Ebből 23 VALÓDI (56−33), 77 ÁLPOZITÍV (79−2), 33 NEM ELDÖNTHETŐ (36−3); 23+77+33 = 133. |
| Ell. 2. kulcstartomány | OK | – | A 24 párfajtából 4 engedett, ez a 107 javításból 83-at fed le (0,78). |
| Ell. 3. a nulla-diff hatóköre | OK | – | A hiba 0 → 0 változatlan, csak a nyitott változik (171 → 38). A lapkimenet nem változik (nincs generátor-fogyasztó). Az ítélettábla `nem_hiba` sorai a kizárt párokon hatástalanná váltak. |
| Ell. 4. tábla-Δ | OK | – | `git diff --numstat`: `adat/hibaokok.tsv` 1/1 → Δ0, `adat/szamlalo_meresek.tsv` 2/2 → Δ0. A `konkordancia/` nem változott. Egyik Δ sem éri el a 10-et. |
| Ell. 5. ⛔ | OK | – | A brief nincs a bemenetben. A jelentés szerint a MiniMax csak a folt_szamlalo.py-hoz nyúlt (3e9bd8de4: +9 sor). A 3e9bd8de4..a11f3e968 közötti folt_szamlalo-változás csak docstring (Claude). |

Az eltérések súlyosság szerint:
1. **Sorrend- és `break`-vakfolt a MiniMax-kódban** (`eszkozok/folt_szamlalo.py:639-650`). A BETUPAR döntése az ábécében első egybetűs Macula-szomszéd párján múlik. A G3568 עָטָה (ט/ת, ugyanaz a hiba, mint a G2073-nál és a G2400-nál) emiatt kiesik a számlálóból. A szabály leírása (hibaokok.tsv, docstring) mást mond, mint amit a kód csinál, és ezt teszt nem fedi.
2. **Az E51 (B) a head-en piros** (BDB-GLOSSZA-ELSO-ALANY: az `elfogadva` mező változott, friss mérés nélkül). A CI erre a head-re nem futott, mindhárom fej-futás `skipped`. Tartományon kívül a 844dfb69c javítja; a kapu ott 0 HIBA-t ad.
3. **Az aq) indoklása két tételen nem igaz**: „más betűpárral íródtak”, „nem kell bővíteni” (G3568, G3182).
4. **A 0,94 mintán belüli**, mert a szabályválasztás az ítélet ismeretében történt. Az „ítélet előtt rögzítve” megfogalmazás a jelentés saját leírásával ellentétes.

### Besorolás az 1. ellenőrzés után (a gazda)
- **1. (kód, MiniMax-javítókör) — javítva** az 1. javítókörben (2026-12-21, l. lent). Az eredeti besorolás: A kapitány döntése (2026-12-20): a javítást a MiniMax kapja, javítókörként, cél-prompttal. A gazda csak a leletlistát és a futtatható mércét adja. Ha a kontextus nem engedi, a kör nyitva marad, és átadóba kerül. A gazda 300 ezer token felett jár, ezért a kör nyitva marad: `naplok/F241_szamlalo_gazda_atado_2026-12-20.md`. A gazda mérése (D:\Claude\scratch-szuk\sece\szomszed.py) szerint 11 jelöltnek van az ábécében első szomszédja mögött engedett párú szomszédja: G0654, G0851, G0868, G0996, G1272, G1808, G2270, G2983, G3568, G4531, G5329. Közülük 8-at az első szomszéd S1-re ejt, 3-at BETUPAR-ra (G0851, G0996, G3568). A szűk javítás (a BETUPAR-döntés előtt a többi szomszéd engedett párja) 3 új találatot ad; ezek közül csak a G3568-nak van ítélete (VALÓDI, a helyes alak עתה). A G0851 és a G0996 ítélete hiányzik, a mérés így bővül: a kapitány dönt a hatókörről.
- **2. (E51 B) — javítva** a 844dfb69c-ben: a glossza-döntés az `adat/hibaokok.tsv` proveniencia-mezőjébe került; a kapu 0 HIBA.
- **3. (az aq) indoklása) — javítva:** a G3568 és a G3182 kivétele megnevezve; a gyökérok-sor a nyitott javítókörre utal.
- **4. („az ítélet előtt rögzítve”) — javítva:** a jelentés, a mérő TSV és a `szamlalo_meresek.tsv` proveniencia-sora: „mintán belüli érték”.
- **D51 (NEM ELLENŐRIZHETŐ) — a módszer kiírva** (1. szakasz): a SECE_G héber listája a lapon csak a `· SECE — héber megfelelők` blokkban áll; a lap többi G-találata más blokk.

### 1. javítókör (2026-12-21, az utód MiniMax-gazda, claude-opus-5-5)
**Mért lelet:** a számláló hiba 0 → 1 (G3568 עָטָה ~ עתה), nyitott 38 (változatlan), pontosság 0,94 (34 VALÓDI / 2 ÁLPOZITÍV / 3 NEM ELDÖNTHETŐ, n=39).
- **Hatókör:** a kapitány (i) döntése (2026-12-20): csak a BETUPAR-ág lép a következő egybetűs szomszédra; minden más kód az első ilyen szomszédon végleges.
- **Az átadó becslése nem állt:** az átadó szerint 3 új találat jön (G0851, G0996, G3568). A mérés szerint 1 jön: a G0851 סָלַח ~ שלח és a G0996 אָזַר ~ עזר a továbbnézésnél S1, mert a Macula-alak (שָׁלַח, עֵזֶר) maga is a SECE-lista eleme.
- **A teljes adaton 30 jelölt változott**, a jelöltek száma 679 marad. Ebből 1 új hiba (G3568), 19 BETUPAR → S1, és 10 BETUPAR → BETUPAR más szomszéddal: G0575, G0757, G0758, G0770, G1081, G1565, G2597, G3778, G4088, G4160. A 344f3af49 commitüzenete csak a 19 S1-váltást nevezi meg; a helyes szám a 30, az újraellenőrző mérése szerint.
- **Mérce** (344f3af49, a gazda): T7, négy szintetikus többszomszédos eset, és T6 `hiba_csak_g3568` / `tovabbnezes_s1`. Előtte 4 piros a 18-ból.
- **Kód** (9f31f9c46): a MiniMax-M4 írta (`mcode exec`, 1 futás, 2,7 perc, javítókör nélkül, cél-prompt nem; előszó és kérdésfájl: a kapitány jegyzetmappája, `mm_gazda\`). Utána 18 + 52 + 59 teszt OK.
- **Mérés** (f0090d884): új mérő TSV, `naplok/K54_meres/SECE-HEBER-BETUCSERE__javitokor_2026-12-21.tsv`. A 38 sor változatlan. A G3568 sora a 171-es Sonnet-ítélet meglévő VALÓDI sorából jön: ott a עשה-kulccsal áll, de az ítélet szövege már az עתה-t nevezi meg. A `hibaokok.tsv` utana 0 → 1; E49 RENDBEN, E51 0 HIBA.
- **Újraellenőrzés** (Opus 5.5, független ellenőr, c466b46aa..f0090d884): `ELTÉRÉS: 1 tétel`, a 29 helyett 30 változás. Ez csak a gazda közlésében állt, a repóban nem; a fenti szám a javított. A kód, a mérce és a mérés rendben.
- **Az ellenőr tájékoztató megjegyzései, nem eltérések:**
  - ha minden szomszéd BETUPAR, a kód az utolsót írja ki: innen jön a 10 alakváltozás, és a számot nem érinti;
  - a VALTOZAT, a NYITOTT és a None későbbi szomszédon való megállására nincs külön teszt, csak az S1-re;
  - a CI a draft fejen `skipped`.
- **aq):** a G3568 kikerült, a lista 22 tétel.

## 3. Ráfordítás
- MiniMax: 1 írófutás (SECE), 0 javítókör, kb. 12,5 perc falidő; a glosszára 0 futás. Az 1. javítókör: 1 futás, 2,7 perc. A kvótát a szerkesztő követi.
- Claude-oldal: kb. 1,1 session-óra (20:20–21:25, a gazda; az 1. ellenőrzés Opus-alágense kb. 240 ezer token). Benne 4 Sonnet-ítélő (kb. 660 ezer token) és 1 Sonnet-szabályíró (kb. 83 ezer token).

## Zárás
- Elkészült a SECE-számláló BETUPAR-szűkítése (MiniMax-kód, Claude-tesztek). A `adat/hibaokok.tsv` és a `adat/szamlalo_meresek.tsv` SECE-sora frissült: 0,94, n=38, az elfogadás és a `lejárat: 241/KU6` lezárva. A glossza-sor elfogadása változatlan; a kapitány döntése a `hibaokok.tsv` proveniencia-mezőjében áll.
- Kiadás utáni lista: ap) kiegészítés, új aq) a 23 kieső valódi betűcserével.
- Lap: nem változik. A számláló nem generátor, a `kartya_lap.py`-hoz nem nyúltunk.
- A #1330 1. ellenőrzésének 1. lelete (a sorrend- és `break`-vakfolt) az 1. javítókörben javult (2026-12-21; az újraellenőrzés egyetlen lelete a gazda közlésének számhibája volt, a jelentésben javítva).
- Nyitott: a glossza-ok ítéletes újragondolása (KU6); a 22 betűcsere javítása (aq; a G3568 az 1. javítókör óta a számlálóban); a `BDB-HIVATKOZAS-STRONG-NINCS` nem volt a hatókörben.
