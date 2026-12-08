<!-- proveniencia: scope=a 134 kártya olvasói-út besorolása, vak | forras=OpenRouter openai/gpt-5.3-codex (kért: openai/gpt-5.3-codex), provider=OpenAI | költség=0.13732775 USD | tokenek=8273+8775 | ts=2026-12-08T16-50-44 -->
Röviden: a készlet erős, de jelenleg túl sok a „forrás-/műhely-/lexikonháttér” kártya, ami nem közvetlen olvasói válasz. A mag az: `szoveg.karoli` + `R1/R2` szó- és versapparátus + keresés + motívum-jelzés + KJV/LXX összevetés.  
Ahol nem tudható biztosan, hogy ténylegesen olvasói felületre kötöttétek-e, ott **kérdéses**-t adtam.

## 2) Hiányzó út/kérdés (max 8)
1. **1.3 fejezetkalauz**: nincs egyértelmű, nevesített kártya rá.  
2. **1.7 pontos idézés**: nincs külön idézés/másolás-formázás kártya.  
3. **5.1 igehely-keresés UI**: adatoldal van (`t.igehely_tartomany`), de olvasói blokk nem látszik.  
4. **6.1 offline elérhetőség státusza**: nincs „mi érhető el offline” jelzőkártya.  
5. **6.3 kis kijelzős olvashatóság**: nincs dedikált, olvasói információkártya.  
6. **3.8 egész részre kiterjesztett nézet**: nincs külön „kibontott rész” aggregátor kártya nevesítve.  
7. **4.5 lexikonlap-átlépés**: L rétegre mutató konkrét „nyitás” kártya nem azonosítható.

## 3) A 10 leginkább felületgazdagító kártya
- `szoveg.karoli` — az alap, minden út innen indul.  
- `vers.par` — a Károli–eredeti szókapcsolat a tanulmányozás magja.  
- `vers.jelentespont` — kontextusjelentés, gyors és releváns értelmezés.  
- `szo.szotar@g` — görög Strong magyar glosszával (nagy haszon/gyorsaság).  
- `szo.szotar` — héber oldalon ugyanez.  
- `szo.bdb_apparatus` — teljes, magyar BDB, versbeli pontkiemeléssel.  
- `vers.valtozat` — kritikai szöveg vs. fordítási alap eltérések, valódi mélység.  
- `vers.kh` — saját kereszthivatkozás, közvetlen bibliaolvasói érték.  
- `kereses.szo` — magyar szóalapú keresés ragozott alakokkal, napi használat.  
- `vers.motivum` — tematikus átjáró, ami olvasóból kutatót csinál.

```tsv
kartya	kell	utak	indok
biblia.kjv	nem		A KJV-szintű kérdést a versszintű `vers.kjv` jobban célozza.
biblia.lxx	nem		A teljes bibliaváltás nem szükséges a definiált utakhoz.
biblia.modern	kérdéses		Hasznos lehet, de nem ad közvetlen választ a megadott kérdésekre.
biblia.tagnt	nem		A görög NT teljes szövegváltó nem része a kijelölt olvasói kérdéseknek.
biblia.tahot	nem		A héber OT teljes szövegváltó nem szükséges a kijelölt utakhoz.
kereses.frazis	igen	5.2	A magyar kifejezéses keresés közvetlen olvasói kérdés.
kereses.heber	igen	5.4;5.3	Héber keresésből konkrét igehely-listát ad Károli szóval.
kereses.strong	igen	5.4;5.3	Strong-alapú keresés közvetlenül lefedi az eredeti szó keresését.
kereses.szo	igen	5.2;5.3	Magyar szóalapú keresés, ragozott alakok együtt.
lex.1	nem		A motívum lexikonlap-szakaszai nem az olvasófelület részei ebben a tervben.
lex.10	nem		Ugyanaz: lexikonlap-tartalom, nem R/A/K rétegű olvasói blokk.
lex.11	nem		Ugyanaz: nem közvetlen olvasói kérdés-válasz kártya.
lex.12	nem		Ugyanaz: L-rétegbeli cikkrész, nem olvasói apparátus.
lex.1_1	nem		Ugyanaz: lexikon belső szakasz.
lex.1_2	nem		Ugyanaz: lexikon belső szakasz.
lex.1_3	nem		Ugyanaz: lexikon belső szakasz.
lex.1_4	nem		Ugyanaz: lexikon belső szakasz.
lex.1_5	nem		Ugyanaz: lexikon belső szakasz.
lex.2	nem		Ugyanaz: lexikon tartalom, nem olvasói blokk.
lex.2_1	nem		Ugyanaz: lexikon tartalom.
lex.3	nem		Ugyanaz: lexikon tartalom.
lex.4	nem		Ugyanaz: lexikon tartalom.
lex.4_1	nem		Ugyanaz: lexikon tartalom.
lex.4_10	nem		A kiejtést jobb közvetlenül a `szo.kiejtes` adja R1-ben.
lex.4_11	nem		Lexikon belső szakasz, nem közvetlen olvasói kártya.
lex.4_12	nem		Lexikon belső szakasz, nem közvetlen olvasói kártya.
lex.4_13	nem		Lexikon belső szakasz, nem közvetlen olvasói kártya.
lex.4_14	nem		Lexikon belső szakasz, nem közvetlen olvasói kártya.
lex.4_2	nem		Lexikon belső szakasz, nem közvetlen olvasói kártya.
lex.4_3	nem		Lexikon belső szakasz, nem közvetlen olvasói kártya.
lex.4_4	nem		Lexikon belső szakasz, nem közvetlen olvasói kártya.
lex.4_5	nem		Lexikon belső szakasz, nem közvetlen olvasói kártya.
lex.4_6	nem		Lexikon belső szakasz, nem közvetlen olvasói kártya.
lex.4_7	nem		Lexikon belső szakasz, nem közvetlen olvasói kártya.
lex.4_8	nem		Lexikon belső szakasz, nem közvetlen olvasói kártya.
lex.4_9	nem		Lexikon belső szakasz, nem közvetlen olvasói kártya.
lex.5	nem		Lexikon tartalom, nem olvasói apparátus-kártya.
lex.6	nem		Lexikon tartalom, nem olvasói apparátus-kártya.
lex.6_minosites	nem		Lexikon minősítési szakasz, nem közvetlen olvasói válasz.
lex.7	nem		Lexikon tartalom, nem olvasói apparátus-kártya.
lex.7_alatamasztas	nem		Lexikon alátámasztás, nem olvasói út-válasz.
lex.8	nem		Lexikon tartalom, nem olvasói apparátus-kártya.
lex.9	nem		Lexikon tartalom, nem olvasói apparátus-kártya.
lex.egyszeru_kolofon	nem		Kolofon jellegű metaadat, nem olvasói kérdésre válasz.
lex.jelmagyarazat	nem		Lexikonlap-specifikus segédlet, nem az olvasófelület magja.
lex.kivonat	kérdéses	4.2	Lehet forrás a motívum rövid definíciójához, de felületi kötés kérdéses.
lex.kolofon	nem		Kiadási metaadat, nem olvasói út-válasz.
lex.miert_fontos	kérdéses	4.2	Tematikus rövid magyarázatra alkalmas lehet, de kötés nem egyértelmű.
lex.tartalom	nem		Lexikon navigáció, nem az olvasó főfelületének kérdés-válasza.
szo.bdb_angol	igen	2.11	Az eredeti angol szócikk igényt közvetlenül kiszolgálja.
szo.bdb_apparatus	igen	2.9;2.10	Teljes magyar BDB és versbeli érvényes pont: központi tanulmányi érték.
szo.ebben	igen	2.2;2.5	Kontextusjelentés és konkrét alak ugyanazon ponton.
szo.elofordulas	igen	2.7	Előfordulási gyakoriság és eloszlás közvetlen válasz.
szo.elofordulas@g	igen	2.7	Görög oldali előfordulás-adat, ugyanazon kérdésre.
szo.heber_hatter	igen	2.8	A görög szó héber háttere explicit kérdésre válaszol.
szo.karoli_alakok	igen	2.6;2.16	Károli-fordítási mintázat és hamis párhuzam vizsgálat.
szo.karoli_alakok@g	igen	2.6;2.16	Ugyanez görög oldalon.
szo.kiejtes	igen	2.4	Közvetlen kiejtési válasz magyar olvasónak.
szo.lsj	igen	2.13	Klasszikus görög jelentésmező, mással nem helyettesíthető teljesen.
szo.lxx_bridge	igen	2.8	Héber szó görög megfeleltetése LXX-ben.
szo.magyar_gorog	igen	2.9;2.10	Teljes magyar görög szócikk, versponttal.
szo.mcged	nem		Az alap kérdésekre van közvetlenebb/egységesebb válasz más kártyákkal.
szo.nyelvtani	igen	3.4	A funkciószavak szerepének olvasói megértését támogatja.
szo.oshl	igen	2.12	Azonosítók és rendszerezés a jelentésmezőbe soroláshoz.
szo.oshl_csalad	igen	2.12	Rokonsági háló és gyökcsalád közvetlenül ide tartozik.
szo.rokon_nyelvek	igen	2.14	Arab/szír/etióp rokonok kérdésére célválasz.
szo.sdbh	igen	2.12	Szemantikai domén adatszintű válasz héber oldalra.
szo.sdgnt	igen	2.12	Szemantikai domén adatszintű válasz görög oldalra.
szo.sece_g	nem		Rövid angol Strong-cikk, magyar megfelelő már adott.
szo.sece_h	nem		Rövid angol Strong-cikk, magyar megfelelő már adott.
szo.szotar	igen	2.3	Rövid magyar jelentésre ez a direkt kártya.
szo.szotar@g	igen	2.3	Rövid magyar jelentésre görög oldali direkt kártya.
szo.tbesg	nem		Redundáns rövid görög szótár a meglévő magyar mag mellett.
szo.tbesh	nem		Redundáns bővített Strong-cikk, olvasói úthoz nem elsődleges.
szo.thayer	igen	2.11	Eredeti angol Thayer-szöveg igényre.
szo.tw_g	nem		Angol fordítói segédlet, nem a kijelölt magyar olvasói mag.
szo.tw_h	nem		Angol fordítói segédlet, nem a kijelölt magyar olvasói mag.
szo.ubs_dbh	kérdéses	2.9	Teljes szótári mélységhez jó lehet, de duplikáció mértéke bizonytalan.
szo.ubs_dntg	kérdéses	2.9	Teljes szótári mélységhez jó lehet, de duplikáció mértéke bizonytalan.
szo.usz	kérdéses	2.7	Kiegészítő előfordulásnézet lehet, de nem alapkövetelmény.
szoveg.karoli	igen	1.1	Az alapnézet központi tartalma.
szoveg.par	igen	2.1;3.2	A szókapcsolás és koppinthatóság technikai alapja.
t.bdb_aranyminta	nem		Műhelyminőség-ellenőrzési adat, nem olvasói válasz.
t.bdb_forras_javitas	nem		Forrásjavítási munkatábla, nem olvasói kártya.
t.bdb_igehely_javitas	igen	2.10	A pontos idézethelyekhez háttéradatként szükséges.
t.bdb_jp_sefaria	nem		Külső azonosító, olvasói válaszhoz nem kell.
t.bdb_karoli	igen	2.10	BDB-idézet és Károli-pár összerendeléséhez háttéradat.
t.frazis_pozicio	igen	5.2	A kifejezés-kiemelés működéséhez szükséges háttéradat.
t.igehely_tartomany	igen	5.1	Igehely-feloldás backend nélkül a keresés pontatlan.
t.jeloltek	nem		Döntésnapló, nem olvasói funkcionalitás.
t.karoli_strong_kivonat	igen	2.1;3.2	Párosítási adatmag a szó- és versösszerendeléshez.
t.karoli_variancia	igen	2.16	Hamis párhuzam kimutatásához szükséges alapadat.
t.kiejtes_heber_kivetelek	igen	2.4	A magyaros kiejtés kivételeihez kellő háttér.
t.lexikon_hivatkozasok	kérdéses	4.3;4.5	Motívum-átlépéshez hasznos lehet, de olvasói kötés nem tiszta.
t.motivum_kapcsolatok	igen	4.3	Motívumok közti kapcsolatok listázásának adatforrása.
t.strong_parok	igen	5.6	A szóegyüttállás-kereséshez közvetlen szükséges adat.
t.tematikus_sajat_szo	igen	4.3	Motívumon belüli kulcsszavas összekötéshez háttéradat.
t.thayer_aranyminta	nem		Műhelyminőség-ellenőrzési adat, nem olvasói válasz.
t.visszhang_megfelelok	kérdéses	3.5;4.3	Hasznos lehet visszhang-összevetésre, de útlekötés nem explicit.
t.visszhang_tanuk	nem		Nincs rá külön olvasói kérdés a megadott hat útban.
vers.atyak	kérdéses	4.4	Tanulmány-jellegű kiegészítés lehet, de nem nevesített kötelező elem.
vers.bsb	nem		Az 1.9 célja KJV; BSB itt mellékes.
vers.eredeti	igen	3.1;2.1	Eredeti szavak sorrendje és azonosítása alapfunkció.
vers.glossa	nem		Nincs rá külön olvasói út-kérdés a tervben.
vers.gorog_morf	igen	3.4	Görög morfológia magyar feloldással, közvetlen tanulmányi válasz.
vers.heber_csempe	igen	3.1	Héber szavak versszintű, sorrendi megjelenítése.
vers.jelentespont	igen	3.3	Versbeli jelentés meghatározásának központi kártyája.
vers.kapcsolat	igen	4.3	Motívumon belüli kapcsolt helyek és indok.
vers.karoli	igen	1.1	A versszintű megjelenítés alapeleme.
vers.kh	igen	1.5	Saját kereszthivatkozásokra közvetlen válasz.
vers.kjv	igen	1.9	KJV megfeleltetés és szókapcsolat kérdésére közvetlen válasz.
vers.lxx_csempe	igen	3.5	LXX-szöveg versszintű összevetéshez.
vers.lxx_dontes	igen	3.5	A görög fordítói döntés értelmezése kifejezetten ide tartozik.
vers.lxx_par	kérdéses	3.5	Statisztikai specialitás, szűkített készletű; olvasói haszon vegyes.
vers.lxx_szavak	igen	3.5	LXX szavak elemzése a vers-összevetéshez.
vers.lxx_tobblet	igen	3.6;3.7	Többlet és számozási eltérés közvetlenül lefedi a kérdéseket.
vers.lxx_versszam	igen	3.7	A LXX vershely eltérésének direkt válasza.
vers.macula_gorog	igen	2.8;3.5	Héber–görög megfelelés szóhoz illesztve.
vers.macula_morf	igen	3.4	Morfológiai kódalap, a feloldott nézet mögötti szükséges adat.
vers.morf_hu	igen	3.4	A héber morfológia magyar, olvasóbarát feloldása.
vers.motivum	igen	4.1;4.2	Motívum-hozzárendelés és rövid azonosítás.
vers.nave	nem		Angol témanevek, alacsony magyar lefedettség; van jobb helyi alternatíva.
vers.nyelvtani	igen	3.4	A funkciószavak szerepét közvetlenül magyarázza.
vers.par	igen	3.2	Károli-szó és eredeti szó megfeleltetésének fő kártyája.
vers.rabbinikus	nem		Nincs rá dedikált út-kérdés a tervben.
vers.tanulmany	igen	4.4	A „van-e tanulmány erről a versről” kérdésre célválasz.
vers.targum	nem		Nincs rá külön olvasói kérdés a hat útban.
vers.tipnr	igen	1.6	Személy- és helynév-azonosítás közvetlen támogatása.
vers.tsk	igen	1.8	Hagyományos kereszthivatkozás-gyűjtemény kérdésére válasz.
vers.ubs	kérdéses	3.3	Előfordulásjelentés hasznos, de a `vers.jelentespont` már erős fedés.
vers.valtozat	igen	3.6	A fordított görög szöveg és kritikai szöveg eltérésének célválasza.
vers.verslancok	kérdéses	4.4	Tanulmányi extra lehet, de nem kötelezően nevesített kérdés.
vers.versszamozas	igen	3.7	MT/KJV számozási különbségre közvetlen válasz.
vers.vulgata	nem		Nincs rá külön olvasói kérdés a jelen tervben.
```
