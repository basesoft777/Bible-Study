#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""teszt_olvaso_kiserlet.py -- F281: a kísérleti olvasófelület kapujának (`eszkozok/olvaso_kiserlet/kapu.py`) tesztje.

Egy kis, kézzel írt egyversnyi adaton: a jó eset átmegy, és minden hibaosztály (angol glossza, nyelvtani fejrész, szakszó, nyers kód,
rossz írottszó-határ, sablonjel, jelöletlen angol, hiányzó blokk, rossz „Ebben a versben” kártya, hibás kártyasor) bukik. A repó adatát nem olvassa.
Futtatás: python eszkozok/teszt_olvaso_kiserlet.py
"""
import base64
import copy
import gzip
import json
import os
import re
import sys
import unittest

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'olvaso_kiserlet'))
import angol  # noqa: E402
import kapu  # noqa: E402

IG = 'Jón 1:1'


def elem(n, a, s, gl, kod, mf, g, o='rovid', nyt=False, nev=False, lxx=None):
    return {'n': n, 'a': a, 'k': '', 's': s, 'gl': gl, 'mf': mf, 'kod': kod, 'g': g, 'szab': False, 'nyt': nyt, 'nev': nev, 'lxx': lxx,
            'lxx_s': None, 'jp': {'o': o, 'szoveg': gl, 'utvonal': None}}


def jo_adat():
    el = [elem(1, 'וַֽ', 'H9001', 'és', 'C', kapu.morf.heber('C'), 0, 'nyelvtani', True),
          elem(2, 'יְהִי֙', 'H1961', 'lenni', 'Vqw3ms', kapu.morf.heber('Vqw3ms'), 0, lxx='ἐγένετο'),
          elem(3, 'יוֹנָ֥ה', 'H3124', 'Jónás', 'Np', kapu.morf.heber('Np'), 1, nev=True)]
    blokk = {'szo.ebben': {'hatokor': 'szo', 'adat': {
        'H9001@' + IG: '<p>Alak: x (C)</p>',
        'H1961@' + IG: '<p>Alak: x (Vqw3ms)</p><p>Görögül (LXX): <a class="gk">ἐγένετο</a></p>',
        'H3124@' + IG: '<p>Alak: x (Np)</p>'}},
        'vers.x': {'hatokor': 'vers', 'adat': {IG: None}}}
    return {'versek': [{'ig': IG, 'v': 1, 'szoveg': 'És lőn Jónás', 'el': el, 'parok': [[1, 1], [2, 2]],
                        'hu': [{'n': 1, 's': 'És', 'i': 0, 'e': 2}, {'n': 2, 's': 'lőn', 'i': 3, 'e': 6}, {'n': 3, 's': 'Jónás', 'i': 7, 'e': 12}]}],
            'elemek': {'kartyak': [{'id': 'szo.ebben', 'nyelv': 'vegyes'}, {'id': 'vers.x', 'nyelv': 'hu'}], 'lekerdezesek': [], 'formak': []},
            'blokk': blokk, 'valasz': {}, 'kwic': {}, 'celvers': {}}


def forras():
    return {'mac': {IG: [('o10', 'ו', 'C'), ('o12', 'יהי', 'Vqw3ms'), ('o21', 'יונה', 'Np')]}, 'karoli': {IG: ['És lőn Jónás']},
            'hu': {**{s: set() for s in ('H1', 'H0')}, 'H9001': {'és'}, 'H1961': {'lenni'}, 'H3124': {'Jónás'}},
            'en': {'H9001': {'and'}, 'H1961': {'to be'}, 'H3124': {'jonah'}}}


def html(d, kartyak=None):
    kis = json.dumps({k: v for k, v in d.items() if k not in ('blokk', 'valasz', 'kwic', 'celvers')}, ensure_ascii=False)
    nagy = base64.b64encode(gzip.compress(json.dumps({k: d[k] for k in ('blokk', 'valasz', 'kwic', 'celvers')}, ensure_ascii=False).encode('utf-8'))).decode()

    def ek(n, a, s, gl, mf, hu):
        return ('<div class="ek" data-er="%d"><div class="alak">%s</div><div class="str">%s</div><div class="gl">%s</div><div class="mf">%s</div>'
                '<div class="hu">%s</div></div>' % (n, a, s, gl, mf, hu))
    e = d['versek'][0]['el']
    kartyak = kartyak or (
        '<div class="eszo"><div class="eszo-egesz">%s</div><div class="eszo-elemek">%s%s</div></div><div class="eszo"><div class="eszo-elemek">%s</div></div>' % (
            e[0]['a'] + e[1]['a'], ek(1, e[0]['a'], 'H9001', 'és', e[0]['mf'], 'És'), ek(2, e[1]['a'], 'H1961', 'lenni', e[1]['mf'], 'lőn'),
            ek(3, e[2]['a'], 'H3124', 'Jónás', e[2]['mf'], '—')))
    folyo = '<p><span class="fszo"><span class="fs">%s</span><span class="fs">%s</span></span> <span class="fszo">%s</span></p>' % tuple(x['a'] for x in e)
    hk = ''.join('<div class="hk" data-hu="%d">x</div>' % i for i in (1, 2, 3))
    return ('<!DOCTYPE html>\n<!-- # GENERÁLT: x -->\n<html><body><section class="vb" data-ig="%s">%s%s%s</section>'
            '<script type="application/json" id="adat">%s</script><script type="application/octet-stream" id="adat-nagy">%s</script></body></html>') % (
                IG, folyo, kartyak, hk, kis, nagy)


class KapuTeszt(unittest.TestCase):
    def setUp(self):
        self._e = kapu.ELEMSZAM
        kapu.ELEMSZAM = {'kartyak': 2, 'lekerdezesek': 0, 'formak': 0}

    def tearDown(self):
        kapu.ELEMSZAM = self._e

    def kodok(self, valt):
        d, fo = copy.deepcopy(jo_adat()), forras()
        fo['hu'] = kapu.defaultdict(set, fo['hu'])
        fo['en'] = kapu.defaultdict(set, fo['en'])
        valt(d)
        return {k for k, _ in kapu.adat_kapu(d, fo)[0]}

    def test_jo_adat(self):
        self.assertEqual(self.kodok(lambda d: None), set())

    def test_bukasok(self):
        def e(i, **m):
            return lambda d: d['versek'][0]['el'][i].update(m)

        def blokk(kid, k, h):
            return lambda d: d['blokk'][kid]['adat'].update({k: h})
        for nev, valt, kod in (
                ('angol glossza', e(1, gl='to be'), 'ANGOL'),
                ('üres glossza', e(1, gl=''), 'GLOSSZA'),
                ('fejrész a jelentéspontban', e(1, jp={'o': 'egy_jelentes', 'szoveg': 'főnév nőnemű hajó'}), 'JELENTESPONT'),
                ('angol jelentéspont', e(1, jp={'o': 'rovid', 'szoveg': 'to be'}), 'ANGOL'),
                ('vers szóadat nélkül', lambda d: d['versek'][0].update(el=[]), 'SZOADAT'),
                ('hiányzó vers', lambda d: d['versek'].clear(), 'VERS'),
                ('szakszó a jelentéspontban', e(1, jp={'o': 'bdb_idezi', 'szoveg': 'Qal: lenni'}), 'JELENTESPONT'),
                ('nyers kód', e(1, mf='Vqw3ms'), 'NYELVTAN'),
                ('Macula-kód eltérése', e(1, kod='Vqp3ms'), 'HEBER'),
                ('írott szó határa', e(1, g=1), 'CSOPORT'),
                ('a Károli-szöveg eltér', lambda d: d['versek'][0].update(szoveg='És lett Jónás'), 'KAROLI'),
                ('nem létező pár', lambda d: d['versek'][0]['parok'].append([9, 1]), 'PAR'),
                ('sablonjel', blokk('vers.x', IG, '<p>{{ nev }}</p>'), 'SABLONJEL'),
                ('üres blokk', blokk('vers.x', IG, '<p> </p>'), 'BLOKK'),
                ('hiányzó blokk', lambda d: d['blokk'].pop('vers.x'), 'BLOKK'),
                ('más szoftver neve', lambda d: d['elemek']['kartyak'][1].update(nev='Szókártya (Logos)'), 'SZOFTVERNEV'),
                ('jelöletlen angol', blokk('vers.x', IG, '<p>the word of the Lord</p>'), 'ANGOL'),
                ('más szó alaktana', blokk('szo.ebben', 'H1961@' + IG, '<p>Alak: x (Np)</p>'), 'EBBEN'),
                ('más szó görög párja', blokk('szo.ebben', 'H1961@' + IG, '<p>x (Vqw3ms)</p><p>(LXX): <a>καὶ</a></p>'), 'EBBEN')):
            with self.subTest(nev):
                self.assertIn(kod, self.kodok(valt))

    def test_html(self):
        d = json.loads(json.dumps(jo_adat()))
        b, sz = kapu.html_kapu(html(d), d)
        self.assertEqual(b, [])
        self.assertEqual((sz['bontva'], sz['kartya']), (1, 3))
        jo = html(d)
        for nev, rossz, kod in (
                ('nincs egész szó', jo.replace('<div class="eszo-egesz">', '<div class="mas">'), 'KERET'),
                ('az egész szó alul áll', jo.replace('<div class="eszo"><div class="eszo-egesz">', '<div class="eszo"><i></i><div class="eszo-egesz">'), 'KERET'),
                ('hiányzó magyar pár', jo.replace('<div class="hu">lőn</div>', ''), 'KARTYA'),
                ('sablonjel', jo.replace('<p>', '<p>{{x}}', 1), 'SABLONJEL'),
                ('hiányzó vers', jo.replace('data-ig=', 'data-x='), 'KARTYASOR'),
                ('külső erőforrás', jo.replace('<p>', '<img src="https://pelda.invalid/a.png"><p>', 1), 'KULSO')):
            with self.subTest(nev):
                self.assertIn(kod, {k for k, _ in kapu.html_kapu(rossz, d)[0]})
        regi = copy.deepcopy(d)
        regi['versek'][0]['szoveg'] = 'más'
        self.assertIn('BEAGYAZAS', {k for k, _ in kapu.html_kapu(jo, regi)[0]})

    def test_angol_jeloles(self):
        t = '<table><tr><th>Domén</th><th>Más</th></tr><tr><td>the name of God</td><td>x</td></tr><tr><td>Vég <span lang="en">End</span></td><td>y</td></tr></table>'
        j = angol.jelol('szo.sdbh', t)
        self.assertIn('<td class="en-er" lang="en">the name of God</td>', j)
        self.assertIn('<td>Vég <span lang="en">End</span></td>', j)
        self.assertIn('Domén (ahol nincs magyar: angol eredeti)', j)
        self.assertEqual(angol.gyanus('<p>of the word</p>'), ['of the word'])
        # egy magyar szó a bekezdésben nem rejti el az angol részt; a magyar mondat nem gyanús
        self.assertEqual(angol.gyanus('<p>két párhuzamos alak: appear to be two parallel formations of the word</p>')[0][-48:], 'appear to be two parallel formations of the word')
        self.assertEqual(angol.gyanus('<p>a mi be is van -on/-en és to</p>'), [])
        self.assertEqual(angol.gyanus('<p lang="en">of the word</p><p>ige: a szó</p>'), [])
        self.assertIn('en-maradek', angol.jelol('szo.bdb_apparatus', '<p>of the word</p>'))
        self.assertNotIn('en-maradek', angol.jelol('vers.x', '<p>of the word</p>'))

    def test_felulet_nevutkozes(self):
        """A felület függvényét nem fedheti el azonos nevű helyi változó (2026-12-24: `ures`, a vezérlősáv be sem töltődött)."""
        with open(os.path.join(os.path.dirname(os.path.abspath(kapu.__file__)), 'sablon.js'), encoding='utf-8') as f:
            js = f.read()

        def utkozok(js):
            fv = set(re.findall(r'^function (\w+)\(', js, re.M))
            return [n for v in re.findall(r'\bvar ([^;]*);', js) for n in re.findall(r'(?:^|,)\s*(\w+)\s*(?==|,|$)', v) if n in fv]
        self.assertEqual(utkozok(js), [])
        self.assertEqual(utkozok('function ures(e) { return 1; }\nfunction b() { var ures = [], x; }\n'), ['ures'])


if __name__ == '__main__':
    unittest.main()
