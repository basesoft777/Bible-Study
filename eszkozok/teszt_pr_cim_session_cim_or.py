#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""teszt_pr_cim_session_cim_or.py -- a pr_cim_or.py és a session_cim_or.py egységtesztje (F296). Futtatás: python eszkozok/teszt_pr_cim_session_cim_or.py"""
import json
import os
import sys
import unittest

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pr_cim_or as pr  # noqa: E402
import session_cim_or as ses  # noqa: E402

ERINTO = lambda wd: ['eszkozok/ellenorzes/szabalyok.py', 'MUNKAMENET.md']  # noqa: E731
NEM_ERINTO = lambda wd: ['MUNKAMENET.md', 'eszkozok/push_elott.py']  # noqa: E731


def v(parancs, fn):
    return pr.vizsgal(parancs, '.', fajlok_fn=fn)


class PrCim(unittest.TestCase):
    def test_jo_cim_atmegy(self):
        self.assertIsNone(v('gh pr create --title "[ELLENŐRZŐ] F1: x" --body y', ERINTO))
        self.assertIsNone(v("gh pr create -t '[ELLENŐRZŐ] x'", ERINTO))
        self.assertIsNone(v('gh pr edit 5 --title="[ELLENŐRZŐ] x"', ERINTO))

    def test_rossz_cim_bukik(self):
        self.assertIn('[ELLENŐRZŐ]', v('gh pr create --title "F1: x" --body y', ERINTO))
        self.assertIsNotNone(v('cd /d/x && gh pr create -t "F1"', ERINTO))
        self.assertIsNotNone(v('gh pr edit 5 --title "F1"', ERINTO))

    def test_fill_bukik(self):
        self.assertIsNotNone(v('gh pr create --fill', ERINTO))
        self.assertIsNotNone(v('gh pr create', ERINTO))

    def test_nem_erinto_diff_atmegy(self):
        self.assertIsNone(v('gh pr create --title "F1: x"', NEM_ERINTO))
        self.assertIsNone(v('gh pr create --fill', NEM_ERINTO))

    def test_edit_cim_nelkul_atmegy(self):
        self.assertIsNone(v('gh pr edit 5 --body x', ERINTO))

    def test_nem_gh_es_hiba_atmegy(self):
        bemenet = json.dumps({'tool_name': 'Bash', 'tool_input': {'command': 'git status'}}).encode()
        self.assertIsNone(pr.feldolgoz(bemenet))
        self.assertIsNone(pr.feldolgoz(b'nem json'))
        self.assertIsNone(v('gh pr create --fill', lambda wd: None))

    def test_cd_es_c_munkakonyvtar(self):
        k = []
        v('cd /tmp/x && gh pr create --fill', lambda wd: k.append(wd) or [])
        self.assertTrue(k[0].replace('\\', '/').endswith('/tmp/x') or k[0].endswith('tmp/x'))


class SessionCim(unittest.TestCase):
    def be(self, eszkoz, mezok):
        return json.dumps({'tool_name': eszkoz, 'tool_input': mezok}).encode('utf-8')

    def test_jo(self):
        self.assertIsNone(ses.vizsgal('Orkesztrátor · indult 2026-12-13 14:05 (X után)'))
        self.assertIsNone(ses.vizsgal('F296 PR-kapu · indult 2026-12-13 14:05'))

    def test_hianyzo_ido(self):
        self.assertIn('időpont', ses.vizsgal('Orkesztrátor · valami'))

    def test_integrator(self):
        self.assertIn('Orkesztrátor', ses.vizsgal('Integrátor · indult 2026-12-13 14:05'))

    def test_hook_bemenet(self):
        for e in ses.ESZKOZOK:
            self.assertIsNotNone(ses.feldolgoz(self.be(e, {'title': 'x'})))
            self.assertIsNone(ses.feldolgoz(self.be(e, {'prompt': 'x'})))
        self.assertIsNone(ses.feldolgoz(self.be('Bash', {'title': 'x'})))


if __name__ == '__main__':
    unittest.main()
