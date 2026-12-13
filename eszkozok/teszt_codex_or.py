#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""teszt_codex_or.py -- a codex_or.py egységtesztje. Futtatás: python eszkozok/teszt_codex_or.py"""
import json
import os
import sys
import unittest

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import codex_or as co  # noqa: E402


class Kapu(unittest.TestCase):
    def test_deny(self):
        for p in ('codex exec "x"', 'codex exec --sandbox workspace-write', 'codex --dangerously-bypass-approvals-and-sandbox', 'codex apply',
                  'npx @openai/codex exec x', 'npx @openai/codex --version', 'npx -y @openai/codex@latest exec x', 'cmd /c codex exec',
                  'cd x && codex exec y', 'codex.cmd exec y', 'bash -c "codex exec x"', 'FOO=1 codex exec x', 'echo a | codex exec -',
                  'codex --version && codex exec x', 'codex login', 'npm exec @openai/codex -- exec x', 'CODEX exec x', 'Codex Exec x',
                  'node C:/x/node_modules/@openai/codex/bin/codex.js exec x', 'powershell -NoProfile -Command "codex exec x"', 'pwsh -c "codex exec x"',
                  'bash -lc "codex exec x"', 'sh -c "cd x; codex exec y"', 'timeout 5 codex exec x', 'echo a | xargs codex exec',
                  'env FOO=1 codex exec x', 'nohup codex exec x &', 'cd x\ncodex exec y', 'cd x\r\ncodex exec y', 'git log\ncodex apply',
                  'Start-Process codex -ArgumentList exec', 'iex "codex exec x"', 'cmd /c "cd x && codex exec y"', 'echo codex exec x',
                  'cat <<EOF > k.md && codex exec x\nszoveg\nEOF', 'bash <<EOF\ncodex exec x\nEOF', "sh <<'X'\ncd a; codex exec x\nX",
                  'codex exec "x', "codex exec 'x", 'echo "a\ncodex exec', "iex @'\ncodex exec x\n'@", 'codex exec "" ; codex exec x',
                  'python eszkozok/codex_biralat.py --kerdes k.md --fajl a.py && codex exec x', 'python eszkozok/codex_biralat.py --kerdes k.md | codex exec -',
                  'grep codex f | codex exec x', 'grep codex f; codex exec x',
                  'grep $(codex exec x) f', 'grep `codex exec x` f', 'git -c alias.x="!codex exec y" x', 'git log --grep codex && codex exec x',
                  'grep codex <<EOF\nx\nEOF', 'git log || codex exec x', 'rg x $(codex exec y)', 'python -c "import os; os.system(\'codex exec x\')"',
                  'echo $(codex exec x)', 'echo ${codex} exec'):
            self.assertIsNotNone(co.vizsgal(p), p)
        self.assertIsNotNone(co.vizsgal('Start-Process codex -ArgumentList exec', powershell=True))
        self.assertIsNotNone(co.vizsgal('& codex exec x', powershell=True))

    def test_allow(self):
        for p in ('python eszkozok/codex_biralat.py --kerdes k.md --fajl a.py', 'codex --version', 'codex login status', 'codex --help',
                  'grep codex f', 'git log --grep codex', 'git grep codex', 'rg codex eszkozok', 'Select-String -Pattern codex -Path f',
                  'gh pr create --title "F241: Codex csak olvasó bírálat"', 'git commit -F msg.txt', 'git push -u origin claude/codex-biralat',
                  'git add eszkozok/codex_or.py', 'python eszkozok/teszt_codex_or.py', 'python eszkozok/codex_or.py --proba x', 'cd D:/x && python eszkozok/codex_biralat.py --kerdes k.md --fajl a.py'):
            self.assertIsNone(co.vizsgal(p), p)

    def test_egyeb_nem_akad(self):
        for p in ('git log', 'ls', 'git commit -F msg.txt', 'bash -c "ls"', 'timeout 5 ls', 'echo hello | grep x'):
            self.assertIsNone(co.vizsgal(p), p)

    def test_fail_closed(self):
        self.assertIsNotNone(co.feldolgoz(b'{rossz json codex exec'))
        self.assertIsNone(co.feldolgoz(b'nem json'))
        self.assertIsNotNone(co.feldolgoz(json.dumps({'tool_name': 'Bash', 'tool_input': {'command': 'codex exec x'}}).encode()))
        self.assertIsNotNone(co.feldolgoz(b'\xff\xfe codex'))
        self.assertIsNone(co.feldolgoz(json.dumps({'tool_name': 'Read', 'tool_input': {}}).encode()))

    def test_hook_json(self):
        nyers = json.dumps({'tool_name': 'Bash', 'tool_input': {'command': 'codex exec x'}}).encode('utf-8')
        self.assertIn('csak olvasó bírálatra', co.feldolgoz(nyers))


if __name__ == '__main__':
    unittest.main()
