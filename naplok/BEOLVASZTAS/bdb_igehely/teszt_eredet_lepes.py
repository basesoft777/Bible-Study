"""teszt_eredet_lepes.py — az eredet_lepes.py próbái kis, ideiglenes git-mintán (F241-KI23.5)."""
import contextlib
import io
import os
import subprocess
import sys
import tempfile
import unittest

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import eredet_lepes as E  # noqa: E402

FEJ = ['strong', 'sorszam', 'jel', 'szoveg', 'belso_fejek', 'eredet']
ALAP = [['H1', '1', '', 'אָב régi', '', 'nyers'], ['H1', '2', '', 'változatlan', '', 'nyers'],
        ['H2', '1', '', 'régi', '', 'javitott:maqqef'], ['H3', '1', '', 'régi', '', 'nyers']]


def tabla(sorok):
    return ('# fej\n' + '\n'.join('\t'.join(s) for s in [FEJ] + sorok) + '\n').encode('utf-8')


class Lepes(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.g = self.tmp.name
        self.git('init', '-q')
        self.ir(E.TABLA, tabla(ALAP))
        blob = self.git('hash-object', '-w', E.TABLA)
        adat = self.git('mktree', be='100644 blob %s\tbdb_szakaszok.tsv\n' % blob)
        fa = self.git('mktree', be='040000 tree %s\tadat\n' % adat)
        self.alap = self.git('-c', 'user.name=t', '-c', 'user.email=t@t', 'commit-tree', fa, '-m', 'alap')
        naplo = E.B.Naplo.uj('bdb_igehely', self.alap)
        sorok = []
        for n, (kulcs, ok) in enumerate((('strong=H1|sorszam=1', 'szorend'), ('strong=H1|sorszam=1', 'igehely+kotojel'),
                                         ('strong=H2|sorszam=1', 'szorend')), 1):
            s = {o: '' for o in E.B.NAPLO_OSZLOPOK}
            s.update(azon=E.B.azonosito('bdb_igehely', n), lanc='bdb_igehely', fajta='csere', tabla=E.TABLA, kulcs=kulcs,
                     mezo='szoveg', pozicio='0', ok=ok)
            sorok.append(s)
        self.ir(E.NAPLO, naplo.bovitve(sorok).bajtok)
        self.beirt = [list(s) for s in ALAP]
        self.beirt[0][3], self.beirt[2][3] = 'אָב új', 'új'
        self.ir(E.TABLA, tabla(self.beirt))

    def tearDown(self):
        self.tmp.cleanup()

    def git(self, *a, be=None):
        return subprocess.run(['git', '-C', self.g] + list(a), input=be, capture_output=True, text=True, encoding='utf-8',
                              check=True).stdout.strip()

    def ir(self, rel, b):
        os.makedirs(os.path.dirname(os.path.join(self.g, rel)), exist_ok=True)
        with open(os.path.join(self.g, rel), 'wb') as f:
            f.write(b)

    def olvas(self):
        with open(os.path.join(self.g, E.TABLA), 'rb') as f:
            return f.read()

    def fut(self, *a):
        with contextlib.redirect_stdout(io.StringIO()) as ki, contextlib.redirect_stderr(io.StringIO()) as hiba:
            kod = E.main([self.g, '--alap', self.alap] + list(a))
        return kod, ki.getvalue() + hiba.getvalue()

    def test_meres_nem_ir(self):
        kod, ki = self.fut()
        self.assertEqual(kod, 0, ki)
        self.assertIn('állítandó `eredet`: 1 ', ki)
        self.assertEqual(self.olvas(), tabla(self.beirt))

    def test_jo_eset_es_a_tobbi_erintetlen(self):
        kod, ki = self.fut('--ir')
        self.assertEqual(kod, 0, ki)
        vart = [list(s) for s in self.beirt]
        vart[0][5] = 'javitott:igehely,kotojel,szorend'
        self.assertEqual(self.olvas(), tabla(vart))
        self.assertIn('nem állítja): 1', ki)

    def test_idempotens(self):
        self.fut('--ir')
        egyszer = self.olvas()
        kod, ki = self.fut('--ir')
        self.assertEqual((kod, self.olvas()), (0, egyszer))
        self.assertIn('állítandó `eredet`: 0', ki)

    def test_idegen_elteresnel_megall(self):
        for sor, oszlop, ertek in ((1, 3, 'idegen'), (0, 4, 'idegen'), (0, 5, 'javitott:idegen'), (3, 5, 'javitott:x')):
            rossz = [list(s) for s in self.beirt]
            rossz[sor][oszlop] = ertek
            self.ir(E.TABLA, tabla(rossz))
            kod, ki = self.fut('--ir')
            self.assertEqual((kod, self.olvas()), (2, tabla(rossz)), ki)
        self.ir(E.TABLA, tabla(self.beirt[:-1]))
        self.assertEqual(self.fut('--ir')[0], 2)

    def test_tiltott_gyoker(self):
        for g in E.TILTOTT:
            with self.assertRaises(E.Megall):
                E.gyoker_ellenoriz(os.path.expanduser(g), False)


if __name__ == '__main__':
    unittest.main()
