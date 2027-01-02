#!/usr/bin/env python
"""Tesztek a BDB arámi beemeléshez (F72). Futtatás: python eszkozok/teszt_bdb_aram_beemeles.py

A teszt a beemelés előtti és utáni állapotban is fut: az előtti állapotban a szárazfutás
számait és az ütközés-mentességet, az utáni állapotban a 164 + 6 új sort és a bájtazonosságot
(a régi tartalom prefixként egyezik: a `git show origin/main:<fájl>` változattal) ellenőrzi."""
import sys
import os
import shutil
import subprocess
import tempfile

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bdb_aram_beemeles as M  # noqa: E402
import bdb_strong_potlas as B  # noqa: E402

TS = '2026-10-07'
JELOLT = {'H0004', 'H3769', 'H5013'}


def olvas_bajt(path):
    with open(path, 'rb') as f:
        return f.read()


def teszt_m2_masolaton():
    """Az --m2 a táblák ideiglenes másolatán: a mai állapotban nem áll meg, valódi eltérésnél megáll
    és semmit nem ír. Az éles táblák bájtra változatlanok."""
    eles = (B.TABLA, B.ALIAS)
    elotte = [olvas_bajt(p) for p in eles]
    with tempfile.TemporaryDirectory() as mappa:
        tabla, alias = os.path.join(mappa, 'fo.tsv'), os.path.join(mappa, 'alias.tsv')
        shutil.copyfile(eles[0], tabla)
        shutil.copyfile(eles[1], alias)
        B.TABLA, B.ALIAS = tabla, alias
        try:
            M.m2(TS)
            assert olvas_bajt(tabla) == elotte[0]
            utana = olvas_bajt(alias).decode('utf-8')
            eredeti = elotte[1].decode('utf-8')
            assert M.nem_f72_sorok(utana) == M.nem_f72_sorok(eredeti)
            kulcsok = lambda s: [l.split('\t')[:6] for l in s.split('\n') if l]  # noqa: E731
            assert kulcsok(utana) == kulcsok(eredeti)
            # próbasértés: egy idegen (nem F72) sor címszava eltér az origin/main-től
            sorok = eredeti.split('\n')
            assert M.MARKER not in sorok[1]
            mezok = sorok[1].split('\t')
            mezok[4] += 'x'
            sorok[1] = '\t'.join(mezok)
            with open(alias, 'wb') as f:
                f.write('\n'.join(sorok).encode('utf-8'))
            rontott = olvas_bajt(alias)
            try:
                M.m2(TS)
            except SystemExit as e:
                assert 'origin/main' in str(e), e
            else:
                raise AssertionError('a valódi eltérésnél nem állt meg')
            assert olvas_bajt(alias) == rontott and olvas_bajt(tabla) == elotte[0]
        finally:
            B.TABLA, B.ALIAS = eles
    assert [olvas_bajt(p) for p in eles] == elotte, 'az éles tábla változott'


def main():
    fej, aramok = M.olvas(B.ALIAS)
    assert fej == B.ALIAS_FEJLEC, fej
    fo = olvas_bajt(B.TABLA)
    assert b'\r' not in fo and fo.endswith(b'\n')
    fo_kulcsok = {l.split('\t')[0] for l in fo.decode('utf-8').split('\n')[1:] if l}
    alias_kulcsok = {r[0]: r for r in aramok}
    beemelve = 'H0007' in alias_kulcsok and 'H1753' in fo_kulcsok

    if not beemelve:
        alias, potlas, kimarad, fok = M.szamol(TS)
        assert len(alias) == 164, len(alias)
        assert len(potlas) == 6, len(potlas)
        assert {s for s, _ in kimarad} == JELOLT, kimarad
        assert M.ellenoriz(alias, potlas, kimarad, fok) == []
        assert {p['s'] for p in potlas} == {'H1753', 'H3367', 'H3848', 'H6433', 'H7560', 'H8065'}
        print('szárazfutási számok rendben (164 / 6 / 3); az éles írás még nem történt')
        return

    # utáni állapot
    uj_alias = [r for r in aramok if r[3] == 'aram' and 'bdb_aram_beemeles.py' in r[6]]
    assert len(uj_alias) == 164, len(uj_alias)
    assert len(aramok) == 296 + 164, len(aramok)
    for r in uj_alias:
        assert len(r) == 7 and r[2].startswith('BDB') and r[6] and 'ellenorizve' not in r[6].lower() and 'forras=eszkozok/bdb_aram_potlas.py --duplikacio' in r[6] and 'sorveegen' not in r[6]
        assert r[1] in fo_kulcsok, r
        assert r[0] not in fo_kulcsok, r
        assert 0.8 <= float(r[5]) <= 1.0, r
    d = {r[0]: r for r in uj_alias}
    assert d['H5839'][1] == 'H5838' and d['H5839'][2] == 'BDB9760'
    assert d['H2298'][1] == 'H0259' and d['H2298'][2] == 'BDB9285'
    assert not (JELOLT & (set(alias_kulcsok) | fo_kulcsok)), 'jelölt a táblákban'
    for s in ('H1753', 'H3367', 'H3848', 'H6433', 'H7560', 'H8065'):
        assert s in fo_kulcsok
    sorok = fo.decode('utf-8').split('\n')[:-1]
    assert [l.split('\t')[0] for l in sorok[-6:]] == ['H1753', 'H3367', 'H3848', 'H6433', 'H7560', 'H8065']
    assert all(l.count('\t') == 2 for l in sorok[-6:])
    for path, rel in ((B.TABLA, 'konkordancia/BDB_teljes_unabridged.tsv'), (B.ALIAS, 'konkordancia/BDB_strong_alias.tsv')):
        regi = subprocess.run(['git', 'show', 'origin/main:' + rel], capture_output=True, cwd=B.GYOKER)
        if regi.returncode != 0:
            print('FIGYELEM: az origin/main nem érhető el, a bájtazonosság nem ellenőrizve:', rel)
            continue
        assert olvas_bajt(path).startswith(regi.stdout), 'a régi tartalom nem prefix: ' + rel
    # az elvetett tábla változatlan
    regi = subprocess.run(['git', 'show', 'origin/main:konkordancia/BDB_strong_alias_elvetett.tsv'], capture_output=True, cwd=B.GYOKER)
    if regi.returncode == 0:
        assert olvas_bajt(B.ELVETETT) == regi.stdout
    teszt_m2_masolaton()
    print('beemelés utáni állapot rendben (164 alias, 6 pótlás, prefix-azonosság, --m2 másolaton)')


if __name__ == '__main__':
    main()
    print('TESZT OK')
