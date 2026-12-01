# A statikus olvasó újravizsgálata: újragenerálás, dinamikus felület, saját app (2026-12-01)

**Lelet:** a szerkesztő feltevése részben igaz. A sablon- vagy szerkezetváltozás az adott típus minden lapját újragenerálja (1 189 fejezet + 14 347 szó-lap, egy folyamatban becslés szerint 55–85 perc a 16 GB-os gép nehézfutás-sorában). Egy szó javítása 1 szókártyát érint, de ha a fejezetlap beágyazza a szó adatát, akkor a fejezetek mediánja 2 (p90 29, legfeljebb 926), egy 100 szavas javítócsomag pedig a 929 ószövetségi fejezetből 757-et (mért). A dinamikus web a lapok újragenerálását kiváltja (adatváltozáskor 361,5 MB-os adatbázis-feltöltés és egy gyorsítótár-ürítés kell helyette), az offline csomagokét nem. A saját app az adatfrissítést könnyíti, a sablon- és funkcióváltozást nehezíti (áruházi kiadás), és a webet nem váltja ki. Hibalehetőségben a vegyes út a legkisebb: 5 mozgó rész, egy adatjavítás 5 lépésen fut át, és a kiadás-azonosítós gyorsítótár-kulcs kizárja az elavult lapot. A statikusnál ez 8 mozgó rész és 8 lépés; az app + webnél több mint 10 mozgó rész, platformonkénti kiadással, és a két renderelő eltérésére nincs jó gépi kapu. A UniqueBible GPL-3.0-s; a fork ütközik a „kód nem nyílt” elvvel, mobilon csak kísérleti, és a szerzője az utódjához irányít. Nulláról indulva kevés órát spórolna; a modul-export viszont olcsó terjesztési csatorna lehet az ingyenes réteghez. **Ajánlás, a tanácsadó bírálata után (6. pont): a DT990 maradjon, négy szabállyal és egy közös építéskulccsal pontosítva.** Hogy a lap előre vagy az első kérésre készül, két olcsó mérés döntse el (3–5 session-óra). Az app most ne, csak ha az első iOS-offline próba megbukik; UniqueBible-fork ne. Az első változat („a DT990 módosuljon: élő web”) az 5. pontban áll; a tanácsadó megmutatta, hogy a dinamikus út ugyanazt az átalakítást kívánja, és a különbség kicsi.

**A szerkesztő kérdése szó szerint:** „összevetve az előző felmérés eredményével : érdemes ezzel küszködni statikusan? Ha jól gondolom kis változtatásnál is újra kell generálni a lapokat? Dinamikus felülettel ez kisebb gond? Saját appal ez még kevésbe gond? Vizsgáljuk ezt újra felül. Kapja meg ez eredményeket a tanácsadó is.” Kiegészítések (az integrátoron át, szó szerint): „Én azt látom - ez sok-sok hibalehetőség”; „https://github.com/eliranwong/UniqueBible/wiki - app újrahasznositás? hogy nem nulláról induljon”.

*Felülvizsgálat, az integrátor (local_7929dfd6) indította a szerkesztő kérésére. Modell: `claude-opus-5-5` (kért: Opus). Csak olvasás és három kis mérés. Kódot, adatot, döntéssort, IRANY-t nem írtam. A tanácsadó (Fable) véleménye külön fájlban: `naplok/FABLE_VALASZ_OLVASO_UJRAVIZSGALAT_2026-12-01.md`.*

*Proveniencia:*
- *M1 (kiterjedés): scope=`token_strong` (Strong → fejezet, vers), `forditasok` (`szotar='BDB'`); véletlen minta seed 20261201, 50 próba mintanagyságonként | forras=a fő checkout `pardes.db`-je (1 180 102 656 B, építés 2026-11-22), csak olvasva, repón kívüli szkript | ts=2026-12-01T09:49:23Z.*
- *M2 (adatbázis-méret tömörítve): scope=a teljes `pardes.db` | forras=`gzip -1 -c pardes.db \| wc -c` → 361 526 544 B, 14,8 s | ts=2026-12-01T09:55Z.*
- *M3 (változási gyakoriság): scope=`origin/main` first-parent, 2026-11-01…2026-11-30 | forras=`git log -- adat konkordancia`, ill. `-- eszkozok/olvaso_szerver/{sablonok,statikus,konfig}` | ts=2026-12-01.*
- *M4 (UniqueBible): scope=a `eliranwong/UniqueBible` repó metaadata, LICENSE, README, az utolsó 100 commit, a wiki (165 lap; utolsó módosítás 2025-10-23), a PyPI `uniquebible` csomag | forras=`gh api repos/eliranwong/UniqueBible…`, `git clone --depth 1 …UniqueBible.wiki.git` (repón kívül), <https://pypi.org/pypi/uniquebible/json> | ts=2026-12-01.*
- *Minden más szám a repóban már megvolt (a forrás soronként); a becslés `manual`, a projekt ×1,7-es szorzójával. A webes állítás mellett a forrás URL-je áll (2026-12-01-én keresve).*

## 0. Rövid válasz a négy kérdésre

| kérdés | válasz |
|---|---|
| Kis változtatásnál is újra kell generálni? | **Igen**, az érintett lapokat. Hogy ez hány lap, az a lapterven múlik: egy szóhoz 1 kártya, ha a fejezetlap csak hivatkozik rá; ha beágyazza, akkor egy 100 szavas javítócsomag 757 fejezetet érint (1. pont). Sablon- és CSS-változásnál a típus minden lapja érintett. Növekményes építésnél is végig kell futni a renderelőn, és a tartalom-hash dönti el, mi megy fel; függőségkövetés nélkül ez a teljes építés gépideje. |
| Dinamikus felülettel kisebb gond? | **A weblapoknál igen.** Sablonváltáskor telepítés és egy teljes ürítés kell (Cloudflare Free: percenként 5 kérés), építés nincs. Adatváltozáskor a 361,5 MB-os (gzip) adatbázis felmegy a VPS-re, utána ürítés. **Az offline csomagoknál nem kisebb gond:** a letölthető csomagot így is le kell gyártani. Az ár: a 2 GB RAM-os VPS-en hideg adatbázis-olvasás (nem mért), és 1 vCPU. |
| Saját appal még kevésbé? | **Az adatfrissítés kisebb gond** (modulonkénti SQLite-csomag, darabolt csere). **A felület változása nagyobb:** a sablon a kliensen él, tehát új app-kiadás kell, áruházi átvétellel, platformonként. Kettőzi a renderelőt, kerül 99 USD/év (Apple) + 25 USD (Google) díjba és 15% jutalékba, és a webet nem váltja ki (ingyenes Károli, kereső-láthatóság, hivatkozható linkek). |
| Érdemes statikusan küszködni? | **A küszködés nagy része nem a statikus kiszolgálásból jön, hanem a laptervből** (beágyazott adat, sütitől és paramétertől függő lap) **és a hiányzó kapukból**, és ezt a dinamikus út is megkívánja. A DT990 maradjon, négy szabállyal pontosítva. Hogy a lap előre vagy az első kérésre készül, mérés döntse el (6. pont). |

## 1. Újragenerálás: mi váltja ki, hány lapot érint, mennyi idő, mekkora feltöltés

**Lapszámok** (repó): 1 189 fejezet; 14 347 szó-lap/szókártya (8 718 H + 5 629 G; `OLVASO_LASSUSAG_MERES` 7. pont); 24 cikk-, ill. tanulmánylap; ha a vers külön lap, +31 102 (Fable: vers-lap helyett fejezet + horgony, `FABLE_VALASZ_STATIKUS_OLVASO` „A három nyitott kérdés”).

**M1, mért: egy Strong-szám hány fejezetben áll** (ennyi fejezetlap változik, ha a fejezetlap beágyazza a szó adatát, pl. a kártyafej alapjelentését):

| | Strong-szám | fejezet/Strong: medián | p90 | p99 | max |
|---|---|---|---|---|---|
| héber | 8 557 | 2 | 29 | 322 | 926 (a 929-ből) |
| görög | 5 420 | 2 | 18 | 138 | 260 (a 260-ból) |

Példák: H0430 (elohim) 586 fejezet, H3068 (JHVH) 778, G2316 (theosz) 241.

| javított szavak (véletlen, 50 próba) | érintett ószövetségi fejezet, medián (max) | érintett újszövetségi fejezet, medián (max) |
|---|---|---|
| 1 | 3 (212) | 2 (246) |
| 10 | 96,5 (565) | 58 (235) |
| 100 | **757** (894) | 251,5 (260) |
| 1 000 | 929 (929) | 260 (260) |

**A mai fejezetlap** (utólag ellenőrizve, a Fable-válasz nyomán): szavanként csak a fő Strong-számot és a párosítás biztonsági osztályát ágyazza be (`eszkozok/olvaso_szerver/sablonok/fejezet.html` 2. sor; `oldalak.py` 455. sor), szócikk-szöveget nem. Van viszont egy lexikonfüggő címkéje: „BDB magyarul: N/M” (`oldalak.py` 487., 606–620. sor). Ez minden új magyar BDB-fordításnál az összes olyan fejezetlapot átírja, amelyben a szó előfordul, tehát az M1 eloszlása ma erre az egy címkére áll. A Károli–Strong párosítás javítása (a `biz` osztály) is fejezetlapot ír. Ebből az irányból a kiterjedést nem mértem.

**Mit jelent ez:** a BDB- és Thayer-javítások kötegben jönnek (a BDB-maradék Batch-menetei; IRANY „Bevétel” sora). Ha a fejezetlap beágyazza a szó adatát, egy köteg gyakorlatilag az egész Ószövetséget újragenerálja. Ha a fejezetlap csak azonosítóval hivatkozik a szóra, és a kártya külön töredék (ezt javasolja az offline terv D2-ben is: „a blokk-jegyzék egy sora = egy töredék”), akkor 100 szó javítása 100 kártyát érint, a fejezetek nem változnak. **Ez a szabály mindhárom útnál érvényes:** az offline csomag darabjainál ugyanígy ezen múlik, hány darabot tölt le újra az olvasó (D9).

**Kiváltók** (lapszám: repó; idő és méret: becslés, ha nincs külön jelölve):

| kiváltó | érintett lapok (statikus út) | építés | feltöltés (csak a változott fájl) |
|---|---|---|---|
| egy szócikk (pl. BDB) javítása | 1 szó-lap + 0 fejezet (hivatkozó lapterv) · ill. medián 3, p90 29 fejezet (beágyazó lapterv) | csak az érintett lapok renderelése: másodpercek; **de** függőségkövetés nélkül a hash-összevetéshez teljes építés kell (lent) | 1 kártya ≈ 5,6 KB gzip (`OFFLINE` 2.2); 3 fejezet ≈ 38 KB |
| 100 szavas javítócsomag | 100 szó-lap · ill. +757 fejezet | mint fent | ≈ 0,56 MB · ill. +757 × 12,8 KB ≈ **9,7 MB** gzip |
| új vagy javított motívumcikk | 1 cikklap + a motívumot mutató fejezetek („vers → motívumok”) + a mutatólapok | másodpercek, ha a függés ismert | néhány tíz KB–néhány MB |
| sablon (pl. fejezetlap) | a típus **minden** lapja: 1 189 fejezet (15,2 MB gzip) vagy 14 347 szó-lap | **teljes**: 32–50 perc egy folyamatban a mért meleg időkből (`LASSUSAG` 7. pont; `GENERATOR_FELMERES_2` „Építési idő”), **×1,7 → 55–85 perc**; több folyamattal rövidebb, de a gép sorában egyszerre egy nehéz futás mehet, a memória nem mért | a teljes készlet ≈ 1,2 GB nyers, ≈ 0,1 GB gzip (`LASSUSAG` 7. pont: fejezet ≈100 MB, szó-lap ≈1,1 GB nyers, gzip a tizede) |
| CSS | a lap **nem** változik, ha a CSS neve állandó, és a böngésző újraellenőrzi (ma így van: `no-cache`). Ha a név tartalom-hash-t visz (`LASSUSAG` 1. hiba javasolja), **minden** HTML egy sorban változik | – · ill. teljes | 1 fájl · ill. minden lap |
| adatbázis-építés (minden útnál előfeltétel) | – | 82–84 s 895 MB-nál (`PARDES_DB_UJRAEPIT_zaras` 13. és 27. sor); az 1,18 GB-ra arányosan ≈ 2 perc (becslés) | – |

**Milyen gyakran (M3):** novemberben a mainre 179 first-parent commit írt `adat/`-ba vagy `konkordancia/`-ba, a 30 napból 21-en. Ez felső korlát: nem minden tábla jut el az olvasóig. Az olvasó sablonjait, statikus fájljait és arculatát 16 commit írta. Az újraírás alatt a sablon hetente többször változik, így a statikus úton ez a gyakori, teljes építést kívánó eset.

**Mi oldható meg növekményesen:**
- **Igen:** a feltöltés (rsync vagy hash-jegyzék szerint csak a változott fájlok); az offline csomag (darabhash, D9); a cikk és a szó javítása, ha a lapterv nem ágyaz be.
- **Csak függőségkövetéssel:** az építés maga. A generátornak ehhez lapról lapra tudnia kell, mely sorokból készült. Ez külön munka és külön hibaforrás (a kjvstudy.org-esetben az URL-lista elcsúszott; `GENERATOR_FELMERES_2` „Esettanulmány”). Fable 11-30-án ezt kifejezetten nem javasolta: a jegyzék-kulcs változására mindig teljes építés kell, majd atomi csere (`FABLE_VALASZ_STATIKUS_OLVASO` „Újraépítés adatváltozáskor”).
- **Nem:** a sablonváltozás. Az a típus minden lapját érinti, akármilyen úton építünk.

## 2. Dinamikus felület (a mai Flask/`OldalGyar` + nginx + Cloudflare)

**Amit megold:**
- **Sablonváltás:** kódtelepítés + újraindítás + egy „purge everything” (Cloudflare Free: percenként 5, legfeljebb 25 egyszerre; URL szerint másodpercenként 800 URL; [CF purge](https://developers.cloudflare.com/cache/how-to/purge-cache/)). Építési lépés nincs, a 16 GB-os gép sorát nem foglalja.
- **Adatváltozás:** adatbázis-építés (≈ 2 perc) → feltöltés a VPS-re → ürítés. **M2: a `pardes.db` gzip -1-gyel 361,5 MB**; ez 10 Mbit/s-on ≈ 4,8 perc, 50 Mbit/s-on ≈ 1 perc (számítás). Az rsync-delta az újraépített SQLite-fájlon kisebb lehet, de nem mért.
- **Igény szerinti statikus („lusta” gyorsítótár):** az nginx `proxy_cache` a legyártott lapot a VPS lemezére teszi, és a lejárt lapot akkor is kiadja, ha a Flask áll (`GENERATOR_FELMERES_2` [19]). Hosszú érvényességgel és kiadáskori ürítéssel ez ugyanazt a fájlkiszolgálást adja, mint az előgyártás, csak a lap az első kérésre készül, nem építéskor. Előmelegítő bejáróval a forró lapok előre melegíthetők. A teljes készlet (≈ 1,2 GB nyers) elfér a 20 GB-os NVMe-n.

**Amibe kerül:**
- **VPS-terhelés:** a KVM S 1 vCPU, 2 GB RAM, 20 GB NVMe (DT129). A 1,18 GB-os adatbázis a 2 GB-ba a Python-folyamat mellett csak részben fér el lap-gyorsítótárként, ezért a ritka lap hideg olvasás lesz. A mért hideg idő (0,7–14 s) WSL-vendégben, vhdx-en készült, nem valódi NVMe-n (`LASSUSAG` „Módszer”); **a VPS-en nem mért**. Ellenszer: az N230–N232 indexek (a meleg időt harmadára-felére vinnék), a lusta lemez-gyorsítótár és az előmelegítés. A melegen előállított lap 25–275 ms, ez 1 vCPU-n kb. 4–40 lap másodpercenként (számítás); a gyorsítótár mögött ez elég.
- **Hideg indulás:** a folyamat 3–10 s alatt indul, az előmelegítés kb. 10 s alatt végez (`LASSUSAG` 2. pont). Telepítéskor ennyi ideig lassú a válasz, a lemez-gyorsítótár ezt elfedi.
- **Offline:** a dinamikus szerver ezt **nem oldja meg**, de nem is rontja. Az (a) fokozat (amit megnyitott) a service workerrel a kiszolgált lapból gyorsítótárazódik. A (b) és (c) fokozat letölthető csomag (DT983), és ezt le kell gyártani: blokktöredékként ugyanazzal a renderelővel (D2; a szókártyák ≈ 80 MB gzip), vagy nyers adatként kliensoldali renderelővel (D2 alternatíva, ≈ 25 MB, de két renderelő). **A csomagépítés tehát minden webes úton ott van**, csak kiadáshoz kötött, nem minden kis változtatáshoz, és darabhash-sel csak a változott darabot tölti le az olvasó (D9).
- **Előfizetés és modulok:** a dinamikus szerveren a legtermészetesebb: a jogosultság-ellenőrzés a lapkiadás része. A fizetős lap nem kerülhet a nyilvános gyorsítótárba (`private, no-store`; DT974-sor és Fable „Fizetős blokk”). Az offline jegy (D3) ugyanaz, mint a statikus úton.
- **Ellenpélda a statikus rétegre:** a kjvstudy.org ugyanilyen felépítésű (Python, Jinja2, SQLite). Ott előbb az nginx-réteg, majd a statikus réteg is kikerült, mert a meleg app amúgy is gyors volt (`GENERATOR_FELMERES_2` „Esettanulmány”).

## 3. Saját app (asztali/mobil; natív, Electron/Tauri, PWA)

**Amit megold:**
- **Offline:** ez a legerősebb pont. Az adat az app tárhelyén él, a Safari tárhely-törlése nem érinti. A webes offline legnagyobb ismert kockázata épp ez: 7 nap interakció nélkül a szkriptből írt tár törlődhet, kivéve a főképernyős webalkalmazást (`OFFLINE` „Ami a megvalósításhoz kell”, 2.3; az élő próba még nem futott).
- **Modulok:** a modul egy letöltött SQLite-fájl vagy -darab; a frissítés adatcsomag, nem lap. Az adatbázis építése ≈ 2 perc (1. pont), a darabolt csere ugyanaz, mint a D9-ben.

**Amibe kerül:**
- **Renderelő:** az appban a lapot a kliens rakja össze, tehát kell egy második renderelő (JS-sablon), vagy előrenderelt töredéket szállít, és akkor ugyanott vagyunk, mint a statikus úton. A második renderelő ütközik az „egy renderelő” elvvel (D2 indoka: eltérő megjelenés kockázata), és a generátor egy gazdájával is: két helyen kell karbantartani a megjelenést.
- **Felületváltozás:** új app-kiadás platformonként, áruházi átvétellel. A sablonváltozás így drágább lesz, mint ma, kivéve, ha a sablont is adatként tölti le az app; ez gyakorlatilag webes réteg az appban.
- **Platformok és díjak:** az Apple fejlesztői program évi 99 USD ([Apple](https://developer.apple.com/programs/whats-included/)), a Google Play egyszeri 25 USD ([Google](https://support.google.com/googleplay/android-developer/answer/112622)). Jutalék: az Apple-nél 15% a Small Business Programban és a minősülő előfizetésekre ([Apple](https://developer.apple.com/programs/whats-included/)), a Google-nél 15% az előfizetésre ([Google](https://support.google.com/googleplay/android-developer/answer/112622)). A Google oldala 2026-06-30-tól új EGT-, brit és USA-beli díjszerkezetet ír; ennek pontos előfizetési rátáját nem tudtam kiolvasni. A Tauri 2 stabil és mobilra is fordít, de a mobilút éretlenebb, mint az asztali; méretadat csak blogokból van, ezért nem veszem át ([Tauri 2.0](https://v2.tauri.app/ja/blog/tauri-20/)).
- **Áruházon kívüli fizetés iOS-en:** a „reader app” jogosultsággal az app a saját honlapra linkelhet fiókkezelésre, de csak, ha az elsődleges funkciója magazin, újság, könyv, hang, zene vagy videó, és nincs benne alkalmazáson belüli vásárlás ([Apple reader apps](https://developer.apple.com/support/reader-apps)). **Nem tudom eldönteni**, hogy egy bibliai lexikon „könyvnek” minősül-e. Ha nem, a DT963 szerinti előfizetést és a DT964 szerinti modulvételt alkalmazáson belüli vásárlással kell kínálni, 15% jutalékkal. A D10-adapter egy új szolgáltatót (App Store) eleve elbír.
- **Web-elérés és kereső-láthatóság:** az app nem látszik a keresőben, és nem ad hivatkozható vers- vagy szólinket. A konszenzus (ingyenes Károli, stabil linkek; `ARCHITEKTURA_VELEMENY` 1.5, 1.9) miatt a web marad. **Az app tehát nem a web helyett van, hanem mellette**, és a munka a webes munkán felül jön.
- **Munka:** az app-héj és a platformfordítások, az áruházi fizetés, a kliensoldali renderelő vagy töredéknéző, a frissítési csatorna, platformonkénti aláírás és beküldés: nyersen 20–40 session-óra, **×1,7 → 34–68 óra**, a webes utak munkáján felül (becslés, `manual`; a repóban nincs rá szám).

### 3.1 A UniqueBible (UniqueBible App, UBA) újrahasznosítása vagy forkja

A szerkesztő kérdése (szó szerint): „https://github.com/eliranwong/UniqueBible/wiki - app újrahasznositás? hogy nem nulláról induljon”. A tények elsődleges forrásból (M4):

**(a) Licenc.** A repó LICENSE-fájlja: GNU GPL 3. változat; a GitHub-metaadat `GPL-3.0`, a PyPI-csomag is GPL. A GPL megengedi a pénzért terjesztést, de **a terjesztett programnak (a fork minden módosításával együtt) a forráskódját a vevőnek GPL alatt ki kell adni**, és a vevő tovább is adhatja. **Ez ütközik a projekt rögzített irányával: a kód nem nyílt, nyílt csak a saját generált adatmag** (`naplok/F175K_KJV_STRONG_jelentes.md` 86. sor: „a kód nem nyílt, csak az adat”; a 11-30-i felmérések ugyanezért jelölték kockázatnak az AGPL-es Pelicant és a GPL-es Bolls-klienst: `GENERATOR_FELMERES` 71. sor, `GENERATOR_FELMERES_2` 34. sor). Fork tehát csak irányváltással lehetséges, és az a szerkesztő döntése. A külön fájlban szállított saját modul (SQLite-adat) a program forkja nélkül zárt maradhat. Ez következtetés, nem jogi vélemény (a DT-F33j jogászi kérdéshez tartozik).

**(b) Modulformátum.** SQLite. A lexikon egy `Lexicon(Topic, Definition)` tábla, kulcsa a Strong-szám (`H…`, `G…`), az értéke HTML (wiki: „Lexicon-Database”); a biblia-, kommentár-, könyv- és kereszthivatkozás-modul is külön SQLite-fájl (wiki: „Bible-Modules”, „Reference-Book-Module”, „Custom-cross-reference-module”). **A mi adatunk átalakítással betölthető:** a BDB és a Thayer lexikonként (a Definition-be a mi renderelt kártyánk HTML-je), a Károli–Strong bibliamodulként, a motívumcikk könyv- vagy kommentármodulként. A blokk-jegyzék (mélység, jogosultság) és a motívum-kereszthivatkozás viszont a modulformátumban nem él: az UBA egy szótárcikket egy HTML-ként mutat.

**(c) Platformok, offline, karbantartottság.**
- *Platformok:* asztali Python/Qt (PySide2/6, PyQt5) Windows, macOS, Linux és ChromeOS alatt; van http-szerver mód is.
- *Mobil:* Androidon csak Termuxban, parancssorból vagy helyi http-szerverként fut (wiki: „Install-on-Android”). iOS-en az iSH-ban a wiki szerint „highly experimental”, és „runs very slow, even on an iPhone 12” (wiki: „Running-UBA-server-on-iOS”). **Áruházi mobilapp nincs.**
- *Offline:* az asztali változat teljesen offline működik.
- *Fizetés:* fizetési, előfizetési vagy modulvásárlási mechanizmusa nincs (a wikiben a „subscription”, „purchase”, „DRM”, „encrypt” szavakra nincs ilyen találat).
- *Karbantartottság:* az utolsó PyPI-kiadás 0.2.28 (2025-12-25). Az utolsó 100 commitból 2026-ban 46 jött (március–április 31); 2026 júniusa óta 4 commit, a két novemberi csak a README-t írta. A README szerint az UBA „classic petrol car”, és az olvasót az utódhoz küldi (BibleMate Desktop, Go-ban újraírva; BibleMate Web: „the true, more capable successor to UniqueBible App”). Ezt a repó 2025-ös feljegyzése is mondja (`NYITOTT_FELADATOK.md` 26. sor).

**(d) Megspórolt munka és új hibalehetőség.** A fork azt adná, ami nálunk kevés munka: az asztali offline olvasót és a modulbetöltést. Azt nem adná, ami az app-út nagy tétele és a szerkesztő fő követelménye: a mobil offline-t (iOS, Android), az áruházi és saját fizetést, a jogosultság-jegyet (D3), a blokk-jegyzék szerinti mélységet és a mi felületünket (a mockupok). Becslés: a 34–68 órás app-munkából legfeljebb 4–8 óra spórolható meg (asztali héj és modulolvasó), miközben új munka jön: Qt-csomagolás platformonként, GPL-megfelelés, a felület átírása Qt-ra vagy a beágyazott HTML-re (`manual`). Új hibalehetőségek: idegen, kifutó kódbázis, amelynek frissítéseit magunk visszük (a felső ág az utódra váltott); egy harmadik renderelő (az UBA a modulból maga rak össze HTML-t); modulkonverter mint újabb láncszem; Python-függőségek platformonként.

**Ami olcsón hasznosítható fork nélkül: modul-export.** A szabad réteg (Károli–Strong, alapszótár, nyílt kiegészítők) kiadható UBA-modulként, ahogy a régi D40 is „későbbi opcióként” említette a MyBible- és e-Sword-exportot (`FELADATOK.md` 226. sor). Ez a programhoz nem nyúl, a licenc nem érinti, a munka 3–6 óra (`manual`). Ára egy exportáló és egy kapu (a modul tartalma egyezzen a kiadással). A fizetős réteg így nem védhető, ezért csak a szabad rétegre jó. Ez terjesztési csatorna, nem az offline követelmény megoldása.

## 4. Összevetés a rögzített követelményekkel

Utak: **A** = DT990 szó szerint (a weblapok előre gyártva, nginx fájlból, élő csak az API); **B** = dinamikus web (Flask + nginx + Cloudflare), offline csomag külön; **C** = saját app (Tauri, asztali + mobil) **és** mellette web (A vagy B); **D** = vegyes, ajánlott: B + igény szerinti lemez-gyorsítótár + hivatkozó lapterv (nincs beágyazás) + darabolt offline csomag ugyanabból a renderelőből.

| követelmény | A: statikus | B: dinamikus | C: app + web | D: vegyes |
|---|---|---|---|---|
| **offline** (a legfontosabb) | csomagépítés kell; iOS-törlési kockázat | ugyanaz | **a legerősebb** (nincs Safari-törlés) | mint A/B; app-héj csak, ha az iOS-próba megbukik |
| előfizetés, modulok | API + jegy (D3) | a lapkiadásban, a legegyszerűbb | áruházi fizetés vagy reader-app kérdés, 15% | mint B |
| ingyenes Károli + alapszótár | ✔ | ✔ | ✔ (a weben) | ✔ |
| olcsó VPS (1 vCPU, 2 GB) | **a legkönnyebb** (fájlkiszolgálás) | hideg olvasás és CPU, **nem mért** | a webes rész szerint | B, a lemez-gyorsítótárral enyhítve |
| a 16 GB-os gép sora | sablonváltásonként 55–85 perc teljes építés | adatváltásonként ≈ 2 perc DB-építés | B + app-buildek | B + kiadásonkénti csomagépítés |
| egy renderelő, egy gazda | ✔ | ✔ | ✘ (második renderelő vagy töredéknéző) | ✔ |
| kis adatjavítás költsége | 1 lap… 757 fejezet, a laptervtől függően; teljes építés a hash-hez | DB-feltöltés 361,5 MB + ürítés | adatdarab | DB-feltöltés + ürítés (URL szerint); csomagdarab kiadáskor |
| sablonváltás költsége | a típus minden lapja | telepítés + teljes ürítés | app-kiadás platformonként | telepítés + teljes ürítés |
| keresőben látszik, linkelhető | ✔ | ✔ | csak a webes rész | ✔ |
| **munka (session-óra, ×1,7, `manual`)** | kiszolgálás 4–7 (Fable) + offline csomag 17–27 = **21–34** | kiszolgálás 4–7 + offline 17–27 = **21–34** | B + 34–68 = **55–100**, + 99 USD/év | **22–36** |

A kiszolgálási réteg munkája kicsi és nagyjából egyforma; a nagy tétel mindenhol a közös olvasó-újraírás, amelyet a táblázat nem számol. **Az utak a folyamatos költségben különböznek**, a kezdeti munkában alig. A statikus út minden sablonváltáskor a gép sorát foglalja; a dinamikus út adatváltáskor adatbázist tölt fel, és a VPS hideg olvasásán áll vagy bukik. Az offline csomag 17–27 órája saját becslés: az offline terv órát nem adott.

### 4.1 Hibalehetőségek útonként

A szerkesztő mondata (szó szerint): „Én azt látom - ez sok-sok hibalehetőség”. A számok a mai tervből vannak összeszámolva, nem mérésből: hány mozgó rész van, és hány lépésen fut át egy adatjavítás, mire a weben és az offline csomagban is látszik.

| | A: statikus | B: dinamikus | D: vegyes | C: app + web | UBA-fork |
|---|---|---|---|---|---|
| mozgó részek | 8: renderelő-író, URL-lista, hash-jegyzék, feltöltő, atomi csere, nginx-fájlkiszolgálás + élő tartalék (Flask, API), Cloudflare, offline csomag + service worker | 6: Flask, adatbázis a VPS-en, nginx-gyorsítótár, Cloudflare, offline csomag + service worker, DB-feltöltő | 5: mint B, de a gyorsítótár-kulcs a kiadás-azonosító, kézi nginx-ürítés nincs | a web (B vagy D) + app platformonként (3–5) + második renderelő + áruházi fizetés: **10+** | C + idegen kódbázis + Qt-csomagolás + modulkonverter + harmadik renderelő |
| lépések egy adatjavításnál | 8: DB-építés → teljes renderelés → hash-összevetés → feltöltés → atomi csere → CF-ürítés → csomagépítés → manifest | 7: DB-építés → DB-feltöltés → atomi csere + újraindítás → nginx-ürítés → CF-ürítés → csomagépítés → manifest | **5**: DB-építés → DB-feltöltés → atomi csere (új kiadás-azonosító = új gyorsítótár-kulcs) → CF-ürítés → csomag + manifest | D + az app-adatcsomag; felületváltásnál + app-kiadás × platform + áruházi átvétel | C + konverter-futás |
| lépések egy sablonváltásnál | teljes építés (55–85 perc) + a fenti feltöltés és ürítés | telepítés → újraindítás → ürítés (2–3) | telepítés → új kiadás-azonosító → ürítés (2–3) | D + app-kiadás minden platformra | C + Qt-felület |

**Ami némán romolhat el, és melyiket fogja meg gépi kapu** (kapu: ✔ van rá olcsó gépi kapu; ◐ részben; ✘ nincs, vagy csak kézi próba):

| néma hiba | A | B | D | C | kapu |
|---|---|---|---|---|---|
| **elavult lap** (régi tartalom új adat mellett) | növekményes építésnél kihagyott függés; teljes építésnél nincs | elmaradt nginx- vagy CF-ürítés | nginx-oldalon kizárva (a kulcs a kiadás); CF-ürítés elmaradhat | mint D + régi app | ✔ a lapon és a válaszfejlécben a kiadás-azonosító; a telepítés utáni füstteszt mintavétellel összeveti a várt kiadással (A, B, D). A-nál a „mindig teljes építés” zárja ki (Fable 11-30). |
| **eltérő offline és online találat** | a csomag más kiadásból épül, mint a lap | ugyanaz | ugyanaz | ugyanaz + appverzió | ✔ a csomag manifestjében és a lapon ugyanaz a kiadás-azonosító; a kliens eltérésnél jelez. ◐ a tartalmi egyezést egy minta-összevetés méri (ugyanaz a blokk online és a csomagból), az egész állományra nem. |
| **félbemaradt feltöltés** | sok ezer fájl, részben cserélve | egy nagy DB-fájl (361,5 MB) csonkán | mint B | mint D + félig letöltött csomag a készüléken | ✔ feltöltés új könyvtárba vagy fájlnévre, hash-ellenőrzés, csak utána atomi átkapcsolás; a csomagdarab sha256-tal (D9). |
| **gyorsítótár-eltérés** (CF és nginx mást ad, mint a forrás) | CF | CF + nginx | CF | CF + app helyi tára | ◐ a válaszfejléc kiadás-azonosítója CF-en át is látszik; a ritkán kért lapon csak mintavétel fogja meg. |
| **fizetős tartalom nyilvános helyen** | a statikus fájlba kerül | nyilvános gyorsítótárba kerül | ugyanaz | + az app-csomagba | ✔ a kimenetben (A) vagy a gyorsítótárazott válaszokban (B, D) a fizetős blokk-azonosítók keresése; találatnál megállás (Fable 11-30). |
| **URL-lista elcsúszása** (hiányzó vagy 404-es lap) | igen (kjvstudy-eset) | nem (nincs lista) | nem | nem | ✔ A-nál a hivatkozás-ellenőrző; B és D-ben nincs ilyen hibaosztály. |
| **appverzió-eltérés** (régi app, új adatséma) | – | – | – | igen, platformonként | ◐ a manifestben a minimális app-verzió és a sémaverzió; az áruházi frissítés késését kapu nem fogja meg. |
| **két renderelő eltér** | – | – | – | igen | ✘ csak blokkonkénti összevető teszt, és az sem teljes. |
| **kód és adatbázis verziója eltér** a szerveren | ritka (a lap kész) | igen | igen | igen | ✔ indításkor a kód a DB sémaverzióját ellenőrzi, és eltérésnél nem indul. |

**Mit jelent ez:** a „sok-sok hibalehetőség” igaz, és **útonként különböző**. A statikus út sajátja a teljes építés és az URL-lista. A dinamikusé a gyorsítótár-ürítés; ezt a kiadás-azonosítós gyorsítótár-kulcs (D) nagyrészt megszünteti. Az appé a második renderelő és a platformonkénti verzió, és erre nincs jó gépi kapu. Az offline–online eltérés **minden úton** megvan, mert a csomag minden úton külön épül; ezt a közös kiadás-azonosító kapuja fogja meg. A legkevesebb néma hiba, és a legtöbb gépi kapuval lefedhető, a D útnál marad.

## 5. Ajánlás (első változat, a tanácsadó előtt; a végleges a 6. pontban)

**A DT990 módosuljon: „statikus mag” helyett „egy renderelő, élő web igény szerinti lemez-gyorsítótárral, előre csak az offline csomag”** (D). Indok, egy mondatban: a statikus előgyártás nyeresége (a hideg első nézet) a VPS lemez-gyorsítótárával építési lépés nélkül is megvan, míg az ára (sablonváltásonként 55–85 perc teljes építés a közös gépen, és egy kötegnyi szójavításnál 757 fejezet) épp az újraírás gyakori változásainál jelentkezik; az offline csomagot viszont minden úton le kell gyártani.

Ebből a DT990-ből **marad:** a blokk-jegyzék mint adat; a fizetős blokk szerveroldali kiadása; a letisztult alapnézet; a „most ne” lista (SPA, natív app). **Változik:** a „ritkán változó tartalmat előre kell generálni” (`ARCHITEKTURA_VELEMENY` 1.1) a weblapokra nem kötelező. **Új szabály kell a laptervbe:** a fejezetlap a szó adatát nem ágyazza be, csak hivatkozik rá. A teljes előgyártás csak akkor jöjjön vissza, ha a VPS-en mért hideg idő a lemez-gyorsítótár mellett is rossz.

**A saját app most ne.** Az offline erőssége valódi, de 34–68 óra többlet, évi díj, 15% jutalék, és platformonkénti kiadás minden felületváltásnál. Ennél olcsóbb előbb megmérni azt, ami miatt kellene: az első offline próba (`OFFLINE` 1. rész vége) iOS főképernyős alkalmazáson ellenőrizze a törlést. Ha ott a csomag nem marad meg, akkor jöjjön egy vékony app-héj ugyanazzal a webes renderelővel és a meglévő csomagokkal, nem saját appként.

**A rögzített döntésekhez képest:** a DT974 sorának mondata („A statikus előgenerálás megmarad (a VPS szolgálja ki, a Cloudflare gyorsít; az offline-hoz is kell)”) az offline csomagra igaz, a weblapokra nem szükségszerű. Ennek eldöntése a szerkesztőé (irányváltás); ez a napló csak javaslat.

## 6. A tanácsadó (Fable) eltérése, és a végleges ajánlás

A teljes vélemény: `naplok/FABLE_VALASZ_OLVASO_UJRAVIZSGALAT_2026-12-01.md`. Ahol eltér, és amit ebből elfogadok:

| pont | a felülvizsgálat | a tanácsadó | állásom |
|---|---|---|---|
| irány | a DT990 módosuljon: élő web | ne írjuk át, pontosítsuk; az előre-vagy-lustán technikai kapcsoló | **elfogadom.** A D út ugyanazt az átalakítást kívánja, mint a statikus: sütifüggetlen nyilvános lap, paraméter nélküli cím, panel a kliensben (a mai `Vary: Cookie` és a `?szo=` címek miatt, `alkalmazas.py` 130., 173. sor). Ezt nem áraztam be. |
| a 757-es szám | a statikus út ára | minden útra érvényes laptervi szabály | **elfogadom**: laptervi szabály, nem az utak közti különbség |
| gyakoriság | sablonváltásonként teljes építés | teljes építés csak kiadáskor kell (C5) | **elfogadom**: a fejlesztés alatt az élő szerver fut |
| hibalehetőség | D-nél a legkevesebb (5 lépés) | a kiadás-kulcs a statikusnak is jár; a döntő, hogy a kapu a közzététel előtt a teljes kimenetet látja-e. A fizetős tartalom kiszivárgására csak a teljes bejárás ad teljes kaput. | **elfogadom.** A kiadási kapu járja be a teljes címlistát; ennek mellékterméke az előgyártás. |
| hiányzó néma hibák | – | rétegkeveredés, régi service worker új adattal, kevert darabok a készüléken, eltérő szerveres és kliensoldali keresési találat, robot által megtöltött gyorsítótár | **elfogadom**, mindet. A paraméteres címekre (478 147 vers–Strong pár, kb. 38 GB a 20 GB-os lemezen) a lusta út a mai lapokkal nem működik. |
| offline csomag | előrenderelt töredék (D2), darabhash | a darabhash sablonváltásnál nem véd: minden offline olvasó újratölti a kb. 80 MB-ot. A szókártya menjen adatként (23–25 MB), kis kliensoldali megjelenítővel és aranyminta-teszttel (+8–14 óra). | **nyitott, technikai, de az „egy renderelő” elvet érinti** (D2). A felülvizsgálatban ez a vakfolt; a döntés az offline megvalósítóé, az elv ütközését az integrátornak jelzem. |
| app | 34–68 óra; az iOS-próba az újraírással | 50–100 óra; az iOS-próba most induljon (7 nap naptári átfutás) | a becslést elfogadom. A próba indítása munka, nem az én döntésem: továbbadom. |
| VPS | hideg olvasás nem mért | ezt mérjük előbb (2–3 óra), küszöbbel: p95 < 0,5 s → lusta; 0,5–2 s → forró halmaz előre; > 2 s → a mai DT990. Kihagyott kar: külön, kisebb olvasói adatbázis. | **elfogadom** a mérést és a küszöböt |
| 5 000 lapos próbaépítés | D mellett nem kell | maradjon (1 óra): a kapu-bejárás idejét is megadja | **elfogadom** |
| UniqueBible | fork ne; modul-export lehet (3–6 óra) | fork ne; az utódokon nincs licenc; modul-export most ne, mert új nyilvános csatorna (külső közlés) | **elfogadom**: a modul-export a szerkesztő döntése, most csak feljegyzés |

**Végleges ajánlás:** a DT990 maradjon, négy szabállyal pontosítva. (1) A nyilvános lap csak a címtől és az építéskulcstól függ, sütitől nem. (2) A fejezetlap szócikk-adatot és lexikon-számlálót nem ágyaz be. (3) A szó- és verspanel a kliensben nyílik, paraméteres lapcím nincs. (4) A fizetős blokk csak az API-ból jön. Egy közös építéskulcs áll a lapban, a fejlécben, a manifestben és a service worker tárnevében; a kiadási kapu a teljes címlistát bejárja. Hogy a lapok előre vagy az első kérésre íródnak ki, az a VPS-mérés (2–3 óra) és az 5 000 lapos próba (1 óra) küszöbe szerint dől el. Indok: a szerkesztő félelme (sok újragenerálás, sok hibalehetőség) a laptervből és a kapuk hiányából jön, nem a statikus kiszolgálásból, és a dinamikus út ugyanazt az átalakítást kívánja.

## 7. Ami nincs mérve, és mi döntené el

| nyitott | mi dönti el |
|---|---|
| hideg olvasás a VPS NVMe-jén, 2 GB RAM mellett | egy mérés a VPS-en (a D/B út legnagyobb ismeretlenje) |
| a teljes statikus építés tényleges ideje és memóriája | az 5 000 lapos próbaépítés (Fable, 11-30); D mellett nem kell |
| a `pardes.db` rsync-deltája egy újraépítés után | egy építés-pár összevetése (csak a B/D feltöltési költségét érinti) |
| az offline csomag munkája (17–27 óra) | becslés, a repóban nincs rá szám |
| reader-app minősítés az Apple-nél | Apple-oldali kérdés; csak a C útnál számít |
| a Google 2026-06-30-tól érvényes díjszerkezete | a regionális díjlap pontos olvasása; csak a C útnál számít |
| hány fejezet mutat egy motívumot | a motívum-előfordulások száma; motívumonként tíz–száz fejezet a nagyságrend (nem mértem) |

## Források
- Repó: `naplok/OLVASO_ARCHITEKTURA_VELEMENY_2026-11-30.md`, `naplok/OLVASO_LASSUSAG_MERES_2026-11-30.md`, `naplok/OLVASO_STATIKUS_GENERATOR_FELMERES_2026-11-30.md` és `_2_`, `naplok/FABLE_VALASZ_STATIKUS_OLVASO_2026-11-30.md`, `naplok/OLVASO_OFFLINE_JOGOSULTSAG_TERV_2026-11-30.md` (D2, D3, D9, 2.1–2.3), `naplok/OLVASO_LEKERDEZESEK_STATIKUSAN_2026-12-01.md`, `naplok/OLVASO_FELULET_STATIKUSAN_2026-12-01.md`, `naplok/PARDES_DB_UJRAEPIT_zaras.md`, `naplok/TARHELY_ELOFIZETES_VPS_NELKUL_2026-11-30.md`, `DONTESEK.md` DT129, DT974, DT983–DT991, `IRANY.md`.
- Web (2026-12-01): Cloudflare purge-korlátok <https://developers.cloudflare.com/cache/how-to/purge-cache/>; Apple fejlesztői program és jutalék <https://developer.apple.com/programs/whats-included/>; Apple reader apps <https://developer.apple.com/support/reader-apps>; Google Play díjak <https://support.google.com/googleplay/android-developer/answer/112622>; Tauri 2.0 <https://v2.tauri.app/ja/blog/tauri-20/>.
