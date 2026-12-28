"""A „6. Kereszthivatkozások” szakasz és a Minősítés (S5): a modell számai a valós adaton, GK-A1, HN-10, a forrás-mező
szerkezete, az indoklás kapuja és a címke-ismétlés szabálya.

A HAMART-001 mai lapjának 6. szakasza: a motívum 49 helyéből 25 ad utalást (összesen 120); 6 hely több versre terjed;
a Károli-KH beírása (241 KI23.3) óta a nyers tábla csak megerősített sort tart, ezért a valós adaton nincs kihagyott
utalás; a kihagyás útvonalát a `KhKihagyas` méri szintetikus adaton. A Minősítés: 5 pár, 6 érintett hely, 99 vizsgált hely
(mind elutasítva).
"""
import datetime
import os
import unittest

import kozos
from kozos import alap_minirepo
from lapgen import bemenet, fo, motivum_id
from lapgen.bemenet import dontes as D
from lapgen.bemenet import kereszthiv as KB
from lapgen.bemenet.nyelv import ok_cellaalakok
from lapgen.megjelenites.md.iro import MEGJEGYZES
from lapgen.szamitas import kereszthiv as KH
from lapgen.szoveg import MotivumId

import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

_MODELL, _LAP = {}, {}
_DATUM = datetime.date(2026, 11, 13)


class _Korny:
    def __init__(self, azonosito):
        self.b, self.motivum, self.mod = bemenet.Bemenet(kozos.GYOKER), MotivumId(azonosito), fo.Mod.MUNKA


def modell(azonosito):
    if azonosito not in _MODELL:
        _MODELL[azonosito] = KH.szamit(_Korny(azonosito))
    return _MODELL[azonosito]


def szakasz_sorai(azonosito):
    """A kész lap 6. szakaszának sorai (a címsortól a 7. szakaszig) KeszSor alakban."""
    if azonosito not in _LAP:
        lap = kozos.lap_keszit(azonosito, _DATUM).nezetek['TUDOMANYOS']
        eleje = next(i for i, s in enumerate(lap) if s.szoveg.startswith('## ') and 'Kereszthivatkozások' in s.szoveg)
        vege = next((i for i in range(eleje + 1, len(lap)) if lap[i].szoveg.startswith('## ')), len(lap))
        _LAP[azonosito] = lap[eleje:vege]
    return _LAP[azonosito]


def lathato(sor):
    return ''.join(sor.szoveg[k:v] for k, v, f in sor.tartomanyok if f != MEGJEGYZES)


class EgyMennyiseg(unittest.TestCase):
    """Sol 2. gyökér 1. hely (Z13 ellenőrzőlista): a motívum helyeinek száma a 2. szakasz összegzésében, a 6.
    szakaszban és a Minősítés nevezőjében ugyanaz a szám (a B03 sorai)."""

    def test_a_helyek_szama_minden_szakaszban_azonos(self):
        from lapgen.szamitas import elofordulas as EL
        for azonosito in kozos.MINTALAPOK:
            kh = modell(azonosito)
            elof = EL.szamit(_Korny(azonosito))
            self.assertEqual((elof.osszegzes.helyek, kh.minosites.n), (kh.n, kh.n), azonosito)


class Szamok(unittest.TestCase):
    def test_a_hamart_szamai_a_regi_lappal_egyeznek(self):
        m = modell('HAMART-001')
        self.assertEqual((m.n, len(m.helyek), m.osszes), (49, 25, 120))
        self.assertEqual([h.kod for h in m.nem_vizsgalhato],
                         ['1Móz 4:10-11', 'Ézs 24:5-6', 'Hós 4:1-3', 'Sof 1:2-3', 'Gal 3:13-14', 'Zsid 6:7-8'])
        # KI23.3: a nyers Károli-KH táblában csak megerősített sor áll (a beírás előtt: 5 hely 8 utalása maradt ki)
        self.assertEqual(m.kihagyott, ())
        mi = m.minosites
        # O91 (integrátori döntés, 2026-12-01): a pár tartomány-átfedéssel illeszt; a régi lap 5 pár / 6 érintett
        # helye alulszámolt, a mai 6 / 8 az elfogadott érték (nem visszaesés).
        self.assertEqual((len(mi.parok), mi.erintett, mi.n, len(mi.jeloltek)), (6, 8, 49, 99))
        self.assertEqual(mi.dontesek, ((KH.Dontes.ELUTASITVA, 99),))
        KH.kapu(m)

    def test_az_istentiszt_szamai(self):
        m = modell('ISTENTISZT-001')
        self.assertEqual((m.n, len(m.helyek), m.osszes), (20, 8, 19))
        mi = m.minosites
        self.assertEqual((len(mi.parok), mi.erintett, len(mi.jeloltek), mi.fok), (9, 7, 45, KH.MegerositesFok.KOZEPES))
        KH.kapu(m)

    def test_a_tsk_utalasok_csokkeno_szavazatszam_szerint_allnak(self):
        for h in modell('HAMART-001').helyek:
            tsk = [u.szavazat for u in h.utalasok if u.gyujtemeny is KH.Gyujtemeny.TSK]
            self.assertEqual(tsk, sorted(tsk, reverse=True), h.igehely.kod)
            self.assertTrue(all(sz >= KH.konfig.TSK_SZAVAZAT_KUSZOB for sz in tsk))

    def test_a_kapu_megfogja_a_nem_egyezo_osszeget(self):
        import dataclasses
        m = modell('HAMART-001')
        with self.assertRaises(KH.KapuHiba):
            KH.kapu(dataclasses.replace(m, osszes=m.osszes + 1))


class KarolKhSzuro(unittest.TestCase):
    def test_a_b43_a_regi_hozzaferesi_ponttal_egyezik(self):
        """A B43/B72 szűrése (a megerősített Károli-KH utalások sorrendje és a nem megerősített sorok száma) a régi
        `karoli_kh_szuro.szures` eredményével egyezik a két mintalap minden versén (a 8. ellenőrzés E9 tétele)."""
        import karoli_kh_szuro as KHS
        b = bemenet.Bemenet(kozos.GYOKER)
        konyvek = bemenet.b63_konyvek(b)
        for azonosito in kozos.MINTALAPOK:
            for sor in bemenet.b03_elofordulasok(b, MotivumId(azonosito)):
                step = konyvek.step_vers(sor.igehely)
                if step is None:
                    continue
                uj, elvetett = KB.b43_karoli_kh(b, sor.igehely)
                jo, rossz = KHS.szures(step)
                regi = [r_.replace(',', ':', 1) if ':' not in r_ else r_ for r_ in
                        (KHS.hu_megjelenites(r) for r in jo)]
                self.assertEqual([u.cel.kod for u in uj], regi, (azonosito, step))
                self.assertEqual(elvetett, rossz, (azonosito, step))


class KhKihagyas(unittest.TestCase):
    """KI23.3: a nem megerősített Károli-utalások kihagyásának útvonala szintetikus adaton (a beírt táblában ilyen sor
    nincs): a B43-építő számolása, a modell `kihagyott` mezője és a hatókör-mondat."""

    def test_a_b43_epito_a_nem_megerositett_sorokat_szamolja(self):
        from types import SimpleNamespace
        from unittest import mock
        fej = ('Igehely', 'Kapcsolódó igehely', 'Kapcsolódó igehely magyar megjelenítése')
        nyers = [('Gen.1.1', 'Gen.2.1', 'a'), ('Gen.1.1', 'Gen.2.1', 'a'), ('Gen.1.1', 'Gen.2.2', 'b'),
                 ('Gen.1.1', 'Gen.2.3', 'c'), ('Gen.1.2', 'Gen.3.1', 'd')]
        mek = [('Gen.1.1', 'Gen.4.1', 'e')]
        szint = {('Gen.1.1', 'Gen.2.1'): 'megerositett', ('Gen.1.1', 'Gen.2.2'): 'kiesik',
                 ('Gen.1.1', 'Gen.2.3'): 'jelolt', ('Gen.1.1', 'Gen.4.1'): 'megerositett',
                 ('Gen.1.2', 'Gen.3.1'): 'megerositett'}
        tabla = SimpleNamespace(oszlop=fej.index, sorok=nyers)
        b = SimpleNamespace(_tabla=lambda *a, **k: tabla)
        with mock.patch.object(KB, 'b72_karoli_kh_javitott', return_value=(szint, mek)):
            kh = KB._karoli_kh_epit(b)
        self.assertEqual(kh.sorok['Gen.1.1'], (('Gen.2.1', 'a'), ('Gen.4.1', 'e')))
        self.assertEqual(kh.elvetett, {'Gen.1.1': 2})       # a kettőzött kulcs egyszer; kiesik + jelolt
        self.assertEqual(kh.sorok['Gen.1.2'], (('Gen.3.1', 'd'),))

    def test_a_modell_es_a_hatokor_mondat_kimondja_a_kihagyast(self):
        from unittest import mock
        from lapgen.megjelenites.md import kereszthiv as MD
        from lapgen.szoveg import kiiras
        eredeti = KH.kh_be.b43_karoli_kh
        kihagyva = {'Jer 6:7': 2, 'Sof 1:9': 1}

        def b43(b, vers):
            utalasok, _db = eredeti(b, vers)
            return utalasok, kihagyva.get(vers.kod if hasattr(vers, 'kod') else str(vers), 0)
        korny = _Korny('HAMART-001')
        with mock.patch.object(KH.kh_be, 'b43_karoli_kh', side_effect=b43):
            m = KH.szamit(korny)
        self.assertEqual([(h.kod, db) for h, db in m.kihagyott], [('Jer 6:7', 2), ('Sof 1:9', 1)])
        KH.kapu(m)
        ny = bemenet.nyelv(korny.b)
        mondat = kiiras(ny.s('s6.hatokor.kihagyott', n=2, db=3, helyek=tuple(h for h, _db in m.kihagyott))).szoveg
        for kod in kihagyva:
            self.assertIn(kod, mondat)
        self.assertIn(mondat, kiiras(MD._hatokor(ny, m)).szoveg)
        with mock.patch.object(KH.kh_be, 'b43_karoli_kh', side_effect=lambda b, v: (eredeti(b, v)[0], 0)):
            ures = KH.szamit(_Korny('HAMART-001'))
        self.assertNotIn('nem szerepel az összevetésben', kiiras(MD._hatokor(ny, ures)).szoveg)


class GkA1(unittest.TestCase):
    def test_gk_a1_a_versenkent_nem_vizsgalhato_hely_egyszer_all(self):
        """GK-A1: minden igehely legfeljebb egyszer szerepel a 6. szakaszban és a hatókör-jegyzetben együtt; a lista az
        adatból jön (a modell `nem_vizsgalhato` mezője), nem szövegmásolatból."""
        for azonosito in kozos.MINTALAPOK:
            m = modell(azonosito)
            nem = [h.kod for h in m.nem_vizsgalhato]
            self.assertEqual(len(nem), len(set(nem)))
            self.assertFalse(set(nem) & {h.igehely.kod for h in m.helyek})
            szoveg = '\n'.join(lathato(s) for s in szakasz_sorai(azonosito))
            for kod in nem:
                self.assertEqual(szoveg.count(kod), 1, (azonosito, kod))


class Hn10(unittest.TestCase):
    def test_hn10_a_forrasmegjeloles_a_valoban_olvasott_javitott_tablat_nevezi(self):
        """HN-10: a 6. szakasz blokkfejléce és a Minősítés rés-jelölője a javított Károli-KH táblát is nevezi (a valódi
        olvasásból); a látható szövegben fájlnév nem áll."""
        sorok = szakasz_sorai('HAMART-001')
        fej = next(s.szoveg for s in sorok if 'GENERÁLT-KEZDET' in s.szoveg)
        res = next(s.szoveg for s in sorok if 'GENERÁLT-RÉS: minosites' in s.szoveg)
        for jelolo in (fej, res):
            self.assertIn('konkordancia/Karoli_KH_javitott.tsv', jelolo)
            self.assertIn('konkordancia/TSK_kereszthivatkozasok.tsv', jelolo)
        for s in sorok:
            self.assertNotIn('.tsv', lathato(s))


class Ajanlas(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.konyvek = bemenet.b63_konyvek(bemenet.Bemenet(kozos.GYOKER))

    def a(self, fo_):
        return KB._ajanlas(fo_, self.konyvek)

    def test_tobb_forrasvers_es_szavazat_tartomany(self):
        a = self.a('TSK 1Móz 4:11, 4:12 (2-4)')
        self.assertEqual([h.kod for h in a.forrasok], ['1Móz 4:11', '1Móz 4:12'])
        self.assertEqual(a.szavazatok, ((2, 4),))

    def test_karoli_is_es_szavazatlista(self):
        a = self.a('TSK 1Móz 6:5 (25); Károli-KH is')
        self.assertTrue(a.karoli_is)
        self.assertEqual(self.a('TSK 1Móz 6:13 (6, 4, 2)').szavazatok, ((6, None), (4, None), (2, None)))

    def test_irany_talalat_es_karoli(self):
        a = self.a('TSK 1Krón 16:8 → Zsolt 105:15 (22)')
        self.assertEqual((a.forrasok[0].kod, a.cel.kod, a.szavazatok), ('1Krón 16:8', 'Zsolt 105:15', ((22, None),)))
        self.assertEqual(self.a('TSK Zak 13:9 (46 találat)').talalat, 46)
        self.assertIs(self.a('Károli-KH Ézs 12:4').fajta, KB.AjanlasFajta.KAROLI)
        self.assertIs(self.a('TSK/Károli-KH ApCsel 9:14').fajta, KB.AjanlasFajta.TSK_KAROLI)

    def test_a_forrasalak_a_tabla_rovidítesere_csereldik(self):
        # F241.5b (D13 (d), N195): a döntésnapló „Zef” alakja a lapon „Sof” (a normalizáló tábla Forrás-alakok oszlopa)
        self.assertEqual(self.a('Károli-KH Zef 3:9').forrasok[0].kod, 'Sof 3:9')
        with self.assertRaises(bemenet.BemenetHiba):
            self.a('Károli-KH Xyz 3:9')

    def test_a_szokatlan_szavazatalak_megall(self):
        with self.assertRaises(bemenet.BemenetHiba):
            self.a('TSK 1Móz 6:5 (2 - 4)')

    def test_az_ismeretlen_forrasforma_megall(self):
        with self.assertRaises(bemenet.BemenetHiba):
            self.a('kollokacio H0779+H0127')


class MiertMondat(unittest.TestCase):
    """F284, G8: a „Miért került a vizsgálatba” cella a szavazatszámot zárójelben mondja (versszámnak nem olvasható:
    HF50); a szavazat és a darabszám csak a TSK-táblából igazolt (forráshely → a sor verse pár; 1. ellenőrzés 1.);
    a forráshelyet a belső nagybetűs könyvrövidítésnél („ApCsel”) is kiolvassa (6.2: HF68, HF84)."""

    @classmethod
    def setUpClass(cls):
        cls.b = bemenet.Bemenet(kozos.GYOKER)
        cls.konyvek, cls.ny = bemenet.b63_konyvek(cls.b), bemenet.nyelv(cls.b)

    def _m(self, fo_, vers, miert=None):
        from lapgen.megjelenites.md import kereszthiv as MD
        from lapgen.szoveg import Igehely, kiiras
        a = KB._ajanlas(fo_, self.konyvek)
        modell = miert if miert is not None else KH.ajanlas_miert(a, self.b, Igehely(vers))
        return kiiras(MD.miert(self.ny, modell)).szoveg

    def test_egy_utalas_a_csoport_idegen_szavazataival(self):
        """A Préd 7:29 sora a csoport (20, 21) listáját viseli a jelölt-naplóban; a TSK-táblában a 20 az övé, a 21 a
        Préd 9:3-é: a lapon csak a sajátja áll, darabszám nélkül."""
        self.assertEqual(self._m('TSK 1Móz 6:5 (20, 21)', 'Préd 7:29'),
                         'A Treasury of Scripture Knowledge utalása innen: az 1Móz 6:5 (olvasói szavazat: 20).')
        self.assertIn('(olvasói szavazat: 21)', self._m('TSK 1Móz 6:5 (20, 21)', 'Préd 9:5'))

    def test_karoli_tars(self):
        from unittest import mock
        with mock.patch.object(KH.kh_be, 'karoli_igazolja', return_value=True):
            szoveg = self._m('TSK 1Móz 6:5 (20, 21); Károli-KH is', 'Préd 7:29')
        self.assertEqual(szoveg, 'A Treasury of Scripture Knowledge utalása innen: az 1Móz 6:5 (olvasói szavazat: 20; a '
                                 'Károli-kereszthivatkozások között is szerepel).')

    def test_karoli_tars_igazolas_nelkul_nem_allit_karolit(self):
        # F241-KI23.26: a közös Károli-tábla nem igazolja (1Móz 6:5 → Préd 7:29), a mellékmondat elmarad
        self.assertEqual(self._m('TSK 1Móz 6:5 (20, 21); Károli-KH is', 'Préd 7:29'),
                         'A Treasury of Scripture Knowledge utalása innen: az 1Móz 6:5 (olvasói szavazat: 20).')

    def test_celhellyel(self):
        self.assertEqual(self._m('TSK 1Krón 16:8 → Zsolt 105:15 (22)', 'Zsolt 105:15'),
                         'A Treasury of Scripture Knowledge utalása innen: az 1Krón 16:8, ide: a Zsolt 105:15 '
                         '(olvasói szavazat: 22).')

    def test_valoban_tobb_utalas_ugyanonnan(self):
        """A darabszám csak akkor áll, ha a TSK-tábla szerint több utalás mutat a versre ugyanonnan (a mai három lapon
        ilyen pár nincs: a tábla párjai egyediek, ezért a modellt a teszt építi)."""
        a = KB._ajanlas('TSK 1Móz 6:5 (20, 21)', self.konyvek)
        modell = KH.Miert(a.fajta, a.forrasok, a.cel, (20, 21), None, False, 2)
        self.assertEqual(self._m('TSK 1Móz 6:5 (20, 21)', 'Préd 7:29', modell),
                         'A Treasury of Scripture Knowledge utalása innen: az 1Móz 6:5 (két utalás, olvasói szavazat: '
                         '20, 21).')
        modell = KH.Miert(a.fajta, a.forrasok, a.cel, (15, 18, 15), None, False, 3)
        self.assertIn('(három utalás, olvasói szavazat: 15, 18, 15)', self._m('TSK 1Móz 6:5 (20, 21)', 'Róm 10:12', modell))

    def _parokkal(self, parok, fo_='TSK 1Móz 6:12, 6:13 (3, 4, 2)', vers='1Pét 3:20'):
        from unittest import mock
        forrasok = KB._ajanlas(fo_, self.konyvek).forrasok
        tabla = {f.kod: p for f, p in zip(forrasok, parok)}
        with mock.patch.object(KH.kh_be, 'tsk_par_szavazatok',
                               side_effect=lambda _b, fs, _v: tuple(tabla[f.kod] for f in fs)):
            return self._m(fo_, vers)

    def test_ket_forrashely_valos_adaton_csak_az_igazolt_marad(self):
        """Valós adat: 6:12 → 1Pét 3:20 = 3, 6:13 → nincs: csak a 6:12 áll, a saját szavazatával."""
        self.assertEqual(self._m('TSK 1Móz 6:12, 6:13 (3, 4, 2)', '1Pét 3:20'),
                         'A Treasury of Scripture Knowledge utalása innen: az 1Móz 6:12 (olvasói szavazat: 3).')

    def test_ket_forrashely_mindket_par_megvan_sorrendben(self):
        self.assertEqual(self._parokkal(((3,), (4,))),
                         'A Treasury of Scripture Knowledge utalása innen: az 1Móz 6:12 és 6:13 (olvasói szavazat: '
                         '3, 4).')

    def test_tobb_forrashely_az_egyiknek_tobb_parja_szavazat_nelkul(self):
        szoveg = self._parokkal(((3, 5), (4,)))
        self.assertNotIn('szavazat', szoveg)
        self.assertNotIn('utalás,', szoveg)

    def test_csak_az_igazolt_forrashely_all_a_cellaban(self):
        """2. ellenőrzés 1.: két forráshely, egy igazolt: csak az marad, a saját szavazatával."""
        self.assertEqual(self._parokkal(((), (4,))),
                         'A Treasury of Scripture Knowledge utalása innen: az 1Móz 6:13 (olvasói szavazat: 4).')
        self.assertEqual(self._parokkal(((3,), ())),
                         'A Treasury of Scripture Knowledge utalása innen: az 1Móz 6:12 (olvasói szavazat: 3).')

    def test_ket_igazolt_forrashely_mindketto_marad(self):
        self.assertEqual(self._parokkal(((3,), (4,))),
                         'A Treasury of Scripture Knowledge utalása innen: az 1Móz 6:12 és 6:13 (olvasói szavazat: '
                         '3, 4).')

    def test_egy_sem_igazolt_forrashely_a_kapun_megbukik(self):
        """Ha a TSK-cella egyik forráshelyét sem igazolja a tábla, a gépi kapu megállítja a generálást (F241-K29)."""
        from lapgen.szamitas.vizsgalat import KapuHiba
        with self.assertRaises(KapuHiba):
            self._parokkal(((), ()))

    def test_a_megmaradt_forrashely_tobb_parja_darabszammal(self):
        self.assertIn('az 1Móz 6:13 (két utalás, olvasói szavazat: 4, 5)', self._parokkal(((), (4, 5))))

    def test_negativ_szavazat_tipografiai_minusszal_a_nulla_nulla(self):
        """2. ellenőrzés 2.: −1 (U+2212) és 0; a globális számformázó nem változik."""
        a = KB._ajanlas('TSK 1Móz 6:5 (1)', self.konyvek)
        for ertek, vart in ((-1, '\u22121'), (0, '0')):
            modell = KH.Miert(a.fajta, a.forrasok, a.cel, (ertek,), None, False, None)
            self.assertIn('(olvasói szavazat: %s)' % vart, self._m('TSK 1Móz 6:5 (1)', 'Préd 7:29', modell))
        self.assertNotIn('\u2212', self._m('TSK 1Móz 6:5 (1)', 'Préd 7:29'))

    def test_karoli_tars_szavazat_nelkul_is_marad(self):
        from unittest import mock
        with mock.patch.object(KH.kh_be, 'karoli_igazolja', return_value=True):
            szoveg = self._parokkal(((3, 5), (4,)), 'TSK 1Móz 6:12, 6:13 (3, 4, 2); Károli-KH is')
        self.assertEqual(szoveg, 'A Treasury of Scripture Knowledge utalása innen: az 1Móz 6:12 és 6:13 (a '
                                 'Károli-kereszthivatkozások között is szerepel).')

    def test_a_tsk_tablaban_nem_allo_par_a_kapun_megbukik(self):
        """Ha a (forráshely → vers) pár a TSK-táblában nincs, a cella nem állhat a lapon."""
        from lapgen.szamitas.vizsgalat import KapuHiba
        with self.assertRaises(KapuHiba):
            self._m('TSK 1Móz 6:5 (20, 21)', 'Zsolt 86:5')

    def test_a_belso_nagybetus_konyvrovidites_helye_kiolvasodik(self):
        """6.2: a forrás-mező „ApCsel” alakú könyvrövidítése is kiolvasódik (a cellában való megjelenése a táblák
        igazolásán múlik: l. CimkeEsKapu)."""
        for fo_, vart in (('TSK/Károli-KH ApCsel 9:14; napló: valami.md §Tartalmi minősítés', 'ApCsel 9:14'),
                          ('Károli-KH ApCsel 2:21; napló: valami.md §Tartalmi minősítés', 'ApCsel 2:21')):
            self.assertEqual([h.kod for h in KB._ajanlas(fo_, self.konyvek).forrasok], [vart])

    def test_az_adat_egyetlen_forras_nelkuli_utalasa_sem_marad(self):
        """6.2 mérése: az ISTENTISZT-001 és a többi motívum minden TSK/Károli utalásának kiinduló helye az adatban áll,
        a kiolvasás mind megtalálja."""
        with open(os.path.join(kozos.GYOKER, 'adat', 'jeloltek.tsv'), encoding='utf-8') as f:
            sorok = [s.rstrip('\r\n').split('\t') for s in f if s.strip() and not s.startswith('#')]
        fej = sorok[0]
        ix = fej.index('forras_kereses')
        hely_nelkul = []
        for sor in sorok[1:]:
            fo_ = sor[ix].split(' | ')[0]
            if KB.ajanlasbol(fo_):
                a = KB._ajanlas(fo_, self.konyvek)
                if a.fajta in (KB.AjanlasFajta.TSK_KAROLI, KB.AjanlasFajta.KAROLI, KB.AjanlasFajta.TSK) and not a.forrasok:
                    hely_nelkul.append((sor[0], sor[1], fo_[:60]))
        self.assertEqual(hely_nelkul, [])


class CimkeEsKapu(unittest.TestCase):
    """F241-K29: a vegyes (TSK–Károli) és a csak-Károli cella címkéje a ténylegesen igazoló gyűjteményt nevezi meg; a
    gépi kapu minden forráshelyet a címkében megnevezett táblával vet össze."""

    @classmethod
    def setUpClass(cls):
        cls.b = bemenet.Bemenet(kozos.GYOKER)
        cls.konyvek = bemenet.b63_konyvek(cls.b)
        cls.ny = bemenet.nyelv(cls.b)

    def _modell(self, fo_, vers, tsk, karoli):
        """A cella szövege és modellje; `tsk`: a pár szavazatai a TSK-ból, `karoli`: igazolja-e a Károli-KH."""
        from types import SimpleNamespace
        from unittest import mock
        from lapgen.megjelenites.md import kereszthiv as MD
        from lapgen.szoveg import Igehely, kiiras
        a = KB._ajanlas(fo_, self.konyvek)
        van = (SimpleNamespace(cel=Igehely(vers)),) if karoli else ()
        with mock.patch.object(KH.kh_be, 'tsk_par_szavazatok', return_value=(tuple(tsk),)), \
                mock.patch.object(KH.kh_be, 'b43_karoli_kh', return_value=(van, 0)):
            m = KH.ajanlas_miert(a, self.b, Igehely(vers))
        return kiiras(MD.miert(self.ny, m)).szoveg, m

    def test_mindket_gyujtemeny_igazolja(self):
        szoveg, m = self._modell('TSK/Károli-KH ApCsel 9:14', '1Sám 13:13', (15,), True)
        self.assertEqual(szoveg, 'A Treasury of Scripture Knowledge és a Károli-fordítás kereszthivatkozása innen: az ApCsel 9:14.')

    def test_csak_a_tsk_igazolja(self):
        szoveg, m = self._modell('TSK/Károli-KH ApCsel 22:16', 'ApCsel 2:38', (15,), False)
        self.assertEqual(szoveg, 'A Treasury of Scripture Knowledge utalása innen: az ApCsel 22:16 (olvasói szavazat: 15).')

    def test_csak_a_karoli_igazolja(self):
        szoveg, m = self._modell('TSK/Károli-KH ApCsel 9:21', 'Gal 1:23', (), True)
        self.assertEqual(szoveg, 'A Károli-fordítás kereszthivatkozása innen: az ApCsel 9:21.')

    def test_egyik_sem_igazolja_a_kapu_megall(self):
        # F241-KI23.26: forráshely nélküli, hamis mondat nem készülhet (az ilyen sort a döntésnapló-réteg kihagyja)
        from lapgen.szamitas.vizsgalat import KapuHiba
        with self.assertRaises(KapuHiba):
            self._modell('TSK/Károli-KH ApCsel 9:14', 'Jón 1:5', (), False)

    def test_csak_karoli_jeloles_csak_a_tsk_igazolja_tsk_cimke(self):
        szoveg, _m = self._modell('Károli-KH Zef 3:9', 'Zsolt 113:3', (15,), False)
        self.assertEqual(szoveg, 'A Treasury of Scripture Knowledge utalása innen: a Sof 3:9 (olvasói szavazat: 15).')

    def test_karoli_cella_igazolt_es_nem_igazolt(self):
        szoveg, _m = self._modell('Károli-KH ApCsel 2:21', '1Móz 25:21', (), True)
        self.assertEqual(szoveg, 'A Károli-fordítás kereszthivatkozása innen: az ApCsel 2:21.')
        from lapgen.szamitas.vizsgalat import KapuHiba
        with self.assertRaises(KapuHiba):
            self._modell('Károli-KH ApCsel 2:21', '1Móz 25:21', (), False)

    def test_a_kapu_igazolt_esetben_atmegy_nem_igazoltban_bukik(self):
        from types import SimpleNamespace
        from unittest import mock
        from lapgen.szamitas.vizsgalat import KapuHiba
        from lapgen.szoveg import Igehely
        f = Igehely('1Móz 6:5')
        for fajta, tsk, kar, igazolt in (
                (KB.AjanlasFajta.TSK, (20,), False, True), (KB.AjanlasFajta.TSK, (), True, False),
                (KB.AjanlasFajta.KAROLI, (), True, True), (KB.AjanlasFajta.KAROLI, (20,), False, False),
                (KB.AjanlasFajta.TSK_KAROLI, (20,), True, True), (KB.AjanlasFajta.TSK_KAROLI, (20,), False, False),
                (KB.AjanlasFajta.TSK_KAROLI, (), True, False)):
            m = KH.Miert(fajta, (f,), None, None, None, False)
            van = (SimpleNamespace(cel=Igehely('Préd 7:29')),) if kar else ()
            with mock.patch.object(KH.kh_be, 'tsk_par_szavazatok', return_value=(tsk,)), \
                    mock.patch.object(KH.kh_be, 'b43_karoli_kh', return_value=(van, 0)):
                if igazolt:
                    KH._forras_kapu(self.b, m, ['Préd 7:29'])
                else:
                    with self.assertRaises(KapuHiba, msg=(fajta, tsk, kar)):
                        KH._forras_kapu(self.b, m, ['Préd 7:29'])


class ElvetettUtalas(unittest.TestCase):
    """F241-KI23.26: a sem a Károli-KH megerősített szintje, sem a TSK által nem igazolt utalású jelöltsor nem jelenik
    meg a lapon (sor, indok, összeg); a döntés a közös táblákból számol, a `jeloltek.tsv` utótagja dokumentál."""

    JEL = ' | elvetett_utalas='

    @classmethod
    def setUpClass(cls):
        cls.b = bemenet.Bemenet(kozos.GYOKER)
        cls.konyvek = bemenet.b63_konyvek(cls.b)
        nyers = cls.b._tabla('B04', oszlopok=('id', 'igehely', 'forras_kereses', 'jelolt_tipus'))
        cls.i = {o: nyers.oszlop(o) for o in ('id', 'igehely', 'forras_kereses', 'jelolt_tipus')}
        cls.nyers = nyers
        cls.nyers_db = len(nyers.sorok)
        cls.szurt = D.jeloltnaplo_tabla(cls.b)

    def _ajanlas_sorok(self, tabla):
        """(id, igehely, a jelölés) a kereszthivatkozásból jött előfordulás-sorokra, minden motívumon."""
        for s in tabla.sorok:
            fo = s[self.i['forras_kereses']].split(' | ')[0]
            fo = KB._NAPLO_RX.split(fo.strip())[0].strip()
            if s[self.i['jelolt_tipus']] == 'elofordulas' and KB.ajanlasbol(fo):
                yield s[self.i['id']], s[self.i['igehely']], KB._ajanlas(fo, self.konyvek)

    def test_minden_motivumon_a_karoli_indok_a_kozos_tabla_megerositett_szintjen_all(self):
        from lapgen.szoveg import Igehely
        hibak, motivumok = [], set()
        for mid, hely, a in self._ajanlas_sorok(self.szurt):
            motivumok.add(mid)
            m = KH.ajanlas_miert(a, self.b, Igehely(hely))
            if m.fajta in (KB.AjanlasFajta.KAROLI, KB.AjanlasFajta.TSK_KAROLI) or m.karoli_is:
                vk = D.tartomany_versei(hely)
                if not m.forrasok or not any(KB.karoli_igazolja(self.b, f, vk) for f in m.forrasok):
                    hibak.append((mid, hely, m.fajta.name))
        self.assertEqual(hibak, [])
        self.assertTrue({'ISTENTISZT-001', 'HAMART-001', 'MENNY-001'} <= motivumok, sorted(motivumok))

    def test_a_jeloles_es_a_szamitas_mindket_iranyban_egyezik(self):
        jelolt = {(s[self.i['id']], s[self.i['igehely']]) for s in self.nyers.sorok
                  if self.JEL in s[self.i['forras_kereses']]}
        maradt = {(s[self.i['id']], s[self.i['igehely']], s[self.i['jelolt_tipus']]) for s in self.szurt.sorok}
        kimaradt = {(s[self.i['id']], s[self.i['igehely']]) for s in self.nyers.sorok
                    if (s[self.i['id']], s[self.i['igehely']], s[self.i['jelolt_tipus']]) not in maradt}
        self.assertEqual(jelolt, kimaradt)
        self.assertTrue(jelolt)

    def test_a_kozos_tabla_nem_modosul_es_a_jeloles_az_ajanlast_nem_valtoztatja(self):
        self.assertEqual(len(self.nyers.sorok), self.nyers_db)
        self.assertLess(len(self.szurt.sorok), self.nyers_db)
        jeloltek = 0
        for s in self.nyers.sorok:
            forras = s[self.i['forras_kereses']]
            if self.JEL not in forras:
                continue
            jeloltek += 1
            fo = forras.split(' | ')[0]
            a, b_ = KB._ajanlas(fo, self.konyvek, forras), KB._ajanlas(fo, self.konyvek, forras.split(self.JEL)[0])
            self.assertEqual([getattr(a, m) for m in a.__slots__], [getattr(b_, m) for m in b_.__slots__])
        self.assertTrue(jeloltek)

    def test_egyik_lap_modelljeben_sincs_elvetett_utalas(self):
        from lapgen.bemenet import vizsgalt as V
        for azonosito in ('ISTENTISZT-001', 'HAMART-001'):
            kimaradt = {s[self.i['igehely']] for s in self.nyers.sorok
                        if s[self.i['id']] == azonosito and self.JEL in s[self.i['forras_kereses']]}
            motivum = MotivumId(azonosito)
            helyek = {j.igehely.kod for j in KB.kereszthiv_jeloltek(self.b, motivum)}
            helyek |= {v.igehely.kod for v in V.vizsgalt_sorok(self.b, motivum)}
            helyek |= {j.igehely.kod for j in D.b04_jeloltek(self.b, motivum)}
            self.assertFalse(helyek & kimaradt, azonosito)

    def test_a_3_szakasz_forrascsoportjai_az_igazolo_gyujtemeny_szerint_es_osszeadodnak(self):
        from lapgen.ertekek import VizsgaltCsoport as C
        from lapgen.szamitas import kizart as KZ
        m = KZ.kapu(KZ.szamit(_Korny('ISTENTISZT-001')))
        db = dict(m.forrasok)
        self.assertEqual((db[C.TSK], db[C.KAROLI]), (25, 20))
        self.assertEqual(sum(db.values()), m.egyen + m.csoport + m.nyitva)

    def test_jeloletlen_igazolatlan_sor_kimarad_es_cellaja_nem_keszulhet(self):
        from unittest import mock
        forras = 'Károli-KH ApCsel 2:21'
        with mock.patch.object(KB, 'tsk_par_szavazatok', return_value=((),)), \
                mock.patch.object(KB, 'b43_karoli_kh', return_value=((), 0)):
            self.assertTrue(KB.jelolt_kimarad(self.b, forras, '1Móz 25:21'))
            self.assertFalse(KB.jelolt_kimarad(self.b, 'scan H7121', '1Móz 25:21'))

    def test_a_lap_konyvalakja_a_tsk_illesztest_nem_veszti_el(self):
        # a TSK-tábla a Siralmakat `Sir` alakban tartja, a döntésnapló `JSir` alakban
        from lapgen.szoveg import Igehely
        self.assertTrue(KB.tsk_par_szavazatok(self.b, (Igehely('Ézs 34:11'),), ('JSir 2:8',))[0])


class Indoklas(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.b = bemenet.Bemenet(kozos.GYOKER)

    def test_a_motivum_es_a_strong_hivatkozas_szerkezet(self):
        d = KB._indok(self.b, 'A „x” motívum ([ID: TEREMT-002]) tagja; a rokon H6089 עֶצֶב (ecev) szót', 'Jer 4:23')
        self.assertEqual([x.motivum.kod for x in d if x.motivum is not None], ['TEREMT-002'])
        strong = [x for x in d if x.strong is not None]
        self.assertEqual([(x.strong.kod, x.kezi.ertek) for x in strong], [('H6089', 'עֶצֶב')])

    def test_a_motivum_hivatkozas_az_olvasoi_nev_linkkel(self):
        """MOTIVUM-HIV-AZONOSITO: az indoklás „[ID: …]” hivatkozása a lapon `[<ui_cimke>](<ID>_TUDOMANYOS.md)` alakban áll;
        a nyers azonosító nem látszik (a kiadási kapu `motivum_id.talalatok`, `olvasoi_kapu.MOTIVUM_ID`)."""
        d = KB._indok(self.b, 'A „x” motívum ([ID: TEREMT-002]) tagja', 'Jer 4:23')
        resz = KH.indok_resz(self.b, None, next(x for x in d if x.motivum is not None))
        nev = ''.join(x[1] for x in resz.motivum_nev._szegmensek)
        self.assertTrue(nev)
        sorok = [s for s in szakasz_sorai('HAMART-001') if 'TEREMT-002_TUDOMANYOS.md' in s.szoveg]
        self.assertTrue(sorok, 'a Minősítésben nincs TEREMT-002 hivatkozás')
        for s in sorok:
            self.assertIn('[%s](TEREMT-002_TUDOMANYOS.md)' % nev, s.szoveg)
        self.assertEqual(motivum_id.talalatok(szakasz_sorai('HAMART-001'), 'HAMART-001'), [])

    def test_a_nem_olvasoi_szoveg_megall_nem_tisztit(self):
        for szoveg in ('Antropológiai "általánosítás"', 'DT478: ok', 'a Strong-keresés szerint', 'cella | határ',
                       'forras=valami.md'):
            with self.assertRaises(bemenet.BemenetHiba, msg=szoveg):
                KB._indok(self.b, szoveg, 'Jer 4:23')


class CimkeIsmetles(unittest.TestCase):
    def test_a_teljes_cimke_kifejezett_ismetlese(self):
        self.assertTrue(KB.cimke_tartalom_ismetles(
            'csak tematikus párhuzam, lexikai kapcsolat nélkül',
            'A megállapítás: Csak tematikus párhuzam – lexikai kapcsolat nélkül.'))
        self.assertFalse(KB.cimke_tartalom_ismetles(
            'csak tematikus párhuzam, lexikai kapcsolat nélkül',
            'Csak tematikus párhuzam: van lexikai kapcsolat.'))

    def test_a_szetszort_reszszavak_nem_ismetelnek_allitast(self):
        self.assertFalse(KB.cimke_tartalom_ismetles(
            'a Károli mélység-szava más szót fordít',
            'A Károli „mélyede” szava fordítása valaminek. Az örvény mélységek fordítása.'))
        self.assertFalse(KB.cimke_tartalom_ismetles(
            'csak az egyik szó vagy más szó áll a versben',
            'A héber szópár egy versben áll, a görög szópár nélkül; más szó is szerepel.'))
        from lapgen import szerkezet
        cimke = 'fizikai pusztítás, nem erkölcsi megromlás'
        indok = 'Fizikai pusztítás: a vers leírja az eseményt.'
        self.assertTrue(szerkezet._ismetli(cimke, cimke + ': indoklás'))
        self.assertTrue(szerkezet._ismetli(
            'a formula nincs a versben', 'Nincs meg a formula a versben: indoklás'))

    def test_a_kimeneti_kapu_a_regi_kalibralt_szabalyt_hasznalja(self):
        """A kimeneti kapu (`szerkezet._ismetli`) a régi, kalibrált kezdetszabályt tartja: a címke első két szavának
        egyezése az indoklás elején elnyomja a címkét (a generátoroldali közös szabály ezt nem teszi)."""
        from lapgen import szerkezet
        cimke = 'fizikai pusztítás, nem erkölcsi megromlás'
        indok = 'Fizikai pusztítás: a vers leírja az eseményt.'
        self.assertTrue(szerkezet._ismetli(cimke, indok))

    def test_a_generator_a_regi_kalibralt_cimkeismetlest_hasznalja(self):
        """A generátor (`kereszthiv.cimke_ismetles`) a régi kezdetszabályt tartja, egyezően a kimeneti kapuval: a címke
        első két szavának egyezése az indoklás elején elnyomja a címkét; a közös `cimke_ismetles.elejen` ezt nem tenné."""
        from lapgen import cimke_ismetles, szerkezet
        cimke = 'fizikai pusztítás, nem erkölcsi megromlás'
        indok = 'Fizikai pusztítás: a vers leírja az eseményt.'
        self.assertFalse(cimke_ismetles.elejen(cimke, indok))
        self.assertTrue(KB.cimke_ismetles(cimke, indok))
        self.assertEqual(KB.cimke_ismetles(cimke, indok), szerkezet._ismetli(cimke, indok))

    def test_hn02_a_cimke_nem_ismetlodik(self):
        """HN-02: „A formula nincs a versben: Nincs meg a formula a versben…” — a cellában csak az indoklás áll."""
        self.assertTrue(KB.cimke_ismetles('a formula nincs a versben',
                                          'Nincs meg a formula a versben: sem az ἐπικαλέω (epikaleó) nem áll benne.'))
        self.assertFalse(KB.cimke_ismetles('egy másik motívum tárgya',
                                           'A szív romlottsága a „jécer — a szív romlott hajlama” motívum tárgya, amely önálló tétel'))

    def test_a_lapon_nincs_cimke_ismetles(self):
        for azonosito in kozos.MINTALAPOK:
            for s in szakasz_sorai(azonosito):
                self.assertNotIn('A formula nincs a versben: Nincs meg a formula', lathato(s))


class OkCella(unittest.TestCase):
    @staticmethod
    def _repo(nevek):
        return alap_minirepo(nevek=nevek, jegyzek_sorok=[
            ('B56', 'adat/elutasitasi_okok.tsv', 'okok', 'igen', '-', '-', 'aktiv', '-', '-', 'manual')], tovabbi={
            'adat/elutasitasi_okok.tsv': kozos.tsv(('sorrend', 'id', 'minta', 'cimke', 'megjegyzes'),
                                                   ('1', '*', 'x', 'egy másik motívum tárgya (összesítő sor)', ''))})

    def test_a_cellakezdo_alak_csak_a_kezdobetuben_terhet_el(self):
        for nevek, jo in (([('ok_cella', 'egy másik motívum tárgya', 'Egy másik motívum tárgya', 'x')], True),
                          ([('ok_cella', 'egy másik motívum tárgya', 'Más motívum tárgya', 'x')], False),
                          ([('ok_cella', 'nem létező címke', 'Nem létező címke', 'x')], False)):   # árva sor
            repo = self._repo(nevek)
            try:
                if jo:
                    self.assertEqual(ok_cellaalakok(bemenet.Bemenet(repo.gyoker))['egy másik motívum tárgya'].ertek,
                                     'Egy másik motívum tárgya')
                else:
                    with self.assertRaises(bemenet.BemenetHiba, msg=nevek):
                        ok_cellaalakok(bemenet.Bemenet(repo.gyoker))
            finally:
                repo.torol()


class NeveloSzammal(unittest.TestCase):
    """A „a(z)” névelő számnál a kiejtés szerint (code-review 3.): az 1., az 5., a 10., a 11., a 100., az 1000."""

    def test_szamok(self):
        from lapgen.bemenet.kereszthiv import nevelo_felold
        for be, ki in (('a(z) 1. sor', 'az 1. sor'), ('a(z) 5. sor', 'az 5. sor'), ('a(z) 10. sor', 'a 10. sor'),
                       ('a(z) 11. sor', 'a 11. sor'), ('a(z) 100. sor', 'a 100. sor'), ('a(z) 1000 év', 'az 1000 év'),
                       ('A(z) ige', 'Az ige')):
            self.assertEqual(nevelo_felold(be), ki)


if __name__ == '__main__':
    unittest.main()
