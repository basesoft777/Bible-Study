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
        for p in ('codex exec "x"', 'codex exec --sandbox workspace-write', 'codex --dangerously-bypass-approvals-and-sandbox',
                  'codex apply', 'npx @openai/codex exec x', 'cmd /c codex exec', 'cd x && codex exec y', 'codex.cmd exec y',
                  'bash -c "codex exec x"', 'FOO=1 codex exec x', 'echo a | codex exec -', 'codex --version && codex exec x',
                  'codex login', 'npm exec @openai/codex -- exec x'):
            self.assertIsNotNone(co.vizsgal(p), p)
        for p in ('npx @openai/codex --version', 'npx -y @openai/codex@latest exec x', 'node C:/x/node_modules/@openai/codex/bin/codex.js exec x',
                  'powershell -NoProfile -Command "codex exec x"', 'pwsh -c "codex exec x"', 'bash -lc "codex exec x"', 'sh -c "cd x; codex exec y"',
                  'timeout 5 codex exec x', 'echo a | xargs codex exec', 'env FOO=1 codex exec x', 'nohup codex exec x &', 'cd x\ncodex exec y',
                  'cd x\r\ncodex exec y', 'git log\ncodex apply', 'Start-Process codex -ArgumentList exec', 'iex "codex exec x"',
                  'cmd /c "cd x && codex exec y"'):
            self.assertIsNotNone(co.vizsgal(p), p)
        self.assertIsNotNone(co.vizsgal('Start-Process codex -ArgumentList exec', powershell=True))
        self.assertIsNotNone(co.vizsgal('& codex exec x', powershell=True))
        self.assertIsNotNone(co.vizsgal('powershell -Command "codex exec x"'))

    def test_heredoc_es_hibas_idezet(self):
        for p in ('cat <<EOF > k.md && codex exec x\nszoveg\nEOF', 'bash <<EOF\ncodex exec x\nEOF', 'sh <<\'X\'\ncd a; codex exec x\nX',
                  'codex exec "x', "codex exec 'x", 'echo "a\ncodex exec'):
            self.assertIsNotNone(co.vizsgal(p), p)
        self.assertIsNotNone(co.vizsgal("iex @'\ncodex exec x\n'@", powershell=True))
        self.assertIsNotNone(co.vizsgal('codex exec "" ; codex exec x'))

    def test_heredoc_ertelmes_atmegy(self):
        for p in ('cat <<EOF > k.md\ncodex exec x\nEOF', 'git commit -F - <<EOF\nF241: codex exec szabaly\nEOF',
                  'python eszkozok/codex_biralat.py --kerdes k.md --fajl a.py <<EOF\nx\nEOF'):
            self.assertIsNone(co.vizsgal(p), p)

    def test_allow(self):
        for p in ('python eszkozok/codex_biralat.py --kerdes k.md --fajl a.py', 'codex --version', 'codex login status', 'codex --help',
                  'cd D:/x && python eszkozok/codex_biralat.py --kerdes k.md --fajl a.py', 'git log\npython eszkozok/codex_biralat.py --kerdes k.md --fajl a.py',
                  'env X=1 python eszkozok/codex_biralat.py --kerdes k.md --fajl a.py'):
            self.assertIsNone(co.vizsgal(p), p)

    def test_egyeb_nem_akad(self):
        for p in ('git log', 'grep codex fajl', 'git commit -F msg.txt', 'python eszkozok/teszt_codex_or.py', 'ls', 'echo codex exec', 'git log\ngrep codex x', 'bash -c "ls"', 'timeout 5 ls'):
            self.assertIsNone(co.vizsgal(p), p)

    def test_hook_json(self):
        nyers = json.dumps({'tool_name': 'Bash', 'tool_input': {'command': 'codex exec x'}}).encode('utf-8')
        self.assertIn('csak olvasó bírálatra', co.feldolgoz(nyers))
        self.assertIsNone(co.feldolgoz(b'nem json'))
        self.assertIsNone(co.feldolgoz(json.dumps({'tool_name': 'Read', 'tool_input': {}}).encode()))


if __name__ == '__main__':
    unittest.main()
