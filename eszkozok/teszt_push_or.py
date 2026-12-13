#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""teszt_push_or.py -- a push_or.py egységtesztje. Futtatás: python eszkozok/teszt_push_or.py"""
import json
import os
import sys
import unittest

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import push_or as po  # noqa: E402

SAJAT = lambda wd: 'claude/saját-ág'  # noqa: E731
MAIN = lambda wd: 'main'  # noqa: E731


def v(parancs, fn=SAJAT, ps=False):
    return po.vizsgal(parancs, '.', ag_fn=fn, powershell=ps)


class Push(unittest.TestCase):
    def test_main_bukik(self):
        for p in ('git push origin main', 'git push origin master', 'git push origin HEAD:main', 'git push origin +main',
                  'git push origin HEAD:refs/heads/main', 'git push origin claude/x:main'):
            self.assertIsNotNone(v(p), p)

    def test_tomeges_bukik(self):
        for p in ('git push --all', 'git push origin --mirror', 'git push origin --all', 'git push --tags'):
            self.assertIsNotNone(v(p), p)

    def test_idegen_ag_bukik(self):
        self.assertIsNotNone(v('git push origin feature/x'))
        self.assertIsNotNone(v('git push -u origin HEAD:release'))

    def test_sajat_ag_atmegy(self):
        self.assertIsNone(v('git push origin claude/push-sajat-ag'))
        self.assertIsNone(v('git push -u origin claude/x'))
        self.assertIsNone(v('git push origin HEAD:claude/x'))
        self.assertIsNone(v('git push origin HEAD'))
        self.assertIsNone(v('git push'))

    def test_refspec_nelkul_a_main_ag_bukik(self):
        self.assertIsNotNone(v('git push', MAIN))
        self.assertIsNotNone(v('git push origin HEAD', MAIN))

    def test_force(self):
        self.assertIsNotNone(v('git push --force origin claude/x'))
        self.assertIsNotNone(v('git push -f origin claude/x'))
        self.assertIsNotNone(v('git push --force-if-includes --force origin claude/x'))
        self.assertIsNone(v('git push --force-with-lease origin claude/x'))
        self.assertIsNone(v('git push --force-with-lease=claude/x:abc origin claude/x'))

    def test_torles_bukik(self):
        self.assertIsNotNone(v('git push origin --delete claude/x'))
        self.assertIsNotNone(v('git push origin :claude/x'))

    def test_git_C(self):
        self.assertIsNotNone(v('git -C D:/x/y push origin main'))
        self.assertIsNone(v('git -C D:/x/y push origin claude/x'))
        seen = []
        po.vizsgal('git -C D:/x/y push', '.', ag_fn=lambda wd: seen.append(wd) or 'claude/x')
        self.assertTrue(seen and seen[0].replace('\\', '/').endswith('D:/x/y'))

    def test_lanc(self):
        self.assertIsNotNone(v('cd /d/x && git add . && git push origin main'))
        self.assertIsNone(v('git commit -m x && git push origin claude/x'))

    def test_powershell(self):
        self.assertIsNotNone(v('git push origin main', ps=True))
        self.assertIsNotNone(v('git -C D:\\Claude\\x push origin main', ps=True))
        self.assertIsNone(v('git -C D:\\Claude\\x push -u origin claude/x', ps=True))

    def test_nem_push_atmegy(self):
        self.assertIsNone(v('git status'))
        self.assertIsNone(v('git commit -m "push origin main"'))
        self.assertIsNone(v('git log --oneline'))

    def test_hibanal_atenged(self):
        self.assertIsNone(v('git push origin "main', SAJAT))
        self.assertIsNone(v('git push', lambda wd: None))

    def test_hook_bemenet(self):
        be = json.dumps({'tool_name': 'Bash', 'tool_input': {'command': 'git push origin main'}}).encode()
        self.assertIsNotNone(po.feldolgoz(be))
        self.assertIsNone(po.feldolgoz(b'nem json'))
        self.assertIsNone(po.feldolgoz(json.dumps({'tool_name': 'Edit', 'tool_input': {}}).encode()))


if __name__ == '__main__':
    unittest.main()
