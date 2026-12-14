"""A kézi rések (S8b): a 4. szakasz „Miért fontos ez a lelet” rése, a 10. Értelmezés és a 11. Módszertan.

A HAMART-001 mai lapjával való bájt-egyezést a regresszió méri; itt a rés szerkezeti bontása (próza, üres sor, a kézi
forrássor helyén az olvasói forrássor a nevezett adatokkal, a belső sorok kimaradása), a vitatott pontok
szakirodalom-sora (hely, alak, a 12. szakasz száma a szakaszrendből: GK-10), és a kimondott hibák (ismeretlen jelölő,
meg nem nevezhető forrásfájl, pont nélküli szakirodalom-sor).
"""
import datetime
import sys
import unittest

import kozos
from lapgen import bemenet, fo, konfig, szakaszok
from lapgen.bemenet import motivum as motivum_be
from lapgen.bemenet import szakirodalom as szakirodalom_be
from lapgen.ertekek import ResElemFajta
from lapgen.megjelenites.md import resek as MD
from lapgen.megjelenites.md.iro import Lapiro
from lapgen.szamitas import resek as SZ
from lapgen.szoveg import MotivumId, kiiras, prov_szoveg

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

HAMART, ISTENTISZT = 'HAMART-001', 'ISTENTISZT-001'
_DATUM = datetime.date(2026, 11, 13)


class _Korny:
    def __init__(self, azonosito):
        self.b, self.motivum, self.mod = bemenet.Bemenet(kozos.GYOKER), MotivumId(azonosito), fo.Mod.MUNKA


def _keret(rend=None):
    b = bemenet.Bemenet(kozos.GYOKER)
    return fo.Keret(bemenet.nyelv(b), MotivumId(HAMART), rend or fo.szakaszrend(), 'ts=2026-11-13', fo.Mod.MUNKA, b)


def _fajtak(modell):
    return [e.fajta for e in modell.elemek]


class Bontas(unittest.TestCase):

    def test_a_kezi_forrassor_helyen_olvasoi_forrassor(self):
        """A kézi forrássor helyén az olvasói forrássor: a nevezett adatbemenetek az első előfordulás rendjében, ismétlés
        nélkül; a nyers sor megjegyzésben, változatlanul. A HAMART-001 három résében 1 + 2 + 3 forrássor."""
        vart = {SZ.szamit_miert_fontos: (1, [('B07', 'B55', 'B08')]),
                SZ.szamit_ertelmezes: (2, [('B08', 'B07'), ('B08',)]),
                SZ.szamit_modszertan: (3, [('B08', 'B09', 'B07', 'B55', 'B19', 'B21'), ('B09',), ('B08', 'B07')])}
        for szamit, (db, bemenetek) in vart.items():
            m = szamit(_Korny(HAMART))
            forrasok = [e for e in m.elemek if e.fajta is ResElemFajta.FORRAS]
            self.assertEqual(len(forrasok), db)
            self.assertEqual([tuple(f.kulcs.ertek for f in e.bemenetek) for e in forrasok], bemenetek)
            for e in forrasok:
                self.assertTrue(all(f.jegyzekbeli for f in e.bemenetek))
                self.assertTrue(prov_szoveg(e.eredeti).startswith('eredeti: *Proveniencia: '))

    def test_a_belso_sorok_kimaradnak(self):
        """Az `ADAT-NÉZET` (belső szint), az `ADAT-HIV` és az egysoros `【NAPLO】` sor nem kerül a lapra; az üres
        sorok sorozata egy üres sor; a rés nem kezdődik és nem végződik üres sorral."""
        for azonosito in kozos.MINTALAPOK:
            for szamit in (SZ.szamit_miert_fontos, SZ.szamit_ertelmezes, SZ.szamit_modszertan):
                m = szamit(_Korny(azonosito))
                f = _fajtak(m)
                self.assertNotEqual(f[0], ResElemFajta.URES)
                self.assertNotEqual(f[-1], ResElemFajta.URES)
                self.assertFalse(any(a is b is ResElemFajta.URES for a, b in zip(f, f[1:])), (azonosito, szamit))
                for e in m.elemek:
                    if e.fajta is ResElemFajta.PROZA:
                        szoveg = kiiras(e.proza).szoveg
                        self.assertNotIn('<!--', szoveg)
                        self.assertNotIn('【', szoveg)

    def test_a_generator_altal_nem_olvasott_fajl_nevtablabol(self):
        """A kézi forrássorban nevezett, a generátor által nem olvasott fájl (ISTENTISZT-001: a Vulgata) a névtábla
        `kezi_forrasfajl` sorából kap nevet."""
        m = SZ.szamit_ertelmezes(_Korny(ISTENTISZT))
        nem_jegyzek = [f.kulcs.ertek for e in m.elemek if e.fajta is ResElemFajta.FORRAS for f in e.bemenetek
                       if not f.jegyzekbeli]
        self.assertIn('konkordancia/Vulgata_Clementina.tsv', nem_jegyzek)

    def test_ismeretlen_fajl_bukas(self):
        """A jegyzékben nem álló és névtábla-sor nélküli fájl a kézi forrássorban BemenetHiba; a kódfájl (a lekérdezés
        szkriptje), az archívumfájl és a nem fájlnév érték nem forrás."""
        b = bemenet.Bemenet(kozos.GYOKER)
        ut = motivum_be._jegyzek_utvonalak(b)
        with self.assertRaises(bemenet.BemenetHiba):
            motivum_be._forrassor_bemenetei(b, 'scope=x | forras=adat/nincs_ilyen.tsv | ts=1', ut)
        self.assertEqual(motivum_be._forrassor_bemenetei(
            b, "scope=x | forras=split('\\t') | ts=1 · forras=naplok/a.py+archivum/b.md+TAHOT_kivonat.tsv | ts=2",
            ut), [(True, 'B08')])

    def test_nincs_nema_kihagyas(self):
        """A nem fájl `forras=` érték (glob, könyvtár, fájl nélküli szabad szöveg) BemenetHiba; a zárójeles megjegyzés
        (a beágyazott is) kiesik; a záró csillag nem tapad az utolsó fájlnévhez; a beolvasás módja nem fájl."""
        b = bemenet.Bemenet(kozos.GYOKER)
        ut = motivum_be._jegyzek_utvonalak(b)
        for rossz in ('scope=x | forras=konkordancia/LXX_OS/*.txt | ts=1', 'scope=x | forras=adat/karoli_strong | ts=1',
                      'scope=x | forras=egy szabad mondat | ts=1'):
            with self.assertRaises(bemenet.BemenetHiba, msg=rossz):
                motivum_be._forrassor_bemenetei(b, rossz, ut)
        self.assertEqual(motivum_be._forrassor_bemenetei(
            b, "scope=x | forras=TAHOT_kivonat.tsv (egy (beágyazott) megjegyzés; és több), a 4.2 pont | ts=1", ut),
            [(True, 'B08')])
        self.assertEqual(motivum_be._forrassor_bemenetei(b, "scope=x | forras=split('\t') | ts=1", ut), [])
        r = motivum_be.kezi_res(b, MotivumId(HAMART), SZ.RES_MIERT_FONTOS)
        self.assertTrue(any(s.eredeti is not None for s in r.sorok))

    def test_b47_rovid_lxx_utvonal(self):
        """B47 (a szerkesztő, 2026-12-04: „A generátor fogadja el”): a lekérdező rövid alakja (`LXX_OS/<fájl>`) ugyanaz a
        jegyzékbeli bemenet, mint a `konkordancia/LXX_OS/<fájl>`; a puszta könyvtár (`LXX_OS/`) továbbra is BemenetHiba."""
        b = bemenet.Bemenet(kozos.GYOKER)
        ut = motivum_be._jegyzek_utvonalak(b)
        teljes = motivum_be._forrassor_bemenetei(b, 'scope=x | forras=konkordancia/LXX_OS/Gen.tsv | ts=1', ut)
        self.assertEqual(teljes, [(True, 'B35')])
        self.assertEqual(motivum_be._forrassor_bemenetei(b, 'scope=x | forras=LXX_OS/Gen.tsv | ts=1', ut), teljes)
        self.assertEqual(motivum_be._forrassor_bemenetei(
            b, 'scope=x | forras=LXX_OS/Gen.tsv+konkordancia/LXX_OS/Ex.tsv | ts=1', ut), teljes)
        for rossz in ('scope=x | forras=LXX_OS/ | ts=1', 'scope=x | forras=LXX_OS | ts=1'):
            with self.assertRaises(bemenet.BemenetHiba, msg=rossz):
                motivum_be._forrassor_bemenetei(b, rossz, ut)

    def test_b47_lxx_glob_a_jegyzek_kulcsa(self):
        """A kiegészítés után a jegyzék glob-kulcsával betűre egyező érték (`LXX_OS/*.tsv`) fájl, a B35 bemenete; a puszta
        könyvtár és a jegyzékben nem álló glob (`LXX_OS/*.txt`) továbbra is BemenetHiba."""
        b = bemenet.Bemenet(kozos.GYOKER)
        ut = motivum_be._jegyzek_utvonalak(b)
        self.assertEqual(motivum_be._forrassor_bemenetei(b, 'scope=x | forras=LXX_OS/*.tsv | ts=1', ut), [(True, 'B35')])
        self.assertEqual(motivum_be._forrassor_bemenetei(
            b, 'scope=x | forras=TAHOT_kivonat.tsv+LXX_OS/*.tsv (naplok/F123_ALVIL2_lxx_hid.py) | ts=1', ut),
            [(True, 'B08'), (True, 'B35')])
        for rossz in ('scope=x | forras=LXX_OS/ | ts=1', 'scope=x | forras=LXX_OS/*.txt | ts=1',
                      'scope=x | forras=konkordancia/LXX_OS/*.txt | ts=1'):
            with self.assertRaises(bemenet.BemenetHiba, msg=rossz):
                motivum_be._forrassor_bemenetei(b, rossz, ut)

    def test_naplo_sor(self):
        self.assertTrue(motivum_be._naplo_sor('【NAPLO: egy 【belső】 megjegyzés】'))
        self.assertFalse(motivum_be._naplo_sor('【NAPLO: nyitva'))
        self.assertFalse(motivum_be._naplo_sor('【NAPLO: egy】 és utána szöveg'))


class Szakirodalom(unittest.TestCase):

    def test_a_vitatott_pont_bekezdese_utan(self):
        """A HAMART-001 három ellenőrzött szakirodalom-sora a pontja bekezdése után áll (üres sor, a sor, üres sor);
        a szerzős sor a 12. szakaszra a szakaszrend számával hivatkozik, a hiány-sor a lekérdezés dátumát mondja."""
        m = SZ.szamit_ertelmezes(_Korny(HAMART))
        f = _fajtak(m)
        helyek = [i for i, x in enumerate(f) if x is ResElemFajta.SZAKIRODALOM]
        self.assertEqual(len(helyek), 3)
        for i in helyek:
            self.assertIs(f[i - 1], ResElemFajta.URES)
            self.assertIs(f[i - 2], ResElemFajta.PROZA)
        iro = Lapiro()
        MD._torzs(iro, _keret(), m)
        sorok = [s.szoveg for s in iro.kesz() if s.szoveg.startswith('*Szakirodalom:*')]
        self.assertEqual(len(sorok), 3)
        self.assertTrue(any(s.endswith('(Carr, 2020; a teljes hivatkozás a 12. szakaszban.)') for s in sorok))
        # a hiány-sor alakja: `res.szakirodalom.hiany` (D34)
        self.assertTrue(any(s.endswith('*(A keresés az OpenAlex és a Crossref adatbázisában történt, 2026-11-11.)*')
                            for s in sorok))

    def test_a_12_szakasz_szama_a_szakaszrendbol(self):
        """GK-10: a szakaszrend változásával a szakirodalom-sor hivatkozása is változik (a 11. és a 12. szakasz
        cseréje után a hivatkozás a 11. szakaszra mutat)."""
        eredeti = szakaszok._rend

        def rovidebb():
            rend = list(eredeti())
            i = next(k for k, l in enumerate(rend) if l.azonosito == 'modszertan')
            j = next(k for k, l in enumerate(rend) if l.azonosito == 'idezes')
            rend[i], rend[j] = rend[j], rend[i]
            szam = 0
            for leiro in rend:
                leiro.sorszam = None
                if leiro.szamozott:
                    szam += 1
                    leiro.sorszam = szam
            return tuple(rend)
        szakaszok._rend = rovidebb
        try:
            rend = fo.szakaszrend()
        finally:
            szakaszok._rend = eredeti
        iro = Lapiro()
        MD._torzs(iro, _keret(rend), SZ.szamit_ertelmezes(_Korny(HAMART)))
        self.assertTrue(any('a teljes hivatkozás a 11. szakaszban.)' in s.szoveg for s in iro.kesz()))

    def test_nevelo_a_szakaszszam_elott(self):
        """A szakaszszám előtti névelő a számhoz igazodik („az 5. szakaszban”, „a 12. szakaszban”)."""
        ny = bemenet.nyelv(bemenet.Bemenet(kozos.GYOKER))
        for szam, nevelo in ((5, 'az'), (1, 'az'), (12, 'a'), (11, 'a')):
            szoveg = kiiras(ny.s('res.szakirodalom', osszefoglalo=ny.s('cim.kivonat'), szerzo=ny.s('cim.kivonat'),
                                 ev=2020, szakasz=szam)).szoveg
            self.assertIn('a teljes hivatkozás %s %d. szakaszban.)' % (nevelo, szam), szoveg)

    def test_pont_nelkuli_sor_bukas(self):
        """Ellenőrzött szakirodalom-sor, amelynek pontja nem áll a vitatott pontok között: BemenetHiba (GK-06)."""
        korny = _Korny(HAMART)
        eredeti = szakirodalom_be.b40_vitatott_forrasok

        def hamis(b, motivum):
            sor = eredeti(b, motivum)[0]
            return (szakirodalom_be.VitatottForras(b.kulcs('B40', 'pont', 'Nincs ilyen pont'), sor.szerzo, sor.ev,
                                                   sor.osszefoglalo, sor.lekerdezve),)
        szakirodalom_be.b40_vitatott_forrasok = hamis
        try:
            with self.assertRaises(bemenet.BemenetHiba):
                SZ.szamit_ertelmezes(korny)
        finally:
            szakirodalom_be.b40_vitatott_forrasok = eredeti

    def test_istentiszt_nincs_szakirodalom(self):
        self.assertEqual(szakirodalom_be.b40_vitatott_forrasok(bemenet.Bemenet(kozos.GYOKER), MotivumId(ISTENTISZT)), ())


class Szakaszrend(unittest.TestCase):

    def test_a_miert_fontos_alresz(self):
        """A „Miért fontos ez a lelet” rés a 4. szakasz alrésze: a szakaszrendben közvetlenül utána áll, számozatlan, és a
        Tartalomjegyzékben nem áll (a szakaszok száma 15 marad)."""
        rend = fo.szakaszrend()
        nevek = [l.azonosito for l in rend.mind()]
        self.assertEqual(nevek[nevek.index('szocikkek') + 1], MD.AZONOSITO_MIERT_FONTOS)
        leiro = rend.mind()[nevek.index(MD.AZONOSITO_MIERT_FONTOS)]
        self.assertEqual(leiro.alresz, 'szocikkek')
        self.assertIsNone(leiro.sorszam)
        from lapgen.megjelenites.md import eleje
        self.assertEqual(len(eleje.tartalom_elemek(_keret())), 15)

    def test_az_alresz_a_szulo_mellett(self):
        """A szakaszrend ellenőrzi, hogy az alrész közvetlenül a szülője után áll; máshol ValueError."""
        eredeti = szakaszok._rend

        def elcsuszott():
            rend = list(eredeti())
            i = next(k for k, l in enumerate(rend) if l.azonosito == MD.AZONOSITO_MIERT_FONTOS)
            rend.insert(i + 2, rend.pop(i))
            return tuple(rend)
        szakaszok._rend = elcsuszott
        try:
            with self.assertRaises(ValueError):
                szakaszok.Szakaszrend()
        finally:
            szakaszok._rend = eredeti

    def test_a_negyedik_szakasz_egeszben_merodik(self):
        from lapgen import regresszio
        self.assertEqual(regresszio.RESZLEGES_SZAKASZOK, ())
        self.assertTrue(konfig.KEZI_FORRAS_KOD_KITERJESZTES and konfig.KEZI_FORRAS_ARCHIVUM)


class NevezettBemenetek(unittest.TestCase):
    """D23 SZAKASZLISTA-HIANY: a kézi forrássorban nevezett jegyzékbeli bemenetek a Kolofon forrástáblájának szakaszai."""

    def test_csak_a_jegyzekbeli_forras(self):
        from lapgen.szoveg import Kulcs
        forras = SZ.ResElem(ResElemFajta.FORRAS, bemenetek=(SZ.ForrasNev(True, Kulcs('B08', 'forras')),
                                                            SZ.ForrasNev(False, Kulcs('naplok/x.md', 'forras'))))
        proza = SZ.ResElem(ResElemFajta.URES)
        self.assertEqual(SZ.Res((forras, proza)).nevezett_bemenetek, frozenset({'B08'}))
        self.assertEqual(SZ.Res((proza,)).nevezett_bemenetek, frozenset())


if __name__ == '__main__':
    unittest.main()
