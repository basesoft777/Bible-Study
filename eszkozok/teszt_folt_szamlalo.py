#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""teszt_folt_szamlalo.py -- F241-D20: a `folt_szamlalo.py` négy szűkítésének egységtesztje.

Mindegyik szűkítésre van (a) álpozitív eset, amely a szűkítés nélkül találatot adna, és (b) valódi eset, amely továbbra is
találat. Szintetikus bemenet: a függvények belső mintáit és segédeit hívja, nem a teljes adaton fut.
- SZORA (B-jegyzet 1.): `SZORA_RX`; valódi eset a D19-ben javított G1941 sz2 régi hibás alakja, álpozitív az ige-t tartalmazó teljes mondat.
- OCR (B-jegyzet 2.): maqaf-szóhatár (`_heber_tokenek`), szomszédos pár (`heber_forditott_parok`), egyszeres előtag
  (`heber_ismeretlen`); valódi: G2288 sz3 `יוּמָת מות`, G1286 `הִפְחִיר`.
- NEVALAK (A-jegyzet): `NEVALAK_RX`; valódi: Diodorus, klasszikus Sophocles-hely.
- KONYVFELOLDAS (D-jegyzet 2.): `konyvfeloldas_kihagy`; valódi: nem létező hivatkozás.
- THAYER-OLVASÁS: a `thayer_hu` a forrás szövegét adja (nincs futásidejű normalizálás).

Futtatás: python eszkozok/teszt_folt_szamlalo.py
"""
import os
import subprocess
import sys
import unittest

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ESZKOZOK = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ESZKOZOK)
import folt_szamlalo as FS  # noqa: E402

GYOKER = os.path.dirname(ESZKOZOK)


# a D19 előtti, csonka G1941 sz2 szöveg (a javítás a Thayer-forrásba olvadt, F241-KI23.4)
G1941_SZ2_REGI = 'a Septuaginta nagyon gyakran a קָרָא szóra;'


class SzoraTeszt(unittest.TestCase):
    def test_regi_g1941_alak_tovabbra_is_talalat(self):
        regi = G1941_SZ2_REGI
        self.assertIsNotNone(FS.SZORA_RX.search(regi), regi)

    def test_csonka_elliptikus_alak_talalat(self):
        self.assertIsNotNone(FS.SZORA_RX.search('a Septuaginta a שִׁחֵת szóra;'))

    def test_teljes_mondat_igevel_nem_talalat(self):
        for s in ('a Septuaginta ezt a שִׁחֵת szóra használja;',
                  'a LXX a קָרָא szóra használja,',
                  'a Septuaginta adja a X szóra.',
                  'a LXX visszaadja a X szóra;'):
            self.assertIsNone(FS.SZORA_RX.search(s), s)


class NevSzerintiKivetelTeszt(unittest.TestCase):
    """DT-F241dmi: a 13 névalak- és a 2 idézőjel-hely név szerint marad ki; a valódi hiba ugyanabban a szakaszban is jelez."""

    def _fut(self, fv, hu):
        mentett = FS.thayer_hu
        FS.thayer_hu = lambda gy: hu
        try:
            return fv('.')
        finally:
            FS.thayer_hu = mentett

    def test_nevalak(self):
        k, z = ('G2532', 'sz17'), 'Fritzsche, Quaest. Lucian, o. 9kk.'
        self.assertEqual(self._fut(FS.ok_thayer_nevalak_angol, {k: z}), [])
        # valódi hiba: a klasszikus szerző angol neve ugyanott, ill. a kivétel szövege más szakaszban
        self.assertEqual(self._fut(FS.ok_thayer_nevalak_angol, {k: z + '; Lucian, dial. 3; Aeschylus és Hérodotosz óta', ('G5356', 'sz2'): z}),
                         ['G2532 sz17: Lucian', 'G2532 sz17: Aeschylus', 'G5356 sz2: Lucian'])

    def test_idezojel(self):
        k, z = ('G1007', 'sz2'), "az 'ayin ע szigmává ς' cseréjével"
        self.assertEqual(self._fut(FS.ok_thayer_idezojel_angol, {k: z}), [])
        self.assertEqual(self._fut(FS.ok_thayer_idezojel_angol, {k: z + "; innen 'a mélység' tengere", ('G0012', 'sz2'): z}),
                         ["G1007 sz2: 'a mélység'", "G0012 sz2: 'ayin ע szigmává ς'"])

    def test_a_mai_adaton_minden_kivetel_el(self):
        hu = FS.thayer_hu(GYOKER)
        self.assertEqual(sum(len(v) for v in FS.NEVALAK_KIVETEL.values()), 13)
        for k, alakok in FS.NEVALAK_KIVETEL.items():
            for alak in alakok:
                self.assertEqual(hu[k].count(alak), 1, '%s: %s' % (k, alak))
        for k, alakok in FS.IDEZOJEL_KIVETEL.items():
            for alak in alakok:
                self.assertEqual(hu[k].count(alak), 1, '%s: %s' % (k, alak))
        self.assertEqual(FS.ok_thayer_nevalak_angol(GYOKER), [])
        self.assertEqual(FS.ok_thayer_idezojel_angol(GYOKER), [])


# a DT-F241dmi előtti és a KI23.4 előtti szakasztábla (a két mért alapállapot); a sekély másolatban a commit hiányozhat
POTLAS_ELOTT, BEOLVASZTAS_ELOTT = 'f880649f8', '5c2011873~1'


class SzovegvesztesTeszt(unittest.TestCase):
    """A teljes szakaszt a nyers lexikonnal vetjük össze (DT-F241dmi)."""

    def test_reszek(self):
        import importlib
        sys.path.insert(0, os.path.join(ESZKOZOK, 'thayer_jelolt'))
        importlib.import_module('bont')
        raw = '<p>a (<ref0>πρωι</ref0><), <b>early</b>: x <ref0>νοι</ref0>< (so in later Greek <ref0>νου</ref0> vége; címke: <TOPIC:Rain>)</p>'
        jo = 'a (πρωι), early: x νοι (so in later Greek νου vége; címke: Rain)'
        self.assertEqual(FS.thayer_hianyzo_reszek(raw, jo), [])
        self.assertEqual(FS.thayer_hianyzo_reszek(raw, jo.replace('πρωι),', 'πρωι')), ['),'])
        self.assertEqual(FS.thayer_hianyzo_reszek(raw, jo.replace(' (so in later Greek', '')), ['(soinlaterGreek'])
        self.assertEqual(FS.thayer_hianyzo_reszek(raw, jo.replace(' νου vége', '')), ['νουvége'])
        # a rövid (írásjel-) hiány nem takarja el ugyanannak a szakasznak a másik, hosszú hiányát
        self.assertEqual(FS.thayer_hianyzo_reszek(raw, jo.replace('πρωι),', 'πρωι').replace(' νου vége; címke', '')), ['),', 'νουvége;címke'])
        # a kiesett szöveg helyén álló jel nem takarja el a hiányt (DT-F241dmt 1.); az 1 jeles betűjavítás nem hiány
        for jel in ('[…]', '()', '?'):
            self.assertEqual(FS.thayer_hianyzo_reszek(raw, jo.replace('νου vége; címke', jel)), ['νουvége;címke'], jel)
        self.assertEqual(FS.thayer_hianyzo_reszek('<p>cf. Phi 2:7 and early</p>', 'cf. Phm 2:7 and early'), [])
        self.assertEqual(FS.modulcimke_hianyok('x (<DATE RANGE:401 B.C.>) y <DATE RANGE:47-59><span class="date">A.D. 47-59</span>', 'x () y A.D. 47-59'),
                         [('évszám', '401 B.C.')])
        self.assertEqual(FS.modulcimke_hianyok('x (<DATE RANGE:401 B.C.>) y', 'x (401 B.C.) y'), [])

    def _regi(self, rev):
        import tempfile
        r = subprocess.run(['git', '-C', GYOKER, 'show', '%s:adat/thayer_szakaszok.tsv' % rev], capture_output=True)
        if r.returncode:
            self.skipTest('a(z) %s commit nincs a másolatban' % rev)
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        os.makedirs(os.path.join(d.name, 'adat'))
        with open(os.path.join(d.name, 'adat', 'thayer_szakaszok.tsv'), 'wb') as f:
            f.write(r.stdout)
        os.symlink(os.path.join(GYOKER, 'konkordancia'), os.path.join(d.name, 'konkordancia'), target_is_directory=True)
        return {x.split(':')[0] for x in FS.ok_thayer_tsv_szovegvesztes(d.name)}

    def test_a_beolvasztas_elott_mind_a_15_lyuk_jelez(self):
        jav = FS.tsv(os.path.join(GYOKER, 'adat', 'thayer_forras_javitas.tsv'))
        kell = {'%s sz%s' % (r[0], r[1]) for r in jav[1:]}
        self.assertEqual(len(kell), 15)
        self.assertEqual(kell - self._regi(BEOLVASZTAS_ELOTT), set())

    def test_a_potlas_elott_mind_a_12_szakasz_jelez(self):
        self.assertEqual(self._regi(POTLAS_ELOTT), {'G0575 sz13', 'G0846 sz23', 'G1100 sz4', 'G3536 sz2', 'G3563 sz4', 'G4151 sz6', 'G4404 sz2',
                                                    'G4405 sz4', 'G4406 sz4', 'G4407 sz2', 'G5132 sz5', 'G5567 sz4'})

    def test_ma_nulla(self):
        self.assertEqual(FS.ok_thayer_tsv_szovegvesztes(GYOKER), [])


class LsjPerseusAtirasTeszt(unittest.TestCase):
    """(Strong, címszó, rossz alak, javított alak): fajtánként a rossz alak találat, a javított nem."""
    ESETEK = [
        ('G0657', 'ἀποτάσσω', 'ἀπό-ττω', 'ἀποτά-ττω'),
        ('G1920', 'ἐπιγίγνομαι', 'ἐπιγενν-γίνομαι', 'ἐπι-γίνομαι'),
        ('G2060', 'Ἑρμῆς', 'ἑρμην-ᾶν', 'Ἑρμ-ᾶν'),
        ('G2695', 'κατασφάζω', 'κατασυν-σφάττω', 'κατα-σφάττω'),
        ('G3829', 'πανδοχεῖον', 'παν-χεύς', 'πανδο-χεύς'),
        ('G5493', 'χειμάρροος', 'χείμ-ρρους', 'χειμά-ρρους'),
        ('G0211', 'ἀλάβαστος', 'ἄλᾰβ-στρος', 'ἀλάβα-στρος'),
        ('G0633', 'ἀπο-νίπτω', 'ἀπονευρ-νίπτω', 'ἀπο-νίπτω'),
        ('G5071', 'τετρᾰκόσι-οι', 'τετρᾰκοσι-κάτιοι', 'τετρᾰ-κάτιοι'),
        ('G0558', 'ἀπελεύθερ-ος', 'ἀπελευθερ-έρη', 'ἀπελευθέρ-η'),
        ('G2734', 'κατοπτρ-ίζω', 'τοῦ-ίζοντος', 'τοῦ -ίζοντος'),
        ('G1735', 'ἐνδέχομαι', 'Id. 5.92.a/', 'Id. 5.92.ά'),
        ('G0138', 'αἱρέω', None, 'ἀν-αιλῆθαι'),
    ]

    def _fut(self, cellak, javitas):
        import tempfile
        with tempfile.TemporaryDirectory() as gy:
            os.makedirs(os.path.join(gy, 'konkordancia'))
            os.makedirs(os.path.join(gy, 'adat'))
            with open(os.path.join(gy, 'konkordancia', 'LSJ_teljes.tsv'), 'w', encoding='utf-8') as f:
                f.write('Strong_padded\tStrong_eredeti\tTeljes_szocikk\n')
                f.writelines('%s\t%s\t%s\n' % (st, st, x) for st, x in cellak)
            with open(os.path.join(gy, 'adat', 'lsj_forras_javitas.tsv'), 'w', encoding='utf-8') as f:
                f.write('# próba\nstrong\tszoveg\n')
                f.writelines('%s\t%s\n' % x for x in javitas)
            return FS.OKOK['LSJ-PERSEUS-ATIRAS'](gy)

    def test_rossz_alak_talalat_javitott_nem(self):
        for st, c, rossz, jo in self.ESETEK:
            with self.subTest(st=st, alak=rossz or jo):
                if rossz:
                    self.assertEqual(len(self._fut([(st, '%s, Att. %s, x.' % (c, rossz))], [])), 1)
                self.assertEqual(self._fut([(st, '%s, Att. %s, x.' % (c, jo))], []), [])

    def test_egy_hely_egyszer_es_utalo_cimszo(self):
        x = 'Az LSJ-ben önálló szócikke nincs; a(z) ἀλάβαστος szócikke: ἀλάβαστος or ἄλᾰβ-στρος.'
        self.assertEqual(self._fut([('G0211', x)], [('G0211', 'ἀλάβαστος or ἄλᾰβ-στρος.')]),
                         ['G0211 ἄλᾰβ-στρος (címszó: ἀλάβαστος)'])


class SzoraKivetelTeszt(unittest.TestCase):
    def test_csak_a_nevezett_hely_marad_ki(self):
        alak = 'a Septuaginta is a עָנָן szóra;'
        mentett = FS.thayer_hu
        FS.thayer_hu = lambda gy: {('G1105', 'sz2'): alak, ('G1105', 'sz3'): alak, ('G0001', 'sz2'): alak}
        try:
            helyek = [x.split(':')[0] for x in FS.ok_thayer_szora('.')]
        finally:
            FS.thayer_hu = mentett
        self.assertEqual(helyek, ['G1105 sz3', 'G0001 sz2'])


class OcrTeszt(unittest.TestCase):
    ALAKOK = {'הפחיד', 'מלך', 'ביתו', 'אלהים'}

    def test_maqaf_szohatar(self):
        tok = [FS.massalhangzo(t) for t in FS._heber_tokenek('אֱלֹהִים־בֵּיתוֹ')]
        self.assertEqual(tok, ['אלהים', 'ביתו'])
        # a két szó külön-külön ismert: a maqafos összetétel nem ismeretlen
        self.assertFalse(any(FS.heber_ismeretlen(t, self.ALAKOK) for t in tok))

    def test_valodi_fordito_par_szokozzel_talalat(self):
        parok = {('מות', 'יומת')}
        self.assertEqual(FS.heber_forditott_parok('G2288 sz3: יוּמָת מות', parok), [('יומת', 'מות')])

    def test_nem_szomszedos_par_nem_talalat(self):
        parok = {('מות', 'יומת')}
        for s in ('יוּמָת, מות', 'יוּמָת és מות', 'יוּמָת (a következőből מות', 'יוּמָת־מות', 'יוּמָת; מות'):
            self.assertEqual(FS.heber_forditott_parok(s, parok), [], s)

    def test_maqafos_egyseg_forditott_futam_talalat(self):
        # G1909 sz8: `עַל־פִּי יָקוּם` a `יָקוּם עַל־פִּי` helyett; a Macula a (יקום, על) párt ismeri
        parok = {('יקום', 'על'), ('על', 'פי')}
        self.assertEqual(FS.heber_forditott_parok('עַל־פִּי יָקוּם', parok), [('פי', 'יקום')])
        # helyes sorrendben nincs találat
        self.assertEqual(FS.heber_forditott_parok('יָקוּם עַל־פִּי', parok), [])

    def test_valodi_betu_ocr_jelolt_talalat(self):
        # G1286 sz2: הִפְחִיר a הִפְחִיד helyett (ד→ר); az alak a Maculában nincs
        self.assertTrue(FS.heber_ismeretlen('הפחיר', self.ALAKOK))
        self.assertFalse(FS.heber_ismeretlen('הפחיד', self.ALAKOK))

    def test_egyszeres_elotag_es_rovid_maradek(self):
        # egyszeres előtag (az eredeti logika) feloldja; a többszörös lánc nem (nincs bizonyított álpozitív)
        self.assertFalse(FS.heber_ismeretlen('במלך', self.ALAKOK))
        self.assertTrue(FS.heber_ismeretlen('ובמלך', self.ALAKOK))
        self.assertTrue(FS.heber_ismeretlen('שכינה', self.ALAKOK | {'ינה'}))


class K40AdatTeszt(unittest.TestCase):
    """DT-F241t (F241-K40): a B78 javítósorai után a G2288 sz3 és a G1909 sz8 magyar szövegében nincs fordított héber
    futam, és a G1286 sz2 betűhibája eltűnt (a javítósorok nélkül bukik)."""
    @classmethod
    def setUpClass(cls):
        cls.hu = FS.thayer_hu(GYOKER)
        cls.alakok, cls.parok = FS._macula_heber(GYOKER)

    def test_forditott_futam_javitva(self):
        for k in (('G2288', 'sz3'), ('G1909', 'sz8')):
            self.assertEqual(FS.heber_forditott_parok(self.hu[k], self.parok), [], k)

    def test_betu_ocr_javitva(self):
        tok = [FS.massalhangzo(t) for t in FS._heber_tokenek(self.hu[('G1286', 'sz2')])]
        self.assertNotIn('הפחיר', tok)


class NevalakTeszt(unittest.TestCase):
    def test_klasszikus_szerzo_talalat(self):
        for s in ('Diodorus 18, 46', 'Sophocles Antig. 1204', 'Aelian v. h. 5, 4', 'Euripides, Hec. 571'):
            self.assertIsNotNone(FS.NEVALAK_RX.search(s), s)

    def test_modern_szotar_nem_talalat(self):
        for s in ("Sophocles' Lexicon, a címszónál", "Sophocles' Glossary", 'Ebeling, Lex. Homer', 'Lex. Polybius',
                  'Ellendt, Lex. Sophocles', 'Sophocles professzor, bár', 'Sophocles pedig Lex.-ében',
                  'Sophocles Lex. s. v.', 'Sophocles (Lexicon, 19)'):
            self.assertIsNone(FS.NEVALAK_RX.search(s), s)


class ThayerOlvasasTeszt(unittest.TestCase):
    """A `thayer_hu` a forrás szövegét adja, a B78 meglévő soraival (a Thayer javításai a forrásba olvadtak)."""

    def test_forrasszoveg_valtozatlan(self):
        import shutil
        import tempfile
        d = tempfile.mkdtemp()
        try:
            os.makedirs(os.path.join(d, 'adat'))
            with open(os.path.join(d, 'adat', 'forditasok.tsv'), 'w', encoding='utf-8') as f:
                f.write('szotar\tstrong\tjelentes_szam\tforditas_hu\n')
                f.write('Thayer\tG0001\tsz1\tAeschylus \'x\' alak\n')
            with open(os.path.join(d, 'adat', 'szotar_hu_javitas.tsv'), 'w', encoding='utf-8') as f:
                f.write('szotar\tstrong\tkulcs\thibas_alak\tjavitott_alak\n')
            self.assertEqual(FS.thayer_hu(d)[('G0001', 'sz1')], "Aeschylus 'x' alak")
        finally:
            shutil.rmtree(d, ignore_errors=True)


class KonyvfeloldasTeszt(unittest.TestCase):
    def test_listaszam_tapadas_kihagyva(self):
        r = {'hibatipus': 'osszeolvadt_alak', 'dt_f46': '—',
             'ok': 'jelentesszam tapadt a szamozott konyvhoz (2Chr 35:9); a konyv nem hibas'}
        self.assertTrue(FS.konyvfeloldas_kihagy(r))

    def test_nem_letezo_hivatkozas_szamit(self):
        r = {'hibatipus': 'vers_tullepes', 'dt_f46': '—', 'ok': 'nincs olyan konyv/vers, ahol a hely letezik'}
        self.assertFalse(FS.konyvfeloldas_kihagy(r))

    def test_egyedi_es_mas_osszeolvadt_szamit(self):
        # nem listaszám-tapadás: ugyanaz a hibatípus, más ok (H0371 „1Sam 01:640”) -- tovább számít
        r = {'hibatipus': 'osszeolvadt_alak', 'dt_f46': '—', 'ok': 'nincs olyan konyv/vers, ahol a hely letezik'}
        self.assertFalse(FS.konyvfeloldas_kihagy(r))
        # létező, más könyvbe eső hely (H5553-féle egyedi eset)
        r = {'hibatipus': 'mas_konyv_ervenyes_fejezettel', 'dt_f46': '—', 'ok': ''}
        self.assertFalse(FS.konyvfeloldas_kihagy(r))

    def test_csere_es_elvetve_kihagyva(self):
        self.assertTrue(FS.konyvfeloldas_kihagy({'hibatipus': 'vers_tullepes', 'dt_f46': 'csere', 'ok': ''}))
        self.assertTrue(FS.konyvfeloldas_kihagy({'hibatipus': 'vers_tullepes', 'dt_f46': 'elvetve', 'ok': ''}))


class _HamisBiz:
    """A `Bizonyitek` mása: a létező versek és a Strong-ok kézzel megadva."""
    def __init__(self, versek, strongok):
        self.mac_versek = {}
        for (k, c, v) in versek:
            self.mac_versek.setdefault(k, {}).setdefault(c, set()).add(v)
        self.tahot_versek = {}
        self.mac_strong = {kulcs: set(x) for kulcs, x in strongok.items()}
        self.tahot = {}

    def letezik(self, k, c, v):
        return v in self.mac_versek.get(k, {}).get(c, ())


class KonyvfeloldasSzukitTeszt(unittest.TestCase):
    """D20-KONYVFELOLDAS (2) (F241-D20): a BDB-KONYVFELOLDAS számláló szűkítése. Nem számít a sor, ha a forráshely létezik, és sem a vers
    egyjegyű változata, sem más könyv azonos fejezet:verse nem hordozza a Strongot; különben (jelölt hely van, vagy a hely nem
    létezik) tovább számít. A szűkítés nélküli (régi) kóddal a `konyvfeloldas_szukit` hiányzik: a teszt bukik."""
    def test_egyjegyu_valtozatok(self):
        v = FS.vers_egyjegyu_valtozatai(17)
        for x in (7, 1, 16, 27, 117, 177):
            self.assertIn(x, v)
        self.assertNotIn(17, v)
        self.assertNotIn(0, v)
        self.assertIn(19, FS.vers_egyjegyu_valtozatai(9))

    def test_alpozitiv_kizarva(self):
        # a hely létezik, a Strong sem a változatokon, sem más könyv azonos helyén nem áll
        biz = _HamisBiz([('2Krón', 5, 12), ('2Krón', 5, 1)], {('2Krón', 5, 12): {3038}, ('Zsolt', 5, 12): {777}})
        self.assertTrue(FS.konyvfeloldas_szukit(('2Krón', 5, 12), 387, biz, {}))

    def test_valodi_eset_szamit(self):
        # (a) jelölt hely: a vers egyjegyű változata hordozza (Exod 39:9 → 39:6)
        biz = _HamisBiz([('2Móz', 39, 9), ('2Móz', 39, 6)], {('2Móz', 39, 6): {6605}})
        self.assertFalse(FS.konyvfeloldas_szukit(('2Móz', 39, 9), 6605, biz, {}))
        # (b) jelölt hely: más könyv azonos fejezet:verse hordozza (Józs 4:18 → Jóel 4:18)
        biz = _HamisBiz([('Józs', 4, 18), ('Jóel', 4, 18)], {('Jóel', 4, 18): {1389}})
        self.assertFalse(FS.konyvfeloldas_szukit(('Józs', 4, 18), 1389, biz, {}))
        # (c) a Strong aliasa hordozza
        biz = _HamisBiz([('Józs', 4, 18), ('Jóel', 4, 18)], {('Jóel', 4, 18): {1390}})
        self.assertFalse(FS.konyvfeloldas_szukit(('Józs', 4, 18), 1389, biz, {1389: {1390}}))
        # (d) a hely nem létezik: tovább számít
        biz = _HamisBiz([('Jób', 41, 24)], {})
        self.assertFalse(FS.konyvfeloldas_szukit(('Jób', 42, 24), 215, biz, {}))


class KonyvfeloldasSzukitAdatTeszt(unittest.TestCase):
    """A szűkítés a valódi adaton: a 34 maradék (javítás előtt mérve) közül a 8 bizonyított álpozitív kiesik, a 16 javítható és
    a 6 nyitott tétel a számlálóban marad."""
    KIZART = {'H0387 2Chr 5:12', 'H1247 Gen 6:2', 'H2063 Job 15:17', 'H5234 Judg 4:9', 'H5591 Nahum 1:3', 'H6040 2Sam 16:12',
              'H6270 2Kin 8:26'}
    MARAD = {'H1369 Exod 9:16', 'H1389 Josh 4:18', 'H2530 Deut 10:3', 'H3032 Josh 4:3', 'H3603 2Kin 9:14', 'H4103 1Sam 22:5',
             'H5193 2Sam 17:10', 'H5352 Josh 4:21', 'H5462 Eccl 12:14', 'H5591 Joel 1:4', 'H6605 Exod 39:9',
             'H7043 Exod 21:27', 'H8319 Lev 2:15', 'H5930 Exod 29:28',
             # nem létező forráshely
             'H0215 Job 42:24', 'H3808 Genesis 13:19', 'H4480 1Ki 32:47', 'H3063 Joel 4:30', 'H4480 1 Samuel 24:28',
             'H5186 2 Samuel 9:15', 'H7725 Leviticus 5:33', 'H7760 Job 40:40',
             # a kulcsonként kivett négy: a szűkítés nem érinti
             'H5553 1Sam 23:28', 'H5647 2Sam 12:31', 'H5927 Exod 20:23'}

    def test_kizart_es_marad(self):
        f46 = FS._f46()
        m, biz, alias = FS._konyvfeloldas_adat(GYOKER)
        naplo = FS.tsv(os.path.join(GYOKER, 'naplok', 'BDB_KONYVFELOLDAS_csere.tsv'))
        fej = naplo[0]
        kizart, marad = set(), set()
        for s in naplo[1:]:
            r = dict(zip(fej, s))
            kulcs = '%s %s' % (r['strong'], r['forras_alak'])
            if kulcs not in self.KIZART | self.MARAD or FS.konyvfeloldas_kihagy(r):
                continue
            fo = f46.hu_hiv(r['forras_alak'])
            (kizart if FS.konyvfeloldas_szukit(fo, m.strong_szam(r['strong']), biz, alias) else marad).add(kulcs)
        self.assertEqual(kizart, self.KIZART)
        self.assertEqual(marad, self.MARAD)


class KonyvfeloldasNyitottTeszt(unittest.TestCase):
    """F241 (DT1165 (a) kiterjesztése, DT1166): a 7 javított tétel kiesik a számlálóból, a H5462 név szerint nyitott."""

    # F241-KI23.5: a hibás hivatkozást a csere-lista (bdb_igehely/csere/ki23_5.tsv, a megjegyzésben a fájlsora) átírta,
    # ezért a hely kiesik: 20 a név szerint nyitott helyekből, 89 a besorolatlan kivételsorokból
    KI235_NYITOTT = {
        'H0490 Job 27:18',                       # ki23_5.tsv 5414
        'H0834 Ruth 2:29',                       # ki23_5.tsv 5087
        'H0834 Ruth 9:1',                        # ki23_5.tsv 5086
        'H1961 Hosea 2:33',                      # ki23_5.tsv 5659
        'H1984 Prov 12:18',                      # ki23_5.tsv 5679
        'H2091 1 Chronicles 28:29',              # ki23_5.tsv 5208
        'H2094 Eccl 12:2',                       # ki23_5.tsv 5207
        'H2549 Lev 5:6',                         # ki23_5.tsv 5782
        'H2574 Ezekiel 47:48',                   # ki23_5.tsv 5211
        'H3117 Haggai 1:18',                     # ki23_5.tsv 5925
        'H4803 Ezra 9:20',                       # ki23_5.tsv 5088
        'H5381 Lev 25:6',                        # ki23_5.tsv 6577
        'H5456 Isaiah 44:46',                    # ki23_5.tsv 5212
        'H5560 Exod 29:9',                       # ki23_5.tsv 6622
        'H6213 Ezekiel 12:35',                   # ki23_5.tsv 6755
        'H6213 Ezekiel 12:38',                   # ki23_5.tsv 6754
        'H6622 Genesis 40:41',                   # ki23_5.tsv 5213
        'H7617 1Sam 30:8',                       # ki23_5.tsv 7021
        'H7725 Hosea 3:15',                      # ki23_5.tsv 7050
        'H7794 Hosea 12:2',                      # ki23_5.tsv 7061
    }
    KI235_KIVETT = {
        'H0251 Joel 7:10',                       # ki23_5.tsv 5346
        'H0352 Ezekiel 45:27',                   # ki23_5.tsv 7315
        'H0352 Ezekiel 45:28',                   # ki23_5.tsv 7315
        'H0398 Lev 28:17',                       # ki23_5.tsv 5369
        'H0539 Josh 25:16',                      # ki23_5.tsv 5419
        'H1004 Ezra 4:30',                       # ki23_5.tsv 5500
        'H1062 Genesis 23:34',                   # ki23_5.tsv 5507
        'H1116 1 Kings 13:38',                   # ki23_5.tsv 5512
        'H1245 Ezekiel 8:22',                    # ki23_5.tsv 5536
        'H1543 2 Chronicles 4:41',               # ki23_5.tsv 5568
        'H1818 Psalm 94:38',                     # ki23_5.tsv 5600
        'H1961 1Ki 23:25',                       # ki23_5.tsv 5654
        'H1984 Proverbs 31:38',                  # ki23_5.tsv 5676
        'H1988 Joshua 8:36',                     # ki23_5.tsv 5684
        'H1988 Joshua 8:38',                     # ki23_5.tsv 5683
        'H2319 Isaiah 4:15',                     # ki23_5.tsv 5741
        'H2346 Isaiah 20:10',                    # ki23_5.tsv 5750
        'H2346 Isaiah 20:11',                    # ki23_5.tsv 5749
        'H2428 1 Samuel 11:16',                  # ki23_5.tsv 5767
        'H2506 1 Kings 21:37',                   # ki23_5.tsv 5773
        'H2719 1 Samuel 7:51',                   # ki23_5.tsv 5806
        'H3027 Psalm 32:12',                     # ki23_5.tsv 5893
        'H3045 Ecclesiastes 11:19',              # ki23_5.tsv 5913
        'H3051 Ezra 5:28',                       # ki23_5.tsv 5052
        'H3117 Dan 40:4',                        # ki23_5.tsv 5926
        'H3318 Jer 58:8',                        # ki23_5.tsv 5975
        'H3372 1 Samuel 21:23',                  # ki23_5.tsv 5984
        'H3651 Psalm 1:8',                       # ki23_5.tsv 6094
        'H3808 2Sam 26:1',                       # ki23_5.tsv 6135
        'H3820 1 Samuel 24:25',                  # ki23_5.tsv 6151
        'H3836 Joel 1:35',                       # ki23_5.tsv 6194
        'H3898 Judges 1:52',                     # ki23_5.tsv 6203
        'H4100 Job 13:29',                       # ki23_5.tsv 6235
        'H4100 Judg 33:15',                      # ki23_5.tsv 6233
        'H4148 Ezekiel 8:23',                    # ki23_5.tsv 6259
        'H4325 Numbers 19:31',                   # ki23_5.tsv 6325
        'H4421 Judg 22:35',                      # ki23_5.tsv 6336
        'H4481 Daniel 6:30',                     # ki23_5.tsv 6370
        'H4570 Proverbs 5:26',                   # ki23_5.tsv 6375
        'H4616 Deuteronomy 6:28',                # ki23_5.tsv 6387
        'H4803 Ezra 9:16',                       # ki23_5.tsv 5089
        'H5038 Josh 82:9',                       # ki23_5.tsv 6477
        'H5046 Genesis 13:24',                   # ki23_5.tsv 6481
        'H5066 Isaiah 46:20',                    # ki23_5.tsv 6496
        'H5088 Leviticus 2:18',                  # ki23_5.tsv 6503
        'H5104 Isaiah 18:27',                    # ki23_5.tsv 6509
        'H5221 Deuteronomy 27:35',               # ki23_5.tsv 6542
        'H5262 Numbers 28:37',                   # ki23_5.tsv 5085
        'H5311 Isaiah 3:30',                     # ki23_5.tsv 6550
        'H5341 Psalm 60:20',                     # ki23_5.tsv 6565
        'H5369 2 Samuel 2:37',                   # ki23_5.tsv 6574
        'H5650 Jonah 14:25',                     # ki23_5.tsv 6639
        'H5656 2 Chronicles 31:23',              # ki23_5.tsv 5081
        'H5656 2 Chronicles 31:35',              # ki23_5.tsv 5081
        'H5704 Genesis 32:35',                   # ki23_5.tsv 5181
        'H5750 Isaiah 4:18',                     # ki23_5.tsv 5201
        'H5766 Psalm 125:16',                    # ki23_5.tsv 6651
        'H5769 Leviticus 10:31',                 # ki23_5.tsv 6659
        'H5769 Leviticus 10:34',                 # ki23_5.tsv 6658
        'H6113 2 Samuel 24:27',                  # ki23_5.tsv 6744
        'H6213 2 Kings 24:22',                   # ki23_5.tsv 6758
        'H6213 2 Kings 24:23',                   # ki23_5.tsv 6757
        'H6213 2 Kings 8:66',                    # ki23_5.tsv 6751
        'H6258 Genesis 20:23',                   # ki23_5.tsv 6774
        'H6437 Nah 47:3',                        # ki23_5.tsv 6795
        'H6440 Job 25:7',                        # ki23_5.tsv 5121
        'H6666 Isaiah 45:28',                    # ki23_5.tsv 6854
        'H6666 Job 37:28',                       # ki23_5.tsv 6858
        'H6923 Mic 17:3',                        # ki23_5.tsv 6884
        'H6925 Ezra 5:23',                       # ki23_5.tsv 6886
        'H6965 1 Samuel 24:42',                  # ki23_5.tsv 6902
        'H7138 2 Samuel 19:48',                  # ki23_5.tsv 6938
        'H7458 Genesis 47:56',                   # ki23_5.tsv 6995
        'H7458 Genesis 47:57',                   # ki23_5.tsv 6994
        'H7534 Exodus 11:34',                    # ki23_5.tsv 7007
        'H7650 2 Chronicles 5:15',               # ki23_5.tsv 7031
        'H7650 Amos 8:17',                       # ki23_5.tsv 7028
        'H7666 Genesis 42:56',                   # ki23_5.tsv 7040
        'H7725 Jeremiah 20:27',                  # ki23_5.tsv 7047
        'H7760 1 Kings 19:28',                   # ki23_5.tsv 7058
        'H7760 2 Kings 21:47',                   # ki23_5.tsv 7059
        'H7925 1 Samuel 19:26',                  # ki23_5.tsv 7083
        'H8110 Numbers 24:64',                   # ki23_5.tsv 7138
        'H8111 2 Kings 7:24',                    # ki23_5.tsv 7140
        'H8111 2 Kings 7:28',                    # ki23_5.tsv 7139
        'H8478 Exodus 22:37',                    # ki23_5.tsv 7196
        'H8478 Malachi 3:31',                    # ki23_5.tsv 7201
        'H8628 Jeremiah 3:37',                   # ki23_5.tsv 7234
        'H8668 Psalm 51:81',                     # ki23_5.tsv 7239
    }

    # F241-KI16.7 (ki16_7.tsv, a két lap ismert helyei): két nem létező hivatkozás javítva, a kivételük tárgytalan
    KI167_KIVETT = {'H2403 Job 14:23',               # Job 13:23; Job 14:23; → Job 13:23 (twice in verse);
                    'H7121 1 Kings 19:26'}           # 1 Kings 19:26 → 1 Kings 1:9, 26

    # F241-KI23.26 (a ketlap lánc naplója, ketlap-00067, 00069, 00070): a név szerint nyitott hely javítva, a listában
    # történeti sorként marad
    KETLAP_NYITOTT = {'H3947 Genesis 16:21'}         # Genesis 16:21 → Genesis 14:21
    KETLAP_KIVETT = {'H9003 Judges 8:57'}            # Judges 8:57 → Judges 9:57 (ketlap-00090, 00091)

    def test_nulla_hiba_egy_nyitott(self):
        # KI16-K: a 198 besorolatlan kivételsor nem nulláz, a 201 találat a fő értékben marad; más hiba nincs
        # KI23.9: 200 régi (a H1004 kijavítva) és 74 név szerint nyitott hely a fő értékben: ott a kivett javítósor volt téves
        nyers = FS.ok_bdb_konyvfeloldas(GYOKER)
        self.assertEqual(FS.kivetelek(GYOKER, 'BDB-KONYVFELOLDAS'), set())
        fo, kivett, _ = FS.kivetel_szetvalaszt(nyers, FS.kivetelek(GYOKER, 'BDB-KONYVFELOLDAS', igazolt=False))

        def lista(nev):
            sorok = [s for s in FS.tsv(os.path.join(GYOKER, 'naplok', 'BEOLVASZTAS', 'bdb_pr', nev)) if not s[0].startswith('#')]
            return [dict(zip(sorok[0], s)) for s in sorok[1:]]
        nyitott = lista('nyitott_konyvfeloldas.tsv')
        kulcsok = {r['kulcs'] for r in nyitott}
        self.assertLessEqual(self.KI235_NYITOTT | self.KETLAP_NYITOTT, kulcsok)
        self.assertEqual(self.KI235_NYITOTT & self.KETLAP_NYITOTT, set())
        self.assertEqual((len(self.KI235_NYITOTT), len(self.KI235_KIVETT)), (20, 89))
        self.assertEqual((self.KI235_NYITOTT | self.KETLAP_NYITOTT | self.KI235_KIVETT | self.KI167_KIVETT | self.KETLAP_KIVETT) & set(nyers), set())
        self.assertEqual(self.KI235_KIVETT & self.KI167_KIVETT, set())
        self.assertEqual((self.KI235_KIVETT | self.KI167_KIVETT) & self.KETLAP_KIVETT, set())
        self.assertLessEqual(self.KI235_KIVETT | self.KI167_KIVETT | self.KETLAP_KIVETT, FS.kivetelek(GYOKER, 'BDB-KONYVFELOLDAS', igazolt=False))
        self.assertEqual((sorted(fo), len(kivett), len(nyitott)),
                         (sorted(r['kulcs'] for r in nyitott if r['kulcs'] not in self.KI235_NYITOTT | self.KETLAP_NYITOTT), 200 - 89 - 2 - 1, 74))
        itelet = {(r['strong'], r['kulcs'], r['hibas_alak'], r['javitott_alak'], r['ok']) for r in lista('javitotabla_besorolas.tsv')
                  if r['osztaly'] == 'nyitott'}
        for r in nyitott:       # mindegyik mögött soronkénti ítélet áll
            self.assertIn((r['strong'], r['szakasz'], r['hibas_alak'], r['javitott_alak'], r['ok']), itelet)
        # F241-KI23.5 (ki23_5.tsv 6613, IG2 H5462: SEFARIA_BDB és MACULA_HEBER): a DT1166 óta nyitott „Préd 12:14” a
        # magyar szövegben „Préd 12:4”, ezért a kulcs elavult, a nyitott sorban nem szerepel (`KONYVFELOLDAS_NYITOTT`)
        self.assertEqual(FS.nyitott_bdb_konyvfeloldas(GYOKER), [])
        self.assertNotIn('H5462 Eccl 12:14', nyers)
        h5462 = [t for (st, _sz), t in FS.bdb_hu(GYOKER).items() if st == 'H5462']
        self.assertEqual((sum('Préd 12:14' in t for t in h5462), any('Préd 12:4' in t for t in h5462)), (0, True))
        self.assertIn('BDB-KONYVFELOLDAS', FS.NYITOTT)


class KivetelTeszt(unittest.TestCase):
    """DT-F241x/y (F241-K43/K44): a kivétellista (`adat/hibaok_kivetel.tsv`, SEMA 2.93). A kivételes találat nem számít a fő
    értékbe, de a kivételszám kiíródik; az elavult kivétel külön sor. A régi kóddal (kivétel nélkül) bukik."""
    def test_kivetel_nelkul_szamit_kivetellel_nem(self):
        talalat = ['H0001', 'H0002', 'H0003']
        fo, kivett, elavult = FS.kivetel_szetvalaszt(talalat, set())
        self.assertEqual((len(fo), len(kivett), elavult), (3, 0, []))
        fo, kivett, elavult = FS.kivetel_szetvalaszt(talalat, {'H0002'})
        self.assertEqual((fo, kivett, elavult), (['H0001', 'H0003'], ['H0002'], []))

    def test_kulcs_pontosan_egyezik(self):
        fo, kivett, _ = FS.kivetel_szetvalaszt(['H0001 1Ki 50:1'], {'H0001', 'H0001 1Ki 50'})
        self.assertEqual((fo, kivett), (['H0001 1Ki 50:1'], []))

    def test_ismetlodo_talalat_egy_kulccsal_kivett(self):
        fo, kivett, _ = FS.kivetel_szetvalaszt(['A', 'A', 'B'], {'A'})
        self.assertEqual((fo, kivett), (['B'], ['A', 'A']))

    def test_elavult_kivetel_kulon(self):
        fo, kivett, elavult = FS.kivetel_szetvalaszt(['H0001'], {'H0001', 'H9999'})
        self.assertEqual((fo, kivett, elavult), ([], ['H0001'], ['H9999']))

    def test_tabla_betoltes_okonkent(self):
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(os.path.join(d, 'adat'))
            with open(os.path.join(d, 'adat', 'hibaok_kivetel.tsv'), 'w', encoding='utf-8', newline='') as f:
                f.write('# fejmegjegyzés\nok_id\tkulcs\tindok\tdontes_ref\tosztaly\tbesorolta\tproveniencia\n'
                        'X-OK\tH0001\ti\td\tforras-egyedi\te\tp\nY-OK\tH0002\ti\td\tforras-egyedi\te\tp\n'
                        'X-OK\tH0003 1Ki 5:1\ti\td\tforras-egyedi\te\tp\nX-OK\tH0004\ti\td\t-\t-\tp\n'
                        'X-OK\tH0005\ti\td\tforras-egyedi\t-\tp\nX-OK\tH0006\ti\td\trendszer\te\tp\n')
            self.assertEqual(FS.kivetelek(d, 'X-OK'), {'H0001', 'H0003 1Ki 5:1'})
            self.assertEqual(FS.kivetelek(d, 'X-OK', igazolt=False), {'H0004', 'H0005', 'H0006'})
            self.assertEqual(FS.kivetelek(d, 'Z-OK'), set())
        self.assertEqual(FS.kivetelek(os.path.join(GYOKER, 'nincs_ilyen'), 'X-OK'), set())

    def test_valos_adat_zarojel_kivetel_kiiras_es_nincs_elavult(self):
        import subprocess
        k = FS.kivetelek(GYOKER, 'BDB-ZAROJEL', igazolt=False)
        self.assertIn('H4984', k)
        ki = subprocess.run([sys.executable, os.path.join(ESZKOZOK, 'folt_szamlalo.py'), '--ok', 'BDB-ZAROJEL'],
                            capture_output=True, text=True, encoding='utf-8').stdout.split('\n')
        self.assertTrue(any(s.startswith('besorolatlan kivétel (a fő értékben marad): ') and int(s.rsplit(' ', 1)[1]) > 0 for s in ki), ki)
        self.assertFalse(any(s.startswith('elavult kivétel') for s in ki), ki)
        self.assertGreaterEqual(int([s for s in ki if s.strip()][-1]), len(k))    # a kivétel nem nullázza a fő értéket
        self.assertEqual(int([s for s in ki if s.strip()][-1]), int([s for s in ki if s.startswith('BDB-ZAROJEL: ')][0].rsplit(' ', 1)[1]))


class FutamTeszt(unittest.TestCase):
    """F241 T1 (THAYER-FORRAS-OCR `futam` részmérés): a magyar szöveg ≥2 egységes héber futama, amely betűre egyezik a nyers
    angol szakasz futamával (a vizuális sorrend megmaradt); palindrom kimarad; a fordított pár próba a nyers sorrendű futamot
    kihagyja. A `futam` nélküli régi kóddal a `heber_nyers_sorrendu_futamok` hiányzik."""
    NYERS = '(נִצַּב עָמַד קוּם, a Septuaginta)'

    def test_nyers_sorrendu_futam_talalat(self):
        hu = '(נִצַּב עָמַד קוּם, a Septuaginta helyett)'
        self.assertEqual(FS.heber_nyers_sorrendu_futamok(hu, self.NYERS), ['נצב עמד קום'])

    def test_javitott_sorrend_nem_talalat(self):
        hu = '(קוּם עָמַד נִצַּב, a Septuaginta helyett)'
        self.assertEqual(FS.heber_nyers_sorrendu_futamok(hu, self.NYERS), [])

    def test_palindrom_futam_kimarad(self):
        self.assertEqual(FS.heber_nyers_sorrendu_futamok('(יוֹם יוֹם)', '(יוֹם יוֹם)'), [])
        self.assertEqual(FS.heber_nyers_sorrendu_futamok('(פ עַל פ)', '(פ עַל פ)'), [])

    def test_egyetlen_szo_es_nem_szokozos_hatar_nem_futam(self):
        self.assertEqual(FS.heber_nyers_sorrendu_futamok('נִצַּב', 'נִצַּב'), [])
        self.assertEqual(FS.heber_nyers_sorrendu_futamok('נִצַּב, עָמַד', 'נִצַּב, עָמַד'), [])
        self.assertEqual([len(f) for f in FS.heber_futamok('נִצַּב, עָמַד קוּם')], [1, 2])

    def test_maqafos_egyseg_egy_egyseg(self):
        f = FS.heber_futamok('עַל־פִּי יָקוּם')
        self.assertEqual(len(f), 1)
        self.assertEqual(FS.futam_alak(f[0]), 'על־פי יקום')
        self.assertEqual(FS.heber_nyers_sorrendu_futamok('עַל־פִּי יָקוּם', 'עַל־פִּי יָקוּם'), ['על־פי יקום'])

    def test_forditott_par_a_szamolt_futamon_kihagyva(self):
        parok = {('יקום', 'על')}
        hu = 'עַל־פִּי יָקוּם'
        self.assertEqual(FS.heber_forditott_parok(hu, parok), [('פי', 'יקום')])
        self.assertEqual(FS.heber_forditott_parok(hu, parok, frozenset({'על־פי יקום'})), [])

    def test_nyers_angol_betu_ocr_javitasa_a_futamhoz(self):
        # G0918: a B78 a magyarban `טָלְמַי`-t `תַּלְמַי`-ra javította; a nyers angol ugyanezzel javítva egyezik
        jav = {('Thayer', 'G0918', 'sz2'): [('טָלְמַי', 'תַּלְמַי')]}
        angol = '(טָלְמַי בַּר son of Tolmai)'
        javitott = FS.angol_betujavitott(jav, ('G0918', 'sz2'), angol)
        self.assertEqual(FS.heber_nyers_sorrendu_futamok('(תַּלְמַי בַּר Tolmai fia)', javitott), ['תלמי בר'])
        # többszavas (sorrendfordító) csere nem kerül át
        jav2 = {('Thayer', 'G0001', 'sz2'): [('אִישׁ נָבִיא', 'נָבִיא אִישׁ')]}
        self.assertEqual(FS.angol_betujavitott(jav2, ('G0001', 'sz2'), '(אִישׁ נָבִיא)'), '(אִישׁ נָבִיא)')

    def test_vegi_maqaf_hiba(self):
        # a megfordítás a szó végi maqafot a szó végén hagyta (G3056 sz17): a számláló külön látja
        self.assertTrue(FS.VEGI_MAQAF_RX.search('(vagy עַל דְּבַר־)'))
        self.assertFalse(FS.VEGI_MAQAF_RX.search('(vagy עַל־דְּבַר)'))
        self.assertEqual(FS.thayer_ocr_kulcs('G3056 sz17: maqaf-vég דבר־'), 'G3056|sz17|דבר־')

    def test_talalat_kulcsa(self):
        self.assertEqual(FS.thayer_ocr_kulcs('G3474 sz2: ismeretlen מורום'), 'G3474|sz2|מורום')
        self.assertEqual(FS.thayer_ocr_kulcs('G1909 sz41: futam פ על ברית כרת'), 'G1909|sz41|פ על ברית כרת')
        self.assertEqual(FS.thayer_ocr_kulcs('G2476 sz6: fordított נצב עמד'), 'G2476|sz6|נצב עמד')


class OcrItteletTeszt(unittest.TestCase):
    """F241 T2 (`adat/thayer_ocr_itelet.tsv`, SEMA 2.100): szigorú fejléc és mezők; a `nem_hiba` kiveszi a találatot, a
    `nem_eldontheto` a nyitott sorba kerül. A tábla nélküli régi kóddal a `thayer_ocr_itelet` hiányzik."""
    FEJ = '\t'.join(FS.OCR_ITELET_FEJLEC)
    JO = 'G0001|sz2|אבג\tnem_hiba\taramai_targumi\tindok\tDT-F241to\tmanual'

    def _tabla(self, szoveg):
        import tempfile
        d = tempfile.mkdtemp()
        os.makedirs(os.path.join(d, 'adat'))
        with open(os.path.join(d, 'adat', 'thayer_ocr_itelet.tsv'), 'w', encoding='utf-8', newline='') as f:
            f.write(szoveg)
        return d

    def test_ervenyes_tabla(self):
        d = self._tabla('# megjegyzés\n%s\n%s\nG0002|sz3|דהו\tnem_eldontheto\tnincs\ti\tDT-F241to\tscope=x | forras=y | ts=z\n' % (self.FEJ, self.JO))
        self.assertEqual(FS.thayer_ocr_itelet(d), {'G0001|sz2|אבג': ('nem_hiba', 'aramai_targumi'),
                                                    'G0002|sz3|דהו': ('nem_eldontheto', 'nincs')})

    def test_hianyzo_tabla_ures(self):
        self.assertEqual(FS.thayer_ocr_itelet(os.path.join(GYOKER, 'nincs_ilyen')), {})

    def test_hibas_tabla_hibat_dob(self):
        rossz = [
            self.FEJ.replace('osztaly', 'osztály') + '\n' + self.JO + '\n',
            self.FEJ + '\n' + self.JO + '\textra\n',
            self.FEJ + '\n' + self.JO.replace('G0001', 'G001') + '\n',
            self.FEJ + '\n' + self.JO.replace('nem_hiba', 'talán') + '\n',
            self.FEJ + '\n' + self.JO.replace('aramai_targumi', 'valami') + '\n',
            self.FEJ + '\n' + self.JO.replace('aramai_targumi', 'nincs') + '\n',
            self.FEJ + '\n' + self.JO.replace('indok', ' ') + '\n',
            self.FEJ + '\n' + self.JO.replace('manual', 'egyéb') + '\n',
            self.FEJ + '\n' + self.JO + '\n' + self.JO + '\n',
        ]
        for sz in rossz:
            with self.assertRaises(ValueError, msg=sz):
                FS.thayer_ocr_itelet(self._tabla(sz))

    def test_valos_tabla_betoltheto_es_az_alpozitiv_kiesik(self):
        t = FS.thayer_ocr_itelet(GYOKER)
        self.assertEqual(t['G3474|sz2|מורום'][0], 'nem_eldontheto')
        self.assertEqual(t['G4469|sz2|ריקא'], ('nem_hiba', 'aramai_targumi'))
        self.assertIn('G3474 sz2: ismeretlen מורום', FS.nyitott_thayer_forras_ocr(GYOKER))
        self.assertNotIn('G4469 sz2: ismeretlen ריקא', FS.ok_thayer_forras_ocr(GYOKER))
        self.assertIn('THAYER-FORRAS-OCR', FS.NYITOTT)

    def test_valos_adat_a_negy_betu_ocr_javitva_es_nincs_itelet_nelkuli_ismeretlen(self):
        ki = FS.ok_thayer_forras_ocr(GYOKER)
        for k in ('G3522 sz2: ismeretlen צון', 'G5310 sz4: ismeretlen אליון', 'G0603 sz2: ismeretlen התהולל',
                  'G0918 sz2: ismeretlen טלמי'):
            self.assertNotIn(k, ki)
        self.assertEqual([t for t in ki if ': ismeretlen ' in t], [])
        # T4: a forrásszövegben a héber futam sorrendje javított (G1909 sz41; a Thayer-csere, F241-KI23.4), ezért a `futam`
        # részmérés nem látja, az ítélettábla pedig a T4 utáni Macula-egyezéseket. Négy hely név szerint nyitott, mert a vak
        # ítélet az új sorrendet nem tartotta jobbnak (naplok/BEOLVASZTAS/thayer/nyitott_nev_szerint.tsv).
        self.assertNotIn('G1909 sz41: futam פ על ברית כרת', ki)
        self.assertEqual(sorted(t.split(':')[0] for t in ki), ['G2476 sz6', 'G3056 sz17',
                                                               'G5579 sz2'])
        self.assertEqual(FS.thayer_ocr_itelet(GYOKER)['G1909|sz44|משל על'], ('nem_hiba', 'normalizalt_sorrend'))
        self.assertEqual(FS.nyitott_thayer_forras_ocr(GYOKER), ['G3474 sz2: ismeretlen מורום'])


class BdbHivatkozasTeszt(unittest.TestCase):
    """BDB-HIVATKOZAS-STRONG-NINCS: a hivatkozás-kinyerés (szintetikus szöveg) és a mérés a valós adaton."""
    KONYVEK = {'1Móz', '2Sám', 'Zsolt', 'Ézs'}

    def test_konyves_es_oroklott_hivatkozas(self):
        h = FS.bdb_hivatkozasok('főnév 1Móz 3:1; 4:2, 5:3 (n t.) és Zsolt 13:8 +', self.KONYVEK)
        self.assertEqual(h, [('1Móz', 3, 1), ('1Móz', 4, 2), ('1Móz', 5, 3), ('Zsolt', 13, 8)])

    def test_nem_listaelem_nem_hivatkozas(self):
        # idő (12:30) és szóköz előtti fej:vers könyv nélkül, lista nélkül: nem hivatkozás
        self.assertEqual(FS.bdb_hivatkozasok('a 12:30 órakor; majd 3:4 történt', self.KONYVEK), [])

    def test_tavoli_konyv_nem_oroklodik(self):
        self.assertEqual(FS.bdb_hivatkozasok('Ézs 1:1 ' + 'x' * 250 + '; 3:4', self.KONYVEK), [('Ézs', 1, 1)])

    def test_nem_osz_sziglum_megszakitja_az_oroklodest(self):
        h = FS.bdb_hivatkozasok('2Krón 33:17 (Qor 2:82; 2:94; 2:110) majd 1Móz 3:4; 5:6', self.KONYVEK | {'2Krón'})
        self.assertEqual(h, [('2Krón', 33, 17), ('1Móz', 3, 4), ('1Móz', 5, 6)])

    def test_tartomany_vege_nem_kulon(self):
        self.assertEqual(FS.bdb_hivatkozasok('2Sám 14:19-21', self.KONYVEK), [('2Sám', 14, 19)])

    def test_valos_adat_szam_es_bevitel_latszik(self):
        ki = FS.bdb_hivatkozas_strong_nincs(GYOKER)
        self.assertGreater(len(ki), 1000)   # figyelmeztető mérés: a nyitott alap
        self.assertEqual(len(ki), len(set(ki)))


class KaroliTeljesTeszt(unittest.TestCase):
    def test_tovalto_igazolas_es_atfedes(self):
        """A mért fa igazol, a részben megmaradt rag is találat, az átfedés egy sor."""
        import shutil
        import tempfile
        with tempfile.TemporaryDirectory() as gy:
            kod = os.path.join(gy, 'eszkozok', 'szoto')
            adat = os.path.join(gy, 'adat', 'szoto')
            os.makedirs(kod)
            os.makedirs(adat)
            shutil.copyfile(os.path.join(ESZKOZOK, 'szoto', 'hibrid.py'), os.path.join(kod, 'hibrid.py'))
            with open(os.path.join(adat, 'karoli_lexikon.tsv'), 'w', encoding='utf-8') as f:
                f.write('alak\tkisbetus\tnagy_belul\tnagy_kezdo\nvétek\t1\t0\t0\nbarom\t3\t0\t0\n')
            with open(os.path.join(adat, 'karoli_szotari_alak.tsv'), 'w', encoding='utf-8') as f:
                f.write('alak\tszotari_alak\nvétkében\tvétke\nBarmainknak\tbarmaink\n'
                        'barmoknak\tbarmoknak\ntitka\ttitka\ntorkában\ttorka\n'
                        'vétkezett\tvétkezik\nvétket\tvétek\nkarját\tkarja\n')
            self.assertEqual(FS.ok_karoli_szotari_alak(gy, teljes=True),
                             ['vétkében → vétke (… → vétek)', 'Barmainknak → barmaink (… → barom)',
                              'barmoknak → barmoknak (… → barom)', 'torkában → torka (… → torok)'])

    def test_teljes_soronkent_egyszer(self):
        import shutil
        import tempfile
        with tempfile.TemporaryDirectory() as gy:
            kod = os.path.join(gy, 'eszkozok', 'szoto')
            adat = os.path.join(gy, 'adat', 'szoto')
            os.makedirs(kod)
            os.makedirs(adat)
            shutil.copyfile(os.path.join(ESZKOZOK, 'szoto', 'hibrid.py'), os.path.join(kod, 'hibrid.py'))
            with open(os.path.join(adat, 'karoli_szotari_alak.tsv'), 'w', encoding='utf-8') as f:
                f.write('# próba\nalak\tszotari_alak\nUtazásban\tutazásban\nutazásban\tutazásban\n'
                        'annak\tannak\nembereknek\tember\nfélelmében\tfélelmében\nfejedelmi\tfejedelmi\n')
            self.assertEqual(FS.ok_karoli_szotari_alak(gy, teljes=True),
                             ['Utazásban → utazásban', 'utazásban → utazásban', 'félelmében → félelmében (… → félelem)'])



class KaroliParadigmaSzukitesTeszt(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from szoto import hibrid
        cls.h = hibrid
        cls.h.valtozat('CK')

    def test_igei_ragozas(self):
        for a, t in (('neveljenek', 'nevel'), ('Visszahoztad', 'visszahoz'),
                     ('elnyelék', 'elnyel'), ('elhozván', 'elhoz'), ('mívelt', 'mível')):
            with self.subTest(a=a):
                self.assertTrue(FS.karoli_szotari_paradigma(self.h, a, t))

    def test_nevszo_tovehez_tartozo_veg(self):
        for a, t in (('énekekkel', 'ének'), ('szövétnekeivel', 'szövétnek')):
            with self.subTest(a=a):
                self.assertTrue(FS.karoli_szotari_paradigma(self.h, a, t))

    def test_hatarozoszoi_szerkezet(self):
        for a in ('Azonban', 'eközben', 'máskülönben', 'azonnal'):
            with self.subTest(a=a):
                self.assertTrue(FS.karoli_szotari_paradigma(self.h, a, a.lower()))

    def test_megmaradt_igei_rag_nem_kizaras(self):
        for a in ('nevelnek', 'hoznak'):
            with self.subTest(a=a):
                self.assertFalse(FS.karoli_szotari_paradigma(self.h, a, a))

    def test_valodi_nevszo_es_nevrag_megmarad(self):
        for a in ('dűlőfélben', 'Beth-Markabótban', 'bűbájaival', 'Hadrielnek'):
            with self.subTest(a=a):
                self.assertFalse(FS.karoli_szotari_paradigma(self.h, a, a))

    def test_igei_alakpar_kapcsolata_kell(self):
        self.assertFalse(FS.karoli_szotari_paradigma(self.h, 'hozományban', 'hoz'))


class KaroliKu16VegzodesTeszt(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from szoto import hibrid
        cls.h = hibrid
        cls.h.valtozat('CK')

    def test_uj_ragcsaladok(self):
        for a, t in (('lánczot', 'lánczot'), ('unokákat', 'unokákat'),
                     ('czédrusfából', 'czédrusfából'), ('szolgáivá', 'szolgái'),
                     ('terítsék', 'terítsék'), ('űzzenek', 'űzze'),
                     ('körülöttök', 'körülöttük')):
            with self.subTest(a=a):
                self.assertIsNotNone(FS._karoli_uj_rag(self.h, a, t))

    def test_ellenpeldak(self):
        for a, t in (('Ahira', 'Ahira'), ('ebből', 'ebből'), ('kinél', 'kinél'),
                     ('hordd', 'hordd'), ('ötvenen', 'ötvenen'), ('kioltani', 'kioltani'),
                     ('unokákat', 'unoka'), ('czédrusfából', 'czédrusfa')):
            with self.subTest(a=a):
                self.assertIsNone(FS._karoli_uj_rag(self.h, a, t))


class Ku16FolytatasSzamlaloTeszt(unittest.TestCase):
    def test_tovek_es_alpozitiv(self):
        from szoto import hibrid as h
        from folt_szamlalo import _karoli_uj_rag, karoli_szotari_paradigma
        self.assertTrue(karoli_szotari_paradigma(h, 'Elhozták', 'elhoz'))
        self.assertTrue(karoli_szotari_paradigma(h, 'Rúbennek', 'Rúben'))
        self.assertIsNone(_karoli_uj_rag(h, 'észak', 'észak'))
        self.assertEqual(_karoli_uj_rag(h, 'csavargókat', 'csavargókat')[1], 'csavargó')
        self.assertEqual(_karoli_uj_rag(h, 'lánczot', 'lánczot')[1], 'láncz')


class Ku16FolytatasJeloltTeszt(unittest.TestCase):
    def test_jelolt_csonk(self):
        from szoto import hibrid as h
        from folt_szamlalo import _karoli_uj_rag
        h.valtozat('CK')
        for a,t,j in [('borjaikat','bor','borjú'),('arczodat','arczod','arcz'),('gondolatitokat','gondolatit','gondolat'),('megjelenték','megjelenték','megjelent'),('vették','vették','vesz')]:
            with self.subTest(alak=a): self.assertEqual(_karoli_uj_rag(h,a,t)[1],j)
        for a,t in [('reszket','reszket'),('szakadt','szakad'),('becsület','becsület'),('útálat','útálat')]:
            with self.subTest(alak=a): self.assertIsNone(_karoli_uj_rag(h,a,t))


class Ku16FolytatasVesztSzamlaloTeszt(unittest.TestCase):
    def test_onallo_ige_es_csonka_to(self):
        from szoto import hibrid as h
        from folt_szamlalo import _karoli_uj_rag
        self.assertIsNone(_karoli_uj_rag(h,'elveszt','elveszt'))
        self.assertEqual(_karoli_uj_rag(h,'elveszt','elvesz')[1],'elveszt')
        self.assertEqual(_karoli_uj_rag(h,'vették','vették')[1],'vesz')


if __name__ == '__main__':
    unittest.main(verbosity=2)
