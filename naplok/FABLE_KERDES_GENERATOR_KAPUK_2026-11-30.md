# Kérdés a tanácsadónak (Fable): hova tehetünk kapukat a lapgenerátor javításában?

*Kelt: 2026-11-30. Címzett: Fable (külső tanácsadó). Kért válasz: kb. 40–60 sor. **Kritikus második véleményt kérünk**, nem megerősítést. A kivonat csak tényeket gyűjt forrással; értékelés és javaslat nincs benne. Hol nem találtam adatot, kiírom. A repó: `E:\Claude\Bible-Study\integrator-1130-ejjel-53e2c3` (a main frissen); „SN” = a side-session-notes mappa (`C:\Users\bases\AppData\Local\Claude-Data\claude_pzs8sxrjxfjjc\side-session-notes`).*

## 1. A generátor és a menet

- **Biblialex**: motívumlexikon; egy lap = egy motívum olvasói szócikke (`lexikon/<ID>_TUDOMANYOS.md`), generált kimenet, kézzel szerkeszteni tilos (`CLAUDE.md` „Rétegek”).
- **Régi generátor** (`lexikon_general`; kimeneti szövegcserékkel: a hibákat regex-csere fedte el, `naplok/F241_dontesek.md` D19 indok) → **új generátor** (`eszkozok/lapgen/`, 110 Python-fájl, kb. 18 400 sor kód + kb. 6 400 sor teszt; 1 022 sablonsor, 289 névtáblasor; 20 session, 156 commit, 17 független ellenőrzés; `naplok/F218_jelentes.md` „F218.13 — Zárás”, Mérőszámok).
- **218c (#241)** = az átállás az új generátorra (`IRANY.md` 1. szál, indult 2026-11-23). **Három kiadandó lap:** ISTENTISZT-001 (2. kiadás), HAMART-001, TEREMT-001. A TEREMT-001 volt a generátor próbája, és megbukott. Hátralévő: ANTROP-001 próbalap „javítás nélkül” (D40, „Csak ANTROP”), független ellenőrzés, a három kiadás (`IRANY.md` 1. szál).
- **Kiadási minimum** (szerkesztő, 2026-11-24): minden látható hiba javul a három lapon; ha egy hibafajta már előfordult, a kapuja a javítással együtt készül. **Visszaesés-kapu**: a régi laphoz mért bármely romlás megállítja a lapot (`IRANY.md` 1. szál; `eszkozok/visszaeses_kapu.py`).
- **Gazda**: egy session-vonal viszi a generátort; 2026-11-30-ig az 5. utódnál tart (SN `local_ce865397…\218c_GAZDA4_atado…`, `INTEGRATOR_ATADO_f8f7d3d3…`). A mérést és a szöveg-jóváhagyást az integrátor végzi (`IRANY.md`).

## 2. A hibák számokkal

**2.1 A TEREMT-001-bukás.** 143 tételből 112 generátorhiba; három gyökér: sablontábla szövege 53%, a közös hely hiánya 30%, nyers bemenet 17% (`IRANY.md` 1. szál). *Csak az IRANY-ban találtam így; a 143-as összes és a százalékok számítási táblája nincs a naplókban. Más bontás: a forrásmérés (D11, `naplok/F241_dontesek.md`): 66 sablon/névtábla, 11 belső mező, 14 nyers forrásszöveg, 21 generátor-összerakás, 0 próza = 112. A mérőtábla 83 „ellenőrzött” mintatételt mér (SN `local_2802426e…\218c_meres_gy1\JELENTES.md`).*

**2.2 Gyökerenként az 1. gyökér mérése** (83 ellenőrzött tétel, `naplok/F241_gyoker1_meres.md`; D30):

| mérés | megszűnt / megmaradt | forrás |
|---|---|---|
| alaplap (kiadás előtti állapot) | 1 / 82 | `JELENTES.md` (gy1) |
| 1. gyökér (#899, v2 sablontábla) | 25 / 58 | ugyanott |
| D32–D36 után | 43 / 40 | `GAZDA_atado_…_este.md` Állás |
| 3. gyökér PR1 után | 50 / 33 | D42 |
| MOTIVUM_ID (#923) után | **51 / 32** | `GAZDA4_atado` Állás |

- Gyökerenként a #899 után: 1. gyökér 45 mérhető tételből 15 szűnt, 30 maradt; 2. gyökér 8 / 13; 3. gyökér 1 / 15 (D30). A 2. gyökér (közös hely hiánya) utána **nem indult**; ma nincs róla frissebb szám (`GAZDA4_atado` Sorrend: a 3. gyökér a #820 után; a 2. gyökér a sorban nem szerepel).
- Az 1. gyökér 30 maradékának oka (`F241_gyoker1_meres.md`): (a) a szöveg a névtáblában/kódban, nem a sablontáblában 7+; (b) a v2 „marad/elvetve”-vel hagyta 20; (c) beépítési hiba 0; (d) hibás mérőminta 2–3; (e) más gyökér 1. Ebből a (b) 20: a szerkesztő/integrátor jóváhagyta 17-et, 2-t elvetett (D34).
- Korlát, kimondva a mérőben: a „megszűnt” = a minta nem talál; átfogalmazott, megmaradt hibát a mérő nem lát (`F241_gyoker1_meres.md`, JELENTES).

**2.3 Visszaesések** (az új lap a régi/kiadott laphoz képest; mindegyik külön megállító):

| visszaesés | forrás |
|---|---|
| LISTA_NEVELO 1 → 3 (a kontrollon is; a kiadott laphoz 37 → 3) | D39; `GAZDA3_atado` |
| KOLOFON: hamis BUKÁS (7), mert a v2 átnevezte a „Próza modellje” sort | `JELENTES.md` (gy1) 0. kapu |
| ATIRAS_VALT 0 → 1 FIGY | ugyanott |
| ZAROJEL 0 → 1, ANGOL_SOR 1 → 2, FORDITASRA_VAR 0 → 1 (a PR1 előtt) | `GAZDA3_atado` Állás; D42 |
| MOTIVUM_ID FIGY 1 → 2 (8. szakasz) → #923 | `GAZDA3_atado`; `GAZDA4_atado` |
| HAMART-001: MINTA 0 → 1, MI_HANG 0 → 2; ISTENTISZT-001: ANGOL_SOR 1 → 2 (a #919 előtt is) | `GAZDA4_atado` Záró lista, D45 |
| a HAMART-001 6. szakaszában két „(TEREMT-002)” belső azonosító az olvasói szövegben | `GAZDA4_atado` Záró lista (a) |

Ma: a TEREMT-001 visszaesés-kapuja a kiadott laphoz **RENDBEN** a #923-mal (`GAZDA4_atado`).

**2.4 Ismétlődő hibafajták** (tételesen):
1. Belső szó/azonosító a lapon: MINTA 91 hely az ISTENTISZT-001-en („jelölt”, „fölérendelt fogalom”; `F241_atado_F241.3.md`; D13, D15), „(TEREMT-002)”, belső tábla neve (O86), „PaRDeS-gyorsreferencia” (O9).
2. Kódérték olvasói név nélkül: „lexikai”, „közepes”, „magas · szó-szintű-gépi” (O2, O29, O37; `F241_gyoker1_meres.md`).
3. Nyers jel a szótári szövegben: `[ET]`, páratlan zárójel, „,;”, tapadás; Thayer 849/5 426, BDB 888/8 090 szócikk (D43), 1 737 érintett.
4. Angol szöveg/cím a magyar lapon: ANGOL_SOR, O68 „Regions Below the Surface of the Earth”, tanú-műcím (O106).
5. Névelő-hiba a listacellában (LISTA_NEVELO): az ismétlődő visszaesés (D39, D16 (c)).
6. Kettős név ugyanarra a fogalomra (tágabb kör / fölérendelt fogalom): D17 (2).
7. Kódba írt szöveg/küszöb (kapu-, jelölő-, jegyzetszámozás: O33; ONREF, ZAROJEL sablonsorai), a régi kapu nem látja, mert a kód szövegét adja.
8. Sablon-átnevezés kapuszövegre hat (KOLOFON hamis BUKÁS a v2 után); jelölő betűre egyezés kell (`s4.forditasra_var`, D42).
9. Görög tokenalak írásjellel (O40 „ἄβυσσον;”), adat-átvitel (kézi adatszövegek: O22, O23, O97, O106 → PR3).
10. Több BDB-útvonal egy helyen (B19, Zsolt 135:6 H8415): a generátor megáll; B46: döntésszám a kapcsolat indoklásában (D45/D46).
11. Elavult tesztelvárás: kb. 14 lapgen-elvárás a v2 szövegére; a teljes sorban 29 bukás, mind a main-en is (`GAZDA4_atado` Záró lista; D31: 4 bukás a #876/#877 után).
12. A mérce bemenetének módosítása hash-eltérést okoz másik PR-on (#904 a main-en referencia-frissítés nélkül; `GAZDA_atado_…_este.md` Akadály).
13. Helyőrző-ütközés: két ág ugyanazt a döntés-helyőrzőt használta (`INTEGRATOR_ATADO_ce865397…` Lelet; a #927 óta kapu).

**2.5 A régi hibaleltár** (F218, a régi generátor hibái): 357 tétel: magas 24, közepes 272, alacsony 61; osztályok (magas+közepes): csere/regex 77, több út 4, nyers a javított mellett 87, HAMART-ág 80, kódba írt szöveg/küszöb 27, néma hiány 6, egyéb 15 (`naplok/F218_GENERATOR_HIBALELTAR_SULYOSSAG_2026-11-13.md` „Összesítés”).

## 3. A folyamat tapasztalata

- **Tételenkénti javítás**: a bukás után tételenként indult; a szerkesztő: „ezt a folyamatot kell a leggyorsabban kiküszöbölni”; azóta gyökerenként (`IRANY.md` 1. szál). Egy tétel egy mérőmintával méri magát, ezért a javítások eredménye külön mérést kér: 5 mérés ugyanazon a lapon 2.2-ben.
- **Szöveg-jóváhagyás**: D34: 20 javaslatból 17 jóváhagyva, 27 sablonsor átírva, 8 új; D37: a jóváhagyó az integrátor; D41: 25 sor; D42: 2 szöveg; PR3: P1–P5. Minden jóváhagyás kérdés-válasz kört (integrátor ↔ gazda) és új döntésfájl-sort kér (`F241_dontesek.md` D32–D44).
- **Hash-mérce frissítése**: `naplok/F218_referencia.tsv` 212 adatsor (213 sor fejléccel); **13 commit** ér hozzá 2026-11-23 és 11-30 között (`git log -- naplok/F218_referencia.tsv`). Az utolsó körben a gazdának 14 hash-sort kellett frissítenie (`INTEGRATOR_ATADO_f8f7d3d3…`). A #904 „az akadály” a #899-nél (`GAZDA_atado_…_este.md`).
- **Újragenerálás**: egy lap generálása repón kívülre kb. 45 s (`F241_atado_F241.3.md`); a mérőépítés külön detached worktree + két kerülő szkript (B46, B19) + generálás (`GAZDA4_atado` „Mérőanyag”). Egyszerre egy lapgen-futás a gépen (`CLAUDE.md` Munkamód 7.; `gepsor.py`).
- **Tesztidő**: célzott lapgen-kör 125 teszt kb. 12 perc, teljes kör 391 teszt (`F218_jelentes.md` Mérőszámok); a teljes `futtat.py` „több mint 30 perc” (`F241_atado_F241.5.md`); a push előtti teljes kapu kb. 36 → 17 perc a cél a közös gyorsítótárral (`IRANY.md` 1–3. szál 3. pont; a mért végső érték nincs a forrásokban); a gazda a teljes push előtti kaput „harmadszor” futtatja (E18 függési kör, hash-őr; `INTEGRATOR_ATADO_f8f7d3d3…`). CI: #916 óta párhuzamos, 6:10 → 2:12 (`INTEGRATOR_ATADO_ce865397…`).
- **Session-cserék**: a gazda ma az 5. utódnál tart (3., 4. ugyanazon a napon); az integrátor a nap során legalább háromszor cserélődött (e2c29571 → ce865397 → f8f7d3d3 → új). Ok: kontextus-plafon, 150–200 ezer token (`CLAUDE.md` Munkamód 10.). Minden csere átadó jegyzetet kér (5 db a gazdához, SN).
- **Nem találtam**: a tételenkénti javítás átlagos ideje; a hash-sor-frissítés mért ideje; a jóváhagyásra várás ideje; a teljes push előtti kapu tényleges mért ideje a mai gépen.

## 4. A meglévő kapuk

| Kapu | Mit fog meg | Hol fut | Ismert vakfolt |
|---|---|---|---|
| `eszkozok/olvasoi_kapu.py` (adat/SEMA.md 3.11: kb. 38 azonosító: BELSO, MINTA, MI_HANG, ANGOL_SOR, ZAROJEL, LISTA_NEVELO, NYERS_JEL, BDB_OLVASOI …) | a kész lap látható szövegének hibái | kész lapon: `ellenoriz.py` 32. szabály (kiadott lapok, CI); a lapgen mérésben; push előtt | csak a kimenetet látja; régi laphoz nem mér; az „ANGOL_SOR” és a „MUNKASZO” hamis találatot adott a műcímekre (a #820 egyik nyitott tétele) |
| `eszkozok/visszaeses_kapu.py` (0. kapu, DT952) | az új lap kategóriánként több találat, mint a kiadott lapon | a `/kiadas` 5/b lépése; a gazda kézzel a lapgen-mérésnél; **CI-ben nem** | csak az olvasói kapu kategóriáit számolja; a fajta-térkép nélkül mér (LISTA_NEVELO, D39); az elfogadás táblasora (`adat/visszaeses_elfogadas.tsv`) |
| `eszkozok/lapgen/hash_or_kapu.py` + `regresszio.py` (hash-őr) | a mérce bemeneteinek (212 referenciasor) változása, rejtve maradása | push előtt (`push_elott.py` 1/b) és CI (`ellenorzes.yml`), ha a diff a generátort vagy a mérce bemenetét érinti | a gyökérjavítás alatt `naplok/F218_hash_szunet.tsv` 4 útvonalát nem méri; a szünet és az IRÁNY mondata eltért (lásd 5.) |
| `lapgen/regresszio.py` szakasz-diff + engedélysorok (D19) | a régi (HAMART-001) laptól eltérő sorok; okonként egy engedély | push előtt / a gazda kézzel | a régi lap hibáját őrzi, ezért a D19 óta okonkénti |
| nyersjel-kapu (`fo.nyersjel_dontes`, D43) | `[ET]`, páratlan zárójel, „,;”, tapadás a szótári szövegben | generáláskor; kiadás módban BUKÁS, munka módban figyelmeztetés | az 1 737 érintett szócikk többnyire nincs a három lapon; javítótábla (B78) kézzel |
| `lapgen/motivum_id.py` (#923) | más motívum azonosítója a lapon | generáláskor, a D43 mintájára | csak a motívum-ID mintát mér |
| `lapgen/szokincs.py` + `teszt_sablontabla.py` (D12, D17) | tiltott szakszó, második név a sablon- és névtáblában (a forrásnál) | CI (`ellenorzes.yml` K18) | csak két szólista |
| `lapgen/nevelo.py` (D16 (c)) | névelő a lista- és táblacellában a cella típusa szerint | generáláskor | az idézet/kézi próza mentes |
| GK-01, GK-05, GK-08a (`teszt_szerkezet.py`) | útvonal, motívumazonosító a kódban; `.join` a számításban | lapgen-tesztsor, push előtt | a teljes lapgen-tesztsor a CI-ben nem fut (D31) |
| GK-27 / `bemenet/jovahagyas.py` | a lap szerzői jóváhagyásának frissessége | kiadás módban | ELAVULT/NINCS_ATNEZES-t kér a szerkesztőtől |
| `eszkozok/ellenorzes/kis_kapuk.py` (K1–K6, F243) | csv, UTF-8 wrapper, `generalt_proba/` törlése, csomag, szint, döntés-idézet | CI és push előtt | csak a PR diffjét nézi, régi sértést nem |
| E26/E44-szerű számkiosztási és helyőrző kapuk (#927) | ütköző helyőrző | CI | a #927 óta; a #932 E44-e még nincs a mainen |
| Független ellenőr (`fuggetlen-ellenor` agent) | A1–A6 és brief-pontok a diffen | a menet végén, a `/elteres`-sel | friss kontextus, de saját lekérdezésre épül |

## 5. Hol csúszott át hiba, vagy nem volt kapu

1. **A hash-mérce „szünetel”** (a szerkesztő 2026-11-24: „mérci kikapcsolhatok”; 11-30: „a hosszú ellenőrzéseket kikapcsoljuk a javitás idejére”). Az `IRANY.md` állapotleírásként írta („a hash-mérce szünetel”), a kapu hat napig futott; a #915 ki is terjesztette minden mérce-bemenetre; a gazdának 14 hash-sort kellett frissítenie; a szerkesztő: „ettől a modelnek végre kellene hajtania”, „kapu kell erre nem átadó jegyzet” (`INTEGRATOR_ATADO_f8f7d3d3…` Az első és legfontosabb tanulság). A szünettábla ma 4 sort tartalmaz (`naplok/F218_hash_szunet.tsv`), a mérce 212 sort. A javítás: PR #932 (lent).
2. **A #932 (nyitott)**: `adat/kapu_modok.tsv` (1 sor: `hash_or | figyelmeztet | a 218c lezárásáig | „mérci kikapcsolhatok” | 2026-11-24`); `eszkozok/lapgen/hash_or_kapu.py` két módú (`HASH_OR_MOD`; `--mod kiadas` bukik); E44 kapu: az `IRANY.md` `kapcsoló: <név> (<mód>)` jelölője egyezik a táblával; a szünettábla megszűnik (→ `archivum/`); a visszaesés-kapu munka módban is bukik (teszt). Állapot: nyitott, „kész, ellenőrzésre vár”, CI-jelentés még nincs (`gh pr view 932`; PR-szöveg: „Mérce: kis_kapuk 0 HIBA; teszt_regresszio+teszt_szerkezet 46/47 (a Számlálók-hiba az origin/main-en is megvan)”).
3. **A kiadott laphoz mért visszaesés**: a LISTA_NEVELO 1 → 3 nem a #899-é; a kontrollon is megvan; a kapu fajta-térkép nélkül mért; a kiadott laphoz 37 → 3-at ad (D39); elfogadási sor nem került be. A fajta-térképes kapu a záró listán van (B).
4. **A KOLOFON-kapu a v2 átnevezése után** hamis BUKÁST adott (7); a #899 5d9573d2 javította (kapu mindkét nevet elfogadja, teszttel) (`JELENTES.md` gy1).
5. **A CI nem futtatja a lapgen-teszteket**: a #876/#877 óta 4 bukás a mainen (D31); 29 bukás a teljes sorban (`GAZDA4_atado`). A CI a `teszt_sablontabla`-t futtatja (K18).
6. **A #904 (F240.L8) a mérce bemenetét referencia-frissítés nélkül változtatta**: a hash-őr minden lapgen-PR-on HIBÁT adott, a #899-en is (`GAZDA_atado_…_este.md` Akadály; D38).
7. **Egyirányú adat-átvitel nyers jele**: a nyers jel (D43) 1 737 szócikket érint, a három lapon mind javítva; a kapu előtt nem volt (a D43 előtti állapotról: a mérés a B78 javításai után 1 737, `F241_dontesek.md` D43).
8. **Közös gyökér-mérő**: a mérőt nem a gazda írja; a mérési korlát (a „megszűnt” = a minta nem talál) kimondva; hamis megszűnés nincs kizárva (`JELENTES.md` gy1).
9. **A hibatípus-kapu a javítással együtt** (IRANY: „ha egy hibafajta már előfordult, a kapuja a javítással együtt készül”): a kapuk megvannak a 3. gyökérre (nyersjel, MOTIVUM_ID), az 1. gyökérre (szókincs, névtábla-identitás, névelő). A 2. gyökér (közös hely hiánya; 30%) kapuja: **nem találtam**.
10. **Saját hibák az integrátor átadóban** (`INTEGRATOR_ATADO_f8f7d3d3…` Saját hibáim): a hash-mérce szüneteltetését induláskor nem ellenőrizte; a #926-ban címsorok átírása (E-kapu fogta).

## 6. Adatok a hátralévő lépésekről

- Hátra (`GAZDA4_atado` Sorrend): #820 befejezése (B46, B19) → PR3 (P1–P5) → záró lista (visszaesés-kapu fajta-térkép; mérőminták O35, O90, O119, O101; kb. 14 elavult lapgen-teszt; szünettábla ürítése: B66, B68, B14, B16; HAMART „(TEREMT-002)” olvasói szöveg; HAMART/ISTENTISZT visszaesése tételenként) → ANTROP-001 próbalap (`generalt_proba/`, a szerkesztő olvassa) → három lap kiadása.
- Futó párhuzamos szálak: hash-or-munkamód (#932), nyersjel-bdb-thayer (F0.70; BDB 888 → 70, Thayer 849 → 14; Batch 11,05 USD a 25 USD keretből), 218c gazda (`INTEGRATOR_ATADO_f8f7d3d3…`).

## 7. Kérdések a tanácsadónak

1. Hova tegyünk új kaput, hogy a hibafajták a forrásuknál akadjanak meg, ne a lapon? Rangsorold haszon és költség szerint.
2. Melyik meglévő kapu felesleges, túl drága vagy rossz helyen van (pl. a hash-mérce)?
3. Hogyan biztosítsuk, hogy az IRÁNY-ban leírt működési mód (pl. „szünetel”) tényleg érvényesüljön? Elég-e a kapcsolótábla (#932)?
4. Van-e olyan javaslatod, amely a hátralévő lépéseket (az ANTROP-001 próbalap, három lap kiadása) gyorsítja, a visszaesés-kapu lazítása nélkül?
