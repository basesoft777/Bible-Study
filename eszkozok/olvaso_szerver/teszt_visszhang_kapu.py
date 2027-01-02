#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
eszkozok/olvaso_szerver/teszt_visszhang_kapu.py -- F178.5 (DT-F178d, DT-F178e): a 4.11 visszhang-blokk regressziós
kapuja (`olvasoi_kapu.ell_visszhang`, V1–V7) és a blokk gépi szabályai (`lexikon_general`: a főnév igei töve, a
mássalhangzós átírás, a láncbeli jelentés). Arany minta: a HAMART-001 lapjának visszhang-táblája (9. szakasz) — a kapu ott 0 BUKÁS-t ad;
szándékosan rontott másolaton szabályonként jelez. A `teszt_futtat.py --gyors` része.

    python eszkozok/teszt_futtat.py --fajl teszt_visszhang_kapu
"""
import os
import re
import sys
import unittest

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ESZKOZOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ESZKOZOK)
import olvasoi_kapu as K  # noqa: E402

LAP = os.path.join(os.path.dirname(ESZKOZOK), 'lexikon', 'HAMART-001_TUDOMANYOS.md')
OVATOS = 'hogy ez a szó szokásos fordítása-e, ebből a forrásból nem mérhető.'


def arany_blokk():
    """A HAMART-001 ószövetségi visszhang-táblája („### Ókori fordítások: Ószövetség” a 9. szakaszban; 3. kiadás, a régi
    4.11 helyén) a szakaszcímével, mögötte a rokon nyelvi háttér (héber 4.H7), amelyen a V2/V3 mér."""
    with open(LAP, encoding='utf-8') as f:
        t = f.read().replace('\r\n', '\n')
    a = t.index('### Ókori fordítások: Ószövetség')
    b = t.index('### Ókori fordítások: Újszövetség', a)
    h = t.index('##### Háttér: rokon nyelvek')
    return ('## 9. Hatástörténet: ókori fordítások és értelmezők\n\n' + t[a:b].rstrip('\n') +
            '\n\n## 4. Szótári háttér\n\n' + t[h:t.index('#### 4.H8. ', h)])


def visszhang(szoveg):
    return [x for x in K.ell_visszhang(K.tagol(szoveg)) if x['sulyossag'] == K.BUKAS]


def szabalyok(szoveg):
    return {x['uzenet'].split(' ', 1)[0] for x in visszhang(szoveg)}


def sor(mit, lxx='γῆ (gé) · 4/4'):
    return '| X<br>1:1, 2:1 | a (a) · 2/2 | *b* · 2/2 | %s | %s |' % (lxx, mit)


def tabla(*sorok):
    return '## 4. Szótári háttér\n\n#### 4.11. Visszhang\n\n| Lánc-szó · versek | Targum | Vulgata | LXX | Mit mutat |\n' \
           '|---|---|---|---|---|\n' + '\n'.join(sorok) + '\n'


class Arany(unittest.TestCase):
    def test_hamart_4_11_tiszta(self):
        b = arany_blokk()
        self.assertEqual([], visszhang(b))
        # a minta nem üres: a kapu a tábla soraira és a rokon nyelvi sorokra mér
        sorok = [x for x in K.tagol(b) if x.fajta == 'tabla']
        self.assertGreaterEqual(len([x for x in sorok if x.alszakasz.startswith('Ókori fordítások: Ószövetség')]), 8)
        self.assertGreaterEqual(len([x for x in sorok if x.alszakasz.startswith('Háttér: rokon nyelvek')]), 10)

    def test_hamart_teljes_lap_nincs_visszhang_bukas(self):
        with open(LAP, encoding='utf-8') as f:
            tal, _ = K.lap_meres(f.read(), kh=False, atvett=False, arany=False)
        self.assertFalse([t for t in tal if t['azonosito'] == 'VISSZHANG' and t['sulyossag'] == K.BUKAS])


class Rontott(unittest.TestCase):
    def setUp(self):
        self.b = arany_blokk()

    def test_v1_angol_maradek(self):
        r = self.b.replace('| kiirtani |', '| kiirtani; see be shaken |', 1)
        self.assertNotEqual(r, self.b)
        self.assertIn('V1', szabalyok(r))

    def test_v2_ujheber_sor(self):
        r = self.b.replace('| אָרַר (árar) — megátkozni | asszír', '| קָלַל (kálal) | újhéber קָלַל (kálal) | azonos a '
                           'bibliai héberrel | — |\n| אָרַר (árar) — megátkozni | asszír', 1)
        self.assertNotEqual(r, self.b)
        self.assertIn('V2', szabalyok(r))

    def test_v3_nincs_a_nem_azonositott_helyen(self):
        # F232: a cella a lap-javit (F125.LJ1) óta nagybetűvel kezdődik („A rokon írások …”); a kis- és nagybetűs alak is cserélődik
        # 3. kiadás: az azonosítatlan szócikk mondata „Ez a szócikk nem közöl azonosítható BDB-adatot …”
        r = self.b.replace('Ez a szócikk nem közöl azonosítható BDB-adatot a szó rokon nyelvi alakjairól.',
                           'A BDB-szócikkben nincs rokon nyelvi adat.', 1)
        self.assertNotEqual(r, self.b)
        self.assertIn('V3', szabalyok(r))

    def test_v3_azonositott_szocikknel_nincs_rendben(self):
        self.assertNotIn('V3', szabalyok(self.b))   # chámász: azonosított szócikk, rokon alak nélkül

    def test_v4_ugyanaz_a_szo_ket_lemmanal(self):
        r = tabla(sor('A LXX: ugyanaz a szó mind a 2 láncversben.', 'φθείρω (ftheiró) · καταφθείρω (kataftheiró) · 2/2'))
        self.assertIn('V4', szabalyok(r))
        self.assertNotIn('V4', szabalyok(tabla(sor('A LXX: ugyanaz a szócsalád mind a 2 láncversben.',
                                                   'φθείρω (ftheiró) · καταφθείρω (kataftheiró) · 2/2'))))

    def test_v4_septuaginta_alakban(self):
        """Az új lap „Septuaginta:” jelöléssel ír; a V4 a régi „LXX:” mellett ezt is méri."""
        cella = 'φθείρω (ftheiró) · καταφθείρω (kataftheiró) · 2/2'
        self.assertIn('V4', szabalyok(tabla(sor('Septuaginta: ugyanaz a szó mind a 2 versben.', cella))))
        self.assertNotIn('V4', szabalyok(tabla(sor('Septuaginta: ugyanaz a szócsalád mind a 2 versben.', cella))))

    def test_v6_septuaginta_nevvel_is_egy_mondat(self):
        """A fordító neve a V6 kulcsából a névelő nélküli „Septuaginta:” alakban is kiesik."""
        mondat = 'ugyanaz a szó mind a 2 láncversben.'
        self.assertIn('V6', szabalyok(tabla(sor('Septuaginta: ' + mondat), sor('A Targum: ' + mondat),
                                            sor('A Vulgata: ' + mondat))))

    def test_v5_kiemelt_alapvonal_nelkul(self):
        self.assertIn('V5', szabalyok(tabla(sor('**A Targum a láncban mindkét héber szót egy szóval adja vissza.**'))))
        self.assertNotIn('V5', szabalyok(tabla(sor('**LXX: a láncon kívüli 50 versből csak 10 versben (20%) áll ez: a '
                                                   'láncban más szót választ, mint máshol.**'))))

    def test_v6_ovatos_mondat_ismetlese_a_cellakban(self):
        """A b7494f2a hibája: az óvatos mondat soronként kétszer, négy sorban — a kapunak meg kell fognia."""
        mit = 'A Targum: ugyanaz a szó mind a 2 láncversben; %s A Vulgata: ugyanaz a szó mind a 2 láncversben; %s' % (
            OVATOS, OVATOS)
        self.assertIn('V6', szabalyok(tabla(sor(mit), sor(mit))))
        self.assertNotIn('V6', szabalyok(tabla(sor('LXX: a héber szó a láncon kívül nem fordul elő, az alapvonal '
                                                   'nem mérhető.'))))

    def test_v7_alapvonal_sav(self):
        rossz = tabla(sor('LXX: a láncon kívüli 50 versből 23 versben (46%) áll ez.'))
        jo = tabla(sor('LXX: a láncon kívüli 50 versből 23 versben (46%) áll ez: a szó gyakori, de nem kizárólagos '
                       'fordítása.'))
        self.assertIn('V7', szabalyok(rossz))
        self.assertNotIn('V7', szabalyok(jo))

    def test_v7_nevezo_nem_talalat(self):
        """ELLENOR_F178 5.: a „(97 vers)” a nevező volt, az olvasó találatnak értette."""
        regi = tabla(sor('LXX: a láncon kívül a versek 46%-ában (50 vers) ez áll: a szó gyakori, de nem kizárólagos '
                         'fordítása.'))
        self.assertIn('V7', szabalyok(regi))
        rossz_szam = tabla(sor('LXX: a láncon kívüli 50 versből 30 versben (46%) áll ez: a szó gyakori, de nem '
                               'kizárólagos fordítása.'))
        self.assertIn('V7', szabalyok(rossz_szam))


    def test_v7_uj_lap_alakja(self):
        """F270 (F241-K11): az új generátor lapján az alapvonal „a vizsgált verseken kívüli N versből x versben (y%)”,
        a sávmondat a cellában vagy a tábla alatti jegyzetben áll; a V7 mindkettőt méri (előtte néma volt)."""
        jo_cella = tabla(sor('Septuaginta: a vizsgált verseken kívüli 56 versből 26 versben (46%) is ez a szó áll; '
                             'gyakori, de nem kizárólagos fordítás.'))
        self.assertNotIn('V7', szabalyok(jo_cella))
        jegyzet = '\n(a) Ez a szokásos fordítás, ezért itt nem jelez különleges szóválasztást.\n'
        jo_jegyzet = tabla(sor('Septuaginta: a vizsgált verseken kívüli 197 versből 188 versben (95%) is ez a szó '
                               'áll; (a) ')) + jegyzet
        self.assertNotIn('V7', szabalyok(jo_jegyzet))
        rossz_sav = tabla(sor('Septuaginta: a vizsgált verseken kívüli 56 versből 26 versben (46%) is ez a szó áll; '
                              '(a) ')) + jegyzet
        self.assertIn('V7', szabalyok(rossz_sav))
        rossz_szam = tabla(sor('Septuaginta: a vizsgált verseken kívüli 197 versből 188 versben (96%) is ez a szó '
                               'áll; (a) ')) + jegyzet
        self.assertIn('V7', szabalyok(rossz_szam))

    def test_v7_jegyzetjel_a_pont_utan(self):
        """DT-F241dmm 2.: a jegyzetjel a mondat pontja után áll („… is ez a szó áll. (a)”), a mondathoz tartozik; a sávtól
        eltérő mondatot, a rossz számot, a hiányzó és a más sorhoz tartozó jegyzetet a V7 így is jelzi."""
        jegyzet = '\n(a) Ez a szokásos fordítás, ezért itt nem jelez különleges szóválasztást.\n(b) Más jegyzet.\n'
        alap = 'Septuaginta: a vizsgált verseken kívüli %d versből %d versben (%d%%) is ez a szó áll.%s'
        for jel in (' (a)', ' (b) (a)', ' (a) Egy versben más szó.'):
            self.assertNotIn('V7', szabalyok(tabla(sor(alap % (197, 188, 95, jel))) + jegyzet), jel)
        for nn, x, p, jel in ((56, 26, 46, ' (a)'),        # a sáv nem a jegyzeté
                              (197, 188, 96, ' (a)'),      # a szám nem egyezik
                              (197, 188, 95, ''),          # nincs jel
                              (197, 188, 95, ' (b)'),      # más jegyzet jele
                              (197, 188, 95, ' (c)'),      # nem létező jegyzet
                              (197, 188, 95, ' Egy versben más szó. (a)')):   # a jel a következő mondaté
            self.assertIn('V7', szabalyok(tabla(sor(alap % (nn, x, p, jel))) + jegyzet), (nn, x, p, jel))
        self.assertIn('V7', szabalyok(tabla(sor(alap % (197, 188, 95, ' (a)')))))     # a jegyzet szövege hiányzik

    def test_v5_uj_lap_ritka_alapvonallal(self):
        """F270: az új lap félkövér ritka sora alapvonallal áll, nem V5-találat."""
        self.assertNotIn('V5', szabalyok(tabla(sor('**Septuaginta: a vizsgált verseken kívüli 50 versből csak 10 '
                                                   'versben (20%) áll ez a szó; itt tehát a máshol szokásostól eltérő '
                                                   'szóválasztás figyelhető meg.**'))))


class RontottUjLap(unittest.TestCase):
    """A V5–V7 rontása a valódi (3. kiadású) táblasoron, az új lap szóhasználatával."""

    def rontas(self, regi, uj, szabaly):
        b = arany_blokk()
        r = b.replace(regi, uj, 1)
        self.assertNotEqual(r, b, regi)
        self.assertIn(szabaly, szabalyok(r))

    def test_v4_ugyanaz_a_szo_ket_lemmanal(self):
        """A sáchat sorában két lemma áll (φθείρω · καταφθείρω)."""
        self.rontas('| Septuaginta: egy versben más szó. |', '| Septuaginta: ugyanaz a szó mind a 6 versben. |',
                    'V4')

    def test_v5_kiemelt_alapvonal_nelkul(self):
        self.rontas('| Septuaginta: egy versben más szó. |', '| **Septuaginta: egy versben más szó.** |', 'V5')

    def test_v6_sablonmondat_ismetles(self):
        b = arany_blokk()
        r = re.sub(r'(?m)^(\| [א-ת][^\n]*\| )Septuaginta:[^|\n]*\|$',
                   r'\1Hogy ez a szó szokásos fordítása-e, ebből a forrásból nem mérhető. |', b)
        self.assertNotEqual(r, b)
        self.assertIn('V6', szabalyok(r))

    def test_v7_sav_es_szamok(self):
        self.rontas('; gyakori, de nem kizárólagos fordítás.', '.', 'V7')
        self.rontas('188 versben (95%)', '188 versben (96%)', 'V7')
        self.rontas('(a) Ez a szokásos fordítás,', '(a) Ez a fordítás,', 'V7')


class GepiSzabalyok(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        import lexikon_general as LG
        cls.LG = LG

    def test_fonev_igei_tove(self):
        self.assertEqual('H2554', self.LG.bdb_to_strong('H2555'))   # חָמָס → חָמַס
        self.assertEqual('H6087', self.LG.bdb_to_strong('H6093'))   # עִצָּבוֹן → עָצַב
        self.assertIsNone(self.LG.bdb_to_strong('H2554'))           # ige: nincs töve

    def test_massalhangzos_atiras(self):
        self.assertEqual('k-l-l-m', self.LG.massalhangzos_atiras('קללם'))

    def test_lancbeli_jelentes_pielben(self):
        self.assertEqual('megátkozni (Piél)', self.LG.lanc_szo_jelentes('H7043', ['1Móz 8:21']))


class LancAMotivumadatbol(unittest.TestCase):
    """DT-F178g (ELLENOR_F178 2.): a 4.11 lánc-szavai a beépített sorok `gerinc_elem`-jéből, a láncversek a motívum
    versei, amelyekben a szó a héberben áll, a negatív kritérium által megnevezett magon belül — nem a kinyerő tábla
    soraiból."""
    @classmethod
    def setUpClass(cls):
        import lexikon_general as LG
        import general as G
        cls.LG = LG
        adat = os.path.join(os.path.dirname(ESZKOZOK), 'adat')
        _, mot = G.tsv_beolvas(os.path.join(adat, 'motivumok.tsv'))
        _, elo = G.tsv_beolvas(os.path.join(adat, 'elofordulasok.tsv'))
        cls.m = next(r for r in mot if r['id'] == 'HAMART-001')
        cls.sorai = [r for r in elo if r['id'] == 'HAMART-001']

    def test_mag_a_negativ_kriteriumbol(self):
        self.assertEqual(('1Móz', 3, 9), self.LG.lanc_mag(self.m, self.sorai))
        # megnevezés és Pesat-sor nélkül nincs gerinc: rögzített szakasz (a régi „teljes 1Mózes”) nincs
        self.assertIsNone(self.LG.lanc_mag({'negativ_kriterium': 'a szó általános használatban'}))

    def test_hamart_hat_lanc_szava(self):
        szavak, _ = self.LG.lanc_szavak(self.m, self.sorai)
        self.assertEqual(['H0127', 'H0779', 'H2403', 'H2555', 'H6093', 'H7843'], sorted(s for s, _ in szavak))
        self.assertNotIn('H7043', dict(szavak))   # a kálal nem gerinc-elem

    def test_arar_lanc_a_3_14_gyel(self):
        szavak, _ = self.LG.lanc_szavak(self.m, self.sorai)
        d = dict(szavak)
        self.assertEqual(['1Móz 3:14', '1Móz 3:17', '1Móz 4:11', '1Móz 5:29'], d['H0779'])
        self.assertEqual(['1Móz 4:7'], d['H2403'])
        self.assertEqual(['1Móz 6:11', '1Móz 6:13'], d['H2555'])   # a próféták helyei nem láncversek
        self.assertTrue(all(v.startswith('1Móz ') for vv in d.values() for v in vv))   # a mag: 1Móz 3–9

    def test_gerinc_nelkul_nincs_lanc(self):
        # se megnevezett lánc, se Pesat-sor: üres eredmény, nem kitöltés (CLAUDE.md 3. szabály)
        m = {'id': 'TESZT-001', 'negativ_kriterium': ''}
        sorai = [{'igehely': '1Móz 6:11', 'gerinc_elem': 'H2555', 'pardes_szint': 'Remez'},
                 {'igehely': 'Ez 7:23', 'gerinc_elem': 'H2555', 'pardes_szint': 'Remez'}]
        self.assertEqual(([], None), self.LG.lanc_szavak(m, sorai))

    def test_nem_genezisi_gerinc_a_pesat_sorokbol(self):
        # ELLENOR_F178_2 1.: megnevezés nélkül a gerinc a motívum Pesat-sorainak fejezet-tartománya (itt Ez 7–12);
        # a Genezis-hely (Remez) és a gerincen kívüli Jer 6:7 nem láncvers, a gerinc versei közül is csak a motívumé
        m = {'id': 'TESZT-002', 'negativ_kriterium': 'a szó általános használatban'}
        sorai = [{'igehely': 'Ez 7:23', 'gerinc_elem': 'H2555', 'pardes_szint': 'Peshat'},
                 {'igehely': 'Ez 8:17', 'gerinc_elem': 'H2555', 'pardes_szint': 'Remez'},
                 {'igehely': 'Ez 12:19', 'gerinc_elem': 'H2555', 'pardes_szint': 'Peshat/Drash'},
                 {'igehely': '1Móz 6:11', 'gerinc_elem': 'H2555', 'pardes_szint': 'Remez'},
                 {'igehely': 'Jer 6:7', 'gerinc_elem': 'H2555', 'pardes_szint': 'Remez'}]
        self.assertEqual(('Ez', 7, 12), self.LG.lanc_mag(m, sorai))
        szavak, mag = self.LG.lanc_szavak(m, sorai)
        self.assertEqual(('Ez', 7, 12), mag)
        self.assertEqual([('H2555', ['Ez 7:23', 'Ez 8:17', 'Ez 12:19'])], szavak)

    def test_bevezeto_a_peshat_magot_es_a_kulcsszavak_szamat_mondja(self):
        blokk = self.LG.blokk_visszhang(self.m, self.sorai)
        self.assertIn('A lánc 6 kulcsszava', blokk)
        # F232: az új szerkezetű lap (HAMART-001) szövege a lap-javit (F125.LJ1, lektor 23–25.) óta „a Genezis láncának
        # (1Móz 3–9) azok a versei”; a régi „Peshat-magjának … azon verse” a régi szerkezetű lapok ágán áll (SZOPAR/régi lap)
        self.assertIn('A versek a Genezis láncának (1Móz 3–9) azok a versei, amelyekben a kulcsszó', blokk)
        self.assertNotIn('Peshat-magjának', blokk)
        self.assertNotIn('genezisi mag', blokk)
        self.assertNotIn('l. 1.2)', blokk)

    def test_lemmaalak_a_vers_strong_valtozatabol(self):
        # ELLENOR_F178_2 3.: az 1Móz 4:7 szava a TBESH H2403b (חַטָּאת, chattát), nem az alapváltozat H2403a (חַטָּאָה)
        self.assertEqual('H2403b', self.LG.strong_valtozat_versben('H2403', ['1Móz 4:7']))
        cim = self.LG._lanc_szo_cim('H2403', ['1Móz 4:7'])
        # a pontozás kódpont-sorrendje forrásonként eltér: összevetés a normalizált alakon
        self.assertEqual(self.LG._heber_kulcs('חַטָּאת'), self.LG._heber_kulcs(cim.split(' (')[0]), cim)
        self.assertIn('(chattát)', cim)
        self.assertNotIn('chattáá', cim)
        # változat nélküli szó és vers nélküli hívás: maga a Strong-szám
        self.assertEqual('H0779', self.LG.strong_valtozat_versben('H0779', ['1Móz 3:14']))
        self.assertEqual('H2403', self.LG.strong_valtozat_versben('H2403', []))

    def test_toran_kivul_nincs_targum(self):
        # a kód ága megmarad arra a motívumra, amelynek a negatív kritériuma Tórán kívüli magot nevez meg
        m = {'id': 'TESZT-001', 'negativ_kriterium': 'a hely az Ez 7–8 láncára utal vissza'}  # Tórán kívüli gerinc
        sorai = [{'igehely': 'Ez 7:23', 'gerinc_elem': 'H2555'}, {'igehely': 'Ez 8:17', 'gerinc_elem': 'H2555'}]
        ell = 'teszt, 2026-11-08: kézi átnézés'

        def r(h, f, alak, lemma):
            return {'motivum': 'TESZT-001', 'strong': 'H2555', 'igehely': h, 'forras': f, 'alak': alak, 'lemma': lemma,
                    'kiejtes': '', 'jelentes': '', 'betoldas': 'nem', 'megjegyzes': '', 'kinyeres': 'modell',
                    'modell': 'm', 'ellenorzes': ell, 'proveniencia': 'scope=x | forras=y | ts=z'}
        sorok = [r('Ez 7:23', 'vulgata', 'iniquitate', 'iniquitas'), r('Ez 8:17', 'vulgata', 'iniquitate', 'iniquitas')]
        eredeti = self.LG.visszhang_sorok
        try:
            self.LG.visszhang_sorok = lambda _id: sorok
            blokk = self.LG.blokk_visszhang(m, sorai)
        finally:
            self.LG.visszhang_sorok = eredeti
        self.assertIn('| nincs Targum-forrás (az Onkelos csak a Mózes-könyveket fedi) |', blokk)
        self.assertIn('*iniquitas* · 2/2', blokk)


if __name__ == '__main__':
    unittest.main()
