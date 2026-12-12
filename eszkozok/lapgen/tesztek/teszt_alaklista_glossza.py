"""DT-F241tm10/tm11: az alaklistával nyíló BDB-szakasz glosszája (C–H csoport) és a gondolatjeles tartalék kapuja.

A tesztek a javítás nélkül buknának: a `szotari_glossza.alaklista_utani_glossza`, az igehely/egyenlőségjel utáni
előtag-levágás és a gondolatjeles tartalék zárójel- és nyelvtani-alak kapuja a javítás előtt nem létezett. A szövegek az
`adat/bdb_szakasz_hu.tsv` sorainak (B78 után) rövidített, szó szerinti részletei.
"""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
import szotari_glossza as S  # noqa: E402
from lapgen.bemenet import kartya as K  # noqa: E402
from lapgen.bemenet import kartya_lap as KL  # noqa: E402

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')


class AlaklistaGlossza(unittest.TestCase):
    def test_igehely_utan(self):    # C, H3615/23
        hu = 'Pu`al perfectum 3. többes szám כָּלּוּ Zsolt 72:20 befejeztetni, véget érni; imperfectum 3. hímnemű többes szám וַיְכֻלּוּ 1Móz 2:1 elkészíttetni (P).'
        self.assertEqual(KL._szakasz_glossza('Pu`al', None, hu, False), 'befejeztetni, véget érni')

    def test_pontosvesszo_es_kotojel(self):    # C, H0270/4
        hu = 'Niph`al perfectum 3. többes szám נאֹחֲזוּ Józs 22:9; imperativus הֵאָֽחֲזוּ 34:10; participium נֶאֱחָז 1Móz 22:13; — megfogatik 1Móz 22:13.'
        self.assertEqual(S.alaklista_utani_glossza('Niph`al', hu), 'megfogatik')

    def test_nem_glossza_marad_ures(self):
        # csak alaklista (H0006/3): nincs jelentés
        self.assertIsNone(S.alaklista_utani_glossza('Qal', 'Qal perfectum ׳א 4Móz 21:30 és máshol; אָֽבְדוּ Zsolt 10:16 + stb.; imperfectum יאֹבַד Jób 3:3'))
        # kettősponttal bevezetett magyarázat, idézett mondat, ragozott alak
        self.assertIsNone(S.alaklista_utani_glossza('Niph`al', 'Niph`al perfectum נִדְבְּרוּ Mal 3:16; kölcsönös értelemben: beszélni egymással, társalogni, Mal 3:16'))
        self.assertIsNone(S.alaklista_utani_glossza('Qal', 'Qal perfectum נִכְסָ֑תָּה Dán 5:10 beiktattam királyomat'))
        self.assertIsNone(S.alaklista_utani_glossza('Qal', 'Qal participium רֹכֵב Bír 5:10 majdnem = a kánaániták földje'))

    def test_egyenlosegjel_es_igehely_elotag(self):    # D H0310/17, E H1121/5
        self.assertEqual(S.bdb_olvasoi_glossza('c.', None, 'c. עַלאַֿחֲרֵי Ez 41:15 mellett, valaminek a hátánál.'), 'mellett, valaminek a hátánál')
        self.assertEqual(S.bdb_olvasoi_glossza('b.', None, 'b. דֹדֵיהֶן בְּנֵי = unokatestvérek 4Móz 36:11.'), 'unokatestvérek')
        self.assertIsNone(S.bdb_olvasoi_glossza('d.', None, 'd. דִּי עַל Dán 3:19 nem kötőszó, hanem azt jelenti: azon felül, ami ...'))

    def test_hebrew_elotag_bovitve_es_leiro(self):    # F H4100/23, H H5750/6
        self.assertEqual(S.bdb_olvasoi_glossza('a.', None, 'a. בַּמָּה_9, בַּמֶּה_19 miben ? 2Móz 22:26; Bír 16:5'), 'miben ?')
        self.assertEqual(S.alaklista_utani_glossza('a.', 'a. (a) a folytatódást, kitartást kifejezve, rendszerint a múltban: még, mindig, 1Móz 18:22'), 'még, mindig')


class GondolatjelKapu(unittest.TestCase):
    def test_zarojelben_allo_gondolatjel(self):    # H9003/15
        hu = ('A בְּ az állítmányt vezeti be (a Beth essentiae, — gyakori az arabban: Qor 2:79 és Isten nem hívők '
              '[vö. a francia en — en honnête homme]; l. W^AG ii. § 56 a): tudniillik')
        self.assertIsNone(K.gondolatjel_utani_glossza(hu))

    def test_nyelvtani_alak_nem_jelentes(self):    # H4672/25
        hu = '2. nőnemű egyes szám נִמְצָאַיִךְ Ézs 22:3; נִמְצָאוֺת 1Móz 19:15; Bír 20:48; — a Qal szenvedő alakja, megtalálják:'
        self.assertIsNone(K.gondolatjel_utani_glossza(hu))
        self.assertIsNone(KL._szakasz_glossza('2', None, hu, False))

    def test_valodi_jelentes_megmarad(self):
        self.assertEqual(K.gondolatjel_utani_glossza('Qal perfectum גָּדַר Jób 19:8; — befal, elzár; ...'), 'befal, elzár')


if __name__ == '__main__':
    unittest.main()
