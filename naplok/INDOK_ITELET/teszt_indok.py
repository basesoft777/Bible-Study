#!/usr/bin/env python3
"""F241 KI22.18: a csomag.py tesztje (előszűrő jó és rossz esetek, összefűzés, ellenőrzés).

Futtatás a repó gyökeréből: python3 naplok/INDOK_ITELET/teszt_indok.py   (kilépés 0 = zöld)
"""
import contextlib
import io
import os
import sys
import tempfile

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

sys.dont_write_bytecode = True
ITT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ITT)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(ITT)), 'eszkozok', 'adatmero'))

import csomag as C  # noqa: E402

HIBAK, ESETEK = [], [0]


def allit(feltetel, nev):
    ESETEK[0] += 1
    if not feltetel:
        HIBAK.append(nev)
        print('  BUKÁS: ' + nev)


def minta_adat(versek, lxx=None, tsk=None):
    """versek: {vers: 'H0001 G2316 …'}."""
    a = C.Adat()
    for v, st in versek.items():
        a.V[v] = [(s, 'אב' if s[0] == 'H' else 'αβ', 'x', 'x', 'x', '') for s in st.split()]
        a.K[v] = 'szöveg'
    for v, st in (lxx or {}).items():
        a.lxx[v] = [(s, 'αβ', 'x', 'x') for s in st.split()]
    a.tsk = tsk or {}
    a.konyvek = ['1Móz', 'Mt']
    a.szofaj = {s: ('elöljárószó' if s == 'H9999' else 'főnév') for x in versek.values() for s in x.split()}
    return a


def sor(indok, igehely='1Móz 1:1', cel='', fk='TSK 1Móz 1:2 (Votes=2)'):
    return {'indoklas': indok, 'igehely': igehely, 'cel_igehely': cel, 'forras_kereses': fk, 'jelolt_tipus': '',
            'id': 'X-001', '_sor': 3, '_hash': '0123456789ab'}


def it(d, a):
    return C.itelet_of(C.eloszur(d, a)[0])


def proba_eloszuro():
    k = 'A két versben nincs közös lánc-szó, szópár, görög szócsalád vagy szó szerinti visszatérés; a kapcsolat …'
    d = sor(k, cel='1Móz 1:2')

    def kap(x, y):
        return it(d, minta_adat({'1Móz 1:1': x, '1Móz 1:2': y}))

    allit(kap('H0120 H3068', 'H0120 H3068') == 'hamis', 'kapcsolat: közös tartalmi szó: hamis')
    allit(kap('H3427', 'H3427') == 'hamis', 'kapcsolat: a lakos tartalmi szó')
    allit(kap('H7843 H0001', 'H7843') == 'hamis', 'kapcsolat: közös lánc-szó')
    allit(kap('H1961 H0001', 'H1961 H0002') is None, 'kapcsolat: csak „lenni”: modell')
    allit(kap('H3605 H0559', 'H3605 H0559') is None, 'kapcsolat: csak „minden”, „mondani”: modell')
    allit(kap('H9999 H0853 H0001', 'H9999 H0853 H0002') == 'igaz', 'kapcsolat: csak nyelvtani szó közös: igaz')
    allit(kap('G5351', 'G1311') == 'hamis', 'kapcsolat: görög szócsalád')
    a = minta_adat({'1Móz 1:1': 'H0001', 'Mt 1:1': 'G0002'}, lxx={'1Móz 1:1': 'G0002'})
    allit(it(sor(k, cel='Mt 1:1'), a) is None, 'kapcsolat ÓSZ–ÚSZ: közös LXX-szó: modell')
    a = minta_adat({'1Móz 1:1': 'H0001', 'Mt 1:1': 'G0002'})
    allit(it(sor(k, cel='Mt 1:1'), a) is None, 'kapcsolat ÓSZ–ÚSZ: LXX nélkül: modell')

    f = 'Nincs meg a formula a versben: sem a קָרָא בְּשֵׁם szerkezet, sem az ἐπικαλέω a névvel. A hely …'
    allit(it(sor(f), minta_adat({'1Móz 1:1': 'H7121'})) == 'igaz', 'formula: hiányzik: igaz')
    allit(it(sor(f), minta_adat({'1Móz 1:1': 'H7121 H8034'})) is None, 'formula: mindkét szó: modell')
    allit(it(sor(f), minta_adat({'1Móz 1:1': 'G1941'})) is None, 'formula: ἐπικαλέω: modell')
    allit(it(sor(f, fk='kézi'), minta_adat({'1Móz 1:1': 'H0001'})) is None, 'formula: nem kereszthivatkozás: modell')

    t = 'negatív kritérium: nincs H8414+H0922 pár — kereszthivatkozás-célpont, a versben sem tohu, sem bohu.'
    allit(it(sor(t), minta_adat({'1Móz 1:1': 'H0001'})) == 'igaz', 'tohu: egyik sem: igaz')
    allit(it(sor(t), minta_adat({'1Móz 1:1': 'H8414'})) == 'hamis', 'tohu: mégis áll: hamis')
    t = 'negatív kritérium: nincs H8414+H0922 pár. A föld eltűnése — pár nélkül.'
    allit(it(sor(t), minta_adat({'1Móz 1:1': 'H0001'})) is None, 'tohu szabad leírással: a leírás a modellé')
    t = 'negatív kritérium: nincs H8414+H0922 pár — önálló tohu (a „puszta vidék” jelentésben).'
    allit(it(sor(t), minta_adat({'1Móz 1:1': 'H8414'})) is None, 'önálló tohu: a jelentés a modellé')
    allit(it(sor(t), minta_adat({'1Móz 1:1': 'H0001'})) == 'hamis', 'önálló tohu: nincs tohu: hamis')

    a = 'Az אָרַר (árar) itt rituális átok-kimondás'
    allit(it(sor(a), minta_adat({'1Móz 1:1': 'H0779'})) is None, 'árar: a fajta a modellé')
    allit(it(sor(a), minta_adat({'1Móz 1:1': 'H0001'})) == 'hamis', 'árar: nem áll: hamis')

    q = 'Küszöb alatt: egy közös lánc-szó (a romlás igéje, a שָׁחַת (sáchat)), és a párt csak a TSK 2 szavazata köti össze.'
    a = minta_adat({'1Móz 1:1': 'H7843', '1Móz 1:2': 'H7843'}, tsk={('1Móz 1:1', '1Móz 1:2'): 2})
    allit(it(sor(q, cel='1Móz 1:2', fk='TSK'), a) == 'igaz', 'küszöb: szó és szavazat egyezik')
    a.tsk = {('1Móz 1:1', '1Móz 1:2'): 7}
    allit(it(sor(q, cel='1Móz 1:2', fk='TSK'), a) is None, 'küszöb: eltérő szavazat: modell')
    a = minta_adat({'1Móz 1:1': 'H7843', '1Móz 1:2': 'H0001'})
    allit(it(sor(q, cel='1Móz 1:2', fk='TSK'), a) == 'hamis', 'küszöb: a szó nem közös: hamis')

    def ossz(indok, versek, n=None):
        a = minta_adat(versek)
        a.blokkok['x.tsv'] = [{'blokk': 'b', 'igehely': v} for v in versek]
        d = sor('Összesítő sor %d versre: %s' % (n or len(versek), indok), fk='(blokk=b): a lista: x.tsv, y')
        return it(d, a)

    ps = 'csak a πνευματικός áll a versben'
    allit(ossz(ps, {'1Móz 1:1': 'G4152'}) == 'igaz', 'összesítő: minden versben: igaz')
    allit(ossz(ps, {'1Móz 1:1': 'G4152 G5590'}) == 'hamis', 'összesítő: kizárt szó: hamis')
    allit(ossz(ps, {'1Móz 1:1': 'H0001'}) is None, 'összesítő: hiányzó szó: modell')
    allit(ossz(ps, {'1Móz 1:1': 'G4152'}, n=2) is None, 'összesítő: eltérő versszám: nem igaz')
    ruh = 'csak a héber rúah áll a versben'
    allit(ossz(ruh, {'1Móz 1:1': 'H7307 H2416'}) is None, 'összesítő: rokon chaj: modell, nem hamis')
    allit(ossz('csak a πνεῦμα (pneuma) áll a versben, a ψυχή nem; legtöbbször a Szent Lélekről',
               {'1Móz 1:1': 'G4151'}) is None, 'összesítő: „legtöbbször” a modellé')
    allit(it(sor('Engedetlenség általános témája'), minta_adat({'1Móz 1:1': 'H0001'})) is None, 'ismeretlen indok: modell')


def proba_segedek():
    a = minta_adat({'1Móz 25:21': 'H0001', '1Móz 25:25': 'H0001', '1Móz 25:26': 'H0001'})
    allit(C.megnevezett_helyek('a 25:25–26-ban és a 25:21 is', '1Móz', a) == ['1Móz 25:25', '1Móz 25:26', '1Móz 25:21'],
          'megnevezett helyek: könyv nélkül, tartomány')
    allit(C.versek_of('Hós 4:1-3') == ['Hós 4:1', 'Hós 4:2', 'Hós 4:3'], 'tartomány')
    allit(C.pontozas_nelkul('הָאָדָ֖ם') == 'האדם', 'pontozás nélkül')
    allit(C.fajl_kulcs('JSir 2:8') == 'Sir 2:8', 'Siralmak: fájlkulcs')
    E, _ = C.jelolt_sorok()
    m = C.minta_sorok(E)
    allit([d['_sor'] for d in m][:3] == [299, 396, 616], 'a minta a próbáé')


def fut(f, *a, **k):
    ki = io.StringIO()
    with contextlib.redirect_stdout(ki):
        kod = f(*a, **k)
    return kod, ki.getvalue()


def proba_osszefuzes():
    """Valódi adaton, mesterséges ítéletekkel: az eredményt az adatmérő ellenőrzője is elfogadja."""
    import itelet
    adat = C.Adat.betolt()
    E, _ = C.jelolt_sorok()
    d1, d2 = [d for d in E if d['_sor'] in (853, 299)]
    allit(bool(adat.strongok('JSir 2:8')), 'Siralmak: a JSir hely szavai megvannak')
    E2 = [d1, d2]
    with tempfile.TemporaryDirectory() as mappa, tempfile.TemporaryDirectory() as ki:
        v, st, alak = adat.tanu('1Móz 6:5', 'H0120')
        gepi = [d1['_sor'], d1['_hash'], 'igaz', '', '', '', '', '', '']
        ham = [d2['_sor'], d2['_hash'], 'hamis', v, st, C.pontozas_nelkul(alak), 'valami', 'javítva', '']

        def ir(g, m):
            C.ir_tsv(os.path.join(mappa, 'gepi.tsv'), C.GEPI_FEJLEC, g)
            C.ir_tsv(os.path.join(mappa, 'itelet_01.tsv'), C.MODELL_FEJLEC, m)
            return fut(C.osszefuz, mappa, ki, adat, E2)[0]

        allit(ir([gepi], []) == 1, 'összefűz: hiányzó sor bukik')
        allit(ir([gepi], [ham[:1] + ['rossz'] + ham[2:]]) == 1, 'összefűz: rossz hash bukik')
        allit(ir([gepi], [ham[:5] + ['nincsilyen'] + ham[6:]]) == 1, 'összefűz: hamis tanúhoz nem talált szó bukik')
        allit(ir([gepi], [ham[:6] + ['', '', '']]) == 1, 'összefűz: hamis tagmondat nélkül bukik')
        allit(ir([gepi], [ham, ham]) == 1, 'összefűz: kettős sor bukik')
        allit(ir([gepi], [ham]) == 0, 'összefűz: jó bemenet átmegy')
        allit(fut(itelet.ellenoriz_itelet, ki, C.REPO)[0] == 0, 'az itelet.tsv átmegy az adatmérő --itelet ellenőrzőjén')
        ut = os.path.join(ki, 'itelet.tsv')
        allit(fut(C.ellenoriz, ut, E2)[0] == 0, 'ellenőriz: teljes')
        allit(fut(C.ellenoriz, ut, E2 + [dict(d1, _sor=1)])[0] == 1, 'ellenőriz: ítélet nélküli sor bukik')
        allit(fut(C.ellenoriz, ut, [d1, dict(d2, _hash='000000000000')])[0] == 1, 'ellenőriz: elavult hash bukik')
        with open(os.path.join(ki, 'hibak.md'), encoding='utf-8') as f:
            allit('| %d |' % d2['_sor'] in f.read(), 'hibak.md tartalmazza a hamis sort')


def main():
    proba_eloszuro()
    proba_segedek()
    proba_osszefuzes()
    print('teszt_indok: %d eset, %d bukás' % (ESETEK[0], len(HIBAK)))
    return 1 if HIBAK else 0


if __name__ == '__main__':
    sys.exit(main())
