#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""teszt_bdb_hu_szir_jelolo.py — a bdb_hu_szir_jelolo.py szabálya (F0.81 B)."""
import os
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
print('OK')
