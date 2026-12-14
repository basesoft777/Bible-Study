#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""teszt_pontcim_mero.py -- a `pontcim_mero.py` lapi módjának tiszta függvényei (besorol, osszevet, kapu); nem olvas
valódi adatot, nem épít lapgent.

Futtatás: python eszkozok/teszt_pontcim_mero.py
"""
import os
import sys
import unittest

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pontcim_mero as M  # noqa: E402

K = 'H0001|BDB1|Qal/1/a'
EGYSEG = {('H0001', 'BDB1', 'Qal/1/a'): [('H0001', '5'), ('H0001', '6')]}


def sor(gl, jel='1.'):
    return (jel, gl, 'hu szöveg')


class BesorolTeszt(unittest.TestCase):
    def test_uresre_nemhiba(self):
        r = M.besorol('adni', '', [('H0001', '5', 'alak_szerkezeti', ''), ('H0001', '6', 'kontextusfuggo', '')])
        self.assertEqual(r[:2], ('URESRE_NEMHIBA', 'javulas'))
        self.assertEqual(r[3], 'gepi')
        self.assertIn('alak_szerkezeti, kontextusfuggo', r[2])

    def test_uresre_ha_van_hiba_vagy_hianyzo_itelet(self):
        self.assertEqual(M.besorol('adni', '', [('H0001', '5', 'hiba', 'x')])[0], 'URESRE')
        self.assertEqual(M.besorol('adni', '', [('H0001', '5', None, '')])[0], 'URESRE')
        self.assertEqual(M.besorol('adni', '', [])[0], 'URESRE')
        self.assertEqual(M.besorol('adni', '', [])[1:], ('', '', ''))

    def test_uresbol_arany(self):
        r = M.besorol('', 'Adni.', [('H0001', '5', 'hiba', 'adni'), ('H0001', '6', 'alak_szerkezeti', '')])
        self.assertEqual(r, ('URESBOL_ARANY', 'javulas', 'arany: adni (H0001/5)', 'gepi'))

    def test_uresbol(self):
        self.assertEqual(M.besorol('', 'más', [('H0001', '5', 'hiba', 'adni')]), ('URESBOL', '', '', ''))
        self.assertEqual(M.besorol('', 'adni', [('H0001', '5', 'hiba', '')])[0], 'URESBOL')   # üres arany nem egyezik
        self.assertEqual(M.besorol('', 'adni', [])[0], 'URESBOL')

    def test_rovidules_hosszabbodas_csere(self):
        self.assertEqual(M.besorol('adni vagy kapni', 'adni', [])[0], 'ROVIDULES')
        self.assertEqual(M.besorol('adni', 'adni vagy kapni', [])[0], 'HOSSZABBODAS')
        self.assertEqual(M.besorol('adni', 'venni', [])[0], 'CSERE')
        self.assertEqual(M.besorol('adni', 'Adni,', [])[0], 'CSERE')   # norm-egyező: nem rövidülés/hosszabbodás


class OsszevetTeszt(unittest.TestCase):
    def fut(self, alap, uj, it=None, meglevo=()):
        return M.osszevet(alap, uj, it or {}, EGYSEG, meglevo)

    def test_egyezo_nem_valtozas(self):
        v, _m, _e = self.fut({(K, 'osszegzes'): sor('a')}, {(K, 'osszegzes'): sor('a')})
        self.assertEqual(v, [])

    def test_kulcs_csak_regi_es_uj(self):
        v, _m, _e = self.fut({(K, 'osszegzes'): sor('a')}, {('H0002|BDB2|-', 'kibontott'): sor('b')})
        self.assertEqual({r[5] for r in v}, {'KULCS_CSAK_REGI', 'KULCS_CSAK_UJ'})
        regi = [r for r in v if r[5] == 'KULCS_CSAK_REGI'][0]
        self.assertEqual((regi[3], regi[4], regi[6]), ('a', '', ''))
        uj = [r for r in v if r[5] == 'KULCS_CSAK_UJ'][0]
        self.assertEqual((uj[3], uj[4], uj[6]), ('', 'b', ''))

    def test_hiba_barmelyik_oldalon(self):
        v, _m, _e = self.fut({('H0003|*|*', 'HIBA'): ('', 'KeyError: x', '')}, {(K, 'osszegzes'): sor('a')})
        h = [r for r in v if r[1] == 'HIBA'][0]
        self.assertEqual((h[5], h[6]), ('HIBA', ''))
        v, _m, _e = self.fut({(K, 'osszegzes'): sor('a')}, {(K, 'HIBA:osszegzes'): sor('ValueError: y')})
        self.assertTrue(all(r[5] in ('HIBA', 'KULCS_CSAK_REGI') for r in v))
        self.assertIn('HIBA', {r[5] for r in v})

    def test_gepi_agak_osszevetesben(self):
        it = {('H0001', '5'): ('alak_szerkezeti', ''), ('H0001', '6'): ('hiba', 'adni')}
        v, _m, _e = self.fut({(K, 'osszegzes'): sor('')}, {(K, 'osszegzes'): sor('adni')}, it)
        self.assertEqual((v[0][5], v[0][6], v[0][8]), ('URESBOL_ARANY', 'javulas', 'gepi'))
        it = {('H0001', '5'): ('alak_szerkezeti', ''), ('H0001', '6'): ('nem_eldontheto', '')}
        v, _m, _e = self.fut({(K, 'kibontott'): sor('adni')}, {(K, 'kibontott'): sor('')}, it)
        self.assertEqual((v[0][5], v[0][6]), ('URESRE_NEMHIBA', 'javulas'))
        v, _m, _e = self.fut({(K, 'kibontott'): sor('a b')}, {(K, 'kibontott'): sor('a')})
        self.assertEqual((v[0][5], v[0][6]), ('ROVIDULES', ''))

    def test_itelet_megorzes(self):
        alap, uj = {(K, 'osszegzes'): sor('adni')}, {(K, 'osszegzes'): sor('venni')}
        meglevo = [
            [K, 'osszegzes', '1.', 'adni', 'venni', 'CSERE', 'semleges', 'kézi indok', 'ember'],   # egyezik: megmarad
            [K, 'osszegzes', '1.', 'régi', 'venni', 'CSERE', 'romlas', 'elavult', 'ember'],         # eltér: elavul
            [K, 'kibontott', '1.', 'a', '', 'URESRE', 'javulas', 'gépi', 'gepi'],                   # gépi: nem számít
        ]
        v, megorzott, elavult = self.fut(alap, uj, None, meglevo)
        self.assertEqual((megorzott, elavult), (1, 1))
        self.assertEqual((v[0][6], v[0][7], v[0][8]), ('semleges', 'kézi indok', 'ember'))

    def test_gepi_ujraszamolodik(self):
        it = {('H0001', '5'): ('alak_szerkezeti', ''), ('H0001', '6'): ('alak_szerkezeti', '')}
        meglevo = [[K, 'osszegzes', '1.', 'adni', '', 'URESRE', 'romlas', 'régi gépi', 'gepi']]
        v, megorzott, elavult = self.fut({(K, 'osszegzes'): sor('adni')}, {(K, 'osszegzes'): sor('')}, it, meglevo)
        self.assertEqual((v[0][5], v[0][6], v[0][8]), ('URESRE_NEMHIBA', 'javulas', 'gepi'))
        self.assertEqual((megorzott, elavult), (0, 0))


class KapuTeszt(unittest.TestCase):
    def sorok(self, *itelet):
        return [['k%d' % n, 'osszegzes', 'j', 'a', 'b', 'CSERE', it, '', ''] for n, it in enumerate(itelet)]

    def test_kapu_atenged(self):
        self.assertEqual(M.kapu_hibak(self.sorok('javulas', 'semleges')), [])

    def test_kapu_elbukik_nelkul_es_romlasra(self):
        self.assertEqual(len(M.kapu_hibak(self.sorok('javulas', ''))), 1)
        self.assertEqual(len(M.kapu_hibak(self.sorok('romlas', 'semleges'))), 1)

    def test_ervenytelen_itelet(self):
        self.assertEqual(M.ervenytelen_itelet(self.sorok('javulas', '')), [])
        self.assertEqual(len(M.ervenytelen_itelet(self.sorok('jo', 'semleges'))), 1)

    def test_osszegzo(self):
        v = [['k', 'osszegzes', 'j', 'a', '', 'URESRE', '', '', ''],
             ['k', 'kibontott', 'j', '', 'b', 'URESBOL', 'javulas', '', 'x']]
        sorok = dict(M.osszegzo_sorok(v))
        self.assertIn('valtozas=2', sorok[''])
        self.assertIn('itelet_nelkul=1', sorok['osszegzes: '])
        self.assertIn('itelet_javulas=1', sorok['kibontott: '])


class NezetTeszt(unittest.TestCase):
    """A további nézetek: az összevetés csak a közös nézeteken, a `--nezetek` szűrés."""

    def test_nezetkeszlet_a_sorokbol(self):
        sorok = {(K, 'osszegzes'): sor('a'), (K, 'HIBA:token'): sor('x'), ('H0003|*|*', 'HIBA'): ('', 'e', ''),
                 ('G0001|thayer|fej', 'thayer_fej'): sor('b')}
        self.assertEqual(M.nezetkeszlet(sorok), {'osszegzes', 'token', 'thayer_fej'})

    def test_osszevetes_csak_kozos_nezeteken(self):
        regi = {(K, 'osszegzes'): sor('adni'), (K, 'kibontott'): sor('adni')}                       # régi pillanatkép: két nézet
        uj = {(K, 'osszegzes'): sor('adni'), (K, 'kibontott'): sor('adni'), (K, 'token'): sor('új'),
              ('G0001|thayer|sz1', 'thayer_osszegzes'): sor('új')}
        kozos = M.nezetkeszlet(regi) & M.nezetkeszlet(uj)
        self.assertEqual(kozos, {'osszegzes', 'kibontott'})
        v, _m, _e = M.osszevet(M.kozos_szuro(regi, kozos), M.kozos_szuro(uj, kozos), {}, EGYSEG)
        self.assertEqual(v, [])      # az egyoldali nézet nem KULCS_CSAK_UJ változás
        v, _m, _e = M.osszevet(regi, uj, {}, EGYSEG)
        self.assertEqual({r[5] for r in v}, {'KULCS_CSAK_UJ'})   # szűrés nélkül az volna: a szűrő a lényeg

    def test_kozos_nezet_valtozasa_latszik(self):
        regi = {(K, 'osszegzes'): sor('adni'), (K, 'token'): sor('x')}
        uj = {(K, 'osszegzes'): sor('venni'), (K, 'token'): sor('x'), (K, 'fej'): sor('y')}
        kozos = M.nezetkeszlet(regi) & M.nezetkeszlet(uj)
        v, _m, _e = M.osszevet(M.kozos_szuro(regi, kozos), M.kozos_szuro(uj, kozos), {}, EGYSEG)
        self.assertEqual([(r[1], r[5]) for r in v], [('osszegzes', 'CSERE')])

    def test_strong_szintu_hiba_csoportja(self):
        regi = {(K, 'osszegzes'): sor('a'), ('H0003|*|*', 'HIBA'): ('', 'e', ''),
                ('G0001|*|*', 'HIBA:thayer_fa'): ('', 'e', '')}
        self.assertEqual(set(M.kozos_szuro(regi, {'osszegzes'})), {(K, 'osszegzes'), ('H0003|*|*', 'HIBA')})
        self.assertEqual(set(M.kozos_szuro(regi, {'thayer_fej'})), {('G0001|*|*', 'HIBA:thayer_fa')})

    def test_nezetek_szures(self):
        self.assertEqual(M.nezet_nevek('fej,osszegzes'), ('osszegzes', 'fej'))       # kanonikus sorrend
        self.assertEqual(M.nezet_nevek(','.join(M.NEZETEK)), M.NEZETEK)
        self.assertEqual(len(M.NEZETEK), 7)
        with self.assertRaises(ValueError):
            M.nezet_nevek('osszegzes,nincs_ilyen')
        with self.assertRaises(ValueError):
            M.nezet_nevek(' , ')

    def test_osszegzo_nezetenkent(self):
        v = [['k', 'token', 'j', 'a', '', 'URESRE', '', '', ''], ['k', 'HIBA:fej', 'j', '', 'e', 'HIBA', '', '', '']]
        sorok = M.osszegzo_sorok(v, ('token', 'fej', 'thayer_fej'))
        self.assertEqual([e for e, _s in sorok], ['', 'token: ', 'fej: ', 'thayer_fej: '])
        d = dict(sorok)
        self.assertIn('valtozas=1', d['token: '])
        self.assertIn('valtozas=1', d['fej: '])       # a HIBA:fej a fej nézethez számít
        self.assertIn('valtozas=0', d['thayer_fej: '])


if __name__ == '__main__':
    unittest.main()
