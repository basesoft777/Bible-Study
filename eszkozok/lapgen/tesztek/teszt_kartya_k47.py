"""K47 (F241-D20, DT-F241tmg): a BDB-szakasz tartalék-glosszája nem ad nem-jelentést.

A régi út a `bdb_olvasoi_glossza` után a `gondolatjel_utani_glossza` végén kapu nélkül, majd a `_szakasz_glossza`-ban
kapuval is az `alak_utani_glossza`-t hívta; ez a héber szó utáni első kisbetűs futamot adta („consecutivummal”,
„forrásé”). A mérés: a 4 376 tartaléksor 100-as véletlen mintájában 11/100 volt helyes; a javítás után 441 sor kap
glosszát, 3 935 üres (az üres jobb a tévesnél). A valós szövegek az `adat/bdb_szakasz_hu.tsv` sorai (B78 után).

* nem-jelentés → None: H5774/3 „consecutivummal”, H7061/3 „forrásé” (alak-utáni ág), H1570/2 „— csak” csonk;
* a gondolatjel utáni valódi jelentés megmarad: H2973/3 „bolondul tesz vagy cselekszik”, H7776/2 „róka”.

DT-F241tmh: a jelentések rendje (`kartya_lap._olvasoi`) a 276. sor körül még hívta az `alak_utani_glossza`-t, így
ugyanarra a szóra a rendben glossza maradt („consecutivummal”), a summaryban üres (H7843-típus); a rend és a summary
ugyanazt a `_szakasz_glossza`-t kapja, a konzisztencia-próba a kettőt veti össze.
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


H7378_4 = ('Qal perfectum 3. hímnemű egyes szám רָב Bír 11:25; imperfectum 3. hímnemű egyes szám יָרִיב Bír 6:31 +, '
           'jussivus יָרֵב Hós 4:4; 1Sám 24:16, לוֺ(בּוֺׅ יָ֫רֶב Bír 6:31-32, וַיָּ֫רֶב 1Móz 31:36 +; infinitivus absolutus '
           'רִיב Jer 50:34 (Ges^§ 73d Kö^i. 509 Ba^NB 80); constructus רִיב Ézs 3:13; participium רָב Ézs 19:20 +; — küzd:')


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
    def test_be_nem_zart_ocr_zarojel_nem_nyit_zarojelet(self):
        # H7378/4: a héber betűk közti soha be nem zárt „(” nem teszi zárójelbelivé a szakasz végi „— küzd:”-t
        self.assertEqual(K.gondolatjel_utani_glossza(H7378_4), 'küzd')

    def test_lezart_zarojelben_a_gondolatjel_nem_jelentes(self):
        self.assertIsNone(K.gondolatjel_utani_glossza('alak (vö. a francia en — en honnête homme) stb.'))

    def test_gondolatjel_utani_jelentes(self):
        self.assertEqual(KL._szakasz_glossza('Niph`al', '', H2973_3, False), 'bolondul tesz vagy cselekszik')
        self.assertEqual(K.gondolatjel_utani_glossza(H7776_2), 'róka')


class GondolatjelSzerkezetiSzabalyok(unittest.TestCase):
    """F241-D20: a gondolatjel jelöltje szerkezetileg nem meghatározás (Strong-független)."""
    H1931_7 = ('a. 1Móz 3:15 ראשׁ ישׁופך הוא ő (ᵐ5 αὐτὸς) a fejedet tapossa, Hós 10:2 ő — gondolataik és tetteik '
               'láthatatlan szemlélője (Che), 13:15 b (ő, a keleti széllel ábrázolt ellenség)')
    H2015_22 = ('Hithpa`el imperfectum 3. nőnemű egyes szám תִּתְהַמֵּךְ Jób 38:14; participium מִתְהַמֵּךְ Bír 7:13; '
                'Jób 37:12; מִתְהַמֶּכֶת 1Móz 3:24; — visszaható és nem átható:')

    def test_igehely_es_par_szo_utan_nem_jelentes(self):
        self.assertIsNone(K.gondolatjel_utani_glossza(self.H1931_7))

    def test_igenem_jellemzes_nem_jelentes(self):
        self.assertIsNone(K.gondolatjel_utani_glossza(self.H2015_22))
        for g in ('visszaható', 'tárgyas', 'műveltető', 'átmenő és tárgyatlan'):
            self.assertIsNone(K.gondolatjel_utani_glossza('Hiph`il imperfectum יָקוּם Jób 1:1; — ' + g + ':'), g)

    def test_igehely_utan_hosszu_eloszo_eseten_a_jelentes_marad(self):
        # az igehely és a „ — ” között 4 szó áll: ez már nem az igehely fordítása, hanem önálló meghatározás
        self.assertEqual(K.gondolatjel_utani_glossza('Qal Ézs 5:1 a szőlő szeretett barátom — szőlőskert gondozása;'),
                         'szőlőskert gondozása')

    def test_igenem_szo_mellett_valodi_jelentes_marad(self):
        self.assertEqual(K.gondolatjel_utani_glossza('Qal imperfectum יָקוּם Jób 1:1; — visszaható módon áll fel;'),
                         'visszaható módon áll fel')


def _rend_glossza(jel, hu):
    """A jelentések rendjének (`_olvasoi`) glosszája egy BDB-szakaszra, kis, kézzel épített bemeneten."""
    class G:
        def cimke_nyers(self, _szotar, _strong, _kulcs):
            return ''

        def jel(self, _szotar, _strong, kulcs, prozai=False):
            return kulcs[1]

    class B:
        def forrasszoveg(self, _bid, _mezo, szoveg, _strong):
            return szoveg

    k = type('K', (), {'g': G(), 'b': B(), 'igehely': lambda self, hely: hely})()
    strong = type('S', (), {'kod': 'H0000'})()
    kk = ('BDB0', jel + '/-/-')
    sz = {'bdb_id': kk[0], 'fej': None, 'szakaszok': [(kk, jel, hu, '', 'illeszkedik')], 'elavult': set()}
    p = type('P', (), {'vers_pont': [], 'pont_nelkul': [], 'gyenge': {}, 'eros': set(),
                       'hordozo': set(), 'nem_idezett': [], 'tartomanyban': []})()
    sor = KL._olvasoi(k, strong, ([sz], {}), p, {})[0][0]
    return None if sor.glossza is None else ' '.join(r if isinstance(r, str) else r.idezet_szoveg()
                                                     for r in sor.glossza.reszek)


class RendEsOsszegzesEgyezik(unittest.TestCase):
    """DT-F241tmh: a jelentések rendje is kimarad az alak-utáni tartalékból, és a rend meg a summary ugyanazt adja."""
    ESETEK = (('Qal', H5774_3), ('Qal', H7061_3), ('Niph`al', H2973_3),
              ('Hiph`il', 'Hiph`il perfectum: kijelenteni, ünnepélyesen elismerni 5Móz 26:17'),
              ('Hoph`al', 'Hoph`al perfectum 3. hímnemű egyes szám וְשֻׁחַת elrontott, tönkretett, forrásról Péld 25:26'))

    def test_a_rendben_nincs_alak_utani_nem_jelentes(self):
        self.assertIsNone(_rend_glossza('Qal', H5774_3))      # „consecutivummal” volt
        self.assertIsNone(_rend_glossza('Qal', H7061_3))      # „forrásé” volt

    def test_a_rend_nem_hivja_az_alak_utani_tartalekot(self):
        regi, K.alak_utani_glossza = K.alak_utani_glossza, lambda *_: self.fail('az alak_utani_glossza hívva')
        try:
            for jel, hu in self.ESETEK:
                _rend_glossza(jel, hu)
        finally:
            K.alak_utani_glossza = regi

    def test_a_rend_es_a_summary_egyezik(self):
        for jel, hu in self.ESETEK:
            summary = KL._szakasz_glossza(jel, '', hu, False)
            self.assertEqual(_rend_glossza(jel, hu), summary, hu[:40])

    def test_a_gondolatjeles_jelentes_a_rendben_is_marad(self):
        self.assertEqual(_rend_glossza('Niph`al', H2973_3), 'bolondul tesz vagy cselekszik')


if __name__ == '__main__':
    unittest.main()
