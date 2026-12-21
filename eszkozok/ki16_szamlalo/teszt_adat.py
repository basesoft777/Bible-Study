#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
teszt_adat.py -- a KI16.2 `adat.py` tesztje (python eszkozok/ki16_szamlalo/teszt_adat.py).

(a) pozitiv: az ok minden vizsgalista-idezete egy rovid szintetikus lapszovegben talalat;
(b) negativ: okonkent legalabb egy jo (nem hibas) mondat NEM talalat;
(c) a valodi KI14-lapon a vizsgalista minden sora MEGTALALT (a lap hianyaban: skip).
"""
import contextlib
import io
import os
import sys
import tempfile
import unicodedata
import unittest

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import adat  # noqa: E402

VIZSGALISTA = os.path.join(adat.REPO, 'naplok', 'KI16_meres', 'ki15_leletek.tsv')
ELONEZET = os.environ.get('KI16_ELONEZET', 'D:/Claude/scratch-ki14/lap')


def nfc(s):
    return unicodedata.normalize('NFC', s)


def okok(szoveg, ok=None):
    return [t for t in adat.talalatok('X-001', nfc(szoveg)) if ok is None or t[0] == ok]


def sorok(ok):
    return [x for x in adat.vizsgalista(VIZSGALISTA) if x[0] == ok]


# a vizsgalista idezetebol a szintetikus lapsor (a K-INDOK es a USZ-ONOMA sora a mondat kornyezetet is kivanja)
def szintetikus(ok, lelet, idezet):
    if ok == 'K-INDOK':
        ref = {'H5': '1Kir 14:15-16', 'I6': '1Móz 41:52'}[lelet]
        return '| %s | (r) | A föld elvesztése: Izrael kigyomlálása: %s: egy királyi ház. (s) (b) |' % (ref, idezet)
    if ok == 'USZ-ONOMA' and lelet == 'I20':
        return 'A שֵׁם (sém) a motívum 16 ószövetségi versében áll; %s. A görög fordításban 16 vers.' % idezet
    if ok == 'USZ-ONOMA' and lelet == 'I21':
        return ('- **hív** (18) — hívni: 1Móz 4:26, ApCsel 2:21, Róm 10:13\n'
                '- %s — nevét, nevén: 1Móz 4:26, Sof 3:9\n' % idezet)
    if ok == 'USZ-ONOMA':
        return '| ἐπικαλέω | x · 4/4 | %s | 1Móz 4:26 |' % idezet
    return '  > föld mint anyag %s 1Móz 2:7; így az állatok' % idezet


class PozitivTeszt(unittest.TestCase):
    def test_vizsgalista_idezetek(self):
        for ok in adat.OK_IDK:
            sz = sorok(ok)
            self.assertTrue(sz, 'a vizsgalistan nincs %s sor' % ok)
            for _, lap, lelet, _sorok, idezet in sz:
                with self.subTest(ok=ok, lelet=lelet):
                    sor = szintetikus(ok, lelet, idezet)
                    tal = okok(sor, ok)
                    self.assertTrue(tal, '%s %s: nem talalat: %s' % (ok, lelet, sor))

    def test_usz_masik_mondat(self):
        self.assertTrue(okok('A fordulat táblája: csak a fordulat szavait érintő eltérések szerepelnek.', 'USZ-ONOMA'))


class NegativTeszt(unittest.TestCase):
    def test_kindok_jo_sor(self):
        # az 1Kir 13:34 sorban ugyanez a mondat IGAZ; a 41:52-tol kulonbozo csoporttag sora sem hiba
        self.assertFalse(okok('| 1Kir 13:34 | (r) | Jeroboám háza: a „föld színéről” fordulat itt a szövetségi rendben áll: x. (s) (b) |',
                              'K-INDOK'))
        self.assertFalse(okok('| 2Móz 31:2 | (b) | x: a קָרָא (kárá) és a שֵׁם (sém) egy versben áll, de nem egy szerkezetben: y |',
                              'K-INDOK'))
        self.assertFalse(okok('| 1Kir 14:15-16 | (r) | Izrael kigyomlálása a jó földről: a vers a szövetségi átokról szól. |',
                              'K-INDOK'))

    def test_thayer_jo(self):
        self.assertFalse(okok('κατάρας, ἡ; szemben εὐλογία szóval; γῆ κατάρας ἐγγύς, az átokhoz közel, Zsid 6:8.', 'THAYER-OCR'))

    def test_l11_jo(self):
        # helyes sorrend; a kulcs reszekent szereplo hosszabb szo; egy szavas rovidites
        self.assertFalse(okok('  > 1Móz 2:7 (עָפָר מִן־הָא׳); רֶמֶס הָא׳ 1Móz 1:25', 'L11-SORREND'))
        self.assertFalse(okok('  > szavakról, ישמח לב ומתק רעהו Péld 27:9; ׳א', 'L11-SORREND'))
        self.assertFalse(okok('  > a vers: שמן וקטרת ישמח לב Péld 27:9', 'L11-SORREND'))

    def test_l12_jo(self):
        self.assertFalse(okok('  > — személyekről, רע אִישׁ‎ 1Sám 30:22; וְקָרָאת; אַזְכִּיר; בְּאָזְנֵי; זֶה שְׁמִי', 'L12-BETUCSERE'))

    def test_vershiv_jo(self):
        self.assertFalse(okok('<li>5Móz 4:28: <em>És szolgáltok ott emberi kéz által csinált isteneknek</em></li>', 'BDB-VERSHIV'))
        self.assertFalse(okok('declar. = romlottan cselekedni, Ézs 1:4; 5Móz 4:25 (+ a cselekedet igéje), 2Krón 27:2', 'BDB-VERSHIV'))
        self.assertFalse(okok('Jákob imája: 1Móz 32:8 és 1Móz 32:9 (héber számozás: 32:10)', 'BDB-VERSHIV'))

    def test_usz_jo(self):
        # a HAMART-lap mondata egy MASIK szora igaz; a szukitett sablon; UJSZ-i igehellyel ellatott `név` sor
        self.assertFalse(okok('A חַטָּאת (chattát) a motívum 2 ószövetségi versében áll; a szónak a motívumban nincs '
                              'újszövetségi párja, ezért egyezés nem várható.', 'USZ-ONOMA'))
        self.assertFalse(okok('| ἐπικαλέω | x | nincs az itt vizsgált szót érintő változat | 1Móz 4:26 |', 'USZ-ONOMA'))
        self.assertFalse(okok('- **hív** (18) — hívni: 1Móz 4:26, ApCsel 2:21\n- **név** (20) — nevét: 1Móz 4:26, Róm 10:13\n',
                              'USZ-ONOMA'))
        self.assertFalse(okok('- **hív** (2) — hívni: 1Móz 4:26, Sof 3:9\n- **név** (2) — nevét: 1Móz 4:26, Sof 3:9\n',
                              'USZ-ONOMA'))


class TisztasagTeszt(unittest.TestCase):
    def test_cwd_fuggetlen(self):
        regi = os.getcwd()
        d = tempfile.mkdtemp()
        try:
            os.chdir(d)
            self.assertTrue(okok('  > רע אושׁ‎ 1Sám 30:22', 'L12-BETUCSERE'))
        finally:
            os.chdir(regi)
            os.rmdir(d)

    def test_sorszam_es_interfesz(self):
        t = adat.talalatok('X', 'jó sor\n  > רע אושׁ‎ 1Sám 30:22\n')
        self.assertEqual([x[1] for x in t if x[0] == 'L12-BETUCSERE'], [2])
        self.assertTrue(all(isinstance(x, tuple) and len(x) == 3 for x in t))
        self.assertTrue(set(x[0] for x in t) <= set(adat.OK_IDK))


@unittest.skipUnless(os.path.isfile(os.path.join(ELONEZET, 'lexikon', 'HAMART-001_TUDOMANYOS.md')),
                     'a KI14-lap nincs a gepen (%s)' % ELONEZET)
class ValodiLapTeszt(unittest.TestCase):
    def test_vizsgalista_minden_sora_megtalalt(self):
        tal = {}
        for lap in adat.LAPOK:
            sz = adat._lap_szoveg(ELONEZET, lap)
            if sz is not None:
                tal[lap] = adat.talalatok(lap, sz)
        ered, mind = adat.proba(adat.vizsgalista(VIZSGALISTA), tal)
        self.assertTrue(ered)
        rossz = [e for e in ered if e[4] != 'MEGTALÁLT']
        self.assertEqual(rossz, [])
        self.assertTrue(mind)

    def test_cli_kilepesi_kod(self):
        with contextlib.redirect_stdout(io.StringIO()):
            rc = adat.main(['--elonezet', ELONEZET, '--proba-ki15', VIZSGALISTA])
        self.assertEqual(rc, 0)


if __name__ == '__main__':
    unittest.main(verbosity=1)
