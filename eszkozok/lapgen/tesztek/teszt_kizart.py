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
import re
import unicodedata
import unittest

import kozos
from kozos import MINTALAPOK
from lapgen import bemenet, fo, konfig
from lapgen.bemenet import vizsgalt as vizsgalt_be
from lapgen.bemenet.jegyzek import BemenetHiba
from lapgen.bemenet import dontes as dontes_be
from lapgen.bemenet import kereszthiv as kh_be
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
            if r['id'] == azonosito and r['jelolt_tipus'] == 'elofordulas' and r['dontes'] in ('elutasítva', 'nyitva')
            and ' | elvetett_utalas=' not in r['forras_kereses']]   # a lapról kimaradó sor (F241-KI23.26)


def _csoport(forras, igehely=None, b=None):
    """A forráscsoport a forrás-mező elejéből (a teszt saját, egyszerű szabálya). A Károli-jelölésű sort a közös
    kereszthivatkozás-tábla sorolja be (F241-KI23.26): Károli, ha a megerősített szint igazolja, különben TSK."""
    fo_resz = forras.split(' | ')[0]
    if fo_resz.startswith(('TSK/Károli-KH', 'Károli-KH')):
        if b is None:
            return VizsgaltCsoport.KAROLI
        forrasvers = kh_be._ajanlas(fo_resz.split('; napló')[0], bemenet.b63_konyvek(b)).forrasok[0]
        return VizsgaltCsoport.KAROLI if kh_be.karoli_igazolja(b, forrasvers, dontes_be.tartomany_versei(igehely)) \
            else VizsgaltCsoport.TSK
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
            korny = _Korny(azonosito)
            modell = SZ.szamit(korny)
            vart = {}
            for r in _jeloltek(azonosito):
                c = _csoport(r['forras_kereses'], r['igehely'], korny.b)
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

    def test_az_atlag_az_1_3_megvizsgalt_szamabol(self):
        """KI-ATLAG (F241-KI16.6, H4/I5): az „átlagosan N vizsgált vers” a 1.3 tábla „Megvizsgált versek összesen”
        számából (a bent maradt versekkel) számol, ugyanabból a mezőből; nem a kizárt versek összegéből."""
        from types import SimpleNamespace
        from lapgen.megjelenites.md import kizart as md_kizart
        from lapgen.szamitas import vizsgalat
        from lapgen.szoveg import kiiras
        ny = bemenet.nyelv(bemenet.Bemenet(kozos.GYOKER))
        keret = SimpleNamespace(rend=SimpleNamespace(sorszam=lambda _azon: 1))
        for azonosito in MINTALAPOK:
            korny = _Korny(azonosito)
            modell, v = SZ.szamit(korny), vizsgalat.szamit(korny)
            self.assertEqual(modell.vizsgalt, v.osszes, azonosito)
            self.assertGreater(v.bent, 0, azonosito)
            szoveg = kiiras(md_kizart.olvasoi(ny, modell, keret)).szoveg
            x = round(v.osszes / modell.helyek)
            if x > konfig.KIZART_ATLAG_HATAR:
                self.assertIn('átlagosan %d vizsgált vers' % x, szoveg, azonosito)
            kizartbol = round((modell.egyen + modell.csoport + modell.nyitva) / modell.helyek)
            if kizartbol != x:
                self.assertNotIn('átlagosan %d vizsgált vers' % kizartbol, szoveg, azonosito)

    def test_az_okok_tablaja_versszam_szerint(self):
        for azonosito in MINTALAPOK:
            modell = SZ.szamit(_Korny(azonosito))
            szamok = [o.versszam for o in modell.okok]
            self.assertEqual(szamok, sorted(szamok, reverse=True), azonosito)

    def test_okpelda_kononi_rendben_a_negy_mintalapon(self):
        """A csoportos sor látható helye egyik próbalapnál sem írhatja felül az okpéldák saját igehelyének sorrendjét."""
        from lapgen.bemenet.konyvek import b63_konyvek
        from lapgen.szoveg import kiiras
        for azonosito in (*MINTALAPOK, 'ANTROP-001'):
            korny = _Korny(azonosito)
            modell = SZ.szamit(korny)
            konyvek = b63_konyvek(korny.b)
            for ok in modell.okok:
                self.assertEqual(ok.peldak, tuple(sorted(ok.peldak, key=konyvek.kanoni_kulcs)),
                                 '%s: %r' % (azonosito, ok.ok))
            if azonosito == 'ANTROP-001':
                cel = next(ok for ok in modell.okok
                           if kiiras(ok.ok).szoveg == 'csak az egyik szó vagy más szó áll a versben')
                self.assertEqual([h.kod for h in cel.peldak], ['1Kir 1:12', '1Kir 1:29'])


class AzonosIndok(unittest.TestCase):
    """F241-KI23.26 (4. folt): egy motívum két összesítő sora nem hordozhatja ugyanazt a fordítás-indokot (ugyanaz a
    fordított szó ugyanannak az eredeti szónak a fordítása; az egyes és a többes számú alak azonosnak számít): az ilyen
    sorok egy sorba vonandók, összeadott versszámmal. Csak a két mintalapra."""

    _INDOK_RX = re.compile(r'^Összesítő sor \d+ versre \([^)]*\): (?:Itt|Ezekben a versekben) (?:a|az) »([^«]+)« '
                           r'a (?:héber|görög) (\S+) \([^)]*\) fordítása')
    def _csoportok(self, azonosito):
        ki = {}
        for r in _jeloltek(azonosito):
            m = self._INDOK_RX.match(unicodedata.normalize('NFC', r['indoklas']))
            if not m:
                continue
            blokk = re.search(r'blokk=([^),\s]+)', r['forras_kereses'])
            kulcs = (azonosito, m.group(1).lower(), m.group(2))
            ki.setdefault(kulcs, []).append(blokk.group(1) if blokk else r['igehely'])
        return ki

    def test_egy_forditas_indok_egy_osszesito_sorban(self):
        for azonosito in MINTALAPOK:
            csoportok = self._csoportok(azonosito)
            if azonosito == 'HAMART-001':
                self.assertGreater(len(csoportok), 10, 'a minta nem talál fordítás-indokot')
            tobb = {k: tuple(sorted(v)) for k, v in csoportok.items() if len(v) > 1}
            self.assertEqual(tobb, {}, azonosito)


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


class RegiAgak(unittest.TestCase):
    """DT1028 (F241r): a régi `szerep_kizart.jeloles_oka` itt korábban le nem képezett ágai, értékenként egy
    mesterséges próbasorral (a forrás-mező alakja a mai `adat/jeloltek.tsv` sorainak mintája; a motívumközi, a
    `jelolt.py` és az általános `scope=` ágnak ma nincs sora). A forráscsoport a régi besorolóéval egyezik."""

    @classmethod
    def setUpClass(cls):
        from lapgen.bemenet.konyvek import b63_konyvek
        cls.b = bemenet.Bemenet(kozos.GYOKER)
        cls.konyvek = b63_konyvek(cls.b)

    def _j(self, forras):
        fo_ = vizsgalt_be._NAPLO_RX.split(forras.split(' | ')[0].strip())[0].strip()
        return vizsgalt_be._jeloles(self.b, fo_, forras, self.konyvek, 'Ter 1:1')

    def _regi_csoport(self, forras, csoport):
        import szerep_kizart as SZKZ
        regi = SZKZ.jeloles_oka(forras)[0]
        self.assertEqual(SZKZ.CSOPORTOK.index(regi), list(VizsgaltCsoport).index(csoport), forras)

    PROBASOROK = (
        # (forrás-mező, csoport, fajta)
        ('scan H8414; TSK 1Móz 1:2 (Votes=35) | scope=TAHOT-teljes | forras=x | ts=2026-01-01',
         VizsgaltCsoport.KERESES, JelolesFajta.SZO_TSK),
        ('motívumközi mérés: szomszédos vers a TEREMT-001-ben', VizsgaltCsoport.KERESES, JelolesFajta.MOTIVUMKOZI),
        ('F123 X.A Seol-scan, ±2 vers (2e. 4.): naplok/x.py — scope=TAHOT-teljes, horgony ±2 vers | forras=y | ts=z',
         VizsgaltCsoport.KERESES, JelolesFajta.KORNYEZET),
        ('TAHOT_kivonat.tsv visszakeresés (eszkozok/f3_2_betoltes.py), retroaktív F3.2 betöltés',
         VizsgaltCsoport.KERESES, JelolesFajta.VISSZAKERESES),
        ('BDB H3548 »chieftain« (web_search, nem repó-forrás); napló: x.md | scope=manual | forras=x.md | ts=z',
         VizsgaltCsoport.SZERKESZTOI, JelolesFajta.SZOTAR),
        ('study 1. pont táblázata (kontextuális sor)', VizsgaltCsoport.SZERKESZTOI, JelolesFajta.TANULMANY),
        ('döntési fájl 8. szakasz (migrálva F1.6-ban)', VizsgaltCsoport.SZERKESZTOI, JelolesFajta.TANULMANY),
        ('rokon (G4151|G4152) × (G5590|G5591) ±1 vers | scope=TAGNT-teljes | forras=y | ts=z',
         VizsgaltCsoport.KERESES, JelolesFajta.ROKON),
        ('jelolt.py 1Móz 7:1-24', VizsgaltCsoport.KERESES, JelolesFajta.SZAKASZ),
        ('uj_kereses X | scope=TAHOT-teljes | forras=y | ts=z', VizsgaltCsoport.KERESES, JelolesFajta.GEPI),
    )

    def test_minden_uj_ertek_probasora(self):
        lefedett = set()
        for forras, csoport, fajta in self.PROBASOROK:
            cs, j, g = self._j(forras)
            self.assertEqual((cs, j.fajta), (csoport, fajta), forras)
            if fajta is JelolesFajta.SZO_TSK:   # a szókeresés korpusz-jegyzete az aleseten is áll
                self.assertIs(g.fajta, VizsgaltJegyzetFajta.KERESES_KORPUSZ, forras)
            else:
                self.assertIsNone(g, forras)
            self._regi_csoport(forras, cs)
            lefedett.add(fajta)
        uj = {JelolesFajta.SZO_TSK, JelolesFajta.MOTIVUMKOZI, JelolesFajta.KORNYEZET, JelolesFajta.VISSZAKERESES,
              JelolesFajta.SZOTAR, JelolesFajta.TANULMANY, JelolesFajta.ROKON,
              JelolesFajta.SZAKASZ, JelolesFajta.GEPI}
        self.assertEqual(lefedett, uj)

    def test_a_parameterek(self):
        from lapgen.szoveg import Igehely, Strong
        _, j, _ = self._j(self.PROBASOROK[0][0])
        self.assertEqual(j.strongok, (Strong('H8414'),))
        self.assertEqual(j.ajanlas.forrasok, (Igehely('1Móz 1:2'),))
        _, j, _ = self._j(self.PROBASOROK[2][0])
        self.assertEqual((j.ablak, tuple(k.ertek for k in j.korpuszok)), (2, ('TAHOT',)))
        _, j, _ = self._j(self.PROBASOROK[3][0])
        self.assertEqual(tuple(k.ertek for k in j.korpuszok), ('TAHOT',))
        _, j, _ = self._j(self.PROBASOROK[4][0])
        self.assertEqual(j.strongok, (Strong('H3548'),))
        _, j, _ = self._j(self.PROBASOROK[7][0])
        self.assertEqual(j.szocsoportok, ((Strong('G4151'), Strong('G4152')), (Strong('G5590'), Strong('G5591'))))
        self.assertEqual(j.ablak, 1)
        _, j, _ = self._j(self.PROBASOROK[8][0])
        self.assertEqual(j.szakasz, Igehely('1Móz 7:1-24'))

    def test_a_tsk_aleset_a_szokeresesen_megy_tovabb(self):
        """A `scan …; TSK …` a szókeresés megszorítás- és korpusz-logikáján fut tovább: korpusz nélkül BemenetHiba
        (a TEREMT-002 mai sorai, az (5) pont)."""
        with self.assertRaisesRegex(BemenetHiba, 'korpusza nem állapítható meg'):
            self._j('scan H8414; TSK 1Móz 1:2 (Votes=35)')

    def test_hibas_alakok_bemenethiba(self):
        for forras in ('scan H8414; TSK/Károli-KH Zsolt 99:6 | scope=TAHOT-teljes',   # nem csak TSK-ajánlás
                       'scan H8414 TSK nélkül, hibás | scope=TAHOT-teljes',        # nincs `; TSK …` rész
                       'F123 X.A Seol-scan, ablak nélkül — scope=TAHOT-teljes',     # nincs ±n vers
                       'F123 X.A Seol-scan, ±2 vers, korpusz nélkül',               # nincs korpusz
                       'kivonat.tsv visszakeresés, korpusz nélkül',
                       'nevesített tanító: Kenneth Copeland (napló 0. pont); napló: x.md §1 | scope=manual | forras=x.md | ts=z',  # a tanítói ág nincs (DT-F241rc)
                       'rokon (G4151|G4152) × (G5590|G5591) | scope=TAGNT-teljes',  # nincs ±n vers
                       'rokon (G4151|G4152) ±1 vers | scope=TAGNT-teljes',          # egy szócsoport
                       'rokon (G4151) × (G5590) × (G2222) ±1 vers | scope=TAGNT-teljes',  # három szócsoport
                       'jelolt.py 1Móz 7',                                          # nem igehely
                       'ismeretlen | scope=manual | forras=y | ts=z'):
            with self.assertRaises(BemenetHiba, msg=forras):
                self._j(forras)

    def test_a_megjelenites_a_jovahagyott_mondatokkal(self):
        """A jóváhagyott mondatok (DT1028, a szerkesztő: „mehetnek”): a próbasor a bemenettől a cella szövegéig. A
        visszakeresésé a jóváhagyottból jött hiba javított mondata (az integrátor, F241r: a korpusz névelős olvasói
        neve kettőspont után áll, nem „a a … szövegében”); az ismeretlen jegyzetfajta nem esik csendben a
        napló-mondatra."""
        from types import SimpleNamespace
        from lapgen.bemenet import szavak as szavak_be
        from lapgen.megjelenites.md import kizart as md_kizart
        from lapgen.szoveg import MondatHiany, SablonHiba, Strong, kiiras
        ny = bemenet.nyelv(self.b)
        kiejtes = szavak_be.kiejtes(self.b)

        def szonevek(strongok):
            return tuple(SZ._szonev(kiejtes, st) for st in strongok)

        kapott = {}
        for forras, _c, fajta in self.PROBASOROK:
            m = SZ.jeloles_modell(self._j(forras)[1], szonevek)
            kapott.setdefault(fajta, kiiras(md_kizart.miert(ny, m)).szoveg)
        tohu = kiiras(ny.s('k3.szo', alak=SZ._szonev(kiejtes, Strong('H8414')).alak,
                            kiejtes=SZ._szonev(kiejtes, Strong('H8414')).kiejtes)).szoveg
        self.assertEqual(kapott[JelolesFajta.SZO_TSK], 'Szó keresése: %s; a Treasury of Scripture Knowledge '
                                                      'kereszthivatkozása is ide mutat' % tohu)
        self.assertEqual(kapott[JelolesFajta.MOTIVUMKOZI], 'Motívumközi mérés: szomszédos vers egy másik motívumban')
        self.assertEqual(kapott[JelolesFajta.KORNYEZET], 'Gépi keresés a szó környezetében (±2 vers, a STEPBible '
                                                         'héber szövege (TAHOT))')
        self.assertEqual(kapott[JelolesFajta.SZOTAR], 'Szótári felvetés (BDB)')
        self.assertEqual(kapott[JelolesFajta.TANULMANY], 'A tanulmány felvetése')
        self.assertRegex(kapott[JelolesFajta.ROKON], r'^Gépi szópár-keresés: [^/+]+/[^/+]+ \+ [^/+]+/[^/+]+ '
                                                     r'\(±1 vers\)$')
        self.assertEqual(kapott[JelolesFajta.SZAKASZ], 'Gépi jelöltkeresés az igeszakasz szavaiban: 1Móz 7:1-24')
        self.assertEqual(kapott[JelolesFajta.GEPI], 'Gépi keresés')
        self.assertEqual(kapott[JelolesFajta.VISSZAKERESES], 'Gépi visszakeresés: a STEPBible héber szövege (TAHOT)')
        # a mondat két szócsoportot nevez meg; háromnál kimondott hiány, nem csonka mondat
        with self.assertRaises(MondatHiany):
            md_kizart.miert(ny, SZ.Jeloles(fajta=JelolesFajta.ROKON, szocsoportok=((), (), ()), ablak=1))
        with self.assertRaisesRegex(SablonHiba, 'nincs sablonmondata'):
            md_kizart.jegyzet(ny, SimpleNamespace(fajta=SimpleNamespace(value='ismeretlen'), korpuszok=(),
                                                  szavak=()))


class KozosZaro(unittest.TestCase):
    """#75 (az integrátori átolvasás; döntésfájl 2026-12-05, a 8. gazdának): a közös záró mondat csak akkor kerül a
    táblák fölé, ha minden sor indoklása ezzel zárul; ha egy sorra nem igaz, a sorokon marad."""

    MONDAT = 'A kritérium szava nélkül a versek nem tartoznak a motívumba.'

    def _sor(self, szoveg):
        return type('V', (), {'lapra': (szoveg, 'B04', 'indoklas', None), 'indok': None})()

    def test_nem_minden_sorra_igaz_a_sorokon_marad(self):
        sorok = [self._sor('Más szó áll a versben. ' + self.MONDAT) for _ in range(4)]
        sorok.append(self._sor('A szó áll, de általános használatban, a genezisi szerkezet nélkül.'))
        mondat, ki = vizsgalt_be.kozos_zaro(None, sorok, 3, 8)
        self.assertIsNone(mondat)
        self.assertTrue(all(v.indok is None for v in ki))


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
        self.assertEqual(cellak[1], 'A motívum szavainak teljes bibliai keresése')
        # a tábla-oszlop ismétlésnél (DT-F241zze) a cellában csak a tábla alatti jegyzetek betűjele áll
        self.assertTrue(cellak[2][:1].isupper() or re.fullmatch(r'(?:\([a-z]+\) ?)+', cellak[2]), cellak[2][:40])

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
    def test_antrop_osszesito_ok_cellahoz_van_olvasoi_nev(self):
        """Az ANTROP összesítő kizárási címkéje megjelenik; a belső „összesítő sor” jelölés nem szivárog ki."""
        sorok = _szakasz('ANTROP-001')
        cellak = [lathato for lathato, _teljes in sorok
                  if 'Csak az egyik szó vagy más szó áll a versben' in lathato]
        self.assertTrue(cellak, 'az ANTROP-001 összesítő okcímkéje hiányzik a 3. szakaszból')
        self.assertTrue(all('összesítő sor' not in lathato for lathato in cellak))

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


class _SorMasolat:
    """Egy nem csoportos döntésnapló-sor a súly méréséhez: csak a `_suly` által olvasott mezők."""
    def __init__(self, versek):
        self.versek = versek
        self.igehely = None
        self.jeloles = type('J', (), {'csoport_versszam': None})()


class G4Mondatok(unittest.TestCase):
    """F284, G4 (HF57, HF61, HF81): a keresett szó és a SECE-sor a lap szóírásával áll (nem nyers Strong-kóddal);
    szótári alak híján a 3.1 kódja is névelővel áll (1. ellenőrzés 2., 3.)."""

    @classmethod
    def setUpClass(cls):
        from lapgen.bemenet import szavak as szavak_be
        cls.b = bemenet.Bemenet(kozos.GYOKER)
        cls.ny = bemenet.nyelv(cls.b)
        cls.kiejtes = szavak_be.kiejtes(cls.b)

    def _szavak(self, *kodok):
        from lapgen.szoveg import Strong
        return tuple(SZ._szonev(self.kiejtes, Strong(k)) for k in kodok)

    def _jegyzet(self, *kodok):
        from types import SimpleNamespace
        from lapgen.megjelenites.md import kizart as md_kizart
        from lapgen.szoveg import kiiras
        g = SimpleNamespace(fajta=VizsgaltJegyzetFajta.KERESES_KORPUSZ, szavak=self._szavak(*kodok),
                            korpuszok=(self.b.kulcs('B04', 'korpusz', 'TAGNT'),))
        return unicodedata.normalize('NFC', kiiras(md_kizart.jegyzet(self.ny, g)).szoveg)

    def test_a_3_1_egy_szo(self):
        self.assertEqual(self._jegyzet('G1941'),
                         'Forrás: keresés az ἐπικαλέω (epikaleó) szóra; a STEPBible görög szövege (TAGNT).')

    def test_a_3_1_tobb_szo(self):
        szoveg = self._jegyzet('G1941', 'G2704')
        self.assertEqual(szoveg, 'Forrás: keresés az ἐπικαλέω (epikaleó) és a καταφθείρω (kataftheiró) szóra; '
                                 'a STEPBible görög szövege (TAGNT).')

    def test_a_3_1_szotari_alak_nelkul_a_kod_nevelovel_all(self):
        self.assertEqual(self._jegyzet('G9999'), 'Forrás: keresés a G9999 szóra; a STEPBible görög szövege (TAGNT).')

    def test_a_3_2_a_sece_sor_gorog_es_heber(self):
        """F241 D19: a szólista neve az olvasói szövegben „Strong-féle bővített szólista” (`s4.p7.nincs_lista.*`)."""
        from lapgen.megjelenites.md.szocikkek import szo_iras
        from lapgen.szoveg import Strong, kiiras
        for kod, kulcs, vart in (
                ('G1944', 's4.p7.nincs_lista.gorog',
                 '**ἐπικατάρατος (epikataratosz)**<sup class="strong" title="G1944">G1944</sup> — *a forrás nem '
                 'tárgyalja* *(a Strong-féle bővített szólista nem ad hozzá héber megfelelőt)*'),
                ('H0423', 's4.p7.nincs_lista.heber',
                 '**אָלָה (álá)**<sup class="strong" title="H0423">H0423</sup> — *a forrás nem tárgyalja* '
                 '*(a Strong-féle bővített szólista nem ad hozzá görög megfelelőt)*')):
            szo = SZ._szonev(self.kiejtes, Strong(kod))
            szoveg = kiiras(self.ny.s(kulcs, szo=szo_iras(self.ny, szo), strong=szo.strong)).szoveg
            self.assertEqual(unicodedata.normalize('NFC', szoveg), unicodedata.normalize('NFC', vart))

    def test_a_3_2_szotari_alak_nelkuli_sece_sor_megall(self):
        """A szótári alak nélküli SECE-sor mondata a mintaívben nincs: a generátor KapuHibával megáll."""
        from types import SimpleNamespace
        from unittest import mock
        from lapgen.megjelenites.md import szocikkek as md_sz
        from lapgen.megjelenites.md.iro import Lapiro
        from lapgen.szamitas.vizsgalat import KapuHiba
        from lapgen.szoveg import Strong
        szo = SimpleNamespace(alak=None, kiejtes=None, strong=Strong('G9999'))
        resz = SimpleNamespace(nyelv=SimpleNamespace(value='gorog'),
                               sece=SimpleNamespace(tablak=(SimpleNamespace(sorok=None, szo=szo),)))
        with mock.patch.object(md_sz, '_sece_bevezeto', return_value=self.ny.s('jel.nincs')):
            with self.assertRaises(KapuHiba) as hiba:
                md_sz._masik_nyelv(Lapiro(), self.ny, 4, resz, None)
        self.assertIn('a mintaívben nincs', str(hiba.exception))
        self.assertIn('a szerkesztő elé megy', str(hiba.exception))


class MotivumVersSuly(unittest.TestCase):
    """F241-K25: a nem csoportos sor súlya a vizsgálat modellje szerint számol: a motívum versei nélkül, és egy vers
    egyszer (a Júd 1:19-20 elutasított sor a motívum Júd 1:19 versét nem számolhatja)."""

    def test_a_tartomany_sor_a_motivum_versen_kivul_szamit(self):
        sor = _SorMasolat(('Júd 1:19', 'Júd 1:20'))
        self.assertEqual(SZ._suly(sor, {}, frozenset({'Júd 1:19'}), set()), 1)

    def test_a_mar_szamolt_vers_nem_szamit_ujra(self):
        latott = set()
        self.assertEqual(SZ._suly(_SorMasolat(('Júd 1:19', 'Júd 1:20')), {}, frozenset(), latott), 2)
        self.assertEqual(SZ._suly(_SorMasolat(('Júd 1:20', 'Júd 1:21')), {}, frozenset(), latott), 1)

    def test_motivum_vers_nelkul_a_sor_versszama(self):
        self.assertEqual(SZ._suly(_SorMasolat(('Júd 1:3',)), {}, frozenset({'Júd 1:19'}), set()), 1)

    def test_az_antrop001_3_szakasz_kapuja_atmegy(self):
        """A bukás oka (a forrásösszeg 1730, a vizsgált versek 1729) megszűnt: a kapu nem dob."""
        modell = SZ.kapu(SZ.szamit(_Korny('ANTROP-001')))
        self.assertEqual(sum(n for _c, n in modell.forrasok), modell.egyen + modell.csoport + modell.nyitva)


if __name__ == '__main__':
    unittest.main(verbosity=1)
