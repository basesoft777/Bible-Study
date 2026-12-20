#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""teszt_ellenor_modell_or.py -- az ellenor_modell_or.py egységtesztje (F296). Futtatás: python eszkozok/teszt_ellenor_modell_or.py"""
import io
import json
import os
import sys
import tempfile
import unittest
import contextlib

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ellenor_modell_or as em  # noqa: E402


def be(tipus, modell=None, eszkoz='Agent', prompt='x'):
    m = {'subagent_type': tipus, 'prompt': prompt}
    if modell is not None:
        m['model'] = modell
    return json.dumps({'tool_name': eszkoz, 'tool_input': m}).encode('utf-8')


class EllenorModell(unittest.TestCase):
    def test_opus_atmegy(self):
        self.assertIsNone(em.feldolgoz(be('fuggetlen-ellenor', 'opus'))[0])
        self.assertIsNone(em.feldolgoz(be('fuggetlen-ellenor', 'Opus'))[0])

    def test_teljes_azonosito_es_idezojel(self):
        for m in ('claude-opus-5-5', 'opus[1m]', '"opus"', "'Opus'", 'claude-opus-4-1[1m]'):
            self.assertIsNone(em.feldolgoz(be('fuggetlen-ellenor', m))[0], m)
        for m in ('claude-sonnet-5-5', 'sonnet[1m]', '"sonnet"', 'claude-fable-1', 'claude-haiku-4-5', 'opusx',
                  'notopus', 'sonnet-opus-proba', 'haiku opus', 'claude-sonnet-opus'):
            self.assertIsNotNone(em.feldolgoz(be('fuggetlen-ellenor', m))[0], m)

    def test_uzenet_az_agent_nevevel(self):
        u = em.feldolgoz(be('allitas-ellenor', 'sonnet'))[0]
        self.assertIn('`allitas-ellenor`', u)
        self.assertNotIn('A független ellenőr', u)

    def test_d44_sonnet_csak_adat_minta_sorral(self):
        sor = 'brief: F1\nkockázat: adat-minta\nszint: teljes'
        self.assertEqual(em.feldolgoz(be('fuggetlen-ellenor', 'sonnet', prompt=sor))[0], None)
        self.assertIsNone(em.feldolgoz(be('fuggetlen-ellenor', 'claude-sonnet-5-5', prompt='  kockázat: adat-minta  '))[0])
        # sor nélkül, vagy más osztállyal, vagy a sor csak szövegközben áll: deny
        for p in ('x', 'kockázat: dokumentum', 'a kockázat: adat-minta sort nem adtam meg', 'kockázat: adat-mintavétel', ''):
            u = em.feldolgoz(be('fuggetlen-ellenor', 'sonnet', prompt=p))[0]
            self.assertIsNotNone(u, p)
            self.assertIn('D44', u)
        # a kivétel csak a sonnetre és csak a fuggetlen-ellenor-re szól
        for m in ('fable', 'haiku'):
            self.assertIsNotNone(em.feldolgoz(be('fuggetlen-ellenor', m, prompt='kockázat: adat-minta'))[0], m)
        self.assertIsNotNone(em.feldolgoz(be('allitas-ellenor', 'sonnet', prompt='kockázat: adat-minta'))[0])
        self.assertIsNone(em.feldolgoz(be('fuggetlen-ellenor', 'opus', prompt='kockázat: adat-minta'))[0])

    def test_sonnet_es_fable_deny(self):
        for m in ('sonnet', 'fable', 'haiku'):
            u = em.feldolgoz(be('fuggetlen-ellenor', m))[0]
            self.assertIsNotNone(u)
            self.assertIn('Opus', u)
        self.assertIsNotNone(em.feldolgoz(be('allitas-ellenor', 'sonnet'))[0])

    def test_hianyzo_modell_atmegy(self):
        self.assertIsNone(em.feldolgoz(be('fuggetlen-ellenor'))[0])
        self.assertIsNone(em.feldolgoz(be('fuggetlen-ellenor', ''))[0])

    def test_mas_tipus_sonnettel_atmegy(self):
        self.assertEqual(em.feldolgoz(be('vegrehajto-sonnet', 'sonnet')), (None, None))
        self.assertEqual(em.feldolgoz(be('general-purpose', 'sonnet')), (None, None))

    def test_task_nev_es_hibas_bemenet(self):
        self.assertIsNotNone(em.feldolgoz(be('fuggetlen-ellenor', 'sonnet', 'Task'))[0])
        self.assertEqual(em.feldolgoz(be('fuggetlen-ellenor', 'sonnet', 'Bash')), (None, None))
        self.assertEqual(em.feldolgoz(b'nem json'), (None, None))

    def test_definicio_figyelmeztetes(self):
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, 'fuggetlen-ellenor.md'), 'w', encoding='utf-8') as f:
                f.write('---\nname: fuggetlen-ellenor\nmodel: sonnet\n---\n')
            u, figy = em.vizsgal('fuggetlen-ellenor', None, d)
            self.assertIsNone(u)
            self.assertIn('model: sonnet', figy)

    def test_valodi_definicio_opus(self):
        self.assertEqual(em.definicio_modellje('fuggetlen-ellenor'), 'opus')
        self.assertIsNone(em.vizsgal('fuggetlen-ellenor', None)[1])

    def test_altalanos_definicio_egyezes(self):
        # valódi definíciók: allapot-felmero = haiku, hibaok-kereso = sonnet (a F241 lelet esetei)
        self.assertIsNone(em.feldolgoz(be('allapot-felmero', 'haiku'))[0])
        self.assertIsNone(em.feldolgoz(be('allapot-felmero', 'claude-haiku-4-5'))[0])
        u = em.feldolgoz(be('allapot-felmero', 'sonnet'))[0]
        self.assertIsNotNone(u)
        self.assertIn('`haiku`', u)
        u = em.feldolgoz(be('hibaok-kereso', 'opus'))[0]
        self.assertIsNotNone(u)
        self.assertIn('`sonnet`', u)
        self.assertIsNone(em.feldolgoz(be('hibaok-kereso', 'sonnet[1m]'))[0])

    def test_altalanos_modell_nelkul_es_definicio_nelkul(self):
        self.assertEqual(em.feldolgoz(be('allapot-felmero')), (None, None))
        self.assertEqual(em.feldolgoz(be('allapot-felmero', '')), (None, None))
        self.assertEqual(em.feldolgoz(be('nincs-ilyen-agent', 'opus')), (None, None))

    def test_altalanos_temp_definicio(self):
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, 'proba.md'), 'w', encoding='utf-8') as f:
                f.write('---\nname: proba\nmodel: sonnet\n---\n')
            self.assertIsNone(em.vizsgal('proba', 'sonnet', d)[0])
            self.assertIsNotNone(em.vizsgal('proba', 'fable', d)[0])
            self.assertIsNone(em.vizsgal('proba', None, d)[0])

    def test_frontmatter_idezojel_inherit_crlf(self):
        def ir(d, nev, szoveg):
            with open(os.path.join(d, nev + '.md'), 'w', encoding='utf-8', newline='') as f:
                f.write(szoveg)
        with tempfile.TemporaryDirectory() as d:
            ir(d, 'idez', '---\nname: idez\nmodel: "sonnet"\n---\n')
            ir(d, 'inh', '---\nname: inh\nmodel: inherit\n---\n')
            ir(d, 'crlf', '---\r\nname: crlf\r\nmodel: haiku\r\n---\r\n')
            ir(d, 'torzs', '---\nname: torzs\n---\nmodel: opus\n')
            self.assertEqual(em.definicio_modellje('idez', d), 'sonnet')
            self.assertIsNotNone(em.vizsgal('idez', 'opus', d)[0])
            self.assertIsNone(em.vizsgal('inh', 'opus', d)[0])
            self.assertEqual(em.definicio_modellje('crlf', d), 'haiku')
            self.assertIsNotNone(em.vizsgal('crlf', 'sonnet', d)[0])
            self.assertIsNone(em.vizsgal('crlf', 'haiku', d)[0])
            self.assertEqual(em.definicio_modellje('torzs', d), 'opus')  # tartalék: az egész szövegen keres (2. kör)

    def test_frontmatter_turo_alakok(self):
        esetek = {
            'bom': '\ufeff---\nname: x\nmodel: sonnet\n---\n',
            'ures': '\n---\nname: x\nmodel: sonnet\n---\n',
            'szokoz': '---  \nname: x\nmodel: sonnet\n---  \nTörzs\n',
            'hosszu': '---\nname: x\ndescription: ' + 'a' * 5000 + '\nmodel: sonnet\n---\n',
            'zaro_nelkul': '---\nname: x\nmodel: sonnet\n',
        }
        with tempfile.TemporaryDirectory() as d:
            for nev, szoveg in esetek.items():
                with open(os.path.join(d, nev + '.md'), 'w', encoding='utf-8', newline='') as f:
                    f.write(szoveg)
                self.assertEqual(em.definicio_modellje(nev, d), 'sonnet', nev)
                self.assertIsNone(em.vizsgal(nev, 'sonnet', d)[0], nev)
                self.assertIsNotNone(em.vizsgal(nev, 'opus', d)[0], nev)

    def test_main_kimenet(self):
        ki = io.StringIO()
        sys.stdin = type('S', (), {'buffer': io.BytesIO(be('fuggetlen-ellenor', 'sonnet'))})()
        try:
            with contextlib.redirect_stdout(ki):
                rc = em.main(['x'])
        finally:
            sys.stdin = sys.__stdin__
        self.assertEqual(rc, 0)
        h = json.loads(ki.getvalue())['hookSpecificOutput']
        self.assertEqual(h['permissionDecision'], 'deny')
        self.assertIn('Opus', h['permissionDecisionReason'])

    def test_main_atengedes_ures_kimenet(self):
        ki = io.StringIO()
        sys.stdin = type('S', (), {'buffer': io.BytesIO(be('fuggetlen-ellenor'))})()
        try:
            with contextlib.redirect_stdout(ki):
                rc = em.main(['x'])
        finally:
            sys.stdin = sys.__stdin__
        self.assertEqual((rc, ki.getvalue()), (0, ''))


if __name__ == '__main__':
    unittest.main()
