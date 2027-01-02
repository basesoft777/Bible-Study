"""A keszlet.py tesztje mesterséges adaton, ideiglenes mappában."""
import contextlib
import io
import os
import pathlib
import re
import sqlite3
import sys
import tempfile
import unittest

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import keszlet  # noqa: E402

# strong -> (0. állapot, 6. állapot, várt osztály)
ESETEK = {
    'H1': ('abc def', 'abc [\u2026] def', 'kieses_jel'),
    'H2': ('x \u05d0\u05d1\u05f3\u05d2 y', 'x \u05d0\u05f3\u05d1\u05d2 y',
           'rovidites_jel'),
    'H3': ('one two three', 'two one three', 'szorend'),
    'H4': ('Gn 12 x', 'Gn 13 x', 'igehely'),
    'H5': ('al-pha', 'al\u05bepha', 'kotojel'),
    'H6': ('beta gamma', 'alfa beta gamma', 'beszuras'),
    'H7': ('keep junk rest', 'keep rest', 'torles'),
    'H8': ('q \u05d3\u05d1\u05e8 q', 'q \u05e8\u05d1\u05e8 q', 'betucsere'),
    'H9': ('cat sat', 'dog sat', 'egyeb'),
}


def ir(ut, fejlec, sorok):
    """Kis TSV írása."""
    ut.parent.mkdir(parents=True, exist_ok=True)
    with open(ut, 'w', encoding='utf-8', newline='') as f:
        f.write(''.join('\t'.join(s) + '\n' for s in [fejlec] + sorok))


def beolvas(nev):
    """Egy kimeneti TSV sorai."""
    return keszlet.olvas_tsv(pathlib.Path(keszlet.KIMENET) / nev, ())


class KeszletTeszt(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.regi = (os.getcwd(), keszlet.NEV_FAJL, keszlet.BETUHIBA,
                     keszlet.hibahelyek)
        os.chdir(self.tmp.name)
        gyoker = pathlib.Path(self.tmp.name)
        alap = {k: v[0] for k, v in ESETEK.items()}
        veg = {k: v[1] for k, v in ESETEK.items()}
        alap.update(T1='m1 m2 m3 m4 m5', R1='rev old', N1='xx once yy',
                    N2='dup dup', P1='MOVE a b c d e f g h')
        veg.update(T1='n1 m2 m3 m4 n5', R1='rev old', N1='xx once yy',
                   N2='dup dup', P1='a b c d e f g h MOVE')
        for i in range(7):
            en = dict(veg if i else alap)
            if i in (1, 2):
                en['T1'] = 'n1 m2 m3 m4 m5'
            if i == 1:
                en['R1'] = 'rev new'
            # Az E1 magyar cellának a leltárban nincs eleme.
            hu = {'N2': 'dup dup', 'E1': 'uj' if i else 'regi'}
            for _, nev, oszlop in keszlet.RETEGEK:
                adat = en if oszlop == 'szoveg' else hu
                ir(gyoker / 'all' / str(i) / nev,
                   ['strong', 'sorszam', oszlop],
                   [[k, '1', v] for k, v in adat.items()])
        db = sqlite3.connect('leltar.db')
        db.execute('CREATE TABLE elem (cim, reteg, strong, sorszam, '
                   'elemszam, kezdet, hossz)')
        for reteg, cellak in (('bdb_en', alap), ('bdb_hu', {'N2': 'dup dup'})):
            for strong, szoveg in cellak.items():
                for n, m in enumerate(re.finditer(r'[^\s]+', szoveg), 1):
                    db.execute('INSERT INTO elem VALUES (?,?,?,?,?,?,?)', (
                        '%s/%s/1/%d' % (reteg, strong, n), reteg, strong, 1,
                        n, m.start(), len(m.group())))
        db.commit()
        db.close()
        keszlet.NEV_FAJL = gyoker / 'nev.tsv'
        ir(keszlet.NEV_FAJL,
           ['tetel', 'reteg', 'strong', 'sorszam', 'osztaly', 'regi', 'uj'],
           [['A', 'bdb_en', 'N1', '1', 'egyeb', 'once', 'onze'],
            ['B', 'mindketto', 'N2', '1', 'egyeb', 'dup', 'dop'],
            ['C', 'bdb_en', 'NINCS', '1', 'egyeb', 'a', 'b']])
        keszlet.BETUHIBA = 'betu.tsv'
        ir(gyoker / 'betu.tsv', ['tabla', 'kulcs', 'mai_alak', 'helyes_alak'],
           [[keszlet.T_EN, 'strong=N1|sorszam=1', 'yy', 'yz'],
            ['mas', 'strong=N1', 'a', 'b']])

    def tearDown(self):
        os.chdir(self.regi[0])
        keszlet.NEV_FAJL, keszlet.BETUHIBA, keszlet.hibahelyek = self.regi[1:]
        self.tmp.cleanup()

    def futtat(self):
        with contextlib.redirect_stdout(io.StringIO()) as ki, \
                contextlib.redirect_stderr(io.StringIO()):
            kod = keszlet.main(['--allapotok', 'all', '--leltar', 'leltar.db'])
        self.assertLessEqual(len(ki.getvalue().splitlines()), 45)
        return kod

    def test_keszlet(self):
        self.assertEqual(self.futtat(), 0)
        sorok = beolvas('keszlet.tsv')
        cella = {}
        for s in sorok:
            cella.setdefault((s['reteg'], s['strong']), []).append(s)
        for strong, (_, _, osztaly) in ESETEK.items():
            self.assertEqual([s['osztaly'] for s in cella['bdb_en', strong]],
                             [osztaly], strong)
        eleje = cella['bdb_en', 'H6'][0]
        self.assertEqual((eleje['kezdet'], eleje['hossz'], eleje['elem_tol']),
                         ('0', '0', '1'))
        self.assertEqual({s['lepes'] for s in cella['bdb_en', 'T1']},
                         {'tobb:1+3'})
        self.assertEqual(eleje['lepes'], 'bdb_pr')
        self.assertNotIn(('bdb_en', 'R1'), cella)
        par = cella['bdb_en', 'P1']
        self.assertEqual([s['osztaly'] for s in par], ['szorend'] * 2)
        self.assertEqual(par[0]['par'], par[0]['id'] + '+' + par[1]['id'])
        self.assertEqual([s['szint'] for s in cella['bdb_en', 'N1']],
                         ['elem', 'elem'])
        for reteg in ('bdb_en', 'bdb_hu'):
            s = cella[reteg, 'N2'][0]
            self.assertEqual((s['szint'], s['regi_fuggetlen']), ('cella', '1'))
        s = cella['bdb_hu', 'E1'][0]
        self.assertEqual(
            (s['szint'], s['kezdet'], s['hossz'], s['elem_tol'], s['elem_ig']),
            ('cella', '0', '4', '', ''))
        self.assertEqual([s['forras'] for s in beolvas('nem_kotott.tsv')],
                         ['C'])

    def test_ketszer_azonos(self):
        mappa = pathlib.Path(keszlet.KIMENET)
        self.assertEqual(self.futtat(), 0)
        elso = {p.name: p.read_bytes() for p in mappa.iterdir()}
        self.assertEqual(self.futtat(), 0)
        self.assertEqual(elso, {p.name: p.read_bytes()
                                for p in mappa.iterdir()})

    def test_visszaepitesi_hiba(self):
        keszlet.hibahelyek = lambda a, b: []
        self.assertEqual(self.futtat(), 1)
        self.assertFalse(pathlib.Path(keszlet.KIMENET).exists())


if __name__ == '__main__':
    unittest.main()
