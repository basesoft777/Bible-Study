#!/usr/bin/env python
"""A magyar BDB-szakaszillesztés F144-es szabályainak tesztjei (eszkozok/bdb_jelolt/hu_illeszt.py, DT-F144a):
R2 (a vesszős kötetszámú siglum utáni számsor nem jelölő), R4 (a törzsnév a forrás szerinti előfordulás-indexéhez kötődik),
R3x (a sor első jelölője nem kötődhet a következő sor törzsneve mögé), és a részleges frissítés fejléc-jelölése.

Futtatás: python eszkozok/bdb_jelolt/teszt_hu_illeszt.py   (a „Valos” osztály az adat/bdb_szakaszok.tsv-t és az
adat/forditasok.tsv-t olvassa: H0001, H2199 (b), H7043 (c, R3x), H3499 (a)).
"""
import os
import sys
import unittest

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ITT)
import hu_illeszt as hi  # noqa: E402


def sor(jel, szoveg, jelolo='point'):
    return {'jel': jel, 'jelolo': jelolo, 'szoveg': szoveg}


class Szabalyok(unittest.TestCase):
    def test_r2_vesszos_siglum(self):
        # H0001: „Sabean אב CIS^iv, 1, 37 1. 2 és mások” — a számsor a kötet lapszáma, nem jelölő
        hu = 'szabeus אב CIS^iv, 1, 37 1. 2 és mások; — 1 az egyén atyja 1Móz 2:24'
        poz = [p for p, j in hi.magyar_jelolok(hu) if j in ('1', '2')]
        self.assertEqual(poz, [hu.index('1 az egyén')])
        # a pontos kötetszámú siglum (4) változatlan, és a siglum nélküli számsor jelölő marad
        self.assertIn('2', [j for _, j in hi.magyar_jelolok('esetleg Che^Hpt. 2 nyomorúságban')])

    def test_r4_torzs_elofordulas_index(self):
        # a forrás egyszer említi a Hiph'ilt a sor előtt, ezért a jelölő a magyar második előfordulásához kötődik
        sorok = [sor('', 'x', 'fej'),
                 sor('Qal', 'cry; compare Hiph`il below'),
                 sor('Hiph`il', 'call out Judg 4:10')]
        hu = 'fej. Qal kiált; vö. a lenti Hiph`il. Hiph`il kihív Bír 4:10'
        e = hi.strong_illeszt(sorok, hu)[0]
        self.assertEqual(e[2][:3], ['illeszkedik', "T:Hiph'il", hu.rindex('Hiph`il')])

    def test_r4_index_nelkul_a_regi_viselkedes(self):
        # ha a forrás előtt nincs azonos törzsnév, az első előfordulás a kurzortól (a régi viselkedés)
        sorok = [sor('', 'x', 'fej'), sor('Hiph`il', 'call out Judg 4:10')]
        hu = 'fej. Hiph`il kihív Bír 4:10'
        self.assertEqual(hi.strong_illeszt(sorok, hu)[0][1][2], hu.index('Hiph`il'))

    def test_r3x_kovetkezo_torzs_moge_nem(self):
        # H7043-szerű: a „3” jelölő a magyarban csak a következő sor Pu`alja után (a ragozás személye) állna,
        # ezért a sor elakad, és a horgony-lépés a fejezet:versnél köti; a Pu`al a saját helyére kerül
        sorok = [sor('', 'x', 'fej'),
                 sor('3', 'with accusative Gen 8:21'),
                 sor('Pu`al', 'Imperfect 3 masculine singular Isa 65:20')]
        hu = 'fej. a dolog tárgyesetével 1Móz 8:21. Pu`al imperfectum 3. hímnemű egyes szám Ézs 65:20'
        e = hi.strong_illeszt(sorok, hu)[0]
        self.assertEqual(e[1][0], 'horgonnyal')
        self.assertEqual(e[2][:3], ['illeszkedik', 'T:Pu`al'.replace('`', "'"), hu.index('Pu`al')])

    def test_r3x_nem_kozvetlen_kovetkezo_torzs_moge_nem(self):
        # F241 (7) d): a „3” jelölő a magyarban csak a Pu`al (a nem közvetlenül következő törzsnév-sor) után állna; szűrt módban
        # ezért elakad, és a horgony-lépés köti; a köztes „4” és a Pu`al a saját helyére kerül
        sorok = [sor('', 'x', 'fej'),
                 sor('3', 'with accusative Gen 8:21'),
                 sor('4', 'plain Gen 9:1'),
                 sor('Pu`al', 'Isa 65:20')]
        hu = 'fej. a dolog tárgyesetével 1Móz 8:21. 4 más 1Móz 9:1. Pu`al imperfectum 3. hímnemű egyes szám Ézs 65:20'
        e = hi.strong_illeszt(sorok, hu)[0]
        self.assertEqual(e[1][0], 'horgonnyal')
        self.assertEqual(e[2][::2], ['illeszkedik', hu.index('4 más')])
        self.assertEqual(e[3][::2], ['illeszkedik', hu.index('Pu`al')])

    def test_nyelvtani_poziciok_prezentacios_alak(self):
        # F241 (7) a): a prezentációs alakú שׁ is héber betű a személyjel után; a valódi jelölő („2 többes szám: urak”) nem személyjel
        hu = 'ige perfectum 1. egyes szám \uFB2Aוב; 2 többes szám: urak'
        self.assertEqual(hi.nyelvtani_poziciok(hu), {hu.index('1. egyes')})

    def test_reszleges_jeloles_megmarad(self):
        # a korábbi részleges frissítés jelölése megmarad, az azonos Strong-halmazé cserélődik (ismételhető)
        fej = ('# GENERÁLT: x --ts 2026-10-18 — y.' + hi.RESZLEGES + ' H8034 (--strong, ts=2026-10-29; a, b); a többi.',
               '# forras: z', 'strong\tsorszam\tx')
        regi = '\n'.join(fej + ('H0001\t1\ta', 'H8034\t1\tb')) + '\n'
        uj = hi.reszleges_szoveg(regi, [['H0001', '1', 'A']], {'H0001'}, '2026-11-01')
        elso = uj.split('\n')[0]
        self.assertIn(hi.RESZLEGES + ' H8034 (--strong, ts=2026-10-29;', elso)
        self.assertIn(hi.RESZLEGES + ' H0001 (--strong, ts=2026-11-01;', elso)
        self.assertEqual(hi.reszleges_szoveg(uj, [['H0001', '1', 'A']], {'H0001'}, '2026-11-01'), uj)


class Valos(unittest.TestCase):
    """A javított szócikkek a mai adaton (adat/bdb_szakaszok.tsv + adat/forditasok.tsv, csak olvasva)."""

    @classmethod
    def setUpClass(cls):
        with open(hi.TABLA, encoding='utf-8', newline='') as f:
            s = f.read().split('\n')
        fej = s[2].split('\t')
        cls.tab = {}
        for x in s[3:]:
            if x:
                d = dict(zip(fej, x.split('\t')))
                cls.tab.setdefault(d['strong'], []).append(d)
        cls.ford = hi.forditasok()

    def _sor(self, st, sorszam):
        sorok, hu = self.tab[st], self.ford[st]['forditas_hu']
        e = hi.strong_illeszt(sorok, hu)[0]
        i = next(i for i, x in enumerate(sorok) if x['sorszam'] == sorszam)
        return e[i], hu

    def test_h0001_fejlec_szamtoredek(self):
        (kat, _, p), hu = self._sor('H0001', '3')
        self.assertEqual(kat, 'illeszkedik')
        self.assertTrue(hu[p:].startswith('1 az egyén atyja'), hu[p:p + 30])
        (kat, _, p), hu = self._sor('H0001', '4')
        self.assertTrue(hu[p:].startswith('2 Istenről'), hu[p:p + 30])

    def test_h2199_torzs_emlites_b(self):
        (kat, _, p), hu = self._sor('H2199', '13')
        self.assertTrue(hu[p:].startswith('Hiph`il imperfectum'), hu[p:p + 30])
        (kat, _, p), hu = self._sor('H2199', '14')
        self.assertTrue(hu[p:].startswith('1 hív'), hu[p:p + 30])

    def test_h7043_ragozasi_szemely_r3x(self):
        (kat, _, p), hu = self._sor('H7043', '15')
        self.assertEqual(kat, 'horgonnyal')
        self.assertTrue(hu[p:].startswith('3 a dolog'), hu[p:p + 30])
        (kat, _, p), hu = self._sor('H7043', '16')
        self.assertEqual(kat, 'illeszkedik')
        self.assertTrue(hu[p:].startswith('Pu`al'), hu[p:p + 30])

    def test_h3499_szerkezeti_kivetel_a(self):
        # (a): a „csak a jelölő” sorok forrássora is üres vagy legfeljebb 8 karakter — indokolt kivétel (A′ szerint nem hiba)
        import re
        sorok, hu = self.tab['H3499'], self.ford['H3499']['forditas_hu']
        e = hi.strong_illeszt(sorok, hu)[0]
        poz = sorted(set([0] + [x[2] for x in e if x[2] is not None]))
        for x, (kat, jel, p) in zip(sorok, e):
            if kat == 'illeszkedik' and x['jel']:
                kov = next((q for q in poz if q > p), len(hu))
                if len(hu[p:kov].strip()) <= len(x['jel']) + 3:
                    self.assertLessEqual(len(re.sub(r'<[^>]+>', '', x['szoveg']).strip()), 8, x['sorszam'])


    def _kezdet(self, st, sorszam):
        (kat, _, p), hu = self._sor(st, sorszam)
        return kat, hu[p:p + 40]

    def test_f241_h1869_szemelyjel_horgony(self):
        # F241 HU-ILLESZT-SZEMELYJEL: a Qal személyjeles ragozási sorai nem lopják el a szakaszhatárt
        self.assertTrue(self._kezdet('H1869', '4')[1].startswith('1 tapos'), self._kezdet('H1869', '4'))
        self.assertTrue(self._kezdet('H1869', '5')[1].startswith('2 rálép'), self._kezdet('H1869', '5'))
        kat, kezdet = self._kezdet('H1869', '6')
        self.assertTrue(kezdet.startswith('3 présben'), kezdet)
        self.assertEqual(kat, 'horgonnyal')
        self.assertTrue(self._kezdet('H1869', '9')[1].startswith('1 tapos, letipor'), self._kezdet('H1869', '9'))

    def test_f241_h5221_hophal_horgony(self):
        self.assertTrue(self._kezdet('H5221', '24')[1].startswith('1 = ütést kapni'), self._kezdet('H5221', '24'))

    def test_f241_h7646_betus_alpont(self):
        self.assertTrue(self._kezdet('H7646', '21')[1].startswith('1.a. kielégít'), self._kezdet('H7646', '21'))

    def test_f241_h7760_h5922_szamozott_alpont(self):
        self.assertTrue(self._kezdet('H7760', '6')[1].startswith('1. a. tenni'), self._kezdet('H7760', '6'))
        self.assertTrue(self._kezdet('H5922', '3')[1].startswith('1. a. -on'), self._kezdet('H5922', '3'))


class SzakaszEgyAzEgyhez(unittest.TestCase):
    """F123.BDBILL (DT-F123y): a szakaszonként fordított Strong `sz<n>` sorai igazolt 1:1-ben a szakasztábla soraihoz."""

    @staticmethod
    def _szak(*szovegek):
        import szakasz_bemenet as sb
        return [{'sorszam': i + 1, 'jel': '', 'utvonal': '', 'szoveg': t, 'hash': sb.sha1(t)} for i, t in enumerate(szovegek)]

    @staticmethod
    def _sz(n, hu, hash_):
        return {'jelentes_szam': 'sz%d' % n, 'forditas_hu': hu, 'forras_hash': hash_}

    def test_igazolt(self):
        szak = self._szak('1 animal:', 'a. in general')
        sz11, ok = hi.szakasz_egyezes([self._sz(1, '1 állat:', szak[0]['hash']), self._sz(2, 'a. általában', szak[1]['hash'])], szak)
        self.assertIsNone(ok)
        self.assertEqual(sz11, {1: '1 állat:', 2: 'a. általában'})

    def test_hash_elteres_nem_igazolt(self):
        szak = self._szak('1 animal:', 'a. in general')
        sz11, ok = hi.szakasz_egyezes([self._sz(1, '1 állat:', szak[0]['hash']), self._sz(2, 'a. általában', 'x')], szak)
        self.assertIsNone(sz11)
        self.assertIn('forras_hash', ok)

    def test_szakaszszam_elteres_nem_igazolt(self):
        szak = self._szak('1 animal:', 'a. in general')
        sz11, ok = hi.szakasz_egyezes([self._sz(1, '1 állat:', szak[0]['hash'])], szak)
        self.assertIsNone(sz11)
        self.assertIn('szakaszszám', ok)

    def test_szakasz_sorok_kezdet(self):
        # a hu_kezdet a közös összefűző szövegében (egy szóköz) áll, a széli szóköz nélkül
        sorok = [{'sorszam': '1'}, {'sorszam': '2'}]
        ki = hi.szakasz_sorok(sorok, {1: 'abc', 2: ' de'})
        ossz = ' '.join(['abc', ' de'])
        self.assertEqual([(k, h, ossz[p:p + len(t)], t) for k, h, p, t in ki],
                         [('szakasz', 'sz1', 'abc', 'abc'), ('szakasz', 'sz2', 'de', 'de')])


class SzakaszValos(unittest.TestCase):
    """A javítás a mai adaton: H2416 (BDB2718, a 13–19. sor korábban elcsúszott) és H1419 (a 3. sorban az 1.1 jel, a 4.
    `elakad` volt)."""

    @classmethod
    def setUpClass(cls):
        cls.sorok = dict(((r[0], r[1]), r) for r in hi.general('teszt', {'H2416', 'H1419'})[0])
        cls.ford = hi.forditasok()

    def _sz(self, st, n):
        return self.ford[st]['szakaszonkent'][n].strip()

    def test_h2416_13_19(self):
        self.assertIsNone(self.ford['H2416']['nem_igazolt'])
        for n in range(13, 20):
            r = self.sorok[('H2416', str(n))]
            self.assertEqual((r[7], r[8], r[11]), ('szakasz', 'sz%d' % n, self._sz('H2416', n)), n)
        self.assertEqual(self.sorok[('H2416', '13')][11], '1 állat, mint élő, tevékeny lény:')
        self.assertTrue(self.sorok[('H2416', '14')][11].startswith('a. általában'))
        self.assertTrue(self.sorok[('H2416', '19')][11].startswith('4 újjáéledés'))

    def test_h1419_3_4(self):
        r3, r4 = self.sorok[('H1419', '3')], self.sorok[('H1419', '4')]
        self.assertTrue(r3[11].startswith('1 méretben és kiterjedésben'), r3[11][:40])
        self.assertTrue(r4[11].startswith('2 számban'), r4[11][:40])
        self.assertEqual((r3[7], r4[7]), ('szakasz', 'szakasz'))


def bsor(bdb, jel, szoveg, jelolo='point', ut='-/1/-', sorszam='3'):
    return {'bdb_id': bdb, 'jel': jel, 'jelolo': jelolo, 'szoveg': szoveg, 'utvonal': ut, 'sorszam': sorszam}


class Szocikkhatar(unittest.TestCase):
    """F202.1 (C1; N147, N100, K56): a jelölő nélküli szócikkfej a magyarban a forrás címszavánál kezdődik."""

    def test_romai_es_cimszo_hatarnal(self):
        sorok = [bsor('B1', '', 'x', 'cim', 'cim'), bsor('B1', '', 'רַע adjective', 'fej', 'fej'),
                 bsor('B1', '1', 'bad Gen 2:9'), bsor('B2', '', 'II. רַע noun masculine^Job 30:26 evil', 'fej', 'fej')]
        hu = 'רַע melléknév 1 rossz 1Móz 2:9; vö. רַע alább. II. רַע_126 hímnemű főnév^Jób 30:26 rossz'
        e = hi.strong_illeszt(sorok, hu)[0]
        self.assertEqual(e[3], ['jelolo_nelkul', 'II. רַע', hu.index('II. רַע')])

    def test_tobb_talalatbol_az_elso_tagolasjel_utani(self):
        # a címszó az előző szócikk szövegében is előfordul (utalásként), de nem tagolásjel után
        sorok = [bsor('B1', '', 'x', 'cim', 'cim'), bsor('B1', '', 'A noun', 'fej', 'fej'), bsor('B1', '1', 'see שׁחל below'),
                 bsor('B2', '', 'שׁחל (√ of following)', 'fej', 'fej')]
        hu = 'A főnév 1 l. lent שׁחל szót. שׁחל (a következő √-je)'
        e = hi.strong_illeszt(sorok, hu)[0]
        self.assertEqual(e[3][2], hu.rindex('שׁחל'))

    def test_tagolasjel_nelkul_az_utolso(self):
        sorok = [bsor('B1', '', 'x', 'cim', 'cim'), bsor('B1', '', 'A', 'fej', 'fej'), bsor('B1', '1', 'see above'),
                 bsor('B2', '', 'IV. צַר noun flint', 'fej', 'fej')]
        hu = 'A 1 vö. a IV. צַר-ral, l. fent IV. צַר [hímnemű] főnév: kova'
        self.assertEqual(hi.strong_illeszt(sorok, hu)[0][3][2], hu.rindex('IV. צַר'))

    def test_masodik_fej_nem_kot_az_elso_belsejebe(self):
        # H0520: „III. [אַמָּה]” és utána „[אַמָּה K^§ 51”: a második fej horgonya csak az első UTÁN állhat
        sorok = [bsor('B1', '', 'x', 'cim', 'cim'), bsor('B1', '', 'A', 'fej', 'fej'), bsor('B1', '1', 'cubit'),
                 bsor('B2', '', 'III. [אַמָּה] noun feminine', 'fej', 'fej'), bsor('B3', '', '[אַמָּה K^§ 51] noun', 'fej', 'fej')]
        hu = 'A 1 könyök. III. [אַמָּה] nőnemű főnév (kétes). [אַמָּה K^§ 51] nőnemű főnév'
        e = hi.strong_illeszt(sorok, hu)[0]
        self.assertEqual(e[3][2], hu.index('III. ['))
        self.assertEqual(e[4][2], hu.rindex('[אַמָּה'))

    def test_zarojeles_cimszo(self):
        # H0310 BDB3524: „(ו)ייחר Kt 2Sam 20:5”
        sorok = [bsor('B1', '', 'x', 'cim', 'cim'), bsor('B1', '', 'A', 'fej', 'fej'), bsor('B1', '1', 'after'),
                 bsor('B2', '', '(ו)ייחר Kt 2Sam 20:5', 'fej', 'fej')]
        hu = 'A 1 után. (ו)ייחר Kt 2Sám 20:5'
        self.assertEqual(hi.strong_illeszt(sorok, hu)[0][3][2], hu.index('(ו)'))

    def test_hosszabb_heber_szosor_elobb(self):
        # H7585 BDB8375: a fordítás a két fejet egy mondatba vonta („l. שְׁאוֺל 1, a שְׁאֹל שְׁאוֺל alatt”); az első szó („שְׁאֹל”)
        # tagolásjel után a szócikk belsejében is áll, a teljes szósor („שְׁאֹל שְׁאוֺל”) csak a fejnél
        sorok = [bsor('B1', '', 'x', 'cim', 'cim'), bsor('B1', '', 'שְׁאָלָה Isa 7:11 see below', 'fej', 'fej'),
                 bsor('B2', '', 'שְׁאֹל שְׁאוֺל, noun feminine', 'fej', 'fej')]
        hu = 'שְׁאָלָה Ézs 7:11, l. a שְׁאֹל שְׁאוֺל alatt, nőnemű főnév; — שְׁאֹל 1Kir 2:6'
        e = hi.strong_illeszt(sorok, hu)[0]
        self.assertEqual(e[2][1:], ['שְׁאֹל שְׁאוֺל', hu.index('שְׁאֹל שְׁאוֺל')])

    def test_heber_cimszo_nelkul_valtozatlan(self):
        sorok = [bsor('B1', '', 'x', 'cim', 'cim'), bsor('B1', '', 'A', 'fej', 'fej'), bsor('B1', '1', 'thus'),
                 bsor('B2', '', 'adverb thus, as follows', 'fej', 'fej')]
        self.assertEqual(hi.strong_illeszt(sorok, 'A 1 így. határozószó: így')[0][3], ['jelolo_nelkul', '', None])

    def test_ugyanaz_a_szocikk_nem_hatar(self):
        sorok = [bsor('B1', '', 'x', 'cim', 'cim'), bsor('B1', '', 'A', 'fej', 'fej'), bsor('B1', '1', 'x'),
                 bsor('B1', '', 'רַע noun', 'bekezdes', '-/1/-')]
        self.assertIsNone(hi.strong_illeszt(sorok, 'A 1 x. רַע főnév')[0][3][2])


class SzocikkhatarValos(unittest.TestCase):
    """A commitolt táblákon: a szócikkhatáron át elnyelt sorok száma legfeljebb a mért maradék (F202.1 előtt 316 sor / 191
    Strong; utána 4 / 3: H3651 24 és a H9003 3–4 (a forrássor nem héber címszóval nyit, ill. a következő sor jelölője a fejre
    köt), H3754 4 (a 2.30 töredéke)); a HAMART-001 három szócikkhatára az általános szabályból, a kézi lista nélkül."""

    @classmethod
    def setUpClass(cls):
        def tsv(ut):
            with open(ut, encoding='utf-8', newline='') as f:
                s = f.read().split('\n')
            fej = s[2].split('\t')
            return [dict(zip(fej, x.rstrip('\r').split('\t'))) for x in s[3:] if x.strip()]
        cls.szak = tsv(hi.TABLA)
        cls.hu = tsv(hi.KI_UT)

    def test_felso_korlat(self):
        j = hi.szocikkhatar_jelentesek(self.szak, self.hu)
        self.assertLessEqual(len(j), 4, j)

    def test_hamart_szocikkhatarok(self):
        hu = {(r['strong'], r['sorszam']): r for r in self.hu}
        self.assertTrue(hu[('H2403', '18')]['szoveg_hu'].startswith('חַטָּיָא nőnemű főnév: bűnért való áldozat'))
        self.assertTrue(hu[('H7451', '18')]['szoveg_hu'].startswith('II. רַע_126 hímnemű főnév^Jób 30:26'))
        self.assertTrue(hu[('H7451', '23')]['szoveg_hu'].startswith('רָעָה_310 nőnemű főnév: rossz, nyomorúság'))
        self.assertNotIn('חַטָּיָא', hu[('H2403', '17')]['szoveg_hu'])
        self.assertEqual(hi.SZOCIKKHATAR_KEZI, {})


class TanusHatar(unittest.TestCase):
    """F241-KI23.21: a szakaszhatár az igehelyek és a héber szavak szerint."""

    @staticmethod
    def _s(n, ut, jel, szoveg, jelolo='point', bdb='BDB1'):
        return {'sorszam': str(n), 'utvonal': ut, 'jel': jel, 'szoveg': szoveg, 'jelolo': jelolo, 'bdb_id': bdb, 'strong': 'H1'}

    def _sorok(self):
        return [self._s(1, 'cim', '', 'H1. x', 'cim'), self._s(2, 'fej', '', 'אב noun Gen 1:1; אבי Gen 2:2; —', 'fej'),
                self._s(3, '-/1/-', '1', 'father Gen 3:3'), self._s(4, '-/2/-', '2', 'ancestor Gen 4:4')]

    def test_fejbeli_szamhoz_kotott_hatar_javul(self):
        hu = 'H1. x אב főnév 1Móz 1:1; 1 személyű אבי 1Móz 2:2; — 1 apa 1Móz 3:3 2 ős 1Móz 4:4'
        sorok = self._sorok()
        er = [['jelolo_nelkul', '', None], ['jelolo_nelkul', '', None], ['illeszkedik', '1', hu.index('1 szem')],
              ['illeszkedik', '2', hu.index('2 ős')]]
        jav, nyitva = hi.tanus_hatarok(sorok, er, hu)
        self.assertEqual((jav, nyitva), ({2: hu.index('1 szem')}, []))
        self.assertEqual(er[2], ['illeszkedik', '1', hu.index('1 apa')])
        self.assertEqual(er[3][2], hu.index('2 ős'))

    def test_ket_egyforma_jel_nyitott(self):
        hu = 'H1. x אב főnév 1Móz 1:1; אבי 1Móz 2:2; 1 vagy 1 apa 1Móz 3:3 2 ős 1Móz 4:4'
        er = [['jelolo_nelkul', '', None], ['jelolo_nelkul', '', None], ['elakad', '1', None], ['illeszkedik', '2', hu.index('2 ős')]]
        jav, nyitva = hi.tanus_hatarok(self._sorok(), er, hu)
        self.assertEqual((jav, [i for i, _ok in nyitva]), ({}, [2]))
        self.assertIsNone(er[2][2])

    def test_hivatkozas_csonk_a_helyen_marad(self):
        sorok = self._sorok()[:3] + [self._s(4, 'fej', '', '9b); לב Ezek 18:31', 'alcimszo')]
        hu = 'H1. x אב főnév 1Móz 1:1; אבי 1Móz 2:2; — 1 apa 1Móz 3:3 (l. 9b); לב Ez 18:31'
        er = [['jelolo_nelkul', '', None], ['jelolo_nelkul', '', None], ['illeszkedik', '1', hu.index('1 apa')], ['jelolo_nelkul', '', None]]
        self.assertEqual([i for i, _ok in hi.tanus_hatarok(sorok, er, hu)[1]], [3])

    def test_pontos_jel_elsobb_es_az_utalas_nem_jel(self):
        hu = 'a a. főmondat; B. lent B. perfectum'
        self.assertEqual(hi.sajat_jel_helyei('a.', hu, 0, len(hu)), [hu.index('a. ')])
        self.assertEqual(hi.sajat_jel_helyei('B.', hu, 0, len(hu)), [hu.index('B. perf')])

    def test_kapu_ures_es_csuszott(self):
        en = self._sorok()
        def hu(*t):
            return [dict(strong='H1', sorszam=str(i + 1), szoveg_hu=x) for i, x in enumerate(t)]
        jo = hu('', 'אב 1Móz 1:1; אבי 2:2; —', '1 apa 3:3', '2 ős 4:4')
        self.assertEqual(hi.hatar_hibak(en, jo), [])
        self.assertEqual([h[1:3] for h in hi.hatar_hibak(en, hu('', 'אב 1:1; אבי 2:2; —', '1 apa 3:3 2 ős 4:4', ''))], [('4', 'csuszott')])
        ures = [dict(r, szoveg='father') if r['sorszam'] == '3' else r for r in en]
        self.assertEqual([h[1:3] for h in hi.hatar_hibak(ures, hu('', 'אב 1:1; אבי 2:2; — apa', '', '2 ős 4:4'))], [('3', 'ures')])
        self.assertEqual(hi.hatar_hibak(ures, hu('', 'אב 1:1; אבי 2:2; — apa', '', '2 ős 4:4'), {('H1', '3')}), [])


class UresHatar(unittest.TestCase):
    """F241-KU28.9: az üres magyar cella kezdete a két nyelv közös jeleiből; a kétes határ nyitva marad."""

    def _fut(self, en, hu, itelet=None):
        """a cellák szövege és az okok; az 1. sor a cím, a 2. a magyar szöveg elejét kapja, a többi üres"""
        sorok = [dict(strong='H0001', sorszam=str(i + 1), jel='', szoveg=x) for i, x in enumerate(en)]
        er = [['jelolo_nelkul', '', None], ['jelolo_nelkul', '', 0]] + [['jelolo_nelkul', '', None] for _x in en[2:]]
        kitoltve, nyitott = hi.ures_hatarok('H0001', sorok, er, hu, itelet or {})
        p = sorted(e[2] for e in er if e[2] is not None) + [len(hu)]
        cellak = [hu[a:b].strip() for a, b in zip(p, p[1:])]
        self.assertEqual(''.join(''.join(cellak).split()), ''.join(hu.split()))
        self.assertEqual(sorted(list(kitoltve) + [i for i, _ok in nyitott]), list(range(2, len(en))))
        return cellak, kitoltve, dict(nyitott)

    def test_jelek(self):
        for en, hu, cellak, ok in (
                (['אב', 'father אב', 'דג see דב'], 'apa אב (דג l. דב)', ['apa אב', '(דג l. דב)'], 'tanú, a sor jellel nyit'),
                (['אב', 'father אב (compare', '3); again דג'], 'apa אב (vö. 3); ismét דג', ['apa אב (vö.', '3); ismét דג'], 'jelsor, a sor jellel nyit'),
                (['אב', 'father אב,', 'again דג'], 'apa אב, ismét דג', ['apa אב,', 'ismét דג'], 'tanú, az előző sor jellel zár'),
                (['אב', 'on דב,.', 'Note דג'], 'a דב,-ról. Megjegyzés דג', ['a דב,-ról.', 'Megjegyzés דג'], 'tanú, az előző sor jellel zár'),
                (['אב', 'or דב', 'noun דג'], 'vagy דב_57 főnév דג', ['vagy דב_57', 'főnév דג'], 'tanú, az előző sor jellel zár'),
                (['אב', 'אב passive of', 'Qal, with דג'], 'אב; a Qal szenvedője, ezzel: דג', ['אב; a', 'Qal szenvedője, ezzel: דג'], 'jelsor, a sor jellel nyit'),
                (['אב', 'אב and', 'Dual דג'], 'אב és kettős szám דג', ['אב és', 'kettős szám דג'], 'szófajnév'),
                (['אב', 'אב of ignorance.', 'New word דג'], 'אב a tudatlanságról. Új szó דג', ['אב a tudatlanságról.', 'Új szó דג'], 'az egyetlen mondatvég')):
            self.assertEqual(self._fut(en, hu)[:2], (cellak, {2: ok}), hu)

    def test_ketes_hatar_nyitott(self):
        for en, hu in ((['אב', 'father אב one', 'two דג'], 'apa אב egy kettő דג'),
                       (['אב', 'אב according to Ges^3', 'word דג'], 'אב Ges^3 szerint szó דג'),
                       (['אב', 'father אב (3', 'x 3) דג'], 'apa אב (3 valami 3) 3 דג')):
            cellak, kitoltve, nyitott = self._fut(en, hu)
            self.assertEqual((cellak, kitoltve, list(nyitott)), ([hu], {}, [2]))

    def test_ket_ures_sor_egymas_utan(self):
        self.assertEqual(self._fut(['אב', 'אב (see', '1); word (see', '2) דג'], 'אב (l. 1); szó (l. 2) דג')[0], ['אב (l.', '1); szó (l.', '2) דג'])

    def test_szofajnev_elotti_pontszam_a_sorral_megy(self):
        self.assertEqual(self._fut(['אב', 'אב see Be Ry.', 'conjunction דג'], 'אב l. Be Ry. 3 kötőszó דג')[:2],
                         (['אב l. Be Ry.', '3 kötőszó דג'], {2: 'szófajnév'}))
        # az előző sor angolja maga zárul a számmal: ott marad
        self.assertEqual(self._fut(['אב', 'אב see Ry. 3.', 'conjunction דג'], 'אב l. Ry. 3 kötőszó דג')[0][0], 'אב l. Ry. 3')

    def test_soronkenti_itelet(self):
        en, hu, k = ['אב', 'father אב one', 'two דג'], 'apa אב egy kettő דג', ('H0001', '3')
        self.assertEqual(self._fut(en, hu, {k: 'kettő'})[:2], (['apa אב egy', 'kettő דג'], {2: 'soronkénti ítélet'}))
        self.assertIn(2, self._fut(en, hu, {k: 'három'})[2])                     # elavult idézet: nyitva marad
        self.assertIn(2, self._fut(['אב', 'father אב one', 'two דג'], 'apa אב egy kettő kettő דג', {k: 'kettő'})[2])

    def test_hatar_nem_esik_szo_vagy_jel_kozepere(self):
        for hu, elotte, utana in (('határozószóként', 'határozó', 'határozószóként'),       # szó közepe
                                  ('יָכֹל,_193 ige', '193', 'ige'),                             # számláló: előre lép
                                  ('יָכֹל,_193 ige', '_193', 'ige'),
                                  ('a Qal-ban áll', 'ban', 'Qal-ban áll'),
                                  ('lásd. .Hithpo`lel', '.Hithpo', '.Hithpo`lel'),          # írásjel: nem mozdul
                                  ('apa אבדג szó', 'דג', 'דג szó')):                       # héber betű: nem mozdul
            self.assertEqual(hu[hi.szo_elejere(hu, hu.index(elotte)):], utana, hu)
        k = ('H0001', '3')
        self.assertEqual(self._fut(['אב', 'father אב one', 'two דג'], 'apa אב egy kettő דג', {k: 'ettő'})[0], ['apa אב egy', 'kettő דג'])


class FolytatasMondat(unittest.TestCase):
    """F241: a „szövege az előző sorban” csak akkor áll, ha a logikai szakaszban van magyar szöveg."""

    def test_kitoltott_fo_sor(self):
        e = [({'sorszam': '1'}, 'a'), ({'sorszam': '2'}, 'fő'), ({'sorszam': '3', 'folytatas': 'utalas'}, '')]
        self.assertEqual(hi.folytatas_mondat({'sorszam': '4', 'folytatas': 'utalas'}, e),
                         '; folytatás (utalas), a szövege az előző sorban')

    def test_ures_fo_sor(self):
        e = [({'sorszam': '1'}, 'a'), ({'sorszam': '2'}, 'b'), ({'sorszam': '3'}, '')]
        self.assertEqual(hi.folytatas_mondat({'sorszam': '4', 'folytatas': 'zarojel'}, e),
                         '; folytatás (zarojel), a szövege a(z) 2. sorban')


class HatarkapuValos(unittest.TestCase):
    """A határkapu a mai bemenetből generált teljes táblán: csak a név szerinti kivétel marad (a commitolt tábla egyezését a
    generálással a 26. szabály őrzi)."""

    def test_teljes_adat(self):
        sorok = [dict(zip(hi.FEJLEC, r)) for r in hi.general('teszt')[0]]
        szak = hi.tabla_sorok(hi.TABLA)
        self.assertEqual(hi.hatar_hibak(szak, sorok), [])
        # a `folytatas` jelű sor (F241-KI23.21) nem nyit szakaszt: annak a kivétele fölösleges lehet, másé nem
        jelolt = {(r['strong'], r['sorszam']) for r in szak if r.get('folytatas')}
        for kell in ({h[:2] for h in hi.hatar_hibak(szak, sorok, frozenset())}, {(s, n) for s, n, _ok in hi.HATAR_NYITOTT}):
            self.assertLessEqual(kell, hi.HATAR_KIVETEL)
            self.assertLessEqual(hi.HATAR_KIVETEL - kell, jelolt)


class Kapu(unittest.TestCase):
    """F123.BDBILL, DT-F123z: az `ellenoriz.py` 26. szabálya (`kapu_elteresek`) a mai adat másolatán, ideiglenes könyvtárban."""

    def setUp(self):
        import shutil
        import tempfile
        self.d = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.d)
        for f in ('bdb_szakaszok.tsv', 'forditasok.tsv', 'bdb_szakasz_hu.tsv'):
            shutil.copy(os.path.join(os.path.dirname(hi.TABLA), f), self.d)

    def _cserel(self, fajl, fv):
        ut = os.path.join(self.d, fajl)
        with open(ut, encoding='utf-8', newline='') as f:
            sorok = f.read().split('\n')
        with open(ut, 'w', encoding='utf-8', newline='') as f:
            f.write('\n'.join(fv(sorok)))

    def test_naprakesz_es_ts_fuggetlen(self):
        # a proveniencia ts-e és a fejléc nem számít
        self._cserel('bdb_szakasz_hu.tsv', lambda s: ['# x', '# y'] + s[2:3] + [x.replace('| ts=2026-11-03', '| ts=2020-01-01')
                                                                             for x in s[3:]])
        self.assertEqual(hi.kapu_elteresek(self.d), [])

    def test_hianyzo_strong(self):
        self._cserel('bdb_szakasz_hu.tsv', lambda s: [x for x in s if not x.startswith('H0509\t')])
        self.assertEqual(hi.kapu_elteresek(self.d), ['H0509: van BDB-fordítása, de a bdb_szakasz_hu.tsv-ben nincs sora'])

    def test_elavult_szakaszforditas(self):
        # a H2416 sz13 magyar szövege változik, a tábla nem: elavult
        self._cserel('forditasok.tsv', lambda s: [x.replace('\t1 állat, mint élő, tevékeny lény:\t', '\t1 állat:\t')
                                                  if x.startswith('BDB\tH2416\tH2416\tsz13\t') else x for x in s])
        h = hi.kapu_elteresek(self.d)
        self.assertEqual(len(h), 1)
        # a 13. sor szövege, és a hu_kezdet eltolódása miatt az utána következők is
        self.assertRegex(h[0], r'^H2416: \d+ sor elavult vagy eltér \(pl\. 13, ')

    def test_nem_bdb_sor_nem_bukik(self):
        self._cserel('forditasok.tsv', lambda s: s[:-1] + ['Thayer\tG9999\tG9999\tteljes\tforditas_hu\tx\tpróba\tsonnet\tm\td\tv\t', ''])
        self.assertEqual(hi.kapu_elteresek(self.d), [])


if __name__ == '__main__':
    unittest.main()
