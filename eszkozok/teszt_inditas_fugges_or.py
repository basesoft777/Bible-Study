#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""teszt_inditas_fugges_or.py -- az inditas_fugges_or.py egységtesztje. Futtatás: python eszkozok/teszt_inditas_fugges_or.py"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import inditas_fugges_or as ff  # noqa: E402
import ideiglenes_hely as IH  # noqa: E402

ALAP = 'alap: a szerkesztő, 2026-12-19: „Igen, készüljön”\nSzerep: gazda, kért modell claude-opus-5-5.\n'
JO = 'Függés: main-en kell: semmi; lapot generál: nem; ütközik: nem.\n'


def be(prompt, eszkoz=ff.ESZKOZ, **tobb):
    m = {'title': 'gazda · indult 2026-12-19 10:00'}
    if prompt is not None:
        m['prompt'] = prompt
    m.update(tobb)
    return json.dumps({'tool_name': eszkoz, 'tool_input': m}).encode('utf-8')


class InditasFugges(unittest.TestCase):
    def test_van_sor_at(self):
        self.assertIsNone(ff.feldolgoz(be(ALAP + 'Munkafa: x\n' + JO + 'Feladat: y')))
        self.assertIsNone(ff.feldolgoz(be(ALAP + 'Függés: main-en kell: PR 1279; lapot generál: igen; ütközik: claude/x.')))

    def test_hianyzik_deny(self):
        u = ff.feldolgoz(be(ALAP + 'Feladat: y'))
        self.assertIsNotNone(u)
        self.assertIn('hiányzik a `Függés:` sor', u)

    def test_hianyos_tag_deny(self):
        u = ff.feldolgoz(be(ALAP + 'Függés: main-en kell: semmi; ütközik: nem.'))
        self.assertIn('lapot generál', u)
        u = ff.feldolgoz(be(ALAP + 'Függés: main-en kell: semmi; lapot generál: talán; ütközik: nem.'))
        self.assertIn('lapot generál', u)
        u = ff.feldolgoz(be(ALAP + 'Függés: main-en kell: ; lapot generál: nem; ütközik: nem.'))
        self.assertIn('main-en kell', u)
        u = ff.feldolgoz(be(ALAP + 'Függés: main-en kell: semmi; lapot generál: nem; ütközik: .'))
        self.assertIn('ütközik', u)

    def test_prozaban_emlitett_fuggés_nem_sor(self):
        jo = ALAP + JO
        for proza in ('Korlátok: a Függés: sort ne írd át.', 'Feladat: az 5. pont (Függés: sor) szerint', 'Megjegyzés: main-függés: PR 1290 kell előbb.'):
            self.assertIsNone(ff.feldolgoz(be(jo + proza)), proza)
        u = ff.feldolgoz(be(ALAP + 'Korlátok: a Függés: sort ne írd át.'))
        self.assertIn('hiányzik a `Függés:` sor', u)

    def test_magyarazatos_ertek_at(self):
        for sor in ('Függés: main-en kell: semmi; lapot generál: igen (EL-12 lapja); ütközik: nem.',
                    'Függés: main-en kell: PR 1290 -> merge előbb; lapot generál: nem; ütközik: nem. ⚠ szerkesztői szó: „a <PR> után” (IRANY.md)'):
            self.assertIsNone(ff.feldolgoz(be(ALAP + sor)), sor)

    def test_nem_gazdaindito_at(self):
        self.assertIsNone(ff.feldolgoz(be('Utód: folytasd az átadót.\nFeladat: y')))
        self.assertIsNone(ff.feldolgoz(be('\n\n  Orkesztrátor-utód brief\nalap: később')))
        self.assertIsNone(ff.feldolgoz(be(None)))

    def test_alap_nagybetu_es_ures_elosor(self):
        self.assertIsNotNone(ff.feldolgoz(be('\n  Alap: x\nFeladat')))

    def test_agens_sora_es_szamozas_at(self):
        self.assertIsNone(ff.feldolgoz(be(ALAP + 'F300 lapjavítás — ' + JO)))
        self.assertIsNone(ff.feldolgoz(be(ALAP + '5. ' + JO)))
        self.assertIsNone(ff.feldolgoz(be(ALAP + '**Függés:** main-en kell: semmi; lapot generál: nem; ütközik: nem.')))

    def test_kitoltetlen_minta_deny(self):
        self.assertIsNotNone(ff.feldolgoz(be(ALAP + ff.MINTA)))
        self.assertIsNotNone(ff.feldolgoz(be(ALAP + 'Függés: main-en kell: semmi; lapot generál: igen/nem; ütközik: nem.')))
        self.assertIsNotNone(ff.feldolgoz(be(ALAP + 'Függés: main-en kell: <ág>; lapot generál: nem; ütközik: nem.')))

    def test_orkesztrator_utod_cim_at(self):
        self.assertIsNone(ff.feldolgoz(be(ALAP, title='Orkesztrátor · indult 2026-12-19 10:00 (előd után)')))

    def test_csomagolt_sorok_at(self):
        for sor in ('F300: lapjavítás — ' + JO, '`' + JO.strip() + '`', '* ' + JO, '> ' + JO, '- ' + JO):
            self.assertIsNone(ff.feldolgoz(be(ALAP + sor)), sor)

    def test_csomagolt_helyorzo_deny(self):
        for sor in ('Függés: main-en kell: `<ág/PR vagy semmi>`; lapot generál: nem; ütközik: nem.',
                    'Függés: main-en kell: semmi; lapot generál: nem; ütközik: „<ág vagy nem>”.',
                    'Függés: **main-en kell:** <ág/PR vagy semmi>; lapot generál: nem; ütközik: nem.',
                    'Függés: main-en kell: …; lapot generál: nem; ütközik: nem.'):
            self.assertIsNotNone(ff.feldolgoz(be(ALAP + sor)), sor)

    def test_tobb_sor_mindegyike_teljes(self):
        jo = 'A — ' + JO
        rossz = 'B — Függés: main-en kell: <ág/PR vagy semmi>; lapot generál: igen/nem; ütközik: <ág vagy nem>.'
        self.assertIsNone(ff.feldolgoz(be(ALAP + jo + 'C — ' + JO)))
        self.assertIsNotNone(ff.feldolgoz(be(ALAP + jo + rossz)))

    def test_hosszkorlat(self):
        rovid = ALAP + JO + 'Brief: C:/közös/brief.md\n'
        self.assertIsNone(ff.feldolgoz(be(rovid)))
        hatar = rovid + 'x' * (ff.PROMPT_MAX - len(rovid))
        self.assertEqual(len(hatar), ff.PROMPT_MAX)
        self.assertIsNone(ff.feldolgoz(be(hatar)))
        u = ff.feldolgoz(be(hatar + 'x'))
        self.assertIsNotNone(u)
        self.assertIn('a briefet a közös mappába írd, és az útját add át', u)
        # a hosszú prompt a Függés-sorral együtt is elutasított; az Orkesztrátor-utód sem kivétel
        self.assertIsNotNone(ff.feldolgoz(be(rovid + 'x' * 2000, title='Orkesztrátor · indult 2026-12-19 10:00')))

    def test_proposal_id_hosszan_is_at(self):
        self.assertIsNone(ff.feldolgoz(be(ALAP + 'x' * 3000, proposal_id='task_ab12')))

    def test_proposal_id_at(self):
        self.assertIsNone(ff.feldolgoz(be(ALAP, proposal_id='task_ab12')))

    def test_ertelmezhetetlen_at(self):
        for nyers in (b'', b'nem json', b'[]', b'{"tool_name": 5}', json.dumps({'tool_name': ff.ESZKOZ, 'tool_input': 'x'}).encode()):
            self.assertIsNone(ff.feldolgoz(nyers))

    def test_mas_eszkoz_at(self):
        self.assertIsNone(ff.feldolgoz(be(ALAP, eszkoz='mcp__ccd_session_mgmt__set_session_title')))

    def test_hook_kimenet(self):
        ut = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'inditas_fugges_or.py')
        r = subprocess.run([sys.executable, ut], input=be(ALAP), capture_output=True)
        self.assertEqual(r.returncode, 0)
        v = json.loads(r.stdout.decode('utf-8'))
        self.assertEqual(v['hookSpecificOutput']['permissionDecision'], 'deny')
        r = subprocess.run([sys.executable, ut], input=be(ALAP + JO), capture_output=True)
        self.assertEqual((r.returncode, r.stdout), (0, b''))
        r = subprocess.run([sys.executable, ut], input=b'nem json', capture_output=True)
        self.assertEqual((r.returncode, r.stdout), (0, b''))


class TervSorTabla(unittest.TestCase):
    """A tervlépésre hivatkozó `Függés:` sor ellenőrzése az adat/terv_lepesek.tsv-ből (a brief 3. pontja, terv 3.21)."""
    FEJ = 'szal\tlepes\tleiras\tallapot\thivatkozas\tsorrend\tfugg\tkesz_merce\tszerep\n'

    def setUp(self):
        self.g = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.g, True)
        os.makedirs(os.path.join(self.g, 'adat'))
        sorok = ['241\tKI1\tx\tkesz\tPR #1\t\t\tm\tgazda', '241\tKI2\tx\tnyitott\t\t\tKI1\tm\tgazda',
                 '241\tKI3\tx\tnyitott\t\t\tKI1,KI2\tm\tgazda', '241\tKI4\tx\telvetve\tDT1001\t\t\tm\tgazda']
        with open(os.path.join(self.g, 'adat', 'terv_lepesek.tsv'), 'w', encoding='utf-8', newline='\n') as f:
            f.write('# t\n' + self.FEJ + '\n'.join(sorok) + '\n')

    MENET_JO = 'Menet: a terv rendje szerint (naplok/F241_KIADASI_TERV_2026-12-19.md; D46 4.).\n'

    def prompt(self, lepes, main_en='semmi', menet=MENET_JO):
        return ALAP + '241 %s — Függés: main-en kell: %s; lapot generál: nem; ütközik: nem.\n' % (lepes, main_en) + menet

    def test_jo(self):
        self.assertIsNone(ff.vizsgal(self.prompt('KI2', 'KI1 kész (PR #1 MERGED)'), self.g))
        self.assertIsNone(ff.vizsgal(self.prompt('KI2', 'semmi'), self.g))   # KI1 a táblában kész
        self.assertIsNone(ff.vizsgal(self.prompt('KI3', 'KI2 kész (élő: PR #2 MERGED)'), self.g))

    def test_nem_letezo_lepes(self):
        self.assertIn('nem létezik', ff.vizsgal(self.prompt('KI9'), self.g))

    def test_kesz_vagy_elvetett_lepes(self):
        self.assertIn('kész vagy elvetett', ff.vizsgal(self.prompt('KI1'), self.g))
        self.assertIn('kész vagy elvetett', ff.vizsgal(self.prompt('KI4'), self.g))

    def test_nem_teljesult_fuggés(self):
        u = ff.vizsgal(self.prompt('KI3', 'KI1 kész'), self.g)
        self.assertIn('nem teljesült: KI2', u)
        u = ff.vizsgal(self.prompt('KI3', 'KI2 vár (KI1)'), self.g)
        self.assertIn('nem teljesült: KI2', u)

    def test_hivatkozas_nelkuli_sor_marad(self):
        self.assertIsNone(ff.vizsgal(ALAP + JO, self.g))

    def test_keszenleti_inditas_nem_vizsgalja_a_fuggest(self):
        p = self.prompt('KI3', 'KI2 fut (PR #2)') + 'Várj a kapitány jelére; addig csak olvasol.\n'
        self.assertIsNone(ff.vizsgal(p, self.g))
        self.assertIn('nem létezik', ff.vizsgal(p.replace('KI3', 'KI9'), self.g))
        self.assertIn('kész vagy elvetett', ff.vizsgal(p.replace('KI3', 'KI1'), self.g))

    def test_nincs_tabla_atmegy(self):
        self.assertIsNone(ff.vizsgal(self.prompt('KI9'), tempfile.mkdtemp()))

    def test_a_valodi_tabla_es_a_futtato_kimenete(self):
        import terv_futtat as T
        f = T.Futtato(ff.GYOKER, '241', offline=True)
        f.szamol_mind()
        szoveg, mezok = T.szabad_kimenet(f, 'local_x', __import__('datetime').datetime(2026, 12, 19, 12, 0), None)
        for x in mezok:
            if x['mezok']:
                self.assertIsNone(ff.vizsgal(x['mezok']['prompt']), x['lepes'])
        szoveg, mezok = T.szabad_kimenet(f, 'local_x', __import__('datetime').datetime(2026, 12, 19, 12, 0), None, keszenlet=True)
        for x in mezok:
            if x['mezok']:
                self.assertIsNone(ff.vizsgal(x['mezok']['prompt']), x['lepes'])


class TervMenet(TervSorTabla):
    """Tervlépésnél a `Menet:` sor a terv saját ellenőrzési rendjére hivatkozik, az /elteres K-sora nélkül (F241-KU12.2)."""
    REGI = ('Menet: a kódolás alágensben, kifejezett model: sonnet; független ellenőr Opus (fuggetlen-ellenor, model: opus) a base..head diffre; '
            'ELTÉRÉS-nél javítókör, utána újraellenőrzés a különbségre; a körkorlát az /elteres K-szabálya.\n')

    def test_jo_menet(self):
        self.assertIsNone(ff.vizsgal(self.prompt('KI2'), self.g))

    def test_menet_nelkul(self):
        self.assertIn('hiányzik a Menet: sor', ff.vizsgal(self.prompt('KI2', menet=''), self.g))

    def test_menet_utvonal_nelkul(self):
        u = ff.vizsgal(self.prompt('KI2', menet='Menet: a kódolás alágensben, model: sonnet.\n'), self.g)
        self.assertIn('nincs naplok/…md tervútvonal', u)

    def test_regi_altalanos_sor_es_k_alak(self):
        self.assertIn('/elteres K-sora', ff.vizsgal(self.prompt('KI2', menet=self.REGI), self.g))
        self.assertIn('/elteres K-sora', ff.vizsgal(self.prompt('KI2', menet=self.REGI.replace('K-szabálya', 'K=2')), self.g))
        m = 'Menet: a terv rendje (naplok/F241_KIADASI_TERV_2026-12-19.md); a `/elteres` K-sora szerint.\n'
        self.assertIn('/elteres K-sora', ff.vizsgal(self.prompt('KI2', menet=m), self.g))

    def test_tagado_emlites_atmegy(self):
        for k in ('az /elteres K-sora itt nem áll', '(az /elteres K-sora nélkül)', 'az `/elteres` K-sora itt nem érvényes'):
            m = 'Menet: a terv rendje (naplok/F241_KU12_TERV_2026-12-21.md; D46 4.); %s.\n' % k
            self.assertIsNone(ff.vizsgal(self.prompt('KI2', menet=m), self.g), k)

    def test_gazda_indit_7a_szovege_atmegy(self):
        with open(os.path.join(ff.GYOKER, '.claude', 'commands', 'gazda-indit.md'), encoding='utf-8') as f:
            pont = next(s for s in f.read().splitlines() if s.startswith('7. Menet'))
        a = pont[pont.index('(a)') + 3:pont.index('(b)')]
        self.assertIn('K-sora itt nem áll', a)
        self.assertIsNone(ff.vizsgal(self.prompt('KI2', menet='Menet: %s\n' % a), self.g))

    def test_tagadas_mellett_valodi_k_sor_hiba(self):
        for k in ('/elteres K=2', '/elteres K = 2', 'újraellenőrzés nélkül a körkorlát az /elteres K-szabálya',
                  'az /elteres K-sora itt nem áll; a körkorlát /elteres K=2'):
            m = 'Menet: a terv rendje (naplok/F241_KU12_TERV_2026-12-21.md); %s.\n' % k
            self.assertIn('/elteres K-sora', ff.vizsgal(self.prompt('KI2', menet=m), self.g) or '', k)

    def test_hivatkozas_nelkuli_sor_regi_menettel_at(self):
        self.assertIsNone(ff.vizsgal(ALAP + JO + self.REGI, self.g))

    def test_keszenleti_prompt_menet_nelkul(self):
        p = self.prompt('KI3', 'KI2 fut (PR #2)', menet='') + 'Várj a kapitány jelére; addig csak olvasol.\n'
        self.assertIn('hiányzik a Menet: sor', ff.vizsgal(p, self.g))

    def test_tabla_nelkuli_gyoker_is_ellenorzi(self):
        self.assertIn('hiányzik a Menet: sor', ff.vizsgal(self.prompt('KI2', menet=''), tempfile.mkdtemp()))
        self.assertIsNone(ff.vizsgal(self.prompt('KI2'), tempfile.mkdtemp()))

    def test_szamozott_backtickes_menet(self):
        m = '7. `Menet: a terv rendje szerint (naplok/F241_KU12_TERV_2026-12-21.md; D46 4.)`\n'
        self.assertIsNone(ff.vizsgal(self.prompt('KI2', menet=m), self.g))

    def test_futtato_tervfajl_valasztasa(self):
        import terv_futtat as T
        s = {'szal': '241', 'hivatkozas': 'ág claude/x; naplok/F241_KU12_TERV_2026-12-21.md, „KU12.2” pont'}
        self.assertEqual(T.terv_fajl(s), 'naplok/F241_KU12_TERV_2026-12-21.md')
        s = {'szal': '241', 'hivatkozas': 'PR #5'}
        self.assertEqual(T.terv_fajl(s), T.SZALAK['241']['terv'])


if __name__ == '__main__':
    with IH.teszt_hely():
        unittest.main()
