# F283 — mintaív: a kizárt helyek indoklásának olvasói alakjai (B76)

*FELADATOK #283 · 2026-12-09 · modell: claude-opus-5-5 · a szerkesztő elé az integrátoron át (brief 3. lépés ⛔). Sor addig nem íródik.*

## A mért kiinduló állapot

A három próbalap mai generálásán (a main `385f160a`, `lapgen_gyors_proba.py`, a nyomfájl `proza:indoklas_kh` és `proza:olvasoi_indoklas` helyein mérve):

| lap | HF49 (Strong-szám a szó helyén) | HF89 („ezekben a versekben” egy versre) | HF52 (önismétlő „lexémalista”-fordulat) |
|---|---|---|---|
| HAMART-001 | 59 sor | 31 sor | 1 sor |
| TEREMT-001 | 0 | 0 | 0 |
| ISTENTISZT-001 | 0 | 0 | 0 |

`scope=TEREMT-001,HAMART-001,ISTENTISZT-001 TUDOMANYOS | forras=~/.pardes/f283_alap/lexikon (lapgen_gyors_proba.py, main 385f160a), a nyomfájl hely-sorai, csoportsor = „kizárt N versből” jegyzet | ts=2026-12-09`

A számok a 12-06-i felméréssel egyeznek (HF49 58→59, HF89 31). A HF52 a 12-06-i 5 helyről 1-re csökkent: négy helyét a DT1111 B76-sorai már kiváltották. A HF89 az adatból is kijön: a 31 egyversű sor az, amelynek az indoklása nem „Összesítő sor N versre” (N>1) összesítő, a szövege pedig „ezekben a versekben”-t vagy „bennük”-et mond. A másik két lapon ilyen sor nincs.

A hibák mögött **61 különböző indoklás-szöveg** áll (a B76 egy szöveghez egy sort ír), négy vázban:

| váz | szöveg | ebből egyversű sor (HF89) | hiba |
|---|---|---|---|
| M1 · „a Károli „X”-csoport szava (X) ezekben a versekben a Hnnnn szót fordítja; …” | 54 | 30 | HF49 (+HF89) |
| M2 · „… bölcsességirodalmi toposza. A Zsolt 127:2 … H6089 … H6093 …” | 5 | 0 | HF49 |
| M3 · „a Károli „tövis”-csoport szava áll bennük, de a gépi glossza-illesztés …” (Bír 2:3) | 1 | 1 | HF89 |
| M4 · „… a negatív kritérium lexémalistáján álló lexéma … nem a negatív kritérium lexémája” | 1 | 0 | HF52 |

A `jeloltek.tsv` nem változik (DT28, D13 (b)). Az új alak a B76 táblába kerül, a meglévő DT1055/DT1111 sorok mintájára.

## M1 — a Károli szócsoport és a Strong-szám (54 szöveg)

**A javaslat.** (1) A Strong-szám helyére a szótári alak kerül, kiejtéssel és rövid magyar jelentéssel: „a(z) מִשְׁחַת (mischat, „romlottság”) szót”. A minta a jóváhagyott HAMART-sor (DT1055, 2Móz 10:7): „az אָבַד (ábad, „elveszni”) szót fordítja”. (2) Egyversű sorban a szöveg egyes számban áll („ebben a versben”, „a vers nem tartozik”), csoportsorban marad a többes szám. Hogy egy vers vagy csoport, azt az adat dönti el (az „Összesítő sor N versre” előtag). (3) A „„romlás”-csoport szava (romlás)” fordulatban a zárójel mind az 54 szövegben a csoport nevét ismétli, nem a versben álló szót. A javaslat a TEREMT-lap jóváhagyott alakja (DT1055): „a Károli „romlás” szócsaládjába tartozó szó”.

**1. példa: egy vers (3Móz 22:25)**
- *ma:* a Károli „romlás”-csoport szava (romlás) ezekben a versekben a H4893 szót fordítja; (l) (m)
  *(l) A motívum saját szava a versekben nem áll. (m) A kritérium szava nélkül a versek nem tartoznak a motívumba.*
- *új:* a Károli „romlás” szócsaládjába tartozó szó ebben a versben a מִשְׁחַת (mischat, „romlottság”) szót fordítja; a motívum saját szava nem áll a versben. A kritérium szava nélkül a vers nem tartozik a motívumba.
- *talált hiba (a javítókörben, az 1. ellenőrzés 2. tétele):* a példa szótári alakja rossz homonima. A 3Móz 22:25-ben a מָשְׁחָת (máschát, H4893b) áll, a מִשְׁחַת a H4893a (Ézs 52:14). A tábla sora a helyes alakot viseli; a minta elve nem változott.

**2. példa: csoport (4Móz 5:21, a közös ok alapján kizárt 8 vers)**
- *ma:* a Károli „átok”-csoport szava (átok) ezekben a versekben a H0423 szót fordítja; (l) (m)
- *új:* a Károli „átok” szócsaládjába tartozó szó ezekben a versekben az אָלָה (álá, „eskü, átok”) szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.

**3. példa: egy vers, görög, a „másik csoport” záró mondattal (Mt 11:12)**
- *ma:* a Károli „erőszak”-csoport szava (erőszak) ezekben a versekben a G0971 szót fordítja; (l) (m) (n)
  *(n) Ugyanez a vers a teljes keresés egy másik csoportjában is szerepel.*
- *új:* a Károli „erőszak” szócsaládjába tartozó szó ebben a versben a βιάζω (biadzó, „erőszakkal tör”) szót fordítja; a motívum saját szava nem áll a versben. A kritérium szava nélkül a vers nem tartozik a motívumba. Ez a vers egy másik Károli-szó keresésében is előkerül.
- *talált hiba (a javítókörben, DT-F283f):* a záró mondat hamis. A másik csoport mind az öt szövegnél ugyanaz a Károli-szó, csak más héber/görög szóval (itt erőszak\|G0973, βιαστής). Régi: „Ez a vers egy másik Károli-szó keresésében is előkerül.” → új: „A versben az „erőszak” szócsaládnak egy másik görög szava is áll.” (héber szónál „héber szava”; a kétversű Mik 7:4-csoportsoron „A Mik 7:4-ben a „tövis” szócsaládnak egy másik héber szava is áll.”). A másik szó mind az öt versben áll (TAHOT/TAGNT).

*A záró mondat öt szövegben áll. A „teljes keresés egy másik csoportja” belső fogalom; az új alak ugyanazt mondja olvasói szóval.*

**A rövid jelentés forrása.** Héber szónál a `glosszak_heber_hu.tsv` fő glosszája, görögnél a TBESG angol glosszájából írt magyar szó. Ahol a szónak több jelentése van, a vers szerinti jelentés áll, és ezt kézzel ellenőrzöm. Ilyen hely mai becslésem szerint 5–6 van, például: H5518 סִיר („fazék”, a Hós 2:6-ban „tövis”), H2254 חָבַל („zálogba venni”, a Péld 13:13-ban „megromlik”), H8047 שַׁמָּה, H2723 חׇרְבָּה.

## M2 — a bölcsességirodalmi toposz (5 szöveg: a Jób, Préd és Zsolt 12 sora és a Préd négy javított igehelye)

- *ma (Préd 2:12):* Az emberi fáradság/hiábavalóság bölcsességirodalmi toposza. A Zsolt 127:2 kivételesen tartalmazza a rokon [עֶצֶב]<sup>H6089</sup> (ecev) szót, de nem a H6093 iccávón-t — a három iccávón-hely a Genezisre korlátozódik (Az igehely javítva: …)
- *új:* Az emberi fáradság/hiábavalóság bölcsességirodalmi toposza. A Zsolt 127:2 kivételesen tartalmazza a rokon עֶצֶב (ecev, „fáradság”) szót, de nem az עִצָּבוֹן (iccávón) szót — a három iccávón-hely a Genezisre korlátozódik (Az igehely javítva: …)

*Csak a két Strong-szám cserélődik; az igehely-javítás mondata marad. Ezzel a H6089 szótári linkje is elmarad, mert a generátor a linket a Strong-számból teszi ki.*

## M3 — egy vers, „bennük” (Bír 2:3; 1 szöveg)

- *ma:* a Károli „tövis”-csoport szava áll bennük, de a gépi glossza-illesztés nem talált a Károli-szó jelentéskörébe eső héber/görög szót. (k)
  *(k) A versekben a kritérium egyik szava sem áll, ezért nem tartoznak a motívumba.*
- *új:* a Károli „tövis” szócsaládjába tartozó szó áll a versben, de nem a motívum héber szavát fordítja: a versben a kritérium egyik szava sem áll, ezért nem tartozik a motívumba.

*Ugyanez a váz még három csoportsorban áll (romlás 86, erőszak 11, átok 15 vers). Ott a többes szám helyes, ezért nem HF89-hely, de a „gépi glossza-illesztés” ott is belső szó. A brief csak a HF49, HF89 és HF52 hibát kéri: ezt a hármat a 2. kérdés dönti el.*

## M4 — a HF52-fordulat (1 szöveg, 1Móz 8:11, a közös ok alapján kizárt 71 vers)

- *ma:* a קָלַל (qalal, megátkoz, könnyűvé tesz) szava áll bennük, de a negatív kritérium lexémalistáján álló lexéma egyik versben sincs; nem a negatív kritérium lexémája.
- *új:* a קָלַל (qalal, megátkoz, könnyűvé tesz) szava áll bennük, de a lánc egyik szava sem: ez az átok-szó nem tartozik a lánc szavai közé.

*A minta a jóváhagyott אָלָה-sor (DT1111): „az אָלָה (álá, eskü, átok) szava áll bennük, de a lánc egyik szava sem.” A lánc szavai a motívum negatív kritériumában (`adat/motivumok.tsv`) vannak felsorolva; a קָלַל nincs köztük.*

## A kapu bővítése (technikai, `eszkozok/lapgen/bemenet/olvasoi_indok.py`)

1. **Strong-szám.** Sem a B76 olvasói alakjában, sem az olvasói alak nélkül a lapra kerülő indoklásban nem állhat `[HG]\d{3,4}` minta. Ha áll, a generálás megáll, és megnevezi a helyet (azonosító, igehely, hash), mint a mai szókincs-kapu.
2. **Többes szám egy versre.** Ha a hash minden döntésnapló-sora egyversű (nincs „Összesítő sor N versre” előtagja N>1-gyel), a lapra kerülő szövegben nem állhat „ezekben a versekben”, „e versekben” vagy „bennük”.
3. **Mit fog ma a kapu?** A mai adaton a három próbalapon csak a fenti 59 + 31 HAMART-szöveget. Más motívumban Strong-számos indoklás 36 szövegben van (TEREMT-002 28, HODIT-001 5, KIRALY-001 2, TEREMT-001 1, ez utóbbi nem kerül a lapra). Ezek lapja ma nem az új generátorból készül; ha átáll, a kapu megállítja (a brief `merce_vakfolt` mezője).
4. **Teszt** (`eszkozok/teszt_f283_indoklas.py`): ismerten rossz (Strong-szám, egyversű sor többes számmal) és ismerten helyes (csoportsor többes számmal, olvasói alak) példán.

## A szerkesztő kérdései

1. **A minták.** Mehetnek-e az M1–M4 új alakjai így: a szótári alak kiejtéssel és jelentéssel, egy vers / csoport szerinti szám, „szócsaládjába tartozó szó”, a záró mondat olvasói alakja? *Javaslat: igen.*
2. **A gépi glossza-illesztés három csoportsora.** Kapjon-e olvasói alakot az M3 váza a három csoportsorban is? Ez 3 sor a brief hatókörén túl. *Javaslat: igen; ugyanaz a váz, a lapon ugyanaz a belső szó.*
3. **„Egy kézben”.** A 61 (vagy 64) sor egy modellel, egy sessionben, kézi ellenőrzéssel készül, a vázminták szerint. Ez az adat olvasói alakja, nem értelmező próza; a K1 „egy kézben” szabályának így megfelel-e? *Javaslat: igen, és a független ellenőr mind a 61 sort a forrásszöveggel veti össze.*
4. **Egy talált eltérés.** A jóváhagyott 2Móz 10:7-sor (DT1055) kiejtése „ábad”, a gépi kiejtés (`heber_kiejtes.py`) szerint „ávad” (a ב dages nélkül v). *Javaslat: az új sorok a gépi kiejtést követik; a régi sor javítása külön, a szerkesztő szavára.*
