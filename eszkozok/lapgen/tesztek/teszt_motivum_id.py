"""A MOTIVUM_ID tétele (218c 3. gyökér után): más motívum azonosítója nem áll a lapon az olvasói neve helyett.

* a kész-lap kapu (`lapgen.motivum_id`): a másik motívum azonosítója találat, a lap saját azonosítója, a link célja,
  a HTML-megjegyzés és a cím nem;
* a mód szerinti döntés (`fo.motivum_id_dontes`): kiadásban BUKÁS, munkában figyelmeztetés;
* a 8. szakasz összegzője a mintalapon a másik motívum olvasói nevét írja, azonosítót nem.
"""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from lapgen.tesztek import kozos  # noqa: E402
from lapgen import fo, konfig, motivum_id  # noqa: E402
from lapgen.bemenet.jegyzek import BemenetHiba  # noqa: E402

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')


class _Sor:
    def __init__(self, szoveg):
        self.szoveg = szoveg


def _sorok(*szovegek):
    return [_Sor(s) for s in szovegek]


class Kapu(unittest.TestCase):
    def test_masik_motivum_azonositoja_talalat(self):
        t = motivum_id.talalatok(_sorok('1 kapcsolat 1 másik motívummal (ALVIL-001: 1 kapcsolat).'), 'TEREMT-001')
        self.assertEqual([(n, a) for n, a, _r in t], [(1, 'ALVIL-001')])

    def test_nem_talalat(self):
        sorok = _sorok('Hogyan idézd: … (TEREMT-001).',                       # a lap saját azonosítója
                       '| [Hádész/Seol](ALVIL-001_TUDOMANYOS.md) | Ez 31:15 |',  # link célja
                       '<!-- GENERÁLT-KEZDET: … ALVIL-001 … -->',               # megjegyzés
                       '# 📖 ALVIL-001 — cím')                                 # cím
        self.assertEqual(motivum_id.talalatok(sorok, 'TEREMT-001'), [])

    def test_mod_szerint(self):
        t = ((3, 'ALVIL-001', 'részlet'),)
        self.assertEqual(fo.motivum_id_dontes(t, fo.Mod.MUNKA), t)
        with self.assertRaises(BemenetHiba) as cm:
            fo.motivum_id_dontes(t, fo.Mod.KIADAS)
        self.assertIn('ALVIL-001', str(cm.exception))
        for mod in fo.Mod:
            self.assertEqual(fo.motivum_id_dontes((), mod), ())


class ALapon(unittest.TestCase):
    def test_a_nyolcadik_szakasz_osszegzoje_nevvel(self):
        lap = kozos.lap_keszit('ISTENTISZT-001').nezetek[konfig.NEZET_TUDOMANYOS]
        talalt = motivum_id.talalatok(lap, 'ISTENTISZT-001')
        self.assertEqual(talalt, [])
        szoveg = '\n'.join(s.szoveg for s in lap)
        self.assertIn('másik motívummal (Hádész/Seol: 2 kapcsolat', szoveg)


if __name__ == '__main__':
    unittest.main()
