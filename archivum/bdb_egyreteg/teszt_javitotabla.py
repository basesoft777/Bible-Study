#!/usr/bin/env python
"""Szintetikus ellenpróba a `javitotabla.py` besorolásához (F241-KI23.9): rossz cella, kétszer álló hibás alak,
tiltólistás sor (A/B/C csoport), D79-jelet kivevő sor, és a három alapeset.

Futtatás: python archivum/bdb_egyreteg/teszt_javitotabla.py
"""
import collections
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import javitotabla as J  # noqa: E402

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

ELOTTE = 'az atyák fejedelme, vö. Gen 1:2,; és máshol a törvényben'
HIBAS, JAVITOTT = ',;', ';'


class Besorolas(unittest.TestCase):
    def test_visszakerul(self):
        self.assertEqual(J.osztaly(ELOTTE, ELOTTE, HIBAS, JAVITOTT)[0], 'visszakerul')

    def test_benne(self):
        self.assertEqual(J.osztaly(ELOTTE, ELOTTE.replace(HIBAS, JAVITOTT), HIBAS, JAVITOTT)[0], 'benne')

    def test_benne_atrendezett_kornyezet(self):
        t = 'egészen más szórend; a törvényben'
        self.assertEqual(J.osztaly(ELOTTE, t, HIBAS, JAVITOTT)[0], 'benne')

    def test_rossz_cella(self):
        self.assertEqual(J.osztaly(ELOTTE, 'egy másik cella szövege', HIBAS, JAVITOTT)[0], 'nyitott')

    def test_ketszer_all(self):
        o, ok = J.osztaly(ELOTTE, ELOTTE + ' ,;', HIBAS, JAVITOTT)
        self.assertEqual(o, 'nyitott')
        self.assertIn('2-szer', ok)

    def test_harmadik_alak(self):
        elotte = 'az anyósért Ruth 2:24; a férjért'
        o = J.osztaly(elotte, elotte.replace('Ruth 2:24', 'Ruth 2:11'), 'Ruth 2:24', '1Móz 2:24')[0]
        self.assertEqual(o, 'nyitott')

    def test_jel_kivevo_sor(self):
        elotte = 'arab […] atya'
        o, ok = J.osztaly(elotte, elotte, 'arab […] atya', 'arab atya')
        self.assertEqual(o, 'nyitott')
        self.assertIn('D79', ok)

    def test_jel_a_helyen(self):
        o, ok = J.osztaly('arab x,; atya', 'arab […] atya', 'x,;', 'x;')
        self.assertEqual(o, 'nyitott')
        self.assertIn('D79', ok)

    def test_jel_kerult_a_helyre(self):
        o, ok = J.osztaly('arám אֶבֶן, ; etióp', 'arám אֶבֶן, […]; etióp', ', ;', ';')
        self.assertEqual(o, 'nyitott')
        self.assertIn('D79', ok)

    def test_tiltolista(self):
        self.assertEqual(J.tilto_utkozes(ELOTTE, HIBAS, JAVITOTT, [(',;', ';', 'saját igazolás nélkül')]),
                         [('azonos', 'saját igazolás nélkül')])

    def test_tiltolista_mas_helyen(self):
        self.assertEqual(J.tilto_utkozes(ELOTTE, HIBAS, JAVITOTT, [('törvényben', 'törvényekben', 'x')]), [])

    def test_gazda(self):
        rx = J.re.compile(r'Ruth|\d+:\d+')
        self.assertEqual(J.gazda(rx, 'Ruth 2:24', 'Ruth 2:11'), 'KI23.5')
        self.assertEqual(J.gazda(rx, ',;', ';'), 'KI23.7')


def tanuk(atolvasas=()):
    t = J.Tanuk.__new__(J.Tanuk)
    t.azon = {d['azon']: d for d in atolvasas}
    t.magyar = collections.defaultdict(list)
    for d in atolvasas:
        t.magyar[d['strong']].append(d)
    t.naploazon, t.nyitott, t.vak = collections.defaultdict(list), collections.defaultdict(list), {}
    return t


def olvasat(eredmeny, megjegyzes=''):
    return dict(azon='x-1', strong='H0000', eredmeny=eredmeny, nyers_alak=HIBAS, javitott_alak=JAVITOTT,
                tanu='S:f', idezet='a, b;', megjegyzes=megjegyzes)


class Csoport(unittest.TestCase):
    def csoport(self, t, okok):
        return t.csoport('H0000', '1', ELOTTE, HIBAS, JAVITOTT, [(HIBAS, JAVITOTT, o) for o in okok])[0]

    def test_csak_tanuhiany(self):
        self.assertEqual(self.csoport(tanuk(), ['saját igazolás nélkül']), 'A')

    def test_cafolt_erosebb(self):
        self.assertEqual(self.csoport(tanuk([olvasat('cafolt')]), ['saját igazolás nélkül']), 'B')

    def test_feloldas_tanu_nelkul_nem_cafolat(self):
        t = tanuk([olvasat('cafolt', 'a tanú a nyers rövidítést írja; a feloldás szerkesztői')])
        self.assertEqual(self.csoport(t, ['átolvasás x-1']), 'A')

    def test_vak_minta(self):
        self.assertEqual(self.csoport(tanuk(), ['a vak mintában rontott']), 'B')

    def test_ismeretlen_ok(self):
        self.assertEqual(self.csoport(tanuk(), ['átolvasás nincs-ilyen']), 'C')

    def test_nincs_utkozes(self):
        self.assertEqual(self.csoport(tanuk(), []), '–')


if __name__ == '__main__':
    unittest.main()
