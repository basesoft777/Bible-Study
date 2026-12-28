#!/usr/bin/env python
"""A Thayer szakaszonkénti fordítási láncának tesztjei (F132; az M3 előfeltételei, fordítás nélkül).

thayer_bemenet.py (betöltő), szolista.py (DT-F132h), thayer_kapuk.py (16_sigla), sigla_gyujt.py, adatblokk.py, forditas.py
(prompt, szakaszsorok, beírás ideiglenes másolaton). Futtatás: python eszkozok/thayer_jelolt/teszt_lanc.py
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ITT)
import adatblokk  # noqa: E402
import forditas as F  # noqa: E402
import sigla_gyujt  # noqa: E402
import szolista  # noqa: E402
import thayer_bemenet as TB  # noqa: E402
import thayer_kapuk as TK  # noqa: E402

GYOKER = TB.GYOKER


def tsv_ir(ut, fej, sorok, megj=None):
    with open(ut, 'w', encoding='utf-8', newline='\n') as f:
        if megj:
            f.write('# ' + megj + '\n')
        f.write('\t'.join(fej) + '\n')
        for r in sorok:
            f.write('\t'.join(r.get(m, '') for m in fej) + '\n')


class Betolto(unittest.TestCase):
    def test_kozos_fuggvenyek_a_128_bol(self):
        # DT-F132d (1): importálva, nem másolva
        self.assertEqual(TB.token(3), '⟪3⟫')
        self.assertEqual(TB.jelentes_szam(3), 'sz3')
        self.assertIs(TB.csoportok, TB.K.csoportok)
        self.assertTrue(TB.K.__file__.endswith(os.path.join('bdb_jelolt', 'szakasz_bemenet.py')))

    def test_g1941(self):
        s = TB.szakaszok('G1941')
        self.assertEqual([x['sorszam'] for x in s], list(range(1, 8)))
        self.assertTrue(s[2]['szoveg'].startswith('1. to put a name upon'))
        self.assertEqual(s[2]['hash'], TB.sha1(s[2]['szoveg']))
        self.assertEqual(TB.szakaszok('G12'), TB.szakaszok('G0012'))
        self.assertIsNone(TB.szakaszok('G99999'))

    def test_ellenoriz(self):
        hibak, stat, _ = TB.ellenoriz()
        self.assertEqual(hibak, [])
        self.assertEqual(stat['szakasz'], 17220)  # F241-K36: + a kettévágott G5356 szakasz; F07 A10 (b): − G1473 sz3 (az I. glossza a fej-bekezdéssel egy szakasz); F186: + a bekezdésen belüli fejnél nyíló, − az összevont azonos útvonalú szakaszok; F203: − a K2c/K2d hamis fejek (összevonva), + a K1d belső fejek


class Szolista(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def test_gerinc_halmaz_normalizalt(self):
        g = szolista.gerinc_strongok()
        self.assertTrue(all(k.startswith('G') and len(k) == 5 for k in g))
        self.assertIn('G0012', g)
        # DT476 / F152.14 (K1–K5 átvezetés): az ISTENTISZT-001-ből szándékosan kikerült a Róm 10:12, 10:14, 2Tim 2:22, 1Pét 1:17 hely, így 10 helyett 6
        # F7.D3 (2026-11-30): az elofordulasok.tsv azóta a végleges ISTENTISZT-001 (DT-F194j) helyeit tartja: a G1941 4 helyen áll
        # (1Kor 1:2, ApCsel 2:21, ApCsel 22:16, Róm 10:13); az elvárás a fájl független számlálásából jön, nem rögzített szám
        hely = set()
        for r in szolista.tsv_dict(szolista.ELOFORDULASOK_UT):
            if 'G1941' in re.split(r'[+\s,;]+', r.get('strong', '')):
                hely.add(r.get('igehely', ''))
        self.assertEqual(g['G1941'], len(hely))
        self.assertEqual(len(hely), 4)

    def test_dinamikus_es_kihagyas(self):
        elof = os.path.join(self.tmp, 'e.tsv')
        tsv_ir(elof, ['id', 'igehely', 'strong'], [{'id': '1', 'igehely': 'Mt 1:1', 'strong': 'G12+H1'},
                                                   {'id': '2', 'igehely': 'Mt 1:2', 'strong': 'G0813'},
                                                   {'id': '3', 'igehely': 'Mt 1:3', 'strong': 'G99999'}])
        sz = TB.szakaszok('G0813')
        ford = os.path.join(self.tmp, 'f.tsv')
        sorok = [{'szotar': 'Thayer', 'strong': 'G0813', 'jelentes_szam': 'sz%d' % x['sorszam'], 'mezo': 'forditas_hu',
                  'forras_hash': x['hash'], 'forditas_hu': 'x', 'allapot': 'sonnet'} for x in sz]
        tsv_ir(ford, F.FEJLEC, sorok)
        l = {r['strong']: r for r in szolista.lista('t', elof, ford)}
        self.assertEqual(set(l), {'G0012', 'G0813'})   # a G99999 nem érvényes Strong-alak
        self.assertEqual((l['G0813']['statusz'], l['G0813']['ok']), ('kihagyva', 'kesz'))
        self.assertEqual((l['G0012']['statusz'], l['G0012']['ok']), ('forditando', 'nincs_szakaszos'))
        self.assertTrue(l['G0012']['proveniencia'].startswith('scope=G0012 | forras=thayer_jelolt/szolista.py'))
        # elavult hash -> újra fordítandó; elavult állapot -> nem érvényes
        sorok[0]['forras_hash'] = 'regi'
        tsv_ir(ford, F.FEJLEC, sorok)
        self.assertEqual(szolista.lista('t', elof, ford)[1]['ok'], 'elavult_hash')
        sorok[0]['forras_hash'] = sz[0]['hash']
        sorok[1]['allapot'] = 'elavult'
        tsv_ir(ford, F.FEJLEC, sorok)
        self.assertEqual(szolista.lista('t', elof, ford)[1]['ok'], 'hianyos')

    def test_mai_lista(self):
        l = szolista.lista('t')
        self.assertGreaterEqual(len(l), 13)
        self.assertTrue(all(r['statusz'] in ('forditando', 'kihagyva') for r in l))


class Sigla(unittest.TestCase):
    def test_kapu(self):
        s = [{'forrasalak': 'cf.', 'allapot': 'besorolt', 'magyar_alak': 'vö.'},
             {'forrasalak': 'WH', 'allapot': 'besorolt', 'magyar_alak': TK.VALTOZATLAN},
             {'forrasalak': 'Rec.', 'allapot': 'jelolt', 'magyar_alak': ''}]
        self.assertEqual(TK.ellenoriz_sigla('cf. WH', 'vö. WH', s)[0], 'RENDBEN')
        self.assertEqual(TK.ellenoriz_sigla('cf. WH', 'lásd WH', s)[0], 'SERTES')
        self.assertEqual(TK.ellenoriz_sigla('WH', 'Westcott–Hort', s)[0], 'SERTES')
        self.assertEqual(TK.ellenoriz_sigla('Rec. text', 'szöveg', s)[0], 'JELZES')
        self.assertEqual(TK.ellenoriz_sigla('semmi', 'semmi', s)[0], 'RENDBEN')

    def test_toldalek_tove_hosszulo_a_e(self):
        """F07.5 (orkesztrátori döntés, 2026-11-02): a szóvégi a/e a toldalék előtt á/é (Septuagintában); a mért esetek: G1944, G5009."""
        s = [{'forrasalak': 'Sept.', 'allapot': 'besorolt', 'magyar_alak': 'Septuaginta', 'tipus': 'rövidítés'}]
        for fordit in ('a Septuagintában', 'Septuagintából', 'Septuaginta', 'a Septuagintát', 'Septuagintája', 'Septuagintával'):
            self.assertEqual(TK.ellenoriz_sigla('in the Sept. often', fordit, s)[0], 'RENDBEN', fordit)
        # negatív: a valódi hiányzó sigla továbbra is bukik
        for fordit in ('a LXX-ben', 'az ószövetségi görög fordításban', 'Septuagin', 'aSeptuagintában'):
            self.assertEqual(TK.ellenoriz_sigla('in the Sept. often', fordit, s)[0], 'SERTES', fordit)
        s = [{'forrasalak': 'x.', 'allapot': 'besorolt', 'magyar_alak': 'Philóne', 'tipus': 'antik szerző'}]
        self.assertEqual(TK.ellenoriz_sigla('x. here', 'Philónéban', s)[0], 'RENDBEN')

    def test_toldalek_tove_a_mert_esetekre(self):
        """A G1944 (mindkét effort) és a G5009 (medium) valódi kimenete: korábban hamis `Sept. -> Septuaginta hiányzik`."""
        import json
        import thayer_bemenet as _TB
        gyoker = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'forditas', 'thayer_api')
        for adag, sp in (('adag7902', 'G1944'), ('adag7903', 'G1944'), ('adag1592', 'G5009')):
            fajl = os.path.join(gyoker, adag, 'kapu_eredmeny.jsonl')
            if not os.path.exists(fajl):
                self.skipTest(fajl)
            r = [json.loads(l) for l in open(fajl, encoding='utf-8') if json.loads(l)['strong'] == sp][0]
            self.assertIn('Septuagint', r['vegleges'])
            eredm = TK.ellenoriz_sigla(_TB.nezet(_TB.szakaszok(sp)), r['vegleges'])
            self.assertNotIn('Sept. -> Septuaginta', eredm[1], (adag, sp))

    def test_kapu_javaslat_es_nincs_egyseges(self):
        # DT-F132j (3): a jóváhagyatlan javaslat nem gátol (besorolatlan); a besorolt `nincs_egyseges` nem ellenőrzött
        s = [{'forrasalak': 'Rec.', 'allapot': 'javaslat', 'magyar_alak': TK.VALTOZATLAN},
             {'forrasalak': 'N.', 'allapot': 'besorolt', 'magyar_alak': TK.NINCS_EGYSEGES}]
        self.assertEqual(TK.ellenoriz_sigla('Rec. N. T.', 'Újszövetség', s), ('JELZES', '0 besorolt sigla rendben; 1 besorolatlan '
                                                                               'sigla a forrásban (nem gátol)'))
        self.assertEqual(TK.ellenoriz_sigla('N. T.', 'Újszövetség', s), ('RENDBEN', '0 besorolt sigla rendben'))

    def test_kapu_besorolt_ures_alak_jelez(self):
        # ELLENOR_F132 4.: a besorolt, üres magyar_alak kitöltetlen besorolás -> JELZES (nem csendes, nem gátol)
        s = [{'forrasalak': 'N.', 'allapot': 'besorolt', 'magyar_alak': ''},
             {'forrasalak': 'cf.', 'allapot': 'besorolt', 'magyar_alak': 'vö.'}]
        e, r = TK.ellenoriz_sigla('cf. N. T.', 'vö. Újszövetség', s)
        self.assertEqual(e, 'JELZES')
        self.assertIn('1 besorolt sigla rendben', r)
        self.assertIn('1 besorolt sigla üres magyar_alak-kal, kitöltetlen', r)
        self.assertIn('N.', r)
        self.assertTrue(TK.atment([('16_sigla', e, r)]))
        # a SERTES elsőbb: a besorolt alak hiánya gátol akkor is, ha kitöltetlen sor is van
        self.assertEqual(TK.ellenoriz_sigla('cf. N. T.', 'lásd Újszövetség', s)[0], 'SERTES')
        # a forrásban nem álló kitöltetlen sor nem számít
        self.assertEqual(TK.ellenoriz_sigla('cf. x', 'vö. x', s), ('RENDBEN', '1 besorolt sigla rendben'))

    def test_kapu_egybetus_sigla_tobbtagu_rovidites(self):
        # ELLENOR_F132 3.: az egybetűs sigla a betű-pont-(szóköz-)betű-pont láncban nem találat
        for alak, szoveg in (('T', 'N. T.'), ('T', 'O. T. 12'), ('T', 'N.T.'), ('R', 'R. V. reads'), ('V', 'A. V.'),
                             ('G', 'G. L. Hahn'), ('L', 'G. L. Hahn')):
            self.assertIsNone(TK._re(alak).search(szoveg), (alak, szoveg))
        for alak, szoveg in (('T', 'G L T Tr WH'), ('T', 'T WH; cf. N. T.'), ('T', 'Gen. T'), ('G', 'R G'), ('L', 'L T Tr'),
                             ('R', 'R G, N. T.')):
            self.assertIsNotNone(TK._re(alak).search(szoveg), (alak, szoveg))
        self.assertIsNone(TK._re('Tr').search('Trench'))
        s = [{'forrasalak': a, 'allapot': 'besorolt', 'magyar_alak': TK.VALTOZATLAN} for a in ('R', 'G', 'L', 'T')]
        # negatív: a forrás egyetlen T-je az N. T.-ben áll -> nincs mit ellenőrizni (korábban hamis SERTES)
        self.assertEqual(TK.ellenoriz_sigla('see N. T. i. 12', 'l. Újszövetség i. 12', s), ('RENDBEN', '0 besorolt sigla rendben'))
        self.assertEqual(TK.ellenoriz_sigla('so R. V.; G. L. Hahn', 'így az angol revideált fordítás; Hahn', s)[0], 'RENDBEN')
        # pozitív: az önálló sigla továbbra is ellenőrzött, a fordítás láncbeli betűje nem pótolja
        self.assertEqual(TK.ellenoriz_sigla('G L T Tr WH', 'G L T Tr WH', s), ('RENDBEN', '3 besorolt sigla rendben'))
        self.assertEqual(TK.ellenoriz_sigla('T WH; N. T.', 'WH; N. T.', s)[0], 'SERTES')

    def test_kapu_new_t_old_t_nem_sigla(self):
        # a G3051 gyökéroka: `of the New T.` (kiírt előtag) -> a `T` a Testament rövidítése, nem a Tischendorf-sigla
        for szoveg in ('like αἱ γραφαί of the New T. in the Epistle', 'the Old T. use', 'New T. usage'):
            self.assertIsNone(TK._re('T').search(szoveg), szoveg)
        # pozitív: az önálló és a más szó utáni T továbbra is sigla
        for szoveg in ('(L T Tr WH)', 'Gen. T', 'Newton T', 'the new T. is', 'T WH; New T.'):
            self.assertIsNotNone(TK._re('T').search(szoveg), szoveg)
        s = [{'forrasalak': 'T', 'allapot': 'besorolt', 'magyar_alak': TK.VALTOZATLAN}]
        # a forrás egyetlen T-je a New T.-ben áll: nincs mit ellenőrizni; a fordításban nem kell `T`
        self.assertEqual(TK.ellenoriz_sigla('of the New T. in', 'az Újszövetségben', s), ('RENDBEN', '0 besorolt sigla rendben'))
        # negatív: ha az önálló T a New T. mellett is áll, a hiánya SERTES
        self.assertEqual(TK.ellenoriz_sigla('T WH; the New T.', 'WH; az Újszövetség', s)[0], 'SERTES')

    # --- F145: a 16. kapu három tűrése (DT-F142b/c) -------------------------------------------------------------------------
    PHILO = [{'forrasalak': 'Philo', 'tipus': 'antik szerző', 'allapot': 'besorolt', 'magyar_alak': 'Philón'}]
    CIM = "(J. G. Müller, Philo's Lehre von der Weltschöpfung, p. 173f)"

    def test_atvetel_mucim_pozitiv(self):
        # (a) a változatlanul átvett műcímben álló sigla nem követeli meg a magyar alakot; a sor nem ellenőrzött, a kimenet megnevezi
        e, r = TK.ellenoriz_sigla(self.CIM, "(J. G. Müller, Philo's Lehre von der Weltschöpfung, o. 173f)", self.PHILO)
        self.assertEqual(e, 'RENDBEN')
        self.assertEqual(r, '0 besorolt sigla rendben; 1 sigla változatlan átvételben, nem ellenőrzött (Philo)')
        # a cím utáni írásjel és a környező szöveg tetszőleges
        self.assertEqual(TK.ellenoriz_sigla(self.CIM, "(Müller J. G., Philo's Lehre von der Weltschöpfung. o. 173)", self.PHILO)[0], 'RENDBEN')

    def test_atvetel_hamis_negativ_ellen(self):
        f2 = "as Philo said of Sarah (J. G. Müller, Philo's Lehre von der Weltschöpfung, p. 173f)"
        # a cím megmaradt, de a folyó szövegbeli Philo nem lett Philón -> SERTES (a műcím nem fedezi a folyó szöveget)
        e, r = TK.ellenoriz_sigla(f2, "ahogy Philo mondta Sáráról (J. G. Müller, Philo's Lehre von der Weltschöpfung, o. 173f)", self.PHILO)
        self.assertEqual((e, r), ('SERTES', 'Philo -> Philón hiányzik'))
        # ugyanez helyesen: a folyó szövegben Philón, a cím változatlan -> a sor ellenőrzött (n = 1), átvétel nem is jelenik meg
        e, r = TK.ellenoriz_sigla(f2, "ahogy Philón mondta Sáráról (J. G. Müller, Philo's Lehre von der Weltschöpfung, o. 173f)", self.PHILO)
        self.assertEqual((e, r), ('RENDBEN', '1 besorolt sigla rendben'))
        # a cím sem maradt meg szó szerint (lefordították) és nincs Philón -> SERTES
        self.assertEqual(TK.ellenoriz_sigla(self.CIM, "(J. G. Müller, Philo világteremtés-tana, o. 173f)", self.PHILO)[0], 'SERTES')
        # a Philón a címben is elfogadható (nem átvétel): a fordító lefordította a nevet
        self.assertEqual(TK.ellenoriz_sigla(self.CIM, "(J. G. Müller, Philón világteremtés-tana, o. 173f)", self.PHILO)[0], 'RENDBEN')

    def test_atvetel_nem_mucim(self):
        # kisbetűs folytatás = folyó angol szöveg, nem műcím: a fordítatlanul hagyott `Philo's use of …` SERTES
        f = "cf. Philo's use of the word"
        self.assertEqual(TK.ellenoriz_sigla(f, "vö. Philo's use of the word", self.PHILO)[0], 'SERTES')
        self.assertEqual(TK.ellenoriz_sigla("Philo, under the word, 3", "Philo, under the word, 3", self.PHILO)[0], 'SERTES')
        # kevesebb mint 3 szó követi a siglát -> nincs átvételi ablak
        self.assertEqual(TK.ellenoriz_sigla("Philo's Lehre von", "Philo's Lehre von", self.PHILO)[0], 'SERTES')
        # az ablak nem szó szerinti (a harmadik szó mást mond) -> nem átvétel
        self.assertEqual(TK.ellenoriz_sigla(self.CIM, "(J. G. Müller, Philo's Lehre a világ teremtéséről, o. 173f)", self.PHILO)[0], 'SERTES')
        # szóhatár: a címet tartalmazó hosszabb szó nem fedez
        self.assertEqual(TK.ellenoriz_sigla(self.CIM, "(J. G. Müller, xPhilo's Lehre von der Weltschöpfung, o. 173f)", self.PHILO)[0], 'SERTES')

    def test_atvetel_csak_egyedi_kivetel(self):
        # F145.14 (DT-F145a (b)): a kivétel csak a G0012 műcímre szól; fordítatlan szerző-sigla minden más szövegkörnyezetben SERTES
        self.assertEqual(TK.ATVETEL_KIVETEL, (('G0012', 'Philo', "Philo's Lehre von der"),))
        self.assertEqual(TK.ellenoriz_sigla(self.CIM, self.CIM, self.PHILO)[0], 'RENDBEN')          # G0012 műcím
        g282 = 'by Philo in de temul.'                                                               # G0282
        self.assertEqual(TK.ellenoriz_sigla(g282, g282, self.PHILO), ('SERTES', 'Philo -> Philón hiányzik'))
        self.assertEqual(TK.ellenoriz_sigla(g282, 'Philón által in de temul.', self.PHILO)[0], 'RENDBEN')
        g4151 = "in Philo's use of the word"                                                          # G4151
        self.assertEqual(TK.ellenoriz_sigla(g4151, g4151, self.PHILO)[0], 'SERTES')
        # nagybetűs, 3+ szavas folytatás sem mentesít, ha nem a kivételes ablak (a korábbi általános szabály megszűnt)
        kulso = "Philo's Treatise On Dreams, p. 4"
        self.assertEqual(TK.ellenoriz_sigla(kulso, kulso, self.PHILO)[0], 'SERTES')
        # szerző-sigla `antik szerző` / `modern szerző` típuson, fordítatlan
        for tipus in ('antik szerző', 'modern szerző'):
            x = [{'forrasalak': 'Xenophon', 'tipus': tipus, 'allapot': 'besorolt', 'magyar_alak': 'Xenophón'}]
            self.assertEqual(TK.ellenoriz_sigla('Xenophon, Cyril 3, 3', 'Xenophon, Cyril 3, 3', x)[0], 'SERTES', tipus)
            self.assertEqual(TK.ellenoriz_sigla('Xenophon, Cyril 3, 3', 'Xenophón, Cyril 3, 3', x)[0], 'RENDBEN', tipus)
            self.assertEqual(TK.ellenoriz_sigla('Xenophon Cyril Anab. Hist. 3', 'Xenophon Cyril Anab. Hist. 3', x)[0], 'SERTES', tipus)

    def test_atvetel_rovidites_nem_mentesul(self):
        # ELLENOR_F145 1a: a `rövidítés` típusú sorra nincs műcím-kivétel: a fordítatlan `cf. Winers Grammar, § 12` SERTES
        cf = [{'forrasalak': 'cf.', 'tipus': 'rövidítés', 'allapot': 'besorolt', 'magyar_alak': 'vö.'}]
        f = 'cf. Winers Grammar, § 12'
        self.assertEqual(TK.ellenoriz_sigla(f, f, cf), ('SERTES', 'cf. -> vö. hiányzik'))
        self.assertEqual(TK.ellenoriz_sigla(f, 'vö. Winers Grammar, § 12', cf), ('RENDBEN', '1 besorolt sigla rendben'))
        # pozitív kontroll: ugyanez a minta szerző-típusnál (Philo-műcím) továbbra is átvétel
        self.assertEqual(TK.ellenoriz_sigla(self.CIM, self.CIM, self.PHILO)[0], 'RENDBEN')

    def test_atvetel_valtozatlan_sor_nem_erintett(self):
        # a `változatlan` sor cél-alakja maga a forrásalak: az átvétel-logika nem érinti
        s = [{'forrasalak': 'Gesenius', 'tipus': 'modern szerző', 'allapot': 'besorolt', 'magyar_alak': TK.VALTOZATLAN}]
        self.assertEqual(TK.ellenoriz_sigla('Gesenius Lex. Hebr. x', 'Lex. Hebr. x', s)[0], 'SERTES')
        self.assertEqual(TK.ellenoriz_sigla('Gesenius Lex. Hebr. x', 'Gesenius Lex. Hebr. x', s), ('RENDBEN', '1 besorolt sigla rendben'))

    def test_ragozas_tures(self):
        # (b) a magyar alak toldalékot kaphat
        h = [{'forrasalak': 'Homer', 'tipus': 'antik szerző', 'allapot': 'besorolt', 'magyar_alak': 'Homérosz'}]
        for fordit in ('Homérosz', 'Homérosztól kezdve', 'Homérosznál', 'Homérosz-tól', '(Homérosztól kezdve)'):
            self.assertEqual(TK.ellenoriz_sigla('from Homer down', fordit, h)[0], 'RENDBEN', fordit)
        # negatív: a forrásalak, a más szó végén álló, vagy a kezdőbetűjében eltérő alak továbbra sem jó
        for fordit in ('Homer kezdve', 'kezdve Ahomérosz', 'nem Hómérosz', 'xHomérosz'):
            self.assertEqual(TK.ellenoriz_sigla('from Homer down', fordit, h)[0], 'SERTES', fordit)
        # a forrás-oldali keresés változatlan: a `Homerus` / `Homeric` nem találat
        self.assertEqual(TK.ellenoriz_sigla('Homeric usage', 'homéroszi', h), ('RENDBEN', '0 besorolt sigla rendben'))
        # rövid cél-alak (<= 3 betű) és könyvrövidítés: nincs toldalék-tűrés (hamis pozitív ellen)
        t = [{'forrasalak': 'Tr', 'tipus': 'kiadás-sigla', 'allapot': 'besorolt', 'magyar_alak': TK.VALTOZATLAN}]
        self.assertEqual(TK.ellenoriz_sigla('Tr reads', 'Trench olvasata', t)[0], 'SERTES')
        b = [{'forrasalak': 'Wis.', 'tipus': 'könyvrövidítés', 'allapot': 'besorolt', 'magyar_alak': 'Bölcs'}]
        self.assertEqual(TK.ellenoriz_sigla('Wis. 3:13', 'Bölcsesség 3:13', b)[0], 'SERTES')
        self.assertEqual(TK.ellenoriz_sigla('Wis. 3:13', 'Bölcs 3:13', b)[0], 'RENDBEN')
        # a pont végű cél-alaknak nincs záró határa (változatlan a korábbihoz képest)
        c = [{'forrasalak': 'cf.', 'tipus': 'rövidítés', 'allapot': 'besorolt', 'magyar_alak': 'vö.'}]
        self.assertEqual(TK.ellenoriz_sigla('cf. x', 'vö. x', c)[0], 'RENDBEN')
        self.assertEqual(TK.ellenoriz_sigla('cf. x', 'vö x', c)[0], 'SERTES')

    def test_szamjegy_elotag_konyvrovidites(self):
        # (c) a könyvrövidítés cél-alakja számjegy mögött is találat (a 11. kapu `4Makk` / `2Makk` alakja)
        m = [{'forrasalak': 'Macc.', 'tipus': 'könyvrövidítés', 'allapot': 'besorolt', 'magyar_alak': 'Makk'}]
        for fordit in ('4Makk 2:19', '(2Makk 9:18; 1Makk 2:38)', 'Makk 2:19', '4 Makk 2:19', 'a 4Makk-ban'):
            self.assertEqual(TK.ellenoriz_sigla('4 Macc. 2:19', fordit, m)[0], 'RENDBEN', fordit)
        # negatív: betű mögött, vagy hosszabb szó részeként nem találat; a hiány SERTES
        for fordit in ('aMakk 2:19', '4Makkabeusok', 'Macc. 2:19', 'semmi'):
            self.assertEqual(TK.ellenoriz_sigla('4 Macc. 2:19', fordit, m)[0], 'SERTES', fordit)
        # a számjegy-előtag csak a könyvrövidítésre vonatkozik
        r = [{'forrasalak': 'cf.', 'tipus': 'rövidítés', 'allapot': 'besorolt', 'magyar_alak': 'vö'}]
        self.assertEqual(TK.ellenoriz_sigla('cf. x', '4vö x', r)[0], 'SERTES')
        # az egybetűs sigla láncszabálya és szigorú szóhatára nem változik (F132.20)
        e = [{'forrasalak': 'T', 'tipus': 'kiadás-sigla', 'allapot': 'besorolt', 'magyar_alak': TK.VALTOZATLAN}]
        self.assertEqual(TK.ellenoriz_sigla('G L T Tr', 'G L Tr', e)[0], 'SERTES')

    def test_kapusor(self):
        e = TK.kapuk_futtat_thayer('⟪1⟫ a', '⟪1⟫ a')
        nevek = [n for n, _, _ in e]
        for n in ('14_szakasz', '15_tiltott', '16_sigla'):
            self.assertIn(n, nevek)

    def test_tabla_determinisztikus_es_kezi_vedett(self):
        # F7.A2: a tábla jóváhagyott (besorolt) állapota és a bemeneti fájlok azóta változtak; a `# forras:` fejlécsor a bemenetek
        # és a kód hash-ét tartalmazza, ezért a tartalmi egyezést e sor nélkül vetjük össze (a számoszlopok és a kézi oszlopok bájtra)
        regi = sigla_gyujt.regi_tabla()
        gy = sigla_gyujt.gyujt()
        ts = sigla_gyujt.bont.fajl_ts(sigla_gyujt.KI_UT)
        gen = sigla_gyujt.fajl_szoveg(sigla_gyujt.osszefesul(gy, regi, ts), ts).split('\n')
        with open(sigla_gyujt.KI_UT, encoding='utf-8', newline='') as f:
            fajl = f.read().split('\n')
        self.assertEqual([s for s in gen if not s.startswith('# forras:')], [s for s in fajl if not s.startswith('# forras:')])
        egy = next(iter(regi))
        regi[egy] = dict(regi[egy], tipus='kiadás-sigla', magyar_alak=TK.VALTOZATLAN, allapot='besorolt')
        uj = sigla_gyujt.osszefesul(gy, regi, 't')
        self.assertIsNone(sigla_gyujt.kezi_valtozatlan(regi, uj))
        self.assertEqual(uj[0]['allapot'], 'besorolt')
        self.assertEqual(len(uj), len(regi))

    def test_tabla_sema(self):
        for r in TK.sigla_betolt():
            self.assertIn(r['gyujtes'], ('minta', 'kiadas_sigla', 'rovidites'))
            self.assertIn(r['allapot'], ('jelolt', 'javaslat', 'besorolt'))
            if r['allapot'] in ('javaslat', 'besorolt'):
                # ELLENOR_F132 4.: a besorolás magyar_alak-ja nem üres: alak, `változatlan` vagy `nincs_egyseges`
                self.assertTrue(r['magyar_alak'], r['forrasalak'])
            if r['allapot'] == 'javaslat':
                # modell-javaslat: nem lekérdezés, a proveniencia `manual`, modellnévvel (CLAUDE.md 1. szabály)
                self.assertRegex(r['besorolas_proveniencia'], r'forras=manual — modell-javaslat \(claude-[\w.-]+\), nem lekérdezés')
                self.assertTrue(r['tipus'])

    def test_javaslat_a_terminologiaval_osszhangban(self):
        # ahol a terminológiai szójegyzék kapus kulcsa a forrásalak, a javasolt magyar alak a szójegyzéké
        term = {}
        for r in adatblokk.terminologia():
            if r.get('kapu') == 'igen':
                term.setdefault(r.get('angol', ''), r.get('magyar', ''))
        n = 0
        for r in TK.sigla_betolt():
            if r['allapot'] in ('javaslat', 'besorolt') and r['forrasalak'] in term:
                n += 1
                self.assertEqual(r['magyar_alak'], term[r['forrasalak']], r['forrasalak'])
        self.assertGreaterEqual(n, 9)

    def test_javaslat_lefedi_a_gerincet(self):
        # DT-F132j (3): minden, a gerincszavakban előforduló jelölt kapott javaslatot (vagy már besorolt)
        for r in TK.sigla_betolt():
            if int(r['gerinc_elofordulas']) > 0:
                self.assertIn(r['allapot'], ('javaslat', 'besorolt'), r['forrasalak'])


class Adatblokk(unittest.TestCase):
    def test_g1941_reszei(self):
        b = adatblokk.blokk('G1941', ts='T')
        for jel in ('**1. Károli-szóalakok**', '**2. Az idézett versek', '**3. Siglák', '**4. Nyelvközi híd**'):
            self.assertIn(jel, b)
        self.assertEqual(b.count('*proveniencia: scope=G0012') + b.count('*proveniencia: scope=G1941'), 4)
        self.assertIn('le nem fedett könyvek: nincs', b)      # 2026-11-01 óta (PR #537) a teljes ÚSZ párosított; a fájlokból mért
        self.assertIn('1Pét 1:17 „És ha Atyának hívjátok őt', b)
        self.assertIn('= H7121', b)

    def test_g1941_cf_a_sigla_tabla_allapota_szerint(self):
        # F145 (DT-F142a): a `cf.` sor megjelenése a sigla-tábla állapotától függ (a #142 jóváhagyása előtt `javaslat`, utána
        # `besorolt`); a teszt ezért fixture-rel méri mindkét állapotot, nem a valódi táblával
        eredeti = TK.sigla_betolt
        try:
            for allapot, magyar, vart in (
                    ('javaslat', TK.VALTOZATLAN, '`cf.` [besorolatlan a sigla-táblában; a terminológia szerint: `vö.`]'),
                    ('besorolt', 'vö.', '`cf.` → `vö.` (próba)')):
                TK.sigla_betolt = lambda ut=None, a=allapot, m=magyar: [
                    {'forrasalak': 'cf.', 'allapot': a, 'magyar_alak': m, 'jelentes': 'próba'}]
                b = adatblokk.blokk('G1941', ts='T')
                self.assertIn(vart, b, allapot)
                if allapot == 'javaslat':
                    self.assertNotIn('`cf.` → ', b)
                else:
                    self.assertNotIn('besorolatlan a sigla-táblában', b)
        finally:
            TK.sigla_betolt = eredeti

    def test_sigla_nincs_egyseges(self):
        # ELLENOR_F132 4.: a besorolt `nincs_egyseges` sor nem alakként jelenik meg, hanem explicit jelöléssel
        eredeti = TK.sigla_betolt
        TK.sigla_betolt = lambda ut=None: [{'forrasalak': 'cf.', 'allapot': 'besorolt', 'magyar_alak': TK.NINCS_EGYSEGES,
                                            'jelentes': 'próba'}]
        try:
            b = adatblokk.blokk('G1941', ts='T')
        finally:
            TK.sigla_betolt = eredeti
        self.assertIn('`cf.` [nincs egységes magyar alak: a szövegkörnyezet szerint — próba]', b)
        self.assertNotIn('→ `nincs_egyseges`', b)

    def test_csoportonkent(self):
        sz = TB.szakaszok('G1941')
        b = adatblokk.blokk('G1941', [sz[6]], ts='T')
        self.assertIn('⟪7⟫ Róm 10:13', b)
        self.assertNotIn('⟪3⟫', b)

    def test_javitassal_jelzes(self):
        # DT333 (2): a G4151 szövege a javítótáblával teljes — tájékoztató sor, nem „a hiányt ne pótold” figyelmeztetés
        b = adatblokk.blokk('G4151', TB.szakaszok('G4151')[:2], ts='T')
        self.assertIn('DT333 (2)', b)
        self.assertNotIn('FIGYELEM', b)

    def test_nincs(self):
        self.assertEqual(adatblokk.blokk('G99999'), 'nincs adatblokk')


class Lanc(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def test_prompt_v5_1(self):
        # DT-F132k (2): a v5.1 = a v5 szó szerint + egyetlen új blokk; a v5 a BDB-é marad (a v5.1 fájl változatlan, a v5.2 alapja)
        with open(os.path.join(os.path.dirname(F.PROMPT_UT), 'prompt_v5_1.md'), encoding='utf-8') as fh:
            v51 = fh.read()
        with open(F.E.PROMPT_V5_UT, encoding='utf-8') as fh:
            v5 = fh.read()
        self.assertNotIn('v5.1', v5)
        blokk_eleje = '## Kiegészítő szabály (v5.1) — Thayer-szócikk'
        vege = '## Ideiglenes terminológia (kötelező megfeleltetés'
        torzs = v51.split('*A v5.0 fejléce, változatlanul:*\n\n', 1)[1]
        i, j = torzs.index(blokk_eleje), torzs.index(vege)
        self.assertEqual(torzs[:i] + torzs[j:], v5)
        p = F.prompt_epit('G1941', TB.szakaszok('G1941'))
        self.assertIn(blokk_eleje, p)
        self.assertNotIn('Verziónapló (v5.1)', p)  # a jelölő fölötti rész nem kerül a promptba

    def test_prompt_v5_2(self):
        # F07 A1, DT-F07j: a Thayer a v5.2-t használja; a v5.2 = a v5.1 szó szerint + egyetlen új (idézőjel) blokk
        self.assertTrue(F.PROMPT_UT.endswith(os.path.join('forditas', 'prompt_v5_2.md')))
        with open(F.PROMPT_UT, encoding='utf-8') as fh:
            v52 = fh.read()
        with open(os.path.join(os.path.dirname(F.PROMPT_UT), 'prompt_v5_1.md'), encoding='utf-8') as fh:
            v51 = fh.read()
        jelolo = F.E.PROMPT_JELOLO
        blokk_eleje = '## Kiegészítő szabály (v5.2) — idézőjelek a Thayer-szócikkben'
        vege = '## Ideiglenes terminológia (kötelező megfeleltetés'
        t52, t51 = v52.split(jelolo, 1)[1], v51.split(jelolo, 1)[1]
        i, j = t52.index(blokk_eleje), t52.index(vege)
        self.assertEqual(t52[:i] + t52[j:], t51)
        p = F.prompt_epit('G1941', TB.szakaszok('G1941'))
        self.assertIn(blokk_eleje, p)
        self.assertIn('Kiegészítő szabály (v5.1) — Thayer-szócikk', p)
        self.assertNotIn('Verziónapló (v5.2)', p)
        # a BDB-lánc a v5.0-t használja: a v5.2 blokk nem kerül a BDB-promptba
        with open(F.E.PROMPT_V5_UT, encoding='utf-8') as fh:
            self.assertNotIn('v5.2', fh.read())

    def test_prompt(self):
        sz = TB.szakaszok('G1941')
        p = F.prompt_epit('G1941', sz)
        self.assertNotIn('{{', p)
        self.assertIn('Strong-szám: G1941', p)
        self.assertIn('### Adatblokk — Thayer G1941', p)
        self.assertIn('⟪1⟫ G1941 — ἐπικαλέω', p)
        self.assertIn('Thayer', p)

    def test_szakasz_sorok(self):
        sz = TB.szakaszok('G0813')
        szoveg = ' '.join('%s m%d' % (TB.token(x['sorszam']), x['sorszam']) for x in sz)
        s = F.szakasz_sorok('G0813', sz, szoveg, 'sonnet', 'claude-sonnet-x', '2026.10.25', 'v4', '')
        self.assertEqual([r['jelentes_szam'] for r in s], ['sz%d' % x['sorszam'] for x in sz])
        self.assertEqual([r['forras_hash'] for r in s], [x['hash'] for x in sz])
        self.assertEqual({r['entry_id'] for r in s}, {'G813'})
        with self.assertRaises(SystemExit):
            F.szakasz_sorok('G0813', sz, '⟪1⟫ csak egy', 'sonnet', 'm', 'd', 'v', '')

    def _munka(self, sp, allapot='sonnet'):
        sz = TB.szakaszok(sp)
        szoveg = ' '.join('%s m%d' % (TB.token(x['sorszam']), x['sorszam']) for x in sz)
        mu = os.path.join(self.tmp, 'munka.tsv')
        tsv_ir(mu, F.FEJLEC, F.szakasz_sorok(sp, sz, szoveg, allapot, 'claude-sonnet-x', '2026.10.25', 'v4', ''), 'munka')
        return mu

    def _forditasok(self, torol=None):
        """A valódi `forditasok.tsv` ideiglenes másolata; `torol`: az ezzel kezdődő sorok nélkül (F145, DT-F142a: a teszt ne függjön
        attól, hogy a valódi táblában vannak-e már az adott Strong szakaszsorai)."""
        ut = os.path.join(self.tmp, 'forditasok.tsv')
        with open(F.FORDITASOK_UT, encoding='utf-8', newline='') as f:
            szoveg = f.read()
        if torol:
            szoveg = ''.join(s + '\n' for s in szoveg.split('\n')[:-1] if not s.startswith(torol))
        with open(ut, 'w', encoding='utf-8', newline='') as f:
            f.write(szoveg)
        return ut, szoveg

    def test_beir_opus_regi_elavul(self):
        mu = self._munka('G0813')
        # F7.D3: állapot-független — a G0813 szakaszsorai nélküli másolaton (az A8 óta a valódi táblában már vannak)
        ut, eredeti = self._forditasok(torol='Thayer\tG0813\tG813\tsz')
        # a valódi táblában a régi `teljes` sor az A8 beírása óta már `elavult`: a másolatban visszaállítjuk az eredeti `opus` állapotot
        i_all = F.FEJLEC.index('allapot')
        sorok = eredeti.split('\n')
        for i, s in enumerate(sorok):
            if s.startswith('Thayer\tG0813\tG813\tteljes\t'):
                c = s.split('\t')
                c[i_all] = 'opus'
                sorok[i] = '\t'.join(c)
        eredeti = '\n'.join(sorok)
        with open(ut, 'w', encoding='utf-8', newline='') as f:
            f.write(eredeti)
        with self.assertRaises(SystemExit):        # --regi-elavult nélkül megáll (DT-F132c (i))
            F.beir(['G0813'], 'sonnet', '2026.10.25', munka_ut=mu, forditasok_ut=ut)
        n = F.beir(['G0813'], 'sonnet', '2026.10.25', regi_elavult=True, munka_ut=mu, forditasok_ut=ut)
        with open(ut, encoding='utf-8', newline='') as f:
            uj = f.read().split('\n')
        regi = eredeti.split('\n')
        valt = [i for i, s in enumerate(regi[:-1]) if uj[i] != s]
        self.assertEqual(len(valt), 1)                      # csak a régi teljes sor
        self.assertIn('\tG0813\tG813\tteljes\t', uj[valt[0]])
        self.assertIn('\telavult\t', uj[valt[0]])
        # F155: a beírt megjegyzés a végleges DT329-re hivatkozik, nem a DT-F132c helyőrzőre (a teszt ideiglenes másolaton dolgozik)
        self.assertIn('felváltva: szakaszonkénti fordítás (2026.10.25; DT329)', uj[valt[0]])
        self.assertNotIn('DT-F132c', uj[valt[0]])
        self.assertEqual(n, 1 + len(TB.szakaszok('G0813')))

    def test_beir_kezi_marad(self):
        mu = self._munka('G1941')
        # F145 (DT-F142a): állapot-független — a G1941 szakaszsorai nélküli másolaton (a régi `teljes` kezi sor marad)
        ut, eredeti = self._forditasok(torol='Thayer\tG1941\tG1941\tsz')
        self.assertIn('\nThayer\tG1941\tG1941\tteljes\t', eredeti)
        with self.assertRaises(SystemExit):        # DT-F132c (ii): kezi régi sor mellett csak --kezi-marad
            F.beir(['G1941'], 'sonnet', '2026.10.25', regi_elavult=True, munka_ut=mu, forditasok_ut=ut)
        F.beir(['G1941'], 'sonnet', '2026.10.25', kezi_marad=True, munka_ut=mu, forditasok_ut=ut)
        with open(ut, encoding='utf-8', newline='') as f:
            uj = f.read()
        self.assertTrue(uj.startswith(eredeti))         # a régi sorok bájtra azonosak, csak hozzáfűzés
        sorok = [dict(zip(F.FEJLEC, s.split('\t'))) for s in uj.split('\n') if s.startswith('Thayer\tG1941\t')]
        self.assertEqual(TB.strong_magyar(sorok)[1], 'teljes')   # a kezi teljes sor az érvényes

    def test_beir_potol_az_ervenyes_sor_marad(self):
        """F7 A10 (--potol): az érvényes, azonos forrású szakaszsor marad, a lánc nem fordítja újra (F31); --potol nélkül megáll."""
        mu = self._munka('G1941')
        ut, _ = self._forditasok(torol='Thayer\tG1941\tG1941\tsz')
        F.beir(['G1941'], 'sonnet', '2026.10.25', kezi_marad=True, munka_ut=mu, forditasok_ut=ut)
        with open(ut, encoding='utf-8', newline='') as f:
            elso = f.read()
        sz = TB.szakaszok('G1941')
        masik = ' '.join('%s MÁS%d' % (TB.token(x['sorszam']), x['sorszam']) for x in sz)
        mu2 = os.path.join(self.tmp, 'munka2.tsv')
        tsv_ir(mu2, F.FEJLEC, F.szakasz_sorok('G1941', sz, masik, 'sonnet', 'claude-sonnet-x', '2026.11.30', 'v6', ''), 'munka')
        with self.assertRaises(SystemExit):
            F.beir(['G1941'], 'sonnet', '2026.11.30', kezi_marad=True, munka_ut=mu2, forditasok_ut=ut)
        n = F.beir(['G1941'], 'sonnet', '2026.11.30', kezi_marad=True, munka_ut=mu2, forditasok_ut=ut, potol=True)
        with open(ut, encoding='utf-8', newline='') as f:
            self.assertEqual(f.read(), elso)
        self.assertEqual(n, 0)
        # vegyes eset (az A10 tényleges esete): az egyik sor `elavult` — csak az íródik újra, a többi érvényes sor marad
        i_all, i_hu = F.FEJLEC.index('allapot'), F.FEJLEC.index('forditas_hu')
        sorok = elso.split('\n')
        celok = [i for i, s in enumerate(sorok) if s.startswith('Thayer\tG1941\tG1941\tsz2\t')]
        self.assertEqual(len(celok), 1)
        c = sorok[celok[0]].split('\t')
        c[i_all] = 'elavult'
        sorok[celok[0]] = '\t'.join(c)
        with open(ut, 'w', encoding='utf-8', newline='') as f:
            f.write('\n'.join(sorok))
        n = F.beir(['G1941'], 'sonnet', '2026.11.30', kezi_marad=True, munka_ut=mu2, forditasok_ut=ut, potol=True)
        self.assertEqual(n, 1)
        with open(ut, encoding='utf-8', newline='') as f:
            uj = f.read().split('\n')
        self.assertEqual([i for i, (a, b2) in enumerate(zip(sorok, uj)) if a != b2], celok)
        self.assertIn('MÁS2', uj[celok[0]].split('\t')[i_hu])


class TesztKaroliUjraellenoriz(unittest.TestCase):
    """F153: a Károli-újraellenőrző egyezés- és régi/teljes mankó-logikája."""

    def test_egyezes(self):
        import collections
        import karoli_ujraellenoriz as KU
        al = collections.Counter({'segítségül': 9, 'hívják': 6})
        self.assertEqual(KU.egyezes({'segí'}, al)[0], 'egyezik')
        self.assertEqual(KU.egyezes({'neve'}, al)[0], 'nem_talal')
        self.assertEqual(KU.egyezes({'segí'}, collections.Counter())[0], 'nincs_adat')
        self.assertEqual(KU.egyezes(set(), al)[0], 'nincs_ellenorzendo')

    def test_uralkodo_to_szinten(self):
        import collections
        import karoli_ujraellenoriz as KU
        self.assertEqual(KU.uralkodo(collections.Counter({'lelke': 3, 'lelket': 2, 'élet': 4})), ('lelk', []))
        self.assertEqual(KU.uralkodo(collections.Counter()), ('', []))

    def test_uralkodo_holtverseny_nem_fajlsorrend(self):
        import collections
        import karoli_ujraellenoriz as KU
        al = collections.Counter({'segítségül': 9, 'hívják': 5, 'hívja': 4, 'neveztetik': 9})
        self.assertEqual(KU.uralkodo(al), ('', ['hívj', 'neve', 'segí']))          # 9 = 9 = 9
        self.assertEqual(KU.uralkodo_szoveg(al), 'holtverseny(hívj,neve,segí)')
        al2 = collections.Counter(dict(reversed(list(al.items()))))                # a beszúrási sorrend nem számít
        self.assertEqual(KU.uralkodo(al2), KU.uralkodo(al))

    def test_egyoldali_holtverseny_nincs_a_forditasban_jelzes(self):
        import collections
        import karoli_ujraellenoriz as KU
        # a teljes oldalon egyértelmű tő (lelk), a régin holtverseny: a hiányt jelezni kell, váltást nem állítunk
        regi = collections.Counter({'szívét': 2, 'lelkét': 2})
        teljes = collections.Counter({'lelkét': 5, 'szívét': 2})
        self.assertTrue(KU.uralkodo(regi)[1] and KU.uralkodo(teljes)[0] == 'lelk')
        # a meres() ténylegesen jelzi (ELLENOR_F153_3 1.): G5590 sz4 és G4151 sz8 fordításában nincs meg az új tő, G1941 sz3-éban megvan
        _prov, _fej, sorok = KU.meres()
        osszeg = {(r[0], r[1]): r[-1] for r in sorok}
        self.assertIn('+nincs_a_forditasban', osszeg[('G5590', 'sz4')])
        self.assertIn('+nincs_a_forditasban', osszeg[('G4151', 'sz8')])
        self.assertNotIn('+nincs_a_forditasban', osszeg[('G1941', 'sz3')])

    def test_szamol_szakaszonkent(self):
        import karoli_ujraellenoriz as KU
        linkek = [('Mt 10:3', 'hívtak'), ('Mk 1:1', 'hívtak'), ('1Kor 1:2', 'segítségül')]
        t, r = KU.szamol(linkek)
        self.assertEqual((sum(t.values()), sum(r.values())), (3, 1))               # régi: Mt, Mk nélkül
        t, r = KU.szamol(linkek, {'1Kor 1:2'})
        self.assertEqual(dict(t), {'segítségül': 1})
        self.assertEqual(KU.szamol(linkek, set())[0], {})

    def test_teljes_tartalmazza_a_regit(self):
        import karoli_ujraellenoriz as KU
        teljes, regi = KU.parok_alakok('G1941')
        self.assertGreater(sum(teljes.values()), sum(regi.values()))
        for a, n in regi.items():
            self.assertLessEqual(n, teljes[a])


if __name__ == '__main__':
    unittest.main(verbosity=1)
