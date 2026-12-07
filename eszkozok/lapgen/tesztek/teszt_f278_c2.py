"""F278, C2 csoport (HF43): a 6. szakasz Minősítés-sora a különböző helypárok számát is kimondja
(„6 utalás, 4 helypár”); a helypár irány nélküli, a modell kapuja: helypár >= 1, ha van pár (felső korlát nincs: egy tartomány-célú
utalás több motívumhelyet fedhet).

Futtatás: python eszkozok/lapgen/tesztek/futtat.py f278_c2
"""
import dataclasses
import sys
import unittest

import kozos  # noqa: F401  (az útvonalat állítja be)
import teszt_kereszthiv as T
from lapgen import bemenet
from lapgen.bemenet import kereszthiv as KB
from lapgen.ertekek import Gyujtemeny
from lapgen.szamitas import kereszthiv as KH
from lapgen.szoveg import Igehely, kiiras

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

_VART = {'HAMART-001': (6, 4), 'ISTENTISZT-001': (9, 5), 'TEREMT-001': (3, 3)}


class C2_Helyparok(unittest.TestCase):
    def test_modell_szamai_a_valodi_adaton(self):
        for az, (utalas, par) in _VART.items():
            mi = T.modell(az).minosites
            self.assertEqual((len(mi.parok), mi.helyparok), (utalas, par), az)
            self.assertGreaterEqual(mi.helyparok, 1, az)

    def test_a_mondat_a_jovahagyott_alak(self):
        """A `md/kereszthiv.py` hívásával azonos `ny.s` (a teljes lap a C1 csoport sablonparamétere nélkül nem épül)."""
        ny = bemenet.nyelv(bemenet.Bemenet(kozos.GYOKER))
        for az, (utalas, par) in _VART.items():
            mi = T.modell(az).minosites
            szoveg = kiiras(ny.s('s6.min.parok', n=len(mi.parok), p=mi.helyparok)).szoveg
            self.assertEqual(szoveg, '**Külső megerősítés** (%d utalás, %d helypár):' % (utalas, par), az)

    def test_a_md_a_helyparokat_adja_at(self):
        import inspect
        from lapgen.megjelenites.md import kereszthiv as MDK
        self.assertIn("ny.s('s6.min.parok', n=len(mi.parok), p=mi.helyparok)", inspect.getsource(MDK._minosites))

    def test_ismert_rossz_kapu(self):
        m = T.modell('HAMART-001')
        for rossz in (0, -1):
            hibas = dataclasses.replace(m, minosites=dataclasses.replace(m.minosites, helyparok=rossz))
            with self.assertRaises(KH.KapuHiba, msg=rossz):
                KH.kapu(hibas)

    def test_tartomany_celu_utalas_tobb_helyparral(self):
        """Egy utalás, két fedett hely: 1 utalás, 2 helypár (helyparok > len(parok)) — a kapu ezt elfogadja."""
        class _Sor:
            def __init__(self, h):
                self.igehely = Igehely(h)
        sorok = [_Sor('1Móz 1:1'), _Sor('1Móz 1:2'), _Sor('1Móz 1:3')]
        utalasok = {sorok[0].igehely: [KB.Utalas(Igehely('1Móz 1:2-3'), Gyujtemeny.TSK, 5)]}
        parok, erintett, helyparok = KH._parok(sorok, utalasok)
        self.assertEqual((len(parok), len(erintett), len(helyparok)), (1, 3, 2))
        m = T.modell('HAMART-001')
        mi = dataclasses.replace(m.minosites, parok=m.minosites.parok[:1], helyparok=len(helyparok), erintett=3,
                                 n=m.minosites.n, osszes=1)
        self.assertGreater(mi.helyparok, len(mi.parok))
        # a kapu a helypár-számot nem korlátozza felülről: a többi ellenőrzés (összeg, párok) más hibát adna,
        # ezért csak a helypár-feltételt vizsgáljuk a modell kapuján át, ha az többi feltétel nem szól bele
        try:
            KH.kapu(dataclasses.replace(m, minosites=mi))
        except KH.KapuHiba as e:
            self.assertNotIn('helypárok száma', str(e))

    def test_ismert_jo_kapu(self):
        KH.kapu(T.modell('HAMART-001'))


if __name__ == '__main__':
    unittest.main()
