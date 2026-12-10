#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""test_feladatok_kovetelmeny.py -- F296 követelmény-nyomvonal ellenőrzése."""

import os
import sys
import unittest

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import feladatok as F  # noqa: E402
from test_feladatok_fugges import Fixture  # noqa: E402


class KovetelmenyNyomvonalTest(Fixture):
    AZON = 'KOV-F296-1'
    IDEZET = 'az eredeti igény pontos mondata'
    REG = ('id\tidezet\tcel\tkorlat\telfogadas\tbizonyitek\n'
           '%s\t%s\tmegőrzött cél\tkötelező korlát\telfogadási feltétel\tjelentés és mérés\n' %
           (AZON, IDEZET))
    MATRIX = ('## Követelmény-nyomvonal\n\n'
              '| Azonosító | Értelmezett cél | Kötelező korlát | Elfogadási feltétel | Bizonyíték |\n'
              '| --- | --- | --- | --- | --- |\n'
              '| %s | megőrzött cél | kötelező korlát | elfogadási feltétel | jelentés és mérés |\n' % AZON)

    def setUp(self):
        super().setUp()
        os.makedirs(os.path.join(self.ut, 'adat'))
        with open(os.path.join(self.ut, 'adat', 'kovetelmenyek.tsv'), 'w', encoding='utf-8', newline='') as f:
            f.write(self.REG)

    def brief_szoveg(self, matrix=None, allapot='nem_indult'):
        matrix = self.MATRIX if matrix is None else matrix
        return ('---\n'
                'feladat: 297\n'
                'cim: Nyomvonal próba\n'
                'tipus: feladat\n'
                'fazis: folyamat\n'
                'modell: sonnet\n'
                'sav: SYSTEMS\n'
                'allapot: %s\n'
                'alap: bcd6aa0e\n'
                'merce_vakfolt: a rövid jegyzet nem bizonyítja az eredmény tényleges tartalmi megfelelését\n'
                'szerkeszto_szava: „%s” (2026-12-10, chat)\n'
                'kovetelmeny: [%s]\n'
                'ad: ellenőrizhető eredmény\n'
                'kovetkezo: Te: befogadás\n'
                'olvas: [IRANY.md]\n'
                'ir: [MUNKAMENET.md]\n'
                '---\n\n%s' % (allapot, self.IDEZET, self.AZON, matrix))

    def hibak(self, szoveg):
        ut = os.path.join(self.ut, 'F297_NYOMVONAL_BRIEF.md')
        with open(ut, 'w', encoding='utf-8', newline='') as f:
            f.write(szoveg)
        return [h[1] for h in F.ellenoriz(F.briefek_beolvas(self.ut), self.ut)]

    def test_teljes_nyomvonal_elfogadott(self):
        self.assertEqual(self.hibak(self.brief_szoveg()), [])

    def test_hianyzo_jegyzekrekord_hiba(self):
        with open(os.path.join(self.ut, 'adat', 'kovetelmenyek.tsv'), 'w', encoding='utf-8', newline='') as f:
            f.write('id\tidezet\tcel\tkorlat\telfogadas\tbizonyitek\n')
        self.assertTrue(any('nincs ilyen sor' in h for h in self.hibak(self.brief_szoveg())))

    def test_eltero_matrix_hiba(self):
        torzs = self.MATRIX.replace('megőrzött cél', 'más cél')
        self.assertTrue(any('Követelmény-nyomvonal sora hiányzik vagy eltér' in h
                            for h in self.hibak(self.brief_szoveg(torzs))))

    def test_ismetelt_azonosito_hiba(self):
        szoveg = self.brief_szoveg().replace('kovetelmeny: [%s]' % self.AZON,
                                              'kovetelmeny: [%s, %s]' % (self.AZON, self.AZON))
        self.assertTrue(any('ismétlődő azonosító' in h for h in self.hibak(szoveg)))

    def test_hibas_azonosito_alak_hiba(self):
        szoveg = self.brief_szoveg().replace(self.AZON, 'ROSSZ-1')
        self.assertTrue(any('hibás azonosító' in h for h in self.hibak(szoveg)))

    def test_lezart_feladatnal_jelentes_kotelezo(self):
        hibak = self.hibak(self.brief_szoveg(allapot='lezarva'))
        self.assertTrue(any('hiányzik a jelentés' in h for h in hibak))

    def test_atado_es_jelentes_azonositot_visz(self):
        os.makedirs(os.path.join(self.ut, 'naplok'))
        atado = os.path.join(self.ut, 'naplok', 'F297_atado.md')
        with open(atado, 'w', encoding='utf-8') as f:
            f.write(self.AZON + '\n' + self.IDEZET + '\n')
        jelentes = os.path.join(self.ut, 'naplok', 'F297_jelentes.md')
        with open(jelentes, 'w', encoding='utf-8') as f:
            f.write('**A szerkesztő szava:** „%s” — eredmény. %s\n' % (self.IDEZET, self.AZON))
        self.assertEqual(self.hibak(self.brief_szoveg(allapot='lezarva')), [])


if __name__ == '__main__':
    unittest.main(verbosity=1)
