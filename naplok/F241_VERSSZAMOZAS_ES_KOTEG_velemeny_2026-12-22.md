# Vélemény a versszámozásról és a kötegelt írás csomagjáról

*A tervező (Claude Opus 5.6, `claude-opus-5-6`), 2026-12-22, 20 óra után. Alap: origin/main `46148146e`. Csak olvastam.*

**Mehet, kisebb csomaggal:** két új sor (KI23.12, KI23.13) és nyolc módosuló task. A korábban javasolt előkészítő task (LSJ, LXX, KH) kimarad. A kritikus lánc a versszámozással együtt is rövidül: 21 taskról 20-ra.

**Két figyelmeztetés**
1. **A hiányzó számokat ne töltsétek ki gépiesen a Maculából.** Annak Károli-oszlopa részben ebből a hiányos táblából készült (`macula_kk.py`), ezért magában nem független tanú. A kitöltésből legalább 16 sor hibás lenne.
2. **A gyorsabb átfutás és a hibás lista korai felismerése közül az elsőt alig, a másodikat a csomag nem adja.** Az utóbbit az előző válaszomban én is túloztam.

# A) Versszámozás

## 1. Hová kerüljön?
**A KI23.9 elé, a KI22.2 és a KI23.2 mellé, párhuzamosan.** A KI23.5 és a KI24.2 így már a jó táblát kapja.
- A SECE-próbalánchoz nem kell, ne várjon rá.
- **A KI22.2 se várjon rá,** de a hamis „jó” most javítandó: ha ószövetségi versnél az `igehely_mt` üres, a mérő „nem mérhető”-t adjon.
- A táblát tesztek nélkül 54 szkript említi, a héber számot tartalmazó oszlopot 21.
- A BDB-hivatkozások Károli-számai ma többnyire jók, mert más úton, a TAHOT-on át készülnek. A hiány főleg a mérőt, a párhuzamos helyeket és a lap héber számait érinti.
- Lapbemenet, ezért a gyűjtőágon a helye.

## 2. Mit fed le?
A saját mérésem 919 hiányzó vagy eltérő sort ad; a te 884-ed más számlálás. 874 közülük az N-F146a felmérésében is benne van.

| Tétel | Kiadás előtt | Kimarad, okkal |
|---|---|---|
| N-F146a | igen | – |
| N-F85a, Ézs 9:1–19 | **igen: 19 kitöltött, de egy verssel elcsúszott sor**, a 884 között nincs benne | – |
| N-F120a | a 4Móz 13 és a 9 hiányzó sor | – |
| N-F117d | az öt sor a kilencből | – |
| N-F99e | az 1Krón 12 táblasorai (36) | az 5Móz 5 és az 1Krón 12 maradék BDB-hivatkozásai: nem a tábla hiánya okozza |
| N-F120b | nem | a BSB újragenerálása és a TAHOT-tokenek szétvágása külön munka |

A 21 224 üres ószövetségi sorból 20 326 helyesen üres: ott a héber szám azonos, legalább egy tanú igazolja. Ezt a SEMA mondja ki, különben az „üres” továbbra is kétértelmű.

## 3. A JOHD-adat
**Leválasztható.** A Károli–Strong szkriptek csak az `igehely_kjv` oszlopot olvassák, a javítás a meglévő sorokban csak az `igehely_mt`-t írja.
- Őr: az `adat/karoli_strong/` és a `nyilt_karoli_strong/` hash-e változatlan, a meglévő sorok `igehely_kjv` oszlopa is.
- A 9 új sor a kész adatot nem érinti, de a Károli–Strong szkripteket a beküldésig nem szabad újrafuttatni.

## 4. Két tanú
Mindkettő a vers szavait hasonlítja a Macula héber verséhez: **a KJV Strong-szavai** és **a TAHOT**. Ellenpróba a már kitöltött, eltérő sorokon: a KJV-tanú 264-ből 261-et igazolt, 3-at nem döntött el, tévedés 0.

| Eredmény | Sor | Ki dönt |
|---|---|---|
| Mindkét tanú az új számot igazolja | **862 + az Ézs 9 19 sora** | gép |
| Mindkettő a mait igazolja | 16 (köztük Ézs 64) | gép: nem írunk |
| Csak az egyik dönt | 6, és a 9 hiányzó sor | ítélet |
| Egyik sem dönt, vagy csak a mait támogatja | 26, ebből 21 a Hós 2 | ítélet |
| Azonosnak vett, de egyik tanú sem igazolja | 20 (19 a Prédikátorban) | ítélet |

Ítéletre tehát 61 sor marad. Hogy a Károli tényleg azt a verset hozza, azt ezeknél a `Karoli_1908.tsv` szövegéből kell megnézni.

**A közös beolvasztó erre nem jó:** üres cellát nem tud kitölteni, és a KJV nincs a tanújegyzékében. A meglévő `versmegf_javitas.py` való rá, amely ellenőrzi, hogy más sor nem változott.

## 5. Lapok és próza

| Cikk | Motívumvers az érintettek közt | Jóváhagyott próza | Érintett vers a kiadott lapon |
|---|---|---|---|
| HAMART-001 | 0 | 0 | 25 |
| ISTENTISZT-001 | 0 | 0 | 5 |
| ANTROP-001; TEREMT-001 | 0 | 0 | 9; 1 |
| ALVIL-001 | Préd 9:12 | Préd 9:12 | 3 |
| HODIT-001, MENNY-001 | 4Móz 13:34 | – | – |

A Károli-számok nem változnak, csak a mellettük álló héber számok. Hány helyen látszik ez a lapon, nem mértem; a láncvégi próba adja meg.

# B) A kötegelt írás
**(1) Az (a) érv így nem igaz.** A beolvasztó alapból próbaüzemben fut, tehát ma is az írás előtt jelez. A lista önmagában nem mutat többet. Két dolog hasznos belőle, tervmódosítás nélkül is: a próbát korábban lefuttatni (így derült ki az LSJ elakadása), és a listát emberi szemmel átnézni, mert a kapu a csere értelmét nem vizsgálja.

**(2) A (b) igaz, de átfutást nem hoz.** A KI23.10 ma éjjel indulhat, a KI23.4 viszont a KI23.3-ra vár. Haszna: üres időben készül, és marad idő, ha elhúzódik. Újrakészítés kockázata kicsi, két feltétellel:
- csak a legfeljebb 286 tartalmi tételt ítélje meg; a 3866 alaki csere besorolása a D59 kódja után jön;
- a cella hash-ét maga írja a listába, ehhez a KI23.12 nem kell.

**(3) A legkisebb csomag**

| Elem | Haszon | Ár | Kell? |
|---|---|---|---|
| KI23.11 előrehozása | **a teljes mérhető nyereség: egy task, kb. 1,4 óra** | mezőmódosítás | igen |
| KI23.10 lazítása | az éjszaka kihasználása | mezőmódosítás | igen |
| KI23.12, visszavonás és hash | nem gyorsít; nélküle a KI23.4 után a KI23.9 sora nem vonható vissza | egy kódtask, a kritikus láncon kívül | **igen, biztonságból** |
| Külön LSJ–LXX–KH előkészítés | kevés | egy kódtask | nem; a KI23.3 első lépése |

**(4) A versszámozás hatása:** a Thayer-diagnózisnak nem kell megvárnia. A Thayernek 181 hivatkozása esik érintett versre, de ezeket a KI23.4 újraszámolja, és az már a javított táblát kapja.

**A szerkesztő elé viendő, változatlanul:** az LSJ 292 szócikkének egyetlen tanúja a Perseus, a tábla saját forrása. Visszaállítható-e belőle kivételként? A KI23.3 előtt kell a válasz.

# C) Beírható sorok, egy lista
A versszámozás új azonosítót kap (KI23.13), mert a KU15 lépés a kiadás utánra van kötve. A KU15.1 a maradéké.
```
241	KI23.12	A beolvasztó pótlása: visszavonás akkor is, ha későbbi lánc írta ugyanazt a táblát; a forráscella hash-e a csere-listában, külön elavult kóddal.	Egy korábbi lánc sora több napló után is visszavonható; elavult sor nem íródik be, a többi igen; tesztekkel.	nyitott		gazda	sonnet/high	Meglévő eszköz bővítése.	python eszkozok/beolvaszto/teszt_beolvaszto.py	eszkozok/beolvaszto/	KI23.1	201k:KU11	-	gazda	-
241	KI23.13	Versszámozás a kiadás előtt: a hiányzó vagy elcsúszott héber versszámok két szövegtanúval (KJV-Strong, TAHOT) a Macula héber verséhez mérve; a 9 hiányzó sor.	Két tanúval igazolt 881 sor beírva; 61 sor tételes ítélettel, a nem eldönthető név szerint nyitott; minden üres sor igazoltan azonos; a meglévő igehely_kjv és a Károli–Strong adat hash-e változatlan.	nyitott		gazda	opus/high	Számozási rendek közti döntés, meglévő eszközzel.	python eszkozok/teszt_versmegf_javitas.py	konkordancia/Karoli_versmegfeleltetes.tsv,konkordancia/Karoli_versmegfeleltetes_javitas.tsv,eszkozok/versmegf_javitas.py,eszkozok/teszt_versmegf_javitas.py,eszkozok/teszt_tsk_kulcs.py,naplok/BEOLVASZTAS/versszam/	KI22.14	201k:KU11	-	gazda	-
```

| Task | Mező | Új érték |
|---|---|---|
| KI22.2 | termek, vége | „; hiányzó héber versszámnál „nem mérhető”, soha nem jó.” |
| KI23.9 | fugg | `KI22.9,KI23.2,KU14.1,KI23.12,KI23.13` |
| KI23.10 | fugg | `KI22.1` |
| KI23.10 | leiras, vége | „; csak a tartalmi tételek, soronként a cella hash-ével; a fordításból és a javítótáblából csak Thayer-sorok.” |
| KI23.10 | tartalom | `adat/thayer_szakaszok.tsv,adat/thayer_forras_javitas.tsv,naplok/THAYER_BELSO_meres/` |
| KI23.11 | fugg | `KI22.3,KI23.2` |
| KI23.11 | irhato | az `adat/hibaokok.tsv` kikerül, a számlálósort a KI23.3 frissíti |
| KI23.3 | fugg | `KI23.9,KI23.11` |
| KI23.3 | leiras, vége | „; első lépés: száraz próba részenként, az LSJ a szerkesztő döntése szerint.” |
| KI23.3 | termek | a „436” helyére: „a versmegfeleltetés javítótáblája kiürítve” |
| KI22.7 | fugg | `KI22.1,KI23.7` |
| KI24.1 | fugg | `KI22.1,KI23.7` |
| KU15.1 | leiras | „A versszámozás maradéka: N-F120b (BSB, TAHOT-tokenek), N-F99d, az 5Móz 5 és az 1Krón 12 BDB-kulcsai, a nyitva maradt kézi sorok.” |
| KU15.1 | termek | „A maradék tételesen elszámolva; négy szám.” |

`vegrehajtas` nem változik. A SEMA-mondatot az üres héber számról a KI23.9 írja be, mert a fájl már az övé.

**Körmentesség az élő táblán:** 38 nyitott task, 29 hullám, 0 indíthatatlan, 0 közös írás sorrend nélkül, 0 tartalmi sértés. **Ma éjjel indítható,** ha a sorok bent vannak: KI22.2, KI22.3, KI22.6, KI22.9, KI23.10, KI23.12, KI23.13.

# D) Az átfutás órában

| | Kritikus lánc | Óra, 86 perces mért mediánnal |
|---|---|---|
| Ma | 21 task | kb. 30 |
| Ezzel a listával, versszámozással együtt | 20 task | kb. 28,7 |

- **A versszámozás a kritikus láncot nem nyújtja,** ha kész, mire a KI23.9 indulna, vagyis nagyjából három órán belül. Ami azon túl csúszik, teljes egészében késés.
- A két új task együtt kb. 3 óra többletmunka, a kritikus lánc mellett.
- A 86 perc nyolc mai task mediánja, és csak az első committól a merge-ig tart, tehát inkább alsó becslés.

**Nem ellenőriztem:** a 61 ítéletre váró sort a Károli szövegében; hogy a kitöltött táblával a `bdb_vers_jelentes` újragenerálása ront-e valahol (ezt a minőségőr méri a KI23.9-ben).

### Critical Files for Implementation
- C:\Users\bases\Desktop\Bible-Study\konkordancia\Karoli_versmegfeleltetes.tsv
- C:\Users\bases\Desktop\Bible-Study\eszkozok\versmegf_javitas.py
- C:\Users\bases\Desktop\Bible-Study\eszkozok\f17\macula_kk.py
- C:\Users\bases\Desktop\Bible-Study\eszkozok\beolvaszto\beolvaszt.py
- C:\Users\bases\Desktop\Bible-Study\adat\terv_taskok.tsv
