#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Az adat/bdb_forras_jelolt.tsv újraelőállítása rögzített bemenetekből (F241-KI23.9, KI23.9 E szál).

A tábla útját játssza újra egy ideiglenes mappában, a lépéseket író szkriptek saját, commitban álló kódjával:
  1. beolvaszt_2.py @c89e60293: az archív javítótábla jelölt-sorai, maqqef_javit;
  2. beolvaszt_maqqef_javit.py és beolvaszt_maqqef_kezi.py @cd1ebe1f3;
  3. valodi_sorrend_proba.py @f422df773;
  4. veglegesit.py jelölt-blokkja: a döntés előtti napló + vegso_allapot.json (előző és végső).
A kész táblát és annak korábbi változatát bemenetnek nem veszi; a --cel csak a végső bájt-összevetéshez kell.
A repóba nem ír. Egyetlen repón kívüli bemenet: a Sefaria BDB-lapok mappája (--sefaria), a hash-e kiírva.

  python archivum/bdb_egyreteg/jelolt_eloallit.py [--repo .] [--sefaria MAPPA] [--allapot vegso_allapot.json]
         [--cel adat/bdb_forras_jelolt.tsv] [--ki KIMENET]
TSV: split('\\t') / '\\t'.join, csv modul nélkül.
"""
import argparse
import hashlib
import io
import json
import os
import shutil
import subprocess
import sys
import tarfile
import tempfile

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

JEL = 'adat/bdb_forras_jelolt.tsv'
EN = 'adat/bdb_szakaszok.tsv'
HU = 'adat/forditasok.tsv'
MAPPA = 'naplok/BEOLVASZTAS/bdb_pr/'
JAV = 'archivum/bdb_egyreteg/bdb_forras_javitas.tsv'
KOD = 'archivum/bdb_egyreteg'
TAHOT = 'konkordancia/TAHOT_kivonat.tsv'
KONYV = 'konkordancia/Konyv_normalizalo_tabla.tsv'
C1, C2, C3 = 'c89e60293', 'cd1ebe1f3', 'f422df773'
ELOTTE = 'cb0f8a7bb~1'          # a döntés előtti napló
ELOZO = '4a140624f'             # az előző végső állapot
BEIR_KIND = '49b52832d'         # a bdb_id forrása (szakasztábla)
SEFARIA_SOR = "SEFARIA = 'D:/pardes_tanu/bdb/api'"
# az A lépés: a beolvaszt_2.py main() „jelölttábla” blokkja, a modul saját függvényeivel
A_KOD = '''
import sys
sys.path.insert(0, 'archivum/bdb_egyreteg')
import beolvaszt_2 as B
mq = B.Maqqef()
jsor = B.olvas(sys.argv[1])
jf = jsor[2].split('\\t')
ai, fa, ja = jf.index('allapot'), jf.index('forras_alak'), jf.index('javitott_alak')
jel = []
for s in jsor[3:]:
    m = s.split('\\t')
    if s and m[ai] in ('jelolt_marad', 'valodi_mem', 'valodi_sorrend'):
        m[fa], m[ja] = mq.javit(m[fa]), mq.javit(m[ja])
        jel.append('\\t'.join(m))
src = open('archivum/bdb_egyreteg/beolvaszt_2.py', encoding='utf-8').read()
import ast
# a fejléc két megjegyzés-sora a szkript forrásából (a JEL_UT-ot író f.write listája)
fn = next(n for n in ast.parse(src).body if isinstance(n, ast.FunctionDef) and n.name == 'main')
fej = next([e.value for e in n.left.elts[:2]] for n in ast.walk(fn)
           if isinstance(n, ast.BinOp) and isinstance(n.left, ast.List) and isinstance(n.left.elts[0], ast.Constant)
           and str(n.left.elts[0].value).startswith('# JEL'))
with open('adat/bdb_forras_jelolt.tsv', 'w', encoding='utf-8', newline='\\n') as f:
    f.write('\\n'.join(fej + [jsor[2]] + jel) + '\\n')
'''


def sha(b):
    return hashlib.sha256(b).hexdigest()


def git_b(repo, ref, p):
    b = subprocess.run(['git', '-C', repo, 'show', ref + ':' + p], capture_output=True, check=True).stdout
    print('bemenet\t%s:%s\t%s' % (ref, p, sha(b)))
    return b


def git_t(repo, ref, p):
    return git_b(repo, ref, p).decode('utf-8')


def fa(repo, ref, cel, utak):
    """A ref megadott fájljai a cel mappába (git archive)."""
    b = subprocess.run(['git', '-C', repo, 'archive', ref, '--'] + utak, capture_output=True, check=True).stdout
    with tarfile.open(fileobj=io.BytesIO(b)) as t:
        t.extractall(cel)
    for d, _, fajlok in os.walk(cel):
        for f in fajlok:
            p = os.path.relpath(os.path.join(d, f), cel).replace(os.sep, '/')
            if any(p == u for u in utak) or (p.startswith(KOD + '/') and p.endswith('.py')):
                with open(os.path.join(d, f), 'rb') as h:
                    print('bemenet\t%s:%s\t%s' % (ref, p, sha(h.read())))


def sefaria_hash(mappa):
    h = hashlib.sha256()
    nevek = sorted(os.listdir(mappa))
    for n in nevek:
        with open(os.path.join(mappa, n), 'rb') as f:
            h.update(('%s\t%s\n' % (n, sha(f.read()))).encode('utf-8'))
    print('bemenet\t%s (%d fájl, név+sha256 összegzése)\t%s' % (mappa, len(nevek), h.hexdigest()))


def sefaria_atir(mappa, nev, sefaria):
    p = os.path.join(mappa, KOD, nev)
    with open(p, encoding='utf-8', newline='') as f:
        s = f.read()
    if SEFARIA_SOR not in s:
        raise SystemExit('HIBA: nincs SEFARIA-sor: ' + nev)
    with open(p, 'w', encoding='utf-8', newline='') as f:
        f.write(s.replace(SEFARIA_SOR, 'SEFARIA = %r' % sefaria))


def futtat(mappa, gitdir, args):
    env = dict(os.environ, GIT_DIR=gitdir, PYTHONHASHSEED='0', PYTHONDONTWRITEBYTECODE='1')
    r = subprocess.run([sys.executable] + args, cwd=mappa, env=env, capture_output=True)
    if r.returncode:
        sys.stderr.write(r.stdout.decode('utf-8')[-3000:] + r.stderr.decode('utf-8')[-3000:])
        raise SystemExit('HIBA: %s' % args[:2])


def olvas(p):
    with open(p, 'rb') as f:
        return f.read()


def allapot_sorok(j, regi_np, bdb_id, fej, megvan):
    """A veglegesit.py `lista` jelölt-blokkja (a `uj_j` sorai) egy vegso_allapot.json-ból."""
    vegso = {(c0, c1): l for c0, c1, l in j['vegso']}
    elo = {m['azon'] for l in vegso.values() for *_x, m in l} | {a for l in vegso.values() for *_x, m in l
                                                                 for a in m.get('osszevont', [])}
    megvan, ki = set(megvan), []
    for a, r in sorted(regi_np.items()):
        if r['tabla'] != EN or a in elo:
            continue
        st, sz = (z.split('=')[1] for z in r['kulcs'].split('|'))
        k = (st, sz, r['regi'], r['uj'])
        if k in megvan:
            continue
        megvan.add(k)
        sor = {'strong': st, 'sorszam': sz, 'bdb_id': bdb_id[(st, sz)], 'hiba': r['ok'], 'szo_sorszam': '',
               'elofordulas': '1', 'forras_alak': r['regi'], 'javitott_alak': r['uj'], 'allapot': 'jelolt_marad',
               'indok': 'nyersen áll (a szerkesztő, 2026-12-23): ' + j['ok_miert'][a],
               'proveniencia': 'scope=%s | forras=archivum/bdb_egyreteg/veglegesit.py | ts=2026-12-23' % st, 'tanu': ''}
        ki.append('\t'.join(sor[c] for c in fej))
    return ki


def adatsorok(szoveg):
    s = [x.split('\t') for x in szoveg.split('\n') if x and not x.startswith('#')]
    return s[0], [dict(zip(s[0], x)) for x in s[1:]]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', default='.')
    ap.add_argument('--sefaria', default='/home/biblialex/tanu_archivum/pardes_tanu/bdb/api')
    ap.add_argument('--allapot', help='a végső vegso_allapot.json (alap: a repó munkafájlja)')
    ap.add_argument('--cel', help='az összevetendő tábla (alap: a repó adat/ fájlja)')
    ap.add_argument('--ki', help='az előállított tábla kiírása')
    a = ap.parse_args()
    repo = os.path.abspath(a.repo)
    sefaria = os.path.abspath(a.sefaria)
    allapot = a.allapot or os.path.join(repo, MAPPA, 'vegso_allapot.json')
    gitdir = subprocess.run(['git', '-C', repo, 'rev-parse', '--absolute-git-dir'], capture_output=True,
                            check=True).stdout.decode().strip()
    print('bemenet\t%s\t%s' % (allapot, sha(olvas(allapot))))
    sefaria_hash(sefaria)
    munka = tempfile.mkdtemp(prefix='jelolt_')
    try:
        # A) a javítótábla jelölt-sorai
        am = os.path.join(munka, 'a')
        fa(repo, C1, am, [KOD, TAHOT, JAV])
        sefaria_atir(am, 'beolvaszt_2.py', sefaria)
        os.makedirs(os.path.join(am, 'adat'), exist_ok=True)
        with open(os.path.join(am, 'a_lepes.py'), 'w', encoding='utf-8') as f:
            f.write(A_KOD)
        futtat(am, gitdir, ['a_lepes.py', JAV])
        t1 = olvas(os.path.join(am, JEL))
        print('lépés\t1 javítótábla-szűrő + maqqef_javit\t%d sor\t%s' % (t1.count(b'\n'), sha(t1)))
        # B) maqqéf-utóellenőrzés és kézi tételek (bemenet: a szkript előtti commit adattáblái)
        bm = os.path.join(munka, 'b')
        fa(repo, C2 + '~1', bm, [EN, HU, TAHOT, KONYV])
        fa(repo, C2, bm, [KOD])
        sefaria_atir(bm, 'beolvaszt_maqqef_javit.py', sefaria)
        os.makedirs(os.path.join(bm, 'naplok'), exist_ok=True)
        with open(os.path.join(bm, JEL), 'wb') as f:
            f.write(t1)
        futtat(bm, gitdir, [KOD + '/beolvaszt_maqqef_javit.py', '--ir'])
        futtat(bm, gitdir, [KOD + '/beolvaszt_maqqef_kezi.py', '--ir'])
        t2 = olvas(os.path.join(bm, JEL))
        print('lépés\t2 maqqef_javit + kezi\t%d sor\t%s' % (t2.count(b'\n'), sha(t2)))
        # C) valodi_sorrend szóhatáros próba
        cm = os.path.join(munka, 'c')
        fa(repo, C3, cm, [KOD, TAHOT, KONYV])
        os.makedirs(os.path.join(cm, MAPPA), exist_ok=True)
        os.makedirs(os.path.join(cm, 'adat'), exist_ok=True)
        ki_ut = os.path.join(cm, MAPPA, 'valodi_sorrend_proba.tsv')
        if os.path.exists(ki_ut):
            os.remove(ki_ut)
        with open(os.path.join(cm, JEL), 'wb') as f:
            f.write(t2)
        futtat(cm, gitdir, [KOD + '/valodi_sorrend_proba.py', '--ir'])
        t3 = olvas(os.path.join(cm, JEL))
        print('lépés\t3 valodi_sorrend próba\t%d sor\t%s' % (t3.count(b'\n'), sha(t3)))
    finally:
        shutil.rmtree(munka, ignore_errors=True)
    # D) a végleges beírás jelölt-sorai
    szoveg = t3.decode('utf-8')
    fej, sorok = adatsorok(szoveg)
    megvan = {(x['strong'], x['sorszam'], x['forras_alak'], x['javitott_alak']) for x in sorok}
    n = git_t(repo, ELOTTE, MAPPA + 'naplo.tsv').split('\n')
    nf = n[1].split('\t')
    regi_np = {}
    for x in n[2:]:
        m = x.split('\t')
        if len(m) == len(nf):
            r = dict(zip(nf, m))
            if r['fajta'] == 'csere':
                regi_np[r['azon']] = r
    bdb_id = {(x['strong'], x['sorszam']): x['bdb_id'] for x in adatsorok(git_t(repo, BEIR_KIND, EN))[1]}
    elozo = allapot_sorok(json.loads(git_t(repo, ELOZO, MAPPA + 'vegso_allapot.json')), regi_np, bdb_id, fej, megvan)
    veg = allapot_sorok(json.loads(olvas(allapot).decode('utf-8')), regi_np, bdb_id, fej, megvan)
    # a beir() sorrendje: az előző beírás megmaradó sorai a helyükön, az újak a végén
    regiek = [x for x in elozo if x in set(veg)]
    ujak = [x for x in veg if x not in set(elozo)]
    if not szoveg.endswith('\n'):
        raise SystemExit('HIBA: hiányzó zárósortörés')
    ered = (szoveg + ''.join(x + '\n' for x in regiek + ujak)).encode('utf-8')
    print('lépés\t4 veglegesit jelölt-sorai\t+%d (előző beírásból %d, új %d)' % (len(regiek + ujak), len(regiek), len(ujak)))
    print('kimenet\t%d sor\t%s' % (ered.count(b'\n'), sha(ered)))
    if a.ki:
        with open(a.ki, 'wb') as f:
            f.write(ered)
    cel = a.cel or os.path.join(repo, JEL)
    c = olvas(cel)
    print('cél\t%s\t%d sor\t%s' % (cel, c.count(b'\n'), sha(c)))
    if c == ered:
        print('EREDMÉNY: bájtra azonos')
        return 0
    import collections
    ca, ea = collections.Counter(c.split(b'\n')), collections.Counter(ered.split(b'\n'))
    print('EREDMÉNY: ELTÉR; csak a célban %d, csak az előállítottban %d sor' % (sum((ca - ea).values()), sum((ea - ca).values())))
    return 1


if __name__ == '__main__':
    sys.exit(main())
