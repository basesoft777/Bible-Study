"""K47 (F241-D20, DT-F241tm7): a BDB-szakasz tartalék-glosszája nem ad nem-jelentést.

A régi út a `bdb_olvasoi_glossza` után a `gondolatjel_utani_glossza` végén kapu nélkül, majd a `_szakasz_glossza`-ban
kapuval is az `alak_utani_glossza`-t hívta; ez a héber szó utáni első kisbetűs futamot adta („consecutivummal”,
„forrásé”). A mérés: a 4 376 tartaléksor 100-as véletlen mintájában 11/100 volt helyes; a javítás után 441 sor kap
glosszát, 3 935 üres (az üres jobb a tévesnél). A valós szövegek az `adat/bdb_szakasz_hu.tsv` sorai (B78 után).

* nem-jelentés → None: H5774/3 „consecutivummal”, H7061/3 „forrásé” (alak-utáni ág), H1570/2 „— csak” csonk;
* a gondolatjel utáni valódi jelentés megmarad: H2973/3 „bolondul tesz vagy cselekszik”, H7776/2 „róka”.
"""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from lapgen.bemenet import kartya as K  # noqa: E402
from lapgen.bemenet import kartya_lap as KL  # noqa: E402

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

H5774_3 = ('Qal perfectum 3. hímnemű többes szám וְעָפוּ consecutivummal Ézs 11:14; imperfectum 3. hímnemű egyes szám '
           'יָעוּף Jób 20:8; Zsolt 91:5 + Péld 23:5b Qr (> Kt ועוף [van d. H.], vagy ועיף [Ginsb]); וַיָּעֹ֑ף 2Sám 22:11')
H7061_3 = ('Qal perfectum 3. hímnemű egyes szám consecutivummal וְקָמַץ 3Móz 2:2; 5:12 (mindkettő tárgyesettel '
           'קֻמְצוֺ מְלֹא + מִן forrásé), 4Móz 5:26 (tárgyesettel + מִן forrásé; mind P).')
H1570_2 = ('[גָּלַשׁ] ige ülni, felülni, esetleg hanyatt is dőlni (vö. arab […] felülni; így Thes De és mások (nem Ew)) '
           '— csak')
H2973_3 = ('Niph`al perfectum 3. hímnemű többes szám נוֺאֲלוּ Ézs 19:3; Jer 5:4; וְנֹאָ֑לוּ 50:36; 1. többes szám '
           'נוֺאַלְנוּ 4Móz 12:11; — bolondul tesz vagy cselekszik: —')
H7776_2 = ('I. שׁוּעָל hímnemű főnév^Én 2:15 róka, talán sakál is; — status absolutus ׳שׁ Neh 3:25; többes szám '
           'שׁוּעָלִים Bír 15:4 +, ׳שֻׁ Ez 13:4; Én 2:15 b; — róka (valószínűleg) Neh 3:25; Én 2:15 (a versben kétszer)')


class NemJelentes(unittest.TestCase):
    def test_alak_utani_ag_nem_ad_glosszat(self):
        # a régi út: „consecutivummal”, ill. „forrásé”
        self.assertIsNone(K.gondolatjel_utani_glossza(H5774_3))
        self.assertIsNone(KL._szakasz_glossza('Qal', '', H5774_3, False))
        self.assertIsNone(K.gondolatjel_utani_glossza(H7061_3))
        self.assertIsNone(KL._szakasz_glossza('Qal', '', H7061_3, False))

    def test_csak_csonk(self):
        # a régi út: „csak”
        self.assertIsNone(K.gondolatjel_utani_glossza(H1570_2))


class ValodiJelentesMarad(unittest.TestCase):
    def test_gondolatjel_utani_jelentes(self):
        self.assertEqual(KL._szakasz_glossza('Niph`al', '', H2973_3, False), 'bolondul tesz vagy cselekszik')
        self.assertEqual(K.gondolatjel_utani_glossza(H7776_2), 'róka')


if __name__ == '__main__':
    unittest.main()
