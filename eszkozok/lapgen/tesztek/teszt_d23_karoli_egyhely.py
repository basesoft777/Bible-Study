"""F241-D23 (F275, DT-F241zzm): a 4.13 egyhelyes ágának kapuja, lapgenerálás nélkül.

Ha a motívum több helye közül csak egyen áll a motívum szavának Károli-megfelelője, a 4.13 „{osszes} helye közül
{n} helyen …; ezeken” mondata egy helyre nem helyes, ezért a számítás KapuHibát dob; minden helyen álló egyetlen
helynél (osszes = n = 1) nem.

Futtatás: python eszkozok/lapgen/tesztek/futtat.py d23_karoli_egyhely
"""
import sys
import unittest
from types import SimpleNamespace

import kozos  # noqa: F401  (az útvonalat állítja be)
from lapgen.szamitas import szotari_karoli as SK
from lapgen.szamitas import vizsgalat

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')


class _Megallj(Exception):
    """A kapu után a számítás továbbmenne; a teszt itt megállítja."""


def _sz():
    def szocsalad(_tetelek):
        raise _Megallj()
    return SimpleNamespace(f=None, megfelelok=lambda sorok, szuro=True: [('x',)],
                           motivum_szavai=lambda s: s.mot, szocsalad=szocsalad)


def _sor(karoli_szo):
    return SimpleNamespace(karoli_szo=karoli_szo, mot={'H0001'})


class EgyHely(unittest.TestCase):
    def test_tobb_hely_kozul_egy_kapuhiba(self):
        with self.assertRaises(vizsgalat.KapuHiba):
            SK._megfelelok(_sz(), [_sor('hív'), _sor(None), _sor(None)], 'PROBA-001')

    def test_egyetlen_hely_nem_kapuhiba(self):
        with self.assertRaises(_Megallj):   # a kapun átmegy, a szócsaládig jut
            SK._megfelelok(_sz(), [_sor('hív')], 'PROBA-001')

    def test_ket_hely_nem_kapuhiba(self):
        with self.assertRaises(_Megallj):
            SK._megfelelok(_sz(), [_sor('hív'), _sor('hív'), _sor(None)], 'PROBA-001')


if __name__ == '__main__':
    unittest.main()
