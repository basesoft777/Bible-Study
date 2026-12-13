"""F241-K45 (DT-F241z): az `eszkozok/vers_szabaly_pont.py` szabályainak egységtesztje, kitalált Macula-sorokon (DB és repóadat nélkül).

Minden teszt a szabály nélkül bukna: a jelölt sor a szabály kimenete, a nem jelölt eset a szabály határa.
Futtatás: python eszkozok/teszt_vers_szabaly_pont.py
"""
import os
import sys
import unittest

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vers_szabaly_pont as V  # noqa: E402

_n = [0]


def sor(szo, lemma='', strong='', morf='', karoli='1Móz 1:1'):
    _n[0] += 1
    return {'xml_id': 'x%05d' % _n[0], 'szo': szo, 'lemma': lemma, 'strong': strong, 'morf': morf, 'karoli': karoli}


def szo(ref, *reszek):
    return {'ref': ref, 'reszek': list(reszek)}


PONTOK = {k: {'szakasz': '', 'resz': 'II' if k[0] == 'H3068' else ('I' if k[0] == 'H1961' else ''),
              'utvonal': u, 'szoveg': ''}
          for k, u in {('H3068', 8): '-/1/a', ('H3068', 9): '-/1/b', ('H3068', 10): '-/1/c', ('H3068', 11): '-/1/d',
                       ('H3068', 12): '-/1/e', ('H3068', 13): '-/1/f', ('H3068', 14): '-/1/g', ('H3068', 15): '-/1/h',
                       ('H3068', 16): '-/2', ('H6635', 13): '-/4/a', ('H6635', 14): '-/4/b', ('H6635', 15): '-/4/c',
                       ('H1961', 7): 'Qal/2/a'}.items()}
LISTA = [{'strong': 'H6440', 'valtozat': v, 'szerep': 'elöljárós összetétel (%s)' % v, 'glossza': 'g-' + v}
         for v in ('lifne', 'millifne', 'mipne', 'alpne', 'mealpne')]


def futtat(*szavak):
    return V.jelol([('GEN 1:1', list(szavak))], PONTOK, LISTA)


class Panim(unittest.TestCase):
    def test_lifne(self):
        ki = futtat(szo('a!1', sor('לִ', 'לְ', '', 'R'), sor('פְנֵי', 'פָּנֶה', 'H6440', 'Ncbpc')),
                    szo('a!2', sor('יְהוָה', 'יהוה', 'H3068', 'Np')))
        self.assertEqual([(d['szabaly'], d['valtozat'], d['glossza']) for d in ki], [('nyelvtani_panim', 'lifne', 'g-lifne')])
        self.assertEqual(ki[0]['utvonal'], '')          # szerep, nem jelentéspont

    def test_millifne_mipne_alpne_mealpne(self):
        ki = futtat(szo('a!1', sor('מִ', 'מִן', 'H4480', 'R'), sor('לִּ', 'לְ', '', 'R'), sor('פְנֵי', 'פָּנֶה', 'H6440', 'Ncbpc')),
                    szo('a!2', sor('מִ', 'מִן', 'H4480', 'R'), sor('פְּנֵי', 'פָּנֶה', 'H6440', 'Ncbpc')),
                    szo('a!3', sor('עַל', 'עַל', 'H5921', 'R')), szo('a!4', sor('פְּנֵי', 'פָּנֶה', 'H6440', 'Ncbpc')),
                    szo('a!5', sor('מֵ', 'מִן', 'H4480', 'R'), sor('עַל', 'עַל', 'H5921', 'R')),
                    szo('a!6', sor('פְּנֵי', 'פָּנֶה', 'H6440', 'Ncbpc')))
        self.assertEqual([d['valtozat'] for d in ki], ['millifne', 'mipne', 'alpne', 'mealpne'])

    def test_onallo_fonev_es_absolutus_nem(self):
        ki = futtat(szo('a!1', sor('פְּנֵי', 'פָּנֶה', 'H6440', 'Ncbpc')),                                   # „arca”: főnév
                    szo('a!2', sor('לְ', 'לְ', '', 'R'), sor('פָנִים', 'פָּנֶה', 'H6440', 'Ncbpa')),          # לְפָנִים „azelőtt”
                    szo('a!3', sor('בְּ', 'בְּ', '', 'R'), sor('פָנָי', 'פָּנֶה', 'H6440', 'Ncbpc')))        # בְּפָנַי: nincs a döntésben
        self.assertEqual(ki, [])


class Yhwh(unittest.TestCase):
    def elohim(self, alak):
        return futtat(szo('a!1', sor('יְהוָה', 'יהוה', 'H3068', 'Np')), szo('a!2', sor(alak, 'אֱלֹהִים', 'H0430', 'Ncmpc')))

    def test_elohim_szuffixumok(self):
        self.assertEqual(self.elohim('אֱלֹהֶיךָ')[0]['utvonal'], '-/1/a')      # segol: hímnem
        self.assertEqual(self.elohim('אֱלֹהַיִךְ')[0]['utvonal'], '-/1/g')     # patah: nőnem
        self.assertEqual(self.elohim('אֱלֹהֵיכֶם')[0]['utvonal'], '-/1/b')
        self.assertEqual(self.elohim('אֱלֹהַי')[0]['utvonal'], '-/1/f')        # „Istenem”
        self.assertEqual(self.elohim('אֱלֹהֵי'), [])                           # status constructus (יהוה אֱלֹהֵי יִשְׂרָאֵל): nem pont

    def test_ani_elsobbseg(self):
        ki = futtat(szo('a!0', sor('אֲנִי', 'אֲנִי', 'H0589', 'Pp1cs')), szo('a!1', sor('יְהוָה', 'יהוה', 'H3068', 'Np')),
                    szo('a!2', sor('אֱלֹהֵיכֶם', 'אֱלֹהִים', 'H0430', 'Ncmpc')))
        self.assertEqual([(d['szabaly'], d['utvonal']) for d in ki], [('yhwh_ani', '-/2')])

    def test_cebaot(self):
        ki = futtat(szo('a!1', sor('יְהוָה', 'יהוה', 'H3068', 'Np')), szo('a!2', sor('צְבָאוֹת', 'צָבָא', 'H6635', 'Ncbpa')))
        self.assertEqual([(d['strong'], d['utvonal']) for d in ki], [('H6635', '-/4/c')])
        ki = futtat(szo('a!1', sor('יְהוָה', 'יהוה', 'H3068', 'Np')), szo('a!2', sor('אֱלֹהֵי', 'אֱלֹהִים', 'H0430', 'Ncmpc')),
                    szo('a!3', sor('הַ', 'הַ', '', 'Td'), sor('צְּבָאוֹת', 'צָבָא', 'H6635', 'Ncbpa')))
        self.assertEqual([(d['strong'], d['utvonal']) for d in ki], [('H6635', '-/4/a')])
        ki = futtat(szo('a!1', sor('צְבָא', 'צָבָא', 'H6635', 'Ncbsc')))            # „serege”: egyes szám, nem a név
        self.assertEqual(ki, [])

    def test_yhwh_elohim_cebaot_nem_jelol(self):
        # Zsolt 59:6, 80:5, 80:20, 84:9: יהוה אֱלֹהִים צְבָאוֹת — a BDB a H6635 4.c-ben idézi; sem a H3068, sem a H6635 nem kap szabálysort
        for alak in ('אֱלֹהִים', 'אֱלֹהֵי'):
            ki = futtat(szo('a!1', sor('יְהוָה', 'יהוה', 'H3068', 'Np')), szo('a!2', sor(alak, 'אֱלֹהִים', 'H0430', 'Ncmpa')),
                        szo('a!3', sor('צְבָאוֹת', 'צָבָא', 'H6635', 'Ncbpa')))
            self.assertEqual([d for d in ki if d['strong'] == 'H3068'], [], alak)
        # a határ: szuffixumos alak után nem áll H6635, a szabály továbbra is jelöl
        self.assertEqual(self.elohim('אֱלֹהֶיךָ')[0]['utvonal'], '-/1/a')

    def test_malak_nem_jelol(self):
        ki = futtat(szo('a!1', sor('מַלְאַךְ', 'מַלְאָךְ', 'H4397', 'Ncmsc')), szo('a!2', sor('יְהוָה', 'יהוה', 'H3068', 'Np')))
        self.assertEqual([d for d in ki if d['strong'] == 'H4397'], [])


class Wayhi(unittest.TestCase):
    def test_idohatarozo(self):
        ki = futtat(szo('a!1', sor('וַ', 'וְ', '', 'C'), sor('יְהִי', 'הָיָה', 'H1961', 'Vqw3ms')),
                    szo('a!2', sor('כְּ', 'כְּ', '', 'R'), sor('בוֹא', 'בּוֹא', 'H0935', 'Vqc')))
        self.assertEqual([(d['szabaly'], d['valtozat'], d['utvonal']) for d in ki], [('wayhi', 'alpha_beta', 'Qal/2/a')])
        ki = futtat(szo('a!1', sor('וַ', 'וְ', '', 'C'), sor('יְהִי', 'הָיָה', 'H1961', 'Vqw3ms')),
                    szo('a!2', sor('בַּ', 'בְּ', '', 'Rd'), sor('', 'הַ', '', 'Td'), sor('יּוֹם', 'יוֹם', 'H3117', 'Ncmsa')))
        self.assertEqual([d['valtozat'] for d in ki], ['gamma_zeta'])

    def test_nem_idohatarozo(self):
        # וַיְהִי דְבַר יהוה („és lőn az Úr szava”): nem a 2.a pont
        ki = futtat(szo('a!1', sor('וַ', 'וְ', '', 'C'), sor('יְהִי', 'הָיָה', 'H1961', 'Vqw3ms')),
                    szo('a!2', sor('דְבַר', 'דָּבָר', 'H1697', 'Ncmsc')))
        self.assertEqual(ki, [])


class Bizonyitek(unittest.TestCase):
    def test_idezet_nelkul_megall(self):
        pontok = {k: dict(v, szoveg='with אֱלֹהֶיךָ ׳י צְבָאוֺת אֱלֹהֵי הַצְּבָאוֺת אלהיכם אלהינו אלהיהם אלהיו אלהי אלהים יהוה אני וַיְהִי')
                  for k, v in PONTOK.items()}
        V.bizonyitek_ellenoriz(pontok)
        pontok[('H1961', 7)]['szoveg'] = 'come to pass'           # a pont nem idézi a fordulatot → nincs szabály
        with self.assertRaises(SystemExit):
            V.bizonyitek_ellenoriz(pontok)

    def test_egyezes(self):
        vj = {('H1961', '1Móz 1:1'): [('biztos', 'I', 'Qal/2/a')]}
        d = {'strong': 'H1961', 'karoli_vers': '1Móz 1:1', 'szabaly': 'wayhi', 'resz': 'I', 'utvonal': 'Qal/2/a'}
        self.assertEqual(V.egyezes(d, vj), ('biztos', 'igen'))
        self.assertEqual(V.egyezes(dict(d, karoli_vers='1Móz 1:2'), vj), ('nem', ''))


if __name__ == '__main__':
    unittest.main(verbosity=1)
