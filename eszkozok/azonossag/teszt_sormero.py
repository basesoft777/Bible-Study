#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""KI23.3: a `sormero.py` bukó ellenpéldái ideiglenes git-repón: be nem írt sor, visszaállt régi érték, hiányzó napló,
0 vizsgált elem. A megjelenítő rétegeket ál-mérő adja (a valódi rétegeket a teljes fán a négy szám méri).

    python eszkozok/azonossag/teszt_sormero.py
"""
import json
import os
import subprocess
import sys
import tempfile
import unittest

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
sys.dont_write_bytecode = True

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import naplo  # noqa: E402
import sormero as S  # noqa: E402

MAC = 'konkordancia/Macula_heber_Proba.tsv'
MAC_ELOTTE = 'xml_id\tgorog_strong\no1\tG5459\no2\tG5459\n'
MAC_UTANA = 'xml_id\tgorog_strong\no1\tG4404\no2\tG4404\n'
HID_ELOTTE = 'hebrew_strong\tgreek_strong\tcount\nH1242\tG5459\t88\nH1242\tG4404\t47\n'
HID_UTANA = 'hebrew_strong\tgreek_strong\tcount\nH1242\tG5459\t1\nH1242\tG4404\t134\n'
JAV = 'adat/lxx_strong_javitas.tsv'
JAV_FEJ = 'alak_norm\thibas_strong\thelyes_strong\tok\tindok\tproveniencia\n'
NYITOTT = 'konkordancia/Macula_heber_Nyitott.tsv'
NYITOTT_SOR = 'xml_id\tstrong\tgorog_lxx\tgorog_strong\nn1\tH1242\tπρωὶ\tG5459\n'
KH_A, KH_B, KH_C = 'Gen.1.1\tJob.1.1\tJób 1,1', 'Gen.1.1\tJob.2.2\tJób 2,2', 'Gen.1.1\tJob.3.3\tJób 3,3'
KH_ELOTTE = 'Igehely\tCel\tMagyar\n%s\n%s\n' % (KH_A, KH_B)
KH_UTANA = 'Igehely\tCel\tMagyar\n%s\n%s\n' % (KH_A, KH_C)


class Alap(unittest.TestCase):
    def setUp(self):
        self._d = tempfile.TemporaryDirectory()
        self.addCleanup(self._d.cleanup)
        self.g = self._d.name
        for rel, sz in ((MAC, MAC_ELOTTE), (S.HID_TABLA, HID_ELOTTE), (S.KH_TABLA, KH_ELOTTE), (JAV, JAV_FEJ)):
            self.ir(rel, sz)
        for argv in (['init', '-q'], ['config', 'core.autocrlf', 'false'], ['add', '-A'],
                     ['-c', 'user.name=t', '-c', 'user.email=t@t', 'commit', '-q', '-m', 'alap']):
            subprocess.run(['git', '-C', self.g] + argv, check=True, capture_output=True)
        self.alap = subprocess.run(['git', '-C', self.g, 'rev-parse', 'HEAD'], check=True,
                                   capture_output=True).stdout.decode().strip()

    def ir(self, rel, szoveg):
        ut = os.path.join(self.g, *rel.split('/'))
        os.makedirs(os.path.dirname(ut), exist_ok=True)
        with open(ut, 'w', encoding='utf-8', newline='\n') as f:
            f.write(szoveg)

    def napló(self, lanc, sorok):
        fej = '%s | lanc=%s | alap=%s\n%s\n' % (naplo.NAPLO_CIM, lanc, self.alap, '\t'.join(naplo.NAPLO_OSZLOPOK))
        ki = []
        for n, r in enumerate(sorok, 1):
            alapertek = dict(azon='%s-%05d' % (lanc, n), lanc=lanc, fajta='csere', pozicio='0', ok='x', tanuk='', indok='',
                             proveniencia='manual', vonatkozik='')
            alapertek.update(r)
            ki.append('\t'.join(alapertek[o] for o in naplo.NAPLO_OSZLOPOK) + '\n')
        self.ir('naplok/BEOLVASZTAS/%s/naplo.tsv' % lanc, fej + ''.join(ki))


def lxx_naplo(t):
    t.napló('lxx', [dict(tabla=MAC, kulcs='xml_id=%s' % x, mezo='gorog_strong', regi='G5459', uj='G4404') for x in ('o1', 'o2')])


def hid_naplo(t):
    t.napló('lxx_hid', [dict(tabla=S.HID_TABLA, kulcs='hely=2|sor_hash=x|lista_azon=a', mezo='sor_modositas',
                             regi=json.dumps('H1242\tG5459\t88'), uj=json.dumps('H1242\tG5459\t1')),
                        dict(tabla=S.HID_TABLA, kulcs='hely=3|sor_hash=y|lista_azon=b', mezo='sor_modositas',
                             regi=json.dumps('H1242\tG4404\t47'), uj=json.dumps('H1242\tG4404\t134'))])


def kh_naplo(t):
    t.napló('karoli_kh', [dict(tabla=S.KH_TABLA, kulcs='hely=3|sor_hash=x|lista_azon=a', mezo='sor_torles',
                               regi=json.dumps(KH_B), uj=''),
                          dict(tabla=S.KH_TABLA, kulcs='hely=2.1|sor_hash=y|lista_azon=b', mezo='sor_beszuras',
                               regi='', uj=json.dumps(KH_C))])


def lxx_mero(db='G4404', olvaso=('G4404',)):
    def mero(_gy, feladat):
        return {'norm': {v: v for v in feladat['ertekek']},
                'tokenek': {x: {'igehely': '1Móz 1:1', 'db': db, 'olvaso': list(olvaso)} for x in feladat['xml']}}
    return mero


def hid_mero(c1=1, c2=134):
    def mero(_gy, feladat):
        lista = {'G5459': c1, 'G4404': c2}
        return {'db': {'H1242': dict(lista)}, 'cikk': {'H1242': dict(lista)}, 'olvaso': {'H1242': dict(lista)},
                'cikk_max': 3, 'grammatikai': []}
    return mero


def hid_mero_szo(lista):
    def mero(_gy, _feladat):
        return {'db': {'H1242': dict(lista)}, 'cikk': {'H1242': dict(lista)}, 'olvaso': {'H1242': dict(lista)},
                'cikk_max': 3, 'grammatikai': []}
    return mero


def kh_mero(utana=True):
    """Ál-tények: a `utana` igaz, ha a fogyasztó már az új állapotot látja."""
    def mero(_gy, feladat):
        ki = []
        for p in feladat['parok']:
            torolt = p[1] == 'Job.2.2'
            kell = not torolt
            van = kell if utana else not kell
            v = [torolt, kell, van]
            ki.append([p, {'adatbazis': v, 'cikk': v, 'olvaso': v}])
        return {'parok': ki}
    return mero


class Lxx(Alap):
    def test_beirt_allapot_jo(self):
        lxx_naplo(self)
        self.ir(MAC, MAC_UTANA)
        jo, ki = S.negy_szam(self.g, 'lxx', mero=lxx_mero())
        self.assertTrue(jo, ki)
        self.assertEqual(ki[0], 'nyers 2/2')

    def test_be_nem_irt_sor_bukik(self):
        lxx_naplo(self)
        self.ir(MAC, MAC_UTANA.replace('o2\tG4404', 'o2\tG5459'))
        jo, ki = S.negy_szam(self.g, 'lxx', mero=lxx_mero())
        self.assertFalse(jo)
        self.assertEqual(ki[0], 'nyers 1/2')

    def test_visszaallt_regi_ertek_a_megjelenitoben_bukik(self):
        lxx_naplo(self)
        self.ir(MAC, MAC_UTANA)
        jo, ki = S.negy_szam(self.g, 'lxx', mero=lxx_mero(db='G5459', olvaso=('G5459',)))
        self.assertFalse(jo)
        self.assertIn('adatbázis 0/2', ki)
        self.assertTrue(any(s.startswith('olvaso lxx-00001 o1: R') for s in ki), ki)

    def test_a_visszavont_sor_nem_elem(self):
        lxx_naplo(self)
        self.napló('lxx', [dict(tabla=MAC, kulcs='xml_id=o1', mezo='gorog_strong', regi='G5459', uj='G4404'),
                           dict(tabla=MAC, kulcs='xml_id=o1', mezo='gorog_strong', regi='G4404', uj='G5459',
                                fajta='visszavonas', vonatkozik='lxx-00001')])
        jo, ki = S.negy_szam(self.g, 'lxx', mero=lxx_mero())
        self.assertFalse(jo)
        self.assertIn('N = 0', ki[0])


class Hid(Alap):
    def test_beirt_allapot_jo(self):
        hid_naplo(self)
        self.ir(S.HID_TABLA, HID_UTANA)
        jo, ki = S.negy_szam(self.g, 'lxx_hid', mero=hid_mero())
        self.assertTrue(jo, ki)

    def test_be_nem_irt_sor_bukik(self):
        hid_naplo(self)
        jo, ki = S.negy_szam(self.g, 'lxx_hid', mero=hid_mero())
        self.assertFalse(jo)
        self.assertEqual(ki[0], 'nyers 0/2')

    def test_visszaallt_regi_darab_bukik(self):
        hid_naplo(self)
        self.ir(S.HID_TABLA, HID_UTANA)
        jo, ki = S.negy_szam(self.g, 'lxx_hid', mero=hid_mero(c1=88, c2=47))
        self.assertFalse(jo)
        self.assertIn('olvasó 0/2', ki)

    def test_a_listan_kivuli_sor_kotojel_okkal_de_a_vart_hiany_bukik(self):
        self.assertEqual(S.lista_itelet({}, 'G1', 2, 1, False)[0], '-')
        self.assertEqual(S.lista_itelet({}, 'G1', 2, 1, True)[0], 'H')


class HidNyitottToken(Alap):
    """Egy még beíratlan javítótábla-token: a nyers tábla 1/134, a fogyasztó helyesen 135, G5459-sor nélkül."""

    def setUp(self):
        super().setUp()
        hid_naplo(self)
        self.ir(S.HID_TABLA, HID_UTANA)
        self.ir(JAV, JAV_FEJ + 'πρωι\tG5459\tG4404\tx\tx\tmanual\n')
        self.ir(NYITOTT, NYITOTT_SOR)

    def meres(self, lista):
        return S.negy_szam(self.g, 'lxx_hid', mero=hid_mero_szo(lista))

    def test_a_nyitott_token_hatasa_vart_es_nev_szerint_all(self):
        jo, ki = self.meres({'G4404': 135})
        self.assertTrue(jo, ki)
        self.assertEqual(ki[:2], ['nyers 2/2', 'adatbázis 2/2'])
        self.assertIn('nyitott token (a fogyasztói várt érték eltér a nyers táblától): n1 H1242 G5459 -> G4404', ki)

    def test_a_nyitott_token_javitasanak_hianya_bukik(self):
        jo, ki = self.meres({'G5459': 1, 'G4404': 134})
        self.assertFalse(jo)
        self.assertIn('adatbázis 0/2', ki)

    def test_nem_nyitott_tokenben_valo_elteres_bukik(self):
        for db in (136, 134, 48):
            jo, ki = self.meres({'G4404': db})
            self.assertFalse(jo, db)
            self.assertIn('adatbázis 1/2', ki)
            self.assertIn('olvasó 0/1; `-` 1: a várt számítás szerint a pár nem áll (1)', ki)

    def test_a_nyers_reteg_merceje_valtozatlan(self):
        self.ir(S.HID_TABLA, HID_UTANA.replace('134', '135'))
        jo, ki = self.meres({'G4404': 135})
        self.assertFalse(jo)
        self.assertEqual(ki[0], 'nyers 1/2')

    def test_hianyzo_javitotabla_bukik(self):
        os.remove(os.path.join(self.g, *JAV.split('/')))
        jo, ki = self.meres({'G4404': 135})
        self.assertFalse(jo)
        self.assertIn('nem olvasható', ki[0])


class Karoli(Alap):
    def test_beirt_allapot_jo(self):
        kh_naplo(self)
        self.ir(S.KH_TABLA, KH_UTANA)
        jo, ki = S.negy_szam(self.g, 'karoli_kh', mero=kh_mero())
        self.assertTrue(jo, ki)
        self.assertEqual(ki[0], 'nyers 2/2')

    def test_be_nem_irt_sorok_buknak(self):
        kh_naplo(self)
        jo, ki = S.negy_szam(self.g, 'karoli_kh', mero=kh_mero())
        self.assertFalse(jo)
        self.assertEqual(ki[0], 'nyers 0/2')
        self.assertTrue(any(': R' in s for s in ki), ki)
        self.assertTrue(any(': H' in s for s in ki), ki)

    def test_a_regi_allapotot_lato_fogyaszto_bukik(self):
        kh_naplo(self)
        self.ir(S.KH_TABLA, KH_UTANA)
        jo, ki = S.negy_szam(self.g, 'karoli_kh', mero=kh_mero(utana=False))
        self.assertFalse(jo)
        self.assertIn('olvasó 0/2', ki)

    def test_kh_itelet(self):
        self.assertEqual(S.kh_itelet('sor_torles', True, False, True)[0], 'R')
        self.assertEqual(S.kh_itelet('sor_torles', False, False, True)[0], '-')
        self.assertEqual(S.kh_itelet('sor_torles', True, True, True)[0], '-')
        self.assertEqual(S.kh_itelet('sor_beszuras', False, True, False)[0], 'H')
        self.assertEqual(S.kh_itelet('sor_beszuras', False, False, False)[0], '-')


class Hianyzo(Alap):
    def test_hianyzo_naplo_bukik(self):
        for lanc in ('lxx', 'lxx_hid', 'karoli_kh'):
            jo, ki = S.negy_szam(self.g, lanc, mero=lxx_mero())
            self.assertFalse(jo, lanc)
            self.assertIn('hiányzó napló', ki[0])
            self.assertFalse(S.illik(self.g, lanc))

    def test_ures_naplo_bukik(self):
        self.napló('lxx', [])
        jo, ki = S.negy_szam(self.g, 'lxx', mero=lxx_mero())
        self.assertFalse(jo)
        self.assertIn('N = 0', ki[0])

    def test_nulla_vizsgalt_elem_bukik(self):
        jo, ki = S.Szamok().kimenet()
        self.assertFalse(jo)
        self.assertIn('nem mért és nincs ok', ki[0])

    def test_mas_tabla_nem_tartozik_ide(self):
        self.napló('sece', [dict(tabla='konkordancia/SECE_G_teljes.tsv', kulcs='Strong_padded=G0001', mezo='Teljes_szocikk',
                                 regi='a', uj='b')])
        self.assertFalse(S.illik(self.g, 'sece'))
        jo, ki = S.negy_szam(self.g, 'sece', mero=lxx_mero())
        self.assertFalse(jo)
        self.assertIn('nem méri', ki[0])


if __name__ == '__main__':
    unittest.main()
