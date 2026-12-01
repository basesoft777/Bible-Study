#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
teszt_dontes_figyelo.py -- F252: a döntésfájl-jelző hook (`dontes_figyelo.py`) és az általános indító (`hook_indito.py`) tesztje.

Futtatás: python eszkozok/teszt_dontes_figyelo.py
"""
import json
import os
import subprocess
import sys
import tempfile
import unittest

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ITT)
import dontes_figyelo as df  # noqa: E402


def git_mappa(d, ag, worktree=False):
    """Ál-git munkakönyvtár: `.git` könyvtár, vagy worktree-fájl (`gitdir: …`) a HEAD-del."""
    wt = os.path.join(d, 'wt')
    os.makedirs(os.path.join(wt, 'al'), exist_ok=True)
    if worktree:
        gd = os.path.join(d, 'gitdir')
        os.makedirs(gd, exist_ok=True)
        with open(os.path.join(wt, '.git'), 'w', encoding='utf-8') as f:
            f.write('gitdir: %s\n' % gd)
    else:
        gd = os.path.join(wt, '.git')
        os.makedirs(gd, exist_ok=True)
    with open(os.path.join(gd, 'HEAD'), 'w', encoding='utf-8') as f:
        f.write('ref: refs/heads/%s\n' % ag)
    return wt


class DontesFigyeloTeszt(unittest.TestCase):
    def setUp(self):
        self.td = tempfile.TemporaryDirectory()
        self.d = self.td.name
        self.sid = 'teszt-df-%d-%s' % (os.getpid(), self.id().rsplit('.', 1)[-1])
        self.dontes = os.path.join(self.d, 'jegyzet', 'INTEGRATOR_DONTESEK_218c.md')
        os.makedirs(os.path.dirname(self.dontes))
        with open(self.dontes, 'w', encoding='utf-8') as f:
            f.write('# döntések\n')

    def tearDown(self):
        try:
            os.remove(df.allapot_fajl(self.sid))
        except OSError:
            pass
        self.td.cleanup()

    def _bem(self, cwd):
        return {'session_id': self.sid, 'cwd': cwd, 'hook_event_name': 'PostToolUse'}

    def _hozzair(self, szoveg='\n## új döntés\n'):
        with open(self.dontes, 'a', encoding='utf-8') as f:
            f.write(szoveg)

    def test_agnev_konyvtarbol_es_worktree_fajlbol(self):
        self.assertEqual(df.agnev(os.path.join(git_mappa(self.d, 'claude/218c-gazda13'), 'al')), 'claude/218c-gazda13')
        with tempfile.TemporaryDirectory() as d2:
            self.assertEqual(df.agnev(git_mappa(d2, 'claude/x', worktree=True)), 'claude/x')

    def test_elso_hivas_csak_megjegyzi_novekedesre_egy_sor(self):
        cwd = git_mappa(self.d, 'claude/218c-gazda13')
        bej = [{'minta': os.path.join(self.d, 'jegyzet', 'INTEGRATOR_DONTESEK_218c.md'), 'ag': '218c'}]
        self.assertIsNone(df.futtat(self._bem(cwd), bej))          # első hívás: nem szól
        self.assertIsNone(df.futtat(self._bem(cwd), bej))          # nem változott
        self._hozzair()
        ki = json.loads(df.futtat(self._bem(cwd), bej))['hookSpecificOutput']
        self.assertEqual(ki['hookEventName'], 'PostToolUse')
        self.assertIn('ÚJ INTEGRÁTORI DÖNTÉS', ki['additionalContext'])
        self.assertIn(os.path.abspath(self.dontes), ki['additionalContext'])
        self.assertNotIn('új döntés', ki['additionalContext'])   # a tartalmat nem adja be, csak az utat
        self.assertIsNone(df.futtat(self._bem(cwd), bej))          # egyszer szól

    def test_mas_ag_nem_kap_jelzest(self):
        cwd = git_mappa(self.d, 'claude/f251-tesztsor-kapu')
        bej = [{'minta': self.dontes, 'ag': '218c'}]
        self.assertIsNone(df.futtat(self._bem(cwd), bej))
        self._hozzair()
        self.assertIsNone(df.futtat(self._bem(cwd), bej))

    def test_glob_es_agbol_kepzett_minta(self):
        cwd = git_mappa(self.d, 'claude/218c')
        sajat = os.path.join(self.d, 'jegyzet', 'DONTES_claude_218c.md')
        with open(sajat, 'w', encoding='utf-8') as f:
            f.write('x')
        bej = [{'minta': os.path.join(self.d, '*', 'DONTES_{ag}.md')}]
        self.assertEqual(df.figyelt_fajlok(bej, 'claude/218c'), [os.path.abspath(sajat)])
        self.assertEqual(df.figyelt_fajlok(bej, None), [])
        self.assertIsNone(df.futtat(self._bem(cwd), bej))
        with open(sajat, 'a', encoding='utf-8') as f:
            f.write('y')
        self.assertIn('DONTES_claude_218c.md', df.futtat(self._bem(cwd), bej))

    def test_beallitas_nelkul_es_hibas_beallitasnal_csendes(self):
        self.assertEqual(df.beallitas_olvas(os.path.join(self.d, 'nincs.json')), [])
        rossz = os.path.join(self.d, 'rossz.json')
        with open(rossz, 'w', encoding='utf-8') as f:
            f.write('{nem json')
        self.assertEqual(df.beallitas_olvas(rossz), [])
        self.assertIsNone(df.futtat(self._bem(self.d), []))
        self.assertEqual(df.figyelt_fajlok([{'minta': self.dontes, 'ag': '('}], 'x'), [])   # hibás regex: kihagyva

    def test_szkript_hibanal_is_0(self):
        env = dict(os.environ, **{df.BEALLITAS_VALTOZO: os.path.join(self.d, 'nincs.json')})
        for bemenet in (b'nem json', b'[]', b'{}'):
            r = subprocess.run([sys.executable, os.path.join(ITT, 'dontes_figyelo.py')], input=bemenet, capture_output=True, env=env)
            self.assertEqual(r.returncode, 0)
            self.assertEqual(r.stdout, b'')

    def test_indito_engedett_szkriptet_keres_es_tovabbad(self):
        cwd = git_mappa(self.d, 'claude/218c')
        beall = os.path.join(self.d, 'beall.json')
        with open(beall, 'w', encoding='utf-8') as f:
            json.dump({'figyelt': [{'minta': self.dontes}]}, f)
        env = dict(os.environ, **{df.BEALLITAS_VALTOZO: beall})
        repo = os.path.dirname(ITT)
        bem = json.dumps({'session_id': self.sid, 'cwd': os.path.join(repo, 'eszkozok')}).encode('utf-8')
        indito = os.path.join(ITT, 'hook_indito.py')
        r1 = subprocess.run([sys.executable, indito, 'dontes_figyelo.py'], input=bem, capture_output=True, env=env)
        self._hozzair()
        r2 = subprocess.run([sys.executable, indito, 'dontes_figyelo.py'], input=bem, capture_output=True, env=env)
        self.assertEqual((r1.returncode, r1.stdout), (0, b''))
        self.assertIn('ÚJ INTEGRÁTORI DÖNTÉS', r2.stdout.decode('utf-8'))
        r3 = subprocess.run([sys.executable, indito, 'rm.py'], input=bem, capture_output=True, env=env)
        self.assertEqual((r3.returncode, r3.stdout), (0, b''))   # nem engedett szkript: semmi
        self.assertTrue(cwd)


if __name__ == '__main__':
    unittest.main()
