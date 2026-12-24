"""lapgen.fo — az új lapgenerátor belépési pontja.

    python eszkozok/general.py --cel lexikon2 --id <ID> --kimenet <repón kívüli könyvtár> [--mod munka|kiadas]

A menet: bemenet megnyitása → szakaszonként számítás (lapmodell) → megjelenítés → fájl. A 218a alatt a
generátor a `lexikon/` alá nem ír: a kimenet repón kívüli könyvtár. Befagyasztott motívum `--kimenet`
nélkül kimondva kimarad; repón kívüli próbakimenetbe befagyasztott motívum is generálható (GK-30).
"""
import collections
import datetime
import enum
import hashlib
import os
import re
import sys

from lapgen import alakosztaly, bemenet, ismetles, konfig, motivum_id, munkaszo, nevelo, nyom, szerkezet
from lapgen.bemenet import gerinc as gerinc_be
from lapgen.bemenet import kartya as kartya_be
from lapgen.bemenet import motivum as motivum_be
from lapgen.bemenet.szotar_javitas import KAPU_UZENET
from lapgen.bemenet.jegyzek import NEM_FAJL
from lapgen.megjelenites.md.iro import Lapiro, lap_szoveg
from lapgen.szakaszok import Szakaszrend
from lapgen.szamitas import szocikkek as szocikkek_sz
from lapgen.szoveg import MondatHiany, MotivumId, SzovegHiba, nyom_gyujtes, prov, prov_fuz


FEJ = 'fej'   # a lap eleje: a kritérium egyetlen teljes helye (a szakaszrend azonosítója)
ISMETLES_KIIR = 20   # ennyi ismétlődő szósort ír ki a futás; a többit megszámolja


class Mod(enum.Enum):
    MUNKA = 'munka'
    KIADAS = 'kiadas'


class Kornyezet:
    """A számítás környezete: a bemeneti munkamenet, a motívum és a mód. Állapotot nem hordoz."""
    __slots__ = ('b', 'motivum', 'mod')

    def __init__(self, b, motivum, mod):
        self.b, self.motivum, self.mod = b, motivum, mod


class Keret:
    """A megjelenítés kerete: a szókészlet, a motívum, a szakaszrend és a `ts` proveniencia."""
    __slots__ = ('ny', 'motivum', 'rend', 'ts', 'mod', 'b', 'datum', 'pontok')

    def __init__(self, ny, motivum, rend, ts, mod, b, datum=None, pontok=None):
        self.pontok = pontok or {}   # a 4. szakasz pontjainak lapon álló száma (szamitas.szocikkek.pont_szamozas)
        self.ny, self.motivum, self.rend, self.ts, self.mod, self.b = ny, motivum, rend, ts, mod, b
        self.datum = datum   # a generálás megadott dátuma; None, ha a `ts` a bemenetek hash-éből képződik


class Eredmeny:
    """A generálás eredménye. A `figyelmeztetesek` az ismétlés-figyelő találatai a fő nézeten (nem BUKÁS); a
    `nyersjel` a szótári szöveg nyersjel-találatai munka módban (D43; kiadási módban ezek BUKÁS-t adnak). A `hivasok` a menet
    alatt létrehozott szövegdarabok forrásnyoma a regisztráció sorrendjében (F266; a lap mellé a nyomfájlba kerül)."""
    __slots__ = ('nezetek', 'naplo', 'festo', 'figyelmeztetesek', 'nyersjel', 'motivum_id', 'hivasok', 'takaritas')

    def __init__(self, nezetek, naplo, festo, figyelmeztetesek=(), nyersjel=(), motivum_id=(), hivasok=(),
                 takaritas=()):
        self.nezetek, self.naplo, self.festo = nezetek, naplo, festo
        self.figyelmeztetesek = figyelmeztetesek
        self.nyersjel = tuple(nyersjel)
        self.motivum_id = tuple(motivum_id)   # más motívum azonosítója link nélkül (munka módban; kiadásban BUKÁS)
        self.hivasok = tuple(hivasok)
        self.takaritas = tuple(takaritas)     # (Strong, szótár, szakasz, törlés): a szótári idézetek írásjel-takarítása


def szakaszrend():
    """A szakaszrend a kész szakaszok bekötésével. Itt áll, melyik szakaszt mely modul adja."""
    rend = Szakaszrend()
    from lapgen import bekotes
    bekotes.bekot(rend)
    return rend


def _ts(datum, naplo):
    if datum is not None:
        return prov('ts={}', datum)
    h = hashlib.sha256()
    for olvasas in sorted(naplo, key=lambda o: (o.b_id, o.utvonal)):
        h.update(('%s\t%s\t%s\n' % (olvasas.b_id, olvasas.utvonal, olvasas.sha256)).encode('utf-8'))
    return prov('ts=b:{}', h.hexdigest()[:konfig.TS_HASH_JEGY])


def nyersjel_dontes(talalatok, mod):
    """A szótári szöveg nyersjel-találatai a mód szerint (D43): kiadási módban BUKÁS (BemenetHiba), munka módban a
    találatok változatlanul tovább, figyelmeztetésként (a próbalap így mutatja meg, hány javítósor kell)."""
    talalatok = tuple(talalatok)
    if talalatok and mod is Mod.KIADAS:
        raise bemenet.BemenetHiba(KAPU_UZENET + '\n  ' + '\n  '.join(talalatok))
    return talalatok


def motivum_id_dontes(talalatok, mod):
    """Más motívum azonosítója a kész lap látható szövegében ([(sor, azonosító, részlet)], `motivum_id.talalatok`):
    kiadási módban BUKÁS (BemenetHiba), munka módban figyelmeztetés (a D43 mintájára)."""
    talalatok = tuple(talalatok)
    if talalatok and mod is Mod.KIADAS:
        raise bemenet.BemenetHiba('a lapon más motívum azonosítója áll az olvasói neve helyett: '
                                  + '; '.join('sor %d: %s' % (n, azon) for n, azon, _r in talalatok))
    return talalatok


def lap_keszit(gyoker, motivum, mod=Mod.MUNKA, datum=None, festek=False):
    """Egy motívum lapjának nézetei: {nézet: kész sorok}. Fájlt nem ír."""
    if not isinstance(motivum, MotivumId):
        raise SzovegHiba('lap_keszit(): a motívum MotivumId legyen')
    with nyom_gyujtes() as hivasok:
        eredmeny = _lap_keszit(gyoker, motivum, mod, datum, festek)
    eredmeny.hivasok = tuple(hivasok)
    return eredmeny


def _lap_keszit(gyoker, motivum, mod, datum, festek):
    b = bemenet.Bemenet(gyoker, festek=festek)
    ny = bemenet.nyelv(b)
    rend = szakaszrend()
    korny = Kornyezet(b, motivum, mod)
    modellek = {}
    tartalmi = {}   # a számozott szakaszok és alrészeik olvasásai (B-azonosítók): a gyűjtő szakasz bemenete (GK-07)
    for leiro in rend.mind():
        if leiro.szamit is None:
            continue
        with b.figyel() as forrasok:
            modell = leiro.szamit(korny, dict(tartalmi)) if leiro.gyujto else leiro.szamit(korny)
            if leiro.kapu is not None:
                leiro.kapu(modell)   # a szakasz kapuja a modellen fut, a megjelenítés előtt
            modellek[leiro.azonosito] = (modell, frozenset(forrasok))
        if leiro.nezet == konfig.NEZET_TUDOMANYOS and (leiro.szamozott or leiro.alresz) and not leiro.gyujto:
            # D23 SZAKASZLISTA-HIANY: a lapon nevezett, de nem olvasott bemenetek (kézi forrássor, módszermondat) is a
            # szakasz forrásai a Kolofon forrástáblájában; az olvasási napló és a szakasz forrássora változatlan
            tartalmi[leiro.azonosito] = (modellek[leiro.azonosito][1]
                                         | getattr(modellek[leiro.azonosito][0], 'nevezett_bemenetek', frozenset()))
    # a szótári szöveg nyersjel-kapuja (D43): kiadási módban BUKÁS, munka módban figyelmeztetés a kimenetben
    g = b.epitett(gerinc_be.GERINC_KULCS)
    nyersjel = nyersjel_dontes(g.nyersjel_talalatok() if g is not None else (), mod)
    # a kritérium szövege a kapujához (a szakaszok forrásfigyelésén kívül: nem a szakasz olvasása)
    kriterium = motivum_be.kriterium_szoveg(b, motivum) if modellek and not festek else None
    pontok = szocikkek_sz.pont_szamozas(modellek['szocikkek'][0]) if 'szocikkek' in modellek else {}
    keret = Keret(ny, motivum, rend, _ts(datum, b.olvasasi_naplo()), mod, b, datum, pontok)
    licencek = bemenet.b01_licencek(b) if modellek else None
    nezetek = {}
    for nezet in (konfig.NEZET_TUDOMANYOS, konfig.NEZET_KIZARASOK):
        keszek = rend.keszek(nezet)
        if not keszek:
            continue
        iro = Lapiro()
        for leiro in keszek:
            modell, forrasok = modellek[leiro.azonosito]
            leiro.megjelenit(iro, modell, keret, _forrasok(b, licencek, forrasok))
        # a tábla oszlopában ismétlődő mondat egyszer, a tábla alatt (F241.Z16, DT-F241zze)
        nezetek[nezet] = munkaszo.tabla_jegyzetek(iro.kesz())
    figyelmeztetesek = ()
    mid = ()
    if not festek and konfig.NEZET_TUDOMANYOS in nezetek:
        # az ismétlés kapui a kész lap látható szövegén (festett futásban a szöveg helyén jelzőszó áll)
        lap = nezetek[konfig.NEZET_TUDOMANYOS]
        ismetles.kriterium_kapu(lap, kriterium, teljes=rend.kesz(FEJ))
        # a belső munkaszó a gépi szövegben és az ismétlődő mondat a tábla oszlopában (F241.Z16)
        munkaszo.kapu(lap)
        # a kész lap kapui a fajta-térképen (GK-24) és a szerkezeten (GK-25); festett futásban a jelzőszó miatt nem
        alakosztaly.kapu(nezetek)
        # a lista- és táblaelem névelője a cella típusa szerint (D16 (c)): az idézet és a kézi próza nem mérődik
        nevelo.kapu(nezetek)
        szerkezet.kapu(nezetek)
        # más motívum azonosítója az olvasói neve helyett (a MOTIVUM_ID tétele)
        mid = motivum_id_dontes(motivum_id.talalatok(lap, motivum.kod), mod)
        figyelmeztetesek = tuple(ismetles.ismetlesek(lap))
    return Eredmeny(nezetek, b.olvasasi_naplo(), b.festo, figyelmeztetesek, nyersjel, mid, takaritas=b.takaritas)


class Forrasok:
    """Egy szakasz forrásai a valódi olvasásból (GK-07): az útvonalak és a licenccímkék, provenienciaként."""
    __slots__ = ('azonositok', 'utvonalak', 'licencek', 'lista')

    def __init__(self, azonositok, utvonalak, licencek, lista=()):
        self.azonositok, self.utvonalak, self.licencek = azonositok, utvonalak, licencek
        self.lista = tuple(lista)   # az útvonalak egyenként (Utvonal), más elválasztós felsoroláshoz


def _forrasok(b, licencek, azonositok):
    utvonalak, cimkek = [], {}
    for b_id in sorted(azonositok):
        sor = b.jegyzek_sor(b_id)
        # a nem fájl-bemenet (szabálymodul) nem adatforrás: a forráslistában nem áll
        utvonalak.extend(b.utvonal_ertek(b_id, u.strip()) for u in sor.utvonal.split(';')
                         if u.strip() != NEM_FAJL)
        if sor.licenc_kulcs != '-':
            cimke = licencek.cimke(sor.licenc_kulcs)
            cimkek[cimke.ertek] = cimke
    if not azonositok and licencek is not None:
        # adatot nem olvasó szakasz (Tartalomjegyzék, Jelmagyarázat): a szöveg a projekt sajátja; a címke is a
        # licencleltárból jön (GK-07), nem kódba írt szövegből
        cimke = licencek.cimke(konfig.SAJAT_LICENC)
        cimkek[cimke.ertek] = cimke
    return Forrasok(tuple(sorted(azonositok)), prov_fuz(', ', utvonalak),
                    prov_fuz(', ', [cimkek[k] for k in sorted(cimkek)]), utvonalak)


def takaritas_szoveg(torlesek):
    """A `<ID>_takaritas.tsv` szövege: a szótári idézetekből törölt írásjelek, a lap rendjében."""
    ki = [konfig.TAKARITAS_OSZLOPOK]
    ki.extend((strong, szotar, jel, t.ok, t.torolt, t.maradt, t.elotte, t.utana) for strong, szotar, jel, t in torlesek)
    return ''.join('\t'.join(re.sub(r'[\t\r\n]', ' ', c) for c in sor) + '\n' for sor in ki)


def takaritas_osszesites(azonosito, torlesek):
    """A takarítás egysoros összesítése okonként; a kiesésre utaló törlés helyét név szerint a mellékfájl adja."""
    db = collections.Counter(t.ok for _s, _sz, _j, t in torlesek)
    return ('írásjel-takarítás a szótári idézetekben (%s): %d törlés, ebből kiesésre utal %d, írásirány %d, '
            'eldöntetlen %d, csak szóköz %d, kódjel %d'
            % ((azonosito, len(torlesek)) + tuple(db[ok] for ok in kartya_be.TAKARITAS_OKOK)))


def _repon_kivul(gyoker, konyvtar):
    gy = os.path.normcase(os.path.realpath(gyoker))
    k = os.path.normcase(os.path.realpath(konyvtar))
    return k != gy and not k.startswith(gy.rstrip(os.sep) + os.sep)


def _datum(szoveg):
    if not szoveg:
        return None
    return datetime.date.fromisoformat(szoveg)


def futtat(gyoker, azonosito, kimenet, mod='munka', datum=None, ki=sys.stdout):
    """A `--cel lexikon` (és a próbanév, `lexikon2`) törzse. Kilépési kód: 0 rendben vagy kimondott kihagyás, 1 BUKÁS,
    2 hívási hiba."""
    if not azonosito:
        print('  HIBA: a --cel lexikon --id-t kér (a régi generátor összes lapja: --cel lexikon_regi).', file=ki)
        return 2
    try:
        motivum = MotivumId(azonosito)
        mod_ertek = Mod(mod)
    except (SzovegHiba, ValueError) as hiba:
        print('  HIBA: %s' % hiba, file=ki)
        return 2
    kivul = bool(kimenet) and _repon_kivul(gyoker, kimenet)
    if not kivul:
        if motivum in bemenet.b59_befagyasztott(bemenet.Bemenet(gyoker)):
            print('  %s: kihagyva (befagyasztott motívum; próbageneráláshoz adj repón kívüli --kimenet könyvtárat)'
                  % azonosito, file=ki)
            return 0
        print('  HIBA: az új generátor csak repón kívüli --kimenet könyvtárba ír.', file=ki)
        return 2
    try:
        eredmeny = lap_keszit(gyoker, motivum, mod_ertek, _datum(datum or os.environ.get(konfig.DATUM_VALTOZO)))
    except (bemenet.BemenetHiba, MondatHiany) as hiba:   # MondatHiany: a jóváhagyott mondat hiánya (DT1028)
        print('  BUKÁS (%s): %s' % (azonosito, hiba), file=ki)
        return 1
    cel = os.path.join(kimenet, konfig.CEL_NEV)
    os.makedirs(cel, exist_ok=True)
    for nezet, sorok in eredmeny.nezetek.items():
        ut = os.path.join(cel, '%s_%s.md' % (azonosito, nezet))
        with open(ut, 'w', encoding='utf-8', newline='\n') as f:
            f.write(lap_szoveg(sorok))
        print('  megírva: %s (%d sor)' % (ut, len(sorok)), file=ki)
    if eredmeny.nezetek:
        # az olvasási napló a lap mellé: ebből veti össze a regresszió az olvasott bemeneteket a mércével
        with open(os.path.join(cel, konfig.NAPLO_FAJLNEV % azonosito), 'w', encoding='utf-8', newline='\n') as f:
            f.write('\t'.join(konfig.NAPLO_OSZLOPOK) + '\n')
            for olvasas in sorted(eredmeny.naplo, key=lambda o: (o.b_id, o.utvonal)):
                f.write('%s\t%s\t%s\n' % (olvasas.b_id, olvasas.utvonal, olvasas.sha256))
        # a szövegdarabok forrásnyoma a lap mellé (F266): a lap bájtjait nem érinti
        nyom.iras(os.path.join(cel, konfig.NYOM_FAJLNEV % azonosito), eredmeny.nezetek, eredmeny.hivasok)
        with open(os.path.join(cel, konfig.TAKARITAS_FAJLNEV % azonosito), 'w', encoding='utf-8', newline='\n') as f:
            f.write(takaritas_szoveg(eredmeny.takaritas))
        print('  %s' % takaritas_osszesites(azonosito, eredmeny.takaritas), file=ki)
    if not eredmeny.nezetek:
        print('  %s: nincs kész szakasz, fájl nem készült' % azonosito, file=ki)
    if eredmeny.nyersjel:
        print('  FIGYELMEZTETÉS (%s): %d nyersjel-találat a szótári szövegben (kiadási módban BUKÁS; a javítás helye a '
              'B78 javítótábla):' % (azonosito, len(eredmeny.nyersjel)), file=ki)
        for talalat in eredmeny.nyersjel:
            print('    %s' % talalat, file=ki)
    if eredmeny.motivum_id:
        print('  FIGYELMEZTETÉS (%s): %d helyen más motívum azonosítója áll az olvasói neve helyett (kiadási módban '
              'BUKÁS):' % (azonosito, len(eredmeny.motivum_id)), file=ki)
        for n, azon, reszlet in eredmeny.motivum_id:
            print('    sor %d: %s — …%s…' % (n, azon, reszlet), file=ki)
    if eredmeny.figyelmeztetesek:
        print('  FIGYELMEZTETÉS (%s): %d ismétlődő szósor a látható lapon (legalább %d szó, idézeten kívül)'
              % (azonosito, len(eredmeny.figyelmeztetesek), konfig.ISMETLES_ABLAK), file=ki)
        for talalat in eredmeny.figyelmeztetesek[:ISMETLES_KIIR]:
            print('    sor %s (%d szó): %s …' % (', '.join(str(n) for n, _hol in talalat.helyek), len(talalat.szavak),
                                               ' '.join(talalat.szavak[:10])), file=ki)
    return 0
