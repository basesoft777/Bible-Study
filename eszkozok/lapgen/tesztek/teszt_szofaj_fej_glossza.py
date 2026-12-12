"""DT-F241tm7: a szófaj-előtagos BDB-fej („[lemma] ige/főnév … <jelentés>”) glosszája a `szotari_glossza.
bdb_olvasoi_glossza`-ban. A bemenetek a `adat/bdb_szakasz_hu.tsv` valódi sorainak eleje (a K47 mérés pótmintájából és a
véletlen mintából); a javítás előtt mindegyik glossza üres volt."""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from lapgen.tesztek import kozos  # noqa: E402,F401

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

import szotari_glossza as G  # noqa: E402

ESETEK = (
    # (Strong sorszám, jel, szöveg eleje, elvárt glossza)
    ('H1570 2', '', '[גָּלַשׁ] ige ülni, felülni, esetleg hanyatt is dőlni (vö. arab […] felülni; így Thes De és mások '
                    '(nem Ew)) — csak', 'ülni, felülni, esetleg hanyatt is dőlni'),
    ('H2150 2', '', '[זַלְזַל] főnév [hímnemű] (remegő) indák; — csak többes szám: a szőlő indái הַזַּלְזַלִּים Ézs 18:5',
     '(remegő) indák'),
    ('H3401 2', '', 'I. [יָרִיב] főnév [hímnemű] ellenfél, ellenség (Ges^§ 85d); — suffixummal (Sionról), יְדִיבֵךְ Ézs 49:26',
     'ellenfél, ellenség'),
    ('H0870 2', '', 'אֲתַר hímnemű főnév hely (így egyiptomi arámi, nabateus, palmürai; ᵑ9; szír […] hely', 'hely'),
    ('H3956 13', '', 'לִשָּׁן hímnemű főnév^Dán 3:7 nyelv (ᵑ7 szír; l. bibliai héber לָשׁוֺן, √ לשׁן ); — nyelv = beszélt nyelv',
     'nyelv'),
    ('H2368 2', '', 'I. חוֺתָם חֹתָם, főnév hímnemű^Jób 41:7 pecsét, pecsétgyűrű (arámi […]; etióp […] — l. Lag^BN 116)',
     'pecsét, pecsétgyűrű'),
    ('H5518 2', '', 'I. סִיר főnév hímnemű^Jer 1:13 és nőnemű^2Kir 4:38 fazék (valószínűleg idegen szó (egyiptomi ?)',
     'fazék'),
    ('H2763 2', '', 'I. [חָרַם] ige Hiph`il: átok alá vetni, szentelni, kiirtani (MI^17 החרמתה város Kemósnak',
     'átok alá vetni, szentelni, kiirtani'),
    ('H6850 2', '', '[צַפַף] ige Pilpel csipog, pityeg (hangutánzó; késői héber Pilpal ugyanaz)', 'csipog, pityeg'),
    ('H2915 2', '', 'טִיחַ [hímnemű] főnév bevonat, csak טַחְתֶּם אֲשֶׁר הַטִּיחַ אַיֵּה Ez 13:12.', 'bevonat'),
)
NINCS = (
    # a fej után nem jelentés áll: tulajdonnév, bizonytalanság, nyelvtani megjegyzés
    ('H8664 2', '', '[תִּשְׁבֶּה] tulajdonnév, helynév (a fenti √-ből ); — olv. valószínűleg גִלְעָד מִתִּשְׁבֵּה'),
    ('H5781 2', '', '[עוּק] ige kétséges (ha helyes, arámi alak (vö. עוּק, ) a צוּק helyett nyomni, így Thes és mások); — csak'),
    ('H7914 2', '', '[שְׂכִיָּה] nőnemű főnév, nagyon bizonytalan, csak többes szám status constructus שְׂכִיּוֺת'),
    ('H8415 2', '', 'תִּהוֺם nőnemű főnév^1Móz 7:11 összesen 7-szer'),   # gyakoriság, nem jelentés
    # szófaj nélkül nincs fej
    ('-', '', '[גָּלַשׁ] ülni, felülni'),
)


class SzofajFej(unittest.TestCase):
    def test_a_fej_utani_jelentes(self):
        for hely, jel, szoveg, vart in ESETEK:
            with self.subTest(hely):
                self.assertEqual(G.bdb_olvasoi_glossza(jel, '', szoveg), vart)

    def test_nem_jelentes_ures(self):
        for hely, jel, szoveg in NINCS:
            with self.subTest(hely):
                self.assertIsNone(G.bdb_olvasoi_glossza(jel, '', szoveg))

    def test_a_meglevo_glossza_es_a_cimke_valtozatlan(self):
        # ahol a régi szabály glosszát adott, a fej-szabály nem fut (a teljes BDB-n mérve: 0 meglévő glossza változott)
        self.assertEqual(G.bdb_olvasoi_glossza('', '', 'egyes szám: úr, gazda'), 'úr, gazda')
        self.assertEqual(G.bdb_olvasoi_glossza('', 'címke', '[גָּלַשׁ] ige ülni'), 'címke')


if __name__ == '__main__':
    unittest.main()
