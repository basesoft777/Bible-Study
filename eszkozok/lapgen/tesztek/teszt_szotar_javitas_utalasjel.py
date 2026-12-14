"""A BDB-ZAROJEL utalásjeles álpozitívja (F241-D20, C_zarojel (d)): a Kautzsch/Marti-utalás egyoldalú „)”-je nem
zárójel, a valódi párosítatlan zárójel viszont továbbra is hiba.

* álpozitív: „(K^§ 60, l))”, „K^§ 57 b) 7))”, „[בִּאישׁ K^§ 11, 8b)]”, „(K^§ 47, Beisp. 1) a))” → nincs hiba
  (a régi mérés mindegyiket hibának számolta);
* valódi hiba marad: a hiányzó záró a jel mellett („(K^§ 15 e) … (vö.”), a Gesenius/Driver-utalás „)”-je
  („Ges^§ 67v)”) valódi zárójel, a láncon kívüli betű+„)” („vö. √ 2a)”) is;
* a puszta szám csak akkor jel, ha „)” vagy betűjel követi („(K^§ 33, 2)” zárójel);
* a nyersjel-kapu ugyanígy mér (a lapgen és a számláló egy függvényt használ).
"""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from lapgen.bemenet import szotar_javitas as SJ  # noqa: E402

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

# valós BDB-részletek (adat/bdb_szakasz_hu.tsv; az angol szakasz ugyanígy áll)
ALPOZITIV = (
    'H153. edra אֶדְרַע (K^§ 60, l)) [nőnemű] kar',                       # H0153
    '(Ezsd 4:13 után álló participium K^§ 57 b) 7)); — Ezsd 4:12',        # H0749
    'H873. bish [בִּאישׁ K^§ 11, 8b)] melléknév rossz',                   # H0873
    'nőnemű egyes szám (מטית K^§ 47, Beisp. 1) a)); 3. hímnemű',           # H4291
    '(Qr חֲטָאָךָ K^§ 57 a) β)), több',                                    # H2399
    'H5928. alath [עֲלָת K^§ 56, a) β) 2] nőnemű főnév',                  # görög alpont
    'emphaticus מְדִינְתָּא (M^§ 72 c)) Ezsd 5:8',                         # Marti
    'H7985. sholtan שָׁלְטָן (K^§ 61. 3, Belsp, a)) noun masculine Dan 7:6',  # H7985 (Belsp = Beisp. OCR)
)


class Alpozitiv(unittest.TestCase):
    def test_utalasjel_nem_hiba(self):
        for t in ALPOZITIV:
            with self.subTest(t=t):
                self.assertTrue(SJ._zarojel_verem(t), 'a régi mérés hibát lát: %r' % t)
                self.assertEqual(SJ.zarojel_hibak(t), [], t)

    def test_jelek_helye(self):
        t = '(x participium K^§ 57 b) 7)); — Ezsd'
        self.assertEqual([t[i - 1:i + 1] for i in SJ.utalasjelek(t)], ['b)', '7)'])


class ValodiHibaMarad(unittest.TestCase):
    def test_hianyzo_zaro_a_jel_mellett(self):
        # H0228-szerű: a „(K^§ 15 e)” jel-olvasatban nyitva marad, és nincs fölös „)”: a hiba áll
        t = 'participium אֵוֵה (K^§ 15 e) 3:22. (vö. Dán 3:19'
        self.assertTrue(SJ.zarojel_hibak(t))

    def test_jel_mellett_mas_hiba(self):
        # a jel kihagyása után is páratlan: az eredeti hibalista marad
        t = 'אֶדְרַע (K^§ 60, l)) [nőnemű] kar (arab'
        self.assertEqual(SJ.zarojel_hibak(t), SJ._zarojel_verem(t))
        self.assertTrue(SJ.zarojel_hibak(t))

    def test_gesenius_driver_nem_utalasjel(self):
        for t in ('Zsolt 33:10 Ges^§ 67v); 2', 'vö. Dr^§ 141, 142); (', 'vö. Sta^§ 192 a) nőnemű'):
            with self.subTest(t=t):
                self.assertEqual(SJ.utalasjelek(t), [])
                self.assertTrue(SJ.zarojel_hibak(t))

    def test_laccon_kivuli_betujel(self):
        t = '(fűszerek) égetései; vö. √ 2a) atyáidért'           # H4955: nincs §-lánc
        self.assertEqual(SJ.utalasjelek(t), [])
        self.assertTrue(SJ.zarojel_hibak(t))

    def test_belsp_utan_valodi_paratlan_marad(self):
        # a „Belsp” (Beisp. OCR) a láncban jel, de a lánc utáni valódi páratlan „)” hiba marad
        # (a) a „Belsp,” és a „Belsp.” alak a láncban jel: ezt csak az új regex engedi (a régi `Beisp\.` nem)
        for t in ('שָׁלְטָן (K^§ 61. 3, Belsp, a)) főnév', 'שָׁלְטָן (K^§ 61. 3, Belsp. a)) főnév'):
            with self.subTest(t=t):
                self.assertEqual(SJ.zarojel_hibak(t), [], t)
        # (b) a lánc utáni valódi páratlan „)” hiba marad
        t = 'שָׁלְטָן (K^§ 61. 3, Belsp, a)) főnév Dan 7:6) tovább'
        self.assertTrue(SJ.zarojel_hibak(t))

    def test_puszta_szam_zarojel(self):
        t = 'תְּהַנְזִ֑ק K^§ 33, 2) Ezsd 4:13'
        self.assertEqual(SJ.utalasjelek(t), [])
        self.assertTrue(SJ.zarojel_hibak(t))

    def test_paros_szoveg_valtozatlan(self):
        for t in ('(K^§ 33, 2) Ezsd', 'nincs zárójel', '(K^§ 57 a) főnév'):
            with self.subTest(t=t):
                self.assertEqual(SJ.zarojel_hibak(t), SJ._zarojel_verem(t))


class NyersjelKapuUgyanigy(unittest.TestCase):
    def test_kapu_atmegy_az_utalasjelen(self):
        t = ALPOZITIV[0]
        self.assertEqual(SJ.nyersjel_hibak('BDB', 'H0153', [('1', t)], [[t]]), [])

    def test_kapu_fog_valodi_hibat(self):
        t = 'vö. Dr^§ 141, 142); ('
        self.assertTrue(SJ.nyersjel_hibak('BDB', 'H6258', [('1', t)], [[t]]))


if __name__ == '__main__':
    unittest.main()
