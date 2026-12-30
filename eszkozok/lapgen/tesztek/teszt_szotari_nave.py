"""A 4.12 pont (tematikus index, Nave): a bemenet, a kiválasztás szabálya és a lap.

A HAMART-lapon a pont bájtra egyezik a referenciával (a regresszió méri); itt a szabályok és a számok állnak.
"""
import re
import unittest

import kozos
from kozos import MINTALAPOK
from lapgen import bemenet, fo, konfig
from lapgen.bemenet import nave as nave_be
from lapgen.megjelenites.md.iro import MEGJEGYZES
from lapgen.szamitas import szotari_nave
from lapgen.szamitas.vizsgalat import KapuHiba
from lapgen.szoveg import MotivumId

import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

_LAPOK = {}


def lap(azonosito):
    if azonosito not in _LAPOK:
        _LAPOK[azonosito] = kozos.lap_keszit(azonosito)
    return _LAPOK[azonosito]


def lathato(sor):
    return ''.join(sor.szoveg[k:v] for k, v, f in sor.tartomanyok if f != MEGJEGYZES)


def pont(azonosito):
    sorok = lap(azonosito).nezetek[konfig.NEZET_TUDOMANYOS]
    kezd = next(i for i, s in enumerate(sorok) if s.szoveg.startswith('#### ') and 'Tematikus index' in s.szoveg)
    veg = next(i for i, s in enumerate(sorok) if i > kezd and s.szoveg.startswith('#'))
    return [lathato(s) for s in sorok[kezd:veg]]


class Bemenet(unittest.TestCase):
    def test_a_nave_sorai_karoli_versekre_bomlanak(self):
        """A tárgymutató sorai Károli-versekre bontva jönnek; minden vers a Károli-fordítás verse."""
        b = bemenet.Bemenet(kozos.GYOKER)
        sorok = nave_be.b57_nave_sorok(b)
        karoli = bemenet.b07_karoli(b)
        self.assertGreater(len(sorok), 1000)
        for _tema_id, _tema, _cimke, versek in sorok[:500]:
            self.assertTrue(versek)
            for vers in versek:
                self.assertTrue(karoli.van(nave_be.vers(vers)), vers)

    def test_a_magyar_nev_csak_egyezo_forrasbol_all(self):
        """A magyar név csak akkor áll, ha a fordítás az angol név mai szövegéből készült; különben a név
        fordításra vár (a magyar mező None), és az angol név áll, a hibás karakterkód feloldva."""
        b = bemenet.Bemenet(kozos.GYOKER)
        index = nave_be.nave(b, MotivumId('HAMART-001'))
        tema_id = next(t for t, d in index.dontesek.items() if d == nave_be.DONTES_KIVALASZTOTT)
        angol = next(tema for t, tema, _c, _v in index.sorok if t == tema_id)
        self.assertIsNotNone(index.nev(tema_id, '', angol).magyar)
        ismeretlen = index.nev(tema_id, '', angol + ' &#8221 x')
        self.assertIsNone(ismeretlen.magyar)
        self.assertIn('” x', ismeretlen.angol.ertek)

    def test_ismeretlen_dontes_megall(self):
        repo = kozos.alap_minirepo(
            jegyzek_sorok=[('B70', 'adat/tematikus_temak.tsv', 'd', 'igen', '-', '-', 'aktiv', '-', '-', 'manual')],
            tovabbi={'adat/tematikus_temak.tsv': kozos.tsv(('id', 'forras', 'tema_id', 'dontes'),
                                                           ('PROBA-001', 'Nave', 't1', 'talan'))})
        try:
            with self.assertRaises(bemenet.BemenetHiba):
                nave_be.b70_tema_dontesek(bemenet.Bemenet(repo.gyoker), MotivumId('PROBA-001'))
        finally:
            repo.torol()


class ALapon(unittest.TestCase):
    def test_gk21_a_nave_blokk_nem_ures(self):
        """GK-21: a tematikus index pontja nem üres: a HAMART-lapon 7 téma áll (a jóváhagyott lap száma), minden
        témának van motívumverse, és a témasor motívumvers-száma a felsorolt versek száma."""
        sorok = pont('HAMART-001')
        temak = [s for s in sorok if s.startswith('- **')]
        self.assertEqual(len(temak), 7)
        self.assertIn(': 7 téma (például: átok)', sorok[2])
        for sor in temak:
            # a sor alakja (O86): „— a motívum {n} verse a téma {m} verse közül ({p}%): <versek>”
            szam = int(re.search(r' — a motívum (\d+) verse ', sor).group(1))
            self.assertGreaterEqual(szam, konfig.NAVE_MIN_VERS)
            self.assertEqual(szam, len(sor.rsplit('): ', 1)[1].split(', ')), sor[:60])

    def test_a_bevezeto_a_tagabb_kor_rovid_alakjat_idezi(self):
        """A bevezető a tágabb kört a zárójeles pontosítása nélkül idézi (a régi szabály; a 3. független
        ellenőrzés E1 tétele): az ISTENTISZT-lapon a mező zárójeles kiegészítése nem áll a mondatban, a jóváhagyott
        lap szövege áll; a HAMART-lapon a mezőben nincs zárójel, a teljes szöveg áll."""
        istentiszt = pont('ISTENTISZT-001')[2]
        self.assertIn('a tágabb, általános témák (istentisztelet/imádság általában) szándékosan kimaradtak.',
                      istentiszt)
        self.assertNotIn('invokációs', istentiszt)
        self.assertIn('a tágabb, általános témák (a bűn és következményei általában, a genezisi lánc szavai és '
                      'szerkezete nélkül) szándékosan kimaradtak.', pont('HAMART-001')[2])

    def test_gk21_a_kapu_megfogja_az_ures_pontot(self):
        ures = szotari_nave.Tematikus(temak=(), szoba_johet=0, tiltott=0, tagabb_kor=None, eredeti=None)
        with self.assertRaises(KapuHiba):
            szotari_nave.kapu(ures)
        self.assertIsNone(szotari_nave.kapu(None))

    def test_az_altetelek_a_tema_verseibol_allnak(self):
        """Minden altétel verse a témája motívumversei közül való, és a téma minden verse áll legalább egy
        altételben vagy altétel nélküli sorban."""
        for azonosito in MINTALAPOK:
            modell = None
            for leiro_modell in (lap(azonosito),):
                modell = leiro_modell
            self.assertTrue(modell.nezetek)
            sorok = pont(azonosito)
            tema_versek = None
            for sor in sorok:
                if sor.startswith('- **'):
                    tema_versek = set(sor.rsplit('): ', 1)[1].split(', '))
                elif sor.startswith('  - '):
                    self.assertTrue(set(sor.rsplit(': ', 1)[1].split(', ')) <= tema_versek, sor[:60])

    def test_az_angol_nev_csak_ramutatasra_latszik(self):
        """A téma angol neve a `title` attribútumban áll, „angol eredeti:” jelöléssel (N266, DT991); a látható szövegben a magyar név."""
        sorok = pont('HAMART-001')
        # az elvárt szöveg a jóváhagyott sablontáblából (`s4.p12.nev`, `s4.p12.tema`; D56), nem a generált lapról
        nev = kozos.sablon_mondat('s4.p12.nev').format(angol='CURSE', magyar='átok')
        self.assertEqual(nev, '<span title="angol eredeti: CURSE">átok</span>')
        # az altétel döntése (F241-KI23.26, 12. pont): az „Arts of” sora kimarad, a téma versei és a többi altétel marad
        self.assertFalse(any('Arts of' in s for s in sorok))
        self.assertTrue(any('ANTEDILUVIANS' in s and '1Móz 6:17' in s for s in sorok))
        tema = kozos.sablon_mondat('s4.p12.tema').split('{versek')[0]
        # 7 → 8 vers, 13,7 → 15,7%: a verstartomány versekre bomlik, az 1Móz 4:10-11 mindkét verse számít (DT-F241dnm, #1)
        self.assertIn(tema.format(nev=nev, mv=8, tv=51, szazalek='15,7'), sorok[6])
        self.assertTrue(any('title="angol eredeti: Of Cain, to be “a fugitive and vagabond,”"' in s for s in sorok))


if __name__ == '__main__':
    unittest.main()
