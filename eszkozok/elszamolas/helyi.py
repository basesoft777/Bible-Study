#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""A helyi, követetlen ítéletfájlok elszámolása (`elszamolas.py --helyi MAPPA`). A tartalom nem kerül a repóba: a
kimenetbe (naplok/ELSZAMOLAS_meres/helyi.tsv) csak a fájlnév, a darabszám és a main-en álló azonos fájl neve."""
import collections
import hashlib
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import elszamolas as E  # noqa: E402

# (névminta, profil, rang); None profil: nem ítélettábla (összefoglaló / kérdés)
SZABALY = (
    (r'_kerdes[^/]*\.md$', None, 0),
    (r'\.md$', None, 0),
    (r'SECE_betucsere_itelet', 'sece_elso', 20),
    (r'SECE_homonim_itelet', 'hom_codex', 40),
    (r'__.*\.tsv$', 'szamlalo', 19),
)


def lenyomat(ut):
    with open(ut, 'rb') as f:
        return hashlib.sha256(f.read().replace(b'\r\n', b'\n')).hexdigest()


def futtat(mappa, gyoker, jegy, prof, ctx, ki_mappa):
    repo = {}
    for f in E.git_fajlok(gyoker):
        if f.startswith('naplok/'):
            repo.setdefault(lenyomat(os.path.join(gyoker, f)), f)
    sorok_h, lista = [], []
    for nev in sorted(os.listdir(mappa)):
        ut = os.path.join(mappa, nev)
        if not os.path.isfile(ut):
            continue
        azonos = repo.get(lenyomat(ut), '')
        for minta, profil, rang in SZABALY:
            if re.search(minta, nev):
                break
        else:
            profil, rang, minta = 'ismeretlen', 0, ''
        if profil == 'ismeretlen':
            raise ValueError('a helyi fájl nem sorolható be: %s' % nev)
        s = E.sorok_egy_tablabol(os.path.abspath(ut), prof[profil], rang, ctx, gyoker) if profil else []
        lista.append((nev, len(s), 'ítélettábla' if profil else 'összefoglaló vagy kérdés', azonos))
        if not azonos:
            sorok_h += s
    mind = E.osszes_sor(gyoker, jegy, prof, ctx) + sorok_h
    E.felulirasok(mind)
    E.adat_merj(sorok_h, ctx)
    E.javitoreteg_merj(sorok_h, ctx)
    mert = E.negyreteg_meres(sorok_h, naplo=lambda m: print(m, flush=True))
    E.rangsorol(sorok_h, mert)
    E.ir_tsv(os.path.join(ki_mappa, 'helyi.tsv'),
             [['fajl', 'iteletsor', 'fajta', 'azonos_a_mainen']] + [[n, str(d), t, a] for n, d, t, a in lista])
    print('HELYI (a repóba nem kerül be a tartalom):')
    cs = collections.defaultdict(collections.Counter)
    for s in sorok_h:
        cs[os.path.basename(s.tabla)][(s.osztaly, s.alfaj)] += 1
    for n, c in sorted(cs.items()):
        print('  %s: %s' % (n, ', '.join('%s %s %d' % (o, a, k) for (o, a), k in sorted(c.items()))))
    m = sum(1 for s in sorok_h if s.osztaly == 'maradek')
    print('  helyi maradék: %d' % m)
    if m:
        raise SystemExit(1)
