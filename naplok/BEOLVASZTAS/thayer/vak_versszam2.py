#!/usr/bin/env python
"""241 KI23.4: a versszám-lista második vak körének feladat- és kulcsfájljai (adattáblát nem ír).

  python naplok/BEOLVASZTAS/thayer/vak_versszam2.py [--ellenoriz]

Két kérdéssor (kapitányi döntés, 2026-12-23): `zs`: a szóegyezéssel átváltott 344 zsoltársor; `ny`: az a 26 nyitott sor,
ahol csak a gépi szabály áll szemben az első vak olvasóval. Mindkettő a `LISTA_ALAP` commit listájából készül, ezért a lista
frissítése nem változtatja meg. A `vak/versszam2_feladat_*.txt` a szócikk szövegkörnyezetét és a betűvel jelölt versek
szövegét adja (Károli, görög; ha a szövegkörnyezetben héber szó áll, a héber is); a Thayer száma, a zárójeles második szám és
a versek száma nem látszik. A jelöltek: a mai és a javasolt vers, a szám többi számozás szerinti versei és mindezek
szomszédai, véletlen sorrendben (`MAG`). A `ny` sorban az első olvasó verse és három másik, a szót tartalmazó vers is.
Ha a `zs` válaszai megvannak: a listától eltérő sorok harmadik lapja (`e2`), más magú sorrenddel, friss olvasónak.
"""
import collections
import os
import random
import re
import subprocess
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
sys.dont_write_bytecode = True

ITT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ITT)
import osz_szamozas as O  # noqa: E402
import vak_versszam as VV  # noqa: E402

LISTA_ALAP = 'e7a2e8499'
MAG = 20261224
RESZ = 3
SZKRIPT = 'naplok/BEOLVASZTAS/thayer/vak_versszam2.py'
FEJ_K = ['sorszam', 'sorkulcs', 'csoport', 'thayer_szam', 'mai', 'gepi_teendo', 'gepi_uj', 'gepi_alap', 'jeloltek']
EGYEB = ('egyik_sem', 'nem_eldontheto')


def regi(nev):
    t = subprocess.run(['git', '-C', O.GY, 'show', '%s:naplok/BEOLVASZTAS/thayer/%s' % (LISTA_ALAP, nev)],
                       capture_output=True, check=True).stdout.decode('utf-8')
    s = [x.split('\t') for x in t.split('\n') if x and not x.startswith('#')]
    return [dict(zip(s[0], r + [''] * (len(s[0]) - len(r)))) for r in s[1:]]


def kerdesek():
    zs = [dict(r, cs='zsoltar_szoegyezes', elso='') for r in regi('osz_szamozas_atvaltas.tsv')
          if r['csoport'] == 'zsoltar' and r['teendo'] == 'atvaltas' and r['alap'] == 'szo_az_lxx_versben']
    at = {r['sorkulcs']: r for r in regi('osz_szamozas_atvaltas.tsv')}
    ny = [dict(at[i['sorkulcs']], cs=i['csoport'], elso=i['vak_vers'], uj=i['elso_vers'])
          for i in regi('vak/versszam_itelet.tsv') if i['vegso'] == 'nyitott' and i['elso_olvaso'] == 'gep']
    assert (len(zs), len(ny)) == (344, 26), (len(zs), len(ny))
    return zs, ny


def szovegek():
    kar = {r[0]: r[1] for r in O.rows('konkordancia/Karoli_1908.tsv') if len(r) > 1}
    gor = collections.defaultdict(list)
    for fn in ('psalms-lxx', 'joel', 'proverbs', 'malachi', '1-kings'):
        for r in O.tabla('konkordancia/LXX_OS/%s.tsv' % fn):
            if r['igehely_karoli']:
                gor[r['igehely_karoli']].append(r['szoalak'])
    mt = {}
    for r in O.tabla('konkordancia/Karoli_versmegfeleltetes.tsv'):
        mt[r['igehely_karoli']] = '%s %s' % (r['igehely_karoli'].rsplit(' ', 1)[0], r['igehely_mt']) if r['igehely_mt'] else r['igehely_karoli']
    heb = collections.defaultdict(list)
    for r in O.rows('konkordancia/TAHOT_kivonat.tsv'):
        if len(r) > 2 and r[0].split(' ')[0] in ('Zsolt', 'Jóel', 'Péld', 'Mal', '1Kir'):
            heb[r[0]].append(re.sub('[\u0591-\u05af]', '', r[2]))     # ékezetjelek nélkül
    return kar, gor, lambda v: ' '.join(heb.get(mt.get(v, v), []))


def takar(t, h, szamok):
    """A hivatkozás a szövegkörnyezetben, a szám és a zárójeles második szám nélkül."""
    a, b = h
    zj = re.match(r'\s*[(\[]\s*(?:(?:Psa?|Zsolt|Ps)\.?\s*)?[\d\s:,>\[\]()-]*[)\]](?::\d+)?|\s*\([ivxlc]+\.?\)\s*\d*', t[b:])
    ab = VV.ablak(t[:b] + t[b + (zj.end() if zj else 0):], a, b)
    ab = re.sub(r'⟦[^⟧]*⟧', '⟦???⟧', ab)
    for n in szamok:
        ab = re.sub(r'(?<!\d)%s(?!\d)' % re.escape(n), '[szám]', ab)
    return ab


def lap(sorok, adat, mag, tobb=False):
    """[(feladatsor, kulcssor)] a sorok kevert sorrendjében; egy szócikk sorai együtt maradnak."""
    en, hu, cim, H, kar, gor, heb, M = adat
    rnd = random.Random(mag)
    szocikk = sorted({r['strong'] for r in sorok})
    rnd.shuffle(szocikk)
    sorok = sorted(sorok, key=lambda r: (szocikk.index(r['strong']), int(r['sorkulcs'].split(':')[1])))
    ki = []
    for i, r in enumerate(sorok, 1):
        k = tuple(r['sorkulcs'].split(':'))
        x = O.EXTRA[k]
        alapok = [v for v in (r['mai'], r['uj'], r['elso']) if v]
        alapok += [O.k_szoveg(v) for J in x['J'].values() for v in J[0]]
        halmaz = set()
        for v in alapok:
            kb, f, n = O.kv3(v)
            halmaz |= {O.k_szoveg((kb, f, m)) for m in (n - 1, n, n + 1)}
        if tobb:
            kulcs = 'G%d' % int(k[0][1:])
            mas = sorted({O.k_szoveg(kv) for lk, sz in M.szavak.items() if lk[0] == x['kb'] and kulcs in sz
                          for kv in M.kar_of.get(lk, ())} - halmaz)
            halmaz |= set(rnd.sample(mas, min(3, len(mas))))
        jel = sorted(v for v in halmaz if v in kar)
        assert r['uj'] in jel, (k, r['uj'])
        rnd.shuffle(jel)
        szamok = {v.rsplit(' ', 1)[1] for v in (r['thayer_szam'], r['mai'], r['uj'], r['elso']) if v}
        szov = []
        for nyelv, forr in (('en', en), ('hu', hu)):
            t, h = forr.get((r['strong'], r['szakasz']), ''), H.get((nyelv,) + k)
            szov.append(takar(t, h, szamok) if t and h else '(a hivatkozás helye itt nem azonosítható)' if t else '')
        assert any('⟦???⟧' in t for t in szov), k
        van_heber = any(re.search('[\u05d0-\u05ea]', t) for t in szov)
        betuk = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
        j = []
        for b, v in zip(betuk, jel):
            j.append('%s) %s | %s%s' % (b, kar[v], ' '.join(gor.get(v, [])) or '(nincs görög szöveg)', ' | ' + heb(v) if van_heber else ''))
        assert len(jel) <= len(betuk)
        ki.append((['## %d. sor | címszó: %s' % (i, re.sub(r'^G\d+ — ', '', cim.get(r['strong'], ''))), 'ANGOL: ' + szov[0], 'MAGYAR: ' + szov[1]] + j + [''],
                   [str(i), r['sorkulcs'], r['cs'], r['thayer_szam'], r['mai'], r['teendo'], r['uj'], r['alap'],
                    ';'.join('%s=%s' % z for z in zip(betuk, jel))]))
    return ki


def valasz(nev):
    """{sorszam: (betű vagy ítélet, biztosság, indok)}; None, ha még nincs válaszfájl."""
    p = os.path.join(ITT, 'vak', nev)
    if not os.path.exists(p):
        return None
    with open(p, encoding='utf-8-sig', newline='') as f:
        s = [x.rstrip('\r').split('\t') for x in f.read().split('\n') if x.strip() and not x.startswith('#')]
    assert s[0] == ['sorszam', 'itelet', 'biztossag', 'indok'], s[0]
    ki = {}
    for r in s[1:]:
        assert len(r) == 4 and r[0] not in ki and r[2] in ('biztos', 'valoszinu', 'nem_eldontheto'), r
        assert re.match('^[A-Z]$', r[1]) or r[1] in EGYEB, r
        ki[r[0]] = tuple(r[1:])
    return ki


def olvasat(kulcs, val):
    """{sorkulcs: (vers vagy egyik_sem / nem_eldontheto, biztosság, indok)}"""
    assert set(val) == {k['sorszam'] for k in kulcs}, sorted(set(val) ^ {k['sorszam'] for k in kulcs})
    ki = {}
    for k in kulcs:
        i, b, ind = val[k['sorszam']]
        jel = dict(z.split('=') for z in k['jeloltek'].split(';'))
        ki[k['sorkulcs']] = (i if i in EGYEB else jel[i], b, ind)
    return ki


def kimenetek():
    O.meres()
    M = O.MODELL[0]
    en, cim = {}, {}
    for r in O.tabla('adat/thayer_szakaszok.tsv'):
        en[(r['strong'], r['sorszam'])] = r['szoveg']
        if r['utvonal'] == 'cim':
            cim[r['strong']] = re.sub(r'\s+', ' ', r['szoveg'])[:70]
    hu = {(r['strong'], r['jelentes_szam'][2:]): r['forditas_hu'] for r in O.tabla('adat/forditasok.tsv')
          if r['szotar'] == 'Thayer' and r['forditas_hu'] and r.get('allapot') != 'elavult'
          and re.match(r'^sz\d+$', r['jelentes_szam'])}
    adat = (en, hu, cim, VV.helyek(en, hu)) + szovegek() + (M,)
    fl = '# GENERÁLT: %s — kézzel nem szerkesztendő' % SZKRIPT
    zs, ny = kerdesek()
    kim = {}

    def kulcsfajl(nev, L):
        kim['vak/versszam2_kulcs_%s.tsv' % nev] = [[fl], FEJ_K] + [k for _, k in L]

    # a feladatlap fejléce semmit nem árul el a kérdéssor eredetéről
    z = lap(zs, adat, MAG)
    kulcsfajl('zs', z)
    hossz = -(-len(z) // RESZ)
    for j in range(RESZ):
        kim['vak/versszam2_feladat_zs%d.txt' % (j + 1)] = [[y] for f, _ in z[j * hossz:(j + 1) * hossz] for y in f]
    n = lap(ny, adat, MAG + 1, tobb=True)
    kulcsfajl('ny', n)
    kim['vak/versszam2_feladat_ny.txt'] = [[y] for f, _ in n for y in f]
    v = [valasz('versszam2_valasz_zs%d.tsv' % (j + 1)) for j in range(RESZ)]
    if all(v):
        o = olvasat([dict(zip(FEJ_K, k)) for _, k in z], {a: b for d in v for a, b in d.items()})
        elter = [r for r in zs if o[r['sorkulcs']][0] != r['uj']]
        if elter:
            e = lap([dict(r, elso=o[r['sorkulcs']][0] if o[r['sorkulcs']][0] not in EGYEB else '') for r in elter],
                    adat, MAG + 2, tobb=True)
            kulcsfajl('e2', e)
            kim['vak/versszam2_feladat_e2.txt'] = [[y] for f, _ in e for y in f]
    for a, b in kim.items():
        print('%-32s %d sor' % (a, sum(y[0].startswith('## ') for y in b) or len(b) - 2))
    return {a: '\n'.join('\t'.join(y) for y in b) + '\n' for a, b in kim.items()}


def main():
    rossz = 0
    for ut, t in kimenetek().items():
        p = os.path.join(ITT, ut)
        if '--ellenoriz' in sys.argv:
            jo = os.path.exists(p) and open(p, encoding='utf-8').read() == t      # a .txt Windowson CRLF-fel is kijöhet
            print('egyezik' if jo else 'ELTÉR', ut)
            rossz += not jo
        else:
            with open(p, 'w', encoding='utf-8', newline='') as f:
                f.write(t)
    return int(bool(rossz))


if __name__ == '__main__':
    sys.exit(main())
