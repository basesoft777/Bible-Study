"""A 4.8 pont szó-eredet soraira (F263, DT1040): a Thayer-/LSJ-zárójel gépi szűrője, a bemenet forrásonkénti állításai és
hallgatásai (a négy ANTROP-szó mérése, a tehóm), a modell és a kapu (kimaradt eredetállítás BUKÁS), a kész lap.
"""
import dataclasses
import sys
import unicodedata
import unittest

import kozos
from lapgen import bemenet, fo, konfig
from lapgen.bemenet import szo_eredet as be
from lapgen.bemenet.szo_eredet import Forras, Hallgatas
from lapgen.szamitas import szo_eredet as sz
from lapgen.szamitas import szocikkek as szocikkek_sz
from lapgen.szamitas.vizsgalat import KapuHiba
from lapgen.szoveg import MotivumId, Strong, kiiras

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

_CIMSZAVAK = {}
_MODELLEK = {}


def _cimszavak():
    if 'g' not in _CIMSZAVAK:
        _CIMSZAVAK['g'] = be._tablak_naplozasa(bemenet.Bemenet(kozos.GYOKER), False)
    return _CIMSZAVAK['g']


def _allitasok(strong):
    adat = be.b79_szo_eredet(bemenet.Bemenet(kozos.GYOKER), Strong(strong))
    return {a.forras: a for a in adat.allitasok}


def _szoveg(allitas):
    """A tartalom NFC-ben (a Strong és a Thayer az ékezetes görög betűt eltérő kódponttal írja: oxia / tónosz)."""
    return unicodedata.normalize('NFC', allitas.tartalom.szoveg)


def _modell(azonosito):
    if azonosito not in _MODELLEK:
        b = bemenet.Bemenet(kozos.GYOKER)
        _MODELLEK[azonosito] = szocikkek_sz.szamit(fo.Kornyezet(b, MotivumId(azonosito), fo.Mod.MUNKA))
    return _MODELLEK[azonosito]


class ZarojelSzuro(unittest.TestCase):
    """A szűrő a mért zajt (F262 jelentés: az LSJ-sorok kb. harmada, a Thayerből 4–5/40) a lapon kívül tartja."""

    def szuro(self, zarojel, sajat='πνεῦμα', megerosites=frozenset()):
        return be.zarojel_szuro(zarojel, sajat, _cimszavak(), megerosites)

    def test_tiszta_eredet_atmegy(self):
        self.assertEqual(self.szuro('πνέω'), ['πνέω'])
        self.assertEqual(self.szuro('from ἐπεί and ἄν'), ['ἐπεί', 'ἄν'])
        self.assertEqual(self.szuro('νόμος, τίθημι'), ['νόμος', 'τίθημι'])

    def test_a_mert_zaj_kiesik(self):
        for zaj in ('present passive ἀνακεφαλαιοῦμαι; 1 aorist middle infinitive', 'cf. Buttmann, 18 (16)',
                    'allied with πρό, Curtius, § 380', 'so R G Tr, but L T WH ὀων; see (Etym. Magn. 822, 40) Iota',
                    'Hebrew בָּבֶל from בָּלַל to confound', 'G T Tr, but R L Ὠσεη; see WH. Introduction § 408',
                    'Tdf. Proleg., p. 107', 'ἔκβολος νόμου ποιεῖν δύναμιν', ''):
            self.assertIsNone(self.szuro(zaj), zaj)

    def test_a_szo_sajat_alakja_es_a_nem_cimszo_kiesik(self):
        self.assertIsNone(self.szuro('πνεῦμα', 'πνεῦμα'))
        self.assertIsNone(self.szuro('ΠΡΟΣΛΛΗΦΟΣΧΧΧ'))
        self.assertIsNone(self.szuro('πνέω, πνέω, πνέω, πνέω, πνέω'))

    def test_glossza_csak_megerositessel_(self):
        z = 'ψύχω, to breathe, blow'
        self.assertIsNone(self.szuro(z, 'ψυχή'))
        self.assertEqual(self.szuro(z, 'ψυχή', frozenset({'ψυχω'})), ['ψύχω'])
        self.assertIsNone(self.szuro(z, 'ψυχή', frozenset({'πνεω'})))

    def test_and_kotesu_eredet_glosszaval_megerositessel(self):
        """F241-KI16.6 EREDET-SZURO (H14): a Thayer κατάρα-feje „(κατά and ἄρα, cf. German …)”: az „and” is köt a zárójel
        elején, ha a Strong-származtatás pontosan ezt a két szót adja; megerősítés nélkül, más szóval, „or”-ral, vagy ha
        a szó saját alakja is benne van, nem megy át."""
        z = 'κατά and ἄρα, cf. German Verfiuchung,Verwünschung (cf. κατά, III. 4)'
        meg = frozenset({be.norm_gorog('κατα'), be.norm_gorog('αρα')})
        self.assertEqual(self.szuro(z, 'κατάρα', meg), ['κατά', 'ἄρα'])
        self.assertIsNone(self.szuro(z, 'κατάρα'))
        self.assertIsNone(self.szuro(z, 'κατάρα', frozenset({be.norm_gorog('κατα')})))
        self.assertIsNone(self.szuro('κατά or ἄρα, cf. German', 'κατάρα', meg))
        self.assertIsNone(self.szuro(z, 'κατά', meg))
        a = _allitasok('G2671')
        self.assertEqual([unicodedata.normalize('NFC', x) for x in _szoveg(a[Forras.THAYER]).split(', ')],
                         [unicodedata.normalize('NFC', 'κατά'), unicodedata.normalize('NFC', 'ἄρα')])

    def test_az_egesz_strong_gorog_tabla_tisztan_szurve(self):
        """Mérés a teljes görög táblán: minden átengedett alak Strong-címszó, és egyik sem a szó saját alakja."""
        import szo_eredet as k
        szo = {r['Strong-szám']: r for r in k._tsv_sorok(k.KONK / 'Strong_szotar.tsv')}
        szocikkek = {r['Strong_padded']: r['Teljes_szocikk'] for r in k._tsv_sorok(k.KONK / 'Thayer_teljes.tsv')}
        atment = 0
        for s, r in szocikkek.items():
            z = k.thayer_fej_zarojel(r)
            alakok = be.zarojel_szuro(z, szo[s]['Szótő'], _cimszavak()) if z and s in szo else None
            if alakok:
                atment += 1
                self.assertNotIn(k.norm_gorog(szo[s]['Szótő']), [k.norm_gorog(a) for a in alakok], s)
                self.assertTrue(all(k.norm_gorog(a) in _cimszavak() for a in alakok), s)
        self.assertGreater(atment, 500)


class BemenetAllitasok(unittest.TestCase):
    """A négy ANTROP-szó (a DT1040 mérése, `naplok/NYELVI_HATTER_ANTROP_HATAS_2026-12-04.md`) és a tehóm (DT1039)."""

    def test_heber_h2416_es_h5315(self):
        for strong, from_, gyok in (('H2416', 'חָיָה', 'חיה'), ('H5315', 'נָפַשׁ', 'נפשׁ')):
            a = _allitasok(strong)
            self.assertEqual(set(a), {Forras.STRONG, Forras.OSHL_GYOK})
            self.assertEqual(_szoveg(a[Forras.STRONG]), unicodedata.normalize('NFC', from_), strong)
            self.assertEqual(_szoveg(a[Forras.OSHL_GYOK]), gyok, strong)
            self.assertEqual(a[Forras.STRONG].kulcsok, a[Forras.OSHL_GYOK].kulcsok, strong)

    def test_az_oshl_gyoke_nem_a_bdb_neven_all(self):
        """F241-KI16.6 OSHL-BDB (H29): az אֲדָמָה (H0127) OSHL-gyöke (אדם) az OSHL nevén áll, nem „A BDB szerint”; a BDB
        feje (√דם) más. A szócikkfejből jött gyök (שֵׁם, „ismeretlen”) a BDB nevén marad."""
        a = _allitasok('H0127')
        self.assertNotIn(Forras.BDB_GYOK, a)
        self.assertEqual(_szoveg(a[Forras.OSHL_GYOK]), 'אדם')
        a = _allitasok('H8034')
        self.assertNotIn(Forras.OSHL_GYOK, a)
        self.assertEqual(_szoveg(a[Forras.BDB_GYOK]), 'ismeretlen')
        from lapgen.megjelenites.md import szocikkek as md_sz
        self.assertEqual(md_sz._EREDET_ALLITAS[sz.Forras.OSHL_GYOK], 's4.p8.eredet.oshl_gyok')
        self.assertTrue(kozos.sablon_mondat('s4.p8.eredet.oshl_gyok').startswith('Az OSHL szerint'))

    def test_gorog_g4151_es_g5590(self):
        a = _allitasok('G4151')
        for forras in (Forras.STRONG, Forras.THAYER, Forras.LSJ):
            self.assertEqual(be.norm_gorog(a[forras].tartalom.szoveg), 'πνεω', forras)
        a = _allitasok('G5590')
        self.assertEqual(_szoveg(a[Forras.STRONG]), unicodedata.normalize('NFC', 'ψύχω'))
        self.assertEqual(be.norm_gorog(_szoveg(a[Forras.THAYER])), 'ψυχω')   # a Thayer „ψύχω, to breathe, blow”: megerősíti a Strongot
        self.assertIs(a[Forras.LSJ].hallgatas, Hallgatas.NINCS)

    def test_tehom_eltero_gyok(self):
        a = _allitasok('H8415')
        self.assertEqual(_szoveg(a[Forras.STRONG]), 'הוּם')
        self.assertEqual(_szoveg(a[Forras.OSHL_GYOK]), 'תהם')
        self.assertNotEqual(a[Forras.STRONG].kulcsok, a[Forras.OSHL_GYOK].kulcsok)

    def test_a_strong_szam_nem_all_a_lapon(self):
        """Az olvasói kapu BELSO tiltja a Strong-számot a szó mellett: az állítás szövege csak a szótári alak."""
        import re
        for strong in ('H2416', 'H5315', 'H8415', 'G4151', 'G5590', 'G1941'):
            for a in _allitasok(strong).values():
                if a.tartalom is not None:
                    self.assertIsNone(re.search(r'[HG]\d{3,5}', a.tartalom.szoveg), (strong, a.forras))

    def test_strong_szoval_nevezi_az_eredetet(self):
        """G1941 ἐπικαλέω: a Strong „επι, καλεω” (nem Strong-számmal): a lap kimondja, nem hallgat (nem hamis hallgatás)."""
        a = _allitasok('G1941')
        self.assertEqual(_szoveg(a[Forras.STRONG]), 'επι, καλεω')
        self.assertIs(a[Forras.THAYER].hallgatas, Hallgatas.NINCS)

    def test_a_strong_megjegyzese_nem_lesz_hamis_hallgatas(self):
        """Független ellenőr E1–E2: ha a Strong nyers mezője nem üres, de nem „from” szó (H0430 „plural of H433”, G2424
        „H3091”), a hallgatás oka `SZURT`, nem `NINCS` („nem nevez meg származtató szót” hamis lenne)."""
        for strong in ('H0430', 'H0376', 'G2424', 'G0002'):
            self.assertIs(_allitasok(strong)[Forras.STRONG].hallgatas, Hallgatas.SZURT, strong)

    def test_hianyzo_szocikk_kulon_ok(self):
        """E3: a szótárban nincs szócikk (G5624 a Thayerben): `NINCS_SZOCIKK`, nem „a feje nem nevez meg eredetet”."""
        self.assertIs(_allitasok('G5624')[Forras.THAYER].hallgatas, Hallgatas.NINCS_SZOCIKK)
        self.assertIs(_allitasok('G5624')[Forras.LSJ].hallgatas, Hallgatas.NINCS)

    def test_egybetus_foszotoképzo_nem_esik_ki(self):
        """E4: G0094 „α, δικη”: a fosztóképző áll a lapon, és a δίκη-vel való összevetés nem „egyezik”."""
        a = _allitasok('G0094')
        self.assertEqual(_szoveg(a[Forras.STRONG]), 'α, δικη')

    def test_osszetetel_es_tagjai_egyeznek_a_tobbszavas_cimszo_tagja_szurt(self):
        """E5: G4396 (Strong πρόφημι ~ LSJ πρό, φημί) a modellben egyezik; G1490 „εἰ δὲ μή γε”: a `γε` a saját címszó tagja."""
        be_ = bemenet.Bemenet(kozos.GYOKER)
        from lapgen.szamitas import szo_eredet as sz
        class _F:
            b = be_
            @staticmethod
            def szo(strong):
                return None
        ki = sz.szamit(_F, [Strong('G4396')])
        self.assertIs(ki[0].viszony, sz.Viszony.EGYEZIK)
        self.assertIs(_allitasok('G1490')[Forras.LSJ].hallgatas, Hallgatas.SZURT)

    def test_elojarosza_es_ures_strong_hallgat(self):
        for strong in ('G1537', 'G0746'):
            for allitas in _allitasok(strong).values():
                self.assertIsNone(allitas.tartalom, strong)
                self.assertIs(allitas.hallgatas, Hallgatas.NINCS, strong)

    def test_szurt_hallgatas_kulon_ok(self):
        """Ha a szócikk feje megjegyzést tesz, de a szűrő nem engedi át, az ok `SZURT`, nem `NINCS` (nem csend)."""
        szurt = [s for s in ('G0897', 'G0346', 'G5609', 'G2333')
                 if _allitasok(s)[Forras.THAYER].hallgatas is Hallgatas.SZURT]
        self.assertTrue(szurt)

    def test_a_negyedik_szoval_a_kiolvaso_olvasasai_a_naploban(self):
        b = bemenet.Bemenet(kozos.GYOKER)
        be.b79_szo_eredet(b, Strong('G4151'))
        be.b79_szo_eredet(b, Strong('H2416'))
        self.assertTrue({'B42', 'B26', 'B79', 'B30'} <= {o.b_id for o in b.olvasasi_naplo()})


class ModellEsKapu(unittest.TestCase):
    def test_minden_szohoz_all_eredetsor(self):
        for azonosito in kozos.MINTALAPOK:
            m = _modell(azonosito)
            for resz in m.nyelvek:
                if resz.szavak and konfig.PONT_NYELVI_HATTER in resz.pontok:
                    self.assertEqual([s.szo.strong for s in resz.eredet], [s.strong for s in resz.szavak], azonosito)

    def test_kimaradt_eredetallitas_bukas(self):
        m = _modell('ISTENTISZT-001')
        resz = next(r for r in m.nyelvek if r.szavak and r.eredet)
        sz.kapu(resz)
        # a) kimaradt szó
        with self.assertRaises(KapuHiba):
            sz.kapu(dataclasses.replace(resz, eredet=resz.eredet[:-1]))
        # b) kimaradt forrás
        els = resz.eredet[0]
        with self.assertRaises(KapuHiba):
            sz.kapu(dataclasses.replace(resz, eredet=(dataclasses.replace(els, allitasok=els.allitasok[:-1]),)
                                        + resz.eredet[1:]))
        # c) sem állítás, sem hallgatás: csend
        ures = dataclasses.replace(els.allitasok[0], tartalom=None, hallgatas=None)
        with self.assertRaises(KapuHiba):
            sz.kapu(dataclasses.replace(resz, eredet=(dataclasses.replace(
                els, allitasok=(ures,) + els.allitasok[1:]),) + resz.eredet[1:]))

    def test_a_modell_kapuja_a_szakasz_kapujan_at_fut(self):
        m = _modell('HAMART-001')
        resz = next(r for r in m.nyelvek if r.szavak and r.eredet)
        rossz = dataclasses.replace(m, nyelvek=tuple(dataclasses.replace(r, eredet=()) if r is resz else r
                                                     for r in m.nyelvek))
        with self.assertRaises(KapuHiba):
            szocikkek_sz.kapu(rossz)


class KeszLap(unittest.TestCase):
    """A kész lapon minden szó minden forrása áll: az állítás szó szerint vagy a kimondott hallgatás (mindkét nyelven)."""

    @staticmethod
    def _hallgatas_mondata(a):
        if a.forras.value == Forras.STRONG.value:   # a modell saját felsorolása, érték szerint
            if a.hallgatas.value == Hallgatas.SZURT.value:
                return 'Strong megjegyzést fűz hozzá'
            return 'Strong nem vezeti vissza más szóra.'
        if a.forras.value == Forras.BDB_GYOK.value:
            return 'A BDB-ben nincs adat a gyökéről.'
        return 'abból az eredet nem olvasható ki biztosan' if a.hallgatas.value == Hallgatas.SZURT.value \
            else 'nem ír az eredetéről'

    def test_a_ket_mintalapon_minden_allitas_es_hallgatas_latszik(self):
        for azonosito in kozos.MINTALAPOK:
            m = _modell(azonosito)
            eredmeny = fo.lap_keszit(kozos.GYOKER, MotivumId(azonosito))
            sorok = [s.szoveg for s in eredmeny.nezetek[konfig.NEZET_TUDOMANYOS] if ' · eredete: ' in s.szoveg]
            modell_sorok = [sor for resz in m.nyelvek for sor in resz.eredet]
            self.assertEqual(len(sorok), len(modell_sorok), azonosito)
            self.assertGreater(len(sorok), 0, azonosito)
            for lap_sor, sor in zip(sorok, modell_sorok):
                self.assertTrue(lap_sor.startswith('**'), lap_sor)
                for a in sor.allitasok:
                    if a.tartalom is not None:
                        self.assertIn(kiiras(a.tartalom).szoveg, lap_sor, (azonosito, a.forras))
                    else:
                        self.assertIn(self._hallgatas_mondata(a), lap_sor, (azonosito, a.forras))
            self.assertTrue({'B42', 'B30'} <= {o.b_id for o in eredmeny.naplo}, azonosito)


if __name__ == '__main__':
    unittest.main()
