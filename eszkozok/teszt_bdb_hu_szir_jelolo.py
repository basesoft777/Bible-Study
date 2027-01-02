#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""teszt_bdb_hu_szir_jelolo.py — a bdb_hu_szir_jelolo.py szabálya (F0.81 B)."""
import os
import subprocess
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bdb_hu_szir_jelolo as J  # noqa: E402

SEQ = [('arab', True), ('szír', True)]
# a „szíriai” után hiányzó jelölő pótlódik, a meglévő marad
assert J.jelol('arab […] ua.; szíriai származtat', SEQ) == ('arab […] ua.; szíriai […] származtat', 1)
# a forrás üres „[]” zárójele érintetlen, a jelölő előtte áll
assert J.jelol('arab […] ua.; szíriai [] ige', SEQ) == ('arab […] ua.; szíriai […] [] ige', 1)
# összetett név (ó-szír) is nyelvnév
assert J.jelol('ó-szír , nőnemű; arab […] ua.', [('szír', True), ('arab', True)]) == ('ó-szír […], nőnemű; arab […] ua.', 1)
# az angol irodalmi cím („Arabic”) nem nyelvnév; ha a sorozat nem egyezik, nincs javítás
assert J.jelol('Epigr. Arabic 6. sz.; szíriai x', SEQ) is None
assert J.jelol('arab […] ua.', SEQ) is None
# F241-KI23.9: a mérés a gondozott angol szöveg párjaival, írás nélkül
PAROK = J.angol_parok([('H0001', '2', 'Syriac […] b'), ('H0001', '1', 'Arabic […] a')])
assert PAROK['H0001', 'teljes'] == 'Arabic […] a Syriac […] b' and PAROK['H0001', 'sz2'] == 'Syriac […] b'
FORD = ['szotar\tstrong\tjelentes_szam\tforditas_hu\tallapot', 'BDB\tH0001\tteljes\tarab x; szíriai y\tkezi',
        'BDB\tH0001\tsz2\tszíriai […] y\tkezi', 'BDB\tH0001\tsz1\ta\telavult']
assert J.meres(FORD, PAROK) == ([('H0001', 'teljes', 'arab […] x; szíriai […] y', 2)], [])
# a parancs írás nélkül elindul, az `--ir` megáll
FUT = [sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'bdb_hu_szir_jelolo.py')]
r = subprocess.run(FUT, capture_output=True, text=True, encoding='utf-8', env=dict(os.environ, PYTHONIOENCODING='utf-8'))
assert r.returncode == 0 and 'javítható sor' in r.stdout, r.stderr
r = subprocess.run(FUT + ['--ir'], capture_output=True, text=True, encoding='utf-8',
                   env=dict(os.environ, PYTHONIOENCODING='utf-8'))
assert r.returncode != 0 and 'kivezetve' in r.stderr, r.stderr
print('OK')
