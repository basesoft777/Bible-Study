#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""teszt_pgrep_hurok_or.py -- a pgrep_hurok_or.py egységtesztje (F279). Futtatás: python eszkozok/teszt_pgrep_hurok_or.py"""
import json
import os
import subprocess
import sys
import unittest

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

MAPPA = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, MAPPA)
import pgrep_hurok_or as kapu  # noqa: E402


def bemenet(parancs, eszkoz='Bash'):
    return json.dumps({'tool_name': eszkoz, 'tool_input': {'command': parancs}}).encode('utf-8')


class KapuTeszt(unittest.TestCase):
    def bukik(self, parancs):
        ki = kapu.feldolgoz(bemenet(parancs))
        self.assertIsNotNone(ki, parancs)
        self.assertEqual(ki['hookSpecificOutput']['permissionDecision'], 'deny')
        self.assertIn('kill -0', ki['hookSpecificOutput']['permissionDecisionReason'])

    def atmegy(self, parancs):
        self.assertIsNone(kapu.feldolgoz(bemenet(parancs)), parancs)

    def test_mert_alak_alternacio(self):
        self.bukik('until ! pgrep -f "test_szabalyok|futtat.py"; do sleep 30; done')

    def test_mert_alak_regresszio(self):
        self.bukik('until ! pgrep -f "futtat.py regresszio" >/dev/null; do sleep 30; done')

    def test_while_idezojel_nelkul(self):
        self.bukik('while pgrep -f futtat.py; do sleep 5; done')

    def test_tobbsoros(self):
        self.bukik('echo x\nuntil ! pgrep -f futtat.py\ndo\n  sleep 5\ndone')

    def test_parancshelyettesites(self):
        self.bukik('until [ -z "$(pgrep -f futtat.py)" ]; do sleep 5; done')

    def test_kapcsolo_klaszter_es_argumentum(self):
        self.bukik('while pgrep -u root -af futtat.py; do sleep 5; done')
        self.bukik('while pgrep -fa futtat.py; do sleep 5; done')
        self.bukik('while pgrep --full futtat.py; do sleep 5; done')

    def test_karakterosztaly_atmegy(self):
        self.atmegy('while pgrep -f "[f]uttat.py"; do sleep 5; done')
        self.atmegy("until ! pgrep -f '[f]uttat.py regresszio'; do sleep 30; done")

    def test_kill0_atmegy(self):
        self.atmegy('while kill -0 12345 2>/dev/null; do sleep 30; done')

    def test_hurkon_kivuli_pgrep_atmegy(self):
        self.atmegy('pgrep -f futtat.py')
        self.atmegy('if pgrep -f futtat.py; then echo fut; fi')

    def test_nem_f_pgrep_atmegy(self):
        self.atmegy('while pgrep futtat; do sleep 5; done')
        self.atmegy('while pgrep -fx futtat.py; do sleep 5; done')

    def test_pgrep_nelkuli_atmegy(self):
        self.atmegy('while true; do sleep 1; done')
        self.atmegy('ls -la')

    def test_hurok_torzseben_nem_feltetel(self):
        self.atmegy('while true; do pgrep -f futtat.py && break; sleep 5; done')

    def test_valtozos_minta_atmegy(self):
        self.atmegy('M=futtat; while pgrep -f "$M"; do sleep 5; done')

    def test_heredoc_torzs_adat_atmegy(self):
        self.atmegy("cat > j.md <<'EOF'\nuntil ! pgrep -f futtat.py; do sleep 1; done\nEOF\nls")

    def test_heredoc_utan_valodi_hurok_bukik(self):
        self.bukik("cat > j.md <<EOF\nszoveg\nEOF\nwhile pgrep -f futtat.py; do sleep 1; done")

    def test_abszolut_ut_es_shell_heredoc_bukik(self):
        self.bukik('while /usr/bin/pgrep -f futtat.py; do sleep 1; done')
        self.bukik("bash <<'EOF'\nuntil ! pgrep -f futtat.py; do sleep 1; done\nEOF")

    def test_szoveg_do_nelkul_atmegy(self):
        self.atmegy('echo until x; pgrep -f futtat.py')

    def test_c_szamlalo_nem_visz_argumentumot(self):
        self.bukik('while [ "$(pgrep -fc futtat.py)" -gt 0 ]; do sleep 1; done')
        self.bukik('while [ "$(pgrep -c -f futtat.py)" -gt 0 ]; do sleep 1; done')

    def test_rossz_bemenet_atmegy(self):
        for nyers in (b'', b'nem json', b'[]', b'{"tool_input": 5}', b'{"tool_name":"Bash"}', '\xff'.encode('latin-1')):
            self.assertIsNone(kapu.feldolgoz(nyers))

    def test_nem_bash_eszkoz_atmegy(self):
        self.assertIsNone(kapu.feldolgoz(bemenet('while pgrep -f futtat.py; do :; done', 'Read')))

    def test_folyamat_vegig(self):
        """A szkript maga: stdin JSON -> stdout JSON (deny), 0 kilépési kóddal; ártalmatlan parancsnál nincs kimenet."""
        szkript = os.path.join(MAPPA, 'pgrep_hurok_or.py')
        e = subprocess.run([sys.executable, szkript], input=bemenet('until ! pgrep -f futtat.py; do sleep 3; done'),
                           capture_output=True, timeout=20)
        self.assertEqual(e.returncode, 0)
        self.assertEqual(json.loads(e.stdout.decode('utf-8'))['hookSpecificOutput']['permissionDecision'], 'deny')
        e = subprocess.run([sys.executable, szkript], input=bemenet('ls'), capture_output=True, timeout=20)
        self.assertEqual((e.returncode, e.stdout), (0, b''))
        e = subprocess.run([sys.executable, szkript], input=b'\x00\x01', capture_output=True, timeout=20)
        self.assertEqual((e.returncode, e.stdout), (0, b''))


if __name__ == '__main__':
    unittest.main(verbosity=1)
