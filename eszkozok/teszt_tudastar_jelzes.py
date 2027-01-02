#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""A tudastar_jelzes.py tesztje ideiglenes tudástár-mappával; a settings.json SessionStart-bejegyzését is nézi."""

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ITT = Path(__file__).resolve().parent
sys.path.insert(0, str(ITT))

import tudastar_jelzes as tj  # noqa: E402

HAROM = ['Alma', '**Körte** és szilva', 'Barack']


def nyitolap(temak):
    sorok = ['# Kezdd itt', '', '## Tervek', '| Kérdés | Fájl |', '|---|---|', '| Nem téma | x |', '',
             '## Témák', '| Téma | Mi van meg | Fájl |', '|---|---|---|']
    sorok += ['| %s | leírás | [t](t.md) |' % t for t in temak]
    sorok += ['- 2026-12-24: tábla utáni listaelem', '## Más', '| Ez sem téma | x |']
    return '\n'.join(sorok) + '\n'


class TudastarJelzes(unittest.TestCase):
    def setUp(self):
        self.mappa = tempfile.TemporaryDirectory()
        self.addCleanup(self.mappa.cleanup)
        self.lap = Path(self.mappa.name) / 'KEZDD_ITT.md'

    def futtat(self, szoveg=None):
        if szoveg is not None:
            self.lap.write_text(szoveg, encoding='utf-8')
        kornyezet = dict(os.environ, TUDASTAR_GYOKER=self.mappa.name)
        eredmeny = subprocess.run([sys.executable, str(ITT / 'tudastar_jelzes.py')], env=kornyezet, input=b'{}',
                                  capture_output=True, timeout=30)
        self.assertEqual(eredmeny.returncode, 0, eredmeny.stderr)
        self.assertEqual(eredmeny.stderr, b'')
        return eredmeny.stdout.decode('utf-8').splitlines()

    def test_harom_tema(self):
        sorok = self.futtat(nyitolap(HAROM))
        self.assertEqual(len(sorok), 2)
        self.assertIn(str(self.lap), sorok[0])
        self.assertTrue(sorok[0].endswith('Témái: Alma · Körte és szilva · Barack.'), sorok[0])
        self.assertEqual(sorok[1], tj.MASODIK_SOR)

    def test_uj_tema_magatol_megjelenik(self):
        self.futtat(nyitolap(HAROM))
        self.assertIn('Barack · Dió.', self.futtat(nyitolap(HAROM + ['Dió']))[0])

    def test_hianyzo_nyitolap_nema(self):
        self.assertEqual(self.futtat(), [])

    def test_rossz_tabla(self):
        for szoveg in ('# nincs témaszakasz\n', '## Témák\nszöveg\n', '## Témák\n| Téma |\n|---|\n',
                       '## Témák\n| a |\n| b |\n| c |\n'):
            sorok = self.futtat(szoveg)
            self.assertEqual(len(sorok), 2, szoveg)
            self.assertIn('a témalista nem olvasható', sorok[0])

    def test_nem_utf8_nyitolap(self):
        self.lap.write_bytes(b'\xff\xfe\x00rossz')
        self.assertIn('a témalista nem olvasható', self.futtat()[0])

    def test_hosszu_lista_vagva(self):
        nevek = ['Téma %02d %s' % (i, 'x' * 30) for i in range(40)]
        lista = self.futtat(nyitolap(nevek))[0].split('Témái: ')[1]
        self.assertLessEqual(len(lista), tj.LISTA_KORLAT + 1)
        bent = lista.count('Téma ')
        self.assertTrue(lista.endswith('és még %d téma.' % (40 - bent)), lista)
        self.assertLessEqual(len(tj.temalista(['y' * 900, 'z'])), tj.LISTA_KORLAT)

    def test_settings_hook(self):
        beallitas = json.loads((ITT.parent / '.claude' / 'settings.json').read_text(encoding='utf-8'))
        bejegyzesek = beallitas['hooks']['SessionStart']
        sajat = [b for b in bejegyzesek if any('tudastar_jelzes.py' in h['command'] for h in b['hooks'])]
        self.assertEqual(len(sajat), 1)
        self.assertEqual(set(sajat[0]['matcher'].split('|')), {'startup', 'resume', 'clear', 'compact'})
        self.assertEqual(sajat[0]['hooks'][0]['timeout'], 10)
        self.assertTrue(sajat[0]['hooks'][0]['command'].endswith('|| true'))
        self.assertTrue(any(b.get('matcher') == 'compact' and 'kontextus_figyelo.py' in b['hooks'][0]['command']
                            for b in bejegyzesek))


if __name__ == '__main__':
    unittest.main()
