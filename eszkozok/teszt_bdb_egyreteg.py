"""teszt_bdb_egyreteg.py — a BDB egyrétegű adata (F241-BDB1): a javítások a gondozott táblában, javítóréteg nincs.

Futtatás: python eszkozok/teszt_bdb_egyreteg.py
"""
import collections
import os
import re
import sqlite3
import sys
import unicodedata
import unittest

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
GYOKER = os.path.dirname(ITT)
for _p in (ITT, os.path.join(ITT, 'bdb_jelolt'), os.path.join(ITT, 'olvaso_szerver')):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import bont  # noqa: E402
import hibaok_szamlalo as HS  # noqa: E402
import lekerdezesek as Q  # noqa: E402
import szakasz_bemenet as SB  # noqa: E402
import teszt_bdb_nyitott_seged as NY  # noqa: E402


def nfd(s):
    return unicodedata.normalize('NFD', s)


def _sorok(rel):
    with open(os.path.join(GYOKER, 'adat', rel), encoding='utf-8', newline='') as f:
        s = [x.rstrip('\r') for x in f.read().split('\n') if x and not x.startswith('#')]
    fej = s[0].split('\t')
    return [dict(zip(fej, x.split('\t'))) for x in s[1:]]


class Adat(unittest.TestCase):
    """Az egykor megjelenítéskor illesztett javított olvasói alakok a beírt adaton."""

    @classmethod
    def setUpClass(cls):
        cls.sz = collections.defaultdict(dict)
        for r in _sorok('bdb_szakaszok.tsv'):
            cls.sz[r['strong']][r['sorszam']] = nfd(' '.join(y for y in (r['jel'], r['szoveg']) if y))
        cls.hu = collections.defaultdict(dict)
        for r in _sorok('forditasok.tsv'):
            if r['szotar'] == 'BDB':
                cls.hu[r['strong']][r['jelentes_szam']] = nfd(r['forditas_hu'])

    def _van(self, tabla, strong, alak):
        """A javított alak a Strong valamelyik szövegében; a nyitott (visszaállított) helyen a `mai_alak`-kal."""
        lista = [d for (st, _n), v in NY.cserek('angol' if tabla is self.sz else 'magyar').items() if st == strong for d in v]
        alakok = {nfd(alak), nfd(NY.mai_alakban(alak, lista))}
        self.assertTrue(any(a in t for a in alakok for t in tabla[strong].values()), '%s: %s' % (strong, alak))

    def test_h8034_hivatkozas_a_szakaszban_a_bemenetben_es_a_magyarban(self):
        t = self.sz['H8034']['7']
        self.assertIn('26:25', t)
        self.assertNotIn('26:35', t)
        x = next(x for x in SB.szakaszok('H8034') if x['sorszam'] == 7)
        self.assertIn('26:25', x['szoveg'])
        self.assertNotIn('26:35', x['szoveg'])
        hu = self.hu['H8034'].get('sz7') or self.hu['H8034']['teljes']
        self.assertIn('26:25', hu)
        self.assertNotIn('26:35', hu)

    def test_nincs_torz_atiras_es_a_magyar_seol(self):
        for tabla in (self.sz, self.hu):
            self.assertEqual([st for st, v in tabla.items() for t in v.values() if 'Sh®' in t], [])
        self.assertTrue(any(nfd('Seól') in t for v in self.hu.values() for t in v.values()))
        self.assertTrue(any(nfd('Sheʾôl') in t for v in self.sz.values() for t in v.values()))

    def test_heber_alakok(self):
        self._van(self.sz, 'H0127', 'אֶת־פִּיהָ')                  # pe/mem + maqqéf (4Móz 16:30)
        self._van(self.hu, 'H0127', 'אֶת־פִּיהָ')
        self._van(self.sz, 'H0127', 'פְּנֵי הָא׳')
        self._van(self.sz, 'H4480', 'מִפֶּה אֶל־פֶּה')              # Ezsd 9:11 (TAHOT: nincs maqqéf a מִפֶּה után)
        self._van(self.sz, 'H1245', 'דבר י׳ Amos 8:12')

    def test_ket_kezi_sorrend(self):
        self._van(self.sz, 'H2638', 'אָדָם ח׳־לֵב')
        self._van(self.sz, 'H3801', 'כּ׳־בַּד קֹדֶשׁ')

    def test_h7121_zarojel(self):
        self._van(self.hu, 'H7121', 'felolvastatni (vö. Qal 4)')

    def test_maqqef_helyen_allo_alef_nincs(self):
        db, _lap, peldak = HS.szamol_bdb_maqqef_alef()
        self.assertEqual((db, peldak), (0, []))


class NincsJavitoreteg(unittest.TestCase):
    KIVETEL = (
        'folt_kapu.py',                                                # a megszűnt táblák sorkulcs-listája (folt-őr)
        os.path.join('thayer_jelolt', 'forras_javit.py'),              # csak a docstring mintaként nevezi meg
        # F241-KI23.9: az alábbiak a BDB egyréteg kódfeladatában nem írható mappák (külön feladat igazítja őket):
        os.path.join('beolvaszto', 'teszt_beolvaszto.py'),             # a beolvasztás próbája a törölt táblát is megnevezi
        os.path.join('ki16_szamlalo', 'adat.py'),                      # L11-SORREND forrása még a törölt tábla
        os.path.join('adatmero', 'adatmero.py'),                       # L11 / L12 mérő bemenete
        os.path.join('adatmero', 'teszt_adatmero.py'),
        os.path.join('minoseg', 'minoseg.py'),                         # a törölt tábla sorkulcsa a diff-őrben
        os.path.join('minoseg', 'teszt_minoseg.py'),
    )

    def _fajlok(self):
        for d, _dirs, nevek in os.walk(ITT):
            for n in nevek:
                if n.endswith('.py'):
                    ut = os.path.join(d, n)
                    yield os.path.relpath(ut, ITT), ut

    def test_javitotablara_nem_hivatkozik_elo_kod(self):
        szo = 'bdb_forras' + '_javitas'
        talalt = []
        for rel, ut in self._fajlok():
            if rel in self.KIVETEL:
                continue
            with open(ut, encoding='utf-8') as f:
                if szo in f.read():
                    talalt.append(rel)
        self.assertEqual(talalt, [])

    def test_az_eredet_mezot_csak_a_vers_jelentes_olvassa(self):
        rx = re.compile(r"""[\w\])]\[\s*['"]eredet['"]\s*\]\s*(?!=[^=])|get\(\s*['"]eredet['"]""")
        # a `lapgen/bemenet/nyelv.py` `eredet` mezője szófejtés (más tábla), a `glossza_api_koteg.py`-é a futás eredete
        mas_tabla = (os.path.join('lapgen', 'bemenet', 'nyelv.py'), 'glossza_api_koteg.py')
        talalt = []
        for rel, ut in self._fajlok():
            if rel.startswith('thayer_jelolt') or os.path.basename(rel).startswith(('teszt_', 'test_')) or rel in mas_tabla:
                continue
            with open(ut, encoding='utf-8') as f:
                if rx.search(f.read()):
                    talalt.append(rel)
        self.assertEqual(talalt, [os.path.join('olvaso_szerver', 'bdb_vers_jelentes.py')])


class Egyesit(unittest.TestCase):
    """A `bont.py --import` háromutas egyesítése (kulcs: strong + sorszam)."""

    @staticmethod
    def _s(n, szoveg, **kw):
        return dict({'strong': 'H0001', 'sorszam': str(n), 'szoveg': szoveg}, **kw)

    def test_a_harom_ag(self):
        sajat = [self._s(1, 'a', eredet='nyers'), self._s(2, 'b javitott', eredet='javitott:x'),
                 self._s(3, 'c javitott', eredet='javitott:y')]
        regi = [self._s(1, 'a'), self._s(2, 'b'), self._s(3, 'c')]
        uj = [self._s(1, 'a uj'), self._s(2, 'b'), self._s(3, 'c javitott')]
        ki, stat = bont.egyesit(sajat, regi, uj)
        self.assertEqual([(x['szoveg'], x['eredet']) for x in ki],
                         [('a uj', 'nyers'), ('b javitott', 'javitott:x'), ('c javitott', 'javitott:y')])
        self.assertEqual(stat['uj_nyers'], 1)

    def test_utkozesnel_megall(self):
        with self.assertRaises(bont.Utkozes) as h:
            bont.egyesit([self._s(1, 'mienk', eredet='javitott:x')], [self._s(1, 'regi')], [self._s(1, 'uj')])
        self.assertEqual(h.exception.lista[0][:2], ('H0001', '1'))

    def test_kezi_utvonal_nem_vesz_el_csendben(self):
        for mezo in ('utvonal', 'belso_fejek'):
            sajat = [self._s(1, 'a', eredet='javitott:x', **{mezo: 'kezi'})]
            regi = [self._s(1, 'a', **{mezo: 'gepi'})]
            for uj in ([self._s(1, 'a uj', **{mezo: 'gepi'})], []):
                with self.assertRaises(bont.Utkozes) as h:
                    bont.egyesit(sajat, regi, uj)
                self.assertIn(mezo, h.exception.lista[0][2])
            # az új bontás ugyanazt hozza: nincs veszteség
            ki, _stat = bont.egyesit(sajat, regi, [self._s(1, 'a uj', **{mezo: 'kezi'})])
            self.assertEqual(ki[0][mezo], 'kezi')

    def test_duplikalt_kulcs_hangos(self):
        jo, ketto = [self._s(1, 'a', eredet='nyers')], [self._s(1, 'a', eredet='nyers'), self._s(1, 'b', eredet='nyers')]
        for sajat, regi, uj in ((ketto, jo, jo), (jo, ketto, jo), (jo, jo, ketto)):
            with self.assertRaises(bont.Utkozes) as h:
                bont.egyesit(sajat, regi, uj)
            self.assertIn('duplikált kulcs', h.exception.lista[0][2])

    def test_a_gondozott_tabla_nem_irhato_felul(self):
        self.assertTrue(bont.gondozott_e(bont.KI_UT))


class BdbAngol(unittest.TestCase):
    def test_a_szakasztabla_elsobbsege(self):
        con = sqlite3.connect(':memory:')
        con.execute('CREATE TABLE bdb (strong TEXT, teljes_szocikk TEXT)')
        con.execute('CREATE TABLE bdb_szakaszok (strong TEXT, sorszam TEXT, jel TEXT, szoveg TEXT)')
        con.executemany('INSERT INTO bdb VALUES (?, ?)', [('H1', 'nyers'), ('H2', 'nyers ketto')])
        con.executemany('INSERT INTO bdb_szakaszok VALUES (?, ?, ?, ?)',
                        [('H1', '10', '', 'harom'), ('H1', '2', '1', 'ketto'), ('H1', '1', '', 'egy')])
        self.assertEqual(Q.bdb_angol(con, 'H1'), 'egy 1 ketto harom')
        self.assertEqual(Q.bdb_angol(con, 'H2'), 'nyers ketto')
        self.assertIsNone(Q.bdb_angol(con, 'H3'))

    def test_gyakorisag_a_cimszo_es_a_jel_utan(self):
        con = sqlite3.connect(':memory:')
        con.execute('CREATE TABLE bdb_szakaszok (strong TEXT, sorszam TEXT, jel TEXT, szoveg TEXT, gyakorisag TEXT)')
        con.executemany('INSERT INTO bdb_szakaszok VALUES (?, ?, ?, ?, ?)',
                        [('H1', '1', '', 'I. אָבַל verb mourn', '39'), ('H1', '2', 'a.', 'אבל text', '9,19'), ('H1', '3', '', 'x', 'k')])
        self.assertEqual(Q.bdb_angol(con, 'H1'), 'I. אָבַל_39 verb mourn a._9_19 אבל text x')

    def test_gyakorisag_a_nyers_helyen(self):
        con = sqlite3.connect(':memory:')
        con.execute('CREATE TABLE bdb_szakaszok (strong TEXT, sorszam TEXT, jel TEXT, szoveg TEXT, gyakorisag TEXT)')
        con.execute('CREATE TABLE bdb (strong TEXT, teljes_szocikk TEXT)')
        con.executemany('INSERT INTO bdb_szakaszok VALUES (?, ?, ?, ?, ?)',
                        [('H1', '1', '', 'אָב אֵם noun; 1 x. 2', '5,7,9'), ('H1', '2', 'a.', 'מֵאַחֲרֵי text', '57'),
                         ('H1', '3', '', 'יהוה i.e. word', 'c. 6823')])
        con.execute("INSERT INTO bdb VALUES ('H1', 'אָב_5 אֵם_7 noun; 1 x. 2_9 a. מֵאַחֲרֵי_57 text יהוה_c. 6823 i.e.')")
        self.assertEqual(Q.bdb_angol(con, 'H1'),
                         'אָב_5 אֵם_7 noun; 1 x. 2_9 a. מֵאַחֲרֵי_57 text יהוה_c. 6823 i.e. word')

    def test_hianyzo_szakasztabla_hangos_hiba(self):
        con = sqlite3.connect(':memory:')
        con.execute('CREATE TABLE bdb (strong TEXT, teljes_szocikk TEXT)')
        con.execute("INSERT INTO bdb VALUES ('H1', 'nyers')")
        with self.assertRaisesRegex(RuntimeError, 'bdb_szakaszok'):
            Q.bdb_angol(con, 'H1')

if __name__ == '__main__':
    unittest.main(verbosity=1)
