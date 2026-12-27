#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""teszt_olvaso_kiserlet.py -- F281: a kísérleti olvasófelület kapujának (`eszkozok/olvaso_kiserlet/kapu.py`) tesztje.

Egy kis, kézzel írt egyversnyi adaton: a jó eset átmegy, és minden hibaosztály (angol glossza, nyelvtani fejrész, szakszó, nyers kód,
rossz írottszó-határ, sablonjel, jelöletlen angol, hiányzó blokk, rossz „Ebben a versben” kártya, hibás kártyasor, elemhez kötött kiejtés, címkézetlen
hibás jelentés, csak az Újszövetségből számolt görög szó) bukik. A BDB-összefűzést (`folytatas.py`) kézi mintán és a H0595 sorainak rögzített másolatán méri.
Futtatás: python eszkozok/teszt_olvaso_kiserlet.py
"""
import base64
import copy
import gzip
import json
import os
import re
import shutil
import subprocess
import sys
import unittest

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'olvaso_kiserlet'))
import angol  # noqa: E402
import folytatas  # noqa: E402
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
    el[2]['k'] = 'jóná'   # egyelemű szó: a kiejtés az elemé is
    szavak = [{'g': 0, 'a': 'וַֽיְהִי֙', 'db': 2, 'k': 'vájhí'}, {'g': 1, 'a': 'יוֹנָ֥ה', 'db': 1, 'k': 'jóná'}]
    return {'versek': [{'ig': IG, 'v': 1, 'szoveg': 'És lőn Jónás', 'el': el, 'szavak': szavak, 'parok': [[1, 1], [2, 2]],
                        'hu': [{'n': 1, 's': 'És', 'i': 0, 'e': 2}, {'n': 2, 's': 'lőn', 'i': 3, 'e': 6}, {'n': 3, 's': 'Jónás', 'i': 7, 'e': 12}]}],
            'elemek': {'kartyak': [{'id': 'szo.ebben', 'nyelv': 'vegyes'}, {'id': 'vers.x', 'nyelv': 'hu'}], 'lekerdezesek': [], 'formak': []},
            'blokk': blokk, 'valasz': {}, 'kwic': {}, 'celvers': {}}


def forras():
    return {'bdb': kapu.defaultdict(list, {'H1961': ['to come to pass and to be with him']}), 'kivetel': {}, 'mac': {IG: [('o10', 'ו', 'C'), ('o12', 'יהי', 'Vqw3ms'), ('o21', 'יונה', 'Np')]}, 'karoli': {IG: ['És lőn Jónás']},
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
        '<div class="eszo"><div class="eszo-egesz">%s</div><div class="eszo-kiej">vájhí</div><div class="eszo-elemek">%s%s</div></div><div class="eszo"><div class="eszo-elemek">%s</div></div>' % (
            e[0]['a'] + e[1]['a'], ek(1, e[0]['a'], 'H9001', 'és', e[0]['mf'], 'És'), ek(2, e[1]['a'], 'H1961', 'lenni', e[1]['mf'], 'lőn'),
            ek(3, e[2]['a'], 'H3124', 'Jónás', e[2]['mf'], '—')))
    folyo = '<p><span class="fszo"><span class="fs">%s</span><span class="fs">%s</span></span> <span class="fszo">%s</span></p>' % tuple(x['a'] for x in e)
    hk = ''.join('<div class="hk" data-hu="%d">x</div>' % i for i in (1, 2, 3))
    return ('<!DOCTYPE html>\n<!-- # GENERÁLT: x -->\n<html><body><section class="vb" data-ig="%s">%s%s%s</section>'
            '<script type="application/json" id="adat">%s</script><script type="application/octet-stream" id="adat-nagy">%s</script></body></html>') % (
                IG, folyo, kartyak, hk, kis, nagy)


def hiba(**m):
    return dict({'strong': 'H1961', 'ig': IG, 'mezo': 'rovid', 'latszik': 'lenni', 'helyes': 'lőn', 'leiras': 'x', 'forras': 'y', 'megszunt': False}, **m)


def felulet_js():
    with open(os.path.join(os.path.dirname(os.path.abspath(kapu.__file__)), 'sablon.js'), encoding='utf-8') as f:
        return f.read()


class KapuTeszt(unittest.TestCase):
    def setUp(self):
        self._e = kapu.ELEMSZAM
        kapu.ELEMSZAM = {'kartyak': 2, 'lekerdezesek': 0, 'formak': 0}

    def tearDown(self):
        kapu.ELEMSZAM = self._e

    def kodok(self, valt, kivetel=None):
        d, fo = copy.deepcopy(jo_adat()), forras()
        fo['kivetel'] = kivetel or {}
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
                ('az egész szó kiejtése a tőhöz kötve', e(1, k='vájhí'), 'KIEJTES'),
                ('kiejtés nélküli írott szó', lambda d: d['versek'][0]['szavak'][0].update(k=''), 'KIEJTES'),
                ('más szó görög párja', blokk('szo.ebben', 'H1961@' + IG, '<p>x (Vqw3ms)</p><p>(LXX): <a>καὶ</a></p>'), 'EBBEN')):
            with self.subTest(nev):
                self.assertIn(kod, self.kodok(valt))

    def test_hibas_jelentes_cimkeje(self):
        """A hibás jelentés minden táblázatban a közös `data-jel` jelet viseli; a jel nélküli sor bukik."""
        def valt(cella):
            def f(d):
                d['ismert_hibak'] = [hiba()]
                d['strongok'] = {'H1961': {'hu': 'lenni'}}
                d['blokk']['vers.x']['adat'][IG] = '<table><tr><td><a data-strong="H1961">H1961</a></td><td>%s</td></tr></table>' % cella
            return f
        self.assertEqual(self.kodok(valt('<span class="jelentes" data-jel="H1961@Jón 1:1">lenni</span>')), set())
        self.assertIn('HIBACIMKE', self.kodok(valt('lenni')))
        self.assertIn('HIBACIMKE', self.kodok(valt('<b>lenni</b>')))

        def fejjel(fej):
            f = valt('lenni')

            def g(d):
                f(d)
                a = d['blokk']['vers.x']['adat']
                a[IG] = a[IG].replace('<table>', '<table><tr><th>Strong</th><th>%s</th></tr>' % fej)
            return g
        self.assertIn('HIBACIMKE', self.kodok(fejjel('Rövid jelentés')))
        self.assertEqual(self.kodok(fejjel('Károli-szó')), {'HIBAJEGYZEK'})   # a Károli szava azonos lehet a jelentéssel; címkét így semmi nem kap

    def test_cimke_csak_a_hibas_szovegen(self):
        """A címke a hibás szövegre kerül: a görög kulcsú sor héber jelentésére is, a szó jó rövid jelentésére és más versére nem."""
        jel = '<table><tr><td><span class="jelentes" data-jel="H1961@%s">%s</span></td></tr></table>'

        def valt(h, html_, kid='vers.x', kulcs=IG):
            def f(d):
                d['ismert_hibak'] = [h]
                d['strongok'] = {'H1961': {'hu': 'lenni'}, 'G1096': {'hu': 'lenni valamivé'}}
                d['versek'][0]['el'][1].update(lxx_s='G1096', jp={'o': 'bdb_idezi', 'szoveg': 'lőn Jón 1:1.', 'utvonal': 'x'})
                d['blokk'][kid]['adat'][kulcs] = html_
            return f

        def pd3(html_):
            def f(d):
                valt(hiba(mezo='pont', latszik='lőn Jón 1:1.'), None)(d)
                kapu.ELEMSZAM['lekerdezesek'] = 1
                d['elemek']['lekerdezesek'] = [{'id': 'PD3'}]
                d['valasz']['PD3'] = {'hatokor': 'szo', 'adat': {'G1096@' + IG: html_}}
            return f
        self.assertEqual(self.kodok(valt(hiba(), jel % (IG, 'lenni'))), set())
        # PD3: a görög szó válaszában a héber pár hibás szövege jel nélkül (a 3. ellenőrzés 1. eltérése), illetve jellel
        self.assertIn('HIBACIMKE', self.kodok(pd3('<table><tr><th>Jelentés</th></tr><tr><td>lőn Jón 1:1.</td></tr></table>')))
        self.assertNotIn('HIBACIMKE', self.kodok(pd3(jel % (IG, 'lőn Jón 1:1.'))))
        # a jelentéspont hibája a jó rövid jelentésre írva (2. eltérés): bukik
        self.assertIn('HIBACIMKE', self.kodok(valt(hiba(mezo='pont'), jel % (IG, 'lenni'))))
        # a jel idegen szövegen áll
        self.assertIn('HIBACIMKE', self.kodok(valt(hiba(), jel % (IG, 'menni'))))
        self.assertIn('HIBAJEGYZEK', self.kodok(valt(hiba(helyes=''), jel % (IG, 'lenni'))))
        hibak = [hiba(), hiba(strong='H2904', ig=None, latszik='elvetni'), hiba(strong='H5088', mezo='pont', latszik='5 lista Jón 1:16.')]
        esetek = [('H1961', IG, 'lenni', 1), ('H1961', 'Jón 1:7', 'lenni', 0), ('H1961', None, 'lenni', 0), ('H1961', IG, 'támadni', 0),
                  ('H2904', None, 'elvetni', 1), ('H2904', 'Jón 1:4', ' elvetni ', 1), ('H5088', IG, 'fogadalom', 0), ('H5088', IG, '5 lista  Jón 1:16', 1)]
        self.assertEqual([len(kapu.szoveg_hibai(hibak, *e[:3])) for e in esetek], [e[3] for e in esetek])
        node = shutil.which('node')
        if not node:
            self.skipTest('nincs node: a felület saját függvénye nem futtatható')
        js = felulet_js()
        kod = ''.join(re.search(r'^function %s\(.*?^}\n|^function %s\(.*}\n' % (n, n), js, re.M | (re.S if n == 'szovegHibai' else 0)).group(0) for n in ('hibaSzovege', 'szovegHibai'))
        kod += 'var b = JSON.parse(require("fs").readFileSync(0, "utf8"));\nconsole.log(JSON.stringify(b.esetek.map(function (e) { return szovegHibai(b.hibak, e[0], e[1], e[2]).length; })));'
        ki = subprocess.run([node, '-e', kod], input=json.dumps({'hibak': hibak, 'esetek': esetek}), capture_output=True, text=True, encoding='utf-8', check=True).stdout
        self.assertEqual(json.loads(ki), [e[3] for e in esetek])

    def test_kiemeles_egesz_szon(self):
        """A konkordancia kiemelése a pár egész szaván áll: „e” nem az „Egymásnak” része."""
        def valt(karoli, h):
            def f(d):
                d['celvers'][IG] = 'Egymásnak: mi miatt van e veszedelem'
                d['kwic']['H1961'] = {'ossz': 1, 'sorok': [{'ig': IG, 'karoli': karoli, 'h': h}]}
            return f
        self.assertEqual(self.kodok(valt('e', [[24, 25]])), set())
        self.assertEqual(self.kodok(valt(None, [])), set())
        self.assertIn('KIEMELES', self.kodok(valt('E', [[0, 1]])))
        self.assertIn('KIEMELES', self.kodok(valt('e', [])))

    def test_nyers_jel(self):
        """A forrás belső jele nem kerül az olvasó elé; a magyar UBS-fordítás nem „angol eredeti”."""
        self.assertEqual(angol.tiszta('<p>&lt;i&gt;a.vad&lt;/i&gt; {L:αἷμα&lt;SDBG:αἷμα:000000&gt;}[a] {D:8.64} x{N:001} ({S:04001203900042})</p>'),
                         '<p><i>a.vad</i> αἷμα x (Mt 12:39)</p>')

        def valt(d):
            d['blokk']['vers.x']['adat'][IG] = '<p>&lt;i&gt;a.vad&lt;/i&gt;</p>'
        self.assertIn('NYERSJEL', self.kodok(valt))
        ubs = '<div class="ubs-jelentes"><p><b>1. %s</b> · <span class="megj">Name</span></p><p>%s</p></div>'
        hu = angol.jelol('szo.ubs_dntg', ubs % ('Szellem', 'a Szentháromság harmadik személye'))
        self.assertEqual((hu.count('hu-ford'), hu.count('lang="en"')), (2, 1))
        self.assertEqual(angol.jelol('szo.ubs_dntg', ubs % ('blood', 'red liquid')).count('lang="en"'), 2)

    def test_gorog_osszes_vers(self):
        def valt(h, reszek=((35, 35), (1, 1)), sorok=1):
            def f(d):
                d['elemek']['lekerdezesek'] = [{'id': 'P1'}]
                d['valasz']['P1'] = {'hatokor': 'szo', 'adat': {'G0310': h}}
                d['kwic']['G0310'] = {'ossz': sum(a for a, _ in reszek), 'reszek': [{'nev': 'x', 'ossz': a, 'db': b} for a, b in reszek], 'sorok': [{'ig': IG}] * sorok}
                d['celvers'][IG] = 'x'
            return f
        jo = '<h3>Az összes vers (35)</h3><h4>Septuaginta, a görög Ószövetség: 34 vers</h4><h4>Újszövetség: 1 vers</h4>'
        kapu.ELEMSZAM['lekerdezesek'] = 1
        self.assertEqual(self.kodok(valt(jo)), set())
        self.assertIn('GOROG', self.kodok(valt('<h3>Az összes vers (1)</h3>')))
        self.assertIn('GOROG', self.kodok(valt(None)))
        self.assertIn('GOROG', self.kodok(valt(jo, sorok=0)))
        self.assertEqual(self.kodok(valt('<h3>Az összes vers</h3><p>Ennek a számnak nincs külön előfordulása: ragozott alak száma.</p>', ((0, 0),), 0)), set())

    def test_angol_a_magyar_helyen(self):
        """K3: az angol szótár öt szava a magyar kártyán bukik; az angol részlet csak név szerinti kivétellel áll meg, és a fölös kivétel is bukik."""
        def valt(h):
            def f(d):
                kapu.ELEMSZAM['kartyak'] = 3
                d['elemek']['kartyak'].append({'id': 'szo.bdb_apparatus', 'nyelv': 'vegyes'})
                d['blokk']['szo.bdb_apparatus'] = {'hatokor': 'szo', 'adat': {s: h if s == 'H1961' else None for s in ('H9001', 'H1961', 'H3124')}}
            return f
        self.assertEqual(self.kodok(valt('<p>lenni</p><details lang="en">to come to pass and to be with him</details>')), set())
        self.assertIn('ANGOL', self.kodok(valt('<p>lenni; to come to pass and to be with him</p>')))
        idezet = '<p>lenni (<span class="en-maradek" lang="en">it is to be</span>)</p>'
        self.assertIn('ANGOL', self.kodok(valt(idezet)))
        self.assertEqual(self.kodok(valt(idezet), {('H1961', 'it is to be'): 'idézet'}), set())
        self.assertIn('KIVETEL', self.kodok(valt('<p>lenni</p>'), {('H1961', 'it is to be'): 'idézet'}))

    def test_html(self):
        d = json.loads(json.dumps(jo_adat()))
        b, sz = kapu.html_kapu(html(d), d)
        self.assertEqual(b, [])
        self.assertEqual((sz['bontva'], sz['kartya']), (1, 3))
        jo = html(d)
        for nev, rossz, kod in (
                ('nincs egész szó', jo.replace('<div class="eszo-egesz">', '<div class="mas">'), 'KERET'),
                ('az egész szó alul áll', jo.replace('<div class="eszo"><div class="eszo-egesz">', '<div class="eszo"><i></i><div class="eszo-egesz">'), 'KERET'),
                ('a kiejtés a tő kártyáján', jo.replace('<div class="eszo-kiej">vájhí</div>', ''), 'KIEJTES'),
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
        # ékezet nélküli magyar szavak közt álló idézet: csak az angol szó számít (az 1. javítókör hibája)
        for t, vart in (('a mi on, at szavunk', []), ('amelyet mi up on, on to', ['up on, on to']), ('b. in (on) valamely hely', [])):
            self.assertEqual(angol.gyanus('<p>%s</p>' % t), vart, t)
        self.assertEqual(angol.gyanus('<p>legyenek (R. V. to walk in</p>'), ['to walk in'])
        self.assertEqual(angol.gyanus('<p>a Journal of the Society for</p>'), ['Journal of the Society for'])
        self.assertEqual(angol.gyanus('<p lang="en">of the word</p><p>ige: a szó</p>'), [])
        self.assertIn('en-maradek', angol.jelol('szo.bdb_apparatus', '<p>of the word</p>'))
        self.assertNotIn('en-maradek', angol.jelol('vers.x', '<p>of the word</p>'))

    def test_folytatas(self):
        """Az üres magyar szakasz helyére soha nem az angol kerül: a folytatás összefűződik, a magyar nélküli pont feliratot kap."""
        def s(n, ut, szoveg, jelolo=''):
            return {'sorszam': str(n), 'bdb_id': 'B1', 'resz': '', 'utvonal': ut, 'jel': '', 'jelolo': jelolo, 'szoveg': szoveg}

        def h(szoveg, kat='illeszkedik'):
            return {'szoveg_hu': szoveg, 'kategoria': kat}
        sorok = [s(1, 'cim', 'H1. x'), s(2, 'fej', 'word (once'), s(3, 'fej', 'and Gen 3:10; 7:4)'), s(4, '-/1/-', 'to be, see'), s(5, '-/1/-', 'Pi`el above)'),
                 s(6, '-/2/-', 'to go Exod 1:1'), s(7, '-/3/-', 'to die Exod 9:9'), s(8, '-/4/-', 'to see')]
        hu = {'2': h('szó (egyszer és 1Móz 3:10; 7:4)'), '3': h('', 'jelolo_nelkul'), '4': h('lenni, l. fent Pi`el; menni 2Móz 1:1'), '5': h('', 'jelolo_nelkul'),
              '6': h('rossz szöveg', 'elakad'), '7': h('', 'elakad'), '8': h('', 'elakad')}
        self.assertEqual([a for _, a in folytatas.sorol(sorok, hu)], ['magyar', 'folytatas', 'magyar', 'folytatas', 'folytatas', 'nincs', 'nincs'])
        uj, uj_hu = folytatas.osszefuz(sorok, hu)
        self.assertEqual([r['szoveg'] for r in uj if r['sorszam'] not in uj_hu],
                         ['H1. x', '', '', folytatas.MASUTT, folytatas.NINCS, folytatas.NINCS])
        self.assertEqual(sorok[2]['szoveg'], 'and Gen 3:10; 7:4)')   # a bemenet (az angol eredeti) nem változik

    def test_h0595(self):
        """A szerkesztő példája (H0595): a magyar kártya egyetlen sora sem az angol szöveg (rögzített másolaton, nem az élő táblán)."""
        with open(os.path.join(os.path.dirname(os.path.abspath(kapu.__file__)), 'minta_h0595.json'), encoding='utf-8') as f:
            minta = json.load(f)
        sorok, hu = minta['sorok'], minta['hu']
        uj, uj_hu = folytatas.osszefuz(sorok, hu)
        test = ' '.join(uj_hu[r['sorszam']]['szoveg_hu'] if r['sorszam'] in uj_hu else r['szoveg'] for r in uj if r['utvonal'] != 'cim')
        self.assertIn('két párhuzamos képzés', test)
        self.assertEqual(angol.angol_futamok(test), [])
        self.assertEqual(kapu.ablakok(test) & set().union(*(kapu.ablakok(r['szoveg']) for r in sorok)), set())

    def test_felulet_egy_jelentes_fuggveny(self):
        """A felületen magyar jelentés csak a `jelentes` függvényen át jelenik meg, a kész blokk és a sorkivonat a `jelolHiba`-n megy át."""
        with open(os.path.join(os.path.dirname(os.path.abspath(kapu.__file__)), 'sablon.js'), encoding='utf-8') as f:
            sorok = f.read().split('\n')
        for sor in sorok:
            if re.search(r'\b(?:itt|szoHu)\(\w|\b(?:st|x|D\.strongok\[\w+\])\.hu\b', sor) and not re.match(r'function (?:itt|szoHu)\(', sor):
                self.assertTrue('jelentes(' in sor or 'szovegHibai(' in sor or 'toLowerCase()' in sor, sor)
        self.assertEqual(sum('jelolHiba(' in s for s in sorok), 3)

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
