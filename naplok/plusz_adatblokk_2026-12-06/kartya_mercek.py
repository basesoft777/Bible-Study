"""Plusz-adatblokk felmérés (2026-12-06): a 82 adatkártya öt mérce-sora és rangsora, egy helyen.

A számok forrása: `tabla_profil.tsv`, `blokk_meres.out`, `forditas_lefedes.py`, `karakter_meres.out` (ugyanebben a
mappában), és a 2026-12-06-i plusz-felmérés naplója (`naplok/PLUSZ_FELMERES_HEBER_GOROG_2026-12-06.md`, jelölve: [P]).
A „megkülönböztet” oszlop a webes összevetés sorára (W1–W18, a napló 3. pontja) vagy a plusz-dokumentum
versenytárs-térképére ([D], a #900 1. pontja) hivatkozik. Érték: 1–3 (mit ad a ma ingyen elérhetőhöz képest);
kész: a ma megjeleníthető rész aránya. Munka: session-óra ×1,7, USD ×1,7 (a fordítási ráta: Thayer, 25,1 USD /
millió karakter, `karakter_meres.out`).
Használat: python kartya_mercek.py > kartya_mercek.md   (a markdown-táblák és a darabszámok)
"""
import sys
from collections import Counter
sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

# (id, oszlop, mit kap, mennyi H / G, megkülönböztet, megjeleníthető, munka, érték, kész)
K = [
    # --- vers oszlop: vers.*
    ('vers.karoli', 'vers', 'a Károli-fordítás verse', 'ÓSZ 23 204, ÚSZ 7 954 vers (100%)',
     'nem: ingyen sok helyen (szentiras.hu, W11)', 'közkincs; ingyenes', '0 (kész)', 1, '100%'),
    ('vers.versszamozas', 'vers', 'a vers száma a héber (MT) és az angol (KJV) Bibliában', 'ÓSZ 23 195 sor; ÚSZ nem kell',
     'részben: a STEPBible TVTMS angolul ad megfeleltetést, Károli–MT-t senki [D]', 'CC0 + saját; ingyenes',
     '0 (kész); a 956 igazolt eltérés javítása a próbalap után tervezett (IRANY)', 2, '100%'),
    ('vers.lxx_versszam', 'vers', 'a vers helye a Septuagintában', 'ÓSZ 24 232 sor, 23 204 vers (100%)',
     'részben: angol szoftverben van, magyarul nincs (W4)', 'CC BY 4.0 + saját; ingyenes', '0 (kész)', 1, '100%'),
    ('vers.heber_csempe', 'vers', 'a héber szöveg szavanként, átírással', 'ÓSZ 23 204 vers (100%); ÚSZ —',
     'nem: ingyen angolul (STEPBible, Bible Hub, W2)', 'CC BY 4.0; ingyenes', '0 (kész)', 1, '100%'),
    ('vers.lxx_csempe', 'vers', 'a Septuaginta görög szövege', 'ÓSZ 22 821 vers (98,3%)',
     'nem: ingyen (szentiras.hu Rahlfs, W4)', 'CC BY 4.0; ingyenes', '0 (kész)', 1, '98%'),
    ('vers.par', 'vers', 'a Károli szava mellett az eredeti szó és Strong-száma', '598 715 pár; a tartalmas héber szavak 95,9%-a, a görög 95,3%-a (névelő nélkül); pontosság 94,5% / 97,1% [P, F172]',
     'igen: magyarul szavanként csak a Biblia-Felfedező, az is csak ÚSZ-igazolt (W1)', 'CC BY 4.0 (nyílt adat); ingyenes, teljes', '0 (kész)', 3, '100%'),
    ('vers.eredeti', 'vers', 'az eredeti szó, kiejtés, rövid jelentés', 'H 8 513 Strong: magyar glossza 100%; G 5 420: magyar 267 (4,9%), a többi angol',
     'részben: szavankénti magyar megfelelés a Biblia-Felfedezőben (W2)', 'CC BY 4.0; ingyenes',
     'a görög rövid jelentés: 109 935 karakter, kb. 3 USD ×1,7 = 5 USD + 1 session-óra ×1,7 (N177)', 2, 'H 100%, G 5%'),
    ('vers.macula_morf', 'vers', 'a héber igealak kódja és a szófaj', 'ÓSZ 475 911 token (100%)',
     'nem: ingyen angolul (W3)', 'CC BY 4.0; ingyenes', '0 (kész)', 1, '100%'),
    ('vers.macula_gorog', 'vers', 'a héber szó görög (LXX) megfelelője szóhoz illesztve', '373 897 / 475 911 héber szó (78,6%) [P]',
     'részben: angol szoftverben, magyarul nincs (W4)', 'CC BY 4.0; ingyenes', '0 (kész)', 2, '79%'),
    ('vers.lxx_szavak', 'vers', 'a Septuaginta szavai elemzéssel', '616 873 token, 3 885 görög Strong',
     'nem: angolul ingyen (W4)', 'CC BY 4.0; ingyenes', '0 (kész)', 1, '100%'),
    ('vers.bsb', 'vers', 'angol szó szavanként (BSB)', 'ÓSZ 21 422 vers (92,3%); ÚSZ 0 (szándékos: a görög réteg a Macula)',
     'nem: ingyen (BSB, Bible Hub)', 'CC0; ingyenes', '0 (kész)', 1, 'ÓSZ 92%'),
    ('vers.kjv', 'vers', 'angol szó szavanként (KJV + Strong)', 'ÓSZ 23 126 (99,7%), ÚSZ 7 949 (99,9%)',
     'nem: ingyen (BLB, STEPBible)', 'a Strong-réteg licence tisztázatlan; kereskedelmi kiadásból kizárva', '0; licenc-tisztázás a fizetős kiadás előtt', 1, '100%'),
    ('vers.nave', 'vers', 'témák a vershez (Nave)', '156 214 sor; ÓSZ 22 224 (95,8%), ÚSZ 7 921 (99,6%) vers; magyar témanév 27 / 5 322 (0,5%)',
     'részben: angolul ingyen; magyarul tárgymutató nincs, csak fogalmi szótár (W6)', 'közkincs + saját; ingyenes',
     'a témanevek és alcímkék: 590 408 karakter, kb. 15 USD ×1,7 = 25 USD + 2 session-óra ×1,7', 2, 'magyarul 0,5%'),
    ('vers.tipnr', 'vers', 'a vers tulajdonnevei', '2 736 név; H 2 826 / G 640 Strong; ÓSZ 12 006 (51,7%), ÚSZ 2 999 (37,7%) vers',
     'nem: magyar névtár nyomtatva van (W7)', 'CC BY 4.0; ingyenes', 'a magyar névalak a Károli-párból: 1 session-óra ×1,7', 1, '100% (angol névvel)'),
    ('vers.morf_hu', 'vers', 'a héber igealak magyarul feloldva', '122 / 124 kód; 475 911 héber token; görögül nincs (új kártya: vers.gorog_morf)',
     'részben: a Biblia-Felfedező ad elemzést, a nyelve és az ÓSZ-lefedése nem igazolt (W3)', 'CC BY 4.0; ingyenes', '0 (kész)', 2, 'H 98%'),
    ('vers.motivum', 'vers', 'a motívum, amelyhez a vers tartozik', '9 motívum, 251 előfordulás; ÓSZ 201, ÚSZ 45 vers',
     'igen: saját kutatás', 'saját; réteg nincs eldöntve', '0 (kész)', 3, '100%'),
    ('vers.tanulmany', 'vers', 'a lexikon tanulmányai erről a versről', '24 tanulmány, 1 660 hivatkozás; ÓSZ 467, ÚSZ 85 vers',
     'igen: saját', 'saját; réteg nincs eldöntve', '0 (kész)', 2, '100%'),
    ('vers.kapcsolat', 'vers', 'igehely-kapcsolatok a motívumon belül', '86 kapcsolat; 36 ÓSZ-, 2 ÚSZ-forrásvers',
     'igen: saját', 'saját; réteg nincs eldöntve', '0 (kész)', 2, '100%'),
    ('vers.lxx_dontes', 'vers', 'hogyan fordította a Septuaginta a kulcsszót, és miért érdekes', '96 döntés, 93 ÓSZ-vers',
     'igen: magyarul sehol (W4)', 'saját; réteg nincs eldöntve', '0 (kész)', 3, '100%'),
    ('vers.lxx_par', 'vers', 'a héber és a görög szó együttes előfordulása a versben', '104 518 sor, de csak 26 héber Strong (a motívumoké); 8 764 vers',
     'nem: szűk, a vers.macula_gorog lefedi', 'saját + CC BY 4.0', '0 (kész)', 1, 'motívumszavak'),
    ('vers.lxx_tobblet', 'vers', 'a Septuaginta többlete és számozási eltérése', 'a kártya szerint „nincs adat”, de a konkordancia/LXX_tobblet_szakaszok.tsv 106 jelölt sort tart (83 teljes, 23 részleges Károli-megfelelés)',
     'részben: angol szoftverben van (W4)', 'CC BY 4.0 (TVTMS) + saját', '106 sor ellenőrzése és betöltése: 1,5 session-óra ×1,7 = 2,5', 1, '0% (jelölt)'),
    ('vers.tsk', 'vers', 'kereszthivatkozások (TSK, OpenBible-szavazattal)', '432 442 hivatkozás; ÓSZ 21 568 (93,0%), ÚSZ 7 777 (97,8%) vers',
     'nem: ingyen angolul (OpenBible, W5); a magyar versszám a többlet', 'CC BY 4.0; ingyenes', '0 (kész)', 1, '100%'),
    ('vers.kh', 'vers', 'a Károli saját kereszthivatkozásai, a MEK-kiadással megerősítve', '23 979 megerősített sor; ÓSZ 8 927 (38,5%), ÚSZ 4 205 (52,9%) vers',
     'részben: Károli-alapú utaló a Biblia-Felfedezőben (2 000 Ft), forrása nem igazolt; a megerősített változat sehol (W5)', 'közkincs + CC BY 4.0; ingyenes', '0 (kész)', 2, '100%'),
    ('vers.ubs', 'vers', 'az UBS-szótár jelentése erre az előfordulásra', '389 212 hivatkozás, ÓSZ 23 211 vers (100%); magyar szócikk 28 / 7 924 (0,4%)',
     'részben: angolul ingyen (W8); magyarul nincs', 'CC BY-SA 4.0 (a fordítás is share-alike)', 'a teljes DBH: legfeljebb 3,86 millió karakter, kb. 97 USD ×1,7 = 165 USD (felső becslés, metaadattal)', 1, '0,4%'),
    ('szoveg.karoli', 'vers', 'a fejezet szövegoszlopa: Károli', 'ÓSZ 23 204, ÚSZ 7 954 vers',
     'nem', 'közkincs; ingyenes', '0 (kész)', 1, '100%'),
    ('szoveg.par', 'vers', 'a szövegoszlopban a párosított szó koppintásra a szó-panelt nyitja', '598 715 pár (l. vers.par)',
     'igen (W1)', 'CC BY 4.0; ingyenes, teljes', '0 (kész)', 3, '100%'),
    ('biblia.modern', 'vers', 'a Károli modernizált helyesírással', '31 158 vers, 585 621 token, Strong-vetítéssel',
     'részben: van modern Károli-revízió, de jogvédett és Strong nélkül', 'CC BY 4.0; ingyenes', '0 (kész)', 2, '100%'),
    ('biblia.tahot', 'vers', 'bibliaválasztó: héber Ószövetség', 'ÓSZ 23 204 vers', 'nem', 'CC BY 4.0; ingyenes', '0 (kész)', 1, '100%'),
    ('biblia.tagnt', 'vers', 'bibliaválasztó: görög Újszövetség', 'ÚSZ 7 957 vers', 'nem', 'CC BY 4.0; ingyenes', '0 (kész)', 1, '100%'),
    ('biblia.lxx', 'vers', 'bibliaválasztó: Septuaginta', 'ÓSZ 22 821 vers', 'nem (W4)', 'CC BY 4.0; ingyenes', '0 (kész)', 1, '98%'),
    ('biblia.kjv', 'vers', 'bibliaválasztó: KJV', 'ÓSZ 23 126, ÚSZ 7 952 vers', 'nem',
     'a szöveg közkincs; a Strong-réteg tisztázatlan', '0; licenc-tisztázás a fizetős kiadás előtt', 1, '100%'),
    ('t.frazis_pozicio', 'vers', '(belső) a pár szóhelyei a kiemeléshez', '1 144 551 sor', 'nem önálló blokk',
     'CC BY 4.0', '0', 1, '100%'),
    ('t.bdb_jp_sefaria', 'vers', '(belső) a BDB-hivatkozás Sefaria-azonosítója', '161 244 sor, 8 027 H Strong', 'nem önálló blokk',
     'közkincs + saját', '0', 1, '100%'),
    ('t.karoli_strong_kivonat', 'vers', '(belső) a párosítás mintakivonata', '383 sor', 'nem önálló blokk', 'saját', '0', 1, '100%'),
    ('t.karoli_variancia', 'vers', 'hányféle Károli-szóval fordítja a szót könyvenként', '42 799 sor',
     'igen: magyarul sehol (W18)', 'saját', 'blokk a szó-panelen: 1,5 session-óra ×1,7 = 2,5', 2, '100%'),
    ('t.igehely_tartomany', 'vers', '(belső) igehely-tartományok feloldása', '1 436 tartomány', 'nem önálló blokk', 'saját', '0', 1, '100%'),
    ('t.jeloltek', 'vers', 'a vizsgált és kizárt helyek döntésnaplója', '961 sor; ÓSZ 598, ÚSZ 230 vers',
     'igen: saját (a lexikon 3. szakasza)', 'saját', '0 (a lexikonban)', 2, '100%'),
    ('t.visszhang_megfelelok', 'vers', 'a kulcsszó az ókori fordításokban, magyar magyarázattal', '284 sor; 11 H / 7 G Strong; ÓSZ 74, ÚSZ 18 vers',
     'igen: magyarul sehol (W10)', 'saját', 'vers-blokk: 1 session-óra ×1,7', 3, '100%'),
    ('t.visszhang_tanuk', 'vers', 'ókori értelmezők a vershez', '28 sor (Chain Lineage 14, HCF 11, Glossa 2, Sefaria 1); ÓSZ 11, ÚSZ 8 vers',
     'igen: magyarul sehol (W13)', 'saját (tényadat)', 'l. az új vers.atyak kártyát', 2, '100%'),
    ('t.motivum_kapcsolatok', 'vers', 'motívumközi kapcsolatok', '4 sor', 'igen: saját', 'saját', '0 (a lexikonban)', 2, '100%'),
    ('t.tematikus_sajat_szo', 'vers', '(belső) a tematikus hely saját szava', '1 sor', 'nem önálló blokk', 'saját', '0', 1, '100%'),
    # --- szo_h
    ('szo.szotar', 'szo_h', 'a Strong-szótár szava magyar glosszával', '8 718 H Strong; magyar glossza a szövegben előforduló 8 513 Strong 100%-ánál',
     'részben: magyar Strong-szócikk a szeroczei keresőben (W18), szótári mélységű', 'CC BY 4.0 + saját; ingyenes', '0 (kész)', 2, '100%'),
    ('szo.elofordulas', 'szo_h', 'hányszor és hány könyvben fordul elő', 'H 8 513 Strong, 611 655 token (mindkét nyelv)',
     'nem: ingyen (BLB)', 'CC BY 4.0; ingyenes', '0 (kész)', 1, '100%'),
    ('szo.ebben', 'szo_h', 'a szó ebben a versben: alak, Károli-szó, glossza', 'minden párosított előfordulás (598 715 pár)',
     'igen: a Károli szavával együtt sehol (W1, W2)', 'CC BY 4.0 + CC BY-SA 4.0 + saját; ingyenes', '0 (kész)', 3, '100%'),
    ('szo.karoli_alakok', 'szo_h', 'milyen Károli-szavakkal fordítja, hányszor, mennyire pontosan', 'H 8 553 Strong párral; pontosság 94,5% [F172]',
     'igen: magyar fordított mutató csak szótári mélységű (W18)', 'CC BY 4.0; ingyenes, teljes', '0 (kész)', 3, '100%'),
    ('szo.bdb_apparatus', 'szo_h', 'a teljes BDB-szócikk magyarul, a versben érvényes pont kiemelve', '8 099 / 8 099 szócikk magyarul; 8 090 szakaszolt; 124 511 hivatkozás jelentésponthoz kötve, vak mintán 94,0% [P]',
     'igen: magyarul nincs, versre szabva sehol [D, W16]', 'közkincs + saját; ingyenes: rövid, előfizető: teljes (BDB-modul)', '0 (kész)', 3, '100%'),
    ('szo.bdb_angol', 'szo_h', 'a BDB angol nyers szövege', '8 099 szócikk', 'nem: ingyen (BLB, Sefaria) [D]',
     'közkincs; ingyenes: rövid, előfizető: teljes', '0 (kész)', 1, '100%'),
    ('szo.lxx_bridge', 'szo_h', 'a héber szó görög megfelelői a Septuagintában', '1 861 héber Strong (a szövegben előfordulók 21,9%-a); token-szinten 78,6% [P]',
     'részben: angol szoftverben (W4)', 'CC BY 4.0; ingyenes', '0 (kész)', 2, '100%'),
    ('szo.ubs_dbh', 'szo_h', 'az UBS héber szótár teljes szócikke', '7 924 H Strong; magyarul 28 (0,4%)',
     'részben: angolul ingyen (W8)', 'CC BY-SA 4.0', 'kb. 165 USD ×1,7-tel (felső) + 4 session-óra ×1,7', 1, '0,4%'),
    ('szo.sdbh', 'szo_h', 'szemantikai domén (SDBH)', '8 557 H Strong; magyarul 13 (0,2%)',
     'igen, ha magyarul: ilyen magyarul nincs (W8)', 'CC BY-SA 4.0', 'legfeljebb 1,99 millió karakter, kb. 50 USD ×1,7 = 85 USD (felső)', 1, '0,2%'),
    ('szo.sece_h', 'szo_h', 'a SECE rövid szócikke', '8 674 H Strong; angol', 'nem: Strong-szintű, ingyen', 'közkincs; ingyenes', '0 (kész)', 1, 'angol'),
    ('szo.oshl', 'szo_h', 'TWOT- és BDB-azonosító', '8 673 H Strong; BDB-helyek 2 814 Strongnál', 'nem: azonosító', 'CC BY 4.0; ingyenes', '0 (kész)', 1, '100%'),
    ('szo.oshl_csalad', 'szo_h', 'rokon szavak (gyökcsalád) magyar glosszával', '8 673 H Strong az indexben',
     'részben: angolul a BLB-ben; magyarul nincs', 'CC BY 4.0; ingyenes', '0 (kész)', 2, '100%'),
    ('szo.tbesh', 'szo_h', 'a STEPBible bővített Strong-szócikke', '9 345 bejegyzés; magyar glossza 8 176 (87,5%), a szócikk-szöveg angol',
     'nem: ingyen (STEPBible)', 'CC BY 4.0; ingyenes', 'a szócikk-szöveg: kb. 77 USD ×1,7 = 131 USD — nem javasolt (a BDB lefedi)', 1, 'glossza 88%'),
    ('szo.tw_h', 'szo_h', 'translationWords fogalom-szócikk', '598 szócikk (537 H, 42 G Strong); magyarul 27 Strong',
     'nem: ingyen angolul', 'CC BY-SA 4.0; feltételesen kereskedelmi', 'kb. 26 USD ×1,7 = 44 USD', 1, '5%'),
    ('szo.nyelvtani', 'szo_h', 'a nyelvtani szavak szűrése', '126 Strong (61 H, 65 G); a tokenek 45,4%-a héberül (előtagokkal), 46,5%-a görögül',
     'igen: ismert szoftverben szófaj szerinti szűrés nincs (W17)', 'saját', 'l. az új vers.nyelvtani kártyát', 2, '100%'),
    ('t.strong_parok', 'szo_h', 'mely szavak állnak gyakran együtt egy versben', '571 936 Strong-pár',
     'részben: Logosban van, magyarul nincs', 'CC BY 4.0 + saját', 'szó-panel blokk: 1,5 session-óra ×1,7 = 2,5', 2, '100%'),
    ('t.bdb_aranyminta', 'szo_h', '(belső) a BDB-fordítás minőségmintája', '658 sor, 32 H Strong', 'nem önálló blokk (a pontosság forrása)', 'saját', '0', 1, '100%'),
    ('t.bdb_forras_javitas', 'szo_h', '(belső) a BDB-forrás javított helyei', '47 492 sor, 6 380 H Strong (T2)', 'részben: eladási érv, magában láthatatlan [D]', 'saját', '0', 1, '100%'),
    ('t.bdb_karoli', 'szo_h', 'a BDB idézett alakja és a Károli szava', '62 526 sor, 674 H Strong', 'igen: magyarul sehol', 'saját', 'a szócikkbe: 1 session-óra ×1,7', 2, '100%'),
    ('t.bdb_igehely_javitas', 'szo_h', '(belső) a BDB igehely-javításai', '93 sor, 63 H Strong', 'nem önálló blokk', 'saját', '0', 1, '100%'),
    ('t.kiejtes_heber_kivetelek', 'szo_h', '(belső) a magyaros kiejtés kivétele', '1 sor', 'l. az új szo.kiejtes kártyát', 'saját', '0', 1, '100%'),
    # --- szo_g
    ('szo.szotar@g', 'szo_g', 'a Strong-szótár görög szava magyar glosszával', '5 629 G Strong; magyar glossza 267 / 5 420 (4,9%)',
     'részben: a Biblia-Felfedező görög–magyar szótára (5 000 Ft), szótári mélységű [D, W2]', 'CC BY 4.0 + saját; ingyenes',
     'a glossza-oszlop 109 935 karakter: kb. 3 USD ×1,7 = 5 USD + 1 session-óra ×1,7 (N177)', 2, '5%'),
    ('szo.elofordulas@g', 'szo_g', 'hányszor és hány könyvben fordul elő', 'G 5 420 Strong', 'nem', 'CC BY 4.0; ingyenes', '0 (kész)', 1, '100%'),
    ('szo.karoli_alakok@g', 'szo_g', 'milyen Károli-szavakkal fordítja, mennyire pontosan', 'G 5 333 Strong párral; pontosság 97,1% [F172]',
     'igen (W18)', 'CC BY 4.0; ingyenes, teljes', '0 (kész)', 3, '100%'),
    ('szo.magyar_gorog', 'szo_g', 'a teljes Thayer-szócikk magyarul, a versben érvényes pont kiemelve', '5 426 / 5 426 szócikk magyarul (a kártya 6,5%-a elavult); 43 664 ÚSZ-hivatkozás jelentésponthoz kötve, vak mintán 98,0% [P]',
     'igen: lexikon-mélységű magyar görög szótár nincs [D]', 'közkincs + saját; ingyenes: rövid, előfizető: teljes (Thayer-modul)', '0 (kész)', 3, '100%'),
    ('szo.usz', 'szo_g', 'az ÚSZ-előfordulások versekkel', '130 948 UBS-hivatkozás, ÚSZ 7 941 vers', 'nem', 'CC BY 4.0 + CC BY-SA 4.0; ingyenes', '0 (kész)', 1, '100%'),
    ('szo.heber_hatter', 'szo_g', 'melyik héber szót fordítja a görög szó a Septuagintában', '1 565 görög Strong a hídban; az ÚSZ-szavak 91,4%-a [P]',
     'részben: angol szoftverben (W4)', 'CC BY 4.0; ingyenes', '0 (kész)', 2, '100%'),
    ('szo.sdgnt', 'szo_g', 'szemantikai domén (SDGNT)', '5 312 G Strong; magyarul 7 (0,1%)', 'igen, ha magyarul (W8)', 'CC BY-SA 4.0',
     'legfeljebb 1,03 millió karakter, kb. 26 USD ×1,7 = 44 USD (felső)', 1, '0,1%'),
    ('szo.ubs_dntg', 'szo_g', 'az UBS görög szótár szócikke', '5 312 G Strong; magyarul 18 (0,3%)', 'részben: angolul ingyen (W8)', 'CC BY-SA 4.0',
     'kb. 69 USD ×1,7 = 118 USD (felső)', 1, '0,3%'),
    ('szo.tbesg', 'szo_g', 'a STEPBible rövid görög szótára', '10 847 bejegyzés; magyar glossza 267 Strong', 'nem: ingyen (STEPBible)', 'CC BY 4.0; ingyenes',
     'a szócikk-szöveg kb. 105 USD ×1,7 = 179 USD — nem javasolt (a Thayer lefedi)', 1, '5%'),
    ('szo.thayer', 'szo_g', 'a Thayer angol szövege', '5 426 szócikk', 'nem: ingyen (BLB, StudyLight) [D]', 'közkincs; ingyenes: rövid, előfizető: teljes', '0 (kész)', 1, '100%'),
    ('szo.lsj', 'szo_g', 'az LSJ klasszikus görög szótár', '5 522 G Strong; magyarul 2', 'nem: ingyen (Perseus, Logeion)', 'CC BY-SA 4.0',
     'kb. 163 USD ×1,7 = 277 USD — nem javasolt', 1, 'angol'),
    ('szo.mcged', 'szo_g', 'Mounce rövid szótára', '5 303 G Strong; angol', 'nem', '© Mounce: csak nem kereskedelmi; a fizetős kiadásból kizárva', '0', 1, 'angol'),
    ('szo.sece_g', 'szo_g', 'a SECE rövid szócikke', '5 523 G Strong; angol', 'nem', 'közkincs; ingyenes', '0 (kész)', 1, 'angol'),
    ('szo.tw_g', 'szo_g', 'translationWords fogalom-szócikk', '42 G Strong; magyarul 1', 'nem', 'CC BY-SA 4.0; feltételesen kereskedelmi', 'l. szo.tw_h', 1, '2%'),
    ('t.thayer_aranyminta', 'szo_g', '(belső) a Thayer minőségmintája', '800 sor, 517 G Strong', 'nem önálló blokk', 'saját', '0', 1, '100%'),
    ('t.lexikon_hivatkozasok', 'szo_g', '(belső) a lexikon szótári hivatkozásai', '68 sor; 16 H, 20 G Strong', 'nem önálló blokk (a lexikon 4. szakasza)', 'saját', '0', 1, '100%'),
    # --- kereses
    ('kereses.strong', 'kereses', 'keresés Strong-számra: a versek a Károli szavával', 'H 8 553, G 5 333 Strong párral; 598 715 pár',
     'részben: Strong-keresés a szeroczei és a Biblia-Felfedező oldalán, a Károli-szó kiemelése nélkül (W18)', 'CC BY 4.0; ingyenes', '0 (kész)', 3, '100%'),
    ('kereses.szo', 'kereses', 'keresés magyar szóra, szótári alakkal (ragozott alakok együtt)', '66 824 szótári alak, 72 766 keresőkulcs',
     'részben: szóalak-keresés több helyen, szótári alakkal nem láttuk', 'saját + közkincs; ingyenes', '0 (kész)', 2, '100%'),
    ('kereses.frazis', 'kereses', 'keresés magyar kifejezésre', '1 210 763 Károli-token', 'nem: ingyen (szentiras.hu)', 'közkincs; ingyenes', '0 (kész)', 1, '100%'),
    ('kereses.heber', 'kereses', 'keresés héber kifejezésre: a versek a Károli szavával', 'ÓSZ 475 911 héber szó; a tartalmas szavak 95,9%-a Károli-párral',
     'igen: magyarul sehol (W1, W18)', 'CC BY 4.0; ingyenes', '0 (kész)', 3, '100%'),
]

# Az új kártyák mérce-sorai (a kártyák teljes mezősora: uj_kartyak.json)
U = [
    ('vers.valtozat', 'vers', 'hol áll a Károli szava olyan görög olvasaton, amely a kritikai szövegben (NA28) nincs, és fordítva',
     '2 857 Károli-szó 1 580 ÚSZ-versben (19,9%) TR-olvasaton; 3 834 csak TR-beli és 4 202 csak NA28-beli görög szó; 11 777 változatsor (4 736 vers), 6 934 SBLGNT-jegyzet',
     'igen: magyarul sehol; angolul csak a görög oldalon, a magyar szó nélkül (W9)', 'CC BY 4.0; réteg eldöntendő', 'kb. 3 session-óra ×1,7 = 5', 3, 'adat kész'),
    ('vers.jelentespont', 'vers', 'a szó jelentése ebben a versben, a forrás jelölésével (a szótár idézi / egy jelentése van / közelítő)',
     'pontos vagy egyjelentésű: H 49,8%, G 47,5% minden szóra; a ritka (< 50) szavaknál 94,4% / 94,9%; vak minta 94,0% / 98,0% [P]',
     'igen: versre szabott jelentés csak a `Logos Bible Sense Lexicon`ban, angolul, fizetősen (W16)', 'közkincs + saját; réteg eldöntendő', 'kb. 3 session-óra ×1,7 = 5 (az adat kész)', 3, 'H 50%, G 48%'),
    ('vers.nyelvtani', 'vers', 'a nyelvtani szavak szerepe (névelő, tárgyjelölő, kötőszó) a versben, a szótári pont helyett',
     '126 Strong; a tokenek 45,4%-a héberül (az előtagokkal), 46,5%-a görögül; a funkciószó-lista: H 46 506, G 63 999 token [P]',
     'igen: ismert szoftverben szófaj szerinti kezelés nincs (W17)', 'saját; ingyenes', 'kb. 1,5 session-óra ×1,7 = 2,5; 0 USD', 2, 'adat kész'),
    ('vers.targum', 'vers', 'a vers arám fordítása (Onkelos, Jonatán)', 'Onkelos 5 846, Jonatán 9 296 vers; ÓSZ 15 046 (64,8%)',
     'részben: Sefaria ingyen, angollal; magyarul nincs (W10)', 'közkincs; ingyenes', 'betöltés + blokk: 1,5 session-óra ×1,7 = 2,5; magyar fordítás 2,03 millió karakter, kb. 51 USD ×1,7 = 86 USD', 2, 'arámul 65%'),
    ('vers.vulgata', 'vers', 'a vers latinul (Vulgata Clementina)', 'ÓSZ 22 219 (95,8%), ÚSZ 7 946 (99,9%) vers',
     'nem: a szentiras.hu-n ingyen, a Káldi-fordítással együtt (W11)', 'közkincs; ingyenes', 'betöltés + blokk: 1 session-óra ×1,7 = 1,7', 1, '98%'),
    ('vers.glossa', 'vers', 'a középkori Glossa Ordinaria jegyzete a vershez', '12 968 jegyzet, 4,85 millió karakter; ÓSZ 7 463 (32,2%), ÚSZ 5 006 (62,9%) vers',
     'részben: latinul ingyen (Gloss-e, nem kereskedelmi licenccel); fordítás sehol (W12)', 'közkincs; ingyenes', 'betöltés + blokk: 1 session-óra ×1,7 = 1,7; magyar fordítás kb. 121 USD ×1,7 = 207 USD', 2, 'latinul 32% / 63%'),
    ('vers.atyak', 'vers', 'mely egyházatyák magyarázzák a verset (szerző, mű, év, hivatkozás)', '97 572 hivatkozás, 311 szerző, 21 790 mű; ÓSZ 12 015 (51,8%), ÚSZ 7 799 (98,1%) kezdővers',
     'részben: angolul a Catena Bible (licenc nélkül) és a BiblIndex; magyarul nincs (W13)', 'közkincs-dedikáció (az index); a szöveg nem kerül át', 'betöltés + blokk + 311 magyar névalak: 3 session-óra ×1,7 = 5', 2, 'index kész'),
    ('vers.rabbinikus', 'vers', 'a vers rabbinikus helyei (Talmud, Midrás, Misna)', 'ma 5 259 sor, csak 445 ÓSZ-vers (1,9%): a motívumversekre szűkítve',
     'részben: a Sefaria ingyen, angolul; magyarul nincs (W14)', 'CC BY; ingyenes', 'a teljes futás (N-F191a) + blokk: 2,5 session-óra ×1,7 = 4', 2, '1,9%'),
    ('vers.verslancok', 'vers', 'egyházatyai versláncok: mely verseket idézi együtt egy szerző', '14 sor (a lexikon-cikkekhez lekérdezve); helyi tábla nincs',
     'igen: kutatói eszköz, magyarul nincs (W15)', 'licenc nincs megadva: csak tényadat', 'nem mérhető: a teljes behúzás engedély nélkül nem lehet', 1, '—'),
    ('szo.rokon_nyelvek', 'szo_h', 'a héber szó arab, szír és etióp rokona a BDB szerint', '4 012 szóalak, 1 471 H Strong (arab 2 052, szír 1 425, etióp 535)',
     'részben: az angol BDB-ben ott van, a magyar BDB-ből kiesett (L8)', 'közkincs; a BDB-modul része', 'a BDB-maradék Sefaria-pilotjában (L8): 1 session-óra ×1,7', 1, 'adat kész'),
    ('vers.gorog_morf', 'vers', 'a görög szó igealakja és szófaja magyarul feloldva', '275 520 token két kiadásban (N1904, SBLGNT), ÚSZ 7 940 vers (99,8%); a magyar kulcs hiányzik',
     'részben: a Biblia-Felfedező ad elemzést (W3)', 'CC BY 4.0; ingyenes', 'betöltés + magyar kódkulcs: 3 session-óra ×1,7 = 5', 2, 'kód 100%, magyar 0%'),
    ('szo.kiejtes', 'szo_h', 'a szó magyaros kiejtése', 'szabály: 24 görög + 20 héber jelölt szabály, 33 kivétel; minden szóra gépi',
     'részben: angol átírás mindenütt, magyaros sehol', 'saját; ingyenes', 'a szó-panelre: 1 session-óra ×1,7', 1, 'szabály kész'),
]


def tabla(sorok, cim):
    print('\n### %s (%d kártya)\n' % (cim, len(sorok)))
    print('| Kártya | 1. Mit kap az olvasó | 2. Mennyi (héber / görög) | 3. Megkülönböztet? | 4. Megjeleníthető | 5. Munka | Érték | Kész |')
    print('|---|---|---|---|---|---|---|---|')
    for s in sorok:
        print('| `%s` | %s | %s | %s | %s | %s | %d | %s |' % (s[0], s[2], s[3], s[4], s[5], s[6], s[7], s[8]))


if __name__ == '__main__':
    assert len(K) == 82, len(K)
    assert len({s[0] for s in K}) == 82
    osz = Counter(s[1] for s in K)
    assert osz == Counter({'vers': 41, 'szo_h': 21, 'szo_g': 16, 'kereses': 4}), osz
    for o, cim in (('vers', 'Vers oszlop'), ('szo_h', 'Szó-panel, héber'), ('szo_g', 'Szó-panel, görög'), ('kereses', 'Keresés')):
        tabla([s for s in K if s[1] == o], cim)
    tabla(U, 'Új kártyák (javaslat)')
    e = Counter(s[7] for s in K)
    belso = sum(1 for s in K if s[2].startswith('(belső)'))
    print('\nÉrték szerint (82): 3 = %d, 2 = %d, 1 = %d; ebből belső tábla (nem önálló blokk): %d' % (e[3], e[2], e[1], belso))
    print('Az új kártyák (%d): 3 = %d, 2 = %d, 1 = %d' % (len(U), *(Counter(s[7] for s in U)[i] for i in (3, 2, 1))))
    print('\nRangsor (érték 3):', ', '.join('`%s`' % s[0] for s in K + U if s[7] == 3))
