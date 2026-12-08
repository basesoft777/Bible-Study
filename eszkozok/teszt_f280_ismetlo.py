"""teszt_f280_ismetlo.py -- F280.5 (DT-F280a): a csak „; szerkesztői döntés” végződést hozzátevő jegyzet is ismétlő
(`tablajegyzet.ismetlo_jegyzet`), így a lap nem függ a döntés számozásától (helyőrző vs. végleges DT-szám).

Futtatás: python eszkozok/teszt_f280_ismetlo.py
"""
import os
import sys
import unittest

ESZKOZOK = os.path.dirname(os.path.abspath(__file__))
if ESZKOZOK not in sys.path:
    sys.path.insert(0, ESZKOZOK)

import tablajegyzet as TJ  # noqa: E402

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

TSK_CELLA = '| TSK-ajánlás az 1Móz 4:11 helyről, 4, 2 szavazat |'
VEG = '; szerkesztői döntés'


def csop_cella(n):
    return '| 1Móz 1:1 | a csoportosan kizárt %d vers közül az első |' % n


class Ismetlo(unittest.TestCase):
    def test_tsk_mindket_alakban(self):
        for j in ('Forrás: TSK-ajánlás (1Móz 4:11).', 'Forrás: TSK-ajánlás (1Móz 4:11)%s.' % VEG,
                  'Forrás: TSK-ajánlás (1Móz 4:11)%s, 2026-12-08.' % VEG):
            self.assertTrue(TJ.ismetlo_jegyzet(j, TSK_CELLA), j)

    def test_csoportos_mindket_alakban(self):
        for n in (9, 1, 25, 15):
            for j in ('Forrás: csoportos kizárás, %d vers.' % n, 'Forrás: csoportos kizárás, %d vers%s.' % (n, VEG),
                      'Forrás: csoportos kizárás, %d vers%s, 2026-12-08.' % (n, VEG)):
                self.assertTrue(TJ.ismetlo_jegyzet(j, csop_cella(n)), j)

    def test_negativ_tobb_adat(self):
        self.assertFalse(TJ.ismetlo_jegyzet('Forrás: TSK-ajánlás (1Móz 4:11)%s; a motívum adattáblái.' % VEG, TSK_CELLA))

    def test_negativ_mas_hely(self):
        self.assertFalse(TJ.ismetlo_jegyzet('Forrás: TSK-ajánlás (Jer 4:14)%s.' % VEG, TSK_CELLA))

    def test_negativ_mas_vers_szam(self):
        self.assertFalse(TJ.ismetlo_jegyzet('Forrás: csoportos kizárás, 8 vers%s.' % VEG, csop_cella(9)))


class TablaAla(unittest.TestCase):
    """A tabla_ala szintjén: a helyőrzős és a feloldott jegyzet ugyanazt a lapot adja, jegyzetjel nélkül."""

    def lap(self, jegyzet):
        return '\n'.join([
            '## 3. Kizárt helyek', '',
            '| Hely | Miért lett jelölt |', '|---|---|',
            '| 1Móz 4:11 | TSK-ajánlás az 1Móz 4:11 helyről, 4, 2 szavazat[^a1] |', '',
            '[^a1]: ' + jegyzet, ''])

    def test_helyorzos_es_feloldott_egyezik(self):
        helyorzos = TJ.tabla_ala(self.lap('Forrás: TSK-ajánlás (1Móz 4:11).'))
        feloldott = TJ.tabla_ala(self.lap('Forrás: TSK-ajánlás (1Móz 4:11)%s.' % VEG))
        self.assertEqual(helyorzos, feloldott)
        self.assertNotIn('[^', feloldott)
        self.assertNotIn('class="lj"', feloldott)
        self.assertNotIn('Forrás:', feloldott)

    def test_nem_ismetlo_marad(self):
        ki = TJ.tabla_ala(self.lap('Forrás: TSK-ajánlás (Jer 4:14)%s.' % VEG))
        self.assertIn('class="lj"', ki)
        self.assertIn('Jer 4:14', ki)


if __name__ == '__main__':
    unittest.main()
