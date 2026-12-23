# F241 — a kiadás utánra halasztott tételek: felmérés és besorolás (2026-12-14)

**Mért lelet:** 40 tétel, a–an kerül a kiadás utánra; 9 mező/tétel; a hat küszöbös lapra (`adat/lap_kuszob.tsv`: HAMART-001, ISTENTISZT-001, TEREMT-001, ALVIL-001, ANTROP-001, TEREMT-002) a jelentések szerint a tételeknek nincs olvasói hatása, kivéve a q), s) és u) tételt: ezek a commitolt (régi generálású) lapon látszanak (HAMART-001, ANTROP-001), a friss kimeneten nem mérve; az s) és az u) a friss lapon nem hiba (l. ott). Ahol a lapszintű mérés hiányzik, a mező „nem mérve”. Összeállítás: a hivatkozott jelentésekből, új mérés nélkül | scope=a lent nevezett jelentések | forras=a jelentésfájlok és `adat/hibaokok.tsv` | ts=2026-12-14.

**Alap** (a szerkesztő, 2026-12-14, szó szerint): „Ez nem azt jelenti nem javítjuk, de mivel nem érinti a küszöbös lapokat a kiadás utánra halasztjuk. De legyen minden felmérve besorolva. Ne kelljen ezeket újra betájolna és rátanulni. Lehet a generátor felkommentezése is hasznos lenne.”

**Mérce és besorolás.** A kiadás-első mérce a hat küszöbös lap látható hibamentessége (a szerkesztő: „nem ezt irtam! a küszöbös lapok a mérce”). A tételek ezen kívül esnek, ezért halasztottak, nem elvetettek. Minden tétel: nyitott, javítandó (kivéve f, ötlet, és k, jóváhagyott munka). Helyőrzők: `N304` … `N314` (`nyitott/uj/claude-f241-kiadas-utani-tetelek.md`).

A „nem mérve” = a jelentésben nincs szám; ide semmi nem került kitalálva. A „#1243” a `claude/f241-hu-illeszt-szemelyjel` ág; a két D20-felmérés a mainen még nincs, olvasás: `git show origin/claude/f241-hu-illeszt-szemelyjel:<út>`.

## a) HEBER-SORREND-MAGYAR-ATRENDEZ
- **állapot (2026-12-22, KU6-takarítás):** lezárva, elkészült: adat/hibaokok.tsv HEBER-SORREND-MAGYAR-ATRENDEZ: utana=0, kész (2026-12-20); azonos N304-gyel.
- **ok-azonosító:** `HEBER-SORREND-MAGYAR-ATRENDEZ` (a #1243-on; a mainen a `hibaokok.tsv`-ben még nincs (kiegészítés, 2026-12-19: a mainen az `adat/hibaokok.tsv` 30. sorában szerepel)).
- **mi a hiba:** a BDB-kártya magyar szövegében a héber szavak sorrendje a forrásé marad, mert a megjelenítési csere nem talál: az olvasó fordított sorrendű héber szópárt lát. 16 829 javított `heber_sorrend` sorból 64-nél nem jut el a javítás a magyar szövegig.
- **mért kiterjedés:** 49 nyitott (48 átrendezett + 1 lánc: H5769/14), plusz 15 beágyazott (szándékos kihagyás, nem hiba). 4 sor C1-vezérlő karakter miatt: H0637/8, H1980/17, H8034/5, H9000/5. Példák az átrendezettekre: H0637/8, H0702/6, H0784/4, H1980/17. A H7655 sz4 nem hiba (a megjelenítés cserél).
- **érinti-e a küszöbös lapokat:** a felmérés szerint a három vizsgált lapon (TEREMT-001, HAMART-001, ISTENTISZT-001; közülük a két utóbbi kiadott) az érintett héber futam nem áll (H8034 és H1696 Strongja az ISTENTISZT-001-é, a futam nem). ALVIL-001, ANTROP-001, TEREMT-002: nem mérve (lapszinten). A D31-mérés Strong-szinten a H8034-et felső határként jelölte; lapszintű igazolás nincs.
- **gyökérok helye:** `eszkozok/bdb_rovidites.py:326` (`_sorrend_csere`); hívók: `eszkozok/lapgen/bemenet/kartya.py:363`, `eszkozok/olvaso_szerver/blokkok.py:987, 1006`, `lexikon_general.py:4657`.
- **javítási terv:** (1) a 4 C1-sor: a `_sorrend_csere` figyelmen kívül hagyja a C1-vezérlő karaktert (kód); (2) H5769: az egymásba érő két párt (`ע עד` → `עד ע`, `ע ׳חק` → `חק ע׳`) együtt, nem egymás után cserélni; (3) a maradék ~44 sor: soronkénti kézi döntés (a fordítás átrendezte vagy szétírta a futamot).
- **mérce/számláló:** `python eszkozok/hibaok_szamlalo.py --ok heber_sorrend_magyar_atrendez`: 49 → 0 (a 15 beágyazott külön sorban marad, nem hiba).
- **döntés-hivatkozás:** DT445 (a javítótábla a forrás alakját rögzíti, a megjelenítés cserél; a kód `bdb_rovidites.py:80` kommentje szerint N-F131y); a kör halasztása: az orkesztrátor, 2026-12-14 (soronkénti eldöntés).
- **forrás:** `naplok/F241_D20_HEBER_SORREND_magyar_felmeres_2026-12-14.md`; `naplok/F241_D20_HU_ILLESZT_SZEMELYJEL_megallapitas_2026-12-14.md` (mindkettő a #1243 ágán).

## b) BDB-GLOSSZA-ELSO-ALANY — folyamatban
- **ok-azonosító:** `BDB-GLOSSZA-ELSO-ALANY` (a `hibaokok.tsv`-ben a mainen nincs sor; a pontcím-utód 2 vezeti).
- **mi a hiba:** a kártya magyar glosszája a BDB-pont első tagmondatából jön, és ha az „-ról/-ről” alakú első alany (egy példa vagy leírás tárgya), az olvasó a szó jelentése helyett az alanyt látja.
- **mért kiterjedés:** 121 egység (107 Strong) a fő `bdb_olvasoi_glossza` ágon; ebből 1 a kiadott HAMART-001-en áll (H8074 BDB8796 Qal/1: „elpusztul, Támárról”) — ez blokkoló, a pontcím-gazdánál; a többi 120 kiadás utáni; a lista újragenerálás alatt (pontcím-utód 2), a végleges szám változhat. Strong-lista: nem mérve.
- **érinti-e a küszöbös lapokat:** a küszöbös lapokra mérés folyamatban.
- **gyökérok helye:** nem mérve (a `bdb_olvasoi_glossza` ág glosszaválasztása; fájl:sor a pontcím-utód 2 jelentésében lesz).
- **javítási terv:** nem mérve (a lista után; az elv: az okot javítjuk, nem a lapot, a szerkesztő: „ugye nem a lapot igazitjuk? hanem az okot javitjuk.”).
- **mérce/számláló:** nem mérve (a 121 egység 0-ra; a számláló a pontcím-utód 2 kimenete).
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
- **mért kiterjedés:** 1 számolt hiba, 18 név szerint nyitott; a szűrt mérés: VALÓDI 4 / ÁLPOZITÍV 0 / NEM ELDÖNTHETŐ 5, pontosság 1,00 (n=9, kis minta); az előző mérés 3/6 = 0,50 (n=11), 4/6 = 0,67 a három nem_hiba-jelölt után. Megfigyelés: a G1404, G1587, G2342 az ítélettáblán `nem_eldontheto`, a mérés VALÓDI.
- **érinti-e a küszöbös lapokat:** a jelentés szerint olvasói hatás a küszöbös lapokon nincs (H7451: HAMART-001; H2416: ANTROP-001); a 2026-12-14-i commitolt-lapi mérés viszont látható helyet talált (az s) és az u) tétel: ANTROP-001:551; HAMART-001:1014, 1346, 1244, 1245, 1280); nem hiba: a D31 szerint a tokenenkénti alsor-választás ötlet (f) pont); a szerkesztő 2026-12-14: „nem láttuk hibásnak”; a félkész munka: `claude/f241-h7451-tokenglossza` (bf55b8b5a), állapotfájl az ágon. A D31 Strong-szintű felső határmérése a H7451-et jelölte; lapszintű mérés: nem mérve.
- **gyökérok helye:** `eszkozok/hibaok_szamlalo.py:572-590` (`tbesh_alsorok`, `nev`-ág); az „animal”-glossza: nem mérve (fájl:sor); ítélettábla `adat/sece_homonim_itelet.tsv`.
- **javítási terv:** egyetlen záró kör, majd egyetlen újramérés; a 0,8 alatt maradóra „elfogadott pontosság” sor; a B81-sorok független ellenőrzéssel.
- **mérce/számláló:** `python eszkozok/hibaok_szamlalo.py --ok sece_homonim`: mai 1 hiba + 18 név szerint nyitott; mérce: pontosság ≥ 0,8 vagy elfogadott pontosság sor.
- **döntés-hivatkozás:** DT1176, DT1207; halasztás: az orkesztrátor, 2026-12-14.
- **forrás:** `naplok/F241_K54_ujrameres_1_jelentes.md`, `naplok/F241_K54_rendezes_jelentes.md`.

## d) SECE-HEBER-BETUCSERE
- **állapot (2026-12-22, KU6-takarítás):** lezárva, elkészült: adat/sece_javitas.tsv: mind a négy VALÓDI (G0455, G5166, G0880, G3474) bent van; KI4 (PR #1282, DT1220) 226→171, utána 50 további javítás (d1960bfb5). A maradék az aq) tétel (GY-aq).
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
- **állapot (2026-12-22, KU6-takarítás):** lezárva, nem lesz rá szükség: Belső ellenőrzés, lapot nem érint.
- **ok-azonosító:** nincs ok (folyamattétel; a K54 kapu: `eszkozok/szamlalo_pontossag.py`).
- **mi a hiba:** a kapu ma figyelmeztető módban fut, ezért a 0,8 alatti számláló nem akadályoz semmit; a pontatlan számláló félrevezetheti a javítót.
- **mért kiterjedés:** a 25 okból bukó módban ma 5-ön lenne HIBA (SECE-HEBER-BETUCSERE 0,36, KAROLI-SZOTARI-ALAK, pontcim 0,67 (kiegészítés, 2026-12-19: pontcim: ma 0,28, DT1215 szerint elfogadva), gondolatjel_nem_jelentes, VERSSZAM-ELIRAS-IDEZET), 1-en figyelmeztetés, 19-en jelzés (a #1244-kor 9 volt). *Kiegészítés (2026-12-19): az első újramérés 25 okból 5 HIBA-állapotot adott (a hivatkozott jelentésben rögzített akkori scope). Ma az `adat/hibaokok.tsv` 29 okot tartalmaz; a pontcím új pontossága 0,28, elfogadva (DT1215), a gondolatjel négy korábbi ismert helye a #1266 után javított. A mai HIBA/figyelmeztetés/jelzés darabszám ebből az egykori összesítésből nem következik.*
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
- **állapot (2026-12-22, KU6-takarítás):** lezárva, összevonva: Ugyanaz, mint N310 (N310), amely ma kész (F241-D20-PONTCIM B78-sor).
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
- **állapot (2026-12-22, KU6-takarítás):** lezárva, összevonva: Ugyanaz a négy elem, mint N311 (N311).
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
- **állapot (2026-12-22, KU6-takarítás):** lezárva, nem lesz rá szükség: Csak tárhely, a mai célhoz nem ad semmit.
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
- **állapot (2026-12-22, KU6-takarítás):** lezárva, nem lesz rá szükség: Belső rendrakás, az olvasó nem látja.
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
- **állapot (2026-12-22, KU6-takarítás):** lezárva, összevonva: Ugyanaz, mint az N314 (N314): a generátor célzott felkommentezése, D31.
- **ok-azonosító:** nincs (jóváhagyott munka, nem hiba).
- **mi a hiba:** nem hiba; hiányzik a kód és az ok összekötése, ezért a következő gazdának az okot a kódban újra kell keresnie. A szerkesztő jóváhagyása, 2026-12-14, a „Induljon a generátor célzott felkommentezése a kiadás után?” kérdésre: „Igen, a kiadás után”.
- **mért kiterjedés:** nem mérve (a szabály- és szűrőfüggvények száma az első lépés).
- **érinti-e a küszöbös lapokat:** nem (csak megjegyzés, kimenet nem változik; a lapgen-kimenet bájtra azonosságát a kapu ellenőrzi).
- **gyökérok helye:** `eszkozok/lapgen/` (térkép: `eszkozok/lapgen/TERKEP.md`; újratérképezni tilos).
- **javítási terv:** célzottan: minden szabály/szűrő függvény egy sorban hivatkozzon az okára (`adat/hibaokok.tsv` `ok_id`) és a döntésére (DT); a `TERKEP.md` mellett, nem helyette. Ütközés miatt a futó generátor-PR-ok után; egy író, egy modell.
- **mérce/számláló:** a szabály/szűrő függvények ok-hivatkozással ellátott hányada (a számlálót az indításkor kell meghatározni); a generált kimenet változatlansága.
- **döntés-hivatkozás:** a szerkesztő, 2026-12-14: „Igen, a kiadás után” (D31).
- **forrás:** ez a fájl; D31 (`naplok/F241_IRANYITAS.md`).

## l) BDB-ZAROJEL-MEGJELENITES — félbehagyott (WIP), kiadás utánra halasztva
- **állapot (2026-12-22, KU6-takarítás):** lezárva, nem lesz rá szükség: naplok/F241_KIADAS_UTANI_TETELEK_2026-12-14.md l): a hat küszöbös lapon 0 látható páratlan zárójel a mai generátoron; a hatás a mai olvasó szókártyáin lehet. Az ág (claude/f241-bdb-zarojel-megjelenites) nincs beolvasztva; a terv KU7 sora.
- **ok-azonosító:** `BDB-ZAROJEL-MEGJELENITES` (a mérő: `python eszkozok/d23_szamlalok.py --ok BDB-ZAROJEL-MEGJELENITES`, csak az ág kódjában; a `hibaokok.tsv`-ben nincs sora; a `BDB-ZAROJEL` ok kész: 598 → 0, ez a megjelenítési réteg külön tétel).
- **mi a hiba:** a BDB forrásbeli páratlan zárójelei (a DT1156 kivétellistás 519 hely) a megjelenített kártyán egyetlen megjelenítési szabállyal kiegyenlítendők. A kör az ágon félig készült; az ellenőr 8 eltérése közül 7 javítva/mérve, az 1. (OCR-záró, a lezárás távolsága) döntésre vár.
- **mért kiterjedés:** a hat küszöbös lap megjelenített BDB-kártyáin **0** látható páratlan zárójel a mai generátoron, előtte és utána is (a négy generálható lap szövege betűre azonos). A commitolt (régebbi generálású) HAMART-lapon 2 (1425 H0127, 1574 H2403). ALVIL-001 és TEREMT-002: a mainen sem generálható (B47). A teljes adaton a kiegyenlítés után **559 lezárás marad 457 Strongon**; a „(”-től a szegmens végéig mért távolság medián 157, max 4116 karakter, 152 darab 300 felett; 116 OCR-nyitó (102 Strong) érintetlen; a szakaszhatár 37 Strongon vágja szét a párt (az ellenőr 51-et jelzett, a különbség nincs vizsgálva).
- **érinti-e a küszöbös lapokat:** nem a mai generátoron (0 → 0 a hat lapon). A hatás az olvasó szókártyáin lehet; ott a mérés a folytatáskor jön (az állapotfájl 5.).
- **gyökérok helye:** `eszkozok/bdb_rovidites.py` (közös `zarojel_hibak`), `eszkozok/lapgen/bemenet/kartya.py:142` és `eszkozok/olvaso_szerver/bdb_szelet.py:957` (a meglévő OCR-védelem), `eszkozok/lapgen/bemenet/gerinc.py` (1 soros változás, a #1224-gyel ütközik).
- **javítási terv:** (1) a lezárási távolság döntése (elfogadható-e ilyen messzi lezárás, távolsági küszöb vagy más szabály; a szerkesztőé, ha a kör folytatódik); (2) rebase a mainre a #1224 után; (3) `lapgen_terkep.py --ir` (ma `--ellenoriz` piros a `gerinc.py` miatt); (4) VPS teljes kapu az olvasó-tesztekkel; (5) újraellenőrzés a különbségre; (6) a hat lapos mérés újra (elvárt 0 → 0) és az olvasó szókártyáinak mérése. Az 5. ellenőri eltérés (a zárójel-kapu a kiegyenlítés előtti szöveget kapja) döntést kér: a kapu találata main 654, ág 654 Strong.
- **mérce/számláló:** a hat lapon a látható páratlan zárójel 0 → 0 változatlan szöveggel; a kiadási zárójel-kapu (`szotar_javitas.nyersjel_hibak`) találata 654 Strong változatlan; `lapgen_terkep.py --ellenoriz` zöld.
- **döntés-hivatkozás:** a szerkesztő, 2026-12-14: „Igen, javítsuk” (D31); a halasztás: az orkesztrátor, 2026-12-14 (a szerkesztő elve szerint).
- **forrás:** `git show origin/claude/f241-bdb-zarojel-megjelenites:naplok/F241_BDB_ZAROJEL_megjelenites_allapot_2026-12-14.md` (ág feje `97b3a12e9`, PR nincs); `naplok/F241_orkesztrator_atado_2026-12-14_delelott.md` „Frissítés”; `naplok/F241_IRANYITAS.md` D31 („BDB páratlan zárójel”).

## m) `test_repo_szintu_regresszioor` a mainen bukik
- **állapot (2026-12-22, KU6-takarítás):** lezárva, nem lesz rá szükség: Ugyanazt a fahibát az ar) tétel kezeli.
- **ok-azonosító:** nincs (tesztbukás; a `adat/ismert_helyi_bukasok.tsv`-ben nincs sora).
- **mi a hiba:** az `eszkozok/teszt_bdb_tagolas.py` `test_repo_szintu_regresszioor` a mainen is bukik („946 > 440”); a bukás nincs az ismert helyi bukások között, tehát a push-előtti kapu nem tudja, hogy örökölt.
- **mért kiterjedés:** 946 fán kívüli pont (mért: 440); nem egyértelmű 5328 (mért: 5368)
- **érinti-e a küszöbös lapokat:** nem: 0 a hat lap commitolt szövegén (a „jelentéspont nem azonosítható” jelölés egyiken sincs; a HAMART-001-en a teszt szerint 0 fán kívüli pont). scope=a hat küszöbös lap lexikon/<ID>_TUDOMANYOS.md | forras=grep + eszkozok/teszt_bdb_tagolas.py | ts=2026-12-14
- **gyökérok helye:** az N144 (a szakasztábla sorbelső feje a fában nem csomópont; eszkozok/bdb_tagolas.py); valószínű kiváltó az F197 N212 javítása (2026-11-17, naplok/F197_jelentes.md), amely után a 2.29 fán kívüli pontja 440 → 946; a 440 küszöb (F182.10) nem emelendő, a javítás a fán
- **javítási terv:** a gyökérok után: javítás vagy, ha a bukás igazolt örökölt, sor az `adat/ismert_helyi_bukasok.tsv`-be indokkal.
- **mérce/számláló:** `python eszkozok/teszt_bdb_tagolas.py` a mainen: bukás → zöld, vagy az ismert-lista sora.
- **döntés-hivatkozás:** nincs; „az integrátorra vár (az orkesztrátornak jelezve, 2026-12-14)”.
- **forrás:** a `claude/f241-bdb-zarojel-megjelenites` ág állapotfájlja, 4. „Talált hiba”; `naplok/F241_orkesztrator_atado_2026-12-14_delelott.md` „Frissítés”.

## n) KAROLI-SZOTARI-ALAK maradék: a kiejtő magánhangzós tőváltók (N315 (b))
- **állapot (2026-12-22, KU6-takarítás):** lezárva, elkészült: adat/szoto/karoli_szotari_alak.tsv: vétkei, vétkét, vétkek->vétek, titkát->titok, barmok->barom; a tizenegy tőcsaládra futtatott szűrés csak más szótőt (vétkezik, titkol, dolgozik) talált eltérőnek. 6237b632c, PR #1280 (2026-12-19).
- **ok-azonosító:** `KAROLI-SZOTARI-ALAK` (az ok nyitott; a számláló 18 → a #1237 után, N315 (a) része a #1254-ig mért 18/18 pontosság); a maradék az N315 (b).
- **mi a hiba:** a Károli-szótövező a magánhangzó-kiejtő tőváltók ragozott alakját nem a szótári alakra viszi (vétkei, vétkét, vétkek, vétkeket, titkát, barmok → helyesen vétek, titok, barom); a számláló ezt a leírása szerint nem látja (vak).
- **mért kiterjedés:** a (b) osztály tőillesztéssel 167 sor (vétek 58, barom 48, haszon 11, lepel 10, titok 10, féreg 9, ajak 6, tegez 6, dolog 4, sátor 4, tízezer 1), soronként nem ellenőrizve; a számláló teljessége 0/6
- **érinti-e a küszöbös lapokat:** nem: 0 hely a hat lapon, a commitolt és a friss (e737b1f39, 3738bdb2e) kimeneten (az ALVIL-001-nek és a TEREMT-002-nek csak commitolt lapja). scope=Károli-tábla (b) osztály × a hat küszöbös lap | forras=adat/szoto/karoli_szotari_alak.tsv, eszkozok/szerep_karoli.py (K54-gazda) | ts=2026-12-14
- **gyökérok helye:** `eszkozok/szoto/hibrid.py` (TOVALTO lista) és az `adat/szoto/karoli_szotari_alak.tsv`; a számláló: `eszkozok/folt_szamlalo.py --ok KAROLI-SZOTARI-ALAK`.
- **javítási terv:** a számláló bővítése a kiejtő magánhangzós tőváltókkal (mint az `[ae]lm` minta), ha a visszaállított szó a Károli-lexikonban áll; a hamis egyezések kizárása (karj → karáj, pers → peres, igék); utána a tábla javítása szabállyal, nem soronként.
- **mérce/számláló:** `python eszkozok/folt_szamlalo.py --ok KAROLI-SZOTARI-ALAK`: a teljesség 0/6 → 6/6; az (b) osztály ~127 sor → 0 (név szerint nyitott maradékkal).
- **döntés-hivatkozás:** DT1170 (a teljes lexikon); a szerkesztő, 2026-12-13: „Igen, a teljes lexikon”.
- **forrás:** `NYITOTT_FELADATOK.md` N315; `naplok/F241_K54_karoli_jelentes.md` („Teljesség”, „Bővítési javaslat”).

## o) gondolatjel_nem_jelentes: „kész”, de a számláló vak
- **állapot (2026-12-22, KU6-takarítás):** lezárva, nem lesz rá szükség: A friss mérés szerint elkészült.
**Nem kiadás utáni rész:** a kiadás előtt a pontcím-gazda sorában (o: a gondolatjel köre); ez a tétel csak a kiadás utáni maradékot rögzíti.
- **ok-azonosító:** `gondolatjel_nem_jelentes` (`adat/hibaokok.tsv`: 12 → 0, `kesz` (kiegészítés, 2026-12-19: 7 → 0, `kesz` (új mérő, #1266 után))).
- **mi a hiba:** a BDB-szakasz tartalék-glosszáinak gondolatjeles ága nem-jelentés szót, zárójeles vagy nyelvtani alakot ad glosszának; a „kész” állapot hamis, mert a kész ok ismert helyei ma is állnak. (kiegészítés, 2026-12-19: a korábbi négy ismert hely a #1266 után javított, a friss mérés a kész állapotot igazolja.)
- **mért kiterjedés:** ÁLNEGATÍV 4/4 (kiegészítés, 2026-12-19: a korábbi négy ÁLNEGATÍV hely ma javított): H1895|3, H1854|7, H1931|7, H2015|22.
- **érinti-e a küszöbös lapokat:** nem mérve.
- **gyökérok helye:** számláló: `eszkozok/hibaok_szamlalo.py --ok gondolatjel_nem_jelentes`; a generátor ága: `kartya.gondolatjel_utani_glossza` (`eszkozok/lapgen/bemenet/kartya.py`).
- **javítási terv:** a számláló és a szabály javítása a pontcím-utód 2 körében („a következő kör (orkesztrátor): `gondolatjel_nem_jelentes`, mert a számláló vak”, a #1224 merge-e után); utána újramérés. Ha a kör a kiadás előtt lezárul, a tétel a C csoportba kerül.
- **mérce/számláló:** ÁLNEGATÍV 4/4 → 0/4; a K54 `--allapot` „a számláló vak, a »kész« hamis” sora eltűnik.
- **döntés-hivatkozás:** K54 E1 (az orkesztrátor döntése: a kész ok élő ismert helye mintamérettől függetlenül HIBA).
- **forrás:** `naplok/F241_K54_bekotes_jelentes.md` (E1, 18. sor); `naplok/F241_K54_rendezes_jelentes.md`; `naplok/F241_K54_ujrameres_1_jelentes.md`; `naplok/jegyzetek_2026-12-14/local_54a7cd44-1f2b-42b1-94d6-5c3e2f9183e3/pontcim_gazda_jelentes_2026-12-13.md` „Nyitott”.

## p) pontcim: a név szerint nyitott maradék és a Strong-szintű kivételek
**Nem kiadás utáni rész:** a kiadás előtt a pontcím-gazda sorában (p: a #1251 után); ez a tétel csak a kiadás utáni maradékot rögzíti.
- **ok-azonosító:** `pontcim` (nyitott; a #1224 a blokkoló rész, a maradék a kiadás utáni).
- **mi a hiba:** a B17 pontcím-glossza szabályai után megmaradó jelöltek: kontextusfüggő és nem eldönthető sorok név szerint, a 25 Strong-szintű kivétel (a szerkesztő iránya: szabályra cserélendő, ahol lehet), és a régi hamis olvasói tartalmú NEM_RESZLET glosszák.
- **mért kiterjedés:** 693 jelölt a main kimenetén, ebből 190 nyitott (kiegészítés, 2026-12-19: 231 nyitott (a friss mérésben; mellette 90 számolt hiba)) (kontextusfuggo/nem_eldontheto); a #1243 javított táblán 674 jelölt, 188 nyitott; pontosság 0,67 (kiegészítés, 2026-12-19: pontosság 0,28 (elfogadott: DT1215)) (n=20, a küszöb alatt); cél: a 25 Strong-szintű kivételből 1 marad (H3334, forrásszerkezeti). A 12-13-i gazdajelentés szerint nyitott még: 96 üres hiba-sor (ragozott vagy személyes arany, héber szó a glosszában, S7/EN-arany) és 10 régi NEM_RESZLET glossza (régi hamis olvasói tartalom, döntésre); a mai állapot a #1224 után mérendő.
- **érinti-e a küszöbös lapokat:** a lapi (összevont) egységen 0 romlás (795 változás, 7 nézet); a maradék küszöbös-lapi hatása nem mérve. A blokkoló rész a #1224.
- **gyökérok helye:** `eszkozok/lapgen/` `_szakasz_glossza` (a generátor glosszaszabálya); a számláló `eszkozok/hibaok_szamlalo.py --ok pontcim`; ítélettábla `pontcim_itelet.tsv`.
- **javítási terv:** a #1224 után okonként egy záró kör és egy újramérés; a 0,8 alatt maradóra „elfogadott pontosság” sor; a 25 kivétel szabályra cserélése.
- **mérce/számláló:** `python eszkozok/hibaok_szamlalo.py --ok pontcim`: pontosság ≥ 0,8 vagy elfogadott pontosság sor; a nyitott 190 (kiegészítés, 2026-12-19: a friss mérésben nyitott 231) → név szerinti lista.
- **döntés-hivatkozás:** DT1176 c, DT1179 (a számláló leírása szerint); D31 „Okot javítunk, nem a lapot”.
- **forrás:** `adat/hibaokok.tsv` `pontcim` sor; `naplok/F241_orkesztrator_atado_2026-12-14_delelott.md` 2. és 4.; `naplok/F241_D20_HU_ILLESZT_SZEMELYJEL_megallapitas_2026-12-14.md` „Pontcím-számláló” (a #1243 ágán); a jegyzet `pontcim_gazda_jelentes_2026-12-13.md`.

## q) VERSSZAM-ELIRAS-IDEZET: a számláló nem látja az örökölt `bdb_vers_jelentes.tsv` sorokat
- **állapot (2026-12-22, KU6-takarítás):** lezárva, nem lesz rá szükség: A hibás sor nem jut a lapra, az új kiadás rendezi.
- **ok-azonosító:** `VERSSZAM-ELIRAS-IDEZET` (nyitott; a H7121 Hós 4:4 név szerint a h)-ban).
- **mi a hiba:** a H0423 „24:11 +” (helyesen 24:41) örökölt sora az `adat/bdb_vers_jelentes.tsv` 7114. sorában ma is áll; a számláló csak a BDB-szócikk fejét nézi, azt a B78 után javítottnak veszi, ezért az örökölt sort nem látja.
- **mért kiterjedés:** teljesség 0/1 (kis minta); a friss lapon a hely helyes („24:41 +”); a 6 többi ismert hely javított; a befagyasztott HAMART-lap 1464. sora („24:11 +”) kizárva.
- **érinti-e a küszöbös lapokat:** a commitolt HAMART-001:1464-on látható (H0423, „24:11 + (4-szer)”); a friss generátoron nem; az új kiadás rendezi; a K57 a végső mainen ellenőrzi
- **gyökérok helye:** `eszkozok/d23_szamlalok.py --ok VERSSZAM-ELIRAS-IDEZET`; az örökölt sor: `adat/bdb_vers_jelentes.tsv` 7114.
- **javítási terv:** a számláló olvassa a `bdb_vers_jelentes.tsv` örökölt sorait is a TAHOT-kivonattal (a B78-kivétel nélkül); a H0423 örökölt sora köztes adatban áll, a lapra nem jut.
- **mérce/számláló:** teljesség 0/1 → 1/1; `python eszkozok/d23_szamlalok.py --ok VERSSZAM-ELIRAS-IDEZET`.
- **döntés-hivatkozás:** DT1186 (a H0423 B78-sorral javítva).
- **forrás:** `naplok/F241_K54_ujrameres_2_jelentes.md` („Javaslat (egy sor, nem munka)” és az ok táblasora).

## r) HELYSZAM-ESETSZAM-EGYEZES: a számláló vakfoltja a 4.5 mondatalakra
- **állapot (2026-12-22, KU6-takarítás):** lezárva, nem lesz rá szükség: Ma nincs mögötte hiba.
- **ok-azonosító:** `HELYSZAM-ESETSZAM-EGYEZES` (`kesz`, 4 → 0).
- **mi a hiba:** a számláló (c) mintája a 4.5 „N helyén, M ószövetségi versében” alakot nem illeszti, tehát ott egy jövőbeli számeltérést nem látna.
- **mért kiterjedés:** ma 0 találat, a 17 ismert hely javított; a vakfolt „ma nem takar el hibát”. Teljesség 0/0 (a K54 jelzése).
- **érinti-e a küszöbös lapokat:** nem (ma nincs elfedett hiba).
- **gyökérok helye:** `eszkozok/d23_szamlalok.py --ok HELYSZAM-ESETSZAM-EGYEZES`, (c) minta.
- **javítási terv:** a (c) minta bővítése a 4.5 alakra.
- **mérce/számláló:** a 4.5 alakú ismert hely felvétele a mérésbe; teljesség értelmezett (n > 0).
- **döntés-hivatkozás:** DT1206 (a 4.10 minősítő közbevetés).
- **forrás:** `naplok/F241_K54_ujrameres_1_jelentes.md` (HELYSZAM sor, „Vakfolt”).

## s) SECE-HOMONIM-ALSOR: a mérő hibás és a `--lap-kimenet` összeomlik
- **állapot (2026-12-22, KU6-takarítás):** lezárva, nem lesz rá szükség: Mérőeszköz hibája, a friss lap jó.
- **ok-azonosító:** `SECE-HOMONIM-ALSOR` (`kesz`, 4 → 0).
- **mi a hiba:** (1) a `hibaok_szamlalo.py --ok sece_homonim_alsor --lap-kimenet` RuntimeError-ral áll meg a 4 lapos előnézeten (a K54 kapu-kérdés 3); (2) a mérő TSV (`__friss` 6. sora) ÁLNEGATÍV-ot ír a befagyasztott ANTROP-lapra, a kapu-döntés 4 szerint viszont „nem mérhető” (E2).
- **mért kiterjedés:** 1 ismert hely (ÁLNEGATÍV 1/1); 1 RuntimeError.
- **érinti-e a küszöbös lapokat:** a commitolt lapon látható: ANTROP-001:551 („H2416 vagy H2417 … H2416: élő”), HAMART-001:1244, 1245, 1280 (régi alsor); a friss kimeneten nem mérve. a friss lapon a „H2416 vagy H2417 …” sor szándékos homonimajelölés, a régi alsor eltűnt (VPS-gyors próba, origin/main 143185966); nem K57-pont.
- **gyökérok helye:** `eszkozok/hibaok_szamlalo.py` (`--lap-kimenet`); a mérő TSV: `naplok/K54_meres/` (SECE-HOMONIM-ALSOR).
- **javítási terv:** a RuntimeError számláló-javítása (a SECE-homonim kör gazdájáé); a mérő TSV ítélete `NEM IGAZOLT`-ra a mérés gazdájánál.
- **mérce/számláló:** a `--lap-kimenet` hiba nélkül fut; a K54 `--allapot` ALSOR sora a „kész ok ÁLNEGATÍV helye” HIBÁból eltűnik.
- **döntés-hivatkozás:** K54 kapu-kérdés 3 és 4 (az orkesztrátor döntései); E2 (elvetve a kapu oldalán).
- **forrás:** `naplok/F241_K54_bekotes_jelentes.md` („Nyitva, nem ennek a körnek a része”, E2); `naplok/jegyzetek_2026-12-14/local_795138f1-4f20-4234-8977-5fdb74366796/K54_K57_TERV.md` „kapu-kérdései” 3., 4.

## t) K54-kapu: két kis súlyú, igazolt, nem javított megjegyzés
- **állapot (2026-12-22, KU6-takarítás):** lezárva, nem lesz rá szükség: Kis kockázat, belső ellenőrzés.
- **ok-azonosító:** nincs (a K54 kapu, `eszkozok/szamlalo_pontossag.py`; rokon: e)).
- **mi a hiba:** (1) a CI-ben ki nem értékelhető ref (RuntimeError) esetén a (B) diff-rész kimarad; (2) az `egyedi` állapotú okra egyik állapotszabály sem vonatkozik; a mód a PR fejéből jön (az E44 és az ellenőr véd ellene).
- **mért kiterjedés:** (1) a CI `fetch-depth: 0`, a kockázat „kicsi” (nem mérve szám); (2) ma nincs `egyedi` állapotú ok.
- **érinti-e a küszöbös lapokat:** nem (kapu).
- **gyökérok helye:** `eszkozok/szamlalo_pontossag.py`, `eszkozok/push_elott.py`, `.github/workflows/ellenorzes.yml`.
- **javítási terv:** nem mérve (a forrás „nem javítva”); az e) bukó módra váltása előtt egy sor döntés, hogy marad-e.
- **mérce/számláló:** nem mérve.
- **döntés-hivatkozás:** nincs önálló (a K54 független ellenőrzés „kis súlyú, igazolt megjegyzései”).
- **forrás:** `naplok/F241_K54_bekotes_jelentes.md` („Független ellenőrzés … ELTÉRÉS 3 tétel”, utolsó pont).

## u) H7451 4.5-ös Strong-glossza: „nyomorúság: kár” a melléknévi tokeneknél is
- **állapot (2026-12-22, KU6-takarítás):** lezárva, nem lesz rá szükség: Nem minősült hibának, csak ötlet.
- **ok-azonosító:** nincs (a sece_homonim c) halasztott pontjától külön, az orkesztrátor „külön méri”).
- **mi a hiba:** a H7451 4.5-ös Strong-glosszája („nyomorúság: kár”) a melléknévi tokeneknél is megjelenik.
- **mért kiterjedés:** nem mérve (a forrásban nincs szám).
- **érinti-e a küszöbös lapokat:** a commitolt HAMART-001:1014 és :1346 („nyomorúság: kár”); a friss kimeneten nem mérve. nem hiba: a D31 szerint a tokenenkénti alsor-választás ötlet (f) pont); a szerkesztő 2026-12-14: „nem láttuk hibásnak”; a félkész munka: `claude/f241-h7451-tokenglossza` (bf55b8b5a), állapotfájl az ágon.
- **gyökérok helye:** nem mérve; valószínűleg a 4.1/4.5 Strongonként egy glossza (DT346 K2, `eszkozok/lapgen/bemenet/motivum.py:194-206`), ez azonban a forrásban nincs kimondva.
- **javítási terv:** nem mérve; az orkesztrátor méri, a mérés után döntés, hogy az f) ötlet része-e.
- **mérce/számláló:** nincs (a mérés az első lépés).
- **döntés-hivatkozás:** nincs.
- **forrás:** `naplok/F241_K54_ujrameres_1_jelentes.md` „Halasztva a C5 utáni záró körbe”, 3. pont.

## v) N296 — a Thayer-normalizáló bekötése az olvasó-szerverbe
- **állapot (2026-12-22, KU6-takarítás):** lezárva, nem lesz rá szükség: az olvasó újraírása miatt; ami az új olvasóhoz hasznos, követelményként marad
- **ok-azonosító:** nincs (folyamat-, bekötési tétel).
- **mi a hiba:** a Thayer-normalizáló (DT1158/ab/ac/ad, K39/K42/K46) a lapgenben fut, az olvasó-szerver még a nyers Thayer-szöveget mutatja.
- **mért kiterjedés:** nem mérve.
- **érinti-e a küszöbös lapokat:** nem (az olvasó-szerver, nem a lap); az olvasói szókártyákat igen.
- **gyökérok helye:** az olvasó újraépítésének tétele; fájl:sor nem mérve (`eszkozok/olvaso_szerver/`).
- **javítási terv:** az olvasó újraépítésekor a normalizáló bekötése.
- **mérce/számláló:** nem mérve.
- **döntés-hivatkozás:** DT1163.
- **forrás:** `NYITOTT_FELADATOK.md` N296; `naplok/jegyzetek_2026-12-14/local_3067497c-3492-4566-a4d7-d23553ad0de3/SPEC_thayer_normalizalo.md` 320. sor.

## w) N298 — Thayer K40: 8 szórend-sor csak részben igazolt
- **állapot (2026-12-22, KU6-takarítás):** lezárva, összevonva: Ugyanaz a 8 sor, mint N298 (N298), amelyet a DT1204 szabályalapú szórendje túlhaladott.
- **ok-azonosító:** nincs (a THAYER-FORRAS-OCR szórend-körének maradéka).
- **mi a hiba:** G0190 sz4, G1067 sz2, G1303 sz6, G2212 sz4, G3152 sz2, G3788 sz2, G4369 sz4, G4750 sz3 szórend-javítása a Maculából csak részben igazolt (a G1067 az idióma-szokásra épül).
- **mért kiterjedés:** 8 sor.
- **érinti-e a küszöbös lapokat:** nem: 0 (a nyolc Strongból csak a G3152 áll, HAMART-001:1997, TEREMT-002:444, szólistasorként, Thayer-szórend nélkül)
- **gyökérok helye:** a Thayer-szórend B78-sorok (`adat/szotar_hu_javitas.tsv`).
- **javítási terv:** a szerkesztő dönt, marad-e; igazolatlan sorra visszavonás.
- **mérce/számláló:** nem mérve.
- **döntés-hivatkozás:** a szerkesztőre vár.
- **forrás:** `NYITOTT_FELADATOK.md` N298.

## x) N299 — K45 olvasói doboz: két mondat egymás után
- **állapot (2026-12-22, KU6-takarítás):** lezárva, nem lesz rá szükség: az olvasó újraírása miatt; ami az új olvasóhoz hasznos, követelményként marad
- **ok-azonosító:** nincs (olvasói megjelenítés).
- **mi a hiba:** ha a szó nyelvtani, és a szótár a verset jelentéspontba is sorolja (H3605 Józs 8:24, G1722 Gal 4:19), a doboz a két mondatot egymás után írja.
- **mért kiterjedés:** 2 ismert hely a forrásban; a teljes szám nem mérve.
- **érinti-e a küszöbös lapokat:** nem (olvasó-szerver).
- **gyökérok helye:** `eszkozok/olvaso_szerver/blokkok.py`.
- **javítási terv:** nem mérve (a forrásban csak a hiba).
- **mérce/számláló:** nem mérve.
- **döntés-hivatkozás:** K45 (a két felirat jóváhagyása).
- **forrás:** `NYITOTT_FELADATOK.md` N299.

## y) N300 — a közös `pardes.db` újraépítése
- **állapot (2026-12-22, KU6-takarítás):** lezárva, nem lesz rá szükség: Üzemeltetés, lapra nincs hatása.
- **ok-azonosító:** nincs (üzemeltetés).
- **mi a hiba:** a közös `pardes.db` (épült 2026-11-22) nélkülözi a `vers_szabaly_pont` és `vers_nyelvtani_lista` táblát és a két `ix_vers_szabaly_pont` indexet; ezért a `teszt_tervor.py` `test_sema_egyezik_az_adatbazissal`, a `teszt_tetelmerce.py` `test_t22` és a VPS-kapu „olvasó bekötés-összevetés” lépése piros a helyi/VPS gépen.
- **mért kiterjedés:** 2 teszt és 1 kapulépés; a D31 szerint a VPS-DB (12-03) újraépítve, gépi őr (`db_friss_or.py`) készül (#1248); a helyi gép és az N300 szövege: nem mérve (az N300 sora még nyitott).
- **érinti-e a küszöbös lapokat:** nem.
- **gyökérok helye:** nincs (építési állapot); frissességi őr: `db_friss_or.py`.
- **javítási terv:** az újraépítés közös, nem ágfüggő lépés; az N300 lezárása a helyi gép mérése után.
- **mérce/számláló:** a három piros hely zöld; `db_friss_or.py` zöld.
- **döntés-hivatkozás:** nincs.
- **forrás:** `NYITOTT_FELADATOK.md` N300; `naplok/F241_IRANYITAS.md` D31 „VPS-DB”.

## z) K57 (c): a B19 referencia átállítása az új kiadott lapra
- **állapot (2026-12-22, KU6-takarítás):** lezárva, összevonva: adat/terv_lepesek.tsv KU1 („K57 (c): a B19 referenciája az új kiadott HAMART-lapra”, kiadás utáni lista z), F241-K57; függ: KI21).
- **ok-azonosító:** nincs (folyamat; F241-K57).
- **mi a hiba:** nem hiba; a kiadás után a lapszintű regresszió referenciáját az új kiadott lapra kell állítani (`--kiadas` mód), különben a hash-őr a régi referenciához mér.
- **mért kiterjedés:** 1 lépés (HAMART-001; a C5-lista 2 kiadott lapot nevez: HAMART-001, ISTENTISZT-001).
- **érinti-e a küszöbös lapokat:** nem (kapu).
- **gyökérok helye:** `eszkozok/lapgen/regresszio.py`, `eszkozok/lapgen/ujraalapoz.py`, `naplok/F218_referencia.tsv`.
- **javítási terv:** K57 (c) a kiadás után: a referencia az új kiadott lap, 0 diff, 0 engedély.
- **mérce/számláló:** `regresszio.py --id HAMART-001 --teljes --mod kiadas` → 0 engedély nélküli sor.
- **döntés-hivatkozás:** F241-K57 (a szerkesztő, 2026-12-13: „Igen, mehet”, szűkített B19).
- **forrás:** `naplok/jegyzetek_2026-12-14/local_795138f1-4f20-4234-8977-5fdb74366796/K54_K57_TERV.md` (2) (c) és „Közös sorrend”; `naplok/F241_IRANYITAS.md` K57 sor.

## aa) Görög nyelvtani lista — jóváhagyott, megvalósítása nem igazolt
- **állapot (2026-12-22, KU6-takarítás):** lezárva, nem lesz rá szükség: naplok/F241_KIADAS_UTANI_TETELEK_2026-12-14.md aa): csak az olvasó versnézetét érinti, lapot nem; az olvasó újraíródik.
- **ok-azonosító:** nincs (jóváhagyott munka, nem hiba).
- **mi a hiba:** nem hiba; 6 szó glossza-bővítése (κατά „szerint, ellen, -nként”; ἐπί bővítés; περί „-ról, felől, -ért”; ἀλλά „hanem, de”; καί „és, is”; ἐν „-ban/-ben; által, -val”), és a διά és ὑπό eset szerinti szétválasztása (tárgyeset → Thayer-pont, `Macula_gorog.tsv` morfológia).
- **mért kiterjedés:** 6 szó + 2 szétválasztás; lefedettség „~84,8 → 84,4%” (a forrás szóhasználatával). A mainen a keresett commit-nyom (görög/nyelvtani/glossza) nincs: a megvalósítás nem igazolt.
- **érinti-e a küszöbös lapokat:** nem (csak az olvasó vers-nézete, „C5-öt nem érint”).
- **gyökérok helye:** nem mérve (nyelvtani lista; fájl:sor a felmérésben).
- **javítási terv:** külön kis PR a Thayer–BDB merge UTÁN.
- **mérce/számláló:** a felmérés szerinti lefedettség (a felmérés táblája nem a repóban áll).
- **döntés-hivatkozás:** a szerkesztő, 2026-12-13: „Igen, mehet a merge után” (D25).
- **forrás:** `naplok/F241_IRANYITAS.md` D25 „Görög nyelvtani lista”.

## ab) F241-K33 — a 9.7 LXX-sorváltozat (ISTENTISZT, kárá)
- **állapot (2026-12-22, KU6-takarítás):** lezárva, nem lesz rá szükség: a mai mondat igaz; a KU9 elvethető
- **ok-azonosító:** nincs (új lapmondat, D7).
- **mi a hiba:** nem hiba; a mintaív 9.7-e (I:1411/I:1435, kárá) új, pont nélküli LXX-sorváltozatot kér, és a cellában három görög szó áll (ἐπικαλέω, καλέω, βοάω).
- **mért kiterjedés:** 1 lapmondat; a kárá LXX-cellájában 15/16 (a forrás szerint).
- **érinti-e a küszöbös lapokat:** igen mint lehetőség (ISTENTISZT-001, kárá); hibaként nem (az F285-be nem került).
- **gyökérok helye:** a 9. szakasz sablonsorai (`adat/lapgen_sablonok.tsv`, `s9.lxx.szokasos`).
- **javítási terv:** a 9.7 mintaként a szerkesztő elé, a három szó mérési szabályával, egy későbbi körben (D7).
- **mérce/számláló:** nincs.
- **döntés-hivatkozás:** F241-K33 (`var`); az integrátor, local_b40a6dd8, 2026-12-09.
- **forrás:** `naplok/F241_IRANYITAS.md` „Nyitott kérdések” F241-K33; `naplok/F285_kerdes.md` F241-K33; `naplok/F285_jelentes.md` 40. sor.

## ac) F241-K53 — TEREMT-002 B76: kézi olvasói mondat
- **állapot (2026-12-22, KU6-takarítás):** lezárva, nem lesz rá szükség: Ez a lap nincs a mai célok között.
- **ok-azonosító:** nincs.
- **mi a hiba:** a TEREMT-002 a B76-on áll; kézi olvasói mondat kell (F283); próza, a lap befagyasztott.
- **mért kiterjedés:** nem mérve.
- **érinti-e a küszöbös lapokat:** igen (a TEREMT-002 küszöbös lap); hogy a kiadás előtt kell-e, a forrás nem mondja; a MOTIVUM-HIV Jer 4:23/4:28 mondat a C5 H25-ben külön, kész.
- **gyökérok helye:** B76 (`adat/` olvasói mondat tábla); fájl:sor nem mérve.
- **javítási terv:** kézi olvasói mondat a próza gazdájától, a TEREMT-002 felolvasztásakor.
- **mérce/számláló:** nincs.
- **döntés-hivatkozás:** nincs (a sor `var`, üres válasz); a TEREMT-002 görög része külön: `NYITOTT_FELADATOK.md` N288.
- **forrás:** `naplok/F241_IRANYITAS.md` „Nyitott kérdések” F241-K53.

## ad) F241-K52 — árva munkafák törlése (üzemeltetés)
- **állapot (2026-12-22, KU6-takarítás):** lezárva, nem lesz rá szükség: Takarítás, a célhoz nem ad semmit.
- **ok-azonosító:** nincs (üzemeltetés; rokon: i)).
- **mi a hiba:** árva munkafák: `thayer-a10` (adag710), `competent-murdock`, `f275-sablon-osztalykapu`; a `betu-szin-valaszto` megtartandó (a távoli ág meglétét ellenőrizni). A törlés a szerkesztő szavát kéri.
- **mért kiterjedés:** 3 munkafa; a mai állapot nem mérve (a sor 2026-12-12-i; a munkafa-lista az átadó szerint 45).
- **érinti-e a küszöbös lapokat:** nem.
- **gyökérok helye:** nincs.
- **javítási terv:** a következő `/takaritas`: a beolvadt, tiszta, gazdátlan munkafák; a nem beolvadt elem érintetlen marad, a törlés a szerkesztő szavával.
- **mérce/számláló:** a három munkafa hiánya a `git worktree list`-ből.
- **döntés-hivatkozás:** `CLAUDE.md` „A szerkesztő dönt” (adat végleges törlése); F241-K52 (`var`).
- **forrás:** `naplok/F241_IRANYITAS.md` „Nyitott kérdések” F241-K52.

## ae) TEREMT-001: nulláról újraírás és első kiadás (C5-T1 (a) esetén)
- **állapot (2026-12-22, KU6-takarítás):** lezárva, összevonva: Ugyanaz, mint az F239 (TEREMT-001 cikk nulláról és 1. kiadás, U7).
- **ok-azonosító:** nincs (lap-tétel; TEREMT-001 küszöbös lap).
- **mi a hiba:** nem hiba; a TEREMT-001 sosem jelent meg (nincs `kiadasok.tsv`-sora), a DT816 szerint új cikként, nulláról készül újra; a kézi próza 4.10–4.11 ellentmond a lap generált adatának (TEREMT 896, a h)-ban).
- **mért kiterjedés:** 1 lap; 1 nyitott ellentmondás (TEREMT 896).
- **érinti-e a küszöbös lapokat:** igen, maga a küszöbös lap (befagyasztott kézi próza); a kiadás-első mérce a látható hibamentesség. A C5-T1 eldöntve (D32): a TEREMT-001 nem része ennek a kiadásnak, ezért kiadás utáni.
- **gyökérok helye:** a TEREMT-001 kézi próza (`motivumok/TEREMT-001.md`), `adat/lap_befagyasztas.tsv`.
- **javítási terv:** ha a szerkesztő a C5-T1 (a)-t választja (ajánlás): a TEREMT-001 első kiadása külön, lektorral; C5-T2 szerint a próza gazdája javít.
- **mérce/számláló:** `python eszkozok/d23_szamlalok.py --ok LAPON-BELUL-ELLENTMOND`: TEREMT 896 → 0; kiadas-sor a `kiadasok.tsv`-ben.
- **döntés-hivatkozás:** DT816 (befagyasztás); C5-T1 eldöntve (D32): TEREMT-001 nem része ennek a kiadásnak; C5-T2 csak a későbbi első kiadás előtt releváns.
- **forrás:** `archivum/F241_C5_LISTA_2026-12-14.md` 1., 5.3; `naplok/F241_orkesztrator_atado_2026-12-14_delelott.md` 1., 5.

## af) C5-H3 (b): a hamis párhuzam példái kánoni rendben mind az 1Móz 1-ből jönnek
- **állapot (2026-12-22, KU6-takarítás):** lezárva, nem lesz rá szükség: Nem téves, a változtatás új kérés volna.
- **ok-azonosító:** nincs (jóváhagyott példakorlát, D25).
- **mi a hiba:** a hamis párhuzam példái (HAMART-001 4.11: 1Móz 1:1, 1:2, 1:10…) kánoni rendben mind az 1Móz 1-ből jönnek, ami a szóalapú motívumnál „semmitmondó”.
- **mért kiterjedés:** a HAMART 4.11 hamis párhuzam darabszáma 2310 → 2289; a példák száma és a kiválasztás nem mérve.
- **érinti-e a küszöbös lapokat:** igen (HAMART-001 4.11), olvasói szempontból jelentés-szegény, nem téves.
- **gyökérok helye:** a példakiválasztás (`eszkozok/lapgen/`, a hamis párhuzam példalista); fájl:sor nem mérve.
- **javítási terv:** a C5-lista ajánlása: a példák maradnak a jóváhagyott példakorláttal; a kiválasztás változtatása új kérés, „most nem kell”.
- **mérce/számláló:** nincs.
- **döntés-hivatkozás:** D25 (példakorlát); C5-H3 (a szerkesztő elé megy, (b) ajánlás: nem most).
- **forrás:** `archivum/F241_C5_LISTA_2026-12-14.md` 5.1 C5-H3, 2.1 H11.

## ag) F241-K56 — a csere alapmódjának hatékonysága (három csere mérése)
- **állapot (2026-12-22, KU6-takarítás):** lezárva, nem lesz rá szükség: Belső folyamatmérés.
- **ok-azonosító:** nincs (folyamat).
- **mi a hiba:** nem hiba; a repóbeli átadó és a `handoff:handoff` mutató alapmódjának hatékonyságát három csere mérésével kell ellenőrizni.
- **mért kiterjedés:** két mért utód-sor áll (D29: ~125 ezer token, 0 kérdés, 3 pótolt tény; D30: ~131 ezer token, 0 kérdés, 3 pótolt tény; a délelőtti utód: ~131 ezer az első érdemi lépésig, 0 kérdés). A harmadik csere mérése a 3. csere után.
- **érinti-e a küszöbös lapokat:** nem.
- **gyökérok helye:** `CSAPDAK.md` „A csere alapmódja”, `.claude/agents/atirat-ellenor.md` (b) pont.
- **javítási terv:** három csere után összegzés (betájolás költsége, az utód kérdései, az utólag pótolt tények).
- **mérce/számláló:** `atirat-ellenor` (b) mérés cserénként.
- **döntés-hivatkozás:** a szerkesztő, 2026-12-13: „Igen, legyen ez a cserék alapmódja / de ellenőrizzük a hatékonyságot”.
- **forrás:** `naplok/F241_IRANYITAS.md` „Nyitott kérdések” F241-K56; D29, D30 „K56” sorok.

## ah) H0259 domén-sorrend nem determinisztikus az olvasóban
- **állapot (2026-12-22, KU6-takarítás):** lezárva, nem lesz rá szükség: az olvasó újraírása miatt; ami az új olvasóhoz hasznos, követelményként marad
- **ok-azonosító:** nincs (olvasó-szerver; hibaok-sor nem mérve).
- **mi a hiba:** az olvasóban a /1Moz/1/5 oldalon a H0259 Quantity és Frequency sora futásonként más sorrendben jelenik meg; az olvasói mérce tesztje csak figyelmeztet.
- **mért kiterjedés:** nem mérve (egy oldalon észlelve: /1Moz/1/5).
- **érinti-e a küszöbös lapokat:** nem (olvasó-szerver, nem lexikonlap).
- **gyökérok helye:** olvasó-szerver domén-sorrendezés; nem mérve.
- **javítási terv:** determinisztikus rendezés a domén-soroknál; nem mérve.
- **mérce/számláló:** az olvasói mérce-teszt (ma csak figyelmeztet).
- **döntés-hivatkozás:** D33 (a #1260 jelentéséből).
- **forrás:** a #1260 jelentése; `naplok/F241_IRANYITAS.md` D33.

## ai) teszt_ellenor_modell_or.py nem fut a CI-ben
- **állapot (2026-12-22, KU6-takarítás):** lezárva, nem lesz rá szükség: Belső tesztlefedettség.
- **ok-azonosító:** nincs (CI-lefedettség).
- **mi a hiba:** a `teszt_ellenor_modell_or.py` teszt nem fut a CI-ben (korábbi hiány; a #1258 ellenőri megjegyzése).
- **mért kiterjedés:** egy teszt; további nem mérve.
- **érinti-e a küszöbös lapokat:** nem.
- **gyökérok helye:** a CI-munkafolyamat tesztlistája; nem mérve.
- **javítási terv:** a teszt felvétele a CI-be; nem mérve.
- **mérce/számláló:** a teszt futása a CI-ben.
- **döntés-hivatkozás:** nincs (kiadás utáni tétel).
- **forrás:** a #1258 ellenőri megjegyzése; D33.

## aj) merge_kesz.py közvetlen hívásának kapuja
- **állapot (2026-12-22, KU6-takarítás):** lezárva, nem lesz rá szükség: Munkarendi szabály, a lapokra nem hat.
- **ok-azonosító:** nincs (folyamat, DT1071).
- **mi a hiba:** a DT1071 szerint a `merge_kesz.py`-t alügynök hívja, de gépi kapu a közvetlen hívásra nincs; az orkesztrátor 3 közvetlen hívása átlépte (a #1258 B része).
- **mért kiterjedés:** 3 közvetlen hívás (az átirat-ellenőrzés szerint).
- **érinti-e a küszöbös lapokat:** nem.
- **gyökérok helye:** a hook-bemenet `agent_id`/`agent_type` mezője; ennek igazolása még hiányzik.
- **javítási terv:** a mezők igazolása után hook-kapu a közvetlen hívásra.
- **mérce/számláló:** közvetlen hívások száma az átiratokban (`atirat-ellenor`).
- **döntés-hivatkozás:** DT1071; D33.
- **forrás:** a #1258 jelentése; az átirat-ellenőrzés (D33).

## ak) ALVIL-001 és TEREMT-002 generálhatósága
- **ok-azonosító:** nincs; ALVIL-001: ismétlés-kapu; TEREMT-002: B76.
- **mi a hiba:** a gyorsteszten egyik lap sem generálható. ALVIL-001: ismétlés-kapu (a kritérium részlete a Kivonat kézi prózájában is, 7/21). TEREMT-002: B76 (az 1Sám 12:21 indoklásának nincs olvasói alakja). Mindkettő kézi szöveget kér. A B47 a WIP-ágon megszűnt (`claude/f241-b47-alvil-teremt2`, `0c23dd65b`, motivum.py + eleje.py, b47_szamlalo 2 → 0).
- **mért kiterjedés:** 2 lap (ALVIL-001, TEREMT-002); a HODIT, KIRALY, MENNY más okú (forrásjegyzék → tematikus_lezart), küszöb alatt.
- **érinti-e a küszöbös lapokat:** igen, mindkettő küszöbös lap; a kiadás utánra kerül.
- **gyökérok helye:** az ismétlés-kapu (ALVIL-001); a B76 olvasói alak hiánya (TEREMT-002).
- **javítási terv:** kézi szöveg mindkét helyre kiadás után; a B47-ág a WIP.
- **mérce/számláló:** `b47_szamlalo`; a gyorsteszt generálhatósága.
- **döntés-hivatkozás:** a szerkesztő: „Nem, most kell”, „minden küszöb fölötti genárálhatósága most kell”, „token takarékosan oldjuk meg”, „csak gyorsteszt”, „ha azt mutatja generálható elfogadjuk, ha nem elrakjuk kiadás utánra”.
- **forrás:** `naplok/F241_B47_ALVIL_TEREMT2_allapot_2026-12-14.md` (a `claude/f241-b47-alvil-teremt2` ágon).

## al) a #1243 utáni glosszasodródás
- **ok-azonosító:** nincs; a pontcím-változástábla és a lapi glossza eltérése.
- **mi a hiba:** a glosszaszabály a használati címkét adja, ezért a lapi glosszák elsodródtak a pontcím-változástáblától (66 ítélet nélküli, 6 rosszabbra: H1869, H5221, H8354, H5922, H5927).
- **mért kiterjedés:** 168 lapi változás, 15 Strong.
- **érinti-e a küszöbös lapokat:** nem; a hat küszöbös lapon nem látszik.
- **gyökérok helye:** a glosszaszabály (a használati címkét adja), a #1243 után.
- **javítási terv:** a glossza igazítása a pontcím-változástáblához; WIP: `claude/f241-pontcim-glossza-1243` (`5c6a3c889`), az állapotfájl az ágon.
- **mérce/számláló:** `pontcim_mero.py --lapi --kapu`; az ítélet nélküli és a rosszabbra változott glosszák száma.
- **döntés-hivatkozás:** nincs (kiadás utáni tétel); D34.
- **forrás:** a pontcím-gazda és a #1266 ellenőrének jelentése; `naplok/F241_pontcim_glossza_1243_allapot_2026-12-14.md` (az ágon).

## am) a lapi pontcím-kapu nem fut a CI-ben
- **állapot (2026-12-22, KU6-takarítás):** lezárva, nem lesz rá szükség: Belső kapu; maga a romlás külön tétel.
- **ok-azonosító:** nincs (szabályhiány, CI-lefedettség).
- **mi a hiba:** a lapi pontcím-kapu (`pontcim_mero.py --lapi --kapu`) nem fut a CI-ben, ezért a #1243 regressziója nem bukott el.
- **mért kiterjedés:** egy kapu; további nem mérve.
- **érinti-e a küszöbös lapokat:** nem közvetlenül; a regresszió a hat küszöbös lapon nem látszik.
- **gyökérok helye:** a CI-munkafolyamat kapulistája.
- **javítási terv:** gépi kapu a CI-ben (kiadás után, vagy az al) javító PR-jával, ha olcsó).
- **mérce/számláló:** a kapu futása a CI-ben.
- **döntés-hivatkozás:** nincs (kiadás utáni tétel); D34.
- **forrás:** a pontcím-gazda és a #1266 ellenőrének jelentése (D34).

## an) ANTROP-001: a 9. Hatástörténet szakasz üres (hiányzó visszhang-bemenet)
- **ok-azonosító:** nincs (új; a reset utáni körben kap).
- **mi a hiba:** a friss ANTROP-001 lapon a „9. Hatástörténet: ókori fordítások és értelmezők” szakaszban a bevezető mondat (a Targum, a Vulgata és a Septuaginta szóválasztását ígéri) után nincs összevető tábla, az „Ókori értelmezők” alatt csak „A vizsgált helyekhez ez a szócikk nem közöl értelmező tanút.” A szerkesztő 2026-12-15: „teljesen elmaradt - ez komoly visszaesés”. (A kiadott 2. kiadásban a szakasz nem szerepelt.)
- **mért kiterjedés:** `adat/visszhang_megfelelok.tsv` (B38) és `adat/visszhang_tanuk.tsv` (B39): 0 ANTROP-001 sor (a HAMART-001 és az ISTENTISZT-001 együtt 197 sor a B38-ban).
- **érinti-e a küszöbös lapokat:** igen — ANTROP-001 (kiadandó új lap); blokkoló a kiadására.
- **gyökérok helye:** elsődleges: hiányzó bemenet — a B38/B39 kinyerése erre a motívumra nem futott (`adat/lapgen_bemenetek.tsv:54`, `:62`); másodlagos: az `s9.bevezeto` sablon (`adat/lapgen_sablonok.tsv:769`) feltétel nélkül kiíródik (`eszkozok/lapgen/megjelenites/md/hatastortenet.py:441-449`), a fordítási táblák hiányáról nincs mondat.
- **javítási terv:** (1) a visszhang-adat kinyerése az ANTROP-001-re, adatszinten, proveniencia-sorral (nem laponként); (2) generátorszinten az üres eset: feltételes bevezető vagy „nincs adat” mondat — új lapmondat, előbb minta a szerkesztő elé (D7).
- **mérce/számláló:** a B38/B39 ANTROP-001 sorainak száma > 0; a friss lapon a 9. szakaszban tábla vagy jóváhagyott üres-eset mondat áll.
- **döntés-hivatkozás:** D34 (a reset utáni kör).
- **forrás:** hibaok-kereső (Sonnet), 2026-12-15; a két olvasói átolvasás (`naplok/KULSO_CODEX_ANTROP-001_atolvasas_2026-12-14.md` 43., 51. sor).

## ao) a `proza_allitas.py` álpozitívja a tagadott szójelenlétre
- **állapot (2026-12-22, KU6-takarítás):** lezárva, nem lesz rá szükség: Egy hamis riasztás, nem akadályoz.
- **ok-azonosító:** nincs (új).
- **mi a hiba:** a „föld szava … nem a lánc szava” fordulatból a föld lánc-szavának (adámá, H0127) jelenlétét olvassa ki, és ELTÉR-t ad egy olyan versre, amelyben a mondat épp a hiányát mondja ki (Zsolt 74:20, a K106 jóváhagyott első alakja).
- **érinti-e a küszöbös lapokat:** nem blokkoló; az állításlista egy hamis jelzése.
- **forrás:** `naplok/F241_KI12_jelentes.md` „Követő”; felvétel: a kapitány, 2026-12-20.

## ap) az elfogadott pontosságok lejárata (E51)
- **állapot (2026-12-22, KU6-takarítás):** lezárva, összevonva: adat/terv_lepesek.tsv KU6 (e → KI13 jelölt; a maradék teendő a lista ap) pontjában áll): a pontcim sorban az adat/szamlalo_meresek.tsv-ben ma sincs lejárat, két ok lejárata 241/KU6; a regex már javítva (szamlalo_pontossag.py:111).
- **ok-azonosító:** `pontcim`, `BDB-GLOSSZA-ELSO-ALANY`, `SECE-HEBER-BETUCSERE`, `BDB-HIVATKOZAS-STRONG-NINCS`.
- **mi a hiba:** nem hiba. Az E51 ezeken az okokon a küszöb alatti pontosságot elfogadva kezeli (pontcim 0,28, DT1215; a másik három 0,39 / 0,18 / 0,16, DT1226), lejárattal. A pontcim elfogadásának nincs lejárata, ezért a kapu FIGYELMEZTETÉST ad rá.
- **teendő a KU6-ban:** (1) a pontcim `elfogadva` mezőjébe a lejárat (`lejárat: <szál>/<lépés>` vagy `N<szám>`), friss mérő TSV-vel (SEMA 2.101, diff-szabály); (2) a másik három ok lejárata `241/KU6`: a KU6 lezárása előtt a szűkítés (a KI16 családlistáján) elkészül, vagy új döntés kell, különben a KU6 lezárásakor az E51 HIBÁT ad.
- **apró kódlelet (az Opus-ellenőr, #1322, nem blokkoló):** a `_LEJARAT_RX` (`eszkozok/szamlalo_pontossag.py:111`, `\d+/\w+`) a kötőjeles lépésazonosítót csonkolja (`241/KU6-b` → `241/KU6`); a KU6-ban a regex `[\w-]+`-ra bővül, teszttel.
- **érinti-e a küszöbös lapokat:** nem (a kapu viselkedése).
- **döntés-hivatkozás:** DT1226 (a kapitány, F241 D41, 2026-12-20).
- **forrás:** KI13 (`claude/f241-ki13`); felvétel: a kiadás-gazda, 2026-12-20.
- **kiegészítés (2026-12-20, számláló-szűkítés, `naplok/F241_SZAMLALO_SZUKITES_jelentes.md`):** a `SECE-HEBER-BETUCSERE` elfogadása lezárva (szűkítés után 0,94, n=38; a kieső valódiak: aq)). A `BDB-GLOSSZA-ELSO-ALANY` szűkítése nem készült el: a formai szabály a holdouton 0,67 (n=3), a megkülönböztetés ítélet; a kapitány döntése (2026-12-20): az elfogadás (0,39, lejárat `241/KU6`) marad, a KU6-on ítéletes (nem formai) útként újragondolandó. A `BDB-HIVATKOZAS-STRONG-NINCS` és a `pontcim` változatlan.

## aq) SECE: a számláló-szűkítésen kívül eső valódi betűcserék
- **ok-azonosító:** `SECE-HEBER-BETUCSERE` (adathiba a nyers forrásban, `konkordancia/SECE_G_teljes.tsv` `Hebrew:` mező).
- **mi a hiba:** a SECE héber megfelelője egy betűben elírt. A számláló a szűkítés óta (BETUPAR, a kapitány döntése, 2026-12-20) csak a javítótáblában legalább ötször javított párokat (ע/א, ב/ו, ט/ת, ס/ש) számolja. Ezeket a számláló ma nem látja: többségük más betűpárral íródott; a G3182 helyes alakja (רוה, ב/ו) engedett pár, de G3182-vel címkézett רוה Macula-token nincs. Nem tűnhetnek el: javításra várnak.
- **mért kiterjedés:** 22 tétel (eredetileg 23; a G3568 עָטָה ~ עתה a #1330 1. javítóköre, 2026-12-21 óta a számlálóban hibaként áll, ezért innen kikerült) a 171 név szerint nyitott tétel teljes Sonnet-ítéletéből (`naplok/F241_SZAMLALO_SZUKITES_SECE_171_itelet.tsv`, VALÓDI, a párszabályon kívül): G0402 עָלַע ~ עלה; G0444 אֵיד ~ אחד; G1157 רֹאשׁ ~ רוש; G1529 זִיו ~ זיז; G1614 חָיָה ~ היה; G1994 חָשַׁב ~ ישב; G2064 יָאַשׁ ~ יאל; G2064 עָוָה ~ הוה; G2192 עָמַד ~ עמה; G2347 מְגוּרָה ~ מצורה; G2476 גָּבָהּ ~ גבל; G2478 עָצָב ~ עצם; G2597 נָדַד ~ רדד; G2597 רָדַף ~ רדד; G2799 בָרַךְ ~ בוך; G2992 זֵר ~ הר; G3182 רָבָה ~ ראה; G3708 נָלָה ~ אלה; G3936 שָׁקַל ~ שתל; G4088 מָרָא ~ מרה; G4169 מָן ~ מי; G4531 רָחֵק ~ רחף. Az ellenőr szerint több helyen a helyes alak nem a Macula-lemma (G3182: רוה; G2597: רדה; G3708: גלה): a javított alak tételenként eldöntendő.
- **érinti-e a küszöbös lapokat:** nem. A HAMART-001 és az ISTENTISZT-001 mai lapján (cc5b71779) SECE-blokk csak a G1311, G2671, G5351, G5356, ill. a G1941 szónál áll; az 56 valódi közül egyik sem (D51-ellenőrzés: 0).
- **gyökérok helye:** adat: a javítás az `adat/sece_javitas.tsv` sora (B82). A számláló sorrendhibája a #1330 1. javítókörében (2026-12-21) javult: a BETUPAR-ág a következő egybetűs szomszédra lép, így a G3568 a számlálóban áll; a többihez a számlálót nem kell bővíteni.
- **javítási terv:** tételenként a javított alak a bizonyítékkal, kétkezes bevitellel (mint a 2026-12-19-i 50 javításnál); utána a `sece_betucsere_itelet.tsv` érintett `nem_eldontheto` sora kikerül.
- **mérce/számláló:** a javítás után az `adat/sece_javitas.tsv` sorai; a számláló e párokra nem mér.
- **külön kérdés (a kapitány, 2026-12-20):** az S1-kizárás a később álló, engedett párú Macula-szomszédot is nézze-e? 8 jelöltet az ábécében első szomszéd S1-re ejt, pedig van engedett párú szomszédja: G0654 נָתַשׁ (נטש), G0868 פָּתַר (פטר), G1272 פָּאַר (פער), G1808 עוּר (עבר), G2270 שֹׁקֶת (שקט), G2983 קָרָא (קרע), G4531 מוּת (מוט), G5329 פֶּרֶס (פרש); mérés: a #1330 1. ellenőrzése, `D:\Claude\scratch-szuk\sece\szomszed.py`.
- **döntés-hivatkozás:** a kapitány, 2026-12-20 („a kieső valódi hibák nem tűnnek el … a KU6-listára kerüljenek”).
- **forrás:** `naplok/F241_SZAMLALO_SZUKITES_jelentes.md`; felvétel: a számláló-szűkítés gazdája, 2026-12-20.

## ar) BDB-fa: a sorbelső fej és a ki nem bontott törzs nem csomópont (a fán kívüli 2.29-pont 440 → 946)
- **ok-azonosító:** nincs (tesztbukás; ismert-bukás sor: `adat/ismert_helyi_bukasok.tsv`, `teszt_bdb_tagolas.py` `ValodiAdat.test_repo_szintu_regresszioor`).
- **mi a hiba:** a 43290e331 (F197 N212) óta a 2.29 pontjai pontosabbak, és ez megmutatja a fa hiányzó csomópontjait.
  - Fán kívüli pont: 440 → 946. A `-/1` útvonal 388 sor; az érintett szócikkek száma 35 → 173.
  - Példák: H0349, sorbelső fej (N144); H1984, Hithpa'el/Hithpo'el.
- **mért kiterjedés:** 946 fán kívüli pont (`python eszkozok/teszt_bdb_tagolas.py`); a mérés a MiniMax-é (`naplok/F241_KU6_kis_csomag_jelentes.md` m)).
- **érinti-e a küszöbös lapokat:** a javítás érintheti: a fán kívüli pont az olvasóban és a kártyán „nem azonosítható” jelöléssel jelenik meg. Ezért a KI21 után jön.
- **gyökérok helye:** `eszkozok/bdb_tagolas.py` (`szeletelo_alak`/`fa()`): a sorbelső fej legyen csomópont. A H1984-típus adatoldali döntés (2.29/2.30).
- **javítási terv:** fa-javítás a 2.30 és a 440-es küszöb változatlanul hagyásával; utána a hat küszöbös lap és a B19 referencia-ellenőrzés; az ismert-bukás sor ezzel megszűnik.
- **mérce/számláló:** `python eszkozok/teszt_bdb_tagolas.py` `test_repo_szintu_regresszioor` zöld (≤ 440).
- **döntés-hivatkozás:** a kapitány, 2026-12-21: „A `bdb_tagolas.py` fa-javítása külön KU6-tétel, a KI21 után, mert a lapot is érintheti.”
- **forrás:** PR #1340; felvétel: a MiniMax-gazda, 2026-12-21.

## as) VERSSZAM: a fő BDB-ág MT-kulccsal keres a Károli-kulcsú TAHOT-ban
- **állapot (2026-12-22, KU6-takarítás):** lezárva, nem lesz rá szükség: Csak elméleti kockázat egy mérőben.
- **ok-azonosító:** `VERSSZAM-ELIRAS-IDEZET` (látens; a #1340 újraellenőrzése).
- **mi a hiba:** a `eszkozok/d23_szamlalok.py` fő `bajos`-ciklusa (kb. 578. sor) a BDB-fej MT-versét a Károli-kulcsú TAHOT-ban keresi. Ahol az MT és a Károli számozás eltér, álpozitívot vagy álnegatívot adhat. Az örökölt ágat a #1340 már Károli-versre tette, a fő ágat nem.
- **mért kiterjedés:** a három alaplap 13 Strongján ma csak a H7121 Hós 4:4-et adja, és az valódi; a teljes táblán nem mérve.
- **érinti-e a küszöbös lapokat:** nem (számláló).
- **gyökérok helye:** `eszkozok/d23_szamlalok.py`, a fő ág; a minta a #1340 örökölt ágának Károli-egyeztetése.
- **mérce/számláló:** fixture, ahol MT ≠ Károli; `python eszkozok/teszt_d23_szamlalok.py`.
- **döntés-hivatkozás:** a kapitány, 2026-12-21 (a három látens kockázat a listára).
- **forrás:** PR #1340, újraellenőrzés; felvétel: a MiniMax-gazda, 2026-12-21.

## at) VERSSZAM: az üres `karoli_vers` némán kimarad
- **ok-azonosító:** `VERSSZAM-ELIRAS-IDEZET` (látens).
- **mi a hiba:** a 2.29 (`adat/bdb_vers_jelentes.tsv`) 2009 örökölt fej-sorából 14-nek üres a `karoli_vers` mezője.
  - 12 esetben a `vers_feloldas` is üres; 2 `nem_letezo_vers`: H1969 Ez 29:40, ami valószínű könyvöröklési hiba, és H4679 1Sám 23:29, ami angol számozás.
  - A számláló ezeket jelzés nélkül átugorja.
- **mért kiterjedés:** 14 sor; a három lap Strongjai között egyik sincs.
- **érinti-e a küszöbös lapokat:** nem.
- **javítási terv:** a kihagyás név szerinti „nem mérhető” sor legyen; tartalékként a `konkordancia/Karoli_versmegfeleltetes.tsv`.
- **mérce/számláló:** teszt: az üres `karoli_vers` sor a kimenetben „nem mérhető”-ként áll.
- **döntés-hivatkozás:** a kapitány, 2026-12-21.
- **forrás:** PR #1340, újraellenőrzés; felvétel: a MiniMax-gazda, 2026-12-21.

## au) VERSSZAM: a 2.29 `poz` koordinátája +2-vel eltolódhat (H7225)
- **állapot (2026-12-22, KU6-takarítás):** lezárva, nem lesz rá szükség: Nulla téves eredmény.
- **ok-azonosító:** `VERSSZAM-ELIRAS-IDEZET` (látens).
- **mi a hiba:** a fej-hatókör szabálya (`poz < a fejrész hossza`) a 2.29 `poz` mezőjét a nyers BDB-szöveghez méri.
  - 2003 sorban egyezik, 6 sorban (mind H7225) +2-vel elcsúszik, valószínűleg a `lapit` miatt.
  - A határ közelében ez téves kiejtést adhat; ma egyik sor sem vált oldalt.
- **mért kiterjedés:** 6 sor (H7225); 0 téves döntés.
- **érinti-e a küszöbös lapokat:** nem.
- **gyökérok helye:** a 2.29 `poz` és a számláló szövegnormalizálása (`lapit`).
- **mérce/számláló:** teszt a H7225 eltolt soraira, a határ közelében.
- **döntés-hivatkozás:** a kapitány, 2026-12-21.
- **forrás:** PR #1340, újraellenőrzés; felvétel: a MiniMax-gazda, 2026-12-21.

## av) A gazdaindító váz tervlépésnél az általános `/elteres` K-sort írja a terv ellenőrzési rendje helyett
- **állapot (2026-12-22, KU6-takarítás):** lezárva, nem lesz rá szükség: Már egy másik feladat viszi.
- **ok-azonosító:** nincs (folyamathiba; nem lapszöveg-ok).
- **mi a hiba:** a `.claude/commands/gazda-indit.md` 7. pontja minden indításra ugyanazt a menetsort adja („újraellenőrzés a különbségre; a körkorlát az /elteres K-szabálya”).
  - Jóváhagyott terv lépésénél a terv saját ellenőrzési rendje az irányadó. Itt ez a `naplok/F241_KI16_TERV_2026-12-21.md` 6. pontja és a D46 4.: egy kör, újraellenőrzés nélkül, a bizonyíték a teszt és a számláló.
  - Eset (2026-12-21): a KI16 két gazdabriefje a K=2-t írta. A mérő-gazda ezért újraellenőrzést és második javítókört futtatott (#1351–#1353), a kapitány pedig a #1353-at egy fölösleges újraellenőrzés után olvasztotta be.
- **mért kiterjedés:** 2 brief, 3 fölösleges újraellenőrzés, 1 túlkör (KI16.1).
- **érinti-e a küszöbös lapokat:** nem (folyamat).
- **gyökérok helye:** `.claude/commands/gazda-indit.md` 7. pont. Az `eszkozok/inditas_fugges_or.py` csak a `Függés:` sort nézi, a menetsort nem.
- **mérce/számláló:** a váz 7. pontja két esetre bomlik.
  - Tervlépésnél vagy tasknál (`adat/terv_lepesek.tsv`, `adat/terv_taskok.tsv`) a `Menet:` sor a terv ellenőrzési rendjének helyére hivatkozik.
  - Terv nélküli indításnál marad az általános sor.
  - Kapu az `inditas_fugges_or.py`-ban: ha a `Függés:` sor tervlépésre hivatkozik, a prompt nem tartalmazhatja az általános `/elteres` K-sort, viszont kell benne egy `Menet:` sor a terv rendjének helyével. A teszt a két esetre.
- **döntés-hivatkozás:** a szerkesztő, 2026-12-21: „Kiadás utánra. A terven maradunk.”; a felvételre: „Kiadás utáni tételek”.
- **forrás:** a kapitány (2026-12-21 este), a KI16-gazdák indítása; `naplok/F241_IRANYITAS.md` D46 4.
- **előrehozva:** a szerkesztő, 2026-12-21: „Most csináljuk meg. A tervező tervezze meg Teams kivitelezésre. Ahogy az előző menetet is. A végrehajtást egy másik Kapitány intézi.”; „minden tételét”. Hely: KU12 (`naplok/F241_KU12_TERV_2026-12-21.md`; `naplok/F241_IRANYITAS.md` D54), task: KU12.2.
- **lezárva** (2026-12-22): KU12.2 (#1370); a hook a tervlépésnél a Menet-sorban a terv útját kéri (élesben is elutasított egy indítást).

## aw) A `terv-futtat` skill taskindító módja a task-tábla soraiból
- **állapot (2026-12-22, KU6-takarítás):** lezárva, nem lesz rá szükség: Már egy másik feladat viszi.
- **ok-azonosító:** nincs (eszközhiány).
- **mi a hiba:** a `.claude/commands/terv-futtat.md` és az `eszkozok/terv_futtat.py szabad` lépésszinten adja az indító mezőket. A task-tábla (`adat/terv_taskok.tsv`: `modell_effort`, `ellenorzo`, `irhato`, `fugg`) viszont egy gazda teljes indításához elég adatot hordoz. A 2026-12-21-i KI16-indításnál a kapitány kézzel állította össze a briefet. Négy hiba lett belőle:
  - az általános menetsor került a briefbe (av);
  - a `Függés:` sor rossz alakja miatt az első `start_session` elbukott;
  - a high effortot az app indításkor nem alkalmazta, utólag a `set_session_effort` kellett;
  - a saját session-azonosítót a címzett-sorhoz a `list_sessions` nem adja, a `CLAUDE_CODE_HOST_SESSION_ID` környezeti változóból kellett kiolvasni.
- **mért kiterjedés:** 1 indítás, 4 kézi pótlás.
- **érinti-e a küszöbös lapokat:** nem (folyamat).
- **gyökérok helye:** `.claude/commands/terv-futtat.md`, `eszkozok/terv_futtat.py` (`szabad`).
- **mérce/számláló:** a `terv_futtat.py szabad <szál> --taskok` gazdánként előállítja:
  - a `title`, `model`, `effort` és `prompt` mezőt;
  - a lépésre hivatkozó `Függés:` sort;
  - a terv rendjére hivatkozó `Menet:` sort;
  - a címzettet a saját session-azonosítóval.

  A skill a hívás után kiadja a `set_session_effort` lépést. Az `av` egyszerre zárul vele.
- **döntés-hivatkozás:** a szerkesztő kérdése, 2026-12-21: „Javaslatod új skillre vagy agenetr?”; a felvételre: „Kiadás utáni tételek”.
- **forrás:** a kapitány (2026-12-21 este).
- **előrehozva:** a szerkesztő, 2026-12-21: „Most csináljuk meg. A tervező tervezze meg Teams kivitelezésre. Ahogy az előző menetet is. A végrehajtást egy másik Kapitány intézi.”; „minden tételét”. Hely: KU12 (`naplok/F241_KU12_TERV_2026-12-21.md`; `naplok/F241_IRANYITAS.md` D54), task: KU12.3.
- **lezárva** (2026-12-22): KU12.3 (#1372), javítás #1385; mért: kézi pótlás 4 → 1, hook-elutasítás 1 → 0, a leghosszabb indító prompt 6057 → 1457 karakter (`naplok/F241_KU12_jelentes.md`).

## ax) `terv_futtat.py kesz --pr <szám>`: a kész-jelölés alapja és munkafája magától
- **állapot (2026-12-22, KU6-takarítás):** lezárva, nem lesz rá szükség: Már egy másik feladat viszi.
- **ok-azonosító:** nincs (eszközhiány).
- **mi a hiba:** a `kesz` parancs a munkafa és az `--alap` (alapból `origin/main`) különbségét veti össze a task `irhato` mezőjével.
  - A fő munkafából futtatva a nem követett régi fájlok „írhatón kívül” bukást adnak.
  - Beolvasztás után az `origin/main` alappal „a saját írható fájl nem változott”.
  - A helyes futás kézzel ennyi: tiszta, leválasztott worktree, `--alap <merge>^1`.
  - Eset: a KI16.3 (#1353) kész-jelölése kétszer elakadt, a harmadik futás KÉSZ.
- **mért kiterjedés:** 1 task, 2 téves NEM.
- **érinti-e a küszöbös lapokat:** nem (folyamat).
- **gyökérok helye:** `eszkozok/terv_futtat.py` `kesz_parancs` és a merge-base számítása.
- **mérce/számláló:** a `--pr <n>` a PR merge-commitjából számolja az alapot (`<merge>^1`), és a HEAD helyett a merge-commitot méri. A nem követett fájlokat figyelmen kívül hagyja. A teszt a beolvadt PR-ra KÉSZ-t, a nem írható fájlt érintő PR-ra NEM-et ad.
- **döntés-hivatkozás:** a szerkesztő, 2026-12-21: „Kiadás utáni tételek”.
- **forrás:** a kapitány (2026-12-21 este), a KI16.3 kész-jelölése.
- **kiegészítés (2026-12-21, éjjel):** a `kesz` a munkafa-változást is számolja, így a beolvasztás utáni táblapótlás (`irhato`) maga is „írhatón kívül” NEM-et ad; kézi kerülő: `git update-index --skip-worktree adat/terv_taskok.tsv` a leválasztott worktree-ben.
- **előrehozva:** a szerkesztő, 2026-12-21: „Most csináljuk meg. A tervező tervezze meg Teams kivitelezésre. Ahogy az előző menetet is. A végrehajtást egy másik Kapitány intézi.”; „minden tételét”. Hely: KU12 (`naplok/F241_KU12_TERV_2026-12-21.md`; `naplok/F241_IRANYITAS.md` D54), task: KU12.1.
- **lezárva** (2026-12-22): KU12.1 (#1369); a `kesz --pr` a beolvadt PR-ra kézi alap nélkül fut.

## ay) Kontextusbecslés, gépi erőforrás és a taskon belüli szétosztás a task-táblában; token-mérés
- **állapot (2026-12-22, KU6-takarítás):** lezárva, nem lesz rá szükség: Már más feladatok viszik.
- **ok-azonosító:** nincs (eszközhiány).
- **mi a hiba:** a task-tábla nem mondja meg, mennyi kontextust visz egy task, és hogy kizárólagos gépi erőforrást (VPS-lapgen, nehéz helyi futás) használ-e.
  - A gazda csere-pontját és a párhuzamosan indítható taskokat ezért a kapitány fejből becsli.
  - Az alágensek teljes jelentése a gazda kontextusába kerül.
  - A taskonkénti token-felhasználást eddig nem mértük, így a ×1,7-es becslésnek és a megtakarításnak nincs mért alapja.
- **mért kiterjedés:** nem mérve; az alapmérés a KU12.4 (a KI16 és a KU11 sessionjein).
- **érinti-e a küszöbös lapokat:** nem (folyamat).
- **gyökérok helye:** `adat/terv_taskok.tsv` (SEMA 2.104), `eszkozok/terv_futtat.py` (`szabad`), `eszkozok/keret_meres.py`, a `kodolo-sonnet`, `szamlalo-ellenor` és `fuggetlen-ellenor` alágens-definíciója.
- **mérce/számláló:** négy rész, a KU12-terv taskjai szerint.
  - (1) `kontextus_becsles` oszlop (a mért csúcs ×1,7, legfeljebb 300k), és a futtató kiírja belőle a gazda csere-pontját: KU12.5, KU12.6.
  - (2) `gep_eroforras` oszlop (`-`, `vps-lapgen`, `c-lemez`); kizárólagos erőforrásból egy task kerül egy halmazba: KU12.5.
  - (3) Az alágens teljes jelentése fájlba megy, a gazdához legfeljebb 5 sor: KU12.7 (Workflow nélkül); a taskon belüli szétosztás Workflow-val: KU14.1, a KU13 igenje után.
  - Mérés: `keret_meres.py --taskok` sessionenként és alágensenként, `naplok/KU12_meres/task_kontextus.tsv`; előtte KU12.4, utána KU12.8.
- **döntés-hivatkozás:** a szerkesztő, 2026-12-21: „Most csináljuk meg.”; „minden tételét”; a terv jóváhagyása és a KU13 igenje: „Elfogadom a tervet. Mehet végrehajtásra a kapitánynak. Most a 60% keret felett is , mivel van két ingyen reszet.” (D54).
- **előrehozva:** egyből a KU12-be és a KU14-be került (`naplok/F241_KU12_TERV_2026-12-21.md`).
- **forrás:** a tervező (Plan, xhigh) KU12-terve, 2026-12-21; a kapitány.
- **lezárva** (2026-12-22): KU12.4 (#1371), KU12.5 (#1374), KU12.6 (#1381), KU12.7 (#1382), KU12.8 (#1383), KU14.1 (#1386: Workflow taskonkénti jóváhagyással; mért próba nincs, a szerkesztő: „nincs mért próba.”).

## az) A `hibaokok.tsv` `lanc_pont` értékkészletében nincs forrásréteg-érték
- **állapot (2026-12-22, KU6-takarítás):** lezárva, nem lesz rá szükség: Belső besorolás, egyetlen sor.
- **ok-azonosító:** PROZA-TENY.
- **mi a hiba:** a SEMA 2.88 értékkészlete (`nyers` · `konverzio` · `tabla` · `generator`) a forrásprózában álló hibát nem tudja jelölni; a PROZA-TENY sora ezért `generator`, a `leiras` végén megjegyzéssel.
- **mért kiterjedés:** 1 ok-sor.
- **érinti-e a küszöbös lapokat:** nem (belső tábla).
- **gyökérok helye:** `adat/SEMA.md` 2.88; az E49 értékkészlet-ellenőrzése.
- **mérce/számláló:** új `forras` érték; a PROZA-TENY sora átírva; az E49 teszt.
- **döntés-hivatkozás:** a kapitány, 2026-12-21 (a felhatalmazással): „maradhat generator … a séma bővítése KU-tétel, kiadás utánra”.
- **forrás:** a KI16.5 mérő-gazda kérdése (#1360).

## ba) Az E56 kapunak nincs kijárata hibás alap-táblánál
- **állapot (2026-12-22, KU6-takarítás):** lezárva, nem lesz rá szükség: Ma nulla eset.
- **ok-azonosító:** nincs (kapu).
- **mi a hiba:** hibás alap-tábla vagy hibás `kesz` esetén a javító PR is ugyanahhoz az alaphoz mérődik (`eszkozok/lap_hibaszam.py`, a #1359 Opus-körének E7-e).
- **mért kiterjedés:** ma 0 eset (az alap-tábla hibátlan).
- **érinti-e a küszöbös lapokat:** nem közvetlenül.
- **gyökérok helye:** `eszkozok/lap_hibaszam.py`, a `--kapu` alap-ellenőrzése.
- **mérce/számláló:** ha az alap hibás, a PR táblája legyen hibátlan, F3 csak az új hibára; teszt hibás alappal.
- **döntés-hivatkozás:** a kapitány, 2026-12-21 (a felhatalmazással): E7 → KU6, kiadás utánra.
- **forrás:** a #1359 független ellenőrzése (`naplok/F241_KI16_jelentes.md`).

## Teljességi összevetés (2026-12-14)

63 forrástétel, ebből 17 már szerepelt (a–k), 22 pótolva (l–ag), 24 nem kiadás utáni; utána 4 új tétel (ah–ak) került be.

### (C) Nem kiadás utáni tételek (blokkoló, kész vagy elvetett)

| # | forrástétel | besorolás | indok (egy szó) | forrás |
|---|---|---|---|---|
| C1 | #1224 pontcím (a blokkoló rész) | blokkoló | kiadás előtt | átadó 4.; D31 |
| C2 | K37-kritérium (5Móz 28:18, ág `claude/f241-k37-kriterium`) | blokkoló | kiadás előtt | D31 „K37 (C)”; C5-lista 6. |
| C3 | #1237 Károli-szótári alak | kész | bent (#1254 a K54-mérés) | átadó 3.; K54 karoli jelentés |
| C4 | 13 egység vonzat-jegyzet a glossza helyén (H7121, ISTENTISZT) | blokkoló | kiadás előtt | D31 „Talált hibák”; átadó 4. |
| C5 | a 121 „-ról” egység közül 1 a kiadott HAMART-001-en (H8074 BDB8796 Qal/1) | blokkoló | kiadott lap | átadó „Frissítés” |
| C6 | #1243 (beolvadt 2026-12-14 15:12:42Z) HU-ILLESZT-SZEMELYJEL | PR, merge-sor | a #1224 után | átadó 3., 5. |
| C7 | #1247 GK-01 (B83 jegyzék-rés) | beolvadt, nem blokkol | 2026-12-14 09:47:32Z | átadó 3.; GK01 felmérés |
| C8 | #1248 DB-frissesség kapu (`db_friss_or.py`) | kész, beolvadt | 2026-12-14 09:51:26Z | átadó 3.; D31 „VPS-DB” |
| C9 | K54-újramérés-2 (#1249) és K54 bekötés | kész | bent | átadó „Frissítés” |
| C10 | H7655 „Dan” hiánya (`forras_javit.py` horgony) | kész | #1236 | D31 „Talált hibák”; `git log` |
| C11 | MOTIVUM-HIV Jer 4:23/4:28 olvasói mondat; GK27-HIANY-ELFEDES | kész | `kesz` (2 → 0) | D31; `hibaokok.tsv` |
| C12 | HELYSZAM 4.10 új lapmondat (D7) | kész | jóváhagyva | D30 „HAMART 4.10” |
| C13 | LAPON-BELUL-ELLENTMOND HAMART 408/486 | blokkoló | a C5-ben (K37) | C5-lista 6.; hibaokok |
| C14 | `teszt_bont.py` 3 bukás (N301) | kész | #1235 (a sor még nyitott az `NYITOTT_FELADATOK.md`-ben) | `git log` 8988e325d, f8a2c925a |
| C15 | N297 BDB-KONYVFELOLDAS: 6 hely (H8319, H3063, H4480, H5186, H5930, H7725, H7760) | kész | #1228 (a H5462 a h)-ban; az N297 szövege elavult) | HAROM_OK_TERV; `hibaokok.tsv` |
| C16 | G3796 sz3 „עבר עת” forráshiba-gyanú | kész | T5 sor `szotar_hu_javitas.tsv` 1449 | D29 jegyzet; `git grep` |
| C17 | K49 ANTROP-001 határ-bekezdés | döntve | DT1148 (a szerkesztőé: DT938) | `DONTESEK.md` |
| C18 | K55 verstartomány „nem idézi” | kész | DT1184, kód bent | `DONTESEK.md`, `kartya_lap.py` |
| C19 | push_or `2>&1 | tail` hamis tiltás; KONTEXTUS-850 920/970 ezer | kész | #1221 (`ef9759e3a`) | D27 jegyzet; `git log` |
| C20 | Batch API; Codex-folytatás/T4-bírálat; Thayer-plafon; `/takaritas`; Codex-kapu mellékhatása | elvetett/kész | nem fut / lezárt / „Maradjon a kapu” | D29, D30 |
| C21 | K57 végső main-futás, Codex-minta, K50/C5, C5-T1, összevont C5, új kiadás | blokkoló | maga a kiadás | átadó 4., 5., 7.; D31 |
| C22 | K54 sor a „Nyitott kérdések” táblában (`var`) | kész | megvalósítva; a tábla állapota elavult (K49, K54, K55 is `var`) | `F241_IRANYITAS.md` |
| C23 | N302 (Károli számláló bővítés a teljes lexikonra) | kész | N315 (a) része elvégezve | N315 szövege |
| C24 | a Codex-lelet a #1226 kiadási módról (10 pont) | leíró | a bukás-ok a GK27-HIANY-ELFEDES (kész) és C5-lista | `KULSO_CODEX_kiadasi_mod_1226_2026-12-14.md` |

**Kívül hagyva (nem F241-tagú, nem 12-13/14-i):** N288–N295 (2026-12-09/10, TEREMT-002 görög rész, N289 kiadott lapok olvasói átolvasása, N290 előrenéző folyamat, N291 Károli-háló blokklista, N292 doku-PR szkript, N293–N295 BDB/Thayer maradékok) és a függő hook-javaslat (`set_session_model`, 2026-12-10). Ha a szerkesztő „semmi nem maradhat ki” alatt ezeket is érti, külön kört kérnek; a besorolásuk nem ennek az összevetésnek a része.

### Régi foltok gyökérjavítása (KU-tétel, F241 KI16-K, 2026-12-22; a szerkesztő: „Igen, add át”)
A kapu (E49) az új foltot kizárja, a régiek gyökérjavítása kiadás utáni:
- **BDB-ZAROJEL** (519 besorolatlan kivétel, az ok `nyitott`): második BDB-digitalizálással való összevetés;
- **versmegfeleltetés** a BDB-KONYVFELOLDAS-hoz (201 találat, 198 kivételsor) és a `KEZI_HIVATKOZAS`-hoz;
- a maradék **KEZI-sorok**, amelyeket a BDB-beolvasztás nem old meg.

### Karbantartási megjegyzések (nem tételek)
- A `NYITOTT_FELADATOK.md` N301 és N297 szövege elavult (C14, C15); az N300 helyi állapota nem mérve (y).
- A `F241_IRANYITAS.md` „Nyitott kérdések” táblájában a K49, K54, K55, K57 még `var`; a K49 (DT1148), K54 (kész), K55 (DT1184) lezárható, a K57 folyamatban.
- A `nyitott/uj/` mappa a mainen nincs; a 10 ágon álló `nyitott/uj/*.md` tartalma a mainnel azonos (a diff üres), tehát új, el nem vitt N-helyőrző ott nincs.
