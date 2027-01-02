"""kozos.py — a KI23.7 előkészítésének közös segédjei (táblaolvasás, hash, másolat). Adattáblát nem ír."""
import datetime
import hashlib
import os
import subprocess
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(os.path.dirname(ITT)))
MAPPAK = ['eszkozok', 'adat', 'konkordancia', 'lexikon', 'sablonok', 'motivumok', 'naplok/F85_macula_elvetve.tsv',
          'naplok/F85_esetlista.tsv', ':(glob)naplok/*.py', 'naplok/BEOLVASZTAS/versszam']


def tabla(gyoker, rel):
    """(fejléc, sorok listája) a `#` megjegyzéssorok nélkül; split, csv modul nélkül."""
    fej, sorok = None, []
    with open(os.path.join(gyoker, rel), encoding='utf-8', newline='') as f:
        for x in f:
            if x.startswith('#'):
                continue
            m = x.rstrip('\r\n').split('\t')
            if fej is None:
                fej = m
            else:
                sorok.append(m)
    return fej, sorok


def szotarak(gyoker, rel):
    fej, sorok = tabla(gyoker, rel)
    return [dict(zip(fej, s)) for s in sorok]


def ir(nev, scope, fej, sorok, forras):
    """Lista a mappába; első sora a proveniencia, benne a bemenetek hash-ei."""
    for s in sorok:
        for x in s:
            if '\t' in str(x) or '\n' in str(x):
                raise SystemExit('HIBA: tab vagy sortörés a mezőben: %r' % (s,))
    with open(os.path.join(ITT, nev), 'w', encoding='utf-8', newline='\n') as f:
        f.write('# proveniencia: scope=%s | forras=%s | ts=%s\n' % (scope, forras, datetime.date.today()))
        f.write('\t'.join(fej) + '\n')
        for s in sorok:
            f.write('\t'.join(str(x) for x in s) + '\n')


def fajl_hash(gyoker, rel):
    with open(os.path.join(gyoker, rel), 'rb') as f:
        return hashlib.sha256(f.read().replace(b'\r\n', b'\n')).hexdigest()


def cella_hash(szoveg):
    """A beolvasztó elavulás-őrének hash-e (eszkozok/beolvaszto/beolvaszt.py `cella_hash`)."""
    return hashlib.sha1(szoveg.encode('utf-8')).hexdigest()


def fut(parancs, cwd, **kw):
    r = subprocess.run(parancs, cwd=cwd, capture_output=True, env=dict(os.environ, PYTHONIOENCODING='utf-8'), **kw)
    if r.returncode:
        raise SystemExit('HIBA (%s):\n%s\n%s' % (' '.join(parancs), r.stdout.decode('utf-8', 'replace')[-2000:],
                                                r.stderr.decode('utf-8', 'replace')[-3000:]))
    return r.stdout


def masolat(cel, allapot):
    """Az `allapot` commit kellő fái a `cel` (üres vagy nem létező) mappába, a hosszú útvonalak miatt a repón kívül."""
    if os.path.isdir(cel) and os.listdir(cel):
        raise SystemExit('HIBA: a másolat mappája nem üres: %s' % cel)
    os.makedirs(cel, exist_ok=True)
    tar = os.path.join(cel, '_a.tar')
    fut(['git', '-c', 'core.autocrlf=false', 'archive', '-o', tar, allapot] + MAPPAK, REPO)
    fut(['tar', 'xf', '_a.tar'], cel)
    os.remove(tar)


def folt(gyoker, nev):
    with open(os.path.join(ITT, 'folt', nev), 'rb') as f:      # a Windows-os kiírás CRLF-je ne rontsa el a foltot
        be = f.read().replace(b'\r\n', b'\n')
    fut(['git', 'apply', '--whitespace=nowarn', '-'], gyoker, input=be)
