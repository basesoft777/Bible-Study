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
import allapot  # noqa: E402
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
        def helyek(s):            # a tartomány belseje és vége kétes (konyv=None): itt csak a biztos helyek
            return [(h.konyv, h.fej, h.vers) for h in elemzo.hivatkozasok(s) if h.konyv]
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

    def fut(self, sorok, mai, cikk=None, olvaso=None, minoseg=(True, 'ok'), elobb=None, nyers_naplo=None,
            angol='', olvaso_en='', alap_cella=None, karoli=None):
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(os.path.join(d, 'adat'))
            with open(os.path.join(d, TABLA), 'w', encoding='utf-8', newline='') as f:
                f.write('strong\tsorszam\tszoveg_hu\nH0001\t1\t%s\n' % mai)
            alap = ALAP if alap_cella is None else 'strong\tsorszam\tszoveg_hu\nH0001\t1\t%s\n' % alap_cella
            fajlok = []
            if sorok is not None:
                ut = os.path.join(d, 'n.tsv')
                with open(ut, 'w', encoding='utf-8', newline='') as f:
                    f.write('%s | lanc=l | alap=%s\n' % (naplo.NAPLO_CIM, SHA))
                    f.write(nyers_naplo if nyers_naplo is not None else
                            '\t'.join(naplo.NAPLO_OSZLOPOK) + '\n'
                            + ''.join('\t'.join(s[o] for o in naplo.NAPLO_OSZLOPOK) + '\n' for s in sorok))
                fajlok = [ut]

            def reteg(hu, c, o, en):
                return {'retegek': {'BDB|H0001': {'angol': {'t': angol}, 'magyar': {'t': hu},
                                                  'cikk': {'t': c}, 'olvaso': {'hu': o, 'en': en}}}}

            def mero(_f):
                e = reteg(mai, mai if cikk is None else cikk, mai if olvaso is None else olvaso, olvaso_en)
                e['karoli'] = karoli or {}
                return e

            regi = alap.split('\n')[1].split('\t')[2]

            def alap_mero(_f):
                return reteg(regi, regi, regi, olvaso_en)
            ki = io.StringIO()
            with contextlib.redirect_stdout(ki), contextlib.redirect_stderr(io.StringIO()):
                kod = T.negy_szam('l', elobb, d, mero, lambda _l: minoseg, lambda _s: (lambda _r: alap), fajlok,
                                 lambda _s: alap_mero)
            return kod, ki.getvalue()

    def csere(self, regi, uj, azon='l-00001'):
        return sor(azon, self.CELLA.index(regi), regi, uj)

    def test_jo_naplo(self):
        uj = self.CELLA.replace('1Kir 50:1', '1Móz 50:1')
        kod, ki = self.fut([self.csere('1Kir', '1Móz')], uj)
        self.assertEqual(kod, 0, ki)
        for x in ('magyar 1/1', 'cikk (lap nélkül mérve) 1/1', 'olvasó 1/1', 'angol 0/0; `-` 1'):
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


class Kiurites(unittest.TestCase):
    """KI23.3: a kiürített LSJ-cella ága. Csak a `lsj_potszoveg_torles` sor üres cellája mérhető keret nélkül; a nem
    kiürítésre szánt üres cella a lánc bukása."""

    TABLA = 'konkordancia/LSJ_teljes.tsv'
    REGI = 'Ἀαρών This entry is a name, title, city and is not Defined by LSJ'

    def fut(self, ok=naplo.KIURITES_OK, uj='', mai=None, olvaso=None, lista=('Strong_padded=G0002',)):
        mai = uj if mai is None else mai
        olvaso = {'h': naplo.NINCS_BLOKK} if olvaso is None else olvaso
        alap = 'Strong_padded\tTeljes_szocikk\nG0002\t%s\n' % self.REGI
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(os.path.join(d, 'konkordancia'))
            with open(os.path.join(d, self.TABLA), 'w', encoding='utf-8', newline='') as f:
                f.write('Strong_padded\tTeljes_szocikk\nG0002\t%s\n' % mai)
            if lista is not None:
                ut_lista = os.path.join(d, *naplo.KIURITES_LISTA.split('/'))
                os.makedirs(os.path.dirname(ut_lista))
                with open(ut_lista, 'w', encoding='utf-8', newline='') as f:
                    f.write('# teszt\ntabla\tkulcs\n' + ''.join('%s\t%s\n' % (self.TABLA, k) for k in lista))
            r = dict(sor('l-00001', 0, self.REGI, uj, tabla=self.TABLA, kulcs='Strong_padded=G0002'),
                     mezo='Teljes_szocikk', ok=ok)
            ut = os.path.join(d, 'n.tsv')
            with open(ut, 'w', encoding='utf-8', newline='') as f:
                f.write('%s | lanc=l | alap=%s\n%s\n%s\n' % (
                    naplo.NAPLO_CIM, SHA, '\t'.join(naplo.NAPLO_OSZLOPOK),
                    '\t'.join(r[o] for o in naplo.NAPLO_OSZLOPOK)))
            x = {'x': 'az LSJ nincs a cikkben'}

            def mero(_f):
                return {'retegek': {'LSJ|G0002': {'angol': {'t': mai}, 'magyar': x, 'cikk': x, 'olvaso': olvaso}},
                        'karoli': {}}
            ki = io.StringIO()
            with contextlib.redirect_stdout(ki), contextlib.redirect_stderr(io.StringIO()):
                kod = T.negy_szam('l', None, d, mero, lambda _l: (True, 'ok'), lambda _s: (lambda _r: alap), [ut], None)
            return kod, ki.getvalue()

    def test_kiurites_beirva(self):
        kod, ki = self.fut()
        self.assertEqual(kod, 0, ki)
        self.assertIn('angol 1/1', ki)
        self.assertIn('olvasó 0/0; `-` 1: az olvasó erre a szóra nem ad blokkot (1)', ki)

    def test_kiurites_be_nem_irva(self):
        kod, ki = self.fut(mai=self.REGI)
        self.assertEqual(kod, 1, ki)
        self.assertIn('angol 0/1', ki)
        self.assertIn('R a mai cella nem üres', ki)

    def test_nem_kiuritesre_szant_ures_cella_bukik(self):
        for ok in ('ok', '', 'lsj_potszoveg', 'lsj_potszoveg_torles_2'):
            kod, ki = self.fut(ok=ok)
            self.assertEqual(kod, 1, ki)
            self.assertIn('angol 0/1', ki)
            self.assertIn('olvasó 0/1', ki)

    def test_listan_kivuli_kiurites_nem_talalat(self):
        """A KI23.3 ellenőr 5. ellenpéldája: szabályos `lsj_potszoveg_torles` naplósor és üres cella, de a kulcs nincs a
        kiürítési listán (vagy a lista hiányzik): a négy számban nem találat."""
        for lista in (('Strong_padded=G0003',), (), None):
            kod, ki = self.fut(lista=lista)
            self.assertEqual(kod, 1, ki)
            self.assertIn('angol 0/1', ki)
            self.assertIn('olvasó 0/1', ki)
            self.assertIn(naplo.LISTAN_KIVUL, ki)

    def test_mas_olvaso_hiba_marad_H(self):
        kod, ki = self.fut(olvaso={'h': 'olvasó: KeyError'})
        self.assertEqual(kod, 1, ki)
        self.assertIn('olvasó 0/1', ki)
        self.assertIn('H olvasó: KeyError', ki)

    def test_blokk_ures_cellahoz_nem_igazol(self):
        kod, ki = self.fut(olvaso={'hu': self.REGI, 'en': ''})
        self.assertEqual(kod, 1, ki)
        self.assertIn('olvasó 0/1', ki)

    def test_reszleges_torles_nem_kiurites(self):
        kod, ki = self.fut(uj='Ἀαρών')
        self.assertEqual(kod, 1, ki)
        self.assertIn('olvasó 0/1', ki)

    def test_a_mero_uzenete(self):
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'meres.py'), encoding='utf-8') as f:
            self.assertIn("'%s'" % naplo.NINCS_BLOKK, f.read())


class Javitokor(unittest.TestCase):
    """Az ellenőr ellenpéldái (KI22_2_ellenor.md) és a javítókör 1–21. pontja."""

    fut = Lanc.fut

    def lanc(self, cella, regi, uj, **kw):
        """Egy csere a `cella` szövegében; a mai cella a javított, ha nincs `mai`."""
        mai = kw.pop('mai', cella.replace(regi, uj, 1))
        s = sor('l-00001', cella.index(regi), regi, uj)
        return self.fut([s], mai, alap_cella=cella, **kw)

    def test_a1_hivatkozas_es_szocsere_egyutt(self):
        c = 'az atya, 1Kir 50:1 helyen'
        rossz = 'az atya, 1Móz 50:1 helyen'
        kod, ki = self.lanc(c, 'atya, 1Kir', 'apa, 1Móz', cikk=rossz, olvaso=rossz)
        self.assertEqual(kod, 1, ki)
        self.assertEqual(self.lanc(c, 'atya, 1Kir', 'apa, 1Móz')[0], 0)

    def test_a2_hianyzo_szakasz(self):
        kod, ki = self.lanc('atya', 'atya', 'apa', cikk='egészen más, apa sincs itt', olvaso='más')
        self.assertEqual(kod, 1, ki)

    def test_a3_rossz_peldany(self):
        c = 'egyik szakasz 1Kir 50:1 vége itt; a másik rész 1Kir 50:1 marad'
        rossz = c.replace('1Kir 50:1 marad', '1Móz 50:1 marad')
        kod, ki = self.lanc(c, '1Kir', '1Móz', cikk=rossz, olvaso=rossz)
        self.assertEqual(kod, 1, ki)

    def test_a4_torlo_csere_hianyzo_szakasz(self):
        kod, ki = self.lanc('lásd még 1Kir 50:1 és sok szó', ' 1Kir 50:1', '', cikk='valami más', olvaso='valami más')
        self.assertEqual(kod, 1, ki)

    def test_a5_hozzairas_a_cella_vegen(self):
        kod, ki = self.lanc('egy két három', 'három', 'három négy')
        self.assertEqual(kod, 0, ki)

    def test_a6_csak_magyar_az_olvaso_angolja_rossz(self):
        kod, ki = self.lanc('lásd 1Kir 50:1 ott', '1Kir', '1Móz', angol='see 1Ki 50:1', olvaso_en='see 1Ki 50:1')
        self.assertEqual(kod, 1, ki)
        self.assertEqual(self.lanc('lásd 1Kir 50:1 ott', '1Kir', '1Móz', angol='see Gen 50:1',
                                   olvaso_en='see Gen 50:1')[0], 0)

    def test_h0349_csak_az_egyik_nyelv(self):
        """Ha a másik nyelvben a régi marad, a lánc nem zárható."""
        kod, ki = self.lanc('arámi אֵיכָא, hol? vö. csak 2Kir 6:13 Kt Én 1:7', '2Kir 6:13', '2Móz 6:13',
                            angol='only 2Kin 6:13 Kt Song 1:7', olvaso_en='only 2Kin 6:13 Kt Song 1:7')
        self.assertEqual(kod, 1, ki)

    def test_h3372_a_regi_mashol_jogosan_all(self):
        c = 'első 1Kir 50:1 dicséret; második rész 1Kir 50:1 marad'
        uj = c.replace('1Kir', '1Móz', 1)
        s = sor('l-00001', c.index('1Kir'), '1Kir', '1Móz')
        kod, ki = self.fut([s], uj, alap_cella=c, olvaso=uj)
        self.assertEqual(kod, 0, ki)

    def test_alakok_b2(self):
        h = itelet.Hely('BDB', 'H0423', '1Móz 24:11', '1Móz 24:41')
        jo = '1Móz 24:41; '
        for szoveg, vart in (('שֵׁם24:11', 'R'), ('1Móz24:11', 'R'), ('v.24:11', 'R'), ('24:3b, 11', 'R'),
                             ('24:3 és 11', 'H'), ('24:9-11', 'H'), ('24:3, 11 Isten szava', 'H'), ('1Móz 24,11', 'H')):
            self.assertEqual(itelet.itel(h, jo + szoveg, 1)[0], vart, szoveg)

    def test_h0197_heber_betuhoz_tapadt(self):
        h = itelet.Hely('BDB', 'H0197', '2Krón 15:8', '2Krón 8:12')
        t = '2Chr 29:7, ׳א יהוה 29:17; 8:12 (altar in front of); ׳א יהוה15:8 (id.), compare'
        self.assertEqual(itelet.itel(h, t, 1)[0], 'R')

    def test_betus_vers_es_nem_hely(self):
        self.assertEqual(helyek('Gen 39:3b, 13; 53f, 56; 3kk., 5')[:2], [('1Móz', 39, 3), ('1Móz', 39, 13)])
        self.assertEqual(helyek('Gen 12:34:56'), [])

    def test_b3_szoreszlet(self):
        h = itelet.Hely('Thayer', 'G2671', 'Verfiuchung', 'Verfluchung')
        for t in ('Verfluchung és Verfiuchungot', 'Verfluchung és verfiuchung'):
            self.assertEqual(itelet.itel(h, t, 1)[0], 'H', t)

    def test_b4_heber_szam_az_azonossag(self):
        h = itelet.Hely('BDB', 'H0001', 'Zsolt 51:3', 'Zsolt 51:5')
        self.assertEqual(itelet.itel(h, 'Zsolt 51:3 (héber számozás: 51:5)', 1)[0], 'J')

    def test_elirt_ma(self):
        h = itelet.Hely('BDB', 'H0423', '1Móz 24:12', '1Móz 24:41')
        alap = {'angol': {'t': 'Gen 24:11; 24:41'}, 'magyar': {'t': '1Móz 24:11; 24:41'}}
        mert = dict(alap, cikk={'t': '1Móz 24:41'}, olvaso={'hu': '1Móz 24:41', 'en': ''})
        self.assertEqual({x[0] for x in itelet.ertekel(h, alap, mert, {}).values()}, {'H'})

    def test_h0056_karoli_szabaly(self):
        """A szabály három esete, és a hiányzó pár: soha nem néma."""
        h = itelet.Hely('BDB', 'H0056', '1Sám 3:26', 'Ézs 3:26')
        k = {('Ézs', 3, 26): {(3, 27)}}
        self.assertEqual(itelet.karoli_hiba(h, 'kapuk Ézs 3:26; föld Ézs 24:4', k), 'R')     # jelöletlen héber
        self.assertIsNone(itelet.karoli_hiba(h, 'kapuk Ézs 3:27', k))                        # Károli-szám
        self.assertIsNone(itelet.karoli_hiba(h, 'kapuk Ézs 3:27 (héber számozás: 3:26)', k))
        self.assertIsNone(itelet.karoli_hiba(h, 'kapuk Ézs 3:26', {('Ézs', 3, 26): {(3, 26)}}))
        self.assertEqual(itelet.karoli_hiba(h, 'kapuk Ézs 3:26', {('Ézs', 3, 26): set()}), 'H')   # ismeretlen pár
        self.assertEqual(itelet.karoli_hiba(h, 'kapuk Ézs 3:28 (héber számozás: 3:26)', k), 'R')   # rossz Károli-szám
        self.assertIsNone(itelet.karoli_hiba(h, 'kapuk Ézs 3:26', {}))                       # Újszövetség: nincs bejegyzés
        zarojel = itelet.Hely('BDB', 'H0056', '1Sám 3:26', 'Ézs 3:26 (Károli 3:27)')
        self.assertEqual(itelet.karoli_hiba(zarojel, 'kapuk Ézs 3:26', None), 'R')

    def test_hianyos_versmegfeleltetes(self):
        """A vak próba lelete: a tábla `igehely_mt` mezője több könyvnél üres. Ismeretlen párnál a cikk száma nem
        mérhető, akárhogyan írja."""
        def cikk(helyes, celok, szoveg):
            h = itelet.Hely('BDB', 'H0001', '1Móz 50:40', helyes)
            nyers = {'t': '1Móz 50:40'}
            kesz = {'t': helyes}
            return itelet.ertekel(h, {'angol': nyers, 'magyar': nyers, 'cikk': nyers, 'olvaso': {'hu': '', 'en': ''}},
                                  {'angol': kesz, 'magyar': kesz, 'cikk': {'t': szoveg}, 'olvaso': {'hu': helyes, 'en': ''}},
                                  {}, celok)['cikk'][0]
        ismert, ures = {('Mal', 3, 19): {(4, 1)}}, {('Mal', 3, 19): set()}
        self.assertEqual(cikk('Mal 3:19', ismert, 'Mal 3:19'), 'R')
        self.assertEqual(cikk('Mal 3:19', ismert, 'Mal 4:1 (héber számozás: 3:19)'), 'J')
        self.assertEqual(cikk('Mal 3:19', ismert, 'Mal 4:1'), 'J')                             # a Károli-szám
        self.assertEqual(cikk('Mal 3:19', ures, 'Mal 3:19'), 'H')
        self.assertEqual(cikk('Mal 3:19', ures, 'Mal 4:1 (héber számozás: 3:19)'), 'H')
        self.assertEqual(cikk('Mal 3:19', ismert, 'Mal 4:2 (héber számozás: 3:19)'), 'R')
        self.assertEqual(cikk('Mal 1:3', {('Mal', 1, 3): {(1, 3)}}, 'Mal 1:3'), 'J')

    def fa(self, d, tabla, macula, tahot, ures=None):
        """Kis mérőfa: tábla, Macula, TAHOT; a `Fa` a valódi olvasóival."""
        import meres
        os.makedirs(os.path.join(d, 'konkordancia'))
        fajlok = {'konkordancia/Karoli_versmegfeleltetes.tsv': 'igehely_karoli\tigehely_kjv\tigehely_mt\n' + tabla,
                  'konkordancia/Macula_heber_X.tsv': 'ref\tkaroli\tallapot\tstrong\n' + macula,
                  'konkordancia/TAHOT_kivonat.tsv': 'Igehely\tStrong-szám\n' + tahot,
                  'konkordancia/Konyv_normalizalo_tabla.tsv': 'STEPBible-rövidítés\tMagyar rövidítés\nMal\tMal\n'
                                                              'Isa\tÉzs\nLam\tJSir\n',
                  'konkordancia/BDB_strong_alias.tsv': 'masodlagos_strong\ttabla_strong\n'}
        if ures is not None:
            fajlok[meres.URES_IGAZOLT] = ures
        for rel, sz in fajlok.items():
            os.makedirs(os.path.dirname(os.path.join(d, rel)), exist_ok=True)
            with open(os.path.join(d, rel), 'w', encoding='utf-8') as f:
                f.write(sz)
        fa = meres.Fa.__new__(meres.Fa)
        fa.gy, fa._tablak, fa._cs = d, {}, {}
        return fa

    @staticmethod
    def szoveg(minta, vers, szavak):
        return ''.join(minta % ((vers, i) if minta.count('%') == 2 else (vers, n, i))
                       for n, i in enumerate(szavak, 1))

    def test_eltolt_fejezet_a_szo_mindket_versben(self):
        """A második vak próba lelete: eltolt számozásnál a szócikk szava (H0056) a héber f:v és a Károli f:v versben is
        áll; az egyszavas igazolás jónak vette. A vers egész szókészlete dönt."""
        mac, tah = 'MAL %s!%d\tMal 9:9\trendben\tH%04d\n', 'Mal %s\tH%04d\n'
        macula = (self.szoveg(mac, '3:19', [56, 11, 12, 13]) + self.szoveg(mac, '1:3', [21, 22, 23, 24])
                  + self.szoveg(mac, '2:5', [31, 32, 33, 34]))
        tahot = (self.szoveg(tah, '3:19', [56, 41, 42, 43]) + self.szoveg(tah, '4:1', [56, 11, 12, 13])
                 + self.szoveg(tah, '1:3', [21, 22, 23, 24]) + self.szoveg(tah, '2:5', [31, 32, 51, 52])
                 + self.szoveg(tah, '2:6', [33, 34, 53, 54]))
        with tempfile.TemporaryDirectory() as d:
            fa = self.fa(d, 'Mal 4:1\t4:1\t\nMal 1:3\t1:3\t\nMal 2:5\t2:5\t\n', macula, tahot)
            ki = fa.karoli([{'szotar': 'BDB', 'strong': 'H0056', 'hivek': [
                ['Mal', 3, 19], ['Mal', 1, 3], ['Mal', 2, 5], ['Mt', 1, 1]]}])
        self.assertEqual(ki, {'BDB|H0056|Mal 3:19': ['4:1'], 'BDB|H0056|Mal 1:3': ['1:3'], 'BDB|H0056|Mal 2:5': []})
        h = itelet.Hely('BDB', 'H0056', 'Mal 9:19', 'Mal 3:19')
        self.assertEqual(itelet.karoli_hiba(h, 'Mal 3:19', {('Mal', 3, 19): {(4, 1)}}), 'R')

    def test_kitoltott_cella_es_a_szoveg_ellentmondasa(self):
        mac, tah = 'ISA %s!%d\tÉzs 9:9\trendben\tH%04d\n', 'Ézs %s\tH%04d\n'
        macula = self.szoveg(mac, '9:1', [1, 2, 3, 4]) + self.szoveg(mac, '3:26', [5, 6, 7, 8])
        tahot = self.szoveg(tah, '9:2', [1, 2, 3, 4]) + self.szoveg(tah, '3:27', [5, 6, 7, 8])
        with tempfile.TemporaryDirectory() as d:
            fa = self.fa(d, 'Ézs 9:1\t\t9:1\nÉzs 3:27\t\t3:26\nÉzs 5:2\t\t5:1\n', macula, tahot)
            ki = fa.karoli([{'szotar': 'BDB', 'strong': 'H0001', 'hivek': [['Ézs', 9, 1], ['Ézs', 3, 26], ['Ézs', 5, 1]]}])
        self.assertEqual(ki, {'BDB|H0001|Ézs 9:1': [], 'BDB|H0001|Ézs 3:26': ['3:27'], 'BDB|H0001|Ézs 5:1': ['5:2']})

    def test_szoveg_dont(self):
        import meres
        sz = {'H1', 'H2', 'H3', 'H4', 'H5'}
        self.assertEqual(meres.szoveg_dont(sz, {'1:1': sz, '1:2': {'H1', 'H2'}}), '1:1')
        self.assertIsNone(meres.szoveg_dont(sz, {'1:1': sz, '1:2': {'H1', 'H2', 'H3', 'H4'}}))   # kis előny
        self.assertIsNone(meres.szoveg_dont(sz, {'1:1': {'H1', 'H2', 'H3'}}))                    # kevés egyezés
        self.assertIsNone(meres.szoveg_dont({'H1', 'H2'}, {'1:1': sz}))                          # túl rövid vers

    def test_olvaso_szamozasi_megjegyzes_nem_talalat(self):
        """Az olvasó „= Károli …” megjegyzése nem bizonyítja, hogy a javított hely a szövegben áll."""
        import meres
        r = meres.szetvalaszt('<p>így 1Krón 2:5</p><p class="megj szk-szamozas">Versszámozás: 2Krón 2:6 = Károli '
                              '2Krón 2:7</p>')
        self.assertNotIn('2:7', r['hu'] + r['en'] + r['teljes'])
        h = itelet.Hely('BDB', 'H0001', '1Krón 2:6', '2Krón 2:6')
        self.assertEqual(itelet.itel(h, r['hu'], 1)[0], 'H')

    def test_ures_igazolt_fajl(self):
        """A KI23.13 listája: a benne álló versnél az üres cella azonos szám; fájl nélkül a pár nem ismert."""
        def parok(tartalom):
            with tempfile.TemporaryDirectory() as d:
                fa = self.fa(d, 'Mal 1:3\t1:3\t\nMal 1:4\t1:4\t\nMal 4:1\t4:1\t3:19\nSir 1:2\t1:2\t\n', '',
                             'Mal 1:3\tH0001\nSir 1:2\tH0001\n', tartalom)
                ki = fa.karoli([{'szotar': 'BDB', 'strong': 'H0056', 'hivek': [
                    ['Mal', 1, 3], ['Mal', 1, 4], ['Mal', 3, 19], ['JSir', 1, 2]]}])
                return [ki['BDB|H0056|' + v] for v in ('Mal 1:3', 'Mal 1:4', 'Mal 3:19', 'JSir 1:2')]
        self.assertEqual(parok(None), [[], [], ['4:1'], []])
        self.assertEqual(parok('igehely_karoli\nMal 1:3\nMal 3:19\nSir 1:2\n'), [['1:3'], [], ['4:1'], ['1:2']])
        self.assertEqual(parok('Mal 1:3\n'), [['1:3'], [], ['4:1'], []])          # fejléc nélkül is
        with self.assertRaises(ValueError):
            parok('igehely_karoli\nMal 1:3\nhibás sor\n')

    def test_van_d_h_szama(self):
        """A 3. vak próba lelete (H6778): a „van d. H.” utáni szám egy másik kiadásé, nem jelöletlen héber szám."""
        def kiadas(sz):
            return [(h.fej, h.vers, h.kiadas) for h in elemzo.hivatkozasok(sz)]
        cikk = '1Krón 12:40 (héber számozás: 12:41) (van d. H. 1Krón 12:40).'
        self.assertEqual(kiadas(cikk), [(12, 40, None), (12, 40, ('1Krón', 12, 41, 12, 40))])
        self.assertEqual(kiadas('1Chr 12:37 (van d. H. v.12:36), 19:18')[1:], [(12, 36, ('1Krón', 12, 37, 12, 37)),
                                                                             (19, 18, None)])
        self.assertEqual([x[2] and x[2][2] for x in kiadas('1Chr 12:24; 12:39 (van d. H. v.12:23; v.12:38) 29:1')],
                         [None, None, 24, 39, None])
        self.assertEqual(kiadas('1Krón 12:6 (Baer, v.12:5 van d. H)')[1][2], ('1Krón', 12, 6, 12, 6))
        self.assertEqual([x[2] for x in kiadas('5Móz 25:19; 2Móz 17:14 van d. H; 3:15')], [None] * 3)   # szövegváltozat
        self.assertEqual([x[2] for x in kiadas('Ezsd 4:8 (van d. H. רָא-); Dán 5:1')], [None, None])
        self.assertEqual(kiadas('2Móz 20:18 (Gi; van d. H. 20:21), 1Kir 8:12')[1], (20, 21, ('2Móz', 20, 18, 20, 18)))
        self.assertEqual([x[2] and x[2][2] for x in kiadas('1Krón 12:18; v.12:22; v.12:23, van d. H. v.12:17; v.12:21; '
                                                           'v.12:22), így')], [None, None, None, 18, 22, 23])
        self.assertEqual(kiadas('(van d. H. 1Krón 12:40)')[0][2], ())                                  # nincs párja

        # a kiadásnév utáni pontosvessző, több név, és a már átszámolt fő számmal egyenlő szám
        for sz in ('1Krón 12:40 (héber számozás: 12:41) (Baer; v.12:40 van d. H)',
                   '1Krón 12:40 (héber számozás: 12:41) (Baer Ginsb; v.12:40 van d. H.)',
                   '1Krón 12:40 (héber számozás: 12:41) (Baer, v.12:40 van d. H)',
                   '1Krón 12:40 (héber számozás: 12:41) (Gi; van d. H. Baer 12:40)',
                   '1Krón 12:40 (héber számozás: 12:41) (E; Gi 12:40) = 5Móz 5:18'):
            self.assertEqual(kiadas(sz)[1][2], ('1Krón', 12, 41, 12, 40), sz)
            self.assertIsNone(itelet.karoli_hiba(itelet.Hely('BDB', 'H1', '2Sám 12:40', '1Krón 12:40'), sz,
                                                 {('1Krón', 12, 40): {(12, 39)}, ('1Krón', 12, 41): {(12, 40)}}), sz)
        for sz in ('1Krón 12:41 (Baer; v.12:40 van d. H)', '1Krón 12:41 (Baer Ginsb; v.12:40 van d. H)'):   # az ellenpár
            self.assertEqual(itelet.karoli_hiba(itelet.Hely('BDB', 'H1', '2Sám 12:40', '1Krón 12:40'), sz,
                                                {('1Krón', 12, 40): {(12, 39)}, ('1Krón', 12, 41): {(12, 44)}}), 'R', sz)
        self.assertEqual([x[2] and x[2][2] for x in kiadas('1Sám 24:5; 24:7 (Gi; v.24:4; v.24:6 van d. H. Baer); 25:1')],
                         [None, None, 5, 7, None])
        self.assertEqual(kiadas('1Sám 24:11 (van d. H. Baer; 24:10 Gi), 5Móz 1:1')[1][2], ('1Sám', 24, 11, 24, 11))
        self.assertEqual(kiadas('Józs 7:2 és máshol; vö. Baer 1Móz 12:8')[1][2], None)                         # utalás
        self.assertEqual(kiadas('1Sám 24:15 (Gi; 24:16. v. van d. H. Baer)')[1][2], ('1Sám', 24, 15, 24, 15))
        self.assertEqual([x[2] for x in kiadas('עָשׂוֺ 1Móz 7:5 (4:18 van d. H. עָשׂוּ)')], [None, None])       # más fejezet
        self.assertEqual([x[2] for x in kiadas('Jób 32:22 (Ginsb; Jób 32:22 van d. H. Baer)')], [None, None])  # szövegváltozat

        def itel(szoveg, karoli, helyes='1Krón 12:40'):
            return itelet.karoli_hiba(itelet.Hely('BDB', 'H6778', '2Sám 12:40', helyes), szoveg, karoli)
        par = {('1Krón', 12, 40): {(12, 39)}, ('1Krón', 12, 41): {(12, 40)}}
        self.assertIsNone(itel(cikk, par))                                                   # jó hely: nem R
        self.assertEqual(itel(cikk, {('1Krón', 12, 40): {(12, 39)}, ('1Krón', 12, 41): set()}), 'H')
        rossz = {('1Krón', 12, 40): {(12, 39)}, ('1Krón', 12, 41): {(12, 44)}}
        self.assertEqual(itel('1Krón 12:41 (van d. H. 1Krón 12:40)', rossz), 'R')            # egyik szám sem jó
        self.assertEqual(itel('1Krón 12:40; 5Móz 1:1', par), 'R')                            # jelöletlen héber szám: marad
        self.assertEqual(itel('1Krón 12:41 (van d. H. 12:40)', par, '1Krón 12:41'), 'H')     # vegyes: a párja a jó

    def test_sece_ketszer_allo_elem(self):
        """G3474: a hibás elem kétszer áll, a lapgenerátor a javítottat ismétlés nélkül egyszer írja ki."""
        h = itelet.Hely('SECE', 'G3474', 'שָׂכַל', 'סָכָל')
        rossz = {'t': 'Hebrew: נָבָל, שָׂכַל, שָׂכַל Derivation: x'}
        x = {'x': 'nincs'}
        ki = itelet.ertekel(h, {'angol': rossz, 'magyar': x, 'cikk': x, 'olvaso': rossz},
                            {'angol': rossz, 'magyar': x, 'cikk': {'lista': ['נָבָל', 'סָכָל']}, 'olvaso': rossz}, {})
        self.assertEqual((ki['angol'][0], ki['cikk'][0], ki['olvaso'][0]), ('R', 'J', 'R'))

    def test_lanc_karoli_a_cikkben(self):
        kod, ki = self.lanc('kapuk 1Sám 3:26 ott', '1Sám', 'Ézs', karoli={'BDB|H0001|Ézs 3:26': ['3:27']})
        self.assertEqual(kod, 1, ki)

    def test_forditasok_bdb_elfogadott(self):
        s = sor('l-00001', 0, 'egy', 'két', tabla=naplo.FORDITASOK, kulcs='szotar=BDB|strong=H0001')
        hl = naplo.helyek([dict(s, mezo='forditas_hu')],
                          lambda _r: 'szotar\tstrong\tforditas_hu\nBDB\tH0001\tegy\n')[1]
        self.assertEqual((hl[0].szotar, hl[0].nyelv), ('BDB', 'magyar'))


class Parancssor(unittest.TestCase):
    def test_tiltott_kombinaciok(self):
        for argv in (['--elobb', 'x.py', '--hely', 'BDB', 'H0001', 'a', 'b'], ['--elobb', 'x.py'],
                     ['--lista', 'x', '--negy-szam', 'l'], ['--negy-szam', 'l', '--probahelyek', 'x']):
            with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as e:
                T.main(argv)
            self.assertNotEqual(e.exception.code, 0)

    def test_hely_kilepokod(self):
        eredeti = T.mer_helyek
        try:
            for itelet_, kod in (('JJ-J', 0), ('JRJJ', 1), ('RHJJ', 2)):
                it = dict(zip(itelet.RETEGEK, [(x, '') for x in itelet_]))
                T.mer_helyek = lambda h, _a: [(h[0], it, {n: {'x': ''} for n in itelet.RETEGEK}, {})]
                with contextlib.redirect_stdout(io.StringIO()):
                    self.assertEqual(T.helymod([('BDB', 'H0001', 'a', 'b')], 'munkafa'), kod)
        finally:
            T.mer_helyek = eredeti


class Horgony(unittest.TestCase):
    """A megjelenítő átírja a keretet: a hely a környező szavakkal mérődik be."""

    def itel(self, elotte, regi, uj, utana, *reszek):
        c = naplo.Cella(elotte + regi + utana)
        c.lep(len(elotte), regi, uj, 'x')
        return naplo.horgony_itelet(c.horgony(c.csoportok[0]), list(reszek))[0]

    def test_szomszedos_jelet_a_lap_is_javit(self):
        t = ('szent levele [ET] Barnabás levele 2, 2', ' [ET]', '', '; később másutt olvasható')
        self.assertEqual(self.itel(*t, 'szent levele Barnabás levele 2, 2; később másutt olvasható'), 'J')
        self.assertEqual(self.itel(*t, 'szent levele Barnabás levele 2, 2 [ET]; később másutt olvasható'), 'R')

    def test_minusz_csak_ha_a_kornyezet_sincs_ott(self):
        t = ('alma körte ', '[ET]', '', ' szilva barack')
        self.assertEqual(self.itel(*t, 'egészen más szöveg'), '-')
        self.assertEqual(self.itel(*t, 'alma körte valami más'), 'H')

    def test_irasjel_takaritas(self):
        t = ('Lukács evangéliuma 18:21; 21:()', ', ;', ';', ' azután pedig')
        self.assertEqual(self.itel(*t, 'Lukács evangéliuma 18:21; 21: azután pedig'), 'J')
        self.assertEqual(self.itel(*t, 'Lukács evangéliuma 18:21; 21:, ; azután pedig'), 'R')

    def test_csak_idezojel_csere_nem_tunik_el(self):
        t = ('ez egy ', "'szó'", '„szó”', ' ebben lássuk')
        self.assertNotEqual(self.itel(*t, "ez egy (x) 'szó' ebben lássuk"), 'J')

    def test_forditas_nem_eliras(self):
        def szavak(regi, uj):
            c = naplo.Cella('x ' + regi + ' y')
            c.lep(2, regi, uj, 'x')
            return naplo.kivett_szavak(c.szoveg, c.csoportok[0])
        self.assertEqual(szavak('Aeschylus', 'Aiszkhülosz'), [])
        self.assertEqual(szavak('Verfiuchung', 'Verfluchung'), ['Verfiuchung'])
        self.assertEqual(szavak('כְּלָלָה', 'קְלָלָה'), ['כְּלָלָה'])


class Minosegor(unittest.TestCase):
    """A minőségőr-eredmény kötelező: csak a kiírt OK és a 0 kód együtt jó."""

    def itel(self, kod):
        with tempfile.TemporaryDirectory() as d:
            ut = os.path.join(d, 'm.py')
            with open(ut, 'w', encoding='utf-8') as f:
                f.write('import sys\n' + kod)
            return T.minosegor('l', d, ut)

    def test_eredmeny(self):
        self.assertTrue(self.itel("assert sys.argv[1:4] == ['ellenoriz', '--lanc', 'l']\nprint('MINŐSÉGŐR: OK')")[0])
        self.assertFalse(self.itel("print('MINŐSÉGŐR: SÉRÜL (1 mérce)'); sys.exit(1)")[0])
        self.assertFalse(self.itel("print('minden rendben')")[0])                 # 0 kód, de nincs eredménysor
        self.assertFalse(self.itel("print('MINŐSÉGŐR: OK'); sys.exit(2)")[0])
        self.assertFalse(T.minosegor('l', '.', 'nincs_ilyen.py')[0])


@unittest.skipUnless('--vegig' in sys.argv, 'lassú, valódi renderelővel: --vegig')
class VegpontokKozott(unittest.TestCase):
    """A c666ad894 kivonatának ideiglenes másolatán, valódi megjelenítőkkel."""

    TABLAK = ('adat/bdb_szakaszok.tsv', 'adat/bdb_szakasz_hu.tsv', 'adat/forditasok.tsv')

    def fut(self, cserek, elavult_javitosor=None):
        import shutil
        sha = allapot.teljes_sha('c666ad894')
        forras = allapot.gyoker(sha)
        olv = naplo.git_olvaso(allapot.REPO, sha)
        with tempfile.TemporaryDirectory() as d:
            cel = os.path.join(d, 'fa')
            shutil.copytree(forras, cel)
            sorok = []
            regi_hashek = {rel: _kapu_hash(cel, rel) for rel in self.TABLAK}
            for n, (tabla, strong, regi, uj) in enumerate(cserek, 1):
                mezo = {'adat/bdb_szakaszok.tsv': 'szoveg', 'adat/bdb_szakasz_hu.tsv': 'szoveg_hu',
                        'adat/forditasok.tsv': 'forditas_hu'}[tabla]
                with open(os.path.join(cel, tabla), encoding='utf-8', newline='') as f:
                    sz = f.read().split('\n')
                fej = next(x for x in sz if x and not x.startswith('#')).rstrip('\r').split('\t')
                for i, x in enumerate(sz):
                    r = dict(zip(fej, x.rstrip('\r').split('\t')))
                    if r.get('strong') == strong and regi in r.get(mezo, '') and r.get('szotar', 'BDB') == 'BDB':
                        kulcs = ('strong=%s|sorszam=%s' % (strong, r['sorszam']) if 'sorszam' in r else
                                 '|'.join('%s=%s' % (o, r[o]) for o in ('szotar', 'strong', 'entry_id',
                                                                       'jelentes_szam', 'mezo')))
                        p = r[mezo].index(regi)
                        m = x.rstrip('\r').split('\t')
                        m[fej.index(mezo)] = r[mezo][:p] + uj + r[mezo][p + len(regi):]
                        sz[i] = '\t'.join(m) + ('\r' if x.endswith('\r') else '')
                        sorok.append(['v-%05d' % n, 'v', 'csere', tabla, kulcs, mezo, str(p), regi, uj, 'ok', '', 'i',
                                      'manual', ''])
                        break
                else:
                    raise AssertionError('nincs ilyen hely: %s %s %s' % (tabla, strong, regi))
                with open(os.path.join(cel, tabla), 'w', encoding='utf-8', newline='') as f:
                    f.write('\n'.join(sz))
            # a generált táblák fejléc-lenyomata: a lapgen frissességi kapuja elutasítaná a módosított forrást
            if elavult_javitosor:           # a beolvasztott hely javítósora (B78) elavul: a másolatból kimarad
                ut = os.path.join(cel, 'adat', 'szotar_hu_javitas.tsv')
                with open(ut, 'rb') as f:
                    sz = f.read().split(b'\n')
                marad = [x for x in sz if x.split(b'\t')[1:4] != [a.encode() for a in elavult_javitosor]]
                assert len(marad) < len(sz), 'nincs ilyen javítósor'
                with open(ut, 'wb') as f:
                    f.write(b'\n'.join(marad))
            _lenyomatok(cel, {r: h for r, h in regi_hashek.items() if r in {x[0] for x in cserek}})
            ut = os.path.join(d, 'naplo.tsv')
            with open(ut, 'w', encoding='utf-8', newline='') as f:
                f.write('%s | lanc=v | alap=%s\n%s\n' % (naplo.NAPLO_CIM, sha, '\t'.join(naplo.NAPLO_OSZLOPOK))
                        + ''.join('\t'.join(x) + '\n' for x in sorok))
            ki = io.StringIO()
            with contextlib.redirect_stdout(ki):
                kod = T.negy_szam('v', None, cel, None, lambda _l: (True, 'ok'), lambda _s: olv, [ut])
            return kod, ki.getvalue()

    def test_h0423_mindket_nyelven(self):
        regi, uj = '24:11 + (4', '24:41 + (4'
        cserek = [(t, 'H0423', regi, uj) for t in self.TABLAK]
        # a hely javítósora a mai adaton megvan: amíg marad, a cikk nem renderelhető, és a lánc nem zárható
        kod, ki = self.fut(cserek)
        print(ki)
        self.assertEqual(kod, 1, ki)
        self.assertIn('javítósor elavult', ki)
        kod, ki = self.fut(cserek, elavult_javitosor=('H0423', '2', '24:11 +'))
        print(ki)
        self.assertEqual(kod, 0, ki)

    def test_h0349_csak_angolul(self):
        kod, ki = self.fut([('adat/bdb_szakaszok.tsv', 'H0349', '2Kin 6:13', 'Exod 6:13')])
        print(ki)
        self.assertNotEqual(kod, 0, ki)


@unittest.skipUnless('--vegig' in sys.argv, 'lassú, valódi renderelővel: --vegig')
class SeceFoproba(unittest.TestCase):
    """A teljes `--negy-szam sece` a minőségőrrel, ideiglenes git-klónon (a KI22.2 mércéje)."""

    def fut(self, *kapcsolok):
        import subprocess
        r = subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'foproba.py'), 'sece']
                           + list(kapcsolok), capture_output=True, env=dict(os.environ, PYTHONIOENCODING='utf-8'))
        return r.returncode, r.stdout.decode('utf-8', 'replace') + r.stderr.decode('utf-8', 'replace')

    def test_zold(self):
        kod, ki = self.fut()
        self.assertEqual(kod, 0, ki)
        self.assertIn('MINŐSÉGŐR: OK', ki)

    def test_hianyzo_minoseg_eredmeny_bukik(self):
        kod, ki = self.fut('--minta-nelkul')
        self.assertEqual(kod, 1, ki)
        self.assertIn('angol 107/107', ki)          # a négy szám jó, csak a minőségőr buktat
        self.assertIn('minőségőr: BUKÁS', ki)


def _kapu_hash(gyoker, rel):     # a lapgen frissességi kapujának sorvég-normalizált sha256-a
    import hashlib
    with open(os.path.join(gyoker, rel), 'rb') as f:
        return hashlib.sha256(f.read().replace(b'\r\n', b'\n')).hexdigest()[:12]


def _lenyomatok(gyoker, regi_hashek):
    """A módosított forrásra épülő generált táblák fejlécében a forrás-lenyomat frissítése, láncban (csak az
    ideiglenes másolaton). `regi_hashek`: {a módosított tábla: a módosítás előtti lenyomata}; csak a pontosan arra
    mutató hivatkozás cserélődik, ezért a lánc véges."""
    sor_kell = sorted(regi_hashek.items())
    while sor_kell:
        rel, regi = sor_kell.pop(0)
        uj_tag = '%s@%s' % (rel, _kapu_hash(gyoker, rel))
        for nev in sorted(os.listdir(os.path.join(gyoker, 'adat'))):
            if not nev.endswith('.tsv') or 'adat/' + nev == rel:
                continue
            ut = os.path.join(gyoker, 'adat', nev)
            with open(ut, 'rb') as f:
                sz = f.read()
            if ('%s@%s' % (rel, regi)).encode() not in sz:
                continue
            elozo = _kapu_hash(gyoker, 'adat/' + nev)
            with open(ut, 'wb') as f:
                f.write(sz.replace(('%s@%s' % (rel, regi)).encode(), uj_tag.encode()))
            sor_kell.append(('adat/' + nev, elozo))


class TesztHibatures(unittest.TestCase):
    """A KI23.9 hibája: a mérő megszűnt függvényt hívott, minden szócikk hibára futott, a szám mégis nulla volt.
    A hívók a valódi `meres.main`-t futtatják (folyamaton belül), a renderelő helyén olyan modullal, amelyből hiányzik
    a függvény."""

    STRONGOK = ['H%04d' % i for i in range(1, 201)]

    def fut(self, hivo, hibas=None, strongok=None):
        """(eredmény vagy kivétel, kiírás). `hibas`: ezeknél a szavaknál fut hibára a cikk (None: mindnél)."""
        import types
        from unittest import mock
        import elemzo
        import meres
        strongok = self.STRONGOK if strongok is None else strongok
        hibas = set(strongok if hibas is None else hibas)
        sorok = {st: [{'sorszam': '1', 'szoveg': 'x', 'szoveg_hu': 'x', 'utvonal': '1'}] for st in strongok}

        class Jo:
            def __init__(self, _l=None):
                pass

            def szoveg(self):
                return '1Móz 1:1'
        jo = types.SimpleNamespace(Bekezdes=Jo, **{n: (lambda *a: None) for n in
                                                   ('izolal', 'karoli_szamozas', 'takaritas', 'belso_jelek_torlese')})
        fak = lambda st: ([{'fej': None, 'szakaszok': [(('1',), None, st, None, 'sz1')]}], None)  # noqa: E731
        g = types.SimpleNamespace(kartya_fa=fak, thayer_fa=lambda st, _f: fak(st))

        def lap(fa):
            return {'k': types.SimpleNamespace(forditasok=None), 'g': g, 'b': None, 'karoli': set(),
                    'KL': types.SimpleNamespace(_jelolt=lambda k, s, x, *a: x), 'Strong': str,
                    # a hibás szónál a `K` modulból minden függvény hiányzik
                    'K': fa.hianyos if hibas == set(strongok) or fa.strong_most in hibas else jo}

        def init(fa, gyoker):
            fa.gy, fa._tablak, fa._lap, fa._con, fa._cs = gyoker, {}, None, None, {'mt_konyvek': set()}
            fa.hianyos, fa.strong_most = types.SimpleNamespace(), None

        eredeti_cikk = meres.Fa.cikk

        def cikk(fa, szotar, strong):
            fa.strong_most = strong
            return eredeti_cikk(fa, szotar, strong)

        def futtat(cmd, input=None, **_kw):
            ki, baj = io.StringIO(), io.StringIO()
            be = io.TextIOWrapper(io.BytesIO(input), encoding='utf-8')
            kod = 0
            with contextlib.redirect_stdout(ki), contextlib.redirect_stderr(baj), mock.patch.object(sys, 'stdin', be), \
                    mock.patch.object(sys, 'argv', cmd[1:]):
                try:
                    meres.main()
                except SystemExit as e:
                    kod = e.code
            return types.SimpleNamespace(returncode=kod, stdout=ki.getvalue().encode('utf-8'),
                                         stderr=baj.getvalue().encode('utf-8'))

        modulok = {n: types.ModuleType(n) for n in ('blokkok', 'bdb_tagolas', 'lekerdezesek')}
        modulok['bdb_tagolas'].szocikkek = lambda *a: ([], None)
        modulok['lekerdezesek'].magyar_gorog = lambda con, st: []
        modulok['elemzo_sajat'] = elemzo
        stub = dict(__init__=init, cikk=cikk, lap=lap, con=lambda fa: None, mt_karoli=lambda fa: {},
                    heber_versek=lambda fa: {}, karoli_szamai=lambda fa, k, v: set(), terkep=lambda fa, st: {},
                    kontext=lambda fa, st: None, csoport=lambda fa, rel, o: sorok, bdb_strong=lambda fa, st: st,
                    angol=lambda fa, sz, st: {'t': 'x'}, magyar=lambda fa, sz, st: {'t': 'x'},
                    olvaso=lambda fa, sz, st: {'hu': 'x', 'en': ''}, tanuk=lambda fa, h: {})
        kiiras = io.StringIO()
        with mock.patch.multiple(meres.Fa, **stub), mock.patch.object(T.subprocess, 'run', futtat), \
                mock.patch.object(allapot, 'gyoker', lambda _a: T.REPO), \
                mock.patch.object(allapot, 'teljes_sha', lambda a: a), \
                mock.patch.dict(sys.modules, modulok), contextlib.redirect_stdout(kiiras), \
                contextlib.redirect_stderr(io.StringIO()):
            try:
                eredmeny = hivo()
            except (Exception, SystemExit) as e:
                eredmeny = e
        return eredmeny, kiiras.getvalue()

    def szamozas(self, **kw):
        import minta
        with mock_attr(minta, 'kartya_szavak', lambda _l: {'H0001'}):
            return self.fut(lambda: minta.szamozas(None), **kw)

    def test_szamozas_megall(self):
        e, ki = self.szamozas()
        self.assertIsInstance(e, (RuntimeError, SystemExit), ki)
        self.assertNotIn('jelöletlen héber szám', ki)

    def test_azonossag_megall(self):
        e, ki = self.fut(lambda: T.main([]))
        self.assertEqual(e, 1, ki)
        self.assertNotIn('eltérő szakasz', ki)

    def test_hely_es_negy_szam_mero_megall(self):
        e, ki = self.fut(lambda: T.main(['--hely', 'BDB', 'H0001', '1:1', '1:1', '--allapot', 'munkafa']))
        self.assertEqual(e, 1, ki)
        self.assertIn('BUKÁS: a mérő hibával állt le', ki)
        feladat = {'helyek': [{'szotar': 'BDB', 'strong': st, 'hivek': []} for st in self.STRONGOK]}
        e, ki = self.fut(lambda: T.mero(T.REPO, feladat))      # a `--negy-szam` és a minta.py ezt hívja
        self.assertIsInstance(e, RuntimeError, ki)

    def test_ures_bemenet_megall(self):
        e, ki = self.szamozas(strongok=[])
        self.assertIsInstance(e, (RuntimeError, SystemExit), ki)
        self.assertNotIn('jelöletlen héber szám', ki)
        e, ki = self.fut(lambda: T.mero(T.REPO, {'helyek': []}))
        self.assertIsInstance(e, RuntimeError, ki)

    def test_kuszob_alatt_a_hibak_szama_a_szam_mellett(self):
        e, ki = self.szamozas(hibas=['H0001'])                 # 1/200
        self.assertIsNone(e, ki)
        self.assertIn('nem renderelhető szócikk: 1\n', ki)
        e, ki = self.szamozas(hibas=self.STRONGOK[:3])         # 3/200 > 1%
        self.assertIsInstance(e, (RuntimeError, SystemExit), ki)


@contextlib.contextmanager
def mock_attr(obj, nev, ertek):
    from unittest import mock
    with mock.patch.object(obj, nev, ertek):
        yield


if __name__ == '__main__':
    unittest.main(argv=[a for a in sys.argv if a != '--vegig'])
