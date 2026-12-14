# F241-D20 — előmunka (a #1251 utáni sorhoz; az orkesztrátor döntése, 2026-12-14): `gondolatjel_nem_jelentes` vak tételei és a 13 vonzat-egység

Csak olvasó okkeresés; a munkafába (`D:/Claude/Bible-Study/pontcim-javit`, fej: `bfaf5c9a7`) nem írtam. Modell: Sonnet 5.5. Segédszkriptek és nyers kimenetek a gazda ideiglenes munkaterületén (nem verziózott): `gj_elemzes.py`, `gj_szabaly_mero.py`, `vonzat_elemzes.py` / `vonzat_elemzes.txt`, `vonzat_szabaly.py`, `vonzat_darab.py`, a lapi pillanatkép `elomunka_snap.tsv`.

## A) `gondolatjel_nem_jelentes`

### A számláló definíciója (`eszkozok/hibaok_szamlalo.py`, `gondolatjel_nem_jelentes_oka`, 757. sor)

A számláló a teljes `bdb_szakasz_hu.tsv`-n (illeszkedik+szakasz, nem cím/fej, nincs kézi címke, `bdb_olvasoi_glossza` üres) futtatja a `kartya.gondolatjel_utani_glossza(hu)`-t, és a kimenetet csak ötféle okra minősíti hibának:

1. a glossza a forrásban kizárólag zárójelben áll (`_zarojelben_van`, a generátor kapuja),
2. kiegyensúlyozatlan zárójel,
3. nyelvtani alak (`_GJ_TORZS`: törzsnevek; `_GJ_NYELVTANI`: alakja, passzív, aktív, szenvedő, igealak-nevek, consecutivummal, suffixummal),
4. idegen ékezetes betű (`_GJ_IDEGEN`),
5. a **teljes** glossza egyezik egy szóval a `_GJ_SZOLISTA`-ban (csak, olv, így, stb, vö, l, legvalószínűbben).

A számláló a fejen 0-t ad. A `_GJ_TORZS` / `_GJ_NYELVTANI` / `_GJ_SZOLISTA` a számlálóban **másolat** (a generátor `_GJ_NEM_JELENTES` / `_NEM_JELENTES` mellett), a két lista külön fejlődhet: ez önmagában szabályhely-hiba (egy szabály, egy hely).

### Fontos különbség a K54-hez képest (a K54 a `main` kódján mért)

A `main`-en még nincs `_GJ_KULSO_SZO`, `_GJ_NEVELOS_NEM`, `_GJ_ROL_ELOTAG` (a `git diff origin/main -- eszkozok/lapgen/bemenet/kartya.py` adja hozzá őket). A fejen ezért a négy tételből **kettő már nem jelenik meg** a generátor kimenetén, a másik kettő igen:

| tétel | `main`-en (K54) | a fejen ma (`gondolatjel_utani_glossza`) | lapi pillanatkép |
|---|---|---|---|
| H1895\|3 | „de a szöveg valószínűleg romlott” | None | üres |
| H1854\|7 | „az értelemről vö” | None | „összezúzatik” (az alaklistából, ld. lent) |
| H1931\|7 | „gondolataik és tetteik láthatatlan szemlélője” | **ugyanez** | **ugyanez** (BDB2087 -/1/a, `osszegzes`) |
| H2015\|22 | „visszaható és nem átható” | **ugyanez** | **ugyanez** (BDB2211 Hithpa'el/-/-, `osszegzes`) |

A „vak” jelentése tételenként más:

- **H1895|3, H1854|7:** a számláló a `main`-en valóban nem látta őket (egyik ok sem illett); a fejen a generátor-szabály már megszünteti, így a 0 itt igaz, de nem a számláló javította. A számláló az *osztályra* mégis vak: nincs benne szövegkritikai/kötőszóval induló jelölt, és a többszavas „… vö” véget sem ismeri (a `_GJ_SZOLISTA` csak a teljes glosszát veti egyetlen szóval össze).
- **H1931|7, H2015|22:** a számláló nem találja **és** a generátor sem javítja: ma is állnak a lapi kimeneten.

### Tételenként

**H1895|3** (BDB2045 Qal, kategória `szakasz`)
- Forrás (rövidítve): „Qal perfectum 3. többes szám הברו Ézs 47:13 Kt, … akik felosztják az egeket, akik a csillagokat bámulják (a Kt אֲשֶׁר nélkül vonatkozói mellékmondat lenne); … — de a szöveg valószínűleg romlott; GFM (1892. június) azt javasolja: חֹקְרֵי …”
- Lánc: `bdb_olvasoi_glossza` None; a `_GJ_KEZDET` a „ — de …” helyén illeszkedik (zárójelen kívül), `_gj_jelolt` = „de a szöveg valószínűleg romlott”; a `jo()` a fejen elutasítja, mert az első szó („de”) a `_GJ_KULSO_SZO`-ban van; morfo, alaklista, egyenlőség None; `_szakasz_glossza` None.
- Miért vak a számláló: a `main`-en a `jo()` átengedte, a számláló pedig csak zárójel, nyelvtani alak, idegen szó, egyszavas szólista okot ismer; a „de …” kötőszóval induló szövegkritikai jelölt egyikbe sem esik.
- Szerkezeti szabály: a gondolatjel utáni jelölt nem kezdődhet kötőszóval/határozószóval (`de, és, vagy, mint, így, …`), mert az mondatfolytatás, nem meghatározás (a fejen megvan: `_GJ_KULSO_SZO`). Célkimenet: üres (a forrásban nincs jelentés, csak versfordítás és szövegkritika).

**H1854|7** (BDB1993 Hoph'al)
- Forrás: „Hoph`al imperfectum יוּדָ֑ק Ézs 28:28 összezúzatik, alany לֶחֶם kenyérgabona (vö. fent Qal); — az értelemről vö. Che Di.”
- Lánc: a gondolatjel-jelölt „az értelemről vö” (használati előtag + hivatkozó szó); a fejen a `_GJ_NEVELOS_NEM` (`ról|ről`, `vö`) elveti; az `alaklista_utani_glossza` „összezúzatik”-ot ad (valódi jelentés, az alaklista végén áll), ezért a lapi kimenet „összezúzatik”, ami helyes.
- Miért vak a számláló: a `_GJ_SZOLISTA` csak a teljes „vö” glosszát fogja, a „… vö” véget nem.
- Szerkezeti szabály: a névelővel nyíló jelölt, amelyben `-ról/-ről` vagy `vö/l/talán` áll, használati hivatkozás, nem jelentés (a fejen megvan). Célkimenet: „összezúzatik” (a mai lapi kimenet).

**H1931|7** (BDB2087 -/1/a, kategória `illeszkedik`) — **ma is áll**
- Forrás: „a. 1Móz 3:15 ראשׁ ישׁופך הוא ő (ᵐ5 αὐτὸς) a fejedet tapossa …, … Hós 10:2 ő — gondolataik és tetteik láthatatlan szemlélője (Che), 13:15 b (ő, a keleti széllel ábrázolt ellenség). …”
- Lánc: a szakasz példafelsorolással nyílik („a. 1Móz 3:15 …”), nincs vezető meghatározás; a „ — ” az igehely + egy szó („Hós 10:2 ő”) után áll, tehát a példa magyarázata, nem a pont jelentése. A `_GJ_KEZDET` illeszkedik (a kerek zárójel lezárt, a „ — ” zárójelen kívül), `_gj_jelolt` = „gondolataik és tetteik láthatatlan szemlélője”, a `jo()` átengedi (nincs héber, szám, nyelvtani kezdet, kötőszó).
- Miért vak a számláló: a glossza egyik ok-osztályba sem esik; magyar mondattöredék (a K54 szerint kézi ítélet kell), de **szerkezetileg szűkíthető**.
- Javasolt szerkezeti szabály: a gondolatjel jelöltje elvetendő, ha a „ — ” előtt közvetlenül „igehely + legfeljebb 3 szó” áll (regex a kezdet előtti szövegen: `\d+:\d+[a-c]?[,;]?(?:\s+[^\W\d_]+){1,3}$`), mert az az igehely fordítása, nem a szakasz meghatározása. Mérés a teljes táblán (`gj_szabaly_mero.py`): az 538 gondolatjel-kimenetből **pontosan 1** (H1931|7) esik alá, ismert álpozitív nincs. Várt célkimenet: üres (a többi ág is None).

**H2015|22** (BDB2211 Hithpa'el/-/-, kategória `illeszkedik`) — **ma is áll**
- Forrás: „Hithpa`el imperfectum 3. nőnemű egyes szám תִּתְהַמֵּךְ Jób 38:14; participium מִתְהַמֵּךְ Bír 7:13; Jób 37:12; מִתְהַמֶּכֶת 1Móz 3:24; — visszaható és nem átható:”
- Lánc: `;` + „ — ” az alaklista után (a normál „alakok; — jelentés” minta), `_gj_jelolt` = „visszaható és nem átható”; a `jo()` átengedi: a `_GJ_NEM_JELENTES` a törzsneveket, az „alakja/passzív/aktív/szenvedő” szavakat és az igealak-neveket zárja ki, a **„visszaható / átható / átmenő / tárgyas / tárgyatlan / műveltető”** igenemi szókincset nem.
- Miért vak a számláló: a `_GJ_NYELVTANI`-ból ugyanez hiányzik (K54: „nem tartalmazza a visszaható/átható szót”).
- Javasolt szerkezeti szabály: a jelölt elvetendő, ha minden tartalmi szava a zárt igenem-szókincsből való (`visszaható, átható, átmenő, tárgyas, tárgyatlan, műveltető, ható` + `nem, és, vagy, is, csak`), azaz a glossza igenem-jellemzés. Mérés (`gj_szabaly_mero.py`): az 538-ból **6** esik alá: H2015|22 „visszaható és nem átható”, H2891|15 „visszaható”, H5080|3 „tárgyas”, H5564|7 „visszaható”, H7503|10 és |12 „műveltető”; mind tiszta nyelvtani címke. Várt célkimenet: üres. Megjegyzés: ugyanez a szöveg a H2015 Niph'al/1/-ban (sorszám 12) a forrás saját fejezet-szövege, és a `bdb_olvasoi_glossza` adja; a gondolatjel-szabály ezt nem érinti, a számláló hatóköre sem (ott a `bdb_olvasoi_glossza` nem üres).

### Közös javaslat a számlálóra

A `gondolatjel_nem_jelentes_oka` ne tartson másolt regexeket: hívja a generátor egyetlen predikátumát, amelyet a `jo()` is használ. Így a számláló és a generátor ugyanazt az okot látja, és a 12 → 0 „kész, de hamis” állapot nem ismétlődhet. Ellenpróba: a számláló a régi (main) kimeneten a 4 tételből 4-et lásson, a javított fejen 0-t.

## B) A 13 vonzat-egység

### A közös ok (az ág, amely a vonzat-jegyzetet kiadja)

Mind a 13 a **`szotari_glossza.bdb_olvasoi_glossza`** (az első ág) kimenete; a gondolatjel, morfo, alaklista és egyenlőség ág mindegyiknél None (`vonzat_elemzes.txt`). Három ok viszi át őket:

1. **A vágó-regex kivétele:** a `_GLOSSZA_VAG` (szotari_glossza.py 36. sor) a héber betűnél vág, **kivéve**, ha a héber szó után `+` jel következik (`[\u0590-\ufb4f](?![\u0590-\ufb4f]*\s*\+)`). Ugyanez áll a `_glossza_elotag_nelkul`-ban („A héber elöljáró a „+ személy/dolog” szerkezetben a jelentés része”, 135. sor). Ezért „siet, igyekszik, ל + főnévi igenév követi” egyben marad.
2. **A záró tisztító nem fut ezen az ágon:** a `zaro_tisztito` (benne a `_ZT_JELZO`: követi, suffixum, tárgyeset, alany …) csak a tartalék ágakon fut (`_szakasz_glossza`, `for ag in ujak`), a `bdb_olvasoi_glossza` kimenetén nem. Mérésem szerint a `zaro_tisztito` önmagában is levágná a 3 „…követi” tételt („siet, igyekszik”, „biztosítani, magának biztosítani”, „szorít, sürget”); a H3615 „rendszerint utána ל + infinitivus” tagjára viszont nem illik a `_ZT_JELZO`, azt szerkezeti szabály kell levágja.
3. **Az utószűrők nem ismerik a héber betűt:** `_bdb_utoszuro` / `versfordites_gyanus` egyik szabálya sem tilt héber betűt a glosszában; mind a 13-ra üres a `_VF_SZABALYOK` találati lista és a `versfordites_gyanus` False.

**Hatókör-mérés (`vonzat_darab.py`):** az egész táblán a `bdb_olvasoi_glossza` 11 794 nem üres kimenete közül **pontosan 13** tartalmaz héber betűt, és ez éppen a 13 egység (4 „jelentés + vonzat”, 9 tiszta vonzat/névtöredék). Egy Strong-független „héber betű a glosszában” szabály tehát nem talál mást.

Lapi mérés (`pontcim_mero.py --lapi`, `elomunka_snap.tsv`): a 13 glosszája a mai lapi kimeneten megegyezik az alábbi „mai glossza” oszloppal, mindhárom nézetben (osszegzes, kibontott, token). A kiadott lapokon (`lexikon/*_TUDOMANYOS.md`) a 13-ból **csak a H7121** szerepel (ISTENTISZT-001); a többi 10 egység kiadott lapon nem áll.

### 1. csoport: jelentés + záró vonzat-jegyzet (4 egység), a meghatározást meg kell tartani

| egység | mai glossza | forrás (eleje) | valódi jelentés a forrásban | javasolt kimenet |
|---|---|---|---|---|
| H0213 BDB235 Qal/3 | „siet, igyekszik, ל + főnévi igenév követi” | „3 siet, igyekszik, ל + főnévi igenév követi Józs 10:13 …” | „siet, igyekszik” | „siet, igyekszik” |
| H0541 BDB548 Pi'el/2 | „biztosítani, magának biztosítani, mindig ל + suffixummal követi” | „2 biztosítani, magának biztosítani, mindig ל + suffixummal követi; az ácsról …” | „biztosítani, magának biztosítani” | „biztosítani, magának biztosítani” |
| H2388 BDB2680 Qal/3 | „szorít, sürget, עַל + infinitivus követi” | „3 szorít, sürget, עַל + infinitivus követi 2Móz 12:33 (E) …” | „szorít, sürget” | „szorít, sürget” |
| H3615 BDB4019 Pi'el/1/c | „befejezni valaminek a megtételét, rendszerint utána ל + infinitivus” | „c. befejezni valaminek a megtételét, rendszerint utána ל + infinitivus 1Móz 18:33 …” | „befejezni valaminek a megtételét” | „befejezni valaminek a megtételét” |

- Ág: `bdb_olvasoi_glossza` (1. ok: a `+` előtti héber betű nem vágódik; 2. ok: nincs záró tisztító).
- Szerkezeti szabály egy mondatban: a glosszából az első vesszővel elválasztott, héber betűt vagy `+` jelet tartalmazó tag és minden utána álló elmarad (az előtte álló záró „rendszerint / mindig / általában / utána” határozóval együtt); a meghatározás marad. A szabály mérve mind a négyre a fenti célkimenetet adja (`vonzat_szabaly.py`).

### 2. csoport: a forrásban nincs jelentés, csak vonzat-/helyzetjegyzet (3 egység), az üres a helyes

| egység | mai glossza | forrás (eleje) | valódi jelentés a forrásban | javasolt kimenet |
|---|---|---|---|---|
| H0503 BDB504 -/1/b | „׳א + más szám általában megelőzi” | „b. ׳א + más szám általában megelőzi 2Móz 38:25 és máshol gyakran; de רִבּוֺא után következik …” | nincs (a számnév helyzeti szabálya) | üres |
| H3201 BDB3539 Qal/1/a | „rendszerint utána לְ + infinitivus” | „a. rendszerint utána לְ + infinitivus (122-szer), 1Móz 31:35 nem tudok felkelni; 45:1 József nem tudta türtőztetni magát …” | nincs (a példák versfordítások) | üres |
| H7651 BDB8424 -/5 | „׳שׁ + más szám” | „5 ׳שׁ + más szám:” | nincs | üres |

- Ág: `bdb_olvasoi_glossza`; a héber betűs (vagy `׳`-jeles címszó-rövidítéses) első tag a vágó-regex kivételén megy át. A morfo/alaklista/egyenlőség ág nem ad semmit.
- Szerkezeti szabály egy mondatban: ha a glossza első tagja héber betűt tartalmaz (vagy a `׳X` címszó-rövidítés), és előtte nincs magyar meghatározás, a glossza üres; hiányt nem töltünk ki.

### 3. csoport: héber névtöredék + „+?” + névazonosító (3 egység), az üres a helyes

| egység | mai glossza | forrás (eleje) | valódi jelentés a forrásban | javasolt kimenet |
|---|---|---|---|---|
| H3460 BDB8840 -/2 | „יָהוּ+? Zebulon” | „2 יָהוּ+? Zebulon 1Krón 27:19.” | nincs (névazonosítás, bizonytalan képzéssel) | üres |
| H5838 BDB5978 -/9 | „יָה+? Zerubbábel” | „9 יָה+? Zerubbábel Neh 7:7 (שְׂרָיָה || Ezsd 2:2).” | nincs | üres |
| H5838 BDB5978 -/12 | „יָה+? Júda” | „12 יָה+? Júda:” | nincs | üres |

- Ág: `bdb_olvasoi_glossza` (héber névelem + `+?`; a vágó-regex kivétele a `+` miatt).
- Szerkezeti szabály: ugyanaz a „héber betűs első tag, előtte magyar meghatározás nélkül → üres” szabály, mint a 2. csoportban.

**A három csoport közös, Strong-független szabálya két mondatban:** (1) a glosszából az első héber betűt vagy `+` jelet tartalmazó, vesszővel elválasztott tagtól a vég elmarad (és vele a záró „rendszerint / mindig / általában / utána”); (2) ha ezután nem marad magyar szó, a glossza üres. Egyetlen kivétel a kiadott lapon álló H7121 két szerkezet-fejléce (l. alább).

### H7121 BDB7550 (a kiadott ISTENTISZT-001 lapon áll, **blokkoló**)

| egység | mai glossza | forrás | valódi jelentés a forrásban |
|---|---|---|---|
| Qal/5/a | „ל + személy” | „a. ל + személy: 1Móz 12:18; 20:8-9, 4Móz 22:5 … + בִּשְׁמֶ֑ךָ Ézs 45:4: neveden szólítani; különösen megidézni = meghívni (főként lakomára) …” | az alpontnak nincs saját meghatározása; a szülő Qal/5 = „megidézni”; a „neveden szólítani …” egy alpéldához tartozik |
| Qal/5/b | „אֶל + személy” | „b. אֶל + személy 2Móz 10:24; …; = hívatni (látni kívánni), אֶל + személy 2Kir 18:18; a dolgot jelölő ל elöljáróval = követelni, igényelni Péld 18:6 …” | ugyanígy: a „hívatni”, „követelni” alpéldák jelentése, nem az alpont fejléce |
| Qal/6/g | „a dolgot jelölő ל +” | „g. a dolgot jelölő ל + עַלאשֵׁם szerkezettel 2Sám 18:16.” | nincs; a szülő Qal/6 = „hívni = nevezni” |

- Ág: `bdb_olvasoi_glossza`, a vágó-regex kivételén (a „+” miatt).
- **Miért blokkoló, és miért nem puszta „vonzat-jegyzet levágás”:** a „ל + személy” / „אֶל + személy” **tudatos kivétel**. A `fcdad130a` („F241-D20: számláló és glosszajavítások”) vezette be; a `eszkozok/lapgen/tesztek/teszt_f270_b.py` `HeberPluszSzemely` osztálya rögzíti (`'a. ל + személy: 1Móz 12:18; 20:8-9'` → `'ל + személy'`, `'אֶל + személy: 1Móz 3:9'` → `'אֶל + személy'`, `'hívni valakit ל + személy …'` → `'hívni valakit ל + személy'`, plusz negatív kontroll). A kézi aranyminta (`adat/bdb_aranyminta.tsv`) a Qal/5/a és Qal/5/b alpont `cim` mezőjében ugyanezt tartja; a Qal/6/g `cim`-e „a dolgot jelölő ל” (plusz jel nélkül). A kiadott lap tartalomjegyzéke a Qal 5.a / 5.b sorait „ל + személy” / „אֶל + személy 2Móz 10:24” alakban hordozza (`lexikon/ISTENTISZT-001_TUDOMANYOS.md`, 754–755. sor).
- Ezek tehát a BDB saját alpont-fejlécei (használati szerkezet: „with ל person”), nem jelentések; az alpont megkülönböztetését hordozzák. A közös „héber betű → üres” szabály a lapon két sort kiürítene, a tesztet és az aranyminta-címet megsérti.
- **Javaslat a H7121-re:** (a) a két tiszta szerkezet-fejléc (Qal/5/a, Qal/5/b) **marad**: a szabály kivétele szűkítve, a teljes glossza pontosan `<héber elöljáró> + <személy|dolog|hely>` alakú, semmi más előtte vagy utána (a `HeberPluszSzemely` teszt és az aranyminta így érintetlen; a 13-ból pontosan e kettőre illik); (b) a Qal/6/g csonka „a dolgot jelölő ל +” sorsa **szerkesztői döntés**: a lógó záró `+` levágása a „a dolgot jelölő ל” alakot adná (megegyezik az aranyminta `cim`-ével), de ez nem szerkezet-fejléc (magyar szó áll előtte); a másik út az üres. Mivel a lap kiadott (C5), a következő generálás a kiadott szöveget érinti; a döntés a szerkesztőé. Hiányt nem töltöttem ki: az alpontoknak a forrásban nincs saját jelentésük.
- Következmény: a szűkített kivétellel a közös szabály a 13-ból 11 egységet érint (4 csonkítás, 7 kiürítés vagy a Qal/6/g döntése szerint 6 + 1), a H7121 két fejléce változatlan.

## Nyitott pontok

- A H1895|3 és H1854|7 „ma is áll” állapota csak a `main` kódján igaz; a fejen megszűnt. A számláló ezekre is vak maradt (osztályzáráshoz: kötőszóval induló jelölt, „… vö” vég).
- A lapi Qal/6/g glossza („a dolgot jelölő ל +”) és a lap tartalomjegyzékének 6/g sora („dolgot jelölő ל + עַלאשֵׁם szerkezettel 2Sám 18:16”) eltér; a tartalomjegyzék forrását (melyik ág építi) nem követtem végig.
- A Niph'al/1/- (H2015, sorszám 12) „visszaható és nem átható” glosszája a `bdb_olvasoi_glossza` terméke a forrás saját fejlécéből; a javasolt gondolatjel-szabály ezt nem érinti.
