#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""A takaritas_felmeres.py besorolásának tesztje, kitalált gépekkel és sessionökkel (git, ssh, gh nélkül)."""
import contextlib
import io
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import takaritas_felmeres as tf

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

HOME = '/home/x'


def wt(ut, **kw):
    w = {'ut': ut, 'fo': False, 'zarolt': False, 'hianyzik': False, 'ag': 'claude/a', 'os': True, 'piszkos': 0,
         'kor': 100, 'ignoralt': 0, 'folyamat': False}
    w.update(kw)
    return w


def session(sid, cwd, **kw):
    s = {'sessionId': 'local_' + sid, 'title': 'Gazda', 'cwd': cwd, 'state': 'idle', 'group': None, 'pinned': False}
    s.update(kw)
    return s


def futtat(worktreek, sessionok=(), prek=(), nev='vps'):
    gep = {'nev': nev, 'home': HOME, 'worktree': list(worktreek)}
    return tf.besorol([gep], list(sessionok), dict.fromkeys(prek, 1), {'local_hivo'}, letezik=lambda p: False)


class Worktree(unittest.TestCase):
    def torlendo(self, **kw):
        ut = kw.pop('ut', HOME + '/wt-a')
        return bool(futtat([wt(ut, **kw)])['torlendo'])

    def test_beolvadt_tiszta_torlendo(self):
        self.assertTrue(self.torlendo())

    def test_vedo_okok(self):
        for kw in ({'os': False}, {'piszkos': 1}, {'kor': 11}, {'ag': None, 'kor': 47}, {'zarolt': True},
                   {'hianyzik': True}, {'fo': True}, {'folyamat': True}):
            self.assertFalse(self.torlendo(**kw), kw)

    def test_nyitott_pr(self):
        self.assertFalse(futtat([wt(HOME + '/wt-a')], prek=['claude/a'])['torlendo'])

    def test_pardes_harom_napnal_regebbi(self):
        ut = HOME + '/.pardes/f75-x'
        self.assertTrue(self.torlendo(ut=ut, kor=73))
        self.assertFalse(self.torlendo(ut=ut, kor=72))
        self.assertFalse(self.torlendo(ut=ut, kor=200, ignoralt=1))
        self.assertFalse(self.torlendo(ut=ut, kor=200, folyamat=True))

    def test_mas_hely_a_vpsen_erintetlen(self):
        self.assertFalse(self.torlendo(ut=HOME + '/egyeb/wt'))


class Session(unittest.TestCase):
    UT = 'D:\\Claude\\Bible-Study\\a'

    def eredmeny(self, *sessionok, **kw):
        return futtat([wt('D:/Claude/Bible-Study/a', **kw)], sessionok, nev='helyi')

    def test_lezart_pr_archivalando_a_worktree_sessionnel(self):
        e = self.eredmeny(session('aaaaaaaa', self.UT, prState='MERGED'))
        self.assertEqual(len(e['archivalando']), 1)
        self.assertEqual(len(e['sessionnel']), 1)
        self.assertFalse(e['torlendo'])

    def test_vedett_session_megtartja_a_worktreet(self):
        for kw in ({'pinned': True}, {'state': 'working'}, {'title': 'Kapitány · x'}, {'prState': 'OPEN'},
                   {'prState': 'MERGED', 'prLinkedByClaude': True}, {'group': {'name': 'Útravaló'}}):
            e = self.eredmeny(session('aaaaaaaa', self.UT, **kw), session('bbbbbbbb', self.UT, prState='MERGED'))
            self.assertFalse(e['archivalando'], kw)
            self.assertFalse(e['torlendo'] or e['sessionnel'], kw)

    def test_hivo_vedett(self):
        self.assertFalse(self.eredmeny(session('hivo', self.UT, prState='MERGED'))['archivalando'])

    def test_csere_par_erintetlen(self):
        e = self.eredmeny(session('aaaaaaaa', self.UT), session('bbbbbbbb', self.UT, title='Gazda (local_aaaaaaaa után)'))
        self.assertFalse(e['archivalando'])


class Vegrehajtas(unittest.TestCase):
    def test_csak_a_jovahagyott_es_most_is_torlendo_megy(self):
        hivasok = []

        def hamis_git(ut, *args):
            hivasok.append(args)
            return type('R', (), {'returncode': 0, 'stderr': ''})()

        e = futtat([wt('D:/x/jovahagyott'), wt('D:/x/uj'), wt('D:/x/kozben-piszkos', piszkos=1)], nev='helyi')
        jovahagyott = {'worktree': [['helyi', 'D:/x/jovahagyott'], ['helyi', 'D:/x/kozben-piszkos']], 'session': []}
        eredeti = tf.git
        tf.git = hamis_git
        try:
            with tempfile.TemporaryDirectory() as d, contextlib.redirect_stdout(io.StringIO()):
                tf.vegrehajt(e, jovahagyott, '.', os.path.join(d, 'l.md'))
        finally:
            tf.git = eredeti
        self.assertEqual(hivasok, [('worktree', 'remove', 'D:/x/jovahagyott')])


if __name__ == '__main__':
    unittest.main()
