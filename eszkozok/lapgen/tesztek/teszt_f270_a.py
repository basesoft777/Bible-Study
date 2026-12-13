"""F270, A csoport (2. szakasz, 4.6/4.7 görög rész): HF35–HF37 (tulajdonnévi homográf a társlistán), HF38 (a sém hamis
családmondata), HF39 (a görög rész zárómondata), A-4 (a `_van_par` ugyanazon a családszabályon).

Futtatás: python eszkozok/lapgen/tesztek/futtat.py f270_a
"""
import sys
import unittest
from types import SimpleNamespace

import kozos  # noqa: F401  (az útvonalat állítja be)
from lapgen import bemenet
from lapgen.megjelenites.md import lxx as MD
from lapgen.megjelenites.md import szocikkek as MDSZ
from lapgen.szamitas import lxx as LX
from lapgen.szamitas import szocikkek as SZ
from lapgen.szamitas.szocikkek import Nyelv
from lapgen.szamitas import szotari_sece as SE
from lapgen.szoveg import MotivumId, Strong, kiiras

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')


def _szoveg(lathato):
    return kiiras(lathato).szoveg


class A1_TulajdonnevHomograf(unittest.TestCase):
    """HF35–HF37: a B36 Strong-számai az LXX_OS homográf-hibáját hordozzák (G2591 καρπός, G4720 στάχυς, G4195 πόντος);
    a társlista ezeket úgy írja, mint az 5. szakasz: lemma és kiejtés, Strong és szólap nélkül."""

    @classmethod
    def setUpClass(cls):
        cls.b = bemenet.Bemenet(kozos.GYOKER)
        cls.f = SZ.forrasok(cls.b, MotivumId('HAMART-001'))
        cls.ny = bemenet.nyelv(cls.b)

    def test_ismert_rossz_a_tulajdonnevi_homograf(self):
        for kod, lemma in (('G2591', 'καρπός'), ('G4720', 'στάχυς'), ('G4195', 'πόντος')):
            szo, tulajdonnevi = LX.tars_szo(self.f, Strong(kod))
            self.assertTrue(tulajdonnevi, kod)
            self.assertEqual(kiiras(szo.alak).szoveg, lemma)
            self.assertIsNotNone(szo.kiejtes)   # a gépi kiejtés: az 5. szakasz `_gorog_kiejtes`-e
            self.assertEqual(szo.strong.kod, kod)

    def test_ismert_jo_valtozatlan(self):
        for kod in ('G1093', 'G0012'):
            szo, tulajdonnevi = LX.tars_szo(self.f, Strong(kod))
            self.assertFalse(tulajdonnevi, kod)
            self.assertEqual(szo, self.f.szo(Strong(kod)))

    def test_a_megjelenito_strong_es_szolap_nelkul_irja(self):
        elem = LX._tars_elem_f(self.f, Strong('G2591'), 9)
        szoveg = _szoveg(MD._tars_elem(self.ny, elem))
        self.assertIn('καρπός', szoveg)
        self.assertNotIn('G2591', szoveg)
        self.assertNotIn('/szo/', szoveg)
        self.assertIn('9 vers', szoveg)

    def test_a_jo_elem_strong_hivatkozassal_marad(self):
        elem = LX._tars_elem_f(self.f, Strong('G1093'), 200)
        szoveg = _szoveg(MD._tars_elem(self.ny, elem))
        self.assertIn('/szo/G1093', szoveg)

    def test_valodi_tarslista_nem_tartalmaz_tulajdonnevi_strongot(self):
        # HAMART: a אֲדָמָה (H0127) listáján a G2591, a קוֹץ (H6975) listáján a G4720 áll; mindkettő lemma/kiejtés
        m = LX.osszevetes(self.f)
        for h, g in (('H0127', 'G2591'), ('H6975', 'G4720')):
            hid = LX.hid(self.f, m, (Strong(h),), True, self.f.tarsulas())
            elemek = {e.szo.strong.kod: e for e in hid.tarslistak[0].tarsak}
            self.assertTrue(elemek[g].tulajdonnevi, g)
            self.assertIsNone(elemek[g].glossza)
        elemek = {e.szo.strong.kod: e for e in LX.hid(self.f, m, (Strong('H0127'),), True,
                                                       self.f.tarsulas()).tarslistak[0].tarsak}
        self.assertFalse(elemek['G1093'].tulajdonnevi)

    def test_attekintes_ugyanazt_a_segedet_hasznalja(self):
        sor = SZ._attekintes(self.f, (Strong('H0127'), Strong('G1093')))[0]
        self.assertEqual(sor.tars, LX.tars_szo(self.f, sor.tars.strong)[0])


def _szamolo(megfelelok, csaladok):
    """Egy `_Szamolo` kézi megfelelő- és szócsalád-táblával: `megfelelok` {szó: [görög szavak]}, `csaladok` a
    szócsaládba tartozó (a, b) párok (mindkét irányban)."""
    sz = object.__new__(SE._Szamolo)
    sz.megfelelo_strongok = lambda strong: megfelelok.get(strong, [])
    sz.csalad = lambda a, b: (a, b) in csaladok or (b, a) in csaladok
    return sz


class A2_CsaladiMegfelelok(unittest.TestCase):
    """HF38: a csak szócsaládon át illeszkedő görög szó nem a szóé, ha a többi szó közvetlen megfelelője."""
    SEM, KARA, KALEO, EPIKALEO = Strong('H8034'), Strong('H7121'), Strong('G2564'), Strong('G1941')

    def _sz(self):
        return _szamolo({self.SEM: [self.KALEO], self.KARA: [self.EPIKALEO]}, {(self.KALEO, self.EPIKALEO)})

    def test_ismert_rossz_a_kozvetlen_megfelelo_kiesik(self):
        # a sém megfelelője a καλέω, ennek családja az ἐπικαλέω, ez viszont a kárá közvetlen megfelelője
        sz = self._sz()
        self.assertEqual(sz.csaladi_megfelelok(self.SEM, [self.SEM, self.KARA], [self.EPIKALEO]), {})

    def test_ismert_jo_a_csalad_marad_masik_szo_kozvetlen_megfeleloje_nelkul(self):
        sz = self._sz()
        self.assertEqual(sz.csaladi_megfelelok(self.SEM, [self.SEM], [self.EPIKALEO]), {self.KALEO: [self.EPIKALEO]})

    def test_a_masik_tag_marad_ha_csak_az_egyik_esik_ki(self):
        harmadik = Strong('G9999')
        sz = _szamolo({self.SEM: [self.KALEO], self.KARA: [self.EPIKALEO]},
                      {(self.KALEO, self.EPIKALEO), (self.KALEO, harmadik)})
        self.assertEqual(sz.csaladi_megfelelok(self.SEM, [self.SEM, self.KARA], [self.EPIKALEO, harmadik]),
                         {self.KALEO: [harmadik]})

    def test_a_megfelelok_koze_az_elso_amelynek_marad_tagja(self):
        masik_e = Strong('G7777')
        sz = _szamolo({self.SEM: [self.KALEO, masik_e], self.KARA: [self.EPIKALEO]},
                      {(self.KALEO, self.EPIKALEO), (masik_e, Strong('G8888'))})
        ki = sz.csaladi_megfelelok(self.SEM, [self.SEM, self.KARA], [self.EPIKALEO, Strong('G8888')])
        self.assertEqual(list(ki), [masik_e])

    def test_valodi_istentiszt_a_sem_nem_kap_csaladmondatot(self):
        f = SZ.forrasok(bemenet.Bemenet(kozos.GYOKER), MotivumId('ISTENTISZT-001'))
        szavak = sorted({st for s in f.sorok for st in s.strongok}, key=lambda st: st.kod)
        heber = tuple(s for s in szavak if s.heber)
        se = SE.szamit(f, True, heber, szavak)
        self.assertEqual(se.csaladok, ())
        self.assertEqual([[x.strong.kod for x in p.szavak] for p in se.pontosak], [['H7121']])
        self.assertEqual(se.maradek, SE.Maradek.TOBBI)   # a sémnek nincs kapcsolata: a zárómondat igaz

    def test_valodi_hamart_az_arar_csaladmondata_valtozatlan(self):
        f = SZ.forrasok(bemenet.Bemenet(kozos.GYOKER), MotivumId('HAMART-001'))
        szavak = sorted({st for s in f.sorok for st in s.strongok}, key=lambda st: st.kod)
        heber = tuple(s for s in szavak if s.heber)
        se = SE.szamit(f, True, heber, szavak)
        self.assertEqual([cs.szo.strong.kod for cs in se.csaladok], ['H0779'])
        self.assertEqual([t.szo.strong.kod for t in se.csaladok[0].tagok], ['G1944', 'G2671'])
        self.assertEqual(se.csaladok[0].megfelelo.szo.strong.kod, 'G2672')


class A3_GorogCsaladmondat(unittest.TestCase):
    """HF39: a görög rész a héber rész családjait használja; a zárómondat csak a kapcsolat nélküli szavakra marad."""
    SEM, KARA, KALEO, EPIKALEO = A2_CsaladiMegfelelok.SEM, A2_CsaladiMegfelelok.KARA, A2_CsaladiMegfelelok.KALEO, \
        A2_CsaladiMegfelelok.EPIKALEO

    @classmethod
    def setUpClass(cls):
        cls.b = bemenet.Bemenet(kozos.GYOKER)
        cls.f = SZ.forrasok(cls.b, MotivumId('HAMART-001'))
        cls.szavak = sorted({st for s in cls.f.sorok for st in s.strongok}, key=lambda st: st.kod)
        cls.gorog = tuple(s for s in cls.szavak if not s.heber)

    def test_heber_csaladok_a_kozos_szamitas(self):
        sz = _szamolo({self.SEM: [self.KALEO], self.KARA: [self.EPIKALEO]}, {(self.KALEO, self.EPIKALEO)})
        # a sém családja kiesik (HF38), a kárá-nak közvetlen megfelelője van: nincs családja
        self.assertEqual(sz.heber_csaladok([self.SEM, self.KARA], [self.EPIKALEO]), {})
        sz = _szamolo({self.SEM: [self.KALEO]}, {(self.KALEO, self.EPIKALEO)})
        self.assertEqual(sz.heber_csaladok([self.SEM], [self.EPIKALEO]), {self.SEM: (self.KALEO, [self.EPIKALEO])})

    def test_hamart_a_gorog_resz_az_arar_csaladjat_kapja(self):
        se = SE.szamit(self.f, False, self.gorog, self.szavak)
        self.assertEqual([cs.szo.strong.kod for cs in se.csaladok], ['H0779'])
        cs = se.csaladok[0]
        self.assertEqual(cs.megfelelo.szo.strong.kod, 'G2672')
        self.assertEqual([t.szo.strong.kod for t in cs.tagok], ['G1944', 'G2671'])
        self.assertIn('1Móz 3:14', [h.kod for h in cs.helyek])   # a héber szó ószövetségi helyei
        self.assertTrue(all(not self.f.konyvek.ujszovetsegi(h.konyv) for h in cs.helyek))

    def test_hamart_a_zaromondat_csak_a_tobbire_marad(self):
        se = SE.szamit(self.f, False, self.gorog, self.szavak)
        self.assertIs(se.maradek, SE.Maradek.TOBBI)   # a φθορά (G5356) kapcsolat nélkül
        # a családtagok beszámítanak a `van`-ba: csak a családtagokra és a pontos párokra szűkítve nincs maradék
        szukitett = tuple(s for s in self.gorog if s.kod != 'G5356')
        self.assertIs(SE.szamit(self.f, False, szukitett, self.szavak).maradek, SE.Maradek.NINCS)

    def test_a_heber_resz_valtozatlan(self):
        heber = tuple(s for s in self.szavak if s.heber)
        se = SE.szamit(self.f, True, heber, self.szavak)
        self.assertEqual([cs.szo.strong.kod for cs in se.csaladok], ['H0779'])
        self.assertIn('Gal 3:13-14', [h.kod for h in se.csaladok[0].helyek])   # a héber szónál az újszövetségi helyek

    def test_teremt_es_istentiszt_gorog_resze_nem_valtozik(self):
        for kod in ('TEREMT-001', 'ISTENTISZT-001'):
            f = SZ.forrasok(self.b, MotivumId(kod))
            szavak = sorted({st for s in f.sorok for st in s.strongok}, key=lambda st: st.kod)
            se = SE.szamit(f, False, tuple(s for s in szavak if not s.heber), szavak)
            self.assertEqual(se.csaladok, (), kod)
            self.assertIs(se.maradek, SE.Maradek.NINCS, kod)

    def test_a_megjelenito_a_gorog_mondatot_a_pontos_utan_irja(self):
        se = SE.szamit(self.f, False, self.gorog, self.szavak)
        szoveg = _szoveg(MDSZ._sece_bevezeto(bemenet.nyelv(self.b), SimpleNamespace(nyelv=Nyelv.GOROG, sece=se)))
        mondat = szoveg[szoveg.index('(epikataratosz)'):]
        self.assertIn('(epikataratosz) és a ', mondat)   # a névelős felsorolás: „Az … és a …”
        self.assertIn('(katara) a ', mondat)
        self.assertIn('(kataraomai) szócsaládjából való', mondat)
        self.assertIn('héberül az ', mondat)
        self.assertIn('(árar) felel meg', mondat)
        self.assertIn('1Móz 3:14', mondat)
        self.assertLess(szoveg.index('diaftheiró'), szoveg.index('szócsaládjából való'))   # a pontos mondat után
        self.assertLess(szoveg.index('szócsaládjából való'), szoveg.index('A többi szó szótári görög megfelelője'))   # a zárómondat előtt (DT-F241x, M6)


class A4_VanPar(unittest.TestCase):
    """A-4: a `_van_par` a közös családszabályon (HF38): a sém párja a kárá közvetlen megfelelőjén át nem a sémé."""
    SEM, KARA, KALEO, EPIKALEO = A2_CsaladiMegfelelok.SEM, A2_CsaladiMegfelelok.KARA, A2_CsaladiMegfelelok.KALEO, \
        A2_CsaladiMegfelelok.EPIKALEO

    def _szamito(self, megfelelok, csaladok, heberek):
        sz = object.__new__(LX._Szamito)
        sz.sece = _szamolo(megfelelok, csaladok)
        sz.gorog = (self.EPIKALEO,)
        sz.heberek = tuple(heberek)
        return sz

    def test_ismert_rossz_a_sem_nem_kap_part_a_kara_megfeleloje_miatt(self):
        sz = self._szamito({self.SEM: [self.KALEO], self.KARA: [self.EPIKALEO]}, {(self.KALEO, self.EPIKALEO)},
                           (self.SEM, self.KARA))
        self.assertFalse(sz._van_par(self.SEM))
        self.assertTrue(sz._van_par(self.KARA))   # a közvetlen megfelelő

    def test_ismert_jo_a_csaladi_par_marad_masik_szo_kozvetlen_megfeleloje_nelkul(self):
        sz = self._szamito({self.SEM: [self.KALEO]}, {(self.KALEO, self.EPIKALEO)}, (self.SEM,))
        self.assertTrue(sz._van_par(self.SEM))

    def test_valodi_istentiszt_a_par_csak_a_kara(self):
        f = SZ.forrasok(bemenet.Bemenet(kozos.GYOKER), MotivumId('ISTENTISZT-001'))
        self.assertEqual([h.kod for h in LX._Szamito(f).par], ['H7121'])

    def test_valodi_hamart_es_teremt_par_valtozatlan(self):
        b = bemenet.Bemenet(kozos.GYOKER)
        for kod, par in (('HAMART-001', ['H0779', 'H7843']), ('TEREMT-001', ['H8415'])):
            self.assertEqual([h.kod for h in LX._Szamito(SZ.forrasok(b, MotivumId(kod))).par], par, kod)


if __name__ == '__main__':
    unittest.main()
