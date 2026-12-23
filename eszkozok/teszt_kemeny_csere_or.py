#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""teszt_kemeny_csere_or.py -- az 500 ezres kényszercsere (eszkozok/kemeny_csere_or.py) minden ága, a kapcsoló mindkét állásában.
Futtatás: python eszkozok/teszt_kemeny_csere_or.py"""
import json
import os
import subprocess
import sys
import tempfile
import unittest

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import inditas_fugges_or as ifo  # noqa: E402
import kemeny_csere_or as kc  # noqa: E402
import kontextus_figyelo as kf  # noqa: E402

GYOKER = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KAP = 'Kapitány (próba) · indult 2026-12-23 10:00'
GAZDA = 'Gazda (241 KI1) · indult 2026-12-23 10:00'
UTOD = 'local_11111111-2222-3333-4444-555555555555'
SM = 'mcp__ccd_session_mgmt__'
VALTOZOK = (kf.KUSZOB_VALTOZO, kf.ABLAK_VALTOZO, kf.KENYSZER_VALTOZO)


def valasz(cim, sid=UTOD, nev='utod-1'):
    return [{'type': 'text', 'text': 'Started session "%s" (session_id: %s, name: %s). It runs on its own.' % (cim, sid, nev)}]


class Alap(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.TemporaryDirectory()
        self.d = self.t.name
        self.regi = (kf.ALLAPOT_MAPPA, kf.KAPU_MODOK, kc.push_or.aktualis_ag, {k: os.environ.pop(k, None) for k in VALTOZOK})
        kf.ALLAPOT_MAPPA = self.d
        os.environ[kf.ABLAK_VALTOZO] = '1M'
        self.kapcsolo('bukik')
        self.ag = 'claude/proba'
        kc.push_or.aktualis_ag = lambda wd: self.ag

    def tearDown(self):
        kf.ALLAPOT_MAPPA, kf.KAPU_MODOK, kc.push_or.aktualis_ag, env = self.regi
        for k, v in env.items():
            os.environ.pop(k, None)
            if v is not None:
                os.environ[k] = v
        self.t.cleanup()

    def kapcsolo(self, mod):
        kf.KAPU_MODOK = os.path.join(self.d, 'kapu_modok.tsv')
        with open(kf.KAPU_MODOK, 'w', encoding='utf-8') as f:
            f.write('# megjegyzés\nkapcsolo\tmod\tmeddig\tszerkeszto_szava\tdatum\nhash_or\tbukik\tx\ty\tz\n')
            if mod:
                f.write('kemeny_csere\t%s\tx\ty\tz\n' % mod)

    def atirat(self, tokenek, cimek=(KAP,), uzenetek=('Szia',)):
        p = os.path.join(self.d, 'atirat.jsonl')
        sorok = [{'type': 'custom-title', 'customTitle': c, 'sessionId': 's'} for c in cimek]
        sorok += [u if isinstance(u, dict) else {'type': 'user', 'message': {'role': 'user', 'content': u}} for u in uzenetek]
        if tokenek:
            sorok.append({'type': 'assistant', 'message': {'role': 'assistant', 'model': 'claude-opus-5-6',
                                                           'usage': {'input_tokens': 1000, 'cache_read_input_tokens': tokenek - 1000}}})
        with open(p, 'w', encoding='utf-8') as f:
            f.write(''.join(json.dumps(s, ensure_ascii=False, separators=(',', ':')) + '\n' for s in sorok))
        return p

    def hook(self, esemeny, tokenek, eszkoz=None, be=None, cimek=(KAP,), sid='s1', uzenetek=('Szia',), **tobbi):
        b = {'hook_event_name': esemeny, 'session_id': sid, 'cwd': self.d, 'transcript_path': self.atirat(tokenek, cimek, uzenetek)}
        if eszkoz:
            b.update(tool_name=eszkoz, tool_input=be or {})
        b.update(tobbi)
        ki = kc.feldolgoz(json.dumps(b, ensure_ascii=False).encode('utf-8'))
        return json.loads(ki)['hookSpecificOutput'] if ki else None

    def pre(self, tokenek, eszkoz, be=None, **k):
        ki = self.hook('PreToolUse', tokenek, eszkoz, be, **k)
        if ki:
            self.assertEqual(ki['permissionDecision'], 'deny')
        return ki and ki['permissionDecisionReason']

    def post(self, eszkoz, be, v, tokenek=310000, **k):
        self.assertIsNone(self.hook('PostToolUse', tokenek, eszkoz, be, tool_response=v, **k))

    def inditas(self, cim=KAP, prompt=kc.MINTA_PROMPT, **k):
        return dict({'title': cim, 'prompt': prompt, 'initiation': 'user_asked'}, **k)

    def van_utod(self, **k):
        self.post(kc.INDITAS, self.inditas(), valasz(KAP), **k)


class Hatar(Alap):
    def test_299_300_499_500(self):
        for cim in (KAP, GAZDA):
            for tokenek, tilt in ((299000, False), (300000, False), (499999, False), (500000, True), (900000, True)):
                ki = self.pre(tokenek, 'Bash', {'command': 'ls'}, cimek=(cim,))
                self.assertEqual(bool(ki), tilt, (cim, tokenek))
        self.assertIn('500 ezer', self.pre(500000, 'Agent', {}))

    def test_kapcsolo_ki_es_hianyzo_sor(self):
        for mod in ('figyelmeztet', None):
            self.kapcsolo(mod)
            self.van_utod()
            self.assertFalse(os.path.exists(kc.allapot_fajl('s1')))
            self.assertIsNone(self.pre(900000, 'Bash', {'command': 'ls'}))
            self.assertIsNone(self.pre(100000, kc.INDITAS, self.inditas()))
            self.assertIsNone(self.hook('UserPromptSubmit', 900000, prompt='x'))
            self.assertIsNone(self.pre(1000, 'Write', {'file_path': 'a'}, uzenetek=(kc.MINTA_PROMPT,)))
        kf.KAPU_MODOK = os.path.join(self.d, 'nincs.tsv')
        self.assertIsNone(self.pre(900000, 'Bash', {'command': 'ls'}))

    def test_szerep_nelkul_alagens_hiba(self):
        be = {'command': 'ls'}
        self.assertIsNone(self.pre(900000, 'Bash', be, cimek=()))
        self.assertIsNone(self.pre(900000, 'Bash', be, cimek=('Bevételi modell',)))
        self.assertIsNone(self.pre(900000, 'Bash', be, agent_id='a1'))
        self.assertIsNone(self.pre(None, 'Bash', be))
        self.assertIsNone(self.pre(900000, 'Bash', be, transcript_path=os.path.join(self.d, 'nincs.jsonl')))
        for rossz in (b'', b'nem json', b'[]', b'{"hook_event_name":"PreToolUse","tool_name":"Bash","tool_input":3}'):
            self.assertIsNone(kc.feldolgoz(rossz))

    def test_atnevezes_nem_kiskapu(self):
        self.assertIsNotNone(self.pre(500000, 'Bash', {'command': 'ls'}, cimek=(KAP, 'Beszélgetés')))
        self.assertIsNotNone(self.pre(500000, SM + 'set_session_title', {'title': 'Más'}))
        # más session (fork) örökölt címe nem számít
        p = self.atirat(1000, ())
        with open(p, 'w', encoding='utf-8') as f:
            for s, c in (('regi', KAP), ('uj', 'Beszélgetés')):
                f.write(json.dumps({'type': 'custom-title', 'customTitle': c, 'sessionId': s}, ensure_ascii=False) + '\n')
        self.assertIsNone(kc.szerep(p))

    def test_kuszob_valtozo(self):
        os.environ[kf.KENYSZER_VALTOZO] = '350000'
        self.assertIsNotNone(self.pre(350000, 'Bash', {'command': 'ls'}))
        for hibas in ('abc', '-1', '0'):
            os.environ[kf.KENYSZER_VALTOZO] = hibas
            self.assertEqual(kc.kemeny_kuszob(), 500000)


class Kapitany(Alap):
    def test_engedett_es_tiltott(self):
        j = os.path.join(self.d, 'side-session-notes', 'local_x', 'atado.md')
        for e, be in (('Read', {'file_path': j}), ('Write', {'file_path': j}), ('Edit', {'file_path': 'naplok/F241_kapitany_atado_2026-12-23.md'}),
                      ('SendMessage', {'to': 'x', 'message': 'y'}), (SM + 'send_message', {'session_id': 'x', 'message': 'y'}),
                      ('TaskStop', {}), ('CronDelete', {}), ('mcp__ccd_turn__wrap_up', {}), ('mcp__ccd_turn__update_plan', {}),
                      ('ToolSearch', {'query': 'select:SendMessage'}), (kc.INDITAS, self.inditas()), (kc.INDITAS, {'proposal_id': 'p1'})):
            self.assertIsNone(self.pre(500000, e, be), e)
        for e, be in (('Read', {'file_path': 'CLAUDE.md'}), ('Write', {'file_path': 'naplok/masik.md'}), ('Read', {}),
                      ('Write', {'file_path': os.path.join(self.d, 'side-session-notes', '..', 'kod.py')}),
                      ('Bash', {'command': 'git status'}), ('PowerShell', {'command': 'ls'}), ('Agent', {}), ('Skill', {}), ('Grep', {}),
                      ('Workflow', {}), (SM + 'list_sessions', {}), (kc.INDITAS, self.inditas(cim=GAZDA)),
                      (kc.INDITAS, self.inditas(prompt='alap: indulj'))):
            self.assertIsNotNone(self.pre(500000, e, be), (e, be))

    def test_utod_nelkul_beillesztheto_szoveg(self):
        ki = self.pre(500000, 'Bash', {'command': 'ls'})
        self.assertIn(kc.MINTA_PROMPT, ki)
        self.assertIn('--utod', ki)
        # az elutasított indítás promptja a beilleszthető szöveg
        sajat = 'alap: saját\n' + kc.KESZENLETI_MONDAT
        self.assertIsNone(self.pre(500000, kc.INDITAS, self.inditas(prompt=sajat)))
        self.post(kc.INDITAS, self.inditas(prompt=sajat), 'Not started: The user is working over Remote Control')
        self.assertIn(sajat, self.pre(500000, 'Bash', {'command': 'ls'}))
        self.assertIn(sajat, self.hook('UserPromptSubmit', 500000, prompt='x')['additionalContext'])

    def test_userpromptsubmit(self):
        self.assertIsNone(self.hook('UserPromptSubmit', 299000, prompt='x'))
        for _ in range(2):   # minden üzenetnél újra
            self.assertIn('NINCS KÉSZENLÉTI UTÓD', self.hook('UserPromptSubmit', 300000, prompt='x')['additionalContext'])
        self.assertIsNone(self.hook('UserPromptSubmit', 400000, prompt='x', cimek=(GAZDA,), sid='g'))
        self.van_utod()
        self.assertIsNone(self.hook('UserPromptSubmit', 499000, prompt='x'))
        self.assertIn(UTOD, self.hook('UserPromptSubmit', 500000, prompt='x')['additionalContext'])

    def test_egy_utod_es_lezaras(self):
        self.assertIn('nem előbb', self.pre(299000, kc.INDITAS, self.inditas()))
        self.assertIsNone(self.pre(300000, kc.INDITAS, self.inditas()))
        self.assertIn('önálló sorként', self.pre(300000, kc.INDITAS, self.inditas(prompt='Várj a kapitány jelére.')))
        self.assertIsNone(self.pre(100000, kc.INDITAS, self.inditas(prompt='alap: önálló kapitány, nem utód')))
        self.van_utod()
        for tokenek in (310000, 500000):
            self.assertIn(UTOD, self.pre(tokenek, kc.INDITAS, self.inditas()))
        self.assertIsNotNone(self.pre(500000, kc.INDITAS, {'proposal_id': 'p1'}))
        self.post(SM + 'archive_session', {'session_id': UTOD}, 'Session not archived: it is still working')
        self.assertIsNotNone(self.pre(310000, kc.INDITAS, self.inditas()))
        self.post(SM + 'archive_session', {'session_id': UTOD}, 'Archived.')
        self.assertIsNone(self.pre(310000, kc.INDITAS, self.inditas()))

    def test_kartyarol_indult(self):
        self.assertIsNone(self.pre(310000, kc.INDITAS, self.inditas(initiation='own_initiative')))
        self.post(kc.INDITAS, {'proposal_id': 'p1'}, valasz(KAP))
        self.assertEqual(kc.allapot('s1')['utodok']['kapitany']['id'], UTOD)

    def test_kezi_feljegyzes(self):
        s = os.path.abspath(kc.__file__).replace('\\', '/')
        self.assertIsNone(self.pre(500000, 'Bash', {'command': 'python "%s" --utod %s' % (s, UTOD)}))
        self.assertIn(UTOD, self.pre(500000, 'Bash', {'command': 'ls'}))
        self.assertIn('Már van', self.pre(500000, 'Bash', {'command': 'python "%s" --utod local_masik' % s}))
        self.assertIsNone(self.pre(500000, 'PowerShell', {'command': 'python "%s" --utod-torles' % s}))
        self.assertIn('Nincs feljegyzett', self.pre(500000, 'Bash', {'command': 'ls'}))
        for p in ('python "%s" --utod %s; ls' % (s, UTOD), 'python mas.py --utod ' + UTOD, 'python "%s" --utod %s\nls' % (s, UTOD)):
            self.assertIsNotNone(self.pre(500000, 'Bash', {'command': p}), p)

    def test_jel_utan_csak_tovabbitas(self):
        self.van_utod()
        j = {'file_path': os.path.join(self.d, 'side-session-notes', 'a.md')}
        siker = {'success': True, 'message': 'Message delivered'}
        self.post('SendMessage', {'to': UTOD, 'message': 'még várj'}, siker)
        self.post('SendMessage', {'to': UTOD, 'message': 'ÁTVÉTEL: x'}, {'success': False, 'message': 'nem ment el'})
        self.post('SendMessage', {'to': 'local_mas', 'message': 'ÁTVÉTEL: x'}, siker)
        self.assertIsNone(self.pre(500000, 'Write', j))
        self.post('SendMessage', {'to': 'utod-1', 'message': 'ÁTVÉTEL: az átadó: x.md'}, siker)
        for e, be in (('Write', j), ('TaskStop', {}), (kc.INDITAS, self.inditas()), ('SendMessage', {'to': 'local_g', 'message': 'dolgozz'})):
            self.assertIsNotNone(self.pre(500000, e, be), e)
        self.assertIsNone(self.pre(500000, 'SendMessage', {'to': UTOD, 'message': 'továbbítom: …'}))
        self.assertIsNone(self.pre(500000, 'SendMessage', {'to': 'local_g', 'message': 'Az új cím: ' + UTOD}))

    def test_minta_atmegy_a_tobbi_kapun(self):
        self.assertIsNone(ifo.vizsgal(kc.MINTA_PROMPT))
        self.assertLess(len(kc.MINTA_PROMPT), ifo.PROMPT_MAX)
        self.assertEqual(kc.KESZENLET, ifo.KESZENLET)
        self.assertTrue(kc.KESZENLETI_SOR.search(kc.MINTA_PROMPT))
        with open(os.path.join(GYOKER, '.claude', 'commands', 'csere.md'), encoding='utf-8') as f:
            self.assertIn(kc.KESZENLETI_MONDAT, f.read())


class Gazda(Alap):
    def g(self, eszkoz, be, tokenek=500000):
        return self.pre(tokenek, eszkoz, be, cimek=(GAZDA,), sid='g')

    def test_mentes(self):
        for p in ('git status', 'git add -A && git commit -F uzenet.txt', 'git -c i18n.commitEncoding=UTF-8 commit -F "a b.txt"',
                  'cd D:/x && git push -u origin claude/proba 2>&1', 'git -C D:/x log --oneline -5; git diff --stat'):
            self.assertIsNone(self.g('Bash', {'command': p}), p)
        for p in ('ls', 'git reset --hard', 'git add . && python x.py', 'git log | head', 'git log $(rm x)', 'git diff > ki.txt',
                  'git -c core.sshCommand=x push', 'git commit --no-verify -F u', 'git diff --output=x', 'git log & ls', 'cd /x', ''):
            self.assertIsNotNone(self.g('Bash', {'command': p}), p)
        self.ag = 'main'
        self.assertIsNotNone(self.g('Bash', {'command': 'git commit -F u'}))
        self.assertIsNone(self.g('Bash', {'command': 'git status'}))

    def test_atado_jel_es_inditas(self):
        self.assertIsNone(self.g('Write', {'file_path': 'naplok/f241_atado_2026-12-23.md'}))
        self.assertIsNone(self.g('Write', {'file_path': os.path.join(self.d, 'scratchpad', 'uzenet.txt')}))
        self.assertIsNotNone(self.g('Write', {'file_path': 'eszkozok/x.py'}))
        self.assertIn('CSERE KELL', self.g('Edit', {'file_path': 'eszkozok/x.py'}))
        self.assertIsNotNone(self.g(kc.INDITAS, self.inditas()))
        self.assertIn('UTÓD KELL', self.g(kc.INDITAS, self.inditas(cim=GAZDA + ' (4f5f579f után)'), 310000))
        self.post('SendMessage', {'to': 'local_k', 'message': 'CSERE KELL (KI1): átadó x.md'}, {'success': True}, cimek=(GAZDA,), sid='g')
        self.assertIsNotNone(self.g('Bash', {'command': 'git status'}))
        self.assertIsNone(self.g('SendMessage', {'to': 'local_k', 'message': 'x'}))

    def test_kapitany_inditja_gazdankent_egyet(self):
        cim = GAZDA + ' (4f5f579f után)'
        self.assertIsNone(self.pre(100000, kc.INDITAS, self.inditas(cim=cim)))
        self.post(kc.INDITAS, self.inditas(cim=cim), valasz(cim))
        self.assertIn('--gazda 4f5f579f', self.pre(100000, kc.INDITAS, self.inditas(cim=cim)))
        self.assertIsNone(self.pre(100000, kc.INDITAS, self.inditas(cim=GAZDA + ' (aaaaaaaa után)')))
        self.assertIsNone(self.pre(310000, kc.INDITAS, self.inditas()))   # a kapitány saját utódja külön hely
        # a tervlépések készenléti gazdája (terv_futtat.py --keszenlet) nem utód
        lepes = 'alap: x\nVárj a kapitány jelére; addig csak olvasol.'
        self.assertIsNone(self.pre(100000, kc.INDITAS, self.inditas(cim=GAZDA, prompt=lepes)))
        self.assertIsNotNone(self.pre(500000, kc.INDITAS, self.inditas(cim=GAZDA + ' (bbbbbbbb után)')))


class Keszenlet(Alap):
    def k(self, eszkoz, be, uzenetek, sid='u', **t):
        return self.pre(50000, eszkoz, be, uzenetek=uzenetek, sid=sid, **t)

    def test_atvetelig_csak_olvas(self):
        elso = ('Background:\nx\n\n' + kc.MINTA_PROMPT,)
        for e, be in (('Write', {'file_path': 'a'}), ('Edit', {'file_path': 'a'}), (kc.INDITAS, self.inditas(cim=GAZDA)),
                      ('Bash', {'command': 'cd x && git commit -F u'}), ('PowerShell', {'command': 'git -C "a b" push'}),
                      ('Bash', {'command': 'gh pr merge 1'})):
            self.assertIn('Készenléti utód vagy', self.k(e, be, elso) or '', e)
        for e, be in (('Read', {'file_path': 'a'}), ('Bash', {'command': 'git log --oneline'}), ('Bash', {'command': 'git status'}),
                      ('SendMessage', {'to': 'x', 'message': 'kész vagyok'})):
            self.assertIsNone(self.k(e, be, elso), e)
        self.assertIsNone(self.k('Write', {'file_path': 'a'}, elso, agent_id='a'))
        varj = elso + ('<cross-session-message from="x">\nAz átvételig várj.\n</cross-session-message>',)
        self.assertIsNotNone(self.k('Write', {'file_path': 'a'}, varj))
        eszkozvalasz = {'type': 'user', 'message': {'role': 'user', 'content': [{'type': 'tool_result', 'content': 'ÁTVÉTEL'}]}}
        self.assertIsNotNone(self.k('Write', {'file_path': 'a'}, elso + (eszkozvalasz,)))
        sorban = {'type': 'attachment', 'attachment': {'type': 'queued_command', 'prompt': '<cross-session-message from="x">\nÁTVÉTEL: a.md'}}
        for i, jel in enumerate(('<cross-session-message from="x">\nÁTVÉTEL: a.md\n</cross-session-message>', 'Vedd át most', sorban)):
            self.assertIsNone(self.k('Write', {'file_path': 'a'}, elso + (jel,), sid='u%d' % i))
        self.assertIsNone(self.k('Write', {'file_path': 'a'}, elso, sid='u0'))   # az átvétel az állapotban marad

    def test_mas_session_nem_erintett(self):
        for u in ('Szia', 'Várj a kapitány jelére; addig csak olvasol.', 'A hook ezt keresi: „%s”' % kc.KESZENLETI_MONDAT):
            self.assertIsNone(self.k('Write', {'file_path': 'a'}, (u,)), u)


class Bekotes(Alap):
    def test_settings(self):
        with open(os.path.join(GYOKER, '.claude', 'settings.json'), encoding='utf-8') as f:
            h = json.load(f)['hooks']

        def illesztok(esemeny):
            return [b.get('matcher') for b in h[esemeny] if any('kemeny_csere_or.py' in x['command'] for x in b['hooks'])]
        self.assertEqual(illesztok('PreToolUse'), ['*'])
        self.assertEqual(illesztok('UserPromptSubmit'), [None])
        self.assertEqual(set(illesztok('PostToolUse')[0].split('|')), {kc.INDITAS} | set(kc.UZENOK) | set(kc.LEZAROK))

    def test_folyamatkent(self):
        """Valódi folyamat, közvetlen bemenettel: 0-s kilépés, érvénytelen bemenetnél üres kimenet."""
        for be in (b'', b'nem json', json.dumps({'hook_event_name': 'PreToolUse'}).encode()):
            r = subprocess.run([sys.executable, os.path.abspath(kc.__file__)], input=be, capture_output=True)
            self.assertEqual((r.returncode, r.stdout), (0, b''), r.stderr)


if __name__ == '__main__':
    unittest.main()
