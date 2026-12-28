"""A 4.2 kártya (S3b): a szegmentált idézet műveletei, a lánc lépései kis bemeneten, és a kész lap fajta-térképe.

A HAMART-lapon a héber 4.2 bájtra egyezik a referenciával (a regresszió méri); itt a szabályok állnak: a jelölés
típusos darab, a forrásjavítás csak az idézet betűit cseréli, és jelölés vagy keret belsejébe egyik művelet sem nyúl.
"""
import ast
import html
import io
import os
import re
import tempfile
import unittest
from unittest import mock

import kozos  # noqa: F401  (a sys.path beállítása)
from kozos import MINTALAPOK
from lapgen import fo, konfig, nyom
from lapgen.bemenet import kartya as K
from lapgen.bemenet.jelolt import JelFajta, Jeloles, Jelolt, JeloltHiba, KaroliSzam
from lapgen.megjelenites.md.iro import JELOLES
from lapgen.szoveg import Fajta, Igehely, MotivumId

import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')


def _jelolt(szoveg):
    return Jelolt(szoveg, 'B18', 'szoveg_hu', 'H0000')


def _igehely(kod):
    return Igehely(kod)


class CsonkoltVazlatsor(unittest.TestCase):
    """F241-KI23.26: a hosszvágott vázlatsor nem végződhet magában álló jellel, számnévvel vagy alak nélkül maradt fejjel."""

    def _vagas(self, szoveg):
        s, cs = K.elso_tagmondat(szoveg, csonkit_jel=True)
        self.assertEqual(cs, K.CSONK_TAPADT)
        self.assertTrue(szoveg.find(s) >= 0, s)
        return s

    def test_a_negy_hely(self):
        esetek = (
            ('2 elferdíteni, megrontani, a bölcsesség tárgyesetével Ez 28:17, abszolút használatban = romlottan '
             'cselekedni.', 'elferdíteni, megrontani, a bölcsesség tárgyesetével Ez 28:17'),
            ('a. (korai és leggyakoribb használat) valakinek a nevét (שֵׁם) így és így nevezni, két tárgyesettel: '
             'személyről 1Móz 3:20.', '(korai és leggyakoribb használat) valakinek a nevét (שֵׁם) így és így nevezni'),
            ('Niph`al perfectum 3. hímnemű egyes szám נִקְרָא Jer 4:20 és máshol, 1. egyes szám נִקְרֵאתִי Eszt 4:11 stb.',
             'Niph`al perfectum 3. hímnemű egyes szám נִקְרָא Jer 4:20 és máshol'),
            ('Pu`al (Ezékiel és Ézs^2) perfectum 3. hímnemű egyes szám קֹרָא hívatni, alanya megnev. + személyt vagy '
             'dolgot jelölő ל = neveztetni, Ézs 48:8.',
             'Pu`al (Ezékiel és Ézs^2) perfectum 3. hímnemű egyes szám קֹרָא hívatni'),
        )
        for be, vart in esetek:
            self.assertEqual(self._vagas(be), vart)

    def test_fejezetszam_nelkul_maradt_konyvnev(self):
        self.assertEqual(self._vagas('Pi`el perfectum 3. hímnemű egyes szám שִׁחֵת 2Móz 32:7 és máshol, suffixummal '
                                     'שִׁחֶתְךָ Hós 13:9; 2. hímnemű egyes szám.'),
                         'Pi`el perfectum 3. hímnemű egyes szám שִׁחֵת 2Móz 32:7 és máshol, suffixummal שִׁחֶתְךָ')

    def test_ep_veg_valtozatlan(self):
        self.assertEqual(self._vagas('d. abszolút használatban hívni, megidézni Ámós 7:4 (+ a dolgot jelölő ל), Ézs 22:12 '
                                     '(ua.), 1Sám 3:5-6, Zak 7:13; a többi.'),
                         'abszolút használatban hívni, megidézni Ámós 7:4 (+ a dolgot jelölő ל), Ézs 22:12 (ua.)')

    def test_a_szamnev_jelentese_megmarad(self):
        for szam in ('hét', 'öt', 'négy', 'nyolc'):
            szoveg = 'főnév hímnemű és nőnemű %s (késői héber = bibliai héber; főniciai, pun, nabateus, palmürai)' % szam
            self.assertEqual(self._vagas(szoveg + ' és tovább, hosszan ' + 'x' * 60), 'főnév hímnemű és nőnemű %s' % szam)

    def test_fonev_elotti_szamnev_tovabbra_is_lekerul(self):
        self.assertEqual(self._vagas('valakit így és így nevezni, mindig a teljes nevén szólítani a gyülekezetben, két '
                                     'tárgyesettel.'),
                         'valakit így és így nevezni, mindig a teljes nevén szólítani a gyülekezetben')

    def test_logo_utaloszo_lekerul(self):
        eleje = 'élettelen dolgokról = eltávolíttatni, az elnyomók igája, Ézs 14:25 a rudak a ládából'
        for veg in (', vö.', ', l.', ', mint', ' (vö.'):
            self.assertEqual(self._vagas(eleje + veg + ' 10:27 ' + 'x' * 60), eleje, veg)

    def test_nem_marad_ures(self):
        self.assertTrue(self._vagas('két ' + 'x' * 100))


class SzegmentaltIdezet(unittest.TestCase):
    def test_a_kiemeles_jeloles_darab_az_idezet_valtozatlan(self):
        j = _jelolt('föld 1Móz 2:5, 9; 3:17, 23; 4:2')
        talalt, hiany = K.kiemel(j, [('1Móz 3:17', 'a')], {'1Móz 3:23'}, _igehely)
        self.assertEqual((talalt, hiany), (['a'], []))
        self.assertEqual(j.idezet_szoveg(), 'föld 1Móz 2:5, 9; 3:17, 23; 4:2')
        fajtak = [x.fajta for x in j.jelolesek()]
        self.assertEqual(fajtak, [JelFajta.MARK_NYIT, JelFajta.MARK_ZAR, JelFajta.MARK_NYIT, JelFajta.MARK_ZAR])
        self.assertEqual([x.adat for x in j.jelolesek() if x.adat is not None],
                         [Igehely('1Móz 3:17'), Igehely('1Móz 3:23')])

    def test_az_5moz_konyvnev_is_kiemelheto(self):
        """O66 (Z13): a 4. és 5. számelőtagú könyvnév (5Móz) is könyvnév; a motívum helye kiemelt."""
        j = _jelolt('1Móz 7:11; 5Móz 8:7; 4Móz 20:11')
        K.kiemel(j, [], {'5Móz 8:7', '4Móz 20:11'}, _igehely)
        self.assertEqual([x.adat for x in j.jelolesek() if x.adat is not None],
                         [Igehely('5Móz 8:7'), Igehely('4Móz 20:11')])

    def test_heber_szamozasu_idezet_a_karoli_versre_mutat(self):
        """O66 (F241.Z16): a BDB a héber számozással idéz (Jób 41:24 = Károli 41:32); a kiemelés a héber alakot keresi,
        a jelölés adata a Károli-vers. Az azonos számú Károli-vers (41:24 = MT 41:16) nem kiemelt."""
        j = _jelolt('tenger Jób 41:24; 38:16')
        talalt, hiany = K.kiemel(j, [('Jób 41:24', 'a', 'Jób 41:32')], {'Jób 41:16': 'Jób 41:24', 'Jób 38:16': 'Jób 38:16'},
                                 _igehely)
        self.assertEqual((talalt, hiany), (['a'], []))
        self.assertEqual([x.adat for x in j.jelolesek() if x.adat is not None],
                         [Igehely('Jób 41:32'), Igehely('Jób 38:16')])

    def test_a_thayer_a_karoli_szamozassal_idez(self):
        """O66 (F241.Z16): a Thayer (görög szótár) a Károli/angol számozással idéz („Jóel 2:32-ből”), a BDB a héberrel
        (Jóel 3:5): a Kornyezet a szótár szerint adja a keresőt."""
        from lapgen.bemenet import kartya_lap as KL
        k = KL.Kornyezet.__new__(KL.Kornyezet)
        k.motivum_versek, k.motivum_versek_karoli = {'Jóel 3:5': 'Jóel 2:32'}, {'Jóel 2:32': 'Jóel 2:32'}
        j = _jelolt('ApCsel 2:21 (Jóel 2:32-ből)')
        K.kiemel(j, [], k.versek(KL.SZOTAR_THAYER), _igehely)
        self.assertEqual([x.adat for x in j.jelolesek() if x.adat is not None], [Igehely('Jóel 2:32')])
        j = _jelolt('Jóel 3:5; 2:32')
        K.kiemel(j, [], k.versek(KL.SZOTAR_BDB), _igehely)
        self.assertEqual([x.adat for x in j.jelolesek() if x.adat is not None], [Igehely('Jóel 2:32')])

    def test_utkozesnel_a_megfeleltetett_vers_a_cimke(self):
        """Code-review 5. (F241.Z16): két motívumvers ugyanarra a kereső alakra esik (a Károli 2:32 a tábla szerint
        héber 3:5, a Károli 3:5-nek nincs megfelelése): a címke a táblával megfeleltetett vers, a sorrendtől függetlenül."""
        from lapgen.bemenet import kartya_lap as KL

        class _Konyvek:
            def ismert(self, konyv):
                return True

            def igehely(self, kod):
                return kod

        class _Mt:
            kod = 'Jóel 3:5'

        class _Versmegf:
            def mt_vers(self, hely):
                return (_Mt(), 'tabla') if hely == 'Jóel 2:32' else (None, 'nincs')

        k = KL.Kornyezet.__new__(KL.Kornyezet)
        k.konyvek = _Konyvek()
        for sorrend in (['Jóel 3:5', 'Jóel 2:32'], ['Jóel 2:32', 'Jóel 3:5']):
            self.assertEqual(k._szotari_alak(sorrend, _Versmegf()), {'Jóel 3:5': 'Jóel 2:32'})

    def test_a_jeloles_belsejebe_nem_lehet_beszurni(self):
        j = _jelolt('ab')
        j.beszur(1, Jeloles(JelFajta.KAROLI, None, 'XYZ'))
        with self.assertRaises(JeloltHiba):
            j.beszur(2, K.LRM)          # a „XYZ” jelölés belseje
        j.beszur(4, K.LRM)              # a jelölés után: megengedett
        self.assertEqual(j.idezet_szoveg(), 'ab')

    def test_a_forrasjavitas_jelolesen_at_nem_nyulhat(self):
        j = _jelolt('abcd')
        j.beszur(2, K.LRM)
        with self.assertRaises(JeloltHiba):
            j.javit(1, 4, 'x')

    def test_a_keret_nem_valtozhat(self):
        bek = K.Bekezdes([K.Keret('- **`2` — '), _jelolt('szöveg')])
        with self.assertRaises(JeloltHiba):
            bek.javit(3, 5, '')

    def test_a_rovidites_a_javitott_sorrendben_all_a_feloldassal(self):
        bek = K.Bekezdes([_jelolt('status absolutus ׳ח 1Móz 6:13')])
        K.izolal(bek)
        K.rovidites(bek, 'חָמָס (chámász)', 'ח')
        j = bek.jeloltek()[0]
        self.assertEqual(j.idezet_szoveg(), 'status absolutus ח׳ 1Móz 6:13')
        self.assertEqual([x.fajta for x in j.jelolesek()], [JelFajta.ABBR_NYIT, JelFajta.ABBR_ZAR, JelFajta.LRM])
        self.assertEqual(j.jelolesek()[0].adat.fajta.value, 'cimszo')

    def test_a_karoli_szamozas_jeloles_az_eredeti_szammal(self):
        class B:
            def forrasszoveg(self, b_id, mezo, ertek, hely):
                return (b_id, ertek)
        bek = K.Bekezdes([_jelolt('Péld 12:11; 28:19')])
        K.karoli_szamozas(bek, {('Péld', '12', '11'): ('12', '10')}, (set(), set()), B(), 'H0127')
        j = bek.jeloltek()[0]
        karoli = [x for x in j.jelolesek() if x.fajta is JelFajta.KAROLI]
        self.assertEqual(len(karoli), 1)
        self.assertEqual(karoli[0].adat, KaroliSzam(('B18', 'Péld'), 12, 10, 12, 11))
        self.assertEqual(j.idezet_szoveg(), '; 28:19')

    def test_az_elso_tagmondat_a_forras_reszlete_a_csonk_jel_kulon(self):
        resz, csonk = K.elso_tagmondat('2. a bűn állapota, a bűn vétke 1Móz 18:20; 50:17', csonkit_jel=True)
        self.assertEqual((resz, csonk), ('bűn állapota, a bűn vétke 1Móz 18:20', K.CSONK_SZOKOZZEL))
        self.assertIn(resz, '2. a bűn állapota, a bűn vétke 1Móz 18:20; 50:17')

    def test_a_vazlatsor_szo_kozben_nem_vag(self):
        """F241-KI23.26: a H7121 Niph'al alaksora a „נִקְרֵאתִי” közben vágott, és a csonka szó átírása „nikrét” lett."""
        szoveg = "a" * 40 + ' ' + 'b' * 45 + ' נִקְרֵאתִי Eszt 4:11 és máshol'
        resz, csonk = K.elso_tagmondat(szoveg, csonkit_jel=True)
        self.assertEqual((resz, csonk), ("a" * 40 + ' ' + 'b' * 45, K.CSONK_TAPADT))
        hatar = 'c' * 44 + ' ' + 'd' * 45                       # pont 90 jel, utána szóköz: a teljes szó marad
        self.assertEqual(K.elso_tagmondat(hatar + ' vége', csonkit_jel=True), (hatar, K.CSONK_TAPADT))
        self.assertEqual(K.elso_tagmondat('e' * 95, csonkit_jel=True), ('e' * 90, K.CSONK_TAPADT))    # szóköz nélkül a régi vágás
        self.assertEqual(K.elso_tagmondat('f' * 60 + ', ' + 'g' * 40, csonkit_jel=True)[0], 'f' * 60)

    def test_mas_igetorzs(self):
        """1Móz 6:12 (F241-KI23.26): a Niph'al és a Hiph'il 2 más igetörzs; a fej, a tagolatlan és a más szócikk nem."""
        h2 = ('BDB8615', "Hiph'il/2/-")
        self.assertTrue(K.mas_igetorzs(('BDB8615', "Niph'al/-/-"), h2))
        for sor_k in (('BDB8615', "Hiph'il/1/-"), ('BDB8615', "Hiph'il.A/1/-"), ('BDB8615', 'fej'), ('BDB8615', '-/1/-'),
                      ('BDB1', "Niph'al/-/-")):
            self.assertFalse(K.mas_igetorzs(sor_k, h2), sor_k)

    def test_a_belso_szamlalo_az_irajellel_torlodik(self):
        bek = K.Bekezdes([K.Keret(K.FEJ_KERET), _jelolt('H7451. ra \' I. רַע‎_226 melléknév')])
        bek.kesz = True
        K.belso_jelek_torlese(bek)
        self.assertEqual(bek.jeloltek()[0].idezet_szoveg(), 'I. רַע melléknév')


class ALapon(unittest.TestCase):
    """A kész lap 4.2 sorai: a jelölés-darab nem idézet, az idézet-darab nem sablon (a fajta-térkép)."""
    _lapok = {}

    @classmethod
    def lap(cls, azonosito):
        if azonosito not in cls._lapok:
            cls._lapok[azonosito] = kozos.lap_keszit(azonosito)
        return cls._lapok[azonosito]

    def _kartya_sorai(self, azonosito):
        sorok = self.lap(azonosito).nezetek[konfig.NEZET_TUDOMANYOS]
        ki, bent = [], False
        for s in sorok:
            if s.szoveg.startswith('<!-- APPARATUS-KEZDET'):
                bent = True
            if bent:
                ki.append(s)
            if s.szoveg.startswith('<!-- APPARATUS-VÉGE'):
                bent = False
        return ki

    def test_a_kiemeles_jelolese_sablon_a_vers_idezet(self):
        for azonosito in MINTALAPOK:
            with self.subTest(azonosito):
                sorok = self._kartya_sorai(azonosito)
                self.assertTrue(sorok)
                talalt = 0
                for s in sorok:
                    for kezd, veg, fajta in s.tartomanyok:
                        darab = s.szoveg[kezd:veg]
                        if '<mark class="motivumhely"' in darab:
                            self.assertIs(fajta, Fajta.SABLON, darab)
                            talalt += 1
                        if fajta is Fajta.IDEZET:
                            self.assertNotIn('<mark', darab)
                            self.assertNotIn('<abbr', darab)
                            self.assertNotIn('(héber számozás:', darab)
                        if darab == '‎':
                            self.assertEqual(fajta, JELOLES)
                self.assertGreater(talalt, 0)


    def test_a_csonkolt_glossza_jele_sablon_a_reszlet_idezet(self):
        """E2 (az 5. ellenőrzés): az ISTENTISZT-lap H8034 kártyáján a 70 karakteres csonkolás „…” jele sablon, előtte
        a forrás szó szerinti részlete idézet; a Károli-számozás számai nem idézetek."""
        sorok = self.lap('ISTENTISZT-001').nezetek[konfig.NEZET_TUDOMANYOS]
        talalt = 0
        for s in sorok:
            i = s.szoveg.find('egyfajta halál utáni életet ad, főként…')
            if i < 0:
                continue
            veg = i + len('egyfajta halál utáni életet ad, főként')
            fajtak = {f for kezd, v, f in s.tartomanyok if kezd <= veg < v}
            self.assertEqual(fajtak, {Fajta.SABLON}, s.szoveg)
            fajtak = {f for kezd, v, f in s.tartomanyok if kezd <= i < v}
            self.assertEqual(fajtak, {Fajta.IDEZET}, s.szoveg)
            talalt += 1
        self.assertEqual(talalt, 2)         # az olvasói sor és a summary (a vázlatsor csonkja eddig is sablon volt)
        for azonosito in MINTALAPOK:
            for s in self._kartya_sorai(azonosito):
                for kezd, veg, fajta in s.tartomanyok:
                    if fajta is Fajta.IDEZET:
                        self.assertFalse(s.szoveg[kezd:veg].endswith('…'), s.szoveg)


class Reszletkapu(unittest.TestCase):
    """E2 (az 5. ellenőrzés): a glossza csak a forrás szó szerinti részlete (vagy legfeljebb három részlete) lehet."""

    class _B:
        def forrasszoveg(self, b_id, mezo, ertek, hely):
            return (b_id, ertek)

    def _k(self):
        k = type('K', (), {})()
        k.b = self._B()
        return k

    def _strong(self):
        return type('S', (), {'kod': 'H0001'})()

    def test_a_szo_szerinti_reszlet_egy_resz(self):
        from lapgen.bemenet import kartya_lap as KL
        g = KL._forras_ertek(self._k(), KL.SZOTAR_BDB, self._strong(), 'a föld  színe', 'az a föld színe, 1Móz 2:6')
        self.assertEqual(g, KL.Glossza((('B18', 'a föld színe'),), False))

    def test_a_generator_csonkolasa_jelzo_nem_idezet(self):
        from lapgen.bemenet import kartya_lap as KL
        g = KL._forras_ertek(self._k(), KL.SZOTAR_BDB, self._strong(), 'hosszú meghatározás…',
                             'hosszú meghatározás, amely folytatódik')
        self.assertEqual(g, KL.Glossza((('B18', 'hosszú meghatározás'),), True))
        g = KL._forras_ertek(self._k(), KL.SZOTAR_BDB, self._strong(), 'a forrás …', 'így: a forrás …')
        self.assertEqual(g, KL.Glossza((('B18', 'a forrás …'),), False))

    def test_a_kihagyott_zarojel_ket_reszlet(self):
        from lapgen.bemenet import kartya_lap as KL
        g = KL._forras_ertek(self._k(), KL.SZOTAR_BDB, self._strong(), 'gonosz tervet kigondolni',
                             'חָשַׁב רָעָה gonosz (ártalmas) tervet kigondolni')
        self.assertEqual(g.reszek, (('B18', 'gonosz'), ('B18', 'tervet kigondolni')))

    def test_az_atalakitott_szoveg_megall(self):
        from lapgen.bemenet import kartya_lap as KL
        with self.assertRaises(JeloltHiba):
            KL._forras_ertek(self._k(), KL.SZOTAR_BDB, self._strong(), 'föld terület', 'a terület és a föld')
        self.assertIsNone(KL.reszletek('a b c d', 'a x b x c x d'))


class ElavultThayer(unittest.TestCase):
    """E3 (az 5. ellenőrzés; GK-15, T5): az elavult `sz<n>` Thayer-fordítás munka módban a régi magyar szöveggel, a
    felülvizsgálat jelével áll, és a fordítás-állapotba kerül (kiadási módban a szakasz kapuja megáll:
    `teszt_szocikkek.test_gk15_forditas_allapot`)."""

    @classmethod
    def setUpClass(cls):
        from lapgen import bemenet
        cls.b = bemenet.Bemenet(kozos.GYOKER)
        cls.ny = bemenet.nyelv(cls.b)

    def test_a_thayer_fa_az_elavult_sor_regi_szoveget_adja_jelolve(self):
        from lapgen.bemenet import gerinc as gerinc_be
        from lapgen.szamitas import szocikkek as SZ
        f = SZ._Forrasok(self.b, MotivumId('ISTENTISZT-001'))

        class _ElavultSz9:
            """Szintetikus elavult sor: a G2532 sz9-et a 94af702b (2026-11-30) újrafordította, a táblában ma nincs
            `elavult` állapotú Thayer-sor; az ág működését a valódi sz9 szövegén, elavult állapottal mérjük."""
            def __init__(self, alap):
                self.alap = alap

            def nyers(self, *k):
                r = self.alap.nyers(*k)
                return (r[0], 'elavult') + tuple(r[2:]) if k[3] == 'sz9' and r and r[0] else r

        sz = gerinc_be.gerinc(self.b).thayer_fa('G2532', _ElavultSz9(f.forditasok))[0][0]
        self.assertIn('sz9', sz['elavult'])
        sor = next(x for x in sz['szakaszok'] if x[4] == 'sz9')
        self.assertTrue(sor[2])                         # a régi magyar szöveg áll, nem „fordításra vár”

    def test_a_jel_a_lapmodellben_es_a_lapon(self):
        from lapgen.bemenet import kartya_lap as KL
        from lapgen.megjelenites.md import kartya as md_kartya
        from lapgen.megjelenites.md.iro import Lapiro
        from lapgen.szamitas import kartya as kartya_sz
        from lapgen.szoveg import Strong
        j = Jelolt('régi szöveg', 'B14', 'forditas_hu', Strong('G2532'), True)
        darabok = kartya_sz.darabok(self.b, j)
        self.assertIs(darabok[-1].fajta, JelFajta.FELULVIZSGALAT)
        iro = Lapiro()
        iro.sor(*md_kartya.darabok(self.ny, darabok, None))
        sor = iro.kesz()[0]
        self.assertEqual(sor.szoveg, 'régi szöveg *(a magyar fordítás itt még nem végleges)*')   # s4.p2.jel.felulvizsgalat
        self.assertEqual([f for _k, _v, f in sor.tartomanyok], [Fajta.IDEZET, Fajta.SABLON])
        gl = KL.Glossza((self.b.forrasszoveg('B14', 'forditas_hu', 'régi', Strong('G2532')),), False, True)
        iro = Lapiro()
        iro.sor(md_kartya._gl(self.ny, kartya_sz._g(gl)))
        self.assertEqual(iro.kesz()[0].szoveg, 'régi *(a magyar fordítás itt még nem végleges)*')   # s4.felulvizsgalat

    def test_az_elavult_szakasz_a_forditas_allapotba_kerul(self):
        from lapgen.szamitas import szocikkek as SZ
        from lapgen.szoveg import Strong
        allapot = SZ.ForditasAllapot()
        SZ.elavult_jelez(allapot, Strong('G2532'), type('K', (), {'elavult': ('sz4', 'sz9')})())
        self.assertEqual([t.fajta for t in allapot.tetelek()], [SZ.ForditasFajta.ELAVULT] * 2)


class Arnyekmondat(unittest.TestCase):
    """E1 mechanikus része (az 5. ellenőrzés): a bemeneti réteg keret- és jelölésszövegei a sablontábla mondatának
    árnyékai (a régi lánc mintái a régi bekezdés teljes szövegén futnak). Itt minden árnyék a sablonsor kiírt
    szövegével egyezik; ha a sablon mondata változik, ez a teszt bukik."""

    @classmethod
    def setUpClass(cls):
        from lapgen import bemenet
        cls.b = bemenet.Bemenet(kozos.GYOKER)
        cls.ny = bemenet.nyelv(cls.b)

    def _l(self, szoveg):
        from lapgen.szoveg import Strong, idezet
        return idezet(self.b.forrasszoveg('B18', 'szoveg_hu', szoveg, Strong('H0001')))

    def _s(self, kulcs, **p):
        from lapgen.szoveg import kiiras
        return kiiras(self.ny.s(kulcs, **p)).szoveg

    def test_az_apparatus_keretei(self):
        from lapgen.bemenet import kartya_lap as KL
        from lapgen.szoveg import Strong
        s, l = self._s, self._l
        self.assertEqual(KL._hely(3), s('s4.p2.app.hiv', n=3))
        self.assertEqual(KL._hely(0), s('s4.p2.app.hiv.nincs'))
        self.assertEqual(KL._hely(5, True), s('s4.p2.app.hiv.szakasz', n=5))
        self.assertEqual(KL._summary_cim(['2'], ['föld'], 3),
                         s('s4.p2.app.summary.egy', jel=l('2.'), glossza=l('föld'), hiv=self.ny.s('s4.p2.app.hiv', n=3)))
        self.assertEqual(KL._summary_cim(['2'], [], 0),
                         s('s4.p2.app.summary.egy.ures', jel=l('2.'), hiv=self.ny.s('s4.p2.app.hiv.nincs')))
        for gls, kulcs in ((['a', 'b'], 's4.p2.app.summary.tobb'), (['a', 'b', 'c', 'd', 'e'], 's4.p2.app.summary.tobb.tovabb')):
            self.assertEqual(KL._summary_cim(['1', '2', '3', '4', '5'], gls, 0),
                             s(kulcs, elso=l('1.'), utolso=l('5.'), n=5, glosszak=tuple(l(g) for g in gls[:4])))
        self.assertEqual(KL._summary_cim(['1', '2'], [], 0), s('s4.p2.app.summary.tobb.ures', elso=l('1.'),
                                                                utolso=l('2.'), n=2))
        self.assertEqual(KL._vazlat_keret('2.a').kesz, s('s4.p2.app.vazlat.eleje', jel=l('2.a')))
        eleje = s('s4.p2.app.idezet.eleje')
        uresek = 2 * chr(10)
        self.assertEqual(KL._kibontott_keret('2', 'föld').kesz,
                         s('s4.p2.app.szakasz.cimke', jel=l('2'), cimke=l('föld')) + uresek + eleje)
        self.assertEqual(KL._kibontott_keret('2', None).kesz, s('s4.p2.app.szakasz', jel=l('2')) + uresek + eleje)
        st = Strong('H0001')
        for arami in (False, True):
            ar = '.arami' if arami else ''
            k = KL._fejcim_keretek(7, arami, 'H0001', 1, 2, True)
            self.assertEqual(k[0].kesz, s('s4.p2.app.fejcim%s.eleje' % ar, szam=7))
            self.assertEqual(k[1].kesz, s('s4.p2.app.fejcim%s.vege' % ar, **({} if arami else {'strong': st, 'i': 1, 'n': 2})))
            k = KL._fejcim_keretek(7, arami, 'H0001', 1, 2, False)
            self.assertEqual(k[0].kesz, s('s4.p2.app.fejcim.ures' + ar, szam=7,
                                            **({} if arami else {'strong': st, 'i': 1, 'n': 2})))
        # egy héber szócikk (a többi önálló arámi szó): a sorszám elmarad (DT-F241dnm, ismert 133)
        self.assertEqual(KL._fejcim_keretek(7, False, 'H0001', 1, 1, True)[1].kesz, s('s4.p2.app.fejcim.vege.egy', strong=st))
        self.assertEqual(KL._fejcim_keretek(7, False, 'H0001', 1, 1, False)[0].kesz,
                         s('s4.p2.app.fejcim.ures.egy', szam=7, strong=st))

    def test_a_jelolesek_belso_alakja(self):
        s, l = self._s, self._l
        self.assertEqual(K.FEJ_KERET, s('s4.p2.app.fej.eleje'))
        self.assertEqual(K.NINCS_KAROLI_BELSO, s('s4.p2.jel.nincs_karoli'))
        self.assertEqual('Péld 12:10' + K.KAROLI_BELSO % '12:11',
                         s('s4.p2.jel.karoli.konyv', konyv=l('Péld'), fej=12, vers=10, efej=12, evers=11))
        self.assertEqual('12:10' + K.KAROLI_BELSO % '12:11',
                         s('s4.p2.jel.karoli.fejezet', fej=12, vers=10, efej=12, evers=11))
        self.assertEqual('10' + K.KAROLI_BELSO % '12:11', s('s4.p2.jel.karoli.vers', vers=10, efej=12, evers=11))
        self.assertEqual(K.CSONK_SZOKOZZEL, s('s4.p2.jel.csonk'))
        self.assertEqual(K.CSONK_TAPADT, s('s4.p2.jel.csonk.tapadt'))
        self.assertEqual('föld' + K.CSONK_TAPADT, s('s4.p2.glossza.csonk', glossza=l('föld')))
        kiejtes = self.b.forrasszoveg('B18', 'szoveg_hu', 'adámá', 'H0127')
        self.assertEqual(K.kiejtes_jel(kiejtes).belso, s('s4.p2.jel.kiejtes', kiejtes=l('adámá')))


class TakaritasNyoma(unittest.TestCase):
    """F241: az írásjel-takarítás kiírja, mit törölt; a kiesésre utaló törlés elválik az írásirány okozta írásjeltől,
    és a lap szövege a nyomtól nem változik."""

    def _futtat(self, szoveg):
        bek = K.Bekezdes([K.Keret('- '), _jelolt(szoveg)])
        elotte = bek.szoveg()
        torlesek = K.takaritas(bek)
        # a nyom hiánytalan: a törlésekből a takarított szöveg betűre előáll
        epitett = elotte
        for t in reversed(torlesek):
            self.assertEqual(elotte[t.kezd:t.kezd + len(t.torolt)], t.torolt)
            epitett = epitett[:t.kezd] + t.maradt + epitett[t.kezd + len(t.torolt):]
        self.assertEqual(epitett, bek.szoveg())
        return bek.jeloltek()[0].idezet_szoveg(), [(t.ok, t.torolt.strip(), t.maradt.strip()) for t in torlesek]

    def test_a_kiesesre_utalo_torles(self):
        szoveg, nyom = self._futtat('ApCsel 2:21 (Jóel 2:32-ből ()); ApCsel 9:14')
        self.assertEqual(szoveg, 'ApCsel 2:21 (Jóel 2:32-ből); ApCsel 9:14')
        self.assertEqual(nyom, [(K.TAKARITAS_KIESES, '());', ');')])
        for minta in ('(Kö 512), , , óarámi', 'Ján 16:15; ; ApCsel 3:22', 'arámi לַחְמָא, , mint', 'arab (, ) puha',
                      'arámi אֲסָא, ).', 'arámi שְׁרְב,, , , kiszáradt'):
            self.assertEqual([x[0] for x in self._futtat(minta)[1]], [K.TAKARITAS_KIESES], minta)

    def test_az_irasirany_okozta_irasjel(self):
        szoveg, nyom = self._futtat('arámi שְׁמָא שֵׁם,, továbbá (ellentéte יטב טוב,) Péld 25:20')
        self.assertEqual(szoveg, 'arámi שְׁמָא שֵׁם, továbbá (ellentéte יטב טוב) Péld 25:20')
        self.assertEqual(nyom, [(K.TAKARITAS_IRASIRANY, ',,', ','), (K.TAKARITAS_IRASIRANY, ',)', ')')])

    def test_az_iranyjel_utan_is_heber_szora_tapad(self):
        bek = K.Bekezdes([_jelolt('arámi שֵׁם,, továbbá')])
        K.izolal(bek)
        self.assertEqual([t.ok for t in K.takaritas(bek)], [K.TAKARITAS_IRASIRANY])

    def test_a_keret_szokozevel_kezdodo_futam_az_idezete(self):
        bek = K.Bekezdes([K.Keret('- 1 — '), K.Keret('- 2 — '), _jelolt('(; a) b')])
        self.assertEqual([(t.darab, t.ok) for t in K.takaritas(bek)], [(2, K.TAKARITAS_KIESES)])
        self.assertEqual(bek.szoveg(), '- 1 — - 2 — (a) b')

    def test_eldontetlen_szokoz_es_kodjel(self):
        self.assertEqual(self._futtat('(8:16-17, 9:10-11,).')[1], [(K.TAKARITAS_ELDONTETLEN, ',).', ').')])
        self.assertEqual(self._futtat('görbe ; és Hiph`il, 1231{b}. o.')[1],
                         [(K.TAKARITAS_SZOKOZ, ';', ';'), (K.TAKARITAS_JEL, '`', ''), (K.TAKARITAS_JEL, '{b}', 'b')])
        self.assertEqual(self._futtat('rendes (szöveg), és más; vége.')[1], [])

    def test_a_kiirt_tabla_es_az_osszesites(self):
        bek = K.Bekezdes([_jelolt('a (); b ; c')])
        sorok = [('G1941', 'Thayer', '5.', t) for t in K.takaritas(bek)]
        tabla = [s.split('\t') for s in nyom.takaritas_szoveg(sorok).split('\n')[:-1]]
        self.assertEqual(tuple(tabla[0]), konfig.TAKARITAS_OSZLOPOK)
        self.assertEqual([len(s) for s in tabla], [8, 8, 8])
        self.assertEqual(tabla[1][:4], ['G1941', 'Thayer', '5.', K.TAKARITAS_KIESES])
        self.assertIn('2 törlés, ebből kiesésre utal 1, írásirány 0, eldöntetlen 0, csak szóköz 1, kódjel 0',
                      fo.takaritas_osszesites('X-001', sorok))


class TakaritasBekotes(unittest.TestCase):
    """F241 (#1522): a takarítás törlése a kártyától a `<ID>_takaritas.tsv`-ig eljut, a szakasza jelével. A lapból csak két
    szócikk készül; minden bekezdés kap egy számozott próbatörlést, így a teszt a szótári adat mai hibáitól nem függ."""
    SZAVAK = (('H8034', True), ('G1941', False))

    def test_a_kartya_torlesei_a_mellekfajlba_kerulnek(self):
        from lapgen.szakaszok import Szakaszrend
        from lapgen.szamitas import szocikkek as SZ
        from lapgen.szoveg import Strong
        vart, takaritas = {}, K.takaritas

        def probatorlessel(bek):
            darab = next((i for i, d in enumerate(bek.darabok) if isinstance(d, Jelolt)), None)
            if not darab:       # idézet vagy keret nélküli bekezdés: nincs hova tenni
                return takaritas(bek)
            jel = 'próba-%d' % len(vart)
            vart[jel] = bek.darabok[darab - 1].kesz      # az idézet előtti keret: ebben áll a szakasz jele
            return takaritas(bek) + (K.TakaritasTorles(0, darab, K.TAKARITAS_KIESES, jel, '', '', ''),)

        def szamit(korny):
            f = SZ.forrasok(korny.b, korny.motivum)
            return [SZ._kartyak(f, (Strong(kod),), heber) for kod, heber in self.SZAVAK]

        rend = Szakaszrend()
        rend.bekot('dontesi_ut', szamit, lambda *_a: None)
        with tempfile.TemporaryDirectory(prefix='lapgen_tak_') as ki, \
                mock.patch.object(fo, 'szakaszrend', lambda: rend), mock.patch.object(K, 'takaritas', probatorlessel):
            naplo = io.StringIO()
            self.assertEqual(fo.futtat(kozos.GYOKER, 'ISTENTISZT-001', ki, datum='2026-11-13', ki=naplo), 0, naplo.getvalue())
            with open(os.path.join(ki, konfig.CEL_NEV, konfig.TAKARITAS_FAJLNEV % 'ISTENTISZT-001'), encoding='utf-8') as f:
                tabla = [s.split('\t') for s in f.read().split('\n')[:-1]]
        self.assertEqual(tuple(tabla[0]), konfig.TAKARITAS_OSZLOPOK)
        proba = {s[4]: s for s in tabla[1:] if s[4].startswith('próba-')}
        self.assertTrue(vart)
        self.assertEqual(set(proba), set(vart))
        self.assertEqual({(s[0], s[1]) for s in proba.values()}, {('H8034', 'BDB'), ('G1941', 'Thayer')})
        szakaszok = [(jel, s[2]) for jel, s in proba.items() if s[2] not in ('fej', 'fejcim')]
        self.assertTrue(szakaszok)
        for jel, szakasz in szakaszok:
            self.assertIn(szakasz, vart[jel], jel)


class KodbeliForrasjavitas(unittest.TestCase):
    """DT-F218q, N-F218i: a kártya kódba írt forrásjavításai a `bemenet.kartya.KODBELI_FORRASJAVITASOK` jegyzékben
    állnak (az S9 után javítótáblába kerülnek). A teszt bukik, ha a bemeneti réteg (kartya.py, kartya_lap.py)
    jegyzéken kívüli függvénye írja az idézet betűit (`javit`, `torol_lrm_is`, `futamonkent`, a védett `sub`)."""

    _IRO = ('javit', 'torol_lrm_is', 'futamonkent')

    def _iro_fuggvenyek(self, rel):
        import ast
        fa = kozos.fa(rel)
        ki = set()
        for f in fa.body:                       # csak a modulszintű függvények (a Bekezdes saját metódusai nem)
            if not isinstance(f, ast.FunctionDef):
                continue
            for n in ast.walk(f):
                if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and (
                        n.func.attr in self._IRO or (n.func.attr == 'sub' and any(kw.arg == 'vedett'
                                                                                  for kw in n.keywords))):
                    ki.add(f.name)
        return ki

    def test_minden_kodbeli_forrasjavitas_a_jegyzekben_all(self):
        self.assertEqual(self._iro_fuggvenyek('bemenet/kartya.py'), set(K.KODBELI_FORRASJAVITASOK))
        self.assertEqual(self._iro_fuggvenyek('bemenet/kartya_lap.py'), set())


class HorgonnyalIllesztett(unittest.TestCase):
    """DT1028 (3B): a kibontott, horgonnyal illesztett szakasz (ALVIL-001, H7585 `-/4/-`) megáll-e: nem, jelölés nélkül
    áll, mint az összecsukott ágon (a régi lánc a jelét az új szerkezetű lapról kitörölte, F212 M9)."""

    class _G:
        def cimke_nyers(self, _szotar, _kod, _kk):
            return ''

        def jel(self, _szotar, _kod, kk):
            return ('jel', kk)

    def _k(self):
        k = type('K', (), {})()
        k.g, k.motivum_versek, k.igehely = self._G(), set(), Igehely
        k.versek = lambda _szotar: k.motivum_versek
        k.b = type('B', (), {'forrasszoveg': lambda self, _bid, _mezo, szoveg, _strong: szoveg})()
        return k

    def test_a_kibontott_horgonnyal_szakasz_jeloles_nelkul_all(self):
        from lapgen.bemenet import kartya_lap as KL
        kk = ('BDB8375', '-/4/-')
        p = type('P', (), {'hordozo': {kk}, 'celok': {}})()
        szoveg = 'átvitt értelemben a bűnben való végső lealacsonyodásról'
        ki = KL._szakasz_lista(self._k(), type('S', (), {'kod': 'H7585'})(),
                               [(kk, '4', '4 ' + szoveg, '', 'horgonnyal')], p, {}, {})
        self.assertEqual([e.fajta for e in ki], ['szakasz'])
        self.assertEqual(ki[0].adat[0], ('jel', kk))
        idezet = ki[0].adat[2]
        self.assertEqual(idezet.idezet_szoveg(), szoveg)
        self.assertNotIn('horgony', idezet.idezet_szoveg())
        self.assertEqual(ki[0].adat[1].reszek, (szoveg,))

    def test_a_kesobbi_pelda_nem_lesz_a_kibontott_pont_jelentese(self):
        from lapgen.bemenet import kartya_lap as KL
        kk = ('BDB125', '-/1/-')
        p = type('P', (), {'hordozo': {kk}, 'celok': {}})()
        hu = ('1 egyes szám: úr, gazda (1) emberekre vonatkozóan: '
              'a háztartás felügyelője 1Móz 45:8; ׳הָא ׳י צֻבָאוֺת, korábban Ézs 1:24')
        ki = KL._szakasz_lista(self._k(), type('S', (), {'kod': 'H0113'})(),
                               [(kk, '1', hu, '', 'illeszkedik')], p, {}, {})
        self.assertEqual(ki[0].adat[1].reszek, ('úr, gazda',))
        self.assertEqual(ki[0].adat[2].idezet_szoveg(), hu[2:])


class BdbOlvasoiMorfoGlossza(unittest.TestCase):
    def test_a_pontcim_es_az_olvasoi_sor_ugyanazt_a_forrasglosszát_kapja(self):
        from lapgen.bemenet import kartya_lap as KL

        class G:
            def cimke_nyers(self, _szotar, _strong, _kulcs):
                return ''

            def jel(self, _szotar, _strong, kulcs, prozai=False):
                return kulcs[1]

        class B:
            def forrasszoveg(self, _bid, _mezo, szoveg, _strong):
                return szoveg

        k = type('K', (), {'g': G(), 'b': B(), 'igehely': lambda self, hely: hely})()
        strong = type('S', (), {'kod': 'H0559'})()
        kk = ('BDB559', "Hiph'il/-/-")
        hu = "Hiph\x60il perfectum: kijelenteni, ünnepélyesen elismerni 5Móz 26:17"
        sz = {'bdb_id': kk[0], 'fej': None, 'szakaszok': [(kk, "Hiph\x60il", hu, '', 'illeszkedik')],
              'elavult': set()}
        p = type('P', (), {'vers_pont': [], 'pont_nelkul': [], 'gyenge': {}, 'eros': set(),
                           'hordozo': set(), 'nem_idezett': [], 'tartomanyban': []})()
        sorok, *_ = KL._olvasoi(k, strong, ([sz], {}), p, {})
        self.assertEqual(sorok[0].glossza.reszek, ('kijelenteni, ünnepélyesen elismerni',))


class SzakaszGlosszaAgak(unittest.TestCase):
    """A `_szakasz_glossza` futam-ága és a kibontott pont címe: a `4f67d2b4b` morfo-tartaléka a futam-ágban és a
    kibontott címben is él; a `3e0dbe07b` szűkítése a kibontott címben nem enged tetszőleges alak utáni szót."""

    def test_futam_agi_morfo_glossza_zarojeles_eredet_utan(self):
        from lapgen.bemenet import kartya_lap as KL
        hu = 'Haph`el (óarámi האבד Lzb^205) elpusztítani: imperfectum 2. hímnemű egyes szám אַלתְּֿהוֺבֵד'
        self.assertEqual(KL._szakasz_glossza('Haph`el', '', hu, False), 'elpusztítani')

    def test_futam_agi_morfo_glossza_alaklista_cimkeje_utan(self):
        from lapgen.bemenet import kartya_lap as KL
        hu = 'Hiph`il perfectum: kijelenteni, ünnepélyesen elismerni 5Móz 26:17'
        self.assertEqual(KL._szakasz_glossza('Hiph`il', '', hu, False), 'kijelenteni, ünnepélyesen elismerni')

    def _kibontott(self, jel, hu):
        from lapgen.bemenet import kartya_lap as KL
        kk = ('BDB1', '-/1/-')
        k = HorgonnyalIllesztett()._k()
        p = type('P', (), {'hordozo': {kk}, 'celok': {}})()
        ki = KL._szakasz_lista(k, type('S', (), {'kod': 'H0001'})(), [(kk, jel, hu, '', 'illeszkedik')], p, {}, {})
        return ki[0].adat[1]

    def test_kibontott_cim_nem_veszi_a_kesobbi_alak_utani_szot(self):
        # a szűkítés nélkül (régi `_szakasz_glossza`) a címglossza „mint” lenne
        self.assertIsNone(self._kibontott('Qal', 'Qal perfectum אָחַז 2Móz 15:14; — mint ׳פ gutturális'))

    def test_kibontott_cim_morfo_aga(self):
        cim = self._kibontott('Hiph`il', 'Hiph`il perfectum: kijelenteni, ünnepélyesen elismerni 5Móz 26:17')
        self.assertEqual(cim.reszek, ('kijelenteni, ünnepélyesen elismerni',))


class TiltottFordulat(unittest.TestCase):
    """GK-06 (az 5. ellenőrzés E4 tétele): a tiltott fordulatot tartalmazó kártyaszöveg kimondott hibával megáll."""

    class _B:
        def egyszer(self, _kulcs, epito):
            return epito()

        def _tabla(self, _b_id, oszlopok=()):
            class T:
                def szotarak(self):
                    return [{'magyar_alak': 'melléknéven nevezni', 'minta': r'\bmelléknéven\s+nevez\w*'}]
            return T()

    class _K:
        pass

    def _k(self):
        k = self._K()
        k.b = self._B()
        return k

    def test_a_tiltott_fordulat_megallitja_a_kartyat(self):
        from lapgen.bemenet import kartya_lap as KL
        sz = {'fej': ('fej', '', 'őt melléknéven nevezik', '', ''), 'szakaszok': []}
        with self.assertRaises(JeloltHiba):
            KL._tiltott_kapu(self._k(), type('S', (), {'kod': 'H0001'})(), [sz], KL.SZOTAR_BDB)

    def test_tiltott_fordulat_nelkul_nincs_hiba(self):
        from lapgen.bemenet import kartya_lap as KL
        sz = {'fej': None, 'szakaszok': [(('1', '1'), '1', 'nevet adni neki', '', '')]}
        KL._tiltott_kapu(self._k(), type('S', (), {'kod': 'H0001'})(), [sz], KL.SZOTAR_THAYER)


def _nyitott_alak(strong, forras):
    """Igaz, ha a Strong egy nyitott (visszaállított) helyének `mai_alak`-ja hordozza a forrás-alakot."""
    import unicodedata
    import teszt_bdb_nyitott_seged as NY
    a = unicodedata.normalize('NFD', forras).strip('׳')
    return any(a in unicodedata.normalize('NFD', d['mai_alak'])
               for nyelv in ('angol', 'magyar') for (st, _n), v in NY.cserek(nyelv).items() if st == strong for d in v)


class Gk18BetuJavitas(unittest.TestCase):
    """GK-18 (S9c): a BDB betűjavítása (`pe_mem` / `res_dalet`) mindenütt érvényes. A javítás az adatban van
    (`adat/bdb_szakaszok.tsv`, F241-BDB1): a teljes látható lapon (a kártya, az olvasói pontok, a glosszák) a HAMART-001
    H0127, H2403 és H2555 hibás forrás-alakja egyszer sem áll, a javított igen."""

    PAROK = (('H0127', 'אֶתמִּֿיהָ', 'אֶת־פִּיהָ'),
             ('H0127', '׳מְּנֵי', '׳פְּנֵי'),
             ('H2403', 'תְּכֻמָּ֑ר', 'תְּכֻפָּ֑ר'),
             ('H2403', '׳כמּר', '׳כפּר'),
             ('H2555', 'בְּכַמֵּיהֶם', 'בְּכַפֵּיהֶם'),
             ('H2555', '׳מֹּעַל', '׳פֹּעַל'))

    def test_gk18_a_lapon_csak_javitott_bdb_alak_all(self):
        import unicodedata
        import teszt_vaz
        lapok = [unicodedata.normalize('NFD', teszt_vaz._lathato_szoveg(a)) for a in MINTALAPOK]
        javitott_db = 0
        for strong, forras, javitott in self.PAROK:
            if _nyitott_alak(strong, forras):       # a szerkesztő döntése szerint visszaállított hely: a forrás-alak áll
                continue
            for lap in lapok:
                self.assertNotIn(unicodedata.normalize('NFD', forras), lap, forras)
                javitott_db += lap.count(unicodedata.normalize('NFD', javitott))
        self.assertGreater(javitott_db, 0)

    def test_gk18_a_naplozott_betujavitasok(self):
        """A motívum héber szavainak naplózott forrás-alakja (`naplok/BDB_BEOLVASZTAS_2026-12-22.tsv`, `pe_mem` / `res_dalet`)
        a teljes látható lapon egyszer sem áll. A nem egyértelmű vagy máshol meghagyott forrás-alak kimarad."""
        import os
        import unicodedata
        import teszt_vaz
        from lapgen import bemenet
        from lapgen.bemenet import elofordulas
        with open(os.path.join(kozos.GYOKER, 'naplok', 'BDB_BEOLVASZTAS_2026-12-22.tsv'), encoding='utf-8') as f:
            s = [x.rstrip('\r\n').split('\t') for x in f if not x.startswith('#')]
        jav, tilt = {}, {}
        for d in (dict(zip(s[0], x)) for x in s[1:]):
            if d['hiba'] not in ('pe_mem', 'res_dalet'):
                continue
            a = unicodedata.normalize('NFD', d['forras_alak']).strip('׳')
            if d['allapot'] == 'javitva' and d['javitott_alak']:
                jav.setdefault(d['strong'], {}).setdefault(a, set()).add(
                    unicodedata.normalize('NFD', d['javitott_alak']).strip('׳'))
            else:
                tilt.setdefault(d['strong'], set()).add(a)
        javitott_db = 0
        for azonosito in MINTALAPOK:
            sorok = elofordulas.b03_elofordulasok(bemenet.Bemenet(kozos.GYOKER), MotivumId(azonosito))
            lap = unicodedata.normalize('NFD', teszt_vaz._lathato_szoveg(azonosito))
            for kod in sorted({st.kod for x in sorok for st in x.strongok if st.heber}):
                for forras, javitott in (jav.get(kod) or {}).items():
                    if len(javitott) != 1 or forras in tilt.get(kod, ()) or _nyitott_alak(kod, forras):
                        continue
                    self.assertNotIn(forras, lap, '%s %s' % (azonosito, kod))
                    javitott_db += lap.count(next(iter(javitott)))
        self.assertGreater(javitott_db, 0)


class AtvettTetelek(unittest.TestCase):
    """Az N-F212a tételei közül az S9c-ben a teljes lapon mértek (GK-A10, GK-A12)."""

    @classmethod
    def setUpClass(cls):
        import teszt_vaz
        cls.lap = {a: teszt_vaz._lathato_szoveg(a) for a in MINTALAPOK}

    def test_gk_a10_nincs_csupasz_zarojeles_strong_szam(self):
        """GK-A10: a lapon 0 csupasz, zárójeles Strong-szám („háttere: héberül a kárá (H7121)”); a Strong-szám a
        `<sup class="strong">` jelölésben áll. Kivétel a BDB-szócikk fejcíme, ha a teljes sort az adja (`s4.p2.app.fejcim.*`;
        DT-F241dnm, ismert 133; DT-F241dnz): „**A BDB-szótár 2699. szócikke** *(H2403)*”, címszóval vagy anélkül."""
        import re
        fejcim = re.compile(r'^\*\*A BDB-szótár \d+\. szócikke(?: · [^*\n]+)?\*\* \*\([HG]\d{4}[a-z]?\)\*$', re.M)

        def csupasz(szoveg):
            return re.findall(r'\(\s*[HG]\d{4}[a-z]?\s*\)', fejcim.sub('', szoveg))

        for azonosito, szoveg in self.lap.items():
            self.assertEqual(csupasz(szoveg), [], azonosito)
        # ellenpróba: a mondatba írt szám és a fejcímsor folytatása bukik, a két fejcímalak nem
        self.assertEqual(csupasz('háttere: héberül a kárá (H7121).'), ['(H7121)'])
        self.assertEqual(csupasz('**A BDB-szótár 2699. szócikke** *(H2403)* és a kárá (H7121)'), ['(H2403)', '(H7121)'])
        self.assertEqual(csupasz('**A BDB-szótár 2699. szócikke** *(H2403)*\n**A BDB-szótár 9990. szócikke · I. שֵׁם** *(H8034)*'),
                         [])

    def test_gk_a12_nem_letezo_karoli_vers_jellel_link_nelkul(self):
        """GK-A12: a BDB-hivatkozásból képzett igehely csak akkor link, ha a vers a Károliban létezik. A HAMART-001
        8 esete (N146: a szótár vagy a fordítás könyvnév-hibája) a lapon a „nincs ilyen vers” jellel áll, és egyik sem
        link. (A könyvnév-hiba javítása az N146 tétele.)
        F241 D19: a BDB-hivatkozás javítósorai (F241-D19-BDBHIV) 6 esetet feloldanak (1Sám 3:26 → Ézs 3:26, 1Sám
        26:29 → 1Sám 26:19, Péld 57–59:1 → Zsolt 57–59:1); a jellel 2 marad (Jób 14:23, Jer 12:18).
        F241-BDB (#1283): a Jer 12:18 kétkezes javítósorral Jer 12:13 lett (`adat/szotar_hu_javitas.tsv`, H6975 sz3);
        a jellel 1 marad (Jób 14:23), a Jer 12:18 nem áll a lapon.
        F241-KI16.7 (ki16_7.tsv, H2403 sz5): a Jób 14:23 (a Jób 14 a Károliban 22 versből áll) a „Jób 13:23 (a versben kétszer)”
        elírása volt, javítva; a lapon jellel álló hely nem marad, ezért a jelet egy szerkesztett mondat méri."""
        import re
        szoveg = self.lap['HAMART-001']
        jel = '*(a Károli-fordításban nincs ilyen vers'   # s4.p2.jel.nincs_karoli
        minta = lambda vers: r'(?<![\w:])%s(?![\d])' % re.escape(vers)   # noqa: E731
        for vers in ('Jer 12:18', 'Jób 14:23', '1Sám 3:26', '1Sám 26:29', 'Péld 57:1', 'Péld 58:1', 'Péld 59:1'):
            self.assertIsNone(re.search(minta(vers), szoveg), vers)
        self.assertRegex(szoveg, r'Jób 13:23 \(a versben kétszer\)')
        self.assertEqual(szoveg.count(jel), 0)
        bek = K.Bekezdes([_jelolt('Jób 14:22; Jób 14:23')])
        K.karoli_szamozas(bek, {}, ({'Jób 14:22'}, {'Jób'}), None, 'H2403')
        self.assertEqual([x.fajta for x in bek.jeloltek()[0].jelolesek()], [JelFajta.NINCS_KAROLI])


class SirNemSiralmak(unittest.TestCase):
    """F241-KI23.7: a szótár szövegének „Sir”-je a Sirák fia; a Siralmak „Lam” / „JSir”."""

    def test_sirak_hivatkozas_es_folytatasa_nem_siralmak(self):
        import lexikon_general
        from lapgen.bemenet import kartya
        szoveg = 'Ecclus. שחיתה Sir 30:11: romlottan; (így Sir 42:3; 43:2, 5).'
        for f in (kartya.szotari_hivatkozasok, lexikon_general.szotari_hivatkozasok):
            self.assertEqual([x[1:] for x in f(szoveg)], [])
            self.assertEqual([x[1] for x in f('Zak 9:9; JSir 2:13; Sirach Sir 3:18')], ['Zak', 'JSir'])


class HelyesbitoMegjegyzes(unittest.TestCase):
    """F241-KI23.26 (D94, H8034): a „[helyesen 32:28; a héber számozásban 32:29]” számai nem váltódnak át; a megjegyzés előtti és
    utáni hivatkozás igen, és más alakú szögletes zárójel száma is. Mindkét út: a lapgen kártyája és a `lexikon_general`."""

    TERKEP = {('1Móz', '32', str(v)): ('32', str(v - 1)) for v in range(2, 34)}
    VERSEK = frozenset('1Móz 32:%d' % v for v in range(1, 33))
    MEGJ = '[helyesen 32:28; a héber számozásban 32:29]'

    def _lapgen(self, szoveg):
        class B:
            def forrasszoveg(self, b_id, mezo, ertek, hely):
                return ertek
        bek = K.Bekezdes([_jelolt(szoveg)])
        K.karoli_szamozas(bek, self.TERKEP, (self.VERSEK, {'1Móz'}), B(), 'H8034')
        return bek

    def _utak(self, szoveg):
        """-> {út: a kiírt szöveg}; a lapgen jelölése a `lexikon_general` alakjára írva."""
        import lexikon_general as LG
        return {'lapgen': re.sub('<[^>]+>', '', self._lapgen(szoveg).szoveg()),
                'lexikon_general': re.sub('<[^>]+>', '', LG.karoli_szamozas(
                    szoveg, self.TERKEP, {'versek': self.VERSEK, 'konyvek': {'1Móz'}}))}

    def test_a_megjegyzes_szamai_maradnak(self):
        for ut, ki in self._utak('שִׁמְךָ 1Móz 32:9 %s és máshol; 32:30' % self.MEGJ).items():
            self.assertEqual(ki, 'שִׁמְךָ 1Móz 32:8 (héber számozás: 32:9) %s és máshol; 32:29 (héber számozás: 32:30)' % self.MEGJ, ut)

    def test_a_lapgen_ket_jelolest_ad(self):
        j = self._lapgen('1Móz 32:9 %s; 32:30' % self.MEGJ).jeloltek()[0]
        self.assertEqual([x.adat for x in j.jelolesek() if x.fajta is JelFajta.KAROLI],
                         [KaroliSzam('1Móz', 32, 8, 32, 9), KaroliSzam(None, 32, 29, 32, 30)])

    def test_mas_alaku_zarojel_szama_atvaltodik(self):
        for zarojel in ('[helyesen 32:28]', '[32:28; a héber számozásban 32:29]', '[helyesen 32:28; a héber számozásban 32:29',
                        '[vö. 32:28] [helyesen: 32:29]'):
            for ut, ki in self._utak('1Móz 32:9 ' + zarojel).items():
                self.assertIn('32:27 (héber számozás: 32:28)', ki, (ut, zarojel))

    def test_a_megjegyzes_utani_szam_atvaltodik(self):
        for ut, ki in self._utak('1Móz 32:9 %s 32:28' % self.MEGJ).items():
            self.assertTrue(ki.endswith(self.MEGJ + ' 32:27 (héber számozás: 32:28)'), (ut, ki))


class Thayer(unittest.TestCase):
    """GK-N178 és HN-12 (S9c): a Thayer-kártya szakaszai a javított forrásból; nyers angol Thayer nem kerül a lapra."""

    @classmethod
    def setUpClass(cls):
        from lapgen import bemenet
        cls.b = bemenet.Bemenet(kozos.GYOKER)

    def test_gk_n178_a_15_strong_a_javitott_forrasbol(self):
        """GK-N178: a `javitassal` illesztésű 15 Strong (a Thayer-javítótábla) minden szakaszának szövege a lapgen
        bemenetében a közös `thayer_bemenet.szakaszok` javított szövege, és a beszúrás benne áll (a szakasztáblába
        olvadt, F241-KI23.4; a futásidő nem szúr be)."""
        from thayer_jelolt import thayer_bemenet
        from lapgen.bemenet import gerinc
        szakaszok = gerinc.b20_thayer_szakaszok(self.b)
        self.assertEqual(thayer_bemenet.javitas_olvas(), {})
        beolvadt = thayer_bemenet.beolvasztva_olvas()
        javitott = sorted({st for st, _sz in beolvadt})
        self.assertEqual(len(javitott), 15)
        for st in javitott:
            vart = [x['szoveg'] for x in thayer_bemenet.szakaszok(st)]
            kapott = [' '.join(x for x in (r['jel'], r['szoveg']) if x) for r in szakaszok[st]]
            self.assertEqual(kapott, vart, st)
            for sz in (sz for s, sz in beolvadt if s == st):
                self.assertIn(beolvadt[st, sz], kapott[int(sz) - 1], '%s#%s' % (st, sz))

    def test_hn12_nyers_angol_thayer_nincs_a_lapon(self):
        """HN-12 (N178): a motívum görög szavainak angol Thayer-szakaszai (a forrás szövege) a látható lapon nem
        állnak: a kártya a magyar fordítást adja (fordítás hiányában JeloltHiba, `kartya_lap`)."""
        import teszt_vaz
        from lapgen.bemenet import elofordulas, gerinc
        szakaszok = gerinc.b20_thayer_szakaszok(self.b)
        mert = 0
        for azonosito in MINTALAPOK:
            lap = teszt_vaz._lathato_szoveg(azonosito)
            sorok = elofordulas.b03_elofordulasok(self.b, MotivumId(azonosito))
            for kod in sorted({st.kod for s in sorok for st in s.strongok if not st.heber}):
                for r in szakaszok.get(kod, ()):
                    angol = r['szoveg'].strip()
                    if len(angol) >= 40:
                        mert += 1
                        self.assertNotIn(angol[:40], lap, '%s %s#%s' % (azonosito, kod, r['sorszam']))
        self.assertGreater(mert, 0)


class HelyeinCimke(unittest.TestCase):
    """DT-F241k (F241-K38): a „A motívum helyein:” címke akkor is áll, ha csak tartomány vagy pont nélküli hely van;
    az „egyiket sem idézi” csak akkor, ha a szótár a motívum egyik versét sem idézi."""

    @classmethod
    def setUpClass(cls):
        from lapgen import bemenet
        cls.ny = bemenet.nyelv(bemenet.Bemenet(kozos.GYOKER))

    def _sor(self, helyein=(), nem_idezett=(), tartomanyban=(), pont_nelkul=(), nem_idezett_tartomanyban=(),
             tartomany_helyek=None):
        import types
        from lapgen.megjelenites.md import kartya as md_kartya
        from lapgen.megjelenites.md.iro import Lapiro
        if tartomany_helyek is None:
            tartomany_helyek = tuple(self._tartomany(v) for v in tartomanyban)
        k = types.SimpleNamespace(helyein=helyein, nem_idezett=nem_idezett, tartomanyban=tartomanyban,
                                  pont_nelkul=pont_nelkul, nem_idezett_tartomanyban=nem_idezett_tartomanyban,
                                  tartomany_helyek=tartomany_helyek)
        iro = Lapiro()
        md_kartya._helyein(iro, self.ny, k)
        return iro.kesz()[0].szoveg

    def test_k55_tartomany_nem_idezett_verse(self):
        """F241-K55 (D23): a tartomány nem idézett verse a tartomány nevével áll, nem külön helyként."""
        from lapgen.szoveg import Igehely
        sor = self._sor(nem_idezett_tartomanyban=((Igehely('Gal 3:13-14'), Igehely('Gal 3:14')),))
        self.assertIn('A szótár a Gal 3:13-14 tartomány 14. versét nem idézi.', sor)
        self.assertNotIn('nem idézi: Gal 3:14', sor)

    def test_csak_pont_nelkul(self):
        sor = self._sor(pont_nelkul=(_igehely('1Móz 2:7'),))
        self.assertTrue(sor.startswith('**A motívum helyein:**'), sor)
        self.assertNotIn('egyiket sem idézi', sor)
        self.assertIn('A szótár idézi a verset', sor)

    @staticmethod
    def _tartomany(vers, tartomany='1Móz 2:6-7', jel='4.', glossza='a föld színe', szocikk=0):
        from lapgen.szamitas.kartya import PontFajta, PontNev, TagoltGlossza, TartomanyHely
        from lapgen.szoveg import Igehely, proza, Kezi
        nev = PontNev(PontFajta.SZAKASZ, szocikk, False, proza(Kezi(jel, 'teszt')), False,
                      TagoltGlossza((proza(Kezi(glossza, 'teszt')),)) if glossza is not None else None)
        return TartomanyHely((vers,), Igehely(tartomany), nev)

    def test_csak_tartomanyban(self):
        sor = self._sor(tartomanyban=(_igehely('1Móz 2:7'),))
        self.assertTrue(sor.startswith('**A motívum helyein:**'), sor)
        self.assertNotIn('egyiket sem idézi', sor)
        self.assertIn('verstartomány', sor)

    def test_tartomany_a_pontjaval_ki16_6(self):
        """F241-KI16.6 F-TART (DT-F241kga, a szerkesztő: „Igen, mindhárom”): a tartomány (a lap kötőjelével) és a
        pontja megnevezve, a régi „jelentésponthoz nem köthető” helyett; több szócikknél a szócikk is."""
        v = _igehely('1Móz 2:7')
        sor = self._sor(tartomanyban=(v,), tartomany_helyek=(self._tartomany(v),))
        self.assertIn('Csak az 1Móz 2:6-7 verstartomány részeként idézi, a 4. pontnál (a föld színe): 1Móz 2:7.', sor)
        self.assertNotIn('jelentésponthoz nem köthető', sor)
        sor = self._sor(tartomanyban=(v,), tartomany_helyek=(self._tartomany(v, jel='Qal 2.c', glossza='hívni',
                                                                              szocikk=1),))
        self.assertIn('az első szócikk Qal 2.c pontjánál (hívni): 1Móz 2:7.', sor)
        from lapgen.szoveg import SablonHiba
        with self.assertRaises(SablonHiba):    # meghatározás nélküli pontra nincs jóváhagyott mondat
            self._sor(tartomanyban=(v,), tartomany_helyek=(self._tartomany(v, glossza=None),))

    def test_csak_nem_idezett_megtartja_az_ures_sort(self):
        sor = self._sor(nem_idezett=(_igehely('1Móz 2:7'),))
        self.assertIn('egyiket sem idézi', sor)
        self.assertIn('A szótár nem idézi:', sor)

    def test_minden_ures(self):
        self.assertEqual(self._sor(), '**A motívum helyein:** a szótár egyiket sem idézi.')

    def test_helyein_es_pont_nelkul_egy_cimke(self):
        import types
        from lapgen.szamitas.kartya import PontFajta
        nev = types.SimpleNamespace(fajta=PontFajta.CSAK_ALAKKENT, szocikk_sorszam=None, bizonytalan=())
        cs = types.SimpleNamespace(versek=(_igehely('1Móz 1:1'),), nevek=(nev,))
        sor = self._sor(helyein=(cs,), pont_nelkul=(_igehely('1Móz 2:7'),))
        self.assertEqual(sor.count('**A motívum helyein:**'), 1, sor)
        self.assertNotIn('egyiket sem idézi', sor)


class KetesPont(unittest.TestCase):
    """Z13, O36 (D55 7.): a kétes jelentéspont egy predikátum; a kártya gyenge jelölése és a 2. tábla jegyzete is ezt
    olvassa, a jegyzet két ága az ok szerint."""

    def test_a_ket_ag_es_a_biztos_sor(self):
        from lapgen.ertekek import PontKetesseg
        self.assertIsNone(K.ketes_pont({'bizonyossag': 'biztos'}))
        self.assertIs(K.ketes_pont({'bizonyossag': 'ketes:jp_tanu_elter'}), PontKetesseg.TANU)
        self.assertIs(K.ketes_pont({'bizonyossag': 'ketes:jp_tanu_sefaria'}), PontKetesseg.TANU)
        for ok in ('jp_illesztes', 'jp_hatar', 'jp_tavol'):
            self.assertIs(K.ketes_pont({'bizonyossag': 'ketes:' + ok}), PontKetesseg.ILLESZTES)
        self.assertEqual(K.bizonytalan_kodok({'bizonyossag': 'ketes:jp_hatar'}), [K.BIZONYTALAN_PONT])


class SajatCimszoAlSzocikknek(unittest.TestCase):
    """D23 BDB-ROVIDITES-MAGYARAZAT: az al-szócikk rövidítése a saját címszavát nevezi, ha a mássalhangzók eltérnek,
    vagy ha az al-szócikk arámi (ISTENTISZT H8034: a 9963. szócikk שֻׁם, nem a Strong-szintű שֵׁם)."""

    def test_arami_azonos_massalhangzokkal_sajat_cimszo(self):
        from lapgen.bemenet import kartya_lap as KL
        self.assertTrue(KL.sajat_cimszo_kell('שֻׁם', True, 'שֵׁם'))

    def test_nem_arami_azonos_massalhangzokkal_strong_cimszo(self):
        from lapgen.bemenet import kartya_lap as KL
        self.assertFalse(KL.sajat_cimszo_kell('שֻׁם', False, 'שֵׁם'))

    def test_eltero_massalhangzok_sajat_cimszo(self):
        from lapgen.bemenet import kartya_lap as KL
        self.assertTrue(KL.sajat_cimszo_kell('רָעָה', False, 'רַע'))


class BdbJelekFeloldasa(unittest.TestCase):
    """F241-KI16 (D7): a BDB-szövegben álló tudós-, kiadás- és szövegtanú-jelek feloldása ugyanabból a jelmagyarázatból
    (`eszkozok/olvaso_szerver/konfig/bdb_jelek.tsv`, B84), mint az olvasó-szerveren: a lap `<abbr class="rovidites"
    title="feloldás">jel</abbr>` jelölést kap, az olvasó határ-szabályával; a forrásjelek csak zárójelben."""

    @classmethod
    def setUpClass(cls):
        from lapgen import bemenet
        from lapgen.bemenet import bdb_jelek as BJ
        cls.BJ = BJ
        cls.b = bemenet.Bemenet(kozos.GYOKER)
        cls.ny = bemenet.nyelv(cls.b)
        cls.jelek = BJ.b84_bdb_jelek(cls.b)
        cls.tabla = {}
        ut = os.path.join(kozos.ESZKOZOK, 'olvaso_szerver', 'konfig', 'bdb_jelek.tsv')
        with open(ut, encoding='utf-8') as f:
            fej = None
            for sor in f.read().split('\n'):
                if not sor or sor.startswith('#'):
                    continue
                mezok = sor.split('\t')
                if fej is None:
                    fej = mezok
                    continue
                cls.tabla[mezok[0]] = dict(zip(fej, mezok))

    def _abbr(self, jel):
        return '<abbr class="rovidites" title="%s">%s</abbr>' % (html.escape(self.tabla[jel]['feloldas'], quote=True), jel)

    def _lap(self, szoveg, szakszavak=False, ketszer=False):
        from lapgen.megjelenites.md import kartya as md_kartya
        from lapgen.megjelenites.md.iro import Lapiro
        from lapgen.szamitas import kartya as kartya_sz
        j = _jelolt(szoveg)
        bek = K.Bekezdes([j])
        if szakszavak:
            K.szakszavak(bek)
        K.bdb_jelek(bek, self.jelek)
        if ketszer:
            K.bdb_jelek(bek, self.jelek)
        iro = Lapiro()
        iro.sor(*md_kartya.darabok(self.ny, kartya_sz.darabok(self.b, j), lambda: None))
        return iro.kesz()[0].szoveg

    def test_a_tudos_jel_a_jelmagyarazat_feloldasaval(self):
        a = self._abbr
        self.assertEqual(self._lap('We Kl. Proph. 1'), a('We') + ' Kl. Proph. 1')
        self.assertEqual(self._lap('vö. We; Co.'), 'vö. ' + a('We') + '; ' + a('Co') + '.')

    def test_a_kiadas_jele_a_cimszonal(self):
        self.assertEqual(self._lap('Jastr a címszónál'), self._abbr('Jastr') + ' a címszónál')

    def test_a_szovegtanu_sor(self):
        a = self._abbr
        self.assertEqual(self._lap('< Septuaginta Dy Che Gr'),
                         '< Septuaginta ' + a('Dy') + ' ' + a('Che') + ' ' + a('Gr'))

    def test_a_hatar_a_magyar_de_es_a_szo_belseje_nem_jeloldik(self):
        self.assertNotIn('De', self.tabla)
        for szoveg in ('De a szó; Weiss, Wetstein, Driver, xChe, Dyck, Th2, Hebe, Wé', 'a De-vel, Thesz és Chee'):
            with self.subTest(szoveg):
                self.assertEqual(self._lap(szoveg), szoveg)
        self.assertEqual(self._lap('Thes-szel'), self._abbr('Thes') + '-szel')

    def test_a_forrasjel_csak_zarojelben_jeloldik(self):
        a = self._abbr
        self.assertEqual(
            self._lap('a J és E szerint (J); (mind P); (mindkettő J E); P szerint'),
            'a J és E szerint (' + a('J') + '); (mind ' + a('P') + '); (mindkettő ' + a('J') + ' ' + a('E') + '); P szerint')

    def test_a_meglevo_jeloles_nem_duplazodik(self):
        szoveg = 'status absolutus; constructus; (P; We) és (P) a J-ben, absolutus'
        for ketszer in (False, True):
            lap = self._lap(szoveg, szakszavak=True, ketszer=ketszer)
            self.assertEqual(lap.count('<abbr'), lap.count('</abbr>'))
            self.assertIsNone(re.search(r'<abbr[^>]*>[^<]*<abbr', lap), lap)
            # a „status absolutus” egyszer, a P a zárójelben egyszer, a We egyszer jelölt
            self.assertEqual(len(re.findall(r'>status absolutus</abbr>', lap)), 1, lap)
            self.assertEqual(len(re.findall(r'>We</abbr>', lap)), 1, lap)
            self.assertEqual(len(re.findall(r'>P</abbr>', lap)), 2, lap)

    def test_amit_a_lapgen_mar_maga_felold_az_marad(self):
        for szoveg in ('Kt Qr ᵐ5 ᵑ6', 'ketív keré Septuaginta'):
            self.assertNotIn('<abbr', self._lap(szoveg))

    def test_a_hianyzo_jelet_nem_talal_ki_a_lapgen(self):
        for jel in ('Hu', 'Lo', 'Gu', 'Ri', 'Sam', 'De'):
            self.assertNotIn(jel, self.tabla)
        self.assertNotIn('<abbr', self._lap('Hu Lo Gu Ri Sam De'))

    def test_az_attributum_escape_helyes(self):
        self.assertEqual(self.BJ.attr_escape('A "B" & <C>'), 'A &quot;B&quot; &amp; &lt;C&gt;')
        for jel in self.jelek:
            self.assertEqual(jel.feloldas.ertek, html.escape(self.tabla[jel.jel]['feloldas'], quote=True))

    def test_a_jegyzek_minden_jelet_hoz_az_olvaso_tablajabol(self):
        self.assertEqual([j.jel for j in self.jelek], list(self.tabla))

    def test_a_hatar_szabalya_azonos_az_olvasoeval(self):
        with open(os.path.join(kozos.ESZKOZOK, 'olvaso_szerver', 'blokkok.py'), encoding='utf-8') as f:
            fa = ast.parse(f.read())
        # Az érték számított, ezért a hozzárendelés kifejezését értékeljük ki.
        (kif,) = [n.value for n in fa.body if isinstance(n, ast.Assign)
                  and [getattr(t, 'id', None) for t in n.targets] == ['_HATAR']]
        ertek = eval(compile(ast.Expression(kif), 'blokkok.py', 'eval'),
                     {'__builtins__': {}, '_KARTYA': K})
        self.assertEqual(K._BDB_HATAR, ertek)

    def test_az_olvasoi_alak_a_lapgen_szovegevel_vagy_hiba(self):
        from lapgen.bemenet.jegyzek import BemenetHiba
        jel = self.BJ.BdbJel('Zz', self.b.forrasszoveg('B84', 'feloldas', 'valami', 'Zz'), 'szerző', 'ZZ')
        with self.assertRaises(BemenetHiba):
            K.bdb_jelek(K.Bekezdes([_jelolt('Zz')]), (jel,))
        K.bdb_jelek(K.Bekezdes([_jelolt('Zz')]),
                    (self.BJ.BdbJel('ᵐ5', self.b.forrasszoveg('B84', 'feloldas', 'LXX', 'ᵐ5'), 'szövegtanú', 'LXX'),))

    def test_a_mu_jele_a_ket_utan_nem_szerzo(self):
        """E3: „Szerző^Mű” — a `^` utáni jel művet jelöl (Dr^Sm = Driver: Notes on Samuel), nem szerzőt."""
        a = self._abbr
        self.assertEqual(self._lap('Dr^Sm 12; Bu^RS; Lag^Symm'), a('Dr') + '^Sm 12; ' + a('Bu') + '^RS; ' + a('Lag') + '^Symm')
        self.assertEqual(self._lap('Hultsch^Gr. és Brock^Syr. Gr. § 76'), 'Hultsch^Gr. és Brock^Syr. Gr. § 76')
        self.assertEqual(self._lap('Che^Ézs 23:1'), a('Che') + '^Ézs 23:1')

    def test_a_mu_jele_a_csere_elott_latszik(self):
        from lapgen.bemenet import kartya_lap as KL
        from lapgen.szoveg import Strong
        bek = K.Bekezdes([_jelolt('Dr^Sm 12 We')])
        kartya = KL.Kartya(Strong('H0001'), KL.SZOTAR_BDB, (), (), (), (), (), (KL.AppElem('fej', bek),), ())
        KL.kiejtes_menet([kartya], set(), None, self.jelek)
        self.assertEqual(bek.szoveg(), '<abbr title="Dr">Dr</abbr> Sm 12 <abbr title="We">We</abbr>')

    def test_a_ponttal_irt_alakok(self):
        a = self._abbr
        self.assertEqual(self._lap('Aq Symm. és Co, vö. Sm.; ᵑ7 Syr.; Hpt., Gr'),
                         a('Aq') + ' ' + a('Symm') + '. és ' + a('Co') + ', vö. ' + a('Sm') + '.; ᵑ7 ' + a('Syr') + '.; '
                         + a('Hpt') + '., ' + a('Gr'))
        self.assertEqual(self._lap('a sistrum (Gr. σεῖστρον)'), 'a sistrum (Gr. σεῖστρον)')
        # a „Th.” folyóirat- és névrész, a „Syr.” mű- és nyelvtancím, ha nem szövegtanú-jel előzi meg (F241-KI16-J1)
        for szoveg in ('ZWiss. Th. xxx (1887)', 'für Th. Nöldeke (1906', 'Cast Lex. Syr.), vagy', 'Syr. Gr. § 280 M'):
            with self.subTest(szoveg=szoveg):
                self.assertNotIn('title="O. Thenius', self._lap(szoveg))
                self.assertNotIn('title="szír', self._lap(szoveg))

    def test_a_magyar_ki_kerdoszo_nem_kimhi(self):
        """E2: a „Ki” kérdőszó a magyar szövegben („Ki a dicsőség királya?”), nem D. Kimhi."""
        for szoveg in ('Zsolt 24:8 Ki a dicsőség királya ?', '(vagy: Ki Isten?) rajtam', "'Ki (emphaticus) hát a dicsőség",
                       '(Ki olyan, mint Isten ? vö.', '(Ki az, ami Isten ? asszír', '2 Ki-, görög ἐκ', 'Ki teszi némává'):
            with self.subTest(szoveg):
                self.assertEqual(self._lap(szoveg), szoveg)
        a = self._abbr
        self.assertEqual(self._lap('AE Ki Thes; Ki szerint; vö. Ki a szónál'),
                         a('AE') + ' ' + a('Ki') + ' ' + a('Thes') + '; ' + a('Ki') + ' szerint; vö. ' + a('Ki') + ' a szónál')

    def test_a_szamaritanus_jel_nem_heber_karakter(self):
        """E1: a ⅏ (U+214F) nincs a héber blokkokban: jelölendő."""
        self.assertIn('⅏', self.tabla)
        self.assertEqual(self._lap('⅏ 1Móz 4:8'), self._abbr('⅏') + ' 1Móz 4:8')

    def test_a_feloldas_hivasonkent_a_mostani_jelekbol_jon(self):
        """E4: a gyorsítótár csak a mintát tartja; két egyenlő értékű, de különböző jelsor (pl. festett Bemenet) saját
        feloldás-objektumát kapja."""
        from lapgen import bemenet
        masik = self.BJ.b84_bdb_jelek(bemenet.Bemenet(kozos.GYOKER))
        self.assertIsNot(masik, self.jelek)
        self.assertEqual(masik, self.jelek)
        for jelek in (self.jelek, masik, self.jelek):
            bek = K.Bekezdes([_jelolt('We')])
            K.bdb_jelek(bek, jelek)
            hasznalt = bek.jeloltek()[0].jelolesek()[0].adat.cimszo
            self.assertIs(hasznalt, next(j.feloldas for j in jelek if j.jel == 'We'))

    def test_a_kiejtes_menet_csak_a_bdb_kartyat_jeloli(self):
        from lapgen.bemenet import kartya_lap as KL
        from lapgen.szoveg import Strong
        sorok = {}
        for szotar in (KL.SZOTAR_BDB, KL.SZOTAR_THAYER):
            bek = K.Bekezdes([_jelolt('ᵐ5 We')])
            sorok[szotar] = bek
            kartya = KL.Kartya(Strong('H0001'), szotar, (), (), (), (), (), (KL.AppElem('fej', bek),), ())
            KL.kiejtes_menet([kartya], set(), None, self.jelek)
        self.assertEqual(sorok[KL.SZOTAR_BDB].szoveg(), 'Septuaginta <abbr title="We">We</abbr>')
        self.assertEqual(sorok[KL.SZOTAR_THAYER].szoveg(), 'Septuaginta We')


if __name__ == '__main__':
    unittest.main()
