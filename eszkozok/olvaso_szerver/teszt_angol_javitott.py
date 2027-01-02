"""Az angol BDB- és Thayer-szöveg javított olvasása (F215): javított adat -> minden fogyasztó a javítottat olvassa.

* Thayer: a `szo.thayer` blokk (a `lekerdezesek.thayer`) szövege tartalmazza a `thayer_forras_javitas` mind a 15 beszúrását
  (a nyers `thayer.teljes_szocikk` egyiket sem), és egyezik a magyar ág bemenetével (`thayer_bemenet`).
* BDB: a `hivatkozas` / `javitva` javítások (412 sor, 247 Strong) az angol szövegben (`bdb.teljes_szocikk`, a
  `BDB_teljes_unabridged.tsv`-ből) már benne vannak, a nyers JSON-szakaszokban (`bdb_szakaszok.tsv`) nincsenek: az angol ágnak
  nincs teendője, ez a teszt őrzi.

Futtatás: `python eszkozok/teszt_futtat.py --fajl teszt_angol_javitott` (a WSL-natív PARDES_DB-vel). Adatbázis nélkül kihagyódik.
"""
import os
import re
import sqlite3
import unicodedata
import sys
import unittest

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, D)
sys.path.insert(0, os.path.join(os.path.dirname(D), 'thayer_jelolt'))
sys.path.insert(0, os.path.join(os.path.dirname(D), 'bdb_jelolt'))
sys.path.insert(1, os.path.dirname(D))

import lekerdezesek as q
import teszt_bdb_nyitott_seged as NY
from teszt_olvaso_szerver import DB, VAN_DB

_NOWS = re.compile(r'\s+')


def _nows(s):
    return _NOWS.sub('', s)


class TestThayerJavitas(unittest.TestCase):
    def test_beszuras_egyszer_es_a_helyen(self):
        self.assertEqual(q.thayer_javitas('ab cd ef', [('cd', ' XY')]), 'ab cd XY ef')
        self.assertEqual(q.thayer_javitas('ab cd ef', []), 'ab cd ef')

    def test_nem_egyertelmu_elotte_hiba(self):
        with self.assertRaises(ValueError):
            q.thayer_javitas('ab ab', [('ab', 'X')])
        with self.assertRaises(ValueError):
            q.thayer_javitas('ab', [('zz', 'X')])


class TestGyakorisagHelye(unittest.TestCase):
    def test_pe_mem_javitott_szo_utan(self):
        # H6440 sz2 (F241-KI23.9): a nyers szöveg „מָּנִים_2123”, a gondozott „פָּנִים”: a szám a többes szám után áll
        helyek = q._nyers_helyek('or paneh [\u05de\u05b8\u05bc\u05e0\u05b6\u05d4], plural \u05de\u05b8\u05bc\u05e0\u05b4\u05d9\u05dd_2123 noun')
        szoveg = 'or paneh [\u05e4\u05b8\u05bc\u05e0\u05b6\u05d4], plural \u05e4\u05b8\u05bc\u05e0\u05b4\u05d9\u05dd noun'
        self.assertEqual(q._gyakorisaggal('', szoveg, '2123', helyek),
                         ('', szoveg.replace(' noun', '_2123 noun')))


@unittest.skipUnless(VAN_DB, 'nincs pardes.db')
class TestAngolAdatbazis(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.con = sqlite3.connect('file:%s?mode=ro' % DB.replace(os.sep, '/'), uri=True)

    @classmethod
    def tearDownClass(cls):
        cls.con.close()

    def test_thayer_mind_a_15_beszuras(self):
        sorok = self.con.execute("SELECT strong, javitott_alak FROM thayer_forras_javitas WHERE allapot IN ('javitva','beolvasztva')").fetchall()
        self.assertEqual(len(sorok), 15)
        for strong, alak in sorok:
            nyers = self.con.execute('SELECT teljes_szocikk FROM thayer WHERE strong=?', (strong,)).fetchone()[0]
            self.assertNotIn(alak, nyers, '%s: a nyers szöveg már tartalmazza a beszúrást' % strong)
            self.assertIn(alak, q.thayer(self.con, strong), '%s: a beszúrás nem látszik' % strong)

    def test_thayer_egyezik_a_magyar_ag_bemenetevel(self):
        """A beolvasztott beszúrás (amely a magyar ág bemenetében, a szakasztáblában áll) a javított angol szócikkben is áll. A
        szakaszok többi javítása (F241-KI23.4) a teljes, nyers szócikkben nincs benne, ezért a teljes szöveg nem vethető össze."""
        import thayer_bemenet
        n = 0
        for (strong, sorszam), alak in thayer_bemenet.beolvasztva_olvas().items():
            sor = next(x for x in thayer_bemenet.szakaszok(strong) if x['sorszam'] == int(sorszam))
            self.assertIn(_nows(alak), _nows(sor['szoveg']), '%s#%s' % (strong, sorszam))
            self.assertIn(_nows(alak), _nows(q.thayer(self.con, strong)), '%s#%s' % (strong, sorszam))
            n += 1
        self.assertEqual(n, 15)

    def test_nem_javitott_thayer_valtozatlan(self):
        javitott = {r[0] for r in self.con.execute("SELECT strong FROM thayer_forras_javitas WHERE allapot IN ('javitva','beolvasztva')")}
        for (strong, nyers) in self.con.execute('SELECT strong, teljes_szocikk FROM thayer LIMIT 400').fetchall():
            if strong not in javitott:
                self.assertEqual(q.thayer(self.con, strong), nyers)

    def test_bdb_h0026_hivatkozas(self):
        """H0026: a nyers JSON `Kt 2Sam 25:18`-at ír, a javítótábla `1Sam`-ot; az angol szöveg a javított alakot hordozza."""
        t = q.bdb_angol(self.con, 'H0026')
        self.assertIn('Kt 1Sam 25:18', t)
        self.assertNotIn('Kt 2Sam 25:18', t)

    def test_bdb_angol_a_szakasztablabol(self):
        """F241-BDB1: ha a Strongnak van sora a `bdb_szakaszok` táblában, az angol szöveg abból áll (a javítások ott vannak)."""
        import szakasz_bemenet
        for strong in ('H0001', 'H0026', 'H1004', 'H8034'):
            vart = ' '.join(x['szoveg'] for x in szakasz_bemenet.szakaszok(strong))
            kapott = q.bdb_angol(self.con, strong)
            self.assertIn('_', kapott, strong)                    # a gyakoriságszám (F241-KI23.9)
            self.assertEqual(re.sub(r'_\d+', '', kapott), vart, strong)


class TestNaplozottHivatkozasok(unittest.TestCase):
    """F241-KI23.9: a beolvasztás naplójának minden könyvhivatkozás-javítása az olvasó angol BDB-szövegében áll (adatbázis
    nélkül: a memóriában a gondozott szakasztáblából). A nyitott (visszaállított) helyen a hiányt a nyitott lista magyarázza."""

    ADAT = os.path.join(os.path.dirname(os.path.dirname(D)), 'adat', 'bdb_szakaszok.tsv')
    NAPLO = os.path.join(os.path.dirname(os.path.dirname(D)), 'naplok', 'BDB_BEOLVASZTAS_2026-12-22.tsv')
    # F241-KU28.9: a szótár 2. adagja a két nyitott helyen a szórendet javította (sef_opus_bdb-18614, -21096): a helyek nem
    # nyitottak többé, a cellában a „Leviticus” alak áll a napló „Lev” alakja helyett: {(Strong, napló-alak): a mai alak}
    KU289_MAI = {('H6133', 'Lev 25:47'): 'Leviticus 25:47', ('H7903', 'Lev 18:23,'): 'Leviticus 18:23,'}

    @staticmethod
    def _sorok(ut):
        with open(ut, encoding='utf-8', newline='') as f:
            s = [x.rstrip('\r') for x in f.read().split('\n') if x and not x.startswith('#')]
        fej = s[0].split('\t')
        return [dict(zip(fej, x.split('\t'))) for x in s[1:]]

    def test_a_javitasok_az_angol_szovegben(self):
        # a rokon nyelvi szó jelölője (F240.L8, F0.81.B6) nem könyvhivatkozás
        jav = [s for s in self._sorok(self.NAPLO) if s['hiba'] == 'hivatkozas' and s['allapot'] == 'javitva' and s['javitott_alak']
               and 'F240.L8' not in s['indok'] and 'F0.81.B6' not in s['indok']]
        strongok = sorted({s['strong'] for s in jav})
        self.assertGreater(len(strongok), 0)
        nyitott, sorok = NY.cserek('angol'), self._sorok(self.ADAT)

        def angol(valtozat):
            """{strong: olvasói angol szöveg}; `valtozat` None: a mai tábla, 0/1: a nyitott cserékkel visszaírva."""
            con = sqlite3.connect(':memory:')
            con.execute('CREATE TABLE bdb_szakaszok (strong TEXT, sorszam TEXT, jel TEXT, szoveg TEXT, gyakorisag TEXT)')
            for r in sorok:
                t = r['szoveg'] if valtozat is None else NY.javitott_valtozatok(
                    r['szoveg'], nyitott.get((r['strong'], r['sorszam']), []))[valtozat]
                con.execute('INSERT INTO bdb_szakaszok VALUES (?, ?, ?, ?, ?)',
                            (r['strong'], r['sorszam'], r['jel'], t, r['gyakorisag']))
            con.execute('CREATE INDEX ix ON bdb_szakaszok (strong)')
            ki = {st: vaz(q.bdb_angol(con, st)) for st in strongok}
            con.close()
            return ki

        def vaz(t):
            return re.sub('_\\d+|[\u0591-\u05c7\u05f3 ]', '', unicodedata.normalize('NFD', t))
        valtozatok = [angol(v) for v in (None, 0, 1)]
        self.assertEqual([(s['strong'], s['javitott_alak']) for s in jav
                          if not any(vaz(s['javitott_alak']) in v[s['strong']] for v in valtozatok)], list(self.KU289_MAI))
        # a név szerint ismert helyeken a hivatkozás ma is áll, teljes könyvnévvel
        for (strong, _javitott), mai in self.KU289_MAI.items():
            self.assertIn(vaz(mai), valtozatok[0][strong], strong)


if __name__ == '__main__':
    unittest.main()
