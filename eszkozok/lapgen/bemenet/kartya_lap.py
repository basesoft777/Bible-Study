"""lapgen.bemenet.kartya_lap — a 4.2 Mélységi szócikk kártyáinak tartalma (S3b: BDB; S3c: Thayer).

Szavanként egy kártya, két réteggel. Az olvasói réteg: a jelentések rendje a szótár szerint (a motívumot hordozó
pont félkövér) és az, hogy a motívum helyein melyik pontban áll a szó. A szótári apparátus (összecsukva): a szócikk
feje, a hordozó szakaszok kibontva, a többi összecsukott futamokban, a szótár szövege szegmentált idézetként (a
`bemenet.kartya` lánca: kiemelés, forrásjavítás, irányjel, rövidítés-feloldás, Károli-számozás, majd a kész lap
lépései).

A kártya szövege a forrás szövegéből készül (glossza, első tagmondat, kiemelés, a régi lánc lépései), ezért ez a
bemeneti réteg része; a kimenet burkolókból (idézet, kézi szöveg) és jelölésekből áll, szabad szöveg nélkül. A lapmodellt a
`szamitas.kartya` állítja elő belőle, a mondat a megjelenítőben, a sablontáblából készül. A régi szabályok helye:
`naplok/F218_folytatas.md` „Az S3b terve”.
"""
import dataclasses
import re
import unicodedata
from typing import Optional, Tuple

import bdb_rovidites
import szotari_glossza

from lapgen.bemenet import gerinc as gerinc_be
from lapgen.bemenet import kartya as K
from lapgen.bemenet import thayer_versszam
from lapgen.bemenet.jelolt import Jelolt, JeloltHiba
from lapgen.szoveg import Igehely, Strong

SZOTAR_BDB, SZOTAR_THAYER = 'BDB', 'Thayer'
_TILTOTT_OSZLOPOK = ('magyar_alak', 'minta')
_FEJ, _TAGOLATLAN = 'fej', 'tagolatlan'


def b58_tiltott_fordulatok(b):
    """B58 — a tiltott fordulatok: [(magyar alak, lefordított minta)] (a régi `tiltott_talalatok` mintái, kis- és
    nagybetűtől függetlenül)."""
    def betolt():
        return tuple((r['magyar_alak'], re.compile(r['minta'], re.I))
                     for r in b._tabla('B58', oszlopok=_TILTOTT_OSZLOPOK).szotarak() if r['minta'])
    return b.egyszer('B58', betolt)


def _tiltott_kapu(k, strong, szocikkek, szotar):
    """GK-06 (az 5. ellenőrzés E4 tétele): a régi kártya a tiltott fordulatot tartalmazó magyar szöveg alá
    ⓘ-megjegyzést írt („ismert hiány: … tiltott fordulatot tartalmaz”); ez az ág nincs portolva, ezért a kártya
    ilyenkor kimondott hibával megáll (nem némán marad el a megjegyzés). A szöveg a fej és a szakaszok magyar
    szövege, ahogy a régi `gerinc_blokk` vizsgálta."""
    tiltott = b58_tiltott_fordulatok(k.b)
    talalat = []
    for sz in szocikkek:
        for elem in ([sz['fej']] if sz['fej'] else []) + list(sz['szakaszok']):
            hu = elem[2] or ''
            talalat.extend('%s (%s)' % (alak, elem[0]) for alak, minta in tiltott if minta.search(hu))
    if talalat:
        raise JeloltHiba('a(z) %s %s-szövege tiltott fordulatot tartalmaz (%s): a régi ⓘ-megjegyzés ága nincs '
                         'portolva; a javítás a fordítás újrafuttatása' % (strong.kod, szotar, '; '.join(talalat)))


# --- a modell ------------------------------------------------------------------------------------------------
@dataclasses.dataclass
class OlvasoiSor:
    """A jelentések rendjének egy sora. `fajta`: 'szocikk' (több szócikk neve), 'tagolatlan', 'szakasz'.
    `tartalom`: 'glossza' / 'csak_alak' / 'kulon' (a szakasz meghatározása)."""
    fajta: str
    behuzas: int = 0
    sorszam: int = 0
    arami: bool = False
    felkover: bool = False
    jel: object = None              # Forrasszoveg (a jel prózai alakja: „2.”)
    jel_nyers: object = None        # Forrasszoveg (a jel nyers alakja: „2”)
    jel_szam: bool = False          # a jel puszta szám (a pontozott alakja escape-elve áll)
    gondolatjel: bool = False       # a jel és a meghatározás között gondolatjel
    tartalom: str = 'glossza'
    glossza: object = None          # Forrasszoveg vagy Kezi (címke)
    hely_db: int = 0


@dataclasses.dataclass
class PontNev:
    """Egy pont neve a „motívum helyein” mondatban. `fajta`: 'szakasz', 'tagolatlan', 'csak_alakkent'."""
    fajta: str
    szocikk: Optional[Tuple[int, bool]] = None    # (a szócikk sorszáma, arámi-e), ha a szónak több szócikke van
    jel: object = None
    gondolatjel: bool = False
    glossza: object = None
    bizonytalan: Tuple[str, ...] = ()


@dataclasses.dataclass
class HelyCsoport:
    versek: Tuple[Igehely, ...]
    nevek: Tuple[PontNev, ...]


@dataclasses.dataclass
class Osszecsukott:
    """Összecsukott futam: egy szakasz (`jelek` egy elemű) vagy több; `glosszak` a summary meghatározásai."""
    jelek: Tuple[object, ...]       # Forrasszoveg (prózai alak: „2.”)
    glosszak: Tuple[object, ...]
    hely_db: int
    vazlatok: Tuple[Tuple[object, object], ...]     # (a jel nyers alakja, Jelolt vagy Kezi)
    reszleges: bool = False         # a kinyitott részben a `hely_db`-nél kevesebb hely látszik (N137)


@dataclasses.dataclass
class AppElem:
    """Az apparátus egy bekezdése. `fajta`: 'fejcim', 'fej', 'szakasz', 'futam'."""
    fajta: str
    bek: object = None              # bemenet.kartya.Bekezdes (a lánc a szegmentált idézeten)
    adat: object = None


@dataclasses.dataclass
class Kartya:
    strong: Strong
    szotar: str
    olvasoi: Tuple[OlvasoiSor, ...]
    helyein: Tuple[HelyCsoport, ...]
    nem_idezett: Tuple[Igehely, ...]
    tartomanyban: Tuple[Igehely, ...]
    pont_nelkul: Tuple[Igehely, ...]
    apparatus: Tuple[AppElem, ...]
    megjegyzes: Tuple[object, ...]          # (vers, Tartomany, pontos jel Forrasszoveg)
    elavult: Tuple[str, ...] = ()           # az elavult fordítású szakaszok kulcsai (`sz<n>`; T5)
    # F241-K55 (D23): a lap többverses helyének az a verse, amelyet a szótár nem idéz, miközben a hely másik versét
    # idézi: (a hely, a vers); nem külön hely, a mondat a tartományt nevezi
    nem_idezett_tartomanyban: Tuple[Tuple[Igehely, Igehely], ...] = ()
    # F241-KI16.6 F-TART: a tartományban idézett versek a tartománnyal és a pont nevével:
    # (vers, Tartomany, PontNev, a tartomány igehelye)
    tartomany_pontok: Tuple[Tuple[Igehely, object, PontNev, Igehely], ...] = ()
    takaritas: Tuple[Tuple[str, object], ...] = ()     # (a szakasz jele, K.TakaritasTorles): amit az írásjel-takarítás törölt
    hianyjel: bool = False                  # a Thayer szócikk magyar szövegében „[…]” áll (241 KI23.4)


# --- segédek -------------------------------------------------------------------------------------------------
def _melyseg(jel):
    return len([x for x in re.split(r'[ .]', jel) if x]) - 1


def _os_pont(a, b):
    if a[0] != b[0] or a[1] in (_FEJ, _TAGOLATLAN) or b[1] in (_FEJ, _TAGOLATLAN):
        return False
    pa, pb = K.utvonal_vag(a[1]).split('/'), K.utvonal_vag(b[1]).split('/')
    return len(pa) < len(pb) and pb[:len(pa)] == pa


def _helyek_pontjai(vers_pont, szocikkek):
    tagolatlan = {sz['bdb_id'] for sz in szocikkek if not sz['szakaszok']}
    pontok = {}
    for vers, k in vers_pont:
        if k[1] == _FEJ and k[0] in tagolatlan:
            k = (k[0], _TAGOLATLAN)
        lista = pontok.setdefault(vers, [])
        if k not in lista:
            lista.append(k)
    for vers, lista in pontok.items():
        if len(lista) > 1:
            lista[:] = [k for k in lista if k[1] != _FEJ] or lista
            lista[:] = [k for k in lista if not any(_os_pont(k, m) for m in lista)]
    return pontok


class Kornyezet:
    """A kártyák közös bemenetei: a gerinc, a Károli-szöveg, a motívum versei, a könyvek, a fordítástábla."""

    def __init__(self, b, g, karoli, motivum_versek, konyvek, forditasok, versmegf=None, hely_tartomany=None):
        self.g, self.b, self.karoli, self.konyvek, self.forditasok = g, b, karoli, konyvek, forditasok
        # F241-K55 (D23): {a motívum többverses helyének egy verse (Károli-kulcs): a hely (Igehely, pl. Gal 3:13-14)}
        self.hely_tartomany = dict(hely_tartomany or {})
        motivum_versek = list(motivum_versek)   # egyszer bejárható is lehet: két kereső épül belőle
        self.motivum_versek = self._szotari_alak(motivum_versek, versmegf)
        # a Thayer (görög szótár) a Károli/angol számozással idéz: ott a kereső a Károli-vers (F241.Z16, O66)
        self.motivum_versek_karoli = {v: v for v in motivum_versek}

    def versek(self, szotar):
        """A kiemelés keresője a szótár számozása szerint: a BDB-nél a héber, a Thayernél a Károli-vers."""
        return self.motivum_versek_karoli if szotar == SZOTAR_THAYER else self.motivum_versek

    def _szotari_alak(self, versek, versmegf):
        """{a vers a szótár szövegében (a héber számozás szerint): a motívum Károli-verse} (F241.Z16, O66). A BDB a
        maszoréta számozással idéz; ahol a versmegfeleltető tábla (B34) más héber verset ad, az a kereső alak; ahol
        nem ad (azonos számozás, nincs sor, bizonytalan megfelelés, a könyvtáblán kívüli könyv), a Károli-szám, mint eddig."""
        megfeleltetett, maradt = {}, []
        for v in versek:
            mt = None
            if versmegf is not None and self.konyvek.ismert(v.rsplit(' ', 1)[0]):   # a könyvtáblán kívüli (pl. Sir)
                mt, _ok = versmegf.mt_vers(self.igehely(v))
            if mt is not None:
                megfeleltetett.setdefault(mt.kod, v)
            else:
                maradt.append(v)
        # ütközésnél (két motívumvers ugyanarra a kereső alakra) a táblával megfeleltetett vers a címke, nem a
        # megfelelés nélküli Károli-szám (code-review 5.)
        ki = dict(megfeleltetett)
        for v in maradt:
            ki.setdefault(v, v)
        return ki

    def igehely(self, kod):
        return self.konyvek.igehely(kod)


# --- az olvasói réteg (a régi `bdb_olvasoi_reteg`) ---------------------------------------------------------------
def _hianyzo_szulok(g, szotar, strong, kk, utak, behuz):
    """G6 (mintaív 10., HF77, HF79): a jelentésfa szülőpontja akkor is áll, ha a szótár a szülőnek nem ad önálló
    meghatározást („2. a. …”, „Qal 1. a. …”): a hiányzó ősök sorai a pont elé, külön meghatározás nélküli sorként (a
    meglévő `kulon` alak). `utak`: a szócikk eddig kiírt útvonalai (bővül). Visszaad: az új sorok, a fa rendjében."""
    ut = gerinc_be.utvonal_vag(kk[1])
    reszek = ut.split('/')
    ki = []
    for i in range(2, len(reszek)):
        szulo = '/'.join(reszek[:i])
        szulo_jel = gerinc_be.szakasz_jel(szulo)
        if szulo in utak or reszek[i - 1] in ('', '-'):
            continue
        utak.add(szulo)
        sk = (kk[0], szulo)
        ki.append(OlvasoiSor('szakasz', behuzas=behuz + max(0, _melyseg(szulo_jel)), felkover=False,
                             jel=g.jel(szotar, strong.kod, sk, prozai=True), jel_nyers=g.jel(szotar, strong.kod, sk),
                             jel_szam=szulo_jel.isdigit(), gondolatjel=False, tartalom='kulon', glossza=None,
                             hely_db=0))
    utak.add(ut)
    return ki


def _olvasoi(k, strong, fa, p, hiv_db, szotar=SZOTAR_BDB):
    g = k.g
    thayer = szotar == SZOTAR_THAYER
    szocikkek, _elnyelt = fa
    fa_kulcsok = {sk for sz in szocikkek for sk, _j, _h, _a, _f in sz['szakaszok']}
    kint = [(v, kk) for v, kk in p.vers_pont if kk[1] not in (_FEJ, _TAGOLATLAN) and kk not in fa_kulcsok]
    vers_pont = [x for x in p.vers_pont if x not in kint]
    pont_nelkul = list(p.pont_nelkul) + [v for v, _k in kint]
    gyenge = {pk: sorted(o) for pk, o in p.gyenge.items() if pk not in p.eros}
    lathato = [sz for sz in szocikkek if sz['szakaszok'] or (sz['fej'] and sz['fej'][2])]
    tobb = len(lathato) > 1
    pontok = _helyek_pontjai(vers_pont, szocikkek)
    eros_k = {kk for v, lista in pontok.items() for kk in lista if not gyenge.get((v, kk))}
    felkover = {kk for kk in p.hordozo if kk in eros_k or not any(x == kk for _v, x in vers_pont)}
    nevek, sorok, lat = {}, [], set()
    fej0 = szocikkek[0]['fej'] if szocikkek else None
    fej_gl = szotari_glossza.thayer_fej_glossza(fej0[2]) if thayer and fej0 and fej0[2] else None
    for i, sz in enumerate(lathato, 1):
        szocikk = None
        behuz = 0
        if tobb:
            _szam, _cimszo, arami = g.szocikk_fejcim(strong.kod, sz['bdb_id'])
            szocikk = (i, arami)
            sorok.append(OlvasoiSor('szocikk', sorszam=i, arami=arami))
            behuz = 1
        if not sz['szakaszok']:
            fej_hu = sz['fej'][2] if sz['fej'] else ''
            if thayer:     # a 2. táblával közös döntés (F270.B-4): a fej-címke, híján a fej meghatározása
                _tag, cimke, gl = g.thayer_tagolatlan(strong.kod, k.forditasok, fa)
            else:
                cimke, gl = g.cimke(szotar, strong.kod, (sz['bdb_id'], _FEJ)), None
                if cimke is None:
                    gl = gerinc_be.fej_glossza_szocikk(sz['bdb_id'], fej_hu or '')
            if cimke is not None:            # a tagolatlan szócikk jóváhagyott meghatározása (B16; O62)
                gl = cimke
            else:
                gl = _forras_ertek(k, szotar, strong, gl, fej_hu, _fv(sz, sz['fej'])) if gl else None
            kk = (sz['bdb_id'], _TAGOLATLAN)
            nevek[kk] = PontNev('tagolatlan', szocikk=szocikk, glossza=gl)
            if sz['fej'] and sz['fej'][2]:
                hordoz = any(x[0] == sz['bdb_id'] for _v, x in vers_pont)
                sorok.append(OlvasoiSor('tagolatlan', behuzas=behuz, felkover=hordoz, glossza=gl))
            continue
        if fej_gl:
            kk = (sz['bdb_id'], _FEJ)
            fej_ertek = _forras_ertek(k, szotar, strong, fej_gl, fej0[2], _fv(szocikkek[0], fej0))
            nevek[kk] = PontNev('fej_eleje', glossza=fej_ertek)
            sorok.append(OlvasoiSor('fej_eleje', behuzas=behuz, felkover=any(kk in lista for lista in pontok.values()),
                                    glossza=fej_ertek))
        utak = set()
        for elem in sz['szakaszok']:
            kk, jel, hu, _angol, _kat = elem
            if kk in lat:
                continue
            lat.add(kk)
            sorok.extend(_hianyzo_szulok(g, szotar, strong, kk, utak, behuz))
            cimke = g.cimke_nyers(szotar, strong.kod, kk)
            # A jelentések rendje és az összegzés ugyanazt a glosszát adja (F241-D20, DT-F241tmh): egy függvény,
            # az `alak_utani_glossza`-tartalék itt sincs (a szakasz üres glosszája nem kap alak-utáni szót).
            gl = _szakasz_glossza(jel, cimke, hu, thayer, kk)
            tartalom, n = 'glossza', 0
            if not gl and hu and thayer:
                tartalom = 'csak_parhuzam' if szotari_glossza.thayer_csak_alak(hu).endswith('párhuzamot közöl') \
                    else 'csak_alak_thayer'
            elif not gl and hu and K.alakkal_nyilik(szotari_glossza.vegyes_cim_nelkul(
                    jel, szotari_glossza.jelolo_levag(hu, jel))):
                tartalom, n = 'csak_alak', hiv_db.get(kk, 0)
            elif not gl and hu and not thayer:
                tartalom = 'kulon'
            elif not gl and not hu and thayer:
                tartalom = 'forditasra_var'
            elif not gl:
                tartalom = 'kulon'
            gl_ertek = _glossza_ertek(k, szotar, strong, kk, jel, cimke, gl, hu, _fv(sz, elem)) if gl else None
            gondolatjel = jel[:1].isalpha()
            nevek[kk] = PontNev('szakasz', szocikk=szocikk, jel=g.jel(szotar, strong.kod, kk, prozai=True),
                                gondolatjel=gondolatjel, glossza=gl_ertek)
            sorok.append(OlvasoiSor('szakasz', behuzas=behuz + max(0, _melyseg(jel)), felkover=kk in felkover,
                                    jel=g.jel(szotar, strong.kod, kk, prozai=True),
                                    jel_nyers=g.jel(szotar, strong.kod, kk), jel_szam=jel.isdigit(),
                                    gondolatjel=(gl is not None and gondolatjel) or tartalom not in ('glossza', 'kulon'),
                                    tartalom=tartalom, glossza=gl_ertek, hely_db=n))
    csop, rend = {}, []
    for vers, lista in pontok.items():
        kulcs = tuple((kk, tuple(gyenge.get((vers, kk), ()))) for kk in lista)
        if kulcs not in csop:
            csop[kulcs] = []
            rend.append(kulcs)
        csop[kulcs].append(vers)
    helyein = []
    for kulcs in rend:
        nevsor = []
        for kk, okok in kulcs:
            if kk[1] == _FEJ:
                nev = (nevek.get(kk) if thayer else None) or PontNev('csak_alakkent')
            else:
                nev = nevek.get(kk) or PontNev('szakasz', jel=g.jel(szotar, strong.kod, kk, prozai=True))
            nevsor.append(dataclasses.replace(nev, bizonytalan=okok))
        helyein.append(HelyCsoport(tuple(k.igehely(v) for v in csop[kulcs]), tuple(nevsor)))
    pont_nelkul = [v for v in dict.fromkeys(pont_nelkul) if v not in pontok]
    # F241-KI16.6 F-TART (DT-F241kga): a tartományban idézett vers a tartomány jelentéspontjával (a kártya saját
    # pontneve, ugyanaz, mint a „Helyein” csoportjaié; a két kulcs a záró `/-` nélkül vethető össze (a példahely-tábla
    # `-/4`, a szakasztábla `-/4/-`); híján a pont jele, meghatározás nélkül: erre a megjelenítő nem ír mondatot, megáll)
    vagott = {(kk[0], gerinc_be.utvonal_vag(kk[1])): nev for kk, nev in nevek.items()}

    def _tart_nev(t):
        nev = vagott.get((t.kulcs[0], gerinc_be.utvonal_vag(t.kulcs[1])))
        return nev or PontNev('szakasz', jel=g.jel(szotar, strong.kod, t.kulcs, prozai=True))
    # a tartomány igehelye (a lap kötőjeles alakja: `Sof 1:2-3`) itt, a bemeneten áll össze (GK-08a: a számításban nincs
    # szövegátírás)
    tart_pontok = tuple((k.igehely(v), t, _tart_nev(t), Igehely('%s-%d' % (t.kezdo_vers.kod, t.veg)))
                        for v, lista in p.tartomanyban for t in lista)
    return (tuple(sorok), tuple(helyein), tuple(k.igehely(v) for v in p.nem_idezett),
            tuple(k.igehely(v) for v, _t in p.tartomanyban), tuple(k.igehely(v) for v in pont_nelkul), tart_pontok)


@dataclasses.dataclass(frozen=True)
class Glossza:
    """A szótár szövegéből vett meghatározás (az 5. ellenőrzés E2 tétele): `reszek` a forrás szó szerinti részletei
    (idézetek, a forrás rendjében; több rész, ha a glossza-szabály a forrásból egy zárójeles részt kihagyott: a
    kihagyás helye a lapon sablon), `csonk` igaz, ha a meghatározás a generátor csonkolásával áll (a „…” jel sablon,
    nem idézet)."""
    reszek: Tuple[object, ...]      # Forrasszoveg
    csonk: bool = False
    felulvizsgalat: bool = False    # elavult fordításból (T5, GK-15; az 5. ellenőrzés E3 tétele)


def _norm(s):
    return re.sub(r'\s+', ' ', s or '').strip()


def reszletek(mag, forras, legfeljebb=3):
    """A meghatározás felbontása a forrás szó szerinti részleteire (szóköz-normalizálva, a forrás rendjében, a
    leghosszabb illeszkedő szósorokkal); None, ha nem bontható legfeljebb `legfeljebb` részre."""
    szavak, f = _norm(mag).split(' '), _norm(forras)
    ki, poz, i = [], 0, 0
    while i < len(szavak):
        for j in range(len(szavak), i, -1):
            resz = ' '.join(szavak[i:j])
            hol = f.find(resz, poz)
            if hol >= 0:
                break
        else:
            return None
        ki.append(resz)
        poz, i = hol + len(resz), j
    return ki if len(ki) <= legfeljebb else None


def _fv(sz, elem):
    """Igaz, ha a szakasz (vagy a fej) magyar szövege elavult fordítás (T5): a szócikk `elavult` halmaza szerint."""
    return bool(elem) and elem[4] in sz.get('elavult', ())


# A pontcim ok (F241-D20) név szerinti kivétele: egyetlen, forrásszerkezeti okú egyedi eset. A szerkesztő iránya (2026-12-14: „az
# okot javítjuk, nem a lapot”) szerint a többi kivételt szerkezeti szabály (`szotari_glossza`, `kartya_lap`, `gerinc`; tesztek:
# `lapgen/tesztek/teszt_alaklista_glossza.py` `PontcimKivetelSzabalyok`) vagy a forrásfordítás javítása (`adat/szotar_hu_javitas.tsv`,
# F241-D20-PONTCIM: H6340, H6626, H7502, H7649) váltotta ki (28 kulcs / 20 Strong → 1).
# Kulcs: (bdb_id, utvonal); érték: a kimenet. Okhoz kötés: adat/javitosor_ok.tsv (folt-kapu, E49).
# Üres: az egyetlen eset (H3334, BDB7254 Qal/-/-) címe adat (`adat/szotar_szakasz_cimke.tsv`; F241-KI23.7).
_PONTCIM_REGI_KIMENET_KIVETEL = {}

# Ugyanez a kibontott szakasz címére (`_kibontott_cim`); ma üres.
_PONTCIM_REGI_CIM_KIVETEL = {}


def _kibontott_cim(jel, hu, thayer, kk=None, morfo=True):  # ok: DT1211
    """A kibontott szakasz címe kézi címke nélkül: az olvasói glossza, a BDB-ben a közös utószűrővel (`_bdb_utoszuro`) és a
    morfológiai tartalékkal (`morfo`); a név szerinti kivétel (`_PONTCIM_REGI_CIM_KIVETEL`) a régi kimenetet adja. A lap
    (`_szakasz_lista`), a 2. tábla token-jelentése (`szakasz_token_glossza`, morfológiai tartalék nélkül) és a lapi mérő
    (`eszkozok/pontcim_mero.py --lapi`) ezt hívja."""
    if not thayer and kk in _PONTCIM_REGI_CIM_KIVETEL:
        return _PONTCIM_REGI_CIM_KIVETEL[kk] or None
    if thayer:
        return szotari_glossza.thayer_glossza(jel, '', hu)
    cim = _bdb_utoszuro(szotari_glossza.bdb_olvasoi_glossza(jel, '', hu), hu)
    if not cim and morfo:
        cim = _bdb_morfo_glossza(jel, hu)
    return cim


def szakasz_token_glossza(jel, cimke, hu, kk=None):
    """A 2. tábla token-jelentésének BDB-glosszája (`gerinc.Gerinc.szakasz_glossza`): kézi címkével a régi hívás, címke nélkül a
    kibontott cím lánca (utószűrő, kivétel), a morfológiai tartalék nélkül (a független ellenőr K1-lelete: H1602/5, H7667/6)."""
    if cimke:
        return szotari_glossza.bdb_olvasoi_glossza(jel, cimke, hu)
    return _kibontott_cim(jel, hu, False, kk, morfo=False)


def _sajat_szam_elott_all(jel, hu, g):
    """Igaz, ha a gondolatjel utáni `g` jelölt a forrásban közvetlenül a szakasz SAJÁT számjele előtt áll („— megölni, halálra adni 1
    abszolút használatban …”, jel „Hiph'il 1”): téves horgony, a gondolatjel előtti szülő törzs glosszája, nem a szakaszé."""
    jelek = (jel or '').split()
    if not g or not jelek or not re.match(r'\d', jelek[-1]):
        return False
    n = (hu or '').find(g)
    return n >= 0 and re.match(r'\s+' + re.escape(jelek[-1]) + r'\s+[a-záéíóöőúüű]', hu[n + len(g):]) is not None


def _gondolatjel_glossza(jel, hu):
    """A gondolatjel utáni tartalék-glossza (`kartya.gondolatjel_utani_glossza`), a téves horgony (`_sajat_szam_elott_all`) nélkül."""
    g = K.gondolatjel_utani_glossza(hu)
    return None if _sajat_szam_elott_all(jel, hu, g) else g


def _szakasz_glossza(jel, cimke, hu, thayer, kk=None):
    """A BDB/Thayer szakasz glosszája; a BDB-ben a gondolatjel utáni és a morfológiai tartalékkal. Az alak-utáni
    tartalék (`K.alak_utani_glossza`) itt nincs: a K47-mérésben a „consecutivummal”, „helyett”, „olv”-féle
    nem-jelentést adta (F241-D20, DT-F241tmg); az üres glossza jobb a tévesnél. `kk`: a szakasz (bdb_id, utvonal) kulcsa
    a név szerinti kivételhez (`_PONTCIM_REGI_KIMENET_KIVETEL`)."""
    if not thayer and not cimke and kk in _PONTCIM_REGI_KIMENET_KIVETEL:
        return _PONTCIM_REGI_KIMENET_KIVETEL[kk] or None
    gl =(szotari_glossza.thayer_glossza if thayer else szotari_glossza.bdb_olvasoi_glossza)(jel, cimke, hu)
    if not gl and not thayer:
        # a tartalék-ágak sorban; az első ág, amelynek (a záró tisztító után) a kimenete átmegy a szűrőkön, nyer: a szűrő
        # által elutasított jelölt után a következő ág még glosszát adhat („ragaszkodik, csak átvitt értelemben …” → „ragaszkodik”)
        ujak = (lambda: _gondolatjel_glossza(jel, hu),
                lambda: _bdb_morfo_glossza(jel, hu),
                # DT-F241tmj, C csoport: az alaklistával nyíló szakasz, amelyben a meghatározás az alaklista végén vagy egy
                # igehely után áll; szűk szabály (`szotari_glossza.alaklista_utani_glossza`), különben üres
                lambda: szotari_glossza.alaklista_utani_glossza(jel, hu),
                # F241-D20, `pontcim` ok (G4): az egyenlőségjel utáni magyar meghatározás („= test”, „királyé = trón”)
                lambda: szotari_glossza.egyenlosegjel_utani_glossza(jel, hu))
        for ag in ujak:
            nyers = ag()
            g = _rol_felsorolas_le(_pelda_farok_le(szotari_glossza.zaro_tisztito(nyers), hu), hu)
            g = _NYELVTANI_ZAROJEL_VEG.sub('', g) if g else g     # „élelemnek leölik (alany állat)” (H7819; az ellenőr 8. lelete)
            if not g or _hivatkozo_mondatban(g, hu):
                continue
            if cimke:
                return g
            # a szűrő előbb a nyers jelöltet nézi; a tisztított alakot is, de az egyszavas igealak-szabály nélkül (a tisztítás
            # hagyhat egyetlen igealakot: „felemeltetnek, a szarvakról” → „felemeltetnek”)
            if szotari_glossza.versfordites_gyanus(nyers, True) or _zarojelnel_csonka(g, hu):
                continue
            if g != nyers and szotari_glossza.versfordites_gyanus(g, True):
                continue
            return g
        return None
    if gl and not cimke and not thayer:
        gl = _bdb_utoszuro(gl, hu)
    return gl


_NYELVTANI_ZAROJEL_VEG = re.compile(r'\s*\((?:alany|tárgy)[^()]*\)$')


def _bdb_utoszuro(gl, hu):
    """A BDB-szakasz olvasói glosszájának utószűrői; a jelentések rendje (`_szakasz_glossza`), a kibontott cím és a 2. tábla
    token-jelentése (`_kibontott_cim`) közös lánca (a független ellenőr K3-lelete: a kibontott cím a szűrő nélkül a
    `versfordites_gyanus` szerint hamis címet adott: „a városnak 100 marad”, „a sor lámpásai, azaz sorba rendezve. **”)."""
    gl = re.sub(r'[.\s]*\*+\s*$', '', gl or '') or None   # a forrás záró „**” jele nem a meghatározás („…, azaz sorba rendezve. **”)
    if gl:
        gl = _NYELVTANI_ZAROJEL_VEG.sub('', gl) or None    # záró nyelvtani zárójel: „élelemnek leölik (alany állat)”
    if gl and szotari_glossza.versfordites_gyanus(gl, False, igehely_utan=_igehely_utan_all(gl, hu)):
        # F241-D20, `pontcim` ok: nem-jelentés szó vagy igehely-fordítás — az üres jobb a hamisnál; a „többnyire” határozó és a
        # vonzat-előtag („a személy tárgyesetével”) után álló valódi glossza azonban megmarad (a régi lap ezt — zajjal — mutatta:
        # „többnyire a városfal kifejezése”, „többnyire … összegyűjt, egybehív”; pontcim 3. kör, A2)
        gl = _elotag_utani_glossza(gl)
    if gl and _zarojelnel_csonka(gl, hu):
        gl = None
    if gl:
        # F241-D20, DT1211: a felsorolás első „-ról/-ről” alanya a fő ágon is elmarad (ugyanaz a szabály, mint a tartalék-ágakon),
        # a fő ági őrrel (`_rol_fo_ag_vagas`)
        gl = _rol_fo_ag_vagas(gl, hu)
    return gl


_ROL_FO_META = frozenset(('tárgyatlanul', 'tárgyasan', 'átvitten', 'képesen', 'abszolút használatban', 'egyes számban',
                          'többes számban', 'szó szerint', 'mikor'))


def _rol_fo_ag_vagas(gl, hu):
    """A `_rol_felsorolas_le` a fő ág (`bdb_olvasoi_glossza`) kimenetén, őrrel: a fő ági glossza nem a tartalék-tisztítón ment át,
    ezért a vágás csak akkor él, ha a maradék tiszta meghatározás. Nem vág, ha (1) a maradékban is áll „-ról/-ről” szó („világítani,
    a napról, holdról …”, „testi erőről, a kezekről”: a felsorolás maga a meghatározás része); (2) a maradék utolsó tagja nyelvtani
    vagy használati jelző („Átvitten, mély álomról”, „tárgyatlanul, a vádiról”); (3) a levágott tag névmás vagy „azaz”/„mint”
    magyarázat („hallani valamiről, valakiről”, „…, azaz következményeikről”). A független mérés (a gazda mintája) szerint e
    nélkül a vágás tartalmat vitt el."""
    uj = _rol_felsorolas_le(gl, hu)
    if not uj or uj == gl:
        return gl
    levagott = gl[len(uj):].strip(' ,').lower()
    # (4) a levágott tag igei szerkezet („letérni útjáról”, H5493: a jelentés része); (5) a forrásban a következő „-ról” tag csak
    # zárójelben áll („(mind a קִישֹׁן -ról)”, H5158: nem felsorolástag) — a független ellenőr lelete
    if re.search(r'\w[^\W\daeiouáéíóöőúüű]ni\b', levagott) or re.match(r'(?:azaz|mint\b|valaki|valami|arról|erről)', levagott):
        return gl
    n = (hu or '').find(gl)
    tovabb = re.split(r'\s[—–]\s', hu[n + len(gl):], maxsplit=1)[0] if n >= 0 else ''
    # az őr szándékosan szűkebb a felismerőnél (`_rol_felsorolas_le`): a `_ROL_TAG_PELDA` hosszabb tagját NEM fogadja el. A
    # PELDA-tag a teljes táblán mért 21 esetben megszorító vagy használati tag („; különösen …”, „; többes számban …”, „; vö. …”,
    # „; átvitt értelemben …”), nem párhuzamos felsorolástag; a vágás a szakasz megkülönböztető jegyét vinné el (H4687 3,
    # H7430 Qal 2.c; F241-KI16-B0-6 elvetve, Opus-ellenőr, #1320)
    if not _ROL_TAG.search(re.sub(r'\([^()]*\)', '', tovabb)):
        return gl
    reszek = [r.strip() for r in uj.split(',')]
    # (2) a záró használati/nyelvtani jelző („abszolút használatban”, „egyes számban”) a levágott alannyal együtt elmarad, ha előtte
    # meghatározás áll („leteríttetni, abszolút használatban, lovakról …” → „leteríttetni”); egyedül („Átvitten, …”) nem
    while len(reszek) > 1 and reszek[-1].lower() in _ROL_FO_META:
        reszek.pop()
    uj = ', '.join(reszek)
    vege = reszek[-1].lower()
    if re.search(r'(?:ról|ről)\b', uj) or vege in _ROL_FO_META or re.search(r'(?:értelemben|ként)$', vege):
        return gl
    return uj


_ELOTAG_HATAROZO = re.compile(r'^többnyire\s+(?:mint\s+)?(?:a személy tárgyesetével\s+)?')


def _elotag_utani_glossza(gl):
    """A „többnyire …” glossza előtag nélküli maradéka, ha az a záró tisztító után is átmegy a szűrőkön (a tartalék-ágak
    szigorúbb szűrőjén is), különben None."""
    m = _ELOTAG_HATAROZO.match(gl or '')
    if not m:
        return None
    g = szotari_glossza.zaro_tisztito(gl[m.end():])
    if not g or szotari_glossza.versfordites_gyanus(g, True):
        return None
    reszek = [r.strip() for r in g.split(',')]
    # a vezető használati tag („az eljövendő időtartamról, jövőbeli kor”) nem a jelentés
    while len(reszek) > 1 and re.search(r'(?:ról|ről)$', reszek[0]):
        reszek = reszek[1:]
    g = ', '.join(reszek)
    if szotari_glossza._ALAKLISTA_LEIRO.search(g) or re.search(r'\b(?:főnév\w*|szám\w*|helyzet\w*|utána|értik)\b|'
                                                                 r'(?:ról|ről)\b|\w(?:ban|ben)$', g):
        return None
    return g or None


_PELDA_UTAN = re.compile(r'\s*(?:[\u0590-\ufb4f]|(?:[1-5]?[A-ZÁÉÍÓÖŐÚÜŰ][a-záéíóöőúüű]{0,6}\s+)?\d+:\d+)')
_IGEI_VEG = re.compile(r'(?:ni|ik|ul|ül|ódik|ődik|ozik|ezik|özik)$')
# tárgyrag csak egyértelmű alakban („botot”, „időt”, „kísérőket”): a puszta -at/-et ige is lehet („kutat”, „mutat”; külső bírálat 5.)
_PELDA_RAG = re.compile(r'(?:[áéoóöő]t|k[ae]t|val|vel|([bcdfghjklmnprstvz])\1(?:al|el)|ra|re)$')


def _pelda_farok_le(g, hu):
    """A tartalék-glossza utolsó vesszős tagja elmarad, ha a forrásban közvetlenül héber szó vagy igehely követi, és nem
    igei tag: az a mögötte álló példa fordítása, nem a jelentés („megszentségtelenedik, a kezek vérrel בַּדָּם”,
    „levág, kettévág, botot Zak 11:10”, „feloldódni, olvadni késztet, jég 147:18”; F241-D20, pontcim 3. kör)."""
    if not g or ',' not in g:
        return g
    n = (hu or '').find(g)
    if n < 0 or not _PELDA_UTAN.match(hu, n + len(g)):
        return g
    eleje, utolso = g.rsplit(',', 1)
    szo = utolso.strip().split(' ')[-1]
    # csak a ragos (tárgy-, eszköz-, irány-) példatag: a szinonima („porrá tör, megporlaszt”, „hajcsár, munkafelügyelő”)
    # marad (a mérés szerint a rag nélküli változat 8 szinonimát vitt el)
    # a rag nélküli egyszavas tag csak akkor példaszó, ha a megelőző tagok mind igeiek (lásd lent); a mérés szerint a puszta „rag nélküli
    # egyszavas” szabály a „balga, esztelen 1Sám …” szinonimát is elvitte
    if _IGEI_VEG.search(szo):
        return g
    if not _PELDA_RAG.search(szo):
        # a rag nélküli egyszavas záró tag is példaszó („feloldódni, olvadni késztet, jég 147:18”), ha a megelőző tagok mind főnévi
        # igenevet hordoznak: az igenevek után álló névszó a példa tárgya; a szinonima-sor („balga, esztelen 1Sám …”: melléknevek;
        # „siettetik = aggódó, megzavart”: melléknévi igenév) marad
        if len(utolso.split()) != 1 or not all(any(re.fullmatch(r'[^\W\d_]{3,}ni', w) for w in t.split()) for t in eleje.split(',')):
            return g
    return eleje.strip(' ,') or g


# a következő felsorolástag „-ról/-ről” szóval zárul (legfeljebb két előtag-szóval; a hosszabb tagot a szabály nem
# választja el a más szerkezetű folytatástól: „tárgy a fürjek a tengerről”, H1468; a hosszabb, igehely előtti tag: `_ROL_TAG_PELDA`), a héber jelöléssel: „, országról vagy
# nemzetről”, „; felszakadt, régi tömlőkről”, „; a ׳י -ról”); a névmás („arról, aki”) és az igehely („a 26:17-ről”) nem
_ROL_TAG = re.compile(r'[,;]\s*(?:[^\s,;]+\s+){0,2}-?(?!(?:arról|erről|amiről|akiről)\b)[^\W\d_]*(?:ról|ről)\b')
# a pontosvesszővel nyíló, hosszabb tag is „-ról/-ről” használati tag, ha a „-ról/-ről” szava közvetlenül igehely vagy héber szó előtt áll
# („; a ׳י Babilon elpusztítására szőtt tervéről Jer 50:24”): a tag végét az idézett példa jelzi, nem a tag rövidsége
_ROL_TAG_PELDA = re.compile(r';\s*(?:[^\s,;]+\s+){0,9}(?!(?:arról|erről|amiről|akiről)\b)[^\W\d_]+(?:ról|ről)(?=\s+(?:(?:[1-5]?[A-ZÁÉÍÓÖŐÚÜŰ][a-záéíóöőúüű]{0,6}\s+)?\d+:\d+|[\u0590-\ufb4f]))')
_ROL_MEGSZORITO = re.compile(r'(?:mindig|főleg|főként|különösen|gyakran|többnyire|rendszerint|csak)\b')


def _rol_felsorolas_le(g, hu):
    """A glossza záró „-ról/-ről” használati tagja elmarad, ha a forrásban (a következő gondolatjelig) utána újabb „-ról/-ről”
    használati tag áll: az a felsorolás első alanya, és egyedül hamisan szűkít („levágatik, oltárszarvakról 3:14,
    bálványokról …”: H1438/7; „jön, emberekről …, időről, évekről”: H0857). Egy mérce a régi lapon is meglévő tagra (a
    független ellenőr K4-lelete; a CLAUDE.md 5.: félrevezető olvasói tartalom nem maradhat). Az egyetlen használati tag marad
    („lakik, megmarad, a sasról; átvitt értelemben … arról, aki bízik”: H3885/12; „boldogul, a gonoszok útjáról …”: H6743/5)."""
    if not g or ',' not in g:
        return g
    eleje, utolso = g.rsplit(',', 1)
    if not re.search(r'(?:ról|ről)$', utolso.strip()) or _ROL_MEGSZORITO.match(utolso.strip()):
        return g                     # a megszorítás („mindig Istenről”: H5545) a jelentés része
    n = (hu or '').find(g)
    if n < 0:
        return g
    tovabb = re.split(r'\s[—–]\s', hu[n + len(g):], maxsplit=1)[0]
    # a következő felsorolástag is használati alany („…, emberekről; zsákmányról”); a más szerkezetű folytatás nem
    # („elmúlni, az idősek életéről, Zsolt 90:10 …; tranzitív átvinni, … a tengerről”: H1468)
    return eleje.strip(' ,') if _ROL_TAG.search(tovabb) or _ROL_TAG_PELDA.search(tovabb) else g


def _hivatkozo_mondatban(g, hu):
    """Igaz, ha a jelölt egy igehelyre hivatkozó mondatban áll („— 31:25-ben דָּֽאֲבָה נֶפֶשׁ áll, éhségről”): az „áll” itt a
    mondat állítmánya, nem a címszó jelentése (F241-D20, pontcim 3. kör)."""
    n = (hu or '').find(g)
    return n > 0 and re.search(r'\d+:\d+-(?:ben|ban)\b[^—;.]*$', hu[max(0, n - 80):n]) is not None


_IGEHELY_VEGE = re.compile(r'\d+:\d+[,;.]?\s*$')


def _igehely_utan_all(gl, hu):
    """Igaz, ha a glossza a forrásban közvetlenül egy igehely után áll („Zsolt 126:5 a szenvedés metaforája …”): a régi lapon az ilyen
    szakasz üres volt (az igehelyet levágó előtag-tisztító hozza elő), ezért a szigorúbb szűrő érvényes rá."""
    f, g = _norm(hu), _norm((gl or '').rstrip('…'))
    n = f.find(g) if g else -1
    return n > 0 and _IGEHELY_VEGE.search(f[:n]) is not None


_ZAROJEL_FOLYTATAS = re.compile(r'\s*\(([^()]{1,60})\)\s+[a-záéíóöőúüű]')
# az egyetlen héber mássalhangzót (előtag-partikulát: בְּ, לְ, מִ) tartalmazó zárójel („a sorvadásról (בְּ) miatt”) vonzatjelölés, nem a
# kifejezés közepi betoldás: a vonzat a következő szóra (névutóra) vonatkozik. A teljes héber szót vagy a határozó szót („a föld
# (הָאֲדָמָה) színe”, „a szakállra (על) lefolyó olajról”) tartalmazó zárójel a névszói csoport közepén áll: ott a glossza csonka.
_ZAROJEL_EGY_ELOTAG = re.compile(r'[^A-Za-zÁÉÍÓÖŐÚÜŰáéíóöőúüű0-9\u05d0-\u05ea]*[\u05d0-\u05ea][^A-Za-zÁÉÍÓÖŐÚÜŰáéíóöőúüű0-9\u05d0-\u05ea]*')


def _zarojel_folytatas(hu, n):
    """Igaz, ha a `hu[n:]` zárójeles betoldással folytatódik, amely után kisbetűs szó áll, és a zárójel nem egybetűs héber vonzatjelölés."""
    m = _ZAROJEL_FOLYTATAS.match(hu, n)
    return m is not None and not _ZAROJEL_EGY_ELOTAG.fullmatch(m.group(1))


def _zarojelnel_csonka(gl, hu):
    """Igaz, ha a glossza a forrásban egy zárójel előtt ér véget, és a zárójel után a névszói csoport kisbetűvel
    folytatódik („a kard (által ejtett) foglyai” → „a kard”): a vágás a kifejezés közepén történt, a csonka glossza
    hamis (F241-D20, `pontcim` kör, a független ellenőr S2-lelete). Csak az egybefüggő, utolsó előfordulásra néz."""
    # csak a névelő + egy szó alakú glosszán: a „palást, köpeny (…) …”, „úr, gazda (…) …” zárójele magyarázat, a
    # glossza teljes (a mérés szerint a tág változat 285 helyes glosszát vitt el)
    # (a névelőre / „egy” / „az ő” szóra végződő glosszák: „repül (a támadásra) lovon”, „egy (söprő) zúgó
    # forgószél”, „ne cselekedjék árulóan az ő (a király) szája …” — a vágás a kifejezés közepén történt)
    if not (re.fullmatch(r'(?:a|az) [^\W\d_]+', gl) or re.search(r'\s(?:egy|az ő|a|az)$', gl) or gl == 'egy'):
        return False
    # minden előfordulás: csak akkor csonka, ha a glossza egyetlen önálló helyén sem áll magában (külső bírálat 7.)
    helyek = [m.start() for m in re.finditer(re.escape(gl), hu or '')]
    return bool(helyek) and all(_zarojel_folytatas(hu, n + len(gl)) for n in helyek)


_BDB_MORFO_CIMKEK = frozenset((
    'Qal', 'Niph`al', 'Pi`el', 'Pu`al', 'Hiph`il', 'Hoph`al', 'Haph`el', 'Pe`al',
    'Hithpa`el', 'Hithpalpel', 'Hithpo`el', 'Nithpa`el', 'Pilpel', 'Po`el',
))
_BDB_HEBER_BETU = r'[\u0590-\u05ff\ufb1d-\ufb4f]'
_BDB_MORFO_ALAK = r'(?:perfectum|imperfectum|participium|infinitivus|imperativus|status|suffixum|jussivus|cohortativus)'
_BDB_MORFO_GLOSSZA_ELUTTE = re.compile(
    r'^\s*(?:\([^()]*\)\s*)+(?P<gl>[A-Za-zÁÉÍÓÖŐÚÜŰáéíóöőúüű][^:;.!?]{1,90}?)\s*:\s*'
    r'(?=' + _BDB_MORFO_ALAK + r'\b)', re.IGNORECASE)
_BDB_MORFO_GLOSSZA_UTANA = re.compile(
    r'^\s*' + _BDB_MORFO_ALAK + r'\s*:\s*'
    r'(?P<gl>[A-Za-zÁÉÍÓÖŐÚÜŰáéíóöőúüű][^;.!?]{1,90}?)'
    r'(?=\s*(?:' + _BDB_HEBER_BETU + r'|(?:[1-5]?[A-ZÁÉÍÓÖŐÚÜŰ][a-záéíóöőúüű]{1,8})?\s*\d+:\d+|;|$))',
    re.IGNORECASE)


def _bdb_morfo_glossza(jel, hu):
    """Csak a morfológiai BDB-címke utáni, explicit morfológia-glosszát emeli ki.

    Két forrásszerkezetet fed le: zárójeles eredetmagyarázat után a glossza áll
    közvetlenül a morfológiai alaklista előtt („… elpusztítani: imperfectum…”),
    vagy az alaklista címkéje után („perfectum: kijelenteni … 5Móz…”). A hívó
    `_forras_ertek` kapuja szó szerinti B18-részletként ellenőrzi a találatot.
    """
    if jel not in _BDB_MORFO_CIMKEK or not hu:
        return None
    s = szotari_glossza.vegyes_cim_nelkul(jel, szotari_glossza.jelolo_levag(hu, jel))
    m = _BDB_MORFO_GLOSSZA_ELUTTE.match(s) or _BDB_MORFO_GLOSSZA_UTANA.match(s)
    if not m:
        return None
    gl = re.sub(r'\s+', ' ', m.group('gl')).strip(' ,;:')
    if re.search(_BDB_HEBER_BETU + r'|\d', gl) or len(gl) < 3:
        return None
    return gl


def _forras_ertek(k, szotar, strong, szoveg, forras, felulvizsgalat=False):
    """A szótár magyar szövegének részlete idézetként: a BDB-nél a szakasztábla fordítása (B18), a Thayernél a
    fordítástábla (B14). Részlet-kapu: a meghatározás (a generátor csonkoló „…” jele nélkül) szóköz-normalizálva a
    forrás (`forras`: a szakasz vagy a fej teljes magyar szövege) részlete, vagy legfeljebb három részlete a forrás
    rendjében (a glossza-szabály egy zárójeles részt kihagyott); különben `JeloltHiba` (a szabály átalakította,
    ezért nem idézhető). A csonkoló jel a modellben `csonk` jelző, a lapon sablonsor."""
    mag, csonk = szoveg, False
    if mag.endswith(K.CSONK_TAPADT) and _norm(mag) not in _norm(forras):
        mag, csonk = mag[:-len(K.CSONK_TAPADT)], True
    reszek = reszletek(mag, forras) if mag else None
    if not reszek:
        raise JeloltHiba('a(z) %s %s-meghatározása nem a forrás szó szerinti részlete (%r): a glossza-szabály '
                         'átalakította, idézetként nem állhat' % (strong.kod, szotar, szoveg))
    b_id, mezo = ('B14', 'forditas_hu') if szotar == SZOTAR_THAYER else ('B18', 'szoveg_hu')
    return Glossza(tuple(k.b.forrasszoveg(b_id, mezo, r, strong) for r in reszek), csonk, felulvizsgalat)


def _glossza_ertek(k, szotar, strong, kk, jel, cimke, gl, forras, felulvizsgalat=False):
    """A meghatározás: a címke (kézi) változatlanul, ha a meghatározás maga a címke; különben a szótár szövegének
    részlete (idézet, részlet-kapuval)."""
    if cimke:
        if gl != cimke:
            raise JeloltHiba('a(z) %s %s címkéjét a régi lap átalakítva írta (%r → %r): a címke a forrásban javítandó'
                             % (strong.kod, jel, cimke, gl))
        return k.g.cimke(szotar, strong.kod, kk)
    return _forras_ertek(k, szotar, strong, gl, forras, felulvizsgalat)


# --- az apparátus (a régi `gerinc_blokk` második fele és `gerinc_szakasz_lista`) ------------------------------------
def _jelolt(k, strong, szoveg, szotar=SZOTAR_BDB, felulvizsgalat=False):
    if '\n' in szoveg:
        raise JeloltHiba('a(z) %s szótári szövege sortörést tartalmaz' % strong.kod)
    if szotar == SZOTAR_THAYER:
        return Jelolt(szoveg, 'B14', 'forditas_hu', strong, felulvizsgalat)
    return Jelolt(szoveg, 'B18', 'szoveg_hu', strong, felulvizsgalat)


# --- árnyékmondatok (az 5. ellenőrzés E1 tétele) ---------------------------------------------------------------------
# A régi lánc mintái a régi bekezdés teljes szövegén futnak, ezért a keret szövege a kész lap mondata is: a kód itt
# a sablontábla mondatának árnyékát építi. Az egyezést a `teszt_kartya.Arnyekmondat` veti össze a sablontáblával
# (a kulcs a függvény docstringjében); ha a sablon mondata változik, a teszt bukik, a minták pozíciója nem csúszik
# el némán.
def _hely(n, reszleges=False):
    """Árnyék: `s4.p2.app.hiv` (`.szakasz`), `s4.p2.app.hiv.nincs`."""
    if not n:
        return 'hivatkozás nélkül'
    return ('a teljes szakaszban %d hivatkozás' if reszleges else '%d hivatkozás') % n


def _lathato_hely(reszlet):
    """A vázlatsorban látszó igehelyek száma (a jelölés címadata nélkül). `reszlet`: Jelolt vagy Keret (címke)."""
    szoveg = reszlet.szoveg() if isinstance(reszlet, Jelolt) else reszlet.kesz
    return len(K.hivatkozasok(re.sub(r'<[^>]*>', '', szoveg)))


def _summary_cim(jelek, glosszak, hely_db, reszleges=False):
    """Árnyék: `s4.p2.app.summary.egy` (`.ures`), `s4.p2.app.summary.tobb` (`.tovabb`, `.ures`). `jelek`: a futam
    nyers jelei; `glosszak`: a meglévő meghatározások szövege."""
    if len(jelek) == 1:
        jel = gerinc_be.pontos_jel(jelek[0])
        hely = _hely(hely_db, reszleges)
        return ('%s — %s (%s)' % (jel, glosszak[0], hely)) if glosszak else '%s (%s)' % (jel, hely)
    return '%s – %s (%d szakasz)%s' % (gerinc_be.pontos_jel(jelek[0]), gerinc_be.pontos_jel(jelek[-1]), len(jelek),
                                       (': ' + ' · '.join(glosszak[:4]) + (' …' if len(glosszak) > 4 else ''))
                                       if glosszak else '')


def _vazlat_keret(jel):
    """Árnyék: `s4.p2.app.vazlat.eleje` (a kész alak)."""
    return K.Keret('- `%s` — ' % jel, '- %s — ' % jel)


def _kibontott_keret(jel, cim):
    """Árnyék: `s4.p2.app.szakasz.cimke`, `s4.p2.app.szakasz` (a kész alak) és `s4.p2.app.idezet.eleje`."""
    fej_regi = ('- **`%s` — %s**' % (jel, cim)) if cim else '- **`%s`**' % jel
    fej_kesz = ('- **%s — %s**' % (jel, cim)) if cim else '- **%s**' % jel
    return K.Keret(fej_regi + '\n\n  > ', fej_kesz + '\n\n  > ')


def _fejcim_keretek(szam, arami, strong_kod, i, n, van_cimszo):
    """Árnyék: `s4.p2.app.fejcim.eleje` / `.vege` / `.vege.egy`, `.arami.eleje` / `.arami.vege`, `.ures`, `.ures.arami` (a kész
    alak). Címszóval két keret (a címszó előtt és után), anélkül egy."""
    utana = ' · arámi' if arami else ''
    vege_regi = '** *(a %s %d. BDB-szócikke a %d-ből)*' % (strong_kod, i, n)
    vege = '** *(%s: %d. szócikk a %d közül)*' % (strong_kod, i, n)
    if arami:       # az arámi szócikk önálló szó, a Strong-száma is más lehet (שֻׁם: H8036; F241-KI23.26, DT-F241dnm)
        vege = '** *(önálló arámi szó)*'
    elif n == 1:     # egy héber szócikk (a többi arámi szó): nincs „1. szócikk az 1 közül”
        vege = '** *(%s)*' % strong_kod
    if van_cimszo:
        return [K.Keret('**BDB%d · ' % szam, '**A BDB-szótár %d. szócikke · ' % szam),
                K.Keret(utana + vege_regi, utana + vege)]
    return [K.Keret('**BDB%d%s%s' % (szam, utana, vege_regi),
                    '**A BDB-szótár %d. %sszócikke%s' % (szam, 'arámi ' if arami else '', vege))]


def _futam_elem(k, strong, futam, szotar=SZOTAR_BDB):
    """Az összecsukott futam: a summary és a vázlatsorok; a bekezdés a régi keret-alakkal."""
    hely_db = futam[0][4] if len(futam) == 1 else 0
    # N137: a szám a teljes szakaszé; ha a kinyitott részben kevesebb hely látszik, a felirat ezt kimondja
    reszleges = bool(hely_db) and _lathato_hely(futam[0][2]) < hely_db
    cim = _summary_cim([x[0] for x in futam], [x[3] for x in futam if x[3]], hely_db, reszleges)
    darabok = [K.Keret('<details>\n<summary>%s</summary>\n\n' % cim)]
    vazlatok = []
    for n, (jel, kk, vazlat, _gl, _db, _ge, megjelenito) in enumerate(futam):
        if n:
            darabok.append(K.Keret('\n'))
        darabok.append(_vazlat_keret(jel))
        darabok.append(vazlat)
        vazlatok.append((k.g.jel(szotar, strong.kod, kk), megjelenito))
    darabok.append(K.Keret('\n\n</details>'))
    jelek = tuple(k.g.jel(szotar, strong.kod, f[1], prozai=True) for f in (futam[:1] if len(futam) == 1
                                                                           else (futam[0], futam[-1])))
    gl_ertekek = tuple(f[5] for f in futam if f[5] is not None)
    return AppElem('futam', K.Bekezdes(darabok), Osszecsukott(jelek, gl_ertekek, hely_db, tuple(vazlatok), reszleges))


def _szakasz_lista(k, strong, szakaszok, p, elnyelt, hiv_db, szotar=SZOTAR_BDB, elavult=frozenset()):
    """A szócikk szakaszai: a hordozó kibontva, a többi összecsukott futamokban. `elavult`: az elavult fordítású
    szakaszok kulcsai (T5): a szövegük felülvizsgálat-jellel áll."""
    thayer = szotar == SZOTAR_THAYER
    g = k.g
    elnyelo = {}
    for kk, hova in elnyelt.items():
        elnyelo.setdefault(hova, []).append(kk)
    ki, futam = [], []

    def lezar():
        if futam:
            ki.append(_futam_elem(k, strong, list(futam), szotar))
            del futam[:]

    for kk, jel, hu, angol, kat in szakaszok:
        fv = kat in elavult
        cimke = g.cimke_nyers(szotar, strong.kod, kk)
        if kk in elnyelo or kk in elnyelt:
            raise JeloltHiba('a(z) %s szócikkhatáron átnyúló (elnyelt) szakasza: a mondata még nincs portolva' % strong.kod)
        if kk not in p.hordozo:
            if cimke:
                if szotari_glossza.vegyes_cim_nelkul(jel, cimke) != cimke:
                    raise JeloltHiba('a(z) %s %s címkéjét a régi lap átalakítva írta' % (strong.kod, jel))
                vazlat = g.cimke(szotar, strong.kod, kk)
                kiemelt = K.Keret(cimke)
            else:
                resz, cs = K.elso_tagmondat(hu or angol, csonkit_jel=True)
                resz = szotari_glossza.vegyes_cim_nelkul(jel, resz)
                if not hu:
                    raise JeloltHiba('a(z) %s %s szakaszának nincs magyar szövege: a vázlatsor angol ága nincs portolva'
                                     % (strong.kod, jel))
                vazlat = _jelolt(k, strong, resz, szotar, fv)
                if cs:
                    vazlat.beszur(len(resz), K.csonk(cs))
                K.kiemel(vazlat, [], k.versek(szotar), k.igehely)
                kiemelt = vazlat
            gl = _szakasz_glossza(jel, cimke, hu, thayer, kk)
            gl_ertek = _glossza_ertek(k, szotar, strong, kk, jel, cimke, gl, hu, fv) if gl else None
            futam.append((jel, kk, kiemelt, gl, hiv_db.get(kk, 0), gl_ertek, vazlat))
            continue
        lezar()
        # A horgonnyal illesztett szakasz (`kat == 'horgonnyal'`) jelölés nélkül áll, mint az összecsukott ágon: a régi
        # lánc a jelét az új szerkezetű lapról kitörölte (`UJ_OLVASOI_MUNKASZO`, F212 M9: a gépi szakaszhatár-illesztés
        # jele műhelyadat; DT1028, 3B).
        if not hu:
            raise JeloltHiba('a(z) %s %s kibontott szakaszának nincs magyar szövege: a „fordításra vár” ág nincs '
                             'portolva' % (strong.kod, jel))
        idezet = _jelolt(k, strong, szotari_glossza.jelolo_levag(hu, jel), szotar, fv)
        K.kiemel(idezet, p.celok.get(kk, []), k.versek(szotar), k.igehely)
        cim, cim_ertek = cimke, (g.cimke(szotar, strong.kod, kk) if cimke else None)
        # A kibontott címben csak a szakasz elején álló meghatározás, illetve
        # az explicit morfológiai szerkezetből kiolvasható jelentés állhat.
        # A tetszőleges későbbi alak utáni szöveg lehet példafordítás vagy
        # nyelvtani megjegyzés is, még ha szó szerint szerepel is a forrásban.
        if not cimke:
            cim = _kibontott_cim(jel, hu, thayer, kk)
            cim_ertek = _forras_ertek(k, szotar, strong, cim, hu, fv) if cim else None
        bek = K.Bekezdes([_kibontott_keret(jel, cim), idezet])
        ki.append(AppElem('szakasz', bek, (g.jel(szotar, strong.kod, kk), cim_ertek, idezet)))
    lezar()
    return ki


def _massalhangzok(szo):
    """A héber szó mássalhangzói (NFD, a pontozás nélkül): a címszavak összevetéséhez."""
    return ''.join(c for c in unicodedata.normalize('NFD', szo or '') if 'א' <= c <= 'ת')


def _torles_helye(elem, torles):
    """(a szakasz jele, a törlés): a kibontott szakasznál az elem jele, a futamnál a vázlatsor kerete („- 2a — ”) adja."""
    if elem.fajta == 'szakasz':
        return elem.adat[0].ertek, torles
    if elem.fajta == 'futam':
        return elem.bek.darabok[torles.darab - 1].kesz[2:].split(' — ')[0], torles
    return elem.fajta, torles


def sajat_cimszo_kell(cimszo_nyers, arami, strong_cimszo):
    """D23 BDB-ROVIDITES-MAGYARAZAT: a több szócikkes szó al-szócikkének rövidítése a saját címszavát nevezi-e, nem a
    Strong-szintű szót: ha a mássalhangzók eltérnek, vagy az al-szócikk arámi (azonos mássalhangzókkal is más szó)."""
    return bool(arami) or _massalhangzok(cimszo_nyers) != _massalhangzok(strong_cimszo)


def tartomany_bontas(k, nem_idezett, versek):
    """F241-K55 (D23; a szerkesztő, 2026-12-13: „az ajánlásod szerint”): ha a lap verstartományt listáz (Gal 3:13-14), és a
    szótár annak csak egyik versét nem idézi, az a vers nem külön hely: kikerül a „nem idézi” felsorolásból, és a mondat a
    tartományt nevezi. Visszaad: (a megmaradó nem idézett versek, ((a hely, a vers), …))."""
    kihagyott = {i.kod for i in nem_idezett}
    sima, tart = [], []
    for i in nem_idezett:
        h = k.hely_tartomany.get(i.kod)
        if h is not None and any(v not in kihagyott and k.hely_tartomany.get(v) == h for v in versek):
            tart.append((h, i))
        else:
            sima.append(i)
    return tuple(sima), tuple(tart)


def bdb_kartya(k, strong, kut_kulcsok, versek, cimszo, kut_versek=None):
    """Egy héber szó BDB-kártyája. `versek`: a szó motívumbeli versei (Károli-kulcsok, a sorok rendjében);
    `cimszo`: (a címszó és kiejtése a rövidítés feloldásához, a címszó első alapbetűje); `kut_versek`: {vers kódja:
    kutatói kulcs} a kétszer álló szó pontjához (F270, HF12)."""
    g, st = k.g, strong.kod
    fa = g.kartya_fa(st)
    szocikkek, elnyelt = fa
    _tiltott_kapu(k, strong, szocikkek, SZOTAR_BDB)
    p = K.bdb_pontok(g, st, versek, kut_kulcsok, fa, kut_versek)
    hiv_db = K.hivatkozas_szam(g, st, fa)
    tobb = len(szocikkek) > 1
    app = []
    # az arámi szócikk önálló szó: a héber szó szócikkei közt nem számít (DT-F241dnm, ismert 133)
    heber_szam = {sz['bdb_id']: k for k, sz in enumerate(
        (sz for sz in szocikkek if not (tobb and g.szocikk_fejcim(st, sz['bdb_id'])[2])), 1)}
    hatarok = []   # D23 BDB-ROVIDITES-MAGYARAZAT: (az első bekezdés indexe, a szócikk saját címszava a rövidítéshez)
    for i, sz in enumerate(szocikkek, 1):
        hatarok.append((len(app), cimszo))
        if tobb:
            szam, cimszo_nyers, arami = g.szocikk_fejcim(st, sz['bdb_id'])
            if cimszo_nyers and sajat_cimszo_kell(cimszo_nyers, arami, cimszo[0].split(' (', 1)[0]):
                # a több szócikkes szó al-szócikkének rövidítése (ר׳) a saját címszavát jelenti, nem a Strong-szintű
                # szót (HAMART: a רָעָה szócikkében nem a רַע); az arámi al-szócikk azonos mássalhangzókkal is saját
                # címszavú (ISTENTISZT H8034: a שֻׁם szócikk, nem a שֵׁם)
                hatarok[-1] = (len(app), (bdb_rovidites.cimszo_alak(cimszo_nyers, ''),
                                          bdb_rovidites.alapbetu(cimszo_nyers),
                                          Jelolt(cimszo_nyers, 'B17', 'cimszo', strong)))
            i_szo, n_szo = (i, len(szocikkek)) if arami else (heber_szam[sz['bdb_id']], len(heber_szam))
            keretek = _fejcim_keretek(szam, arami, st, i_szo, n_szo, bool(cimszo_nyers))
            if cimszo_nyers:
                cimszo_j = Jelolt(cimszo_nyers, 'B17', 'cimszo', strong)
                darabok = [keretek[0], cimszo_j, keretek[1]]
            else:
                cimszo_j = None
                darabok = keretek
            app.append(AppElem('fejcim', K.Bekezdes(darabok), (szam, cimszo_j, arami, i_szo, n_szo)))
        fej = sz['fej']
        if fej and fej[2]:
            j = _jelolt(k, strong, fej[2])
            K.kiemel(j, p.fej_celok.get(sz['bdb_id'], []), k.motivum_versek, k.igehely)
            app.append(AppElem('fej', K.Bekezdes([K.Keret(K.FEJ_KERET), j]), j))
        elif fej:
            raise JeloltHiba('a(z) %s szócikkfeje magyar szöveg nélkül áll: az ág nincs portolva' % st)
        app.extend(_szakasz_lista(k, strong, sz['szakaszok'], p, elnyelt, hiv_db))
    # a kártya-lánc a régi bekezdéseken (a rövidítés, a Károli-számozás)
    terkep = g.karoli_terkep(st)
    for n, elem in enumerate(app):
        K.izolal(elem.bek)
        sajat = next(c for h, c in reversed(hatarok) if h <= n)
        K.rovidites(elem.bek, sajat[0], sajat[1], sajat[2] if len(sajat) > 2 else None)
        K.szakszavak(elem.bek)
        K.karoli_szamozas(elem.bek, terkep, k.karoli.halmaz(), k.b, strong)
        K.azonosito_kapu(elem.bek)
    torlesek = []
    for elem in app:                         # a kész lap lépései: írásjel-takarítás, a BDB belső jelei
        elem.bek.kesz = True
        torlesek.extend(_torles_helye(elem, t) for t in K.takaritas(elem.bek))
        K.belso_jelek_torlese(elem.bek)
    olvasoi, helyein, nem_idezett, tartomanyban, pont_nelkul, tart_pontok = _olvasoi(k, strong, fa, p, hiv_db)
    megj = []
    for vers, tartomanyok in p.tartomanyban:
        for t in tartomanyok:
            if g.kulcs_jel(SZOTAR_BDB, st, t.kulcs) != gerinc_be.szakasz_jel(t.kulcs[1]):
                raise JeloltHiba('a(z) %s tartomány-megjegyzése több szócikkes szakaszra mutat: a megnevezése nincs '
                                 'portolva' % st)
            megj.append((k.igehely(vers), t, g.jel(SZOTAR_BDB, st, t.kulcs, prozai=True)))
    nem_idezett, nem_tart = tartomany_bontas(k, nem_idezett, versek)
    return Kartya(strong, SZOTAR_BDB, olvasoi, helyein, nem_idezett, tartomanyban, pont_nelkul, tuple(app),
                  tuple(megj), nem_idezett_tartomanyban=nem_tart, tartomany_pontok=tart_pontok, takaritas=tuple(torlesek))


def thayer_kartya(k, strong, kut_kulcsok, versek):
    """Egy görög szó Thayer-kártyája (az S3c-ből): ugyanaz a két réteg, a Thayer szakaszaival és a fordítástábla
    szövegével; rövidítés-feloldás és Károli-számozás nélkül (a régi lánc ezeket csak a BDB-n futtatta). Alatta az
    UBS-doménsor."""
    g, st = k.g, strong.kod
    fa = g.thayer_fa(st, k.forditasok)
    szocikkek, _elnyelt = fa
    _tiltott_kapu(k, strong, szocikkek, SZOTAR_THAYER)
    p = K.thayer_pontok(g, st, versek, kut_kulcsok, fa)
    hiv_db = g.thayer_hivatkozas_szam(st)
    sz = szocikkek[0]
    app = []
    fej = sz['fej']
    elavult = sz.get('elavult', frozenset())
    if fej and fej[2]:
        j = _jelolt(k, strong, fej[2], SZOTAR_THAYER, fej[4] in elavult)
        K.kiemel(j, p.fej_celok.get('', []), k.versek(SZOTAR_THAYER), k.igehely)
        app.append(AppElem('fej', K.Bekezdes([K.Keret(K.FEJ_KERET), j]), j))
    elif fej:
        raise JeloltHiba('a(z) %s Thayer-feje magyar szöveg nélkül áll: az ág nincs portolva' % st)
    app.extend(_szakasz_lista(k, strong, sz['szakaszok'], p, {}, hiv_db, SZOTAR_THAYER, elavult))
    for elem in app:
        K.azonosito_kapu(elem.bek)
    torlesek = []
    for elem in app:
        elem.bek.kesz = True
        torlesek.extend(_torles_helye(elem, t) for t in K.takaritas(elem.bek))
        K.belso_jelek_torlese(elem.bek)
    olvasoi, helyein, nem_idezett, tartomanyban, pont_nelkul, tart_pontok = _olvasoi(k, strong, fa, p, hiv_db,
                                                                                      SZOTAR_THAYER)
    nem_idezett, nem_tart = tartomany_bontas(k, nem_idezett, versek)
    return Kartya(strong, SZOTAR_THAYER, olvasoi, helyein, nem_idezett, tartomanyban, pont_nelkul, tuple(app), (),
                  tuple(sorted(elavult, key=lambda x: int(x[2:]))), nem_idezett_tartomanyban=nem_tart,
                  tartomany_pontok=tart_pontok, takaritas=tuple(torlesek), hianyjel=thayer_versszam.van_hianyjel([fej] + sz['szakaszok']))


def kiejtes_menet(kartyak, latott, kiejto, bdb_jelek):
    """A kész lap kiejtés-pótlása a nyelvrész kártyáin, a lap rendjében: a vázlatsorok, a fejcímek és a kibontott
    szakaszok címsora (a régi lánc szerint ezek nem idézet-sorok). Utána a BDB
    kártyákon a jelmagyarázat jelei, majd a digitalizálás jelei (a régi 12. lépés) (`bdb_jelek`: a B84; a Thayer kártyákon nem fut)."""
    for kartya in kartyak:
        for elem in kartya.apparatus:
            if elem.fajta == 'fejcim':
                K.kiejtes_potlas(elem.bek, '', latott, kiejto)
            elif elem.fajta == 'futam':
                _sorok_menet(elem.bek, latott, kiejto)
            elif elem.fajta == 'szakasz':
                fej = elem.bek.darabok[0]
                K.latott_kulcsok(fej.kesz.split('\n')[0], latott)
    for kartya in kartyak:
        for elem in kartya.apparatus:
            if kartya.szotar == SZOTAR_BDB:   # F241-KI16 (D7): a BDB jelmagyarázata (B84); a „^” törlése előtt (E3)
                K.bdb_jelek(elem.bek, bdb_jelek)
            K.digitalizalas_jelei(elem.bek)


def _sorok_menet(bek, latott, kiejto):
    """A futam vázlatsorai egyenként (a summary idézet-sor, kimarad)."""
    sorok = []
    akt = None
    for d in bek.darabok:
        if isinstance(d, K.Keret) and d.kesz.startswith('- '):
            akt = [d]
            sorok.append(akt)
        elif akt is not None and not (isinstance(d, K.Keret) and d.kesz.startswith('\n')):
            akt.append(d)
        else:
            akt = None
    for n, darabok in enumerate(sorok):
        sor = K.Bekezdes(darabok)
        sor.kesz = True
        kovetkezo = ''
        if n + 1 < len(sorok):
            kov = K.Bekezdes(sorok[n + 1])
            kov.kesz = True
            kovetkezo = kov.szoveg()
        K.kiejtes_potlas(sor, kovetkezo, latott, kiejto)
