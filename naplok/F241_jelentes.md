# F241 — jelentés (218c: átállás az új lapgenerátorra)

*FELADATOK #241 · brief: `F241_GENERATOR_UJ_C_BRIEF.md` · döntések: `naplok/F241_dontesek.md` · BRIEF_SABLON „Jelentés”.*

## F241.0 — Indítás (2026-11-23)

*scope=F241.0 | forras=gh pr view 809/810/820; git (origin/main a3405522); feladatok.py fuggesek; grep a lexikon_general importjaira | ts=2026-11-23*

**Modell-ellenőrzés.** A session `claude-opus-5-5`, a brief `modell` mezője `opus`: egyezik.

**Előfeltételek.**

| Feltétel | Állapot | Forrás |
|---|---|---|
| #809 (F218a) a main-en | MERGED, `3c327ac6`, 2026-11-23 11:11 UTC | `gh pr view 809` |
| #810 (F231, olvasó egyben) a main-en | MERGED, `a3405522`, 2026-11-23 18:27 UTC | `gh pr view 810` |
| #839 (a brief befogadása) a main-en | `7cdcba5a` | `git log origin/main` |
| az integrátor jele | megvan | `naplok/F241_dontesek.md` D8 |

Az A szelet ága: `claude/f241a-kiadasi-ut`, az `origin/main` `a3405522`-ből.

**A #820 N-tételei (bemenet, brief 6. pont).** A PR #820 (`claude/nervous-kare-9d2361`, nyitott, fej `e9e2a136`) `nyitott/uj/nervous-kare-9d2361.md` fájljában két tétel áll:
- **N260**: a 3. szakasz arány-mondata a legfeljebb 10-szeres arányra (`lapgen/megjelenites/md/kizart.py`, `konfig.KIZART_ATLAG_HATAR`) → F241.8.
- **N261**: az olvasói kapu a szakirodalmi mű eredeti angol címét `ANGOL`- és `MUNKASZO`-bukásnak olvassa (`olvasoi_kapu.py`) → F241.3.

**N262 még nincs fent.** A #820 U5-csomagja (az átadó `naplok/F239_atado_U4b.md` 2. (c) pontja szerint) a 3/b generált tételeit (M-CSERE, M-NYERS, M-RÁRAKÓDÁS …) mechanizmusonként egy N-tételbe gyűjti, a következő betűvel. Amikor megjelenik, az F241.8 bemenete; addig helyőrző.

**Függések** (`feladatok.py fuggesek`, a main `a3405522`-n): `KOR` nincs. `FUGGES 241 217`, `241 218` (kézi). A 241-et várja (levezetve): #7, #10, #75, #81, #86, #106, #123, #129, #133, #138, #153, #154, #156, #157, #205, #229, #231, #234, #236, #237. Kizárás (közös írt fájl): #7, #122, #123, #133, #153, #154, #157, #171, #205, #231 (`eszkozok/olvaso_szerver/teszt_olvasoi_merce.py`), #237 (`eszkozok/lapgen/`). A fejléc függései nem változtak.

**Megfigyelés:** a #231 briefje a main-en a #810 merge-e után is `allapot: fut`, ezért a #231 a kizárás-listán áll. Az F241 nem javítja (más feladat fejléce), az integrátornak jelezve.

**A `lexikon_general` fogyasztóinak leltára** (import vagy hívás; a `naplok/` és az `eszkozok/lapgen/` nélkül): **40 fájl**, mind benne az `ir`-ben, ezért az F241.0 ⛔-je (a lista bővebb, mint az `ir`) nem áll fenn:

`eszkozok/ellenoriz.py`, `eszkozok/ellenorzes/allitas_adat.py`, `eszkozok/f127_res_eles.py`, `eszkozok/feladatok.py`, `eszkozok/general.py`, `eszkozok/glossza_lexikon_forditas.py`, `eszkozok/jelolt_eloszures.py`, `eszkozok/kiejtes_szoveg.py`, `eszkozok/lap_javit_proba.py`, `eszkozok/lektor_kerdesek.py`, `eszkozok/lexikon_v2_migracio.py`, `eszkozok/motivum_hatar.py`, `eszkozok/nyilt_mag_export.py`, `eszkozok/olvaso_szerver/teszt_olvasoi_merce.py`, `eszkozok/olvaso_szerver/teszt_visszhang_kapu.py`, `eszkozok/olvasoi_kapu.py`, `eszkozok/render_diff_osztalyoz.py`, `eszkozok/szakasz_cimke_levezet.py`, `eszkozok/torzscikk_general.py`, `eszkozok/tsk_versszam_felmeres.py`, `eszkozok/visszhang/megfelelo_kinyer.py`, valamint 19 teszt: `eszkozok/teszt_bdb_tagolas.py`, `teszt_dontes_allapot.py`, `teszt_ellenoriz_11.py`, `teszt_ellenoriz_31.py`, `teszt_ellenoriz_35.py`, `teszt_ellenoriz_vedokorlat.py`, `teszt_f194_szopar.py`, `teszt_f212_cs3.py`, `teszt_feladatok.py`, `teszt_futtat.py`, `teszt_gorog_rovid_jelentes.py`, `teszt_gyokerok_kapuk.py`, `teszt_hatastortenet.py`, `teszt_kesz_lap_hamart.py`, `teszt_lexikon_adatres.py`, `teszt_olvasoi_kapu.py`, `teszt_sablon_javitokor.py`, `teszt_szerepmatrix.py`, `teszt_szotari_gerinc.py`.

A Workflow-fájlok (`.github/workflows/*.yml`) a `lexikon_general`-t név szerint nem hívják, csak a `general.py --cel lexikon`-t (F241.2).

**Szöveges említések** (nem import; az archiválás nem változtatja őket, mert történeti hivatkozások, a régi fájl az `archivum/lexikon_general/` alatt elérhető marad):
- a `lapgen/` három helye (`bemenet/nyelvi_hatter.py`, `konfig.py` megjegyzés; `tesztek/teszt_regresszio.py` útvonal-literál egy érintettség-tesztben, ez az F241.13-ban átírandó);
- `konkordancia/README.md`, `konkordancia/VISSZHANG_README.md`, `adat/SEMA.md`, `MUNKAMENET.md`, `sablonok/6_PaRDeS_lexikon_oldal_sablon.md`, valamint hét `adat/*.tsv` proveniencia- vagy forrásmezője (`kiejtes_szabalyok`, `lap_javitasok`, `lapgen_bemenetek`, `lapgen_sablonok`, `licencek`, `olvasoi_nevtabla`, `tematikus_sajat_szo`);
- a `CLAUDE.md`: csak a szerkesztő szavára (brief 2. pont);
- 24 brief `olvas` mezője: ezeket az áthelyezés commitja frissíti (`CLAUDE.md` „Git”, E27), mert a szabály előírja;
- a `naplok/` 15 régi mérőszkriptje importálja: napló, nem fogyasztó; az archiválás után nem futtathatók (brief 2. pont).

**Lapgen-futás:** az F241.0-ban nem volt. Indításkor egy `python.exe` futott (PID 21132, 14 MB, nem lapgen-méret).

## F241.1 — Kiadás mód és frissesség (N221; DT933 (1); GK-27, T9)

*Végrehajtó: `claude-opus-5-5` (kért: `opus`, egyezik) · 2026-11-23.*

**Megvalósítás.**
- **Új bemeneti modul** `eszkozok/lapgen/bemenet/jovahagyas.py`: a szerzői jóváhagyás frissessége kiadás módban. A legutóbbi érvényes átnézés-sor (`lap_atnezesek.tsv`, SEMA 2.48: `ki` = `felhasználó`, nem üres `idezet`, a `lap_commit` őse a HEAD-nek) `lap_commit`-ja és a lap (`lexikon/<ID>_TUDOMANYOS.md`) mai utolsó commitja: egyezésnél **FRISS**. Egyezés nélkül a motívum kézi bemeneteinek lenyomata dönt (a jóváhagyott commitban, `git show`, és a munkafán): azonos → **CSAK_GENERALT** (változásjegyzék-sort kér, új nézést nem); eltérő → **ELAVULT** (új nézés). Átnézés-sor nélkül **NINCS_ATNEZES**, a repóban nem álló lapnál **NINCS_LAP**. A git-olvasás nem tartalmi olvasás, nem kerül az olvasási naplóba (a `bemenet/frissesseg.py` mintájára); csak kiadás módban fut.
- **A jóváhagyás tárgya** (`konfig.JOVAHAGYAS_BEMENETEK`, technikai döntés, DT920): a jegyzék azon bemenetei, amelyek a motívum kézi forrását vagy a motívumra kulcsolt kézi adatát hordozzák — B02, B03, B04, B38, B39, B40, B45, B46, B47, B50, B53, B56, B67, B70. A lenyomat a motívum saját fájljából (`motivumok/<ID>.md`) az egészet, a táblákból a fejlécet és azokat a sorokat veszi, amelyeknek valamely cellája pontosan a motívum azonosítója (más motívum sorának változása nem érinti). Nincs benne: a kiadási és átnézési napló (B48), a befagyasztás (B59), a generátor saját táblái (B65, B66, B68), a több motívum közös forrás- és szótári adata (konkordancia, fordítások): ezek változása a generált blokkokat érinti. A halmaz a mérés óvatos oldala: a vitás eset (pl. a B38/B39 visszhang-sorai) inkább új nézést kér.
- **Kapu** (`szamitas/kolofon.py` `kapu`): kiadás módban a kézi résű lap csak FRISS vagy CSAK_GENERALT állapotban megy át; mérés nélkül, NINCS_LAP, NINCS_ATNEZES és ELAVULT esetén BemenetHiba, az okkal. A modell új mezője: `frissesseg`.
- **A mondat** kiadás módban: „a szerző jóváhagyta” (új sablonsor: `kolofon.jovahagyas.friss`, a régi lap szövege; a kapu után áll, ezért nem állíthat hamisat). Munka módban változatlan („a szerző a lap korábbi változatát hagyta jóvá (dátum)”), git nélkül.
- **A változásjegyzék-sor** (CSAK_GENERALT): a kapu nem kéri számon, mert a kiadás sora (`kiadasok.tsv`) a `/kiadas` lépése (F241.7), és a kiadott lap új kiadás nélküli változását az E28 őrzi (F241.2). Technikai döntés: így nincs két őr ugyanarra.

**Teszt** (`teszt_kolofon.py`): `Jovahagyas` — a kapu mind az öt állapotra és a generált lapra; a kiadás módú mondat. Új `Frissesseg` osztály (hamis git-olvasóval, az ISTENTISZT-001 mai átnézés-sorával): egyező `lap_commit` → FRISS; csak a lap változott → CSAK_GENERALT; közös tábla más motívumra eső sorának változása → CSAK_GENERALT; kézi próza (`motivumok/<ID>.md`) változása → ELAVULT; adat (`kapcsolatok.tsv` motívumsora) változása → ELAVULT; lap nélkül és átnézés nélkül; a valódi git-olvasó. `futtat.py kolofon`: 21 teszt, 0 bukás; `bemenet szoveg kapuk`: 58 teszt, 0 bukás (3 kihagyva).

**Mérés a valós repón** (kiadás módú frissesség, a munkafán): ISTENTISZT-001 → **ELAVULT** (átnézés `ee33a860`, 2026.11.04; azóta a kézi forrás és az adat változott — a 2. kiadáshoz új nézés kell, ez az F241.7 ⛔-je); HAMART-001 → **NINCS_ATNEZES** (a `lap_atnezesek.tsv`-ben nincs HAMART-sor; a B szelet HAMART-kiadásához (F241.10) átnézés-sor kell); ALVIL-001 → ELAVULT (befagyasztott, nem generálódik).

**Regresszió.** A sablontábla (B66) új sora miatt a hash-őr megállt; `PARDES_DATUM=2026-11-13 general.py --cel lexikon2 --id HAMART-001` + `regresszio.py --id HAMART-001 --teljes`: **RENDBEN**, engedély nélküli diff-sor 0 (munka módban a lap bájtra változatlan). A B66 hash-sora a `naplok/F218_referencia.tsv`-ben külön commitban frissült (a brief 8.1 pontja); utána `hash_or_kapu`: RENDBEN, 210 sor.

**Lapgen-futás:** egy (a regresszió generálása), előtte a `python.exe`-lista: egy másik session `push_elott --reszleges` / `teszt_futtat` (olvasó-tesztek, 25–27 MB), nem lapgen-futás.

*Proveniencia: `scope=futtat.py kolofon; futtat.py bemenet szoveg kapuk; general.py --cel lexikon2 --id HAMART-001 (PARDES_DATUM=2026-11-13); regresszio.py --id HAMART-001 --teljes; hash_or_kapu.py; jovahagyas.frissesseg (ISTENTISZT-001, HAMART-001, ALVIL-001) | forras=a munkafa a commit előtt | ts=2026-11-23`.*

## F241.2 — Célnév és Action (N243 (2), (4) első fele)

*Végrehajtó: `claude-opus-5-5` (kért: `opus`, egyezik) · 2026-11-23.*

**Megvalósítás (technikai döntések, DT920).**
- **`--cel lexikon` = az új generátor** (`general.py` → `lapgen.fo.futtat`); a régi generátor `--cel lexikon_regi` néven fut; a `lexikon2` (a 218a próbaneve) az új generátor álneve marad. A `mind` cél a `lexikon_regi`-t futtatja (változatlan viselkedés).
- **Átállás motívumonként** (a brief korlátja: a kiadott lap új kiadás nélkül nem változhat): `general.py` `ATALLT_MOTIVUMOK` (kezdetben üres) és `lexikon_generator()`. A `--cel lexikon --id X` a régi generátort futtatja (visszaút), ha X-nek commitolt lapja van, és X nem állt át; lap nélküli (új) motívumnál és átállt motívumnál az újat. A motívum a saját új generátoros kiadásának commitjában kerül a listára (ISTENTISZT-001: F241.7; HAMART-001: F241.10). **Miért nem „régi lista”:** egy csak a HAMART-001-et tartalmazó visszaút-lista a befagyasztott régi lapokat (ALVIL, ANTROP, KIRALY …) az új generátorral generálná a műhely nulla-diffjében; a fordított lista minden commitolt régi lapot véd.
- **A G01 sora** (`adat/generalt_nezetek.tsv`): a parancs `--cel lexikon … --mod {mod}`; a `generalt_nezetek.lexikon_general` (az egyetlen belépési pont) a kiadott lapot (sora van a `kiadasok.tsv`-ben) kiadás módban, a többit munka módban generálja — a kiadott lap Kolofonja így a „jóváhagyta” mondatot kapja, és a GK-27 kapuja őrzi (F241.1). A régi generátor a `--mod`-ot elfogadja és figyelmen kívül hagyja. A G01 és a G02 `bemenetek` oszlopa már a `lapgen_bemenetek.tsv` B-azonosítóira hivatkozik (`B*`, illetve `B03;B04;B05;B06;B07;B56`; a jegyzék kapuja ellenőrzi): itt változás nem kellett.
- **E28 és `feladatok.yml`:** mindkettő a `lexikon_general()`-on át generál, így a G01-gyel együtt áll át; a workflow-fájl nem változik.
- **Fogyasztók:** a régi generátor belső függvényére épülő két eszköz kifejezetten a régi célra: `glossza_lexikon_forditas.py` (a régi `forditas_ehhez` naplózása), `lap_javit_proba.py` (a memóriában cserélt forrás a régi olvasón át); `adat/SEMA.md` 2.19 (`--cel lexikon_regi --ellenoriz`). Az `ellenoriz.py` javítási megjegyzései (`--cel lexikon --id <ID> --ir`) a visszaút miatt a régi lapra helyesek; az F241.3 nézi újra. A `lexikon_ket_ut_meres.py` a visszaúton változatlanul fut.
- **A brief határán túl javítva** (külön commit, Munkamód 5): `eszkozok/muhely_allapot.py` nulla-diffje a `general.py --cel lexikon` közvetlen hívása helyett az egyetlen belépési pontot (`generalt_nezetek.lexikon_general`) hívja — így az átállt, kiadott lapot kiadás módban generálja (különben az ISTENTISZT-001 2. kiadása után hamis piros jelzést adna).
- **A `lexikon/` végleges helyére írás** (az új generátor ma csak repón kívülre ír): az F241.7-ben, a kiadással.

**Teszt** (`lapgen/tesztek/teszt_futas.py`): `Celnev` — lap nélküli motívum → új generátor (a `--mod` átmegy); commitolt régi lap → régi generátor; átállt motívum → új; `--cel lexikon_regi` → régi. `G01Mod` — a parancs `--cel lexikon` és `{mod}`; a HAMART-001 (kiadott) kiadás, a TEREMT-001 munka módban. `futtat.py futas`: 12 teszt, 0 bukás. `teszt_generalt_nezetek.py`: RENDBEN. `generalt_nezetek.py --ellenoriz`: rendben (11 sor). Végponttól végpontig: `generalt_nezetek.py --gyoker <tmp> --id HAMART-001` → a TUDOMANYOS és a KIZARASOK „nem változott” (a visszaút bájtra a régi lap).

*Proveniencia: `scope=futtat.py futas; teszt_generalt_nezetek.py; generalt_nezetek.py --ellenoriz; generalt_nezetek.py --gyoker <tmp> --id HAMART-001 | forras=a munkafa a commit előtt | ts=2026-11-23`.*

## F241.3 — Lapszöveg-kapuk a modellre (N243 (3), HN-17, N261)

*Végrehajtó: `claude-opus-5-5` (kért: `opus`, egyezik) · 2026-11-23/24. A döntésfájlba beírva: D9 (2026-11-23, a GK-27 tárgya), D10–D12 (az integrátor éjjeli üzenete szerint, szó szerint).*

**Felmérés (a munka előtt).** Az ISTENTISZT-001 és a HAMART-001 lapját az új generátor repón kívülre generálta; rajtuk és a 9 commitolt lapon a mai kapuk:
- Az `ellenoriz.py`, az E38 (`allitas_adat.py --minden --szigoru`) és az E39 (`kovetelmeny_kapu.py HAMART-001 --szigoru`) az új lapokon (ideiglenesen a `lexikon/` helyén, commit nélkül, utána visszaállítva) összeomlás nélkül fut; szakaszszámra kötött szabályt bennük nem találtam (a 28. a `GENERÁLT` jelölőkön, a 35. a szám nélküli Kolofon/Jelmagyarázat címen, a 25. a `proza_1a`-n át mér). A többlet-SÉRTÉS (11., 32., 40.) tartalmi lelet, nem kapuhiba (l. lent).
- **Vak pontok az `olvasoi_kapu.py`-ban** (a szakaszt a számozott címből azonosította): az idézet-ellenőrzés (IDEZET) csak az „1/a” alcímet ismerte — az új szerkezetű lapon (a commitolt HAMART-001-en is) 0 blokkot látott (most 49, illetve 20); az LXX-összesítés csak a „3. LXX”-et (**HN-17**; az új lapon 5.) — `None` volt; a szint-összevetés (SZINT_ALATT) az arany lappal a teljes címen kulcsolt, ezért a két szakaszrend közt nem illeszkedett; az Irodalom-kivételek a „8. Irodalom”/„12. Irodalom” literálon álltak. A `proza_1a.py` a „#### 2.1.” számot égette be.

**Megvalósítás (technikai döntések, DT920).**
- Új modul: `eszkozok/lapgen/lapszakasz.py` — a címsor szakaszazonosítója a lapmodell szerint: az azonosító a szakaszrendé (`szakaszok.py`), a cím a B66 `cim.<azonosító>` sora (alrész: `cim.elofordulasok.szoveg`); a régi generátor lapjainak csak ott létező szakasza (6/b. Alkalmazás) a `REGI_CIMEK` táblában. A szám és a „*(kézi)*” jelölés nem része a kulcsnak. Mind a 9 commitolt és a 2 új lap minden `##` címe és az igehely-szöveg alcíme azonosítóra képződik.
- `olvasoi_kapu.py`: a `Sor` az `az`/`alaz` mezőt kapja (a `tagol` tölti); minden szakaszfüggő ellenőrzés az azonosítón dönt (IDEZET, KIVONAT_SZAM LXX-része, ZAROJEL, FUNKCIO_URES, KOLOFON, MEGHATAROZAS, a kizárt szakaszok, az Irodalom-kivételek, SZINT_ALATT, MINTA). A régi lapon a régi mérce megmarad (az Irodalom ANGOL- és DOI-kivétele továbbra is csak a régi, illetve csak az új szerkezeten él, mint eddig). `proza_1a.py`: az igehely-szöveg címét az azonosító adja.
- **N261:** a 12. Irodalom felsoroláselemében az `adat/vitatott_forrasok.tsv` műcíme (`*cím*`) és megjelenési adata bibliográfiai adat, nem olvasói szöveg (a forrás-tábla szerint, nem általános kivétel): az ANGOL, az ANGOL_SOR és a MUNKASZO nem méri; ugyanaz a szó a címen kívül, vagy a táblában nem szereplő címben továbbra is BUKÁS.

**Regresszió** (a 9 commitolt lap + a 2 új lap, a módosítás előtt és után, minden találat és a `proza_1a` blokkjai): egyetlen eltérés, a várt: a HAMART-001 Carr-műcímének ANGOL_SOR-figyelmeztetése eltűnt (mindkét lapváltozaton). A most aktív ellenőrzések (IDEZET 49/20 blokk, LXX-összesítés, SZINT kulcsai) az új lapokon új találatot nem adnak.

**Teszt.** `teszt_olvasoi_kapu.py` `ModellSzakasz` (4): azonosító régi és új címre; HN-17 (az 5. LXX összesítése mér, KIVONAT_SZAM jelez); IDEZET a „2.1.” blokkon (jó: 0, rossz: BUKÁS); N261 (táblabeli cím: 0 ANGOL/MUNKASZO; címen kívül és ismeretlen címben BUKÁS). A fogyasztók tesztjei: l. a commit üzenetét.

**A brief határán belül javítva (az F241.1 hibája, külön commit `57ba097f`).** A `lapgen/tesztek/teszt_szerkezet.py` három bukása (GK-01: `'lexikon/'` literál; GK-08a: szöveg-összefűzés és a Kolofon-modell bemeneti típusú mezője) az F241.1 óta: a `Frissesseg`/`Jovahagyas` a `lapgen/ertekek.py`-ba költözött (a bemenet re-exportálja), a kapu üzenete a `_KAPU_OK` táblából. `futtat.py szerkezet kolofon`: 34/34.

**Tartalmi leletek az új generátoros lapokon (nem a kapu hibája; az F241.5b/F241.7 bemenete).** ISTENTISZT-001 (új): 103 BUKÁS — MINTA 91 (a „jelölt” és a „fölérendelt fogalom” szakszó a kizárt helyek indoklásában; a forrásuk a `jeloltek.tsv` kézi indoklása, a régi generátor regex-cserével elfedte), LISTA_NEVELO 9, KONYV 2 („Zef”), MUNKASZO 1 („Lap teljesség-mérése” az Irodalom adatforrás-listájában); HAMART-001 (új): 2 BUKÁS (MUNKASZO 1, ugyanaz; LISTA_NEVELO 1: a Kolofon „a lap elején áll” értéke, `kolofon.ertek.kriterium` sablonsor). Az `ellenoriz.py` 11. szabálya a HAMART-001 új lapján: a `minosites` és az `alatamasztas` rés eltér a tábla + tanulmány szerint elvárttól. Ezeket az F241.5b (sablon/névtábla, D11–D12) és az F241.7 (3/b) méri újra; a kapuk most már mindkét szakaszrenden mérnek.

**Lapgen-futás:** kettő (az ISTENTISZT-001 és a HAMART-001 repón kívüli generálása a felméréshez, egy folyamatban, egymás után), előtte a `python.exe`-lista: 6 kis folyamat (14–26 MB), lapgen-méretű nem.

*Proveniencia: `scope=lapgen.fo.lap_keszit (ISTENTISZT-001, HAMART-001, munka mód) + olvasoi_kapu.lap_meres + proza_1a.blokkok a 9 commitolt és a 2 új lapon, előtte/utána; ellenoriz.py; kovetelmeny_kapu.py HAMART-001 --szigoru; allitas_adat.py --minden --szigoru; futtat.py szerkezet kolofon | forras=a munkafa | ts=2026-11-24`.*

**A fogyasztók tesztjei** (a commit előtt): `teszt_olvasoi_kapu.py` 80/80 (az új `ModellSzakasz` segédje eleinte egy meglévő `uj_lap` nevű függvényt fedett el: átnevezve `modell_lap`-ra); `teszt_f194_szopar.py` 19/19; `teszt_kesz_lap_hamart.py` 66/66; `teszt_gyokerok_kapuk.py` 27/27; `teszt_ellenoriz_32.py` 8/8; `teszt_f212_cs3.py` 24/24; `ellenorzes/tesztek/test_szabalyok.py` 282, 26 hiba — mind az E27-teszteké, környezeti (`ValueError: path is on mount 'E:', start on mount 'C:'`: a teszt ideiglenes könyvtára más meghajtón van, mint ez a worktree; a CI-ben nem áll elő). `teszt_muhely_allapot.py` 35-ből 1 bukás: `test_hamart_a_valos_adaton_hatardontessel_lezart` (a HAMART-001 határ-frissessége „elavult”, a teszt „friss”-t vár) — **nem ettől az ágtól**: az `ellenoriz.hatar_frissesseg` és a bemenetei (`adat/jeloltek.tsv`, `naplok/HATAR_HAMART-001.md`) azonosak az `origin/main`-nel; **nem javítottam** (a motívum határát érinti: a szerkesztőé), az integrátornak jelezve.

## F241.4 — Licenckapu (N223; D13, D14)

*2026-11-24 · `claude-opus-5-5` (kért: `opus`, egyezik) · a D13 (az F241.3 leletei az F241.5b bemenete) és a D14 (a halmaz és a kapu formája) a döntésfájlban.*

**Mérés (⛔ előtt).** Az új generátor `lap_keszit`-je munka módban, a Kolofon bemenetén (a számozott szakaszok valódi olvasásai, GK-07), a származtatott táblák bemenetei (F212) és a külső források. A lapra adatot adó, nem üres `kotelezo_megjeloles`-ű, a régi halmazon kívüli források: TAGNT, Karoli_Strong_parok, TAGNT_valtozatok, SDBH/SDGNT (a mondatuk már a lapon állt); TBESH/TBESG, LXX_OS, Strong_szotar, SBLGNT_apparatus, Macula_heber, Karoli_KH_javitott (mindkét lapon, új mondattal); Tanu_rabbinikus_index (Sefaria) és Chain_Lineage_Browser (csak a HAMART-001-en). A TEREMT-001 ezen az ágon nem generálódik (a B47 forrása a #820 ágán van), ezért nem mértem. A lista az integrátornak ment; a döntés: D14.

**Kapu** (`lapgen/szamitas/kolofon.py`: `licenc_meres`, `licenc_hianyok`, a `kapu` első lépése, minden módban; a modell `licenc_hiany` mezője). (1) Mondatszint: a lap adatát adó minden forrás (a számozott szakaszok forráslistára kerülő bemenetei, a több forrású bemenet társai — `konfig.LICENC_TARS`: B10 → TBESG, B31 → SDGNT —, a származtatott táblák bemenetei és a külső források) nem üres megjelölésének minden mondata a Kolofonban áll, idézetként vagy a forrás saját mondatával (LSJ, OSHL/TWOT, tW). (2) Név: minden ilyen forrást a forrástábla megnevez; a tisztázatlan licencűt (ma a Chain Lineage) a licencállapot mondatával (GK-28); a tisztázatlan licencű forrás mezője leírás, ezért a mondat-kapu nem méri (D14 (c)). A GK-28 eddig csak a forrástábla licencalakját adta, a lap szintjén nem mérte; ez most a kapu része.

**A halmaz** (`konfig.KOLOFON_MEGJELOLES`, D14 (b)): + TBESH, TBESG, Strong_szotar, LXX_OS, SBLGNT_apparatus, Macula_heber, Karoli_KH_javitott, Tanu_rabbinikus_index. A megjelölés a lap adatát adó források szerint áll (eddig: csak a jegyzék `licenc_kulcs`-a szerint, a külső és a társ-forrás kimaradt).

**Technikai döntés: a mondathatár.** A `kotelezo_megjeloles` mező mondatokra bontása a „.; ” mellett a „); ” határon is (`bemenet/alap.py`): a TBESH/TBESG mezője „… (CC BY 4.0); Refer others …” alakú, így a STEPBible-mondat a TAHOT-éval azonos, és a lapon egyszer áll. A „); ” más mezőben csak a lapra nem kerülő Versifikacios_tablak és simplemma soron fordul elő.

**Adat** (D14 (d)): az `adat/licencek.tsv` Karoli_KH_javitott sorának `kotelezo_megjeloles` mezőjéből a „— udvariassági forrásmegjelölés” megjegyzés a `megjegyzes` oszlopba került (split/join, egy sor, a többi bájtra azonos). A mérce B01 hash-sora (`naplok/F218_referencia.tsv`) külön commitban frissült (a brief 8.1 pontja).

**Hatás a lapokon:** a Kolofon generált blokkjában 9 új megjelölés-mondat (a HAMART-001-en; az ISTENTISZT-001-en 8, a Sefaria nélkül); a DT933 (1) szerint változásjegyzék-sor, új nézés nem. A regresszió (HAMART-001, `--teljes`): 9 látható és 9 üres új sor engedélysorral (`S8D-LICENC-1…9`, `S8D-LICENC-URES`); utána RENDBEN, engedély nélküli diff-sor 0; `hash_or_kapu`: RENDBEN, 210 sor.

**Teszt** (`teszt_kolofon.py`, `Licenckapu` + `Istentiszt.test_n223_licenckapu`): a mérce független számlálással a táblákból; a lap minden kötelező mondatot hordoz, a kapu átmegy; hiányzó idézet → a forrást nevezi, a kapu megáll, a sablonos LSJ nem hiány; a forrástábla nélküli forrás és a licencállapot-mondat nélküli tisztázatlan forrás hiány; a mondathatár. A régi `Megjeloles` teszt a külső és a társ-forrásokra bővült. `futtat.py kolofon szerkezet`: 40/40; `futtat.py szerkezet kapuk bemenet szoveg`: 71, a szerkezet két bukását (GK-08a: szabad `str` mező a modellben, `.join` a számításban) a kapu átszervezése javította. A teljes `futtat.py` a 30 perces időkorlátba ütközött (a részhalmazok zöldek).

**Lapgen-futás:** a mérés két generálása, a tesztek és egy HAMART-001 repón kívüli generálás a regresszióhoz; egy alkalommal egy másik session push előtti lapgen-futását (`general.py --cel lexikon --id HAMART-001`) megvártam.

*Proveniencia: `scope=lapgen.fo.lap_keszit (ISTENTISZT-001, HAMART-001, munka mód) a Kolofon bemenetén; futtat.py kolofon szerkezet kapuk bemenet szoveg; PARDES_DATUM=2026-11-13 general.py --cel lexikon2 --id HAMART-001; regresszio.py --id HAMART-001 --teljes; hash_or_kapu.py | forras=a munkafa a commit előtt | ts=2026-11-24`.*

## F241.5 — Az ISTENTISZT-001 hiányzó fordításai (N244)

*2026-11-24 · `claude-opus-5-5` (kért: `opus`, egyezik).*

**Mérés.** Az új generátoros ISTENTISZT-001 lapon 34 „fordításra vár” jel (a 35. találat a 2. szakasz magyarázó mondata, nem jel): a 4.3 (Teológiai szócikk) 12 tW-címe és a 4.4 (Szemantikai domén) 22 doménneve a G1941, a H7121 és a H8034 szónál. A kulcsok a generátor saját bemenetéből (`b29_tw`, `b31_domenek`; a tW-cím kulcsa a cikk első Strongja + `tw_id`, a doméné a szó Strongja + `domen_kod`): 32 egyedi sor (a `kt/call-speakloudly` és az `other/renown` cím két szónál is áll), egyik sem volt a táblában. Azonos forrásszövegű (`forras_hash`) meglévő fordítás egy volt: „Names of People” → „Személynevek” (SDBH, más Strongnál); átvéve.

**Fordítás** (`adat/forditasok.tsv`, 32 új sor, csak hozzáfűzés: `allapot=opus`, `modell=claude-opus-5-5`, `datum=2026.11.24`, `terminologia_verzio=v5`, a `megjegyzes`-ben a forrásszöveg; `forras_hash` = a forrásszöveg SHA-1-e). A meglévő tW-cím- és doménfordítások formája szerint: a tW-cím kisbetűs szólista, a doménnév nagybetűs főnév vagy melléknév. Nyelvközi egység: a görög (SDGNT 033009) és a héber (SDBH 002004002010) „Name” egyaránt „Név”; a „proclaim” a declare- és a preach-címben egyaránt „hirdet”; a „renown” és a „reputation” „hírnév”; a „call”/„cry out” „hív”/„kiált”. A terminológiatáblában (v1–v5) ezekre nincs kötött szó. Meglévő, kiadott fordítást nem írtam át (a brief ⛔ feltétele nem állt elő).

**Ellenőrzés.** Az ISTENTISZT-001 új generátoros lapja: 0 „fordításra vár” jel, 0 elavult jel. `ellenoriz.py`: 13. szabály JELENTÉS (a 158 elavult sor és a Thayer-szakaszok, mind a meglévő állapot), SÉRTÉS 0. A mérce B14 hash-sora (`naplok/F218_referencia.tsv`) külön commitban; utána a HAMART-001 regressziója (`--teljes`): RENDBEN, engedély nélküli diff-sor 0 (a HAMART-001 lapja nem használja az új sorokat).

**Hatás:** az ISTENTISZT-001 4.3 és 4.4 pontja (generált blokk) magyarul; a D9 szerint változásjegyzék-sor, új nézés nem.

*Proveniencia: `scope=general.py --cel lexikon2 --id ISTENTISZT-001 (előtte/utána); lapgen.bemenet.szotari b29_tw, b31_domenek; ellenoriz.py; PARDES_DATUM=2026-11-13 general.py --cel lexikon2 --id HAMART-001; regresszio.py --id HAMART-001 --teljes | forras=a munkafa a commit előtt | ts=2026-11-24`.*

## F241.5b — 1. menet: a 91 MINTA-hely mérése, KONYV, a HAMART-001 mérése, a D11-kapuk munkalistája

*2026-11-24 · `claude-opus-5-5` (kért: `opus`, egyezik) · alap: `6bdff88e`.*

**A 91 MINTA-hely forrása (D13 (c), ⛔ az integrátorhoz, válaszra vár).** Öt forrás: 87 hely a `jeloltek.tsv` `indoklas` mezője a 3. szakasz (43) és a 6. szakasz Minősítés-táblája (44) Indok oszlopában — mögöttük 10 egyedi szöveg („… került a jelöltek közé” 37 sorban, „… a fölérendelt fogalomhoz tartozik” 6 sorban); 2 hely az `elutasitasi_okok.tsv` `megjegyzes` mezője (1. Döntési út); 1 hely BDB-szöveg (4.2, a kiesett nem héber írású szó utáni „,;”); 1 hely a `kiadasok.tsv` leírása („jelölt alakban” = megjelölve). Mellék-lelet: a 61 kereszthivatkozásos sor a 3. és a 6. szakaszban is teljes táblában áll. A javaslat (külön olvasói-indoklás tábla hash-kulccsal; a kettőzés megszüntetése; helyben javítás a B56-ban és a kiadástörténetben) és a mérés: `side-session-notes/local_5140778b…/F241.5b_MINTA91_meres.md`.

**KONYV (kész, `51bd1fa1`).** A „Zef 3:9” a döntésnapló `forras_kereses` mezőjéből jön (a Károli-KH forrásverse); a lapgen eddig „úgy, ahogy az adatban” tette ki (N195). Javítás: a normalizáló tábla meglévő `Forrás-alakok` oszlopa (a Sof sorban `Zef`), a B63-modul olvassa, a `kereszthiv._igehely` a tábla rövidítésére cserél, ismeretlen könyvnév BemenetHiba (a kódban alias nincs, GK-17). A tábla hash-ét rögzítő `adat/thayer_vers_jelentes.tsv` újragenerálva (`vers_jelentes.py --ts 2026-11-11`): csak a fejléc változott. A mérce B63/B21 hash-sora: `e7d93251`. Az ISTENTISZT-001 lapján előtte/utána: a KONYV-találat 2 → 0, a diff a 4 „Sof 3:9” sor és a blokkok `ts=b:` hash-e.

**LISTA_NEVELO, MUNKASZO (mérve, a javítás új szöveget kér: ⛔ az integrátorhoz).** A 9 ISTENTISZT-hely: 6 a 2.1 tábla Kulcsszó oszlopa (Károli-szavak, a jóváhagyott régi lapon is így), 3 a Funkció cella (B03/B46 `funkcio`, kézi kifejezés); a 10. és a HAMART-001 egyetlen LISTA_NEVELO-ja: B66 `kolofon.ertek.kriterium` („a lap elején áll”). A MUNKASZO mindkét lapon: B65 `irod_adat` „Lap teljesség-mérése” (B05/B06).

**A HAMART-001 és az `ellenoriz` 11. szabálya (D13 (e)).** A HAMART-001 új lapja: BUKÁS 2 (a fenti MUNKASZO és LISTA_NEVELO). A 11. szabály a lapon álló `minosites`/`alatamasztas` rést a régi generátor (`lexikon_general.res_torzs`) szövegével veti össze: a 99 vizsgált hely mindkét változatban azonos, soronként azonos tartalommal; az eltérés megfogalmazás, forráslista és a proveniencia-sor olvasói alakja. Tartalmi veszteség nincs. A szabály a régi generátor fogyasztója: az új generátor lapján (F241.7-től a `lexikon/`-ban) minden résen SÉRTÉST adna. **Gazdája: az F241.7 első lépése** (átkötés: az új generátoron a rés-forrás egyezést a GK-07, a GK-27 és a `regresszio.py` méri). A HAMART-001 regressziója (`--teljes`) a KONYV-javítás után: RENDBEN, engedély nélküli diff-sor 0.

**A D11 (1) kapuinak munkalistája** (`side-session-notes/local_5140778b…/F241.5b_szokincs_munkalista.tsv`): a próbalista (a MINTA- és a MUNKASZO-kapu mintái + a forrásmérés belső szavai) a B66-ban 99, a B65-ben 16 sort talál (160 találat; „lánc” 86, „szónézet” 16); a névtábla-identitás 77 sor (45 `ok_cella`-másolat). A kapuk a javítással együtt kerülnek be (különben a teszt bukik); a szakszavak olvasói megfelelője ⛔ az integrátornál.

**A brief határán túl javítva:** `konkordancia/Konyv_normalizalo_tabla.tsv` (egy cella, a Sof sor `Forrás-alakok` mezője; gépies, a tábla meglévő oszlopa) és a mérce `naplok/F218_referencia.tsv` hash-sorai.

**Lapgen-futás:** három, egymás után (ISTENTISZT-001 előtte, HAMART-001, ISTENTISZT-001 utána), előtte a `python.exe`-lista (3 folyamat, a legnagyobb 296 MB, lapgen-méretű nem). Tesztek: `futtat.py kereszthiv` 18/18.

*Proveniencia: `scope=general.py --cel lexikon2 --id ISTENTISZT-001 / HAMART-001 (repón kívül) → olvasoi_kapu.lap_meres; ellenoriz.res_elvart_es_tenyleges (HAMART-001 minosites, alatamasztas); a B65/B66 minden során a próbalista; regresszio.py --id HAMART-001 --teljes | forras=a munkafa (6bdff88e → e7d93251) | ts=2026-11-24`.*

## A1 — a kész lépések külön PR-ban (F241.0–F241.5, az F241.5b 1. menetével)

*2026-11-24 · `claude-opus-5-5` (kért: `opus`, egyezik) · ág: `claude/f241-a1`, a `claude/f241a-kiadasi-ut` `99ff3d6a` állapotából · a szerkesztő 2026-11-24-i döntése szerint („Igen, így”) a kész lépés külön kis PR-ként rögtön a main-be megy; a #841 a maradékot viszi.*

**A main behozása:** `ecb8cf36`, ütközés nélkül (`5135978d`).

**Mérés a behozás után.** `PARDES_DATUM=2026-11-13 general.py --cel lexikon2 --id HAMART-001` + `regresszio.py --id HAMART-001 --teljes`: RENDBEN, engedély nélküli diff-sor 0. `lapgen/tesztek/futtat.py kolofon szerkezet futas kereszthiv kapuk bemenet szoveg s9_hatastortenet regresszio`: 172 teszt, 1 bukás (`teszt_kapuk.Leltar.test_gk_a11_a14_a15_b5_b8`: legalább egy „fordításra vár” jelet várt az ISTENTISZT-001 lapján; az F241.5 óta 0 a jel, ez a brief 5. pontjának 1. feltétele). Javítva (`0c954255`): a teszt 0 jelet vár; a jelölés mechanizmusát a `teszt_szocikkek.py` őrzi. Utána `futtat.py kapuk`: 19/19 (3 kihagyva). `teszt_olvasoi_kapu.py` 80/80, `teszt_generalt_nezetek.py` RENDBEN, `teszt_muhely_allapot.py` 36/36 (az F241.3-ban jelzett HAMART határ-frissességi bukás a main F0.30-ával megszűnt), `feladatok.py ellenoriz` 0 hiba, `generalt_nezetek.py --ellenoriz` rendben.

### A1 független ellenőrzés

*`fuggetlen-ellenor` (`claude-fable-5-2`, a szerepfájl `model` mezője `fable`: egyezik) · tartomány: `ecb8cf36..0c954255` · szint: `teljes` · lapgen-futást nem indított (a gépen egyszerre egy lapgen-futás). Eredmény: ELTÉRÉS, 9 tétel.*

**Rendben (az ellenőr saját lekérdezésével):** a main lapjai a régi úton (statikusan: `ATALLT_MOTIVUMOK` üres, a `--mod` a régi úton nem olvasott); a GK-27 NINCS_LAP / NINCS_ATNEZES / ELAVULT ágai; a 9 commitolt lap minden címe leképződik (`lapszakasz.py`, `REGI_CIMEK`); a D14 (b)–(d) és a „); ” mondathatár (`licencek.tsv`: egy sor, 66 × 10 mező mindkét oldalon); a 32 fordítás (csak hozzáfűzés, 12 oszlop, a kulcsok és a forrásszövegek a konkordanciából, nyelvközi egység: „Név”, „hirdet”); a mérce öt hash-sora és tíz engedélysora; a tesztjavítás; D1–D16 (nincs ellentmondás); A1–A6; adattáblában törölt sor nincs.

**Nem ellenőrizhető az ellenőr korlátja miatt:** a CI a fejre (a PR után fut); a `forras_hash` SHA-1-e (az `ellenoriz.py` 13. szabálya: a session futása, a CI E1-e); a bájt-egyezés a main G01-útján (a CI E28-a).

| # | Eltérés (súly) | Hely | Kimenet |
|---|---|---|---|
| 1 | A visszaút `--ir` / `--ellenoriz` módja `KeyError`-ral elszáll (`CEL_FAJL['lexikon_regi']`); a `--cel lexikon --id <régi lap> --ir`, a `--cel mind --ir` is; a SEMA 2.19 parancsa és az `ellenoriz.py` javítási üzenetei ezt írják elő (súlyos) | `eszkozok/general.py:2004` | **javítva**: a marker-fájlos élesítés kizárásában a `lexikon_regi` is; teszt: `teszt_futas.Celnev.test_a_visszaut_ir_es_ellenoriz_modja` |
| 2 | GK-27: egyező `lap_commit` mellett a kézi bemenetek lenyomata nem mér, a Kolofon hamisan „jóváhagyta” mondatot kaphat, ha a lap még a jóváhagyott, de a kézi próza vagy az adat a munkafán változott (súlyos az F241.7-re) | `eszkozok/lapgen/bemenet/jovahagyas.py:136-138` | **javítva**: a lenyomat minden ágon mér; FRISS csak egyező `lap_commit` és egyező lenyomat mellett; teszt: `teszt_kolofon.Frissesseg.test_egyezo_lap_commit_de_valtozott_kezi_proza` |
| 3 | Licenckapu: a saját mondatú források (LSJ, OSHL, tW) kimaradnak a mondatszintű mérésből; az LSJ előírt szövege nincs a sablonmondatban, a tW-nél az URL alakja eltér (közepes) | `eszkozok/lapgen/szamitas/kolofon.py:231`; `konfig.py:211-213` | **az integrátor döntése (D20, a #841 írja be):** nem kivétel; a licencszöveg szó szerint a sablonmondatban, a kapu méri — végrehajtás a #841-ben; a main lapjait nem érinti (régi generátor) |
| 4 | Az átállás jelzője a lap léte, kapu nélkül; `--cel lexikon` `--id` nélkül hívási hiba, holott a sablon 6 és a MUNKAMENET C1 így írja elő (közepes) | `eszkozok/general.py:1869-1873`; `lapgen/fo.py:165` | **javítva** a második fele: `--id` nélkül, amíg egy motívum sem állt át, a régi generátor fut (teszt: `Celnev.test_id_nelkul_a_regi_generator_az_atallasig`). Az első fele (kapu: commitolt új generátoros lap ⇒ `ATALLT_MOTIVUMOK`-tag) az **F241.7 bemenete**: az új generátoros lap a `lexikon/`-ba csak az átállás commitjával kerül; ma ilyen lap nincs |
| 5 | Lenyomat: az `elutasitasi_okok.tsv` 15 `*` azonosítójú sora (a lapra kerülő kézi címke és megjegyzés) kívül esik (kicsi) | `jovahagyas.py:79` | **az integrátor döntése (D20):** a 15 kézi sor a jóváhagyás tárgya — végrehajtás a #841-ben, az F241.7 előtt |
| 6 | Az `ell_visszhang` V4 ága a „4.11.” számhoz kötött; az új szerkezeten a tábla a 9. szakasz „Ókori fordítások: Ószövetség” alcíme alatt áll (kicsi, régebbi hiba) | `eszkozok/olvasoi_kapu.py:1507` | **javítva**: a V4 az alcím alatt is mér; a 9 commitolt lapon az `--osszes --reszletes` kimenet előtte/utána bájtra azonos (693 sor), az új HAMART-001 lapon V4: 0 |
| 7 | SEMA 2.14: a cím- és doménsorok `allapot`-ja `sonnet`, az F241.5 32 sora `opus` (kicsi) | `adat/SEMA.md:822` | **javítva**: egy mondat a 2.14-ben |
| 8 | D13 (d): a döntés „teljes könyvnév”, a megvalósítás a normalizáló tábla rövidítése („Sof 3:9”) (kicsi) | `lapgen/bemenet/konyvek.py:21-33` | **az integrátor döntése (D20):** a „Sof” helyes; nincs teendő |
| 9 | A brief fejléce: `ag`/`pr` a #841-é; az `ir`-ből hiányzik a `licencek.tsv`, a `Konyv_normalizalo_tabla.tsv`, a `proza_1a.py`, a `muhely_allapot.py` és a két `naplok/F218_*` tábla (kicsi) | `F241_GENERATOR_UJ_C_BRIEF.md:11-16` | **az integrátor döntése (D20):** az `ir` bővül, a #841 írja (a fejlécet és a döntésfájlt a #841 ága írja, az A1 nem nyúl hozzájuk) |

Mellék-megjegyzések az ellenőrtől (nem eltérés): a jelentés F241.0 szakaszának „a Workflow-fájlok csak a `general.py --cel lexikon`-t hívják” mondata pontatlan, a `.github` a `generalt_nezetek.py`-t hívja; az N261 a műcímet a sor szövegéből törli, így az Irodalom felsorolás-soraiban egyetlen sor-alapú ellenőrzés sem látja. Az ellenőr egy elrontott parancsával a repón kívül (`%TEMP%`) létrehozott egy ideiglenes fájlt; a session törölte.

**Javítókör (egy):** a technikai pontok (1, 2, a 4. második fele, 6, 7) javítva, külön commitokban (`790d2abc`, `80278c3d`, `9d07dfdb`, `cffd117c`); a négy tartalmi pont (3, 5, 8, 9) az integrátor 2026-11-24-i döntése szerint (D20) nem az A1-ben, hanem a #841-ben hajtódik végre — az A1 a main lapjait nem változtatja (a commitolt lapok a régi generátorral készülnek, `ATALLT_MOTIVUMOK` üres). A 4. pont első fele (kapu az átállás jelzőjére) az F241.7 bemenete. Az ellenőrzés után: `teszt_olvasoi_kapu.py` 80/80; a lapgen-tesztek és a teljes `push_elott` eredménye a PR leírásában.

## F241.5b — 2. menet, (1): a 91 MINTA-hely a D15 szerint

*2026-11-24 · `claude-opus-5-5` (kért: `opus`, egyezik) · alap: `99ff3d6a`.*

**Eredmény.** Az ISTENTISZT-001 új lapján a MINTA 91 → 1; a maradék a BDB „arab,;” (l. lent). A HAMART-001 regressziója `--teljes`, hash-őrrel: RENDBEN (0 engedély nélküli sor).

**(1) Olvasói-indoklás tábla (B76, `adat/olvasoi_indoklasok.tsv`, SEMA 2.74).** 10 sor (az ISTENTISZT-001 10 egyedi indoklása), kulcs: a lapra kerülő indoklás-szöveg SHA-1-e (12 jegy). A mondatok a D15 (1) szerint, minimális cserével: a „A hely kereszthivatkozás nyomán került a jelöltek közé.” zárómondat elmarad (37 sor; a „Nincs meg a formula a versben: …” rész marad); „a fölérendelt fogalomhoz tartozik” → „a tágabb körbe tartozik” (7 szöveg); „az invokáló szerkezet” → „a segítségül hívó szerkezet” (Zsolt 99:6); a „Jogi fellebbezés:” címke elmarad (ApCsel 25–28, 6 sor). A `jeloltek.tsv` érintetlen. A lapgen (`bemenet/olvasoi_indok.py`) a 3. (`vizsgalt.py`) és a 6. szakasz (`kereszthiv.py`) Indok cellájában az olvasói alakot teszi ki (Kezi, B76 `olvasoi_indoklas`); a cellakezdő ok elhagyását (`ok_ismetles`) a lapra kerülő szövegen méri.
- **Kapuk (betöltéskor, a D17 szerint):** szókincs-kapu az olvasói alakon (`lapgen/szokincs.py`): a szűkített tiltólista (`SZAKSZO`: gerinc, token, proveniencia, kutatói hozzárendelés, „Szövegigazolás nélkül”, jelölt) és a névazonosság (`MASODIK_NEV`: egy fogalom második neve hiba — „fölérendelt fogalom” a lapon bevezetett „tágabb kör” helyett, „invokáló szerkezet” a „segítségül hívó szerkezet” helyett); a „tágabb kör” név a sablontábla `fej.tagabb` sorából jön, más „tágabb …” alak hiba; árva hash (a motívum egyik élő indoklására sem mutat) hiba. A D15 cseréinek indoka így a névazonosság (D17 (2)).
- **Technikai döntés (a D15 „ha … nincs olvasói alakja, a generálás megáll” olvasata):** olvasói alak nélkül az indoklás akkor áll a lapon, ha átmegy a szókincs-kapun; ha nem, a generálás megáll az (azonosító, igehely, hash) megnevezésével. Indok: a tiszta indoklás olvasói alakja betűre ugyanaz volna (a HAMART-001-nél több száz sor), a kapu ugyanazt méri. Ha az integrátor minden lapra kerülő indoklásra kézi sort kér, a `lapra` egy sora változik.
- **Egy szólista:** az `olvasoi_kapu.MINTA_SZAKSZO` a `lapgen.szokincs.SZAKSZO` (teszt őrzi); a lap minta-ellenőrzése a második nevet „egy fogalom második neve” üzenettel jelzi (a régi f194-minta így is hibát ad). A szűkítés után az ISTENTISZT-001 MINTA-értéke 1, a HAMART-001-é 0 (újramérve).
- **Jóváhagyás tárgya:** a B76 a `konfig.JOVAHAGYAS_BEMENETEK`-ben (motívumra kulcsolt kézi adat). A lenyomat táblánál ezentúl csak akkor veszi a fejlécet, ha a motívumnak van sora (`jovahagyas._motivum_resz`): így az új tábla nem avultatja el a sor nélküli HAMART-001 jóváhagyását. Az ISTENTISZT-001 lenyomata változik (B76, B56) — az F241.7 nézése ezt fedi.

**(2) A kettőzött tábla egyszer (D15 (2)).** A 3. szakasz TSK- és Károli-csoporttáblája helyett egy mondat: „A kereszthivatkozásból vizsgált 61 sor (TSK-ajánlás 19 és Károli-kereszthivatkozás 42) a [6. Kereszthivatkozások](#6-kereszthivatkozások) szakaszban, a Minősítés táblájában áll.” (új sablonsor `k3.kh_masutt`, `dontes=var`: a ⛔ (4) csomagjában megy az integrátorhoz). A csoportok számai („A jelölés forrása” sor, a szakasz kapuja) változatlanok; a jegyzetek belső sorszáma és a közös forrásmegjelölés csak a kiírt sorokból számol. **A HAMART-001 arany lapjához mérve:** a szakaszrend azonos (a 3. és a 6. szakasz mindkét lapon áll, a régi arany lapon is kettőzve: 99 sor) — a javítás a HAMART-001 új lapját is érinti (a 3. szakaszból 99 sor kiesik, egy mondat belép): lapszerkezet-változás, az **F241.10 változáslistájába** kerül. Teszt: a 3. szakasz kereszthivatkozásos sorai pontosan a 6. szakasz elutasított és nyitott sorai (mindkét mintalapon), és a 3. szakaszban nincs csoporttábla, a hivatkozó mondat egyszer áll.

**(3) Helyben (D15 (3), (5)).** `elutasitasi_okok.tsv`: „(a fölérendelt fogalom felé)” → „(a tágabb kör felé)”, „nem az invokáló szerkezetben áll” → „nem a segítségül hívó szerkezetben áll”; a B56 `cimke`/`megjegyzes` minden sora a szókincs-kapu alatt (betöltéskor). `kiadasok.tsv` (ISTENTISZT-001, 1. kiadás): „jelölt alakban áll” → „megjelölve áll”. Mindkettő split/join, az eredetivel összevetve.

**(4) BDB „arab,;” — nem javítottam, gazdát kér.** A forrás a fordított BDB-szöveg (`adat/forditasok.tsv`, `adat/bdb_szakasz_hu.tsv`): a fordításból a nem héber írású (etióp, arab) szó kiesett, az írásjel maradt. Ezt a két fájlt most a #821 (F240, `lxx-bdb-adatjavitas`) ága írja; két ág nem írhat egy fájlba. Javaslat: a #821 merge-e után a 218c javítja (a `bdb_jelolt/forras_javit.py` szabályával), vagy a #821 kapja. A `forditasok.tsv`-ben 117 „,; ” jel áll, ebből a kiesett szó utáni árva jel külön mérendő.

**Változáslista az F241.7-hez (ISTENTISZT-001):** a 10 olvasói indoklás; a 3. szakasz hivatkozó mondata a 61 soros tábla helyett; a B56 két megjegyzése; a Kolofon kiadástörténetének „megjelölve” szava. **Az F241.10-hez (HAMART-001):** a 3. szakasz hivatkozó mondata a 99 soros tábla helyett.

**Mérce:** `naplok/F218_referencia.tsv` (B56, B48 `kiadasok.tsv`, B66, B68 hash-sora; új B76 sor) és `naplok/F218_elteres_engedely.tsv` (S9A-D15-T001…T089, S9A-D15-MONDAT, S9A-D15-J01…J09; a S9A-FORRAS, S5-FORRAS, S5-RES-FORRAS, S5-PROV új hash-e; az ISM3-URES-REGI 1 → 2; a S9A-KIEJTES törölve: a sora a kiesett táblában állt).

**Lapgen-futás:** három, egymás után (ISTENTISZT-001 előtte és utána, HAMART-001), előtte a `python.exe`-lista (két másik session BDB-szkriptje, lapgen-méretű nem).

*Proveniencia: `scope=general.py --cel lexikon2 --id ISTENTISZT-001 / HAMART-001 (repón kívül) → olvasoi_kapu.lap_meres; regresszio.py --id HAMART-001 --teljes | forras=a munkafa (99ff3d6a + a menet változásai) | ts=2026-11-24`.*

## F241.5b — 3. menet: az (1) lezárása (#855) és a (2) rész (D16 (a)–(c))

*2026-11-24 · `claude-opus-5-5` (kért: `opus`, egyezik) · ágak: `claude/f241-5b-1` (#855), `claude/f241-5b-2` (a #855 fejéből).*

**Az (1) lezárása (#855).** A lapgen „szabad” jele után (az integrátor, az A1 futásai után) a két lap a D17-es kóddal újragenerálva (repón kívül): ISTENTISZT-001 MINTA 1 (az ismert BDB „arab,;”, a #821 fájlja), a HAMART-001 regressziója `--teljes`, hash-őrrel RENDBEN (0 engedély nélküli diff-sor). A menetben talált hiba (javítva, `dca97f1b`): a `teszt_szerkezet` GK-01 próbája (adatútvonal csak a jegyzékből) a B76 hibaüzenetének `adat/…tsv` literálján bukott; az (1) tesztköre a `szerkezet`-et nem futtatta. A D18 (a kiadási minimum) a #855-ön: döntésfájl, a brief lépéseinek jelölése, N-F241a. A main közbeni számkiosztása (N-F231a → N247) miatt a #855 a main-re igazítva (merge, a brief egy sora).

**(2) (a) Kolofon (D16 (a)).** `kolofon.ertek.kriterium`: „A lap elején áll ([…](#…)).” — mondat; a LISTA_NEVELO kapu eddig a kisbetűs névtöredéket mérte (mindkét lapon 1).

**(2) (b) Irodalom (D16 (b)).** `olvasoi_nevtabla.tsv` `irod_adat` két sora (a teljességmérés két naplója): „A szócikk teljességmérése”, `eredet=uj`; a MUNKASZO kapu eddig mérte (mindkét lapon 1).

**(2) (c) A névelő-kapu a cella típusa szerint (D16 (c)).** Technikai döntés: a szabály (minta és elembontás) egy helyen, `lapgen/nevelo.py`; a lapgen a kész lap fajta-térképén méri (a névelő karakterének fajtája dönt: idézet és kézi próza mentes, sablon BUKÁS, a lap nem íródik ki), az alakosztály-kapu után; az `olvasoi_kapu.ell_lista_nevelo` ugyanazt a szabályt használja (a régi és az új 81 lapon, 1091 találaton azonos), és ha a mérő a fajta-térképet átadja (`lap_meres(..., mentes=nevelo.mentes_fv(sorok))`), a mentes elem ott sem mérődik. A Markdown-ág a kiadott lapon a 11. szabály átkötésével együtt dől el (F241.7).

| Lap | LISTA_NEVELO (fajta nélkül → fajta-térképpel) | MUNKASZO | MINTA | sablon-névelő (lapgen-kapu) |
|---|---|---|---|---|
| ISTENTISZT-001 | 9 → 8 → 0 (a 8 mind idézet — Károli-szó — vagy kézi kifejezés; a Kolofon az (a)-val javult) | 1 → 0 | 1 (BDB „arab,;”) | 0 |
| HAMART-001 | 1 → 0 | 1 → 0 | 0 | 0 |

**Mérce:** `naplok/F218_referencia.tsv` (B65, B66 hash-sora), `naplok/F218_elteres_engedely.tsv` (S8C-UJ-12, ISM-KOLOFON, S8D-UJ-10 új hash-e). A HAMART-001 regressziója `--teljes`: RENDBEN (0 engedély nélküli diff-sor).

**Változáslista:** F241.7 (ISTENTISZT-001) és F241.10 (HAMART-001): a Kolofon „Negatív kritérium” cellája mondat; az Irodalom és a Kolofon forrástáblájában „A szócikk teljességmérése”. Generált blokk (DT933 (1): változásjegyzék-sor, új nézés nem).

**Tesztek:** `futtat.py kolofon nevelo szerkezet kizart kereszthiv bemenet vaz festek kapuk olvasoi_indok regresszio`; `teszt_olvasoi_kapu.py` 80/80, `teszt_f194_szopar.py` 19/19, `teszt_kesz_lap_hamart.py` 66/66.

**Lapgen-futás:** négy generálás (a két lap az (1) és a (2) kódjával) és két in-process mérés, egymás után; előtte a `python.exe`-lista (egy `ellenorzes/futtat.py`, lapgen nem).

*Proveniencia: `scope=general.py --cel lexikon2 --id ISTENTISZT-001 / HAMART-001 (repón kívül) → olvasoi_kapu.lap_meres (fajta-térképpel és anélkül, lapgen.fo.lap_keszit); regresszio.py --id HAMART-001 --teljes | forras=a munkafa (02046e23; 20d16985 + a mérce) | ts=2026-11-24`.*

## F241.5b — 4. menet: a (2) licencmondatai (D20 (1), D21, D22) és a #855 main-re igazítása

*2026-11-24 · `claude-opus-5-5` (kért: `opus`, egyezik) · alap: `claude/f241-5b-2` `9d1339e5`.*

**#855.** A main-re igazítva az A1 (#860) után (`47083035`): két ütközés — `teszt_kapuk.py` (a main „0 fordításra vár” állítása marad), `F241_jelentes.md` (mindkét szakasz). A diff ezután csak az (1) rész (27 fájl). A CI E5-je az átadó két régi címsorán bukott (az átadó 3. menetbeli átírása cserélte őket): `TÖRLÉS-SZÁNDÉKOS:` jelölő commit (`14d39d2a`, a fa változatlan); helyben az E5 üres.

**D20 (1).** A Kolofon saját mondata (`kolofon.megjeloles.lsj`, `.twot`, `.tw`) a licencleltár `kotelezo_megjeloles` mezőjét szó szerinti idézetként hordozza (`{megjeloles}`, `lathato`); a megjelenítő `{megjeloles}` nélküli sablonsornál megáll (SablonHiba). A licenckapu `sablonos` kivétele megszűnt: a saját mondatú forrás mezőjét is mondatszinten méri (`licenc_hianyok`). A tW-leltár mezője a LICENSE.md szó szerinti mondata („… available from unfoldingword.org/utw”; a korábbi `https://www.`-alak és a zárójeles megjegyzés nem volt szó szerinti, a megjegyzés a `megjegyzes` oszlopba került). A tW- és a TWOT-mondat a lapon változatlan.

**D21, D22 (az integrátor döntései, a D22 a szerkesztő szavával).** Az LSJ „[date of access]” helyén 2026-09-07, az adat letöltésének napja (`konkordancia/lexikonok_nyers/README.md`); a kötelező mondat után a lap saját mondata: „Az adat Eliran Wong biblematedata-moduljából származik, letöltve 2026-09-07.” (származást nem állít; a #858 összevetése szerint tartalmilag igazolt, de átdolgozott, ezért D22: az előtag „… Perseus Digital Library (`lexica` repó), átdolgozott változat, CC BY-SA 4.0.”).

**Változáslista (Kolofon, mindkét lap):** az LSJ-sor új szövege (az előírt Perseus-mondat, a letöltési út mondata, „átdolgozott változat”).

**Mérce:** `naplok/F218_referencia.tsv` B01 és B66 hash-sora; `naplok/F218_elteres_engedely.tsv` S8D-MEGJ-1 (az új LSJ-sor hash-e, az ok kiegészítve).

**Mérés (gépsorral, `eszkozok/gepsor.py`):** HAMART-001 és ISTENTISZT-001 `general.py --cel lexikon2` repón kívülre; `regresszio.py --id HAMART-001 --teljes`: RENDBEN (0 engedély nélküli diff-sor); `futtat.py kolofon` 29/29; az ISTENTISZT-001 Kolofonja: a három mondat szó szerint, „[date of access]” nincs. Lapgen nélkül: `futtat.py szoveg szerkezet nevelo` 45/45. **Szabálysértés (jelezve az integrátornak):** a lapgen nélkülinek hitt körben a `teszt_regresszio` `Szamlalok` osztálya két mintalapot generált gépsor nélkül; kár nem történt.

**(3) előkészítés:** a „lánc”/„szónézet” sablonsorok lapon-mérése (a használt sablonkulcsok számlálása in-process): 43 sor (27 „lánc”, 16 „szónézet”), a munkalista az átadóban hivatkozott jegyzetfájlban. A TEREMT-001 a main-en az új generátorral nem generálható (B47: a kézi forrása a #820-on), nem mérve.

*Proveniencia: `scope=general.py --cel lexikon2 --id HAMART-001 / ISTENTISZT-001 (repón kívül) → regresszio.py --teljes; lapgen/tesztek/futtat.py kolofon; in-process fo.lap_keszit (ISTENTISZT-001, HAMART-001) a sablonkulcsok számlálásával | forras=a munkafa (claude/f241-5b-2 + a 4. menet commitjai, 04c998e0) | ts=2026-11-24`*

## F241.5b — PR-C: a három lap hamis LSJ-mondata (2026-11-24)

*Végrehajtó: `claude-opus-5-5` (kért: `opus`, egyezik). Döntés: D23.*

- **Gyökér:** a 4.8 görög része két hamis mondatot írt: a „nem ad adatot” a lexikon hivatkozástáblájának hiányából következtetett, a „csak az alapigére utal” a modul Strong-mondatából (pótszöveg, nem LSJ). Mérés: `naplok/LSJ_HIBAOSZTALYOK_2026-11-24.md`.
- **Javítás (a generátorban, kimeneti csere nélkül):** új bemenet B77 (`adat/lsj_forras_javitas.tsv`); a csonk-regex megszűnt; szülőszócikkes eset csak a tábla `perseus_szulo` sora (a mai adaton a régi regex 36 találatából 35 `perseus_csere`, 1 `nincs_szocikk`, 0 `perseus_szulo`); a javítás-sor `modul_hash`-e őr (eltérésnél BemenetHiba). Sablonsorok a D23 szerint; a négy csonk-sor megszűnt.
- **Kapu (a hibaosztály második előfordulása ellen):** a tesztek (`teszt_szocikkek.NyelviHatterGorog`, 6/6) a két lapon az igaz mondatot rögzítik, és tiltják a „nem ad adatot”, az „alapigére utal”, a „laphoz” fordulatot és a nyers modul-szöveget; a döntés szerkezetileg csak a B77-ből jöhet.
- **Mérve (gépsorral):** ISTENTISZT-001 4.8: „*Ez a szócikk az LSJ-szótár anyagát nem dolgozza fel; a rokon szavak közül ezekhez van LSJ-szócikk a lexikon adatai között: καλέω (kaleó).*”; HAMART-001: „*Ez a szócikk az LSJ-szótár anyagát nem dolgozza fel.*” HAMART-001 regresszió: a saját eltérés kettő (a 4.8 mondata: `S4-LSJ-D23`; a 4. szakasz forráslistája a B77-tel: az `S3-FORRAS` hash-e a mérce-frissítés után igazítandó); a hash-őr a main-en a ma bejött adatjavítások miatt piros (a kapu-session frissíti).
- **Nem javítottam:** az ISTENTISZT-001 kézi prózájának 1140. sora („Az ἐπικαλέω LSJ-szócikke maga csak átirányít…”, `motivumlog/lexikon_pilot/ISTENTISZT-001_TUDOMANYOS.md`) jóváhagyott rész: az F241.7 nézési csomagjába kerül, javasolt mondattal: „Az ἐπικαλέω LSJ-szócikke önálló: elsőként a »megidéz egy istent (áldozathoz, eskü tanújául), segítségül hív« jelentést adja; a καλέω alapige szócikke a fenti.” A szülőszócikk-jelzés „a(z) X” névelője marad: a jelzés kézi adatmező, a lapon való feloldása kimeneti csere volna, és a három lapon nem jelenik meg.

## F241.5c — 3. gyökér, PR1: a szótári szöveg javítótáblája és a nyersjel-kapu (2026-11-30)

*scope=F241.5c PR1 | forras=meres_m.py (KULSO_ATNEZES, `--alap` nélkül) a TEREMT-001 lexikon2-lapján (az ág + #820 + a két helyi kerülő, a #917 utáni main-nel); visszaeses_kapu.py; a teljes adat bejárása a gerinc útján | ts=2026-11-30*

**Mért lelet.** A TEREMT-001 83 ellenőrzött tételéből **50 megszűnt / 33 maradt** (előtte 43 / 40); a PR1 hét tétele (O62, O63, O64, O65, O68, O80, O81) megszűnt, az O78 egy találata („status constructus”) a D41 szerint elvetve. A visszaesés-kapu a kiadott laphoz képest egy növekedést mutat: MOTIVUM_ID FIGY 1 → 2 (külön tétel); a ZAROJEL 0 → 1, az ANGOL_SOR 1 → 2 és a FORDITASRA_VAR 0 → 1 megszűnt (az utóbbi oka a 2. szakasz sablonmondata volt, nem az O68: D42).

**A nyersjel-kapu hatóköre (D43).** A teljes adaton (a gerinc útján, a B78 javításai után) a nyersjel-kapu 1737 szótári szócikket érint: Thayer 849 az 5426-ból (páratlan zárójel 566, „[ET]” 239, „,;” 122, tapadás 4), BDB 888 a 8090-ből (páratlan zárójel 723, „,;” 224); egy szócikk több fajtában is számít. A kapu ezért kiadási módban BUKÁS, munka módban figyelmeztetés.

**Modell.** `claude-opus-5-5` (kért: Opus).

**Döntések:** D39–D43. **Kiadott lapra szóló javítás** (E1–E7, ISTENTISZT-001 és HAMART-001): a PR-leírás régi/új táblájában; a `lexikon/` alatti lapok nem változnak.

## F241.5c — 3. gyökér, PR2 (O40, GK-02) és a MOTIVUM_ID (2026-11-30)

*scope=F241.5c | forras=meres_m.py (KULSO_ATNEZES, `--alap` nélkül) a TEREMT-001 lexikon2-lapján (az ág + #820 + a két helyi kerülő); visszaeses_kapu.py mindhárom lapon; a #919 előtti main (b88b44c2) lexikon2-lapjai összevetésként | ts=2026-11-30*

**Mért lelet.** A TEREMT-001 83 ellenőrzött tételéből **51 megszűnt / 32 maradt** (a PR2-vel az O40 is megszűnt). A MOTIVUM_ID javítása után a TEREMT-001 visszaesés-kapuja **RENDBEN**: egyik kategóriában sincs több találat, mint a kiadott lapon. A MOTIVUM_ID a másik két lapon is csökken (HAMART-001 6 → 2, ISTENTISZT-001 5 → 0).

**A MOTIVUM_ID.** A 8. szakasz két összegzője (a kapcsolatok és a nyitott jelöltek motívumonként) a másik motívum azonosítóját írta; most az olvasói nevét (B02 `ui_cimke`), ahogy a táblázat. Kapu: `lapgen/motivum_id.py` a kész lapon (kiadásban BUKÁS, munkában figyelmeztetés, a D43 mintájára). A HAMART-001 két maradék találata („(TEREMT-002)”, 6. szakasz) a döntésnapló kézi indoklásából jön: B76 olvasói alak kell hozzá (új szöveg, az integrátoré).

**Talált, nem e tételből:** a HAMART-001 és az ISTENTISZT-001 új generátoros lapja a kiadott laphoz képest a 218c PR1-e előtt is visszaesést mutat: HAMART-001 MINTA BUKÁS 0 → 1, MI_HANG BUKÁS 0 → 2; ISTENTISZT-001 ANGOL_SOR FIGY 1 → 2 (a #919 előtti main lapjain mérve ugyanígy). A záró listára.

**Modell.** `claude-opus-5-5` (kért: Opus).

## F241.5c — 3. gyökér, PR3 (#966): független ellenőrzés és javítókör (2026-12-01)

**Lelet: a `fuggetlen-ellenor` (Fable 5.2, `9537fabc..17ce61a9`, teljes szint) 4 ELTÉRÉST adott; mind a négy javítva egy körben.** A jóváhagyott P1–P5 szövegek és a D50 betűre egyeznek, a TSV-k épek (törölt adatsor 0, új 4), a D49 számcseréje a 428158b1 szerint helyes, a CI zöld; a lapon az öt új szöveg megvan, a régiek 0 találat.

| ELTÉRÉS | javítás |
|---|---|
| SEMA 2.57: a `mu` „a forrás alakjában”, a P5 magyar címet ír | a SEMA 2.57 `mu` sora: szerkesztői döntéssel olvasói alak is állhat (D44 (2)), a proveniencia és az `ellenorzes` ekkor a forrás alakjára szól |
| a `terv_lepesek.tsv` P2 `kesz` bizonyítéka ágnév | a hivatkozás „PR3 #966”; a `kesz` a merge-dzsel igaz |
| SEMA 2.74: a B76 „csak a belső szóban tér el”, a D50 igecsere | a 2.74 `olvasoi_indoklas` sora: a `dontes_ref` döntése szerinti szócsere is (D50) |
| a brief `ir` listájából öt adatfájl hiányzott | felvéve: `elutasitasi_okok`, `motivum_kapcsolatok`, `olvasoi_indoklasok`, `terv_lepesek`, `visszhang_tanuk` |

Megjegyzés (nem ELTÉRÉS, a szerkesztőhöz az integrátoron át): a P1 jóváhagyott szövegében „többször hozza a szót” áll, a D50 indoka szerint a görög fordítás nem „hozza” a szót; a `visszhang_tanuk.tsv`-ben a Jeromos más műcímei angolul maradtak (pl. 17. sor).

**Modell.** `claude-opus-5-5` (kért: Opus); az ellenőr `claude-fable-5-2`.

## F241.Z13 — egy mennyiség egy helyen (2. gyökér): a tesztbukások, a visszaesés-kapu és a lezárás (2026-12-01)

*scope=F241.Z13 | forras=`visszaeses_kapu.py <ID> --uj <lexikon2-lap>` és `olvasoi_kapu.py --reszletes` a három lapon (fej a852b2b9 kódjával generálva); `eszkozok/lapgen/tesztek/futtat.py`; `teszt_szerkezet` és `teszt_kesz_lap_hamart` a main-en (e0624ed1) is | ts=2026-12-01*

**Mért lelet:** a visszaesés-kapu a három lapon (HAMART-001, ISTENTISZT-001, TEREMT-001) a gazda 12 lapjain 5 ponton bukott; a javítás után mindhárom **RENDBEN**: 3 pont kódjavítással megszűnt, 2 pont 4 elfogadási sorral (a döntés nevével és a régi → új számmal) áll. A 264 tesztből a 598ad308-on 20 bukott (17 a main-ről örökölt, 3 az ágról jött); ezen felül a `teszt_szerkezet` 3 tesztje az ágon bukott (a main-en zöld), ezek is javítva. A main-ről örökölt `teszt_kesz_lap_hamart.test_kolofon_datum` a main-en is bukik (nem a lapgené, nem javítva). A gazda 12 „263/263 zöld” futása célzott sor volt; a **teljes lapgen-tesztsor a 251f17f0-n: 510 teszt, 8 bukás (1 hiba, 7 bukás), mind main-ről örökölt** (ugyanez a 8 a main-en, 6988e642, és az alapon, 94c401e1, is bukik; mind a 8 az F251 `adat/lapgen_ismert_bukasok.tsv`-jében áll): `teszt_szotari_nave` ×2, `teszt_dontes.test_a_melleklet_szerkezete`, `teszt_kapcsolatok` ×2, `teszt_kapuk.test_gk_a11_a14_a15_b5_b8`, `teszt_regresszio.test_mindket_lapon_egyeznek`, `teszt_resek.test_a_vitatott_pont_bekezdese_utan`. Az F251 a Z13 alatt bekerült a main-be; a beolvasztott fán (c50e784d) a `lapgen_teszt_kapu.py --futtat`: **510 teszt, 8 bukás, mind ismert, 0 új**. A listából **21 sor kikerült** (20 zöld lett, 1 eltűnt: a törölt s9 bájt-teszt), **8 maradt**. A `teszt_kapuk.test_gk_a11_a14_a15_b5_b8` mintája a bukás állandó részére szűkült (az assert-üzenet; a lapszöveg-farok az O115-horgony miatt az ágon más). A teszt a Kolofon „Sablon-megfelelőség” sorát várja, amely a main és az ág lapján sincs: besorolása (elavult teszt vagy lelet) a záró-listára.

### A visszaesés-kapu öt pontja (a gazda 12 lapjain → most)

| Pont | Lap, kategória | Régi → gazda 12 → most | Megoldás |
|---|---|---|---|
| 1. MEGHATAROZAS | HAMART BUKÁS | 0 → 1 → 0 | `olvasoi_kapu.ell_meghatarozas`: a sor eleji üres horgony (O115) a vizsgálat előtt lemarad; teszt: horgonnyal is mér, a hiányzó bekezdést továbbra is jelzi (`teszt_kesz_lap_hamart.test_meghatarozas_kapu`) |
| 2. MINTA „jelölt” | HAMART BUKÁS | 0 → 1 → 0 | `s5.magyarazat`: „a külön jelölt sorok” → „a külön sorok” |
| 3. LISTA_NEVELO | HAMART BUKÁS | 0 → 1 → 0 | 3. szakasz kizárt-tábla: n=1-nél a „Miért” cella a nem-csoportos `k3.miert.teljesseg[.halo]`; az önálló „Indok” cella mondatkezdő (`szoveg.mondatkezdo`); teszt n=1-re és n>1-re (`teszt_kizart.EgyVersesCsoport`, `Mondatkezdo`) |
| 4. VISSZHANG V6 | HAMART BUKÁS | 0 → 2 → 2, elfogadva | a sáv a táblasorban máshol (oszlop, címke) nem látszik, csak a „Mit mutat” mondatban: a döntés szerint a szöveg marad, elfogadási sor („táblasoronkénti sávjellemzés; az ismétlés a táblában rejlik, D55 O100 után”) |
| 5. ANGOL_SOR | HAMART 2 → 3, ISTENTISZT 1 → 3, TEREMT 1 → 2, elfogadva | — | mind műcím vagy forrásnév: jm.t15 Rövidítések (mindhárom lap), e2.ubs_magyarazat, Órigenész-műcím (ISTENTISZT); a HAMART Nave-altéma angol `title`-je a main lapon is így van (záró-lista: magyar fordítás vagy „angol eredeti” jelölés, DT991) |

A visszaesés-kapu a gazda 12 két HAMART-számpárjára (O91, D55 O100) nem mér kategóriát, így elfogadási sor nem írható rá; a régi → új pár itt áll (lent). A 9. szakasz címkéjéből a „(a láncbeli jelentéssel)” kiesett (0 találat a lapon), ahogy a döntés feltétele kérte. Az ISTENTISZT 8 LISTA_NEVELO-találata (régi lap: 32) idézett Károli-formula és a 13. szakasz két mondata, nem e tétel hibája és nem visszaesés.

### A tesztbukások besorolása

Alap: a 598ad308-on 264 teszt, 20 bukás.

| Bukás | Eredet | Rendezés |
|---|---|---|
| `teszt_kereszthiv` HAMART Minősítés (5,6,49,99) → (6,8,49,99) | ágról (O91, tartomány-átfedés) | elfogadva (integrátor), nem visszaesés |
| `teszt_s9 test_hamart_lxx_alapvonal`: árar 39/47 → 40/48, adámá 87/89 → 188/197, chámász 22/52 → 26/56 (chattát 252/266 és a sávok változatlanok) | ágról (D55 O100) | elfogadva (integrátor) |
| `teszt_szotari_karoli test_a_szamok_osszeadodnak` | ágról | a mai `s4.p14.hamis.cim` szövegéhez |
| gk_a10, csupasz „(H0127)” | main-ről | valódi lapi hiba, javítva (`s4.p6.tars`, `.ures`, `.nincs` felső indexszel) |
| gk_a12 (1Sám 3:26) | main-ről | nem hiba: a H0056 BDB-szócikkéből jön, a teszt jele elavult |
| Arnyekmondat ×2, ElavultThayer ×2 | main-ről | a kód árnyék-konstansai, ill. a szintetikus elavult sor igazítva; a lap nem változott |
| s9 Regresszio (bájt a régi laphoz) | main-ről | törölve (integrátor): a régi laphoz mért összevetés a visszaesés-kapué, a 9. szakaszt is lefedi |
| elavult tesztsztring ×10 (gk10, s9 ×3, lxx, hn16, kolofon ×4) | main-ről | a mai sablontáblához igazítva |
| `teszt_szerkezet` GK-08a ×2, GK-01 (a gazda 12 futásában nem szerepelt) | ágról (a main-en zöld) | javítva: `dataclasses.replace` névvel importálva (a main mintája), a 4.x pont horgonya `szoveg.osszetett_horgony`, a `DontesiUt.kerdesek` rés-azonosítója `KerdesRes` felsorolás; a `konfig.JM_SZOTARAK` két eleme névtábla-kulcs, nem megnyitott útvonal: kivétel a tesztben, indokkal |
| `teszt_kesz_lap_hamart.test_kolofon_datum` | main-ről (a main-en is bukik) | nem a lapgen tétele; nem javítva, a záró-listára |

### Talált hibák (a Z13-ban javítva)

GK-A10 (csupasz Strong-szám), `s9.lxx.szokasos(.szocsalad)` (a jóváhagyott átírásból kimaradt sor), az egységes felülvizsgálat-jel („*(a magyar fordítás itt még nem végleges)*”), a visszaesés-kapu öt pontja, a `teszt_szerkezet` három bukása.

### A külső átnézés (Sol) 10 pontja

| # | Pont | Állapot |
|---|---|---|
| 1 | egy mennyiség, egy hely: modellteszt | `teszt_kereszthiv.EgyMennyiseg` (b896f71d) |
| 2–3 | belső számítás-kettőzés | nem látható mennyiség, nem a Z13 tétele: a Z13 a lapon kétszer kimondott számot szünteti meg, a belső kettős számítás a lapon nem jelenik meg |
| 4 | O27 | ecd08db1 |
| 5 | O31 | ecd08db1 |
| 6 | O71 (a görög 4.6 nem ismétli a hébert) | 4dca6a04, `teszt_lxx` |
| 7 | 4.14 kulcsszólista kétszer | b896f71d (`s4.p14.kulcsszavak` elmarad) |
| 8 | O41 | cf2db6bf |
| 9 | O115 | 4dca6a04 |
| 10 | O112 | 4dca6a04 |

A commitok mind a fejben vannak (`merge-base --is-ancestor` ellenőrizve, gazda 12).

### Integrátori döntések a Z13-ban (a szerkesztő végső átnézéséhez)

Jogalap: a szerkesztő, 2026-11-30: „a jóváhagyottból jött hiba : te hagyod jóvá!”. Forrás: „szerkesztői döntés (az integrátor, a felhasználó felhatalmazásával)”.

| Döntés | Tartalom |
|---|---|
| O70 Jelmagyarázat | az A változat; „A szócikkben csak az a pont áll, amelynek van tartalma; a számozás ehhez igazodik.” |
| Sol 7. (4.14) | az `s4.p14.kulcsszavak` bekezdés elmarad, a `s4.p14.modszer` marad |
| 4.14 (A), (A1) | a bevezető két lelet-mondata elmarad; a `hamis.lelet` szám nélkül, a mögött-résszel marad; üres {mogott}-nál a mondat is elmarad; a törzs 0-t mondó címe elmarad, ha a bevezető „nincs” mondata kimondta |
| O32 maradék | a „Következtetés:” címke elmarad (`s4.p14.kov`, `kov.rejtettel`, `kov.megbizhato`, `s6.min.olvasoi.nincs`) |
| HAMART-számok | O91 (5 → 6 utalás, 6 → 8 saját hely) és D55 O100 (LXX-alapvonal) elfogadva, nem visszaesés |
| GK-A10 | `s4.p6.tars`, `.ures`, `.nincs`: a Strong-szám felső indexben |
| s9 bájt-teszt | törölve, a visszaesés-kapu méri |
| `s9.lxx.szokasos(.szocsalad)` | „Septuaginta: az összevetett verseken kívüli {nn} versből {x} versben ({p}%) is ez a szó áll [ez a szócsalád szerepel]; ez a szokásos fordítás, ezért önmagában nem lelet.” |
| felülvizsgálat-jel | egységesen „*(a magyar fordítás itt még nem végleges)*” |
| F250 után | `lapgen_terkep.py --ir` a merge után |
| visszaesés-kapu 1–5. | a fenti tábla szerint |

### Code-review (gazda 14, 2026-12-02)

*scope=F241.Z13 #983 | forras=`/code-review high 983` (a `gh pr diff 983` kódrésze: `eszkozok/**/*.py`, a tesztek és a sablontábla mellette) | ts=2026-12-02*

Négy lelet; 3 javítva, 1 elvetve. A javítás a három lapon nem változtat: a 2052de4d-n generált HAMART-001 és ISTENTISZT-001 lap a `ts` mezőn kívül bájtra egyezik a gazda 13 (c50e784d-körüli) lapjával (diff: 0 sor); a TEREMT-001-nek egy héber szava van, ott a szavankénti mondat a régi és az új feltétellel is elmarad. A „több szó, legfeljebb egy pár” esetre teszt: `teszt_lxx.Szavankent`.

*scope=general.py --cel lexikon2 --id HAMART-001, ISTENTISZT-001, TEREMT-001; visszaeses_kapu.py <ID> --uj <lap> | forras=2052de4d | ts=2026-12-02*

**Visszaesés-kapu a fejen (2052de4d):** mindhárom lap **RENDBEN**; az elfogadott növekedések: HAMART-001 ANGOL_SOR 2 → 3, VISSZHANG 0 → 2; ISTENTISZT-001 ANGOL_SOR 1 → 3; TEREMT-001 ANGOL_SOR 1 → 2 (a 4 elfogadási sor, provenienciájuk most `scope=visszaeses_kapu <ID> | forras=2052de4d`). Minden más kategória kevesebb vagy egyenlő.

### Független ellenőrzés (gazda 14, 2026-12-02)

*scope=fuggetlen-ellenor, a `94c401e1..650027ac` és a `c50e784d..b8ef71e8` tartomány (a main-merge kiszűrve) | forras=b8ef71e8 | ts=2026-12-02; az ellenőr modellje `claude-fable-5-2`*

**ELTÉRÉS: 5 tétel**, egy javítókör (2052de4d és a proveniencia-commit):

| # | Eltérés | Javítás |
|---|---|---|
| 1 | a fej méretlen; a „nem változtat” állítás mögött nincs mérés, az új ágra nincs teszt | mérés fent (három lap, visszaesés-kapu, bájt-összevetés), `teszt_lxx.Szavankent` |
| 2 | a visszaesés-kapu öt pontjának döntése nincs a döntésfájlban | `naplok/F241_dontesek.md` D55 kiegészítés az integrátor szövegével, az ANGOL_SOR elfogadásának indokával (SEMA 2.76: a találat nem téves) |
| 3 | három „záró-listára” tétel nyom nélkül | N266 (Nave angol `title`), N267 (gk_a11), N268 (`test_kolofon_datum`) a `nyitott/uj/` fájlban |
| 4 | „×9” a tesztbukások táblájában (a felsorolás 10) | ×10 |
| 5 | az elfogadási sorok provenienciája nem a SEMA 2.76 alakja | `scope=visszaeses_kapu <ID> \| forras=2052de4d \| ts=2026-12-02` |

| # | Lelet | Kimenet |
|---|---|---|
| 1 | `megjelenites/md/lxx.py` `hid`: a szavankénti 4.6-mondatok feltétele a párosított szavakat számolta (`> 1`), így több szónál, ha legfeljebb egynek van újszövetségi párja, a pár nélküli szavak mondata (a görög fordítás szavankénti bontása) elmaradt volna (visszaesés a régi laphoz; a próbalap, ANTROP-001, ilyen lehet) | javítva: a feltétel a szavak száma (`len(mondatok) > 1`); az O71 egyszavas esete változatlan |
| 2 | `megjelenites/md/szocikkek.py` `_hiv`: ha a hivatkozott pont (pl. a 4.2) egyik nyelvrészen sem áll, `KapuHiba` állítja meg a lapot | elvetve: szándékos kapu; a régi kód ilyenkor nem létező pontra mutató hivatkozást írt (hamis olvasói tartalom), a lap nem találgat |
| 3 | `megjelenites/md/kapcsolatok.py` `megjelenit`: a 6. szakasz sorszámát feltétel nélkül kérte le (számozatlan szakasznál `KeyError` akkor is, ha a szám nem kell) | javítva: csak üres táblánál, kereszthivatkozással összekötött helyeknél |
| 4 | `megjelenites/md/hatastortenet.py` `_tanuk`: szóköz-maradék a feltételes kifejezésben | javítva |

### Folyamatnyom

Inline heredocos futás: a gazda 9 két ilyen futása; a gazda 10 és 11 egy-egy rövid ASCII `python - <<EOF`-ja; a gazda 12 egy ASCII-only `python - <<EOF`-ja (csak `print("ok")`, véletlen); a gazda 13 kettő: egy `print("ok")`-maradék és egy ASCII-forrású kivonatoló, amely a magyar kimenet kiírásán UnicodeEncodeError-ral megállt; utána fájlból futott (`kivonat.py`). Héber, görög vagy magyar szöveg inline nem futott a gazda 13-ig. A gazda 14 egy inline `python - <<EOF` cserélőt futtatott, amelynek a megjegyzés-sorai magyar ékezetes szöveget tartalmaztak (a `CLAUDE.md` „Shell” szabályának megsértése); a csere sikeres, a kimenet ellenőrizve (`git diff`), utána fájlból fut.

**Modell.** `claude-opus-5-5` (kért: Opus), a gazda 9–14.

## F241.Z8 — a záró lista lapot érintő része: Z8, N266, N267 (gazda 15, 2026-12-02)

**Mért lelet:** a besorolt 16 tételből (a `241`-es terv nyitott Z-sorai a base-en: Z1–Z11, Z13, Z14 = 13; és N266–N268 = 3) 2 érinti az ANTROP-001 próbalapot (Z8, N266), mindkettő javítva; 2 már kész volt (Z2, és a Z13 a #983-mal, vele a P3). *(Javítva a független ellenőr 3. pontja szerint; a korábbi „13 = 10 terv-sor + 3” bontás nem állt össze.)* A visszaesés-kapu a három lapon (HAMART-001, ISTENTISZT-001, TEREMT-001) **RENDBEN** (új kategória-növekedés 0; az elfogadott sorok változatlanul illeszkednek). A lapgen-tesztek közül a `kapuk`, `szotari_nave` és `elofordulas` fájl 58 tesztjéből 1 hiba (`test_gk21_a_nave_blokk_nem_ures`, ismert bukás, nem e tételé), 0 bukás; az ismert bukások táblájából 2 sor kikerült (8 → 6).

**Besorolás (D56, az integrátor jóváhagyásával).** Mérce a D52-é: módosítja-e a tétel, amit a generátor egy új lapra ír. Előtte: Z8, N266. Kész: Z2 (a #983 visszaesés-kapuja; e mérésben a HAMART MI_HANG és MINTA 0, az ISTENTISZT ANGOL_SOR elfogadási sorral), P3, Z13 (#983). Utána: Z9 (O82 „Pontosz”: az LXX_OS-import ékezet nélküli lemmakulcsa, N249/DT956, nem generátorlogika; a tervtáblában `utana`), N268, Z1, Z3–Z7, Z10, Z11, Z14. Az N267 egysoros tesztjavításként a Z8 PR-jában.

| Tétel | Változás | Teszt |
|---|---|---|
| Z8 | `e2.jm.masutt_is`: „a BDB a helyet {szakaszok\|a} szakaszban is idézi” (D56 2.); a proveniencia-megjegyzés belső mondata is (`szamitas/szotari_gerinc.py`, „… {} szakaszban is idézi”) | `teszt_elofordulas.MasuttIs`: egy és két szakasz |
| N266 | `s4.p12.nev`: `<span title="angol eredeti: {angol}">{magyar}</span>` (D56 3., DT991) | `teszt_szotari_nave.ALapon.test_az_angol_nev_csak_ramutatasra_latszik` |
| N267 | elavult teszt: a Kolofon-címke 2026-11-25 óta „A szócikk formai ellenőrzése” (`kolofon.mezo.sablon_verzio`) | `teszt_kapuk.Leltar.test_gk_a11_a14_a15_b5_b8` |

**A lapon (a három mintalap, 2026-12-02 generálva).** A Z8 látható mondata egy helyen áll: HAMART-001 2.5 („A jelentés: a BDB a helyet a 3. szakaszban is idézi.”); a TEREMT-001-en csak a proveniencia-megjegyzésben. Az „angol eredeti:” title: HAMART-001 22, ISTENTISZT-001 11, TEREMT-001 10 helyen. Az ANGOL_SOR száma a jelöléssel nem változott (HAMART 3, ISTENTISZT 3, TEREMT 2), az elfogadási sorok illeszkednek; a HAMART sorának indoka („záró-lista: magyar fordítás vagy »angol eredeti« jelölés”) most teljesült, a sor szövege nem változott.

**Több szakasz (D56 2., technikai döntés).** A `{szakaszok|a}` a vesszős listát kapja, a névelő az első elem szerint áll: „az 1., 3. szakaszban is idézi”. Az „az 1. és a 3. szakaszban” alakhoz új, „és”-es listasablon kellene (a sablontáblában nincs ilyen); a vesszős alak a belső proveniencia-szöveg („a 3., 4.”) alakja is, és a három lapon több szakaszos eset nem fordul elő. Ezért marad, a teszt rögzíti.

**Két további elavult elvárás (az integrátor útmutatása szerint, a sablontáblából).** A javított két tesztben az új hibajavítás után egy-egy régebbi elvárás is bukott: az A14 a „Nincs rokon nyelvi alak a BDB szócikkében” mondatot, a Nave-teszt a „7 motívumvers / 51 témavers” alakot várta. Mindkettő a 2026-11-25-i sablon_dontes_v2 előtti szöveg. Az elvárt szöveg most a jóváhagyott sablontábla kulcsából jön (`s4.p8.rokon.nincs_sor.to`, `s4.p12.tema`, `s4.p12.nev`, `kolofon.mezo.sablon_verzio`; új segédfüggvény: `tesztek/kozos.sablon_mondat`), nem a generált lapról. A sablontábla és a lap egyezik (a teszt zöld), ezért lelet nincs. A Nave-teszt sora is kikerült az ismert bukások közül.

**PR #992 és a 2026-12-03-i kör (a szerkesztő: „Igen, folytassa”, az integrátor közvetítésével).**
- **3.11 / 3.12 bájt-összevetés** (a `063190b9` kódján, `~/py311/bin/python` 3.11.18 és a rendszer 3.12.3): a három lap (`--cel lexikon2`) mind a 9 kimeneti fájlja (`_TUDOMANYOS.md`, `_KIZARASOK.md`, `_olvasasi_naplo.tsv` laponként) **bájtra azonos** (`diff -rq` üres; sha256-előtag pl. HAMART `_TUDOMANYOS` 877fdfe9eada27ea, ISTENTISZT 5a9629fde8022fca, TEREMT 3de53c6b4cd856cf). Idő és csúcsmemória: 3.11-en 49 / 45 / 41 mp, 3,31 / 2,97 / 2,96 GB; 3.12-n 48 / 44 / 39 mp, 3,05 / 2,74 / 2,74 GB. A kimenet a scratchpadben volt (`lap311/`, `lap312/`), a repóba nem került. Egy első összevetés a 12-02-i 3.12-es kimenettel eltérést mutatott, de az a prov-szöveg javítása előtt készült; ezért kellett az azonos fejű újragenerálás.
- **`/code-review` high (6 lelet).** Javítva: (1) a két javított sablonsor `eredet` mezője `uj` (SEMA 2.67; addig a régi generátor szimbóluma); (2) a `dontes` mezőben „az integrátor, a felhasználó felhatalmazásával”; (3) a `terv_lepesek` Z8 hivatkozása az ágnév helyett PR #992; (4) a `teszt_olvasoi_kapu` NAVE_ANGOL „jó” mintája a mai lapalak; (5) a `teszt_kapuk` A14 docstringje (a `nincs_sor` és a `.to` változat közös eleje az elvárás). Elvetve: (6) a több szakaszos „az 1., 3. szakaszban” alak; indok: a fenti technikai döntés.
- **Mérés a javítás után** (`9429e4df`): a `sablontabla`, `kapuk`, `szotari_nave`, `elofordulas` 68 tesztjéből 1 hiba (`test_gk21`, ismert), 0 bukás; a `teszt_olvasoi_kapu.py` 88 tesztje OK; a `push_elott.py` **0 HIBA** (42 RENDBEN, F251 lapgen-tesztsor: nincs új bukás, 1367 mp).
- **Független ellenőr** (`0ffa0400..9429e4df`): ELTÉRÉS 5. (1) A fejre nincs CI: push után rendeződik. (2) A jelentésből hiányzott ez a szakasz: pótolva. (3) Az első sor száma: javítva. (4) Elavult állapotnapló: frissítve. (5) A heredoc: bevallott, nincs teendő. Diffen kívüli megfigyelése: az `eszkozok/olvasoi_kapu.py:1298` `KOLOFON_NEM_URES` listája még a régi „Sablon-megfelelőség” címkét keresi, ezért a lapgen lapjain a sablonverzió-cella üresség-ellenőrzése némán nem fut (az N267-tel azonos elavulás). **Az integrátorra vár:** a brief határán túli kapuváltozás, ebben a PR-ban nincs javítva.

**Kontextusfigyelő (VPS).** Üzenete e sessionben eddig nem jelent meg (a kontextus a 250 ezres küszöb alatt maradt); az app a hookot ténylegesen meghívja: igazolva (integrátor, 2026-12-02 19:57).

**Folyamatnyom.** Egy inline heredoc magyar szöveggel: a `naplok/F241_dontesek.md` D56-sorát `cat >> … <<'EOF'` fűzte hozzá (a CLAUDE.md „Shell” szabályának megsértése; a kódolás ellenőrizve ép). A többi szerkesztés fájlba írt szkriptből vagy ASCII-escape-es `python -`-ből ment.

**Modell.** `claude-opus-5-5` (kért: Opus), a gazda 15.


## F241.Z8 utóélete — a `KOLOFON_NEM_URES` mai címkéje (gazda 15, 2026-12-03, D57)

**Mért lelet:** a javítás előtt a lapgen lapjain a Kolofon sablonverzió-cellájának üresség-ellenőrzése 0 lapon futott (a kapu a régi „Sablon-megfelelőség” címkét kereste); utána a három mintalapon (HAMART-001, ISTENTISZT-001, TEREMT-001) mérődik, és **0 KOLOFON-találat** (a cellák: v14, v12, v14). A commitolt `lexikon/` lapokon (`--osszes`) is 0. Lelet a lapokon nincs; a kapu nem lazult.

- **Kapu** (`eszkozok/olvasoi_kapu.py`): a `KOLOFON_NEM_URES` mai címkéi a jóváhagyott sablontáblából jönnek (`_sablon_cimke`: `kolofon.mezo.statusz`, `kolofon.mezo.sablon_verzio`), a régi lapok „Sablon-megfelelőség”, „Kereszthivatkozás-napló” és „Forrás-study” címkéje megmaradt (a `KOLOFON_KOTELEZO` mintája: a mai név és a régi együtt).
- **Teszt** (`eszkozok/teszt_olvasoi_kapu.py` `test_kolofon_sablonverzio_cella_ures`): a címke a sablontáblából; kitöltött cellára nincs jelzés; üres, „—” és „`-`” cellára BUKÁS. A teszt a régi kódon bukna (a címke nincs a listában). `teszt_olvasoi_kapu.py`: 89 teszt OK.
- **Ellenpróba valódi lapon:** a HAMART-001 generált lapjának másolatában a cella kiürítve → `KOLOFON BUKÁS 1` („üres törzsadat-mező: A szócikk formai ellenőrzése”, 3006. sor).
- A lapok a 063190b9 kódjával készültek (3.11, scratchpad); a main azóta a generátort nem érintette (a #992 a sablontábla `eredet`/`dontes` mezőjét és teszteket, a többi commit dokumentációt).
- **`push_elott.py` és a VPS olvasó-környezete.** A változás az olvasó-tesztek közvetlen bemenete (`teszt_visszhang_kapu.py` → `olvasoi_kapu.py`), ezért lefut az F232 lépés. Ehhez adatbázis és Flask kell; a VPS-en egyik sem volt meg.
  - 1. futás (rendszer-Python, nincs adatbázis): 1 HIBA, `F232 függő olvasó-tesztek`, „az adatbázis nem létezik …”.
  - 2. futás (`/home/biblialex/Bible-Study/.venv/bin/python`, az integrátor útmutatása szerint; `PARDES_DB` a scratchpadbe épített **minta** módú adatbázis): az F232 RENDBEN, de 1 HIBA: `teszt: eszkozok/olvaso_szerver/teszt_tervor.py` (`test_sema_egyezik_az_adatbazissal`). A hiányzó 15 tábla és 16 index mind `csak_teljes`, pl. lsj, thayer, mcged, ubs_*.
  - Ezután az integrátor döntésére egyszer, közös helyre épült a **teljes** adatbázis, a main `b0dbafb5`-ből, ideiglenes worktree-ből, a gép sorában: `gepsor.py futtat -- /home/biblialex/Bible-Study/.venv/bin/python eszkozok/sqlite_epit.py --mod teljes --gyoker <main-fa> --kimenet /home/biblialex/pardes/pardes.db`. Eredmény: 1135,7 MB, 131 tábla, 158 mp építés; a sorban várakozással együtt 248 mp; csúcsmemória 2,0 GB.
  - 3. futás (`PARDES_DB=/home/biblialex/pardes/pardes.db`, venv): **0 HIBA**. 43 RENDBEN, köztük a `teszt_tervor.py`, az F232 (210 mp) és az F251 lapgen-tesztsor (nincs új bukás, 1357 mp).
  - A hiánylista kiírásához a `teszt_tervor.py`-ba ideiglenesen egy `print` került, utána visszaállítottam; nincs a diffben.

**Modell.** `claude-opus-5-5` (kért: Opus), a gazda 15.


## F241.P4a — a teljesség-mérés szópár módja is írja a `strong=` mezőt (gazda 15, 2026-12-03, D58)

**Mért lelet:** a `teljesseg_meres.py` szópár módú Strong-forrássora (ANTROP-001) eddig nem tartalmazta a mért halmazt, ezért a B05 frissességi kapun egyetlen szópár módú pillanatkép sem mehetett át. Most a forrássorban ez áll: `strong=G4151+G4152+G5590+G5591+H2416+H5315`. Ez azonos a generátor mai halmazával (a B03 sorok Strongjai), és a kapu átengedi.

- **Eszköz** (`eszkozok/teljesseg_meres.py`): a forrássor egy függvényben készül mindkét módban (`strong_forrassor`, `szopar_strongok`, `szopar_leiras`). Az egyszavas ág alakja betűre a régi, a szópár mód egy `strong=` mezővel bővült. A B05 kapu nem változott.
- **Teszt** (`eszkozok/lapgen/tesztek/teszt_dontes.py` `Pillanatkep.test_p4a_szopar_mod_forrassora_atmegy_a_b05_on`): a forrássor a valódi ANTROP-001-adatból, az eszköz saját függvényeivel készül, és átmegy a `b05_teljesseg`-en a generátor mai halmazával. A régi, `strong=` nélküli alak továbbra is BUKÁS. Eredmény: `futtat.py dontes.Pillanatkep` 4 OK, a `teszt_teljesseg_meres.py` 11 OK.

**Modell.** `claude-opus-5-5` (kért: Opus), a gazda 15.

## F241-D23 — a #1202 CI- és kapujavító köre a #1198 utáni main-en (a D23-gazda utódja, 2026-12-13)

**Mért lelet:** a három CI-hiba (e1, ellenorzes, sablon-osztalykapu) és a VPS-kapu négy lelete (F244, E1, F275, F282) gyökérokon javítva; az ISTENTISZT élő hibahelye 8 → 6 (T/H/I 15/25/6); a teljes kapu lapgen-tesztsora a végleges fejen 0 új bukás (4 main-oldali bukás ideiglenesen az ismert listán). A C5-listába menő HAMART-szám a #1198 Károli-adatán **2310 → 2294** (a rebase előtti 2289 helyett); az ISTENTISZT 17 → 18 változatlan.

- E1: a K1–K4 hat `elofordulasok`-sorának és a két K3 `elutasitasi_okok`-sorának proveniencia-cellájából a nem megengedett `dontes=` kulcs a `forras` szövegébe olvadt (G9).
- F244: a független ellenőr naplója nem nevezi meg a main-en már kiosztott helyőrzőt.
- F282: két Z19-hiba tért vissza a teljes Károlira alapozott hamis párhuzammal. A „mögött leggyakrabban” számítás a szókapcsolat tagját is kiszűrte (most: „a קָרָא (kárá) (16 versben)”, a ritka שָׁוַע helyett); a zárójel-mondat új (DT1193; a szerkesztő, 2026-12-13: „Igen, mehet”).
- F275: a K55-sor névelője módosítóval; a D23 M1/M2 öt osztálykapu-lelete az ismert listán (3 zaj, 2 „látens: lappangó”), a lappangó esetet a számítás KapuHibája zárja ki, teszttel (DT1194, az orkesztrátor).
- F251 (lapgen-tesztsor, 8 új bukás): 4 a D23-é, javítva (GK-08a kulcs-összefűzés; f270_a horgony a DT1188 mondatára; HAMART csoport-okok 4 → 5 a K3 miatt; HAMART hamis párhuzam 2289 → 2294 a #1198 adatán); 4 a main-é (teszt_szerkezet GK-01 ×2, GK-02, GK-05: a K57 `ujraalapoz.py` és `regresszio.py`, a main 76d3ec81d-n is bukik), ideiglenesen az `adat/lapgen_ismert_bukasok.tsv`-n; a K57 gazdájának main-javítása után a rebase-kor kikerülnek (az orkesztrátor, 2026-12-13).
- Független ellenőr (Opus, `31d1ce1ac..170448ae8`): ELTÉRÉS 4, mind alacsony, egy javítókörben rendezve (`naplok/F241_D23_fuggetlen_ellenor_2026-12-13.md`).
- Modell: claude-opus-5-5 (a gazda; a két független ellenőr is Opus 5.5, a második a rebase utáni commitokra: RENDBEN, generátor- és adathiba nincs). A K57 szerkezeti javítása (#1208) után a négy ideiglenes `teszt_szerkezet`-sor kikerült az ismert listáról.
- Nyitott: a push a szerkesztő engedélyére vár (a session engedélyezője elutasította); utána a CI a végleges fejen.

## F241-D20 — a `sece_homonim` ok: a 82 jelölt párítélete, a B81 bővítése, a számláló szűkítése (generátor-gazda, 2026-12-13)

**Mért lelet:** a `sece_homonim` számláló **82 → 0 hiba**, a nyitott **13 → 20** (D22, név szerint az `adat/hibaokok.tsv`-ben); 34 új B81-sor, 39 `nem_hiba`, 9 `nem_eldontheto`; a számláló szűkítése 33 bizonyított álpozitívot ejt ki, valódi párt egyet sem; pontosság a 82 régi hibán 34/51 = 67%, a nem eldönthetők nélkül 34/42 = 81%. Lapon: **nem mérhető** (a 34 pár egyike sem motívumszó).

- **Ítéletszabály** (`naplok/F241_sece_homonim_parok_itelet_2026-12-13.tsv`): a Macula-token lemmája és szófaja a B15-alsor TBESH-lemmája és -morfológiája ellen (homonímia = más lexéma); azonos lexémánál a token-glossza és a SECE-definíció együtt; név-/névrész-alsor köznévi tokenhez nem tartozik; 75% alatti lexéma-többség vagy tanú–SECE ellentmondás: `nem_eldontheto` (DT1175). A korábbi kör 15 visszatartott H2896-sora (DT1179 (7)) ezzel lezárul: a tokenek melléknevek, a fő H2896A a helyes lexéma (`nem_hiba`); a G0019 → H2896C (טוֹבָה) B81.
- **Adat:** `adat/sece_homonim_alsor.tsv` +34, `adat/sece_homonim_itelet.tsv` +48, `adat/javitosor_ok.tsv` +34 (ok: `sece_homonim`); folt-kapu RENDBEN.
- **Számláló** (`eszkozok/hibaok_szamlalo.py`; az orkesztrátor döntése a K54-mérés után, #1211): `sece_homonim_szukites_oka` — (A) `lexema`: a jelölt TBESH-lexémájára 0 token, a főére ≥75%; (B) `nev`: a jelölt név-/névrész-alsor, a fő nem, és a fő lexémájára ≥75%. Kiesik 33: 31 `nem_hiba` + G0444, G2349 (a K54 álpozitívja). Az első változat a G1883/G2082 valódi hibáját is kiejtette (a fő „Most High” kapcsolata „in Hebrew of”); a (B) ezért a fő szófaját is nézi, teszttel. A K54 hét mintatétele a 82-ből mind egyezik az ítéletekkel.
- **`sece_homonim_alsor` RuntimeError:** a lapmérés minden B81-párt a négy lapon keresett; most csak a referencia öt párja kötelező, a többi „a négy lapon nem álló B81-pár: N” sorban áll. A négylapos előnézeten: 0 tábla, 0 lap.
- **Lapi hatás:** a négy lap előtte (main) és utána bájtra azonos (az időbélyegeken kívül); a B81-et csak a görög motívumszó SECE-blokkja olvassa (`szotari_sece.py:175`), és a teljes `elofordulasok.tsv` 15 görög motívumszava közt a 34 pár G-je nem áll.
- **Független ellenőr** (Opus): ELTÉRÉS 5, egy javítókörben rendezve (`naplok/F241_sece_homonim_fuggetlen_ellenor_2026-12-13.md`).
- **Külön lelet (nem ennek az oknak a része):** a H2896A (טוֹב, melléknév) B15-glosszája „kellemes” (TBESH brief gloss: pleasant); az alsor helyes, de az ἀγαθός melletti „kellemes” félrevezető lehet; a javítás a `glosszak_heber_hu.tsv`-é, az orkesztrátornál.
- **Teszt:** `teszt_hibaok_szamlalo.py` 40 OK (5 új); `lapgen/tesztek/futtat.py sece_javitas` 17 OK.
- **Modell:** claude-opus-5-5 (kért: Opus); a független ellenőr is Opus 5.5.
- **Javítókör a #1225-ön** (az orkesztrátor Opus-ellenőre: ELTÉRÉS 3, 2026-12-14): (a) a `sece_homonim` sor `elotte` = 82, `allapot` = `nyitott` (20 név szerint nyitott pár; a SECE-HEBER-BETUCSERE precedense); (b) a G0444 és a G2349 ítélete `nem_eldontheto` → `nem_hiba` (a lemma חַי melléknév = H2416A, a jelölt H2416C-re 0 token: a lexema-osztály); (c) a TBESH-szófaj explicit megfeleltetése a Macula betűire (`tbesh_szofaj`: H:Adv → D, H:Prep → R, H:Conj → C, névmások → P, partikulák → T; korábban az első betű, így a H:Adv melléknévnek számított); a kiszűrt 33 jelölt változatlan; 3 új teszt (a jelöltútvonalon a `mas[0]` + ≥75%-os ág, a TBESH-kódok és a névjelölés, a Macula-kódok); `teszt_hibaok_szamlalo.py` 43 OK.
- **Utolsó kör a #1225-ön** (az orkesztrátor, 2026-12-14; a (c) megfeleltetés 4+1 hibája): `tbesh_szofaj` — Intg → T (Macula Ti), Cond → C, RelP → T (Macula Tr), összetett morfológia (`H:A / H:N-M`, `H:Prep+H:RelP`) → az első elem kódja, a név (`N:N…`) → Np (a Macula tulajdonnév-kódja); ismeretlen ('') szófajú jelölt vagy fő mellett nincs szűkítés. A kiszűrt 33 jelölt azonos (okkal együtt), a számláló 0 hiba / 20 nyitott; `teszt_hibaok_szamlalo.py` 45 OK (2 új teszt).
