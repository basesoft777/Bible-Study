#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Az adatjavítások védelme a CI-ben (F241): a beolvasztó tesztje és utómérése és a versmegfeleltetés-javítás tesztje.
Az elszámolás tesztje (`eszkozok/elszamolas/teszt_elszamolas.py`) szándékosan nincs itt: minden új ítéletfájlnál és adatírásnál
bukna; a KI23.5 előtt és a KI26.3-ban fut (a szerkesztő, 2026-12-23: „Igen, álljunk át”).

Ami a fában megvan, lefut, és a hibája buktat. A mainen már meglévő védő tesztek és a beolvasztó kötelezők: hiányuk
(törlés, átnevezés) bukás. Hiányozni csak a `FUGGO` listán név szerint álló, még be nem olvadt tétel és a beolvasztási
napló hiányozhat; ezeket a futás kiírja, és amint megjelennek, külön lépés nélkül futnak és buktatnak.

A repón kívüli Sefaria-archívum a GitHub futtatóján nincs meg: az utómérés ott (`GITHUB_ACTIONS=true`) `--archivum-nelkul` kapcsolóval
fut, és kiírja a kimaradt részt. Más gépen a hiányzó archívum ma is bukás.

A tesztek egymás után futnak. Az utómérések naplónként külön folyamatban, párhuzamosan (a GitHubon legfeljebb 4, máshol 2
szálon, de legfeljebb a processzorok számáig); a kimenetük (stderr is) a naplók sorrendjében, a saját fejlécük alatt jelenik
meg."""
import argparse
import concurrent.futures
import glob
import os
import subprocess
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

TESZTEK = ('eszkozok/beolvaszto/teszt_beolvaszto.py',
           'eszkozok/teszt_versmegf_javitas.py',
           'eszkozok/teszt_sornaplok.py',
           'eszkozok/teszt_sdbh_nev.py',
           'eszkozok/minoseg/teszt_minoseg.py',
           'eszkozok/teszt_szotar_kisero.py')
FUGGO = ()        # a TESZTEK még be nem olvadt elemei: hiányozhatnak; beolvadás után innen törlendők
BEOLVASZTO = 'eszkozok/beolvaszto/beolvaszt.py'
NAPLOK = 'naplok/BEOLVASZTAS/*/naplo.tsv'      # a `beolvaszt.szabvanyos_naplok` helye


def kotelezo_hiany(gyoker):
    """A hiányzó kötelező fájlok listája."""
    kotelezo = [t for t in TESZTEK if t not in FUGGO] + [BEOLVASZTO]
    return [t for t in kotelezo if not os.path.isfile(os.path.join(gyoker, t))]


def lepesek(gyoker):
    """([(felirat, a parancs argumentumai)], [a hiányzó elemek]). Az utómérés naplónként fut."""
    fut, hianyzik = [], []
    for t in TESZTEK:
        if os.path.isfile(os.path.join(gyoker, t)):
            fut.append((t, [t]))
        else:
            hianyzik.append(t)
    naplok = sorted(os.path.relpath(u, gyoker).replace('\\', '/')
                    for u in glob.glob(os.path.join(glob.escape(gyoker), *NAPLOK.split('/'))))
    if not os.path.isfile(os.path.join(gyoker, BEOLVASZTO)):
        hianyzik.append('utómérés: %s' % BEOLVASZTO)
    elif not naplok:
        hianyzik.append('utómérés: nincs beolvasztási napló (%s)' % NAPLOK)
    else:
        ci = ['--archivum-nelkul'] if os.environ.get('GITHUB_ACTIONS') == 'true' else []
        fut += [('utómérés: %s' % n, [BEOLVASZTO, 'utomeres', n] + ci) for n in naplok]
    return fut, hianyzik


def szalak():
    """A párhuzamos utómérések száma."""
    return min(4 if os.environ.get('GITHUB_ACTIONS') == 'true' else 2, os.cpu_count() or 1)


def kiir(bajtok):
    """A gyermekfolyamat kimenete bájtra, ha a `sys.stdout` tudja; különben dekódolva."""
    if hasattr(sys.stdout, 'buffer'):
        sys.stdout.flush()
        sys.stdout.buffer.write(bajtok)
        sys.stdout.buffer.flush()
    else:
        print(bajtok.decode('utf-8', errors='replace'), end='', flush=True)


def utomeresek(gyoker, fut):
    """A lépések párhuzamosan, a kimenet a lista sorrendjében -> a bukottak feliratai."""
    # a pufferelés nélkül az stdout és az stderr az egy csőben is a keletkezés sorrendjében marad
    env = dict(os.environ, PYTHONIOENCODING='utf-8', PYTHONUNBUFFERED='1')
    bukott = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=szalak()) as keszlet:
        jovok = [(felirat, keszlet.submit(subprocess.run, [sys.executable] + parancs, cwd=gyoker, env=env,
                                          stdout=subprocess.PIPE, stderr=subprocess.STDOUT))
                 for felirat, parancs in fut]
        for felirat, jovo in jovok:
            print('== %s' % felirat, flush=True)
            r = jovo.result()                     # az indítás hibája itt kivétel
            kiir(r.stdout)
            if r.returncode != 0:
                bukott.append(felirat)
    return bukott


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--gyoker', default=os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    gyoker = os.path.abspath(ap.parse_args(argv).gyoker)
    fut, hianyzik = lepesek(gyoker)
    kotelezo = kotelezo_hiany(gyoker)
    for h in hianyzik:
        if h in kotelezo or h == 'utómérés: %s' % BEOLVASZTO:
            print('HIÁNYZIK a kötelező fájl (bukás): %s' % h)
        else:
            print('HIÁNYZIK (még nincs a fában, nem futott): %s' % h)
    bukott = ['hiányzó kötelező fájl: %s' % t for t in kotelezo]
    for felirat, parancs in fut:
        if parancs[0] == BEOLVASZTO:
            continue
        print('== %s' % felirat, flush=True)
        if subprocess.run([sys.executable] + parancs, cwd=gyoker).returncode != 0:
            bukott.append(felirat)
    bukott += utomeresek(gyoker, [(f, p) for f, p in fut if p[0] == BEOLVASZTO])
    for b in bukott:
        print('BUKOTT: %s' % b)
    print('%d lépés futott, %d bukott, %d hiányzik' % (len(fut), len(bukott), len(hianyzik)))
    return 1 if bukott else 0


if __name__ == '__main__':
    sys.exit(main())
