#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
teszt_workflow_szetosztas.py -- a KU14.1 (F241 D54) tesztjei: a Workflow taskonkénti jóváhagyása.

  VegrehajtasBontTeszt  a `vegrehajtas` mező bontója (gazda, javaslat, jóváhagyott, hibás alakok, plafon)
  HookTeszt             a `workflow_jovahagyas_or.py` PreToolUse-hook: átengedés és minden elutasítási ág, ideiglenes táblán
  SzkriptTeszt          a `eszkozok/workflow/task_szetosztas.js` Node-ban, csonkolt agent()/pipeline()-nal: a lépés- és
                        alágenskorlát indulás előtt, az átfedő írás, az olvasó mód, a jelentésfájlok, az egysoros kimenet
  ValodiTablaTeszt      a valódi `adat/terv_taskok.tsv` minden `vegrehajtas` értéke érvényes
  HashOrWorkflowTeszt   az `ellenorzes.yml` `e2_e37` jobja: a bukó F218 hash-őr nem hagyja ki az F217-et és az E2-E37-et,
                        a job végén viszont bukik (a viselkedés-teszt bash nélkül kimarad, jelezve)

Futtatás: python eszkozok/teszt_workflow_szetosztas.py   (a SzkriptTeszt Node nélkül kimarad, jelezve)
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

GYOKER = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(GYOKER, 'eszkozok'))
import workflow_jovahagyas_or as W  # noqa: E402

SZKRIPT = os.path.join(GYOKER, 'eszkozok', 'workflow', 'task_szetosztas.js')
JOVA = 'workflow lepes=3 alagens=6 perc=90 keret=8M „Igen, ez a task mehet Workflow-val” (2026-12-22)'
OLVASO = 'workflow-olvaso lepes=2 alagens=4 perc=60 keret=5M „Igen, csak olvasó Workflow-val” (2026-12-22)'
FEJ = ('szal', 'task', 'allapot', 'vegrehajtas')


class VegrehajtasBontTeszt(unittest.TestCase):
    def jo(self, ertek):
        v = W.vegrehajtas_bont(ertek)
        self.assertEqual(v['hibak'], [], ertek)
        return v

    def rossz(self, ertek, resz):
        v = W.vegrehajtas_bont(ertek)
        self.assertTrue(any(resz in h for h in v['hibak']), '%r: %r' % (ertek, v['hibak']))

    def test_gazda(self):
        self.assertEqual(self.jo('gazda')['mod'], 'gazda')

    def test_javaslat(self):
        v = self.jo('javaslat:workflow lepes=3 alagens=6 perc=90 keret=8M')
        self.assertTrue(v['javaslat'])
        self.assertEqual(v['korlat'], {'lepes': 3, 'alagens': 6, 'perc': 90, 'keret': 8})

    def test_jovahagyott(self):
        v = self.jo(JOVA)
        self.assertFalse(v['javaslat'])
        self.assertEqual(v['mod'], 'workflow')
        self.assertEqual(v['datum'], '2026-12-22')
        self.assertIn('Workflow-val', v['idezet'])
        self.assertEqual(self.jo(OLVASO)['mod'], 'workflow-olvaso')

    def test_hibas_alakok(self):
        self.rossz('', 'ismeretlen érték')
        self.rossz('Gazda', 'ismeretlen érték')
        self.rossz('workflowx lepes=1', 'ismeretlen érték')
        self.rossz('workflow lepes=3 alagens=6 perc=90 keret=8M', 'idézetét')
        self.rossz('javaslat:workflow lepes=3 alagens=6 perc=90 keret=8M „Igen, ez a task mehet” (2026-12-22)', 'nincs idézet')
        self.rossz('javaslat:workflow lepes=3 alagens=6 perc=90', 'hiányzik a `keret`')
        self.rossz('javaslat:workflow lepes=3 alagens=6 perc=90 keret=8', 'mértékegysége')
        self.rossz('javaslat:workflow lepes=3M alagens=6 perc=90 keret=8M', 'mértékegysége')
        self.rossz('javaslat:workflow lepes=3 lepes=2 alagens=6 perc=90 keret=8M', 'kétszer')
        self.rossz('javaslat:workflow lepes=0 alagens=6 perc=90 keret=8M', 'korlát-tag')
        self.rossz('javaslat:workflow foo=1 lepes=3 alagens=6 perc=90 keret=8M', 'korlát-tag')
        self.rossz('workflow lepes=3 alagens=6 perc=90 keret=8M „rövid” (2026-12-22)', 'idézet alakja')
        self.rossz('workflow lepes=3 alagens=6 perc=90 keret=8M „Igen, ez a task mehet”', 'idézet alakja')

    def test_plafon(self):
        for tag, plafon in (('lepes', 4), ('alagens', 10), ('perc', 120), ('keret', 20)):
            k = {'lepes': '3', 'alagens': '6', 'perc': '90', 'keret': '8'}
            k[tag] = str(plafon + 1)
            ertek = 'javaslat:workflow lepes=%(lepes)s alagens=%(alagens)s perc=%(perc)s keret=%(keret)sM' % k
            self.rossz(ertek, 'plafon')
            k[tag] = str(plafon)
            self.jo('javaslat:workflow lepes=%(lepes)s alagens=%(alagens)s perc=%(perc)s keret=%(keret)sM' % k)


class HookTeszt(unittest.TestCase):
    def setUp(self):
        self.mappa = tempfile.mkdtemp()
        os.makedirs(os.path.join(self.mappa, 'adat'))
        self.tabla([('241', 'X1.1', 'nyitott', JOVA), ('241', 'X1.2', 'nyitott', 'gazda'),
                    ('241', 'X1.3', 'nyitott', 'javaslat:workflow lepes=3 alagens=6 perc=90 keret=8M'),
                    ('241', 'X1.4', 'kesz', JOVA), ('241', 'X1.5', 'nyitott', OLVASO),
                    ('241', 'X1.6', 'nyitott', 'workflow lepes=3')])
        self.szkript = os.path.join(self.mappa, *W.SZKRIPT.split('/'))
        self.jelmappa = tempfile.mkdtemp() + os.sep   # a jelentések helye: a repón (self.mappa) kívül
        self.addCleanup(shutil.rmtree, self.jelmappa, True)

    def tearDown(self):
        shutil.rmtree(self.mappa, ignore_errors=True)

    def tabla(self, sorok, fej=FEJ):
        with open(os.path.join(self.mappa, 'adat', 'terv_taskok.tsv'), 'w', encoding='utf-8', newline='') as f:
            f.write('# próba\n' + '\t'.join(fej) + '\n' + ''.join('\t'.join(s) + '\n' for s in sorok))

    def hivas(self, task='X1.1', mod='workflow', korlat=None, **tobb):
        b = {'scriptPath': self.szkript,
             'args': {'szal': '241', 'task': task, 'mod': mod, 'mappa': self.jelmappa,
                      'korlat': korlat if korlat is not None else {'lepes': 3, 'alagens': 6, 'perc': 90, 'keret': 8}}}
        b.update(tobb)
        return W.vizsgal(b, self.mappa, {}, None)   # ref=None: a munkafa táblája (a git-forrás külön teszt)

    def elutasit(self, resz, **kw):
        u = self.hivas(**kw)
        self.assertIsNotNone(u, kw)
        self.assertIn(resz, u)
        self.assertIn('D54', u)

    def test_atmegy(self):
        self.assertIsNone(self.hivas())
        self.assertIsNone(self.hivas(korlat={'lepes': 2, 'alagens': 4, 'perc': 30, 'keret': 3}))
        self.assertIsNone(self.hivas(task='X1.5', mod='workflow-olvaso', korlat={'lepes': 2, 'alagens': 4, 'perc': 60, 'keret': 5}))
        self.assertIsNone(self.hivas(scriptPath='eszkozok/workflow/task_szetosztas.js'))   # relatív: a cwd (alap: a gyökér)
        if os.sep == '\\':
            self.assertIsNone(self.hivas(scriptPath='eszkozok\\workflow\\task_szetosztas.js'))
        self.assertIsNone(self.hivas(resumeFromRunId='wf_abcdef'))
        b = {'scriptPath': 'eszkozok/workflow/task_szetosztas.js',
             'args': json.dumps({'szal': '241', 'task': 'X1.1', 'mod': 'workflow', 'mappa': self.jelmappa,
                                 'korlat': {'lepes': 3, 'alagens': 6, 'perc': 90, 'keret': 8}})}
        self.assertIsNone(W.vizsgal(b, self.mappa, {}, None), 'a JSON-szövegként kapott args is olvasható')

    def test_szkript(self):
        self.elutasit('vetett szkript', scriptPath='', script='export const meta = {}')
        self.elutasit('vetett szkript', name='review-changes')
        self.elutasit('vetett szkript', scriptPath='C:/tmp/sajat.js')
        self.elutasit('vetett szkript', scriptPath=None)
        # E2 (az 1. ellenőrzés): azonos végű másolat máshol nem megy át
        self.elutasit('vetett szkript', scriptPath='D:/x/eszkozok/workflow/task_szetosztas.js')
        masik = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, masik, True)
        self.elutasit('vetett szkript', scriptPath=os.path.join(masik, *W.SZKRIPT.split('/')))
        b = {'scriptPath': W.SZKRIPT, 'args': {'szal': '241', 'task': 'X1.1', 'mod': 'workflow',
                                               'korlat': {'lepes': 3, 'alagens': 6, 'perc': 90, 'keret': 8}}}
        self.assertIn('vetett szkript', W.vizsgal(b, self.mappa, {}, None, cwd=masik))   # relatív út más cwd-ben

    def test_args(self):
        self.assertIn('`szal` és `task`', W.vizsgal({'scriptPath': W.SZKRIPT}, self.mappa, {}, None))
        self.assertIn('`szal` és `task`', W.vizsgal({'scriptPath': W.SZKRIPT, 'args': '{nem json'}, self.mappa, {}, None))
        self.assertIn('`szal` és `task`', W.vizsgal({'scriptPath': W.SZKRIPT, 'args': {'szal': '241'}}, self.mappa, {}, None))

    def test_sor(self):
        self.elutasit('nincs az adat/terv_taskok.tsv-ben', task='X9.9')
        self.elutasit('nem `nyitott`', task='X1.4')
        self.elutasit('`gazda`', task='X1.2')
        self.elutasit('csak javaslat', task='X1.3')
        self.elutasit('mezője hibás', task='X1.6')

    def test_mod_es_korlat(self):
        self.elutasit('nem a sorbeli mód', mod='workflow-olvaso')
        self.elutasit('nem a sorbeli mód', task='X1.5', mod='workflow')
        self.elutasit('alagens 7 > 6', korlat={'lepes': 3, 'alagens': 7, 'perc': 90, 'keret': 8})
        self.elutasit('perc 91 > 90', korlat={'lepes': 3, 'alagens': 6, 'perc': 91, 'keret': 8})
        self.elutasit('keret hiányzik', korlat={'lepes': 3, 'alagens': 6, 'perc': 90})
        self.elutasit('lepes hiányzik', korlat={'lepes': True, 'alagens': 6, 'perc': 90, 'keret': 8})
        self.elutasit('`args.korlat` hiányzik', korlat='sok')

    def test_mappa(self):
        """E1 (az 1. ellenőrzés): a jelentések mappája abszolút és a repón kívüli."""
        hivas = lambda m: W.vizsgal({'scriptPath': self.szkript, 'args': {
            'szal': '241', 'task': 'X1.1', 'mod': 'workflow', 'mappa': m,
            'korlat': {'lepes': 3, 'alagens': 6, 'perc': 90, 'keret': 8}}}, self.mappa, {}, None)
        self.assertIsNone(hivas(self.jelmappa))
        self.assertIn('repón belül', hivas(os.path.join(self.mappa, 'naplok', 'KU14_meres') + os.sep))
        self.assertIn('repón belül', hivas(self.mappa))
        self.assertIn('abszolút', hivas('naplok/KU14_meres/'))
        self.assertIn('abszolút', hivas(None))
        # KU12.7 (#1382): a fuggetlen-ellenor csak scratchpad / side-session-notes / temp alá ír
        self.assertIn('side-session-notes', hivas('Q:/nem-temp/ellenorzes/' if os.name == 'nt' else '/srv/nem-temp/ellenorzes/'))
        self.assertIsNone(hivas('C:/Users/x/AppData/Local/Claude-Data/side-session-notes/local_1/KU14/'
                                if os.name == 'nt' else '/home/x/side-session-notes/local_1/KU14/'))

    def test_tabla_hiba(self):
        self.tabla([('241', 'X1.1', 'nyitott')], fej=('szal', 'task', 'allapot'))
        self.elutasit('nincs `vegrehajtas` oszlop')
        os.remove(os.path.join(self.mappa, 'adat', 'terv_taskok.tsv'))
        self.elutasit('nem olvasható')

    def test_git_forras(self):
        """E3 (az 1. ellenőrzés): a jóváhagyás forrása az `origin/main` tábla; a munkafa commitolatlan sora nem jóváhagyás."""
        if not shutil.which('git'):
            self.skipTest('git nincs')

        def git(*a):
            r = subprocess.run(['git', '-C', self.mappa, '-c', 'user.name=teszt', '-c', 'user.email=teszt@pelda.invalid'] + list(a),
                               capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stderr)
        git('init', '-q')
        self.tabla([('241', 'X1.1', 'nyitott', 'gazda')])
        git('add', 'adat/terv_taskok.tsv')
        git('commit', '-q', '-m', 'alap')
        git('update-ref', 'refs/remotes/origin/main', 'HEAD')
        self.tabla([('241', 'X1.1', 'nyitott', JOVA)])   # csak a munkafában jóváhagyva
        b = {'scriptPath': self.szkript, 'args': {'szal': '241', 'task': 'X1.1', 'mod': 'workflow', 'mappa': self.jelmappa,
                                                  'korlat': {'lepes': 3, 'alagens': 6, 'perc': 90, 'keret': 8}}}
        self.assertIn('`gazda`', W.vizsgal(b, self.mappa, {}))
        git('commit', '-q', '-am', 'jóváhagyás')
        self.assertIn('`gazda`', W.vizsgal(b, self.mappa, {}), 'a helyi commit sem elég, csak az origin/main')
        git('update-ref', 'refs/remotes/origin/main', 'HEAD')
        self.assertIsNone(W.vizsgal(b, self.mappa, {}))
        self.assertIn('nem olvasható', W.vizsgal(b, self.mappa, {}, 'origin/nincs-ilyen'))

    def test_zarva_bukik(self):
        """E5 (az 1. ellenőrzés): a hook belső hibája (pl. OSError) elutasítás, nem átengedés."""
        import io
        from unittest import mock
        ki = io.StringIO()
        bemenet = io.StringIO(json.dumps({'tool_name': 'Workflow', 'tool_input': {'scriptPath': W.SZKRIPT}}))
        with mock.patch.object(W, 'vizsgal', side_effect=PermissionError('zárolt')), \
                mock.patch.object(sys, 'stdin', bemenet), mock.patch.object(sys, 'stdout', ki):
            self.assertEqual(W.main(['hook']), 0)
        d = json.loads(ki.getvalue())['hookSpecificOutput']
        self.assertEqual(d['permissionDecision'], 'deny')
        self.assertIn('PermissionError', d['permissionDecisionReason'])

    def test_kijarat(self):
        """A szerkesztő kijárata: `PARDES_WORKFLOW_SZABAD=1` mindent átenged; más érték nem."""
        b = {'script': 'export const meta = {}'}
        self.assertEqual(W.KIJARAT_VALTOZO, 'PARDES_WORKFLOW_SZABAD')
        self.assertIsNone(W.vizsgal(b, self.mappa, {'PARDES_WORKFLOW_SZABAD': '1'}))
        for ertek in ('0', '', 'igen', 'true'):
            self.assertIsNotNone(W.vizsgal(b, self.mappa, {'PARDES_WORKFLOW_SZABAD': ertek}), ertek)
        hook = os.path.join(GYOKER, 'eszkozok', 'workflow_jovahagyas_or.py')
        bemenet = json.dumps({'tool_name': 'Workflow', 'tool_input': b})
        kornyezet = dict(os.environ, PARDES_WORKFLOW_SZABAD='1')
        r = subprocess.run([sys.executable, hook], input=bemenet, capture_output=True, text=True, encoding='utf-8', env=kornyezet)
        self.assertEqual((r.returncode, r.stdout), (0, ''))

    def test_main(self):
        """A hook a stdin JSON-jából olvas; más eszköz és értelmezhetetlen bemenet átmegy, elutasításnál deny JSON."""
        hook = os.path.join(GYOKER, 'eszkozok', 'workflow_jovahagyas_or.py')

        def fut(bemenet):
            kornyezet = {k: v for k, v in os.environ.items() if k != 'PARDES_WORKFLOW_SZABAD'}
            r = subprocess.run([sys.executable, hook], input=bemenet, capture_output=True, text=True, encoding='utf-8',
                               env=kornyezet)
            self.assertEqual(r.returncode, 0, r.stderr)
            return r.stdout
        self.assertEqual(fut('nem json'), '')
        self.assertEqual(fut(json.dumps({'tool_name': 'Bash', 'tool_input': {'command': 'ls'}})), '')
        ki = json.loads(fut(json.dumps({'tool_name': 'Workflow', 'tool_input': {'script': 'x'}})))
        self.assertEqual(ki['hookSpecificOutput']['permissionDecision'], 'deny')

    def test_settings(self):
        """A hook be van kötve a `.claude/settings.json` PreToolUse `Workflow` illesztőjére."""
        with open(os.path.join(GYOKER, '.claude', 'settings.json'), encoding='utf-8') as f:
            beallitas = json.load(f)
        parancsok = [h['command'] for b in beallitas['hooks']['PreToolUse'] if 'Workflow' in b['matcher'].split('|')
                     for h in b['hooks']]
        self.assertTrue(any('workflow_jovahagyas_or.py' in p for p in parancsok), parancsok)


HARNESS = r"""
const fs = require('fs');
const [szkriptUt, argsUt] = process.argv.slice(2);
let src = fs.readFileSync(szkriptUt, 'utf8').replace(/^export const meta/m, 'const meta');
const AsyncFunction = Object.getPrototypeOf(async function () {}).constructor;
const hivasok = [], fazisok = [];
const agent = async (prompt, opts) => {
  hivasok.push({prompt, opts});
  if (opts.schema && opts.schema.properties.elso_sor) return {elso_sor: 'TISZTA', fajl: 'x/ellenor.md'};
  return {allapot: 'kesz', sor: '3 találat', fajl: 'x.md'};
};
const pipeline = async (items, ...stages) => Promise.all(items.map(async (it, i) => {
  let r = it; for (const s of stages) r = await s(r, it, i); return r; }));
const parallel = async (th) => Promise.all(th.map((t) => t()));
const fn = new AsyncFunction('agent', 'parallel', 'pipeline', 'phase', 'log', 'args', 'budget', src + '\n;return undefined;');
const args = JSON.parse(fs.readFileSync(argsUt, 'utf8'));
fn(agent, parallel, pipeline, (p) => fazisok.push(p), () => {}, args, {total: null, spent: () => 0, remaining: () => Infinity})
  .then((ki) => process.stdout.write(JSON.stringify({ki, hivasok, fazisok})))
  .catch((e) => process.stdout.write(JSON.stringify({hiba: String(e.message), hivasok, fazisok})));
"""


@unittest.skipUnless(shutil.which('node'), 'Node nincs: a szkript-teszt kimarad')
class SzkriptTeszt(unittest.TestCase):
    def setUp(self):
        self.mappa = tempfile.mkdtemp()
        self.harness = os.path.join(self.mappa, 'harness.js')
        with open(self.harness, 'w', encoding='utf-8') as f:
            f.write(HARNESS)

    def tearDown(self):
        shutil.rmtree(self.mappa, ignore_errors=True)

    def args(self, **kw):
        a = {'szal': '241', 'task': 'X1.1', 'mod': 'workflow', 'mappa': 'C:/jel/X1.1/', 'alap': 'abc123',
             'korlat': {'lepes': 3, 'alagens': 6, 'perc': 90, 'keret': 8},
             'brief': {'szal': '241', 'taskok': [{'task': 'X1.1'}]},
             'reszek': [{'id': 'a', 'feladat': 'az a rész', 'irhato': ['eszkozok/a.py']},
                        {'id': 'b', 'feladat': 'a b rész', 'irhato': ['eszkozok/b/']}]}
        a.update(kw)
        return a

    def fut(self, a):
        ut = os.path.join(self.mappa, 'args.json')
        with open(ut, 'w', encoding='utf-8') as f:
            json.dump(a, f, ensure_ascii=False)
        r = subprocess.run(['node', self.harness, SZKRIPT, ut], capture_output=True, text=True, encoding='utf-8')
        self.assertEqual(r.returncode, 0, r.stderr)
        return json.loads(r.stdout)

    def hibas(self, resz, **kw):
        ki = self.fut(self.args(**kw))
        self.assertIn('hiba', ki, ki)
        self.assertIn(resz, ki['hiba'])
        self.assertEqual(ki['hivasok'], [], 'hibánál egyetlen alágens sem indul')

    def test_meta_literal(self):
        with open(SZKRIPT, encoding='utf-8', newline='') as f:
            szoveg = f.read().replace('\r\n', '\n')
        self.assertTrue(szoveg.startswith('export const meta = {'))
        meta = szoveg.split('\n}\n', 1)[0]
        for tilos in ('${', '...', 'Date', 'Math.random'):
            self.assertNotIn(tilos, meta)
        self.assertNotIn('Date.now', szoveg)
        self.assertNotIn('Math.random', szoveg)
        for cim in ('Részek', 'Számláló', 'Opus-kör'):
            self.assertIn("title: '%s'" % cim, meta)
            self.assertIn("phase('%s')" % cim, szoveg)

    def test_rendes_futas(self):
        ki = self.fut(self.args())
        self.assertNotIn('hiba', ki, ki)
        self.assertEqual(len(ki['hivasok']), 3)
        self.assertEqual(ki['fazisok'], ['Részek', 'Opus-kör'])
        tipusok = [h['opts'].get('agentType') for h in ki['hivasok']]
        self.assertEqual(tipusok, ['kodolo-sonnet', 'kodolo-sonnet', 'fuggetlen-ellenor'])
        self.assertEqual(ki['hivasok'][2]['opts'].get('model'), 'opus')
        self.assertIn('C:/jel/X1.1/a.md', ki['hivasok'][0]['prompt'])
        self.assertIn('eszkozok/a.py', ki['hivasok'][0]['prompt'])
        self.assertIn('C:/jel/X1.1/ellenor.md', ki['hivasok'][2]['prompt'])
        self.assertNotIn('\n', ki['ki'])
        self.assertIn('Opus-kör: TISZTA', ki['ki'])
        self.assertIn('alágens 3/6', ki['ki'])

    def test_szamlalo(self):
        ki = self.fut(self.args(szamlalo='mérd a KX számlálót'))
        self.assertEqual(ki['fazisok'], ['Részek', 'Számláló', 'Opus-kör'])
        self.assertEqual(ki['hivasok'][2]['opts'].get('agentType'), 'szamlalo-ellenor')
        self.assertIn('C:/jel/X1.1/szamlalo.tsv', ki['hivasok'][2]['prompt'])

    def test_olvaso(self):
        reszek = [{'id': 'a', 'feladat': 'olvasd', 'irhato': []}, {'id': 'b', 'feladat': 'olvasd', 'irhato': [], 'modell': 'haiku'}]
        ki = self.fut(self.args(mod='workflow-olvaso', reszek=reszek))
        self.assertNotIn('hiba', ki, ki)
        self.assertEqual([h['opts'].get('agentType') for h in ki['hivasok'][:2]], ['general-purpose'] * 2)
        self.assertEqual([h['opts'].get('model') for h in ki['hivasok'][:2]], ['sonnet', 'haiku'])
        self.assertIn('Csak olvasol', ki['hivasok'][0]['prompt'])
        self.assertIn('Olvasó mód', ki['hivasok'][2]['prompt'])
        self.hibas('nem írhat követett fájlt', mod='workflow-olvaso')

    def test_korlatok_indulas_elott(self):
        harom = [{'id': x, 'feladat': 'f', 'irhato': ['eszkozok/%s.py' % x]} for x in 'abcdef']
        self.hibas('7 alágens, a korlát 6', reszek=harom)
        self.hibas('3 lépés, a korlát 2', szamlalo='mérd', korlat={'lepes': 2, 'alagens': 6, 'perc': 90, 'keret': 8})
        self.hibas('a plafon (10) fölött', korlat={'lepes': 3, 'alagens': 11, 'perc': 90, 'keret': 8})
        self.hibas('a plafon (120) fölött', korlat={'lepes': 3, 'alagens': 6, 'perc': 121, 'keret': 8})
        self.hibas('korlat.keret pozitív egész', korlat={'lepes': 3, 'alagens': 6, 'perc': 90})

    def test_bemenet_hibak(self):
        self.hibas('átfedő írható út', reszek=[{'id': 'a', 'feladat': 'f', 'irhato': ['eszkozok/b/x.py']},
                                               {'id': 'b', 'feladat': 'f', 'irhato': ['eszkozok/b/']}])
        self.hibas('kétszer áll', reszek=[{'id': 'a', 'feladat': 'f', 'irhato': ['x.py']}, {'id': 'a', 'feladat': 'f', 'irhato': ['y.py']}])
        self.hibas('írható út nélkül', reszek=[{'id': 'a', 'feladat': 'f', 'irhato': []}])
        self.hibas('reszek üres', reszek=[])
        self.hibas('ismeretlen mód', mod='gazda')
        self.hibas('args.mappa', mappa='C:/jel')
        self.hibas('abszolút út', mappa='naplok/KU14_meres/')
        self.hibas('args.alap hiányzik', alap='')


class ValodiTablaTeszt(unittest.TestCase):
    def test_valodi_tabla(self):
        ut = os.path.join(GYOKER, 'adat', 'terv_taskok.tsv')
        with open(ut, encoding='utf-8', newline='') as f:
            sorok = [x for x in f.read().replace('\r\n', '\n').split('\n') if x and not x.startswith('#')]
        fej = sorok[0].split('\t')
        self.assertIn('vegrehajtas', fej)
        i = fej.index('vegrehajtas')
        for x in sorok[1:]:
            m = x.split('\t')
            self.assertEqual(W.vegrehajtas_bont(m[i] if len(m) > i else '')['hibak'], [], m[:2])


WORKFLOW = os.path.join(GYOKER, '.github', 'workflows', 'ellenorzes.yml')


def _e2_e37_lepesek():
    """Az `e2_e37` job lépései szövegként, sorrendben (yaml-könyvtár nélkül: a CI-ben nincs telepítve)."""
    with open(WORKFLOW, encoding='utf-8') as f:
        szoveg = f.read().replace('\r\n', '\n')
    job = szoveg.split('\n  e2_e37:\n', 1)[1].split('\n  e1:\n', 1)[0]
    fej, *lepesek = job.split('\n      - name: ')
    return fej, lepesek


def _run_blokk(lepes):
    sorok = lepes.split('        run: |\n', 1)[1].split('\n')
    ki = []
    for s in sorok:
        if s.strip() and not s.startswith('          '):
            break
        ki.append(s[10:])
    return '\n'.join(ki)


def _bash():
    if os.name != 'nt':
        return shutil.which('bash')
    git = shutil.which('git')   # Windowson a PATH `bash`-e a WSL-é lehet: a Git saját bash-e kell
    mappa = os.path.dirname(git) if git else ''
    for _ in range(3):
        ut = os.path.join(mappa, 'bin', 'bash.exe')
        if mappa and os.path.isfile(ut):
            return ut
        mappa = os.path.dirname(mappa)
    return None


class HashOrWorkflowTeszt(unittest.TestCase):
    def setUp(self):
        self.fej, self.lepesek = _e2_e37_lepesek()

    def index(self, kezdet):
        talalat = [i for i, s in enumerate(self.lepesek) if s.startswith(kezdet)]
        self.assertEqual(len(talalat), 1, kezdet)
        return talalat[0]

    def test_or_az_f217_elott_es_zaro_lepes_a_vegen(self):
        orr = self.index('F218 merce hash-or (')
        zaro = self.index('F218 merce hash-or eredmenye')
        self.assertLess(orr, self.index('F217 -- generalt'))
        self.assertEqual(zaro, len(self.lepesek) - 1, 'a záró lépés a job utolsó lépése')
        self.assertIn('id: hashor\n', self.lepesek[orr])
        for i in (orr, zaro):
            self.assertIn("if: always() && github.event_name == 'pull_request'\n", self.lepesek[i])
            self.assertNotIn('continue-on-error', self.lepesek[i])
        self.assertIn('HASHOR_KILEPES: ${{ steps.hashor.outputs.kilepes }}', self.lepesek[zaro])
        self.assertNotIn('continue-on-error', self.fej)

    def futtat(self, szkript, **env):
        bash = _bash()
        if not bash:
            self.skipTest('bash nincs')
        # a GitHub alap shellje: bash -e
        return subprocess.run([bash, '-e', '-c', szkript], capture_output=True, text=True, encoding='utf-8',
                              env=dict(os.environ, **env))

    def test_bukott_or_tovabbmegy_es_kodot_ir(self):
        szkript = _run_blokk(self.lepesek[self.index('F218 merce hash-or (')])
        for kod in (0, 1, 2):
            with tempfile.TemporaryDirectory() as d:
                ki = os.path.join(d, 'out').replace(os.sep, '/')
                r = self.futtat('python() { return %d; }\n%s' % (kod, szkript), GITHUB_OUTPUT=ki)
                self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
                with open(ki, encoding='utf-8') as f:
                    self.assertEqual(f.read().strip(), 'kilepes=%d' % kod)
                self.assertIn('kilepes: %d' % kod, r.stdout)

    def test_zaro_lepes_itelete(self):
        szkript = _run_blokk(self.lepesek[self.index('F218 merce hash-or eredmenye')])
        self.assertEqual(self.futtat(szkript, HASHOR_KILEPES='0').returncode, 0)
        for kod in ('1', '2', ''):
            self.assertEqual(self.futtat(szkript, HASHOR_KILEPES=kod).returncode, 1, repr(kod))

    def test_osszegzo_job_a_job_eredmenyt_nezi(self):
        with open(WORKFLOW, encoding='utf-8') as f:
            osszegzo = f.read().replace('\r\n', '\n').split('\n  ellenorzes:\n', 1)[1].split('\n  titokkereses:', 1)[0]
        self.assertIn('needs: [e2_e37,', osszegzo)
        self.assertIn("grep -Eq 'failure|cancelled|skipped'", osszegzo)


if __name__ == '__main__':
    unittest.main(verbosity=1)
