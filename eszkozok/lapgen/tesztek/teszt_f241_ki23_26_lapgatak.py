"""F241-KI23.26: ami a beírások után megállította a TEREMT-001 és az ALVIL-001 lapját, minden motívumon.

1. Egy csoportos (összesítő) sor taglistája a generátor saját bemenetéből (B06, `naplok/F123_teljesseg_<ID>_blokkok.tsv`) igazolja
   a sor versszámát. A TEREMT-001 listája másolat (`naplok/F239_U3_teljesseg_masolat.py`): a forrása javult, a másolata nem.
2. A lapra kerülő indoklások mindegyike átmegy az olvasói kapun (B76, F283): egyverses sorban nincs többes szám. Az öt motívum,
   amelynek a lapja az új generátorral elkészül; a másik négyé (HODIT-001, KIRALY-001, MENNY-001, TEREMT-002) a beírások előtt
   is megállt, más okból.
3. Ahol az indoklás nem ismétli az elutasítási ok címkéjét, a cella a címkével kezdődik: ennek van névtábla-sora (`ok_cella`).

Lapot nem generál. Futtatás: python eszkozok/lapgen/tesztek/futtat.py f241_ki23_26_lapgatak
"""
import os
import sys
import unittest

import kozos  # az útvonalat állítja be
from lapgen import bemenet
from lapgen.bemenet import dontes as dontes_be
from lapgen.bemenet import vizsgalt as vizsgalt_be
from lapgen.bemenet.motivum import b65_nevtabla
from lapgen.szamitas import vizsgalat
from lapgen.szoveg import MotivumId

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

LAPOK = ('ALVIL-001', 'ANTROP-001', 'HAMART-001', 'ISTENTISZT-001', 'TEREMT-001')


def _motivumok():
    with open(os.path.join(kozos.GYOKER, 'adat', 'motivumok.tsv'), encoding='utf-8') as f:
        sorok = [s.rstrip('\n').split('\t') for s in f if s.strip() and not s.startswith('#')]
    return [s[sorok[0].index('id')] for s in sorok[1:]]


class MindenMotivum(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.b = bemenet.Bemenet(kozos.GYOKER)
        cls.motivumok = _motivumok()

    def test_a_csoportos_sorok_szamat_a_generator_listaja_igazolja(self):
        rossz, db = [], 0
        for azonosito in self.motivumok:
            m = MotivumId(azonosito)
            sorok = dontes_be.b04_jeloltek(self.b, m)
            lista = dontes_be.b06_csoportlista(self.b, m)
            kulon = frozenset(j.igehely.kod for j in sorok if j.kulon_sor and j.osszesito_versszam is None)
            for j in sorok:
                if j.csoport_versszam is not None:
                    db += 1
                    if vizsgalat._tagok(j, lista, kulon) is None:
                        rossz.append('%s %s (%s, %d vers)' % (azonosito, j.igehely.kod, j.lista_blokk, j.csoport_versszam))
        self.assertEqual(rossz, [])
        self.assertGreater(db, 100)

    def test_a_teremt_masolata_a_forrasa(self):
        """A másolat a forrás bájtra azonos sorai és egy MÁSOLAT-sor (`F239_U3_teljesseg_masolat.py`)."""
        def sorok(nev):
            with open(os.path.join(kozos.GYOKER, 'naplok', nev), encoding='utf-8', newline='') as f:
                return f.read().split('\n')
        for nev in ('teljesseg.tsv', 'teljesseg_blokkok.tsv'):
            masolat = sorok('F123_teljesseg_TEREMT-001%s' % nev[len('teljesseg'):])
            self.assertTrue(masolat[1].startswith('# MÁSOLAT: naplok/F239_U1_TEREMT-001_' + nev), nev)
            self.assertEqual(masolat[:1] + masolat[2:], sorok('F239_U1_TEREMT-001_' + nev), nev)

    def test_minden_lapra_kerulo_indoklas_atmegy_az_olvasoi_kapun(self):
        rossz = []
        for azonosito in LAPOK:
            try:
                vizsgalt_be.vizsgalt_sorok(self.b, MotivumId(azonosito))
            except bemenet.BemenetHiba as hiba:
                rossz.append('%s: %s' % (azonosito, hiba))
        self.assertEqual(rossz, [])

    def test_a_kiirt_oknak_van_cellakezdo_alakja(self):
        alakok = b65_nevtabla(self.b).nyers_nevek('ok_cella')
        rossz = set()
        for azonosito in LAPOK:
            for s in vizsgalt_be.vizsgalt_sorok(self.b, MotivumId(azonosito)):
                if s.ok is not None and not s.ok_ismetles and s.ok.cimke.ertek not in alakok:
                    rossz.add((azonosito, s.ok.cimke.ertek))
        self.assertEqual(rossz, set())


if __name__ == '__main__':
    unittest.main()
