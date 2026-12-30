"""F241-KI23.26, az újraolvasás utáni javítókör (DT-F241dnz): pontonként egy teszt.

A tesztek szakaszonként számolnak, egész lapot nem generálnak. Futtatás:
    python eszkozok/lapgen/tesztek/futtat.py f241_dnz
"""
import dataclasses
import re
import sys
import types
import unittest

import kozos  # noqa: F401  (az útvonalat állítja)
from teszt_f241_dnm import HAM, IST, b, modell, nfc, sor, szakasz
from lapgen import bemenet, fo
from lapgen.megjelenites.md import hatastortenet as md_hatas
from lapgen.megjelenites.md import keret as K
from lapgen.megjelenites.md.iro import Lapiro
from lapgen.szoveg import cim_horgony, proza

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')


def ny():
    return bemenet.nyelv(b())


class MellekletHorgony(unittest.TestCase):
    """2. pont: két azonos alcímnél a hivatkozás a rossz listára vitt."""

    def _cimek(self, lap):
        return [s.lstrip('#').strip() for s in szakasz(lap, 'kizarasok_melleklet') if s.startswith('#')]

    def test_minden_alcim_horgonya_egyedi_es_a_hivatkozasok_leteznek(self):
        for lap in (HAM, IST):
            horgonyok = [cim_horgony(_lathato(cim)).kod for cim in self._cimek(lap)]
            self.assertEqual(len(horgonyok), len(set(horgonyok)), lap)
            linkek = [m for s in szakasz(lap, 'dontesi_ut') for m in re.findall(r'_KIZARASOK\.md#([^")]+)', s)]
            self.assertGreater(len(linkek), 10)
            self.assertEqual([x for x in linkek if x not in horgonyok], [], lap)

    def test_az_utkozo_cim_mondja_ki_az_egyenkenti_elbiralast(self):
        cimek = [c for c in self._cimek(IST) if c.startswith('nem az Úr neve áll a név után')]
        self.assertEqual(cimek, ['nem az Úr neve áll a név után — 14 vers',
                                 'nem az Úr neve áll a név után — 14 vers, egyenként elbírálva'])
        s = sor(IST, 'dontesi_ut', '<details><summary><strong>nem az Úr neve áll a név után')
        self.assertEqual(re.findall(r'_KIZARASOK\.md#([^"]+)', s),
                         ['nem-az-úr-neve-áll-a-név-után--14-vers',
                          'nem-az-úr-neve-áll-a-név-után--14-vers-egyenként-elbírálva'])

    def test_a_nem_utkozo_cim_nem_valtozik(self):
        self.assertFalse([c for c in self._cimek(HAM) if 'egyenként elbírálva' in c])

        def ok(nev, n):
            return types.SimpleNamespace(ok=proza(b().kezi('B56', 'cimke', nev)), versszam=n)
        v = types.SimpleNamespace(csoport_okok=(ok('azonos', 3),))
        for o, csoportos, vart in ((ok('azonos', 3), True, 'azonos — 3 vers'), (ok('azonos', 4), False, 'azonos — 4 vers'),
                                   (ok('más', 3), False, 'más — 3 vers'),
                                   (ok('azonos', 3), False, 'azonos — 3 vers, egyenként elbírálva')):
            self.assertEqual(_ki(K.melleklet_ok_cim(ny(), o, None if csoportos else v)), vart)


def _ki(lathato):
    iro = Lapiro()
    iro.sor(lathato)
    return iro.kesz()[0].szoveg


def _lathato(cim):
    return proza(b().kezi('B56', 'cimke', cim))


class DontesiUt(unittest.TestCase):
    def test_a_kulon_keresett_csoport_szava_a_felsorolasban_all(self):
        s = sor(HAM, 'dontesi_ut', 'Külön szókeresés')
        self.assertIn(nfc('קָלַל'), s)
        m = modell(HAM, 'dontesi_ut')
        ki = {szo.strong.kod for szo in m.kulon_szavak + m.szavak}
        fedetlen = [(h.kod, len(versek), szo.kod) for h, versek, szo in m.vizsgalat.fedetlen if szo is not None]
        self.assertEqual(sum(n for _h, n, _s in fedetlen), 48)   # a H7043 csoportja (47 + a 2Móz 21:27)
        self.assertEqual({s for _h, _n, s in fedetlen} - ki, set())
        self.assertEqual(m.lxx_kulon, ())

    def test_a_septuaginta_kulon_keresese(self):
        m = modell(IST, 'dontesi_ut')
        self.assertEqual(len(m.lxx_kulon), 17)   # a 14 verses csoport és három egyenként elbírált vers
        self.assertTrue({'5Móz 12:5', '2Sám 20:1', '2Krón 28:15', 'Zsolt 75:2'} <= {h.kod for h in m.lxx_kulon})
        self.assertIn('17 vizsgált vers csak innen származik', sor(IST, 'dontesi_ut', 'A Septuaginta szövegében külön keresés'))
        self.assertFalse([s for s in szakasz(IST, 'dontesi_ut') if s.startswith('Külön szókeresés')])
        self.assertFalse([s for s in szakasz(HAM, 'dontesi_ut') if s.startswith('A Septuaginta szövegében')])


class Kizart(unittest.TestCase):
    def test_a_forrasok_szama_kimondja_mit_szamol(self):
        """A TSK az ISTENTISZT-001-en 29 kizárt verset ad, de négyet a Károli gyűjteménye is: ezek ott számítanak. A
        HAMART-001-en fordítva: a közös vers a TSK-nál áll. A mondat ezért csak azt állítja, ami mindkettőn igaz."""
        self.assertIn('kereszthivatkozásai 25 verset, a Károli-fordítás kereszthivatkozásai 20 verset',
                      sor(IST, 'kizart', 'A kizárt versek közül'))
        for lap in (HAM, IST):
            self.assertTrue(sor(lap, 'kizart', 'A kizárt versek közül').endswith(
                'hozott a vizsgálatba; a több forrásban is szereplő vers csak egynél számít.'))
            self.assertIn('; egy eset csak egy gyűjteménynél számít)', sor(lap, 'kizart', 'A kereszthivatkozások alapján'))

    def test_az_elnevezes_csoport_indoka_minden_tagra_all(self):
        s = next(x for x in szakasz(IST, 'kizart') if x.startswith('| 1Móz 2:19 |') and 'közös ok' in x)
        self.assertIn('de névadásként (például „nevét X-nek nevezte”), illetve egy név viseléseként, hirdetéseként vagy '
                      'emlegetéseként, nem az Úr nevének segítségül hívásaként', s)
        ok = next(o for o in modell(IST, 'dontesi_ut').vizsgalat.csoport_okok if _ki(o.ok).startswith('elnevezés'))
        self.assertEqual(ok.versszam, 114)
        self.assertTrue({'1Móz 48:16', 'Ruth 4:11', 'Ruth 4:14', 'Ézs 48:2'} <= {v.kod for v in ok.versek})

    def test_a_hamart_ujra_besorolt_versei(self):
        okok = {v.kod: _ki(o.ok) for o in modell(HAM, 'dontesi_ut').vizsgalat.egyen_okok for v in o.versek}
        for vers, eleje in (('Jób 22:15', 'csak tematikus párhuzam'), ('Jób 22:17', 'csak tematikus párhuzam'),
                            ('Jób 33:27', 'más szókapcsolat'), ('5Móz 9:26', 'közbenjárás'), ('5Móz 9:27', 'közbenjárás'),
                            ('1Pét 1:18', 'romlás más értelemben'), ('Jer 20:3', 'száműzetés-büntetés'),
                            ('Ez 7:2', 'a „vég” formulája, nem a lánc szava')):
            self.assertTrue(okok[vers].startswith(eleje), '%s: %s' % (vers, okok[vers]))
        v = modell(HAM, 'dontesi_ut').vizsgalat
        self.assertEqual((v.osszes, v.bent), (1886, 56))
        for lap in (HAM, IST):
            egesz = '\n'.join(szakasz(lap, 'kizarasok_melleklet') + szakasz(lap, 'kizart'))
            for regi in ('új láncelem nélkül', 'más kulcsszóval', 'elnevezésként áll együtt'):
                self.assertNotIn(regi, egesz)


class Hatastortenet(unittest.TestCase):
    ELTER, HIANY = 'hány versben tér el vagy hiányzik', 'hány versben hiányzik a Septuaginta szava; hogy'

    def _lab(self, o):
        keret = types.SimpleNamespace(rend=fo.szakaszrend(), ny=ny(), motivum=None, pontok={})
        iro = Lapiro()
        md_hatas._osz(iro, ny(), o, keret)
        return next(s.szoveg for s in iro.kesz() if s.szoveg.startswith('*Egy-egy mezőben'))

    def test_a_labjegyzet_csak_azt_igeri_amit_az_oszlop_kiir(self):
        self.assertIn(self.HIANY, sor(IST, 'hatastortenet', '*Egy-egy mezőben'))
        self.assertIn('azt az 5. szakasz mutatja, versenként egy szóval.', sor(IST, 'hatastortenet', '*Egy-egy mezőben'))
        self.assertNotIn(self.HIANY, sor(HAM, 'hatastortenet', '*Egy-egy mezőben'))
        o = next(getattr(modell(IST, 'hatastortenet'), f.name) for f in dataclasses.fields(modell(IST, 'hatastortenet'))
                 if hasattr(getattr(modell(IST, 'hatastortenet'), f.name), 'mind_elteres'))

        def mas(m):
            return m if m.lxx is None else dataclasses.replace(m, lxx=dataclasses.replace(m.lxx, mas=2))
        elter = dataclasses.replace(o, sorok=tuple(
            dataclasses.replace(s, mondatok=tuple(mas(m) for m in s.mondatok)) for s in o.sorok))
        self.assertIn(self.HIANY, self._lab(o))
        self.assertIn(self.ELTER, self._lab(elter))


class Tematikus(unittest.TestCase):
    def test_a_szoba_joheto_temak(self):
        for lap, n in ((HAM, 41), (IST, 11)):
            self.assertIn('a %d szóba jöhető téma közül' % n, sor(lap, 'szocikkek', '*Nave bibliai tárgymutatójából'))


if __name__ == '__main__':
    unittest.main()
