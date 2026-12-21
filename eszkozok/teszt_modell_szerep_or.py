#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""teszt_modell_szerep_or.py -- a modell_szerep_or.py egységtesztje. Futtatás: python eszkozok/teszt_modell_szerep_or.py"""
import json
import os
import sys
import unittest

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import modell_szerep_or as ms  # noqa: E402


def be(cim, modell=None, eszkoz=ms.ESZKOZ, effort=None, context=None):
    m = {'title': cim, 'prompt': 'x'}
    if modell is not None:
        m['model'] = modell
    if effort is not None:
        m['effort'] = effort
    if context is not None:
        m['context'] = context
    return json.dumps({'tool_name': eszkoz, 'tool_input': m}).encode('utf-8')


GAZDA = 'F296 gazda · indult 2026-12-13 14:05'
KODOLO = 'F296 kódoló · indult 2026-12-13 14:05'


class ModellSzerep(unittest.TestCase):
    def test_gazda_sonnet_deny(self):
        u, f = ms.feldolgoz(be(GAZDA, 'sonnet'))
        self.assertIsNotNone(u)
        self.assertIn('`opus`', u)
        self.assertIsNotNone(ms.feldolgoz(be(GAZDA, 'claude-sonnet-5-5'))[0])

    def test_gazda_opus_at(self):
        for m in ('opus', 'opus[1m]', 'claude-opus-5-5', '"Opus"'):
            self.assertEqual(ms.feldolgoz(be(GAZDA, m)), (None, None), m)

    def test_kodolo_sonnet_at(self):
        self.assertEqual(ms.feldolgoz(be(KODOLO, 'sonnet')), (None, None))

    def test_kodolo_opus_figyelmeztet(self):
        u, f = ms.feldolgoz(be(KODOLO, 'opus'))
        self.assertIsNone(u)
        self.assertIn('sonnet', f)

    def test_kodolo_haiku_deny(self):
        self.assertIsNotNone(ms.feldolgoz(be(KODOLO, 'haiku'))[0])

    def test_ellenor_mindig_opus(self):
        self.assertIsNotNone(ms.feldolgoz(be('F296 független ellenőr', 'sonnet'))[0])
        self.assertEqual(ms.feldolgoz(be('F296 független ellenőr', 'opus')), (None, None))
        self.assertIsNotNone(ms.feldolgoz(be('állítás-ellenőr · indult x', 'sonnet'))[0])

    def test_orkesztrator_es_utod(self):
        self.assertIsNotNone(ms.feldolgoz(be('Orkesztrátor · indult 2026-12-13 14:05 (előd után)', 'sonnet'))[0])
        self.assertIsNotNone(ms.feldolgoz(be('F241 utód · indult x', 'sonnet'))[0])
        self.assertIsNotNone(ms.feldolgoz(be('F241 generátor-gazda · indult x', 'sonnet'))[0])

    def test_hianyzo_model(self):
        u, f = ms.feldolgoz(be(GAZDA))
        self.assertIsNone(u)
        self.assertIn('1M', f)
        self.assertEqual(ms.feldolgoz(be(KODOLO)), (None, None))  # nem 1M szerep
        self.assertEqual(ms.feldolgoz(be(GAZDA, '')), ms.feldolgoz(be(GAZDA)))

    def test_ismeretlen_szerep_at(self):
        self.assertEqual(ms.feldolgoz(be('Valami más · indult x', 'sonnet')), (None, None))

    def test_masik_eszkoz_es_hibas_bemenet(self):
        self.assertEqual(ms.feldolgoz(be(GAZDA, 'sonnet', 'Bash')), (None, None))
        self.assertEqual(ms.feldolgoz(b'nem json'), (None, None))
        self.assertEqual(ms.feldolgoz(b''), (None, None))

    def test_tabla_ervenyes(self):
        for sz in ms.betolt()[0]:
            self.assertTrue(sz['kulcsszavak'] and sz['elfogadott'])
            self.assertTrue(set(sz['ajanlott']) <= set(sz['elfogadott']))
            self.assertTrue(sz['effort_min'] is None or sz['effort_min'] in ms.EFFORT_SOR, sz['szerep'])

    def test_szerep_csak_a_cim_elejebol(self):
        def sz(c):
            r = ms.szerep_a_cimbol(c, ms.betolt()[0])
            return r['szerep'].split(' ')[0] if r else None
        self.assertEqual(sz('F297 kódoló · E28 ellenőrző kapu'), 'kódoló')
        self.assertEqual(sz('Orkesztrátor · indult x (F296 ellenőrzés után)'), 'orkesztrátor')
        self.assertIsNone(sz('F300 gazdaságos tesztfutás'))
        self.assertEqual(sz('F297 mérő programozása (F241 gazda terve)'), 'kódoló')
        self.assertEqual(sz('Orkesztrátor (F241 gazda után) · indult x'), 'orkesztrátor')
        self.assertEqual(sz('Kapitány (F241) · indult 2026-12-21 20:10 (b7ad8861 után)'), 'orkesztrátor')  # F241-D53
        self.assertEqual(sz('kapitany · ékezet nélkül'), 'orkesztrátor')
        self.assertEqual(sz('F241-D53 gazda · a kapitány kérésére'), 'gazda')
        self.assertIsNone(ms.feldolgoz(be('F300 gazdaságos tesztfutás', 'sonnet'))[0])
        self.assertIsNone(ms.feldolgoz(be('F297 kódoló · E28 ellenőrző kapu', 'sonnet'))[0])

    def test_deny_uzenet_a_brief_elsobbsegevel(self):
        self.assertIn('kódoló', ms.feldolgoz(be(GAZDA, 'sonnet'))[0])

    def test_mert_ablak(self):
        sz, ab = ms.betolt()
        self.assertIsNotNone(ms.vizsgal(GAZDA, 'opus', sz, {'opus': '200k'})[0])
        self.assertEqual(ms.vizsgal(GAZDA, 'opus', sz, ab), (None, None))
        self.assertEqual(ms.vizsgal(GAZDA, 'opus[1m]', sz, {'opus': '200k'}), (None, None))

    def test_ellenorzes_es_ellenorzo_cim(self):
        for c in ('PR 1205 független ellenőrzés · indult x', 'F297 ellenőrző · indult x', 'PR 1205 ellenorzes', 'ellenorzo'):
            self.assertIsNotNone(ms.feldolgoz(be(c, 'sonnet'))[0], c)
            self.assertEqual(ms.feldolgoz(be(c, 'opus')), (None, None), c)
        self.assertIsNone(ms.feldolgoz(be('F297 kódoló · E28 ellenőrző kapu', 'sonnet'))[0])

    def test_orkesztrator_effort(self):
        ork = 'Orkesztrátor · indult 2026-12-13 20:00 (előd után)'
        for e in ('medium', 'high', 'xhigh', 'max'):
            self.assertEqual(ms.feldolgoz(be(ork, 'opus', effort=e)), (None, None), e)
        for e in (None, 'low', 'ismeretlen'):
            u, f = ms.feldolgoz(be(ork, 'opus', effort=e))
            self.assertIsNotNone(u, e)
            self.assertIn('effort: "medium"', u)
            self.assertIn('eszkozok/modell_szerepek.json', u)
            self.assertIn('set_session_effort self medium', u)

    def test_kapitany_effort(self):
        """F241-D53: a „Kapitány …” cím az orkesztrátor-sor: Opus, effort legalább medium."""
        kap = 'Kapitány (F241) · indult 2026-12-21 20:10 (b7ad8861 után)'
        self.assertIsNotNone(ms.feldolgoz(be(kap, 'sonnet', effort='medium'))[0])
        self.assertEqual(ms.feldolgoz(be(kap, 'opus', effort='medium')), (None, None))
        self.assertIn('effort: "medium"', ms.feldolgoz(be(kap, 'opus', effort='low'))[0])

    def test_modell_az_effort_elott(self):
        ork = 'Orkesztrátor · indult 2026-12-13 20:00'
        u, f = ms.feldolgoz(be(ork, 'sonnet', effort='high'))
        self.assertIsNotNone(u)
        self.assertIn('modellje', u)
        u, f = ms.feldolgoz(be(ork, 'sonnet'))
        self.assertIn('modellje', u)
        self.assertNotIn('effort: "medium"', u)
        u, f = ms.feldolgoz(be(ork, 'opus'))
        self.assertIn('effort: "medium"', u)
        self.assertIn('context: "fresh"', u)

    def test_ervenytelen_effort_min(self):
        sz = [dict(s) for s in ms.betolt()[0]]
        for s in sz:
            if s['szerep'] == 'orkesztrátor':
                s['effort_min'] = 'magas'
        ork = 'Orkesztrátor · indult x'
        self.assertIn('érvénytelen', ms.vizsgal(ork, 'opus', sz, None, 'high')[0])
        self.assertIn('modellje', ms.vizsgal(ork, 'sonnet', sz, None, 'high')[0])

    def test_gazda_effort_nincs_kikotes(self):
        self.assertEqual(ms.feldolgoz(be(GAZDA, 'opus')), (None, None))
        self.assertEqual(ms.feldolgoz(be(GAZDA, 'opus', effort='low')), (None, None))
        self.assertEqual(ms.feldolgoz(be(KODOLO, 'sonnet', effort='medium')), (None, None))


    def test_effort_min_kisbetusites(self):
        """F241: a tábla `effort_min` értéke kis/nagybetűtől függetlenül érvényes (mint a betöltő ellenőrzése)."""
        sz = [dict(x) for x in ms.betolt()[0]]
        for x in sz:
            if x['effort_min'] is not None:
                x['effort_min'] = x['effort_min'].upper()
        ork = 'Orkesztrátor · indult x'
        self.assertIsNone(ms.vizsgal(ork, 'opus', sz, None, 'high')[0])
        self.assertIn('effort: "medium"', ms.vizsgal(ork, 'opus', sz, None, 'low')[0])

    def test_effort_deny_nincs_idezet(self):
        """F241: az általános effort-deny a táblából hivatkozik az effort_min-re, szerkesztői idézet nélkül."""
        u, _ = ms.feldolgoz(be('Orkesztrátor · indult x', 'opus', effort='low'))
        self.assertIn('`effort_min`-je: medium', u)
        self.assertNotIn('Oreksztrátor mindig', u)

    def test_fork_effort_min_deny(self):
        """F241: `context: "fork"` + effort-minimumos szerep: deny (a fork az effortot figyelmen kívül hagyja); szerepfüggetlen szöveg."""
        ork = 'Orkesztrátor · indult x'
        u, f = ms.feldolgoz(be(ork, 'opus', effort='high', context='fork'))
        self.assertIn('fork', u)
        self.assertIn('fresh', u)
        self.assertNotIn('orkesztrátor-utód', u)
        self.assertEqual(ms.feldolgoz(be(ork, 'opus', effort='high', context='fresh')), (None, None))
        self.assertEqual(ms.feldolgoz(be(GAZDA, 'opus', context='fork')), (None, None))
        u2, _ = ms.feldolgoz(be(ork, 'opus', effort='low', context='fresh'))
        self.assertNotIn('orkesztrátor-utód', u2)

    def test_hibas_tabla_json_nem_effort_hiba(self):
        """F241: nem olvasható (hibás JSON) tábla: nincs deny, és a stderr nem effort_min-hibát hamisít."""
        import io
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            ut = os.path.join(d, 'rossz.json')
            with open(ut, 'w', encoding='utf-8') as fh:
                fh.write('{ nem json')
            regi, ms.TABLA = ms.TABLA, ut
            orig = ms.betolt.__defaults__
            ms.betolt.__defaults__ = (ut, True)
            hiba, sys.stderr = sys.stderr, io.StringIO()
            try:
                self.assertEqual(ms.feldolgoz(be('Orkesztrátor · indult x', 'opus', effort='low')), (None, None))
                kimenet = sys.stderr.getvalue()
            finally:
                sys.stderr = hiba
                ms.betolt.__defaults__ = orig
                ms.TABLA = regi
            self.assertNotIn('effort_min', kimenet)
            self.assertIn('nem olvasható', kimenet)

if __name__ == '__main__':
    unittest.main()
