# F268 — az olvasó terve (kód nélkül)

*Az F268 brief (`F268_OLVASOTERV_BRIEF.md`) tervdokumentuma. Az 1. szakasz a Biblialex saját kereszthivatkozás-rendszere (a szerkesztő, 2026-12-07); a 2. lépés (utak és kínálat) és a 3. lépés (formapárosítás) itt; a 4. lépés ⛔ a szerkesztőé: a hat út, a sorrendjük, a „nem kell” lista és a 3. lépés kérdései. Az 5–9. lépés (mockup, útpróba, teljes jegyzék, navigáció, építési sorrend) később kerül ide.*

*Modell: `claude-opus-5-5` (kért: Opus, medium). Proveniencia: scope=a blokk-tervezőtábla `kartyak.json` 122 kártyája (artifact `TLL6q6XUeSRyLis2Qu1r9o`, verzió `1795461118-131d`: `id`, `tipus`, `mai_hely`, `hu_pct`, `hu_allapot`, `licenc`, `jog`, `minta`), `naplok/OLVASO_LEKERDEZESEK_STATIKUSAN_2026-12-01.md` „A felület-session mockupjai…” 2. (47 elem), `naplok/OLVASO_FELULET_STATIKUSAN_2026-12-01.md` 2. (F1–F30), `naplok/FABLE_VALASZ_OLVASOTERV_SORREND_2026-12-06.md`, `naplok/F268_dontesi_lista.md`; a 12 új kártya: `naplok/plusz_adatblokk_2026-12-06/uj_kartyak.json` és `naplok/PLUSZ_ADATBLOKK_FELMERES_2026-12-06.md` 10. (#1062; a magyar-lefedés frissebb számai is innen) | forras=read_file és git, csak olvasás; a besorolás (melyik kártya melyik kérdésre felel, réteg, alapállás) értelmezés, a lefedés számait szkript számolta és ellenőrizte (minden kártya pontosan egy csoportban) (manual) | ts=2026-12-06; az 1. szakasz és az átdolgozás 2026-12-07.*

## 1. Mi a Biblialex: saját kereszthivatkozás-rendszer

*A szerkesztő, 2026-12-07, az integrátoron át, szó szerint: „az nem volt világos az olvasóban, hogy nem csak a motivumot olvassuk, hanem ez egy sajár keszthivatkozás rendszer?”, majd: „dolgozza át a tervet, a motivum igehelyei kereszthivatkozás alkotnak”.*

- **A rendszer:** a Biblialex nem csak motívumot ad az olvasónak, hanem saját kereszthivatkozás-rendszert. Egy motívum igehelyei egymás kereszthivatkozásai: a motívum minden helye a többi helyére utal. Ezt egészítik ki a típusos kapcsolatok (`adat/kapcsolatok.tsv`: típus, funkció, PaRDeS-szint, indoklás) és a motívumközi kapcsolatok (`adat/motivum_kapcsolatok.tsv`). A kereszthivatkozás adat; a lexikonlap és az olvasó a nézete.
- **Mérete ma** (scope=`adat/motivumok.tsv`, `adat/elofordulasok.tsv`, `adat/kapcsolatok.tsv`, `adat/motivum_kapcsolatok.tsv` | forras=split-olvasó szkript | ts=2026-12-07): 9 motívum (8 publikálható, 1 feldolgozás alatt), 251 előfordulás-sor 246 különböző igehelyen; ebből motívumon belül 11 256 irányított hivatkozás (minden hely a motívum többi helyére). 86 típusos kapcsolat (61 párhuzam, 10 kontraszt, 7 variáns, 7 beteljesedés, 1 előkép), mindnek van funkciója és PaRDeS-szintje, 71-nek indoklása; 76 végponti igehelyük közül 3 nem motívumhely. 4 motívumközi kapcsolat. A saját hivatkozás így **249 igehelyen** áll.
- **Az olvasóban:** a „Kereszthivatkozás” panelen a saját hivatkozás áll elöl (1.5): a motívum többi helye, a típusos kapcsolatok funkcióval és egy sor indoklással, a motívumközi kapcsolat; utána a Károli saját kereszthivatkozása és a TSK, külső forrásként (1.8). Az alapnézeten a saját hivatkozás jele látszik (2.11 B).
- **Ami még nem mért:** a saját hivatkozás és a TSK átfedése (hány saját pár szerepel a TSK-ban is); az összevetés a mockup előtt nem kell, a lapra nem kerül szám belőle.

## 2. Utak és kínálat

**Lelet:** a hat út 47 kérdése a 134 kártyából (122 + a szerkesztő 2026-12-06-i döntésével 12 új) **66-et használ** (ebből 61 önálló blokk, 5 adatként egy blokk mögött), **66 nem kell**, **2 kérdés** a szerkesztőnek. A kell-kártyákból 23 olyat ad, amit magyarul csak mi adunk (★). Egy kérdésre nincs kártya: a fejezetkalauz („mi van ebben a fejezetben?”) a 122 között nem szerepel, új blokk-jelölt.

### 2.1 Hogyan olvasd

- **Az utak sorrendje** (az integrátor döntése, 2026-12-06, a pluszunk felmérése szerint; a szerkesztő: „igen újra vezessük át”): ige, szó, vers szavanként, motívum, keresés, telefon.
- **Változat:** a terv a magyar változatra szól (a mérce: „magyarul ad választ”); az angol változat (biblialex.org/en) olvasójának útjai külön terv, később (N-F268r). Az angol szótárak (BDB, Thayer, SDBH, LSJ) tartalomként a magyar változatban is megmaradnak a szó-lapon, „angol eredeti” jelöléssel (DT991); csak az angol felület útjai későbbiek.
- **A mérce** (a brief 3. szakasza): egy kártya akkor kell, ha egy út kérdésére válaszol; magyarul ad választ, vagy „angol eredeti” jelölést kap (DT991); megmondható, hány koppintásra van a Károli-szövegtől. Rangsor: ★ = magyarul csak mi adjuk; a többit az olvasó máshol is megkapja.
- **Mélység:** rövid / tanulmányi / teljes (a tervezőtábla javasolt fokozatai; a szerkesztő még nem erősítette meg, `F268_dontesi_lista.md` 1.4).
- **Réteg:**
  - `A0` — alapnézet: a fejezetlap Károli-szövege
  - `R1` — szókártya: szóra koppintás
  - `R2` — vers nézet: versszámra koppintás; egész részre bekapcsolva a kibontott rész
  - `R3` — szó-lap, teljes mélység: a szókártyáról tovább
  - `K` — keresőlap
  - `L` — lexikonlap (átlépés; nem az olvasó része)
- **Alapállás:** be/ki az adott rétegen. Az alapnézet egyszerű, az apparátus rétegenként kapcsolható, az előfizetésen belül (DT-F268j): az `A0` rétegen alapból csak a Károli-szöveg, a navigáció és a saját kereszthivatkozás jele áll (DT-F268l pontosítja).
- **Koppintás:** a Károli-szövegtől számolva (0 = az alapnézeten látszik).
- A jogosultság és a kiszolgálás módja (statikus, kliens, szerver) itt nem szerepel: a 7. lépésé (DT-F268f).

### 2.2 1. út — Igét olvas

*A Károli-szöveget olvassa fejezetenként; minden más egy koppintásra.*

| # | Az olvasó kérdése | Válaszoló kártya | Mélység | Réteg | Alapállás | Koppintás | Megjegyzés |
|---|---|---|---|---|---|---|---|
| 1.1 | Mit mond a szöveg? | `szoveg.karoli` | rövid | A0 | be | 0 |  |
| 1.2 | Hol vagyok, hogyan lépek a következő fejezetre? | — | — | A0 | be | 0 | navigáció (FM1–3, 9); a 8. lépés |
| 1.3 | Mi van ebben a fejezetben? (fejezetkalauz, DT-F268h) | — | rövid | A0 | ki | 1 | **hiány: nincs rá kártya a 122 között**; a régi mockup (FM31) a böngészőben számolta; új blokk-jelölt, a mockupon dől el (DT1075) |
| 1.4 | Mit jelent ez a régies szó mai nyelven? | `biblia.modern` | rövid | A0 | ki | 1 | bibliaválasztó |
| 1.5 | Hova utal ez a vers máshol a Bibliában? (Kereszthivatkozás panel, saját rész) | `vers.motivum` ★, `vers.kapcsolat` ★, `t.motivum_kapcsolatok` ★ | rövid | R2 | a jel az A0-n be, ahol saját hivatkozás van (a szerkesztő iránya, DT-F268l); a panel az R2-n be | 0–1 | a panel elején a saját hivatkozás: a motívum többi helye (egy motívum minden helye a többire utal), a típusos kapcsolatok funkcióval, PaRDeS-szinttel és egy sor indoklással, a motívumközi kapcsolat; ma 249 igehelyen (1. szakasz) |
| 1.6 | Ki ez a személy, hol ez a hely? | `vers.tipnr` | rövid | R1 | ki (névjel kapcsolóval) | 1 |  |
| 1.7 | Hogyan idézem pontosan? | — | — | A0 | be | 1 | kezelő (FM18), nincs kártya |
| 1.8 | Mit mondanak a hagyományos kereszthivatkozás-gyűjtemények? (Kereszthivatkozás panel, külső rész) | `vers.kh` ★, `vers.tsk` | rövid | R2 | be a panelen, a saját rész alatt; az A0-n a jelük ki | 1 | a Károli saját kereszthivatkozása és a TSK külső forrásként, forrásjelöléssel; a TSK szavazat szerinti sorrendben (N282) |
| 1.9 | Hogyan szól ez a vers a King James-fordításban, és melyik angol szó melyik eredeti szónak felel meg? | `biblia.kjv`, `vers.kjv` | rövid | A0 | ki (bibliaválasztó); a szavankénti Strong-réteg az R2-n ki | 1 | a szerkesztő, 2026-12-07: „tisztázzuk a licenszet a kjv kell”. A KJV szövege közkincs és tisztázott (DT210; `adat/licencek.tsv` KJV_teljes_szoveg: `kozkincs`; a `kereskedelmi=feltetelesen` csak az Egyesült Királyságbeli nyomtatásra és behozatalra szól, a Korona szabadalmi joga). **A szavankénti Strong-réteg (`vers.kjv`) licence tisztázás alatt áll** (CrossWire, GPL-jelzés; DT124/DT126; `KJV_Strongs_teljes`: tisztázatlan); addig csak a folyó szöveg mehet nyilvánosan |

### 2.3 2. út — Egy szóra kíváncsi

*Egy Károli-szóra koppint, és tudni akarja, mi áll mögötte.*

| # | Az olvasó kérdése | Válaszoló kártya | Mélység | Réteg | Alapállás | Koppintás | Megjegyzés |
|---|---|---|---|---|---|---|---|
| 2.1 | Milyen héber vagy görög szó áll a Károli szava mögött? | `vers.par` ★, `szoveg.par` ★ | rövid | R1 | be | 1 | ingyenes (DT1073); az A0-n az aláhúzás alapból ki, a koppintás mindig működik |
| 2.2 | Mit jelent itt, ebben a versben? | `szo.ebben` ★, `vers.jelentespont` ★ | rövid | R1 | be | 1 | a szókártya első sora: a versre érvényes szótári pont, forrásjelöléssel (a teljes magyar szócikkből; pontos vagy egyjelentésű: H 49,8%, G 47,5% minden szóra, a ritka szavaknál kb. 94%); ahol nincs pontos pont, a rövid jelentés (2.3) áll elöl. Javaslat: egy sor, ezért az ingyenesben is (S28: az ingyenesben rövid); a teljes szócikk a kiemelt ponttal a 2.9-ben |
| 2.3 | Mit jelent röviden, magyarul? | `szo.szotar`, `szo.szotar@g`, `szo.bdb_apparatus` ★, `szo.magyar_gorog` ★ | rövid | R1 | be | 1 | ahol nincs versre érvényes pont, ez áll elöl; a BDB és a Thayer az ingyenesben rövid (S28); a görög Strong-glossza a terv szerint magyar, a fordítás után (ma 4,9%; a szerkesztő: „úgy vegyük figyelembe hogy le lesz forditva”; N177) |
| 2.4 | Hogyan ejtem ki? | `szo.kiejtes` ★, `t.kiejtes_heber_kivetelek` | rövid | R1 | be | 1 | magyaros kiejtés (új kártya, a szerkesztő 2026-12-06); a kivétellista adatként |
| 2.5 | Milyen alakban áll itt? | `vers.morf_hu` ★, `vers.macula_morf`, `vers.gorog_morf` | rövid | R1 | be (magyar feloldás), ki (kód) | 1 | a görög alak magyar kulcsa még hiányzik (`vers.gorog_morf`: kód 100%, magyar 0%) |
| 2.6 | Hogyan fordítja a Károli máshol ezt a szót? | `szo.karoli_alakok` ★, `szo.karoli_alakok@g` ★ | tanulmányi | R1 | be | 1 |  |
| 2.7 | Hányszor és hol fordul elő? | `szo.elofordulas`, `szo.elofordulas@g`, `szo.usz` | tanulmányi | R1 | be (szám), ki (versek) | 1–2 |  |
| 2.8 | Mi a görög megfelelője a Septuagintában, ill. a héber háttere? | `szo.lxx_bridge`, `szo.heber_hatter` | tanulmányi | R1 | ki | 1 |  |
| 2.9 | Mit mond róla a teljes szótár, és melyik pontja érvényes ebben a versben? | `szo.bdb_apparatus` ★, `szo.magyar_gorog` ★, `vers.jelentespont` ★ | teljes | R3 | be | 2 | előfizetés (S28: az ingyenesben rövid); a versre érvényes pont a szócikkben kiemelve (javaslat; formája a mockupon) |
| 2.10 | Hol idézi a szótár ezt a szót, és mi áll ott a Károliban? | `t.bdb_karoli` ★ | teljes | R3 | be (a szócikk igehelyeinél) | 2 | adatként a magyar BDB-szócikk mögött: a szótár idézett héber alakja mellett a Károli szava (62 526 sor, 674 héber Strong; magyarul sehol); a szócikkbe még be kell kötni (kb. 1 session-óra ×1,7, `PLUSZ_ADATBLOKK_FELMERES` 10.); előfizetés |
| 2.11 | Mit mond az eredeti angol szócikk? | `szo.bdb_angol`, `szo.thayer`, `szo.tbesh`, `szo.tbesg` | teljes | R3 | ki (lenyíló) | 2–3 | „angol eredeti” jelöléssel (DT991); máshol is megkapja |
| 2.12 | Melyik jelentésmezőbe tartozik, mik a rokon szavai? | `szo.sdbh`, `szo.sdgnt`, `szo.ubs_dbh`, `szo.ubs_dntg`, `szo.oshl_csalad` | teljes | R3 | ki | 2–3 | az SDBH, az SDGNT és az UBS „angol eredeti” |
| 2.13 | Mit jelentett a Biblián kívüli görögben? | `szo.lsj` | teljes | R3 | ki | 3 | „angol eredeti” |
| 2.14 | Milyen rokon szava van az arabban, a szírben, az etiópban? | `szo.rokon_nyelvek` | teljes | R3 | ki | 2 | az angol BDB-ben megvan, a magyarból kiesett (új kártya) |
| 2.15 | Hogyan áll a szó az összes helyén, egymás alatt, a Károli-párral és az LXX-szel? | `szo.elofordulas`, `vers.par` ★, `vers.lxx_szavak` | teljes | R3 | ki | 2 | konkordancia (FM36–42 kérdése) |
| 2.16 | Ugyanezt a magyar szót más eredeti szóra is használja-e a Károli? (hamis párhuzam) | `szo.karoli_alakok` ★, `szo.karoli_alakok@g` ★ | tanulmányi | R1 | be, csak ha a magyar szó más héber vagy görög szóra is áll | 1 | ⚠ jelzés a szókártyán: a fordított mutató (5.3) a szó felől; `ADATVAGYON_TERV` 19. pont (3b) |

### 2.4 3. út — Egy verset szavanként tanulmányoz (vers nézet; kibontott rész)

*Egy verset nyit ki az apparátusával; ugyanez a réteg egész részre bekapcsolva a kibontott rész (DT-F268i). Három kapcsoló: jelentéspont, Károli-pár, LXX.*

| # | Az olvasó kérdése | Válaszoló kártya | Mélység | Réteg | Alapállás | Koppintás | Megjegyzés |
|---|---|---|---|---|---|---|---|
| 3.1 | Milyen szavak állnak a versben az eredetiben, sorrendben? | `vers.karoli`, `vers.heber_csempe`, `biblia.tahot`, `biblia.tagnt` | tanulmányi | R2 | be | 1 |  |
| 3.2 | Melyik Károli-szó melyik eredeti szónak felel meg? (Károli-pár kapcsoló) | `vers.par` ★, `t.frazis_pozicio` | tanulmányi | R2 | be | 1 | a frázis-pozíció tábla adatként adja a kiemelést; a Károli-pár 78,2%-os, a maradék nagyrészt nem hiba (Fable, 2. kérdés) |
| 3.3 | Mit jelent itt, ebben a versben ez a szó? (jelentéspont kapcsoló) | `szo.ebben` ★, `vers.jelentespont` ★, `vers.eredeti`, `vers.ubs` | tanulmányi | R2 | be a ritka és pontos jelentéspontú szavaknál, a többi ki (javaslat; az 5. lépésen a szerkesztő elé) | 1 | a versre érvényes jelentés forrásjelöléssel (új kártya; pontos vagy egyjelentésű: H 49,8%, G 47,5% minden szóra, a ritka szavaknál kb. 94%); az UBS „angol eredeti”; a görög rövid jelentés magyar, a fordítás után (N177); a közelítő szavak aránya Jónás 1-ben mérési pont |
| 3.4 | Milyen nyelvtani alakban áll, és mit tesz itt a névelő, a kötőszó, a tárgyjelölő? | `vers.morf_hu` ★, `vers.macula_morf`, `vers.gorog_morf`, `vers.nyelvtani` ★ | tanulmányi | R2 | ki | 1 | a nyelvtani szavak a tokenek kb. 45%-a: szótári pont helyett szerep (új kártya) |
| 3.5 | Mit tett a görög fordító? (LXX kapcsoló) | `vers.lxx_csempe`, `vers.lxx_szavak`, `vers.macula_gorog`, `vers.lxx_dontes` ★, `vers.lxx_tobblet`, `biblia.lxx` | tanulmányi | R2 | ki | 1 | az LXX-párosítás 78,6%-os: valódi rés (Fable, 2. kérdés); az LXX-többlet 106 jelölt sora betöltésre vár |
| 3.6 | Ugyanazt a görög szöveget fordította-e a Károli, mint a mai kritikai szöveg? | `vers.valtozat` ★ | tanulmányi | R2 | be, csak eltérésnél | 1 | 2 857 Károli-szó 1 580 ÚSZ-versben TR-olvasaton (új kártya); magyarul sehol nincs |
| 3.7 | Más-e itt a versszám, mint a héberben, az angolban vagy a görögben? | `vers.versszamozas` ★, `vers.lxx_versszam` ★ | rövid | R2 | be, csak eltérésnél | 1 | a Károli–héber versmegfeleltetés egyik mockup-elemen sem állt (Fable, 1. kérdés) |
| 3.8 | Hogyan látszik mindez egy egész részen? | — | tanulmányi | R2 | ki (rész-kapcsoló) | 1 | kibontott rész: a fenti kártyák egész részre; először Jónás 1 (DT-F268i); a görgetési hossz és a részfájl mérete mérési pont |

### 2.5 4. út — Egy motívumot követ végig (kis rész)

*A versnél jelzést lát, átlép a motívumra; a motívumcikk megjelenítése nem része az olvasónak (DT1074).*

| # | Az olvasó kérdése | Válaszoló kártya | Mélység | Réteg | Alapállás | Koppintás | Megjegyzés |
|---|---|---|---|---|---|---|---|
| 4.1 | Tartozik-e ez a vers egy motívumhoz? | `vers.motivum` ★, `t.igehely_tartomany` | rövid | R2 | a jel az A0-n be (a saját kereszthivatkozás jele, DT-F268l), a motívumsor az R2-n be | 0–1 | a tartomány-tábla adatként oldja fel a „1Móz 14:18-20” alakot |
| 4.2 | Mi ez a motívum röviden? | `lex.kivonat` ★ | rövid | R2 | be | 1 | a motívumsor a motívum nevét és a kivonat első mondatát azonnal mutatja (2.11 A; jóváhagyva 2026-12-07) |
| 4.3 | Mely más helyek tartoznak ugyanehhez a motívumhoz, és miért? | `vers.motivum` ★, `vers.kapcsolat` ★ | rövid | R2 | be | 1 | a Kereszthivatkozás panel saját része (1.5): a motívum többi helye és a típusos kapcsolatok indoklással |
| 4.4 | Van-e tanulmány erről a versről? | `vers.tanulmany` ★ | rövid | R2 | be | 1 |  |
| 4.5 | Hol olvashatom végig? | — | — | L | — | 2 | átlépés a lexikonlapra; a 40 lexikon-szakaszból az olvasóban csak a kivonat és a kiejtés adata |

### 2.6 5. út — Keres

*Igehelyet, magyar szót, kifejezést vagy eredeti szót keres.*

| # | Az olvasó kérdése | Válaszoló kártya | Mélység | Réteg | Alapállás | Koppintás | Megjegyzés |
|---|---|---|---|---|---|---|---|
| 5.1 | Hol van ez az igehely? | — | — | A0 | be | 1 | navigáció (FM3) |
| 5.2 | Hol szerepel ez a magyar szó vagy kifejezés? | `kereses.szo`, `kereses.frazis` | rövid | K | be | 1 | a nem fizetőnek cím- és kivonat-keresés (DT1003) |
| 5.3 | Melyik héber vagy görög szót fordítja a Károli ezzel a magyar szóval? | `szo.karoli_alakok` ★, `szo.karoli_alakok@g` ★, `kereses.szo` | rövid | K | be | 1 | fordított mutató: a Károli–Strong párosítás a magyar szó felől (kész, nyílt adat; magyarul csak szótári mélységű van, W18); formája (keresőtalálat vagy saját lap) a mockupon |
| 5.4 | Hol áll ez a héber vagy görög szó? | `kereses.strong`, `kereses.heber` ★ | rövid | K | be | 1 |  |
| 5.5 | Melyik motívum szól erről? | `vers.motivum` ★ | rövid | K | be | 1 | motívum-címjegyzék (FM6) |
| 5.6 | Melyik versben áll együtt ez a két héber vagy görög szó? | `kereses.strong` | tanulmányi | K | ki (bővített keresés) | 1–2 | két Strong egy versben (`ADATVAGYON_TERV` 4. pont, C osztály: offline 1,09 MB-os index, online a mai keresés); a `t.strong_parok` statisztikája ehhez nem kell (3b) |

### 2.7 6. út — Telefonon, offline olvas

*Kis kijelzőn, gyakran net nélkül olvas.*

| # | Az olvasó kérdése | Válaszoló kártya | Mélység | Réteg | Alapállás | Koppintás | Megjegyzés |
|---|---|---|---|---|---|---|---|
| 6.1 | Olvashatom-e net nélkül? | `szoveg.karoli` | rövid | A0 | be | 0 | ingyenes offline Károli (DT983) |
| 6.2 | Mit érek el net nélkül egy szóról? | `szo.szotar`, `szo.szotar@g`, `vers.par` ★ | rövid | R1 | be | 1 | alapszótár (DT983) és Károli–Strong (DT1073); a csomag mérete mérési pont |
| 6.3 | Olvasható-e kis kijelzőn? | — | — | A0 | be | 0 | kezelő (FM25, FM11), nincs kártya |

### 2.8 A kártya-lefedés

| Csoport | Kártya | blokk | lexikon-szakasz | be nem kötött tábla | bibliaválasztó |
|---|---|---|---|---|---|
| kell (út kérdésére felel) | 66 | 55 | 1 | 5 | 5 |
| nem kell | 66 | 14 | 39 | 13 | 0 |
| kérdés a szerkesztőnek | 2 | 2 | 0 | 0 | 0 |
| **összesen** | **134** | 71 | 40 | 18 | 5 |

**Szabály a 18 be nem kötött táblára és a 40 lexikon-szakaszra** (a Fable 3. pontja):
- *Be nem kötött tábla:* blokk egyik sem lesz; öt adatként kell egy blokk mögött (`t.frazis_pozicio` a Károli-pár kiemeléséhez, `t.igehely_tartomany` a motívumjelhez, `t.kiejtes_heber_kivetelek` a kiejtéshez, `t.bdb_karoli` a magyar BDB-szócikk igehelyeinél, `t.motivum_kapcsolatok` a Kereszthivatkozás panel saját részében), a többi munkaadat, ellenőrző minta vagy a lexikonlapé.
- *Hatástörténet:* a Targum, a Vulgata, a Glossa, az egyházatyák, a rabbinikus helyek és a versláncok a lexikonlap rétege, nem olvasói út (a szerkesztő, 2026-12-06); a versláncok engedély nélkül sehová.
- *Lexikon-szakasz:* az olvasóban csak a `lex.kivonat` (a motívumjel előnézete) látszik; a többi a lexikonlapon él, az olvasó átlép rá (DT1074); a kiejtést a `szo.kiejtes` adja.

**A kell-kártyák útonként** (egy kártya több úté is lehet):

| Kártya | Típus | Magyar | Utak |
|---|---|---|---|
| `biblia.kjv` | biblia | angol (0%) | 1 |
| `biblia.lxx` | biblia | magyarul | 3 |
| `biblia.modern` | biblia | magyarul (100%) | 1 |
| `biblia.tagnt` | biblia | magyarul | 3 |
| `biblia.tahot` | biblia | magyarul | 3 |
| `kereses.frazis` | blokk | magyarul (100%) | 5 |
| `kereses.heber` ★ | blokk | magyarul (100%) | 5 |
| `kereses.strong` | blokk | magyarul (100%) | 5 |
| `kereses.szo` | blokk | magyarul (100%) | 5 |
| `lex.kivonat` ★ | szakasz | magyarul (100%) | 4 |
| `szo.bdb_angol` | blokk | angol (0%) | 2 |
| `szo.bdb_apparatus` ★ | blokk | magyarul (100%: 8 099) [felmérés] | 2 |
| `szo.ebben` ★ | blokk | magyarul (100%) | 2, 3 |
| `szo.elofordulas` | blokk | magyarul | 2 |
| `szo.elofordulas@g` | blokk | magyarul | 2 |
| `szo.heber_hatter` | blokk | magyarul | 2 |
| `szo.karoli_alakok` ★ | blokk | magyarul (100%) | 2, 5 |
| `szo.karoli_alakok@g` ★ | blokk | magyarul (100%) | 2, 5 |
| `szo.kiejtes` ★ | blokk, új | magyarul (100%) | 2 |
| `szo.lsj` | blokk | angol (0%) | 2 |
| `szo.lxx_bridge` | blokk | magyarul | 2 |
| `szo.magyar_gorog` ★ | blokk | magyarul (100%: 5 426 / 5 426) [felmérés] | 2 |
| `szo.oshl_csalad` | blokk | magyarul | 2 |
| `szo.rokon_nyelvek` | blokk, új | magyarul | 2 |
| `szo.sdbh` | blokk | angol (0,2%) [felmérés] | 2 |
| `szo.sdgnt` | blokk | angol (0,1%) | 2 |
| `szo.szotar` | blokk | magyarul (100%) | 2, 6 |
| `szo.szotar@g` | blokk | magyar a fordítás után (ma 4,9%; N177) [felmérés] | 2, 6 |
| `szo.tbesg` | blokk | angol (4,9% Strongra; 2,5% a 10 847 bejegyzésre) [felmérés] | 2 |
| `szo.tbesh` | blokk | angol (87,5%) | 2 |
| `szo.thayer` | blokk | angol (0%) | 2 |
| `szo.ubs_dbh` | blokk | angol (0,4%) | 2 |
| `szo.ubs_dntg` | blokk | angol (0,3%) | 2 |
| `szo.usz` | blokk | magyarul | 2 |
| `szoveg.karoli` | blokk | magyarul (100%) | 1, 6 |
| `szoveg.par` ★ | blokk | magyarul (100%) | 2 |
| `t.bdb_karoli` ★ | nem_bekotott, adatként | magyarul (100%: 62 526 sor, 674 héber Strong) [felmérés] | 2 |
| `t.frazis_pozicio` | nem_bekotott, adatként | magyarul (100%) | 3 |
| `t.igehely_tartomany` | nem_bekotott, adatként | magyarul | 4 |
| `t.kiejtes_heber_kivetelek` | nem_bekotott, adatként | magyarul (100%) | 2 |
| `t.motivum_kapcsolatok` ★ | nem_bekotott, adatként | magyarul (100%) | 1 |
| `vers.eredeti` | blokk | héberül magyarul (100%: 8 513), görögül magyar a fordítás után (ma 4,9%) [felmérés] | 3 |
| `vers.gorog_morf` | blokk, új | angol (0%) | 2, 3 |
| `vers.heber_csempe` | blokk | magyarul | 3 |
| `vers.jelentespont` ★ | blokk, új | magyarul (100%) | 2, 3 |
| `vers.kapcsolat` ★ | blokk | magyarul (100%) | 1, 4 |
| `vers.karoli` | blokk | magyarul (100%) | 3 |
| `vers.kh` ★ | blokk | magyarul | 1 |
| `vers.kjv` | blokk | angol (0%) | 1 |
| `vers.lxx_csempe` | blokk | magyarul | 3 |
| `vers.lxx_dontes` ★ | blokk | magyarul (100%) | 3 |
| `vers.lxx_szavak` | blokk | magyarul | 2, 3 |
| `vers.lxx_tobblet` | blokk | magyarul | 3 |
| `vers.lxx_versszam` ★ | blokk | magyarul | 3 |
| `vers.macula_gorog` | blokk | magyarul | 3 |
| `vers.macula_morf` | blokk | magyarul | 2, 3 |
| `vers.morf_hu` ★ | blokk | magyarul (98,4%) | 2, 3 |
| `vers.motivum` ★ | blokk | magyarul (100%) | 1, 4, 5 |
| `vers.nyelvtani` ★ | blokk, új | magyarul (100%) | 3 |
| `vers.par` ★ | blokk | magyarul (100%) | 2, 3, 6 |
| `vers.tanulmany` ★ | blokk | magyarul (100%) | 4 |
| `vers.tipnr` | blokk | magyarul | 1 |
| `vers.tsk` | blokk | magyarul | 1 |
| `vers.ubs` | blokk | angol (0,4%) | 3 |
| `vers.valtozat` ★ | blokk, új | magyarul | 3 |
| `vers.versszamozas` ★ | blokk | magyarul | 3 |

*A „Magyar” oszlop a tervezőtábla 2026-11-23-i `hu_pct`-je; a „[felmérés]” jelű hat sor a 2026-12-06-i felmérés mért száma (`PLUSZ_ADATBLOKK_FELMERES` 10.). A görög Strong-glosszát (`szo.szotar@g`, `vers.eredeti` görög fele) a terv magyarnak veszi, a fordítás után (a szerkesztő, 2026-12-06: „úgy vegyük figyelembe hogy le lesz forditva”; N177); ★-ot nem kap, mert a rövid görög jelentés magyarul részben máshol is megvan (a Biblia-Felfedezőben).*

### 2.9 A „nem kell” lista

*A „nem kell” lista adatot nem töröl: a kártyát csak az olvasói utakról hagyja le; a blokk a lexikonlapon és az adatban marad (a szerkesztőnek elmondott pontosítás a 2026-12-07-i jóváhagyáskor).*

| Kártya | Típus | Indok |
|---|---|---|
| `vers.lxx_par` | blokk | versszintű együttelőfordulás-statisztika; a szavankénti párosítás (vers.macula_gorog) pontosabban felel ugyanarra |
| `szo.sece_h` | blokk | a Strong angol szócikke; a Strong-szótár és a TBESH ugyanazt bővebben adja |
| `szo.sece_g` | blokk | a Strong angol szócikke; a Strong-szótár és a TBESG ugyanazt bővebben adja |
| `szo.oshl` | blokk | TWOT- és BDB-azonosító: nyomtatott, fizetős művekre mutat; olvasói kérdés nincs rá |
| `szo.tw_h` | blokk | angol fordítói segédlet (translationWords); egyik út kérdésére sem felel, a lexikonlapon (4.3) él |
| `szo.tw_g` | blokk | angol fordítói segédlet (translationWords); egyik út kérdésére sem felel, a lexikonlapon (4.3) él |
| `szo.nyelvtani` | blokk | a szó-panel szűrője; a nyelvtani szavak szerepét a versben az új `vers.nyelvtani` adja (3.4) |
| `szo.mcged` | blokk | © Mounce, a kereskedelmi kiadásból kizárva; a Thayer és a TBESG fedi |
| `t.strong_parok` | nem_bekotott | együtt-előfordulási statisztika; a két szó együttes keresését (5.6) a kereső indexből adja, a pár-statisztika nem kell (a felmérés értéke 2: a Logosban van, magyarul nincs; súlyozási különbség) |
| `t.bdb_jp_sefaria` | nem_bekotott | munkaadat a BDB-illesztéshez, nem olvasói tartalom |
| `t.karoli_strong_kivonat` | nem_bekotott | 308 versnyi kivonat; a vers.par a teljes párosítás |
| `t.bdb_aranyminta` | nem_bekotott | ellenőrző minta (32 szó), nem olvasói tartalom |
| `t.thayer_aranyminta` | nem_bekotott | ellenőrző minta, nem olvasói tartalom |
| `t.karoli_variancia` | nem_bekotott | 23 vers, a kulcsai nem egyeznek a Strong-szótárral; a szo.karoli_alakok fedi (a felmérés értéke 2; súlyozási különbség) |
| `t.bdb_forras_javitas` | nem_bekotott | a javítás már a BDB-szövegben van; proveniencia, nem blokk |
| `t.bdb_igehely_javitas` | nem_bekotott | a javítás már a BDB-szövegben van; proveniencia, nem blokk |
| `t.jeloltek` | nem_bekotott | belső döntésnapló; a lexikonlap 3. szakaszáé |
| `t.lexikon_hivatkozasok` | nem_bekotott | 35 szó, angol; a lexikonlapé |
| `t.visszhang_megfelelok` | nem_bekotott | hatástörténet: a szerkesztő 2026-12-06-i döntése szerint a lexikonlap rétege (48 versnyi, motívumhoz kötött adat; a felmérés értéke 3, magyarul sehol) |
| `t.visszhang_tanuk` | nem_bekotott | hatástörténet, a lexikonlap rétege; az egyházatyai indexet az új `vers.atyak` hordozza, a 28 sor a lapé |
| `vers.targum` | blokk | hatástörténet: a lexikonlap rétege, nem olvasói út (a szerkesztő, 2026-12-06) |
| `vers.vulgata` | blokk | hatástörténet: a lexikonlap rétege, nem olvasói út (a szerkesztő, 2026-12-06); magyarul a szentiras.hu-n ingyen megvan |
| `vers.glossa` | blokk | hatástörténet: a lexikonlap rétege, nem olvasói út (a szerkesztő, 2026-12-06) |
| `vers.atyak` | blokk | hatástörténet: a lexikonlap rétege, nem olvasói út (a szerkesztő, 2026-12-06) |
| `vers.rabbinikus` | blokk | hatástörténet: a lexikonlap rétege, nem olvasói út (a szerkesztő, 2026-12-06) |
| `vers.verslancok` | blokk | licenc nincs megadva: engedély nélkül nem vehető át (a szerkesztő, 2026-12-06); hatástörténet, a lexikonlap rétege |
| `t.tematikus_sajat_szo` | nem_bekotott | egyetlen sor; a lexikonlapé |
| `lex.egyszeru_kolofon` | szakasz | a lexikonlap szakasza; az olvasó csak átlép a lapra, a teljes cikk megjelenítése későbbi lépés (DT1074) |
| `lex.tartalom` | szakasz | a lexikonlap szakasza; az olvasó csak átlép a lapra, a teljes cikk megjelenítése későbbi lépés (DT1074) |
| `lex.jelmagyarazat` | szakasz | a lexikonlap szakasza; az olvasó csak átlép a lapra, a teljes cikk megjelenítése későbbi lépés (DT1074) |
| `lex.1` | szakasz | a lexikonlap szakasza; az olvasó csak átlép a lapra, a teljes cikk megjelenítése későbbi lépés (DT1074) |
| `lex.1_1` | szakasz | a lexikonlap szakasza; az olvasó csak átlép a lapra, a teljes cikk megjelenítése későbbi lépés (DT1074) |
| `lex.1_2` | szakasz | a lexikonlap szakasza; az olvasó csak átlép a lapra, a teljes cikk megjelenítése későbbi lépés (DT1074) |
| `lex.1_3` | szakasz | a lexikonlap szakasza; az olvasó csak átlép a lapra, a teljes cikk megjelenítése későbbi lépés (DT1074) |
| `lex.1_4` | szakasz | a lexikonlap szakasza; az olvasó csak átlép a lapra, a teljes cikk megjelenítése későbbi lépés (DT1074) |
| `lex.1_5` | szakasz | a lexikonlap szakasza; az olvasó csak átlép a lapra, a teljes cikk megjelenítése későbbi lépés (DT1074) |
| `lex.2` | szakasz | a lexikonlap szakasza; az olvasó csak átlép a lapra, a teljes cikk megjelenítése későbbi lépés (DT1074) |
| `lex.2_1` | szakasz | a lexikonlap szakasza; az olvasó csak átlép a lapra, a teljes cikk megjelenítése későbbi lépés (DT1074) |
| `lex.3` | szakasz | a lexikonlap szakasza; az olvasó csak átlép a lapra, a teljes cikk megjelenítése későbbi lépés (DT1074) |
| `lex.4` | szakasz | a lexikonlap szakasza; az olvasó csak átlép a lapra, a teljes cikk megjelenítése későbbi lépés (DT1074) |
| `lex.4_1` | szakasz | a lexikonlap szakasza; az olvasó csak átlép a lapra, a teljes cikk megjelenítése későbbi lépés (DT1074) |
| `lex.4_2` | szakasz | a lexikonlap szakasza; az olvasó csak átlép a lapra, a teljes cikk megjelenítése későbbi lépés (DT1074) |
| `lex.4_3` | szakasz | a lexikonlap szakasza; az olvasó csak átlép a lapra, a teljes cikk megjelenítése későbbi lépés (DT1074) |
| `lex.4_4` | szakasz | a lexikonlap szakasza; az olvasó csak átlép a lapra, a teljes cikk megjelenítése későbbi lépés (DT1074) |
| `lex.4_5` | szakasz | a lexikonlap szakasza; az olvasó csak átlép a lapra, a teljes cikk megjelenítése későbbi lépés (DT1074) |
| `lex.4_6` | szakasz | a lexikonlap szakasza; az olvasó csak átlép a lapra, a teljes cikk megjelenítése későbbi lépés (DT1074) |
| `lex.4_7` | szakasz | a lexikonlap szakasza; az olvasó csak átlép a lapra, a teljes cikk megjelenítése későbbi lépés (DT1074) |
| `lex.4_8` | szakasz | a lexikonlap szakasza; az olvasó csak átlép a lapra, a teljes cikk megjelenítése későbbi lépés (DT1074) |
| `lex.4_9` | szakasz | a lexikonlap szakasza; az olvasó csak átlép a lapra, a teljes cikk megjelenítése későbbi lépés (DT1074) |
| `lex.4_10` | szakasz | a lexikonlap szakasza; az olvasó csak átlép a lapra, a teljes cikk megjelenítése későbbi lépés (DT1074); a kiejtést a szókártyán az új `szo.kiejtes` adja |
| `lex.4_11` | szakasz | a lexikonlap szakasza; az olvasó csak átlép a lapra, a teljes cikk megjelenítése későbbi lépés (DT1074) |
| `lex.4_12` | szakasz | a lexikonlap szakasza; az olvasó csak átlép a lapra, a teljes cikk megjelenítése későbbi lépés (DT1074) |
| `lex.4_13` | szakasz | a lexikonlap szakasza; az olvasó csak átlép a lapra, a teljes cikk megjelenítése későbbi lépés (DT1074) |
| `lex.4_14` | szakasz | a lexikonlap szakasza; az olvasó csak átlép a lapra, a teljes cikk megjelenítése későbbi lépés (DT1074) |
| `lex.miert_fontos` | szakasz | a lexikonlap szakasza; az olvasó csak átlép a lapra, a teljes cikk megjelenítése későbbi lépés (DT1074) |
| `lex.5` | szakasz | a lexikonlap szakasza; az olvasó csak átlép a lapra, a teljes cikk megjelenítése későbbi lépés (DT1074) |
| `lex.6` | szakasz | a lexikonlap szakasza; az olvasó csak átlép a lapra, a teljes cikk megjelenítése későbbi lépés (DT1074) |
| `lex.6_minosites` | szakasz | a lexikonlap szakasza; az olvasó csak átlép a lapra, a teljes cikk megjelenítése későbbi lépés (DT1074) |
| `lex.7` | szakasz | a lexikonlap szakasza; az olvasó csak átlép a lapra, a teljes cikk megjelenítése későbbi lépés (DT1074) |
| `lex.7_alatamasztas` | szakasz | a lexikonlap szakasza; az olvasó csak átlép a lapra, a teljes cikk megjelenítése későbbi lépés (DT1074) |
| `lex.8` | szakasz | a lexikonlap szakasza; az olvasó csak átlép a lapra, a teljes cikk megjelenítése későbbi lépés (DT1074) |
| `lex.9` | szakasz | a lexikonlap szakasza; az olvasó csak átlép a lapra, a teljes cikk megjelenítése későbbi lépés (DT1074) |
| `lex.10` | szakasz | a lexikonlap szakasza; az olvasó csak átlép a lapra, a teljes cikk megjelenítése későbbi lépés (DT1074) |
| `lex.11` | szakasz | a lexikonlap szakasza; az olvasó csak átlép a lapra, a teljes cikk megjelenítése későbbi lépés (DT1074) |
| `lex.12` | szakasz | a lexikonlap szakasza; az olvasó csak átlép a lapra, a teljes cikk megjelenítése későbbi lépés (DT1074) |
| `lex.kolofon` | szakasz | a lexikonlap szakasza; az olvasó csak átlép a lapra, a teljes cikk megjelenítése későbbi lépés (DT1074) |

### 2.10 Kártyák, amelyekről a szerkesztő dönt

| Kártya | Ajánlás | Indok |
|---|---|---|
| `vers.bsb` | nem kell | angol fordítás szavanként (CC0); az eredeti szó rövid jelentését magyarul a `vers.eredeti` adja (a görögét a fordítás után), a magyar olvasónak a Károli-pár felel; máshol ingyen megvan; csak a párhuzamos nézet (FM35) hordozza |
| `vers.nave` | nem kell | angol témanevek (0,5% magyar); egyik út kérdése sem tárgymutatóé; angolul máshol ingyen megvan; a „Témák” fül és chip (FM15, 17, 20) hordozza. A témanevek magyarra fordítása (kb. 25 USD ×1,7, `PLUSZ_ADATBLOKK_FELMERES` 10.) magyar pluszt adna, mert magyarul teljes bibliai tárgymutató nincs (W6). A mérlegelés: nem kell, mert egyik út sem kérdez tárgymutatót; döntés nincs róla |

### 2.11 Hol látszik az erősség: a ★ kártyák koppintásszáma és alapállása

*Az integrátor kérése (2026-12-06) a szerkesztő mondatára: „és igen. ami az erősség igy mélyen van”. A tábla a 2.2–2.7 soraiból generált; egy kártya több kérdésnél is állhat.*

| ★ kártya | Legkisebb koppintás alapállásban | Előfordulás: kérdés · réteg · alapállás · koppintás |
|---|---|---|
| `t.motivum_kapcsolatok` | 0 | 1.5 · R2 · a jel az A0-n be, ahol saját hivatkozás van (a szerkesztő iránya, DT-F268l); a panel az R2-n be · 0–1 |
| `vers.kapcsolat` | 0 | 1.5 · R2 · a jel az A0-n be, ahol saját hivatkozás van (a szerkesztő iránya, DT-F268l); a panel az R2-n be · 0–1; 4.3 · R2 · be · 1 |
| `vers.motivum` | 0 | 1.5 · R2 · a jel az A0-n be, ahol saját hivatkozás van (a szerkesztő iránya, DT-F268l); a panel az R2-n be · 0–1; 4.1 · R2 · a jel az A0-n be (a saját kereszthivatkozás jele, DT-F268l), a motívumsor az R2-n be · 0–1; 4.3 · R2 · be · 1; 5.5 · K · be · 1 |
| `kereses.heber` | 1 | 5.4 · K · be · 1 |
| `lex.kivonat` | 1 | 4.2 · R2 · be · 1 |
| `szo.bdb_apparatus` | 1 | 2.3 · R1 · be · 1; 2.9 · R3 · be · 2 |
| `szo.ebben` | 1 | 2.2 · R1 · be · 1; 3.3 · R2 · be a ritka és pontos jelentéspontú szavaknál, a többi ki (javaslat; az 5. lépésen a szerkesztő elé) · 1 |
| `szo.karoli_alakok` | 1 | 2.6 · R1 · be · 1; 2.16 · R1 · be, csak ha a magyar szó más héber vagy görög szóra is áll · 1; 5.3 · K · be · 1 |
| `szo.karoli_alakok@g` | 1 | 2.6 · R1 · be · 1; 2.16 · R1 · be, csak ha a magyar szó más héber vagy görög szóra is áll · 1; 5.3 · K · be · 1 |
| `szo.kiejtes` | 1 | 2.4 · R1 · be · 1 |
| `szo.magyar_gorog` | 1 | 2.3 · R1 · be · 1; 2.9 · R3 · be · 2 |
| `szoveg.par` | 1 | 2.1 · R1 · be · 1 |
| `vers.jelentespont` | 1 | 2.2 · R1 · be · 1; 2.9 · R3 · be · 2; 3.3 · R2 · be a ritka és pontos jelentéspontú szavaknál, a többi ki (javaslat; az 5. lépésen a szerkesztő elé) · 1 |
| `vers.kh` | 1 | 1.8 · R2 · be a panelen, a saját rész alatt; az A0-n a jelük ki · 1 |
| `vers.lxx_dontes` | 1 | 3.5 · R2 · ki · 1 |
| `vers.lxx_versszam` | 1 | 3.7 · R2 · be, csak eltérésnél · 1 |
| `vers.morf_hu` | 1 | 2.5 · R1 · be (magyar feloldás), ki (kód) · 1; 3.4 · R2 · ki · 1 |
| `vers.nyelvtani` | 1 | 3.4 · R2 · ki · 1 |
| `vers.par` | 1 | 2.1 · R1 · be · 1; 2.15 · R3 · ki · 2; 3.2 · R2 · be · 1; 6.2 · R1 · be · 1 |
| `vers.tanulmany` | 1 | 4.4 · R2 · be · 1 |
| `vers.valtozat` | 1 | 3.6 · R2 · be, csak eltérésnél · 1 |
| `vers.versszamozas` | 1 | 3.7 · R2 · be, csak eltérésnél · 1 |
| `t.bdb_karoli` | 2 | 2.10 · R3 · be (a szócikk igehelyeinél) · 2 |

**Lelet:** a 23 ★ kártyából alapállásban az alapnézeten (A0) **3 jelzéssel látszik** (`t.motivum_kapcsolatok`, `vers.kapcsolat`, `vers.motivum`: a saját kereszthivatkozás jele, DT-F268l); 19 egy koppintásra van, **1 csak kettőre** (`t.bdb_karoli`). Egy koppintásra, de csak kikapcsolt rétegen: `vers.lxx_dontes`, `vers.nyelvtani`. Kérdés-szinten 2 koppintásra van: 2.9, 2.10, 2.15.

**Javaslat: hol jelenjen meg az erősség előbb**

*A) A DT-F268j-n belül (az alapnézet nem változik), ajánlás:*

| Mit | Most | Javaslat | Ár | Haszon |
|---|---|---|---|---|
| `lex.kivonat` (4.2) | 2 koppintás | **átvezetve (jóváhagyva 2026-12-07):** 1: a vers nézet motívumsora a motívum nevét és a kivonat első mondatát azonnal mutatja | a mondat a lexikonlap generált kivonatából jön; versenként egy sor a vers nézet adatában; a mockupon egy sor | a motívumlexikon, a vállalkozás célja, a verstől egy koppintásra |
| `vers.kapcsolat`, `t.motivum_kapcsolatok` (1.5, 4.3) | 2 koppintás, ki | **átvezetve:** 1 koppintás, be, a Kereszthivatkozás panel saját részében, funkcióval és indoklással | a panel adata versenként (86 kapcsolat-sor, 4 motívumközi sor) | a saját kereszthivatkozás egy koppintásra |
| `szo.ebben`, `vers.jelentespont` (2.2) | 1 koppintás | marad 1, a szókártya első sora (az átdolgozás már ide tette) | — | a legerősebb plusz az első koppintásra |
| `t.bdb_karoli` (2.10) | 2 koppintás | marad 2: teljes mélység, előfizetés; a Károli-alakok (2.6, ★) egy koppintásra már adják a Károli felőli képet | — | — |
| `vers.lxx_dontes`, `vers.nyelvtani`, `vers.morf_hu` (3.4–3.5) | 1, ki | marad ki: a vers nézet tanulmányi kapcsolói (DT-F268i) | — | — |

*B) Az alapnézet jele (a szerkesztő iránya, 2026-12-07; DT-F268l, a DT-F268j-t pontosítja):* az alapnézet egyszerű marad, de a saját kereszthivatkozás jele alapból látszik a versmargón, ahol a versnek motívuma vagy kapcsolata van: ma 249 igehelyen (246 motívumhely és 3 csak kapcsolati végpont: `1Pét 2:9`, `Ézs 24:10`, `Ézs 45:18`). A jel a szöveghez nem nyúl; a Károli-KH, a TSK és a Károli-pár aláhúzása alapból ki marad. Az „alapból be” részletét a mockup mutatja: Jónás 1-ben nincs ilyen vers, Jónás 2-ben a 2:3 és a 2:6.

## 3. Formapárosítás: a 47 mockup-elem a kártyákra vetítve

**Lelet:** a 47 elemből **36 marad**, **10 nem kell**, **1 a mockupon dől el** (a fejezetkalauz). Eredet: 18 saját adat, 15 más szoftver mintája (saját adattal), 14 navigáció vagy kezelő. A korábbi 14 kérdés-elem az ajánlás szerint dőlt el, mert a szerkesztő 2026-12-07-én külön nem szólt róluk (a KWIC hét eleme a szó-lap teljes mélységén marad; a 35. a bibliaválasztó oszlopaival, köztük a KJV-vel).

*Szabály (a Fable szerint): marad, ami legalább egy bent maradt kártyát hordoz, vagy navigáció; az 1–2 útnál többet nem szolgáló, más szoftverből vett elem kérdés. A más szoftver mintáját az F-sorok adják (`OLVASO_FELULET_STATIKUSAN` 2.: V1→F7, V2→F9, V3→F1, V5→F15, V8→F2; a KWIC→F6 saját olvasat). A 10a és a 30 más szoftver mintája, de marad: a kibontott rész kapcsolója és formája, erről a DT-F268i már döntött.*

| FM | Elem | Eredet | Hordozott kártya | Út | Sors | Megjegyzés |
|---|---|---|---|---|---|---|
| 1 | Morzsa, könyv- és fejezetválasztó | navigáció / kezelő | — | 1, 5 | marad | formája a 8. lépésben |
| 2 | Kánon-sáv (66 gomb) | navigáció / kezelő | — | 1 | marad | formája a 8. lépésben |
| 3 | Gyorsugró: igehely | navigáció / kezelő | — | 5 | marad |  |
| 4 | Gyorsugró: Strong-szám → szó | saját adat | `szo.szotar`, `kereses.strong` | 2, 5 | marad |  |
| 5 | Gyorsugró: szó (jelentés) | saját adat | `kereses.szo` | 5 | marad |  |
| 6 | Gyorsugró: motívum-javaslat | saját adat | `vers.motivum` ★ | 4, 5 | marad |  |
| 7 | Gyorsugró: „ebben a fejezetben” | navigáció / kezelő | `kereses.frazis` | 5 | marad |  |
| 8 | Gyorsugró: a teljes Károli szövege | saját adat | `kereses.szo`, `kereses.frazis` | 5 | marad |  |
| 9 | ‹ › fejezetlépés, `[` `]` | navigáció / kezelő | — | 1 | marad |  |
| 10a | Nézet: Interlineáris | más szoftver mintája (F1), saját adattal | `vers.heber_csempe`, `vers.par` ★, `vers.eredeti` | 3 | marad | a kibontott rész kapcsolója (DT-F268i) |
| 10b | Nézet: Munkaasztal | navigáció / kezelő | — | — | nem kell | nincs specifikációja, kártyát nem hordoz |
| 11 | Téma (rendszer/világos/sötét) | navigáció / kezelő | — | 6 | marad |  |
| 12 | Hozzáférési szint-váltó | navigáció / kezelő | — | — | nem kell | mockup-segéd: a valódi olvasóban a szintet a jogosultság adja (DT990) |
| 14 | Forrás-, számláló- és útmutató-doboz | saját adat | — | — | nem kell | kártyát nem hordoz; ajánlás: nem kell, a forrás és az „angol eredeti” jelölés a blokk saját fejlécében áll (DT991); az ajánlás szerint (a szerkesztő 2026-12-07-én külön nem szólt) |
| 15 | Jelölő-chipek: kapcsolt szavak, kereszthivatkozás, motívum, témák | saját adat | `szoveg.par` ★, `vers.kh` ★, `vers.tsk`, `vers.motivum` ★, `vers.nave` | 1, 2, 4 | marad | ezek a rétegkapcsolók; a „témák” chip a vers.nave kérdésével dől el |
| 16 | Vers-margójelek `↗n #n Mn` | saját adat | `vers.motivum` ★, `vers.kapcsolat` ★, `vers.kh` ★, `vers.tsk` | 1, 4 | marad | a saját kereszthivatkozás jele az A0-n alapból be, ahol a versnek motívuma vagy kapcsolata van (249 igehely; a szerkesztő iránya, DT-F268l); a Károli-KH és a TSK jele ki; a számot a generátor írja (a mockup 3,6 MB-ot elemzett a böngészőben) |
| 17 | Vers-műveletek: Részletek, Kereszthiv. (n), Témák (n) | saját adat | `vers.karoli`, `vers.tsk`, `vers.nave` | 1, 3 | marad | a vers nézet nyitója |
| 18 | Másolás forrással | navigáció / kezelő | — | 1 | marad |  |
| 19 | Szóra koppintás → lebegő szókártya | saját adat | `szo.ebben` ★, `vers.par` ★, `szo.szotar`, `szo.bdb_apparatus` ★, `szo.karoli_alakok` ★, `szo.elofordulas` | 2, 6 | marad | elöl a versre érvényes jelentés (2.2) |
| 20 | Panelfülek: Vers, Szó, Kereszthiv., Témák, Motívum | saját adat | `vers.heber_csempe`, `szo.szotar`, `vers.kh` ★, `vers.nave`, `vers.motivum` ★ | 1, 2, 3, 4 | marad | a fülek rendje a mockupon; a „Kereszthiv.” fülön a saját hivatkozás áll elöl (1.5), a külső alatta (1.8); a „Témák” fül a vers.nave kérdésével dől el |
| 21 | Blokk-ugró, „mind össze/szét”, blokkcímre csukás | navigáció / kezelő | — | 2, 3 | marad | a mélységváltó helye |
| 22 | Panelbeli hivatkozások | navigáció / kezelő | — | 2, 4 | marad |  |
| 23 | Legutóbb (előzmények) | navigáció / kezelő | — | 1 | marad |  |
| 24 | Billentyűk `j k [ ] / g` | navigáció / kezelő | — | 1 | marad | asztali gépen |
| 25 | Aa: betű, sorköz, család, sorszélesség, versszám, tördelés | navigáció / kezelő | — | 6 | marad |  |
| 26 | Előfordulás-kiemelés, előző/következő/törlés | más szoftver mintája (F7), saját adattal | `t.frazis_pozicio`, `szo.elofordulas` | 2 | marad | ajánlás: marad (egy koppintás, a Károli–Strong adatból); az ajánlás szerint (a szerkesztő 2026-12-07-én külön nem szólt) |
| 27 | Jobb szélső előfordulás-sáv | más szoftver mintája (F7), saját adattal | `szo.elofordulas` | 2 | nem kell | ajánlás: nem kell (a 26 elég; telefonon nincs helye); az ajánlás szerint (a szerkesztő 2026-12-07-én külön nem szólt) |
| 28 | Kereszthivatkozás-előnézet hoverre és koppintásra | más szoftver mintája (F9), saját adattal | `vers.kh` ★, `vers.tsk` | 1 | marad | ajánlás: marad (megspórol egy lapváltást); az ajánlás szerint (a szerkesztő 2026-12-07-én külön nem szólt) |
| 29 | „Szövegek megjelenítése a hivatkozások alatt” | más szoftver mintája (F9), saját adattal | `vers.kh` ★, `vers.tsk` | 1 | nem kell | ajánlás: nem kell (a 28 elég); az ajánlás szerint (a szerkesztő 2026-12-07-én külön nem szólt) |
| 30 | Interlineáris sor és kapcsoló | más szoftver mintája (F1), saját adattal | `vers.heber_csempe`, `vers.par` ★, `vers.eredeti`, `vers.morf_hu` ★, `vers.jelentespont` ★ | 3 | marad | a kibontott rész formája (DT-F268i) |
| 31 | Fejezet-kalauz, 5 kártya, kattintható sávok | más szoftver mintája (F15) | — | 1 | a mockupon | kártyája nincs a 122 között; a mockupon dől el (DT1075, DT-F268h); az ajánlás szerint (a szerkesztő 2026-12-07-én külön nem szólt) |
| 32 | Elemzés fül (szavankénti táblázat) | saját adat | `vers.par` ★, `vers.eredeti`, `vers.morf_hu` ★, `vers.nyelvtani` ★, `vers.gorog_morf` | 3 | marad | a 30-cal egy réteg két formája; a mockup választ |
| 33 | ◆ nevek és névkártya | saját adat | `vers.tipnr` | 1 | marad |  |
| 34 | „nevek” chip | saját adat | `vers.tipnr` | 1 | marad | a 33 kapcsolója |
| 35 | Párhuzamos nézet: 5 oszlop | más szoftver mintája (F2), saját adattal | `vers.karoli`, `biblia.tahot`, `biblia.lxx`, `vers.bsb`, `biblia.kjv` | 1, 3 | marad | a bibliaválasztó oszlopai (Károli, héber, görög, LXX és a KJV: 1.9); a BSB-oszlop nélkül; az ajánlás szerint (a szerkesztő 2026-12-07-én külön nem szólt) |
| 36 | KWIC: 8 szűrő-tengely, fazettás számlálók | más szoftver mintája (F6), saját adattal | `szo.elofordulas`, `vers.par` ★, `vers.lxx_szavak` | 2, 5 | marad | a 36–42 együtt: ajánlás: marad a szó-lap teljes mélységén (R3), mert a Károli-pár és az LXX oszlop a mi pluszunk; az ajánlás szerint (a szerkesztő 2026-12-07-én külön nem szólt) |
| 37 | KWIC: aktív szűrő-címkék, „Minden szűrő törlése” | más szoftver mintája (F6), saját adattal | — | 2, 5 | marad | a 36-tal együtt; az ajánlás szerint (a szerkesztő 2026-12-07-én külön nem szólt) |
| 38 | KWIC: 6 rendezési szempont | más szoftver mintája (F6), saját adattal | — | 2, 5 | marad | a 36-tal együtt; az ajánlás szerint (a szerkesztő 2026-12-07-én külön nem szólt) |
| 39 | KWIC: kontextus 4 / 7 / 12 szó | más szoftver mintája (F6), saját adattal | — | 2, 5 | marad | a 36-tal együtt; az ajánlás szerint (a szerkesztő 2026-12-07-én külön nem szólt) |
| 40 | KWIC: oszlop-kapcsolók és „pár nélküli versek” | más szoftver mintája (F6), saját adattal | `szo.elofordulas`, `vers.par` ★, `vers.lxx_szavak` | 2, 5 | marad | a 36-tal együtt; az ajánlás szerint (a szerkesztő 2026-12-07-én külön nem szólt) |
| 41 | KWIC: sor lenyitása | más szoftver mintája (F6), saját adattal | `szo.elofordulas`, `vers.par` ★, `vers.lxx_szavak` | 2, 5 | marad | a 36-tal együtt; az ajánlás szerint (a szerkesztő 2026-12-07-én külön nem szólt) |
| 42 | KWIC: „Továbbiak” | más szoftver mintája (F6), saját adattal | — | 2, 5 | marad | a 36-tal együtt; az ajánlás szerint (a szerkesztő 2026-12-07-én külön nem szólt) |
| 43 | MOT: eloszlás könyvenként, könyvre szűrés | saját adat | `lex.2` | 4 | nem kell | a motívumlap (lexikonlap) mockupja, nem az olvasóé (DT1074) |
| 44 | MOT: ívdiagram | saját adat | — | 4 | nem kell | a motívumlap (lexikonlap) mockupja, nem az olvasóé (DT1074) |
| 45 | MOT: előfordulás-lista, elemző panel | saját adat | `lex.2` | 4 | nem kell | a motívumlap (lexikonlap) mockupja, nem az olvasóé (DT1074) |
| 46 | MOT: kizárt jelöltek indok szerint | saját adat | `lex.3` | 4 | nem kell | a motívumlap (lexikonlap) mockupja, nem az olvasóé (DT1074) |
| 47 | MOT: példagombok, igehely-chipek | saját adat | — | 4 | nem kell | a motívumlap (lexikonlap) mockupja, nem az olvasóé (DT1074) |

**Ami a mockupról hiányzott, és most egy úton áll** (a Fable 1. pontja és a pluszunk felmérése): a Károli–héber versmegfeleltetés (`vers.versszamozas`, `vers.lxx_versszam`: 3.7), a versre érvényes jelentés a szókártyán elöl (`szo.ebben`, `vers.jelentespont`: 2.2, 3.3), a magyar BDB és Thayer (`szo.bdb_apparatus`, `szo.magyar_gorog`: 2.3, 2.9), a BDB idézett alakja a Károli szavával (`t.bdb_karoli`: 2.10), a Károli-alakok és a fordított mutató (`szo.karoli_alakok`: 2.6, 2.16, 5.3), az LXX-fordítói döntések (`vers.lxx_dontes`: 3.5), a kiejtés (`szo.kiejtes`: 2.4); az új kártyákból a szövegváltozat (`vers.valtozat`: 3.6) és a nyelvtani szavak (`vers.nyelvtani`: 3.4).

## 3b. Az adatvagyon-terv 29 olvasói lekérdezése az utakra vetítve

*A szerkesztő kérése, 2026-12-06, az integrátoron át, szó szerint: „ebben benne van az adatvagyon terv lekérdezései? mert abban az előzetes felmérésben amiből kiindultunk benne volt”, majd „Igen, előtte”. Forrás: `naplok/OLVASO_LEKERDEZESEK_STATIKUSAN_2026-12-01.md` A–D, a pontok számai az `ADATVAGYON_TERV.md` 4. szakaszából. A forrás az A osztályt 21-nek mondja; tételesen 22, mert a vers-lap (17.) és a négy mélység (22.) két pont, így jön ki a 29. A 23. pont (ritka együttállás) belső munkalap, nem olvasói.*

**Lelet:** a 29 lekérdezésből **21 az olvasóban felel** (ebből 2 két új útkérdéssel: 2.16 hamis párhuzam, 5.6 két szó egy versben; 4 csak részben vagy a lexikonlappal megosztva), **6 a lexikonlapé**, **1 a mockupon dől el** (könyv → nyíló motívumok, a fejezetkalauzzal), **1 kizárva** (AI-keresés). A korábbi „nincs helye” lista az ajánlás szerint dőlt el (a szerkesztő 2026-12-07-én külön nem szólt): a PaRDeS-szint szövegként a saját hivatkozás sorában áll. A négy D-követelmény (S43) közül három az olvasóban felel (5.2, 5.4, 2.2), a negyedik (AI-keresés) kizárva.

| Pont | Lekérdezés | Osztály | Hely | Út.kérdés | Kártya | Megjegyzés |
|---|---|---|---|---|---|---|
| 1 | Strong → összes vers | A | olvasó | 2.7, 5.4 | `szo.elofordulas`, `kereses.strong` |  |
| 3 | Strong → Károli-szóalakok | A | olvasó | 2.6 | `szo.karoli_alakok` ★, `szo.karoli_alakok@g` ★ |  |
| 6 | gyök és származékok | A | olvasó | 2.12 | `szo.oshl_csalad` |  |
| 13 | szócikk magyarul, a motívum-tartomány kiemelve | A | olvasó + lexikonlap | 2.9 | `szo.bdb_apparatus` ★, `szo.magyar_gorog` ★ | az olvasóban a versre érvényes pont kiemelve; a motívum jelentéstartománya a lexikonlapé (`lex.4_2`) |
| 14 | LXX-híd | A | olvasó | 2.8 | `szo.lxx_bridge`, `szo.heber_hatter` |  |
| 15 | kiejtés | A | olvasó | 2.4 | `szo.kiejtes` ★ |  |
| 18 | Károli-rejtett kapcsolat (⚠) | A | lexikonlap | (2.6) | — | motívumhoz kötött ítélet (`lex.4_14`), a lexikonlapé; az olvasóban a Károli-alakok (2.6) a nyers adatot adják |
| 19 | hamis magyar párhuzam (⚠) | A | olvasó | 2.16, 5.3 | `szo.karoli_alakok` ★ | új útkérdés (2.16) |
| 7 | vers → motívumok | A | olvasó | 1.5, 4.1 | `vers.motivum` ★ | a Kereszthivatkozás panel saját része |
| 17 | vers-lap: minden egy képernyőn | A | olvasó | 3. út | `vers.karoli`, `vers.par` ★, `vers.jelentespont` ★ | a vers nézet (DT-F268i) |
| 22 | PaRDeS négy mélység (négy sáv a vers-lapon) | A | olvasó, részben | 1.5 | `vers.motivum` ★, `vers.kapcsolat` ★ | az ajánlás szerint: négy sáv nincs, a szint szövegként a saját hivatkozás sorában; mért: az előfordulás-sorok 218 / 251-én (86,9%) és a kapcsolat-sorok 86 / 86-án van szint |
| 9 | vers → kapcsolatok indoklással | A | olvasó | 1.5, 4.3 | `vers.kapcsolat` ★ | a panel saját része; mért: 86 kapcsolat-sor, mindnek van funkciója, 71-nek indoklása |
| 11 | TSK + státusz (beépítve / elutasítva / nyitott) | A | olvasó + lexikonlap | 1.8 | `vers.tsk` | a TSK az olvasóban; a státusz a motívumvizsgálat döntése, a lexikonlapé (`lex.6_minosites`) |
| 20 | Károli-változat eltérés (1908 ↔ modern, ↕) | A | olvasó, részben | 1.4 | `biblia.modern` | a modern szöveg bibliaválasztóként megvan; a szószintű ↕ jelzésre kártya nincs (a mai modern Károli Strong-címkéje nem mért) |
| 21 | motívum-metszet (↔) | A | olvasó | 1.5, 4.1 | `vers.motivum` ★, `t.motivum_kapcsolatok` ★ | ahol egy versen két motívum áll, a panel mindkettőt mutatja; a motívumközi kapcsolat (mért: 4 sor) adatként |
| 24 | jelentésréteg-eltolódás (◆) | A | lexikonlap | (2.2) | — | a motívum jelentéspontjához mért ítélet, a lexikonlapé; az olvasóban a versre érvényes pont (2.2) a nyers adat |
| 25 | elutasított hagyomány | A | lexikonlap | — | — | a motívumvizsgálat döntése (`lex.3`, `lex.6_minosites`) |
| 26 | LXX-híd mint lelet (★) | A | lexikonlap | (2.8) | — | motívumhoz kötött lelet (`lex.4_6`, `lex.4_7`) |
| 8 | motívum → előfordulások könyvenként | A | lexikonlap | 4.5 | — | átlépés a lexikonlapra (`lex.2`; DT1074) |
| 10 | könyv → itt nyíló motívumok | A | a mockupon | (1.3) | — | az ajánlás szerint: a fejezetkalauz kérdésével (1.3) együtt a mockupon dől el; kártya nincs, az adat a `vers.motivum` alap-előfordulás jeléből könyvenként számolható |
| 12 | csak lexikai kapcsolat (★ lelet-lap) | A | lexikonlap | — | — | a projekt lelete a motívumlapon (`lex.6`, `lex.7`) |
| 11. sz. | OpenBible-rangsor | A | olvasó | 1.8 | `vers.tsk` | a kereszthivatkozások szavazat szerinti sorrendje (a `tsk` tábla `votes` oszlopa; N282) |
| 2 | magyar szó → Strong-lista | B | olvasó | 5.3 | `szo.karoli_alakok` ★, `kereses.szo` | a fordított mutató |
| — | igehely-ugrás | B | olvasó | 5.1 | — | navigáció; böngészőben is megoldható |
| 4 | két Strong egy versben | C | olvasó | 5.6 | `kereses.strong` | új útkérdés (5.6) |
| 5 | frázis magyarul és héberül (D1) | D | olvasó | 5.2, 5.4 | `kereses.frazis`, `kereses.heber` ★ | **követelmény (S43)**; a mai végpont marad, offline a magyar frázis, a héber csak online (technikai) |
| 16 | szabadszavas keresés a tanulmányokban (D2) | D | olvasó | 5.2 | `kereses.szo` | **követelmény (S43)**; a nem fizetőnek cím- és kivonat-keresés (DT1003) |
| — | szókártya vers-kontextussal, „Ebben a versben” (D3) | D | olvasó | 2.2 | `szo.ebben` ★, `vers.jelentespont` ★ | **követelmény (S43)**; az átdolgozás óta a szókártya első sora |
| — | AI- vagy jelentésalapú keresés (D4) | D | kizárva | — | — | **követelmény (S43)**, de kizárva („most ne”, ARCH:16); az ajánlás szerint marad kizárva, teendő nincs |

*A kutatói lekérdezések közül a rejtett kapcsolat (18.), a jelentésréteg-eltolódás (24.), az elutasított hagyomány (25.), az LXX-lelet (26.) és a ★ lelet-lap (12.) a lexikonlapé, mert motívumhoz kötött ítéletek; az olvasóban mindegyiknek a nyers adata megvan (a zárójeles út.kérdés). A motívum-metszet (21.) és a két Strong egy versben (4.) az olvasóé.*

## 4. A szerkesztő döntése (⛔): jóváhagyva

**Jóváhagyva:** a szerkesztő, 2026-12-07, az integrátoron át, szó szerint: „Igen, mind a négyet”, erre a kérdésre: „Jóváhagyod az olvasóterv négy pontját az ajánlás szerint?” (DT-F268n). A négy pont: (1) a hat út és sorrendjük (2.2–2.7: ige, szó, vers szavanként, motívum, keresés, telefon); (2) a Kereszthivatkozás panel (1.5, 1.8) és az alapnézet jele (2.11 B, DT-F268l), a 2.11 A szerint a `lex.kivonat` 2 → 1 koppintás; (3) a „nem kell” lista (2.9, 66 kártya); (4) a `vers.bsb` és a `vers.nave`: nem kell (2.10). A szerkesztőnek elmondott pontosítás: a „nem kell” lista adatot nem töröl (2.9 eleje); az angol szótárak tartalomként megmaradnak, csak az angol felület útjai későbbiek (2.1). A 3. szakasz 14 eleme és a 3b korábbi „nincs helye” listája az ajánlás szerint dőlt el. Az 5. lépésről (mockup) az integrátor szól.

## 5. Az elrendezés mockupon (2026-12-07)

**Lelet:** a mockup kész, a Jónás 1 két állapotával (alapnézet; kibontott rész) két változatban, telefonon és asztalon: **4 kattintható artboard** a Design vásznon („Olvasó mockup: Jónás 1 és 2 (F268, 5. lépés)”, artifact `e4f4122d-de43-4342-9080-2d13c1448381`, verzió `1796673923-92f9`; a felhasználóé, privát). Jónás 1-ben a 244 szótári tételből 64 pontos, 32 egyjelentésű, 91 közelítő, 54 nyelvtani szó, 3 szócikk nélküli: a tartalmas szavak **48,7%-a közelítő** (a pontos és egyjelentésű 51,3%; egyezik a plusz-felmérés számával), a ritka szavak 45-éből 43 pontos vagy egyjelentésű. A kibontott Jónás 1 adata 213 KB, tömörítve 38 KB.

*Proveniencia: scope=Jón 1, Jón 2 | forras=friss `pardes.db` (`python eszkozok/sqlite_epit.py --mod teljes`, a main af71e4e9 adatából), `naplok/f268_mockup/jonas_kivonat.py` és `mockup_adat.py` (a jelentéspont-osztályozás a `naplok/plusz_felmeres_2026-12-06/plusz_meres2.py` szabálya) | ts=2026-12-07. A mockupot Sonnet-alágens építette (Opus terve szerint), a PaRDeS olvasó design system tokenjeivel; böngészőben nem nyitotta meg, a nézetmodellt node-dal futtatta a valódi adaton.*

- **A változat:** a vers nézet asztalon jobb oldali panelben, telefonon alsó lapon nyílik; a szókártya asztalon lebegő, telefonon alsó lap.
- **B változat:** a vers nézet és a szókártya helyben, a szöveg alatt nyílik, mindkét eszközön.
- **Közös:** a fejlécben morzsa, rész-lépés (Jón 1 ↔ Jón 2), rétegchipek (kapcsolt szavak, külső kereszthivatkozás, nevek: alapból ki) és a „Kibontott rész” kapcsoló; a kibontott részben a csempesor három kapcsolóval (Károli-pár be; jelentéspont: „ritka és pontos” alapból, „mind”, „ki”; LXX ki) és egy nyelvtan-kapcsolóval (ki). A saját kereszthivatkozás jele az alapnézet margóján a Jón 2:3 (Hádész/Seol) és a Jón 2:6 (a mélység, TEREMT-001) versnél; a vers nézetben a saját hivatkozás elöl, a Károli-KH és a TSK alatta, „Külső forrás” címkével.
- **Fejezetkalauz (1.3):** a rész címe alatt „Mi van ebben a részben?” gomb, alapból csukva; benne a versszám, a nevek, a ritka szavak, a saját hivatkozás versei, a versszám-eltérés és a külső kereszthivatkozások száma. Ezen dől el, kell-e (DT1075).
- **A réteg alapállásának javaslata (a szerkesztő elé):** a kibontott részben a jelentéspont alapból csak a ritka és a pontos (a BDB által ebben a versben idézett) szavaknál nyitva, a többi „+” gombbal. Ok: a közelítő szavak „első pontja” sokszor a szócikk morfológiai fejrésze, nem jelentés; ezért a mockup közelítő szónál a rövid magyar jelentést adja „közelítő” címkével.
- **Ami nincs kész vagy nem mért:** a görgetési hossz mobilon (a mockup kiírja, de renderelés nélkül nem olvastam le: mérési pont marad); a friss kontextusú bírálat és akadálymentességi ellenőrzés (`design:design-critique`, `design:accessibility-review`) még nem futott; a típusos kapcsolat a Jón 2:3 és 2:6 motívumánál üres (adat, nem mockup-hiba); az ALVIL-001 lexikonkivonata helyőrző, ezért a motívumsor a motívum címét mutatja. Csonk: a teljes szócikk (R3), a keresés (K), az „Aa” és a lexikonlap-link.
