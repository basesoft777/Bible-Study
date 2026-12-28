#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
eszkozok/teszt_ellenoriz_11.py -- DT-F11i: az eszkozok/ellenoriz.py 11.
szabalyanak (res-forras egyezes) datumfuggetlensege. Az elvart res-szoveg a
lapon allo proveniencia-sor `ts=` ertekevel generalodik, nem a mai nappal;
a ts-en kivuli eltérés tovabbra is SÉRTÉS.

A repo elo adataval fut (lexikon/ISTENTISZT-001_TUDOMANYOS.md, adat/), a
lapot csak memoriaban modositja; a "ma" a general.TS atallitasaval szimulalt.

    python eszkozok/teszt_ellenoriz_11.py
"""

import os
import sys
import tempfile
import unittest
from unittest import mock

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import ellenoriz as E  # noqa: E402
import general as G  # noqa: E402
import lexikon_general as LG  # noqa: E402

MOTIVUM = 'ISTENTISZT-001'
ADATRESEK = ('2b', 'minosites', 'alatamasztas')
LAP = os.path.join(E.ROOT, 'lexikon', '%s_TUDOMANYOS.md' % MOTIVUM)


def _lap():
    with open(LAP, encoding='utf-8') as fh:
        return fh.read()


def _egyezik(lap, res):
    r = LG.res_forras_sorok()[(MOTIVUM, res)]
    elvart, tenyleges = E.res_elvart_es_tenyleges(LG, lap, MOTIVUM, res, r)
    return E.res_egyezik(elvart, tenyleges)


class Szabaly11Ts(unittest.TestCase):
    def setUp(self):
        self.eredeti_ts = G.TS
        self.lap = _lap()
        # a lapon allo ts (a generalas napja) -- a "ma" ennel kesobbi
        # DT-F174a: az adat nelkuli 2b res nem all a lapon, ezert a ts a minosites resbol
        self.lap_ts = E.res_lap_ts(LG.res_torzs_lapbol(self.lap, {'id': MOTIVUM}, 'minosites'), MOTIVUM)
        self.assertIsNotNone(self.lap_ts, 'a minosites resben nincs proveniencia-ts')

    def tearDown(self):
        G.TS = self.eredeti_ts

    def test_pozitiv_korabbi_ts_ma_is_rendben(self):
        G.TS = '2099-12-31'  # a generalas utani barmelyik nap
        for res in ADATRESEK:
            with self.subTest(res=res):
                self.assertTrue(_egyezik(self.lap, res))

    def test_pozitiv_tegnapi_ts(self):
        # a lapon tegnapi ts all, ma van ma: RENDBEN
        lap = self.lap.replace('ts=%s`*' % self.lap_ts, 'ts=2026-10-18`*')
        G.TS = '2026-10-19'
        for res in ADATRESEK:
            with self.subTest(res=res):
                self.assertTrue(_egyezik(lap, res))

    def test_negativ_tartalmi_elteres_serteses(self):
        G.TS = '2099-12-31'
        torzs = LG.res_torzs_lapbol(self.lap, {'id': MOTIVUM}, 'alatamasztas')
        prov_kezdet = torzs.rindex('*Proveniencia:')
        modositott = torzs[:prov_kezdet] + 'Beszúrt, a táblából nem következő mondat.\n\n' + torzs[prov_kezdet:]
        lap = self.lap.replace(torzs, modositott, 1)
        self.assertNotEqual(lap, self.lap)
        self.assertFalse(_egyezik(lap, 'alatamasztas'))

    def test_negativ_forraslista_elteres_serteses(self):
        # a proveniencia-sor ts-en kivuli resze sem lazul
        lap = self.lap.replace('forras=adat/kapcsolatok.tsv |', 'forras=adat/mas.tsv |', 1)
        self.assertNotEqual(lap, self.lap)
        self.assertFalse(_egyezik(lap, 'alatamasztas'))

    def test_ts_nelkul_regi_viselkedes(self):
        self.assertIsNone(E.res_lap_ts('nincs proveniencia', MOTIVUM))
        self.assertIsNone(E.res_lap_ts(
            '*Proveniencia: `scope=id:MAS-001 | forras=adat/x.tsv | ts=2026-01-01`*', MOTIVUM))

    def test_szabaly_rendben_kesobbi_napon(self):
        G.TS = '2099-12-31'
        self.assertEqual(E.szabaly11_res_forras_egyezes(os.path.join(E.ROOT, 'adat')).verdict, 'RENDBEN')


class Szabaly11TsUjSzerkezet(unittest.TestCase):
    """F178 utóhatás: az új szerkezetű lapon (HAMART-001) a nyers proveniencia-sor az olvasói sor végén,
    HTML-megjegyzésben áll; a ts-t onnan is ki kell olvasni, különben a generálás utáni naptól SÉRTÉS."""
    UJ = 'HAMART-001'

    def setUp(self):
        self.eredeti_ts = G.TS
        with open(os.path.join(E.ROOT, 'lexikon', '%s_TUDOMANYOS.md' % self.UJ), encoding='utf-8') as fh:
            self.lap = fh.read()

    def tearDown(self):
        G.TS = self.eredeti_ts

    def test_ts_a_megjegyzesbol(self):
        torzs = LG.res_torzs_lapbol(self.lap, {'id': self.UJ}, 'minosites')
        self.assertIn('<!-- eredeti: *Proveniencia: `scope=id:%s' % self.UJ, torzs)
        self.assertIsNotNone(E.res_lap_ts(torzs, self.UJ))

    def test_kesobbi_napon_rendben(self):
        G.TS = '2099-12-31'
        r = LG.res_forras_sorok()[(self.UJ, 'minosites')]
        elvart, tenyleges = E.res_elvart_es_tenyleges(LG, self.lap, self.UJ, 'minosites', r)
        self.assertTrue(E.res_egyezik(elvart, tenyleges))


def _minosites_lap(sorok):
    return '\n'.join(['| Igehely | Miért került a vizsgálatba | Indok |', '|---|---|---|'] +
                     ['| %s | (a) | %s |' % x for x in sorok] + ['', '(a) A Károli-fordítás kereszthivatkozása.'])


def _alat_lap(sorok):
    return '\n'.join(['| Kapcsolat | Alátámasztás |', '|---|---|'] + ['| %s | %s |' % x for x in sorok] +
                     ['', '(a) A magas bizonyosság ezen a mért egyezésen áll.'])


class Szabaly11UjGenerator(unittest.TestCase):
    """DT-F241dmz: az új generátor lapján a tartalom egyezik a táblával (két irányban), a forrássor az `eredeti`-vel."""
    MIN_VART = [('1Móz 3:15', 'elutasítva'), ('Jón 1:5', 'nyitva')]
    MIN_LAP = [('1Móz 3:15', '(b) Nincs kapocs.'), ('Jón 1:5', '**nyitott döntés**: kérdés.')]
    ALAT_LAP = [('A → B', 'Mért: közös szó. (a)'), ('C → D; E → F', 'Másik indok.')]
    FO = 'Mért: közös szó; a magas bizonyosság ezen a mért egyezésen áll.'
    PROV = '*Proveniencia: scope=manual | forras=x.md | ts=2026-11-05*'
    ELVART = 'Első mondat.\n\n' + PROV
    TENYLEGES = 'Első mondat.\n\n*Forrás: kézi szerkesztés.*<!-- eredeti: ' + PROV + ' -->'

    def _alat_vart(self):
        return [('A → B', {E._indok_alak(self.FO)}), ('C → D', {'Másik indok.'}), ('E → F', {'Másik indok.'})]

    def _min(self, sorok):
        return E.res_tartalom_elteresek(_minosites_lap(sorok), 'minosites', self.MIN_VART)

    def _alat(self, sorok):
        return E.res_tartalom_elteresek(_alat_lap(sorok), 'alatamasztas', self._alat_vart())

    def _tanulmany(self, tenyleges):
        elvart, t, n = E.res_eredeti_forras(self.ELVART, tenyleges)
        return E.res_egyezik(elvart, t), n

    def test_pozitiv(self):
        self.assertEqual(self._min(self.MIN_LAP), ([], 2))
        self.assertEqual(self._alat(self.ALAT_LAP), ([], 3))
        self.assertEqual(self._tanulmany(self.TENYLEGES), (True, 1))

    def test_kivett_sor(self):
        for hibak, _n in (self._min(self.MIN_LAP[1:]), self._alat(self.ALAT_LAP[:1])):
            self.assertTrue(hibak)
        self.assertFalse(self._tanulmany('Első mondat.')[0])

    def test_tobblet_sor(self):
        self.assertTrue(self._min(self.MIN_LAP + [('Jak 3:8', 'Nincs.')])[0])
        self.assertTrue(self._alat(self.ALAT_LAP + [('G → H', 'Indok.')])[0])

    def test_atirt_dontes_es_indoklas(self):
        self.assertTrue(self._min([self.MIN_LAP[0], ('Jón 1:5', 'Nincs kapocs.')])[0])
        self.assertTrue(self._min([('1Móz 3:15', '**beépítve**'), self.MIN_LAP[1]])[0])
        self.assertTrue(self._alat([('A → B', 'Mért: más szó. (a)'), self.ALAT_LAP[1]])[0])

    def test_atirt_eredeti_forrassor(self):
        self.assertFalse(self._tanulmany(self.TENYLEGES.replace('forras=x.md', 'forras=y.md'))[0])
        self.assertFalse(self._tanulmany('Első mondat.\n\n*Forrás: kézi szerkesztés.*')[0])

    def test_atirt_prozamondat(self):
        self.assertFalse(self._tanulmany(self.TENYLEGES.replace('Első mondat.', 'Más mondat.'))[0])

    def test_szabaly_az_uj_lapon_a_tartalmat_meri(self):
        """A 11. szabály az új szerkezetű lapon a tartalmi összevetést hívja, a régin a mait."""
        torzsek = {'minosites': _minosites_lap(self.MIN_LAP), 'alatamasztas': _alat_lap(self.ALAT_LAP)}
        vart = {'minosites': self.MIN_VART, 'alatamasztas': self._alat_vart()}
        with tempfile.TemporaryDirectory() as tmp:
            os.makedirs(os.path.join(tmp, 'adat'))
            os.makedirs(os.path.join(tmp, 'lexikon'))
            with open(os.path.join(tmp, 'adat', 'res_forras.tsv'), 'w', encoding='utf-8') as fh:
                fh.write('id\tres\tforras\ttanulmany\tfejlec\n' + ''.join(
                    'PROBA-001\t%s\tadat\t\t### x\n' % res for res in E.TARTALMI_RESEK))
            lex = os.path.join(tmp, 'lexikon', 'PROBA-001_TUDOMANYOS.md')
            for fej, uj in (('## 1. Döntési út\n', True), ('régi\n', False)):
                with open(lex, 'w', encoding='utf-8') as fh:
                    fh.write(fej)
                with mock.patch.object(E, 'ROOT', tmp), \
                        mock.patch.object(E, 'res_tabla_sorai', lambda _l, _a, _i, res: vart[res]), \
                        mock.patch.object(LG, 'res_torzs_lapbol', lambda _s, _m, res: torzsek[res]), \
                        mock.patch.object(LG, 'res_torzs', lambda *a: 'a régi generátor mondata'):
                    sor = E.szabaly11_res_forras_egyezes(os.path.join(tmp, 'adat'))
                jelentes = [p for p in sor.peldak if 'elvárttól' in p]
                self.assertEqual(len(jelentes), 0 if uj else 2, sor.peldak)
                if uj:
                    self.assertIn('minosites: 2 táblasor', sor.megjegyzes)


if __name__ == '__main__':
    unittest.main(verbosity=2)
