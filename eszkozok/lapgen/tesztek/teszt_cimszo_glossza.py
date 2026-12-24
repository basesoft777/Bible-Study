"""A kiírt címszó és a mellette álló rövid jelentés ugyanahhoz a szóhoz tartozik (H7451, F241-KI25.1).

Egy Strong-szám alatt több szó is állhat (H7451: רַע melléknév, רָעָה főnév). A címszó a szótár első sorából, a jelentés
a B15 fő sorából jött, ezért a HAMART-001 lapján a רַע mellett a רָעָה jelentése állt („nyomorúság: kár”). A teszt lapot
nem készít, csak a szakasz bemeneteit olvassa.
"""
import re
import sys
import unittest

import kozos
from lapgen import bemenet
from lapgen.bemenet import szavak as szavak_be
from lapgen.szamitas import szocikkek as sz
from lapgen.szoveg import MotivumId, Strong

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')


class CimszoGlossza(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.b = bemenet.Bemenet(kozos.GYOKER)

    def forras(self, azonosito):
        return sz._Forrasok(self.b, MotivumId(azonosito))

    def test_a_melleknev_cimszo_a_sajat_jelenteset_kapja(self):
        f = self.forras('HAMART-001')
        self.assertEqual(f.kiejtes.szotari(Strong('H7451'), f.versek).alak.ertek, 'רַע')
        self.assertEqual(f.rovid.jelentes(Strong('H7451'), f.versek).magyar.ertek, 'rossz: ártalmas')

    def test_versek_nelkul_a_fo_sor_all(self):
        self.assertEqual(self.forras('HAMART-001').rovid.jelentes(Strong('H7451')).magyar.ertek, 'nyomorúság: kár')

    def test_a_ritkabb_cimszo_nem_szoritja_ki_a_fo_sort(self):
        """A H7497 a HODIT-001 verseiben többször רְפָאִים, mint רָפָה: a fő sor („refaiták”) marad."""
        f = self.forras('HODIT-001')
        self.assertEqual(f.rovid.jelentes(Strong('H7497'), f.versek).magyar.ertek, 'refaiták')

    def test_a_versekben_nem_allo_szo_jelentese_nem_valtozik(self):
        """A H6965 első szótári sora a „Leb-Kamai”; a fő sor a „felkelni”: tanú nélkül a fő sor marad."""
        f = self.forras('HAMART-001')
        fo = f.rovid.jelentes(Strong('H6965'))
        nincs = [v for v in f.versek if not f.kiejtes.token_szam(v, Strong('H6965'))]
        self.assertEqual(f.rovid.jelentes(Strong('H6965'), nincs).magyar.ertek, fo.magyar.ertek)

    def test_minden_motivum_sajat_szavan(self):
        """A teljes adaton: a motívum saját héber szavánál a jelentés alsora a kiírt címszóé, ha a motívum verseiben ez a
        szó legalább olyan gyakori, mint a fő soré."""
        kulcsok = szavak_be.b10_heber_alsorok(self.b)
        with open(kozos.GYOKER + '/adat/motivumok.tsv', encoding='utf-8') as t:
            idk = [s.split('\t')[0] for s in t if re.match(r'[A-Z]+-\d', s)]
        self.assertGreaterEqual(len(idk), 9)
        for azonosito in idk:
            f = self.forras(azonosito)
            for strong in {s for sor in f.sorok for s in sor.strongok if s.heber}:
                alsorok = f.rovid._alsorok()[strong.kod]
                fo = next(a for a, jel in alsorok if jel)
                alsor = f.kiejtes.cimszo_alsor(strong, f.versek, [a for a, _j in alsorok], fo)
                kiirt = szavak_be._cimszo_kulcsok(f.kiejtes.szotari(strong, f.versek).alak.ertek)
                if (azonosito, strong.kod) == ('HODIT-001', 'H7497'):   # a kiírt címszó a ritkább szó: külön lelet
                    continue
                self.assertTrue(kiirt & kulcsok[alsor], (azonosito, strong.kod, alsor))


if __name__ == '__main__':
    unittest.main()
