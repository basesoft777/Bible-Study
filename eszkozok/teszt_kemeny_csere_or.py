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
import terv_futtat as T  # noqa: E402

GYOKER = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KAP = 'Kapitány (próba) · indult 2026-12-23 10:00'
UKAP = 'Kapitány (próba) · indult 2026-12-23 14:00 (57acad8d után)'
GAZDA = 'Gazda (241 KI1) · indult 2026-12-23 10:00'
UGAZDA = GAZDA + ' (4f5f579f után)'
GAZDA_PROMPT = 'alap: x\nSzerep: gazda\n' + kc.KESZENLETI_MONDAT   # a gazda-utódé (csere.md „Csere-utód”)
UTOD = 'local_11111111-2222-3333-4444-555555555555'
SM = 'mcp__ccd_session_mgmt__'
HOST = 'CLAUDE_CODE_HOST_SESSION_ID'
VALTOZOK = (kf.KUSZOB_VALTOZO, kf.ABLAK_VALTOZO, kf.KENYSZER_VALTOZO, HOST)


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
        self.regi_mentendo = getattr(kc, 'van_mentendo', None)
        kc.van_mentendo = lambda wd: False   # mérten tiszta, feltöltött munkafa; az E2 próbái maguk állítják

    def tearDown(self):
        kc.van_mentendo = self.regi_mentendo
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

    def inditas(self, cim=UKAP, prompt=None, **k):
        prompt = prompt or (kc.MINTA_PROMPT if kc.sz.kapitany_e(cim) else GAZDA_PROMPT)
        return dict({'title': cim, 'prompt': prompt, 'initiation': 'user_asked'}, **k)

    def van_utod(self, **k):
        self.post(kc.INDITAS, self.inditas(), valasz(UKAP), **k)
        self.levalaszt(**k)

    def levalaszt(self, **k):
        self.post(kc.DETACH, {'session_id': UTOD}, 'Detached.', **k)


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
            self.assertEqual(kc.allapot('s1'), {'utodok': {}})
            self.assertIsNone(self.pre(900000, 'Bash', {'command': 'ls'}))
            self.assertIsNone(self.pre(100000, kc.INDITAS, self.inditas()))
            self.assertIsNone(self.hook('UserPromptSubmit', 900000, prompt='x'))
            self.assertIsNone(self.pre(1000, 'Write', {'file_path': 'a'}, cimek=(UGAZDA,), uzenetek=(GAZDA_PROMPT,)))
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
                      ('Workflow', {}), (SM + 'archive_session', {}), (kc.INDITAS, self.inditas(cim=GAZDA)),
                      (kc.INDITAS, self.inditas(cim=KAP, prompt='alap: indulj'))):
            self.assertIsNotNone(self.pre(500000, e, be), (e, be))

    def test_utod_nelkul_beillesztheto_szoveg(self):
        ki = self.pre(500000, 'Bash', {'command': 'ls'})
        self.assertIn(kc.MINTA_PROMPT, ki)
        self.assertIn('--utod', ki)
        # az elutasított indítás promptja a beilleszthető szöveg
        sajat = 'alap: saját\n' + kc.UTOD_MONDAT
        self.assertIsNone(self.pre(500000, kc.INDITAS, self.inditas(prompt=sajat)))
        self.post(kc.INDITAS, self.inditas(prompt=sajat), 'Not started: The user is working over Remote Control')
        self.assertIn(sajat, self.pre(500000, 'Bash', {'command': 'ls'}))
        self.assertIn(sajat, self.hook('UserPromptSubmit', 500000, prompt='x')['additionalContext'])

    def test_userpromptsubmit(self):
        self.assertIsNone(self.hook('UserPromptSubmit', 299000, prompt='x'))
        for _ in range(2):   # minden üzenetnél újra
            self.assertIn('NINCS UTÓD', self.hook('UserPromptSubmit', 300000, prompt='x')['additionalContext'])
        self.assertIsNone(self.hook('UserPromptSubmit', 400000, prompt='x', cimek=(GAZDA,), sid='g'))
        self.van_utod()
        self.assertIsNone(self.hook('UserPromptSubmit', 499000, prompt='x'))
        self.assertIn(UTOD, self.hook('UserPromptSubmit', 500000, prompt='x')['additionalContext'])

    def test_egy_utod_es_lezaras(self):
        self.assertIn('nem előbb', self.pre(299000, kc.INDITAS, self.inditas()))
        self.assertIsNone(self.pre(300000, kc.INDITAS, self.inditas()))
        self.assertIn('önálló sorként', self.pre(300000, kc.INDITAS, self.inditas(cim=UGAZDA, prompt='Várj a kapitány jelére.')))
        self.assertIsNone(self.pre(100000, kc.INDITAS, self.inditas(cim=KAP, prompt='alap: önálló kapitány, nem utód')))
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
        self.post(kc.INDITAS, {'proposal_id': 'p1'}, valasz(UKAP))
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
        for e, be in (('Write', j), ('CronDelete', {}), (kc.INDITAS, self.inditas()), ('SendMessage', {'to': 'local_g', 'message': 'dolgozz'})):
            self.assertIsNotNone(self.pre(500000, e, be), e)
        self.assertIsNone(self.pre(500000, 'SendMessage', {'to': UTOD, 'message': 'továbbítom: …'}))
        self.assertIsNone(self.pre(500000, 'SendMessage', {'to': 'local_g', 'message': 'Az új cím: ' + UTOD}))

    def test_minta_atmegy_a_tobbi_kapun(self):
        self.assertIsNone(ifo.vizsgal(kc.MINTA_PROMPT))
        self.assertLess(len(kc.MINTA_PROMPT), ifo.PROMPT_MAX)
        self.assertEqual(kc.KESZENLET, ifo.KESZENLET)
        self.assertNotIn(kc.KESZENLET, kc.MINTA_PROMPT)
        self.assertTrue(kc.KESZENLETI_SOR.search(GAZDA_PROMPT))
        with open(os.path.join(GYOKER, '.claude', 'commands', 'csere.md'), encoding='utf-8') as f:
            szoveg = f.read()
        self.assertIn(kc.MINTA_PROMPT, szoveg)
        self.assertIn(kc.KESZENLETI_MONDAT, szoveg)   # a gazda-utód sora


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
        return self.pre(50000, eszkoz, be, cimek=(UGAZDA,), uzenetek=uzenetek, sid=sid, **t)

    def test_atvetelig_csak_olvas(self):
        elso = ('Background:\nx\n\n' + GAZDA_PROMPT,)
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
        fej = '<cross-session-message from="local_abc" from-name="%s">\nÁTVÉTEL: a.md\n</cross-session-message>' % KAP
        sorban = {'type': 'attachment', 'attachment': {'type': 'queued_command', 'prompt': fej}}
        for i, jel in enumerate((fej, 'Vedd át most', sorban)):
            self.assertIsNone(self.k('Write', {'file_path': 'a'}, elso + (jel,), sid='u%d' % i))
        self.assertIsNone(self.k('Write', {'file_path': 'a'}, elso, sid='u0'))   # az átvétel az állapotban marad

    def test_mas_session_nem_erintett(self):
        for u in ('Szia', 'Várj a kapitány jelére.', 'A hook ezt keresi: „%s”' % kc.KESZENLETI_MONDAT):
            self.assertIsNone(self.k('Write', {'file_path': 'a'}, (u,)), u)


class KapitanyUtod(Alap):
    # a szerkesztő, 2026-12-27: „az utódnak nem kell várnia átvétel üzenetre , eztc töröld”
    IRASOK = (('Write', {'file_path': 'a'}), ('Edit', {'file_path': 'a'}), ('Bash', {'command': 'git commit -F u'}),
              ('PowerShell', {'command': 'git push'}), ('Bash', {'command': 'gh pr merge 1'}), (kc.INDITAS, {'title': 'Mérő', 'prompt': 'mérj'}))

    def test_az_elso_lepesetol_irhat(self):
        for prompt in (kc.MINTA_PROMPT, GAZDA_PROMPT):   # a régi, várakozó mintával indult kapitányt sem tartja a hook
            for e, be in self.IRASOK + (('Agent', {}),):
                self.assertIsNone(self.pre(50000, e, be, cimek=(UKAP,), sid='u', uzenetek=(prompt,)), e)

    def test_a_gazda_utod_jel_nelkul_nem(self):
        jel = '<cross-session-message from="local_abc" from-name="%s">\nÁTVÉTEL: a.md\n</cross-session-message>' % KAP
        for i, (cim, prompt) in enumerate(((UGAZDA, GAZDA_PROMPT), (GAZDA, 'alap: x\n' + T.KESZENLET_SOR), (GAZDA, GAZDA_PROMPT))):
            for e, be in self.IRASOK:
                self.assertIn('Készenléti utód vagy', self.pre(50000, e, be, cimek=(cim,), sid='g%d' % i, uzenetek=(prompt,)) or '', (cim, e))
            self.assertIsNone(self.pre(50000, 'Write', {'file_path': 'a'}, cimek=(cim,), sid='g%d' % i, uzenetek=(prompt, jel)))

    def test_az_elodot_az_utod_indulasa_nem_zarja(self):
        self.van_utod()
        self.assertEqual(kc.allapot('s1')['utodok']['kapitany']['id'], UTOD)
        for tokenek in (310000, 499999):
            for e, be in self.IRASOK + (('Agent', {}), ('Workflow', {}), (kc.INDITAS, self.inditas(cim=UGAZDA))):
                self.assertIsNone(self.pre(tokenek, e, be), e)
        self.assertIsNotNone(self.pre(500000, 'Agent', {}))

    def test_500_ezernel_jel_nelkul_lezarhat(self):
        self.van_utod()
        for ki in (self.pre(500000, 'Agent', {}), self.hook('UserPromptSubmit', 500000, prompt='x')['additionalContext']):
            self.assertIn(UTOD, ki)
            self.assertIn('jelre nem vár', ki)
            self.assertNotIn('ÁTVÉTEL', ki)
        for e, be in (('SendMessage', {'to': UTOD, 'message': 'továbbítom: x'}), ('TaskStop', {}), ('mcp__ccd_turn__wrap_up', {}),
                      (SM + 'detach_session', {}), ('Write', {'file_path': 'naplok/f241_atado_2026-12-27.md'})):
            self.assertIsNone(self.pre(500000, e, be), e)

    def test_varakozo_sor_a_promptban_elutasitva(self):
        for cim in (UKAP, KAP):
            self.assertIn('jelre nem vár', self.pre(310000, kc.INDITAS, self.inditas(cim=cim, prompt=GAZDA_PROMPT)) or '')
        self.assertIsNone(self.pre(100000, kc.INDITAS, self.inditas(cim=KAP + ' (kiadas után)', prompt='alap: x')))   # nem session-azonosító

    def test_mintabriefrol_cimbeli_azonosito_nelkul_is_felismeri(self):
        for host in (None, 'local_57acad8d-0c1f'):
            if host:
                os.environ[HOST] = host
            for i, prompt in enumerate((kc.MINTA_PROMPT, 'alap: x\nCsere-utód vagy, jelre nem vársz.')):
                sid, be = 's%s%d' % (bool(host), i), self.inditas(cim=KAP, prompt=prompt)
                self.assertIn('nem előbb', self.pre(100000, kc.INDITAS, be, sid=sid) or '')
                self.assertIsNone(self.pre(310000, kc.INDITAS, be, sid=sid))
                self.post(kc.INDITAS, be, valasz(KAP), sid=sid)
                self.levalaszt(sid=sid)
                self.assertEqual(kc.allapot(sid)['utodok']['kapitany']['id'], UTOD)
                self.assertIn('Már van', self.pre(310000, kc.INDITAS, be, sid=sid) or '')

    def test_masik_kapitany_utodja_nem_a_hivoe(self):
        os.environ[HOST] = 'local_57acad8d-0c1f'
        idegen = 'Kapitány (másik) · indult 2026-12-27 14:00 (cccccccc után)'
        for prompt in ('alap: x', kc.MINTA_PROMPT):
            be = self.inditas(cim=idegen, prompt=prompt)
            for tokenek in (100000, 310000):
                self.assertIsNone(self.pre(tokenek, kc.INDITAS, be))
            self.post(kc.INDITAS, be, valasz(idegen))
            self.levalaszt()
            self.assertEqual(kc.allapot('s1')['utodok'], {})
        sajat = self.inditas(prompt='alap: x')   # a saját azonosító a címben: a prompttól függetlenül az övé
        self.assertIn('nem előbb', self.pre(100000, kc.INDITAS, sajat) or '')
        self.post(kc.INDITAS, sajat, valasz(UKAP))
        self.assertEqual(kc.allapot('s1')['utodok']['kapitany']['id'], UTOD)
        os.environ.pop(HOST)   # ismeretlen saját azonosító: a cím nem dönt, mint a mainben
        self.assertIsNone(self.pre(100000, kc.INDITAS, self.inditas(cim=idegen, prompt='alap: x'), sid='s2'))

    def test_atnevezett_es_cim_nelkuli_session(self):
        w = {'file_path': 'a'}
        self.assertIsNone(self.pre(50000, 'Write', w, cimek=(UKAP, 'Beszélgetés'), sid='a1', uzenetek=(GAZDA_PROMPT,)))
        self.assertIsNotNone(self.pre(50000, 'Write', w, cimek=(UGAZDA, 'Beszélgetés'), sid='a2', uzenetek=(GAZDA_PROMPT,)))
        self.assertIsNotNone(self.pre(50000, 'Write', w, cimek=(), sid='a3', uzenetek=(GAZDA_PROMPT,)))
        self.assertIsNone(self.pre(50000, 'Write', w, cimek=(), sid='a4', uzenetek=(kc.MINTA_PROMPT,)))

    def test_gazda_kapitany_utodot_nem_indit(self):
        self.assertIn('UTÓD KELL', self.pre(310000, kc.INDITAS, self.inditas(), cimek=(GAZDA,), sid='g') or '')


def uzenet_sor(szoveg, origin=None):
    d = {'type': 'user', 'message': {'role': 'user', 'content': szoveg}}
    if origin:
        d['origin'] = origin
    return d


def peer(test, kuldo, nev):
    fej = '<cross-session-message from="%s" from-name="%s">\n%s\n</cross-session-message>' % (kuldo, nev, test)
    return uzenet_sor('Another Claude session sent a message:\n' + fej, {'kind': 'peer', 'from': kuldo, 'name': nev})


class Javitokor(Alap):
    # az 1. független ellenőrzés (#1478) tételei: mindegyik a javítás nélkül bukik
    J = {'file_path': 'naplok/f241_atado_2026-12-23.md'}
    SIKER = {'success': True, 'message': 'Message delivered'}

    def g(self, eszkoz, be, tokenek=500000):
        return self.pre(tokenek, eszkoz, be, cimek=(GAZDA,), sid='g')

    def jel_gazda(self, tokenek=310000):
        self.post('SendMessage', {'to': 'local_k', 'message': 'CSERE KELL (KI1): x.md'}, self.SIKER, tokenek, cimek=(GAZDA,), sid='g')

    def jel_kapitany(self, cel=UTOD):
        self.post('SendMessage', {'to': cel, 'message': 'ÁTVÉTEL: x.md'}, self.SIKER)

    def test_e1_levalasztas_jel_elott_es_utan(self):
        self.van_utod()
        for _ in range(2):
            for e in ('list_sessions', 'detach_session'):
                self.assertIsNone(self.pre(500000, SM + e, {}), e)
                self.assertIsNone(self.g(SM + e, {}), e)
            for e in ('archive_session', 'delete_session'):
                self.assertIsNotNone(self.pre(500000, SM + e, {}), e)
            self.jel_kapitany()

    def test_e2_korai_jel_nem_zarja_a_mentest(self):
        self.jel_gazda(310000)
        kc.van_mentendo = lambda wd: True
        for e, be in (('Bash', {'command': 'git add -A && git commit -F u'}), ('Bash', {'command': 'git push'}), ('Write', self.J)):
            self.assertIsNone(self.g(e, be), e)
        for e, be in (('Write', {'file_path': 'eszkozok/x.py'}), ('Bash', {'command': 'ls'})):
            self.assertIsNotNone(self.g(e, be), e)
        kc.van_mentendo = lambda wd: False   # ismeretlen saját azonosítónál a mérés dönt
        self.assertIsNotNone(self.g('Bash', {'command': 'git push'}))

    def test_e2_meres_valodi_repon(self):
        meres = self.regi_mentendo
        self.assertTrue(meres(self.d))   # nem git-mappa: nem mérhető, átenged
        tav, hely = os.path.join(self.d, 'tav.git'), os.path.join(self.d, 'hely')

        def git(*a):
            subprocess.run(['git', '-c', 'user.name=t', '-c', 'user.email=t@t'] + list(a), check=True, capture_output=True)
        git('init', '-q', '--bare', tav)
        git('clone', '-q', tav, hely)
        git('-C', hely, 'commit', '-q', '--allow-empty', '-m', 'a')
        self.assertTrue(meres(hely))     # fel nem töltött commit
        git('-C', hely, 'push', '-q', 'origin', 'HEAD:claude/x')
        self.assertFalse(meres(hely))
        with open(os.path.join(hely, 'uj.txt'), 'w') as f:
            f.write('x')
        self.assertTrue(meres(hely))     # nem tiszta

    def test_e3_archivalt_utod_utan_ujra_indithato(self):
        for muvelet in ('archive_session', 'delete_session'):
            self.van_utod()
            self.jel_kapitany()
            self.assertIsNotNone(self.pre(500000, kc.INDITAS, self.inditas()))
            self.post(SM + muvelet, {'session_id': UTOD}, 'Done.')
            self.assertNotIn('jel', kc.allapot('s1'))
            self.assertIsNone(self.pre(500000, kc.INDITAS, self.inditas()))

    def test_e4_cim_szerinti_cimzes(self):
        self.van_utod()
        self.jel_kapitany(UKAP + ' más')
        self.assertNotIn('jel', kc.allapot('s1'))
        self.jel_kapitany(UKAP)
        self.assertIn('jel', kc.allapot('s1'))
        self.assertIsNone(self.pre(500000, 'SendMessage', {'to': UKAP, 'message': 'továbbítom'}))
        a = {'utodok': {'a': {'id': '1', 'cim': KAP}, 'b': {'id': '2', 'cim': KAP}}}
        self.assertFalse(kc.cimzett_e({'to': KAP}, a['utodok']['a'], a))

    def test_e5_kartya_masodik_utod(self):
        kartya = 'Proposed "x" (task_id: task_c1a51632). The user sees a card and nothing runs until they start it.'
        mas = 'Proposed "y" (task_id: task_0d5d6112).'
        self.post(kc.INDITAS, self.inditas(initiation='own_initiative'), kartya)
        self.post(kc.INDITAS, {'title': 'Mérő', 'prompt': 'mérj', 'initiation': 'own_initiative'}, mas)
        self.assertIsNone(self.pre(310000, kc.INDITAS, {'proposal_id': 'task_c1a51632'}))
        self.van_utod()
        self.assertIn('Már van', self.pre(310000, kc.INDITAS, {'proposal_id': 'task_c1a51632'}))
        self.assertIsNone(self.pre(310000, kc.INDITAS, {'proposal_id': 'task_0d5d6112'}))
        self.assertIsNone(self.pre(310000, kc.INDITAS, {'proposal_id': 'task_ismeretlen'}))

    def test_e5_gazda_kartya_feljegyzese(self):
        cim = GAZDA + ' (4f5f579f után)'
        self.post(kc.INDITAS, self.inditas(cim=cim), 'Proposed (task_id: task_abc123).')
        self.post(kc.INDITAS, {'proposal_id': 'task_abc123'}, valasz(cim))
        self.assertEqual(kc.allapot('s1')['utodok']['gazda:4f5f579f']['id'], UTOD)

    def utod(self, cim, sid, *uzenetek):
        return self.pre(50000, 'Write', {'file_path': 'a'}, cimek=(cim,), sid=sid, uzenetek=(GAZDA_PROMPT,) + uzenetek)

    def test_e6_csak_az_elod_es_a_kapitany_oldja_fel(self):
        cim = 'Gazda (x) · indult 2026-12-23 14:00 (b7ad8861 után)'
        elod = 'local_b7ad8861-0a6b'
        jelentes = '<agent-message from="ae6d">\n[Subagent hand-back]\n- ÁTVÉTEL: a jel, amelyre vársz\n</agent-message>'
        rossz = (uzenet_sor(jelentes, {'kind': 'peer', 'from': 'ae6d'}), uzenet_sor(jelentes),
                 uzenet_sor('<task-notification>\nÁTVÉTEL\n</task-notification>', {'kind': 'task-notification'}),
                 uzenet_sor('ÁTVÉTEL: x', {'kind': 'task-notification'}),
                 peer('ÁTVÉTEL: x', 'local_99999999-0000', 'Gazda (z)'),
                 peer('A jelentésben:\n- ÁTVÉTEL: nem jel', elod, 'Gazda (x)'),
                 uzenet_sor('Az alágens ezt írta:\nÁTVÉTEL', {'kind': 'human'}))
        for i, u in enumerate(rossz):
            self.assertIsNotNone(self.utod(cim, 'r%d' % i, u), i)
        self.assertIsNone(self.utod(cim, 'j1', peer('ÁTVÉTEL: a.md', elod, 'Gazda (x)')))
        self.assertIsNone(self.utod(cim, 'j2', uzenet_sor('vedd át', {'kind': 'human'})))
        # a gazda utódjának a kapitány küldi a jelet
        self.assertIsNone(self.utod(UGAZDA, 'j3', peer('ÁTVÉTEL: a.md', 'local_b7ad8861', 'Kapitány (x)')))

    def test_e6_listas_queued_command(self):
        # az app a munka közben beírt üzenetet `prompt` listaként menti
        def sor(szoveg, origin):
            return {'type': 'attachment', 'attachment': {'type': 'queued_command', 'origin': origin,
                                                         'prompt': [{'type': 'text', 'text': szoveg}]}}
        cim = 'Gazda (x) · indult 2026-12-23 14:00 (b7ad8861 után)'
        ember, idegen = {'kind': 'human'}, {'kind': 'peer', 'from': 'local_99999999-0000', 'name': 'Gazda (z)'}
        fej = '<cross-session-message from="local_99999999-0000" from-name="Gazda (z)">\nÁTVÉTEL: x\n</cross-session-message>'
        rossz = (sor(fej, idegen), sor('ÁTVÉTEL: x', idegen), sor('ÁTVÉTEL', {'kind': 'task-notification'}),
                 sor('Folytasd a munkát', ember))
        for i, u in enumerate(rossz):
            self.assertIsNotNone(self.utod(cim, 'lr%d' % i, u), i)
        # nem string `text`: nincs hiba, a kapu zárva marad (listás csatolmány és listás `user` sor is)
        for i, t in enumerate((5, ['ÁTVÉTEL'], None)):
            blokkok = [{'type': 'text', 'text': t}]
            csatolmany = sor('x', ember)
            csatolmany['attachment']['prompt'] = blokkok
            for j, u in enumerate((csatolmany, uzenet_sor(blokkok, ember))):
                self.assertIsNotNone(self.utod(cim, 'ln%d%d' % (i, j), u), (t, j))
        self.assertIsNone(self.utod(cim, 'lj', sor('Átvétel', ember)))

    def test_e7_iras_keszenletben(self):
        def k(p):
            return self.pre(50000, 'Bash', {'command': p}, cimek=(UGAZDA,), sid='u', uzenetek=(GAZDA_PROMPT,))
        for p in ('git stash', 'git stash push -m x', 'git pull', 'git merge main', 'git rebase main', 'git reset --hard',
                  'git checkout x', 'git switch -c y', 'git -C d worktree remove w', 'gh api -X PUT repos/o/r/pulls/1/merge',
                  'gh api --method=DELETE repos/o/r', 'gh api repos/o/r/issues -f title=x', 'gh api graphql -F q=@f',
                  'gh pr merge 1', 'gh pr edit 1', 'gh pr close 1', 'gh pr create'):
            self.assertIsNotNone(k(p), p)
        for p in ('git stash list', 'git stash show', 'git worktree list', 'git log', 'git fetch', 'gh pr view 1', 'gh pr checks 1',
                  'gh api repos/o/r/pulls/1', 'gh api -X GET search/issues -f q=x', 'gh run view 1'):
            self.assertIsNone(k(p), p)

    def test_e8_a_fo_munkafa_kapcsoloja(self):
        fo, wt = os.path.join(self.d, 'fo'), os.path.join(self.d, 'wt')
        gitdir = os.path.join(fo, '.git', 'worktrees', 'wt')
        for m in (gitdir, os.path.join(fo, 'adat'), os.path.join(wt, 'adat')):
            os.makedirs(m)

        def ir(ut, s):
            with open(ut, 'w', encoding='utf-8') as f:
                f.write(s)
        ir(os.path.join(gitdir, 'commondir'), '../..\n')
        ir(os.path.join(wt, '.git'), 'gitdir: %s\n' % gitdir)
        kf.KAPU_MODOK = os.path.join(wt, 'adat', 'kapu_modok.tsv')
        fo_tabla = os.path.join(fo, 'adat', 'kapu_modok.tsv')
        ir(kf.KAPU_MODOK, 'kemeny_csere\tbukik\n')
        self.assertTrue(kf.kemeny_csere_el())          # a fő táblája hiányzik: a saját
        ir(fo_tabla, 'kemeny_csere\tfigyelmeztet\n')
        self.assertFalse(kf.kemeny_csere_el())         # a fő átállítása hat
        ir(fo_tabla, 'hash_or\tbukik\n')
        self.assertTrue(kf.kemeny_csere_el())          # nincs sora: a saját
        ir(fo_tabla, 'kemeny_csere\tbukik\n')
        ir(kf.KAPU_MODOK, 'kemeny_csere\tfigyelmeztet\n')
        self.assertTrue(kf.kemeny_csere_el())

    def test_e9_tomorites_utan(self):
        p = self.atirat(520000)
        sorok = [{'type': 'system', 'subtype': 'compact_boundary', 'content': 'Conversation compacted'},
                 {'type': 'user', 'isCompactSummary': True, 'message': {'role': 'user', 'content': 'összefoglaló'}}]
        with open(p, 'a', encoding='utf-8') as f:
            f.write(''.join(json.dumps(s, ensure_ascii=False, separators=(',', ':')) + '\n' for s in sorok))
        b = {'hook_event_name': 'PreToolUse', 'session_id': 's1', 'cwd': self.d, 'transcript_path': p, 'tool_name': 'Bash',
             'tool_input': {'command': 'ls'}}
        self.assertIsNone(kc.feldolgoz(json.dumps(b)))
        self.assertIsNone(kc.feldolgoz(json.dumps(dict(b, hook_event_name='UserPromptSubmit'))))
        with open(p, 'a', encoding='utf-8') as f:
            f.write(json.dumps({'type': 'assistant', 'message': {'role': 'assistant', 'usage': {'input_tokens': 510000}}}) + '\n')
        self.assertIsNotNone(kc.feldolgoz(json.dumps(b)))
        self.assertEqual(kf.utolso_adatok(p)[0], 510000)

    def test_e10_jel_utan_lezaras(self):
        self.van_utod()
        self.jel_kapitany()
        self.jel_gazda()
        for e in ('mcp__ccd_turn__wrap_up', 'TaskStop'):
            self.assertIsNone(self.pre(500000, e, {}), e)
            self.assertIsNone(self.g(e, {}), e)

    def test_e11_terv_futtat_keszenlet(self):
        prompt = 'alap: x\n' + T.KESZENLET_SOR
        self.assertIsNone(self.pre(100000, kc.INDITAS, self.inditas(cim=GAZDA, prompt=prompt)))
        self.post(kc.INDITAS, self.inditas(cim=GAZDA, prompt=prompt), valasz(GAZDA))
        self.assertEqual(kc.allapot('s1')['utodok']['terv:' + UTOD]['id'], UTOD)
        self.assertIsNone(self.pre(100000, kc.INDITAS, self.inditas(cim=GAZDA, prompt=prompt)))   # nincs darabkorlát
        self.assertIsNotNone(self.pre(50000, 'Write', {'file_path': 'a'}, cimek=(GAZDA,), sid='u', uzenetek=(prompt,)))

    def test_commit_n(self):
        for p in ('git commit -n -F u', 'git commit -an -F u', 'git commit --no-verify -F u'):
            self.assertIsNotNone(self.g('Bash', {'command': p}), p)
        for p in ('git commit -F u', 'git commit -m n', 'git log -n 3', 'git push -n'):
            self.assertIsNone(self.g('Bash', {'command': p}), p)

    def test_zar_es_atomi_iras(self):
        with kc.zar('s1') as megvan:
            self.assertTrue(megvan)
            with kc.zar('s1', 0.05) as masodik:
                self.assertFalse(masodik)   # foglalt: zár nélkül megy tovább
        self.assertFalse(os.path.exists(kc.allapot_fajl('s1') + '.lock'))
        kc.ment('s1', {'utodok': {}})
        self.assertEqual([x for x in os.listdir(self.d) if x.endswith('.tmp')], [])

    def test_u1_a_keszenleti_sor_megmondja_a_jelet(self):
        self.assertIn('ÁTVÉTEL', T.KESZENLET_SOR)
        self.assertTrue(kc.TERV_SOR.search(T.KESZENLET_SOR))
        with open(os.path.join(GYOKER, '.claude', 'commands', 'terv-futtat.md'), encoding='utf-8') as f:
            self.assertIn('ÁTVÉTEL', f.read())

    def test_u2_atado_tiszta_fan_es_atvetel_utan_nincs_commit(self):
        os.environ[HOST] = 'local_4f5f579f-1111'
        self.jel_gazda(310000)
        for e, be in (('Write', self.J), ('Bash', {'command': 'git add -A && git commit -F u'}), ('Bash', {'command': 'git push'})):
            self.assertIsNone(self.g(e, be), e)   # tiszta fán is, az utód átvételéig
        os.environ[HOST] = 'local_99999999-2222'
        utodja = GAZDA + ' (4f5f579f után)'
        self.assertIsNone(self.utod(utodja, 'uj', peer('ÁTVÉTEL: a.md', 'local_k', KAP)))
        os.environ[HOST] = 'local_4f5f579f-1111'
        kc.van_mentendo = lambda wd: True
        for tokenek in (100000, 500000):
            self.assertIsNotNone(self.g('Bash', {'command': 'git commit -F u'}, tokenek), tokenek)
            self.assertIsNone(self.g('Bash', {'command': 'git status'}, tokenek), tokenek)
        self.assertIsNone(self.g('Write', self.J))

    def test_u3_nev_nelkuli_jel(self):
        cim = GAZDA + ' (4f5f579f után)'
        os.environ[HOST] = 'local_cccccccc-0000'   # a kapitány: ő indítja és jegyzi az utódot
        self.post(kc.INDITAS, self.inditas(cim=cim), valasz(cim))
        os.environ[HOST] = UTOD
        self.assertIsNone(self.utod(cim, 'n1', peer('ÁTVÉTEL: a.md', 'local_cccccccc-0000', '')))
        ki = self.utod(cim, 'n2', peer('ÁTVÉTEL: a.md', 'local_eeeeeeee-0000', ''))
        self.assertIn('a feladó neve hiányzik', ki)
        self.assertIn('vedd át', ki)


class Levalasztas(Alap):
    LS = {'command': 'ls'}

    def indit(self, cim=UKAP, **k):
        self.post(kc.INDITAS, self.inditas(cim=cim), valasz(cim), **k)

    def test_csak_a_detach_es_a_kivetelek(self):
        for cim in (UKAP, KAP):   # utód és külön kapitány
            self.indit(cim)
            ki = self.pre(1000, 'Bash', self.LS)
            self.assertIn('detach_session', ki)
            self.assertIn(UTOD, ki)
            self.assertIsNotNone(self.pre(1000, kc.DETACH, {'session_id': 'local_masik'}))
            for e in kc.LEVALASZTAS_SZABAD:
                self.assertIsNone(self.pre(1000, e, {}), e)
            self.assertIsNone(self.pre(1000, kc.DETACH, {'session_id': UTOD}))
            self.levalaszt()
            self.assertIsNone(self.pre(1000, 'Bash', self.LS))

    def test_hibas_detach_is_felold(self):
        self.indit()
        self.assertIsNone(self.hook('PostToolUseFailure', 1000, kc.DETACH, {'session_id': UTOD}, error='x'))
        self.assertIsNone(self.pre(1000, 'Bash', self.LS))

    def test_harom_elutasitas_utan_enged(self):
        self.indit()
        for _ in range(3):
            self.assertIsNotNone(self.pre(1000, 'Read', {'file_path': 'a'}))
        for _ in range(2):
            self.assertIsNone(self.pre(1000, 'Read', {'file_path': 'a'}))

    def test_nem_kapitany_hivo(self):
        for cimek in ((GAZDA,), ('Remote',), ()):
            self.indit(cimek=cimek)
            self.assertIsNone(self.pre(1000, 'Bash', self.LS, cimek=cimek), cimek)
        self.indit(transcript_path=os.path.join(self.d, 'nincs.jsonl'))
        self.assertIsNone(self.pre(1000, 'Bash', self.LS))

    def test_nem_kotelez(self):
        self.post(kc.INDITAS, self.inditas(cim=GAZDA, prompt='alap: gazda'), valasz(GAZDA))
        self.assertIsNone(self.pre(1000, 'Bash', self.LS))
        self.post(kc.INDITAS, self.inditas(), 'Not started: denied')
        self.assertIsNone(self.pre(1000, 'Bash', self.LS))
        self.indit()
        self.assertIsNone(self.pre(1000, 'Bash', self.LS, agent_id='a1'))
        self.assertIsNone(self.pre(1000, 'Bash', self.LS, sid='masik'))

    def test_500_ezernel_a_detach_szabad(self):
        self.indit()
        self.assertIsNone(self.pre(500000, kc.DETACH, {'session_id': UTOD}))


class LevalasztasKapcsoloNelkul(Levalasztas):
    """A leválasztási kényszer `figyelmeztet`, hiányzó sor és hiányzó tábla mellett is áll; minden más marad kikapcsolva."""

    def test_csak_a_detach_es_a_kivetelek(self):
        for mod in ('figyelmeztet', None):
            self.kapcsolo(mod)
            super().test_csak_a_detach_es_a_kivetelek()
        kf.KAPU_MODOK = os.path.join(self.d, 'nincs.tsv')
        super().test_csak_a_detach_es_a_kivetelek()

    def test_hibas_detach_is_felold(self):
        self.kapcsolo('figyelmeztet')
        super().test_hibas_detach_is_felold()

    def test_harom_elutasitas_utan_enged(self):
        self.kapcsolo('figyelmeztet')
        super().test_harom_elutasitas_utan_enged()

    def test_nem_kapitany_hivo(self):
        self.kapcsolo('figyelmeztet')
        super().test_nem_kapitany_hivo()

    def test_nem_kotelez(self):
        self.kapcsolo('figyelmeztet')
        super().test_nem_kotelez()

    def test_500_ezernel_a_detach_szabad(self):
        self.kapcsolo('figyelmeztet')
        super().test_500_ezernel_a_detach_szabad()
        self.assertIsNone(self.pre(900000, kc.DETACH, {'session_id': UTOD}))
        self.levalaszt()
        self.assertIsNone(self.pre(900000, 'Bash', self.LS))
        self.assertEqual(kc.allapot('s1')['utodok'], {})


class Bekotes(Alap):
    def test_settings(self):
        with open(os.path.join(GYOKER, '.claude', 'settings.json'), encoding='utf-8') as f:
            h = json.load(f)['hooks']

        def illesztok(esemeny):
            return [b.get('matcher') for b in h[esemeny] if any('kemeny_csere_or.py' in x['command'] for x in b['hooks'])]
        self.assertEqual(illesztok('PreToolUse'), ['*'])
        self.assertEqual(illesztok('UserPromptSubmit'), [None])
        self.assertEqual(set(illesztok('PostToolUse')[0].split('|')), {kc.INDITAS, kc.DETACH} | set(kc.UZENOK) | set(kc.LEZAROK))
        self.assertEqual(illesztok('PostToolUseFailure'), [kc.DETACH])

    def test_folyamatkent(self):
        """Valódi folyamat, közvetlen bemenettel: 0-s kilépés, érvénytelen bemenetnél üres kimenet."""
        for be in (b'', b'nem json', json.dumps({'hook_event_name': 'PreToolUse'}).encode()):
            r = subprocess.run([sys.executable, os.path.abspath(kc.__file__)], input=be, capture_output=True)
            self.assertEqual((r.returncode, r.stdout), (0, b''), r.stderr)


if __name__ == '__main__':
    unittest.main()
