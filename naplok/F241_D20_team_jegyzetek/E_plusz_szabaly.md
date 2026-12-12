# „Csak szabállyal” lépés előkészítése: a vers–jelentéspont hozzárendelés a láncban (olvasói felmérés, 2026-12-12)

*Proveniencia: scope=vers–jelentéspont hozzárendelés helye, a három szabály beavatkozási pontja, a két nyelvtani lista összevetése | forras=`naplok/PLUSZ_FELMERES_HEBER_GOROG_2026-12-06.md`, `naplok/PLUSZ_ADATBLOKK_FELMERES_2026-12-06.md`, `naplok/plusz_felmeres_2026-12-06/plusz_meres.py`, `plusz_meres2.py`, `adat/grammatikai_strongok.tsv`, `adat/lapgen_bemenetek.tsv`, `adat/SEMA.md` 2.7/2.29/2.35, `eszkozok/olvaso_szerver/{blokkok,lekerdezesek}.py`, `eszkozok/thayer_jelolt/vers_jelentes.py`, `eszkozok/lapgen/bemenet/{gerinc,kartya}.py`, `konkordancia/TAHOT_kivonat.tsv`; saját újramérés: scratchpad `lista_meres.py`, `szabaly_becsles.py`, `wayhi.py`, `plusz_meres_wt.py`, `plusz_meres2_wt.py` (csak olvasnak, `split('\t')`) | ts=2026-12-12 | worktree f241-d20-thayer-bdb-9b0c2c @ d8abf2271 | modell=claude-sonnet-5-5. Repó nem módosult, fizetős API nem futott.*

## 0. Mért lelet, számmal

1. A 49,8% / 47,5% és a „csak szabállyal” 64,1% / 84,8% a mai munkafán **visszajön** (ÓSZ 143 060 / 287 485 = 49,8%; funkciószó-szám 46 506 H és 63 999 G; 57,2% / 71,8% a tartalmas szavakon).
2. A 64,1% / 84,8% **csak a nyelvtani szavak szabályát** tartalmazza (H1 / G1). A „Seregek Ura” és az „és lőn” szabály **nincs benne**. Becsült tetejük (TAHOT-tokenszám, nem pont-besorolás): YHWH 6 528 token, ebből „YHWH + Cebáót” (a következő két tokenen belül H6635) **266**; „angyal” (H4397 az előző két tokenen belül) **58**; wayhî (vav-előtag + H1961 `יהי`) **818**, wayyihyû 119. Együtt legfeljebb kb. +1000–1200 token = **kb. +0,4 százalékpont** a 287 485-ből (a közelítő arányt tekintve is kicsi), nem a 15 pontos ugrás. A két szabály értéke a kirakat-minőség (a leggyakoribb félrevezető pontok eltűnnek), nem a lefedési szám.
3. A „közelítő” **nincs jelölve az adatban**: mérési osztály (nem idézett + többpontos szócikk). Az olvasó ma ilyenkor nem ad pontot: „A BDB ezt a verset nem idézi; jelentéspontot idézet nélkül nem jelölünk.” (`eszkozok/olvaso_szerver/konfig/feliratok.tsv:15`; Thayer: `:66`). A felmérés 3. pontjának „az olvasó a szócikk első pontját vagy a teljes szócikket adja” mondata ezzel **nem egyezik a mai kóddal** (DT914: csak a biztos besorolás jelölt, `blokkok.py:1648–1651`). Tisztázandó, de a lépés szempontjából kedvező: nincs mit „leváltani”, csak új, külön jelölt réteget kell hozzáadni.

## 1. Hol él ma a vers–jelentéspont hozzárendelés

A hozzárendelés nem szó-előfordulásra, hanem **(Strong, Károli-vers)** párra szól, és kizárólag a szótár saját igehely-idézeteiből jön (a szótár idézi ezt a verset ezen jelentéspont alatt). Nincs szóelőfordulás-szintű (token) hozzárendelés a repóban.

| Réteg | Fájl:sor | Mit csinál |
|---|---|---|
| Adat (héber) | `adat/bdb_vers_jelentes.tsv` (generált; `adat/SEMA.md:1348` 2.29) | BDB igehely-hivatkozás → jelentéspont (`utvonal`, `szakasz`, `karoli_vers`, `csoport`, `bizonyossag`, `szurt`, `okkod`) |
| Adat (görög) | `adat/thayer_vers_jelentes.tsv` (generált; `adat/SEMA.md:1569` 2.35) | Thayer hivatkozás → jelentéspont (`szakasz`, `utvonal`, `karoli_vers`) |
| Előállító | `eszkozok/olvaso_szerver/bdb_vers_jelentes.py:46` (`KI`), fejlécírás `:753`; `eszkozok/thayer_jelolt/vers_jelentes.py:1` | BDB-szeletelő + `bdb_szelet.py`; Thayer `bont.py` szerkezete; azonos bemenettel bájtra azonos (`--ellenoriz`) |
| Fogyasztó: olvasó-szerver | `eszkozok/olvaso_szerver/lekerdezesek.py:753` (`bdb_vers_jelentes`), `:1127` (`thayer_vers_pontok`); `blokkok.py:1627` (`vj_sorok`), `:1648–1686` (`_besorolt`, `_ebben_html`: „A BDB besorolása”), `:2076–2077` (`VersJelolo`), `:2411`, `:2532–2545` (Thayer doboza) | a szókártya „A BDB / Thayer besorolása” doboza; DT914: csak a biztos sor jelölt |
| Fogyasztó: lapgen | `eszkozok/lapgen/bemenet/gerinc.py:784` (`b19_bdb_vers_jelentes`), `:829` (`b21_thayer_vers_jelentes`), `:699` (`thayer_vers_sorok`); `bemenet/kartya.py:717`; `szamitas/szotari_gerinc.py:67`; bemenet-lista `adat/lapgen_bemenetek.tsv` B19 (23. sor), B21 (24. sor) | a lap szókártyái és a szótári gerinc |
| Régi generátor | `eszkozok/lexikon_general.py:3133`, `:3138`, `:8787` | `BDB_VERS_JELENTES_FAJL`, `THAYER_VERS_JELENTES_FAJL`; a régi út, a lapgen váltja |
| Adatbázis | `eszkozok/olvaso_szerver/manifest_pardes_db.tsv:12`, `:81` | a két tábla a pardes.db-ben |

**Következmény a lépésre:** a mai táblák „a szótár idézi” bizonyítékot hordoznak. Szabálysorokat beléjük tenni **tilos és káros**: ez keverné a bizonyítékfajtát, megváltoztatná a B19/B21 hash-t (lapgen-bemenet), és a generátorok „bájtra azonos” kapuját törné.

## 2. A három szabály helye a láncban

**Javaslat: új, generált adattábla + önálló szkript, a meglévő táblák és a lapgen érintetlenül.**

- Új tábla, pl. `adat/vers_szabaly_pont.tsv` (SEMA új szakasz; a SEMA-szakasz és a CI-lista (E-kapuk) a szokásos). Kulcs: `(nyelv, strong, karoli_vers, token_sorszam)`; oszlopok: `szabaly` (`nyelvtani` / `yhwh_fordulat` / `wayhi` / `ben_szerkezet`), `szerep_vagy_pont` (a nyelvtani szónál kategória + rövid glossza; a többinél a `bdb_szakaszok.tsv` / `thayer_szakaszok.tsv` `strong` + `sorszam` hivatkozása), `bizonyossag` (`szabaly`, **nem** „ellenőrizve”), `proveniencia` (`scope=… | forras=… | ts=…`; ha nem lekérdezésből: `manual`, CLAUDE.md 1. szabály).
- Előállító szkript (új, `eszkozok/olvaso_szerver/` alatt vagy külön `eszkozok/vers_szabaly/`): bemenet TAHOT/TAGNT kivonat + `bdb_szakaszok.tsv` + a **szabálylista (kézi, tételes, szerkesztői döntésű)**; kimenet bájtra azonos, `--ellenoriz` mód, `split('\t')`.
- Fogyasztó: **olvasó-szerver** (`lekerdezesek.py` új lekérdezés, `blokkok.py:1648–1686` és `:2532–2545` mellé a „szabály szerinti szerep” külön felirattal; `feliratok.tsv` új sorok; `sqlite_epit` + `manifest_pardes_db.tsv` új tábla). Ez az `eszkozok/olvaso_szerver/` (OLVASO-GYORS sáv), nem a lapgen.
- **`eszkozok/lapgen/`**: nem kell módosítani. A lapgen csak az `adat/lapgen_bemenetek.tsv`-ben felsorolt táblákat olvassa; az új tábla nem szerepel benne, így kimenete és hash-e nem változik. **Kiadott lapokat (`lexikon/`, `tematikus_lezart/`) nem érint**, amíg a lapgen nem veszi be bemenetként (az a külön, szerkesztői döntésű lépés).
- **Óvatosság a nyelvtani listánál:** `adat/grammatikai_strongok.tsv` **lapgen-bemenet** (B69, 46. sor), és az olvasó `szo.nyelvtani` blokkja, a Bibliák-nézet is használja (`blokkok.py:683`, `:1641`, `bibliak.py:114–134`). **Nem bővítendő/módosítható** a lépéshez: a lapgen hash-e és a szókártyák változnának. A vers-nézet funkciószó-listája külön fájl legyen (vagy az új tábla `nyelvtani` szabályának tételes listája).
- Az `ellenoriz.py`-ben (és a `lapgen_bemenetek` kapuban) ellenőrizendő, hogy az új `adat/` fájl felvétele nem kér-e bejegyzést; nem vizsgáltam.

A három szabály külön-külön:
1. **Nyelvtani szavak**: szerep (névelő, tárgyjelölő, elöljáró, kötőszó, névmás, tagadószó …) + rövid glossza. A `rovid_jelentes` és `kategoria` oszlop a `grammatikai_strongok.tsv`-ben már megvan az 52 Strongra, a többinél kell. Ez a lépés számban a legnagyobb (H +14,3 pp, G +37,3 pp a mai mérce szerint).
2. **YHWH-fordulatok**: a H3068 19 pontja jórészt fordulat; a szabály a szomszéd szóra (H6635, H4397, H0136 szomszédság: 6 token) kapcsol pontot. Szerkesztői/szakértői tételes lista kell a pontokhoz (`bdb_szakaszok.tsv` H3068 `utvonal`ai); ~270–330 token, a közelítő 6 142 token 5%-a.
3. **wayhî „és lőn”**: vav + H1961 `יהי` (818) + `יהיו` (119); a H1961 BDB-pontjai közül a „happen, come to pass” pont. TAHOT-ban az előtag külön token (H9xxx), a szabály a két token együttállására épül. Kb. 0,3 pp.
4. **bēn-szerkezetek** (részben): H1121 4 943 token; „X fia”, „Izrael fiai” névvel/bn-yiśrāʾēl; a határ szerkesztői (CLAUDE.md: a motívum/jelentés határát a szerkesztő húzza).

## 3. A két nyelvtani lista összevetése (döntéshez)

Két különböző dolog, nem egymás részhalmaza:
- **Mérő lista** (`plusz_meres2.py:85–86`, `HFUNK` 16, `GFUNK` 28): a „vers-nézetben nem pontot, hanem szerepet kap” szavak; javaslat, szerkesztői döntés kell (a felmérés 2.2 pontja).
- **Adat-tábla** (`adat/grammatikai_strongok.tsv`, SEMA 2.7): 126 Strong = 61 H (**44 H9xxx előtag/affixum**, amit a mérőszkript `kihagy9`-cel eleve kivesz, + 17 szó) + 65 G. Célja: „a szó önmagában nem hordoz motívum-tartalmat” (gerinc-szűrés), nem a vers-nézet.

Átfedés: H 7 közös (H0413, H0834, H0853, H3588, H3808, H4480, H5921); G 25 közös.

| | Csak a mérő listában (nincs a táblában) | Csak a táblában (nincs a mérő listában) |
|---|---|---|
| **Héber** | 9 Strong, 14 107 token: **H3605 *kōl* 5 415 (kvantor)**, H6440 *pānîm* 2 127 (főnévi eredetű elöljáró-fordulat, *lipnê*), H0518 *ʾim* 1 070, H5973 *ʿim* 1 052, H0854 *ʾēt* „-val” 929, H2009 *hinnēh* 843, H3651 *kēn* 771, H1571 *gam* 769, H0408 *ʾal* 724 | 10 Strong, 4 913 token: névmás H1931 *hûʾ* 1 879, H2088 *zeh* 1 180; elöljáró H5704 *ʿad* 1 261; kötőszó 7 (H0176 321, H6435 133, H3282 99, H3863, H3884, H3860, H0432) |
| **Görög** | 3 Strong, 1 527 token: G2443 *hina* 677 (kötőszó), G5613 *hōs* 519, G1438 *heautou* 331 (visszaható névmás) | 40 Strong, 3 694 token: névmás 31 (1.–2. személy ferde esetei G3165 *me* 2 035 [szócikk nélküli, nem számít a nevezőbe], G4571, G4671, G5210 …; mutató G5124 *touto*, G5026 …; G1565 *ekeinos* 276), kötőszó G1487 *ei* 524, G2228 *ē* 366, G1437 *ean* 362; elöljáró G4862 *sun* 131; tagadó G3364, G3378; vonatkozó G3603 |

Kategóriánként a különbség lényege: **kvantor (*kōl*) és *pānîm*, valamint *ʾim/ʿim/ʾēt/gam/kēn/hinnēh/ʾal* csak a mérő listában** (ezek a héber hiány nagy része); **mutató- és személyes névmások, *ʿad*, feltételes/választó kötőszavak a táblában** (nagyrészt a görög névmások és ἐάν/εἰ).

A mérce szerinti hatás (a mai mérce, szócikkes szavak nevezőjén, `lista_meres.py`):

| Lista | Héber | Görög |
|---|---|---|
| mérő lista (16 / 28) | 64,1% | 84,8% |
| tábla (17 H nem-H9 / 65 G) | 61,4% | 84,9% |
| **unió** (26 H / 68 G) | **65,2%** | **85,5%** |
| metszet (7 / 25) | 60,3% | 84,2% |

A görög oldalon a lista szinte közömbös (84,2–85,5%); a héber oldalon a *kōl* (5 415) és *pānîm* (2 127) dönt: ezek nélkül 61,4%.

**Döntésre alkalmas kérdések (a szerkesztőnek):**
1. A *kōl* (kvantor, „minden”) nyelvtani szó-e (a vers-nézetben szerep + glossza), vagy tartalmi (BDB-pontot kap)? Mérce: 5 415 token, 1,9 pp.
2. A *pānîm* (*lipnê* „előtt”) nyelvtani szó-e? Ez határeset: a szócikk a főnév, a fordulat elöljáró.
3. A mutató- és személyes névmások (H1931, H2088; G 31 névmás) nyelvtaniak-e? A tábla szerint igen; a mérő lista a G0846, G3778, G1473, G4771-et már tartalmazza, az oblique alakokat nem.
4. A két feladat (gerinc-szűrés, vers-nézet) listája legyen-e **egy** (unió, szerkesztői definíció), vagy marad kettő? Javaslat: marad kettő (a `grammatikai_strongok.tsv` lapgen-bemenet, nem módosítható), a vers-nézeté új fájl.
5. Az ἵνα, ὡς, ἑαυτοῦ (G, 1 527 token) benne legyen-e.

## 4. Mérőszkript, előtte/utána

- A **49,8% / 47,5%-ot** a `naplok/plusz_felmeres_2026-12-06/plusz_meres.py` állítja elő (a „Teljes ÓSZ / ÚSZ” sorai, nevező: szócikkes szavak; ÓSZ 143 060 / 287 485). A **funkciószós** 57,2% / 71,8% a `plusz_meres2.py:119–120`. A **64,1% / 84,8%** nem szkript-kimenet, hanem a jelentés 7. pontjának kézi összegzése: (137 783 + 46 506) / 287 485 és (54 269 + 63 999) / 139 532; a `plusz_meres2.py` kimenetéből számítandó (a funkciószó-tokenszám a „funkciószó” mező).
- A szkriptek `R = 'D:/Claude/Bible-Study/gallant-pare-7fc426/'` (`plusz_meres.py:8`, `plusz_meres2.py:6`) **másik munkafára** mutatnak: át kell írni az aktuális gyökérre (a scratchpad `*_wt.py` másolatok már így futnak a mai munkafán, ~ugyanazt adják: 49,8%, 57,2%, 71,8%).
- **Újrafuttatható a szabályok után**: a mérés az idézett `(strong, vers)` halmazt (`bidez`/`tidez`) és a funkciószó-halmazt veszi. A szabálytábla a mérésbe úgy kapcsolható, hogy a `(strong, vers)` párok az új táblából a `idez`-halmazhoz adódnak (a „szabály” sorokat külön oszlopként kell számolni, hogy a bizonyíték fajtája látszódjon: `pontos` / `triv` / `szabaly_nyelvtani` / `szabaly_fordulat` / `kozelito`). Ez kb. 30–40 sor módosítás a `plusz_meres2.py`-n, vagy új, kis `szabaly_elotte_utana.py`. A scratchpad `lista_meres.py` már mér tetszőleges funkciószó-halmazra.
- Nem végezhető el még: a szabálysorokra vak, kézi minta (pontosság); a jelentés 5. pontja szerint a pontos sorok mércéje 94,0% / 98,0%, a szabálysoroknak külön mérés kell (a nyelvtani szóra a szabály szerkezetből adódik; a fordulatokra 100–200 soros minta).

## 5. Nyitott pontok

- „Közelítő” jelölés a kódban: a felmérés mondata és a kód (DT914) eltér (0. pont 3.). A szerkesztői kérdés: az új réteg „A szótár idézi” mellett külön, a szabály szerinti szerepként jelenjen-e meg (javaslat: igen, külön felirattal).
- A szerkesztő idézete („héber 49,8 → 64,1%, görög 47,5 → 84,8%”) csak az első szabályból jön; a másik két szabály szám szerint kb. +0,4 pp (0. pont 2.). Érdemes ezt kimondani, mielőtt a „kb. 2,6 óra” becslés a számra épül.
- Nem vizsgáltam: a H3068 és H1961 BDB-pontjainak tényleges leképezése (szerkesztői/tételes munka), az `ellenoriz.py` új-adatfájl-kapuja, a `manifest_pardes_db.tsv:23` (grammatikai_strongok 92 sor) és a mai 126 sor eltérésének oka.
