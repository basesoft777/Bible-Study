KÜLSŐ VÉLEMÉNY (Codex, programozás) | 1. lépés: gpt-6.1-sol; 2. lépés: gpt-6.1-sol; 3. lépés: gpt-6.1-sol; forrás mindháromnál=a szakmai főmenet spawn_agent model="gpt-6.1-sol" paramétere + functions.list_agent_models elérhetőségi lista | 4. lépés első és javított párra indított vakbírálója: gpt-5.6-luna; forrás=egyenként spawn_agent model="gpt-5.6-luna", fork_turns="none" | a versszöveges felülvizsgálat főmenete: gpt-6.1-sol, ugyanazon forrás; a hajtatnak kifogást a szülői ellenőrzés jelezte | commit=2ce83781cb75d87420e1b38ba2afd8fa15aa4765 | ts=2026-12-17

# Károli-szótövező, 5. kör — végleges kódjavaslat és mérés

**A végleges jelölt teljesítette a kapukat:** teljes számláló **1 381 → 1 004**, szótövezőtesztek **108/108**, számlálótesztek **53/53**, független pontosság **82/113 → 84/113**. A **385** változott sorból nincs feloldatlan lehetséges romlás. A diff csak az ötödik kör új részét tartalmazza; a repó követett forrása és táblája változatlan. Commit és push nem történt.

## 1. Alapállapot

A mai HEAD `eszkozok`, `adat`, `konkordancia` állományait és a szükséges követett naplófüggőségeket repón kívüli, tartós TEMP-másolatra állítottam elő. Sorrendben alkalmaztam a négy megadott végleges előzménydiffet, a v1/v2 változatok nélkül. Mindegyik `git apply --no-index --check --whitespace=error` ellenőrzése sikeres volt. A generátor **66 824** sort adott.

| Mérés | Négy diff utáni alap | Végleges ötödik kör |
|---|---:|---:|
| `KAROLI-SZOTARI-ALAK --teljes` | 1 381 | 1 004 |
| Szótövezőtesztek | 76/76 | 108/108 |
| Számlálótesztek | 53/53 | 53/53 |
| `meres.py --fuggetlen`, minden sor | 82/113 | 84/113 |
| Ugyanez a K tábla nélkül | 62/93 | 64/93 |
| Ugyanez a fejlesztés közben látott alakok nélkül | 61/90 | 63/90 |
| Motívumszavak számlálója, végső rekonstrukció | — | 0 |

Az alapkapu teljesült. Python 3.14.7, Windows, simplemma nélkül; `PYTHONDONTWRITEBYTECODE=1`, UTF-8 kimenet. Az alap hibrid.py SHA256-ja `9f2ea00f7c99de46f3195539b30906808a38a7ad2cc77a5d2da177db97d726d8`, egyezik a negyedik kör végleges összesítőjével. A számlálóteszt egy első, hiányos adatmásolaton két FileNotFoundError-t adott; a `naplok/FORDITAS_P4_ellenoriz.py` változatlan HEAD-függőség pótlása utáni teljes futás 53/53. Ez másolati hiány volt, nem szakmai kapuhiba.

Az első sandbox-TEMP a parancs végével eltűnt, és a git egy külső ősmappa `.git` bejegyzését kereste. A tartós TEMP-útvonal és explicit subprocess-cwd/env használatával a másolatot újraépítettem. Ez a sikertelen előkészítés nem érintette a repó forrásait, és nem számított alapmérésnek.

## 2. A -nak/-nek maradék okai

A végleges negyedik kör maradéklistájából, az eredeti sorrendet megtartva, `random.Random(20261217)` választott **40 igei és 20 köznévi** sort. A tőjelölt a korábbi családlista nyelvi jelöltje; ez önmagában nem tőigazolás. Az önálló lexikonalakot vagy a bemenettől különböző legalább két ragozott alakot a változatlan Károli-korpusz adja.

| Család és ok | Minta | Becsült darab a teljes családban | Közelítő 95%-os Wilson-sáv, darab |
|---|---:|---:|---:|
| Igei: másik igeragozási típus / hiányzó igei felismerés | 7/40 | 80,5 / 460 | 40,2–147,0 |
| Igei: a tő nem igazolható | 31/40 | 356,5 / 460 | 287,5–403,4 |
| Igei: számlálói álpozitív | 0/40 | 0 / 460 | 0–40,3 |
| Igei: egyéb, téves névszói ütközésvédelem | 2/40 | 23,0 / 460 | 6,4–75,9 |
| Köznévi: másik igeragozási típus | 0/20 | 0 / 177 | 0–28,5 |
| Köznévi: a tő nem igazolható | 9/20 | 79,7 / 177 | 45,7–116,5 |
| Köznévi: számlálói álpozitív | 0/20 | 0 / 177 | 0–28,5 |
| Köznévi: egyéb, tő-/toldaléksor-hiány vagy normalizálás utáni kilépés | 11/20 | 97,4 / 177 | 60,6–131,3 |

A minta kicsi; a becslések extrapolációk, nem a teljes család kézi minősítései. A Wilson-sávok közelítő binomiális mintabizonytalanságot jeleznek; nem foglalják magukba a heurisztikus tőigazolás vagy a nyelvi besorolás bizonytalanságát. A nulla megfigyelt álpozitív nem bizonyít teljes hiányt.

A két legnagyobb **javítható részokcsoport**:

1. Hiányos igei/névszói tő- és toldalékfelismerés, valamint téves névszói ütközésvédelem: **15/60** (7 másik igei típus, 2 blokkolt ismert igető, 6 névszói tő-/toldalékhiány). Családonkénti súlyozással kb. **156,6** sorra becsülhető. Példák: `kipusztítsanak`, `megfoszszanak`, `virradának`, `lankadnak`, `húgaitoknak`, `ajándékitoknak`.
2. A helyesírási normalizálás utáni korai kilépés: **5/20** a köznévi mintában, kb. **44,3/177** sor. A `cziterának`, `tornáczának`, `pánczélnak`, `utczáinak`, `tömlöcznek` a korábbi pótszabály előtt kiesett, mert a részben normalizált alak már eltért az inputtól.

A `virradának` és `lankadnak` töve már benne volt a korábbi igei tőjegyzékben; náluk a névszói ütközésvédő okozta a kihagyást. Ezért a végleges TSV-ben „egyeb” a kategóriájuk, nem új igeragozási típus. A `megfoszszanak` ismert igető régies felszólító változata, amelyet a régi végződéslista nem képezett.

A mintában **40/60** sorhoz nem volt elég biztonságos tőigazolás. Például `bámulnak → bámul` mellett csak `bámuljatok` van: ez egy másik alak, nem kettő. Az ilyen sor változatlan maradt. Ez korpuszbeli bizonyítékhiányt jelent, nem állítja, hogy a nyelvi lemma nem létezik.

A fő kimenet a [soronkénti oklista](KULSO_CODEX_karoli_5kor_2_okok_2026-12-17.tsv); minden sorban szerepel a családi mintaszám és becslés is. Az [összesített becsléstábla](KULSO_CODEX_karoli_5kor_2_okbecsles_2026-12-17.tsv) a sávokat is tartalmazza. Számlálószűkítés nem készült: a mintában erre nem volt igazolt ok.

## 3. Javítás és részkapuk

Az új szabály a korábbi elemzés után csak változatlan vagy pusztán helyesírásilag normalizált, célragos alakot vizsgál. A korábbi tényleges tövezés, K-tábla és kivétel védett; több érvényes lemmajelöltnél nincs új döntés. A tőjelölt-jegyzék a korábbi családfelmérés lemmáiból származik, a ragozott bemenetet általános toldalékfelismerés bontja. Nincs soronkénti bemenet→lemma kivételtábla.

Minden új párt önálló lexikonalak vagy legalább két másik, különböző ragozott korpuszalak igazol. Az input és puszta helyesírási változata nem bizonyíték; ugyanazon szó gyakorisága nem két alak; az önálló -i képzős melléknév sem bizonyít ragozást. A névi lexikon nagybetűs kulcsait külön, kisbetűre leképezett névi index kezeli. Az igazolás változatlan szóalakokból dolgozik, nem a frissen előállított lemmák visszaolvasásából.

A -nak/-nek kiegészítés kezeli a jelölt-tőjegyzék hiányait, a birtokos többes -itok/-aitok és a csupasz -k sorokat, az -é kérdő toldalékot, az ikes és régies múltú igealakokat, valamint a felszólító mód megfelelő tőváltozatait. A névszói védelem helyett itt egyértelmű, külön igazolt tőjelölt dönt.

A -tól/-től és -ról/-ről az egyenes, nyúló, birtokos és többes névszói/névi magot bontja. A -hoz/-hez/-höz a mély/magas és az ajakkerekítéses döntést külön kezeli: például `malomkőhöz`, de `szérűjéhez`. A végső é/i a kerekítésnél számít. A hangrendi heurisztika konzervatív, nem teljes magyar morfológiai szótár; a különleges, nem lefedett paradigma változatlan maradhat.

Az alábbiak a **végleges szigorított bizonyítékszabállyal újramért** részkapuk. A változásszám az előző részhez képest értendő.

| Rész | Teljes számláló előtte → utána | Változott sor | Céljavítás | Verssel igazolt mellékjavítás | Feloldatlan romlás | Rész végén futó tesztek | meres.py |
|---|---:|---:|---:|---:|---:|---:|---:|
| -nak/-nek, a két javítható okcsoport | 1 381 → 1 184 | 203 | 197 | 6 | 0 | 88/88 | 84/113 |
| -tól/-től | 1 184 → 1 108 | 77 | 76 | 1 | 0 | 94/94 | 84/113 |
| -hoz/-hez/-höz | 1 108 → 1 045 | 63 | 63 | 0 | 0 | 102/102 | 84/113 |
| -ról/-ről | 1 045 → 1 004 | 42 | 41 | 1 | 0 | 108/108 | 84/113 |
| Összesen | 1 381 → 1 004 | 385 | 377 | 8 | 0 | 108/108 | 84/113 |

A változások és a számlálócsökkenés különbsége pontosan a nyolc, rövid bemenetű mellékjavítás: ezeket a számláló eredeti, változatlan `len(alak)>5` feltétele nem mérte. A számlálóteszt a végleges forráson és a külön rekonstrukción is **53/53**.

A két -nak/-nek okcsoportra 6–6, a három új esetragcsoportra további 6–6 próba, valamint 2 bizonyíték-/illeszkedésvédő próba készült: **32 új teszt**. A korábbi 76 mind zöld. A negatív próbák a nyilvános `to()` eredményét is védik, például `szövétnek`, `dölyfösnek`, `bámulnak`, `mentől`, `előttől`, `attól`, `alkotótól`, `éhez`, `fölhoz`, `erről`, `messziről`, `tanítóról`, `belülről`. A hibás illeszkedésű szintetikus párok és a sajátalak/-i-képzős ál-bizonyíték külön tesztet kaptak.

### Sorösszevetés és a bizonyíték korlátja

Mind a **66 824 sor mind a nyolc oszlopát** összevetettem az alapállapottal. A szotari_alak és szotari_alak_mai 385 sorban, a modszer 312-ben, a szabaly_forras 357-ben változott; más oszlop nem változott. A [végső változáslista](KULSO_CODEX_karoli_5kor_3_vegso_valtozasok_2026-12-17.tsv) soronként rögzíti a régi/új lemmát, a részt és a minősítés okát.

A [tőbizonyíték-tábla](KULSO_CODEX_karoli_5kor_tobizonyitek_2026-12-17.tsv) mind a **385** változást tartalmazza: **251** önálló lexikonalakkal, **134** legalább két másik ragozott alakkal igazolt. A bizonyítékokat a kért tábla `alak` oszlopával külön visszaellenőriztem, és a tényleges korpuszbeli nagybetűs írásmódot is megőriztem.

A formai paradigmaegyezés önmagában nyelvileg tévedhet. A tételes felülvizsgálat két hibás korábbi célalakot korrigált:

- `előttől → előt`: a `tegnap előttől fogva` (2Móz 4:10) nem igazol egy „előt” névszói lemmát. Az `előtt` és `előtökbe` formai jelöltek sem ennek a paradigmája. A nem létező tőjelölt kikerült, az `előttől` változatlan maradt, külön negatív teszttel. Az [elutasítás teljes verse és indoka](KULSO_CODEX_karoli_5kor_elutasitott_tojelolt_2026-12-17.tsv) megmaradt.
- `hajtatnak → hajtat`: Jak 3:4 szerint a hajókat a szelek hajtják; ez passzív. A végleges lemma **hajtatik**, amely önálló lexikonalak, például 2Móz 9:19-ben is szerepel. A szülői ellenőrzés kifogását elfogadtam és teszteltem.

A nyolc listán kívüli mellékjavítás: `adnak → ad`, `ebnek → eb`, `esnek → esik`, `főnek → fő`, `ásnak → ás`, `égnek → ég`, `évtől → év`, `újról → új`. A [teljes verslista](KULSO_CODEX_karoli_5kor_mellekhatas_versek_2026-12-17.tsv) mind a 102 alak–vers hozzárendelést megőrzi. Példák: `főnek` 1Krón 26:10, `évtől` Bír 10:8, `újról` Zsid 8:13. Mind helyes lemma.

A végső **feloldatlan lehetséges romlás 0/385 = 0%**. Ez a konkrét változások minősítése, nem statisztikai felső hibakorlát. Egy teljes részt sem hagytam ki; az igazolatlan vagy nem lefedett alakokat változatlanul hagytam. A köztes 1 106/1 049/1 008 értékek előzetes szabályváltozathoz tartoztak; az átadandó jelölt számai kizárólag a fenti, újramért 1 184/1 108/1 045/1 004 értékek.

## 4. Független vakellenőrzés

Az első **gpt-5.6-luna**, `fork_turns="none"` ág csak sorszámot, bemeneti alakot és szótári alakot kapott. Nem kapott verset, családot, régi lemmát, elvárt ítéletet vagy mérési eredményt. A `random.Random(2026121705)` mintája: **60 arányos céljavítás** (31 -nak/-nek, 12 -tól/-től, 10 -hoz/-hez/-höz, 7 -ról/-ről), valamint a **8** listán kívüli mellékhatássor, összekeverve. Számlálóból kizárt álpozitív nem volt, ezért abból nem készült tízes minta.

Az eredeti Luna-eredmény **68 helyes, 0 hibás, 0 nem eldönthető**. Ezt változatlanul megőriztem a [nyers ítélettáblában](KULSO_CODEX_karoli_5kor_4_luna_nyers_2026-12-17.tsv). A vakbíráló nem emelt kifogást; a szülői versszöveges ellenőrzés viszont a `hajtatnak → hajtat` párt hibásnak találta, és ez a kifogás megalapozott volt.

A végleges `hajtatnak → hajtatik` párt egy **friss**, szintén `gpt-5.6-luna`, `fork_turns="none"` ág kapta, kizárólag ezzel az egy alakpárral. Ítélete: **helyes**, „régies passzív ragozás”. A javított pár [külön nyers ítélete](KULSO_CODEX_karoli_5kor_4_luna_javitott_nyers_2026-12-17.tsv) is megmaradt.

A [kért ellenőrző TSV](KULSO_CODEX_karoli_5kor_4_ellenorzes_2026-12-17.tsv) mind a 68 sort, az eredeti és végleges párt, az eredeti Luna-ítéletet, a javított pár friss vakítéletét, a helyi döntést és a felülvizsgálati verset tartalmazza. A végleges táblával **67 eredeti pár változatlan**, az egyetlen javított a hajtatnak. A végleges 68 mintapár helyi minősítése helyes; az eredeti Luna 68/68 eredménye ettől elkülönítve szerepel. Összesen 69 vakítélet született 68 különböző bemenetre.

## Nem igazolható tövek

A [teljes lista](KULSO_CODEX_karoli_5kor_nem_igazolhato_tovek_2026-12-17.tsv) **633** maradó szóalak/tőjelölt párt tartalmaz a -nak/-nek és az új esetragok családjaiból. A szám szóalakpárt jelent, nem különböző lemmát. Ide tartoznak a ritka, önálló alak nélküli és kettőnél kevesebb másik ragozott alakkal rendelkező jelöltek, valamint a külön elutasított `előt` áltő. Példák: `bámulnak → bámul` (csak bámuljatok), `megöröködének → megöröködik`, `kenegetőznek → kenegetőzik`, `templomperselynek → templompersely`. Nem vágtam bizonyíték nélkül.

További **199** maradó jelöltnek van a vizsgált korpuszban formai tőigazolása, de a végső szabály jelöltkészlete, összetett toldaléksora, tőváltása, névmási szerkezete vagy korábbi elemzésvédelme nem engedi az új javítást. Ezek a [külön maradéklistában](KULSO_CODEX_karoli_5kor_igazolt_de_maradt_2026-12-17.tsv) állnak. Ez nem 199 automatikusan vállalható javítás: a nyelvi lemma és a bizonyító alakok paradigmaazonosságát még ellenőrizni kell, ahogyan az elutasított előt esete mutatja.

## 5. Maradék és következő kör

A teljes **1 004** találatot a [soronkénti maradék](KULSO_CODEX_karoli_5kor_maradek_2026-12-17.tsv), családi összegzését a [családtábla](KULSO_CODEX_karoli_5kor_maradek_csaladok_2026-12-17.tsv) tartalmazza. A családbesorolás a negyedik kör rögzített címkéit őrzi; nem új nyelvi ítélet. Új számlálói találat nem keletkezett: a végső maradék az alaplista részhalmaza.

| Család | Darab |
|---|---:|
| igei tő -nak/-nek | 348 |
| köznévi tő -nak/-nek | 99 |
| képzett névszó -nak/-nek | 94 |
| bizonytalan tő -nak/-nek | 71 |
| tulajdonnév -tól/-től | 64 |
| bizonytalan tő -ban/-ben | 55 |
| köznévi tő -ban/-ben | 38 |
| bizonytalan tő -tól/-től | 25 |
| köznévi tő -hoz/-hez/-höz | 25 |
| köznévi tő -tól/-től | 24 |
| álpozitív | 18 |
| köznévi tő -ról/-ről | 18 |
| tulajdonnév -ban/-ben | 16 |
| tulajdonnév -hoz/-hez/-höz | 16 |
| bizonytalan tő -ról/-ről | 12 |
| köznévi tő -val/-vel | 12 |
| tulajdonnév -nak/-nek | 11 |
| egyéb | 11 |
| bizonytalan tő más végződés | 8 |
| bizonytalan tő -hoz/-hez/-höz | 7 |
| tulajdonnév -val/-vel | 5 |
| névmás -nak/-nek | 5 |
| tulajdonnév -ról/-ről | 4 |
| számnév -nak/-nek | 4 |
| bizonytalan tő -val/-vel | 3 |
| tőváltó -ban/-ben | 3 |
| képzett névszó -ban/-ben | 3 |
| képzett névszó -hoz/-hez/-höz | 2 |
| képzett névszó -tól/-től | 2 |
| melléknév -nak/-nek | 1 |

**Megéri egy szűk, célzott 6. kör.** Elsőként a 199 formai bizonyítékkal rendelkező maradékot érdemes nyelvileg szétválasztani, majd a régies birtokos sorokat, felszólító tőváltásokat és névmási szerkezeteket javítani. A 348 igei -nak/-nek és 64 névi -tól/-től maradék jelentős része ritka vagy igazolatlan; ezekre az igazolási küszöb általános gyengítése nem indokolt. A 633 bizonyítékhiányos jelöltben a következő hasznos munka célzott lexikoni/korpuszos igazolás, nem pusztán újabb raglevágás. A korábbról megmaradt 18 álpozitív külön, ellenpróbás számlálófeladat lehet.

## Átadás és reprodukció

A [végleges diff](KULSO_CODEX_karoli_5kor_2026-12-17.diff) a négy előzménydiff utáni különbség. Csak `eszkozok/szoto/hibrid.py` és `eszkozok/szoto/teszt_hibrid_szotari_alak.py` változik benne; a számláló és a repó táblája nem. SHA256: `b6d686860ee1328f82bf60ea0e4a95529d1ec33aec19bab117e0ca9f159f012f`. A végső hibrid.py SHA256-ja: `b4321e61ef59ad4e6a00f09549e7ce6fce872ec3636f80a5dbad96718ca8033e`.

Külön külső másolatban újra HEAD-re állítottam mind a négy érintett forrást, és sorrendben alkalmaztam mind az **öt** diffet, mindegyikre előzetes whitespace/error ellenőrzéssel. A négy végső forrás bájtra egyezik a mérési példánnyal. A generátor, a **108/108**, **53/53**, **1 004**, **0** motívum és **84/113** eredmény ezen a rekonstrukción is megismétlődött. A két tábla mind a **66 824×8** adatcellája egyezik. A kommentektől megtisztított, fejlécet és adatokat tartalmazó normalizált tábla SHA256-ja: `e9d3551225774bdde800c49fc0cbfa0f279321ac7162eaac031491436946a563`.

A reprodukciós szkript és a mérési naplók `KULSO_CODEX_karoli_5kor_rekonstrukcio_*` néven megmaradtak. A végleges részkapu-naplók a `KULSO_CODEX_karoli_5kor_vegleges_{nak,tol,hoz,rol}_*` fájlok. A tartós külső munkamásolat útja a `KULSO_CODEX_karoli_5kor_munkaut_2026-12-17.txt` fájlban áll. A dokumentáció folytatásakor a kész szakmai kódhoz már nem nyúltam; a végső hash és a rekonstrukció egyezése változatlan.

A követett repófájlok státusza az eleve módosított két naplóra korlátozódik. Lenyomatuk változatlan: HAMART `5cc79739ebcf7f4125bbd0995b16aa8231de2547e898dc715ea75f1d70c4eae5`, ISTENTISZT `1dbb5b6fc016357b71d1e28bf7a803555ea557ab97b1c037189a8d99957afcda`. Az új repófájlok csak a naplok alatt jöttek létre. Más kérdésfájlt nem kezdtem el; commit, push, ágváltás és worktree-létrehozás nem történt.

Elszámolt munkaszakaszok, faliórával:

- Első menet: **07:38:33–08:02:01 UTC**, **23 perc 28 másodperc**. Az induló idő a cél létrejöttének pontos időbélyege; a modellindítás külön, másodpercpontos ideje nem áll rendelkezésre.
- Dokumentációs lezárás: **13:15:34–13:20:18 UTC**, **4 perc 44 másodperc**.
- Összesen: **28 perc 12 másodperc** munkavégzési falióra-idő. A 08:02:01–13:15:34 közötti több mint ötórás szünet nincs benne. A Luna-ágak ideje átfedett a főmenettel; külön aktív modellidő vagy számlázási adat nincs.
