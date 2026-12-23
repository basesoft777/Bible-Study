#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
f74_e8_csere.py — tábla-vezérelt csere a genezis/ tanulmányokon (E8 igehely-alak, E13 kiejtés).

A cseréket kizárólag a naplok/TANULMANY_JAVITAS_GEPI_csere.tsv sorai adják; szabad
regex-csere nincs. A tábla oszlopai: fajl, sor (1-alapú, az EREDETI fájl sora),
elofordulas (a régi alak hányadik, nem átfedő előfordulása az eredeti sorban),
regi, uj, besorolas (proza/kulcs/kiejtes), megjegyzes.

Az eredeti állapot: a fájl `<alap>` commitbeli tartalma a munkafa szűrőin átvezetve
(`git cat-file --filters <alap>:<fajl>`, azaz a `git show` bájtjai a checkout
sorvég-konverziójával; core.autocrlf=true mellett a `git show` LF-es bájtjai nem
egyeznének a CRLF-es munkafával). Az `<alap>` alapértelmezetten
`git merge-base origin/main HEAD`. A várt állapot = az eredeti a tábla cseréivel,
soronként pozíció szerint (jobbról balra); a többi bájt (sorvég, BOM) változatlan.

Futtatás:
    python eszkozok/f74_e8_csere.py               # szárazon, csak jelent
    python eszkozok/f74_e8_csere.py --ir          # ír (csak érintetlen fájlra; előbb mindent ellenőriz)
    python eszkozok/f74_e8_csere.py --ellenoriz   # a munkafa a várt állapot-e; E8-találat 0-e
    ... --alap <ref>                              # más kiinduló commit
"""

import collections
import io
import os
import subprocess
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TABLA = os.path.join(ROOT, 'naplok', 'TANULMANY_JAVITAS_GEPI_csere.tsv')
FEJLEC = ['fajl', 'sor', 'elofordulas', 'regi', 'uj', 'besorolas', 'megjegyzes']
BESOROLASOK = ('proza', 'kulcs', 'kiejtes')

Csere = collections.namedtuple('Csere', 'tablasor fajl sor elofordulas regi uj besorolas')


class Hiba(Exception):
    pass


def git(*args):
    r = subprocess.run(['git', '-C', ROOT] + list(args), capture_output=True)
    if r.returncode != 0:
        raise Hiba('git %s: %s' % (' '.join(args), r.stderr.decode('utf-8', 'replace').strip()))
    return r.stdout


def tabla_olvas():
    with io.open(TABLA, encoding='utf-8-sig', newline='') as f:
        sorok = f.read().split('\n')
    sorok = [s.rstrip('\r') for s in sorok]
    while sorok and not sorok[-1]:
        sorok.pop()
    if not sorok or sorok[0].split('\t') != FEJLEC:
        raise Hiba('a tábla fejléce nem a várt: %s' % ', '.join(FEJLEC))
    cserek, latott = [], {}
    for n, s in enumerate(sorok[1:], 2):
        m = s.split('\t')
        if len(m) != len(FEJLEC):
            raise Hiba('tábla %d. sor: %d oszlop (%d kell)' % (n, len(m), len(FEJLEC)))
        fajl, sor, elof, regi, uj, besorolas, _ = m
        if not (sor.isdigit() and elof.isdigit() and int(sor) > 0 and int(elof) > 0):
            raise Hiba('tábla %d. sor: a sor és az elofordulas pozitív egész kell legyen' % n)
        if not fajl or not regi:
            raise Hiba('tábla %d. sor: üres fajl vagy regi mező' % n)
        if besorolas not in BESOROLASOK:
            raise Hiba('tábla %d. sor: ismeretlen besorolás: %r' % (n, besorolas))
        kulcs = (fajl, int(sor), int(elof), regi)
        if kulcs in latott:
            raise Hiba('tábla %d. sor: a %d. sor ismétlése' % (n, latott[kulcs]))
        latott[kulcs] = n
        cserek.append(Csere(n, fajl, int(sor), int(elof), regi, uj, besorolas))
    return cserek


def helye(sor, regi, elofordulas):
    """A `regi` adott sorszámú (nem átfedő) előfordulásának kezdete, vagy -1."""
    i = -len(regi)
    for _ in range(elofordulas):
        i = sor.find(regi, i + len(regi))
        if i < 0:
            return -1
    return i


def vart_allapot(fajl, eredeti, cserek):
    """Az eredeti bájtok a tábla cseréivel."""
    sorok = eredeti.split(b'\n')
    soronkent = collections.defaultdict(list)
    for c in cserek:
        soronkent[c.sor].append(c)
    for n, lista in soronkent.items():
        if n > len(sorok):
            raise Hiba('%s: nincs %d. sor az eredetiben (%s)' % (fajl, n, utalas()))
        sor = sorok[n - 1]
        helyek = []
        for c in lista:
            regi, uj = c.regi.encode('utf-8'), c.uj.encode('utf-8')
            i = helye(sor, regi, c.elofordulas)
            if i < 0:
                raise Hiba('%s:%d (tábla %d. sor): hiányzik a(z) %r %d. előfordulása az eredetiből; %s'
                           % (fajl, n, c.tablasor, c.regi, c.elofordulas, utalas()))
            # ha az új alak tartalmazza a régit, a már cserélt eredeti nem hiányból látszik
            eltolas = uj.find(regi)
            if eltolas >= 0 and i >= eltolas and sor[i - eltolas:i - eltolas + len(uj)] == uj:
                raise Hiba('%s:%d (tábla %d. sor): az eredetiben már az új alak áll (%r); %s'
                           % (fajl, n, c.tablasor, c.uj, utalas()))
            helyek.append((i, i + len(regi), uj, c))
        helyek.sort(key=lambda h: h[0])
        for a, b in zip(helyek, helyek[1:]):
            if b[0] < a[1]:
                raise Hiba('%s:%d: átfedő cserék (tábla %d. és %d. sor)'
                           % (fajl, n, a[3].tablasor, b[3].tablasor))
        for kezd, veg, uj, _ in reversed(helyek):
            sor = sor[:kezd] + uj + sor[veg:]
        sorok[n - 1] = sor
    return b'\n'.join(sorok)


def utalas():
    return ('ha a kiinduló commit már a cserélt állapot (pl. merge után), '
            'adj meg korábbit az --alap <ref> kapcsolóval')


def munkafa(fajl):
    with open(os.path.join(ROOT, *fajl.split('/')), 'rb') as f:
        return f.read()


def osszesito(cserek):
    db = collections.Counter(c.besorolas for c in cserek)
    for b in BESOROLASOK:
        sorok = len({(c.fajl, c.sor) for c in cserek if c.besorolas == b})
        print('  %-8s %3d csere, %3d fájlsorban' % (b, db[b], sorok))
    print('  összesen %d csere, %d fájlsorban, %d fájlban' % (
        len(cserek), len({(c.fajl, c.sor) for c in cserek}), len({c.fajl for c in cserek})))


def e8_talalatok():
    sys.path.insert(0, os.path.join(ROOT, 'eszkozok', 'ellenorzes'))
    import kozos
    import szabalyok
    fajlok = [f for f in kozos.md_fajlok() if kozos.tanulmany_fajl_e(f)]
    return fajlok, szabalyok.e8_igehely_format(fajlok)


def ellenoriz(fajlok, cserek):
    """fajlok: {fajl: (eredeti, vart)} -> 0/1."""
    hiba = False
    tablan_kivul = 0
    erintett = {(c.fajl, c.sor) for c in cserek}
    for fajl, (eredeti, vart) in fajlok.items():
        most = munkafa(fajl)
        e, m = eredeti.split(b'\n'), most.split(b'\n')
        kivul = sum(1 for i in range(max(len(e), len(m)))
                    if (fajl, i + 1) not in erintett
                    and (e[i] if i < len(e) else None) != (m[i] if i < len(m) else None))
        tablan_kivul += kivul
        if most != vart:
            hiba = True
            print('ELTÉR a várt állapottól: %s (táblán kívüli eltérő sor: %d)' % (fajl, kivul))
    print('táblán kívüli eltérő sorok száma: %d' % tablan_kivul)
    print('táblás cserék besorolásonként:')
    osszesito(cserek)
    tanulmanyok, talalatok = e8_talalatok()
    for t in talalatok:
        print('E8: %s:%d — %s' % (t.fajl, t.sor, t.reszlet))
    print('E8-találat %d tanulmányfájlon: %d' % (len(tanulmanyok), len(talalatok)))
    hiba = hiba or tablan_kivul > 0 or bool(talalatok)
    print('EREDMÉNY: %s' % ('HIBA' if hiba else 'rendben'))
    return 1 if hiba else 0


def main(argv):
    ir = ell = False
    alap = None
    i = 0
    while i < len(argv):
        if argv[i] == '--ir':
            ir = True
        elif argv[i] == '--ellenoriz':
            ell = True
        elif argv[i] == '--alap' and i + 1 < len(argv):
            i += 1
            alap = argv[i]
        else:
            raise Hiba('ismeretlen vagy hiányos kapcsoló: %s' % argv[i])
        i += 1
    if ir and ell:
        raise Hiba('--ir és --ellenoriz együtt nem adható')

    cserek = tabla_olvas()
    if alap is None:
        alap = git('merge-base', 'origin/main', 'HEAD').decode('ascii').strip()
    print('alap: %s' % alap)

    fajlonkent = collections.OrderedDict()
    for c in cserek:
        fajlonkent.setdefault(c.fajl, []).append(c)
    fajlok = collections.OrderedDict()
    for fajl, lista in fajlonkent.items():
        eredeti = git('cat-file', '--filters', '%s:%s' % (alap, fajl))
        fajlok[fajl] = (eredeti, vart_allapot(fajl, eredeti, lista))

    if ell:
        return ellenoriz(fajlok, cserek)

    if not ir:
        for c in cserek:
            print('%s:%d #%d [%s] %s -> %s' % (c.fajl, c.sor, c.elofordulas, c.besorolas, c.regi, c.uj))
        osszesito(cserek)
        print('szárazon: nem íródott semmi (--ir)')
        return 0

    irando, hibas = [], []
    for fajl, (eredeti, vart) in fajlok.items():
        most = munkafa(fajl)
        if most == vart:
            print('kész: %s' % fajl)
        elif most == eredeti:
            irando.append((fajl, vart))
        else:
            hibas.append(fajl)
    if hibas:
        raise Hiba('a munkafa sem az eredeti, sem a várt állapot, semmi nem íródott: %s' % ', '.join(hibas))
    for fajl, vart in irando:
        with open(os.path.join(ROOT, *fajl.split('/')), 'wb') as f:
            f.write(vart)
        print('írva: %s' % fajl)
    print('írt fájl: %d, már kész: %d' % (len(irando), len(fajlok) - len(irando)))
    osszesito(cserek)
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main(sys.argv[1:]))
    except Hiba as hiba:
        print('HIBA: %s' % hiba, file=sys.stderr)
        sys.exit(1)
