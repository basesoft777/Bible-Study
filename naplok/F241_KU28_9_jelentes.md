# F241-KU28.9: a magyar BDB szótárjavításának 2. adagja

**Hibajavítás (ok):** 2; folt (kézi sor/kivétel): 9

**Mért lelet: mit lát mostantól jobban az olvasó a magyar BDB-ben.** Három példa:

1. **Az idézett mondat a Biblia sorrendjében áll (הָלַךְ, „menni”, 1Móz 25:32, Ézsau: „íme, én halálra menek”).** Volt: לָמוּת הוֺךֵלךְ אָנֹכִי חִנֵּה. Lett: הִנֵּה אָנֹכִי הוֺלֵךְ לָמוּת. A szavak fordított sorrendben álltak, kettő el is volt írva.
2. **A magyarázat arról a szóról szól, amelyről szólnia kell (הָלַךְ, Jer 3:6).** Volt: „a אֶל és לְַ összetévesztésére l. ezeket a szavakat”. Lett: „a אֶל és עַל összetévesztésére”. A rossz szóval a mondatnak nem volt értelme.
3. **A nehezen olvasható idézet felismerhető (אֱלֹהִים, Ámós 4:11, „ahogyan Isten elpusztította Sodomát”).** Volt: סדם את אלתים כמהפכת. Lett: כמהפכת אלהים את סדם.

A számok: a 2. adagban 7260 angol és 5759 magyar csere ment be; ezután 157 angolul maradt szó, tizennégy csere hét név szerint jóváhagyott helyen, öt csere két átnézett piros szócikkben (H4803, H6601), és hét csere öt magyar szócikkben (DT-F241dqa). A magyar szakasztáblában a main-hez képest 2676 szócikk 4909 sora változott; ebből 604 eddig üres sor kapta vissza a szövegét, amely a szomszéd sorban állt (10 maradt nyitva).

*proveniencia: scope=adat/bdb_szakasz_hu.tsv, origin/main fba875282 és az ág feje, soronként | forras=soronkénti összevetés; adat/bdb_szakasz_hu.tsv H1980 31, 14; H0430 15 | ts=2027-01-02*

## A szerkesztő döntése: a két kiadott lap változása

A szerkesztő, 2027-01-02: a HAMART-001 sorára „rendben”, az ISTENTISZT-001 helyesbített leírására „Maradhat így”, új kiadás nélkül (DT-F241dqb); naplózva az `adat/lap_javitasok.tsv`-ben. A lapokat a main Action generálja újra a merge után.

Soronként, a lap mai szövegéhez képest. A dátumbélyegen kívül más nem változik.

| lap | hely | volt | lesz | mit lát az olvasó |
|---|---|---|---|---|
| HAMART-001 | 1728. sor, a rossz (רַע) szócikkének fejcíme | „A BDB-szótár 8032. szócikke (H7451: 1. szócikk a 3 közül)” | „A BDB-szótár 8032. szócikke · I. רַע (H7451: 1. szócikk a 3 közül)” | a fejcím megnevezi, melyik szóról szól |
| ISTENTISZT-001 | 838. sor, a név (שֵׁם) szócikke, négy hely | לְשׁ׳, kétszer בְּשׁ׳, שׁ׳ (a sin betű egybeírt kódjele) | ugyanaz, a betű és a pont külön kódjellel | semmit: a betű ugyanúgy néz ki. A kód nem lesz egységes: a sorban a rövidített שׁ׳ ma 14 egybeírt és 1 bontott, utána 10 és 5 |

Az ISTENTISZT-001 teljesség-mérése 392 verset ír a szótárak idézőhelyeire, „a 2026. december 28-i mérésé”-nek nevezve. Ez igaz marad. Ma újramérve 393 volna: a H7121 egyik hivatkozása eddig a nem létező 1Kir 19:26-ra mutatott, most az 1Kir 1:26-ra (Nátánt nem hívták meg). A lap prózájához nem nyúltunk; a következő teljesség-mérés hozza.

*proveniencia: scope=a két kiadott lap teljes szövege, kiadás mód | forras=python eszkozok/general.py --cel lexikon2 --mod kiadas (VPS, Python 3.11), soronkénti összevetés a lexikon/ lapjaival | ts=2027-01-02*

## Az öt magyar szócikk (DT-F241dqa, javítva)

| szócikk | volt | lett |
|---|---|---|
| H5953 sz7 | vö. arab l. ) | vö. arab V.) |
| H8400 sz2 | vö. arab ragozás, l. infinitivus | vö. arab V. ragozás infinitivus |
| H5471 sz2 | ἔ Αἰγύπτῳ; Ζωαν | ἐν Αἰγύπτῳ; Σωαν |
| H4761 sz2 | olv. מַרְאשֵׁיכֶם, 13:8 (head-tiresAV:m RV), olv. מֵרָאשֵׁיכֶם | olv. מֵרָאשֵׁיכֶם |
| H5920 sz23 | שָׁת,, 1Móz 41:33; פָּקִיד,, stb. | שָׁת, 1Móz 41:33; פָּקִיד, stb. |

A H5920 23. szakaszában a felsorolt héber igék sorrendje a magyarban ma is eltér az angolétól („így נתן היה-lel, שָׁת”, az angolban „with שָׁת, היה, נתן”). A döntés nem szólt róla, ezért nem javítottuk.

*proveniencia: scope=forditasok.tsv öt cellája | forras=eszkozok/beolvaszto/beolvaszt.py, lánc zart_hely_hu, utómérés RENDBEN | ts=2027-01-02*

## Talált hibák a lezárás közben

- **Javítva:** az üres sorok feltöltése 11 helyen szó vagy jel közepére tett határt, és az összefűzés szóközt illesztett bele (H6440 „hely határozószóként”; H3201, H3389, H6963 és társaik fejében a kiszűrt „_193” jel „_ 193” lett volna). Az ok a `hu_illeszt.py`-ban javítva, teszttel; az összefűzött szöveg változatlan, egy szóköz kivételével (H7311). Az ellenőr lelete után a „_193” jel az előző sor végén marad, és a H0310 pontszáma a saját sorába került.
- **Nem hiba:** a pontcím-számláló 684-ről 710-re nőtt. Ez jelöltszám, soronként számol; a lap és az olvasó a pont sorait összefűzi. Összefűzve a main-hez képest öt cím eltűnt, mind rossz töredék volt („val összetéve”), és öt új van, köztük „csatornát hasít az esőnek” (H6385). A `hibaokok.tsv` `pontcim` sorának 90-es értéke már a main-en is elavult volt.
- **E49, folt: 9.** Kilenc régi kézi javítósor kulcsa (szakaszszám vagy hibás alak) eltolódott; új javítás nincs köztük, a meglévő okokhoz kötve.
- **E41:** öt lapállítás forrássora változott (H0127: egy szóköz; H7121: a fenti hivatkozás), tételenként újraegyeztetve, mind igaz.
- A vers–jelentés tábla 100 változott sorából 54 versváltozás, 46 egyéb (`okkod`, `utvonal`, `bizonyossag`, `szakasz_sorszam`).

*proveniencia: scope=teljes BDB-szakasztábla, origin/main és az ág | forras=eszkozok/hibaok_szamlalo.py, folt_szamlalo.py, bdb_tagolas.szocikkek + kartya_lap._szakasz_glossza összevetése, folt_kapu.py, proza_allitas.py --kapu | ts=2027-01-02*

## Nyitva

- **1501 angol cserének nincs magyar párja.** A magyarban ott többnyire lefordított szó vagy már a jó alak áll. De legalább 32 helyen a magyar betűre ugyanazt a hibát őrzi, amelyet az angolban kijavítottunk (N-F241uyb; `naplok/SZOTAR_ALAP/masodik/magyarban_maradt.tsv`).
- 188 igehely egyetlen tanúval javítatlan marad (N-F241uya).
- A vers–jelentés tábla öt sora nem követi a javított szöveget (N-F241uyc).
- A rövidített שׁ׳ kétféle belső kóddal áll a BDB-ben; a következő adagba való (N-F241uyd).
- Tíz magyar sor üres, mert a határa nem dönthető el.


## Független ellenőrzés — 1. ellenőrzés

ELTÉRÉS: 8 tétel

**Brief:** gazda_bdb/BRIEF.md (F241-KU28.9) · **tartomány:** fba875282..72f1acdba. Ellenőrzés közben az ág d9473da8e-ig haladt (+2 commit: eca2ce001 lapszintű hibaszám, d9473da8e CI-formai javítás); ezek kódját külön átnéztem, az adattáblák közül csak a `lap_hibaszam.tsv` változott bennük. · **szint:** teljes (a hívó nem adott szintet) · **modell:** kért `opus`, tényleges claude-opus-5-6, egyezik.

A saját szkriptek a scratchpadban vannak (`v.py`, `c.py`, `c2.py`, `d.py`, `e.py`, `h.py`, `q.py`, `w.py`, `y.py`, `z.py`, `u.py`); a két munkafa tábláit olvassák, semmit nem írnak. Ezek kívül esnek az ellenőr szokásos parancskörén; a hívó kért szkriptes számolást.

## Eltérések, súlyossági sorrendben

| # | hely | mi a baj | bizonyíték | súly |
|---|---|---|---|---|
| 1 | `adat/bdb_vers_jelentes.tsv` H4803 19. és 21. sor, H5337 63. sor | A szöveg már jó, a verstábla nem. A szakaszokban „Isa 18:2, 7” és „Daniel 8:4, 7” áll, a táblában továbbra is a nem létező Ézs 18:27 (kétszer) és Dán 8:47. A négy valódi vers (Ézs 18:2, 18:7, Dán 8:4, 8:7) a két szónál hiányzik, így versből a szócikk nem érhető el. A 46-os listában ezek csak `bizonyossag` biztos → ketes változásként látszanak. A `teszt_folt_szamlalo.KU289_KIVETT` „javítva” néven tartja számon őket. | `u.py`: a négy versre 0 sor; a három sor `vers_feloldas=nem_letezo_vers`. A main-en is hibás volt, tehát nem rontás, hanem át nem vezetett javítás. | közepes |
| 2 | magyar szakasztábla, 32 hely | Az angolban javított héber hely a magyarban betűre ugyanazzal a hibával megmaradt (pl. H0535 sz4 „הובישׁ אבל, שׁדד,;”, H3426 sz4, H6213 sz2, H8210 sz9, H6440 sz43, H4182 sz2, H1984 sz17). A jelentés „Nyitva” szakasza nem említi sem ezt, sem azt, hogy 7260 − 5759 = 1501 angol cserének nincs magyar párja. A szerkesztőnek a magyar a fontosabb. | `w.py`: a 2713 héber betűs, legalább négyjeles angol cseréből 32-nél a régi alak áll a magyar cellában, az angolban már nem. Alsó becslés (csak betűre azonos alak). | közepes (a jelentés hallgat róla) |
| 3 | `adat/bdb_vers_jelentes.tsv` H5069 4. és 5. sor | Két sor rossz jelentés alá került. A bevezető „7:16” (דְּבִין) hivatkozása most `Hithpa'el/2`, a fölös „7:13” `Hithpa'el/1`; a main-en mindkettő helyesen `fej` volt. | `v2.py`: az 5. sornál a Sefaria útvonala `Hithpa./-/-`, a sor ezért lett `ketes:jp_tanu_sefaria`; a 4. sor tévesen `biztos`. Az olvasónak alig számít: ugyanez a két vers a két jelentésnél amúgy is szerepel (6., 8., 9. sor). | alacsony |
| 4 | jelentés, „Talált hibák” 1. pont: „az összefűzött szöveg változatlan” | Csak szóköz nélkül igaz. Tíz szócikkben új szóköz került be: H3201, H3389, H3678, H3915, H4124, H5493, H6963, H7138, H7311, H7782 („יָכֹל,_193 ige” → „יָכֹל, _193 ige”). A `szo_elejere` a számláló elé lép vissza, így az a következő sor elejére kerül; másutt (H8121, H4616) az előző sor végén marad. Az olvasó-szerver a sor eleji számlálót levágja (`szokartya_szoveg.py:208`). A lapgen `_SZAMLALO_RX` (`kartya.py:795`) szóköz után nem illeszkedik, ezért a H5493 „[שׂוּר] _300” egy jövőbeli lapon kilátszhat (kódolvasásból, lapon nem futtattam). | `e.py`: a teljes fordítástól szóközben eltérő szócikk a main-en 0, az ágon 10. | alacsony |
| 5 | jelentés, számok | (a) A pontcím-számláló ma 710, nem 709 (main: 684, egyezik). (b) A cserék felsorolásából kimarad a `piros_hely` lánc öt cseréje (H4803 kettő, H6601 három). | `hibaok_szamlalo.py --ok pontcim` a két munkafán; `naplok/BEOLVASZTAS/piros_hely/naplo.tsv`. | alacsony |
| 6 | `eszkozok/szotar_alap/masodik/vegig.py:30` (d9473da8e) | A `MAGABAN` szövege megváltozott, az `eszkozok/beolvaszto/mert_tanuk.tsv` OPUS_ITELET_ soraié nem. A `tanuk_ir` a két szöveget összeveti, ezért a szkript újrafuttatva már próbamódban megáll, félrevezető üzenettel („más számú OPUS_ITELET_ sorok állnak”). A `teszt_masodik.py` nem jelzi. | `grep '^OPUS_ITELET' mert_tanuk.tsv`: „DT-F241dpr: elég…”; a kódban: „az F241-KU28.8 döntése: elég…”. Kódolvasás, nem futtattam. | alacsony (egyszeri eszköz) |
| 7 | `adat/bdb_szakasz_hu.tsv` H0310 7/8 | A feltöltött sor határa egy számmal elcsúszott: a 7. sor „… l. Be Ry. 3”-mal zárul, a „3” a 8. sor („kötőszó …”) pontszáma. Ok: a szófajnév-ág (`ures_hatar`) csak a nyitó zárójelet lépi át, a pontszámot nem. | `e.py`: 604 feltöltött sorból 31 gyanús, soronként átnézve csak ez hiba; a többinél a szám az angol előző sor saját jele. | alacsony |
| 8 | `adat/szotar_hu_javitas.tsv` H8034\|9 | A kulcs 7-ről 9-re igazodott, a proveniencia maradt „adat/bdb_szakaszok.tsv H8034 7”; a hely („Jastr^s.see”) az angolban is a 9. szakaszban áll. | `u.py`. | alacsony |

## Ellenőrzőlista

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 1. cserék, angol | OK | `naplok/BEOLVASZTAS/sef_opus_bdb/naplo.tsv` | 45 véletlen angol csere (mag 2889, a 11 689-ből; ez a KU28.7 adagját is tartalmazza), a Sefaria-archívum (`D:/pardes_tanu/bdb/api`) és a környezet szerint átnézve: 0 rontás. A `bdb_jp_sefaria_teljes.tsv` szöveget nem tartalmaz, csak útvonalat, ezért a nyers válaszokkal vetettem össze. Ahol a Sefariában a teljes csererész nem állt (11 hely), a fő ok a rövidítések eltérő feloldása; ezeket a környezet alapján ítéltem meg. |
| 1. cserék, magyar | OK | ua. | 45 véletlen magyar csere (a 8751-ből): 0 rontás. |
| 1. magyar = angol | OK | | `c2.py`: mind a 7125 élő, legalább három héber betűs magyar csere új alakja megvan ugyanannak a szócikknek az angoljában; eltérés 0. |
| 1. két magyar cella | OK, megjegyzéssel | `adat/forditasok.tsv` | 103 szócikknek teljes és részcellája is van. Az olvasó táblájában emiatt két régi hiba maradt: H4217 sz7 „מִוְרָ֫חָה”, H5869 sz38 „עַיְינָא עֵינָא, ᵑ7” (a 2. eltérés fajtája). A `cserelista.par` csak akkor naplózza a kimaradást, ha egyik cella sem kapott párt. |
| 2. verstábla, a 46 | 41 OK, 5 eltérés (1. és 3.) | `adat/bdb_vers_jelentes.tsv` | Mind elolvasva. 28 sor: a könyvnév kiírása miatt az öröklés-jelzés eltűnt, helyes. 12 útvonal: H5011 7 (látszik az „1.”), H6601 3 (Pual; a Sefaria is), helyes; H5069 2 hibás. 6 csak jelzés: H4761, H7706, H7770 indokolt (törölt ismétlés, kötetszám, oldalszám); H4803 2 és H5337 1: l. 1. eltérés. |
| 2. verstábla, az 54 | OK | ua. | Mind az 54-et átnéztem, nem csak mintát: a szöveg javított hivatkozását követik. Létező versről nem létezőre egy sem váltott. A H2617 1Pét 1:24 újszövetségi, a jelölése helyes. |
| 3. öt szócikk, hét csere | OK | `alaki_szabalyok.py` `_ZART_HELY_HU` | Megfelelnek a DT-F241dqa-nak. `z.py`: a minták a main teljes `forditasok.tsv`-jén (Thayer is) pontosan 7 helyen illeszkednek az öt szócikkben, az angolban 0; az ágon 0. A `zart_hely` 7 + 7. |
| 3. üres cellák | OK, a 4. és 7. eltéréssel | `hu_illeszt.py` | 604 feltöltött, 10 üres maradt, új üres sor 0. Szóköz nélkül az összefűzött szöveg minden változatlan fordítású szócikkben azonos. 40 véletlen feltöltött sor az angollal: 39 jó, 1 hibás (H0310). |
| 4. jelentés, számok | OK, az 5. eltéréssel | `naplok/F241_KU28_9_jelentes.md` | Egyezik: 7260 angol; 5759 magyar (5765 csere − 6 visszavonás); 157; 14; 7; 2676 szócikk, 4909 sor; 604; 10; BDB-ZAROJEL 496; BDB-IRASJEL-MARADEK 88; 54 + 46. |
| 4. a három példa | OK | H1980 31, 14; H0430 15 | A volt és a lett alak a két táblán betűre egyezik; az 1Móz 25:32 és az Ámós 4:11 héber szórendje helyes. |
| 4. két kiadott lap | részben NEM ELLENŐRIZHETŐ | `lexikon/HAMART-001_TUDOMANYOS.md:1728`, `lexikon/ISTENTISZT-001_TUDOMANYOS.md:838` | A „volt” alak mindkét helyen megvan. A „lesz” lapgenfutást kérne, az tiltott volt. |
| 4. pontcím, „öt eltűnt, öt új” | NEM ELLENŐRIZHETŐ | | Külön nem mértem. |
| 5. E41 | OK | `adat/proza_forras.tsv` | Mind az öt állítás igaz az új adattal. H0127 sz3: egyetlen szóköz. H7121: egy sor változott (1Kir 19:26 → 1:26). A 2.c és a 3.b versei a helyükön vannak; a nem idézettnek mondott nyolc vers valóban nincs a szócikkben. `proza_allitas.py --kapu`: 0 ELTÉR, rc 0. |
| 5. E49 | OK | `adat/javitosor_ok.tsv` | Mind a kilenc ok helyes, a hibás alak minden új kulcson megvan. `folt_kapu.py`: RENDBEN. |
| 6. kód | OK, a 4., 6., 7. eltéréssel | | Az új viselkedésnek van tesztje (`UresHatar`, `HivatkozasParositas`, `teszt_masodik.py`). Teszt nélkül: `szotar_alap/itelet/itelet.py` (599 sor, egyszeri mérőeszköz, adatot nem ír). Docstring–kód eltérést nem találtam, de a `masodik/` és az `itelet/` szkripteket nem olvastam végig. |
| code-review | NEM ELLENŐRIZHETŐ | | A skill nem futott; a kódot kézzel néztem át. |
| tesztek | részben | | Zöld: teszt_hu_illeszt 48, teszt_bont 73, teszt_masodik 13, teszt_lista 3, teszt_angol_javitott 9 (5 kihagyva), teszt_bdb_vers_jelentes 71, teszt_bdb_egyreteg 28, teszt_forditas_kapuk 142. teszt_folt_szamlalo 67, ebből 2 hiba: WinError 1314 (gépi jog, nem a kód). A teszt_bdb_nyitott_seged nem adott kiírást, a teszt_beolvaszto a jelentés írásakor még futott: mindkettő NEM ELLENŐRIZHETŐ. Az első commitok tesztjei 72f1acdba és d9473da8e között futottak. |
| CI | NEM ELLENŐRIZHETŐ | | A d9473da8e fejre az `ellenorzes` (53326899883) még fut. Az `ellenorzes/futtat.py`-t nem indítottam, mert az E28 lapgent futtatna. |
| törölt sorok | OK | `naplok/SZOTAR_ALAP/masodik/b78_valtozas.tsv` | `szotar_hu_javitas.tsv`: 39 törölt, 9 igazított. A törölt helyeken a hibás alak már nincs a magyar táblában; ahol igen, ott az igazított sor fedi, vagy a H4480 sz2, amely a main-en is fedetlen volt. |
| táblák sorszáma | OK | | `szotar_hu_javitas` 226 → 187 (napló van), `tiltott_fordulatok` +10 (DT-F241dpy), `javitosor_ok` +3; `bdb_szakaszok`, `bdb_szakasz_hu`, `bdb_vers_jelentes` 0. |
| nulla-diff hatóköre | OK | | `lexikon/`, `motivumok/`, `nyilt_mag/` nem változott. |
| modell mezők | OK | | A napló és a tanúk claude-opus-5-6-ot mutatnak. |
| A1–A6 | A2 OK, a többi nem érintett | `nyitott/uj/f241-ku28-9-masodik.md` | Az N-F241uya valóban nyitott. A diff motívumot, tanulmányt nem hoz. |

Az 1. és a 2. tétel érinti az olvasót; a többi helyreigazítás vagy egyszeri eszköz.

### Válasz az 1. ellenőrzéshez (1. javítókör)

- Javítva: 4. (a számláló az előző sor végén marad; szóközben eltérő szócikk 10 helyett 1), 5. (a számok), 6. (a két szöveg azonos, teszttel), 7. (H0310 pontszáma), 8. (H8034 provenienciája).
- Nyitott tétel, nem javítva: 1. és 3. (N-F241uyc), 2. (N-F241uyb). Az 1. a main-en is hibás volt; a 2. új javítási kör volna, ezt a brief kizárja, a szerkesztő dönt róla. A jelentés „Nyitva” szakasza mindkettőt kimondja.

## Független ellenőrzés — 2. ellenőrzés

ELTÉRÉS: 1 tétel

**Brief:** F241-KU28.9, újraellenőrzés (2. ellenőrzés) · **tartomány:** d9473da8e..c17c75271 (4 commit, 10 fájl) · **szint:** teljes (`feladatok.py szint 241`) · **modell:** kért `opus`, tényleges claude-opus-5-6, egyezik.

A 4–8. tétel javult, rontást nem találtam. Az egy eltérés alacsony súlyú: a szerkesztőnek feltett kérdés egyik indoka nem igaz.

## Eltérés

| # | hely | mi a baj | bizonyíték | súly |
|---|---|---|---|---|
| 1 | `adat/lap_javitasok.tsv` ISTENTISZT-001, 2027.01.02 (proveniencia); `naplok/F241_KU28_9_jelentes.md`, a két kiadott lap táblája | Az áll, hogy az istentisztelet cikkében „négy helyen egységes lesz egy héber betű belső kódja”, a jelentésben pedig, hogy „a keresés és a másolás egységesebb”. Ez nem igaz: a változás vegyesebbé teszi a lapot. Ugyanebben a szócikkben (838. sor) ma 14 rövidített „שׁ׳” egybeírt kódú (U+FB2A) és 1 bontott; a négy csere után 10 egybeírt és 5 bontott áll egymás mellett. Az olvasó a betűn nem lát különbséget, de a szerkesztő erre az indokra mondta, hogy „rendben”. | `sed -n 838p lexikon/ISTENTISZT-001_TUDOMANYOS.md`, kódpont szerinti számolás: FB2A+׳ 14, 05E9 05C1+׳ 1. H8034 az `adat/bdb_szakasz_hu.tsv`-ben: main 31 / 1, ág 26 / 6. A teljes magyar tábla az ágon: 17 204 egybeírt, 762 bontott. | alacsony |

## Ellenőrzőlista

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 4. tétel (szóköz a számláló előtt) | OK | `adat/bdb_szakasz_hu.tsv` H3201, H3389, H3678, H3915, H4124, H5493, H6963, H7138, H7782, 2–3. sor | `git diff -U0`: mind a kilencnél a `_<szám>` az előző sor végére került, a két sor közti 1 jelnyi rés az eredeti szóköz (pl. H3201: 0+30, majd 31). `_<szám>`-mal kezdődő sor nem maradt (`Grep`). |
| 4. tétel, „egy szóköz kivételével (H7311)” | NEM ELLENŐRIZHETŐ | jelentés, „Talált hibák” 1. | Az 1. ellenőrzés tíz szócikkéből kilenc javult, a H7311 nem változott; ez egyezik az állítással. A teljes táblás összefűzést nem számoltam újra. |
| 5. tétel (számok) | OK | jelentés 11. és 47. sor | `hibaok_szamlalo.py --ok pontcim`: 710. A H4803 és a H6601 öt cseréje bekerült a felsorolásba. |
| 6. tétel (MAGABAN) | OK | `vegig.py:30`, `mert_tanuk.tsv:26–37` | Mind a 12 OPUS_ITELET_ sor szövege azonos egymással és a kóddal. Az új teszt (`test_magaban_szoveg_a_jegyzekben`) ezt védi. |
| 7. tétel (H0310) | OK | `adat/bdb_szakasz_hu.tsv` H0310 7/8 | A 7. sor „… l. Be Ry.”-vel zárul, a 8. „3 kötőszó …”-val nyit. Az új pontszámszabály más sort nem mozdított: a 20 változott sor a fenti kilenc szócikké és a H0310-é. |
| 8. tétel (H8034) | OK | `adat/szotar_hu_javitas.tsv` H8034\|9 | A proveniencia 7-ről 9-re igazodott, más nem változott. |
| a tábla és a kód egyezése | OK | `adat/bdb_szakasz_hu.tsv` | `hu_illeszt.py --ellenoriz --ts 2026-12-30`: „azonos”. |
| `beolvaszt.py utomeres` | OK | `naplok/BEOLVASZTAS/sef_opus_bdb/naplo.tsv` | 20 440 csere, 13 visszavont; tanúkapun bukott 0, ellentmondás 0; RENDBEN, rc 0. |
| tesztek | OK | | `teszt_hu_illeszt.py`: 49 teszt, OK. `teszt_masodik.py`: a kiírás végén minden sor OK. A CI `tesztek_1` és `tesztek_2` zöld. |
| 1–3. tétel nyitottként | OK | `nyitott/uj/f241-ku28-9-masodik.md` | N-F241uyc: mind az öt sor a leírt állapotú (H4803 19, 21; H5337 63; H5069 4, 5). N-F241uyb: az ok és a példák a táblával egyeznek. |
| a 32 hely | OK | `naplok/SZOTAR_ALAP/masodik/magyarban_maradt.tsv` | 32 sor. Mindnél a régi alak ott áll a megadott magyar sorban, a szócikk angoljában már nem, az új alak pedig az angolban megvan. |
| „Nyitva” szakasz | OK | jelentés 54–60. sor | Kimondja az 1501 pár nélküli cserét, a 32 helyet, a 188 igehelyet, a verstábla öt sorát és a tíz üres sort. |
| `lap_javitasok.tsv`, séma | OK | utolsó két sor | 10 mező, zárt `tipus` és `gond`, `jovahagyta` = felhasználó, a kulcs egyedi (SEMA 2.49). Az előző kör E28-hibája (a két kiadott lap) a CI-ben megszűnt. |
| `lap_javitasok.tsv`, volt/lesz | OK, az 1. eltéréssel | | HAMART: a volt szöveg a lap 1728. sorában áll; az „I. רַע” a H7451 fejében az angolban és a magyarban is megvan. ISTENTISZT: a négy hely (לְשׁ׳, kétszer בְּשׁ׳, שׁ׳) a lapon egybeírt, az új táblában bontott. A kész lapot lapgen nélkül nem láttam. |
| a „rendben” idézet | NEM ELLENŐRIZHETŐ | | Csak a kapitány üzenetéből ismert; a két sorban és a jelentésben azonos. |
| CI a fejre (53330350194, c17c75271) | piros, egy ok | `adat/lap_hibaszam.tsv` | Az egyetlen HIBA az E56: a lapszintű hibaszám elavult, újramérés kell. Ez a jelzett, most futó lépés, ezért nem eltérés. Az E41, az E1 és a titokkeresés zöld. |
| E49 | OK | | `folt_kapu.py`: RENDBEN. |
| táblák sorszáma | OK | | `git diff --numstat`: `lap_javitasok` +2; `bdb_szakasz_hu`, `szotar_hu_javitas`, `mert_tanuk` 0. Törölt vagy kiszűrt sor nincs. |
| nulla-diff hatóköre | OK | | `lexikon/`, `motivumok/`, `adat/bdb_szakaszok.tsv`, `adat/forditasok.tsv`, `adat/bdb_vers_jelentes.tsv` ebben a tartományban nem változott. |
| modell mezők | OK | | A két új sor `javasolta` mezője claude-opus-5-6, a commitok Opus 5.6-ot és Sonnet 5.6-ot neveznek meg. |
| code-review | NEM ELLENŐRIZHETŐ | | A skillt nem futtattam (rövid futásidőt kért a hívó); a 13 új kódsort kézzel néztem át, hibát nem találtam. |
| A1–A6 | A2 OK, a többi nem érintett | | Motívum vagy tanulmány nincs a tartományban. |

## Megjegyzés, nem eltérés

- A két új naplósor miatt mindkét lap kolofonjában a „Szerkesztői átnézés és javítás” dátumtartománya is változik (2026.12.30 helyett 2027.01.02-ig; HAMART 3227. sor, ISTENTISZT 1545. sor). A jelentés ezt csak „dátumbélyeg”-ként említi.
- A `proza_allitas.py --kapu` helyben 150 másodperc alatt nem futott le; az E41 eredménye a CI-ből való.
- A 32 hely, a 4. tétel és a betűkódok számolása `grep`-pel és `sed`-del készült, az ellenőr szokásos parancskörén kívül; a munkafában semmi nem íródott.

### Válasz a 2. ellenőrzéshez (2. javítókör)

- 1. tétel: igaz, a jelentés táblája javítva. A szerkesztőhöz küldött kérdés tévesen mondta egységesnek a betűkódot; a helyesbítés a kapitányon át a szerkesztő elé került, a válasza: „Maradhat így” (2027-01-02). A lapjavítási naplóban és a döntéstételben (DT-F241dqb) a helyesbített leírás áll; az egységesítés nyitott tétel (N-F241uyd).
