#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""olvasott_frissit.py — a jelölés zárt olvasott listájának újrabélyegzése a főpróba végállapotán (F241-KI23.26).

    python naplok/BEOLVASZTAS/foproba/olvasott_frissit.py [--gyoker .] [--alap 99f624faf] [--ir]

Mikor: a C, a jel-lánc és az adat-okok beírása UTÁN, a `folytatas_jelolt.py ujraszamol` ELŐTT. A `folytatas_jelolt.py` minden
szövegváltozásnál megáll; ez a szkript nem lazít rajta, hanem igazolja, hogy a változás csak naplózott csere, és csak akkor ír.

Feltételek, bármelyik hiánya megállít (semmi nem íródik):
  1. az `--alap` commit táblaszövege mind a 28 `folytatas` sorban a listán álló hash-t adja (az olvasás szövege);
  2. a ma eltérő hash-ű sorok névsora PONTOSAN a `VART` 11 sora;
  3. mind a 28 sorban az alap szövege az engedélyezett láncok (`LANCOK`) naplósorait a naplók sorrendjében, a naplózott pozíción
     visszajátszva bájtra a mai szöveget adja (más lánc vagy napló nélküli kéz nyoma: megállás; visszavonás: megállás);
  4. a szövegen és az `eredet` mezőn kívül a sor más mezője nem változott.
`--ir`: a 11 sor új `szoveg_hash` értéke az `olvasott_folytatas.tsv`-be, az új lenyomat a `folytatas_jelolt.py`
`OLVASOTT_LENYOMAT` állandójába kerül. A 2. pont `VART` listája csak új olvasással bővíthető.
TSV: split('\\t'), csv modul nélkül."""
import argparse
import os
import re
import subprocess
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
sys.dont_write_bytecode = True

TABLA = 'adat/bdb_szakaszok.tsv'
OLVASOTT = 'naplok/F241_KI23_21_JELOLES/olvasott_folytatas.tsv'
JELOLO = 'eszkozok/bdb_jelolt/folytatas_jelolt.py'
# a beírás sorrendjében; a C lista, a jellista és az adat-okok listája
LANCOK = ('bdb_igehely', 'ki23_7j', 'ki16_7')
VART = (('H1004', '5'), ('H2403', '13'), ('H3027', '32'), ('H3459', '3'), ('H3808', '8'), ('H4100', '12'), ('H6213', '7'),
        ('H7198', '9'), ('H7378', '8'), ('H7673', '15'), ('H8393', '4'))
MEGY = ('eredet',)          # a beolvasztó más mezőt a cserénél nem ír; az `eredet` nem része a szövegnek


class Allj(Exception):
    pass


def sorok(szoveg):
    """[(sor szótárként)] a `#` sorok nélkül."""
    m = [x.rstrip('\r').split('\t') for x in szoveg.split('\n') if x.strip() and not x.startswith('#')]
    return [dict(zip(m[0], x)) for x in m[1:]]


def olvas(gy, rel):
    with open(os.path.join(gy, *rel.split('/')), encoding='utf-8', newline='') as f:
        return f.read()


def naplosorok(gy, kulcsok, lancok=LANCOK):
    """{(strong, sorszam): [naplósor, …]} a szakasztábla `szoveg` mezőjére, a láncok és a naplók sorrendjében."""
    ki = {k: [] for k in kulcsok}
    for lanc in lancok:
        rel = 'naplok/BEOLVASZTAS/%s/naplo.tsv' % lanc
        if not os.path.exists(os.path.join(gy, *rel.split('/'))):
            raise Allj('hiányzó napló: %s (a lánc nincs beírva)' % rel)
        for r in sorok(olvas(gy, rel)):
            if r['tabla'] != TABLA or r['mezo'] not in ('szoveg', 'jel'):
                continue
            k = dict(x.split('=', 1) for x in r['kulcs'].split('|'))
            k = (k.get('strong', ''), k.get('sorszam', ''))
            if k in ki:
                if r['fajta'] not in ('csere', 'szarmaztatott'):
                    raise Allj('%s %s: %s: nem csere-sor (%s)' % (k + (r['azon'], r['fajta'])))
                ki[k].append(r)
    return ki


def visszajatsz(alap_sor, naplo):
    s = dict(alap_sor)
    for r in naplo:
        p, t = int(r['pozicio']), s[r['mezo']]
        if t[p:p + len(r['regi'])] != r['regi']:
            raise Allj('%s: a régi alak nem áll a naplózott pozíción' % r['azon'])
        s[r['mezo']] = t[:p] + r['uj'] + t[p + len(r['regi']):]
    return s


def merleg(olv, alap, ma, naplo, hash_, teljes, vart=VART):
    """-> {kulcs: új hash} a változott sorokra; bármely feltétel hiánya Allj. `alap`, `ma`: {kulcs: táblasor}."""
    egy = {(x['strong'], x['sorszam']): x['szoveg_hash'] for x in olv if x['itelet'] == 'folytatas'}
    baj = []
    for k, h in egy.items():
        if k not in alap or k not in ma:
            baj.append('%s %s: a sor hiányzik a táblából' % k)
        elif hash_(teljes(alap[k])) != h:
            baj.append('%s %s: az alap szövege nem az olvasott szöveg' % k)
    if baj:
        raise Allj('; '.join(baj))
    valt = {k: hash_(teljes(ma[k])) for k, h in egy.items() if hash_(teljes(ma[k])) != h}
    tobb, hiany = sorted(set(valt) - set(vart)), sorted(set(vart) - set(valt))
    if tobb or hiany:
        raise Allj('a változott sorok névsora nem a várt %d: nem várt: %s; elmaradt: %s'
                   % (len(vart), ', '.join('/'.join(k) for k in tobb) or '-', ', '.join('/'.join(k) for k in hiany) or '-'))
    for k in egy:
        s = visszajatsz(alap[k], naplo.get(k, []))
        elter = [m for m in alap[k] if m not in MEGY and s[m] != ma[k].get(m)]
        if elter:
            baj.append('%s %s: naplózatlan vagy nem engedélyezett változás: %s' % (k + (', '.join(elter),)))
    if baj:
        raise Allj('; '.join(baj))
    return valt


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--gyoker', default=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..')))
    ap.add_argument('--alap', default='99f624faf', help='a commit, amelynek a szövegét az ellenőr olvasta')
    ap.add_argument('--ir', action='store_true')
    a = ap.parse_args(argv)
    gy = os.path.abspath(a.gyoker)
    sys.path[:0] = [os.path.join(gy, 'eszkozok', 'bdb_jelolt'), os.path.join(gy, 'eszkozok')]
    import bdb_folytatas as F
    import folytatas_jelolt as J
    try:
        r = subprocess.run(['git', '-C', gy, 'show', '%s:%s' % (a.alap, TABLA)], capture_output=True)
        if r.returncode:
            raise Allj('az alap nem olvasható: ' + r.stderr.decode('utf-8', 'replace').strip())
        szoveg = olvas(gy, OLVASOTT)
        olv = sorok(szoveg)
        egy = {(x['strong'], x['sorszam']) for x in olv if x['itelet'] == 'folytatas'}

        def tabla(t):
            return {(x['strong'], x['sorszam']): x for x in sorok(t) if (x['strong'], x['sorszam']) in egy}
        naplo = naplosorok(gy, egy)
        uj = merleg(olv, tabla(r.stdout.decode('utf-8')), tabla(olvas(gy, TABLA)), naplo, J._hash, F.teljes_szoveg)
    except Allj as e:
        print('ÁLLJ, semmi nem íródott: %s' % e, file=sys.stderr)
        return 1
    for k in sorted(uj):
        db = ['%s %d' % (l, sum(1 for x in naplo[k] if x['lanc'] == l)) for l in LANCOK]
        print('%s/%s\t%s\t%s' % (k + (uj[k], ', '.join(db))))
    ki = []
    for x in szoveg.split('\n'):
        m = x.split('\t')
        if tuple(m[:2]) in uj and m[2] == 'folytatas':
            m[3] = uj[tuple(m[:2])]
        ki.append('\t'.join(m))
    uj_szoveg = '\n'.join(ki)
    egyek = [x for x in sorok(uj_szoveg) if x['itelet'] == 'folytatas']
    lenyomat = J._hash(''.join(sorted('%s\t%s\t%s\n' % (x['strong'], x['sorszam'], x['szoveg_hash']) for x in egyek)))
    print('OLVASOTT_LENYOMAT: %s -> %s; %d sor' % (J.OLVASOTT_LENYOMAT, lenyomat, len(uj)))
    kod = olvas(gy, JELOLO)
    uj_kod, n = re.subn(r"(?m)^(OLVASOTT_LENYOMAT = ')[0-9a-f]{16}'", lambda m: m.group(1) + lenyomat + "'", kod)
    if n != 1:
        print('ÁLLJ: az OLVASOTT_LENYOMAT %d helyen áll' % n, file=sys.stderr)
        return 1
    if not a.ir:
        print('--ir nélkül nincs írás')
        return 0
    for rel, t in ((OLVASOTT, uj_szoveg), (JELOLO, uj_kod)):
        with open(os.path.join(gy, *rel.split('/')), 'w', encoding='utf-8', newline='') as f:
            f.write(t)
    print('írva: %s, %s' % (OLVASOTT, JELOLO))
    return 0


if __name__ == '__main__':
    sys.exit(main())
