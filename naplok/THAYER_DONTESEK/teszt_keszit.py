#!/usr/bin/env python
"""F241-KI23.10: a `keszit.py` kis tesztje — a döntéstáblák számai, és hogy a rontott tábla az `--ellenoriz`-en bukik.

`python naplok/THAYER_DONTESEK/teszt_keszit.py`
"""
import contextlib
import io
import os
import shutil
import sys
import tempfile

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
sys.dont_write_bytecode = True

ITT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ITT)

import keszit as K  # noqa: E402

NEVEK = ('elveszett_elem.tsv', 'kotott_sorrend.tsv', 'glossza.tsv')


def test_szamok():
    el, merleg, hianyzo = K.elveszett_elem()
    assert len(el) == 151 and not hianyzo
    assert (merleg['kikövetkeztetett, megjegyzes után'], merleg['kikövetkeztetett, puszta után']) == (13, 2)
    kikov = [r for r in el if r['ok'] == 'tartalmi:elveszett_elem:kikovetkeztetett']
    assert len(kikov) == 15 and not [r for r in kikov if r['dontes'] == 'csere']
    kotott = K.kotott_sorrend()
    assert len(kotott) == 66
    assert sum('a nyers szövegre nem illeszkedik' in r['indok'] for r in kotott) == 33
    assert len(K.glossza()) == 24
    tobbszor, elotte = K.tablarend_fuggo()
    assert (len(tobbszor), len(elotte)) == (11, 13)


def _ellenoriz(mappa):
    eredeti, K.ITT = K.ITT, mappa
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            return K.main(['--ellenoriz'])
    finally:
        K.ITT = eredeti


def _ront(ut, oszlop, csere):
    """Az első adatsor `oszlop` mezőjét rontja el."""
    with open(ut, 'rb') as f:
        sorok = f.read().decode('utf-8').split('\n')
    mezok = sorok[2].split('\t')
    i = sorok[1].split('\t').index(oszlop)
    uj = csere(mezok[i])
    assert uj != mezok[i], (oszlop, mezok[i])
    mezok[i] = uj
    sorok[2] = '\t'.join(mezok)
    with open(ut, 'wb') as f:
        f.write('\n'.join(sorok).encode('utf-8'))


def test_rontott_tabla_bukik():
    def sha(p):
        i = p.index('cella_sha1=') + len('cella_sha1=')
        return p[:i] + ('0' if p[i] != '0' else '1') + p[i + 1:]

    for oszlop, csere in (('proveniencia', sha), ('dontes', lambda d: 'csere' if d != 'csere' else 'nyitott')):
        with tempfile.TemporaryDirectory() as mappa:
            for nev in NEVEK:
                shutil.copyfile(os.path.join(ITT, nev), os.path.join(mappa, nev))
            _ront(os.path.join(mappa, NEVEK[0]), oszlop, csere)
            assert _ellenoriz(mappa) == 1, oszlop


def test_ep_tabla_atmegy():
    assert _ellenoriz(ITT) == 0


if __name__ == '__main__':
    for nev, f in list(globals().items()):
        if nev.startswith('test_'):
            f()
            print('RENDBEN', nev)
