Mérce: a kiadási módú generálás BUKÁS-a okonként · Állapot: kész (az orkesztrátor szűkítésével, 2026-12-14) · Következő: a B-ok javítóköre az orkesztrátor szavára; a GK-27 a C5-é · Akadály: a GK-27 átnézés-sor (szerkesztői nézés)

# F241 — a kiadási mód felmérése (2026-12-13)

**Mért lelet: kiadási módban 3/3 lap BUKIK, de nem a „2 + 101” miatt: az első BUKÁS mindhárom lapon a Kolofon GK-27 (szerzői átnézés-sor hiánya, ill. az ISTENTISZT-en változás a jóváhagyás óta). Mögötte 2 motívumazonosító-találat (HAMART-001) buktatna; az ismétlés 23 + 101 + 29 = 153 találata kiadási módban sem BUKÁS, csak figyelmeztetés.**

Proveniencia: scope=TEREMT-001, HAMART-001, ISTENTISZT-001, `fo.lap_keszit` munka és kiadás módban | forras=VPS, eldobható munkafa `/home/biblialex/wt-kiadas-felmeres` a main `c5c4090e8` fején, gépsoron át (`--kizarolagos`, 4184 mp várakozás a K37 kapu mögött), commit nélkül; szkript: a jegyzetmappa `kiadas_meres.py` | ts=2026-12-13T22:13 (VPS-idő). Nyers eredmény (JSON, minden találat helyekkel): a csoport jegyzetmappájában, `F241_kiadasi_mod_meres_2026-12-13.json`.

## 1. A kiadási mód tényleges BUKÁS-ai (sorrendben, ahogy a kód dobja: a szakaszok számítása, köztük a Kolofon GK-27-je; utána a nyersjel, `fo.py` 135; utána a kész lap kapui, végül a motívumazonosító, `fo.py` 166)

| # | Ok | Kapu / kód | Érintett | BUKÁS? |
|---|---|---|---|---|
| A | Nincs érvényes szerzői átnézés-sor, amelynek `lap_commit`-ja őse a mai változatnak | Kolofon, kiadás mód, GK-27 (`szamitas/kolofon.py`, `jovahagyas_be.frissesseg`; `adat/lap_atnezesek.tsv`, SEMA 2.48) | TEREMT-001, HAMART-001 | igen, első |
| A′ | A jóváhagyott változat (ee33a8608b71) óta a kézi próza vagy a motívum adata változott: új nézés kell (DT933 (1)) | ugyanaz | ISTENTISZT-001 | igen, első |
| — | Nyersjel a szótári szövegben | `fo.nyersjel_dontes` (D43) | 0 | — |
| B | Más motívum azonosítója az olvasói neve helyett: `TEREMT-002`, sor 2692–2693, „6. Kereszthivatkozások” | `fo.motivum_id_dontes` (`motivum_id.talalatok`) | HAMART-001, 2 hely | igen (az A után) |

**Helyesbítés a K57 száraz futás jegyzetéhez:** a „101 ismétlődő szósor” a kódban (`fo.py` 54., 166–167. sor; `ismetles.ismetlesek`) mindkét módban csak figyelmeztetés, a kiadást nem állítja meg. A K57 a GK-27-et nem láthatta, mert munka módban futott.

## 1a. A B-ok gyökéroka (a lánc végig)

A lapon (HAMART-001, 6. Kereszthivatkozások, „Indok” cella, Jer 4:23 és Jer 4:28): „A Jer 4:23 a „תהו/בהו (tóhú/bóhú) — teremtés-visszavonás” motívum (TEREMT-002) tagja”.

1. **Forrás (adat):** `adat/jeloltek.tsv` 442–443. sor (HAMART-001, Jer 4:23 / Jer 4:28, `elutasítva`), az indoklás szövege: „… motívum ([ID: TEREMT-002]) tagja”. A szerkezeti jelölés szándékos (`bemenet/kereszthiv.py` docstring: „a szövegben álló motívum-hivatkozás szerkezet”).
2. **Bemenet:** `bemenet/kereszthiv.py` `_indok()` a `_MOTIVUM_HIV_RX`-szel (`\[ID: ([A-Z]+-\d{3})\]`) helyesen darabolja: `IndokDarab(motivum=MotivumId('TEREMT-002'))`.
3. **Megjelenítés (a hiba helye):** `megjelenites/md/kereszthiv.py` `indok_darab()` → `ny.s('s6.motivum', motivum=d.motivum)`; a sablon (`adat/lapgen_sablonok.tsv` 683. sor) szövege `{motivum}`, vagyis a nyers azonosító. Nem a B02 olvasói nevét (`ui_cimke`) írja, és linket sem ad.
4. **Mellékhiba a forrásban:** az indoklás idézőjeles neve („תהו/בהו (tóhú/bóhú) — teremtés-visszavonás”) nem a TEREMT-002 mai neve (`adat/motivumok.tsv`: „Tohu va-vohu (תֹהוּ וָבֹהוּ, tóhú vávóhú) — …”). Ha a sablon javul, a cellában a név kétszer állna (a régi, idézett és az olvasói).

**Kiterjedés:** `[ID: …]` az `adat/jeloltek.tsv`-ben 4 sorban (HAMART-001 2, HODIT-001 1, MENNY-001 1); kiadott lapon csak a HAMART kettő.

## 2. Az ismétlés-figyelmeztetések (nem buktatnak) típusonként

| Típus (szakasz) | TEREMT | HAMART | ISTENTISZT | Együtt |
|---|---|---|---|---|
| Kizárás-indoklás sablonmondata (3. Kizárt és vizsgált helyek: „a versben nem a motívum…”, „más szó áll a versben…”, „…nem a motívum lexémája”) | 1 | **63** | 7 | 71 |
| ugyanez a 3. és a 6. szakasz közös találataként | 2 | 0 | 1 | 3 |
| Kereszthivatkozás-mondat (6. szakasz, pl. „a Treasury of Scripture Knowledge …”) | 0 | 12 | 1 | 13 |
| Szótári forrásszöveg (4. Szótári háttér) | 4 | 12 | 7 | 23 |
| Kolofon (licencmondatok, „CC BY 4.0 …”) | 12 | 9 | 10 | 31 |
| 2. Előfordulások | 1 | 4 | 1 | 6 |
| 10. Értelmezés (a TEREMT egy találata a 11. szakasszal közös) | 3 | 0 | 1 | 4 |
| 7. Kapcsolatok / 8. Kapcsolódó motívumok | 0 | 1 | 1 | 2 |
| **Összesen** | **23** | **101** | **29** | **153** |

A kizárás-sablonmondat külön sorban: **HAMART-001 63**. Az okonkénti szétválogatás most nem kell (az orkesztrátor szűkítése).

## 3. Okonkénti terv (előzetes; a becslés session-órában, ×1,7-tel)

| Ok | Javítási szint | Számláló | Becslés | Szerkesztői döntés? |
|---|---|---|---|---|
| A/A′ GK-27 átnézés-sor | nem kód: a C5 szerkesztői nézése után az `adat/lap_atnezesek.tsv` új sora (lapnként); kódjavítás nem kell | meglévő: a kiadási módú generálás maga (`--mod kiadas`) | ~0,3 (a sorok), a nézés a szerkesztőé | **igen** — a C5 (lapkiadás) része; amíg nincs, kiadás nincs |
| B TEREMT-002 nyers azonosító (HAMART 6. szakasz, 2 hely) | (1) generátor: az `s6.motivum` sablon és az `indok_darab()` a B02 olvasói nevét (`ui_cimke`) adja, a motívumlap linkjével, a többi motívum-hivatkozás mintájára; (2) adat, a forrásban: a 4 `[ID: …]`-indoklás a B76 olvasói alakkal (`adat/olvasoi_indoklasok.tsv`) úgy, hogy a régi idézett név ne álljon a név mellett | meglévő: `motivum_id.talalatok` (a kiadási mód BUKÁS-a; most 2 → 0); új `hibaokok.tsv`-sor `MOTIVUM-HIV-AZONOSITO` (előtte 2, cél 0), a teljes adaton a `[ID: …]`-sorok száma (4) a mérőszám | ~1,2 (generátor + 4 adatsor + teszt) | a B76 olvasói alak mondata lapmondat: a kiadott HAMART-on a C5-listába kerül; új szerkesztői döntés nem kell, ha az olvasói név a B02-ből jön |
| C ismétlés, kizárás-sablon (HAMART 63) | generátor: a 3. szakasz azonos indoklás-sablonját csoportosan, egyszer kiírni (a `munkaszo.tabla_jegyzetek` mintájára) | meglévő: `ismetles.ismetlesek` darabszáma; ok-sor kell | ~2,5 | igen: új lapmondat (D7: mintaként a szerkesztő elé) |
| D ismétlés, Kolofon licencmondatok (31) | generátor vagy `ISMETLES` kivétel a licenc-megjelölésre | ugyanaz | ~1,0 | nem (technikai), ha csak kivétel |
| E ismétlés, Szótári háttér + Kereszthivatk. (36; a 3.–6. közös 3 a C-hez tartozik) | vizsgálandó: forrásszöveg-ismétlés (BDB/Thayer, TSK) — nem okonként szétválogatva | ugyanaz | ~1,5 a szétválogatással | nyitott |

**Nem vizsgálva (az orkesztrátor szűkítése, 2026-12-14):** az ismétlés-találatok okonkénti szétválogatása; az, hogy a futó gazdakörök (pontcím `claude/f241-pontcim`, SECE-homonim `claude/f241-sece-homonim`, D23-okok `claude/f241-d23-okok-beemeles`, K37 `claude/f241-k37-hamart-5moz2818`; egyik sincs bent a main-en) megszüntetik-e valamelyiket. A K37 (az 5Móz 28:18 kizárása) a HAMART 3. szakaszának egy sorát érinti; hogy a C-csoport számát mennyivel módosítja, az algoritmusból nem vezethető le (egy sorban több ismétlődő ablak is állhat), csak újraméréssel; a többi kör a szótári glosszákat érinti, a B-t és az A-t nem.

## 4. A független bírálat (Codex, 2026-12-14) beépítése, saját ellenőrzéssel

Forrás: `KULSO_CODEX_kiadasi_mod_1226_2026-12-14.md` (az előd-orkesztrátor jegyzetmappája; csak olvasó bírálat, ítélete: a felmérés három állítása részben igazolt). Az orkesztrátor négy tételt kért beépíteni; mindegyiket a kódban ellenőriztem.

- **(2) Más ismétléskapu mindkét módban buktathat — igazolva, ma nem buktat.** A `fo._lap_keszit` a kész lapon a mód feltétele nélkül hívja az `ismetles.kriterium_kapu`-t (a kritérium 12 szavas részletének ismétlése, teljes lapon a hiánya is hiba) és a `munkaszo.kapu`-t (azonos, legalább 8 szavas mondat egy táblaoszlop legalább 3 cellájában, `konfig.TABLA_ISMETLES_CELLA`/`_SZO`). A mérésben mindhárom lap munka módban `rendben` futott le, tehát **ma egyik sem buktat**; a kiadási mód sem éri el ezeket, mert a GK-27 előbb megáll. A 153 általános ismétlés-találat ettől függetlenül nem BUKÁS.
- **(7) Egy új átnézés-sor nem feltétlenül elég — igazolva; a C5 előkészítésének lépése.** A `jovahagyas.frissesseg` a lap utolsó commitjával egyező átnézés-sort választja (ha van ilyen, az újabb dátumú sor ellenében is), és a kiválasztott commit és a munkafa kézi bemeneteinek lenyomatát is összeveti (`konfig.JOVAHAGYAS_BEMENETEK`: B02, B03, B04, B38–B40, B45–B47, B50, B53, B56 a `*` soraival, B67, B70, B76). A C5-ben tehát az új sor `lap_commit`-ja az a commit legyen, amelyben a kiadott lap és a 15 bemenet motívumra eső része már a végleges; a B-ok javítása (a B76-sor is) ez előtt menjen be. A csak generált változás változásjegyzék-sorát a GK-27 nem ellenőrzi: az a C5 kézi lépése.
- **(8) Csendes hibaelfedés — igazolva mint lappangó hiba, ma nem aktív.** A `Git.tartalom()` (`bemenet/jovahagyas.py` 64–69) minden sikertelen `git show`-t, a `_munkafa_olvaso()` (119–125) minden `BemenetHiba`-t `None`-ná tesz; a `_motivum_resz()` a `None`-ból táblánál `''`-t, saját fájlnál `'\x00nincs'`-t ad, így ha **mindkét oldal** `None`, a bemenet része egyezik, és a lenyomat nem jelez. Ez a szándékolt „a fájl akkor sem és ma sem áll” eset mellett a hibás jegyzékútvonalat (átnevezett, elírt fájl) és az olvasási hibát is elnyeli: az ilyen bemenet csendben kiesik a jóváhagyás tárgyából, és téves FRISS/CSAK_GENERALT ítélet lehet. Ha csak az egyik oldal `None`, az eltérés kiderül (ELAVULT, a biztos irány). Mai mérés: a 15 bemenet 18 útvonala (a B47 három motívumfájljával) a munkafán mind létezik, tehát a három lapon ma nem aktív. **Hiba neve (javaslat): `GK27-HIANY-ELFEDES`.** Javítási terv: (a) a `Git.tartalom()` csak a „nem létező útvonal” esetén adjon `None`-t (előtte `git cat-file -e <commit>:<út>`), más git-hibára `BemenetHiba`; (b) a munkafa-olvasó csak a hiányzó fájlt fogja `None`-ra, a dekódolási hibát ne; (c) kapu: a `JOVAHAGYAS_BEMENETEK` minden útvonala létezzen a munkafán (ma 18/18), különben BUKÁS. Számláló: a nem létező jóváhagyási útvonalak száma (ma 0) és egy teszt a kétoldali `None` esetre. Becslés ~1,0 session-óra (×1,7-tel). Szerkesztői döntés nem kell (generátor-technika); a C5 előtt érdemes bevinni, mert a C5 ítélete erre a mérésre épül.
- **(10) A sorrend — igazolva, javítva.** A kód a nyersjelet (`fo.py` 135) a kész lap kapui és a motívumazonosító (`fo.py` 166) előtt nézi; a fenti tábla sorrendje ennek megfelelően javítva. A K37-re adott „legfeljebb eggyel” becslést visszavontam (l. 3. szakasz vége).
