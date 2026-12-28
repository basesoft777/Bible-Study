#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""felrak.py — foltok kód- vagy adatrészének felrakása a mai fára, fájlonként háromutas illesztéssel (F241-KI23.26).

    python felrak.py <fa> <kod|adat|mind> <napló.tsv> <folt> [<folt> ...]

A rész, amely közvetlenül felmegy, változatlan; ami nem, annál a folt eredeti alapját keresi meg (index-blob, git-előzmény),
és `git merge-file --diff3` fésüli össze. Ütközésnél a fájlban ütközésjel marad, és a kilépési kód 1: kézi feloldás kell.
A naplóba fájlonként egy sor kerül: folt, fájl, állapot (pontos / haromutas / kulcsolt / UTKOZIK), megjegyzés.
A `reszek` … `kiesett` függvény a 2026-12-25-i próbalap-menet `illeszt.py`-jából való.
Adatrész: `adat/*.tsv`, `konkordancia/*.tsv`, a `naplok/` táblái és a beolvasztó átemelt-napló-jegyzéke; minden más kód."""
import collections
import os
import re
import subprocess
import sys
import tempfile

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')


class Utkozes(Exception):
    pass


RX = re.compile(rb'(?ms)^<<<<<<< [^\n]*\n(.*?)^\|\|\|\|\|\|\| [^\n]*\n(.*?)^=======\r?\n(.*?)^>>>>>>> [^\n]*\n')


def g(fa, *argv, be=None, jo=(0,)):
    r = subprocess.run(['git', '-C', fa] + list(argv), input=be, capture_output=True)
    if jo is not None and r.returncode not in jo:
        raise Utkozes('git %s: %s' % (argv[0], r.stderr.decode('utf-8', 'replace')[-1500:]))
    return r


def reszek(b):
    """[(fájl, a folt e fájlra szóló része)]; a `git am` fejléce és aláírása kimarad."""
    ki = []
    if re.search(rb'(?m)^diff --git ', b):
        for r in re.split(rb'(?m)^(?=diff --git )', b)[1:]:
            ki.append((re.match(rb'diff --git a/(.*?) b/(.*)', r)[2].decode().rstrip('\r'),
                       re.sub(rb'(?s)\n-- \n[0-9][^\n]*\n\s*$', b'\n', r)))
    else:                            # `diff --git` fejléc nélküli folt (a C ág `tilto_lekerult.patch`-e ilyen)
        for r in re.split(rb'(?m)^(?=--- [^\n]*\n\+\+\+ b/[^\n]*\n@@ )', b)[1:]:
            ki.append((re.match(rb'--- [^\n]*\n\+\+\+ b/([^\t\r\n]*)', r)[1].decode(), r))
    fejek = len(re.findall(rb'(?m)^--- [^\n]*\n\+\+\+ [^\n]*\n@@ ', b))
    if not ki or fejek != sum(b'\n@@ ' in r for _, r in ki):
        raise Utkozes('a folt szerkezete nem ismert: %d fájlfejléc, %d felismert rész' % (fejek, len(ki)))
    return ki


def alkalmaz(tartalom, rel, resz):
    """A rész pontos alkalmazása egy szövegre, ideiglenes mappában. -> új tartalom vagy None."""
    with tempfile.TemporaryDirectory() as t:
        p = os.path.join(t, *rel.split('/'))
        os.makedirs(os.path.dirname(p))
        with open(p, 'wb') as f:
            f.write(tartalom)
        r = subprocess.run(['git', 'apply', '--whitespace=nowarn', '-'], input=resz, cwd=t, capture_output=True,
                           env=dict(os.environ, GIT_CEILING_DIRECTORIES=os.path.dirname(t)))
        if r.returncode or not os.path.exists(p):
            return None
        with open(p, 'rb') as f:
            return f.read()


def alapok(fa, rel, resz):
    """A fájl korábbi állapotai: a folt `index` sorának blobja, aztán az előzmény, a legújabbal kezdve."""
    m, lattam = re.search(rb'(?m)^index ([0-9a-f]{7,40})\.\.', resz), set()
    if m and g(fa, 'cat-file', '-e', m[1].decode(), jo=None).returncode == 0:
        yield 'blob ' + m[1].decode()[:9], g(fa, 'cat-file', 'blob', m[1].decode()).stdout
    # a teljes elérhető előzmény: a HEAD ősei és a megosztott objektumtár ágai
    ki = g(fa, 'log', '--all', 'HEAD', '-m', '--format=', '--raw', '--no-abbrev', '--no-renames', '--', rel).stdout.decode()
    for s in ki.split('\n'):
        for b in s.split()[2:4]:
            if s.startswith(':') and set(b) != {'0'} and b not in lattam:
                lattam.add(b)
                yield 'blob ' + b[:9], g(fa, 'cat-file', 'blob', b).stdout


def szabaly(rel, mai, alap, folt):
    """Két gépi szabály az ütköző részre; -> (szöveg, miért) vagy None. Mindkettő csak akkor lép, ha semmi nem veszhet el."""
    m, a, f = (x.splitlines(True) for x in (mai, alap, folt))
    if rel.endswith('.tsv'):         # soronként kulcsolt tábla: a két oldal más-más sort ír
        k = lambda ls: {s.split(b'\t')[0]: s for s in ls}
        km, ka, kf = k(m), k(a), k(f)
        if not (len(km), len(ka), len(kf)) == (len(m), len(a), len(f)) or not set(ka) <= set(km) & set(kf):
            return None
        vm, vf = ({x for x in y if y[x] != ka.get(x)} for y in (km, kf))
        if vm & vf:
            return None
        sor = list(kf) + [x for x in km if x not in kf]
        return b''.join(kf[x] if x in vf else km[x] for x in sor), 'soronként kulcsolva: a mai fa sorai (%s) és a folt sorai (%s) mind megmaradtak' % (
            ', '.join(sorted(x.decode() for x in vm)), ', '.join(sorted(x.decode() for x in vf)))
    if not a and m and f:
        return mai + folt, 'mindkét oldal ugyanoda szúrt be: előbb a mai fa sorai, utána a folté'
    return None


def kiesett(ki, mai, alap, uj):
    """A folt új sorai és a mai fa saját új sorai közül, ami az eredményből hiányzik (darabszámra)."""
    c = lambda b: collections.Counter(b.split(b'\n'))
    k, a = c(ki), c(alap)
    hi = []
    for nev, x in (('folt', c(uj)), ('mai fa', c(mai))):
        for s, n in (x - a).items():
            if s.strip() and k[s] < min(n, x[s]):
                hi.append('%s: %s' % (nev, s.decode('utf-8', 'replace')[:300]))
    return hi


def adat_e(rel):
    return (re.match(r'(adat|konkordancia|naplok)/.*\.tsv$', rel) is not None
            or rel == 'eszkozok/beolvaszto/atemelt_naplok.tsv')


def beszuras(elotte, mai, alap, folt):
    """Két beszúrás ugyanott, közös sor nélkül: mindkettő megmarad. Elöl az áll, amelyik az előző sor táblájához (1. oszlop) tartozik."""
    m, f = mai.splitlines(True), folt.splitlines(True)
    if alap or not m or not f or set(m) & set(f):
        return None
    elozo = elotte.rstrip(b'\n').rsplit(b'\n', 1)[-1].split(b'\t')[0]
    elol = f[0].split(b'\t')[0] == elozo != m[0].split(b'\t')[0]
    return (folt + mai if elol else mai + folt), 'két beszúrás ugyanott, mindkettő megmaradt (%d + %d sor), elöl %s' % (
        len(m), len(f), 'a folté' if elol else 'a mai fáé')


def soros_csere(mai, alap, folt):
    """A folt a részben csak sort sorra cserél, és a cserélt régi sor a mai fában pontosan egyszer, változatlanul áll: csak az a sor
    változik; a mai fa törlései megmaradnak."""
    a, f, m = (x.splitlines(True) for x in (alap, folt, mai))
    parok = [(x, y) for x, y in zip(a, f) if x != y]
    if len(a) != len(f) or not parok or any(m.count(x) != 1 or y in m for x, y in parok):
        return None
    for x, y in parok:
        m[m.index(x)] = y
    return b''.join(m), 'soros csere: a folt %d sora a mai fa változatlan sorára illik, a mai fa törlései maradnak' % len(parok)


def fesul(mai, alap, uj):
    with tempfile.TemporaryDirectory() as t:
        for n, b in (('mai', mai), ('alap', alap), ('folt', uj)):
            with open(os.path.join(t, n), 'wb') as f:
                f.write(b)
        r = subprocess.run(['git', 'merge-file', '-p', '--diff3', '-L', 'mai fa', '-L', 'alap', '-L', 'folt', 'mai', 'alap',
                            'folt'], cwd=t, capture_output=True)
    return r.stdout, r.returncode


def main():
    fa, mit, naplo, foltok = os.path.abspath(sys.argv[1]), sys.argv[2], sys.argv[3], sys.argv[4:]
    baj = 0
    for p in foltok:
        with open(p, 'rb') as f:
            b = f.read()
        for rel, resz in reszek(b):
            if mit != 'mind' and adat_e(rel) != (mit == 'adat'):
                continue
            ut = os.path.join(fa, rel)
            r = subprocess.run(['git', '-C', fa, 'apply', '--whitespace=nowarn', '-'], input=resz, capture_output=True)
            megj = ''
            if r.returncode == 0:
                allapot = 'pontos'
            elif not os.path.exists(ut) or b'\nrename ' in resz[:600] or b'\ndeleted file' in resz[:400]:
                allapot, megj = 'UTKOZIK', 'új/átnevezett/törölt fájl: ' + r.stderr.decode('utf-8', 'replace').strip()
                baj += 1
            else:
                with open(ut, 'rb') as f:
                    mai = f.read()
                for nev, alap in alapok(fa, rel, resz):
                    y = alkalmaz(alap, rel, resz)
                    if y is not None:
                        break
                else:
                    allapot, megj = 'UTKOZIK', 'nincs korábbi állapot, amelyre a folt illik'
                    y = None
                if y is None:
                    baj += 1
                else:
                    x, n = fesul(mai, alap, y)
                    kulcsolt = []
                    if n and rel.endswith('.tsv'):          # soronként kulcsolt tábla: a két oldal más-más sort ír
                        def csere(m):
                            sz = szabaly(rel, *m.groups()) or beszuras(x[:m.start()], *m.groups()) or soros_csere(*m.groups())
                            kulcsolt.append(sz[1] if sz else '')
                            return sz[0] if sz else m[0]
                        x2 = RX.sub(csere, x)
                        if all(kulcsolt):
                            x, n = x2, 0
                    with open(ut, 'wb') as f:
                        f.write(x)
                    if n:
                        allapot, megj = 'UTKOZIK', '%d hely, alap: %s' % (n, nev)
                        baj += 1
                    else:
                        hi = kiesett(x, mai, alap, y)
                        allapot = 'kulcsolt' if kulcsolt else 'haromutas'
                        megj = 'alap: %s%s%s' % (nev, ''.join(' | ' + k for k in kulcsolt),
                                                 ' | átírt sor: ' + ' // '.join(hi) if hi else '')
            sor = '\t'.join((os.path.basename(p), rel, allapot, re.sub(r'[\t\n]', ' ', megj)))
            print(sor[:600])
            with open(naplo, 'a', encoding='utf-8', newline='\n') as f:
                f.write(sor + '\n')
    return 1 if baj else 0


if __name__ == '__main__':
    sys.exit(main())
