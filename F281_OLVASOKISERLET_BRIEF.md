---
feladat: 281
cim: Kísérleti olvasófelület a Jónás 1-en: adatblokkok, lekérdezések és formák ki-be kapcsolva, a szerkesztő választásainak feljegyzésével
kod: OLVASOKISERLET
tipus: feladat
fazis: 2
munka: folyamat
modell: opus
sav: SERVER
allapot: nem_indult
alap: PR #1114 merge-e után
merce_vakfolt: a gépi kapu csak a formát méri (angol a magyar helyén, nyers kód, kitöltetlen sablonjel, üres blokk); azt, hogy egy magyar rövid jelentés vagy jelentéspont félrevezető-e (pl. H0591 „flotta”), csak a 30 szavas mintaolvasás veszi észre, a fejezet többi szavánál nem; azt pedig, hogy egy blokk valóban gazdagítja-e az oldalt, csak a szerkesztő kísérlete méri, olvasó nem
szerkeszto_szava: „világos hogy abból amink van a modellel szeretném megterveztetni a felületet” / „igen csakhogy én inkább kisérletezek magam sem tudom mivel adat blokkal gazdagodnak az oldal” / „és az adat terve lekeérdezései és a biblia appook mockupjai?” / „írd meg a kísérleti felület briefjét” (2026-12-08, chat az integrátorral és az előd integrátorral; naplok/F268_JAVITAS_2026-12-08.md)
ad: egy kattintható kísérleti felület a Jónás 1 teljes fejezetén, valós repóadattal, amelyen a szerkesztő ki-be kapcsolja az adatblokkokat, a lekérdezéseket és a megjelenítési formákat, és a felület feljegyzi, mit tartott meg; ebből készül utána a blokk-jegyzék és a hat út mockupja
kovetkezo: "Te: a kísérleti felület kipróbálása és a választások exportja; utána a blokk-jegyzék és a hat út mockupja a választásokból (külön brief)"
olvas: [naplok/F268_OLVASO_TERV.md, naplok/F268_JAVITAS_2026-12-08.md, F268_OLVASOTERV_BRIEF.md, naplok/plusz_adatblokk_2026-12-06/, naplok/PLUSZ_ADATBLOKK_FELMERES_2026-12-06.md, ADATVAGYON_TERV.md, naplok/OLVASO_LEKERDEZESEK_STATIKUSAN_2026-12-01.md, naplok/OLVASO_FELULET_STATIKUSAN_2026-12-01.md, naplok/F268_KULSO_BESOROLAS_2026-12-08/, naplok/f268_mockup/, eszkozok/olvaso_mockup/, adat/glosszak_heber_hu.tsv, adat/forditasok.tsv, konkordancia/]
ir: [eszkozok/olvaso_kiserlet/, naplok/f268_kiserlet/]
fugg: []
---

# Kísérleti olvasófelület a Jónás 1-en

*FELADATOK #281 · Modell: opus (tervez, ellenőriz), a felületet Sonnet-alágens építi · v1 · 2026.12.08 · az F268 javított menetének első része, a szerkesztő kísérleti megközelítésével*

## 1. Cél

A szerkesztő maga sem tudja előre, mely adatblokkoktól lesz gazdagabb az oldal, ezért nem papíron döntünk, hanem kísérletezünk. Egy fejezeten (Jónás 1), a repó valós adatával, minden besorolt elem ki-be kapcsolható: mit lát az olvasó (adatblokkok), mit kérdez (az adatvagyon-terv lekérdezései), és hogyan jelenik meg (a bibliaappok mintáiból vett formák). A felület feljegyzi a választásokat; a blokk-jegyzék a tartalmi feltételekkel és a hat út mockupja ezekből készül, a kísérlet után (külön brief).

A 2. fázis hibája (`naplok/F268_JAVITAS_2026-12-08.md` 2.) itt nem ismétlődhet: az adat megvolt, csak a kivonat csonka és angol volt, és renderelve senki nem nézte meg. Ezért a felület csak gépi kapun és böngészős nézésen át megy a szerkesztő elé.

## 2. Hatókör

**Benne van:**

1. **Adatkivonat a Jónás 1 teljes fejezetére** (Károli-versszámozás, minden vers), a mai táblákból, a magyar oszlopokból: Károli-szöveg, héber szöveg, szavankénti Károli–Strong pár, magyar rövid jelentés (`adat/glosszak_heber_hu.tsv`), magyar előtag-jelentések (H9001…), magyar névalakok, jelentéspont a DT1099 szabálya szerint (BDB-idézte versnél a pont, ritka egyjelentésű szónál a jelentés, máshol „rövid jelentés” címkével a rövid jelentés), és minden kártya adata, amelyhez a fejezetre van adat. A régi `naplok/f268_mockup/jonas_kivonat.py` csonkítását (151. sor, csak a 2:3 és 2:6) és az angol oszlopot nem veszi át.
2. **Három kapcsolócsoport, alapállásban a mi besorolásunk szerint:**
   - **Adatblokkok:** a 66 „kell” kártya és a 2 „kérdés” kártya (`naplok/F268_OLVASO_TERV.md` 2.8–2.10) bekapcsolható, a 12 megkülönböztető kártya (`naplok/PLUSZ_ADATBLOKK_FELMERES_2026-12-06.md`, érték 3) kiemelve; a 66 „nem kell” egy külön kapcsoló alatt.
   - **Lekérdezések:** a 21 olvasóbeli és az 1 mockupon eldőlő lekérdezés (3b) kérdésgombként, a Jónás 1-re előre kiszámolt, valós válasszal (statikus fájl, szerver nélkül); a 6 lexikonlapé és az 1 kizárt külön kapcsoló alatt. Ahol a fejezeten nincs válasz: „nincs adat ehhez a fejezethez”.
   - **Formák:** a 36 maradó mockup-elem és a fejezetkalauz (3.), és a más szoftverek F1–F21 funkciói (`naplok/OLVASO_FELULET_STATIKUSAN_2026-12-01.md` 2.) közül, amelyik egy blokk megjelenítési módja (a versben, oldalpanelen, felugró kártyán, interlineáris sorban, fülön, lenyílóban): blokkonként választható; a 10 „nem kell” elem külön kapcsoló alatt. A mintákat a Biblialex saját arculatával építjük újra, más szoftver kinézetét, nevét, ikonjait nem másoljuk.
3. **Vitatott csoport:** a három külső modell vak besorolásának eltérései (`naplok/F268_KULSO_BESOROLAS_2026-12-08/OSSZEVETES.md`, `OSSZEVETES2.md`): 19 kártya, 6 lekérdezés, 18 mockup-elem, mindegyik mellett egy sorban a mi besorolásunk és a modellek indoka.
4. **Feljegyzés:** a felület a szerkesztő minden választását (melyik blokk, kérdés, forma maradt bekapcsolva, melyik vitatott elem került be vagy ki) a böngészőben tartja, és egy „Választásaim exportja” gomb JSON-ként adja (másolható szöveg és letöltés); a session a kapott exportot a `naplok/f268_kiserlet/valasztas_<dátum>.json` fájlba commitolja.
5. **Ismert adathibák jelölve:** a `naplok/F268_JAVITAS_2026-12-08.md` 5. szakaszának hibái (H0591 „flotta”, H2088 szócikk nélkül, az ALVIL-001 üres kivonata) a felületen „ismert hiba” címkével, nem rejtve; javításuk nem ennek a briefnek a része.
6. **Asztal és telefon:** a felület mindkét szélességen használható.
7. **A héber szókártya nyelvtanilag helyes, mint a validációs íven** (a szerkesztő, 2026-12-08: „az olvasóban, de már jó lenne a kisérleti tesztben is a héber szókártyák nyelvtanilag helyesen szerepelnének, mint a validációs iven”; a pontosító kérdésre, hogy a szó részekre bontásáról van-e szó: „nincs külön részeken”; a validációs ív vizuális összevonásainak felsorolására: „írd be mind az ötöt az F281 briefbe”). Az integrátor szemmel nézett összevetése (2026-12-08, 4Móz 35:33, a P2 próbalinken és a helyi olvasón): a bontás (az írott szó és elemei, a Macula-szóazonosító szerint) a mai olvasó Vers fülének „Héber szöveg” blokkjában ugyanaz, mint az íven (az Ezsd 6:21 mind a 15 írott szaván is); eltér a 2–5. pont, az elemkártya alja (az olvasóban LXX-szó a Károli-pár helyett) és a nyelvtani sor. A validációs ív (`eszkozok/karoli_strong_validacio_sablon.html` a `claude/johd-validacio-70cc1f` ágon) **öt vizuális összevonása, mind az öt kötelező:**
   1. **Az írott szó kerete a kártyasorban** (`eszo`, sablon 545–575., CSS 77–81.): minden héber írott szó egy szürke, lekerekített keret; tetején nagyobb betűvel az egész szó, kiemelés nélkül (`eszo-egesz`, csak ha több elemű); alatta jobbról balra, szorosan az elemkártyák (`eszo-elemek`): kötőszó, elöljárószó, névelő, tő, névmási rag, mindegyik saját alakkal, kiejtéssel, Strong-számmal, magyar rövid jelentéssel (az íven itt angol áll, a kísérletben magyar: 2. 1. pont és a kapu), nyelvtani sorral és alul, szaggatott vonal alatt a Károli-párral (ahol nincs: „szokás szerint nincs bekötve”, ill. „—”). Az egyelemű szónak is kerete van, felső sor nélkül. A csoportosítás a Macula szóazonosítója, ennek híján a tartalék szabály (TAHOT-token és Macula-sor illesztése: `eszkozok/karoli_strong_validacio_minta.py` 161–200.; a main-en ugyanez: `szocsoport.heber_csoport`).
   2. **A héber folyószöveg a kártyák fölött** (sablon 524–540., `fszo`): a vers egy sorban, rendes héber szövegként; egy írott szó elemei szóköz nélkül, a szavak között szóköz; minden elem külön rámutatható, és ha egy elem kigyullad, az egész írott szó háttere színeződik (`kapcs-szo`); a vizsgált szó egész írott szava sárga hátterű (`cel-szo`).
   3. **A párok összevonva:** a héber elemkártya alján az ugyanahhoz az elemhez tartozó több Károli-szó vesszővel együtt („meg, fertőztessétek”, „a, melyben”); a magyar soron (Károli mondata kártyákon, minden szó alatt a párosított eredeti szó és Strong-száma) a két Strong-számú eredeti szó egy szóként („οὐκέτι G2089+G3756”).
   4. **A kiemelés összevonva** (sablon 423–447., `kapcs_jelol`, `kifejezes`): rámutatásra a kártya párja a másik sorban kigyullad, a pár párjaival együtt két lépésig, így egy többszavas megfelelés minden tagja egyszerre villan fel mindkét oldalon („nincs többé” ↔ οὐκέτι, „a miképen” ↔ כַּאֲשֶׁר); kattintás rögzíti, újabb kattintás oldja. A kísérletben a kattintás nem válasz (az íven a „pár nélküli” tételeknél az).
   5. **A nyelvtani sor összevonva:** a törzs és az alak egy kifejezés („hifil imperfectum”), a személy, a szám és a nem egy jel („T/2 hn.”), a nem, a szám és az állapot egy sor („hn./nn. e.sz. abszolút”); a szabály szófajonkénti mondatminta, nem címkék vesszős sora (lent).

   **Az elem nyelvtani sora** (5. pont) nem a mai olvasó `morf_dekodol`-ja (`eszkozok/olvaso_szerver/blokkok.py`, az `adat/morf_kulcs_heber.tsv` címkéinek egymás mellé tett sora: „toldalék, névmási”, „főnév, köznév”, „elöljáró”, ékezet nélküli törzsnév), hanem a JOHD-validációs ív fordítója: `eszkozok/karoli_strong_morf.py` `heber(kod, arami_vers(vers))` (a `claude/johd-validacio-70cc1f` ágon, #762; pl. `Vqp3ms` → „ige, qal perfectum, E/3 hn.”, `Sp3ms` → „névmási rag, E/3 hn.”), a kód a `konkordancia/Macula_heber_*.tsv` `morf` oszlopából, ahogy a `karoli_strong_validacio_minta.py` 591–598. sora. A modult a session változatlanul hozza át a main-re a saját PR-jában (`git checkout origin/claude/johd-validacio-70cc1f -- eszkozok/karoli_strong_morf.py`); a #762 később ugyanazt a fájlt hozza. A main Károli–Strong adatához nem nyúl.

   **A mai olvasó két eleme kapcsolhatóan** (a szerkesztő, 2026-12-08, az ajánlásra, hogy az alapkártya a validációs ívé legyen, a mai olvasó két értékes eleme pedig kapcsolható blokk: „Igen, kapcsolhatón”): (a) **az elem görög LXX-megfelelője** (a mai olvasó csempéjének `.lx` sora, `eszkozok/olvaso_szerver/blokkok.py` `_r_heber_csempe`, a Macula `lxx`/`lxx_strong` mezője), és (b) **a szó-lap link** (a mai olvasó szó-lapjára mutat: `/<könyv>/<fejezet>/<vers>?szo=<Strong>&ful=szo`; a kísérleti felület szerver nélküli, ezért a link csak futó helyi olvasóval nyílik, és ezt a felület a link mellett jelzi). Mindkettő az „Adatblokkok” kapcsolócsoportban, alapállásban kikapcsolva; bekapcsolva a Károli-pár alatt áll, annak helyét nem foglalja el, és a nyelvtani elemnél (névelő, elöljárószó stb.) a szó-lap link elmarad, mint a mai olvasóban.

**Nincs benne:** a blokk-jegyzék tartalmi feltételekkel és a hat út mockupja (a kísérlet után, külön brief); a Máté 12 Thayer-kirakat, az angol változat és a statikus olvasó mérése (D2–D4, a második részben); a végleges elrendezés (A vagy B) döntése; az olvasó-szerver (`eszkozok/olvaso_szerver/`) módosítása; adattábla javítása (a talált hiba a `MUNKAMENET.md` „Talált hiba” szerint megy tovább); a „nem kell” besorolások újranyitása papíron (csak a kapcsoló alatt, kísérletként).

## 3. Lépések (⛔ a kötelező megállások)

1. Modell-ellenőrzés (`CLAUDE.md`). A `naplok/F241_IRANYITAS.md` az `origin/main`-ből.
2. **Kivonat:** `eszkozok/olvaso_kiserlet/kivonat.py` a Jónás 1-re, kimenet `naplok/f268_kiserlet/adat.json` (proveniencia-sorral: scope, forrás, ts); a lekérdezések előre kiszámolt válaszai ugyanide. Az igehely-formátum a `konkordancia/Konyv_normalizalo_tabla.tsv` szerint normalizálva.
3. **Gépi kapu** (`eszkozok/olvaso_kiserlet/kapu.py`), számot ad, bukásnál a felület nem megy tovább: a magyar mezőben nem az angol forrás szövege áll (összevetés a glossza-tábla angol oszlopával); a jelentéspont-mezőben nincs nyelvtani szakszó (Qal, perfectum, participium, consecutivum); a fejezet minden versének van szóadata; minden szónak van magyar rövid jelentése vagy nyelvtani szerepe; a nevek magyar alakban; nincs kitöltetlen sablonjel (`{{`, `}}`); üres blokk helyett „nincs adat”; a héber nyelvtani sorban nincs nyers kód, angol szó (pl. „noun”) és „[x?]”, és minden héber elemé a `karoli_strong_morf.heber()` kimenete; minden több elemből álló írott szó elemei külön kártyán állnak, az egész szó fölöttük, egy keretben; minden elemkártyán van Károli-pár sor; a folyószöveg írott szavai száma egyezik a kártyasor kereteinek számával (2. 7. pont 1–3.; a 4. pontot a böngészős nézés próbálja ki; szám: a fejezet többelemű szavai és ebből a bontva megjelenők). A kapu tesztje az `eszkozok/teszt_*.py` mintájára, a `push_elott.py` listájában.
4. **A felület** (`eszkozok/olvaso_kiserlet/epit.py` + sablon, kimenet `naplok/f268_kiserlet/kiserlet.html`, `# GENERÁLT` fejléccel): Sonnet-alágens építi, az Opus-session ellenőrzi. Egy önálló HTML-fájl, szerver nélkül megnyitható.
5. **Mintaolvasás:** friss, a tervet nem ismerő alágens 30 véletlen szót összevet a BDB-vel, és jelöli a félrevezető jelentést; a lelet a felületen „ismert hiba” címkét kap, és a jelentésbe kerül.
6. **Böngészős nézés:** a felület megnyitva asztalon és telefonon (a beépített böngésző `resize_window`-jával); minden kapcsolócsoport legalább egyszer végigkapcsolva; a héber kártyák öt összevonása (2. 7. pont) a validációs ívvel összevetve egy többelemű és egy többszavas megfelelésű versen, a rámutatásos párkiemelés mindkét irányban kipróbálva; betöltött-e az adat, nincs-e sablonjel; képernyőkép asztalról és telefonról a jelentésbe. A bírálat és az akadálymentesség (`design:design-critique`, `design:accessibility-review`) egy rövid körben, a leletek a jelentésbe.
7. ⛔ **A szerkesztő elé, az integrátoron át:** a felület elérése (a helyi fájl útja, és privát artifactként közzétéve, ha a szerkesztő úgy kéri), a kapu száma, a mintaolvasás és a nézés lelete, egy bekezdés arról, hogyan kell kísérletezni rajta. Itt a session megáll.
8. A szerkesztő exportja után: a JSON commitolva, a jelentés zárása, PR. Merge az integrátoré.

Becslés (nem mérés): a kivonat és a lekérdezések előre számolása kb. 1–1,5 session-óra; a kapu kb. 0,5; a felület és a formák kb. 1–1,5; a mintaolvasás és a nézés kb. 0,5. Összesen kb. 2,5–3,5 session-óra, egy session.

## 4. Elfogadási feltételek

- A Jónás 1 minden verse megjelenik a Károli-szöveggel és szóadattal; a kapu 0 bukással fut, a száma a jelentésben.
- Mindhárom kapcsolócsoport és a vitatott csoport minden eleme kapcsolható, és bekapcsolva valós repóadatot vagy kiírt „nincs adat”-ot mutat; helykitöltő vagy kitalált szöveg nincs.
- A magyar helyén nem áll angol szöveg; ahol a forrás csak angol (pl. az angol szótárak), ott „angol eredeti” jelölés áll (DT991).
- A felületet a session renderelve, asztalon és telefonon megnézte; a képernyőképek a jelentésben.
- Az export JSON a választásokat elemenként adja (azonosító, csoport, be/ki, forma), és visszatölthető.
- Az ismert adathibák jelölve, nem rejtve.

## 5. Döntésnapló

- 2026-12-08: a szerkesztő kísérleti megközelítése (`szerkeszto_szava`) a 2. fázis javított menetének sorrendjét megfordítja: a blokk-jegyzék a kísérlet után készül, a választásokból. A kirakat (D2), az angol változat (D3) és a statikus olvasó mérése (D4) a második rész.
- 2026-12-08: a felületen a lekérdezések és a mockup-elemek is szerepelnek (a szerkesztő: „és az adat terve lekeérdezései és a biblia appook mockupjai?”).
- 2026-12-08: a három külső modell vak besorolásának eltérései vitatott csoportként kerülnek a felületre, papíron nem döntjük el őket (`naplok/F268_KULSO_BESOROLAS_2026-12-08/`).
