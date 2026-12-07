# A karcsú olvasó alulról számolva: a 66 „kell” kártya (F268, 5. lépés, 2026-12-07)

**Mért lelet:** a 66 „kell” kártyából **53 ma kész és megjelenik**, **12-nek megvan az adata, bekötendő**, **1 új** (`vers.gorog_morf`: a magyar kódkulcs hiányzik). A kártyaszintű munka **48,5 session-óra (×1,7)**: az 1. szakaszban 26,4, a 2.-ban 22,1; 11 kártya (a szó-lap tanulmányi része és a keresőlap) a karcsú olvasóban a mai lapon marad, 0 óra. Ez a munka a karcsú ajánlás 47–79 órájában nem szerepelt; vele **a karcsú olvasó alulról 94–126 session-óra** (1. szakasz 54–74, 2. szakasz 40–52), majdnem a közvetlen út felülről becsült 72–129-e.

*Modell: `claude-opus-5-5` (kért: Opus, medium). Proveniencia: scope=a 66 „kell” kártya (`naplok/F268_OLVASO_TERV.md` 2.8) | forras=a tervezőtábla `kartyak.json`-ja (artifact `d5408205-4f10-48c2-9b77-f76f1cd8d8c2`, verzió `1796627466-a866`, 133 kártya; a 134.: `naplok/plusz_adatblokk_2026-12-06/uj_kartyak.json`), `mai_hely` és `tablak` mező; a táblák jelenléte a friss `pardes.db`-ben (`python eszkozok/sqlite_epit.py --mod teljes`, 133 tábla, a main af71e4e9 adatából); a besorolás és a kártyánkénti óra kézi értelmezés (manual), az új és bekötendő kártyák óráját, ahol van, a `naplok/PLUSZ_ADATBLOKK_FELMERES_2026-12-06.md` 10. szakasza adja; a nem-kártya tételek a `naplok/OLVASO_KARCSU_AJANLAS_2026-12-07.md` 1. szakaszából, változatlanul | szkript: `naplok/f268_mockup/alulrol_szamolas.py` (kimenet: `naplok/f268_mockup/alulrol_kartyak.tsv`) | ts=2026-12-07. Minden óraszám becslés, a ×1,7 benne.*

## 1. A besorolás szabálya

- **kész:** a `mai_hely` élő helyet mond (Vers fül, szó-panel, Motívum fül, Kereszthiv. fül, fejezetlap, keresőlap, bibliaválasztó), és a táblája a `pardes.db`-ben van. Munka: az új felületre tenni (réteg, alapállás, telefonos nézet, jogosultság- és offline-jelző), kártyánként 0,25 óra (×1,7: 0,4); ahol a terv a helyét vagy a tartalmát változtatja (`szo.ebben` a szókártya első sorába, `vers.motivum` a margójellel, `vers.tsk` szavazat szerint), több.
- **bekötendő:** a `mai_hely` „nincs bekötve”, vagy a blokk kész, de a táblája hiányzik a `pardes.db`-ből; az adat a repóban megvan (a `pardes.db`-ben vagy a `konkordancia/` alatt). Munka: betöltés, ha kell, blokk, lekérdezés, teszt.
- **új:** az adat vagy a kulcsa hiányzik: csak a `vers.gorog_morf` (a görög alak magyar kódkulcsa, ma 0%).
- **Szakasz** (a karcsú ajánlás 1.): **1** = ingyenes alap olvasó offline-nal (A0 fejezetnézet, R1 rövid szókártya, a Kereszthivatkozás panel); **2** = vers nézet és kibontott rész (R2) és az előfizetői mélység (R3); **mai lap** = a karcsú olvasó nem írja át (a karcsú 2. szakasza: „a 3–5. út … a mai lapokon marad”): a szó-lap tanulmányi része (R1 tanulmányi kártyák, 2.6–2.8) és a keresőlap.

## 2. Kártyacsoportonként

| Szakasz | Csoport | Kártya | Besorolás | Óra ×1,7 |
|---|---|---|---|---|
| 1 | A0 szöveg és bibliaválasztó | 4 | kész | 1,3 |
| 1 | A0 névjel | 1 | kész | 0,4 |
| 1 | R1 szókártya, rövid | 8 | kész | 3,4 |
| 1 | R1 szókártya, első sor (módosul: a versre érvényes jelentés) | 2 | 1 kész, 1 bekötendő | 6,8 |
| 1 | R1 szókártya, kiejtés | 2 | bekötendő | 1,7 |
| 1 | R1 szókártya, görög alak | 1 | új | 5,1 |
| 1 | Saját kereszthivatkozás: jel és panel (módosul) | 6 | 3 kész, 3 bekötendő | 6,4 |
| 1 | Kereszthivatkozás panel, külső rész | 2 | kész | 1,3 |
| **1** | **együtt** | **26** | 19 kész, 6 bekötendő, 1 új | **26,4** |
| 2 | R2 vers nézet: csempék | 7 | 6 kész, 1 bekötendő | 4,2 |
| 2 | R2 vers nézet: nyelvtan | 1 | bekötendő | 2,5 |
| 2 | R2 vers nézet: LXX-kapcsoló | 6 | 5 kész, 1 bekötendő | 3,8 |
| 2 | R2 vers nézet: eltérésjelzők | 3 | 2 kész, 1 bekötendő | 6,4 |
| 2 | R3 előfizetői mélység: kapu mögé | 10 | kész | 1,7 |
| 2 | R3 előfizetői mélység: új bekötés | 2 | bekötendő | 3,4 |
| **2** | **együtt** | **29** | 23 kész, 6 bekötendő | **22,1** |
| mai lap | Szó-lap, tanulmányi rész | 7 | kész | 0 (később 3,0) |
| mai lap | Keresőlap | 4 | kész | 0 (később 3,4) |
| **összesen** | | **66** | 53 kész, 12 bekötendő, 1 új | **48,5** (+ később 6,4) |

*A szakaszösszegek a szkript pontos összegei (26,35 és 22,1 óra ×1,7); a kerekített csoportsorok összege ettől 0,1-gyel eltérhet. A „később” oszlop: ha a végső állapotban a mai lapon maradó kártyák is az új felületre kerülnek (szó-lap 0,25, keresőlap 0,5 óra kártyánként, ×1,7).*

## 3. A karcsú olvasó alulról

| | felülről (karcsú ajánlás 1.) | alulról |
|---|---|---|
| **1. szakasz** nem-kártya tételei: olvasóterv 3–5, navigáció és fejezetnézet 8–14, kiszolgálás 5–9, offline 10–16 | 26–44 | 26–44 (változatlan) |
| blokk-jegyzék két mezővel | 3–5 | 1,7–3,4: csak a séma (a `jog`, `offline`, és a karcsú 5. szerint a `melyseg`, `nyelv` oszlop); a kártyánkénti kitöltés a kártyamunkában |
| kártyamunka, 26 kártya | – (nem volt benne) | 26,4 |
| **1. szakasz együtt** | **29–49** | **54–74** |
| **2. szakasz** fizetős réteg | 14–22 | 14–22 (változatlan) |
| szakasz-nézet (vers nézet, kibontott rész) | 4–8, a kártyákkal együtt | 4–8, csak a keret (kapcsolósor, rész-kapcsoló), a kötet generátorára ülve |
| kártyamunka, 29 kártya | – | 22,1 |
| **2. szakasz együtt** | **18–30** | **40–52** |
| **Összesen** | **47–79** | **94–126** |

**Mit jelent:** a karcsú ajánlás a kártyánkénti munkát nem számolta (5. szakasza ezt maga mondja), ezért a 47–79 alulbecslés. Alulról a karcsú olvasó közel van a közvetlen út felülről becsült 72–129 órájához; a karcsú út haszna így nem az óraszám, hanem a sorrend (az offline és az ingyenes alap előbb, a bevétel a 2. szakaszban) és az, hogy 11 kártya átírása (6,4 óra) elmaradhat.

**Érzékenység:**
- Ha a kész blokkok a kliensoldali panelben általános megjelenítővel, kártyánkénti egyedi munka nélkül jelennek meg (0,1 óra 0,25 helyett), a 26 „egyszerű kész” kártya 6,6 órával kevesebb: **87–119**.
- A három legnagyobb kártyatétel (`vers.jelentespont`, `vers.valtozat`, `vers.gorog_morf`, egyenként 5,1) a felmérés becslése; a `vers.gorog_morf` az első kiadásban kód-feloldással is indulhat (−5,1 az 1. szakaszból).
- A fejezetkalauz (1.3), ha a mockupon bent marad: +3,4–5,1 az 1. szakaszban (a generátor fejezetenként számolja, egy új blokk).
- Nem olvasó-munka, de a lapon látszik: a görög glossza magyarra fordítása (N177, kb. 5 USD); az ALVIL-001 kivonata ma helyőrző (a `lex.kivonat` sora ott üres).

## 4. Kártyánként

| Kártya | Ma (`mai_hely`) | Besorolás | Szakasz | Csoport | Óra ×1,7 | Megjegyzés |
|---|---|---|---|---|---|---|
| `vers,tipnr` | Témák fül | kész | 1 | A0 névjel | 0,4 | a „nevek” kapcsoló mögött |
| `biblia,kjv` | fejezetlap, bibliaválasztó (nem regiszter-blokk) | kész | 1 | A0 szöveg és bibliaválasztó | 0,4 | bibliaválasztó; a folyó szöveg közkincs (DT210) |
| `biblia,modern` | fejezetlap, bibliaválasztó (nem regiszter-blokk) | kész | 1 | A0 szöveg és bibliaválasztó | 0,4 | bibliaválasztó |
| `szoveg,karoli` | fejezetlap szövegoszlopa | kész | 1 | A0 szöveg és bibliaválasztó | 0,4 | a fejezetlap szövegoszlopa; offline csomag része |
| `vers,kjv` | Vers fül | kész | 1 | A0 szöveg és bibliaválasztó | 0,0 | kész, de a Strong-réteg licence tisztázatlan: nyilvánosan nem jelenhet meg, munka most nincs |
| `vers,kh` | Kereszthiv, fül | kész | 1 | Kereszthivatkozás panel, külső rész | 0,4 | a saját rész alá, forrásjelöléssel |
| `vers,tsk` | Kereszthiv, fül | kész | 1 | Kereszthivatkozás panel, külső rész | 0,8 | szavazat szerinti sorrend (N282) |
| `szo,ebben` | szó-panel | kész | 1 | R1 szókártya, első sor (módosul) | 1,7 | a szókártya első sora a versre érvényes pont forrásjelöléssel (2.2): ma a szó-panelen követő blokk |
| `vers,jelentespont` | nincs bekötve (felvéve: szerkesztői döntés, 2026-12-06) | bekötendő | 1 | R1 szókártya, első sor (módosul) | 5,1 | adat kész (bdb_vers_jelentes, thayer_vers_jelentes); blokk + osztály (pontos/egyjelentésű/közelítő/nyelvtani): a felmérés 3 órája (PLUSZ_ADATBLOKK 10.) |
| `vers,gorog_morf` | nincs bekötve (felvéve: szerkesztői döntés, 2026-12-06) | új | 1 | R1 szókártya, görög alak | 5,1 | nincs a pardes.db-ben (konkordancia/Macula_gorog.tsv); betöltés + magyar kódkulcs: a felmérés 3 órája; az első kiadás kód-feloldással is indulhat |
| `szo,kiejtes` | nincs bekötve a szó-panelen (felvéve: szerkesztői döntés, 2026-12-06) | bekötendő | 1 | R1 szókártya, kiejtés | 1,7 | szabálytáblák a pardes.db-ben; a szó-panelre: a felmérés 1 órája |
| `t,kiejtes_heber_kivetelek` | nincs bekötve (leltár 1/b) | bekötendő | 1 | R1 szókártya, kiejtés | 0,0 | adatként a szo.kiejtes mögött (1 sor), annak órájában |
| `szo,bdb_apparatus` | szó-panel | kész | 1 | R1 szókártya, rövid | 0,4 | rövid alak az ingyenesben (S28); a teljes a 2. szakasz kapuja mögött |
| `szo,magyar_gorog` | szó-panel | kész | 1 | R1 szókártya, rövid | 0,4 | mint a BDB |
| `szo,szotar` | szó-panel | kész | 1 | R1 szókártya, rövid | 0,4 | alapszótár; offline |
| `szo,szotar@g` | szó-panel | kész | 1 | R1 szókártya, rövid | 0,4 | a görög glossza magyarul 4,9%: a fordítás (N177, kb. 5 USD) adatmunka, nem olvasó-munka |
| `szoveg,par` | fejezetlap szövegoszlopa | kész | 1 | R1 szókártya, rövid | 0,4 | az A0 aláhúzás-kapcsolója (alapból ki) |
| `vers,macula_morf` | Vers fül | kész | 1 | R1 szókártya, rövid | 0,4 | kód, alapból ki |
| `vers,morf_hu` | Vers fül | kész | 1 | R1 szókártya, rövid | 0,4 | magyar feloldás |
| `vers,par` | Vers fül | kész | 1 | R1 szókártya, rövid | 0,4 | Károli–Strong pár; offline |
| `lex,kivonat` | a lexikonlap szakasza (új lapszerkezet, F178 v4) | bekötendő | 1 | Saját kereszthivatkozás: jel és panel (módosul) | 1,7 | a lexikonlap generált kivonatából versenként egy sor; az ALVIL-001 kivonata ma helyőrző (forráshiány, nem olvasó-munka) |
| `t,igehely_tartomany` | nincs bekötve (leltár 1/b) | bekötendő | 1 | Saját kereszthivatkozás: jel és panel (módosul) | 0,8 | adat a pardes.db-ben (1 408 sor); az „1Móz 14:18-20” alak feloldása a jelhez |
| `t,motivum_kapcsolatok` | nincs bekötve (leltár 1/b) | bekötendő | 1 | Saját kereszthivatkozás: jel és panel (módosul) | 0,8 | adat a pardes.db-ben (3 sor); a panel saját részébe |
| `vers,kapcsolat` | Motívum fül | kész | 1 | Saját kereszthivatkozás: jel és panel (módosul) | 0,8 | a panel saját részébe, funkcióval és indoklással |
| `vers,motivum` | Motívum fül | kész | 1 | Saját kereszthivatkozás: jel és panel (módosul) | 1,7 | ma a Motívum fülön; új: a margójel az A0-n (249 igehely) és a panel elején |
| `vers,tanulmany` | Motívum fül | kész | 1 | Saját kereszthivatkozás: jel és panel (módosul) | 0,4 | a motívumsor mellé |
| `biblia,lxx` | fejezetlap, bibliaválasztó (nem regiszter-blokk) | kész | 2 | R2 vers nézet: LXX-kapcsoló | 0,4 |  |
| `vers,lxx_csempe` | Vers fül | kész | 2 | R2 vers nézet: LXX-kapcsoló | 0,4 |  |
| `vers,lxx_dontes` | Vers fül | kész | 2 | R2 vers nézet: LXX-kapcsoló | 0,4 |  |
| `vers,lxx_szavak` | Vers fül | kész | 2 | R2 vers nézet: LXX-kapcsoló | 0,4 | a konkordancia (2.15) R3-on is |
| `vers,lxx_tobblet` | Vers fül | bekötendő | 2 | R2 vers nézet: LXX-kapcsoló | 1,7 | a blokk kész, de az LXX_tobblet_szakaszok tábla nincs a pardes.db-ben: 106 jelölt sor betöltésre vár |
| `vers,macula_gorog` | Vers fül | kész | 2 | R2 vers nézet: LXX-kapcsoló | 0,4 |  |
| `biblia,tagnt` | fejezetlap, bibliaválasztó (nem regiszter-blokk) | kész | 2 | R2 vers nézet: csempék | 0,4 |  |
| `biblia,tahot` | fejezetlap, bibliaválasztó (nem regiszter-blokk) | kész | 2 | R2 vers nézet: csempék | 0,4 |  |
| `t,frazis_pozicio` | nincs bekötve (leltár 1/a) | bekötendő | 2 | R2 vers nézet: csempék | 1,7 | adat a pardes.db-ben (1,1 millió sor); a Károli-pár kiemelése |
| `vers,eredeti` | Vers fül | kész | 2 | R2 vers nézet: csempék | 0,4 |  |
| `vers,heber_csempe` | Vers fül | kész | 2 | R2 vers nézet: csempék | 0,4 |  |
| `vers,karoli` | Vers fül | kész | 2 | R2 vers nézet: csempék | 0,4 |  |
| `vers,ubs` | Vers fül | kész | 2 | R2 vers nézet: csempék | 0,4 | „angol eredeti” |
| `vers,lxx_versszam` | Vers fül | kész | 2 | R2 vers nézet: eltérésjelzők | 0,4 | mint fent |
| `vers,valtozat` | nincs bekötve (felvéve: szerkesztői döntés, 2026-12-06) | bekötendő | 2 | R2 vers nézet: eltérésjelzők | 5,1 | adat kész, de nincs a pardes.db-ben (konkordancia/TAGNT_valtozatok.tsv, SBLGNT_apparatus.tsv); betöltés + blokk: a felmérés 3 órája |
| `vers,versszamozas` | Vers fül | kész | 2 | R2 vers nézet: eltérésjelzők | 0,8 | csak eltérésnél be: feltételes megjelenítés |
| `vers,nyelvtani` | nincs bekötve (felvéve: szerkesztői döntés, 2026-12-06) | bekötendő | 2 | R2 vers nézet: nyelvtan | 2,5 | adat kész (grammatikai_strongok); a felmérés 1,5 órája |
| `szo,bdb_angol` | szó-panel | kész | 2 | R3 előfizetői mélység: kapu mögé | 0,2 | „angol eredeti”; csak a jogosultság-kapu |
| `szo,lsj` | szó-panel | kész | 2 | R3 előfizetői mélység: kapu mögé | 0,2 | mint fent |
| `szo,oshl_csalad` | szó-panel | kész | 2 | R3 előfizetői mélység: kapu mögé | 0,2 | mint fent |
| `szo,sdbh` | szó-panel | kész | 2 | R3 előfizetői mélység: kapu mögé | 0,2 | mint fent |
| `szo,sdgnt` | szó-panel | kész | 2 | R3 előfizetői mélység: kapu mögé | 0,2 | mint fent |
| `szo,tbesg` | szó-panel | kész | 2 | R3 előfizetői mélység: kapu mögé | 0,2 | mint fent |
| `szo,tbesh` | szó-panel | kész | 2 | R3 előfizetői mélység: kapu mögé | 0,2 | mint fent |
| `szo,thayer` | szó-panel | kész | 2 | R3 előfizetői mélység: kapu mögé | 0,2 | mint fent |
| `szo,ubs_dbh` | szó-panel | kész | 2 | R3 előfizetői mélység: kapu mögé | 0,2 | mint fent |
| `szo,ubs_dntg` | szó-panel | kész | 2 | R3 előfizetői mélység: kapu mögé | 0,2 | mint fent |
| `szo,rokon_nyelvek` | nincs bekötve (felvéve: szerkesztői döntés, 2026-12-06) | bekötendő | 2 | R3 előfizetői mélység: új bekötés | 1,7 | adat kész, de nincs a pardes.db-ben (konkordancia/BDB_rokon_irasok.tsv): a felmérés 1 órája |
| `t,bdb_karoli` | nincs bekötve (leltár 1/b) | bekötendő | 2 | R3 előfizetői mélység: új bekötés | 1,7 | adat a pardes.db-ben (62 526 sor); a magyar BDB-szócikk igehelyeinél: a felmérés 1 órája |
| `kereses,frazis` | keresőlap | kész | mai lap | Keresőlap (mai lap) | 0,0 |  |
| `kereses,heber` | keresőlap | kész | mai lap | Keresőlap (mai lap) | 0,0 |  |
| `kereses,strong` | keresőlap | kész | mai lap | Keresőlap (mai lap) | 0,0 | a két Strong egy versben (5.6) offline indexe nem a karcsú része |
| `kereses,szo` | keresőlap | kész | mai lap | Keresőlap (mai lap) | 0,0 | a nem fizetőnek cím- és kivonat-keresés (DT1003) a jogosultság-munka része |
| `szo,elofordulas` | szó-panel | kész | mai lap | Szó-lap, tanulmányi rész (mai lap) | 0,0 |  |
| `szo,elofordulas@g` | szó-panel | kész | mai lap | Szó-lap, tanulmányi rész (mai lap) | 0,0 |  |
| `szo,heber_hatter` | szó-panel | kész | mai lap | Szó-lap, tanulmányi rész (mai lap) | 0,0 |  |
| `szo,karoli_alakok` | szó-panel | kész | mai lap | Szó-lap, tanulmányi rész (mai lap) | 0,0 | a mai szó-panelen; a 2.16 hamis-párhuzam jelzés új szabály: a mai lapon nem jelenik meg |
| `szo,karoli_alakok@g` | szó-panel | kész | mai lap | Szó-lap, tanulmányi rész (mai lap) | 0,0 | mint fent |
| `szo,lxx_bridge` | szó-panel | kész | mai lap | Szó-lap, tanulmányi rész (mai lap) | 0,0 |  |
| `szo,usz` | szó-panel | kész | mai lap | Szó-lap, tanulmányi rész (mai lap) | 0,0 |  |
