"""A Thayer hivatkozásainak Károli-átírása (`lapgen.bemenet.thayer_versszam`, 241 KI23.4): tiszta függvény-próbák.

Lapot nem generál, adatot nem olvas. Futtatás: python eszkozok/lapgen/tesztek/teszt_thayer_versszam.py
"""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from lapgen.bemenet import thayer_versszam as T  # noqa: E402

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')


def sor(n, szam, karoli, alak=None, cimke='Septuaginta-számozás', ma='', uj=''):
    if alak is None:
        alak = '%s (%s: %s)' % (karoli, cimke, szam.split(' ')[1])
    return {'sorszam': str(n), 'thayer_szam': szam, 'karoli_vers': karoli, 'cikk_alak': alak,
            'mondatresz_ma': ma, 'mondatresz_uj': uj}


class Atir(unittest.TestCase):
    def atir(self, szoveg, *sorok):
        return T.atir(szoveg, list(sorok))

    def test_egyszeru(self):
        uj, nv = self.atir('lásd Zsolt 33:13; Sir 14:14', sor(1, 'Zsolt 33:13', 'Zsolt 34:13'))
        self.assertEqual(uj, 'lásd Zsolt 34:13 (Septuaginta-számozás: 33:13); Sir 14:14')
        self.assertEqual(nv, [])

    def test_folytatas_mindegyik_sajat_sorral(self):
        uj, nv = self.atir('(Zsolt 33:13, 15).', sor(1, 'Zsolt 33:13', 'Zsolt 34:13'),
                           sor(2, 'Zsolt 33:15', 'Zsolt 34:15'))
        self.assertEqual(uj, '(Zsolt 34:13 (Septuaginta-számozás: 33:13), Zsolt 34:15 (Septuaginta-számozás: 33:15)).')
        self.assertEqual(nv, [])

    def test_karoli_zarojel_nem_ismetlodik(self):
        uj, nv = self.atir('Zsolt 113:4, Zsolt 113:6 (Zsolt 114:4,6>); Josephus',
                           sor(1, 'Zsolt 113:4', 'Zsolt 114:4'), sor(2, 'Zsolt 113:6', 'Zsolt 114:6'))
        self.assertEqual(uj, 'Zsolt 114:4 (Septuaginta-számozás: 113:4), Zsolt 114:6 (Septuaginta-számozás: 113:6); '
                             'Josephus')
        self.assertEqual(nv, [])

    def test_mas_zarojel_marad(self):
        uj, _ = self.atir('Zsolt 33:23 (Zsolt 89:4)', sor(1, 'Zsolt 33:23', 'Zsolt 34:23'))
        self.assertTrue(uj.endswith('(Zsolt 89:4)'), uj)

    def test_tartomany_vege(self):
        uj, nv = self.atir('Zsolt 104:11-13 helyén', sor(1, 'Zsolt 104:11', 'Zsolt 145:11', cimke='a Thayernél'))
        self.assertEqual(uj, 'Zsolt 145:11-13 (a Thayernél: 104:11-13) helyén')
        self.assertEqual(nv, [])

    def test_utotag_a_szamhoz_tartozik(self):
        uj, _ = self.atir('(Zsolt 37:7k)', sor(1, 'Zsolt 37:7', 'Zsolt 36:7'))
        self.assertEqual(uj, '(Zsolt 36:7k (Septuaginta-számozás: 37:7))')

    def test_b_minta_mondatresz_a_jel_nelkul_is(self):
        r = [sor(1, '1Kir 20:10', '1Kir 21:10', ma='1Kir 20:10, 1Kir 20:13 (1Kir 21:10,13>)', uj='ÚJ'),
             sor(2, '1Kir 20:13', '1Kir 21:13', ma='1Kir 20:10, 1Kir 20:13 (1Kir 21:10,13>)', uj='ÚJ')]
        for jel in ('>', ''):
            uj, nv = self.atir('A: 1Kir 20:10, 1Kir 20:13 (1Kir 21:10,13%s); vége' % jel, *r)
            self.assertEqual((uj, nv), ('A: ÚJ; vége', []))

    def test_b_minta_hianyzo_mondatresz_nevsorba(self):
        uj, nv = self.atir('1Kir 20:10', sor(1, '1Kir 20:10', '1Kir 21:10', ma='más', uj='ÚJ'))
        self.assertEqual(uj, '1Kir 20:10')
        self.assertEqual([x[0] for x in nv], ['1'])

    def test_darabszam_eltere_nem_cserel(self):
        uj, nv = self.atir('Zsolt 33:13 és Zsolt 33:13', sor(1, 'Zsolt 33:13', 'Zsolt 34:13'))
        self.assertEqual(uj, 'Zsolt 33:13 és Zsolt 33:13')
        self.assertEqual(len(nv), 1)

    def test_par_masik_tagja_nevsorba(self):
        uj, nv = self.atir('Zsolt 68:23 (Zsolt 68:23)', sor(1, 'Zsolt 68:23', 'Zsolt 69:23'),
                           sor(2, 'Zsolt 68:23', 'Zsolt 69:23', alak='(nem ismétlődik; …)'))
        self.assertEqual(uj, 'Zsolt 68:23 (Zsolt 68:23)')
        self.assertEqual(len(nv), 2)

    def test_nincs_link_valtozatlan(self):
        self.assertEqual(self.atir('5Móz 29:2', sor(1, '5Móz 29:2', '', alak='5Móz 29:2')), ('5Móz 29:2', []))


class Alkalmaz(unittest.TestCase):
    class B:
        def __init__(self, sorok):
            self.sorok = sorok

        def _tabla(self, b_id, oszlopok=()):
            sorok = self.sorok

            class Tabla:
                def szotarak(self):
                    return tuple(sorok)
            return Tabla()

        def egyszer(self, kulcs, epito):
            return epito()

    class Nyers(str):
        def __new__(cls, szoveg, nyers):
            ki = super().__new__(cls, szoveg)
            ki.nyers = nyers
            return ki

    def test_szakasz_szerint_es_a_nyers_alak_marad(self):
        r = dict(sor(1, 'Zsolt 33:13', 'Zsolt 34:13'), strong='G0001', szakasz='2')
        b = self.B([r])
        ki = T.alkalmaz(b, 'G0001', '2', self.Nyers('Zsolt 33:13', 'nyers'))
        self.assertEqual((str(ki), ki.nyers), ('Zsolt 34:13 (Septuaginta-számozás: 33:13)', 'nyers'))
        self.assertEqual(T.alkalmaz(b, 'G0001', '3', 'Zsolt 33:13'), 'Zsolt 33:13')
        self.assertIsNone(T.alkalmaz(b, 'G0001', '2', None))


class Hianyjel(unittest.TestCase):
    """A kártya végi magyarázat feltétele és a sablonsor (241 KI23.4)."""

    def test_felismeres(self):
        sz = lambda hu: (('', '-/1/-'), '1', hu, 'en', 'sz2')
        self.assertTrue(T.van_hianyjel([sz('Mt 1:1; […];'), None]))
        self.assertTrue(T.van_hianyjel([None, sz(None), sz('a, […];')]))
        self.assertFalse(T.van_hianyjel([None, sz(None), sz('[sic] [...] …'), sz('Jóel 2:32 ([…])')]))

    def test_sablonsor_szo_szerint(self):
        gyoker = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
        with open(os.path.join(gyoker, 'adat', 'lapgen_sablonok.tsv'), encoding='utf-8') as f:
            sor = [x for x in f.read().split('\n') if x.startswith('s4.p2.app.hianyjel\t')]
        self.assertEqual(len(sor), 1)
        self.assertEqual(sor[0].split('\t')[1], 'A […] helyen a forrásszövegből kiesett egy igehely.')


if __name__ == '__main__':
    unittest.main()
