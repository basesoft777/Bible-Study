"""teszt_f280_gyoker.py -- F280.12: a döntésnyom egy egység; a lap nem függ a döntés számozásától (helyőrző vs. végleges
szám), a régi (`szerep_kizart` -> `lexikon_general.jelolt_labjegyzet_olvasoi` -> `tablajegyzet`) és az új generátorban
(`lapgen.bemenet.vizsgalt.osszevonas_kulcs`).

Futtatás: python eszkozok/teszt_f280_gyoker.py
"""
import os
import sys
import unittest

ESZKOZOK = os.path.dirname(os.path.abspath(__file__))
if ESZKOZOK not in sys.path:
    sys.path.insert(0, ESZKOZOK)

import lexikon_general as LG  # noqa: E402
import szerep_kizart as SK  # noqa: E402
import tablajegyzet as TJ  # noqa: E402
from lapgen.bemenet import vizsgalt as VZ  # noqa: E402

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

HELYORZOS = 'DT683 · DT-F273c'
FELOLDOTT = ('DT683 · DT1113', 'DT683 · DT683', 'DT683 · DT1099')
NEM_ISMETLO = 'négy forrás összevetése (a lap munkaanyaga)'
ISMETLO = 'TSK 1Móz 4:11 (4, 2)'


def lanc(farok, dontes_ref):
    """A `szerep_kizart` jegyzet-építésének alakja, majd a valódi olvasói lánc."""
    lj = 'forrás: `adat/x.tsv` · ' + farok
    nyom = SK.nyom_lapra(dontes_ref)
    if nyom:
        lj += ' · a döntés nyoma: `%s`' % nyom
    return TJ.olvasoi_jegyzet(LG.jelolt_labjegyzet_olvasoi(lj))


def lap(jegyzet):
    return '\n'.join(['## 3. Kizárt helyek', '', '| Hely | Miért lett jelölt |', '|---|---|',
                      '| 1Móz 4:11 | valami[^a1] |', '', '[^a1]: ' + jegyzet, ''])


class RegiGenerator(unittest.TestCase):
    def egyezik(self, farok):
        h = lanc(farok, HELYORZOS)
        for ref in FELOLDOTT:
            self.assertEqual(h, lanc(farok, ref), ref)
            self.assertEqual(TJ.tabla_ala(lap(h)), TJ.tabla_ala(lap(lanc(farok, ref))), ref)
        return h

    def test_nem_ismetlo(self):
        h = self.egyezik(NEM_ISMETLO)
        self.assertIn('kereszthivatkozás-naplója', h)
        self.assertNotIn('DT', h)

    def test_ismetlo_tsk(self):
        h = self.egyezik(ISMETLO)
        self.assertIn('TSK-ajánlás', h)

    def test_nyom_szegmens_utan_azonosito_kiesik(self):
        for t in ('forrás: `x` · a motívum adattáblái · döntés: `DT683` · szerkesztői döntés',
                  'forrás: `x` · a motívum adattáblái · döntés: `DT683` · szerkesztői döntés, 2026-12-08',
                  'forrás: `x` · a motívum adattáblái · döntés: `DT683` · N1099 · DT-F273c'):
            self.assertEqual(TJ.olvasoi_jegyzet(t), 'Forrás: `x`; a motívum adattáblái.', t)

    def test_negativ_nem_kapcsolodo_szerkesztoi_dontes_marad(self):
        j = TJ.olvasoi_jegyzet('forrás: `x` · szerkesztői döntés K12 · a motívum adattáblái')
        self.assertIn('szerkesztői döntés', j)
        j = TJ.olvasoi_jegyzet('forrás: `x` · szerkesztői döntés · a motívum adattáblái')
        self.assertIn('szerkesztői döntés', j)     # nem a „döntés:” szegmens után áll


class UjGenerator(unittest.TestCase):
    def csoportok(self, refek):
        kulcsok = [VZ.osszevonas_kulcs('f', 'i', 'D', r) for r in refek]
        return [[j for j, k2 in enumerate(kulcsok) if k2 == k] for k in kulcsok]

    def test_osszevonas_mindket_allapotban_azonos(self):
        helyorzo = ['DT683 · DT-F273c', 'DT683 · DT-F273d', 'DT683 · DT-F273c']
        vegleges = ['DT683 · DT1113', 'DT683 · DT1114', 'DT683 · DT1113']
        self.assertEqual(self.csoportok(helyorzo), self.csoportok(vegleges))
        self.assertEqual(self.csoportok(helyorzo), [[0, 2], [1], [0, 2]])


if __name__ == '__main__':
    unittest.main()
