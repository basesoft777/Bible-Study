"""ARCHÍV (F241-KI23.4, 2026-12-24): történeti; a lapgen `thayer_fa` már nem normalizál, a próbák nem futnak zölden.

A Thayer-normalizáló (`thayer_normalizalo`; DT1158 K46, DT1153 K39, DT1154 K42, 2. változat:
DT1159–DT1163, DT-F241tmb) próbái: a spec 6. szakaszának bemenet → kimenet táblája, a régi magyar névalakok
(DT1160), az idempotencia, a B78 utáni kötött sorrend a `thayer_fa`-n, és a glossza-kinyerés (B út: a kiválasztás a
nyers alakból, a megjelenés normalizált)."""
import os
import pickle
import sys
import unittest

_ITT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _ITT)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(_ITT)), 'eszkozok'))
from lapgen.tesztek import kozos  # noqa: E402

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

import szotari_glossza  # noqa: E402
import thayer_normalizalo as N  # noqa: E402

# (bemenet, kimenet); a kimenet None: változatlan
ESETEK = (
    ("a 'szféra' értelmében", 'a „szféra” értelmében'),
    ("(R. V. széljegyzetben: 'Or lives')), Jel", '(R. V. széljegyzetben: „Or lives”)), Jel'),
    ("Winer's Grammar, 38", None),
    ("(Philo's Lehre", None),
    ("ἀφ' ὑμῶν, Jak 4:2", None),
    ("(l. alább θ'.), megint", None),
    ("ezért 'a vigasztalás faluja,' (mások szerint 'Náhum faluja' (tulajdonnév))",
     'ezért „a vigasztalás faluja,” (mások szerint „Náhum faluja” (tulajdonnév))'),
    ("(`a földi cselekvés köréből kivéve' Westc", '(„a földi cselekvés köréből kivéve” Westc'),
    ("„hálaadással megszentelni valamit, 'megáldani'”", '„hálaadással megszentelni valamit, »megáldani«”'),
    ("'Levél a laodiceaiakhoz (vagy 'a laodiceaiaktól')'", '„Levél a laodiceaiakhoz (vagy »a laodiceaiaktól«)”'),
    ("'rá'-hulló bajok", '„rá”-hulló bajok'),
    ("Alex.'s Kitto, a címszónál", None),
    ("(Sophocles' Lexicon …; Stephanus' Thesaurus", None),
    ("Luk 14:6' τί ἐροῦμεν", None),
    ("vö. 'Teaching stb. 16, 5; Herm.", None),
    ("ti. 'többlet','túlbőség,' (A. V.", 'ti. „többlet”,„túlbőség,” (A. V.'),
    ('Euripides, Hec. 571', 'Euripidész, Hec. 571'),
    ('Aeschylustól és Hérodotosztól kezdve', 'Aiszkhülosztól és Hérodotosztól kezdve'),
    ('Diodorusnál 2, 57', 'Diodórosznál 2, 57'),
    ('Sophocles Antig. 1204', 'Szophoklész Antig. 1204'),
    ('Ebeling, Lex. Homer, a címszónál', None),
    ("Sophocles' Lexicon", None),
    ('Sophocles professzor', None),
    ('Zsolt 33:23 (Ps. 34:23>); Jel 1:1', 'Zsolt 33:23 (Ps. 34:23); Jel 1:1'),
    ('Ján 5:25>; ἵνα', 'Ján 5:25; ἵνα'),
    ('ApCsel 22:6,17> (vö. Winers', 'ApCsel 22:6,17 (vö. Winers'),
    ('ψααδα> helyett', 'ψααδα helyett'),
    ('Mk 5:19 k.>; Luk', 'Mk 5:19 k.; Luk'),
    ('Che Du > = hírné', None),
    ('a < b > c', None),
    ('( Sir 6:34 )', '(Sir 6:34)'),
    ('( L T Tr WH)', None),
    # DT1160: a régi magyar alakok és a ragos alakok a tábla soraival
    ('Aelianus v. h. 1, 32', 'Ailianosz v. h. 1, 32'),
    ('Aelianusnál 3, 1', 'Ailianosznál 3, 1'),
    ('Aelian v. h. 1, 32', 'Ailianosz v. h. 1, 32'),
    ('Strabo 1, 3, 5', 'Sztrabón 1, 3, 5'),
    ('Strabón, 12', 'Sztrabón, 12'),
    ('Diodorusnál, Strabónál', 'Diodórosznál, Sztrabónnál'),
    ('Pindaros Ol. 1', 'Pindarosz Ol. 1'),
    ('Pindarostól kezdve', 'Pindarosztól kezdve'),
    ('Pindartól kezdve', 'Pindarosztól kezdve'),
    ('Sztrabónnál, Pindarosztól, Ailianosz', None),
    ('egy egyszerű magyar mondat, Jn 3:16', None),
)


class Esetek(unittest.TestCase):
    def test_bemenet_kimenet(self):
        for be, ki in ESETEK:
            with self.subTest(be=be):
                self.assertEqual(N.normalizal(be), be if ki is None else ki)

    def test_idempotens_es_a_szerkesztesek_ugyanazt_adjak(self):
        for be, _ki in ESETEK:
            with self.subTest(be=be):
                n = N.normalizal(be)
                self.assertEqual(N.normalizal(str(n)), n)
                x = be
                for s, e, u in reversed(N.szerkesztesek(be)):
                    x = x[:s] + u + x[e:]
                self.assertEqual(x, n)

    def test_a_ket_alak_egyutt_jar(self):
        n = N.normalizal("a 'szféra' értelmében")
        self.assertEqual(n.nyers, "a 'szféra' értelmében")
        self.assertEqual(N.normalizal(n).nyers, n.nyers)            # kétszer normalizálva is az eredeti nyers alak
        self.assertEqual(pickle.loads(pickle.dumps(n)).nyers, n.nyers)
        self.assertIsNone(N.normalizal(None))
        self.assertEqual(N.normalizal(''), '')

    def test_ketes_jel_marad(self):
        t = "vö. 'Teaching stb. 16, 5; Herm."
        self.assertEqual(N.ketes_jelek(t), [4])

    def test_nevtabla_a_sigla_tablaval(self):
        """A `NEVTABLA` és az `adat/thayer_sigla.tsv` `antik szerző` sorai nem csúsznak szét: a táblában álló név
        `besorolt`, és a magyar alakja azonos."""
        with open(os.path.join(kozos.GYOKER, 'adat', 'thayer_sigla.tsv'), encoding='utf-8') as f:
            sorok = [s.split('\t') for s in f.read().split('\n') if s and not s.startswith('#')]
        fej = sorok[0]
        talalt = 0
        for s in sorok[1:]:
            r = dict(zip(fej, s))
            if r.get('forrasalak') in N.NEVTABLA:
                talalt += 1
                with self.subTest(r['forrasalak']):
                    self.assertEqual(r['allapot'], 'besorolt')
                    self.assertEqual(r['magyar_alak'], N.NEVTABLA[r['forrasalak']])
        self.assertGreaterEqual(talalt, 6)          # a mai 6 `besorolt` sor; a K39 11 új sora még nincs az adatban


class ReszletNormalizal(unittest.TestCase):
    """B út (DT-F241tmb): a nyersből kinyert részlet a normalizált alakban; csak a normalizáló saját cseréi."""

    def test_reszlet(self):
        t = "kamra, különösen 'belső kamra' (Mt 6:6)"
        self.assertEqual(N.reszlet_normalizal(t, "kamra, különösen 'belső kamra'"), 'kamra, különösen „belső kamra”')
        t = 'a görög írásokban gyakran Aeschylustól kezdve, Jn 3:16'
        self.assertEqual(N.reszlet_normalizal(t, 'a görög írásokban gyakran Aeschylustól…'),
                         'a görög írásokban gyakran Aiszkhülosztól…')
        self.assertEqual(N.reszlet_normalizal('sima szöveg', 'sima'), 'sima')

    def test_csonka_nev_a_reszlet_vegen_elmarad(self):
        self.assertEqual(N.reszlet_normalizal('gyakran Aeschylustól kezdve', 'gyakran Aeschyl…'), 'gyakran…')


# T4 (DT-F241th): a héber futam sorrendje; (bemenet, kimenet), a kimenet None: változatlan
HEBER_ESETEK = (
    # egyszerű kétegységes futam: a vizuális (fordított) sorrend a logikaira fordul
    ('(mint a יוּמָת מות, 2Móz 21:17)', '(mint a מות יוּמָת, 2Móz 21:17)'),
    # háromegységes futam, a niqqud változatlan
    ('a יְהוָה בְּשֵׁם קָרָא az Úr', 'a קָרָא בְּשֵׁם יְהוָה az Úr'),
    # egybetűs tag
    ('a פ עִם נִלְחַם megfelelője', 'a נִלְחַם עִם פ megfelelője'),
    # a maqafos egység egy egység: a belső sorrendje változatlan
    ('(אֶל־נֶפֶשׁ פּ בִּקֵּשׁ)', '(בִּקֵּשׁ פּ אֶל־נֶפֶשׁ)'),
    ('עַל־פִּי יָקוּם', 'יָקוּם עַל־פִּי'),
    # (a szó végi maqaf esete nem ebben a táblában, hanem a `test_szo_vegi_maqaf`-ban áll: ott a megfordítás nem involúció)
    # két külön futam egy szakaszban, magyar szöveggel elválasztva
    ('a אב גד és a הו וז', 'a גד אב és a וז הו'),
    # felsorolás (vessző) és közbeékelt szó nem futam
    ('אב, גד', None),
    ('אב és גד', None),
    ('אב (גד)', None),
    # egyetlen héber szó nem futam
    ('a קָרָא címszónál', None),
    # palindrom futam változatlan
    ('a יום יום kifejezés', None),
    ('פ על פ', None),
    # a „...”-tal határos futam kimarad (mindkét oldalon, szóközzel és a „…” jellel is)
    ('פ עַל פ... נִקְרָא שֵׁם...', None),
    ('... אב גד', None),
    ('אב גד ...', None),
    ('אב גד …', None),
    ('… אב גד', None),
    ('(פּ אֶת־נֶפֶשׁ בִּקֵּשׁ...', None),
    # a pontokkal nem határos futam a pontos szakaszban is megfordul
    ('לוּחות הַבְּרִית, 5Móz 9:9 ... a מות יוּמָת', 'הַבְּרִית לוּחות, 5Móz 9:9 ... a יוּמָת מות'),
    # nem széttört nbsp-es szóköz is elválasztó
    ('אב\u00a0גד', 'גד\u00a0אב'),
)


class HeberSorrend(unittest.TestCase):
    def test_esetek(self):
        for be, ki in HEBER_ESETEK:
            with self.subTest(be=be):
                self.assertEqual(N.heber_sorrend(be), be if ki is None else ki)
                self.assertEqual(N.normalizal(be), be if ki is None else ki)

    def test_involucio_es_normalizal_ujrafuttatasa(self):
        """A szó végi maqaf nélküli esetekre (e tábla) a megfordítás önmaga fordítottja (a szó végi maqafos eset nem ilyen:
        `test_szo_vegi_maqaf`); a `normalizal` a már normalizált szövegen a nyers alakból indul, ezért az
        eredmény kétszer normalizálva is ugyanaz (nem fordul vissza)."""
        for be, ki in HEBER_ESETEK:
            with self.subTest(be=be):
                self.assertEqual(N.heber_sorrend(N.heber_sorrend(be)), be)
                n = N.normalizal(be)
                self.assertEqual(N.normalizal(n), n)
                self.assertEqual(N.normalizal(n).nyers, be)

    def test_szo_vegi_maqaf(self):
        """G3056 sz17: a vizuális `דְּבַר עַל־` szó végi maqafja a megfordítás után a következő szóhoz kapcsol."""
        for be, ki in (('(vagy דְּבַר עַל־) בִּלְתִּי', '(vagy עַל־דְּבַר) בִּלְתִּי'),
                       ('(vagy דְּבַר עַל־), a', '(vagy עַל־דְּבַר), a'),
                       ('עַל־דְּבַר', None), ('אֶל־פֶּה', None)):
            with self.subTest(be=be):
                self.assertEqual(N.normalizal(be), be if ki is None else ki)
                self.assertEqual(N.normalizal(N.normalizal(be)), N.normalizal(be))

    def test_a_tobbi_lepessel_egyutt(self):
        be = "a 'szféra' (G. 38>) יוּמָת מות ( Sir 6:34 ) Aeschylus"
        self.assertEqual(N.normalizal(be), 'a „szféra” (G. 38) מות יוּמָת (Sir 6:34) Aiszkhülosz')

    def test_a_glossza_nem_erint(self):
        """A `szerkesztesek` és a `reszlet_normalizal` az első három lépést írja le; a glossza kinyerése a nyersből
        történik, és a sorrendlépést nem alkalmazza (a teljes Thayer-adaton a glosszák egyike sem tartalmaz megfordítandó
        futamot: `ThayerFa.test_glossza_futam_nelkuli`)."""
        t = "a 'x' יוּמָת מות"
        self.assertTrue(all(v <= t.index('י') for _s, v, _u in N.szerkesztesek(t)))   # a héber futamot nem érinti
        self.assertEqual(N.reszlet_normalizal(t, "a 'x'"), 'a „x”')


class ThayerFa(unittest.TestCase):
    """A kötött sorrend (spec 7/1.): a B78 a nyers szövegre illeszkedik, a normalizáló utána fut. Ha a normalizáló
    előbb futna, a G1941 sz7 `22:16>; Róm 10:13` és a G5356 sz2 `Aeschylus és Hérodotosz óta` B78-sora elavulna
    (BemenetHiba). A glossza a 2. változat szerint a nyersből választ (DT1159)."""

    @classmethod
    def setUpClass(cls):
        from lapgen import bemenet
        from lapgen.bemenet import gerinc as gerinc_be
        from lapgen.szamitas import szocikkek as SZ
        from lapgen.szoveg import MotivumId
        b = bemenet.Bemenet(kozos.GYOKER)
        cls.g = gerinc_be.gerinc(b)
        cls.forditasok = SZ._Forrasok(b, MotivumId('ISTENTISZT-001')).forditasok

    def _szakasz(self, strong, kulcs):
        sz = self.g.thayer_fa(strong, self.forditasok)[0][0]
        return next(x for x in ([sz['fej']] if sz['fej'] else []) + sz['szakaszok'] if x[4] == kulcs)

    def test_b78_utan_normalizal(self):
        hu = self._szakasz('G1941', 'sz7')[2]
        self.assertIn('22:16; Róm 10:13', hu)
        hu = self._szakasz('G5356', 'sz2')[2]
        self.assertIn('Aiszkhülosz és Hérodotosz óta', hu)
        self.assertIsInstance(hu, N.NormalizaltSzoveg)

    def test_b78_utan_heber_sorrend(self):
        """T4: a G1941 sz7 `יְהוָה בְּשֵׁם קָרָא` futamát nem a B78, hanem a normalizáló fordítja meg; a „...”-tal határos
        futamot a B78 fordítja (G1941 sz4, G2212 sz4), a normalizáló nem nyúl hozzá."""
        hu = self._szakasz('G1941', 'sz7')[2]
        self.assertIn('קָרָא בְּשֵׁם יְהוָה', hu)
        self.assertIn('יְהוָה בְּשֵׁם קָרָא', hu.nyers)
        hu = self._szakasz('G1941', 'sz4')[2]
        self.assertIn('נִקְרָא שֵׁם...', hu)
        # a K40 B78-sora kivezetve, a kimenet változatlan; a vegyes sor csak a betűcserét tartja (G0133 sz2 הַתּודָד → הַתּודָה)
        self.assertIn('(זֶבַח הַתּודָה, 3Móz 7:13)', self._szakasz('G0133', 'sz2')[2])
        self.assertIn('חַג הַמַּצּות', self._szakasz('G0106', 'sz2')[2])
        # az elő-fordított B78-sor (nem tiszta fordítás): a lépés után a jóváhagyott / szokásos alak áll (T5)
        self.assertIn('(פֶּה אֶל־פֶּה דִּבֶּר, 4Móz 12:8)', self._szakasz('G4750', 'sz3')[2])
        self.assertIn('יָשַׁב לִימִין פְּ', self._szakasz('G1188', 'sz2')[2])
        self.assertIn('עֵת עֶרֶב', self._szakasz('G3796', 'sz3')[2])
        self.assertIn('כָּרַת בְּרִית עַל פ...', self._szakasz('G1909', 'sz41')[2])
        self.assertIn('שָׁלַח יָד אֶל פ...', self._szakasz('G1911', 'sz4')[2])

    def test_glossza_futam_nelkuli(self):
        """A glossza a nyersből jön, a sorrendlépést nem alkalmazza: egyetlen Thayer-szakasz glosszája (a szakasz
        kiválasztott meghatározása, a fej-glossza) sem tartalmaz megfordítandó héber futamot."""
        osszes = 0
        for strong in sorted(self.g._thayer_szakaszok()):
            for szocikk in self.g.thayer_fa(strong, self.forditasok)[0]:
                for _ut, jel, hu, _a, _k in ([szocikk['fej']] if szocikk['fej'] else []) + szocikk['szakaszok']:
                    if not hu or not N.heber_sorrend_szerkesztesek(str(hu.nyers)):
                        continue
                    osszes += 1
                    for g in (szotari_glossza.thayer_glossza(jel, '', hu), szotari_glossza.thayer_fej_glossza(hu)):
                        self.assertFalse(g and N.heber_sorrend_szerkesztesek(g), (strong, jel, g))
        self.assertGreater(osszes, 0)

    def test_a_normalizalo_be_van_kotve(self):
        hu = self._szakasz('G4151', 'sz5')[2]
        self.assertNotIn('Aeschylus', hu)
        self.assertIn('Aiszkhülosz', hu)

    def test_glossza_nem_valtozik(self):
        """A 196 érintett szakaszból három (köztük egy angol): a normalizált szövegből sem lép be új „…” idézet
        glosszaként; a nyersből kinyert glossza normalizálva azonos a bekötés utánival."""
        for strong, kulcs, vart in (('G0091', 'sz9', None),              # „the wrong which he hath done”
                                    ('G4594', 'sz2', None),
                                    ('G5611', 'sz2', None),
                                    ('G5009', 'sz4', 'kamra, különösen „belső kamra”'),
                                    ('G4151', 'sz5', 'az orr vagy a száj lehelete, a görög írásokban gyakran '
                                                     'Aiszkhülosztól…')):
            with self.subTest(strong=strong, kulcs=kulcs):
                _ut, jel, hu, _a, _k = self._szakasz(strong, kulcs)
                self.assertIsInstance(hu, N.NormalizaltSzoveg)
                self.assertEqual(szotari_glossza.thayer_glossza(jel, '', hu), vart)
                self.assertEqual(szotari_glossza.thayer_glossza(jel, '', hu),
                                 N.reszlet_normalizal(hu.nyers, szotari_glossza.thayer_glossza(jel, '', hu.nyers)))

    # F241-KI16-B0-5: a kapu a kódtól független: a tiltott nyelvtani/jelölő kifejezések saját listája (nem a
    # `szotari_glossza` regexeinek másolata), a címke elején álló vagy egészét kitevő nyelvtani/jelölő/forrás-kifejezés, ill. a „közép alak” végződés.
    NYELVTANI_ELEJE = ('határozószó', 'kötőszó', 'elöljárószó', 'indulatszó', 'közép alak', 'deponens', 'depon.',
                       'tulajdonképpen', 'szó szerint', 'átvitt értelemben', 'képletesen', 'metonímiával', 'innen',
                       'azaz', 'általánosan', 'jelentése', 'tágabb értelemben', 'szűkebb értelemben', 'eredetileg',
                       'különösen', 'ragozhatatlan', 'személyes névmás')
    FORRAS_EGESZ = ('az újszövetségben', 'a klasszikus görögben', 'a klasszikus nyelvben', 'a görög irodalomban',
                    'a görög iratokban', 'világi szerzőknél', 'a világi szerzőknél ritka', 'világi szerzőknél nem található',
                    'későbbi szó', 'későbbi görög szó', 'rec', 'a bibliában', 'a bibliai görögben', 'gyakran a septuagintában',
                    'klasszikus kor utáni', 'tárgyesettel áll', 'birtokos esettel', 'részes esettel',
                    # E5 (a #1317 Opus-ellenőre): a 73 megszűnt rossz címkéből a kapu által nem fogott 16 (a latinok a
                    # `latin ` kezdettel), rögzített negatív készletként
                    'tagadó, szétválasztó kötőszó', 'helyre és időre vonatkozó határozószó', 'elöljárószókkal',
                    'a bibliában csak egyszer', 'mint a klasszikus szerzőknél', 'gyakran a jelenések könyvében',
                    'a septuagintában nem található', 'latinet inde',
                    # E4: a kieső címke helyére lépő nem-jelentések (a #1317 fején mért kimenet)
                    'a név előfordul', 'rüetschi in', 'weizsäcker in', 'áll', 'amely jelöli', 'a görög bibliában csak lukácsnál',
                    'a későbbi görögben', 'a septuagintában', 'a szent iratokban igen gyakori', 'plautus praehibeo azaz praebeo',
                    'a lakosaira', 'az egyik a beszédre, a másik a gondolkodásra vonatkozik',
                    # K2 (kapitányi döntés, 2026-12-21): a G2596 teljes darabja
                    'mint a klasszikus görögben, birtokos esettel és tárgyesettel áll')
    # a D7(a) jelölője csak szóközzel és szóval követve jelölő („különösen a későbbi görögben”); a vessző utáni
    # felsorolástag jelentés (E2, G3122 μάλιστα: „különösen, főként, leginkább, …”)
    JELOLO_CSAK_SZOKOZZEL = ('különösen',)

    @classmethod
    def _nem_jelentes(cls, gl):
        """Igaz, ha a fej-glossza címkéje nyelvtani/forrás-jelölő, nem jelentés."""
        import re
        l = re.sub(r'\s+', ' ', (gl or '').strip(' ,.;')).lower()
        if not l:
            return False
        if l in cls.FORRAS_EGESZ or l.endswith('közép alak') or l.startswith('winers rwb'):
            return True
        if l.startswith('latin ') or l.startswith('latinul ') or l.startswith('amely ') or l.endswith(', uo'):
            return True  # E1/E3/E5: latin előtag, „amely …” vonatkozó mellékmondat, „…, uo” hivatkozás-csonk
        if any(l == t or l.startswith(t + ' ') or (l.startswith(t + ',') and t not in cls.JELOLO_CSAK_SZOKOZZEL)
               for t in cls.NYELVTANI_ELEJE):
            return True
        return False

    def test_kapu_fogja_a_rossz_cimket(self):
        """A kapu önmagában is működik: a B0-3/B0-4/B0-5 mért rossz címkéi mind fennakadnak (előtte >0), a jó nem."""
        for rossz in ('határozószó', 'deponens közép alak', 'közép alak', 'az Újszövetségben', 'a klasszikus görögben', 'Rec',
                      'tulajdonképpen gyűjtés, összegyűjtés', 'határozószó , örömmel, szívesen', 'kötőszó, jóllehet',
                      'kikérni, követelni valakitől . közép alak', 'innen tulajdonképpen'):
            with self.subTest(rossz=rossz):
                self.assertTrue(self._nem_jelentes(rossz))
        for jo in ('gyűjtés, összegyűjtés', 'örömmel, szívesen', 'célt téveszteni', 'ellenmondás nélkül'):
            with self.subTest(jo=jo):
                self.assertFalse(self._nem_jelentes(jo))

    def test_fej_glossza_nem_jelolo_szo(self):
        """F241-KI16-B0-2/B0-3/B0-4: a Thayer `fej` sorának glosszája a teljes adaton nem nyelvtani/forrás-jelölő és nem jelölő
        (a független kapu, `_nem_jelentes`). Mérés a javítás előtt a main-en: 5412 fej-sorból 2305-nek volt glosszája, ebből
        határozószó/kötőszó/elöljárószó-címke 199, közép alak 35, forrásjelölő 38, latin 12, jelölő-előtag 116, ragozhatatlan/
        személyes névmás 6 (összesen 406 változó, 67 glossza megszűnt); a javítás után a rossz címke 0."""
        osszes = rossz = 0
        for strong in sorted(self.g._thayer_szakaszok()):
            for szocikk in self.g.thayer_fa(strong, self.forditasok)[0]:
                fej = szocikk['fej']
                if not fej or not fej[2]:
                    continue
                osszes += 1
                gl = szotari_glossza.thayer_fej_glossza(fej[2])
                if self._nem_jelentes(gl):
                    rossz += 1
                    self.fail((strong, gl))
        self.assertGreater(osszes, 1000)
        self.assertEqual(rossz, 0)
        for strong, vart in (('G0264', 'célt téveszteni'), ('G0369', 'ellenmondás nélkül'), ('G0780', 'örömmel, szívesen')):
            with self.subTest(strong=strong):
                fej = self.g.thayer_fa(strong, self.forditasok)[0][0]['fej']
                self.assertEqual(szotari_glossza.thayer_fej_glossza(fej[2]), vart)

    # F241-KI16 #1317 javítókör: az Opus-ellenőr E1–E6 lelete és a kapitány D7-szabálya (2026-12-20):
    # (a) az „átvitt értelemben”, „képletesen”, „metonímiával”, „különösen”, „innen” + szó darab nem fejglossza: a
    #     következő érvényes darab jön, különben csak az alak (None);
    # (b) a „tulajdonképpen” darab marad (az előtag lekerül), kivéve a gondolatjeles etimológiai magyarázatot (G3056);
    # (c) csonk nem lehet (G3113, G2326, G1577).
    # E1: a „latin <latin szó>” előtag lekerül, a magyar jelentés marad. E2: a felsorolástag jelölő marad. E3: a szűrők
    # (szám, görög stb.) a gondolatjel/mondatvég-vágás ELŐTTI darabon futnak. E4: a kieső címke helyére nem léphet
    # nem-jelentés. A várt kimenet a #1317 fején mért fejszövegből (naplo: a gazda, `D:\Claude\scratch-szuk\t1317`).
    ELLENORI_VART = (
        ('G3611', 'valamiben lakni'),                                   # E1
        ('G3122', 'különösen, főként, leginkább, mindenekfelett'),      # E2
        ('G2326', None),                                                # E3, D7(a)(c)
        ('G3113', 'messziről, távol'),                                  # D7(a)(c)
        ('G1577', 'gyűlés'),                                            # E6, D7(c)
        ('G3056', None),                                                # D7(b)
        ('G1942', None), ('G5593', None),                               # D7(a)
        ('G4614', None), ('G5085', None), ('G4133', None), ('G3754', None),
        ('G2596', None), ('G0040', None), ('G3930', None),              # E4
        ('G1894', 'mikor már, minthogy már'),                           # K2: az E1 a nyelvtani előtag után is
        # az Opus-ellenőr E-3/E-4 lelete (kapitányi döntés, 2026-12-21): a B0-9-ig csak az alak (None)
        ('G5228', None), ('G1909', None), ('G1280', None),
    )
    ELLENORI_TILTOTT = (                                                # E4: a mai rossz érték nem maradhat
        ('G4066', 'a lakosaira'),
    )
    # K2 (kapitányi döntés, 2026-12-21): a G4771, G1909, G1280 mércéje lazul — bármi lehet, ami a független kapun
    # átmegy (a None is); a végleges glossza a B0-9-ben. A régi rossz értékük („amely …”, „a görög Bibliában csak
    # Lukácsnál”) a kapun fennakad, így nem maradhat.
    ELLENORI_LAZA = ('G4771',)  # a G1909 és a G1280 2026-12-21 óta az ELLENORI_VART-ban (None)
    # K1 (A) (kapitányi döntés, 2026-12-21): a csonkuló „tulajdonképpen” darab után csak érvényes következő darabra
    # lépünk; a kapu ezeket név szerint engedi (legfeljebb 5), új értékük a jelentésbe, és javulás kell legyen
    D7C_ENGEDETT = ('G1577', 'G0662', 'G0303')

    def test_fej_glossza_valtozas_kapu(self):
        """Változás-kapu a teljes táblán (a javítókör mércéjének pótlása, 2026-12-21; a kapitány D7-pontosítása: „a többi
        csonkos glossza a változás-összevetésben 0 marad”): a javítás előtti kimenethez (`naplok/F241_KI16_1317_fej_elotte.tsv`)
        képest változni csak az ELLENORI_VART / ELLENORI_TILTOTT Strongjain és ott szabad, ahol a régi glossza a független
        kapun (`_nem_jelentes`) fennakad; minden más fej-sor glosszája bájtra azonos marad."""
        import os
        ut = os.path.join(kozos.GYOKER, 'naplok', 'F241_KI16_1317_fej_elotte.tsv')
        regi = {}
        with open(ut, encoding='utf-8-sig') as f:
            for sor in f.read().split('\n'):
                if sor and not sor.startswith('#'):
                    c = sor.split('\t')
                    regi[(c[0], int(c[1]))] = None if c[2] == '-' else c[2]
        szabad = ({s for s, _v in self.ELLENORI_VART} | {s for s, _v in self.ELLENORI_TILTOTT}
                  | set(self.ELLENORI_LAZA) | set(self.D7C_ENGEDETT))
        elter = []
        for (strong, i), rg in sorted(regi.items()):
            if strong in szabad or self._nem_jelentes(rg):
                continue
            fej = self.g.thayer_fa(strong, self.forditasok)[0][i]['fej']
            uj = szotari_glossza.thayer_fej_glossza(fej[2])
            if uj != rg:
                elter.append('%s: %r -> %r' % (strong, rg, uj))
        self.assertGreater(len(regi), 5000)
        self.assertEqual(elter, [], '%d tiltott változás:\n%s' % (len(elter), '\n'.join(elter[:60])))

    def test_fej_glossza_ellenori_leletek(self):
        for strong, vart in self.ELLENORI_VART:
            with self.subTest(strong=strong):
                fej = self.g.thayer_fa(strong, self.forditasok)[0][0]['fej']
                self.assertEqual(szotari_glossza.thayer_fej_glossza(fej[2]), vart)
        for strong, rossz in self.ELLENORI_TILTOTT:
            with self.subTest(strong=strong, tiltott=rossz):
                fej = self.g.thayer_fa(strong, self.forditasok)[0][0]['fej']
                gl = szotari_glossza.thayer_fej_glossza(fej[2])
                self.assertNotEqual(gl, rossz)
                self.assertFalse(self._nem_jelentes(gl), gl)
        for strong in self.ELLENORI_LAZA + self.D7C_ENGEDETT:
            with self.subTest(strong=strong, laza=True):
                fej = self.g.thayer_fa(strong, self.forditasok)[0][0]['fej']
                self.assertFalse(self._nem_jelentes(szotari_glossza.thayer_fej_glossza(fej[2])))

    def test_fej_glossza_es_csak_alak(self):
        _ut, _jel, hu, _a, _k = self._szakasz('G0282', 'sz7')
        self.assertEqual(szotari_glossza.thayer_fej_glossza(hu), '„akinek anyját nem jegyzi fel a nemzetségtábla”')
        self.assertEqual(szotari_glossza.thayer_csak_alak(hu), szotari_glossza.thayer_csak_alak(hu.nyers))


if __name__ == '__main__':
    unittest.main()
