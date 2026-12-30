"""F241-KI23.26 (ALVIL-001, H7585): a kiemelés címében a motívum Károli-verse áll, nem a szótár hivatkozása.

A héber számozás átváltása (D80, a teljes verstáblával) a címet is hivatkozásnak olvasta, ha a szám a héber számozásban is létező,
eltolt vers (Jón 2:3 → 2:2): a lapgen megállt, a régi generátor a címet írta át. A szótár szövegében álló szám átváltódik.

Futtatás: python eszkozok/lapgen/tesztek/futtat.py f241_ki23_26_kiemeles
"""
import re
import sys
import unittest

import kozos  # noqa: F401  (az útvonalat állítja be)
from lapgen.bemenet import kartya as K
from lapgen.bemenet.jelolt import JelFajta, Jelolt, KaroliSzam
from lapgen.szoveg import Igehely

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

TERKEP = {('Jón', '2', str(v)): ('2', str(v - 1)) for v in range(2, 12)}
VERSEK = frozenset('Jón 2:%d' % v for v in range(1, 11))


class _B:
    def forrasszoveg(self, b_id, mezo, ertek, hely):
        return ertek


def _kiemelt(szoveg, extra):
    j = Jelolt(szoveg, 'B18', 'szoveg_hu', 'H7585')
    K.kiemel(j, [], extra, Igehely)
    return K.Bekezdes(['keret ', j])


class KiemelesCime(unittest.TestCase):
    def test_a_cim_marad_a_szotar_szama_atvaltodik(self):
        bek = _kiemelt('a halál Jón 2:4 és máshol; 2:6', {'Jón 2:4': 'Jón 2:3'})
        K.karoli_szamozas(bek, TERKEP, (VERSEK, {'Jón'}), _B(), 'H7585')
        jelek = bek.jeloltek()[0].jelolesek()
        self.assertEqual([x.fajta for x in jelek], [JelFajta.MARK_NYIT, JelFajta.KAROLI, JelFajta.MARK_ZAR, JelFajta.KAROLI])
        self.assertEqual(jelek[0].adat, Igehely('Jón 2:3'))
        self.assertEqual([jelek[1].adat, jelek[3].adat], [KaroliSzam('Jón', 2, 3, 2, 4), KaroliSzam(None, 2, 5, 2, 6)])

    def test_a_jeloles_helye_a_bekezdes_poziciojaval(self):
        bek = _kiemelt('a Jón 2:4', {'Jón 2:4': 'Jón 2:3'})
        self.assertEqual([bek.szoveg()[a:z] for a, z in bek.jeloles_tartomanyok()], ['<mark title="Jón 2:3">', '</mark>'])

    def test_a_regi_generator_cime_is_marad(self):
        import lexikon_general as LG
        szoveg = 'a halál <mark title="a motívum helye: Jón 2:3">Jón 2:4</mark>; 2:6'
        ki = LG.karoli_szamozas(szoveg, TERKEP, {'versek': VERSEK, 'konyvek': {'Jón'}})
        self.assertEqual(re.sub(r'<(?!/?mark)[^>]+>', '', ki),
                         'a halál <mark title="a motívum helye: Jón 2:3">Jón 2:3 (héber számozás: 2:4)</mark>; 2:5 (héber számozás: 2:6)')


if __name__ == '__main__':
    unittest.main()
