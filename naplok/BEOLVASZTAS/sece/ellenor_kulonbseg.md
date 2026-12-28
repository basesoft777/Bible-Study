<!-- 241 KI23.2: független Opus-ellenőr (claude-opus-5-6) jelentése a 9616f264a..49bd7f4b9 különbségről, szó szerint -->

ELTÉRÉS: 6 tétel (2 közepes, 4 alacsony)

Brief: 241 KI23.2, különbség `9616f264a..49bd7f4b9`; a lánc alapja `8ff35640a`. Kért modell `opus`, tényleges claude-opus-5-6, egyezik. A méréseket saját klónokban futtattam (`…/scratchpad/s/ell2/`), a munkafához nem nyúltam.

**A lényeg:** az adat, a napló, az ítélettábla tényei, a teszt és a számlálók rendben vannak. A 10 döntés mindegyike pontosan végre van hajtva. A hibák a jelentés állításaiban és az utánkövetésben vannak, az adatot egyik sem érinti.

## Eltérések

**1. KÖZEPES: a jelentés HAMART-állítása nem igaz.**
- **Hely:** `naplok/BEOLVASZTAS/sece/JELENTES.md:59`: „A HAMART-001 lapja … kapja meg a G0093 és a G4133 változását.”
- **Mérés:** a generátor SECE-táblát csak a motívum saját szavaira ír (`szocikkek.py:537`, `szotari_sece.py` `szamit`). A HAMART-001 görög szavai: G1311, G1944, G2671, G5351, G5356. A tíz szócikk egyike sincs köztük, és a másik nyolc motívumnál sem (`motivum_szavai` mind a kilencen: érintett 0).
- **A lapon ma:** a G0093 és a G4133 a héber szavak görög megfelelőjeként áll (pl. 1963. és 1990. sor). Ez a SECE_H-ból jön, amely nem változott. A lapon az אָוֶן, az עַוָּה és az אַוָּה helyén álló lista sincs meg.
- **G4133:** a nyers sora az alaphoz képest bájtra azonos.
- **Javaslat:** a mondat törlése, vagy: „a tíz szócikk egyik kiadott lapon sem áll, laphatás 0”.
- **Korlát:** ez kódolvasás és szólista-mérés. A teljes HAMART-lapot nem generáltam újra.

**2. KÖZEPES: a KI23.11-re hagyott tételek nincsenek benne a KI23.11-ben.**
- **Hely:** `adat/hibaokok.tsv` `sece_homonim` sora és a `JELENTES.md` („ítéletük a KI23.11-é”; a G2928 árva sorát „a KI23.11 viszi”).
- **Mérés:** `adat/terv_taskok.tsv:47` szerint a KI23.11 tárgya „48 szó, G1578, G1765, G1386, G1404”. A G0246|H0758, a G2549|H7451 és a G2928 nincs név szerint benne. Az írható listáján sincs rajta az `adat/sece_homonim_itelet.tsv` és az `adat/hibaokok.tsv`, tehát `nem_hiba` ítéletet nem tudna rögzíteni.
- **Hatás:** a két új hiba elveszhet, mert a KI23.11 készfeltétele nélkülük is teljesül.
- **Javaslat:** a kapitány egészítse ki a KI23.11 leírását és írható listáját.

**3. ALACSONY: a G2309 és a G3474 „nyitva” hagyott második eleme a számlálóban nem látszik.**
- **Hely:** `kiegeszito.tsv` („név szerint nyitva”) és az ítélettábla `nem_eldontheto` sora.
- **Mérés:** `sece_betucsere_jeloltek`: mindkettő `S1` kódot kap, mert az első csere óta az אָוָה, ill. a סָכָל a listán áll. A 39 nyitott közé csak a G4133 került be. Ez egyezik a várt 38 → 39-cel.
- **Javaslat:** egy mondat a jelentésbe, hogy ezt a két elemet csak az ítélettábla és a jelentés tartja nyilván.

**4. ALACSONY: a „Tanulság” túl erős.**
- **Hely:** `JELENTES.md`: „a SECE hibája azonos hangzású szavak cseréje (א/ע), nem betűhasonlóság; ahol a hangzás nem egyezik, a csere gyanús”.
- **Mérés:** a 100 élő cseréből 17-nél a két szó mássalhangzói másként hangzanak. Példák: נוּם → נוּס, בָּלָה → כָּלָה, שָׂרָה → שָׂדֶה, קְנָת → קְצָת, חֶלֶד → חֵלֶק, מָרַד → מָרַר. Egy-kettő határeset (pl. שָׁבַע → שָׁבָה). A mondat szerint ezek gyanúsak lennének, a vak ítélő viszont mindet jónak vette.
- **A forrás óvatosabb:** a `masodik_kez.md` ezt „levont következtetés, nem dokumentált tény” minősítéssel adja.
- **Javaslat:** „többnyire azonos hangzású; kb. 17 élő sor betűhasonlóság”, a minősítéssel együtt.

**5. ALACSONY: „29 Macula-pár” a G2309 ítéletsorában.**
- **Hely:** `adat/sece_betucsere_itelet.tsv`, G2309 עָוָה.
- **Mérés:** H0014 és `gorog_strong` = G2309 együtt 28 token. A 29. az 1KI 20:8 θελήσῃς, ahol a Strong-mező üres. A `vak_itelet.tsv` 28-at ír.
- **Javaslat:** 28, vagy „28 + 1 Strong nélkül”.

**6. ALACSONY: a betűpárlista indoka üres táblára mutat.**
- **Hely:** `adat/hibaokok.tsv` SECE-HEBER-BETUCSERE leírása, `folt_szamlalo.py:587` és a `teszt_ki_sece_betucsere.py` fejléce.
- **Lelet:** mind „az `adat/sece_javitas.tsv`-ben legalább ötször javított” párokra hivatkozik, a tábla viszont üres. A működésre nem hat, mert a párok a kódban állnak.
- **Javaslat:** „a 8ff35640a-n” kiegészítés.

## A nyolc kérdés

| Pont | Eredmény | Bizonyíték |
|---|---|---|
| 1. SECE_G | OK | Az alapból és a régi javítótáblából saját szkripttel, a naplótól függetlenül újraszámolt fájl bájtra azonos (sha256 `50a52a68…`): 100 csere, 95 sor. G2048, G4383, G1658, G1410, G4128, G1588, G4133 sora azonos az alappal. A G2309 és a G3474 listáján egy javított és egy eredeti elem áll. G0093: אַוָּה → עַוָּה és רָאָה → רָעָה. |
| 2. `naplo.tsv` | OK | 128 sor: 114 csere, 14 visszavonás, 100 élő. Mind a 14 visszavonás pontos párja az eredetinek. `utomeres`: RENDBEN, tanúkapun bukott 0. `visszajatszas`: EGYEZIK. Mind a 100 élő sorban igaz a Macula-hely, a héber és a görög Strong, a TAHOT-szó és az LXX-tanú. |
| 2a. Négy javított indok | OK | G3310, G0877, G1587, G4745 ma a Macula-token szerinti (2.) előfordulást idézi. A mai szkript ezt a négyet szó szerint így adja. |
| 2b. G0093 új sora | OK | EZK 21:32!1 és !2: עַוָּה, H5754 ~ ἀδικίαν, G0093. TAHOT Ez 21:27: H5754 עַוָּה. LXX: „ἀδικίαν ἀδικίαν θήσομαι αὐτήν”. |
| 3. `kiegeszito.tsv` | OK (l. 3.) | A 107 + 9 + 1 sor mind egyezik a végállapottal. |
| 4. Kilenc ítéletsor | OK (l. 5.) | A hely, a szó, a Strong és a „ki párosít” mind igaz a Maculában, az LXX_OS-ben és a TAHOT-ban. A G1658-nál valóban a חָרָשׁ névelőjén áll az ἐλευθέρου. Mind a 9 kulcs valódi jelölt; kódjuk: 1 NYITOTT, 2 S1, 6 BETUPAR. Az értelmező hiba nélkül olvassa a táblát, a rend megmaradt. |
| 5. Teszt és számlálók | OK (l. 2., 6.) | A diff egy új listaelem (G4133), a függvénynév és a docstring. Visszaírt אִם-re a teszt is, az `utomeres` is bukik. SECE-HEBER-BETUCSERE: hiba 1 (G3568), nyitott 39. `sece_homonim`: 3 (G0246, G0639, G2549), az alapon 1. A két `hibaokok`-sor számai igazak. |
| 6. `csere_keszit.py`, `licencek.tsv` | OK | A szkript az alapon ma is 107 sort és 109 cserét ad, a napló első 109 sorától csak a négy indokban tér el. Üres `MASSALHANGZOS` listával a G2827-nél megáll (kód 2), és nem ír. A `licencek.tsv` hash egyezik a fájléval, a régi hash megőrizve. |
| 7. A cikk listája | OK | `b28_sece`, 6885 lista, 14 197 címszó: pontosan a tíz döntött szócikk tér el, a címszavak azonosak. Nyolc helyen egy elem cserélődött; a G2309 és a G3474 listája eggyel hosszabb, mert a megmaradt eredeti elem már külön áll. Mind a döntésből következik. |
| 8. `JELENTES.md` | ELTÉRÉS (1–4.) | A többi szám és állítás igaz: 97 + 2 + 1 élő; a 13 sor bontása 9 + 1 + 2 + 1; a hiányzó megfelelők valóban nincsenek a listákon; az `utomeres` nincs a CI-ben. |

**További mérések**
- `teszt_azonossag.py --negy-szam sece`: angol 100/100, cikk 100/100, olvasó 100/100. A parancs még bukik, egyedül a M4 miatt: a `vak_sece.tsv` a commitban nincs benne.
- Zöld tesztek: `teszt_ki_sece_betucsere` (18), `teszt_folt_kapu` (54), `teszt_sece_javitas` (17), `teszt_hibaok_szamlalo` (62).
- `futtat.py` a különbségre: a kimenet végén (E45–E56) egy HIBA van, az E56 F1 (elavult lapmérés), amely már az előző körben is fennállt. Az E45 előtti szabályok kimenetét levágva kaptam, azokat nem láttam.
- Sorváltozás a lánc alapjához képest: `sece_javitas` −107, `javitosor_ok` −107, `sece_betucsere_itelet` +9, a többi 0. A különbségben csak a +9.
- Durva szűrés mind a 100 élő cserére: a régi alakot a Macula egyetlen sornál sem párosítja a görög szóval. 11 sornál maradt gyenge együttállás (ugyanabban a versben párosítatlan héber és görög szó); ezeket nem bíráltam el.

## Amit nem ellenőriztem
- Kiadott lap újragenerálását nem láttam. A TEREMT-002 próbája az alapon és a fejen is a Kivonat kapuján (B47) állt meg, a HAMART-ot a foglalt gépsor miatt nem futtattam.
- A teljes lapgen-tesztsort. A zöld futás a `7a0685cde`-n volt; azóta a `licencek.tsv` is változott, amelyet a lapgen olvas. A fejen teljes futás nincs.
- Az olvasó-szerver tesztjeit és az olvasó felépített adatbázisát.
- A `vak_sece.tsv`-t, és azt, hogy a héber alakok tartalmilag helyesek-e.
- CI-futás: a klónból a `gh` nem érte el a repót, ezért a szabályokat helyben futtattam.
- A `modell` és `iro` mezők valódiságát (NEM ELLENŐRIZHETŐ).

A szkriptek (`r1.py`–`r9.py`) és a kimenetek: `/tmp/claude-1001/-home-biblialex-Bible-Study/cebc6148-a209-4efd-bd63-ada58507d253/scratchpad/s/ell2/`
