#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
teszt_ideiglenes_hely.py -- az `ideiglenes_hely.py` és a `push_elott.py` ideiglenes könyvtárainak tesztje (F241). A szabad hely, a
mappaméret, az óra és a folyamatlista injektált; a valódi lemezt nem tölti, a valódi `~/.pardes/tmp`-hez nem nyúl.

Futtatás: python eszkozok/teszt_ideiglenes_hely.py
"""

import os
import shutil
import subprocess
import sys
import tempfile
import time
import unittest
from unittest import mock

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ideiglenes_hely as IH  # noqa: E402
import push_elott as PE  # noqa: E402

REGEN = 13 * 3600


class Alap(unittest.TestCase):
    def setUp(self):
        self.gy = tempfile.mkdtemp(prefix='ideiglenes_hely_teszt_')
        self.addCleanup(shutil.rmtree, self.gy, ignore_errors=True)
        self.mappa = os.path.join(self.gy, 'kis')
        self.vissza = os.path.join(self.gy, 'nagy')
        os.makedirs(self.mappa)
        self.sorok = []

    def elem(self, nev, kor=0, fajl='a.txt', gyoker=None):
        d = os.path.join(gyoker or self.mappa, nev)
        os.makedirs(d)
        ut = os.path.join(d, fajl)
        with open(ut, 'w', encoding='utf-8') as f:
            f.write('x' * 10)
        t = time.time() - kor
        os.utime(ut, (t, t))
        os.utime(d, (t, t))
        return d

    def hely(self, szabad, meret, windows=True):
        return IH.kis_hely(self.mappa, self.vissza, lambda m: szabad, lambda: meret, windows, self.sorok.append)


class HelyTeszt(Alap):
    def test_hatarok(self):
        self.assertEqual(self.hely(8 * IH.GB, 4 * IH.GB), self.mappa)
        self.assertEqual(self.sorok, [])

    def test_keves_szabad_hely(self):
        self.assertEqual(self.hely(8 * IH.GB - 1, 0), self.vissza)
        self.assertEqual(len(self.sorok), 1)
        self.assertIn('szabad helye', self.sorok[0])
        self.assertTrue(os.path.isdir(self.vissza))

    def test_nagy_mappa(self):
        self.assertEqual(self.hely(20 * IH.GB, 4 * IH.GB + 1), self.vissza)
        self.assertEqual(len(self.sorok), 1)
        self.assertIn('mappák mérete', self.sorok[0])

    def test_nem_windows_alapertelmezes(self):
        self.assertIsNone(self.hely(0, 99 * IH.GB, windows=False))
        self.assertEqual(self.sorok, [])

    def test_visszaeses_sem_irhato(self):
        with open(self.vissza, 'w', encoding='utf-8') as f:
            f.write('nem könyvtár')
        self.assertIsNone(self.hely(0, 0))
        self.assertEqual(len(self.sorok), 1)

    def test_meret_gyorsitotar(self):
        self.elem('tmp1')
        self.assertEqual(IH.felmer_tarazva(self.mappa, most=1000), {'tmp1': 10})
        self.elem('tmp2')
        self.assertEqual(IH.felmer_tarazva(self.mappa, most=1000 + IH.GYORSITOTAR_MP - 1), {'tmp1': 10})
        self.assertEqual(IH.felmer_tarazva(self.mappa, most=1000 + IH.GYORSITOTAR_MP), {'tmp1': 10, 'tmp2': 10})


class NagyElemTeszt(Alap):
    def test_nagy_elem(self):
        self.assertEqual(IH.nagy_elemek({'a': IH.NAGY_ELEM, 'b': IH.NAGY_ELEM + 1, 'c': 2 * IH.GB}),
                         [('c', 2 * IH.GB), ('b', IH.NAGY_ELEM + 1)])

    @unittest.skipUnless(os.name == 'nt', 'csak Windowson')
    def test_push_elott_sajat_es_mas(self):
        sajat = self.elem('push_elott_1_abcdefgh')
        self.elem('tmpklon')
        with mock.patch.object(IH, 'NAGY_ELEM', 5), mock.patch.object(IH.nagy_elemek, '__defaults__', (5,)):
            s, m = PE.nagy_ideiglenes(sajat, [self.mappa])
        self.assertEqual((len(s), len(m)), (1, 1))
        self.assertIn('push_elott_1_abcdefgh', s[0])
        self.assertIn('tmpklon', m[0])
        self.assertEqual(PE.nagy_ideiglenes(sajat, [self.mappa]), ([], []))


class TakaritTeszt(Alap):
    def takarit(self, el=False, futok='', halott=(), **kw):
        return IH.takarit(self.mappa, halott_fn=lambda a: a in halott, pid_el=lambda p: el, parancssor_fn=lambda: futok, windows=True, kiir=self.sorok.append, **kw)

    def test_csak_regi_es_felismert(self):
        self.elem('tmpregi', REGEN)
        self.elem('push_elott_77_abcdefgh', REGEN)
        self.elem('tmpuj')
        self.elem('masvalami', REGEN)
        self.assertEqual(self.takarit(), ['push_elott_77_abcdefgh', 'tmpregi'])
        self.assertEqual(sorted(os.listdir(self.mappa)), ['masvalami', 'tmpuj'])
        self.assertIn('2 elem törölve', self.sorok[-1])

    def test_friss_fajl_a_regi_konyvtarban(self):
        d = self.elem('tmpregi', REGEN)
        os.makedirs(os.path.join(d, 'al'))
        with open(os.path.join(d, 'al', 'friss'), 'w', encoding='utf-8') as f:
            f.write('x')
        t = time.time() - REGEN
        os.utime(d, (t, t))
        self.assertEqual(self.takarit(), [])

    def test_elo_folyamat_marad(self):
        self.elem('push_elott_77_abcdefgh', REGEN)
        self.elem('tmpregi', REGEN)
        self.assertEqual(self.takarit(el=True, futok='python c:\\x\\tmpregi\\a.py'), [])
        self.assertEqual(len(os.listdir(self.mappa)), 2)

    def test_olvashatatlan_folyamatlista_nem_torol(self):
        self.elem('tmpregi', REGEN)
        self.assertEqual(self.takarit(futok=None), [])
        self.assertEqual(os.listdir(self.mappa), ['tmpregi'])

    def test_szaraz_es_nem_windows(self):
        self.elem('tmpregi', REGEN)
        self.assertEqual(self.takarit(szaraz=True), ['tmpregi'])
        self.assertEqual(IH.takarit(self.mappa, windows=False), [])
        self.assertEqual(os.listdir(self.mappa), ['tmpregi'])

    def test_csak_olvashato_fajl(self):
        d = self.elem('tmpregi', REGEN)
        os.chmod(os.path.join(d, 'a.txt'), 0o444)
        self.assertEqual(self.takarit(), ['tmpregi'])
        self.assertEqual(os.listdir(self.mappa), [])

    def _hivatkozas(self, cel, ut):
        if os.name == 'nt':
            subprocess.run(['cmd', '/c', 'mklink', '/J', ut, cel], check=True, capture_output=True)
        else:
            os.symlink(cel, ut)

    def test_hivatkozast_nem_kovet(self):
        cel = self.elem('cel', REGEN, gyoker=self.gy)
        d = self.elem('tmpregi', REGEN)
        self._hivatkozas(cel, os.path.join(d, 'link'))
        self._hivatkozas(cel, os.path.join(self.mappa, 'tmplink'))
        t = time.time() + REGEN   # a hivatkozások most készültek: az órát toljuk előre
        self.assertEqual(self.takarit(most=t), ['tmpregi'])
        self.assertEqual(os.listdir(cel), ['a.txt'])
        self.assertEqual(os.listdir(self.mappa), ['tmplink'])
        self.assertEqual(IH.elem_adat(os.path.join(self.mappa, 'tmplink'))[0], 0)

    A, B = 'aaaaaaaa-1111-2222-3333-444444444444', 'bbbbbbbb-1111-2222-3333-444444444444'

    def test_claude_tmp_csak_a_halott_session(self):
        for rel in ('claude/proj/' + self.A, 'claude/proj/' + self.B, 'claude/s/123'):
            self.elem(rel, REGEN)
        halott = os.path.join('claude', 'proj', self.A)
        self.assertEqual(self.takarit(halott=(self.A, '123')), [halott])
        self.assertFalse(os.path.exists(os.path.join(self.mappa, halott)))
        self.assertTrue(os.path.isdir(os.path.join(self.mappa, 'claude', 'proj', self.B)))
        self.assertTrue(os.path.isdir(os.path.join(self.mappa, 'claude', 's', '123')))
        self.assertIn('2 régi elem marad', self.sorok[0])
        self.assertIn(self.B, self.sorok[0])

    def test_claude_tmp_friss_vagy_futo_marad(self):
        self.elem('claude/proj/' + self.A)
        self.elem('claude/proj/' + self.B, REGEN)
        self.assertEqual(self.takarit(halott=(self.A, self.B), futok='bash ' + self.B), [])

    def test_session_halott(self):
        adat = os.path.join(self.gy, 'claude-adat')
        self.assertFalse(IH.session_halott(self.A, adat))   # nincs nyilvántartás: nem dönthető el
        os.makedirs(os.path.join(adat, 'projects', 'p'))
        os.makedirs(os.path.join(adat, 'sessions'))
        self.assertTrue(IH.session_halott(self.A, adat, lambda p: True))
        jegy = os.path.join(adat, 'sessions', '7.json')
        with open(jegy, 'w', encoding='utf-8') as f:
            f.write('{"sessionId": "%s", "pid": 7}' % self.A)
        self.assertFalse(IH.session_halott(self.A, adat, lambda p: p == 7))
        self.assertTrue(IH.session_halott(self.A, adat, lambda p: False))
        with open(os.path.join(adat, 'projects', 'p', self.A + '.jsonl'), 'w', encoding='utf-8') as f:
            f.write('')
        self.assertFalse(IH.session_halott(self.A, adat, lambda p: False))   # van átirata: folytatható
        with open(jegy, 'w', encoding='utf-8') as f:
            f.write('{')
        self.assertFalse(IH.session_halott(self.B, adat, lambda p: False))   # olvashatatlan jegy

    @unittest.skipUnless(os.name == 'nt', 'a nyitott fájl csak Windowson véd')
    def test_nyitott_fajl_marad(self):
        d = self.elem('tmpregi', REGEN)
        with open(os.path.join(d, 'a.txt'), encoding='utf-8'):
            self.assertEqual(self.takarit(), [])
        self.assertEqual(os.listdir(self.mappa), ['tmpregi'])


class PushElottTeszt(Alap):
    def test_ideiglenes_konyvtar_neve_a_takaritonak(self):
        with mock.patch.object(IH, 'kis_hely', lambda: self.mappa):
            d = PE.ideiglenes_konyvtar()
        self.assertEqual(os.path.dirname(d), self.mappa)
        self.assertEqual(int(IH.PID_NEV.match(os.path.basename(d)).group(1)), os.getpid())


if __name__ == '__main__':
    unittest.main()
