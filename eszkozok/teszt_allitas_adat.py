#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
teszt_allitas_adat.py -- az állítás–adat kapu (`eszkozok/ellenorzes/allitas_adat.py`, E38) három, a lappal közös
szabályának (DT-F241dmp) és az új lap mért számainak (DT-F241dmv 6.) tesztjei, a repó adatán. Mindegyiknél a helyes lapszám egyezik, a hamis ELTÉR.

A) a döntésnapló `kereszthiv.jelolt_kimarad` szerinti sorai nem számítanak (ISTENTISZT-001);
B) a 4.13 szócsaládszáma csak a motívum szavaiból áll (ISTENTISZT-001);
C) a melléklet tagonkénti összevetése a `JSir` és a `Sir` könyvalakot azonosnak veszi (HAMART-001);
D) az 1.2 és 1.3 számai, a melléklet Összesen-sora és szakaszösszege, a 4.13 „helye közül” mondata.

Futtatás: python eszkozok/teszt_allitas_adat.py
"""
import collections
import os
import sys
import unittest

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ITT)
sys.path.insert(0, os.path.join(ITT, 'ellenorzes'))
import allitas_adat as A  # noqa: E402

_ADAT = {}


def adat(mid):
    if mid not in _ADAT:
        _ADAT[mid] = A.Adat(mid)
    return _ADAT[mid]


def allapotok(szoveg, mid, fajl='lap'):
    return {(e.azonosito, e.lapon): e.allapot for e in A.meres_szoveg(szoveg, adat(mid), fajl)}


class ElvetettUtalas(unittest.TestCase):
    MID = 'ISTENTISZT-001'

    def _szuretlen(self):
        a = adat(self.MID)
        return a.LG.dontesi_ut_adat(a.m, a.sorai)

    def _elvetett(self):
        return [r for r in adat(self.MID).LG.jeloltek_sorok()
                if r['id'] == self.MID and 'elvetett_utalas=' in '\t'.join(str(v) for v in r.values())]

    def test_az_elvetett_sorok_nem_szamitanak(self):
        n = len(self._elvetett())
        self.assertGreater(n, 0)
        regi = self._szuretlen()
        self.assertEqual(adat(self.MID).ertek('egyen'), regi['egyen'] - n)
        self.assertEqual(adat(self.MID).ertek('osszes'), regi['osszes'] - n)

    def test_a_generator_tara_visszaall(self):
        elotte = len(self._szuretlen()['egyen_ok'])
        a = A.Adat(self.MID)
        a.ertek('egyen')
        a.ertek('k_osszes')
        a.ertek('mell_osszes')
        self.assertEqual(len(self._szuretlen()['egyen_ok']), elotte)

    def test_helyes_egyezik_hamis_elter(self):
        jo = adat(self.MID).ertek('osszes')
        minta = '**Megvizsgált versek összesen** | **%d** |'
        self.assertEqual(allapotok(minta % jo, self.MID), {('DONTES_OSSZES', jo): A.EGYEZIK})
        for hamis in (jo + 1, self._szuretlen()['osszes']):
            self.assertEqual(allapotok(minta % hamis, self.MID), {('DONTES_OSSZES', hamis): A.ELTER})


class MotivumSzocsalad(unittest.TestCase):
    MID = 'ISTENTISZT-001'
    MONDAT = 'A motívum %d igehelyén a Károli %d különböző magyar szót használ (szócsaládonként).'

    def test_a_negy_szo(self):
        a = adat(self.MID)
        # kézzel ellenőrzött érték: a motívum 20 sorának `karoli_szo` mezőjéből
        self.assertEqual(a.ertek('k13_szo_csalad'), 4)
        self.assertEqual({x[0] for x in a._motivum_csaladok()}, {'hív', 'segítségül', 'név', 'kiált'})

    def test_helyes_egyezik_hamis_elter(self):
        a = adat(self.MID)
        jo, n = a.ertek('k13_szo_csalad'), a.ertek('k13_n')
        mind = len(a.SZK.szocsalad(a.SZK.karoli_megfelelok(a.sorai)))
        self.assertGreater(jo, 0)
        self.assertLess(jo, mind)
        self.assertEqual(allapotok(self.MONDAT % (n, jo), self.MID)[('K13_UJ', jo)], A.EGYEZIK)
        for hamis in (jo + 1, mind):
            self.assertEqual(allapotok(self.MONDAT % (n, hamis), self.MID)[('K13_UJ', hamis)], A.ELTER)


class MellekletKonyvalak(unittest.TestCase):
    MID = 'HAMART-001'

    OK_NEV = 'fizikai pusztítás, nem erkölcsi megromlás'

    def _siralmak_csoport(self):
        # az egyenkénti `Sir 2:8`: az adat `Sir` alakot hordoz, a lap `JSir`-t ír
        versek = list(adat(self.MID)._melleklet()['egyen'].get(self.OK_NEV, []))
        self.assertIn('Sir 2:8', versek, 'a teszt tárgya eltűnt: nincs egyenkénti Sir 2:8')
        return 'Egyenként', self.OK_NEV, versek

    def _melleklet(self, cim, ok, versek):
        konyvek = collections.OrderedDict()
        for v in versek:
            k, hely = v.rsplit(' ', 1)
            konyvek.setdefault('JSir' if k == 'Sir' else k, []).append(hely)
        sorok = ['## %s' % cim, '### %s — %d vers' % (ok, len(versek))]
        sorok += ['- **%s** (%d): %s' % (k, len(h), ', '.join(h)) for k, h in konyvek.items()]
        return '\n'.join(sorok)

    def test_jsir_es_sir_ugyanaz_a_vers(self):
        szoveg = self._melleklet(*self._siralmak_csoport())
        self.assertIn('**JSir**', szoveg)
        e = A.meres_szoveg(szoveg, adat(self.MID), 'melleklet')
        self.assertEqual({x.allapot for x in e}, {A.EGYEZIK}, e)

    def test_hamis_vers_elter(self):
        cim, ok, versek = self._siralmak_csoport()
        i = next(i for i, v in enumerate(versek) if v.startswith(('Sir ', 'JSir ')))
        versek[i] = 'JSir 99:99'
        e = A.meres_szoveg(self._melleklet(cim, ok, versek), adat(self.MID), 'melleklet')
        self.assertEqual([(x.azonosito, x.lapon) for x in e if x.allapot == A.ELTER], [('MELL_LISTA_TAG', 1)])


def elteresek(szoveg, mid, fajl='lap'):
    return [(x.azonosito, x.lapon, x.adatban) for x in A.meres_szoveg(szoveg, adat(mid), fajl) if x.allapot != A.EGYEZIK]


class UjLapSzamai(unittest.TestCase):
    """DT-F241dmv 6.: minden mért számra a helyes lapszám egyezik, a rontott ELTÉR."""

    MID = 'ISTENTISZT-001'

    def _ok(self, fajta):
        d = adat(self.MID)._dontesi()
        csoport, egyen = d['csoport_ok'], d['egyen_ok']
        if fajta == 'vegyes':
            return next(k for k in csoport if k in egyen)
        if fajta == 'csoport':
            return next(k for k in csoport if k not in egyen)
        return next(k for k in egyen if k not in csoport)

    def _sor(self, ok, fej):
        return '<details><summary><strong>%s</strong> — %s</summary></details>' % (ok, fej)

    def _egyezik_majd_elter(self, minta, jok, mid=None):
        mid = mid or self.MID
        e = A.meres_szoveg(minta % tuple(jok), adat(mid))
        self.assertEqual(len(e), len(jok), e)
        self.assertEqual({x.allapot for x in e}, {A.EGYEZIK}, e)
        for i in range(len(jok)):
            rossz = list(jok)
            rossz[i] += 1
            hibas = elteresek(minta % tuple(rossz), mid)
            self.assertIn((rossz[i], jok[i]), [(x[1], x[2]) for x in hibas], 'a %d. szám: %r' % (i + 1, hibas))

    def test_ok_sor_csoportos(self):
        ok = self._ok('csoport')
        self._egyezik_majd_elter(self._sor(ok, '%d vers, csoportosan kizárva'), [adat(self.MID).ertek(('csoport_ok', ok))])

    def test_ok_sor_egyenkenti(self):
        ok = self._ok('egyen')
        self._egyezik_majd_elter(self._sor(ok, '%d vers, egyenként elbírálva'), [adat(self.MID).ertek(('egyen_ok', ok))])

    def test_ok_sor_vegyes(self):
        ok = self._ok('vegyes')
        cs, eg = adat(self.MID).ertek(('csoport_ok', ok)), adat(self.MID).ertek(('egyen_ok', ok))
        self._egyezik_majd_elter(self._sor(ok, '%d vers (ebből csoportosan %d, egyenként %d)'), [cs + eg, cs, eg])

    def test_motivumhoz_tartozik(self):
        a = adat(self.MID)
        self.assertEqual(a.ertek('tobbvers'), 0)
        jo = '| **A motívumhoz tartozik** | **%d** | %d igehely, mindegyik egyetlen vers. |'
        e = A.meres_szoveg(jo % (a.ertek('bent'), a.ertek('hely')), a)
        self.assertEqual([x.allapot for x in e], [A.EGYEZIK] * 3, e)
        self.assertTrue(elteresek(jo % (a.ertek('bent') + 1, a.ertek('hely')), self.MID))
        self.assertTrue(elteresek(jo % (a.ertek('bent'), a.ertek('hely') + 1), self.MID))
        h = adat('HAMART-001')
        self.assertGreater(h.ertek('tobbvers'), 1)
        self._egyezik_majd_elter('| **A motívumhoz tartozik** | **%d** | %d igehely; közülük %d több verset fog át. |',
                                 [h.ertek('bent'), h.ertek('hely'), h.ertek('tobbvers')], mid='HAMART-001')
        self.assertTrue(elteresek('| **A motívumhoz tartozik** | **%d** | %d igehely, mindegyik egyetlen vers. |'
                                  % (h.ertek('bent'), h.ertek('hely')), 'HAMART-001'))

    def test_forras_osszesen(self):
        self._egyezik_majd_elter('| **Összesen, minden vers egyszer számolva** | **%d** |',
                                 [adat(self.MID).ertek('osszes')])

    def test_k13_helye_kozul(self):
        a = adat('HAMART-001')
        # beírt érték: a két szám a lapgen függvényéből jön, a visszaesését csak ez fogja (DT-F241dmv 5.)
        self.assertEqual((a.ertek('hely'), a.ertek('k13_hely'), a.ertek('k13_szo_csalad')), (49, 48, 22))
        self._egyezik_majd_elter(
            'A motívum %d helye közül %d helyen áll a motívum szavának Károli-megfelelője; ezeken a Károli %d '
            'különböző magyar szót használ (szócsaládonként).',
            [a.ertek('hely'), a.ertek('k13_hely'), a.ertek('k13_szo_csalad')], mid='HAMART-001')

    # -- melléklet --------------------------------------------------------------
    def _melleklet(self):
        a = adat(self.MID)
        d = a._melleklet()
        sorok = ['**Összesen:** %d közös ok alapján kizárt + %d egyenként elutasított = %d vers.'
                 % (a.ertek('csoport'), a.ertek('egyen'), a.ertek('kizart_osszes'))]
        szakaszok = []
        for tipus, cim in (('csoport', 'Csoportosan'), ('egyen', 'Egyenként')):
            sorok.append('## %s kizárt versek, okonként' % cim)
            for ok, versek in d[tipus].items():
                konyvek = collections.OrderedDict()
                for v in versek:
                    k, hely = v.rsplit(' ', 1)
                    konyvek.setdefault(k, []).append(hely)
                blokk = ['### %s — %d vers' % (ok, len(versek))]
                blokk += ['- **%s** (%d): %s' % (k, len(h), ', '.join(h)) for k, h in konyvek.items()]
                szakaszok.append(blokk)
                sorok += blokk
        return '\n'.join(sorok), szakaszok

    def _ossz_elter(self, szoveg):
        return [x for x in elteresek(szoveg, self.MID, 'melleklet') if x[0] == 'MELL_SZAKASZ_OSSZ']

    def test_melleklet_ep(self):
        szoveg, _ = self._melleklet()
        self.assertEqual(elteresek(szoveg, self.MID, 'melleklet'), [])

    def test_melleklet_osszesen_sor(self):
        a = adat(self.MID)
        szoveg, _ = self._melleklet()
        for i, kulcs in enumerate(('csoport', 'egyen', 'kizart_osszes')):
            jo = a.ertek(kulcs)
            fej, _u, maradek = szoveg.partition('\n')
            reszek = fej.split(str(jo))
            self.assertEqual(len(reszek), 2, fej)
            rontott = str(jo + 1).join(reszek) + '\n' + maradek
            self.assertIn(('MELL_OSSZESEN', jo + 1, jo), elteresek(rontott, self.MID, 'melleklet'), i)

    def test_torolt_szakasz(self):
        szoveg, szakaszok = self._melleklet()
        self.assertTrue(self._ossz_elter(szoveg.replace('\n' + '\n'.join(szakaszok[0]), '')))

    def test_kiuritett_szakasz(self):
        szoveg, szakaszok = self._melleklet()
        self.assertTrue(self._ossz_elter(szoveg.replace('\n'.join(szakaszok[0]), szakaszok[0][0])))

    def test_kitalalt_szakasz_a_vegen(self):
        szoveg, _ = self._melleklet()
        vege = '\n## A teljesség-mérés forrássorai\n### kitalált ok — 1 vers\n- **Jób** (1): 3:8'
        self.assertTrue(self._ossz_elter(szoveg + vege))


if __name__ == '__main__':
    unittest.main()
