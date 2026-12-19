#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
teszt_ures_szakasz.py — az üres szakasz kapu (`eszkozok/ures_szakasz.py`) tesztje.

Az ismerten jó és rossz esetek: üres szakasz (címsor + bevezető) → HIBA; tartalommal → nem HIBA;
csak „nincs adat” mondattal → jelzett_hiany; az alszakaszok helyes kezelése (a szülő nem üres, a
saját bevezetővel nem rendelkező alszakasz üres). A mintaillesztést is ez ellenőrzi (a helyőrzők
a sablonmondatban bármilyen szöveggel illeszkednek). Futtatás: python eszkozok/teszt_ures_szakasz.py
"""
import os
import shutil
import sys
import tempfile
import unittest

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ESZKOZOK = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ESZKOZOK)
import ures_szakasz as USZ  # noqa: E402

SABLON_FEJ = 'kulcs\tmondat'
BEVEZETO = 'Ez a bevezető mondat a kilencedik szakaszhoz, elég hosszú ahhoz, hogy felismerhető legyen.'
NINCS_ADAT = 'A vizsgált helyekhez ez a szócikk nem közöl értelmező tanút.'
# Helyőrzős sablon: a {…} helyén bármilyen szöveg állhat.
HELYORZOS = 'A motívum {n} igehelyen fordul elő, {konyvek} bibliai könyvben.'


def sablon_szoveg(torzs):
    return '# c\n%s\n%s\n' % (SABLON_FEJ, torzs)


class UresSzakaszTeszt(unittest.TestCase):
    def setUp(self):
        self.root = tempfile.mkdtemp(prefix='ures_szakasz_')
        self.ir('adat/lapgen_sablonok.tsv', sablon_szoveg(
            's9.bevezeto\t%s\ns9.tanu.nincs\t%s\ns9.osszegzo\t%s\n' %
            (BEVEZETO, NINCS_ADAT, HELYORZOS)))
        self.sb = USZ.sablonok(self.root)

    def tearDown(self):
        shutil.rmtree(self.root, ignore_errors=True)

    def ir(self, ut, szoveg):
        p = os.path.join(self.root, *ut.split('/'))
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, 'w', encoding='utf-8', newline='\n') as f:
            f.write(szoveg)

    def ellenoriz(self, szoveg):
        uresek, jelzett = USZ.lap_ellenoriz(szoveg, self.sb)
        return {c for _n, c in uresek}, {c for _n, c in jelzett}

    # --- esetek
    def test_ures_szakasz_hiba(self):
        lap = ('# 📖 TESZT\n\n## 9. Hatástörténet\n\n%s\n\n## Kolofon\n\nzáró tartalom\n'
               % BEVEZETO)
        uresek, jelzett = self.ellenoriz(lap)
        self.assertIn('9. Hatástörténet', uresek)
        self.assertNotIn('9. Hatástörténet', jelzett)

    def test_ures_alcim_nem_tolti_meg_a_szulot(self):
        # a független ellenőr E5 lelete: a puszta alcím (tartalom nélkül) nem tartalom; a szülő bevezetővel üres
        lap = ('# 📖 TESZT\n\n## 9. Hatástörténet\n\n%s\n\n### Ókori értelmezők\n\n## Kolofon\n\nzáró tartalom\n'
               % BEVEZETO)
        uresek, jelzett = self.ellenoriz(lap)
        self.assertIn('9. Hatástörténet', uresek)
        self.assertNotIn('Ókori értelmezők', uresek)          # a bevezető nélküli alcím maga nem hiba

    def test_alszakasz_kimondott_hianya_a_szulot_jelzetté_teszi(self):
        lap = ('# 📖 TESZT\n\n## 9. Hatástörténet\n\n%s\n\n### Ókori értelmezők\n\n%s\n\n## Kolofon\n\nzáró\n'
               % (BEVEZETO, NINCS_ADAT))
        uresek, jelzett = self.ellenoriz(lap)
        self.assertNotIn('9. Hatástörténet', uresek)
        self.assertIn('9. Hatástörténet', jelzett)
        self.assertIn('Ókori értelmezők', jelzett)

    def test_tartalmas_alszakasz_a_szulot_is_megtolti(self):
        lap = ('# 📖 TESZT\n\n## 9. Hatástörténet\n\n%s\n\n### Ókori értelmezők\n\n#### Vulgata\n\n| a | b |\n\n'
               '## Kolofon\n\nzáró\n' % BEVEZETO)
        uresek, jelzett = self.ellenoriz(lap)
        self.assertNotIn('9. Hatástörténet', uresek | jelzett)

    def test_tartalommal_nem_hiba(self):
        lap = ('# 📖 TESZT\n\n## 9. Hatástörténet\n\n%s\n\n| A | B |\n|---|---|\n| x | y |\n\n'
               '## Kolofon\n' % BEVEZETO)
        uresek, _jelzett = self.ellenoriz(lap)
        self.assertNotIn('9. Hatástörténet', uresek)

    def test_csak_nincs_adat_jelzett_hiany(self):
        lap = '# 📖 TESZT\n\n## 9. Hatástörténet\n\n%s\n\n## Kolofon\n' % NINCS_ADAT
        uresek, jelzett = self.ellenoriz(lap)
        self.assertNotIn('9. Hatástörténet', uresek)
        self.assertIn('9. Hatástörténet', jelzett)

    def test_alszakaszok(self):
        # A „## 2.”-nek van alszakasza (nem üres); az „### Alfa” csak bevezetőből áll (üres).
        lap = ('# 📖 TESZT\n\n## 2. Szótári háttér\n\n### Alfa\n\n%s\n\n### Béta\n\n'
               '## 3. Következő\n' % BEVEZETO)
        uresek, _jelzett = self.ellenoriz(lap)
        self.assertIn('Alfa', uresek)
        self.assertNotIn('2. Szótári háttér', uresek)

    def test_helyorzo_illesztes(self):
        # A {n} és {konyvek} helyőrzők helyén bármilyen szöveg áll: ez is sablonmondat, nem tartalom.
        lap = ('# 📖 TESZT\n\n## 2. Szótári háttér\n\nA motívum 11 igehelyen fordul elő, '
               '6 bibliai könyvben.\n\n## 3. Következő\n')
        uresek, _jelzett = self.ellenoriz(lap)
        self.assertIn('2. Szótári háttér', uresek)

    def test_csak_cimsor_nem_hiba(self):
        # A bevezető nélküli, csak címsorból álló szakasz (pl. átirányítás) nem üres.
        lap = '# 📖 TESZT\n\n#### 4.11. Visszhang (l. [9. Hatástörténet](#9))\n\n#### 4.12. Más\n'
        uresek, _jelzett = self.ellenoriz(lap)
        self.assertNotIn('4.11. Visszhang (l. [9. Hatástörténet](#9))', uresek)

    def test_olvasoi_jelolos_regi_bevezeto(self):
        # A régi lap régi bevezetője („<!-- olvasói -->” jelölő, a mai sablontáblában nem áll) is
        # bevezető: a szakasz csak címsorból + ilyen mondatból áll, tehát üres (HIBA).
        lap = ('# 📖 TESZT\n\n## 9. Hatástörténet\n\n'
               'A szakasz azt mutatja, hogyan olvasták a motívum láncát a legkorábbi fordítók.<!-- olvasói -->\n\n'
               '## Kolofon\n\nzáró tartalom\n')
        uresek, _jelzett = self.ellenoriz(lap)
        self.assertIn('9. Hatástörténet', uresek)

    def test_olvasoi_jelolos_regi_bevezeto_ures_blokkal(self):
        # A régi bevezető + „üres blokk” jelölő: kimondott hiány (jelzett_hiany), nem üres (HIBA).
        lap = ('# 📖 TESZT\n\n## 13. Károli-megfelelők\n\n'
               'A motívum igehelyein a Károli-fordítás ezekkel a szavakkal adja vissza.<!-- olvasói -->\n\n'
               '<!-- ÜRES-BLOKK: Károli-megfelelők | javaslat -->\n'
               '*(üres blokk: javaslat; a hiány nincs kitöltve gyenge vagy asszociatív anyaggal)*\n\n'
               '## Kolofon\n\nzáró tartalom\n')
        uresek, jelzett = self.ellenoriz(lap)
        self.assertNotIn('13. Károli-megfelelők', uresek)
        self.assertIn('13. Károli-megfelelők', jelzett)


if __name__ == '__main__':
    unittest.main(verbosity=1)
