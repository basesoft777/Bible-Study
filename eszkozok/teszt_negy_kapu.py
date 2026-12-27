#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""teszt_negy_kapu.py -- az F241-NEGY-KAPU hookjainak egységtesztje (uzenet_hossz_or, kapitany_olvasas_figyelo, minimax_iras_or,
session_szerep_kozos). Futtatás: python eszkozok/teszt_negy_kapu.py"""
import json
import os
import subprocess
import sys
import tempfile
import unittest

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kapitany_olvasas_figyelo as ko  # noqa: E402
import minimax_iras_or as mi  # noqa: E402
import session_szerep_kozos as sz  # noqa: E402
import uzenet_hossz_or as uh  # noqa: E402

GYOKER = os.path.dirname(os.path.abspath(__file__))
_ATIRATOK = tempfile.TemporaryDirectory(prefix='negy_kapu_')   # kilépéskor ürül


def atirat(cim):
    mappa = tempfile.mkdtemp(dir=_ATIRATOK.name)
    p = os.path.join(mappa, 'atirat.jsonl')
    with open(p, 'w', encoding='utf-8') as f:
        f.write(json.dumps({'type': 'custom-title', 'customTitle': 'régi', 'sessionId': 'x'}) + '\n')
        if cim is not None:
            f.write(json.dumps({'type': 'custom-title', 'customTitle': cim, 'sessionId': 'x'}, ensure_ascii=False) + '\n')
        f.write(json.dumps({'type': 'assistant', 'message': {'role': 'assistant'}}) + '\n')
    return p


def be(eszkoz, cim, **kwargs):
    d = {'tool_name': eszkoz, 'transcript_path': atirat(cim)}
    d.update(kwargs)
    return json.dumps(d, ensure_ascii=False).encode('utf-8')


class Szerep(unittest.TestCase):
    def test_gazda(self):
        for c in ('Gazda · F241 · indult 2026-12-20 10:00', 'F296 gazda · indult 2026-12-13 14:05', 'Generátor-gazda · x'):
            self.assertTrue(sz.gazda_e(c), c)
        for c in ('Orkesztrátor · indult 2026-12-20 10:00', 'Kapitány · gazda-csere', 'Kódoló · indult', 'Ellenőr (gazda után) · x', '', None):
            self.assertFalse(sz.gazda_e(c), c)

    def test_kapitany(self):
        for c in ('Orkesztrátor · x', 'Kapitány · x', 'Integrátor · x'):
            self.assertTrue(sz.kapitany_e(c), c)
        self.assertFalse(sz.kapitany_e('Gazda · x'))
        self.assertFalse(sz.kapitany_e(None))

    def test_minimax_gazda(self):
        self.assertTrue(sz.minimax_gazda_e('Gazda · MiniMax-M4 számláló · indult 2026-12-20 10:00'))
        self.assertTrue(sz.minimax_gazda_e('Gazda · SZAMLALO · x'))
        self.assertFalse(sz.minimax_gazda_e('Gazda · KI16 · x'))
        self.assertFalse(sz.minimax_gazda_e('Orkesztrátor · MiniMax · x'))

    def test_utolso_cim_nyer_es_hianyzo_cim(self):
        self.assertEqual(sz.cim({'transcript_path': atirat('Gazda · új')}), 'Gazda · új')
        self.assertIsNone(sz.cim({'transcript_path': atirat(None) + '.nincs'}))
        self.assertIsNone(sz.cim({}))


class UzenetHossz(unittest.TestCase):
    def test_gazda_hosszu_deny(self):
        u = uh.feldolgoz(be('SendMessage', 'Gazda · x', tool_input={'to': 'a', 'message': 'x' * 1201}))
        self.assertIsNotNone(u)
        self.assertIn('fájlba', u)
        self.assertIn('döntést kérő', u)

    def test_hatar_es_rovid_at(self):
        self.assertIsNone(uh.feldolgoz(be('SendMessage', 'Gazda · x', tool_input={'message': 'x' * 1200})))
        self.assertIsNone(uh.feldolgoz(be('SendMessage', 'Gazda · x', tool_input={'message': 'rövid'})))

    def test_nem_gazda_at(self):
        for c in ('Orkesztrátor · x', 'Kódoló · x', None):
            self.assertIsNone(uh.feldolgoz(be('SendMessage', c, tool_input={'message': 'x' * 5000})), c)

    def test_mgmt_send_message_is(self):
        self.assertIsNotNone(uh.feldolgoz(be('mcp__ccd_session_mgmt__send_message', 'Gazda · x', tool_input={'message': 'x' * 2000})))

    def test_ertelmezhetetlen_at(self):
        for nyers in (b'', b'nem json', b'[]', be('Read', 'Gazda · x', tool_input={'message': 'x' * 5000}),
                      be('SendMessage', 'Gazda · x', tool_input='x')):
            self.assertIsNone(uh.feldolgoz(nyers))

    def test_hook_kimenet(self):
        r = subprocess.run([sys.executable, os.path.join(GYOKER, 'uzenet_hossz_or.py')],
                           input=be('SendMessage', 'Gazda · x', tool_input={'message': 'x' * 2000}), capture_output=True)
        self.assertEqual(r.returncode, 0)
        self.assertEqual(json.loads(r.stdout.decode('utf-8'))['hookSpecificOutput']['permissionDecision'], 'deny')


class KapitanyOlvasas(unittest.TestCase):
    def test_kapitany_nagy_jelez_nem_tilt(self):
        ki = ko.feldolgoz(be('Read', 'Orkesztrátor · x', tool_response='x' * 32001))
        v = json.loads(ki)['hookSpecificOutput']
        self.assertEqual(v['hookEventName'], 'PostToolUse')
        self.assertIn('Hosszabb olvasás alágensre', v['additionalContext'])
        self.assertNotIn('permissionDecision', v)

    def test_hatar_alatta_es_mas_szerep_at(self):
        self.assertIsNone(ko.feldolgoz(be('Read', 'Orkesztrátor · x', tool_response='x' * 32000)))
        self.assertIsNone(ko.feldolgoz(be('Read', 'Gazda · x', tool_response='x' * 50000)))
        self.assertIsNone(ko.feldolgoz(be('Read', None, tool_response='x' * 50000)))

    def test_nem_szoveges_valasz(self):
        self.assertIsNotNone(ko.feldolgoz(be('Bash', 'Kapitány · x', tool_response={'stdout': 'x' * 33000})))

    def test_bash_csak_a_latott_kimenet_szamit(self):
        # egysoros stdout, nagy egyéb mező: nem jelez (2026-12-21, 40052 karakteres téves jelzés)
        self.assertIsNone(ko.feldolgoz(be('Bash', 'Kapitány · x', tool_response={'stdout': 'c2af8807e Merge', 'stderr': '', 'egyeb': 'y' * 40000})))
        self.assertIsNotNone(ko.feldolgoz(be('Bash', 'Kapitány · x', tool_response={'stdout': 'x' * 20000, 'stderr': 'z' * 13000})))

    def test_alagens_nem_jelez(self):
        self.assertIsNone(ko.feldolgoz(be('Read', 'Orkesztrátor · x', tool_response='x' * 40000, agent_id='ag1')))

    def test_ertelmezhetetlen_at(self):
        for nyers in (b'', b'nem json', b'[]', be('Read', 'Orkesztrátor · x')):
            self.assertIsNone(ko.feldolgoz(nyers))

    def test_hook_kimenet_nulla_kilepes(self):
        r = subprocess.run([sys.executable, os.path.join(GYOKER, 'kapitany_olvasas_figyelo.py')],
                           input=be('Read', 'Orkesztrátor · x', tool_response='x' * 40000), capture_output=True)
        self.assertEqual(r.returncode, 0)
        self.assertIn('additionalContext', r.stdout.decode('utf-8'))


class MinimaxIras(unittest.TestCase):
    CIM = 'Gazda · MiniMax számláló · indult 2026-12-20 10:00'

    def fut(self, ut, cim='', eszkoz='Write', cwd='D:/Claude/Bible-Study/f241'):
        return mi.feldolgoz(be(eszkoz, self.CIM if cim == '' else cim, tool_input={'file_path': ut}, cwd=cwd))

    def test_tiltott_utak(self):
        for ut in ('eszkozok/szamlalo_pontossag.py', 'D:/Claude/Bible-Study/f241/adat/jeloltek.tsv', 'konkordancia/x.tsv',
                   'CLAUDE.md', 'eszkozok/ellenorzes/szabalyok.py', 'adat/naplok/x.tsv.bak'):
            u = self.fut(ut)
            self.assertIsNotNone(u, ut)
            self.assertIn('mércét', u)
        self.assertIsNotNone(self.fut('eszkozok/x.py', eszkoz='Edit'))

    def test_engedett_utak(self):
        for ut in ('eszkozok/teszt_szamlalo_pontossag.py', 'eszkozok/ellenorzes/tesztek/test_szabalyok.py', 'naplok/K54_meres/X__2026-12-20.tsv',
                   'D:\\Claude\\Bible-Study\\f241\\naplok\\K54_meres\\X.tsv',
                   'C:\\Users\\bases\\AppData\\Local\\Temp\\claude\\s\\1\\scratchpad\\s.py',
                   'C:\\Users\\bases\\AppData\\Local\\Claude-Data\\x\\side-session-notes\\local_1\\jegyzet.md'):
            self.assertIsNone(self.fut(ut), ut)

    def test_sajat_irat_engedett(self):
        for ut in ('naplok/F241_jelentes.md', 'naplok/K54_meres/atado.md', 'dontesek/uj/' + 'helyorzo.md', 'nyitott/uj/' + 'helyorzo.md',
                   'F241_NEGY_KAPU_BRIEF.md', 'D:/Claude/Bible-Study/f241/F300_X_BRIEF.md'):
            self.assertIsNone(self.fut(ut), ut)

    def test_kod_adat_forras_md_tiltott(self):
        for ut in ('eszkozok/x.py', 'adat/x.tsv', 'konkordancia/x.tsv', 'motivumok/ISTENTISZT-001.md', 'lexikon/X_TUDOMANYOS.md',
                   'dontesek/DONTESEK.md', 'CLAUDE.md', 'naplok_x/jelentes.md'):
            self.assertIsNotNone(self.fut(ut), ut)

    def test_iratminta_forrasmappaban_tiltott(self):
        for ut in ('motivumok/F1_X_BRIEF.md', 'eszkozok/F1_X_BRIEF.md', '.claude/commands/F1_X_BRIEF.md', 'motivumok/naplok/x.md',
                   'D:\\Claude\\Bible-Study\\f241\\.claude\\agents\\F2_Y_BRIEF.md'):
            self.assertIsNotNone(self.fut(ut), ut)

    def test_alagens_hivasara_is_ervenyes(self):
        self.assertIsNotNone(mi.feldolgoz(be('Write', self.CIM, tool_input={'file_path': 'eszkozok/x.py'}, agent_id='ag1')))

    def test_kijatszas_pontokkal_nem_engedett(self):
        self.assertIsNotNone(self.fut('naplok/../eszkozok/x.py'))
        self.assertIsNone(self.fut('naplok/K54_meres/../K54_meres/y.tsv'))

    def test_nem_minimax_gazda_at(self):
        for c in ('Gazda · KI16 · x', 'Orkesztrátor · MiniMax · x', 'Kódoló · x', None):
            self.assertIsNone(self.fut('eszkozok/x.py', cim=c), c)

    def test_mas_eszkoz_es_ertelmezhetetlen_at(self):
        self.assertIsNone(self.fut('eszkozok/x.py', eszkoz='Read'))
        for nyers in (b'', b'nem json', b'[]', be('Write', self.CIM, tool_input={})):
            self.assertIsNone(mi.feldolgoz(nyers))

    def test_hook_kimenet(self):
        r = subprocess.run([sys.executable, os.path.join(GYOKER, 'minimax_iras_or.py')],
                           input=be('Write', self.CIM, tool_input={'file_path': 'eszkozok/x.py'}), capture_output=True)
        self.assertEqual(r.returncode, 0)
        self.assertEqual(json.loads(r.stdout.decode('utf-8'))['hookSpecificOutput']['permissionDecision'], 'deny')


class EllenorIras(unittest.TestCase):
    """KU12.7, B-kör K5a: a fuggetlen-ellenor csak a jelentésfájlt írja (Write, .md, scratchpad / side-session-notes / temp)."""

    def fut(self, ut, eszkoz='Write', agent_type='fuggetlen-ellenor', cim='Gazda (241 KU12) · indult 2026-12-22 10:00'):
        return mi.feldolgoz(be(eszkoz, cim, tool_input={'file_path': ut}, cwd='D:/Claude/Bible-Study/f241',
                               agent_id='ag1', agent_type=agent_type))

    def test_jelentesfajl_engedett(self):
        import tempfile
        for ut in ('C:\\Users\\bases\\AppData\\Local\\Claude-Data\\x\\side-session-notes\\local_1\\KU12_B_ellenor.md',
                   'C:\\Users\\bases\\AppData\\Local\\Temp\\claude\\s\\1\\scratchpad\\fuggetlen_ellenor_1381_1.md',
                   os.path.join(tempfile.gettempdir(), 'fuggetlen_ellenor_F241_20261222.md')):
            self.assertIsNone(self.fut(ut), ut)

    def test_mas_ut_es_edit_tiltott(self):
        for ut in ('naplok/F241_jelentes.md', 'eszkozok/x.py', 'adat/x.tsv', 'CLAUDE.md',
                   'C:\\Users\\bases\\AppData\\Local\\Claude-Data\\x\\side-session-notes\\local_1\\x.py',
                   'D:/Claude/Bible-Study/f241/scratchpad_x/../eszkozok/y.md'):
            u = self.fut(ut)
            self.assertIsNotNone(u, ut)
            self.assertIn('fuggetlen-ellenor', u)
        self.assertIsNotNone(self.fut('C:\\Users\\x\\side-session-notes\\l\\r.md', eszkoz='Edit'))

    def test_mas_alagens_es_fo_session_at(self):
        self.assertIsNone(self.fut('eszkozok/x.py', agent_type='kodolo-sonnet'))
        self.assertIsNone(self.fut('eszkozok/x.py', agent_type=None))

    def test_hook_kimenet_deny(self):
        r = subprocess.run([sys.executable, os.path.join(GYOKER, 'minimax_iras_or.py')],
                           input=be('Write', 'Gazda · x', tool_input={'file_path': 'eszkozok/x.py'}, agent_id='a', agent_type='fuggetlen-ellenor'),
                           capture_output=True)
        self.assertEqual(r.returncode, 0)
        self.assertIn('"deny"', r.stdout.decode('utf-8'))


if __name__ == '__main__':
    unittest.main()
