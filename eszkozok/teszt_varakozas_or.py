#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""teszt_varakozas_or.py -- a varakozas_or.py egységtesztje (F241). Futtatás: python eszkozok/teszt_varakozas_or.py"""
import datetime
import json
import os
import subprocess
import sys
import tempfile
import unittest

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

MAPPA = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, MAPPA)
import varakozas_or as kapu  # noqa: E402


def bemenet(parancs, agent='a1', esemeny='PreToolUse', eszkoz='Bash', azon='t1', **egyeb):
    adat = {'session_id': 's', 'tool_name': eszkoz, 'hook_event_name': esemeny, 'tool_use_id': azon,
            'tool_input': dict({'command': parancs}, **egyeb)}
    if agent:
        adat['agent_id'] = agent
    return json.dumps(adat).encode('utf-8')


class KapuTeszt(unittest.TestCase):
    def setUp(self):
        self.ideiglenes = tempfile.TemporaryDirectory()
        self.mappa = self.ideiglenes.name
        self.ido = 1000.0
        self.n = 0

    def tearDown(self):
        self.ideiglenes.cleanup()

    def pre(self, parancs, **kw):
        return kapu.feldolgoz(bemenet(parancs, **kw), most=self.ido, mappa=self.mappa)

    def futtat(self, parancs, mp, post='PostToolUse', **kw):
        """Egy teljes hívás `mp` eltelt idővel; a PreToolUse kimenete."""
        self.n += 1
        kw['azon'] = 't%d' % self.n
        ki = self.pre(parancs, **kw)
        self.ido += mp
        kapu.feldolgoz(bemenet(parancs, esemeny=post, **kw), most=self.ido, mappa=self.mappa)
        return ki

    def bukik(self, parancs, **kw):
        ki = self.pre(parancs, **kw)
        self.assertIsNotNone(ki, parancs)
        self.assertEqual(ki['hookSpecificOutput']['permissionDecision'], 'deny')
        self.assertIn('gepsor_var.py', ki['hookSpecificOutput']['permissionDecisionReason'])
        self.assertIn('run_in_background', ki['hookSpecificOutput']['permissionDecisionReason'])

    def atmegy(self, parancs, **kw):
        self.assertIsNone(self.pre(parancs, **kw), parancs)

    def test_fo_session_atengedve(self):
        self.atmegy('sleep 9000', agent=None)

    def test_ket_rovid_varakozas_atmegy(self):
        self.assertIsNone(self.futtat('sleep 120', 120))
        self.assertIsNone(self.futtat('sleep 170; tail -5 x.log', 170))

    def test_tiz_perc_utan_elutasit(self):
        for _ in range(4):
            self.assertIsNone(self.futtat('sleep 150', 150))
        self.bukik('sleep 30')
        self.bukik('tail -f x.log')
        self.atmegy('ls -la')
        self.atmegy('sleep 2')

    def test_sikertelen_hivas_is_szamit(self):
        self.futtat('wait 123', 700, post='PostToolUseFailure')
        self.bukik('sleep 30')

    def test_ket_alagens_kulon(self):
        self.futtat('wait 123', 700, agent='a1')
        self.bukik('sleep 30', agent='a1')
        self.atmegy('sleep 30', agent='a2')

    def test_egyetlen_hosszu_sleep(self):
        for p in ('sleep 241', 'sleep 5m', 'sleep 1h', 'sleep 200 100', 'ssh gep "sleep 300; cat x"',
                  "ssh -i k.pem u@gep 'sleep 600'", 'ssh gep sleep 600', 'bash -lc "sleep 300"',
                  'cd /x && sleep 300', "ssh gep bash -s <<'EOF'\nsleep 300\nEOF", 'timeout 900 sleep 600',
                  'x=$(sleep 300)'):
            self.bukik(p)
        for p in ('Start-Sleep -Seconds 300', 'Start-Sleep 300', 'sleep 300', 'Start-Sleep -s 250; Get-Date'):
            self.bukik(p, eszkoz='PowerShell')
        self.atmegy('sleep 240')
        self.atmegy('Start-Sleep -Milliseconds 3000', eszkoz='PowerShell')

    def test_hatterhivas_atmegy(self):
        self.atmegy('sleep 9000', run_in_background=True)
        self.atmegy('nohup sleep 9000 > x.log 2>&1 &')

    def test_heredoc_es_uzenet_nem_szamit(self):
        self.atmegy("cat > j.md <<'EOF'\nsleep 300\ntail -f x\nEOF\nls")
        self.atmegy('git commit -m "F241: sleep 300 és wait tiltása"')
        self.atmegy('echo "sleep 300" && grep -n \'tail -f\' x.py')
        self.atmegy('ls # sleep 300')
        self.atmegy("git commit -m @'\nsleep 300\n'@", eszkoz='PowerShell')

    def test_nem_varakozas(self):
        self.atmegy('tail -n 20 x.log')
        self.atmegy('sleep 4')

    def test_ciklusban_rovid_sleep_varakozas(self):
        for p, eszkoz in (('while kill -0 5; do sleep 2; done', 'Bash'),
                          ('for i in 1 2 3; do echo; sleep 1; done', 'Bash'),
                          ('until [ -f x ]\ndo\n  sleep 3\ndone', 'Bash'),
                          ('while (-not (Test-Path x)) { Start-Sleep 2 }', 'PowerShell')):
            talalt = kapu.szamit(kapu.varakozasok(p, eszkoz == 'PowerShell'))
            self.assertEqual([t[2] for t in talalt], [True], p)
        self.assertEqual(kapu.szamit(kapu.varakozasok('for i in 1; do ls; done; sleep 2')), [])
        self.assertEqual(kapu.szamit(kapu.varakozasok('foreach ($i in 1) { ls }; Start-Sleep 2', True)), [])
        self.futtat('while kill -0 5; do sleep 2; done', 700)
        self.bukik('while kill -0 5; do sleep 2; done')

    def test_kuszob_kornyezetbol(self):
        os.environ['PARDES_VARAKOZAS_EGY_MP'] = '10'
        try:
            self.bukik('sleep 11')
        finally:
            del os.environ['PARDES_VARAKOZAS_EGY_MP']

    def test_serult_allapot_atenged(self):
        self.futtat('wait 1', 700)
        for nev in os.listdir(self.mappa):
            with open(os.path.join(self.mappa, nev), 'w', encoding='utf-8') as f:
                f.write('{nem json')
        self.atmegy('sleep 30')

    def test_rossz_bemenet_atmegy(self):
        for nyers in (b'', b'nem json', b'[]', b'{"agent_id":"a","tool_name":"Bash","tool_input":5}'):
            self.assertIsNone(kapu.feldolgoz(nyers, mappa=self.mappa))

    def test_folyamat_vegig(self):
        szkript = os.path.join(MAPPA, 'varakozas_or.py')
        kornyezet = dict(os.environ, PARDES_VARAKOZAS_MAPPA=self.mappa)
        e = subprocess.run([sys.executable, szkript], input=bemenet('sleep 300'), capture_output=True,
                           timeout=20, env=kornyezet)
        self.assertEqual(e.returncode, 0)
        self.assertEqual(json.loads(e.stdout.decode('utf-8'))['hookSpecificOutput']['permissionDecision'], 'deny')
        e = subprocess.run([sys.executable, szkript], input=b'\x00\x01', capture_output=True, timeout=20, env=kornyezet)
        self.assertEqual((e.returncode, e.stdout), (0, b''))


class FolytatasTeszt(unittest.TestCase):
    MOST = 1_800_000_000.0

    def setUp(self):
        self.t = tempfile.TemporaryDirectory()
        self.atirat = os.path.join(self.t.name, 'sid.jsonl')
        os.makedirs(os.path.join(self.t.name, 'sid', 'subagents'))

    def tearDown(self):
        self.t.cleanup()

    def alagens(self, tokenek=200000, kor=600, nev='a1b2', stop='end_turn', utana=()):
        ido = datetime.datetime.fromtimestamp(self.MOST - kor, datetime.timezone.utc).isoformat().replace('+00:00', 'Z')
        sor = {'type': 'assistant', 'timestamp': ido, 'message': {'role': 'assistant', 'model': 'claude-opus-5-6', 'stop_reason': stop, 'usage': {
            'input_tokens': 1000, 'cache_read_input_tokens': tokenek - 3000, 'cache_creation_input_tokens': 2000}}}
        with open(os.path.join(self.t.name, 'sid', 'subagents', 'agent-%s.jsonl' % nev), 'w', encoding='utf-8') as f:
            f.write(''.join(json.dumps(s) + '\n' for s in (sor,) + tuple(utana)))

    def kuld(self, cel='a1b2', uzenet='folytasd', agent=None):
        b = {'hook_event_name': 'PreToolUse', 'tool_name': 'SendMessage', 'transcript_path': self.atirat,
             'tool_input': {'to': cel, 'message': uzenet}}
        if agent:
            b['agent_id'] = agent
        return kapu.feldolgoz(json.dumps(b).encode('utf-8'), most=self.MOST)

    def test_regi_nagy_alagens_elutasitva(self):
        self.alagens()
        for agent in (None, 'masik'):
            ok = self.kuld(agent=agent)['hookSpecificOutput']
            self.assertEqual(ok['permissionDecision'], 'deny')
            self.assertIn('friss', ok['permissionDecisionReason'])
        self.assertIsNotNone(self.kuld(uzenet='folytasd\nfolytatás szándékos: x'))
        self.assertIsNotNone(self.kuld(uzenet='folytatás szándékos:'))

    def test_atenged(self):
        for tokenek, kor in ((150000, 600), (200000, 300), (50000, 9000), (400000, 10)):
            self.alagens(tokenek, kor)
            self.assertIsNone(self.kuld(), (tokenek, kor))
        self.alagens()
        self.assertIsNone(self.kuld(uzenet='folytatás szándékos: fél kész javítás\n…'))

    @staticmethod
    def sor(tipus, *blokkok):
        return {'type': tipus, 'message': {'role': tipus, 'content': list(blokkok)}}

    def hivas(self, nev):
        return self.sor('assistant', {'type': 'tool_use', 'id': 't1', 'name': nev, 'input': {}})

    def valasz(self, **k):
        return self.sor('user', dict({'type': 'tool_result', 'tool_use_id': 't1', 'content': 'ok'}, **k))

    def test_futo_alagens_atengedve(self):
        for stop, utana in (('tool_use', (self.hivas('Bash'),)), ('tool_use', (self.hivas('Bash'), self.valasz())),
                            (None, ()), ('end_turn', (self.sor('user', {'type': 'text', 'text': 'folytasd'}),)),
                            ('tool_use', (self.hivas('SubagentHandback'),)),
                            ('tool_use', (self.hivas('SubagentHandback'), self.valasz(is_error=True)))):
            self.alagens(stop=stop, utana=utana)
            self.assertIsNone(self.kuld(), (stop, utana))

    def hatter(self, valasz):
        return (self.hivas('Bash'), self.valasz(content=valasz), self.zaro())

    @staticmethod
    def zaro():
        return {'type': 'assistant', 'message': {'role': 'assistant', 'stop_reason': 'end_turn',
                                                 'content': [{'type': 'text', 'text': 'várok'}]}}

    @staticmethod
    def ertesites(azon, veg='<status>completed</status>', csatolmany=True):
        szoveg = '<task-notification>\n<task-id>%s</task-id>\n%s\n</task-notification>' % (azon, veg)
        if csatolmany:
            return {'type': 'attachment', 'attachment': {'type': 'queued_command', 'prompt': szoveg}}
        return {'type': 'user', 'message': {'role': 'user', 'content': szoveg}}

    INDITASOK = ('Command running in background with ID: b1x. Output is being written to: x',
                 'Command was moved to the background (ID: b1x) after running for 180s.',
                 'Command did not complete within its 120s timeout and was moved to the background (ID: b1x).',
                 'Command was manually backgrounded by user with ID: b1x.',
                 'Monitor started (task b1x, expires in 30m unless the source ends first)',
                 'Async agent launched successfully. (internal)\nagentId: b1x (internal ID)',
                 '{"success":true,"message":"Resuming agent b1x","resumedAgentId":"b1x"}')

    def test_fuggo_hatterfutas_atengedve(self):
        for indul in self.INDITASOK:
            self.alagens(utana=self.hatter(indul))
            self.assertIsNone(self.kuld(), indul)
        # egy Monitor köztes eseménye és egy másik feladat lezárása nem zár le
        for koztes in (self.ertesites('b1x', '<event>ready</event>'), self.ertesites('mas')):
            self.alagens(utana=self.hatter(self.INDITASOK[4]) + (koztes, self.zaro()))
            self.assertIsNone(self.kuld(), koztes)

    def test_fuggo_hatterfutas_a_farok_elott(self):
        toltelek = {'type': 'attachment', 'attachment': {'type': 'x', 'adat': 'x' * 700000}}
        self.alagens(utana=self.hatter(self.INDITASOK[0]) + (toltelek, self.zaro()))
        self.assertIsNone(self.kuld())

    def test_lezart_hatterfutas_utan_elutasitva(self):
        for lezaro in (self.ertesites('b1x'), self.ertesites('b1x', csatolmany=False),
                       self.ertesites('b1x', '<status>killed</status>'),
                       self.ertesites('b1x', '<event>[Monitor expired after 10m with no events.]</event>')):
            self.alagens(utana=self.hatter(self.INDITASOK[0]) + (lezaro, self.zaro()))
            self.assertIsNotNone(self.kuld(), lezaro)
        self.alagens(utana=self.hatter(self.INDITASOK[0]) + (
            self.hivas('TaskStop'), self.valasz(content='{"message":"Successfully stopped task: b1x (x)"}'), self.zaro()))
        self.assertIsNotNone(self.kuld())

    def test_befejezett_alagens_elutasitva(self):
        for utana in ((self.hivas('SubagentHandback'), self.valasz()),
                      (self.sor('user', {'type': 'text', 'text': '[Request interrupted by user]'}),),
                      ({'type': 'attachment'},)):
            self.alagens(utana=utana)
            self.assertIsNotNone(self.kuld(), utana)

    def test_mas_session_nev_hianyzo_es_serult_atirat(self):
        self.alagens(nev='local_abc')
        self.alagens()
        for cel in ('local_abc', 'worker', 'worker [3fa9c1]', '../a1b2', 'nincs', '', None):
            self.assertIsNone(self.kuld(cel), cel)
        with open(os.path.join(self.t.name, 'sid', 'subagents', 'agent-a1b2.jsonl'), 'w', encoding='utf-8') as f:
            f.write('{nem json\n')
        self.assertIsNone(self.kuld())


if __name__ == '__main__':
    unittest.main(verbosity=1)
