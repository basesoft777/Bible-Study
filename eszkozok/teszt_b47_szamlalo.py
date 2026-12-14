# -*- coding: utf-8 -*-
"""A B47 számláló tesztje: a mai fán alapértelmezésben 0 bukás; hamisított `kezi_res`-szel (B47 BemenetHiba) 1."""
import os
import sys
import unittest
from unittest import mock

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import b47_szamlalo                                            # noqa: E402
from lapgen.bemenet import BemenetHiba                         # noqa: E402
from lapgen.bemenet import motivum as motivum_be               # noqa: E402


class B47Szamlalo(unittest.TestCase):

    def test_mai_fan_nulla(self):
        self.assertEqual(b47_szamlalo.bukasok(b47_szamlalo.GYOKER), [])

    def test_hamisitott_bemenettel_egy(self):
        def rossz(b, motivum, res):
            raise BemenetHiba('B47: hamisított hiba (%s)' % res)
        with mock.patch.object(b47_szamlalo, 'kuszob_motivumok', return_value=['HAMART-001']), \
                mock.patch.object(motivum_be, 'kezi_res', side_effect=rossz):
            ki = b47_szamlalo.bukasok(b47_szamlalo.GYOKER)
        self.assertEqual([a for a, _ in ki], ['HAMART-001'])


if __name__ == '__main__':
    unittest.main()
