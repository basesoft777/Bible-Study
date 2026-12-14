# F241-D20 `pontcim` — a lapi (összevont egységű) mérés és a javítókörök jelentése (2026-12-14)

**Név szerinti kivétel: 28 kulcs (20 Strong) → 1 (H3334).** A megmaradt egy oka forrásszerkezeti: a BDB a יָצַר alakjait a צָרַר I. szócikk B. részében tárgyalja, az összevont Qal-egység két jelentést fog össze (7. szakasz). A többit 15 Strongon szerkezeti szabály, 4 Strongon a forrásfordítás B78-javítása váltotta ki; a lapi mérés: 812 változás, 783 javulás, 29 semleges, **0 romlás**, 0 ítélet nélküli; `pontcim` 216 → 96.

**Az előző kör mért lelete (a 7. szakasz előtt):** a lap hét glossza-nézetében (BDB: összegzés, kibontott cím, 2. tábla token-jelentés, fej; Thayer: összegzés, kibontott cím, fej) 36 467 egységen 795 változás a main-hez (ebb95e10a) képest: 765 javulás, 30 semleges, **0 romlás**, 0 ítélet nélküli; a `pontcim` számláló 216 → 97; 24 név szerinti kivétel (a régi kimenet), mindegyik ítélettel és indokkal.

*scope=a lap bemenete (kartya_fa, thayer_fa) minden BDB- és Thayer-Strongra | forras=python eszkozok/pontcim_mero.py --lapi --alap naplok/F241_pontcim_lapi_alap.tsv --valtozasok naplok/F241_pontcim_lapi_valtozasok.tsv --kapu (exit 0) | ts=2026-12-14*

Gazda: pontcím-gazda utódja (Opus 5.5, claude-opus-5-5). Mérce: D29 „Pontcím-mérce” (az orkesztrátor, 2026-12-14: 0 romlás a lapi egységen, gépi besorolással) és DT-F241pb (egy mérce, `CLAUDE.md` munkamód 5.).

## 1. A menet

1. **Rebase** az origin/main-re (ebb95e10a): `adat/hibaokok.tsv` (a main oldala, a pontcim sor a miénk), `adat/javitosor_ok.tsv` (unió).
2. **Lapi mérő** (`pontcim_mero.py --lapi`, Sonnet-kódoló, kész tervből): a lap saját bemenetén és hívásain; régi = a main kódja egy ideiglenes munkafában. Gépi előbesorolás (`URESRE_NEMHIBA`, `URESBOL_ARANY`), a többi Opus-ítélet; a kapu az ítélet nélküli és a romlás-sort bukatja; az ítéletek a négyes (kulcs, nézet, régi, új) egyezéséig megmaradnak.
3. **1. kör** (két nézet): 566 változás, 467 ítélet (négy független Opus-köteg): 34 romlás. Javítás okonként: a „-ról” és a „mint” farok marad (a H3885/12, H3925/5, H6743/5 rövidülés), az „ua.” előtag, az alany-megjegyzés (H7430), a „mindig/gyakran” megszorítás, név szerinti kivétel a régi kimenettel. → 511 változás, 0 romlás (5e87044bf).
4. **Független Opus-ellenőr** (ELTÉRÉS: 8) és **Codex-bírálat** (`naplok/KULSO_CODEX_pontcim_2026-12-14.md`), lent besorolva.
5. **DT-F241pb** (az integrátor döntése a K3b/K4-re): egy mérce; a versfordítás és az egyedül félrevezető első alany nem jelentés.
6. **2. kör** (hét nézet): a mérő bővítése (Sonnet), közös BDB-utószűrő a kibontott címre és a token-jelentésre (`_bdb_utoszuro`, `_kibontott_cim`, `szakasz_token_glossza`), szűkített „-ról” felsorolás-szabály (`_rol_felsorolas_le`), fej-kivétel (`gerinc._PONTCIM_REGI_FEJ_KIVETEL`), az „l.” utalás (`_GJ_KEZDET`), a tartalékág „(alany …)” zárójele; 169 egyedi változás két Opus-kötegben (12 romlás) → kivételek a kibontott/token nézetre, a „-ról” szabály szűkítése → 0 romlás.

## 2. A független ellenőr leletei (ELTÉRÉS: 8)

| # | Lelet | Sors |
|---|---|---|
| 1 | K1: a mérő nem látja a 2. tábla token-jelentését, a tagolatlan fejet, a Thayert (H1602, H7667, H3227) | **javítva**: hét nézet; a token a kibontott cím láncát hívja; fej-kivétel H3227; a Thayer-változások (60) mind javulás/semleges ítéletű |
| 2 | K3: a kibontott cím utószűrő nélkül ad hamis címet (H7604, H0974, H4634, H2696, H2232) | **javítva**: közös `_bdb_utoszuro`; a régi lapon álló hamis kibontott címek is kiesnek (javulás-ítélettel) |
| 3 | K3b: 10 kivétel régi versfordítást ír vissza | **javítva** a DT-F241pb szerint: a 10 kivétel kiesett (név szerint lent, 3.1) |
| 4 | K4: a felsorolás-első „-ról” alanyra két mérce | **javítva** a DT-F241pb szerint: szerkezeti szabály, a 7 „-ról”-kivétel kiesett (név szerint lent, 3.1) |
| 5 | A kivételek ítélete nincs a repóban | **javítva**: `naplok/F241_pontcim_kivetelek.tsv` (24 kivétel: régi, kivétel nélküli új, ítélet, indok, forrás) |
| 6 | K5: az `URESRE_NEMHIBA` a gazda saját ítéletein áll; H1818/4 ↔ H0398 | **javítva**: a H0398 a DT-F241pb szerint üres (javulás, mint a H1818/4); a gépi szabály az orkesztrátor átadó-beli szabálya, a hozzá tartozó ítéletek a `pontcim_itelet.tsv` provenienciájával |
| 7 | `_GJ_KEZDET` átugorja az „l.”-t (látens) | **javítva**: `(?!l\.)`, teszt |
| 8 | H7819 „(alany állat)” a tartalékágban marad | **javítva**: a tartalékág is levágja |

## 3. A DT-F241pb feltételei

**(2) Üres glossza jelölése.** Az üres glossza ugyanazon az ágon megy, mint eddig bármely üres glossza: a jelentések rendjében `kulon` / `csak_alak` / `csak_parhuzam` tartalom (`kartya_lap.py`, `tartalom, n = 'glossza', 0` utáni ág), a kibontott szakaszon cím nélküli keret (`_kibontott_keret`), a 2. táblában a többi `TokenJelentes`-ág. Új hiánykitöltés nincs.

### 3.1 A (1) feltétel: a kieső kivételek és a „-ról” szabály vágásai

#### (1a) A 10 kieső versfordítás-kivétel (régi → új, nézetenként; ítélet)

| Strong | egység | nézet | régi | új | ítélet |
|---|---|---|---|---|---|
| H0184 | BDB182 Hithpa'el/-/- | osszegzes | jelöljétek ki magatoknak, mérjétek ki | (üres) | javulas |
| H0398 | BDB398 Qal/3/- | kibontott | átvitt értelemben a tűzről | (üres) | javulas |
| H0398 | BDB398 Qal/3/- | osszegzes | átvitt értelemben a tűzről | (üres) | javulas |
| H0398 | BDB398 Qal/3/- | token | átvitt értelemben a tűzről | (üres) | javulas |
| H2142 | BDB2354 Qal/2/b | kibontott | hogy felhasználja őket | (üres) | javulas |
| H2142 | BDB2354 Qal/2/b | osszegzes | hogy felhasználja őket | (üres) | javulas |
| H2142 | BDB2354 Qal/2/b | token | hogy felhasználja őket | (üres) | javulas |
| H2717 | BDB9541 Hoph'al/-/- | osszegzes | a város elpusztíttatott | (üres) | javulas |
| H2943 | BDB3360 Qal/-/- | osszegzes | terheljétek meg állataitokat | (üres) | javulas |
| H3076 | BDB2106 -/8/- | kibontott | és így az összes következő) egy zsidó századparancsnok, Jeruzsálem… | (üres) | javulas |
| H3076 | BDB2106 -/8/- | osszegzes | és így az összes következő) egy zsidó századparancsnok, Jeruzsálem… | (üres) | javulas |
| H3076 | BDB2106 -/8/- | token | és így az összes következő) egy zsidó századparancsnok, Jeruzsálem… | (üres) | javulas |
| H5068 | BDB4985 Qal/-/- | osszegzes | akinek szíve ösztönözte | (üres) | javulas |
| H7287 | BDB7770 Qal/-/- | osszegzes | a dögből kikaparta a mézet | (üres) | javulas |
| H7703 | BDB8473 Niph'al/-/- | osszegzes | teljesen tönkrementünk | (üres) | javulas |
| H8566 | BDB9202 Hiph'il/-/- | osszegzes | szeretőket béreltek | (üres) | javulas |

#### (1b) A „-ról” szabály (`_rol_felsorolas_le`) vágásai a régi laphoz képest

| Strong | egység | nézet | régi | új | ítélet |
|---|---|---|---|---|---|
| H0183 | BDB176 Hithpa'el/-/- | osszegzes | kíván, vágyik, áhítozik, testi vágyakról | kíván, vágyik, áhítozik | javulas |
| H0215 | BDB236 Qal/-/- | osszegzes | világossá válni, fényleni, a napról | világossá válni, fényleni | javulas |
| H1819 | BDB1961 Qal/-/- | osszegzes | hasonló, hasonlít, külső megjelenésről | hasonló, hasonlít | javulas |
| H2659 | BDB3018 Hiph'il/-/- | osszegzes | szégyent mutat, képletesen a Libanonról | szégyent mutat | javulas |
| H3341 | BDB3680 Qal/-/- | osszegzes | meggyullad, tárgyatlan, képletesen a gonoszságról | meggyullad, tárgyatlan | javulas |
| H4058 | BDB4510 Niph'al/-/- | osszegzes | megmérettetni, a tenger homokjáról | megmérettetni | javulas |
| H4185 | BDB4557 Qal/-/- | osszegzes | eltávozik, többnyire élettelen dolgokról | eltávozik | semleges |
| H4803 | BDB4813 Pu'al/-/- | osszegzes | kisikálva, fényesítve, a templom bronzedényeiről | kisikálva, fényesítve | javulas |
| H5927 | BDB6068 Niph'al/1/c | osszegzes | felemeltetni, elvitetni, a felhőről | felemeltetni, elvitetni | javulas |
| H6937 | BDB7316 Qal/-/- | osszegzes | sötét lenni, az égről | sötét lenni | javulas |
| H7114 | BDB7544 Qal/-/- | osszegzes | rövidnek lenni, az ágyról | rövidnek lenni | javulas |
| H7493 | BDB8039 Qal/-/- | osszegzes | remeg, rázkódik, a földről | remeg, rázkódik | javulas |
| H7725 | BDB9995 Pe'al/-/- | osszegzes | személlyel, az arc fényességéről | személlyel | semleges |
| H7847 | BDB8203 Qal/-/- | osszegzes | letér, a hűtlen feleségről | letér | javulas |

(14 sor)

### 3.2 A (3) feltétel: a két kiadott lap

#### (3) HAMART-001: a lap 197 Strongjából érintett lapi változások

| Strong | egység | nézet | régi | új | ítélet |
|---|---|---|---|---|---|
| G2560 | thayer|fej | thayer_fej | határozószó , rosszul, betegen, azaz | határozószó , rosszul, betegen | javulas |
| G4160 | thayer|fej | thayer_fej | latin facio, azaz | latin facio | semleges |
| H1288 | BDB1330|Hiph'il/-/- | kibontott | és letérdeltette tevéit | (üres) | javulas |
| H1288 | BDB1330|Hiph'il/-/- | osszegzes | és letérdeltette tevéit | (üres) | javulas |
| H1288 | BDB1330|Hiph'il/-/- | token | és letérdeltette tevéit | (üres) | javulas |
| H1288 | BDB1330|Hithpa'el/-/- | osszegzes | (üres) | megáldja magát, gratulál magának | javulas |
| H1818 | BDB1960|-/2/c | kibontott | (üres) | a megöltek vére | javulas |
| H1818 | BDB1960|-/2/c | osszegzes | (üres) | a megöltek vére | javulas |
| H1818 | BDB1960|-/2/c | token | (üres) | a megöltek vére | javulas |
| H1818 | BDB1960|-/2/f | osszegzes | (üres) | nagy mennyiségű vér | javulas |
| H1818 | BDB1960|-/4/- | kibontott | átvitt értelemben a borról | (üres) | javulas |
| H1818 | BDB1960|-/4/- | osszegzes | átvitt értelemben a borról | (üres) | javulas |
| H1818 | BDB1960|-/4/- | token | átvitt értelemben a borról | (üres) | javulas |
| H2717 | BDB3089|Hiph'il/-/- | osszegzes | elpusztítani, kietlenné tenni, emberi alany | elpusztítani, kietlenné tenni | javulas |
| H2717 | BDB3089|Niph'al/-/- | osszegzes | (üres) | kietlen város | javulas |
| H2717 | BDB9541|Hoph'al/-/- | osszegzes | a város elpusztíttatott | (üres) | javulas |
| H4390 | BDB9658|Hithpe'el/-/- | osszegzes | megtelt haraggal | (üres) | javulas |
| H5927 | BDB6068|Hoph'al/3/- | osszegzes | (üres) | bemutattatni | javulas |
| H5927 | BDB6068|Niph'al/1/c | osszegzes | felemeltetni, elvitetni, a felhőről | felemeltetni, elvitetni | javulas |
| H6440 | BDB6680|-/5/- | kibontott | a föld | (üres) | javulas |
| H6440 | BDB6680|-/5/- | osszegzes | a föld | (üres) | javulas |
| H6440 | BDB6680|-/5/- | token | a föld | (üres) | javulas |
| H7703 | BDB8473|Hoph'al/-/- | osszegzes | (üres) | elpusztíttatni | javulas |
| H7703 | BDB8473|Niph'al/-/- | osszegzes | teljesen tönkrementünk | (üres) | javulas |
| H7703 | BDB8473|Qal/-/- | osszegzes | (üres) | erőszakosan elpusztítani, személyt, = megölni | javulas |

(25 sor)

#### (3) ISTENTISZT-001: a lap 101 Strongjából érintett lapi változások

| Strong | egység | nézet | régi | új | ítélet |
|---|---|---|---|---|---|
| G2983 | thayer|I/-/- | thayer_kibontott | I. Venni, azaz | I. Venni | javulas |
| G2983 | thayer|I/-/- | thayer_osszegzes | I. Venni, azaz | I. Venni | javulas |
| H0430 | BDB430|-/4/b | osszegzes | személyekkel | (üres) | javulas |
| H0559 | BDB557|Hithpa'el/-/- | osszegzes | (üres) | kevélyen viselkedni, dicsekedni | javulas |
| H1696 | BDB1815|Niph'al/-/- | osszegzes | (üres) | beszélni egymással, társalogni | javulas |
| H1696 | BDB1815|Pi'el/3/- | kibontott | személyekkel | (üres) | javulas |
| H1696 | BDB1815|Pi'el/3/- | osszegzes | személyekkel | (üres) | javulas |
| H1696 | BDB1815|Pi'el/3/- | token | személyekkel | (üres) | javulas |
| H1961 | BDB2145|Qal/5/a | kibontott | és participium, tartós állapotról vagy helyzetről, olykor, különösen… | (üres) | javulas |
| H1961 | BDB2145|Qal/5/a | osszegzes | és participium, tartós állapotról vagy helyzetről, olykor, különösen… | (üres) | javulas |
| H1961 | BDB2145|Qal/5/a | token | és participium, tartós állapotról vagy helyzetről, olykor, különösen… | (üres) | javulas |
| H2142 | BDB2354|Qal/2/b | kibontott | hogy felhasználja őket | (üres) | javulas |
| H2142 | BDB2354|Qal/2/b | osszegzes | hogy felhasználja őket | (üres) | javulas |
| H2142 | BDB2354|Qal/2/b | token | hogy felhasználja őket | (üres) | javulas |
| H2199 | BDB2422|Niph'al/-/- | osszegzes | (üres) | egybehívatik = hadi szolgálatra hívatik | javulas |
| H2199 | BDB2422|Qal/1/- | osszegzes | (üres) | hív, segítségül | javulas |
| H6030 | BDB6195|Hiph'il/-/- | osszegzes | teljesen kétséges | (üres) | javulas |
| H7311 | BDB7803|Po'lal/-/- | osszegzes | (üres) | felemeltetnek | javulas |
| H7760 | BDB9915|Pe'il/-/- | osszegzes | általam rendelet adatik ki | (üres) | javulas |
| H7931 | BDB8675|Pi'el/1/- | osszegzes | (üres) | letelepít, megalapít | javulas |

(20 sor)


**(3) Kiadott lapok.** A fenti (3) táblák a C5-listába kerültek (`naplok/F241_C5_LISTA_2026-12-14.md`, a H27 és az I10 sor alá). A tábla a lap Strongjainak minden mért glossza-változását adja; hogy a kártyán melyik szakasz látszik, azt a K57-futás adja.

## 4. A Codex-bírálat (`naplok/KULSO_CODEX_pontcim_2026-12-14.md`) leletei

A Codex kitalált bemeneteken keresett romlást. A mérce a valós bemenet (a BDB-adat rögzített, a lapi mérés minden egységét lefedi); minden mintát a valós adaton visszakerestem (`a gazda codex_ell.py-ja`, a 7 nézetes pillanatképen).

| # | Lelet | Sors |
|---|---|---|
| 1.1 | „holdtölte” igének minősül | elvetve: a valós adaton 9 „-lte” végű glossza, egyik sem változott |
| 1.2 | „talán” + egy szó elvész | elvetve: a valós adaton 0 előfordulás |
| 1.3 | „előtte” névutó | elvetve: a valós adaton minden változás ítélt, romlás nincs |
| 1.4 | „l.” szakaszbetűnek | **javítva** (`_GJ_KEZDET`; a független ellenőr 7. lelete is) |
| 1.5 | későbbi versfordítás megelőzi a meghatározást | elvetve: a valós adaton a változások mind ítéltek, romlás nincs |
| 1.6 | „főleg” megszorítás levágása | elvetve: a valós adaton 0 előfordulás |
| 1.7 | kétszeres levágás a „+” előtt | elvetve: a valós adaton 0 előfordulás |
| 1.8 | „-ni … -ról” vonzat levágása | elvetve: 2 egység, 1 változás (H0215 Niph'al ’’ → „megvilágosodni”, javulás) |
| 1.9 | nagybetűs megszorítás kiesik | elvetve: 44 egység, a 6 változás mind javulás-ítéletű |
| 1.10 | „-vel” igevég példatagnak | elvetve: a valós adaton 0 előfordulás |
| 1.11 | igehely utáni kétszavas versfordítás | **javítva** a kibontott címen (közös utószűrő); az összegzésen nem változott |
| 1.12 | „elöljáró nélkül” | elvetve: 2 egység, egyik sem változott (a régi lapon is így: lásd 5.) |
| 1.13 | egyenlőségjel zárójelben | elvetve: a valós adaton a változások mind ítéltek |
| 1.14 | „= névelővel” | elvetve: 10 egység, egyik sem változott |
| 2.1 | a kivétel kulcsa Strong nélkül | elvetve: mind a 24 kivétel-kulcs BDB-azonosítója egyetlen Stronghoz tartozik (gépi ellenőrzés) |
| 2.2 | a kivétel elavulhat forrásváltozáskor | elvetve: a nem üres kivételt a részlet-kapu (`JeloltHiba`) hangosan bukatja; az üres kivétel üres glosszát ad, hamis tartalmat nem; a lapi mérő minden futása látja |
| 3 | `_kibontott_cim` | rendben (a Codex sem talált romlást); a közös utószűrő azóta bent |
| 4.1 | a `֐-ﭏ` tartomány írásjeleket fog | ismert, követő tétel (az előd átadója: külön, mért kör; más sáv is érintett) |
| 4.2 | héber prezentációs alak a glosszában | elvetve: a 26 héber betűs glossza a régi lapon is így állt (lásd 5.) |
| 4.3 | `re.IGNORECASE` | elvetve: a valós adaton a változások mind ítéltek |
| 4.4 | bontott ékezet | elvetve: a forrás NFC (a lapgen bemeneti kapuja) |

## 5. Talált hiba (nem a pontcím-változásé; az orkesztrátor külön okként kezeli)

13 egységben (26 sor: összegzés és kibontott) vonzat-jegyzet áll a glossza helyén; a régi lapon is így:
H0213 BDB235 Qal/3 („siet, igyekszik, ל + főnévi igenév követi”), H0503 BDB504 -/1/b („׳א + más szám általában megelőzi”), H0541 BDB548 Pi'el/2 („…, mindig ל + suffixummal követi”), H2388 BDB2680 Qal/3 („szorít, sürget, עַל + infinitivus követi”), H3201 BDB3539 Qal/1/a („rendszerint utána לְ + infinitivus”), H3460 BDB8840 -/2 („יָהוּ+? Zebulon”), H3615 BDB4019 Pi'el/1/c („…, rendszerint utána ל + infinitivus”), H5838 BDB5978 -/9 és -/12 („יָה+? Zerubbábel”, „יָה+? Júda”), H7121 BDB7550 Qal/5/a, Qal/5/b, Qal/6/g („ל + személy”, „אֶל + személy”, „a dolgot jelölő ל +”), H7651 BDB8424 -/5 („׳שׁ + más szám”).

A független ellenőr további lelete (nem ennek a körnek az oka): H1869 BDB2009 „Qal 3” szakaszcím a „3. hímnemű” alakjelzőből (szakaszbontási hiba).

## 6. Nyitott

- A `֐-ﭏ` tartomány szűkítése (`kartya.py`, `szotari_glossza.py`, `lexikon_general.py`, `bdb_szokartya.py`, `olvasoi_kapu.py`): követő tétel, mért kör.
- A teljes push előtti kapu a végső fejen (helyi gépsor) és a független ellenőr 2. köre a különbségre (a DT-F241pb (1) feltétele szerint a 3.1 sorai egyenként).

## 7. A név szerinti kivételek kiváltása az okon (3. javítókör; a szerkesztő, 2026-12-14: „ugye nem a lapot igazitjuk? hanem az okot javitjuk.”)

*scope=a `_PONTCIM_REGI_KIMENET_KIVETEL`, `_PONTCIM_REGI_CIM_KIVETEL`, `_PONTCIM_REGI_FEJ_KIVETEL` minden kulcsa | forras=a lánc nyomkövetése kivételenként (a kivételek kikapcsolásával), `python eszkozok/pontcim_mero.py --lapi --alap naplok/F241_pontcim_lapi_alap.tsv --valtozasok naplok/F241_pontcim_lapi_valtozasok.tsv --kapu` (exit 0), `python eszkozok/hibaok_szamlalo.py --ok pontcim` (96) | ts=2026-12-14*

**Előtte → utána:** 28 kulcs (20 Strong; a brief számolásában 25) → 1 kulcs (H3334). A kódolás Sonnet-alágensben, szabályonként a HEAD lapi pillanatképéhez mérve; a tág változatok mellékváltozásai miatt R1, R4, R8, R11 szűkítve.

| Strong | egység | ok (a lánc eleme) | kiváltja | új kimenet |
|---|---|---|---|---|
| H4743 | BDB4792 Niph'al/4 | `_zarojelnel_csonka`: a héber elöljáró-zárójel („(בְּ)”) csonkának látszott | R1 szabály | a sorvadásról |
| H4464, H4709, H4853, H7667 | BDB4575 -/2, BDB7182 -/2, BDB5390 -/4, BDB8443 -/4 | `elso_szo`: a „talán / valószínűleg” előtag a tartalmas meghatározást is vitte; H7667-nél a sigla-zárójel („(Di Benn Steuern)”) vágott | R2 szabály | a régi szöveg (zaj nélkül) |
| H6343 | BDB6576 -/3 | `alany_ige`: a „-ként” szót igének vette | R3 | az istenség megjelöléseként |
| H3076 | BDB2106 -/8 | a héber előtag elnyelte a „(” jelet („(és így az összes következő)”) | R4 | egy zsidó századparancsnok, Jeruzsálem eleste után |
| H2628, H3886 | BDB2976 Qal, BDB4379 Qal | az egyetlen, igei elemű „-ról” használati tag a szakasz egész tartalma, a szűrő eldobta | R5 | a termést pusztító sáskákról; átvitt értelemben népekről, amelyek isznak |
| H3369 | BDB3702 Qal | `_rol_felsorolas_le`: a hosszú következő „-ról” tag (igehely előtt) nem látszott | R6 | csapdákat állít |
| H4191 | BDB4561 Hiph'il/1 | téves horgony: a gondolatjel utáni glossza a szakasz saját számjele előtt áll (a szülőé) | R7 | (üres) |
| H4529 | BDB4734 Hiph'il | `_pelda_farok_le`: rag nélküli példaszó igei tagok után („jég 147:18”) | R8 | feloldódni, olvadni késztet |
| H7139 | BDB7586 Qal | felszólító, kihagyásjellel csonkolt példavers-fordítás az imperativus után | R9 (szűkítve, lent) | (üres) |
| H8548 | BDB4540 -/2/c | `egyenlosegjel_utani_glossza` a rövid magyar zárójelnél vágott | R10 | napi (reggeli és esti) égőáldozat |
| H3227 | BDB3571 fej | `_fej_glossza`: a példát bevezető kettőspont utáni versfordítás | R11 | jobb kéz, jobbról |
| H6340 | BDB6574 Pu'al | forrás: a következő szócikk átcsúszott utalója („I, II. מַּח l. פחח.”) | B78 | szétszórt |
| H6626 | BDB6895 Qal | forrás: a fordítás elhagyta a „-ról”-t („of bread” → „kenyér”) | B78 | (üres, mint a régi) |
| H7502 | BDB8053 Pi'el | forrás: a „Pf. 1 s.” „s.”-ét a rövidítésfeloldás „south”-nak oldotta fel | B78 | (üres, mint a régi) |
| H7649 | BDB8156 -/2 | forrás: a melléknévi igenév („surfeited with trouble”) múlt idejű igeként fordítva | B78 | rossz értelemben, bajjal telve stb |
| **H3334 (marad)** | BDB7254 Qal | forrásszerkezet: a BDB a יָצַר alakjait a צָרַר I. B. részében tárgyalja; az összevont Qal-egység az A. („köt vagy felköt”) és a B. („szűkös…”) jelentést fogja össze | egyedi kivétel (integrátori döntés, 2026-12-14; `javitosor_ok.tsv`) | szűkös, szorongatott, szorult helyzetben van |

A B78-sorok (`adat/szotar_hu_javitas.tsv`, `F241-D20-PONTCIM`) szövegét az integrátor hagyta jóvá (2026-12-14, az angol forrással összevetve). A „south” hiba keresése: a teljes angol BDB-táblában (`konkordancia/BDB_teljes_unabridged.tsv`) az alakcímkéhez vagy számjegyhez tapadt „south” egyetlen helyen áll (`Perfect1south`, H7502): nincs külön rövidítésfeloldó-ok.

**A kiváltás mellékváltozásai (az új kimenet Opus-ítélete, `naplok/F241_pontcim_lapi_valtozasok.tsv`):** az R11 12 további fej-egységen a versfordítás vagy zaj helyére a szófaj-fej meghatározását teszi (H0525, H1252, H1297, H1999, H2303, H3125, H3574, H4315, H5636, H6309, H6436, H6956: 10 javulás, H3125 semleges; H6956 javulás); a B78 miatt H5391 („harap, főként kígyóról”) egy korábbi szabály kimenete. Összesen 29 új ítélet: 27 javulás, 2 semleges (H3125 fej, H3886), 0 romlás. Maradék zaj a javult fejeken (nem romlás, követő tétel): H2303 „…, csak constructus, felsőfokú értelemben”, H4315 „…, csak status constructus”, H5636 „…, szembeállítva ezzel”.

**Az R9 szűkítése (két mérce ütközése):** az első változat minden felszólító alakot üresre vett az imperativus + igehely után; ez a H7812/3 („hajolj le”) és a H2342/23 („várj sóvárogva”) sort is ürítette, amely a sorszintű ítélettáblában (`adat/pontcim_itelet.tsv`) `hiba` ítéletű, arany glosszával (EN „bow down”, „wait longingly”: a szótár saját meghatározása). Az adat az irányadó: az R9 csak a kihagyásjellel csonkolt idézetre él (H7139). Így a H2342, H2717, H7280, H7812, H2247 kimenete a korábbi marad.

**A 118 „-ról” egység (a sor 3. tétele; az orkesztrátor helyesbítése: a mérce a hat küszöbös lap):** újraszámolva 121 egység (107 Strong) — a fő ágon álló felsorolás-első „-ról” tag, amelyet a `_rol_felsorolas_le` ma csak a tartalékágon vág. A hat küszöbös lap (`adat/lap_kuszob.tsv`: ALVIL-001, ANTROP-001, HAMART-001, ISTENTISZT-001, TEREMT-001, TEREMT-002; a lap Strongjai: `adat/elofordulasok.tsv` + a lap 4. szakasza) közül egyen áll egy: **H8074 BDB8796 Qal/1 (HAMART-001, kiadott lap): „elpusztul, Támárról” → „elpusztul”**. Így ez a generátor befejezésének része, nem kiadás utáni munka.

## 8. A független ellenőr 3. köre (ELTÉRÉS: 4; a K-korlát utolsó köre) és a javítókör

*scope=3ae797501..333316ee4 | forras=fuggetlen-ellenor (Opus 5.5); utána `pontcim_mero.py --lapi … --kapu` (exit 0: 812 / 783 / 29 / 0, változatlan), `hibaok_szamlalo.py --ok pontcim` (96), `teszt_alaklista_glossza.py`, `teszt_pontcim_mero.py` OK | ts=2026-12-14*

Az ellenőr romlást nem talált; a lapi mérést, 12 ítéletmintát, a B78-sorokat az angol forrással, a számlálót és az R9 arany glosszáit igazolta. A négy eltérés:

| # | Lelet | Sors |
|---|---|---|
| 1 | Az R2 (`_vf_bizonytalan_meghatarozas`) nem szűk: bármely „talán/valószínűleg + 3–8 szó” jelöltet átenged | **javítva**: szerkezeti jegy kell (helynév-azonosítás, „…, azaz X”, záró „-ról/-ről” főnév, „mint tulajdonnév/helynév”); teszt: „valószínűleg a nép elhagyta őt” gyanús; a lapi kimenet nem változott |
| 2 | A mérő a `HIBA:<nézet>` / `HIBA` sort a megtartottak közé tette (látens) | **javítva**: a HIBA-sor a nézetéhez tartozik (`pontcim_mero.py`) |
| 3 | Az `=` ág zárójel-mintája vesszőt enged, a záró szűrő nem (látens) | **javítva**: a minta vessző nélküli; teszt |
| 4 | Elavult megjegyzés: „a H3369 ezért név szerinti kivétel” | **javítva** |

Nem ellenőrizhető (az ellenőr jelzése, a maradék az orkesztrátoré): az olvasó-szerver (`olvaso_szerver/blokkok.py`) és a `lexikon_general.py` a `versfordites_gyanus` nélkül hívja az `olvasoi_glossza` / `bdb_olvasoi_glossza` / `szofaj_fej_glossza` függvényt; az R2-sigla, az R4 és a Kt/Qr hatását ott a lapi mérő nem látja (a `teszt_futtat.py --diff` és a `teszt_szintek.py` zöld). Maradék zaj javult fejeken (nem romlás): H2303, H4315, H5636, H6956 „…, névelővel”.
