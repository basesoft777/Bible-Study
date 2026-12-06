# F267 — a három próbalap friss, nem javító átolvasása, a hibafajták súlyosság szerint (241 Z19): jelentés

**A szerkesztő szava:** „a generátor javitási módszere kell” / „Igen, így” / „a generátornál nem, tudom elfogadni hogy ilyen hosszú a folyamat” — a mért eredmény: a három lapon **319 hibás hely** van (292 kiírt + 27 csak számmal jelzett), **142 hibafajtában** (forráskulcs × értékosztály × jelleg). Súlyosság szerint: **S1 54 fajta / 96 hely, S2 41 / 128, S3 25 / 67, S4 22 / 28**. Ebből indulhat a Z20 hibafajtánkénti javítása. A hét kapu ebből **8 fajtát** fog meg, a kiírt helyekből **39/292**-t (S1: 2/95, S2: 33/98, S3: 3/65, S4: 1/34). A **96 S1-helyből 94-et egyik kapu sem fog meg**. A 176 TUDOMANYOS kapu-találatból **95 zaj** (ALLITAS_SZAM 39/42, ISMETLES 49/49, SZAMKEZDET 3/3, SZAM_EGYEZTETES 4/15), **81 valódi**; ebből **14** olyan, amelyet az olvasás nem jelölt.

**Mért lelet:** 319 hely / 142 hibafajta, S1 96 hely (54 fajta). Kapu fogja a 142 fajtából 8-at, a 96 S1-helyből 2-t. Egyetlen prózamező, a kizárt helyek indoklása (`proza:indoklas_kh`), 117 helyet ad (37%), 13 fajtában.

*FELADATOK #267 · a #241 Z19 lépése · alap: DT1053, DT1064, DT1065 · brief: `F267_FRISSOLVASO_BRIEF.md` (befogadó PR #1042) · ág: `claude/f267-z19-friss-olvaso` · gép: VPS · modell: claude-opus-5-5 (a session és mind a 8 olvasó alágens), medium effort*

## 0. Egyeztetett eltérés a brieftől

- **Az olvasott lap nem a main `lexikon/` fájlja, hanem a mai generátor kimenete** (`~/.pardes/f267_gyors/lexikon/<ID>_TUDOMANYOS.md`). Ez integrátori döntés (2026-12-06, SendMessage). Indoka: a main lapjai a 2026-11-30-i állapotot mutatják (utolsó változásuk 1239dc82), a Z20 és a kapuk viszont a mai generátor kimenetét mérik. Az eltérés nagy: TEREMT 910 / 1332 sor, HAMART 487 / 402 ezer bájt, ISTENTISZT 2025 / 1647 sor. A brief „a main mai állapota” fordulatát az integrátor így értelmezte: „a main mai generátorának kimenete”.
- A main lapján már futó 7 olvasó alágenst leállítottam. A félkész kimenetüket olvasatlanul töröltem, semmit nem használtam fel belőle.
- A gyors próba a gép sorában újrafutott (`--kizarolagos`, a main 908ba9b7 + az ág fejléc-commitja, f54ee218). A `--osszevet ~/.pardes/gyors_proba` eredménye: a három TUDOMANYOS lap „a ts=b:… hash-jegyektől eltekintve azonos: más bemeneti hash”, a KIZARASOK bájtra azonos. A hash a `DONTESEK.md` változása miatt tér el; a szöveg azonos.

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

A szkript laponként igazolja, hogy a részek sorai együtt hézag és átfedés nélkül a lap minden sorát adják (1332 + 3271 + 1647 sor). A Tartalomjegyzék, a Jelmagyarázat és a Kolofon is benne van. Minden részt egy friss opus alágens olvasott, azonos utasítással: a brief súlyossága és sorformátuma, és a függetlenségi tiltólista (F266-jelentés, F241-irányítás, leltár, kapuk, nyom, a repó elavult `lexikon/`-ja). Nyers lapszöveg nem került a fő szálba, csak a találatsorok.

**(B) Találatok és idézet-ellenőrzés.** *scope=8 rész | forras=`naplok/F267_olvasoi_talalatok.tsv` | ts=2026-12-06*
- 294 sor: 292 hely és 2 `ISMETLODO` összesítő sor. Az utasítás szerint a 30-nál többször előforduló minta 30 helye kerül ki külön sorba, a többi csak darabszámmal. A két minta: HAMART r02, „a H/Gnnnn szót fordítja” (58 hely) és „ezekben a versekben” egyversű sorban (31 hely). A csak számmal jelzett 27 hely is beleszámít a 319-be.
- Idézet-ellenőrzés: mind a 292 idézet szó szerint megvan a jelzett lapsorban, **0 sor esett ki**.
- Laponként: TEREMT 50, HAMART 192 (+27), ISTENTISZT 50 kiírt hely.
- A lista lezárása a kapuk megnyitása előtt történt (407ed69e).

**(C) Forrás-hozzárendelés a nyomból.** Minden idézet kezdetéhez a nyomfájl legbelső `hely`-sora adja a sablonkulcsot vagy prózamezőt és a hívás értékosztályát.
- 289 hely forrása megállapítható. 9 csak átfedésből (jel: `fajtak` oszlop `;atfedes`): az idézet táblajellel vagy jegyzetjellel kezdődik, de az átfedő helyek közül egyetlen legbelső marad.
- **3 hely ismeretlen forrású** (ISTENTISZT 124, 922, 1230): több átfedő kulcs, nem találgatok.
- Javítás a lezárás után: az F241-K1 sora a STRONG_SZO-t `proza:indoklas_kh`-hoz köti, én az első futásban `s6.indok`-ot kaptam. Az ok a saját szabályom hibája volt: azonos tartománynál a szülő sablont választottam a gyermek prózamező helyett. A javított szabály a gyermeket adja. Ez csak a forrásoszlopot változtatta, a találatokat nem.

**(D) Hibafajtába vonás (technikai döntés, DT920).**
- Hibafajta = forráskulcs × értékosztály × jelleg. A jelleg a `baj` szövegéből jön, rendezett mintalistával (szkript a jelentés mellett nincs, a szabály ez a bekezdés). Ugyanazon a forráson ugyanis eltérő bajok állnak: a `proza:indoklas_kh` 13 fajtát hordoz.
- Az `egyedi` jellegű hely önálló fajta.
- A fajta súlyossága a legsúlyosabb helyéé. 6 fajtában az olvasók eltérő súlyt adtak (pl. `s4.p9.mutato`: öt S2, egy S4).
- **Külső ítélet (`alap=kulso`): 19 hely.** Ezekben az olvasó lapon kívüli tudásra épít: századok, KJV-számozás, BDB-könyvrövidítés, versszöveg, Onkelos-terjedelem, JAOS-évfolyam. A repó adatával nem ellenőriztem őket, így értelmezések (CLAUDE.md 3. szabály). Az integrátor szúrópróbájában ezek a gyengébbek.

**(E) Kapu-összevetés.** *forras=`lapgen_gyors_proba.py --csak-kapu --kimenet ~/.pardes/f267_gyors --tsv` (181 találat, TUDOMANYOS 176, KIZARASOK 5; 2,7 mp)*
- Egy kapu akkor fog egy olvasói helyet, ha a találata a hely sorában, az idézet ±40 karakteres sávjában áll, és a kapu fajtája a hely jellegével összeillik. Az összeillés nélküli egyezés véletlen: 7 ilyen esett ki, pl. ISMETLES a nem létező oszlopnév sorában.
- Az olvasói helyhez nem illő 102 találatot egyenként ítéltem: valódi, de az olvasás nem jelölte, vagy zaj.
- A KIZARASOK nézet 5 találata a hatókörön kívül esik (az olvasás a TUDOMANYOS lapot olvasta), nincs ítélve.

## 2. A hibafajták, súlyosság szerint

**A súlypont.** A 319 helyből 150 prózamezőből jön (ebből a `proza:indoklas_kh` 117), 159 sablonból, 7 szótári idézetből, 3 ismeretlen forrásból. Az S1-helyek másképp oszlanak: 28 prózából, 68 sablonból vagy idézetből jön.

A legnagyobb fajták, súlyosság, azon belül helyszám szerint (a teljes lista az alábbi táblában és a `naplok/F267_hibafajtak.tsv`-ben):
- **S1**
  - HF01 `e2.jelentes.cimke`, 13 hely (T): a BDB 2. jelentésének első példája (Tírus) jelentéscímke lett, így minden tengeres versről azt állítja, hogy ott a tenger Tíruszt borítja.
  - HF02 `k3.miert.teljesseg.halo.csoport` (`halok=1,n=tobb`), 8 hely (H): a csoport „első” verse betűrendi, nem bibliai sorrendű első.
  - HF03 `proza:indoklas_kh`, 5 hely: téves versszám-átszámozás a Prédikátorban (külső ítélettel vegyes).
  - HF04 `idezet:B18`, 4 hely: BDB-hivatkozás rossz könyvre oldva, külső ítélet.
  - HF05 + HF10 `proza:indoklas_kh` / `proza:olvasoi_indoklas`, 6 hely (T): újszövetségi versnél a héber tehóm a mérce a görög abüsszosz helyett.
  - HF06 `proza:indoklas_kh`, 4 hely (H): a kizárási ok („más szó”) ellentmond a 4. szakasznak.
  - HF07 `proza:modszertan`, 3 hely (H): számok ellentmondanak az 1.2 pontnak.
  - HF08 `s4.p2.helyein.nem_idezi`, 3 hely (H): a szótár által „nem idézett” motívumhely, ahol a szó nem is áll.
- **S2**
  - HF55 `proza:indoklas_kh`, 58 hely (H): Strong-szám a szó helyén. Ezt a STRONG_SZO fogja.
  - HF56 `s6.miert.tsk` (`tobbi=1`), 10 hely: a szavazatszámok versszámnak olvashatók.
  - HF57 `s4.p9.mutato` (`szam=tobb`), 6 hely, mindhárom lapon: nem létező „UBS-jelentés” oszlopra hivatkozik.
  - HF58 `proza:indoklas_kh`, 5 hely: érthetetlen, önismétlő „negatív kritérium” fordulat.
- **S3**
  - HF96 `proza:indoklas_kh`, 31 hely: „ezekben a versekben” egyetlen versre.
  - HF97 `proza:indoklas`, 7 hely: a jegyzetjel után kisbetűs, csonka folytatás.

### A teljes hibafajta-lista (T/H/I: TEREMT/HAMART/ISTENTISZT helyszám; példák: lap:sor; alap: lap / kulso / vegyes)

### S1 — hamis vagy félrevezető (54 fajta, 96 hely)

| fajta | jelleg | forrás (kulcs · osztály) | T/H/I | példák | kapu (fogott) | alap |
|---|---|---|---|---|---|---|
| HF01 | BDB-példa jelentéscímkévé vált | `e2.jelentes.cimke` | 13/0/0 | T:181; T:182; T:187 | nincs | lap |
| HF02 | „első” vers nem a bibliai sorrend szerinti | `k3.miert.teljesseg.halo.csoport` · `halok=1,n=tobb` | 0/8/0 | H:723; H:724; H:725 | nincs | lap |
| HF03 | téves versszám-átszámozás | `proza:indoklas_kh` | 0/5/0 | H:2585; H:2599; H:2600 | nincs | vegyes |
| HF04 | BDB-hivatkozás rossz könyvre oldva | `idezet:B18` | 0/4/0 | H:1334; H:1533; H:1794 | nincs | kulso |
| HF05 | rossz mérceszó (héber a görög helyett) | `proza:indoklas_kh` | 4/0/0 | T:589; T:590; T:591 | nincs | lap |
| HF06 | kizárási ok ellentmond a 4. szakasznak | `proza:indoklas_kh` | 0/4/0 | H:692; H:723; H:726 | nincs | lap |
| HF07 | tartalmi ellentmondás vagy hamis állítás | `proza:modszertan` | 0/3/0 | H:3111; H:3111; H:3111 | nincs | lap |
| HF08 | nem idézett hely, ahol a szó nem is áll | `s4.p2.helyein.nem_idezi` | 0/3/0 | H:1323; H:1416; H:1459 | nincs | lap |
| HF09 | tartalmi ellentmondás vagy hamis állítás | `proza:indoklas_kh` | 0/2/0 | H:2635; H:2694 | nincs | lap |
| HF10 | rossz mérceszó (héber a görög helyett) | `proza:olvasoi_indoklas` | 2/0/0 | T:592; T:593 | nincs | lap |
| HF11 | tartalmi ellentmondás vagy hamis állítás | `s4.p14.hamis.cim` · `n=tobb` | 0/1/1 | H:2217; I:1062 | nincs | lap |
| HF12 | tartalmi ellentmondás vagy hamis állítás | `s4.p2.helyein.csoport` · `nevek=1` | 1/0/1 | T:768; I:804 | nincs | lap |
| HF13 | szavankénti helyszám ellentmond a lap többi helyének | `s4.p6.szo` · `n=tobb,reszek=tobb` | 0/2/0 | H:1873; H:1885 | nincs | lap |
| HF14 | szavankénti helyszám ellentmond a lap többi helyének | `s4.p6.szo.nincs_par` · `n=tobb,reszek=1` | 0/2/0 | H:1867; H:1871 | nincs | lap |
| HF15 | tartalmi ellentmondás vagy hamis állítás | `d13.bent.miert` · `helyek=tobb` | 0/0/1 | I:139 | nincs | lap |
| HF16 | tartalmi ellentmondás vagy hamis állítás | `e2.ubs.nem_egyertelmu` | 0/1/0 | H:260 | nincs | lap |
| HF17 | tartalmi ellentmondás vagy hamis állítás | `idezet:B09` | 1/0/0 | T:212 | nincs | lap |
| HF18 | egyedi: A JAOS 140. évfolyama 2020-as; a 2021-es évszám (a 10. szakasz „Tsumura, 2021” hivatkozásá… | `irod.szakirodalom.doi` · `ev=tobb` | 1/0/0 | T:1214 | nincs | kulso |
| HF19 | tartalmi ellentmondás vagy hamis állítás | `ismeretlen forrás` | 0/0/1 | I:124 | ALLITAS_SZAM (1/1) | lap |
| HF20 | tartalmi ellentmondás vagy hamis állítás | `proza:cimke` | 0/1/0 | H:160 | nincs | kulso |
| HF21 | egyedi: Az 1Móz 6:7-ben nincs „mezei vad” (ember, barom, csúszómászó, ég madara áll); az Alátámasz… | `proza:funkcio` | 0/1/0 | H:2770 | nincs | kulso |
| HF22 | tartalmi ellentmondás vagy hamis állítás | `proza:funkcio` | 0/1/0 | H:2796 | nincs | kulso |
| HF23 | tartalmi ellentmondás vagy hamis állítás | `proza:kapcsolodas` | 0/1/0 | H:630 | nincs | lap |
| HF24 | egyedi: Az 1.3. és a 3. szakasz szerint a Károli mélység-szava 94 versben fordít más szót; a 96 a … | `proza:kivonat` | 1/0/0 | T:23 | nincs | lap |
| HF25 | szavankénti helyszám ellentmond a lap többi helyének | `proza:miert_fontos` | 0/1/0 | H:2295 | nincs | lap |
| HF26 | kétértelmű vagy rossz pontszám-hivatkozás | `proza:miert_fontos` | 0/0/1 | I:1099 | nincs | lap |
| HF27 | tartalmi ellentmondás vagy hamis állítás | `proza:valtozas` | 0/0/1 | I:1565 | nincs | lap |
| HF28 | tartalmi ellentmondás vagy hamis állítás | `s4.p13.lelet` · `n=tobb,m=tobb,minimum=tobb,reszek=tobb` | 0/0/1 | I:1031 | nincs | lap |
| HF29 | tartalmi ellentmondás vagy hamis állítás | `s4.p14.mogott` · `db=1` | 0/0/1 | I:1055 | nincs | lap |
| HF30 | egyedi: A hely rejtett párhuzamként (a kulcsszó nélkül) szerepel, holott a lap szerint a „név” is … | `s4.p14.rejtett.sor` · `kulcsszavak=tobb` | 0/0/1 | I:1059 | nincs | lap |
| HF31 | egyedi: A felsorolásból hiányzik az 1Móz 3:17 (Qal, a szócikkben kiemelve) és az 1Móz 5:29 (Pi'el,… | `s4.p2.helyein` · `csoportok=1` | 0/1/0 | H:1459 | nincs | lap |
| HF32 | téves versszám-átszámozás | `s4.p2.jel.karoli.konyv` · `fej=tobb,vers=tobb,efej=tobb,evers=tobb` | 0/1/0 | H:1533 | nincs | kulso |
| HF33 | egyedi: A BDB sajtóhibás 26:35-ös helye „a motívum helye” jelöléssel áll kiemelve; a motívum helye… | `s4.p2.jel.mark` | 0/0/1 | I:827 | nincs | lap |
| HF34 | tartalmi ellentmondás vagy hamis állítás | `s4.p2.olv.sor.csak_alak.ures` | 0/0/1 | I:535 | ALLITAS_SZAM (1/1) | lap |
| HF35 | egyedi: A név (sém) mellé az ἐπικαλέω-t állítja „ugyanaz a görög szó”-ként, a kárá mondatának szó … | `s4.p6.szo` · `n=tobb,reszek=tobb` | 0/0/1 | I:880 | nincs | kulso |
| HF36 | szavankénti helyszám ellentmond a lap többi helyének | `s4.p6.szo.nincs_par` · `n=tobb,reszek=tobb` | 0/1/0 | H:1877 | nincs | lap |
| HF37 | szavankénti helyszám ellentmond a lap többi helyének | `s4.p6.szo.nincs_par` · `n=1,reszek=1` | 0/1/0 | H:1879 | nincs | lap |
| HF38 | egyedi: A 2Móz 15:5 πόντος szava „tenger” (így a lap 4. szakaszának végén is), itt viszont a Pontu… | `s4.p6.tars.elem` · `n=1` | 1/0/0 | T:827 | nincs | lap |
| HF39 | személynév a köznév helyett | `s4.p6.tars.elem` · `n=tobb` | 0/1/0 | H:1891 | nincs | kulso |
| HF40 | személynév a köznév helyett | `s4.p6.tars.elem` · `n=1` | 0/1/0 | H:1903 | nincs | kulso |
| HF41 | tartalmi ellentmondás vagy hamis állítás | `s4.p7.csalad` · `tagok=1,helyek=tobb` | 0/0/1 | I:894 | nincs | kulso |
| HF42 | egyedi: A héber rész (4.5 LXX-híd) és az áttekintő tábla szerint az ἐπικατάρατος és a κατάρα az אָ… | `s4.p7.zaro.tobbi` | 0/1/0 | H:1193 | nincs | lap |
| HF43 | tartalmi ellentmondás vagy hamis állítás | `s4.p8.eredet.bdb_gyok.nincs` | 0/0/1 | I:987 | nincs | lap |
| HF44 | tartalmi ellentmondás vagy hamis állítás | `s4.p8.rokon.megj.iras` | 0/0/1 | I:979 | nincs | lap |
| HF45 | egyedi: A mondat előtte és a táblázat szerint a szavak 16 ószövetségi versben állnak (13+2+1), nem… | `s5.hid.par` · `nevek=tobb,n=tobb,reszek=tobb` | 0/0/1 | I:1107 | nincs | lap |
| HF46 | tartalmi ellentmondás vagy hamis állítás | `s6.min.parok` · `n=tobb` | 0/1/0 | H:2568 | nincs | lap |
| HF47 | egyedi: Az Onkelos-Targum csak Mózes öt könyvét fordítja (a forrássor is 7 verset mér), a 13-as ne… | `s9.cella.resz` · `szavak=1,n=tobb,nn=tobb,versek=tobb` | 0/0/1 | I:1435 | nincs | kulso |
| HF48 | egyedi: A táblázatban csak egy latin és egy görög tanú áll; szír és rabbinikus tanú nincs a lapon.… | `s9.tanu.bevezeto` · `hagyomanyok=tobb` | 0/0/1 | I:1455 | nincs | lap |
| HF49 | tartalmi ellentmondás vagy hamis állítás | `s9.tanu.bevezeto.kozepkori` · `hagyomanyok=tobb` | 1/0/0 | T:1114 | nincs | lap |
| HF50 | tartalmi ellentmondás vagy hamis állítás | `s9.tanu.db` · `h=tobb,n=tobb` | 0/1/0 | H:3048 | nincs | lap |
| HF51 | egyedi: Damaszkuszi János működése a 8. század első felére esik; a „7. sz.” téves.… | `s9.tanu.ki.kor` | 0/1/0 | H:3056 | nincs | kulso |
| HF52 | egyedi: Ugyanaz a szerző két sorban más századdal áll, ráadásul fordítva: a Galata-kommentár (386 … | `s9.tanu.ki.kor` | 0/1/0 | H:3061 | nincs | kulso |
| HF53 | egyedi: A felsorolásból kimaradt az 1Kir 18:24, holott az 5. szakasz táblázata szerint ott is az ἐ… | `s9.usz.lxx` · `versek=tobb,lemmak=tobb` | 0/0/1 | I:1449 | nincs | lap |
| HF54 | egyedi: A szomszédos oszlop 14 verset sorol, az 5. szakasz szerint 15 ilyen vers van; a 12 egyikke… | `s9.usz.mit.reszben.szopar` · `n=tobb,nn=tobb,db=tobb,on=tobb` | 0/0/1 | I:1449 | nincs | lap |

### S2 — érthetetlen vagy hiányos (41 fajta, 128 hely)

| fajta | jelleg | forrás (kulcs · osztály) | T/H/I | példák | kapu (fogott) | alap |
|---|---|---|---|---|---|---|
| HF55 | Strong-szám a szó helyén | `proza:indoklas_kh` | 0/58/0 | H:695; H:697; H:702 | STRONG_SZO (32/32) | lap |
| HF56 | szavazatszám versszámnak olvasható | `s6.miert.tsk` · `tobbi=1` | 0/9/1 | H:2584; H:2585; H:2634 | nincs | lap |
| HF57 | nem létező oszlopnévre hivatkozik | `s4.p9.mutato` · `szam=tobb` | 2/2/2 | T:734; T:849; H:1265 | nincs | lap |
| HF58 | érthetetlen, önismétlő kizárási fordulat | `proza:indoklas_kh` | 0/5/0 | H:692; H:723; H:724 | nincs | lap |
| HF59 | belső kód vagy zsargon | `proza:valtozas` | 0/2/1 | H:3183; H:3184; I:1565 | nincs | lap |
| HF60 | csonka „több” kifejezés | `s4.p9.tobb` · `n=1` | 0/3/0 | H:1267; H:1269; H:1271 | nincs | lap |
| HF61 | magyarázat nem létező sorokra utal | `s5.magyarazat` · `szakasz=tobb` | 1/1/1 | T:948; H:2374; I:1130 | nincs | lap |
| HF62 | szótári szócikk szerkezete szétesett | `idezet:B14` | 0/1/1 | H:1147; I:555 | nincs | lap |
| HF63 | Strong-szám a szó helyén | `k3.jegyzet.kereses` · `strongok=1,korpuszok=1` | 0/1/1 | H:921; I:466 | nincs | lap |
| HF64 | nyers angol licencszöveg | `kolofon.megjeloles` | 2/0/0 | T:1315; T:1317 | nincs | lap |
| HF65 | belső kód vagy zsargon | `proza:indoklas` | 0/0/2 | I:1388; I:1389 | nincs | lap |
| HF66 | Strong-szám a szó helyén | `s4.p7.nincs_lista.heber` | 0/2/0 | H:1934; H:1972 | nincs | lap |
| HF67 | nem létező oszlopnévre hivatkozik | `s7.hatokor` · `n=tobb,cs=tobb,szakasz=tobb` | 0/1/1 | H:2738; I:1306 | nincs | lap |
| HF68 | egyedi: A „Jelentés (a szó)” oszlopban a κατάθεμα jelentése helyett besorolási megjegyzés áll; a s… | `e2.jelentes.tematikus` | 0/1/0 | H:263 | nincs | lap |
| HF69 | belső kód vagy zsargon | `e2.jm.ketes.tanu` | 1/0/0 | T:223 | nincs | lap |
| HF70 | egyedi: Nem derül ki, mi lehetséges és mi nem egyértelmű a Jel 9:1-2 UBS-jelentésében.… | `e2.ubs.nem_egyertelmu` | 1/0/0 | T:214 | nincs | lap |
| HF71 | egyedi: A magyarázat szerint az UBS-oszlopban a jelentés kódja is áll, a táblázat celláiban azonba… | `e2.ubs_magyarazat` | 0/1/0 | H:285 | nincs | lap |
| HF72 | kétértelmű vagy rossz pontszám-hivatkozás | `ertek.nev` | 1/0/0 | T:744 | nincs | lap |
| HF73 | egyedi: Nem derül ki, melyik helyről mutat ide a kereszthivatkozás (más soroknál ott áll az „innen… | `ismeretlen forrás` | 0/0/1 | I:1230 | nincs | lap |
| HF74 | egyedi: Nem derül ki, melyik forrás megjelölése ez (feltehetően a Károli-szövegé): a sor magában, … | `kolofon.megjeloles` | 1/0/0 | T:1329 | nincs | lap |
| HF75 | Strong-szám a szó helyén | `proza:indoklas` | 0/0/1 | I:1390 | nincs | lap |
| HF76 | egyedi: Az 1Móz 2:5 „kint álló” helyként hivatkozott, de a lap kizárt helyei között nem szerepel.… | `proza:indoklas_kh` | 0/1/0 | H:927 | nincs | lap |
| HF77 | egyedi: A Jer 4:28 sorában az indoklás a Jer 4:23-ról szól; a Jer 4:28 kizárásának saját oka nem d… | `proza:indoklas_kh` | 0/1/0 | H:2677 | nincs | lap |
| HF78 | belső kód vagy zsargon | `proza:negativ_kriterium` | 1/0/0 | T:7 | nincs | lap |
| HF79 | egyedi: A kiejtés itt „rahab”, a 4.5. pontban ugyanez a szó „rachav”; a „rahab” alak a lapon tárgy… | `proza:olvasoi_indoklas` | 1/0/0 | T:572 | nincs | lap |
| HF80 | egyedi: A „Sir” rövidítés (Sirák fia?) magyarázatlan; a versek a Jeremiás siralmaiból valók, amely… | `s4.p14.konyv_sor` · `versek=tobb,db=tobb` | 0/1/0 | H:2246 | nincs | lap |
| HF81 | szótári szócikk szerkezete szétesett | `s4.p2.app.vazlat.eleje` | 0/1/0 | H:1788 | nincs | lap |
| HF82 | egyedi: „Ezt a helyet” a Gal 3:13-ra látszik vonatkozni, de utána a Gal 3:14 áll; nem derül ki, ho… | `s4.p2.helyein.nem_idezi` | 0/1/0 | H:1059 | nincs | lap |
| HF83 | egyedi: „Ezt a helyet” a Zsid 6:8-ra látszik vonatkozni, de utána a Zsid 6:7 áll; nem derül ki, ho… | `s4.p2.helyein.nem_idezi` | 0/1/0 | H:1084 | nincs | lap |
| HF84 | szótári szócikk szerkezete szétesett | `s4.p2.olv.sor.csak_alak` · `n=tobb` | 0/0/1 | I:659 | nincs | lap |
| HF85 | egyedi: A bevezető szerint a motívum helyein előforduló jelentések félkövérek, de csak az 1. az, h… | `s4.p2.olv.sor.szokoz` | 1/0/0 | T:762 | nincs | lap |
| HF86 | szótári szócikk szerkezete szétesett | `s4.p2.olv.sor.szokoz` | 0/0/1 | I:795 | nincs | lap |
| HF87 | ismétlés, semmitmondó mondat | `s4.p2.pont.bizonytalan` · `okok=1` | 1/0/0 | T:768 | nincs | lap |
| HF88 | belső kód vagy zsargon | `s4.p7.nincs_lista.gorog` | 0/1/0 | H:1207 | nincs | lap |
| HF89 | egyedi: A gyök-mező a BDB szövegének kihagyásos töredéke („[…]”), az olvasó számára érthetetlen.… | `s4.p8.heber.gyok` | 0/1/0 | H:2042 | nincs | lap |
| HF90 | belső kód vagy zsargon | `s6.indok` · `darabok=tobb` | 0/1/0 | H:2676 | nincs | lap |
| HF91 | egyedi: A jegyzet nem mondja meg, honnan mutat a hivatkozás, így a hét versnél érthetetlen, miért … | `s6.miert.tsk_karoli.hely_nelkul` | 0/0/1 | I:1286 | nincs | lap |
| HF92 | egyedi: Az egyetlen kapcsolatról előbb azt mondja, hogy „mind” közös igehely (egy elemre „mind”), … | `s8.olvasoi` | 1/0/0 | T:1072 | SZAM_EGYEZTETES (1/1) | lap |
| HF93 | ismétlés, semmitmondó mondat | `s9.lxx.nincs_szo.egy` | 0/0/1 | I:1435 | nincs | lap |
| HF94 | egyedi: A Sefaria forrásként szerepel, de egyik táblasor sem tőle való (a rabbinikus tanú a Chain … | `s9.tanu.lab` | 1/0/0 | T:1132 | nincs | lap |
| HF95 | egyedi: Csonka mondat: nem derül ki, mi áll a 11 versben (az invoc- szócsalád?).… | `s9.usz.mit.reszben.szopar` · `n=tobb,nn=tobb,db=tobb,on=tobb` | 0/0/1 | I:1449 | nincs | lap |

### S3 — nyelvtan (25 fajta, 67 hely)

| fajta | jelleg | forrás (kulcs · osztály) | T/H/I | példák | kapu (fogott) | alap |
|---|---|---|---|---|---|---|
| HF96 | egyes/többes szám | `proza:indoklas_kh` | 0/31/0 | H:695; H:706; H:709 | nincs | lap |
| HF97 | jegyzet utáni kisbetűs, csonka folytatás | `proza:indoklas` | 0/7/0 | H:2934; H:2939; H:2941 | nincs | lap |
| HF98 | egyes/többes szám | `s4.p2.helyein.nem_idezi` | 0/1/2 | H:1323; I:699; I:804 | nincs | lap |
| HF99 | névelő | `k3.miert.teljesseg` | 1/1/0 | T:574; H:691 | nincs | lap |
| HF100 | névelő | `s4.bevezeto` · `darabok=tobb,listak=tobb,szakasz=tobb,pont=tobb,foszotarak=tobb` | 1/1/0 | T:623; H:953 | nincs | lap |
| HF101 | egyes/többes szám | `s4.nyelv.gorog` · `szavak=1,szakasz=tobb,elso=1,utolso=tobb` | 1/0/1 | T:640; I:512 | nincs | lap |
| HF102 | névelő | `s9.osz.rokon` · `sz=tobb,p=tobb` | 0/1/1 | H:3033; I:1441 | nincs | lap |
| HF103 | névelő | `d13.melleklet.mind` · `n=tobb` | 0/0/1 | I:143 | NEVELO_SZAM (1/1) | lap |
| HF104 | egyedi: Hibás tagadó szerkezet: „senki sem kivétel” vagy „nincs kivétel” a helyes.… | `proza:funkcio` | 0/1/0 | H:465 | nincs | lap |
| HF105 | névelő | `proza:indoklas_kh` | 0/1/0 | H:736 | nincs | lap |
| HF106 | egyedi: „a 1Móz” helyett „az 1Móz” kell.… | `proza:indoklas_kh` | 0/1/0 | H:911 | nincs | lap |
| HF107 | egyedi: Személyegyeztetési hiba: a harmadik személyű „Isten” alanyhoz második személyű idézett ige… | `proza:kapcsolodas` | 0/1/0 | H:623 | nincs | lap |
| HF108 | névelő | `s4.att.bevezeto` · `n=tobb,szakasz=tobb,elso=1,utolso=tobb` | 1/0/0 | T:629 | nincs | lap |
| HF109 | névelő | `s4.att.labjegyzet` · `szakasz=tobb,pont=tobb,hat=tobb` | 1/0/0 | T:636 | nincs | lap |
| HF110 | egyes/többes szám | `s4.nyelv.heber` · `szavak=1,szakasz=tobb,elso=1,utolso=tobb` | 1/0/0 | T:740 | nincs | lap |
| HF111 | egyedi: A szótári alaknak ígért címszó ragozott igealak (elveszt).… | `s4.p13.sor` · `n=1,szoalakok=1,helyek=1` | 0/1/0 | H:2190 | nincs | lap |
| HF112 | egyedi: A szótári alaknak ígért címszó ragozott alak (ragadomány).… | `s4.p13.sor` · `n=1,szoalakok=1,helyek=1` | 0/1/0 | H:2199 | nincs | lap |
| HF113 | „kevesebben” személyre használva | `s4.p13.tobbi` · `k=tobb,minimum=tobb` | 0/1/0 | H:2175 | nincs | lap |
| HF114 | „kevesebben” személyre használva | `s4.p14.modszer` · `minimum=tobb,osszes=tobb,n=tobb,nevek=tobb,szakasz=tobb,pont=tobb` | 0/1/0 | H:2211 | nincs | lap |
| HF115 | névelő | `s4.p8.rokon.to_szerint` | 0/1/0 | H:2069 | nincs | lap |
| HF116 | egyedi: Pont és pontosvessző egymás után.… | `s4.p8.rokon.to_szerint` | 0/1/0 | H:2080 | nincs | lap |
| HF117 | egyes/többes szám | `s5.hid.par` · `nevek=1,n=tobb,reszek=tobb` | 1/0/0 | T:906 | nincs | lap |
| HF118 | egyes/többes szám | `s6.hatokor.tobb_vers` · `n=1,helyek=1` | 1/0/0 | T:960 | SZAM_EGYEZTETES (1/1) | lap |
| HF119 | egyes/többes szám | `s8.kov.szomszedos` | 0/1/0 | H:2995 | SZAM_EGYEZTETES (1/1) | lap |
| HF120 | egyes/többes szám | `s9.usz.bevezeto.tematikus` · `helyek=1,n=tobb,e=1` | 0/1/0 | H:3037 | nincs | lap |

### S4 — zaj (22 fajta, 28 hely)

| fajta | jelleg | forrás (kulcs · osztály) | T/H/I | példák | kapu (fogott) | alap |
|---|---|---|---|---|---|---|
| HF121 | igehelyek nem bibliai sorrendben | `d13.egyen.torzs` · `versek=tobb` | 0/5/0 | H:144; H:146; H:149 | nincs | lap |
| HF122 | ismétlés, semmitmondó mondat | `proza:indoklas_kh` | 0/3/0 | H:915; H:2599; H:2617 | nincs | lap |
| HF123 | egyedi: Egyetlen versre a „mind egyenként” értelmetlen sablonfordulat (a 152–156. sorban ötször).… | `d13.ok.fej.egyen` · `n=1` | 0/0/1 | I:152 | SZAM_EGYEZTETES (1/1) | lap |
| HF124 | egyedi: A kiejtés itt „epikaleomai”, a lap minden más helyén „epikaleó”.… | `ismeretlen forrás` | 0/0/1 | I:922 | nincs | lap |
| HF125 | egyedi: A mondat szerint a „következő táblázat” itt jön, valójában a 6. szakasz „Minősítés” című t… | `k3.kh_masutt` · `n=tobb,elemek=1` | 0/1/0 | H:672 | nincs | lap |
| HF126 | egyedi: Félresikerült mondat: a „Minősítés” egy táblázatcím a 6. szakaszban, de a mondatból ez nem… | `k3.kh_masutt` · `n=tobb,elemek=tobb` | 0/0/1 | I:401 | nincs | lap |
| HF127 | tartalmi ellentmondás vagy hamis állítás | `kolofon.hogyan.kiadatlan.datum_nelkul` | 1/0/0 | T:1226 | nincs | lap |
| HF128 | ismétlés, semmitmondó mondat | `kolofon.megjeloles` | 0/1/0 | H:3260 | nincs | lap |
| HF129 | jegyzet utáni kisbetűs, csonka folytatás | `proza:indoklas_kh` | 0/1/0 | H:2657 | nincs | lap |
| HF130 | egyedi: A lap mindenütt „Lámek” alakot használ, itt „Lámekh”.… | `proza:kapcsolat` | 0/1/0 | H:3054 | nincs | lap |
| HF131 | egyedi: A törzs neve itt „hif'íl” átírással áll, a lap táblázatában és lábjegyzeteiben „Hiph'il”; … | `proza:kapcsolodas` | 0/1/0 | H:463 | nincs | lap |
| HF132 | ismétlés, semmitmondó mondat | `proza:kapcsolodas` | 0/1/0 | H:470 | nincs | lap |
| HF133 | ismétlés, semmitmondó mondat | `s4.p14.kov.rejtettel` · `kulcsszavak=tobb,talalat=tobb,szazalek=tobb,rejtett=tobb` | 0/0/1 | I:1055 | nincs | lap |
| HF134 | ismétlés, semmitmondó mondat | `s4.p14.modszer` · `minimum=tobb,osszes=tobb,n=tobb,nevek=tobb,szakasz=tobb,pont=tobb` | 0/0/1 | I:1055 | nincs | lap |
| HF135 | egyedi: Kóbor „>” jel a hivatkozás után.… | `s4.p2.jel.mark` | 0/0/1 | I:563 | nincs | lap |
| HF136 | ismétlés, semmitmondó mondat | `s4.p2.ubs` · `elemek=tobb` | 0/1/0 | H:1076 | nincs | lap |
| HF137 | ismétlés, semmitmondó mondat | `s4.p6.tars` · `n=tobb,p=tobb,tarsak=tobb` | 0/0/1 | I:884 | nincs | lap |
| HF138 | igehelyek nem bibliai sorrendben | `s6.hely` | 0/1/0 | H:852 | nincs | lap |
| HF139 | egyedi: Az összegzés „magas/közepes” szavakat használ, a táblázat Bizonyosság-oszlopa „biztos/kevé… | `s7.lelet` · `n=tobb,cs=tobb,tipusok=tobb,magas=tobb,kozepes=tobb` | 0/1/0 | H:2736 | nincs | lap |
| HF140 | egyedi: A műcímek vegyesen magyarul (Homíliák a zsoltárokról), latinul és angolul (Homilies on Gen… | `s9.tanu.ki.kor` | 1/0/0 | T:1124 | nincs | lap |
| HF141 | egyedi: Nyers, vegyes nyelvű kiadási metaadat (angol „2nd” + francia „éd.”) a műcímben.… | `s9.tanu.ki.kor` | 0/1/0 | H:3052 | nincs | lap |
| HF142 | egyedi: A szakaszban nincs verslánc, a mondat (és a Glossa Ordinaria, a Chain Lineage Browser emlí… | `s9.tanu.lab` | 0/0/1 | I:1462 | nincs | lap |

## 3. A kapuk összevetése

*scope=TUDOMANYOS nézet, 176 kapu-találat | forras=`lapgen_gyors_proba.py --csak-kapu`, kézi ítélet a találatonként | ts=2026-12-06*

| kapu | találat | valódi (olvasói helyhez illik) | valódi, az olvasás nem jelölte | zaj | a zaj forrása |
|---|---|---|---|---|---|
| STRONG_SZO | 65 | 60 | 5 | **0** | — |
| ISMETLES | 49 | 0 | 0 | **49** | a görög és a héber blokkban szó szerint ismételt bevezető- és módszermondatok (`s4.p2.bevezeto.dolt.gorog` 6, `s4.p2.olv.sor.szokoz` 5, `cim.elofordulasok`, `s4.p1/p2/p3.bevezeto.gorog`, `s4.p4.bevezeto` 3–3 …) |
| ALLITAS_SZAM | 42 | 2 | 1 | **39** | állandó módszermondatok „minden/csak” szava (`s4.p9.kov.szinte` 4, `s9.usz.lab` 4, `d12.osszesen.*` 6, `fej.tagabb` 3, `s4.p2.helyein.tartomany` 3, `s4.p3.bevezeto.heber` 3, `s4.p7.labjegyzet` 3, `s8.hatokor` 3 …) |
| SZAM_EGYEZTETES | 15 | 4 | 7 | **4** | `s5.osszesites.eset.eltero`, `s5.osszesites.eset.minusz`, `s7.alat.indoklas_nelkul`, `s9.usz.bevezeto.tematikus` (helyes egyes számú mondatok) |
| SZAMKEZDET | 3 | 0 | 0 | **3** | `d13.bent.miert` („43 igehely; …” táblacella) |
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
- **Amit egyik kapu sem fog:** a 142 hibafajtából 134-et. Ebből az S1 mind az 54 fajtából 52, az S2 41-ből 39, az S3 25-ből 22, az S4 22-ből 21.
  - Az S1-fajták a lap két helyének ellentmondásai, rossz hozzárendelések és rossz címkék. Ezeket a mai hét kapu közül egyik sem méri.
  - Az S3-ból a legnagyobb, a HF96 (31 hely, „ezekben a versekben” egy versre), szintén kapu nélküli. A SZAM_EGYEZTETES a próza belsejében nem lát értékosztályt.

## 4. Amit az olvasás nem látott

- **Hiányzó értékosztályok.** A 142 fajtából 61-nek a forráskulcsához a leltár c-listája (`naplok/F266_leltar_hiany.tsv`) hiányzó értékosztályt jelez (`leltar_hiany` oszlop: többnyire `0` vagy `0,1`). Ezeknél a nulla- vagy egyelemes változat nem jelent meg a három lapon, így az olvasás nem láthatta, hibás-e. Az egész leltárban 454 ilyen kulcs van; a hibafajtához nem kötött kulcsok listája a leltárban marad.
- **A KIZARASOK nézet** (5 kapu-találat) és a lapra nem került sablonhívások (leltár d-lista) nincsenek olvasva.
- **A súlyosság az olvasó ítélete.** A 8 alágens egy-egy részt olvasott; egy hely egyszer, egy olvasótól kapott ítéletet. A 19 külső ítéletű hely nincs a repó adatával igazolva.
- **Egy olvasás nem talál meg minden hibát.** A kapu-összevetés 14 olyan valódi helyet mutatott, amelyet az olvasás nem jelölt. Ez legalább ennyi hiányt jelent, a kapuk által nem mért fajtákban becsülhetetlenül többet.

## 5. Kérdés az integrátornak

Nincs nyitott tartalmi kérdés. A lapválasztás kérdésére az integrátor válaszolt (0. szakasz). A sorolást az integrátor a lapon szúrópróbával nézi; ehhez a legjobb pontok:
- a HF01–HF08 (S1);
- a 19 `alap=kulso` hely;
- az ISMETLES 4 határesete.

## Zárás

- **Elkészült:**
  - `naplok/F267_olvasoi_talalatok.tsv`: 292 hely + 2 összesítő sor; idézet, baj, súlyosság, rész, forráskulcs, osztály, jelleg, alap;
  - `naplok/F267_hibafajtak.tsv`: 142 fajta; súlyosság, jelleg, forrás, T/H/I helyszám, 3 példahely, fogó kapu, kapuzaj, alap, leltár-hiány;
  - ez a jelentés.
- **Mérés:** 8 rész, 8 alágens; 319 hely / 142 fajta; 0 kiesett idézet; kapu: 8/142 fajta, 39/292 kiírt hely; 95/176 kapuzaj.
- **Nem változott:** semmi a `lexikon/`, `eszkozok/`, `adat/` alatt (`git diff --stat origin/main` az ág végén).
- **Eltérés:** a lap a mai generátor kimenete, nem a main `lexikon/`-ja (0. szakasz, integrátori döntés).
- **Nyitott:** az integrátor szúrópróbája és a Z20 ütemezése (`kovetkezo`). Javítás, újragenerálás, kapumódosítás nem történt.
