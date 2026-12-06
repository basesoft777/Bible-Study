"""F270, E csoport: a kész lapot néző kapuk a 2. szakasz fajtáihoz (HOMOGRAF_SZOLAP, CSALAD_PONTOS, ZARO_CSALAD,
MARK_MOTIVUMVERS, KAROLI_KERESES, EREDET_GYOK, IRAS_NELKUL) és a BDB_PELDA_CIMKE kiterjesztése a 4.2-es kártya olvasói
soraira. Fajtánként egy ismerten rossz és egy ismerten jó sor (a valódi lapok rövid részletei, kézzel épített nyommal).

Futtatás: python eszkozok/lapgen/tesztek/futtat.py f270_e
"""
import sys
import unittest
from collections import namedtuple

import kozos  # noqa: F401  (az útvonalat állítja be)
from lapgen import hibafajta
from lapgen.szoveg import Fajta

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

Sor = namedtuple('Sor', 'szoveg tartomanyok nyom')
Hivas = namedtuple('Hivas', 'kulcs fajta ertekek')
KONYVEK = ('1Móz', '2Móz', 'Ézs', 'Zsolt', '1Kir', 'Jób', 'Jel')


def _h(kulcs, fajta='sablon', **ertekek):
    return Hivas(kulcs, fajta, tuple((n, 'lathato', v, '') for n, v in ertekek.items()))


def _sor(szoveg, *hivasok):
    """Sor nyommal: minden hívás (resz, Hivas) a `resz` következő előfordulásának helyén (a külső hívás előbb)."""
    nyom, kezdet = [], {}
    for resz, hivas in hivasok:
        k = szoveg.index(resz, kezdet.get(resz, 0))
        kezdet[resz] = k + 1
        nyom.append((k, k + len(resz), hivas, None))
    return Sor(szoveg, ((0, len(szoveg), Fajta.SABLON),), tuple(nyom))


def _t(fajta, sorok, **hivo):
    return [t for t in hibafajta.talalatok(sorok, None, KONYVEK, None, None, None, **hivo) if t.fajta == fajta]


class E_Szerkezet(unittest.TestCase):
    def test_huszonketto_fajta(self):
        self.assertEqual(len(hibafajta.FAJTAK), 22)
        self.assertEqual([f[0] for f in hibafajta.FAJTAK[15:]],
                         ['HOMOGRAF_SZOLAP', 'CSALAD_PONTOS', 'ZARO_CSALAD', 'MARK_MOTIVUMVERS', 'KAROLI_KERESES',
                          'EREDET_GYOK', 'IRAS_NELKUL'])


class E1_HomografSzolap(unittest.TestCase):
    ROSSZ = '- Πόντος ([Pontosz](/szo/G4195)<sup class="strong">G4195</sup>) tenger'
    JO = 'ἄβυσσος ([abüsszosz](/szo/G0012)<sup class="strong">G0012</sup>)'

    def test_rossz(self):
        t = _t('HOMOGRAF_SZOLAP', [_sor(self.ROSSZ)], homograf=frozenset({'G4195', 'G2591', 'G4720'}))
        self.assertEqual(len(t), 1)
        self.assertIn('G4195', t[0].reszlet)

    def test_jo(self):
        self.assertEqual(_t('HOMOGRAF_SZOLAP', [_sor(self.JO)], homograf=frozenset({'G4195'})), [])

    def test_hivo_nelkul_nincs_talalat(self):
        self.assertEqual(_t('HOMOGRAF_SZOLAP', [_sor(self.ROSSZ)]), [])

    def test_valodi_halmaz(self):
        import lapgen_gyors_proba as gyors
        h = gyors.homograf_be()
        for kod in ('G4195', 'G2591', 'G4720'):
            self.assertIn(kod, h)
        for kod in ('G1093', 'G0012'):
            self.assertNotIn(kod, h)


def _p7_heber(csalad_tagok, pontos_megfelelo):
    csalad = ('A שֵׁם (sém) a szótár szerint görögül καλέω (kaleó) ’hívni’; ennek szócsaládjából %s áll.' % csalad_tagok)
    pontos = 'A קָרָא (kárá) ilyen: görögül %s.' % pontos_megfelelo
    szoveg = csalad + ' ' + pontos
    return _sor(szoveg,
                (csalad, _h('s4.p7.csalad', szo='A שֵׁם (sém)', megfelelo='καλέω (kaleó) ’hívni’', tagok=csalad_tagok,
                            helyek='ApCsel 2:21')),
                (pontos, _h('s4.p7.pontos.heber.egy', szavak='A קָרָא (kárá)', megfelelok=pontos_megfelelo,
                            helyek='ApCsel 2:21')))


class E2_CsaladPontos(unittest.TestCase):
    def test_rossz(self):
        t = _t('CSALAD_PONTOS', [_p7_heber('az ἐπικαλέω (epikaleó) ’hívni (segítségül)/nevezni’', 'ἐπικαλέω (epikaleó)')])
        self.assertEqual(len(t), 1)
        self.assertIn('ἐπικαλέω', t[0].reszlet)

    def test_jo(self):
        self.assertEqual(_t('CSALAD_PONTOS', [_p7_heber('az ἐπικατάρατος (epikataratosz) és a κατάρα (katara)',
                                                         'διαφθείρω (diaftheiró)')]), [])


def _p7_gorog(zaro_szoveg, csalad_gorog=''):
    bev = 'Az Újszövetség görög szavai a görög Bibliában héber szavakat fordítanak.'
    pontos = 'A διαφθείρω (diaftheiró) ilyen: héberül a שָׁחַת (sáchat) felel meg neki.'
    hivasok = [(bev, _h('s4.p7.bevezeto.gorog')),
               (pontos, _h('s4.p7.pontos.gorog.egy', szavak='A διαφθείρω (diaftheiró)', megfelelok='a שָׁחַת (sáchat)',
                           helyek='1Móz 6:11')),
               (zaro_szoveg[0], _h(zaro_szoveg[1]))]
    szoveg = ' '.join([bev, pontos, zaro_szoveg[0]] + ([csalad_gorog] if csalad_gorog else []))
    if csalad_gorog:
        hivasok.append((csalad_gorog, _h('s4.p7.csalad.gorog', tagok=csalad_gorog)))
    return _sor(szoveg, *hivasok)


class E3_ZaroCsalad(unittest.TestCase):
    HEBER = _p7_heber('az ἐπικατάρατος (epikataratosz) ’átkozott’ és a κατάρα (katara) ’átok’', 'ἐπικατάρατος (x)')
    ZARO = ('A többi szónál a szótár nem ad ilyen kapcsolatot.', 's4.p7.zaro.tobbi')

    def test_rossz_a_csalad_gorog_tagja_hianyzik(self):
        t = _t('ZARO_CSALAD', [self.HEBER, _p7_gorog(self.ZARO)])
        self.assertEqual(len(t), 1)
        self.assertIn('κατάρα', t[0].reszlet)
        self.assertIn('ἐπικατάρατος', t[0].reszlet)

    def test_jo_a_csalad_gorog_mondata_megnevezi(self):
        sor = _p7_gorog(self.ZARO, 'Az ἐπικατάρατος (epikataratosz) és a κατάρα (katara) a אָרַר (árar) családja.')
        self.assertEqual(_t('ZARO_CSALAD', [self.HEBER, sor]), [])

    def test_zaro_nelkul_nincs_talalat(self):
        gorog = _sor('Az Újszövetség görög szavai.', ('Az Újszövetség görög szavai.', _h('s4.p7.bevezeto.gorog')))
        self.assertEqual(_t('ZARO_CSALAD', [self.HEBER, gorog]), [])


class E4_MarkMotivumvers(unittest.TestCase):
    MOTIVUM = frozenset({'Jób 41:32', '1Móz 4:26'})

    @staticmethod
    def _sor(vers):
        szoveg = '<mark class="motivumhely" title="a motívum helye: %s">%s</mark>' % (vers, vers)
        nyit = '<mark class="motivumhely" title="a motívum helye: %s">' % vers
        return _sor(szoveg, (nyit, _h('s4.p2.jel.mark', vers=vers)))

    def test_rossz(self):
        t = _t('MARK_MOTIVUMVERS', [self._sor('1Móz 26:35')], motivum_versek=self.MOTIVUM)
        self.assertEqual(len(t), 1)
        self.assertIn('1Móz 26:35', t[0].reszlet)

    def test_jo(self):
        self.assertEqual(_t('MARK_MOTIVUMVERS', [self._sor('Jób 41:32')], motivum_versek=self.MOTIVUM), [])

    def test_hivo_nelkul_nincs_talalat(self):
        self.assertEqual(_t('MARK_MOTIVUMVERS', [self._sor('1Móz 26:35')]), [])


def _kov(*elemek):
    """Egy 4.14 sor a (szöveg, kulcs, értékek) elemekkel."""
    szoveg = ' '.join(r for r, _k, _v in elemek)
    return _sor(szoveg, *[(r, _h(k, **v)) for r, k, v in elemek])


JO_KOV = [('a „hív” 257 verset ad, ebből 14 a motívum helye', 's4.p14.kov.elem',
           dict(kulcsszo='a „hív”', talalat='257', motivum='14')),
          ('a „segítségül” 67 verset ad, ebből 18 a motívum helye', 's4.p14.kov.elem',
           dict(kulcsszo='a „segítségül”', talalat='67', motivum='18')),
          ('a „hív” és a „segítségül” együtt keresve 40 verset ad, ebből 14 a motívum helye', 's4.p14.kov.egyutt',
           dict(kulcsszavak='a „hív” és a „segítségül”', talalat='40', motivum='14'))]
SZAMLALO = {'hív': 257, 'segítségül': 67, ('hív', 'segítségül'): 40}


def _szamlalo(k):
    return SZAMLALO[k]


class E6_KaroliKereses(unittest.TestCase):
    def _kov(self, modosit=None, plusz=()):
        elemek = [list(e) for e in JO_KOV]
        if modosit:
            modosit(elemek)
        return [_kov(*[tuple(e) for e in elemek], *plusz)]

    def test_jo(self):
        self.assertEqual(_t('KAROLI_KERESES', self._kov(), karoli_talalat=_szamlalo), [])
        self.assertEqual(_t('KAROLI_KERESES', self._kov()), [])

    def test_rossz_ketszer_allo_kulcsszo(self):
        plusz = [('a „hív” 257 verset ad, ebből 14 a motívum helye', 's4.p14.kov.elem',
                  dict(kulcsszo='a „hív”', talalat='257', motivum='14'))]
        t = _t('KAROLI_KERESES', self._kov(plusz=plusz), karoli_talalat=_szamlalo)
        self.assertEqual(len(t), 1)
        self.assertIn('kétszer', t[0].reszlet)

    def test_rossz_a_szam_eltér_a_keresestol(self):
        def modosit(elemek):
            elemek[0][2] = dict(kulcsszo='a „hív”', talalat='35', motivum='14')
        t = _t('KAROLI_KERESES', self._kov(modosit), karoli_talalat=_szamlalo)
        # a 35-nél több „együtt” (40) is ellentmond: a számláló és az együtt-szabály is jelez
        self.assertEqual(len(t), 2)
        self.assertTrue(any('257' in x.reszlet for x in t))

    def test_rossz_a_motivum_tobb_a_talalatnal(self):
        def modosit(elemek):
            elemek[1][2] = dict(kulcsszo='a „segítségül”', talalat='67', motivum='70')
        t = _t('KAROLI_KERESES', self._kov(modosit), karoli_talalat=_szamlalo)
        self.assertEqual(len(t), 1)
        self.assertIn('motívum helye', t[0].reszlet)

    def test_rossz_az_egyutt_tobb_a_tagjainal(self):
        def modosit(elemek):
            elemek[2][2] = dict(kulcsszavak='a „hív” és a „segítségül”', talalat='90', motivum='14')
        t = _t('KAROLI_KERESES', self._kov(modosit))
        self.assertEqual(len(t), 1)
        self.assertIn('együtt', t[0].reszlet)

    def test_valodi_szamlalo(self):
        import lapgen_gyors_proba as gyors
        kereso = gyors.karoli_talalat_be()
        self.assertEqual((kereso('hív'), kereso(('hív', 'segítségül'))), (257, 40))


def _gyok_sorok(gyok_van, eredet_nincs):
    szo = 'שֵׁם (sém)'
    heber = '**%s** · alapjelentés: név%s' % (szo, ' · gyök (√): ismeretlen' if gyok_van else '')
    hivasok = [(heber, _h('s4.p8.heber.sor', szo=szo, reszek='x'))]
    if gyok_van:
        hivasok.append(('gyök (√): ismeretlen', _h('s4.p8.heber.gyok', gyok='ismeretlen')))
    nincs = 'A BDB-ben nincs adat a gyökéről.'
    eredet = '**%s** · eredete: Strong szerint: שׂוּם · %s' % (szo, nincs if eredet_nincs else 'A BDB szerint a gyöke: ismeretlen')
    hivasok2 = [(eredet, _h('s4.p8.eredet.sor', szo=szo, reszek='x'))]
    hivasok2.append((nincs, _h('s4.p8.eredet.bdb_gyok.nincs')) if eredet_nincs
                    else ('A BDB szerint a gyöke: ismeretlen', _h('s4.p8.eredet.bdb_gyok', tartalom='ismeretlen')))
    return [_sor(heber, *hivasok), _sor(eredet, *hivasok2)]


class E7_EredetGyok(unittest.TestCase):
    def test_rossz(self):
        t = _t('EREDET_GYOK', _gyok_sorok(True, True))
        self.assertEqual(len(t), 1)
        self.assertEqual(t[0].sor, 2)

    def test_jo_az_eredetsor_is_megnevezi_a_gyokot(self):
        self.assertEqual(_t('EREDET_GYOK', _gyok_sorok(True, False)), [])

    def test_jo_nincs_gyoksor(self):
        self.assertEqual(_t('EREDET_GYOK', _gyok_sorok(False, True)), [])


class E8_IrasNelkul(unittest.TestCase):
    SZO = 'קָרָא (kárá)'

    def _sorok(self, nyelv, szoto=False):
        p9 = _sor('**%s** · H7121 · 49 hely' % self.SZO,
                  ('**%s** · H7121 · 49 hely' % self.SZO, _h('s4.p9.sor.heber', szo=self.SZO, strong='H7121')))
        fej = _sor('| Szó | Rokon nyelv · szó (kiejtés) | Jelentés | Megjegyzés |')
        elv = _sor('|---|---|---|---|')
        if szoto:
            elso = '↳ szótő: %s' % self.SZO
            hiv = (elso, _h('s4.p8.rokon.to.cim', to=self.SZO))
        else:
            elso = '%s — hívni: megszólítani' % self.SZO
            hiv = (elso, _h('s4.p8.rokon.cim', szo=self.SZO, jelentes='hívni: megszólítani'))
        megj = 'A BDB az alakot írás nélkül adja'
        adat = _sor('| %s | %s | hangosan olvas | %s |' % (elso, nyelv, megj), hiv, (megj, _h('s4.p8.rokon.megj.iras')))
        return [p9, fej, elv, adat]

    IROTT = staticmethod(lambda strong, nyelv: (strong, nyelv) in {('H7121', 'arab')})

    def test_rossz_az_arab_sor(self):
        t = _t('IRAS_NELKUL', self._sorok('arab'), irott_alak=self.IROTT)
        self.assertEqual(len(t), 1)
        self.assertIn('H7121 arab', t[0].reszlet)

    def test_jo_ahol_a_gyorsitotarban_sincs_alak(self):
        self.assertEqual(_t('IRAS_NELKUL', self._sorok('etióp'), irott_alak=self.IROTT), [])

    def test_hivo_nelkul_nincs_talalat(self):
        self.assertEqual(_t('IRAS_NELKUL', self._sorok('arab')), [])

    def test_szoto_sor_a_hivo_szo_strong_parjaval(self):
        # a szótő a 4.9-ben nem áll: a hívó adja a Strong-számot (itt a 4.9 pár nélkül, csak `strong_szohoz`)
        sorok = self._sorok('arab', szoto=True)[1:]
        self.assertEqual(_t('IRAS_NELKUL', sorok, irott_alak=self.IROTT), [])
        t = _t('IRAS_NELKUL', sorok, irott_alak=self.IROTT, strong_szohoz=lambda szo: 'H7121')
        self.assertEqual(len(t), 1)


class E5_BdbPeldaCimke(unittest.TestCase):
    ROSSZ_SZOVEG = '- 2\\. (mély) tenger, amely elborítja Tírust'
    JO_SZOVEG = '- **1.** a megművelt föld, amely táplál'

    def _kartya(self, szoveg, idezet, kulcs='idezet:B18', sorkulcs='s4.p2.olv.sor.szokoz'):
        return _sor(szoveg, (szoveg, _h(sorkulcs, jel='2\\.', glossza=idezet)),
                    (idezet, Hivas(kulcs, 'idezet', ())))

    def test_rossz_a_cimke_nelkuli_bdb_glossza(self):
        t = _t('BDB_PELDA_CIMKE', [self._kartya(self.ROSSZ_SZOVEG, '(mély) tenger, amely elborítja Tírust')])
        self.assertEqual(len(t), 1)
        self.assertIn('kártya glosszájában', t[0].reszlet)

    def test_jo_a_kezi_cimke_nem_idezet_b18(self):
        sor = self._kartya(self.JO_SZOVEG, 'a megművelt föld, amely táplál', kulcs='proza:cimke_hu')
        self.assertEqual(_t('BDB_PELDA_CIMKE', [sor]), [])

    def test_jo_a_mellekmondat_nelkuli_bdb_glossza(self):
        self.assertEqual(_t('BDB_PELDA_CIMKE', [self._kartya('- 3\\. az ősóceán, mélység', 'az ősóceán, mélység')]), [])

    def test_a_cimke_agon_nincs_valtozas(self):
        sor = _sor('Jelentés: tenger, amely elborítja', ('Jelentés: tenger, amely elborítja', _h('e2.jelentes.cimke')),
                   ('tenger, amely elborítja', Hivas('idezet:B18', 'idezet', ())))
        t = _t('BDB_PELDA_CIMKE', [sor])
        self.assertEqual(len(t), 1)
        self.assertIn('címkében', t[0].reszlet)


if __name__ == '__main__':
    unittest.main()
