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

SAJAT = lambda wd: 'claude/x'  # noqa: E731
MAIN = lambda wd: 'main'  # noqa: E731


def v(parancs, fn=SAJAT, ps=False, push=lambda wd: None, alias=lambda wd, n: None):
    return po.vizsgal(parancs, '.', ag_fn=fn, powershell=ps, push_fn=push, alias_fn=alias)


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
        self.assertIsNone(v('git push origin claude/x'))
        self.assertIsNone(v('git push -u origin claude/x'))
        self.assertIsNone(v('git push origin HEAD:claude/x'))
        self.assertIsNone(v('git push origin HEAD'))
        self.assertIsNone(v('git push'))

    def test_refspec_nelkul_a_main_ag_bukik(self):
        self.assertIsNotNone(v('git push', MAIN))
        self.assertIsNotNone(v('git push origin HEAD', MAIN))

    def test_atiranyitas_es_cso(self):
        """F241: `2>&1 | tail` a saját ágra átmegy; main/idegen ágra csővel együtt is tilos."""
        for p in ('git push -u origin claude/x 2>&1 | tail -5', 'git push origin claude/x 2>&1 | tail -3',
                  'git push origin claude/x 2>/dev/null', 'git push origin claude/x && echo kesz',
                  'git push origin claude/x; git status', 'git push origin claude/x > ki.txt 2>&1'):
            self.assertIsNone(v(p), p)
        for p in ('git push origin main 2>&1 | tail', 'git push origin HEAD:main | cat', 'git push origin feature/x 2>&1 | tail -2',
                  'git push origin main 2>/dev/null && echo x'):
            self.assertIsNotNone(v(p), p)

    def test_atiranyitas_mogotti_refspec(self):
        """F241 javítókör: az átirányítás nem állítja meg a gyűjtést; a mögötte álló refspec is számít."""
        for p in ('git push origin 2>&1 main', 'git push origin 2>/dev/null HEAD:main', 'git push 2>&1 origin main',
                  'git push origin 2 > ki.txt main', "git push origin 1 '' main", 'git push origin >f main',
                  'git push origin &>f main', 'git push origin 2>&1 feature/x'):
            self.assertIsNotNone(v(p), p)
        for p in ('git push 2>&1 origin claude/x', 'git push origin 2>/dev/null claude/x', 'git push origin >f claude/x',
                  'git push origin claude/x 2>&1 | tail -3'):
            self.assertIsNone(v(p), p)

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

    def test_plusz_refspec_bukik(self):
        self.assertIsNotNone(v('git push origin +claude/x'))
        self.assertIsNotNone(v('git push origin +HEAD:claude/x'))

    def test_prune_bukik(self):
        self.assertIsNotNone(v('git push --prune origin claude/x'))

    def test_masik_claude_ag_bukik(self):
        self.assertIsNotNone(v('git push origin HEAD:claude/masik'))
        self.assertIsNotNone(v('git push origin claude/masik'))
        self.assertIsNone(v('git push origin claude/x'))

    def test_git_exe_es_abszolut_ut(self):
        self.assertIsNotNone(v('git.exe push origin main'))
        self.assertIsNotNone(v('/usr/bin/git push origin main'))
        self.assertIsNotNone(v('C:/Program Files/Git/cmd/git.exe push origin main'))
        self.assertIsNotNone(v('"C:\\Program Files\\Git\\cmd\\git.exe" push origin main', ps=True))
        self.assertIsNone(v('git.exe push origin claude/x'))

    def test_shell_belseje(self):
        self.assertIsNotNone(v('bash -c "git push origin main"'))
        self.assertIsNotNone(v("sh -c 'cd /d/x && git push --force origin claude/x'"))
        self.assertIsNotNone(v('powershell -Command "git push origin main"', ps=True))
        self.assertIsNotNone(v('pwsh -NoProfile -Command "git push origin master"', ps=True))
        self.assertIsNone(v('bash -c "git push origin claude/x"'))

    def test_alias(self):
        self.assertIsNotNone(v('git -c alias.x=push x origin main'))
        self.assertIsNone(v('git -c alias.x=push x origin claude/x'))

    def test_push_option_ertek_nem_remote(self):
        self.assertIsNone(v('git push -o ci.skip origin claude/x'))
        self.assertIsNone(v('git push --push-option ci.skip origin claude/x'))
        self.assertIsNone(v('git push -o ci.skip'))
        self.assertIsNotNone(v('git push -o ci.skip origin main'))

    def test_osszevont_kapcsolo(self):
        for k in ('-lc', '-ec', '-xc', '-c'):
            self.assertIsNotNone(v('bash %s "git push origin main"' % k), k)

    def test_encodedcommand(self):
        import base64
        e = base64.b64encode('git push origin main'.encode('utf-16-le')).decode()
        self.assertIsNotNone(v('powershell -EncodedCommand ' + e, ps=True))
        self.assertIsNotNone(v('pwsh -enc ' + e, ps=True))
        j = base64.b64encode('git push origin claude/x'.encode('utf-16-le')).decode()
        self.assertIsNone(v('powershell -EncodedCommand ' + j, ps=True))
        self.assertIsNone(v('powershell -EncodedCommand ###', ps=True))

    def test_refspec_nelkuli_cel_a_gittol(self):
        self.assertIsNotNone(v('git push', push=lambda wd: 'origin/main'))
        self.assertIsNotNone(v('git push origin', push=lambda wd: 'origin/main'))
        self.assertIsNotNone(v('git push', push=lambda wd: 'origin/claude/masik'))
        self.assertIsNone(v('git push', push=lambda wd: 'origin/claude/x'))
        self.assertIsNone(v('git push', push=lambda wd: None))

    def test_push_konfig_felulir(self):
        self.assertIsNotNone(v('git -c remote.origin.push=HEAD:main push origin claude/x'))
        self.assertIsNotNone(v('git -c push.default=matching push'))
        self.assertIsNone(v('git -c user.name=x push origin claude/x'))

    def test_elore_beallitott_alias(self):
        al = lambda wd, n: 'push' if n == 'ps' else ('!git push --force' if n == 'pf' else None)  # noqa: E731
        self.assertIsNotNone(v('git ps origin main', alias=al))
        self.assertIsNotNone(v('git pf origin claude/x', alias=al))
        self.assertIsNone(v('git ps origin claude/x', alias=al))
        self.assertIsNone(v('git st origin main', alias=al))

    def test_signed_nem_kap_erteket(self):
        self.assertIsNotNone(v('git push --signed origin main'))
        self.assertIsNone(v('git push --signed origin claude/x'))

    def test_hook_bemenet(self):
        be = json.dumps({'tool_name': 'Bash', 'tool_input': {'command': 'git push origin main'}}).encode()
        self.assertIsNotNone(po.feldolgoz(be))
        self.assertIsNone(po.feldolgoz(b'nem json'))
        self.assertIsNone(po.feldolgoz(json.dumps({'tool_name': 'Edit', 'tool_input': {}}).encode()))


if __name__ == '__main__':
    unittest.main()
