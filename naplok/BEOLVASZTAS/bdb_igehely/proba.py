"""proba.py — a KI23.5 próbamásolata: eldobható klónon a foltok, a beolvasztás és az utána futó lépések (F241).

  python naplok/BEOLVASZTAS/bdb_igehely/proba.py [ALAP_GYOKER] [--megall-hu] [--eredet]

Az alap (`ALAP_GYOKER`, alapból `$KI235_SCRATCH/proba9/alap`) a mi águnk HEAD-je + a KI23.18 kódága sima merge-dzsel, egy
külön klónban. Lépések ennek friss másolatán (`…/proba9/klon`): a `tilto_lekerult`, `mert_tanuk`, `beolvaszt_egyenkent`,
`tesztek_varthato` (a beírás utáni várt értékek; igazolás: `folt/tesztek_varthato_igazolas.tsv`) folt,
`beolvaszt` (próba, majd `--ir`), `--eredet` esetén `eredet_lepes.py` (a `hu_illeszt` előtt: az a szakasztábla hash-ét
rögzíti; utána a `visszajatszas` és az `utomeres` piros, mert az `eredet` változása nincs a naplóban), `hu_illeszt.py`, a `szotar_hu_javitas` folt (előtte-utána a nem illő BDB-javítósorok száma),
`bdb_vers_jelentes.py`; utána párhuzamosan az utómérés két módja, a `visszajatszas`, a `teszt_beolvaszto.py` minden tesztje
(tesztenként külön folyamat) és az `osszevet_ki235.py`. `--megall-hu`: a `hu_illeszt.py` után megáll (a `szotar_folt.py`
bemenete).

A meglévő `klon` helyben áll vissza az alapra (új klón csak akkor készül, ha még nincs; a gép lemeze kevés), és csak a
`.ki235_proba` jelölőfájlos mappában. A munkafa e mappájának mai állapota
átmásolódik a klónba. Az eredeti repóba nem ír. Napló: `$KI235_SCRATCH/proba9.log`; a végén az elutasított sorok okkódonként,
név szerint."""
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

MEGALL_HU = '--megall-hu' in sys.argv[1:]
EREDET = '--eredet' in sys.argv[1:]
MAPPA = os.path.join(SCRATCH, 'proba9')
KLON = os.path.join(MAPPA, 'klon')
ALAP = next((os.path.abspath(a) for a in sys.argv[1:] if not a.startswith('--')), os.path.join(MAPPA, 'alap'))
JELOLO = os.path.join(MAPPA, '.ki235_proba')
NAPLO = MAPPA + '.log'
REL = 'naplok/BEOLVASZTAS/bdb_igehely'
ALAP_OSSZEVET = 'af58be493'


def fut(nev, *args, cwd=KLON):
    t = time.time()
    r = subprocess.run(list(args), cwd=cwd, capture_output=True, text=True, encoding='utf-8')
    return nev, r.returncode, r.stdout + r.stderr, time.time() - t


def klonoz():
    os.makedirs(MAPPA, exist_ok=True)
    if not os.path.isfile(JELOLO):
        raise SystemExit('HIBA: %s nem jelölőfájlos próbamappa: nem nyúlok hozzá' % MAPPA)
    if shutil.disk_usage(MAPPA).free < 4 << 30:
        raise SystemExit('MEGÁLLT: 4 GB-nál kevesebb a szabad hely')
    fej = subprocess.run(['git', '-C', ALAP, 'rev-parse', 'HEAD'], capture_output=True, text=True, check=True).stdout.strip()
    if os.path.isdir(os.path.join(KLON, '.git')):
        subprocess.run(['git', '-C', KLON, 'fetch', '-q', '--no-tags', ALAP, fej], check=True)
        subprocess.run(['git', '-C', KLON, 'checkout', '-q', '-f', '--detach', fej], check=True)
        subprocess.run(['git', '-C', KLON, 'clean', '-q', '-ffdx'], check=True)
        allapot = subprocess.run(['git', '-C', KLON, 'status', '--porcelain'], capture_output=True, text=True, check=True).stdout
        assert not allapot, allapot[:300]
    else:
        subprocess.run(['git', 'clone', '-q', '--shared', ALAP, KLON], check=True)
        subprocess.run(['git', '-C', KLON, 'checkout', '-q', '--detach', fej], check=True)
    shutil.rmtree(os.path.join(KLON, REL))
    shutil.copytree(os.path.join(REPO, REL), os.path.join(KLON, REL), ignore=shutil.ignore_patterns('__pycache__'))
    return fej


def nem_illo():
    """A BDB-javítósorok, amelyek hibás alakja nem pontosan egyszer áll a magyar szakaszban (a lapgen ennél megáll)."""
    hu = {(d['strong'], d['sorszam']): d['szoveg_hu'] for d in tsv(os.path.join(KLON, 'adat', 'bdb_szakasz_hu.tsv'))}
    return ['%s/%s „%s” (%d)' % (d['strong'], d['kulcs'], d['hibas_alak'][:40],
                                 hu.get((d['strong'], d['kulcs']), '').count(d['hibas_alak']))
            for d in tsv(os.path.join(KLON, 'adat', 'szotar_hu_javitas.tsv'))
            if d['szotar'] == 'BDB' and hu.get((d['strong'], d['kulcs']), '').count(d['hibas_alak']) != 1]


def okkodok(ut):
    if not os.path.exists(ut):
        return []
    return [(d.get('okkod', ''), d['kulcs'], d['regi'], d['uj']) for d in tsv(ut)]


def futtat():
    fej = klonoz()
    elut = os.path.join(MAPPA, 'elutasitott.tsv')
    B = [sys.executable, '-B', 'eszkozok/beolvaszto/beolvaszt.py']
    listak = [REL + '/csere/ki23_5.tsv']
    kodok, ki = {}, {}
    with open(NAPLO, 'w', encoding='utf-8', newline='\n') as f:
        f.write('# KI23.5 próbamásolat | alap=%s | ts=%s\n' % (fej, TS))

        def ir_(x):
            nev, kod, szoveg, t = x
            f.write('\n===== %s | kód %d | %.0f s\n%s' % (nev, kod, t, szoveg))
            f.flush()
            if not nev.startswith('teszt ') or kod:
                print('  %s: kód %d (%.0f s)' % (nev, kod, t), flush=True)
            kodok[nev], ki[nev] = kod, szoveg
            return kod

        def folt(p, kotelezo=True):
            if ir_(fut('folt ' + p, 'git', 'apply', '--whitespace=nowarn', '%s/folt/%s.patch' % (REL, p))) and kotelezo:
                raise SystemExit('MEGÁLLT: a folt nem illik: ' + p)
        alap_illo = nem_illo()
        for p in ['tilto_lekerult', 'mert_tanuk', 'beolvaszt_egyenkent', 'tesztek_varthato']:
            folt(p)
        if ir_(fut('beolvaszt (próba)', *(B + ['beolvaszt', listak[0], '--lanc', 'bdb_igehely', '--elutasitott',
                                               elut + '.proba']))) == 2:
            raise SystemExit('MEGÁLLT: a beolvasztó szerkezeti hibát adott; %s' % NAPLO)
        for n, lista in enumerate(listak):
            ir_(fut('beolvaszt --ir %d' % (n + 1), *(B + ['beolvaszt', lista, '--lanc', 'bdb_igehely', '--elutasitott',
                                                          '%s.%d' % (elut, n + 1), '--ir'])))
        if EREDET and ir_(fut('eredet_lepes', sys.executable, '-B', REL + '/eredet_lepes.py', KLON, '--alap', fej, '--ir')):
            raise SystemExit('MEGÁLLT: az eredet-lépés')
        ir_(fut('hu_illeszt', sys.executable, '-B', 'eszkozok/bdb_jelolt/hu_illeszt.py', '--ts', TS))
        folt_elott = nem_illo()
        if MEGALL_HU:
            print('  megállt a hu_illeszt után; nem illő javítósor: %d' % len(folt_elott))
            return
        folt('szotar_hu_javitas')
        folt_utan = nem_illo()
        ir_(fut('bdb_vers_jelentes', sys.executable, '-B', 'eszkozok/olvaso_szerver/bdb_vers_jelentes.py', '--ts', TS))
        N = REL + '/naplo.tsv'
        with open(os.path.join(KLON, 'eszkozok/beolvaszto/teszt_beolvaszto.py'), encoding='utf-8') as g:
            tesztek = re.findall(r'^def (test_\w+)\(', g.read(), re.M)
        # egy közös sor: egyszerre legfeljebb 4 folyamat (a gép memóriája)
        with concurrent.futures.ThreadPoolExecutor(4) as nagy:
            kis = nagy
            F = [nagy.submit(fut, 'utomeres', *(B + ['utomeres', N])),
                 nagy.submit(fut, 'utomeres --archivum-nelkul', *(B + ['utomeres', N, '--archivum-nelkul'])),
                 nagy.submit(fut, 'visszajatszas', *(B + ['visszajatszas', N])),
                 nagy.submit(fut, 'osszevet_ki235', sys.executable, '-B', REL + '/osszevet_ki235.py', '--alap',
                             ALAP_OSSZEVET, '--ki', os.path.join(MAPPA, 'osszevet'))]
            F += [kis.submit(fut, 'teszt ' + t, sys.executable, '-B', 'eszkozok/beolvaszto/teszt_beolvaszto.py', t)
                  for t in tesztek]
            for x in concurrent.futures.as_completed(F):
                ir_(x.result())
        E = [e for n in range(len(listak)) for e in okkodok('%s.%d' % (elut, n + 1))]
        c = collections.Counter(re.split(':', e[0])[0] for e in E)
        bukott = sorted(n for n, k in kodok.items() if n.startswith('teszt ') and k)
        ossz = ['', '===== ÖSSZEFOGLALÓ',
                'lépések kilépési kódja: ' + ', '.join('%s=%d' % x for x in kodok.items() if not x[0].startswith('teszt ')),
                'tesztek: %d, bukott: %d %s' % (len(tesztek), len(bukott), ', '.join(bukott)),
                'beadott sorok: %d; elutasított: %d' % (sum(len(tsv(os.path.join(KLON, x))) for x in listak), len(E))]
        ossz += ['  %s: %d' % x for x in c.most_common()]
        ossz += ['    %s | %s | %s → %s' % e for e in E]
        ossz += ['nem illő BDB-javítósor: alapon %d, a beírás után folt nélkül %d, a folttal %d'
                 % (len(alap_illo), len(folt_elott), len(folt_utan))]
        ossz += ['    folt nélkül: ' + x for x in folt_elott] + ['    folttal: ' + x for x in folt_utan]
        ossz += ['összevetés (alap %s):' % ALAP_OSSZEVET] + ['    ' + x for x in ki['osszevet_ki235'].strip().split('\n')]
        f.write('\n'.join(ossz) + '\n')
        print('\n'.join(ossz))


if __name__ == '__main__':
    print('próbamásolat')
    futtat()
