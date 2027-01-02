"""lapgen.nyom — a lap szövegdarabjainak forrásnyoma mellékfájlban (F266, a #241 Z17 lépése).

A generátor minden kiírt látható szövegdarabról feljegyzi a forrását (`szoveg.Hivas`: sablonkulcs vagy kézi próza,
idézet; a paraméterek kiírt értéke és osztálya; a hívó függvény), és a lap mellé `<ID>_nyom.tsv` fájlba írja. A
nyom a lap bájtjaiba nem számít: a `Lathato` egyenlősége és a lap szövege tőle független.

A fájl három fajta sort tartalmaz (`tipus` oszlop):

    hivas   egy hívás: azonosító (`h1`, `h2`, …), kulcs, fajta, hívó, a paraméterek értékei és osztályai
    hely    a hívás szövege a végső lapon: nézet, sor (1-től), (kezdet, vég) a sor szövegében, a szülő hívás
    fajta   a fajta-térkép egy tartománya (proza / sablon / idézet / horgony / megjegyzés / jelölés)

Az azonosítók determinisztikusak: előbb a regisztrált hívások a regisztráció sorrendjében, utána a lapon talált,
de nem regisztrált hívások (pl. modulszintű gyorsítótárból) a megjelenés sorrendjében. Üres cella: `-`;
cellában tab és sortörés nincs (szóközre cserélve).
"""
import collections
import json

from lapgen import konfig
from lapgen.megjelenites.md.iro import JELOLES, MEGJEGYZES, KeszSor
from lapgen.szoveg import Fajta

OSZLOPOK = ('tipus', 'nezet', 'sor', 'kezdet', 'veg', 'hivas', 'szulo', 'jel', 'kulcs', 'fajta', 'hivo',
            'ertekek', 'osztaly', 'szoveg')
URES = '-'
SZOVEG_HOSSZ = 300   # a `hely` sor `szoveg` mezője legfeljebb ennyi karakter

NyomHivas = collections.namedtuple('NyomHivas', 'id kulcs fajta hivo ertekek osztaly jel')

_SZOVEGES_FAJTAK = (MEGJEGYZES, JELOLES)
_FAJTA_ERTEK = {f.value: f for f in Fajta}


def _cella(ertek):
    """Egy cella szövege: tab és sortörés szóközre cserélve, üres helyett `-`."""
    szoveg = str(ertek).replace('\t', ' ').replace('\r', ' ').replace('\n', ' ')
    return szoveg if szoveg else URES


def _sor(**mezok):
    return '\t'.join(_cella(mezok.get(o, '')) for o in OSZLOPOK) + '\n'


def _azonositok(nezetek, hivasok):
    """{hívás: (azonosító, regisztrált-e)}: előbb a regisztráltak, utána a lapon talált többi, a megjelenés sorrendjében."""
    azon = {}
    for h in hivasok:
        if h not in azon:
            azon[h] = ('h%d' % (len(azon) + 1), True)
    for sorok in nezetek.values():
        for sor in sorok:
            for _k, _v, h, _jel in sor.nyom:
                if h not in azon:
                    azon[h] = ('h%d' % (len(azon) + 1), False)
    return azon


def _fajta_szoveg(fajta):
    return fajta.value if isinstance(fajta, Fajta) else str(fajta)


def iras(ut, nezetek, hivasok):
    """A nyomfájl: `nezetek` {nézet: kész sorok}, `hivasok` a regisztrált hívások a regisztráció sorrendjében."""
    azon = _azonositok(nezetek, hivasok)
    lapon = set()
    for sorok in nezetek.values():
        for sor in sorok:
            lapon.update(h for _k, _v, h, _j in sor.nyom)
    ki = ['\t'.join(OSZLOPOK) + '\n']
    for h, (azonosito, regisztralt) in azon.items():
        jelek = ['lapon' if h in lapon else 'nincs_lapon']
        if not regisztralt:
            jelek.append('regisztralatlan')
        jelek.extend(sorted(h.mashol))
        osztaly = ','.join('%s=%s' % (nev, o) for nev, _t, _sz, o in h.ertekek if o)
        ki.append(_sor(tipus='hivas', hivas=azonosito, jel=','.join(jelek), kulcs=h.kulcs, fajta=h.fajta, hivo=h.hivo,
                       ertekek=json.dumps([list(e) for e in h.ertekek], ensure_ascii=False), osztaly=osztaly))
    for nezet, sorok in nezetek.items():
        for szam, sor in enumerate(sorok, start=1):
            for kezdet, veg, fajta in sor.tartomanyok:
                ki.append(_sor(tipus='fajta', nezet=nezet, sor=szam, kezdet=kezdet, veg=veg,
                               fajta=_fajta_szoveg(fajta)))
            verem = []
            for kezdet, veg, h, jel in sorted(sor.nyom, key=lambda t: (t[0], -t[1])):
                while verem and (verem[-1][1] <= kezdet or verem[-1][1] < veg):
                    verem.pop()
                ki.append(_sor(tipus='hely', nezet=nezet, sor=szam, kezdet=kezdet, veg=veg, hivas=azon[h][0],
                               szulo=verem[-1][0] if verem else '', jel=jel, kulcs=h.kulcs, fajta=h.fajta,
                               szoveg=sor.szoveg[kezdet:veg][:SZOVEG_HOSSZ]))
                verem.append((azon[h][0], veg))
    with open(ut, 'w', encoding='utf-8', newline='\n') as f:
        f.write(''.join(ki))


def takaritas_szoveg(torlesek):
    """A `<ID>_takaritas.tsv` szövege (F241): a szótári idézetekből törölt írásjelek, a lap rendjében. `torlesek`:
    (Strong, szótár, szakasz, `kartya.TakaritasTorles`)."""
    ki = [konfig.TAKARITAS_OSZLOPOK]
    ki.extend((strong, szotar, jel, t.ok, t.torolt, t.maradt, t.elotte, t.utana) for strong, szotar, jel, t in torlesek)
    return ''.join('\t'.join(_cella(c) for c in sor) + '\n' for sor in ki)


def _beolvas(ut):
    with open(ut, encoding='utf-8', newline='') as f:
        sorok = f.read().split('\n')
    if sorok and sorok[-1] == '':
        sorok.pop()
    return sorok


def _mezo(ertek):
    return '' if ertek == URES else ertek


def olvas(nyom_ut, lap_utak):
    """A nyomfájl visszaolvasása a lapok mellé: `lap_utak` {nézet: a lap `.md` útja}. Visszatér: ({nézet: kész sorok},
    {hívásazonosító: NyomHivas}). A sorok szövege a `.md` sorai; ha egy `hely` sor szövege nem egyezik a lap megfelelő
    szeletével, `ValueError` („elavult nyom”): a nyomfájl nem ehhez a laphoz készült."""
    szovegek = {nezet: _beolvas(ut) for nezet, ut in lap_utak.items()}
    sorok = _beolvas(nyom_ut)
    if not sorok or tuple(sorok[0].split('\t')) != OSZLOPOK:
        raise ValueError('a nyomfájl fejléce nem a várt: %s' % nyom_ut)
    hivasok, tartomany, nyom = {}, collections.defaultdict(list), collections.defaultdict(list)
    for n, sor in enumerate(sorok[1:], start=2):
        cellak = sor.split('\t')
        if len(cellak) != len(OSZLOPOK):
            raise ValueError('a nyomfájl %d. sora nem %d oszlopos' % (n, len(OSZLOPOK)))
        m = dict(zip(OSZLOPOK, cellak))
        if m['tipus'] == 'hivas':
            ertekek = tuple(tuple(e) for e in json.loads(m['ertekek']))
            hivasok[m['hivas']] = NyomHivas(m['hivas'], m['kulcs'], m['fajta'], m['hivo'], ertekek,
                                            _mezo(m['osztaly']), m['jel'])
    for n, sor in enumerate(sorok[1:], start=2):
        m = dict(zip(OSZLOPOK, sor.split('\t')))
        if m['tipus'] == 'hivas':
            continue
        nezet, szam = m['nezet'], int(m['sor'])
        kezdet, veg = int(m['kezdet']), int(m['veg'])
        if m['tipus'] == 'fajta':
            fajta = m['fajta']
            tartomany[nezet, szam].append((kezdet, veg, fajta if fajta in _SZOVEGES_FAJTAK else _FAJTA_ERTEK[fajta]))
        elif m['tipus'] == 'hely':
            if nezet not in szovegek or szam > len(szovegek[nezet]):
                raise ValueError('elavult nyom: a(z) %s nézet %d. sora nincs a lapon' % (nezet, szam))
            vart = _cella(szovegek[nezet][szam - 1][kezdet:veg][:SZOVEG_HOSSZ])
            if m['szoveg'] != vart:
                raise ValueError('elavult nyom: a(z) %s nézet %d. sorában a %d–%d szakasz nem egyezik (nyom: %r, lap: %r)'
                                 % (nezet, szam, kezdet, veg, m['szoveg'], vart))
            nyom[nezet, szam].append((kezdet, veg, hivasok[m['hivas']], _mezo(m['jel'])))
        else:
            raise ValueError('a nyomfájl %d. sorának típusa ismeretlen: %r' % (n, m['tipus']))
    lapok = {nezet: tuple(KeszSor(szoveg, tuple(tartomany[nezet, szam]), tuple(nyom[nezet, szam]))
                          for szam, szoveg in enumerate(szovegek[nezet], start=1))
             for nezet in szovegek}
    return lapok, hivasok
