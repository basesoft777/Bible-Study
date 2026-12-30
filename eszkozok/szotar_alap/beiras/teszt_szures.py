"""A `szures.kettozes` kapu tesztje: python eszkozok/szotar_alap/beiras/teszt_szures.py

A két rossz hely az 1. javításadagból való (F241-KU28.7, független ellenőr): a javaslat a teljes verset adta, a jelzés
tartománya csak a fordított idézet elejét fedte, ezért a maradék a cellában kétszer állt volna."""
import os
import sys
import unittest

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import szures  # noqa: E402

REPO = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..')

H0875 = ('beloved Song 4:15 ', 'מִן־לְבָנוֺן וְנוֺזְלִים', ' בְּאֵר מַיִם חַיִּים גַּנִּים מַעְיַן.',
         'מַעְיַן גַּנִּים בְּאֵר מַיִם חַיִּים וְנוֺזְלִים מִן־לְבָנוֺן',
         'beloved Ct 4:15 מַעְיַן גַּנִּים בְּאֵר מַיִם חַיִּים וְנוֹזְלִים מִן־לְבָנוֹן. 2. pit (= בּוֹר)')
H4693 = ('2Kin 19:24 = Isa 37:25; ', 'מ וְעָרֵי ׳אַשּׁוּר מ׳ וּלְמִנִּי', ' נָהָר וְעַד לְמִנִּי יָבוֺא וְעָדֶיךָ Micah 7:12',
         'וְעָדֶיךָ יָבוֺא לְמִנִּי אַשּׁוּר וְעָרֵי מ׳ וּלְמִנִּי מ׳ וְעַד נָהָר',
         'Is 37:25; וְעָדֶיךָ יָבוֹא לְמִנִּי אַשּׁוּר וְעָרֵי מ׳ וּלְמִנִּי מ׳ וְעַד נָהָר Mi 7:12')


def fut(elott, regi, utan, uj, sef):
    return szures.kettozes(elott + regi + utan, len(elott), len(elott + regi), regi, uj, sef)


class Kettozes(unittest.TestCase):
    def test_a_ket_talalt_hely(self):
        self.assertEqual(fut(*H0875), sorted(['באר', 'מים', 'חיים', 'גנים', 'מעין']))
        self.assertEqual(fut(*H4693), sorted(['נהר', 'ועד', 'למני', 'יבוא', 'ועדיך']))

    def test_a_maradek_a_csere_elott_is_szamit(self):
        self.assertEqual(fut('x מַיִם ', 'רַבִּים', ' Gen 1:1', 'מַיִם רַבִּים', 'מַיִם רַבִּים'), ['מים'])

    def test_a_bovitett_tartomany_atmegy(self):
        for (elott, regi, utan, uj, sef), strong in ((H0875, 'L01620'), (H4693, 'L09013')):
            tobb = szures.pontositas(REPO)[strong][0]
            self.assertTrue(utan.startswith(tobb), strong)
            self.assertEqual(fut(elott, regi + tobb, utan[len(tobb):], uj, sef), [], strong)

    def test_ami_a_sefariaban_is_ketszer_all_jo(self):
        # L07931, H4150: a „חגים” a hivatkozás két oldalán valóban kétszer áll
        self.assertEqual(fut('Neh 10:34; ', '|| חנים Ezek 46:11;', ' חגים חדשׁים 45:17;', '|| חגים Ezek 46:11;',
                             'Ne 10:34; ‖ חגים Ez 46:11; חגים חדשׁים 45:17'), [])

    def test_a_futamon_tul_es_egybetus_szora_nem_jelez(self):
        self.assertEqual(fut('', 'רַבִּים', ' Gen 1:1 מַיִם', 'מַיִם רַבִּים', ''), [])
        self.assertEqual(fut('', 'רַב', ' מ׳', 'מ׳ רַב', ''), [])


if __name__ == '__main__':
    unittest.main()
