#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
teszt_lapgen_leltar.py -- F266 Z18: az `eszkozok/lapgen_leltar.py` (mondatfajta-leltár) könnyű tesztje.

Kézzel írt mini nyomfájl és lap (két lap, néhány sor) ideiglenes könyvtárban; lapgenerálás nélkül fut. Méri: a
mondatfajták darabját, a hibák hozzárendelését, az (a)(b)(c) listát, a lefedettséget és a kimeneti fájlok alakját.

Futtatás: python eszkozok/teszt_lapgen_leltar.py
"""
import json
import os
import sys
import tempfile
import unittest

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lapgen_leltar as L  # noqa: E402
from lapgen import nyom  # noqa: E402
from lapgen.hibafajta import Talalat  # noqa: E402

SABLON = {
    'cim.szamozott': {'mondat': '{sorszam}. {cim}', 'parameterek': 'sorszam:szam, cim:lathato', 'szakasz': 'keret'},
    'k.talalat': {'mondat': 'A keresés {n} verset talált.', 'parameterek': 'n:szam', 'szakasz': '1'},
    'k.nincs': {'mondat': 'Nincs.', 'parameterek': '-', 'szakasz': '2'},
    'k.horgony': {'mondat': 'horgony', 'parameterek': '-', 'szakasz': '2'},
    'k.soha': {'mondat': 'Soha.', 'parameterek': '-', 'szakasz': '3'},
}

L1 = ['# 1. Cím', 'A keresés 3 verset talált.', 'Kézi mondat.', 'x y', '']
L2 = ['# 1. Cím', 'A keresés 1 verset talált.', 'Kézi mondat.', '']


def _sor(**m):
    oszlopok = ('tipus', 'nezet', 'sor', 'kezdet', 'veg', 'hivas', 'szulo', 'jel', 'kulcs', 'fajta', 'hivo', 'ertekek',
                'osztaly', 'szoveg')
    return '\t'.join(str(m.get(o, '-')) for o in oszlopok) + '\n'


def _hivas(azon, kulcs, fajta, jel, ertekek=(), hivo='t:hivo'):
    osztaly = ','.join('%s=%s' % (e[0], e[3]) for e in ertekek if e[3]) or '-'
    return _sor(tipus='hivas', hivas=azon, jel=jel, kulcs=kulcs, fajta=fajta, hivo=hivo,
                ertekek=json.dumps([list(e) for e in ertekek], ensure_ascii=False), osztaly=osztaly)


def _hely(lap, szam, azon, kulcs, fajta, kezdet=None, veg=None):
    szoveg = lap[szam - 1]
    kezdet = 0 if kezdet is None else kezdet
    veg = len(szoveg) if veg is None else veg
    return _sor(tipus='hely', nezet='TUDOMANYOS', sor=szam, kezdet=kezdet, veg=veg, hivas=azon, kulcs=kulcs, fajta=fajta,
                szoveg=szoveg[kezdet:veg])


def _fajta(szam, kezdet, veg, fajta):
    return _sor(tipus='fajta', nezet='TUDOMANYOS', sor=szam, kezdet=kezdet, veg=veg, fajta=fajta)


def _nyom_l1():
    ki = [nyom_fej()]
    ki.append(_hivas('h1', 'cim.szamozott', 'sablon', 'lapon', [('sorszam', 'szam', '1', '1'), ('cim', 'lathato', 'Cím', '')]))
    ki.append(_hivas('h2', 'k.talalat', 'sablon', 'lapon', [('n', 'szam', '3', 'tobb'), ('v', 'lista(igehely)', 'Jel 9:2', '1')]))
    ki.append(_hivas('h3', 'proza:funkcio', 'proza', 'lapon'))
    ki.append(_hivas('h4', 'k.nincs', 'sablon', 'nincs_lapon', hivo='t:masik'))
    ki.append(_hivas('h5', 'k.horgony', 'sablon', 'nincs_lapon,horgony'))
    ki.append(_hivas('h6', 'k.talalat', 'sablon', 'nincs_lapon', [('n', 'szam', '9', 'tobb'), ('v', 'lista(igehely)', 'Jel 9:2', '1')]))
    ki.append(_hivas('h7', 'k.talalat', 'sablon', 'nincs_lapon', [('n', 'szam', '8', 'tobb'), ('v', 'lista(igehely)', 'Jel 9:2', '1')]))
    ki += [_fajta(1, 0, 2, 'jeloles'), _fajta(1, 2, 8, 'sablon'), _fajta(2, 0, 26, 'sablon'), _fajta(3, 0, 12, 'proza'),
           _fajta(4, 0, 3, 'sablon')]   # a 4. sor sablon-fajtájú, de nyom nélkül
    ki += [_hely(L1, 1, 'h1', 'cim.szamozott', 'sablon', 2), _hely(L1, 2, 'h2', 'k.talalat', 'sablon'),
           _hely(L1, 3, 'h3', 'proza:funkcio', 'proza')]
    return ''.join(ki)


def _nyom_l2():
    ki = [nyom_fej()]
    ki.append(_hivas('h1', 'cim.szamozott', 'sablon', 'lapon', [('sorszam', 'szam', '1', '1'), ('cim', 'lathato', 'Cím', '')]))
    ki.append(_hivas('h2', 'k.talalat', 'sablon', 'lapon', [('n', 'szam', '1', '1'), ('v', 'lista(igehely)', 'Jel 9:2, Jel 9:3', 'tobb')]))
    ki.append(_hivas('h3', 'proza:funkcio', 'proza', 'lapon'))
    ki += [_fajta(1, 0, 2, 'jeloles'), _fajta(1, 2, 8, 'sablon'), _fajta(2, 0, 26, 'sablon'), _fajta(3, 0, 12, 'proza')]
    ki += [_hely(L2, 1, 'h1', 'cim.szamozott', 'sablon', 2), _hely(L2, 2, 'h2', 'k.talalat', 'sablon'),
           _hely(L2, 3, 'h3', 'proza:funkcio', 'proza')]
    return ''.join(ki)


def nyom_fej():
    return '\t'.join(nyom.OSZLOPOK) + '\n'


class Leltar(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        mappa = os.path.join(cls.tmp.name, 'lexikon')
        os.makedirs(mappa)
        for azon, lap, nyomszoveg in (('L1', L1, _nyom_l1()), ('L2', L2, _nyom_l2())):
            with open(os.path.join(mappa, '%s_TUDOMANYOS.md' % azon), 'w', encoding='utf-8', newline='\n') as f:
                f.write('\n'.join(lap))
            with open(os.path.join(mappa, '%s_nyom.tsv' % azon), 'w', encoding='utf-8', newline='\n') as f:
                f.write(nyomszoveg)
        cls.adatok = L.betolt(cls.tmp.name, ['L1', 'L2'], SABLON)
        # a kapu egy találata a „tobb” osztályú mondatra (2. sor, 10. oszlop)
        cls.adatok['L1'][2]['TUDOMANYOS'] = [Talalat('SZAM_EGYEZTETES', 2, 10, 'rész', 'k.talalat')]
        cls.adat = L.felmer(cls.adatok, SABLON)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_mondatfajtak(self):
        m = self.adat['mondatfajta']
        self.assertEqual(sorted(m), [('cim.szamozott', 'sorszam=1'), ('k.talalat', 'n=1,v=tobb'), ('k.talalat', 'n=tobb,v=1')])
        self.assertEqual((m['k.talalat', 'n=tobb,v=1']['db']['L1'], m['k.talalat', 'n=tobb,v=1']['db']['L2']), (1, 0))
        self.assertEqual((m['k.talalat', 'n=1,v=tobb']['db']['L1'], m['k.talalat', 'n=1,v=tobb']['db']['L2']), (0, 1))
        self.assertEqual((m['cim.szamozott', 'sorszam=1']['db']['L1'], m['cim.szamozott', 'sorszam=1']['db']['L2']), (1, 1))
        self.assertEqual(m['k.talalat', 'n=tobb,v=1']['pelda'], ('L1_TUDOMANYOS', 2, 'A keresés 3 verset talált.'))

    def test_hiba_hozzarendeles(self):
        m = self.adat['mondatfajta']
        self.assertEqual(dict(m['k.talalat', 'n=tobb,v=1']['hibak']), {'SZAM_EGYEZTETES': 1})
        self.assertEqual(dict(m['k.talalat', 'n=1,v=tobb']['hibak']), {})

    def test_prozak(self):
        self.assertEqual(dict(self.adat['prozak']['proza']['proza:funkcio']), {'L1': 1, 'L2': 1})

    def test_hianylistak(self):
        self.assertEqual(self.adat['a'], [('k.soha', '3')])
        b = {e[0]: e for e in self.adat['b']}
        self.assertEqual(sorted(b), ['k.horgony', 'k.nincs'])
        self.assertEqual(b['k.horgony'][2], ['horgony'])
        self.assertEqual(b['k.nincs'][2:], ([], 't:masik', 1))
        c = {(e[0], e[2]): (e[3], e[4]) for e in self.adat['c']}
        self.assertEqual(c['k.talalat', 'n'], (['1', 'tobb'], ['0']))
        self.assertEqual(c['cim.szamozott', 'sorszam'], (['1'], ['0', 'tobb']))
        self.assertEqual(c['k.talalat', 'v'], (['1', 'tobb'], ['0']))   # lista(igehely) is számos
        self.assertNotIn(('cim.szamozott', 'cim'), c)   # lathato paraméter nem számos

    def test_lefedettseg(self):
        fed = self.adat['lefedettseg']['L1']
        self.assertEqual(fed['sablon', 'nyom_nelkul'], 2)   # „x y”: két nem szóköz karakter
        self.assertEqual(fed['sablon', 'ossz'], len('1.Cím') + len('Akeresés3versettalált.') + 2)
        self.assertEqual(fed['proza', 'nyom_nelkul'], 0)
        self.assertEqual(self.adat['lefedettseg']['L2']['sablon', 'nyom_nelkul'], 0)

    def test_kimenet(self):
        tsv = L.tsv_sorok(self.adat, SABLON)
        self.assertEqual(len(tsv), 4)
        self.assertEqual(tsv[0].split('\t')[:6], ['kulcs', 'szakasz', 'osztaly', 'L1', 'L2', 'osszes'])
        self.assertTrue(all(len(s.split('\t')) == 13 for s in tsv))
        self.assertEqual(tsv[0].split('\t')[-1], 'lapra_nem_kerult')
        sor = [s.split('\t') for s in tsv if s.startswith('k.talalat\t1\tn=tobb')][0]
        self.assertEqual(sor[3:6], ['1', '0', '1'])   # darabszámok: L1, L2, összes
        self.assertEqual(sor[7], 'SZAM_EGYEZTETES:1')
        hiany = L.hiany_sorok(self.adat)
        self.assertEqual({s.split('\t')[0] for s in hiany[1:]}, {'a', 'b', 'c', 'd'})
        self.assertEqual([s.split('\t')[1:3] for s in hiany if s.startswith('d\t')], [['k.talalat', '1']])
        self.assertIn('2 az összes 4-ből', [s for s in hiany if s.startswith('d\t')][0])
        self.assertTrue(all(len(s.split('\t')) == 4 for s in hiany))
        prov = L.proveniencia(['L1', 'L2'], self.tmp.name, ts='T', git='G')
        for sorok in (L.tsv_sorok(self.adat, SABLON, prov), L.hiany_sorok(self.adat, prov)):
            self.assertTrue(sorok[0].startswith('# scope=L1,L2@git:G | forras='), sorok[0])
            self.assertTrue(sorok[0].endswith('| ts=T'))
            self.assertTrue(sorok[1].startswith(('kulcs\t', 'lista\t')))
        self.assertEqual(L.tsv_sorok(self.adat, SABLON), tsv)   # prov nélkül nincs megjegyzéssor
        md = L.md_szoveg(self.adat, SABLON, self.tmp.name, ts='T', git='G')
        self.assertIn('*scope=L1,L2@git:G | forras=', md)
        self.assertIn('| ts=T*', md)
        self.assertIn('| `k.talalat` | n=tobb,v=1 | 1/0 |', md)
        self.assertIn('(d) a lapra nem került sablonhívás: **4** hívás, **3** kulcson (ebből **1** kulcs máshol a lapon áll)', md)
        self.assertIn('| `k.talalat` | 1 | 2 | 4 | t:hivo |', md)

    def test_git_jel_a_kodot_adja_nem_a_head_et(self):
        # a jel a KOD_UTAK utolsó commitja: egyezik a `git log -1 -- <utak>` kimenetével (a `-dirty` utótagtól eltekintve),
        # és a HEAD-től független
        import subprocess
        elvart = subprocess.run(['git', '-C', L.ROOT, 'log', '-1', '--format=%h', '--'] + list(L.KOD_UTAK),
                                capture_output=True, text=True).stdout.strip()
        jel = L.git_rovid()
        self.assertEqual(jel.split('-dirty')[0], elvart)
        # a `-dirty` jel a munkafa eltérésén múlik: egy nem létező útvonal nem „dirty”
        orig = L.KOD_UTAK
        try:
            L.KOD_UTAK = ('nincs_ilyen_ut_xyz',)
            self.assertEqual(L.git_rovid(), '?')
        finally:
            L.KOD_UTAK = orig

    def test_lapra_nem_kerult_hivasok(self):
        # a k.talalat a lapon áll (a (b)-ben nincs), de L1 két hívása (h6, h7) nem került a lapra
        self.assertEqual(self.adat['nem_lapon'], {'k.nincs': 1, 'k.horgony': 1, 'k.talalat': 2})
        self.assertEqual([e[:4] for e in self.adat['d']], [('k.talalat', '1', 2, 4)])
        tsv = [s.split('\t') for s in L.tsv_sorok(self.adat, SABLON)[1:]]
        self.assertEqual({(s[0], s[-1]) for s in tsv}, {('cim.szamozott', '0'), ('k.talalat', '2')})


if __name__ == '__main__':
    unittest.main()
