"""teszt_atcsuszott.py — F241-D97: az átcsúszott utaló (üres `javitott_alak`-ú BDB-sor az `adat/szotar_hu_javitas.tsv`-ben) az
olvasóban sem angolul, sem magyarul nem látszik; a többi szakasz változatlan. Adatbázis nélkül fut (memóriabeli sqlite a TSV-kből)."""
import os
import sqlite3
import sys
import unittest

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, D)
import lekerdezesek as q  # noqa: E402

GY = os.path.dirname(os.path.dirname(D))


def tsv(rel):
    with open(os.path.join(GY, rel), encoding='utf-8') as f:
        sorok = [x.rstrip('\r\n').split('\t') for x in f if not x.startswith('#')]
    return sorok[0], sorok[1:]


class Atcsuszott(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rejtett = q.atcsuszott_szakaszok()
        strongok = {st for st, _n in cls.rejtett}
        cls.con = sqlite3.connect(':memory:')
        cls.adat = {}
        for nev, rel in (('bdb_szakaszok', 'adat/bdb_szakaszok.tsv'), ('bdb_szakasz_hu', 'adat/bdb_szakasz_hu.tsv'),
                         ('forditasok', 'adat/forditasok.tsv')):
            fej, sorok = tsv(rel)
            sorok = [x for x in sorok if x[fej.index('strong')] in strongok]
            cls.con.execute('CREATE TABLE %s (%s)' % (nev, ','.join('"%s"' % o for o in fej)))
            cls.con.executemany('INSERT INTO %s VALUES (%s)' % (nev, ','.join('?' * len(fej))), sorok)
            cls.adat[nev] = [dict(zip(fej, x)) for x in sorok]

    def test_az_ures_javitas_teljes_szakaszt_fed(self):
        fej, sorok = tsv('adat/szotar_hu_javitas.tsv')
        hu = {(r['strong'], r['sorszam']): r['szoveg_hu'] for r in self.adat['bdb_szakasz_hu']}
        ures = [r for r in (dict(zip(fej, x)) for x in sorok) if r['szotar'] == 'BDB' and not r['javitott_alak'].strip()]
        self.assertTrue(ures)
        for r in ures:
            self.assertEqual(hu[(r['strong'], r['kulcs'])].strip(), r['hibas_alak'].strip(), (r['strong'], r['kulcs']))

    def test_a_d97_szakaszai_rejtettek(self):
        self.assertLessEqual({('H8415', '10'), ('H8415', '11'), ('H6340', '7')}, self.rejtett)

    def test_angolul_es_magyarul_sem_latszik(self):
        angol = {(r['strong'], r['sorszam']): r['szoveg'] for r in self.adat['bdb_szakaszok']}
        magyar = {(r['strong'], r['sorszam']): r['szoveg_hu'] for r in self.adat['bdb_szakasz_hu']}
        for st, n in self.rejtett:
            self.assertNotIn(n, {str(r['sorszam']) for r in q.bdb_szakasz_sorok(self.con, st)})
            self.assertNotIn(n, {str(k) for k in q.bdb_szakasz_hu_sorok(self.con, st)})
            self.assertNotIn(angol[(st, n)].strip(), q.bdb_angol(self.con, st))
            self.assertNotIn(magyar[(st, n)].strip(), q.bdb_magyar(self.con, st))

    def test_a_tobbi_szakasz_megmarad(self):
        for st in {st for st, _n in self.rejtett}:
            minden = [r for r in self.adat['bdb_szakaszok'] if r['strong'] == st]
            db = sum((st, r['sorszam']) not in self.rejtett for r in minden)
            self.assertEqual(len(q.bdb_szakasz_sorok(self.con, st)), db)
            self.assertLess(db, len(minden))


if __name__ == '__main__':
    unittest.main(verbosity=2)
