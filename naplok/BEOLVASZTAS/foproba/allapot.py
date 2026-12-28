#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""allapot.py — lépésenkénti lenyomat a főpróba tábláiról, a futás napjától és commitjától függetlenül (F241-KI23.26).

    python naplok/BEOLVASZTAS/foproba/allapot.py --lepes <lépés> [--gyoker .] [--commit REF]     a fa (vagy commit) mérése és összevetése
    python …/allapot.py --lepes <lépés> --commit REF --ir                                        a sorok felvétele a VART_ALLAPOT.tsv-be

A lenyomat a tábla `#` kezdetű sorai és a `ts=ÉÉÉÉ-HH-NN` dátumok nélkül készül (sha1): ugyanaz a lista más napon is ugyanazt adja.
Összevetésnél eltérő tábla: kilépési kód 1. A Károli-háló és a #1355 kilenc táblája (KI16.7), és a TEREMT-lista másolata (a
generátor bemenete) az `okok` lépésig a gyűjtőágé (99f624faf): egyik korábbi lépés sem írja."""
import argparse
import hashlib
import os
import re
import subprocess
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
ITT = os.path.dirname(os.path.abspath(__file__))
LISTA = os.path.join(ITT, 'VART_ALLAPOT.tsv')
TABLAK = ('konkordancia/LSJ_teljes.tsv', 'adat/lsj_forras_javitas.tsv', 'adat/kulso/lxx_bridge.tsv', 'konkordancia/Karoli_kereszthivatkozasok.tsv',
          'konkordancia/Karoli_versmegfeleltetes.tsv', 'konkordancia/Karoli_versmegfeleltetes_javitas.tsv', 'adat/forditasok.tsv',
          'adat/thayer_szakaszok.tsv', 'adat/thayer_vers_jelentes.tsv', 'adat/bdb_szakaszok.tsv', 'adat/bdb_szakasz_hu.tsv',
          'adat/bdb_vers_jelentes.tsv', 'adat/szotar_hu_javitas.tsv', 'adat/javitosor_ok.tsv', 'adat/szotar_szakasz_cimke.tsv',
          'adat/lapgen_sablonok.tsv', 'naplok/BEOLVASZTAS/bdb_pr/nyitott_rafe.tsv', 'naplok/BEOLVASZTAS/bdb_pr/jel_kivetelek.tsv',
          'adat/jeloltek.tsv', 'adat/elutasitasi_okok.tsv', 'adat/olvasoi_indoklasok.tsv', 'adat/olvasoi_nevtabla.tsv',
          'adat/nyilt_kodkonyv.tsv', 'naplok/F123_teljesseg_HAMART-001_blokkok.tsv', 'naplok/F123_teljesseg_ALVIL-001_blokkok.tsv',
          'naplok/F239_U1_TEREMT-001_teljesseg_blokkok.tsv', 'naplok/F123_teljesseg_TEREMT-001_blokkok.tsv',
          'naplok/F123_teljesseg_ISTENTISZT-001_blokkok.tsv')


def meres(gy, commit):
    for rel in TABLAK:
        if commit:
            b = subprocess.run(['git', '-C', gy, 'show', '%s:%s' % (commit, rel)], capture_output=True, check=True).stdout
        else:
            with open(os.path.join(gy, *rel.split('/')), 'rb') as f:
                b = f.read()
        sorok = [x for x in b.replace(b'\r\n', b'\n').split(b'\n') if x and not x.startswith(b'#')]
        yield rel, str(len(sorok) - 1), hashlib.sha1(re.sub(rb'ts=\d{4}-\d\d-\d\d', b'ts=', b'\n'.join(sorok))).hexdigest()


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--lepes', required=True)
    ap.add_argument('--gyoker', default='.')
    ap.add_argument('--commit')
    ap.add_argument('--ir', action='store_true')
    a = ap.parse_args()
    regi = []
    if os.path.exists(LISTA):
        with open(LISTA, encoding='utf-8') as f:
            regi = [x.split('\t') for x in f.read().split('\n') if x and not x.startswith('#')][1:]
    uj = [(a.lepes,) + x for x in meres(a.gyoker, a.commit)]
    if a.ir:
        sorok = [x for x in regi if x[0] != a.lepes] + [list(x) for x in uj]
        with open(LISTA, 'w', encoding='utf-8', newline='\n') as f:
            f.write('# A táblák lenyomata a száraz futás lépései után (`#` sorok és ts= dátumok nélkül) | GENERÁLT: naplok/BEOLVASZTAS/foproba/allapot.py\n'
                    '# proveniencia: scope=eldobható klón, 99f624faf + szaraz_futas.sh | forras=KODSOR.tsv commitjai | ts=2026-12-27\n'
                    'lepes\ttabla\tsor\tsha1\n' + ''.join('\t'.join(x) + '\n' for x in sorok))
        return 0
    vart = {x[1]: tuple(x[2:4]) for x in regi if x[0] == a.lepes}
    if not vart:
        sys.exit('nincs várt állapot ehhez a lépéshez: %s' % a.lepes)
    rossz = [(r, vart.get(r), (n, h)) for _l, r, n, h in uj if vart.get(r) != (n, h)]
    for r, v, m in rossz:
        print('ELTÉR %s: várt %s sor %s, mért %s sor %s' % (r, v[0] if v else '-', (v[1] if v else '-')[:12], m[0], m[1][:12]))
    print('%s: %d tábla, eltérő %d' % (a.lepes, len(uj), len(rossz)))
    return 1 if rossz else 0


if __name__ == '__main__':
    sys.exit(main())
