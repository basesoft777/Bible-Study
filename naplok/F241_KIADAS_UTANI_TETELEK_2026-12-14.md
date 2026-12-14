# F241 — a kiadás utánra halasztott tételek: felmérés és besorolás (2026-12-14)

**Mért lelet:** 11 tétel (a–k) kerül a kiadás utánra; 9 mező/tétel; a hat küszöbös lapra (`adat/lap_kuszob.tsv`: HAMART-001, ISTENTISZT-001, TEREMT-001, ALVIL-001, ANTROP-001, TEREMT-002) a tételek mért olvasói hatása a jelentések szerint nincs, ahol a lapszintű mérés hiányzik, a mező „nem mérve”. Összeállítás: a hivatkozott jelentésekből, új mérés nélkül | scope=a lent nevezett jelentések | forras=a jelentésfájlok és `adat/hibaokok.tsv` | ts=2026-12-14.

**Alap** (a szerkesztő, 2026-12-14, szó szerint): „Ez nem azt jelenti nem javítjuk, de mivel nem érinti a küszöbös lapokat a kiadás utánra halasztjuk. De legyen minden felmérve besorolva. Ne kelljen ezeket újra betájolna és rátanulni. Lehet a generátor felkommentezése is hasznos lenne.”

**Mérce és besorolás.** A kiadás-első mérce a hat küszöbös lap látható hibamentessége (a szerkesztő: „nem ezt irtam! a küszöbös lapok a mérce”). A tételek ezen kívül esnek, ezért halasztottak, nem elvetettek. Minden tétel: nyitott, javítandó (kivéve f, ötlet, és k, jóváhagyott munka). Helyőrzők: `N-F241ka` … `N-F241kk` (`nyitott/uj/claude-f241-kiadas-utani-tetelek.md`).

A „nem mérve” = a jelentésben nincs szám; ide semmi nem került kitalálva. A „#1243” a `claude/f241-hu-illeszt-szemelyjel` ág; a két D20-felmérés a mainen még nincs, olvasás: `git show origin/claude/f241-hu-illeszt-szemelyjel:<út>`.

## a) HEBER-SORREND-MAGYAR-ATRENDEZ
- **ok-azonosító:** `HEBER-SORREND-MAGYAR-ATRENDEZ` (a #1243-on; a mainen a `hibaokok.tsv`-ben még nincs).
- **mi a hiba:** a BDB-kártya magyar szövegében a héber szavak sorrendje a forrásé marad, mert a megjelenítési csere nem talál: az olvasó fordított sorrendű héber szópárt lát. 16 829 javított `heber_sorrend` sorból 64-nél nem jut el a javítás a magyar szövegig.
- **mért kiterjedés:** 49 nyitott (48 átrendezett + 1 lánc: H5769/14), plusz 15 beágyazott (szándékos kihagyás, nem hiba). 4 sor C1-vezérlő karakter miatt: H0637/8, H1980/17, H8034/5, H9000/5. Példák az átrendezettekre: H0637/8, H0702/6, H0784/4, H1980/17. A H7655 sz4 nem hiba (a megjelenítés cserél).
- **érinti-e a küszöbös lapokat:** a felmérés szerint a három kiadott lapon (TEREMT-001, HAMART-001, ISTENTISZT-001) az érintett héber futam nem áll (H8034 és H1696 Strongja az ISTENTISZT-001-é, a futam nem). ALVIL-001, ANTROP-001, TEREMT-002: nem mérve (lapszinten). A D31-mérés Strong-szinten a H8034-et felső határként jelölte; lapszintű igazolás nincs.
- **gyökérok helye:** `eszkozok/bdb_rovidites.py:326` (`_sorrend_csere`); hívók: `eszkozok/lapgen/bemenet/kartya.py:363`, `eszkozok/olvaso_szerver/blokkok.py:987, 1006`, `lexikon_general.py:4657`.
- **javítási terv:** (1) a 4 C1-sor: a `_sorrend_csere` figyelmen kívül hagyja a C1-vezérlő karaktert (kód); (2) H5769: az egymásba érő két párt (`ע עד` → `עד ע`, `ע ׳חק` → `חק ע׳`) együtt, nem egymás után cserélni; (3) a maradék ~44 sor: soronkénti kézi döntés (a fordítás átrendezte vagy szétírta a futamot).
- **mérce/számláló:** `python eszkozok/hibaok_szamlalo.py --ok heber_sorrend_magyar_atrendez`: 49 → 0 (a 15 beágyazott külön sorban marad, nem hiba).
- **döntés-hivatkozás:** DT445 (a javítótábla a forrás alakját rögzíti, a megjelenítés cserél; a kód `bdb_rovidites.py:80` kommentje szerint N-F131y); a kör halasztása: az orkesztrátor, 2026-12-14 (soronkénti eldöntés).
- **forrás:** `naplok/F241_D20_HEBER_SORREND_magyar_felmeres_2026-12-14.md`; `naplok/F241_D20_HU_ILLESZT_SZEMELYJEL_megallapitas_2026-12-14.md` (mindkettő a #1243 ágán).

## b) BDB-GLOSSZA-ELSO-ALANY — folyamatban
- **ok-azonosító:** `BDB-GLOSSZA-ELSO-ALANY` (a `hibaokok.tsv`-ben a mainen nincs sor; a pontcím-utód 2 vezeti).
- **mi a hiba:** a kártya magyar glosszája a BDB-pont első tagmondatából jön, és ha az „-ról/-ről” alakú első alany (egy példa vagy leírás tárgya), az olvasó a szó jelentése helyett az alanyt látja.
- **mért kiterjedés:** 118 egység a fő `bdb_olvasoi_glossza` ágon; a lista újragenerálás alatt (pontcím-utód 2), a végleges szám változhat. Strong-lista: nem mérve.
- **érinti-e a küszöbös lapokat:** a küszöbös lapokra mérés folyamatban.
- **gyökérok helye:** nem mérve (a `bdb_olvasoi_glossza` ág glosszaválasztása; fájl:sor a pontcím-utód 2 jelentésében lesz).
- **javítási terv:** nem mérve (a lista után; az elv: az okot javítjuk, nem a lapot, a szerkesztő: „ugye nem a lapot igazitjuk? hanem az okot javitjuk.”).
- **mérce/számláló:** nem mérve (a 118 egység 0-ra; a számláló a pontcím-utód 2 kimenete).
- **döntés-hivatkozás:** nem mérve (nincs önálló döntés; a D31-ben rögzített elv).
- **forrás:** a pontcím-utód 2 jelentése (még nincs `naplok/` fájl); a szám a gazda szóbeli átadása.

## c) sece_homonim halasztott része
- **ok-azonosító:** `sece_homonim` (a `hibaokok.tsv`-ben: előtte 82, utána 1; a DT1207 szerint a G0639|H6565 egy számolt hiba).
- **mi a hiba:** egy görög szó héber megfelelőjének szótári kártyáján a homonim héber szónak (közös betűalak, külön jelentés) rossz alsora kerül, így az olvasó másik jelentést lát. A halasztott maradék:
  1. H7451-párok: G0092 és G0093 `nem_eldontheto` marad, G2556 `nem_hiba`;
  2. H2416 két B81-sora: G2342|H2416 → H2416C és G2934|H2416 → H2416C (DT1176: független ellenőrzéssel);
  3. a számláló „animal”-glosszájának jelöltválasztási hibája;
  4. a `nev`-ág bővítése (H0953B-típus, „X of Y” alakú TBESH-névjelentés);
  5. G0639|H6565: a számolt hiba javítása (Ézs 24:19, Hithpolel, a H6565B „to split” szócikkében áll; TBESH:8945).
- **mért kiterjedés:** 1 számolt hiba, 17 név szerint nyitott; a szűrt mérés: VALÓDI 4 / ÁLPOZITÍV 0 / NEM ELDÖNTHETŐ 5, pontosság 1,00 (n=9, kis minta); az előző mérés 3/6 = 0,50 (n=11), 4/6 = 0,67 a három nem_hiba-jelölt után. Megfigyelés: a G1404, G1587, G2342 az ítélettáblán `nem_eldontheto`, a mérés VALÓDI.
- **érinti-e a küszöbös lapokat:** a jelentés szerint olvasói hatás a küszöbös lapokon nincs (H7451: HAMART-001; H2416: ANTROP-001). A D31 Strong-szintű felső határmérése a H7451-et jelölte; lapszintű mérés: nem mérve.
- **gyökérok helye:** `eszkozok/hibaok_szamlalo.py:572-590` (`tbesh_alsorok`, `nev`-ág); az „animal”-glossza: nem mérve (fájl:sor); ítélettábla `adat/sece_homonim_itelet.tsv`.
- **javítási terv:** egyetlen záró kör, majd egyetlen újramérés; a 0,8 alatt maradóra „elfogadott pontosság” sor; a B81-sorok független ellenőrzéssel.
- **mérce/számláló:** `python eszkozok/hibaok_szamlalo.py --ok sece_homonim`: mai 1 hiba + 17 név szerint nyitott; mérce: pontosság ≥ 0,8 vagy elfogadott pontosság sor.
- **döntés-hivatkozás:** DT1176, DT1207; halasztás: az orkesztrátor, 2026-12-14.
- **forrás:** `naplok/F241_K54_ujrameres_1_jelentes.md`, `naplok/F241_K54_rendezes_jelentes.md`.

## d) SECE-HEBER-BETUCSERE
- **ok-azonosító:** `SECE-HEBER-BETUCSERE` (nyitott; a mért találat 338, ebből 226 `nem_eldontheto`).
- **mi a hiba:** a SECE görög–héber megfeleltetésben a héber szó egy betűben tér el attól a szótól, amelyhez a Macula a görög szót illeszti (κατάρα: עָלָה az אָלָה helyett); az olvasó a szótári háttérben téves héber szót lát.
- **mért kiterjedés:** pontosság 0,36 (n=20 a 226-ból; seed 241): VALÓDI 4, ÁLPOZITÍV 7, NEM ELDÖNTHETŐ 9. A 4 VALÓDI javítás a `sece_javitas.tsv`-be: G0455 קרא→קרע, G5166 ערה→ארה, G0880 עלם→אלם, G3474 שכל→סכל. 3 szűkítés: névmási toldalék a Macula-oldalon; azonos Strong (írásváltozat); szótő-azonos listaelem (a lista más alakban már tartalmazza). 226 `nem_eldontheto`. A 2026-12-11-i 796 jelölt nem igazolt hiba, forrás-összehasonlítási rés (10/796 minta).
- **érinti-e a küszöbös lapokat:** nem (Strong-szintű mérés, 0). A négy mérőmotívum közül csak a HAMART metszi (G5351, G5356); a lapszintű olvasói hatás: nem mérve.
- **gyökérok helye:** számláló `eszkozok/folt_szamlalo.py --ok SECE-HEBER-BETUCSERE`; a javítás adat (`sece_javitas.tsv`); fájl:sor: nem mérve.
- **javítási terv:** a 3 szűkítés a számlálóba, a 4 VALÓDI javítás a `sece_javitas.tsv`-be, majd egyetlen újramérés; a 226 nem eldönthető független szótári tanúval vagy marad.
- **mérce/számláló:** `python eszkozok/folt_szamlalo.py --ok SECE-HEBER-BETUCSERE`; mérce pontosság ≥ 0,8 vagy elfogadott pontosság sor.
- **döntés-hivatkozás:** nincs önálló; a halasztás az orkesztrátoré, 2026-12-14 (a K54-döntések: D28).
- **forrás:** `naplok/F241_K54_ujrameres_1_jelentes.md`, `naplok/F241_D20_SECE_HEBER_BETUCSERE_mintaveteles_megallapitas_2026-12-11.md`.

## e) K54-kapu bukó módra váltása és az „elfogadott pontosság” sorok
- **ok-azonosító:** nincs ok (folyamattétel; a K54 kapu: `eszkozok/szamlalo_pontossag.py`).
- **mi a hiba:** a kapu ma figyelmeztető módban fut, ezért a 0,8 alatti számláló nem akadályoz semmit; a pontatlan számláló félrevezetheti a javítót.
- **mért kiterjedés:** a 25 okból bukó módban ma 5-ön lenne HIBA (SECE-HEBER-BETUCSERE 0,36, KAROLI-SZOTARI-ALAK, pontcim 0,67, gondolatjel_nem_jelentes, VERSSZAM-ELIRAS-IDEZET), 1-en figyelmeztetés, 19-en jelzés (a #1244-kor 9 volt).
- **érinti-e a küszöbös lapokat:** nem (kapu, nem lap).
- **gyökérok helye:** `eszkozok/szamlalo_pontossag.py` (`--allapot`).
- **javítási terv:** a szerkesztő: „ne legyen belőle végtelen történet. valószinű ez nem lesz null hibás”: okonként egy záró kör + egy újramérés; ami utána 0,8 alatt marad, „elfogadott pontosság” sorral zárul; ezután a kapu bukó módra vált.
- **mérce/számláló:** `python eszkozok/szamlalo_pontossag.py --allapot`: a HIBA-sorok 5 → 0 (javítással vagy elfogadott pontosság sorral).
- **döntés-hivatkozás:** D28 (a K54 kapu-döntései); a D31-ben a „nem végtelen történet” elv.
- **forrás:** `naplok/F241_K54_ujrameres_1_jelentes.md`, `naplok/F241_K54_rendezes_jelentes.md`.

## f) A 4.1 héber glossza tokenenkénti alsor-választása (ÖTLET, nem hiba)
- **ok-azonosító:** nincs (nem hiba: a lap a többértelműséget jelzi).
- **mi a hiba:** nem hiba. A 4.1-ben a héber szó glosszája Strongonként egy (a TAHOT-többség szerint), ezért a több jelentésű szónál a token saját jelentése nem látszik.
- **mért kiterjedés:** valódi haszon a H7451, H2416, H0127 szavaknál (a küszöbös lapokon); teljes Strong-lista: nem mérve.
- **érinti-e a küszöbös lapokat:** igen mint javítási lehetőség (H7451, H2416, H0127), de hibaként nem (a szerkesztő döntése: a kiadás után).
- **gyökérok helye:** `eszkozok/lapgen/bemenet/motivum.py:194-206` (`b15_heber_glosszak`: a B15 fő sora, `fo` = igen).
- **javítási terv:** tokenenkénti alsor-választás a TBESH/B15 alsorokból; hiányzik hozzá a token → alsor leképezés; terv: nem mérve.
- **mérce/számláló:** nincs (ötlet); felállítása a tétel első lépése.
- **döntés-hivatkozás:** DT346 K2 (Strongonként egy glossza, TAHOT-többség).
- **forrás:** D31-jegyzet („Ötlet, nem munka, a kiadás után”); a kód.

## g) H7502 rövidítésfeloldó — folyamatban
- **ok-azonosító:** nincs önálló (a rövidítésfeloldó tábla hibája).
- **mi a hiba:** a H7502 kártyáján a „Pf. 1 s.” rövidítés „south” értelemben oldódik fel; az olvasó téves jelentést vagy téves rövidítést lát.
- **mért kiterjedés:** egy ismert hely (H7502); a kiterjedés-ellenőrzést a pontcím-utód 2 méri, folyamatban. Strong-lista: nem mérve.
- **érinti-e a küszöbös lapokat:** nem mérve (folyamatban).
- **gyökérok helye:** nem mérve (a rövidítésfeloldó tábla; fájl:sor a mérés után).
- **javítási terv:** a kiterjedés-ellenőrzés után: a rövidítés szabályos feloldása, a szabály az okra (ne soronként).
- **mérce/számláló:** nem mérve.
- **döntés-hivatkozás:** nem mérve (nincs döntés).
- **forrás:** a pontcím-utód 2 jelentése (még nincs `naplok/` fájl).

## h) Név szerint nyitott maradékok
Négy külön ok, egy-egy név szerint nyitott elemmel.

| ok | elem | mi a hiba | döntés | forrás/hely |
|---|---|---|---|---|
| BDB-KONYVFELOLDAS | H5462 Préd 12:14 | a BDB-forrás hibás könyv-hivatkozása a magyar szövegbe is átment; a javítás kimondása a szerkesztőé | DT1166 (DT1165, DT1202) | `naplok/F241_K54_ujrameres_1_jelentes.md`; mérés n=1, teljesség 1/1 |
| THAYER-FORRAS-OCR | G3474 | a Thayer-forrás OCR-hibája (nem eldönthető) | DT1203 (DT1204) | `naplok/F241_K54_rendezes_jelentes.md`: n=1; a 10 ismert helyből 7 javított, 3 csak befagyasztott lapon áll |
| VERSSZAM-ELIRAS-IDEZET | H7121 Hós 4:4 | könyv nélküli versszám-elírás a BDB-szócikkfejben; az adat-találat a független ellenőr szerint nem eldönthető (a BDB nyomtatott szövege kell) | DT1186 (a H0423 már javítva) | `adat/hibaokok.tsv` sora |
| LAPON-BELUL-ELLENTMOND | TEREMT 896 | a 4.10/4.11 sablonmondatok és a „Hamis párhuzam nincs” magyarázat nélkül ütköznek; a TEREMT-001 befagyasztott kézi prózájában | DT816 (befagyasztás); újraíráskor javul | `adat/hibaokok.tsv` sora; a HAMART 408/486 külön (a C5-ben) |

- **mért kiterjedés:** 1 + 1 + 1 + 1 név szerint nyitott elem.
- **érinti-e a küszöbös lapokat:** TEREMT 896: a TEREMT-001 lapja (küszöbös, de befagyasztott kézi próza, DT816); a másik három: nem mérve.
- **javítási terv:** H5462 és H7121: a szerkesztő kimondása/a nyomtatott BDB-szöveg után; G3474: nincs eldöntési forrás, marad nem eldönthető; TEREMT 896: a TEREMT-001 újraírásakor.
- **mérce/számláló:** `python eszkozok/folt_szamlalo.py --ok <ok>` és `python eszkozok/d23_szamlalok.py --ok <ok>`; a „nyitott” oszlop a név szerint nyitottakat adja.

## i) Üzemeltetés
- **ok-azonosító:** nincs (üzemeltetési tétel).
- **mi a hiba:** a VPS-en a régi DB-fájl lemezt foglal: `/home/biblialex/pardes/pardes.db.2026-12-03` (1,1 GB). A kiszolgáló az újraépített DB-t használja.
- **mért kiterjedés:** 1 fájl, 1,1 GB; a következő `/takaritas`-ban a D23-gazda utód session archiválható (a szabály javítva).
- **érinti-e a küszöbös lapokat:** nem.
- **gyökérok helye:** nincs; a VPS-DB frissességi őre `db_friss_or.py` készül (D31).
- **javítási terv:** a fájl törlése a szerkesztő dolga (végleges adattörlés); az archiválás a `/takaritas` parancsban.
- **mérce/számláló:** a fájl hiánya a VPS-en; az archiválás a `/takaritas` listájában.
- **döntés-hivatkozás:** `CLAUDE.md` „A szerkesztő dönt”: adat végleges törlése.
- **forrás:** a D31-jegyzet; `/takaritas` skill.

## j) N303 — régi helyőrzők a `.py` fájlokban
- **ok-azonosító:** nincs ok (folyamattétel; a `NYITOTT_FELADATOK.md`-ben N303).
- **mi a hiba:** `.py` fájlokban régi `DT-F…`/`N-F…` helyőrzők maradtak, köztük kiosztott, de át nem írt nevek (a helyőrzőnevek újrahasznosulnak: tévesen idegen döntésre mutathatnak).
- **mért kiterjedés:** 508 `.py` fájl, ebből 493 az `eszkozok/ellenorzes/` mappán kívül (F296, 2026-12-13).
- **érinti-e a küszöbös lapokat:** nem.
- **gyökérok helye:** `eszkozok/szamkiosztas.py` (csak `.md`/`.tsv`-t jár be); a `.py`-bejárást az orkesztrátor elvetette.
- **javítási terv:** (1) egyszeri, ellenőrzött migráció az `adat/szamkiosztas_naplo.tsv` alapján, kétértelmű névnél kézzel; (2) az E26 ütközéskapu kiterjesztése `*.py`-ra.
- **mérce/számláló:** a `.py` fájlok helyőrzői 493 → 0 (a kivett mappán kívül).
- **döntés-hivatkozás:** DT1196 (a `.py`-bejárás visszavonása), N303.
- **forrás:** `NYITOTT_FELADATOK.md` N303.

## k) A generátor célzott felkommentezése (JÓVÁHAGYOTT, a kiadás után)
- **ok-azonosító:** nincs (jóváhagyott munka, nem hiba).
- **mi a hiba:** nem hiba; hiányzik a kód és az ok összekötése, ezért a következő gazdának az okot a kódban újra kell keresnie. A szerkesztő jóváhagyása, 2026-12-14, a „Induljon a generátor célzott felkommentezése a kiadás után?” kérdésre: „Igen, a kiadás után”.
- **mért kiterjedés:** nem mérve (a szabály- és szűrőfüggvények száma az első lépés).
- **érinti-e a küszöbös lapokat:** nem (csak megjegyzés, kimenet nem változik; a lapgen-kimenet bájtra azonosságát a kapu ellenőrzi).
- **gyökérok helye:** `eszkozok/lapgen/` (térkép: `eszkozok/lapgen/TERKEP.md`; újratérképezni tilos).
- **javítási terv:** célzottan: minden szabály/szűrő függvény egy sorban hivatkozzon az okára (`adat/hibaokok.tsv` `ok_id`) és a döntésére (DT); a `TERKEP.md` mellett, nem helyette. Ütközés miatt a futó generátor-PR-ok után; egy író, egy modell.
- **mérce/számláló:** a szabály/szűrő függvények ok-hivatkozással ellátott hányada (a számlálót az indításkor kell meghatározni); a generált kimenet változatlansága.
- **döntés-hivatkozás:** a szerkesztő, 2026-12-14: „Igen, a kiadás után” (D31).
- **forrás:** ez a fájl; D31 (`naplok/F241_IRANYITAS.md`).
