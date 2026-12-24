"""proba.py — a KI23.5 próbamásolata: eldobható klónon a két folt, a beolvasztás és az utána futó lépések (F241).

  python naplok/BEOLVASZTAS/bdb_igehely/proba.py

A klón a `$KI235_SCRATCH/proba/klon` mappába kerül; törölni csak azt törli, amelyet ez a szkript hozott létre
(`$KI235_SCRATCH/proba/.ki235_proba` jelölőfájl). A munkafa e mappájának mai állapota átmásolódik a klónba. Az eredeti
repóba nem ír. Napló: `$KI235_SCRATCH/proba.log`; a végén az elutasított sorok okkódonként, név szerint."""
import collections
import concurrent.futures
import os
import re
import shutil
import subprocess
import sys
import time

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

from kozos import ITT, REPO, SCRATCH, TS, tsv

MAPPA = os.path.join(SCRATCH, 'proba')
KLON = os.path.join(MAPPA, 'klon')
JELOLO = os.path.join(MAPPA, '.ki235_proba')
NAPLO = os.path.join(SCRATCH, 'proba.log')
REL = 'naplok/BEOLVASZTAS/bdb_igehely'
UJ_TESZTEK = ['test_y1_mert_tanu', 'test_y3b_lsj_perseus_magaban', 'test_y3c_lsj_vak_itelet', 'test_y3d_egyenkent_atnezett',
              'test_y3e_magyar_mert_par', 'test_y4_valodi_mert_jegyzek']


def fut(nev, *args, cwd=KLON):
    t = time.time()
    r = subprocess.run(list(args), cwd=cwd, capture_output=True, text=True, encoding='utf-8')
    return nev, r.returncode, r.stdout + r.stderr, time.time() - t


def naploz(f, x):
    nev, kod, ki, t = x
    f.write('\n===== %s | kód %d | %.0f s\n%s' % (nev, kod, t, ki))
    f.flush()
    print('  %s: kód %d (%.0f s)' % (nev, kod, t))
    return kod


def klonoz():
    if os.path.exists(MAPPA):
        if not os.path.isfile(JELOLO):
            raise SystemExit('HIBA: %s létezik, de nem ez a szkript hozta létre (nincs jelölőfájl): nem törlöm' % MAPPA)
        shutil.rmtree(MAPPA)
    os.makedirs(MAPPA)
    with open(JELOLO, 'w', encoding='utf-8') as f:
        f.write('proba.py\n')
    for a in (['git', 'clone', '-q', '--shared', REPO, KLON],):
        subprocess.run(a, check=True)
    fej = subprocess.run(['git', '-C', REPO, 'rev-parse', 'HEAD'], capture_output=True, text=True, check=True).stdout.strip()
    subprocess.run(['git', '-C', KLON, 'checkout', '-q', '--detach', fej], check=True)
    shutil.rmtree(os.path.join(KLON, REL))
    shutil.copytree(os.path.join(REPO, REL), os.path.join(KLON, REL), ignore=shutil.ignore_patterns('__pycache__'))
    return fej


def okkodok(ut):
    if not os.path.exists(ut):
        return []
    return [(d.get('okkod', ''), d['kulcs'], d['regi'], d['uj']) for d in tsv(ut)]


def futtat():
    fej = klonoz()
    elut = os.path.join(MAPPA, 'elutasitott.tsv')
    csere = REL + '/csere/ki23_5.tsv'
    B = [sys.executable, '-B', 'eszkozok/beolvaszto/beolvaszt.py']
    kodok = {}
    with open(NAPLO, 'w', encoding='utf-8', newline='\n') as f:
        f.write('# KI23.5 próbamásolat | alap=%s | ts=%s\n' % (fej, TS))

        def lep(*a, **kw):
            x = fut(*a, **kw)
            kodok[x[0]] = naploz(f, x)
            return x
        for p in ('mert_tanuk', 'beolvaszt_egyenkent'):
            lep('folt ' + p, 'git', 'apply', '--whitespace=nowarn', '%s/folt/%s.patch' % (REL, p))
            if kodok['folt ' + p]:
                raise SystemExit('MEGÁLLT: a folt nem illik')
        with concurrent.futures.ThreadPoolExecutor(4) as ex:
            tesztek = [ex.submit(fut, 'teszt ' + t, sys.executable, '-B', 'eszkozok/beolvaszto/teszt_beolvaszto.py', t)
                       for t in UJ_TESZTEK]
            proba = ex.submit(fut, 'beolvaszt (próba)', *(B + ['beolvaszt', csere, '--lanc', 'bdb_igehely', '--elutasitott',
                                                                elut + '.proba']))
            for x in [proba] + tesztek:
                r = x.result()
                kodok[r[0]] = naploz(f, r)
        if kodok['beolvaszt (próba)'] == 2:
            raise SystemExit('MEGÁLLT: a beolvasztó szerkezeti hibát adott; %s' % NAPLO)
        lep('beolvaszt --ir', *(B + ['beolvaszt', csere, '--lanc', 'bdb_igehely', '--elutasitott', elut, '--ir']))
        lep('hu_illeszt', sys.executable, '-B', 'eszkozok/bdb_jelolt/hu_illeszt.py', '--ts', TS)
        lep('bdb_vers_jelentes', sys.executable, '-B', 'eszkozok/olvaso_szerver/bdb_vers_jelentes.py', '--ts', TS)
        N = 'naplok/BEOLVASZTAS/bdb_igehely/naplo.tsv'
        with concurrent.futures.ThreadPoolExecutor(2) as ex:
            for x in [ex.submit(fut, 'utomeres', *(B + ['utomeres', N])),
                      ex.submit(fut, 'utomeres --archivum-nelkul', *(B + ['utomeres', N, '--archivum-nelkul']))]:
                r = x.result()
                kodok[r[0]] = naploz(f, r)
        E = okkodok(elut)
        c = collections.Counter(re.split(':', e[0])[0] for e in E)
        ossz = ['', '===== ÖSSZEFOGLALÓ', 'lépések kilépési kódja: ' + ', '.join('%s=%d' % x for x in kodok.items()),
                'beadott sorok: %d; elutasított: %d' % (len(tsv(csere if os.path.isabs(csere) else os.path.join(KLON, csere))), len(E))]
        ossz += ['  %s: %d' % x for x in c.most_common()]
        ossz += ['    %s | %s | %s → %s' % e for e in E]
        f.write('\n'.join(ossz) + '\n')
        print('\n'.join(ossz[:40]))


if __name__ == '__main__':
    print('próbamásolat')
    futtat()
