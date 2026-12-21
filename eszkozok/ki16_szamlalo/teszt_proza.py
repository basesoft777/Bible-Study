"""KI16.3 — a `proza.py` (PROZA-TENY) tesztje: pozitív, negatív, valódi KI14-lap, adat.

Futtatás: python eszkozok/ki16_szamlalo/teszt_proza.py
"""

import os
import sys
import tempfile
import unittest

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import proza  # noqa: E402

GYOKER = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
KI15 = os.path.join(GYOKER, 'naplok', 'KI16_meres', 'ki15_leletek.tsv')
KI14_LAP = 'D:/Claude/scratch-ki14/lap'

H37 = ('az az 573, illetve 71 vers, amelyben csak ezek állnak, '
       'csoportosan kizárva szerepel.')
H37_HELYES = ('az az 571, illetve 71 vers, amelyben csak ezek állnak, '
              'csoportosan kizárva szerepel.')
I22 = ('de nem ugyanott: az Úr nevét hívó 1Kir 18:24-et is a hamis '
       'istenekhez sorolja, a motívum pedig a Baál nevével álló '
       '1Kir 18:25-26-ot ellenpontként benne tartja.')


class Pozitiv(unittest.TestCase):
    def test_h37_573(self):
        t = proza.talalatok('HAMART-001', 'egy\n' + H37 + '\nhárom')
        self.assertEqual([(o, n) for o, n, _ in t], [('PROZA-TENY', 2)])

    def test_h37_nbsp_es_szokoz(self):
        # NBSP, dupla szóköz, soft hyphen: a minta robusztus
        szoveg = 'az az 573,\u00a0illetve  71\u00a0vers, amelyben csak\u00a0ezek\u00a0állnak'
        self.assertEqual(len(proza.talalatok('HAMART-001', szoveg)), 1)
        szoveg = 'az az 57\u00ad3, illetve 71 vers, amelyben csak ezek állnak'
        self.assertEqual(len(proza.talalatok('HAMART-001', szoveg)), 1)

    def test_h37_nfd(self):
        import unicodedata
        szoveg = unicodedata.normalize('NFD', H37)
        self.assertEqual(len(proza.talalatok('HAMART-001', szoveg)), 1)

    def test_h37_masik_hibas_szam(self):
        # a számláló az adat-értékhez mér, nem a „573” betűalakhoz
        szoveg = 'az az 572, illetve 71 vers, amelyben csak ezek állnak'
        self.assertEqual(len(proza.talalatok('HAMART-001', szoveg)), 1)
        szoveg = 'az az 571, illetve 70 vers, amelyben csak ezek állnak'
        self.assertEqual(len(proza.talalatok('HAMART-001', szoveg)), 1)

    def test_h37_elavult_szam_mashol(self):
        szoveg = 'a csoportosan kizárt 573 vers közül az első'
        self.assertEqual(len(proza.talalatok('HAMART-001', szoveg)), 1)

    def test_ket_hibas_elofordulas_egy_sorban(self):
        # minden előfordulás számít: két hibás hely egy sorban = 2 találat
        szoveg = ('a csoportosan kizárt 573 vers közül az első; '
                  'és a másik 573 vers is kizárt')
        self.assertEqual(len(proza.talalatok('HAMART-001', szoveg)), 2)
        # a számpár és az elavult szám ugyanazon a helyen: 1 találat, de a
        # második, külön hely is külön számít
        szoveg = H37 + ' Máshol: 573 vers.'
        self.assertEqual(len(proza.talalatok('HAMART-001', szoveg)), 2)

    def test_i22(self):
        t = proza.talalatok('ISTENTISZT-001', 'x\n' + I22)
        self.assertEqual([(o, n) for o, n, _ in t], [('PROZA-TENY', 2)])

    def test_i22_nbsp_nfd(self):
        import unicodedata
        szoveg = I22.replace('1Kir 18:24', '1\u00a0Kir\u00a018:24')
        self.assertEqual(len(proza.talalatok('ISTENTISZT-001',
                                             unicodedata.normalize('NFD', szoveg))), 1)

    def test_i22_ragozott(self):
        szoveg = 'az Úr nevén hívó 1Kir 18:24 is a hamis istenekhez tartozik'
        # „nevén hívó”: a ragozott alak is tűrt
        self.assertEqual(len(proza.talalatok('ISTENTISZT-001', szoveg)), 1)


class Negativ(unittest.TestCase):
    def test_h37_helyes(self):
        self.assertEqual(proza.talalatok('HAMART-001', H37_HELYES), [])

    def test_h37_tablasor_571(self):
        self.assertEqual(proza.talalatok(
            'HAMART-001', '| 1Kir 1:52 | a csoportosan kizárt 571 vers közül az első |'), [])

    def test_h37_masik_szampar_nem_a_mondat(self):
        self.assertEqual(proza.talalatok(
            'HAMART-001', 'a 12, illetve 7 vers közül az első'), [])

    def test_h37_masik_lap(self):
        # a 573 szám-minta csak a HAMART-lapra vonatkozik
        self.assertEqual(proza.talalatok('TEREMT-001', H37), [])

    def test_i22_kormentes_emlites(self):
        szoveg = ('A Kármel-hegyi jelenet verseit (1Kir 18:24-26) egy másik jelentés '
                  'alá teszi: a név a hamis istenekről.')
        self.assertEqual(proza.talalatok('ISTENTISZT-001', szoveg), [])

    def test_i22_baal_resz(self):
        szoveg = ('a motívum a Baál nevével álló 1Kir 18:25-26-ot ellenpontként, '
                  'kimondott kivételként benne tartja; a hamis istenek jelentése külön áll.')
        self.assertEqual(proza.talalatok('ISTENTISZT-001', szoveg), [])

    def test_i22_helyes_mondat(self):
        # a helyes állítás: a 18:24 a „ti istenetek nevén” fordulat miatt áll a hamis-istenek alatt
        szoveg = ('A BDB az 1Kir 18:24-et a „ti istenetek nevén” fordulat miatt idézi '
                  'a hamis istenek jelentésénél; az Úr nevét hívó rész a vers másik fele.')
        self.assertEqual(proza.talalatok('ISTENTISZT-001', szoveg), [])

    def test_i22_mondathatar(self):
        szoveg = ('Az Úr nevét hívó 1Kir 18:24 a formula helye. A BDB a hamis '
                  'istenekről szól máshol.')
        self.assertEqual(proza.talalatok('ISTENTISZT-001', szoveg), [])

    def test_sorszam(self):
        t = proza.talalatok('HAMART-001', 'a\nb\n\n' + H37)
        self.assertEqual(t[0][1], 4)


class Adat(unittest.TestCase):
    def test_jeloltek_szamok(self):
        ut = os.path.join(GYOKER, 'adat', 'jeloltek.tsv')
        if not os.path.isfile(ut):
            self.skipTest('nincs adat/jeloltek.tsv')
        self.assertEqual(proza.adat_helyes_szamok(ut), proza.HELYES_BLOKKSZAM)


class ValodiLap(unittest.TestCase):
    def test_vizsgalista_megtalalt(self):
        if not os.path.isfile(os.path.join(KI14_LAP, 'lexikon', 'HAMART-001_TUDOMANYOS.md')):
            self.skipTest('a KI14-lap nincs a gépen')
        sorok = proza._ki15_sorok(KI15)
        self.assertEqual(len(sorok), 2)
        for ok, lap, lelet, sorszamok, _ in sorok:
            szoveg = proza._lap_olvas(KI14_LAP, lap)
            talalt = {n for _, n, _ in proza.talalatok(lap, szoveg)}
            for s in sorszamok:
                self.assertIn(s, talalt, '%s %s sor %d' % (lap, lelet, s))

    def test_nincs_tobb_talalat(self):
        # a 4 lapon pontosan a 2 ismert hiba (álpozitív nincs)
        if not os.path.isfile(os.path.join(KI14_LAP, 'lexikon', 'HAMART-001_TUDOMANYOS.md')):
            self.skipTest('a KI14-lap nincs a gépen')
        osszes = 0
        for lap in proza.ALAPLAPOK:
            sz = proza._lap_olvas(KI14_LAP, lap)
            if sz is not None:
                osszes += len(proza.talalatok(lap, sz))
        self.assertEqual(osszes, 2)


class OkKapcsolo(unittest.TestCase):
    """KI16.5 (a kapitány feltételei): az `--ok <ID>` csak szűr és összegez; az okonkénti összegek összege a modulösszeg;
    ismeretlen azonosítóra a hívás hibával (2) áll meg, nem 0-t ad."""

    @staticmethod
    def _fut(argv):
        import contextlib
        import io
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            rc = proza.main(argv)
        return rc, out.getvalue(), err.getvalue()

    def test_ismeretlen_ok_hiba(self):
        rc, out, err = self._fut(['--elonezet', KI14_LAP, '--ok', 'NEM-LETEZO-OK'])
        self.assertEqual(rc, 2)
        self.assertNotIn('OSSZES', out.replace('ÖSSZES', 'OSSZES'))
        self.assertIn('ismeretlen ok', err)

    def test_ok_es_proba_egyutt_tiltott(self):
        with self.assertRaises(SystemExit) as c:
            self._fut(['--elonezet', KI14_LAP, '--ok', 'proza.OK_IDK[0]', '--proba-ki15', KI15])
        self.assertEqual(c.exception.code, 2)

    def test_ok_szur_es_az_osszeg_az_oke(self):
        """Az `--ok` valóban szűr: az OSSZES az ok összege, nem a modulé (egy második ok felvételekor is), a záró sor egységes."""
        eredeti = proza.OK_IDK, proza.talalatok
        proza.OK_IDK = ('PROZA-TENY', 'MASIK-OK')
        proza.talalatok = lambda lap, sz: [('PROZA-TENY', 3, 'a'), ('MASIK-OK', 4, 'b'), ('MASIK-OK', 5, 'c')]
        try:
            with tempfile.TemporaryDirectory() as d:
                os.makedirs(os.path.join(d, 'lexikon'))
                for lap in proza.ALAPLAPOK:
                    with open(os.path.join(d, 'lexikon', '%s_TUDOMANYOS.md' % lap), 'w', encoding='utf-8') as f:
                        f.write('x\n')
                rc, o, _e = self._fut(['--elonezet', d, '--ok', 'MASIK-OK'])
                n = len(proza.ALAPLAPOK)
                self.assertEqual(rc, 0)
                self.assertEqual(o.splitlines()[-1], 'OSSZES\tMASIK-OK\t%d' % (2 * n))
                self.assertTrue(all(s.startswith('MASIK-OK\t') for s in o.splitlines()[:-1]))
                rc, o, _e = self._fut(['--elonezet', d])
                self.assertEqual(o.splitlines()[-1], 'OSSZES\t-\t%d' % (3 * n))
        finally:
            proza.OK_IDK, proza.talalatok = eredeti

    def test_modul_okai_ismertek(self):
        # minden modulbeli ok elfogadott (a lap hianyaban is a kapcsolo-ellenorzes elobb fut, nem 2-es "ismeretlen")
        for ok in proza.OK_IDK:
            rc, out, err = self._fut(['--elonezet', KI14_LAP, '--ok', ok])
            self.assertNotIn('ismeretlen ok', err, ok)

    @unittest.skipUnless(os.path.isfile(os.path.join(KI14_LAP, 'lexikon', 'HAMART-001_TUDOMANYOS.md')), 'a KI14-lap nincs a gépen (%s)' % KI14_LAP)
    def test_okonkenti_osszegek_osszege_a_modulosszeg(self):
        _rc, ki, _e = self._fut(['--elonezet', KI14_LAP])
        modulosszeg = [int(s.split('\t')[-1]) for s in ki.splitlines() if s.upper().startswith(('OSSZES', 'ÖSSZES'))][-1]
        egyes = 0
        for ok in proza.OK_IDK:
            rc, o, _e = self._fut(['--elonezet', KI14_LAP, '--ok', ok])
            self.assertEqual(rc, 0, ok)
            sorok = [s for s in o.splitlines() if s.strip()]
            ossz = sorok[-1].split('\t')
            self.assertEqual(ossz[1], ok)
            n = int(ossz[2])
            self.assertEqual(n, sum(int(s.split('\t')[2]) for s in sorok[:-1]), ok)
            self.assertTrue(all(s.split('\t')[0] == ok for s in sorok[:-1]), ok)
            egyes += n
        self.assertEqual(egyes, modulosszeg)
        self.assertEqual(modulosszeg, 2)


if __name__ == '__main__':
    unittest.main(verbosity=2)
