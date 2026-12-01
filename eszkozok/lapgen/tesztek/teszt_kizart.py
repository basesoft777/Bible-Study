"""A „3. Kizárt és vizsgált helyek” szakasz (S9a).

A HAMART-001 mai lapjával való egyezést (az engedélysorokkal) a regresszió méri; itt független számlálással: a
táblák sorai pontosan a döntésnapló elutasított és nyitva maradt előfordulás-jelöltjei, forráscsoportonként a
forrás-mező szerint (a teszt maga olvassa a táblát, `split('\t')`); a szakasz kapuja a modellen megáll, ha a számok
nem egyeznek; a „Negatív kritérium” bekezdés helyett utalás áll a lap eleji meghatározásra (DT872); a döntésnapló
belső szövege (az összesítő sor eleje, a szerkesztői döntés idézete, a forrás-mező) nem kerül a látható lapra.
"""
import dataclasses
import datetime
import os
import unittest

import kozos
from kozos import MINTALAPOK
from lapgen import bemenet, fo
from lapgen.bemenet import vizsgalt as vizsgalt_be
from lapgen.bemenet.jegyzek import BemenetHiba
from lapgen.ertekek import JelolesFajta, VizsgaltCsoport, VizsgaltJegyzetFajta
from lapgen.megjelenites.md.iro import MEGJEGYZES
from lapgen.szamitas import kizart as SZ
from lapgen.szoveg import Fajta, MotivumId

import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

DATUM = datetime.date(2026, 11, 13)
_LAPOK = {}


def _lap(azonosito):
    if azonosito not in _LAPOK:
        _LAPOK[azonosito] = kozos.lap_keszit(azonosito, DATUM).nezetek['TUDOMANYOS']
    return _LAPOK[azonosito]


def _szakasz(azonosito):
    """A 3. szakasz sorai (látható szöveg és teljes szöveg párban)."""
    ki, bent = [], False
    for sor in _lap(azonosito):
        if sor.szoveg.startswith('## '):
            bent = sor.szoveg.startswith('## 3. ')
        if bent:
            lathato = ''.join(sor.szoveg[k:v] for k, v, f in sor.tartomanyok if f not in (MEGJEGYZES, Fajta.HORGONY))
            ki.append((lathato, sor.szoveg))
    return ki


def _jeloltek(azonosito):
    """A döntésnapló elutasított és nyitva maradt előfordulás-jelöltjei, a teszt saját olvasásával."""
    with open(os.path.join(kozos.GYOKER, 'adat', 'jeloltek.tsv'), encoding='utf-8') as f:
        sorok = [s.rstrip('\r\n') for s in f if s.strip() and not s.startswith('#')]
    fej = sorok[0].split('\t')
    return [r for r in (dict(zip(fej, s.split('\t'))) for s in sorok[1:])
            if r['id'] == azonosito and r['jelolt_tipus'] == 'elofordulas' and r['dontes'] in ('elutasítva', 'nyitva')]


def _csoport(forras):
    """A forráscsoport a forrás-mező elejéből (a teszt saját, egyszerű szabálya)."""
    fo_resz = forras.split(' | ')[0]
    if fo_resz.startswith(('TSK/Károli-KH', 'Károli-KH')):
        return VizsgaltCsoport.KAROLI
    if fo_resz.startswith('TSK'):
        return VizsgaltCsoport.TSK
    if fo_resz.startswith(('négyforrásos audit', 'tematikus:', 'napló:')):
        return VizsgaltCsoport.SZERKESZTOI
    return VizsgaltCsoport.KERESES


class _Korny:
    def __init__(self, azonosito):
        self.b, self.motivum, self.mod = bemenet.Bemenet(kozos.GYOKER), MotivumId(azonosito), fo.Mod.MUNKA


class Szamlalok(unittest.TestCase):
    def test_a_tablak_sorai_a_dontesnaplo_sorai_csoportonkent(self):
        """Forráscsoportonként a tábla döntésnapló-sorainak száma a teszt saját számlálása, mindkét mintalapon."""
        for azonosito in MINTALAPOK:
            modell = SZ.szamit(_Korny(azonosito))
            vart = {}
            for r in _jeloltek(azonosito):
                c = _csoport(r['forras_kereses'])
                vart[c] = vart.get(c, 0) + 1
            self.assertEqual({t.csoport: t.sorok_szama for t in modell.tablak}, vart, azonosito)
            self.assertEqual(modell.sorok_szama, len(_jeloltek(azonosito)), azonosito)

    def test_a_tablak_sorrendje_a_csoportok_rendje(self):
        for azonosito in MINTALAPOK:
            modell = SZ.szamit(_Korny(azonosito))
            rend = [t.csoport for t in modell.tablak]
            self.assertEqual(rend, [c for c in SZ.CSOPORT_REND if c in rend], azonosito)

    def test_kapu_a_modellen_megall(self):
        """A szakasz kapuja: az okok és a forráscsoportok versszám-összege a kizárt versek száma."""
        modell = SZ.kapu(SZ.szamit(_Korny('HAMART-001')))
        okok = list(modell.okok)
        okok[0] = dataclasses.replace(okok[0], versszam=okok[0].versszam + 1)
        with self.assertRaises(SZ.KapuHiba):
            SZ.kapu(dataclasses.replace(modell, okok=tuple(okok)))
        forrasok = list(modell.forrasok)
        forrasok[0] = (forrasok[0][0], forrasok[0][1] + 1)
        with self.assertRaises(SZ.KapuHiba):
            SZ.kapu(dataclasses.replace(modell, forrasok=tuple(forrasok)))

    def test_az_okok_tablaja_versszam_szerint(self):
        for azonosito in MINTALAPOK:
            modell = SZ.szamit(_Korny(azonosito))
            szamok = [o.versszam for o in modell.okok]
            self.assertEqual(szamok, sorted(szamok, reverse=True), azonosito)


class Jeloles(unittest.TestCase):
    def test_a_tsk_sornak_nincs_jegyzete(self):
        """A cellát ismétlő jegyzet nem áll (a régi `ismetlo_jegyzet`): a TSK-ajánlás és a csoportos sor jegyzet
        nélküli."""
        for azonosito in MINTALAPOK:
            for s in vizsgalt_be.vizsgalt_sorok(bemenet.Bemenet(kozos.GYOKER), MotivumId(azonosito)):
                if s.csoport is VizsgaltCsoport.TSK or s.jeloles.csoport_versszam is not None:
                    self.assertIsNone(s.jegyzet, s.igehely.kod)

    def test_a_negyforrasos_ellenorzes_jegyzete_a_naplo(self):
        sorok = vizsgalt_be.vizsgalt_sorok(bemenet.Bemenet(kozos.GYOKER), MotivumId('HAMART-001'))
        audit = [s for s in sorok if s.jeloles.fajta is JelolesFajta.AUDIT]
        self.assertTrue(audit)
        self.assertTrue(all(s.jegyzet.fajta is VizsgaltJegyzetFajta.NAPLO for s in audit))

    def test_ismeretlen_jeloles_bukas(self):
        """A le nem képezett jelölési forrás BemenetHiba: a lap nem találgat."""
        b = bemenet.Bemenet(kozos.GYOKER)
        with self.assertRaises(BemenetHiba):
            vizsgalt_be._jeloles(b, 'ismeretlen keresés X', 'ismeretlen keresés X', None, 'Ter 1:1')


    def test_a_megszoritas_kulcs_a_nevtablabol(self):
        """DT926: a szókeresés megszorítása kulcs (nem kézi szöveg), a névtábla `kereses_megszoritas` típusában
        ismert; ismeretlen megszorításnál BemenetHiba."""
        from lapgen.szoveg import Kulcs
        b = bemenet.Bemenet(kozos.GYOKER)
        sorok = vizsgalt_be.vizsgalt_sorok(b, MotivumId('HAMART-001'))
        megszoritott = [s for s in sorok if s.jegyzet is not None and s.jegyzet.megszoritas is not None]
        self.assertEqual(len(megszoritott), 9)
        self.assertTrue(all(isinstance(s.jegyzet.megszoritas, Kulcs) for s in megszoritott))
        with self.assertRaises(BemenetHiba):
            vizsgalt_be._jeloles(b, 'scan: H7843 Piél-alakok', 'scan: H7843 Piél-alakok', None, 'Ter 1:1')


class EgyVersesCsoport(unittest.TestCase):
    """Z13, O53 (az integrátor, 2026-12-01, a visszaesés-kapu 3. pontja): n=1-nél a „Miért” cella a nem-csoportos
    alak (nincs „kizárt 1 versből itt csak az első”), az önállóan álló „Indok” cella nagybetűvel kezdődik; n>1-nél
    a csoportos alak marad."""

    def _miert(self, j):
        from lapgen.megjelenites.md import kizart as md_kizart
        from lapgen.szoveg import kiiras
        b = bemenet.Bemenet(kozos.GYOKER)
        return kiiras(md_kizart.miert(bemenet.nyelv(b), j)).szoveg

    def _sorok(self):
        b = bemenet.Bemenet(kozos.GYOKER)
        return [s for azonosito in MINTALAPOK for s in vizsgalt_be.vizsgalt_sorok(b, MotivumId(azonosito))
                if s.jeloles.fajta is JelolesFajta.TELJESSEG and s.jeloles.csoport_versszam is not None]

    def test_miert_n1_es_n_tobb(self):
        sorok = self._sorok()
        egy = [s for s in sorok if s.jeloles.csoport_versszam == 1]
        tobb = [s for s in sorok if s.jeloles.csoport_versszam > 1]
        self.assertTrue(egy and tobb, (len(egy), len(tobb)))
        for s in egy:
            szoveg = self._miert(s.jeloles)
            self.assertNotIn('kizárt 1 versből', szoveg, s.igehely.kod)
            self.assertNotIn('csak az első', szoveg, s.igehely.kod)
        for s in tobb:
            self.assertIn('kizárt %d versből itt csak az első' % s.jeloles.csoport_versszam,
                          self._miert(s.jeloles), s.igehely.kod)

    def test_hamart_2moz_21_27_sora(self):
        """A HAMART egyverses csoportja (2Móz 21:27): nem-csoportos Miért, nagybetűs Indok."""
        sor = [l for l, _ in _szakasz('HAMART-001') if l.startswith('| 2Móz 21:27 |')]
        self.assertEqual(len(sor), 1, sor)
        cellak = [c.strip() for c in sor[0].strip('|').split('|')]
        self.assertEqual(cellak[1], 'Motívum szavainak teljes bibliai keresése')
        self.assertTrue(cellak[2][:1].isupper(), cellak[2][:40])

    def test_az_indok_cellak_nagybetuvel(self):
        """A 3. szakasz tábláiban egy „Indok” cella sem kezdődik kisbetűvel (mintalapok)."""
        for azonosito in MINTALAPOK:
            for l, _ in _szakasz(azonosito):
                if not l.startswith('| ') or l.startswith('|--') or l.startswith('| Igehely'):
                    continue
                cellak = [c.strip() for c in l.strip().strip('|').split('|')]
                if len(cellak) == 3 and cellak[2]:
                    eleje = cellak[2].lstrip('*_')
                    self.assertFalse(eleje[:1].islower(), (azonosito, l[:80]))


class Mondatkezdo(unittest.TestCase):
    def test_csak_az_elso_betu(self):
        from lapgen.szoveg import SablonSor, kiiras, mondatkezdo, sablon
        sor = SablonSor('x.proba', '*a szó* és {n} vers', 'n:szam')
        ki = kiiras(mondatkezdo(sablon(sor, n=3)))
        self.assertEqual(ki.szoveg, '*A szó* és 3 vers')
        sor2 = SablonSor('x.proba2', '3 vers, a szó', '-')
        self.assertEqual(kiiras(mondatkezdo(sablon(sor2))).szoveg, '3 vers, a szó')


class Lap(unittest.TestCase):
    def test_ism_a_3_szakasz_utal_nem_ismetel(self):
        """DT872: a „3. Kizárt és vizsgált helyek” szakasz végi „Negatív kritérium” bekezdése helyett utalás áll a
        lap eleji meghatározásra, a szakasz elején (az okok táblája előtt)."""
        for azonosito in MINTALAPOK:
            sorok = _szakasz(azonosito)
            self.assertFalse(any(l.startswith('**Negatív kritérium:**') for l, _t in sorok), azonosito)
            utalas = [i for i, (_l, t) in enumerate(sorok) if '](#mi-tartozik-ide)' in t]
            okok = [i for i, (l, _t) in enumerate(sorok) if l.startswith('**Az elutasítás okai:**')]
            self.assertEqual(len(utalas), 1, azonosito)
            self.assertLess(utalas[0], okok[0], azonosito)

    def test_a_kereszthivatkozasos_tabla_egyszer_all(self):
        """D15 (2): a kereszthivatkozásból vizsgált sorok táblája a 6. szakasz Minősítésében áll; a 3. szakaszban
        nincs TSK- vagy Károli-csoporttábla, helyette egy mondat hivatkozik a 6. szakaszra."""
        for azonosito in MINTALAPOK:
            sorok = _szakasz(azonosito)
            self.assertFalse([l for l, _t in sorok if l.startswith(('**TSK-ajánlás**', '**Károli-kereszthivatkozás**'))],
                             azonosito)
            hivatkozo = [t for l, t in sorok if l.startswith('A kereszthivatkozások alapján vizsgált ')]   # k3.kh_masutt
            self.assertEqual(len(hivatkozo), 1, azonosito)
            self.assertIn('](#6-kereszthivatkozások)', hivatkozo[0], azonosito)

    def test_nincs_belso_szoveg_a_lathato_lapon(self):
        """A döntésnapló belső jelölése nem kerül a látható szövegbe: az összesítő sor nyers eleje, a szerkesztői
        döntés munkaszereplője, a forrás-mező kulcsszavai."""
        # a „blokk-kizárás” szó egy HAMART-indoklás kézi szövegében áll (a mai lapon is, betűre): az S9 megfigyelése,
        # a 218a végi listában; ezért nincs a tiltottak között
        tiltott = ('Összesítő sor', 'felhasználó', 'blokk-sor', 'teljesség-mérés', 'scan', 'napló:', 'scope=', 'forras=',
                   'DT564', 'Gépi keresés', 'Kutatói felvetés')
        for azonosito in MINTALAPOK:
            for lathato, _teljes in _szakasz(azonosito):
                for szo in tiltott:
                    self.assertNotIn(szo, lathato, '%s: %s' % (azonosito, lathato[:120]))

    def test_a_jegyzetek_a_tabla_alatt_szamozva(self):
        """A jegyzet a tábla alá kerül, a szakaszon belül folyamatos számmal; minden hivatkozott szám alatta áll."""
        for azonosito in MINTALAPOK:
            hivatkozott, fej = set(), []
            for _l, teljes in _szakasz(azonosito):
                for resz in teljes.split('<sup class="lj"><a href="#j-3-')[1:]:
                    hivatkozott.add(int(resz.split('"')[0]))
                if teljes.startswith('- <span class="lj-szam" id="j-3-'):
                    fej.append(int(teljes.split('id="j-3-')[1].split('"')[0]))
            self.assertEqual(fej, list(range(1, len(fej) + 1)), azonosito)
            self.assertEqual(hivatkozott, set(fej), azonosito)


if __name__ == '__main__':
    unittest.main(verbosity=1)
