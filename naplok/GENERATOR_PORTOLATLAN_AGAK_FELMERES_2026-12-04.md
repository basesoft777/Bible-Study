# A portolatlan generátorágak felmérése, 2026-12-04 (DT1031)

**Mért lelet:** az `eszkozok/lapgen/` alatt a main mai állapotán (`c572d028`, a #1010 jelölés-port után) **13 „nincs portolva” ág** áll (kártya 7, LXX 5, szócikk 1), és **a hat ⭐ 3+ küszöböt elért motívum közül egyik sem éri el egyiket sem: 0 sor, 0 bukás** (ANTROP-001, ALVIL-001, ISTENTISZT-001, TEREMT-001, HAMART-001, TEREMT-002). Az ANTROP-001 próbalapját ma nem portolatlan ág tartja föl, hanem két adatkérdés: a B05 teljesség-pillanatkép (régi alak) és a B47 `LXX_OS/…` forrássorok alakja. A próbalap elé tehát egyik ág pótlása sem kell.

*Proveniencia (a számok forrása):*
- `scope=eszkozok/lapgen/**/*.py, „portolva” szó a hibaüzenetekben, docstringekben és megjegyzésekben | forras=grep a repón (main c572d028) + a kód olvasása | ts=2026-12-04T12:30Z`
- `scope=a hat ⭐ 3+ motívum bemenet-rétege (72 b-függvény) és a 19 számító szakasz, szakaszonként külön hibagyűjtéssel; a 4.6 társlista hiányos elemeinek modellbejárása | forras=naplok/218C_ANTROP001_bemenet_felmeres.py (origin/claude/218c-antrop-probalap) a repón kívüli, két helyen módosított másolatban (a b47_resek védetten hívva; a szakaszmodellek TarsElem-bejárása), gepsor.py-n át, helyi gép, Python 3.14.7 | ts=2026-12-04T12:59Z`
- `scope=⭐ 3+ küszöb (fő előfordulás ≥ 3) | forras=adat/lap_kuszob.tsv (eszkozok/kuszob.py) | ts=2026-12-04T11:02Z`

## 1. Mit számoltam ágnak

Ág = egy olyan kódhely, amely a „nincs portolva” üzenettel (vagy az ugyanezt jelentő „még nincs portolva”, „ez az ág nem generálható” szöveggel) kimondott hibával megáll, mert a régi generátor (`eszkozok/lexikon_general.py`, `general.py`) azon az ágon mást írt. A literális `grep "nincs portolva"` 13 sort ad négy fájlban, de ebből 3 nem ág (a `kartya_lap.py:41` és a `szocikkek.py:141` docstring, a `szocikkek.py:430` megjegyzés), és 3 ág az üzenet sortörése miatt nem találja a grep (`kartya_lap.py:52, 449, 510`). A tényleges ág 13. Egybeesik a DT1031-ben mért 13-mal, de a felosztás más: ott szótárkártya 5 · LXX 6 · szócikk 2, itt 7 · 5 · 1 (a DT1031 felosztásának alapját nem találtam meg a repóban; a gazda ágát a #1010 óta a main tartalmazza, a kettő összevetése nem kell).

## 2. Ágankénti sor

A „régi generátor” oszlop a `lexikon_general.py` olvasásából való; a hely a mai main sora. Az ár becslés (nem mérés), session-órában, utána ×1,7-tel.

| # | ág (hely) | mit csinált a régi generátor | ⭐ 3+ motívum, ma | milyen bukást előz meg | ütközik-e kivezetett döntéssel | ár (×1,7) |
|---|---|---|---|---|---|---|
| K1 | tiltott fordulat a kártya magyar szövegében (`bemenet/kartya_lap.py:52`) | a magyar szöveg alá ⓘ-megjegyzés: „ismert hiány: … tiltott fordulatot tartalmaz …; a javítás a fordítás újrafuttatása (#142, DT379)” (`lexikon_general.py:4490`) | 0 sor | a G1941 `sz3`-féle (DT377) tiltott alak a kártyán | nem kivezetett döntés, de a megjegyzés belső eljárás-szöveg, amelyet a festékpróba (GK-08b) a lapról kizár; a megállás itt a helyes viselkedés | 1 (1,7) |
| K2 | szócikkhatáron átnyúló (elnyelt) szakasz (`kartya_lap.py:419`) | megjegyzés: „a magyar szöveg szócikkhatáron át az előző sorban áll” (`lexikon_general.py:4484`) | 0 | BDB-szakasz, amelynek mondata az előző szócikk sorában áll | nem | 1,5 (2,5) |
| K3 | a vázlatsor angol ága: szakasznak nincs magyar szövege (`kartya_lap.py:430`) | angol szöveg + „*(fordításra vár)*” (`FORDITASRA_VAR`, `lexikon_general.py:1402`) | 0 | hiányzó magyar fordítás a BDB/Thayer szakaszon | **igen**: DT574 (a csendben álló angol + „fordításra vár” hibaként kapuzva, E26), DT589 (1) | 1 (1,7) |
| K4 | kibontott szakasz magyar szöveg nélkül (`kartya_lap.py:449`) | ugyanaz: angol + „fordításra vár” | 0 | ugyanaz | igen: DT574 | 1 (1,7) |
| K5 | BDB-szócikkfej magyar szöveg nélkül (`kartya_lap.py:490`) | ugyanaz | 0 | ugyanaz | igen: DT574 | 1 (1,7) |
| K6 | tartomány-megjegyzés több szócikkes szakaszra mutat (`kartya_lap.py:510`) | a tartományt a régi lánc a `bdb_tartomanyban` ágon kezelte (`lexikon_general.py:3469, 4183`); a pontos kimenetet nem olvastam végig | 0 | BDB-tartományra mutató megjegyzés | nem | 1,5 (2,5) |
| K7 | Thayer-fej magyar szöveg nélkül (`kartya_lap.py:535`) | ugyanaz | 0 | ugyanaz | igen: DT574 | 1 (1,7) |
| L1 | az 5. szakasz társszava szótári alak vagy kiejtés nélkül (`megjelenites/md/lxx.py:160`) | a régi ág viselkedését nem olvastam végig (az új kód üzenete szerint a régi lap ezt az esetet másként kezelte) | 0 (a 4.6 társlistáinak minden eleme: ANTROP 20, ALVIL 5, ISTENTISZT 20, TEREMT-001 10, HAMART 61, mind teljes) | társszó kiejtés nélkül | nem | 1 (1,7) |
| L2 | nincs Septuaginta-könyv a vershez (`szamitas/lxx.py:223`) | táblasor „nincs Septuaginta-könyv” (`lexikon_general.py:5212`); az ok ma: a Siralmak könyvneve `Sir`/`JSir` eltérés a térkép és a normalizáló tábla közt | 0 | JSir-vers az LXX-összevetésben | nem; technikai javítás (könyvnév-térkép), nem tartalmi ág | 0,5 (0,85) |
| L3 | a motívumnak nincs ószövetségi előfordulása (`szamitas/lxx.py:357`) | egy sor: „a motívumnak nincs ószövetségi előfordulása, LXX-összevetés nincs” (`lexikon_general.py:2072`) | 0 | tisztán újszövetségi motívum | nem | 1 (1,7) |
| L4 | a 4.6 szónak nincs sora az 5. szakaszban (`szamitas/lxx.py:408`) | a régi ág viselkedését nem olvastam végig | 0 | szó, amely a szakaszban nem fordul elő | nem | 1 (1,7) |
| L5 | a héber szavak egyikének sincs sora a versszintű párok táblájában (`szamitas/lxx.py:422`) | a forrás-sort ekkor is kiírta | 0 | üres páros tábla | nem | 1 (1,7) |
| S1 | a motívum saját szavához LSJ-szócikk tartozik: az LSJ-kártya (`szamitas/szocikkek.py:438`) | a szó LSJ-kártyáját és a rokon szavak LSJ-kártyáit írta (N194, N250) | 0 | a 4.8 görög rész kártyája; az ISTENTISZT-001 4.8-as csonk-mondata ma nem létező blokkra utal | nem; a „rokon szavak” blokk az új lapon nincs | 6–8 (10–14) |

Összesen: 13 ág, kb. 18,5–20,5 session-óra (kb. 31–35 ×1,7-tel). Ha a K3–K5 és K7 közös tervvel megy (négy ág, egy kérdés), a négy együtt kb. 2 (3,4). Az árak nem mért értékek; a nagy tétel az S1.

## 3. Mit mért a hat ⭐ motívumon a felmérő

A felmérő a bemenet-réteget és a 19 számító szakaszt hívja egyenként; a megjelenítést nem futtatja, ezért az L1-et a szakaszmodell bejárása adja (az L1 feltétele a modellből kiolvasható).

| motívum | fő előfordulás | portolatlan ágat érő sor | mi áll a próbalap útjában ma |
|---|---|---|---|
| ANTROP-001 | 7 | 0 | B05 (a teljesség-pillanatkép forrássora nem nevezi meg a mért Strong-halmazt; `dontesi_ut`, `kizart`, `kizarasok_melleklet`); B47 (`LXX_OS/genesis.tsv`, `LXX_OS/job-lxx.tsv` forrássor-alak; `miert_fontos`, `ertelmezes`): 11 hiba |
| ALVIL-001 | 6 | 0 | `a vizsgálat számai nem egyeznek: 4 kizárt vers többször áll` (2 kapu); `ok_leiras_cella` hiánya (szótári összevető hely); B47 `LXX_OS/*.tsv` forrássor: 9 hiba |
| ISTENTISZT-001 | 5 | 0 | 0 hiba |
| TEREMT-001 | 5 | 0 | 0 hiba |
| HAMART-001 | 4 | 0 | 0 hiba |
| TEREMT-002 | 3 | 0 (részben mért, lásd a korlátot) | 28 hiba: B47 `tanitoi` rés (DT643), B04 `scan H8414` (17 sor), a 4.6 összeg (6) ≠ az 5. szakasz (3), B76 Mt 24:29 |

A 2026-12-03-i felmérésben (`naplok/NORMALIZALAS_C_FELMERES_2026-12-03.md`) még három „nincs portolva” találat állt (HODIT, TEREMT-002: az LXX-szakasz görög szó nélkül; ALVIL: a szócikk-szakasz horgonnyal illesztett jelölése). A mai futáson ezek nem jelennek meg: az ALVIL és a TEREMT-002 `lxx` és `szocikkek` szakasza nem bukik portolatlan ágon.

**A mérés korlátai.**
- **Az első hiba eltakar.** A felmérő szakaszonként az első hibát rögzíti. Az ANTROP-001 és az ALVIL-001 `szocikkek` és `lxx` szakasza hibátlanul lefutott, ezért azok mögött nem maradhat portolatlan ág. A 13 ág mind ezekben a szakaszokban (és a kártyát építő bemenetükben) van, a `dontesi_ut`, `kizart`, `miert_fontos`, `ertelmezes` szakaszokban egy sincs.
- **TEREMT-002 részben mért.** A `szocikkek` szakasza a 4.6 összegkapun (`egyezes_kapu`, a `hid()` vége) bukik, tehát a 4.6 ágai (L4, L5) lefutottak, de a szakasz egyéb, kártyát építő része nem biztos, hogy lefutott. A TEREMT-002 a küszöbön áll (fő előfordulás 3), és úgyis előről-írásra vár a bukások miatt; a „0” itt azt jelenti: a mérés során egyetlen ág sem dobott.
- A felmérő a render-réteget nem futtatja; az L1 az egyetlen render-ág, és a modellbejárás igazolja. Azt, hogy a lap tényleges megjelenítése máshol is megáll-e, csak a lapgen-futás mutatná meg (`python eszkozok/general.py --cel lexikon2 --mod munka --id <ID> --kimenet <repón kívül>`, gépsoron); nem futtattam.
- A KIRALY-001, MENNY-001, HODIT-001 nem ad sorrendet (DT1036); nem mértem.

## 4. Kell-e az ANTROP-001 próbalap (241 P6) elé?

| ág | kell a próbalap elé? | indok |
|---|---|---|
| K1–K7, L1–L5, S1 (mind a 13) | **nem** | az ANTROP-001 egyet sem érint (0 sor); a próbalapot a B05 és a B47 adat-oldali hiba tartja, nem portolatlan ág |

A próbalap előtt tehát nem ágat kell pótolni, hanem az ANTROP-001 bemenetét: a `naplok/F123_teljesseg_ANTROP-001.tsv` mérését újra a mai alakban (`eszkozok/teljesseg_meres.py ANTROP-001`), és a két kézi forrássor (`LXX_OS/genesis.tsv`, `LXX_OS/job-lxx.tsv`) alakjának igazítása. Ezt a `naplok/218C_ANTROP001_PROBALAP_2026-12-03.md` (origin/claude/218c-antrop-probalap) is így mérte (a B05-ről); a B47 sorok akkor még nem. A B47-ről nincs eldöntve, hogy a forrássor vagy a jegyzék javul-e (a DT1030 szerint a kutatás nem igazodik a generátorhoz: erre a kérdésre ez a felmérés nem válaszol).

## 5. Sorrendjavaslat

A DT1031 (a) szerint a sorrendet csak a ⭐ 3+ motívumok adják; ma egyik ág sem esik rájuk, ezért **ma nincs sorrend**. A (b) alak (motívumonként, ahogy a bukás jön) marad érvényben. A javaslatok:

<!-- JAVASLAT-MUTATO -->
| # | javaslat | állapot |
|---|---|---|
| 1 | A 13 ág közül egyet sem kell az ANTROP-001 próbalapja elé pótolni; a próbalapot az ANTROP-001 adat-oldali hibái (B05, B47) tartják, ezeket kell előbb rendezni. | DT1043 (rád vár) |
| 2 | Az ágak pótlása a DT1031 (b) szerint megy: egy ág akkor lép sorba, ha egy ⭐ 3+ motívum lapja rajta megbukik. | DT1043 (rád vár) |
| 3 | A K3, K4, K5, K7 ágat (az angol + „fordításra vár” pótlása) ne portoljuk: a DT574 óta a hiányzó magyar szöveg adathiba, a megállás a helyes viselkedés; a javítás a fordítás pótlása. | DT1043 (rád vár) |
| 4 | Az S1 (LSJ-kártya) a legdrágább ág (6–8 session-óra); a lap 4.8-as csonk-mondata (ISTENTISZT-001) ma nem létező blokkra utal, ez a lap kiadása előtt rendezendő. | DT1043 (az N194 lezárva, KU6-takarítás, 2026-12-22) |
| 5 | Az L2 (JSir/Sir könyvnév-eltérés) nem ág, hanem könyvnév-térkép hiba; a javítása technikai, és a Siralmak-verset tartalmazó első motívum előtt kell. | elvetve: ma egyik ⭐ 3+ motívum sem érinti, a bukás a (b) szerint jelzi |
| 6 | A DT1030 28. és 51. szabályának jelzésre váltása nem e felmérés tárgya; a szerkesztő még nem döntött róla. | DT1030 |
<!-- /JAVASLAT-MUTATO -->

## 6. Hogyan ellenőrizhető

```
git grep -n "portolva" -- eszkozok/lapgen        # a 13 ág (és a 3 nem-ág, 3 sortörött)
python eszkozok/kuszob.py --ellenoriz             # a ⭐ 3+ táblázat
```
A felmérő a repón kívül futott (`…\scratchpad\felmeres_mod.py`); nem része a PR-nak. A forrása a `claude/218c-antrop-probalap` ág `naplok/218C_ANTROP001_bemenet_felmeres.py`; a két módosítás: (a) a `M.b47_resek(b, m)` hívás `try/except`-ben, (b) minden szakasz modelljén a `TarsElem` objektumok bejárása.
