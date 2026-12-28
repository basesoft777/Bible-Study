<!-- 241 KI23.2: független Opus vak ítélő (claude-opus-5-6) jelentése a végső mintáról, szó szerint; az ítéletek: naplok/MINOSEG_meres/vak_sece.tsv -->

TISZTA: 150 sorból 150 `jo`, 0 `hiba`.

Független vak ítélet (241 KI23.2, végső minta). Az ítéletek a `/home/biblialex/wt-f241-ki23-2-sece-probalanc/naplok/MINOSEG_meres/vak_sece.tsv` fájlban vannak. Csak az `itelet`, `itelo` és `megjegyzes` oszlopot írtam; a többi mező `cmp` szerint bájtra változatlan. Nem commitoltam. A fájl gitben még nem követett (`??`).

**Modell:** Opus 5.6. A munkafa `fuggetlen-ellenor.md` fejléce `opus`, tehát egyezik. A fő munkafán (`/home/biblialex/Bible-Study`, régebbi ág) még `fable` áll.

## Darabszám

| fájl | jo | hiba |
|---|---|---|
| konkordancia/SECE_G_teljes.tsv | 64 | 0 |
| adat/sece_javitas.tsv (törölt sor) | 78 | 0 |
| adat/sece_betucsere_itelet.tsv | 7 | 0 |
| adat/licencek.tsv | 1 | 0 |

## Mit ellenőriztem
- **Teljes SECE_G-diff** a javítás előtti fájlhoz (sha256 832a5e05…) képest: 95 szócikk, pontosan 100 lista-elem változott, máshol semmi. A minta mind a 64 sorában a `regi` és az `uj` mező egyezik a két fájllal.
- **Hibás volt-e a régi alak:** mind a 100 cserénél megnéztem a régi szó Macula-tokenjeit, a Strong nélküli `gorog_lxx` egyezéseket is, és a közös LXX-verseket. Valódi megfelelést egyiknél sem találtam.
- **Igazolt-e az új alak:** mind a 100 új alaknak van a görög szóhoz kötött Macula-helye. A pontozás a TBESH címszavával egyezik, legfeljebb az ole-ékezet hiányzik, amelyet a SECE nem ír.
- **Törölt javítósorok:** a 78 sor tartalma a fő ágéval azonos. 72 javítás az adatban van. A másik 6 sorsa:
  - Öt csere helyesen elvetve:
    - G1588 בְּרִי: Jób 37:11
    - G1658 שַׂר: a חֹור már a listán áll
    - G2048 בָּמָה: Ez 36:2 ~ ἔρημα
    - G4133 עִם: 5Móz 32:39
    - G4383 פֵּאָה: Jer 9:25, 25:23, 49:32
  - A G0093 אַוָּה helyére a javasolt אָוֶן helyett עַוָּה került, helyesen (Ez 21:32 MT ~ ἀδικίαν ἀδικίαν).
- **Licencsor:** az új hash a mai fájlé, és csak a forrás-mező változott. A „100” helyes, az LN 5406 és a GK 5506 ma is igaz.

## Gyanús, de elfogadott
1. **Kódolási törés, 12 új elem.** Az új alakok שׁ/שׂ betűje bontott (U+05E9 + 05C1/05C2), a fájl régi elemeiben viszont U+FB2A/FB2B áll; a javítás előtt a fájlban egyetlen 05C1/05C2 sem volt.
   - Érintett: G0161, G0163, G0447, G0994, G1282, G2062, G2380, G2896, G2933, G2983, G3727, G4907. Ebből 8 van a mintában; ezeknél a megjegyzés jelzi.
   - A pontozás helyes és kanonikusan egyenértékű, ezért `jo`. A `folt_szamlalo.py` viszont nyers, NFC nélküli kulccsal hasonlít, ott az ilyen elem elcsúszhat. Javaslom az egységesítést; utána a licencsor hash-ét is frissíteni kell.
2. **G0093 עַוָּה:** az אָוֶן is igazolt megfelelő (Jób 36:10), de betűben távolabb áll. Az עַוָּה egyetlen א/ע csere.
3. **G2928 לָאַט:** a Macula lemmája לוט, de a Strong-száma H3813 = לָאַט. A BDB jelzi, hogy a hely talán a לוט-ból olvasandó.
4. **G3727 שָׁבַע:** 2Móz 13:19 igazolja, bár a régi szegolált pontozás a שֶׁבַע-ra is utalhatna.
5. **G4133:** a `nem_eldontheto` ítélet helytálló. A Macula az עִמָּדִי-t H5978-hoz köti, nem az עִם-hez.

## Mintán kívüli lelet
- Az `adat/sece_betucsere_itelet.tsv` G2928 / לָעַט / לוט sora elavult: a לָעַט már nincs a SECE-listán, és a sor a mára kiürült `sece_javitas.tsv`-re hivatkozik.

## Amit nem tudtam ellenőrizni
- A „két független Opus-kéz egyezik / elvetette” állítást (mind a 7 ítélet-sor) és a G4133 „kapitány döntése” kitételét: a forrásuk a tiltott `naplok/BEOLVASZTAS/sece/` mappa, illetve az irányítási napló. Az ítéletet és a nyelvi tényeket ettől függetlenül igazoltam. Ha a szigorú mérce ezt a folyamatállítást is megköveteli, ez a 7 sor külön igazolásra vár.
- A licencsorban hivatkozott `naplo.tsv` tartalmát; csak azt láttam, hogy létezik.
- Az LXX-összevetés a Károli-kulccsal ellátott verseken futott, a kulcs nélküli LXX-versek kimaradtak.

A vakságról: a `BEOLVASZTAS/sece/` mappát és a git-naplót nem nyitottam meg. A scratchpad `s/` mappájában egy korábbi `vak_itelet.tsv` nevét láttam, a tartalmát nem. A fő ág javítótábláját `git show origin/main:adat/sece_javitas.tsv` paranccsal olvastam ki, csak a minta hitelességének ellenőrzésére.

Szkriptek és bizonyíték: `/tmp/claude-1001/-home-biblialex-Bible-Study/cebc6148-a209-4efd-bd63-ada58507d253/scratchpad/s/vak2/` (`biz.py`, `biz.txt`, `fdiff.txt`, `ir.txt`).
