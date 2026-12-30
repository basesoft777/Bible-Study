# 241 KI23.4 — a Thayer-javítás előkészítése (2026-12-23)

**Mért lelet (lezárás, 2026-12-26):** a végleges Thayer-lista 3414 csere (a korábbi 3371 sor bájtra azonos, 43 új), eldobható klónon 0 elutasított, az utómérés Sefaria-archívummal és nélküle `RENDBEN`, a kivett 723 javítósorból 0 hiányzik, az olvasói összevetés 0 romlott hely (a mai cikkhez mérve, nem a mai olvasóhoz: 0.6); az E2–E39 három ismert okból bukik (E16 PR-cím, E51 négy elavult számlálómérés, E56 lapmérés), a `teszt_thayer_api_koteg.py` a beírt adaton is csak az alap három esetén bukik (0.6).

## 0. A lezárás (2026-12-25/26; 0.1–0.5: claude-sonnet-5-6, 0.6: claude-opus-5-6)

### 0.6 A zárókör (2026-12-26): két látható visszaesés javítva

`scope=3414 soros lista, eldobható klónok (helyi és ~/wt-ki23-4-zaro), alap: 894f6db08; rövid jelentés: mind a 17 220 magyar szakasz | forras=irhato_csereterv.tsv (sha256 a96db0569373d204f72fd85dca88b0610f40e134337060eafbb619f5b4eaf73e), a klónok log mappája | ts=2026-12-26`

A 0.1–0.5 a 3371 soros állapotot írja le; ahol a szám eltér, ez a pont az érvényes.

- **Idézőjel.** A kiválasztó a „…” jelet határnak és tartalék-jelentésnek vette, a '…' jelet nem. Most a mondatba ágyazott rövid „…” (legfeljebb négy szó, vagy „amely…” kezdet) egyik sem; a meghatározást közlő idézet (tartaléknál legalább 12 szó) maradt. A 43 nyitott idézőjelcsere (34 szakasz) ezért beírható: 3371 → 3414, régi sor nem tűnt el, a sorrend megmaradt.
- **A teljes szótáron:** a mai szövegen 0 rövid jelentés változik. A beírt szövegen a mai cikkhez képest 1 tér el: a G5076 sz5 egy szóval korábban vágódik a hosszabb „Sztrabón” miatt (korábban is ismert). A jelalakbeli eltérés 18 helyett 0.
- **Az ellenőr 45 párjából kettő nem idézőjel:** G1007 sz2 és G1048 sz2 az ayin átírásjele, a mai cikk téves cseréje (`normalizalo_hamis.tsv`); ezek továbbra is '…' alakban állnak. A `THAYER-IDEZOJEL-ANGOL` számláló beírt értéke 41 helyett 2 (13. folt).
- **G0105, G0219, G0250:** nincs visszaesés nélküli szabály, amely mindhármat rendezi: az „igehely után nincs meghatározás” 158 fej rövid jelentését érintené (köztük jókat), a „… jelentése:” csonk tágítása 5 másikat ront. Ezért címke a `szotar_szakasz_cimke.tsv`-ben (18. folt), a forrás szó szerinti részlete, tanúval: „sas”, „kakasszó”, „aloé”.
- **Mellékhatás, név szerint:** az olvasó a fej címkéjét eddig csak akkor használta, ha a szabály nem talált semmit; a 18. folt a címkét előre veszi, mint a cikk. Ettől 10 másik fej rövid jelentése is a már jóváhagyott, a cikkben ma is álló címkére vált: G0012, G0862, G1312, G1944, G2626, G2671, G2692, G3061, G3077, G5351.
- **Tesztminta:** a `teszt_thayer_api_koteg.py` G1944 mintája helyett G5408 („kicsi”, idézőjel nélkül, a lista nem érinti); a szabály nem változott.
- **Próbabeírás:** 3414 csere, 0 elutasított, 2532 változott cella; utómérés archívummal és nélküle `RENDBEN`; visszajátszás egyezik (3727 naplósor); romlott hely 0 (a mai cikkhez mérve, l. lent); kivett javítósorból 0 hiányzik; mind a 18 folt felmegy; `ellenoriz.py` 0 sértés.
- **Négy szám:** angol 517/656, magyar 3316/3316, cikk (lap nélkül) 3238/3285, olvasó 3275/3414.
- **Tesztek a beírt fán, az alaphoz mérve:** 21 fájl zöld, 7 bukik, és mind a 7 az alapon (`894f6db08`) ugyanazokkal az esetekkel: `teszt_thayer_api_koteg` (`test_modellnev_a_valaszbol`, `test_kapuz_rogzit_azonos_a_meglevo_sorokkal`, `test_rogzit_a_tobbi_sort_bajtra_megtartja`; a két új bukás megszűnt), `thayer_jelolt/teszt_lanc`, `lapgen/teszt_bemenet`, `teszt_adatmero` (14 eset), `teszt_elszamolas` (4 hibasor), `teszt_olvaso_szerver` (`test_1moz_1_25`: `tsk_darab`; `test_zsolt_22`: `bdb_magyar`), `teszt_szokartya_egyseges` (`test_leading_geres_nincs_a_mintan`, BDB). E2–E39: E16, E51 (ugyanaz a négy sor) és E56, mint a 0.4 pontban. Nem futott: a teljes lapgen-tesztsor, az archivált normalizáló tesztje, a minőségőr a teljes adaton
- **Név szerint nyitva 48** (26 csere, 19 lexikonhely, 2 angol szórend, 1 angol elírás).
- **A „romlott hely 0” a mai cikkhez mér, nem a mai olvasóhoz.** Ahol a cikk szabálya ma is rossz rövid jelentést adna, a mérés egyezést lát, pedig az olvasóban a rossz szöveg a beírással jelenne meg. Három ilyen fej címkét kapott a 18. foltban, a forrás szó szerinti részletét, tanúval:
  - G0290 (ἀμπελών, „a vineyard”): „Luk” helyett „szőlő”. A szócikk a szőlőskertről szól, nem a gyümölcsről; a magyar szócikk szava is „szőlő”.
  - G0027 (ἀγαπητός, „beloved, esteemed, dear, favorite”): „ezért ezzel a jelzővel nagyon gyakran illetik őket gyengéd…” helyett „szeretett”.
  - G0016 (ἀγαθοποιΐα, „a course of right action, well-doing”): „ha itt L Tr széljegyzete szerint olvasunk” helyett „jócselekvés”.
- **A három címke ellenőrzése:** az olvasó Thayer-kártyája mind az 5426 szócikkre, a 18. folt előző és mostani címketáblájával, a mai és a lista szerint szimulált magyar szövegen: mindkettőn pontosan ez a három szócikk változik. A 18 folt az index-próbán sorban felmegy. A cserelista és a szabálykód nem változott; a fenti próbabeírás és a tesztsor a három címke előtti, teljes futás nem ismétlődött. `scope=5426 Thayer-szócikk, 3099 magyar csere szimulálva | forras=eldobható klón, folt/18_fej_cimke.patch, irhato_csereterv.tsv | ts=2026-12-26`
- **Ismert, a kiadás utánra:** a G0018 (latin idézet) és a G0026 (előfordulási mondat) rövid jelentése ugyanilyen; címkét most nem kapott.


`scope=3371 soros lista, eldobható klón a VPS-en (~/wt-ki23-4-kor4/kor5), alap: a gyűjtőág 894f6db08 feje | forras=naplok/BEOLVASZTAS/thayer/irhato_csereterv.tsv (sha256 3b1e8b9a43f982bc81df1e76cb667b095bb344b4a0b0f247fdd4d4063c368968), folt/elotte/15, folt/01–17, a kor5 log mappája | ts=2026-12-26`

Alap: a szerkesztő, 2026-12-25: „Mind a 4”, „Holnap 10 kor már indulhat több párhuzamos”; a döntés a kapitányé. Adattábla az ágon nem változott.

### 0.1 A lista
- **Két közvetlen csere** a mai cellából (`KOZVETLEN_CSERE` a `valtozaslista.py`-ban), tanúval és `cella_hash`-sel: G1188 sz2 „יָשַׁב פְּ לִימִין” → „יָשַׁב לִימִין פְּ” (TAHOT, 1Kir 2:19: „וַתֵּשֶׁב לִימִינוֹ”), G4750 sz3 „אֶל־פֶּה פֶּה דִּבֶּר” → „פֶּה אֶל־פֶּה דִּבֶּר” (TAHOT, 4Móz 12:8: „פֶּה אֶל־פֶּה אֲדַבֶּר”). Ok: a vak ítélő a normalizáló előtorzított köztes alakját kapta. A köztes és a ráépülő sor `helyettesitett`; az `elutasitott_cserek.tsv` két sora már csak a köztes alakot tiltja. A két sor az `EGYEB_ZART` listára került (19 → 21; a 15. folttal 30).
- **G1105 sz2:** a mai szöveg marad; a `THAYER-SZORA` számláló név szerinti kivétele (`SZORA_KIVETEL`), a minta nem lazult.
- **Az angol cella** (G1188 sz2, G4750 sz3) hasonló szórendje: két `angol_szorend` sor a nyitott listán, csere nincs.
- Darabszám: 3371, ebből átemelt 1075, származtatott 313, változott cella 2505. Név szerint nyitva 91 (`nyitott_nev_szerint.tsv`: 69 csere, 19 lexikonhely, 2 angol szórend, 1 angol elírás).

### 0.2 A foltok a 894f6db08 fejen
A 10. és a 16. folt újrakészült; a 01., 08., 10. és 16. foltból a `TERKEP.md` rész kimaradt (a lépések közt `python eszkozok/lapgen_terkep.py --ir`, commit). Ezen túl: a 15. folt az `EGYEB_ZART` miatt, a 02. folt mind a 708 Thayer-javítósort kiveszi (a három korábban bent hagyottat is) és a `teszt_szotar_javitas.py` várt listája üres, a 13. folt számlálói (`THAYER-FORRAS-OCR` 4, `THAYER-SZORA` 0, `kesz`), a 14. folt számlálótesztje (hat nyitott hely helyett négy). A teljes sorrendben mind felmegy.

### 0.3 Próbabeírás
- 3371 csere, 0 elutasított; utómérés archívummal és nélküle `RENDBEN`; `hu_illeszt.py` `numstat` 1 1; `kapu_versszam.py` rendben; `forras_javit.py --ellenoriz` rendben; `ellenoriz.py` 0 sértés.
- Kivett javítósorok: 723 (708 + 15), megvan 570, átírva 152, döntés 1 (G1105 sz2), hiányzik 0. A három hely név szerint: G1188 sz2 és G4750 sz3 „átírva” (közvetlen csere), G1105 sz2 „döntés”. Bent maradt Thayer-javítósor: 0.
- Négy szám: angol 517/656, magyar 3273/3273, cikk (lap nélkül) 3195/3242, olvasó 3232/3371.
- Olvasói összevetés: romlott hely 0.
- Minőségőr, a Thayer része a 894f6db08-hoz: M1, M2, M5 OK; M3 (arány, a 15 beszúrás) és M4 (nincs `vak_thayer.tsv`) sérül, mint a korábbi körben.

### 0.4 E2–E39
Bukik: E16 (a PR-cím „[ELLENŐRZŐ]” előtagot kíván), E51 négy sora (`THAYER-FORRAS-OCR`, `THAYER-NEVALAK-ANGOL`, `THAYER-IDEZOJEL-ANGOL` elavult mérés, `THAYER-TSV-SZOVEGVESZTES` mérés nélkül; az utolsó lista után egyszer mérendő), E56 (lapmérés elavult). Az alaphoz mérve ezek a beírás következményei; a korábbi E5 és a `THAYER-SZORA` E51-sora megszűnt.

### 0.5 Tesztek
- **Zöld a beírt fán:** `teszt_beolvaszto` (136 teszt, 0 hiba), `teszt_folt_szamlalo`, `teszt_szotar_javitas`, `teszt_idezes`, `teszt_kartya`, `teszt_szerkezet`, `teszt_nyersjel_meres`, `teszt_hibaok_szamlalo`, `teszt_minoseg`, `teszt_folt_kapu`, `teszt_ellenoriz_13`, `bdb_jelolt` és `thayer_jelolt` tesztek (a `teszt_lanc` kivételével), `teszt_thayer_versszam`, `teszt_thayer_hianyjel`, `teszt_thayer_hivatkozas`, `teszt_kivett_javitosorok`.
- **Bukik, az alapon ugyanígy:** `teszt_adatmero` (14 bukás, név szerint azonos), `teszt_elszamolas` (4 hibasor azonos), `thayer_jelolt/teszt_lanc`, `lapgen/teszt_bemenet`, `teszt_thayer_api_koteg` közös 2 bukása és 1 hibája.
- **Bukik, az alapon nem:** `teszt_thayer_api_koteg.py` `test_visszabontas_es_kapuk_strongonkent` és `test_b_javito_visszabontas_es_kapuzas_strongonkent`: a valódi G1944 sz2 cellából épített hamis válasz a jóváhagyott „(Bölcs 3:12 (3:13); 14:8;” alakkal kevesebb könyvnevet tartalmaz, mint a forrás, a `11_konyvek` kapu `javitando`-t ad. Ez nem a két új csere következménye (a G1944 sor a 3369-es listán is benne volt), de a korábbi körben ez a teszt nem futott. Nincs javítva: a teszt igazítása vagy a sor a kapitányé.

**A bukó esetek névsora** (`scope=beírt fán és az alapon | forras=VPS ~/wt-ki23-4-kor4/kor5/log | ts=2026-12-26`):
- `teszt_thayer_api_koteg`, az alapon is: `test_modellnev_a_valaszbol` (hiba), `test_kapuz_rogzit_azonos_a_meglevo_sorokkal`, `test_rogzit_a_tobbi_sort_bajtra_megtartja`; csak a beírt fán: `test_visszabontas_es_kapuk_strongonkent`, `test_b_javito_visszabontas_es_kapuzas_strongonkent`.
- `thayer_jelolt/teszt_lanc`: `test_ellenoriz`. `lapgen/teszt_bemenet`: `test_a_mai_pillanatkepek_atmennek`.
- `teszt_adatmero` (14, a naplóban mind kétszer): „BDB-VERSHIV: elavult cella_hash → ELAVULT, 3-as kilépés, nincs ÉRTÉK (rc 3)”; „BDB-VERSHIV: mind a 2 kézi nem_hiba sor a mérésben”; „BDB-VERSHIV: ÉRTÉK = hiba + szabály-jelöltek”; „BDB-VERSHIV: árva nem_hiba sor → ELAVULT”; „L12-BETUCSERE: elavult cella_hash → ELAVULT, 3-as kilépés, nincs ÉRTÉK (rc 3)”; „L12-BETUCSERE: mind a 15 kézi nem_hiba sor a mérésben”; „L12-BETUCSERE: ÉRTÉK = hiba + szabály-jelöltek”; „L12-BETUCSERE: árva nem_hiba sor → ELAVULT”; „L12: Zsolt 118:12 `בְּאֵשׁ` a szabály találata”; „L12: a H0374 `אושׁ` nem_hiba”; „VERSHIV: a három ismert hely egyszer számít”; „a hibaokok.tsv minden oka a regiszterben: ['BDB-IRASJEL-MARADEK', 'VERSSZAM-MT-HIANY']”; „bemenet változott: pontcim hiba egyezik az élő régi számlálóval”; „ellenpróba L12: mind a 16 hely a mérésben”.
- `teszt_elszamolas` (4): „teljesség: 66 hiba” (besorolatlan új jelöltfájlok), „visszaellenőrzés: 1789 eltérés” (`adat/sece_betucsere_itelet.tsv` sorai), `t1_d62` és `t6_azonos`: KeyError `('adat/sece_betucsere_itelet.tsv', 'L6 G0236|שְׁנָא')`.
- Archivált `teszt_thayer_normalizalo`: `test_b78_utan_heber_sorrend`, `test_glossza_futam_nelkuli` (hiba); `test_b78_utan_normalizal`, `test_fej_glossza_es_csak_alak`, `test_fej_glossza_valtozas_kapu`, `test_glossza_nem_valtozik` (G0091 sz9, G4594 sz2, G5611 sz2, G5009 sz4, G4151 sz5).
- E2–E39: E16 (`eszkozok/ellenoriz.py` a diffben, PR-cím), E51 (`THAYER-FORRAS-OCR`, `THAYER-NEVALAK-ANGOL`, `THAYER-IDEZOJEL-ANGOL`, `THAYER-TSV-SZOVEGVESZTES`), E56 (`adat/lap_hibaszam.tsv` F1).

**Kapitányi döntés (2026-12-26):** a listán csak hamis vagy a mainál rosszabb szöveg miatt legyen változás; minden más lelet név szerint nyitott, kiadás utánra. A fenti bukások ennek megfelelően nincsenek javítva.

- Az archivált `archivum/thayer_normalizalo/teszt_thayer_normalizalo.py` a beírt fán bukik (a 01. folt teszi archívumba, nem futtatandó).
- **A beírás előtti listán:** `valtozaslista.py --ellenoriz` 0; `teszt_osz_szamozas`, `lista_feltetelek` zöld.

**Mért lelet:** a 344 szóegyezéses zsoltárátváltásból 339 helyes és 5 eltér (1,5%): 3 javítva, 2 nyitva; a versszám-listán 589 átváltás írható be, 11 sor marad nyitva (34 volt).

**A szövegcserék lelete:** a szerkesztő négy döntése után 3037 magyar és 304 angol csere írható be, 68 marad név szerint nyitva; a beírás után 295 szakasz tér el a mai cikktől, ebből 46-ban azért, mert egy mai javítás kimarad, a többi szándékos javítás.

`scope=F241-KI23.4 előkészítés, másolaton | forras=naplok/BEOLVASZTAS/thayer/{valtozaslista,osz_szamozas,vak_kiertekel}.py (adat: bf3ead404; a gyűjtőág eefb2e1ae fején a Thayer-sorok bájtra azonosak) | ts=2026-12-23`

Adattábla nem változott. A 0. pont rendben: a KI23.9 ága (`5fda403e8`) egyetlen Thayer-sort sem változtat, az `adat/forditasok.tsv`-ben sem.

## 1. A terv számai
| Tétel | Várt | Mért |
|---|---|---|
| angol beszúrás | 15 | 15 |
| kézi javítósor (B78) | 708 | 708 (401 `[ET]`, 151 kiesett igehely, 101 zárójel, 18 héber betű, 37 egyéb) |
| Filemon-hely | 134 | 134, de 1 hamis (4. pont) |
| kiesett igehely | 66 + 85 | 66 + 85 |
| hamis „:1” versszám | 13 + 2 | 13 + 2 |
| téves ókori név + téves idézet a mai cikkben | 8 + 2 | 8 + 2, és 6 új (4. pont) |
| eltérő szakasz | 1932 + 114 | 1932 + 114 = 2046 (1916 más szövegű, 130 a cikkből hiányzik) |
| a mai cserék száma | 3866 | 3866 |

Listán kívüli változás: 0.

## 2. A változáslista (`valtozaslista.tsv`), a döntések után
„Kapun át”: tanúval vagy alaki szabállyal. „Átemelt”: ma élő javítás vagy jóváhagyott szöveg, a szerkesztő döntésével.

| Osztály, magyar | Kapun át | Átemelt | Nyitott |
|---|---|---|---|
| idézőjel | 854 | | 43 (megváltoztatná a glosszát) |
| névalak | 636 | | |
| `[ET]` | 401 | | |
| zárójel-szóköz | 4 | | |
| Filemon | 128 | | 6 (1 hamis, 5-nél a szó nincs mindkét tanúnál) |
| versszám | 13 | | |
| pótlás a jelzőből | 60 | | |
| „[…]” jel | | 91 | |
| árva „>” törlése | | 342 | |
| héber szórend | | 309 | 7 (5 a vak ítélet szerint, 2 függő sor) |
| zárójel (B78) | 10 | 91 | |
| héber betű (B78) | 3 | 15 | |
| egyéb (B78) | | 34 | 3 (G1105, G1188, G4750) |
| kétséges név | | 42 | |
| Platón, *A szofista* | | 4 | |
| **összesen** | **2109** | **928** | **59** |

Angol: 201 kapun át (128 Filemon, 13 versszám, 60 pótlás), 103 átemelt (15 beszúrás, 88 „[…]”), 9 nyitott (6 Filemon, 3 „[…]” egyértelmű pár nélkül). A nyitott sorok: `nyitott_nev_szerint.tsv`.

- **Kieső jelek:** `kieso_jelek.tsv`. **Kieső hivatkozás:** 1 (G1944, „3:12 (… 3:13)” → „3:12–13”), megváltozott 150, új 60 (`kieso_hivatkozasok.tsv`).
- **Elavuló hash:** `elavulo_hash.tsv`; a beszúrások szóköze miatt 13 korábban jó hash is elavul, köztük a G4151 6. szakaszé.
- **Glossza a mai cikkhez képest:** 1 szóváltozás (rövidülés, `glossza_valtozas.tsv`) és 18 csak jelalakbeli eltérés; az utóbbi nem számít változásnak.
- **Eltérő szakasz a mai cikkhez képest: 295** (átfedő okokkal): Filemon 109, „[…]” 82, pótlás 53, hamis hely javítva 16, versszám 13; kimaradó mai javítás 46 (idézőjel 34, héber szórend 7, egyéb 3, név 1, Filemon 1).

## 3. Vak minta (hat Opus-ítélő, `vak/`; az osztályt és a gépi választ nem látták)
| Csoport | Minta | Az új a jobb |
|---|---|---|
| Filemon, magyar, **teljes sokaság** | 134 | 133 (99,2%) |
| héber szórend, **teljes sokaság** | 316 | 311 (98,4%) |
| `[ET]`, árva „>”, zárójel (B78), „[…]”, pótlás | 50–50 | 100% |
| héber betű 18, versszám 13, beszúrás 15, zárójel-szóköz 4 | mind | 100% |
| kétséges név | 43 | 42 (1: Platón *Szophista*) |
| névalak | 50 | 47; 3 „egyforma” (Aelianus/Ailianosz), hibás 0 |
| idézőjel | 50 | 46; 2 „egyforma”, 2-nél a szomszéd idézet párja régi jelben marad |
| egyéb (B78) | 37 | 34; G1188 és G1105 rossz csere, G4750 mindkét alakja hibás |

- **A régi alak hibás-e:** az idézőjelnél 46-ból csak 11, a névalaknál 47-ből 20 esetben: ezek egységesítések, nem hibajavítások.
- **A 66 jelző-javaslat:** 60 igazolt, 6 nem dönthető el, hamis 0. Fajtánként: görög kifejezés után 18/18, puszta hivatkozás után 12/13, megjegyzés után 30/35. A kapitány döntése szerint a 60 igazolt írható (6. pont, 5.).
- **Korlát:** két ítélő fájllistát kért a `vak/` mappáról (neveket látott, tartalmat nem). A nyomtatott Thayert senki nem látta. A pótlásnál a minta a régi („, ;”) alakhoz mér, ezért a pótlás helyességét csak a 66-os ítélet igazolja.

## 4. Új leletek
1. **Hamis Filemon:** G1487, 55. szakasz: a szöveg az εἴτε-ről szól (Fil 1:18), a tábla Filemonnak veszi, mert a címszó (εἰ) ott is áll. A tanúkapu ezt átengedte; a listában most nyitott. A hiba az `adat/thayer_vers_jelentes.tsv`-ben ma is él.
2. **Platón *A szofista* helyett Szophoklész:** G0823, G1243, G1365, G1624. Az LSJ mind a négy lapszámot „Pl. Sph.”-ként adja. Az angol forrásban is „Sophocles” áll. A mai cikk is így írja.
3. **Még két hamis hely a mai normalizálóból:** G5288 (modern műcím: „Index graecit. Demosthenes”), G4264 („Szophoklész-tól”).
4. **A 15 beszúrás szövege összetapadt** („πρωιearly”, „νοι1Co”); a listában 14 szóközt kapott. A görög szó vége csonka marad (πρωΐ, νοΐ), és néhol írásjel is hiányzik (pl. G0575, G0846): külön tétel.
5. **Maradó hibák jó csere mellett** (12 héber pontozás vagy betű, pl. Zsolt 33:20 הכה → חכה): a `valasz_4.tsv`, `valasz_5.tsv` `jobb_hibatlan=nem` sorai.

## 5. A Thayer ószövetségi versszámozása (csak mérés)
- **5719 ószövetségi hivatkozás; 952 áll olyan versen, ahol a számozások eltérnek.** Ezekből 422 a Septuaginta számát adja, 197 nem dönthető el, a többi héber, angol vagy egybeeső szám.
- **Eltérés a Károlitól:** 485 biztos, 164 kétes. Jelöletlen: 470 biztos és 164 kétes.
- **Az olvasó ma 477 helyen másik versre visz** (476 biztos). Példa: G5207 „Zsolt 28:1” a 28. zsoltárra mutat, a Thayer a Károli 29:1-et idézi. További 192 helyen a cél nem dönthető el.
- **Az ok:** a `vers_jelentes.py` a Thayer számát átváltás nélkül veszi Károli-számnak.
- **Második olvasóhiba:** a „, 3Móz 13:17” 3-asát a `blokkok.py:2478` folytatásversnek olvassa, és a következő hivatkozást elnyeli: 556 hely az egész Thayerben, ebből 147 ószövetségi. Egysoros javítással 555 visszajön.
- **Küszöbös cikkek:** látszó eltérő szám: HAMART-001 1 (G5356, Zsolt 102:4 → 103:4), ANTROP-001 2 (G4151, Zsolt 50:13 → 51:13, 105:33 → 106:33), ISTENTISZT-001 0 biztos, 3 kétes (G1941, Zsolt 3:2, 6:2, 7:2); ALVIL-001 0; a két TEREMT-cikkben nincs Thayer-szócikk. Rossz versre kötött példahely: 0.
- **Átváltás a D80 mintájára:** megoldható, a Thayer szövege nem változik. 551 `karoli_vers` változna: 485 biztos, 66 a zsoltárszabályból (Zsolt 10–146 Septuaginta-számozású: 316/321 = 98,4%, de csak a zárójeles kettős számok nélkül; velük 93,4%). A 192 kétes olvasói helyből 69 dől el, 123 kétes marad; a Jeremiás-szabály 80,6%, ezért nem használható.
- **Minta a zsoltárokon kívül:** 136 biztos téves helyből 40, mind jó (egy olvasó, nem vak). A kapitány 9 zsoltárhelye és a gazda 8 vegyes helye szintén jó.
- **Átvezetve a vak olvasatok szerint** (`osz_szamozas_atvaltas.tsv`, 707 sor): 589 átváltás (403 zsoltár, 186 más könyv), 101 marad, 6 link nélkül, 11 név szerint nyitva (3 zsoltár, 8 más könyv). Részletek: 5a, 5b. A HAMART-001-ben: „Zsolt 103:4 (Septuaginta-számozás: 102:4)”; az ISTENTISZT-001 három helye egyezik a Károlival, nem változik.
- **Hova való:** a KI23.4-be. Ott írható a `thayer_vers_jelentes.tsv`, a `thayer_jelolt/`, a `lapgen/` és az `olvaso_szerver/`; a KI23.7 az első kettőt nem írhatja.

## 5a. A versszám-lista első vak olvasása (2026-12-23; a 34 nyitott sor további sorsa: 5b)
`scope=340 listasor, három friss Opus-olvasó (114+114+112) | forras=vak/versszam_{feladat,valasz}_1..3.tsv, versszam_kulcs.tsv, versszam_elso98.tsv; értékelő: vak_versszam_ertekel.py → vak/versszam_itelet.tsv | ts=2026-12-23`

| Csoport | Sor | Átváltás | Marad | Nincs link | Nyitott |
|---|---|---|---|---|---|
| más könyv, jónak talált | 140 | 140 | | | |
| más könyv, a Tervező javítása (Dán 4:23, Jób 40:22, Sof 1:18) | 3 | 1 | 2 | | |
| más könyv, kétes | 89 | 38 | 40 | 3 | 8 |
| más könyv, „változatlan” | 27 | 3 | 19 | | 5 |
| zsoltár, csak könyvszabályon | 68 | 44 | 4 | | 20 |
| zsoltár, egyetlen jelölt | 4 | | 3 | | 1 |
| zsoltár, kétes | 9 | 7 | 2 | | |
| **összesen** | **340** | **233** | **70** | **3** | **34** |

- **A 140 jónak talált sorban a vak olvasó 0 hibát talált.** A Tervező mind a hat javítását a vak olvasó is ugyanígy ítélte.
- **A zsoltárok könyvszabálya nem megbízható:** a 68 sorból 20-at a vak olvasó másként ítélt (8-nál a mai szám a jó, 10-nél másik vers, 2 hely a Salamon zsoltáraira utal). A szabály 98,4%-a a szóegyezéses sorokon jött ki; a maradékon, ahol a szó nem segít, 48/68. Ezért sem ez, sem az „egyetlen jelölt” nem ad többé „biztos”-t.
- **Az első ítélet:** a 98 kétes sornál a gazda olvasata, a vak válaszok soronkénti megnézése előtt rögzítve (külön commit), de az olvasók zárójelentésének ismeretében, ezért nem teljesen független. Egyezik 90/98.
- **A nyitott 34 sor** mai száma és linkje nem változik; a vak olvasó javaslata a `megjegyzes` mezőben áll.
- **Az első körben kimaradt** a szóegyezéssel eldöntött 344 zsoltárátváltás; ezt az 5b pótolja. Más könyvben ugyanez a módszer 141 sorból 1-et rontott el (Dán 4:23; a Sof 1:18 üres átváltás volt).
- **Korlát:** a régi Septuaginta-kiadások, Aquila, Symmachos, a Complutensis és az Aldina szövege nincs a repóban; ott a tartalom döntött.
- **Kapu:** `kapu_versszam.py`: másolaton 595 `karoli_vers` változik (az első kör után 580), a második futás 0; a 11 próbasértést (köztük a Dán 4:23 és a „Jer 33:8 (Jer 26:8)”) mind elkapja.
- **A kiírás alakja** (`kiiras_minta.tsv`; eldöntve, 6. pont 13–14.): a héber, a görög és az angol szám azonos 50 helyen (a korábbi 43-ból 42 maradt, a Jób 40:22 kiesett; 8 új a kétesekből); a Károli-szám már ott áll 26 helyen (a Tervező 23-at írt, az újraszámolás a 143 sorból 22-t ad, a különbség valószínűleg az önmagával egyező Sof 1:18; 4 új).

## 5b. A második vak kör (2026-12-23)
`scope=344 szóegyezéses zsoltársor + 26 nyitott sor + 5 eltérő sor, öt friss Opus-olvasó (115+115+114, 26, 5) | forras=vak/versszam2_{feladat,kulcs,valasz}_*; feladatlap: vak_versszam2.py; értékelő: vak_versszam_ertekel.py → vak/versszam_itelet.tsv | ts=2026-12-23`

| Csoport | Sor | A lista helyes | Két olvasó szerint más | Nyitott |
|---|---|---|---|---|
| szóegyezéses zsoltárátváltás | 344 | 339 | 3 | 2 |
| nyitott, gépi szabály ↔ első vak olvasó | 26 | 0 | 25 | 1 |

- **Hibaarány a 344-ben: 5 eltérés (1,5%)**, ebből 3 másik vers (0,9%), 2-nél az olvasó nem tudott dönteni.
- **A 3 téves átváltás** egy-egy verssel csúszott el, mert a szó a szomszéd versben is áll; a második olvasó mindhármat ugyanígy ítélte, a lista javítva: G4172:21 → Zsolt 48:3, G1813:10 → Zsolt 109:14, G1909:464 → Zsolt 69:28.
- **A 2 új nyitott sor:** G3053:5 (Zsolt 33:10 és 33:11 egyformán illik, mindkét olvasó szerint), G2288:80 (Zsolt 18:5 vagy 18:6; az első olvasó nem döntött, a második a 18:6-ot adta, csak valószínűként). Eddig átváltásként álltak a listán, most nem írnak.
- **A 26-ból 25 eldőlt**, mind az első vak olvasó ítélete szerint, a gépi szabály egyszer sem kapott igazat: 14 átváltás, 8 marad, 3 link nélkül (G5547:16 és G5547:17 a Salamon zsoltáraira, G0810:5 a Makkabeusok könyvére utal). Nyitva: G0214:2 (Zsolt 66:1 vagy más hely).
- **Nyitott sor összesen: 11** (34 volt): G0214:2, G2288:80, G3053:5, és a 8 kétes: G0646:7, G0808:4, G2474:2, G2523:49, G2744:28, G2777:1, G2777:2, G3023:11.
- **A feladatlap:** az olvasó a szócikk részletét és betűvel jelölt, véletlen sorrendű verseket látott (Károli, görög; héber csak ott, ahol a részletben héber szó áll). A jelöltek közt ott vannak a szomszéd versek is. A Thayer száma, a zárójeles második szám és a versek száma nem látszott.
- **Korlát:** egy szócikk sorai egymás után állnak, ezért a szomszéd sor részlete néhol kiírta a másutt letakart számot (az olvasó jelezte; ítéletet nem erre alapozott). A jelöltek verseinek száma akkor sem látszott. Az „egyik sem” csak a felkínált versekre szól; a 3 link nélküli sornál az indok maga nevezi meg a nem bibliai könyvet.

## 6. Döntések
**A szerkesztő, 2026-12-23:**
1. Maradhat a Thayer kb. 850 élő javítása két független forrás nélkül is? „Igen, maradjanak”; „maradjanak”. A rossznak vagy eldönthetetlennek ítélt sor nyitva marad.
2. Jó-e a hiányjel mondata? „Igen, jó így”. A mondat szó szerint, a szócikk végén egyszer: „A […] helyen a forrásszövegből kiesett egy igehely.” (91 hely, 114 jel, 72 szócikk: `jel_magyarazat.tsv`.)
3. Javítsuk a kiadás előtt a Thayer zsoltárszámait is? „Igen, javítsuk”. A cikk a Károli-számot írja, mellette a Septuagintáét; kétes helyen nincs átváltás és nincs link.
4. Átírhatjuk a négy téves „Szophoklész”-t Platón *A szofista* című művére? „Igen, írjátok át”. Csak G0823, G1243, G1365, G1624; az angol szöveg marad.

**A kapitány, 2026-12-23 (local_98f69cea):**

5. A 60 igazolt pótlás írható, a 6 eldönthetetlen „[…]” jelet kap.
6. A glosszát megváltoztató 43 idézőjelcsere kimarad; a jelalak-eltérés nem változás.
7. Az elnyelt hivatkozás a KI23.4-ben javul, külön commitban, saját teszttel, a beíráskor.
8. A két hamis versszám (G2007, G2409) nyitva marad.

9. **A szerkesztő, 2026-12-23**, a zsoltárokon kívüli versszámokra: „Mehet”, erre: „Javítsák-e most a zsoltárokon kívüli versszámokat is, a Tervező feltételeivel?”. A feltételek: `naplok/THAYER_143_VERSSZAM_tervezo.md`; átvezetve (5a).
10. **A kapitány (local_15dd5c79):** a csak könyvszabályon álló 68 zsoltársor is menjen a vak olvasó elé; eltérő ítéletnél a sor név szerint nyitva marad, jó mai linket nem veszünk le.

**A kapitány, 2026-12-23 (local_e099560d; alap: F241-D84 5., „a kétes helyeket második olvasó nézi”):**

11. A szóegyezéssel átváltott 344 zsoltársort mind vak olvasó olvassa végig, nem mintán. Ahol az olvasó eltér, második friss olvasó dönt; két egyező ítélet elfogadva.
12. A 34 nyitott sorból abban a 26-ban, ahol csak a gépi szabály áll szemben a vak olvasóval, második friss vak olvasó is ítél; egyezésnél elfogadva, különben a sor név szerint nyitva marad. A 8 kétes sor nyitva marad.

**A kiírás alakja, 2026-12-23** (`kiiras_minta.tsv`):

13. **A minta, a szerkesztő:** „Mehet”, erre: „Jó így az 50 helyen a »Préd 9:3 (a Thayernél: 9:1)« forma, vagy más szöveget szeretnél?”. A „Septuaginta-számozás” felirat csak ott marad, ahol a szám tényleg a Septuagintáé. Az új ítéletek után is 50 hely; a lista `cikk_alak` mezője is ezt az alakot hordozza.
14. **B minta, a kapitány (D84 3. alapján):** ahol a Károli-szám már ott áll, a hely egyszer íródik ki, a Károli-szám elöl, pl. „2Móz 39:13 (Septuaginta-számozás: 36:20)”; a Thayer második zárójeles száma a cikkben nem ismétlődik, a szótár szövege nem változik. Az új ítéletek után is 26 hely: 25 tisztán összevonható (a teljes mondatrész a `mondatresz_uj` oszlopban), 1 név szerint nyitva: G3886:9 (a „27:43” nem önálló sor a táblában).

**A gazda technikai döntése:** ahol a zárójeles második szám nem a célversre visz (G1577, G2298, G4679, G5428), az első szám a mérvadó, a második nem kap linket.

## 7. Nyitott tételek a beírás előtt (2026-12-25)

Nyitott kérdés: nincs

Minden maradék név szerinti nyitott tétel:

- **ANTROP-001, három hely** (kiadás utánra): G4151 sz6 (a nyers lexikonból egy vessző hiányzik), G4151 sz13 és G4152 sz7 (üres zárójel, a nyers forrásban is üres).
- **HAMART-001, G2671 sz2:** az angol szakasz „Verfiuchung” elírása (`nyitott_nev_szerint.tsv`, `ang-01`).
- **G2882 sz2 és G2899 sz2:** a kiesett elem (146 B.C.; „Hem of Garment”) mindkét nyelvben hiányzik, az angolban a „, ;” marad; a magyar a mai javítást átvette (3369 csere).
- **G1105 sz2, G1188 sz2, G4750 sz3:** lezárva a 0. pontban (két közvetlen csere; a G1105 a mai szöveggel marad).
- **E51:** a teljes `push_elott.py` és az E2–E39 a beírt állapoton emiatt bukik (számláló-mérések); az E5 és a `teszt_nyersjel_meres.py` javítva.
- **Öt számláló (E51):** újramérés egyszer, az utolsó lista után (szál jelentése, 3/b 8/b).
- **A minőségőr új alapja:** a `rogzit` szűkítése külön PR (3/b 8. lépés).
- **A 10. és a 16. folt** újrakészült a 894f6db08 fejre (0.2).
- **E56 és E16:** a lapok hibamérése a beírás után elavult; a PR-cím „[ELLENŐRZŐ]” előtagot kíván.
- **Nyolc elszámolás-sor `nem_merheto`** (névsor a szál jelentésének 5. pontjában).

A beírt állapot `teszt_adatmero.py` és `teszt_elszamolas.py` eredménye a 17. folttal azonos az alappal.
