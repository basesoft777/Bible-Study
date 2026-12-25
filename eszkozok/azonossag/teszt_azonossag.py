#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""A négy szám mérőjének parancssora (KI22.2). Kapcsoló nélkül: azonosságpróba a mai fán; lásd README.md."""
import argparse
import json
import os
import subprocess
import sys
import time

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

_ITT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _ITT)
import allapot  # noqa: E402
import itelet  # noqa: E402
import naplo  # noqa: E402
import sormero  # noqa: E402

REPO = allapot.REPO
ALAP_ALLAPOT = 'c666ad894'
CIMEK = {'angol': 'angol', 'magyar': 'magyar', 'cikk': 'cikk', 'olvaso': 'olvaso'}
VART_THAYER = 1932


def mero(gyoker, feladat):
    """A mérő külön folyamatban a `gyoker` fáján."""
    r = subprocess.run([sys.executable, os.path.join(_ITT, 'meres.py'), '--gyoker', gyoker],
                       input=json.dumps(feladat, ensure_ascii=False).encode('utf-8'), capture_output=True,
                       env=dict(os.environ, PYTHONIOENCODING='utf-8'))
    if r.returncode:
        raise RuntimeError('a mérő hibával állt le:\n%s' % r.stderr.decode('utf-8', 'replace')[-3000:])
    return json.loads(r.stdout.decode('utf-8'))


def mer_helyek(helyek, allapot_nev):
    """[(Hely, ítéletek, {réteg: rétegadat}, tanú)] a helyekre; az elvárt darabszám az alapállapotból."""
    feladat = {'helyek': [{'szotar': h.szotar, 'strong': h.strong, 'hivek': h.hiv_kulcsok()} for h in helyek]}
    # egy szóra több hely is lehet: a hivatkozásokat összevonjuk
    osszes = {}
    for f in feladat['helyek']:
        k = (f['szotar'], f['strong'])
        osszes.setdefault(k, {'szotar': k[0], 'strong': k[1], 'hivek': []})['hivek'] += f['hivek']
    feladat = {'helyek': list(osszes.values())}
    alap_gy = allapot.gyoker(ALAP_ALLAPOT)
    alap = mero(alap_gy, feladat)
    mert = alap if allapot_nev != 'munkafa' and allapot.teljes_sha(allapot_nev) == allapot.teljes_sha(ALAP_ALLAPOT) \
        else mero(allapot.gyoker(allapot_nev), feladat)
    ki = []
    for h in helyek:
        k = '%s|%s' % (h.szotar, h.strong)
        tanu = {}
        for c in h.hiv_kulcsok():
            e = mert['tanu'].get('%s|%s %d:%d' % ((k,) + tuple(c)))
            if e:
                tanu[c] = e
        karoli = {}
        for kulcs, szamok in mert['karoli'].items():
            if kulcs.startswith(k + '|'):
                konyv, fv = kulcs[len(k) + 1:].rsplit(' ', 1)
                karoli[(konyv,) + tuple(map(int, fv.split(':')))] = {tuple(map(int, x.split(':'))) for x in szamok}
        it = itelet.ertekel(h, alap['retegek'][k], mert['retegek'][k], tanu, karoli)
        ki.append((h, it, mert['retegek'][k], tanu))
    return ki


def tanu_szoveg(h, tanu):
    if not h.ma_hiv:
        return '-', '-'
    return itelet.tanu_eredmeny(h.ma_hiv, tanu), itelet.tanu_eredmeny(h.helyes_hiv, tanu)


def probahelyek(ut, allapot_nev):
    try:
        with open(ut, encoding='utf-8-sig') as f:
            sorok = [x.rstrip('\r') for x in f.read().split('\n') if x.strip() and not x.startswith('#')]
    except OSError as e:
        print('BUKÁS: a lista nem olvasható: %s' % e)
        return 1
    if len(sorok) < 2:
        print('BUKÁS: üres próbahely-lista')
        return 1
    fej = sorok[0].split('\t')
    rekordok = [dict(zip(fej, s.split('\t'))) for s in sorok[1:]]
    helyek = [itelet.Hely(r['szotar'], r['strong'], r['ma'], r['helyes']) for r in rekordok]
    oszlop = {'angol': 'angol', 'magyar': 'magyar', 'cikk': 'cikk_lap_nelkul', 'olvaso': 'olvaso'}
    bukas = []
    print('sor\tszótár\tstrong\tangol\tmagyar\tcikk\tolvasó\ttanu_ma\ttanu_helyes\tállapot')
    for r, (h, it, _ret, tanu) in zip(rekordok, mer_helyek(helyek, allapot_nev)):
        cellak, rossz = [], []
        for nev in itelet.RETEGEK:
            vart, kapott = r[oszlop[nev]], it[nev][0]
            jel = kapott
            if vart in ('R', 'J'):
                if kapott != vart:
                    jel = '%s (várt %s)' % (kapott, vart)
                    rossz.append('%s: %s, várt %s: %s' % (nev, kapott, vart, it[nev][1]))
            elif vart == '?':
                jel = '%s (?)' % kapott
            elif vart == '-':
                jel = '%s (nem mérendő)' % kapott
            else:
                rossz.append('%s: ismeretlen várt érték: %r' % (nev, vart))
            cellak.append(jel)
        a, b = tanu_szoveg(h, tanu)
        print('\t'.join([r['sorszam'], h.szotar, h.strong] + cellak + [a, b, 'ELTÉR' if rossz else 'egyezik']))
        bukas += ['%s. sor %s' % (r['sorszam'], x) for x in rossz]
    print('A kiadott_lap oszlopot a mérő nem méri. Állapot: %s; elvárt darabszám: %s.' % (allapot_nev, ALAP_ALLAPOT))
    print('eltérés vagy H: %d' % len(bukas))
    for x in bukas:
        print('  ' + x)
    return 1 if bukas else 0


def helymod(negyesek, allapot_nev):
    helyek = [itelet.Hely(*n) for n in negyesek]
    volt = set()
    for h, it, ret, tanu in mer_helyek(helyek, allapot_nev):
        print('== %s %s: ma=%r helyes=%r [állapot: %s]' % (h.szotar, h.strong, h.ma, h.helyes, allapot_nev))
        a, b = tanu_szoveg(h, tanu)
        print('  tanu_ma: %s; tanu_helyes: %s' % (a, b))
        for nev in itelet.RETEGEK:
            ertek, ok = it[nev]
            volt.add(ertek)
            print('  %-7s %s  (%s)' % (CIMEK[nev], ertek, ok))
            r = ret[nev]
            if 'x' in r or 'h' in r:
                continue
            reszek = [('lista', r['lista'])] if 'lista' in r else \
                [(k, r[k]) for k in ('t', 'hu', 'en', 'teljes') if k in r]
            for k, sz in reszek:
                for sor in itelet.kornyezet(h, sz):
                    print('      [%s] %s' % (k, sor))
    return 2 if 'H' in volt else 1 if 'R' in volt else 0


MINOSEGOR = os.path.join('eszkozok', 'minoseg', 'minoseg.py')


def minosegor(lanc, gyoker=REPO, parancs=None):
    """(rendben-e, üzenet): a minőségőr (KI22.14) ellenőrzése a láncra, a mért fán. Csak a kiírt „MINŐSÉGŐR: OK” és a 0
    kód együtt jó; a hiányzó eszköz, eredmény, alap vagy vak minta bukás."""
    ut = parancs or os.path.join(REPO, MINOSEGOR)
    if not os.path.isfile(ut):
        return False, 'minőségőr: nincs eredmény (hiányzik: %s)' % MINOSEGOR.replace(os.sep, '/')
    r = subprocess.run([sys.executable, ut, 'ellenoriz', '--lanc', lanc, '--gyoker', gyoker], capture_output=True,
                       env=dict(os.environ, PYTHONIOENCODING='utf-8'))
    ki = (r.stdout.decode('utf-8', 'replace') + r.stderr.decode('utf-8', 'replace')).rstrip()
    eredmeny = [x for x in ki.split('\n') if x.startswith('MINŐSÉGŐR: ')]
    jo = r.returncode == 0 and eredmeny == ['MINŐSÉGŐR: OK']
    return jo, '%s\nminőségőr: %s' % (ki, 'rendben' if jo else 'BUKÁS (kód %d%s)' % (
        r.returncode, '' if eredmeny else ', nincs eredménysor'))


def alap_mero(sha):
    """Mérő a napló `alap` commitjának fáján (csak ha kell)."""
    return lambda f: mero(allapot.gyoker(sha), f)


def negy_szam(lanc, elobb=None, gyoker=REPO, mero_fn=None, minoseg=None, olvaso_gyar=None, fajlok=None,
              alap_mero_gyar=alap_mero):
    rendben = True
    if elobb:
        r = subprocess.run([sys.executable, elobb], capture_output=True,
                           env=dict(os.environ, PYTHONIOENCODING='utf-8'))
        print(r.stdout.decode('utf-8', 'replace'), end='')
        print(r.stderr.decode('utf-8', 'replace'), end='', file=sys.stderr)
        if r.returncode:
            print('--elobb HIBA (%d)' % r.returncode)
            rendben = False
    if sormero.illik(gyoker, lanc, fajlok):      # sorművelet-láncok (lxx, lxx_hid, karoli_kh): saját rétegek
        jo, sorok = sormero.negy_szam(gyoker, lanc, olvaso_gyar=olvaso_gyar, fajlok=fajlok)
    else:
        jo, sorok = naplo.negy_szam(gyoker, lanc, mero_fn or (lambda f: mero(gyoker, f)), olvaso_gyar, fajlok,
                                   alap_mero_gyar)
    for x in sorok:
        print(x)
    m_jo, uzenet = (minoseg or (lambda l: minosegor(l, gyoker)))(lanc)
    print(uzenet)
    return 0 if rendben and jo and m_jo else 1


def azonossag(lista):
    ki = mero(REPO, {'azonossag': True})
    e, vizsgalt, renderhiba = ki['azonossag'], ki.get('vizsgalt', {}), ki.get('renderhiba', {})
    if not vizsgalt.get('Thayer') or not vizsgalt.get('BDB'):
        print('BUKÁS: 0 vizsgált szakasz: %r' % vizsgalt)
        return 1
    osszes = 0
    for szotar in ('Thayer', 'BDB'):
        sorok = e[szotar]
        osszes += len(sorok)
        hibak = ', '.join('%s %d/%d' % (k, v[0], v[1]) for k, v in sorted(renderhiba.items()) if szotar in k)
        print('%s: %d eltérő szakasz (cikk magyar ≠ olvasó magyar); vizsgált: %d; renderelési hiba: %s'
              % (szotar, len(sorok), vizsgalt[szotar], hibak or '0'))
        print('  ebből a cikkből hiányzik: %d; az olvasóból hiányzik: %d; mindkettőben áll, de más: %d'
              % (sum(1 for x in sorok if not x[2]), sum(1 for x in sorok if x[2] is not None and not x[3]),
                 sum(1 for x in sorok if x[2] and x[3])))
        for st, k, a, b in sorok[:5]:
            i = next((i for i, (x, y) in enumerate(zip(a, b)) if x != y), min(len(a), len(b)))
            print('  %s %s: cikk …%r… | olvasó …%r…' % (st, k, a[max(0, i - 20):i + 25], b[max(0, i - 20):i + 25]))
    if len(e['Thayer']) != VART_THAYER:
        print('Figyelem: a Thayer várt mai értéke %d, mért %d.' % (VART_THAYER, len(e['Thayer'])))
    if lista:
        with open(lista, 'w', encoding='utf-8', newline='') as f:
            f.write('szotar\tstrong\tszakasz\tcikk\tolvaso\n')
            for szotar, sorok in e.items():
                for s in sorok:
                    f.write('\t'.join([szotar] + [x.replace('\t', ' ').replace('\n', ' ') for x in s]) + '\n')
    return 1 if osszes else 0


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--probahelyek', metavar='FÁJL')
    p.add_argument('--hely', nargs=4, action='append', metavar=('SZOTAR', 'STRONG', 'MA', 'HELYES'))
    p.add_argument('--negy-szam', metavar='LÁNC')
    p.add_argument('--elobb', metavar='SZKRIPT')
    p.add_argument('--allapot', default=ALAP_ALLAPOT)
    p.add_argument('--lista', metavar='FÁJL')
    a = p.parse_args(argv)
    modok = [n for n, v in (('--probahelyek', a.probahelyek), ('--hely', a.hely), ('--negy-szam', a.negy_szam)) if v]
    if len(modok) > 1:
        p.error('egyszerre egy mód adható: %s' % ', '.join(modok))
    if a.elobb and not a.negy_szam:
        p.error('az --elobb csak a --negy-szam mellett használható')
    if a.lista and modok:
        p.error('a --lista csak az azonosságpróbánál (mód nélkül) használható')
    t = time.time()
    try:
        if a.probahelyek:
            kod = probahelyek(a.probahelyek, a.allapot)
        elif a.hely:
            kod = helymod(a.hely, a.allapot)
        elif a.negy_szam:
            kod = negy_szam(a.negy_szam, a.elobb)
        else:
            kod = azonossag(a.lista)
    except (allapot.AllapotHiba, ValueError, RuntimeError) as e:
        print('BUKÁS: %s' % e)
        kod = 1
    print('futásidő: %.0f s' % (time.time() - t), file=sys.stderr)
    return kod


if __name__ == '__main__':
    sys.exit(main())
