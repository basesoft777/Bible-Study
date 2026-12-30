"""lapgen.bemenet.vizsgalt — a vizsgált helyek döntésnaplójának soronkénti szerkezete a „3. Kizárt és vizsgált
helyek” táblájához (S9a).

Bemenet: B04 (a jelöltek döntésnaplója: a motívum elutasított és nyitva maradt előfordulás-jelöltjei) és B56 (az
elutasítási okok). A sor két szabad mezője közül a `forras_kereses` belső szöveg: a réteg csak a szerkezetét olvassa
ki (melyik gyűjtemény vagy keresés jelölte, melyik szóra, melyik hálóban, hány verset fed a csoportos sor), a lapra
a szerkezetből sablonmondat kerül (a régi `szerep_kizart.jeloles_oka` és a lap utólagos cseréi helyett). A
mezőben álló megszorítás (pl. „Hif'íl-alakok”) kulcs (DT926): az olvasói neve a névtábla `kereses_megszoritas`
típusából jön, ismeretlen megszorításnál BemenetHiba.

Az `indoklas` kézi próza, a DT884 szerint a végleges alakjában: a réteg nem tisztít, a nem olvasói szövegen megáll
(`kereszthiv._indok`); ahol az indoklás belső szót hordoz, a lapon a kézzel írt olvasói alakja áll (B76, D15). Két szerkezet bomlik le róla: az összesítő sor eleje („Összesítő sor N versre (…):”, a régi
lap „A sor N verset foglal össze …” cseréje helyett sablonmondat) és a csoportos kizárás szerkesztői döntésének
záró mondata (a dátum és az idézet a döntés nyoma, a lapon sablonmondat áll).

A forrás-mező és az indoklás proveniencia-farka, valamint a döntés nyoma a jegyzet megjegyzésébe kerül
(proveniencia), változatlanul; a közös proveniencia-sor jele (‹K1› …) a számításé.
"""
import re

from lapgen.bemenet import dontes as dontes_be
from lapgen.bemenet import kereszthiv as kh
from lapgen.bemenet import olvasoi_indok as olvasoi_be
from lapgen.bemenet.jegyzek import BemenetHiba
from lapgen.bemenet.konyvek import b63_konyvek
from lapgen.bemenet.nyelv import b65_nevtabla
from lapgen.ertekek import AjanlasFajta, Dontes, JelolesFajta, VizsgaltCsoport, VizsgaltJegyzetFajta
from lapgen.szoveg import Strong, prov

_ELOFORDULAS_JELOLT = 'elofordulas'
_MEZO_ELVALASZTO = ' | '
_NAPLO_RX = re.compile(r';\s*napló:')
_STRONG_RX = re.compile(r'\b[HG]\d{4}[a-z]?\b')
_ATIRAS_RX = re.compile(r'\s*\([^()]*\)')
_SCOPE_RX = re.compile(r'\bscope=([^|]*)')
_KORPUSZOK = ('TAHOT', 'TAGNT')
MEGSZORITAS_TIPUS = 'kereses_megszoritas'     # a névtábla típusa (DT926)
_SZAM_U_RX = re.compile(r'^F\d+ U\d:')          # a mérés munkanaplóbeli tétele („F123 U2: …”): forrásleírás nélkül
_HELYORZO_RX = re.compile(r'(?<![\w-])(?:DT|N|D)-F\d+[a-z]*\b')
_NYOM_ELVALASZTO = ' · '
# a teljesség-mérés hálói a forrás-mezőben (a régi `szerep_kizart.TELJESSEG_HALOK` kulcsai, a rendjükkel); a háló
# olvasói neve a névtábla `halo_kereses` sora
_HALOK = (('szópár-háló', 'szopar'), ('Strong-háló', 'strong'), ('szótár (', 'szotar'), ('Károli-szó', 'karoli'),
          ('LXX-többlet', 'lxx_tobblet'), ('Septuaginta-híd', 'lxx_hid'))
# a csoportos sor versszáma: egyetlen út, a döntésnapló réteg mintája (M-NYERS)
_CSOPORT_RX = dontes_be._CSOPORT_VERSSZAM_RX
_OSSZESITO_ELEJE_RX = re.compile(r'^Összesítő sor (\d+) versre \((?:a sor igehelye a blokk egy verse áll|az első itt '
                                 r'áll)\):\s*')
_SZERKESZTOI_ZARO_RX = re.compile(r'\s*A felhasználó döntése \(\d{4}-\d\d-\d\d: „[^”]*”\) szerint blokk-kizárás\.$')
_TEMATIKUS_RX = re.compile(r'^tematikus:')
# a DT1028 ágai (a régi `szerep_kizart.jeloles_oka` mintái)
_ABLAK_RX = re.compile(r'±(\d+)\s*vers')
_ZAROJEL_RX = re.compile(r'\(([^)]*)\)')
_JELOLT_PY = 'jelolt.py '
_GEPI_SCOPE_RX = re.compile(r'(?:^|\|)\s*scope=(?!manual\b)\S')
# a forrás-mező proveniencia-hármasa (a régi `szerep_kizart.PROV_HARMAS`): scope, forrás, a lekérdezés további mezői,
# dátum, csatorna
_SEP = r'\s\\?\|\s*'
PROV_HARMAS = re.compile(r'scope=[^|`\n]*?' + _SEP + r'forras=[^|`\n]*?(?:' + _SEP + r'(?!ts=)[a-z_]+=[^|`\n]*?)*'
                         + _SEP + r'ts=[0-9T:Z-]+(?:' + _SEP + r'csatorna=[a-z_]+)?')


class Jeloles:
    """A jelölés oka: a fajta és a paraméterei. `ajanlas`: a kereszthivatkozás-ajánlás szerkezete (`kh.Ajanlas`);
    `strongok`: a keresett szavak; `halok`: a teljesség-mérés hálóinak kulcsa (üres: a forrás nem nevezi meg);
    `csoport_versszam`: a csoportos sor versszáma (egyenkénti sornál None). A DT1028 ágainak mezői:
    `szocsoportok`: a rokon-keresés szócsoportjai (Strong-számok csoportonként); `ablak`: a keresés versablaka
    (±n vers; None: nincs ablak); `korpuszok`: a keresett szövegkorpuszok kulcsa; `szakasz`: a jelöltkeresés
    igeszakasza."""
    __slots__ = ('fajta', 'ajanlas', 'strongok', 'halok', 'csoport_versszam', 'szocsoportok', 'ablak', 'korpuszok',
                 'szakasz')

    def __init__(self, fajta, ajanlas=None, strongok=(), halok=(), csoport_versszam=None, szocsoportok=(),
                 ablak=None, korpuszok=(), szakasz=None):
        self.fajta, self.ajanlas, self.strongok = fajta, ajanlas, strongok
        self.halok, self.csoport_versszam = halok, csoport_versszam
        self.szocsoportok, self.ablak, self.korpuszok = szocsoportok, ablak, korpuszok
        self.szakasz = szakasz


class Jegyzet:
    """A sor jegyzete (a cellán túli jelölési forrás): a fajta, a szavak, a megszorítás és a korpuszok kulcsa."""
    __slots__ = ('fajta', 'strongok', 'megszoritas', 'korpuszok')

    def __init__(self, fajta, strongok=(), megszoritas=None, korpuszok=()):
        self.fajta, self.strongok, self.megszoritas, self.korpuszok = fajta, strongok, megszoritas, korpuszok


class VizsgaltSor:
    """A döntésnapló egy elutasított vagy nyitva maradt előfordulás-jelöltje.

    `versek`: az igehely versei (a tartomány kibontva); `csoport`: a jelölés forráscsoportja; `indok`: az indoklás
    darabjai (`kh.IndokDarab`), az összesítő eleje és a szerkesztői záró mondat nélkül; `osszesito`: az összesítő sor
    versszáma az indoklás elejéről (None, ha nem összesítő sor); `szerkesztoi_zaro`: a csoportos kizárás szerkesztői
    döntésének záró mondata állt-e az indoklás végén; `ok`: az elutasítás oka (`dontes_be.Ok`; nyitott sornál None);
    `ok_ismetles`: az indoklás eleje maga kimondja-e az okot; `jegyzet_nyers`: a jegyzet megjegyzésének nyers
    szövege (a régi lábjegyzet alakja: a forrás-mező, az indoklás proveniencia-farka és a döntés nyoma), belső
    szövegként; `osszevonas_kulcs`: a sorok
    összevonásának kulcsa (azonos kulcsú, egymást követő versek egy sorba kerülnek); `sajat_indok`: az elutasított sor
    indoklása többet mond, mint az ok közös címkéje és leírása (a melléklet kiírja; DT-F241dnm)."""
    __slots__ = ('igehely', 'versek', 'dontes', 'csoport', 'jeloles', 'jegyzet', 'indok', 'osszesito',
                 'szerkesztoi_zaro', 'ok', 'ok_ismetles', 'jegyzet_nyers', 'osszevonas_kulcs', 'lapra', 'sajat_indok')


def nyom_lapra(dontes_ref):
    """A `dontes_ref` megjegyzésbe kerülő alakja (a régi `szerep_kizart.nyom_lapra`): a helyőrző alakú azonosító
    nélkül; üres, ha nem marad semmi."""
    elemek = [e.strip() for e in (dontes_ref or '').split(_NYOM_ELVALASZTO)]
    return _NYOM_ELVALASZTO.join(e for e in elemek if e and not _HELYORZO_RX.search(e))


def _korpuszok(b, forras):
    m = _SCOPE_RX.search(forras)
    scope = m.group(1) if m else ''
    return tuple(b.kulcs('B04', 'korpusz', k) for k in _KORPUSZOK if k in scope)


def _strongok(fo, igehely):
    """A keresés Strong-számai; üres lista BemenetHiba (GK-06: üres szólistával tört mondat lenne)."""
    strongok = tuple(Strong(s) for s in _STRONG_RX.findall(fo))
    if not strongok:
        raise BemenetHiba('B04: %s: a keresés nem nevez meg Strong-számot: %s' % (igehely, fo[:80]))
    return strongok


def _ablak(fo, igehely):
    """A keresés versablaka (`±n vers`); hiánya BemenetHiba (GK-06: az ablak nélküli mondat tört lenne)."""
    m = _ABLAK_RX.search(fo)
    if not m:
        raise BemenetHiba('B04: %s: a keresés versablaka (`±n vers`) nem olvasható ki: %s' % (igehely, fo[:80]))
    return int(m.group(1))


def _korpusz_kotelezo(korpuszok, fo, igehely):
    if not korpuszok:   # GK-06: néma hiány nincs (üres korpuszlistával tört mondat lenne)
        raise BemenetHiba('B04: %s: a keresés korpusza nem állapítható meg: %s' % (igehely, fo[:80]))
    return korpuszok


def _jeloles(b, fo, forras, konyvek, igehely):
    """(csoport, jelölés, jegyzet) a forrás-mező első részéből: a régi `szerep_kizart.jeloles_oka` minden ága, a
    régi sorrendben (DT1028; a sorrend számít, mert több ág a mező belsejében keres). Ismeretlen fajta BemenetHiba:
    a lap nem találgat."""
    if kh.ajanlasbol(fo):
        a = kh._ajanlas(fo, konyvek)
        csoport = VizsgaltCsoport.TSK if a.fajta in (AjanlasFajta.TSK, AjanlasFajta.TSK_ALACSONY) \
            else VizsgaltCsoport.KAROLI
        return csoport, Jeloles(JelolesFajta.AJANLAS, ajanlas=a), None
    if fo.startswith('scan'):
        ajanlas = None
        if 'TSK' in fo:   # az aleset (a régi „, TSK-ajánlással”): `scan <Strong>; TSK <hely> (Votes=n)`
            fo, _, tsk = (r.strip() for r in fo.partition(';'))
            ajanlas = kh._ajanlas(tsk, konyvek) if kh.ajanlasbol(tsk) else None
            if ajanlas is None or ajanlas.fajta not in (AjanlasFajta.TSK, AjanlasFajta.TSK_ALACSONY):
                raise BemenetHiba('B04: %s: a szókeresés melletti TSK-ajánlás alakja ismeretlen (`scan …; TSK …` '
                                  'kell): %s' % (igehely, forras[:80]))
        strongok = tuple(Strong(s) for s in _STRONG_RX.findall(fo))
        if not strongok:
            raise BemenetHiba('B04: %s: a szókeresés nem nevez meg Strong-számot: %s' % (igehely, fo[:80]))
        jeloles = Jeloles(JelolesFajta.SZO_TSK if ajanlas else JelolesFajta.SZO, ajanlas=ajanlas, strongok=strongok)
        if fo.startswith('scan:'):
            maradek = _ATIRAS_RX.sub('', _STRONG_RX.sub('', fo[len('scan:'):])).strip(' ,;')
            if not maradek:
                return VizsgaltCsoport.KERESES, jeloles, None
            if maradek not in b65_nevtabla(b).nyers_nevek(MEGSZORITAS_TIPUS):
                raise BemenetHiba('B04: %s: a szókeresés megszorításának nincs olvasói neve (a névtábla `%s` típusa): '
                                  '%r' % (igehely, MEGSZORITAS_TIPUS, maradek))
            return VizsgaltCsoport.KERESES, jeloles, Jegyzet(VizsgaltJegyzetFajta.SZOKERESES, strongok=strongok,
                                                             megszoritas=b.kulcs('B04', MEGSZORITAS_TIPUS, maradek))
        korpuszok = _korpuszok(b, forras)
        if not korpuszok:
            raise BemenetHiba('B04: %s: a szókeresés korpusza nem állapítható meg: %s' % (igehely, forras[:80]))
        return VizsgaltCsoport.KERESES, jeloles, Jegyzet(VizsgaltJegyzetFajta.KERESES_KORPUSZ, strongok=strongok,
                                                         korpuszok=korpuszok)
    if fo.startswith('kollokacio'):
        return VizsgaltCsoport.KERESES, Jeloles(JelolesFajta.SZOPAR, strongok=_strongok(fo, igehely)), None
    if fo.startswith('motívumközi'):
        return VizsgaltCsoport.KERESES, Jeloles(JelolesFajta.MOTIVUMKOZI), None
    if 'Seol-scan' in fo:
        return VizsgaltCsoport.KERESES, Jeloles(JelolesFajta.KORNYEZET, ablak=_ablak(fo, igehely),
                                                korpuszok=_korpusz_kotelezo(_korpuszok(b, forras), fo, igehely)), None
    if 'visszakeresés' in fo:   # a korpusz a mezőben megnevezett szövegfájlból (`TAHOT_kivonat.tsv`)
        korpuszok = tuple(b.kulcs('B04', 'korpusz', k) for k in _KORPUSZOK if k in fo)
        return VizsgaltCsoport.KERESES, Jeloles(JelolesFajta.VISSZAKERESES,
                                                korpuszok=_korpusz_kotelezo(korpuszok, fo, igehely)), None
    if _TEMATIKUS_RX.match(fo):
        return VizsgaltCsoport.SZERKESZTOI, Jeloles(JelolesFajta.TEMATIKUS), None
    if kh.naplobol(fo, forras):
        return VizsgaltCsoport.SZERKESZTOI, Jeloles(JelolesFajta.NAPLO), None
    if fo.startswith('BDB'):
        return VizsgaltCsoport.SZERKESZTOI, Jeloles(JelolesFajta.SZOTAR,
                                                    strongok=tuple(Strong(s) for s in _STRONG_RX.findall(fo))), None
    if fo.startswith(('study', 'döntési fájl')):
        return VizsgaltCsoport.SZERKESZTOI, Jeloles(JelolesFajta.TANULMANY), None
    if fo.startswith('négyforrásos audit'):
        return VizsgaltCsoport.SZERKESZTOI, Jeloles(JelolesFajta.AUDIT), Jegyzet(VizsgaltJegyzetFajta.NAPLO)
    if 'teljesség-mérés' in fo:
        halok = tuple(b.kulcs('B04', 'halo', kulcs) for minta, kulcs in _HALOK if minta in fo)
        m = _CSOPORT_RX.search(fo)
        n = int(m.group(1)) if m else None
        if n is not None:
            jegyzet = None
        elif _SZAM_U_RX.match(fo):
            jegyzet = Jegyzet(VizsgaltJegyzetFajta.ADATTABLAK)
        else:
            jegyzet = Jegyzet(VizsgaltJegyzetFajta.TELJESSEG_EGYENKENT)
        return VizsgaltCsoport.KERESES, Jeloles(JelolesFajta.TELJESSEG, halok=halok, csoport_versszam=n), jegyzet
    if fo.startswith('pozíció-alapú frázis-keresés'):
        return VizsgaltCsoport.KERESES, Jeloles(JelolesFajta.FRAZIS), None
    if fo.startswith('rokon '):   # `rokon (G4151|G4152) × (G5590|G5591) ±1 vers`
        csoportok = tuple(tuple(Strong(s) for s in _STRONG_RX.findall(g)) for g in _ZAROJEL_RX.findall(fo))
        if len(csoportok) != 2 or not all(csoportok):   # a jóváhagyott mondat két szócsoportot nevez meg
            raise BemenetHiba('B04: %s: a rokon-keresés két szócsoportja nem olvasható ki: %s' % (igehely, fo[:80]))
        return VizsgaltCsoport.KERESES, Jeloles(JelolesFajta.ROKON, strongok=tuple(s for g in csoportok for s in g),
                                                szocsoportok=csoportok, ablak=_ablak(fo, igehely)), None
    if fo.startswith('csalad '):
        return VizsgaltCsoport.KERESES, Jeloles(JelolesFajta.SZOCSALAD, strongok=_strongok(fo, igehely)), None
    if fo.startswith('lanc'):
        korpuszok = _korpuszok(b, forras)
        if not korpuszok:   # GK-06: néma hiány nincs (üres korpuszlistával tört mondat lenne)
            raise BemenetHiba('B04: %s: a lánc-keresés korpusza nem állapítható meg: %s' % (igehely, forras[:80]))
        return VizsgaltCsoport.KERESES, Jeloles(JelolesFajta.LANC), Jegyzet(VizsgaltJegyzetFajta.LANC,
                                                                             korpuszok=korpuszok)
    if fo.startswith(_JELOLT_PY):   # `eszkozok/jelolt.py --ir` sora: `jelolt.py <szakasz>`
        return VizsgaltCsoport.KERESES, Jeloles(JelolesFajta.SZAKASZ, szakasz=dontes_be._igehely(
            fo[len(_JELOLT_PY):], 'B04')), None
    # az általános szabály: a lekérdezés saját proveniencia-sora (nem `manual` scope) gépi keresést jelez; a teljes
    # mezőn, mert a proveniencia a ` | ` utáni részben áll
    if _GEPI_SCOPE_RX.search(forras):
        return VizsgaltCsoport.KERESES, Jeloles(JelolesFajta.GEPI), None
    raise BemenetHiba('B04: %s: a jelölés forrása nincs leképezve a 3. szakasz táblájára: %s' % (igehely, fo[:120]))


def indoklas_bontas(szoveg):
    """Az indoklás két lebontott szerkezete: (összesítő versszám vagy None, szerkesztői záró mondat volt-e, a lapra
    kerülő maradék szöveg). Az olvasói indoklások táblája (B76) is ezzel számolja a lapra kerülő szöveget."""
    osszesito = None
    m = _OSSZESITO_ELEJE_RX.match(szoveg)
    if m:
        osszesito = int(m.group(1))
        szoveg = szoveg[m.end():]
    zaro = _SZERKESZTOI_ZARO_RX.search(szoveg)
    if zaro:
        szoveg = szoveg[:zaro.start()]
    return osszesito, bool(zaro), szoveg


def _indoklas(b, olvasoi, szoveg, igehely):
    """(összesítő versszám vagy None, szerkesztői záró mondat volt-e, az indoklás darabjai, a lapra kerülő szöveg).
    A lapra kerülő szöveg az olvasói alak, ha van (B76, D15), különben a szókincs-kapun átmenő indoklás. Egyetlen
    versre szóló összesítő sornál a B76 a teljes (előtagos) indoklás hash-ére kulcsolt egyes számú alakot adhat: a
    közös indoklás-szöveg a többversű sorokon többes számú marad (DT-F241dno, 11.)."""
    teljes = szoveg
    osszesito, zaro, szoveg = indoklas_bontas(szoveg)
    if not szoveg.strip():
        return osszesito, zaro, (), None
    if osszesito == 1 and olvasoi.van(teljes):
        szoveg = teljes
    lathato, b_id, mezo = olvasoi.lapra(szoveg, igehely)
    return osszesito, zaro, kh._indok(b, lathato, igehely, b_id, mezo), (lathato, b_id, mezo)


def _norma(szoveg):
    """Összevetési kulcs: a záró pont és a kis- és nagybetű nem különbség."""
    return szoveg.strip().rstrip('.').casefold()


def vizsgalt_sorok(b, motivum):
    """A B04 elutasított és nyitva maradt előfordulás-jelöltjei a döntésnapló sorrendjében, a 3. szakasz
    táblájához."""
    konyvek = b63_konyvek(b)
    okok = dontes_be.b56_okok(b, motivum)
    olvasoi = olvasoi_be.b76_olvasoi_indoklasok(b, motivum)
    tabla = dontes_be.jeloltnaplo_tabla(b, tovabbi=('dontes_ref',))
    idx = {o: tabla.oszlop(o) for o in dontes_be._JELOLT_OSZLOPOK + ('dontes_ref',)}
    ki = []
    for sor in tabla.sorok:
        if sor[idx['id']] != motivum.kod or sor[idx['jelolt_tipus']] != _ELOFORDULAS_JELOLT:
            continue
        try:
            dontes = Dontes(sor[idx['dontes']])
        except ValueError:
            raise BemenetHiba('B04: ismeretlen döntés-érték: %r (%s)' % (sor[idx['dontes']], sor[idx['igehely']])) \
                from None
        if dontes not in (Dontes.ELUTASITVA, Dontes.NYITVA):
            continue
        igehely_kod = sor[idx['igehely']].strip()
        forras = sor[idx['forras_kereses']]
        fo = _NAPLO_RX.split(forras.split(_MEZO_ELVALASZTO)[0].strip())[0].strip()
        csoport, jeloles, jegyzet = _jeloles(b, fo, forras, konyvek, igehely_kod)
        indok_fo, sep, farok = sor[idx['indoklas']].partition(_MEZO_ELVALASZTO)
        osszesito, zaro, indok, lapra = _indoklas(b, olvasoi, indok_fo, igehely_kod)
        lathato = lapra[0] if lapra else ''
        if osszesito is not None and osszesito != jeloles.csoport_versszam:
            # az összesítő eleje és a forrás-mező versszáma ugyanaz az adat: eltérésnél a réteg megáll (M-NYERS)
            raise BemenetHiba('B04: %s: az indoklás összesítő eleje (%d vers) és a forrás-mező versszáma (%s) eltér'
                              % (igehely_kod, osszesito, jeloles.csoport_versszam))
        ok = okok.besorol(b.belso('B04', 'indoklas', indok_fo)) if dontes is Dontes.ELUTASITVA else None
        v = VizsgaltSor()
        v.igehely = dontes_be._igehely(igehely_kod, 'B04')
        v.versek = dontes_be.tartomany_versei(igehely_kod)
        v.dontes, v.csoport, v.jeloles, v.jegyzet, v.indok = dontes, csoport, jeloles, jegyzet, indok
        v.osszesito, v.szerkesztoi_zaro, v.ok = osszesito, zaro, ok
        v.lapra = (lapra + (igehely_kod,)) if lapra else None
        v.sajat_indok = bool(ok is not None and lapra) and _norma(lathato) not in {
            _norma(x.ertek) for x in (ok.cimke, ok.megjegyzes) if x is not None}
        # az összesítő sornál is (Z13, O53): ott az ok különben a cellában kétszer állt
        v.ok_ismetles = bool(ok is not None and indok and (kh.cimke_ismetles(ok.cimke.ertek, lathato)
                                                           or kh.cimke_tartalom_ismetles(ok.cimke.ertek, lathato)))
        nyom = nyom_lapra(sor[idx['dontes_ref']])
        lj = 'forrás: `%s`' % forras
        if sep:
            lj += ' · ' + farok
        if nyom:
            lj += ' · a döntés nyoma: `%s`' % nyom
        v.jegyzet_nyers = b.belso('B04', 'jegyzet_nyers', lj).szoveg
        v.osszevonas_kulcs = osszevonas_kulcs(forras, sor[idx['indoklas']], dontes, sor[idx['dontes_ref']])
        ki.append(v)
    return tuple(ki)


def osszevonas_kulcs(forras, indoklas, dontes, dontes_ref):
    """A sor-összevonás kulcsa (F280.12): a nyers `dontes_ref` áll, nem a lapra kerülő nyom, mert a helyőrző kihagyása
    az összevonást a döntés számozásától tenné függővé; a helyőrző és a végleges szám egy-egyértelmű."""
    return (forras, indoklas, dontes, dontes_ref)


# a mondathatár: írásjel, szóköz, nagybetűs vagy idézőjeles mondatkezdet (a záró mondat leválasztásához)
_MONDATHATAR_RX = re.compile(r'(?<=[.!?])\s+(?=[„"A-ZÁÉÍÓÖŐÚÜŰ])')


def _zaro_mondat(szoveg):
    """Az indoklás utolsó mondata és az előtte álló rész: (eleje, zaró mondat); egy mondatnál (szöveg, None)."""
    darabok = _MONDATHATAR_RX.split(szoveg.rstrip())
    if len(darabok) < 2:
        return szoveg, None
    return szoveg.rstrip()[:len(szoveg.rstrip()) - len(darabok[-1])].rstrip(), darabok[-1]


def kozos_zaro(b, sorok, min_sor, min_szo):
    """A táblában sok sor végén álló azonos záró mondat (F241.Z16, O49): ha egy legalább `min_szo` szavas utolsó
    mondat legalább `min_sor` sor indoklásának végén áll, és minden sor indoklása ezzel zárul (#75), a sorokról leválik, és egyszer, a tábla alatt kerül a lapra.
    Visszaad: (a közös mondat kézi szövegként vagy None, a sorok: a leválasztottaknál új indoklás-darabokkal). Az
    indoklás szövege nem változik, csak a lapra kerülő tagolása; a mondat a forrás saját szava."""
    szamlalo = {}
    for v in sorok:
        if v.lapra is None:
            continue
        _eleje, zaro = _zaro_mondat(v.lapra[0])
        if zaro is not None and len(zaro.split()) >= min_szo:
            szamlalo[zaro] = szamlalo.get(zaro, 0) + 1
    jeloltek = sorted((n, m) for m, n in szamlalo.items() if n >= min_sor)
    if not jeloltek:
        return None, sorok
    mondat = jeloltek[-1][1]
    # a mondat csak ott áll a táblák fölött, ahol minden sorra igaz: minden sor indoklása ezzel zárul (az integrátori
    # átolvasás #75; döntésfájl 2026-12-05, a 8. gazdának; az (a) út, mert az „igaz” tartalmi ítélet, és a motívumlista a
    # kódban GK-05); különben a sorokon marad, ahol a tábla-jegyzet lépés egyszer, a tábla alatt adja
    if any(v.lapra is not None and _zaro_mondat(v.lapra[0])[1] != mondat for v in sorok):
        return None, sorok
    forras = None
    for v in sorok:
        if v.lapra is None:
            continue
        lathato, b_id, mezo, igehely = v.lapra
        eleje, zaro = _zaro_mondat(lathato)
        if zaro != mondat:
            continue
        forras = forras or (b_id, mezo)
        v.indok = kh._indok(b, eleje, igehely, b_id, mezo)
    return b.kezi(forras[0], forras[1], mondat), sorok


def proveniencia_harmasok(szoveg):
    """A belső szöveg proveniencia-hármasai (a közös jel számításához), a `\\|` escape nélkül."""
    return [m.group(0).replace('\\|', '|') for m in PROV_HARMAS.finditer(szoveg)]


def proveniencia_csere(szoveg, sorszamok):
    """A belső szöveg proveniencia-hármasai helyén a közös jel (‹K<n>›, a `sorszamok` szerint, ahol van); az
    eredmény proveniencia."""
    def jel(m):
        n = sorszamok.get(m.group(0).replace('\\|', '|'))
        return '‹K%d›' % n if n is not None else m.group(0)
    return prov('{}', PROV_HARMAS.sub(jel, szoveg))


# A proveniencia-hármas olvasói alakja a közös forrásmegjelölés megjegyzésébe (a régi `_prov_olvasoi` és
# `olvasoi_forrasnev` szabálya, a 3. szakasz forrásfájljaira; megjegyzés, nem látható szöveg).
_FAJL_RX = re.compile(r'(?:[\w.-]+/)*[\w-]+\.(?:tsv|py|md|txt|json)')
_FAJL_NEVEK = (
    (re.compile(r'(?:[\w.-]+/)*[\w-]*_kereszthivatkozas_naplo\.md'), 'a motívum korábbi kereszthivatkozás-naplója'),
    (re.compile(r'(?:[\w.-]+/)*F123_teljesseg_[\w-]+?(?:_blokkok)?\.(?:md|tsv)'), 'a lap teljesség-mérése'),
    (re.compile(r'(?:[\w.-]+/)*F123_[\w-]+\.(?:md|tsv|py)'), 'a lap munkanaplója'),
    (re.compile(r'(?:[\w.-]+/)*teljesseg_meres\.py'), 'a teljesség-mérő'),
    (re.compile(r'(?:[\w.-]+/)*TAHOT_kivonat\.tsv'), 'a STEPBible héber szövege (TAHOT)'),
    (re.compile(r'(?:[\w.-]+/)*TAGNT_(?:kivonat|valtozatok)\.tsv'), 'a STEPBible görög szövege (TAGNT)'),
    (re.compile(r'(?:[\w.-]+/)*lekerdez\.py'), 'a szókereső eszköz'),
    (re.compile(r'(?:[\w.-]+/)*jeloltek\.tsv'), 'a vizsgált helyek döntésnaplója'),
    (re.compile(r'(?:[\w.-]+/)*[\w-]+\.py'), 'a lap generátora'),
    (re.compile(r'(?:[\w.-]+/)*[\w-]+\.tsv'), 'a lap adattáblája'),
    (re.compile(r'(?:[\w.-]+/)*[\w-]+\.(?:txt|json)'), 'a lap adatforrása'),
    (re.compile(r'(?:[\w.-]+/)*[\w-]+\.md'), 'a lap munkaanyaga'),
)
_FORRAS_MEZO_RX = re.compile(r'forras=([^|]+)')
_TS_DATUM_RX = re.compile(r'ts=(\d{4}-\d{2}-\d{2})')


def prov_olvasoi(harmas):
    """A proveniencia-hármas olvasói alakja (proveniencia): a forrásfájlok olvasói neve, a kézi szerkesztés és a
    dátum."""
    forras = _FORRAS_MEZO_RX.search(harmas)
    datum = _TS_DATUM_RX.search(harmas)
    nevek = []
    for f in re.split(r'[+,;]\s*', (forras.group(1) if forras else '').strip()):
        f = re.sub(r'\s*\(.*$', '', f).strip()
        if not f or not _FAJL_RX.fullmatch(f):
            continue
        nev = next((n for rx, n in _FAJL_NEVEK if rx.fullmatch(f)), None)
        if nev and nev not in nevek:
            nevek.append(nev)
    if 'scope=manual' in harmas and 'kézi szerkesztés' not in nevek:
        nevek.append('kézi szerkesztés')
    return prov('forrás: {}{}', '; '.join(nevek) or 'a lap munkaanyaga', (', ' + datum.group(1)) if datum else '')
