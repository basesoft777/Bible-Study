# F268 — az olvasó terve (kód nélkül)

*Az F268 brief (`F268_OLVASOTERV_BRIEF.md`) tervdokumentuma. A 2. lépés (utak és kínálat) és a 3. lépés (formapárosítás) itt; a 4. lépés ⛔ a szerkesztőé: a hat út, a sorrendjük, a „nem kell” lista és a 3. lépés kérdései. Az 5–9. lépés (mockup, útpróba, teljes jegyzék, navigáció, építési sorrend) később kerül ide.*

*Modell: `claude-opus-5-5` (kért: Opus, medium). Proveniencia: scope=a blokk-tervezőtábla `kartyak.json` 122 kártyája (artifact `TLL6q6XUeSRyLis2Qu1r9o`, verzió `1795461118-131d`: `id`, `tipus`, `mai_hely`, `hu_pct`, `hu_allapot`, `licenc`, `jog`, `minta`), `naplok/OLVASO_LEKERDEZESEK_STATIKUSAN_2026-12-01.md` „A felület-session mockupjai…” 2. (47 elem), `naplok/OLVASO_FELULET_STATIKUSAN_2026-12-01.md` 2. (F1–F30), `naplok/FABLE_VALASZ_OLVASOTERV_SORREND_2026-12-06.md`, `naplok/F268_dontesi_lista.md`; a 12 új kártya: `naplok/plusz_adatblokk_2026-12-06/uj_kartyak.json` és `naplok/PLUSZ_ADATBLOKK_FELMERES_2026-12-06.md` 10. (#1062; a magyar-lefedés frissebb számai is innen) | forras=read_file és git, csak olvasás; a besorolás (melyik kártya melyik kérdésre felel, réteg, alapállás) értelmezés, a lefedés számait szkript számolta és ellenőrizte (minden kártya pontosan egy csoportban) (manual) | ts=2026-12-06.*

## 2. Utak és kínálat

**Lelet:** a hat út 40 kérdése a 134 kártyából (122 + a szerkesztő 2026-12-06-i döntésével 12 új) **62-et használ** (ebből 59 önálló blokk, 3 adatként egy blokk mögött), **70 nem kell**, **2 kérdés** a szerkesztőnek. A kell-kártyákból 21 olyat ad, amit magyarul csak mi adunk (★). Egy kérdésre nincs kártya: a fejezetkalauz („mi van ebben a fejezetben?”) a 122 között nem szerepel, új blokk-jelölt.

### 2.1 Hogyan olvasd

- **A mérce** (a brief 3. szakasza): egy kártya akkor kell, ha egy út kérdésére válaszol; magyarul ad választ, vagy „angol eredeti” jelölést kap (DT991); megmondható, hány koppintásra van a Károli-szövegtől. Rangsor: ★ = magyarul csak mi adjuk; a többit az olvasó máshol is megkapja.
- **Mélység:** rövid / tanulmányi / teljes (a tervezőtábla javasolt fokozatai; a szerkesztő még nem erősítette meg, `F268_dontesi_lista.md` 1.4).
- **Réteg:**
  - `A0` — alapnézet: a fejezetlap Károli-szövege
  - `R1` — szókártya: szóra koppintás
  - `R2` — vers nézet: versszámra koppintás; egész részre bekapcsolva a kibontott rész
  - `R3` — szó-lap, teljes mélység: a szókártyáról tovább
  - `K` — keresőlap
  - `L` — lexikonlap (átlépés; nem az olvasó része)
- **Alapállás:** be/ki az adott rétegen. Az alapnézet egyszerű, az apparátus rétegenként kapcsolható, az előfizetésen belül (DT-F268j): az `A0` rétegen alapból csak a Károli-szöveg és a navigáció áll.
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
| 1.5 | Hova utal ez a vers máshol a Bibliában? | `vers.kh` ★, `vers.tsk` | rövid | R2 | ki az A0-n (margójel kapcsolóval), be az R2-n | 1 | a Károli saját kereszthivatkozása az első |
| 1.6 | Ki ez a személy, hol ez a hely? | `vers.tipnr` | rövid | R1 | ki (névjel kapcsolóval) | 1 |  |
| 1.7 | Hogyan idézem pontosan? | — | — | A0 | be | 1 | kezelő (FM18), nincs kártya |

### 2.3 2. út — Egy szóra kíváncsi

*Egy Károli-szóra koppint, és tudni akarja, mi áll mögötte.*

| # | Az olvasó kérdése | Válaszoló kártya | Mélység | Réteg | Alapállás | Koppintás | Megjegyzés |
|---|---|---|---|---|---|---|---|
| 2.1 | Milyen héber vagy görög szó áll a Károli szava mögött? | `vers.par` ★, `szoveg.par` ★ | rövid | R1 | be | 1 | ingyenes (DT1073); az A0-n az aláhúzás alapból ki, a koppintás mindig működik |
| 2.2 | Mit jelent röviden, magyarul? | `szo.szotar`, `szo.szotar@g`, `szo.bdb_apparatus` ★, `szo.magyar_gorog` ★ | rövid | R1 | be | 1 | a BDB és a Thayer az ingyenesben rövid (S28); a görög Strong-glossza ma 4,9% magyar: „angol eredeti” jelöléssel, amíg az N177 nem dől el |
| 2.3 | Hogyan ejtem ki? | `szo.kiejtes` ★, `t.kiejtes_heber_kivetelek` | rövid | R1 | be | 1 | magyaros kiejtés (új kártya, a szerkesztő 2026-12-06); a kivétellista adatként |
| 2.4 | Milyen alakban áll itt? | `vers.morf_hu` ★, `vers.macula_morf`, `vers.gorog_morf` | rövid | R1 | be (magyar feloldás), ki (kód) | 1 | a görög alak magyar kulcsa még hiányzik (`vers.gorog_morf`: kód 100%, magyar 0%) |
| 2.5 | Hogyan fordítja a Károli máshol ezt a szót? | `szo.karoli_alakok` ★, `szo.karoli_alakok@g` ★ | tanulmányi | R1 | be | 1 |  |
| 2.6 | Hányszor és hol fordul elő? | `szo.elofordulas`, `szo.elofordulas@g`, `szo.usz` | tanulmányi | R1 | be (szám), ki (versek) | 1–2 |  |
| 2.7 | Mi a görög megfelelője a Septuagintában, ill. a héber háttere? | `szo.lxx_bridge`, `szo.heber_hatter` | tanulmányi | R1 | ki | 1 |  |
| 2.8 | Mit mond róla a teljes szótár? | `szo.bdb_apparatus` ★, `szo.magyar_gorog` ★ | teljes | R3 | be | 2 | előfizetés (S28: az ingyenesben rövid) |
| 2.9 | Mit mond az eredeti angol szócikk? | `szo.bdb_angol`, `szo.thayer`, `szo.tbesh`, `szo.tbesg` | teljes | R3 | ki (lenyíló) | 2–3 | „angol eredeti” jelöléssel (DT991); máshol is megkapja |
| 2.10 | Melyik jelentésmezőbe tartozik, mik a rokon szavai? | `szo.sdbh`, `szo.sdgnt`, `szo.ubs_dbh`, `szo.ubs_dntg`, `szo.oshl_csalad` | teljes | R3 | ki | 2–3 | az SDBH, az SDGNT és az UBS „angol eredeti” |
| 2.11 | Mit jelentett a Biblián kívüli görögben? | `szo.lsj` | teljes | R3 | ki | 3 | „angol eredeti” |
| 2.12 | Milyen rokon szava van az arabban, a szírben, az etiópban? | `szo.rokon_nyelvek` | teljes | R3 | ki | 2 | az angol BDB-ben megvan, a magyarból kiesett (új kártya) |
| 2.13 | Hogyan áll a szó az összes helyén, egymás alatt, a Károli-párral és az LXX-szel? | `szo.elofordulas`, `vers.par` ★, `vers.lxx_szavak` | teljes | R3 | ki | 2 | konkordancia (FM36–42 kérdése) |

### 2.4 3. út — Egy motívumot követ végig (kis rész)

*A versnél jelzést lát, átlép a motívumra; a motívumcikk megjelenítése nem része az olvasónak (DT1074).*

| # | Az olvasó kérdése | Válaszoló kártya | Mélység | Réteg | Alapállás | Koppintás | Megjegyzés |
|---|---|---|---|---|---|---|---|
| 3.1 | Tartozik-e ez a vers egy motívumhoz? | `vers.motivum` ★, `t.igehely_tartomany` | rövid | R2 | ki az A0-n (margójel kapcsolóval), be az R2-n | 0–1 | a tartomány-tábla adatként oldja fel a „1Móz 14:18-20” alakot |
| 3.2 | Mi ez a motívum röviden? | `lex.kivonat` ★ | rövid | R2 | be | 2 | a lexikonlap kivonata, előnézetként |
| 3.3 | Hova vezet innen a motívum? | `vers.kapcsolat` ★ | tanulmányi | R2 | ki | 2 |  |
| 3.4 | Van-e tanulmány erről a versről? | `vers.tanulmany` ★ | rövid | R2 | be | 1 |  |
| 3.5 | Hol olvashatom végig? | — | — | L | — | 2 | átlépés a lexikonlapra; a 40 lexikon-szakaszból az olvasóban csak a kivonat és a kiejtés adata |

### 2.5 4. út — Keres

*Igehelyet, magyar szót, kifejezést vagy eredeti szót keres.*

| # | Az olvasó kérdése | Válaszoló kártya | Mélység | Réteg | Alapállás | Koppintás | Megjegyzés |
|---|---|---|---|---|---|---|---|
| 4.1 | Hol van ez az igehely? | — | — | A0 | be | 1 | navigáció (FM3) |
| 4.2 | Hol szerepel ez a magyar szó vagy kifejezés? | `kereses.szo`, `kereses.frazis` | rövid | K | be | 1 | a nem fizetőnek cím- és kivonat-keresés (DT1003) |
| 4.3 | Hol áll ez a héber vagy görög szó? | `kereses.strong`, `kereses.heber` ★ | rövid | K | be | 1 |  |
| 4.4 | Melyik motívum szól erről? | `vers.motivum` ★ | rövid | K | be | 1 | motívum-címjegyzék (FM6) |

### 2.6 5. út — Telefonon, offline olvas

*Kis kijelzőn, gyakran net nélkül olvas.*

| # | Az olvasó kérdése | Válaszoló kártya | Mélység | Réteg | Alapállás | Koppintás | Megjegyzés |
|---|---|---|---|---|---|---|---|
| 5.1 | Olvashatom-e net nélkül? | `szoveg.karoli` | rövid | A0 | be | 0 | ingyenes offline Károli (DT983) |
| 5.2 | Mit érek el net nélkül egy szóról? | `szo.szotar`, `szo.szotar@g`, `vers.par` ★ | rövid | R1 | be | 1 | alapszótár (DT983) és Károli–Strong (DT1073); a csomag mérete mérési pont |
| 5.3 | Olvasható-e kis kijelzőn? | — | — | A0 | be | 0 | kezelő (FM25, FM11), nincs kártya |

### 2.7 6. út — Egy verset szavanként tanulmányoz (vers nézet; kibontott rész)

*Egy verset nyit ki az apparátusával; ugyanez a réteg egész részre bekapcsolva a kibontott rész (DT-F268i). Három kapcsoló: jelentéspont, Károli-pár, LXX.*

| # | Az olvasó kérdése | Válaszoló kártya | Mélység | Réteg | Alapállás | Koppintás | Megjegyzés |
|---|---|---|---|---|---|---|---|
| 6.1 | Milyen szavak állnak a versben az eredetiben, sorrendben? | `vers.karoli`, `vers.heber_csempe`, `biblia.tahot`, `biblia.tagnt` | tanulmányi | R2 | be | 1 |  |
| 6.2 | Melyik Károli-szó melyik eredeti szónak felel meg? (Károli-pár kapcsoló) | `vers.par` ★, `t.frazis_pozicio` | tanulmányi | R2 | be | 1 | a frázis-pozíció tábla adatként adja a kiemelést; a Károli-pár 78,2%-os, a maradék nagyrészt nem hiba (Fable, 2. kérdés) |
| 6.3 | Mit jelent itt, ebben a versben ez a szó? (jelentéspont kapcsoló) | `szo.ebben` ★, `vers.jelentespont` ★, `vers.eredeti`, `vers.ubs` | tanulmányi | R2 | be a ritka és pontos jelentéspontú szavaknál, a többi ki (javaslat; az 5. lépésen a szerkesztő elé) | 1 | a versre érvényes jelentés forrásjelöléssel (új kártya; pontos vagy egyjelentésű: H 49,8%, G 47,5% minden szóra, a ritka szavaknál kb. 94%); a TAHOT-glossza és az UBS „angol eredeti”; a közelítő szavak aránya Jónás 1-ben mérési pont |
| 6.4 | Milyen nyelvtani alakban áll, és mit tesz itt a névelő, a kötőszó, a tárgyjelölő? | `vers.morf_hu` ★, `vers.macula_morf`, `vers.gorog_morf`, `vers.nyelvtani` ★ | tanulmányi | R2 | ki | 1 | a nyelvtani szavak a tokenek kb. 45%-a: szótári pont helyett szerep (új kártya) |
| 6.5 | Mit tett a görög fordító? (LXX kapcsoló) | `vers.lxx_csempe`, `vers.lxx_szavak`, `vers.macula_gorog`, `vers.lxx_dontes` ★, `vers.lxx_tobblet`, `biblia.lxx` | tanulmányi | R2 | ki | 1 | az LXX-párosítás 78,6%-os: valódi rés (Fable, 2. kérdés); az LXX-többlet 106 jelölt sora betöltésre vár |
| 6.6 | Ugyanazt a görög szöveget fordította-e a Károli, mint a mai kritikai szöveg? | `vers.valtozat` ★ | tanulmányi | R2 | be, csak eltérésnél | 1 | 2 857 Károli-szó 1 580 ÚSZ-versben TR-olvasaton (új kártya); magyarul sehol nincs |
| 6.7 | Más-e itt a versszám, mint a héberben, az angolban vagy a görögben? | `vers.versszamozas` ★, `vers.lxx_versszam` ★ | rövid | R2 | be, csak eltérésnél | 1 | a Károli–héber versmegfeleltetés egyik mockup-elemen sem állt (Fable, 1. kérdés) |
| 6.8 | Hogyan látszik mindez egy egész részen? | — | tanulmányi | R2 | ki (rész-kapcsoló) | 1 | kibontott rész: a fenti kártyák egész részre; először Jónás 1 (DT-F268i); a görgetési hossz és a részfájl mérete mérési pont |

### 2.8 A kártya-lefedés

| Csoport | Kártya | blokk | lexikon-szakasz | be nem kötött tábla | bibliaválasztó |
|---|---|---|---|---|---|
| kell (út kérdésére felel) | 62 | 54 | 1 | 3 | 4 |
| nem kell | 70 | 15 | 39 | 15 | 1 |
| kérdés a szerkesztőnek | 2 | 2 | 0 | 0 | 0 |
| **összesen** | **134** | 71 | 40 | 18 | 5 |

**Szabály a 18 be nem kötött táblára és a 40 lexikon-szakaszra** (a Fable 3. pontja):
- *Be nem kötött tábla:* blokk egyik sem lesz; három adatként kell egy blokk mögött (`t.frazis_pozicio` a Károli-pár kiemeléséhez, `t.igehely_tartomany` a motívumjelhez, `t.kiejtes_heber_kivetelek` a kiejtéshez), a többi munkaadat, ellenőrző minta vagy a lexikonlapé.
- *Hatástörténet:* a Targum, a Vulgata, a Glossa, az egyházatyák, a rabbinikus helyek és a versláncok a lexikonlap rétege, nem olvasói út (a szerkesztő, 2026-12-06); a versláncok engedély nélkül sehová.
- *Lexikon-szakasz:* az olvasóban csak a `lex.kivonat` (a motívumjel előnézete) látszik; a többi a lexikonlapon él, az olvasó átlép rá (DT1074); a kiejtést a `szo.kiejtes` adja.

**A kell-kártyák útonként** (egy kártya több úté is lehet):

| Kártya | Típus | Magyar | Utak |
|---|---|---|---|
| `biblia.lxx` | biblia | magyarul | 6 |
| `biblia.modern` | biblia | magyarul (100%) | 1 |
| `biblia.tagnt` | biblia | magyarul | 6 |
| `biblia.tahot` | biblia | magyarul | 6 |
| `kereses.frazis` | blokk | magyarul (100%) | 4 |
| `kereses.heber` ★ | blokk | magyarul (100%) | 4 |
| `kereses.strong` | blokk | magyarul (100%) | 4 |
| `kereses.szo` | blokk | magyarul (100%) | 4 |
| `lex.kivonat` ★ | szakasz | magyarul (100%) | 3 |
| `szo.bdb_angol` | blokk | angol (0%) | 2 |
| `szo.bdb_apparatus` ★ | blokk | magyarul (100%: 8 099) [felmérés] | 2 |
| `szo.ebben` ★ | blokk | magyarul (100%) | 6 |
| `szo.elofordulas` | blokk | magyarul | 2 |
| `szo.elofordulas@g` | blokk | magyarul | 2 |
| `szo.heber_hatter` | blokk | magyarul | 2 |
| `szo.karoli_alakok` ★ | blokk | magyarul (100%) | 2 |
| `szo.karoli_alakok@g` ★ | blokk | magyarul (100%) | 2 |
| `szo.kiejtes` ★ | blokk, új | magyarul (100%) | 2 |
| `szo.lsj` | blokk | angol (0%) | 2 |
| `szo.lxx_bridge` | blokk | magyarul | 2 |
| `szo.magyar_gorog` ★ | blokk | magyarul (100%: 5 426 / 5 426) [felmérés] | 2 |
| `szo.oshl_csalad` | blokk | magyarul | 2 |
| `szo.rokon_nyelvek` | blokk, új | magyarul | 2 |
| `szo.sdbh` | blokk | angol (0,2%) [felmérés] | 2 |
| `szo.sdgnt` | blokk | angol (0,1%) | 2 |
| `szo.szotar` | blokk | magyarul (100%) | 2, 5 |
| `szo.szotar@g` | blokk | angol (4,9%) [felmérés] | 2, 5 |
| `szo.tbesg` | blokk | angol (4,9% Strongra; 2,5% a 10 847 bejegyzésre) [felmérés] | 2 |
| `szo.tbesh` | blokk | angol (87,5%) | 2 |
| `szo.thayer` | blokk | angol (0%) | 2 |
| `szo.ubs_dbh` | blokk | angol (0,4%) | 2 |
| `szo.ubs_dntg` | blokk | angol (0,3%) | 2 |
| `szo.usz` | blokk | magyarul | 2 |
| `szoveg.karoli` | blokk | magyarul (100%) | 1, 5 |
| `szoveg.par` ★ | blokk | magyarul (100%) | 2 |
| `t.frazis_pozicio` | nem_bekotott, adatként | magyarul (100%) | 6 |
| `t.igehely_tartomany` | nem_bekotott, adatként | magyarul | 3 |
| `t.kiejtes_heber_kivetelek` | nem_bekotott, adatként | magyarul (100%) | 2 |
| `vers.eredeti` | blokk | héberül magyarul (100%: 8 513), görögül 4,9% [felmérés] | 6 |
| `vers.gorog_morf` | blokk, új | angol (0%) | 2, 6 |
| `vers.heber_csempe` | blokk | magyarul | 6 |
| `vers.jelentespont` ★ | blokk, új | magyarul (100%) | 6 |
| `vers.kapcsolat` ★ | blokk | magyarul (100%) | 3 |
| `vers.karoli` | blokk | magyarul (100%) | 6 |
| `vers.kh` ★ | blokk | magyarul | 1 |
| `vers.lxx_csempe` | blokk | magyarul | 6 |
| `vers.lxx_dontes` ★ | blokk | magyarul (100%) | 6 |
| `vers.lxx_szavak` | blokk | magyarul | 2, 6 |
| `vers.lxx_tobblet` | blokk | magyarul | 6 |
| `vers.lxx_versszam` ★ | blokk | magyarul | 6 |
| `vers.macula_gorog` | blokk | magyarul | 6 |
| `vers.macula_morf` | blokk | magyarul | 2, 6 |
| `vers.morf_hu` ★ | blokk | magyarul (98,4%) | 2, 6 |
| `vers.motivum` ★ | blokk | magyarul (100%) | 3, 4 |
| `vers.nyelvtani` ★ | blokk, új | magyarul (100%) | 6 |
| `vers.par` ★ | blokk | magyarul (100%) | 2, 5, 6 |
| `vers.tanulmany` ★ | blokk | magyarul (100%) | 3 |
| `vers.tipnr` | blokk | magyarul | 1 |
| `vers.tsk` | blokk | magyarul | 1 |
| `vers.ubs` | blokk | angol (0,4%) | 6 |
| `vers.valtozat` ★ | blokk, új | magyarul | 6 |
| `vers.versszamozas` ★ | blokk | magyarul | 6 |

*A „Magyar” oszlop a tervezőtábla 2026-11-23-i `hu_pct`-je; a „[felmérés]” jelű hat sor a 2026-12-06-i felmérés mért száma (`PLUSZ_ADATBLOKK_FELMERES` 10.). A görög Strong-glossza (`szo.szotar@g`) magyarja az N177 döntésén múlik.*

### 2.9 A „nem kell” lista

| Kártya | Típus | Indok |
|---|---|---|
| `vers.kjv` | blokk | a licence tisztázatlan, a kereskedelmi és nyilvános kiadásból kizárva; angol |
| `biblia.kjv` | biblia | ugyanaz: a KJV-licenc tisztázatlan (csak fizetős megjelenítés előtt kell); angol |
| `vers.lxx_par` | blokk | versszintű együttelőfordulás-statisztika; a szavankénti párosítás (vers.macula_gorog) pontosabban felel ugyanarra |
| `szo.sece_h` | blokk | a Strong angol szócikke; a Strong-szótár és a TBESH ugyanazt bővebben adja |
| `szo.sece_g` | blokk | a Strong angol szócikke; a Strong-szótár és a TBESG ugyanazt bővebben adja |
| `szo.oshl` | blokk | TWOT- és BDB-azonosító: nyomtatott, fizetős művekre mutat; olvasói kérdés nincs rá |
| `szo.tw_h` | blokk | angol fordítói segédlet (translationWords); egyik út kérdésére sem felel, a lexikonlapon (4.3) él |
| `szo.tw_g` | blokk | angol fordítói segédlet (translationWords); egyik út kérdésére sem felel, a lexikonlapon (4.3) él |
| `szo.nyelvtani` | blokk | a szó-panel szűrője; a nyelvtani szavak szerepét a versben az új `vers.nyelvtani` adja (6.4) |
| `szo.mcged` | blokk | © Mounce, a kereskedelmi kiadásból kizárva; a Thayer és a TBESG fedi |
| `t.strong_parok` | nem_bekotott | együtt-előfordulási statisztika; olvasói kérdés nincs rá (a felmérés értéke 2: a Logosban van, magyarul nincs; súlyozási különbség) |
| `t.bdb_jp_sefaria` | nem_bekotott | munkaadat a BDB-illesztéshez, nem olvasói tartalom |
| `t.karoli_strong_kivonat` | nem_bekotott | 308 versnyi kivonat; a vers.par a teljes párosítás |
| `t.bdb_aranyminta` | nem_bekotott | ellenőrző minta (32 szó), nem olvasói tartalom |
| `t.thayer_aranyminta` | nem_bekotott | ellenőrző minta, nem olvasói tartalom |
| `t.karoli_variancia` | nem_bekotott | 23 vers, a kulcsai nem egyeznek a Strong-szótárral; a szo.karoli_alakok fedi (a felmérés értéke 2; súlyozási különbség) |
| `t.bdb_forras_javitas` | nem_bekotott | a javítás már a BDB-szövegben van; proveniencia, nem blokk |
| `t.bdb_igehely_javitas` | nem_bekotott | a javítás már a BDB-szövegben van; proveniencia, nem blokk |
| `t.bdb_karoli` | nem_bekotott | a szo.karoli_alakok fedi (674 szó; a felmérés értéke 2, a „fedi” indokot nem cáfolja) |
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
| `t.motivum_kapcsolatok` | nem_bekotott | a lexikonlap 8. szakaszáé (kapcsolódó motívumok) |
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
| `vers.bsb` | nem kell | angol fordítás szavanként (CC0); az eredeti szó angol glosszáját a vers.eredeti adja, a magyar olvasónak a Károli-pár felel; máshol ingyen megvan; csak a párhuzamos nézet (FM35) hordozza |
| `vers.nave` | nem kell | angol témanevek (0,5% magyar); egyik út kérdése sem tárgymutatóé; máshol ingyen megvan; a „Témák” fül és chip (FM15, 17, 20) hordozza. Ha mégis kell: a témanevek magyarul kb. 25 USD ×1,7 (felmérés 10.) |

## 3. Formapárosítás: a 47 mockup-elem a kártyákra vetítve

**Lelet:** a 47 elemből **26 marad**, **14 kérdés** a szerkesztőnek, **7 nem kell**. Eredet: 18 saját adat, 15 más szoftver mintája (saját adattal), 14 navigáció vagy kezelő. A kérdések mind más szoftverből vett, 1–2 utat szolgáló elemek (a KWIC hét eleme egy kérdés), egy kivétel a 14. (kártyát nem hordoz).

*Szabály (a Fable szerint): marad, ami legalább egy bent maradt kártyát hordoz, vagy navigáció; az 1–2 útnál többet nem szolgáló, más szoftverből vett elem kérdés. A más szoftver mintáját az F-sorok adják (`OLVASO_FELULET_STATIKUSAN` 2.: V1→F7, V2→F9, V3→F1, V5→F15, V8→F2; a KWIC→F6 saját olvasat). A 10a és a 30 más szoftver mintája, de marad: a kibontott rész kapcsolója és formája, erről a DT-F268i már döntött.*

| FM | Elem | Eredet | Hordozott kártya | Út | Sors | Megjegyzés |
|---|---|---|---|---|---|---|
| 1 | Morzsa, könyv- és fejezetválasztó | navigáció / kezelő | — | 1, 4 | marad | formája a 8. lépésben |
| 2 | Kánon-sáv (66 gomb) | navigáció / kezelő | — | 1 | marad | formája a 8. lépésben |
| 3 | Gyorsugró: igehely | navigáció / kezelő | — | 4 | marad |  |
| 4 | Gyorsugró: Strong-szám → szó | saját adat | `szo.szotar`, `kereses.strong` | 2, 4 | marad |  |
| 5 | Gyorsugró: szó (jelentés) | saját adat | `kereses.szo` | 4 | marad |  |
| 6 | Gyorsugró: motívum-javaslat | saját adat | `vers.motivum` ★ | 3, 4 | marad |  |
| 7 | Gyorsugró: „ebben a fejezetben” | navigáció / kezelő | `kereses.frazis` | 4 | marad |  |
| 8 | Gyorsugró: a teljes Károli szövege | saját adat | `kereses.szo`, `kereses.frazis` | 4 | marad |  |
| 9 | ‹ › fejezetlépés, `[` `]` | navigáció / kezelő | — | 1 | marad |  |
| 10a | Nézet: Interlineáris | más szoftver mintája (F1), saját adattal | `vers.heber_csempe`, `vers.par` ★, `vers.eredeti` | 6 | marad | a kibontott rész kapcsolója (DT-F268i) |
| 10b | Nézet: Munkaasztal | navigáció / kezelő | — | — | nem kell | nincs specifikációja, kártyát nem hordoz |
| 11 | Téma (rendszer/világos/sötét) | navigáció / kezelő | — | 5 | marad |  |
| 12 | Hozzáférési szint-váltó | navigáció / kezelő | — | — | nem kell | mockup-segéd: a valódi olvasóban a szintet a jogosultság adja (DT990) |
| 14 | Forrás-, számláló- és útmutató-doboz | saját adat | — | — | kérdés | kártyát nem hordoz; ajánlás: nem kell, a forrás és az „angol eredeti” jelölés a blokk saját fejlécében áll (DT991) |
| 15 | Jelölő-chipek: kapcsolt szavak, kereszthivatkozás, motívum, témák | saját adat | `szoveg.par` ★, `vers.kh` ★, `vers.tsk`, `vers.motivum` ★, `vers.nave` | 1, 2, 3 | marad | ezek a rétegkapcsolók; a „témák” chip a vers.nave kérdésével dől el |
| 16 | Vers-margójelek `↗n #n Mn` | saját adat | `vers.kh` ★, `vers.tsk`, `vers.motivum` ★ | 1, 3 | marad | az A0-n alapból ki (DT-F268j); a számot a generátor írja (a mockup 3,6 MB-ot elemzett a böngészőben) |
| 17 | Vers-műveletek: Részletek, Kereszthiv. (n), Témák (n) | saját adat | `vers.karoli`, `vers.tsk`, `vers.nave` | 1, 6 | marad | a vers nézet nyitója |
| 18 | Másolás forrással | navigáció / kezelő | — | 1 | marad |  |
| 19 | Szóra koppintás → lebegő szókártya | saját adat | `vers.par` ★, `szo.szotar`, `szo.bdb_apparatus` ★, `szo.karoli_alakok` ★, `szo.elofordulas` | 2, 5 | marad |  |
| 20 | Panelfülek: Vers, Szó, Kereszthiv., Témák, Motívum | saját adat | `vers.heber_csempe`, `szo.szotar`, `vers.kh` ★, `vers.nave`, `vers.motivum` ★ | 1, 2, 3, 6 | marad | a fülek rendje a mockupon; a „Témák” fül a vers.nave kérdésével dől el |
| 21 | Blokk-ugró, „mind össze/szét”, blokkcímre csukás | navigáció / kezelő | — | 2, 6 | marad | a mélységváltó helye |
| 22 | Panelbeli hivatkozások | navigáció / kezelő | — | 2, 3 | marad |  |
| 23 | Legutóbb (előzmények) | navigáció / kezelő | — | 1 | marad |  |
| 24 | Billentyűk `j k [ ] / g` | navigáció / kezelő | — | 1 | marad | asztali gépen |
| 25 | Aa: betű, sorköz, család, sorszélesség, versszám, tördelés | navigáció / kezelő | — | 5 | marad |  |
| 26 | Előfordulás-kiemelés, előző/következő/törlés | más szoftver mintája (F7), saját adattal | `t.frazis_pozicio`, `szo.elofordulas` | 2 | kérdés | ajánlás: marad (egy koppintás, a Károli–Strong adatból) |
| 27 | Jobb szélső előfordulás-sáv | más szoftver mintája (F7), saját adattal | `szo.elofordulas` | 2 | kérdés | ajánlás: nem kell (a 26 elég; telefonon nincs helye) |
| 28 | Kereszthivatkozás-előnézet hoverre és koppintásra | más szoftver mintája (F9), saját adattal | `vers.kh` ★, `vers.tsk` | 1 | kérdés | ajánlás: marad (megspórol egy lapváltást) |
| 29 | „Szövegek megjelenítése a hivatkozások alatt” | más szoftver mintája (F9), saját adattal | `vers.kh` ★, `vers.tsk` | 1 | kérdés | ajánlás: nem kell (a 28 elég) |
| 30 | Interlineáris sor és kapcsoló | más szoftver mintája (F1), saját adattal | `vers.heber_csempe`, `vers.par` ★, `vers.eredeti`, `vers.morf_hu` ★, `vers.jelentespont` ★ | 6 | marad | a kibontott rész formája (DT-F268i) |
| 31 | Fejezet-kalauz, 5 kártya, kattintható sávok | más szoftver mintája (F15) | — | 1 | kérdés | kártyája nincs a 122 között; a mockupon dől el (DT1075, DT-F268h) |
| 32 | Elemzés fül (szavankénti táblázat) | saját adat | `vers.par` ★, `vers.eredeti`, `vers.morf_hu` ★, `vers.nyelvtani` ★, `vers.gorog_morf` | 6 | marad | a 30-cal egy réteg két formája; a mockup választ |
| 33 | ◆ nevek és névkártya | saját adat | `vers.tipnr` | 1 | marad |  |
| 34 | „nevek” chip | saját adat | `vers.tipnr` | 1 | marad | a 33 kapcsolója |
| 35 | Párhuzamos nézet: 5 oszlop | más szoftver mintája (F2), saját adattal | `vers.karoli`, `biblia.tahot`, `biblia.lxx`, `vers.bsb`, `biblia.kjv` | 6 | kérdés | ajánlás: csak a bibliaválasztó oszlopai (Károli, héber, görög, LXX), angol oszlop nélkül |
| 36 | KWIC: 8 szűrő-tengely, fazettás számlálók | más szoftver mintája (F6), saját adattal | `szo.elofordulas`, `vers.par` ★, `vers.lxx_szavak` | 2, 4 | kérdés | a 36–42 együtt: ajánlás: marad a szó-lap teljes mélységén (R3), mert a Károli-pár és az LXX oszlop a mi pluszunk |
| 37 | KWIC: aktív szűrő-címkék, „Minden szűrő törlése” | más szoftver mintája (F6), saját adattal | — | 2, 4 | kérdés | a 36-tal együtt |
| 38 | KWIC: 6 rendezési szempont | más szoftver mintája (F6), saját adattal | — | 2, 4 | kérdés | a 36-tal együtt |
| 39 | KWIC: kontextus 4 / 7 / 12 szó | más szoftver mintája (F6), saját adattal | — | 2, 4 | kérdés | a 36-tal együtt |
| 40 | KWIC: oszlop-kapcsolók és „pár nélküli versek” | más szoftver mintája (F6), saját adattal | `szo.elofordulas`, `vers.par` ★, `vers.lxx_szavak` | 2, 4 | kérdés | a 36-tal együtt |
| 41 | KWIC: sor lenyitása | más szoftver mintája (F6), saját adattal | `szo.elofordulas`, `vers.par` ★, `vers.lxx_szavak` | 2, 4 | kérdés | a 36-tal együtt |
| 42 | KWIC: „Továbbiak” | más szoftver mintája (F6), saját adattal | — | 2, 4 | kérdés | a 36-tal együtt |
| 43 | MOT: eloszlás könyvenként, könyvre szűrés | saját adat | `lex.2` | 3 | nem kell | a motívumlap (lexikonlap) mockupja, nem az olvasóé (DT1074) |
| 44 | MOT: ívdiagram | saját adat | — | 3 | nem kell | a motívumlap (lexikonlap) mockupja, nem az olvasóé (DT1074) |
| 45 | MOT: előfordulás-lista, elemző panel | saját adat | `lex.2` | 3 | nem kell | a motívumlap (lexikonlap) mockupja, nem az olvasóé (DT1074) |
| 46 | MOT: kizárt jelöltek indok szerint | saját adat | `lex.3` | 3 | nem kell | a motívumlap (lexikonlap) mockupja, nem az olvasóé (DT1074) |
| 47 | MOT: példagombok, igehely-chipek | saját adat | — | 3 | nem kell | a motívumlap (lexikonlap) mockupja, nem az olvasóé (DT1074) |

**Ami a mockupról hiányzott, és most egy úton áll** (a Fable 1. pontja): a Károli–héber versmegfeleltetés (`vers.versszamozas`, `vers.lxx_versszam`: 6.7), a magyar BDB és Thayer (`szo.bdb_apparatus`, `szo.magyar_gorog`: 2.2, 2.8), a Károli-alakok (`szo.karoli_alakok`: 2.5), az LXX-fordítói döntések (`vers.lxx_dontes`: 6.5), a kiejtés (`szo.kiejtes`: 2.3); az új kártyákból a szövegváltozat (`vers.valtozat`: 6.6), a versre érvényes jelentés (`vers.jelentespont`: 6.3) és a nyelvtani szavak (`vers.nyelvtani`: 6.4).

## 4. A szerkesztő első döntése (⛔)

*Vár: a hat út és a sorrendjük, a „nem kell” lista (2.9), a két kártya (2.10) és a 3. szakasz 14 kérdés-eleme. A válasz szó szerint a `naplok/F268_dontesi_lista.md` 2.3 szakaszába kerül (ott már áll a 12 új kártya részdöntése).*
