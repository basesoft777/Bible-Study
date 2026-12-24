ELTÉRÉS: 11 tétel

Brief: `naplok/BEOLVASZTAS/tobbi/SZAL_A_BRIEF.md` · tartomány: `27e49ef4f..8f7d92b36` · szint: teljes (`feladatok.py szint 241`) · ellenőrizte: claude-opus-5-6

`scope=a tartomány diffje és a teljes beírás friss klónokon | forras=proba_beiras.py, olvaso_osszevet.py, a lent megnevezett tesztek és saját összevető szkriptek | ts=2026-12-24`

A futtatások helye: `/tmp/claude-0/s/840039022662/scratchpad/ell/` (`elo` = a head, `uta` = beírva, `com` = beírva és próbaként commitolva, `kis` és `k6` = ellenpéldák). A munkafában semmi nem változott.

**A listák tartalma a mért pontokon jó: a beírás 0 elutasított sorral lefut, az öt utómérés RENDBEN.** Az eltérések az őrökben, a beírás utáni tesztekben és kapukban, a hiányzó foltokban és néhány cella szövegében vannak.

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 0. modell | OK | `.claude/agents/fuggetlen-ellenor.md:5` | Kért: opus; tényleges: claude-opus-5-6. A menet jelentéseiben „mérte: claude-sonnet-5-6”, a két commit társszerzője Claude Sonnet 5.6: egyezik. |
| Beírás, 0 elutasított | OK | `proba_beiras.py` | `--ir` a friss klónon: LSJ 255/0, kiürítés 652/0, `modul_hash` 907, LXX 89/0, híd 2, versmegfeleltetés −436, KH 13 732 művelet; kód 0. Előtte a `--ir` nélküli futás semmit nem írt. |
| Utómérés | OK | – | `utomeres --archivum-nelkul`: mind az 5 lánc RENDBEN. A teljes, Sefaria-archívumos mérés: NEM ELLENŐRIZHETŐ (nincs archívum). |
| A szál tesztjei a beírt fán | OK | – | `teszt_sornaplo` 10, `teszt_sornaplok` 4, `teszt_lsj_forras_javit` 27, `teszt_karoli_kh_mek` 67, `teszt_versmegf_javitas` 55, `teszt_folt_kapu` 60, `teszt_azonossag_egyseg` 78 (4 kihagyva), `teszt_beolvaszto`, `teszt_karoli_kh_gyanus` 3, `teszt_szo_eredet` 20: zöld. `adatvedelem_tesztek.py` (`GITHUB_ACTIONS=true`): kód 0. `ellenoriz.py`: SÉRTÉS 0. |
| 1. Olvasói szöveg, 0 romlott hely | **ELTÉRÉS** | `A_SZAL_PROBA.md` 3. | `olvaso_osszevet.py`: `romlott hely: 1`, kód 1 (ISTENTISZT-001, G1941). A végrehajtó „döntést kér”, tehát nyitott kérdés is van. Mellette 6723 forrásversnél 11 076 → 0 a „nem megerősített” számláló; ezt az eszköz „ismert változásnak” veszi, de a `DONTESEK.md`-ben, a `dontesek/` és a `tobbi/` fájljaiban nem találtam rá döntést. A jelentés szerint 8 lap mondata tűnik el emiatt. |
| 2. Lapgen-teszt a beírás után | **ELTÉRÉS** | `eszkozok/lapgen/tesztek/teszt_kereszthiv.py:74` | A head-en 47/47, a beírt fán 1 bukás: `test_a_hamart_szamai_a_regi_lappal_egyeznek` (`[] != ['Jer 6:7', 'Jer 51:46', 'Ez 12:19', 'Mik 6:12', 'Sof 1:9']`). Oka a számláló kiesése. Folt nincs rá, a jelentés nem említi. Egyenként futtatva még: `teszt_szocikkek`, `teszt_vaz`, `teszt_lxx`, `teszt_regresszio` a head-en és a beírt fán is zöld; a többi lapgen-teszt nem futott. |
| 3. E26 kapu | **ELTÉRÉS** | `folt/a_tanuk.patch`, `tanuk.tsv:17` | A `com` klónon `futtat.py --valtozott … --diff-alap 8f7d92b36 --diff-fej HEAD`: kód 1, `E26 HIBA`: az új LXX_OS-sor egy már kiosztott helyőrzőre hivatkozik (a végleges szám: N249 (`adat/szamkiosztas_naplo.tsv:998`)). A beírási PR ettől piros. |
| 4. Hiányzó napló őre | **ELTÉRÉS** | `folt/a_sornaplok.patch` (`sorlanc_hiba`) | Ellenpélda: a `karoli_kh/naplo.tsv` törölve ÉS a KH-táblából 100 sor kivéve: `teszt_sornaplok.py` kód 0, `adatvedelem_tesztek.py` (`GITHUB_ACTIONS=true`) kód 0. A híd naplójának törlését a `teszt_sornaplok.py` szintén átengedi. Napló mellett a módosítást észreveszi (kód 1). |
| 5. Nem kiürítésre szánt cella | **ELTÉRÉS** | `folt/a_sornaplok.patch` (`uritett_hiba`); `eszkozok/azonossag/naplo.py:643` | Ellenpélda: az ép G0026 (ἀγάπη) cella kiürítve, egy 653. naplósorral: `teszt_sornaplok.py` OK, `utomeres` RENDBEN, `lsj_forras_javit.py --ellenoriz` rendben, a négy szám **angol 653/653**. Az ág csak az `ok` mezőt nézi, a 652-es listát nem. A kapitányi döntés (`ATADO.md`, 1.): „a teszt bukjon, ha egy nem kiürítésre szánt cella üres”. |
| 6. Elszámolás | **ELTÉRÉS** | `eszkozok/elszamolas/elszamolas.py:270` | `Kornyezet.lsj()` a 255 cserére: a head-en 255-nek van régi alakja, a beírt fán 0-nak. A `teszt_elszamolas.py` már a head-en is bukik (1789 eltérés), a beírás után 1844. A többlet 55 tételét nem bontottam fel. Folt nincs, a jelentés csak annyit mond, hogy az elszámolás-teszt nem futott. |
| 7. Közös fájlok szövege | **ELTÉRÉS** | `adat/SEMA.md:2739` | A SEMA 2.75 a beírás után hamis: „A nyers tábla érintetlen marad (kimeneti csere nincs)”, és a `modul_hash` „a nyers modul-szöveg” lenyomata. A szerződés a SEMA sorait szövegként vagy foltban kéri; egyik sincs. Ugyanígy elavul a `karoli_kh_szuro.py` docstringje („a forráshoz hű (nyers) tábla”). |
| 8. Listakészítők | **ELTÉRÉS** | `lsj_zaras.py:50`, `lxx_vak_minta.py:90` | A fájlt előbb nyitják írásra, és csak utána hívják az új `alap_commit()`-ot. A beírt, nem commitolt klónon futtatva mindkettő `Hiba`-val megáll, és a beadandó lista kiürül: 871 646 → 0 és 72 520 → 0 bájt. |
| 9. Hibás görög alak az új cellákban | **ELTÉRÉS** | `lsj_csere_irhato.tsv` | 5 cella: G1920 ἐπιγενν-γίνομαι, G1921 ἐπιγενν-γῑνώσκω, G2607 καταγηρ-γῑνώσκω, G4266 προγεωργ-γίνομαι, G4267 προγεωργ-γῑνώσκω (más szó előtagja; helyesen ἐπι-, κατα-, προ-). A javítótáblán át ma is ez látszik, tehát nem romlás, de a beírás a forrásadatba viszi. Az `lsj_forras_javit.py`-ban nem találtam előtag-kiegészítést; hogy a Perseus-XML-ben is így áll-e: NEM ELLENŐRIZHETŐ. |
| 10. G0211, G2436 jelzése | **ELTÉRÉS** | `MERES.md:127` | „a jelzés ellenőrizendő”: az „önálló szócikke nincs” mondatnak a vak ítélet ellentmond (`sajat`). Az ellenőrzés nyoma nincs meg, a két sor mégis a 255 között áll, a mondattal együtt, és a jelentés nem sorolja fel nyitottként. |
| 11. Vezérszkript és sornapló | **ELTÉRÉS** (kisebb) | `proba_beiras.py` `beir`; `sornaplo.py:454` | Kódból, nem futtatva: ha egy lépés az első írás után áll meg, nincs visszaállítás és figyelmeztetés a félig írt fára, és a `main` csak az `Allj`-t fogja el. Az `alap_commit()` a `--gyoker` helyett mindig a saját repót nézi, így más fáról készült lista rossz `alap=` commitot kaphat. |
| Foltok, tesztgyengítés | OK | `folt/*.patch` | A `test_y4` csak a megnevezett PERSEUS_XML + LSJ-cella hármast engedi (D71). A `teszt_folt_kapu` új kivétele üres táblára szól, indokkal. A többi folt tesztet ad hozzá, nem vesz el. Az új őrök hiányai: 4. és 5. |
| LSJ-csere, 255 | OK | `lsj_csere_irhato.tsv` | Saját szkript: régi érték, hash és új érték 255/255; kettőzött kulcs 0; más LSJ-sor nem változott (5522). `regi_proba` mind `hibas`, a tanúidézet mind az eredménytábla szövegének eleje. A 237 `perseus_csere` címszavából 19 tér el a Strong-lemmától, mind írásváltozat (pl. γιγνώσκω / γινώσκω). |
| LSJ-kiürítés, 652 | OK | `lsj_potszoveg_csere.tsv` | Mind `nincs_szocikk`, az új hash jó. A sablon nélküli sorok szűrése és a megnézett minta csak helykitöltőt és rövid nyelvtani utalást mutatott, szótári jelentést nem. A `regi_proba` és a `tanuk` mező `-` (a szerkesztő: „Igen, törölhető”). |
| LXX, 89, és a híd, 2 | OK | `lxx_csere_irhato.tsv` | Mind πρωι, G5459 → G4404; az LXX_OS ugyanabban a Károli-versben 89/89 igazolja; a TAGNT Mt 16:3 is G4404. Más mező nem változott. Híd: H1242–G5459 88 → 1, H1242–G4404 47 → 134; a beírt Maculából újraszámolva ugyanennyi. |
| KH, törölt és kettőzött sorok | OK | `kh_sorlista.tsv` | A beírt kulcshalmaz pontosan a `megerositett` halmaz (23 979). A 4 kettőzött pár (Józs 2:15, 1Kir 11:11, 1Kor 7:4, 1Kor 12:11) sorai teljesen azonosak, egy-egy példány marad. A megmaradó 21 327 sor változatlan. |
| KH, könyvnevek | OK | – | A 2652 beszúrt sor könyvneve és versszáma egyezik a STEP-céllal (0 eltérés). A táblában két névalak él tovább (17 régi alak, pl. Ésa 1194), ahogy a `SORNAPLO.md` írja. 2 beszúrt sor forrása (`Hos.11.12`) nem létező Károli-vers; a sorok ma is a `mek_sorok()` útján jönnek, nem új hiba. |
| Sorhash-ek a friss alapon | OK | – | `sornaplo.py ujramer` (`kh`, `hid --tokenek`): elavult sor 0, bájtra azonos. `szaraz_proba.py lxx\|versmegf\|kh --ellenoriz`: 0 eltérés. |
| `olvaso_osszevet.py` lefedése | OK, hiányokkal | `olvaso_osszevet.py` | A 255 szó valódi blokkot ad, kivétel 0 (külön mérve); az eszköz maga nem bukna, ha mindkét fán ugyanaz a kivétel jönne. A teljes lexikonlapot nem veti össze, csak az LSJ-mondatot. A 9 lap újragenerálását nem ismételtem meg. |
| Négy szám | OK | – | `teszt_azonossag.py --negy-szam`: `lsj` angol 255/255, olvasó 255/255; `lsj_uritett` angol 652/652, olvasó `-` 652. Mindkét parancs 1-es kóddal zárul a minőségőr miatt (3 mérce sérül). |
| D98, a négy motívum | OK | `A_SZAL_PROBA.md` 6. | A 104 nyitott LSJ- és a 145 nyitott LXX-sor egyike sem esik a négy motívum 31 Strongjára; a 104-es lista egyezik az `lsj_zaras.tsv`-vel. |
| `szo_eredet`, 32 szó | OK | `A_SZAL_ESZKOZOK.md` 4. | Az összevetés ugyanazt a 32 Strongot adja. |
| KK4- és KH-eszközfolt | OK | `folt/kk4.patch`, `folt/kh_eszkozok.patch` | A `KK4Lanc` és a két új KH-teszt a beírt fán zöld. |
| Perseus-ellenőrzés | NEM ELLENŐRIZHETŐ | `A_SZAL_PROBA.md` 5. | Az XML nincs a repóban, nem töltöttem le. A helyi gép parancsa le van írva. |
| Titok, Sefaria-szöveg | OK | – | A változott fájlokban titokminta 0; a diffben a Sefaria csak névként áll. |
| `code-review` (medium) | OK | – | 6 lelet; saját méréssel vagy a kódból igazolva és átvéve: 4., 6., 8., 11. (kettő). A hatodik (elnyelt kivétel az összevetőben) a valós adaton nem fordul elő. |
| CI | NEM ELLENŐRIZHETŐ | – | `gh run list`: az `ellenorzes` a head-en `skipped` (51609773779). Helyette `futtat.py` a tartományra: kód 0. |
| A1, A2 | OK | – | A mérések proveniencia-sorral állnak. Az LSJ- és LXX-nyitottak valóban nyitottak; a hiányzó nyitott tétel: 10. pont. |
| A3–A6 | OK | – | A diff motívum-, Sod- vagy tanítói réteget nem érint. |

## Kötelező ellenőrzőlista

1. **Törölt sorok.** A tartományban adatsor nem törlődött. A beírás a KH-ból 11 080 sort töröl (`kiesik` 11 034, `jelolt` 42, kettőzött 4) és 2652-t szúr be; a versmegfeleltetés javítótáblájából 436-ot töröl; 652 LSJ-cella ürül.
2. **Kulcstartomány.** Az LSJ előtte és utána 5522 sor, Strong nem tűnik el.
3. **Nulla-diff hatóköre.** Az `lsj` db-tábla, a javított Macula-token, a híd, a versmegfeleltetés és a KH-lista 0 eltérésű. Nem vonatkozik a KH-számlálóra, a nyers LSJ-cellát olvasókra (68 Strong) és a teljes lexikonlapokra.
4. **Táblák sorszáma.** A tartományban az `adat/` és a `konkordancia/` egyetlen fájlja sem változott (`git diff --name-only`): Δ = 0. A beíráskor: KH −8428, versmegfeleltetés-javítás −436, a többi 0. Bontás: `SORNAPLO.md`, `MERES.md`.
5. **Tiltások.** Éles tábla nem íródott; `Karoli_Strong_*` fájl a beírt fán sem változott; Perseus-XML nincs a repóban.

Már a head-en is bukik, nem a szál hibája: `teszt_elszamolas.py`, `teszt_f212_cs3.py` (1). A `com` klónon az E56 is HIBA; az üzenete a korábbi BDB-táblaváltozásokat nevezi meg.

## Az eltérések súlyossági sorrendben

1. **Az őrök átengedik az adatvesztést** (4., 5.): a közös író előtt javítandó, ellenpélda-teszttel.
2. **A beírási PR piros lenne** (2., 3.): egy lapgen-teszt és az E26.
3. **Döntés kell:** a G1941 mondata és a „MEK nem erősíti meg” mondatok eltűnése (1.); a hibás előtagú 5 cella (9.); a G0211 és a G2436 jelzése (10.).
4. **Hiányzó folt vagy szöveg:** elszámolás (6.), SEMA 2.75 (7.).
5. **Eszközhibák:** listakészítők (8.), vezérszkript és `--gyoker` (11.).

*A mentéskor a 3. tétel mondata a push-kapu (E26) miatt módosult: a régi helyőrző neve helyett a végleges szám áll. Más nem változott.*
