#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
helyorzo_atiras.py -- F244: a mar kiosztott helyorzo gepi atirasa az agon.

A szamkiosztas (eszkozok/szamkiosztas.py) a main-en a helyorzo -> vegleges szam part az
`adat/szamkiosztas_naplo.tsv` tablaba is irja. Aki egy kesobb vagott agrol vagy atadobol a mar kiosztott
helyorzora hivatkozik (DT-F..., N-F..., D-F...), az E26-nal buknia kellene; ez az eszkoz a hivatkozast
a veglegesre irja at, es jelenti, mit irt at.

Mit ir at: az `alap..fej` diff HOZZAADOTT soraiban a helyorzot, ha
  - a tablaban pontosan EGY vegleges szam all hozza (a nev ujrahasznalt, tobb szamu helyorzot -- DT-F0a, DT-F141a --
    nem talalgatunk: jelenti a jeloltjeit, nem ir at);
  - az agon (a fejben) es a `--tabla-ref` fan (a main ki nem osztott fajljaiban) nincs definicios sora (az uj, ujrahasznalt
    nev nem a regi szamot jelenti; a tobbi nyitott PR definiciojat ez az eszkoz nem latja: azt az E26 fogja);
  - a sor nem `szamkiosztas-kihagy` jelolesu, a fajl .md/.tsv, es nem kizart (mint a szamkiosztasnal).
Csak a hozzaadott sorokat irja at (a munkafaban az azonos szovegu sorokat): a main mar kiosztott tartalmat nem erinti.

Kilepesi kod (push_elott lepes): 0 = nincs mit atirni; 1 = volt atirando hivatkozas (a munkafaban atirva vagy
mar atirva, de az `alap..fej` commitokban meg a helyorzo all: commitolni kell, utana ujra futtatni).

CLI:
    python eszkozok/helyorzo_atiras.py --proba [--alap origin/main] [--fej HEAD]
    python eszkozok/helyorzo_atiras.py --ir    [--alap origin/main] [--fej HEAD]
A tabla forrasa: a munkafa tablaja es -- ha van -- az `--tabla-ref` (alapertelmezes: origin/main) tablaja egyesitve.
"""

import argparse
import os
import re
import subprocess
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import szamkiosztas as SK  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Mint az E26 (`szabalyok.py`): a `dontesek/uj/` es `nyitott/uj/` hozzaadott sorai is szamitanak (ott is bukik az E26),
# a `beerkezo/` nem.
_KIZART_MAPPA = tuple(m for m in SK.KIZART_MAPPA if m not in (SK.DN.DONTES_MAPPA + '/', SK.DN.NYITOTT_MAPPA + '/')) + ('beerkezo/',)
_HUNK = re.compile(r'^@@ -\d+(?:,\d+)? \+(\d+)(?:,\d+)? @@')


def _git(gyoker, *argv):
    try:
        return subprocess.check_output(['git'] + list(argv), cwd=gyoker,
                                       stderr=subprocess.DEVNULL).decode('utf-8', errors='replace')
    except (subprocess.CalledProcessError, OSError):
        return None


def _tabla_szovegbol(szoveg):
    ki = []
    for sor in (szoveg or '').splitlines()[1:]:
        r = sor.split('\t')
        if len(r) == 4 and r[0] and r[1]:
            ki.append((r[0], r[1]))
    return ki


def tabla(gyoker=ROOT, tabla_ref=None):
    """{helyorzo: [vegleges, ...]} (sorrendben, egyedi): a munkafa tablaja es a tabla_ref-beli tabla egyesitve."""
    parok = [(h, v) for h, v, _d, _f in SK.naplo_sorok(gyoker)]
    if tabla_ref:
        parok += _tabla_szovegbol(_git(gyoker, 'show', '%s:%s' % (tabla_ref, SK.NAPLO_FAJL)))
    ki = {}
    for h, v in parok:
        if v not in ki.setdefault(h, []):
            ki[h].append(v)
    return ki


def definiciok(gyoker, ref):
    """A ref fajan definialt helyorzok halmaza (DONTESEK.md, NYITOTT_FELADATOK.md, FELADATOK.md, dontesek/uj, nyitott/uj)."""
    szovegek = []
    for kulcs, relut in SK.FAJL.items():
        szovegek.append((kulcs, _git(gyoker, 'show', '%s:%s' % (ref, relut)) or ''))
    for kulcs, mappa in (('DT', 'dontesek/uj'), ('N', 'nyitott/uj')):
        nevek = (_git(gyoker, 'ls-tree', '-r', '--name-only', ref, '--', mappa) or '').split('\n')
        for n in nevek:
            n = n.strip()
            if n.endswith('.md'):
                szovegek.append((kulcs, _git(gyoker, 'show', '%s:%s' % (ref, n)) or ''))
    ki = set()
    for kulcs, szoveg in szovegek:
        for sor in szoveg.splitlines():
            m = SK._DEF[kulcs].match(sor)
            if m:
                ki.add(m.group(1))
    return ki


def hozzaadott_sorok(gyoker, alap, fej):
    """{fajl: [sorszoveg, ...]} az alap..fej diff hozzaadott soraibol (.md/.tsv, a szamkiosztas kizartjai nelkul).
    F205 TV1.1: az a TSV-sor, amely a torolt parjatol csak a sorvegi tabulatorokban ter el (oszlopbovites ures mezovel),
    a main regi tartalma, nem hozzaadott sor."""
    kimenet = _git(gyoker, 'diff', '--unified=0', '%s..%s' % (alap, fej), '--', '*.md', '*.tsv') or ''
    ki, torolt, fajl = {}, {}, None
    for sor in kimenet.splitlines():
        if sor.startswith('diff --git'):
            m = re.search(r' b/(\S+)$', sor)
            fajl = m.group(1) if m else None
            if fajl and (fajl in SK.KIZART or fajl.startswith(_KIZART_MAPPA) or SK.beolvasztas_adata(fajl)):
                fajl = None
            continue
        if fajl and fajl.endswith('.tsv') and sor.startswith('-') and not sor.startswith('---'):
            torolt.setdefault(fajl, set()).add(sor[1:].rstrip('\t'))
            continue
        if fajl is None or not sor.startswith('+') or sor.startswith('+++'):
            continue
        if SK.KIHAGY_JELOLES in sor:
            continue
        ki.setdefault(fajl, []).append(sor[1:])
    for fajl, regi in torolt.items():
        if fajl in ki:
            ki[fajl] = [s for s in ki[fajl] if s.rstrip('\t') not in regi]
    return {f: s for f, s in ki.items() if s}


def terv(gyoker, alap, fej, tabla_ref=None):
    """Visszaad: (csere {helyorzo: vegleges}, ketertelmu {helyorzo: [vegleges...]}, sorok {fajl: [sor...]}).
    `sorok`: az atirando hivatkozast tartalmazo hozzaadott sorok."""
    t = tabla(gyoker, tabla_ref)
    sajat = definiciok(gyoker, fej)
    if tabla_ref:
        # a main hegyen (meg ki nem osztott fajlban) vagy ujra definialt nev mar nem a regi dontest jelenti: nem irjuk at
        sajat |= definiciok(gyoker, tabla_ref)
    csere, ketertelmu, sorok = {}, {}, {}
    for fajl, lista in hozzaadott_sorok(gyoker, alap, fej).items():
        for sor in lista:
            talalt = False
            for m in SK._HELYORZO_BARMELY.finditer(sor):
                h = m.group(0)
                if h in sajat or h not in t:
                    continue
                if len(t[h]) == 1:
                    csere[h] = t[h][0]
                    talalt = True
                else:
                    ketertelmu[h] = t[h]
            if talalt:
                sorok.setdefault(fajl, []).append(sor)
    return csere, ketertelmu, sorok


def atir(gyoker, csere, sorok, ir):
    """A munkafaban az `sorok` szovegu sorokban a csere. Visszaad: {fajl: atirt_sor_db} (ir hamis: csak szamol)."""
    eredmeny = {}
    for fajl, lista in sorok.items():
        ut = os.path.join(gyoker, *fajl.split('/'))
        if not os.path.exists(ut):
            continue
        with open(ut, 'rb') as f:
            regi = f.read().decode('utf-8')
        cel = set(lista)
        db, ki = 0, []
        for sor in regi.splitlines(keepends=True):
            torzs = sor.rstrip('\r\n')
            if torzs in cel:
                uj, n = SK._csere_szoveg(torzs, csere)
                if n:
                    db += 1
                    sor = uj + sor[len(torzs):]
            ki.append(sor)
        if db:
            eredmeny[fajl] = db
            if ir:
                with open(ut, 'wb') as f:
                    f.write(''.join(ki).encode('utf-8'))
    return eredmeny


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[1])
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument('--proba', action='store_true', help='csak kiirja, mit irna at')
    g.add_argument('--ir', action='store_true', help='atirja a munkafaban')
    ap.add_argument('--alap', default='origin/main')
    ap.add_argument('--fej', default='HEAD')
    ap.add_argument('--tabla-ref', default='origin/main', help='a tabla masodik forrasa (ures: csak a munkafa)')
    ap.add_argument('--gyoker', default=ROOT)
    a = ap.parse_args()

    csere, ketertelmu, sorok = terv(a.gyoker, a.alap, a.fej, a.tabla_ref or None)
    for h, lista in sorted(ketertelmu.items()):
        print('FIGYELEM: a(z) %s helyorzo tobb szamot kapott (%s): nem irom at, a hivatkozas jelentese nem dontheto el.'
              % (h, ', '.join(lista)))
    if not csere:
        print('Nincs atirando, mar kiosztott helyorzo-hivatkozas.')
        return 0
    eredmeny = atir(a.gyoker, csere, sorok, ir=a.ir)
    print('%s %d helyorzo:' % ('Atirna' if a.proba else 'Atirva', len(csere)))
    for h, v in sorted(csere.items()):
        print('  %s → %s' % (h, v))
    for f, db in sorted(eredmeny.items()):
        print('  %s (%d sor)' % (f, db))
    if a.proba:
        print('HIBA: mar kiosztott helyorzora hivatkozik az ag. Javitas: python eszkozok/helyorzo_atiras.py --ir, majd commit.')
    elif eredmeny:
        print('HIBA: a munkafaban atirva; commitold az atirast, majd futtasd ujra a push elotti kaput.')
    else:
        print('HIBA: a commitolt valtozasban meg a helyorzo all (a munkafaban mar atirva): commitold az atirast.')
    return 1


if __name__ == '__main__':
    sys.exit(main())
