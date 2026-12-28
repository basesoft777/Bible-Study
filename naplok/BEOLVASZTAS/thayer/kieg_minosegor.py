#!/usr/bin/env python
"""241 KI23.4: a Thayer-lánc naplón kívüli, szándékos változásainak kiegészítő naplója a minőségőrnek (M1–M3).

  python naplok/BEOLVASZTAS/thayer/kieg_minosegor.py --gyoker <a beírt, foltozott klón> --alap <commit a beírás előtt> [--ellenoriz]

Kimenet (ide, a szkript mellé): `kieg_m1.tsv`, `kieg_m2.tsv` (a `minoseg.py` (b) alakja: `fajl`, `kulcs`, `iro`, `indok`,
`elveszett_vers`), `kieg_m3.tsv` (a mért ok; a mércének nincs naplós kivétele, a sor nem engedély). Csak az a kulcs kap sort,
amelynek a változása pontosan a megnevezett oké; ha bármelyik nem az, a szkript név szerint kiírja, és nem ír. `--ellenoriz`:
nem ír, a tárolt fájlokkal vet össze. Adattáblát nem ír.
"""
import argparse
import collections
import os
import re
import sys

ITT = os.path.dirname(os.path.abspath(__file__))
GY = os.path.abspath(os.path.join(ITT, '..', '..', '..'))
sys.path[:0] = [ITT, os.path.join(GY, 'eszkozok', 'minoseg')]
import minoseg as Q  # noqa: E402

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
IRO, TS = 'claude-opus-5-6', '2026-12-25'
VJ, SZ, JAV = 'adat/thayer_vers_jelentes.tsv', 'adat/thayer_szakaszok.tsv', 'adat/szotar_hu_javitas.tsv'
BESZ, ATV = 'adat/thayer_forras_javitas.tsv', 'adat/thayer_versszam_atvaltas.tsv'
# az egyetlen ismert, szándékosan megszűnő igazolt hivatkozás
M1_OK = {('G1487', 'Filem 1:18'): 'hamis hivatkozás szándékos megszűnése: a szakasz az εἴτε-ről szól (Fil 1:18), a címszó εἰ; a '
                                  'filemon_atkulcs hibája (be_kezi.tsv, elutasitott_cserek.tsv)'}


def oszlopok(bajt, sor):
    return dict(zip(Q.mezok(Q.sorok(bajt)[0]), Q.mezok(sor)))


def b78_allapot():
    """{(strong, szakasz, hibás alak): „beírva” | „nyitva”} a javítótábla Thayer-soraira, a változáslista szerint."""
    import valtozaslista as V
    all_ = collections.defaultdict(set)
    for r in V.tsv_olvas(os.path.join(ITT, 'valtozaslista.tsv')):
        m = re.match(r'b78:(\d+)', r['eredet'])
        if m and r['nyelv'] == 'hu':
            all_[int(m[1])].add('beírva' if r['allapot'] in V.IRT else 'nyitva')
    # a `b78:<n>` a javítótábla sora a `keszit.py` B78_REF commitjában (a mai táblában már nincs Thayer-sor)
    regi = Q.git(GY, 'show', '4f6b7d45d:adat/szotar_hu_javitas.tsv').decode('utf-8').split('\n')
    ki = {}
    for n, s in enumerate(regi, 1):
        r = s.rstrip('\r').split('\t')
        if r[0] == 'Thayer' and all_.get(n):
            ki[r[1], r[2], r[3]] = 'nyitva' if 'nyitva' in all_[n] else 'beírva'
    return ki


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--gyoker', required=True)
    ap.add_argument('--alap', required=True)
    ap.add_argument('--ellenoriz', action='store_true')
    a = ap.parse_args()
    gy, ref = a.gyoker, Q.alap_ref(a.gyoker, a.alap)
    naplo = [r for r in Q.naplo_olvas(gy, [Q.NAPLO_DIR], ref)]
    naplozott = Q.naplo_kulcsok([r for r in naplo if r.get('iro') != IRO or r.get('azon')])        # a saját sorai nélkül
    _h, valtozasok, _nm = Q.bajt_ellenoriz(gy, ref, naplozott)
    b78, atv = b78_allapot(), {}
    for r in Q.tablazat(Q.mai_bajt(gy, ATV)):
        atv[r['strong'], r['sorszam']] = r
    m2, rossz, db = [], [], collections.Counter()
    for ut, valt in sorted(valtozasok.items()):
        rb, ub = Q.alap_bajt(gy, ref, ut), Q.mai_bajt(gy, ut)
        for kulcs, regi, uj in valt:
            if Q.fedett(ut, kulcs, naplozott.get(ut, set())):
                continue
            ok = None
            if ut == ATV and not regi and len(uj) == 1:
                ok = 'új tábla: a versszám-átváltások forrása (05. folt; D84 3.)'
            elif ut == JAV and len(regi) == 1 and not uj:
                x = oszlopok(rb, regi[0])
                al = b78.get((x['strong'], x['kulcs'], x['hibas_alak']))
                if x['szotar'] == 'Thayer' and al:
                    ok = 'a javítótábla Thayer-sora kikerül (02. folt): ' + (
                        'a csere az adatba beírva' if al == 'beírva' else 'a csere név szerint nyitva (nyitott_nev_szerint.tsv)')
            elif ut == BESZ and len(regi) == len(uj) == 1:
                x, y = oszlopok(rb, regi[0]), oszlopok(ub, uj[0])
                if {k for k in y if x.get(k) != y[k]} <= {'allapot', 'indok', 'javitott_alak'} and y['allapot'] == 'beolvasztva' \
                        and y['javitott_alak'].replace(' ', '') == x['javitott_alak'].replace(' ', '') and y['indok'].startswith(x['indok'].split(' = ')[0]):
                    ok = 'a beszúrás (szóközzel) beírva a szakaszba, a sor `beolvasztva` állapotot kap (03. folt)'
            elif ut == VJ and len(regi) == len(uj) == 1:
                x, y = oszlopok(rb, regi[0]), oszlopok(ub, uj[0])
                r, valtozo = atv.get((y['strong'], y['sorszam'])), {k for k in y if x.get(k) != y[k]}
                if r and valtozo <= {'konyv', 'vers', 'karoli_vers', 'proveniencia'} and y['karoli_vers'] == r['karoli_vers']:
                    ok = 'versszám-átváltás (%s): %s → %s (06–07. folt)' % (r['fajta'], x['karoli_vers'] or '–', y['karoli_vers'] or 'nincs link')
            if ok is None:
                rossz.append('%s %s' % (ut, kulcs))
                continue
            db[ut] += 1
            m2.append((ut, kulcs, IRO, ok))
    m1 = []
    helyek = Q.igazolt_meres(gy, ref)['Thayer']
    vj_uj = collections.defaultdict(list)
    for r in Q.tablazat(Q.alap_bajt(gy, ref, VJ)):
        vj_uj[r['strong'], r['karoli_vers']].append(r['sorszam'])
    mai = {(r['strong'], r['sorszam']): r['karoli_vers'] for r in Q.tablazat(Q.mai_bajt(gy, VJ))}
    for (strong, vers), n in sorted((helyek[0] - helyek[1]).items()):
        sorsz = [s for s in vj_uj[strong, vers] if mai.get((strong, s)) != vers]
        if (strong, vers) not in M1_OK or len(sorsz) != n:
            rossz.append('M1 %s %s (%d)' % (strong, vers, n))
            continue
        m1 += [(VJ, '%s|%s' % (strong, s), IRO, M1_OK[strong, vers], vers) for s in sorsz]
    # M3: a beszúrás nélküli arány
    alakok = Q.gorog_alakok(gy)
    beszur = {(r['strong'], r['sorszam']): r['javitott_alak'] for r in Q.tablazat(Q.mai_bajt(gy, BESZ)) if r['allapot'] == 'beolvasztva'}
    regi, uj = (Q.arany_gorog(b, alakok) for b in (Q.alap_bajt(gy, ref, SZ), Q.mai_bajt(gy, SZ)))
    szavak = [t for x in beszur.values() for t in Q.GOROG_RX.findall(x)]
    ism = sum(Q.elonormalizal(t) in alakok for t in szavak)
    nelkul = (uj[0] - ism, uj[1] - len(szavak))
    m3 = [('M3 görög (Thayer)', '%d/%d (%.4f%%)' % (regi + (Q.szazalek(regi),)), '%d/%d (%.4f%%)' % (uj + (Q.szazalek(uj),)),
           '%d/%d (%.4f%%)' % (nelkul + (Q.szazalek(nelkul),)),
           'a %d beszúrás %d görög szavából %d ismert alak; más csere görög szót nem mozdít' % (len(beszur), len(szavak), ism))]
    if nelkul != regi:
        rossz.append('M3: a beszúrás nélkül sem a régi arány: %s ↔ %s' % (nelkul, regi))
    print('M1: %d sor; M2: %s; M3: %s' % (len(m1), dict(db), m3[0][1:]))
    if rossz:
        print('HIBA: %d megnevezett ok nélküli változás: %s' % (len(rossz), '; '.join(rossz[:20])))
        return 1
    fejek = {'kieg_m1.tsv': (('fajl', 'kulcs', 'iro', 'indok', 'elveszett_vers'), m1, 'elveszett igazolt hivatkozás'),
             'kieg_m2.tsv': (('fajl', 'kulcs', 'iro', 'indok'), m2, 'naplón kívüli változás, kulcsonként'),
             'kieg_m3.tsv': (('merce', 'alap', 'mai', 'a_beszurasok_nelkul', 'indok'), m3, 'az arány csökkenésének mért oka (nem engedély)')}
    elter = 0
    for nev, (fej, sorok, mi) in fejek.items():
        b = ('# GENERÁLT: naplok/BEOLVASZTAS/thayer/kieg_minosegor.py — kézzel nem szerkesztendő | scope=%s | forras=beírt, foltozott klón, '
             'minoseg.py | ts=%s\n' % (mi, TS) + ''.join('\t'.join(s) + '\n' for s in [fej] + sorok)).encode('utf-8')
        ut = os.path.join(ITT, nev)
        if a.ellenoriz:
            with open(ut, 'rb') as f:
                jo = f.read().replace(b'\r\n', b'\n') == b
            elter += not jo
            print('%s: %s' % (nev, 'azonos' if jo else 'ELTÉR'))
        else:
            with open(ut, 'wb') as f:
                f.write(b)
    return 1 if elter else 0


if __name__ == '__main__':
    sys.exit(main())
