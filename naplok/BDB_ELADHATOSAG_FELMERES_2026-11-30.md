# A BDB magyar fordítása mint fizetős kiadvány — eladhatósági felmérés (2026-11-30)

**Fő lelet:** a kiadványhoz **8 099 Strong-szám mind lefedett** (0 üres, 0 hiányzó fordítás; 29 902 élő sor, 6 490 419 karakter, 1 011 709 szó), de **négy akadály** áll az eladás előtt: (1) a digitális forrás (DictBDB.json) licence „tisztázatlan” a repó szerint; (2) a #878 (F240.L7: 19 → 0 rosszul feloldott könyvhivatkozás) még **nyitott**, a main-en a hiba bent van; (3) az F240.L8 (kiesett arab/etióp szavak) még nincs megmérve, a saját közelítő számlálásom legalább **79 sor / 72 Strong** (hamis, csonka olvasói szöveg); (4) a szöveg gépi fordítás (29 968 Sonnet + 30 Opus sor, 2 üres modell-mezővel), a szerzői jogi védettsége jogászi kérdés (DT116). A fix havi költség egyéni vállalkozóként (mellékállás) **13 600–37 500 Ft/hó** [becslés a repó jelentéseiből]; 4 990 Ft-os áron ez havi **3–8** eladással fedezett közvetlen értékesítésnél.

*Proveniencia: scope=BDB-eladhatóság | forras=a repó (adat/forditasok.tsv, adat/licencek.tsv, naplok/, DONTESEK.md, NYITOTT_FELADATOK.md, IRANY.md) és `gh pr view` | ts=2026-11-30 | modell=claude-sonnet-5-5. A számok szkripttel számoltak (`split('\t')`), a nyers tábla a kontextusba nem került. Új webes kutatás nem történt.*

Ez felmérés, nem megvalósítás: kiadvány nem készült, adat nem változott, külső félnek nem írtam.

---

## 1. Lefedettség és állapot

Forrás: `adat/forditasok.tsv`, `szotar=BDB` (a tábla 33 655 sora közül 30 000; a többi Thayer, TBESG, UBS stb.).

| Mérés | Érték |
|---|---|
| BDB-sor összesen | **30 000** (mind `mezo=forditas_hu`) |
| Különböző Strong-szám | **8 099** (mind H-előtagú) |
| Különböző `entry_id` | 8 100; `entry_id ≠ strong` 2 962 sorban, 934 Strongnál (homonima-szócikkek) |
| Üres `forditas_hu` | **0** sor, **0** Strong |
| Olyan Strong, amelynek csak `elavult` sora van | **0** |
| `allapot` | sonnet 29 862 · elavult 98 · kezi 21 · opus 19 |
| `modell` | claude-sonnet-5-5 29 968 · claude-opus-5-5 30 · **üres 2** |
| Maradék helyőrző (`⟦N⟧`, `{N:…}`, `???`) | 0 sor; U+FFFD (kockakarakter) 0 |

**A sor nem „jelentés-szintű”, hanem szakasz-szintű.** Az élő sorok (98 `elavult` nélkül, 29 902) felbontása: `sz<N>` szakaszsor 29 311 (7 514 Strongnál ez az egyetlen alak), `teljes` (egész szócikk egy sorban) 585 (580 Strongnál), jelentéspont-sor 6. A 98 `elavult` sor az egykor egész szócikkként fordított, később szakaszokra bontott szócikkek régi sora; ezek a kiadványba nem kerülnek (a közös összefűző, `szakasz_bemenet.strong_magyar`, a nem `elavult` sorokat fűzi: `adat/SEMA.md` 828–830. sor).

**Terjedelem:** 6 490 419 karakter, 1 011 709 szó, ebből 880 751 héber betű/jel. A legnagyobb sor a H9005 `teljes` sora (47 280 karakter), utána H1961 (25 870), H5414 (24 802).

**Minőségjelzők a táblában (nem hibák, de a kiadvány megítélését érintik):**
- Terminológia-verzió: v3 18 572 sor, v4 11 397, v1 29, üres 2. A kiadvány előtt egységesítés vagy közlés kérdése.
- `megjegyzes`-ben „bizonytalan” (terminológia-kivétel, `bizonytalan_feloldasok`): 1 094 élő sor, 391 Strong.
- Kapu-felülbírálás (DT361): 271 élő sor.
- Emberi jóváhagyású sor: 21 `kezi` (az `adat/SEMA.md` 813. sora szerint a `sonnet`/`opus` állapot „emberi jóváhagyás nélkül”). A szakmai szúrópróbák és lektori körök a repóban a lexikonlapokra vannak, a BDB-fordítás egészére nem találtam teljes lektorálást.
- `naplok/BDB_FORDITAS_sorrend.tsv` 8 073 Strongot sorol; a fordítástábla 8 099-et: 26 Strong eltérése (pl. H0127, H0430) nem vizsgált (a sorrendtábla régebbi lehet).
- `naplok/BDB_FORDITAS_hibas.tsv`: egyetlen kapuhibás szócikk (H2719), „rendezve: F38.141”.

## 2. Ismert, nyitott hibák

| Tétel | Állapot (ellenőrizve `gh pr view`-val, 2026-11-30) | Mennyit érint | Hamis olvasói tartalom? |
|---|---|---|---|
| **#821** (F240 L1–L6) | **MERGED** 2026-11-24 13:32; 4 zöld + 2 kihagyott ellenőrzés | javított: 88 hamis „hajnalcsillag”, nyelvtani szó (μου) az LXX-megfelelők közt, csonka fejléc, dupla könyvnév (`naplok/F240_jelentes.md`, `IRANY.md` 7. sor) | javítva |
| **#878** (F240.L7, `claude/f240-l7-konyvfeloldas`) | **OPEN**, CI: 3 zöld + 1 kihagyott; nincs merge-ben, az integrátornál vár | rosszul feloldott könyvhivatkozás **19 → 0** (a PR szerint 16 tétel: 17 fordítássor, 17 `forras_hash`; kapu 49: javítás előtt 27 sértés) | **igen, amíg nincs merge-ben**: hamis könyvhivatkozás a szövegben |
| **F240.L8** (kiesett arab/etióp szavak, D14) | **nincs PR, nincs mérés** a repóban (`naplok/LXXBDB_meres.md`-ben nincs L8-szakasz); az L8 az L7 után jön | saját közelítő számlálás (nyelvnév utáni árva írásjel: `arab ,` típus): **79 sor / 72 Strong**; „, , ,” mintával 43 sor; szűkebb minta 36 sor. Alsó becslés, nem a repó mérése | **igen**: pl. H8034 „etióp arab , , , ; arámi …”, H3651 „szír akkor, arab , ,” — a szó helye üres, a szöveg csonka |
| **N228** | `NYITOTT_FELADATOK.md` 1053. sor: nincs kiosztva, „ne osszuk ki”. **Tárgya a STEPBible-felmérés javaslatai** (dStrong, licenc-leltár, TFLSJ stb.); a BDB-lektor véleménye csak feljegyzésként áll benne | a lektor (Fable, 2026-11-22) javaslatai a szókártya címkéjére és a homonima-jelzésre vonatkoznak, a fordított szövegre nem | nem; az `IRANY.md` 20. sora szerint a lap változtatása „csak egy jövőbeli kiadásban” |
| Egyéb talált | `eszkozok/olvaso_szerver/bdb_vers_jelentes.py` 214. sor: `\b` helyett U+0008 karakter a hivatkozás-mintában (`naplok/F240_jelentes.md` 37–39. sor) | az olvasó vers → jelentés táblát érinti, a fordítás szövegét nem; gazdát kér | az olvasói jelentés-hozzárendelésben, nem a kiadvány szövegében |
| Egyéb talált | N-F240b: H2518 Neh 4:8, H6981 22Chr 31:4, H4673 egy jelentéspontja (a #878 leírása szerint más hibaosztály, 11-28 után) | 3 hely | igen, kis számban |
| Dagesses pe (DT228) | a `DictBDB.json`-ban nincs dagesses pe (0), a lexikonban 4 106; a javítás szabálya DT228 (a): `bdb_forras_javitas.tsv` | a héber idézetek egy része; a DT228 maga szerint „nem mérve” | **nem ellenőriztem, hogy a javítás minden sorra lefutott-e** — a héber idézetekben maradhat betűhiba |

Kettőzött könyvnév („Zsolt Zsolt”): a mai élő táblán 4 regex-találat, mind személynév+könyv („Jób Jób 1:8”, „Ámós Ámós 7:12”) — ezek helyesek, hiba nincs.

## 3. A digitális forrás licence

**Mit mond a repó (idézet nélkül, fájl szerint):**
- `adat/licencek.tsv` 7. sor (`BDB`): a mű (Brown–Driver–Briggs, 1906) a kora miatt közkincs; a digitális kiadás (eliranwong/unabridged-BDB-Hebrew-lexicon @ `6e8326c`, `DictBDB.json`, 24 726 362 bájt) README-je „Public domain document”-nek nevezi; a marvel.bible licenc-oldal ugyanezt ismétli. Külön LICENSE-fájl a forrásrepóban nincs a sor szerint, „a kiadás saját licencigénye nem idézhető ki”. A sor a státuszt egyszerre `közkincs` és „tisztázatlan”-nak írja.
- **DT-F33g** (szerkesztői döntés, 2026-10-04, `DONTESEK.md` 79. sor): a BDB közkincs, a kivétel a *műre* szól, „a digitális réteg külön feltételeit nem igazolja”; az etimológia-határok kézi fájlja projekt-adat, arra nem terjed ki.
- **F33/DT-F33c:** TISZTÁZATLAN, mert a README besorolása „a digitális kiadás készítőjétől való besorolás, nem a jogtulajdonos licencnyilatkozata”, és a formázási réteg licencét nem mondja ki.
- Szövegforrás: Tim Morton (Bible Analyzer); a hivatkozásokat Stephen Ku és társai elemezték, Eliran Wong javította és formázta (a forrásrepó README-je szerint, `licencek.tsv` 7. sor).
- `konkordancia/lexikonok_nyers/README.md` 8–26. sor: a fájlok maguk nem tartalmaznak licenc-jelzést (általános `lexikonok_nyers` sor: tisztázatlan).
- `BDB_forditas` sor (`licencek.tsv` 60. sor): a saját rész „minden jog fenntartva” (DT131); a BDB-szöveg közkincs (DT-F33g); **„Jogászi kérdés (DT116): a modell által előállított, a felhasználó által irányított fordítás szerzői jogi védelme. Leltár, nem jogi vélemény.”**

**Mi következik ebből a kiadványra:** a kiadványban a magyar szöveg a mi részünk, de benne van a BDB héber idézete és szerkezete (880 751 héber betű/jel), vagyis a digitális réteg átvétele. Közkincs mű hű átirata általában nem kap új védelmet, de ezt a repó nem döntötte el, és én sem jogi véleményt adok: a formázási/átírási réteg ügye az, amit a repó maga is nyitva hagyott.

**A tisztázás útjai:**
1. **Közvetlen megkeresés a forrás szerzőjénél** (Eliran Wong, a forrásrepó): egy mondatos írásos nyilatkozat a digitális réteg licencéről. Ez a legrövidebb út (egy levél), de **külső közlés: a szerkesztő dönt**, és a válasz kiszámíthatatlan.
2. **Jogász:** a DT116 és a DT-F33g ma is jogászi átnézésre vár; egy rövid vélemény az „átirat védelme” és a „gépi fordítás védelme” kérdésről. Költség: nincs adat a repóban.
3. **Átállás az OSHL_BDB-re** (CC BY 4.0), lásd alább — a licenc tiszta, de a szöveg nem azonos.
4. **Maradás a mai állapotnál**, a DT-F33g szerkesztői döntésén (a mű közkincs), és a kockázat vállalása; ez nem tisztázás.

**OSHL_BDB mint alternatíva** (`licencek.tsv` 50. sor; `openscriptures/HebrewLexicon @ 21c9add`, `BrownDriverBriggs.xml`, letöltve 2026-10-03):
- Licenc: CC BY 4.0, a readme szerint a BDB tényleges szövege közkincs marad, a megjelölés („Open Scriptures Hebrew Bible Project”) kötelező; külön LICENSE-fájl nincs (404). Státusz a táblában: `tisztazott`.
- **Eltérés (a repó szerint):** a forrás maga „work in progress”: 11 845 szócikkben csak **3 952 `<ref>`**, a szócikkek kb. **75%-a igehely nélküli „base” vázlat**; a readme szerint a hivatkozások és a héber szavak kitöltése folyamatban van. A teljes BDB-XML-ben (a #878 szerint, a repón kívül letöltve) csak 2 962 hivatkozás van jelölve. A repó ezért csak ellenőrző tanúnak használja (`OSHL_BDB_igehelyek.tsv`), szövegforrásnak nem.
- A fordítás `forras_hash`-ei a `DictBDB.json`-ból származtatott szövegre épülnek (DT225); egy másik forrásra váltás a hash-ek érvénytelenítését és — ha a szöveg eltér — **fizetős újrafordítást** jelentene. Hogy az OSHL szövege mennyire egyezik a DictBDB-ével, **a repóban nincs mérve**; ez a hiányzó mérés (becslés: 1–2 munkanap a kettő összevetésére).
- Ítélet nincs: az OSHL tiszta licencű, de a repó adata szerint hiányosabb; a váltás költsége mérés nélkül nem adható.

## 4. A kiadvány mérete és előállítása

| Becslés | Érték | Alap |
|---|---|---|
| Oldalszám A5, ~1 800 karakter/oldal | **kb. 3 600** | 6 490 419 karakter [becslés: az oldalkapacitás feltevés] |
| Oldalszám A4, ~3 200 karakter/oldal | **kb. 2 030** | ugyanaz |
| Nyers szöveg | kb. 7–8 MB UTF-8 (880 751 héber jel 2 bájtos) | [számítás-becslés, nem mérve] |
| EPUB | kb. 2–3 MB tömörítve | [becslés: szöveg ~3:1] |
| PDF | 10–30 MB (betűtípus-beágyazással) | [becslés, nem mérve] |

A ~3 600 oldalnyi egyetlen kötet nem kiadható egybe jól (EPUB-ban betű szerinti/Strong-tartományonkénti bontás kell, a PDF több kötet vagy kereshető egy fájl).

**Van-e renderelő?** PDF/EPUB-export **nincs** (`eszkozok/` alatt egyetlen Python-modul sem hivatkozik epub/pdf/weasyprint/reportlab/pandoc-ra; a gépen sem weasyprint, reportlab, ebooklib, sem pandoc nincs telepítve). Ami van: az olvasó-szerver szókártyája (`eszkozok/olvaso_szerver/bdb_szokartya.py`, a `blokkok.py` HTML-je, a `bdb_szelet.py` szakaszolása) és egy statikus export váza (`export.py`: egy könyv fejezet-lapjait írja, a hivatkozások szerver-abszolútak, „a teljes statikus változat külön feladat”). A héber szórend-tábla (`naplok/BDB_HEBER_SORREND_*`) a szócikkek sorrendjéhez használható. A szókártya olvasói nézet (jelentésenkénti bontás, glossza), nem könyvszerű szócikk-sorrend.

**Munkabecslés** (lépések saját becslés; a szorzó ×1,7, a szerkesztő szabálya szerint):

| Lépés | Nap (nyers) |
|---|---|
| Szócikk-összefűzés, sorrend (héber ábécé/Strong), front-matter, licenc- és forrás-oldal | 1,5 |
| HTML/XHTML-sablon, héber–magyar vegyes szedés (RTL), betűtípus | 2 |
| EPUB-csomagolás (nav, bontás), ellenőrzés e-olvasón | 1 |
| PDF-előállítás (új eszköz kell), több kötet/nyomtatási kép | 1,5 |
| Mintaolvasás, kapuk, javítókör | 1,5 |
| **Összesen** | **7,5 → ×1,7 = kb. 13 munkanap** |

Előfeltételek a fentiekhez, külön: az L7 merge (kész, csak a merge), az L8 megmérése és javítása (becslés: 2–3 nap ×1,7 = 3,4–5,1), a licenc tisztázása, a vázolt dagesses-pe ellenőrzés.

## 5. Az eladás formája

*A három jelentés (`naplok/kutatas_2026-10-27/jelentesek/`) a támogatói/előfizetői modellről szól, nem egyszeri e-könyv-eladásról; e-könyv-árra a repóban nincs adat. Az árszintek lent illusztratívak, nem forrásolt optimumok. A számok a jelentések saját [adat]/[számítás]/[becslés] címkéit viszik.*

**Jogi forma** (`Tamogatoi_es_elofizetesi_adoterhek.md` 23–38. sor, rács):
- Magánszemély: **nem alkalmas** (üzletszerű, adóköteles bevétel).
- **Egyéni vállalkozó, átalányadó, mellékállás: „a legolcsóbb B-forma”** — ügyfélkapus bejelentés, kb. 0 Ft, kb. 1 nap; könyvelés 11 900–35 000 Ft/hó; járulék csak a jövedelem után; mellékállásban évi kb. 3,52 M Ft bevételig nincs teher [adat, NAV]. Főállásban + minimumjárulék kb. 101 700–117 600 Ft/hó.
- Kft.: 3 M Ft törzstőke + ügyvéd 50–150 ezer Ft; könyvelés 25–70 ezer Ft/hó; tao 9%/KIVA 10%.
- Alapítvány/egyesület: az eladásra csak kiegészítő jelleggel (10%/15%-os korlát), nem erre való.
- **Áfa:** az alanyi mentesség határa 2026-ban 20 M Ft (2027: 22 M Ft); a 2027-re szóló választási határidő a jelentés szerint 2026. december 31. [értelmezés, nem igazolt]. Az EU-s B2C elektronikus szolgáltatásnál a 10 000 EUR-s küszöb fölött a vevő országának áfája jár. **Merchant of record** (Paddle, Lemon Squeezy): a vevő országának áfáját felszámítja (magyar vevőnél 27%), díj 5% + 50 cent [adat, összehasonlító blogok]; a projekt alanyi mentessége ezen nem segít.
- A **fő foglalkoztatási helyzet** (heti 36 óra munkaviszony vagy nyugdíj → mellékállás) dönti el, melyik oszlop érvényes: ez a szerkesztő adata, nem a repóé.

**Havi fix költség** (EV, mellékállás, alanyi mentes): a jelentés B1m sorából könyvelés + számlázó **163–450 ezer Ft/év = 13 600–37 500 Ft/hó** [becslés]; fizetési díj változó (a jelentés 2%-ot feltételez, SimplePay-sáv; Stripe: 1,5% + 85 Ft). Alapítási költség ≈ 0 Ft. Betűtípus-, tárhely-, domainköltséget ez a három jelentés nem számol [nem ellenőrzött].

**Hány eladás fedezi a fix költséget havonta** [számítás a fenti számokból; az árak illusztratívak; egész eladásra felfelé kerekítve]:

| Bruttó ár | Közvetlen eladás (2% díj, alanyi mentes, nincs áfa) — fix 13 600 / 37 500 Ft | MoR (Paddle/LS: 27% áfa + 5% + 175 Ft) — nettó/db | fix 13 600 / 37 500 Ft |
|---|---|---|---|
| 2 990 Ft | 5 / 13 db | ≈ 2 030 Ft | 7 / 19 db |
| 4 990 Ft | 3 / 8 db | ≈ 3 505 Ft | 4 / 11 db |
| 9 990 Ft | 2 / 4 db | ≈ 7 190 Ft | 2 / 6 db |

100 eladás/hó = 489 000 Ft nettó közvetlenül (4 990 Ft-os áron, 2% díj után) [számítás]. A jelentések szerint a támogatók aránya a közönség 1% alatt marad, és az árak „kis havi díj” sávja 1 000–3 000 Ft (`Tamogatoi_modell_magyar_arazasa.md` 7. és 47. szakasz); a közönség nagysága és az e-könyv konverziója a repóban **nincs mérve**, ezért havi darabszámot nem jósolok.

**Jogi korlát az értékesítési formára:** `Elofizetes_es_tamogatoi_modell.md` 49–58. sor: fizetőfal mögé csak olyan tartalom kerülhet, amelyhez a projektnek kizárólagos joga van; BY-SA-eredetű tartalom (Louw–Nida, SDBH, LSJ) zárt rétegben nem lehet. A BDB-fordítás az `BDB_forditas` sor szerint „minden jog fenntartva”, és a DT-F86c a saját fordítást kifejezetten nem engedi a freemium csomagba — tehát a jelenlegi döntések szerint a fordítás **fizetős rétegbe való**, de egy letölthető fájl nem „zárt réteg”: aki megveszi, másolatot kap; a licenc (EULA/felhasználási feltétel) és a vízjelezés a szerkesztő és a jogász kérdése. A jelentés a CC 4.0 2(a)(5)(C) pontját említi a technikai védelemről, emlékezetből idézve, nem igazolva.

---

## A szerkesztő döntései

1. **Megkeressük-e a forrás szerzőjét?** Szeretnéd, hogy írjak egy levéltervezetet Eliran Wongnak, hogy egy mondatban nyilatkozzon a digitális BDB-réteg licencéről — ez a legrövidebb út a „tisztázatlan” státusz feloldásához, de külső közlés, ezért a te döntésed.
2. **Jogász vagy a mai döntés?** A DT-F33g szerint a BDB közkincs; elfogadod-e ezt a kockázatot egy fizetős kiadványnál, vagy kérsz előbb rövid jogászi véleményt a két nyitott kérdésről (a digitális átirat védelme és a gépi fordítás védelme, DT116)?
3. **Átállunk-e az OSHL_BDB-re?** Kéred-e a mérést (1–2 nap becslés), hogy mennyiben egyezik az OSHL szövege a mai forrással — mert tiszta CC BY 4.0 licenc jár vele, de a repó szerint a forrás hiányosabb, és eltérésnél fizetős újrafordítás kellhet?
4. **Mikor merge-eljük a #878-at és indul az L8?** A kiadványhoz a hamis, csonka szövegeket ki kell javítani; engedélyezed-e, hogy az L8 (legalább 79 sor / 72 Strong) a kiadás előfeltételeként a következő szálak közé kerüljön? (Az `IRANY.md` jelenlegi sorrendje szerint ez a szerkesztő szava.)
5. **Mellékállásban vagy főállásban vagy-e?** Az egyéni vállalkozói forma költsége (járulék nélkül vagy havi 101 700–117 600 Ft minimumjárulékkal) ettől függ; ezt csak te tudod.
6. **Mit adunk el és milyen áron?** Egyetlen nagy kötetet (kb. 2 000–3 600 oldal), vagy Strong-tartományonként bontva? Milyen ársávban gondolkodsz — a fenti táblában 2 990–9 990 Ft szerepel, a repóban e-könyv-árra nincs adat?
7. **Elfogadod-e a „gépi fordítás” jelölést a kiadványon?** A 29 968 sor Sonnet-, 30 Opus-fordítás, kb. 21 sor emberi jóváhagyású; vállalod-e, hogy ezt a kiadványban kimondjuk (és a v3/v4 terminológia-eltérést is), vagy előbb lektori kört kérsz egy mintára?
8. **Indulhat-e a kiadvány-előkészítés (kb. 13 munkanap)?** Ez pénzt nem költ, de munkát igen; csak az 1–4. döntés után javaslom.
