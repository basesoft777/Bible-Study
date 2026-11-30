Mért lelet: a F0.70 zárójelsorok 80-as rétegzett mintájában 28/80 = 35,0% rossz (Wilson 95%: 25,5–45,9%), 34/80 = 42,5% rossz + kérdéses; a teljes sokaságra súlyozva 31,6% rossz (≈ 483 sor, 95%: 22,3–40,8%). A törlések 52,5%-a, a beszúrások 17,5%-a rossz; a héber „(Xׅ” opcionális betűs rétegben 12/12 rossz.

`scope=F0.70 zárójelsorok, 80-as rétegzett minta | forras=adat/szotar_hu_javitas.tsv | ts=2026-11-30`

# F0.70 — integrátori mintaolvasás a Batch-zárójeljavításról

Készítette: `claude-opus-5-5` (Opus 5.5), csak olvasó menet; a repóba nem írt. Ítélet: integrátori olvasat az angol forrássor (`adat/bdb_szakaszok.tsv` `szoveg`, `adat/thayer_szakaszok.tsv` `szoveg`) és a magyar sor (`adat/bdb_szakasz_hu.tsv` `szoveg_hu`, `adat/forditasok.tsv` Thayer `forditas_hu`) teljes szövege alapján, plusz a BDB/Thayer nyomtatott tördelésének ismerete (memória, ahol az angol digitalizált forrás maga is hibás; ez értelmezés, nem lekérdezés).

## Módszer

- Sokaság: `adat/szotar_hu_javitas.tsv`, `tetel = F0.70` és `páratlan zárójel` a proveniencia mezőben: **1 529 sor** (nem 1 530, ahogy a `naplok/F070_jelentes.md` írja): 908 beszúrás, **621** törlés. Típus: a `javitott_alak` hosszabb → beszúrás, rövidebb → törlés.
- Minta: `random.seed(70)`; típusonként 40 sor, a típuson belül a két szótár arányában (törlés: BDB 304 → 20, Thayer 317 → 20; beszúrás: BDB 556 → 24, Thayer 352 → 16), `random.sample` a rétegen belül, a tábla sorrendjében. Szkript: `minta.py`, `osszesit.py` (a session scratchpadjében, nem tartós).
- Ítélet:
  - `helyes`: az eredeti zárójelszerkezet áll helyre, vagy a változás semleges (egyetlen szöveg hatóköre sem változik; árva jel eltűnik vagy kozmetikai „((”/„))” keletkezik).
  - `kérdéses`: az eredeti hely a forrásból nem dönthető el, vagy két hely egyformán valószínű, illetve rossz helyen áll, de információvesztés nélkül.
  - `rossz`: (a) a valódi zárójel törlődött, a hamis megmaradt; (b) a beszúrás az eredetivel ellentétesen változtatja meg, mi esik zárójelen belülre; (c) információvesztés (a ׅ-pár vagy a tükrözött pár egyik tagja vész el).
- Kategória a páratlanság **oka** szerint. A kért ötöt két alosztállyal bontottam, mert ezek gépileg külön kiválogathatók: „szóba ékelt rag” = *héber, ׅ* (BDB: „מֵעונ(ותׅ”, ahol a U+05C5 ׅ a hibásan kódolt záró zárójel) és *görög* (Thayer: „(γός”, „εξ(”, „(ινος”, azaz kötőjel helyett „(”); új: *RTL-tükrözött héber zárójel* („הַ)בּוֺר מִ(ן”).

## Fő leletek

1. **A törlés a gyenge pont (52,5% rossz), a beszúrás elfogadható (17,5%).** A törlések hibája rendszerszintű, két oka van:
   - **Héber „(Xׅ” minta (BDB).** A BDB-szövegben a U+05C5 (ׅ) 282-szer áll, 189-szer „(héber betűk+ׅ” alakban; ez a záró zárójel hibás kódolása (a párja: „(הַ)”, „(ו)” 1 672-szer szabályos). Itt a helyes javítás „ׅ → )” lett volna, ezt az eszköz (egyetlen zárójel beszúrása vagy törlése) nem tudta megtenni. A nyitó törlése az opcionális betűt a szóba olvasztja („מֵעונ(ות)” → „מֵעונותׅ”), így két alakból egy lesz, és ez hamis olvasói tartalom. A mintában 12/12 rossz.
   - **A gate a külső, valódi nyitót jelöli meg.** A `zarojel_hibak` veremalapú: „(A … (B) … C” esetén a hamis belső „(” párosodik, a külső, valódi marad páratlan, és ezt kapja a modell ⟦ ⟧ között. A „torol” akció ezt törli. Két esetben (#25, #36) a modell indoka maga mondja, hogy a *belső* jel a hamis, a gép mégis a kiemeltet törölte. Ez a Thayer-törlések 8/20 rossz ítéletének fő oka.
2. **A Thayer fejléc-rag („(ας, ἡ”, „(ητος, ἡ”) kezelése jó:** 8/8 törlés helyes. Az egyenetlenség ott van, ahol a fejléc-rag nem a sor elején áll (#71: a „(τος” maradt, és a végére „)).)” került).
3. **A BDB paragrafus-alpontjel** (`K^§ 57 b) a)`, `5 a))`) a gate szerint páratlan zárójel, valójában nem az. A beszúrások ezt „((”-vel kozmetikusan párosítják (#41, #44, #52). Ez semleges, de a gate hamis pozitívja.
4. A beszúrások rossz esetei egyediek: a záró egy igehellyel később került (#46, #78), vagy hamis nyitót párosít, és egy egész jelentést zárójelbe tesz (#70, #76). Ezekre nincs megbízható gépi minta.

## Összesítés

### Rétegenként

| réteg | N a sokaságban | minta | rossz | rossz + kérdéses |
|---|---|---|---|---|
| törlés × BDB | 304 | 20 | 13/20 = 65.0% [43.3–81.9] | 14/20 = 70.0% [48.1–85.5] |
| törlés × Thayer | 317 | 20 | 8/20 = 40.0% [21.9–61.3] | 9/20 = 45.0% [25.8–65.8] |
| **törlés összesen** | 621 | 40 | 21/40 = 52.5% [37.5–67.1] | 23/40 = 57.5% [42.2–71.5] |
| beszúrás × BDB | 556 | 24 | 4/24 = 16.7% [6.7–35.9] | 7/24 = 29.2% [14.9–49.2] |
| beszúrás × Thayer | 352 | 16 | 3/16 = 18.8% [6.6–43.0] | 4/16 = 25.0% [10.2–49.5] |
| **beszúrás összesen** | 908 | 40 | 7/40 = 17.5% [8.7–32.0] | 11/40 = 27.5% [16.1–42.8] |
| minta (súlyozatlan) | 1529 | 80 | 28/80 = 35.0% [25.5–45.9] | 34/80 = 42.5% [32.3–53.4] |

Súlyozott becslés a teljes 1 529 sorra (rossz): 31.6% (normál közelítés, 95%: 22.3–40.8%; ≈ 483 sor)

Súlyozott becslés a teljes 1 529 sorra (rossz+kérdéses): 39.6% (normál közelítés, 95%: 29.4–49.8%; ≈ 606 sor)

### Kategóriánként

| kategória | minta | rossz | rossz + kérdéses |
|---|---|---|---|
| igehely/hivatkozás | 23 | 4/23 = 17.4% [7.0–37.1] | 5/23 = 21.7% [9.7–41.9] |
| idézet/beszúrt megjegyzés | 19 | 3/19 = 15.8% [5.5–37.6] | 6/19 = 31.6% [15.4–54.0] |
| szóba ékelt rag (héber, ׅ) | 12 | 12/12 = 100.0% [75.7–100.0] | 12/12 = 100.0% [75.7–100.0] |
| fejléc-rag | 9 | 0/9 = 0.0% [0.0–29.9] | 1/9 = 11.1% [2.0–43.5] |
| szóba ékelt rag (görög) | 8 | 4/8 = 50.0% [21.5–78.5] | 4/8 = 50.0% [21.5–78.5] |
| egyéb | 5 | 2/5 = 40.0% [11.8–76.9] | 2/5 = 40.0% [11.8–76.9] |
| RTL-tükrözött héber zárójel | 4 | 3/4 = 75.0% [30.1–95.4] | 4/4 = 100.0% [51.0–100.0] |


## Javasolt gépi kiválogató szabály

A hely a nyers magyar sorban a `hibas_alak` első előfordulása + az első eltérő karakter (1 504 / 1 529 sor található meg így; 25 sort a későbbi B78-sorok átírtak, ezeket kézzel kell megnézni).

- **R1 — héber ׅ-pár** (BDB): törlésnél a törölt „(” után héber betűk + U+05C5 (`^\([א-ת֑-ׄ׆ׇ]{1,8}ׅ`), vagy a „(” héber betű/pont után és héber betű előtt áll (szó belsejében). Beszúrásnál a beszúrt „)” párja (veremmel számolva) ilyen „(”, kivéve, ha a beszúrt jel közvetlenül a ׅ után áll (ott a javítás jó). **137 sor** (törlés 108, beszúrás 29); a mintában 12 találat, 12 rossz. Javaslat: a sort visszavonni, és helyette „ׅ → )” cserét írni a B78-ba (gépi, 0 USD).
- **R2 — RTL-tükrözött pár** (BDB): törölt „)”, amely héber betű után és héber betű előtt áll, és a szóban nincs előtte „(”; vagy beszúrt „(”, amelynek párja után „) (” + héber következik. **6 sor**; a mintában 3/3 rossz. Javaslat: visszavonni, és kézzel javítani.
- **R3 — külső nyitó törlése** (BDB+Thayer): törölt „(”, amely nem R1, nem betű után áll (nem „εμ(”-féle kötőjel-rag), nem rövid, hehezet nélküli görög végződés + `[,:;]` (fejléc-rag), és utána a következő zárójel szintén „(”, később pedig van „)”. **155 sor** (BDB 68, Thayer 87); a mintában 10 találat, 8 rossz, 2 helyes (#17, #20: az elveszett zárójel törlése ott semleges). Javaslat: kézi vagy modelles újraolvasás az *egész* zárójelszerkezettel; a jó javítás jellemzően a belső, hamis „(” törlése.
- **R1 ∪ R2 ∪ R3 = 298 sor** a 1 529-ből (19,5%). A minta 28 rossz sorából 23-at fog meg (82%); kimarad #29 (szír átírás), #46, #70, #76, #78 (beszúrás rossz helyen). A sorlista a mellette álló `F070_MINTAOLVASAS_megfogott.tsv` (szabály, szótár, Strong, kulcs, típus, hibás, javított).
- Maradék (a mintából becsülve, súlyozatlanul): a szabályon kívüli 55 mintasorból 5 rossz (9,1%, Wilson 95%: 3,9–19,6%), rossz + kérdéses 11 (20,0%). A szabályon kívüli 1 231 sorra ez ≈ 112 rossz sor, főleg beszúrás, gépi minta nélkül.

## A teljes tábla (80 sor)

| # | szotar | strong | kulcs | típus | kategória | ítélet | indok |
|---|---|---|---|---|---|---|---|
| 1 | BDB | H2338 | 4 | törlés | idézet/beszúrt megjegyzés | helyes | a külső etimológiai zárójel a „היט)”-nél zárul, a záró „))” egyike valóban felesleges |
| 2 | BDB | H3971 | 10 | törlés | igehely/hivatkozás | helyes | a „\|\| (קָלוֺן” záró párja elveszett a sor végén; a nyitó törlése semleges |
| 3 | BDB | H6901 | 7 | törlés | idézet/beszúrt megjegyzés | rossz | a valódi nyitó („(bibliai héber (késői)…”) törlődött, a hamis „(l. ott” maradt; a közbevetés a főszövegbe került |
| 4 | BDB | H6361 | 2 | törlés | igehely/hivatkozás | helyes | a „b)a)” paragrafus-alpontjel, nem zárójel; törlése semleges |
| 5 | BDB | H2502 | 15 | törlés | egyéb | helyes | a „Hiph`il imperfectum)” árva záró, a nyitó nem pótolható; törlés semleges |
| 6 | BDB | H4714 | 6 | törlés | szóba ékelt rag (héber, ׅ) | rossz | a „(הׅ” pár: a ׅ a hibásan kódolt záró; a törlés az opcionális betűt a szóba olvasztja |
| 7 | BDB | H2233 | 20 | törlés | szóba ékelt rag (héber, ׅ) | rossz | a „צֶאֱצָא(יך … ׅ” opcionális betű jelölése vész el; a helyes javítás ׅ→) lett volna |
| 8 | BDB | H2891 | 11 | törlés | szóba ékelt rag (héber, ׅ) | rossz | a „מֵעונ(ותׅ” opcionális többes rag jele elvész, egy alak marad két igehelyre |
| 9 | BDB | H3460 | 2 | törlés | szóba ékelt rag (héber, ׅ) | rossz | a „יִשְׁמַעְיָה(וּׅ” két névalakja egy alakká olvad |
| 10 | BDB | H5927 | 33 | törlés | RTL-tükrözött héber zárójel | rossz | a „הַ)בּוֺר מִ(ן” tükrözött pár egyik tagja törlődött, a másik árván maradt |
| 11 | BDB | H5647 | 10 | törlés | szóba ékelt rag (héber, ׅ) | rossz | a „הבעל(יםׅ” opcionális többes rag jele elvész |
| 12 | BDB | H3707 | 9 | törlés | szóba ékelt rag (héber, ׅ) | rossz | a „יד(יוׅ” opcionális rag jele elvész |
| 13 | BDB | H5771 | 4 | törlés | szóba ékelt rag (héber, ׅ) | rossz | a „מְּלִילִי(םׅ” opcionális rag jele elvész |
| 14 | BDB | H1697 | 19 | törlés | szóba ékelt rag (héber, ׅ) | rossz | a „שִׁירָ(הׅ” opcionális rag jele elvész |
| 15 | BDB | H7458 | 3 | törlés | RTL-tükrözött héber zárójel | rossz | a „הָ)ר ׳שְׁנֵי(” tükrözött pár záró tagja törlődött, a nyitó árván maradt |
| 16 | BDB | H4687 | 5 | törlés | RTL-tükrözött héber zárójel | kérdéses | a „צוּה אשׁר)” jobbról-balra fordított héber kifejezésben a zárójel eredeti helye nem dönthető el |
| 17 | BDB | H3816 | 2 | törlés | igehely/hivatkozás | helyes | a „43:4 (\|\| אָדָם” záró párja elveszett; a nyitó törlése semleges |
| 18 | BDB | H5647 | 5 | törlés | szóba ékelt rag (héber, ׅ) | rossz | a „עֹבְדֵ(יׅ” opcionális rag jele elvész |
| 19 | BDB | H6270 | 2 | törlés | szóba ékelt rag (héber, ׅ) | rossz | a „עֲתַלְיָה(וּׅ” két névalakja egy alakká olvad |
| 20 | BDB | H2063 | 14 | törlés | igehely/hivatkozás | helyes | a „(2Krón 1:10” záró párja elveszett; a nyitó törlése semleges |
| 21 | Thayer | G0122 | sz2 | törlés | szóba ékelt rag (görög) | rossz | a valódi „(αἴξ, birtokos eset” nyitó törlődött, a hamis „(γός” (=-γός) maradt nyitóként |
| 22 | Thayer | G0045 | sz2 | törlés | fejléc-rag | helyes | a „(ας, ἡ” csonka szócikkfej nyitója törölve; semleges |
| 23 | Thayer | G4474 | sz3 | törlés | igehely/hivatkozás | rossz | a valódi „(Xenophanes…” nyitó törlődött, a hamis „(Diogenész” maradt; a szerző-hivatkozás a definícióba került |
| 24 | Thayer | G1710 | sz2 | törlés | igehely/hivatkozás | rossz | a valódi „(mint ἔλαιον…” nyitó törlődött, a hamis „(Diogenész” maradt |
| 25 | Thayer | G0932 | sz10 | törlés | idézet/beszúrt megjegyzés | rossz | a modell indoka a belső „(; Dán” jelet mondja feleslegesnek, de a valódi „(Az Ószövetség apokrif…” nyitó törlődött |
| 26 | Thayer | G0168 | sz2 | törlés | fejléc-rag | helyes | a „(ητος, ἡ” csonka szócikkfej nyitója törölve |
| 27 | Thayer | G0041 | sz2 | törlés | fejléc-rag | helyes | a „(ητος, ἡ” csonka szócikkfej nyitója törölve |
| 28 | Thayer | G0489 | sz4 | törlés | idézet/beszúrt megjegyzés | kérdéses | a „(Rajta kívül…” záró párja a végső vagy az „[ET])” utáni is lehet; a törölt végső záró valószínűbben az eredeti |
| 29 | Thayer | G3824 | sz2 | törlés | egyéb | rossz | a páratlanságot a szír átírás „)tDX )MLOB” betűjelei okozzák; a valódi „(ahol a szír…” záró törlődött |
| 30 | Thayer | G0150 | sz2 | törlés | fejléc-rag | helyes | a „(ά, (a αἶσχος…” fejléc-nyitó törölve |
| 31 | Thayer | G4560 | sz3 | törlés | szóba ékelt rag (görög) | rossz | a valódi „(mert a…” nyitó törlődött, a hamis „(ινος” (=-ινος) lett a közbevetés nyitója |
| 32 | Thayer | G0090 | sz2 | törlés | fejléc-rag | helyes | a „(ας, ἡ (a ἀδιάφθορος…” fejléc-nyitó törölve |
| 33 | Thayer | G1722 | sz45 | törlés | szóba ékelt rag (görög) | helyes | az „εμ(” a kötőjel (ἐμ-) maradéka; törlése semleges (a szomszédos „εγγ(”, „ελ(” maradt) |
| 34 | Thayer | G4862 | sz35 | törlés | szóba ékelt rag (görög) | helyes | a „συς(” kötőjel-maradék törölve; semleges |
| 35 | Thayer | G0320 | sz2 | törlés | fejléc-rag | helyes | a „(εως, ἡ” fejléc-nyitó törölve |
| 36 | Thayer | G1843 | sz2 | törlés | szóba ékelt rag (görög) | rossz | a modell indoka az „εξ(” jelet mondja hibásnak, de a valódi „(jelen idő” nyitó törlődött |
| 37 | Thayer | G0101 | sz2 | törlés | fejléc-rag | helyes | a „(ῶ:” fejléc-nyitó törölve |
| 38 | Thayer | G0081 | sz2 | törlés | fejléc-rag | helyes | a „(ητος, ἡ” fejléc-nyitó törölve |
| 39 | Thayer | G4862 | sz21 | törlés | szóba ékelt rag (görög) | helyes | a „συμβ(” kötőjel-maradék törölve; semleges |
| 40 | Thayer | G2198 | sz2 | törlés | szóba ékelt rag (görög) | rossz | a valódi „(így L T…” nyitó törlődött, a hamis „(η(” (=-ῆν) maradt |
| 41 | BDB | H0574 | 3 | beszúrás | igehely/hivatkozás | helyes | a „5))” belső tagja alpontjel; a beszúrt „((” kozmetikai, a hatókör nem változik |
| 42 | BDB | H5341 | 4 | beszúrás | igehely/hivatkozás | helyes | a „(Ges^§ 58, 4 R.)” nyitója helyreállt |
| 43 | BDB | H2898 | 7 | beszúrás | igehely/hivatkozás | helyes | a „(l. I. טוֺב)” záró a sor végén helyreállt |
| 44 | BDB | H5971 | 24 | beszúrás | igehely/hivatkozás | helyes | a „5 a))” alpontjeles hivatkozás; a beszúrás kozmetikai, a hatókör nem változik |
| 45 | BDB | H2129 | 2 | beszúrás | igehely/hivatkozás | helyes | a „(vö. זִיף fent)” pár helyreállt; semleges |
| 46 | BDB | H3759 | 6 | beszúrás | igehely/hivatkozás | rossz | a záró a „3Móz 2:14” után került, így a Lev 2:14 a 2Kir 4:42 „+ לחם שעורים” glosszájába olvad (az eredetiben előtte zár) |
| 47 | BDB | H3027 | 4 | beszúrás | szóba ékelt rag (héber, ׅ) | rossz | a „(וֺׅ” párja a ׅ; a beszúrt záró a 121:5 után az egész igehelysort zárójelbe teszi |
| 48 | BDB | H1089 | 2 | beszúrás | idézet/beszúrt megjegyzés | helyes | az etimológiai közbevetés a „בהל” után zárul, az angol forrás szerint |
| 49 | BDB | H5142 | 4 | beszúrás | igehely/hivatkozás | kérdéses | a nyitó a „קֻת-” elé került, a „M^§ 48 c” kívül maradt; az eredetiben valószínűleg az egész hivatkozás zárójeles |
| 50 | BDB | H6555 | 14 | beszúrás | idézet/beszúrt megjegyzés | helyes | az „(azaz általános…” közbevetés a „de a szöveg kétséges” előtt zárul |
| 51 | BDB | H1913 | 3 | beszúrás | igehely/hivatkozás | helyes | a „(vö. ᵐ5 Ἰεδδουραν, l. We Dr)” nyitója helyreállt |
| 52 | BDB | H2953 | 2 | beszúrás | igehely/hivatkozás | helyes | a „2. b))” belső tagja alpontjel; a beszúrt „((” kozmetikai |
| 53 | BDB | H8128 | 4 | beszúrás | igehely/hivatkozás | helyes | a „(Beisp. 3)” pár semleges, olvasható |
| 54 | BDB | H7167 | 4 | beszúrás | idézet/beszúrt megjegyzés | kérdéses | a záró a „mások)” után került; az eredeti valószínűleg a „ruhákkal” után zár, de a 13:31 helye így is olvasható |
| 55 | BDB | H4975 | 4 | beszúrás | igehely/hivatkozás | helyes | a „(אסר על, חגר 2Sám 20:8; Neh 4:12)” közbevetés helyesen zárul |
| 56 | BDB | H8588 | 4 | beszúrás | idézet/beszúrt megjegyzés | helyes | az „(olvasva … We Now.)” a sor végén zárul |
| 57 | BDB | H2991 | 2 | beszúrás | igehely/hivatkozás | helyes | a „(ᵐ5^L … l. Di;)” zárul; a pontosvessző utáni hely kozmetikai |
| 58 | BDB | H1761 | 2 | beszúrás | idézet/beszúrt megjegyzés | helyes | az „(így AE…” közbevetés a „Saad” előtt zárul, az eredeti szerint |
| 59 | BDB | H1640 | 2 | beszúrás | RTL-tükrözött héber zárójel | rossz | a „קִישׁוֺן) (נַחַל” tükrözött pár; a beszúrt nyitó a „גְּרָפָם” szót csoportosítja rosszul |
| 60 | BDB | H3508 | 2 | beszúrás | idézet/beszúrt megjegyzés | kérdéses | a „GFM (Dec. 28, 1899, magánúton…” záró helye bizonytalan; az egész állítás zárójelbe került |
| 61 | BDB | H2102 | 6 | beszúrás | igehely/hivatkozás | helyes | az „(5Móz 1:43)” nyitója helyreállt |
| 62 | BDB | H1248 | 2 | beszúrás | szóba ékelt rag (héber, ׅ) | rossz | a „(מוֺסָרוֺׅ” párja a ׅ; a beszúrt záró a fordítást is zárójelbe vonja |
| 63 | BDB | H7622 | 3 | beszúrás | idézet/beszúrt megjegyzés | helyes | a „(vagy foglyokul)” zárul, az eredeti szerint |
| 64 | BDB | H0702 | 5 | beszúrás | idézet/beszúrt megjegyzés | helyes | az „(azaz רגלים = négykézláb)” zárul az igehelyek előtt |
| 65 | Thayer | G0165 | sz6 | beszúrás | igehely/hivatkozás | helyes | a „Zsid 1:8 (a Zsolt 44:7-ből … stb.))” zárul a következő kifejezés előtt |
| 66 | Thayer | G1744 | sz5 | beszúrás | idézet/beszúrt megjegyzés | helyes | a „(δυεῖν ἀλκήν, Homérosz…)” párhuzam önálló zárójelbe kerül; semleges |
| 67 | Thayer | G1344 | sz7 | beszúrás | igehely/hivatkozás | helyes | az „(angol fordítás…)” zárul a „különösen” előtt |
| 68 | Thayer | G1465 | sz2 | beszúrás | egyéb | helyes | a szenvedő alakok felsorolása a jelentés előtt zárul |
| 69 | Thayer | G0526 | sz2 | beszúrás | idézet/beszúrt megjegyzés | helyes | a beszúrt záró a hamis belső nyitót párosítja; kozmetikai „))” |
| 70 | Thayer | G1484 | sz6 | beszúrás | egyéb | rossz | a „(τά ἔθνη” nyitó hamis; a beszúrt záró az egész 4. jelentést zárójelbe teszi |
| 71 | Thayer | G0157 | sz4 | beszúrás | fejléc-rag | kérdéses | a páratlanságot a sorkezdő „(τος” fejléc-rag okozza; a beszúrt záró a végén „)).)” zajt ad, a fejléc maradt |
| 72 | Thayer | G0153 | sz5 | beszúrás | idézet/beszúrt megjegyzés | helyes | a „(Vesd össze…” a végén zárul; kozmetikai „))” |
| 73 | Thayer | G4788 | sz3 | beszúrás | szóba ékelt rag (görög) | helyes | a hamis „συν(” miatt „))” keletkezik, a közbevetés hatóköre nem változik |
| 74 | Thayer | G3319 | sz2 | beszúrás | igehely/hivatkozás | helyes | az „(1.)” semleges |
| 75 | Thayer | G0554 | sz4 | beszúrás | idézet/beszúrt megjegyzés | helyes | a „(Josephus … τήν)” a sor végén zárul |
| 76 | Thayer | G0166 | sz5 | beszúrás | idézet/beszúrt megjegyzés | rossz | a külső Philón-közbevetés a belső után azonnal zárul; a „következők figyelemre méltók” lista kikerül belőle |
| 77 | Thayer | G3809 | sz6 | beszúrás | idézet/beszúrt megjegyzés | helyes | a „(vö. (Platón) …)” a sor végén zárul |
| 78 | Thayer | G1519 | sz31 | beszúrás | igehely/hivatkozás | rossz | a „(mások, αὐτόν l. αὑτοῦ” az eredetiben az igehely előtt zárul; így a Kol 1:20 a változat-megjegyzésbe kerül |
| 79 | Thayer | G0191 | sz2 | beszúrás | egyéb | helyes | a szenvedő alakok felsorolása a „(Homérosztól kezdve)” előtt zárul |
| 80 | Thayer | G1137 | sz3 | beszúrás | idézet/beszúrt megjegyzés | helyes | a „(פִּנָּה רֹאשׁ …)” idézet a következő kifejezés előtt zárul |
