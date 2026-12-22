#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""A négy szám mérőjének gyors egységtesztjei (elemző, ítélet, lánc-mód, napló-visszajátszás, mutációs próba)."""
import contextlib
import io
import os
import sys
import tempfile
import unittest

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import elemzo  # noqa: E402
import itelet  # noqa: E402
import naplo  # noqa: E402
import teszt_azonossag as T  # noqa: E402


def helyek(s):
    return [(h.konyv, h.fej, h.vers) for h in elemzo.hivatkozasok(s)]


class Elemzo(unittest.TestCase):
    def test_orokles_es_folytatas(self):
        self.assertEqual(helyek('Gen 26:28 +; so 24:11 +'), [('1Móz', 26, 28), ('1Móz', 24, 11)])
        self.assertEqual(helyek('1Móz 12:5, 11; 21:33'), [('1Móz', 12, 5), ('1Móz', 12, 11), ('1Móz', 21, 33)])
        self.assertEqual(helyek('Isa 3:26\nand 24:4'), [('Ézs', 3, 26), ('Ézs', 24, 4)])
        self.assertEqual(helyek('1 Sam 3:1, 2 Kings 4:2'), [('1Sám', 3, 1), ('2Kir', 4, 2)])
        self.assertEqual(helyek('ψ 57:1'), [('Zsolt', 57, 1)])

    def test_fil_filem_phi(self):
        self.assertEqual(helyek('Phi 1:11; Phm 1:24; Filem 1:11; Fil 1:11'),
                         [('Fil', 1, 11), ('Filem', 1, 24), ('Filem', 1, 11), ('Fil', 1, 11)])
        self.assertEqual(elemzo.szamol(elemzo.hivatkozasok('Filem 1:11'), [('Fil', 1, 11)])[0], 0)

    def test_24_4_es_24_41(self):
        self.assertEqual(elemzo.szamol(elemzo.hivatkozasok('1Móz 24:41'), [('1Móz', 24, 4)])[0], 0)

    def test_ismeretlen_konyv(self):
        self.assertEqual(helyek('Gen 1:1; Sir 4:5'), [('1Móz', 1, 1), (None, 4, 5)])
        self.assertEqual(helyek('De^Job 2:598'), [(None, 2, 598)])

    def test_kalap_jel(self):
        """A szófaj utáni „^” bibliai hely (H4726, H7794), a szerző- és szövegtanú-jel utáni nem."""
        self.assertEqual(helyek('noun masculine^Zech 13:1; 14:2'), [('Zak', 13, 1), ('Zak', 14, 2)])
        self.assertEqual(helyek('főnév hímnemű_79 ^2Móz 4:8'), [('2Móz', 4, 8)])
        self.assertEqual(helyek('ᵑ7^Jer 3:4; De^Job 34:36'), [(None, 3, 4), (None, 34, 36)])

    def test_tartomany_es_tapadt_konyv(self):
        self.assertEqual(helyek('1Kin 7:29-30, 36 of'), [('1Kir', 7, 29), ('1Kir', 7, 36)])
        self.assertEqual(helyek('Gen 3:1-5, 2Chr 10:19'), [('1Móz', 3, 1), ('2Krón', 10, 19)])
        self.assertEqual(helyek('Judah2Chr 2:6; xGen 1:1')[0], ('2Krón', 2, 6))
        self.assertEqual(helyek('1Kir 7:29-30, 36 faragott'), [('1Kir', 7, 29), ('1Kir', 7, 36)])

    def test_tulajdonnev_nem_szakit_meg(self):
        self.assertEqual(helyek('Exod 3:1; of Israel 4:2; Izráelről 5:1'), [('2Móz', 3, 1), ('2Móz', 4, 2), ('2Móz', 5, 1)])
        self.assertEqual(helyek('Exod 3:1; Judith 4:2'), [('2Móz', 3, 1), (None, 4, 2)])

    def test_kettospont_a_hely_utan(self):
        self.assertEqual(helyek('so Ezekiel 47:48: x'), [('Ez', 47, 48)])
        self.assertEqual(helyek('1:2:3'), [])

    def test_ismeretlen_szo_csak_a_lehetseges_konyvnel_ketes(self):
        h = elemzo.hivatkozasok('5Móz 7:5; Aserákat 7:5')
        self.assertEqual(elemzo.szamol(h, [('Zsolt', 7, 5)]), (0, 0))
        self.assertEqual(elemzo.szamol(h, [('5Móz', 7, 5)]), (1, 1))

    def test_heber_szamozas_megjegyzes(self):
        h = elemzo.hivatkozasok('Jóel 3:1 (héber számozás: 2:28)')
        self.assertEqual((len(h), h[0].eredeti), (1, {(2, 28)}))

    def test_cel(self):
        self.assertEqual(elemzo.cel_hivatkozas('Ézs 3:26 (Károli 3:27)'), [('Ézs', 3, 26), ('Ézs', 3, 27)])
        self.assertIsNone(elemzo.cel_hivatkozas('עָלָה'))

    def test_szohatar(self):
        self.assertEqual(elemzo.szo_helyek('עָלָהּ és', 'עָלָה'), [])
        self.assertEqual(len(elemzo.szo_helyek('This entry is a name, title', 'This entry is a name…')), 1)


class Itelet(unittest.TestCase):
    def setUp(self):
        self.h = itelet.Hely('BDB', 'H0423', '1Móz 24:11', '1Móz 24:41')

    def test_agak(self):
        self.assertEqual(itelet.itel(self.h, '1Móz 24:11', 1)[0], 'R')
        self.assertEqual(itelet.itel(self.h, '1Móz 24:41', 1)[0], 'J')
        self.assertEqual(itelet.itel(self.h, '1Móz 24:41', 2)[0], 'H')          # törölt hely: nem J
        self.assertEqual(itelet.itel(self.h, 'semmi', 1)[0], 'H')
        self.assertEqual(itelet.itel(self.h, 'Sir 24:11; 1Móz 24:41', 1)[0], 'H')   # kétes
        self.assertEqual(itelet.itel(self.h, '1Móz 24:41', 1, mas='Gen 24:11')[0], 'R')

    def test_jo_hely(self):
        h = itelet.Hely('BDB', 'H0423', '1Móz 24:41', '1Móz 24:41')
        self.assertEqual(itelet.itel(h, 'Gen 24:41', 1, tanu='igen')[0], 'J')
        self.assertEqual(itelet.itel(h, 'Gen 24:41', 1, tanu='nem')[0], 'J')         # a tanú jelzés, nem ítélet
        self.assertIn('FIGYELEM', itelet.itel(h, 'Gen 24:41', 1, tanu='nem')[1])
        self.assertEqual(itelet.itel(h, 'Gen 24:11', 1, tanu='igen')[0], 'H')
        self.assertEqual(itelet.itel(h, 'semmi', 1, tanu='igen')[0], 'H')

    def test_egymasba_agyazott(self):
        h = itelet.Hely('Thayer', 'G0012', '(ος, (a', '(a')
        self.assertEqual(itelet.elvart_darab(h, 'x (ος, (a y (a'), 2)
        self.assertEqual(itelet.itel(h, 'x (a y (a', 2)[0], 'J')

    def test_sece_listaelem(self):
        h = itelet.Hely('SECE', 'G0092', 'חָמַם', 'חָמָס')
        self.assertEqual(itelet.itel(h, 'Hebrew: חָמַם, עֶוֶל Derivation: x', 1)[0], 'R')
        self.assertEqual(itelet.itel(h, 'Hebrew: חָמָס, עֶוֶל Derivation: x', 1)[0], 'J')
        self.assertEqual(itelet.itel(h, 'Derivation: חָמָס', 1)[0], 'H')

    def test_mutacio(self):
        """A rögzített szöveg memóriában módosítva: a javított hely J, a visszarontott R."""
        alap = 'Deut 28:20; 1Móz 24:11; 1Móz 24:41'
        elvart = itelet.elvart_darab(self.h, alap)
        javitott = alap.replace('24:11', '24:41')
        self.assertEqual(itelet.itel(self.h, alap, elvart)[0], 'R')
        self.assertEqual(itelet.itel(self.h, javitott, elvart)[0], 'J')
        self.assertEqual(itelet.itel(self.h, javitott.replace('24:41', '24:11', 1), elvart)[0], 'R')
        self.assertEqual(itelet.itel(self.h, alap.replace('1Móz 24:11; ', ''), elvart)[0], 'H')


SHA = 'a' * 40
TABLA = 'adat/bdb_szakasz_hu.tsv'
ALAP = 'strong\tsorszam\tszoveg_hu\nH0001\t1\tegy atya a házban, lásd 1Kir 50:1 és még sok szó\n'


def sor(azon, pozicio, regi, uj, fajta='csere', vonatkozik='', tabla=TABLA, kulcs='strong=H0001|sorszam=1'):
    return dict(zip(naplo.NAPLO_OSZLOPOK, [azon, 'l', fajta, tabla, kulcs, 'szoveg_hu', str(pozicio), regi, uj,
                                           'ok', 't', 'i', 'manual', vonatkozik]))


class Lanc(unittest.TestCase):
    CELLA = ALAP.split('\n')[1].split('\t')[2]

    def fut(self, sorok, mai, cikk=None, olvaso=None, minoseg=(True, 'ok'), elobb=None, nyers_naplo=None):
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(os.path.join(d, 'adat'))
            with open(os.path.join(d, TABLA), 'w', encoding='utf-8', newline='') as f:
                f.write('strong\tsorszam\tszoveg_hu\nH0001\t1\t%s\n' % mai)
            fajlok = []
            if sorok is not None:
                ut = os.path.join(d, 'n.tsv')
                with open(ut, 'w', encoding='utf-8', newline='') as f:
                    f.write('%s | lanc=l | alap=%s\n' % (naplo.NAPLO_CIM, SHA))
                    f.write(nyers_naplo if nyers_naplo is not None else
                            '\t'.join(naplo.NAPLO_OSZLOPOK) + '\n'
                            + ''.join('\t'.join(s[o] for o in naplo.NAPLO_OSZLOPOK) + '\n' for s in sorok))
                fajlok = [ut]

            def mero(_f):
                return {'retegek': {'BDB|H0001': {'angol': {'t': ''}, 'magyar': {'t': mai},
                                                  'cikk': {'t': cikk or mai}, 'olvaso': {'hu': olvaso or mai, 'en': ''}}}}
            ki = io.StringIO()
            with contextlib.redirect_stdout(ki), contextlib.redirect_stderr(io.StringIO()):
                kod = T.negy_szam('l', elobb, d, mero, lambda _l: minoseg, lambda _s: (lambda _r: ALAP), fajlok)
            return kod, ki.getvalue()

    def csere(self, regi, uj, azon='l-00001'):
        return sor(azon, self.CELLA.index(regi), regi, uj)

    def test_jo_naplo(self):
        uj = self.CELLA.replace('1Kir 50:1', '1Móz 50:1')
        kod, ki = self.fut([self.csere('1Kir', '1Móz')], uj)
        self.assertEqual(kod, 0, ki)
        for x in ('magyar 1/1', 'cikk (lap nélkül mérve) 1/1', 'olvasó 1/1', 'angol -'):
            self.assertIn(x, ki)

    def test_be_nem_irt_sor(self):
        kod, ki = self.fut([self.csere('1Kir', '1Móz')], self.CELLA)
        self.assertEqual(kod, 1)
        self.assertIn('magyar 0/1', ki)

    def test_csak_cikkben_javult(self):
        uj = self.CELLA.replace('1Kir 50:1', '1Móz 50:1')
        kod, ki = self.fut([self.csere('1Kir', '1Móz')], uj, olvaso=self.CELLA)
        self.assertEqual(kod, 1)
        self.assertIn('olvasó 0/1', ki)

    def test_hianyzo_es_ures_naplo(self):
        self.assertEqual(self.fut(None, self.CELLA)[0], 1)
        self.assertEqual(self.fut([], self.CELLA)[0], 1)

    def test_minosegor_es_elobb(self):
        uj = self.CELLA.replace('1Kir 50:1', '1Móz 50:1')
        s = [self.csere('1Kir', '1Móz')]
        self.assertEqual(self.fut(s, uj, minoseg=(False, 'x'))[0], 1)
        with tempfile.TemporaryDirectory() as d:
            ut = os.path.join(d, 'e.py')
            with open(ut, 'w', encoding='utf-8') as f:
                f.write('raise SystemExit(3)\n')
            kod, ki = self.fut(s, uj, elobb=ut)
        self.assertEqual(kod, 1)
        self.assertIn('magyar 1/1', ki)

    def test_minosegor_nincs_bekotve(self):
        if not os.path.exists(os.path.join(T.REPO, 'eszkozok', 'minoseg', 'teszt_minoseg.py')):
            self.assertEqual(T.minosegor('l'), (False, 'minőségőr: nincs bekötve'))

    def test_ket_csere_egy_cellaban(self):
        s1 = self.csere('atya', 'apa')
        s2 = sor('l-00002', self.CELLA.replace('atya', 'apa').index('1Kir'), '1Kir', '1Móz')
        uj = self.CELLA.replace('atya', 'apa').replace('1Kir', '1Móz')
        kod, ki = self.fut([s1, s2], uj)
        self.assertEqual(kod, 0, ki)
        self.assertIn('magyar 2/2', ki)
        self.assertEqual(self.fut([s1, s2], self.CELLA.replace('atya', 'apa'))[0], 1)

    def test_egymasra_epulo_cserek(self):
        s1 = self.csere('atya', 'apa')
        s2 = sor('l-00002', s1['pozicio'], 'apa', 'ős')
        self.assertEqual(self.fut([s1, s2], self.CELLA.replace('atya', 'ős'))[0], 0)
        self.assertEqual(self.fut([s1, s2], self.CELLA.replace('atya', 'apa'))[0], 1)

    def test_visszavont(self):
        s1 = self.csere('atya', 'apa')
        s2 = sor('l-00002', s1['pozicio'], 'apa', 'atya', 'visszavonas', 'l-00001')
        s3 = self.csere('házban', 'sátorban', 'l-00003')
        kod, ki = self.fut([s1, s2, s3], self.CELLA.replace('házban', 'sátorban'))
        self.assertEqual(kod, 0, ki)
        self.assertIn('magyar 1/1', ki)

    def test_ketbetus_es_torlo(self):
        p = self.CELLA.index('szó')
        s = sor('l-00001', p, 'sz', 'zs')
        self.assertEqual(self.fut([s], self.CELLA.replace('szó', 'zsó'))[0], 0)
        self.assertEqual(self.fut([s], self.CELLA)[0], 1)
        t = self.csere(' a házban', '')
        self.assertEqual(self.fut([t], self.CELLA.replace(' a házban', ''))[0], 0)
        self.assertEqual(self.fut([t], self.CELLA)[0], 1)

    def test_hibak(self):
        for rossz in (sor('l-00001', 0, 'xx', 'y'), sor('l-00001', 0, 'egy', 'y', 'mas'),
                      sor('l-00001', 0, 'egy', 'y', tabla='adat/nincs.tsv'),
                      sor('l-00001', 0, 'egy', 'y', kulcs='rossz')):
            kod, ki = self.fut([rossz], self.CELLA)
            self.assertEqual(kod, 1)
            self.assertIn('naplóhiba', ki)

    def test_szarmaztatott_nem_hely(self):
        s = sor('l-00002', 0, 'a', 'b', 'szarmaztatott')
        kod, ki = self.fut([self.csere('atya', 'apa'), s], self.CELLA.replace('atya', 'apa'))
        self.assertEqual(kod, 0, ki)
        self.assertIn('magyar 1/1', ki)


if __name__ == '__main__':
    unittest.main()
