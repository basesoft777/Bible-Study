# -*- coding: utf-8 -*-
"""A karoli_halo.py tesztje: jó és rossz eset. Futtatás: python3 naplok/INDOK_ITELET/teszt_karoli_halo.py"""
import collections
import os
import re
import sys
import unittest

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import karoli_halo as K  # noqa: E402

RX = re.compile(K.HAMART_CSOPORT['romlás'][1], re.I)
ELO = 'Összesítő sor 3 versre (a sor igehelye a blokk egy verse áll): '


class Lexema(unittest.TestCase):
    def test_jo_egyezes(self):
        parok = [('20', 'veszedelembe', 'G1519'), ('20', 'veszedelembe', 'G3639'), ('22', 'romlásba', 'G0684')]
        tok = {'G3639': 'ruin', 'G0684': 'destruction'}
        self.assertEqual(K.lexema_vers(['romlásba'], parok, tok, RX, {'G1519'})[:2], (True, {'G0684'}))

    def test_rossz_glossza(self):
        self.assertFalse(K.lexema_vers(['romlás'], [('1', 'romlás', 'G0001')], {'G0001': 'bread'}, RX, set())[0])

    def test_rossz_nincs_parositas(self):
        self.assertFalse(K.lexema_vers(['romlás'], [], {'G0684': 'destruction'}, RX, set())[0])

    def test_rossz_ket_egyezo(self):
        parok = [('1', 'romlás', 'G3639'), ('1', 'romlás', 'G0684')]
        self.assertFalse(K.lexema_vers(['romlás'], parok, {'G3639': 'ruin', 'G0684': 'destruction'}, RX, set())[0])

    def test_rossz_parositott_szo_nincs_a_versben(self):
        self.assertFalse(K.lexema_vers(['romlás'], [('1', 'romlás', 'G0684')], {}, RX, set())[0])


class Valogatas(unittest.TestCase):
    def sor(self, **kw):
        r = {'id': 'HAMART-001', 'indoklas': ELO + 'x', 'dontes': 'elutasítva',
             'forras_kereses': 'F123, blokk-sor (DT564 minta): 3 vers; (halo=karoli, blokk=romlás|G0862)'}
        r.update(kw)
        return r

    def test_jo(self):
        self.assertTrue(K.korbe_tartozik(self.sor()))

    def test_rossz_mas_halo(self):
        self.assertFalse(K.korbe_tartozik(self.sor(forras_kereses='(halo=szotar, blokk=H7451)')))

    def test_rossz_beepitett(self):
        self.assertFalse(K.korbe_tartozik(self.sor(dontes='beépítve', indoklas='Beépítve')))

    def test_versszam_es_blokk(self):
        fk = self.sor()['forras_kereses']
        self.assertEqual((K.versszam(fk), K.blokk_kulcs(fk)), (3, 'romlás|G0862'))

    def test_kivetel_csak_ha_a_forras_mondja(self):
        v = ['Jób 16:22', 'Jób 1:1']
        self.assertEqual(K.blokk_versei(v, 'a Jób 16:22 külön sorban áll', {'Jób 16:22'}), (['Jób 1:1'], ['Jób 16:22']))
        self.assertEqual(K.blokk_versei(v, 'semmi', {'Jób 16:22'}), (v, []))

    def test_siralmak(self):
        self.assertEqual(K.norm_hely('JSir 3:53'), 'Sir 3:53')


class Mondat(unittest.TestCase):
    def test_elotag_es_versszam(self):
        for elo in (ELO, 'Összesítő sor 3 versre (az első itt áll): '):
            for lex in (None, ['az ἀπώλεια (apóleia)']):
                for n in (1, 4):
                    s = K.mondat(elo, n, ['romlás'], lex)
                    self.assertEqual(int(re.match(r'Összesítő sor (\d+) versre', s).group(1)), n)
                    self.assertIsNotNone(K.elotag(s))

    def test_generator_mindket_elotagot_olvassa(self):
        import lexikon_general as LG
        for elo in (ELO, 'Összesítő sor 3 versre (az első itt áll): '):
            s = K.mondat(elo, 1, ['romlás'])
            mintak = [x[0] for v in vars(LG).values() if isinstance(v, tuple) for x in v
                      if isinstance(x, tuple) and x and isinstance(x[0], re.Pattern) and 'versre' in x[0].pattern]
            self.assertTrue(any(rx.search(s) for rx in mintak), s)

    def test_rossz_elotag(self):
        self.assertIsNone(K.elotag('Beépítve: …'))

    def test_bizonytalan_nem_nevez_meg_lexemat(self):
        s = K.mondat(ELO, 1, ['romlás'])
        self.assertNotIn('fordítása', s)
        self.assertNotIn('ezért', s)

    def test_tulleposek(self):
        s = ELO + 'de a gépi glossza-illesztés nem talált a Károli-szó jelentéskörébe eső héber/görög szót.'
        self.assertEqual(K.tulleposek(s)[0][0], 'F')
        self.assertEqual(K.tulleposek(K.mondat(ELO, 2, ['romlás'], ['az ἀπώλεια (apóleia)'])), [])


class Valos(unittest.TestCase):
    """A repó adatán: 1Tim 6:9 romlás = G0684 (nem G3639); a kör elemszáma."""

    @classmethod
    def setUpClass(cls):
        cls.ad = K.Adat()

    def test_1tim(self):
        a = self.ad
        er = K.lexema_vers(['romlásba'], a.parok['1Tim 6:9'], a.tok['1Tim 6:9'], RX, a.gramm)
        self.assertEqual(er[:2], (True, {'G0684'}))

    def test_motivumszo_nem_kap_mondatot(self):
        a = self.ad
        kulon = {m: set() for m in K.MOTIVUMOK}
        r = next(r for r in a.jel if r['_sor'] == 747)
        e = K.sor_vizsgalat(a, r, kulon)
        self.assertIn('Jer 42:18', e['sajatszo'])
        x = {y['vers']: y for y in K.eltetes_rekordok(a, [e])}
        self.assertEqual(x['Jer 42:18']['javasolt'], 'olvasandó')

    def test_darabszam(self):
        c = collections.Counter(r['id'] for r in self.ad.jel if K.korbe_tartozik(r))
        self.assertEqual(dict(c), {'ALVIL-001': 5, 'HAMART-001': 62, 'TEREMT-001': 27})


if __name__ == '__main__':
    unittest.main()
