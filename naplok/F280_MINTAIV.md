# F280 — mintaív az enyhe kör lapmondataihoz (D7, D8 3.; F241-K23)

`scope=TEREMT-001, HAMART-001, ISTENTISZT-001 (TUDOMANYOS nézet), a felmérés 62 nem prózai S2–S4 fajtája és az F278 jelentésének „Az enyhe kör (D8) bemenete” sorai | forras=a lapok és a forrásnyom: ~/.pardes/f278/uj/lexikon (az F278 ágának gyors próbája, 2026-12-07 22:14; a main + az F278 S1-javításai); a sablonsorok: az F278 ágának adat/lapgen_sablonok.tsv-je (cc6c981c); a fajták: naplok/F267_hibafajtak.tsv, naplok/S2S4_FELMERES_2026-12-07.md | ts=2026-12-08`

*A tervező gazda 3 (claude-opus-5-5) írta, kód előtt. Sablonsor és mondatot változtató kód csak a jóváhagyás után készül (D7).*

## Hogyan olvasd

- Egy sor egy sablonsor (vagy sablonsor-család): a **régi** mondat a lapon álló alakban, a hely (`T`, `H`, `I` = TEREMT, HAMART, ISTENTISZT; a szám a lap sora a fenti próbán), az **új** mondat minden változatban, a három lap valós értékeivel. Ahol egy változat a három lapon nem jelenik meg, a példa szintetikus, és ez oda van írva.
- **Számsemleges** (D8 3.): ahol lehet, az új mondat szám szerint nem változik, így egy sor elég, változatot nem kell karbantartani. Ahol nem lehet, a változatok (egy-, több-, nullaelemes) mind itt állnak.
- A **jóváhagyandó** az új mondat szövege. A kitöltés (szám, lista, név) a lapon a mai adatból jön; ahol a kitöltés a javítással együtt változik, az külön jelölve.
- A **G3** (a 4. szakasz kettős számozása) döntés, nem mondat: az eleje alatt kérdésként áll, mert a G2 hivatkozó mondatai rajta múlnak.

**Összesen:** 39 számozott tétel; ebből 38 jóváhagyandó mondat (a 9.7-ben csak a kitöltés változik). 16 új sor (főleg egy- és mindelemes változat); a többi tételben meglévő sorok szövege változik, a kulcsuk a tétel fejében áll. 5 tétel számsemleges (1.1, 1.3, 1.6, 1.8, 2.6: egy sor minden számra). Mellette a G3 döntése (0.) és a szövegváltozás nélküli javítások (10.). A felmérés „kb. 35 sor” becslésénél több, mert a változatokat és az F278 bemenetét is soroltam.

## 0. Döntés a mondatok előtt: a 4. szakasz kettős számozása (G3, HF67)

A 4. szakaszban a görög és a héber rész a pontokat egyaránt 4.1-től számozza, a közös pontok a hosszabb rész után folytatódnak (ISTENTISZT: görög 4.1–4.7, héber 4.1–4.8, közös 4.9–4.11). Ez jóváhagyott szerkezet (Z13 O70, D55 10.; `szamitas/szocikkek.pont_szamozas`), de minden szöveges „4.x pont” hivatkozás kétértelmű (HF67, HF93, HF96, HF103).

| | mit jelent | ár | a hivatkozó mondat |
|---|---|---|---|
| **(A) ajánlott** | a számozás marad; minden hivatkozás megnevezi a nyelvi részt („a héber rész 4.2. pontja”) | 6 sablonsor (lent, 2. csoport) | egyértelmű; a horgony ma is nyelvenként külön |
| (B) | folytonos számozás (görög 4.1–4.7, héber 4.8–4.15, közös 4.16–4.18) | a pontszámozás kódja; a három lap minden 4.x címsora és a Tartalomjegyzék változik | a hivatkozás magában egyértelmű |

Az (A) a jóváhagyott szerkezetet nem bontja, és a hiba a hivatkozásban van, nem a számozásban. A lenti mondatok az (A) szerint készültek; a (B) választásakor a 2. csoport hivatkozásai „a 4.9. pont” alakra egyszerűsödnek.

## 1. G1 — szám-egyeztetés (12 fajta, 15 hely; kapu: F275 `SZAM_EGYEZTETES`, `SZAM_VALTOZAT`)

**1.1 `s4.p2.helyein.nem_idezi`** (HF60, HF91) — *számsemleges*
- régi: „A szótár **ezt a helyet** nem idézi: 1Móz 13:4, 21:33, 26:25, Zsolt 116:4, 116:13, 116:17, Jóel 2:32, Sof 3:9.” (I:699; egyes szám nyolc helyre)
- új: „A szótár nem idézi: {versek}.”
  - H:1059: „**A motívum helyein:** Gal 3:13 → a szócikk egésze — átkozott, Isten átka alatt álló. A szótár nem idézi: Gal 3:14.”
  - I:699: „… A szótár nem idézi: 1Móz 13:4, 21:33, 26:25, Zsolt 116:4, 116:13, 116:17, Jóel 2:32, Sof 3:9. Csak egy verstartomány részeként idézi, jelentésponthoz nem köthető: 1Kir 18:25.”
  - (A mondat így a mellette álló, már jóváhagyott „Csak egy verstartomány részeként idézi …: 1Kir 18:25.” mintáját követi.)

**1.2 `s8.lelet`, `s8.lelet.nyitott`** (HF85, egy elemre „mind”; a `s8.tipus.mind` változatlan, az egy kapcsolatos sor nem hívja)
- régi (T:1074): „A motívumot 1 kapcsolat köti 1 másik motívumhoz (Hádész/Seol: 1 kapcsolat), **mind** „közös igehely”; további 1 kapcsolat megítélése nyitott.”
- új, két új sorral (`s8.lelet.egy`, `s8.lelet.egy.nyitott`):
  - egy kapcsolat (T:1074): „A motívumot egy kapcsolat köti egy másik motívumhoz (Hádész/Seol), típusa „közös igehely”; további 1 kapcsolat megítélése nyitott.”
  - egy kapcsolat (H:2984): „A motívumot egy kapcsolat köti egy másik motívumhoz (Névbe vetett segítségülhívás), típusa „szomszédos”; további 1 kapcsolat megítélése nyitott.”
  - több kapcsolat (I:1383, változatlan): „A motívumot 3 kapcsolat köti 2 másik motívumhoz (Hádész/Seol: 2 kapcsolat, Bűn gyűrűzése: 1 kapcsolat), mind „szomszédos”; további 3 kapcsolat megítélése nyitott.”
  - nyitott nélkül: ugyanígy, a „; további … nyitott” rész nélkül (a három lapon nem jelenik meg).

**1.3 `s8.kov.szomszedos` és `s8.kov.tartalmi` → egy sor** (HF85, HF111) — *számsemleges; hamis állítás javítása*
- régi (T:1074): „A kapcsolatok között tartalmi kapcsolat is van, nem csak szövegközelség.” — **hamis:** a kapcsolattípus csak `szomszédos` (ugyanaz a fejezet) vagy `közös_igehely` lehet (`adat/SEMA.md` 2.33: „a közös fejezet vagy szókészlet önmagában nem bizonyít szándékos utalást”); a `tartalmi` mondat a „közös igehely” típusra áll, amely szintén szövegközelség.
- régi (H:2984, I:1383): „Ezek a kapcsolatok eddig csak szövegközelségen alapulnak, tartalmi kapcsolat még nincs igazolva.” (egy kapcsolatra is többes szám)
- új (mindhárom lapon): „Ez a szövegközelség (ugyanaz a fejezet vagy ugyanaz a vers) tartalmi kapcsolatot még nem igazol.”

**1.4 `s4.nyelv.gorog`, `s4.nyelv.heber`** (HF94, HF104; és a G3 (A) hivatkozása) — két új sor: `.egy`
- régi (I:512): „A motívumot hordozó görög **szavak**: ἐπικαλέω (epikaleó). Szavanként a szótári adatok a 4.1–4.7 pontban.”
- új:
  - egy szó (I:512): „A motívumot hordozó görög szó: ἐπικαλέω (epikaleó). Szótári adatai a görög rész 4.1–4.7. pontjában állnak.”
  - egy szó (T:742): „A motívumot hordozó héber szó: תְּהוֹם (tehóm). Szótári adatai a héber rész 4.1–4.7. pontjában állnak.”
  - több szó (I:634): „A motívumot hordozó héber szavak: קָרָא (kárá) és שֵׁם (sém). Szavanként a szótári adatok a héber rész 4.1–4.8. pontjában állnak.”
  - nincs szó: a meglévő `.ures` sor, változatlan.

**1.5 `s5.hid.par`** (HF109)
- régi (T:908): „… egy szón keresztül kapcsolódnak össze: a תְּהוֹם (tehóm). **Ezek** 35 ószövetségi versében a görög fordítás 30 versben …”
- új, egy új sorral (`s5.hid.par.egy`):
  - egy szó (T:908): „A görög Ószövetség és az Újszövetség szavai egy szón keresztül kapcsolódnak össze: a תְּהוֹם (tehóm). E szó 35 ószövetségi versében a görög fordítás 30 versben ugyanazt a szót használja, mint az Újszövetség, 5 versben mást.”
  - több szó (H:2308): „… két szón keresztül kapcsolódnak össze: az אָרַר (árar) és a שָׁחַת (sáchat). E szavak 14 ószövetségi versében a görög fordítás 7 versben ugyanazt a szót használja, mint az Újszövetség, 6 versben ugyanannak a szócsaládnak egy másik tagját, 1 versben mást.”

**1.6 `s6.hatokor.tobb_vers`** (HF110) — *számsemleges*
- régi (T:962): „A helyek közül 1 több versre terjed (Jel 9:1-2); **ezekhez** a versenként megadott kereszthivatkozásokat ez az összevetés nem vizsgálja.”
- új: „Ez az összevetés a több versre terjedő helyek ({helyek}) versenként megadott kereszthivatkozásait nem vizsgálja.”
  - T:962: „Ez az összevetés a több versre terjedő helyek (Jel 9:1-2) versenként megadott kereszthivatkozásait nem vizsgálja.”
  - H:2375: „Ez az összevetés a több versre terjedő helyek (1Móz 4:10-11, Ézs 24:5-6, Hós 4:1-3, Sof 1:2-3, Gal 3:13-14, Zsid 6:7-8) versenként megadott kereszthivatkozásait nem vizsgálja.”

**1.7 `s9.usz.bevezeto.tematikus`, `.szo_nelkul`, `.szopar`, `s9.usz.bevezeto`** (HF112; és a „közülük 0 esetében”) — egy új sor: a `.nulla` záró mondat
- régi (H:3026): „A motívum újszövetségi helyein a hozzá tartozó görög szavak állnak; **a Jel 22:3 helyeken** a kapcsolat tematikus, ezek nélkül. A táblázat megmutatja, hogyan fordítja e szavakat a latin Vulgata, érinti-e őket szövegváltozat, és **mely Genezis könyvéhez** tartozó ószövetségi versek görög fordításában fordulnak elő. A vizsgált görög szócsaládok száma 2; közülük 1 esetében …”
- régi (I:1421): „… A vizsgált görög szócsaládok száma 1; **közülük 0 esetében** a Vulgata mindkét szövetségben ugyanazt a latin szócsaládot használja.”
- új:
  - H:3026: „A motívum újszövetségi helyein a hozzá tartozó görög szavak állnak, kivéve, ahol a kapcsolat tematikus, e szavak nélkül: Jel 22:3. A táblázat megmutatja, hogyan fordítja e szavakat a latin Vulgata, érinti-e őket szövegváltozat, és a Genezis könyvének mely ószövetségi verseiben fordulnak elő a görög fordításban. A vizsgált görög szócsaládok száma 2; közülük 1 esetében a Vulgata mindkét szövetségben ugyanazt a latin szócsaládot használja.”
  - `.szo_nelkul` ugyanígy, „ahol a kapcsolat a motívum jellegzetes szava nélküli” résszel (a három lapon nem jelenik meg).
  - nulla (I:1421, a záró mondat új alakja minden `s9.usz.bevezeto*` soron): „… A vizsgált görög szócsaládok száma 1; a Vulgata egyiknél sem használja mindkét szövetségben ugyanazt a latin szócsaládot.”

**1.8 `d13.ok.fej.egyen`, `d13.ok.fej.csoport`** (HF115) — *számsemleges*
- régi (I:152): „eskü vagy tanúhívás — 1 vers, **mind egyenként**”
- új: „{n} vers, egyenként elbírálva” · „{n} vers, csoportosan kizárva” (a 1.3 táblájának sorcímkéi: „Csoportosan kizárva”, „Egyenként elbírálva és elutasítva”)
  - I:152: „eskü vagy tanúhívás — 1 vers, egyenként elbírálva”
  - H:144: „átok-kimondás, a következmény továbbterjedése nélkül — 30 vers, egyenként elbírálva”
  - I:141: „a hívás igéje a név nélkül — 246 vers, csoportosan kizárva”
  - a vegyes sor (`d13.ok.fej`) változatlan: „36 vers (ebből csoportosan 14, egyenként 22)”.

**1.9 `s4.p14.modszer`** (HF126, HF106 a G9-ből) — egy új sor: `.mind`
- régi (I:1046): „… Ilyen kulcsszava a motívum 2 szava közül **2-nak** van: … **A többi szónál nincs ilyen szótári alak** (vagy a szó 3 helynél **kevesebben** áll), ezért azoknál …”
- új:
  - nem mindnek van (H:2218): „A rejtett és a hamis párhuzam a Károli állandó magyar kulcsszavával mérhető: azzal a magyar szóval, amely a szó motívumhelyeinek legalább felében ugyanabban a szótári alakban áll (legalább 3 helyen álló szónál). Ilyen kulcsszava a motívum 15 szava közül 2 szónak van: az אֲדָמָה (adámá): „föld” és az אָרַר (árar): „átkoz”. A többi szónál nincs ilyen szótári alak (vagy a szó kevesebb mint 3 helyen áll), ezért azoknál a rejtett és a hamis párhuzam ezzel a módszerrel nem mérhető; a magyar szavaik a 4.10-ban állnak.”
  - mindnek van (I:1046, `.mind`): „… (legalább 3 helyen álló szónál). Ilyen kulcsszava a motívum mindegyik szavának van: az ἐπικαλέω (epikaleó): „hív”, „segítségül” és a קָרָא (kárá) + שֵׁם (sém): „név”.” (a „többi szó” mondata elmarad)
  - (a „{n}-nak” rag helyett „{n} szónak”: az „1-nak”, „5-nak” hibát nem engedi)

**1.10 `s4.p6.tars`, `s4.p6.tars.ures`** (HF129) — két új sor: `.mind`
- régi (I:884): „**קָרָא (kárá)** H7121: a Septuaginta 680 versében szerepel; **ezek közül 680 versben** található számításba vett görög szó.”
- új:
  - mind (I:884, T:829): „**קָרָא (kárá)** H7121: a Septuaginta 680 versében szerepel, és mindegyikben található számításba vett görög szó. A legerősebben társuló szavak: …”
  - nem mind: a mai sor, változatlan („… 680 versében szerepel; ezek közül 600 versben …”; a három lapon nem jelenik meg).

## 2. G2 — névelő és a 4.x hivatkozás (7 fajta, 10 hely; kapu: F275 `NEVELO_ROGZITETT`, `NEVELO_HIANY`, `NEVELO_SZAM`)

**2.1 `k3.miert.teljesseg`** (HF92): „**Motívum** szavainak teljes bibliai keresése” → „A motívum szavainak teljes bibliai keresése” (a testvérsorok alakja).

**2.2 `s4.bevezeto`** (HF93; G3 (A))
- régi (I:494): „… A szavak szótári jelentéseit [4.2. pont](#szotari-heber-2) tárgyalja részletesen, elsősorban héberül a BDB, görögül a Thayer alapján.”
- új (I:494, T:625, H:953): „… A szavak szótári jelentéseit a héber rész [4.2. pontja](#szotari-heber-2) és a görög rész [4.2. pontja](#szotari-gorog-2) tárgyalja részletesen, elsősorban héberül a BDB, görögül a Thayer alapján.”
- egynyelvű motívumon (a három lapon nem jelenik meg): „… a héber rész [4.2. pontja](…) tárgyalja részletesen, elsősorban a BDB alapján.”

**2.3 `s4.att.bevezeto`** (HF102; G3 (A))
- régi (T:631): „… A részletek **4.1–4.7. pontban** olvashatók.”
- új (T:631, H:959, I:500): „… A részletek a görög és a héber rész pontjaiban olvashatók.” (egynyelvű motívumon: „a héber rész pontjaiban”)

**2.4 `s4.att.labjegyzet`, `.hiany`** (HF103; G3 (A))
- régi (T:638): „… A szavak társulását valamennyi ószövetségi előfordulásuk alapján mutatja [4.5. pont](#szotari-heber-6); …”
- új (T:638, H:979, I:508): „… A szavak társulását valamennyi ószövetségi előfordulásuk alapján a héber rész [4.5. pontja](#szotari-heber-6) mutatja; a motívumhoz tartozó versek görög szavait a 9. szakasz (Hatástörténet) ismerteti. Ezért a két adat eltérhet.”

**2.5 `s9.osz.rokon`** (HF96; G3 (A))
- régi (H:3022, I:1417): „A héber szavak rokon nyelvi hátteréről a BDB-szótár alapján **4.7 szakaszban** olvashatunk.”
- új: „A héber szavak rokon nyelvi hátteréről a BDB-szótár alapján a héber rész [4.7. pontja](#szotari-heber-8) szól.” (horgonnyal, mint a 2.2–2.4)

**2.6 `d13.melleklet.mind`** (HF97) — *számsemleges*
- régi (I:141): „A csoport **mind a 246** verse a kizárt helyek mellékletében áll.” (a 51-nél „mind a 51”)
- új (T:142, H:141, I:141): „A csoport minden verse a [kizárt helyek mellékletében](…) áll.” (a szám a sor fejében már áll: „246 vers, csoportosan kizárva”)

**2.7 `s4.p8.rokon.to_szerint`** (HF107, és vele a HF108 „.;”)
- régi (H:2078): „Ez a szócikk nem közöl azonosítható BDB-adatot a szó rokon nyelvi alakjairól.**; a** עָצַב (ácav) ige szócikke szerint:”
- új: „{elo} {to|Az} ige szócikke szerint:” → H:2078: „Ez a szócikk nem közöl azonosítható BDB-adatot a szó rokon nyelvi alakjairól. Az עָצַב (ácav) ige szócikke szerint:”

## 3. G4 — belső azonosító az olvasói név helyén (4 fajta, 6 hely; kapu: F275 `KOD_NYERS`)

**3.1 `k3.jegyzet.kereses`** (HF57)
- régi (H:921): „Forrás: keresés **G2704**; a STEPBible görög szövege (TAGNT).”
- új: „Forrás: keresés {szavak}; {korpuszok}.”, a szó a lap szóírásával (a Strong-szám a címkében, mint a 4. szakaszban):
  - H:921: „Forrás: keresés a καταράομαι (kataraomai) szóra; a STEPBible görög szövege (TAGNT).”
  - I:466: „Forrás: keresés az ἐπικαλέω (epikaleó) szóra; a STEPBible görög szövege (TAGNT).”
  - több szó (szintetikus): „Forrás: keresés a קָרָא (kárá) és a שֵׁם (sém) szóra; …”

**3.2 `s4.p7.nincs_lista.gorog`, `.heber`** (HF61, HF81) — a mondat a `s4.p6.tars.nincs` alakját követi
- régi (H:1207): „**G1944** · *a forrás nem tárgyalja* *(**SECE**: nincs héber megfelelő-lista)*”
- új:
  - H:1207: „**ἐπικατάρατος (epikataratosz)** G1944 — *a forrás nem tárgyalja* *(a SECE szólista nem ad hozzá héber megfelelőt)*”
  - H:1943: „**אָלָה (álá)** H0423 — *a forrás nem tárgyalja* *(a SECE szólista nem ad hozzá görög megfelelőt)*”
  - H:1981: „**עִצָּבוֹן (iccávón)** H6093 — ugyanígy”
  - („SECE szólista” a Kolofon forrástáblájának neve.)

*(HF83, motívum-azonosító a 6. szakasz indoklásában: a mai lapon nem áll — a HAMART-lapon csak a saját azonosító fordul elő; nem mondat, a kör méri újra.)*

## 4. G5 — a mondat a kiírt tábla nevét mondja (9 fajta, 17 hely; kapu: F275 `HIVATKOZAS`, a név a táblafej-állandóból)

**4.1 `s4.p9.mutato`** (HF51)
- régi (T:736, H:1265, I:628): „A versenkénti jelentést a [2. Előfordulások](#2-előfordulások) táblázatának **„UBS-jelentés”** oszlopa mutatja; …”
- új: „A versenkénti jelentést a [2. Előfordulások](#2-előfordulások) táblázatának „Az Egyesült Bibliatársaságok szótára szerinti jelentés” oszlopa mutatja; a szó további előfordulásaihoz külön szóismertetés tartozik. Forrás: az UBS Dictionary of New Testament Greek.”

**4.2 `e2.ubs_magyarazat`** (HF66)
- régi (H:285): „… Szavanként a hivatkozott jelentés **kódja és** rövid magyarázata áll; …” (a cellában kód nincs)
- új: „… Szavanként a hivatkozott jelentés rövid magyarázata áll; …” (a mondat többi része változatlan)

**4.3 `s5.magyarazat`** (HF55) — egy új sor: `.tobb_sor`
- régi (T:950, H:2363, I:1106): „*… Ha nem a motívum görög szava szerepel a versben, a fordítás szóválasztása látható; **a külön sorok a versben együtt szereplő szavakat mutatják**, akárcsak a 9. szakasz ószövetségi összevetése.*” (a három lap táblájában versenként egy sor áll; mérve: ismétlődő vers 0)
- új:
  - versenként egy sor (mindhárom lap): „*A görög szavak a Septuaginta szövegéből származnak. Ha nem a motívum görög szava szerepel a versben, a fordítás szóválasztása látható.*”
  - ha egy vers több sorban áll (a három lapon nem jelenik meg): „*… a fordítás szóválasztása látható. Ha egy versben a motívum több szava áll, mindegyik külön sorban szerepel.*”

**4.4 `s7.hatokor`** (HF62)
- régi (H:2727): „*… A **PaRDeS-szint** oszlop a kapcsolat jellegét írja le …; a helyek szintje a 2. szakaszban áll.*” (a 7. tábla oszlopa „Értelmezési szint”; a 2. tábláé „PaRDeS-szint”)
- új (H:2727): „*A táblázat a motívum 56 kapcsolatát sorolja fel (forrás: a kapcsolat-tábla); a kapcsolatok 42 igehelyet kötnek össze. Az „Értelmezési szint” oszlop a kapcsolat jellegét írja le (Remez: a két hely egymásra mutat), nem a célhely saját szintjét; a helyek szintje a 2. szakasz táblázatának „PaRDeS-szint” oszlopában áll.*” (I:1282 ugyanígy, 16 kapcsolat, 20 igehely)

**4.5 `s7.lelet`, `.alacsony`, `.mind_magas`** (HF131)
- régi (H:2725): „A motívum helyei közötti 56 kapcsolat 42 igehelyet köt össze: 43 párhuzam, 7 kontraszt, 6 variáns; **26 magas, 30 közepes** bizonyosságú.”
- új (a Bizonyosság oszlop szavai, `adat/olvasoi_nevtabla.tsv` `megbizhatosag`):
  - H:2725: „A motívum helyei közötti 56 kapcsolat 42 igehelyet köt össze: 43 párhuzam, 7 kontraszt, 6 variáns; bizonyosság szerint 26 biztos, 30 kevésbé biztos.”
  - I:1280: „… 13 párhuzam, 2 beteljesedés, 1 variáns; bizonyosság szerint 13 biztos, 3 kevésbé biztos.”
  - `.alacsony` (szintetikus): „…; bizonyosság szerint 5 biztos, 3 kevésbé biztos, 2 bizonytalan.” · `.mind_magas` (szintetikus): „…; bizonyosság szerint 4 biztos.”

**4.6 `k3.kh_masutt`** (HF117, HF118)
- régi (H:672): „A kereszthivatkozások alapján vizsgált 99 eset (TSK-kereszthivatkozás: 99) a [6. Kereszthivatkozások](#6-kereszthivatkozások) szakaszban, **a következő táblázatban szerepel: Minősítés.**”
- új:
  - H:672: „A kereszthivatkozások alapján vizsgált 99 eset (TSK-kereszthivatkozás: 99) a [6. Kereszthivatkozások](#6-kereszthivatkozások) szakasz „Minősítés” táblázatában szerepel.”
  - I:401: „A kereszthivatkozások alapján vizsgált 61 eset (TSK-kereszthivatkozás: 19 és Károli-kereszthivatkozás: 42) a [6. Kereszthivatkozások](#6-kereszthivatkozások) szakasz „Minősítés” táblázatában szerepel.”

**4.7 `s9.tanu.lab`** (HF87, HF134) — a sor paramétert kap: a tábla „Forrás” oszlopában ténylegesen álló források
- régi (mindhárom lap): „*A tanúk forrásai: a HistoricalChristianFaith kommentár-adatbázis és a Sefaria (egyházatyák, rabbinikus források), a Glossa Ordinaria jegyzetei és a Chain Lineage Browser. Az összefoglaló mondat a forrásszövegen ellenőrizve áll a táblázatban; a versláncok adata (…) a lekérdezés megismétlésével ellenőrizve. Az egyházatyák és a rabbinikus források szövegét a szócikk nem idézi. A Chain Lineage Browser bibliai hivatkozásai a BiblIndexből valók (…).*” (a TEREMT táblájában Sefaria nincs; az ISTENTISZT-ében csak a HistoricalChristianFaith, verslánc nincs)
- új (a mai táblák „Forrás” oszlopából olvasva; a megvalósításkor a modellből):
  - I:1438 (egy forrás, verslánc nélkül): „*A tanúk forrása: a HistoricalChristianFaith kommentár-adatbázis. Az összefoglaló mondat a forrásszövegen ellenőrizve áll a táblázatban. A tanúk szövegét a szócikk nem idézi.*”
  - T:1134: „*A tanúk forrásai: a HistoricalChristianFaith kommentár-adatbázis, a Glossa Ordinaria jegyzetei és a Chain Lineage Browser. Az összefoglaló mondat a forrásszövegen ellenőrizve áll a táblázatban; a versláncok adata (szerző, mű, század, nyelv, az együtt idézett versek) a lekérdezés megismétlésével ellenőrizve. A tanúk szövegét a szócikk nem idézi. A Chain Lineage Browser bibliai hivatkozásai a BiblIndexből valók (Institut des Sources Chrétiennes, CNRS – HiSoMA, Lyon).*”
  - H:3054: mint a T:1134, a forráslista: „a HistoricalChristianFaith kommentár-adatbázis, a Sefaria, a Glossa Ordinaria jegyzetei és a Chain Lineage Browser”.

## 5. G7 — a Kolofon forrásmegjelölései (3 fajta, 4 hely; a licenc szövege szó szerint marad)

**5.1 `kolofon.megjeloles` és egy új bevezető sor (`kolofon.megjeloles.bevezeto`)** (HF58, HF69, HF120)
- régi (T:84–112): címke és felvezetés nélküli dőlt sorok egymás után, pl. „*Refer others to github.com/STEPBible as the source of the data.*”, „*Országos Széchényi Könyvtár, Magyar Elektronikus Könyvtár (MEK 00161)*”; az lxx-morph két sorban (T:86, T:106).
- új: egy bevezető sor, alatta adatkészletenként egy sor, a forrás nevével (a Kolofon forrástáblájának neve), az adatkészlet megjelölései összevonva:
  - bevezető: „**A licencek előírt forrásmegjelölései** (eredeti nyelven, ahogy a licenc kéri):”
  - „*Károli-fordítás (1908):* Országos Széchényi Könyvtár, Magyar Elektronikus Könyvtár (MEK 00161)”
  - „*lxx-morph:* lxx-morph, © Seth Kushniryk, CC BY 4.0, github.com/OpenScriptorium/lxx-morph. LXX morphology data by Seth Kushniryk, CC BY 4.0, derived from Rahlfs Septuagint (Eliran Wong digital edition).”
  - „*STEPBible-adatok:* Data created by www.STEPBible.org based on work at Tyndale House Cambridge (CC BY 4.0) · Refer others to github.com/STEPBible as the source of the data.”
  - (a sorok adatkészlethez rendelése a megvalósításkor az `adat/licencek.tsv` soraiból jön; a fenti hármon túl ugyanígy)

## 6. G8 — a kereszthivatkozás „innen” mezője (3 fajta, 12 hely)

**6.1 `s6.miert.tsk`, `.cel`, `.hely_nelkul`** (HF50) — a szavazatszám zárójelbe kerül, versszámnak nem olvasható
- régi (H:2573–2574): „A Treasury of Scripture Knowledge utalása innen: az 1Móz 6:5**, 20, 21** olvasói szavazat.”
- új:
  - egy utalás (H:2571): „A Treasury of Scripture Knowledge utalása innen: az 1Móz 6:5 (olvasói szavazat: 25; a Károli-kereszthivatkozások között is szerepel).”
  - több utalás ugyanonnan (H:2573–2574): „A Treasury of Scripture Knowledge utalása innen: az 1Móz 6:5 (két utalás, olvasói szavazat: 20, 21).”
  - célhellyel (I:1182 körül): „A Treasury of Scripture Knowledge utalása innen: az 1Krón 16:8, ide: a Zsolt 105:15 (olvasói szavazat: 22).”
  - (I): „… innen: a Róm 10:12 (három utalás, olvasói szavazat: 15, 18, 15).”

**6.2 `s6.miert.tsk_karoli.hely_nelkul`** (HF84, HF68): a forráshely kitöltése a javítás (a mondat a meglévő `s6.miert.tsk_karoli`: „… kereszthivatkozása innen: az 1Kor 1:2.”). Ha a megvalósításkor mérve van utalás, amelynek kiinduló helye az adatban nincs, a mondata: „A Treasury of Scripture Knowledge és a Károli-fordítás kereszthivatkozása; a kiinduló helyet az adat nem rögzíti.” *(nem mért; csak akkor kerül a lapra, ha a mérés ilyet talál)*

## 7. G9 — „kevesebben” (2 fajta, 2 hely)

**7.1 `s4.p13.tobbi`** (HF105) — egy új sor: `.egy`
- régi (H:2184): „A többi 11 szó 3 helynél **kevesebben** áll, így ezek magyar megfelelőiről nem rajzolódik ki általános kép.”
- új:
  - több (H:2184): „A többi 11 szó egyenként kevesebb mint 3 helyen áll, így ezek magyar megfelelőiről nem rajzolódik ki általános kép.”
  - egy (szintetikus, `.egy`): „A maradék egy szó kevesebb mint 3 helyen áll, így magyar megfelelőiről nem rajzolódik ki általános kép.”
- A `s4.p14.modszer` „kevesebben” helye az 1.9-ben.

## 8. G11 — „bizonytalan” pont-hozzárendelés (2 fajta, 2 hely; saját kapu)

A javítás első fele szabály, nem mondat: ahol a BDB a helyet maga idézi az adott pont alatt, a „bizonytalan” jelölés elmarad (HF64, HF80; a közös ok a kódban még nem igazolt, a felmérés szerint feltételezett). A mondat:

**8.1 `s4.p2.pont.bizonytalan`** (HF80)
- régi (T:770): „3. az ősóceán, mélység a héber kozmogóniában *(lehetséges jelentés; **a hivatkozás bizonytalan: a vershez tartozó szótári jelentés bizonytalan**)*”
- új: „{pont} *(lehetséges jelentés: {okok})*” → T:770: „3. az ősóceán, mélység a héber kozmogóniában *(lehetséges jelentés: a vershez tartozó szótári jelentés bizonytalan)*”

**8.2 `e2.jm.ketes.tanu`** (HF64)
- régi (T:225): „*A **jelölt sor** jelentéspontja bizonytalan: a szótár **két független tagolása** más pontot ad.*”
- új: „*A lábjegyzettel ellátott sor jelentéspontja bizonytalan: a szótár szövege két helyen más-más jelentéspontot ad ehhez a vershez.*” — *a második tagmondat a szabály mérése után véglegesedik; ha a mérés mást mutat, ez az egy mondat külön, rövid mintával jön vissza.*

## 9. Egyedi gyökerek mondattal (7 sor)

**9.1 `s4.p9.tobb`** (HF54): „1 helyen **több**” → „{n} helyen több lehetséges jelentés”
- H:1267: „**διαφθείρω (diaftheiró)** · G1311 · 1 újszövetségi hely: 1 helyen több lehetséges jelentés · [szó-lap](/szo/G1311)”
- I:997: „**קָרָא (kárá)** · H7121 · 16 ószövetségi hely: 14 helyen egy jelentés, 2 helyen több lehetséges jelentés · …”

**9.2 `e2.ubs.nem_egyertelmu`** (HF65): „teljesen elpusztítani [ⓘ](/szo/G1311) *(lehetséges, nem egyértelmű)*” (H:261) → „teljesen elpusztítani [ⓘ](/szo/G1311) *(a szótár szerint lehetséges, de nem egyértelmű jelentés)*”

**9.3 `s9.usz.mit.reszben*`** (HF88; és az F278 bemenete: a HF48-sor hiányzó változatai) — két mondatra bontva, hogy kiderüljön, mi áll a 12 versben
- régi (I:1425, a K17/K19-ben jóváhagyott alak): „A Vulgata az újszövetségi helyeken 4/4 versben az *invoc-* szócsaládot használja; a formula azon 15 ószövetségi versében, ahol a görög fordításban ugyanez a görög szócsalád áll, a 13 ellenőrzött latin versből **12-ben** (2 vershez itt nincs ellenőrzött latin adat): a latin szóválasztás a két szövetség között csak részben egyezik.”
- új (I:1425): „A Vulgata az újszövetségi helyeken 4/4 versben az *invoc-* szócsaládot használja. A formula azon 15 ószövetségi versében, ahol a görög fordításban ugyanez a görög szócsalád áll, ugyanez a latin szócsalád a 13 ellenőrzött latin versből 12-ben szerepel (2 vershez itt nincs ellenőrzött latin adat). A latin szóválasztás így a két szövetség között csak részben egyezik.”
- a testvérsorok ugyanebben a szerkezetben: `.szopar` (hiány nélkül: „… ugyanez a latin szócsalád 12 versben szerepel.”), `s9.usz.mit.reszben` (könyvvel: „… a Genezis könyvének azon 6 versében, ahol …, ugyanez a latin szócsalád 4 versben szerepel.”), és az F278 jelezte két hiányzó változat, `s9.usz.mit.reszben.hiany` és `s9.usz.mit.egyezo.hiany` (új sorok; szintetikus: „… ugyanez a latin szócsalád a 6 ellenőrzött latin versből 5-ben szerepel (1 vershez itt nincs ellenőrzött latin adat).” · „A Vulgata az újszövetségi helyeken és a Genezis könyvének 5 ellenőrzött latin versében ugyanazt a latin szócsaládot használja (*maledic-*); 1 vershez itt nincs ellenőrzött latin adat.”) — a három lapon egyik sem jelenik meg.

**9.4 `irod.hogyan.kiadatlan`** (HF119; a 12. szakasz és a Kolofon ellentmondása)
- régi (T:1209): „**Hogyan hivatkozz:** a szócikk még nincs kiadva; a kiadás előtti változat idézési formája a [Kolofon](#kolofon) „Hogyan idézd” bekezdésében áll, …” — a Kolofon: „kiadás előtti változat, még nem idézhető”.
- új: „**Hogyan hivatkozz:** a szócikk még nincs kiadva, ezért még nem idézhető; a kiadás előtti változat azonosítója a [Kolofon](#kolofon) „Hogyan idézd” bekezdésében áll, a végleges idézési forma a kiadással kerül oda.” (a Kolofon sora változatlan)

**9.5 `s4.p9.kov.mind`** (új sor; az F278 bemenete: a TEREMT G0012, 8/8 egyértelmű)
- régi (T:734): „A szavak jelentése a motívum helyein **szinte mindenütt** egyértelmű.” (a 8 helyből 8 egyértelmű)
- új (T:734): „A szavak jelentése a motívum minden helyén egyértelmű.” (a többi fok sora változatlan)

**9.6 `d13.bent.miert.egyverses.egy`** (új sor; az F278 bemenete, az ismert-listán „enyhe kör bemenete”)
- régi (szintetikus, egy helyes motívum): „1 igehely, **mindegyik** egyetlen vers.”
- új: „1 igehely, egyetlen vers.” (a három lapon nem jelenik meg)

**9.7 `s9.lxx.nincs_szo.egy`** (HF86): a mondat nem változik; a „Mit mutat” cella a hiányzó vers mellett a szokásos-mérést is kiírja, a meglévő sorokkal: I:1411: „Septuaginta: a vizsgált verseken kívüli {n} versből {m} versben ({p}%) is ez a szó áll; {minősítés}; egy versben nincs megfelelő szó.” *(a kárá számai a megvalósításkor mérve; csak a kitöltés változik)*

## 10. Szövegváltozás nélküli javítások (minta nem kell; a jelentés sorolja)

| fajta | gyökér | a javítás |
|---|---|---|
| HF63 | `e2.jelentes.tematikus` | a „Jelentés (a szó)” cella a κατάθεμα jelentését adja; a „tematikus” besorolás a Funkció oszlopban már áll |
| HF76–HF79 (G6) | a 4.2 kártya jelentésfája | a szülőpont, a futam-összevonás és a félkövér kódban; saját kapu a kész lapon (a fa szintjei és a félkövér) |
| HF127 | `s4.p2.jel.mark` | a kóbor „>” jel |
| HF128 | `s4.p2.ubs` | az ismétlődő Louw–Nida-elem egyszer |
| HF82, HF95, HF116 | adat (BDB-gyök, szótő, kiejtés) | az adat javul, a mondat nem |
| HF56 | adat (Thayer B14) | a szócikk tagolása |
| G10 (HF132, HF133) | adat: a tanúk műcíme | a K18 (3) „kor”-adatlépésével együtt, a `adat/visszhang_tanuk.tsv`-ben |

## 11. A javítási sorrend (okcsoportonként egy javítás, a kapujával)

| sor | tétel | kapu | megjegyzés |
|---|---|---|---|
| 0 | a main CI zöldítése (első kódtétel) | a helyőrzős és a feloldott állapot lapja csak DT-számban tér el | a `naplok/F280_kerdes.md` F241-K23 (2) |
| 1 | G1 + G9 (1.1–1.10, 7.1) | F275 `SZAM_EGYEZTETES`, `SZAM_VALTOZAT`: az ismert-lista fogy | sablonszöveg; a lapgen-tesztsor helyett a sablontábla-tesztek (F276) |
| 2 | G3 (A) + G2 (2.1–2.7) | F275 `NEVELO_*` | a 4.x hivatkozás horgonnyal |
| 3 | G4 (3.1–3.2) | F275 `KOD_NYERS` | a szóírás a meglévő megjelenítőn át |
| 4 | G5 (4.1–4.7) | F275 `HIVATKOZAS`; a táblafej-állandóból olvasó név | megjelenítő |
| 5 | G7, G8 (5.1, 6.1–6.2) | a lap-diff és a régi kapuk | megjelenítő; a 6.2 mérése előbb |
| 6 | G6, G11 (8.1–8.2) | saját kapu a kész lapon (D8 1.) | kártya; a G11 szabálya előbb mérve |
| 7 | egyedi (9.1–9.7, 10.) | fajtánként az osztálykapu vagy a lap-diff | |
| — | G10, HF56 és az adatfajták | adatlépés, a K18 (3) mintájára | nem generátorkód |

A teljes `push_elott.py` PR-onként egyszer, a végső fejen (D9 (3), F276); a gyors próba és a visszaesés-kapu minden lépés után.

## Nem mért

- A 6.2 (forráshely nélküli Károli-utalás) oka és a 8. (G11) közös szabálya a kódban nem igazolt.
- A 4.7 forráslistája a mai táblák „Forrás” oszlopából olvasott, nem a modellből.
- Az 5.1 összevonása adatkészletenként a licenctábla soraiból jön; a STEPBible-sorok csoportja a mai lapról olvasott.
- A 9.3 és 9.6 új változatai a három lapon nem jelennek meg: szintetikus példák.
