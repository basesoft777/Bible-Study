"""lapgen.konfig — a generátor küszöbei, szűrő-halmazai és kiadási azonosítói egy helyen.

Ide nevesített konstans kerül, teszttel (`tesztek/teszt_konfig.py`). Látható mondat nem áll itt:
az a sablontáblában van; a mondatban álló szám innen jön, formázott sablonparaméterként.
"""

# A generált blokkok jelölőjében álló célnév. A termék célneve `lexikon`; az új generátor a 218a
# alatt `--cel lexikon2` néven hívható, de a lapon a végleges célnevet írja (a jelölőket más eszközök
# is olvassák, és a regresszió bájtra mér).
CEL_NEV = 'lexikon'
GENERATOR_JELOLO = 'general.py --cel ' + CEL_NEV

# A nézetek fájlnév-utótagjai.
NEZET_TUDOMANYOS = 'TUDOMANYOS'
NEZET_KIZARASOK = 'KIZARASOK'

# Az olvasási napló fájlja a lap mellett (`<ID>_olvasasi_naplo.tsv`): a regresszió bemenet-hash őre olvassa.
NAPLO_FAJLNEV = '%s_olvasasi_naplo.tsv'
NAPLO_OSZLOPOK = ('b_id', 'utvonal', 'sha256')

# A szövegdarabok forrásnyoma a lap mellett (`<ID>_nyom.tsv`, F266): a lap bájtjába nem számít.
NYOM_FAJLNEV = '%s_nyom.tsv'
# az idézetből és a kézi prózából jövő névelős lista- és táblaelemek a lap mellett (`lapgen/nevelo.py`): a kész lapot olvasó
# névelő-kapu ebből tudja a névelő fajtáját; a lappal együtt a repóba kerül
NEVELO_FAJLNEV = '%s_nevelo.tsv'
# amit a szótári idézetek írásjel-takarítása törölt (F241); a lap szövegét nem érinti
TAKARITAS_FAJLNEV = '%s_takaritas.tsv'
TAKARITAS_OSZLOPOK = ('strong', 'szotar', 'szakasz', 'ok', 'torolt', 'maradt', 'elotte', 'utana')

# A dátum környezeti változója (YYYY-MM-DD); nélküle a `ts=` a bemenetek hash-éből képződik (GK-29).
DATUM_VALTOZO = 'PARDES_DATUM'
TS_HASH_JEGY = 12
# a kézi forrássorban nevezett kódfájl (a lekérdezés szkriptje) és archívumfájl nem adatforrás
KEZI_FORRAS_KOD_KITERJESZTES = ('.py',)
KEZI_FORRAS_ARCHIVUM = ('archivum/',)
# B47 (a szerkesztő, 2026-12-04: „A generátor fogadja el”): a lekérdező (`lekerdez.py`) a LXX-fájlt rövid alakban írja a
# proveniencia-sorba (`forras=LXX_OS/<fájl>`); a generátor ugyanannak a jegyzékbeli bemenetnek fogadja el, mint a
# `konkordancia/LXX_OS/<fájl>`-t. A puszta könyvtár (`LXX_OS/`) nem fájlnév: továbbra is BemenetHiba.
KEZI_FORRAS_LXX_ROVID = 'LXX_OS/'
# a kézi forrássor `forras=` értékében a beolvasás módja (a táblát a `scope=` nevezi): nem fájl, és a régi lap sem
# nevezte meg a táblát; a forrásban javítandó (N-F218u)
KEZI_FORRAS_OLVASASI_MOD = ('split',)
SAJAT_LICENC = 'projekt_adat'   # a licencleltár kulcsa: az adatot nem olvasó szakasz (a projekt saját szövege) licence

# --- 2. Előfordulások: az összegző mondat küszöbei --------------------------------------------------------------
SULYPONT_KUSZOB = 0.40      # egy könyvben a helyek legalább ekkora hányada: a motívum súlypontja
SZOVETSEG_KUSZOB = 0.20     # ennél kisebb arányú szövetség: „főként ószövetségi / újszövetségi”
BIZONYTALAN_KUSZOB = 0.67   # a magas megbízhatóságú helyek aránya ez alatt: „sok a bizonytalan azonosítás”

KOZOS_PROVENIENCIA_KUSZOB = 2   # ennyi jegyzetben álló proveniencia-hármas kap közös jelet (‹E1› …)
TSK_SZAVAZAT_KUSZOB = 15   # a 6. szakasz és a Minősítés a TSK legalább ennyi olvasói szavazatot kapott utalásait veszi (régi: Votes ≥ 15)
MINOSITES_EROS = 0.67      # a Minősítés: a motívum helyeinek ekkora része összekötve → „erős” külső megerősítés
MINOSITES_KOZEPES = 0.34   # ettől „közepes”, alatta „gyenge” (a régi `olvasoi_kovetkeztetes.minosites`)
MINOSITES_FELE = (45, 55)  # ebben a százalék-sávban „a fele (p%)”, egyébként „a p%-a”

# --- Döntési út és a kizárások melléklete ----------------------------------------------------------------------
CSOPORT_PELDA_DB = 5            # a csoportos ok alatt ennyi példavers áll a Károli-szöveggel
KIZART_TABLA_OK_DB = 10         # a 3. szakasz okainak táblájában ennyi ok áll, a többi alatta egy mondatban (TABLA_OK_MAX)
KIZART_ATLAG_HATAR = 10         # a 3. szakasz olvasói mondata e vizsgált/motívumhely arány fölött átlagot mond (a régi `kizart`)
KIZART_KOZOS_INDOK_SOR = 3      # a 3. szakasz tábláiban ennyi sor végén álló azonos záró mondat egyszer, a tábla alatt áll (F241.Z16, O49)
KIZART_KOZOS_INDOK_SZO = 8      # ... ha legalább ennyi szavas (rövidebb mondat ismétlése nem zavaró)
KIZART_PELDA_DB = 2             # a 3. szakasz okainak táblájában okonként ennyi példahely áll (a régi `szerep_kizart`)
KIZARASOK_NYITVA_HATAR = 10     # a melléklet verslistája ennyi versig nyitva áll, fölötte lenyíló

# az ismétlés kapui (lapgen.ismetles): a szavak száma az ablakban
KRITERIUM_ABLAK = 12            # a kritérium ekkora szósora a látható lapon legfeljebb egyszer állhat (BUKÁS)
ISMETLES_ABLAK = 16             # ekkora azonos szósor kétszer: figyelmeztetés (15 szónál hosszabb ismétlés)
TABLA_ISMETLES_CELLA = 3       # egy tábla egy oszlopának ennyi cellájában azonos mondat: BUKÁS; a mondat egyszer, a tábla alatt (F241.Z16, munkaszo; O49)
TABLA_ISMETLES_SZO = 8         # ... ha a mondat legalább ennyi szavas
# olvasói okból szükséges ismétlés (a mondat látható szavai kisbetűvel, szóközzel → egy sor indok); a jelentésbe is
TABLA_ISMETLES_ELFOGADOTT = {}
ISMETLES_IDEZET_LEGFELJEBB = 4  # az ablakban legfeljebb ennyi idézett szó állhat (a bibliai idézet nem ismétlés)
ISMETLES_SZAM_LEGFELJEBB = 9    # az ablakban legfeljebb ennyi tiszta szám állhat (az igehely-felsorolás nem próza)

# --- Döntések, amelyeknek a dátuma a lapon áll (a szám nem) -----------------------------------------------------
DONTES_JELENTES_FUNKCIO = 'DT272'   # a „Jelentés (a szó)” és a „Funkció (a motívumban)” oszlop szétválasztása
DONTES_UBS_SZONEZET = 'DT393'       # az UBS-jelentés cellája: rövid glossza, a teljes szócikk a szónézetben
DONTES_MOTIVUMKOZI = 'DT277'        # a motívumközi kapcsolatok: minden sor mögött beépített motívumközi döntés (8. szakasz)

# --- 7. Kapcsolatok (a régi `olvasoi_kovetkeztetes.kapcsolatok` és `fok`) ---------------------------------------
KAPCSOLAT_LANC = 0.5          # a beteljesedés legalább ekkora aránya: ígéret–beteljesedés lánc
KAPCSOLAT_TULNYOMO = 0.67     # a leggyakoribb típus legalább ekkora aránya: „túlnyomórészt”
KAPCSOLAT_SZINTE_MIND = 0.90  # a magas bizonyosságú kapcsolatok aránya: „szinte mind biztosak”
KAPCSOLAT_TOBBSEG = 0.67      # „többsége biztos”
KAPCSOLAT_FELE = 0.50         # „fele-kétharmada biztos”; alatta a közepesek száma dönt

# --- UBS-jelentés: a fordítástábla kulcsai ---------------------------------------------------------------------
SZOTAR_UBS_DNTG = 'UBS_DNTG'
SZOTAR_UBS_DBH = 'UBS_DBH'
UBS_GLOSSZA_MEZO = 'glosszak_hu'
NINCS_JELENTESSZAM = '—'            # a fordítástábla kulcsában a jelentésszám nélküli szócikk jele

# --- A futás módja ------------------------------------------------------------------------------------------------
MOD_MUNKA, MOD_KIADAS = 'munka', 'kiadas'

# --- 4. Szótári háttér: a szótári pontok sorszáma (a szótári pontok táblájának `sorrend` értéke) -------------------
PONT_ALAPJELENTES = 1
PONT_MELYSEGI = 2
PONT_TEOLOGIAI = 3
PONT_DOMEN = 4
PONT_TOMOR = 5
PONT_LXX_HID = 6
PONT_MASIK_NYELV = 7
PONT_NYELVI_HATTER = 8
PONT_VERSENKENT = 9
PONT_KIEJTES = 10
PONT_VISSZHANG = 11     # nincs a táblában: egysoros mutató a Hatástörténet szakaszára (a számozás nem mozdul)
PONT_TEMATIKUS = 12
PONT_KAROLI = 13
PONT_PARHUZAM = 14

FO_SZOTAR_HEBER, FO_SZOTAR_GOROG = 'BDB', 'Thayer'   # a fő szótár nyelvenként (a névtábla `szotar` kulcsa)

# A Septuaginta-megfelelő: a versszintű társulás (Dice-mérték) küszöbe és a társlista hossza
LXX_TARS_KUSZOB = 0.05
LXX_PAROK_TOP = 10
LXX_HID_EROS = 0.67      # a híd erőssége (5. és 4.6): ettől az aránytól „erős” (a régi `lxx_hid_jelzo`)
LXX_HID_RESZLEGES = 0.34  # ettől az aránytól „részleges”, alatta „gyenge”

# A fordítástábla kulcsai a szótári pontokhoz
SZOTAR_ROVID = 'rovid_szotar'          # a rövid jelentés (héber glosszatábla, illetve a görög rövid szótár)
MEZO_ROVID_JELENTES = 'rovid_jelentes'
SZOTAR_TW = 'tW_szocikkek'
TW_CIM_KULCS = 'cim'
SZOTAR_SDBH, SZOTAR_SDGNT = 'SDBH', 'SDGNT'
DOMEN_KULCS = 'domen'

# A lapon megnevezett forrás licence a licencleltár kulcsa szerint (a licenc szövege a leltárból jön)
LICENC_ROVID_SZOTAR = {'gorog': 'TBESG', 'heber': 'TBESH'}
LICENC_TW = 'tW_szocikkek'

# A Jelmagyarázat rövidítésfeloldásában a névtáblából (`irod_szotar`) jövő szótárak, sorrendben (O12, F241 D54)
JM_SZOTARAK = ('konkordancia/TBESH.txt', 'konkordancia/TBESG.txt')

# 4.8 (Nyelvi háttér), görög rész (a régi `_hivatkozas_szoveg`, `rokon_szavak_strongok`, `lxx_dontesek_index`): a
# klasszikus nagyszótár kulcsa a hivatkozástáblában; a kiegészítő szótárak (a rokon szó csak az ezeken kívüli
# szócikkel számít); az LXX-döntések közül a megjelenő bizonyosság és típus
SZOTAR_LSJ = 'LSJ'
KIEGESZITO_SZOTARAK = ('SECE_G', 'SECE_H', 'MCGED')
LXX_DONTES_BIZONYOSSAG = ('', 'biztos')
LXX_DONTES_TIPUS = ('eltero_forditas', 'lxx_minusz')

# 4.8, héber rész: a rokon nyelvi tábla (a régi `blokk_visszhang_hatter`, `_hatter_sorok`, `lanc_szo_jelentes`)
VISSZHANG_FORDITASOK = ('targum', 'vulgata', 'lxx')   # az ókori fordítások forrásai a visszhang-táblában
VISSZHANG_ROKON = 'bdb'                               # a BDB rokon nyelvi sorainak forrása
ROKON_NYELVEK = ('asszír', 'akkád', 'arab', 'etióp', 'szír', 'arámi', 'óarámi', 'ugariti', 'Tell el-Amarna',
                 'sabeus')   # az arámi: a BDB „Aramaic” alakja; a targumi (ᵑ7) sor nem rokon nyelvi háttér
ROKON_TARGUM_JELEK = ('Targum', 'ᵑ7')
ROKON_AZONOS = 'azonos a bibliai héberrel'
ROKON_ROMLOTT = 'romlott'
# A láncbeli törzs: ha a lánc-szó minden láncversében ugyanaz a nem Qal törzs áll, a régi kód a jelentést a TAHOT
# glosszájából vette; ez az ág még nincs kész (kimondott hiba), a többi esetben a rövid jelentés áll
NEM_QAL_TORZSEK = ("Pi'el", "Niph'al", "Hiph'il", "Hithpa'el", "Pu'al", "Hoph'al")

# 9. Hatástörténet (S7; a régi `blokk_visszhang`, `blokk_hatas_usz`, `blokk_hatas_tanuk`): a forrás-kulcsok a
# visszhang-táblában; a LXX-alapvonal sávjai (DT-F178d: a láncon kívüli versek legalább 80%-ában ugyanaz a szócsalád:
# szokásos fordítás; 40% alatt a láncban választott szó, kiemelt; a halmaz jelentésszűrő
# nélküli, Z13 O100); a latin szócsalád (a lemma első öt betűje); a görög
# alak augmentum előtti igekötői; a tanúk hagyományai a lap rendjében és a tanúk helyének PaRDeS-szintje.
FORRAS_TARGUM, FORRAS_VULGATA, FORRAS_LXX = VISSZHANG_FORDITASOK
ALAPVONAL_SZOKASOS = 0.80
ALAPVONAL_RITKA = 0.40
LATIN_CSALAD_HOSSZ = 5
GOROG_AUGMENTUM_ELOTAGOK = ('', 'δι', 'κατ', 'επ', 'απ', 'εξ', 'συν', 'προ')
TANU_HAGYOMANYOK = ('gorog', 'latin', 'szir', 'rabbinikus')
TANU_SZINTEK = ('Remez', 'Sod')

# Az arány fokozatai a következtetés mondatához: (alsó határ, fokozat), csökkenő rendben
FOKOK = ((1.0, 'mind'), (0.90, 'szinte'), (0.67, 'tobbseg'), (0.50, 'fele'), (0.0, 'keves'))
VERSENKENTI_KIS = 2     # ha minden szó legfeljebb ennyi helyen áll, a versenkénti pont nem von le következtetést

# 4.12 (tematikus index): a régi `szerep_nave.py` küszöbei
NAVE_MIN_VERS = 2              # a téma legalább ennyi motívumverset érint
NAVE_MIN_SZAZALEK = 1          # a motívumversek aránya a téma összes verséhez legalább ennyi százalék
NAVE_MIN_ARANY = NAVE_MIN_SZAZALEK / 100

# 4.13–4.14 (a Károli-fordítás magyar szavai): a régi `szerep_karoli.py` és `lexikon_general.py` küszöbei
KAROLI_MIN_HELY = 3            # ennyi helytől von le következtetést a 4.13 egy szóról
KAROLI_ALLANDO = 0.67          # a leggyakoribb magyar szó aránya ettől: a szó magyarul is követhető
KAROLI_KULCS_MIN_SOR = 3       # kulcsszava a legalább ennyi helyen álló szónak lehet
KAROLI_KULCS_ARANY = 0.5       # a kulcsszó a szó helyeinek legalább ekkora hányadában áll
KAROLI_ELOTAG_MARADEK = 3      # a kulcsszóval kezdődő szóalak egyezik, ha utána legfeljebb ennyi betű áll
KAROLI_OLVADAS_MIN = 3         # a ritkább szótári alak a legalább ennyi betűs gyakoribb alakba olvad
KAROLI_CSALAD_MIN = 5          # a ragozott maradék a legalább ennyi betűs szótári alakba olvad (szócsalád)
KAROLI_HAMIS_NYITVA = 5        # a hamis párhuzam listája ennyi versig nyitva áll, fölötte összegző mondat és lenyíló (F241 D23, DT-F241zy)

# A BDB idézete a szót a motívum kifejezésével azonosítja, ezért a versben többször álló szó ellenére is példahely
# (DT-F241dnm, #9). H8034, 3.: „in phrase ק׳ בשׁ׳ י׳ Gen 4:26”; H7121, Qal 2.c: „ק׳ בשׁם י׳ call with name of י׳ … Gen 4:26”: a
# vers másik szópárja Énós elnevezése. Az 1Kir 18:24 nem ilyen (ott a vers mindkét szópárja segítségül hívás).
KIFEJEZES_PELDAHELYEK = frozenset({('H8034', '1Móz 4:26'), ('H7121', '1Móz 4:26')})

# 4.7 (Megfelelők a másik nyelven): a pontos megfelelők mondatában ennyi igehely áll (utána „…”); a görög szócsalád
# előtagjai és a tő hossza
HID_HELYEK = 4
GOROG_ELOTAGOK = ('επι', 'κατα', 'κατ', 'δια', 'δι', 'συν', 'εκ', 'απο', 'προ')
GOROG_TO_HOSSZ = 3
GOROG_ELOTAG_MARADEK = 2    # az előtag csak akkor válik le, ha utána ennél több betű marad

# A görög szó betűnkénti latin átírása (a forrásban kiírt, a szótári alaktól eltérő alak kiejtéséhez)
GOROG_BETU_ATIRAS = {
    'α': 'a', 'β': 'b', 'γ': 'g', 'δ': 'd', 'ε': 'e', 'ζ': 'z', 'η': 'ē', 'θ': 'th', 'ι': 'i', 'κ': 'k', 'λ': 'l',
    'μ': 'm', 'ν': 'n', 'ξ': 'x', 'ο': 'o', 'π': 'p', 'ρ': 'r', 'σ': 's', 'ς': 's', 'τ': 't', 'υ': 'y', 'φ': 'ph',
    'χ': 'ch', 'ψ': 'ps', 'ω': 'ō',
}
GOROG_KETTOSHANGZO_ELOTAG = 'αεηο'   # ezek után az υ kettőshangzó része: „u”

# 12. Irodalom és idézés (S8c, DT-F a forráslistáról): a lap forráslistája a számozott szakaszok olvasási naplójából
# (a jegyzék `irodalom` oszlopa szűr). A generátor által nem olvasott, de az adatsorokban megnevezett külső forrás
# (az ókori fordítás a visszhang-táblában, a tanú forrása a tanúk táblájában) a licencleltár kulcsával. Ha a licencleltár
# sorának állapota „tisztázatlan” (LICENC_TISZTAZATLAN), a lapon a címke helyett az `irod.licenc.chain_lineage` mondat áll
# (az orkesztrátor döntése, 2026-11-11: a „tisztázatlan” szó félrevezető; a GK-28 maradéka, S8d: az állapot a B01-ből jön).
# az ókori fordítások táblájából (B38) e szakaszok a héber szó rokon nyelvi sorait, ill. a Septuaginta-társítást veszik, a
# Vulgatát nem mutatják: a Kolofon forrástáblájában a Vulgata nem áll náluk (DT-F241dnm, #19)
VULGATA_NELKULI_SZAKASZOK = ('szocikkek', 'lxx')
IROD_KULSO_LICENC = {'vulgata': 'Vulgata_Clementina', 'glossa': 'Glossa_Ordinaria', 'hcf': 'Tanu_atyak_index',
                     'sefaria': 'Tanu_rabbinikus_index', 'chain_lineage': 'Chain_Lineage_Browser',
                     'macula_heber': 'Macula_heber'}
# A származtatott tábla CC BY-os bemenetei (F212, Kolofon-forrássor; SEMA 2.29: a `bdb_vers_jelentes.tsv` fejlécének
# bemenetei): a Kolofon forrástáblájában saját soron, a saját licencükkel, a származtatott táblát olvasó szakaszokkal. A
# kulcs a származtatott tábla bemenete; az érték a jegyzékbeli bemenetek és a jegyzékben nem álló külső források
# (`IROD_KULSO_LICENC` kulcsai).
KOLOFON_SZARMAZTATOTT = {'B19': (('B08', 'B30'), ('macula_heber',))}
# D23 SZAKASZLISTA-HIANY: a 7. szakasz Alátámasztás-módszermondata (`s7.alat.modszer`) által nevezett források (a héber és
# a görög szöveg, a Septuaginta, a TSK és a Károli-kereszthivatkozások): a Kolofon forrástáblájában a 7. szakasz ezeket
# is olvassa (a kapcsolat-tábla ezekből mért egyezéseket hordoz; a generátor a táblát olvassa, nem a forrásokat).
ALATAMASZTAS_FORRASOK = ('B08', 'B09', 'B35', 'B44', 'B43', 'B72')
LICENC_TISZTAZATLAN = 'tisztazatlan'   # a licencleltár `allapot` értéke: a licenc nincs megadva vagy nem tisztázott

# Kolofon (S8d). A forrástábla alatti kötelező forrásmegjelölések: a licencleltár kulcsai a lapon álló sorrendben (a régi
# generátor halmaza és sorrendje, DT-F218y 3., a D14 bővítésével); a megjelölés akkor áll, ha a lap adatát a kulcshoz
# tartozó forrás adja (a számozott szakaszok olvasott bemenetei, a származtatott táblák bemenetei, a külső források). A második elem None: a szöveg a licencleltár `kotelezo_megjeloles` mezője (a „.; ” határnál önálló
# mondatokra bontva, az ismétlődő mondat egyszer); különben a `kolofon.megjeloles.<elem>` sablonsor (a lap saját
# felhasználási mondata a forrásról).
# A licenckapu (N223, F241.4): minden licencleltár-forrás, amelynek adatát a lap olvassa és `kotelezo_megjeloles`-e nem
# üres, megjelölve áll (a saját mondatával, vagy a mező minden mondata idézetként). A jegyzék egy `licenc_kulcs`-ot visz
# bemenetenként; a több forrás fájlját olvasó bemenet többi forrása itt áll (bemenet -> további licenckulcsok).
LICENC_TARS = {'B10': ('TBESG',), 'B31': ('SDGNT',)}
KOLOFON_MEGJELOLES = (('LSJ', 'lsj'), ('Karoli_versmegfeleltetes', None), ('LXX_versszintu_parok', None),
                      ('OSHL', 'twot'), ('TAHOT', None), ('UBS_DBH', None), ('UBS_DNTG', None),
                      ('tW_szocikkek', 'tw'),
                      # D14 (F241.4, N223): a lap adatát adó további kötelező megjelölésű források
                      ('TBESH', None), ('TBESG', None), ('Strong_szotar', None), ('LXX_OS', None),
                      ('SBLGNT_apparatus', None), ('Macula_heber', None), ('Karoli_KH_javitott', None),
                      ('Tanu_rabbinikus_index', None))
# G7 (F241-K28 (1), DT-F285a): a licencleltár megjelölés-mondatainak licencadói címkéje, (licenckulcs, a mondat
# sorszáma a `kotelezo_megjeloles` mezőben, 0-tól) → `kolofon.megjeloles.cimke.<érték>`. A saját mondatú forrásnak
# (a KOLOFON_MEGJELOLES második eleme nem None) nincs itt sora. Hiányzó pár: a generátor megáll; ugyanannak a mondatnak
# két hordozója két címkét ad: az adatállítás-kapu bukik.
KOLOFON_MEGJELOLES_CIMKE = {('Karoli_versmegfeleltetes', 0): 'lxx_morph', ('Karoli_versmegfeleltetes', 1): 'stepbible',
                            ('LXX_versszintu_parok', 0): 'lxx_morph', ('LXX_versszintu_parok', 1): 'stepbible',
                            ('TAHOT', 0): 'stepbible', ('UBS_DBH', 0): 'ubs_dbh', ('UBS_DNTG', 0): 'ubs_dntg',
                            ('TBESH', 0): 'stepbible', ('TBESH', 1): 'stepbible', ('TBESH', 2): 'stepbible',
                            ('TBESG', 0): 'stepbible', ('TBESG', 1): 'stepbible', ('TBESG', 2): 'stepbible',
                            ('Strong_szotar', 0): 'open_scriptures', ('Strong_szotar', 1): 'open_scriptures',
                            ('LXX_OS', 0): 'lxx_morph', ('LXX_OS', 1): 'open_scriptures',
                            ('SBLGNT_apparatus', 0): 'sblgnt', ('Macula_heber', 0): 'macula',
                            ('Karoli_KH_javitott', 0): 'karoli', ('Tanu_rabbinikus_index', 0): 'sefaria'}
# a szerzőségi mondatban felsorolt értelmező rések (a kézi forrásból jövő rések), a lapon álló sorrendben; a rés neve a
# szakaszrend címe
SZERZOSEG_RESEK = ('kivonat', 'miert_fontos', 'minosites', 'alatamasztas', 'ertelmezes', 'modszertan')
PROZA_MODELL_KEZI = 'manual'   # a kiadás `proza_modell` mezője, ha a modell nincs rögzítve (DT492)
SZERZO_ATNEZES = 'felhasználó'   # a lapátnézés és a lapjavítás `ki` / `jovahagyta` értéke: a szerző
# A szerzői jóváhagyás tárgya (GK-27, T9; DT933 (1): „a kézi prózára és az adatra”): a jegyzék azon bemenetei, amelyek
# a motívum kézi forrását vagy a motívumra kulcsolt kézi adatát hordozzák. A lenyomat (`bemenet/jovahagyas.py`) a
# motívum saját fájljából az egészet, a táblákból a fejlécet és a motívum sorait veszi. Ha a jóváhagyott lapváltozat
# óta ezek közül egy sem változott, a lapváltozás csak generált: változásjegyzék-sort kér, új nézést nem. Nincs itt:
# a kiadási és átnézési napló (B48), a befagyasztás (B59), a generátor saját táblái (B65, B66, B68) és a több
# motívum közös forrás- és szótári adata (konkordancia, fordítások): ezek változása a generált blokkokat érinti.
JOVAHAGYAS_BEMENETEK = ('B02', 'B03', 'B04', 'B38', 'B39', 'B40', 'B45', 'B46', 'B47', 'B50', 'B53', 'B56', 'B67',
                        'B70', 'B76')
# A jóváhagyás tárgyának minden motívumra szóló sorai (D20 (2), F241.5b): ezekben a táblákban az `id` oszlop `*` értékű
# sora (az elutasítási okok lapra kerülő kézi címkéje és megjegyzése) minden motívum lapján megjelenik, ezért minden
# motívum lenyomatában benne van; a változása új nézést kér.
JOVAHAGYAS_MINDEN_MOTIVUM = {'B56': 'id'}
MINDEN_MOTIVUM_ID = '*'
