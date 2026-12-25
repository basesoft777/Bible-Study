#!/usr/bin/env python
"""F241-KI23.4: a kivett_javitosorok.py mérésének ellenpéldái (bukniuk kell, ha a javítás nincs a beírt cellában)."""
import os
import sys
import unittest

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kivett_javitosorok as K  # noqa: E402

NYERS = 'a háborúban, ; de egy évszázad múlva (ας, ἡ, vége'
JAV = [(', ;', ';'), ('(ας, ἡ,', 'ας, ἡ,')]


class Vizsgal(unittest.TestCase):
    def test_mindketto_megvan(self):
        self.assertEqual(K.vizsgal(NYERS, JAV, [], 'a háborúban; de egy évszázad múlva ας, ἡ, vége'), [True, True])

    def test_ellenpelda_a_javitas_nincs_beirva(self):
        self.assertEqual(K.vizsgal(NYERS, JAV, [], NYERS), [False, False])

    def test_ellenpelda_a_rovid_javitott_alak_nem_eleg(self):
        # a „;” minden cellában megvan: a puszta részszöveg-keresés itt hamisan „megvan”-t adna
        self.assertEqual(K.vizsgal(NYERS, JAV, [], 'a háborúban, […]; de egy évszázad múlva ας, ἡ, vége'), [False, True])

    def test_a_normalizalo_csereje_nem_elteres(self):
        self.assertEqual(K.vizsgal("x, ; y 'szó' z", [(', ;', ';')], [("'szó'", '„szó”')], 'x; y „szó” z'), [True])


if __name__ == '__main__':
    unittest.main()
