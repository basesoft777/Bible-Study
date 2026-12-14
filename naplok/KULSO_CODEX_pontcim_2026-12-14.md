KÜLSŐ VÉLEMÉNY (Codex, csak olvasó) | modell=gpt-6.3-astra | effort=high | fajlok=eszkozok/lapgen/bemenet/kartya_lap.py, eszkozok/szotari_glossza.py, eszkozok/lapgen/bemenet/kartya.py | ts=2026-12-14T08:14:29+01:00
KIFELÉ-OLVASÁS: \\bnfc\\(

## Összegzés

**A 0 romlás feltételét más forrásszövegekre nem látom biztosítottnak.** Találtam valódi jelentést törlő szűrőt, jelentésszűkítő megszorítást levágó szabályt, valamint utalást és versfordítást átengedő ágat (`szotari_glossza.py:419–423,669–672`, `kartya.py:162,227–237`, `kartya_lap.py:433–456`).

A példákat a munkamappában található függvények memóriába olvasásával ellenőriztem, fájlírás nélkül. A korábbi generátor és a mérési állomány nincs a három vizsgálható fájl között, ezért a történeti összehasonlítást a megmaradt szabályokra és a régi viselkedést dokumentáló megjegyzésekre alapozom (`kartya_lap.py:360–374,426–435`, `szotari_glossza.py:577–580`).

A példákban nincs kézi címke vagy név szerinti kivétel. A `None` üres glosszát jelent. A fájlneveket az alábbiakban röviden adom meg.

## 1. Romlást okozó szabályok és ágak

### 1.1. A valódi főnév múlt idejű igének minősül

**Súlyosság: romlás** — `szotari_glossza.py:419–423,446,487–490`, `kartya_lap.py:462–466`.

- Bemenet: `1. holdtölte Zsolt 81:4`
- Olvasói alapglossza: `holdtölte`
- Összecsukott kimenet: **`None`**
- Kibontott cím: `holdtölte`

A `\w{4,}lte` illeszkedik a `holdtölte` főnévre. A `napkelte` hasonló esetére már van kivétel, de a szabály általános problémája megmaradt (`szotari_glossza.py:420,446,489`).

**Javaslat:** Az önálló, egyetlen szóból álló jelöltnél a múlt idejű végződés mellett további mondattani bizonyítékot is követelnék meg.

### 1.2. A „talán” után álló egyetlen jelentésszó elvész

**Súlyosság: romlás** — `szotari_glossza.py:450–471,483–484`, `kartya_lap.py:462–466,475–480`.

- Bemenet: `1. talán cédrus 1Kir 5:6`
- Olvasói alapglossza: `talán cédrus`
- Összecsukott kimenet: **`None`**
- Kibontott cím: `talán cédrus`

A dokumentáció szerint a bizonytalansági előtag után 1–3 magyar szó elfogadható, de a `talán` esetében a kód legalább három szót követel összesen; az utólagos mentőág csak a `többnyire` előtagot kezeli (`szotari_glossza.py:451–453,462–463`, `kartya_lap.py:472–480`).

**Javaslat:** A `talán` + egyetlen, egyébként elfogadható jelentésszó esetét is engedném, a bizonytalansági jelzéssel együtt.

### 1.3. A névutó önmagában versfordítási bizonyíték

**Súlyosság: romlás** — `szotari_glossza.py:524,557–574`, `kartya_lap.py:462–466`.

- Bemenet: `1. előbb, előtte;`
- Alapglossza: `előbb, előtte`
- Rossz kimenet: **`None`**

Az `_vf_alany_ige` utolsó feltétele minden legalább kétszavas, `előtte` végű glosszát elutasít, tényleges ige jelenlététől függetlenül (`szotari_glossza.py:574`).

**Javaslat:** A névutós szabályhoz követelnék igei előzményt, és külön kezelném a vesszős szinonimafelsorolást.

### 1.4. Az „l.” utalás szakaszbetűnek minősül

**Súlyosság: romlás** — `kartya.py:131,162,218–237`, `kartya_lap.py:436–456`.

- Bemenet: `perfectum שָׁאַל — l. fent; — kérni`
- Gondolatjeles jelölt: **`fent`**
- Alaklista szerinti jelölt: `kérni`
- Végső kimenet: **`fent`**

A `[a-z]\.` minta elfogyasztja az `l.` rövidítést, ezért a tiltólista már csak a `fent` szót látja. Az első elfogadott jelölt lezárja a keresést (`kartya.py:162,227–237`, `kartya_lap.py:443–456`).

**Javaslat:** Az ismert utaló rövidítéseket a szakaszbetűk átugrása előtt kellene felismerni és az egész utaló jelöltet kihagyni.

### 1.5. Egy későbbi versfordítás megelőzi az explicit meghatározást

**Súlyosság: romlás** — `kartya.py:162,219–225`, `kartya_lap.py:436–456,566–590`.

- Bemenet: `perfectum: sírni, zokogni; — 1. a nép sírt 4Móz 14:1`
- Morfológiai jelölt: `sírni, zokogni`
- Alaklista szerinti jelölt: `sírni, zokogni`
- Összecsukott kimenet: **`a nép sírt`**
- Kibontott cím: `sírni, zokogni`

A számjel átugrása elérhetővé teszi a példamondatot, a `sírt` pedig átmegy az igealakszűrőn. A gondolatjeles ág elsőbbsége miatt mindkét jobb jelölt elvész (`kartya.py:162,223–225`, `szotari_glossza.py:419–423,557–574`, `kartya_lap.py:436–456`).

**Javaslat:** A szakasz elején álló explicit morfológiai meghatározás kapjon elsőbbséget a későbbi számozott gondolatjeles jelölttel szemben.

### 1.6. A `_gj_jelolt` teljes megszorítást vág le

**Súlyosság: romlás** — `kartya.py:165–166,196–202`, `kartya_lap.py:436–456`.

- Bemenet: `perfectum שָׁמַר — őriz, főleg nyájat;`
- Rossz kimenet: **`őriz`**
- Megőrzendő: `őriz, főleg nyájat`

A `főleg` első szóként elegendő a vesszős tag teljes eldobásához, akkor is, ha a megszorítás nyelvileg teljes. Az alaklista ága egyébként visszaadná a hosszabb alakot (`kartya.py:165,200–202`, `szotari_glossza.py:856–873`).

**Javaslat:** A megszorító határozószó után vizsgálni kellene, hogy van-e önálló, teljes tartalmi folytatás.

### 1.7. Kétszeres levágás a pluszjel előtt

**Súlyosság: romlás** — `kartya.py:165–166,196–204`.

- Bemenet: `perfectum שָׂמַח — örül, ujjong, utána + בְּ`
- Rossz kimenet: **`örül`**
- Megőrzendő: `örül, ujjong`

A ciklus először eltávolítja az `utána` tagot, majd a `+` miatti feltétel az immár utolsó `ujjong` szót is levágja (`kartya.py:200–204`).

**Javaslat:** A pluszjel előtti levágás csak akkor fusson, ha az eredeti utolsó tagot a megelőző ciklus még nem távolította el.

### 1.8. A `zaro_tisztito` valódi igei vonzatot töröl

**Súlyosság: romlás** — `szotari_glossza.py:668–672`, `kartya_lap.py:443–456`.

- Bemenet: `perfectum שָׁמַר — gondoskodni az árvákról;`
- Tisztítás előtt: `gondoskodni az árvákról`
- Rossz kimenet: **`gondoskodni`**

A `-ni` végű ige és a `-ról/-ről` végű szó együtt elegendő a levágáshoz. A kivételként felsorolt igekötők nem fedik az igekötő nélküli, valódi vonzatos igéket (`szotari_glossza.py:669–672`).

**Javaslat:** Vessző nélküli szerkezetben csak további használatleíró jel esetén vágnám le a `-ról/-ről` tagot.

### 1.9. A nagybetűs megszorítás automatikusan kiesik

**Súlyosság: romlás** — `szotari_glossza.py:618,644–666`.

- Bemenet: `perfectum עָבַד — szolgál, Istennek szolgál;`
- Tisztítás előtt: `szolgál, Istennek szolgál`
- Rossz kimenet: **`szolgál`**

A `_ZT_NAGYBETUS_RESZ` minden nagybetűvel kezdődő, legalább kétszavas vesszős tagot eldob, így a vallási használatot meghatározó megszorítást is (`szotari_glossza.py:618,664–665`).

**Javaslat:** A nagybetűs kezdés mellé konkrét hivatkozási vagy példamondati jelet is követelnék.

### 1.10. A példafarok-szűrő igét eszközhatározónak néz

**Súlyosság: romlás** — `kartya_lap.py:495–498,505–518`.

- Bemenet: `perfectum גָּדַל — gyarapít, növel 1Móz 12:2`
- Nyers glossza: `gyarapít, növel`
- Rossz kimenet: **`gyarapít`**

A `növel` szó végére illeszkedik a `vel` minta, miközben az `_IGEI_VEG` nem ismeri fel ezt az igealakot (`kartya_lap.py:496,498,516–518`).

**Javaslat:** A puszta `val|vel` szóvég alapján ne essen ki önálló szinonima, ha nincs további bizonyíték a példatag szerepére.

### 1.11. Az igehely utáni kétszavas versfordítás átmegy

**Súlyosság: romlás** — `szotari_glossza.py:127–131,138–156,577–585`, `kartya_lap.py:462,531–536`.

- Bemenet: `1. עִקֵּשׁ Zsolt 18:27 csavarosan bánsz;`
- Rossz kimenet mindkét nézetben: **`csavarosan bánsz`**

Különösen erős ellenpélda, mert a szabály saját megjegyzése éppen a `csavarosan bánsz` szerkezetet nevezi versfordításnak, a predikátum viszont legalább három szót követel. Az ilyen igehely utáni glosszát a régi lap üresként kezelte a dokumentáció szerint (`szotari_glossza.py:577–585`, `kartya_lap.py:531–533`).

**Javaslat:** Az igehely utáni második személyű ige szűrését kétszavas jelöltekre is alkalmaznám, és a kibontott címben is ellenőrizném.

### 1.12. Az alaklista után nyelvtani megjegyzés kerül a lapra

**Súlyosság: kockázat** — `szotari_glossza.py:756–757,813–820,853–873,943–979`.

- Bemenet: `perfectum הָלַךְ 1Móz 12:4 elöljáró nélkül;`
- Rossz kimenet: **`elöljáró nélkül`**

Az `_ALAKLISTA_NYELVTAN` tartalmazza az `elöljáróval` alakot, de az `elöljáró nélkül` szerkezetet egyik alkalmazott szűrő sem utasítja el (`szotari_glossza.py:756–757,968–979`).

**Javaslat:** A nyelvtani kategóriát megnevező főnév és a `nélkül` szerkezetét külön mintával szűrném.

### 1.13. Az egyenlőségjel etimológiai kitérőből emel ki jelentést

**Súlyosság: kockázat** — `szotari_glossza.py:986–989,999–1023`, `kartya_lap.py:440–456`.

- Bemenet: `perfectum כָּתַב (vö. arám רְשַׁם = bevésni; más tő);`
- Rossz kimenet: **`bevésni`**

Az egyenlőségjeles ág nem vizsgálja a zárójelmélységet, így az összehasonlított arám szó jelentését a héber szakaszhoz rendelheti. A gondolatjeles ágban ugyanerre már létezik védelem (`szotari_glossza.py:1000–1008`, `kartya.py:142–155,227–232`).

**Javaslat:** Az egyenlőségjeles keresés is hagyja ki a zárójelben és szögletes zárójelben álló találatokat.

### 1.14. A korábbi ág megkerüli az egyenlőségjeles szűrőt

**Súlyosság: romlás** — `szotari_glossza.py:56–61,114–132,756–757,1017–1022`, `kartya_lap.py:432–433`.

- Bemenet: `1. אֵת = névelővel;`
- Az `egyenlosegjel_utani_glossza` eredménye: `None`
- Tényleges kimenet mindkét nézetben: **`névelővel`**

A héber előtag eltávolítása után az alapág az egyenlőségjelet is törli, így a nyelvtani megjegyzés már kész glosszaként jelenik meg, és a célzott egyenlőségjeles ág el sem indul (`szotari_glossza.py:59–61,376–395`, `kartya_lap.py:432–433`).

**Javaslat:** Az előtaglevágással elért egyenlőségjeles jelöltekre ugyanazokat a tartalmi feltételeket alkalmaznám, mint az explicit egyenlőségjeles ágra.

## 2. A név szerinti kivételek hatóköre

| Eset | Megállapítás | Hivatkozás |
|---|---|---|
| Nem üres kézi címke, összecsukott szakasz | Védett, a kivételhez `not cimke` kell. | `kartya_lap.py:430–432,732–733` |
| Nem üres kézi címke, kibontott szakasz | Védett, a hívó csak címke hiányában hívja a segédfüggvényt. | `kartya_lap.py:745–752` |
| Thayer | Mindkét kivételt kizárja a `not thayer` feltétel. | `kartya_lap.py:417–420,430–433,872–879` |
| Másik Strong ugyanazzal a szócikkel és útvonallal | **Nincs védelem.** | `kartya_lap.py:369–371,413–431,710–712` |
| Megváltozott forrásszöveg azonos kulccsal | **Nincs tartalmi egyezésvizsgálat a kivétel kiválasztásakor.** | `kartya_lap.py:417–418,430–431,599–605` |

### 2.1. Strong-specifikus indok, Strong nélküli kulcs

**Súlyosság: kockázat** — `kartya_lap.py:369–371,425–431,789–793`.

A legvilágosabb példa a `('BDB7254', 'Qal/-/-')` kivétel. Az indoklás szerint a H3334 a B. jelentéshez tartozik, miközben az összevont szakasz az A. jelentést is tartalmazza (`kartya_lap.py:369–371`).

Kitalált bemenet egy másik, az A. jelentéshez tartozó Strong esetére:

- Forrás: `köt vagy felköt; szűkös, szorongatott, szorult helyzetben van`
- Kivétel nélkül: `köt vagy felköt`
- Azonos kulccsal: **`szűkös, szorongatott, szorult helyzetben van`**

A részletellenőrzés ezt elfogadja, mert a tévesen kiválasztott második jelentés szó szerint szerepel a forrásban (`kartya_lap.py:337–352,593–607`).

A tényleges Strong-ütközés megléte a rendelkezésre álló fájlokból nem igazolható; a szócikkfát a külső `g.kartya_fa(st)` szolgáltatja (`kartya_lap.py:789–791`).

**Javaslat:** Legalább a Strong-specifikus indoklású kivételek kulcsát egészíteném ki a Strong-kóddal.

### 2.2. Forrásváltozás után elavuló kivétel

**Súlyosság: kockázat** — `kartya_lap.py:365–371,407–418,430–431,599–605`.

- Kulcs: `('BDB7254', 'Qal/-/-')`
- Új forrás: `köt vagy felköt;`
- Kivétel eredménye: `szűkös, szorongatott, szorult helyzetben van`
- Következmény: **`JeloltHiba`**, mert a rögzített szöveg nincs a forrásban (`kartya_lap.py:602–605`).

Az üres kivétel esetében még ilyen hibajelzés sincs. Például a `('BDB1713', "Niph'al/-/-")` kulcsú, javított `élni;` forrás kibontott címe továbbra is `None` (`kartya_lap.py:407–418,750–752`).

**Javaslat:** A kivételhez rögzíteném az eredeti forrás azonosítóját vagy ellenőrzőösszegét, és forrásváltozáskor újrabírálást kérnék.

**A kézi címke és a Thayer tekintetében nincs további leletem** (`kartya_lap.py:417–432,745–752`).

## 3. A `_kibontott_cim` bevezetése

**Magára a függvénykiemelésre nincs romláslelet.**

A jelenlegi vezérlés következetes:

1. A kézi címke elsőbbséget élvez (`kartya_lap.py:745–750`).
2. Címke nélkül a megfelelő BDB- vagy Thayer-függvény fut (`kartya_lap.py:419,751`).
3. Sikertelenség esetén kizárólag a BDB kap morfológiai tartalékot (`kartya_lap.py:420–422`).
4. A forrásrészlet ellenőrzése a hívóban marad (`kartya_lap.py:752–754`).

A kivételen kívüli történeti azonosságot a korábbi `_szakasz_lista` törzse nélkül nem lehet teljes bizonyossággal igazolni. A jelenlegi megvalósítás megfelel a hívóban dokumentált szándéknak (`kartya_lap.py:413–422,746–752`).

**Külön kockázat**, hogy a kibontott cím nem alkalmazza az összecsukott ág versfordítás- és csonkaságszűrőjét, ezért az 1.11. példa hibás címe is megmarad (`kartya_lap.py:419–422,462–468`).

**Javaslat:** A függvénykiemelést megtartanám, és külön regressziós próbával rögzíteném a két nézet szándékosan eltérő szabályait.

## 4. Magyar ékezetes és héber karakterek

### 4.1. A hébernek szánt tartomány írásjeleket is tartalmaz

**Súlyosság: kockázat** — `szotari_glossza.py:36,43,106,715,809–815,917`, `kartya.py:153,163,219`.

A `[\u0590-\ufb4f]` egyetlen folytonos intervallum. Beleesik például a `—` (U+2014), a `„` (U+201E), a `”` (U+201D) és az `…` (U+2026) is. A kötőjel problémáját az alaklista kódja külön megjegyzésben is elismeri (`szotari_glossza.py:809–810`).

- Bemenet: `perfectum בָּכָה 4Móz 14:1 „sírt az egész nép”`
- Rossz kimenet: **`az egész`**

A `_HEBER_TOK.search` a `„sírt` és a `nép”` tokent is hébernek érzékeli, így az idézett mondat közepe marad meg (`szotari_glossza.py:715,813–815,917–930`).

**Javaslat:** Egységesen a már meglévő `[\u0590-\u05ff\ufb1d-\ufb4f]` mintát használnám, az írásjeleket külön kezelve (`kartya_lap.py:561`).

### 4.2. A héber prezentációs alak bekerül a magyar glosszába

**Súlyosság: kockázat** — `szotari_glossza.py:737–750,789–792`.

- Bemenet: `(1) szenvedő értelemben: összetörik שׁבר 1:2`
- Rossz kimenet: **`összetörik שׁ`**
- Normál `שבר` írásmóddal: `összetörik`

A `_LEIRO_KETTOSPONT` végfeltétele csak az U+0590–U+05FF blokkot ismeri, ezért az U+FB2A `שׁ` karaktert még a magyar glosszához veszi (`szotari_glossza.py:738–739`).

**Javaslat:** A végfeltételben is ugyanazt a két héber Unicode-blokkot használnám, mint a morfológiai ágban (`kartya_lap.py:561`).

### 4.3. A kis- és nagybetűk figyelmen kívül hagyása magyar igét nyel el

**Súlyosság: kockázat** — `kartya_lap.py:566–570,584–590`.

- Bemenet: `perfectum: házat épít 1:2`
- Rossz kimenet mindkét nézetben: **`házat`**
- Alaklista szerinti helyes jelölt: `házat épít`

A teljes regexre érvényes `re.IGNORECASE` miatt a nagybetűvel kezdődő könyvrövidítés mintája a kisbetűs `épít` szóra is illeszkedik. A lusta glosszafogás ezért az ige előtt áll meg (`kartya_lap.py:568–570`).

**Javaslat:** A kis- és nagybetűk figyelmen kívül hagyását kizárólag a morfológiai címkére korlátoznám.

### 4.4. A bontott magyar ékezet miatt elvész a rövid glossza

**Súlyosság: apró** — `szotari_glossza.py:87–97`, `kartya.py:630–631`, `kartya_lap.py:432`.

- NFC bemenet: `1. út;` → `út`
- Bontott bemenet: `1. út;` (`u` + U+0301 + `t`) → **`None`**

A legalább két egymást követő magyar betűt kereső minta nem fogadja el a közbeeső kombináló ékezetet. A vizsgált glosszaágban nincs helyi NFC-normalizálás (`szotari_glossza.py:97`, `kartya_lap.py:425–433`).

**Javaslat:** A normalizálást a közös bemeneti határon biztosítanám, a szó szerinti forrásrészlet ellenőrzésével összhangban (`kartya_lap.py:333–352,593–607`).

---

## Javítási sorrend

Elsőként ezt az öt esetet venném fel kötelező regressziós próbának:

| Prioritás | Ellenpélda | Elvárt glossza | Hivatkozás |
|---|---|---|---|
| 1 | `— l. fent; — kérni` | `kérni` | `kartya.py:162,227–237` |
| 2 | `holdtölte Zsolt 81:4` | `holdtölte` | `szotari_glossza.py:419–423,489` |
| 3 | `örül, ujjong, utána + בְּ` | `örül, ujjong` | `kartya.py:196–204` |
| 4 | `gondoskodni az árvákról` | teljes alak | `szotari_glossza.py:669–672` |
| 5 | `Zsolt 18:27 csavarosan bánsz` héber előtag után | üres | `szotari_glossza.py:577–585` |

**Bírálói döntés:** a mért mintára vonatkozó eredményt ezek a kitalált ellenpéldák nem cáfolják. Az általános 0 romlás követelményéhez viszont további szerkezeti javításokat javaslok, különösen a gondolatjeles ág elsőbbségénél, a jelentésszűkítő tagok levágásánál és az egységes héber karakterosztálynál (`kartya_lap.py:433–456`, `kartya.py:196–204`, `szotari_glossza.py:664–672,715–739`).