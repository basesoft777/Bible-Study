#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
teszt_ki_sece_betucsere.py -- F241 számláló-szűkítés: a SECE-HEBER-BETUCSERE elfogadási tesztjei.

A szűkítés (a kapitány döntése, 2026-12-20, a szerkesztő „A glosszát és a SECE-t” szava alapján): a jelölt csak akkor
marad a számlálóban (hiba vagy név szerint nyitott), ha a SECE-alak és a Macula-alak egyetlen eltérő betűpárja az
`adat/sece_javitas.tsv`-ben legalább ötször javított párok egyike: ע/א, ב/ו, ט/ת, ס/ש (a ש pontja nélkül), és a
Macula-alak nem a הוא névmás. Minden más egybetűs eltérés kizárt, kódja `BETUPAR`. A párlistát a javítótábla adta
(a 171 tétel ítélete előtt rögzítve), nem a 171 tétel ítélete; a mérés: `naplok/F241_SZAMLALO_SZUKITES_jelentes.md`.
A meglévő kizárások (S1, VALTOZAT) elsőbbsége és az ítélettábla `nem_hiba`/`nem_eldontheto` kezelése változatlan.

Futtatás: python eszkozok/teszt_ki_sece_betucsere.py  (az ÉlőAdat osztály a teljes Maculát olvassa: lassú)
"""
import os
import shutil
import sys
import tempfile
import unittest

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ESZKOZOK = os.path.dirname(os.path.abspath(__file__))
GYOKER = os.path.dirname(ESZKOZOK)
sys.path.insert(0, ESZKOZOK)
import folt_szamlalo as FS  # noqa: E402


def _ir(ut, tartalom):
    os.makedirs(os.path.dirname(ut), exist_ok=True)
    with open(ut, 'w', encoding='utf-8', newline='\n') as f:
        f.write(tartalom)


class SzintetikusTeszt(unittest.TestCase):
    """Szintetikus gyökér (mint a `teszt_hibaok_szamlalo.py` SeceBetucsereTeszt-je): egy Macula-token és egy SECE-sor
    párban; a jelölt kódja a vizsgált."""

    def setUp(self):
        self.gy = tempfile.mkdtemp(prefix='ki_sece_')
        _ir(os.path.join(self.gy, 'adat', 'lxx_strong_javitas.tsv'),
            'alak_norm\thibas_strong\thelyes_strong\tok\tindok\tproveniencia\n')

    def tearDown(self):
        shutil.rmtree(self.gy, ignore_errors=True)

    def _par(self, parok, itelet=None):
        """parok: [(görög Strong, SECE-alak, Macula-lemma)]; egy Macula-fájl, egy SECE-fájl."""
        sorok = ['lemma\tstrong\tgorog_lxx\tgorog_strong'] + ['%s\tH0001\tx\t%s' % (m, g) for g, _s, m in parok]
        _ir(os.path.join(self.gy, 'konkordancia', 'Macula_heber_Proba.tsv'), '\n'.join(sorok) + '\n')
        _ir(os.path.join(self.gy, 'konkordancia', 'SECE_G_teljes.tsv'),
            'Strong_padded\tStrong_eredeti\tTeljes_szocikk\n'
            + ''.join('%s\t%s\tx Hebrew: %s Derivation: y\n' % (g, g, s) for g, s, _m in parok))
        if itelet:
            _ir(os.path.join(self.gy, 'adat', 'sece_betucsere_itelet.tsv'),
                '# megjegyzés\nstrong\tsece_alak\tmacula_alak\titelet\tindoklas\tproveniencia\n'
                + ''.join('%s\t%s\t%s\t%s\tteszt\tmanual\n' % s for s in itelet))

    def _kodok(self):
        return [ok for _j, ok in FS.sece_betucsere_jeloltek(self.gy)]

    # T1: a négy engedett pár bent marad (hiba, ok None)
    def test_t1_ajin_alef(self):
        self._par([('G2671', 'עָלָה', 'אָלָה')])
        self.assertEqual(self._kodok(), [None])
        self.assertEqual(len(FS.ok_sece_heber_betucsere(self.gy)), 1)

    def test_t1_alef_ajin_forditva(self):
        self._par([('G0114', 'אָמַר', 'עָמַר')])
        self.assertEqual(self._kodok(), [None])

    def test_t1_bet_vav(self):
        self._par([('G2799', 'בָּלָה', 'וָלָה')])
        self.assertEqual(self._kodok(), [None])

    def test_t1_tet_tav(self):
        self._par([('G1632', 'נָתַשׁ', 'נָטַשׁ')])
        self.assertEqual(self._kodok(), [None])

    def test_t1_szamek_sin(self):
        # a ש pontja (שׂ/שׁ) nem számít: a סָרַר ~ שָׂרַר eltérése egyetlen ס/ש
        self._par([('G0001', 'סָרַר', 'שָׂרַר')])
        self.assertEqual(self._kodok(), [None])

    # T2: más egybetűs pár kizárva, BETUPAR kóddal
    def test_t2_mas_par_kizarva(self):
        for sece, mac in (('כָּלָה', 'בָּלָה'), ('דָּמָה', 'דָּלָה'), ('שֵׁמַע', 'שֶׁמֶן'), ('חָיָה', 'הָיָה'),
                          ('רָבָה', 'רָאָה'), ('מָן', 'מִי')):
            with self.subTest(sece=sece, macula=mac):
                self._par([('G0002', sece, mac)])
                self.assertEqual(self._kodok(), ['BETUPAR'])
                self.assertEqual(FS.ok_sece_heber_betucsere(self.gy), [])

    # T3: a הוא Macula-alak kizárva, akkor is, ha a pár engedett volna (ע/א)
    def test_t3_hu_kizarva(self):
        self._par([('G0003', 'הוּע', 'הוּא')])
        self.assertEqual(self._kodok(), ['BETUPAR'])

    # T4: a nem_eldontheto ítéletű, kizárt párú jelölt nem nyitott; az engedett párú nyitott marad
    def test_t4_nyitott_szukul(self):
        self._par([('G0004', 'כָּלָה', 'בָּלָה'), ('G0005', 'עָלָה', 'אָלָה')],
                  itelet=[('G0004', 'כָּלָה', FS.massalhangzo('בָּלָה'), 'nem_eldontheto'),
                          ('G0005', 'עָלָה', FS.massalhangzo('אָלָה'), 'nem_eldontheto')])
        self.assertEqual(self._kodok(), ['BETUPAR', 'NYITOTT'])
        nyitott = FS.nyitott_sece_heber_betucsere(self.gy)
        self.assertEqual(len(nyitott), 1)
        self.assertTrue(nyitott[0].startswith('G0005: '))

    # T5: az elsőbbség: S1 és az ítélettábla nem_hiba-ja változatlan
    def test_t5_s1_elobb(self):
        self._par([('G0006', 'כָּלָה', 'בָּלָה')])
        # a Macula-alak maga is a SECE-lista eleme: S1, nem BETUPAR
        _ir(os.path.join(self.gy, 'konkordancia', 'SECE_G_teljes.tsv'),
            'Strong_padded\tStrong_eredeti\tTeljes_szocikk\nG0006\tG0006\tx Hebrew: כָּלָה, בָּלָה Derivation: y\n')
        self.assertEqual(self._kodok(), ['S1'])

    def test_t5_nem_hiba_marad(self):
        self._par([('G0007', 'עָלָה', 'אָלָה')],
                  itelet=[('G0007', 'עָלָה', FS.massalhangzo('אָלָה'), 'nem_hiba')])
        self.assertEqual(self._kodok(), ['NEM_HIBA'])

    # T7: több egybetűs Macula-szomszéd (a #1330 1. ellenőrzésének 1. lelete; a kapitány (i) hatókör-döntése,
    # 2026-12-20): csak a BETUPAR-ág néz tovább a következő szomszédra (a `sorted` rendjében); az S1, VALTOZAT,
    # NEM_HIBA, NYITOTT és a hiba (None) döntés az első ilyen szomszédon megáll. Elemenként egy jelölt.
    def _tobb(self, g, sece, maculak):
        sorok = ['lemma\tstrong\tgorog_lxx\tgorog_strong'] + ['%s\tH0001\tx\t%s' % (m, g) for m in maculak]
        _ir(os.path.join(self.gy, 'konkordancia', 'Macula_heber_Proba.tsv'), '\n'.join(sorok) + '\n')
        _ir(os.path.join(self.gy, 'konkordancia', 'SECE_G_teljes.tsv'),
            'Strong_padded\tStrong_eredeti\tTeljes_szocikk\n%s\t%s\tx Hebrew: %s Derivation: y\n' % (g, g, sece))

    def test_t7_betupar_utan_engedett_szomszed(self):
        # עשה (ט/ש: BETUPAR) áll elöl, utána עתה (ט/ת: engedett): a jelölt hiba, a második szomszéddal
        self._tobb('G0008', 'עָטָה', ['עָשָׂה', 'עָתָה'])
        self.assertEqual(FS.sece_betucsere_jeloltek(self.gy), [('G0008: עָטָה ~ עתה', None)])
        self.assertEqual(FS.ok_sece_heber_betucsere(self.gy), ['G0008: עָטָה ~ עתה'])

    def test_t7_minden_szomszed_betupar(self):
        # דלה és דשה is kizárt pár: egyetlen BETUPAR-jelölt, nem kettő
        self._tobb('G0009', 'דָּמָה', ['דָּלָה', 'דָּשָׁה'])
        self.assertEqual(self._kodok(), ['BETUPAR'])

    def test_t7_betupar_utan_s1(self):
        # סָלַח: צלח (ס/צ) BETUPAR, a következő שלח a SECE-lista eleme: S1 (nem hiba)
        self._tobb('G0010', 'סָלַח, שָׁלַח', ['צָלַח', 'שָׁלַח'])
        self.assertEqual(self._kodok(), ['S1'])

    def test_t7_s1_megall(self):
        # az első szomszéd (נגש) S1: a döntés ott megáll, a későbbi engedett נטש nem hoz hibát
        self._tobb('G0011', 'נָתַשׁ, נָגַשׁ', ['נָגַשׁ', 'נָטַשׁ'])
        self.assertEqual(self._kodok(), ['S1'])


VART_NYITOTT = [
    'G0101: מוּת ~ מוט',
    'G0114: אָמַר ~ עמר',
    'G0308: אָרַג ~ ערג',
    'G0450: אָזַר ~ עזר',
    'G0654: שָׁוָה ~ שבה',
    'G0683: גָּאַל ~ געל',
    'G0683: נָתַשׁ ~ נטש',
    'G0700: עָנָה ~ אנה',
    'G0746: עַז ~ אז',
    'G0863: נָתַשׁ ~ נטש',
    'G0868: גָּאַל ~ געל',
    'G0948: גָּאַל ~ געל',
    'G1330: עוּר ~ אור',
    'G1330: רָמַס ~ רמש',
    'G1459: נָתַשׁ ~ נטש',
    'G1578: מוּת ~ מוט',
    'G1614: נָתַשׁ ~ נטש',
    'G1632: נָתַשׁ ~ נטש',
    'G1765: סוּר ~ שור',
    'G1806: עָבַד ~ אבד',
    'G1839: סָעַר ~ שער',
    'G1863: חָתַם ~ חטם',
    'G1911: נָתַשׁ ~ נטש',
    'G1943: שָׂכָר ~ סכר',
    'G2073: עָטָה ~ עתה',
    'G2233: אֵל ~ על',
    'G2400: עָטָה ~ עתה',
    'G2513: שַׁחַת ~ שחט',
    'G2597: יָצָא ~ יצע',
    'G2729: אָזַר ~ עזר',
    'G2902: אָנַק ~ ענק',
    'G3039: סָעַר ~ שער',
    'G3306: עָרַךְ ~ ארך',
    'G3778: עַז ~ אז',
    'G3860: עָנָה ~ אנה',
    'G4133: עִם ~ אם',  # KI23.2: visszaállított elem, név szerint nyitott
    'G4160: יָאַל ~ יעל',
    'G4360: גָּאַל ~ געל',
    'G4863: עָצָר ~ אצר',
]


@unittest.skipUnless(os.path.isfile(os.path.join(GYOKER, 'konkordancia', 'SECE_G_teljes.tsv')), 'nincs konkordancia')
class ElloAdatTeszt(unittest.TestCase):
    """A repó adatán: a 171 név szerint nyitott tételből pontosan a 38 engedett párú marad nyitott, és a KI23.2-ben visszaállított G4133; hiba (ok None) 0."""

    @classmethod
    def setUpClass(cls):
        cls.jeloltek = FS.sece_betucsere_jeloltek(GYOKER)

    def test_t6_nyitott_pontosan_a_39(self):
        nyitott = sorted(j for j, ok in self.jeloltek if ok == 'NYITOTT')
        self.assertEqual(nyitott, sorted(VART_NYITOTT))

    def test_t6_hiba_csak_g3568(self):
        # az (i) hatókör egyetlen új hibája (a T7 élő párja): a SECE עָטָה, a helyes alak עתה (a 171-es ítélet:
        # VALÓDI). A G0851 סָלַח és a G0996 אָזַר továbbnézve S1 (a שָׁלַח, ill. עֵזֶר a SECE-lista eleme).
        # A várt kulcs a függvény nyers alakja (kódpontokkal), nem NFC.
        self.assertEqual([j for j, ok in self.jeloltek if ok is None],
                         ['G3568: \u05e2\u05b8\u05d8\u05b8\u05d4 ~ \u05e2\u05ea\u05d4'])

    def test_t6_tovabbnezes_s1(self):
        kod = {j.rsplit(' ~ ', 1)[0]: (j, ok) for j, ok in self.jeloltek}
        self.assertEqual(kod['G0851: \u05e1\u05b8\u05dc\u05b7\u05d7'],
                         ('G0851: \u05e1\u05b8\u05dc\u05b7\u05d7 ~ \u05e9\u05dc\u05d7', 'S1'))
        self.assertEqual(kod['G0996: \u05d0\u05b8\u05d6\u05b7\u05e8'],
                         ('G0996: \u05d0\u05b8\u05d6\u05b7\u05e8 ~ \u05e2\u05d6\u05e8', 'S1'))

    def test_t6_kizart_betupar(self):
        # a régi 171 nyitottból 133 kizárt pár: legalább ennyi BETUPAR
        self.assertGreaterEqual(sum(1 for _j, ok in self.jeloltek if ok == 'BETUPAR'), 133)


if __name__ == '__main__':
    unittest.main()
