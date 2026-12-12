"""A Thayer-normalizáló (`lapgen.bemenet.thayer_normalizalo`; DT-F241aa K46, DT-F241v K39, DT-F241w K42, 2. változat:
DT-F241ab–af, DT-F241tm2) próbái: a spec 6. szakaszának bemenet → kimenet táblája, a régi magyar névalakok
(DT-F241ac), az idempotencia, a B78 utáni kötött sorrend a `thayer_fa`-n, és a glossza-kinyerés (B út: a kiválasztás a
nyers alakból, a megjelenés normalizált)."""
import os
import pickle
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from lapgen.tesztek import kozos  # noqa: E402

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

import szotari_glossza  # noqa: E402
from lapgen.bemenet import thayer_normalizalo as N  # noqa: E402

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
    # DT-F241ac: a régi magyar alakok és a ragos alakok a tábla soraival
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
    """B út (DT-F241tm2): a nyersből kinyert részlet a normalizált alakban; csak a normalizáló saját cseréi."""

    def test_reszlet(self):
        t = "kamra, különösen 'belső kamra' (Mt 6:6)"
        self.assertEqual(N.reszlet_normalizal(t, "kamra, különösen 'belső kamra'"), 'kamra, különösen „belső kamra”')
        t = 'a görög írásokban gyakran Aeschylustól kezdve, Jn 3:16'
        self.assertEqual(N.reszlet_normalizal(t, 'a görög írásokban gyakran Aeschylustól…'),
                         'a görög írásokban gyakran Aiszkhülosztól…')
        self.assertEqual(N.reszlet_normalizal('sima szöveg', 'sima'), 'sima')

    def test_csonka_nev_a_reszlet_vegen_elmarad(self):
        self.assertEqual(N.reszlet_normalizal('gyakran Aeschylustól kezdve', 'gyakran Aeschyl…'), 'gyakran…')


class ThayerFa(unittest.TestCase):
    """A kötött sorrend (spec 7/1.): a B78 a nyers szövegre illeszkedik, a normalizáló utána fut. Ha a normalizáló
    előbb futna, a G1941 sz7 `22:16>; Róm 10:13` és a G5356 sz2 `Aeschylus és Hérodotosz óta` B78-sora elavulna
    (BemenetHiba). A glossza a 2. változat szerint a nyersből választ (DT-F241ab)."""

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

    def test_fej_glossza_es_csak_alak(self):
        _ut, _jel, hu, _a, _k = self._szakasz('G0282', 'sz7')
        self.assertEqual(szotari_glossza.thayer_fej_glossza(hu), '„akinek anyját nem jegyzi fel a nemzetségtábla”')
        self.assertEqual(szotari_glossza.thayer_csak_alak(hu), szotari_glossza.thayer_csak_alak(hu.nyers))


if __name__ == '__main__':
    unittest.main()
