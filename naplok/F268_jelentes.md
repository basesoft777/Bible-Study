# F268 — jelentés: az olvasó újratervezése

**A szerkesztő szava:** „a biblia navigációt teljes mértékben újra kell irni” / „a teljes olvasó kis része a motivum olvasó” / „ha ez nem kell felülbirálni mentsük el ter menetként” / „Igen, kerüljön be” / „Igen, mehet” / „a fable tanácsadó véleményét elfogadva inditsuk az olvasó második fázist és cseréljünk integrátort” / „úgy vegyük figyelembe hogy le lesz forditva” / „igen újra vezessük át” / „és igen. ami az erősség igy mélyen van” / „Igen, később” / „ebben benne van az adatvagyon terv lekérdezései? mert abban az előzetes felmérésben amiből kiindultunk benne volt” / „Igen, előtte” / „az nem volt világos az olvasóban, hogy nem csak a motivumot olvassuk, hanem ez egy sajár keszthivatkozás rendszer?” / „dolgozza át a tervet, a motivum igehelyei kereszthivatkozás alkotnak” / „tisztázzuk a licenszet a kjv kell” / „Igen, mind a négyet” — a mért eredmény: a terv jóváhagyva (2026-12-07, DT-F268n): 47 kérdés, a 134 kártyából 66 kell, 66 nem kell, 2 kérdés (nem kell), ★ 23, a saját kereszthivatkozás 249 igehelyen; a KJV-részdöntés után (2026-12-07) a hat út 47 kérdése a 134 kártyából 66-ot használ (64 helyett; a `biblia.kjv` és a `vers.kjv` az új 1.9-ben), 66 nem kell (68 helyett), 2 kérdés, ★ 23 (változatlan); a 2.9 hamis KJV-licencindoka javítva; előtte (a saját kereszthivatkozás szerinti átdolgozás után, 2026-12-07): a saját kereszthivatkozás 249 igehelyen áll (246 motívumhely, 3 csak kapcsolati végpont; 11 256 motívumon belüli hivatkozás, 86 típusos és 4 motívumközi kapcsolat); a hat út 46 kérdése a 134 kártyából 64-et használ, 68 nem kell, 2 kérdés, ★ 23, ebből 3 az alapnézeten jelzéssel látszik; a 29 lekérdezésből 21 az olvasóban felel, 6 a lexikonlapé, 1 a mockupon dől el, 1 kizárva; korábban (2026-12-06): 45 kérdés, 63 kell, ★ 22; korábban: az 1. lépés kész (a döntéstábla 70 sora, 6 ellentmondó, az öt ütközés eldöntve: DT1073–DT1077); a terv a Fable sorrendjére íródott át (9 lépés, hat olvasói út, 5 új döntés helyőrzővel: DT-F268f–j); a 2–3. lépés kész: a hat út 40 kérdése a 134 kártyából (122 + 12 új, a szerkesztő 2026-12-06-i részdöntésével) 62-t használ, 70 nem kell, 2-ről a szerkesztő dönt; a 47 mockup-elemből 26 marad, 14 kérdés, 7 nem kell; a fejezetkalauz kérdésére nincs kártya.

## 1. lépés — döntéstábla (2026-12-06)

*Modell: `claude-opus-5-5` (kért: Opus, medium; egyezik). Indítás: az integrátor (local_72c1fb02) üzenete, `alap: F268_OLVASOTERV_BRIEF.md 3. szakasz 1. lépése`; a szerkesztő 2026-12-06: „új sessionban nézzük meg az olvasó terv 1 pontját”. Proveniencia: scope=`DONTESEK.md` célzott keresése, `IRANY.md` és commitja (`d3484dfc`), a brief `olvas` listájának naplói, N259, a blokk-tervezőtábla artifact (`kartyak.json` és adatbázis) | forras=a repó a `claude/f268-dontestabla-15111f` ágon (alap `fc5d8459`), artifact-verzió `1795461118-131d` | ts=2026-12-06.*

**Mit mértem:**
- A `DONTESEK.md`-ből a „Feladat” és a „Kérdés” oszlopban olvasóra utaló kb. 110 sort szűrtem gépi kereséssel, ebből kb. 75-öt olvastam teljes szöveggel; 70 lett tábla-sor (néhány DT két sorban, néhány sor két DT-ből); a kívül hagyott DT-k listája okkal: 1.5.
- A blokk-tervezőtábla adatbázisa üres: a szerkesztő 0 kártyát érintett, az elrendezést és a mélységi fokozatokat nem erősítette meg. A 122 kártyából 12-n áll a szerkesztőre hivatkozó kiinduló jogosultság (2026-11-23), 3-on licenc-kizárás (DT124). Ez a 4. lépés kiindulópontját érinti: a brief „a tervezőtábla kitöltött döntései változatlanul átkerülnek” feltételéhez ma 12 kártya jogosultsága tartozik, semmi más.
- Az ellentmondások közül a legsúlyosabb a fizetős határ: a DT623 (2026-11-05: „fizetős a megjelenítés és a kényelem”, a kereső és az offline csomag is) szemben a 2026-11-23-i „a Strong–Károli-modul ingyenes”-sel, a DT990 keretével és a DT983 ingyenes offline letöltésével. A DT623 sora a `DONTESEK.md`-ben nincs felülírtként jelölve.

**Technikai döntések (DT920, a session döntötte):**
1. *A sor forrásmércéje:* ahol írott, keltezett forrás van (DT-sor, IRANY-sor, napló), de a szerkesztő szava szó szerint nincs, a sor marad, „(szó szerinti idézet nincs)” jelöléssel (16 sor); ahol írott forrás sincs, vagy a forrás nem a szerkesztőé, az a „Hiányzó forrás” listába került. Ha az integrátor szigorúbb mércét kér, a 16 sor átsorolható.
2. *Hatókör:* a régi olvasó-szerver tisztán technikai döntései (tesztkörnyezet, indítás, mérés), az egyszeri szövegjavítások és a lexikonlap kapui kimaradtak; a régi olvasó felületi döntései (DT292–DT296, DT458–DT469 stb.) bent vannak, mert az újratervezésnél örökölt követelmények lehetnek.
3. *Az elavult és az ellentmondó jelölés:* csak ott áll, ahol egy forrás szövege mondja ki a váltást vagy a két szöveg közvetlenül ütközik; a jelölés nem döntés, a szerkesztő erősíti meg.
4. *A brief fejléce:* `allapot: fut` az induláskor; a lépés végén `dontesre_var`, mert a 2. lépés (⛔ olvasói utak) a szerkesztő szavára indul.

**Független ellenőrzés:** az 1. lépésre nem futott; a brief `felmeres`, kódot és adatot nem ír, és a tervdokumentum a 6. lépés után egyben ellenőrizhető.

## Folytatási pont (az 1. lépés után; azóta túlhaladott)

A 2. lépés (négy-öt olvasói út) nem indult. Előtte érdemes a 6 ellentmondó sort a szerkesztő elé vinni (különösen az S28–S31 fizetős határt és az S05–S06 motívum-megjelenítést), mert az utak ezekre épülnek. *(Az öt ütközés eldőlt: DT1073–DT1077; a 2–3. lépés lent.)*

## F268.2 — a terv átírása a Fable sorrendjére (2026-12-06)

*Modell: `claude-opus-5-5` (kért: Opus, medium). Alap: a szerkesztő 2026-12-06-i szava az integrátoron át: „a fable tanácsadó véleményét elfogadva inditsuk az olvasó második fázist és cseréljünk integrátort”; előtte a terv átírására: „Igen, mehet”.*

- A Fable-tanácsadó két válasza a `naplok/FABLE_VALASZ_OLVASOTERV_SORREND_2026-12-06.md` fájlban, a végén a 16 javaslat állapottáblájával (F255): 16 sorból 9 a brief egy lépésére (OLVASOTERV), 7 egy új döntésre is mutat; elvetett javaslat nincs.
- A brief 3. szakasza 9 lépésre bomlik (a régi számozás megfelelése a szakasz elején); új: a hasznosság mércéje, a hatodik út, a kalauz kérdése az „igét olvas” útban, a Jónás 1 két állapota a mockupon, a „vers nézet” / „kibontott rész” szóhasználat.
- Öt döntés a döntési lista 2.2 szakaszában és a `dontesek/uj/f268-utak-kinalat-e121e8.md` fájlban (DT-F268f–j); a betűk az a–e betűs F268-helyőrzők (ma DT1073–DT1077) után folytatódnak.
- *Technikai döntés (DT920):* a 2–3. lépés ugyanazon az ágon, második commitként megy, egy PR-ban: a terv átírása és az első tartalma együtt nézhető.

## 2–3. lépés — utak és kínálat, formapárosítás (2026-12-06)

**Mért lelet:** a hat út 38 kérdése a 122 kártyából 56-ot használ (47 blokk, 4 bibliaválasztó, 2 lexikon-szakasz, 3 be nem kötött tábla; ebből 4 csak adatként egy blokk mögött), 64 nem kell (38 lexikon-szakasz, 15 be nem kötött tábla, 10 blokk, 1 bibliaválasztó), 2 blokkról (BSB, Nave) a szerkesztő dönt; a kell-kártyák közül 18 magyarul csak nálunk van. A 47 mockup-elemből 26 marad, 14 kérdés, 7 nem kell; eredet szerint 18 saját adat, 15 más szoftver mintája, 14 navigáció vagy kezelő. Egy út-kérdésre nincs kártya: a fejezetkalauz („mi van ebben a fejezetben?”).

- Kimenet: `naplok/F268_OLVASO_TERV.md` 2. (hat út, kártya-lefedés, „nem kell” lista, két kártyakérdés) és 3. (47 elem eredettel és sorssal); a 4. szakasz a szerkesztő döntésének helye.
- A lefedés számait szkript számolta, és ellenőrizte, hogy minden kártya pontosan egy csoportban áll (kell / nem kell / kérdés) és minden hivatkozott azonosító létezik; a besorolás maga értelmezés (manual).
- Amit a mockup nem mutatott, és most egy úton áll: a Károli–héber versmegfeleltetés, a magyar BDB és Thayer, a Károli-alakok, az LXX-fordítói döntések, a kiejtés.
- A kártyák `hu_pct` mezője a 2026-11-23-i állapot: a Thayer magyarja azóta kész, a görög Strong-glossza magyarja az N177-en múlik.

**Technikai döntések (DT920, a session döntötte):**
1. *Rétegek:* hat réteg (`A0` alapnézet, `R1` szókártya, `R2` vers nézet / kibontott rész, `R3` szó-lap teljes mélységgel, `K` kereső, `L` lexikonlap); a jogosultság és a kiszolgálás módja kimaradt (7. lépés, DT-F268f).
2. *Adatként kell:* négy kártya (`t.frazis_pozicio`, `t.igehely_tartomany`, `t.kiejtes_heber_kivetelek`, `lex.4_10`) nem önálló blokk, hanem egy blokk adata; a „kell” számban benne vannak, külön jelölve.
3. *Eredet:* a kezelőket (Aa, téma, előzmények, billentyűk, másolás) a „navigáció / kezelő” csoportba soroltam, nem a más szoftver mintájába: a Fable szabálya a tartalmat megjelenítő mintára szól. A KWIC → F6 megfeleltetés saját olvasat.
4. *A 10a és a 30:* más szoftver mintája, de marad, mert a kibontott rész kapcsolója és formája, és erről a DT-F268i már döntött.

**Push előtti kapu:** a gyors próba 0 HIBA; a teljes kapu a `dontesek/uj/` fájl miatt („a lap bemenetét érinti”) a lapgen-tesztsort kérné a VPS-en, ahol a generátor javítása fut, ezért nem futtattam; a CI teljes kaput futtat.

**Független ellenőrzés:** nem futott; a brief `felmeres`, kódot és adatot nem ír; a 4. lépés ⛔ a szerkesztő nézése.

## Folytatási pont

A 4. lépés ⛔: a szerkesztő jóváhagyja a hat utat és a sorrendjüket, a „nem kell” listát, a két kártyát (BSB, Nave) és a 14 kérdés-elemet; a válasz a döntési lista 2.3 szakaszába kerül. Utána az 5. lépés: a mockup a Jónás 1 két állapotával, friss adatból.

## A tábla bővítése után (2026-12-06)

**Mért lelet:** a 12 új kártyával a lefedés 134 kártyára szól: 62 kell (54 blokk, 4 bibliaválasztó, 1 lexikon-szakasz, 3 be nem kötött tábla adatként), 70 nem kell, 2 kérdés; ★ (magyarul csak nálunk) 21. A „nem kell” listán egy indok hamis volt: a `vers.lxx_tobblet` „ma nincs adata” a kártya mintaszövegéből jött, a felmérés 106 jelölt sort talált (`konkordancia/LXX_tobblet_szakaszok.tsv`, betöltetlen); a kártya most a 6.5 kérdésé.

- Alap: a szerkesztő szava az integrátoron át (2026-12-06): „Igen, így”, a kérdés: „Bekerüljön a 11 új kártya a tervezőtáblába, és utána egyben hagyod jóvá az olvasótervet?” (döntési lista 2.3). A 4. lépés ⛔ kérdése nyitva marad.
- Új kártyák: a 6. útra négy (`vers.valtozat` új 6.6 kérdéssel, `vers.jelentespont` a 6.3-ban a `szo.bdb_apparatus` helyett, `vers.nyelvtani` és `vers.gorog_morf` a 6.4-ben), a 2. útra kettő (`szo.kiejtes` a 2.3-ban a `lex.4_10` helyett, `szo.rokon_nyelvek` új kérdéssel); a hat hatástörténeti kártya a „nem kell” listán, a lexikonlap rétegeként.
- A „nem kell” lista felülvizsgált sorai: `vers.lxx_tobblet` (átkerült a kell-be), `szo.nyelvtani` (az új `vers.nyelvtani` váltja), `t.visszhang_megfelelok` és `t.visszhang_tanuk` (a lexikonlap rétege, a szerkesztő döntése szerint), `t.strong_parok`, `t.karoli_variancia`, `t.bdb_karoli` (az indok áll, a felmérés értéke jelölve); `lex.4_10` most nem kell (a `szo.kiejtes` adja).
- A 2.10: a Nave sorában a magyar témanevek ára (kb. 25 USD ×1,7); a BSB ajánlása változatlan.
- Hat magyar-lefedési szám a felmérés mért értékére frissült (pl. `szo.magyar_gorog` 6,5% → 100%), „[felmérés]” jelöléssel.
- A 3. szakasz sorsai nem változtak; a 30-as és a 32-es elem az új vers-kártyákat is hordozza.

## Az utak átdolgozása a pluszunk felmérése szerint (2026-12-06)

**Mért lelet:** a négy módosítással a hat út 43 kérdése (40 helyett) a 134 kártyából **63-at használ** (62 helyett; 59 blokk, 4 adatként), **69 nem kell** (70 helyett), 2 kérdés; ★ (magyarul csak nálunk) **22** (21 helyett). Az egy átsorolt kártya a `t.bdb_karoli`: a „nem kell” listáról a 2. útra került, mert a felmérés szerint a BDB idézett alakja a Károli szavával magyarul sehol nincs, és nem a `szo.karoli_alakok` fedi.

- Alap: az integrátor döntése (DT-F268k), a szerkesztő szava az integrátoron át, szó szerint: „úgy vegyük figyelembe hogy le lesz forditva” (a görög rövid jelentésre) és „igen újra vezessük át”, erre a kérdésre: „Az olvasóterv-session vezesse át ezt a négy módosítást a hat úton?”. Ez nem a 4. lépés jóváhagyása; a ⛔ kérdés az átdolgozott alakkal újra a szerkesztő elé megy.
- 1. módosítás: a 2. út új 2.2 kérdése „Mit jelent itt, ebben a versben?” (`szo.ebben` ★, `vers.jelentespont` ★, R1, 1 koppintás); a rövid jelentés 2.3 lett, ott áll elöl, ahol nincs versre érvényes pont. A teljes szócikk a kiemelt ponttal a 2.9-ben (R3, előfizetés). Javaslatom: a versre érvényes pont egy sora az ingyenesben is, mert rövid (S28).
- 2. módosítás: a BDB idézett alakja a Károli szavával (`t.bdb_karoli` ★, adatként a magyar BDB-szócikk mögött) a 2.10 kérdés; kártya volt rá, hiányt nem kellett jelölni. A bekötése kb. 1 session-óra ×1,7.
- 3. módosítás: a keresés útján az 5.3 „Melyik héber vagy görög szót fordítja a Károli ezzel a magyar szóval?” (`szo.karoli_alakok` ★ fordított iránya, `kereses.szo`); a formája a mockupon dől el.
- 4. módosítás: az utak sorrendje ige (1.), szó (2.), vers szavanként (3., volt 6.), motívum (4., volt 3.), keresés (5., volt 4.), telefon (6., volt 5.); a kérdések és a 47 elem „Út” oszlopa ennek szerint átszámozva.
- A görög rövid jelentést (`szo.szotar@g`, a `vers.eredeti` görög fele) a terv magyarnak veszi, a fordítás után; az „angol eredeti” jelölés lekerült. ★-ot nem kapott: a rövid görög jelentés magyarul részben máshol is megvan (Biblia-Felfedező; a felmérés SZ7: „részben”); ez technikai besorolás, a ⛔ kérdésben jelzem.
- A 2.10: a Nave sorába bekerült, hogy a magyar témanevek (kb. 25 USD ×1,7) magyar pluszt adnának, mert magyarul teljes tárgymutató nincs (W6); a mérlegelés: nem kell, döntés nincs róla. A BSB indokában az „angol glossza” helyett a magyar rövid jelentés áll.
- A 3. szakasz sorsai nem változtak (26 marad, 14 kérdés, 7 nem kell); a 19. elem (szókártya) a `szo.ebben`-t is hordozza.
- Kiegészítés (az integrátortól): a szerkesztő a négy módosításra, szó szerint: „és igen. ami az erősség igy mélyen van”. A terv új 2.11 szakasza generált táblában mutatja a 22 ★ kártya koppintásszámát és alapállását. **Mért lelet:** alapállásban az alapnézeten 0 látszik, 19 egy koppintásra van, 3 csak kettőre (`lex.kivonat`, `t.bdb_karoli`, `vers.kapcsolat`). Kérdés-szinten 2 koppintásra van a 2.9, 2.10, 2.15, 4.2 és 4.3, ami az integrátor négy helyével egyezik (a régi számozásban 2.8, 2.13, 3.2, 3.3), plusz az új 2.10. A javaslat két részből áll. A) a DT-F268j-n belül: a motívum kivonata és a kapcsolatok száma a vers nézet motívumsorában, 2 koppintás helyett 1. B) az alapnézetre (ajánlás: a motívumjel a versmargón alapból be, csak a motívumos verseknél). Ez a ⛔ kérdésben külön pont, a DT-F268j megnevezésével.
- Nyitott tétel helyőrzővel: N-F268r, az angol változat olvasóterve, később; a szerkesztő: „Igen, később”. A terv 2.1-e kimondja, hogy a magyar változatra szól.

## Az adatvagyon-terv 29 lekérdezése az utakon (2026-12-06)

**Mért lelet:** a 29 olvasói lekérdezésből (`naplok/OLVASO_LEKERDEZESEK_STATIKUSAN_2026-12-01.md` A–D) **20 az olvasóban felel**, **6 a lexikonlapé**, **3-nak nincs helye** (PaRDeS négy mélység, könyv → nyíló motívumok, AI-keresés). Két lekérdezéshez új útkérdés kellett: 2.16 (hamis magyar párhuzam) és 5.6 (két Strong egy versben); a kérdések száma 43 → 45, a kártyaszámok nem változtak (63 / 69 / 2, ★ 22).

- Alap: a szerkesztő szava az integrátoron át, szó szerint: „ebben benne van az adatvagyon terv lekérdezései? mert abban az előzetes felmérésben amiből kiindultunk benne volt”, majd „Igen, előtte”, erre a kérdésre: „A jóváhagyás előtt az olvasóterv vetítse rá a 29 lekérdezést is a hat útra?”.
- A négy D-követelmény (S43) helye: D1 frázis 5.2 és 5.4; D2 tanulmány-keresés 5.2 (DT1003); D3 „Ebben a versben” 2.2; D4 AI-keresés kizárva, teendő nincs.
- A kutatói lekérdezések közül a rejtett kapcsolat, a jelentésréteg-eltolódás, az elutasított hagyomány, az LXX-lelet és a ★ lelet-lap a lexikonlapé (motívumhoz kötött ítélet); a motívum-metszet (4.1) és a két Strong egy versben (5.6) az olvasóé.
- Talált eltérés a forrásban: az A osztályt a forrás 21-nek mondja; tételesen 22, mert a vers-lap és a négy mélység két pont (`ADATVAGYON_TERV` 17. és 22.); így jön ki a 29. Javítva nem lett, a forrásnapló régi mérés; a 3b fejlécében jelölve.
- A `t.strong_parok` „nem kell” indoka frissült: a két szó együttes keresése (5.6) a kereső indexéből jön, a pár-statisztika nem kell.

## Átdolgozás a saját kereszthivatkozás-rendszer szerint (2026-12-07)

**Mért lelet:** a saját kereszthivatkozás **249 igehelyen** áll: 246 motívumhely (251 előfordulás-sor, 9 motívum) és 3 csak kapcsolati végpont (`1Pét 2:9`, `Ézs 24:10`, `Ézs 45:18`); motívumon belül 11 256 irányított hivatkozás, 86 típusos kapcsolat (mindnek funkciója és PaRDeS-szintje van, 71-nek indoklása), 4 motívumközi kapcsolat. Jónás 1-ben nincs saját hivatkozás, Jónás 2-ben a 2:3 és a 2:6. A terv: 46 kérdés, a 134 kártyából 64 kell, 68 nem kell, 2 kérdés, ★ 23.

- Alap: a 4. lépés ⛔ kérdésére a szerkesztő, 2026-12-07, az integrátoron át, szó szerint: „az nem volt világos az olvasóban, hogy nem csak a motivumot olvassuk, hanem ez egy sajár keszthivatkozás rendszer?”, majd: „dolgozza át a tervet, a motivum igehelyei kereszthivatkozás alkotnak”. A tervet átdolgozásra visszaadta (döntési lista 2.3); az átdolgozás iránya az integrátor javaslata, amelyre a szerkesztő a „dolgozza át”-tal felelt.
- Új 1. szakasz: mi a Biblialex — saját kereszthivatkozás-rendszer, mért méretekkel és proveniencia-sorral.
- A „Kereszthivatkozás” panel: elöl a saját hivatkozás (1.5: `vers.motivum`, `vers.kapcsolat`, `t.motivum_kapcsolatok`), alatta a Károli-KH és a TSK külső forrásként (új 1.8). A `vers.kapcsolat` 2 koppintásról és kikapcsolt állásból 1 koppintásra, bekapcsolva került; a 4.3 kérdés a motívum többi helyére szól.
- A `t.motivum_kapcsolatok` a „nem kell” listáról adatként a panelbe került (★); ezért 63 → 64 kell, 69 → 68 nem kell, ★ 22 → 23.
- Az alapnézet jele a saját kereszthivatkozás jele, ahol a versnek motívuma vagy kapcsolata van (DT-F268l, a DT-F268j-t pontosítja); a részlet a mockupon.
- A 3. szakasz 14 kérdés-eleme és a 3b „nincs helye” listája az ajánlás szerint dőlt el (a szerkesztő külön nem szólt): 47 elemből 36 marad, 10 nem kell, 1 (fejezetkalauz) a mockupon; a PaRDeS négy mélység szövegként a saját hivatkozás sorában (mért: az előfordulás-sorok 218 / 251-én, 86,9%, és a kapcsolat-sorok mindegyikén van szint); a könyv → nyíló motívumok a mockupon; az AI-keresés kizárva.
- Nem mért: a saját hivatkozás és a TSK átfedése; szám belőle a lapra most nem kerül.

## A KJV a „kell” közé (2026-12-07)

**Mért lelet:** 47 kérdés; a 134 kártyából **66 kell** (64 helyett), **66 nem kell** (68 helyett), 2 kérdés, ★ 23. A `biblia.kjv` és a `vers.kjv` a „nem kell” listáról az 1. út új 1.9 kérdésébe került: „Hogyan szól ez a vers a King James-fordításban, és melyik angol szó melyik eredeti szónak felel meg?” (A0 bibliaválasztó, ki; a szavankénti Strong-réteg az R2-n, ki; 1 koppintás). ★-ot nem kap, mert angol, és máshol is megvan.

- Alap: a szerkesztő, 2026-12-07, az integrátoron át, szó szerint: „tisztázzuk a licenszet a kjv kell”, erre a mondatra: „KJV-szöveg és a KJV mint választható Biblia: a licence tisztázatlan.”. Részdöntés; a 4. lépés ⛔ többi része nyitott.
- Talált hiba, javítva: a 2.9-ben a `biblia.kjv` indoka („a KJV-licenc tisztázatlan”) hamis volt. A KJV szövege közkincs és tisztázott (DT210; `adat/licencek.tsv` KJV_teljes_szoveg: `kozkincs`); a `kereskedelmi=feltetelesen` csak az Egyesült Királyságbeli nyomtatásra és behozatalra szól (a Korona szabadalmi joga). Tisztázatlan csak a szavankénti Strong-réteg (`vers.kjv`; CrossWire, GPL-jelzés; DT124/DT126, `KJV_Strongs_teljes`: tisztázatlan); az 1.9 sora ezt jelöli. Ellenőrizve a `licencek.tsv` 40. és 58. során és a `DONTESEK.md` DT124/DT126/DT210 során. A hiba oka: a tervezőtábla `biblia.kjv` kártyája a két KJV-sor licencjelét összevonja („közkincs; tisztázatlan”, kizárva a kereskedelmi és a nyilvános kiadásból), és a 2.9 a „tisztázatlan” jelet vette át; a tervezőtábla kártyája ugyanígy félrevezető (az integrátornak jelezve).
- A 35. mockup-elem (párhuzamos nézet) megjegyzése: a bibliaválasztó oszlopai között a KJV is, a BSB nélkül.
- A tervezőtábla kártyája javítva (az integrátor technikai döntése, 2026-12-07; az integrátor végezte, a szerkesztő szavára: „Do this task here”): az artifact `d5408205-4f10-48c2-9b77-f76f1cd8d8c2` `kartyak.json`-jában csak a két `licenc` mező változott, a többi 131 kártya és a két kártya többi mezője változatlan (szkripttel összevetve). `biblia.kjv`: „közkincs (DT210; kereskedelmi: feltételesen, csak az Egyesült Királyságban való nyomtatás és behozatal miatt)”, jel: feltételesen kereskedelmi, kizárás nincs; `vers.kjv`: „a Strong-réteg licence tisztázás alatt (DT124/DT126); felmérés fut”, a kizárás (kereskedelmi, nyilvános) marad. Verzió: 1796577498-70d7 → 1796627466-a866. A két kártya `kerdes` mezője és az `index.html` egyik kérdésszövege a régi állapotot kérdezi; a szerkesztő szava („a kjv kell”) megválaszolta, a szövegükhöz nem nyúltam.

## A 4. lépés jóváhagyva (2026-12-07)

**Mért lelet:** a terv mind a négy pontja jóváhagyva: 47 kérdés; a 134 kártyából 66 kell, 66 nem kell, a BSB és a Nave nem kell; ★ 23; a `lex.kivonat` 2 → 1 koppintás.

- Alap: a szerkesztő, 2026-12-07, az integrátoron át, szó szerint: „Igen, mind a négyet”, erre a kérdésre: „Jóváhagyod az olvasóterv négy pontját az ajánlás szerint?” (DT-F268n; döntési lista 2.3).
- A tervbe írt pontosítások: a „nem kell” lista adatot nem töröl, csak az olvasói utakról hagy le (2.9 eleje); az angol szótárak tartalomként megmaradnak „angol eredeti” jelöléssel, csak az angol felület útjai későbbiek (2.1).
- A tervezőtábla `biblia.kjv` és `vers.kjv` kártyájának licencjele ugyanezen az ágon szétválasztva (795a3091, artifact-verzió 1796627466-a866). Az 5. lépésről (mockup) az integrátor szól.


## 5. lépés: mockup és alulról számolás (2026-12-07)

**Mért lelet:** a mockup 4 kattintható artboarddal (két változat × telefon, asztal) kész; Jónás 1-ben a tartalmas szavak 48,7%-a közelítő. A 66 „kell” kártyából 53 kész, 12 bekötendő, 1 új; a kártyamunka 48,5 session-óra (×1,7), és vele a karcsú olvasó alulról 94–126 óra a felülről becsült 47–79 helyett.

- Modell: `claude-opus-5-5` (kért: Opus, medium); a mockupot Sonnet-alágens építette. Alap: DT-F268o (a szerkesztő: „Igen, induljon”).
- Mockup: `naplok/F268_OLVASO_TERV.md` 5.; számolás: `naplok/F268_ALULROL_SZAMOLAS_2026-12-07.md`, összefoglalója a `naplok/OLVASO_KARCSU_AJANLAS_2026-12-07.md` 5.-ben.
- A briefben adott „249 tartalmas szó” az én hibám volt (a 249 a saját hivatkozás igehelyeinek száma): Jónás 1-ben 187 tartalmas szó van; az alágens a `meres` mezőből a helyeset írta.
- Nyitott: a görgetési hossz leolvasása, a bírálat és az akadálymentességi ellenőrzés (a brief 5. lépése szerint a változatok után). ⛔ A választott változat és a kalauz sorsa a szerkesztőé; a 6–9. lépés nem indult.
