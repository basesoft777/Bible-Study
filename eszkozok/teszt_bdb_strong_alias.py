#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
eszkozok/teszt_bdb_strong_alias.py -- N-F72a: a bdb_strong_potlas.py --alias a
BDB_strong_alias.tsv nem általa írt sorait (a bdb_aram_beemeles.py 164 arámi
sora) bájtra megőrzi. Ideiglenes mappában, másolaton dolgozik; a
konkordancia/ tábláit csak olvassa.

    python eszkozok/teszt_bdb_strong_alias.py
"""

import contextlib
import io
import os
import shutil
import sys
import tempfile
import unittest
from unittest import mock

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bdb_strong_potlas as b  # noqa: E402

ELES_ALIAS, ELES_ELVETETT = b.ALIAS, b.ELVETETT
TS = '2026-10-05'  # a mai tábla saját sorainak időbélyege
ARAM = b'bdb_aram_beemeles.py'


def olvas(ut):
    with open(ut, 'rb') as f:
        return f.read()


def sorok(bajt):
    return bajt.split(b'\n')[1:-1]


class AliasMegorzes(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.szamolt = b.alias_szetvalogat()  # a valódi számítás, egyszer

    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.tmp)
        self.alias = os.path.join(self.tmp, 'alias.tsv')
        self.elvetett = os.path.join(self.tmp, 'elvetett.tsv')
        shutil.copy(ELES_ALIAS, self.alias)
        shutil.copy(ELES_ELVETETT, self.elvetett)
        self.elotte = olvas(self.alias), olvas(self.elvetett)
        for nev, ertek in (('ALIAS', self.alias), ('ELVETETT', self.elvetett),
                           ('alias_szetvalogat', lambda: self.szamolt)):
            p = mock.patch.object(b, nev, ertek)
            p.start()
            self.addCleanup(p.stop)

    def futtat(self, ts=TS):
        with contextlib.redirect_stdout(io.StringIO()):
            b.alias(ts)

    def ir(self, bajt):
        with open(self.alias, 'wb') as f:
            f.write(bajt)
        self.elotte = bajt, self.elotte[1]

    def valtozatlan(self):
        self.assertEqual((olvas(self.alias), olvas(self.elvetett)), self.elotte)
        self.assertEqual(sorted(os.listdir(self.tmp)), ['alias.tsv', 'elvetett.tsv'], 'maradék ideiglenes fájl')

    def test_arami_sorok_bajtra_megmaradnak(self):
        regi = [s for s in sorok(self.elotte[0]) if ARAM in s]
        self.assertEqual(len(regi), 164)
        self.futtat('2026-12-24')
        uj = sorok(olvas(self.alias))
        self.assertEqual(len(uj), 460)
        self.assertEqual([s for s in uj if ARAM in s], regi)

    def test_azonos_idobelyeggel_a_tabla_bajtra_azonos(self):
        self.futtat()
        self.assertEqual(olvas(self.alias), self.elotte[0])

    def test_ketszer_futtatva_ugyanaz(self):
        self.futtat('2026-12-24')
        elso = olvas(self.alias), olvas(self.elvetett)
        self.futtat('2026-12-24')
        self.assertEqual((olvas(self.alias), olvas(self.elvetett)), elso)
        self.assertEqual(len(sorok(elso[0])), 460)

    def test_mas_eszkoz_sora_is_megmarad(self):
        """Nem csak az arámi: minden sor, amelyet nem az --alias írt, a mai sorrendben."""
        kezi = 'H9998\tH0001\tBDB1\theber\tאָב\t1.000\tmanual'.encode('utf-8')
        fej, *tobbi = self.elotte[0].split(b'\n')
        self.ir(b'\n'.join([fej, kezi] + tobbi))
        self.futtat()
        megtartott = [s for s in sorok(olvas(self.alias)) if s == kezi or ARAM in s]
        self.assertEqual(megtartott[0], kezi)
        self.assertEqual(len(megtartott), 165)

    def test_elvetett_kiesok(self):
        """A 6 kieső sor várt: a Strongnak azóta saját sora van a fő táblában."""
        self.futtat()
        regi, uj = sorok(self.elotte[1]), sorok(olvas(self.elvetett))
        self.assertEqual({s.split(b'\t')[0].decode() for s in regi if s not in uj},
                         {'H1753', 'H3367', 'H3848', 'H6433', 'H7560', 'H8065'})
        self.assertEqual([s for s in regi if s in uj], uj)
        self.assertEqual((len(regi), len(uj)), (233, 227))

    def test_utkozesnel_megall_iras_nelkul(self):
        kulcs = self.szamolt[0][0]['s']
        self.ir(self.elotte[0] + ('%s\tH0001\tBDB1\taram\tאָב\t1.000\tmanual\n' % kulcs).encode('utf-8'))
        with self.assertRaises(SystemExit) as c:
            self.futtat()
        self.assertIn(kulcs, str(c.exception.code))
        self.valtozatlan()

    def test_serult_tablanal_megall_iras_nelkul(self):
        for nev, bajt in (('más fejléc', self.elotte[0].replace(b'tabla_strong', b'mas_oszlop', 1)),
                          ('CRLF', self.elotte[0].replace(b'\n', b'\r\n')),
                          ('hiányzó záró újsor', self.elotte[0][:-1]),
                          ('rövid sor', self.elotte[0] + b'H9998\tH0001\n')):
            with self.subTest(nev):
                self.ir(bajt)
                with self.assertRaises(SystemExit):
                    self.futtat()
                self.valtozatlan()

    def test_ha_a_masodik_tabla_nem_keszul_el_egyik_sem_irodik(self):
        hibas = self.szamolt[0], [{'s': 'H0001'}]  # hiányos elvetett sor: KeyError
        with mock.patch.object(b, 'alias_szetvalogat', lambda: hibas):
            with self.assertRaises(KeyError):
                self.futtat()
        self.valtozatlan()


if __name__ == '__main__':
    unittest.main(verbosity=2)
