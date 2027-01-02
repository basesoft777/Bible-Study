# Ellenőri jelentés a külső kaputervről (2026-12-29)

A terv 32 vizsgált pontjából 20 igaz, 5 téves, 6 félrevezető, 1 nem eldönthető. A tévesek közös oka: a terv a `hibaokok.tsv` elavult sorait mai állapotnak veszi, és nem tudja, hogy a KI22.16 és a KI22.17 már elkészült.

Ellenőr: Claude Opus 5.6 (`claude-opus-5-6`), csak olvasás. Alap: main `e500e14ca`. A terv: `naplok/KULSO_CODEX_KAPUTERV_2026-12-29.md` (a táblázatban `terv:sor`). A PR 1551 az ellenőrzéskor nyitott (`5382dc135`).

Rövidítés: JEGYZET = `C:/Users/bases/AppData/Local/Claude-Data/claude_pzs8sxrjxfjjc/side-session-notes/local_f37a4305-eb92-48c8-b58c-2b5fc8569a1a/` (a kapitány jegyzetmappája, a repón kívül).

## 1. A terv állításai

| # | Pont | Ítélet | Bizonyíték |
|---|---|---|---|
| 1 | A K-INDOK ismert vers–mondat párokat figyel (terv:5) | igaz | `eszkozok/ki16_szamlalo/adat.py:218-222`: három minta, négy hely |
| 2 | A korábbi döntések nem nyílnak újra (terv:5, 23) | igaz | `naplok/F241_IRANYITAS.md:692-698` (D73) |
| 3 | 412 tétel, 20 hiba (terv:11) | igaz | a PR 1551 leírása: 11 vers indoklása, 10 csoport magyarázata, 6 csoport címkéje változott |
| 4 | A húsz hiba felosztása és az ítéletlista nincs meg (terv:97, 105; K1) | félrevezető | a kivonatból valóban nem látszik, de megvan: JEGYZET `indok_atnezes/A/` és `B/`, 12-12 csomag, soronként ítélettel. A repóban nincs |
| 5 | A jelölt kulcsa, a kapcsolat-jelölt eltérő célmezője (terv:19) | igaz | `adat/SEMA.md:336`; mérve: 1012 sor, 0 kulcsütközés |
| 6 | Az indoklásban fájlnév és belső jel tilos, ezért új tábla kell (terv:31) | félrevezető | a tilalom igaz (`adat/SEMA.md:355`), de van gépi nyommező: `dontes_ref` (`adat/SEMA.md:364`), az elutasított sorok közül 375-nél kitöltve. Az új tábla lehet jobb, de a tervnek ezt a mezőt mérlegelnie kell |
| 7 | Ismert hibás: 1Kir 14:15-16; ismert jó: 1Kir 13:34 (terv:27, 48, 91) | félrevezető | a hibás mondat a main-en már javítva (`adat/jeloltek.tsv:660-661`); a K-INDOK mai értéke 0. Mércének csak rögzített próbaadatként használható |
| 8 | A bizonyítékellenőrző a mondat igazságát nem igazolja (terv:25) | igaz | `eszkozok/szoveg_csere.py`, a docstring KORLÁT bekezdése |
| 9 | Az F8 a nem `teljes` hatókörön bukik (terv:35) | igaz | `eszkozok/lap_hibaszam.py:1139-1142` |
| 10 | A `teljes` és a `lista` meghatározása (terv:35) | igaz | `adat/SEMA.md:3082` |
| 11 | A lapfüggő okok „kijelölt lapokat” néznek, a teljes bejárást meg kell építeni (terv:35, 41-47, 52) | téves | KI22.17 kész (PR #1442): minden motívum lapja, kézi laplista nélkül (`eszkozok/lap_hibaszam.py:11-13`). Ma 4 lap mért, 5 név és ok szerint kimaradt (`naplok/KI16_meres/lapmeres/80a9cd1_kimaradt.tsv`) |
| 12 | K2: mi a kötelező lapjegyzék és a generálhatatlanság oka? (terv:57, 98) | téves (nem nyitott kérdés) | `adat/motivumok.tsv` és `NEM_GENERALHATO.tsv` (`eszkozok/lap_hibaszam.py:11-13`); szerkesztői alapja a D65; a bővítés tétele a KU21.1 |
| 13 | Az L12 adatmérője zárt alaklista (terv:50) | téves | KI22.16 kész (PR #1454): általános szabály a teljes BDB-n (`eszkozok/adatmero/README.md:39`, `eszkozok/adatmero/adatmero.py:184`, `:703-717`) |
| 14 | A BDB-VERSHIV mai száma csak ismert alakok alsó korlátja; bővíthető (terv:51) | téves | ugyanaz a KI22.16; `pont` és `futam` szabály két tanúval (`eszkozok/adatmero/adatmero.py:775-795`) |
| 15 | Az L12 futtathatósága nem igazolható (terv:107) | igaz, és mérve rosszabb | az L12 és a BDB-VERSHIV ma `ELAVULT`: a `Karoli_versmegfeleltetes.tsv` megváltozott, a tábla újragenerálandó. Egyik sem ad számot |
| 16 | NEV-DOMAIN: az új szabály általánosabb a nyilvántartásnál (terv:47) | igaz | `eszkozok/ki16_szamlalo/generator.py:101-103`, szemben az `adat/hibaokok.tsv:43` `lista` értékével |
| 17 | USZ-ONOMA: kijelölt lapok és mondatok (terv:52) | félrevezető | a szabály adatból dolgozik (`eszkozok/ki16_szamlalo/adat.py:119-124`); a nyilvántartás `lista` értéke elavult |
| 18 | KI-ATLAG, EREDET-SZURO, F-TART, OSHL-BDB, LXX-TOCSALAD, LXX-TOKEN hibás/jó párjai (terv:41-46) | igaz | `eszkozok/ki16_szamlalo/generator.py:14-96` |
| 19 | THAYER-OCR: H11 hibás, H12 eldöntetlen (terv:49) | igaz | `eszkozok/ki16_szamlalo/adat.py:36-38` |
| 20 | PROZA-TENY: 573 hibás, 571 jó; a TAHOT-újraszámolás nem mérce (terv:53) | igaz | `eszkozok/ki16_szamlalo/proza.py:18-39` |
| 21 | A pontossági kapu külön kezeli az eldöntetlent (terv:5, 55) | igaz | `eszkozok/szamlalo_pontossag.py:6-15` |
| 22 | 234 lelet, ebből 188 elszámolatlan mérés (terv:61) | igaz | újrafuttatva: 234 és 188, kilépés 0 |
| 23 | A közös kapcsoló nem ad lelettípusonkénti vezérlést (terv:65) | igaz | `eszkozok/folt_kapu.py:1427-1441` |
| 24 | A kivétellista tartalomhoz kötött; prózanapló mint jó példa (terv:65, 71) | igaz | `eszkozok/folt_kapu.py:884-896` |
| 25 | A javítóréteg-kapu új munka (terv:59-73) | félrevezető | van rá nyitott tétel: KU27.2 (`adat/terv_taskok.tsv:93`), a kiadás után, a KI26.1 helyén (D115). A terv ennek része legyen, ne új szál |
| 26 | Fogyó tartozáslista mellett élesítés (terv:63) | félrevezető | nem lazítás (ma a kapu csak figyelmeztet), de a jóváhagyott zárófeltétel „a javítótáblák üresek” (`adat/kapu_modok.tsv`, D56). A lista csak átmenet lehet; módváltáshoz a szerkesztő szava kell |
| 27 | 69018 görög szó, 7184 ékezet nélküli, 4802 alak (terv:77) | igaz | újramérve ugyanennyi (M2) |
| 28 | Görög jelöltkereső nincs, újat kell építeni (terv:77-85) | téves | van: `THAYER-OCR:gorog_ismeretlen`, öt tanúforrás és az LXX (`eszkozok/adatmero/thayer_belso.py:46`, `:65`), 6345 jelölt, mért pontosság 5/30 (`naplok/THAYER_BELSO_meres/SZABALY_naplo.md:46`). Ékezetet nem néz, ezért kiegészítés kell, nem új mérő |
| 29 | Az OCR-ág hiányzó ítéletet hibának vesz; görögre nem vihető át (terv:77) | igaz | `eszkozok/folt_szamlalo.py:428-436` |
| 30 | Az ítélettábla szigorú ellenőrzése jó minta (terv:85) | igaz | `eszkozok/folt_szamlalo.py:351-380` |
| 31 | A ragozott rokon alak nem igazol teljes írásképet (terv:81) | igaz | a hét javításból hatnál rokon alak is a tanúk közt áll, háromnál csak az (διεφθάρην, ἐπεκάλεσα, ἐπικέκλητο; E fájl 5-11. sor) |
| 32 | Az első csomag „közepes”, a program „nagy” (terv:93) | nem eldönthető | a terv sem mér; a 2. rész nagyobb fele kész, a „nagy” ott biztosan túlzó |

## 2. Ami már megvan vagy folyamatban van

- **Bizonyíték elavulása:** az E41 már így működik a prózára: állítás, forrás, kulcs, hash (`adat/proza_forras.tsv`, `eszkozok/proza_allitas.py:2246`). Az indoklás-nyomkapu ennek a mintáját vegye át.
- **Indoklás-kapuk:** az `ellenoriz.py` 28., 29., 33. és 38. szabálya (besorolhatóság, belső jel, csoport versszáma, „csak e szó miatt”). Az ellenőrzés nyomát egyik sem kéri. Ez a valódi rés.
- **KU23.2** (nyitott): kapu az új cikkek Károli-hálós besorolására, megnevezett lexéma csak igazolással. Átfed az 1. lépéssel, össze kell hangolni.
- **KI24.2** (nyitott): a lefedett okok hatókörét ez írja `teljes`-re (D65).
- **KU27.2, KU27.3** (nyitott, kiadás után): a javítóréteg-kapu és a maradéklista.
- A `NYITOTT_FELADATOK.md`-ben indoklás-nyomra vagy görög ékezetre nem találtam tételt (célzott keresés, nem végigolvasás).

## 3. Kötött határok

- Motívumhatárt vagy kutatói döntést a terv nem nyit újra; „az indoklás igaz” típusú gépi állítást nem tesz, kifejezetten kizárja.
- Meglévő kaput nem lazít. Egy pontra figyelni kell: a fogyó lista nem léphet a „javítótábla 0” zárófeltétel helyére (26. pont).
- A „mindent a kiadás utánra” megfelel a kérdésnek és a D115-nek.

## 4. Mérések

### M1. Kizárási indoklás: a megnevezett szó vagy idézet áll-e a versben

A terv 3-4. pontjának szabálya, saját, egyszerű megvalósításban: a tagadó mondat kimarad; a héber/görög szó a vers alakjaival és szótöveivel, az idézet a Károlival vetve össze.

| | tág szabály | szűk szabály (összesítő sor és más verset megnevező mondat nélkül) |
|---|---|---|
| vizsgált elutasított előfordulás-sor | 633 | 633 |
| jelzett sor (különböző indoklás) | 131 (81) | 59 (32) |
| a 11 ismert hibásból jelzi | 4 | 5 |
| téves a 10 elemű véletlen mintán | 10 | 9 |

- Az öt megfogott: Róm 14:2, Zsolt 104:15, Jób 33:27, Kol 2:22, 1Krón 13:6. A Kol 2:22 csak véletlenül: a jelzés oka egy címke idézőjele, nem a hiba.
- A hat meg nem fogott: Jer 7:23, 1Pét 3:19, Józs 6:26, Dán 8:24, 2Pét 1:4, 2Pét 2:19. Ezek helyzetet, jelentést vagy alanyt állítanak rosszul.
- Az egy valószínűleg valós új lelet: ALVIL-001 Zsolt 49:10. Az indoklás a „nevöket hangoztatják” szavakat ennek a versnek tulajdonítja, a Károliban a 49:12-ben állnak. A 412-es átnézés ezt a motívumot nem nézte.
- Független megerősítés: az átnézés saját gépi előjelzése a két lapon 7 jelzést adott, és a 11 ismert hibából egyet sem fogott (JEGYZET `indok_atnezes/elojelzes.tsv`).
- **Következtetés:** ez a szabály kapunak nem alkalmas, legfeljebb olvasási segédlistának. A nyomkapu hasznát a mérés nem érinti.

scope=adat/jeloltek.tsv, dontes=elutasítva, jelolt_tipus=elofordulas (633 sor; a 47 kapcsolat- és 2 motívumközi sor nélkül) | forras=ideiglenes szkript (m1.py, m1b.py) × konkordancia/TAHOT_kivonat.tsv, TAGNT_kivonat.tsv, Karoli_1908.tsv; main e500e14ca; véletlen mag 20261229; a mintát egy olvasó ítélte | ts=2026-12-29T11:02+01:00

### M2. Görög alakok a Thayerben

| Szabály | jelzés | a 7 ismertből | téves a 10 elemű mintán |
|---|---|---|---|
| (a) ékezet nélküli, legalább 4 betű | 7184 (4802 alak) | 6 | l. (b) és (c) |
| (b) ebből: a tanúkban pontosan egy ékezetes alak | kb. 1440 (1232 alak) | 3 | 0; egy javaslat bizonytalan (παρακονα) |
| (c) ebből: nincs tanú | kb. 3585 (kb. 3330 alak) | 3 | 0 az ékezethiányra, de javítandó alakot a tanú nem ad |
| (d) ebből: a tanúkban ékezettel és anélkül is áll | kb. 1960 (kb. 100 alak) | 0 | nem mintáztam (jellemzően simulószók) |
| (e) idézetkörnyezet: a szó nincs a hivatkozott ÚSZ-versben, de egy betűvel eltérő szó ott áll | 747 (400 szócikk) | 1 (ἔθη → ἤθη) | 4 |
| a mai `gorog_ismeretlen` | 6345 | 3 | 25/30 (a repó mérése) |

- A (b), a mai mérő és az (e) együtt mind a hetet jelzi; külön egyik sem.
- Az (e) mintájában valós hibának látszik: ὑπηρετοι, τήν ἔσχατον τόπον, ἐξήχεται, θλψεως, σφραγας, ἐυλογιασς. A szabályt az ἔθη ismeretében írtam, ezért annak megtalálása nem független bizonyíték.
- A terv óvatossága („az ékezethiány önmagában nem hiba”) helyes a (d) csoportra, a (b)-re túlzó.
- Nyomtatott Thayer nincs a repóban, ezért a minta ítélete a szövegösszefüggésen áll.

scope=adat/thayer_szakaszok.tsv teljes szövege (17220 szakasz) | forras=ideiglenes szkript (m2.py, m2b.py, m3b.py) × TAGNT_kivonat, TAGNT_valtozatok, Macula_gorog, LSJ_teljes, LXX_OS (61 fájl); main e500e14ca; véletlen mag 20261229; a mintát egy olvasó ítélte | ts=2026-12-29T11:02+01:00

### M3. Futtatott meglévő mérők

- `folt_kapu.py --javitoreteg`: 234 lelet, 188 elszámolatlan, kilépés 0.
- `adatmero.py --ok K-INDOK`: 0 (a nyilvántartás `utana` értéke 4, elavult).
- `adatmero.py --ok L12-BETUCSERE` és `--ok BDB-VERSHIV`: `ELAVULT`, szám nincs.

scope=teljes adat, main e500e14ca munkafája | forras=a három parancs | ts=2026-12-29T11:00+01:00

### Nem mérhető

- A nyomkapu téves jelzése: ellenőrzési rekord ma nincs.
- A 412 tétel két olvasójának egyezését nem mértem újra.
- A 13 számláló pontossága új lapokon: öt lap ma nem generálható.

## 5. Sorrend, hiány, felesleg

- **Az első lépés iránya jó, de kisebb is elég:** a kapu csak a `base..head` különbségben új vagy megváltozott indoklásra kérjen rekordot, ahogy az E49 a javítósorra. Így nem kell kezdő állapotot felvenni, és a K1 nem tartja vissza.
- **Hamarabb és olcsóbban megtehető:** az L12 és a BDB-VERSHIV táblájának újragenerálása és a `hibaokok.tsv` elavult sorainak igazítása. Ma két számláló nem ad számot.
- **Kimaradt:** az `adat/elutasitasi_okok.tsv`. A 20 javítás közül 10 csoportmagyarázat volt, és egy minta átírása úgy változtatja meg egy vers olvasói mondatát, hogy a `jeloltek.tsv` nem változik. A kapu erre a táblára is szóljon.
- **Kimaradt:** az ALVIL, TEREMT, ANTROP és a többi motívum elutasított indoklásai nem estek át a 412-es olvasáson.
- **Felesleges:** a 2. rész lapbejárása (kész), a K2, az L12 és a BDB-VERSHIV új szabálya (kész), új görög mérő.
- **Nem érdemes kapuvá tenni:** a szójelenlét gépi cáfolatát (M1).

## 6. A tervhez szükséges javítások

1. A 2. részből kerüljön ki a lapbejárás megépítése és a K2; helyette: a hatókör-értékek igazítása a kész KI22.16 és KI22.17 szerint, a KI24.2-ben.
2. Az L12 és a BDB-VERSHIV sora: „általános szabály van, a táblája elavult, újragenerálandó”.
3. Az 1. rész szabálya szűküljön a különbségben új vagy megváltozott indoklásra, és terjedjen ki az `elutasitasi_okok.tsv`-re.
4. Az 1. rész mondja ki, miért nem a `dontes_ref` hordozza a nyomot, és az E41 hash-mintáját kövesse.
5. A szójelenlét-ellenőrzés legyen segédlista, ne kapu; a mért arány kerüljön mellé.
6. Az ismert hibás pár rögzített próbaadat legyen, mert a main-en már javítva van.
7. A 3. rész a KU27.2 részeként szerepeljen; a fogyó lista zárófeltétele a „javítótábla 0”.
8. A 4. rész a `gorog_ismeretlen` bővítése legyen a (b) és az (e) szabállyal; a (c) és a (d) maradjon jelölt.
9. A K1 válasza kerüljön be; ha az ítéletlista kell a jövőben, a repóba kell másolni, mert ma csak jegyzetmappában van.
10. Az 1. rész hangolandó össze a KU23.2-vel.

## 7. Ami a szerkesztőé

- Elinduljon-e a kiadás után az indoklás-nyomkapu (K5 szűkített alakja).
- A javítóréteg-kapu élesedhet-e fogyó listával, mielőtt a táblák kiürülnek (K3; a D56 feltételét érinti).
- Elég-e a görög ékezethez egyetlen egybehangzó tanúalak, vagy emberi olvasás is kell (K4).
