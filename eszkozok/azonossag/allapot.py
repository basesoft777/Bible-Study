#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Egy commit méréshez szükséges fájljai `git archive`-val egy sha-nevű gyorsítótár-mappába.

A mappa `<temp>/azonossag_<teljes sha>`; előbb ideiglenes mappába bont, a kész-jel után nevezi át, és csak a kész-jeles
mappát használja újra. A felhasználó fájljaiból nem töröl.
"""
import io
import os
import shutil
import subprocess
import sys
import tarfile
import tempfile

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
KESZ_JEL = '.azonossag_kesz'

_KONK = ('BDB_strong_alias', 'BDB_teljes_unabridged', 'Karoli_1908', 'Karoli_KH_MEK_konyvaliasok',
         'Karoli_versmegfeleltetes', 'Konyv_normalizalo_tabla', 'LSJ_teljes', 'OSHL_lexikalis_index', 'SECE_G_teljes',
         'SECE_H_teljes', 'Strong_szotar', 'TAGNT_kivonat', 'TAHOT_kivonat', 'Thayer_teljes')
MINTAK = (['eszkozok', 'adat/*.tsv', 'adat/kulso', 'konkordancia/TBESG.txt', 'konkordancia/TBESH.txt',
           'konkordancia/Macula_heber_*.tsv', 'lexikon/HAMART-001_TUDOMANYOS.md', 'lexikon/ISTENTISZT-001_TUDOMANYOS.md']
          + ['konkordancia/%s.tsv' % n for n in _KONK])


class AllapotHiba(Exception):
    pass


def _git(*args):
    r = subprocess.run(['git', '-C', REPO, '-c', 'core.quotepath=off'] + list(args), capture_output=True)
    if r.returncode != 0:
        raise AllapotHiba('git %s: %s' % (' '.join(args[:3]), r.stderr.decode('utf-8', 'replace').strip()))
    return r.stdout


def teljes_sha(ref):
    try:
        return _git('rev-parse', '--verify', '%s^{commit}' % ref).decode('ascii').strip()
    except AllapotHiba as e:
        raise AllapotHiba('nincs ilyen commit a repóban: %s (%s)' % (ref, e))


def gyoker(allapot):
    """A mérés gyökérmappája: 'munkafa' = a mai fa; különben a commit kivonata."""
    if allapot == 'munkafa':
        return REPO
    sha = teljes_sha(allapot)
    cel = os.path.join(tempfile.gettempdir(), 'azonossag_%s' % sha)
    if os.path.exists(os.path.join(cel, KESZ_JEL)):
        return cel
    if os.path.exists(cel):
        raise AllapotHiba('a gyorsítótár-mappa kész-jel nélkül létezik, kézzel kell eltávolítani: %s' % cel)
    import fnmatch
    fajlok = _git('ls-tree', '-r', '--name-only', sha).decode('utf-8').split('\n')
    mintak = [m for m in MINTAK
              if any(f == m or f.startswith(m + '/') or fnmatch.fnmatchcase(f, m) for f in fajlok)]
    tmp = tempfile.mkdtemp(prefix='azonossag_bont_')
    try:
        tar = _git('archive', '--format=tar', sha, '--', *mintak)
        with tarfile.open(fileobj=io.BytesIO(tar)) as t:
            t.extractall(tmp, filter='data')
        with open(os.path.join(tmp, KESZ_JEL), 'w', encoding='utf-8') as f:
            f.write(sha + '\n')
        try:
            os.rename(tmp, cel)
        except OSError:
            if not os.path.exists(os.path.join(cel, KESZ_JEL)):
                raise
    finally:
        if os.path.isdir(tmp):
            shutil.rmtree(tmp, ignore_errors=True)
    return cel
