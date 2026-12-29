# A Berean-versek (BSB) helye az olvasó adatbázisában (2026-12-29)

**A szerkesztő szava:** „Előbb a Berean. Javítom a Berean-versek helyét, utána egyetlen csere; a KJV-versek addig várnak” (a szerkesztő, 2026-12-29, chat). Mért eredmény: a 21 695 BSB-versből 21 683 kerül a helyére; a javítás előtt 21 042 került volna be, ebből 12 rossz Károli-vershez.

*modell: claude-opus-5-6 · ág: `claude/bsb-versek-helye` · alap: `e500e14ca` · brief: a kapitány session-jegyzete (`BSB_ELHELYEZES_brief.md`, a repóban nincs), a szerkesztő közvetlen kérésére*

## 1. Az ok

A `BSB_Strongs.tsv` versszáma nem egységesen héber (MT): az `ellenorizetlen` jelű fejezetek egy része a KJV számozását követi. Az építő minden BSB-verset a `Karoli_versmegfeleltetes.tsv` `igehely_mt` oszlopán át helyezett el. Amióta a main ezt az oszlopot kitöltötte (F241), a KJV-számozású fejezetek versei elcsúsztak: a tartalmi őr 563 olyan verset hagyott ki, amely a 2026-12-13-i adatbázisban megvolt, 12 ismétlődő szövegű vers pedig átment az őrön, és eggyel vagy több verssel odébb került (pl. 3Móz 6:1 → 6:8).

## 2. A javítás

`eszkozok/sqlite_epit.py`, `bsb_kjv_fejezetek`: fejezetenként a tartalom dönti el, melyik számozás áll. Ahol a két szabály más Károli-verset ad, a célvers héber Strong-számainak a BSB-versben meglévő hányada szavaz, a fejezetre összegezve; ha a KJV szerinti cél illik jobban, a fejezet a KJV-versek szabályával (`_kjv_cel`) kerül a helyére, egyenlőségnél az MT marad. A versenkénti őr (`bsb_bizonytalan`) változatlan. A `BSB_Strongs.tsv` és a `Karoli_versmegfeleltetes.tsv` nem változott.

## 3. Mérés (teljes próbaépítés)

| | 2026-12-13-i adatbázis | javítás előtt (e500e14ca) | javítva |
|---|---|---|---|
| elhelyezett BSB-vers | 21 422 | 21 042 | 21 683 |
| `bsb` sor | 275 167 | 269 891 | 278 057 |

A 2026-12-13-i adatbázishoz képest: elveszett 0, más helyre került 0, új 261. A javítás előttihez képest 12 vers kerül vissza a helyére, a többi tábla sorszáma nem változik (a jelentés- és a meta-tábla kivételével); a `vers_szamozas` 623 sorában a `szamozas` és a `szamozas_forras` értéke `nincs_adat` helyett kitöltött.

*proveniencia: scope=pardes.db teljes építés, `bsb` tábla | forras=eszkozok/sqlite_epit.py --mod teljes, három adatbázis összevetve | ts=2026-12-29*

## 4. Nem fedi

- 12 vers továbbra is kimarad, jelentéssorral: Préd 2:25, Hós 2:1, 11:11, 12:1, Ézs 9:19, 64:1, Jób 17:1, 36:33, Péld 12:1, 4Móz 30:1–2, Zsolt 145:13 (BSB-számok). Tíz a tartalmi küszöböt nem éri el (részben a Károliban összevont versek miatt). A 4Móz 30:1–2 ütközés miatt marad ki: mindkettő a Károli 4Móz 30:1-re esne; a Num.30.2 oda való (illeszkedés 1,00), a Num.30.1 tartalma szerint a KJV 29:40. A 2026-12-13-i adatbázisban is mind a 12 hiányzott.
- A BSB továbbra is 36 könyv; a hiányzó könyvek (2Sám, Ezsd, Dán, Újszövetség) nem tárgya a javításnak.
- Az olvasó a fő `pardes.db` újraépítése után mutatja a változást.

## 5. A fejezetenkénti döntés ellenőrzése

- A két számozás 105 fejezetben ad más Károli-verset: 35 fejezet a KJV-t követi, 70 a hébert. Az 1601 szavazó versből egy sem illik jobban a nem választott célhoz, tehát fejezeten belüli váltás nincs; három vers mindkét célhoz egyformán illik (3Móz 6:1, 4Móz 17:1, Ez 21:1; BSB-számok).
- Döntetlen fejezet nincs. A legszorosabb kettő (az illeszkedések összege, héber : KJV): Neh 7, 1,6 : 4,0 (4 szavazó vers) és 4Móz 30, 16,0 : 6,4 (16 vers). Hat fejezetben egyetlen vers szavaz (Jób 17, 37, Péld 12, Én 6, Ézs 8, Hós 13), mindegyik egyoldalúan.
- A 261 új versből 33-at a Károli szövegével összevetve (mind a 17 érintett fejezetből): mind a helyén áll. Két új vers csak félig jelenik meg, mert a Károli-vers két verset von össze: a Jób 36:33 mellett csak a BSB 37:1 áll (illeszkedés 0,60), az Ézs 64:1 mellett csak a BSB 64:2 (0,69). Hét további összevont Károli-versnél már a 2026-12-13-i adatbázisban is csak egy BSB-vers állt (4Móz 29:39, Hós 1:11, Jób 16:22, Préd 2:26, Péld 11:31, Zsolt 13:6, Ézs 9:20); az olvasó ezt nem jelzi.
- A 2026-12-13-i adatbázisban is meglévő 21 422 vers angol szavai és Strong-számai változatlanok.

*proveniencia: scope=BSB_Strongs.tsv, TAHOT_kivonat.tsv, Karoli_versmegfeleltetes.tsv, pardes.db (2026-12-13 és a javított próbaépítés) | forras=a `bsb_kjv_fejezetek` és a `bsb_bizonytalan` futtatása a teljes táblákon; a minta összevetése olvasással (manual) | ts=2026-12-29*

## 6. Az új adatbázis többi csökkenő táblája (2026-12-13 → e500e14ca)

Mind szándékos, a main adatfájljainak változásából jön; ez az ág egyiket sem érinti.

| tábla | sor | ok | commit |
|---|---|---|---|
| `bdb_forras_javitas` | 47 503 → nincs | a tábla archív (`archivum/bdb_egyreteg/`) | c89e60293 |
| `szotar_hu_javitas` | 1 608 → 226 | a javítósorok a gondozott szövegbe kerültek | c396f465a, cd7302434, b892004f1 |
| `javitosor_ok` | 534 → 161 | a kivezetett javítósorok oka is törlődött | c396f465a, 273a499ad, b892004f1, 6b5603f63 |
| `hibaok_kivetel` | 809 → 708 | a javított helyek kivétele megszűnt | 066751a40, 3c4e54d13, 03937ce3d |
| `olvasoi_indoklasok` | 98 → 29 | a kizárási indokok átrendezése | ad3e40253 |
| `ismert_helyi_bukasok` | 12 → 9 | a tételmérce igazítása | 9fb028c02 |
| `visszaeses_elfogadas` | 1 → 0 | tárgytalan elfogadás törlése | ba8be7c6e |
| `res_forras` | 75 → 74 | a TEREMT-002 tanítói sora kikerült | f1c671c69 |
| `fts_motivum` és segédtáblái | 574 → 569 | törölt szakaszok az 1Móz 3:7–24, 13 és 14 tanulmányában | b5cc88ad2, b0c57e2cd, 787550061 |
| `tanulmany_hivatkozas` | 1 660 → 1 638 | a régi tanulmányok javítása és versformátum-cseréje | f60a7b51e, b5cc88ad2, 2b404b6a7 |
| `szotari_kereso` | 72 767 → 72 757 | ragozott keresőalak helyett szótári tőalak | 6237b632c, 2e75c2b08 |

*proveniencia: scope=pardes.db (2026-12-13) és a javítás nélküli e500e14ca-építés, táblánkénti sorszám | forras=sqlite count(*), git log az adatfájlokon | ts=2026-12-29*

## 7. Rossz helyen álló versek

**A javítás nélküli építésben (e500e14ca) 12 BSB-vers állt rossz Károli-vers mellett; a javítás után mind a 12 a helyén van, egyik sem marad ki, és a téves célokon a saját versük áll.**

| BSB-vers | tévesen itt állt | a javítás után |
|---|---|---|
| 1Móz 32:28 | 1Móz 32:27 | 1Móz 32:28 |
| 2Móz 22:11 | 2Móz 22:12 | 2Móz 22:11 |
| 3Móz 6:1 | 3Móz 6:8 | 3Móz 6:1 |
| 5Móz 23:3 | 5Móz 23:2 | 5Móz 23:3 |
| 1Sám 21:5 | 1Sám 21:4 | 1Sám 21:5 |
| 2Kir 12:7 | 2Kir 12:6 | 2Kir 12:7 |
| 1Krón 6:1 | 1Krón 6:16 | 1Krón 6:1 |
| 1Krón 6:22 | 1Krón 6:37 | 1Krón 6:22 |
| 2Krón 2:4 | 2Krón 2:5 | 2Krón 2:4 |
| Neh 7:70 | Neh 7:71 | Neh 7:70 |
| Neh 7:71 | Neh 7:72 | Neh 7:71 |
| Préd 5:4 | Préd 5:5 | Préd 5:4 |

**A 2026-12-13-i (élő) adatbázisban a mérés nem talált rossz helyen álló BSB-verset.** Mind a 21 422 vers ugyanott áll, ahol a javított építésben. Két tanúval vizsgálva, hogy a könyvön belüli 35 megelőző és 35 következő vers valamelyike jobban illik-e a BSB-vers Strong-számaihoz:
- a héber szöveghez (TAHOT) egy vers sem illik máshol jobban;
- a KJV-hez hat vers (1Kir 18:34, 22:44, 2Kir 13:2, 15:4, 2Móz 12:28, 4Móz 22:39); az angolt a Károlival összeolvasva mind a hat a helyén áll, az eltérés ismétlődő szövegből vagy más KJV-versbeosztásból jön.

A mérés nem lát olyan cserét, amelyben két közeli vers Strong-számai azonosak.

*proveniencia: scope=`bsb`, `kjv` tábla (pardes.db 2026-12-13, az e500e14ca-építés, a javított próbaépítés), TAHOT_kivonat.tsv | forras=Strong-halmazok Jaccard-hasonlósága ±35 versen, a hat eltérés olvasással (manual) | ts=2026-12-29*
