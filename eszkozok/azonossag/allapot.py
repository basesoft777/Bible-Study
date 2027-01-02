#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Egy commit méréshez szükséges fájljai `git archive`-val egy sha-nevű gyorsítótár-mappába.

A mappa `<temp>/azonossag_<teljes sha>`; előbb ideiglenes mappába bont, a kész-jel után nevezi át, és csak a kész-jeles
mappát használja újra. A felhasználó fájljaiból nem töröl.

A gyorsítótár mappánként kb. 440 MB, ezért minden `gyoker()` hívás kiüríti a régit (`takarit`): a most kért és a legutóbb használt
mappákból MEGTART darab marad, a többi törlődik, ha legalább TURELMI_MP óta nem használta senki (a kész-jel mtime-ja a használat
ideje; a türelmi idő a párhuzamos méréseket védi). Törölni csak a saját, kész-jeles mappát lehet (a kész-jel tartalma a névbeli sha).
"""
import io
import os
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile
import time
import uuid

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.append(os.path.join(REPO, 'eszkozok'))   # a végére: a mért commit moduljait ne takarja el
import ideiglenes_hely  # noqa: E402

KESZ_JEL = '.azonossag_kesz'
MEGTART = 2
TURELMI_MP = 6 * 3600
_GYORSITOTAR = re.compile(r'azonossag_([0-9a-f]{40})\Z')
_TORLENDO = 'azonossag_torlendo_'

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


def _hasznalat(ut, sha):
    """A saját, kész-jeles gyorsítótár-mappa utolsó használatának ideje; None, ha a mappa nem az."""
    jel = os.path.join(ut, KESZ_JEL)
    try:
        if ideiglenes_hely.hivatkozas(ut):
            return None
        with open(jel, encoding='utf-8') as f:
            if f.read().strip() != sha:
                return None
        return os.stat(jel).st_mtime
    except (OSError, ValueError):
        return None


def takarit(megtartando, temp=None, most=None):
    """A régi gyorsítótár-mappák törlése a `temp`-ben (szabály: a modul docstringje). A `megtartando` soha nem törlődik.
    A törlés előtt átnevez: a Windows a nyitott fájlt tartó mappát nem engedi (marad), és félig törölt mappa nem látszik késznek.
    Hibát nem dob. A törölt mappák eredeti útja."""
    temp = temp or tempfile.gettempdir()
    most = time.time() if most is None else most
    try:
        nevek = os.listdir(temp)
    except OSError:
        return []
    tobbi = []
    for nev in nevek:
        ut = os.path.join(temp, nev)
        if nev.startswith(_TORLENDO):   # korábbi, félbemaradt törlés
            ideiglenes_hely.torol_fa(ut)
            continue
        m = _GYORSITOTAR.match(nev)
        if not m or os.path.normcase(ut) == os.path.normcase(megtartando):
            continue
        ido = _hasznalat(ut, m.group(1))
        if ido is not None:
            tobbi.append((ido, ut))
    torolt = []
    for ido, ut in sorted(tobbi, reverse=True)[MEGTART - 1:]:
        if most - ido < TURELMI_MP:
            continue
        cel = os.path.join(temp, _TORLENDO + uuid.uuid4().hex)
        try:
            os.rename(ut, cel)
        except OSError:
            continue
        ideiglenes_hely.torol_fa(cel)
        torolt.append(ut)
    return torolt


def gyoker(allapot):
    """A mérés gyökérmappája: 'munkafa' = a mai fa; különben a commit kivonata."""
    if allapot == 'munkafa':
        return REPO
    sha = teljes_sha(allapot)
    cel = os.path.join(tempfile.gettempdir(), 'azonossag_%s' % sha)
    if os.path.exists(os.path.join(cel, KESZ_JEL)):
        try:
            os.utime(os.path.join(cel, KESZ_JEL))
        except OSError:
            pass
        takarit(cel)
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
    takarit(cel)
    return cel
