"""teszt_bdb_rovidites.py — a BDB egybetűs rövidítéseinek közös jelölője (N-F131x).

Futtatás: python eszkozok/teszt_bdb_rovidites.py
"""
import os
import shutil
import tempfile
import unicodedata
import sys
import unittest

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bdb_rovidites as BR  # noqa: E402

CIMSZO = 'קָרָא (kárá)'


class Jelol(unittest.TestCase):

    def test_jahve_helyes_sorrend(self):
        u = BR.jelol('hívni ׳י nevével', CIMSZO, 'ק')
        self.assertEqual(u, 'hívni <abbr class="rovidites" title="%s">י׳</abbr> nevével' % BR.JAHVE_CIM)

    def test_cimszo_kezdobetu(self):
        u = BR.jelol('perfectum ׳ק 1Móz 11:9', CIMSZO, 'ק')
        self.assertIn('<abbr class="rovidites" title="a címszó: קָרָא (kárá)">ק׳</abbr>', u)

    def test_jahve_es_cimszo_ha_a_cimszo_is_jod(self):
        u = BR.jelol('׳י', 'יָדַע (jádá)', 'י')
        self.assertIn('%s; vagy a címszó: יָדַע (jádá)' % BR.JAHVE_CIM, u)

    def test_mas_betu_altalanos(self):
        self.assertIn(BR.ALTALANOS, BR.jelol('׳א x', CIMSZO, 'ק'))

    def test_cimszo_nelkul_altalanos(self):
        self.assertIn(BR.ALTALANOS, BR.jelol('׳ק x'))

    def test_prezentacios_alak_betu(self):
        u = BR.jelol('a ׳שׁ eszerint', 'שְׁאוֹל (seól)', BR.alapbetu('שְׁאוֹל'))
        self.assertIn('title="a címszó: שְׁאוֹל (seól)">שׁ׳</abbr>', u)

    def test_tobbbetus_szo_valtozatlan(self):
        for sz in ('׳בשם x', 'י ׳בְּשֵׁם', 'אב׳'):
            self.assertEqual(BR.jelol(sz, CIMSZO, 'ק'), sz)

    def test_cim_escape_html_kimenethez(self):
        u = BR.jelol('&lt;b&gt; ׳ק', '<script>"x"</script>', 'ק', cim_esc=lambda s: s.replace('&', '&amp;').replace(
            '<', '&lt;').replace('>', '&gt;').replace('"', '&#34;'), attr=' tabindex="0"')
        self.assertNotIn('<script>', u)
        self.assertIn('&lt;b&gt; <abbr class="rovidites" title="a címszó: &lt;script&gt;&#34;x&#34;&lt;/script&gt;" '
                      'tabindex="0">ק׳</abbr>', u)

    def test_ures(self):
        self.assertEqual(BR.jelol(None), '')

    def test_javitott_alak_is(self):
        # DT-F131z: a sorrend-javítás után a geres a betű után áll
        u = BR.jelol('ק׳ בְּשֵׁם י׳ x', CIMSZO, 'ק')
        self.assertIn('<abbr class="rovidites" title="a címszó: קָרָא (kárá)">ק׳</abbr> בְּשֵׁם', u)
        self.assertIn('<abbr class="rovidites" title="%s">י׳</abbr> x' % BR.JAHVE_CIM, u)
        self.assertEqual(BR.jelol('לְשׁ׳ x', CIMSZO, 'ק'), 'לְשׁ׳ x')     # többbetűs: nem egybetűs rövidítés


class Atiras(unittest.TestCase):
    JAV = {'H0011': [('Sh®°ôl', 'Sheʾôl')]}

    def test_csere_toldalekkal(self):
        # DT-F164a: részszöveg szerint, a magyar toldalékkal is
        self.assertEqual(BR.atiras_javit('in Sh®°ôl (Sh®°ôl).', 'H11', self.JAV), 'in Sheʾôl (Sheʾôl).')
        # DT-F164a (felhasználó, 2026-11-03): a magyar szövegben „Seól”
        self.assertEqual(BR.atiras_javit('a Sh®°ôlban (Sh®°ôl-ról).', 'H11', self.JAV, magyar=True), 'a Seólban (Seól-ról).')
        self.assertEqual(BR.atiras_javit('a sh®°ôlba', 'H1004', {'H1004': [('sh®°ôl', 'sheʾôl')]}, magyar=True), 'a seólba')
        self.assertEqual(BR.atiras_javit('a Sh®°ôlban', 'H0001', self.JAV), 'a Sh®°ôlban')

    def test_kezi_sorok_h7121_h2416(self):
        """F123.GENKOR (DT-F181a): a betűkészlet többi torz jele kézi `atiras` sorral; magyarul a tár alakja."""
        t = BR.atiras_javitasok()
        self.assertIn(("'†or°¹n", 'Qorʾân'), t.get('H7121', []))
        self.assertIn(('†or°a¹n', 'Qorʾân'), t.get('H7121', []))
        self.assertEqual(BR.atiras_javit("recitálni (a '†or°¹n), a †or°a¹n;", 'H7121', magyar=True),
                         'recitálni (a Korán), a Korán;')
        self.assertEqual(BR.atiras_javit("recite (the '†or°¹n)", 'H7121'), 'recite (the Qorʾân)')
        self.assertEqual(BR.atiras_javit('Leµi felé', 'H2416', magyar=True), 'Lehi felé')

    def test_tabla(self):
        t = BR.atiras_javitasok()
        self.assertIn(('She®°ôl', 'Sheʾôl'), t.get('H7585', []))
        self.assertNotIn('H7848', t)          # jelolt_marad: nincs csere


class HeberSorrend(unittest.TestCase):
    JAV = {'H7121': [('׳ק י ׳בְּשֵׁם', 'ק׳ בְּשֵׁם י׳'), ('גְּדוֺל בְּקוֺל', 'בְּקוֺל גְּדוֺל')]}

    def test_csere_betu_szerint(self):
        u = BR.heber_sorrend_javit('c. ׳ק י ׳בְּשֵׁם hívni, és גְּדוֺל בְּקוֺל.', 'H7121', self.JAV)
        self.assertEqual(u, 'c. ק׳ בְּשֵׁם י׳ hívni, és בְּקוֺל גְּדוֺל.')

    def test_strong_kitoltes(self):
        self.assertEqual(BR.heber_sorrend_javit('גְּדוֺל בְּקוֺל', 'H7121', self.JAV), 'בְּקוֺל גְּדוֺל')
        self.assertEqual(BR.heber_sorrend_javit('גְּדוֺל בְּקוֺל', 'H0001', self.JAV), 'גְּדוֺל בְּקוֺל')

    def test_heber_betuvel_hataros_nem(self):
        sz = 'וּגְּדוֺל בְּקוֺל'
        self.assertEqual(BR.heber_sorrend_javit(sz, 'H7121', self.JAV), sz)

    def test_tabla(self):
        # a generált tábla javitva sorai betöltődnek; a valodi_sorrend és a jelolt_marad nem
        t = BR.sorrend_javitasok()
        self.assertIn(('גְּדוֺל בְּקוֺל', 'בְּקוֺל גְּדוֺל'), t.get('H7121', []))
        self.assertNotIn('׳ק י ׳בְּשֵׁם', dict(t.get('H7121', [])))

    def test_c1_vezerlo_a_keresesben(self):
        # F241 (DeepSeek-javaslat): a forrásalakban C1-vezérlő (U+0080–U+009F) áll; a szövegben szóköz vagy semmi a
        # helyén, a keresés a C1 karaktert figyelmen kívül hagyja, a csere így lefut, más nem vész el.
        jav = {'H0001': [('א\u0099ב', 'בא')]}
        self.assertEqual(BR.heber_sorrend_javit('x אב y', 'H0001', jav, betu=False), 'x בא y')
        self.assertEqual(BR.heber_sorrend_javit('x א ב y', 'H0001', jav, betu=False), 'x בא y')

    def test_lanc_nem_fut_tovabb(self):
        # F241: egy menet fut; az egymásba érő párok második cseréje (H5769/14) a táblában gépi javításból kizárt
        # (DT445, `jelolt_marad`) futamot rossz sorrendre írná („עד חק ע׳” a helyes „חק עד ע׳” helyett)
        jav = {'H5769': [('ע ׳חק', 'חק ע׳'), ('ע עד', 'עד ע')]}
        self.assertEqual(BR.heber_sorrend_javit('a ע עד ׳חק b', 'H5769', jav, betu=False), 'a עד ע ׳חק b')

    def test_b78_zarojel_a_keresesben(self):
        # F241: a pár „ׅ”-je (U+05C5, a „)” hibás kódolása) a B78 által javított szövegben „)”-nek felel meg, és a
        # célalakba is „)” kerül; ahol a szöveg maga is „ׅ”-t visel, a célalak változatlan
        jav = {'H2048': [('(בִּיׅ הֵתֶל', 'הֵתֶל (בִּיׅ')]}
        self.assertEqual(BR.heber_sorrend_javit('szám (בִּי) הֵתֶל 1Móz', 'H2048', jav, betu=False),
                         'szám הֵתֶל (בִּי) 1Móz')
        self.assertEqual(BR.heber_sorrend_javit('szám (בִּיׅ הֵתֶל 1Móz', 'H2048', jav, betu=False),
                         'szám הֵתֶל (בִּיׅ 1Móz')

    def test_ugyanaz_a_par_nem_fut_ujra_a_sajat_celjan(self):
        # H3588/15: a „כִּי גַּם” → „גַּם כִּי” pár a második menetben a saját célalakjába átnyúlva nem fut újra
        jav = {'H3588': [('כִּי גַּם', 'גַּם כִּי')]}
        self.assertEqual(BR.heber_sorrend_javit('by כִּי גַּם גַּם, Isa', 'H3588', jav, betu=False),
                         'by גַּם כִּי גַּם, Isa')

    def test_hosszabb_par_celja_vegleges(self):
        # a rövidebb pár a hosszabb pár célalakján belül nem fut le a második menetben
        jav = {'H0001': [('אב גד דה', 'דה אב גד'), ('אב גד', 'גד אב')]}
        self.assertEqual(BR.heber_sorrend_javit('x אב גד דה y', 'H0001', jav, betu=False), 'x דה אב גד y')

class Izolal(unittest.TestCase):

    def test_futam_utan_szam(self):
        self.assertEqual(BR.izolal('יִקְרָא 1Móz 2:19'), 'יִקְרָא‎ 1Móz 2:19')
        self.assertEqual(BR.izolal('׳י, 2Sám 7:1'), '׳י‎, 2Sám 7:1')
        self.assertEqual(BR.izolal('יִקְרָא <a href="/v">1Móz 2:19</a>'), 'יִקְרָא‎ <a href="/v">1Móz 2:19</a>')

    def test_nem_szam_utan_valtozatlan(self):
        for sz in ('יִקְרָא hívni', 'Gen 2:19 יִקְרָא', 'יִקְרָא Gen 2:19'):
            self.assertEqual(BR.izolal(sz), sz)

    def test_idempotens(self):
        egyszer = BR.izolal('יִקְרָא 1Móz 2:19')
        self.assertEqual(BR.izolal(egyszer), egyszer)


class Zarojel(unittest.TestCase):
    """F123.GENKOR (DT-F181a): a digitalizálásban elveszett zárójel kézi `zarojel` sora, angolul és magyarul."""

    def test_h7121(self):
        self.assertEqual(BR.zarojel_javit('b. felolvastatni vö. Qal 4): személytelenül', 'H7121'),
                         'b. felolvastatni (vö. Qal 4): személytelenül')
        self.assertEqual(BR.zarojel_javit('c. megidéztetni (vö. Qal 5: Ézs 31:4', 'H7121'),
                         'c. megidéztetni (vö. Qal 5): Ézs 31:4')
        self.assertEqual(BR.zarojel_javit('c. be summoned (compare Qal 5: Isa 31:4', 'H7121'),
                         'c. be summoned (compare Qal 5): Isa 31:4')
        kesz = 'c. megidéztetni (vö. Qal 5): Ézs 31:4'
        self.assertEqual(BR.zarojel_javit(kesz, 'H7121'), kesz)               # idempotens
        self.assertEqual(BR.zarojel_javit('felolvastatni vö. Qal 4)', 'H0001'), 'felolvastatni vö. Qal 4)')


def nfc(s):
    return unicodedata.normalize('NFC', s)


class Maqqef(unittest.TestCase):
    """F105, DT-F105a: a rafe-maqqéf (U+05BF) feloldása a megjelenítésben."""

    def test_masodik_szo_elso_betuje(self):
        self.assertEqual(nfc(BR.maqqef_javit('מִןהָֿאָרֶץ')), nfc('מִן־הָאָרֶץ'))
        self.assertEqual(nfc(BR.maqqef_javit('לֹאתִֿתֵּן')), nfc('לֹא־תִתֵּן'))

    def test_mater_betus_szokezdet(self):
        # a magánhangzót a következő mater-betű hordozza: a szóhatár akkor is a rafét hordozó betű előtt
        self.assertEqual(nfc(BR.maqqef_javit('קְצַררֿוּחַ')), nfc('קְצַר־רוּחַ'))

    def test_vegbetu_a_szohatar_utana(self):
        self.assertEqual(nfc(BR.maqqef_javit('עִםֿ הַחֲמוֺר')), nfc('עִם־הַחֲמוֺר'))

    def test_nyitott_szotag_utan_a_szohatar_utana(self):
        # ELLENOR_F105 3.: a pont nélküli rafés betű az első szó szótagját zárja
        self.assertEqual(nfc(BR.maqqef_javit('אֶתֿכֹּל׃')), nfc('אֶת־כֹּל׃'))

    def test_szon_beluli_rafe_marad(self):
        # nyitott szótag után mater-betű követi: szón belüli rafe, nem maqqéf
        for sz in ('חֲטֻבֿוֺת', 'מִמֵּ֫נֿוּ'):
            self.assertEqual(BR.maqqef_javit(sz), sz)

    def test_nema_alef_szon_beluli(self):
        # ELLENOR_F105: a nyitott szótag utáni, pont nélküli álef szón belüli (a „bilincsekben”), nem bont
        self.assertEqual(BR.maqqef_javit('בָּאֿזִקִּים'), 'בָּאֿזִקִּים')

    def test_sva_nem_zarja_a_szotagot(self):
        self.assertEqual(nfc(BR.maqqef_javit('אַךְטֿוֺב')), nfc('אַךְ־טוֺב'))

    def test_token_vegi_rafe_a_szohatar_utana(self):
        self.assertEqual(nfc(BR.maqqef_javit('בַּתֿ צִיּוֺן')), nfc('בַּת־צִיּוֺן'))

    def test_elozo_betu_vegbetu_alakra(self):
        self.assertEqual(nfc(BR.maqqef_javit('עִמהַֿחֲמוֺר')), nfc('עִם־הַחֲמוֺר'))

    def test_rovidites(self):
        self.assertEqual(nfc(BR.maqqef_javit('ב׳צֿ׳')), nfc('ב׳־צ׳'))

    def test_valtozatlan_es_idempotens(self):
        for sz in ('אֶזְרַח הָאָרֶץ', 'Gen 1:1', '', 'הָֿ'):
            self.assertEqual(BR.maqqef_javit(sz), sz)
        egyszer = BR.maqqef_javit('מִןהָֿאָרֶץ')
        self.assertEqual(BR.maqqef_javit(egyszer), egyszer)

    def test_a_sorrend_cserevel_egy_lepes(self):
        # a megjelenítés egyetlen héber lépése: javítás nélküli Strongnál is feloldja
        self.assertEqual(nfc(BR.heber_sorrend_javit('a מִןהָֿאָרֶץ b', 'H0001', {})), nfc('a מִן־הָאָרֶץ b'))


class MaqqefAlef(unittest.TestCase):
    """F241-KI16-B0-10: a maqqéf helyén álló pont nélküli „א” feloldása (a DictBDB.json betűcseréje)."""

    PAROK = [
        ('אֶתאבּוֺרְאֶ֑ךָ', 'אֶת־בּוֺרְאֶ֑ךָ'),
        ('אֵתאתּוֺרַת', 'אֵת־תּוֺרַת'),
        ('מַהאדּוֺדֵךְ', 'מַה־דּוֺדֵךְ'),
        ('מַהאלּוֺ', 'מַה־לּוֺ'),
        ('אֶלאתּוֺךְ', 'אֶל־תּוֺךְ'),
        ('עַלאשֵׁם', 'עַל־שֵׁם'),
        ('עַלאשִׁמְרַיהֶם', 'עַל־שִׁמְרַיהֶם'),
        ('עַלאשֵׁבֶט', 'עַל־שֵׁבֶט'),
        ('אֶלאגּוֺי', 'אֶל־גּוֺי'),
        ('אֶתאכּוֺס', 'אֶת־כּוֺס'),
        ('עַלאתּ', 'עַל־תּ'),
        ('אֶלאתּ', 'אֶל־תּ'),
        ('עַלאחוֺמוֺתַיִךְ', 'עַל־חוֺמוֺתַיִךְ'),
        ('בְּכָלאגּוֺיִם', 'בְּכָל־גּוֺיִם'),
        ('כֶּסֶףאֶ֗֗֗לאתּוֺךְ', 'כֶּסֶףאֶ֗֗֗ל־תּוֺךְ'),
        ('ויבאואֶ֗֗֗לאתּוֺךְ', 'ויבאואֶ֗֗֗ל־תּוֺךְ'),
    ]
    VALTOZATLAN = ('אלאלת', 'כלאים', 'כִּיאוֺר', 'אלאוס', 'כְּלָאוֺ', 'כָּלִאתִי', 'כָּֽלְאוּ', 'כִּלְאוֺ', 'כִלְאוֺ', 'כלאי',
                   'עדאל', 'עַלאֲֿשֶׁר', 'Gen 1:1', '',
                   # a bővítés álpozitív-próbái: nem pontosan az előtag (más magánhangzó, dagesh, sva), pontozott „א”
                   'הָעָלאש', 'מִלאתּ', 'אֶלְאתּ', 'כָּלָאתִי', 'שִׁבְעַלאֲשֶׁר', 'מַהאֲדֹנִי')

    def test_a_valodi_alakok_javulnak(self):
        for regi, uj in self.PAROK:
            self.assertEqual(nfc(BR.maqqef_alef_javit(regi)), nfc(uj), regi)
            self.assertEqual(nfc(BR.heber_sorrend_javit(regi, 'H0001', javitasok={}, betu=False)), nfc(uj), regi)

    def test_maqqef_utani_szo(self):
        # „עַל־מַה־זֶּה”: a maqqéf után kezdődő előtag is szóhatáros (a forrásban a rafe + „א”)
        self.assertEqual(nfc(BR.maqqef_alef_javit('עַל־מַהאזֶּה')), nfc('עַל־מַה־זֶּה'))

    def test_alpozitivok_valtozatlanok(self):
        for sz in self.VALTOZATLAN:
            self.assertEqual(BR.maqqef_alef_javit(sz), sz)

    def test_kornyezetben_es_idempotens(self):
        szoveg = 'לַעֲצַבִּים מַהאלּוֺ, compare Psa 50:16; הַשּׁ ׳אֶלאתּוֺךְ 2Sam 3:27'
        egyszer = BR.maqqef_alef_javit(szoveg)
        self.assertEqual(nfc(egyszer), nfc('לַעֲצַבִּים מַה־לּוֺ, compare Psa 50:16; הַשּׁ ׳אֶל־תּוֺךְ 2Sam 3:27'))
        self.assertEqual(BR.maqqef_alef_javit(egyszer), egyszer)


class HivatkozottVers(unittest.TestCase):
    """F105, DT-F105a: a hivatkozott-vers-próba (heber_sorrend.Biblia.van_versben, itelet_versen) egy kis TAHOT-on."""

    @classmethod
    def setUpClass(cls):
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'bdb_jelolt'))
        import heber_sorrend as HS
        cls.HS = HS
        cls.tmp = tempfile.mkdtemp()
        ut = os.path.join(cls.tmp, 'tahot.tsv')
        with open(ut, 'w', encoding='utf-8', newline='\n') as f:
            f.write('Igehely\tStrong-szám\tRagozott alak\n')
            for vers, szo in (('Péld 17:18', 'אָדָם'), ('Péld 17:18', 'חֲסַר'), ('Péld 17:18', 'לֵב'),
                              ('Sir 4:7', 'חֲלָבִים'), ('Sir 4:7', 'אָדָם')):
                f.write('%s\tH0000\t%s\n' % (vers, szo))
        cls.bib = HS.Biblia(ut)

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def test_hivatkozott_vers_dont(self):
        js, uj = 'ח לֵֿב׳אָדָם', 'אָדָם ח׳לֵֿב'
        self.assertEqual(self.HS.itelet_versen(self.bib, js, uj, 'Péld 17:18'), 'helyes')

    def test_masik_vers_nem_igazol(self):
        self.assertEqual(self.HS.itelet_versen(self.bib, 'ח לֵֿב׳אָדָם', 'אָדָם ח׳לֵֿב', 'Sir 4:7'), 'eldonthetetlen')

    def test_nincs_vers(self):
        self.assertIsNone(self.bib.van_versben('אָדָם לֵב', 'Jób 1:1'))


class HeberSorrendF105Tabla(unittest.TestCase):
    """A generált tábla F105-sorai: a hivatkozott-vers-próbával javított és a két kézi sor betöltődik és cserél."""

    def test_hivatkozott_vers_sorok(self):
        n = 0
        with open(BR.JAVITAS_UT, encoding='utf-8') as f:
            for s in f:
                m = s.rstrip('\n').split('\t')
                if len(m) > 10 and m[3] == 'heber_sorrend' and m[8] == 'javitva' and 'hivatkozott-vers-próba' in m[10]:
                    n += 1
        self.assertGreaterEqual(n, 1800)

    def test_h1245_amos_8_12(self):
        self.assertEqual(BR.heber_sorrend_javit('י ׳דבר Amos 8:12', 'H1245'), 'דבר י׳ Amos 8:12')

    def test_ket_kezi_sor(self):
        # a megjelenítés a forrás pontos alakját cseréli: a forrásalak a táblából (NFC szerint azonosítva)
        for st, forras, vart in (('H2638', 'ח לֵֿב׳אָדָם', 'אָדָם ח׳־לֵב'), ('H3801', 'קֹדֶשׁ׳כּ בַּֿד', 'כּ׳־בַּד קֹדֶשׁ')):
            alak = next(a for a, _u in BR.sorrend_javitasok().get(st, []) if nfc(a) == nfc(forras))
            self.assertEqual(nfc(BR.heber_sorrend_javit(alak, st)), nfc(vart))


class EgyszeriBetoltes(unittest.TestCase):
    """F235, DT-F235a (a): a javítótábla egyszer, egyetlen beolvasással töltődik be; a kimenet azonos a régi osztályonkénti beolvasással."""

    @staticmethod
    def _regi(hiba, ut):
        """A régi (F235 előtti) osztályonkénti beolvasás szó szerint: a viszonyítás."""
        tab = {}
        with open(ut, encoding='utf-8') as f:
            sorok = [s.rstrip('\n').split('\t') for s in f if not s.startswith('#')]
        fej = sorok[0] if sorok else []
        for s in sorok[1:]:
            d = dict(zip(fej, s))
            if d.get('hiba') == hiba and d.get('allapot') == 'javitva' and d.get('javitott_alak'):
                tab.setdefault(d['strong'], {}).setdefault(d['forras_alak'], set()).add(d['javitott_alak'])
        return {st: sorted(((a, next(iter(b))) for a, b in t.items() if len(b) == 1), key=lambda p: -len(p[0]))
                for st, t in tab.items()}

    def test_azonos_a_regi_beolvasassal(self):
        for hiba in ('heber_sorrend', 'atiras', 'zarojel'):
            self.assertEqual(BR._javitasok(hiba), self._regi(hiba, BR.JAVITAS_UT), hiba)
        tobb = BR._javitasok_tobb(('heber_sorrend', 'atiras', 'zarojel'))
        for hiba in tobb:
            self.assertEqual(tobb[hiba], self._regi(hiba, BR.JAVITAS_UT), hiba)

    def test_publikus_gyorsitotarak_egyeznek_a_regivel(self):
        BR.betolt_javitasok()
        self.assertEqual(BR.sorrend_javitasok(), self._regi('heber_sorrend', BR.JAVITAS_UT))
        self.assertEqual(BR.atiras_javitasok(), self._regi('atiras', BR.JAVITAS_UT))
        self.assertEqual(BR.zarojel_javitasok(), self._regi('zarojel', BR.JAVITAS_UT))

    def test_egyszerre_kert_betoltes_egyszer_olvas(self):
        import threading
        regi = (BR._SORREND, BR._ATIRAS, BR._ZAROJEL, BR._javitasok_tobb, BR._BETU, BR._betu_szamol)
        db, betu_db = [], []
        orig, betu_orig = BR._javitasok_tobb, BR._betu_szamol

        def szamol(hibak, ut=None):
            db.append(tuple(hibak))
            return orig(hibak, ut)
        def betu_szamol(ut):
            betu_db.append(ut)
            return betu_orig(ut)
        BR._SORREND = BR._ATIRAS = BR._ZAROJEL = BR._BETU = None
        BR._javitasok_tobb = szamol
        BR._betu_szamol = betu_szamol
        try:
            szalak = [threading.Thread(target=f) for f in (BR.sorrend_javitasok, BR.atiras_javitasok, BR.zarojel_javitasok, BR.betolt_javitasok,
                                                          BR.betu_javitasok) * 3]
            for t in szalak:
                t.start()
            for t in szalak:
                t.join()
            self.assertEqual(len(db), 1, 'a három osztály táblája egyszer olvasandó be: %r' % (db,))
            self.assertEqual(len(betu_db), 1, 'a betűjavítás táblája egyszer olvasandó be: %r' % (betu_db,))
            BR.sorrend_javitasok(), BR.atiras_javitasok(), BR.zarojel_javitasok(), BR.betu_javitasok()
            self.assertEqual((len(db), len(betu_db)), (1, 1), 'a kész gyorsítótár nem olvas újra')
        finally:
            BR._SORREND, BR._ATIRAS, BR._ZAROJEL, BR._javitasok_tobb, BR._BETU, BR._betu_szamol = regi


if __name__ == '__main__':
    unittest.main()
