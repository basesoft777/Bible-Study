# 241 KI23.10 — Thayer-diagnózis (2026-12-22)

**Mért lelet:** 241 külön javítósor (a terv felső korlátja 286) — 10 csere két szerkesztett tanúval, 231 nyitott, 0 elvetve; adat nem íródott.

`scope=F241-KI23.10 | forras=naplok/THAYER_DONTESEK/keszit.py, mer_modszer.py (adat/szotar_hu_javitas.tsv × adat/forditasok.tsv × adat/thayer_szakaszok.tsv) | ts=2026-12-22`

| Tábla | Sor | Csere | Nyitott | A terv száma |
|---|---|---|---|---|
| `elveszett_elem.tsv` | 151 | 0 | 151 | 151 |
| `kotott_sorrend.tsv` | 66 | 1 | 65 | 66, és benne a 33 nem illeszkedő |
| `glossza.tsv` | 24 (18 cella) | 9 | 15 | 36 |

- **A 286 és a 241:** a 33 nem illeszkedő sor mind a 66 része. A 36 glossza eredeti mérése nem található; itt az a 18 cella áll, ahol a fej-glosszát a B78 változtatja meg. További 5 glossza a névalak-szabálytól változik (G4151, G0907, G2839, G5076, G3349); az alaki, nem ide tartozik.
- **Kötött sorrend:** a 66-on kívül még 24 B78-sor függ a táblarendtől: 11-nek a hibás alakja a nyersben többször áll, 13-nak ezek előtt kell lefutnia. A táblarendben mind alkalmazható, ezért nincs a listán.
- **A cella hash-e:** a `proveniencia` mezőben, `cella_sha1=` után (a mai nyers `forditas_hu` cella SHA-1-e).

## 1. Az elveszett elem (151)
A B78 ma a vesszőt törli, vagyis eltünteti a hiány nyomát. A javasolt alak a hiányt megmutatja: `, […];`. **A látszó jelölés szövege a szerkesztőé** (a terv 3. döntése, D62 5.).

**A visszakövető módszerek mérése (D62), a teljes ép anyagon:**

| Módszer | Jó / hely | Arány |
|---|---|---|
| `felsorolasos_azonos_fejezet` | 664/677 | 98,1% |
| ebből puszta hivatkozás után | 651/662 | 98,3% |
| ebből megjegyzés után | 13/15 | 86,7% |
| megjegyzés után, bővebb anyagon | 21/23 | 91,3% |
| felsorolásos, fejezet-szűkítés nélkül | 665/690 | 96,4% |
| `idezetes` | 842/964 | 87,3% |
| ahol mindkettő egyetlen jelöltet ad | 0 hely | nem mérhető |

- **Vak minta (`felsorolasos_azonos_fejezet`):** 49/50; az eltérés a G0910 Luk 7:38, ahol a címszó egyik tanúnál sem áll a versben. Az ítélő (Opus-alágens) a gépi választ nem látta, a kiírt hivatkozást viszont igen: ez a minta a mérés pontozását ellenőrzi, nem független bizonyíték a módszerre. Az 50-ből 48 hely puszta hivatkozás utáni. Az `idezetes` a mérésen kiesett, vak minta nem készült hozzá.
- **A „mindkettő egyetlen” sor szerkezeti okból 0:** az egyik módszer görög kifejezést, a másik igehelyet kér a hiány elé.
- **A szűkítés utólagos:** a fejezet-feltételt az első mérés tévesztései után vettem fel. Az oka a Thayer írásmódja: vessző után ugyanaz a fejezet folytatódik.
- **A 15 kikövetkeztetett hely:** a módszer 15 valódi hiányra ad egyetlen jelöltet. Itt az ítélő a hiányt kapta, válasz nélkül, és mind a 15-nél ugyanazt a verset adta, de többnyire ugyanazzal a szabállyal, mint a gép. Két fenntartása volt: a Luk 1:63-nál a nyomtatott Thayerre is emlékezett, az Mt 26:73-at pedig nem tartja kizárólagosnak.
- **A 15 hely két fajta:** 13 megjegyzés után áll, ahol az arány 98% alatt van; 2 puszta hivatkozás után (G4334 sz3, Mt 26:73; G5552 sz2, Jel 9:20), ahol 98,3%. A szerkesztő döntése előtt a kapitány még azt a hibás adatot kapta tőlem, hogy mind a 15 az első fajta; a helyesbítést megkapta.
- **A szerkesztő döntése a 15 sorra, 2026-12-22:** „Maradjon nyitva”. A sorokban ott a javasolt alak, a módszer és a két arány.

## 2. Kötött sorrend (66)
- **62 `[ET]`-törlés:** alaki, a KI23.12 veszi fel a beolvasztó listájára (D62 7.). A mostani `regi`/`uj` környezettel hosszabb a szabály szerkesztésénél, ezért ezek a sorok a helyek listája; a cseréket a KI23.4 a szabályból állítja elő.
- **A nyers szövegben 406 `[ET]` áll,** a B78 után 3 marad. Ezeket a szabály a teljes szövegen megtalálja.
- **4 zárójelsor:** a G0240 `(ους` csere (TAGNT, Macula: ἀλλήλους); a G0240 `(ας` és a G0193 két sora nyitott.
- **Sorrendfüggetlen alak:** minden sor a nyers cellára illeszkedik, és bármely sorrendben ugyanazt adja, mint a B78 a tábla rendjében (a generátor ellenőrzi).

## 3. Glossza (24 sor)
- **9 csere:** a zárójel a ragozási végződés előtt áll (`(ῶνος, ὁ`), a végződést két független tanú igazolja. A tanúk a végződést igazolják; az, hogy a jelnek nincs párja, gépi megállapítás.
- **15 nyitott:** egy tanú vagy egy sem (G0016, G0021, G0027, G0081, G0144, G0208, G0335, G4750, és a G0012 hét sora).
- **A G0012 sz2 első sora:** a B78 a zárójellel együtt az `ος` végződést is törli. A várt alak megtartja.
- **Fordítási javításra nincs út:** ahol a magyar az angolt hibásan adja vissza (G0012), a TAGNT, a Macula és az LSJ nem tanú, a Thayer angol szövege pedig a szabály szerint nem számít annak.

## 4. Ami a KI23.4 előtt kell
1. **A hiány látszó jelölése,** a szerkesztő mintáján. Nélküle a 151 sorban a nyers `, ;` marad. A két kiadandó lapon előforduló szavak közül a HAMART-001-en 8 sor (8 szó), az ISTENTISZT-001-en 14 sor (5 szó) érintett; a 15 kikövetkeztetett hely egyiken sincs. A sorokat a lapon álló Strong-számok szerint számoltam, nem a megjelenő szöveg szerint.
2. **Hibás glossza jó csere után:** G0290 „Luk”, G0250 „Alluwe”, G0018 latin idézet, G0105 mondattöredék. A kiválasztó szabály hibája, a generátor-gazdáé; a lapgen ma is ezt adja.
3. **Glosszaváltozás:** a 9 csere után a nyers szövegből is lesz fej-glossza. A nyitott 15 sor nélkül 9 cella fej-glosszája a mai lapétól eltér. A „glosszaváltozás 0” mérce ezeket név szerint kivételként kéri.

## 5. Az ellenőri eltérések lezárása
| Eltérés | Állapot |
|---|---|
| 1. A 15 hiányból 2 nem megjegyzés után áll | javítva: jelentés, a két sor indoka, teszt (13 + 2); a kapitány döntése: a „Maradjon nyitva” mind a 15-re szól |
| 2. A vak minta kevesebbet igazol a sugalltnál | javítva a jelentésben; a 676. sor indokában is |
| 3. A „nincs jelölt” pontatlan | javítva: 81 „egyik módszer sem alkalmazható”, 5 „nincs jelölt” |
| 4. ISTENTISZT-001: 5 szó | javítva |
| 5. A 24 sor magyarázata | javítva: 11 + 13, a generátor és a teszt számolja |

A javítást a `teszt_keszit.py` igazolja; második ellenőri kör a menet szerint nincs.

## 6. Független ellenőrzés — 1. ellenőrzés
*A `fuggetlen-ellenor` (Opus) jelentése a javítás előtti állapotról (ab0c345e5), szó szerint; csak a címsorok szintje változott.*

ELTÉRÉS: 5 tétel

**241 KI23.10, Thayer-diagnózis.** Tartomány: `origin/main..ab0c345e5` (2 commit, 11 új fájl, merge-base `ccbc86fcd`). Szint: teljes.

A döntéstáblák (halmazok, 10 csere, hash-ek, illeszkedés) az ellenőrzésen hibátlanok. Mind az öt eltérés a `JELENTES.md` állításaiban és az indokszövegekben van. Az 1. tétel a szerkesztő döntésének ténybeli alapját érinti.

Saját szkriptjeim: `/tmp/claude-1001/-home-biblialex-Bible-Study/d5dbf0cf-bd4c-446a-8b2e-05bf00716cfa/scratchpad/ki2310/` (`a.py`–`n.py`). A munkafában semmi nem változott (`git status` üres).

#### Eltérések, súlyossági sorrendben

**1. KÖZEPES, döntést érint: „Mind a 15 hiány megjegyzés után áll” – hamis, csak 13.**
- Hely: `naplok/THAYER_DONTESEK/JELENTES.md:34`; `elveszett_elem.tsv:118` (B78 676., G4334 sz3, Mt 26:73) és `:150` (B78 804., G5552 sz2, Jel 9:20).
- Bizonyíték (`b.py`): ezek előtt puszta hivatkozás áll: `…Mat 26:50, Mat 26:60, ; Mat 28:2` és `…Rev 9:7 Griesbach, Rev 9:13, ; Rev 14:14`. A `mer_modszer.py` saját jegye (`refz.search(elo)`) is `puszta`-nak sorolja őket.
- A rájuk érvényes arány 651/662 = 98,3% (bővebb anyagon 1105/1121 = 98,6%), nem 13/15. A két sor indoka mégis csak a megjegyzés utáni arányt adja a teljes mellett.
- Következmény: a `D62_szabaly.md` a „Maradjon nyitva” döntés mellett ezt írja: „ezen a hiányfajtán a mért arány 13/15”. Ez 2 sorra nem áll; ezek a kapitány fajtánkénti 98%-os szabályát is elérnék.
- A mai állapot (mind a 15 nyitott) megfelel a döntésnek. A jelentést és a két indokot javítani kell, és a szerkesztőnek tudnia kell róla.

**2. ALACSONY–KÖZEPES: a vak minta kevesebbet igazol, mint amit a jelentés sugall.**
- Hely: `JELENTES.md:32`, `:34`; `meres/vak_feladat.tsv`, `vak_itelet.tsv`.
- Mind az 50 A-tételben kiírva látszik a valódi hivatkozás (pl. `⟦Mat 15:23⟧`). Az ítélő indoka jellemzően „kiírt hivatkozás”. A 49/50 így a 664/677-es mérést ismétli egy részmintán, nem független igazolás.
- Az 50-ből 48 puszta és csak 2 megjegyzés utáni (`h.py`), miközben a valódi rések közül 13 megjegyzés utáni.
- A 15 B-tétel valóban rejtett (`⟦???⟧`), de az ítélő többnyire ugyanazt a szabályt alkalmazta, mint a gép („az egyetlen előfordulás a két szomszéd között”).
- A B10-nél (Mt 26:73) az ítélő ezt írta: „nem kizárólagos, mert több köztes jelölt van”. Ezt a jelentés nem említi.
- Adatba ebből semmi nem kerül, ezért nem súlyosabb.

**3. ALACSONY: a „nincs jelölt” indok pontatlan.**
- Hely: `elveszett_elem.tsv`, 86 sor.
- A 86-ból 81-nél egyik módszer sem volt alkalmazható, csak 5-nél futott le üres eredménnyel (`m.py`).
- 7 sornál csak a „ff” végződés akasztja meg a hivatkozás felismerését, és van köztes címszó-vers: B78 336, 466, 468, 469, 470, 517, 564. Példa: 466, G2446, Mt 3:5kk. és 4:15 között Mt 3:6 és 3:13.
- A „nyitott” döntés mindenütt helyes. A pontos szöveg „a módszer nem alkalmazható” volna.

**4. ALACSONY: „ISTENTISZT-001 … 14 sor (6 szó)” – 5 szó.**
- Hely: `JELENTES.md:50`.
- A 14 sor stimmel. A szavak: G0518, G1510, G2799, G3004, G5207 (7 cella). A HAMART-001 száma (8 sor, 8 szó) jó.

**5. ALACSONY: „24 további B78-sor …, mert a hibás alakja a nyersben többször áll” – ez 11 sorra igaz.**
- Hely: `JELENTES.md:14`.
- A másik 13 az a sor, amelynek előbb kell lefutnia (`g.py`, `i.py`). A 24-es darabszám ezzel az értelmezéssel kijön. A számot a két szkript egyike sem állítja elő.

#### Táblázat

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 0. modell | OK | – | kért: `opus` (`fuggetlen-ellenor.md:5`); tényleges: `claude-opus-5-6`. A commitok társszerzője Opus 5.6. |
| 0. a vak ítélő modellje | NEM ELLENŐRIZHETŐ | `meres/vak_itelet.tsv` | sehol nincs rögzítve |
| Hatókör, ⛔ adatírás | OK | – | `git diff --numstat origin/main...HEAD`: csak `naplok/THAYER_DONTESEK/`; `adat/`, `konkordancia/` diffje üres |
| 1. 151 | OK | `elveszett_elem.tsv` | `a.py`: a címke és a szerkezeti keresés (`, ;` a hibásban, a javítottban nincs) ugyanazt a 151 sort adja; kimaradt 0 |
| 1. 66, benne 33 | OK | `kotott_sorrend.tsv` | `a.py`: páronkénti függőséggel 66, azonos halmaz; a 33 nem illeszkedő mind benne van |
| 1. 18 cella / 24 sor | OK | `glossza.tsv` | `e.py`: újraszámolva 18 cella, 24 sor, azonos halmaz |
| 1. átfedés | OK | – | páronként 0, 0, 0; összesen 241 egyedi B78-sor |
| 2. a 10 csere | OK | `kotott_sorrend.tsv` 1 sor, `glossza.tsv` 9 sor | `c.py`, `d.py`: a teljes cellát és az angolt is olvastam; részletek a táblázat alatt |
| 2. a tanúk függetlensége | OK, megjegyzéssel | – | 6 csere LSJ + TAGNT, 4 csere (G0240, G0026, G0219, G0250) TAGNT + Macula. A jegyzék szerint külön család; a D62 6. „egy tanú” szabálya csak a héberre szól. |
| 3. cella_sha1, regi/uj, elofordulas | OK | mindhárom tábla | `a.py`: 241/241, hiba 0 |
| 3. sorrendfüggetlen alak | OK | `kotott_sorrend.tsv` | `n.py`: 24 cella, cellánként 300 véletlen sorrend, eltérés 0; a végeredmény mind a 24-ben a B78-é |
| 4. pontozás | OK | `mer_modszer.py:184-246` | `h.py`: a szigorú egyezés nem szépít. Engedékenyen a felsorolásos 666/677, az idézetes 858/964 lenne. A fejezet-szűkítés utólagos voltát a jelentés közli. |
| 4. a mérési tábla számai | OK | `JELENTES.md:18-30` | a szkript újrafut és bájtra azonos; 651/662, 13/15 és 842/964 a `h.py`-ban is kijött, a mérő függvényeivel |
| 4. „mindkettő egyetlen jelölt: 0 hely” | OK, megjegyzéssel | `JELENTES.md` | szerkezeti okból 0: az egyik módszer görög szót, a másik igehelyet kér a rés elé. Ezt érdemes odaírni. |
| 4. vak minta | ELTÉRÉS | `JELENTES.md:32`, `:34` | 2. tétel |
| 4. „mind a 15 megjegyzés után” | ELTÉRÉS | `JELENTES.md:34` | 1. tétel |
| 4. a jelentés többi száma | OK | `JELENTES.md` | 241 / 10 / 231; `[ET]` 406 → 3; 5 névalakos glossza; 9 eltérő fej-glossza; HAMART-001 8/8: mind kijött |
| 4. 24-es, 6 szó | ELTÉRÉS | `JELENTES.md:14`, `:50` | 4. és 5. tétel |
| 5. nyitott sorok | OK a döntésre, ELTÉRÉS az indokszövegre | `elveszett_elem.tsv` | `f.py`: 32 soros véletlen minta mindhárom táblából (20 + 7 + 5); `k.py`: további 28 elveszett sor saját jelöltszámolással. Hamisan nyitott vagy lezárandó sort nem találtam; 3. tétel. |
| 5. nyitott glosszák | OK | `glossza.tsv` | `d.py`: G0016, G0335, G0081, G0144 birtokos alakja az ÚSZ-ben nincs. Az `LXX_OS`-ben az αἰσθήσεως (7) és az ἀδελφότητος (4) megvan, de az LXX szóalakja a jegyzék szerint nem tanú. |
| 6. szkriptek | OK | `keszit.py`, `mer_modszer.py` | utf-8 wrapper a docstring és az import után; `csv` nincs; `split('\t')` és bájtos írás; NFD-s görög normalizálás |
| 6. determinizmus | OK | – | `--ellenoriz` mindkét szkriptnél azonos; a `keszit.py` két eltérő `PYTHONHASHSEED`-del is |
| Task-ellenőrző | OK | – | `teszt_beolvaszto.py --terv naplok/THAYER_DONTESEK`: „241 sor, 0 hiba: RENDBEN” |
| A szerkesztő döntése (a 15 nyitva) | OK | `elveszett_elem.tsv` | 15 `kikovetkeztetett` sor, mind `nyitott` |
| A1 | ELTÉRÉS | `JELENTES.md:34` | az 1. tétel: mértként közölt, de nem igaz állítás |
| A2 | OK | – | a 231 nyitott sor a mai cellákon valóban nyitott |
| A3–A5 | nem érintett | – | nincs motívum- vagy tanítói szöveg a diffben |
| A6, CI | NEM ELLENŐRIZHETŐ | – | a head-re nincs CI-futás és nincs PR (`gh run list`, `gh pr list` üres). A `futtat.py`-t nem futtattam: az E28 lapgent indíthat, ezt a megbízás tiltja, és a munkafában teljes kapu fut. |

**A 10 csere részletesen**
- A tanú minden esetben ott áll, ahol az indok állítja: Mt 24:10 ἀλλήλους, Mt 20:8, Zsid 1:9, Jel 8:13, Zsid 12:10, ApCsel 25:26, Mk 13:35, Ján 19:39, Róm 7:12, Róm 8:35.
- A csere mindenütt egyetlen `(` törlése. A 9 glosszacellában a zárójelek száma ezután kiegyenlített (pl. G0290: 4/3 → 3/3).
- A G0240 cella 7/2-ről 6/2-re változik, a többi páratlan zárójel marad.
- A tanúk a végződést igazolják, a zárójel párátlanságát nem. Ezt a jelentés maga is kimondja.

#### Kötelező ellenőrzőlista
1. **Kiszűrt vagy törölt sorok:** 0; a diff csak hozzáad.
2. **Lefedettség:** a B78 708 Thayer-sorából 241 van a táblákban. A három halmaz a saját feltételére teljes.
3. **„Nulla-diff” hatóköre:** a generátorok bájtegyezése a 3 döntéstáblára és a 2 mérési táblára szól. A `vak_*.tsv` rögzített bemenet, a mintavétel módja és szkriptje nincs a repóban. A `JELENTES.md` kézzel írt.
4. **Adattáblák Δ-ja:** `adat/` és `konkordancia/` minden táblájában 0; bontási napló nem kell.
5. **⛔ pontok:** adatírás, hatókörbővítés és két tanú nélküli tartalmi csere nincs.
