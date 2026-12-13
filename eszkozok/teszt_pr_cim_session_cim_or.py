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

    def test_heredoc_torzs_nem_parancs(self):
        p = "git commit -F - <<'EOF'\nF1: x\ngh pr create --fill\nEOF"
        self.assertIsNone(v(p, ERINTO))
        p2 = 'gh pr create --title "[ELLENŐRZŐ] x" --body "$(cat <<EOF\nszöveg\ngh pr create --fill\nEOF\n)"'
        self.assertIsNone(v(p2, ERINTO))

    def test_git_c_es_relativ_ut(self):
        k = []
        v('git -C ../masik status && gh pr create --fill', lambda wd: k.append(wd) or [], )
        self.assertTrue(k[0].replace('\\', '/').endswith('/masik') or k[0].endswith('masik'))
        k = []
        pr.vizsgal('cd rel/ut && gh pr create --fill', '/alap', fajlok_fn=lambda wd: k.append(wd) or [])
        self.assertTrue(k[0].replace('\\', '/').endswith('/alap/rel/ut'))

    def test_powershell_ut_es_here_string(self):
        k = []
        pr.vizsgal('cd C:\\Users\\x\\repo; gh pr create --fill', None, fajlok_fn=lambda wd: k.append(wd) or [], powershell=True)
        self.assertEqual(k[0].replace('\\', '/'), 'C:/Users/x/repo')
        p = "gh pr create --title '[ELLENŐRZŐ] x' --body @'\ngh pr create --fill\n'@"
        self.assertIsNone(pr.vizsgal(p, '.', fajlok_fn=ERINTO, powershell=True))

    def test_parancshelyettesites_es_body_file(self):
        self.assertIsNone(v('gh pr create --title "$(cat cim.txt)" -F body.md', ERINTO))
        self.assertIsNotNone(v('gh pr create --title "F1" -F body.md', ERINTO))

    def test_main_kimenet(self):
        import io
        import contextlib
        be = json.dumps({'tool_name': 'Bash', 'tool_input': {'command': 'gh pr create --fill'}}).encode()
        orig = pr.valtozott_fajlok
        pr.valtozott_fajlok = ERINTO
        pr.vizsgal.__defaults__ = (None, ERINTO, False)
        try:
            ki = io.StringIO()
            sys.stdin = type('S', (), {'buffer': io.BytesIO(be)})()
            with contextlib.redirect_stdout(ki):
                rc = pr.main(['x'])
        finally:
            pr.vizsgal.__defaults__ = (None, orig, False)
            sys.stdin = sys.__stdin__
        self.assertEqual(rc, 0)
        h = json.loads(ki.getvalue())['hookSpecificOutput']
        self.assertEqual(h['permissionDecision'], 'deny')
        self.assertIn('[ELLENŐRZŐ]', h['permissionDecisionReason'])


class SessionCim(unittest.TestCase):
    def be(self, eszkoz, mezok):
        return json.dumps({'tool_name': eszkoz, 'tool_input': mezok}).encode('utf-8')

    def test_jo(self):
        self.assertIsNone(ses.vizsgal('Orkesztrátor · indult 2026-12-13 14:05 (X után)'))
        self.assertIsNone(ses.vizsgal('F296 PR-kapu · indult 2026-12-13 14:05'))

    def test_integrator_kotojeles_atmegy(self):
        self.assertIsNone(ses.vizsgal('Integrátor-eszközök · indult 2026-12-13 14:05'))
        self.assertIsNotNone(ses.vizsgal('Integrátor indult 2026-12-13 14:05'))

    def test_main_kimenet(self):
        import io
        import contextlib
        be = self.be(ses.ESZKOZOK[0], {'title': 'Integrátor · x'})
        ki = io.StringIO()
        sys.stdin = type('S', (), {'buffer': io.BytesIO(be)})()
        try:
            with contextlib.redirect_stdout(ki):
                rc = ses.main(['x'])
        finally:
            sys.stdin = sys.__stdin__
        self.assertEqual(rc, 0)
        self.assertEqual(json.loads(ki.getvalue())['hookSpecificOutput']['permissionDecision'], 'deny')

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
