# NORMALIZALAS (C) felmérés — az 5 parkoló motívum bemenet-rétege, 2026-12-03

**Mért lelet:** mind az 5 parkoló motívum bukik a bemenet-rétegen: összesen **7 b-függvény** (KIRALY 2, ALVIL 0, MENNY 3, HODIT 1, TEREMT-002 1) és **47 szakasz-számítás + 2 szakaszkapu** bukik (az 5×19 számító szakaszból; közös gyökérokok miatt nem 49 független hiba), **39 B04-sor-hiba** (KIRALY 12, ALVIL 3, MENNY 2, HODIT 5, TEREMT-002 17) és **4 B47-hiba-sor** (ALVIL; a másik 4 motívumban a B47 rés-ciklus egyetlen hibán el sem indul). A B04 jelölés-ágak száma egyezik a tervvel (KIRALY 8, ALVIL 3, HODIT 4, TEREMT-002 TSK-s 3 = 18 sor), de **a tervben nem szereplő fajta is van**: TEREMT-002 13 további B04-jelölés-sora (`scan H8414`: „a szókeresés korpusza nem állapítható meg”), 6 B04-indoklás-sor (idézőjel a szövegben), 2 B76-sor, a B47 „rés forrása nem a motívum kézi forrása” 4 motívumban, MENNY-001 B03 `referencia:`, KIRALY B45, HODIT B18, két szakaszkapu-fajta (részletek: az összesítő).

Tartalmi ítélet (hiba-e egy lelet, javítandó-e az adat vagy a kód) nincs benne; csak a mért hibák.

## Hogyan mértem

- Alap: `origin/main` `8b1d0c3e` (a kért `a253ead2` leszármazottja); a saját ágam erre van átalapozva (1 helyi commit: `F241: a Fable-tanácsadó …`, ez nem része a méréseknek).
- Felmérő: `naplok/218C_ANTROP001_bemenet_felmeres.py` a `claude/218c-antrop-probalap` ágról (#1002), a `lapgen` b-függvényeit és a 19 számító szakaszt egyenként, a B04 és B47 ciklust soronként futtatja.
- Futtatás a helyi gép sorában, motívumonként: `python eszkozok/gepsor.py futtat -- python <felmeres> <worktree-gyökér> <ID>`; kb. 25 mp/motívum, 0 sorban-várakozás. **Python 3.14.7** (a helyi gép egyetlen Pythonja; a felmérő fejléce `~/py311`-et említ, a CI is 3.11) — a futások gond nélkül lefutottak, de a verziókülönbség hatását nem vizsgáltam.
- **Egyetlen eltérés a felméréstől.** A kiadott szkript a B47-ciklusban a `M.b47_resek(b, m)`-et védetlenül hívja (121. sor), ezért KIRALY-001-en **elszállt** (rc=1, traceback, kimenet nélkül: a `BemenetHiba` „B47: a(z) kivonat rés forrása … nem a motívum kézi forrása”). Ezért egy **másolatot** futtattam (`felmeres_mod.py`, a repón kívül, a kiadott fájl változatlan), amelyben ez az egy hívás `try/except`-be van csomagolva: hiba esetén egy `B47 resek` sort rögzít, és a rés-ciklus üres szótárral megy tovább. Más változtatás nincs. Következmény: ahol a `b47_resek` bukik (KIRALY, MENNY, HODIT, TEREMT-002), a rések soronkénti B47-vizsgálata **nem futott**, tehát a mögötte álló B47-hibák nem mértek.
- Az ANTROP-001-et nem futtattam újra (a mérése: `naplok/218C_ANTROP001_PROBALAP_2026-12-03.md`, #1002).
- Kódhoz, adathoz nem nyúltam; a szkriptek és a nyers TSV-kimenetek a scratchpadben vannak, nem a repóban.

Egy hiba a szakaszok közt többször jelenik meg (pl. a B47-rés hibája a `kivonat`, `miert_fontos`, `ertelmezes`, `modszertan`, `kolofon` szakaszban), mert ezek ugyanazt a bemenetet olvassák; a „szakasz-számítás bukás” ezért hatás-szám, nem független hibák száma.


## KIRALY-001

b-függvény bukás: **2**; szakasz-számítás/kapu bukás: **10** (a 19 számító szakaszból; kapu-hiba közte: 0); B04-sor-hiba: **12**; B47-hiba: **1**.


**b-függvények (bemenet-réteg)**

| hívás | hibaosztály | hibaszöveg (rövidítve) |
|---|---|---|
| `b45_kapcsolatok` | BemenetHiba | B45: 1Móz 14:18-20 → Zsolt 110:4: a(z) `funkcio` mező nem olvasói szöveg ('"'): a lap nem tisztít, a forrás javítandó |
| `b47_resek` | BemenetHiba | B47: a(z) kivonat rés forrása (tematikus_lezart/Melkizedek_tematikus.md) nem a motívum kézi forrása (motivumok/KIRALY-001.md) |

**Szakasz-számítások és szakaszkapuk**

| szakasz | réteg | hibaosztály | hibaszöveg (rövidítve) |
|---|---|---|---|
| `kivonat` | szamitas | BemenetHiba | B47: a(z) kivonat rés forrása (tematikus_lezart/Melkizedek_tematikus.md) nem a motívum kézi forrása (motivumok/KIRALY-001.md) |
| `dontesi_ut` | szamitas | BemenetHiba | B47: a(z) kivonat rés forrása (tematikus_lezart/Melkizedek_tematikus.md) nem a motívum kézi forrása (motivumok/KIRALY-001.md) |
| `kizart` | szamitas | BemenetHiba | B04: 1Kor 14:40: az indoklás nem olvasói szöveg ('"'): a lap nem tisztít, a forrás javítandó |
| `szocikkek` | szamitas | KapuHiba | KIRALY-001: a héber 4.6 szavankénti összege (9) eltér az 5. szakasz összesítésétől (7) |
| `miert_fontos` | szamitas | BemenetHiba | B47: a(z) kivonat rés forrása (tematikus_lezart/Melkizedek_tematikus.md) nem a motívum kézi forrása (motivumok/KIRALY-001.md) |
| `kereszthivatkozasok` | szamitas | BemenetHiba | B04: 1Kor 14:40: az indoklás nem olvasói szöveg ('"'): a lap nem tisztít, a forrás javítandó |
| `kapcsolatok` | szamitas | BemenetHiba | B45: 1Móz 14:18-20 → Zsolt 110:4: a(z) `funkcio` mező nem olvasói szöveg ('"'): a lap nem tisztít, a forrás javítandó |
| `ertelmezes` | szamitas | BemenetHiba | B47: a(z) kivonat rés forrása (tematikus_lezart/Melkizedek_tematikus.md) nem a motívum kézi forrása (motivumok/KIRALY-001.md) |
| `modszertan` | szamitas | BemenetHiba | B47: a(z) kivonat rés forrása (tematikus_lezart/Melkizedek_tematikus.md) nem a motívum kézi forrása (motivumok/KIRALY-001.md) |
| `kolofon` | szamitas | BemenetHiba | B47: a(z) kivonat rés forrása (tematikus_lezart/Melkizedek_tematikus.md) nem a motívum kézi forrása (motivumok/KIRALY-001.md) |

**B04, soronként (`adat/jeloltek.tsv` sorszám, igehely, melyik olvasó)**

| hely | hibaszöveg (rövidítve) |
|---|---|
| jeloltek.tsv:579 1Kor 14:40 (indoklas) | B04: 1Kor 14:40: az indoklás nem olvasói szöveg ('"'): a lap nem tisztít, a forrás javítandó |
| jeloltek.tsv:580 Kol 2:5 (indoklas) | B04: Kol 2:5: az indoklás nem olvasói szöveg ('"'): a lap nem tisztít, a forrás javítandó |
| jeloltek.tsv:581 Luk 1:8 (indoklas) | B04: Luk 1:8: az indoklás nem olvasói szöveg ('"'): a lap nem tisztít, a forrás javítandó |
| jeloltek.tsv:582 1Móz 14:22 (jeloles) | B04: 1Móz 14:22: a jelölés forrása nincs leképezve a 3. szakasz táblájára: nevesített tanító: Kenneth Copeland (napló 0. pont) |
| jeloltek.tsv:583 1Móz 14:23 (jeloles) | B04: 1Móz 14:23: a jelölés forrása nincs leképezve a 3. szakasz táblájára: nevesített tanító: Kenneth Copeland (napló 0. pont) |
| jeloltek.tsv:586 1Pét 2:9 (indoklas) | B76: KIRALY-001 1Pét 2:9: a lapra kerülő indoklásnak nincs olvasói alakja (hash 63601601f27f), és belső szót vagy egy fogalom második nevét hordoz (jelölt): az olvasói-indoklás táblába (B76) kell a kézzel írt olvasói mondat |
| jeloltek.tsv:590 2Móz 2:16 (jeloles) | B04: 2Móz 2:16: a jelölés forrása nincs leképezve a 3. szakasz táblájára: BDB H3548 »chieftain« (web_search, nem repó-forrás) |
| jeloltek.tsv:591 2Móz 3:1 (jeloles) | B04: 2Móz 3:1: a jelölés forrása nincs leképezve a 3. szakasz táblájára: BDB H3548 »chieftain« (web_search, nem repó-forrás) |
| jeloltek.tsv:592 2Móz 18:1 (jeloles) | B04: 2Móz 18:1: a jelölés forrása nincs leképezve a 3. szakasz táblájára: BDB H3548 »chieftain« (web_search, nem repó-forrás) |
| jeloltek.tsv:593 2Sám 8:18 (jeloles) | B04: 2Sám 8:18: a jelölés forrása nincs leképezve a 3. szakasz táblájára: BDB H3548 »chieftain« (web_search, nem repó-forrás) |
| jeloltek.tsv:594 2Sám 20:26 (jeloles) | B04: 2Sám 20:26: a jelölés forrása nincs leképezve a 3. szakasz táblájára: BDB H3548 »chieftain« (web_search, nem repó-forrás) |
| jeloltek.tsv:595 1Kir 4:5 (jeloles) | B04: 1Kir 4:5: a jelölés forrása nincs leképezve a 3. szakasz táblájára: BDB H3548 »chieftain« (web_search, nem repó-forrás) |

**B47 (a kézi rések forrássorai)**

| réteg | hely | hibaszöveg (rövidítve) |
|---|---|---|
| B47 resek | b47_resek (a rés-ciklus nem fut tovább) | B47: a(z) kivonat rés forrása (tematikus_lezart/Melkizedek_tematikus.md) nem a motívum kézi forrása (motivumok/KIRALY-001.md) |

## ALVIL-001

b-függvény bukás: **0**; szakasz-számítás/kapu bukás: **6** (a 19 számító szakaszból; kapu-hiba közte: 2); B04-sor-hiba: **3**; B47-hiba: **4**.


**b-függvények (bemenet-réteg)**

| hívás | hibaosztály | hibaszöveg (rövidítve) |
|---|---|---|
| — | — | nincs bukó b-függvény |

**Szakasz-számítások és szakaszkapuk**

| szakasz | réteg | hibaosztály | hibaszöveg (rövidítve) |
|---|---|---|---|
| `dontesi_ut` | szakaszkapu | KapuHiba | a vizsgálat számai nem egyeznek: 4 kizárt vers többször áll |
| `kizart` | szamitas | BemenetHiba | B04: 2Móz 12:29: a jelölés forrása nincs leképezve a 3. szakasz táblájára: F123 X.A Seol-scan, ±2 vers (2e. 4.): naplok/F123_adat_keszito.py seol_ablak 2 — scope=TAHOT-t… |
| `szocikkek` | szamitas | JeloltHiba | a(z) H7585 4 kibontott szakasza horgonnyal illesztett: a jelölése nincs portolva |
| `miert_fontos` | szamitas | BemenetHiba | B47: a kézi forrássor `forras=` értéke nem fájl és nem ismert beolvasási mód: 'LXX_OS/*.tsv' |
| `ertelmezes` | szamitas | BemenetHiba | B47: a kézi forrássor 'LXX_OS/psalms-lxx.tsv' fájlja nem egyértelmű jegyzékbeli bemenet (0 találat), és nincs `kezi_forrasfajl` névtábla-sora |
| `kizarasok_melleklet` | szakaszkapu | KapuHiba | a vizsgálat számai nem egyeznek: 4 kizárt vers többször áll |

**B04, soronként (`adat/jeloltek.tsv` sorszám, igehely, melyik olvasó)**

| hely | hibaszöveg (rövidítve) |
|---|---|
| jeloltek.tsv:699 2Móz 12:29 (jeloles) | B04: 2Móz 12:29: a jelölés forrása nincs leképezve a 3. szakasz táblájára: F123 X.A Seol-scan, ±2 vers (2e. 4.): naplok/F123_adat_keszito.py seol_ablak 2 — scope=TAHOT-teljes, horgony ±2 vers azo |
| jeloltek.tsv:700 Zsolt 49:10 (jeloles) | B04: Zsolt 49:10: a jelölés forrása nincs leképezve a 3. szakasz táblájára: F123 X.A Seol-scan, ±2 vers (2e. 4.): naplok/F123_adat_keszito.py seol_ablak 2 — scope=TAHOT-teljes, horgony ±2 vers azo |
| jeloltek.tsv:701 Zsolt 107:18 (jeloles) | B04: Zsolt 107:18: a jelölés forrása nincs leképezve a 3. szakasz táblájára: F123 X.A Seol-scan, ±2 vers (2e. 4.): naplok/F123_adat_keszito.py seol_ablak 2 — scope=TAHOT-teljes, horgony ±2 vers azo |

**B47 (a kézi rések forrássorai)**

| réteg | hely | hibaszöveg (rövidítve) |
|---|---|---|
| B47 sor | rés miert_fontos, 9. sor | B47: a kézi forrássor `forras=` értéke nem fájl és nem ismert beolvasási mód: 'LXX_OS/*.tsv' |
| B47 rés | miert_fontos | B47: a kézi forrássor `forras=` értéke nem fájl és nem ismert beolvasási mód: 'LXX_OS/*.tsv' |
| B47 sor | rés ertelmezes, 15. sor | B47: a kézi forrássor 'LXX_OS/psalms-lxx.tsv' fájlja nem egyértelmű jegyzékbeli bemenet (0 találat), és nincs `kezi_forrasfajl` névtábla-sora |
| B47 rés | ertelmezes | B47: a kézi forrássor 'LXX_OS/psalms-lxx.tsv' fájlja nem egyértelmű jegyzékbeli bemenet (0 találat), és nincs `kezi_forrasfajl` névtábla-sora |

## MENNY-001

b-függvény bukás: **3**; szakasz-számítás/kapu bukás: **14** (a 19 számító szakaszból; kapu-hiba közte: 0); B04-sor-hiba: **2**; B47-hiba: **1**.


**b-függvények (bemenet-réteg)**

| hívás | hibaosztály | hibaszöveg (rövidítve) |
|---|---|---|
| `b03_elofordulasok` | BemenetHiba | B03: ismeretlen hordozó-előtag: `referencia:` (MENNY-001, Júd 1:6). A hordozó elem Strong-szám(ok), kézzel elnevezett szópár vagy `tematikus:` kezdetű tematikus hely lehet; más fajtát a lap nem tud megnevezni,… |
| `b47_resek` | BemenetHiba | B47: a(z) kivonat rés forrása (tematikus_lezart/Isten_fiai_Nefilim_Gibborim_tematikus.md) nem a motívum kézi forrása (motivumok/MENNY-001.md) |
| `b05_teljesseg` | BemenetHiba | B03: ismeretlen hordozó-előtag: `referencia:` (MENNY-001, Júd 1:6). A hordozó elem Strong-szám(ok), kézzel elnevezett szópár vagy `tematikus:` kezdetű tematikus hely lehet; más fajtát a lap nem tud megnevezni,… |

**Szakasz-számítások és szakaszkapuk**

| szakasz | réteg | hibaosztály | hibaszöveg (rövidítve) |
|---|---|---|---|
| `kivonat` | szamitas | BemenetHiba | B47: a(z) kivonat rés forrása (tematikus_lezart/Isten_fiai_Nefilim_Gibborim_tematikus.md) nem a motívum kézi forrása (motivumok/MENNY-001.md) |
| `dontesi_ut` | szamitas | BemenetHiba | B03: ismeretlen hordozó-előtag: `referencia:` (MENNY-001, Júd 1:6). A hordozó elem Strong-szám(ok), kézzel elnevezett szópár vagy `tematikus:` kezdetű tematikus hely leh… |
| `elofordulasok` | szamitas | BemenetHiba | B03: ismeretlen hordozó-előtag: `referencia:` (MENNY-001, Júd 1:6). A hordozó elem Strong-szám(ok), kézzel elnevezett szópár vagy `tematikus:` kezdetű tematikus hely leh… |
| `kizart` | szamitas | BemenetHiba | B03: ismeretlen hordozó-előtag: `referencia:` (MENNY-001, Júd 1:6). A hordozó elem Strong-szám(ok), kézzel elnevezett szópár vagy `tematikus:` kezdetű tematikus hely leh… |
| `szocikkek` | szamitas | BemenetHiba | B03: ismeretlen hordozó-előtag: `referencia:` (MENNY-001, Júd 1:6). A hordozó elem Strong-szám(ok), kézzel elnevezett szópár vagy `tematikus:` kezdetű tematikus hely leh… |
| `miert_fontos` | szamitas | BemenetHiba | B47: a(z) kivonat rés forrása (tematikus_lezart/Isten_fiai_Nefilim_Gibborim_tematikus.md) nem a motívum kézi forrása (motivumok/MENNY-001.md) |
| `lxx` | szamitas | BemenetHiba | B03: ismeretlen hordozó-előtag: `referencia:` (MENNY-001, Júd 1:6). A hordozó elem Strong-szám(ok), kézzel elnevezett szópár vagy `tematikus:` kezdetű tematikus hely leh… |
| `kereszthivatkozasok` | szamitas | BemenetHiba | B03: ismeretlen hordozó-előtag: `referencia:` (MENNY-001, Júd 1:6). A hordozó elem Strong-szám(ok), kézzel elnevezett szópár vagy `tematikus:` kezdetű tematikus hely leh… |
| `kapcsolatok` | szamitas | BemenetHiba | B03: ismeretlen hordozó-előtag: `referencia:` (MENNY-001, Júd 1:6). A hordozó elem Strong-szám(ok), kézzel elnevezett szópár vagy `tematikus:` kezdetű tematikus hely leh… |
| `hatastortenet` | szamitas | BemenetHiba | B03: ismeretlen hordozó-előtag: `referencia:` (MENNY-001, Júd 1:6). A hordozó elem Strong-szám(ok), kézzel elnevezett szópár vagy `tematikus:` kezdetű tematikus hely leh… |
| `ertelmezes` | szamitas | BemenetHiba | B47: a(z) kivonat rés forrása (tematikus_lezart/Isten_fiai_Nefilim_Gibborim_tematikus.md) nem a motívum kézi forrása (motivumok/MENNY-001.md) |
| `modszertan` | szamitas | BemenetHiba | B47: a(z) kivonat rés forrása (tematikus_lezart/Isten_fiai_Nefilim_Gibborim_tematikus.md) nem a motívum kézi forrása (motivumok/MENNY-001.md) |
| `kolofon` | szamitas | BemenetHiba | B47: a(z) kivonat rés forrása (tematikus_lezart/Isten_fiai_Nefilim_Gibborim_tematikus.md) nem a motívum kézi forrása (motivumok/MENNY-001.md) |
| `kizarasok_melleklet` | szamitas | BemenetHiba | B03: ismeretlen hordozó-előtag: `referencia:` (MENNY-001, Júd 1:6). A hordozó elem Strong-szám(ok), kézzel elnevezett szópár vagy `tematikus:` kezdetű tematikus hely leh… |

**B04, soronként (`adat/jeloltek.tsv` sorszám, igehely, melyik olvasó)**

| hely | hibaszöveg (rövidítve) |
|---|---|
| jeloltek.tsv:16 Mt 24:38 (indoklas) | B04: Mt 24:38: az indoklás nem olvasói szöveg ('study'): a lap nem tisztít, a forrás javítandó |
| jeloltek.tsv:17 Luk 17:27 (indoklas) | B04: Luk 17:27: az indoklás nem olvasói szöveg ('study'): a lap nem tisztít, a forrás javítandó |

**B47 (a kézi rések forrássorai)**

| réteg | hely | hibaszöveg (rövidítve) |
|---|---|---|
| B47 resek | b47_resek (a rés-ciklus nem fut tovább) | B47: a(z) kivonat rés forrása (tematikus_lezart/Isten_fiai_Nefilim_Gibborim_tematikus.md) nem a motívum kézi forrása (motivumok/MENNY-001.md) |

## HODIT-001

b-függvény bukás: **1**; szakasz-számítás/kapu bukás: **9** (a 19 számító szakaszból; kapu-hiba közte: 0); B04-sor-hiba: **5**; B47-hiba: **1**.


**b-függvények (bemenet-réteg)**

| hívás | hibaosztály | hibaszöveg (rövidítve) |
|---|---|---|
| `b47_resek` | BemenetHiba | B47: a(z) kivonat rés forrása (tematikus_lezart/Rafaim_tematikus.md) nem a motívum kézi forrása (motivumok/HODIT-001.md) |

**Szakasz-számítások és szakaszkapuk**

| szakasz | réteg | hibaosztály | hibaszöveg (rövidítve) |
|---|---|---|---|
| `kivonat` | szamitas | BemenetHiba | B47: a(z) kivonat rés forrása (tematikus_lezart/Rafaim_tematikus.md) nem a motívum kézi forrása (motivumok/HODIT-001.md) |
| `dontesi_ut` | szamitas | BemenetHiba | B47: a(z) kivonat rés forrása (tematikus_lezart/Rafaim_tematikus.md) nem a motívum kézi forrása (motivumok/HODIT-001.md) |
| `kizart` | szamitas | BemenetHiba | B04: 1Móz 14:6: a jelölés forrása nincs leképezve a 3. szakasz táblájára: study 1. pont táblázata (kontextuális sor) |
| `szocikkek` | szamitas | GerincHiba | B18: a(z) H5303 fejének alapjelentésében héber betű, szám vagy átírási jel áll („óriások, a ᵐ5 szerint γίγαντες, így ᵑ9 ᵑ6; הַנְּפִלִים 1Móz 6:4”); a szöveg a 4.2 kártya… |
| `miert_fontos` | szamitas | BemenetHiba | B47: a(z) kivonat rés forrása (tematikus_lezart/Rafaim_tematikus.md) nem a motívum kézi forrása (motivumok/HODIT-001.md) |
| `lxx` | szamitas | BemenetHiba | 5.: a motívumnak nincs görög szava; a régi lánc erre más mondatot írt (`lxx_olvasoi`, görög szó nélkül): az ág nincs portolva |
| `ertelmezes` | szamitas | BemenetHiba | B47: a(z) kivonat rés forrása (tematikus_lezart/Rafaim_tematikus.md) nem a motívum kézi forrása (motivumok/HODIT-001.md) |
| `modszertan` | szamitas | BemenetHiba | B47: a(z) kivonat rés forrása (tematikus_lezart/Rafaim_tematikus.md) nem a motívum kézi forrása (motivumok/HODIT-001.md) |
| `kolofon` | szamitas | BemenetHiba | B47: a(z) kivonat rés forrása (tematikus_lezart/Rafaim_tematikus.md) nem a motívum kézi forrása (motivumok/HODIT-001.md) |

**B04, soronként (`adat/jeloltek.tsv` sorszám, igehely, melyik olvasó)**

| hely | hibaszöveg (rövidítve) |
|---|---|
| jeloltek.tsv:221 1Móz 14:6 (jeloles) | B04: 1Móz 14:6: a jelölés forrása nincs leképezve a 3. szakasz táblájára: study 1. pont táblázata (kontextuális sor) |
| jeloltek.tsv:221 1Móz 14:6 (indoklas) | B04: 1Móz 14:6: az indoklás nem olvasói szöveg ('"'): a lap nem tisztít, a forrás javítandó |
| jeloltek.tsv:222 5Móz 2:10 (jeloles) | B04: 5Móz 2:10: a jelölés forrása nincs leképezve a 3. szakasz táblájára: TAHOT_kivonat.tsv visszakeresés (eszkozok/f3_2_betoltes.py), retroaktív F3.2 betöltés |
| jeloltek.tsv:223 5Móz 2:21 (jeloles) | B04: 5Móz 2:21: a jelölés forrása nincs leképezve a 3. szakasz táblájára: TAHOT_kivonat.tsv visszakeresés (eszkozok/f3_2_betoltes.py), retroaktív F3.2 betöltés |
| jeloltek.tsv:224 2Sám 21:15 (jeloles) | B04: 2Sám 21:15: a jelölés forrása nincs leképezve a 3. szakasz táblájára: TAHOT_kivonat.tsv visszakeresés (eszkozok/f3_2_betoltes.py), retroaktív F3.2 betöltés |

**B47 (a kézi rések forrássorai)**

| réteg | hely | hibaszöveg (rövidítve) |
|---|---|---|
| B47 resek | b47_resek (a rés-ciklus nem fut tovább) | B47: a(z) kivonat rés forrása (tematikus_lezart/Rafaim_tematikus.md) nem a motívum kézi forrása (motivumok/HODIT-001.md) |

## TEREMT-002

b-függvény bukás: **1**; szakasz-számítás/kapu bukás: **10** (a 19 számító szakaszból; kapu-hiba közte: 0); B04-sor-hiba: **17**; B47-hiba: **1**.


**b-függvények (bemenet-réteg)**

| hívás | hibaosztály | hibaszöveg (rövidítve) |
|---|---|---|
| `b47_resek` | BemenetHiba | B47: a(z) tanitoi rés forrása (motivumok/naplok/TEREMT-002_tanitoi_kereses.md) nem a motívum kézi forrása (motivumok/TEREMT-002.md) |

**Szakasz-számítások és szakaszkapuk**

| szakasz | réteg | hibaosztály | hibaszöveg (rövidítve) |
|---|---|---|---|
| `kivonat` | szamitas | BemenetHiba | B47: a(z) tanitoi rés forrása (motivumok/naplok/TEREMT-002_tanitoi_kereses.md) nem a motívum kézi forrása (motivumok/TEREMT-002.md) |
| `dontesi_ut` | szamitas | BemenetHiba | B47: a(z) tanitoi rés forrása (motivumok/naplok/TEREMT-002_tanitoi_kereses.md) nem a motívum kézi forrása (motivumok/TEREMT-002.md) |
| `kizart` | szamitas | BemenetHiba | B04: 1Sám 12:21: a szókeresés korpusza nem állapítható meg: scan H8414 |
| `szocikkek` | szamitas | BemenetHiba | 5.: a motívumnak nincs görög szava; a régi lánc erre más mondatot írt (`lxx_olvasoi`, görög szó nélkül): az ág nincs portolva |
| `miert_fontos` | szamitas | BemenetHiba | B47: a(z) tanitoi rés forrása (motivumok/naplok/TEREMT-002_tanitoi_kereses.md) nem a motívum kézi forrása (motivumok/TEREMT-002.md) |
| `lxx` | szamitas | BemenetHiba | 5.: a motívumnak nincs görög szava; a régi lánc erre más mondatot írt (`lxx_olvasoi`, görög szó nélkül): az ág nincs portolva |
| `kereszthivatkozasok` | szamitas | BemenetHiba | B76: TEREMT-002 Mt 24:29: a lapra kerülő indoklásnak nincs olvasói alakja (hash 341dd273fa5f), és belső szót vagy egy fogalom második nevét hordoz (fölérendelt fogalom (… |
| `ertelmezes` | szamitas | BemenetHiba | B47: a(z) tanitoi rés forrása (motivumok/naplok/TEREMT-002_tanitoi_kereses.md) nem a motívum kézi forrása (motivumok/TEREMT-002.md) |
| `modszertan` | szamitas | BemenetHiba | B47: a(z) tanitoi rés forrása (motivumok/naplok/TEREMT-002_tanitoi_kereses.md) nem a motívum kézi forrása (motivumok/TEREMT-002.md) |
| `kolofon` | szamitas | BemenetHiba | B47: a(z) tanitoi rés forrása (motivumok/naplok/TEREMT-002_tanitoi_kereses.md) nem a motívum kézi forrása (motivumok/TEREMT-002.md) |

**B04, soronként (`adat/jeloltek.tsv` sorszám, igehely, melyik olvasó)**

| hely | hibaszöveg (rövidítve) |
|---|---|
| jeloltek.tsv:281 1Sám 12:21 (jeloles) | B04: 1Sám 12:21: a szókeresés korpusza nem állapítható meg: scan H8414 |
| jeloltek.tsv:282 5Móz 32:10 (jeloles) | B04: 5Móz 32:10: a szókeresés korpusza nem állapítható meg: scan H8414 |
| jeloltek.tsv:284 Jób 6:18 (jeloles) | B04: Jób 6:18: a szókeresés korpusza nem állapítható meg: scan H8414 |
| jeloltek.tsv:285 Jób 12:24 (jeloles) | B04: Jób 12:24: a szókeresés korpusza nem állapítható meg: scan H8414 |
| jeloltek.tsv:286 Jób 26:7 (jeloles) | B04: Jób 26:7: a TSK-ajánlással együtt álló szókeresés nincs leképezve: scan H8414; TSK 1Móz 1:2 (Votes=35) |
| jeloltek.tsv:287 Zsolt 107:40 (jeloles) | B04: Zsolt 107:40: a szókeresés korpusza nem állapítható meg: scan H8414 |
| jeloltek.tsv:288 Ézs 24:10 (jeloles) | B04: Ézs 24:10: a TSK-ajánlással együtt álló szókeresés nincs leképezve: scan H8414; TSK Ézs 34:11 (Votes=2) |
| jeloltek.tsv:289 Ézs 29:21 (jeloles) | B04: Ézs 29:21: a szókeresés korpusza nem állapítható meg: scan H8414 |
| jeloltek.tsv:291 Ézs 40:17 (jeloles) | B04: Ézs 40:17: a szókeresés korpusza nem állapítható meg: scan H8414 |
| jeloltek.tsv:292 Ézs 40:23 (jeloles) | B04: Ézs 40:23: a szókeresés korpusza nem állapítható meg: scan H8414 |
| jeloltek.tsv:293 Ézs 41:29 (jeloles) | B04: Ézs 41:29: a szókeresés korpusza nem állapítható meg: scan H8414 |
| jeloltek.tsv:294 Ézs 44:9 (jeloles) | B04: Ézs 44:9: a szókeresés korpusza nem állapítható meg: scan H8414 |
| jeloltek.tsv:295 Ézs 45:18 (jeloles) | B04: Ézs 45:18: a TSK-ajánlással együtt álló szókeresés nincs leképezve: scan H8414; TSK 1Móz 1:2 (Votes=55) |
| jeloltek.tsv:296 Ézs 45:19 (jeloles) | B04: Ézs 45:19: a szókeresés korpusza nem állapítható meg: scan H8414 |
| jeloltek.tsv:297 Ézs 49:4 (jeloles) | B04: Ézs 49:4: a szókeresés korpusza nem állapítható meg: scan H8414 |
| jeloltek.tsv:298 Ézs 59:4 (jeloles) | B04: Ézs 59:4: a szókeresés korpusza nem állapítható meg: scan H8414 |
| jeloltek.tsv:305 Mt 24:29 (indoklas) | B76: TEREMT-002 Mt 24:29: a lapra kerülő indoklásnak nincs olvasói alakja (hash 341dd273fa5f), és belső szót vagy egy fogalom második nevét hordoz (fölérendelt fogalom (a lapon: tágabb kör)): az olvasói-indoklás táblába (B76) kel… |

**B47 (a kézi rések forrássorai)**

| réteg | hely | hibaszöveg (rövidítve) |
|---|---|---|
| B47 resek | b47_resek (a rés-ciklus nem fut tovább) | B47: a(z) tanitoi rés forrása (motivumok/naplok/TEREMT-002_tanitoi_kereses.md) nem a motívum kézi forrása (motivumok/TEREMT-002.md) |

## Összesítő: hibafajta × motívum

Egység: B04/B47-nél **sor**, a többinél a **bukó szakasz-számítás/b-függvény** (a ‚→’ mögött a hatás). A „terv” oszlop az `NORMALIZALAS_TERV_2026-12-03.md` (integrátor, ed895d13) mérésére mutat: B04 25 sor (8 ág + 1 aleset), B65 15 címke, B47 3 sor (ANTROP), a többi parkoló nem mérve.

| hibafajta | KIRALY | ALVIL | MENNY | HODIT | TEREMT-002 | a tervhez képest |
|---|---|---|---|---|---|---|
| B04 jelölés: forrás nincs leképezve (nevesített tanító 2, BDB 6 / Seol-ablak 3 / „study 1. pont táblázata” 1 + visszakeresés 3) | 8 | 3 | 0 | 4 | 0 | **terv szerinti** (a „study táblázata (kontextuális sor)” sor a terv „döntési fájl/tanulmány” ágának feleltethető — ezt nem döntöm el) |
| B04 jelölés: TSK-ajánlással együtt álló szókeresés | 0 | 0 | 0 | 0 | 3 | **terv szerinti** (az aleset) |
| B04 jelölés: „a szókeresés korpusza nem állapítható meg: scan H8414” | 0 | 0 | 0 | 0 | 13 | **ÚJ**: a terv TEREMT-002-re 3 sort mér, itt 16 jelölés-sor bukik |
| B04 indoklás: „az indoklás nem olvasói szöveg” (a hibaszöveg a kifogásolt karaktert `'"'`, `'study'` mutatja; a sorokban idézőjel áll: pl. `nem "Melkizedek-rendi"`, `'Isten fiai kiléte'`) | 3 (+2 szakasz) | 0 | 2 | 1 | 0 | **ÚJ**: a terv a jelölés-ágat méri, az indoklás-bontást nem |
| B76: a lapra kerülő indoklásnak nincs olvasói alakja | 1 | 0 | 0 | 0 | 1 (+1 szakasz) | **ÚJ** |
| B47: a rés forrása (`tematikus_lezart/…` vagy `motivumok/naplok/…`) nem a motívum kézi forrása | 1 b-fv → 6 szakasz | 0 | 1 b-fv → 5 szakasz | 1 b-fv → 6 szakasz | 1 b-fv → 6 szakasz | **ÚJ** (a terv: a többi parkoló nem mérve); ezen a ponton a soronkénti B47-vizsgálat nem fut |
| B47: kézi forrássor `forras=` nem fájl / nem jegyzékbeli bemenet (`LXX_OS/*.tsv`, `LXX_OS/psalms-lxx.tsv`) | 0 | 2 sor + 2 rés → 2 szakasz | 0 | 0 | 0 | **ismert fajta**, új motívumon (a terv ANTROP 3 sora ugyanez a `LXX_OS/…` minta) |
| B03: ismeretlen hordozó-előtag `referencia:` (MENNY-001, Júd 1:6) | 0 | 0 | 2 b-fv (b03, b05) → 9 szakasz | 0 | 0 | **ÚJ** |
| B45: a `funkcio` mező nem olvasói szöveg (1Móz 14:18-20 → Zsolt 110:4) | 1 b-fv → 2 szakasz | 0 | 0 | 0 | 0 | **ÚJ** |
| B18: a H5303 alapjelentésében héber/átírási jel | 0 | 0 | 0 | 1 szakasz | 0 | **ÚJ** |
| szakaszkapu: a 4.6 szavankénti összege (9) ≠ az 5. szakasz összesítése (7) | 1 szakasz | 0 | 0 | 0 | 0 | **ÚJ** |
| szakaszkapu: „a vizsgálat számai nem egyeznek: 4 kizárt vers többször áll” | 0 | 2 szakasz | 0 | 0 | 0 | **ÚJ** |
| „nincs portolva”: `lxx` szakasz görög szó nélkül (HODIT, TEREMT-002) / szócikk-szakasz horgonnyal illesztett jelölése (ALVIL) | 0 | 1 szakasz | 0 | 1 szakasz | 2 szakasz | a terv a 16 „nincs portolva” helyet általában említi; a **motívumonkénti hatás** itt új adat |
| B65 ok_cella címke | nem mért | nem mért | nem mért | nem mért | nem mért | a felmérő nem olvassa; a terv 15 címkéje változatlan |

Összes bukás motívumonként (réteg szerint): KIRALY: 2 b-fv, 10 szakasz, 12 B04-sor, 1 B47-resek; ALVIL: 0 b-fv, 4 szakasz + 2 kapu, 3 B04-sor, 2 B47-sor + 2 B47-rés; MENNY: 3 b-fv, 14 szakasz, 2 B04-sor, 1 B47-resek; HODIT: 1 b-fv, 9 szakasz, 5 B04-sor, 1 B47-resek; TEREMT-002: 1 b-fv, 10 szakasz, 17 B04-sor, 1 B47-resek.

Nyers kimenetek (motívumonként, a szkript TSV-je) a scratchpadben vannak (`…\scratchpad\<ID>.tsv`); a fenti szakaszok ezekből készültek.

nem mért réteg: megjelenítés, olvasói kapu; a szakaszon belül az első hiba eltakarja a mögötte állót
