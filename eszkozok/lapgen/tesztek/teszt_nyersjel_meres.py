"""A nyersjel-mérés regressziós próbája (F0.70): a szótári magyar szövegben az „[ET]”, a „,;” és a betű+szám+görög
tapadás 0, a páratlan zárójeles szócikkek száma a mért plafon alatt marad (csak csökkenhet; a javításkor a plafon
leszállítandó). A mérő a lapgen kapuját használja (`eszkozok/nyersjel_meres.py`)."""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from lapgen.tesztek import kozos  # noqa: E402,F401

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

import nyersjel_meres as M  # noqa: E402

PLAFON_ZAROJEL = {'BDB': 609, 'Thayer': 482}   # mérve 2026-12-01 (F0.81 C): az F0.70 Batch-javítás visszavétele után (DT-F081c); korábban BDB 70, Thayer 6


class NyersjelMeres(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ossz = M.osszesit(M.meres())

    def test_gepi_tipusok_nullan(self):
        for szotar, d in self.ossz.items():
            for tipus in ('ET', 'VESSZO_PONTOSVESSZO', 'TAPADAS'):
                self.assertEqual(d['tipus'][tipus], 0, '%s %s' % (szotar, tipus))

    def test_zarojel_nem_nohet(self):
        for szotar, plafon in PLAFON_ZAROJEL.items():
            self.assertLessEqual(self.ossz[szotar]['tipus']['ZAROJEL'], plafon, szotar)


if __name__ == '__main__':
    unittest.main()
