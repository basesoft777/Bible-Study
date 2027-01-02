<!-- 241 KI23.2: független Opus-ellenőr (claude-opus-5-6) jelentése a 9616f264a állapotról, szó szerint -->

ELTÉRÉS: 8 tétel (2 közepes, 6 alacsony)

Brief: 241 KI23.2, tartomány `8ff35640a..9616f264a`. Minden mérés a saját klónjaimban futott, a 9616f264a állapoton; a 10 csere visszavonását nem láttam. Modell: kért `opus`, tényleges claude-opus-5-6, egyezik. CI-futás és PR nincs az ágon (`gh run list` és `gh pr list` üres), ezért a szabályokat magam futtattam.

**A lényeg:** a 109 csere bájtra a várt, a cikk listája nem változik, a visszavonás működik. A gond a javításon kívül van: egy másik számláló értéke elmozdult, négy naplósor rossz TAHOT-előfordulást idéz, és néhány rögzített adat elavult.

## Eltérések

**1. KÖZEPES: a `sece_homonim` számláló 1-ről 3-ra nőtt, és ezt semmi nem rögzíti.**
- **Hely:** `adat/hibaokok.tsv`, `sece_homonim` sor (`utana=1`); a menet csak a SECE-HEBER-BETUCSERE sort frissítette.
- **Mérés:** `hibaok_szamlalo.py --ok sece_homonim`: base 1 hiba (98 jelölt, 33 szűkített), head 3 hiba (100, ill. 35).
- **Új tételek:** `G0246|H0758→H0758G` (1 token) és `G2549|H7451→H7451B` (73 token; alsor 38, fő 15). Egyik sincs a `sece_homonim_alsor.tsv`-ben vagy a `sece_homonim_itelet.tsv`-ben.
- **Ok:** a számláló a nyers SECE-t olvassa, ezért a javított alakkal két pár most lett látható. A cikk eddig is a javított listát kapta, tehát nem új laphiba, hanem eddig rejtett jelölt.
- **Hatás:** a kód szerint a `folt_kapu.py --futtat --minden` erre az okra ELTÉR-t ad (nem futtattam). A gyors kapu nem jelzi.
- **Javaslat:** a két pár név szerint kapjon ítéletet vagy tasksort, és frissüljön az `utana`. A visszavonás után újra kell mérni, mert a szám attól is függ, hogy a G0246 vagy a G2549 a 10 között van-e.

**2. KÖZEPES: négy naplósor indoka a TAHOT-nál a szó másik előfordulását idézi.**

| Naplósor (`naplo.tsv` sora) | Görög | Macula-token | Hibásan idézett TAHOT-szó |
|---|---|---|---|
| sece-00038 (40.) | G3310 | GEN 14:24!16 חֶלְקָֽ | חֵ֙לֶק֙ (a !6 szó) |
| sece-00066 (68.) | G0877 | ECC 10:3!10 סָכָ֥ל | סָּכָ֥ל (a !4 szó; ennek görögje G0878) |
| sece-00073 (75.) | G1587 | NAM 1:4!12 אֻמְלָֽל | אֻמְלַ֤ל (a !7 szó; görögje nincs) |
| sece-00105 | G4745 | EZK 42:3!14 אַתִּ֖יק | אַתִּ֥יק (a !11 szó; görögje nincs) |

- **Ok:** `csere_keszit.py` 106–119. sor: azonos rangnál a vers első TAHOT-sora nyer, a szó helyét nem veti össze.
- **Súlya:** a helyes szó mind a négyszer ott áll ugyanabban a TAHOT-versben, azonos Stronggal és szótővel. A csere érdemét nem érinti, az indok viszont téves.
- **Javaslat:** a négy indok javítása; a szkript az azonos pontozású, ill. azonos sorszámú előfordulást válassza.

**3. ALACSONY: `adat/lexikon_hivatkozasok.tsv:29` a régi hibás listát őrzi.** A G0994 `szoveg_en` mezője a SECE_G-ből másolt teljes lista, benne a שָׁבַע, amely a forrásban már שָׁוַע. A fájl nincs az Írható listán. A `lexikon_general.py` olvassa, a lapgennél csak a szótárak halmaza számít. Javaslat: egysoros javítás vagy tasksor.

**4. ALACSONY: `adat/licencek.tsv:16` sha256-értéke elavult.** A rögzített `832a5e05…` a base fájlé, a head fájlé `8a7f51ba…`. A sor azt állítja, hogy a tábla a nyers SECE.lexicon változatlan alakja. Kapu nem nézi. Javaslat: új hash és „107 javítással módosítva” megjegyzés, a láncok végén egyszer.

**5. ALACSONY: `adat/sece_betucsere_itelet.tsv:151` (G2928) árva sor lett.** A kulcsa a régi לָעַט alak, amely már nincs a SECE-ben; base-en 0 árva sor volt, headen 1. Az indoklása szerint a javítást „az adat/sece_javitas.tsv végzi”, ez már nem igaz. A számláló értékére nem hat.

**6. ALACSONY: más rögzített mérések is elavultak.**
- `naplok/ADATMERO_meres/osszesito.tsv` és `jeloltek.tsv`: a `sece_homonim` sora (1 hiba, 33 szűkített) és a SECE_G hash-e régi.
- `naplok/F218_referencia.tsv:172`: a B28 hash eltér; a hash-őr figyelmeztetései 37-ről 38-ra nőttek (munka módban nem bukik).
- Javaslat: a lánc végén egy közös újramérés.

**7. ALACSONY: a `csere_keszit.py` tanúnak fogad el csak mássalhangzóban egyező szót is.** (`szint()`, 68–74. sor, 2. szint.) Itt egyetlen sort érint, a G2827-et, ahol ártalmatlan: a מֹוט és a מוֹט csak a holam helyében tér el. Más láncban eltérő magánhangzójú szó is átmenne, csak `kezi` jellel, ha kérik a `--jelentes`-t. A docstring ezt a szintet nem mondja ki. Javaslat: a 2. szintnél álljon meg, vagy kérjen kézi listát.

**8. ALACSONY: a 109 cserét állandó kapu alig őrzi.** A két teszt csak a G2671-et védi. A G0093-ba visszaírt hibás alaknál mindkettő zöld maradt; csak a `beolvaszt.py utomeres` bukott (94. sor megnevezve), az pedig nincs a CI-ben és a `push_elott.py`-ban sem. A base-hez képest ez nem gyengülés. Javaslat: az `utomeres` kerüljön a CI-be (3 mp).

## A hét kérdés

| Pont | Eredmény | Bizonyíték |
|---|---|---|
| 1. SECE-diff | OK | A base táblából újraszámolt fájl bájtra azonos a headdel: 109 elem, 102 sor. Sorok száma, CR, BOM, fájlvég változatlan; a SECE_H azonos. Kétszer álló elem: G2309, G3474. |
| 2. Napló | ELTÉRÉS (2. tétel) | Mind a 109 sorban a görög és a héber Strong ugyanazon a Macula-tokenen áll, javított címke nincs köztük. A Strong és a szótő mindenhol megvan a TAHOT-ban. |
| 3. Cikk és fogyasztók | ELTÉRÉS (1., 3–6. tétel) | `b28_sece`: 6885 lista, 0 változás; címszavak azonosak. `sece_megfelelok`: 14 197 szóból pontosan a 102 várt változott, és a két út most mindenhol egyezik (base-en 102 eltérés volt). |
| 4. Javítóréteg | OK | Csak a 107–107 sor tűnt el, a sorrend maradt. A `kiegeszito.tsv` 107 sora pontos. A `hibaokok.tsv`-ben egy sor változott, az állításai igazak: base és head kimenet azonos (hiba 1 = G3568, nyitott 38). |
| 5. Tesztek | OK (l. 8. tétel) | A gyengítést nem találtam. Új sor, okhoz kötött új sor, hiányzó fejléc, üres fájl, törölt fájl és átnevezett oszlop: mindkét teszt bukik. A visszaírt G2671-et a `teszt_sece_javitas.py` fogja meg. |
| 6. `csere_keszit.py` | ELTÉRÉS (2., 7. tétel) | A base adatain a 109 sort pontosan újra előállítja. Üres táblán 0 sort ad; kész adatra, teli táblával megáll és nem ír. A tiltott mappába nem enged írni. |
| 7. Visszavonás | OK | Egy csere (sece-00002), egy kétszer álló elem egyike, majd mind a 109 visszavonva: az utómérés mindig RENDBEN, a végén a fájl bájtra a base. |

**A külön kért sorok**
- **G0455:** a Macula Ézs 63:19 és a TAHOT Ézs 64:1 ugyanaz a szó (קָרַ֤עְתָּ, H7167). Az indok a verseltérést nem magyarázza.
- **G4655:** ugyanaz a szó; a TAHOT-alak végén ה áll, a Maculáén nem.
- **G2928:** a Macula a felszíni alakkal (לָאַ֣ט) tanú, a lemmája לוט. Az indok ezt nem mondja ki.
- **G2827:** ugyanaz a szó, csak a holam helye más.
- **G4133:** rendben (1Móz 39:6, H0518).

**További mérések**
- `teszt_azonossag.py --negy-szam sece`: angol 109/109, cikk 109/109, olvasó 109/109, magyar réteg nincs. A parancs headen mégis bukik (kód 1), egyedül a hiányzó `vak_sece.tsv` miatt (M4). A task ellenőrzője tehát ezen a commiton még nem zöld.
- `futtat.py` a teljes diffre: egyetlen HIBA az E56 F1; E28, E29 és E49: 0 találat.
- `teszt_folt_kapu`, `teszt_hibaok_szamlalo`, `teszt_ki_sece_betucsere`, `teszt_lap_hibaszam`, `teszt_sece_javitas`: mind zöld.
- **Táblák sorváltozása:** `sece_javitas` −107, `javitosor_ok` −107, `hibaokok` 0, `SECE_G` 0. A bontási napló megvan.
- **⛔ és „Tilos” pontok:** a diff az Írható listán és a két engedélyezett teszten belül marad.
- **Megjegyzés a D62 6. pontjához (nem eltérés):** 109 sorból 101-ben nincs LXX_PAROK tanú, a görög–héber párosítást ott csak a Macula mondja ki. A TAHOT a héber szót igazolja, görög adata nincs. A szabály szövege ezt két tanúnak veszi.

## Amit nem ellenőriztem
- A héber alakok tartalmi helyességét (a másik ellenőré), így az 1. tétel két új párjának ítéletét sem.
- A teljes lapgen-tesztsort, az olvasó-szerver tesztjeit, és hogy az olvasó felépített adatbázisa a 102 szócikken kívül változatlan-e. A kód szerint a `sece_g` tábla a nyers fájl másolata.
- Az adatmérő teljes futását, és hogy a menet `modell`/`iro` mezői a tényleges modellt mutatják-e (NEM ELLENŐRIZHETŐ).
- A vak mintát és a visszavonás utáni állapotot.

A klónok és a kimenetek itt maradtak: `/tmp/claude-1001/-home-biblialex-Bible-Study/cebc6148-a209-4efd-bd63-ada58507d253/scratchpad/s/ell/`. A munkafán nem módosítottam semmit.
