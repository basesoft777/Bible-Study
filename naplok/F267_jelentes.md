# F267 — a három próbalap friss, nem javító átolvasása, a hibafajták súlyosság szerint (241 Z19): jelentés

**A szerkesztő szava:** „a generátor javitási módszere kell” / „Igen, így” / „a generátornál nem, tudom elfogadni hogy ilyen hosszú a folyamat” — a mért eredmény: a három lapon **309 hibás hely** van (282 kiírt + 27 csak számmal jelzett), **134 hibafajtában** (forráskulcs × értékosztály × jelleg). Súlyosság szerint (a fajta súlya a legsúlyosabb helyéé): **S1 48 fajta / 86 hely, S2 40 / 128, S3 24 / 67, S4 22 / 28**. Ebből indulhat a Z20 hibafajtánkénti javítása.
- A hét kapu **8 fajtát** fog meg, a kiírt helyekből **39/282**-t (S1: 2/85, S2: 33/98, S3: 3/65, S4: 1/34).
- A 176 TUDOMANYOS kapu-találatból **95 zaj** (ALLITAS_SZAM 39/42, ISMETLES 49/49, SZAMKEZDET 3/3, SZAM_EGYEZTETES 4/15) és **81 valódi**; ebből **14**-et az olvasás nem jelölt.
- Az olvasók **21 külső ítéletéből 11 maradt** lap-hibának: 8-at a repó adata igazol, 3 adat-eredetű (a lap hűen adja a hibás BDB-adatot; N-F267a). 3 kiesett (a lap egyezik az adattal), 6 ellenőrizetlen kézi tábla-sor, 1 adatból nem eldönthető.

**Mért lelet:** 309 hely / 134 hibafajta, S1 86 hely (48 fajta). Kapu fogja a 134 fajtából 8-at, a 85 kiírt S1-helyből 2-t. Egyetlen prózamező, a kizárt helyek indoklása (`proza:indoklas_kh`), 112 helyet ad (36%), 12 fajtában.

*FELADATOK #267 · a #241 Z19 lépése · alap: DT1053, DT1064, DT1065 · brief: `F267_FRISSOLVASO_BRIEF.md` (befogadó PR #1042) · ág: `claude/f267-z19-friss-olvaso` · gép: VPS · modell: claude-opus-5-5 (a session és mind a 8 olvasó alágens), medium effort*

## 0. Egyeztetett eltérés a brieftől

- **Az olvasott lap nem a main `lexikon/` fájlja, hanem a mai generátor kimenete** (`~/.pardes/f267_gyors/lexikon/<ID>_TUDOMANYOS.md`). Integrátori döntés (2026-12-06, SendMessage). Indoka: a main lapjai régiek (utolsó változásuk: TEREMT 273564b0, 2026-11-05; HAMART 1239dc82, 2026-11-30; ISTENTISZT 4c8a913e, 2026-11-12), a Z20 és a kapuk viszont a mai generátor kimenetét mérik.
  - Az eltérés nagy: TEREMT 910 / 1332 sor, HAMART 487 / 402 ezer bájt, ISTENTISZT 2025 / 1647 sor.
  - A brief „a main mai állapota” fordulatát az integrátor így értelmezte: „a main mai generátorának kimenete”.
- A main lapján már futó 7 olvasó alágenst leállítottam; a félkész kimenetüket olvasatlanul töröltem, semmit nem használtam fel belőle.
- A gyors próba a gép sorában újrafutott (`--kizarolagos`, main 908ba9b7 + az ág fejléc-commitja, f54ee218). A `--osszevet ~/.pardes/gyors_proba` szerint a három TUDOMANYOS lap „a ts=b:… hash-jegyektől eltekintve azonos: más bemeneti hash”, a KIZARASOK bájtra azonos; a hash a `DONTESEK.md` változása miatt tér el.
- **A külső ítéletek adat-összevetése** (integrátori döntés a szerkesztő aggálya nyomán, 2026-12-06). A szerkesztő aggálya: „ha ezt a model menet közben akarja kitalálni”. A döntés: versszámozást, igehely-átszámolást és évszámot modell nem ítélhet meg emlékezetből; minden ilyen találat a repó adatával vetendő össze (1. szakasz, F).

## 1. A menet

**(A) Részekre bontás.** *scope=a három lap, ~/.pardes/f267_gyors | forras=címsoros bontó szkript (#, ##, ### határon, legfeljebb 120 000 karakter/rész) | ts=2026-12-06*

| rész | sorok | karakter | első címsor |
|---|---|---|---|
| TEREMT-001_r01 | 1–1031 | 119 280 | # 📖 Tehóm … a mélység motívuma |
| TEREMT-001_r02 | 1032–1332 | 49 432 | ### Minősítés |
| HAMART-001_r01 | 1–642 | 94 683 | # 📖 A bűn következményeinek gyűrűzése … |
| HAMART-001_r02 | 643–1276 | 75 409 | ## 3. Kizárt és vizsgált helyek |
| HAMART-001_r03 | 1277–2559 | 117 658 | ### Héber szavak: אָבַל, אֲדָמָה, אָלָה |
| HAMART-001_r04 | 2560–3271 | 77 662 | ### Minősítés |
| ISTENTISZT-001_r01 | 1–1000 | 113 133 | # 📖 Segítségül hívni az Úr nevét |
| ISTENTISZT-001_r02 | 1001–1647 | 71 540 | ### A motívum egészére vonatkozó adatok |

- A szkript laponként igazolja, hogy a részek sorai együtt hézag és átfedés nélkül a lap minden sorát adják (1332 + 3271 + 1647 sor), a Tartalomjegyzékkel, a Jelmagyarázattal és a Kolofonnal együtt.
- Minden részt egy friss opus alágens olvasott, azonos utasítással: a brief súlyossága és sorformátuma, és a függetlenségi tiltólista (F266-jelentés, F241-irányítás, leltár, kapuk, nyom, a repó elavult `lexikon/`-ja).
- Nyers lapszöveg nem került a fő szálba, csak a találatsorok.

**(B) Találatok és idézet-ellenőrzés.** *scope=8 rész | forras=`naplok/F267_olvasoi_talalatok.tsv` | ts=2026-12-06*
- 294 sor: 292 hely és 2 `ISMETLODO` összesítő sor. A 30-nál többször előforduló minta 30 helye külön sorba került, a többi csak darabszámmal: HAMART r02, „a H/Gnnnn szót fordítja” (az összesítő sor szerint 56 hely, ebből 30 kiírt) és „ezekben a versekben” egyversű sorban (31 hely, 30 kiírt). A csak számmal jelzett 27 (26 + 1) hely is beleszámít; a Strong-fajta (HF49) így 58 hely: 32 kiírt (a 30 és két rokon sor) + 26.
- Idézet-ellenőrzés: mind a 292 idézet szó szerint megvan a jelzett lapsorban, **0 sor esett ki**.
- Laponként: TEREMT 50, HAMART 192 (+27), ISTENTISZT 50 kiírt hely.
- A lista lezárása a kapuk megnyitása előtt történt (407ed69e).
- A külső ítéletek adat-összevetése (F) után 10 kiírt hely nem lap-hiba. Ezek a TSV-ben maradnak az ítéletükkel, a fajtákból és a számokból kimaradnak: 292 − 10 = 282.

**(C) Forrás-hozzárendelés a nyomból.** Minden idézet kezdetéhez a nyomfájl legbelső `hely`-sora adja a sablonkulcsot vagy prózamezőt és a hívás értékosztályát.
- 9 hely forrása csak átfedésből jön (`fajtak` oszlop `;atfedes`): az idézet táblajellel vagy jegyzetjellel kezdődik, de az átfedő helyek közül egyetlen legbelső marad.
- **3 hely ismeretlen forrású** (ISTENTISZT 124, 922, 1230): több átfedő kulcs, nem találgatok.
- Javítás a lezárás után: az F241-K1 sora a STRONG_SZO-t `proza:indoklas_kh`-hoz köti, én az első futásban `s6.indok`-ot kaptam. Az ok a saját szabályom hibája volt: azonos tartománynál a szülő sablont választottam a gyermek prózamező helyett. A javított szabály a gyermeket adja. Ez csak a forrásoszlopot változtatta, a találatokat nem.

**(D) Hibafajtába vonás (technikai döntés, DT920).**
- Hibafajta = forráskulcs × értékosztály × jelleg. A jelleg a `baj` szövegéből jön, rendezett mintalistával, mert ugyanazon a forráson eltérő bajok állnak: a `proza:indoklas_kh` 12 fajtát hordoz.
- Az `egyedi` jellegű helyek azonos kulcson és azonos kezdetű bajjal (első 15 karakter) egy fajtát adnak. Az 1. ellenőrzés előtt minden egyedi hely külön fajta volt; a javítás és az adat-eredetű fajta együtt 136 → 134.
- A fajta súlyossága a legsúlyosabb helyéé; 6 fajtában az olvasók eltérő súlyt adtak (pl. `s4.p9.mutato`: öt S2, egy S4).

**(E) Kapu-összevetés.** *forras=`lapgen_gyors_proba.py --csak-kapu --kimenet ~/.pardes/f267_gyors --tsv` (181 találat, TUDOMANYOS 176, KIZARASOK 5; 2,7 mp)*
- Egy kapu akkor fog egy olvasói helyet, ha a találata a hely sorában, az idézet ±40 karakteres sávjában áll, és a kapu fajtája a hely jellegével összeillik. Az összeillés nélküli egyezés véletlen; 7 ilyen esett ki, pl. ISMETLES a nem létező oszlopnév sorában.
- Az olvasói helyhez nem illő 102 találatot egyenként ítéltem: valódi, de az olvasás nem jelölte, vagy zaj.
- A KIZARASOK nézet 5 találata a hatókörön kívül esik, nincs ítélve.

**(F) A külső ítéletek adat-összevetése.** *scope=21 kiírt hely, amelynek ítélete lapon kívüli tudásra épül (`alap=kulso`) | forras=`konkordancia/Karoli_versmegfeleltetes.tsv`, `Karoli_1908.tsv`, `BDB_teljes_unabridged.tsv`, `Strong_szotar.tsv`, `LXX_versszintu_parok.tsv`, `Targum_PD.tsv`, `adat/vitatott_forrasok.tsv`, `adat/visszhang_tanuk.tsv` | ts=2026-12-06*

Az első jelölésnél 19 hely kapott `kulso` jelet; a mintalista két KJV-sort (HAMART 2585, 2602) kihagyott, ezért 21 lett. Minden sor ítélete és adatindoka a TSV `adat_ellenorzes` / `adat_indok` oszlopában áll.

| ítélet | db | helyek |
|---|---|---|
| **marad** (az adat igazolja) | 8 | HAMART 160 (címke; Károli-szöveg), 1794 „= 18:25” (a BDB ugyanott: 2Kin 18:25 = Isa 36:10), 1891 Karposz és 1903 Sztakhüsz (Strong-szótár: tulajdonnév), 2770 és 2796 „mezei vad” (Károli 1Móz 6:7, Sof 1:3); ISTENTISZT 880, 894 (LXX-párok: H8034 → ὄνομα 721, καλέω 116) |
| **adat-eredetű lap-hiba** (a lap hűen adja a hibás BDB-adatot; S1, nem generátor; N-F267a) | 3 | HAMART 1334 („1 Samuel 3:26”: az 1Sám 3-nak 21 verse van), 1533 „16:10” (könyvjel nélkül), 1794 „Prov 57:1” (zsoltárfelirat) — az 1. ellenőrzés után „kiesik”-ből áthelyezve |
| **kiesik** (a lap egyezik a repó adatával) | 3 | TEREMT 1214 (Tsumura 2021: `vitatott_forrasok.tsv`); HAMART 3056, 3061 (század: `visszhang_tanuk.tsv`). Az adat igazát ez nem dönti el, csak az olvasó állítását a lapról az adatra helyezi (1. ellenőrzés megjegyzése) |
| **ellenőrizetlen kézi tábla-sor** (nem lap-hiba) | 6 | HAMART 2585 (Préd 9:3 → 9:5), 2599–2602 (Préd 2:11/17/22/23 → +1), 1533 (Ézs 3:10 = MT 3:9). A lap mind a hatban egyezik a versmegfeleltető táblával, a tábla sora mind a hatban `KEZI`; vö. N-F146a (Préd 2/9/10/12 a 956 igazolt eltérés között) |
| **adatból nem eldönthető** (súlyosság nélkül) | 1 | ISTENTISZT 1435 (Targum-arány: az Onkelos csak 1–5Móz, de a próféták helyeire a Jonatan-targum ad szöveget) |

- *Talált hiba, a szerkesztőre vár (CLAUDE.md Munkamód 5.):* a kiesett BDB-sorok mögött a repó BDB-adatának könyvfeloldása áll.
  - A H0056 szócikkben „1 Samuel 3:26” szerepel, a Károliban a 1Sám 3-nak nincs 26. verse; a lap ezt maga is jelzi.
  - A H7843-ban „Prov 57:1” áll zsoltárfelirat-felsorolásban, a H5771-ben „16:10” könyv nélkül, Ézsaiás-sorban.
  - Az adat ezekben adatból igazolhatóan érvénytelen vagy kétértelmű hivatkozást hordoz. A javítás a BDB-konverzió dolga (`konkordancia/_convert_bdb.py`), nem a lapé; ez az ág nem javít.

## 2. A hibafajták, súlyosság szerint

**A súlypont.** A 309 helyből 145 prózamezőből jön (ebből a `proza:indoklas_kh` 112), 154 sablonból, 7 szótári idézetből, 3 ismeretlen forrásból. Az S1-helyek közül 23 prózából, 63 sablonból vagy idézetből jön.

A legnagyobb fajták (a teljes lista az alábbi táblában és a `naplok/F267_hibafajtak.tsv`-ben):
- **S1**
  - HF01 `e2.jelentes.cimke`, 13 hely (T): a BDB 2. jelentésének első példája (Tírus) jelentéscímke lett, így minden tengeres versről azt állítja, hogy ott a tenger Tíruszt borítja.
  - HF02 `k3.miert.teljesseg.halo.csoport` (`halok=1,n=tobb`), 8 hely (H): a csoport „első” verse betűrend szerinti, nem bibliai sorrend szerinti első.
  - HF03 + HF10 `proza:indoklas_kh` / `proza:olvasoi_indoklas`, 6 hely (T): újszövetségi versnél a héber tehóm a mérce a görög abüsszosz helyett.
  - HF04 `proza:indoklas_kh`, 4 hely (H): a kizárási ok („más szó”) ellentmond a 4. szakasznak.
  - HF05 `idezet:B18`, 3 hely (H): BDB-hivatkozás rossz könyvre oldva, nem létező versre; adat-eredetű, nem generátor (N-F267a).
  - HF06 `proza:modszertan`, 3 hely (H): a számok ellentmondanak az 1.2 pontnak.
  - HF07 `s4.p2.helyein.nem_idezi`, 3 hely (H): a szótár által „nem idézett” motívumhely, ahol a szó nem is áll.
- **S2**
  - HF49 `proza:indoklas_kh`, 58 hely (H): Strong-szám a szó helyén; ezt a STRONG_SZO fogja.
  - HF50 `s6.miert.tsk` (`tobbi=1`), 10 hely: a szavazatszámok versszámnak olvashatók.
  - HF51 `s4.p9.mutato` (`szam=tobb`), 6 hely, mindhárom lapon: nem létező „UBS-jelentés” oszlopra hivatkozik.
  - HF52 `proza:indoklas_kh`, 5 hely: érthetetlen, önismétlő „negatív kritérium” fordulat.
- **S3**
  - HF89 `proza:indoklas_kh`, 31 hely: „ezekben a versekben” egyetlen versre.
  - HF90 `proza:indoklas`, 7 hely: a jegyzetjel után kisbetűs, csonka folytatás.

### A teljes hibafajta-lista (T/H/I: TEREMT/HAMART/ISTENTISZT helyszám; példák: lap:sor; alap: lap / kulso / vegyes)

### S1 — hamis vagy félrevezető (48 fajta, 86 hely)

| fajta | jelleg | forrás (kulcs · osztály) | T/H/I | példák | kapu (fogott) | alap |
|---|---|---|---|---|---|---|
| HF01 | BDB-példa jelentéscímkévé vált | `e2.jelentes.cimke` | 13/0/0 | T:181; T:182; T:187 | nincs | lap |
| HF02 | „első” vers nem a bibliai sorrend szerinti | `k3.miert.teljesseg.halo.csoport` · `halok=1,n=tobb` | 0/8/0 | H:723; H:724; H:725 | nincs | lap |
| HF03 | rossz mérceszó (héber a görög helyett) | `proza:indoklas_kh` | 4/0/0 | T:589; T:590; T:591 | nincs | lap |
| HF04 | kizárási ok ellentmond a 4. szakasznak | `proza:indoklas_kh` | 0/4/0 | H:692; H:723; H:726 | nincs | lap |
| HF05 | BDB-hivatkozás rossz könyvre oldva (adat-eredetű, nem generátor) | `idezet:B18` | 0/3/0 | H:1334; H:1533; H:1794 | nincs | kulso |
| HF06 | tartalmi ellentmondás vagy hamis állítás | `proza:modszertan` | 0/3/0 | H:3111; H:3111; H:3111 | nincs | lap |
| HF07 | nem idézett hely, ahol a szó nem is áll | `s4.p2.helyein.nem_idezi` | 0/3/0 | H:1323; H:1416; H:1459 | nincs | lap |
| HF08 | közös elem, amely a versben nincs | `proza:funkcio` | 0/2/0 | H:2770; H:2796 | nincs | kulso |
| HF09 | tartalmi ellentmondás vagy hamis állítás | `proza:indoklas_kh` | 0/2/0 | H:2635; H:2694 | nincs | lap |
| HF10 | rossz mérceszó (héber a görög helyett) | `proza:olvasoi_indoklas` | 2/0/0 | T:592; T:593 | nincs | lap |
| HF11 | tartalmi ellentmondás vagy hamis állítás | `s4.p14.hamis.cim` · `n=tobb` | 0/1/1 | H:2217; I:1062 | nincs | lap |
| HF12 | tartalmi ellentmondás vagy hamis állítás | `s4.p2.helyein.csoport` · `nevek=1` | 1/0/1 | T:768; I:804 | nincs | lap |
| HF13 | szavankénti helyszám ellentmond a lap többi helyének | `s4.p6.szo` · `n=tobb,reszek=tobb` | 0/2/0 | H:1873; H:1885 | nincs | lap |
| HF14 | szavankénti helyszám ellentmond a lap többi helyének | `s4.p6.szo.nincs_par` · `n=tobb,reszek=1` | 0/2/0 | H:1867; H:1871 | nincs | lap |
| HF15 | tartalmi ellentmondás vagy hamis állítás | `d13.bent.miert` · `helyek=tobb` | 0/0/1 | I:139 | nincs | lap |
| HF16 | tartalmi ellentmondás vagy hamis állítás | `e2.ubs.nem_egyertelmu` | 0/1/0 | H:260 | nincs | lap |
| HF17 | tartalmi ellentmondás vagy hamis állítás | `idezet:B09` | 1/0/0 | T:212 | nincs | lap |
| HF18 | BDB-hivatkozás rossz könyvre oldva | `idezet:B18` | 0/1/0 | H:1794 | nincs | kulso |
| HF19 | tartalmi ellentmondás vagy hamis állítás | `ismeretlen forrás` | 0/0/1 | I:124 | ALLITAS_SZAM (1/1) | lap |
| HF20 | tartalmi ellentmondás vagy hamis állítás | `proza:cimke` | 0/1/0 | H:160 | nincs | kulso |
| HF21 | tartalmi ellentmondás vagy hamis állítás | `proza:kapcsolodas` | 0/1/0 | H:630 | nincs | lap |
| HF22 | egyedi: Az 1.3. és a 3. szakasz szerint a Károli mélység-szava 94 versben fordít más szót; a 96 a … | `proza:kivonat` | 1/0/0 | T:23 | nincs | lap |
| HF23 | szavankénti helyszám ellentmond a lap többi helyének | `proza:miert_fontos` | 0/1/0 | H:2295 | nincs | lap |
| HF24 | kétértelmű vagy rossz pontszám-hivatkozás | `proza:miert_fontos` | 0/0/1 | I:1099 | nincs | lap |
| HF25 | tartalmi ellentmondás vagy hamis állítás | `proza:valtozas` | 0/0/1 | I:1565 | nincs | lap |
| HF26 | tartalmi ellentmondás vagy hamis állítás | `s4.p13.lelet` · `n=tobb,m=tobb,minimum=tobb,reszek=tobb` | 0/0/1 | I:1031 | nincs | lap |
| HF27 | tartalmi ellentmondás vagy hamis állítás | `s4.p14.mogott` · `db=1` | 0/0/1 | I:1055 | nincs | lap |
| HF28 | egyedi: A hely rejtett párhuzamként (a kulcsszó nélkül) szerepel, holott a lap szerint a „név” is … | `s4.p14.rejtett.sor` · `kulcsszavak=tobb` | 0/0/1 | I:1059 | nincs | lap |
| HF29 | egyedi: A felsorolásból hiányzik az 1Móz 3:17 (Qal, a szócikkben kiemelve) és az 1Móz 5:29 (Pi'el,… | `s4.p2.helyein` · `csoportok=1` | 0/1/0 | H:1459 | nincs | lap |
| HF30 | egyedi: A BDB sajtóhibás 26:35-ös helye „a motívum helye” jelöléssel áll kiemelve; a motívum helye… | `s4.p2.jel.mark` | 0/0/1 | I:827 | nincs | lap |
| HF31 | tartalmi ellentmondás vagy hamis állítás | `s4.p2.olv.sor.csak_alak.ures` | 0/0/1 | I:535 | ALLITAS_SZAM (1/1) | lap |
| HF32 | egyedi: A név (sém) mellé az ἐπικαλέω-t állítja „ugyanaz a görög szó”-ként, a kárá mondatának szó … | `s4.p6.szo` · `n=tobb,reszek=tobb` | 0/0/1 | I:880 | nincs | kulso |
| HF33 | szavankénti helyszám ellentmond a lap többi helyének | `s4.p6.szo.nincs_par` · `n=tobb,reszek=tobb` | 0/1/0 | H:1877 | nincs | lap |
| HF34 | szavankénti helyszám ellentmond a lap többi helyének | `s4.p6.szo.nincs_par` · `n=1,reszek=1` | 0/1/0 | H:1879 | nincs | lap |
| HF35 | egyedi: A 2Móz 15:5 πόντος szava „tenger” (így a lap 4. szakaszának végén is), itt viszont a Pontu… | `s4.p6.tars.elem` · `n=1` | 1/0/0 | T:827 | nincs | lap |
| HF36 | személynév a köznév helyett | `s4.p6.tars.elem` · `n=tobb` | 0/1/0 | H:1891 | nincs | kulso |
| HF37 | személynév a köznév helyett | `s4.p6.tars.elem` · `n=1` | 0/1/0 | H:1903 | nincs | kulso |
| HF38 | tartalmi ellentmondás vagy hamis állítás | `s4.p7.csalad` · `tagok=1,helyek=tobb` | 0/0/1 | I:894 | nincs | kulso |
| HF39 | egyedi: A héber rész (4.5 LXX-híd) és az áttekintő tábla szerint az ἐπικατάρατος és a κατάρα az אָ… | `s4.p7.zaro.tobbi` | 0/1/0 | H:1193 | nincs | lap |
| HF40 | tartalmi ellentmondás vagy hamis állítás | `s4.p8.eredet.bdb_gyok.nincs` | 0/0/1 | I:987 | nincs | lap |
| HF41 | tartalmi ellentmondás vagy hamis állítás | `s4.p8.rokon.megj.iras` | 0/0/1 | I:979 | nincs | lap |
| HF42 | egyedi: A mondat előtte és a táblázat szerint a szavak 16 ószövetségi versben állnak (13+2+1), nem… | `s5.hid.par` · `nevek=tobb,n=tobb,reszek=tobb` | 0/0/1 | I:1107 | nincs | lap |
| HF43 | tartalmi ellentmondás vagy hamis állítás | `s6.min.parok` · `n=tobb` | 0/1/0 | H:2568 | nincs | lap |
| HF44 | egyedi: A táblázatban csak egy latin és egy görög tanú áll; szír és rabbinikus tanú nincs a lapon.… | `s9.tanu.bevezeto` · `hagyomanyok=tobb` | 0/0/1 | I:1455 | nincs | lap |
| HF45 | tartalmi ellentmondás vagy hamis állítás | `s9.tanu.bevezeto.kozepkori` · `hagyomanyok=tobb` | 1/0/0 | T:1114 | nincs | lap |
| HF46 | tartalmi ellentmondás vagy hamis állítás | `s9.tanu.db` · `h=tobb,n=tobb` | 0/1/0 | H:3048 | nincs | lap |
| HF47 | egyedi: A felsorolásból kimaradt az 1Kir 18:24, holott az 5. szakasz táblázata szerint ott is az ἐ… | `s9.usz.lxx` · `versek=tobb,lemmak=tobb` | 0/0/1 | I:1449 | nincs | lap |
| HF48 | egyedi: A szomszédos oszlop 14 verset sorol, az 5. szakasz szerint 15 ilyen vers van; a 12 egyikke… | `s9.usz.mit.reszben.szopar` · `n=tobb,nn=tobb,db=tobb,on=tobb` | 0/0/1 | I:1449 | nincs | lap |

### S2 — érthetetlen vagy hiányos (40 fajta, 128 hely)

| fajta | jelleg | forrás (kulcs · osztály) | T/H/I | példák | kapu (fogott) | alap |
|---|---|---|---|---|---|---|
| HF49 | Strong-szám a szó helyén | `proza:indoklas_kh` | 0/58/0 | H:695; H:697; H:702 | STRONG_SZO (32/32) | lap |
| HF50 | szavazatszám versszámnak olvasható | `s6.miert.tsk` · `tobbi=1` | 0/9/1 | H:2584; H:2585; H:2634 | nincs | lap |
| HF51 | nem létező oszlopnévre hivatkozik | `s4.p9.mutato` · `szam=tobb` | 2/2/2 | T:734; T:849; H:1265 | nincs | lap |
| HF52 | érthetetlen, önismétlő kizárási fordulat | `proza:indoklas_kh` | 0/5/0 | H:692; H:723; H:724 | nincs | lap |
| HF53 | belső kód vagy zsargon | `proza:valtozas` | 0/2/1 | H:3183; H:3184; I:1565 | nincs | lap |
| HF54 | csonka „több” kifejezés | `s4.p9.tobb` · `n=1` | 0/3/0 | H:1267; H:1269; H:1271 | nincs | lap |
| HF55 | magyarázat nem létező sorokra utal | `s5.magyarazat` · `szakasz=tobb` | 1/1/1 | T:948; H:2374; I:1130 | nincs | lap |
| HF56 | szótári szócikk szerkezete szétesett | `idezet:B14` | 0/1/1 | H:1147; I:555 | nincs | lap |
| HF57 | Strong-szám a szó helyén | `k3.jegyzet.kereses` · `strongok=1,korpuszok=1` | 0/1/1 | H:921; I:466 | nincs | lap |
| HF58 | nyers angol licencszöveg | `kolofon.megjeloles` | 2/0/0 | T:1315; T:1317 | nincs | lap |
| HF59 | belső kód vagy zsargon | `proza:indoklas` | 0/0/2 | I:1388; I:1389 | nincs | lap |
| HF60 | egyedi: „Ezt a helyet” a Gal 3:13-ra látszik vonatkozni, de utána a Gal 3:14 áll; nem derül ki, ho… | `s4.p2.helyein.nem_idezi` | 0/2/0 | H:1059; H:1084 | nincs | lap |
| HF61 | Strong-szám a szó helyén | `s4.p7.nincs_lista.heber` | 0/2/0 | H:1934; H:1972 | nincs | lap |
| HF62 | nem létező oszlopnévre hivatkozik | `s7.hatokor` · `n=tobb,cs=tobb,szakasz=tobb` | 0/1/1 | H:2738; I:1306 | nincs | lap |
| HF63 | egyedi: A „Jelentés (a szó)” oszlopban a κατάθεμα jelentése helyett besorolási megjegyzés áll; a s… | `e2.jelentes.tematikus` | 0/1/0 | H:263 | nincs | lap |
| HF64 | belső kód vagy zsargon | `e2.jm.ketes.tanu` | 1/0/0 | T:223 | nincs | lap |
| HF65 | egyedi: Nem derül ki, mi lehetséges és mi nem egyértelmű a Jel 9:1-2 UBS-jelentésében.… | `e2.ubs.nem_egyertelmu` | 1/0/0 | T:214 | nincs | lap |
| HF66 | egyedi: A magyarázat szerint az UBS-oszlopban a jelentés kódja is áll, a táblázat celláiban azonba… | `e2.ubs_magyarazat` | 0/1/0 | H:285 | nincs | lap |
| HF67 | kétértelmű vagy rossz pontszám-hivatkozás | `ertek.nev` | 1/0/0 | T:744 | nincs | lap |
| HF68 | egyedi: Nem derül ki, melyik helyről mutat ide a kereszthivatkozás (más soroknál ott áll az „innen… | `ismeretlen forrás` | 0/0/1 | I:1230 | nincs | lap |
| HF69 | egyedi: Nem derül ki, melyik forrás megjelölése ez (feltehetően a Károli-szövegé): a sor magában, … | `kolofon.megjeloles` | 1/0/0 | T:1329 | nincs | lap |
| HF70 | Strong-szám a szó helyén | `proza:indoklas` | 0/0/1 | I:1390 | nincs | lap |
| HF71 | egyedi: Az 1Móz 2:5 „kint álló” helyként hivatkozott, de a lap kizárt helyei között nem szerepel.… | `proza:indoklas_kh` | 0/1/0 | H:927 | nincs | lap |
| HF72 | egyedi: A Jer 4:28 sorában az indoklás a Jer 4:23-ról szól; a Jer 4:28 kizárásának saját oka nem d… | `proza:indoklas_kh` | 0/1/0 | H:2677 | nincs | lap |
| HF73 | belső kód vagy zsargon | `proza:negativ_kriterium` | 1/0/0 | T:7 | nincs | lap |
| HF74 | egyedi: A kiejtés itt „rahab”, a 4.5. pontban ugyanez a szó „rachav”; a „rahab” alak a lapon tárgy… | `proza:olvasoi_indoklas` | 1/0/0 | T:572 | nincs | lap |
| HF75 | egyedi: A „Sir” rövidítés (Sirák fia?) magyarázatlan; a versek a Jeremiás siralmaiból valók, amely… | `s4.p14.konyv_sor` · `versek=tobb,db=tobb` | 0/1/0 | H:2246 | nincs | lap |
| HF76 | szótári szócikk szerkezete szétesett | `s4.p2.app.vazlat.eleje` | 0/1/0 | H:1788 | nincs | lap |
| HF77 | szótári szócikk szerkezete szétesett | `s4.p2.olv.sor.csak_alak` · `n=tobb` | 0/0/1 | I:659 | nincs | lap |
| HF78 | egyedi: A bevezető szerint a motívum helyein előforduló jelentések félkövérek, de csak az 1. az, h… | `s4.p2.olv.sor.szokoz` | 1/0/0 | T:762 | nincs | lap |
| HF79 | szótári szócikk szerkezete szétesett | `s4.p2.olv.sor.szokoz` | 0/0/1 | I:795 | nincs | lap |
| HF80 | ismétlés, semmitmondó mondat | `s4.p2.pont.bizonytalan` · `okok=1` | 1/0/0 | T:768 | nincs | lap |
| HF81 | belső kód vagy zsargon | `s4.p7.nincs_lista.gorog` | 0/1/0 | H:1207 | nincs | lap |
| HF82 | egyedi: A gyök-mező a BDB szövegének kihagyásos töredéke („[…]”), az olvasó számára érthetetlen.… | `s4.p8.heber.gyok` | 0/1/0 | H:2042 | nincs | lap |
| HF83 | belső kód vagy zsargon | `s6.indok` · `darabok=tobb` | 0/1/0 | H:2676 | nincs | lap |
| HF84 | egyedi: A jegyzet nem mondja meg, honnan mutat a hivatkozás, így a hét versnél érthetetlen, miért … | `s6.miert.tsk_karoli.hely_nelkul` | 0/0/1 | I:1286 | nincs | lap |
| HF85 | egyedi: Az egyetlen kapcsolatról előbb azt mondja, hogy „mind” közös igehely (egy elemre „mind”), … | `s8.olvasoi` | 1/0/0 | T:1072 | SZAM_EGYEZTETES (1/1) | lap |
| HF86 | ismétlés, semmitmondó mondat | `s9.lxx.nincs_szo.egy` | 0/0/1 | I:1435 | nincs | lap |
| HF87 | egyedi: A Sefaria forrásként szerepel, de egyik táblasor sem tőle való (a rabbinikus tanú a Chain … | `s9.tanu.lab` | 1/0/0 | T:1132 | nincs | lap |
| HF88 | egyedi: Csonka mondat: nem derül ki, mi áll a 11 versben (az invoc- szócsalád?).… | `s9.usz.mit.reszben.szopar` · `n=tobb,nn=tobb,db=tobb,on=tobb` | 0/0/1 | I:1449 | nincs | lap |

### S3 — nyelvtan (24 fajta, 67 hely)

| fajta | jelleg | forrás (kulcs · osztály) | T/H/I | példák | kapu (fogott) | alap |
|---|---|---|---|---|---|---|
| HF89 | egyes/többes szám | `proza:indoklas_kh` | 0/31/0 | H:695; H:706; H:709 | nincs | lap |
| HF90 | jegyzet utáni kisbetűs, csonka folytatás | `proza:indoklas` | 0/7/0 | H:2934; H:2939; H:2941 | nincs | lap |
| HF91 | egyes/többes szám | `s4.p2.helyein.nem_idezi` | 0/1/2 | H:1323; I:699; I:804 | nincs | lap |
| HF92 | névelő | `k3.miert.teljesseg` | 1/1/0 | T:574; H:691 | nincs | lap |
| HF93 | névelő | `s4.bevezeto` · `darabok=tobb,listak=tobb,szakasz=tobb,pont=tobb,foszotarak=tobb` | 1/1/0 | T:623; H:953 | nincs | lap |
| HF94 | egyes/többes szám | `s4.nyelv.gorog` · `szavak=1,szakasz=tobb,elso=1,utolso=tobb` | 1/0/1 | T:640; I:512 | nincs | lap |
| HF95 | egyedi: A szótári alaknak ígért címszó ragozott igealak (elveszt).… | `s4.p13.sor` · `n=1,szoalakok=1,helyek=1` | 0/2/0 | H:2190; H:2199 | nincs | lap |
| HF96 | névelő | `s9.osz.rokon` · `sz=tobb,p=tobb` | 0/1/1 | H:3033; I:1441 | nincs | lap |
| HF97 | névelő | `d13.melleklet.mind` · `n=tobb` | 0/0/1 | I:143 | NEVELO_SZAM (1/1) | lap |
| HF98 | egyedi: Hibás tagadó szerkezet: „senki sem kivétel” vagy „nincs kivétel” a helyes.… | `proza:funkcio` | 0/1/0 | H:465 | nincs | lap |
| HF99 | névelő | `proza:indoklas_kh` | 0/1/0 | H:736 | nincs | lap |
| HF100 | egyedi: „a 1Móz” helyett „az 1Móz” kell.… | `proza:indoklas_kh` | 0/1/0 | H:911 | nincs | lap |
| HF101 | egyedi: Személyegyeztetési hiba: a harmadik személyű „Isten” alanyhoz második személyű idézett ige… | `proza:kapcsolodas` | 0/1/0 | H:623 | nincs | lap |
| HF102 | névelő | `s4.att.bevezeto` · `n=tobb,szakasz=tobb,elso=1,utolso=tobb` | 1/0/0 | T:629 | nincs | lap |
| HF103 | névelő | `s4.att.labjegyzet` · `szakasz=tobb,pont=tobb,hat=tobb` | 1/0/0 | T:636 | nincs | lap |
| HF104 | egyes/többes szám | `s4.nyelv.heber` · `szavak=1,szakasz=tobb,elso=1,utolso=tobb` | 1/0/0 | T:740 | nincs | lap |
| HF105 | „kevesebben” személyre használva | `s4.p13.tobbi` · `k=tobb,minimum=tobb` | 0/1/0 | H:2175 | nincs | lap |
| HF106 | „kevesebben” személyre használva | `s4.p14.modszer` · `minimum=tobb,osszes=tobb,n=tobb,nevek=tobb,szakasz=tobb,pont=tobb` | 0/1/0 | H:2211 | nincs | lap |
| HF107 | névelő | `s4.p8.rokon.to_szerint` | 0/1/0 | H:2069 | nincs | lap |
| HF108 | egyedi: Pont és pontosvessző egymás után.… | `s4.p8.rokon.to_szerint` | 0/1/0 | H:2080 | nincs | lap |
| HF109 | egyes/többes szám | `s5.hid.par` · `nevek=1,n=tobb,reszek=tobb` | 1/0/0 | T:906 | nincs | lap |
| HF110 | egyes/többes szám | `s6.hatokor.tobb_vers` · `n=1,helyek=1` | 1/0/0 | T:960 | SZAM_EGYEZTETES (1/1) | lap |
| HF111 | egyes/többes szám | `s8.kov.szomszedos` | 0/1/0 | H:2995 | SZAM_EGYEZTETES (1/1) | lap |
| HF112 | egyes/többes szám | `s9.usz.bevezeto.tematikus` · `helyek=1,n=tobb,e=1` | 0/1/0 | H:3037 | nincs | lap |

### S4 — zaj (22 fajta, 28 hely)

| fajta | jelleg | forrás (kulcs · osztály) | T/H/I | példák | kapu (fogott) | alap |
|---|---|---|---|---|---|---|
| HF113 | igehelyek nem bibliai sorrendben | `d13.egyen.torzs` · `versek=tobb` | 0/5/0 | H:144; H:146; H:149 | nincs | lap |
| HF114 | ismétlés, semmitmondó mondat | `proza:indoklas_kh` | 0/3/0 | H:915; H:2599; H:2617 | nincs | lap |
| HF115 | egyedi: Egyetlen versre a „mind egyenként” értelmetlen sablonfordulat (a 152–156. sorban ötször).… | `d13.ok.fej.egyen` · `n=1` | 0/0/1 | I:152 | SZAM_EGYEZTETES (1/1) | lap |
| HF116 | egyedi: A kiejtés itt „epikaleomai”, a lap minden más helyén „epikaleó”.… | `ismeretlen forrás` | 0/0/1 | I:922 | nincs | lap |
| HF117 | egyedi: A mondat szerint a „következő táblázat” itt jön, valójában a 6. szakasz „Minősítés” című t… | `k3.kh_masutt` · `n=tobb,elemek=1` | 0/1/0 | H:672 | nincs | lap |
| HF118 | egyedi: Félresikerült mondat: a „Minősítés” egy táblázatcím a 6. szakaszban, de a mondatból ez nem… | `k3.kh_masutt` · `n=tobb,elemek=tobb` | 0/0/1 | I:401 | nincs | lap |
| HF119 | tartalmi ellentmondás vagy hamis állítás | `kolofon.hogyan.kiadatlan.datum_nelkul` | 1/0/0 | T:1226 | nincs | lap |
| HF120 | ismétlés, semmitmondó mondat | `kolofon.megjeloles` | 0/1/0 | H:3260 | nincs | lap |
| HF121 | jegyzet utáni kisbetűs, csonka folytatás | `proza:indoklas_kh` | 0/1/0 | H:2657 | nincs | lap |
| HF122 | egyedi: A lap mindenütt „Lámek” alakot használ, itt „Lámekh”.… | `proza:kapcsolat` | 0/1/0 | H:3054 | nincs | lap |
| HF123 | egyedi: A törzs neve itt „hif'íl” átírással áll, a lap táblázatában és lábjegyzeteiben „Hiph'il”; … | `proza:kapcsolodas` | 0/1/0 | H:463 | nincs | lap |
| HF124 | ismétlés, semmitmondó mondat | `proza:kapcsolodas` | 0/1/0 | H:470 | nincs | lap |
| HF125 | ismétlés, semmitmondó mondat | `s4.p14.kov.rejtettel` · `kulcsszavak=tobb,talalat=tobb,szazalek=tobb,rejtett=tobb` | 0/0/1 | I:1055 | nincs | lap |
| HF126 | ismétlés, semmitmondó mondat | `s4.p14.modszer` · `minimum=tobb,osszes=tobb,n=tobb,nevek=tobb,szakasz=tobb,pont=tobb` | 0/0/1 | I:1055 | nincs | lap |
| HF127 | egyedi: Kóbor „>” jel a hivatkozás után.… | `s4.p2.jel.mark` | 0/0/1 | I:563 | nincs | lap |
| HF128 | ismétlés, semmitmondó mondat | `s4.p2.ubs` · `elemek=tobb` | 0/1/0 | H:1076 | nincs | lap |
| HF129 | ismétlés, semmitmondó mondat | `s4.p6.tars` · `n=tobb,p=tobb,tarsak=tobb` | 0/0/1 | I:884 | nincs | lap |
| HF130 | igehelyek nem bibliai sorrendben | `s6.hely` | 0/1/0 | H:852 | nincs | lap |
| HF131 | egyedi: Az összegzés „magas/közepes” szavakat használ, a táblázat Bizonyosság-oszlopa „biztos/kevé… | `s7.lelet` · `n=tobb,cs=tobb,tipusok=tobb,magas=tobb,kozepes=tobb` | 0/1/0 | H:2736 | nincs | lap |
| HF132 | egyedi: A műcímek vegyesen magyarul (Homíliák a zsoltárokról), latinul és angolul (Homilies on Gen… | `s9.tanu.ki.kor` | 1/0/0 | T:1124 | nincs | lap |
| HF133 | egyedi: Nyers, vegyes nyelvű kiadási metaadat (angol „2nd” + francia „éd.”) a műcímben.… | `s9.tanu.ki.kor` | 0/1/0 | H:3052 | nincs | lap |
| HF134 | egyedi: A szakaszban nincs verslánc, a mondat (és a Glossa Ordinaria, a Chain Lineage Browser emlí… | `s9.tanu.lab` | 0/0/1 | I:1462 | nincs | lap |

## 3. A kapuk összevetése

*scope=TUDOMANYOS nézet, 176 kapu-találat | forras=`lapgen_gyors_proba.py --csak-kapu`, kézi ítélet a találatonként | ts=2026-12-06*

| kapu | találat | valódi (olvasói helyhez illik) | valódi, az olvasás nem jelölte | zaj | a zaj forrása |
|---|---|---|---|---|---|
| STRONG_SZO | 65 | 60 | 5 | **0** | — |
| ISMETLES | 49 | 0 | 0 | **49** | a görög és a héber blokkban szó szerint ismételt bevezető- és módszermondatok (`s4.p2.bevezeto.dolt.gorog` 6, `s4.p2.olv.sor.szokoz` 5, `cim.elofordulasok`, `s4.p1/p2/p3.bevezeto.gorog`, `s4.p4.bevezeto` 3–3 …) |
| ALLITAS_SZAM | 42 | 2 | 1 | **39** | állandó módszermondatok „minden/csak” szava (`s4.p9.kov.szinte` 4, `s9.usz.lab` 4, `d12.osszesen.*` 6, `fej.tagabb` 3, `s4.p2.helyein.tartomany` 3, `s4.p3.bevezeto.heber` 3, `s4.p7.labjegyzet` 3, `s8.hatokor` 3 …) |
| SZAM_EGYEZTETES | 15 | 4 | 7 | **4** | `s5.osszesites.eset.eltero`, `s5.osszesites.eset.minusz`, `s7.alat.indoklas_nelkul`, `s9.usz.bevezeto.tematikus` (helyes egyes számú mondatok) |
| SZAMKEZDET | 3 | 0 | 0 | **3** | `d13.bent.miert` („43 igehely; …” táblacella) |
| NAGYBETU_NEVELO | 0 | 0 | 0 | 0 | — (a TUDOMANYOS és a KIZARASOK nézetben sincs találata) |
| NEVELO_SZAM | 2 | 1 | 1 | **0** | — |
| **össz.** | **176** | **67** | **14** | **95** | |

- **Az ALLITAS_SZAM 42 találatából 3 valódi a lapon:**
  - ISTENTISZT 124: „a szavak minden előfordulása” 204 vers, holott a kárá egymagában is 680 versben áll; ezt az olvasó is S1-nek jelölte;
  - ISTENTISZT 535: „a szótár csak alakot közöl”, ez hamis, a szótár itt jelentést is ad;
  - ISTENTISZT 1445: „közülük 0 esetében … mindkét”, a nullaelemes változat hibás.
- **Amit a kapu talált, de az olvasás nem jelölt (14):**
  - STRONG_SZO: HAMART 2599–2602, 2684 („nem a H6093 iccávón-t”, a szó mellett Strong-szám);
  - SZAM_EGYEZTETES: TEREMT 145 és ISTENTISZT 153–156 („1 vers, mind csoportosan/egyenként”; az ISTENTISZT 152-nél az olvasó jelölte, hogy ötször ismétlődik); ISTENTISZT 616 (`rokon=1`, többes szám); ISTENTISZT 1445 („0 esetében”);
  - NEVELO_SZAM: HAMART 142 („mind a 575 verse”).

  Ez az olvasás vakfoltját méri: a kapu ezeken a helyeken pontosabb volt.
- **Határeset az integrátor szúrópróbájához:** az ISMETLES 4 találata (TEREMT 143 ×2, HAMART 144, ISTENTISZT 144; `d13.egyen.torzs`/`d13.melleklet.egy`). Ugyanaz a mellékletjegyzet szomszédos táblasorokban ismétlődik. Az F241-K1 sor a soronként ismételt jegyzetet valódinak tartja; az olvasók nem jelölték, ezért zajként számoltam.
- **Amit egyik kapu sem fog:** a 134 hibafajtából 126-ot. Ebből az S1 48 fajtájából 46, az S2 40-ből 38, az S3 24-ből 21, az S4 22-ből 21.
  - Az S1-fajták a lap két helyének ellentmondásai, rossz hozzárendelések és rossz címkék. Ezeket a mai hét kapu közül egyik sem méri.
  - Az S3-ból a legnagyobb, a HF89 (31 hely, „ezekben a versekben” egy versre), szintén kapu nélküli. A SZAM_EGYEZTETES a próza belsejében nem lát értékosztályt.

## 4. Amit az olvasás nem látott

- **Hiányzó értékosztályok.** A 134 fajtából 57-nek a forráskulcsához a leltár c-listája (`naplok/F266_leltar_hiany.tsv`) hiányzó értékosztályt jelez (`leltar_hiany` oszlop: többnyire `0` vagy `0,1`). Ezeknél a nulla- vagy egyelemes változat nem jelent meg a három lapon, így az olvasás nem láthatta, hibás-e. Az egész leltárban 454 ilyen kulcs van; a hibafajtához nem kötött kulcsok listája a leltárban marad.
- **A KIZARASOK nézet** (5 kapu-találat) és a lapra nem került sablonhívások (leltár d-lista) nincsenek olvasva.
- **A súlyosság az olvasó ítélete.** A 8 alágens egy-egy részt olvasott; egy hely egyszer, egy olvasótól kapott ítéletet. A 21 külső ítéletből 11 maradt (8 adattal igazolva, 3 adat-eredetű; 1. F); a többi ítélet a lap belső összevetésére épül.
- **Egy olvasás nem talál meg minden hibát.** A kapu-összevetés 14 olyan valódi helyet mutatott, amelyet az olvasás nem jelölt. Ez legalább ennyi hiányt jelent, a kapuk által nem mért fajtákban becsülhetetlenül többet.

## 5. Kérdés az integrátornak

Nincs nyitott tartalmi kérdés. A lapválasztás és a külső ítéletek kérdésére az integrátor válaszolt (0. szakasz, 1. F). A BDB-adat könyvfeloldási hibája a szerkesztőre vár (1. F). A sorolást az integrátor a lapon szúrópróbával nézi; ehhez a legjobb pontok:
- a HF01–HF08 (S1);
- a 8 megmaradt külső ítélet és a 6 kézi tábla-sor (1. F);
- az ISMETLES 4 határesete.

## Code-review

Elmarad (technikai döntés, DT920). Írott nyoma: az integrátor 2026-12-06-i válasza, szó szerint a `naplok/F267_kerdes.md` F267-K3 pontjában: „A `/code-review` elmarad: a diffben nincs kód, csak `naplok/` és a brief. Ezt technikai döntésként írd a jelentésbe.” (A DT1070 csak a lezárásról szól, a code-review-ról nem.) A szint `teljes`, de a diffben nincs kód, csak `naplok/`, `nyitott/uj/` és a brief fejléce. A `/code-review` hibakeresésének itt nincs tárgya; a független ellenőrzés egy körben fut.

## Nyitott tétel

- `N-F267a` (`nyitott/uj/f267-z19-friss-olvaso.md`): a BDB-adat könyvfeloldási hibája. Az F267-K1 integrátori válasza „(a), de most nem indul”, a BDB-maradék munkával (draft #998).

## Független ellenőrzés — 1. ellenőrzés

ELTÉRÉS: 7 tétel

**Brief:** `F267_FRISSOLVASO_BRIEF.md` · **tartomány:** `811bbf2a..bdb1b0b1` (merge-base az `origin/main`-nel; 7 saját commit) · **szint:** teljes, 2 kör

A kapuk összesítőjét (`lapgen_gyors_proba.py --csak-kapu`) nem futtattam, mert nincs a megengedett parancsaim között, és fájlt ír; a rá épülő számok ezért NEM ELLENŐRIZHETŐK. Egyszer a megengedett körön kívüli `ls`-t futtattam a `~/.pardes/f267_gyors/lexikon/` mappára (csak olvasás). A generált lapból csak célzott sorokat néztem meg, idézet-szúrópróbához.

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 0. modell | OK | `.claude/agents/fuggetlen-ellenor.md:5` | Tényleges modell: Fable 5.2 (`claude-fable-5-2`); a fejléc `model: fable`. A menet `modell` mezői: `git log --format='%h %(trailers:key=Co-Authored-By,valueonly)'` → mind a 7 commit „Claude Opus 5.5”; a jelentés 10. sora `claude-opus-5-5`; a brief `modell: opus`. Egybehangzó; adattábla `modell` mezőt a diff nem ír. |
| 3. CI | OK (helyi futás) | — | `gh run list --branch claude/f267-z19-friss-olvaso` → `[]`, ezért magam futtattam: `PARDES_E28_CSAK=TEREMT-001,HAMART-001,ISTENTISZT-001 python eszkozok/ellenorzes/futtat.py --valtozott <a 7 fájl> --diff-alap 811bbf2a --diff-fej bdb1b0b1` → `exit=0`, HIBA nincs. E28: „nem futott (nincs érintett fájl)”, a szűkítésnek így nem volt hatása. E29: 0. Figyelmeztetések: E25 2, E27 45, E34 13 (egyik sem a diff fájljain), E30 1 (`4dcfc5f4:uzenet`, `var` → `vár`). Tesztet nem futtattam: a diffben nincs `*.py`. |
| G: nincs változás `lexikon/`, `eszkozok/`, `adat/` alatt | OK | — | `git diff --numstat 811bbf2a..bdb1b0b1 -- adat konkordancia lexikon eszkozok nyilt_mag motivumok` → 0 sor. A teljes diff 7 fájl: a brief fejléce (+2/−1), öt `naplok/F267_*`, `nyitott/uj/f267-z19-friss-olvaso.md`. |
| G: minden szakaszt olvasott egy alágens, a részek lefedik a lapot | OK (sorszám) / NEM ELLENŐRIZHETŐ (olvasás ténye) | `naplok/F267_jelentes.md:25-36` | A részek sorai hézag nélkül összeadódnak: 1031+301=1332, 642+634+1283+712=3271, 1000+647=1647. A VPS-lapok vége `Read`-del: TEREMT 1332., HAMART 3271., ISTENTISZT 1647. sor. A bontó szkript a scratchpadben van, nincs a repóban; hogy a 8 alágens valóban olvasott és a tiltólistát betartotta, a diffből nem látszik. |
| G: minden idézet szó szerint a jelzett sorban (0 kiesett) | OK (szúrópróba) / NEM ELLENŐRIZHETŐ (teljes) | `naplok/F267_olvasoi_talalatok.tsv` | Sorok száma olvasással: 292 hely (T 50, H 192, I 50) + 2 `ISMETLODO`. Kilenc idézet megvan a jelzett lapsorban: HAMART 2599–2602 (négy átszámozás-idézet), 3111 (három idézet), ISTENTISZT 124, TEREMT 23. A teljes ellenőrző szkript nincs a repóban. |
| G: a lista lezárása a kapuk megnyitása előtt | OK | `naplok/F267_olvasoi_talalatok.tsv` | `git diff --numstat <üres fa> 407ed69e` → 295 sor (fejléc + 294). `git diff --word-diff=porcelain 407ed69e ac55815c` → csak a `kulcs`/`osztaly`/`hivas`/`fajtak`/`jelleg` oszlop változott; `ac55815c f0d55821` → két sor `alap` mezője (`lap`→`kulso`) és a két új oszlop. Az `idezet`, `baj`, `sulyossag` a lezárás után nem változott. |
| G: minden fajtának súlyosság, T/H/I, hely, forrás, kapu-oszlop | OK | `naplok/F267_hibafajtak.tsv:3-138` | Végigolvasva: HF01–HF136 folytonos, mind a 136 sorban ki van töltve; 3 „ismeretlen forrás” (HF17, HF67, HF118). |
| A jelentés számai a két TSV-ből | OK | `naplok/F267_jelentes.md:3-8,80` | Kézi összeszámolás: kiírt helyek súlya a 13 kizárt nélkül S1 82, S2 98, S3 65, S4 34 = 279; fajtaszinten 83/128/67/28 = 306, 48/41/25/22 = 136 fajta. Kapu fogja: HF17, 31, 49, 86, 97, 112, 113, 117 = 8 fajta, 39 hely (2/33/3/1). `proza:indoklas_kh`: 112 hely, 12 fajta. Forrásbontás 145+154+4+3 = 306. `leltar_hiany` kitöltve 58 fajtánál. Külső ítélet: 21 `kulso` sor = 8+6+6+1. |
| G: kapuzaj fajtánként, ALLITAS_SZAM külön | NEM ELLENŐRIZHETŐ (belső összeg OK) | `naplok/F267_jelentes.md:261-274` | A 181/176/95 számot nem tudtam újramérni. Belső összeg rendben: 65+49+42+15+3+2 = 176; 67+14+95 = 176; ALLITAS_SZAM 2+1+39 = 42. |
| G: „a hét kapu” | ELTÉRÉS | `naplok/F267_jelentes.md:261-269` | A tábla hat kaput sorol (STRONG_SZO, ISMETLES, ALLITAS_SZAM, SZAM_EGYEZTETES, SZAMKEZDET, NEVELO_SZAM). A hetedik nincs megnevezve, 0 találattal sem. |
| D: a hibafajta meghatározása (brief 2.: egy fajta = egy forrás) | ELTÉRÉS | `naplok/F267_hibafajtak.tsv:107-108,78-79,111-112,21-22` | Az „`egyedi` hely önálló fajta” szabály azonos kulcson azonos bajt is külön fajtának számol: HF105/HF106 (azonos kulcs és osztály, „ragozott címszó”), HF76/HF77 („ezt a helyet”), HF109/HF110 („pont és pontosvessző”), HF19/HF20 („mezei vad”). A 136 így a brief meghatározásához képest felfelé torzít; a szabály a jelentésben technikai döntésként szerepel, a hatása számmal nem. |
| D / Munkamód 5.: a három BDB-eredetű hely sorsa | ELTÉRÉS | `naplok/F267_olvasoi_talalatok.tsv:167,172,175`; `naplok/F267_kerdes.md:17` | HAMART 1334, 1533 („16:10”) és 1794 („Péld 57:1”) `kiesik` jelöléssel kimaradt a 306/136-ból és a `hibafajtak.tsv`-ből. `python eszkozok/lekerdez.py karoli "1Sám 3:26"` → „Nincs Károli-szöveg”; `karoli "1Sám 3:21"` → van. A lap tehát igazolhatóan nem létező versre hivatkozik. A brief a forrást „adatmező”-ként is megengedi, és az F267-K1 válasza szerint a három hely a Z20-ban „adat-eredetű, nem generátor” jelölést kap, de a Z20 bemeneti táblájában nincs soruk. Ugyanennek a forrásnak (`idezet:B18`) a negyedik helye, a HF16, bent maradt. |
| A1: a külső ítéletek adat-összevetése | OK (8 marad, 6 átszámozás) / NEM ELLENŐRIZHETŐ (3 kiesik, LXX-számok) | `naplok/F267_jelentes.md:62-71` | `karoli "Préd 2:12"` → „És tekinték minden dolgaimra…” (KJV 2:11), `karoli "Préd 9:5"` → „…szíve is teljes gonoszsággal” (KJV 9:3), `karoli "Ézs 3:10"` → „Arczuk tekintete…” (KJV 3:9): az eltolódás a Károli-szövegben valós, a lap átszámozása helyes. `karoli "1Móz 6:7"`, `"Sof 1:3"`: nincs „mezei vad”; `"Jób 1:21"`, `"Zsolt 90:3"`, `"Zsolt 104:2"`: nincs mező füve. `eredet G2591`, `eredet G4720` → tulajdonnév. A 721/116 LXX-párszám, a `KEZI` osztály, a `vitatott_forrasok.tsv` és a `visszhang_tanuk.tsv` sorai a megengedett parancsokkal nem érhetők el. Megjegyzés: a Tsumura-évszámnál és a két századnál a „lap egyezik az adattal” az olvasó állítását nem cáfolja, csak áthelyezi az adatra. |
| A1: `alap=lap` sorok külső állítással | OK (szúrópróba) | `naplok/F267_olvasoi_talalatok.tsv:216,39,290` | `lxx-hid "Hós 10:8"` → G0173 ἄκανθαι + G5146 τρίβολοι; `lxx-hid "2Móz 15:5"` → G4195 πόντῳ; `lxx-hid "1Kir 18:24"` → G1941 ἐπικαλέσομαι. Mindhárom olvasói állítást az adat igazolja. |
| A1: belső következetesség a jelentésben | ELTÉRÉS | `naplok/F267_jelentes.md:284` | „a HF96 (31 hely, „ezekben a versekben”…)”: a 31 helyes fajta a HF90; a HF96 névelő, 2 hely. |
| A1: belső következetesség a jelentésben | ELTÉRÉS | `naplok/F267_jelentes.md:41`; `naplok/F267_olvasoi_talalatok.tsv:295` | A jelentés szerint a „szót fordítja” minta 58 hely, és 30 kiírt; a TSV összesítő sora 56-ot mond. Az 58 a HF49 egésze (56 + a két „blokkjának mintájára” sor), a kiírt 32. A 27 csak számmal jelzett hely (26+1) ettől helyes. |
| A1: a 0. szakasz állítása a main lapjairól | ELTÉRÉS | `naplok/F267_jelentes.md:14` | „utolsó változásuk 1239dc82” (2026-11-30) csak a HAMART-ra áll: `git log -1 --format='%h %ad' -- lexikon/<ID>_TUDOMANYOS.md` → TEREMT `273564b0` 2026-11-05, ISTENTISZT `4c8a913e` 2026-11-12. A sorszámok egyeznek (main: 910 / 3271 / 2025 sor). |
| D: a code-review elmaradása | ELTÉRÉS | `naplok/F267_jelentes.md:302`; `naplok/F267_atado.md:38` | A jelentés a DT1070-re hivatkozik. `git log -1 -p 0885c7f0` szerint a DT1070 szövege: „A lezárás nem lépéshatár: … a session maga zárja le, legfeljebb 400 ezer tokenig”. A code-review elhagyásáról nem szól. A teljes szinten kötelező lépés elmaradása mögött így csak egy állított integrátori jóváhagyás áll, írott nyom nélkül. |
| D: a két briefmódosító integrátori döntés | NEM ELLENŐRIZHETŐ | `naplok/F267_jelentes.md:14,19` | A lapválasztás és az adat-összevetés csak a session saját jelentésében áll („SendMessage, 2026-12-06”). `git diff --stat 811bbf2a bdb1b0b1 -- dontesek DONTESEK.md` → üres; a `naplok/F267_kerdes.md` csak a K1-et rögzíti. Hogy a `MUNKAMENET.md` „Szereposztás” mit nevez döntésfájlnak, nem néztem meg. |
| A2: nyitott tétel | OK (részben) | `nyitott/uj/f267-z19-friss-olvaso.md:1` | `N-F267a` helyőrzős, E26 0 találat. Az 1Sám 3:26 hiánya igazolt (fent); a BDB-sorok szövege és a #998 draft a megengedett parancsokkal nem ellenőrizhető. |
| A3–A5 | OK (nem érintett) | — | A diff nem ír motívumot, tanulmányt, PaRDeS-réteget vagy nevesített tanítót; a szerzőnevek a lap idézett hibahelyei. |
| A6 | OK | — | E12–E15: 0 találat a helyi futásban. |
| Lista 1: kiszűrt sorok | OK | — | 13 hely a számokból kizárva, a TSV-ben megtartva: 6 `kiesik`, 6 `kezi_tabla`, 1 `nem_eldontheto` (az `adat_ellenorzes` oszlopból). A jelentés szerint 7 véletlen kapu-egyezés kiesett, a KIZARASOK 5 találata ítélet nélkül maradt, és 7 leállított alágens kimenete törölve; ez utóbbi három nem ellenőrizhető. |
| Lista 2: kulcstartomány | OK | — | HF01–HF136 hézagtalan; a lapsorok lefedése fent. A `F266_leltar_hiany.tsv` 454 kulcsát nem számoltam meg (819 soros fájl). |
| Lista 3: a „nulla-diff” hatóköre | OK | — | A repó `lexikon/`, `eszkozok/`, `adat/`, `konkordancia/` fájára vonatkozik. Nem vonatkozik a `~/.pardes/f267_gyors/` újragenerált lapjaira és a scratchpad hét szkriptjére, amelyek a mérést adták. |
| Lista 4: adattáblák sorszáma | OK | — | `git diff --numstat 811bbf2a..bdb1b0b1 -- adat konkordancia` → üres: minden `.tsv` Δ = 0, bontási napló nem kell. Új tábla csak `naplok/` alatt: találatok +294, hibafajták +136 adatsor. |
| Lista 5: ⛔ pontok | OK (részben) | `naplok/F267_kerdes.md:3-17` | A brief egyetlen ⛔-ja (tartalmi kérdés az integrátorhoz): a K1 kérdés, opciók, válasz írásban megvan. A másik két döntés nyoma hiányos (fent). Javítás, újragenerálás, kapumódosítás a diffben nincs. |

**Az ELTÉRÉS-ek súlyossági sorrendben:**

1. **A code-review elmaradása téves döntésszámra hivatkozik.** A DT1070 a lezárás és a kontextus-plafon viszonyáról szól; a teljes szint kötelező lépésének elhagyását nem fedi.
2. **Három igazolhatóan hamis lapi hivatkozás kimaradt a mérésből és a Z20 bemenetéből.** A BDB-eredetű helyek „nem lap-hiba” címkét kaptak, miközben az olvasó nem létező verset lát, a szótárra hárított magyarázattal. Az S1-szám ennyivel alacsonyabb, és az F267-K1 válaszában ígért jelölésnek nincs sora a `hibafajtak.tsv`-ben.
3. **A 136 fajta felfelé torzít.** Az `egyedi` szabály legalább négy párban azonos kulcs azonos baját két fajtának számolja.
4. **A kapu-tábla hat kaput mutat a hétből.**
5. **Rossz fajtaazonosító a 3. szakaszban** (HF96 a HF90 helyett).
6. **58 / 56 és 30 / 32** a jelentés 1. (B) pontja és a TSV között.
7. **A main lapjainak dátuma** a három lapból csak egyre igaz.

### Válasz az 1. ellenőrzéshez (javítókör, 1/1)

1. **Code-review:** a hivatkozás javítva. Az elmaradás írott nyoma az integrátor szó szerinti válasza (`naplok/F267_kerdes.md` F267-K3); a DT1070 csak a lezárásra vonatkozik.
2. **A három BDB-eredetű hely:** visszakerült a mérésbe. Új ítélet: `adat_eredetu`, fajta HF05 (S1, „adat-eredetű, nem generátor”, N-F267a). A számok: 306 → 309 hely, S1 83 → 86.
3. **Egyedi-szabály:** azonos kulcson az azonos kezdetű baj egy fajta lett, a „mezei vad” két helye közös jelleget kapott (HF08). Fajták: 136 → 134 (az adat-eredetű fajtával együtt).
4. **Kapu-tábla:** a hetedik kapu (NAGYBETU_NEVELO, 0 találat) beírva.
5. **Fajtaazonosító:** javítva; a 31 helyes fajta most HF89, mert az újraszámozás után az azonosítók eltolódtak.
6. **58/56, 30/32:** az 1. (B) pont pontosítva.
7. **A main lapjainak dátuma:** mindhárom lapé beírva.
- A két briefmódosító döntés (K2, K4) írott nyoma a `naplok/F267_kerdes.md`-ben, szó szerint.
- Második ellenőrzés az integrátori döntés szerint (egy kör, legfeljebb egy javítókör) nincs.

## Zárás

- **Elkészült:**
  - `naplok/F267_olvasoi_talalatok.tsv`: 292 hely + 2 összesítő sor; idézet, baj, súlyosság, rész, forráskulcs, osztály, jelleg, alap, adat-összevetés;
  - `naplok/F267_hibafajtak.tsv`: 134 fajta; súlyosság, jelleg, forrás, T/H/I helyszám, 3 példahely, fogó kapu, kapuzaj, alap, leltár-hiány;
  - ez a jelentés.
- **Mérés:** 8 rész, 8 alágens; 309 hely / 134 fajta; 0 kiesett idézet; kapu: 8/134 fajta, 39/282 kiírt hely; 95/176 kapuzaj; külső ítélet: 11/21 maradt.
- **Nem változott:** semmi a `lexikon/`, `eszkozok/`, `adat/` alatt (`git diff --stat origin/main` az ág végén).
- **Eltérés:** a lap a mai generátor kimenete, nem a main `lexikon/`-ja (0. szakasz, integrátori döntés).
- **PR:** #1047 (nem draft); a teljes push előtti kapu 0 HIBA a bdb1b0b1-en, a részleges 0 HIBA az 53b064ee-n. A független ellenőrzés 1 kör (ELTÉRÉS: 7 tétel), mind javítva egy javítókörben.
- **Nyitott:** az integrátor szúrópróbája és a Z20 ütemezése (`kovetkezo`). Javítás, újragenerálás, kapumódosítás nem történt.
